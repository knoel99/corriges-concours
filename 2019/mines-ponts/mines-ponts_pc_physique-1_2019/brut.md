# Mines-Ponts PC — Physique 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure trois heures, sans calculatrice. La partie I étudie la cavitation de la sève, puis la mesure de la conductance hydraulique d'une branche en rotation. La partie II compare les conditions de basculement d'un arbre mort et de déracinement d'un arbre vivant. Les lectures expérimentales des figures 3 et 5 sont distinguées des résultats calculables à partir du texte.

## Partie I — Physique du cavitron

### I.A — Pressions négatives

### Q1
#### Solution

L'équilibre hydrostatique donne $\mathrm dp/\mathrm dz=-\rho_e g$. Puisque $p(0)=p_0$,

$$\boxed{p(z)=p_0-\rho_e gz}$$

La pression s'annule à l'altitude

$$\boxed{z_m=\frac{p_0}{\rho_e g}=10\ \mathrm m}$$

Elle est négative au-delà. Cette hauteur est inférieure à celle de nombreux arbres : dans le modèle d'une colonne continue, une partie de la sève est donc **en traction**, et non simplement à une pression inférieure à la pression atmosphérique.

### Q2
#### Solution

Le piston de masse nulle subit la traction $F\hat u_z$ et la force de l'eau $pS\hat u_z$. La pression extérieure est négligée. L'équilibre impose $F+pS=0$, d'où

$$\boxed{p=-\frac FS<0}$$

### Q3
#### Solution

La normale sortante de la bulle est $\hat u_r$. L'eau exerce sur son interface la force surfacique $-p\hat u_r$. Pour un déplacement $\mathrm dr\,\hat u_r$,

$$\boxed{\delta W_p=-4\pi p r^2\,\mathrm dr=-p\,\mathrm dV_b}$$

À pression constante, $\mathrm dE_{p,\mathrm{press}}=-\delta W_p$. En prenant la référence à $r=0$,

$$\boxed{E_{p,\mathrm{press}}(r)=\frac{4\pi}{3}pr^3}$$

### Q4
#### Solution

En ajoutant l'énergie de surface avec la même référence, on obtient le polynôme

$$\boxed{E_p(r)=\frac{4\pi}{3}pr^3+4\pi\gamma_e r^2}$$

Sa dérivée est $4\pi r(pr+2\gamma_e)$. Pour $p<0$, elle passe du signe positif au signe négatif au rayon critique. Il vient

$$\boxed{r_c=-\frac{2\gamma_e}{p}=7\times10^{-8}\ \mathrm m}$$

$$\boxed{E_a=\frac{4\pi}{3}\gamma_e r_c^2=\frac{16\pi\gamma_e^3}{3p^2}\simeq1{,}4\times10^{-15}\ \mathrm J}$$

En posant $r=r_c x$, on trouve

$$\boxed{\epsilon(x)=3x^2-2x^3}$$

La courbe part de $(0,0)$ à tangente horizontale, croît jusqu'au maximum $(1,1)$, puis décroît en passant par $(3/2,0)$ jusqu'à $(2,-4)$. Son point d'inflexion est $(1/2,1/2)$.

```text
 ε
 1 │        ╭──●──╮
   │    ╭───╯     ╰╮
 0 ●────╯───────────●─────→ x
   │                 ╲
   │                  ╲
   │                   ╲
−4 │                    ●
   0           1   3/2  2
```

### Q5
#### Solution

Près de $r=0$, le terme dominant $4\pi\gamma_e r^2$ est positif : le liquide sans bulle est un minimum local d'énergie. Pourtant, à la borne $r_b=2r_c$, on a $E_p(r_b)=-4E_a<0$. L'état sans bulle est **métastable**.

Il faut fournir au moins l'énergie de barrière **$E_a$** et dépasser le sommet $r_c$. La croissance fait alors décroître l'énergie jusqu'à l'état à **grande bulle**, de rayon limite $r_b$. Si le domaine est pris strictement ouvert en $r_b$, le modèle prédit la croissance vers cette borne, non l'équilibre au-delà.

