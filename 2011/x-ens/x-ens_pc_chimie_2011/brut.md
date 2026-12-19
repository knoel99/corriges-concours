# X-ENS PC — Chimie 2011 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |

## Présentation du sujet

Composition de chimie du concours commun X-ENS (École polytechnique, Écoles normales supérieures, ESPCI), filière PC, session 2011 (épreuve XEULC, durée 4 h, **calculatrices interdites**). L'épreuve comporte **deux problèmes indépendants**.

- **Premier problème — Le dioxyde de titane et la photocatalyse** (chimie physique, 41 questions). Quatre sections : (1) purification de TiCl₄ par distillation fractionnée du binaire idéal TiCl₄/SiCl₄ (équilibres physiques, loi de van't Hoff, diagramme binaire isobare, colonne à reflux) ; (2) surface spécifique d'une poudre par adsorption de N₂ (isotherme de Langmuir, enthalpie et entropie isostériques, adsorption dissociative) ; (3) principe de la photocatalyse par la théorie des bandes (OM de H₂, modèle de Hückel d'une chaîne linéaire, semi-conducteur à gap) ; (4) cinétique de dégradation d'un colorant (loi de Beer-Lambert, mécanisme de Langmuir-Hinshelwood).
- **Deuxième problème — Utilisation de l'acide de Mosher en synthèse organique** (chimie organique, 43 questions). Préparation et dédoublement de l'acide de Mosher, détermination de configurations absolues par RMN ¹H (méthode de Mosher) appliquée au (−)-menthol puis à l'amphidinolide T1, enfin synthèse totale de l'amphidinolide T1 par assemblage de trois synthons (aldolisation d'Evans diastéréosélective, métathèse cyclisante, oléfination de Wittig).

**Notions mobilisées** : thermodynamique des équilibres physiques et chimiques, relation de van't Hoff, lecture de diagrammes binaires liquide-vapeur et théorème des moments ; isotherme de Langmuir et thermodynamique de l'adsorption ; orbitales moléculaires, méthode de Hückel, théorie des bandes ; spectrophotométrie et cinétique formelle ; stéréochimie (CIP, projections de Cram et de Newman, analyse conformationnelle), mécanismes réactionnels, spectroscopies IR et RMN, chimie des organométalliques, aldolisation, protection de fonctions, métathèse et Wittig.

**Difficulté et gestion du temps** : épreuve longue et dense, de difficulté classique pour le concours X, sans calculatrice (applications numériques à mener « à la main »). Les deux problèmes étant indépendants, on peut traiter en priorité les sections les plus rentables : la thermodynamique de la distillation (1.1 à 1.7), l'isotherme de Langmuir (2.1 à 2.3, 2.9), la théorie des bandes (3.1 à 3.5) et la cinétique (4.1 à 4.7) du premier problème ; la préparation et le dédoublement de l'acide de Mosher (1.1.1 à 1.1.6) et la détermination de configuration (1.2.1 à 1.2.4) du second.

**Limite de la source** : l'énoncé a été extrait en texte sans reconnaissance des figures. Les documents graphiques — diagramme binaire (Fig. 1 colonne à distiller), structures organiques (acide de Mosher, menthol, amphidinolide T1, synthons A/B/C et intermédiaires), spectres UV-visible (Fig. 4), courbes cinétiques (Fig. 5 et 6), partitionnement du cône aromatique (Fig. 7) et projections de Newman — ne sont pas lisibles. Pour les questions qui s'y appuient, la méthode et la réponse déductibles du texte sont données, les formules développées sont écrites en notation semi-développée et les lectures graphiques sont signalées ; les limites sont reprises dans la revue. Aucune donnée n'est inventée.

## Premier problème — 1. Obtention de TiO₂ pur

Le TiO₂ pur est obtenu par oxydation de TiCl₄ : TiCl₄(g) + O₂(g) = TiO₂(s) + 2 Cl₂(g). On étudie la purification de TiCl₄ par distillation fractionnée du mélange binaire **idéal** TiCl₄/SiCl₄ sous P° = 1 bar ; les gaz sont parfaits. Les corps purs bouillent à $T_{eb,Si} = 57\ \text{°C}$ (330 K) et $T_{eb,Ti} = 136{,}5\ \text{°C}$ (409,6 K).

### Q1.1
#### Solution
Le mélange étant idéal (pas d'azéotrope), le diagramme isobare (sous P°) est un **fuseau** simple. En abscisse la fraction molaire en SiCl₄ (de 0 = TiCl₄ pur à 1 = SiCl₄ pur), en ordonnée la température.

- La **courbe d'ébullition** (liquidus, points $x_{Si}$) est la frontière inférieure ; sous elle, le système est **monophasé liquide**.
- La **courbe de rosée** (vaporus, points $y_{Si}$) est la frontière supérieure ; au-dessus, le système est **monophasé vapeur**.
- Entre les deux courbes s'étend le domaine **diphasé** liquide + vapeur.

Les deux courbes se rejoignent aux deux points des corps purs : $(x = 0,\ T = 136{,}5\ \text{°C})$ pour TiCl₄ et $(x = 1,\ T = 57\ \text{°C})$ pour SiCl₄. À une température donnée du domaine diphasé, la vapeur est toujours plus riche en SiCl₄ que le liquide ($y_{Si} > x_{Si}$, cf. tableau 1) : la courbe de rosée est donc « à droite » (plus riche en SiCl₄) de la courbe d'ébullition.

### Q1.2
#### Solution
Le composé le plus volatil est celui dont la température d'ébullition est la plus basse, soit **SiCl₄** ($57\ \text{°C} < 136{,}5\ \text{°C}$). Cohérent avec le tableau : à toute température, la phase vapeur est plus riche en SiCl₄ que le liquide ($y_{Si} > x_{Si}$).

### Q1.3
#### Solution
Pour chaque constituant $i$, l'équilibre physique s'écrit $i(\ell) = i(g)$, de constante thermodynamique rapport des activités du produit (gaz) sur le réactif (liquide) :

$$K_i = \frac{a_i(g)}{a_i(\ell)}$$

Gaz parfait (loi de Dalton) : $a_i(g) = p_i/P° = y_i\,P/P°$. Mélange liquide idéal : $a_i(\ell) = x_i$. D'où, pour TiCl₄ :

$$K_{Ti} = \frac{y_{Ti}\,P/P°}{x_{Ti}}$$

et pour SiCl₄ :

$$K_{Si} = \frac{y_{Si}\,P/P°}{x_{Si}}$$

### Q1.4
#### Solution
La relation de van't Hoff pour l'équilibre de vaporisation du constituant $i$ s'écrit $\dfrac{\mathrm d\ln K_i}{\mathrm dT} = \dfrac{\Delta_{vap}H°_i}{RT^2}$, avec $\Delta_{vap}H°_i$ supposée constante. Pour le corps pur ($x_i = 1$) à sa température d'ébullition $T_{eb,i}$ sous P°, on a $p_i = P°$, donc $K_i(T_{eb,i}) = 1$ et $\ln K_i(T_{eb,i}) = 0$. L'intégration de $T_{eb,i}$ à $T$ donne :

$$\ln K_i = \frac{\Delta_{vap}H°_i}{R}\left(\frac{1}{T_{eb,i}} - \frac{1}{T}\right)$$

relation écrite pour $i = Ti$ comme pour $i = Si$.

### Q1.5
#### Solution
De Q1.3, $\dfrac{y_i}{x_i} = K_i\,\dfrac{P°}{P}$, donc $\ln\dfrac{y_i}{x_i} = \ln K_i + \ln\dfrac{P°}{P}$. Avec Q1.4 :

$$\ln\frac{y_{Ti}}{x_{Ti}} = \frac{\Delta_{vap}H°_{TiCl_4}}{R}\left(\frac{1}{T_{eb,Ti}} - \frac{1}{T}\right) + \ln\frac{P°}{P}$$

$$\ln\frac{y_{Si}}{x_{Si}} = \frac{\Delta_{vap}H°_{SiCl_4}}{R}\left(\frac{1}{T_{eb,Si}} - \frac{1}{T}\right) + \ln\frac{P°}{P}$$

### Q1.6
#### Solution
On pose $K_i = \exp\!\left[\dfrac{\Delta_{vap}H°_i}{R}\left(\dfrac{1}{T_{eb,i}} - \dfrac{1}{T}\right)\right]$. Les contraintes $x_{Ti} + x_{Si} = 1$ et $y_{Ti} + y_{Si} = 1$, jointes à $y_i = K_i(P°/P)x_i$, donnent $(P°/P)[K_{Ti}x_{Ti} + K_{Si}(1-x_{Ti})] = 1$, d'où :

$$x_{Ti} = \frac{P/P° - K_{Si}}{K_{Ti} - K_{Si}}$$

En reportant dans $y_{Ti} = K_{Ti}(P°/P)\,x_{Ti}$ :

$$y_{Ti} = \frac{K_{Ti}}{K_{Ti} - K_{Si}}\left(1 - K_{Si}\,\frac{P°}{P}\right)$$

### Q1.7.1
#### Solution
À $\theta = 20\ \text{°C}$ sous P°, la température est inférieure aux deux températures d'ébullition (57 et 136,5 °C). Le mélange est donc **entièrement liquide** (monophasé).

### Q1.7.2
#### Solution
Le mélange a pour composition globale $x_{Si} = 15/100 = 0{,}15$. En chauffant, l'ébullition commence lorsqu'on atteint la courbe d'ébullition à $x_{Si} = 0{,}15$, soit, d'après le tableau 1, à **$\theta = 108\ \text{°C}$**. La première bulle de vapeur a la composition lue sur la courbe de rosée à cette température :

$$y_{Si} = 0{,}65$$

soit $y_{Ti} = 0{,}35$ (première bulle nettement enrichie en SiCl₄).

### Q1.7.3
#### Solution
À $\theta = 115\ \text{°C}$, le tableau 1 donne les compositions des deux phases en équilibre : liquide $x_{Si} = 0{,}10$ ($x_{Ti} = 0{,}90$) et vapeur $y_{Si} = 0{,}54$ ($y_{Ti} = 0{,}46$). Le théorème des moments (conservation de SiCl₄, composition globale $z_{Si} = 0{,}15$, total $n = 100$ mol) donne la fraction vaporisée :

$$\frac{n_{vap}}{n} = \frac{z_{Si} - x_{Si}}{y_{Si} - x_{Si}} = \frac{0{,}15 - 0{,}10}{0{,}54 - 0{,}10} = \frac{0{,}05}{0{,}44} = 0{,}114$$

soit, la vapeur ayant $y_{Si} = 0{,}54$ et le liquide $x_{Si} = 0{,}10$ :

$$\boxed{n_{vap} \approx 11{,}4\ \text{mol}}$$

$$\boxed{n_{liq} \approx 88{,}6\ \text{mol}}$$

### Q1.7.4
#### Solution
La vaporisation s'achève lorsque la dernière goutte de liquide disparaît : la vapeur a alors la composition globale $y_{Si} = z_{Si} = 0{,}15$, lue sur la courbe de rosée. D'après le tableau 1 :

$$\boxed{\theta_{fin} = 132\ \text{°C}}$$

(la dernière goutte de liquide a pour composition $x_{Si} = 0{,}02$).

### Q1.8
#### Solution
On note A = SiCl₄ (plus volatil) et B = TiCl₄. La vapeur sortant du plateau 2 (sommet) est **totalement condensée** au condenseur : la composition se conserve, donc le distillat et le reflux ont la composition de cette vapeur. Comme $x_{AD} = 0{,}98$ :

$$y_{A2} = x_{AD} = 0{,}98$$

Le liquide du plateau 2, en équilibre avec cette vapeur, et la température $T_2$ se lisent sur le tableau 1 ($y_{Si} = 0{,}98$) :

$$\boxed{x_{A2} = 0{,}76}$$

$$\boxed{T_2 = 65\ \text{°C} = 338\ \text{K}}$$

### Q1.9
#### Solution
La vapeur montant du plateau 1 (quantité $\mathrm dn_v$) est condensée en tête : elle se répartit entre le reflux ($\mathrm dn_l$) et le distillat ($\mathrm dn_D$). La conservation de la quantité totale de matière sur l'enveloppe entourant le haut de la colonne donne :

$$\mathrm dn_v = \mathrm dn_l + \mathrm dn_D$$

### Q1.10
#### Solution
Sur la même enveloppe (coupant entre les plateaux 1 et 2), la vapeur entrante a la composition $y_{A1}$, le liquide redescendant la composition $x_{A2}$ et le distillat $x_{AD}$. La conservation du constituant A s'écrit $y_{A1}\,\mathrm dn_v = x_{A2}\,\mathrm dn_l + x_{AD}\,\mathrm dn_D$, soit avec Q1.9 :

$$y_{A1}\,(\mathrm dn_l + \mathrm dn_D) = x_{A2}\,\mathrm dn_l + x_{AD}\,\mathrm dn_D$$

### Q1.11
#### Solution
En divisant par $\mathrm dn_D$ et en posant le taux de reflux $\rho = \mathrm dn_l/\mathrm dn_D$ :

$$y_{A1} = \frac{x_{A2}\,\dfrac{\mathrm dn_l}{\mathrm dn_D} + x_{AD}}{\dfrac{\mathrm dn_l}{\mathrm dn_D} + 1}$$

### Q1.12
#### Solution
Lorsque $\mathrm dn_l/\mathrm dn_D \to +\infty$ (reflux total), le terme dominant donne :

$$\boxed{y_{A1} \to x_{A2} = 0{,}76}$$

À reflux total, la vapeur issue d'un plateau a la composition du liquide du plateau supérieur.

### Q1.13
#### Solution
Pour $\mathrm dn_l/\mathrm dn_D = 1$ :

$$y_{A1} = \frac{x_{A2} + x_{AD}}{2} = \frac{0{,}76 + 0{,}98}{2} = 0{,}87$$

Le liquide du plateau 1, en équilibre avec cette vapeur ($y_{Si} = 0{,}87$), se lit sur la courbe d'ébullition par interpolation du tableau 1 (entre $x_{Si} = 0{,}33$ pour $y_{Si} = 0{,}86$ et $x_{Si} = 0{,}54$ pour $y_{Si} = 0{,}94$) :

$$\boxed{y_{A1} = 0{,}87}$$

$$\boxed{x_{A1} \approx 0{,}35}$$

### Q1.14
#### Solution
Même bilan sur l'enveloppe entre le bouilleur et le plateau 1 : la vapeur issue du bouilleur $y_{A,b}$ est reliée au liquide redescendant du plateau 1 ($x_{A1}$) par la même droite opératoire. Pour $\mathrm dn_l/\mathrm dn_D = 1$ :

$$y_{A,b} = \frac{x_{A1} + x_{AD}}{2} = \frac{0{,}35 + 0{,}98}{2} \approx 0{,}67$$

Le liquide du bouilleur, en équilibre ($y_{Si} = 0{,}67$), se lit par interpolation (entre $x_{Si} = 0{,}15$ pour $y_{Si} = 0{,}65$ et $x_{Si} = 0{,}22$ pour $y_{Si} = 0{,}76$) :

$$\boxed{y_{A,b} \approx 0{,}67}$$

$$\boxed{x_{A,b} \approx 0{,}16}$$

### Q1.15
#### Solution
Dans le bouilleur, le liquide a pour composition $x_{A,b} \approx 0{,}16$ en SiCl₄, soit $x_{Ti} \approx 0{,}84$ en TiCl₄. La composition initiale était $x_{Ti} = 0{,}85$. Le TiCl₄ du bouilleur n'est donc **pas plus pur** que le mélange de départ.

**Non, ce dispositif n'a pas purifié TiCl₄.** La colonne à deux plateaux et reflux $\rho = 1$ enrichit fortement la tête en SiCl₄ (distillat à 98 %), mais laisse le bouilleur à une composition quasi inchangée. Pour purifier TiCl₄, il faudrait augmenter le nombre de plateaux et/ou le taux de reflux (et récupérer le TiCl₄ en pied).

## Premier problème — 2. Détermination de la surface spécifique du matériau

Masse $m = 4{,}0$ g de TiO₂ sous diazote. Adsorption de Langmuir (un site par molécule, monocouche, pas d'interaction). Équilibre N₂ + S = S–N₂, constante $K$ ; $\Theta$ = fraction de sites occupés, $N_{tot}$ = quantité de sites.

### Q2.1
#### Solution
L'activité des sites occupés vaut $\Theta$, celle des sites libres $1-\Theta$, et $a(\text{N}_2) = P/P°$. La constante s'écrit :

$$K = \frac{\Theta}{(1-\Theta)\,\dfrac{P}{P°}}$$

En isolant $\Theta$ (isotherme de Langmuir) :

$$\boxed{\Theta = \frac{K\,\dfrac{P}{P°}}{1 + K\,\dfrac{P}{P°}}}$$

### Q2.2
#### Solution
La quantité adsorbée vaut $N_{ads} = \Theta\,N_{tot}$. Donc :

$$\frac{1}{N_{ads}} = \frac{1 + K\,P/P°}{N_{tot}\,K\,P/P°} = \frac{P°}{N_{tot}\,K}\cdot\frac{1}{P} + \frac{1}{N_{tot}}$$

Le tracé de $1/N_{ads}$ en fonction de $1/P$ est une droite :

$$\text{ordonnée à l'origine} = \frac{1}{N_{tot}}$$

$$\text{pente} = \frac{P°}{N_{tot}\,K}$$

### Q2.3
#### Solution
L'ordonnée à l'origine donne $N_{tot} = 1/2000 = 5{,}0\times10^{-4}$ mol de sites. Chaque site adsorbe une molécule de N₂ d'encombrement $\sigma$ ; la surface des sites actifs vaut $N_{tot}\,N_A\,\sigma$ et la surface spécifique :

$$\Sigma = \frac{N_{tot}\,N_A\,\sigma}{m} = \frac{5{,}0\times10^{-4}\times 6{,}02\times10^{23}\times 1{,}6\times10^{-19}}{4{,}0}$$

$$\boxed{\Sigma \approx 12\ \text{m}^2\cdot\text{g}^{-1}}$$

### Q2.4
#### Solution
Le gel de silice a une surface spécifique ($560\ \text{m}^2\cdot\text{g}^{-1}$) près de **50 fois plus grande** que celle de la poudre de TiO₂ ($\approx 12\ \text{m}^2\cdot\text{g}^{-1}$) : c'est un solide beaucoup plus **divisé et poreux**, offrant bien plus de sites d'adsorption par gramme (d'où son emploi comme desséchant/adsorbant). La photocatalyse étant une catalyse hétérogène de surface, une grande surface spécifique est favorable : augmenter la division du TiO₂ (nanoparticules) accroîtrait son activité photocatalytique.

### Q2.5
#### Solution
À recouvrement $\Theta$ fixé, l'isotherme de Langmuir impose $K\,P/P° = \Theta/(1-\Theta) = \text{cste}$, donc $\ln K + \ln(P/P°) = \text{cste}$. En dérivant par rapport à $T$ et en utilisant van't Hoff $\dfrac{\mathrm d\ln K}{\mathrm dT} = \dfrac{\Delta_{ads}H^{\perp}}{RT^2}$ :

$$\frac{\mathrm d\ln P}{\mathrm dT} = -\frac{\mathrm d\ln K}{\mathrm dT} = -\frac{\Delta_{ads}H^{\perp}}{RT^2}$$

En changeant de variable ($\mathrm d(1/T) = -\mathrm dT/T^2$) :

$$\frac{\mathrm d\ln P}{\mathrm d(1/T)} = \frac{\Delta_{ads}H^{\perp}}{R}$$

Le tracé de $\ln P$ en fonction de $1/T$ (à $\Theta$ fixé) est donc une droite de pente $\Delta_{ads}H^{\perp}/R$ : il donne accès à $\Delta_{ads}H^{\perp}$.

### Q2.6
#### Solution
La pente vaut $\Delta_{ads}H^{\perp}/R = -1{,}7\times10^{3}$ K, d'où :

$$\Delta_{ads}H^{\perp} = R\times(-1{,}7\times10^{3}) = 8{,}31\times(-1{,}7\times10^{3})$$

$$\boxed{\Delta_{ads}H^{\perp} \approx -14\ \text{kJ}\cdot\text{mol}^{-1}}$$

**Commentaire** : l'enthalpie est négative — l'adsorption est **exothermique** (cohérent : $\Theta$ diminue quand $T$ augmente). Sa faible valeur absolue ($\sim 14\ \text{kJ}\cdot\text{mol}^{-1}$, de l'ordre d'interactions de van der Waals) indique une **physisorption** et non une chimisorption (qui mettrait en jeu plusieurs dizaines à centaines de kJ·mol⁻¹).

### Q2.7
#### Solution
À $\Theta$ fixé, l'intégration de van't Hoff donne $\ln K = -\dfrac{\Delta_{ads}H^{\perp}}{RT} + \dfrac{\Delta_{ads}S^{\perp}}{R}$. Avec $\ln K = \ln\dfrac{\Theta}{1-\Theta} - \ln\dfrac{P}{P°}$, le report dans la droite de Q2.5 montre que l'**ordonnée à l'origine** (extrapolation à $1/T \to 0$) de $\ln P = f(1/T)$ vaut :

$$\ln P\big|_{1/T=0} = \ln P° + \ln\frac{\Theta}{1-\Theta} - \frac{\Delta_{ads}S^{\perp}}{R}$$

Connaissant $\Theta$ (= 0,8) et cette ordonnée à l'origine, on en déduit l'entropie isostérique :

$$\Delta_{ads}S^{\perp} = R\left[\ln P° + \ln\frac{\Theta}{1-\Theta} - \left(\ln P\big|_{1/T=0}\right)\right]$$

### Q2.8
#### Solution
Dans le cas d'une dissociation complète, une molécule de N₂ occupe **deux sites** sous forme de deux atomes adsorbés :

```
N₂ + 2 S  ⇌  2 (S–N)        constante K'
```

### Q2.9
#### Solution
La constante de cet équilibre, avec $a(\text{S–N}) = \Theta$, $a(S) = 1-\Theta$, $a(\text{N}_2) = P/P°$, vaut $K' = \dfrac{\Theta^2}{(1-\Theta)^2\,(P/P°)}$. En prenant la racine, $\sqrt{K'\,P/P°}\,(1-\Theta) = \Theta$, d'où :

$$\boxed{\Theta = \frac{\sqrt{K'\,\dfrac{P}{P°}}}{1 + \sqrt{K'\,\dfrac{P}{P°}}}}$$

### Q2.10
#### Solution
L'adsorption non dissociative (Q2.1) fait intervenir $P/P°$ au premier ordre ; l'adsorption dissociative fait intervenir $\sqrt{P/P°}$. Aux faibles pressions, $\Theta$ croît comme $P$ dans un cas, comme $\sqrt{P}$ dans l'autre : la dépendance de $\Theta$ en fonction de la pression n'est pas la même. On peut donc **distinguer expérimentalement** les deux mécanismes par la forme de l'isotherme (par exemple en portant $\Theta/(1-\Theta)$ en fonction de $P$ : droite dans le cas moléculaire, en fonction de $\sqrt{P}$ : droite dans le cas dissociatif).

## Premier problème — 3. Principe simplifié de la photocatalyse

### Q3.1
#### Solution
Les deux orbitales atomiques 1s des deux atomes d'hydrogène se combinent en une orbitale moléculaire **liante** $\sigma_{1s}$ (basse énergie) et une orbitale **antiliante** $\sigma_{1s}^{*}$ (haute énergie). H₂ possède 2 électrons ; dans l'état fondamental, ils peuplent l'OM liante avec des spins opposés : configuration $(\sigma_{1s})^2$.

```
 E ↑
        ───── σ*₁ₛ        (vacante)
 1s ─────      ───── 1s   (OA des deux atomes H)
        ──↑↓── σ₁ₛ        (2 électrons appariés)
```

### Q3.2
#### Solution
Pour $1 \leqslant p \leqslant n$, l'argument $\dfrac{p\pi}{n+1}$ parcourt l'intervalle $\left]0,\pi\right[$ et $\cos$ y est strictement décroissant, à valeurs dans $]-1,1[$. Comme $\beta < 0$ (intégrale de résonance), $E_p = \alpha + 2\beta\cos\!\left(\dfrac{p\pi}{n+1}\right)$ est compris entre les valeurs obtenues pour $\cos = +1$ et $\cos = -1$ :

$$\alpha + 2\beta \ < \ E_p \ < \ \alpha - 2\beta$$

Les énergies sont donc comprises entre $\alpha + 2\beta$ (niveau le plus bas, le plus liant, $p = 1$) et $\alpha - 2\beta$ (niveau le plus haut, le plus antiliant, $p = n$) ; la largeur de l'intervalle est $4|\beta|$.

### Q3.3
#### Solution
Les $n$ niveaux se répartissent dans l'intervalle fixe de largeur $4|\beta|$. L'écart entre deux niveaux consécutifs,

$$E_{p+1} - E_p = 2\beta\left[\cos\frac{(p+1)\pi}{n+1} - \cos\frac{p\pi}{n+1}\right]$$

tend vers 0 quand $n\to\infty$ (l'argument varie de $\pi/(n+1)\to 0$). Le nombre de niveaux par intervalle d'énergie diverge tandis que leur espacement s'annule : les niveaux discrets deviennent infiniment serrés et forment un **quasi-continuum**, c'est-à-dire une **bande d'énergie**.

### Q3.4
#### Solution
Chaque atome d'hydrogène apporte un électron (1s¹), soit $n$ électrons pour la chaîne. Chaque OM accueille 2 électrons ; à 0 K, les électrons occupent les niveaux les plus bas. Les $n/2$ orbitales de plus basse énergie (moitié inférieure de la bande) sont donc **doublement occupées**, la moitié supérieure est **vide**. La bande est **à demi remplie**, le plus haut niveau occupé se situant au milieu de la bande (vers $E \approx \alpha$).

### Q3.5
#### Solution
La création d'une paire électron-trou nécessite au minimum l'énergie du gap, $E_g = 3{,}2$ eV. L'énergie minimale correspond à la longueur d'onde maximale, $E_g = hc/\lambda_{max}$ :

$$\lambda_{max} = \frac{hc}{E_g} = \frac{6{,}62\times10^{-34}\times 3\times10^{8}}{3{,}2\times 1{,}6\times10^{-19}}$$

$$\boxed{\lambda_{max} \approx 3{,}9\times10^{2}\ \text{nm} \approx 388\ \text{nm}}$$

(domaine proche UV / limite du visible violet, cohérent avec l'emploi du rayonnement UV solaire).

### Q3.6
#### Solution
Si l'électron promu dans la bande de conduction n'est pas piégé (donc non stabilisé), il retombe dans le trou de la bande de valence : on observe la **recombinaison de la paire électron-trou**, avec restitution de l'énergie (sous forme de chaleur ou d'émission lumineuse). Cette recombinaison, en concurrence avec le piégeage, diminue le rendement photocatalytique.

## Premier problème — 4. Cinétique de dégradation

### Q4.1
#### Solution
**Loi de Beer-Lambert** : pour une solution, l'absorbance à une longueur d'onde donnée est

$$A = \log\frac{I_0}{I} = \varepsilon\,\ell\,c$$

où $\varepsilon$ est le coefficient d'absorption molaire (L·mol⁻¹·cm⁻¹), $\ell$ la longueur de la cuve (cm) et $c$ la concentration (mol·L⁻¹). **Conditions de validité** : lumière monochromatique ; solutions diluées ($c \lesssim 10^{-2}$ mol·L⁻¹) ; espèce qui n'interagit pas (pas d'association/dissociation ni de réaction photochimique de l'absorbeur), milieu homogène, transparent et non diffusant ; absence de fluorescence. En présence de plusieurs espèces absorbantes, les absorbances s'ajoutent (additivité).

### Q4.2
#### Solution
Si les produits de dégradation sont incolores (n'absorbent pas à la longueur d'onde de suivi), seule l'espèce AB80 absorbe. D'après Beer-Lambert, $A = \varepsilon\,\ell\,c_{AB80}$ : l'absorbance est **proportionnelle à la concentration** en AB80. Mesurer $A(t)$ revient donc à suivre $c_{AB80}(t)$, et $A/A_0 = c/c_0$ : la spectrophotométrie permet de suivre la cinétique de disparition du colorant.

### Q4.3
#### Solution
La longueur d'onde optimale est celle du **maximum d'absorption** de AB80 (pic de la bande sur la Fig. 4) : $\varepsilon$ y est maximal, donc la sensibilité (variation d'absorbance pour une variation de concentration donnée) est la meilleure, et une petite erreur sur $\lambda$ y affecte peu $A$ (sommet plat). AB80 étant un colorant bleu, ce maximum se situe dans la partie orange-rouge du visible (de l'ordre de 600–630 nm). La valeur précise se lit sur la Fig. 4, non reproduite ici.

### Q4.4
#### Solution
Trois échantillons sont comparés (Fig. 5) : TiO₂ sans lumière, lumière sans TiO₂, lumière avec TiO₂. Seul l'échantillon **lumière + TiO₂** (courbe ▲) montre une décroissance marquée de $C/C_0$. L'échantillon à l'obscurité (avec TiO₂) ne montre qu'une faible baisse initiale, attribuable à l'**adsorption** du colorant sur TiO₂ (puis plateau), et l'échantillon éclairé sans TiO₂ une dégradation négligeable (photolyse directe faible). **Conclusion** : la dégradation efficace exige **à la fois** le rayonnement **et** le catalyseur TiO₂ ; il s'agit bien d'une **photocatalyse** (ni la simple photolyse ni la seule adsorption ne suffisent).

### Q4.5
#### Solution
L'adsorption de AB80 suit un modèle de Langmuir où $C$ remplace $P$ : le taux de recouvrement vaut $\Theta = \dfrac{K\,C/C°}{1 + K\,C/C°}$. L'étape d'oxydation (ordre 1 en AB80 adsorbé, donc en $\Theta$, et ordre 1 en HO•) donne la vitesse de disparition du colorant (loi de Langmuir-Hinshelwood) :

$$v = k\,[\text{HO}^{\bullet}]\,\frac{K\,\dfrac{C}{C°}}{1 + K\,\dfrac{C}{C°}}$$

### Q4.6
#### Solution
La Fig. 6 montre que $\ln(C_0/C)$ est une fonction **affine** du temps : la cinétique est d'**ordre 1** apparent. Pour que la loi de Q4.5 s'y réduise, il faut que le dénominateur soit voisin de 1, c'est-à-dire :

$$K\,\frac{C}{C°} \ll 1$$

La vitesse devient alors $v = \dfrac{k\,[\text{HO}^{\bullet}]\,K}{C°}\,C = k_{app}\,C$, avec la constante de vitesse apparente $k_{app} = \dfrac{k\,[\text{HO}^{\bullet}]\,K}{C°}$. L'intégration donne $\ln(C_0/C) = k_{app}\,t$ : $k_{app}$ est la **pente** de la droite de la Fig. 6. La lecture graphique (environ 2,1 à $t = 60$ min) donne :

$$\boxed{k_{app} \approx 3{,}5\times10^{-2}\ \text{min}^{-1}}$$

(valeur issue d'une lecture de la Fig. 6, non reproduite ; ordre de grandeur $3$–$4\times10^{-2}\ \text{min}^{-1}$).

### Q4.7
#### Solution
Avec $C \approx 10^{-5}$ mol·L⁻¹, $C° = 1$ mol·L⁻¹ et $K \approx 5\times10^{3}$ :

$$K\,\frac{C}{C°} = 5\times10^{3}\times\frac{10^{-5}}{1} = 5\times10^{-2} \ll 1$$

La condition de Q4.6 est bien vérifiée : **l'hypothèse était justifiée**.

## Deuxième problème — 1. Acide de Mosher et détermination de configurations absolues

*Les structures sont données en notation semi-développée ; les représentations spatiales (Cram, Newman) sont décrites, les figures n'étant pas reproduites. L'acide de Mosher 1 est l'acide 3,3,3-trifluoro-2-méthoxy-2-phénylpropanoïque : Ph–C(OCH₃)(CF₃)–COOH, dont le carbone C2 est stéréogène.*

**1.1 — Préparation de l'acide de Mosher énantiomériquement pur**

### Q1.1.1
#### Solution
La 2,2,2-trifluoroacétophénone 2 est Ph–CO–CF₃. L'ion cyanure CN⁻ (nucléophile) s'additionne sur le carbone du carbonyle. **Intermédiaire 3** (non isolé, alcoolate de la cyanhydrine) :

Ph–C(O⁻)(CF₃)–C≡N

**Mécanisme** : addition nucléophile sur le carbonyle. Le doublet de CN⁻ attaque le carbone électrophile de C=O ; le doublet π bascule sur l'oxygène, qui devient un alcoolate (ion alcoolate stabilisé, non protoné dans le milieu, d'où une espèce non isolée directement méthylée). Le carbone portant CF₃ (fortement attracteur) est très électrophile, ce qui facilite l'addition.

### Q1.1.2
#### Solution
CH₃–I **méthyle l'alcoolate** 3 (substitution nucléophile $S_N2$ de l'oxygène sur l'iodométhane) → éther méthylique. **Composé 4** :

Ph–C(OCH₃)(CF₃)–C≡N

### Q1.1.3
#### Solution
Le carbone C2 porte quatre groupes différents (CF₃, OCH₃, C₆H₅, COOH après hydrolyse) : c'est un carbone **asymétrique**, la molécule est **chirale**. Mais elle est obtenue à partir de réactifs achiraux, sans induction : les deux énantiomères se forment en quantités égales. L'acide 1 est donc un **mélange racémique**, qui **ne présente pas d'activité optique** (les pouvoirs rotatoires des deux énantiomères se compensent).

### Q1.1.4
#### Solution
L'acide 1 est un acide carboxylique, d'autant plus fort que le groupe CF₃ voisin est fortement attracteur : $pK_a(1) \approx 3$ (ordre de grandeur d'un acide carboxylique α-halogéné, 3–4). La 1-phényléthylamine est une amine primaire ; son acide conjugué (ammonium) a un $pK_a \approx 10$ (amine aliphatique). La différence d'environ **7 unités** assure une réaction acide-base quasi totale.

### Q1.1.5
#### Solution
Comme $pK_a(1) \approx 3 \ll pK_a(\text{R–NH}_3^+) \approx 10$, l'acide 1 protone l'amine : il se forme des **sels** carboxylate/ammonium. L'amine (R)-(+) étant un seul énantiomère, elle « trie » les deux énantiomères de l'acide :

- **5** (précipité) : ((R)-1-phényléthyl)ammonium⁺ · ((R)-Mosher)carboxylate⁻ ;
- **6** (filtrat) : ((R)-1-phényléthyl)ammonium⁺ · ((S)-Mosher)carboxylate⁻.

(L'acide libéré de 5 a $[\alpha]_D = +65$, donc est l'énantiomère opposé au S obtenu de 6.) Le cation ammonium étant R dans les deux, mais le carboxylate R dans l'un et S dans l'autre, **5 et 6 sont diastéréoisomères** (donc de propriétés physiques différentes, en particulier de solubilité — d'où la précipitation sélective de 5).

### Q1.1.6
#### Solution
La séquence (formation de sels diastéréoisomères avec une base chirale énantiopure, séparation par cristallisation/recristallisation sélective, puis libération de l'acide) est un **dédoublement** (résolution) d'un mélange racémique par formation de diastéréoisomères.

### Q1.1.7
#### Solution
L'isomère dextrogyre ($[\alpha]_D = +65$) est l'énantiomère opposé au S (qui est lévogyre), donc le **(R)**. Ordre de priorité CIP sur C2 : OCH₃ (O) > CF₃ (C lié à F,F,F) > COOH (C lié à O,O,O) > C₆H₅ (C lié à C,C,C).

**Représentation de Cram du (R)** : placer C2 au centre ; le phényle (priorité 4) vers l'arrière (liaison en pointillés) ; dans le plan, OCH₃ puis CF₃ puis COOH disposés de sorte que la séquence OCH₃ → CF₃ → COOH tourne **dans le sens horaire** (configuration R). Par exemple : COOH en liaison pleine vers le haut, CF₃ en liaison normale à droite, OCH₃ en liaison normale à gauche, Ph en arrière.

**1.2 — Propriétés spectroscopiques des dérivés de l'acide de Mosher**

### Q1.2.1
#### Solution
Le (−)-menthol est le 2-isopropyl-5-méthylcyclohexan-1-ol : c'est le **$(1R,2S,5R)$-(−)-menthol**, dont les trois centres stéréogènes ont pour configuration $C_1 = R$, $C_2 = S$ et $C_5 = R$.

### Q1.2.2
#### Solution
SOCl₂ transforme l'acide carboxylique (R)-(+)-1 en **chlorure d'acyle**. Composé 7 :

Ph–C(OCH₃)(CF₃)–COCl

### Q1.2.3
#### Solution
Le chlorure d'acyle 7 réagit avec l'alcool (le (−)-menthol) pour donner l'**ester** (ester de Mosher, MTPA). Composé 8 :

Ph–C(OCH₃)(CF₃)–CO–O–(menthyle)

**Rôle de la triéthylamine** : base non nucléophile qui **capte le chlorure d'hydrogène** HCl libéré lors de l'estérification, déplaçant l'équilibre et évitant la dégradation acide du produit.

### Q1.2.4
#### Solution
Composé 9 : même ester, mais à partir du (S)-(−)-1 :

Ph–C(OCH₃)(CF₃)–CO–O–(menthyle), de configuration S sur le carbone de Mosher.

8 (partie Mosher R) et 9 (partie Mosher S) ne diffèrent que par la configuration du carbone de Mosher, la partie menthyle étant identique : **8 et 9 sont diastéréoisomères**.

### Q1.2.5.a
#### Solution
Le conformère le plus stable du (−)-menthol est la conformation **chaise où les trois substituants (OH, isopropyle et méthyle) sont en position équatoriale** (chaise « tout-équatorial »), qui minimise les interactions 1,3-diaxiales. Compte tenu des configurations ($1R,2S,5R$), cette chaise existe bien et est nettement la plus peuplée.

### Q1.2.5.b
#### Solution
Dans la conformation de plus basse énergie, les atomes C(CF₃), le groupe CO₂ et la liaison C1–H du menthol sont coplanaires (plan de référence). La représentation simplifiée « omet » CO₂ en conservant l'ordre de priorité CIP.

**Projection de Newman selon C1 (menthyle) devant, carbone de Mosher derrière** : l'atome avant (C1 du menthol) porte H, l'oxygène de l'ester et le cycle (vers C2 et C6) ; l'atome arrière (Cα de Mosher) porte CF₃, OCH₃ et C₆H₅. Dans le conformère de plus basse énergie, CF₃ se place en éclipse (ou proche) de la liaison C1–H (plan CF₃–Cα–C1–H). Le phényle est alors dans le plan **orthogonal** à ce plan. Pour 8 (Mosher R) et 9 (Mosher S), le phényle pointe de part et d'autre de ce plan : les deux projections de Newman sont **images l'une de l'autre par rapport au plan CF₃–Cα–C1–H**, le phényle ombrageant l'une des deux moitiés du menthyle dans 8 et l'autre moitié dans 9. (Tracé précis à reproduire au brouillon ; voir limites en revue.)

### Q1.2.6
#### Solution
$\delta_{SR}(H_i) = \delta_S(H_i) - \delta_R(H_i)$ mesure l'effet d'anisotropie du phényle, opposé dans 8 et 9. Une valeur **presque nulle** (ex. H4) signifie que le proton subit le **même** blindage dans les deux diastéréoisomères : il est situé loin du cône du phényle, ou approximativement dans le plan de référence, de sorte que le basculement du phényle d'un côté à l'autre ne change pas son déplacement chimique.

Pour **H3 et H6**, plusieurs valeurs sont observées car les **deux protons portés par un même carbone** (CH₂ en C3 et C6) sont **diastéréotopes** : axial et équatorial, ils n'occupent pas la même position par rapport au cône aromatique et présentent chacun leur propre $\delta_{SR}$.

### Q1.2.7
#### Solution
Le phényle partitionne l'espace en une zone de blindage (+) et une zone de déblindage (−). Comme il bascule d'un côté dans 8 (R) et de l'autre dans 9 (S), les protons d'un même côté du carbinol sont blindés dans l'un des esters et non dans l'autre, ce qui fixe le **signe** de $\delta_{SR}$.

Dans le tableau 2, les protons du côté de l'isopropyle (H7 = −155, H8 = −50, H9 = −60) et H2 (−20), H3 (−10, −15) ont un $\delta_{SR} < 0$ : ils sont **plus blindés dans 9** (S), donc situés du côté vers lequel pointe le phényle dans l'ester S. À l'inverse, H6 (+30, +65) et H10 (+15) ont $\delta_{SR} > 0$ : ils sont **plus blindés dans 8** (R). Le signe de $\delta_{SR}$ indique donc de quel côté du plan de référence se trouve chaque proton, ce qui permet de cartographier la molécule autour du carbinol.

### Q1.2.8
#### Solution
La plus grande valeur en module est $\delta_{SR}(H_7) = -155$ Hz. À 500 MHz :

$$|\delta_{SR}(H_7)| = \frac{155}{500} = 0{,}31\ \text{ppm}$$

H7 est le proton méthine de l'isopropyle. Cette valeur, la plus grande et **négative**, montre que l'isopropyle (et ses méthyles H8, H9 également très négatifs) est fortement blindé dans 9 : le **groupe isopropyle se trouve du côté vers lequel pointe le phényle dans l'ester (S)-9**, c'est-à-dire du même côté du carbinol que les protons à $\delta_{SR}$ négatif.

### Q1.2.9
#### Solution
L'acide (R)-3,3,3-trifluoro-2-phénylpropanoïque, CF₃–CH(Ph)–COOH, diffère de 1 par le remplacement du groupe **OCH₃ par un atome H** sur C2. Cela pose deux problèmes :

1. ce carbone porte désormais un **hydrogène en α du carbonyle**, donc énolisable : le composé peut s'**épimériser/racémiser** (perte de la configuration de référence), ce qui ruinerait l'analyse ;
2. le groupe méthoxy est indispensable pour **fixer la conformation** réactive (plan CF₃–C–CO–O coplanaire à C1–H) qui rend l'effet d'anisotropie du phényle reproductible et interprétable ; sans OCH₃, la conformation n'est plus définie et les signes de $\delta_{SR}$ ne sont plus exploitables.

### Q1.2.10
#### Solution
On applique la méthode de Mosher au centre C13 de l'amphidinolide T1. Modèle : carbinol C13 dessiné avec l'oxygène de l'ester (MTPA) en haut, H en bas, et les deux chaînes à gauche et à droite. La règle $\delta_{SR} = \delta_S - \delta_R$ place les protons à $\delta_{SR} > 0$ du côté blindé dans l'ester R, ceux à $\delta_{SR} < 0$ du côté blindé dans l'ester S.

Tableau 3 : $\delta_{SR}(H_{10}) = +36$, $\delta_{SR}(H_{11}) = +12, +6$ (positifs) ; $\delta_{SR}(H_{14}) = -30$, $\delta_{SR}(H_{15}) = -30, -90$ (négatifs). Les protons du **fragment C9–C12** sont donc d'un côté du plan, ceux du **fragment C14–C16** de l'autre. En plaçant, selon le modèle de Mosher, la chaîne à $\delta_{SR}$ positif (côté C10/C11) et la chaîne à $\delta_{SR}$ négatif (côté C14/C15) de part et d'autre du carbinol, et compte tenu des priorités CIP (O de l'ester prioritaire, H en dernier), on conclut que :

$$\boxed{C_{13} \text{ est de configuration } (R)}$$

(La conclusion repose sur l'ordre de priorité CIP des deux chaînes autour de C13, qui se lit sur la structure de l'amphidinolide T1 ; cette structure n'étant pas reproduite ici, l'attribution R/S est signalée comme dépendante de la figure dans la revue. La méthode — signes de $\delta_{SR}$ → répartition spatiale → configuration — est, elle, certaine.)

## Deuxième problème — 2. Synthèse totale de l'amphidinolide T1

*L'amphidinolide T1 est assemblée à partir de trois synthons A, B et C. Les structures précises des synthons et des intermédiaires reposent sur des figures non reproduites : les transformations, mécanismes et fonctions sont donnés ; les formules développées exactes sont signalées en revue lorsqu'elles dépendent du dessin.*

**2.1 — Préparation du synthon A** (à partir de 12, l'ester de Roche HO–CH₂–CH(CH₃)–CO–OCH₃)

### Q2.1.1
#### Solution
TsCl (chlorure de tosyle) en présence de Et₃N **tosyle l'alcool primaire** de 12. Composé 13 :

TsO–CH₂–CH(CH₃)–CO–OCH₃  (tosylate)

**Mécanisme** : l'oxygène de l'alcool attaque l'atome de soufre électrophile de TsCl (addition puis élimination du chlorure sur le soufre) ; Et₃N capte le HCl formé. Il se crée une liaison O–S, transformant l'hydroxyle (mauvais groupe partant) en tosylate (excellent groupe partant), sans toucher à la configuration du carbone.

### Q2.1.2
#### Solution
DIBAl-H (1 équivalent, à basse température) **réduit l'ester méthylique en aldéhyde** (la réduction s'arrête à l'intermédiaire tétraédrique, hydrolysé par H₃O⁺). IR 1740 cm⁻¹ (C=O d'aldéhyde) et singulet RMN vers 10 ppm (CHO) confirment l'aldéhyde. Composé 14 :

TsO–CH₂–CH(CH₃)–CHO

### Q2.1.3
#### Solution
Le réactif de Grignard (bromure d'allylmagnésium, CH₂=CH–CH₂–MgBr) s'additionne sur l'aldéhyde ; après hydrolyse acide, on obtient un **alcool secondaire** avec un **nouveau carbone stéréogène** (de configuration S). Composé 15 :

TsO–CH₂–CH(CH₃)–CH(OH)–CH₂–CH=CH₂

**Mécanisme** : addition nucléophile du carbanion allylique sur le carbone du carbonyle (le C=O bascule en alcoolate), puis protonation par H₃O⁺.

**Ce n'est pas le seul produit** : l'addition sur l'aldéhyde prochiral crée un centre dont la configuration est mal contrôlée → il se forme aussi le **diastéréoisomère** (nouveau carbinol de configuration R), les deux alcools diastéréoisomères étant obtenus en mélange (l'autre centre, déjà présent, étant fixe).

### Q2.1.4
#### Solution
KCN réalise une **substitution nucléophile $S_N2$** sur le tosylate (CN⁻ remplace OTs). Composé 16 :

N≡C–CH₂–CH(CH₃)–CH(OH)–CH₂–CH=CH₂

### Q2.1.5
#### Solution
La fonction nitrile de 16 est réduite en **aldéhyde** : OHC–CH₂–CH(CH₃)–CH(OH)–CH₂–CH=CH₂. En milieu acide, l'hydroxyle secondaire s'additionne de façon **intramoléculaire** sur cet aldéhyde, formant un cycle à cinq chaînons. Structure proposée pour 17 : un **hémiacétal cyclique** (lactol) de type 2-hydroxytétrahydrofurane, portant un méthyle et une chaîne allylique (–CH₂–CH=CH₂) sur le cycle.

**Mécanisme de cyclisation** : protonation de l'oxygène de l'aldéhyde (activation électrophile), addition nucléophile intramoléculaire de l'hydroxyle sur le carbone du carbonyle, puis déprotonation de l'oxonium → l'hémiacétal cyclique. **Fonction formée** : **hémiacétal** (lactol).

**2.2 — Préparation du synthon B** (aldolisation d'Evans à partir de 18, N-acyloxazolidinone propionylée Xp–CO–CH₂–CH₃)

### Q2.2.1.a
#### Solution
Le bore de Bu₂BOTf ne possède que **six électrons de valence** (lacune électronique, orbitale 2p vacante) : il peut accepter un doublet, c'est un **acide de Lewis**. Le groupe triflate (OTf⁻), excellent groupe partant très électroattracteur, renforce le caractère électrophile du bore.

### Q2.2.1.b
#### Solution
La déprotonation en α du carbonyle de 18 (sur le CH₂ du propionyle) engendre un **énolate de bore**. Deux géométries sont possibles selon la position relative du méthyle et de l'oxygène énolique : l'énolate **Z** (OBL₂ et CH₃ du même côté de la double liaison C=C) et l'énolate **E**.

### Q2.2.1.c
#### Solution
Les deux énolates ne diffèrent que par la géométrie de leur double liaison C=C : ce sont des **stéréoisomères Z/E** (isomères de configuration, diastéréoisomères).

### Q2.2.2
#### Solution
La formation de 19 est une **aldolisation** : l'énolate de bore s'additionne sur la méthacroléine via un **état de transition cyclique à six centres** (modèle de Zimmerman-Traxler, chaise), le bore pontant l'oxygène de l'énolate et celui de l'aldéhyde. Après rupture de la liaison B–O à l'hydrolyse, on obtient l'aldol 19 :

Xp–CO–CH(CH₃)–CH(OH)–C(CH₃)=CH₂

### Q2.2.3.a
#### Solution
État de transition en chaise : un cycle à six atomes B–O(énolate)–C(α)=... –C(carbonyle)–O–B. On place les substituants de la **méthacroléine** : le groupe C(CH₃)=CH₂ (reste de l'aldéhyde) en position **équatoriale** (moins encombrée, plus stable), l'hydrogène de l'aldéhyde en axial. C'est cette position équatoriale du substituant de l'aldéhyde qui est justifiée (minimisation des interactions 1,3-diaxiales dans la chaise).

### Q2.2.3.b
#### Solution
Pour chaque énolate, l'état de transition chaise de plus basse énergie place le méthyle de l'énolate de façon à minimiser les tensions :

- **énolate Z** → aldol **syn** (CH₃ et OH du même côté dans la projection) ;
- **énolate E** → aldol **anti**.

(L'approche de l'aldéhyde par la face dictée par l'auxiliaire d'Evans fixe par ailleurs la configuration absolue ; seule la diastéréosélectivité syn/anti est demandée ici.)

### Q2.2.3.c
#### Solution
L'analyse de 19 montre CH₃ et OH en position relative **syn**. D'après la corrélation Zimmerman-Traxler (Q2.2.3.b), un aldol syn provient de l'**énolate Z** : l'étape de déprotonation a donc formé l'**énolate Z**.

### Q2.2.4
#### Solution
NaH déprotone l'hydroxyle de 19 (formation d'un alcoolate), qui réalise ensuite une **$S_N2$** sur MOMCl (CH₃–O–CH₂–Cl) : l'oxygène est protégé en **éther de méthoxyméthyle (MOM)**. Composé 20 :

Xp–CO–CH(CH₃)–CH(OMOM)–C(CH₃)=CH₂

**Mécanisme** : déprotonation de O–H par l'hydrure (dégagement de H₂), puis substitution nucléophile de l'alcoolate sur le carbone de MOMCl portant le chlore (groupe partant).

### Q2.2.5
#### Solution
LiBH₄ **réduit la liaison acyle–oxazolidinone** (clivage réducteur de l'imide) en libérant l'auxiliaire et un **alcool primaire** (bande IR large vers 3600 cm⁻¹ = O–H). Composé 21 :

HO–CH₂–CH(CH₃)–CH(OMOM)–C(CH₃)=CH₂

### Q2.2.6
#### Solution
Pour passer de 21 au synthon B, on peut :

1. **protéger l'alcool primaire en éther silylé** (TBSCl avec Et₃N ou imidazole, dans CH₂Cl₂) ;
2. **ozonolyser** l'alcène 1,1-disubstitué terminal (O₃ dans CH₂Cl₂, puis traitement réducteur par Me₂S) pour transformer C(CH₃)=CH₂ en fonction carbonylée (méthylcétone).

(Ces conditions correspondent aux étapes 2 et 3 du schéma. La structure complète de B — portant deux groupes OTBS, un SO₂Ph et un Cl — fait intervenir d'autres étapes non détaillées ; voir revue.)

**2.3 — Préparation du synthon C** (à partir de 22, N-acyloxazolidinone propionylée X'p–CO–CH₂–CH₃)

### Q2.3.1.a
#### Solution
Le LDA (diisopropylamidure de lithium) est la base conjuguée de la diisopropylamine, de $pK_a \approx 36$. L'hydrogène en α du carbonyle de l'imide 22 a un $pK_a$ de l'ordre de 20–25. Comme $pK_a(\text{iPr}_2\text{NH}) \approx 36 \gg pK_a(\text{substrat}) \approx 20$–25, la déprotonation est **quasi totale**. Le LDA est en outre **encombré et non nucléophile**, ce qui évite l'attaque sur le carbonyle : il déprotone sans s'additionner.

### Q2.3.1.b
#### Solution
Le cation Li⁺ se **chélate** aux deux oxygènes O1 (carbonyle de l'énolate) et O2 (carbonyle de l'oxazolidinone) : cette chélation rigidifie l'énolate dans une géométrie définie et masque une face de l'énolate (celle du côté du groupe benzyle/phényle de l'auxiliaire). Le bromure d'allyle approche donc **préférentiellement par la face opposée, la moins encombrée**, d'où une alkylation diastéréosélective.

### Q2.3.1.c
#### Solution
Compte tenu de la structure du synthon C, 23 résulte de l'α-allylation de 22 :

X'p–CO–CH(CH₃)–CH₂–CH=CH₂

(nouveau carbone stéréogène en α, de configuration contrôlée par l'auxiliaire).

### Q2.3.1.d
#### Solution
L'intermédiaire majoritaire est l'**énolate de lithium chélaté de géométrie Z** (les deux oxygènes O1 et O2 maintenus du même côté par le lithium), géométrie qui impose l'approche faciale sélective de la Q2.3.1.b.

### Q2.3.2
#### Solution
LiOH/H₂O **hydrolyse la liaison acyle–oxazolidinone** (saponification de l'imide) en libérant l'acide carboxylique et l'auxiliaire. IR 1708 cm⁻¹ (C=O d'acide), 3081 cm⁻¹ (O–H d'acide / =C–H) et pic RMN élargi à 11,3 ppm (COOH) confirment l'acide. Composé 24 :

HOOC–CH(CH₃)–CH₂–CH=CH₂  (acide 2-méthylpent-4-énoïque)

### Q2.3.3
#### Solution
La formation d'un dérivé d'urée (motif –NH–C(=O)–NH–) est caractéristique de l'emploi d'un **carbodiimide** (EDCI) comme agent de couplage : l'acide 24 est activé par EDCI (formation d'une O-acylisourée) puis attaqué par le partenaire hydroxylé/aminé, le carbodiimide se transformant en urée. Il s'agit donc d'une **estérification (ou amidation) par couplage au carbodiimide**. 25 est le produit de couplage de l'acide 24 (via EDCI) avec le partenaire alcool/amine (fragment porteur du groupe t-BuO), c'est-à-dire l'**ester** (ou amide) correspondant.

**2.4 — Fin de la synthèse** (à partir de 26)

### Q2.4.1
#### Solution
La métathèse crée une nouvelle double liaison C=C : 27a et 27b ne diffèrent que par la **géométrie de cette double liaison** (Z et E) — ce sont des **diastéréoisomères (isomères géométriques Z/E)**, d'où le rapport 6 : 1.

**Méthode analytique pour les différencier** : la **RMN ¹H**, par la constante de couplage des protons éthyléniques ($J_{trans} \approx 12$–18 Hz pour l'isomère E, $J_{cis} \approx 6$–12 Hz pour l'isomère Z), ou par effet nOe entre les protons vinyliques.

### Q2.4.2
#### Solution
H₂ sur Pd/C **hydrogène la double liaison** C=C formée par métathèse. Composé 28 : le macrocycle **saturé** correspondant (la double liaison Z ou E est réduite). **Il n'est pas nécessaire de séparer 27a et 27b** car l'hydrogénation **efface** la double liaison, source de la distinction Z/E : les deux isomères conduisent au **même produit saturé** 28.

### Q2.4.3
#### Solution
Ph₃P=CH₂ est un **ylure de phosphore** : la transformation de 28 en 29 est une **oléfination de Wittig** (méthylénation). L'ylure convertit une fonction **carbonyle** (cétone) de 28 en **alcène terminal** (=CH₂, méthylidène exocyclique). 29 porte donc, à la place du C=O, un groupe C=CH₂.

### Q2.4.4
#### Solution
Pour obtenir l'amphidinolide T1 à partir de 29, il reste à **déprotéger** les fonctions masquées :

- cliver les éthers silylés **OTBS** (par exemple par le fluorure de tétrabutylammonium, TBAF, dans le THF) ;
- cliver l'éther **MOM** (hydrolyse en milieu acide doux, par exemple HCl dilué ou un acide de Lewis) pour libérer l'hydroxyle (dont celui de C13).

On régénère ainsi les groupes hydroxyle du produit naturel. (Les conditions exactes et l'ordre des déprotections dépendent de la stabilité des autres fonctions ; une séquence TBAF puis hydrolyse acide ménagée est proposée.)

## Bilan

**Premier problème.**

- **Distillation TiCl₄/SiCl₄** (1.1–1.7) : SiCl₄ est le plus volatil ($T_{eb} = 57\ \text{°C}$). Constantes des équilibres physiques $K_i = y_i(P/P°)/x_i$, loi de van't Hoff $\ln K_i = \frac{\Delta_{vap}H°_i}{R}(1/T_{eb,i} - 1/T)$ (avec $K_i(T_{eb,i}) = 1$). Diagramme binaire : lecture directe (début d'ébullition 108 °C, fin 132 °C) et théorème des moments (à 115 °C : $n_{vap} \approx 11{,}4$ mol, $n_{liq} \approx 88{,}6$ mol). Colonne à reflux : droite opératoire $y_{A1} = (x_{A2}\rho + x_{AD})/(\rho+1)$, reflux total $y \to x$ du plateau supérieur. Avec deux plateaux et $\rho = 1$, le bouilleur reste à $x_{Ti} \approx 0{,}84 \approx$ initial : **TiCl₄ non purifié**.
- **Surface spécifique** (2.1–2.10) : isotherme de Langmuir $\Theta = \frac{KP/P°}{1+KP/P°}$, linéarisation $1/N_{ads}$ vs $1/P$ (ordonnée $1/N_{tot}$), d'où $\Sigma \approx 12\ \text{m}^2\cdot\text{g}^{-1}$. Thermodynamique isostérique : pente de $\ln P$ vs $1/T$ = $\Delta_{ads}H^{\perp}/R$, soit $\Delta_{ads}H^{\perp} \approx -14\ \text{kJ}\cdot\text{mol}^{-1}$ (physisorption) ; entropie par l'ordonnée à l'origine. Adsorption dissociative : $\Theta$ en $\sqrt{P}$ au lieu de $P$.
- **Théorie des bandes** (3.1–3.6) : OM de H₂ $(\sigma_{1s})^2$ ; chaîne de Hückel, énergies entre $\alpha+2\beta$ et $\alpha-2\beta$, quasi-continuum quand $n\to\infty$, bande demi-remplie à 0 K ; gap 3,2 eV → $\lambda_{max} \approx 388$ nm ; sinon recombinaison électron-trou.
- **Cinétique** (4.1–4.7) : Beer-Lambert $A = \varepsilon\ell c$ ; suivi à $\lambda_{max}$ ; photocatalyse avérée (lumière + TiO₂) ; loi de Langmuir-Hinshelwood $v = k[\text{HO}^{\bullet}]\frac{KC/C°}{1+KC/C°}$, réduite à l'ordre 1 si $KC/C° \ll 1$ ($= 0{,}05$ ici, hypothèse justifiée), $k_{app} \approx 3{,}5\times10^{-2}\ \text{min}^{-1}$.

**Deuxième problème.**

- **Acide de Mosher** (1.1) : addition de CN⁻ sur Ph–CO–CF₃, O-méthylation, hydrolyse du nitrile → acide racémique (chiral mais sans activité optique) ; **dédoublement** par sels diastéréoisomères avec la (R)-1-phényléthylamine ; dextrogyre = (R).
- **Méthode de Mosher** (1.2) : (−)-menthol $(1R,2S,5R)$ ; estérification via le chlorure d'acyle (Et₃N capte HCl) ; esters 8/9 diastéréoisomères ; le **signe de $\delta_{SR}$** cartographie les protons autour du carbinol via l'anisotropie du phényle ($|\delta_{SR}(H_7)| = 0{,}31$ ppm, isopropyle localisé) ; OCH₃ indispensable (pas d'H α énolisable, conformation fixée) ; conclusion sur C13 de l'amphidinolide T1 par le modèle.
- **Synthèse totale** (2.1–2.4) : tosylation, réduction DIBAl-H en aldéhyde, Grignard allylique (nouveau centre, mélange de diastéréoisomères), $S_N2$ au cyanure, hémiacétal cyclique ; aldolisation d'Evans (énolate de bore Z → aldol syn, Zimmerman-Traxler), protection MOM, clivage réducteur de l'auxiliaire (LiBH₄) ; alkylation d'Evans (énolate chélaté Z), hydrolyse de l'imide, couplage au carbodiimide (EDCI, urée) ; métathèse cyclisante (Z/E, RMN), hydrogénation (confluence des deux isomères), Wittig (méthylénation), déprotections finales (TBAF, acide).

**Limites** (détaillées en revue) : toutes les figures (diagramme binaire, colonne Fig. 1, structures organiques, spectres Fig. 4–6, cône aromatique Fig. 7, projections de Newman, structure de l'amphidinolide T1 et des synthons) sont non reproduites. Les méthodes et réponses déductibles du texte sont données ; les lectures graphiques ($x_{A1}$, $x_{A,b}$ par interpolation du tableau 1 ; $k_{app}$ sur la Fig. 6) et les attributions reposant sur un dessin (configuration de C13, structures exactes des synthons B et C) sont signalées.
