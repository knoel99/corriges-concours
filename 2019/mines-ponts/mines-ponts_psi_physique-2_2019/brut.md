# Mines-Ponts PSI — Physique 2 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve « Physique des arbres » comporte 30 questions, à traiter en quatre heures sans calculatrice. La partie I explique comment un cavitron met la sève sous tension et permet de détecter la formation de bulles. La partie II étudie deux seuils de chute : le basculement d'un arbre mort tiré par un câble et le déracinement d'un arbre vivant soumis au vent.

## Partie I — Physique du cavitron

### I.A. — Pressions négatives

### Q1
#### Solution

L'équilibre d'une tranche horizontale d'eau impose $\mathrm dp/\mathrm dz=-\rho_e g$. La condition $p(0)=p_0$ donne

$$\boxed{p(z)=p_0-\rho_e gz}$$

La pression s'annule à l'altitude $z_m=p_0/(\rho_e g)$, soit **$z_m=10\,\mathrm m$**. Au-dessus, elle est négative. Des arbres dépassent largement cette hauteur : dans ce modèle de colonne continue, la sève doit donc supporter une traction.

### Q2
#### Solution

Les forces axiales sur le piston sans masse sont la traction $F\hat u_z$ et l'action de l'eau $pS\hat u_z$. En l'absence de pression atmosphérique, leur somme est nulle :

$$\boxed{p=-\frac FS<0}$$

### Q3
#### Solution

Notons $V_b=4\pi r^3/3$ le volume de la bulle. La pression extérieure travaille sur le système « bulle et interface » :

$$\boxed{\delta W_p=-p\,\mathrm dV_b=-4\pi p r^2\,\mathrm dr}$$

À force imposée, $p$ est constante. L'énergie potentielle vérifie $\mathrm dE_{p,\mathrm{press}}=-\delta W_p$. Avec l'origine en $r=0$ :

$$\boxed{E_{p,\mathrm{press}}(r)=\frac{4\pi}{3}p r^3}$$

### Q4
#### Solution

L'aire créée est $4\pi r^2$. Le polynôme demandé est donc

$$\boxed{E_p(r)=4\pi\gamma_e r^2+\frac{4\pi}{3}p r^3}$$

Sa dérivée $4\pi r(2\gamma_e+pr)$ passe de positive à négative en $r_c$ puisque $p<0$. Le maximum et sa hauteur sont

$$\boxed{r_c=-\frac{2\gamma_e}{p}}$$

$$\boxed{E_a=\frac{4\pi}{3}\gamma_e r_c^2=\frac{16\pi\gamma_e^3}{3p^2}}$$

Pour $p=-2{,}0\,\mathrm{MPa}$, on obtient **$r_c=7{,}0\times10^{-8}\,\mathrm m$** et **$E_a\simeq1{,}4\times10^{-15}\,\mathrm J$**. En posant $r=xr_c$ :

$$\boxed{\epsilon(x)=3x^2-2x^3}$$

Tracé schématique : les tangentes sont horizontales en $0$ et en $1$ ; après son maximum, la courbe recoupe l'axe en $3/2$.

```text
 ε
 1 │              ╭───●───╮
   │        ╭─────╯       ╰──╮
 0 ●────────╯─────────────────●─────────→ x
   │                           ╲
   │                             ╲
   │                               ╲
−4 │                                 ●
   0                  1       3/2    2
```

### Q5
#### Solution

Pour $r$ petit et positif, $E_p(r)>E_p(0)$ : l'état sans bulle est un minimum local. Toutefois, $E_p(2r_c)=-4E_a<0$. L'état sans bulle est donc **métastable**. Il faut fournir **l'énergie d'activation $E_a$** et franchir $r_c$ ; au-delà, la croissance de la bulle abaisse l'énergie. L'état favorisé est celui avec une bulle développée, de rayon $r_b$ si l'on prend cette borne pour rayon final. Il n'y a pas de second minimum intérieur dans le modèle strict $r<r_b$.

À $-2{,}0\,\mathrm{MPa}$, la barrière est très grande devant l'énergie thermique usuelle $k_BT$ à température ambiante, de l'ordre de $4\times10^{-21}\,\mathrm J$. **Une nucléation homogène par agitation thermique est très improbable** ; une perturbation suffisante ou un germe préexistant peut en revanche permettre la cavitation.

### I.B. — Conductance hydraulique

### Q6
#### Solution

L'incompressibilité impose $\operatorname{div}\vec v=0$. Pour le champ purement axial donné, cette divergence se réduit à $\partial v/\partial x$. Ainsi **$v=v(r)$**.