À $-2{,}0\ \mathrm{MPa}$, la barrière est très supérieure à l'énergie d'agitation thermique $k_BT$ à température ordinaire, de l'ordre de quelques $10^{-21}\ \mathrm J$. Une nucléation homogène par simple fluctuation thermique est donc très improbable ; un germe préexistant ou une perturbation extérieure change la conclusion.

### I.B — Conductance hydraulique

### Q6
#### Solution

Pour l'eau incompressible, $\operatorname{div}\vec v=0$. Comme la vitesse n'a qu'une composante axiale, sa divergence vaut $\partial v/\partial x$. Ainsi

$$\boxed{\vec v=v(r)\hat u_x}$$

### Q7
#### Solution

Une couche extérieure plus lente freine le cylindre intérieur : si $v'(r)<0$, la force est dirigée vers $-\hat u_x$. Il faut donc **$\epsilon=+1$**. En intégrant sur la surface latérale,

$$\vec F_\eta=2\pi r\,\mathrm dx\,\eta_e v'(r)\hat u_x$$

Chaque particule garde son rayon et sa vitesse, indépendante de $x$ et de $t$. La quantité de mouvement du système matériel est constante. La somme des forces axiales est donc nulle :

$$-\pi r^2\frac{\mathrm dp}{\mathrm dx}\,\mathrm dx+2\pi r\eta_e v'(r)\,\mathrm dx=0$$

$$\boxed{\frac{\mathrm dp}{\mathrm dx}=\frac{2\eta_e}{r}\frac{\mathrm dv}{\mathrm dr}}$$

Le membre de gauche ne dépend que de $x$, celui de droite que de $r$ : leur valeur commune est constante. Les conditions aux deux extrémités donnent

$$\boxed{p(x)=p_1+\frac{p_2-p_1}{2R}(x+R)}$$

### Q8
#### Solution

On a $v'(r)=r(p_2-p_1)/(4\eta_e R)$. En intégrant avec l'adhérence $v(a)=0$, on obtient

$$\boxed{v(r)=\frac{p_1-p_2}{8\eta_e R}(a^2-r^2)}$$

L'intégration sur les couronnes de section $2\pi r\,\mathrm dr$ donne

$$D_V=\int_0^a v(r)\,2\pi r\,\mathrm dr=\frac{\pi a^4}{16\eta_e R}(p_1-p_2)$$

$$\boxed{G_H=\frac{\pi a^4}{16\eta_e R}}$$

### Q9
#### Solution

La vitesse moyenne sur la section est

$$\boxed{\bar v=\frac{D_V}{\pi a^2}=\frac{a^2(p_1-p_2)}{16\eta_e R}}$$

On peut écrire $v(r)=2\bar v(1-r^2/a^2)$, d'où $v'(a)=-4\bar v/a$. La force de viscosité à la paroi est donc

