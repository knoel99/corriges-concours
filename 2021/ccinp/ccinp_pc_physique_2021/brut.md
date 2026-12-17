# CCINP PC — Physique 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/90aa817333cd41864c39cd99585e68ec2d0782c9#diff-3c536509485d2031d31ea542c5d68cabc482f53ddcfc54e45e423a8642c43503) |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2021 (épreuve PC2P, durée 4 h, calculatrices autorisées). Le sujet, intitulé « De la physique dans le vivant », est un problème constitué de **trois parties indépendantes**, réparties environ 30 % / 30 % / 40 %, comprenant **41 questions** :

- **Partie I — Le gecko (Q1–Q9)** : interactions entre molécules polaires (dipôle rigide, potentiel et champ dipolaires, énergie d'interaction, force de Van der Waals moyenne de Keesom), puis force d'adhérence d'un gecko au plafond modélisée par la force de Van der Waals entre deux plans infinis (constante de Hamaker) et freinage sur une paroi verticale ;
- **Partie II — Le manchot empereur (Q10–Q21)** : généralités sur la conduction thermique radiale dans un conducteur cylindrique (loi de Fourier, bilan sur une couronne, résistance thermique), puis bilan thermique complet d'un manchot modélisé par un cylindre multicouche (graisse, air, plumes) échangeant avec l'air par conducto-convection et rayonnement, et discussion des mesures de thermorégulation sociale ;
- **Partie III — La feuille de lotus (Q22–Q41)** : mesure d'une tension superficielle par la surpression d'une bulle (loi de Laplace, manomètre à eau), mesure interférométrique d'un angle de contact (franges d'égale épaisseur), puis écoulement de Poiseuille plan avec glissement aux parois (conditions de Navier, longueur de glissement, débit, résistance hydraulique).

## Partie I — Le gecko

**I.1 — Interactions entre molécules polaires.**

### Q1
#### Solution
Dans la molécule HCl, la liaison H–Cl est covalente polarisée : le chlore, plus électronégatif que l'hydrogène, attire le doublet de liaison. La molécule porte donc une charge partielle +δ sur H et −δ sur Cl : le barycentre des charges positives et celui des charges négatives sont distincts, ce qui crée un **moment dipolaire permanent**.

Avec les charges +q en P et −q en N, distantes de a = PN :

$$\boxed{\vec{p_1} = q\,\overrightarrow{NP} = qa\,\vec{u_z}}$$

### Q2
#### Solution
Le potentiel créé en M par les deux charges ponctuelles est $V_1(M) = \frac{q}{4\pi\varepsilon_0}\left(\frac{1}{MP} - \frac{1}{MN}\right)$. Dans l'**approximation dipolaire** $r \gg a$ (distance grande devant la taille du dipôle), on développe au premier ordre en $a/r$.

La géométrie de la figure 1 donne $MP^2=r^2-ar\cos\theta+a^2/4$ et $MN^2=r^2+ar\cos\theta+a^2/4$. Avec $(1+x)^{-1/2}\simeq 1-x/2$, on obtient

$$
\begin{aligned}
\frac{1}{MP}&\simeq\frac{1}{r}\left(1+\frac{a\cos\theta}{2r}\right),\\
\frac{1}{MN}&\simeq\frac{1}{r}\left(1-\frac{a\cos\theta}{2r}\right).
\end{aligned}
$$

Les termes en $1/r$ se compensent. Avec $p_1=qa$, il vient

$$V_1(M) = \frac{\vec{p_1}\cdot\vec{u_r}}{4\pi\varepsilon_0 r^2}$$

$$\boxed{V_1(M) = \frac{p_1\cos\theta}{4\pi\varepsilon_0 r^2}}$$

### Q3
#### Solution
$\vec{E_1} = -\overrightarrow{\mathrm{grad}}\,V_1$, avec, pour un potentiel $U$ indépendant de l'azimut par symétrie de révolution, $\overrightarrow{\mathrm{grad}}\,U = \frac{\partial U}{\partial r}\vec{u_r} + \frac{1}{r}\frac{\partial U}{\partial\theta}\vec{u_\theta}$ (formule du gradient donnée dans l'énoncé) :

$$E_{1r} = -\frac{\partial V_1}{\partial r} = \frac{2p_1\cos\theta}{4\pi\varepsilon_0 r^3}$$

$$E_{1\theta} = -\frac{1}{r}\frac{\partial V_1}{\partial\theta} = \frac{p_1\sin\theta}{4\pi\varepsilon_0 r^3}$$

$$\boxed{\vec{E_1}(M) = \frac{p_1}{4\pi\varepsilon_0 r^3}\left(2\cos\theta\,\vec{u_r} + \sin\theta\,\vec{u_\theta}\right)}$$

### Q4
#### Solution
En $\theta = 0$, le champ de Q3 est $\vec{E_1}(M) = \frac{2p_1}{4\pi\varepsilon_0 r^3}\vec{u_z}$ : il est porté par l'axe $(O,\vec{u_z})$.

