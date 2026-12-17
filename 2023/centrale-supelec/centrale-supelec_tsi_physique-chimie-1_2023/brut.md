# Centrale-Supélec TSI — Physique-chimie 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/32a3a9ee6a5f2de228831489b5607a705af64223#diff-1c6a4203131a09d8feb063705f4a7c3d12639db4760a9d4eb371b0f953c0ad7b) |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. Ses 47 questions portent sur quatre fonctions d’une installation maraîchère : pomper l’eau d’irrigation (Q1 à Q7), doser son dioxygène dissous (Q8 à Q22), chauffer la serre (Q23 à Q32) et refroidir la chambre de stockage (Q33 à Q47). Les données du document réponse sont utilisées ci-dessous.

## Partie I — Puisage de l’eau pour l’irrigation

### Q1
#### Solution

Pour un fluide parfait incompressible en écoulement stationnaire dans le champ de pesanteur, sans échange de travail avec une machine, le théorème de Bernoulli donne, le long d’une ligne de courant :

$$\boxed{\mathcal C=P+\frac12\rho v^2+\rho gz=\text{constante}}$$

L’altitude $z$ est orientée vers le haut. Chaque terme est une énergie par unité de volume, donc s’exprime en pascals.

### Q2
#### Solution

**Oui.** À la traversée de la pompe, l’eau reçoit du travail : $\mathcal C$ augmente. Dans une conduite réelle sans pompe, des pertes de charge peuvent au contraire faire diminuer $\mathcal C$ dans le sens de l’écoulement. On ne peut donc pas écrire $\mathcal C_E=\mathcal C_S$ pour l’installation représentée.

### Q3
#### Solution

La conservation de la masse en régime stationnaire et l’incompressibilité imposent la conservation du débit volumique. Les sections d’entrée et de sortie de la conduite étant égales à $\Sigma$, on obtient pour les vitesses débitantes :

$$\boxed{v_E=v_S=\frac{Q}{\Sigma}=0{,}40\ \mathrm{m\,s^{-1}}}$$

### Q4
#### Solution

Sans perte de charge, le travail massique reçu de la pompe est l’augmentation d’énergie mécanique massique de l’eau :

$$w_i=\frac{P_S-P_E}{\rho}+\frac{v_S^2-v_E^2}{2}+g(z_S-z_E).$$

Le terme cinétique s’annule. Avec $P_E=P_0$ et $z_S-z_E=h$, les contributions de pression et de pesanteur valent respectivement $50$ et $294\ \mathrm{J\,kg^{-1}}$. Ainsi :

$$\boxed{w_i=\frac{P_S-P_0}{\rho}+gh\simeq 3{,}4\times10^2\ \mathrm{J\,kg^{-1}}}$$

### Q5
#### Solution

Le débit massique vaut $\rho Q=1{,}0\ \mathrm{kg\,s^{-1}}$. La puissance mécanique transmise à l’eau est donc :

$$\boxed{P_{\mathrm{meca}}=\rho Qw_i\simeq 0{,}34\ \mathrm{kW}}$$

### Q6
#### Solution

Le rendement est le rapport de la puissance mécanique utile à la puissance électrique absorbée. Avec la valeur non arrondie $P_{\mathrm{meca}}=344\ \mathrm W$ :

$$\boxed{P_{\mathrm{elec}}=\frac{P_{\mathrm{meca}}}{\eta}\simeq 0{,}43\ \mathrm{kW}}$$

### Q7
#### Solution

La hauteur manométrique nécessaire est :

$$H=h+\frac{P_S-P_0}{\rho g}\simeq 35\ \mathrm m.$$

Le **point de service** correspond à **$3{,}6\ \mathrm{m^3\,h^{-1}}$ pour $35\ \mathrm m$**. À ce débit, la figure 2 indique environ $30\ \mathrm m$ pour la pompe n° 5 et $37\ \mathrm m$ pour la pompe n° 6. La **pompe n° 6** est celle qui fournit la hauteur requise avec le plus faible excédent.

## Partie II — Analyse de l’eau captée

### II.A — Diagramme E-pH du manganèse

### Q8
#### Solution

