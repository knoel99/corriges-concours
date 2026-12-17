# Centrale-Supélec MP — Sciences industrielles 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve (4 h, calculatrices autorisées) étudie la détermination des coordonnées d’un point par visée topographique. Les parties I à III établissent la géométrie de la mesure, chiffrent la limite du pointage visuel et justifient le recours à un rétro-réflecteur. La partie IV porte sur la station totale Leica TCRA 1103 : dimensionnement cinématique, dynamique des deux axes, identification du moteur d’azimut et synthèse de son asservissement. Les tracés non conservés par l’extraction sont remplacés ci-dessous par leurs constructions ou leurs équations.

## Partie I — Réalisation d’un levé topographique

**I.A — Présentation de l’étude.** L’isocentre de la station est l’origine des coordonnées.

**I.B — Grandeurs mesurées.**

### Q1
#### Solution

Les figures de changement de base sont définies par les arcs orientés suivants, dans le sens direct autour de l’axe commun :

| Axe commun | Premier arc | Second arc |
|---|---|---|
| $\vec z_0=\vec z_1$ | $\vec x_0\xrightarrow{+\varphi}\vec x_1$ | $\vec y_0\xrightarrow{+\varphi}\vec y_1$ |
| $\vec x_1=\vec x_2$ | $\vec y_1\xrightarrow{+\theta}\vec y_2$ | $\vec z_1\xrightarrow{+\theta}\vec z_2$ |

La visée est portée par $\vec y_2$, avec
$$
\begin{aligned}
\vec y_2&=\cos\theta\,\vec y_1+\sin\theta\,\vec z_0,\\
\vec y_1&=-\sin\varphi\,\vec x_0+\cos\varphi\,\vec y_0.
\end{aligned}
$$
Comme $\overrightarrow{O_0P}=D\vec y_2$, on obtient
$$\boxed{(x,y,z)=D\big(-\cos\theta\sin\varphi,\ \cos\theta\cos\varphi,\ \sin\theta\big).}$$

## Partie II — Levé topographique par pointage visuel sur une mire

### Q2
#### Solution

Les triangles de sommet $O$, de bases respectives $h$ et $H$, sont semblables. Leurs hauteurs sont $d$ et $D$, d’où $H/D=h/d$. Ainsi
$$\boxed{D=\frac{d}{h}H=22{,}6\ \mathrm m.}$$

### Q3
#### Solution

Les deux hauteurs $L_i$ se compensent. En notant $\delta$ l’altitude du pied de mire moins celle du pied de station, $D_h$ la portée horizontale et $D_v$ la distance suivant la visée inclinée, on a exactement
$$\boxed{\delta=D_h\tan\theta_i=D_v\sin\theta_i.}$$

En reportant la distance **horizontale** de Q2, $D_h=22{,}6\ \mathrm m$, on trouve **$\delta=-1{,}867\ \mathrm m$**. Si $D$ désigne, comme en partie I, la **longueur de visée** $OP$ et que c’est cette longueur qui vaut $22{,}6\ \mathrm m$, le résultat est **$\delta=-1{,}861\ \mathrm m$**. Le signe négatif indique une descente.

### Q4
#### Solution

Le facteur stadimétrique $d/h$ étant fixé,
$$\boxed{\Delta D=\frac{d}{h}\Delta H=0{,}50\ \mathrm m.}$$
Même à angle exact, la contribution relative de la distance à l’incertitude sur $\delta$ vaut $0{,}50/22{,}6$, soit **$2{,}21\,\%$**. Pour la portée horizontale, la variation au premier ordre, en valeurs absolues cumulées, s’estime par
$$\Delta\delta\simeq |\tan\theta_i|\Delta D_h+\frac{D_h}{\cos^2\theta_i}\Delta\theta_i.$$
Un pas angulaire de $0{,}001^\circ$ représente $1{,}75\times10^{-5}\ \mathrm{rad}$, soit environ $0{,}40\ \mathrm{mm}$ sur le dénivelé ; la seule lecture de distance représente déjà $41\ \mathrm{mm}$. La tolérance est d’environ $0{,}19\ \mathrm{mm}$. **Le théodolite ne permet pas de garantir les $0{,}01\,\%$ demandés.**

