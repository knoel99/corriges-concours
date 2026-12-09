# Centrale-Supélec TSI — Sciences industrielles 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'épreuve, d'une durée de 4 h avec calculatrice autorisée, porte sur le robot de pharmacie SINTESI. La partie I établit le modèle du bras et de sa motorisation. La partie II vérifie le dimensionnement du freinage, règle l'asservissement de position et compare les têtes SLIM et EUCLID3D. La partie III étudie la perturbation de la rotation de la tête par la translation du chariot.

Le texte fourni conserve les tableaux, mais pas les figures A à F du document réponse ni plusieurs tracés de courbes. On distingue ci-dessous les valeurs calculées, les valeurs imposées pour la suite et les lectures graphiques qui restent impossibles.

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

Les raccordements à porter sur l'épure sont les suivants :

| Pièces à raccorder | Symbole et orientation | Implantation sur l'épure |
|---|---|---|
| 0 et 10 | Glissière de direction $\vec X$ | Guide horizontal fixé au bâti, coulisseau lié au chariot repéré par $A$ |
| 10 et 20 | Glissière de direction $\vec Z$ | Guide vertical porté par le chariot, coulisseau lié à l'ascenseur repéré par $D$ |
| 20 et 30 | Pivot d'axe $(F,\vec Z)$ | Une partie liée à l'ascenseur, l'autre à la tête, sur la verticale passant par $F$ |

Il n'y a **pas de liaison directe entre 30 et 0**.

### Q3
#### Solution

Notons $Z_m$ et $Z_r$ les nombres de dents des poulies motrice et réceptrice du réducteur, et $R_t$ le rayon primitif de la poulie de translation solidaire de 12. L'égalité des vitesses de courroie donne, pour une courroie non croisée et des axes orientés de même sens,

$$\boxed{\rho_1=\frac{Z_m}{Z_r}}$$

Au contact sans glissement avec le brin fixe, la vitesse du centre de la poulie compense sa vitesse périphérique. Ainsi,

$$\boxed{|\rho_x|=R_t\,|\rho_1|}$$

Le signe de $\rho_x$ dépend du brin en prise et des orientations de l'épure. $\rho_1$ est sans dimension ; $\rho_x$ s'exprime en **mètre par radian**. Les dentures et le rayon de la figure A manquent. La valeur **$\rho_x=0{,}01\ \mathrm{m\,rad^{-1}}$** est celle retenue ultérieurement par l'énoncé, non un calcul des cotes de A.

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

Les tracés ne subsistent pas dans l'extrait : **les maxima mesurés ne sont pas chiffrables**. Une vitesse de pointe inférieure à $2{,}5\ \mathrm{m\,s^{-1}}$ serait cohérente avec une course de $2{,}7\ \mathrm m$ : le modèle de Q9 prévoit $2{,}32\ \mathrm{m\,s^{-1}}$, sans palier à la vitesse limite. Cette prévision ne constitue pas une mesure.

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

Au démarrage, la f.é.m. $K\omega_m$ est nulle. L'échelon de $320\ \mathrm V$ donne l'échelle du courant d'appel **$U/r=40\ \mathrm A$**. C'est la valeur initiale du modèle sans inductance ni limitation. Avec une inductance non nulle et un courant initial nul, le courant part de zéro, et non instantanément de $40\ \mathrm A$.

### Q17
#### Solution

À vide, sans pertes mécaniques et à conditions initiales nulles, $Jp\Omega_m=KI$. Si la dynamique électrique est négligée, $U=rI+K\Omega_m$, d'où la forme canonique simplifiée :

$$\boxed{\left.\frac{\Omega_m(p)}{U(p)}\right|_{C_r=0}=\frac{1/K}{1+\tau_m p}},\qquad \tau_m=\frac{rJ}{K^2}.$$

Si la branche électrique conserve l'inductance $l$ de la figure 11, il faut utiliser $U=(r+lp)I+K\Omega_m$. La forme correspondante est

$$\boxed{\left.\frac{\Omega_m(p)}{U(p)}\right|_{C_r=0}=\frac{1/K}{1+\dfrac{rJ}{K^2}p+\dfrac{lJ}{K^2}p^2}}$$

Les inscriptions des blocs de la figure 12 ne sont pas lisibles dans l'extrait.

### Q18
#### Solution

Sur la réponse du premier ordre, on repère la date $t_0$ de l'échelon puis $t_{63}$ au passage à $63{,}2\,\%$ de $320/K$, soit environ $225\ \mathrm{rad\,s^{-1}}$. On en déduit

