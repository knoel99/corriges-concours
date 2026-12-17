# CCINP PC — Physique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/baf440d4608fca13124acd1361cb44dd4ead2a86#diff-5eabc37ebf2bccc57b4ef1f5409c70cdae24bbba52555c6db29226d58cfcd1d2) |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2023 (PC2P, durée 4 h, calculatrices autorisées). Le problème, intitulé « La qualité de l'air dans l'habitat », comporte **trois parties indépendantes** et **44 questions**, réparties approximativement à 25 % (partie I), 30 % (partie II) et 45 % (partie III) :

- **Partie I — Le renouvellement de l'air dans l'habitat (Q1–Q10)** : premier principe pour un fluide en écoulement stationnaire dans un système ouvert (Q1–Q4), puis étude d'une ventilation mécanique contrôlée (VMC) à double flux : résistance thermique des parois, échangeur thermique, puissances de chauffage et pourcentage d'économie d'énergie (Q5–Q10) ;
- **Partie II — L'humidité de l'air dans l'habitat (Q11–Q23)** : diagramme des phases de l'eau, air humide (loi de Dalton, humidité relative et spécifique, évaporation), bilan de masse sur une pièce ventilée (Q11–Q15), puis principe d'un hygromètre capacitif : champ électromagnétique dans un condensateur cylindrique en régime quasi-statique (Q16–Q20), pont de Sauty et condition d'équilibre (Q21–Q23) ;
- **Partie III — Nuisances sonores (Q24–Q44)** : propagation des ondes sonores dans un fluide (équation de d'Alembert, célérité, impédance caractéristique, énergie et intensité sonores, Q24–Q31), théorie de la réverbération de Sabine et temps de réverbération (Q32–Q35), puis silencieux à résonateur de Helmholtz : oscillateur mécanique équivalent (Q36–Q40), filtrage d'une conduite par le résonateur et indice de perte de transmission (Q41–Q44).

**Données fournies** : $M_{as} = 29\ \mathrm{g\cdot mol^{-1}}$, $M_e = 18\ \mathrm{g\cdot mol^{-1}}$, $R = 8{,}3\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$, $\gamma = 1{,}4$, $p_0 = 1{,}0\cdot 10^5\ \mathrm{Pa}$, $\rho_e = 1{,}0\cdot 10^3\ \mathrm{kg\cdot m^{-3}}$, $\varepsilon_0 = 8{,}9\cdot 10^{-12}\ \mathrm{F\cdot m^{-1}}$, $\log(x) = \ln(x)/\ln(10)$, et les opérateurs en coordonnées cylindriques.

**Lectures graphiques** : les questions Q23, Q35, Q38, Q39 et Q44 s'appuient sur les figures 6, 7, 9 et 11 du sujet ; les valeurs lues le sont à la précision du tracé.

## Partie I — Le renouvellement de l'air dans l'habitat

**I.1 — Bilan énergétique pour un fluide en écoulement stationnaire**

### Q1
#### Solution
Le système fermé $(\mathcal{S}^*)$ a une masse constante entre les instants $t$ et $t+dt$. À l'instant $t$ sa masse vaut $m(\mathcal{S}, t) + \delta m_1$ ; à l'instant $t+dt$ elle vaut $m(\mathcal{S}, t+dt) + \delta m_2$. L'écoulement étant stationnaire, la masse de fluide contenue dans le volume de contrôle est la même aux deux instants : $m(\mathcal{S}, t) = m(\mathcal{S}, t+dt)$. Il vient :

$$\delta m_1 = \delta m_2$$

soit, en divisant par $dt$ :

$$\boxed{\frac{\delta m_1}{dt} = \frac{\delta m_2}{dt} = D_m}$$

### Q2
#### Solution
Pendant $dt$, la masse $\delta m_1$ franchit la section d'entrée $(\Sigma_1)$ : le fluide extérieur exerce sur elle une force pressante $p_1 s_1$ ($s_1$ : aire de la section d'entrée) sur le déplacement $v_1 dt$ ($v_1$ : vitesse du fluide en entrée), soit un travail reçu :

$$\delta W_1 = p_1 s_1 v_1\, dt = p_1 \frac{\delta m_1}{\rho_1} = \frac{p_1}{\rho_1} D_m\, dt$$

La masse $\delta m_2$ franchit la section de sortie $(\Sigma_2)$ en cédant au fluide extérieur un travail $p_2\delta m_2/\rho_2$, soit un travail reçu :

$$\delta W_2 = -\frac{p_2}{\rho_2} D_m\, dt$$

Le travail massique des forces pressantes reçu par le fluide de $(\mathcal{S}^*)$ est donc :

$$\boxed{w_p = \frac{\delta W_1 + \delta W_2}{D_m\, dt} = \frac{p_1}{\rho_1} - \frac{p_2}{\rho_2}}$$

