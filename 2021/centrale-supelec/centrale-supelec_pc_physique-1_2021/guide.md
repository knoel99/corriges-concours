# Centrale-Supélec PC — Physique 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bf51506896c96eadc948f8a7d4e6040d97f49d14#diff-813223edd6869189be2ea43ee95b14c9b31a93442d8c953f95950f9b1cdb38e9) |

## Présentation du sujet

Comment une photographie de franges renseigne-t-elle sur un écoulement ? Deux usages de l’image sont à distinguer : les positions des franges permettent de **mesurer l’épaisseur** du film ; les variations de cette épaisseur permettent ensuite de **visualiser les tourbillons**. Le sujet relie ces observations à quatre ensembles de notions :

| Partie | Questions | Travail principal |
|---|---|---|
| I | Q1–Q11 | Passer d’un tracé de rayons à une différence de phase, puis d’une suite de franges à une loi d’épaisseur. |
| II | Q12–Q15 | Interpréter Navier–Stokes et établir l’équation de transport de la vorticité. |
| III | Q16–Q38 | Résoudre deux problèmes de diffusion sinusoïdale ; identifier le terme responsable d’une vitesse moyenne. |
| IV | Q39–Q41 | Relier période et espacement des tourbillons ; tester une corrélation et l’utiliser dans un problème inverse. |

**Organisation possible des 4 heures :** 60 minutes pour I, 20 pour II, 110 pour III, 35 pour IV et 15 pour la relecture. Q7, Q12–Q13, Q20–Q21, Q29 et Q39 sont des points d’entrée courts. La difficulté se concentre dans le choix des grandeurs à représenter en Q11, les changements d’approximation en Q31–Q36 et l’hypothèse d’advection en Q41. Garder du temps pour ces raisonnements plutôt que pour un tracé à l’échelle de rayons dont seules les directions importent.

## Partie I — Interféromètre de Michelson et épaisseur d’une lame de savon

Deux miroirs parallèles sélectionnent des **directions** de même phase ; deux surfaces faiblement inclinées sélectionnent des **épaisseurs** de même phase. Cette distinction décide à la fois du montage d’observation et de l’interprétation des photographies.

**I.A — Interféromètre de Michelson**

### Q1
> [!INDICATION]
> Partir d’un seul rayon sur la séparatrice. Pour chacune de ses deux voies, distinguer l’opération effectuée sur la séparatrice à l’aller de celle effectuée au retour.

> [!INDICATION]
> Pour superposer les bras sur le papier, construire le symétrique par rapport à la séparatrice du miroir atteint par transmission.

#### Solution

Sur la figure A, le rayon incident coupe la séparatrice $L$ en $J$. Le rayon réfléchi atteint le miroir du haut et le rayon transmis atteint le miroir de droite.

Avec $\ell_i$ la distance de $J$ au miroir $M_i$ et $u=\tan\theta$, on obtient les deux points d’impact.

$$\begin{aligned}
A_1&=(\ell_1u,\ell_1),\\
A_2&=(\ell_2,\ell_2u).
\end{aligned}$$

Après réflexion sur chaque miroir, on trace les retours jusqu’à leurs intersections respectives $S_1$ et $S_2$ avec la séparatrice, portée par la droite $y=x$.

Pour la voie 1, on prolonge le segment $A_1S_1$ par transmission. Pour la voie 2, on réfléchit le segment $A_2S_2$ sur $L$. Les deux sorties sont dirigées suivant $\sin\theta\,\vec e_x-\cos\theta\,\vec e_y$.

```text
                                                        ╱
         ───────────────────────A₁─────────M₁        ╱
                                ·
                              ↗  ·                ╱
                                 ·             ╱                     M₂
                             ·    ·         ╱                        │
                                   ·     ╱S₂······                   │
                            ·      ·  ╱    ·      ·····↖···          │
                                    S₁     ·               ··········A₂
                          ·        ╱·       ·               ·········│
                                ╱    ·      ··   ····↗······         │
                         ·   ╱        · ·········                    │
                          ╱  ···········      ·                      │
                    ····J····          ·       ·                     │
         ······↗····                    ·      ·
 ········           ╱                   ·       ·
                 ╱                       ·      ·
              ╱                           ↘ 1    ↘ 2
           L
```

Pour construire la lame équivalente, réfléchir par rapport à $L$ **le trajet $J\to A_2\to S_2$**. Le rayon incident dans ce trajet déplié prolonge le rayon qui monte vers $M_1$. Comme $L$ est à 45°, $M'_2$, image du miroir vertical $M_2$, est horizontal. Le retour déplié se prolonge suivant la voie 2 réellement observée.

```text
                         A₂′
M₂′ ─────────────────────●─────────────────  ↑
                      ↗     ↘                │ e
M₁  ───────────────●───────────↘───────────  ↓
                  A₁  ↘           ↘  sortie 2
               ↗         ↘  sortie 1
          même rayon incident
```

Sur la figure A, $M'_2$ est plus loin de $J$ que $M_1$. Les normales étant parallèles, les deux rayons réfléchis ont la même direction. Le dépliement conserve les distances des miroirs à $J$. La séparation entre les plans est donc

$$\boxed{e=|\ell_2-\ell_1|}$$

### Q2
> [!INDICATION]
> Choisir une surface de comparaison des phases **après** les deux réflexions. Quelle doit être son orientation pour des émergents parallèles ?

> [!INDICATION]
> Sur le plan du miroir proche, marquer les deux intersections du trajet qui passe par le miroir éloigné. Une projection de leur séparation intervient dans la différence de marche.

#### Solution

On fixe une direction incidente, ce qui revient à considérer une onde plane issue d’une source à l’infini. Pour comparer les phases des deux rayons émergents, on remonte par retour inverse de la lumière depuis leur point de rencontre à l’infini. Les fronts de l’onde plane rétrograde sont perpendiculaires aux rayons d’après le théorème de Malus. L’un de ces plans permet donc de terminer les deux trajets optiques sur des points équivalents en phase pour l’observation.

Notons $A$ la première intersection avec le plan proche, $B$ la réflexion sur le plan éloigné et $C$ le retour dans le plan proche.

En indice 1, le trajet $ABC$ a pour longueur $2e/\cos\theta$. Le rayon réfléchi dès $A$ parcourt lui aussi une certaine distance avant d’atteindre le plan de comparaison passant par $C$.

La distance entre $A$ et $C$ est $2e\tan\theta$. Sa projection sur le rayon réfléchi en $A$ vaut $AC\sin\theta$. La différence cherchée est donc

$$\begin{aligned}
\delta&=\frac{2e}{\cos\theta}-2e\tan\theta\sin\theta\\
&=\frac{2e}{\cos\theta}(1-\sin^2\theta).
\end{aligned}$$

$$\boxed{\delta=2e\cos\theta}$$

Le choix de la voie de référence ne change que le signe. À incidence normale on retrouve l’aller-retour $2e$.

> [!PIEGE]
> $2e/\cos\theta$ est bien la longueur d’un trajet, mais pas la différence de deux trajets terminés sur le même plan d’onde.

### Q3
> [!INDICATION]
> Avec une source étendue, chercher où se rejoignent les deux rayons provenant d’un même rayon incident. Quel plan d’une lentille donne accès aux directions de sortie ?

#### Solution

