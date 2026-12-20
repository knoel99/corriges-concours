# ENS PC — Physique C 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/144b0b4ae3d6426eb6cd1f366022e8457a187426#diff-eb4a6e39f6862f98aac0d4f6cb8ae7014d11cfd2293f9208a89447956b136ee0) |

## Présentation du sujet

L'épreuve « L'eau dans l'atmosphère » dure six heures, sans calculatrice, et comporte 74 questions. On établit la courbe de saturation de l'eau (partie 2), puis on étudie les profils verticaux et la stabilité de l'air sec ou saturé (partie 4). La partie 5 relie transferts radiatifs, convection et concentration en dioxyde de carbone, jusqu'à la description d'un modèle numérique en dimension un. Les parties 1 et 3 rassemblent respectivement les données et les documents. Les applications numériques sont données à un chiffre significatif, sauf demande explicite ou chiffres intermédiaires nécessaires à une comparaison.

La transformation d'une parcelle, l'équilibre d'une colonne et celui de la planète utilisent des bilans à des échelles différentes. Gardez un schéma de ces trois systèmes au brouillon. L'épreuve est longue et les enchaînements sont serrés. Après les dix minutes de lecture documentaire proposées, les débuts des parties 4.1, 4.4, 5.1 et 5.2 offrent des points de reprise. Q1–Q3, Q8–Q10, Q17, Q32, Q34 et Q44 mobilisent des résultats de cours immédiats. Réservez du temps aux changements de variable de Q66–Q68 et à l'algorithme de Q72.

Pour travailler avec le guidé, cherchez d'abord chaque question en vous appuyant sur les résultats admis dans l'énoncé. Ouvrez une indication si vous bloquez, reprenez le calcul, puis comparez à la solution. En l'absence de calculatrice, conservez quelques chiffres intermédiaires lors d'une soustraction ou d'une comparaison proche, puis appliquez l'arrondi demandé.

## Partie 1 — Données

Les capacités thermiques et les constantes de la partie 1.2, l'identité thermodynamique (1) et les lois de rayonnement (2) à (5) sont utilisées dans les parties qui suivent.

## Partie 2 — Courbe de saturation de l'eau

On passe du bilan thermique d'une transition de phase à la pente de la courbe de coexistence. Les deux approximations sur le volume de vapeur et l'enthalpie de vaporisation rendent ensuite l'équation intégrable.

### Q1

> [!INDICATION]
> Envisagez une vaporisation réversible dans les conditions de coexistence.

> [!INDICATION]
> Identifiez la chaleur échangée à pression constante, puis formez la différence des deux valeurs de $\zeta$.

#### Solution

À l'équilibre, la transition liquide-vapeur est réversible, isotherme et isobare. La chaleur reçue à pression constante est la variation d'enthalpie, d'où

$$\Delta H=T\,\Delta S.$$

Par unité de masse vaporisée, on a donc

$$\boxed{L=T(s_v-s_l).}$$

La différence $\zeta_v-\zeta_l$ vaut $L-T(s_v-s_l)$. Elle s'annule à l'équilibre.

$$\boxed{\zeta_l=\zeta_v.}$$

### Q2

> [!INDICATION]
> Partez de l'identité sur $u$ et différenciez la définition de l'enthalpie.

> [!INDICATION]
> Dans la différentielle de $h-Ts$, recherchez les termes qui se compensent.

#### Solution

En divisant l'identité (1) par la masse et en différentiant $h=u+Pv$, on obtient

$$dh=T\,ds+v\,dP.$$

La différentielle de $h-Ts$ s'en déduit.

$$\boxed{d\zeta=-s\,dT+v\,dP.}$$

> [!METHODE]
> La différentielle d'un potentiel thermodynamique fait apparaître ses variables naturelles. Passer de l'énergie interne à l'enthalpie fait apparaître la pression à la place du volume. Passer à l'enthalpie libre fait apparaître la température à la place de l'entropie.

### Q3

> [!INDICATION]
> Considérez deux points voisins de la courbe de coexistence.

> [!INDICATION]
> Différenciez l'égalité de Q1 le long de cette courbe et exprimez l'écart d'entropie au moyen de $L$.

#### Solution

Les deux enthalpies libres massiques restent égales lorsqu'on se déplace le long de la courbe de coexistence, où $P=e_s(T)$. En égalant leurs différentielles, il vient

$$(v_v-v_l)\,de_s=(s_v-s_l)\,dT.$$

La relation de Clapeyron s'obtient en substituant l'expression de $s_v-s_l$ issue de Q1.

$$\boxed{\frac{de_s}{dT}=\frac{L}{T(v_v-v_l)}.}$$

> [!PIEGE]
> L'égalité des différentielles s'obtient en suivant la courbe de coexistence. En dehors de cette courbe, température et pression peuvent varier indépendamment, et les deux enthalpies libres ne sont en général plus égales.

### Q4

> [!INDICATION]
> Reliez les dérivées des enthalpies aux capacités thermiques par unité de masse.

> [!INDICATION]
> Estimez la variation sur toute la plage avant de la rapporter à l'enthalpie de vaporisation de référence.

#### Solution

Avec la dépendance en $T$ seule retenue en (6) et les capacités thermiques supposées constantes sur l'intervalle,

$$\frac{dL}{dT}\simeq c_{p,v}-c_{p,l}.$$

$$\boxed{L(T)\simeq L(T_m)+(c_{p,v}-c_{p,l})(T-T_m).}$$

Pour un écart de température de $80\ \mathrm K$,

$$\boxed{\Delta L\simeq -2\times10^5\ \mathrm{J\,kg^{-1}}.}$$

Cette diminution représente environ $8\,\%$ de $L(T_m)$, ce qui permet de traiter $L$ comme constante en première approximation.

> [!METHODE]
> $c_p$ est une dérivée partielle à pression fixée. L'enthalpie d'un gaz parfait ne dépend que de la température. Pour l'eau liquide assimilée à un fluide incompressible, le terme de pression est d'ordre $v_l\Delta p$, soit quelques joules par kilogramme sur la plage de la figure 3. Il est très petit devant la variation d'origine thermique.

### Q5

> [!INDICATION]
> Comparez les volumes qu'occuperait un kilogramme d'eau dans chaque phase.

> [!INDICATION]
> Employez l'équation d'état de la vapeur et séparez les variables avant d'intégrer depuis $T_m$.

#### Solution

On néglige $v_l$ devant $v_v$ et on assimile la vapeur à un gaz parfait. En posant $R_v=R/M_e$, son volume massique est $v_v=R_vT/e_s$. La relation de Clapeyron devient

$$\frac{d\ln e_s}{dT}\simeq\frac{L}{R_v T^2}.$$

En traitant $L$ comme constante (Q4), on intègre de $T_m$ à $T$. La constante d'intégration $e_m$ est la pression saturante $e_s(T_m)$.

Vers $T_m$, la figure 3 donne $e_s\simeq6\ \mathrm{hPa}$, d'où $v_v\sim2\times10^2\ \mathrm{m^3\,kg^{-1}}$, très supérieur à $v_l\sim10^{-3}\ \mathrm{m^3\,kg^{-1}}$.

$$\boxed{e_s(T)=e_m\exp\!\left[\frac{M_e L}{R}\left(\frac1{T_m}-\frac1T\right)\right].}$$

> [!METHODE]
> Une intégration définie sélectionne directement la constante de normalisation. L'écart de pression entre deux températures prend alors la forme d'un rapport après le passage par le logarithme. Dans l'exponentielle, $\frac{L}{R_v}$ a la dimension d'une température et se multiplie par une différence d'inverses de températures absolues.

### Q6

> [!INDICATION]
> Identifiez l'échelle de l'ordonnée et relevez trois points espacés en température. La forme en axes linéaires se déduit du signe des dérivées de (8).

#### Solution

Sur la figure 3 du PDF, l'ordonnée logarithmique donne environ $0{,}2\ \mathrm{hPa}$ à $-40\,{}^\circ\mathrm C$, $6\ \mathrm{hPa}$ à $0\,{}^\circ\mathrm C$ et $70\ \mathrm{hPa}$ à $40\,{}^\circ\mathrm C$. **La pression saturante croît fortement avec la température et sa courbe est convexe en axes linéaires**, comme on le déduit de (8) en dérivant deux fois.

> [!PIEGE]
> Une droite sur un graphe semi-logarithmique correspondrait à un rapport constant des ordonnées pour un écart donné en abscisse. Ici, c'est $\ln e_s$ qui est affine en $1/T$. La forme du tracé pour $\ln e_s$ diffère de celle du tracé pour $e_s$.

## Partie 3 — Documents

Pendant la première lecture, repérez les profils documentaires et leurs échelles. Les figures 4b à 4e utilisent des abscisses logarithmiques. Lisez d'abord les unités et des valeurs repères avant de former un rapport. La composition volumique du tableau 1 correspond, dans le modèle des gaz parfaits, à une composition molaire.

Le profil de l'atmosphère standard (figure 4), les observations de l'humidité relative (figure 5) et les tableaux de composition et de temps d'ajustement servent de référence pour les comparaisons suivantes.

## Partie 4 — Profils verticaux

**4.1 — Atmosphère isotherme sèche**

À température uniforme, la loi du gaz parfait ferme le bilan hydrostatique. Avant de sommer les profils, identifiez les espèces majoritaires et comparez leurs longueurs caractéristiques.

### Q7

> [!INDICATION]
> Comparez une altitude représentative de la masse atmosphérique au rayon terrestre.

> [!INDICATION]
> Développez le rapport des intensités de la pesanteur à ces deux rayons au premier ordre.

#### Solution

La pesanteur est modélisée par la gravitation terrestre. Pour un rayon terrestre $R_{\mathrm T}$, on a

$$g(z)=g(0)\left(1+\frac{z}{R_{\mathrm T}}\right)^{-2}.$$

À $50\ \mathrm{km}$, l'écart relatif par rapport au sol est de l'ordre de $2z/R_{\mathrm T}$, soit environ $2\,\%$ pour $R_{\mathrm T}\simeq6{,}4\times10^3\ \mathrm{km}$. **Dans la tranche atmosphérique étudiée, on prend $g$ constant.**

### Q8

> [!INDICATION]
> Isolez une tranche horizontale de diazote. Inventoriez le poids et les actions de pression sur les deux faces, en utilisant la pression associée à l'espèce étudiée.

#### Solution

Le modèle suppose les espèces indépendantes. La différence de pression partielle entre les deux faces horizontales d'une tranche de diazote équilibre son poids. Si $\rho_{\mathrm{N_2}}$ est sa masse volumique partielle,

$$\boxed{\frac{dp_{\mathrm{N_2}}}{dz}=-\rho_{\mathrm{N_2}}g.}$$

> [!METHODE]
> Les actions horizontales des pressions se compensent par symétrie. Sur la verticale, la face inférieure pousse vers le haut et la face supérieure vers le bas. L'écart entre ces deux forces permet de retrouver le signe de la dérivée sans mémoriser la formule.

### Q9

> [!INDICATION]
> Remplacez la masse volumique partielle à l'aide de l'équation d'état isotherme.

> [!INDICATION]
> Identifiez une longueur dans le coefficient de l'équation différentielle avant d'intégrer.

#### Solution

Pour le diazote parfait à la température uniforme $T_0$,

$$\rho_{\mathrm{N_2}}=\frac{M_{\mathrm{N_2}}p_{\mathrm{N_2}}}{RT_0}.$$

On substitue dans l'équation hydrostatique, puis on intègre depuis le sol. Pour chaque espèce $j$, on définit la hauteur caractéristique $H_j$.

$$H_j=\frac{RT_0}{M_jg}.$$

