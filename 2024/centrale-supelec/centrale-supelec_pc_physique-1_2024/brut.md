# Centrale-Supélec PC — Physique 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6f7cf3c83c2f32a108a1402f94748bd7136671f6#diff-bd48d3ed114d070654fa18ea0a648ef8b644bdcc9d23ae88caa4bee1fb2355ff) |

## Présentation du sujet

L'épreuve « À propos de l’environnement marin » comporte 52 questions en deux parties indépendantes. La partie A étudie un moteur thermique exploitant deux sources océaniques, puis un prototype à ammoniac. La partie B étudie successivement l'instabilité d'une interface eau-air, la dispersion de la houle et la réfraction des vagues près du rivage.

Les documents réponses figurent sur un feuillet distinct. Les valeurs approchées du cycle de l'ammoniac sont données à la précision des diagrammes.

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

Avec $T_c=299{,}15\ \mathrm K$ et $T_f=278{,}15\ \mathrm K$, on trouve **$\eta_{\mathrm C}=7{,}0\,\%$**. Ce rendement maximal est faible par rapport aux rendements usuels des moteurs thermiques, de l'ordre de quelques dizaines de pour cent. L'écart de température est petit devant $T_c$.

### Q3
#### Solution

Soit $d$ la profondeur comptée positivement vers le bas. La profondeur minimale cherchée est la **première intersection** de la courbe $T(d)$ avec l'horizontale

$$\boxed{T(d)=T(0)-20\ \mathrm K}.$$

Sur la figure 1, $T(0)\simeq26\,^\circ\mathrm C$. L'horizontale à **$6\,^\circ\mathrm C$** atteint le profil vers **$d_{\min}\simeq900\ \mathrm m$**.

### Q4
#### Solution

Pour de l'eau en équilibre hydrostatique, de masse volumique uniforme, avec $g$ constant et $P(0)=P^0$, on a $\mathrm dP/\mathrm dd=\rho_1g$. Par conséquent,

$$\boxed{P(d)=P^0+\rho_1 g d}.$$

À $900\ \mathrm m$, la pression absolue vaut **$P\simeq8{,}9\times10^6\ \mathrm{Pa}$**, soit **$89\ \mathrm{bar}$**.

### Q5
#### Solution

**Avantages :** ressource renouvelable et disponible de façon relativement régulière sur un site tropical adapté ; production sans combustion sur place. **Inconvénients :** rendement faible, grands échangeurs et grands débits à pomper, coût de la conduite profonde, corrosion et encrassement en milieu marin. Les prises et rejets d'eau peuvent aussi perturber localement l'écosystème.

## II — Centrale ETM en cycle fermé

On note $P_H=9\ \mathrm{bar}$ et $P_B=6\ \mathrm{bar}$ les deux pressions de fonctionnement. Les indices $\ell$ et $v$ désignent le liquide et la vapeur saturés.

### Q6
#### Solution

La branche gauche de la cloche est la **courbe d'ébullition** (liquide juste saturant), la branche droite la **courbe de rosée** (vapeur juste saturante). Entre les branches coexistent liquide et vapeur. Du côté gauche se trouve le liquide comprimé ou sous-refroidi ; du côté droit, la vapeur surchauffée.

Le **point critique** est le sommet de la cloche dans les deux diagrammes. Les propriétés du liquide et de la vapeur saturés y deviennent identiques et l'enthalpie de vaporisation s'annule. Pour le R717, **$T_{\rm crit}\simeq132\,^\circ\mathrm C$ et $P_{\rm crit}\simeq113\ \mathrm{bar}$**. Au-dessus de ces deux valeurs, le fluide est monophasé et supercritique.

### Q7
#### Solution

Sur le DR4 $(T,s)$, l'ordonnée du palier diphasé de chaque isobare donne la température de vaporisation :

$$\boxed{T_{\mathrm{vap,HP}}\simeq22\,^\circ\mathrm C},$$

$$\boxed{T_{\mathrm{vap,BP}}\simeq9\,^\circ\mathrm C}.$$

On les note aussi $T_H$ et $T_B$ respectivement. La pression la plus élevée correspond bien à la température de vaporisation la plus élevée.