$$\boxed{J=\frac{K^2}{r}(t_{63}-t_0)}$$

Le constructeur indique $I_{11}=2{,}0\times10^{-4}\ \mathrm{kg\,m^2}$, ce qui correspondrait à **$\tau_m=1{,}98\ \mathrm{ms}$**. Les courbes de la figure 13 manquent : cet accord est un critère de comparaison, pas une identification effectuée. Même si $l$ est conservée, on peut identifier $J$ par $Ki/\dot\omega_m$ à un instant de la montée à vide.

### Q19
#### Solution

Tous les centres de masse sont entraînés en translation à $v_x$ ; seuls 11 et 12 ont en plus une vitesse de rotation non nulle. En notant $M=m_{10}+m_{11}+m_{12}+m_{13}+m_{20}+m_{30}$,

$$E_c(E/0)=\frac12 Mv_x^2+\frac12 I_{11}\omega_{11}^2+\frac12 I_{12}\omega_{12}^2.$$

Les rapports cinématiques donnent $E_c(E/0)=J_{1eq}\omega_{11}^2/2$, avec

$$\boxed{J_{1eq}=I_{11}+\rho_1^2 I_{12}+M\rho_x^2}$$

### Q20
#### Solution

Sans pertes ni effort résistant, la puissance du moteur est la dérivée de l'énergie cinétique. Ainsi $C_m=J_{1eq}\dot\omega_{11}$. Avec les valeurs imposées :

$$\boxed{|C_m|=J_{1eq}\frac{a_{\max}}{\rho_x}=1{,}6\ \mathrm{N\,m}}$$

Ce besoin est inférieur au couple rotor bloqué ($3{,}28\ \mathrm{N\,m}$), au couple nominal ($3{,}93\ \mathrm{N\,m}$) et au couple impulsionnel ($8{,}86\ \mathrm{N\,m}$). **La capacité en couple convient pour l'accélération étudiée.**

## Partie II — Validation des performances du robot

**II.A – Justification et dimensionnement des résistances de dissipation**

### Q21
#### Solution

La puissance mécanique est **$P_m=C_m\omega_m$**. Avec un couple approché constant sur chaque demi-trajet d'accélération ou de freinage, le tracé est le suivant :

| Phase | Signe de $\omega_m$ | Signe de $C_m$ | Évolution de $P_m$ |
|---|---:|---:|---|
| Accélération aller | $+$ | $+$ | Croît linéairement de 0 à $P_c$ |
| Freinage aller | $+$ | $-$ | Part de $-P_c$ et remonte à 0 |
| Accélération retour | $-$ | $-$ | Croît de 0 à $P_c$ |
| Freinage retour | $-$ | $+$ | Part de $-P_c$ et remonte à 0 |

Les arrêts intercalés sont à puissance mécanique nulle. Au freinage, l'énergie rendue par la machine peut charger le condensateur $C_f$. Le pont de diodes ne la renvoie pas au réseau : **$K_f$ et $R_f$ permettent de la dissiper pour éviter une surtension du bus continu**.

### Q22
#### Solution

On estime les ordres de grandeur avec le profil de $2{,}7\ \mathrm m$ et le couple de Q20, en attribuant à la résistance toute l'énergie mécanique de freinage. La vitesse moteur de pointe est $v_1/\rho_x\simeq232\ \mathrm{rad\,s^{-1}}$. D'où

$$\boxed{P_c\simeq |C_m|\,\frac{v_1}{\rho_x}\simeq 0{,}37\ \mathrm{kW}}$$

Les deux triangles de freinage de base $t_1$ donnent au total $E_f=2(P_ct_1/2)\simeq432\ \mathrm J$. Pour la répétition de l'aller-retour sur la fenêtre de $15\ \mathrm s$ de la figure 15 :

$$\boxed{\overline P_f=\frac{E_f}{T_{\rm cycle}}\simeq29\ \mathrm W}$$

**La référence de $39\ \Omega$ convient en puissance pour ce cycle** : $0{,}37<3$ en kW et $29<90$ en W. Ces valeurs sont reconstruites par le modèle, non lues sur B. Pour une autre cadence, la condition sur la moyenne est $T_{\rm cycle}\geq E_f/(90\ \mathrm W)\simeq4{,}8\ \mathrm s$.

**II.B – Réglage des asservissements de position**

### Q23
#### Solution

