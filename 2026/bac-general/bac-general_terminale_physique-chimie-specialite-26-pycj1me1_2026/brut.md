# Bac général Terminale — Physique-chimie (spécialité) — 26-PYCJ1ME1 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/eb0f952107f28366006ea2ce89be15be33d831e7#diff-730f93a3f45efd63245a56cce628c671e87ef7c6d25a06753e2cc2ff7b2aa01b) |

## Présentation du sujet

L’épreuve du mardi 16 juin 2026 dure 3 h 30. La calculatrice est autorisée en mode examen actif ou sans mémoire, de type collège. La page 13, qui contient les annexes A1 et A2, est à rendre avec la copie. Les trois exercices sont indépendants et totalisent 41 questions.

- **Étude d’un lave-linge (11 points)** — Remplissage de la cuve, circuit de temporisation et chauffage de l’eau.
- **L’odeur de Jasmin (4 points)** — Cinétique et rendement de la synthèse d’un ester.
- **Coloration de la laine (5 points)** — Mécanisme de synthèse, couleur du produit et contrôle de la concentration d’un vinaigre par titrage.

## Exercice 1 – Étude d’un lave-linge (11 points)

### 1. Remplissage de la cuve

### Q1

#### Solution

En négligeant le faible volume d’eau qui entre dans la chambre de compression, le volume à admettre est $a^3/2$. Le débit est constant, d’où

$$
\Delta t_1 = \frac{a^3}{2D_v}
$$

Avec $a = 0{,}600\,\mathrm{m}$ et $D_v = 12\times10^{-3}\,\mathrm{m^3\,min^{-1}}$, on obtient

$$
\boxed{\Delta t_1 = 9{,}0\,\mathrm{min}}
$$

### Q2

#### Solution

L’eau qui pénètre dans la chambre réduit le volume $V$ de l’air enfermé. Pour ce gaz parfait, $PV=nRT$. La quantité de matière $n$ et la température absolue $T$ restent constantes. **La pression augmente quand le volume diminue.**

### Q3

#### Solution

L’eau occupe un cylindre de rayon $r$ et de hauteur $h$ dans le volume initialement occupé par l’air. Le volume d’air restant est

$$
\boxed{V_2 = V_0-\pi r^2 h}
$$

### Q4

#### Solution

À quantité de matière et température constantes, la loi des gaz parfaits donne

$$
P_2 V_2 = P_0 V_0
$$

En remplaçant $V_2$, on obtient

$$
\boxed{P_2 = \frac{P_0 V_0}{V_0-\pi r^2 h}}
$$

On soustrait ensuite $P_0$.

$$
\Delta P = P_0\left(\frac{V_0}{V_0-\pi r^2h}-1\right)
$$

La réduction au même dénominateur donne

$$
\boxed{\Delta P = P_0\frac{\pi r^2h}{V_0-\pi r^2h}}
$$

### Q5

#### Solution

Avec $r = 3{,}0\times10^{-2}\,\mathrm{m}$ et $h = 5{,}0\times10^{-3}\,\mathrm{m}$, le volume d’eau entré dans la chambre est

$$
\pi r^2h \simeq 1{,}41\times10^{-5}\,\mathrm{m^3}
$$

On utilise $V_0 = 5{,}0\times10^{-4}\,\mathrm{m^3}$ et $P_0 = 1{,}01\times10^5\,\mathrm{Pa}$ dans l’expression de Q4.

$$
\boxed{\Delta P \simeq 2{,}9\times10^3\,\mathrm{Pa}}
$$

La surpression au seuil du test est **environ vingt fois celle d’un cycle normal**, qui vaut $150\,\mathrm{Pa}$.

### Q6

#### Solution

Les points A et B sont aux interfaces entre l’eau et l’air. En A, l’eau est à la pression $P_0$. En B, elle est à la pression $P_2$. Par rapport au fond commun pris comme origine des altitudes, A est à $a/2$ et B à $h$. La statique de l’eau entre ces deux points donne

$$
P_0+\rho_{\mathrm{eau}}g\frac{a}{2} = P_2+\rho_{\mathrm{eau}}gh
$$

La surpression vaut donc

$$
\Delta P = \rho_{\mathrm{eau}} g\left(\frac{a}{2}-h\right)
$$

La différence d’altitude est de $0{,}295\,\mathrm{m}$. On retrouve