### Q8
#### Solution

Sur le DR3 $(P,h)$, la largeur de la cloche mesurée **à pression fixée** donne $\Delta h_{\rm vap}=h_v-h_\ell$. À 9 bar, elle va d'environ $300$ à $1\,480\ \mathrm{kJ\,kg^{-1}}$. À 6 bar, elle va d'environ $240$ à $1\,470\ \mathrm{kJ\,kg^{-1}}$.

$$\boxed{\Delta h_{\mathrm{vap,HP}}\simeq1{,}18\times10^3\ \mathrm{kJ\,kg^{-1}}},$$

$$\boxed{\Delta h_{\mathrm{vap,BP}}\simeq1{,}23\times10^3\ \mathrm{kJ\,kg^{-1}}}.$$

### Q9
#### Solution

Pour une évolution réversible d'un fluide fermé soumis aux seules forces de pression, le premier et le deuxième principes donnent $\mathrm du=T\,\mathrm ds-P\,\mathrm dv$. En différentiant $h=u+Pv$, on obtient $\mathrm dh=T\,\mathrm ds+v\,\mathrm dP$. Pour le liquide incompressible comprimé à entropie constante,

$$\boxed{h_1-h_4\simeq v_\ell(P_H-P_B)>0}.$$

Le volume massique du liquide est très petit : pour $v_\ell\simeq1{,}6\times10^{-3}\ \mathrm{m^3\,kg^{-1}}$ (R717 liquide), le gain est d'environ $0{,}48\ \mathrm{kJ\,kg^{-1}}$. Sur le diagramme d'abscisse $h$, le trait est **presque vertical, montant très légèrement vers la droite**, et non rigoureusement isenthalpique.

### Q10
#### Solution

