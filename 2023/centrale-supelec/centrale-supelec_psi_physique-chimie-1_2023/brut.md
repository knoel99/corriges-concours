# Centrale-Supélec PSI — Physique-chimie 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/30e2ef4b45be452281e775d5c0c9301b128b0cd2#diff-30d8d3449f0f2632d7c6041b915a9fd72da79683535d00ec6e6d7e94c5f06f6a) |

## Présentation du sujet

L’épreuve comporte 45 questions en trois parties largement indépendantes : fonctionnement électrochimique et échauffement d’un accumulateur 18650 ; évacuation de la chaleur d’un ensemble d’accumulateurs ; alimentation d’un véhicule par des panneaux solaires et conversion de tension.

## Partie I — Étude d’un accumulateur Li-ion

**I.A — Accumulateur lithium fer phosphate**

### Q1
#### Solution

**Dans le sens des flèches de l’énoncé**, (I.1) produit des électrons : c’est l’oxydation à l’anode, du côté phosphate. (I.2) consomme un électron : c’est la réduction à la cathode, du côté graphite.

Ce sens est celui de la **charge**. En fonctionnement spontané en **pile**, le couple du phosphate a le potentiel de réduction le plus élevé : le phosphate est le siège de la réduction, et le graphite lithié celui de l’oxydation. L’anode de décharge est donc du côté graphite et la cathode du côté phosphate.

### Q2
#### Solution

On ajoute (I.1) à $0{,}6$ fois (I.2) pour éliminer les ions lithium et les électrons. Dans le sens écrit, le bilan est

$$\mathrm{LiFePO_4}+3{,}6\,\mathrm C
\longrightarrow \mathrm{Li}_{0{,}4}\mathrm{FePO_4}+0{,}6\,\mathrm{LiC_6}.$$

**En décharge de la pile**, le bilan est l’inverse, toutes les espèces du bilan étant solides :

$$\boxed{\mathrm{Li}_{0{,}4}\mathrm{FePO_4}+0{,}6\,\mathrm{LiC_6}
\longrightarrow \mathrm{LiFePO_4}+3{,}6\,\mathrm C}$$

### Q3
#### Solution

La capacité indiquée est une charge : $Q=2{,}600\ \mathrm{A\,h}$, soit $9360\ \mathrm C$. La quantité d’électrons transférée est $n_e=Q/\mathcal F\simeq0{,}0970\ \mathrm{mol}$. Il faut $n_e/0{,}6$ mole de phosphate initialement lithié et $6n_e$ moles de carbone. Avec $M(\mathrm{LiFePO_4})=157{,}7\ \mathrm{g\,mol^{-1}}$ :

$$m_{\rm actif}=\frac{Q}{\mathcal F}
\left(\frac{M(\mathrm{LiFePO_4})}{0{,}6}+6M(\mathrm C)\right).$$

Les contributions sont respectivement de $25{,}5$ et $7{,}0\ \mathrm g$, soit une **masse minimale de matières actives de $32{,}5\ \mathrm g$**.

### Q4
#### Solution

**L’écart vaut environ $13\ \mathrm g$.** La masse mesurée inclut l’électrolyte, le séparateur, les collecteurs de courant, le boîtier et les connexions. Les matières actives peuvent aussi être présentes en excès par rapport aux quantités strictement nécessaires à la capacité utile.

**I.B — Courbe galvanostatique**

### Q5
#### Solution

On utilise un **potentiostat** avec une électrode de travail constituée du matériau étudié, une électrode de référence de potentiel stable et une contre-électrode. Le potentiostat impose une différence de potentiel variable entre travail et référence en faisant circuler le courant entre travail et contre-électrode. Le courant dans la référence est négligeable. On enregistre le courant de travail $I$ et on trace $j=I/S$ en fonction du potentiel, $S$ étant la surface de travail retenue.

### Q6
#### Solution

Notons $E'=E-E^\circ_{\mathrm{Li^+/Li}}$. Pour le phosphate, à activité unitaire des ions lithium, le potentiel d’équilibre sur cet axe vaut $0{,}6-(-3{,}0)=3{,}6\ \mathrm V$. Sur la figure 2, la portion (a) apparaît vers $3{,}5\ \mathrm V$. Son courant positif est compatible avec la **désinsertion anodique du lithium** :

