# Centrale-Supélec PC — Physique 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'épreuve « À propos de l’environnement marin » comporte 52 questions en deux parties indépendantes. La partie A étudie un moteur thermique exploitant deux sources océaniques, puis un prototype à ammoniac. La partie B étudie successivement l'instabilité d'une interface eau-air, la dispersion de la houle et la réfraction des vagues près du rivage.

Les tracés des figures 1 et 5 et les documents réponses ne figurent pas dans l'extraction. Pour l'ammoniac, on distingue les données de l'énoncé des **estimations tabulaires indépendantes** pour le R717, qui permettent de chiffrer les bilans sans prétendre lire les diagrammes manquants.

## Partie A — L’énergie thermique des mers

## I — Généralités

### Q1
#### Solution

Avec la convention des échanges **reçus par le fluide de travail**, le synoptique d'un cycle moteur est :

```text
Source chaude ── chaleur ──> Fluide moteur ── chaleur ──> Source froide
                                  |
                                  └── travail ──> Milieu extérieur
```

Le fluide reçoit $Q_c>0$, cède de la chaleur à la source froide ($Q_f<0$) et fournit du travail ($W<0$). Le premier principe sur un cycle donne $\boxed{Q_c+Q_f+W=0}$.

### Q2
#### Solution

Pour un cycle réversible, $Q_c/T_c+Q_f/T_f=0$, les températures étant absolues. Ainsi,

$$\boxed{\eta_{\mathrm C}=\frac{-W}{Q_c}=1-\frac{T_f}{T_c}}$$

Avec $T_c=299{,}15\ \mathrm K$ et $T_f=278{,}15\ \mathrm K$, on trouve **$\eta_{\mathrm C}=7{,}0\,\%$**. Même un moteur idéal ne convertit qu'une faible fraction de la chaleur reçue en travail, car l'écart de température est petit devant $T_c$.

### Q3
#### Solution

Soit $d$ la profondeur comptée positivement vers le bas. La profondeur minimale cherchée est la **première intersection** de la courbe $T(d)$ avec l'horizontale

$$\boxed{T(d)=T(0)-20\ \mathrm K}.$$

Si la température de surface est celle de Q2, la cible est **$6\,^\circ\mathrm C$ ou moins**. Les axes de la figure 1 sont présents, mais pas la courbe : on ne peut pas en lire l'abscisse.

### Q4
#### Solution

Pour de l'eau en équilibre hydrostatique, de masse volumique uniforme, avec $g$ constant et $P(0)=P^0$, on a $\mathrm dP/\mathrm dd=\rho_1g$. Par conséquent,

$$\boxed{P(d)=P^0+\rho_1 g d}.$$

Numériquement, la pression **absolue**, en bars, vaut $1{,}0+0{,}098\,d/\mathrm m$. La pression augmente donc d'environ un bar tous les dix mètres. Il reste à substituer la profondeur de Q3.

### Q5
#### Solution

**Avantages :** ressource renouvelable et disponible de façon relativement régulière sur un site tropical adapté ; production sans combustion sur place. **Inconvénients :** rendement faible, grands échangeurs et grands débits à pomper, coût de la conduite profonde, corrosion et encrassement en milieu marin. Les prises et rejets d'eau peuvent aussi perturber localement l'écosystème.

## II — Centrale ETM en cycle fermé

On note $H$ la saturation à 9 bar et $B$ la saturation à 6 bar ; $\ell$ et $v$ désignent le liquide et la vapeur saturés. Pour les estimations, on cale les origines de $h$ et $s$ des tables sur $h_1=240\ \mathrm{kJ\,kg^{-1}}$ et $s_4=s_1=1{,}15\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$ via la compression isentropique. L'écart concernant la température fournie au point 1 est explicité en Q14.

### Q6
#### Solution

