# Centrale-Supélec TSI — Sciences industrielles 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3b6b93550e2f1a026fe87948ea5b9853be44fcf1#diff-08f03bd1910071d4421d2a4e7a98c88bc274e3b6802b1fad1cb59bc6c5d1ebd9) |

## Présentation du sujet

L'épreuve, d'une durée de 4 h avec calculatrice autorisée, porte sur le robot de pharmacie SINTESI. La partie I établit le modèle du bras et de sa motorisation. La partie II vérifie le dimensionnement du freinage, règle l'asservissement de position et compare les têtes SLIM et EUCLID3D. La partie III étudie la perturbation de la rotation de la tête par la translation du chariot.

Les figures numérotées se trouvent dans le sujet. Les figures A à F figurent dans le document réponse publié séparément.

## Partie I — Modélisation du robot SINTESI

**I.A – Architecture du bras manipulateur 3 axes**

### Q1
#### Solution

Le graphe minimal est une **chaîne ouverte à trois liaisons** :

```text
0 (bâti) — glissière X — 10 (chariot) — glissière Z — 20 (ascenseur)
                                                       |
                                                pivot d'axe (F,Z)
                                                       |
                                                   30 (tête)
```

Les trois mobilités indépendantes sont paramétrées par $x$, $z$ et $\theta$.

### Q2
#### Solution

Placer les symboles dans les ellipses de l'épure en perspective de la figure A. La direction $\vec X$, horizontale sur le robot, est oblique sur le dessin.

| Pièces à raccorder | Symbole et orientation | Implantation sur l'épure |
|---|---|---|
| 0 et 10 | Glissière de direction $\vec X$ | Guide horizontal fixé au bâti, coulisseau lié au chariot repéré par $A$ |
| 10 et 20 | Glissière de direction $\vec Z$ | Guide vertical porté par le chariot, coulisseau lié à l'ascenseur repéré par $D$ |
| 20 et 30 | Pivot d'axe $(F,\vec Z)$ | Une partie liée à l'ascenseur, l'autre à la tête, sur la verticale passant par $F$ |

Il n'y a **pas de liaison directe entre 30 et 0**.

### Q3
#### Solution

Sur la figure A, les rayons primitifs du réducteur sont $R_{11}=16\ \mathrm{mm}$ et $R_{12a}=37\ \mathrm{mm}$. La courroie non croisée impose $R_{11}\omega_{11}=R_{12a}\omega_{12}$.

$$\boxed{\rho_1=\frac{R_{11}}{R_{12a}}=\frac{16}{37}\simeq0{,}432}$$

Au contact avec le brin fixe, la composante du rayon suivant $\vec Y$ vaut $+R_{12b}=24\ \mathrm{mm}$. La rotation de 12 y donne une vitesse $-R_{12b}\omega_{12}\vec X$ par rapport au chariot. Le non-glissement impose $v_x-R_{12b}\omega_{12}=0$.

$$\boxed{\rho_x=R_{12b}\rho_1\simeq0{,}0104\ \mathrm{m\,rad^{-1}}}$$

$\rho_1$ est sans dimension. La valeur de $\rho_x$ est cohérente avec l'arrondi à $0{,}01\ \mathrm{m\,rad^{-1}}$ imposé pour la suite.

**I.B – Analyse des déplacements mesurés**

### Q4
#### Solution

Le filtre de gain statique unité vérifie

$$\tau\dot a_{xf}(t)+a_{xf}(t)=a_x(t).$$

Avec la dérivée arrière à l'instant $iT_e$, pour $i\geq 1$ :

$$\boxed{a_{xf}[i]=\frac{\tau}{\tau+T_e}a_{xf}[i-1]+\frac{T_e}{\tau+T_e}a_x[i]}$$

La même récurrence s'applique à $a_{zf}$ avec l'entrée $a_z$. Comme $\tau=5T_e$, **$A=5/6$ et $B=1/6$**.

### Q5
#### Solution

À la suite de l'initialisation donnée :

```python
A = tau / (tau + Te)
B = Te / (tau + Te)
for i in range(1, N):
    axf[i] = A * axf[i - 1] + B * ax[i]
```