### Q3
#### Solution
En régime stationnaire, l'énergie interne du contenu de $(\mathcal{S})$ ne varie pas ; seules comptent les masses échangées :

$$\boxed{dU = u_2\,\delta m_2 - u_1\,\delta m_1 = D_m\,(u_2 - u_1)\,dt}$$

De même, sans calcul supplémentaire :

$$dE_c = D_m\,(e_{c,2} - e_{c,1})\,dt$$

$$dE_p = D_m\,(e_{p,2} - e_{p,1})\,dt$$

### Q4
#### Solution
Premier principe appliqué au système fermé $(\mathcal{S}^*)$ entre $t$ et $t+dt$ :

$$dU + dE_c + dE_p = \delta W_{\text{pressantes}} + \mathcal{P}_u\,dt + \mathcal{P}_{th}\,dt$$

avec $\delta W_{\text{pressantes}} = D_m\left(\frac{p_1}{\rho_1} - \frac{p_2}{\rho_2}\right)dt$ (Q2). En utilisant $h_i = u_i + p_i/\rho_i$, après division par $dt$, les termes en $p_i/\rho_i$ passés au premier membre se regroupent avec $u_i$ :

$$D_m\left[\left(u_2 + \frac{p_2}{\rho_2} + e_{c,2} + e_{p,2}\right) - \left(u_1 + \frac{p_1}{\rho_1} + e_{c,1} + e_{p,1}\right)\right] = \mathcal{P}_u + \mathcal{P}_{th}$$

soit :

$$\boxed{D_m\left[(h_2 + e_{c,2} + e_{p,2}) - (h_1 + e_{c,1} + e_{p,1})\right] = \mathcal{P}_u + \mathcal{P}_{th}}$$

**I.2 — Étude d'une ventilation mécanique contrôlée à double flux**

### Q5
#### Solution
En régime stationnaire, le flux thermique traversant les parois vaut $\mathcal{P}_{th,p} = \dfrac{T_{int} - T_{ext}}{R_{th}}$ (loi d'Ohm thermique). D'où :

$$\boxed{R_{th} = \frac{T_{int} - T_{ext}}{\mathcal{P}_{th,p}} = \frac{20{,}0}{5{,}0\cdot 10^3} = 4{,}0\cdot 10^{-3}\ \mathrm{K\cdot W^{-1}}}$$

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
On applique le résultat de la Q4 à deux systèmes ouverts : la conduite d'air neuf (entrée à $T_{ext}$, sortie à $T'_{ext}$) et la conduite d'air vicié (entrée à $T_{int}$, sortie à $T'_{int}$), de même débit massique $D_m$. Aucune pièce mobile dans les conduites ($\mathcal{P}_u = 0$) ; on néglige les variations d'énergie cinétique et potentielle ; pour un gaz parfait, $\Delta h = c_P\,\Delta T$. En notant $\mathcal{P}_{th}$ le flux thermique reçu par l'air neuf, l'air vicié reçoit $-\mathcal{P}_{th}$ puisque l'échangeur est parfaitement isolé du reste du système : $D_m c_P (T'_{ext} - T_{ext}) = \mathcal{P}_{th}$ et $D_m c_P (T'_{int} - T_{int}) = -\mathcal{P}_{th}$. En sommant :

$$D_m\,c_P (T'_{ext} - T_{ext}) + D_m\,c_P (T'_{int} - T_{int}) = 0$$

d'où :

$$\boxed{T_{int} - T'_{int} = T'_{ext} - T_{ext}}$$

$$T'_{int} = T_{int} - (T'_{ext} - T_{ext}) = 20{,}0 - (15{,}0 - 0{,}0)$$

