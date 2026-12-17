# Centrale-Supélec TSI — Sciences industrielles 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c2a1e4df6eb257c5d46023d01f463ffbb507ef23#diff-4865457d55ec6ca0f990d79543845f9f8b881fa07ac533b461196ec4bc482da0) |

## Présentation du sujet

L'épreuve (4 h, calculatrice autorisée) étudie la base mobile TC200 qui transporte un robot visseur dans une carlingue. Les 34 questions relient quatre études : structure à roues mecanum, motorisation brushless et commande en courant, dynamique de translation, puis asservissement de vitesse et précision de positionnement. Il faut distinguer la précision demandée **à un poste de vissage** de l'écart de trajectoire **pendant le déplacement**.

## Partie I — Structure de la base TC200

### I.A — Présentation de la base TC200

La base doit amener le bras à chacun des postes sans que le bras ait à assurer lui-même les grands déplacements dans la carlingue.

### I.B — Analyse de la solution de déplacement de la base TC200

### Q1
#### Solution

Compléments de la figure A :

| Chaîne | Fonction | Constituant |
|---|---|---|
| Information | Acquérir la position angulaire | Codeur incrémental |
| Information | Acquérir le courant | Capteur de courant |
| Information | Traiter | Carte de commande |
| Puissance | Alimenter | Batterie |
| Puissance | Distribuer, moduler la puissance électrique | Contrôleur moteur, avec onduleur |
| Puissance | Convertir l'énergie électrique en énergie mécanique de rotation | Moteur brushless |
| Puissance | Transmettre et adapter la rotation | Réducteur à couple conique |
| Puissance | Agir sur le déplacement de la base | Roue mecanum |

Les mesures reviennent à la commande ; l'ordre électrique pilote le contrôleur, placé **entre batterie et moteur**.

### Q2
#### Solution

**Modèle 1.** Le graphe comporte quatre branches en parallèle, chacune de la forme : châssis — pivot — roue $i0$ — pivot — rouleau $i1$ — contact ponctuel — sol.

**Modèle 2.** Les deux branches arrière sont inchangées. Les deux branches avant partent de l'essieu, lui-même relié au châssis par **un seul pivot commun**.

Un pivot fournit cinq inconnues statiques et un contact ponctuel sans adhérence une seule. Sur sol plan, les mobilités sont les trois mouvements plans de la base et les huit rotations libres des roues et rouleaux : $m=11$. Dans le modèle 2, le débattement de l'essieu est déterminé par le maintien des appuis ; il ne s'ajoute pas à ces onze mobilités. Pour $n$ solides mobiles et $I_s$ inconnues statiques, $h=I_s-6n+m$.

| Modèle | $n$ | $I_s$ | $h$ |
|---|---:|---:|---:|
| 1 | 9 | $8\times5+4=44$ | $44-54+11=1$ |
| 2 | 10 | $9\times5+4=49$ | $49-60+11=0$ |

**Le modèle 2 est isostatique et satisfait l'exigence 3.** L'articulation permet à l'essieu avant de s'incliner sans imposer la coplanarité des quatre appuis d'un châssis rigide.

### Q3
#### Solution

Il faut supposer le **roulement sans glissement du rouleau 11 sur le sol en $I_1$** :

$$\boxed{\vec V_{11/0}(I_1)=\vec 0}$$

Les deux équations données sont les projections tangentielles de cette égalité. Le seul maintien du contact normal ne les impose pas.

### Q4
#### Solution

Posons $R_t=r+R$ et $\ell=a+b$. Pour la roue 10, l'équation suivant $\vec x_1$ donne $r\dot\beta_{11}/\sqrt 2=-V_x+b\omega$.

En reportant dans l'équation suivant $\vec y_1$, on obtient $R_t\omega_{10}=V_x-V_y-\ell\omega$. La même élimination dans chaque paire d'équations donne la matrice ci-dessous, **dans l'ordre de colonnes $(\omega,V_x,V_y)$**.

