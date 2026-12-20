# ENS PC — Physique C 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/144b0b4ae3d6426eb6cd1f366022e8457a187426#diff-2761f9c85f5669d1ea9313c9293612e17aff9d807e81330efaeeb0f85c7228d5) |

## Présentation du sujet

L'épreuve « L'eau dans l'atmosphère » dure six heures, sans calculatrice, et comporte 74 questions. On établit la courbe de saturation de l'eau (partie 2), puis on étudie les profils verticaux et la stabilité de l'air sec ou saturé (partie 4). La partie 5 relie transferts radiatifs, convection et concentration en dioxyde de carbone, jusqu'à la description d'un modèle numérique en dimension un. Les parties 1 et 3 rassemblent respectivement les données et les documents. Les applications numériques sont données à un chiffre significatif, sauf demande explicite ou chiffres intermédiaires nécessaires à une comparaison.

## Partie 1 — Données

Les capacités thermiques et les constantes de la partie 1.2, l'identité thermodynamique (1) et les lois de rayonnement (2) à (5) sont utilisées dans les parties qui suivent.

## Partie 2 — Courbe de saturation de l'eau

### Q1

#### Solution

À l'équilibre, la transition liquide-vapeur est réversible, isotherme et isobare. La chaleur reçue à pression constante est la variation d'enthalpie, d'où

$$\Delta H=T\,\Delta S.$$

Par unité de masse vaporisée, on a donc

$$\boxed{L=T(s_v-s_l).}$$

La différence $\zeta_v-\zeta_l$ vaut $L-T(s_v-s_l)$. Elle s'annule à l'équilibre.

$$\boxed{\zeta_l=\zeta_v.}$$

### Q2

#### Solution

En divisant l'identité (1) par la masse et en différentiant $h=u+Pv$, on obtient

$$dh=T\,ds+v\,dP.$$

La différentielle de $h-Ts$ s'en déduit.

$$\boxed{d\zeta=-s\,dT+v\,dP.}$$

### Q3

#### Solution

Les deux enthalpies libres massiques restent égales lorsqu'on se déplace le long de la courbe de coexistence, où $P=e_s(T)$. En égalant leurs différentielles, il vient

$$(v_v-v_l)\,de_s=(s_v-s_l)\,dT.$$

La relation de Clapeyron s'obtient en substituant l'expression de $s_v-s_l$ issue de Q1.

$$\boxed{\frac{de_s}{dT}=\frac{L}{T(v_v-v_l)}.}$$

### Q4

#### Solution

Avec la dépendance en $T$ seule retenue en (6) et les capacités thermiques supposées constantes sur l'intervalle,

$$\frac{dL}{dT}\simeq c_{p,v}-c_{p,l}.$$

$$\boxed{L(T)\simeq L(T_m)+(c_{p,v}-c_{p,l})(T-T_m).}$$

Pour un écart de température de $80\ \mathrm K$,

$$\boxed{\Delta L\simeq -2\times10^5\ \mathrm{J\,kg^{-1}}.}$$

Cette diminution représente environ $8\,\%$ de $L(T_m)$, ce qui permet de traiter $L$ comme constante en première approximation.

### Q5

#### Solution

On néglige $v_l$ devant $v_v$ et on assimile la vapeur à un gaz parfait. En posant $R_v=R/M_e$, son volume massique est $v_v=R_vT/e_s$. La relation de Clapeyron devient

$$\frac{d\ln e_s}{dT}\simeq\frac{L}{R_v T^2}.$$

En traitant $L$ comme constante (Q4), on intègre de $T_m$ à $T$. La constante d'intégration $e_m$ est la pression saturante $e_s(T_m)$.

Vers $T_m$, la figure 3 donne $e_s\simeq6\ \mathrm{hPa}$, d'où $v_v\sim2\times10^2\ \mathrm{m^3\,kg^{-1}}$, très supérieur à $v_l\sim10^{-3}\ \mathrm{m^3\,kg^{-1}}$.

$$\boxed{e_s(T)=e_m\exp\!\left[\frac{M_e L}{R}\left(\frac1{T_m}-\frac1T\right)\right].}$$

### Q6

#### Solution

Sur la figure 3 du PDF, l'ordonnée logarithmique donne environ $0{,}2\ \mathrm{hPa}$ à $-40\,{}^\circ\mathrm C$, $6\ \mathrm{hPa}$ à $0\,{}^\circ\mathrm C$ et $70\ \mathrm{hPa}$ à $40\,{}^\circ\mathrm C$. **La pression saturante croît fortement avec la température et sa courbe est convexe en axes linéaires**, comme on le déduit de (8) en dérivant deux fois.

## Partie 3 — Documents

Le profil de l'atmosphère standard (figure 4), les observations de l'humidité relative (figure 5) et les tableaux de composition et de temps d'ajustement servent de référence pour les comparaisons suivantes.

## Partie 4 — Profils verticaux

**4.1 — Atmosphère isotherme sèche**

### Q7

#### Solution

La pesanteur est modélisée par la gravitation terrestre. Pour un rayon terrestre $R_{\mathrm T}$, on a

$$g(z)=g(0)\left(1+\frac{z}{R_{\mathrm T}}\right)^{-2}.$$

À $50\ \mathrm{km}$, l'écart relatif par rapport au sol est de l'ordre de $2z/R_{\mathrm T}$, soit environ $2\,\%$ pour $R_{\mathrm T}\simeq6{,}4\times10^3\ \mathrm{km}$. **Dans la tranche atmosphérique étudiée, on prend $g$ constant.**

### Q8

#### Solution

Le modèle suppose les espèces indépendantes. La différence de pression partielle entre les deux faces horizontales d'une tranche de diazote équilibre son poids. Si $\rho_{\mathrm{N_2}}$ est sa masse volumique partielle,

$$\boxed{\frac{dp_{\mathrm{N_2}}}{dz}=-\rho_{\mathrm{N_2}}g.}$$

### Q9

#### Solution

Pour le diazote parfait à la température uniforme $T_0$,

$$\rho_{\mathrm{N_2}}=\frac{M_{\mathrm{N_2}}p_{\mathrm{N_2}}}{RT_0}.$$

On substitue dans l'équation hydrostatique, puis on intègre depuis le sol. Pour chaque espèce $j$, on définit la hauteur caractéristique $H_j$.

$$H_j=\frac{RT_0}{M_jg}.$$

$$\boxed{p_{\mathrm{N_2}}(z)=p_{\mathrm{N_2}}(0)e^{-z/H_{\mathrm{N_2}}}.}$$

Avec $T_0=288\ \mathrm K$ et $g\simeq9{,}8\ \mathrm{m\,s^{-2}}$, on obtient

$$\boxed{H_{\mathrm{N_2}}\simeq9\ \mathrm{km}.}$$

### Q10

#### Solution

Le bilan hydrostatique et la loi des gaz parfaits appliqués au dioxyde de carbone donnent

$$\boxed{p_{\mathrm{CO_2}}(z)=p_{\mathrm{CO_2}}(0)e^{-z/H_{\mathrm{CO_2}}}.}$$

$$H_{\mathrm{CO_2}}=\frac{RT_0}{M_{\mathrm{CO_2}}g}.$$

$$\boxed{H_{\mathrm{CO_2}}\simeq6\ \mathrm{km}.}$$

**4.2 — Profils de concentration**