### Q6
#### Solution

Par rectangles à gauche, en supposant le bras initialement au repos :

```python
vxf = np.zeros(N)
for i in range(1, N):
    vxf[i] = vxf[i - 1] + Te * axf[i - 1]
```

Si l'acquisition commence en mouvement, il faut affecter la vitesse initiale connue à `vxf[0]` avant la boucle.

### Q7
#### Solution

Sur la figure 7, on relève le maximum de $|a_{xf}|$ et la **pente maximale en valeur absolue** de $x(t)$. Avec les échantillons, les estimations correspondantes sont `np.max(np.abs(axf))` et `np.max(np.abs(vxf))`. On les compare respectivement à $2\ \mathrm{m\,s^{-2}}$ et $2{,}5\ \mathrm{m\,s^{-1}}$.

Sur le trait plein du graphe de gauche, l'accélération atteint environ **$2{,}4\ \mathrm{m\,s^{-2}}$ en module**, avec de brèves pointes autour de plateaux proches de $\pm2\ \mathrm{m\,s^{-2}}$. Ces pointes dépassent la limite spécifiée.

Vers $4{,}2\ \mathrm s$, la tangente à $x(t)$ donne une vitesse maximale d'environ **$2{,}3\ \mathrm{m\,s^{-1}}$**, inférieure à la limite de $2{,}5\ \mathrm{m\,s^{-1}}$. Le profil triangulaire de Q9 explique cet écart sur la course étudiée.

**I.C – Modélisations de l'axe X**

### Q8
#### Solution

On prend $x(0)=0$. La symétrie donne $t_2=2t_1$. Les allures à tracer sont définies par :

$$a_x(t)=
\begin{cases}
v_1/t_1 & 0<t<t_1,\\
-v_1/(t_2-t_1) & t_1<t<t_2,\\
0 & \text{avant et après le mouvement}.
\end{cases}$$

$$x(t)=
\begin{cases}
0 & t\leq 0,\\
\dfrac{v_1}{2t_1}t^2 & 0\leq t\leq t_1,\\
\dfrac{v_1t_2}{2}-\dfrac{v_1}{2(t_2-t_1)}(t_2-t)^2 & t_1\leq t\leq t_2,\\
\dfrac{v_1t_2}{2} & t\geq t_2 .
\end{cases}$$

La position relie **deux arcs paraboliques à tangente commune** de pente $v_1$ en $t_1$, où $x(t_1)=v_1t_1/2$. Les tangentes sont horizontales au départ et à l'arrivée.

### Q9
#### Solution

La pente initiale donne $v_1=a_{\max}t_1$. L'aire du triangle de vitesse vaut $d=v_1t_2/2=a_{\max}t_1^2$. Ainsi,

$$\boxed{t_2=2\sqrt{\frac{d}{a_{\max}}}\simeq 2{,}32\ \mathrm s}$$

Pour $d=2{,}7\ \mathrm m$, on a $t_1\simeq1{,}16\ \mathrm s$ et **$v_1=\sqrt{a_{\max}d}\simeq2{,}32\ \mathrm{m\,s^{-1}}<v_{\max}$**.

### Q10
#### Solution

En convention récepteur, pour un enroulement, en régime sinusoïdal :

$$\boxed{\underline V=\underline E+(R+\mathrm j L\omega_e)\underline I_s}$$

$\omega_e$ est la pulsation **électrique** ; avec six pôles, elle vaut trois fois la vitesse angulaire mécanique en régime synchrone.

### Q11
#### Solution

La puissance électromagnétique est la somme des puissances actives associées aux trois f.é.m. simples. Avec $E$ et $I_s$ en valeurs efficaces :

$$\boxed{P_{em}=3EI_s\cos\psi}$$

### Q12
#### Solution

Soit $k_{pp}=0{,}54\ \mathrm{V\,s\,rad^{-1}}$ la constante de f.é.m. entre phases. À vitesse mécanique positive $\omega_m$, on a $E=k_{pp}\omega_m/\sqrt 3$. La relation $P_{em}=C_{em}\omega_m$ donne

