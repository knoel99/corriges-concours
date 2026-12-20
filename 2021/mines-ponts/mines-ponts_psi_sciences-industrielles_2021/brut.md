# Mines-Ponts PSI — Sciences industrielles 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bfe9c1b2f635c9ee5fa366b052eba56134f04fa8#diff-f0ca706c29d111935da08ddaa8bd590ebc765e69209493d231261c6d3928ff15) |

## Présentation du sujet

Le bassin de traction du LHEEA permet de mesurer les efforts de l'eau sur une maquette remorquée. Il faut disposer à la fois d'une durée suffisante de traction à vitesse stabilisée, d'une balance dont les mesures soient interprétables et d'un asservissement assez précis. Les Q1 à Q10 portent sur l'entraînement du chariot, les Q11 à Q22 sur la balance et les Q23 à Q33 sur la commande en vitesse.

Les seuils chiffrés de l'exigence 1.2 (annexe 4) et les diagrammes de référence du cahier réponse ne sont pas reproduits ici : les conditions des Q26 à Q28, Q30 et Q32 sont établies en fonction de ces seuils, notés $E_{\max}$ (erreur de traînage admissible) et $\varphi_{\min}$ (marge de phase exigée).

## Partie 2 — Étude de l'exigence 1.1.1 : « Durée de l'essai »

**2.1 — Détermination de l'accélération minimale**

### Q1
#### Solution

Les deux rampes ont la même durée $T_1$. L'aire sous le profil de vitesse donne la course :

$$X_f-X_0=V_m t_{acq}+2\,\frac{V_mT_1}{2}.$$

Par conséquent,

$$\boxed{T_1=\frac{X_f-X_0}{V_m}-t_{acq}}$$

$$\boxed{\gamma=\frac{V_m^2}{X_f-X_0-V_m t_{acq}}}.$$

Sur les $120\ \mathrm m$ utilisables, le palier occupe $80\ \mathrm m$. On obtient **$T_1=5\ \mathrm s$ et $\gamma=1{,}6\ \mathrm{m\,s^{-2}}$**. C'est l'accélération minimale : une accélération plus faible allongerait les rampes au-delà de la course disponible.

**2.2 — Dimensionnement de la motorisation**

### Q2
#### Solution

On compte $\omega_R$ algébriquement suivant $\vec z_0$. Au contact inférieur $I_i$ de la roue $i$, la vitesse du point matériel de la roue est $(V_3+R\omega_R)\vec x_0$. Le roulement sans glissement impose donc

$$\boxed{V_3=-R\omega_R}.$$

Les deux centres de roue ont la vitesse de la plateforme. Dans le modèle à deux roues motrices,

$$E_C(\Sigma/0)=\frac12 m_3 V_3^2+2\left(\frac12m_R V_3^2+\frac12J_R\frac{V_3^2}{R^2}\right).$$

Ainsi $E_C(\Sigma/0)=M_{eq}V_3^2/2$, avec

$$\boxed{M_{eq}=m_3+2m_R+\frac{2J_R}{R^2}=7\,040\ \mathrm{kg}}.$$

### Q3
#### Solution

**Puissances mécaniques extérieures.** Chaque poids a une puissance nulle car son point d'application se déplace horizontalement. Chaque action du rail a une puissance nulle car la vitesse du point de contact de la roue est nulle. Les actions de l'air et de l'eau sont négligées. Ainsi $\mathcal P_{\rm ext}=0$.

**Puissances mécaniques intérieures.** Les liaisons parfaites et les transmissions sans pertes ont une puissance intérieure totale nulle. Chaque motorisation apporte la puissance du couple moteur dans le mouvement relatif rotor/stator, soit $C_m\omega_m=C_R\omega_R$. Il en résulte

$$\boxed{\mathcal P_{\rm int}=2C_m\omega_m=-\frac{2C_m}{kR}V_3}.$$

La puissance de sortie du réducteur ne s'ajoute pas à sa puissance d'entrée comme un second apport.

### Q4
#### Solution

Le théorème de l'énergie cinétique appliqué dans le référentiel du sol donne

$$M_{eq}V_3\gamma=-\frac{2C_m}{kR}V_3.$$

Le couple **par moteur** vaut donc, avec la convention de la Q2,

$$\boxed{C_m=-\frac{kR}{2}M_{eq}\gamma\simeq-56{,}3\ \mathrm{N\,m}}.$$