Le couple $\vec{\Gamma} = \vec{p_2}\wedge\vec{E_1}(M)$ tend à aligner $\vec{p_2}$ sur $\vec{E_1}$ (il ramène l'angle α vers 0). L'équilibre **stable** est le minimum de l'énergie d'interaction $\mathcal{E}_{12} = -\vec{p_2}\cdot\vec{E_1}$ :

$$\boxed{\text{À l'équilibre stable, } \vec{p_2} \text{ est aligné avec } \vec{E_1} \text{ (} \alpha = 0 \text{), même sens}}$$

### Q5
#### Solution
Moments alignés sur l'axe ($\theta = 0$) :

$$\mathcal{E}_{12} = -\vec{p_2}\cdot\vec{E_1}(M) = -\frac{2p^2}{4\pi\varepsilon_0 r^3}$$

Avec $p = 1\ \text{D} = 3{,}33\times10^{-30}$ C·m et $r = 0{,}5\ \text{nm} = 5\times10^{-10}$ m :

$$\mathcal{E}_{12} = -\frac{2\times(3{,}33\times10^{-30})^2}{4\pi\times8{,}85\times10^{-12}\times(5\times10^{-10})^3} \approx -1{,}6\times10^{-21}\ \text{J}$$

$$k_BT = 1{,}38\times10^{-23}\times293 \approx 4{,}0\times10^{-21}\ \text{J}$$

$$\boxed{\frac{|\mathcal{E}_{12}|}{k_BT} \approx 0{,}4}$$

**Conclusion** : l'énergie d'interaction est du même ordre de grandeur que l'énergie d'agitation thermique (un peu inférieure) : l'alignement est énergétiquement favorisé, mais les orientations fluctuent à température ambiante.

### Q6
#### Solution
$$C_K = \frac{1}{k_BT}\left(\frac{p^2}{2\pi\varepsilon_0}\right)^2 = \frac{1}{4{,}04\times10^{-21}}\left(\frac{1{,}11\times10^{-59}}{5{,}56\times10^{-11}}\right)^2 \approx 9{,}8\times10^{-78}\ \text{J·m}^6$$

$$\boxed{C_K \sim 10^{-77}\ \text{J·m}^6}$$

La force dérive de $\langle\mathcal{E}_{12}\rangle = -C_K/r^6$, qui ne dépend que de r :

$$\vec{F}_{1/2} = -\overrightarrow{\mathrm{grad}}\,\langle\mathcal{E}_{12}\rangle = -\frac{d\langle\mathcal{E}_{12}\rangle}{dr}\vec{u_r}$$

$$\boxed{\vec{F}_{1/2} = -\frac{6C_K}{r^7}\vec{u_r}}$$

Comme $C_K > 0$, la force est dirigée selon $-\vec{u_r}$, c'est-à-dire vers l'autre molécule : **la force est attractive**.

**I.2 — Calcul de la force d'adhérence du gecko au plafond.**

### Q7
#### Solution
$f(D)$ est une force surfacique : $[f] = \mathrm{N\cdot m^{-2}}$. De $f(D) = \frac{A}{6\pi D^3}$ :

$$
\begin{aligned}
[A] &= [f]\,[D]^3\\
    &= \mathrm{N\cdot m^{-2}\cdot m^3}\\
    &= \mathrm{N\cdot m}.
\end{aligned}
$$

$$\boxed{A \text{ est homogène à une énergie (exprimée en joules)}}$$

### Q8
#### Solution
Poids du gecko : $mg = 0{,}050\times9{,}81 \approx 0{,}49$ N.

Force surfacique à $D = 1$ nm, avec $A = 10^{-19}$ J :

$$f(D) = \frac{A}{6\pi D^3} = \frac{10^{-19}}{6\pi\times10^{-27}} \approx 5{,}3\times10^{6}\ \text{N·m}^{-2}$$

Une spatule est un carré de côté 0,2 μm, d'aire $s = (2\times10^{-7})^2 = 4\times10^{-14}$ m² ; force par spatule :

$$f_{\text{spatule}} = f(D)\,s \approx 2{,}1\times10^{-7}\ \text{N}$$

Force par sétule (500 spatules en moyenne) : $f_{\text{sétule}} \approx 1{,}06\times10^{-4}$ N. Nombre de sétules nécessaires pour soutenir le poids :

$$N_{\text{nécessaires}} = \frac{mg}{f_{\text{sétule}}} \approx \frac{0{,}49}{1{,}06\times10^{-4}} \approx 4{,}6\times10^{3}$$

$$\boxed{\frac{N_{\text{nécessaires}}}{N_{\text{total}}} = \frac{4{,}6\times10^{3}}{6\times10^{6}} \approx 7{,}7\times10^{-4} \approx 0{,}08\ \%}$$

L'estimation est environ deux fois supérieure aux 0,04 % mesurés par l'équipe de Kellar Autumn. Cet accord en ordre de grandeur **conforte l'explication de l'adhérence par les interactions de Van der Waals**. Le gecko mobilise néanmoins beaucoup plus de sétules que le minimum statique, comme marge de sécurité face aux sollicitations dynamiques (déplacements à plusieurs m/s, accélérations, chocs), à la rugosité des surfaces réelles, et pour pouvoir se détacher puis se rattacher rapidement.

### Q9
#### Solution
Le gecko de masse $m=50\ \mathrm{g}$ tombe sans vitesse initiale d'une hauteur $h=10\ \mathrm{cm}$. On l'assimile à un point matériel en translation verticale et on néglige la résistance de l'air.

Pendant le freinage, le mur exerce sur la patte une force de cisaillement verticale vers le haut, de norme constante $F=0{,}50\times 10\ \mathrm{N}=5\ \mathrm{N}$. La réaction normale ne travaille pas.

Le travail du poids pendant la chute donne $\tfrac12 mv^2=mgh$, où $v$ est la vitesse à la prise de contact sur la paroi verticale.

Théorème de l'énergie cinétique pendant le freinage sur la distance $d$ (le poids travaille selon le déplacement, le cisaillement en sens inverse) :

$$(mg - F)\,d = -\frac{1}{2}mv^2 = -mgh$$

L'arrêt est possible si $F>mg$, et la distance parcourue vaut

$$d=\frac{mgh}{F-mg}.$$

Numériquement, cette condition est satisfaite puisque $mg\simeq 0{,}49\ \mathrm{N}$.

$$v = \sqrt{2gh} = \sqrt{2\times9{,}81\times0{,}10} \approx 1{,}4\ \text{m·s}^{-1}$$

$$d\simeq\frac{0{,}050\times9{,}81\times0{,}10}{5 - 0{,}49}\ \mathrm{m}\approx 1{,}1\times10^{-2}\ \mathrm{m}$$

$$\boxed{d \approx 1\ \text{cm}}$$

(En négligeant le poids devant $F$ : $d = mgh/F \approx 9{,}8$ mm, même ordre de grandeur.)

## Partie II — Le manchot empereur

**II.1 — Généralités.**

### Q10
#### Solution
$\vec{j}_{th}$ est le vecteur densité de courant thermique : sa norme représente la **puissance thermique par unité de surface perpendiculaire à la direction du flux** (densité surfacique de flux thermique).

$$\boxed{\lVert\vec{j}_{th}\rVert \text{ s'exprime en } \mathrm{W\cdot m^{-2}}}$$

### Q11
#### Solution
Loi de Fourier : $\vec{j}_{th} = -\lambda\overrightarrow{\mathrm{grad}}\,T$. Comme $T = T(\rho)$ seul :

$$\boxed{\vec{j}_{th} = -\lambda\frac{dT}{d\rho}\vec{u_\rho}}$$

Le signe moins traduit le sens spontané du transfert : la chaleur diffuse des zones chaudes vers les zones froides, c'est-à-dire dans le sens des températures décroissantes, opposé à $\overrightarrow{\mathrm{grad}}\,T$.

### Q12
#### Solution
Bilan thermique entre $t$ et $t+dt$ pour la couronne cylindrique de rayons $\rho$ et $\rho+d\rho$, de longueur $\ell$ : en régime stationnaire et en l'absence de source, l'énergie interne est constante.

$$0=\bigl[\Phi(\rho)-\Phi(\rho+d\rho)\bigr]dt.$$

Le flux thermique $\Phi(\rho) = j_{th}(\rho)\,2\pi\rho\ell$ est **conservé** :

$$\Phi = -\lambda\frac{dT}{d\rho}\,2\pi\rho\ell = \text{constante}$$

$$\frac{dT}{d\rho} = -\frac{\Phi}{2\pi\lambda\ell}\frac{1}{\rho}$$

Intégration entre $R_1$ (où $T = T_1$) et $\rho$ :

$$T(\rho) - T_1 = -\frac{\Phi}{2\pi\lambda\ell}\ln\frac{\rho}{R_1}$$

Entre $R_1$ et $R_2$ : $T_2 - T_1 = -\frac{\Phi}{2\pi\lambda\ell}\ln\frac{R_2}{R_1}$, ce qui donne le flux, puis en reportant :

$$\boxed{T(\rho) = \frac{T_1 - T_2}{\ln(R_1/R_2)}\ln\frac{\rho}{R_1} + T_1}$$

### Q13
#### Solution
Par analogie avec la loi d'Ohm électrique, on définit la résistance thermique par $R_{th} = (T_1 - T_2)/\Phi$ (en K/W). D'après Q12 :

$$\boxed{R_{th} = \frac{1}{2\pi\lambda\ell}\ln\frac{R_2}{R_1}}$$

**II.2 — Détermination du métabolisme d'un manchot.**

### Q14
#### Solution
Manchot supposé constitué d'eau : $V = \frac{m}{\rho_e} = \frac{30}{1{,}00\times10^{3}} = 3{,}0\times10^{-2}$ m³. Pour un cylindre de rayon R et de longueur $\ell = 1{,}2$ m, $V = \pi R^2\ell$ :

$$R = \sqrt{\frac{V}{\pi\ell}} = \sqrt{\frac{3{,}0\times10^{-2}}{\pi\times1{,}2}} \approx 8{,}9\times10^{-2}\ \text{m}$$

$$\boxed{R \approx 9\ \text{cm}, \text{ soit l'ordre de grandeur } 10\ \text{cm}}$$

### Q15
#### Solution
En régime stationnaire, la température interne $T_i$ est constante, donc l'énergie interne du manchot est constante : toute la puissance fournie par le métabolisme est évacuée vers l'extérieur :

$$\boxed{\Phi_{th} = \Pi_m}$$

### Q16
#### Solution
Les trois couches (graisse, air du duvet, plumes) sont traversées successivement par le **même flux radial** : les résistances thermiques sont **en série** :

On pose $R_0=R$, $R_1=R_0+e_g$, $R_2=R_1+e_a$ et $R_3=R_2+e_p$. D'après Q13,

$$R_{th,1} = \frac{1}{2\pi\ell}\left(\frac{\ln(R_1/R_0)}{\lambda_g}+\frac{\ln(R_2/R_1)}{\lambda_a}+\frac{\ln(R_3/R_2)}{\lambda_p}\right).$$

Avec $R = 0{,}10$ m, $e_g = 2{,}0$ cm, $e_a = 1{,}0$ cm, $e_p = 2{,}0$ cm (rayons 0,12 ; 0,13 ; 0,15 m) et $\ell = 1{,}2$ m :

$$R_{th,g} = \frac{\ln(0{,}12/0{,}10)}{2\pi\times0{,}20\times1{,}2} \approx 0{,}121\ \text{K/W}$$

$$R_{th,a} = \frac{\ln(0{,}13/0{,}12)}{2\pi\times0{,}026\times1{,}2} \approx 0{,}408\ \text{K/W}$$

$$R_{th,p} = \frac{\ln(0{,}15/0{,}13)}{2\pi\times0{,}035\times1{,}2} \approx 0{,}542\ \text{K/W}$$

$$\boxed{R_{th,1} = R_{th,g} + R_{th,a} + R_{th,p} \approx 1{,}07\ \text{K/W}}$$

### Q17
#### Solution
Le flux conducto-convectif total à travers la surface latérale $S$ vaut $\Phi_{cc} = h(T_p - T_e)\,S$. Par définition $R_{th,cc} = (T_p - T_e)/\Phi_{cc}$ :

$$\boxed{R_{th,cc} = \frac{1}{hS}}$$

### Q18
#### Solution
Pour deux températures proches, le flux radiatif net échangé par la surface latérale est $\Phi_r = \phi_r S \simeq 4\sigma T_e^3(T_p - T_e)S$. Dans cette approximation,

$$\boxed{R_r = \frac{1}{4\sigma T_e^3 S}}$$

### Q19
#### Solution
Les transferts conducto-convectif et radiatif s'effectuent **en parallèle** entre la face extérieure du plumage ($T_p$) et l'air extérieur ($T_e$) : même différence de température, les flux s'ajoutent :

$$\frac{1}{R_{th,2}} = \frac{1}{R_{th,cc}} + \frac{1}{R_r} = hS + 4\sigma T_e^3 S$$

$$\boxed{R_{th,2} = \frac{1}{S\,(h + 4\sigma T_e^3)}}$$

La face extérieure du plumage a pour rayon $R_3=R+e_g+e_a+e_p=0{,}15\ \mathrm{m}$. L'aire d'échange vaut donc $S=2\pi R_3\ell\approx 1{,}131\ \mathrm{m}^2$.

Pour $T_e=-17\,^\circ\mathrm{C}\simeq256\ \mathrm{K}$ et $h = 5{,}7 + 3{,}5\times5{,}0 = 23{,}2$ W·m⁻²·K⁻¹, on obtient

$$4\sigma T_e^3 = 4\times5{,}67\times10^{-8}\times256^3 \approx 3{,}8\ \text{W·m}^{-2}\text{·K}^{-1}$$

$$R_{th,2} \simeq \frac{1}{1{,}131\times(23{,}2+3{,}8)} \approx 3{,}27\times10^{-2}\ \text{K/W}$$

$$\boxed{R_{th,2} \approx 0{,}033\ \text{K/W}}$$

### Q20
#### Solution
Le flux traverse d'abord les couches du manchot ($R_{th,1}$), puis l'interface surface/air ($R_{th,2}$) : association **en série**, même flux :

$$R_{th,tot} = R_{th,1} + R_{th,2} \approx 1{,}104\ \text{K/W}$$

D'après Q15, en conservant les valeurs non arrondies,

$$\Pi_m = \frac{T_i - T_e}{R_{th,tot}} \simeq \frac{37{,}7-(-17)}{1{,}104}\ \mathrm{W} \approx 49{,}5\ \mathrm{W}$$

$$\boxed{\Pi_m \approx 50\ \text{W}}$$

### Q21
#### Solution
La modélisation prévoit $\Pi_m \approx 50$ W pour un manchot seul. Les mesures de l'équipe de Caroline Gilbert donnent 85 W (isolé), 52 W (petits groupes de 5–10) et 43 W (grands groupes) : l'ordre de grandeur est bon, mais le modèle **sous-estime le manchot isolé** (il néglige les effets de bord — les deux bases du cylindre — et la géométrie réelle de l'animal) et ne décrit pas la baisse observée en groupe. Dans un grand rassemblement compact, chaque individu a une partie de sa surface latérale **à l'abri du vent** : le coefficient d'échange effectif et la surface effective d'échange diminuent, donc les pertes thermiques diminuent et la puissance métabolique nécessaire baisse ($43\ \mathrm W < 52\ \mathrm W < 85\ \mathrm W$).

## Partie III — La feuille de lotus

**III.1 — Mesure d'une tension superficielle.**

### Q22
#### Solution
La bulle est une calotte sphérique de rayon R et de hauteur b, posée sur l'ouverture circulaire de rayon a. Le cercle d'ouverture appartient à la sphère de centre O :

$$a^2 + (R-b)^2 = R^2$$

$$\boxed{R = \frac{a^2 + b^2}{2b}}$$

### Q23
#### Solution
Dans l'eau au repos, le point A de la figure 5a se trouve à la profondeur $h$ sous le niveau de B. Ainsi $P_A-P_B=\rho_e g h$. En négligeant les variations de pression dans l'air, $P_A$ est la pression dans la bulle et $P_B$ la pression atmosphérique. On en déduit

$$\boxed{\Delta P = \rho_e\,g\,h}$$

### Q24
#### Solution
Loi de Laplace : $\Delta P = \frac{4\gamma}{R}$, donc $\gamma = \frac{R\,\Delta P}{4}$. Avec Q22 et Q23 :

$$\gamma = \frac{\rho_e\,g\,h\,(a^2+b^2)}{8b}$$

Avec $b = 2a = 2{,}0$ mm (soit $a = 1{,}0$ mm) et $h = 9{,}0$ mm :

$$\gamma = \frac{10^{3}\times9{,}81\times9{,}0\times10^{-3}\times(10^{-6}+4\times10^{-6})}{8\times2{,}0\times10^{-3}} \approx 2{,}8\times10^{-2}\ \text{N·m}^{-1}$$

$$\boxed{\gamma \approx 0{,}028\ \text{N·m}^{-1}}$$

C'est environ 2,6 fois moins que $\gamma_e = 0{,}073$ N·m⁻¹ pour l'interface eau/air : **le savon, tensioactif, abaisse fortement la tension superficielle** de l'interface (les molécules de savon s'adsorbent à l'interface et diminuent son énergie).

**III.2 — Mesure d'un angle de contact.**

### Q25
#### Solution
En un point P situé à la distance r de l'axe, la différence de marche entre les deux rayons réfléchis (dioptre air/liquide en P, dioptre liquide/substrat en I) ne dépend que de l'épaisseur locale $e(r)$ de la goutte : les deux ondes ont le même déphasage en tous les points de même épaisseur, d'où le nom de **franges d'égale épaisseur**. La goutte étant de révolution autour de $(O,\vec{u_z})$, $e$ ne dépend que de r : les franges sont des **cercles centrés sur l'axe**.

### Q26
#### Solution
Les franges sont localisées au voisinage du plan du substrat. On les observe avec un **microscope focalisé sur le plan du substrat** ou en formant l'image de ce plan sur un écran ou une caméra à l'aide d'une lentille convergente.

### Q27
#### Solution
La ligne de contact ($r = d/2$, $e = 0$) appartient à la sphère de centre O et de rayon R, donc $d/2 = R\sin\theta_E$, et le centre O se trouve à la profondeur $R\cos\theta_E$ sous le plan du substrat. En effet, le rayon au point de contact, perpendiculaire à la tangente, fait l'angle $\theta_E$ avec la verticale.

Les projections de $\overrightarrow{OP}$ donnent

$$r^2+\bigl(e(r)+R\cos\theta_E\bigr)^2=R^2.$$

Le point P étant au-dessus de O, on retient la racine positive.

$$\boxed{e(r) = \sqrt{R^2 - r^2} - R\cos\theta_E}$$

### Q28
#### Solution
De $d/2 = R\sin\theta_E$ :

$$R = \frac{d}{2\sin\theta_E} \simeq \frac{d}{2\theta_E}\left(1+\frac{\theta_E^2}{6}\right).$$

En effet, $\sin\theta_E/\theta_E\simeq 1-\theta_E^2/6$ à l'ordre deux. Comme $r/R\leq\sin\theta_E$, les deux termes conservés dans $e(r)/R$ sont déjà d'ordre deux. La valeur dominante $R\simeq d/(2\theta_E)$ suffit donc pour calculer l'épaisseur.

On utilise $\cos\theta_E\simeq 1-\theta_E^2/2$ et $\sqrt{R^2-r^2}\simeq R-r^2/(2R)$. Alors

$$e(r) \approx R - \frac{r^2}{2R} - R\left(1-\frac{\theta_E^2}{2}\right) = \frac{R\theta_E^2}{2} - \frac{r^2}{2R}$$

Avec $R \approx \frac{d}{2\theta_E}$, c'est-à-dire $\frac{R\theta_E^2}{2} \approx \frac{d\theta_E}{4}$ et $\frac{r^2}{2R} \approx \frac{r^2\theta_E}{d}$ :

$$\boxed{e(r) \approx \frac{d\theta_E}{4}\left(1 - \frac{4r^2}{d^2}\right)}$$

### Q29
#### Solution
La différence de marche correspond à un aller-retour dans la goutte, d'indice $n_\ell$ :

$$\delta(r) = 2n_\ell\,e(r)$$

L'ordre d'interférences vaut $p(r) = \delta(r)/\lambda_0$, soit avec Q28 :

$$\boxed{p(r) = \frac{2n_\ell e(r)}{\lambda_0} \simeq \frac{n_\ell d\theta_E}{2\lambda_0}\left(1 - \frac{4r^2}{d^2}\right)}$$

### Q30
#### Solution
On écrit $p(0)=p_0+\varepsilon$ avec $p_0$ entier et $0\leq\varepsilon<1$. L'ordre décroît du centre jusqu'à zéro au bord. Les anneaux brillants **strictement intérieurs** à la goutte correspondent aux ordres entiers tels que $0<p<p(0)$.

- Si $0<\varepsilon<1$, le premier ordre rencontré est $p_0$ et le dernier est 1, à condition que $p_0\geq 1$.
- Si $\varepsilon=0$, le maximum d'ordre $p_0$ est un point au centre. Le premier anneau éventuel a donc pour ordre $p_0-1$.

Pour les anneaux numérotés à partir de $m=1$, on obtient

$$
\boxed{p(r_m)=\begin{cases}
p_0-m+1 & \text{si } 0<\varepsilon<1,\\
p_0-m & \text{si } \varepsilon=0.
\end{cases}}
$$

$$
\boxed{N_{\mathrm{int}}=\begin{cases}
p_0 & \text{si } 0<\varepsilon<1,\\
p_0-1 & \text{si } \varepsilon=0.
\end{cases}}
$$

Au bord $r=d/2$, l'épaisseur s'annule et les deux interfaces se rejoignent. Si l'on compte aussi ce cercle d'ordre zéro comme un anneau brillant du modèle, on obtient **$p_0+1$ anneaux** pour $\varepsilon>0$ et **$p_0$ anneaux** pour $\varepsilon=0$.

### Q31
#### Solution
D'après Q29–Q30, avec $A = \frac{n_\ell d\theta_E}{2\lambda_0}$ et pour un centre d'ordre non entier,

$$p(r_m) = A\left(1-\frac{4r_m^2}{d^2}\right) = p_0 - m + 1$$

$$\frac{4A}{d^2}\,r_m^2 = A - p_0 - 1 + m$$

Si le centre est brillant, seul le terme constant change. Dans les deux cas, **$r_m^2$ est affine en m** : en portant $r_m^2$ en fonction de m, la pente $s$ du graphe vaut $s = \frac{d^2}{4A}$, d'où $A = \frac{d^2}{4s}$ et :

$$\theta_E = \frac{2\lambda_0 A}{n_\ell d} = \frac{\lambda_0 d}{2n_\ell s}$$

Régression linéaire sur le tableau 2 ($r_m^2 = 900\ ;\ 2116\ ;\ 3249\ ;\ 4489\ ;\ 5625\ ;\ 6889\ \mu\text{m}^2$ pour $m = 1\dots6$) :

$$s \approx 1{,}19\times10^{3}\ \mu\text{m}^2 = 1{,}19\times10^{-9}\ \text{m}^2$$

$$\theta_E = \frac{658\times10^{-9}\times174\times10^{-6}}{2\times1{,}4\times1{,}19\times10^{-9}} \approx 3{,}4\times10^{-2}\ \text{rad}$$

$$\boxed{\theta_E \approx 0{,}034\ \text{rad} \approx 2^\circ}$$

Valeur cohérente avec l'hypothèse de petits angles ($\theta_E \ll 1$ rad).

**III.3 — Glissement d'un liquide sur une paroi solide en microfluidique.**

### Q32
#### Solution
- $\rho(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v}$ : terme d'inertie, produit de la masse volumique par l'accélération convective de la particule fluide ;
- $-\overrightarrow{\mathrm{grad}}\,P$ : force de pression par unité de volume ;
- $\eta\Delta\vec{v}$ : terme visqueux, force de frottement visqueux par unité de volume (diffusion de la quantité de mouvement).

### Q33
#### Solution
$$Re = \frac{\rho V h}{\eta} = \frac{1{,}00\times10^{3}\times10^{-3}\times10\times10^{-6}}{1{,}00\times10^{-3}}$$

$$\boxed{Re = 10^{-2} \ll 1}$$

Le terme d'inertie est négligeable devant le terme visqueux : l'équation de Navier-Stokes se réduit à l'**équation de Stokes** :

$$\vec{0} = -\overrightarrow{\mathrm{grad}}\,P + \eta\Delta\vec{v}$$

### Q34
#### Solution
Avec $\vec{v} = v_x(z)\vec{u_x}$, le terme convectif s'annule **identiquement** :

$$(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v} = v_x(z)\frac{\partial v_x}{\partial x}\vec{u_x} = \vec{0}$$

car $v_x$ ne dépend pas de x. La forme parallèle du champ de vitesses conduit donc à la même simplification $\vec{0} = -\overrightarrow{\mathrm{grad}}\,P + \eta\Delta\vec{v}$, **indépendamment de la valeur de Re**.

### Q35
#### Solution
Avec $\vec{v} = v_x(z)\vec{u_x}$ : $\Delta\vec{v} = \frac{d^2v_x}{dz^2}\vec{u_x}$. Les deux composantes transversales de l'équation de Stokes donnent $\partial P/\partial y = \partial P/\partial z = 0$ (P ne dépend que de x) ; selon $\vec{u_x}$, avec $\frac{\partial P}{\partial x} = -K$ :

$$0 = -\frac{\partial P}{\partial x} + \eta\frac{\partial^2 v_x}{\partial z^2}$$

$$\boxed{-\frac{\partial P}{\partial x} + \eta\frac{\partial^2 v_x}{\partial z^2} = 0}$$

### Q36
#### Solution
L'équation s'écrit $\frac{d^2v_x}{dz^2} = -\frac{K}{\eta}$. Deux intégrations successives :

$$\frac{dv_x}{dz} = -\frac{K}{\eta}z + C_1$$

$$v_x(z) = -\frac{K}{2\eta}z^2 + C_1 z + C_2$$

En soustrayant les deux conditions de Navier, on obtient $C_1h=-L_g[v'_x(h/2)+v'_x(-h/2)]=-2L_gC_1$. Comme $h+2L_g>0$, on a $C_1=0$ et le profil est pair. En $z = +h/2$ : $v_x = -L_g\frac{dv_x}{dz}$, soit

$$-\frac{Kh^2}{8\eta} + C_2 = -L_g\left(-\frac{Kh}{2\eta}\right) = \frac{KL_g h}{2\eta}$$

$$C_2 = \frac{K}{2\eta}\left(\frac{h^2}{4} + L_g h\right)$$

$$\boxed{v_x(z) = \frac{K}{2\eta}\left(\frac{h^2}{4} - z^2\right) + \frac{KL_g h}{2\eta}}$$

### Q37
#### Solution
Les plans où $v_x$ s'annulerait vérifient $v_x(z_0) = 0$ :

$$\frac{h^2}{4} - z_0^2 + L_g h = 0$$

$$z_0 = \pm\sqrt{\frac{h^2}{4} + L_g h}$$

Dans l'hypothèse $L_g \ll h$, à l'ordre 1 en $L_g/h$ :

$$z_0 \approx \pm\left(\frac{h}{2} + L_g\right)$$

$$\boxed{L_g \simeq |z_0| - \frac{h}{2}}$$

Le prolongement de la parabole s'annule donc, au premier ordre, à la distance $L_g$ au-delà de chaque paroi. Pour la tangente au profil, cette distance est exacte, car la condition de Navier donne $v_x(h/2)+L_g v'_x(h/2)=0$ à la paroi supérieure, et de même par symétrie en bas. C'est l'origine du nom de **longueur de glissement**.

### Q38
#### Solution
Débit volumique à travers une section droite, de largeur $\ell$ selon $\vec{u_y}$ :

$$D_v = \ell\int_{-h/2}^{h/2} v_x(z)\,dz = \ell\frac{K}{2\eta}\left[L_g h\cdot h + \frac{h^2}{4}\cdot h - \frac{h^3}{12}\right]$$

$$\boxed{D_v = \frac{K\ell h^3}{12\eta}\left(1 + \frac{6L_g}{h}\right)}$$

### Q39
#### Solution
$\frac{\partial P}{\partial x} = -K$ avec K constante, donc $P(x) = P(0) - Kx$ et la perte de charge entre l'entrée ($x=0$) et la sortie ($x=L$) vaut :

$$\Delta P = P(0) - P(L) = KL$$

$$\boxed{K = \frac{\Delta P}{L}}$$

### Q40
#### Solution
En reportant $K = \Delta P/L$ dans l'expression de $D_v$ (Q38) :

$$D_v = \frac{\Delta P\,\ell h^3}{12\eta L}\left(1+\frac{6L_g}{h}\right)$$

On a donc $\Delta P = R_h\,D_v$ avec

$$\boxed{R_h = \frac{12\eta L}{\ell h^3\left(1 + 6L_g/h\right)}}$$

**Analogie électrique** : la différence de pression $\Delta P$ joue le rôle d'une différence de potentiel, le débit volumique $D_v$ celui d'un courant, et $R_h = \Delta P/D_v$ celui d'une résistance : c'est la loi d'Ohm du circuit hydraulique, d'où le nom de **résistance hydraulique**.

### Q41
#### Solution
En l'absence de glissement ($L_g = 0$) : $R_{h,ng} = \frac{12\eta L}{\ell h^3}$. Avec $L_g/h = 0{,}5$ :

$$\frac{R_h}{R_{h,ng}} = \frac{1}{1 + 6L_g/h} = \frac{1}{4}$$

$$\boxed{\frac{R_h}{R_{h,ng}} = 0{,}25}$$

**Conclusion** : avec $L_g=h/2$, la résistance hydraulique est divisée par 4. À débit fixé, la perte de charge et la contrainte de cisaillement à la paroi sont donc divisées par 4. En effet, d'après Q36 et Q39,

$$\eta\,|v'_x(\pm h/2)|=\frac{Kh}{2}=\frac{\Delta P\,h}{2L}.$$

À perte de charge fixée, cette contrainte reste inchangée et le débit est multiplié par 4.

## Bilan

- **Partie I (gecko)** : potentiel et champ d'un dipôle dans l'approximation $r \gg a$ ; énergie de deux dipôles alignés $\mathcal{E}_{12} = -\frac{2p^2}{4\pi\varepsilon_0 r^3} \approx -1{,}6\times10^{-21}$ J, à comparer à $k_BT \approx 4\times10^{-21}$ J (rapport ≈ 0,4) ; énergie moyenne de Keesom $\langle\mathcal{E}_{12}\rangle = -C_K/r^6$ avec $C_K \sim 10^{-77}$ J·m⁶ et force attractive $\vec{F} = -\frac{6C_K}{r^7}\vec{u_r}$.
  Constante de Hamaker homogène à une énergie, force surfacique $f = \frac{A}{6\pi D^3}$ ; adhérence : ≈ 0,08 % des sétules suffisent (0,04 % mesuré par Autumn) → accord en ordre de grandeur avec le modèle de Van der Waals ; freinage sur paroi verticale : $d = \frac{mgh}{F-mg} \approx 1$ cm.
- **Partie II (manchot)** : loi de Fourier, bilan sur une couronne cylindrique → profil logarithmique $T(\rho)$ et $R_{th} = \frac{\ln(R_2/R_1)}{2\pi\lambda\ell}$ ; couches en série ($R_{th,1} \approx 1{,}07$ K/W) ; échanges conducto-convectif et radiatif en parallèle à la surface ($R_{th,2} = \frac{1}{S(h+4\sigma T_e^3)} \approx 0{,}033$ K/W) ; total en série → $\Pi_m = \frac{T_i-T_e}{R_{th,tot}} \approx 49{,}5$ W ≈ 50 W ; discussion : mesures 85/52/43 W, effet d'abri du vent dans les grands groupes.
- **Partie III (lotus)** : loi de Laplace $\Delta P = 4\gamma/R$ et manomètre $\Delta P = \rho_e g h$ → $\gamma = \frac{\rho_e g h(a^2+b^2)}{8b} \approx 0{,}028$ N/m (le savon abaisse $\gamma$).
  Interférométrie : $e(r) \approx \frac{d\theta_E}{4}(1-\frac{4r^2}{d^2})$, $p(r) = \frac{2n_\ell e(r)}{\lambda_0}$, $r_m^2$ affine en m → $\theta_E \approx 0{,}034$ rad.
  Poiseuille plan avec glissement : $v_x(z) = \frac{K}{2\eta}(\frac{h^2}{4}-z^2) + \frac{KL_g h}{2\eta}$, $D_v = \frac{K\ell h^3}{12\eta}(1+\frac{6L_g}{h})$, $R_h = \frac{12\eta L}{\ell h^3(1+6L_g/h)}$, et $\frac{R_h}{R_{h,ng}} = \frac{1}{4}$ pour $L_g/h = 0{,}5$.
- **Méthodes transversales** : analyse dimensionnelle (Q7), bilan de flux conservé en stationnaire (Q12), analogies série/parallèle et loi d'Ohm thermique puis hydraulique (Q13, Q16, Q19, Q20, Q40), développements limités (Q28), régression linéaire (Q31), TEC (Q9), nombre de Reynolds et écoulement parallèle (Q33–Q34).