$$C_{em}=\sqrt 3\,k_{pp} I_s\cos\psi.$$

Pour $\psi=0$ ou $\pi$, le couple est proportionnel au courant pris avec son signe, comme pour une MCC à flux constant :

$$\boxed{K=\sqrt 3\,k_{pp}\simeq 0{,}935\ \mathrm{N\,m\,A^{-1}}}$$

Cette unité est équivalente au weber. La suite impose $K=0{,}9\ \mathrm{Wb}$.

### Q13
#### Solution

Avec la constante imposée et le couple nominal de $3{,}93\ \mathrm{N\,m}$ :

$$\boxed{I_N=\frac{C_N}{K}\simeq4{,}37\ \mathrm A}$$

### Q14
#### Solution

En étoile, la mesure entre deux bornes porte sur deux enroulements en série : $R=5{,}96/2=2{,}98\ \Omega$. Les pertes de la machine synchrone valent $3RI_{sN}^2\simeq158\ \mathrm W$. L'égalité avec $rI_N^2$ impose

$$\boxed{r=\frac{3RI_{sN}^2}{I_N^2}\simeq8{,}3\ \Omega}$$

### Q15
#### Solution

En régime permanent, la chute inductive est nulle. Avec $r=8\ \Omega$ et $\omega_N=2\pi\times3000/60$ en $\mathrm{rad\,s^{-1}}$ :

$$\boxed{U_N=K\omega_N+rI_N\simeq318\ \mathrm V}$$

**I.D – Validation du dimensionnement de l'axe X**

### Q16
#### Solution

Au démarrage, la f.é.m. $K\omega_m$ est nulle. Dans le modèle causal de la figure 12, le bloc électrique est $1/r$ et donne **$U/r=320/8=40\ \mathrm A$**. Cela explique l'ordre de grandeur du pic, d'environ $35\ \mathrm A$ sur la figure 13. Le courant diminue ensuite à mesure que la f.é.m. augmente.

### Q17
#### Solution

À vide et à conditions initiales nulles, la figure 12 donne $Jp\Omega_m=KI$ et $rI=U-K\Omega_m$. Après élimination de $I$, la forme canonique est

$$\boxed{\left.\frac{\Omega_m(p)}{U(p)}\right|_{C_r=0}=\frac{1/K}{1+\tau_m p}}$$

La constante de temps vaut $\tau_m=rJ/K^2$.

### Q18
#### Solution

Sur le zoom de la figure 13, l'échelon est appliqué à $t_0=20\ \mathrm{ms}$. La vitesse atteint $63{,}2\,\%$ de son plateau à environ $355\ \mathrm{rad\,s^{-1}}$, soit $224\ \mathrm{rad\,s^{-1}}$, vers $t_{63}=22\ \mathrm{ms}$. La constante de temps est donc d'environ $2\ \mathrm{ms}$.

$$\boxed{J=\frac{K^2}{r}(t_{63}-t_0)\simeq2{,}0\times10^{-4}\ \mathrm{kg\,m^2}}$$

Cette estimation concorde avec $I_{11}=2{,}0\times10^{-4}\ \mathrm{kg\,m^2}$ au tableau 2.

### Q19
#### Solution

Tous les centres de masse sont entraînés en translation à $v_x$ ; seuls 11 et 12 ont en plus une vitesse de rotation non nulle. En notant $M=m_{10}+m_{11}+m_{12}+m_{13}+m_{20}+m_{30}$,

$$E_c(E/0)=\frac12 Mv_x^2+\frac12 I_{11}\omega_{11}^2+\frac12 I_{12}\omega_{12}^2.$$

Les rapports cinématiques donnent $E_c(E/0)=J_{1eq}\omega_{11}^2/2$, avec

$$\boxed{J_{1eq}=I_{11}+\rho_1^2 I_{12}+M\rho_x^2}$$

### Q20
#### Solution