Le couple de dimensionnement est de **$56{,}3\ \mathrm{N\,m}$ en valeur absolue**. En accélération, le couple et la vitesse angulaire ont le même signe.

**2.3 — Détermination du facteur de frottement minimal**

### Q5
#### Solution

$O_1$ est le centre d'inertie de la roue. Son moment dynamique est

$$\boxed{\vec\delta_{O_1}(1/0)=J_R\dot\omega_R\,\vec z_0}.$$

Les torseurs extérieurs sur (1) sont donnés par leur résultante et leur moment au point indiqué :

| Action | Point | Résultante | Moment |
|---|---|---|---|
| Poids | $O_1$ | $-m_Rg\,\vec y_0$ | $\vec 0$ |
| Pivot de (3) sur (1), en problème plan | $O_1$ | $X_{31}\vec x_0+Y_{31}\vec y_0$ | $\vec 0$ |
| Sortie du réducteur | $O_1$ | $\vec 0$ | $C_R\vec z_0$ |
| Rail sur (1) | $I_1$ | $X_{01}\vec x_0+Y_{01}\vec y_0$ | $\vec 0$ |

### Q6
#### Solution

Comme $\overrightarrow{O_1I_1}=-R\vec y_0$, le théorème du moment dynamique en $O_1$, projeté sur $\vec z_0$, donne

$$C_R+R X_{01}=J_R\dot\omega_R.$$

Or $\dot\omega_R=-\gamma/R$ et $C_R=C_m/k=-RM_{eq}\gamma/2$. D'où

$$X_{01}=\left(\frac{M_{eq}}2-\frac{J_R}{R^2}\right)\gamma.$$

La roue arrière reçoit le même couple et a la même inertie. Finalement,

$$\boxed{X_{01}=X_{02}=\left(\frac{m_3}{2}+m_R\right)\gamma=5\,120\ \mathrm N}.$$

### Q7
#### Solution

On applique à $\Sigma$ le **théorème du moment dynamique en $I_2$ suivant $\vec z_0$**. La réaction arrière est éliminée ; l'effort tangentiel avant a également un moment nul car les deux contacts sont à la même hauteur.

Posons $M=m_3+2m_R$. La composante du moment dynamique est la somme des deux moments de rotation des roues et des moments des résultantes dynamiques :

$$\begin{aligned}
\delta_{I_2,z}(\Sigma/0)
 &=2J_R\dot\omega_R-m_3(H+R)\gamma-2m_R R\gamma\\
 &=-\bigl(m_3 H+R M_{eq}\bigr)\gamma .
\end{aligned}$$

Le bilan des moments extérieurs donne $2L Y_{01}-LMg=\delta_{I_2,z}$. Ainsi

$$\boxed{Y_{01}=\frac{Mg}{2}-\frac{(m_3H+R M_{eq})\gamma}{2L}}.$$

### Q8
#### Solution

**Conserver l'isolement de $\Sigma$.** Les actions extérieures sont les poids et les deux réactions du rail. Appliquer le théorème de la résultante dynamique suivant $\vec y_0$ : l'accélération verticale des centres d'inertie est nulle. L'équation $Y_{01}+Y_{02}-Mg=0$, avec $Y_{01}$ obtenu en Q7, détermine $Y_{02}$.

### Q9
#### Solution

Le contact $i$ reste adhérent si $Y_{0i}>0$ et $|X_{0i}|\leq fY_{0i}$. La valeur minimale est donc

$$\boxed{f_{i,\min}=\frac{|X_{0i}|}{Y_{0i}}}.$$

En phase d'accélération, $Y_{01}=28\,896\ \mathrm N$ et $Y_{02}=35\,104\ \mathrm N$. Pour un même effort tangentiel de $5\,120\ \mathrm N$, on retrouve **$f_1\simeq0{,}177$ et $f_2\simeq0{,}146$**. L'avant, délesté, est dimensionnant.

### Q10
#### Solution

Dans le bogie réel, la réaction normale de chaque roue motrice est approximativement divisée par deux sans diminution de l'effort tangentiel. Le rapport à garantir est donc doublé. Avec le coefficient de sécurité,

$$f_{\rm requis}=s\,2\max(f_1,f_2)\simeq0{,}708.$$

Il faut viser **au moins $0{,}71$**. Le **bandage en caoutchouc** convient : même la borne inférieure du tableau pour le contact acier/caoutchouc sec, égale à 1, est suffisante. Le PVC ne garantit que $0{,}5$.