$$\boxed{p_{\mathrm{N_2}}(z)=p_{\mathrm{N_2}}(0)e^{-z/H_{\mathrm{N_2}}}.}$$

Avec $T_0=288\ \mathrm K$ et $g\simeq9{,}8\ \mathrm{m\,s^{-2}}$, on obtient

$$\boxed{H_{\mathrm{N_2}}\simeq9\ \mathrm{km}.}$$

### Q10

> [!INDICATION]
> Reprenez le bilan pour l'autre espèce en changeant sa masse molaire. Comparez les deux longueurs caractéristiques avant de calculer.

#### Solution

Le bilan hydrostatique et la loi des gaz parfaits appliqués au dioxyde de carbone donnent

$$\boxed{p_{\mathrm{CO_2}}(z)=p_{\mathrm{CO_2}}(0)e^{-z/H_{\mathrm{CO_2}}}.}$$

$$H_{\mathrm{CO_2}}=\frac{RT_0}{M_{\mathrm{CO_2}}g}.$$

$$\boxed{H_{\mathrm{CO_2}}\simeq6\ \mathrm{km}.}$$

**4.2 — Profils de concentration**

### Q11

> [!INDICATION]
> Observez l'échelle de l'abscisse de la figure 4c.

> [!INDICATION]
> Combinez les contributions des espèces majoritaires et comparez les rapports de masse volumique entre deux altitudes.

#### Solution

La masse volumique totale est la somme des masses volumiques des espèces, chacune exponentielle. Les deux principales espèces, d'après le tableau 1, sont le diazote et le dioxygène. Leurs masses molaires sont voisines, donc leurs hauteurs caractéristiques sont proches. Une approximation exponentielle d'échelle $H\simeq8\ \mathrm{km}$ donne

$$\rho(z)\simeq \rho(0)e^{-z/H}.$$

Sur l'abscisse logarithmique de la figure 4c du PDF, le profil est presque rectiligne. On y lit environ $1{,}2\ \mathrm{kg\,m^{-3}}$ au sol, $0{,}4\ \mathrm{kg\,m^{-3}}$ à $10\ \mathrm{km}$ et $0{,}09\ \mathrm{kg\,m^{-3}}$ à $20\ \mathrm{km}$.

Le modèle exponentiel normalisé au sol donne environ $0{,}3\ \mathrm{kg\,m^{-3}}$ à $10\ \mathrm{km}$ et $0{,}1\ \mathrm{kg\,m^{-3}}$ à $20\ \mathrm{km}$. **Le modèle rend compte de la décroissance et de son échelle de hauteur.**

> [!METHODE]
> Pour estimer une hauteur d'échelle à partir de deux mesures de densité, divisez leur écart d'altitude par le logarithme du rapport de leurs densités. Les mesures à $0$ et $20\ \mathrm{km}$ donnent ici environ $8\ \mathrm{km}$, comme l'échelle barométrique du mélange.

### Q12

> [!INDICATION]
> Formez le rapport des pressions partielles du dioxyde de carbone et du diazote.

> [!INDICATION]
> Comparez numériquement l'évolution de ce rapport à celle de la fraction mesurée, puis cherchez le transport absent du modèle.

#### Solution

Dans le modèle, le rapport des fractions molaires du dioxyde de carbone et du diazote est le rapport de leurs pressions partielles, noté $r$. Pour deux altitudes $z_1$ et $z_2$, Q9 et Q10 donnent

$$\frac{r(z_2)}{r(z_1)}=\exp\!\left[-\frac{(M_{\mathrm{CO_2}}-M_{\mathrm{N_2}})g(z_2-z_1)}{RT_0}\right].$$

Entre $15$ et $30\ \mathrm{km}$, l'exposant vaut environ $-1$, d'où un rapport d'environ $0{,}4$. Comme le diazote, déjà majoritaire au sol, a une fraction molaire peu variable sur cet intervalle dans le modèle, on attend une chute de l'ordre de $60\,\%$ de la concentration relative en dioxyde de carbone.

Sur le trait noir de la figure 6 du PDF, on lit environ $373\ \mathrm{ppm}$ à $15\ \mathrm{km}$ et $363\ \mathrm{ppm}$ à $30\ \mathrm{km}$, soit une diminution d'environ $3\,\%$.

**Le modèle d'équilibre hydrostatique séparé des espèces prédit une ségrégation beaucoup trop forte.** L'hypothèse en cause est celle d'un équilibre hydrostatique propre à chaque espèce, c'est-à-dire d'un air au repos dont les constituants n'échangent rien entre eux. Le phénomène responsable de l'écart est le brassage : les mouvements atmosphériques (convection, turbulence) transportent les espèces ensemble et tendent à homogénéiser leurs fractions molaires.

> [!PIEGE]
> L'équilibre hydrostatique de l'air est un bilan des forces sur le mélange. L'utiliser pour chaque espèce séparément demande que les interactions et le transport entre espèces soient négligeables. Le brassage peut conserver des fractions molaires assez homogènes pendant que la pression totale satisfait le bilan vertical.

### Q13

> [!INDICATION]
> Comparez le profil de vapeur de la figure 4d au profil de masse volumique totale à la même hauteur.

> [!INDICATION]
> Cherchez dans les lignes 13 à 19 du document 3.1 un mécanisme chimique propre à l'ozone.

#### Solution

Dans la troposphère, le refroidissement avec l'altitude réduit la pression de vapeur saturante. L'eau se condense et peut précipiter, ce qui retire de la vapeur à l'air ascendant. Entre le sol et $10\ \mathrm{km}$, la masse volumique de vapeur passe d'environ $7\times10^{-3}$ à $2\times10^{-5}\ \mathrm{kg\,m^{-3}}$ sur la figure 4d du PDF. La masse volumique totale varie beaucoup moins sur la figure 4c, donc la fraction massique de vapeur diminue fortement.

**L'ozone est créé et détruit par photochimie.** Les ultraviolets favorisent sa production dans la stratosphère à partir du dioxygène. La figure 4e montre un maximum de masse volumique d'ozone vers $20$ à $25\ \mathrm{km}$, en accord avec le rôle de la photochimie stratosphérique décrit dans le document 3.1, lignes 13 à 19.

> [!PIEGE]
> La diminution d'une masse volumique partielle ne suffit pas pour conclure à la diminution de la proportion du constituant. Comparez-la à la masse volumique totale. Une espèce qui décroît dans la même proportion conserve sa fraction massique.

### Q14

> [!INDICATION]
> Examinez l'unité de la grandeur $M_d$.

> [!INDICATION]
> Pondérez les masses molaires des espèces par les proportions du tableau 1.

#### Solution

La grandeur $M_d$, en $\mathrm{g\,mol^{-1}}$, est la **masse molaire moyenne** de l'air sec : l'énoncé écrit « masse volumique », mais l'unité impose une masse molaire. Le brassage maintient presque constantes les fractions molaires $x_j$ des constituants secs majoritaires dans la troposphère et la stratosphère. D'après le tableau 1, les contributions majeures viennent du diazote, du dioxygène et de l'argon.

$$M_d=\sum_j x_jM_j.$$

On trouve environ $29\ \mathrm{g\,mol^{-1}}$, valeur adoptée dans la suite. La masse volumique sèche vaut $\rho_d=M_dp/(RT)$ et décroît effectivement avec l'altitude, comme le montre le profil essentiellement sec de la figure 4c.

**4.3 — Atmosphère isentropique sèche**

Un profil isentropique impose une entropie uniforme suivant la verticale. La conservation de l'enthalpie généralisée s'obtient en combinant cette contrainte avec l'hydrostatique.

### Q15

> [!INDICATION]
> Écrivez la différentielle de l'enthalpie massique sous la forme qui fait intervenir l'entropie et la pression.

> [!INDICATION]
> Utilisez le bilan hydrostatique pour faire apparaître l'altitude.

#### Solution

L'identité thermodynamique donne $dh=T\,ds+dp/\rho$. L'entropie massique est uniforme, et l'équilibre hydrostatique impose $dp=-\rho g\,dz$. Il vient

$$dh=-g\,dz.$$

$$\boxed{h^*=h+gz\text{ est constante}.}$$

> [!METHODE]
> L'enthalpie généralisée est reliée à l'énergie potentielle de pesanteur par l'identité thermodynamique. Au cours de cette dérivation, $dh$ et $g\,dz$ sont des énergies par unité de masse et s'expriment en joules par kilogramme.

### Q16

> [!INDICATION]
> Reliez la variation d'enthalpie à celle de température du gaz parfait. Calculez ensuite une pente moyenne sur le segment troposphérique de la figure 4a.

#### Solution

L'enthalpie du gaz parfait vérifie $dh=c_p\,dT$. En différentiant le résultat de Q15, on obtient

$$\boxed{\Gamma_d=\frac{g}{c_p}.}$$

$$\boxed{\Gamma_d\simeq10\ \mathrm{K\,km^{-1}}.}$$

Sur la figure 4a du PDF, la température passe d'environ $288$ à $223\ \mathrm K$ entre $0$ et $10\ \mathrm{km}$. La pente moyenne dans cette partie de la troposphère standard vaut donc environ $6{,}5\ \mathrm{K\,km^{-1}}$ en valeur absolue. **Le profil sec isentropique est plus pentu.**

> [!METHODE]
> Une pente en kelvins par mètre se multiplie par mille pour s'exprimer en kelvins par kilomètre. Les différences de température ont la même valeur numérique en kelvins et en degrés Celsius. Le signe négatif intégré à la définition de $\Gamma_d$ donne une grandeur positive pour un profil qui refroidit vers le haut.

**4.4 — Stabilité d'une atmosphère sèche**

Le test de la parcelle compare l'état de l'air déplacé à l'état ambiant à l'altitude d'arrivée. La séparation entre temps acoustique et temps diffusif justifie les hypothèses thermodynamiques pendant le déplacement.

### Q17

> [!INDICATION]
> Associez l'ajustement de pression à une propagation d'onde et l'échange thermique à une diffusion.

> [!INDICATION]
> Construisez un temps avec chacune des données de la partie 1.2 et la taille de la parcelle.

#### Solution

Sur la taille $\ell=10\ \mathrm m$ de la parcelle, la pression s'ajuste par propagation acoustique et la température s'homogénéise par diffusion thermique. Les temps correspondants sont

$$\tau_p\sim\frac{\ell}{c_{\mathrm{son}}},$$

$$\boxed{\tau_p\sim3\times10^{-2}\ \mathrm s,}$$

$$\tau_{\mathrm{th}}\sim\frac{\ell^2}{\kappa},$$

$$\boxed{\tau_{\mathrm{th}}\sim5\times10^{6}\ \mathrm s.}$$

Même à la vitesse verticale élevée de $10\ \mathrm{m\,s^{-1}}$ du document 3.1, lignes 44 à 47, la traversée d'une distance $\ell$ prend de l'ordre d'une seconde. Les temps encadrent largement cette durée. **On traite la parcelle comme adiabatique et en équilibre de pression avec l'air ambiant.**

> [!METHODE]
> Le temps de propagation d'une onde croît comme la longueur parcourue. Le temps diffusif croît comme son carré, car la distance diffusée pendant $t$ est d'ordre $\sqrt{\kappa t}$. Le petit temps acoustique impose une pression commune pendant que la température de la parcelle garde la mémoire de son déplacement.

### Q18

> [!INDICATION]
> Examinez séparément les échanges d'entropie et la production d'entropie.

> [!INDICATION]
> Combinez une loi de Laplace pour le gaz parfait avec l'équation d'état afin d'éliminer la pression.

#### Solution