$$
M=\frac{1}{R_t}
\begin{pmatrix}
-\ell&1&-1\\
\ell&-1&-1\\
\ell&1&-1\\
-\ell&-1&-1
\end{pmatrix}.
$$

### Q5
#### Solution

Pour $u=1\ \mathrm{m\,s^{-1}}$, posons $q=u/R_t\simeq6{,}845\ \mathrm{rad\,s^{-1}}$. Par produit matriciel :

$$
\begin{aligned}
W_1&=q\begin{pmatrix}-1\\-1\\-1\\-1\end{pmatrix},\\
W_2&=q\begin{pmatrix}1\\-1\\1\\-1\end{pmatrix},\\
W_3&=q\begin{pmatrix}0\\-2\\0\\-2\end{pmatrix}.
\end{aligned}
$$

Les trois colonnes de $M$ sont non nulles et mutuellement orthogonales, donc son rang est 3. Ses lignes vérifient une relation qui impose :

$$\boxed{\omega_{10}+\omega_{20}=\omega_{30}+\omega_{40}}$$

**Pour un $W$ compatible, $V$ existe et est unique.** Pour un $W$ arbitraire ne vérifiant pas cette égalité, aucun $V$ ne réalise les quatre vitesses sans glissement. La redondance porte sur les **commandes de roue** ; elle ne remet pas en cause l'isostatisme des **appuis** établi en Q2.

### Q6
#### Solution

Avec $u_1=\omega_{10}=\omega_{30}$ et $u_2=\omega_{20}=\omega_{40}$, l'inversion de (I.1) donne :

$$
\begin{aligned}
V_x&=\tfrac{R_t}{2}(u_1-u_2),\\
V_y&=-\tfrac{R_t}{2}(u_1+u_2).
\end{aligned}
$$

Après « marche », les passages par l'état 1 utilisent successivement les gardes $e=0,1,2,3$. On obtient le tracé suivant, en coordonnées relatives au départ, dans les directions $(\vec x_1,\vec y_1)$ qui restent fixes. Les coordonnées sont arrondies au mètre : $2\times 6{,}85R_t\simeq2{,}00\ \mathrm m$.

| Intervalle (s) | État actif | $(V_x,V_y)$ approximatif en $\mathrm{m\,s^{-1}}$ | Sommet atteint (m) |
|---|---:|---|---|
| 0–2 | 1 | $(0,1)$ | $(0,2)$ |
| 2–4 | 2 | $(1,0)$ | $(2,2)$ |
| 4–6 | 1 | $(0,1)$ | $(2,4)$ |
| 6–8 | 3 | $(-1,0)$ | $(0,4)$ |
| 8–10 | 1 | $(0,1)$ | $(0,6)$ |
| 10–12 | 4 | $(1,1)$ | $(2,8)$ |
| 12–14 | 5 | $(-1,1)$ | $(0,10)$ |
| 14–16 | 1 | $(0,1)$ | $(0,12)$ |

**Relier $O$ puis ces sommets par des segments orientés**, jusqu'au retour à l'état 0. À l'échelle $1/50$, un déplacement de $2\ \mathrm m$ sur un axe se reporte par $4\ \mathrm{cm}$ sur la feuille.

### I.C — Validation du dimensionnement de l'articulation de l'essieu avant

### Q7
#### Solution

Prenons $x$ depuis $A$ vers $D$. L'appui articulé en $A$ peut transmettre deux composantes de force. L'appui à rouleaux en $D$ n'exerce qu'une réaction verticale. L'équilibre horizontal impose donc $X_A=0$.

Pour $L=2L_1+L_2$, l'équilibre en moment en $A$ donne $L Y_D+F L_1+F(L_1+L_2)=0$. L'équilibre vertical donne alors $Y_A=Y_D=-F$. **Chaque appui exerce $-500\,\vec y\ \mathrm N$, sans couple.**