### Q11

#### Solution

La masse volumique totale est la somme des masses volumiques des espèces, chacune exponentielle. Les deux principales espèces, d'après le tableau 1, sont le diazote et le dioxygène. Leurs masses molaires sont voisines, donc leurs hauteurs caractéristiques sont proches. Une approximation exponentielle d'échelle $H\simeq8\ \mathrm{km}$ donne

$$\rho(z)\simeq \rho(0)e^{-z/H}.$$

Sur l'abscisse logarithmique de la figure 4c du PDF, le profil est presque rectiligne. On y lit environ $1{,}2\ \mathrm{kg\,m^{-3}}$ au sol, $0{,}4\ \mathrm{kg\,m^{-3}}$ à $10\ \mathrm{km}$ et $0{,}09\ \mathrm{kg\,m^{-3}}$ à $20\ \mathrm{km}$.

Le modèle exponentiel normalisé au sol donne environ $0{,}3\ \mathrm{kg\,m^{-3}}$ à $10\ \mathrm{km}$ et $0{,}1\ \mathrm{kg\,m^{-3}}$ à $20\ \mathrm{km}$. **Le modèle rend compte de la décroissance et de son échelle de hauteur.**

### Q12

#### Solution

Dans le modèle, le rapport des fractions molaires du dioxyde de carbone et du diazote est le rapport de leurs pressions partielles, noté $r$. Pour deux altitudes $z_1$ et $z_2$, Q9 et Q10 donnent

$$\frac{r(z_2)}{r(z_1)}=\exp\!\left[-\frac{(M_{\mathrm{CO_2}}-M_{\mathrm{N_2}})g(z_2-z_1)}{RT_0}\right].$$

Entre $15$ et $30\ \mathrm{km}$, l'exposant vaut environ $-1$, d'où un rapport d'environ $0{,}4$. Comme le diazote, déjà majoritaire au sol, a une fraction molaire peu variable sur cet intervalle dans le modèle, on attend une chute de l'ordre de $60\,\%$ de la concentration relative en dioxyde de carbone.

Sur le trait noir de la figure 6 du PDF, on lit environ $373\ \mathrm{ppm}$ à $15\ \mathrm{km}$ et $363\ \mathrm{ppm}$ à $30\ \mathrm{km}$, soit une diminution d'environ $3\,\%$.

**Le modèle d'équilibre hydrostatique séparé des espèces prédit une ségrégation beaucoup trop forte.** L'hypothèse en cause est celle d'un équilibre hydrostatique propre à chaque espèce, c'est-à-dire d'un air au repos dont les constituants n'échangent rien entre eux. Le phénomène responsable de l'écart est le brassage : les mouvements atmosphériques (convection, turbulence) transportent les espèces ensemble et tendent à homogénéiser leurs fractions molaires.

### Q13

#### Solution

Dans la troposphère, le refroidissement avec l'altitude réduit la pression de vapeur saturante. L'eau se condense et peut précipiter, ce qui retire de la vapeur à l'air ascendant. Entre le sol et $10\ \mathrm{km}$, la masse volumique de vapeur passe d'environ $7\times10^{-3}$ à $2\times10^{-5}\ \mathrm{kg\,m^{-3}}$ sur la figure 4d du PDF. La masse volumique totale varie beaucoup moins sur la figure 4c, donc la fraction massique de vapeur diminue fortement.

**L'ozone est créé et détruit par photochimie.** Les ultraviolets favorisent sa production dans la stratosphère à partir du dioxygène. La figure 4e montre un maximum de masse volumique d'ozone vers $20$ à $25\ \mathrm{km}$, en accord avec le rôle de la photochimie stratosphérique décrit dans le document 3.1, lignes 13 à 19.

### Q14

#### Solution

La grandeur $M_d$, en $\mathrm{g\,mol^{-1}}$, est la **masse molaire moyenne** de l'air sec : l'énoncé écrit « masse volumique », mais l'unité impose une masse molaire. Le brassage maintient presque constantes les fractions molaires $x_j$ des constituants secs majoritaires dans la troposphère et la stratosphère. D'après le tableau 1, les contributions majeures viennent du diazote, du dioxygène et de l'argon.

$$M_d=\sum_j x_jM_j.$$

On trouve environ $29\ \mathrm{g\,mol^{-1}}$, valeur adoptée dans la suite. La masse volumique sèche vaut $\rho_d=M_dp/(RT)$ et décroît effectivement avec l'altitude, comme le montre le profil essentiellement sec de la figure 4c.

**4.3 — Atmosphère isentropique sèche**

### Q15

#### Solution

L'identité thermodynamique donne $dh=T\,ds+dp/\rho$. L'entropie massique est uniforme, et l'équilibre hydrostatique impose $dp=-\rho g\,dz$. Il vient

$$dh=-g\,dz.$$

$$\boxed{h^*=h+gz\text{ est constante}.}$$

### Q16

#### Solution

L'enthalpie du gaz parfait vérifie $dh=c_p\,dT$. En différentiant le résultat de Q15, on obtient

$$\boxed{\Gamma_d=\frac{g}{c_p}.}$$

$$\boxed{\Gamma_d\simeq10\ \mathrm{K\,km^{-1}}.}$$

Sur la figure 4a du PDF, la température passe d'environ $288$ à $223\ \mathrm K$ entre $0$ et $10\ \mathrm{km}$. La pente moyenne dans cette partie de la troposphère standard vaut donc environ $6{,}5\ \mathrm{K\,km^{-1}}$ en valeur absolue. **Le profil sec isentropique est plus pentu.**

**4.4 — Stabilité d'une atmosphère sèche**

### Q17

#### Solution

Sur la taille $\ell=10\ \mathrm m$ de la parcelle, la pression s'ajuste par propagation acoustique et la température s'homogénéise par diffusion thermique. Les temps correspondants sont

$$\tau_p\sim\frac{\ell}{c_{\mathrm{son}}},$$

$$\boxed{\tau_p\sim3\times10^{-2}\ \mathrm s,}$$

$$\tau_{\mathrm{th}}\sim\frac{\ell^2}{\kappa},$$

$$\boxed{\tau_{\mathrm{th}}\sim5\times10^{6}\ \mathrm s.}$$

Même à la vitesse verticale élevée de $10\ \mathrm{m\,s^{-1}}$ du document 3.1, lignes 44 à 47, la traversée d'une distance $\ell$ prend de l'ordre d'une seconde. Les temps encadrent largement cette durée. **On traite la parcelle comme adiabatique et en équilibre de pression avec l'air ambiant.**

### Q18

#### Solution

La parcelle suit une transformation adiabatique quasi statique. Dans le modèle sans dissipation interne, elle est réversible, donc isentropique. La loi de Laplace, associée à l'équation d'état du gaz parfait, donne $T_p\rho_p^{1-\gamma}=\mathrm{constante}$. Il vient

$$\boxed{\rho_p(z_i+dz)=\rho_p(z_i)\left[\frac{T_p(z_i+dz)}{T_p(z_i)}\right]^{1/(\gamma-1)}.}$$

### Q19

#### Solution

Le poids et la poussée d'Archimède sont les forces retenues. En notant $V_p$ le volume de la parcelle et $\rho_{\mathrm{ext}}$ la masse volumique ambiante, la composante verticale de la résultante vaut