$$\boxed{\mathrm{LiFePO_4}\longrightarrow
\mathrm{Li}_{0{,}4}\mathrm{FePO_4}+0{,}6\,\mathrm{Li^+}+0{,}6\,e^-}$$

### Q7
#### Solution

La limite supérieure d’inertie de l’EPC correspond à $E'=2{,}1-(-3{,}0)=5{,}1\ \mathrm V$, proche du début de la montée (c) vers $5{,}0\ \mathrm V$ sur la figure 2. À ces potentiels, **l’oxydation du solvant** peut donner un courant anodique important : c’est le mur d’oxydation, distinct de la passivation de la portion (b).

### Q8
#### Solution

Pour (I.2), en assimilant l’activité de $\mathrm{Li^+}$ à $C_0/C^\circ$ et celles des solides à l’unité, la loi de Nernst donne

$$E'_{\rm eq}=E^\circ_{\mathrm{Li^+/LiC_6}}-E^\circ_{\mathrm{Li^+/Li}}
+\frac{RT}{\mathcal F}\ln\frac{C_0}{C^\circ}.$$

On trouve $E'_{\rm eq}=0{,}10+0{,}059\log_{10}4$, soit **environ $0{,}14\ \mathrm V$**. Allure de la branche d’insertion seule, pour un transport conduisant à un palier :

```text
       j ↑
       0 ┼──────────────────────●────→ E′
         │                     ╱  E′éq
         │                   ╭╯
  −|jlim|├───────────────────╯
```

Le courant devient négatif dès que le potentiel descend sous le potentiel d’équilibre, sans surtension d’activation notable pour le système rapide. Au palier, la concentration de $\mathrm{Li^+}$ est presque nulle à la surface. La loi de Fick donne alors un flux d’ions de l’ordre de $DC_0/\delta$, où $D$ est le coefficient de diffusion et $\delta$ l’épaisseur de la couche de diffusion. Comme un électron est échangé par ion, $|j_{\rm lim}|\simeq\mathcal F DC_0/\delta$. **Une concentration élevée autorise donc un courant limite plus intense** à conditions de transport identiques. La réduction de l’EPC peut se superposer à cette branche vers $E'=0\ \mathrm V$ et en deçà.

**I.C — Échauffement d’un accumulateur**

**I.C.1) Thermodynamique physique**

### Q9
#### Solution

Dans le modèle de Thévenin à $U$ et $r$ constants, le courant de court-circuit vaut $I_{\rm cc}=U/r\simeq4{,}8\times10^2\ \mathrm A$. Le temps de décharge estimé est

$$\boxed{t_{\rm d}=\frac{Qr}{U}\simeq 19\ \mathrm s}$$

avec $Q$ en coulombs.

### Q10
#### Solution

L’énergie dissipée dans la résistance interne est $rI_{\rm cc}^2t_{\rm d}=UQ$, soit $3{,}5\times10^4\ \mathrm J$. Si elle chauffe adiabatiquement l’accumulateur de capacité thermique $C_{\rm acc}=mc_p\simeq33{,}2\ \mathrm{J\,K^{-1}}$, on obtient

$$\boxed{\Delta T_{\rm ad}=\frac{UQ}{mc_p}\simeq1{,}0\times10^3\ \mathrm K}$$

**Une élévation de $900\ \mathrm K$ est énergétiquement possible** dans cet ordre de grandeur. Le bilan ne prouve pas que l’effet Joule soit la seule cause de l’échauffement réel.

**I.C.2) Influence de l’électrolyte**

### Q11
#### Solution

À $298\ \mathrm K$, $\mathrm{O_2(g)}$ est l’état standard de référence de l’élément oxygène. Par convention, **son enthalpie standard de formation est nulle** : sa formation à partir de l’élément dans cet état ne nécessite aucune transformation.

### Q12
#### Solution

D’après la loi de Hess, l’enthalpie standard de réaction est la somme des enthalpies standard de formation des produits moins celle des réactifs, avec leurs coefficients stœchiométriques :

$$\Delta_rH^\circ=3\Delta_fH^\circ(\mathrm{CO_2(g)})
+2\Delta_fH^\circ(\mathrm{H_2O(g)})-\Delta_fH^\circ(\mathrm{C_3H_4O_3(l)}).$$