## Partie 3 — Étude de l'exigence 3 : « Acquérir les données »

**3.1 — Principe de la mesure de l'action de l'eau sur la maquette.** La balance mesure des efforts de barres entre (3) et (4). On doit déterminer ce que le guidage entre (4) et (5) transmet à cette balance.

**3.2 — Étude de la liaison entre l'ensemble (5) et le solide (4)**

Dans la suite, $[\mathcal T]_P$ désigne un tableau à deux colonnes, résultante et moment en $P$, exprimées dans $b_0$.

### Q11
#### Solution

Chaque contact sphère/plan transmet un glisseur porté par la normale au contact. On réduit ces glisseurs en un même point, puis on les additionne.

**Étage de la figure 8b.** Les trois contacts sont à la distance $r_5$ de $L$.
Leurs normales sont portées par $(L,\vec x_0)$, $(L,\vec x_1)$ et $(L,\vec x_2)$ : les trois lignes d'action passent par $L$ et leurs moments en $L$ sont nuls.

Avec $\alpha=\pi/3$, on a $\vec x_1=\frac12\vec x_0-\frac{\sqrt3}2\vec z_0$ et $\vec x_2=-\frac12\vec x_0-\frac{\sqrt3}2\vec z_0$. Ces directions sont dans le plan $(\vec x_0,\vec z_0)$ et l'engendrent :

$$[\mathcal T^1_{4\to5}]_L=
\begin{pmatrix}X_1&0\\0&0\\Z_1&0\end{pmatrix}$$

avec

$$\begin{aligned}
X_1&=X_R+\frac{X_P-X_Q}2,\\
Z_1&=-\frac{\sqrt3}2\,(X_P+X_Q).
\end{aligned}$$

Il s'agit d'une **liaison linéaire annulaire (sphère-cylindre), de centre $L$ et d'axe $(L,\vec y_0)$**.

**Étage de la figure 8c.** Les trois contacts radiaux sont disposés comme ci-dessus : leur résultante est un vecteur du plan $(\vec x_0,\vec z_0)$, de moment nul en $L'$.

