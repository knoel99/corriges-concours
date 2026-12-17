# Mines-Ponts MP — Chimie 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve étudie le béton à quatre échelles : le bilan thermique de la prise, la composition de l'eau interstitielle, la transformation de la portlandite en calcite et la corrosion des armatures en fer. Elle comporte 22 questions, à traiter en 1 h 30 sans calculatrice. Le tracé conductimétrique n'étant pas lisible dans l'extrait, on note $v_E$ l'abscisse de son minimum sans lui attribuer de valeur mesurée.

## A) Prise d'un béton

### Q1
#### Solution

Les masses molaires du silicate et de l'eau sont respectivement $228\,\mathrm{g\,mol^{-1}}$ et $18\,\mathrm{g\,mol^{-1}}$. Les quantités initiales, obtenues par $n=m/M$, sont donc $1{,}00\,\mathrm{mol}$ de silicate et $5{,}0\,\mathrm{mol}$ d'eau. Il faut trois moles d'eau par mole de silicate : **le ciment est limitant**. Pour l'équation (1) telle qu'elle est écrite, l'avancement final est $\xi_f=0{,}50\,\mathrm{mol}$.

| Espèce | Quantité finale |
|---|---:|
| $\mathrm{Ca_3SiO_5(s)}$ | $0$ |
| $\mathrm{H_2O(l)}$ | $2{,}0\,\mathrm{mol}$ |
| $\mathrm{Ca_3Si_2O_7\cdot 3H_2O(s)}$ | $0{,}50\,\mathrm{mol}$ |
| $\mathrm{Ca(OH)_2(s)}$ | $1{,}50\,\mathrm{mol}$ |

### Q2
#### Solution

À pression constante, l'adiabaticité impose $\Delta H=0$ pour l'ensemble. On décompose la transformation en une réaction à la température initiale, suivie de l'échauffement du mélange final. Sa capacité thermique, supposée constante sur $15{,}0\,\mathrm K$, vaut

$$
\begin{aligned}
C_{p,f}&=\sum_i n_{i,f}C_{p,m,i}\\
&=(0{,}50\times340+1{,}50\times80+2{,}0\times75)\,\mathrm{J\,K^{-1}}\\
&=440\,\mathrm{J\,K^{-1}}.
\end{aligned}
$$

Le bilan est $\xi_f\Delta_\mathrm rH^\circ+C_{p,f}\Delta T=0$. Ainsi, **pour une mole d'avancement de (1)** :

$$\boxed{\Delta_\mathrm rH^\circ\simeq-13{,}2\,\mathrm{kJ\,mol^{-1}}}$$

## B) Basicité d'un béton

### Q3
#### Solution

Le titrage met en jeu la neutralisation

$$\mathrm{H_3O^+(aq)+OH^-(aq)\longrightarrow 2H_2O(l)}.$$

C'est l'inverse de l'autoprotolyse de l'eau. Sa constante à $298\,\mathrm K$ est donc $\boxed{K^\circ=1/K_\mathrm e\simeq10^{14}}$.

### Q4
#### Solution

À l'équivalence, la quantité d'acide versée est égale à la quantité initiale d'ions hydroxyde : $[\mathrm{OH^-}]_0 V_0=cv_E$. Avec $c^\circ=1\,\mathrm{mol\,L^{-1}}$, dans le modèle des solutions diluées à $298\,\mathrm K$,

$$
\begin{aligned}
\mathrm{pH}_0&=\mathrm pK_\mathrm e+\log_{10}\!\left(\frac{cv_E}{c^\circ V_0}\right)\\
&=11{,}70+\log_{10}\!\left(\frac{v_E}{1\,\mathrm{mL}}\right).
\end{aligned}
$$

**C'est le volume à la cassure des deux droites qui fixe le pH numérique.** Sa lecture n'est pas possible sur l'extrait. Le produit de solubilité ne remplace pas cette mesure : rien n'impose que le prélèvement soit saturé.

### Q5
#### Solution

Avant l'équivalence, les ions $\mathrm{H_3O^+}$ versés sont consommés. Chaque ion $\mathrm{OH^-}$ neutralisé est remplacé en solution par un ion $\mathrm{Cl^-}$ moins conducteur. La quantité d'ions calcium ne change pas. La conductivité **diminue**.

À l'équivalence, la conductivité est **minimale mais non nulle**, puisque les ions $\mathrm{Ca^{2+}}$ et $\mathrm{Cl^-}$ sont présents. Au-delà, les ions $\mathrm{Cl^-}$ et $\mathrm{H_3O^+}$ ajoutés restent en solution ; l'ion oxonium étant particulièrement conducteur, la conductivité **augmente avec une pente plus forte en valeur absolue**. Les deux branches sont assimilables à des droites car le volume versé est petit devant $V_0$.

