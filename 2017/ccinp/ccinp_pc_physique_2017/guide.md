# CCINP PC — Physique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0ad32905571c442e46729a2e897413d7859e9329#diff-5fc45b0e3a6663ef48b87466e06fe8b760d74c732eefa427a676eabc7ab2870e) |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP (alors Concours Communs Polytechniques), filière PC, session 2017 (code PCPH003, mercredi 3 mai 2017, 8 h – 12 h, durée 4 h, **calculatrices autorisées**). Le sujet compte **43 questions** en deux problèmes indépendants, eux-mêmes formés de parties indépendantes ; l'énoncé annonce un poids d'environ 2/3 pour le premier et 1/3 pour le second.

**Découpage et notions mobilisées**

- **Problème 1, partie I (Q1–Q5)** — ordres de grandeur sur le cœur et le réseau vasculaire ; lecture d'une droite en échelle logarithmique.
- **Problème 1, partie II (Q6–Q13)** — écoulement de Poiseuille : équation de Navier-Stokes, nombre de Reynolds, forces de viscosité, profil des vitesses, débit, résistance hydraulique et associations en série ou en parallèle.
- **Problème 1, partie III (Q14–Q16)** — loi de Murray : deux conditions d'extremum, puis une question ouverte sur les limites du modèle.
- **Problème 1, partie IV (Q17–Q21)** — onde de pression dans un tube élastique : équation d'Euler linéarisée, bilan de masse, équation de d'Alembert.
- **Problème 1, partie V (Q22–Q28)** — vélocimétrie par effet Doppler ultrasonore.
- **Problème 2, partie I (Q29–Q30)** — bilan de matière de l'enrichissement.
- **Problème 2, partie II (Q31–Q38)** — modèle de Bohr, formule de Rydberg, masse réduite et décalage isotopique.
- **Problème 2, partie III (Q39–Q43)** — procédé SILVA : électron dans un champ magnétique, bilan d'énergie, photon ionisant.

**Difficulté et gestion du temps** : 4 h pour 43 questions, soit un peu plus de cinq minutes par question. Le sujet est long mais très guidé : de nombreux résultats sont fournis (Q10, Q11, Q12, Q13, Q18, Q20, Q21, Q29, Q33, Q35, Q37), ce qui permet de poursuivre après un blocage. Compter environ 2 h 40 pour le problème 1 et 1 h 20 pour le problème 2.

**Questions à ne pas laisser passer** : Q1, Q2, Q5, Q7, Q9, Q12, Q23, Q29, Q31, Q35, Q36, Q39 et Q43 sont proches du cours ou immédiates. Les passages les plus délicats sont les signes de Q10, les conditions aux limites de Q11, la question ouverte Q16, le bilan de masse de Q19 et les produits scalaires de Q24.

## Problème 1 — La circulation sanguine

Cinq parties indépendantes, du calcul d'ordre de grandeur à la propagation d'ondes : mécanique des fluides visqueux, analogie électrique, optimisation, linéarisation et effet Doppler.

## Partie I — Généralités

Ordres de grandeur tirés du texte introductif, du tableau 1 et de la figure 2. Ces cinq questions sont rapides et ne demandent que du soin dans les unités.

### Q1

> [!INDICATION]
> Convertir le rythme cardiaque en battements par minute, puis multiplier par le volume éjecté à chaque battement.

#### Solution
Le cœur bat environ une fois par seconde, soit 60 fois par minute, et son côté gauche éjecte $V_b = 80\ \mathrm{cm^3}$ à chaque battement :

$$V_{min} = 60\times 80\ \mathrm{cm^3}$$

**Il circule environ 4,8 L de sang par minute**, soit à peu près les cinq litres de sang d'un adulte : tout le sang du corps traverse le cœur en une minute environ.

### Q2

> [!INDICATION]
> Chercher, par analyse dimensionnelle, comment former une puissance avec une pression, un volume et une durée.

> [!INDICATION]
> Calculer ainsi la puissance du côté gauche, ajouter celle du côté droit, puis diviser par la masse du cœur.

#### Solution
Le côté gauche pousse le volume $V_b$ sous la pression $p = 16\ \mathrm{kPa}$ pendant la durée $T = 1\ \mathrm{s}$ d'un battement. Un produit pression × volume est homogène à un travail ($\mathrm{Pa\cdot m^3 = N\cdot m = J}$) : le travail des forces de pression vaut $p\,V_b$ par battement, d'où la puissance moyenne du côté gauche :

$$\mathcal{P}_g = \frac{p\,V_b}{T}$$

$$\mathcal{P}_g = \frac{16\cdot10^{3}\times 80\cdot10^{-6}}{1} \approx 1{,}3\ \mathrm{W}$$

Avec les 0,2 W du côté droit, la puissance mécanique totale vaut $\mathcal{P} \approx 1{,}5\ \mathrm{W}$. Pour un cœur de masse $m = 0{,}3\ \mathrm{kg}$ :

$$\frac{\mathcal{P}}{m} = \frac{1{,}5}{0{,}3} \approx 5\ \mathrm{W\cdot kg^{-1}}$$

**On retrouve bien la puissance massique de 5 W·kg⁻¹.**

### Q3

> [!INDICATION]
> Penser au premier principe : l'énergie qui n'est pas convertie en travail est échangée sous une autre forme.

#### Solution
Les 90 % restants sont dissipés sous forme de **transfert thermique** : l'énergie chimique consommée par le muscle (métabolisme, frottements internes) est en grande partie convertie en chaleur, cédée au sang et aux tissus voisins. Cette chaleur contribue au maintien de la température du corps, voisine de 37 °C.

### Q4

> [!INDICATION]
> Une droite en échelle logarithmique sur les deux axes traduit une loi de puissance.

> [!INDICATION]
> Lire la pente de la droite à partir de ses deux intersections avec les axes.

#### Solution
La figure 2 est une droite en échelle logarithmique, passant par les points $(0\,;\,10)$ et $(3{,}74\,;\,0)$. Sa pente vaut $-10/3{,}74 \approx -2{,}7$, d'où, avec $a$ en micromètres :

$$\log N = 10 - 2{,}7\,\log a$$

$$\boxed{N\,a^{2{,}7} = \text{cte}}$$

La constante vaut environ $10^{10}$ pour $a$ en micromètres. **Le nombre de vaisseaux varie comme $a^{-2{,}7}$** : c'est la loi expérimentale de Murray.

### Q5

> [!INDICATION]
> Relier le débit volumique moyen à la vitesse moyenne et à la section de l'aorte, dont le diamètre figure dans le tableau 1.

#### Solution
Le débit volumique moyen est $D_v = V_b/T = 80\ \mathrm{cm^3\cdot s^{-1}}$, et l'aorte a pour rayon $a = 5\ \mathrm{mm}$ (tableau 1). La vitesse moyenne est le débit divisé par la section :

$$v_{moy} = \frac{D_v}{\pi a^2}$$

$$v_{moy} = \frac{8{,}0\cdot10^{-5}}{\pi\,(5\cdot10^{-3})^2} \approx 1\ \mathrm{m\cdot s^{-1}}$$

**La vitesse moyenne du sang dans l'aorte est de l'ordre de 1 m·s⁻¹.**

## Partie II — Loi de Poiseuille

Écoulement stationnaire d'un fluide visqueux incompressible dans un tuyau cylindrique : on simplifie l'équation de Navier-Stokes, on établit le profil des vitesses puis le débit, et on en tire la résistance hydraulique.

### Q6

