# Mines-Ponts PSI — Sciences industrielles 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve étudie le maintien de l'orientation d'une caméra malgré les mouvements de son porteur. Elle comporte 33 questions en quatre parties : stabilisation mécanique passive et active, mesure d'attitude par l'AHRS, équilibrage de la nacelle, puis asservissement du tangage. Durée : 4 h, sans calculatrice. Les résultats qui dépendent d'un dessin ou d'une courbe disparus de l'extraction sont distingués des résultats calculables.

## Partie I — Analyse mécanique des stabilisateurs passif et actif

**A — Stabilisateur de type passif : principe et réglage**

### Q1
#### Solution

a) La verticale $\vec Z_0$ doit rester liée au support, mais le cap n'est pas imposé. Le point $O$ est commun à la poignée et au support. En notant $\vec v_O=\vec V(O,1/0)$, on obtient

$$
\{\mathcal V(2/0)\}=
\left\{\begin{array}{l}
\vec\Omega(2/0)=\omega_z(2/0)\vec Z_0\\
\vec V(O,2/0)=\vec v_O
\end{array}\right\}_O .
$$

b) Par soustraction des torseurs réduits en $O$,

$$
\{\mathcal V(2/1)\}=
\left\{\begin{array}{l}
-\omega_x(1/0)\vec X_0-\omega_y(1/0)\vec Y_0+
[\omega_z(2/0)-\omega_z(1/0)]\vec Z_0\\
\vec 0
\end{array}\right\}_O .
$$

Si la composante relative de lacet est libre, une **liaison sphérique de centre $O$** convient. Si cette composante est imposée nulle, deux rotations d'inclinaison suffisent : **sphérique à doigt**, ou réalisation par deux pivots concourants de type Cardan dans la configuration considérée.

### Q2
#### Solution

a) Deux actions extérieures s'exercent sur $E$ : le poids $-m_cg\vec Z_0$ en $G_c$ et l'action de la poignée en $O$. Pour une sphérique parfaite, cette dernière a une résultante $\vec R$ et un moment nul en $O$.

b) L'équilibre impose $\vec R=m_cg\vec Z_0$ et

$$
\overrightarrow{OG_c}\times(-m_cg\vec Z_0)=\vec 0 .
$$

**$G_c$ doit être sur la verticale passant par $O$.**

c) La caméra seule est au-dessus de $O$ : son énergie potentielle est maximale à la verticale. **L'équilibre est instable.** Le centrage horizontal ne suffit pas ; le contrepoids réglable de l'exigence 2.1 doit abaisser le centre de gravité de l'ensemble.

### Q3
#### Solution

Posons $M=m_c+m_{cp}$ et $D=m_{cp}L_{cp}-m_cL_c$. Par définition du barycentre,

$$
\overrightarrow{OG}=-\frac{D}{M}\vec Z_2 .
$$

L'énergie potentielle vaut $-gD\cos\varphi$ à une constante près. La verticale $\varphi=0$ en est un minimum strict vis-à-vis de l'inclinaison si et seulement si

$$\boxed{m_{cp}L_{cp}>m_cL_c.}$$

$G$ est alors sous $O$. L'égalité donne un équilibre indifférent.

### Q4
#### Solution

On compte $\varphi$ positivement autour de $\vec Y_0$, soit $\vec Z_2=\sin\varphi\,\vec X_0+\cos\varphi\,\vec Z_0$. Les actions extérieures sont les deux poids et la réaction en $O$, sans moment suivant $\vec Y_0$. Le théorème du moment dynamique, en référentiel galiléen, donne

$$
\sum_i \overrightarrow{OG_i}\times m_i\vec a(G_i/0)
=\sum\vec M_O^{\,\mathrm{ext}} .
$$

Soit $J=m_cL_c^2+m_{cp}L_{cp}^2$. Dans le membre de gauche, la rotation autour de $O$ contribue pour $J\ddot\varphi$ suivant $\vec Y_0$, et la translation de $O$ pour $-Da(t)\cos\varphi$. Le moment des poids vaut $-Dg\sin\varphi$ suivant le même axe. Donc

$$\boxed{J\ddot\varphi+Dg\sin\varphi=Da(t)\cos\varphi.}$$