La branche gauche de la cloche est la **courbe d'ébullition** (liquide juste saturant), la branche droite la **courbe de rosée** (vapeur juste saturante). Entre les branches coexistent liquide et vapeur. Du côté gauche se trouve le liquide comprimé ou sous-refroidi ; du côté droit, la vapeur surchauffée.

Les branches se rejoignent au **point critique** : les propriétés du liquide et de la vapeur saturés y deviennent identiques et l'enthalpie de vaporisation s'annule. Pour le R717, les coordonnées critiques usuelles sont **$T_{\rm crit}\simeq132\,^\circ\mathrm C$ et $P_{\rm crit}\simeq113\ \mathrm{bar}$**. Au-delà du point critique, on peut passer continûment d'un état de type liquide à un état de type gazeux.

### Q7
#### Solution

Sur $(T,s)$, on lit l'ordonnée du palier diphasé de chaque isobare. Les valeurs de saturation du R717 donnent, à la précision utile,

$$\boxed{T_H\simeq21{,}5\,^\circ\mathrm C},$$

$$\boxed{T_B\simeq9{,}3\,^\circ\mathrm C}.$$

La pression la plus élevée correspond bien à la température de vaporisation la plus élevée.

### Q8
#### Solution

Sur $(P,h)$, la largeur de la cloche mesurée **à pression fixée** donne $L=h_v-h_\ell$. Les estimations tabulaires sont :

$$\boxed{L_H\simeq1{,}18\times10^3\ \mathrm{kJ\,kg^{-1}}},$$

$$\boxed{L_B\simeq1{,}23\times10^3\ \mathrm{kJ\,kg^{-1}}}.$$

### Q9
#### Solution

L'identité $\mathrm dh=T\,\mathrm ds+v\,\mathrm dP$, appliquée au liquide en compression isentropique, donne

$$\boxed{h_1-h_4\simeq v_\ell(P_H-P_B)>0}.$$

Le volume massique du liquide est très petit : pour $v_\ell\simeq1{,}6\times10^{-3}\ \mathrm{m^3\,kg^{-1}}$ (R717 liquide), le gain est d'environ $0{,}48\ \mathrm{kJ\,kg^{-1}}$. Sur le diagramme d'abscisse $h$, le trait est **presque vertical, montant très légèrement vers la droite**, et non rigoureusement isenthalpique.

### Q10
#### Solution