$$F_z=V_p g(\rho_{\mathrm{ext}}-\rho_p).$$

À pression commune, la parcelle est plus dense si elle est plus froide. Sa transformation vérifie $c_p\,dT_p=dp/\rho_p$ par isentropie. La pression ambiante vérifie $dp=-\rho_{\mathrm{ext}}g\,dz$ et les deux masses volumiques coïncident au départ. Après une montée de $dz>0$, le refroidissement de la parcelle est donc $\Gamma_d\,dz$ au premier ordre et celui de l'air ambiant est $\Gamma\,dz$, avec $\Gamma=-dT/dz$.

La force rappelle la parcelle vers sa position initiale lorsque $\Gamma_d>\Gamma$.

$$\boxed{\text{Stabilité convective sèche si }-\frac{dT}{dz}<\Gamma_d.}$$

Le cas d'égalité est neutre au premier ordre.

### Q20

#### Solution

Le gradient de la troposphère standard obtenu en Q16 est d'environ $6{,}5\ \mathrm{K\,km^{-1}}$, inférieur à $\Gamma_d\simeq10\ \mathrm{K\,km^{-1}}$. Dans la stratosphère de la figure 4a, la température est d'abord constante puis croît avec l'altitude, donc $\Gamma\leq0$. **L'atmosphère standard est stable vis-à-vis de la convection sèche.**

**4.5 — Atmosphère isentropique saturée**

### Q21

#### Solution

L'enthalpie totale est additive dans le modèle de mélange idéal et d'eau liquide séparée. En divisant par la masse totale,

$$\boxed{h=(1-q_e)h_d+q_vh_v+q_lh_l.}$$

### Q22

#### Solution

Avec $h_v=h_l+L$, l'expression de Q21 devient

$$h=h_d+Lq_v+q_e(h_l-h_d).$$

On choisit les origines d'enthalpie de façon que l'eau liquide et l'air sec aient même enthalpie massique à $T_m$, puis on prend $h_d=c_pT$. En négligeant l'effet de la pression sur l'enthalpie du liquide,

$$h_l-h_d\simeq(c_{p,l}-c_p)(T-T_m).$$

Le document 3.4 situe la fraction volumique de vapeur typique entre $0{,}5\,\%$ et $5\,\%$. La fraction massique de vapeur est donc de quelques pour cent au plus dans ces conditions. À titre de borne d'ordre de grandeur pour une parcelle initialement sans liquide près du sol, la figure 3 donne $e_s(313\ \mathrm K)\simeq70\ \mathrm{hPa}$.

Sous $10^3\ \mathrm{hPa}$, la loi des gaz parfaits donne alors $q_e\simeq(M_e/M_d)e_s/p\simeq4\times10^{-2}$. Cette teneur totale se conserve lors d'une condensation en parcelle fermée, tant que le condensat y reste.

Pour $40\ \mathrm K$ d'écart à $T_m$, la correction sensible $q_e(h_l-h_d)$ est de l'ordre de $5\times10^3\ \mathrm{J\,kg^{-1}}$, contre $4\times10^4\ \mathrm{J\,kg^{-1}}$ pour la variation sensible de l'air sec. La formule s'applique dans le régime d'eau totale diluée, avec une faible charge en condensat.

$$\boxed{h^{*,m}\simeq c_pT+Lq_v+gz.}$$

### Q23

#### Solution

À composition totale fixée, les échanges de masse entre les deux phases de l'eau s'effectuent à l'équilibre. On peut donc reprendre le bilan de Q15 avec $ds=0$ et $dp=-\rho g\,dz$. L'enthalpie généralisée humide reste constante. Dans l'approximation de $L$ constant établie en Q4, cela donne

$$c_p\frac{dT}{dz}+L\frac{dq_v}{dz}+g\simeq0.$$

$$\boxed{-\frac{dT}{dz}\simeq\frac{g+L\,dq_v/dz}{c_p}.}$$

### Q24

#### Solution

Si une parcelle initialement saturée montait sans condenser, sa pression partielle de vapeur $e$ décroîtrait proportionnellement à $p$. Avec le gradient sec et l'équilibre hydrostatique de l'air dilué, Q5 et Q16 donnent

$$\frac{d}{dz}\ln\!\left(\frac{e}{e_s}\right)\simeq g\left(\frac{L}{c_pR_vT^2}-\frac{1}{R_dT}\right).$$

Cette dérivée est positive aux températures considérées, puisque $R_vc_pT/(R_dL)$ reste voisin de $0{,}2$ même à $313\ \mathrm K$. L'excès de vapeur se condense lors de l'ascension et l'enthalpie libérée compense une partie du refroidissement dû à la détente. Comme $dq_v/dz<0$, Q23 donne

$$\boxed{\Gamma_s<\Gamma_d.}$$

### Q25

#### Solution

À saturation et dans l'approximation diluée, la masse volumique de vapeur vaut $e_s(T)/(R_vT)$, tandis que la masse volumique totale vaut environ $p/(R_dT)$, avec $R_d=R/M_d$. Leur rapport donne

$$q_s\simeq\frac{R_d}{R_v}\frac{e_s(T)}p.$$

La dérivation le long du profil donne

$$\boxed{\frac{dq_s}{dz}=\left(\frac{\partial q_s}{\partial T}\right)_p\frac{dT}{dz}+\left(\frac{\partial q_s}{\partial p}\right)_T\frac{dp}{dz}.}$$

La première dérivée partielle maintient la pression totale fixée. La seconde maintient la température fixée.

### Q26

#### Solution

En dérivant l'expression de $q_s$ et en utilisant la relation de saturation de Q5,

$$\left(\frac{\partial q_s}{\partial T}\right)_p\simeq\frac{Lq_s}{R_vT^2}.$$

$$\left(\frac{\partial q_s}{\partial p}\right)_T\simeq-\frac{q_s}p.$$

L'hydrostatique et l'approximation diluée donnent

$$\frac{dp}{dz}\simeq-\frac{pg}{R_dT}.$$

On substitue dans Q25 pour obtenir, à cet ordre,

$$\boxed{\frac{dq_s}{dz}\simeq\frac{Lq_s}{R_vT^2}\frac{dT}{dz}+\frac{gq_s}{R_dT}.}$$

### Q27

#### Solution

On pose $q_v=q_s$ dans le bilan de Q23 et on utilise Q26. En regroupant les termes,

$$\left(c_p+\frac{L^2q_s}{R_vT^2}\right)\frac{dT}{dz}\simeq-g\left(1+\frac{Lq_s}{R_dT}\right).$$

Ainsi, au niveau d'approximation du modèle,

$$\boxed{\Gamma_s\simeq\frac{g}{c_p}\frac{1+Lq_s/(R_dT)}{1+L^2q_s/(c_pR_vT^2)}.}$$

### Q28

#### Solution

Le rapport du terme correctif du numérateur au terme correctif du dénominateur dans (14) vaut

$$\frac{Lq_s/(R_dT)}{L^2q_s/(c_pR_vT^2)}=\frac{R_vc_pT}{R_dL}.$$

À $288\ \mathrm K$, ce rapport est d'environ $0{,}2$. **Le terme en $L^2q_s/(c_pR_vT^2)$ gouverne principalement la variation de $\Gamma_s$ avec la température.**

### Q29

#### Solution

À pression fixée, $q_s$ croît fortement avec la température. D'après Q5, la dérivée logarithmique du terme dominant vaut