Le torseur de cohésion est celui de la partie droite sur la partie gauche. Réduit en $G(x)$, il a pour résultante $T_y\vec y$ et pour moment $M_{fz}\vec z$ ; toutes les autres composantes sont nulles. L'équilibre de la partie gauche donne :

| Tronçon | $T_y$ | $M_{fz}(x)$ | Sollicitation |
|---|---:|---:|---|
| $0<x<L_1$ | $F$ | $-Fx$ | Flexion simple avec effort tranchant |
| $L_1<x<L_1+L_2$ | $0$ | $-FL_1$ | Flexion pure |
| $L_1+L_2<x<L$ | $-F$ | $-F(L-x)$ | Flexion simple avec effort tranchant |

### Q8
#### Solution

Le diagramme est la **ligne brisée continue** reliant dans l'ordre :

| Section | $A$ | $B$ | $C$ | $D$ |
|---|---:|---:|---:|---:|
| $x$ (mm) | 0 | 50 | 200 | 250 |
| $M_{fz}$ ($\mathrm{N\,m}$) | 0 | $-25$ | $-25$ | 0 |

Il comporte une descente linéaire, un plateau à $-FL_1$, puis une remontée linéaire.

### Q9
#### Solution

Toute section de $BC$ est la plus sollicitée en flexion. La valeur absolue maximale est atteinte aux fibres $y=\pm d/2$ :

$$
\begin{aligned}
|\sigma|_{\max}&=\frac{FL_1}{I_{G,z}}\,\frac d2\\
&=\frac{32FL_1}{\pi d^3}.
\end{aligned}
$$

Avec $FL_1=25\,000\ \mathrm{N\,mm}$ et $d=15\ \mathrm{mm}$ :

$$\boxed{|\sigma|_{\max}\simeq75{,}5\ \mathrm{MPa}}$$

### Q10
#### Solution

La contrainte admissible pour un coefficient de sécurité de 5 est $450/5=90\ \mathrm{MPa}$. Le coefficient effectif vaut :

$$\boxed{s=\frac{R_e}{|\sigma|_{\max}}\simeq5{,}96>5}$$

**L'axe reste dans le domaine élastique avec la sécurité requise**, sous le chargement étudié.

## Partie II — Motorisation de la base TC200

### II.A — Validation des machines et des contrôleurs

### Q11
#### Solution

La relation $N_m=60f/p$, avec $\omega_m=2\pi N_m/60$, donne **$\omega=p\omega_m$**, où $\omega$ est ici la pulsation électrique. Huit pôles correspondent à quatre paires de pôles :

$$\boxed{f_{\max}=p\,\frac{N_{\max}}{60}=200\ \mathrm{Hz}}$$

### Q12
#### Solution

Pour $\Psi=0$, on prend $\underline I$ pour référence horizontale. Le diagramme de Fresnel se construit ainsi :

```text
                              C
                          ↗   ↑
                     ↗        │ j X I
                ↗  V          │
           ↗                  │
      ↗                       │
O ─────────────→ A ─────────→ B
        E              R I
```

Le vecteur tension est $\overrightarrow{OC}$, faisant l'angle $\varphi$ avec le courant. Ses composantes sont $E+RI$ et $XI$, d'où :

$$\boxed{V=\sqrt{(E+RI)^2+(XI)^2}}$$

**Ce réglage maximise le couple pour un courant donné** puisque $\cos\Psi=1$. À couple fixé, le courant et les pertes Joule sont minimaux.

### Q13
#### Solution

Pour le déplacement type suivant un axe à $v=3{,}6\ \mathrm{km\,h^{-1}}=1\ \mathrm{m\,s^{-1}}$, la valeur absolue de la vitesse de roue est $v/R_t$. On obtient :

$$
\begin{aligned}
|\omega_m|&=kv/R_t\simeq219\ \mathrm{rad\,s^{-1}},\\
E&=K_E|\omega_m|\simeq10{,}95\ \mathrm V,\\
X&=L\,p|\omega_m|\simeq0{,}0876\ \Omega.
\end{aligned}
$$