La pesanteur ne travaille pas dans le déplacement horizontal, les actions des guidages idéaux ont une puissance nulle et les efforts résistants sont négligés. Le théorème de l'énergie cinétique donne $\mathrm dE_c/\mathrm dt=C_m\omega_{11}$, puis $C_m=J_{1eq}\dot\omega_{11}$ pendant le mouvement. Avec les valeurs imposées,

$$\boxed{|C_m|=J_{1eq}\frac{a_{\max}}{\rho_x}=1{,}6\ \mathrm{N\,m}}$$

Ce besoin est inférieur au couple rotor bloqué ($3{,}28\ \mathrm{N\,m}$), au couple nominal ($3{,}93\ \mathrm{N\,m}$) et au couple impulsionnel ($8{,}86\ \mathrm{N\,m}$). **La capacité en couple convient pour l'accélération étudiée.**

## Partie II — Validation des performances du robot

**II.A – Justification et dimensionnement des résistances de dissipation**

### Q21
#### Solution

La puissance mécanique est **$P_m=C_m\omega_m$**. Sur la figure B, la vitesse atteint environ $\pm220\ \mathrm{rad\,s^{-1}}$. Les créneaux du couple approché valent $\pm1{,}6\ \mathrm{N\,m}$ en traction et $\pm1{,}0\ \mathrm{N\,m}$ au freinage.

| Phase | Intervalle approximatif (s) | Signe de $\omega_m$ | Signe de $C_m$ | Segment de puissance (W) |
|---|---:|---:|---:|---|
| Accélération aller | 3 à 4,2 | $+$ | $+$ | De 0 à +350 |
| Freinage aller | 4,2 à 5,4 | $+$ | $-$ | De −220 à 0 |
| Accélération retour | 11,4 à 12,6 | $-$ | $-$ | De 0 à +350 |
| Freinage retour | 12,6 à 13,8 | $-$ | $+$ | De −220 à 0 |

Les arrêts intercalés sont à puissance mécanique nulle. Au freinage, l'énergie rendue par la machine peut charger le condensateur $C_f$. Le pont de diodes ne la renvoie pas au réseau : **$K_f$ et $R_f$ permettent de la dissiper pour éviter une surtension du bus continu**.

### Q22
#### Solution

En attribuant à la résistance toute la puissance mécanique récupérée, la crête à dissiper correspond au minimum de $P_m$.

$$\boxed{P_{\text{crête}}\simeq1{,}0\times220\ \mathrm W\simeq0{,}22\ \mathrm{kW}}$$

Les deux triangles de freinage, de base environ $1{,}2\ \mathrm s$, donnent au total $E_f\simeq2\times1{,}2\times220/2\simeq260\ \mathrm J$. Le cycle complet dure environ $15\ \mathrm s$.

$$\boxed{\overline P_f=\frac{E_f}{T_{\rm cycle}}\simeq18\ \mathrm W}$$

La résistance préconisée de $39\ \Omega$ convient en puissance pour ce cycle. Elle admet $3\ \mathrm{kW}$ en crête et $90\ \mathrm W$ en moyenne.

**II.B – Réglage des asservissements de position**

### Q23
#### Solution

La commande est en cascade : **boucle de position** extérieure, **boucle de vitesse**, puis **régulation de courant** au plus près de l'actionneur. La limitation du courant borne le **couple électromagnétique**, donc l'accélération disponible à charge donnée.

### Q24
#### Solution

Pour le petit échelon, la boucle de vitesse peut répondre en régime linéaire. Le grand échelon sollicite le **bloc de limitation de courant** : pendant la saturation, le couple est plafonné et la vitesse varie à pente presque constante. Une fois la saturation quittée, on retrouve la fin de réponse du régime linéaire. Les deux réponses ne sont donc pas proportionnelles.

### Q25
#### Solution

Sur l'essai non saturé de la figure 17, la vitesse passe de 0 à environ $300\ \mathrm{tr\,min^{-1}}$ sous un échelon de même amplitude, d'où $K\simeq1$.

L'échelon commence à $20\ \mathrm{ms}$. Le seuil de $190\ \mathrm{tr\,min^{-1}}$, à $63{,}2\,\%$ du plateau, est franchi vers $40\ \mathrm{ms}$. On identifie donc $\tau\simeq20\ \mathrm{ms}$ et