$$\boxed{\Delta_rH^\circ(298\ \mathrm K)=-498{,}8\ \mathrm{kJ\,mol^{-1}}}$$

Le signe négatif traduit une **combustion exothermique**.

### Q13
#### Solution

Après le pic, la figure 4 montre un retour progressif vers la température ambiante. L’ensemble perd de la chaleur vers l’extérieur après la réaction. Le calorimètre **n’est pas parfaitement calorifugé**.

### Q14
#### Solution

Soient $t_m$ l’instant du maximum, $T_m$ la température maximale et $T_\infty$ la température ambiante. Pour un refroidissement approximativement exponentiel, on lit $t_{1/e}$ tel que

$$T(t_{1/e})=T_\infty+\frac{T_m-T_\infty}{e}.$$

Sur la figure 4, le maximum d’environ $900\ ^\circ\mathrm C$ est atteint vers $138\ \mathrm{min}$. Avec une ambiante voisine de $25\ ^\circ\mathrm C$, le seuil est proche de $347\ ^\circ\mathrm C$ et la courbe le franchit vers $156\ \mathrm{min}$. Le temps caractéristique vaut **$\tau=t_{1/e}-t_m\simeq18\ \mathrm{min}$**.

La montée brutale paraît verticale à l’échelle du tracé. Sa durée est très inférieure à $\tau$, ce qui permet de traiter **l’explosion comme adiabatique**.

### Q15
#### Solution

Posons $q=-\Delta_rH^\circ>0$ et $T_0=402{,}15\ \mathrm K$ au déclenchement. Selon les approximations de l’énoncé, $nq=C_{\rm acc}(T_m-T_0)$, d’où

$$\boxed{n=\frac{mc_p}{q}(T_m-T_0)}$$

La figure 4 donne un pic d’environ $900\ ^\circ\mathrm C$. L’élévation depuis le déclenchement à $129\ ^\circ\mathrm C$ vaut donc environ $771\ \mathrm K$. Avec $mc_p\simeq33{,}2\ \mathrm{J\,K^{-1}}$ et $q=4{,}988\times10^5\ \mathrm{J\,mol^{-1}}$, on obtient **$n\simeq5{,}1\times10^{-2}\ \mathrm{mol}$**.

### Q16
#### Solution

L’enceinte contient initialement $n_i=P_iV_0/(RT_i)\simeq6{,}06\times10^{-3}\ \mathrm{mol}$ de gaz. Le dioxygène consommé est fourni par l’accumulateur. Une mole d’acide consommée **ajoute cinq moles gazeuses** aux gaz initiaux. Avant toute évacuation, $pV_0=(n_i+5n)RT_f$.

À une température finale $T_f$ donnée, notamment si l’on utilise le pic expérimental, le seuil est donc

$$\boxed{n_{\rm lim}(T_f)=\frac{1}{5}\left(\frac{p_{\rm lim}V_0}{RT_f}-n_i\right)}.$$

En prenant pour $T_f$ le pic expérimental, soit environ $1173\ \mathrm K$, on obtient **$n_{\rm lim}(T_f)\simeq2{,}2\times10^{-2}\ \mathrm{mol}$**.

Pour prédire **le seuil adiabatique depuis $T_0$** lorsque la quantité consommée détermine aussi la température, on pose $b=q/C_{\rm acc}\simeq1{,}50\times10^4\ \mathrm{K\,mol^{-1}}$. On a alors $T_f=T_0+bn$. L’équation du seuil est

$$(n_i+5n_{\rm lim})(T_0+bn_{\rm lim})=\frac{p_{\rm lim}V_0}{R}.$$

Sa racine positive pour $p_{\rm lim}=7{,}5\times10^6\ \mathrm{Pa}$ et $V_0=1{,}50\times10^{-4}\ \mathrm{m^3}$ est **$n_{\rm lim}\simeq3{,}0\times10^{-2}\ \mathrm{mol}$**, pour une température d’environ $858\ \mathrm K$.

### Q17
#### Solution

La quantité estimée en Q15 dépasse les seuils de Q16. Au pic mesuré, la loi des gaz parfaits donnerait environ $170\ \mathrm{bar}$ si l’enceinte restait fermée, au-delà des $75\ \mathrm{bar}$ admissibles. La **vanne de sécurité** permet d’évacuer du gaz en cas de surpression et de protéger l’enceinte contre la rupture. Le transducteur indique la pression.