$$
\boxed{\Delta P \simeq 2{,}9\times10^3\,\mathrm{Pa}}
$$

### Q7

#### Solution

Si $H$ est la hauteur d’eau dans la cuve, l’écart d’altitude entre les interfaces est approximativement $H$, puisque $h$ est négligeable. La loi hydrostatique donne

$$
H \simeq \frac{\Delta P}{\rho_{\mathrm{eau}}g}
$$

Avec $150\,\mathrm{Pa}$, on trouve $H \simeq 1{,}53\times10^{-2}\,\mathrm{m}$. La surface du fond vaut $a^2$.

$$
V_{\mathrm{eau}} \simeq \frac{a^2\Delta P}{\rho_{\mathrm{eau}}g}
$$

Le volume obtenu est d’environ $5{,}5\times10^{-3}\,\mathrm{m^3}$, soit **$5{,}5\,\mathrm{L}$**.

### 2. Durée de temporisation

### Q8

#### Solution

En position 1, avec le courant $i$ orienté dans le sens de la charge, la loi des mailles donne

$$
E = u_R(t)+u_C(t)
$$

En convention récepteur pour les deux dipôles, on a

$$
u_R(t) = Ri(t)
$$

$$
i(t) = C\frac{\mathrm d u_C}{\mathrm dt}(t)
$$

Par substitution, il vient

$$
\boxed{u_C(t)+RC\frac{\mathrm d u_C}{\mathrm dt}(t) = E}
$$

### Q9

#### Solution

Pour la forme proposée, les deux contributions au membre de gauche sont

$$
u_C(t) = A(1-\mathrm e^{-t/\tau})
$$

$$
RC\frac{\mathrm d u_C}{\mathrm dt}(t) = A\,\mathrm e^{-t/\tau}
$$

Leur somme vaut $A$, puisque $\tau=RC$. L’équation de Q8 donne **$A=E$**.

### Q10

#### Solution

Par la loi des mailles, $u_R$ est la différence entre la tension d’alimentation et celle du condensateur. Avec la valeur de $A$ trouvée en Q9,

$$
u_R(t) = E-E(1-\mathrm e^{-t/\tau})
$$

$$
\boxed{u_R(t) = E\,\mathrm e^{-t/\tau}}
$$

### Q11

#### Solution

Au seuil, $u_R(t_{\mathrm{seuil}})$ vaut $E/3$. Après division par $E$, il reste

$$
\mathrm e^{-t_{\mathrm{seuil}}/\tau} = \frac{1}{3}
$$

En prenant le logarithme népérien,

$$
-\frac{t_{\mathrm{seuil}}}{\tau} = -\ln 3
$$

On en déduit

$$
\boxed{t_{\mathrm{seuil}} = \tau\ln 3}
$$

### Q12

#### Solution

La résistance idéale pour la durée visée s’obtient avec

$$
R_{\mathrm{cible}} = \frac{\Delta t_2}{C\ln 3}
$$

Pour $30\,\mathrm{s}$ et $4{,}70\times10^{-3}\,\mathrm{F}$, elle vaut environ $5{,}8\,\mathrm{k}\Omega$. Les durées calculées avec $\Delta t_2=RC\ln 3$ sont

$$
\begin{array}{c|c}
\text{Résistance} & \text{Durée} \\
\hline
470\,\Omega & 2{,}4\,\mathrm{s} \\
5{,}0\,\mathrm{k}\Omega & 26\,\mathrm{s} \\
100\,\mathrm{k}\Omega & 5{,}2\times10^2\,\mathrm{s}
\end{array}
$$

On choisit **$R_2=5{,}0\,\mathrm{k}\Omega$**, qui donne la durée la plus proche de $30\,\mathrm{s}$.

### Q13

#### Solution

Sur la figure 3, la tension initiale est **d’environ $4{,}5\,\mathrm{V}$**. Le condensateur a été chargé à la tension $E$ et conserve cette tension à l’instant du basculement. En position 2, la maille de décharge contient $R$ et $C$. Avec la flèche de $u_R$ de la figure 2, la loi des mailles à l’instant du basculement donne

$$
u_R(0^+)+u_C(0^+) = 0
$$

Dans cette convention, $u_R(0^+)=-4{,}5\,\mathrm{V}$. Le graphe positif est en accord avec le module de cette tension, qui correspond ici à une mesure avec la polarité inverse.

### Q14

#### Solution