Pour chaque rayon incident, les deux rayons à faire interférer sortent parallèles. Ils se rejoignent à l’infini. Plus précisément, des contributions issues de différents points de la source peuvent s’ajouter sans brouiller la figure si on les trie par direction : pour une même direction, Q2 donne la même différence de marche. Les interférences sont **localisées à l’infini**.

On place une lentille convergente après l’interféromètre. Un faisceau parallèle faisant l’angle $\theta$ avec l’axe converge au point $P_\theta$ de son plan focal image. L’écran doit contenir ce plan.

```text
source étendue → condenseur → miroirs du Michelson
                                     ↓  sortie ; plusieurs directions θ
                             lentille de focale f′
                                     ↓  f′
                        écran :       F′────────Pθ
                                     axe    r
```

Dans les conditions usuelles d’observation, $r=f'\tan\theta$. On prend par exemple la focale de $1\,\mathrm m$ pour bien séparer les anneaux, sous réserve que le champ tienne sur l’écran. Le condenseur sert ici à éclairer les miroirs avec un éventail d’inclinaisons, pas à imposer une unique onde plane.

> [!METHODE]
> Avant de placer l’écran, décider ce que l’on veut séparer : une direction correspond à un point du plan focal ; un point d’un objet correspond à un point de son plan image.

### Q4
> [!INDICATION]
> Écrire la condition d’interférence constructive. Faire varier l’azimut du rayon sans changer son angle avec la normale.

#### Solution

Pour deux ondes de même éclairement $I_0$, l’éclairement total vaut $2I_0(1+\cos\Delta\phi)$. Avec le choix usuel d’une phase instrumentale constante nulle, la phase est $2\pi\delta/\lambda_0$. Les directions brillantes satisfont donc

$$2e\cos\theta=m\lambda_0$$

À ordre $m$ fixé, seul l’angle avec la normale est imposé. Toutes les directions d’azimut différent ayant cet angle sont sur un même cône. Leurs points images sont tous à la même distance $f'\tan\theta$ de $F'$. On obtient **un anneau brillant par inclinaison constructive** ; le même raisonnement donne les anneaux sombres pour un ordre demi-entier. Un déphasage instrumental constant décale les ordres sans modifier la symétrie circulaire.

### Q5
> [!INDICATION]
> Le contact optique correspond à la coïncidence de deux plans équivalents. Quelle commande change leur distance sans modifier leur parallélisme ?

> [!INDICATION]
> Suivre un anneau brillant d’ordre fixé pendant un petit déplacement d’essai. Raisonner sur son angle, non sur l’éclairement du seul centre.

#### Solution

Il faut **translater** un miroir dans la direction normale à sa surface. Une rotation transformerait la lame à faces parallèles en coin d’air. Comme on ne connaît pas nécessairement le signe de la différence des longueurs des bras, on essaie un sens et on observe les anneaux.

Pour un anneau brillant donné, le produit $e\cos\theta$ est constant. Lorsque $e$ diminue, $\cos\theta$ augmente : l’anneau se rapproche du centre et y disparaît à $\theta=0$. **On continue dans le sens où les anneaux rentrent.** S’ils sortent du centre, on inverse la translation. Dans un champ angulaire donné, l’intervalle des ordres visibles diminue en même temps que $e$.

À la coïncidence des plans, il n’y a plus aucune dépendance angulaire de la phase. C’est la **teinte plate**, d’éclairement $4I_0$ dans la convention de Q4. Le critère géométrique est l’uniformité, et non une valeur absolue de luminosité indépendante de la séparatrice.

### Q6
> [!INDICATION]
> Cette fois, à incidence presque fixée, quelle grandeur varie d’un point à l’autre des miroirs ? En déduire sur quoi faire la mise au point.

#### Solution

La grandeur qui varie est l’épaisseur du coin d’air. Elle est constante sur chaque droite parallèle à son arête. Pour une source étendue éclairant au voisinage de l’incidence normale, la surface de localisation est **au voisinage du plan des miroirs**. On y observe les franges d’égale épaisseur.

On éclaire les miroirs avec un faisceau dont les inclinaisons sont suffisamment voisines de la normale pour garder un bon contraste. Pour projeter les franges, on dispose une lentille convergente de sorte que **les miroirs et l’écran soient conjugués**. On peut vérifier la mise au point sur un repère du plan d’un miroir. Le réglage de Q3, écran au foyer image, ne réalise pas cette conjugaison.

### Q7
> [!INDICATION]
> Comparer deux franges consécutives de même nature. De combien leurs phases diffèrent-elles ?

#### Solution

Soient deux brillantes aux abscisses $x$ et $x+i$, l’abscisse étant perpendiculaire à l’arête. Leur phase varie de $2\pi$ en valeur absolue, donc leur différence de marche de $\lambda_0$. Le modèle linéaire du coin d’air donne

$$2n|\alpha|i=\lambda_0$$

$$\boxed{i=\frac{\lambda_0}{2|\alpha|}\quad\text{dans l’air}}$$

À orientation de l’arête inchangée, les franges restent parallèles à elles-mêmes. Augmenter l’ouverture du coin les rapproche ; la diminuer les écarte. Il s’agit de l’interfrange **sur les miroirs** ; sur un écran conjugué, il est multiplié par la valeur absolue du grandissement.

**I.B — Interférences sur la lame de savon et drainage**

### Q8
> [!INDICATION]
> Reprendre la construction de Q2, mais distinguer angle intérieur et angle extérieur. Recenser ensuite les deux réflexions : se font-elles toutes deux vers un milieu plus réfringent ?

#### Solution

Le rayon qui s’enfonce dans le film y effectue un aller-retour, avec un angle intérieur $\theta_r$. Le chemin optique correspondant est $2ne/\cos\theta_r$. Le décalage à la sortie vaut $2e\tan\theta_r$ et il faut retrancher sa projection dans l’air, comme en Q2. La loi de Snell-Descartes donne $\sin\theta=n\sin\theta_r$. Par conséquent :

$$\begin{aligned}
\delta_{\mathrm{geom}}&=\frac{2ne}{\cos\theta_r}-2e\tan\theta_r\sin\theta\\
&=2ne\cos\theta_r.
\end{aligned}$$

Il y a **une seule réflexion avec changement de phase de $\pi$**, celle du rayon réfléchi sur l’interface air–film. L’autre réflexion va du film vers l’air. Comme $\pi$ et $-\pi$ sont équivalents modulo $2\pi$, on peut ajouter $\pi$ à la phase géométrique. En incidence quasi normale :

$$\boxed{\Delta\phi\simeq\frac{2\pi}{\lambda_0}\left(2ne+\frac{\lambda_0}{2}\right)\pmod{2\pi}}$$

> [!PIEGE]
> À épaisseur nulle, cette phase prévoit une frange **sombre en réflexion**. Partir d’une brillante à épaisseur nulle décalerait toutes les épaisseurs de Q11.

### Q9
> [!INDICATION]
> Une suite de brillantes est une graduation de l’épaisseur. Que signifie le rapprochement de deux graduations successives sur la photographie ?

#### Solution

À incidence et indice fixés, deux brillantes consécutives sont séparées par **le même incrément d’épaisseur**, $\lambda_0/(2n)$. Dans un coin d’angle constant, l’épaisseur est une fonction affine de la position : les franges devraient être à distance constante les unes des autres.