Le contact $S'$, tel que $\overrightarrow{S'L'}=d_5\vec x_0$, a pour normale $\vec z_0$.
Pour une action $Z_{S'}\vec z_0$, son moment en $L'$ vaut $\overrightarrow{L'S'}\times Z_{S'}\vec z_0=d_5Z_{S'}\vec y_0$ : il arrête la rotation autour de $\vec y_0$.
Avec $M_2=d_5Z_{S'}$,

$$[\mathcal T^2_{4\to5}]_{L'}=
\begin{pmatrix}X_2&0\\0&M_2\\Z_2&0\end{pmatrix}.$$

Seul le contact $S'$, décalé de $d_5$, fournit le moment $M_2$.

### Q12
#### Solution

Le transport de $L'$ à $L$ ajoute au moment $\overrightarrow{LL'}\times(X_2\vec x_0+Z_2\vec z_0)$, soit $-h_5 Z_2\vec x_0+h_5 X_2\vec z_0$. Après addition :

$$[\mathcal T_{4\to5}]_L=
\begin{pmatrix}X_1+X_2&-h_5 Z_2\\0&M_2\\Z_1+Z_2&h_5 X_2\end{pmatrix}
=\begin{pmatrix}X_{45}&L_{45}\\0&M_{45}\\Z_{45}&N_{45}\end{pmatrix}.$$

Les cinq composantes indiquées sont indépendantes. C'est une **glissière de direction $\vec y_0$**. À la différence d'un encastrement, elle laisse la maquette prendre son enfoncement d'équilibre et suivre verticalement la houle, sans réaction de guidage suivant la verticale.

**3.3 — Réglage de la ligne de flottaison**

### Q13
#### Solution

On isole la poulie et le contrepoids avec leur brin de liaison. On écrit l'équilibre des moments autour de l'axe de la poulie : la réaction du pivot ne contribue pas. Les deux lignes verticales de charge sont de part et d'autre de l'axe, à la distance $R_6$. Avec $F_{56}$ compté vers le haut, le théorème du moment statique en $O_6$, projeté sur $\vec z_0$, donne

$$R_6(F_{56}+m_7g)=0.$$

Ainsi **$F_{56}=-m_7g$** : le brin de la maquette tire la poulie vers le bas et tire la maquette vers le haut avec une tension de norme $m_7g$.

### Q14
#### Solution

Notons $\mathcal V_{L_5,e_5}(h)$ le volume immergé à l'enfoncement $h$ pour la coque de 9c. Par hypothèse, la poussée est un glisseur passant par $G_5$ :

$$[\mathcal T_{\mathrm{eau}\to5}]_{G_5}=
\begin{pmatrix}0&0\\ \rho g\,\mathcal V_{L_5,e_5}(h_i)&0\\0&0\end{pmatrix}.$$

L'équilibre vertical de (5) donne $\rho g\,\mathcal V_{L_5,e_5}(h_i)+m_7g-m_5g=0$, sans terme de liaison. D'où

$$\mathcal V_{L_5,e_5}(h_i)=\frac{m_5-m_7}{\rho}.$$

La coque est un prisme à parois verticales (figures 9a et 9c) : $\mathcal V_{L_5,e_5}(h)=S\,h$, où $S$ est l'aire de la section horizontale, fonction de $L_5$ et $e_5$ d'après les cotes de la figure 9c. Finalement

$$\boxed{h_i=\frac{m_5-m_7}{\rho S}}.$$

### Q15
#### Solution

Pour viser $h^\star$, il suffit de choisir

$$\boxed{m_7=m_5-\rho\,\mathcal V_{L_5,e_5}(h^\star)}$$

dans la plage de réglage réalisable. Si $m_5=m_{\rm maquette}+m_{\rm mât}$, une part $m_{\rm mât}$ du contrepoids compense exactement le poids du mât ; le complément règle la ligne de flottaison. Sans autre correction, $m_7=m_{\rm mât}$ restitue le déplacement d'eau dû à la seule maquette. **Les deux fonctions sont assurées par la tension du même câble.**

L'emplacement de $A_5$ ne change pas l'équilibre vertical tant que le brin reste vertical et le guidage idéal. Un déport change les moments repris par la glissière, **pas la hauteur immergée**.

**3.4 — Détermination du torseur des actions mécaniques de l'eau sur la maquette**

### Q16
#### Solution

Chaque barre birotulée impose une contrainte de distance. Les six contraintes immobilisent (4) relativement à (3), comme l'indique l'énoncé : elles sont donc de rang six dans ce modèle. Avec les barres explicites, il y a sept solides mobiles, douze rotules à trois inconnues et six mobilités internes de rotation des barres sur elles-mêmes, sans mobilité utile. Ainsi

$$\boxed{h=12\times3-6\times7+6=0}.$$

La balance est **isostatique** : pour un chargement donné de (4), les six efforts axiaux sont déterminés par les équations d'équilibre, sans loi de déformation.

### Q17
#### Solution

(5) est en translation verticale. Le poids et la tension approchée passent par $G_5$ ; le moment dynamique en ce point est nul. Le bilan des forces horizontales impose $X_{45}=-X_e$ et $Z_{45}=-Z_e$. Le moment de (4) sur (5) en $G_5$ est l'opposé du moment de l'eau. En le transportant en $L$, avec $\overrightarrow{LG_5}=-\lambda\vec y_0$, il vient

$$[\mathcal T_{4\to5}]_L=
\begin{pmatrix}
-X_e&-L_e+\lambda Z_e\\
0&-M_e\\
-Z_e&-N_e-\lambda X_e
\end{pmatrix}.$$

### Q18
#### Solution

**Non, $Y_e$ n'est pas mesuré par la balance.** Il n'apparaît dans aucune composante du torseur de Q17. Le bilan vertical fournit en revanche

$$Y_e+m_7(g-\gamma_5)-m_5g=m_5\gamma_5,$$

soit

$$\boxed{Y_e=(m_5-m_7)g+(m_5+m_7)\gamma_5}.$$

Ce serait une détermination **indirecte** nécessitant la connaissance de l'accélération verticale, et non la seule lecture des six dynamomètres.

### Q19
#### Solution

La barre B1, de masse négligeable et articulée par rotules, est soumise à deux forces sans couples aux centres des rotules. L'équilibre de sa résultante et de son moment impose deux forces opposées portées par la droite de ces centres. **L'action sur (4) est un glisseur d'axe $(A,H)$**, droite joignant les centres des rotules de B1 ($A$ sur (4), $H$ sur (3)). D'après la figure 7, cet axe est parallèle à $\vec z_0$.

### Q20
#### Solution

Chaque barre exerce sur (4) un glisseur d'axe la droite joignant ses deux rotules (Q19) : son moment est nul au point $M_i$ de son attache sur (4). On note $\vec u_i=(u_{ix},u_{iy},u_{iz})$ le vecteur unitaire choisi sur la barre ; le signe de $F_i$ en dépend.

Sur la figure 7, chaque barre est parallèle à un axe de $b_0$ :

- B4, B5 et B6, en $D$, $A$ et $C$, sont verticales ;
- B1 et B2, en $A$ et $C$, sont parallèles à $\vec z_0$ ;
- B3, en $B$, est parallèle à $\vec x_0$.

On oriente $\vec u_i$ suivant cet axe : $F_i>0$ lorsque la barre pousse (4) dans le sens de l'axe. On obtient, en base $b_0$ :

| Action | Point de réduction | Résultante | Moment |
|---|---|---|---|
| $\mathcal T_{B1\to4}$ | $A$ | $F_1\vec z_0$ | nul |
| $\mathcal T_{B2\to4}$ | $C$ | $F_2\vec z_0$ | nul |
| $\mathcal T_{B3\to4}$ | $B$ | $F_3\vec x_0$ | nul |
| $\mathcal T_{B4\to4}$ | $D$ | $F_4\vec y_0$ | nul |
| $\mathcal T_{B5\to4}$ | $A$ | $F_5\vec y_0$ | nul |
| $\mathcal T_{B6\to4}$ | $C$ | $F_6\vec y_0$ | nul |

Orienter une barre en sens inverse change à la fois $\vec u_i$ et le signe de $F_i$ : son torseur ne change pas.

### Q21
#### Solution

Soient $\vec S=\sum_i F_i\vec u_i$ et $\vec J=\sum_i\overrightarrow{OM_i}\times F_i\vec u_i$ la résultante et le moment en $O$ des six barres. (4) est immobile et son poids passe par $O$. Son équilibre, avec le torseur de (5) sur (4) fourni, donne

$$\begin{aligned}
X_e&=-S_x,\\
Z_e&=-S_z,\\
L_e&=-J_x-\lambda S_z,\\
M_e&=-J_y+eS_z+fS_x,\\
N_e&=-J_z+\lambda S_x .
\end{aligned}$$

Explicitement, en notant $(x_i,y_i,z_i)$ les coordonnées de $M_i$ depuis $O$, les trois dernières formules sont

$$\begin{aligned}
L_e&=\sum_{i=1}^6 F_i\big[z_i u_{iy}-(y_i+\lambda)u_{iz}\big],\\
M_e&=\sum_{i=1}^6 F_i\big[(f-z_i)u_{ix}+(x_i+e)u_{iz}\big],\\
N_e&=\sum_{i=1}^6 F_i\big[(y_i+\lambda)u_{ix}-x_i u_{iy}\big].
\end{aligned}$$

**Ces relations sont linéaires en $F_1,\ldots,F_6$.** La sixième équation, $S_y=m_4g$, ne donne pas $Y_e$.

Sur la figure 7, $\overrightarrow{OA}=-a\vec x_0$, $\overrightarrow{OC}=a\vec x_0$, $\overrightarrow{OD}=-a\vec z_0$ et $\overrightarrow{OB}=d\vec z_0$. Avec les directions choisies en Q20,

$$\begin{aligned}
X_e&=-F_3,\\
Z_e&=-(F_1+F_2),\\
L_e&=-\lambda(F_1+F_2)-aF_4,\\
M_e&=(e-a)F_1+(e+a)F_2+(f-d)F_3,\\
N_e&=\lambda F_3+a(F_5-F_6).
\end{aligned}$$

Le contrôle $S_y=m_4g$ devient $F_4+F_5+F_6=m_4g$.

### Q22
#### Solution

Outre les six efforts mesurés et la géométrie fixe étalonnée, il faut connaître **$\lambda(t)$**, qui intervient dans le transport des moments. Un **capteur linéaire de déplacement** entre le mât (5) et (4), avec origine étalonnée et lecture synchronisée avec les dynamomètres, fournit cette grandeur.

## Partie 4 — Étude de l'exigence 1.2 : « Garantir un déplacement du chariot à vitesse constante »

**4.1 — Modélisation de l'asservissement en vitesse**

### Q23
#### Solution

Avec les rotations orientées dans le sens du roulement pour les gains du schéma-blocs, la roue motrice convertit une vitesse angulaire en vitesse linéaire et la roue libre fait la conversion inverse :

$$\boxed{K_8=R=0{,}25\ \mathrm{m\,rad^{-1}}}$$

$$\boxed{K_9=\frac1r\simeq6{,}67\ \mathrm{rad\,m^{-1}}}.$$

L'écart vaut $K_1V_c-K_9K_{10}K_{11}V$. Pour qu'il soit nul lorsque $V=V_c$, à toute vitesse, il faut

$$\boxed{K_1=K_9K_{10}K_{11}\quad [\mathrm{V\,s\,m^{-1}}]}.$$

**4.2 — Influence de la perturbation sur la réponse**

### Q24
#### Solution

Posons $D(p)=(1+T_e p)(1+T_m p)$. Sur la figure 11, la perturbation traverse le bloc $K_c(1+T_ep)$ puis se soustrait à la commande à l'entrée du moteur :

$$V=K_bH_m\big[C K_a(V_c-V)-K_c(1+T_ep)F_{res}\big].$$

Avec $K_{BO}=CK_aK_bK_m$ et la convention $V=H_1V_c-H_2F_{res}$, on obtient

$$\boxed{H_1(p)=\frac{K_{BO}}{D(p)+K_{BO}}}$$

$$\boxed{H_2(p)=\frac{K_cK_bK_m(1+T_ep)}{D(p)+K_{BO}}}.$$

Pour $C>0$, le dénominateur du second ordre est stable. Par le théorème de la valeur finale (le facteur $1+T_ep$ vaut $1$ en $p=0$),

$$\begin{aligned}
v_1&=\frac{K_{BO}}{1+K_{BO}}V_0,\\
v_2&=\frac{K_cK_bK_m}{1+K_{BO}}F_0 .
\end{aligned}$$

### Q25
#### Solution

Dans le rapport $|v_2/v_1|$, le dénominateur de boucle fermée et le produit $K_bK_m$ se simplifient. La condition est

$$\boxed{C\ge C_{\rm pert}=\frac{10K_c|F_0|}{K_a|V_0|}}.$$

Avec les données de la partie 4.2, **$C_{\rm pert}=0{,}05$** (gain tension/tension).

**4.3 — Étude d'un premier correcteur**

On note $E_{\max}$ l'erreur de traînage maximale admissible à la pente prescrite (exigence 1.2.3) et $\varphi_{\min}$ la marge de phase minimale (exigence 1.2.2). Les valeurs de ces seuils sont celles de l'annexe 4.

### Q26
#### Solution

Avec $T_i=T_m$, la boucle ouverte corrigée est

$$B_1(p)=\frac{C K_N}{T_m p(1+T_e p)}.$$

Pour $C>0$, la boucle fermée est stable. L'erreur a pour transformée $V_c/(1+B_1)$. Sa valeur finale pour un échelon $V_0/p$ puis une rampe $\gamma_0/p^2$ donne

$$\boxed{E_S=0}$$

$$\boxed{E_T=\frac{T_m\gamma_0}{C K_N}}.$$

Le critère d'erreur statique nulle est satisfait. Pour $|E_T|\le E_{\max}$, il faut

$$\boxed{C\ge C_\varepsilon=\frac{T_m|\gamma_0|}{K_N E_{\max}}}.$$

### Q27
#### Solution

À la pulsation de coupure en gain $\omega_c$, la marge de phase vaut $90^\circ-\arctan(T_e\omega_c)$. Le module décroît avec $\omega$ ; augmenter $C$ augmente $\omega_c$. La pulsation maximale admissible est $\omega_\varphi=\cot(\varphi_{\min})/T_e$. En imposant le module unité à cette pulsation pour le réglage limite, on obtient

$$\begin{aligned}
C_\varphi
 &=\frac{T_m\omega_\varphi}{K_N}\sqrt{1+(T_e\omega_\varphi)^2}\\
 &=\frac{T_m}{K_N T_e}\frac{\cos\varphi_{\min}}{\sin^2\varphi_{\min}} .
\end{aligned}$$

Avec les constantes fournies, la condition est donc

$$\boxed{0<C\le C_\varphi\simeq0{,}50\,\frac{\cos\varphi_{\min}}{\sin^2\varphi_{\min}}\ \mathrm{V\,s\,m^{-1}}}.$$

L'application numérique s'achève avec la valeur de $\varphi_{\min}$ de l'annexe 4.

### Q28
#### Solution

**Le PI satisfait simultanément les deux critères étudiés si et seulement si $C_\varepsilon\le C_\varphi$**, avec un choix de $C$ dans l'intervalle fermé ainsi défini. Si $C_\varepsilon>C_\varphi$, aucun gain ne convient : gagner en précision fait perdre trop de marge de phase. La conclusion chiffrée s'obtient en reportant les seuils de l'annexe 4 dans $C_\varepsilon$ et $C_\varphi$ ; ces deux tests ne suffisent d'ailleurs pas à valider tout le cahier des charges.

**4.4 — Réglage du correcteur PID**

### Q29
#### Solution

Avec $T_i=2T_e$ et $T_d=T_e/2$,

$$C_2(p)=\frac{C}{2T_e p}\big(1+2T_e p+T_e^2p^2\big).$$

C'est bien $K(1+Tp)^2/p$, avec

$$\boxed{K=\frac{C}{2T_e},\qquad T=T_e}.$$

### Q30
#### Solution

Un seul facteur $1+T_e p$ se simplifie dans la boucle ouverte :

$$\boxed{B_2(p)=\frac{K K_N(1+T_e p)}{p(1+T_m p)}}.$$

La boucle fermée est stable pour $K>0$ : son polynôme caractéristique est $T_m p^2+(1+K K_N T_e)p+K K_N$. Comme $\lim_{p\to0}p B_2(p)=K K_N$, la valeur finale de l'erreur donne

$$\boxed{E_S=0,\qquad E_T=\frac{\gamma_0}{K K_N}}.$$

La condition de précision est

$$\boxed{K\ge\frac{|\gamma_0|}{K_N E_{\max}}}.$$

### Q31
#### Solution

Pour $K=0{,}05\ \mathrm{V\,m^{-1}}$, on a $K K_N=1\ \mathrm{s^{-1}}$. Les ruptures sont le pôle à $0{,}2\ \mathrm{rad\,s^{-1}}$ et le zéro à $2\ \mathrm{rad\,s^{-1}}$. Voici le tracé demandé sous forme de segments, avec $\omega$ en $\mathrm{rad\,s^{-1}}$ :

| Intervalle | Module asymptotique | Pente du gain | Phase asymptotique par paliers |
|---|---:|---:|---:|
| $\omega<0{,}2$ | $1/\omega$ | $-20\ \mathrm{dB/décade}$ | $-90^\circ$ |
| $0{,}2<\omega<2$ | $0{,}2/\omega^2$ | $-40\ \mathrm{dB/décade}$ | $-180^\circ$ |
| $\omega>2$ | $0{,}1/\omega$ | $-20\ \mathrm{dB/décade}$ | $-90^\circ$ |

Les gains aux ruptures sont d'environ $+14$ et $-26\ \mathrm{dB}$. La coupure asymptotique se trouve à $\omega_c=\sqrt{0{,}2}\simeq0{,}45\ \mathrm{rad\,s^{-1}}$. À cette abscisse, on trace l'écart vertical de $-180^\circ$ à la **phase réelle** :

$$\varphi(\omega_c)=-90^\circ+\arctan(T_e\omega_c)-\arctan(T_m\omega_c)\simeq-143^\circ.$$

D'où **une marge de phase d'environ $37^\circ$**. Ce réglage ne satisfait le critère de phase de l'exigence 1.2.2 que si $\varphi_{\min}\le37^\circ$. L'énoncé retient ensuite $K=7{,}5$ comme réglage qui permet de satisfaire 1.2.2, ce qui laisse entendre que $37^\circ$ est insuffisant.

### Q32
#### Solution

**Lectures.** Figure 13 : le premier maximum est d'environ $8{,}6\ \mathrm{m\,s^{-1}}$, vers $t\simeq0{,}3\ \mathrm s$.
Le premier dépassement vaut donc environ $0{,}6\ \mathrm{m\,s^{-1}}$, soit **$\simeq7{,}5\,\%$**.
La courbe reste dans la bande à $5\,\%$, $[7{,}6\,;\,8{,}4]\ \mathrm{m\,s^{-1}}$, à partir de $t\simeq0{,}6\ \mathrm s$ : **$t_{r,5\,\%}\simeq0{,}6\ \mathrm s$**.

Figure 14 : la consigne atteint $8\ \mathrm{m\,s^{-1}}$ à $t=5\ \mathrm s$ (trapèze de Q1, $\gamma_0=1{,}6\ \mathrm{m\,s^{-2}}$). La réponse dépasse le palier d'environ $0{,}08\ \mathrm{m\,s^{-1}}$ vers $t\simeq5{,}2\ \mathrm s$ : dépassement **$\simeq1\,\%$**.

**Contrôle par le modèle linéaire.** Pour $K=7{,}5\ \mathrm{V\,m^{-1}}$ et les constantes de temps nominales, la fonction en boucle fermée est

$$H_{\rm BF}(p)=\frac{150(1+0{,}5p)}{5p^2+76p+150}.$$

Sa réponse indicielle normalisée est approximativement

$$s(t)=1+0{,}2023\,e^{-2{,}331t}-1{,}2023\,e^{-12{,}869t}\qquad(t\ge0).$$

Le premier maximum, obtenu par $s'(t)=0$, est à $t\simeq0{,}33\ \mathrm s$.
Pour l'échelon de $8\ \mathrm{m\,s^{-1}}$, cela donne $v_{\rm pic}\simeq8{,}61\ \mathrm{m\,s^{-1}}$, soit $7{,}6\,\%$ de dépassement, et $t_{r,5\,\%}\simeq0{,}59\ \mathrm s$ (dernière entrée dans la bande $[7{,}6\,;\,8{,}4]\ \mathrm{m\,s^{-1}}$), en accord avec la figure 13.

Pour le trapèze, si $G(t)=\int_0^t s(u)\,du$ pour $t\ge0$ et $G(t)=0$ sinon, la vitesse au palier est $\gamma_0[G(t)-G(t-V_0/\gamma_0)]$.
Avec la rampe de $5\ \mathrm s$ de la figure 14, le maximum nominal est d'environ $8{,}08\ \mathrm{m\,s^{-1}}$, soit $0{,}96\,\%$ : c'est la valeur lue.

L'énoncé donne l'exigence 1.2.2 satisfaite par ce dernier réglage : la coupure à $0\ \mathrm{dB}$ se fait vers $15\ \mathrm{rad\,s^{-1}}$ et la marge de phase vaut environ $83^\circ$.
On a aussi $E_S=0$ et $E_T=\gamma_0/(150\ \mathrm{s^{-1}})$.
**La validation globale de 1.2** requiert la comparaison de ces valeurs aux limites de l'annexe 4.

### Q33
#### Solution

**Lecture de la figure 15.** La tension présente une pointe d'environ $+3\,000\ \mathrm V$ à $t=0$, retombe vers $450\ \mathrm V$, puis croît presque linéairement jusqu'à environ $830\ \mathrm V$ à $t=5\ \mathrm s$.
À cet instant elle plonge vers $-2\,200\ \mathrm V$, puis se stabilise à $400\ \mathrm V$, valeur $V_0/(K_bK_m)$ du régime établi.

**Interprétation.** Les deux pointes viennent de la composante dérivée du correcteur aux cassures de pente du trapèze : la dérivée de l'écart saute de $\gamma_0=1{,}6\ \mathrm{m\,s^{-2}}$, d'où un saut de commande de

$$K_aKT^2\gamma_0=1000\times7{,}5\times0{,}5^2\times1{,}6=3\,000\ \mathrm V.$$

Au début du palier, ce terme vaut $-3\,000\ \mathrm V$ ; avec les $830\ \mathrm V$ restants, on retrouve environ $-2\,200\ \mathrm V$. Le variateur et le moteur ne peuvent pas fournir de telles tensions, alors que le modèle linéaire n'impose aucune borne : la simulation s'écarte du système réel.

**Ajouter une saturation de tension à la sortie du variateur, avant le moteur**, aux bornes réellement disponibles $U_{\min},U_{\max}$. Si nécessaire, compléter par une dérivée filtrée et un dispositif anti-emballement de l'intégrateur. Il faut alors simuler de nouveau le suivi du trapèze, la commande effectivement appliquée n'étant plus celle du modèle linéaire illimité.

## Bilan

La course disponible impose $1{,}6\ \mathrm{m\,s^{-2}}$ et conduit au choix d'un bandage caoutchouc sur rail d'acier sec. La glissière verticale rend possible le réglage de la flottaison, mais soustrait l'effort vertical de l'eau à la mesure directe. En commande, l'intégration annule l'erreur statique ; la précision en rampe, la marge de phase et la tension disponible imposent des vérifications distinctes.