**I.D — Emballement thermique**

### Q18
#### Solution

La quantité d’acide restante vaut $n=n_0(1-\alpha_{\rm diss})$. À volume constant, la vitesse volumique de disparition, positive, est

$$\boxed{v_{\rm disp}=-\frac{1}{V}\frac{dn}{dt}=k\frac{n_0}{V}(1-\alpha_{\rm diss})}.$$

En dérivant $n=n_0(1-\alpha_{\rm diss})$, on a aussi $v_{\rm disp}=(n_0/V)\,d\alpha_{\rm diss}/dt$.

### Q19
#### Solution

La loi d’Arrhénius est

$$\boxed{k(T)=A\exp\left(-\frac{E_a}{RT}\right)}.$$

$A$ est le facteur préexponentiel et $T$ est en kelvins. Pour $E_a>0$, une élévation de température augmente $k$, donc la vitesse à composition donnée.

### Q20
#### Solution

Pour $d\xi=n_0\,d\alpha_{\rm diss}$, l’étape chimique isotherme et isobare donne $dH_{\rm chim}=\Delta_rH\,n_0\,d\alpha_{\rm diss}$. L’échauffement isobare à composition fixée donne $dH_{\rm th}=C\,dT$. Dans le modèle isobare adiabatique, sans autre travail que celui de pression, leur somme est nulle. On suppose $C$ et $\Delta_rH$ constants sur l’intervalle étudié. Les Q18 et Q19 conduisent à

$$\boxed{\frac{dT}{dt}=\beta(1-\alpha_{\rm diss})\exp\left(-\frac{E_a}{RT}\right)}$$

avec **$\beta=-n_0\Delta_rH\,A/C>0$**, en $\mathrm{K\,s^{-1}}$ si $A$ est en $\mathrm{s^{-1}}$.

### Q21
#### Solution

À faible avancement, $1-\alpha_{\rm diss}\simeq1$. L’augmentation de $T$ accroît le facteur d’Arrhénius, donc la vitesse de dégagement de chaleur ; la température augmente alors plus vite. Cette **rétroaction positive** constitue l’emballement thermique. L’épuisement du réactif finit par limiter l’accélération.

### Q22
#### Solution

Pour $X=1000\,\mathrm K/T$ et $Y=\ln[(dT/dt)/u]$, où $u=1\ \mathrm{K\,min^{-1}}$, le modèle à faible avancement donne

$$Y=\ln(\beta/u)-\frac{E_a}{(1000\,\mathrm K)R}X.$$

Si $s$ est la pente numérique de la droite sur les axes de la figure 5, alors

$$\boxed{\frac{E_a}{\mathrm{kJ\,mol^{-1}}}=-8{,}31\,s}.$$

La tendance de la figure 5 passe près des points $(1{,}90\,;\,6{,}1)$ et $(2{,}15\,;\,0{,}9)$. On lit une pente $s\simeq(0{,}9-6{,}1)/(2{,}15-1{,}90)\simeq-21$, d’où **$E_a\simeq1{,}7\times10^2\ \mathrm{kJ\,mol^{-1}}$**.

## Partie II — Contrôle thermique d’un ensemble d’éléments

**II.A — Diffusion thermique**

### Q23
#### Solution

Une tranche d’épaisseur $dx$ a pour section $S=\pi a^2$ et pour périmètre $P=2\pi a$. Le flux axial est donné par $j_x=-\lambda\,\partial_x T$. Le bilan des puissances reçues par la tranche est

$$\mu c S\,dx\,\partial_tT
=S[j_x(x)-j_x(x+dx)]-h_{cc}P\,dx\,(T-T_{\rm ext})+p_JS\,dx.$$

En divisant par $S\,dx$ et en utilisant $P/S=2/a$, on obtient

$$\boxed{\mu c\,\partial_tT=\lambda\,\partial_{xx}T+\frac{2h_{cc}}{a}(T_{\rm ext}-T)+p_J}.$$

### Q24
#### Solution

En régime stationnaire, $\partial_tT=0$. En posant $H^2=a\lambda/(2h_{cc})$ et $T_l=T_{\rm ext}+p_Ja/(2h_{cc})$, il vient

$$\boxed{\frac{d^2T}{dx^2}-\frac{T-T_l}{H^2}=0}.$$