La parcelle suit une transformation adiabatique quasi statique. Dans le modèle sans dissipation interne, elle est réversible, donc isentropique. La loi de Laplace, associée à l'équation d'état du gaz parfait, donne $T_p\rho_p^{1-\gamma}=\mathrm{constante}$. Il vient

$$\boxed{\rho_p(z_i+dz)=\rho_p(z_i)\left[\frac{T_p(z_i+dz)}{T_p(z_i)}\right]^{1/(\gamma-1)}.}$$

> [!PIEGE]
> L'absence d'échange de chaleur rend l'évolution adiabatique. Il faut aussi écarter la production d'entropie par dissipation pour employer les lois de Laplace. Dans ce modèle, la mise à l'équilibre mécanique rapide permet une transformation quasi statique et la dissipation est négligée.

### Q19

> [!INDICATION]
> Exprimez la poussée par la masse d'air déplacée.

> [!INDICATION]
> Comparez les températures de l'air déplacé et de l'air ambiant sous la pression commune à l'altitude d'arrivée.

#### Solution

Le poids et la poussée d'Archimède sont les forces retenues. En notant $V_p$ le volume de la parcelle et $\rho_{\mathrm{ext}}$ la masse volumique ambiante, la composante verticale de la résultante vaut

$$F_z=V_p g(\rho_{\mathrm{ext}}-\rho_p).$$

À pression commune, la parcelle est plus dense si elle est plus froide. Sa transformation vérifie $c_p\,dT_p=dp/\rho_p$ par isentropie. La pression ambiante vérifie $dp=-\rho_{\mathrm{ext}}g\,dz$ et les deux masses volumiques coïncident au départ. Après une montée de $dz>0$, le refroidissement de la parcelle est donc $\Gamma_d\,dz$ au premier ordre et celui de l'air ambiant est $\Gamma\,dz$, avec $\Gamma=-dT/dz$.

La force rappelle la parcelle vers sa position initiale lorsque $\Gamma_d>\Gamma$.

$$\boxed{\text{Stabilité convective sèche si }-\frac{dT}{dz}<\Gamma_d.}$$

Le cas d'égalité est neutre au premier ordre.

> [!METHODE]
> Réglez d'abord la comparaison à la même altitude, sous la même pression. Pour une parcelle sèche ascendante, la différence de température avec l'air ambiant est $(\Gamma-\Gamma_d)dz$. Sa masse volumique varie en sens opposé à cette différence. Le raisonnement pour une descente infinitésimale donne une force de rappel sous le même critère.

### Q20

> [!INDICATION]
> Repérez les zones de décroissance, de palier et de remontée de la figure 4a. Appliquez le même critère de stabilité à chacune.

#### Solution

Le gradient de la troposphère standard obtenu en Q16 est d'environ $6{,}5\ \mathrm{K\,km^{-1}}$, inférieur à $\Gamma_d\simeq10\ \mathrm{K\,km^{-1}}$. Dans la stratosphère de la figure 4a, la température est d'abord constante puis croît avec l'altitude, donc $\Gamma\leq0$. **L'atmosphère standard est stable vis-à-vis de la convection sèche.**

**4.5 — Atmosphère isentropique saturée**

Le refroidissement d'une parcelle saturée peut transformer en liquide une partie de sa vapeur. Le bilan énergétique conserve explicitement le terme d'enthalpie associé à ce transfert de masse.

### Q21

> [!INDICATION]
> Additionnez les enthalpies extensives avant de diviser par la masse totale. Retrouvez la fraction d'air sec à partir des fractions définies dans l'énoncé.

#### Solution

L'enthalpie totale est additive dans le modèle de mélange idéal et d'eau liquide séparée. En divisant par la masse totale,

$$\boxed{h=(1-q_e)h_d+q_vh_v+q_lh_l.}$$

### Q22

> [!INDICATION]
> Éliminez l'enthalpie de la vapeur avec la définition de $L$.

> [!INDICATION]
> Estimez la fraction totale d'eau près du sol dans une parcelle faiblement chargée en gouttelettes. Comparez ensuite les termes sensibles.

#### Solution

Avec $h_v=h_l+L$, l'expression de Q21 devient

$$h=h_d+Lq_v+q_e(h_l-h_d).$$

On choisit les origines d'enthalpie de façon que l'eau liquide et l'air sec aient même enthalpie massique à $T_m$, puis on prend $h_d=c_pT$. En négligeant l'effet de la pression sur l'enthalpie du liquide,

$$h_l-h_d\simeq(c_{p,l}-c_p)(T-T_m).$$

Le document 3.4 situe la fraction volumique de vapeur typique entre $0{,}5\,\%$ et $5\,\%$. La fraction massique de vapeur est donc de quelques pour cent au plus dans ces conditions. À titre de borne d'ordre de grandeur pour une parcelle initialement sans liquide près du sol, la figure 3 donne $e_s(313\ \mathrm K)\simeq70\ \mathrm{hPa}$.

Sous $10^3\ \mathrm{hPa}$, la loi des gaz parfaits donne alors $q_e\simeq(M_e/M_d)e_s/p\simeq4\times10^{-2}$. Cette teneur totale se conserve lors d'une condensation en parcelle fermée, tant que le condensat y reste.

Pour $40\ \mathrm K$ d'écart à $T_m$, la correction sensible $q_e(h_l-h_d)$ est de l'ordre de $5\times10^3\ \mathrm{J\,kg^{-1}}$, contre $4\times10^4\ \mathrm{J\,kg^{-1}}$ pour la variation sensible de l'air sec. La formule s'applique dans le régime d'eau totale diluée, avec une faible charge en condensat.

$$\boxed{h^{*,m}\simeq c_pT+Lq_v+gz.}$$

> [!METHODE]
> Le changement de phase redistribue une quantité d'eau fixée entre vapeur et liquide dans le modèle de parcelle fermée. Un changement d'origine d'enthalpie commun aux deux phases apporte alors une constante au bilan de la parcelle. L'écart $L$ entre les deux phases reste mesurable. La saturation fixe la fraction de vapeur pour $T$ et $p$ donnés. L'estimation de l'eau totale requiert aussi l'hypothèse d'une faible charge de liquide.

### Q23

> [!INDICATION]
> Reprenez le raisonnement hydrostatique de Q15 à teneur totale en eau fixée. Pour différencier (10), revenez à l'approximation sur $L$ de Q4.

#### Solution

À composition totale fixée, les échanges de masse entre les deux phases de l'eau s'effectuent à l'équilibre. On peut donc reprendre le bilan de Q15 avec $ds=0$ et $dp=-\rho g\,dz$. L'enthalpie généralisée humide reste constante. Dans l'approximation de $L$ constant établie en Q4, cela donne

$$c_p\frac{dT}{dz}+L\frac{dq_v}{dz}+g\simeq0.$$

$$\boxed{-\frac{dT}{dz}\simeq\frac{g+L\,dq_v/dz}{c_p}.}$$

> [!PIEGE]
> Si les gouttes tombent hors de la parcelle, elles emportent masse et enthalpie. Le bilan fermé avec teneur totale en eau fixée demande que les gouttes restent dans la parcelle durant la transformation étudiée.

### Q24

> [!INDICATION]
> Imaginez une montée sans condensation depuis un état saturé.

> [!INDICATION]
> Comparez les variations relatives de la pression partielle de vapeur et de la pression saturante le long de ce trajet hypothétique.

#### Solution

Si une parcelle initialement saturée montait sans condenser, sa pression partielle de vapeur $e$ décroîtrait proportionnellement à $p$. Avec le gradient sec et l'équilibre hydrostatique de l'air dilué, Q5 et Q16 donnent

$$\frac{d}{dz}\ln\!\left(\frac{e}{e_s}\right)\simeq g\left(\frac{L}{c_pR_vT^2}-\frac{1}{R_dT}\right).$$

Cette dérivée est positive aux températures considérées, puisque $R_vc_pT/(R_dL)$ reste voisin de $0{,}2$ même à $313\ \mathrm K$. L'excès de vapeur se condense lors de l'ascension et l'enthalpie libérée compense une partie du refroidissement dû à la détente. Comme $dq_v/dz<0$, Q23 donne

$$\boxed{\Gamma_s<\Gamma_d.}$$

> [!METHODE]
> Le refroidissement fait baisser la pression saturante, alors que la détente tend à augmenter la fraction de vapeur compatible avec une pression saturante donnée. Comparer les dérivées logarithmiques quantifie lequel de ces deux effets est prépondérant. L'estimation qualitative par la seule baisse de température manquerait l'effet de la pression totale.

### Q25

> [!INDICATION]
> Inventoriez les variables thermodynamiques dont dépend la teneur à saturation. Elles peuvent toutes varier lorsque la parcelle se déplace.

#### Solution

À saturation et dans l'approximation diluée, la masse volumique de vapeur vaut $e_s(T)/(R_vT)$, tandis que la masse volumique totale vaut environ $p/(R_dT)$, avec $R_d=R/M_d$. Leur rapport donne

$$q_s\simeq\frac{R_d}{R_v}\frac{e_s(T)}p.$$

La dérivation le long du profil donne

$$\boxed{\frac{dq_s}{dz}=\left(\frac{\partial q_s}{\partial T}\right)_p\frac{dT}{dz}+\left(\frac{\partial q_s}{\partial p}\right)_T\frac{dp}{dz}.}$$

La première dérivée partielle maintient la pression totale fixée. La seconde maintient la température fixée.

> [!METHODE]
> Dans le modèle des gaz parfaits, le rapport exact $m_v/m_d$ se calcule en divisant les masses volumiques des deux gaz. À teneur totale $q_e$ fixée, il conduit à $q_s=(1-q_e)(R_d/R_v)e_s/(p-e_s)$. L'approximation de Q25 suppose à la fois une faible teneur totale et une pression partielle de vapeur petite devant la pression totale.

### Q26

> [!INDICATION]
> Calculez les deux dérivées à partir du rapport des masses volumiques de vapeur et d'air.

> [!INDICATION]
> Réutilisez la courbe de saturation pour la dérivée thermique et l'équilibre hydrostatique pour la variation de pression.

#### Solution

En dérivant l'expression de $q_s$ et en utilisant la relation de saturation de Q5,

$$\left(\frac{\partial q_s}{\partial T}\right)_p\simeq\frac{Lq_s}{R_vT^2}.$$

$$\left(\frac{\partial q_s}{\partial p}\right)_T\simeq-\frac{q_s}p.$$

L'hydrostatique et l'approximation diluée donnent

$$\frac{dp}{dz}\simeq-\frac{pg}{R_dT}.$$

On substitue dans Q25 pour obtenir, à cet ordre,

$$\boxed{\frac{dq_s}{dz}\simeq\frac{Lq_s}{R_vT^2}\frac{dT}{dz}+\frac{gq_s}{R_dT}.}$$

> [!METHODE]
> Dans la dérivée suivant $z$, le terme dû à une température décroissante est négatif. Le terme dû à une pression décroissante est positif. À température fixée, une même pression partielle de vapeur représente en effet une fraction plus grande de la pression totale.

### Q27

> [!INDICATION]
> Réinjectez la dérivée de la teneur saturante dans le bilan enthalpique. Regroupez les termes proportionnels à la dérivée verticale de la température avant de passer au gradient.

#### Solution

On pose $q_v=q_s$ dans le bilan de Q23 et on utilise Q26. En regroupant les termes,

$$\left(c_p+\frac{L^2q_s}{R_vT^2}\right)\frac{dT}{dz}\simeq-g\left(1+\frac{Lq_s}{R_dT}\right).$$

Ainsi, au niveau d'approximation du modèle,

$$\boxed{\Gamma_s\simeq\frac{g}{c_p}\frac{1+Lq_s/(R_dT)}{1+L^2q_s/(c_pR_vT^2)}.}$$

### Q28