Sur la figure 6, les franges sont presque horizontales et se resserrent vers le bas. Le même incrément d’épaisseur est donc acquis sur une plus petite distance verticale. En notant $h=H-z$ la distance descendante, **$e$ croît avec $h$ et sa pente moyenne entre franges augmente**. Le profil s’écarte ainsi de celui d’un coin d’angle constant.

### Q10
> [!INDICATION]
> Tester séparément le sens de variation de l’épaisseur et celui de sa pente. Lequel des deux est renseigné par l’interfrange ?

#### Solution

À temps fixé, écrivons la loi proposée sous la forme $e=C\sqrt h$, avec $C>0$. L’épaisseur est bien plus forte en bas qu’en haut : c’est un premier accord. En revanche,

$$\frac{\partial e}{\partial h}=\frac{C}{2\sqrt h}$$

Cette pente est grande près du haut et décroît quand on descend. Pour ajouter la même épaisseur, il faudrait parcourir **une distance de plus en plus grande** : c’est l’inverse des franges observées. La loi en racine carrée est donc en défaut sur le profil, malgré le bon sens de variation de $e$. Elle prévoit aussi un amincissement en $t^{-1/2}$ ; une observation à temps fixé ne départage pas les lois temporelles.

### Q11
> [!INDICATION]
> Avant de prendre un logarithme, convertir le numéro de brillante en épaisseur à l’aide de la phase de Q8.

> [!INDICATION]
> Choisir deux axes qui rendent affine la loi de puissance. Des unités de référence fixes permettent de prendre les logarithmes de nombres sans dimension.

#### Solution

Au sommet, la loi à tester donne $e=0$ pour un exposant positif. La première brillante est obtenue lorsque le trajet géométrique intérieur apporte le demi-tour de phase qui manquait pour être en phase. Plus généralement :

$$2ne_m+\frac{\lambda_0}{2}=m\lambda_0$$

L’intervalle en épaisseur entre brillantes est $\lambda_0/(2n)\simeq214\,\mathrm{nm}$ ; la première est à la **moitié** de cet intervalle. Ainsi $2ne_m/\lambda_0=m-1/2$, et non $m$.

La loi $e=K h^\beta$ prédit une droite de pente $\beta$ si l’on met en abscisse $X=\ln[h/(1\,\mathrm{cm})]$ et en ordonnée $Y=\ln(2ne/\lambda_0)$. On gradue ainsi les axes sur le quadrillage de la figure B.

| Rang $m$ | $h$ (cm) | $X$ | $Y$ |
|---:|---:|---:|---:|
| 1 | 0,5 | −0,693 | −0,693 |
| 2 | 0,9 | −0,105 | 0,405 |
| 3 | 1,3 | 0,262 | 0,916 |
| 4 | 1,6 | 0,470 | 1,253 |
| 5 | 1,8 | 0,588 | 1,504 |
| 6 | 2,0 | 0,693 | 1,705 |
| 7 | 2,2 | 0,788 | 1,872 |
| 8 | 2,4 | 0,875 | 2,015 |

Les points mesurés sont marqués par ● et la droite ajustée par ·.

```text
     Y
     ↑
     │                                   ··
 2,0 │                                 ·●
     │                              ●·●
     │                            ●·
     │                          ··
     │                       ··●
 1,0 │                     ●·
     │                   ··
     │                ···
     │              ●·
     │            ··
 0,0 │         ···
     │       ··
     │     ··
     │  ●··
−0,8 │··
     └┬───────┬───────┬───────┬───────┬───┬→ X
      −0,8    −0,4    0       0,4     0,8 1,0
```

Les points s’alignent approximativement. La pente entre les deux points extrêmes vaut environ $2{,}71/1{,}57\simeq1{,}73$. L’ajustement de tous les points donne $Y\simeq1{,}71X+0{,}51$. Compte tenu de la précision des positions :

$$\boxed{\beta\simeq1{,}7}$$

Le fait que $\beta>1$ retrouve le resserrement des franges vers le bas. On teste la loi **sur la plage mesurée**, sans la valider à tout instant ni jusqu’aux bords. Le dernier rang donne $e_8\simeq1{,}6\,\mu\mathrm m$ : l’indication « environ $1\,\mu\mathrm m$ » caractérise l’échelle des épaisseurs, mais ne peut pas servir de borne stricte pour ce tableau.

> [!METHODE]
> Une multiplication de toutes les épaisseurs par une constante déplace la droite en ordonnée sans modifier sa pente. Une erreur **additive** sur le rang des franges, elle, change la pente après passage au logarithme.

## Partie II — Caractéristiques des écoulements bi-dimensionnels

On passe d’une observation d’épaisseur à un modèle de vitesse dans le plan. **Rappel :** la dérivée particulaire suit une parcelle de fluide ; prendre le rotationnel de l’équation de la dynamique permet, pour un fluide homogène, d’éliminer la pression.

### Q12
> [!INDICATION]
> Comparer ce que mesure une sonde immobile et ce qu’éprouve une particule transportée par le courant.

#### Solution

On déduit l’**accélération locale** $\partial_t\vec v$ de la variation temporelle de la vitesse mesurée par une sonde immobile. Une particule, elle, change de point pendant la mesure. Pour sa trajectoire $\vec r(t)$, on dérive la fonction composée $\vec v(\vec r(t),t)$ avec $d\vec r/dt=\vec v$ :

$$\frac{D\vec v}{Dt}=\partial_t\vec v+(\vec v\cdot\nabla)\vec v$$

Le deuxième terme est **l’accélération convective** : il tient aux variations spatiales de la vitesse échantillonnées par la particule. Ainsi, dans un écoulement stationnaire qui tourne autour d’un obstacle, la sonde peut toujours indiquer le même vecteur tandis que la vitesse d’une particule change de direction.

### Q13
> [!INDICATION]
> Le membre de gauche est une masse volumique multipliée par une accélération. En déduire la nature et l’unité de chacun des termes à droite.

#### Solution

Il s’agit de trois **densités volumiques de force**, exprimées en $\mathrm{N\,m^{-3}}$. Le terme $\vec f_v$ regroupe les forces exercées directement dans le volume, rapportées à l’unité de volume, par exemple $\rho\vec g$ pour la pesanteur. Les deux autres termes proviennent de forces qui s’exercent sur la **surface** d’une petite parcelle, puis que l’on rapporte à son volume :

- $-\nabla P$ décrit le déséquilibre des pressions d’un côté à l’autre ; la résultante pousse vers les basses pressions ;
- $\eta\Delta\vec v$ décrit le déséquilibre des contraintes visqueuses dues aux gradients de vitesse, dans les hypothèses de l’énoncé.

Une pression uniforme peut être élevée mais ne donne aucune résultante de pression sur une parcelle fermée.

### Q14
> [!INDICATION]
> Utiliser la deuxième écriture de Navier–Stokes fournie. Isoler la dérivée temporelle et prendre le rotationnel.

> [!INDICATION]
> Dans le développement du rotationnel d’un produit vectoriel, deux divergences apparaissent. Elles s’annulent pour deux raisons différentes.

#### Solution

Dans les hypothèses demandées, le fluide est homogène et l’équation se réécrit