### Q25
#### Solution

**$H$ est la longueur caractéristique de variation axiale de $T-T_l$.** Elle mesure la portée de l’influence thermique d’une extrémité, résultant de la conduction axiale en concurrence avec l’échange latéral. Loin des extrémités d’un cylindre très long devant $H$, la température tend vers $T_l$.

### Q26
#### Solution

La solution générale pour $T-T_l$ combine $\cosh(x/H)$ et $\sinh(x/H)$. L’égalité des températures aux deux extrémités annule le coefficient du sinus hyperbolique. La condition en $L$ fixe le coefficient restant :

$$\boxed{T(x)=T_l+(T_{\rm ext}-T_l)\frac{\cosh(x/H)}{\cosh(L/H)}}.$$

Ainsi **$A=(T_{\rm ext}-T_l)/\cosh(L/H)$ et $B=T_l$**.

### Q27
#### Solution

Le point le plus chaud est au centre et le plus froid aux extrémités. L’écart est

$$T(0)-T_{\rm ext}=(T_l-T_{\rm ext})\left(1-\frac{1}{\cosh(L/H)}\right).$$

- À $h_{cc}$ fixé, augmenter $\lambda$ augmente $H$ sans changer $T_l$ : les extrémités refroidissent une plus grande longueur, le maximum et l’écart de température diminuent.
- À $\lambda$ fixé, augmenter $h_{cc}$ renforce l’évacuation latérale et abaisse le niveau de température. $T_l$ se rapproche de $T_{\rm ext}$ ; $H$ diminue, de sorte que l’influence propre des extrémités est plus localisée.

Parmi les valeurs proposées, **$\lambda=10\ \mathrm{W\,m^{-1}K^{-1}}$** dans la première série et **$h_{cc}=100\ \mathrm{W\,m^{-2}K^{-1}}$** dans la seconde sont les choix les plus favorables à la limitation de la surchauffe et de l’écart centre-bords. Sur la figure 7, le premier choix ramène cet écart vers $1{,}5\ \mathrm K$, sous l’objectif de $10\ \mathrm K$, tandis que le second laisse un écart d’environ $20\ \mathrm K$. La température moyenne absolue dépend aussi de $T_{\rm ext}$.

**II.B — Étude sur banc d’essai**

### Q28
#### Solution

On interprète l’agencement comme un réseau carré de cylindres tangents, et $d_{\text{écoulement}}$ comme la largeur de l’interstice sur la diagonale entre deux cylindres opposés. Les centres sont distants de $\sqrt2\,d$ ; il faut retrancher deux rayons :

$$\boxed{d_{\text{écoulement}}=(\sqrt2-1)d\simeq7{,}5\ \mathrm{mm}}.$$

C’est le diamètre du cercle inscrit entre quatre éléments, non le diamètre d’un cercle de même aire que l’interstice.

### Q29
#### Solution

Pour une face de $6\times6$ disques et quatre éléments successifs dans le sens de l’air, la section libre est

$$S_{\rm libre}=(6d)^2-36\frac{\pi d^2}{4}\simeq2{,}50\times10^{-3}\ \mathrm{m^2}.$$

Le débit se conserve. Avec $Q_{V,e}=80/3600\ \mathrm{m^3\,s^{-1}}$, la **vitesse moyenne dans la section libre** vaut

$$\boxed{v=\frac{Q_{V,e}}{S_{\rm libre}}\simeq8{,}9\ \mathrm{m\,s^{-1}}}.$$

### Q30
#### Solution

Avec la longueur caractéristique de Q28,

$$\boxed{\mathrm{Re}=\frac{v\,d_{\text{écoulement}}}{\nu}\simeq4{,}1\times10^3}.$$

Au regard des ordres de grandeur des seuils en écoulement interne, **un régime turbulent est plausible**, à proximité de la zone de transition. Le seuil précis dépend de la géométrie du passage.

### Q31
#### Solution

On délimite l’air entre l’entrée et la sortie du pack, ventilateur hors du volume de contrôle. Pendant $dt$, une même masse $dm=D_mdt$ entre et sort. Le régime est stationnaire, le caisson calorifugé, le travail d’arbre nul sur ce volume ; on néglige les variations d’énergies cinétique et potentielle massiques entre les sections de mesure. Le premier principe, avec le travail de pression, donne