Le point 2 appartient à la courbe de rosée à 9 bar. Sur le DR3, on descend à 6 bar à $h_{2'}=h_2=h_{vH}$ constant. À cette pression, $h_{vH}>h_{vB}$ : le point $2'$ est **en vapeur surchauffée**. Sur le DR4, on relève $T_{2'}$ et $s_{2'}$ aux coordonnées du point $2'$.

On obtient **$T_{2'}\simeq13\,^\circ\mathrm C$, $h_{2'}\simeq1\,480\ \mathrm{kJ\,kg^{-1}}$ et $s_{2'}\simeq5{,}5\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$**. L'entropie augmente dans la détente réelle.

### Q11
#### Solution

Sur le DR3, l'intersection de l'isentrope issue de 2 avec l'isobare à 6 bar est **sous la cloche**, à $h_3\simeq1\,430\ \mathrm{kJ\,kg^{-1}}$. Sur le DR4, l'isentrope issue de 2 est verticale. Son intersection avec le palier à 6 bar donne $T_3=T_B$. On peut contrôler le titre et l'enthalpie avec les relations du mélange diphasé :

$$x_3=\frac{s_2-s_{\ell B}}{s_{vB}-s_{\ell B}},$$

$$h_3=h_{\ell B}+x_3\Delta h_{\mathrm{vap,BP}}.$$

On trouve **$x_3\simeq0{,}97$, $T_3\simeq9\,^\circ\mathrm C$ et $s_3=s_2\simeq5{,}35\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$**. Le point 3 est un mélange de liquide et de vapeur.

### Q12
#### Solution

**Sur $(P,h)$**, placer $1'$ sur la branche d'ébullition et 2 sur la branche de rosée à 9 bar. Tracer $1\to1'\to2$ horizontalement vers la droite. Descendre verticalement de 2 à $2'$. Parcourir ensuite l'isobare à 6 bar vers la gauche jusqu'au liquide saturé, en passant par 3. Fermer par $4\to1$, presque vertical vers le haut. Pour la turbine virtuelle, relier directement 2 à 3 par l'isentrope descendante vers la gauche.

**Sur $(T,s)$**, chauffer le liquide de 1 à $1'$, puis tracer le palier $1'\to2$ à $T_H$. Suivre l'isenthalpe de 2 à $2'$ vers le bas et la droite, puis l'isobare BP jusqu'à la rosée. Sur cette isobare, poursuivre sur le palier de température $T_B$ vers la gauche jusqu'à 3, puis 4.

La pompe ramène 4 à 1 à $s$ constant. **La turbine virtuelle est la verticale $2\to3$.**

### Q13
#### Solution

Les valeurs approchées complètent les données déjà inscrites sur le DR5. $x$ désigne ici la fraction massique de vapeur, y compris pour un corps monophasé.

| Point | T (°C) | P (bar) | $x$ | $h$ ($\mathrm{kJ\,kg^{-1}}$) | $s$ ($\mathrm{kJ\,kg^{-1}\,K^{-1}}$) |
|---|---:|---:|---:|---:|---:|
| 1 | 12 (énoncé) | 9 | 0 | 240 | 1,15 |
| $1'$ | ≈ 22 | 9 | 0 | ≈ 300 | ≈ 1,35 |
| 2 | ≈ 22 | 9 | 1 | ≈ 1 480 | ≈ 5,35 |
| $2'$ | ≈ 13 | 6 | 1 | $h_2$ | ≈ 5,5 |
| 3 | ≈ 9 | 6 | ≈ 0,97 | ≈ 1 430 | $s_2$ |
| 4 | ≈ 9 | 6 | 0 | ≈ 240, légèrement inférieur à $h_1$ | 1,15 |

### Q14
#### Solution

Le chauffage **isobare du liquide seul** est $1\to1'$. Pour une capacité massique moyenne,

$$\boxed{c_a=\frac{h_{1'}-h_1}{T_{1'}-T_1}}.$$

Avec les valeurs du tableau, le quotient $(300-240)/(22-12)$ donne **$c_a\simeq6\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$**. Cette estimation est sensible à la donnée $T_1=12\,^\circ\mathrm C$. En effet, une compression isentropique de liquide depuis 4 élève très peu sa température, qui reste voisine de $T_B\simeq9\,^\circ\mathrm C$.

### Q15
#### Solution

L'ammoniac s'évapore et se condense dans l'intervalle de températures disponible **à des pressions de quelques bars**. Avec l'eau, il faudrait travailler très en dessous de la pression atmosphérique ; la vapeur serait très peu dense, donc le débit volumique à traiter considérable. Un inconvénient de l'ammoniac est **sa toxicité en cas de fuite**.

### Q16
#### Solution

Soit un volume de contrôle fixe à une entrée et une sortie. On suit le système fermé constitué à l'instant $t$ du fluide dans ce volume et de la masse $\mathrm dm$ qui y entre entre $t$ et $t+\mathrm dt$. À $t+\mathrm dt$, il se compose du fluide dans le volume et de la masse sortie. Le régime permanent assure l'égalité des deux masses, $\mathrm dm=D_m\,\mathrm dt$, et la constance de l'énergie dans le volume de contrôle.

Les grandeurs étant uniformes sur chaque section, la variation d'énergie du système fermé est $\mathrm dm[u+V^2/2+gz]_e^s$, avec $u$ l'énergie interne massique et $V$ la vitesse. Le travail reçu des forces de pression sur les sections vaut $(P_ev_e-P_sv_s)\,\mathrm dm$, où $v$ est le volume massique. Le signe amont est positif, car la pression pousse le fluide entrant. Le signe aval est négatif, car le fluide sortant repousse l'extérieur.

Le premier principe appliqué à ce système fermé, avec les transferts $\mathcal P_u\,\mathrm dt$ et $\mathcal P_{\rm th}\,\mathrm dt$, donne après division par $\mathrm dt$ et regroupement avec $h=u+Pv$

$$D_m\left[h+\frac{V^2}{2}+gz\right]_e^s=\mathcal P_u+\mathcal P_{\rm th}.$$

Les variations d'énergies cinétique et potentielle étant négligées, on obtient **$\boxed{D_m(h_s-h_e)=\mathcal P_u+\mathcal P_{\rm th}}$**. $\mathcal P_u$ exclut le travail des pressions aux sections ; les deux puissances sont positives si elles sont reçues.

### Q17
#### Solution

Dans les deux cycles, l'ammoniac traverse l'évaporateur de 1 à 2 avec le même débit $\dot m_1=0{,}40\ \mathrm{kg\,s^{-1}}$, d'après la figure 3. L'évaporateur ne fournit aucun travail utile au fluide. Le bilan de Q16 donne

$$\boxed{\mathcal P_{\mathrm{th},E,R}=\mathcal P_{\mathrm{th},E,V}=\dot m_1(h_2-h_1)\simeq+0{,}50\ \mathrm{MW}}.$$

Le signe positif indique que l'ammoniac reçoit de la chaleur de l'eau chaude.

### Q18
#### Solution

L'évaporateur complet est calorifugé. L'eau chaude qui le traverse de 5 à 6 échange de la chaleur avec l'ammoniac. Elle ne reçoit aucun travail utile. En négligeant les pertes de charge côté eau, le premier principe donne

$$\boxed{\mathcal P_{\mathrm{th},ec}=\dot m_e c_e(T_6-T_5)<0}.$$

### Q19
#### Solution

L'échangeur à deux flux est adiabatique **vis-à-vis de l'extérieur**. Les puissances thermiques des deux fluides se compensent :

$$\boxed{\dot m_e=\frac{\dot m_1(h_2-h_1)}{c_e(T_5-T_6)}}.$$

Chaque kilogramme d'eau perd $6{,}0\ \mathrm{kJ}$. Avec la puissance non arrondie de Q17, il vient **$\dot m_e\simeq83\ \mathrm{kg\,s^{-1}}$**.

### Q20
#### Solution

La vanne est assimilée à un étranglement adiabatique, sans pièce mobile fournissant du travail. En régime permanent et avec les variations d'énergies cinétique et potentielle négligées entre les sections amont et aval, Q16 impose **$\boxed{h_{2'}=h_2}$**. La chute de pression n'est pas réversible.