Le point 2 appartient à la courbe de rosée à 9 bar. À partir de 2, on descend à 6 bar à $h_{2'}=h_2=h_{vH}$ constant. À cette pression, $h_{vH}>h_{vB}$ : le point $2'$ est **en vapeur surchauffée**. L'isotherme et l'isentrope passant par ce point fournissent $T_{2'}$ et $s_{2'}$.

Estimations R717 : **$T_{2'}$ de l'ordre de $13$ à $14\,^\circ\mathrm C$, $h_{2'}\simeq1{,}48\times10^3\ \mathrm{kJ\,kg^{-1}}$, $s_{2'}\simeq5{,}5\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$**. L'entropie augmente dans la détente réelle.

### Q11
#### Solution

L'intersection de l'isentrope issue de 2 avec l'isobare à 6 bar est **sous la cloche**. On a $s_3=s_2$ et $T_3=T_B$. En notant $T_B$ en kelvins dans le calcul d'entropie,

$$x_3=\frac{s_2-s_{\ell B}}{s_{vB}-s_{\ell B}},$$

$$h_3=h_{\ell B}+x_3 L_B.$$

Il vient **$x_3\simeq0{,}97$, $T_3\simeq9{,}3\,^\circ\mathrm C$, $h_3\simeq1{,}43\times10^3\ \mathrm{kJ\,kg^{-1}}$ et $s_3\simeq5{,}35\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$**. Il s'agit d'une vapeur humide et non d'une vapeur juste saturante.

### Q12
#### Solution

**Sur $(P,h)$ :** placer $1'$ sur la branche d'ébullition et 2 sur la branche de rosée à 9 bar. Tracer $1\to1'\to2$ horizontalement vers la droite. Descendre verticalement de 2 à $2'$ ; parcourir ensuite l'isobare à 6 bar vers la gauche, de $2'$ à 3 puis à 4, jusqu'au liquide saturé. Fermer par $4\to1$, presque vertical vers le haut. Pour la turbine virtuelle, relier directement 2 à 3 par l'isentrope descendante vers la gauche.

**Sur $(T,s)$ :** chauffer le liquide de 1 à $1'$, puis tracer le palier $1'\to2$ à $T_H$. Suivre l'isenthalpe de 2 à $2'$ vers le bas et la droite. De $2'$, suivre l'isobare BP jusqu'à la rosée, puis le palier $T_B$ vers la gauche jusqu'à 3 et à 4. La pompe ramène 4 à 1 à $s$ constant. **La turbine virtuelle est la verticale $2\to3$** ; elle ne passe pas par $2'$.

### Q13
#### Solution

Tableau d'états reconstitué ; les nombres autres que les données du point 1 et les pressions imposées sont arrondis. $x$ désigne ici la fraction massique de vapeur, y compris pour un corps monophasé.

| Point | $T$ (°C) | $P$ (bar) | $x$ | $h$ ($\mathrm{kJ\,kg^{-1}}$) | $s$ ($\mathrm{kJ\,kg^{-1}\,K^{-1}}$) |
|---|---:|---:|---:|---:|---:|
| 1 | 12 (énoncé) | 9 | 0 | 240 | 1,15 |
| $1'$ | ≈ 21,5 | 9 | 0 | ≈ 298 | ≈ 1,35 |
| 2 | ≈ 21,5 | 9 | 1 | ≈ 1 480 | ≈ 5,35 |
| $2'$ | ≈ 13–14 | 6 | 1 | $h_2$ | ≈ 5,5 |
| 3 | ≈ 9,3 | 6 | ≈ 0,97 | ≈ 1 430 | $s_2$ |
| 4 | ≈ 9,3 | 6 | 0 | ≈ 240, légèrement inférieur à $h_1$ | 1,15 |

### Q14
#### Solution

Le chauffage **isobare du liquide seul** est $1\to1'$. Pour une capacité massique moyenne,

$$\boxed{c_a=\frac{h_{1'}-h_1}{T_{1'}-T_1}}.$$

Avec la ligne 1 imposée et la ligne $1'$ estimée ci-dessus, le quotient apparent est d'environ **$6\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$**. Il est sensible à l'incohérence de température : une compression isentropique de liquide depuis 4 n'élève presque pas sa température, alors que $12\,^\circ\mathrm C$ diffère de $T_B$ de près de $3\ \mathrm K$. En prenant **deux états liquides cohérents d'une même table à 9 bar**, la pente donne plutôt **$4{,}7$ à $4{,}8\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$**. La valeur graphique exacte attendue avec le DR n'est pas accessible.

### Q15
#### Solution

L'ammoniac s'évapore et se condense dans l'intervalle de températures disponible **à des pressions de quelques bars**. Avec l'eau, il faudrait travailler très en dessous de la pression atmosphérique ; la vapeur serait très peu dense, donc le débit volumique à traiter considérable. Un inconvénient de l'ammoniac est **sa toxicité en cas de fuite**.

### Q16
#### Solution

Dans un volume de contrôle fixe à une entrée et une sortie, sans accumulation de masse en régime permanent, les deux débits massiques sont égaux à $D_m$. Pour des grandeurs uniformes sur chaque section, le débit d'énergie transportée par la masse est $D_m(u+V^2/2+gz)$. Les forces de pression aux sections apportent en outre $D_m(P_ev_e-P_sv_s)$, où $v$ est le volume massique. Il n'y a pas d'accumulation d'énergie.

En regroupant travail de pression et énergie interne avec $h=u+Pv$, le premier principe s'écrit

$$D_m\left[h+\frac{V^2}{2}+gz\right]_e^s=\mathcal P_u+\mathcal P_{\rm th}.$$

Les variations d'énergies cinétique et potentielle étant négligées, on obtient **$\boxed{D_m(h_s-h_e)=\mathcal P_u+\mathcal P_{\rm th}}$**. $\mathcal P_u$ exclut le travail des pressions aux sections ; les deux puissances sont positives si elles sont reçues.

### Q17
#### Solution

Soient $D_E$ le débit traversant l'évaporateur réel et $D_V$ le débit de la boucle virtuelle. Pour chiffrer, on prend le débit principal $\dot m_1=0{,}40\ \mathrm{kg\,s^{-1}}$ dans l'évaporateur et dans la boucle virtuelle, et le petit débit $\dot m_2$ à l'injection. Le repérage graphique des débits n'est pas visible dans l'extrait.

L'évaporateur n'a pas de pièce fournissant du travail au fluide :

$$\mathcal P_{\mathrm{th},E,R}=D_E(h_2-h_1),$$

$$\mathcal P_{\mathrm{th},E,V}=D_V(h_2-h_1).$$

Ici $D_E=D_V=\dot m_1$ et $h_2-h_1\simeq1{,}24\ \mathrm{MJ\,kg^{-1}}$. Les deux puissances valent **environ $+0{,}50\ \mathrm{MW}$** : l'ammoniac reçoit de la chaleur.

### Q18
#### Solution

L'eau chaude liquide traverse l'évaporateur de 5 à 6 sans recevoir de travail utile. À pression constante,

$$\boxed{\mathcal P_{\mathrm{th},ec}=\dot m_e c_e(T_6-T_5)<0}.$$

### Q19
#### Solution

L'échangeur à deux flux est adiabatique **vis-à-vis de l'extérieur**. Les puissances thermiques des deux fluides se compensent :

$$\boxed{\dot m_e=\frac{D_E(h_2-h_1)}{c_e(T_5-T_6)}}.$$

Chaque kilogramme d'eau perd $6{,}0\ \mathrm{kJ}$. Avec la puissance non arrondie de Q17, il vient **$\dot m_e\simeq83\ \mathrm{kg\,s^{-1}}$**.

### Q20
#### Solution

La vanne est assimilée à un étranglement adiabatique, sans pièce mobile fournissant du travail. En régime permanent et avec les variations d'énergies cinétique et potentielle négligées entre les sections amont et aval, Q16 impose **$\boxed{h_{2'}=h_2}$**. La chute de pression n'est pas réversible.