## Partie III — Levé topographique par pointage laser sur un prisme optique rétro-réfléchissant

### Q5
#### Solution

Sur A, tracer la normale à la face d’entrée au point d’incidence. Dans le verre, tracer le rayon vers le premier miroir, plus proche de cette normale que le rayon incident. Son angle à la normale est
$$r=\arcsin\!\left(\frac{n_{\rm air}}{n_{\rm verre}}\sin i\right)\simeq9{,}88^\circ.$$
Tracer ensuite le réfléchi vers le second miroir, puis le second réfléchi vers la face d’entrée : à chaque miroir, les angles avec la normale locale sont égaux de part et d’autre. Les deux miroirs perpendiculaires inversent successivement les deux composantes de la direction dans le plan. Le rayon revient donc à la face d’entrée sous l’angle $r$. Par réfraction verre-air, il ressort à **$15^\circ$ de la normale, parallèle et de sens opposé au rayon incident**, en général sur une droite décalée.

## Partie IV — Étude de la station totale Leica TCRA 1103

**IV.A — Mesure par une station totale et exigences client.** Pendant le déplacement, le faisceau doit rester sur le prisme. Le recentrage précis intervient après l’arrêt.

## IV.B — Étude partielle de l’exigence 1.1 : positionner angulairement les deux axes avec une précision ISO

### Q6
#### Solution

La vitesse d’azimut est maximale pour un déplacement transversal, à la distance minimale. Avec $V_{\max}=5/3{,}6\ \mathrm{m\,s^{-1}}$ :
$$
\begin{aligned}
\dot\varphi_{\rm ref}&=\frac{V_{\max}}{D_{\min}}=0{,}926\ \mathrm{rad\,s^{-1}},\\
n_{\rm ref}&=\frac{60}{2\pi}\dot\varphi_{\rm ref}\simeq 8{,}84\ \mathrm{tr\,min^{-1}}.
\end{aligned}
$$
L’écart angulaire admissible entre la visée et le centre est le plus petit à $D_{\max}$ :
$$\boxed{\Delta\varphi_{\rm ref}=\arctan\frac{R_{\rm Pr}}{D_{\max}}\simeq10^{-4}\ \mathrm{rad}\simeq0{,}00573^\circ.}$$
La vitesse disponible doit être au moins égale à $n_{\rm ref}$ et le pas angulaire au plus égal à $\Delta\varphi_{\rm ref}$.

## IV.C — Étude partielle de l’exigence 1.2 : identifier l’écart au centre du prisme et assurer le suivi au centre en continu

**IV.C.1 — Données pour l’étude dynamique.** Les rotations d’azimut et d’élévation ont pour axes respectifs $(O,\vec z_0)$ et $(O,\vec x_1)$.

**IV.C.2 — Validation des exigences de suivi dynamique et de précision du positionnement.**

### Q7
#### Solution

À un tour **moteur** correspondent 512 points. L’angle d’entrée du codeur étant en radians,
$$\boxed{K_{c1}=\frac{512}{2\pi}\simeq81{,}5\ \mathrm{points\,rad^{-1}}.}$$

### Q8
#### Solution

Le rapport de vitesses d’azimut est $\rho_1=(-2/7)(-1/210)=1/735$. En sortie :
$$
\begin{aligned}
n_{1,\max}&=\rho_1 n_{\rm m1,\max}\simeq10{,}48\ \mathrm{tr\,min^{-1}},\\
\Delta\varphi_{\rm cod}&=\rho_1\frac{360^\circ}{512}\simeq9{,}57\times10^{-4}\ {}^\circ.
\end{aligned}
$$
**La vitesse dépasse $8{,}84\ \mathrm{tr\,min^{-1}}$ et le pas est inférieur à $0{,}00573^\circ$.** Il est également inférieur à la résolution spécifiée de $0{,}0012^\circ$.

## IV.C.3 — Modélisation du comportement dynamique

### Q9
#### Solution