Le nombre d’oxydation du manganèse augmente avec le potentiel. À nombre d’oxydation fixé, l’augmentation du pH favorise la précipitation de l’hydroxyde. On en déduit :

| Domaine | Espèce | Nombre d’oxydation de Mn |
|---|---|---|
| 1 | $\mathrm{Mn(s)}$ | $0$ |
| 2 | $\mathrm{Mn^{2+}(aq)}$ | $+\mathrm{II}$ |
| 3 | $\mathrm{Mn(OH)_2(s)}$ | $+\mathrm{II}$ |
| 4 | $\mathrm{Mn^{3+}(aq)}$ | $+\mathrm{III}$ |
| 5 | $\mathrm{Mn(OH)_3(s)}$ | $+\mathrm{III}$ |

### Q9
#### Solution

Au début de la précipitation, dans le domaine de Mn(III), $[\mathrm{Mn^{3+}}]=c_T$. En assimilant les activités des ions à leurs concentrations rapportées à $c^\circ=1\ \mathrm{mol\,L^{-1}}$, on a :

$$K_s=\frac{c_T}{c^\circ}\,a_{\mathrm{HO^-}}^3.$$

On trouve $a_{\mathrm{HO^-}}=10^{-11{,}2}$, soit $\mathrm{pOH}=11{,}2$. Puisque $\mathrm{p}K_e=14$ :

$$\boxed{\mathrm{pH}_1=2{,}8}$$

### Q10
#### Solution

Les demi-équations écrites en réduction, en milieu acide, sont :

$$\mathrm{O_2(g)}+4\,\mathrm{H^+(aq)}+4\,\mathrm{e^-}\rightleftharpoons 2\,\mathrm{H_2O(l)},$$

$$2\,\mathrm{H^+(aq)}+2\,\mathrm{e^-}\rightleftharpoons\mathrm{H_2(g)}.$$

La seconde s’écrit aussi $2\,\mathrm{H_2O(l)}+2\,\mathrm{e^-}\rightleftharpoons\mathrm{H_2(g)}+2\,\mathrm{HO^-(aq)}$. Posons $s=RT\ln(10)/F\simeq0{,}0592\ \mathrm V$ à 298 K. Pour des gaz à la pression standard, la loi de Nernst donne :

$$\boxed{E_{\mathrm{O_2/H_2O}}=1{,}23\ \mathrm V-s\,\mathrm{pH}}$$

$$\boxed{E_{\mathrm{H_2O/H_2}}=-s\,\mathrm{pH}}$$

### Q11
#### Solution

La demi-équation est :

$$\mathrm{Mn(OH)_3(s)}+\mathrm{H^+(aq)}+\mathrm{e^-}\rightleftharpoons\mathrm{Mn(OH)_2(s)}+\mathrm{H_2O(l)}.$$

Les solides purs et l’eau liquide ont une activité égale à un. Un proton intervient pour un électron ; la loi de Nernst donne $E=E^\circ-s\,\mathrm{pH}$. La **pente est $-0{,}0592\ \mathrm V$ par unité de pH**.

### Q12
#### Solution

La frontière 2/1 se lit à $E_{2/1}\simeq-1{,}25\ \mathrm V$. Pour $\mathrm{Mn^{2+}}+2\,\mathrm{e^-}\rightleftharpoons\mathrm{Mn(s)}$, la loi de Nernst s’écrit :

$$E_{2/1}=E^\circ_{\mathrm{Mn^{2+}/Mn}}+\frac{s}{2}\log_{10}\frac{c_T}{c^\circ}.$$

Le logarithme vaut $-2$. Le potentiel standard est donc :

$$\boxed{E^\circ_{\mathrm{Mn^{2+}/Mn}}\simeq-1{,}19\ \mathrm V}$$

### Q13
#### Solution

Il faut intersecter chaque domaine avec la bande de stabilité de l’eau comprise entre les deux droites de Q10. **Le métal Mn**, sous la droite du dihydrogène, **et l’ion libre $\mathrm{Mn^{3+}}$**, au-dessus de celle du dioxygène, **ne sont pas thermodynamiquement stables dans l’eau** sur la plage de pH étudiée.