### Q21
#### Solution

Dans le désurchauffeur, la masse de liquide injectée s'ajoute à la masse provenant de la vanne. Avec $D_I$ à l'injection et $D_C$ en aval du mélange, **$D_C=D_E+D_I$**. Si 1 et 2 repèrent les deux apports, le résultat est

$$\boxed{\dot m_3=\dot m_1+\dot m_2=0{,}45\ \mathrm{kg\,s^{-1}}}.$$

### Q22
#### Solution

Il n'y a pas de travail utile au condenseur. En utilisant $h_3-h_4=x_3L_B\simeq1{,}19\ \mathrm{MJ\,kg^{-1}}$, on obtient

$$\boxed{\mathcal P_{C,R}=D_C(h_4-h_3)\simeq-0{,}53\ \mathrm{MW}},$$

$$\boxed{\mathcal P_{C,V}=D_V(h_4-h_3)\simeq-0{,}48\ \mathrm{MW}}.$$

Les deux signes négatifs traduisent une **cession de chaleur** par l'ammoniac. Dans le cas réel, le débit comprend le liquide injecté.

### Q23
#### Solution

Le condenseur est isolé de l'extérieur. L'eau froide reçoit donc $\mathcal P_{ef}=-\mathcal P_{C,R}=\dot m_e c_e(T_8-T_7)$. On en déduit