### Q7
#### Solution

La viscosité tend à réduire les différences de vitesse. Si la couche extérieure est plus lente, elle freine le fluide intérieur et $\partial v/\partial r<0$ : il faut **$\epsilon=+1$**. Les contributions visqueuses des faces d'extrémité se compensent ; la résultante vaut

$$\vec F_\eta=2\pi r\,\mathrm dx\,\eta_e v'(r)\hat u_x$$

Chaque particule conserve son rayon et sa vitesse au cours du mouvement. La quantité de mouvement du système matériel est donc constante. La résultante axiale des pressions étant $-\pi r^2p'(x)\,\mathrm dx\,\hat u_x$, le bilan donne

$$\boxed{\frac{\mathrm dp}{\mathrm dx}=\frac{2\eta_e}{r}\frac{\mathrm dv}{\mathrm dr}}$$

Les deux membres dépendent de variables indépendantes : ils sont constants. En imposant les deux pressions de bord :

$$\boxed{p(x)=\frac{p_1+p_2}{2}+\frac{p_2-p_1}{2R}x}$$

### Q8
#### Solution

On intègre $v'(r)=r(p_2-p_1)/(4\eta_e R)$ avec l'adhérence à la paroi, $v(a)=0$ :

$$\boxed{v(r)=\frac{p_1-p_2}{8\eta_e R}(a^2-r^2)}$$

En intégrant la vitesse sur les couronnes d'aire $2\pi r\,\mathrm dr$, on obtient $D_V=\pi a^4(p_1-p_2)/(16\eta_e R)$. D'où

$$\boxed{G_H=\frac{\pi a^4}{16\eta_e R}}$$

### Q9
#### Solution

Par division du débit par la section :

$$\boxed{\bar v=\frac{a^2(p_1-p_2)}{16\eta_e R}}$$

Le profil précédent donne $v'(a)=-4\bar v/a$. La force visqueuse sur la tranche entière est donc