> [!INDICATION]
> Comparez les deux corrections apportées à l'unité au numérateur et au dénominateur. Leur rapport permet d'éliminer la teneur saturante.

#### Solution

Le rapport du terme correctif du numérateur au terme correctif du dénominateur dans (14) vaut

$$\frac{Lq_s/(R_dT)}{L^2q_s/(c_pR_vT^2)}=\frac{R_vc_pT}{R_dL}.$$

À $288\ \mathrm K$, ce rapport est d'environ $0{,}2$. **Le terme en $L^2q_s/(c_pR_vT^2)$ gouverne principalement la variation de $\Gamma_s$ avec la température.**

### Q29

> [!INDICATION]
> Suivez une isobare. Comparez la variation de la pression saturante à celle des facteurs algébriques en température.

> [!INDICATION]
> Examinez ensuite le régime où les deux corrections en teneur saturante deviennent petites.

#### Solution

À pression fixée, $q_s$ croît fortement avec la température. D'après Q5, la dérivée logarithmique du terme dominant vaut

$$\frac{d}{dT}\ln\!\left(\frac{q_s}{T^2}\right)\simeq\frac1T\left(\frac{L}{R_vT}-2\right).$$

Elle est positive dans le domaine étudié. La hausse du terme correctif du dénominateur l'emporte sur celle du numérateur dans le régime dilué. Sur la figure 7 du PDF, à $800\ \mathrm{hPa}$, passer de l'isovaleur $8$ à l'isovaleur $5\ \mathrm{K\,km^{-1}}$ correspond par exemple à une hausse de la température d'environ $255$ à $285\ \mathrm K$.

**$\Gamma_s$ diminue donc quand $T$ augmente**, jusqu'à environ $3\ \mathrm{K\,km^{-1}}$ vers $315\ \mathrm K$ à $10^3\ \mathrm{hPa}$ sur la figure 7. Du côté froid, la forte baisse de la pression saturante rend $q_s/T^2$ très faible.

$$\boxed{\Gamma_s\simeq\Gamma_d.}$$

On retrouve ainsi environ $10\ \mathrm{K\,km^{-1}}$.

> [!METHODE]
> Pour vérifier le signe sans isoler seulement le terme dominant, notez $A=Lq_s/(R_dT)$ et $C=L^2q_s/(c_pR_vT^2)$. Posez aussi $r=A/C$ et $x=L/(R_vT)$.
>
> À pression fixée, la dérivée en température de $(1+A)/(1+C)$ est du signe de $(r-1)x+2-r+A$.
>
> Près des conditions étudiées, $r$ vaut environ $0{,}2$, $x$ est voisin de $20$ et $A=x e_s/p$ est petit devant $x$ en régime dilué.

### Q30

> [!INDICATION]
> Déplacez virtuellement une parcelle saturée vers le haut. Comparez sa température à celle du milieu à l'altitude d'arrivée, où leurs pressions coïncident.

#### Solution

Dans l'approximation diluée, on compare les masses volumiques à la même pression à partir des températures, comme en Q19. La parcelle saturée montante se refroidit selon $\Gamma_s$. Elle subit une force de rappel si elle se refroidit plus vite que le profil ambiant.

$$\boxed{\text{Stabilité convective en air saturé si }-\frac{dT}{dz}<\Gamma_s.}$$

> [!PIEGE]
> La pente du profil ambiant et celle que suit la parcelle déplacée ont des rôles différents. Le critère sec vaut avant saturation. Dès qu'une ascendance sature la parcelle, la condensation change le gradient de la parcelle et peut permettre au mouvement de s'amplifier.

### Q31

> [!INDICATION]
> Appliquez le critère à un point chaud de basse troposphère, puis à un point froid. Comparez dans chaque cas le gradient de transformation de la parcelle à celui du profil ambiant.

#### Solution

Sur la figure 7 du PDF, vers $288\ \mathrm K$ et $10^3\ \mathrm{hPa}$, on lit $\Gamma_s\simeq5\ \mathrm{K\,km^{-1}}$. On retrouve cet ordre de grandeur par (14), avec $e_m\simeq6\ \mathrm{hPa}$ (figure 3) et $q_s\simeq10^{-2}$ déduit de (8) à cette température.

Le gradient de la figure 4a est d'environ $6{,}5\ \mathrm{K\,km^{-1}}$ dans la troposphère standard. **En basse troposphère, ce gradient est stable pour une parcelle sèche et instable pour une parcelle saturée.** C'est une instabilité conditionnelle. Plus haut, vers $220\ \mathrm K$ et quelques centaines d'hectopascals, la limite froide de Q29 donne un gradient saturé proche du gradient sec. Le même gradient ambiant est alors compatible avec la stabilité à la convection saturée.

## Partie 5 — Radiation

Le modèle commence par séparer le solaire du rayonnement terrestre. Il passe ensuite d'une profondeur optique commune à l'infrarouge à un traitement spectral. Gardez la même convention pour le flux net montant, qu'il serve à un bilan local ou à un bilan global.

**5.1 — Spectres**

### Q32

> [!INDICATION]
> Utilisez la loi de déplacement de Wien puis les deux rapports de longueurs d'onde donnés dans la partie 1.4.

#### Solution

La loi de déplacement de Wien, appliquée à la surface à $T_0=288\ \mathrm K$, donne

$$\lambda_m=\frac{2{,}898\times10^{-3}\ \mathrm{K\,m}}{T_0}.$$

$$\boxed{\lambda_m\simeq10\ \mu\mathrm m.}$$

D'après la partie 1.4, $98\,\%$ du flux est émis entre $0{,}5\lambda_m$ et $8\lambda_m$. **L'essentiel de l'énergie se trouve entre $5$ et $80\ \mu\mathrm m$, dans l'infrarouge.**

> [!METHODE]
> La loi de Wien place le maximum du spectre exprimé par unité de longueur d'onde. Les deux bornes qui contiennent $98\,\%$ de la puissance proviennent de l'intégration du spectre. Une petite fraction du flux subsiste de part et d'autre de ces bornes.

### Q33

> [!INDICATION]
> Ramenez les abscisses de la figure 8 à l'unité utilisée à la question précédente. Comparez les pics et les intervalles qui transportent l'essentiel de l'énergie.

#### Solution

Sur la figure 8 du PDF, le pic solaire se situe vers $500\ \mathrm{nm}$, soit $0{,}5\ \mu\mathrm m$, dans le visible, pour une irradiance d'environ $2\ \mathrm{W\,m^{-2}\,nm^{-1}}$. À l'extrémité tracée, vers $2500\ \mathrm{nm}$, elle est tombée sous $0{,}1\ \mathrm{W\,m^{-2}\,nm^{-1}}$. Le maximum terrestre se situe à une longueur d'onde environ vingt fois supérieure. **Les bandes qui transportent l'essentiel de l'énergie sont suffisamment éloignées pour traiter séparément le solaire et l'infrarouge terrestre.**

**5.2 — Équilibre radiatif**

Les deux flux hémisphériques obéissent à des équations analogues, avec des signes opposés. Leur somme et leur différence permettent d'intégrer le modèle gris avec les conditions aux limites.

### Q34

> [!INDICATION]
> Pensez à une cuve de spectrophotométrie. Écrivez d'abord le bilan sur une tranche élémentaire de solution.

#### Solution

On retrouve la **loi de Beer-Lambert**, employée par exemple en spectrophotométrie. Le flux perdu dans une tranche est proportionnel au flux incident, à la concentration de l'absorbant et à l'épaisseur traversée.

### Q35

> [!INDICATION]
> Comparez le flux sortant par la face supérieure au flux entrant par la face inférieure.

> [!INDICATION]
> Introduisez la profondeur optique après avoir identifié le gain et la perte.

#### Solution

En montant, le flux gagne l'émission $A_\lambda k_\lambda\rho\,dz$ de la tranche et perd $I_\lambda k_\lambda\rho\,dz$ par absorption.

$$dI_\lambda=(A_\lambda-I_\lambda)k_\lambda\rho\,dz.$$

Comme $d\tau_\lambda=-k_\lambda\rho\,dz$ et $A_\lambda=B_\lambda/\pi$,

$$\boxed{\frac{dI_\lambda}{d\tau_\lambda}=I_\lambda-\frac{B_\lambda}{\pi}.}$$

> [!PIEGE]
> La profondeur optique est sans dimension et augmente vers le bas. Quand on calcule la variation en suivant un rayon montant, le signe de $d\tau_\lambda$ est opposé à celui de $dz$. Le signe de la perte par absorption en découle après le bilan énergétique.

### Q36

> [!INDICATION]
> Comparez, dans la même tranche horizontale, le chemin parcouru par un rayon vertical et par un rayon incliné.

#### Solution

Un rayon oblique d'angle $\theta$ avec la verticale traverse une longueur $dz/\cos\theta$, supérieure à l'épaisseur verticale $dz$. **L'intégration hémisphérique accroît donc l'épaisseur optique effective**, ce qui explique $\zeta>1$.

### Q37

> [!INDICATION]
> Suivez le flux descendant dans son sens de propagation. Vérifiez si sa coordonnée optique croît ou décroît au fil du trajet.

#### Solution

Le flux descendant $D_\lambda$ est positif dans son sens de propagation, où $\tau_\lambda$ augmente. Son gain par émission est $B_\lambda\,d\tau_\lambda$ et sa perte par absorption est $D_\lambda\,d\tau_\lambda$.

$$\boxed{\frac{dD_\lambda}{d\tau_\lambda}=B_\lambda-D_\lambda.}$$

> [!METHODE]
> $U_\lambda$ et $D_\lambda$ représentent des puissances surfaciques positives dans leurs hémisphères respectifs. Le flux vertical algébrique vaut $U_\lambda-D_\lambda$. Cette convention permet de passer directement du flux net à la divergence qui chauffe ou refroidit l'air.

### Q38

> [!INDICATION]
> Intégrez les deux équations spectrales sur le domaine $L$.

> [!INDICATION]
> Quel changement d'hypothèse permet de sortir la dérivée de l'intégrale avant de former la somme et la différence ?

#### Solution

Dans l'approximation grise, la dérivée par rapport à $\tau$ commute avec l'intégration sur $\lambda\geq5\ \mu\mathrm m$. On note ici $B$ l'intégrale de $B_\lambda$ sur cette bande. En soustrayant et en additionnant les deux équations de transfert, on obtient

$$\boxed{\frac{d(U_L-D_L)}{d\tau}=U_L+D_L-2B.}$$

$$\boxed{\frac{d(U_L+D_L)}{d\tau}=U_L-D_L.}$$

### Q39

> [!INDICATION]
> Faites le bilan du flux algébrique à travers les deux faces d'une tranche. Quel déséquilibre produirait une variation de sa température ?

#### Solution

Le flux net ascendant est $U_L-D_L$. Dans la tranche, la puissance radiative reçue par unité de volume est l'opposé de la divergence verticale de ce flux. L'équilibre radiatif local impose une puissance nette nulle.

$$\boxed{\frac{d(U_L-D_L)}{dz}=0.}$$

> [!PIEGE]
> À l'équilibre radiatif local, la tranche continue d'absorber et d'émettre. L'égalité des flux nets aux deux faces est une condition sur la différence des deux échanges, qui peut être nulle même pour des échanges individuels importants.

### Q40

> [!INDICATION]
> Identifiez le rayonnement qui entre par la limite supérieure. Comparez ses longueurs d'onde caractéristiques au domaine d'intégration de $D_L$.

#### Solution

Le rayonnement entrant au sommet est essentiellement solaire. La figure 8 montre une irradiance solaire déjà quasi nulle à $2{,}5\ \mu\mathrm m$ et décroissante (Q33) : on néglige sa contribution au-delà de $5\ \mu\mathrm m$. On applique donc la condition au bord