$$\boxed{T_8=T_7+\frac{D_C(h_3-h_4)}{\dot m_e c_e}\simeq6{,}6\,^\circ\mathrm C}.$$

### Q24
#### Solution

Pour la turbine virtuelle adiabatique,

$$\boxed{\mathcal P_{T,V}=D_V(h_3-h_2)\simeq-20\ \mathrm{kW}}.$$

La baisse d'enthalpie est de l'ordre de $50\ \mathrm{kJ\,kg^{-1}}$. Le signe négatif signifie que **le fluide fournit de la puissance à l'arbre**.

### Q25
#### Solution

La compression adiabatique consomme le travail massique $w_P=h_1-h_4\simeq0{,}48\ \mathrm{kJ\,kg^{-1}}$. Les puissances reçues sont **positives** :

$$\boxed{\mathcal P_{P1,R}=D_{P1,R}w_P},$$

$$\boxed{\mathcal P_{P1,V}=D_Vw_P\simeq0{,}19\ \mathrm{kW}}.$$

Avec une pompe commune **avant** le piquage d'injection, elle traite $D_{P1,R}=D_C$ et reçoit environ **$0{,}22\ \mathrm{kW}$** côté fluide réel. Si P1 est sur la seule branche principale **après** le piquage, c'est $D_E$ qui la traverse, soit **$0{,}19\ \mathrm{kW}$**. L'égalité apparente $h_1\simeq h_4$ sur un diagramme de grande échelle ne signifie pas que ces puissances sont nulles.

### Q26
#### Solution

Le travail net produit est le travail fourni par la turbine diminué du travail consommé par la pompe. Ainsi,

$$\boxed{\eta_V=\frac{-\mathcal P_{T,V}-\mathcal P_{P1,V}}{\mathcal P_{\mathrm{th},E,V}}=\frac{(h_2-h_3)-(h_1-h_4)}{h_2-h_1}\simeq4\,\%}.$$

Le débit de la boucle virtuelle s'élimine. Le résultat est inférieur aux $7\,\%$ de Q2.

### Q27
#### Solution

La turbine réelle fournirait moins de travail que la turbine isentropique et la pompe réelle en demanderait davantage. Il faut en outre tenir compte des pertes de charge, des rendements mécanique et électrique et surtout du **pompage des deux grands débits d'eau de mer**. Le rendement net d'une centrale est donc inférieur au rendement virtuel calculé. Quant au prototype avec vanne, il ne récupère pas le travail de la détente.

## Partie B — Naissance et propagation de la houle

## III — Mise en équation et linéarisation

### Q28
#### Solution

L'incompressibilité impose une divergence nulle des vitesses. La divergence d'un gradient est le laplacien du potentiel, et $\Delta(Ux)=0$. Donc **$\boxed{\Delta\varphi_1=0}$** et **$\boxed{\Delta\varphi_2=0}$**.

### Q29
#### Solution

Dans l'eau, $(\vec v_1\cdot\nabla)\vec v_1$ est du second ordre. Avec $\vec g=-\nabla(gz)$ et $\vec v_1=\nabla\varphi_1$, Euler linéarisée donne $\nabla(\partial_t\varphi_1+p_1/\rho_1+gz)=\vec 0$. Ainsi,

$$\boxed{\partial_t\varphi_1+\frac{p_1}{\rho_1}+gz=C_1(t)}.$$

### Q30
#### Solution

Pour l'air, $\rho_2[\partial_t\vec V_2+(\vec V_2\cdot\nabla)\vec V_2]=-\nabla p_2+\rho_2\vec g$. Le vent de base étant uniforme et constant, le terme convectif au premier ordre est $U\partial_x\vec v_2$. En remplaçant $\vec v_2$ par $\nabla\varphi_2$, puis en intégrant spatialement, il vient

$$\boxed{\partial_t\varphi_2+U\partial_x\varphi_2+\frac{p_2}{\rho_2}+gz=C_2(t)}.$$

## IV — Conditions limites