Graphe des liaisons motorisées :
```text
bâti 0 ── pivot (O, z0), couple Γ1 ── fourche 1 ── pivot (O, x1), couple Γ2 ── bloc 2
```
Chaque pivot transmet ses réactions de liaison ; le couple axial est modélisé séparément. En posant $q_1=\varphi$, $q_2=\theta$ et en notant $F_i$ le coefficient écrit $f_{\mathrm{Eq}i}$ **figure 11**, le couple exercé de l’amont sur l’aval, compté suivant l’axe orienté, vaut
$$\Gamma_i=\frac{k_i}{\rho_i}\big(c_{\rm mi}+c_{\rm ri}-F_i\dot q_i\big).$$
Le couple opposé agit sur le solide amont. Ajouter les actions de la Terre sur 1 et 2 : forces $M_i\vec g$ en $G_i=O$.

### Q10
#### Solution

| Ligne de B | Ensemble isolé | Équation scalaire du PFD dans le référentiel du bâti | Justification |
|---|---|---|---|
| E1 | $\{1,2\}$ | Théorème du moment dynamique en $O$, projeté sur $\vec z_0$ | Actions $1/2$ intérieures ; pas de moment de réaction du pivot idéal $1/0$ suivant son axe. |
| E2 | $\{2\}$ | Théorème du moment dynamique en $O$, projeté sur $\vec x_1$ | Le moment de réaction du pivot idéal $2/1$ disparaît suivant son axe. |

Les poids ont un moment nul en $O$. Les couples axiaux $\Gamma_1$ et $\Gamma_2$ restent respectivement dans E1 et E2.

### Q11
#### Solution

La vitesse angulaire de 2 vaut $\dot\theta\,\vec x_2+\dot\varphi\,\vec z_0$, avec $\vec z_0=\sin\theta\,\vec y_2+\cos\theta\,\vec z_2$. Son moment cinétique en $O$ est donc
$$\vec H_2=J_{x2}\dot\theta\,\vec x_2+J_{y2}\dot\varphi\sin\theta\,\vec y_2+J_{z2}\dot\varphi\cos\theta\,\vec z_2.$$
Dans E1, $\vec z_0$ est fixe ; on dérive la projection du moment cinétique total :
$$\Gamma_1=J_{z1}\ddot\varphi+\frac{\mathrm d}{\mathrm dt}\left[(J_{y2}\sin^2\theta+J_{z2}\cos^2\theta)\dot\varphi\right].$$
Dans E2, la dérivée dans la base 2 doit être complétée par $\vec\Omega_{2/0}\times\vec H_2$. Sa projection donne
$$\Gamma_2=J_{x2}\ddot\theta+(J_{z2}-J_{y2})\sin\theta\cos\theta\,\dot\varphi^2.$$
Après substitution des couples de Q9, les équations sont
$$
\begin{aligned}
c_{\rm m1}+c_{\rm r1}
&=A_1\ddot\varphi+B_1\dot\varphi+
\frac{\mathrm d}{\mathrm dt}\left[(C_{11}\sin^2\theta+C_{12}\cos^2\theta)\dot\varphi\right],\\
c_{\rm m2}+c_{\rm r2}
&=A_2\ddot\theta+B_2\dot\theta+C_2\sin(2\theta)\dot\varphi^2.
\end{aligned}
$$

| Coefficient | Valeur | Coefficient | Valeur |
|---|---|---|---|
| $A_1$ | $\rho_1J_{z1}/k_1$ | $A_2$ | $\rho_2J_{x2}/k_2$ |
| $B_1$ | $F_1$ | $B_2$ | $F_2$ |
| $C_{11}$ | $\rho_1J_{y2}/k_1$ | $C_2$ | $\rho_2(J_{z2}-J_{y2})/(2k_2)$ |
| $C_{12}$ | $\rho_1J_{z2}/k_1$ | | |

## IV.C.4 — Identification des éléments cinétiques équivalents

### Q12
#### Solution