Sur la figure 3, la frontière 5/2 coupe la droite du dioxygène vers $\mathrm{pH}_*\simeq6{,}2$. Le tracé est schématique. La pente théorique $-3s$ (trois protons consommés par électron) donnerait un croisement vers $6{,}6$ en partant de $1{,}51\ \mathrm V$ à $\mathrm{pH}_1=2{,}8$. La lecture du diagramme donne les domaines suivants dans la bande de l’eau, hors frontières.

| pH | Espèces du manganèse thermodynamiquement stables |
|---|---|
| $\mathrm{pH}<\mathrm{pH}_*$ | $\mathrm{Mn^{2+}}$ seul |
| $\mathrm{pH}_*<\mathrm{pH}<8{,}6$ | $\mathrm{Mn^{2+}}$ aux potentiels bas, $\mathrm{Mn(OH)_3}$ aux potentiels élevés |
| $\mathrm{pH}>8{,}6$ | $\mathrm{Mn(OH)_2}$ aux potentiels bas, $\mathrm{Mn(OH)_3}$ aux potentiels élevés |

En particulier, en milieu basique, le dioxygène peut oxyder l’hydroxyde de manganèse(II).

### II.B — Dosage du dioxygène dissous dans l’eau par la méthode de Winkler

### II.B.1) Première étape

### Q14
#### Solution

La soude précipite l’hydroxyde de manganèse(II) :

$$\boxed{\mathrm{Mn^{2+}(aq)}+2\,\mathrm{HO^-(aq)}\longrightarrow\mathrm{Mn(OH)_2(s)}}$$

### Q15
#### Solution

Chaque Mn(II) cède un électron en devenant Mn(III) ; une molécule de dioxygène en capte quatre. En milieu basique, le bilan pour le dioxygène dissous est :

$$\boxed{4\,\mathrm{Mn(OH)_2(s)}+\mathrm{O_2(aq)}+2\,\mathrm{H_2O(l)}\longrightarrow4\,\mathrm{Mn(OH)_3(s)}}$$

Le précipité brun est l’hydroxyde de manganèse(III).

### II.B.2) Deuxième étape

### Q16
#### Solution

À $\mathrm{pH}=1{,}5$, inférieur à $\mathrm{pH}_1$, l’acide dissout le précipité :

$$\boxed{\mathrm{Mn(OH)_3(s)}+3\,\mathrm{H^+(aq)}\longrightarrow\mathrm{Mn^{3+}(aq)}+3\,\mathrm{H_2O(l)}}$$

### Q17
#### Solution

Deux ions manganèse(III) captent les deux électrons cédés lors de la formation d’une molécule de diiode :

$$\boxed{2\,\mathrm{Mn^{3+}(aq)}+2\,\mathrm{I^-(aq)}\longrightarrow2\,\mathrm{Mn^{2+}(aq)}+\mathrm{I_2(aq)}}$$

### II.B.3) Troisième étape

### Q18
#### Solution

Le diiode est réduit en iodure et le thiosulfate oxydé en tétrathionate :

$$\boxed{\mathrm{I_2(aq)}+2\,\mathrm{S_2O_3^{2-}(aq)}\longrightarrow2\,\mathrm{I^-(aq)}+\mathrm{S_4O_6^{2-}(aq)}}$$

### Q19
#### Solution

Une mole de $\mathrm{O_2}$ forme quatre moles de Mn(III), donc deux moles de $\mathrm{I_2}$, qui consomment quatre moles de thiosulfate. Le prélèvement contient la fraction $V_0/V$ du diiode produit. En négligeant la variation du volume de l’échantillon lors des ajouts, à l’équivalence :

$$C_1V_{\mathrm{eq}}=4\,\frac{V_0}{V}\,C_{\mathrm{O_2}}V.$$

Ainsi :

$$\boxed{C_{\mathrm{O_2}}=\frac{C_1V_{\mathrm{eq}}}{4V_0}}$$

### Q20
#### Solution

La concentration molaire calculée est $3{,}75\times10^{-4}\ \mathrm{mol\,L^{-1}}$. Avec $M(\mathrm{O_2})=32\ \mathrm{g\,mol^{-1}}$ :

$$\boxed{c_{\mathrm{O_2}}=M(\mathrm{O_2})C_{\mathrm{O_2}}\simeq12\ \mathrm{mg\,L^{-1}}}$$