Les coefficients demandés sont **$Q_1=J$, $Q_2=Dg\sin\varphi$, $Q_3=D\cos\varphi$**.

### Q5
#### Solution

a) $G=O$ est le cas limite $D=0$, et non le cas strictement stable de Q3. L'équation devient $J\ddot\varphi=0$. Partant du repos, **l'attitude ne change pas**, mais il n'existe aucun rappel.

b) Pour $G$ sous $O$, $D>0$. A la verticale, l'accélération angulaire vaut $Da(t)/J$. Une accélération horizontale non nulle est donc incompatible avec le maintien de $\varphi=0$ : **l'attitude change**.

### Q6
#### Solution

a) Aux petits angles et à conditions initiales nulles, $(Jp^2+Dg)\Phi=DA$. Il vient

$$\boxed{H(p)=\frac{1/g}{1+p^2/\omega_0^2}}$$

avec

$$\boxed{\omega_0=\sqrt{\frac{g(m_{cp}L_{cp}-m_cL_c)}{m_cL_c^2+m_{cp}L_{cp}^2}}.}$$

b) Pour les valeurs numériques en unités SI, l'asymptote basse fréquence est à $20\log_{10}(1/g)=-20\,\mathrm{dB}$. Les deux asymptotes se rejoignent en $\omega_0$ ; la seconde a une pente de $-40\,\mathrm{dB}$ par décade.

```text
gain (dB)                       pulsation en échelle logarithmique
 -20  ──────────────────●
                         ╲
                          ╲    -40 dB/décade
 -60                       ●
                        ω0   10ω0
```

Le gain **réel** est infini en $\omega_0$ dans le modèle non amorti.

c) A $\omega_a=10\omega_0$, le gain asymptotique vaut $-60\,\mathrm{dB}$, soit $10^{-3}$ en valeur linéaire. L'amplitude angulaire forcée est

$$\boxed{\Delta\varphi\simeq 0{,}5\times10^{-3}\ \mathrm{rad}\simeq0{,}029^\circ.}$$

d) **Oui pour la sollicitation fréquentielle étudiée** : $0{,}029^\circ<0{,}5^\circ$. Ce calcul ne valide pas toute sollicitation brève indépendamment de son spectre.

### Q7
#### Solution

On part de la verticale exacte et du repos ; la phase dynamique comporte une accélération horizontale non nulle.

| Comportement | $G$ au-dessus de $O$ | $G$ au-dessous de $O$ | $G=O$ |
|---|---|---|---|
| Attitude verticale conservée en statique si elle est initialement réalisée ? | Oui | Oui | Oui |
| Position d'équilibre stable avec rappel ? | Non | Oui | Indifférent |
| Attitude modifiée en dynamique ? | Oui | Oui | Non |

Si « assurée » signifie **stabilisée** et pas seulement conservée en statique idéale, seule la colonne « $G$ au-dessous de $O$ » convient. Pour $G=O$, aucune attitude n'est privilégiée.

**B — Stabilisateur de type actif**

### Q8
#### Solution

| Solides | Liaison | Axe et fonction |
|---|---|---|
| 1 et 2 | Pivot | $(O,\vec Z_1)$, avec $\vec Z_1=\vec Z_2$ : lacet $\psi$ |
| 2 et 3 | Pivot | $(O,\vec Y_2)$, avec $\vec Y_2=\vec Y_3$ : roulis $\theta$ ; $O'$ est aussi sur cet axe |
| 3 et 4 | Pivot | $(O',\vec X_3)$, avec $\vec X_3=\vec X_4$ : tangage $\varphi$ |

Dans la configuration primaire de D6, $O'=O$. La caméra bridée fait corps avec 4.

### Q9
#### Solution

Schéma en perspective dans la configuration primaire, angles nuls. Chaque symbole $[i:j]$ représente le pivot entre $i$ et $j$, déporté **le long de son axe** pour la lisibilité.

```text
                            ↑ Z1  lacet
                            │
                          [1:2]
                            ⋮
                            O········[2:3]····→ Y2  roulis
                          ╱
                       [3:4]── support 4 et caméra
                       ↙
                  X3  tangage
```

La chaîne est **base 1 — lacet — 2 — roulis — 3 — tangage — 4**. Les trois droites passent par $O$ sur ce dessin ; le cadrage exact du document-réponse n'est pas lisible.

### Q10
#### Solution

a) Le blocage de Cardan correspond à **l'alignement de l'axe de tangage et de l'axe de lacet**, pour $\theta=\pm90^\circ$. Deux vitesses articulaires produisent alors des rotations de même direction : le rang de la mobilité **d'orientation** tombe à deux. La course de roulis prescrite, limitée à $\pm89^\circ$, exclut la singularité exacte.