$$\partial_t\vec v=\vec v\times\vec\Omega-\nabla\left(\frac P\rho+\frac{v^2}{2}\right)$$

Le gradient disparaît sous l’action du rotationnel, d’où $\partial_t\vec\Omega=\nabla\times(\vec v\times\vec\Omega)$. Le formulaire donne

$$\nabla\times(\vec v\times\vec\Omega)=\vec v\,(\nabla\cdot\vec\Omega)-\vec\Omega\,(\nabla\cdot\vec v)+(\vec\Omega\cdot\nabla)\vec v-(\vec v\cdot\nabla)\vec\Omega$$

La divergence de la vitesse s’annule par **incompressibilité** ; celle de la vorticité s’annule parce que **la divergence d’un rotationnel est nulle**. En ramenant le transport par $\vec v$ au premier membre :

$$\boxed{\frac{D\vec\Omega}{Dt}=(\vec\Omega\cdot\nabla)\vec v}$$

L’élimination de la pression a utilisé la constance de $\rho$ pour écrire sa contribution comme un gradient.

### Q15
> [!INDICATION]
> Identifier la petite dimension du film dans les coordonnées de la figure 6. Écrire les composantes d’une vitesse strictement plane, puis son rotationnel.

#### Solution

L’épaisseur est d’ordre micrométrique, pour une hauteur de $5{,}0\,\mathrm{cm}$. Le rapport des deux longueurs est d’ordre $10^{-5}$. Les tourbillons étudiés ont des dimensions dans le plan grandes devant l’épaisseur. On décrit leur vitesse par une **vitesse plane représentative de l’épaisseur**, en négligeant la composante normale et la dépendance en $y$. Cela ne signifie pas qu’un éventuel profil microscopique de drainage a été mesuré et trouvé uniforme.

Dans ce modèle, les composantes non nulles possibles sont $v_x(x,z,t)$ et $v_z(x,z,t)$. Leur rotationnel est normal au film :

$$\vec\Omega=(\partial_z v_x-\partial_x v_z)\,\vec e_y$$

L’opérateur $\vec\Omega\cdot\nabla$ ne dérive donc que dans la direction où la vitesse ne varie pas. Il s’ensuit

$$\boxed{(\vec\Omega\cdot\nabla)\vec v=\vec 0}$$

> [!PIEGE]
> L’absence d’étirement n’est pas l’absence de vorticité. Un tourbillon plan possède bien une vorticité, perpendiculaire au plan.

## Partie III — Couche limite oscillante et écoulement redressé

La partie A étudie jusqu’où pénètre une excitation oscillante. La partie B pose une autre question : **après moyenne sur une période, que reste-t-il ?** Un terme petit dans le bilan instantané peut être le premier terme non nul du bilan moyen.

**III.A — Diffusion de la vorticité dans une couche limite oscillante au voisinage d’une plaque plane et infinie, analogie électromagnétique**

### Q16
> [!INDICATION]
> Dans un bon conducteur, comparer le courant de conduction au courant de déplacement. Ne pas supprimer pour autant l’induction de Faraday.

> [!INDICATION]
> Pour éliminer le champ magnétique, appliquer un rotationnel à Maxwell–Faraday et utiliser la neutralité locale.

#### Solution

La conductivité est réelle et uniforme : $\vec j=\sigma_0\vec E$. Dans l’approximation quasi stationnaire utilisée ici, le courant de déplacement est négligé devant le courant de conduction, ce qui correspond à $\varepsilon_0\omega\ll\sigma_0$ dans le modèle usuel. Les équations sont :

$$\begin{aligned}
\nabla\cdot\vec E&=0 &&\text{(neutralité locale)},\\
\nabla\cdot\vec B&=0,\\
\nabla\times\vec E&=-\partial_t\vec B,\\
\nabla\times\vec B&=\mu_0\vec j.
\end{aligned}$$

Par neutralité, l’identité du double rotationnel donne $\nabla\times(\nabla\times\vec E)=-\Delta\vec E$. Par les deux dernières équations, le même membre vaut $-\mu_0\sigma_0\partial_t\vec E$. On obtient

$$\boxed{\partial_t\vec E=D_{\mathrm{em}}\Delta\vec E}$$

avec $D_{\mathrm{em}}=1/(\mu_0\sigma_0)$. Le temps intervient par une dérivée **première**, comme dans une diffusion thermique et non comme dans l’équation d’onde dans le vide.

### Q17
> [!INDICATION]
> Remplacer les dérivées par leurs multiplicateurs complexes pour la convention temporelle du sujet. Tester ensuite chaque racine en faisant tendre $z$ vers $+\infty$.

#### Solution

Avec $\exp[\mathrm i(\omega t-kz)]$, la dérivée temporelle multiplie le champ par $\mathrm i\omega$ et le laplacien par $-k^2$. Il en résulte

$$k^2=-\mathrm i\mu_0\sigma_0\omega$$

Comme $(1-\mathrm i)^2=-2\mathrm i$, les racines sont $\pm(1-\mathrm i)/\delta$. Si $k=k'+\mathrm i k''$, l’amplitude spatiale est proportionnelle à $\exp(k''z)$. Il faut donc $k''<0$ dans le demi-espace conducteur. La phase progresse alors vers les $z$ croissants :

$$\boxed{\vec k=\frac{1-\mathrm i}{\delta}\vec e_z}$$

> [!PIEGE]
> Le signe de la partie imaginaire n’est pas à mémoriser indépendamment de la convention d’onde. C’est la décroissance dans le conducteur qui fixe le signe physique.

### Q18
> [!INDICATION]
> Séparer dans l’exponentielle le facteur d’amplitude et le facteur de phase. Pour le tracé, choisir une origine des temps commode.

#### Solution

En prenant $E_0>0$ réel, la partie réelle du champ est

$$\boxed{\vec E(z,t)=E_0e^{-z/\delta}\cos(\omega t-z/\delta)\,\vec e_x}$$

On trace d’abord les enveloppes $\pm E_0e^{-z/\delta}$. À $t=0$, la courbe part de $E_0$, coupe l’axe à $z/\delta=\pi/2$, passe par un petit minimum à $3\pi/4$, puis recoupe l’axe à $3\pi/2$ :

```text
Eₓ/E₀ à t = 0
 1 ●
   │╲
   │ ╲
   │  ╲
 0 ┼───●───────────────●──────→ z/δ
   │    ╲__●__________╱
       π/2 3π/4       3π/2
```

Le minimum représenté ne vaut qu’environ $-0{,}067E_0$. Les oscillations suivantes sont pratiquement invisibles à cette échelle. À $z=\delta$, c’est **l’amplitude**, et non la valeur instantanée, qui vaut $E_0/e$. Le courant étant proportionnel au champ, il est concentré lui aussi dans cette « peau » du conducteur.

### Q19
> [!INDICATION]
> Partir de la puissance volumique de Joule. Effectuer deux opérations distinctes : la moyenne temporelle du carré, puis l’intégration spatiale du carré de l’enveloppe.

#### Solution

La puissance dissipée par unité de volume est $\vec j\cdot\vec E=\sigma_0 E^2$. En un point fixé, la moyenne de $\cos^2(\omega t-z/\delta)$ sur une période vaut $1/2$, quelle que soit la phase. Sur une tranche $S\,dz$, on obtient donc