**L’eau satisfait au critère d’irrigation donné**, car cette concentration dépasse $5\ \mathrm{mg\,L^{-1}}$.

### II.C — Simulation de Monte-Carlo

### Q21
#### Solution

```python
C1 = 1.50e-2                         # ligne 11 : mol/L
u_C1 = 1.5e-3                        # ligne 12 : mol/L
C1_sim = C1 + rd.normal(0, u_C1, N)  # ligne 17
```

Pour exécuter le programme extrait, il faut aussi respecter la casse à la ligne 20 : `plt.hist(cO2_sim, bins='rice')`.

### Q22
#### Solution

La figure 5 donne une moyenne de $0{,}011986\ \mathrm{g\,L^{-1}}$ et un écart-type de $0{,}0012095\ \mathrm{g\,L^{-1}}$.

L’écriture attendue à la précision de l’expérience, avec une **incertitude-type**, est :

$$\boxed{c_{\mathrm{O_2}}\simeq(12{,}0\pm1{,}2)\ \mathrm{mg\,L^{-1}}}$$

## Partie III — Étude thermique de la serre

### III.A — Équation de diffusion à travers une paroi latérale de la serre en polycarbonate

### Q23
#### Solution

L’épaisseur est très petite devant les dimensions des faces. Loin des bords, les conditions sont supposées uniformes parallèlement aux faces, y compris les conditions initiales. On néglige donc les dépendances en $y$ et en $z$, sans supposer le régime stationnaire : **$T=T(x,t)$.**

### Q24
#### Solution

La tranche fixe ne reçoit ni travail ni puissance volumique. La puissance thermique entrante moins la puissance sortante est égale à la variation de son énergie interne par unité de temps :

$$\rho c S\,\mathrm dx\,\frac{\partial T}{\partial t}=S\big[j(x,t)-j(x+\mathrm dx,t)\big].$$

En développant le membre de droite au premier ordre en $\mathrm dx$ :

$$\boxed{\frac{\partial T}{\partial t}=-\frac{1}{\rho c}\frac{\partial j}{\partial x}}$$

### Q25
#### Solution

Le gradient pointe vers les températures croissantes. Le signe moins, avec $\lambda>0$, traduit une conduction **du chaud vers le froid**, dans le sens opposé au gradient.

### Q26
#### Solution

La loi de Fourier s’écrit ici :

$$\boxed{\vec j(x,t)=-\lambda\frac{\partial T}{\partial x}(x,t)\,\vec e_x}$$

### Q27
#### Solution

En injectant la composante $j=-\lambda\,\partial T/\partial x$ dans le bilan de Q24, pour $\lambda$ constante, on trouve :

$$\boxed{\frac{\partial T}{\partial t}=D\frac{\partial^2T}{\partial x^2}}$$

$$\boxed{D=\frac{\lambda}{\rho c}}$$

$D$ est la **diffusivité thermique**, en $\mathrm{m^2\,s^{-1}}$.

### Q28
#### Solution

Sur une distance $e$, l’équation de diffusion donne en ordre de grandeur $\Delta T/\tau\sim D\Delta T/e^2$. Avec $e=10^{-2}\ \mathrm m$ et $D\simeq1{,}0\times10^{-7}\ \mathrm{m^2\,s^{-1}}$ :

$$\boxed{\tau\sim\frac{e^2}{D}=\frac{\rho ce^2}{\lambda}\simeq1{,}0\times10^3\ \mathrm s}$$

Le temps caractéristique est de l’ordre de **17 minutes**.

### III.B — Étude du régime stationnaire

### Q29
#### Solution

En régime stationnaire, $\mathrm d^2T/\mathrm dx^2=0$. Le profil est affine, avec $T(0)=T_i$ et $T(e)=T_e$ :

$$\boxed{T(x)=T_i+(T_e-T_i)\frac{x}{e}}$$

### Q30
#### Solution

Le flux thermique orienté selon $+\vec e_x$ est $\phi=Sj$. D’après le profil de Q29 :

$$\boxed{\phi=\frac{\lambda S}{e}(T_i-T_e)}$$

Il s’exprime en watts et est positif pour une serre plus chaude que l’extérieur.

### Q31
#### Solution