b) **Non pour la rotule passive** : la liaison sphère-sphère n'est pas une succession de trois pivots dont deux axes pourraient se confondre.

### Q11
#### Solution

a) Pour des liaisons élémentaires en parallèle entre 3 et 4, soit $N_s$ le nombre total d'inconnues de liaison. Leur liaison équivalente est un pivot : cinq contraintes indépendantes. Ainsi

$$\boxed{h=N_s-5.}$$

b) De même, pour le sous-ensemble de paliers encadré de la figure 9,

$$\boxed{h'=N'_s-5}$$

pour chacun des axes en porte-à-faux. Une sphérique compte pour trois inconnues, une linéaire annulaire pour deux. Les symboles et leur nombre n'apparaissent pas dans l'extraction : **les valeurs numériques de $h$ et $h'$ ne sont pas déterminées par le seul mot « palier »**.

c) **Non.** La rotule passive unique impose trois contraintes indépendantes et transmet trois composantes de force : $h_{\rm passif}=0$. Il n'y a pas de condition de coaxialité entre plusieurs paliers.

## Partie II — Analyse de la chaîne d'information de la caméra stabilisée

**A — Orientation de la caméra par rapport à la base**

### Q12
#### Solution

On note $R_{ij}$ la matrice dont les colonnes sont les axes de $\mathcal B_j$ exprimés dans $\mathcal B_i$, et $c_u=\cos u$, $s_u=\sin u$. Les vues planes correspondent aux angles orientés de $\vec X_1$ vers $\vec X_2$ autour de $\vec Z_1$, de $\vec Z_2$ vers $\vec Z_3$ autour de $\vec Y_2$, puis de $\vec Y_3$ vers $\vec Y_4$ autour de $\vec X_3$ :

$$
R_{12}=\begin{pmatrix}c_\psi&-s_\psi&0\\s_\psi&c_\psi&0\\0&0&1\end{pmatrix}.
$$

$$
R_{23}=\begin{pmatrix}c_\theta&0&s_\theta\\0&1&0\\-s_\theta&0&c_\theta\end{pmatrix}.
$$

$$
R_{34}=\begin{pmatrix}1&0&0\\0&c_\varphi&-s_\varphi\\0&s_\varphi&c_\varphi\end{pmatrix}.
$$

### Q13
#### Solution

Le produit $R=R_{12}R_{23}R_{34}$ exprime $\mathcal B_4$ dans $\mathcal B_1$ :

$$
R=\begin{pmatrix}
c_\psi c_\theta & c_\psi s_\theta s_\varphi-s_\psi c_\varphi & c_\psi s_\theta c_\varphi+s_\psi s_\varphi\\
s_\psi c_\theta & s_\psi s_\theta s_\varphi+c_\psi c_\varphi & s_\psi s_\theta c_\varphi-c_\psi s_\varphi\\
-s_\theta & c_\theta s_\varphi & c_\theta c_\varphi
\end{pmatrix}.
$$

Ainsi $[v]_1=R[v]_4$ ; le passage des **composantes** de 1 vers 4 utilise $R^{\mathsf T}$.

### Q14
#### Solution

Notons $\tilde a$ les mesures exprimées dans l'ordre orienté $\mathcal B_4$. Si les directions $X,Y,Z$ de la carte sont identifiées à celles de 4, $\tilde a=(a_X,a_Y,a_Z)^{\mathsf T}$ ; sinon $\tilde a=S(a_X,a_Y,a_Z)^{\mathsf T}$, où $S$ est le changement de repère fixe carte-support. La relation $\tilde a=R^{\mathsf T}(0,0,G_Z)^{\mathsf T}$ donne