$$d\langle\mathcal P_J\rangle=\frac{\sigma_0E_0^2}{2}e^{-2z/\delta}S\,dz$$

L’intégrale de la décroissance exponentielle sur le demi-espace vaut $\delta/2$. Finalement :

$$\boxed{\langle\mathcal P_J\rangle=\frac{\sigma_0 E_0^2S\delta}{4}}$$

À fréquence fixée, l’épaisseur de peau varie comme $\sigma_0^{-1/2}$ et tend vers zéro. À amplitude électrique de surface bornée, le champ électrique harmonique tend vers zéro pour tout $z>0$ fixé. L’équation de Maxwell–Faraday donne à la composante magnétique une amplitude égale à $|k|/\omega$ fois celle de la composante électrique. Ce facteur croît comme $1/\delta$, tandis que $e^{-z/\delta}$ décroît exponentiellement. Le champ magnétique oscillant tend donc lui aussi vers zéro dans le volume.

Le courant oscillant se concentre dans la couche de peau à mesure qu’elle s’amincit. L’intérieur reste neutre et un éventuel excès de charge se trouve en surface.

> [!PIEGE]
> Dans le conducteur parfait, Maxwell–Faraday impose un champ magnétique intérieur indépendant du temps. On peut exclure la composante oscillante, pas un éventuel champ statique présent initialement.

### Q20
> [!INDICATION]
> Écrire la dérivée directionnelle à l’aide des composantes de la vitesse, avant de regarder dans quelle direction varie son amplitude.

#### Solution

La variation spatiale se fait suivant $z$, mais la vitesse est dirigée suivant $x$. Ainsi $\vec v\cdot\nabla=v(z,t)\partial_x$, alors que $\partial_x\vec v=\vec 0$. L’accélération convective est donc **exactement nulle**. Une particule se déplace parallèlement à la plaque sans passer dans une couche de vitesse différente.

Il n’a pas été nécessaire de faire une approximation de petit nombre de Reynolds. Cette annulation par géométrie ne pourra pas être reprise telle quelle pour le cylindre.

### Q21
> [!INDICATION]
> Projeter l’équation du mouvement dans la direction où la vitesse est nulle, puis dans celle où elle oscille.

#### Solution

Dans la direction normale $z$, la vitesse, son accélération et son laplacien ont une composante nulle. La pesanteur étant négligée, la projection impose $dP/dz=0$. L’énoncé ayant posé $P=P(z)$, **la pression est uniforme et constante**.

Dans la direction $x$, il n’y a ni gradient de pression ni convection. Le laplacien de la composante tangentielle se réduit à sa dérivée seconde en $z$. Navier–Stokes devient donc

$$\boxed{\partial_t v=\nu_c\partial_z^2 v}$$

où $\nu_c=\eta/\rho$ a la dimension d’une diffusivité, en $\mathrm{m^2\,s^{-1}}$.

### Q22
> [!INDICATION]
> Conserver la direction de vitesse imposée par la plaque. Une fois la dépendance temporelle harmonique extraite, chercher les deux exponentielles spatiales.

#### Solution

Le problème posé avant Q20 impose $\vec v=v(z,t)\vec e_x$. Le $\vec e_z$ indiqué en Q22 est incompatible avec la condition de vitesse tangentielle. On lira donc la forme complexe $f(z)e^{\mathrm i\omega t}\vec e_x$.

En la reportant dans l’équation précédente, on obtient $\nu_c f''=\mathrm i\omega f$. Pour un essai en $e^{sz}$, les deux racines vérifient $s^2=\mathrm i\omega/\nu_c$. Avec $\delta=\sqrt{2\nu_c/\omega}$, elles valent $\pm(1+\mathrm i)/\delta$. Avant toute condition aux limites :

$$\boxed{f(z)=A e^{-(1+\mathrm i)z/\delta}+B e^{(1+\mathrm i)z/\delta}}$$

Le facteur spatial décroissant est le même qu’en Q17. En effet, $k=(1-\mathrm i)/\delta$ donne $e^{-\mathrm i kz}=e^{-(1+\mathrm i)z/\delta}$.

### Q23
> [!INDICATION]
> Utiliser successivement le repos du fluide très loin de la plaque et la condition de contact d’un fluide visqueux avec la plaque.

#### Solution

Le terme en $B$ divergerait à grande distance ; il est donc interdit par la condition au loin. L’adhérence signifie que la vitesse du fluide sur la plaque est exactement celle de la plaque. L’amplitude complexe en $z=0$ est ainsi $V_0$, sans déphasage. On trouve, après établissement du régime forcé :

$$\boxed{\vec v(z,t)=V_0e^{-z/\delta}\cos(\omega t-z/\delta)\,\vec e_x}$$

La couche à la cote $z$ oscille **parallèlement** à la plaque. Son amplitude est atténuée d’un facteur $e^{-z/\delta}$ et son retard de phase vaut $z/\delta$. Il y a transmission du mouvement à travers les couches, mais ni transport de fluide suivant $z$ ni vitesse moyenne suivant $x$ dans cette solution. L’éventuel transitoire du démarrage n’est pas décrit par le calcul harmonique.

### Q24
> [!INDICATION]
> Comparer les coefficients des deux laplaciens. À pulsation fixée, quel paramètre du fluide faut-il faire varier pour que la perturbation cesse de pénétrer dans le volume ?

#### Solution

Les équations de Q16 et Q21 ont la forme $\partial_t u=D\partial_z^2u$. Pour les deux excitations harmoniques, la longueur de décroissance est $\sqrt{2D/\omega}$. On peut donc compléter le tableau sans se fier à la seule ressemblance des mots « viscosité » et « résistivité » :

| Électromagnétisme | Mécanique des fluides |
|---|---|
| Champ électrique tangentiel $\vec E$ | Vitesse tangentielle $\vec v$ |
| $D=1/(\mu_0\sigma_0)$ | $D=\nu_c$ |
| Épaisseur de peau $\delta=\sqrt{2/(\mu_0\sigma_0\omega)}$ | Couche de fluide oscillante $\delta=\sqrt{2\nu_c/\omega}$ |
| Pénétration en $1/\sqrt{\omega}$ | Pénétration en $1/\sqrt{\omega}$ |
| $\delta\to0$ à $\omega$ fixée : $\sigma_0\to\infty$ | $\delta\to0$ à $\omega$ fixée : $\nu_c\to0$ |

Pour la plaque, lorsque $\nu_c$ tend vers zéro, la vitesse tend vers zéro pour chaque $z>0$ fixé. La plaque ne communique plus son mouvement tangentiel au fluide en volume. **La limite est singulière à la paroi** : dans le modèle de fluide strictement parfait, on impose l’imperméabilité, pas l’adhérence tangentielle. De même, pour le conducteur, la disparition du champ oscillant dans le volume n’exclut pas un courant superficiel.

### Q25
> [!INDICATION]
> Estimer le temps sur lequel une variation de vitesse à l’échelle $L$ est modifiée par le terme de dérivée seconde.

#### Solution

Si la vitesse varie de l’ordre de $V$ sur $L$, le terme visqueux dans l’équation divisée par $\rho$ vaut typiquement $\nu_c V/L^2$. En le comparant à $V/\tau$, on trouve un temps $\tau\sim L^2/\nu_c$.