### Q31
#### Solution

On a $u_1=\partial_x\varphi_1$ et $w_1=\partial_z\varphi_1$. Le fond solide fixe est imperméable :

$$\boxed{\partial_z\varphi_1(x,-h,t)=0}.$$

### Q32
#### Solution

La **perturbation** a pour composantes $(\partial_x\varphi_2,0,\partial_z\varphi_2)$ ; pour la vitesse **totale**, la composante horizontale devient $U+\partial_x\varphi_2$. Loin de l'interface, la vitesse totale doit tendre vers le vent de base, donc

$$\boxed{\partial_x\varphi_2\longrightarrow0\ \text{et}\ \partial_z\varphi_2\longrightarrow0\quad(z\to+\infty)}.$$

### Q33
#### Solution

L'interface est matérielle : sa vitesse verticale est la dérivée de $\eta$ en suivant le mouvement horizontal du fluide considéré. On évalue les perturbations en $z=0$ au premier ordre, et les produits $u_i\partial_x\eta$ sont négligés. Il reste

$$\boxed{\partial_z\varphi_1(x,0,t)=\partial_t\eta},$$

$$\boxed{\partial_z\varphi_2(x,0,t)=(\partial_t+U\partial_x)\eta}.$$

### Q34
#### Solution

La condition physique est la **continuité de la pression sur l'interface réelle**, en $z=\eta$, puisque la tension superficielle est négligée. Dans les expressions de pression, remplacer $\eta$ par 0 comme altitude d'évaluation des dérivées de $\varphi_i$ n'affecte que le second ordre. En revanche, le terme hydrostatique $g\eta$ est du premier ordre et doit être conservé. Après élimination de $p_{\rm réf}$ :

$$\boxed{\rho_1\big[\partial_t\varphi_1(0)+g\eta\big]=\rho_2\big[(\partial_t+U\partial_x)\varphi_2(0)+g\eta\big]}.$$

Ici $(0)$ désigne l'évaluation en $z=0$ à $x,t$ fixés.

## V — Condition de démarrage des oscillations

### Q35
#### Solution

L'équation de Laplace avec la dépendance en $\exp[j(\omega t-kx)]$ donne $\phi_2''-k^2\phi_2=0$. La solution en $\exp(kz)$ est exclue par la condition à l'infini, puisque $k>0$. D'où **$\boxed{\phi_2(z)=\phi_{20}\exp(-kz)}$**.

### Q36
#### Solution

De même $\phi_1''-k^2\phi_1=0$. Dans la base $\cosh(k(z+h)),\sinh(k(z+h))$, la condition $\phi_1'(-h)=0$ annule le coefficient du sinus hyperbolique. Ainsi,

$$\boxed{\phi_1(z)=\phi_{10}\cosh(k(z+h))},$$

avec $\phi_{10}=\phi_1(0)/\cosh(kh)$.

### Q37
#### Solution

Dans Q33, $\partial_t$ multiplie l'amplitude par $j\omega$ et $\partial_x$ par $-jk$. Les dérivées verticales en surface de Q35 et Q36 donnent donc

$$\boxed{-k\phi_{20}=j(\omega-kU)\eta_m},$$

$$\boxed{k\sinh(kh)\phi_{10}=j\omega\eta_m}.$$

### Q38
#### Solution

En surface, Q37 donne $\phi_1(0)=j\omega\eta_m/[k\tanh(kh)]$ et $\phi_2(0)=-j(\omega-kU)\eta_m/k$. Introduisons ces amplitudes dans Q34 et divisons par $\eta_m/k\ne0$. Il vient

$$\boxed{\rho_1\left[\frac{(j\omega)^2}{\tanh(kh)}+kg\right]=\rho_2\left[kg-\big(j(\omega-kU)\big)^2\right]}.$$

Une forme équivalente de V.1 est $\rho_1\omega^2/\tanh(kh)+\rho_2(\omega-kU)^2=(\rho_1-\rho_2)gk$.