$$\boxed{D_L(0)=0.}$$

### Q41

> [!INDICATION]
> Dérivez l'équation portant sur la somme des flux.

> [!INDICATION]
> Déterminez ensuite la pente et la constante à l'aide du flux net et des conditions au sommet.

#### Solution

Le flux net est constant par Q39. Au sommet, Q40 donne sa valeur $U_{Lt}$.

$$U_L-D_L=U_{Lt}.$$

Dans l'air où $d\tau/dz\ne0$, la constance se traduit aussi par une dérivée nulle par rapport à $\tau$. D'après (18),

$$\boxed{\frac{d^2(U_L+D_L)}{d\tau^2}=0.}$$

La somme a donc pour pente $U_{Lt}$ et pour valeur initiale $U_{Lt}$. L'équation (17) donne en outre $2B=U_L+D_L$. On en déduit

$$\boxed{U_L(\tau)=U_{Lt}\left(1+\frac{\tau}{2}\right).}$$

$$\boxed{D_L(\tau)=U_{Lt}\frac{\tau}{2}.}$$

$$\boxed{B(\tau)=\frac{U_{Lt}}{2}(1+\tau).}$$

> [!METHODE]
> L'équilibre local fixe le flux net, c'est-à-dire la différence des deux flux directionnels. Les flux montant et descendant augmentent tous les deux lorsque l'on s'enfonce dans l'atmosphère grise. L'absorption et l'émission se répètent entre les couches.

### Q42

> [!INDICATION]
> Revenez de la profondeur optique à la quantité d'absorbant qui se trouve au-dessus de $z$.

> [!INDICATION]
> Pour estimer une hauteur d'échelle, rapprochez la masse surfacique de vapeur de sa masse volumique près du sol.

#### Solution

La profondeur optique mesure la colonne absorbante au-dessus de $z$. Si la masse volumique de l'absorbant décroît exponentiellement et si son coefficient d'absorption est constant, son intégrale de $z$ au sommet décroît avec la même hauteur d'échelle.

L'eau est le principal contributeur au tableau 2. Sur la figure 4d du PDF, sa masse volumique au sol vaut environ $7\times10^{-3}\ \mathrm{kg\,m^{-3}}$. La légende de la figure 4 donne sa masse par unité de surface $m_v^{\mathrm{col}}=14{,}4\ \mathrm{kg\,m^{-2}}$. La hauteur d'échelle d'un profil exponentiel équivalent serait

$$H_v=\frac{m_v^{\mathrm{col}}}{\rho_v(0)}.$$

$$\boxed{H_v\simeq2\ \mathrm{km}.}$$

La décroissance rapide de la vapeur explique que la hauteur d'échelle effective $H_a$ soit plus petite que celle de la masse d'air.

### Q43

> [!INDICATION]
> Reliez le terme source à la température locale. Réintroduisez l'altitude par la loi de profondeur optique.

#### Solution

L'intégrale du terme source de Planck dans l'infrarouge est assimilée à son intégrale totale, $\sigma T^4$, puisque cette bande contient l'essentiel de l'émission (Q32). En substituant (21) dans le résultat de Q41,

$$\boxed{\sigma T(z)^4=\frac{U_{Lt}}2\left(1+\tau_0e^{-z/H_a}\right).}$$

### Q44

> [!INDICATION]
> Comparez la section qui intercepte les rayons à la surface sur laquelle on moyenne le bilan.

> [!INDICATION]
> Retirez la part réfléchie de la puissance solaire interceptée.

#### Solution

La Terre intercepte le rayonnement solaire sur le disque d'aire $\pi R_{\mathrm T}^2$. Le flux moyen sortant est compté sur la sphère d'aire $4\pi R_{\mathrm T}^2$. L'équilibre énergétique global donne par conséquent

$$U_{Lt}=\frac{(1-\alpha)F}{4}.$$

$$\boxed{U_{Lt}\simeq2{,}4\times10^2\ \mathrm{W\,m^{-2}}.}$$

> [!METHODE]
> La constante solaire est rapportée à une surface perpendiculaire aux rayons. L'intégration sur l'hémisphère éclairé revient à projeter sa surface sur cette direction. Le facteur $1/4$ apparaît quand on divise la puissance ainsi interceptée par l'aire du globe entier.

### Q45

> [!INDICATION]
> Prenez la limite du profil lorsque l'épaisseur optique au-dessus du point tend vers zéro. Évaluez la racine quatrième à l'aide de deux racines carrées.

#### Solution

La limite $\tau\to0$ de (22) fixe la température $T_t$ en haut de l'atmosphère.

$$T_t=\left(\frac{U_{Lt}}{2\sigma}\right)^{1/4}.$$

$$\boxed{T_t\simeq2{,}1\times10^2\ \mathrm K.}$$

### Q46

> [!INDICATION]
> Commencez par évaluer le profil à $z=0$.

> [!INDICATION]
> Pour obtenir directement la pente en fonction de la température locale, prenez la dérivée logarithmique de (22).

#### Solution

Au sol, on a $\tau=\tau_0$.

$$T(0)=T_t(1+\tau_0)^{1/4}.$$

La valeur intermédiaire est voisine de $335\ \mathrm K$, avant l'arrondi demandé.

$$\boxed{T(0)\simeq3\times10^2\ \mathrm K.}$$

La dérivée logarithmique de (22) donne la pente au sol.

$$\left.\frac{dT}{dz}\right|_{0}=-\frac{T(0)\tau_0}{4H_a(1+\tau_0)}.$$

$$\boxed{\left.\frac{dT}{dz}\right|_{0}\simeq-3\times10^1\ \mathrm{K\,km^{-1}}.}$$

Le gradient thermique étant l'opposé de la pente, il vaut environ $35\ \mathrm{K\,km^{-1}}$ avant arrondi.

> [!METHODE]
> La dérivée logarithmique ramène une puissance quatrième à une pente proportionnelle à la température. Le signe moins de la pente vient de la diminution de l'épaisseur optique au-dessus du point. Le gradient thermique défini dans le sujet est positif pour ce refroidissement vertical.

### Q47

> [!INDICATION]
> Placez d'abord le point au sol, sa tangente et la limite supérieure. Évaluez ensuite quelques points espacés d'une hauteur d'échelle.

#### Solution

Posons $x=\tau_0e^{-z/H_a}$. La pente du profil calculé est

$$\frac{dT}{dz}=-\frac{T_t x}{4H_a(1+x)^{3/4}}.$$

Comme $x/(1+x)^{3/4}$ croît avec $x$ et que $x$ diminue avec $z$, la pente est négative et se rapproche de zéro avec l'altitude. **Le profil décroît, est convexe et tend vers l'asymptote horizontale $T=T_t$.** Les points calculés par (22) permettent de le tracer.

| $z$ (km) | 0 | 2 | 4 | 6 | 8 | 10 | Limite |
|---|---:|---:|---:|---:|---:|---:|---:|
| $T$ (K), repères de tracé | 335 | 278 | 244 | 226 | 219 | 216 | 214 |

```text
T (K)
340 |●
320 | ╲
300 |  ╲
280 |   ●
260 |     ╲
240 |       ●─╮
220 |           ●───●───●····
    +------------------------- z (km)
     0   2   4   6   8   10
```

### Q48

> [!INDICATION]
> Éliminez le flux sortant entre les définitions des deux températures.

> [!INDICATION]
> Cherchez ensuite à quelle profondeur optique le profil calculé atteint la température d'émission.

#### Solution

Au sommet, $\sigma T_t^4=U_{Lt}/2$. La température d'émission est définie par $\sigma T_e^4=U_{Lt}$. Il vient

$$\boxed{T_e=2^{1/4}T_t.}$$

$$\boxed{T_e\simeq2{,}5\times10^2\ \mathrm K.}$$

**La température d'émission est supérieure à la température du sommet.** Dans le profil (22), la température locale atteint $T_e$ à $\tau=1$, au-dessous du sommet. Le flux émergent correspond dans ce modèle à une émission effective de couches plus basses et plus chaudes.

> [!METHODE]
> $T_e$ traduit le flux émergent par une température unique. L'identification avec $\tau=1$ est exacte pour l'isotherme du profil gris calculé, mais le flux physique provient d'un ensemble de couches. Les couches d'épaisseur optique bien supérieure à l'unité sont masquées et les couches très transparentes émettent peu.

**5.3 — Équilibre radiatif-convectif**

Une fois l'instabilité du profil radiatif établie, le sujet prescrit la pente troposphérique. La hauteur de la tropopause devient l'inconnue du raccord entre la zone convective et la partie supérieure.

### Q49

> [!INDICATION]
> Comparez le gradient radiatif au voisinage du sol à celui que suivrait une parcelle saturée déplacée. Suivez le sens de la poussée résultante.

#### Solution

Le gradient radiatif juste au-dessus du sol vaut environ $35\ \mathrm{K\,km^{-1}}$ d'après Q46. Or, d'après Q24 et Q16, $\Gamma_s<\Gamma_d$ et $\Gamma_d\simeq10\ \mathrm{K\,km^{-1}}$. Une parcelle saturée déplacée vers le haut près du sol se refroidit donc moins que son environnement et continue de monter. **Le profil radiatif est convectivement instable au voisinage du sol.**

### Q50

> [!INDICATION]
> Relevez dans les documents une longueur de trajet dans la troposphère et une vitesse d'ascendance. Utilisez bien la composante verticale de la vitesse.

#### Solution

Le document 3.1, lignes 10 à 12, donne une épaisseur troposphérique $H$ de l'ordre de $10\ \mathrm{km}$ aux latitudes tempérées. Les lignes 44 à 47 indiquent des ascendances rapides de vitesse $w\sim10\ \mathrm{m\,s^{-1}}$.

$$t_{\mathrm{conv}}\sim\frac{H}{w}.$$

$$\boxed{t_{\mathrm{conv}}\sim10^3\ \mathrm s.}$$

### Q51

> [!INDICATION]
> Choisissez une durée de nuit et une baisse plausible de température.

> [!INDICATION]
> Extrapolez la vitesse moyenne de refroidissement pour obtenir un temps associé à une variation relative d'ordre unité.

#### Solution

On estime qu'une nuit claire de durée $\Delta t\sim10\ \mathrm h$ peut s'accompagner d'une baisse $\Delta T$ de quelques kelvins, par exemple $5\ \mathrm K$. La vitesse moyenne de refroidissement est alors d'ordre $\Delta T/\Delta t$. Le temps associé à une variation d'ordre $T_0$ à cette vitesse est

$$t_{\mathrm{rad}}\sim\frac{T_0}{\Delta T}\,\Delta t.$$

$$\boxed{t_{\mathrm{rad}}\sim2\times10^6\ \mathrm s.}$$

Cette estimation empirique donne quelques semaines, soit une durée bien supérieure au temps de convection.

> [!METHODE]
> La durée estimée est le quotient de la durée d'observation par la baisse relative $|\Delta T|/T_0$. Une température absolue en kelvins est requise. Le choix de la baisse nocturne est un ordre de grandeur et l'extrapolation sert à comparer des échelles, pas à prévoir un refroidissement prolongé.

### Q52

> [!INDICATION]
> Partez de l'instabilité mise en évidence en Q49. Comparez le temps de redistribution verticale de chaleur au temps du refroidissement radiatif.

#### Solution

La convection déclenchée par le profil instable transporte rapidement de l'énergie et réduit le gradient. Comme $t_{\mathrm{conv}}\ll t_{\mathrm{rad}}$, le rayonnement agit sur une colonne que la convection ramène rapidement au seuil de stabilité. **On prescrit donc le gradient de l'adiabatique saturée dans la zone convective.** Le flux sortant reste déterminé par l'équilibre radiatif global.