$$\boxed{T'_{int} = 5{,}0\ \degree\mathrm{C}}$$

### Q8
#### Solution
L'air insufflé doit être réchauffé de $T'_{ext}$ à $T_{int}$ à débit massique $D_m$ ; le flux thermique qu'il reçoit de la pièce (chauffage) vaut :

$$\boxed{\mathcal{P}_{th,a} = D_m\, c_P\,(T_{int} - T'_{ext})}$$

Avec $D_m = 150\ \mathrm{kg\cdot h^{-1}} = \dfrac{150}{3600}\ \mathrm{kg\cdot s^{-1}} = 4{,}17\cdot 10^{-2}\ \mathrm{kg\cdot s^{-1}}$ :

$$\mathcal{P}_{th,a} = 4{,}17\cdot 10^{-2} \times 1002 \times 5{,}0$$

$$\boxed{\mathcal{P}_{th,a} \approx 2{,}1\cdot 10^2\ \mathrm{W}}$$

### Q9
#### Solution
Bilan d'énergie pour l'air de la pièce (système ouvert, régime stationnaire) : le chauffage fournit $\mathcal{P}_c$, les parois cèdent le flux $\mathcal{P}_{th,p}$ vers l'extérieur, et l'air insufflé à $T'_{ext}$ repart à $T_{int}$ :

$$\mathcal{P}_c - \mathcal{P}_{th,p} = D_m\,c_P\,(T_{int} - T'_{ext}) = \mathcal{P}_{th,a}$$

d'où :

$$\boxed{\mathcal{P}_c = \mathcal{P}_{th,p} + \mathcal{P}_{th,a}}$$

$$\mathcal{P}_c = 5{,}0\cdot 10^3 + 209$$

$$\boxed{\mathcal{P}_c \approx 5{,}2\cdot 10^3\ \mathrm{W} \approx 5{,}2\ \mathrm{kW}}$$

### Q10
#### Solution
En VMC simple flux, l'air neuf entre à $T_{ext} = 0{,}0\ \degree\mathrm{C}$ ; le flux nécessaire pour le réchauffer à $T_{int}$ vaut :

$$\boxed{\mathcal{P}'_{th,a} = D_m\, c_P\,(T_{int} - T_{ext})}$$

$$\mathcal{P}'_{th,a} = 4{,}17\cdot 10^{-2} \times 1002 \times 20{,}0 \approx 8{,}3\cdot 10^2\ \mathrm{W}$$

La puissance de chauffage vaut alors $\mathcal{P}'_c = \mathcal{P}_{th,p} + \mathcal{P}'_{th,a}$ :

$$\mathcal{P}'_c = 5{,}0\cdot 10^3 + 835 \approx 5{,}8\cdot 10^3\ \mathrm{W} \approx 5{,}8\ \mathrm{kW}$$

Le pourcentage d'énergie économisée en passant à la VMC double flux est :

$$\boxed{\frac{\mathcal{P}'_c - \mathcal{P}_c}{\mathcal{P}'_c} = \frac{5835 - 5209}{5835} \approx 0{,}107 \ \text{soit} \approx 11\ \%}$$

Si l'échange thermique était parfait ($T'_{int} = T_{ext}$, donc d'après Q7 $T'_{ext} = T_{int}$), l'air serait insufflé directement à $T_{int}$ et le chauffage ne compenserait que les pertes pariétales : $\mathcal{P}_c = \mathcal{P}_{th,p} = 5{,}0\ \mathrm{kW}$, d'où :

$$\boxed{\frac{\mathcal{P}'_c - \mathcal{P}_c}{\mathcal{P}'_c} = \frac{835}{5835} \approx 0{,}143 \ \text{soit} \approx 14\ \%}$$

## Partie II — L'humidité de l'air dans l'habitat

**II.1 — L'air humide**

### Q11
#### Solution
Le diagramme $(p, T)$ du corps pur eau comporte trois courbes de changement d'état issues du **point triple** $T_t \approx 273{,}16\ \mathrm{K}$, $p_t \approx 6{,}1\cdot 10^2\ \mathrm{Pa}$ : seul couple $(T, p)$ où les trois phases solide, liquide et gaz coexistent à l'équilibre. Seule la courbe de vaporisation se termine au **point critique** $T_c \approx 647\ \mathrm{K}$, $p_c \approx 2{,}2\cdot 10^7\ \mathrm{Pa}$ (au-delà duquel il n'y a plus de distinction liquide/vapeur : fluide supercritique) :

- courbe de **sublimation** (solide–gaz) et de **vaporisation** (liquide–gaz) de pente positive, la courbe de vaporisation s'arrêtant au point critique ;
- courbe de **fusion** (solide–liquide), quasi verticale et de pente négative pour l'eau (la glace est moins dense que l'eau liquide) ;
- domaines : **solide** à gauche de la courbe de fusion et au-dessus de la courbe de sublimation, **liquide** entre les courbes de fusion et de vaporisation, **gaz** sous les courbes de sublimation et de vaporisation.

Schéma (allure) :

```text
p
^            fusion
|               \
|     SOLIDE     \          LIQUIDE              • C (point critique)
|                 \                          . '
|                  \                    . '
|                   \              . '   vaporisation
|                    \        . '
|                     \  . '
|                      • T (point triple)        GAZ (vapeur)
|                 . '
|            . '   sublimation
|       . '
+----------------------------------------------------------> T
```

### Q12
#### Solution
Loi de Dalton pour un mélange idéal de gaz parfaits :

$$\boxed{p_0 = p_{as} + p_e}$$

Pression partielle de vapeur : $p_e = \varphi\, p_{e,sat}(T) = 0{,}55 \times 2{,}3\cdot 10^3$ :

$$p_e = 1{,}27\cdot 10^3\ \mathrm{Pa}$$

$$p_{as} = 1{,}0\cdot 10^5 - 1{,}27\cdot 10^3 \approx 9{,}87\cdot 10^4\ \mathrm{Pa}$$

Chaque espèce se comporte comme un gaz parfait : $p_i V = \dfrac{m_i}{M_i} R T$, d'où $m_i = \dfrac{M_i p_i V}{R T}$ avec $V = 50\ \mathrm{m^3}$ et $T = 293\ \mathrm{K}$ ($R T = 8{,}3 \times 293 = 2432\ \mathrm{J\cdot mol^{-1}}$) :

$$m_e = \frac{18\cdot 10^{-3} \times 1265 \times 50}{2432} \approx 0{,}47\ \mathrm{kg}$$

$$m_{as} = \frac{29\cdot 10^{-3} \times 9{,}87\cdot 10^4 \times 50}{2432} \approx 58{,}9\ \mathrm{kg}$$

L'humidité spécifique vaut :

$$\boxed{\phi = \frac{m_e}{m_{as}} = \frac{M_e\, p_e}{M_{as}\, p_{as}} \approx \frac{0{,}47}{58{,}9} \approx 8{,}0\cdot 10^{-3}\ \mathrm{kg_{eau}/kg_{as}}}$$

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

**Commentaire** : à $20\ \degree\mathrm{C}$ sous $p_0$, la masse volumique de l'air est $\rho_{air} \approx \dfrac{p_0 M_{as}}{R T} \approx 1{,}19\ \mathrm{kg\cdot m^{-3}}$, donc le débit massique $D_m = 150\ \mathrm{kg\cdot h^{-1}}$ de la VMC double flux correspond à un débit volumique $D_v \approx \dfrac{150}{1{,}19} \approx 126\ \mathrm{m^3\cdot h^{-1}} > D_{v,m} = 100\ \mathrm{m^3\cdot h^{-1}}$ : **le débit de renouvellement de la VMC double flux est suffisant** (avec une marge d'environ 25 %).

**II.2 — Principe d'un capteur d'humidité capacitif**

### Q16
#### Solution
La distribution des charges est invariante par rotation autour de l'axe $(O, \vec{u_z})$ : les composantes de $\vec{E}$ ne dépendent pas de $\theta$. Tout plan contenant l'axe $(O, \vec{u_z})$ (plan $(\vec{u_r}, \vec{u_z})$ au point M) est un plan de symétrie de la distribution de charges et de courants : le champ électrique (vecteur polaire) y est contenu, donc $E_\theta = 0$. Ainsi :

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
Surface de Gauss : cylindre fermé d'axe $(O, \vec{u_z})$ et de rayon $a$, qui entoure l'armature supérieure (charge $q(t)$, en $z = d$) ; sa base inférieure est entre les armatures ($0 < z < d$, normale sortante $-\vec{u_z}$), sa base supérieure à l'extérieur du condensateur ($z > d$), où le champ est nul.

```text
            z ^
      ........|........      base supérieure (z > d) : champ nul
      :       |       :
  ====:=======|=======:====  armature supérieure, charge q(t)
      :.......|.......:      base inférieure (0 < z < d), normale -u_z
              |              champ E_0 = E_0z u_z
  ============O============  armature inférieure, charge -q(t)
```

Le flux à travers la surface latérale est nul (champ parallèle à $\vec{u_z}$ dans le condensateur, nul à l'extérieur) ; celui à travers la base inférieure vaut $-E_{0,z}(t)\,\pi a^2$. La charge intérieure est $q(t)$ :

$$-E_{0,z}(t)\,\pi a^2 = \frac{q(t)}{\varepsilon_0}$$

$$\boxed{\vec{E}_0(t) = -\frac{q(t)}{\varepsilon_0\,\pi a^2}\,\vec{u_z} = -\frac{q_0\cos(2\pi f t)}{\varepsilon_0\,\pi a^2}\,\vec{u_z}}$$

Pour $q > 0$, le champ est bien dirigé de l'armature positive (en haut) vers l'armature négative (en bas).

### Q19
#### Solution
La condition est que le terme correctif soit négligeable devant le terme principal :

$$\boxed{\frac{E_2}{E_0} \ll 1}$$

Elle est réalisée si $a \ll \dfrac{c}{f} = \lambda$. **Interprétation** : la dimension du condensateur est très petite devant la longueur d'onde $\lambda$ des ondes électromagnétiques de fréquence $f$, ou encore la durée de propagation $a/c$ est très petite devant la période $1/f$ ; on est en **régime quasi-statique** (approximation des régimes quasi-stationnaires) : les effets de propagation sont négligeables et le champ à l'instant $t$ est, à chaque instant, le champ électrostatique créé par les charges présentes à ce même instant.

### Q20
#### Solution
De $\vec{E}_0 = -\overrightarrow{\mathrm{grad}}\,V_0$ avec $\vec{E}_0 = E_{0,z}(t)\,\vec{u_z}$ uniforme : $\dfrac{\partial V_0}{\partial z} = -E_{0,z}(t) = \dfrac{q(t)}{\varepsilon_0\,\pi a^2}$ et $V_0$ ne dépend ni de $r$ ni de $\theta$, d'où :

$$\boxed{V_0(M,t) = \frac{q(t)}{\varepsilon_0\,\pi a^2}\,z + \mathrm{cste}}$$

La différence de potentiel entre armatures vaut :

$$V_0(z=d) - V_0(z=0) = \frac{q(t)\,d}{\varepsilon_0\,\pi a^2}$$

L'armature supérieure ($z = d$) porte la charge $q$ : par définition de la capacité, $q = C\,\bigl[V_0(z=d) - V_0(z=0)\bigr]$, d'où :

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

Le degré hygrométrique de la pièce s'obtient par **lecture de la courbe d'étalonnage** (figure 6) à l'ordonnée $C = 144\ \mathrm{pF}$ : la courbe passe par $140\ \mathrm{pF}$ à 30 % et $145\ \mathrm{pF}$ vers 52 %, d'où :

$$\boxed{\varphi \approx 48\ \%}$$

(lecture graphique, à quelques pour cent près).

## Partie III — Nuisances sonores

**III.1 — Correction acoustique et théorie de la réverbération de Sabine**

### Q24
#### Solution
L'approximation acoustique consiste à supposer les perturbations petites devant les grandeurs d'équilibre : $|p_1| \ll p_0$, $|\rho_1| \ll \rho_0$, et $|v_1| \ll c$ (vitesse particulaire très inférieure à la célérité). On linéarise alors les équations de la mécanique des fluides au **premier ordre** en les perturbations (on néglige tous les produits de termes du premier ordre).

### Q25
#### Solution
Équation d'Euler pour un écoulement parfait, sans pesanteur : $\rho\left[\dfrac{\partial \vec{v}}{\partial t} + (\vec{v}\cdot\overrightarrow{\mathrm{grad}})\,\vec{v}\right] = -\overrightarrow{\mathrm{grad}}\,p$, soit en projection sur $\vec{u_x}$ :

$$\rho\left(\frac{\partial v}{\partial t} + v\frac{\partial v}{\partial x}\right) = -\frac{\partial p}{\partial x}$$

Linéarisation au premier ordre ($\rho = \rho_0 + \rho_1$, $p = p_0 + p_1$, $v = v_1$) : le terme convectif $\rho\,v_1\dfrac{\partial v_1}{\partial x}$ et le produit $\rho_1\dfrac{\partial v_1}{\partial t}$ sont du second ordre, $p_0$ est uniforme :

$$\boxed{\rho_0\frac{\partial v_1}{\partial t} + \frac{\partial p_1}{\partial x} = 0}$$

Équation locale de conservation de la masse : $\dfrac{\partial \rho}{\partial t} + \dfrac{\partial (\rho v)}{\partial x} = 0$, linéarisée :

$$\boxed{\frac{\partial \rho_1}{\partial t} + \rho_0\frac{\partial v_1}{\partial x} = 0}$$

### Q26
#### Solution
L'évolution étant isentropique, à l'ordre 1 : $d\rho = \left(\dfrac{\partial \rho}{\partial p}\right)_S dp$, donc $\rho_1 = \left(\dfrac{\partial \rho}{\partial p}\right)_{S,0} p_1$. Avec le coefficient de compressibilité isentropique $\chi_{S} = \dfrac{1}{\rho}\left(\dfrac{\partial \rho}{\partial p}\right)_S$ évalué à l'équilibre :

$$\boxed{\rho_1 = \rho_0\,\chi_{S,0}\,p_1}$$

### Q27
#### Solution
On dérive l'équation d'Euler linéarisée par rapport à $x$ et l'équation de conservation de la masse par rapport à $t$ ; la différence élimine $v_1$ (théorème de Schwarz) : $\dfrac{\partial^2 \rho_1}{\partial t^2} = \dfrac{\partial^2 p_1}{\partial x^2}$. Avec $\rho_1 = \rho_0\chi_{S,0}\,p_1$ (Q26) :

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

$$\langle e\rangle_T = \frac{1}{2}\rho_0\frac{p_{1,m}^2}{2\rho_0^2 c^2} + \frac{1}{2}\chi_{S,0}\frac{p_{1,m}^2}{2}$$

$$\boxed{\langle e\rangle_T = \frac{p_{1,m}^2}{2\rho_0 c^2}}$$

(les deux contributions, cinétique et élastique, sont égales).

### Q31
#### Solution
$I = \left|\langle p_1 v_1\rangle_T\right|$. Homogénéité : $[p_1 v_1] = \mathrm{Pa\cdot m\cdot s^{-1}} = \mathrm{N\cdot m^{-2}\cdot m\cdot s^{-1}} = \mathrm{W\cdot m^{-2}}$ — c'est bien une puissance surfacique. Pour l'onde progressive :

$$I = \left\langle \frac{p_1^2}{\rho_0 c}\right\rangle = \frac{p_{1,m}^2}{2\rho_0 c}$$

$$\boxed{I = c\,\langle e\rangle_T = \frac{p_{1,m}^2}{2\rho_0 c}}$$

L'intensité sonore est proportionnelle à la densité volumique d'énergie sonore, le facteur de proportionnalité étant la célérité $c$.

### Q32
#### Solution
La puissance sonore incidente sur l'ensemble des parois et objets vaut $I_r S$ ; la fraction absorbée est $\alpha_m$ :

$$\boxed{\mathcal{P}_a = \alpha_m\,S\,I_r}$$

D'après l'énoncé, $I_r = \dfrac{c\,\langle e_r\rangle_T}{4}$, donc l'énergie sonore moyenne dans la pièce est $\mathcal{E} = V\,\langle e_r\rangle_T$ :

$$\boxed{\mathcal{E}(t) = \frac{4V\,I_r(t)}{c}}$$

### Q33
#### Solution
Bilan d'énergie pour la pièce entre $t$ et $t+dt$ (source coupée, absorption par les parois seule) : $\dfrac{d\mathcal{E}}{dt} = -\mathcal{P}_a$. Avec les résultats de Q32 :

$$\frac{4V}{c}\frac{dI_r}{dt} = -\alpha_m S\,I_r$$

$$\boxed{\frac{dI_r}{dt} + \frac{\alpha_m S c}{4V}\,I_r = 0}$$

C'est une équation différentielle du premier ordre, de temps caractéristique :

$$\tau = \frac{4V}{\alpha_m S c}$$

et la loi d'évolution :

$$\boxed{I_r(t) = I_{r,0}\,e^{-t/\tau}}$$

### Q34
#### Solution
$L_I = 10\log\dfrac{I}{I_0}$, donc :

$$\Delta L_I = 10\log\frac{I_r(T_r)}{I_{r,0}} = 10\log\left(e^{-T_r/\tau}\right) = -\frac{10\,T_r}{\tau\ln 10} = -60\ \mathrm{dB}$$

d'où :

$$\boxed{T_r = 6\ln(10)\,\tau = \frac{24\ln(10)}{c}\,\frac{V}{\alpha_m S}}$$

Avec $c = 3{,}4\cdot 10^2\ \mathrm{m\cdot s^{-1}}$ : $\dfrac{24\ln 10}{c} = \dfrac{55{,}3}{340} \approx 0{,}16\ \mathrm{s\cdot m^{-1}}$, soit la formule semi-numérique de Sabine :

$$\boxed{T_r = 0{,}16\,\frac{V}{\alpha_m S}}$$

($V/S$ en m, $T_r$ en s).

### Q35
#### Solution
Notations et hypothèses : salle parallélépipédique de volume $V = L\ell h$ et de surface totale de parois $S = 2(L\ell + Lh + \ell h)$ ; la mesure salle vide ($T_r = 5{,}0\ \mathrm{s}$ à 1 000 Hz) donne, par la formule de Sabine, le coefficient d'absorption moyen des parois $\alpha_m = \dfrac{0{,}16\,V}{S\,T_r}$ ; on suppose que le public occupe tout le sol (surface $S_p = L\ell$), dont le coefficient d'absorption devient $\alpha_{m,p} = 0{,}90$, les autres parois gardant $\alpha_m$. Le temps de réverbération avec public est alors :

$$T'_r = \frac{0{,}16\,V}{\alpha_m\,(S - S_p) + \alpha_{m,p}\,S_p}$$

Applications numériques :

$$V = 25 \times 20 \times 10 = 5{,}0\cdot 10^3\ \mathrm{m^3}$$

$$S = 2(25\times 20 + 25\times 10 + 20\times 10) = 1900\ \mathrm{m^2}$$

Salle vide : $\alpha_m = \dfrac{0{,}16 \times 5000}{1900 \times 5{,}0} \approx 0{,}084$. Avec le public ($S_p = 500\ \mathrm{m^2}$) : $\alpha_m (S - S_p) + \alpha_{m,p} S_p = 0{,}084 \times 1400 + 0{,}90 \times 500 \approx 568\ \mathrm{m^2}$, d'où :

$$\boxed{T'_r = \frac{0{,}16 \times 5000}{568} \approx 1{,}4\ \mathrm{s}}$$

La figure 7 (courbe 2 « musique symphonique, audition directe », lecture graphique à $V = 5{,}0\cdot 10^3\ \mathrm{m^3}$) donne un temps optimal $T_{r,op} \approx 1{,}7$ à $1{,}8\ \mathrm{s}$. **Conclusion : oui**, la présence du public ramène le temps de réverbération de $5{,}0\ \mathrm{s}$ à environ $1{,}4\ \mathrm{s}$, du même ordre que la valeur optimale (un peu en dessous si tout le sol est occupé ; un public sur environ 70 % du sol donnerait $T'_r \approx T_{r,op}$) : la qualité d'écoute du concert devient satisfaisante.

**III.2 — Principe d'un silencieux à résonateur de Helmholtz**

### Q36
#### Solution
La tranche d'air du col, de section $s$, est soumise à la pression $p_0$ à l'entrée et $p_c(t)$ dans la cavité, donc à la résultante des forces pressantes :

$$\boxed{\vec{F}_p = \bigl(p_0 - p_c(t)\bigr)s\,\vec{u_x}}$$

L'air de la cavité évolue de façon isentropique : $p\,\rho^{-\gamma} = \mathrm{cste}$. Sa masse est conservée : $\rho_c (V_c - sx) = \rho_0 V_c$, d'où $\dfrac{\rho_c}{\rho_0} = \left(1 - \dfrac{sx}{V_c}\right)^{-1} \approx 1 + \dfrac{sx}{V_c}$ au premier ordre (car $s|x| \lesssim s\ell \ll V_c$). Alors :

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

Le facteur de qualité se déduit de la décroissance de l'enveloppe : pour un oscillateur peu amorti, $A(t) = A_0 e^{-\omega_0 t/(2Q)}$, donc $Q = \pi f_0 \dfrac{t}{\ln(A_0/A(t))}$. Lecture sur la figure 9 : amplitude d'environ $0{,}8\ \mathrm{V}$ au début, d'environ $0{,}2\ \mathrm{V}$ à $t = 0{,}10\ \mathrm{s}$, avec une pseudo-fréquence voisine de $100\ \mathrm{Hz}$ (Q39) :

$$\boxed{Q \approx \pi \times 100 \times \frac{0{,}10}{\ln 4} \approx 2\cdot 10^{1}}$$

(ordre de grandeur, à la précision de la lecture graphique ; on retrouve la vingtaine d'oscillations visibles avant extinction).

### Q39
#### Solution
Sur la figure 9, on compte une vingtaine de pseudo-périodes en $0{,}20\ \mathrm{s}$, soit $T \approx 10\ \mathrm{ms}$ et une fréquence mesurée $f \approx 100$–$105\ \mathrm{Hz}$ (lecture graphique). Elle est **inférieure d'environ 15 % à la fréquence propre du modèle** $f_0 \approx 119\ \mathrm{Hz}$ (Q38) : le modèle surestime la fréquence. Pour l'affiner, on remarque que **les couches d'air situées de part et d'autre du col** (côté air libre et côté cavité) sont aussi entraînées dans le mouvement : la masse d'air oscillante est plus grande que $\rho_0 s\ell$. Cela revient à remplacer $\ell$ par une **longueur effective** $\ell_{eff} = \ell + \delta_1 + \delta_2 > \ell$ (corrections d'extrémité, hors programme : ordre de grandeur $\delta \approx 0{,}8 r$ par extrémité avec $r = \sqrt{s/\pi} \approx 7{,}8\ \mathrm{mm}$, soit $\ell_{eff} \approx 62\ \mathrm{mm}$), ce qui abaisse la fréquence calculée ($f_0 \propto 1/\sqrt{\ell_{eff}}$, soit $f \approx 107\ \mathrm{Hz}$) et la rapproche de la valeur mesurée.

### Q40
#### Solution
La tranche d'air est soumise à la surpression $p(t)$ à l'entrée et à la force de rappel : $m\ddot{x} = s\,p(t) - k\,x$, soit :

$$m\ddot{x} + k\,x = s\,p(t)$$

En régime forcé sinusoïdal, en représentation complexe ($x = x_m e^{j\omega t}$, $p = p_m e^{j\omega t}$) :

$$(-m\omega^2 + k)\,x_m = s\,p_m$$

$$x_m = \frac{s\,p_m}{k - m\omega^2} = \frac{p_m}{\rho_0\,\ell\,(\omega_0^2 - \omega^2)}$$

d'où :

$$\boxed{\underline{x}(t) = \frac{p_m}{\rho_0\,\ell\,(\omega_0^2 - \omega^2)}\,e^{j\omega t}}$$

(en notation réelle : $x(t) = \dfrac{p_m}{\rho_0\,\ell\,(\omega_0^2 - \omega^2)}\cos(\omega t)$).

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
Les courbes de la figure 11 présentent un **pic d'atténuation centré sur $f_0$** : le résonateur de Helmholtz relié à la conduite se comporte comme un **filtre coupe-bande** (réjecteur) autour de sa fréquence de résonance.

Pour $\beta$ fixé, lorsque le coefficient d'amortissement $\alpha$ augmente, le pic de la figure 11 **s'abaisse et s'élargit** (pour $\beta = 1/2$ : maximum d'environ $9{,}5\ \mathrm{dB}$ si $\alpha = 1/4$, d'environ $6\ \mathrm{dB}$ si $\alpha = 1/2$) : l'atténuation est moins forte mais répartie sur une **bande de fréquences plus large** autour de $f_0$. L'intérêt d'un $\alpha$ important est donc d'obtenir une atténuation **moins sélective mais plus robuste** — utile lorsque la fréquence du bruit à traiter n'est pas exactement $f_0$ ou varie (matériaux poreux dans le col) ; cela évite aussi la résonance d'amplitude infinie du modèle non amorti (Q40).

## Bilan

- **Partie I (thermo des systèmes ouverts, VMC double flux)** : sur un système fermé construit à partir d'un volume de contrôle, le premier principe donne $D_m[(h_2+e_{c,2}+e_{p,2})-(h_1+e_{c,1}+e_{p,1})] = \mathcal{P}_u + \mathcal{P}_{th}$ (Q1–Q4) ; $c_P = \gamma R/((\gamma-1)M_{as}) \approx 1{,}0\ \mathrm{kJ\cdot kg^{-1}\cdot K^{-1}}$ ; échangeur isolé : $T_{int}-T'_{int} = T'_{ext}-T_{ext}$, $T'_{int} = 5{,}0\ \degree\mathrm{C}$ ; $\mathcal{P}_{th,a} \approx 209\ \mathrm{W}$, $\mathcal{P}_c = \mathcal{P}_{th,p} + \mathcal{P}_{th,a} \approx 5{,}2\ \mathrm{kW}$ ; VMC simple flux $\mathcal{P}'_c \approx 5{,}8\ \mathrm{kW}$ → économie $\approx 11\ \%$ (double flux), $\approx 14\ \%$ si l'échange est parfait (Q5–Q10).
- **Partie II (air humide, capteur capacitif)** : $p_0 = p_{as}+p_e$, $p_e = \varphi\,p_{e,sat}$ ; masses $m_i = M_i p_i V/(RT)$ ($m_e \approx 0{,}47\ \mathrm{kg}$, $m_{as} \approx 59\ \mathrm{kg}$, $\phi \approx 8{,}0\ \mathrm{g/kg}$) ; évaporation de $\approx 0{,}38\ \mathrm{L}$ pour saturer ; bilan $V\,dC/dt = S - D_v(C-C_{ext})$, $D_{v,m} = S/(C_{lim}-C_{ext}) = 100\ \mathrm{m^3/h}$ (Q11–Q15). Condensateur cylindrique en ARQS : $E = E_z(r,t)\vec{u_z}$, $\vec{E}_0 = -q/(\varepsilon_0\pi a^2)\,\vec{u_z}$, $C = \varepsilon_0\pi a^2/d$ ; pont de Sauty : $u = \dfrac{R_2Z_0 - R_1Z}{(R_1+R_2)(Z_0+Z)}e$, équilibre $R = (R_2/R_1)R_0$, $C = (R_1/R_2)C_0 = 144\ \mathrm{pF}$, soit un degré hygrométrique d'environ 48 % (Q16–Q23).
- **Partie III (acoustique)** : ondes sonores dans un fluide parfait : d'Alembert $c = 1/\sqrt{\rho_0\chi_{S,0}} = \sqrt{\gamma p_0/\rho_0}$, $Z_c = \rho_0 c$, $\langle e\rangle_T = p_{1,m}^2/(2\rho_0 c^2)$, $I = c\langle e\rangle_T$ (Q24–Q31) ; Sabine : $\dfrac{dI_r}{dt} + \dfrac{\alpha_m S c}{4V}I_r = 0$, $T_r = 6\ln 10\,\tau = 0{,}16\,V/(\alpha_m S)$ ; salle de concert : $T_r$ passe de 5,0 s à $\approx 1{,}4\ \mathrm{s}$ avec le public, du même ordre que l'optimal $\approx 1{,}7$–$1{,}8\ \mathrm{s}$ (Q32–Q35). Résonateur de Helmholtz : force de rappel $k = \rho_0 c^2 s^2/V_c$, $f_0 = \dfrac{c}{2\pi}\sqrt{\dfrac{s}{\ell V_c}} \approx 119\ \mathrm{Hz}$, oscillations amorties en pratique ($Q \approx 20$, fréquence mesurée $\approx 100$–$105\ \mathrm{Hz}$) ; en charge sur une conduite, filtre coupe-bande, $L_{TL} = 10\log\left(1 + \dfrac{1}{4\beta^2(\omega/\omega_0 - \omega_0/\omega)^2}\right)$ dB, pic élargi et abaissé quand l'amortissement $\alpha$ augmente (Q36–Q44).
- **Lectures graphiques** : figure 6 (Q23, $\varphi \approx 48\ \%$), figure 7 (Q35, $T_{r,op} \approx 1{,}7$–$1{,}8\ \mathrm{s}$), figure 9 (Q38–Q39, $Q \approx 20$, $f \approx 100$–$105\ \mathrm{Hz}$) et figure 11 (Q44) : valeurs données à la précision du tracé.