### Q21
#### Solution

Sur la figure 3(a), le désurchauffeur reçoit le débit $\dot m_1$ provenant de la vanne et le débit de liquide injecté $\dot m_2$. Le débit $\dot m_3$ sort vers le condenseur. En régime stationnaire, le bilan massique donne

$$\boxed{\dot m_3=\dot m_1+\dot m_2=0{,}45\ \mathrm{kg\,s^{-1}}}.$$

### Q22
#### Solution

Il n'y a pas de travail utile au condenseur. En utilisant $h_3-h_4=x_3\Delta h_{\mathrm{vap,BP}}\simeq1{,}19\ \mathrm{MJ\,kg^{-1}}$, on obtient

$$\boxed{\mathcal P_{C,R}=\dot m_3(h_4-h_3)\simeq-0{,}54\ \mathrm{MW}},$$

$$\boxed{\mathcal P_{C,V}=\dot m_1(h_4-h_3)\simeq-0{,}48\ \mathrm{MW}}.$$

Les deux signes négatifs traduisent une **cession de chaleur** par l'ammoniac. Dans le cas réel, le débit comprend le liquide injecté.

### Q23
#### Solution

Le condenseur est isolé de l'extérieur. L'eau froide reçoit donc $\mathcal P_{ef}=-\mathcal P_{C,R}$. Comme à la Q18, la puissance reçue par l'eau vaut $\dot m_e c_e(T_8-T_7)$. On en déduit

$$\boxed{T_8=T_7+\frac{\dot m_3(h_3-h_4)}{\dot m_e c_e}\simeq6{,}6\,^\circ\mathrm C}.$$

### Q24
#### Solution

Pour la turbine virtuelle adiabatique,

$$\boxed{\mathcal P_{T,V}=\dot m_1(h_3-h_2)\simeq-20\ \mathrm{kW}}.$$

La baisse d'enthalpie est de l'ordre de $50\ \mathrm{kJ\,kg^{-1}}$. Le signe négatif signifie que **le fluide fournit de la puissance à l'arbre**.

### Q25
#### Solution

La compression adiabatique consomme le travail massique $w_P=h_1-h_4\simeq0{,}48\ \mathrm{kJ\,kg^{-1}}$ d'après Q9. Sur la figure 3(a), la pompe est située entre la sortie du condenseur et le piquage d'injection. Elle est donc traversée par $\dot m_3$ dans le montage réel, et par $\dot m_1$ dans le cycle virtuel.