### Q53

> [!INDICATION]
> Précisez quel flux est émis par le sol noir.

> [!INDICATION]
> À la tropopause, estimez l'épaisseur optique qui reste à traverser et examinez le flux descendant dans cette limite.

#### Solution

Au sol, la surface est assimilée à un corps noir à la même température $T_s=T(0)$ que l'air à son contact. Le flux montant de surface vaut donc $B(0)$ et le rapport $B/U_L$ vaut $1$.

La tropopause $H_t$ est sous le sommet radiatif, mais $\tau(H_t)=\tau_0e^{-H_t/H_a}$ est faible lorsque $H_t$ vaut plusieurs $H_a$. Au premier ordre retenu, la partie supérieure est en équilibre radiatif local et la relation de Q41 y donne

$$\frac{B(H_t)}{U_L(H_t)}\simeq\frac12.$$

L'interpolation (23) donne précisément $1$ et $1/2$ aux deux bornes.

> [!PIEGE]
> La tropopause borne la zone convective. Le sommet radiatif est la limite où la colonne d'absorbant restante est négligeable. À la tropopause, l'approximation $\tau(H_t)\ll1$ permet de rapprocher les deux conditions de bord. Avec la hauteur calculée en Q60, $\tau(H_t)$ est de l'ordre de $3\times10^{-2}$.

### Q54

> [!INDICATION]
> Divisez l'équation de transfert ascendante par le flux. Utilisez ensuite l'interpolation proposée pour $B/U_L$.

#### Solution

La division de l'équation de transfert intégrée du flux montant par $U_L$ donne $d\ln U_L/d\tau=1-B/U_L$. Avec (23),

$$\boxed{\frac{d\ln U_L}{d\tau}=\frac{z}{2H_t}.}$$

### Q55

> [!INDICATION]
> Repérez le sens de croissance de chaque coordonnée. Appliquez la règle de dérivation d'une fonction composée.

#### Solution

D'après (21), $d\tau/dz=-\tau/H_a$. Par composition,

$$\boxed{\frac{d\ln U_L}{dz}=-\frac{\tau_0 z}{2H_tH_a}e^{-z/H_a}.}$$

### Q56

> [!INDICATION]
> Intégrez l'expression précédente entre le sol et la tropopause.

> [!INDICATION]
> Intégrez par parties pour isoler la correction associée à une tropopause de hauteur finie.

#### Solution

On intègre Q55 entre le sol et la tropopause. Une intégration par parties donne

$$\ln\!\left[\frac{U_L(H_t)}{U_L(0)}\right]=-\frac{\tau_0H_a}{2H_t}\left[1-\left(1+\frac{H_t}{H_a}\right)e^{-H_t/H_a}\right].$$

Quand $H_a\ll H_t$, la correction exponentielle devient petite.

$$\boxed{\ln\!\left[\frac{U_L(H_t)}{U_L(0)}\right]\simeq-\frac{\tau_0H_a}{2H_t}.}$$

> [!METHODE]
> Dans l'intégrale, en passant à la variable $x=z/H_a$, il reste le noyau $x e^{-x}$. Sa primitive $-(x+1)e^{-x}$ explique la correction exponentielle. Pour les données numériques, $H_t/H_a$ est voisin de $5$ et cette correction vaut environ $4\,\%$.

### Q57

> [!INDICATION]
> Reliez la fonction source à $T_t$. Reprenez le bilan radiatif dans la partie située au-dessus de la zone convective, en tenant compte de sa faible épaisseur optique.

#### Solution

La couche supérieure est isotherme à $T_t$ dans ce modèle. Pour la faible épaisseur optique résiduelle de Q53, le flux montant à la tropopause est proche du flux sortant. Le rapport $B/U_L\simeq1/2$ et la loi de Stefan donnent

$$\boxed{U_L(H_t)\simeq2\sigma T_t^4.}$$

### Q58

> [!INDICATION]
> Exprimez la température du sol à partir du gradient troposphérique.

> [!INDICATION]
> Écrivez le quotient des flux avec la loi de Stefan, puis identifiez la variable de développement du logarithme.

#### Solution

Le gradient troposphérique prescrit donne $T_s=T_t+\Gamma H_t$. Le sol et l'air au contact partagent $T_s$, et la condition d'émission noire impose $U_L(0)\simeq\sigma T_s^4$. Avec Q57,

$$\ln\!\left[\frac{U_L(H_t)}{U_L(0)}\right]\simeq\ln 2-4\ln\!\left(1+\frac{\Gamma H_t}{T_t}\right).$$

Au premier ordre en $\Gamma H_t/T_t$, il vient

$$\boxed{\ln\!\left[\frac{U_L(H_t)}{U_L(0)}\right]\simeq\ln 2-\frac{4\Gamma H_t}{T_t}.}$$

> [!PIEGE]
> Deux petits paramètres interviennent à des étapes différentes. Le rapport $H_a/H_t$ contrôle la troncature de l'intégrale de Q56, tandis que $\Gamma H_t/T_t$ contrôle le développement du logarithme. Le second vaut environ $0{,}3$ ici, ce qui limite la précision de la hauteur obtenue.

### Q59

> [!INDICATION]
> Égalez les deux expressions du même logarithme et éliminez le dénominateur. Examinez ensuite le signe des racines.

#### Solution

En égalant les approximations de Q56 et Q58, on obtient l'équation du second degré

$$\frac{4\Gamma}{T_t}H_t^2-(\ln 2)H_t-\frac{\tau_0H_a}{2}=0.$$

Le produit des racines est négatif. Avec $C=2\ln 2$, la seule racine positive est

$$\boxed{H_t=\frac{CT_t+\sqrt{C^2T_t^2+32\Gamma\tau_0H_aT_t}}{16\Gamma}.}$$

### Q60

> [!INDICATION]
> Gardez des unités cohérentes pour $\Gamma$ et $H_a$. Comparez la hauteur calculée aux observations du document 3.1 en tenant compte de la latitude.

#### Solution

On utilise $T_t\simeq214\ \mathrm K$ avant l'arrondi de Q45 et on compte les hauteurs en kilomètres. Dans (28), le premier terme du numérateur, $CT_t$, vaut environ $300\ \mathrm K$.

Sous la racine, les deux termes valent respectivement environ $9\times10^4$ et $4{,}5\times10^5\ \mathrm{K^2}$. La racine est donc voisine de $730\ \mathrm K$, et le dénominateur vaut $104\ \mathrm{K\,km^{-1}}$.

$$\boxed{H_t\simeq10\ \mathrm{km}.}$$

Le document 3.1, lignes 10 à 12, donne une dizaine de kilomètres aux latitudes tempérées, environ $7\ \mathrm{km}$ aux pôles et près de $20\ \mathrm{km}$ à l'équateur. **Le modèle retrouve l'ordre de grandeur aux latitudes tempérées.** L'approximation de Q58 reste grossière, car $\Gamma H_t/T_t\simeq0{,}3$.

**Effet d'un changement de la concentration en gaz à effet de serre**

### Q61

> [!INDICATION]
> Comparez les temps de retour à l'équilibre du tableau 3. Cherchez quel mécanisme retire l'excès de vapeur de l'atmosphère.

#### Solution

Le tableau 3 donne environ $10$ jours pour le retour à l'équilibre de la vapeur d'eau excédentaire, éliminée par précipitation. Il indique un temps de plusieurs décennies pour le dioxyde de carbone, assorti d'une forte incertitude. **Un apport direct de vapeur est rapidement résorbé par le cycle de l'eau, tandis qu'un excès de dioxyde de carbone persiste et peut s'accumuler sous l'effet d'émissions continues.**

### Q62

> [!INDICATION]
> Repérez dans (28) le paramètre qui traduit l'absorption accrue à albédo fixé.

> [!INDICATION]
> Pour tracer chaque profil, placez le raccord avec le palier $T_t$ et l'intersection avec l'isotherme $T_e$.

#### Solution

À coefficient d'absorption par unité de masse inchangé, davantage de dioxyde de carbone augmente la profondeur optique effective $\tau_0$. À albédo fixé, $T_t$ et $T_e$ restent fixées par le bilan au sommet. La racine positive de (28) augmente avec $\tau_0$, donc la nouvelle tropopause $H_t'$ est plus élevée.

Pour chaque valeur de $H_t$, le profil se trace d'après

$$T(z)=T_t+\Gamma\max(H_t-z,0).$$

Le niveau $H_e$ se trouve en intersectant le profil avec l'isotherme $T=T_e$.

$$H_e=H_t-\frac{T_e-T_t}{\Gamma}.$$

On trace les deux segments de pente $-\Gamma$ à partir des repères suivants, puis on prolonge chacun par le palier horizontal $T_t$ au-delà de sa tropopause.