Pour l’azimut seul, $\theta=0$ reste fixe. Pour l’élévation seule, $\dot\varphi=0$. Il reste respectivement
$$
\begin{aligned}
c_{\rm m1}+c_{\rm r1}&=(A_1+C_{12})\ddot\varphi+B_1\dot\varphi,\\
c_{\rm m2}+c_{\rm r2}&=A_2\ddot\theta+B_2\dot\theta.
\end{aligned}
$$
Dans ces équations écrites en **couples moteurs et accélérations de liaison**, les coefficients d’inertie $J_{\mathrm{Eq}\varphi}$ et $J_{\mathrm{Eq}\theta}$ sont donc $A_1+C_{12}$ et $A_2$. En **couples de sortie**, les inerties physiques autour des pivots sont respectivement $(k_1/\rho_1)(A_1+C_{12})=J_{z1}+J_{z2}$ et $(k_2/\rho_2)A_2=J_{x2}$.

Sur les arbres moteurs, $\dot q_i=\rho_i\omega_{\rm mi}$, donc, dans la convention de la figure 12 :
$$
\begin{aligned}
J_{\mathrm{Eq}1}&=\rho_1(A_1+C_{12}),\\
J_{\mathrm{Eq}2}&=\rho_2 A_2.
\end{aligned}
$$
De même, le coefficient visqueux multipliant la **vitesse moteur** est $\rho_i B_i$.

### Q13
#### Solution

Sur le schéma du moteur (figure C du document réponse), placer :

1. après le comparateur $U_{\rm m1}-E_1$, le bloc électrique $1/(R+Lp)$ donnant $I_1$ ;
2. de $I_1$ à $C_{\rm m1}$, le gain $K_T=K$ ;
3. après la somme algébrique $C_{\rm m1}+C_{\rm r1}$, le bloc $1/(J_{\mathrm{Eq}1}p+f_{\mathrm{Eq}1})$ donnant $\Omega_{\rm m1}$, avec le frottement rapporté au moteur ;
4. en retour de $\Omega_{\rm m1}$ à $E_1$, le gain $K_E=K$, sur l’entrée négative du comparateur électrique.

Le dernier bloc à compléter entre $\Omega_{\rm m1}$ et $\Theta_{\rm m1}$ est **l’intégrateur $1/p$**. Le réducteur $\rho_1$ agit ensuite sur l’angle.

## IV.C.5 — Identification des constantes de la machine à courant continu de l’axe d’azimut en charge

### Q14
#### Solution

Les trois échelons donnent le même courant final $i_\infty\simeq0{,}2\ \mathrm A$, alors que la vitesse finale $(u_0-Ri_\infty)/K$ change. Le couple total à vaincre est donc pratiquement indépendant de la vitesse dans ces essais de même sens. Un modèle à frottement visqueux négligeable et couple sec constant convient. L’équilibre mécanique donne
$$\boxed{c_{\rm r10}\simeq-Ki_\infty\simeq-1{,}38\times10^{-3}\ \mathrm{N\,m}.}$$

### Q15
#### Solution

Posons $J=J_{\mathrm{Eq}1}$. En négligeant inductance et frottement visqueux, on a $U_{\rm m1}=RI_1+K\Omega_{\rm m1}$ et $Jp\Omega_{\rm m1}=KI_1+C_{\rm r1}$. Éliminer la vitesse donne
$$I_1(p)=\frac{JpU_{\rm m1}(p)-KC_{\rm r1}(p)}{K^2+RJp}.$$
Pour les deux échelons,
$$\boxed{I_1(p)=\frac{Ju_0-Kc_{\rm r10}/p}{K^2+RJp}.}$$
Avec $T_1=RJ/K^2$, l’inversion donne, pour $t\geq0$,
$$\boxed{i_1(t)=\frac{u_0}{R}e^{-t/T_1}-\frac{c_{\rm r10}}{K}\big(1-e^{-t/T_1}\big).}$$

### Q16
#### Solution