$$\boxed{\mathcal P_{P1,R}=\dot m_3w_P\simeq+0{,}22\ \mathrm{kW}},$$

$$\boxed{\mathcal P_{P1,V}=\dot m_1w_P\simeq+0{,}19\ \mathrm{kW}}.$$

Ces puissances positives correspondent au travail fourni par la pompe au liquide.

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

Pour l'air, $\rho_2[\partial_t\vec V_2+(\vec V_2\cdot\nabla)\vec V_2]=-\nabla p_2+\rho_2\vec g$. Comme $U\vec u_x$ est uniforme, sa dérivée spatiale est nulle et le terme convectif se réduit à

$$(\vec V_2\cdot\nabla)\vec V_2=U\partial_x\vec v_2+(\vec v_2\cdot\nabla)\vec v_2.$$

Le dernier terme est d'ordre deux. Avec $\vec v_2=\nabla\varphi_2$ et $U$ constant, l'accélération au premier ordre est le gradient de $(\partial_t+U\partial_x)\varphi_2$. L'intégration spatiale donne

$$\boxed{\partial_t\varphi_2+U\partial_x\varphi_2+\frac{p_2}{\rho_2}+gz=C_2(t)}.$$

## IV — Conditions limites

### Q31
#### Solution

On a $\vec v_1=(\partial_x\varphi_1,0,\partial_z\varphi_1)$ dans la base du sujet. Le fond solide fixe est imperméable :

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

La condition physique est la **continuité de la pression sur l'interface réelle**, en $z=\eta$, puisque la tension superficielle est négligée. Dans les expressions de pression, remplacer $\eta$ par 0 comme altitude d'évaluation des dérivées de $\varphi_i$ n'affecte que le second ordre. En revanche, le terme hydrostatique $g\eta$ est du premier ordre et doit être conservé. Après élimination de $p_{\text{réf}}$ :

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

On a utilisé $U=100/3{,}6\ \mathrm{m\,s^{-1}}$. L'inégalité est stricte pour la croissance exponentielle. À la longueur d'onde limite, $1/k\simeq0{,}094\ \mathrm m$. Il faut donc $h\gg0{,}094\ \mathrm m$.

Dès $h\simeq0{,}30\ \mathrm m$, $kh$ dépasse 3 et $\tanh(kh)$ diffère de 1 de moins de $0{,}5\,\%$.

## VI — Propagation de la houle sans vent

### Q42
#### Solution

Pour $U=0$, V.1 donne

$$\omega^2=\frac{(\rho_1-\rho_2)gk}{\rho_1/\tanh(kh)+\rho_2}.$$

Comme $0<\tanh(kh)\le 1$, le terme $\rho_2\tanh(kh)/\rho_1$ est au plus de l'ordre de $\rho_2/\rho_1$. On néglige ces deux termes devant 1 après avoir divisé par $\rho_1$ et multiplié par $\tanh(kh)$. D'où **$\boxed{\omega^2=gk\tanh(kh)}$**.

### Q43
#### Solution

En eau profonde, $\omega^2\simeq gk$. Pour la branche se propageant vers les $x$ croissants,

$$\boxed{c_\varphi=\frac{\omega}{k}=\sqrt{\frac{g}{k}}},$$

$$\boxed{c_g=\frac{\mathrm d\omega}{\mathrm dk}=\frac12\sqrt{\frac{g}{k}}}.$$

La propagation est **dispersive** : la célérité de phase dépend de $k$. Les grandes longueurs d'onde sont les plus rapides.

### Q44
#### Solution

L'enveloppe s'élargit au cours du temps dans les deux cas, donc **les deux propagations sont dispersives**. En eau profonde, $c_g=\tfrac12\sqrt{g/k}$ décroît avec $k$. Les composantes de grande longueur d'onde avancent donc plus vite et se retrouvent à l'avant, à droite.

À $t_r=400$, l'écart entre crêtes en (b) passe d'environ 5 unités de $x_r$ à l'arrière à 8 ou 9 à l'avant. L'écart diminue de gauche à droite en (a). **La figure 5(b) correspond à la houle en eau profonde.**