La commande est en cascade : **boucle de position** extérieure, **boucle de vitesse**, puis **régulation de courant** au plus près de l'actionneur. La limitation du courant borne le **couple électromagnétique**, donc l'accélération disponible à charge donnée.

### Q24
#### Solution

Pour le petit échelon, la boucle de vitesse peut répondre en régime linéaire. Le grand échelon sollicite le **bloc de limitation de courant** : pendant la saturation, le couple est plafonné et la vitesse varie à pente presque constante. Une fois la saturation quittée, on retrouve la fin de réponse du régime linéaire. Les deux réponses ne sont donc pas proportionnelles.

### Q25
#### Solution

Sur l'essai non saturé à $300\ \mathrm{tr\,min^{-1}}$, $K$ est le rapport de la variation finale de vitesse à celle de la consigne. $\tau$ est le temps écoulé depuis l'échelon pour atteindre $63{,}2\,\%$ de la variation finale, soit environ $190\ \mathrm{tr\,min^{-1}}$ pour un départ au repos et un gain unité. Le modèle retenu dans l'énoncé est

$$\boxed{H(p)=\frac{1}{1+0{,}020p}}$$

Soit **$K=1$ et $\tau=20\ \mathrm{ms}$** ; la lecture indépendante des courbes de la figure 17 n'est pas possible sur l'extrait.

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

La boucle fermée étant stable, le théorème de la valeur finale donne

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

La durée d'un état est la somme des durées des actions successives ; pour des branches simultanées avec synchronisation, on retient la durée de la branche la plus longue. Par exemple, la succession « sortir pince, rapprocher mors, rentrer pince » dure $1{,}5+0{,}5+1=3{,}0\ \mathrm s$.

**E3 est exécuté une seule fois**, pour la boîte 1, de rang 2. Le tableau 6 ne précise pas quelles actions constituent E2, E3 et E4 ni leurs simultanéités. **Leurs trois durées ne sont pas déterminables sans le graphe D.**

### Q33
#### Solution

Notons $h_i$ le temps passé sur le site $i$ entre l'arrivée et le départ suivant. Avec pour origine le départ vers la première boîte, le tableau de marche déductible est :

| Trajet EUCLID3D | $x$ à l'arrivée (m) | Durée du trajet (s) | Instant d'arrivée (s) | Garde de E3 sur le site |
|---|---:|---:|---|---|
| Délivrance → pos1 | $2$ | $2$ | $2$ | Vraie |
| pos1 → pos2 | $1$ | $1{,}4$ | $3{,}4+h_1$ | Fausse |
| pos2 → pos3 | $-2$ | $2{,}5$ | $5{,}9+h_1+h_2$ | Fausse |
| pos3 → délivrance | $0$ | $2$ | $7{,}9+h_1+h_2+h_3$ | Sans objet |

**Total en déplacement : $7{,}9\ \mathrm s$.** Les colonnes propres au document réponse et le détail chronométré des états ne sont pas restituables.

### Q34
#### Solution

Soit $H$ le temps total du cycle EUCLID3D hors trajets, déchargement compris. Le temps de délivrance et le gain sur SLIM valent

$$\boxed{T_E=7{,}9\ \mathrm s+H}$$

$$\boxed{\Delta T=34{,}8\ \mathrm s-T_E=26{,}9\ \mathrm s-H}$$

Le gain relatif est $100\,\Delta T/(34{,}8\ \mathrm s)$ en pourcentage. SLIM consacre $2(2+1{,}4+2)=10{,}8\ \mathrm s$ aux trajets, donc **le gain sur les déplacements seuls est de $2{,}9\ \mathrm s$**. Le gain global dépend de $H$, inconnu sans D.

**II.C.3) Validation du gain énergétique**

### Q35
#### Solution

L'énergie tracée est l'énergie **prélevée**, non l'énergie cinétique du bras :

$$E(t)=E(0)+\int_0^t P_{\rm prélevée}(u)\,\mathrm du.$$

Le pont de diodes ne permet pas de restitution au réseau. La puissance prélevée est positive ou nulle : l'énergie est **non décroissante**. Entre 1 et 14 s, il faut tracer des verticales à l'entrée et à la sortie de tout intervalle sans prélèvement, relier par un palier horizontal sur cet intervalle et reprendre la croissance dès qu'un entraînement consomme. Un freinage dissipatif peut appartenir à un palier, si aucun autre axe ne consomme. Les dates exactes nécessitent la figure E.

### Q36
#### Solution

Avec $W_S$ et $W_E$ les différences entre énergie finale et énergie initiale sur les deux cycles :