### Q39
#### Solution

L'amplitude temporelle est proportionnelle à $\exp(-\omega''t)$. Le démarrage par amplification d'une petite perturbation exige donc **$\boxed{\omega''<0}$** avec la convention de l'énoncé.

### Q40
#### Solution

À profondeur infinie $\tanh(kh)\to1$. V.1 est le trinôme en $\omega$ :

$$(\rho_1+\rho_2)\omega^2-2\rho_2kU\omega+\rho_2k^2U^2-(\rho_1-\rho_2)gk=0.$$

Il existe une racine à partie imaginaire négative si le discriminant est négatif. Or

$$\frac{\Delta}{4}=(\rho_1^2-\rho_2^2)gk-\rho_1\rho_2 k^2U^2.$$

La condition est donc $U^2>(g/k)(\rho_1^2-\rho_2^2)/(\rho_1\rho_2)$, soit, pour $\rho_2/\rho_1\ll1$,

$$\boxed{U^2>\frac{g}{k}\frac{\rho_1}{\rho_2}}.$$

### Q41
#### Solution

Le seuil de Q40 donne une **borne supérieure** pour les longueurs d'onde instables :

$$\boxed{\lambda_{\rm lim}\simeq\frac{2\pi U^2}{g}\frac{\rho_2}{\rho_1}\simeq0{,}59\ \mathrm m}.$$

On a utilisé $U=100/3{,}6\ \mathrm{m\,s^{-1}}$ ; l'inégalité est stricte pour la croissance exponentielle. Au cas le plus défavorable $1/k\simeq0{,}094\ \mathrm m$. Il faut $h\gg0{,}094\ \mathrm m$ ; dès $h\simeq0{,}30\ \mathrm m$, $kh$ dépasse 3 et $\tanh(kh)$ diffère de 1 de moins de $0{,}5\,\%$.

## VI — Propagation de la houle sans vent

### Q42
#### Solution

Pour $U=0$, V.1 donne

$$\omega^2=\frac{(\rho_1-\rho_2)gk}{\rho_1/\tanh(kh)+\rho_2}.$$

En négligeant $\rho_2/\rho_1$ devant 1, on obtient **$\boxed{\omega^2=gk\tanh(kh)}$**.

### Q43
#### Solution

En eau profonde, $\omega^2\simeq gk$. Pour la branche se propageant vers les $x$ croissants,

$$\boxed{c_\varphi=\frac{\omega}{k}=\sqrt{\frac{g}{k}}},$$

$$\boxed{c_g=\frac{\mathrm d\omega}{\mathrm dk}=\frac12\sqrt{\frac{g}{k}}}.$$

La propagation est **dispersive** : la célérité de phase dépend de $k$. Les grandes longueurs d'onde sont les plus rapides.

### Q44
#### Solution

Un étalement de l'enveloppe, ou un défilement des crêtes par rapport à celle-ci, révèle la dispersion. Pour la houle profonde **les crêtes avancent deux fois plus vite que le centre d'un paquet étroit**. De plus $c_g$ décroît avec $k$ : en cas d'étalement, les oscillations de grande longueur d'onde précèdent les plus courtes vers les $x$ croissants. C'est le profil présentant ces caractères qu'il faut retenir. Les deux séries de courbes étant absentes de l'extrait, **ni le diagnostic séparé de (a) et (b), ni l'attribution d'une lettre ne sont lisibles**.

### Q45
#### Solution

En eau peu profonde $\tanh(kh)\simeq kh$, donc $\omega^2\simeq gh\,k^2$. Pour la branche positive,

$$\boxed{c_\varphi=c_g=\sqrt{gh}}.$$

La propagation est non dispersive à cet ordre, pour une profondeur fixée.

### Q46
#### Solution

Il faut tracer **l'intégralité du profil initial translaté**, enveloppe et oscillations ensemble, sans changement de hauteur, de largeur ni de phase interne. Si $a$ est l'abscisse initiale du centre,