$$dm(u_s-u_e)=\mathcal P\,dt+P_e\frac{dm}{\rho_e}-P_s\frac{dm}{\rho_s}.$$

En introduisant $h=u+P/\rho$, on obtient, pour la puissance reçue par l’air,

$$\boxed{\mathcal P=D_m(h_s-h_e)}.$$

### Q32
#### Solution

Pour l’air parfait de capacité thermique massique constante, $h_s-h_e=c_p(\mathrm{air})(\theta_s-\theta_e)$. Le débit massique est $D_m=\rho_{\rm air}Q_{V,e}\simeq2{,}67\times10^{-2}\ \mathrm{kg\,s^{-1}}$. Ainsi,

$$\boxed{\mathcal P=\rho_{\rm air}Q_{V,e}\,c_p(\mathrm{air})(\theta_s-\theta_e)\simeq1{,}5\times10^2\ \mathrm W}.$$

La valeur avant arrondi est d’environ $147\ \mathrm W$, du pack vers l’air.

### Q33
#### Solution

On compte les surfaces latérales balayées par l’air, en négligeant les bases et les zones de contact : $S_{\text{éch}}=N\pi dh\simeq0{,}529\ \mathrm{m^2}$. La température moyenne de l’air est $\bar\theta=22{,}75\ ^\circ\mathrm C$. Par la loi de Newton,

$$\boxed{h_{cc}=\frac{\mathcal P}{S_{\text{éch}}(\theta_{\rm pack}-\bar\theta)}
\simeq38\ \mathrm{W\,m^{-2}K^{-1}}}.$$

### Q34
#### Solution

**Il s’agit d’une perte de charge** : les frottements visqueux dans les passages étroits et les changements de section à l’entrée et à la sortie dissipent de l’énergie mécanique. À altitude et vitesse moyenne comparables de part et d’autre, il en résulte une baisse de pression dans le sens de l’écoulement.

### Q35
#### Solution

La puissance mécanique communiquée au fluide pour compenser la perte de charge vaut $\Delta P\,Q_{V,e}$. Avec $\Delta P=10^3\ \mathrm{Pa}$ et $\eta=0{,}60$ :

$$\boxed{P_{\text{élec}}=\frac{\Delta P\,Q_{V,e}}{\eta}\simeq37\ \mathrm W}.$$

Cette consommation représente environ **un quart de la puissance thermique évacuée** : le coût énergétique de la ventilation n’est pas négligeable.

## Partie III — Utilisation de panneaux solaires

**III.A — Puissance nécessaire pour une voiture**

### Q36
#### Solution

On note $G_{\max}$ le maximum de puissance solaire surfacique de la figure 12. On prend le rendement photovoltaïque $\eta_{\rm pv}=0{,}2915$, une chaîne de traction idéale, de l’air immobile et une aire frontale rectangulaire $S_f\simeq1{,}82\times1{,}40=2{,}55\ \mathrm{m^2}$. À la vitesse limite, la puissance solaire convertie sur $S_{\rm pv}=5\ \mathrm{m^2}$ compense la puissance de traînée :

$$\eta_{\rm pv}S_{\rm pv}G_{\max}=\tfrac12 C_x\rho_{\rm air}S_fv_{\max}^3.$$

$$\boxed{v_{\max}=\left(\frac{2\eta_{\rm pv}S_{\rm pv}G_{\max}}{C_x\rho_{\rm air}S_f}\right)^{1/3}}.$$

La figure 12 donne $G_{\max}\simeq750\ \mathrm{W\,m^{-2}}$ vers $10\ \mathrm h\ 15$ UTC, soit environ $1{,}1\ \mathrm{kW}$ de puissance solaire convertie. On estime ainsi **$v_{\max}\simeq14{,}6\ \mathrm{m\,s^{-1}}$**, soit environ **$53\ \mathrm{km\,h^{-1}}$**.

**III.B — Conversion de puissance**

**III.B.1) Phase active : $0\leq t<\alpha T$**

### Q37
#### Solution

Le transistor fermé met l’anode de la diode au potentiel du retour, choisi nul. Sa cathode est au potentiel $v_s>0$. La tension anode-cathode vaut $-v_s<0$ : **la diode est bloquée**. Circuit équivalent, avec un retour commun noté 0 :