En régime établi sans couple de pertes, $C_{\rm em}=C_r=1\ \mathrm{N\,m}$. Pour $\Psi=0$, $3K_E=K_T$, d'où les **valeurs efficaces par enroulement** :

$$\boxed{I=C_r/K_T\simeq6{,}67\ \mathrm A}$$

$$\boxed{V=\sqrt{(E+RI)^2+(XI)^2}\simeq12{,}6\ \mathrm V}$$

### Q14
#### Solution

Sur le palier qui suit l'accélération, avant $t=1\ \mathrm s$, la figure 25 donne une crête du courant sinusoïdal d'environ $9{,}5\ \mathrm A$. On en déduit **$I\simeq 9{,}5/\sqrt 2\simeq6{,}7\ \mathrm A$ efficaces**, en accord avec les $6{,}67\ \mathrm A$ de Q13.

À $1\ \mathrm s$, le couple résistant augmente brusquement. La vitesse chute vers $2030\ \mathrm{tr\,min^{-1}}$ avant de revenir au palier d'environ $2095\ \mathrm{tr\,min^{-1}}$, tandis que l'asservissement augmente la crête du courant vers $14\ \mathrm A$ pour compenser la surcharge. À $1{,}2\ \mathrm s$, le retrait de la surcharge provoque une pointe de vitesse vers $2155\ \mathrm{tr\,min^{-1}}$, puis la vitesse et le courant retrouvent leur palier initial.

Le bloc **« couple résistant »** de la figure 11 impose cette perturbation à l'entrée mécanique Tm du moteur.

### Q15
#### Solution

À $3000\ \mathrm{tr\,min^{-1}}$, l'arbre effectue $50$ tours par seconde. La fréquence sur une voie vaut $512\times50=25{,}6\ \mathrm{kHz}$. Même en comptant les quatre fronts par période :

$$\boxed{f_{\text{événements}}=2048\,\frac{N_{\max}}{60}=102{,}4\ \mathrm{kHz}<500\ \mathrm{kHz}}$$

**Le contrôleur est suffisamment rapide** pour le codeur. Deux contrôleurs à deux voies moteur suffisent pour quatre moteurs ; le courant du point de fonctionnement de Q13 reste également en deçà de la limite indiquée.

### II.B — Étude de la boucle de courant

### Q16
#### Solution

Sous conditions initiales nulles, les entrées des blocs sont respectivement $V_q-K_e\Omega_m$ et $C_{\rm em}-C_f$. La transformation de Laplace de (II.1) et (II.2) donne :

$$\boxed{H_1(p)=\frac{1}{R_{\rm eq}+L_{\rm eq}p}}$$

$$\boxed{H_2(p)=\frac{1}{J_{\rm eq}p}}$$

### Q17
#### Solution

Pour $C_f=0$, on remplace $\Omega_m$ par $K_t I_q/(J_{\rm eq}p)$ dans l'équation électrique. Après division du dénominateur par $K_eK_t$, la forme canonique est :

$$\boxed{T(p)=\frac{\dfrac{J_{\rm eq}}{K_eK_t}\,p}{1+\dfrac{R_{\rm eq}J_{\rm eq}}{K_eK_t}\,p+\dfrac{L_{\rm eq}J_{\rm eq}}{K_eK_t}\,p^2}}$$

Le numérateur comporte **un zéro à l'origine**.

En écrivant le dénominateur sous la forme $1+2\xi(p/\omega_0)+(p/\omega_0)^2$, on identifie la pulsation propre et le coefficient d'amortissement.

$$
\begin{aligned}
\omega_0&=\sqrt{\frac{K_eK_t}{L_{\rm eq}J_{\rm eq}}},\\
\xi&=\frac{R_{\rm eq}}{2L_{\rm eq}\omega_0}.
\end{aligned}
$$

### Q18
#### Solution

Avec $\tau_i=\tau_m$, la fonction de transfert en boucle ouverte se réduit à $A/(1+\tau_ep)$, où $A=K_1K_0\tau_0/\tau_m$. Le rapport de l'erreur à la consigne est $1/(1+C_1T)$. Pour l'échelon de $1\ \mathrm A$ :