$$
\begin{aligned}
\tilde a_x&=-G_Zs_\theta,\\
\tilde a_y&=G_Zc_\theta s_\varphi,\\
\tilde a_z&=G_Zc_\theta c_\varphi .
\end{aligned}
$$

**Le lacet $\psi$ n'intervient pas** : une rotation de toute la nacelle autour de la verticale ne change aucune de ces mesures.

### Q15
#### Solution

Soit $\tilde m=S(m_X,m_Y,m_Z)^{\mathsf T}$. La projection du champ sur $\vec Y_2=\vec Y_3$ donne à elle seule la relation supplémentaire

$$\boxed{c_\varphi\tilde m_y-s_\varphi\tilde m_z=-M\cos\gamma\sin\psi.}$$

En effet $\vec Y_2$ est horizontal et sa projection sur le nord $\vec X_1$ vaut $-\sin\psi$. Comme $\cos64^\circ\ne0$, le cap est déterminé dans la plage $[-90^\circ,90^\circ]$ une fois l'inclinaison connue. **Deux vecteurs de référence non colinéaires déterminent l'orientation.**

**B — Mesure des vitesses angulaires de rotation**

### Q16
#### Solution

Au zéro, la correspondance mécanique est la suivante :

| Direction de mesure exprimée sur le support | Fonction | Lettre si $S=I$ |
|---|---|---|
| Parallèle à $\vec X_4$ | Tangage | $X$ |
| Parallèle à $\vec Y_4$ | Roulis | $Y$ |
| Parallèle à $\vec Z_4$ | Lacet | $Z$ |

Pour vérifier les **lettres sérigraphiées**, il faut superposer le bord $AB$ de la carte au bord $AB$ représenté sur le support en D2, face visible vers le haut. La vue de montage n'est pas restituée ; une permutation des deux directions dans le plan doit être répercutée dans le tableau si le montage n'est pas direct.

### Q17
#### Solution

**Le gyromètre de direction $\vec X_4$ reste colinéaire à l'axe de tangage**, car $\vec X_4=\vec X_3$ est l'axe du dernier pivot. C'est la voie $X$ en repérage direct, ou la voie associée au tangage dans la table de montage de Q16.

### Q18
#### Solution

On considère la position inclinée en tangage seul ($\theta=0$). Dans la vue normale à $\vec X_4$, placer le roulis suivant $\vec Y_3=c_\varphi\vec Y_4-s_\varphi\vec Z_4$ et le lacet suivant $\vec Z_3=s_\varphi\vec Y_4+c_\varphi\vec Z_4$. En posant $\tilde\omega=S(\omega_x,\omega_y,\omega_z)^{\mathsf T}$, la projection du vecteur rotation donne

$$
\begin{aligned}
\dot\psi&=s_\varphi\tilde\omega_y+c_\varphi\tilde\omega_z,\\
\dot\theta&=c_\varphi\tilde\omega_y-s_\varphi\tilde\omega_z,\\
\dot\varphi&=\tilde\omega_x .
\end{aligned}
$$

Ces relations portent sur les vitesses **à cette position**. A roulis non nul, la première expression doit être divisée par $c_\theta$, et la troisième devient $\dot\varphi=\tilde\omega_x+s_\theta\dot\psi$.

## Partie III — Analyse des caractéristiques mécaniques de la nacelle de caméra

### Q19
#### Solution

a) Pour un équilibrage indépendant de l'attitude, **$G_s$ doit être sur l'axe $(M,\vec u)$**, soit $\overrightarrow{MG_s}\times\vec u=\vec 0$. Le moment du poids projeté sur l'axe est alors nul dans toute position.

b) On peut **déplacer une masse existante** par réglage de sa fixation, ou **modifier la répartition de masse** par ajout d'une masselotte ou enlèvement local de matière.

### Q20
#### Solution

a) L'ensemble à équilibrer est $\{4,\text{caméra complète}\}$. Notons $(u_c,v_c,w_c)$ les composantes de $\overrightarrow{O_cG_c}$ dans $\mathcal B_4$. Le barycentre vérifie