Par analogie avec la loi d’Ohm, $T_i-T_e=R_{\mathrm{th}}\phi$. Pour $S=30\ \mathrm{m^2}$ :

$$\boxed{R_{\mathrm{th}}=\frac{e}{\lambda S}\simeq1{,}7\times10^{-3}\ \mathrm{K\,W^{-1}}}$$

### Q32
#### Solution

La conduction dans le mur et l’échange avec l’air extérieur sont en série. En régime stationnaire, la puissance de chauffage compense la perte thermique. Entre l’intérieur à $20\,^\circ\mathrm C$ et l’air extérieur à $5\,^\circ\mathrm C$ :

$$\boxed{P_{\mathrm{th}}=\frac{T_i-T_e}{R_{\mathrm{th}}+R_{\mathrm{cc}}}\simeq5{,}4\ \mathrm{kW}}$$

C’est environ $180\ \mathrm{W\,m^{-2}}$ pour ce seul mur : la puissance nécessaire est importante, d’où l’intérêt d’une meilleure isolation.

## Partie IV — Étude thermodynamique de la chambre froide

### IV.A — Généralités

### Q33
#### Solution

La chambre froide est en contact thermique avec **l’évaporateur** : le fluide frigorigène y prélève de la chaleur à la chambre, notamment pour se vaporiser.

### Q34
#### Solution

Avec la convention des échanges reçus par le fluide :

- **$Q_f>0$** : le fluide reçoit de l’énergie de la source froide ;
- **$Q_c<0$** : il en cède à la source chaude ;
- **$W>0$** : le compresseur reçoit du travail de l’extérieur et le transmet au fluide ; le détendeur ne récupère pas de travail.

### Q35
#### Solution

L’effet utile est la chaleur extraite de la source froide, et la dépense est le travail fourni à la machine. L’efficacité frigorifique, sans dimension, est :

$$\boxed{e=\frac{Q_f}{W}}$$

### Q36
#### Solution

Le premier principe sur un cycle donne $W+Q_f+Q_c=0$. L’inégalité de Clausius donne :

$$\frac{Q_f}{T_f}+\frac{Q_c}{T_c}\leq0.$$

Par conséquent, $W\geq Q_f(T_c/T_f-1)$, avec égalité pour un cycle réversible. Les températures étant absolues :

$$\boxed{e\leq e_c=\frac{T_f}{T_c-T_f}}$$

L’efficacité réelle est strictement inférieure à cette limite en présence d’irréversibilités.

### Q37
#### Solution

Avec $T_f=276{,}15\ \mathrm K$ et $T_c-T_f=42\ \mathrm K$ :

$$\boxed{e_c=\frac{276{,}15}{42}\simeq6{,}6}$$

À la limite réversible, **1 J de travail permet d’extraire environ 6,6 J de chaleur** de la chambre. Il s’agit d’un transfert d’énergie, non d’une conversion du travail en une quantité supérieure d’énergie.

### IV.B — Description du cycle

### Q38
#### Solution

Sur le diagramme des frigoristes, $h$ croît vers la droite et $P$ vers le haut, en échelle logarithmique pour la pression. Le tableau 2 fixe tous les points :

| Isobare | Points par enthalpie croissante, avec $h$ en $\mathrm{kJ\,kg^{-1}}$ |
|---|---|
| $2{,}7\ \mathrm{bar}$ | $6:256$ ; $7:397$ ; $1:402$ |
| $11{,}6\ \mathrm{bar}$ | $5:256$ ; $4:264$ ; $3:421$ ; $2:442$ |

Tracé orienté dans la zone utile de la figure A. Les pointillés indiquent les bords de la cloche de saturation.

```text
P (bar, échelle logarithmique)
      ↑
 16,7 │                            ·                                  ·
 11,6 │                    5←4──────────────────←───────────────────3──←──2
  8,0 │                 ·  │                                       ·   ╱
  5,6 │             ·      ↓                                      ·  ↗
  3,9 │         ·          │                                    · ╱
  2,7 │     ·              6──────────────────→───────────────7→1
  1,9 │  ·                                                  ·
      └──────┬────────────┬───────────┬────────────┬───────────┬────────────┬→
            200          250         300          350         400          450
                                                                     h (kJ/kg)
```