$$\frac{d}{dT}\ln\!\left(\frac{q_s}{T^2}\right)\simeq\frac1T\left(\frac{L}{R_vT}-2\right).$$

Elle est positive dans le domaine étudié. La hausse du terme correctif du dénominateur l'emporte sur celle du numérateur dans le régime dilué. Sur la figure 7 du PDF, à $800\ \mathrm{hPa}$, passer de l'isovaleur $8$ à l'isovaleur $5\ \mathrm{K\,km^{-1}}$ correspond par exemple à une hausse de la température d'environ $255$ à $285\ \mathrm K$.

**$\Gamma_s$ diminue donc quand $T$ augmente**, jusqu'à environ $3\ \mathrm{K\,km^{-1}}$ vers $315\ \mathrm K$ à $10^3\ \mathrm{hPa}$ sur la figure 7. Du côté froid, la forte baisse de la pression saturante rend $q_s/T^2$ très faible.

$$\boxed{\Gamma_s\simeq\Gamma_d.}$$

On retrouve ainsi environ $10\ \mathrm{K\,km^{-1}}$.

### Q30

#### Solution

Dans l'approximation diluée, on compare les masses volumiques à la même pression à partir des températures, comme en Q19. La parcelle saturée montante se refroidit selon $\Gamma_s$. Elle subit une force de rappel si elle se refroidit plus vite que le profil ambiant.

$$\boxed{\text{Stabilité convective en air saturé si }-\frac{dT}{dz}<\Gamma_s.}$$

### Q31

#### Solution

Sur la figure 7 du PDF, vers $288\ \mathrm K$ et $10^3\ \mathrm{hPa}$, on lit $\Gamma_s\simeq5\ \mathrm{K\,km^{-1}}$. On retrouve cet ordre de grandeur par (14), avec $e_m\simeq6\ \mathrm{hPa}$ (figure 3) et $q_s\simeq10^{-2}$ déduit de (8) à cette température.

Le gradient de la figure 4a est d'environ $6{,}5\ \mathrm{K\,km^{-1}}$ dans la troposphère standard. **En basse troposphère, ce gradient est stable pour une parcelle sèche et instable pour une parcelle saturée.** C'est une instabilité conditionnelle. Plus haut, vers $220\ \mathrm K$ et quelques centaines d'hectopascals, la limite froide de Q29 donne un gradient saturé proche du gradient sec. Le même gradient ambiant est alors compatible avec la stabilité à la convection saturée.

## Partie 5 — Radiation

**5.1 — Spectres**

### Q32

#### Solution

La loi de déplacement de Wien, appliquée à la surface à $T_0=288\ \mathrm K$, donne

$$\lambda_m=\frac{2{,}898\times10^{-3}\ \mathrm{K\,m}}{T_0}.$$

$$\boxed{\lambda_m\simeq10\ \mu\mathrm m.}$$

D'après la partie 1.4, $98\,\%$ du flux est émis entre $0{,}5\lambda_m$ et $8\lambda_m$. **L'essentiel de l'énergie se trouve entre $5$ et $80\ \mu\mathrm m$, dans l'infrarouge.**

### Q33

#### Solution

Sur la figure 8 du PDF, le pic solaire se situe vers $500\ \mathrm{nm}$, soit $0{,}5\ \mu\mathrm m$, dans le visible, pour une irradiance d'environ $2\ \mathrm{W\,m^{-2}\,nm^{-1}}$. À l'extrémité tracée, vers $2500\ \mathrm{nm}$, elle est tombée sous $0{,}1\ \mathrm{W\,m^{-2}\,nm^{-1}}$. Le maximum terrestre se situe à une longueur d'onde environ vingt fois supérieure. **Les bandes qui transportent l'essentiel de l'énergie sont suffisamment éloignées pour traiter séparément le solaire et l'infrarouge terrestre.**

**5.2 — Équilibre radiatif**

### Q34

#### Solution

On retrouve la **loi de Beer-Lambert**, employée par exemple en spectrophotométrie. Le flux perdu dans une tranche est proportionnel au flux incident, à la concentration de l'absorbant et à l'épaisseur traversée.

### Q35

#### Solution

En montant, le flux gagne l'émission $A_\lambda k_\lambda\rho\,dz$ de la tranche et perd $I_\lambda k_\lambda\rho\,dz$ par absorption.

$$dI_\lambda=(A_\lambda-I_\lambda)k_\lambda\rho\,dz.$$

Comme $d\tau_\lambda=-k_\lambda\rho\,dz$ et $A_\lambda=B_\lambda/\pi$,

$$\boxed{\frac{dI_\lambda}{d\tau_\lambda}=I_\lambda-\frac{B_\lambda}{\pi}.}$$

### Q36

#### Solution

Un rayon oblique d'angle $\theta$ avec la verticale traverse une longueur $dz/\cos\theta$, supérieure à l'épaisseur verticale $dz$. **L'intégration hémisphérique accroît donc l'épaisseur optique effective**, ce qui explique $\zeta>1$.

### Q37

#### Solution

Le flux descendant $D_\lambda$ est positif dans son sens de propagation, où $\tau_\lambda$ augmente. Son gain par émission est $B_\lambda\,d\tau_\lambda$ et sa perte par absorption est $D_\lambda\,d\tau_\lambda$.

$$\boxed{\frac{dD_\lambda}{d\tau_\lambda}=B_\lambda-D_\lambda.}$$

### Q38

#### Solution

Dans l'approximation grise, la dérivée par rapport à $\tau$ commute avec l'intégration sur $\lambda\geq5\ \mu\mathrm m$. On note ici $B$ l'intégrale de $B_\lambda$ sur cette bande. En soustrayant et en additionnant les deux équations de transfert, on obtient

$$\boxed{\frac{d(U_L-D_L)}{d\tau}=U_L+D_L-2B.}$$

$$\boxed{\frac{d(U_L+D_L)}{d\tau}=U_L-D_L.}$$

### Q39

#### Solution

Le flux net ascendant est $U_L-D_L$. Dans la tranche, la puissance radiative reçue par unité de volume est l'opposé de la divergence verticale de ce flux. L'équilibre radiatif local impose une puissance nette nulle.

$$\boxed{\frac{d(U_L-D_L)}{dz}=0.}$$

### Q40

#### Solution

Le rayonnement entrant au sommet est essentiellement solaire. La figure 8 montre une irradiance solaire déjà quasi nulle à $2{,}5\ \mu\mathrm m$ et décroissante (Q33) : on néglige sa contribution au-delà de $5\ \mu\mathrm m$. On applique donc la condition au bord

$$\boxed{D_L(0)=0.}$$

### Q41

#### Solution

Le flux net est constant par Q39. Au sommet, Q40 donne sa valeur $U_{Lt}$.

$$U_L-D_L=U_{Lt}.$$

Dans l'air où $d\tau/dz\ne0$, la constance se traduit aussi par une dérivée nulle par rapport à $\tau$. D'après (18),

$$\boxed{\frac{d^2(U_L+D_L)}{d\tau^2}=0.}$$

La somme a donc pour pente $U_{Lt}$ et pour valeur initiale $U_{Lt}$. L'équation (17) donne en outre $2B=U_L+D_L$. On en déduit

$$\boxed{U_L(\tau)=U_{Lt}\left(1+\frac{\tau}{2}\right).}$$