La figure 3 représente la valeur absolue de la tension de décharge. Elle décroît exponentiellement et vérifie

$$
|u_R(\tau_{\mathrm{exp}})| = \frac{|u_R(0^+)|}{\mathrm e}
$$

Le niveau à repérer vaut donc environ $1{,}66\,\mathrm{V}$. L’horizontale à cette tension coupe le tracé à une abscisse **$\tau_{\mathrm{exp}}\simeq 24\,\mathrm{s}$**. La valeur théorique $\tau=RC$ est de $23{,}5\,\mathrm{s}$ avec les valeurs nominales. Les deux estimations concordent à la précision de la lecture graphique.

### 3. Chauffage de l’eau

### Q15

#### Solution

Les trois modes sont **la conduction, la convection et le rayonnement**. Le **rayonnement** est négligeable ici devant les échanges par contact avec l’eau et par mise en mouvement de celle-ci.

### Q16

#### Solution

Avec $m_{\mathrm{eau}}=\rho_{\mathrm{eau}}V_{\mathrm{eau}}$, le transfert thermique reçu par l’eau vaut

$$
Q = \rho_{\mathrm{eau}} V_{\mathrm{eau}} c_{\mathrm{eau}}(\theta_f-\theta_0)
$$

Le volume donné pour cette partie est $5{,}7\times10^{-3}\,\mathrm{m^3}$. L’écart de température vaut $10\,\mathrm{K}$. On obtient

$$
\boxed{Q \simeq 2{,}4\times10^5\,\mathrm{J}}
$$

Cela représente **$0{,}24\,\mathrm{MJ}$**.

### Q17

#### Solution

Le thermoplongeur cède à l’eau un flux thermique constant égal à $P_{\text{él}}$. La durée de chauffe vaut

$$
\Delta t_3 = \frac{Q}{P_{\text{él}}}
$$

Pour $P_{\text{él}}=2\,000\,\mathrm{W}$, on trouve environ $119\,\mathrm{s}$, soit **$\Delta t_3\simeq 2{,}0\,\mathrm{min}$**.

### Q18

#### Solution

À la fin de la chauffe, $\theta_{\mathrm{eau}}=\theta_f$. En isolant la température du thermoplongeur dans la relation donnée, avec $\Phi=P_{\text{él}}$, on obtient

$$
\theta_{\mathrm{thermo}} = \theta_f+\frac{P_{\text{él}}}{h_c S}
$$

Avec le coefficient $h_{c,0}$, l’écart de température vaut $100\,\mathrm{K}$. **Sans brassage, le thermoplongeur atteint environ $130\,^\circ\mathrm C$.**

Avec le coefficient $h'_{c,0}$, l’écart vaut $25\,\mathrm{K}$. **Avec brassage, il atteint environ $55\,^\circ\mathrm C$.**

### Q19

#### Solution

Sur la figure 4, l’horizontale à $30\,^\circ\mathrm C$ rencontre la courbe en trait plein vers **$120\,\mathrm{s}$**, entre les graduations 100 et 150 s. À cette date, la courbe en trait plein de la figure 5 donne **environ $56\,^\circ\mathrm C$** pour le thermoplongeur. C’est proche des $55\,^\circ\mathrm C$ calculés en Q18 pour le cas avec brassage.

### Q20

#### Solution

Sur la figure 4, l’horizontale à $30\,^\circ\mathrm C$ donne environ $120\,\mathrm{s}$ sans tartre et $135\,\mathrm{s}$ pour la courbe en pointillés, avec tartre. À puissance électrique constante, l’énergie consommée vaut $E_{\text{él}}=P_{\text{él}}t$. L’augmentation relative vaut donc

$$
\frac{E_{\mathrm{avec}}-E_{\mathrm{sans}}}{E_{\mathrm{sans}}} = \frac{t_{\mathrm{avec}}-t_{\mathrm{sans}}}{t_{\mathrm{sans}}}
$$

Avec ces lectures arrondies, on trouve $15/120$, soit $12{,}5\,\%$. Une hausse de $15\,\%$ correspondrait à une durée de $1{,}15\times120=138\,\mathrm{s}$ avec tartre. L’écart de $3\,\mathrm{s}$ avec la lecture représente moins d’un demi-carreau, puisque cinq carreaux séparent 100 et 150 s. **Le graphique est donc compatible avec la hausse d’environ $15\,\%$ annoncée.**