$$\boxed{\mathrm d\vec F=2\pi a\,\mathrm dx\,\eta_e v'(a)\hat u_x=-8\pi\eta_e\bar v\,\mathrm dx\,\hat u_x}$$

### Q10
#### Solution

Avec $a=2\times10^{-5}\,\mathrm m$, la formule de Q9 fournit **$\bar v\simeq6{,}3\times10^{-3}\,\mathrm{m\,s^{-1}}$**. Le nombre de Reynolds fondé sur le diamètre hydraulique vaut

$$\boxed{\mathrm{Re}=\frac{\rho_e\bar v(2a)}{\eta_e}=0{,}25}$$

Cette valeur est très inférieure au seuil de transition en conduite : **l'écoulement est laminaire**.

### I.C. — Le cavitron

### Q11
#### Solution

Les deux expressions sont une masse volumique multipliée par une accélération : $\omega^2x$ et $\omega v$ ont pour unité $\mathrm{m\,s^{-2}}$. L'unité des forces volumiques est bien $\mathrm{N\,m^{-3}}$.

Pour $\vec\omega=\omega\hat u_z$ et $v>0$, la force centrifuge pointe à l'opposé de l'axe, tandis que la force de Coriolis pointe vers $-\hat u_y$ aux deux abscisses. Vue de dessus, avec $+\hat u_y$ vers le haut :

```text
               −X           O           +X
 centrifuge  ←  ●                       ●  →  centrifuge     x →
                ↓                       ↓
             Coriolis                Coriolis
```

La tendance à se déporter vers l'extérieur dans le référentiel d'une voiture en virage illustre la force centrifuge.

### Q12
#### Solution

La projection axiale de la force de Coriolis est nulle. Dans le référentiel tournant, le bilan axial stationnaire d'une tranche de section $\pi a^2$ donne, après division par son volume,

$$0=-p'(x)+\rho_e\omega^2x-\frac{8\eta_e\bar v}{a^2}$$

Pour $x>0$, l'intégration à partir de $R$, où $p=p_2$, conduit à

$$\boxed{p(x)=p_2-\frac{\rho_e\omega^2}{2}(R^2-x^2)-\frac{8\eta_e\bar v}{a^2}(x-R)}$$

### Q13
#### Solution

Les limites de pression à gauche et à droite de zéro sont égales. Leur demi-somme fournit la pression et leur différence fournit la vitesse :

$$\boxed{p(0)=\frac{p_1+p_2}{2}-\frac{\rho_e\omega^2R^2}{2}}$$

$$\boxed{\bar v=\frac{a^2(p_1-p_2)}{16\eta_e R}}$$

Le débit est $\pi a^2\bar v$. On retrouve **$G_H=\pi a^4/(16\eta_e R)$**, indépendant de $\omega$ tant que le canal reste liquide et intact. Le rayon $a$ intervient nécessairement dans la vitesse.

### Q14
#### Solution

Dans chaque réservoir, le quasi-équilibre donne $p'(x)=\rho_e\omega^2x$. On intègre depuis la surface libre correspondante, à pression $p_0$ :

$$\boxed{p_1=p_0+\frac{\rho_e\omega^2}{2}\big[R^2-(L-d)^2\big]}$$

$$\boxed{p_2=p_0+\frac{\rho_e\omega^2}{2}(R^2-L^2)}$$

Ainsi $p_1-p_2=\rho_e\omega^2(Ld-d^2/2)$. Au premier ordre en $d/L$ :

$$\boxed{p_1-p_2\simeq\rho_e\omega^2Ld}$$

### Q15
#### Solution

Soit $\Delta p_{50}<0$ l'abscisse de l'intersection de la courbe de la figure 3 avec l'horizontale $\delta G=50\,\%$. Alors

$$\boxed{\omega_{50}=\sqrt{\frac{|\Delta p_{50}|}{\rho_e L^2}}}$$

$$\boxed{p_1-p_2\simeq\frac dL|\Delta p_{50}|}$$

Si $s=|\Delta p_{50}|/(1\,\mathrm{MPa})$, les données donnent $\omega_{50}\simeq1{,}1\times10^2\sqrt{s}\,\mathrm{rad\,s^{-1}}$ et $p_1-p_2\simeq3{,}3\times10^4 s\,\mathrm{Pa}$. **La courbe n'est pas lisible dans l'extraction : la valeur de $s$ manque.** Des bulles obstruent des canaux conducteurs ; le débit à différence de pression donnée diminue.

## Partie II — Chute d'arbres

### II.A. — Chute d'un arbre mort

### Q16
#### Solution

On prend $\hat u_x$ horizontal de $O$ vers $B$. Le câble tire le bûcheron vers $C$, donc vers l'arbre et vers le haut. L'équilibre donne

$$\boxed{T_2=F\cos\alpha}$$

$$\boxed{N_2=mg-F\sin\alpha}$$

La condition $|T_2|\leq fN_2$ donne la traction limite :

$$\boxed{F_{\max}=\frac{fmg}{\cos\alpha+f\sin\alpha}}$$

### Q17
#### Solution

La tension sur l'arbre est opposée à celle sur le bûcheron. À l'équilibre :

$$\boxed{T_1=-F\cos\alpha}$$

$$\boxed{N_1=Mg+F\sin\alpha}$$

Comme $M>m$, on a $N_1>N_2$. Pour $F\leq F_{\max}$, il vient $|T_1|=|T_2|\leq fN_2<fN_1$. **Il n'y a pas de glissement en $O$.**

### Q18
#### Solution

Le centre de masse $G$ est à l'abscisse $-a$ par rapport à l'arête de pivotement. Le moment du poids selon $\hat u_y$ est $Mg\,x_G$, soit

$$\boxed{\Gamma_g=-Mga}$$

### Q19
#### Solution

La réaction en $O$ a un moment nul en $O$. Le seuil de basculement est atteint pour $\Gamma_B+\Gamma_g=0$ :

$$\boxed{\Gamma_{B,\min}=Mga}$$

Un moment strictement supérieur amorce la rotation à partir du repos.

### Q20
#### Solution

Initialement, $C$ est à la verticale de $O$, à la hauteur $\ell\sin\alpha$. Seule la composante horizontale $F\cos\alpha$ de la tension contribue au moment :

$$\Gamma_B=\frac{F\ell}{2}\sin(2\alpha)$$

À $F$ et $\ell$ fixés, **le maximum est atteint en $\alpha_m=\pi/4$** si la hauteur d'attache correspondante est accessible. Sur un intervalle restreint par $\ell\sin\alpha\leq H$, on maximise la même fonction sur les angles admissibles.

### Q21
#### Solution

En remplaçant $F$ par la traction limite dans $F\ell\sin\alpha\cos\alpha$, on obtient

$$\boxed{\Gamma_B=\frac{mg\ell}{\varphi(\alpha)}}$$

$$\boxed{\varphi(\alpha)=\frac{1}{f\sin\alpha}+\frac{1}{\cos\alpha}}$$

Cette fonction diverge aux deux bornes de $]0,\pi/2[$. Sa dérivée a le signe de $f\sin^3\alpha-\cos^3\alpha$, qui passe une seule fois de négatif à positif. Le minimum de $\varphi$ correspond donc à

$$\boxed{\alpha_m=\arctan(f^{-1/3})}$$

Pour $f=1$, on retrouve $\alpha_m=\pi/4$.

### Q22
#### Solution

Pour $f=1$ et à l'angle optimal, $F_{\max}=mg/\sqrt{2}$ et $\Gamma_B=mg\ell/(2\sqrt{2})$. En égalant ce dernier moment à $Mga$ :

$$\boxed{F_{\max}\simeq7{,}1\times10^2\,\mathrm N}$$

$$\boxed{\ell_{\min}=\frac{2\sqrt{2}Ma}{m}\simeq14\,\mathrm m}$$

La hauteur d'attache et la distance $OB$ valent toutes deux $10\,\mathrm m$. L'attache est possible sur l'arbre de $20\,\mathrm m$, mais la traction est importante et le bûcheron se trouve à portée de la chute.

### Q23
#### Solution

Soit $D$ le projeté orthogonal de $G$ sur la droite $(OC)$. Le segment $OD$ suit le bord du tronc et $DG$ pointe vers son intérieur.

```text
          z ↑             ↗ direction OC
            │            /
            │     G ●   /
            │        ╲ /
            │         ● D        DG = a
            │       /            OD = H/2
            │  θ  /
            O──────────────────→ x
```

La cote de $G$ est la somme des projections verticales de $\overrightarrow{OD}$ et de $\overrightarrow{DG}$. À une constante près :

$$\boxed{E_p(\theta)=Mg\left(\frac H2\cos\theta+a\sin\theta\right)}$$

Cette énergie culmine lorsque $G$ passe à la verticale de $O$, puis décroît. Le seuil de lâcher quasi statique est

$$\boxed{\theta_s=\arctan\!\left(\frac{2a}{H}\right)\simeq2{,}9^\circ}$$

Il faut dépasser ce seuil pour que l'arbre, lâché sans vitesse, tombe de lui-même ; au seuil exact il est en équilibre instable.

### II.B. — Chute d'un arbre vivant sous l'effet du vent

### Q24
#### Solution

Prenons comme ordre de grandeur **$U=30\,\mathrm{m\,s^{-1}}$**. Le nombre de Reynolds de l'air fondé sur la largeur frontale $2a$ vaut $\rho_a U(2a)/\eta_a$, soit $1{,}5\times10^6$. À si grand Reynolds, la traînée est de type inertiel : elle est proportionnelle à la pression dynamique et à l'aire projetée. En incorporant le facteur conventionnel $1/2$ dans $C_x$ :

$$\boxed{\mathrm d\vec F_v=2a C_x\rho_a U^2\,\mathrm dz\,\hat u_x}$$

### Q25
#### Solution

Le bras de levier de la force horizontale est $z$. En notant $C=C_x$, l'intégration de $2aC\rho_aU^2 z\,\mathrm dz$ de $0$ à $H$ donne

$$\boxed{\Gamma_v=aC\rho_a H^2U^2}$$

Le moment est dirigé selon $+\hat u_y$.

### Q26
#### Solution

Pour un élément de longueur $\mathrm ds$ le long du tronc, l'aire frontale devient $2a\cos\theta\,\mathrm ds$. Le bras de levier de la force horizontale est $s\cos\theta$. En négligeant les effets d'extrémité et la variation de $C$, il vient

$$\boxed{\Gamma_v(\theta)=\Gamma_v(0)\cos^2\theta,\qquad n=2}$$

### Q27
#### Solution

Posons $u=\theta/\theta_c$. La condition $\Gamma_r(0^+)=\Gamma_0$ impose **$\beta=1$**. Le facteur $1+4u-5u^2$ s'annule bien en $u=1$ : **$\theta_c$ est l'abscisse du retour du moment résistant à zéro après le minimum**.

Le facteur quadratique est maximal pour $u=2/5$. Comme $\Gamma_0<0$, cela correspond au minimum de $\Gamma_r$ :

$$\boxed{\theta_m=\frac25\theta_c}$$

$$\boxed{\Gamma_m=\frac95\Gamma_0}$$

Le contrôle expérimental consiste à comparer les rapports lus sur la figure 5 à $0{,}40$ et $1{,}8$, respectivement. Les points de mesure ne sont pas visibles dans l'extraction : ni la valeur en degrés de $\theta_c$ ni cette vérification graphique ne peuvent être établies numériquement.

### Q28
#### Solution

Pour $0<u\leq1$, traçons $q(u)=-\Gamma_r/|\Gamma_0|=1+4u-5u^2$. Le moment résultant a le signe de $p-q(u)$. La courbe monte de $1$ à $9/5$ puis descend jusqu'à $0$.

**À l'origine**, dans l'interprétation physique du saut comme une branche de résistance très raide, l'arbre peut rester vertical pour $0\leq p\leq1$ ; cet équilibre est stable du côté $\theta>0$, car le moment résultant est négatif juste à droite, y compris pour $p=1$. Pour $p>1$, l'arbre démarre. Strictement, si l'on impose la seule valeur ponctuelle $\Gamma_r(0)=0$ sans compléter le saut par une réaction statique, seul $p=0$ donne un moment nul *exactement* en zéro.

**Pour $0<u<1$**, les intersections avec l'horizontale de niveau $p$ sont stables sur la branche croissante de $q$ et instables sur la branche décroissante :

| Valeur de $p$ | Équilibres inclinés avant déracinement |
|---|---|
| $0<p\leq1$ | Un, instable. |
| $1<p<9/5$ | Deux : le premier stable, le second instable. |
| $p=9/5$ | Un en $u=2/5$, instable : le moment est positif de part et d'autre. |
| $p>9/5$ | Aucun. |

Sans vent, il n'y a pas d'équilibre dans $0<u<1$ ; pour $u\geq1$ le moment est alors nul, l'arbre étant déjà déraciné. **L'existence d'un équilibre stable n'assure pas la résistance au vent** : l'énergie cinétique acquise avant de l'atteindre peut permettre de franchir l'équilibre instable suivant.

### Q29
#### Solution

Partant du repos, l'arbre acquiert une énergie cinétique égale au travail de $\Gamma_v+\Gamma_r$ entre $0$ et $\theta$, les angles étant en radians. Pour $0\leq u\leq1$ :

$$\boxed{\frac12J\dot\theta^2=|\Gamma_0|\theta P(u)}$$

$$\boxed{P(u)=p-1-2u+\frac53u^2}$$

Le déracinement exige un trajet accessible *sans interruption* jusqu'à $u=1$. Or $P$ a son minimum en $u=3/5$, de valeur $p-8/5$. Une valeur négative y interdit le passage ; une valeur strictement positive assure le passage depuis le repos. Ainsi le seuil critique est

$$\boxed{p_c=\frac85}$$

À l'égalité, $P$ a une racine double : la vitesse s'annule proportionnellement à $|u-3/5|$ au voisinage de cette racine. L'arbre s'en approche en un temps infini. **En temps fini, le déracinement requiert $p>p_c$**.

Par Q25, la vitesse critique est

$$\boxed{U_c=\sqrt{\frac{8|\Gamma_0|}{5aC\rho_a H^2}}}$$

Avec les données fournies :

$$U_c=4{,}0\sqrt{\frac{|\Gamma_0|}{10^3\,\mathrm{N\,m}}}\;\mathrm{m\,s^{-1}}$$

Il manque la lecture de $|\Gamma_0|$ à l'origine sur la branche de droite de la figure 5 pour donner une vitesse numérique unique.

### Q30
#### Solution

Pour $p=4/3$, $P(u)=(1-u)(1-5u)/3$. Le premier zéro rencontré depuis $u=0$ est $1/5$ ; entre $1/5$ et $1$, l'énergie cinétique calculée serait négative. Les bornes sont donc

$$\boxed{0\leq\theta\leq\frac{\theta_c}{5}}$$

Le modèle sans dissipation prévoit des oscillations. En réalité, les déformations et frottements dans le sol et les racines dissipent de l'énergie. Si la loi statique des moments est conservée, l'arbre s'arrête à l'équilibre stable, soit $\theta_\infty=\theta_c(2-\sqrt{7/3})/5$.

## Bilan

Le cavitron modifie la pression dans la branche sans modifier, à lui seul, la conductance de Poiseuille : une perte de conductance révèle que les conditions d'écoulement ont changé. Pour l'arbre mort, le seuil de lâcher est fixé par la position du centre de masse. Pour l'arbre vivant, le seuil dynamique $p_c=8/5$ est inférieur au seuil $9/5$ de disparition des équilibres inclinés : c'est le travail des moments, et non leur seule comparaison instantanée, qui décide du déracinement.