### Q45
#### Solution

En eau peu profonde $\tanh(kh)\simeq kh$, donc $\omega^2\simeq gh\,k^2$. Pour la branche positive, $\omega\simeq k\sqrt{gh}$. Le calcul du quotient $c_\varphi=\omega/k$ et de la dérivée $c_g=\mathrm d\omega/\mathrm dk$ donne

$$\boxed{c_\varphi=c_g=\sqrt{gh}}.$$

La propagation est non dispersive à cet ordre, pour une profondeur fixée.

### Q46
#### Solution

Le profil initial est centré en $x_r=0$, comme sur la figure 5 à $t_r=0$. Les composantes se propagent toutes à la même vitesse, donc le profil entier est **translaté de $150$ unités vers la droite**, sans déformation.

$$\boxed{\eta(x_r,300)=\eta(x_r-150,0)}.$$

Sur la ligne repérée $t_r=300$ du DR6, on peut placer les extrema principaux avec les repères approchés suivants. L'écart à la ligne de référence est exprimé en fraction de la hauteur $A$ de la crête centrale, identique à celle du profil initial.

| $x_r$ | 144 | 147 | 150 | 153 | 156 |
|---|---:|---:|---:|---:|---:|
| Écart à la ligne de référence divisé par $A$ | $0{,}4$ | $-0{,}8$ | $1$ | $-0{,}8$ | $0{,}4$ |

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

Avec $p=h_0/(N\beta)$, $x_n=np$ et $y_0=0$, la pente au bord droit de l'intervalle donne la récurrence

$$\boxed{y_{n+1}=y_n+p f(x_{n+1})}.$$

Dans le DR7, on complète la fonction de pente en calculant le sinus local, puis le quotient de Q50.

```python
def f(x):
    s = mt.sin(theta0) * mt.sqrt(1 - beta * x / h0)
    return s / mt.sqrt(1 - s**2)
```

Dans la boucle du DR7, l'affectation de l'ordonnée est à compléter à la ligne 20. Elle utilise l'abscisse suivante déjà calculée. La ligne 22 citée dans l'énoncé ajoute cette ordonnée à `Y`.

```python
x = X[n] + p
y = Y[n] + p * f(x)
```

### Q52
#### Solution

Les crêtes sont **orthogonales au vecteur d'onde**, donc au rayon en chaque point d'intersection. Tracer des rayons voisins par translation selon $Oy$, puis des fronts coupant orthogonalement toute cette famille. La pente locale d'un front est $\mathrm dy/\mathrm dx=-\cot\theta(x)$ pour l'incidence oblique considérée. Sur le DR8, avec $x$ en abscisse et $y$ en ordonnée, on obtient par exemple les points suivants en intégrant cette pente à partir de trois points successifs du rayon.

| Front | Points $(x,y)$ à relier, en mètres |
|---|---|
| Premier | (0, 138), (25, 127), (55, 108), (75, 92), (100, 68), (125, 37), (145, 6) |
| Deuxième | (95, 195), (115, 171), (140, 135), (160, 98), (180, 47), (190, 9) |
| Troisième | (155, 197), (165, 176), (175, 150), (185, 118), (195, 71), (199, 34), (200, 5) |

À l'approche du rivage, $\theta\to0$. Les rayons deviennent normaux au rivage et **les crêtes tendent à s'aligner sur les isobathes** $x=\mathrm{constante}$. La fréquence étant conservée tandis que la célérité diminue, l'espacement normal des crêtes diminue aussi. Sur la figure 6, les lignes d'écume se courbent et épousent de plus en plus l'orientation du littoral à son voisinage.

## Bilan

Le très petit écart de température des mers limite le rendement de Carnot à $7\,\%$ ; la boucle virtuelle à ammoniac donne environ $4\,\%$ avant prise en compte des auxiliaires. Pour la houle, la même relation de dispersion explique le seuil de croissance sous le vent et, sans vent, deux comportements distincts : dispersion en eau profonde, célérité $\sqrt{gh}$ et réfraction par la profondeur en eau peu profonde.