> [!INDICATION]
> Se demander quelle force s'oppose au mouvement d'un fluide visqueux dans un tuyau immobile, et ce qui peut la compenser en régime stationnaire.

#### Solution
Le fluide est visqueux et adhère à la paroi immobile : celle-ci exerce sur lui une force de frottement opposée à l'écoulement. En régime stationnaire, cette force doit être compensée par la résultante des forces de pression, ce qui impose $P_A > P_B$. La différence de pression est le « moteur » de l'écoulement : sans elle, le fluide visqueux resterait au repos.

### Q7

> [!INDICATION]
> Lire l'équation comme un principe fondamental de la dynamique par unité de volume : accélération à gauche, forces volumiques à droite.

#### Solution
L'équation est le principe fondamental de la dynamique appliqué à une particule de fluide, écrit par unité de volume.

- $\rho\,\dfrac{\partial\vec v}{\partial t}$ : terme d'accélération locale, lié au caractère non stationnaire de l'écoulement ;
- $\rho\,(\vec v\cdot\overrightarrow{\mathrm{grad}})\,\vec v$ : terme d'accélération convective, lié à la non-uniformité du champ des vitesses. La somme de ces deux termes est le produit de la masse volumique par l'accélération de la particule de fluide ;
- $\vec f_{vol}$ : densité volumique des forces à distance (ici le poids, $\rho\,\vec g$) ;
- $-\overrightarrow{\mathrm{grad}}\,P$ : densité volumique des forces de pression ;
- $\eta\,\Delta\vec v$ : densité volumique des forces de viscosité.

### Q8

> [!INDICATION]
> Le critère porte sur un nombre sans dimension qui compare le terme convectif au terme visqueux.

> [!INDICATION]
> Prendre le diamètre de l'aorte comme longueur caractéristique et la vitesse trouvée en Q5.

#### Solution
L'écoulement est laminaire si le nombre de Reynolds, rapport du terme convectif au terme visqueux, reste inférieur à une valeur critique, de l'ordre de 2 000 dans une conduite cylindrique :

$$Re = \frac{\rho\,v\,(2a)}{\eta}$$

Pour l'aorte, $2a = 10\ \mathrm{mm}$ et $v \approx 1\ \mathrm{m\cdot s^{-1}}$ (Q5) :

$$Re = \frac{10^{3}\times 1\times 10^{-2}}{10^{-3}} = 10^{4}$$

**Le nombre de Reynolds, de l'ordre de $10^4$, dépasse la valeur critique** : avec ces données, l'écoulement dans l'aorte n'est pas laminaire et la loi de Poiseuille y est discutable. La viscosité réelle du sang est plusieurs fois supérieure à celle de l'eau retenue ici, ce qui ramène $Re$ au voisinage du seuil. Dans les petits vaisseaux, $Re$ est très petit (de l'ordre de $10^{-2}$ dans un capillaire, où $v \approx 10^{-3}\ \mathrm{m\cdot s^{-1}}$) et l'hypothèse laminaire est bien vérifiée.

> [!PIEGE]
> Préciser la longueur caractéristique choisie (rayon ou diamètre) : la valeur de $Re$ en dépend d'un facteur 2, pas la conclusion.

### Q9

> [!INDICATION]
> Exploiter les trois hypothèses : régime stationnaire, champ $v(r)\,\vec e_x$ indépendant de $x$, pesanteur négligée.

#### Solution
- Le régime est stationnaire : $\dfrac{\partial\vec v}{\partial t} = \vec 0$.
- Le champ $\vec v = v(r)\,\vec e_x$ ne dépend pas de $x$ : $(\vec v\cdot\overrightarrow{\mathrm{grad}})\,\vec v = v\,\dfrac{\partial}{\partial x}\big(v(r)\,\vec e_x\big) = \vec 0$.
- La pesanteur est négligée : $\vec f_{vol} = \vec 0$.

L'équation de Navier-Stokes se réduit à l'équilibre entre forces de pression et forces de viscosité :

$$\boxed{\overrightarrow{\mathrm{grad}}\,P = \eta\,\Delta\vec v}$$

### Q10

> [!INDICATION]
> Appliquer la force donnée par l'énoncé à chaque face latérale, en prenant garde à qui agit sur qui (action et réaction pour la face inférieure).

> [!INDICATION]
> Reconnaître dans la somme l'accroissement d'une même fonction de $r$ entre $r$ et $r+\mathrm dr$, puis diviser par le volume de la particule.

#### Solution
La particule de la figure 5 est comprise entre les rayons $r$ et $r+\mathrm dr$, d'ouverture angulaire $\mathrm d\theta$ et de longueur $\mathrm dx$. Ses faces latérales ont pour aires $\Sigma(r) = r\,\mathrm d\theta\,\mathrm dx$ et $\Sigma(r+\mathrm dr) = (r+\mathrm dr)\,\mathrm d\theta\,\mathrm dx$.

D'après l'énoncé, le fluide extérieur à une surface de rayon $r$ exerce sur le fluide intérieur la force $\eta\,\dfrac{\mathrm dv}{\mathrm dr}\,\Sigma\,\vec e_x$. Sur la face supérieure, le fluide extérieur agit sur la particule :

$$\mathrm d\vec F_+ = \eta\left(\frac{\mathrm dv}{\mathrm dr}\right)_{r+\mathrm dr}(r+\mathrm dr)\,\mathrm d\theta\,\mathrm dx\ \vec e_x$$

Sur la face inférieure, c'est la particule qui est à l'extérieur : par action et réaction, le fluide intérieur exerce sur elle la force opposée,

$$\mathrm d\vec F_- = -\eta\left(\frac{\mathrm dv}{\mathrm dr}\right)_{r} r\,\mathrm d\theta\,\mathrm dx\ \vec e_x$$

La résultante fait apparaître l'accroissement de la fonction $r\,\dfrac{\mathrm dv}{\mathrm dr}$ entre $r$ et $r+\mathrm dr$ :

$$\begin{aligned}
\mathrm d\vec F_{visc} &= \mathrm d\vec F_+ + \mathrm d\vec F_-\\
&= \eta\left[\left(r\,\frac{\mathrm dv}{\mathrm dr}\right)_{r+\mathrm dr} - \left(r\,\frac{\mathrm dv}{\mathrm dr}\right)_{r}\right]\mathrm d\theta\,\mathrm dx\ \vec e_x
\end{aligned}$$

$$\boxed{\mathrm d\vec F_{visc} = \eta\,\frac{\mathrm d}{\mathrm dr}\left(r\,\frac{\mathrm dv}{\mathrm dr}\right)\mathrm d\theta\,\mathrm dx\,\mathrm dr\ \vec e_x}$$

Le volume de la particule est $\mathrm d\tau = r\,\mathrm dr\,\mathrm d\theta\,\mathrm dx$, d'où la densité volumique des forces de viscosité :

$$\boxed{\vec f_{v,visc} = \frac{\eta}{r}\,\frac{\mathrm d}{\mathrm dr}\left(r\,\frac{\mathrm dv}{\mathrm dr}\right)\vec e_x}$$

C'est le terme $\eta\,\Delta\vec v$ de l'équation de Navier-Stokes.

> [!PIEGE]
> La formule de l'énoncé donne la force exercée par le fluide extérieur sur le fluide intérieur. Pour la face inférieure, la particule joue le rôle du fluide extérieur : oublier le signe moins fait disparaître la dérivée attendue.

### Q11

> [!INDICATION]
> Invoquer l'invariance par rotation autour de l'axe, puis projeter sur $\vec e_r$ et sur $\vec e_x$.