```text
(+Vps) ── L ── A ── fil ── 0
               A et B non reliés (diode ouverte)
 B (+vs) ──┬── R ── 0
           └── C ── 0
```

### Q38
#### Solution

La bobine est soumise à $V_{ps}$. Pour un courant orienté du panneau vers la bobine, $L\,di_L/dt=V_{ps}$. Ainsi,

$$\boxed{i_L(t)=i_{L,\min}+\frac{V_{ps}}{L}t}.$$

### Q39
#### Solution

En phase active, le condensateur se décharge seul dans $R$, avec $v_s(t)=v_s(0)\exp[-t/(RC)]$. **Le temps caractéristique est $\tau=RC$.** La variation relative est faible pendant cette phase si $\alpha T\ll RC$.

Dans l’autre phase, la diode fournit un courant positif ou nul à la sortie. La tension décroît donc au plus aussi vite qu’en décharge libre. En régime périodique, la chute relative du maximum au minimum suivant est ainsi au plus $1-\exp[-T/(RC)]$. Une condition suffisante est **$C\gg T/R$**.

**III.B.2) Phase de roue libre : $\alpha T\leq t<T$**

### Q40
#### Solution

Le transistor est ouvert et la diode passante équivaut à un fil. **La source et la bobine en série alimentent le dipôle $R$ parallèle à $C$** :

```text
(+Vps) ── L ── A ── fil ── B ──┬── R ── 0
                               └── C ── 0
               branche A vers 0 ouverte
```

### Q41
#### Solution

La loi des mailles donne $L\,di_L/dt=V_{ps}-v_s$, négatif et supposé constant. Avec la continuité du courant à $\alpha T$ :

$$\boxed{i_L(t)=i_{L,\max}+\frac{V_{ps}-v_s}{L}(t-\alpha T)}.$$

**III.B.3) Valeurs moyennes sur une période**

### Q42
#### Solution

La montée du courant pendant $\alpha T$ et sa descente pendant $(1-\alpha)T$ ont la même amplitude en régime périodique. Pour $\Delta i_L=i_{L,\max}-i_{L,\min}$ :

$$\boxed{\Delta i_L=\frac{V_{ps}\alpha T}{L}}$$

et

$$\boxed{\Delta i_L=\frac{(v_s-V_{ps})(1-\alpha)T}{L}}.$$

### Q43
#### Solution

Le courant est **triangulaire et continu**. Il monte pendant $\alpha T$ puis descend pendant $(1-\alpha)T$ à chaque période. Le chronogramme suivant est schématique.

```text
       iL ↑
  iL,max  │           ●                   ●
          │        ╱    ╲              ╱    ╲
          │     ╱          ╲        ╱          ╲
  iL,min  ●                   ●                   ●
          └───────────┬───────┬───────────┬───────┬──→ t
          0           αT      T           T+αT    2T
```

### Q44
#### Solution

En convention récepteur, $\langle v_L\rangle=L[i_L(T)-i_L(0)]/T$. La périodicité donne **$\langle v_L\rangle=0$**. En pondérant les tensions de la bobine par les durées des phases, et en négligeant l’ondulation de sortie :

$$0=\alpha V_{ps}+(1-\alpha)(V_{ps}-v_s).$$

Il vient, dans cette approximation,

$$\boxed{\langle v_s\rangle=\frac{V_{ps}}{1-\alpha}}.$$

### Q45
#### Solution

Le transistor commute périodiquement entre ouverture et fermeture, d’où le terme **hacheur**. Pour $0<\alpha<1$, le gain en tension dépasse l’unité et le hacheur est **survolteur**. Pour viser $350\ \mathrm V$ avec $72\ \mathrm V$ en entrée :

$$\boxed{\alpha=1-\frac{V_{ps}}{\langle v_s\rangle}\simeq0{,}794}.$$

Le transistor doit être fermé pendant environ **79 % de la période**.

## Bilan

La capacité électrique impose une masse minimale d’électrodes et fixe l’ordre de grandeur de l’énergie disponible pour un échauffement. À l’échelle du pack, la conduction vers les extrémités et l’échange latéral concourent au refroidissement ; sur le banc, l’air évacue environ $147\ \mathrm W$ pour un coût de ventilation d’environ $37\ \mathrm W$. Enfin, le Boost adapte la tension des panneaux à celle de la batterie, sans augmenter la puissance disponible.