| Repère | Concentration initiale | Concentration plus élevée |
|---|---|---|
| Surface | $(0,T_t+\Gamma H_t)$ | $(0,T_t+\Gamma H_t')$ |
| Émission | $(H_e,T_e)$ | $(H_e',T_e)$ |
| Tropopause | $(H_t,T_t)$ | $(H_t',T_t)$ |

Allure des courbes, avec le profil initial repéré par $1$ et le profil enrichi par $2$.

~~~text
  T ↑
  │ 2
  │   ╲
  │     ╲
  │       ╲
  │ 1       ╲
  │   ╲       ╲
  │     ╲       ╲
  │       ╲       ╲
  │         ╲       ╲
 Te ··········●·······●·············
  │             ╲       ╲
  │               ╲       ╲
 Tt                 ●───────●───────
  └─┬─────────┬─────┬─┬─────┬──────→ z
    0        He       He′
                   Ht      Ht′
~~~

Le premier niveau d'émission vaut environ $4\ \mathrm{km}$ pour $H_t\simeq10\ \mathrm{km}$. Les deux niveaux se décalent de la même distance, $H_e'-H_e=H_t'-H_t$.

$$\boxed{T_s'-T_s=\Gamma(H_t'-H_t).}$$

**La température de surface augmente.**

> [!METHODE]
> La puissance solaire moyenne absorbée fixe $T_e$ lors de la comparaison. À gradient imposé, le réchauffement de la surface est le produit du gradient par le déplacement vertical de cette isotherme. La température d'émission du bilan peut rester fixe pendant que la température de surface augmente.

**5.4 — Étude en fonction de la longueur d'onde**

Reliez trois grandeurs que les figures présentent séparément. Le coefficient d'absorption donne l'opacité après résolution du bilan de colonne. La radiance donne une température de brillance. Le profil thermique et l'opacité localisent la zone d'émission.

### Q63

> [!INDICATION]
> Intégrez la masse de chaque gaz sur la colonne et associez-lui son coefficient spectral.

> [!INDICATION]
> Une fois les unités vérifiées, additionnez les deux contributions pour une même longueur d'onde.

#### Solution

Dans l'hydrostatique, la colonne d'air a pour masse par unité de surface $p(0)/g$. Près du sol, la figure 4b du PDF indique environ $10^3\ \mathrm{hPa}$. Avec la fraction massique donnée pour le dioxyde de carbone et la colonne d'eau fournie dans la légende de la figure 4,

$$m_{\mathrm{CO_2}}^{\mathrm{col}}=450\times10^{-6}\frac{p(0)}{g}.$$

$$m_{\mathrm{CO_2}}^{\mathrm{col}}\simeq5\ \mathrm{kg\,m^{-2}}.$$

On a $m_v^{\mathrm{col}}=14{,}4\ \mathrm{kg\,m^{-2}}$. Dans la convention optique verticale, les contributions spectrales s'additionnent.

$$\tau_\lambda(0)=k_{\lambda,\mathrm{CO_2}}m_{\mathrm{CO_2}}^{\mathrm{col}}+k_{\lambda,v}m_v^{\mathrm{col}}.$$

Sur l'ordonnée logarithmique de la figure 11 du PDF, dans le cœur de la bande vers $650$ à $670\ \mathrm{cm^{-1}}$, le coefficient du dioxyde de carbone est de l'ordre de $10^2$ à $10^3\ \mathrm{m^2\,kg^{-1}}$, avec des pointes plus fortes. La contribution de l'eau y est secondaire. On trouve ainsi **$\tau_{\lambda_1}(0)$ d'ordre $10^3$ et une forte opacité**.

Vers $900\ \mathrm{cm^{-1}}$, le coefficient du dioxyde de carbone est de l'ordre de $10^{-5}$ à $10^{-4}\ \mathrm{m^2\,kg^{-1}}$. Entre les raies d'eau, le coefficient de l'eau est de l'ordre de $10^{-2}\ \mathrm{m^2\,kg^{-1}}$. On estime **$\tau_{\lambda_2}(0)$ d'ordre $10^{-1}$ dans la fenêtre**, avec une absorption plus marquée sur certaines raies. Le facteur hémisphérique de Q36 est d'ordre unité et laisse subsister ce contraste.

> [!METHODE]
> Le coefficient d'absorption est donné par kilogramme d'absorbant. La grandeur $p(0)/g$ compte toute la masse d'air de la colonne. Multipliez-la d'abord par la fraction massique appropriée, puis par le coefficient à la longueur d'onde étudiée.

### Q64

> [!INDICATION]
> Identifiez sur la figure 10 le corps noir qui aurait la même radiance à la longueur d'onde étudiée.

> [!INDICATION]
> Reportez cette température sur la figure 4a en tenant compte de la transparence de la colonne.

#### Solution

À chaque nombre d'onde, on compare la courbe mesurée de la figure 10 du PDF aux courbes de corps noir tracées sur le même graphe. Vers $650\ \mathrm{cm^{-1}}$, la radiance correspond à une température de brillance voisine de $220\ \mathrm K$.

Vers $900\ \mathrm{cm^{-1}}$, la courbe est entre $275$ et $300\ \mathrm K$, plus près de $300\ \mathrm K$, soit environ $290\ \mathrm K$.

Sur le profil de la figure 4a, $220\ \mathrm K$ correspond à un niveau élevé d'ordre $10\ \mathrm{km}$, au voisinage de la tropopause ou dans la basse stratosphère. La présence du minimum stratosphérique empêche une inversion unique de la température en altitude. À $15\ \mu\mathrm m$, la surface est masquée par la grande profondeur optique. Les couches qui contribuent efficacement vu de l'espace se situent vers le niveau où la profondeur restant au-dessus est d'ordre unité.

La température de brillance à $11\ \mu\mathrm m$ est proche de celle du sol, $288\ \mathrm K$. La fenêtre est assez transparente pour que la contribution principale provienne **du sol ou de la très basse troposphère**.

> [!PIEGE]
> La température de brillance est une température déduite d'une radiance dans une bande donnée. Elle peut correspondre à deux altitudes si le profil thermique comporte une inversion. Le calcul optique indique quelles couches contribuent effectivement. Il faut aussi tenir compte des raies non résolues et du fait que le profil standard et la mesure satellitaire sont deux documents distincts.

### Q65

> [!INDICATION]
> Examinez le déplacement de la zone qui rayonne vers l'espace suivant la force de l'absorption du dioxyde de carbone.

> [!INDICATION]
> La variation de température à l'altitude d'émission donne le sens de la variation du flux.

#### Solution

- **Fenêtre peu absorbante pour le dioxyde de carbone.** La contribution du dioxyde de carbone à $\tau_\lambda$ est faible. Son doublement laisse le flux sortant proche de celui de la surface dans une fenêtre transparente. L'effet est également faible si l'eau rend déjà opaque l'intervalle spectral où le dioxyde de carbone est peu absorbant.
- **Ailes de la bande du dioxyde de carbone.** L'augmentation de l'opacité relève le niveau d'émission dans la troposphère, où la température décroît. Le flux sortant diminue à profil fixé. **C'est le mécanisme de Q62**, qui impose un réchauffement de la surface pour rétablir le bilan global.
- **Cœur de la bande.** Le flux vient déjà de couches élevées. Un déplacement dans une région quasi isotherme modifie peu le flux. Si la température augmente avec l'altitude, le déplacement peut même accroître le flux à ces longueurs d'onde.

Le chauffage de surface résulte surtout de la diminution du rayonnement sortant dans les ailes de bande, à teneur en eau fixée.

**5.5 — Modèle numérique**

Les équations du premier ordre donnent chaque flux en additionnant les contributions atténuées des couches sources. On intègre ensuite sur le spectre et on construit une évolution temporelle par chauffage radiatif puis ajustement convectif.

### Q66

> [!INDICATION]
> Appliquez un facteur intégrant à chacune des équations de transfert et utilisez une condition au bord différente pour chacune.

> [!INDICATION]
> Vérifiez les signes des dérivées des transmittances avant de conclure sous la forme de l'énoncé.

#### Solution

L'équation descendante se multiplie par $e^\tau$.

$$\frac{d}{d\tau}\big[e^\tau D_\lambda(\tau)\big]=e^\tau B_\lambda(\tau).$$

On intègre de $0$ à $\tau$, avec $D_\lambda(0)=0$. Le noyau obtenu est $e^{-(\tau-\tau')}$, qui vaut $\partial_{\tau'}\mathcal T_\lambda(\tau-\tau')$ pour $\mathcal T_\lambda(x)=e^{-x}$.

$$\boxed{D_\lambda(\tau)=\int_0^\tau B_\lambda(\tau')\,\frac{d}{d\tau'}\mathcal T_\lambda(\tau-\tau')\,d\tau'.}$$

Pour le flux montant, le facteur intégrant est $e^{-\tau}$.

$$\frac{d}{d\tau}\big[e^{-\tau}U_\lambda(\tau)\big]=-e^{-\tau}B_\lambda(\tau).$$

On intègre de $\tau$ à $\tau_0$ avec la condition de surface noire $U_\lambda(\tau_0)=B_\lambda(\tau_0)$. La transmittance $\mathcal T_\lambda(\tau'-\tau)$ a une dérivée négative par rapport à $\tau'$. L'émission de l'air contribue donc positivement avec le signe moins de (30).

$$\boxed{U_\lambda(\tau)=B_\lambda(\tau_0)\mathcal T_\lambda(\tau_0-\tau)-\int_\tau^{\tau_0} B_\lambda(\tau')\,\frac{d}{d\tau'}\mathcal T_\lambda(\tau'-\tau)\,d\tau'.}$$

> [!METHODE]
> À source atmosphérique nulle, la solution descendante avec flux incident nul s'annule et le flux montant se réduit à l'émission de surface atténuée par la transmittance. Dans le cas général, chaque couche donne une contribution positive quand on écrit l'intégrale avec les bornes dans le sens du trajet.

### Q67

> [!INDICATION]
> Changez de coordonnée en gardant à l'esprit que $u$ croît avec $z$. Pour chaque flux, repérez les couches sources, la distance de traversée et le sens d'intégration.

#### Solution

Pour la vapeur seule, $du=\rho_v\,dz$, donc $\tau_\lambda(z)=k_\lambda(u_t-u(z))$ en absorbant le facteur hémisphérique dans $k_\lambda$ s'il est utilisé. On note maintenant $\mathcal T_\lambda(x)=e^{-k_\lambda x}$ la transmittance d'un chemin d'eau $x$.

Pour le flux descendant, les couches sources sont au-dessus de $u$. Le changement de variable inverse les bornes et le noyau est la dérivée négative de $\mathcal T_\lambda(u'-u)$, ce qui redonne (32).

$$\boxed{D_L(u)=\int_{\lambda^*}^{\infty}\int_{u_t}^{u} B_\lambda(T(u'))\,\frac{d}{du'}\mathcal T_\lambda(u'-u)\,du'\,d\lambda.}$$

Le flux montant vient du sol et des couches en dessous du niveau considéré. En notant $T_s$ la température du sol,

$$\boxed{U_L(u)=\int_{\lambda^*}^{\infty}\left[B_\lambda(T_s)\mathcal T_\lambda(u)+\int_{0}^{u} B_\lambda(T(u'))\,\frac{d}{du'}\mathcal T_\lambda(u-u')\,du'\right]d\lambda.}$$

La dérivée de chacun des termes sources montants est positive, puisque le trajet $u-u'$ diminue quand $u'$ augmente.

> [!PIEGE]
> La coordonnée optique $\tau$ est une masse au-dessus du niveau multipliée par un coefficient. La coordonnée $u$ compte une masse depuis le sol. Le changement de sens explique de manière équivalente les bornes décroissantes de (32) et la dérivée de transmittance négative.

### Q68

> [!INDICATION]
> Différenciez l'émissivité à température d'émission fixée.

> [!INDICATION]
> Traitez à part le terme de bord associé au sol dans le flux montant.

#### Solution

Dans (33), on dérive par rapport au chemin $x$ en gardant fixée la température d'émission.

$$\sigma T^4\partial_x\varepsilon(x,T)=\int_{\lambda^*}^{\infty} B_\lambda(T)k_\lambda e^{-k_\lambda x}\,d\lambda.$$

Notons $B_L(T)$ le flux de corps noir intégré pour $\lambda\geq\lambda^*$. La contribution directe de la surface est $B_L(T_s)-\sigma T_s^4\varepsilon(u,T_s)$ d'après (33). En inversant les intégrations d'émission de Q67, on obtient

$$\boxed{D_L(u)=\int_u^{u_t}\sigma T(u')^4\,\partial_x\varepsilon\big(u'-u,T(u')\big)\,du'.}$$

$$\boxed{U_L(u)=B_L(T_s)-\sigma T_s^4\varepsilon(u,T_s)+\int_0^u\sigma T(u')^4\,\partial_x\varepsilon\big(u-u',T(u')\big)\,du'.}$$

Dans l'approximation infrarouge de Q43, $B_L(T_s)\simeq\sigma T_s^4$. **La coordonnée $u$ ramène l'atténuation à la masse d'absorbant traversée.** On peut tabuler $\varepsilon$ en fonction du chemin et de la température puis calculer les flux avec une seule intégrale verticale.

> [!METHODE]
> La dérivée par rapport au chemin sépare la géométrie du trajet de la température de la source. On dérive donc $\varepsilon(x,T)$ à température fixée avant d'y remplacer $T$ par celle du niveau émetteur. Le flux de corps noir dans la bande $L$ est inférieur ou égal au flux total de Stefan, qui sert de normalisation à (33).

### Q69

> [!INDICATION]
> Examinez dans (33) la contribution d'une longueur d'onde lorsque le chemin d'eau augmente. Comparez la masse d'absorbant nécessaire pour une raie forte et pour une raie faible.

#### Solution

Sur l'abscisse logarithmique de la figure 12 du PDF, les courbes à $-40$ et $20\,{}^\circ\mathrm C$ sont presque confondues : l'émissivité dépend très peu de la température.

Elles donnent environ $15\,\%$ à $10^{-3}\ \mathrm{g\,cm^{-2}}$, de l'ordre de $60\,\%$ à $1\ \mathrm{g\,cm^{-2}}$ et près de $90\,\%$ à $10\ \mathrm{g\,cm^{-2}}$. L'influence du chemin d'eau est dominante sur cet intervalle.

D'après (33), l'émissivité part de zéro et augmente à mesure que les termes $1-e^{-k_\lambda u}$ croissent. **Les raies les plus absorbantes saturent d'abord.** Avec une abscisse linéaire, la pente décroît, et les gains d'émissivité à grand chemin proviennent des longueurs d'onde les moins absorbées.

### Q70

> [!INDICATION]
> Appliquez la règle de la chaîne à $T(t,z(t))$.

> [!INDICATION]
> Suivez le refroidissement adiabatique saturé d'une parcelle soulevée et ajoutez le chauffage associé à la divergence du flux net.

#### Solution

La température d'une parcelle dépend du temps et de son altitude $z(t)$.

$$\boxed{\frac{dT}{dt}=\frac{\partial T}{\partial t}+w\frac{\partial T}{\partial z}.}$$

Pour le déplacement d'une parcelle saturée adiabatique, Q22 et Q23 donnent un refroidissement $dT/dt=-w\Gamma_s$. Par ailleurs, la puissance radiative reçue par unité de volume est $\partial_z(D_L-U_L)$. Dans le modèle de (34), on applique cet apport radiatif à l'enthalpie sensible $\rho c_p T$ et on prend l'effet latent en compte dans le gradient de déplacement $\Gamma_s$.

$$\rho c_p\frac{dT}{dt}=-\rho c_pw\Gamma_s+\frac{\partial(D_L-U_L)}{\partial z}.$$

Avec la convention $\Gamma=-\partial T/\partial z$ employée dans le reste du sujet,

$$\boxed{\rho c_p\frac{\partial T}{\partial t}=\rho c_pw(\Gamma-\Gamma_s)+\frac{\partial(D_L-U_L)}{\partial z}.}$$

Le signe moins dans la définition de $\Gamma$ est nécessaire pour retrouver (34). Un ajustement de la teneur saturante pendant le chauffage radiatif modifierait aussi la capacité thermique apparente.

> [!METHODE]
> Pour une saturation instantanée jusque dans le sous-pas radiatif, le terme latent réagirait aussi au chauffage. À pression fixée pour ce sous-pas, la capacité thermique effective serait $c_p+L(\partial q_s/\partial T)_p$. Près de la surface à $288\ \mathrm K$, le second terme est du même ordre que $c_p$. L'équation (34) applique au contraire l'apport radiatif à l'enthalpie sensible, avec un ajustement convectif distinct.

### Q71

> [!INDICATION]
> Cherchez d'abord ce qui subsiste quand la vitesse d'ascendance s'annule.

> [!INDICATION]
> Pour le bilan convectif, entourez le sol et l'air de la zone convective d'une même frontière et comptez les flux qui la traversent.

#### Solution

En l'absence de convection, $w=0$ et l'évolution locale est radiative.

$$\boxed{\frac{\partial T}{\partial t}=\frac{1}{\rho c_p}\frac{\partial(D_L-U_L)}{\partial z}.}$$

Soit $z_c$ le sommet de la zone convective et $F_{\mathrm{abs}}=(1-\alpha)F/4$ le flux solaire absorbé. Pour un système comprenant la zone convective et la surface, l'énergie stockée par unité d'aire $E$ varie sous l'effet des flux qui traversent la frontière supérieure. Le solaire traverse l'air dans le modèle et les échanges entre l'air et le sol sont internes au système.

$$\boxed{\frac{dE}{dt}=F_{\mathrm{abs}}+D_L(z_c)-U_L(z_c).}$$

Pour l'ajustement convectif seul, on redistribue l'énergie de la colonne et de la surface en imposant $\Gamma=\Gamma_s$. Dans la discrétisation à composition et masses surfaciques fixes, la conservation lors de cette opération s'écrit

$$\boxed{\sum_{n\ \mathrm{conv.}}m_n c_p(T_n^{\mathrm{aj}}-T_n^{\mathrm{rad}})+C_s(T_s^{\mathrm{aj}}-T_s^{\mathrm{rad}})=0.}$$

Ici $m_n$ désigne la masse d'air par unité d'aire dans la couche $n$, $C_s$ la capacité thermique surfacique du sol si elle est modélisée, « rad » l'état après l'étape radiative et « aj » l'état ajusté. Si l'eau se redistribue, il faut ajouter la variation du stockage latent au bilan.

> [!METHODE]
> Un ajustement convectif redistribue l'énergie entre l'air et la surface sans modifier l'énergie totale du domaine ajusté. Les flux radiatifs modifient ce total au cours de l'étape de chauffage. Écrire les frontières du système rend visibles les flux internes qui disparaissent du bilan de l'ensemble.

### Q72

> [!INDICATION]
> Calculez les flux aux interfaces à partir du profil au début du pas.

> [!INDICATION]
> Après le pas radiatif, testez la stabilité et utilisez la conservation de l'énergie pour fixer le niveau de température du profil ajusté.

#### Solution

1. Initialiser tous les $T_i^n$ au même $T_{\mathrm{init}}$ pour $i=0$. Fixer les masses surfaciques des 18 couches, les profils des absorbants et le flux solaire absorbé.
2. À partir du profil courant, calculer les flux aux interfaces par Q66–Q68, avec flux infrarouge descendant nul au sommet et émission noire au sol. Noter $F_{L,i}=U_{L,i}-D_{L,i}$ le flux net ascendant. Faire un pas radiatif $\Delta t$ à partir de la différence entre les flux aux interfaces inférieure et supérieure de chaque couche.

   $$T_{\mathrm{rad}}^n=T_i^n+\frac{\Delta t}{m_n c_p}\left(F_{L,i}^{n-1/2}-F_{L,i}^{n+1/2}\right).$$

   Si l'on donne une inertie au sol, son bilan radiatif provisoire fait intervenir $F_{\mathrm{abs}}+D_L(0)-U_L(0)$.
3. Calculer les gradients du profil provisoire. Dans la zone convective reliée au sol, ajuster les températures à la pente saturée prescrite. Fixer la constante du profil ajusté en conservant l'énergie de cette zone et de la surface d'après Q71. Vérifier la stabilité au raccord et étendre la zone si ce raccord reste instable.
4. Prendre le profil ajusté comme $T_{i+1}^n$ et recommencer avec un pas assez petit pour résoudre l'évolution radiative. **À convergence, le profil ne dérive plus, il est stable ou neutre pour la convection, et le flux net au sommet équilibre le solaire absorbé.** Le bilan au sommet sert de test d'équilibre.

> [!METHODE]
> Pour un gradient saturé prescrit, le profil ajusté se déduit d'une température de référence et d'écarts imposés entre les niveaux. Le bilan d'énergie fixe la température de référence par une moyenne pondérée par les capacités thermiques des couches. Un résidu radiatif faible au sommet complète le test de convergence en température.

### Q73

> [!INDICATION]
> Distinguez la forme spatiale d'un profil de la façon dont on le fait évoluer entre deux climats.

> [!INDICATION]
> Reliez la teneur en vapeur, la pression totale et l'humidité relative au moyen de la pression saturante.

#### Solution

Sur la figure 5 du PDF, près de l'équateur et du sol, l'humidité relative est voisine de $80\,\%$ en été comme en hiver. Vers $35^\circ$ de latitude et $5\ \mathrm{km}$, elle se situe autour de $40\,\%$ selon la saison. Le champ dépend de la latitude et de l'altitude, mais les deux cartes donnent des ordres de grandeur similaires.

Or la température d'une même latitude moyenne varie de plusieurs kelvins d'une saison à l'autre, et la pression saturante de $6\,\%$ environ par kelvin d'après (8), soit d'un facteur voisin de $2$ pour $10\ \mathrm K$. La teneur en vapeur change donc beaucoup d'une carte à l'autre, alors que l'humidité relative reste comprise entre $35$ et $80\,\%$ : c'est la grandeur qui varie peu quand la température change.

Prescrire l'humidité relative consiste ici à garder un **profil de référence** lorsque la température change.

Si $r$ est l'humidité relative, la vapeur est reliée à la saturation par

$$q_v\simeq\frac{R_d}{R_v}\frac{r e_s(T)}{p}.$$

Dans l'atmosphère standard, entre le sol et $5\ \mathrm{km}$, la figure 4a donne environ $288$ et $255\ \mathrm K$, tandis que la figure 4b indique une pression divisée à peu près par deux. D'après (8), la pression saturante est, elle, divisée par environ dix. Une teneur uniforme en altitude exigerait donc une humidité relative multipliée par environ cinq, alors que les cartes montrent généralement une diminution. Cela illustre la sensibilité de la teneur en vapeur au profil thermique, via la condensation et les précipitations. Quand le climat change, prescrire un profil d'humidité relative permet cet ajustement à la température, contrairement à un profil de teneur massique figé dans le temps.

### Q74

> [!INDICATION]
> Appliquez la définition de l'humidité relative après une hausse de température. Examinez ensuite l'effet de la vapeur supplémentaire sur le flux infrarouge sortant.

#### Solution

À humidité relative fixée, la pression partielle de vapeur augmente avec $e_s(T)$ quand l'air se réchauffe. Près de $288\ \mathrm K$, Q5 donne la variation relative de la pression saturante par kelvin.

$$\frac{d\ln e_s}{dT}\simeq\frac{L}{R_v T^2}.$$

$$\frac{d\ln e_s}{dT}\simeq6\times10^{-2}\ \mathrm{K^{-1}}.$$

L'augmentation de teneur en vapeur renforce l'absorption infrarouge et réduit le flux sortant à température donnée. Pour retrouver l'équilibre radiatif, la surface se réchauffe davantage. **Cette rétroaction positive explique les $2{,}36\ \mathrm K$ du modèle, contre $1{,}33\ \mathrm K$ lorsque la teneur en vapeur est imposée.**

> [!METHODE]
> Le doublement du dioxyde de carbone fournit le forçage initial. La vapeur supplémentaire due à l'augmentation de température fournit une rétroaction. Figer la teneur en vapeur maintient la contribution radiative initiale de l'eau dans le modèle et supprime la réponse de cette contribution au réchauffement.

## Bilan

- **Saturation et hydrostatique.** L'égalité des enthalpies libres massiques le long de la coexistence conduit à la relation de Clapeyron. La pression d'un gaz isotherme varie exponentiellement avec l'altitude. Dans l'air réel, le brassage limite la séparation des constituants.
- **Stabilité.** On compare, à pression commune, la température d'une parcelle déplacée à celle de son environnement. Le gradient adiabatique sec vaut environ $10\ \mathrm{K\,km^{-1}}$. La chaleur libérée par condensation réduit le gradient de la parcelle saturée.
- **Équilibre radiatif.** Le flux net montant est uniforme dans le modèle gris à l'équilibre local. Le bilan solaire fixe le flux sortant à environ $240\ \mathrm{W\,m^{-2}}$. Le profil radiatif seul est instable près du sol.
- **Couplage.** La convection rééquilibre la colonne sur un temps beaucoup plus court que le temps radiatif. Le modèle radiatif-convectif donne une tropopause vers $10\ \mathrm{km}$ et un réchauffement de surface si le niveau d'émission s'élève.
- **Spectre et rétroaction.** L'opacité varie fortement avec la longueur d'onde. Les ailes de la bande du dioxyde de carbone expliquent une grande partie du réchauffement. À humidité relative prescrite, la hausse de la teneur en vapeur l'amplifie.

Pour refaire les calculs sans l'énoncé, reprenez la dérivation de Clapeyron, le test de la parcelle à pression commune et le facteur $1/4$ du bilan solaire. Vérifiez ensuite trois signes dans les équations de transfert. La profondeur optique augmente vers le bas, le flux net montant est la différence $U_L-D_L$, et son opposé en divergence donne le chauffage de l'air. Dans un calcul discret, contrôlez la conservation de l'énergie pendant l'ajustement séparément du bilan au sommet à l'équilibre.