> [!INDICATION]
> Une fonction de $x$ seul égale à une fonction de $r$ seul est une constante. Deux conditions fixent ensuite les constantes d'intégration de la vitesse : le comportement sur l'axe et l'adhérence à la paroi.

#### Solution
Le tuyau et l'écoulement sont invariants par rotation autour de l'axe $(Ax)$, la pesanteur étant négligée : **la pression ne dépend pas de $\theta$**.

L'équation de Q9 s'écrit $\overrightarrow{\mathrm{grad}}\,P = \vec f_{v,visc}$. En projection sur $\vec e_r$, $\dfrac{\partial P}{\partial r} = 0$ : la pression ne dépend que de $x$. En projection sur $\vec e_x$ :

$$\frac{\mathrm dP}{\mathrm dx} = \frac{\eta}{r}\,\frac{\mathrm d}{\mathrm dr}\left(r\,\frac{\mathrm dv}{\mathrm dr}\right)$$

Le membre de gauche ne dépend que de $x$, celui de droite que de $r$ : ils sont égaux à une même constante $K$. L'intégration de $\dfrac{\mathrm dP}{\mathrm dx} = K$ avec $P(0) = P_A$ et $P(L) = P_B$ donne $K = -\dfrac{P_A - P_B}{L}$ et :

$$\boxed{P(x) = P_A - (P_A - P_B)\,\frac{x}{L}}$$

Pour la vitesse, on intègre une première fois :

$$\begin{aligned}
\frac{\mathrm d}{\mathrm dr}\left(r\,\frac{\mathrm dv}{\mathrm dr}\right) &= \frac{K}{\eta}\,r\\
r\,\frac{\mathrm dv}{\mathrm dr} &= \frac{K}{2\eta}\,r^2 + C_1\\
\frac{\mathrm dv}{\mathrm dr} &= \frac{K}{2\eta}\,r + \frac{C_1}{r}
\end{aligned}$$

La vitesse et son gradient restent bornés sur l'axe, donc $C_1 = 0$. Une seconde intégration donne $v(r) = \dfrac{K}{4\eta}\,r^2 + C_2$. Le fluide visqueux adhère à la paroi immobile : $v(a) = 0$, d'où $C_2 = -\dfrac{K a^2}{4\eta}$ et :

$$\boxed{v(r) = \frac{P_A - P_B}{4\,\eta\,L}\left(a^2 - r^2\right)}$$

> [!METHODE]
> Séparation des variables : une égalité entre une fonction de $x$ seul et une fonction de $r$ seul impose que les deux soient constantes. Les constantes d'intégration se fixent ensuite par les conditions aux limites physiques (grandeur bornée sur l'axe, adhérence à la paroi).

### Q12

> [!INDICATION]
> Intégrer la vitesse sur la section en la découpant en couronnes de rayon $r$ et de largeur $\mathrm dr$.

> [!INDICATION]
> Identifier les analogues hydrauliques de la tension et de l'intensité dans la loi d'Ohm.

#### Solution
Le débit volumique est le flux de la vitesse à travers une section droite, découpée en couronnes d'aire $2\pi r\,\mathrm dr$ :

$$\begin{aligned}
D_v &= \int_0^a v(r)\,2\pi r\,\mathrm dr\\
&= \frac{\pi\,(P_A - P_B)}{2\,\eta\,L}\int_0^a\left(a^2 r - r^3\right)\mathrm dr\\
&= \frac{\pi\,(P_A - P_B)}{2\,\eta\,L}\times\frac{a^4}{4}
\end{aligned}$$

$$\boxed{D_v = \frac{\pi\,a^4}{8\,\eta\,L}\,(P_A - P_B)}$$

En électricité, une différence de potentiel $U$ provoque un débit de charge $I$, avec $U = RI$. Ici, la différence de pression $P_A - P_B$ (analogue de $U$) provoque un débit de volume $D_v$ (analogue de $I$) qui lui est proportionnel. On définit donc la résistance hydraulique par $P_A - P_B = R_H\,D_v$ :

$$\boxed{R_H = \frac{8\,\eta\,L}{\pi\,a^4}}$$

### Q13

> [!INDICATION]
> Déterminer quels vaisseaux sont soumis à la même différence de pression (association en parallèle) et lesquels sont traversés par le même débit (association en série).

#### Solution
Chaque artère a pour résistance $R_a = \dfrac{8\,\eta\,L_a}{\pi\,r_a^4}$ et chaque capillaire $R_c = \dfrac{8\,\eta\,L_c}{\pi\,r_c^4}$.

- Les $N_a$ artères sont soumises à la même différence de pression et leurs débits s'ajoutent : elles sont **en parallèle**, de résistance équivalente $R_a/N_a$. De même, les $N_c$ capillaires équivalent à une résistance $R_c/N_c$.
- L'ensemble des artères et l'ensemble des capillaires sont traversés par le même débit total, et leurs différences de pression s'ajoutent : ils sont **en série**, leurs résistances s'ajoutent.

$$\boxed{R_{tot} = \frac{8\,\eta}{\pi}\left(\frac{L_a}{N_a\,r_a^4} + \frac{L_c}{N_c\,r_c^4}\right)}$$

## Partie III — Loi de Murray

Deux conditions d'extremum, sur le volume de paroi et sur la résistance hydraulique, conduisent à une relation entre le nombre de vaisseaux et leur rayon.

### Q14

> [!INDICATION]
> Le volume de la paroi d'un vaisseau est celui d'une couche mince d'épaisseur $e$ enroulée sur un cylindre de rayon $r$.

> [!INDICATION]
> Écrire que la différentielle de $V_0$ est nulle lorsque seuls les rayons varient.

#### Solution
La paroi d'un vaisseau de rayon extérieur $r$, d'épaisseur $e = \alpha r$ et de longueur $L$ a pour volume $\pi\left[r^2 - (r-e)^2\right]L$, soit $2\pi\,\alpha\,r^2 L$ au premier ordre en $\alpha$. En sommant sur tous les vaisseaux :

$$\boxed{V_0 = 2\pi\,\alpha\left(N_a L_a r_a^2 + N_c L_c r_c^2\right)}$$

Les nombres et les longueurs étant fixés, $V_0$ est extrémal vis-à-vis des rayons si $\mathrm dV_0 = 0$ :

$$N_a L_a r_a\,\mathrm dr_a + N_c L_c r_c\,\mathrm dr_c = 0$$

$$\boxed{\frac{\mathrm dr_c}{\mathrm dr_a} = -\frac{N_a\,L_a\,r_a}{N_c\,L_c\,r_c}}$$

### Q15

> [!INDICATION]
> Écrire de même que la différentielle de $R_{tot}$ est nulle, puis égaler les deux expressions de $\mathrm dr_c/\mathrm dr_a$.

#### Solution
La résistance totale est extrémale si $\mathrm dR_{tot} = 0$ :

$$-\frac{4\,L_a}{N_a\,r_a^5}\,\mathrm dr_a - \frac{4\,L_c}{N_c\,r_c^5}\,\mathrm dr_c = 0$$

$$\frac{\mathrm dr_c}{\mathrm dr_a} = -\frac{L_a\,N_c\,r_c^5}{L_c\,N_a\,r_a^5}$$

Les deux conditions doivent être vérifiées ensemble. En égalant cette expression à celle de Q14 :

$$\frac{N_a\,L_a\,r_a}{N_c\,L_c\,r_c} = \frac{L_a\,N_c\,r_c^5}{L_c\,N_a\,r_a^5}$$