Réciproquement, la distance affectée en un temps $t$ est d’ordre $\sqrt{\nu_c t}$. C’est la loi d’échelle d’une **diffusion**.

Physiquement, une couche rapide entraîne ses voisines plus lentes par les contraintes tangentielles. Il s’agit d’une diffusion **de quantité de mouvement**, distincte de l’advection par le mouvement d’ensemble. En appliquant le rotationnel à ce terme à coefficients constants, on retrouve le terme de diffusion de vorticité $\nu_c\Delta\vec\Omega$.

### Q26
> [!INDICATION]
> Utiliser le rotationnel cartésien du formulaire. En dérivant la vitesse, tenir compte à la fois de l’enveloppe et de la phase.

#### Solution

Pour un champ $(v(z,t),0,0)$, la seule composante non nulle du rotationnel est la composante $y$, égale à $\partial_z v$. Posons $\phi=\omega t-z/\delta$. La dérivation de l’enveloppe donne un terme en $-\cos\phi$, celle de la phase un terme en $+\sin\phi$. D’où

$$\boxed{\vec\Omega(z,t)=\frac{V_0}{\delta}e^{-z/\delta}(\sin\phi-\cos\phi)\,\vec e_y}$$

La dimension est bien celle d’une fréquence. L’amplitude est proportionnelle à $e^{-z/\delta}$ : hors de quelques épaisseurs $\delta$, la vorticité devient négligeable. Il n’y a pas de frontière nette à $z=\delta$. Le résultat à transposer à la suite est la **portée de la vorticité** ; irrotationnel ne signifie pas, en toute géométrie, immobile.

**III.B — Cas d’un cylindre oscillant à basse fréquence**

### Q27
> [!INDICATION]
> Repérer sur le schéma de la figure 7 le cylindre et l’extension des quatre recirculations. Comparer à la portée de la vorticité admise à la fin de Q26.

#### Solution

Sur le schéma de la figure 7, on voit les recirculations des quatre quadrants s’étendre à plusieurs rayons de la surface du disque gris. Celui-ci représente le cylindre. Dans le modèle admis après Q26, la région tourbillonnaire témoigne d’une vorticité diffusée depuis le solide et sa portée est d’ordre $\delta$. Il s’agit donc d’une **couche de grande extension à l’échelle du cylindre**, soit $\delta\gg d$.

La dépendance en $\omega^{-1/2}$ rend ce régime plausible à basse fréquence. Le schéma sert ici à comparer qualitativement les deux longueurs.

### Q28
> [!INDICATION]
> La limite demandée est une pulsation de changement d’échelle, non une résonance. Écrire l’égalité de longueurs qui la définit.

#### Solution

L’échelle limite correspond à une épaisseur diffusée comparable au diamètre. On résout $\sqrt{2\nu_c/\omega_{\mathrm{lim}}}=d$, ce qui donne

$$\boxed{\omega_{\mathrm{lim}}=\frac{2\nu_c}{d^2}}$$

Pour être largement dans le régime de Q27, il faut $\omega\ll\omega_{\mathrm{lim}}$, pas simplement une pulsation un peu inférieure. À un facteur numérique près, la pulsation limite est l’inverse du temps de diffusion visqueuse sur le diamètre.

### Q29
> [!INDICATION]
> Dans un calcul d’ordre de grandeur, remplacer une dérivée spatiale par l’inverse de la longueur sur laquelle le champ varie.

#### Solution

Notons $V$ et $L$ les échelles de vitesse et de longueur. Le gradient de vitesse est d’ordre $V/L$, donc l’accélération convective d’ordre $V^2/L$. Le laplacien est d’ordre $V/L^2$. Le rapport entre les deux **forces volumiques** correspondantes est alors de l’ordre de

$$\frac{\rho V^2/L}{\eta V/L^2}=\frac{\rho VL}{\eta}$$

On définit ainsi

$$\boxed{Re=\frac{\rho VL}{\eta}=\frac{VL}{\nu_c}}$$

À petit Reynolds, la viscosité l’emporte sur la convection à l’échelle considérée. Le rapport des normes locales n’est pas une identité exacte : par exemple, pour la plaque, la convection s’annulait par symétrie. Il s’agit d’une comparaison de **termes caractéristiques**.

> [!PIEGE]
> Un petit Reynolds ne suffit pas à supprimer $\rho\partial_t\vec v$. Il faudra un deuxième rapport, faisant intervenir la pulsation, pour supprimer ce terme en Q33.

### Q30
> [!INDICATION]
> Appliquer le critère de Q29 près de l’obstacle. Chercher une longueur repérable à la fois sur la photo et sur le schéma de la figure 7 pour estimer la taille de l’obstacle.

#### Solution

La longueur retenue près du cylindre est son diamètre $d$. Le critère est donc

$$\boxed{V\ll V_*=\frac{\eta}{\rho d}}$$

Sur le schéma de la figure 7, la distance verticale entre les centres des deux rangées de tourbillons représente environ trois fois le diamètre du cylindre. Sur la photo, cette distance représente environ un tiers de la hauteur du film. En supposant que le schéma donne des proportions représentatives et que la hauteur du film est de l’ordre de $5\,\mathrm{cm}$ comme en I.B, on trouve $d\sim H/9$, soit quelques millimètres.

Avec $d\sim5\,\mathrm{mm}$ et $\nu_c\simeq10^{-6}\,\mathrm{m^2\,s^{-1}}$, le seuil vaut environ $2\times10^{-4}\,\mathrm{m\,s^{-1}}$.

Par exemple, **$V\sim10^{-5}\,\mathrm{m\,s^{-1}}$** donne $Re_d\sim0{,}05$. Le diamètre estimé dépend de l’échelle supposée pour la photographie.

### Q31
> [!INDICATION]
> Supprimer uniquement le terme dont Q29–Q30 ont établi la petitesse. On étudie ici le mouvement induit, non le drainage gravitaire du film.

#### Solution

Le terme $\rho(\vec v\cdot\nabla)\vec v$ est petit devant $\eta\Delta\vec v$. On écarte le mouvement de fond ; une force de pesanteur uniforme peut aussi être incorporée à la pression en retranchant sa partie hydrostatique. À cette étape, rien n’impose que la vitesse soit constante dans le temps. L’équation linéarisée est donc celle de Stokes **instationnaire** :

$$\boxed{\rho\partial_t\vec v\simeq-\nabla P+\eta\Delta\vec v}$$

Elle décrit le mouvement principal, mais elle n’a pas encore été testée sur l’observable qui intéresse l’expérience : le courant moyen.

### Q32
> [!INDICATION]
> Distinguer l’amplitude de déplacement de l’amplitude de vitesse. Quelle condition relie la vitesse du solide à celle du fluide adjacent ?

#### Solution

Si le centre du cylindre a pour abscisse $a\sin\omega t$, sa vitesse est $a\omega\cos\omega t$. Par adhérence, la vitesse du fluide au contact est la même. À proximité du cylindre, on prend donc pour échelle de l’écoulement principal

$$\boxed{V_p\sim a\omega}$$

Cette vitesse est une amplitude caractéristique ; ce n’est pas la vitesse moyenne sur une période, qui est nulle à l’ordre linéaire.

### Q33
> [!INDICATION]
> Comparer le temps $1/\omega$ de variation de l’excitation au temps de diffusion sur le diamètre. Réexprimer le rapport à l’aide de $\delta$.