## Exercice 2 - L’odeur de Jasmin (4 points)

### Q1

#### Solution

La formule semi-développée, avec le groupe caractéristique encadré, s’écrit

$$
\mathrm{CH_3{-}}\boxed{\mathrm{C({=}O){-}O}}\mathrm{{-}CH_2{-}}\hspace{-1.25em}
\begin{array}{c}
\mathrm{HC{=}CH} \\[-0.18em]
/\qquad\backslash \\[-0.15em]
\phantom{\mathrm H}\mathrm{C}\hspace{2.55em}\mathrm{CH} \\[-0.18em]
\backslash\!\!\backslash\hspace{1.65em}/\!\!/ \\[-0.18em]
\mathrm{HC{-}CH}
\end{array}
$$

Le fragment $\mathrm{C_6H_5}$ représente le cycle benzénique relié au $\mathrm{CH_2}$. La famille fonctionnelle est celle des **esters**.

### Q2

#### Solution

L’étape C est une **trempe**. Le refroidissement et la dilution provoqués par l’eau glacée ralentissent fortement l’estérification. La quantité d’acide dosée représente ainsi celle présente à la date de la trempe.

### Q3

#### Solution

On note $x(t)$ l’avancement dans un tube à la date $t$. L’équation indique que chaque mole d’acide consommée forme une mole d’ester. Comme il y a initialement zéro mole d’ester, on a

$$
n_{\mathrm{EB}}(t) = x(t)
$$

La quantité d’acide restante vaut

$$
n_{\mathrm{ac}}(t) = n_{0,\mathrm{ac}}-x(t)
$$

D’où

$$
\boxed{n_{\mathrm{ac}}(t) = n_{0,\mathrm{ac}}-n_{\mathrm{EB}}(t)}
$$

### Q4

#### Solution

Le tube contient un volume d’acide $V_{\mathrm{ac}}=0{,}25 V$, soit $0{,}50\,\mathrm{mL}$. La quantité de matière initiale vaut

$$
n_{0,\mathrm{ac}} = \frac{\rho_{\mathrm{ac}} V_{\mathrm{ac}}}{M_{\mathrm{ac}}}
$$

Avec $\rho_{\mathrm{ac}}=1{,}05\,\mathrm{g\,mL^{-1}}$ et $M_{\mathrm{ac}}=60{,}1\,\mathrm{g\,mol^{-1}}$, on obtient **$n_{0,\mathrm{ac}}\simeq 8{,}7\times10^{-3}\,\mathrm{mol}$**, soit la valeur `0.0087` du programme.

### Q5

#### Solution

D’après Q3, pour chaque indice `i`, la quantité d’ester est la différence entre la quantité d’acide initiale et celle qui reste à la date correspondante.

```python
n_EB[i] = n_0ac - n_ac[i]
```

### Q6

#### Solution

Le **temps de demi-réaction** est la durée au bout de laquelle l’avancement atteint la moitié de sa valeur finale. Ici $x(t)=n_{\mathrm{EB}}(t)$. La fin du tracé de l’annexe A1 donne une quantité finale voisine de $5{,}8\times10^{-3}\,\mathrm{mol}$.

On trace l’horizontale à $2{,}9\times10^{-3}\,\mathrm{mol}$ sur l’annexe et on projette l’intersection avec la courbe sur l’axe des temps. Le point recherché est entre les deux premiers points mesurés. Une interpolation donne **$t_{1/2}\simeq 2{,}5\,\mathrm{min}$**.

### Q7

#### Solution

À volume constant, la vitesse volumique d’apparition est la dérivée temporelle de la concentration en ester.

$$
\boxed{v_{\mathrm{EB}}(t) = \frac{1}{V}\frac{\mathrm d n_{\mathrm{EB}}}{\mathrm dt}(t)}
$$

### Q8

#### Solution

Sur l’annexe A1, on trace une courbe lisse passant par l’origine et suivant les premiers points, puis sa tangente à l’origine. Pour estimer cette tangente, on peut calculer la pente de la sécante entre l’origine et le point à $2{,}0\,\mathrm{min}$. Elle vaut $1{,}30\,\mathrm{mmol\,min^{-1}}$. Entre ce point et celui à $5{,}5\,\mathrm{min}$, la pente vaut $0{,}57\,\mathrm{mmol\,min^{-1}}$.