$$\boxed{\mu_{i\infty}=\frac{1}{1+K_1K_0\tau_0/\tau_m}}$$

L'erreur absolue est cette fraction de $1\ \mathrm A$. La condition $\mu_{i\infty}\le0{,}05$ impose $A\ge19$, soit :

$$\boxed{K_1\ge\frac{19\tau_m}{K_0\tau_0}=4{,}94\ \mathrm{V\,A^{-1}}}$$

Par exemple, **$K_1=5\ \Omega$ convient**.

## Partie III — Modélisation dynamique de la base TC200

### III.A — Commande particulière étudiée dans le cas de la translation

Les roues 10 et 30 reçoivent la même consigne ; il en est de même des roues 20 et 40. Les efforts tangentiels sont supposés égaux au sein de chaque paire diagonale.

### III.B — Élaboration du modèle dynamique

**III.B.1 — Modélisation des efforts exercés par le sol sur les rouleaux**

### Q19
#### Solution

Isolons le rouleau et appliquons le théorème du moment dynamique en $B_i$ sur l'axe $\vec x_{i1}$. Le pivot parfait ne transmet aucun moment sur cet axe ; le moment dynamique est nul pour le rouleau sans masse ni inertie. Avec $\overrightarrow{B_iI_i}=-r\vec z_1$, le moment du contact projeté sur l'axe vaut $rY_i$. Donc **$Y_i=0$**. Au contact $I_i$ :

$$
\begin{aligned}
\vec R_{\rm sol\to rouleau}&=T_i\vec x_{i1}+N_i\vec z_1,\\
\vec M_{I_i,\rm sol\to rouleau}&=\vec 0.
\end{aligned}
$$

### Q20
#### Solution

La translation se fait à orientation fixe. Dans le plan du sol, le poids et les réactions normales n'interviennent pas. Le théorème de la résultante dynamique appliqué à $S$ donne, avec deux efforts orientés à $-45^\circ$ et deux à $+45^\circ$ :