$$\boxed{\Delta W=W_S-W_E}$$

$$\boxed{g_W=100\left(1-\frac{W_E}{W_S}\right)\ \%}$$

Les ordonnées finales des courbes de la figure 24 et de la figure E manquent ; **aucun pourcentage énergétique ne peut être lu ni déduit des seuls temps de trajet**.

## Partie III — Validation de la structure de correction de l'axe Thêta

**III.A – Analyse du mouvement de l'axe Thêta**

### Q37
#### Solution

Le passage d'un magasin au magasin opposé demande un **demi-tour**, soit $|\Delta\theta|=\pi\ \mathrm{rad}=180^\circ$. Sur la courbe $\omega(t)$ de la figure 25, il faut vérifier :

$$\max|\omega|\leq100^\circ\,\mathrm{s^{-1}}\simeq1{,}745\ \mathrm{rad\,s^{-1}},$$

$$\max|\dot\omega|\leq400^\circ\,\mathrm{s^{-2}}\simeq6{,}98\ \mathrm{rad\,s^{-2}}.$$

Le second maximum est la pente extrême de $\omega(t)$, non l'ordonnée de $a_x(t)$. Les tracés manquent pour prononcer la conformité de l'essai.

**III.B – Modèle causal couplé des axes X et Thêta**

### Q38
#### Solution

On applique **le théorème du moment dynamique à la tête 30, au point $F$, dans le référentiel galiléen 0, en projection sur $\vec Z$**. Le pivot parfait et la pesanteur ont un moment nul sur cet axe. Le couple de sortie du réducteur idéal est $C_{m\theta}/\rho_3$. Le moment dynamique projeté comporte le terme de rotation autour de $F$ et le terme d'entraînement par l'accélération de $F$ :

$$\frac{C_{m\theta}}{\rho_3}
=(I_{30}+m_{30}R_{30}^2)\ddot\theta
+(\overrightarrow{FG_{30}}\mathbin{\times}m_{30}\vec a_F)\cdot\vec Z.$$

Avec $\vec a_F=\ddot x\,\vec X$ pour le déplacement étudié, le dernier terme vaut $-m_{30}R_{30}\ddot x\cos\theta$. On retrouve (III.1).

### Q39
#### Solution

L'équation (III.1) résolue en accélération donne

$$\boxed{\ddot\theta=\frac{1}{J_3}\left(\frac{C_{m\theta}}{\rho_3}+m_{30}R_{30}\ddot x\cos\theta\right)}$$

La branche à compléter **multiplie $\ddot x=\rho_x\dot\omega_{11}$ par $\cos\theta$ et par $m_{30}R_{30}$**. Elle entre avec le signe **plus** au sommateur des couples côté tête, en amont de $1/J_3$. À un sommateur côté moteur, le terme à ajouter est $\rho_3 m_{30}R_{30}\ddot x\cos\theta$.

**III.C – Synthèse**

### Q40
#### Solution

À accélération de translation et orientation données, le couple perturbateur a une amplitude proportionnelle à $R_{30}$ ; il s'annule si $G_{30}$ est sur l'axe du pivot. Pour **$R_{30}=15\ \mathrm{cm}$**, l'énoncé signale une réponse quasi confondue avec la consigne : le suivi est peu affecté dans cet essai. Pour statuer sur le dépassement, il faut comparer l'excursion au-delà de la cible à **$1^\circ\simeq0{,}01745\ \mathrm{rad}$**, sur chacune des réponses. Les extrêmes de la figure 26 ne sont pas lisibles.

**Solution de conception : placer l'axe de rotation près du centre de masse de la tête chargée**, en répartissant symétriquement actionneurs et zone de stockage autour du pivot. Cela réduit le bras de levier de l'effort d'inertie sans exiger une hausse du gain de correction.

## Bilan

Le modèle de translation conduit à un besoin de $1{,}6\ \mathrm{N\,m}$ à l'accélération et à un freinage que la résistance proposée peut absorber sur le cycle étudié. La boucle de position réglée à environ $45^\circ$ de marge laisse une erreur de traînage de $35{,}7\ \mathrm{mm}$ à pleine vitesse, compatible avec l'exigence. EUCLID3D réduit le temps de déplacement de $10{,}8$ à $7{,}9\ \mathrm s$ pour l'ordonnance considérée ; les gains sur le **cycle complet** en temps et en énergie exigent les documents réponse. Le centrage de la tête chargée est le levier de conception mis en évidence pour limiter le couplage X–Thêta.