#### Solution

Le mouvement principal est harmonique : $\|\partial_t\vec v\|$ est typiquement de l’ordre de $\omega V_p$. À l’échelle $d$ près du cylindre, $\|\Delta\vec v\|$ est d’ordre $V_p/d^2$. Le rapport inertie locale sur viscosité est donc

$$\frac{\rho\omega V_p}{\eta V_p/d^2}=\frac{\omega d^2}{\nu_c}$$

En utilisant $\delta^2=2\nu_c/\omega$, on obtient $2(d/\delta)^2\ll1$. Les contraintes visqueuses s’ajustent à cette échelle en un temps court devant celui de l’excitation. Il reste

$$\boxed{\nabla P\simeq\eta\Delta\vec v}$$

L’écoulement principal est **quasi stationnaire**, et non stationnaire : la solution du problème de Stokes suit à chaque instant le forçage qui, lui, varie. L’estimation a été faite sur $d$ ; sur une longueur de l’ordre de $\delta$, le même argument ne permettrait plus de négliger l’inertie locale.

### Q34
> [!INDICATION]
> Moyenner non seulement l’équation linéaire mais aussi ses conditions aux limites. Quelle source de mouvement moyen reste-t-il ?

#### Solution

Dans ce modèle linéaire, la pression acoustique et la vitesse imposée au cylindre sont sinusoïdales. À l’ordre considéré en $a/d$, la condition de paroi s’écrit sur le cylindre à sa position moyenne. Après une demi-période, le problème est le même avec des données changées de signe : **la vitesse principale change donc de signe**.

On peut aussi moyenner $\nabla P\simeq\eta\Delta\vec v$. Le forçage moyen est nul, la vitesse moyenne imposée à la paroi est nulle et le fluide est au repos au loin. Le problème moyen de Stokes est homogène ; sa solution en vitesse est $\langle\vec v_p\rangle=\vec 0$. Il ne produit pas les tourbillons moyens de la figure 7.

> [!METHODE]
> Pour prouver l’absence d’un mouvement moyen, ne pas s’arrêter à une équation homogène dans le volume : vérifier les données à la paroi et au loin. Un mouvement pourrait être entretenu par les bords.

### Q35
> [!INDICATION]
> Développer le produit convectif **avant** d’estimer ses termes. Il fait intervenir deux vitesses qui ne jouent pas le même rôle : celle qui transporte et celle qui est dérivée.

#### Solution

Prenons $V_p$ pour échelle de la vitesse principale oscillante et $V_s$ pour celle de la correction stationnaire. Avec une longueur de variation $d$, une dérivée première coûte un facteur $1/d$, une dérivée seconde un facteur $1/d^2$. Le développement de la convection donne quatre contributions :

| Vitesse qui transporte | Vitesse dérivée | Échelle après multiplication par $\rho$ |
|---|---|---:|
| $\vec v_p$ | $\vec v_p$ | $\rho V_p^2/d$ |
| $\vec v_p$ | $\vec v_s$ | $\rho V_pV_s/d$ |
| $\vec v_s$ | $\vec v_p$ | $\rho V_sV_p/d$ |
| $\vec v_s$ | $\vec v_s$ | $\rho V_s^2/d$ |

Les deux termes visqueux sont d’ordres respectifs $\eta V_p/d^2$ et $\eta V_s/d^2$. Pour la pression, il faut parler d’une **variation** sur $d$, et non de la pression absolue : l’échelle de son gradient est $\Delta P/d$. Au premier ordre de la solution principale, Q33 donne $\Delta P_p\sim\eta V_p/d$. La correction de vitesse peut s’accompagner d’une correction de pression ; rien n’impose que toute la pression du problème non linéaire soit la seule pression acoustique prescrite.

### Q36
> [!INDICATION]
> Soustraire le bilan de l’écoulement principal, puis prendre la moyenne à position fixée. Examiner séparément les termes croisés et les termes quadratiques.

> [!INDICATION]
> Une partie d’un forçage peut être équilibrée par un gradient de pression. Quel opérateur permet de ne garder que ce qui peut engendrer de la vorticité ?

#### Solution

Comme $\vec v_s$ est stationnaire, il peut sortir de la moyenne d’un terme croisé. Par exemple :

$$\left\langle(\vec v_s\cdot\nabla)\vec v_p\right\rangle=(\vec v_s\cdot\nabla)\langle\vec v_p\rangle=\vec 0$$

Il en va de même pour $(\vec v_p\cdot\nabla)\vec v_s$. On écarte le terme en $V_s^2$, d’ordre deux en la petite correction. Il reste pour l’écoulement moyen

$$\eta\Delta\vec v_s-\nabla\overline P_s\simeq\rho\left\langle(\vec v_p\cdot\nabla)\vec v_p\right\rangle$$

Le terme de droite ne s’annule pas en général : si $\vec v_p=\vec U(\vec r)\cos\omega t$, l’opération fait apparaître $\langle\cos^2\omega t\rangle=1/2$. Sa part qui n’est pas un gradient entraîne le mouvement tourbillonnaire. En prenant le rotationnel, on élimine $\overline P_s$ ; les échelles à comparer deviennent $\eta V_s/d^3$ et $\rho\langle\|\vec v_p\|^2\rangle/d^2$. Il en résulte

$$\boxed{V_s\sim\frac{\rho d}{\eta}\left\langle\|\vec v_p\|^2\right\rangle}$$

C’est une **loi d’échelle**, pas une formule donnant le sens de circulation ou le coefficient exact pour chaque point du film.

### Q37
> [!INDICATION]
> Rapporter le résultat de Q36 à une vitesse principale **caractéristique**, et reconnaître un nombre sans dimension déjà évalué.

#### Solution

La moyenne du carré est d’ordre $V_p^2$ ; si $V_p$ est l’amplitude d’une sinusoïde, un facteur $1/2$ intervient, sans changer l’ordre de grandeur. Le rapport des échelles est donc

$$\boxed{\frac{V_s}{V_p}\sim\frac{dV_p}{\nu_c}=Re_d}$$

Or les paramètres sont choisis pour que $Re_d\ll1$. La correction est donc bien petite : le calcul perturbatif est cohérent. La comparaison porte sur l’amplitude ou la valeur efficace de l’oscillation. Elle n’aurait pas de sens avec la valeur instantanée au dénominateur aux instants où celle-ci s’annule.

### Q38
> [!INDICATION]
> Suivre la transformation du terme convectif lorsque l’on inverse toutes les vitesses du mouvement principal. Comparer à l’effet de cette inversion sur le terme visqueux linéaire.

#### Solution

Au bout d’une demi-période, $\vec v_p$ est remplacée par $-\vec v_p$. Son gradient change de signe également. Leur produit dans l’accélération convective est donc **inchangé**, au lieu de s’annuler avec celui de la demi-période précédente. Une dépendance en $\cos^2\omega t$ contient une partie constante et une partie à la pulsation $2\omega$.

La composante constante peut entretenir une circulation moyenne autour du cylindre, tandis que la viscosité en limite l’amplitude. L’observation décrit une approche du fluide suivant l’axe des oscillations et une fuite suivant la direction orthogonale. Le calcul explique **l’existence d’une composante stationnaire**, sans prétendre que la vitesse instantanée cesse d’osciller. L’analogie avec le redressement d’un signal alternatif porte sur l’apparition d’une composante continue à partir d’une entrée de moyenne nulle.