En extrapolant linéairement ces pentes depuis les milieux des intervalles jusqu’à $t=0$, on estime la pente initiale à environ $1{,}6\,\mathrm{mmol\,min^{-1}}$.

La tangente ainsi estimée se trace de l’origine au point d’abscisse $3{,}0\,\mathrm{min}$ et d’ordonnée proche de $4{,}7\times10^{-3}\,\mathrm{mol}$. On divise sa pente par $V=2{,}0\times10^{-3}\,\mathrm L$.

$$
\boxed{v_{\mathrm{EB}}(0) \simeq 0{,}8\,\mathrm{mol\,L^{-1}\,min^{-1}}}
$$

### Q9

#### Solution

À $20\,\mathrm{min}$, la vitesse donnée est nettement inférieure à la vitesse initiale. **La concentration des réactifs** est un facteur cinétique. Au cours de la réaction, les réactifs sont consommés et leurs concentrations diminuent, ce qui contribue au ralentissement.

### Q10

#### Solution

On peut **retirer l’eau formée au fur et à mesure**. Cette élimination d’un produit favorise le sens de formation de l’ester et permet d’augmenter la quantité finale d’éthanoate de benzyle.

## Exercice 3 – Coloration de la laine (5 points)

### 1. Synthèse d’un « colorant acide »

### Q1

#### Solution

Un **intermédiaire réactionnel** est une espèce formée lors d’une étape d’un mécanisme et consommée lors d’une étape ultérieure. Elle disparaît du bilan global.

### Q2

#### Solution

Pour les trois étapes de l’annexe A2, on souligne **l’acide nitreux $\mathrm{HO{-}N{=}O}$**, produit à l’étape 1 et consommé à l’étape 2, puis **l’acide nitreux protoné $\mathrm{H_2O^{+}{-}N{=}O}$**, produit à l’étape 2 et consommé à l’étape 3.

Cette identification dépend du bilan considéré. Dans l’équation de la synthèse complète (p. 11), $\mathrm{HNO_2}$ figure parmi les réactifs. À cette échelle, les intermédiaires visibles sur l’annexe sont $\mathrm{H_2NO_2^+}$ et $\mathrm{NO^+}$, ce dernier étant formé à l’étape 3 puis consommé dans la suite de la synthèse.

### Q3

#### Solution

Le site **donneur** est l’oxygène chargé négativement sur la structure de l’ion nitrite donnée à l’étape 1. Il porte des doublets non liants et utilise l’un d’eux pour former une liaison. Le site **accepteur** est le proton $\mathrm H^+$, dont la lacune électronique est représentée par un rectangle vide sur l’annexe A2. Elle peut accueillir ce doublet.

### Q4

#### Solution

On reporte les flèches courbes suivantes sur les structures de l’annexe A2.

1. **Étape 1.** Un doublet non liant de l’oxygène $\mathrm O^-$ du nitrite pointe vers $\mathrm H^+$ pour former la liaison O–H.
2. **Étape 2.** Un doublet non liant de l’oxygène du groupe hydroxyle de $\mathrm{HO{-}N{=}O}$ pointe vers le second $\mathrm H^+$. Cet oxygène porte alors les deux hydrogènes et la charge positive.
3. **Étape 3.** Le doublet de la liaison entre N et l’oxygène protoné pointe vers cet oxygène, qui part sous forme d’eau. Simultanément, un doublet non liant de l’autre oxygène pointe vers la liaison N=O pour la transformer en liaison triple dans $\mathrm{N{\equiv}O^+}$.

### Q5

#### Solution

L’équation indique des coefficients stœchiométriques unitaires pour l’acide sulfanilique, le β-naphtol, l’acide nitreux et le colorant. L’acide nitreux est en excès. En utilisant $n=m/M$, on trouve environ $5{,}02\,\mathrm{mmol}$ d’acide sulfanilique et $4{,}99\,\mathrm{mmol}$ de β-naphtol. Ces valeurs intermédiaires montrent qu’avec les données nominales le β-naphtol fixe $x_{\max}$. L’acide sulfanilique et le β-naphtol sont donc en proportions pratiquement stœchiométriques.

$$
m_{\max} = \frac{m_{\beta\text{-naphtol}}}{M_{\beta\text{-naphtol}}}\,M_{\mathrm{colorant}}
$$