$$\boxed{\eta(x_r,300)=\eta(x_r-(150-a),0)}.$$

Le nouveau centre est à $x_r=150$.

## VII — Réfraction de la houle par la bathymétrie

### Q47
#### Solution

Comme $c_0=\sqrt{gh_0}$ et $c=\sqrt{gh}$, la définition $c=c_0/n$ donne l'indice sans dimension

$$\boxed{n(h)=\sqrt{\frac{h_0}{h}}}.$$

### Q48
#### Solution

Dans la zone en pente, $h=h_0-\beta x$. Par substitution,

$$\boxed{n(x)=\left(1-\frac{\beta x}{h_0}\right)^{-1/2}}.$$

La formule vaut pour $0\le x<h_0/\beta$ ; l'indice tend vers l'infini à la limite où la profondeur s'annule.

### Q49
#### Solution

La normale à toutes les séparations élémentaires est parallèle à $Ox$. De couche en couche, la loi de Snell-Descartes conserve $n(x)\sin\theta(x)$. Comme $n(0)=1$, cette constante est $\sin\theta_0$. Par conséquent,

$$\boxed{\sin\theta(x)=\sin\theta_0\sqrt{1-\frac{\beta x}{h_0}}}.$$

### Q50
#### Solution

La ligne cherchée est tangente au vecteur d'onde, donc $y'(x)=\tan\theta(x)$. Pour un rayon dirigé vers les $x$ croissants, $\cos\theta>0$. On en déduit

$$\boxed{f(x)=\frac{\sin\theta_0\sqrt{1-\beta x/h_0}}{\sqrt{1-\sin^2\theta_0(1-\beta x/h_0)}}}.$$

La position est déterminée par $y(x)=\int_0^x f(\xi)\,\mathrm d\xi$ puisque $y(0)=0$.

### Q51
#### Solution

Avec $p=h_0/(N\beta)$ et $x_n=np$, un schéma d'Euler explicite donne

$$\boxed{y_{n+1}=y_n+p f(x_n)},\qquad y_0=0.$$

Voici un code équivalent aux compléments demandés (calcul de la pente et mise à jour). Les noms du DR7 ne sont pas disponibles.

```python
from math import pi, sin, sqrt

def trajectoire(N):
    h0, beta, theta0 = 2.0, 0.01, 2*pi/5
    p = h0 / (N * beta)

    def f(x):
        s = sin(theta0) * sqrt(max(0.0, 1 - beta*x/h0))
        return s / sqrt(1 - s*s)

    X = [n*p for n in range(N+1)]
    Y = [0.0]
    for n in range(N):
        Y.append(Y[n] + p*f(X[n]))
    return X, Y
```

### Q52
#### Solution

Les crêtes sont **orthogonales au vecteur d'onde**, donc au rayon en chaque point d'intersection. Tracer des rayons voisins par translation selon $Oy$, puis des fronts coupant orthogonalement toute cette famille. La pente locale d'un front est $\mathrm dy/\mathrm dx=-\cot\theta(x)$ pour l'incidence oblique considérée.

À l'approche du rivage, $\theta\to0$ : les rayons deviennent normaux au rivage, et **les crêtes tendent à s'aligner sur les isobathes** $x=\mathrm{constante}$. La fréquence étant conservée tandis que la célérité diminue, l'espacement normal des crêtes diminue aussi. C'est le redressement des fronts de houle qu'illustre la figure 6.

## Bilan

Le très petit écart de température des mers limite le rendement de Carnot à $7\,\%$ ; la boucle virtuelle à ammoniac donne environ $4\,\%$ avant prise en compte des auxiliaires. Pour la houle, la même relation de dispersion explique le seuil de croissance sous le vent et, sans vent, deux comportements distincts : dispersion en eau profonde, célérité $\sqrt{gh}$ et réfraction par la profondeur en eau peu profonde.