### Q6
#### Solution

Notons $p_1$ la pente avant l'équivalence et $p_2$ la pente après. À dilution négligeable, la loi de Kohlrausch donne un facteur commun $c/V_0$ dans les deux pentes. Leur rapport est donc

$$
\begin{aligned}
\frac{p_2}{p_1}
&=\frac{\Lambda^0_{\mathrm{H_3O^+}}+\Lambda^0_{\mathrm{Cl^-}}}
{\Lambda^0_{\mathrm{Cl^-}}-\Lambda^0_{\mathrm{OH^-}}}\\
&=\frac{35{,}0+7{,}6}{7{,}6-19{,}8}.
\end{aligned}
$$

$$\boxed{\frac{p_2}{p_1}\simeq-3{,}49}$$

Dans l'ordre inverse, $p_1/p_2\simeq-0{,}286$. Sur le graphique, il faut mesurer $\Delta\sigma/\Delta v$ sur chacune des branches : pour une même largeur en volume, la montée doit être environ $3{,}5$ fois plus grande que la descente. La vérification expérimentale chiffrée n'est pas accessible sur l'extrait.

### Q7
#### Solution

Le pH décroît depuis la valeur de Q4, chute rapidement au voisinage de $v_E$, puis décroît plus lentement en milieu acide. À l'équivalence, les ions calcium et chlorure sont spectateurs dans le modèle retenu ; l'autoprotolyse de l'eau impose $\boxed{\mathrm{pH}_E=7{,}0}$ à $298\,\mathrm K$.

```text
pH
 ↑
 │ ●──────╮
 │        │
7│········●
 │        │
 │        ╰────────
 └────────┬─────────→ v
          vE
```

## C) Carbonatation d'un béton

### Q8
#### Solution

Les sous-couches se remplissent par $n+\ell$ croissant, puis par $n$ croissant en cas d'égalité (Klechkowski). Une orbitale contient au plus deux électrons, de spins opposés (Pauli). Dans une sous-couche, les orbitales de même énergie sont occupées d'abord séparément, à spins parallèles (Hund).

Pour le calcium, $Z=20$ :

$$\boxed{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2}$$

La perte des deux électrons externes $4s$ donne à $\mathrm{Ca^{2+}}$ la configuration à couches remplies de l'argon. Une troisième ionisation devrait arracher un électron de cœur, beaucoup plus lié.

### Q9
#### Solution

Pour chaque couple, le rapport des concentrations de la base et de l'acide vaut $10^{\mathrm{pH}-\mathrm pK_a}$. Les deux formes sont en concentrations égales à leur frontière.

| Domaine de pH | Forme prédominante |
|---|---|
| $\mathrm{pH}<6{,}4$ | $\mathrm{H_2CO_3}$, notation de la forme $\mathrm{CO_2,H_2O}$ |
| $6{,}4<\mathrm{pH}<10{,}4$ | $\mathrm{HCO_3^-}$ |
| $\mathrm{pH}>10{,}4$ | $\mathrm{CO_3^{2-}}$ |

**Le carbonate prédomine dans l'eau fortement alcaline du béton sain.** Pour le titrage de B, la condition $\mathrm{pH}_0>10{,}4$ équivaut, d'après Q4, à $v_E>0{,}050\,\mathrm{mL}$. À titre de contrôle du domaine de pH, une eau en équilibre avec la portlandite seule aurait $[\mathrm{OH^-}]/c^\circ=(2K_s)^{1/3}$ par électroneutralité, soit un pH voisin de $12{,}3$.

### Q10
#### Solution

On additionne la dissolution de la portlandite et la précipitation de la calcite :

$$\mathrm{Ca(OH)_2(s)+CO_3^{2-}(aq)\rightleftharpoons CaCO_3(s)+2OH^-(aq)}.$$

La constante de cet échange est

$$
\begin{aligned}
K^\circ&=\frac{K_s(\mathrm{Ca(OH)_2})}{K_s(\mathrm{CaCO_3})}\\
&=\frac{5\times10^{-6}}{3\times10^{-9}}\\
&\simeq1{,}7\times10^3.
\end{aligned}
$$

**L'échange est thermodynamiquement favorisé dans le sens de la formation de calcite** ($\Delta_\mathrm rG^\circ<0$). Pour des activités données, le sens direct est celui de l'évolution si $a_{\mathrm{OH^-}}^2/a_{\mathrm{CO_3^{2-}}}<K^\circ$.

### Q11
#### Solution

Pour la dissolution $\mathrm{CaCO_3(s)\rightleftharpoons Ca^{2+}(aq)+CO_3^{2-}(aq)}$, la loi de Hess donne