$$\boxed{H(p)=\frac{1}{1+0{,}020p}}$$


### Q26
#### Solution

Les $10\,000$ points correspondent à $2\pi$ radians sur l'arbre moteur :

$$\boxed{K_{cod}=\frac{10\,000}{2\pi}\simeq1{,}59\times10^3\ \mathrm{points\,rad^{-1}}}$$

Pour que l'écart en points s'annule quand $x=x_c$, il faut $Ax_c=K_{cod}x/\rho_x$ à cette position. D'où

$$\boxed{A=\frac{K_{cod}}{\rho_x}\simeq1{,}59\times10^5\ \mathrm{points\,m^{-1}}}$$

### Q27
#### Solution

Un point représente $2\pi/10\,000\simeq6{,}28\times10^{-4}\ \mathrm{rad}$, soit $0{,}036^\circ$ sur le moteur. Le pas linéaire correspondant vaut

$$\boxed{\delta x=\rho_x\frac{2\pi}{10\,000}\simeq6{,}28\ \mathrm{\mu m}}$$

**La résolution est compatible avec la tolérance de $0{,}5\ \mathrm{mm}$**, environ 80 fois plus grande ; elle ne garantit pas à elle seule la précision de la boucle.

### Q28
#### Solution

Le produit autour de la boucle est celui du correcteur, de la boucle de vitesse, de l'intégrateur vitesse-position angulaire et du codeur :

$$\boxed{\mathrm{FTBO}(p)=\frac{K_pK_{cod}}{p(1+\tau p)}}$$

### Q29
#### Solution

La phase vaut $-90^\circ-\arctan(\omega\tau)$. Pour une marge de $45^\circ$, le passage à $0\ \mathrm{dB}$ doit se faire à $\omega=1/\tau=50\ \mathrm{rad\,s^{-1}}$. En imposant un module unité à cette pulsation :

$$\boxed{K_{p,\max}=\frac{\sqrt 2}{\tau K_{cod}}\simeq 0{,}0444\ \mathrm{rad\,s^{-1}\,point^{-1}}}$$

Pour $0<K_p\leq K_{p,\max}$, la marge est au moins égale à $45^\circ$. Le réglage à la limite donne $K_pK_{cod}\simeq70{,}7\ \mathrm{s^{-1}}$, cohérent avec $K_1=70\ \mathrm{s^{-1}}$ retenu.

### Q30
#### Solution

Dans la boucle à retour unitaire en mètres, la transformée de l'erreur est

$$\mu(p)=\frac{V_x}{p^2}\frac{p(1+\tau p)}{p(1+\tau p)+K_1}.$$

Le dénominateur de la boucle fermée est $\tau p^2+p+K_1$. Ses coefficients strictement positifs placent ses deux racines dans le demi-plan de partie réelle négative. Le théorème de la valeur finale donne

$$\boxed{\Delta x_v=\lim_{p\to0}p\mu(p)=\frac{V_x}{K_1}}$$

### Q31
#### Solution

L'intégrateur de la boucle ouverte assure une **erreur permanente nulle sur un échelon** dans le modèle non perturbé, donc inférieure à $0{,}5\ \mathrm{mm}$. À vitesse maximale :

$$\boxed{|\Delta x_v|_{\max}=\frac{2{,}5}{70}\ \mathrm m\simeq35{,}7\ \mathrm{mm}<50\ \mathrm{mm}}$$

**Les deux exigences de précision sont satisfaites pour l'axe X modélisé**, avec la marge de phase demandée. L'extension à Z suppose une boucle réglée de façon équivalente.

**II.C – Validation du choix de la tête EUCLID3D**

**II.C.1) Présentation du système de préhension — II.C.2) Validation du gain de temps**

### Q32
#### Solution

Dans E2, les six actions sont successives. Dans E3, les sous-états « Positionnement boîtes » et « Alignement boîtes sur rangée » se suivent. La durée de chacun est le maximum des durées de ses deux branches parallèles. Dans E4, le tapis fonctionne pendant $2\ \mathrm s$ entre l'ouverture et la fermeture de la trappe.