Avec $M_{\mathrm{colorant}}=328{,}3\,\mathrm{g\,mol^{-1}}$, on obtient **$m_{\max}\simeq 1{,}64\,\mathrm{g}$**, soit environ $1{,}6\,\mathrm{g}$ à deux chiffres significatifs.

### Q6

#### Solution

Le rendement est le rapport de la masse obtenue à la masse maximale théorique.

$$
\eta = \frac{m}{m_{\max}}
$$

Avec $m=1{,}53\,\mathrm{g}$ et la valeur de Q5 avant arrondi, on trouve **$\eta\simeq 93\,\%$**.

### Q7

#### Solution

Le maximum d’absorbance se situe vers $485\,\mathrm{nm}$, dans le domaine du bleu d’après le cercle chromatique fourni. La solution est donc de la couleur complémentaire du bleu, **orange**.

### 2. Étude du bain de teinture

### Q8

#### Solution

La réaction de titrage est

$$
\mathrm{CH_3COOH\,(aq)}+\mathrm{HO^-\,(aq)} \longrightarrow \mathrm{CH_3COO^-\,(aq)}+\mathrm{H_2O}\,(\ell)
$$

Les coefficients sont unitaires. À l’équivalence, si $C_{\mathrm d}$ est la concentration du vinaigre dilué,

$$
C_{\mathrm d}V_A = C_B V_{E1}
$$

Le vinaigre commercial est dix fois plus concentré. On en déduit

$$
C = 10\frac{C_BV_{E1}}{V_A}
$$

Le rapport des volumes vaut $1{,}35$ pour $V_{E1}=13{,}50\,\mathrm{mL}$ et $V_A=10{,}0\,\mathrm{mL}$. Avec $C_B=0{,}10\,\mathrm{mol\,L^{-1}}$, on retrouve **$C=1{,}350\,\mathrm{mol\,L^{-1}}$** dans le tableau.

### Q9

#### Solution

Pour les $n=12$ concentrations, on calcule la moyenne et l’écart-type expérimental.

$$
C_{\mathrm{moy}} = \frac{1}{n}\sum_i C_i
$$

$$
\sigma = \sqrt{\frac{\sum_i (C_i-C_{\mathrm{moy}})^2}{n-1}}
$$

Parmi les valeurs proposées, on retient **$C_{\mathrm{moy}}=1{,}3621\,\mathrm{mol\,L^{-1}}$** et **$\sigma=0{,}009\,\mathrm{mol\,L^{-1}}$**.

### Q10

#### Solution

On applique la relation fournie avec l’écart-type retenu en Q9.

$$
u(C_{\mathrm{moy}}) = \frac{\sigma}{\sqrt n}
$$

Avec $\sigma=0{,}009\,\mathrm{mol\,L^{-1}}$ et $n=12$, le calcul donne $2{,}6\times10^{-3}\,\mathrm{mol\,L^{-1}}$. À un chiffre significatif, cela donne **$u(C_{\mathrm{moy}})=0{,}003\,\mathrm{mol\,L^{-1}}$**. On arrondit la moyenne au millième.

$$
\boxed{C_{\mathrm{exp}} = (1{,}362\pm 0{,}003)\,\mathrm{mol\,L^{-1}}}
$$

### Q11

#### Solution

L’écart normalisé par rapport à la valeur de l’étiquette est

$$
z = \frac{|C_{\mathrm{exp}}-C_0|}{u(C_{\mathrm{moy}})}
$$

Avec la valeur centrale $1{,}362\,\mathrm{mol\,L^{-1}}$ et $C_0=1{,}360\,\mathrm{mol\,L^{-1}}$, il vaut environ $0{,}67$. Il est inférieur à $2$. **La concentration mesurée est compatible avec celle de l’étiquette.**

## Bilan

- Le test de remplissage conduit à une surpression d’environ $2{,}9\,\mathrm{kPa}$. En cycle normal, la cuve contient environ $5{,}5\,\mathrm L$.
- Une résistance de $5{,}0\,\mathrm{k}\Omega$ donne une temporisation d’environ $26\,\mathrm s$. Il faut environ deux minutes pour chauffer l’eau à $30\,^\circ\mathrm C$. Le tartre allonge ce chauffage et augmente l’énergie consommée.
- L’avancement de l’estérification se déduit de la quantité d’acide restante. La synthèse du colorant orange donne un rendement d’environ $93\,\%$. Le titrage confirme la compatibilité de la concentration du vinaigre avec la valeur annoncée.