$$\boxed{\mathrm d\vec F=2\pi a\,\mathrm dx\,\eta_e v'(a)\hat u_x=-8\pi\eta_e\bar v\,\mathrm dx\,\hat u_x}$$

### Q10
#### Solution

Avec $a=2\times10^{-5}\ \mathrm m$ et $p_1-p_2=10^5\ \mathrm{Pa}$, l'expression de Q9 donne

$$\boxed{\bar v\simeq6{,}3\times10^{-3}\ \mathrm{m\,s^{-1}}}$$

En prenant le diamètre comme longueur caractéristique du tuyau,

$$\boxed{\mathrm{Re}=\frac{\rho_e\bar v(2a)}{\eta_e}=0{,}25}$$

Ce nombre est très inférieur au seuil de transition en conduite : **l'écoulement est laminaire**.

### I.C — Le cavitron

### Q11
#### Solution

Soit $I$ le projeté de la particule $M$ sur l'axe de rotation. La rotation est uniforme autour d'un axe fixe. La force d'inertie d'entraînement par unité de volume est centrifuge :

$$\boxed{\vec f_{\mathrm{ie}}=\rho_e\omega^2\overrightarrow{IM}}$$

Sur l'axe du canal, $\overrightarrow{IM}=x\hat u_x$. Pour $\vec v=v\hat u_x$ dans le référentiel de la branche, la force volumique de Coriolis est

$$\boxed{\vec f_{\mathrm{ic}}=-2\rho_e(\omega\hat u_z)\wedge(v\hat u_x)=-2\rho_e\omega v\hat u_y}$$

Vue de dessus, $+\hat u_x$ vers la droite, $+\hat u_y$ vers le haut, pour $v>0$ :

```text
 f_ie ← A ───────── O ───────── B → f_ie
        ↓                       ↓
       f_ic                    f_ic
       x < 0                   x > 0
```

### Q12
#### Solution

Dans le modèle de tranche à vitesse uniforme, l'accélération relative est nulle. La force de Coriolis n'a pas de composante axiale. En divisant le bilan axial par $\pi a^2\,\mathrm dx$, il reste

$$\frac{\mathrm dp}{\mathrm dx}=\rho_e\omega^2 x-\frac{8\eta_e\bar v}{a^2}$$

L'intégration depuis $R$, où la pression vaut $p_2$, donne

$$\boxed{p(x>0)=p_2-\frac{\rho_e\omega^2}{2}(R^2-x^2)-\frac{8\eta_e\bar v}{a^2}(x-R)}$$

### Q13
#### Solution

Les deux expressions de $p$ donnent en $0$ la même pression :

$$p_2-\frac{\rho_e\omega^2R^2}{2}+\frac{8\eta_e\bar v R}{a^2}
=p_1-\frac{\rho_e\omega^2R^2}{2}-\frac{8\eta_e\bar v R}{a^2}$$

Par différence, puis en prenant la moyenne des deux expressions,

$$\boxed{\bar v=\frac{a^2(p_1-p_2)}{16\eta_e R}}$$

$$\boxed{p(0)=\frac{p_1+p_2}{2}-\frac{\rho_e\omega^2R^2}{2}}$$

La rotation abaisse la pression centrale, mais **la conductance du canal rempli d'eau reste $\pi a^4/(16\eta_e R)$**, puisque $D_V=\pi a^2\bar v$.

### Q14
#### Solution

Dans chaque réservoir en équilibre relatif, $\mathrm dp/\mathrm dx=\rho_e\omega^2x$. En partant des surfaces libres à $p_0$ et en intégrant jusqu'aux extrémités correspondantes,

$$\boxed{p_1=p_0+\frac{\rho_e\omega^2}{2}\big[R^2-(L-d)^2\big]}$$

$$\boxed{p_2=p_0+\frac{\rho_e\omega^2}{2}(R^2-L^2)}$$

La différence vaut donc

$$\boxed{p_1-p_2=\rho_e\omega^2\left(Ld-\frac{d^2}{2}\right)\simeq\rho_e\omega^2Ld}$$

### Q15
#### Solution

Soit $\Delta p_{50}$ l'abscisse à l'intersection de la courbe de la figure 3 et de l'horizontale $\delta G=0{,}50$. Par définition de $\Delta p$ et d'après Q14,

$$\boxed{\omega_{50}=\sqrt{\frac{|\Delta p_{50}|}{\rho_e L^2}}}$$

$$\boxed{(p_1-p_2)_{50}\simeq\frac dL|\Delta p_{50}|}$$

En notant $q=|\Delta p_{50}|/(1\ \mathrm{MPa})$, les valeurs correspondantes sont $1{,}1\times10^2\sqrt q\ \mathrm{rad\,s^{-1}}$ et $3{,}3\times10^4 q\ \mathrm{Pa}$. **Le tracé manque dans l'extraction : $q$ n'y est pas lisible.**

Les bulles peuvent interrompre la colonne d'eau dans certains canaux. Le nombre de voies conductrices en parallèle diminue, donc le débit à différence de pression donnée diminue.

## Partie II — Chute d'arbres

### II.A — Chute d'un arbre mort

### Q16
#### Solution

On compte $x$ positivement de $O$ vers $B$. Le câble tire le bûcheron vers l'arbre et vers le haut. L'équilibre du bûcheron donne

$$\begin{aligned}
T_2&=F\cos\alpha,\\
N_2&=mg-F\sin\alpha.
\end{aligned}$$

L'adhérence est possible jusqu'à $T_2=fN_2$, d'où

$$\boxed{F_{\max}=\frac{fmg}{\cos\alpha+f\sin\alpha}}$$

### Q17
#### Solution

L'arbre subit en $C$ la force opposée à celle que le câble exerce en $B$. Le bilan des forces donne

$$\begin{aligned}
T_1&=-F\cos\alpha,\\
N_1&=Mg+F\sin\alpha.
\end{aligned}$$

Comme $M>m$, on a $N_1>N_2$. Pour $F\le F_{\max}$, il vient $|T_1|=|T_2|\le fN_2<fN_1$ : **l'arbre ne glisse pas en $O$**.

### Q18
#### Solution

Le centre de masse $G$ est à l'abscisse $-a$ par rapport à l'arête de pivot. Le poids tend à ramener l'arbre vers sa base d'appui. Son moment algébrique est

$$\boxed{\Gamma_g=\big(\overrightarrow{OG}\wedge(-Mg\hat u_z)\big)\cdot\hat u_y=-Mga}$$

### Q19
#### Solution

Au seuil du basculement, la réaction en $O$ a un moment nul par rapport à l'axe de pivot. Le moment moteur doit compenser le moment du poids :

$$\boxed{\Gamma_{B,\min}=Mga}$$

Une valeur strictement supérieure donne une accélération angulaire positive à partir du repos.

### Q20
#### Solution

Initialement, $OC=\ell\sin\alpha$ et seule la composante horizontale $F\cos\alpha$ du câble a un moment par rapport au pivot. Ainsi,

$$\Gamma_B=\frac{F\ell}{2}\sin(2\alpha)$$

À $F$ et $\ell$ fixés, le moment s'annule aux deux angles limites $0$ et $\pi/2$ et admet son maximum à **$\alpha_m=\pi/4$**, si la hauteur d'attache correspondante est accessible.

### Q21
#### Solution

En substituant $F_{\max}$ à $F$ dans $\Gamma_B=F\ell\sin\alpha\cos\alpha$, on trouve

$$\boxed{\Gamma_B=\frac{mg\ell}{\phi(\alpha)}}$$

$$\phi(\alpha)=\frac{1}{f\sin\alpha}+\frac{1}{\cos\alpha}$$

La fonction $\phi$ diverge aux deux extrémités de $]0,\pi/2[$ et sa dérivée s'annule lorsque

$$-\frac{\cos\alpha}{f\sin^2\alpha}+\frac{\sin\alpha}{\cos^2\alpha}=0$$

L'unique minimum est caractérisé par $f\tan^3\alpha_m=1$. Ainsi,

$$\boxed{\alpha_m=\arctan(f^{-1/3})}$$

Pour $f=1$, on retrouve $\alpha_m=\pi/4$.

### Q22
#### Solution

À l'optimum pour $f=1$, la traction limite vaut

$$\boxed{F_{\max}=\frac{mg}{\sqrt 2}\simeq7{,}1\times10^2\ \mathrm N}$$

Comme $\phi(\pi/4)=2\sqrt 2$, l'égalité $\Gamma_B=Mga$ donne la longueur minimale

$$\boxed{\ell_{\min}=2\sqrt 2\,\frac{M}{m}a\simeq14\ \mathrm m}$$

La hauteur d'attache vaut alors $10\ \mathrm m$, compatible avec $H=20\ \mathrm m$. La corde est longue et la traction représente une fraction importante du poids du bûcheron.

### Q23
#### Solution

Dans la coupe ci-dessous, $K$ est le sommet de l'arête passant par $O$ et $C$, $D$ le milieu de $OK$. On a $OK=H$ et $DG=a$, perpendiculairement à $OK$ vers l'intérieur du tronc.

```text
z
↑           K
│          ╱
│     G   ╱
│      ╲ ╱
│       D
│      ╱
│     ╱  (OC)
│    ╱
│ θ ╱
│  ╱
│ ╱
O───────────────→ x
```

La cote de $D$ vaut $(H/2)\cos\theta$ et $G$ est plus haut que $D$ de $a\sin\theta$. À une constante près,

$$\boxed{E_p(\theta)=Mg\left(\frac H2\cos\theta+a\sin\theta\right)}$$

Cette énergie est maximale lorsque $a\cos\theta-(H/2)\sin\theta=0$. L'angle seuil est

$$\boxed{\theta_s=\arctan\!\left(\frac{2a}{H}\right)\simeq2{,}9^\circ}$$

Passé cet angle, le poids entraîne la chute sans aide du câble. Au seuil exact, le centre de masse est à la verticale du pivot : l'équilibre au repos est instable.

### II.B — Chute d'un arbre vivant sous l'effet du vent

### Q24
#### Solution

On peut prendre pour un vent violent $U\sim30\ \mathrm{m\,s^{-1}}$. Le nombre de Reynolds basé sur la largeur du tronc est alors

$$\mathrm{Re}=\frac{\rho_a U(2a)}{\eta_a}\sim1{,}5\times10^6$$

À ce grand Reynolds, on retient une traînée de pression d'échelle $\rho_a U^2$, appliquée à la surface frontale $2a\,\mathrm dz$. En englobant le facteur numérique dans $C_x$,

$$\boxed{\mathrm d\vec F_v=2a C_x\rho_a U^2\,\mathrm dz\,\hat u_x}$$

### Q25
#### Solution

Le bras de levier d'une force horizontale appliquée à la cote $z$ est $z$, et son moment est positif suivant $\hat u_y$. Ainsi,

$$\boxed{\Gamma_v=\int_0^H z\,2a C_x\rho_a U^2\,\mathrm dz=a C_x\rho_a H^2 U^2}$$

### Q26
#### Solution

Pour un tronc mince en gardant une traînée horizontale proportionnelle à la surface frontale, l'élément de longueur $\mathrm ds$ présente une hauteur $\cos\theta\,\mathrm ds$ au vent. Son bras de levier vaut $s\cos\theta$. Par rapport à l'arbre vertical, ces deux projections donnent

$$\boxed{\Gamma_v(\theta)=\Gamma_v(0)\cos^2\theta,\qquad n=2}$$

### Q27
#### Solution

La limite $\Gamma_r(0^+)=\Gamma_0$ impose **$\beta=1$**. En posant $u=\theta/\theta_c$, le facteur $h(u)=1+4u-5u^2$ s'annule en $u=1$ : $\theta_c$ est l'abscisse du retour du moment résistant à zéro après le minimum.

Comme $\Gamma_0<0$, le minimum de $\Gamma_r$ correspond au maximum de $h$, donné par $h'(u)=4-10u=0$. Ainsi,

$$\boxed{\theta_m=\frac25\theta_c}$$

$$\boxed{\Gamma_m=\frac95\Gamma_0}$$

Il faut comparer les rapports mesurés à $0{,}40$ et $1{,}8$, en tenant compte de la taille des carrés. **Les points de la figure 5 ne sont pas lisibles dans l'extraction** : ni la valeur expérimentale de $\theta_c$ ni cette vérification numérique ne peuvent en être tirées.

### Q28
#### Solution

Pour $0<u\le1$, le moment total vaut $|\Gamma_0|[p-h(u)]$. On coupe donc la courbe de $h$ par l'horizontale de hauteur $p$. La courbe monte de $1$ à $9/5$ puis redescend à $0$.

**À la verticale**, pour $0\le p\le1$, le moment total est négatif immédiatement à droite de zéro : il s'oppose au départ. Dans l'interprétation physique du saut comme seuil de résistance, la verticale peut rester bloquée et elle est stable du côté $\theta\ge0$. Pour $p>1$, le moment est moteur dès le départ : pas de blocage. Strictement, avec la seule valeur ponctuelle $\Gamma_r(0)=0$, l'égalité des moments en $0$ n'a lieu que pour $p=0$ ; le blocage pour $0<p\le1$ suppose une résistance statique au niveau du saut.

**Hors de la verticale**, sur la branche montante de $h$ le moment est de rappel ; sur la branche descendante il est déstabilisant.

| Vent | Équilibres pour $0<\theta\le\theta_c$ |
|---|---|
| $0<p\le1$ | Un équilibre sur la branche descendante, instable. |
| $1<p<9/5$ | Deux équilibres : le premier stable, le second instable. |
| $p=9/5$ | Contact tangent en $u=2/5$ ; pas de rappel à droite, équilibre non stable. |
| $p>9/5$ | Aucun équilibre. |

Au-delà de $\theta_c$, il n'y a pas d'équilibre pour $p>0$. Sans vent, $\theta_c$ est instable du côté des angles inférieurs et les positions déjà déracinées sont indifférentes au repos.

L'existence d'un équilibre stable **ne garantit pas l'arrêt de l'arbre** : parti de la verticale, il peut le franchir avec de l'énergie cinétique et dépasser l'équilibre instable.

### Q29
#### Solution

Le travail du moment total entre $0$ et $\theta$ donne, angles en radians et pour $\theta\le\theta_c$,

$$\frac12J\dot\theta^2=|\Gamma_0|\int_0^\theta\left[p-1-4\frac{s}{\theta_c}+5\frac{s^2}{\theta_c^2}\right]\mathrm ds
=|\Gamma_0|\theta P(u)$$

$$\boxed{P(u)=p-1-2u+\frac53u^2}$$

Pour atteindre $u=1$, il faut traverser toutes les valeurs intermédiaires avec une énergie cinétique non négative. Or

$$P(u)=\frac53\left(u-\frac35\right)^2+p-\frac85$$

Le minimum est intérieur au trajet. Pour $p<8/5$, le passage est impossible ; pour $p>8/5$, l'arbre démarre et sa vitesse ne s'annule plus avant le déracinement. Ainsi le seuil est

$$\boxed{p_c=\frac85}$$

À l'égalité, la racine double en $3/5$ donne $\dot\theta$ proportionnelle à $|u-3/5|$ au voisinage de cette position : elle n'est approchée qu'en temps infini. Le déracinement en temps fini exige donc **$p>p_c$**.

D'après Q25, avec $C_x=0{,}5$,

$$\boxed{U_c=\sqrt{\frac{8|\Gamma_0|}{5a C_x\rho_a H^2}}}$$

Les données fournies conduisent à $U_c=4{,}0\sqrt{|\Gamma_0|/(10^3\ \mathrm{N\,m})}\ \mathrm{m\,s^{-1}}$. Il manque la lecture de $|\Gamma_0|$ sur la figure 5 pour chiffrer cette vitesse.

### Q30
#### Solution

Pour $p=4/3$, le trinôme devient

$$P(u)=\frac13(1-u)(1-5u)$$

L'arbre démarre en $u=0$ et s'arrête d'abord en $u=1/5$, où le moment total est négatif. L'intervalle $1/5<u<1$ est interdit par le signe de l'énergie cinétique. Dans le modèle sans dissipation, les bornes du mouvement sont donc

$$\boxed{0\le\theta\le\frac{\theta_c}{5}}$$

Dans l'arbre réel, des frottements internes et des déformations irréversibles du système sol-racines dissipent de l'énergie. Les oscillations s'amortissent. Si la loi statique des moments reste celle du modèle, la position finale est l'équilibre stable $h(u_\infty)=4/3$, soit

$$\boxed{\theta_\infty=\frac{2-\sqrt{7/3}}5\,\theta_c}$$

## Bilan

Dans le cavitron, la rotation peut abaisser la pression jusqu'à favoriser la cavitation sans modifier directement la conductance d'un canal liquide intact. Pour l'arbre, le seuil de basculement quasi-statique se calcule par un bilan de moments, tandis que le seuil de déracinement sous un vent brusquement appliqué dépend du **travail** des moments sur tout le trajet.