Sur la mesure 3, tracer l’horizontale d’ordonnée $i_\infty+(u_0/R-i_\infty)/e$, soit environ **$1{,}43\ \mathrm A$**. L’abscisse de son intersection avec la décroissance, comptée depuis l’échelon, est $T_1$. Si cette durée occupe $N$ carreaux :
$$
\begin{aligned}
T_1&=N\times25\ \mathrm{ms},\\
J_{\mathrm{Eq}1}&=\frac{K^2T_1}{R}\simeq N\times6{,}17\times10^{-7}\ \mathrm{kg\,m^2}.
\end{aligned}
$$
L’échelle de D est fournie, mais pas le tracé permettant de lire $N$ : les deux estimations numériques ne sont pas déterminées par le texte.

## IV.C.6 — Modulation de la tension électrique d’alimentation de la machine à courant continu

### Q17
#### Solution

Les neuf bits de module codent l’entier $m$ de 0 à 511 inclus. La tension moyenne vaut $(-1)^{a_9}U_0m/511$. Le gain en module est donc
$$\boxed{K_{h1}=\frac{6}{2^9-1}\simeq1{,}174\times10^{-2}\ \mathrm{V\,point^{-1}}.}$$

## IV.C.7 — Réglage du gain de l’adaptateur

### Q18
#### Solution

Le retour est mesuré avant le réducteur, donc $G_{\rm p1}=K_{c1}\Phi/\rho_1$. Le comparateur forme $\varepsilon_1=K_{\rm ad1}\Phi_c-K_{c1}\Phi/\rho_1$. Pour que l’écart soit nul à tout angle lorsque $\Phi=\Phi_c$, il faut
$$\boxed{K_{\rm ad1}=\frac{K_{c1}}{\rho_1}\simeq5{,}99\times10^4\ \mathrm{points\,rad^{-1}}.}$$
Le radian se rapporte ici à l’axe d’azimut.

## IV.C.8 — Synthèse de la loi de commande dédiée à la chaîne d’azimut

### Q19
#### Solution

Notons $b=K_{p1}K_{h1}K_{c1}$ et $J=J_{\mathrm{Eq}1}$. En remplaçant $\varepsilon_1$ par $K_{\rm ad1}(\Phi_c-\Phi)$ et en utilisant les deux transferts du moteur, on obtient
$$p(K^2+RJp)\Phi=Kb(\Phi_c-\Phi)+\rho_1 R C_{\rm r1}.$$
La division par $Kb$ donne la forme demandée avec
$$
\begin{aligned}
K_{1r}&=\frac{\rho_1 R}{Kb},\\
a_1&=\frac{K}{b},\\
a_2&=\frac{RJ}{Kb}=a_1T_1.
\end{aligned}
$$
**Pour tout $K_{p1}>0$**, les coefficients du trinôme $a_2p^2+a_1p+1$ sont strictement positifs ; ses deux racines sont à partie réelle strictement négative. **Le modèle bouclé est stable.**

### Q20
#### Solution

En soustrayant la sortie de Q19 à la consigne et en substituant la rampe et l’échelon, il vient
$$\boxed{\zeta(p)=\frac{(a_1+a_2p)\Omega_{c0}-K_{1r}c_{\rm r10}}{p(1+a_1p+a_2p^2)}.}$$

### Q21
#### Solution

Par stabilité et par le théorème de la valeur finale,
$$\zeta_\infty=a_1\Omega_{c0}-K_{1r}c_{\rm r10}.$$
La condition $|\zeta_\infty|\leq\Delta\varphi$ en régime de poursuite donne
$$\boxed{K_{p1,\min}=\frac{\left|K\Omega_{c0}-(\rho_1 R/K)c_{\rm r10}\right|}{K_{h1}K_{c1}\Delta\varphi}.}$$
Pour $\Delta\varphi=10^{-4}\ \mathrm{rad}$, $\Omega_{c0}=2{,}78\times10^{-3}\ \mathrm{rad\,s^{-1}}$ et $c_{\rm r10}=-1{,}3\times10^{-3}\ \mathrm{N\,m}$, on trouve **$K_{p1,\min}\simeq5{,}38$**, sans unité.

### Q22
#### Solution