$$
\begin{aligned}
T_{\rm E2}&=(1{,}5+0{,}5+1+0{,}5+0{,}5+0{,}5)\ \mathrm s\\
&=4{,}5\ \mathrm s,\\
T_{\rm E3}&=\bigl[\max(2;1{,}5)+\max(0{,}5;0{,}5+0{,}5+1)\bigr]\ \mathrm s\\
&=4\ \mathrm s,\\
T_{\rm E4}&=(0{,}5+2+0{,}5)\ \mathrm s\\
&=3\ \mathrm s.
\end{aligned}
$$

### Q33
#### Solution

Le rang est différent de 1 en première position seulement. Le passage par E3 s'insère donc après la première prise, avant le passage à $i=2$.

| État | Position ou trajet | $i$ | Durée (s) |
|---|---|---:|---:|
| E1 | Délivrance → pos1 | 1 | 2 |
| E2 | pos1 | 1 | 4,5 |
| E3 | pos1 | 1 | 4 |
| E1 | pos1 → pos2 | 2 | 1,4 |
| E2 | pos2 | 2 | 4,5 |
| E1 | pos2 → pos3 | 3 | 2,5 |
| E2 | pos3 | 3 | 4,5 |
| E1 | pos3 → délivrance | 4 | 2 |
| E4 | Délivrance | 4 | 3 |

### Q34
#### Solution

Les quatre trajets durent au total $7{,}9\ \mathrm s$. Il faut y ajouter trois prises E2, un retour de boîte E3 et la délivrance E4.

$$\boxed{T_E=(7{,}9+3\times4{,}5+4+3)\ \mathrm s=28{,}4\ \mathrm s}$$

Le gain par rapport aux $34{,}8\ \mathrm s$ de SLIM est de **$6{,}4\ \mathrm s$**, soit environ **$18\,\%$**. Sur les trajets seuls, le gain est de $10{,}8-7{,}9=2{,}9\ \mathrm s$.

**II.C.3) Validation du gain énergétique**

### Q35
#### Solution

L'énergie tracée est l'énergie **prélevée**, non l'énergie cinétique du bras :

$$E(t)=E(0)+\int_0^t P_{\text{prélevée}}(u)\,\mathrm du.$$

Le pont de diodes ne permet pas de restitution au réseau. La puissance prélevée est positive ou nulle : l'énergie est **non décroissante**.

Dans la zone à compléter de la figure E, la croissance initiale se raccorde vers $2\ \mathrm s$ au palier voisin de $220\ \mathrm J$. La fin du premier déplacement est freinée. Le palier se prolonge jusqu'au départ vers pos2, vers $11{,}5\ \mathrm s$.

L'énergie augmente de nouveau pendant le trajet vers pos2 et atteint un palier voisin de $680\ \mathrm J$ vers $13\ \mathrm s$. Ce palier se prolonge au-delà de $14\ \mathrm s$. Placer les verticales de changement d'allure aux trois dates indiquées.

### Q36
#### Solution

Les cumuls partent de zéro. Les paliers finaux donnent environ $W_S=1\,930\ \mathrm J$ pour SLIM (figure 24) et $W_E=1\,220\ \mathrm J$ pour EUCLID3D (figure E).

$$\boxed{\Delta W=W_S-W_E\simeq710\ \mathrm J}$$

$$\boxed{\frac{\Delta W}{W_S}\simeq37\,\%}$$

## Partie III — Validation de la structure de correction de l'axe Thêta

**III.A – Analyse du mouvement de l'axe Thêta**

### Q37
#### Solution

Le passage au magasin opposé demande un **demi-tour**. La variation lue sur la figure 25, environ $3{,}15\ \mathrm{rad}$, est proche de $\pi\ \mathrm{rad}$.

Le palier de vitesse est proche de $1{,}75\ \mathrm{rad\,s^{-1}}$ et le pic atteint environ $1{,}78\ \mathrm{rad\,s^{-1}}$, soit $102^\circ\,\mathrm{s^{-1}}$ pour une limite à $100^\circ\,\mathrm{s^{-1}}$.