## Partie IV — Étude d’une allée de von Kármán dans une lame de savon

Cette fois, c’est l’obstacle en translation uniforme qui engendre un sillage périodique. Pour exploiter une photographie, il faut distinguer **la vitesse de l’écoulement amont**, qui définit les nombres sans dimension, et **la vitesse de déplacement des tourbillons**, qui convertit une distance en période.

### Q39
> [!INDICATION]
> Construire un temps avec la dimension de l’obstacle et la vitesse amont, puis un autre à partir de la fréquence d’émission.

#### Solution

Un élément du courant amont parcourt une longueur $L$ en un temps $\tau_1=L/v_\infty$. Le phénomène périodique se reproduit au bout de $\tau_2=1/f$. Il s’agit ici du temps entre deux émissions équivalentes, par exemple dans une même rangée. La définition du nombre de Strouhal donne

$$\boxed{St=\frac{L/v_\infty}{1/f}=\frac{\tau_1}{\tau_2}}$$

Pour un Strouhal d’environ 0,1, la période d’émission vaut donc environ dix temps de parcours d’un diamètre par le courant amont.

### Q40
> [!INDICATION]
> Calculer d’un côté le Strouhal prédit à partir de Reynolds, de l’autre le Strouhal mesuré à partir de l’espacement. Ne pas utiliser la corrélation pour fabriquer la fréquence expérimentale.

> [!INDICATION]
> L’espacement fourni concerne deux tourbillons d’une **même rangée**. À quelle vitesse cet espacement est-il parcouru en une période ?

#### Solution

**Prédiction.** On se place dans le référentiel de la tige ; la vitesse relative amont a pour norme $v_\infty$. La longueur de l’obstacle est son diamètre, et non l’espacement des tourbillons. Les valeurs $d=2\times10^{-3}\,\mathrm m$ et $v_\infty=2\times10^{-2}\,\mathrm{m\,s^{-1}}$ donnent

$$Re=\frac{v_\infty d}{\nu_c}\simeq40$$

On est à l’ordre de grandeur du seuil d’apparition du sillage périodique. Avec la branche pour $Re<200$ :

$$St_{\mathrm{mod}}\simeq0{,}2665-\frac{1{,}018}{\sqrt{40}}\simeq0{,}106$$

**Mesure.** Les tourbillons s’éloignent de l’obstacle à environ $1\,\mathrm{cm\,s^{-1}}$, la moitié de la vitesse amont. En une période, ils parcourent $X\simeq1\,\mathrm{cm}$. La fréquence $v_t/X$ vaut donc environ $1\,\mathrm{Hz}$, et

$$\boxed{St_{\mathrm{exp}}\simeq\frac{d}{2X}\simeq0{,}10}$$

La corrélation prédirait une fréquence d’environ $1{,}06\,\mathrm{Hz}$. Un écart de l’ordre de 5 % n’est pas significatif au regard de l’estimation de $X$ et de l’hypothèse $v_t\simeq v_\infty/2$. **L’accord est quantitatif au niveau de précision de l’expérience**, sans constituer une mesure précise du seuil.

> [!PIEGE]
> Il ne faut ni utiliser $v_\infty$ à la place de $v_t$ pour lire la période sur la photo, ni introduire un facteur deux pour l’alternance des rangées : $X$ porte déjà sur une période complète.

### Q41
> [!INDICATION]
> La photo fournit une longueur mais pas une durée. Rendre explicite l’hypothèse qui permet de convertir l’espacement en fréquence.

> [!INDICATION]
> Choisir provisoirement une branche de la corrélation, estimer la largeur, puis vérifier le Reynolds de **l’air**. Pour le contrôle graphique, chercher une largeur perpendiculaire à la flèche du vent.

#### Solution

**Modèle.** L’île est assimilée à un obstacle dans une couche atmosphérique en écoulement plan. On cherche sa largeur projetée $L$ transverse au vent. La vitesse amont est $U=5\,\mathrm{m\,s^{-1}}$. Posons $v_t=cU$ pour les tourbillons détachés. La séparation $X$ étant mesurée entre deux tourbillons de même sens, on a $f=cU/X$. La définition de $St$ relie alors la largeur et l’espacement mesuré.

$$\frac L X=\frac{St}{c}$$

**Estimation.** On suppose que les structures nuageuses détachées sont advectées à la vitesse du vent, soit $c\simeq1$. Pour $X\simeq10\,\mathrm{km}$, la période vaut environ $2{,}0\times10^3\,\mathrm s$ et la fréquence environ $5\times10^{-4}\,\mathrm{Hz}$. On essaie la limite à grand Reynolds de la figure 10, soit $St\simeq0{,}2234$.

$$\boxed{L\simeq2{,}2\,\mathrm{km}}$$

Avec la masse volumique et la viscosité données pour l’air, le Reynolds $\rho_a U L/\eta_a$ vaut environ $8\times10^8$. La correction $0{,}3490/\sqrt{Re}$ au Strouhal est d’environ $1{,}2\times10^{-5}$, ce qui valide l’approximation à grand Reynolds.

**Confrontation à l’échelle.** Sur la figure 11, on mesure la largeur $\ell_\perp$ de la zone sombre pointée par la flèche « Île » perpendiculairement au vent. Elle représente environ un quart de la longueur $\ell_{10}$ du repère de $10\,\mathrm{km}$.

$$L_{\mathrm{photo}}\simeq10\,\mathrm{km}\,\frac{\ell_\perp}{\ell_{10}}$$

La lecture donne **environ 2 à 3 km**, compte tenu du contour peu net, et concorde avec les $2{,}2\,\mathrm{km}$ calculés. En transposant la vitesse d’advection du laboratoire avec $c\simeq1/2$, on obtiendrait environ $4{,}5\,\mathrm{km}$, soit le double de l’estimation précédente.

## Bilan

- **Chemins optiques :** terminer le calcul sur un même plan d’onde ; ajouter ensuite les phases de réflexion. La localisation indique s’il faut placer l’écran au foyer image ou conjuguer l’écran avec les miroirs.
- **Exploitation d’une image :** convertir d’abord la grandeur lue en grandeur physique. En Q11, c’est $m-1/2$ qui mesure l’épaisseur ; en Q40, c’est $X/v_t$ qui mesure une période.
- **Diffusion oscillante :** reconnaître $\partial_t u=D\Delta u$, sélectionner la racine qui décroît vers l’intérieur et appliquer la condition à la surface. La longueur $\sqrt{2D/\omega}$ commande à la fois l’atténuation et le déphasage.
- **Approximations en mécanique des fluides :** le Reynolds contrôle la convection ; le rapport $\omega d^2/\nu_c$ contrôle l’inertie locale près du cylindre. Même lorsque ces deux rapports sont petits, il faut reprendre le premier terme non linéaire pour calculer une moyenne que le problème linéaire prédit nulle.
- **Modélisation d’un sillage :** annoncer le référentiel, la dimension transverse et l’hypothèse d’advection. Vérifier le régime de Reynolds après un calcul inverse est un contrôle plus probant que d’ajouter des décimales au résultat.