$$\boxed{D_L(\tau)=U_{Lt}\frac{\tau}{2}.}$$

$$\boxed{B(\tau)=\frac{U_{Lt}}{2}(1+\tau).}$$

### Q42

#### Solution

La profondeur optique mesure la colonne absorbante au-dessus de $z$. Si la masse volumique de l'absorbant décroît exponentiellement et si son coefficient d'absorption est constant, son intégrale de $z$ au sommet décroît avec la même hauteur d'échelle.

L'eau est le principal contributeur au tableau 2. Sur la figure 4d du PDF, sa masse volumique au sol vaut environ $7\times10^{-3}\ \mathrm{kg\,m^{-3}}$. La légende de la figure 4 donne sa masse par unité de surface $m_v^{\mathrm{col}}=14{,}4\ \mathrm{kg\,m^{-2}}$. La hauteur d'échelle d'un profil exponentiel équivalent serait

$$H_v=\frac{m_v^{\mathrm{col}}}{\rho_v(0)}.$$

$$\boxed{H_v\simeq2\ \mathrm{km}.}$$

La décroissance rapide de la vapeur explique que la hauteur d'échelle effective $H_a$ soit plus petite que celle de la masse d'air.

### Q43

#### Solution

L'intégrale du terme source de Planck dans l'infrarouge est assimilée à son intégrale totale, $\sigma T^4$, puisque cette bande contient l'essentiel de l'émission (Q32). En substituant (21) dans le résultat de Q41,

$$\boxed{\sigma T(z)^4=\frac{U_{Lt}}2\left(1+\tau_0e^{-z/H_a}\right).}$$

### Q44

#### Solution

La Terre intercepte le rayonnement solaire sur le disque d'aire $\pi R_{\mathrm T}^2$. Le flux moyen sortant est compté sur la sphère d'aire $4\pi R_{\mathrm T}^2$. L'équilibre énergétique global donne par conséquent

$$U_{Lt}=\frac{(1-\alpha)F}{4}.$$

$$\boxed{U_{Lt}\simeq2{,}4\times10^2\ \mathrm{W\,m^{-2}}.}$$

### Q45

#### Solution

La limite $\tau\to0$ de (22) fixe la température $T_t$ en haut de l'atmosphère.

$$T_t=\left(\frac{U_{Lt}}{2\sigma}\right)^{1/4}.$$

$$\boxed{T_t\simeq2{,}1\times10^2\ \mathrm K.}$$

### Q46

#### Solution

Au sol, on a $\tau=\tau_0$.

$$T(0)=T_t(1+\tau_0)^{1/4}.$$

La valeur intermédiaire est voisine de $335\ \mathrm K$, avant l'arrondi demandé.

$$\boxed{T(0)\simeq3\times10^2\ \mathrm K.}$$

La dérivée logarithmique de (22) donne la pente au sol.

$$\left.\frac{dT}{dz}\right|_{0}=-\frac{T(0)\tau_0}{4H_a(1+\tau_0)}.$$

$$\boxed{\left.\frac{dT}{dz}\right|_{0}\simeq-3\times10^1\ \mathrm{K\,km^{-1}}.}$$

Le gradient thermique étant l'opposé de la pente, il vaut environ $35\ \mathrm{K\,km^{-1}}$ avant arrondi.

### Q47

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

#### Solution

Au sommet, $\sigma T_t^4=U_{Lt}/2$. La température d'émission est définie par $\sigma T_e^4=U_{Lt}$. Il vient

$$\boxed{T_e=2^{1/4}T_t.}$$

$$\boxed{T_e\simeq2{,}5\times10^2\ \mathrm K.}$$

**La température d'émission est supérieure à la température du sommet.** Dans le profil (22), la température locale atteint $T_e$ à $\tau=1$, au-dessous du sommet. Le flux émergent correspond dans ce modèle à une émission effective de couches plus basses et plus chaudes.

**5.3 — Équilibre radiatif-convectif**

### Q49

#### Solution

Le gradient radiatif juste au-dessus du sol vaut environ $35\ \mathrm{K\,km^{-1}}$ d'après Q46. Or, d'après Q24 et Q16, $\Gamma_s<\Gamma_d$ et $\Gamma_d\simeq10\ \mathrm{K\,km^{-1}}$. Une parcelle saturée déplacée vers le haut près du sol se refroidit donc moins que son environnement et continue de monter. **Le profil radiatif est convectivement instable au voisinage du sol.**

### Q50

#### Solution

Le document 3.1, lignes 10 à 12, donne une épaisseur troposphérique $H$ de l'ordre de $10\ \mathrm{km}$ aux latitudes tempérées. Les lignes 44 à 47 indiquent des ascendances rapides de vitesse $w\sim10\ \mathrm{m\,s^{-1}}$.

$$t_{\mathrm{conv}}\sim\frac{H}{w}.$$

$$\boxed{t_{\mathrm{conv}}\sim10^3\ \mathrm s.}$$

### Q51

#### Solution

On estime qu'une nuit claire de durée $\Delta t\sim10\ \mathrm h$ peut s'accompagner d'une baisse $\Delta T$ de quelques kelvins, par exemple $5\ \mathrm K$. La vitesse moyenne de refroidissement est alors d'ordre $\Delta T/\Delta t$. Le temps associé à une variation d'ordre $T_0$ à cette vitesse est

$$t_{\mathrm{rad}}\sim\frac{T_0}{\Delta T}\,\Delta t.$$

$$\boxed{t_{\mathrm{rad}}\sim2\times10^6\ \mathrm s.}$$

Cette estimation empirique donne quelques semaines, soit une durée bien supérieure au temps de convection.

### Q52

#### Solution

La convection déclenchée par le profil instable transporte rapidement de l'énergie et réduit le gradient. Comme $t_{\mathrm{conv}}\ll t_{\mathrm{rad}}$, le rayonnement agit sur une colonne que la convection ramène rapidement au seuil de stabilité. **On prescrit donc le gradient de l'adiabatique saturée dans la zone convective.** Le flux sortant reste déterminé par l'équilibre radiatif global.

### Q53

#### Solution

Au sol, la surface est assimilée à un corps noir à la même température $T_s=T(0)$ que l'air à son contact. Le flux montant de surface vaut donc $B(0)$ et le rapport $B/U_L$ vaut $1$.

La tropopause $H_t$ est sous le sommet radiatif, mais $\tau(H_t)=\tau_0e^{-H_t/H_a}$ est faible lorsque $H_t$ vaut plusieurs $H_a$. Au premier ordre retenu, la partie supérieure est en équilibre radiatif local et la relation de Q41 y donne

$$\frac{B(H_t)}{U_L(H_t)}\simeq\frac12.$$

L'interpolation (23) donne précisément $1$ et $1/2$ aux deux bornes.

### Q54

#### Solution

La division de l'équation de transfert intégrée du flux montant par $U_L$ donne $d\ln U_L/d\tau=1-B/U_L$. Avec (23),

$$\boxed{\frac{d\ln U_L}{d\tau}=\frac{z}{2H_t}.}$$

### Q55

#### Solution

D'après (21), $d\tau/dz=-\tau/H_a$. Par composition,

$$\boxed{\frac{d\ln U_L}{dz}=-\frac{\tau_0 z}{2H_tH_a}e^{-z/H_a}.}$$