Entre $9{,}69$ et $9{,}79\ \mathrm s$, la vitesse croît d'environ $0{,}49$ à $1{,}38\ \mathrm{rad\,s^{-1}}$. La pente moyenne sur cet intervalle vaut déjà $8{,}9\ \mathrm{rad\,s^{-2}}$, au-dessus de la limite de $6{,}98\ \mathrm{rad\,s^{-2}}$. L'essai montre donc un léger dépassement en vitesse et un dépassement net en accélération.

**III.B – Modèle causal couplé des axes X et Thêta**

### Q38
#### Solution

On applique **le théorème du moment dynamique à la tête 30, au point $F$, dans le référentiel galiléen 0, en projection sur $\vec Z$**. Le pivot parfait et la pesanteur ont un moment nul sur cet axe. Le couple de sortie du réducteur idéal est $C_{m\theta}/\rho_3$. Le moment dynamique projeté comporte le terme de rotation autour de $F$ et le terme d'entraînement par l'accélération de $F$ :

$$\frac{C_{m\theta}}{\rho_3}
=(I_{30}+m_{30}R_{30}^2)\ddot\theta
+(\overrightarrow{FG_{30}}\mathbin{\times}m_{30}\vec a_F)\cdot\vec Z.$$

Seule la composante $\ddot x\,\vec X$ de $\vec a_F$ contribue à la projection sur $\vec Z$. Avec $\overrightarrow{FG_{30}}=R_{30}\vec Y_{30}$ et $\vec Y_{30}\cdot\vec Y=\cos\theta$, le dernier terme vaut $-m_{30}R_{30}\ddot x\cos\theta$. On retrouve (III.1).

### Q39
#### Solution

L'équation (III.1) résolue en accélération donne

$$\boxed{\ddot\theta=\frac{1}{J_3}\left(\frac{C_{m\theta}}{\rho_3}+m_{30}R_{30}\ddot x\cos\theta\right)}$$

Dans la figure F, utiliser $\dot\omega_{11}$ disponible en sortie de $1/J_{1eq}$ ou dériver le signal $\omega_{11}$ à l'entrée de la zone. Multiplier par $\cos\theta$ puis appliquer le gain $\rho_xm_{30}R_{30}$.

Le résultat entre avec le signe **plus** au sommateur « Pert », entre $1/\rho_3$ et $1/J_3$.

**III.C – Synthèse**

### Q40
#### Solution

À accélération de translation et orientation données, le couple perturbateur a une amplitude proportionnelle à $R_{30}$. Il s'annule si $G_{30}$ est sur l'axe du pivot.

Dans le zoom de la figure 26, la réponse à **$R_{30}=20\ \mathrm{cm}$** dépasse la consigne finale d'environ $2{,}3^\circ$, au-dessus de la limite de $1^\circ$. À **$R_{30}=15\ \mathrm{cm}$**, la réponse est quasi confondue avec la consigne et le dépassement reste inférieur à $1^\circ$ sur cette simulation.

**Solution de conception : placer l'axe de rotation près du centre de masse de la tête chargée**, en répartissant symétriquement actionneurs et zone de stockage autour du pivot. Cela réduit le bras de levier de l'effort d'inertie sans exiger une hausse du gain de correction.

## Bilan

Le modèle de translation conduit à un besoin de $1{,}6\ \mathrm{N\,m}$ à l'accélération et à un freinage que la résistance proposée peut absorber sur le cycle étudié. La boucle de position réglée à environ $45^\circ$ de marge laisse une erreur de traînage de $35{,}7\ \mathrm{mm}$ à pleine vitesse, compatible avec l'exigence. Pour l'ordonnance considérée, EUCLID3D réduit le cycle complet de $6{,}4\ \mathrm s$ et l'énergie prélevée d'environ $710\ \mathrm J$. Le centrage de la tête chargée est le levier de conception mis en évidence pour limiter le couplage X–Thêta.