$$\Delta_\mathrm{diss}H^\circ=\big[-543-677-(-1207)\big]\,\mathrm{kJ\,mol^{-1}}=-13\,\mathrm{kJ\,mol^{-1}}.$$

Sur un intervalle de température modéré et sans changement de phase, on néglige la variation de cette enthalpie. La loi de van 't Hoff intégrée entre $T_0=298\,\mathrm K$ et $T$ donne

$$\boxed{\ln\!\frac{K_s(T)}{K_s(T_0)}=\frac{\Delta_\mathrm{diss}H^\circ}{R}\left(\frac{1}{T_0}-\frac{1}{T}\right)}.$$

La dissolution étant exothermique, $K_s$ diminue lorsque $T$ augmente. **La calcite est plus soluble à froid**, à conditions de spéciation comparables.

### Q12
#### Solution

Pour la même dissolution, l'entropie standard de réaction est

$$\Delta_\mathrm{diss}S^\circ=(-53-57-93)\,\mathrm{J\,K^{-1}\,mol^{-1}}=-203\,\mathrm{J\,K^{-1}\,mol^{-1}}.$$

À $298\,\mathrm K$,

$$
\begin{aligned}
\Delta_\mathrm{diss}G^\circ&=\Delta_\mathrm{diss}H^\circ-T\Delta_\mathrm{diss}S^\circ\\
&\simeq+47{,}5\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}
$$

Il en résulte $\ln K_s=-\Delta_\mathrm{diss}G^\circ/(RT)\simeq-19{,}2$, soit $\boxed{K_s\simeq4{,}6\times10^{-9}}$, du même ordre que $3\times10^{-9}$.

### Q13
#### Solution

**Le test du dioxyde de carbone à l'eau de chaux** utilise cette différence de solubilité. La solution d'hydroxyde de calcium, initialement limpide, se trouble par formation d'un précipité blanc :

$$\mathrm{Ca^{2+}(aq)+2OH^-(aq)+CO_2(aq)\longrightarrow CaCO_3(s)+H_2O(l)}.$$

### Q14
#### Solution

Une forme de Lewis de l'ion carbonate est

$$\left[\,\mathrm{O}^{-}{-}\mathrm C({=}\mathrm O){-}\mathrm{O}^{-}\,\right]^{2-}.$$

Chaque oxygène lié par une liaison simple porte trois doublets non liants ; celui lié par une liaison double en porte deux. Les trois positions de la double liaison donnent trois formes mésomères équivalentes. L'ion est trigonal plan, avec trois liaisons équivalentes à $120^\circ$. Leurs dipôles se compensent : **l'ion ne présente pas de moment dipolaire permanent rapporté à son centre**.

### Q15
#### Solution

La masse d'une unité de formule vaut $M(\mathrm{CaCO_3})/N_A$, avec $M(\mathrm{CaCO_3})=0{,}100\,\mathrm{kg\,mol^{-1}}$. Le volume formulaire de la calcite est donc

$$
\begin{aligned}
V_{\mathrm{cal}}&=\frac{M(\mathrm{CaCO_3})}{\rho N_A}\\
&=\frac{0{,}100}{2{,}7\times10^3\times6{,}0\times10^{23}}\,\mathrm{m^3}.
\end{aligned}
$$

$$\boxed{V_{\mathrm{cal}}\simeq6{,}2\times10^{-29}\,\mathrm{m^3}}$$

### Q16
#### Solution

Le réseau hexagonal de calcium admet pour motif plan primitif un losange de côté $a=0{,}36\,\mathrm{nm}$ et d'angle $60^\circ$, contenant en propre un atome de calcium. Avec une hauteur $h=0{,}49\,\mathrm{nm}$ par feuillet, le volume par calcium, donc par formule $\mathrm{Ca(OH)_2}$, est

$$
\begin{aligned}
V_{\mathrm{port}}&=a^2 h\sin 60^\circ\\
&\simeq0{,}055\,\mathrm{nm^3}.
\end{aligned}
$$

$$\boxed{V_{\mathrm{port}}\simeq5{,}5\times10^{-29}\,\mathrm{m^3}}$$

Un calcium est conservé par formule lors de la carbonatation. Avec les valeurs non arrondies, $(V_{\mathrm{cal}}-V_{\mathrm{port}})/V_{\mathrm{port}}\simeq0{,}12$ : **le volume de solide correspondant augmente d'environ 12 %**.

## D) Corrosion d'un béton armé

### Q17
#### Solution