$$
(m_4+m_c)\overrightarrow{O'G_{4c}}=m_4\overrightarrow{O'G_4}
+m_c(\overrightarrow{O'O_c}+\overrightarrow{O_cG_c}).
$$

Pour que $G_{4c}$ soit sur l'axe $\vec X_4$, ses composantes selon $\vec Y_4$ et $\vec Z_4$ doivent être nulles. D'où

$$
\begin{aligned}
y_c&=-v_c,\\
z_c&=\frac{m_4}{m_c}c_4-w_c .
\end{aligned}
$$

Avec les axes caméra de mêmes directions et sens que ceux du support, $v_c=b_c$, $w_c=c_c$. Les valeurs sont **$y_c=-20\,\mathrm{mm}$ et $z_c=0{,}350\times4-48=-46{,}6\,\mathrm{mm}$**, soit $-2{,}0$ et $-4{,}66\,\mathrm{cm}$ sur le document-réponse.

b) Il reste

$$\boxed{\overrightarrow{O'G_{4c}}=\frac{m_c(x_c+u_c)-m_4a_4}{m_4+m_c}\vec X_4,}$$

avec $u_c=a_c$ en montage direct. Il n'est pas nécessaire que $G_{4c}=O'$.

c) et d) Le symbole P indique une translation à régler.

| Ordre | Axe | Ensemble équilibré | $\pm X_i$ | $\pm Y_i$ | $\pm Z_i$ |
|---|---|---|---|---|---|
| 1 | Tangage | 4 + caméra | — | P | P |
| 2 | Roulis | 3 + 4 + caméra | P | — | — |
| 3 | Lacet | 2 + 3 + 4 + caméra | — | P | — |

Après le premier réglage, $G_{4c}$ et $G_3$ sont dans le plan $(O',\vec X_3,\vec Y_3)$ : seul l'écart en $X_3$ reste à annuler pour le roulis. Ensuite $G_{34c}$ est sur la droite $OO'$ de direction $\vec Y_2$ (sur l'axe de roulis si $O'=O$). Comme $G_2$ est dans le plan $(O,\vec Y_2,\vec Z_2)$, seul l'écart en $Y_2$ reste à annuler pour le lacet.

## Partie IV — Déterminer les performances globales de la caméra stabilisée

**A — Étude du mode pilotage**

### Q21
#### Solution

Pour un échelon positif d'amplitude $e_0$, la rampe atteint le palier en $t_0=e_0/a$, avec $a=1$ dans les unités du sujet. La sortie est la différence de deux rampes de pente $a$, la seconde retardée de $t_0$. En divisant sa transformée par $e_0/p$, on trouve

$$\boxed{A_2(p)=\frac{1-e^{-t_0p}}{t_0p}.}$$

C'est un transfert pour la durée $t_0$ choisie ; un limiteur de pente fixe pour des échelons d'amplitudes quelconques n'est pas un unique bloc linéaire invariant. Pour le premier ordre,

$$\boxed{A_3(p)=\frac{1}{1+\tau p}.}$$

Le tracé de $\alpha_a^*(t)=e_0(1-e^{-t/\tau})$ pour $t\ge0$ part de zéro avec la pente $e_0/\tau$, passe par $0{,}63e_0$ en $\tau$ et tend vers $e_0$ par valeurs inférieures.

**B — Étude du schéma bloc et du comportement de l'axe de tangage**

### Q22
#### Solution

| Code | Identification dans le modèle 1 |
|---|---|
| Non codé : mécanisme de tangage après $K_m$ | $A/(1+\tau_m p)$ jusqu'à la vitesse ; $A/[p(1+\tau_m p)]$ jusqu'à l'angle |
| $C_{\circ T}(p)$ | Correcteur proportionnel $K_P$ |
| $g_1(p)$ | Vitesse angulaire $\omega_m(p)$ |
| $K_{d\alpha T}$ | $K_D$, gain du retour de vitesse au sommateur positif |

Il n'y a pas de réducteur : **$g_1(t)=\dot\varphi(t)$**. Le gain $K_{mT}$ de D4 est noté $K_m$ ici.

### Q23
#### Solution

Pour $K_mA=1$, en notant $\varepsilon=\varphi_a^*-\varphi$, on a $(1+\tau_m p)g_1=K_P\varepsilon+K_Dg_1$. L'intégration de $g_1$ donne la FTBO au comparateur de position :

$$\boxed{L(p)=\frac{K_P}{p(1-K_D+\tau_m p)}.}$$

Posons $F(p)=\tau_m p^2+(1-K_D)p+K_P$. La FTBF est

$$\boxed{\frac{\varphi(p)}{\varphi_a^*(p)}=\frac{K_P}{F(p)}.}$$

Depuis la consigne **non filtrée** $\varphi^*$, il faut multiplier cette FTBF par $A_i(p)$.

### Q24
#### Solution

Pour $\tau_m>0$ et $K_P>0$, le critère de Hurwitz au second ordre impose et suffit à imposer $1-K_D>0$. **$K_D<1$ ; la borne supérieure 1 est exclue.** A l'égalité, les deux pôles sont imaginaires purs.

### Q25
#### Solution

Avec les réglages donnés, $F(p)=0{,}2p^2+0{,}5p+10$. L'amortissement vaut

$$\boxed{\xi=\frac{1-K_D}{2\sqrt{\tau_mK_P}}=\frac{1}{4\sqrt 2}\simeq0{,}18.}$$

La FTBF sans filtre est un second ordre sans zéro, stable et sous-amorti : **il y a dépassement et oscillations amorties**.

### Q26
#### Solution

Avec $A_3(p)=1/(1+2p)$, le gain statique reste unitaire : la cible finale est $10^\circ$. Pour vérifier l'absence de dépassement sans disposer du tracé, posons $u=t-1$ et $\beta=5\sqrt{31}/4$ en $\mathrm{rad\,s^{-1}}$. Pour $u>0$, la vitesse normalisée par l'amplitude de l'échelon vaut, par décomposition du transfert filtré,

$$
\frac{\dot\varphi}{10^\circ}=\frac{25}{49}e^{-u/2}
\left[1-e^{-3u/4}\left(\cos\beta u+\frac{3}{4\beta}\sin\beta u\right)\right].
$$

La parenthèse trigonométrique est au plus $1+3u/4\le e^{3u/4}$. La position croît donc sans dépasser sa valeur finale. Le mouvement s'engage sans temps mort, puis la vitesse s'annule avec une arrivée dominée par la constante de temps de $2\,\mathrm{s}$. **Ce comportement est compatible avec l'exigence qualitative 1.12.**

### Q27
#### Solution

En variables d'écart, la consigne est nulle. Avec le point d'injection de la perturbation indiqué, on lit

$$
\begin{aligned}
e_1&=P_e+\frac{\mathrm{Com}}{1+\tau_m p},\\
e_2&=-\frac{e_1}{p},\\
e_3&=K_P e_2+K_D e_1=\mathrm{Com}.
\end{aligned}
$$

En éliminant les trois signaux,

$$\boxed{\mathrm{Stab}(p)=\frac{\mathrm{Com}(p)}{P_e(p)}=\frac{(K_Dp-K_P)(1+\tau_m p)}{F(p)}.}$$

### Q28
#### Solution

Pour $P_e(p)=1/p$ et une boucle stable, le théorème de la valeur finale donne

$$\boxed{\lim_{t\to\infty}\mathrm{com}(t)=\mathrm{Stab}(0)=-1.}$$

Le moteur produit une contribution de vitesse égale et opposée à la perturbation permanente, puisque $K_mA=1$. **La vitesse résultante est annulée.**

### Q29
#### Solution

Pour la FTBO, on ouvre au comparateur de position et on annule $P_e$, en conservant le retour de vitesse :

$$\boxed{\frac{\mathrm{Mes}_\varphi(p)}{e_2(p)}=\frac{K_P}{p(1-K_D+\tau_m p)}.}$$

Pour le rejet, on referme et l'on prend la consigne nulle. En remplaçant $e_1$ par $p\varphi$ dans Q27, il vient

$$\boxed{\mathrm{Pert}(p)=\frac{\varphi(p)}{P_e(p)}=\frac{1+\tau_m p}{F(p)}.}$$

### Q30
#### Solution

Pour un échelon unitaire de perturbation et en boucle stable,

$$\boxed{\lim_{t\to\infty}\varphi(t)=\mathrm{Pert}(0)=\frac{1}{K_P}.}$$

**La caméra s'immobilise avec un décalage de position**, nécessaire pour produire la commande permanente $-1$. Pour une perturbation de $1\,\mathrm{rad\,s^{-1}}$ et $K_P=10\,\mathrm{s^{-1}}$, ce décalage est $0{,}1\,\mathrm{rad}$, et non $0{,}1^\circ$.

### Q31
#### Solution

La FTBO est $L(p)=2K_P/[p(1+0{,}4p)]$. Sa phase tend vers $-180^\circ$ sans atteindre cette valeur à pulsation finie : **la marge de gain est infinie**.

**Avec le tableau imprimé**, la phase $-160^\circ$ est atteinte vers $7\,\mathrm{rad\,s^{-1}}$, où le tableau annonce $-3\,\mathrm{dB}$ avant multiplication par $K_P$. La condition demandée $M_\varphi\ge20^\circ$ donne alors $20\log_{10}K_P\le3$, soit **$K_{P,\max}\simeq1{,}4\,\mathrm{s^{-1}}$ en lecture du tableau**.

**Avec la FTBO écrite**, la ligne de gain du tableau est incohérente : à 7, le module sans $K_P$ vaut $2/[7\sqrt{1+2{,}8^2}]$, soit environ $-20\,\mathrm{dB}$. Pour une marge minimale $\mu$, le calcul correct est

$$
\begin{aligned}
\omega_\mu&=\frac{\cot\mu}{0{,}4},\\
K_{P,\max}&=\frac{\omega_\mu}{2}\sqrt{1+(0{,}4\omega_\mu)^2}.
\end{aligned}
$$

On obtient **environ $10\,\mathrm{s^{-1}}$ pour les $20^\circ$ de Q31**, et **$2{,}32\,\mathrm{s^{-1}}$ pour les $40^\circ$ inscrits en D5-a**. Ces deux seuils de phase ne doivent pas être confondus.

### Q32
#### Solution

Il faut comparer **l'angle de sortie** à la bande $[-0{,}1^\circ,+0{,}1^\circ]$. Pour une perturbation sinusoïdale d'amplitude $P_0$ et de pulsation $\omega$, l'amplitude forcée vaut

$$
\Phi_0=P_0\frac{\sqrt{1+(\tau_m\omega)^2}}
{\sqrt{(K_P-\tau_m\omega^2)^2+(1-K_D)^2\omega^2}} .
$$

Vérifier aussi les extrema du transitoire. A basse fréquence, $\mathrm{Stab}(j\omega)\simeq-1$ d'après Q28 : **la commande est sensiblement en opposition avec $P_e$**. Cette opposition n'est pas nécessairement exacte à fréquence quelconque. Sans les ordonnées du tracé, **la conformité à 1.13 n'est pas chiffrable**.

### Q33
#### Solution

A perturbation identique, comparer les excursions maximales de $\varphi$, l'amplitude permanente et la durée des oscillations transitoires. Une augmentation de $K_P$ réduit l'écart à basse fréquence, puisque $\mathrm{Pert}(0)=1/K_P$. A $K_P$ fixé, une diminution de $K_D$ augmente l'amortissement, le retour de vitesse étant **positif** dans le schéma.

**L'amélioration à vérifier est une diminution du mouvement angulaire indésirable**, notamment le maintien dans la bande de 1.13. Les courbes du nouveau et de l'ancien réglage étant absentes de l'extraction, ni le changement effectivement réalisé ni l'amélioration observée ne peuvent être affirmés.

## Bilan

Le réglage passif oppose deux objectifs : abaisser $G$ crée un rappel gravitaire, mais donne aussi un bras de levier à l'effet de l'accélération du porteur. La nacelle active sépare l'équilibrage des masses, la mesure d'orientation et la commande de trois pivots. En tangage, le préfiltre améliore l'arrivée sur une nouvelle consigne ; il ne corrige pas l'écart statique dû à une perturbation de vitesse. La vérification des marges exige de distinguer le tableau de Q31, la FTBO et le seuil de D5-a.