### Q56

#### Solution

On intègre Q55 entre le sol et la tropopause. Une intégration par parties donne

$$\ln\!\left[\frac{U_L(H_t)}{U_L(0)}\right]=-\frac{\tau_0H_a}{2H_t}\left[1-\left(1+\frac{H_t}{H_a}\right)e^{-H_t/H_a}\right].$$

Quand $H_a\ll H_t$, la correction exponentielle devient petite.

$$\boxed{\ln\!\left[\frac{U_L(H_t)}{U_L(0)}\right]\simeq-\frac{\tau_0H_a}{2H_t}.}$$

### Q57

#### Solution

La couche supérieure est isotherme à $T_t$ dans ce modèle. Pour la faible épaisseur optique résiduelle de Q53, le flux montant à la tropopause est proche du flux sortant. Le rapport $B/U_L\simeq1/2$ et la loi de Stefan donnent

$$\boxed{U_L(H_t)\simeq2\sigma T_t^4.}$$

### Q58

#### Solution

Le gradient troposphérique prescrit donne $T_s=T_t+\Gamma H_t$. Le sol et l'air au contact partagent $T_s$, et la condition d'émission noire impose $U_L(0)\simeq\sigma T_s^4$. Avec Q57,

$$\ln\!\left[\frac{U_L(H_t)}{U_L(0)}\right]\simeq\ln 2-4\ln\!\left(1+\frac{\Gamma H_t}{T_t}\right).$$

Au premier ordre en $\Gamma H_t/T_t$, il vient

$$\boxed{\ln\!\left[\frac{U_L(H_t)}{U_L(0)}\right]\simeq\ln 2-\frac{4\Gamma H_t}{T_t}.}$$

### Q59

#### Solution

En égalant les approximations de Q56 et Q58, on obtient l'équation du second degré

$$\frac{4\Gamma}{T_t}H_t^2-(\ln 2)H_t-\frac{\tau_0H_a}{2}=0.$$

Le produit des racines est négatif. Avec $C=2\ln 2$, la seule racine positive est

$$\boxed{H_t=\frac{CT_t+\sqrt{C^2T_t^2+32\Gamma\tau_0H_aT_t}}{16\Gamma}.}$$

### Q60

#### Solution

On utilise $T_t\simeq214\ \mathrm K$ avant l'arrondi de Q45 et on compte les hauteurs en kilomètres. Dans (28), le premier terme du numérateur, $CT_t$, vaut environ $300\ \mathrm K$.

Sous la racine, les deux termes valent respectivement environ $9\times10^4$ et $4{,}5\times10^5\ \mathrm{K^2}$. La racine est donc voisine de $730\ \mathrm K$, et le dénominateur vaut $104\ \mathrm{K\,km^{-1}}$.

$$\boxed{H_t\simeq10\ \mathrm{km}.}$$

Le document 3.1, lignes 10 à 12, donne une dizaine de kilomètres aux latitudes tempérées, environ $7\ \mathrm{km}$ aux pôles et près de $20\ \mathrm{km}$ à l'équateur. **Le modèle retrouve l'ordre de grandeur aux latitudes tempérées.** L'approximation de Q58 reste grossière, car $\Gamma H_t/T_t\simeq0{,}3$.

**Effet d'un changement de la concentration en gaz à effet de serre**

### Q61

#### Solution

Le tableau 3 donne environ $10$ jours pour le retour à l'équilibre de la vapeur d'eau excédentaire, éliminée par précipitation. Il indique un temps de plusieurs décennies pour le dioxyde de carbone, assorti d'une forte incertitude. **Un apport direct de vapeur est rapidement résorbé par le cycle de l'eau, tandis qu'un excès de dioxyde de carbone persiste et peut s'accumuler sous l'effet d'émissions continues.**

### Q62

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

**5.4 — Étude en fonction de la longueur d'onde**

### Q63

#### Solution

Dans l'hydrostatique, la colonne d'air a pour masse par unité de surface $p(0)/g$. Près du sol, la figure 4b du PDF indique environ $10^3\ \mathrm{hPa}$. Avec la fraction massique donnée pour le dioxyde de carbone et la colonne d'eau fournie dans la légende de la figure 4,

$$m_{\mathrm{CO_2}}^{\mathrm{col}}=450\times10^{-6}\frac{p(0)}{g}.$$

$$m_{\mathrm{CO_2}}^{\mathrm{col}}\simeq5\ \mathrm{kg\,m^{-2}}.$$

On a $m_v^{\mathrm{col}}=14{,}4\ \mathrm{kg\,m^{-2}}$. Dans la convention optique verticale, les contributions spectrales s'additionnent.

$$\tau_\lambda(0)=k_{\lambda,\mathrm{CO_2}}m_{\mathrm{CO_2}}^{\mathrm{col}}+k_{\lambda,v}m_v^{\mathrm{col}}.$$

Sur l'ordonnée logarithmique de la figure 11 du PDF, dans le cœur de la bande vers $650$ à $670\ \mathrm{cm^{-1}}$, le coefficient du dioxyde de carbone est de l'ordre de $10^2$ à $10^3\ \mathrm{m^2\,kg^{-1}}$, avec des pointes plus fortes. La contribution de l'eau y est secondaire. On trouve ainsi **$\tau_{\lambda_1}(0)$ d'ordre $10^3$ et une forte opacité**.

Vers $900\ \mathrm{cm^{-1}}$, le coefficient du dioxyde de carbone est de l'ordre de $10^{-5}$ à $10^{-4}\ \mathrm{m^2\,kg^{-1}}$. Entre les raies d'eau, le coefficient de l'eau est de l'ordre de $10^{-2}\ \mathrm{m^2\,kg^{-1}}$. On estime **$\tau_{\lambda_2}(0)$ d'ordre $10^{-1}$ dans la fenêtre**, avec une absorption plus marquée sur certaines raies. Le facteur hémisphérique de Q36 est d'ordre unité et laisse subsister ce contraste.

### Q64

#### Solution

À chaque nombre d'onde, on compare la courbe mesurée de la figure 10 du PDF aux courbes de corps noir tracées sur le même graphe. Vers $650\ \mathrm{cm^{-1}}$, la radiance correspond à une température de brillance voisine de $220\ \mathrm K$.

Vers $900\ \mathrm{cm^{-1}}$, la courbe est entre $275$ et $300\ \mathrm K$, plus près de $300\ \mathrm K$, soit environ $290\ \mathrm K$.

Sur le profil de la figure 4a, $220\ \mathrm K$ correspond à un niveau élevé d'ordre $10\ \mathrm{km}$, au voisinage de la tropopause ou dans la basse stratosphère. La présence du minimum stratosphérique empêche une inversion unique de la température en altitude. À $15\ \mu\mathrm m$, la surface est masquée par la grande profondeur optique. Les couches qui contribuent efficacement vu de l'espace se situent vers le niveau où la profondeur restant au-dessus est d'ordre unité.

La température de brillance à $11\ \mu\mathrm m$ est proche de celle du sol, $288\ \mathrm K$. La fenêtre est assez transparente pour que la contribution principale provienne **du sol ou de la très basse troposphère**.

### Q65

#### Solution