La montée de 1 à 2 schématise la compression isentropique. Aller de 2 à 5 sur l’isobare haute, puis de 5 à 6 à enthalpie constante. Revenir de 6 à 1 sur l’isobare basse. Les points 3 et 7 sont sur le bord vapeur, le point 4 sur le bord liquide et le point 6 à l’intérieur de la cloche. **Le trajet $3\to4$ est une condensation totale isobare.**

### Q39
#### Solution

Le cycle est parcouru **dans le sens antihoraire** : vers la droite à basse pression, vers la gauche à haute pression. C’est un **cycle récepteur** : le fluide reçoit du travail pour transporter de la chaleur de la source froide à la source chaude.

### Q40
#### Solution

À $11{,}6\ \mathrm{bar}$ et $45\,^\circ\mathrm C$, le changement d’état va de la **vapeur saturée sèche en 3** ($x_v=1$) au **liquide saturé en 4** ($x_v=0$).

### Q41
#### Solution

Le point 6 est diphasé. Sur la figure A, le point $(h_6,P_6)=(256\ \mathrm{kJ\,kg^{-1}},2{,}7\ \mathrm{bar})$ est au voisinage de la courbe isotitre $x_v=0{,}30$.

$$\boxed{x_{v,6}\simeq0{,}30}$$

À cette pression, le bord liquide donne $h_\ell\simeq197\ \mathrm{kJ\,kg^{-1}}$. Avec $h_7=397\ \mathrm{kJ\,kg^{-1}}$ pour la vapeur saturée, on retrouve la lecture par la relation $x_{v,6}=(256-197)/(397-197)\simeq0{,}295$.

### Q42
#### Solution

Pour un organe à une entrée et une sortie en régime stationnaire, en négligeant les variations d’énergies cinétique et potentielle massiques :

$$\boxed{h_{\mathrm{sortie}}-h_{\mathrm{entree}}=w_i+q}$$

$w_i$ est le travail massique indiqué, hors travail des forces de pression d’entrée-sortie, et $q$ le transfert thermique massique, tous deux comptés positivement si le fluide les reçoit.

### Q43
#### Solution

L’évaporateur conduit de 6 à 1, surchauffe comprise, sans travail indiqué. Le transfert massique reçu du côté froid vaut :

$$\boxed{q_f=h_1-h_6=+146\ \mathrm{kJ\,kg^{-1}}}$$

### Q44
#### Solution

Le condenseur conduit de 2 à 5, refroidissement de la vapeur et sous-refroidissement du liquide compris. Sans travail indiqué :

$$\boxed{q_c=h_5-h_2=-186\ \mathrm{kJ\,kg^{-1}}}$$

### Q45
#### Solution

La compression $1\to2$ est adiabatique, donc l’augmentation d’enthalpie massique est égale au travail indiqué reçu :

$$\boxed{w_i=h_2-h_1=+40\ \mathrm{kJ\,kg^{-1}}}$$

### Q46
#### Solution

La détente étant sans travail, le travail du cycle est celui du compresseur. L’efficacité vaut :

$$\boxed{e=\frac{q_f}{w_i}=\frac{146}{40}\simeq3{,}65}$$

Elle est inférieure à la limite de Carnot trouvée en Q37.

### Q47
#### Solution

La puissance extraite est positive en tant que puissance reçue par le fluide à l’évaporateur. Avec $D_m=0{,}16\ \mathrm{kg\,s^{-1}}$ :

$$\boxed{P_{\mathrm{th},f}=D_m(h_1-h_6)\simeq23\ \mathrm{kW}}$$

## Bilan

Le pompage demande environ **$0{,}43\ \mathrm{kW}$ électriques**. L’eau contient **$(12{,}0\pm1{,}2)\ \mathrm{mg\,L^{-1}}$ de dioxygène dissous**, au-dessus du seuil imposé. La perte thermique du mur étudié est d’environ **$5{,}4\ \mathrm{kW}$**. La chambre froide dispose d’une puissance frigorifique d’environ **$23\ \mathrm{kW}$**, avec un COP de **$3{,}65$**. Le bilan du fluide se ferme bien : $146-186+40=0$ en $\mathrm{kJ\,kg^{-1}}$.