soit $N_a^2\,r_a^6 = N_c^2\,r_c^6$ et, toutes les grandeurs étant positives :

$$\boxed{N_a\,r_a^3 = N_c\,r_c^3}$$

**Loi de Murray théorique : le produit $N\,r^3$ est constant**, le nombre de vaisseaux varie comme $r^{-3}$.

> [!METHODE]
> Extremum à deux variables liées : chaque condition de différentielle nulle fournit le rapport des variations des deux rayons, et l'égalité de ces rapports donne la relation cherchée.

### Q16

> [!INDICATION]
> Comparer les exposants des deux lois, puis passer en revue les hypothèses du modèle : nature du fluide, validité de la loi de Poiseuille, géométrie du réseau, critère d'optimisation.

#### Solution
La loi théorique donne $N \propto a^{-3}$, la loi expérimentale $N \propto a^{-2{,}7}$ : la tendance est bien reproduite, mais l'exposant diffère d'environ 10 %. Plusieurs limites du modèle peuvent l'expliquer.

- **Le sang n'est pas newtonien** : sa viscosité dépend du diamètre du vaisseau, alors que $R_{tot}$ suppose la même valeur de $\eta$ partout. Si l'on prend par exemple $\eta \propto r^{\beta}$, la résistance d'un vaisseau varie comme $r^{\beta-4}$ et le calcul de Q15 conduit à $N\,r^{3-\beta/2} = \text{cte}$. Un exposant de 2,7 correspond à $\beta \approx 0{,}6$, c'est-à-dire à une viscosité plus faible dans les petits vaisseaux.
- **La loi de Poiseuille n'est pas valable partout** : l'écoulement n'est pas laminaire dans les plus gros vaisseaux ($Re \approx 10^4$ dans l'aorte, Q8), il est pulsé et non stationnaire, et les parois sont élastiques.
- **Le modèle géométrique est sommaire** : deux types de vaisseaux au lieu de neuf, embranchements ignorés, épaisseur de paroi supposée proportionnelle au rayon avec le même $\alpha$ pour l'aorte et pour un capillaire.
- **Le critère d'optimisation est discutable** : l'organisme peut aussi limiter le volume de sang ou la puissance fournie par le cœur, et non la seule résistance à volume de paroi donné.
- Enfin, les points expérimentaux sont dispersés autour de la droite (le point des capillaires s'en écarte nettement).

## Partie IV — Le rôle de l'élasticité des vaisseaux

Le sang est ici un fluide parfait dans un tube élastique. La linéarisation de l'équation d'Euler et du bilan de masse mène à une équation de d'Alembert, comme en acoustique.

### Q17

> [!INDICATION]
> Comparer le débit pulsé imposé par le cœur au débit en aval, en pensant au volume qu'une paroi élastique peut stocker puis restituer.

#### Solution
Le cœur n'éjecte le sang que pendant la contraction du ventricule gauche : le débit à l'entrée de l'aorte est pulsé. Pendant l'éjection, la surpression dilate les parois élastiques de l'aorte et des artères, qui emmagasinent une partie du volume éjecté. Entre deux éjections, les parois se rétractent et restituent ce volume vers l'aval. Le débit dans les petits vaisseaux est ainsi bien plus régulier que le débit injecté : les artères jouent le rôle d'un réservoir tampon, comme un condensateur qui lisse une tension redressée (filtrage passe-bas).

### Q18

> [!INDICATION]
> Écrire l'équation d'Euler à une dimension, y reporter $\rho_0 + \tilde\rho$ et $P_0 + \tilde P$, puis classer les termes selon leur ordre.

#### Solution
L'équation d'Euler (fluide parfait, pesanteur négligée) s'écrit :

$$\rho\left(\frac{\partial\vec v}{\partial t} + (\vec v\cdot\overrightarrow{\mathrm{grad}})\,\vec v\right) = -\overrightarrow{\mathrm{grad}}\,P$$

À une dimension, avec $\rho = \rho_0 + \tilde\rho$ et $P = P_0 + \tilde P$, où $P_0$ est uniforme :

$$(\rho_0 + \tilde\rho)\left(\frac{\partial v}{\partial t} + v\,\frac{\partial v}{\partial x}\right) = -\frac{\partial\tilde P}{\partial x}$$

Les grandeurs $\tilde\rho$, $\tilde P$ et $v$ sont des infiniment petits du premier ordre. Les termes $\rho_0\,\dfrac{\partial v}{\partial t}$ et $\dfrac{\partial\tilde P}{\partial x}$ sont d'ordre 1 ; les termes $\tilde\rho\,\dfrac{\partial v}{\partial t}$ et $\rho_0\,v\,\dfrac{\partial v}{\partial x}$ sont d'ordre 2 et sont négligés. Il reste :

$$\boxed{\rho_0\,\frac{\partial v}{\partial t} = -\frac{\partial\tilde P}{\partial x}}$$

> [!METHODE]
> Linéarisation : remplacer chaque champ par sa valeur au repos plus une perturbation, puis ne garder que les termes d'ordre 1. Un produit de deux perturbations est d'ordre 2.

### Q19

> [!INDICATION]
> Faire le bilan de masse d'un système ouvert : la variation de la masse contenue dans la tranche est égale à la masse entrée moins la masse sortie pendant $\mathrm dt$.

#### Solution
Le système est la tranche de vaisseau comprise entre $x$ et $x+\mathrm dx$, de masse $\rho(x,t)\,A(x,t)\,\mathrm dx$. La paroi est imperméable : la masse n'entre et ne sort que par les deux sections. Entre $t$ et $t+\mathrm dt$ :

- la masse contenue varie de $\dfrac{\partial(\rho A)}{\partial t}\,\mathrm dx\,\mathrm dt$ ;
- la masse entrée par la section d'abscisse $x$ vaut $(\rho A v)(x,t)\,\mathrm dt$ ;
- la masse sortie par la section d'abscisse $x+\mathrm dx$ vaut $(\rho A v)(x+\mathrm dx,t)\,\mathrm dt$.

La conservation de la masse s'écrit :

$$\frac{\partial(\rho A)}{\partial t}\,\mathrm dx\,\mathrm dt = \big[(\rho A v)(x,t) - (\rho A v)(x+\mathrm dx,t)\big]\,\mathrm dt$$

$$\boxed{\frac{\partial(\rho A)}{\partial t} + \frac{\partial(\rho A v)}{\partial x} = 0}$$

### Q20

> [!INDICATION]
> Utiliser les expressions approchées de $D$ et de $\chi_s$ pour exprimer $\tilde A$ et $\tilde\rho$ en fonction de $\tilde P$.

#### Solution
Au premier ordre, $\rho A \approx \rho_0 A_0 + \rho_0\tilde A + A_0\tilde\rho$ et $\rho A v \approx \rho_0 A_0 v$ : le bilan de Q19 redonne la relation de l'énoncé,

$$\rho_0 A_0\,\frac{\partial v}{\partial x} + \rho_0\,\frac{\partial\tilde A}{\partial t} + A_0\,\frac{\partial\tilde\rho}{\partial t} = 0$$

Les expressions de $D$ et de $\chi_s$ donnent $\tilde A = D\,A_0\,\tilde P$ et $\tilde\rho = \chi_s\,\rho_0\,\tilde P$, avec $D$ et $\chi_s$ constants. En reportant, puis en divisant par $\rho_0 A_0$ :

$$\boxed{(D + \chi_s)\,\frac{\partial\tilde P}{\partial t} = -\frac{\partial v}{\partial x}}$$

### Q21

> [!INDICATION]
> Éliminer la vitesse entre les relations de Q18 et de Q20 en dérivant l'une par rapport à $t$ et l'autre par rapport à $x$.

> [!INDICATION]
> Pour le commentaire, comparer la célérité obtenue à celle du son dans le sang, donnée en partie V.

#### Solution
On dérive la relation de Q20 par rapport à $t$ et celle de Q18 par rapport à $x$ :

$$(D + \chi_s)\,\frac{\partial^2\tilde P}{\partial t^2} = -\frac{\partial^2 v}{\partial t\,\partial x}$$

$$\rho_0\,\frac{\partial^2 v}{\partial x\,\partial t} = -\frac{\partial^2\tilde P}{\partial x^2}$$

Les dérivées croisées de $v$ sont égales (théorème de Schwarz), d'où l'équation de d'Alembert :

$$\boxed{\frac{\partial^2\tilde P}{\partial x^2} - \frac{1}{c^2}\,\frac{\partial^2\tilde P}{\partial t^2} = 0}$$

avec la célérité :

$$\boxed{c = \frac{1}{\sqrt{\rho_0\,(D + \chi_s)}}}$$

La solution générale est la somme de deux ondes planes progressives de célérité $c$, l'une vers les $x$ croissants, l'autre vers les $x$ décroissants :

$$\tilde P(x,t) = f\!\left(t - \frac{x}{c}\right) + g\!\left(t + \frac{x}{c}\right)$$

Ce sont des **ondes progressives**. Il s'agit d'une onde longitudinale de surpression couplée à la vitesse, de même nature qu'une onde acoustique ; en physiologie, c'est l'onde de pouls.

Si le sang est incompressible, $\chi_s = 0$ et l'expression devient :

$$c = \frac{1}{\sqrt{\rho_0\,D}}$$

Une célérité de l'ordre du mètre par seconde est très inférieure à celle du son dans le sang ($1{,}5\cdot10^{3}\ \mathrm{m\cdot s^{-1}}$, partie V). C'est donc l'élasticité de la paroi, et non la compressibilité du liquide, qui fixe la propagation ($D \gg \chi_s$), ce qui justifie de traiter le sang comme incompressible. Cette onde est celle que l'on perçoit en prenant le pouls : elle parvient au poignet avec un retard sensible sur le battement du cœur. Une artère plus rigide ($D$ plus faible) donne une célérité plus grande. Enfin, cette célérité n'est pas très grande devant la vitesse du sang dans l'aorte (Q5), ce qui limite la validité de l'approximation linéaire dans ce vaisseau.

## Partie V — Effet Doppler

La formule de l'effet Doppler est fournie : il faut l'appliquer deux fois, à l'aller puis au retour de l'onde ultrasonore.

### Q22

> [!INDICATION]
> Se demander ce que devient une onde acoustique à l'interface entre deux milieux d'impédances très différentes, comme l'air et la peau.

#### Solution
Sans gel, une mince couche d'air sépare la sonde de la peau. Or l'air et les tissus ont des impédances acoustiques très différentes : l'onde ultrasonore serait presque totalement réfléchie à l'interface. Le gel, dont l'impédance est proche de celle des tissus, chasse l'air et assure la transmission de l'onde vers le corps, à l'aller comme au retour (adaptation d'impédance).

### Q23

> [!INDICATION]
> Relier la norme du vecteur d'onde à la longueur d'onde, puis à la fréquence et à la célérité.

#### Solution
La direction du vecteur d'onde est la **direction de propagation de l'onde**, normale aux plans d'onde ; ici, elle va de la sonde vers l'artère. Sa norme est liée à la longueur d'onde $\lambda = c/f$ par $k = 2\pi/\lambda$ :

$$k = \frac{2\pi f}{c}$$

$$k = \frac{2\pi\times 4\cdot10^{6}}{1{,}5\cdot10^{3}} \approx 1{,}7\cdot10^{4}\ \mathrm{rad\cdot m^{-1}}$$

Cela correspond à une longueur d'onde $\lambda \approx 0{,}38\ \mathrm{mm}$.

### Q24

> [!INDICATION]
> Appliquer deux fois la formule de l'énoncé : sonde émettrice et globule récepteur, puis globule émetteur et sonde réceptrice.

> [!INDICATION]
> Le vecteur $\vec u_{ER}$ change de sens entre l'aller et le retour : soigner le signe des produits scalaires.

#### Solution
Premier trajet : l'émetteur est la sonde, fixe ($\vec v_E = \vec 0$), et le récepteur est le globule ($\vec v_R = V\,\vec u_x$). Le vecteur $\vec u_{ER}$, dirigé de la sonde vers le globule, a la direction de $\vec k$, donc $\vec u_{ER}\cdot\vec v_R = V\cos\theta$ :

$$\boxed{f' = f\left(1 - \frac{V\cos\theta}{c}\right)}$$

Second trajet : le globule réémet à la fréquence $f'$ avec $\vec v_E = V\,\vec u_x$, et la sonde, fixe, reçoit. Le vecteur $\vec u_{ER}$, dirigé du globule vers la sonde, est opposé à $\vec k$, donc $\vec u_{ER}\cdot\vec v_E = -V\cos\theta$ :

$$f'' = \frac{f'}{1 + \dfrac{V\cos\theta}{c}}$$

$$\boxed{f'' = f\,\frac{1 - \dfrac{V\cos\theta}{c}}{1 + \dfrac{V\cos\theta}{c}}}$$

> [!PIEGE]
> Au retour, le globule émet à la fréquence $f'$ qu'il a perçue, et non à la fréquence $f$ : les deux décalages se cumulent, d'où le facteur 2 de Q25.

### Q25

> [!INDICATION]
> Développer l'expression de $f''$ au premier ordre en $V/c$.

#### Solution
Pour $V \ll c$, au premier ordre en $V/c$ :

$$f'' \approx f\left(1 - \frac{2\,V\cos\theta}{c}\right)$$

$$\boxed{V = \frac{c\,(f - f'')}{2\,f\cos\theta}}$$

### Q26

> [!INDICATION]
> Utiliser l'expression approchée de Q25.

> [!INDICATION]
> Pour la mesure : le décalage est infime devant $f$. Penser à un montage qui fait apparaître la différence de deux fréquences voisines.

#### Solution
D'après Q25 :

$$\Delta f = -\frac{2\,f\,V\cos\theta}{c}$$

Dans l'aorte, $V = 1\ \mathrm{m\cdot s^{-1}}$ :

$$\Delta f = -\frac{2\times 4\cdot10^{6}\times 1\times\cos 45^\circ}{1{,}5\cdot10^{3}} \approx -3{,}8\cdot10^{3}\ \mathrm{Hz}$$

Dans un capillaire, $V = 10^{-3}\ \mathrm{m\cdot s^{-1}}$, le décalage est mille fois plus faible : **$\Delta f \approx -3{,}8\ \mathrm{kHz}$ dans l'aorte et $\Delta f \approx -3{,}8\ \mathrm{Hz}$ dans un capillaire.** Le décalage est négatif car, sur la figure 8, le globule s'éloigne de la sonde.

Mesure : $|\Delta f|$ est très petit devant $f$ (rapport de $10^{-3}$ à $10^{-6}$), on ne peut donc pas l'obtenir en mesurant séparément $f$ et $f''$. On réalise une détection hétérodyne : un multiplieur forme le produit du signal reçu, de fréquence $f''$, par le signal émis, de fréquence $f$. Ce produit contient les fréquences $f + f''$ (environ 8 MHz) et $|f'' - f|$. Un filtre passe-bas, de fréquence de coupure de quelques dizaines de kilohertz, ne conserve que la composante de fréquence $|\Delta f|$, que l'on mesure au fréquencemètre ou sur le spectre du signal (analyse de Fourier).

### Q27

> [!INDICATION]
> Se rappeler vers quelle extrémité du spectre visible est décalée la lumière d'une source qui s'éloigne.

#### Solution
Pour le physicien, un objet qui s'éloigne renvoie une onde de fréquence plus basse : en optique, le spectre est décalé vers les grandes longueurs d'onde, donc vers le rouge (c'est le « décalage vers le rouge » de la lumière des galaxies qui s'éloignent). Un objet qui se rapproche donne un décalage vers les hautes fréquences, donc vers le bleu. **Le code de l'échographie (bleu pour l'éloignement, rouge pour le rapprochement) est l'inverse de cette convention.**

### Q28

> [!INDICATION]
> Écrire le débit moyen comme le produit de deux grandeurs que le cœur peut modifier.

#### Solution
Le débit moyen est le produit du volume éjecté à chaque battement par la fréquence des battements. Si l'artère, rétrécie et rigide, ne permet plus d'augmenter le volume éjecté même sous une forte surpression (la résistance hydraulique varie comme $1/a^4$), il reste au cœur à **battre plus vite** : l'augmentation de la fréquence cardiaque maintient le débit.

## Problème 2 — Enrichissement de l'uranium

Trois parties indépendantes : un bilan de matière, le modèle de Bohr avec l'effet de la masse du noyau, puis le procédé de séparation par laser.

## Partie I — Quantité d'uranium à enrichir pour un rechargement annuel d'un quart du combustible

Deux conservations de la masse, puis un calcul d'ordre de grandeur sur le cœur d'un réacteur.

### Q29

> [!INDICATION]
> Écrire deux conservations : celle de la masse totale d'uranium et celle de la masse d'uranium 235.

#### Solution
La masse totale d'uranium est conservée :

$$F = P + W$$

La masse d'uranium 235, produit de la masse totale par l'enrichissement, l'est aussi :

$$N_F\,F = N_P\,P + N_W\,W$$

En éliminant $W = F - P$ :

$$F\,(N_F - N_W) = P\,(N_P - N_W)$$

$$\boxed{F = \frac{N_P - N_W}{N_F - N_W}\,P}$$

### Q30

> [!INDICATION]
> Enchaîner : puissance thermique, volume de combustible, masse d'oxyde, masse d'uranium, puis fraction renouvelée chaque année.

> [!INDICATION]
> La masse changée chaque année est le flux $P$ de la relation de Q29. Pour l'influence de $N_W$, étudier le sens de variation de $F$.

#### Solution
La puissance thermique est $P_{th} = P_e/\eta$, le volume de combustible $P_{th}/\varphi_V$, la masse d'oxyde $\rho_{UO_2}\,P_{th}/\varphi_V$ et la masse d'uranium en est la fraction $\alpha$. Un quart est renouvelé chaque année :

$$m_{CU} = \frac{\alpha\,\rho_{UO_2}\,P_e}{4\,\eta\,\varphi_V}$$

Avec $\rho_{UO_2} = 1{,}0\cdot10^{4}\ \mathrm{kg\cdot m^{-3}}$ et $\varphi_V = 3{,}3\cdot10^{8}\ \mathrm{W\cdot m^{-3}}$ :

$$m_{CU} = \frac{0{,}88\times 1{,}0\cdot10^{4}\times 1{,}0\cdot10^{9}}{4\times\frac{1}{3}\times 3{,}3\cdot10^{8}} \approx 2{,}0\cdot10^{4}\ \mathrm{kg}$$

**Il faut changer environ 20 t d'uranium par an** (le cœur contient 9,1 m³ de combustible, soit 91 t d'oxyde et 80 t d'uranium).

Le flux enrichi à produire chaque année est $P = m_{CU}$. Avec $N_W = 0{,}3\ \%$, la relation de Q29 donne :

$$F = \frac{3{,}7 - 0{,}3}{0{,}7 - 0{,}3}\times 20 = 170\ \mathrm{t}$$

**Il faut environ 170 t d'uranium naturel par an.**

Pour étudier l'influence de $N_W$, on dérive :

$$\frac{\mathrm dF}{\mathrm dN_W} = \frac{N_P - N_F}{(N_F - N_W)^2}\,P$$

Cette dérivée est positive car $N_P > N_F$ : $F$ est une fonction croissante de $N_W$. **Si $N_W$ diminue, la quantité $F$ diminue** (120 t pour $N_W = 0{,}1\ \%$). On extrait alors davantage d'uranium 235 de chaque tonne d'uranium naturel, au prix d'un travail de séparation plus important.

> [!PIEGE]
> Unités : $\varphi_V$ est donnée en W·cm⁻³ et $\rho_{UO_2}$ en g·cm⁻³. Tout convertir en unités SI, ou tout garder en centimètres cubes et en grammes, sans mélanger.

## Partie II — Énergies de liaison de l'électron de l'atome d'hydrogène

Mécanique du point en mouvement circulaire, quantification du moment cinétique, puis correction due au mouvement du noyau par la masse réduite.

### Q31

> [!INDICATION]
> Appliquer le principe fondamental de la dynamique à l'électron en mouvement circulaire sous l'effet de la seule force de Coulomb, et projeter sur $\vec e_r$.

#### Solution
Dans le référentiel du laboratoire, galiléen, l'électron n'est soumis qu'à la force de Coulomb exercée par le proton fixe :

$$\vec F = -\frac{e^2}{4\pi\varepsilon_0\,r^2}\,\vec e_r$$

Sur une trajectoire circulaire, l'accélération s'écrit $\vec a = -\dfrac{v^2}{r}\,\vec e_r + \dfrac{\mathrm dv}{\mathrm dt}\,\vec e_\theta$. La force étant radiale, $\dfrac{\mathrm dv}{\mathrm dt} = 0$ : le mouvement est uniforme. La projection du principe fondamental de la dynamique sur $\vec e_r$ donne :

$$m_e\,\frac{v^2}{r} = \frac{e^2}{4\pi\varepsilon_0\,r^2}$$

La vitesse est tangente à la trajectoire, dans le sens du mouvement :

$$\boxed{\vec v = \frac{e}{\sqrt{4\pi\varepsilon_0\,m_e\,r}}\,\vec e_\theta}$$

### Q32

> [!INDICATION]
> Exprimer l'énergie potentielle à l'aide de la relation obtenue en Q31, de façon à ne garder que $p$ et $m_e$.

#### Solution
L'énergie potentielle électrostatique, nulle à l'infini, vaut $E_p = -\dfrac{e^2}{4\pi\varepsilon_0\,r}$. D'après Q31, $m_e v^2 = \dfrac{e^2}{4\pi\varepsilon_0\,r}$, donc $E_p = -m_e v^2$. Avec $p = m_e v$ :

$$\begin{aligned}
E &= E_c + E_p\\
&= \frac{p^2}{2\,m_e} - \frac{p^2}{m_e}
\end{aligned}$$

$$\boxed{E = -\frac{p^2}{2\,m_e}}$$

L'énergie mécanique est négative : l'électron est dans un **état lié**. Il faut lui fournir l'énergie $|E|$ pour l'amener au repos à l'infini, où l'énergie est nulle.

### Q33

> [!INDICATION]
> Sur une orbite circulaire, le moment cinétique vaut $r\,p$ : en déduire $p$, puis l'énergie grâce à Q32.

> [!INDICATION]
> Pour exprimer $r_0$, reporter la vitesse de Q31 dans la condition de quantification.

#### Solution
Sur l'orbite circulaire, la vitesse est orthogonale au rayon : $L = r\,p$. La quantification $L = n\hbar$ impose $p = \dfrac{n\hbar}{r}$, d'où avec Q32 :

$$E = -\frac{n^2\hbar^2}{2\,m_e\,r^2}$$

Avec $r = r_0\,n^2$ :

$$\boxed{E = -\frac{E_0}{n^2}}$$

$$E_0 = \frac{\hbar^2}{2\,m_e\,r_0^2}$$

Il reste à exprimer $r_0$. En reportant la vitesse de Q31 dans $m_e\,r\,v = n\hbar$, on obtient $e\sqrt{\dfrac{m_e\,r}{4\pi\varepsilon_0}} = n\,\dfrac{h}{2\pi}$, soit :

$$r = \frac{\varepsilon_0\,h^2}{\pi\,m_e\,e^2}\,n^2$$

Donc $r_0 = \dfrac{\varepsilon_0\,h^2}{\pi\,m_e\,e^2}$ (numériquement $0{,}53\cdot10^{-10}\ \mathrm m$, conforme à l'énoncé), et :

$$\boxed{E_0 = \frac{m_e\,e^4}{8\,\varepsilon_0^2\,h^2}}$$

$$E_0 = \frac{9{,}1\cdot10^{-31}\times\left(1{,}6\cdot10^{-19}\right)^4}{8\times\left(\dfrac{1}{36\pi\cdot10^{9}}\right)^2\times\left(6{,}6\cdot10^{-34}\right)^2} \approx 2{,}2\cdot10^{-18}\ \mathrm J$$

**Soit $E_0 \approx 13{,}7\ \mathrm{eV}$** (valeur de référence : 13,6 eV).

> [!PIEGE]
> L'énoncé demande $E_0$ en fonction de $\varepsilon_0$, $h$, $m_e$ et $e$ : l'expression finale ne doit plus contenir $r_0$ ni $\hbar$.

### Q34

> [!INDICATION]
> Interpréter l'énergie qu'il faut fournir pour amener l'électron à l'infini, puis raisonner sur la distance au noyau quand $n$ augmente.

#### Solution
$|E|$ est l'**énergie de liaison** de l'électron : c'est l'énergie minimale à fournir pour arracher l'électron situé sur la couche $n$ et l'amener au repos à l'infini (énergie d'ionisation depuis ce niveau).

À $Z$ fixé, $|E|$ **décroît quand $n$ augmente** (comme $1/n^2$ pour l'hydrogène). L'électron est sur une orbite plus éloignée du noyau ($r = r_0\,n^2$), où l'attraction coulombienne est plus faible : il est moins lié et plus facile à arracher. $|E|$ tend vers zéro quand $n$ tend vers l'infini (électron libre).

### Q35

> [!INDICATION]
> Appliquer la condition de fréquence du second postulat entre les niveaux $n_i$ et $n_f$, avec $\nu = c/\lambda$.

#### Solution
L'électron passe du niveau $n_i$ au niveau $n_f < n_i$. D'après le second postulat, le photon émis, de fréquence $\nu = c/\lambda$, emporte la différence d'énergie :

$$\frac{h\,c}{\lambda} = E_{n_i} - E_{n_f}$$

$$\frac{h\,c}{\lambda} = E_0\left(\frac{1}{n_f^2} - \frac{1}{n_i^2}\right)$$

$$\boxed{\frac{1}{\lambda} = R\left[\frac{1}{n_f^2} - \frac{1}{n_i^2}\right]}$$

$$\boxed{R = \frac{E_0}{h\,c}}$$

La constante de Rydberg s'exprime en $\mathrm{m^{-1}}$. Avec la valeur de Q33, $R = \dfrac{2{,}2\cdot10^{-18}}{6{,}6\cdot10^{-34}\times3{,}0\cdot10^{8}} \approx 1{,}1\cdot10^{7}\ \mathrm{m^{-1}}$, en accord avec la valeur donnée.

### Q36

> [!INDICATION]
> Appliquer la formule de Q35, puis situer la longueur d'onde obtenue dans le spectre électromagnétique.

#### Solution
Pour $n_i = 3$ et $n_f = 2$, $\dfrac{1}{\lambda_\alpha} = R\left(\dfrac{1}{4} - \dfrac{1}{9}\right)$, soit :

$$\lambda_\alpha = \frac{36}{5\,R}$$

$$\lambda_\alpha = \frac{36}{5\times 1{,}1\cdot10^{7}} \approx 6{,}5\cdot10^{-7}\ \mathrm m$$

**Soit $\lambda_\alpha \approx 655\ \mathrm{nm}$** : c'est une raie rouge, dans le visible (400 à 800 nm). Le second postulat relie les écarts entre niveaux d'énergie aux fréquences rayonnées ; pour l'hydrogène (série de Balmer), ces fréquences appartiennent au domaine optique et rendent compte des raies observées, d'où le nom de postulat optique.

### Q37

> [!INDICATION]
> L'énergie est proportionnelle à la masse qui intervient dans $E_0$ : remplacer $m_e$ par $\mu$ revient à multiplier $E$ par $\mu/m_e$.

> [!INDICATION]
> Développer $\mu/m_e$ au premier ordre en $m_e/m_N$.

#### Solution
L'énergie est proportionnelle à la masse ($E_0 \propto m_e$). En remplaçant $m_e$ par $\mu$, l'énergie du niveau $n$ devient $\dfrac{\mu}{m_e}\,E$, où $E = -E_0/n^2$ est l'énergie calculée avec le noyau fixe. Comme $m_e \ll m_N$ :

$$\frac{\mu}{m_e} = \frac{1}{1 + \dfrac{m_e}{m_N}} \approx 1 - \frac{m_e}{m_N}$$

On en déduit $E_H \approx \left(1 - \dfrac{m_e}{m_p}\right)E$ et $E_D \approx \left(1 - \dfrac{m_e}{m_d}\right)E$, puis par différence :

$$\boxed{E_D - E_H \approx \left(\frac{1}{m_p} - \frac{1}{m_d}\right)m_e\,E}$$

Pour $n = 1$, $E = -E_0$ :

$$E_D - E_H \approx \left(5{,}4\cdot10^{-4} - 2{,}7\cdot10^{-4}\right)\times(-13{,}7\ \mathrm{eV})$$

**Soit $E_D - E_H \approx -3{,}7\cdot10^{-3}\ \mathrm{eV}$** : le niveau fondamental du deutérium est légèrement plus bas, l'électron y est un peu plus lié.

### Q38

> [!INDICATION]
> La longueur d'onde est inversement proportionnelle à la constante de Rydberg, donc à la masse réduite : former le rapport des deux longueurs d'onde.

#### Solution
D'après Q35, $1/\lambda$ est proportionnel à $R$, donc à $E_0$, donc à la masse réduite : $\lambda \propto 1/\mu$.

$$\begin{aligned}
\frac{\lambda_{\alpha,H} - \lambda_{\alpha,D}}{\lambda_{\alpha,H}} &= 1 - \frac{\mu_H}{\mu_D}\\
&= 1 - \frac{1 + m_e/m_d}{1 + m_e/m_p}\\
&\approx \frac{m_e}{m_p} - \frac{m_e}{m_d}
\end{aligned}$$

$$\boxed{\frac{\lambda_{\alpha,H} - \lambda_{\alpha,D}}{\lambda_{\alpha,H}} \approx 2{,}7\cdot10^{-4}}$$

Cela représente $\lambda_{\alpha,H} - \lambda_{\alpha,D} \approx 0{,}18\ \mathrm{nm}$ pour $\lambda_\alpha \approx 655\ \mathrm{nm}$. L'écart est très faible, mais mesurable avec un spectromètre de bonne résolution (pouvoir de résolution de l'ordre de 4 000). Les raies d'un élément dépendent donc légèrement de la masse du noyau : c'est ce décalage isotopique qu'exploite le procédé SILVA.

## Partie III — Procédé SILVA

Mouvement d'un électron dans un champ magnétique uniforme, bilan d'énergie d'un changement d'état, puis photons et sélectivité isotopique.

### Q39

> [!INDICATION]
> Écrire la force magnétique en $H$ et imposer qu'elle pointe vers le centre $O$, en tenant compte du signe de la charge.

> [!INDICATION]
> La force magnétique ne travaille pas : en déduire la nature du mouvement.

#### Solution
L'électron, de charge $-e$, subit la force magnétique $\vec F = -e\,\vec v\wedge\vec B$. En $H$, d'abscisse positive, la vitesse est $v_H\,\vec e_y$ et la force doit être dirigée vers le centre $O$ de la trajectoire, donc selon $-\vec e_x$. En posant $\vec B = B_z\,\vec e_z$ et comme $\vec e_y\wedge\vec e_z = \vec e_x$ :

$$\vec F = -e\,v_H\,B_z\,\vec e_x$$

Il faut donc $B_z > 0$ : **le champ $\vec B = B\,\vec e_z$ a le sens de $\vec e_z$** (il sort du plan de la figure 13).

La force magnétique, orthogonale à la vitesse, ne travaille pas : la norme de la vitesse reste égale à $v_H$ (en particulier $v_I = v_H$). Le mouvement est circulaire uniforme et le principe fondamental de la dynamique, projeté sur la direction radiale, donne :

$$m_e\,\frac{v_H^2}{R} = e\,v_H\,B$$

$$\boxed{R = \frac{m_e\,v_H}{e\,B}}$$

> [!PIEGE]
> La charge de l'électron est négative : le sens de $\vec B$ est l'opposé de celui que l'on trouverait pour une charge positive.

### Q40

> [!INDICATION]
> Faire un bilan d'énergie sur l'uranium du creuset en régime permanent : à quoi sert la puissance apportée par les électrons ?

#### Solution
En régime permanent, l'uranium du creuset est déjà à sa température de vaporisation : l'énergie qu'il reçoit ne sert qu'au changement d'état. Le creuset est adiabatique et les électrons n'interagissent pas avec la vapeur : toute la puissance du faisceau est cédée au métal. Le bilan d'enthalpie pendant $\mathrm dt$, où la masse $\dot m\,\mathrm dt$ est vaporisée, s'écrit $P_e\,\mathrm dt = \dot m\,\mathrm dt\,l_v$ :

$$\boxed{P_e = \dot m\,l_v}$$

$$P_e = \frac{10}{3600}\times 2{,}0\cdot10^{6} \approx 5{,}6\cdot10^{3}\ \mathrm W$$

**Le canon à électrons fournit environ 5,6 kW.**

### Q41

> [!INDICATION]
> Le photon doit ioniser l'uranium 235 sans ioniser l'uranium 238 : encadrer son énergie, puis utiliser la relation de Planck-Einstein.

#### Solution
Le photon doit ioniser un atome d'uranium 235 sans ioniser un atome d'uranium 238 : son énergie $E$ doit être comprise entre 6,180 eV et 6,194 eV. Avec $E = hc/\lambda$ :

$$\lambda = \frac{h\,c}{E}$$

$$\lambda = \frac{6{,}6\cdot10^{-34}\times3{,}0\cdot10^{8}}{6{,}180\times1{,}6\cdot10^{-19}} \approx 2{,}0\cdot10^{-7}\ \mathrm m$$

**La longueur d'onde vaut environ 200 nm : elle appartient au domaine ultraviolet.**

### Q42

> [!INDICATION]
> Comparer l'écart entre les deux énergies d'ionisation à la largeur spectrale tolérable pour la source.

#### Solution
La finesse spectrale désigne la très faible largeur du spectre d'émission : un laser est quasi monochromatique, tous ses photons ont pratiquement la même énergie. Or les deux énergies d'ionisation ne diffèrent que de 0,014 eV, soit un écart relatif :

$$\frac{\Delta E}{E} = \frac{0{,}014}{6{,}18} \approx 2{,}3\cdot10^{-3}$$

La largeur spectrale de la source doit donc être nettement inférieure à $\Delta\lambda = \lambda\,\Delta E/E \approx 0{,}45\ \mathrm{nm}$ autour de 200 nm. Seul un laser permet ainsi d'ioniser sélectivement l'uranium 235 ; une source à spectre plus large ioniserait aussi l'uranium 238.

### Q43

> [!INDICATION]
> Déterminer le signe de la charge d'un atome qui vient d'être ionisé.

#### Solution
Un atome d'uranium 235 ionisé a perdu un électron : c'est un ion positif. Le champ électrique des plaques polarisées négativement l'attire vers elles ($\vec F = q\,\vec E$ avec $q > 0$), ce qui l'extrait du jet de vapeur et permet de le recueillir. Les atomes d'uranium 238, restés neutres, ne sont pas déviés et poursuivent leur ascension jusqu'au toit pauvre.

## Bilan

- **Méthodes à retenir** : analyse dimensionnelle pour former une puissance (Q2) ; lecture d'une loi de puissance sur un graphe log-log (Q4) ; simplification de l'équation de Navier-Stokes par les symétries, puis séparation des variables (Q9, Q11) ; analogie entre résistance hydraulique et résistance électrique (Q12, Q13) ; extremum sous contrainte (Q14, Q15) ; linéarisation à l'ordre 1 et élimination d'un champ par dérivées croisées (Q18 à Q21) ; double application de la formule Doppler (Q24) ; bilans de matière et d'énergie (Q19, Q29, Q40).
- **Prérequis à revoir** : nombre de Reynolds et écoulement de Poiseuille ; équation d'Euler et bilan de masse ; équation de d'Alembert et ondes progressives ; mouvement circulaire dans un champ de force centrale ; modèle de Bohr et relation de Planck-Einstein ; mouvement d'une charge dans un champ magnétique uniforme.
- **Questions transposables** : le profil de Poiseuille et la résistance hydraulique (Q10 à Q13), l'onde de pression dans un tube élastique (Q18 à Q21), la vélocimétrie Doppler avec détection hétérodyne (Q24 à Q26) et les niveaux d'énergie de l'atome d'hydrogène avec la masse réduite (Q31 à Q38) se retrouvent dans de nombreux sujets.
- **Résultats numériques** : 4,8 L par minute ; 5 W·kg⁻¹ ; $Re \approx 10^4$ dans l'aorte ; $k \approx 1{,}7\cdot10^{4}$ rad·m⁻¹ ; $|\Delta f| \approx 3{,}8$ kHz dans l'aorte et 3,8 Hz dans un capillaire ; 20 t d'uranium enrichi et 170 t d'uranium naturel par an ; $E_0 \approx 13{,}7$ eV ; $\lambda_\alpha \approx 655$ nm ; écart relatif de $2{,}7\cdot10^{-4}$ entre hydrogène et deutérium ; 5,6 kW ; 200 nm.