- **Fenêtre peu absorbante pour le dioxyde de carbone.** La contribution du dioxyde de carbone à $\tau_\lambda$ est faible. Son doublement laisse le flux sortant proche de celui de la surface dans une fenêtre transparente. L'effet est également faible si l'eau rend déjà opaque l'intervalle spectral où le dioxyde de carbone est peu absorbant.
- **Ailes de la bande du dioxyde de carbone.** L'augmentation de l'opacité relève le niveau d'émission dans la troposphère, où la température décroît. Le flux sortant diminue à profil fixé. **C'est le mécanisme de Q62**, qui impose un réchauffement de la surface pour rétablir le bilan global.
- **Cœur de la bande.** Le flux vient déjà de couches élevées. Un déplacement dans une région quasi isotherme modifie peu le flux. Si la température augmente avec l'altitude, le déplacement peut même accroître le flux à ces longueurs d'onde.

Le chauffage de surface résulte surtout de la diminution du rayonnement sortant dans les ailes de bande, à teneur en eau fixée.

**5.5 — Modèle numérique**

### Q66

#### Solution

L'équation descendante se multiplie par $e^\tau$.

$$\frac{d}{d\tau}\big[e^\tau D_\lambda(\tau)\big]=e^\tau B_\lambda(\tau).$$