$$\boxed{M\dot V_x=\sqrt 2\,(T+T')}$$

$$\boxed{M\dot V_y=\sqrt 2\,(-T+T')}$$

Les moments de lacet en $O$ des deux efforts tangentiels d'une même diagonale se compensent.

### Q21
#### Solution

Par différence puis par somme des deux projections :

$$\boxed{T=\frac{M}{2\sqrt 2}(\dot V_x-\dot V_y)}$$

$$\boxed{T'=\frac{M}{2\sqrt 2}(\dot V_x+\dot V_y)}$$

### III.B.2 — Équation du mouvement pour chaque motorisation

### Q22
#### Solution

Appliquer le **théorème du moment dynamique** à la roue $i0$ avec son rouleau d'inertie négligeable, en son centre de masse $A_i$, en projection sur **l'axe de roue $\vec x_1$**, dans le référentiel du sol supposé galiléen.

Le moment du contact est transporté de $I_i$ en $A_i$ avec $\overrightarrow{A_iI_i}=-R_t\vec z_1$. Sa projection vaut $R_t T_i\sin\alpha_{i1}$. La normale ne contribue pas.

$$\boxed{\rho_i=(r+R)\sin\alpha_{i1}}$$

Le bilan projeté est bien $J_{\rm roue}\dot\omega_{i0}=c_{ri}+\rho_iT_i$.

### Q23
#### Solution

Comme $\omega_{i0}=\omega_{mi}/k$, la relation (III.1) donne :

$$c_{ri}=\frac{J_{\rm roue}}{k}\dot\omega_{mi}-\rho_iT_i.$$

On substitue $c_{{\rm red}i}=-c_{ri}/k$ dans (III.2). Il vient $J\dot\omega_{mi}=c_{{\rm em}i}+\delta_iT_i-C_{fi}$, avec :

$$\boxed{J=J_m+J_{\rm red}+\frac{J_{\rm roue}}{k^2}}$$

$$\boxed{\delta_i=\frac{(r+R)\sin\alpha_{i1}}{k}}$$

### Q24
#### Solution

Pour $i=1,3$, la relation (I.1) donne $\dot V_x-\dot V_y=R_t\dot\omega_{mi}/k$ et $\delta_i=-R_t/(\sqrt 2\,k)$. Pour $i=2,4$, elle donne $\dot V_x+\dot V_y=-R_t\dot\omega_{mi}/k$ et $\delta_i=R_t/(\sqrt 2\,k)$. Avec Q21, le produit vaut dans les quatre cas :

$$\delta_i T_i=-\frac{MR_t^2}{4k^2}\dot\omega_{mi}.$$

En reportant dans (III.3) et en regroupant les termes d'accélération :

$$\boxed{J_{\rm eq}=J+\frac{M(r+R)^2}{4k^2}}$$

$$\boxed{J_{\rm eq}\dot\omega_{mi}=c_{{\rm em}i}-C_{fi}}$$

## Partie IV — Validation du suivi de trajectoire de la base TC200

### IV.A — Étude de l'asservissement de vitesse d'un moteur

### Q25
#### Solution

Le même gain $K_{\rm cod}$ adapte la consigne et la mesure. Pour $C_f=0$, posons $g=K_{\rm cod}K_2K_t/J_{\rm eq}$. La boucle ouverte vaut $g/p$. Par fermeture :

$$\boxed{H_{\rm BF}(p)=\frac{g}{p+g}=\frac{1}{1+\tau_v p}}$$

Ici $\tau_v=1/g$ et, avec le tableau 9, $g=12K_2$ en $\mathrm{s^{-1}}$ lorsque $K_2$ est exprimé en $\mathrm{A\,V^{-1}}$.

### Q26
#### Solution

Pour $K_2>0$, l'unique pôle fermé, $-g$, est réel strictement négatif : **la boucle est stable et sa réponse indicielle ne dépasse pas sa valeur finale**. À la coupure $\omega_c=g$, la phase de la boucle ouverte est $-90^\circ$ :

$$\boxed{M_\varphi=180^\circ-90^\circ=90^\circ}$$

Les critères de marge de phase et de dépassement sont satisfaits.

### Q27
#### Solution

L'écart indiciel relatif décroît comme $\exp(-gt)$. Le temps de réponse à 5 % vaut donc $\ln(20)/g$. La condition du tableau 8 est :

$$\boxed{K_2\ge\frac{J_{\rm eq}\ln(20)}{0{,}180\,K_{\rm cod}K_t}\simeq1{,}39\ \mathrm{A\,V^{-1}}}$$

### Q28
#### Solution

Le gain statique fermé est égal à 1. En régime permanent non perturbé, pour un échelon de vitesse non nul, $\omega_m(\infty)=\omega_{mc0}$. Ainsi **$\mu_{v\infty}=0\,\%$**, ce qui satisfait le seuil de 1 %.

### Q29
#### Solution

Sur la figure 20, la droite de gain coupe le niveau $0\ \mathrm{dB}$ vers $\omega_c\simeq40\ \mathrm{rad\,s^{-1}}$. Le module de la boucle ouverte vaut $g/\omega$, donc $g=\omega_c$ à la coupure. On en déduit le gain choisi.

$$
\begin{aligned}
K_2&=\frac{J_{\rm eq}\omega_c}{K_{\rm cod}K_t}\\
&\simeq\boxed{3{,}3\ \mathrm{A\,V^{-1}}}.
\end{aligned}
$$

### Q30
#### Solution

Pour une consigne $a/p^2$, l'écart de vitesse a pour transformée $a/[p(p+g)]$. Sa valeur finale est :

$$\boxed{\Delta\omega_\infty=\frac{a}{g}=\frac{a}{\omega_c}}$$

Avec $a=1800\ \mathrm{rad\,s^{-2}}$ et la pulsation relevée en Q29, on obtient $\Delta\omega_\infty\simeq45\ \mathrm{rad\,s^{-1}}$. **Le critère de précision en rampe est satisfait**, car le seuil est de $100\ \mathrm{rad\,s^{-1}}$.

### IV.B — Validation des performances du suivi de trajectoire

### Q31
#### Solution

Les deux positions étant exprimées dans le même repère du sol, leur distance **au même instant** vaut :

$$\boxed{e(t)=\sqrt{[x_c(t)-x(t)]^2+[y_c(t)-y(t)]^2}}$$

### Q32
#### Solution

L'exigence 1.1.1 impose $e\le0{,}01\ \mathrm m$ **à l'arrivée au poste**. La figure 21 situe la fin du déplacement vers $9\ \mathrm s$. La figure 22 donne alors un écart d'environ $0{,}5\ \mathrm{cm}$, qui devient rapidement quasi nul. **L'exigence est satisfaite sans perturbation**, malgré un écart qui atteint environ $2{,}75\ \mathrm{cm}$ en cours de déplacement.

Pour quatre boucles identiques, partant de la bonne pose et du repos, les composantes de translation suivent le même premier ordre $\tau_v\dot{\vec V}+\vec V=\vec V_c$. Son intégration explique la disparition de l'écart à l'arrêt.

$$\vec r_c(t)-\vec r(t)=\tau_v\vec V(t).$$

### Q33
#### Solution

La figure 23 donne un écart d'environ $3\ \mathrm{cm}$ à l'arrivée vers $9\ \mathrm s$, puis environ $7\ \mathrm{cm}$ à $10\ \mathrm s$. L'angle de lacet atteint encore environ $5^\circ$ à la fin de l'essai. **L'exigence de $1\ \mathrm{cm}$ est donc enfreinte dans cette simulation.**

Avec un correcteur proportionnel, un couple résistant constant à vitesse établie nécessite un écart de vitesse $C_{fi}/(K_{\rm cod}K_2K_t)$. Des perturbations différentes sur les quatre roues peuvent donc produire une erreur de translation et une rotation parasite. Les erreurs de vitesse s'intègrent en erreurs de pose.

**Solution technologique : fermer une boucle sur la pose réelle $(x,y,\theta)$** mesurée par rapport à la carlingue, par exemple avec un lidar recalé sur des repères fixes ou une caméra lisant des repères de poste. L'écart de pose corrige les consignes de déplacement jusqu'au positionnement voulu. Une action intégrale en vitesse peut en complément rejeter la composante constante du couple perturbateur.

## Partie V — Conclusion

### Q34
#### Solution

Les roues mecanum permettent d'aborder un poste par translation dans toute direction, sans manœuvre préalable d'orientation. L'essieu articulé donne un modèle d'appui isostatique, son axe résiste au chargement étudié et les motorisations peuvent être commandées en courant puis en vitesse. La simulation valide le positionnement au poste sans perturbation et met en évidence un dépassement de la tolérance avec les charges étudiées. **La boucle de pose proposée en Q33 permet de corriger cet écart par rapport au poste.**

Le centimètre spécifié concerne **le transport du bras vers sa zone de travail**, pas le centrage final de l'outil. Le bras dispose de sa propre commande et d'une caméra qui identifie l'emplacement réel du vissage. Tant que celui-ci est visible et accessible, le bras corrige localement le décalage : il peut viser une vis de diamètre $0{,}4\ \mathrm{cm}$ même si la base n'est positionnée qu'à $1\ \mathrm{cm}$ près.

## Bilan

Le pivot avant supprime une contrainte d'appui redondante ; la synchronisation des quatre vitesses de roue reste nécessaire. En translation, chaque moteur voit l'inertie supplémentaire $M(r+R)^2/(4k^2)$. La boucle de vitesse non perturbée explique le retour à la position de consigne après l'arrêt ; elle ne remplace pas une mesure de position lorsque les contacts roue-sol perturbent le mouvement.