Pour $K_{p1}=1$, la boucle ouverte est
$$L_0(p)=\frac{g_0}{p(1+T_1p)},\qquad g_0=\frac{K_{h1}K_{c1}}{K}.$$
Sur E, tracer la verticale $\omega_1$ et repérer la phase sur le trait continu. Elle vaut $-90^\circ-\arctan(\omega_1T_1)$, soit presque $-180^\circ$ puisque $T_1\gg50\ \mathrm{\mu s}=1/\omega_1$. Pour obtenir une marge de $45^\circ$, il faudrait $-135^\circ$ au passage à $0\ \mathrm{dB}$. Un gain proportionnel translate le module mais ne modifie pas la phase. **Il ne peut pas réaliser simultanément la coupure et la marge imposées.**

### Q23
#### Solution

La phase à apporter est la différence entre $-135^\circ$ et la phase de $L_0$ :
$$\varphi_m=\arctan(\omega_1T_1)-45^\circ\simeq45^\circ.$$
Le maximum d’avance étant placé à $\omega_1$,
$$
\begin{aligned}
a&=\frac{1+\sin\varphi_m}{1-\sin\varphi_m}\simeq5{,}83,\\
T_d&=\frac{1}{\omega_1\sqrt a}\simeq2{,}07\times10^{-5}\ \mathrm s.
\end{aligned}
$$

### Q24
#### Solution

Sur E, relever l’ordonnée $G_*$ en dB de la **courbe pointillée** à $\omega_1$. La translation à imposer est $-G_*$, d’où **$K_{p1}=10^{-G_*/20}$**. À la pulsation du maximum d’avance, le réseau de gain statique unité a un module $\sqrt a$ ; analytiquement,
$$\boxed{K_{p1}=\frac{\omega_1\sqrt{1+(\omega_1T_1)^2}}{g_0\sqrt a}.}$$
Avec $g_0\simeq138\ \mathrm{s^{-1}}$, cela donne $K_{p1}\simeq1{,}20\times10^6(T_1/\mathrm s)$ dans l’approximation de Q23. Ni l’ordonnée $G_*$ ni la valeur expérimentale de $T_1$ ne sont lisibles ; il manque une de ces lectures pour chiffrer le gain.

### Q25
#### Solution

À 500 m, l’écart transversal est pratiquement $500|\varphi_c-\varphi|$ en mètres. Les deux vérifications sont distinctes :

- **Suivi (1.2.2)** : l’erreur doit rester sous $10^{-4}\ \mathrm{rad}$, soit $50\ \mathrm{mm}$, pendant la rampe. En régime de rampe établi, le réseau d’avance a le même effet statique que $K_{p1}$. Le gain de Q24 est supérieur à $\omega_1/(g_0\sqrt a)\simeq60$, donc au minimum $5{,}38$ de Q21.
- **Recentrage (1.2.1)** : après $T_{\rm op}=2\ \mathrm s$, la sortie doit entrer et rester à moins de $100\ \mathrm{\mu m}/(500\ \mathrm m)=2\times10^{-7}\ \mathrm{rad}$ du plateau, en moins de $1\ \mathrm s$. C’est **une graduation verticale** de la figure 14 de chaque côté de la consigne. Il faut lire le dernier franchissement de cette bande et retrancher $2\ \mathrm s$.

Ces deux tests, s’ils sont satisfaits sur la réponse temporelle, valident le suivi puis la disponibilité de la mesure dans le modèle. Le zoom transmis donne les échelles mais pas les courbes : il ne permet pas de certifier une valeur de l’écart transitoire ni du délai de recentrage.

## IV.D — Conclusion et perspectives de l’étude

### Q26
#### Solution

Tester la station corrigée avec un prisme mobile. Mesurer l’écart au centre, le temps de recentrage et l’incertitude sur les coordonnées. Comparer ces résultats à la simulation et au cahier des charges pour quantifier les écarts simulation–laboratoire et laboratoire–commanditaire.

## Bilan

La lecture sur mire ne satisfait pas l’exigence de dénivelé. Le coin de cube assure le retour du faisceau et la réduction mécanique concilie vitesse d’azimut et finesse du codage. Dans le modèle, le gain statique fixe l’erreur de poursuite ; l’avance de phase répond à une autre contrainte, la marge à la coupure. La validation métrologique de la station complète exige des essais.