On intègre de $0$ à $\tau$, avec $D_\lambda(0)=0$. Le noyau obtenu est $e^{-(\tau-\tau')}$, qui vaut $\partial_{\tau'}\mathcal T_\lambda(\tau-\tau')$ pour $\mathcal T_\lambda(x)=e^{-x}$.

$$\boxed{D_\lambda(\tau)=\int_0^\tau B_\lambda(\tau')\,\frac{d}{d\tau'}\mathcal T_\lambda(\tau-\tau')\,d\tau'.}$$

Pour le flux montant, le facteur intégrant est $e^{-\tau}$.

$$\frac{d}{d\tau}\big[e^{-\tau}U_\lambda(\tau)\big]=-e^{-\tau}B_\lambda(\tau).$$

On intègre de $\tau$ à $\tau_0$ avec la condition de surface noire $U_\lambda(\tau_0)=B_\lambda(\tau_0)$. La transmittance $\mathcal T_\lambda(\tau'-\tau)$ a une dérivée négative par rapport à $\tau'$. L'émission de l'air contribue donc positivement avec le signe moins de (30).

$$\boxed{U_\lambda(\tau)=B_\lambda(\tau_0)\mathcal T_\lambda(\tau_0-\tau)-\int_\tau^{\tau_0} B_\lambda(\tau')\,\frac{d}{d\tau'}\mathcal T_\lambda(\tau'-\tau)\,d\tau'.}$$

### Q67

#### Solution

Pour la vapeur seule, $du=\rho_v\,dz$, donc $\tau_\lambda(z)=k_\lambda(u_t-u(z))$ en absorbant le facteur hémisphérique dans $k_\lambda$ s'il est utilisé. On note maintenant $\mathcal T_\lambda(x)=e^{-k_\lambda x}$ la transmittance d'un chemin d'eau $x$.

Pour le flux descendant, les couches sources sont au-dessus de $u$. Le changement de variable inverse les bornes et le noyau est la dérivée négative de $\mathcal T_\lambda(u'-u)$, ce qui redonne (32).

$$\boxed{D_L(u)=\int_{\lambda^*}^{\infty}\int_{u_t}^{u} B_\lambda(T(u'))\,\frac{d}{du'}\mathcal T_\lambda(u'-u)\,du'\,d\lambda.}$$

Le flux montant vient du sol et des couches en dessous du niveau considéré. En notant $T_s$ la température du sol,

$$\boxed{U_L(u)=\int_{\lambda^*}^{\infty}\left[B_\lambda(T_s)\mathcal T_\lambda(u)+\int_{0}^{u} B_\lambda(T(u'))\,\frac{d}{du'}\mathcal T_\lambda(u-u')\,du'\right]d\lambda.}$$

La dérivée de chacun des termes sources montants est positive, puisque le trajet $u-u'$ diminue quand $u'$ augmente.

### Q68

#### Solution

Dans (33), on dérive par rapport au chemin $x$ en gardant fixée la température d'émission.

$$\sigma T^4\partial_x\varepsilon(x,T)=\int_{\lambda^*}^{\infty} B_\lambda(T)k_\lambda e^{-k_\lambda x}\,d\lambda.$$

Notons $B_L(T)$ le flux de corps noir intégré pour $\lambda\geq\lambda^*$. La contribution directe de la surface est $B_L(T_s)-\sigma T_s^4\varepsilon(u,T_s)$ d'après (33). En inversant les intégrations d'émission de Q67, on obtient

$$\boxed{D_L(u)=\int_u^{u_t}\sigma T(u')^4\,\partial_x\varepsilon\big(u'-u,T(u')\big)\,du'.}$$

$$\boxed{U_L(u)=B_L(T_s)-\sigma T_s^4\varepsilon(u,T_s)+\int_0^u\sigma T(u')^4\,\partial_x\varepsilon\big(u-u',T(u')\big)\,du'.}$$

Dans l'approximation infrarouge de Q43, $B_L(T_s)\simeq\sigma T_s^4$. **La coordonnée $u$ ramène l'atténuation à la masse d'absorbant traversée.** On peut tabuler $\varepsilon$ en fonction du chemin et de la température puis calculer les flux avec une seule intégrale verticale.

### Q69

#### Solution

Sur l'abscisse logarithmique de la figure 12 du PDF, les courbes à $-40$ et $20\,{}^\circ\mathrm C$ sont presque confondues : l'émissivité dépend très peu de la température.

Elles donnent environ $15\,\%$ à $10^{-3}\ \mathrm{g\,cm^{-2}}$, de l'ordre de $60\,\%$ à $1\ \mathrm{g\,cm^{-2}}$ et près de $90\,\%$ à $10\ \mathrm{g\,cm^{-2}}$. L'influence du chemin d'eau est dominante sur cet intervalle.

D'après (33), l'émissivité part de zéro et augmente à mesure que les termes $1-e^{-k_\lambda u}$ croissent. **Les raies les plus absorbantes saturent d'abord.** Avec une abscisse linéaire, la pente décroît, et les gains d'émissivité à grand chemin proviennent des longueurs d'onde les moins absorbées.

### Q70

#### Solution

La température d'une parcelle dépend du temps et de son altitude $z(t)$.

$$\boxed{\frac{dT}{dt}=\frac{\partial T}{\partial t}+w\frac{\partial T}{\partial z}.}$$

Pour le déplacement d'une parcelle saturée adiabatique, Q22 et Q23 donnent un refroidissement $dT/dt=-w\Gamma_s$. Par ailleurs, la puissance radiative reçue par unité de volume est $\partial_z(D_L-U_L)$. Dans le modèle de (34), on applique cet apport radiatif à l'enthalpie sensible $\rho c_p T$ et on prend l'effet latent en compte dans le gradient de déplacement $\Gamma_s$.

$$\rho c_p\frac{dT}{dt}=-\rho c_pw\Gamma_s+\frac{\partial(D_L-U_L)}{\partial z}.$$

Avec la convention $\Gamma=-\partial T/\partial z$ employée dans le reste du sujet,

$$\boxed{\rho c_p\frac{\partial T}{\partial t}=\rho c_pw(\Gamma-\Gamma_s)+\frac{\partial(D_L-U_L)}{\partial z}.}$$

Le signe moins dans la définition de $\Gamma$ est nécessaire pour retrouver (34). Un ajustement de la teneur saturante pendant le chauffage radiatif modifierait aussi la capacité thermique apparente.

### Q71

#### Solution

En l'absence de convection, $w=0$ et l'évolution locale est radiative.

$$\boxed{\frac{\partial T}{\partial t}=\frac{1}{\rho c_p}\frac{\partial(D_L-U_L)}{\partial z}.}$$

Soit $z_c$ le sommet de la zone convective et $F_{\mathrm{abs}}=(1-\alpha)F/4$ le flux solaire absorbé. Pour un système comprenant la zone convective et la surface, l'énergie stockée par unité d'aire $E$ varie sous l'effet des flux qui traversent la frontière supérieure. Le solaire traverse l'air dans le modèle et les échanges entre l'air et le sol sont internes au système.

$$\boxed{\frac{dE}{dt}=F_{\mathrm{abs}}+D_L(z_c)-U_L(z_c).}$$

Pour l'ajustement convectif seul, on redistribue l'énergie de la colonne et de la surface en imposant $\Gamma=\Gamma_s$. Dans la discrétisation à composition et masses surfaciques fixes, la conservation lors de cette opération s'écrit

$$\boxed{\sum_{n\ \mathrm{conv.}}m_n c_p(T_n^{\mathrm{aj}}-T_n^{\mathrm{rad}})+C_s(T_s^{\mathrm{aj}}-T_s^{\mathrm{rad}})=0.}$$

Ici $m_n$ désigne la masse d'air par unité d'aire dans la couche $n$, $C_s$ la capacité thermique surfacique du sol si elle est modélisée, « rad » l'état après l'étape radiative et « aj » l'état ajusté. Si l'eau se redistribue, il faut ajouter la variation du stockage latent au bilan.

### Q72

#### Solution

1. Initialiser tous les $T_i^n$ au même $T_{\mathrm{init}}$ pour $i=0$. Fixer les masses surfaciques des 18 couches, les profils des absorbants et le flux solaire absorbé.
2. À partir du profil courant, calculer les flux aux interfaces par Q66–Q68, avec flux infrarouge descendant nul au sommet et émission noire au sol. Noter $F_{L,i}=U_{L,i}-D_{L,i}$ le flux net ascendant. Faire un pas radiatif $\Delta t$ à partir de la différence entre les flux aux interfaces inférieure et supérieure de chaque couche.

   $$T_{\mathrm{rad}}^n=T_i^n+\frac{\Delta t}{m_n c_p}\left(F_{L,i}^{n-1/2}-F_{L,i}^{n+1/2}\right).$$

   Si l'on donne une inertie au sol, son bilan radiatif provisoire fait intervenir $F_{\mathrm{abs}}+D_L(0)-U_L(0)$.
3. Calculer les gradients du profil provisoire. Dans la zone convective reliée au sol, ajuster les températures à la pente saturée prescrite. Fixer la constante du profil ajusté en conservant l'énergie de cette zone et de la surface d'après Q71. Vérifier la stabilité au raccord et étendre la zone si ce raccord reste instable.
4. Prendre le profil ajusté comme $T_{i+1}^n$ et recommencer avec un pas assez petit pour résoudre l'évolution radiative. **À convergence, le profil ne dérive plus, il est stable ou neutre pour la convection, et le flux net au sommet équilibre le solaire absorbé.** Le bilan au sommet sert de test d'équilibre.

### Q73

#### Solution

Sur la figure 5 du PDF, près de l'équateur et du sol, l'humidité relative est voisine de $80\,\%$ en été comme en hiver. Vers $35^\circ$ de latitude et $5\ \mathrm{km}$, elle se situe autour de $40\,\%$ selon la saison. Le champ dépend de la latitude et de l'altitude, mais les deux cartes donnent des ordres de grandeur similaires.

Or la température d'une même latitude moyenne varie de plusieurs kelvins d'une saison à l'autre, et la pression saturante de $6\,\%$ environ par kelvin d'après (8), soit d'un facteur voisin de $2$ pour $10\ \mathrm K$. La teneur en vapeur change donc beaucoup d'une carte à l'autre, alors que l'humidité relative reste comprise entre $35$ et $80\,\%$ : c'est la grandeur qui varie peu quand la température change.

Prescrire l'humidité relative consiste ici à garder un **profil de référence** lorsque la température change.

Si $r$ est l'humidité relative, la vapeur est reliée à la saturation par

$$q_v\simeq\frac{R_d}{R_v}\frac{r e_s(T)}{p}.$$

Dans l'atmosphère standard, entre le sol et $5\ \mathrm{km}$, la figure 4a donne environ $288$ et $255\ \mathrm K$, tandis que la figure 4b indique une pression divisée à peu près par deux. D'après (8), la pression saturante est, elle, divisée par environ dix. Une teneur uniforme en altitude exigerait donc une humidité relative multipliée par environ cinq, alors que les cartes montrent généralement une diminution. Cela illustre la sensibilité de la teneur en vapeur au profil thermique, via la condensation et les précipitations. Quand le climat change, prescrire un profil d'humidité relative permet cet ajustement à la température, contrairement à un profil de teneur massique figé dans le temps.

### Q74

#### Solution

À humidité relative fixée, la pression partielle de vapeur augmente avec $e_s(T)$ quand l'air se réchauffe. Près de $288\ \mathrm K$, Q5 donne la variation relative de la pression saturante par kelvin.

$$\frac{d\ln e_s}{dT}\simeq\frac{L}{R_v T^2}.$$

$$\frac{d\ln e_s}{dT}\simeq6\times10^{-2}\ \mathrm{K^{-1}}.$$

L'augmentation de teneur en vapeur renforce l'absorption infrarouge et réduit le flux sortant à température donnée. Pour retrouver l'équilibre radiatif, la surface se réchauffe davantage. **Cette rétroaction positive explique les $2{,}36\ \mathrm K$ du modèle, contre $1{,}33\ \mathrm K$ lorsque la teneur en vapeur est imposée.**

## Bilan

- **Saturation et hydrostatique.** L'égalité des enthalpies libres massiques le long de la coexistence conduit à la relation de Clapeyron. La pression d'un gaz isotherme varie exponentiellement avec l'altitude. Dans l'air réel, le brassage limite la séparation des constituants.
- **Stabilité.** On compare, à pression commune, la température d'une parcelle déplacée à celle de son environnement. Le gradient adiabatique sec vaut environ $10\ \mathrm{K\,km^{-1}}$. La chaleur libérée par condensation réduit le gradient de la parcelle saturée.
- **Équilibre radiatif.** Le flux net montant est uniforme dans le modèle gris à l'équilibre local. Le bilan solaire fixe le flux sortant à environ $240\ \mathrm{W\,m^{-2}}$. Le profil radiatif seul est instable près du sol.
- **Couplage.** La convection rééquilibre la colonne sur un temps beaucoup plus court que le temps radiatif. Le modèle radiatif-convectif donne une tropopause vers $10\ \mathrm{km}$ et un réchauffement de surface si le niveau d'émission s'élève.
- **Spectre et rétroaction.** L'opacité varie fortement avec la longueur d'onde. Les ailes de la bande du dioxyde de carbone expliquent une grande partie du réchauffement. À humidité relative prescrite, la hausse de la teneur en vapeur l'amplifie.