- $\mathrm{Fe(s)}$ : degré **0**.
- $\mathrm{FeOOH(s)}$, écrit $\mathrm{FeO(OH)}$ : un oxyde et un hydroxyde portent au total trois charges négatives ; le fer est **au degré $+\mathrm{III}$**.
- $\mathrm{Fe_3O_4(s)}$ : les trois fers compensent la charge $-8$ des oxygènes ; il y a **un fer $+\mathrm{II}$ et deux fers $+\mathrm{III}$** par formule, soit un degré moyen de $+8/3$.

### Q18
#### Solution

À pH fixé, augmenter le potentiel favorise le fer le plus oxydé. À degré d'oxydation fixé, l'acidification favorise la dissolution des oxydes ou oxyhydroxydes. Ces règles attribuent les domaines par leur position :

| Position dans le diagramme $E$–pH | Espèce |
|---|---|
| En bas, aux potentiels les plus réducteurs | $\mathrm{Fe(s)}$ |
| Du côté acide, au-dessus du métal et sous le domaine ferrique | $\mathrm{Fe^{2+}(aq)}$ |
| En haut, du côté le plus acide | $\mathrm{Fe^{3+}(aq)}$ |
| En haut, à droite du domaine de $\mathrm{Fe^{3+}}$ | $\mathrm{FeOOH(s)}$ |
| Du côté basique, entre le métal et $\mathrm{FeOOH}$ | $\mathrm{Fe_3O_4(s)}$ |

### Q19
#### Solution

En milieu fortement basique désaéré, on considère la réduction de l'eau en dihydrogène, et non celle du dioxygène. Le produit solide associé à l'oxydation du fer dans ces conditions est la magnétite. Les demi-équations sont

$$\mathrm{3Fe(s)+8OH^-(aq)\longrightarrow Fe_3O_4(s)+4H_2O(l)+8e^-},$$

$$\mathrm{8H_2O(l)+8e^-\longrightarrow 4H_2(g)+8OH^-(aq)}.$$

Après simplification :

$$\boxed{\mathrm{3Fe(s)+4H_2O(l)\longrightarrow Fe_3O_4(s)+4H_2(g)}}$$

### Q20
#### Solution

**Il s'agit de passivation.** Dans le milieu alcalin du béton sain, une couche d'oxyde ou d'oxyhydroxyde de fer adhérente et suffisamment compacte protège le métal. Elle ralentit fortement les échanges à l'interface et la poursuite de l'oxydation. Ce n'est pas une immunité thermodynamique du fer.

### Q21
#### Solution

La branche anodique, de courant positif croissant avec $E$, correspond à $\mathrm{Fe(s)\longrightarrow Fe^{2+}(aq)+2e^-}$. La branche cathodique, de courant négatif dont le module augmente quand $E$ diminue, correspond à $\mathrm{2H_2O(l)+2e^-\longrightarrow H_2(g)+2OH^-(aq)}$.

```text
 j
 ↑                                ╱  fer
 │                             ╱
+jcor ······················●
 │               ________╱  ⋮
 0──────────────────────────┼─────────────→ E
 │                          ⋮      ______  eau
−jcor ······················●───╱
 │                       ╱
 │                     ╱
                            Ecor
```

À circuit ouvert, le courant total est nul. **$E_\mathrm{cor}$ est l'abscisse commune à laquelle les deux courants partiels sont opposés** ; leur module commun est la densité de courant de corrosion :

$$\boxed{j_\mathrm{cor}=j_\mathrm{a}(E_\mathrm{cor})=-j_\mathrm{c}(E_\mathrm{cor})}.$$

### Q22
#### Solution

On trace $y=\log_{10}(|j|/(1\,\mathrm{A\,m^{-2}}))$ en fonction de $u=E/(1\,\mathrm V)$. Les trois premiers points donnent une pente de $+2$ ; les trois derniers, une pente de $-4$. Les droites de Tafel correspondantes sont

$$
\begin{aligned}
y_\mathrm a&=2u-4{,}3,\\
y_\mathrm c&=-4u-6{,}5.
\end{aligned}
$$

À l'intersection des droites prolongées, les modules des courants sont égaux. On obtient $6u=-2{,}2$ et $y_\mathrm{cor}\simeq-5{,}03$. D'où

$$\boxed{E_\mathrm{cor}\simeq-0{,}37\,\mathrm V}$$

$$\boxed{j_\mathrm{cor}\simeq9{,}3\times10^{-6}\,\mathrm{A\,m^{-2}}}.$$

## Bilan

La prise libère de la chaleur et forme de la portlandite, qui confère son alcalinité à l'eau interstitielle. Le dioxyde de carbone dissous consomme cette réserve de basicité en formant de la calcite, dont le volume par calcium est supérieur à celui de la portlandite. La baisse de pH peut compromettre la passivation des armatures. Pour le fer qui se dissout, l'égalité des courants partiels en module permet de caractériser la corrosion, même à courant extérieur nul.
