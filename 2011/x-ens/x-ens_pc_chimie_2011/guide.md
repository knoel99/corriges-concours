# X-ENS PC — Chimie 2011 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |

## Présentation du sujet

Composition de chimie du concours commun X-ENS (École polytechnique, Écoles normales supérieures, ESPCI), filière PC, session 2011 (épreuve XEULC, durée 4 h, **calculatrices interdites**). Deux problèmes totalement indépendants, qu'on peut aborder dans l'ordre que l'on veut.

**Découpage et notions mobilisées.**

- **Premier problème — Le dioxyde de titane et la photocatalyse** (chimie physique, 41 questions) :
  - *Section 1 — Obtention de TiO₂ pur* : purification de TiCl₄ par distillation fractionnée du binaire **idéal** TiCl₄/SiCl₄. Équilibres physiques et activités, loi de van't Hoff, lecture d'un diagramme binaire isobare, théorème des moments, fonctionnement d'une colonne à reflux (droite opératoire).
  - *Section 2 — Surface spécifique* : adsorption de N₂ sur TiO₂, **isotherme de Langmuir**, linéarisation, thermodynamique isostérique (enthalpie et entropie d'adsorption), adsorption dissociative.
  - *Section 3 — Principe de la photocatalyse* : orbitales moléculaires de H₂, **méthode de Hückel** sur une chaîne linéaire d'atomes, passage à la **théorie des bandes**, semi-conducteur à gap, longueur d'onde seuil.
  - *Section 4 — Cinétique de dégradation* : spectrophotométrie (loi de Beer-Lambert), suivi cinétique, mécanisme de **Langmuir-Hinshelwood** et dégénérescence d'ordre.
- **Deuxième problème — Utilisation de l'acide de Mosher** (chimie organique, 43 questions) : préparation et **dédoublement** de l'acide de Mosher, détermination de **configurations absolues par RMN ¹H** (méthode de Mosher sur le (−)-menthol puis l'amphidinolide T1), enfin **synthèse totale** de l'amphidinolide T1 (aldolisation et alkylation d'Evans, protection de fonctions, métathèse cyclisante, oléfination de Wittig).

**Difficulté et gestion du temps.** Épreuve longue (84 questions), de difficulté classique pour le concours, à mener **sans calculatrice** : soigner les applications numériques « à la main » (puissances de dix, logarithmes approchés). Les deux problèmes étant indépendants, privilégier d'abord les parties les plus rentables en points : thermodynamique de la distillation (1.1–1.7), Langmuir (2.1–2.3), bandes (3.1–3.5), cinétique (4.1–4.7) côté physico-chimie ; préparation et dédoublement de l'acide de Mosher (1.1.1–1.1.6) et stéréochimie du menthol (1.2.1–1.2.4) côté organique. Les questions de mécanisme et de structure demandent de la rigueur de dessin au brouillon.

**Questions abordables à ne pas manquer** : 1.1–1.3 (cours), 1.7 (lecture de diagramme), 2.1–2.3 (Langmuir), 3.1–3.5 (cours), 4.1–4.2 (Beer-Lambert), 4.7 (A.N. immédiate) ; 1.1.3 (chiralité/racémique), 1.1.6 (dédoublement), 1.2.1 (CIP du menthol), 2.1.1–2.1.2 et 2.4.3 (réactions nommées).

**Limite de la source** : l'énoncé a été extrait sans reconnaissance des figures. Les documents graphiques — diagramme binaire, colonne (Fig. 1), structures organiques, spectres (Fig. 4), courbes cinétiques (Fig. 5 et 6), cône aromatique (Fig. 7), projections de Newman, structure de l'amphidinolide T1 et des synthons — ne sont pas lisibles. La méthode et la réponse déductibles du texte sont données, les structures en notation semi-développée, les lectures graphiques signalées. Aucune donnée n'est inventée ; les limites sont reprises dans la revue.

## Premier problème — 1. Obtention de TiO₂ pur

Cette section enchaîne la thermodynamique des équilibres liquide-vapeur d'un mélange **idéal** (Q1.1–Q1.6), la lecture d'un diagramme binaire isobare (Q1.7), puis le fonctionnement d'une colonne à distiller à reflux (Q1.8–Q1.15). **Rappel de cours** : dans un mélange liquide idéal, l'activité d'un constituant liquide vaut sa fraction molaire $a_i(\ell) = x_i$ ; pour un gaz parfait, $a_i(g) = p_i/P° = y_i P/P°$ (loi de Dalton). La relation de van't Hoff $\frac{\mathrm d\ln K}{\mathrm dT} = \frac{\Delta_r H°}{RT^2}$ gouverne la variation de la constante d'un équilibre avec la température.

### Q1.1
> [!INDICATION]
> Mélange idéal ⇒ pas d'azéotrope : le diagramme isobare est un simple « fuseau ». Repérer les deux points des corps purs sur l'axe des températures (57 °C et 136,5 °C) et placer les domaines monophasés liquide (bas) et vapeur (haut).

#### Solution
Le mélange étant idéal (pas d'azéotrope), le diagramme isobare sous P° est un **fuseau** simple. En abscisse la fraction molaire en SiCl₄ (de 0 = TiCl₄ pur à 1 = SiCl₄ pur), en ordonnée la température.

- La **courbe d'ébullition** (liquidus, points $x_{Si}$) est la frontière inférieure ; sous elle, système **monophasé liquide**.
- La **courbe de rosée** (vaporus, points $y_{Si}$) est la frontière supérieure ; au-dessus, système **monophasé vapeur**.
- Entre les deux, domaine **diphasé** liquide + vapeur.

Les courbes se rejoignent aux deux corps purs : $(x = 0,\ 136{,}5\ \text{°C})$ et $(x = 1,\ 57\ \text{°C})$. À $T$ fixée dans le fuseau, la vapeur est plus riche en SiCl₄ que le liquide ($y_{Si} > x_{Si}$) : la courbe de rosée est à droite de la courbe d'ébullition.

> [!METHODE]
> Sur un diagramme binaire isobare, le liquide est **en bas** (basse température) et la vapeur **en haut** : on chauffe un liquide jusqu'à la courbe d'ébullition, puis on traverse le fuseau jusqu'à la courbe de rosée.

### Q1.2
> [!INDICATION]
> « Plus volatil » = bout le plus bas / donne la vapeur la plus riche en lui-même.

#### Solution
Le composé le plus volatil est **SiCl₄** (ébullition à 57 °C < 136,5 °C). Le tableau le confirme : à toute température, $y_{Si} > x_{Si}$.

### Q1.3
> [!INDICATION]
> Écrire l'équilibre de changement d'état $i(\ell) = i(g)$ et sa constante comme rapport d'activités (produit sur réactif). Remplacer ensuite chaque activité par son expression (gaz parfait / mélange liquide idéal).

#### Solution
Pour chaque constituant, $i(\ell) = i(g)$ de constante $K_i = \dfrac{a_i(g)}{a_i(\ell)}$. Avec $a_i(g) = y_i P/P°$ et $a_i(\ell) = x_i$ :

$$K_{Ti} = \frac{y_{Ti}\,P/P°}{x_{Ti}}$$

$$K_{Si} = \frac{y_{Si}\,P/P°}{x_{Si}}$$

> [!METHODE]
> Pour un équilibre physique en mélange idéal : activité du liquide = fraction molaire $x_i$ ; activité du gaz parfait = pression partielle réduite $y_i P/P°$ (loi de Dalton). La constante $K_i(T)$ ne dépend que de la température : c'est elle qui relie ensuite $x_i$, $y_i$, $T$ et $P$.

### Q1.4
> [!INDICATION]
> Appliquer van't Hoff à chaque équilibre de vaporisation. La constante d'intégration se fixe grâce à une condition connue : à la température d'ébullition du **corps pur** sous P°, le constituant pur ($x_i = 1$) est en équilibre avec sa vapeur à la pression P°.

> [!INDICATION]
> Montrer d'abord que $K_i(T_{eb,i}) = 1$, donc $\ln K_i(T_{eb,i}) = 0$, puis intégrer $\mathrm d\ln K_i = \frac{\Delta_{vap}H°_i}{RT^2}\mathrm dT$.

#### Solution
Van't Hoff : $\dfrac{\mathrm d\ln K_i}{\mathrm dT} = \dfrac{\Delta_{vap}H°_i}{RT^2}$, $\Delta_{vap}H°_i$ constante. Pour le corps pur à $T_{eb,i}$ sous P°, $p_i = P°$ et $x_i = 1$, donc $K_i(T_{eb,i}) = 1$ et $\ln K_i(T_{eb,i}) = 0$. L'intégration de $T_{eb,i}$ à $T$ donne :

$$\ln K_i = \frac{\Delta_{vap}H°_i}{R}\left(\frac{1}{T_{eb,i}} - \frac{1}{T}\right)$$

relation écrite pour $i = Ti$ comme pour $i = Si$.

> [!PIEGE]
> Ne pas oublier la condition à la limite : sans elle, l'intégration laisse une constante indéterminée. C'est l'ébullition du corps pur sous P° qui fixe $K_i(T_{eb,i}) = 1$.

### Q1.5
> [!INDICATION]
> Isoler $y_i/x_i$ dans la constante de Q1.3, puis prendre le logarithme et injecter l'expression de $\ln K_i$ de Q1.4.

#### Solution
$\dfrac{y_i}{x_i} = K_i\dfrac{P°}{P}$, donc $\ln\dfrac{y_i}{x_i} = \ln K_i + \ln\dfrac{P°}{P}$ :

$$\ln\frac{y_{Ti}}{x_{Ti}} = \frac{\Delta_{vap}H°_{TiCl_4}}{R}\left(\frac{1}{T_{eb,Ti}} - \frac{1}{T}\right) + \ln\frac{P°}{P}$$

$$\ln\frac{y_{Si}}{x_{Si}} = \frac{\Delta_{vap}H°_{SiCl_4}}{R}\left(\frac{1}{T_{eb,Si}} - \frac{1}{T}\right) + \ln\frac{P°}{P}$$

### Q1.6
> [!INDICATION]
> Deux inconnues $x_{Ti}$ et $y_{Ti}$ : il faut deux équations supplémentaires. Utiliser $x_{Ti} + x_{Si} = 1$ et $y_{Ti} + y_{Si} = 1$, avec $y_i = K_i(P°/P)x_i$.

#### Solution
On pose $K_i = \exp\!\left[\dfrac{\Delta_{vap}H°_i}{R}\!\left(\dfrac{1}{T_{eb,i}} - \dfrac{1}{T}\right)\right]$. Avec $y_i = K_i(P°/P)x_i$ et les deux normalisations, $(P°/P)[K_{Ti}x_{Ti} + K_{Si}(1-x_{Ti})] = 1$ donne :

$$x_{Ti} = \frac{P/P° - K_{Si}}{K_{Ti} - K_{Si}}$$

et, en reportant dans $y_{Ti} = K_{Ti}(P°/P)x_{Ti}$ :

$$y_{Ti} = \frac{K_{Ti}}{K_{Ti} - K_{Si}}\left(1 - K_{Si}\,\frac{P°}{P}\right)$$

> [!PIEGE]
> Deux normalisations distinctes, à ne pas oublier : $x_{Ti} + x_{Si} = 1$ (phase liquide) et $y_{Ti} + y_{Si} = 1$ (phase vapeur). Il en faut les deux, en plus des deux constantes, pour fermer le système à quatre inconnues ($x_{Ti}, x_{Si}, y_{Ti}, y_{Si}$).

### Q1.7.1
> [!INDICATION]
> Comparer 20 °C aux deux températures d'ébullition.

#### Solution
À 20 °C sous P°, on est sous les deux ébullitions (57 et 136,5 °C) : le mélange est **entièrement liquide**.

### Q1.7.2
> [!INDICATION]
> La composition globale ($x_{Si} = 0{,}15$) ne change pas tant qu'on n'a pas vaporisé. Le début d'ébullition se lit sur la courbe d'ébullition à cette abscisse ; la première bulle se lit en face, sur la courbe de rosée.

#### Solution
$x_{Si} = 15/100 = 0{,}15$. Début d'ébullition à l'intersection avec la courbe d'ébullition, soit (tableau 1) **$\theta = 108\ \text{°C}$**. Première bulle, sur la courbe de rosée à 108 °C :

$$y_{Si} = 0{,}65$$

soit $y_{Ti} = 0{,}35$.

### Q1.7.3
> [!INDICATION]
> À 115 °C, lire directement $x_{Si}$ (liquide) et $y_{Si}$ (vapeur) dans le tableau, puis appliquer le théorème des moments (ou bilan de matière sur SiCl₄) pour les quantités.

#### Solution
À 115 °C : liquide $x_{Si} = 0{,}10$, vapeur $y_{Si} = 0{,}54$ ; global $z_{Si} = 0{,}15$, total $n = 100$ mol. Fraction vaporisée :

$$\frac{n_{vap}}{n} = \frac{z_{Si} - x_{Si}}{y_{Si} - x_{Si}} = \frac{0{,}05}{0{,}44} = 0{,}114$$

$$\boxed{n_{vap} \approx 11{,}4\ \text{mol}}$$

$$\boxed{n_{liq} \approx 88{,}6\ \text{mol}}$$

(vapeur $y_{Si} = 0{,}54$, liquide $x_{Si} = 0{,}10$).

> [!METHODE]
> Théorème des moments (règle du levier) : la fraction d'une phase est proportionnelle au segment opposé. La fraction vaporisée vaut (composition globale − composition liquide)/(composition vapeur − composition liquide).

### Q1.7.4
> [!INDICATION]
> Fin de vaporisation : il ne reste qu'une goutte de liquide, et la vapeur a repris la composition globale. Lire la rosée à $y_{Si} = 0{,}15$.

#### Solution
La vaporisation s'achève quand $y_{Si} = z_{Si} = 0{,}15$ sur la courbe de rosée, soit **$\theta_{fin} = 132\ \text{°C}$** (la dernière goutte de liquide a $x_{Si} = 0{,}02$).

### Q1.8
> [!INDICATION]
> « Totalement condensée » : au condenseur, vapeur et liquide formé ont la même composition. Le distillat et le reflux ont donc la composition de la vapeur de tête. En déduire $y_{A2}$, puis lire $x_{A2}$ et $T_2$ sur le diagramme.

#### Solution
A = SiCl₄, B = TiCl₄. Condensation totale ⇒ $y_{A2} = x_{AD} = 0{,}98$. Le liquide du plateau 2 et $T_2$ se lisent sur le tableau ($y_{Si} = 0{,}98$) :

$$\boxed{x_{A2} = 0{,}76}$$

$$\boxed{T_2 = 65\ \text{°C} = 338\ \text{K}}$$

### Q1.9
> [!INDICATION]
> Bilan global sur l'enveloppe entourant la tête : la vapeur montante se partage, après condensation, entre reflux et distillat.

#### Solution
$$\mathrm dn_v = \mathrm dn_l + \mathrm dn_D$$

### Q1.10
> [!INDICATION]
> Même enveloppe, mais bilan **sur le constituant A** : vapeur entrante ($y_{A1}$), liquide redescendant ($x_{A2}$), distillat ($x_{AD}$). C'est la droite opératoire de la colonne.

#### Solution
$$y_{A1}\,(\mathrm dn_l + \mathrm dn_D) = x_{A2}\,\mathrm dn_l + x_{AD}\,\mathrm dn_D$$

### Q1.11
> [!INDICATION]
> Diviser par $\mathrm dn_D$ et faire apparaître le taux de reflux $\mathrm dn_l/\mathrm dn_D$.

#### Solution
$$y_{A1} = \frac{x_{A2}\,\dfrac{\mathrm dn_l}{\mathrm dn_D} + x_{AD}}{\dfrac{\mathrm dn_l}{\mathrm dn_D} + 1}$$

### Q1.12
> [!INDICATION]
> Faire tendre le taux de reflux vers l'infini : quel terme domine ?

#### Solution
$$\boxed{y_{A1} \to x_{A2} = 0{,}76}$$

À reflux total, la vapeur issue d'un plateau a la composition du liquide du plateau supérieur.

> [!METHODE]
> Le reflux total est la situation idéale (séparation maximale par plateau) mais sans production de distillat : c'est la limite théorique de la colonne.

### Q1.13
> [!INDICATION]
> Poser $\mathrm dn_l/\mathrm dn_D = 1$ dans Q1.11 pour $y_{A1}$. Pour $x_{A1}$, lire sur la courbe d'ébullition le liquide en équilibre avec la vapeur $y_{Si} = y_{A1}$ (interpolation dans le tableau).

#### Solution
$$y_{A1} = \frac{x_{A2} + x_{AD}}{2} = \frac{0{,}76 + 0{,}98}{2} = 0{,}87$$

Liquide en équilibre ($y_{Si} = 0{,}87$), par interpolation (entre $x_{Si} = 0{,}33$ pour $y = 0{,}86$ et $x_{Si} = 0{,}54$ pour $y = 0{,}94$) :

$$\boxed{y_{A1} = 0{,}87}$$

$$\boxed{x_{A1} \approx 0{,}35}$$

### Q1.14
> [!INDICATION]
> La droite opératoire est la même entre le bouilleur et le plateau 1 : relier $y_{A,b}$ (vapeur du bouilleur) à $x_{A1}$ (liquide redescendant du plateau 1), avec le même taux de reflux. Puis lire $x_{A,b}$ en équilibre.

#### Solution
$$y_{A,b} = \frac{x_{A1} + x_{AD}}{2} = \frac{0{,}35 + 0{,}98}{2} \approx 0{,}67$$

Liquide du bouilleur en équilibre ($y_{Si} = 0{,}67$), par interpolation (entre $x_{Si} = 0{,}15$ pour $y = 0{,}65$ et $x_{Si} = 0{,}22$ pour $y = 0{,}76$) :

$$\boxed{y_{A,b} \approx 0{,}67}$$

$$\boxed{x_{A,b} \approx 0{,}16}$$

### Q1.15
> [!INDICATION]
> Comparer la composition en TiCl₄ du bouilleur à celle du mélange de départ.

#### Solution
Bouilleur : $x_{A,b} \approx 0{,}16$ en SiCl₄, soit $x_{Ti} \approx 0{,}84$ ; initial $x_{Ti} = 0{,}85$. **Non**, le TiCl₄ du bouilleur n'est pas plus pur que le mélange de départ : la colonne (2 plateaux, $\rho = 1$) enrichit la tête en SiCl₄ (distillat à 98 %) mais ne purifie pas le pied. Il faudrait plus de plateaux et/ou un reflux plus élevé.

> [!JURY]
> La conclusion doit être quantitative (comparer 0,84 à 0,85) et non une impression : c'est la faible variation de la composition du bouilleur qui prouve l'absence de purification de TiCl₄.

#### Compléments de cours — Partie 1 (équilibres liquide-vapeur et distillation)

**Activités et équilibre physique.** Pour un changement d'état $i(\ell) = i(g)$, la constante thermodynamique est $K_i(T) = a_i(g)/a_i(\ell)$, fonction de la seule température. Dans un mélange **idéal**, $a_i(\ell) = x_i$ (loi de Raoult sous-jacente) et, pour un gaz parfait, $a_i(g) = p_i/P° = y_i P/P°$. La condition d'ébullition d'un **corps pur** sous P° ($p_i = P°$, $x_i = 1$) impose $K_i(T_{eb,i}) = 1$ : elle sert de condition initiale pour intégrer van't Hoff.

**Loi de van't Hoff.** $\dfrac{\mathrm d\ln K}{\mathrm dT} = \dfrac{\Delta_r H°}{RT^2}$ ; pour une vaporisation ($\Delta_{vap}H° > 0$), $K$ croît avec $T$. Intégrée à $\Delta H°$ constante entre $T_{eb,i}$ et $T$, elle donne la dépendance de la pression de vapeur (relation de type Clausius-Clapeyron).

**Diagramme binaire isobare.** Deux courbes : ébullition (liquidus, donne $x$) en bas, rosée (vaporus, donne $y$) en haut ; entre elles, deux phases. Lecture : horizontale (isotherme) coupe les deux courbes aux compositions des phases en équilibre. **Théorème des moments** (règle du levier) : $n_{vap}/n_{liq} = (z - x)/(y - z)$, et la fraction vaporisée $= (z - x)/(y - x)$.

**Colonne à distiller à reflux.** Sur chaque plateau, l'équilibre liquide-vapeur est atteint. Au condenseur à condensation totale, distillat et reflux ont la composition de la vapeur de tête. Le bilan de matière (global et par constituant) sur une enveloppe donne la **droite opératoire** $y_n = \dfrac{\rho\,x_{n+1} + x_D}{\rho + 1}$ où $\rho = \mathrm dn_l/\mathrm dn_D$ est le taux de reflux. À reflux total ($\rho \to \infty$), $y_n \to x_{n+1}$ : séparation maximale par plateau. La combinaison « équilibre sur chaque plateau + droite opératoire » est la base de la méthode de McCabe-Thiele.

## Premier problème — 2. Détermination de la surface spécifique du matériau

Modèle d'adsorption de Langmuir (un site par molécule, monocouche, pas d'interaction). **Rappel de cours** : l'isotherme de Langmuir relie le taux de recouvrement $\Theta$ à la pression ; sa linéarisation donne accès au nombre de sites, et donc à la surface. La thermodynamique isostérique (à $\Theta$ fixé) applique van't Hoff à la constante d'adsorption.

### Q2.1
> [!INDICATION]
> Écrire la constante de l'équilibre N₂ + S = S–N₂ avec les activités indiquées (sites occupés $\Theta$, libres $1-\Theta$, gaz $P/P°$), puis isoler $\Theta$.

#### Solution
$$K = \frac{\Theta}{(1-\Theta)\,\dfrac{P}{P°}}$$

$$\boxed{\Theta = \frac{K\,\dfrac{P}{P°}}{1 + K\,\dfrac{P}{P°}}}$$

> [!PIEGE]
> L'activité d'un site n'est pas une pression : on prend $a(\text{S–N}_2) = \Theta$ et $a(S) = 1-\Theta$ (fractions de sites, sans dimension). Seul le gaz garde $a(\text{N}_2) = P/P°$.

### Q2.2
> [!INDICATION]
> Relier la quantité adsorbée au recouvrement : $N_{ads} = \Theta N_{tot}$. Prendre l'inverse pour faire apparaître une fonction affine de $1/P$.

#### Solution
$$\frac{1}{N_{ads}} = \frac{P°}{N_{tot}\,K}\cdot\frac{1}{P} + \frac{1}{N_{tot}}$$

$$\text{ordonnée à l'origine} = \frac{1}{N_{tot}}$$

$$\text{pente} = \frac{P°}{N_{tot}\,K}$$

> [!METHODE]
> « Linéariser une isotherme » : on choisit les variables ($1/N_{ads}$ vs $1/P$) qui rendent la relation affine, afin d'exploiter pente et ordonnée à l'origine.

### Q2.3
> [!INDICATION]
> L'ordonnée à l'origine donne $N_{tot}$. Chaque site occupe une aire $\sigma$ : la surface totale est $N_{tot} N_A \sigma$ ; diviser par la masse pour la surface spécifique.

#### Solution
$N_{tot} = 1/2000 = 5{,}0\times10^{-4}$ mol. Puis :

$$\Sigma = \frac{N_{tot}\,N_A\,\sigma}{m} = \frac{5{,}0\times10^{-4}\times 6{,}02\times10^{23}\times 1{,}6\times10^{-19}}{4{,}0}$$

$$\boxed{\Sigma \approx 12\ \text{m}^2\cdot\text{g}^{-1}}$$

### Q2.4
> [!INDICATION]
> Comparer les deux ordres de grandeur (560 contre ~12). Que traduit une grande surface spécifique sur la texture du solide, et pourquoi est-ce favorable à une catalyse de surface ?

#### Solution
Le gel de silice ($560\ \text{m}^2\cdot\text{g}^{-1}$) est près de **50 fois** plus développé que la poudre de TiO₂ ($\approx 12$) : solide bien plus **divisé et poreux**, offrant beaucoup plus de sites par gramme (d'où son emploi comme desséchant). La photocatalyse étant une catalyse hétérogène, une grande surface spécifique est favorable : diviser davantage le TiO₂ (nanoparticules) augmenterait son activité.

### Q2.5
> [!INDICATION]
> À $\Theta$ fixé, l'isotherme impose $K\,P/P° = \text{cste}$. Dériver $\ln K + \ln(P/P°) = \text{cste}$ et utiliser van't Hoff. Passer ensuite à la variable $1/T$.

#### Solution
À $\Theta$ fixé, $K\,P/P° = \Theta/(1-\Theta) = \text{cste}$, donc $\ln K = \text{cste} - \ln P$. Avec van't Hoff :

$$\frac{\mathrm d\ln P}{\mathrm d(1/T)} = \frac{\Delta_{ads}H^{\perp}}{R}$$

Le tracé de $\ln P$ en fonction de $1/T$ (à $\Theta$ fixé) est une droite de pente $\Delta_{ads}H^{\perp}/R$ : il donne $\Delta_{ads}H^{\perp}$.

### Q2.6
> [!INDICATION]
> Pente $= \Delta_{ads}H^{\perp}/R$. Multiplier par $R$. Discuter signe (sens d'évolution de $\Theta$ avec $T$) et ordre de grandeur (physisorption ou chimisorption ?).

#### Solution
$$\Delta_{ads}H^{\perp} = R\times(-1{,}7\times10^{3}) = 8{,}31\times(-1{,}7\times10^{3})$$

$$\boxed{\Delta_{ads}H^{\perp} \approx -14\ \text{kJ}\cdot\text{mol}^{-1}}$$

Enthalpie **négative** : adsorption **exothermique** (cohérent, $\Theta$ diminue si $T$ augmente). Faible valeur absolue ($\sim 14\ \text{kJ}\cdot\text{mol}^{-1}$, échelle van der Waals) : il s'agit d'une **physisorption**.

> [!PIEGE]
> Une enthalpie d'adsorption de quelques kJ·mol⁻¹ signe une physisorption ; la chimisorption (liaisons chimiques) met en jeu plusieurs dizaines à centaines de kJ·mol⁻¹.

### Q2.7
> [!INDICATION]
> Intégrer van't Hoff fait apparaître $\Delta_{ads}S^{\perp}/R$ dans la constante d'intégration. Relier cette constante à l'**ordonnée à l'origine** de la droite $\ln P = f(1/T)$, $\Theta$ étant connu.

#### Solution
$\ln K = -\dfrac{\Delta_{ads}H^{\perp}}{RT} + \dfrac{\Delta_{ads}S^{\perp}}{R}$, et $\ln K = \ln\dfrac{\Theta}{1-\Theta} - \ln\dfrac{P}{P°}$. L'ordonnée à l'origine de $\ln P = f(1/T)$ vaut :

$$\ln P\big|_{1/T=0} = \ln P° + \ln\frac{\Theta}{1-\Theta} - \frac{\Delta_{ads}S^{\perp}}{R}$$

Connaissant $\Theta = 0{,}8$ et cette ordonnée à l'origine, on en déduit $\Delta_{ads}S^{\perp}$.

### Q2.8
> [!INDICATION]
> Dissociation complète : la molécule de N₂ se coupe en deux atomes, chacun sur un site. Combien de sites consommés par molécule ?

#### Solution
```
N₂ + 2 S  ⇌  2 (S–N)        constante K'
```

### Q2.9
> [!INDICATION]
> Écrire K' avec les activités : deux espèces adsorbées (chacune $\Theta$), deux sites libres (chacun $1-\Theta$), gaz $P/P°$. Puis isoler $\Theta$ (passer par la racine).

#### Solution
$K' = \dfrac{\Theta^2}{(1-\Theta)^2\,(P/P°)}$, d'où $\sqrt{K'\,P/P°}\,(1-\Theta) = \Theta$ :

$$\boxed{\Theta = \frac{\sqrt{K'\,\dfrac{P}{P°}}}{1 + \sqrt{K'\,\dfrac{P}{P°}}}}$$

> [!METHODE]
> Adsorption dissociative : si une molécule occupe $n$ sites, l'exposant de la pression dans l'isotherme est $1/n$. Ici $n = 2$ (deux atomes N), d'où la racine carrée. On retrouve ce $1/n$ dans la loi de vitesse quand l'espèce dissociée est réactive.

### Q2.10
> [!INDICATION]
> Comparer la dépendance de $\Theta$ en pression : puissance 1 (Q2.1) contre puissance 1/2 (Q2.9). Quelle conséquence expérimentale ?

#### Solution
L'adsorption non dissociative fait intervenir $P/P°$, la dissociative $\sqrt{P/P°}$. La dépendance de $\Theta$ à la pression n'est donc pas la même (aux faibles pressions, $\Theta \propto P$ dans un cas, $\propto \sqrt{P}$ dans l'autre) : on peut **distinguer expérimentalement** les deux mécanismes par la forme de l'isotherme (linéarisation différente : $\Theta/(1-\Theta)$ en fonction de $P$ ou de $\sqrt{P}$).

#### Compléments de cours — Partie 2 (adsorption de Langmuir)

**Isotherme de Langmuir.** Hypothèses : sites équivalents, une molécule par site, monocouche, pas d'interaction latérale. L'équilibre $G + S = G\text{–}S$ de constante $K$ donne $\Theta = \dfrac{K P/P°}{1 + K P/P°}$. À basse pression $\Theta \approx K P/P°$ (linéaire) ; à haute pression $\Theta \to 1$ (saturation, monocouche complète).

**Détermination d'une surface spécifique.** La quantité adsorbée $N_{ads} = \Theta N_{tot}$ ; la linéarisation $1/N_{ads}$ vs $1/P$ donne $N_{tot}$ (ordonnée à l'origine $1/N_{tot}$) et $K$ (pente). La surface spécifique vaut $\Sigma = N_{tot} N_A \sigma / m$, où $\sigma$ est l'encombrement d'une molécule (méthode analogue à la mesure B.E.T.).

**Thermodynamique isostérique.** À $\Theta$ fixé, $K P/P°$ est constant ; la pression d'équilibre dépend de $T$ via van't Hoff. Le tracé $\ln P$ vs $1/T$ (isostère) a pour pente $\Delta_{ads}H^{\perp}/R$ (enthalpie isostérique) et son ordonnée à l'origine donne $\Delta_{ads}S^{\perp}$. L'adsorption est exothermique ($\Delta_{ads}H^{\perp} < 0$) : physisorption (quelques kJ·mol⁻¹, van der Waals) ou chimisorption (dizaines à centaines de kJ·mol⁻¹).

**Adsorption dissociative.** Si la molécule se dissocie en adsorbant ($A_2 + 2S = 2\,A\text{–}S$), l'isotherme fait intervenir $\sqrt{K P/P°}$ : $\Theta = \dfrac{\sqrt{K P/P°}}{1 + \sqrt{K P/P°}}$. La dépendance en $\sqrt P$ (au lieu de $P$) distingue ce mécanisme.

## Premier problème — 3. Principe simplifié de la photocatalyse

De la molécule H₂ à la bande d'énergie d'un solide, via la méthode de Hückel. **Rappel de cours** : deux OA se combinent en une OM liante (basse énergie) et une antiliante (haute énergie) ; dans une chaîne de $n$ atomes, les $n$ OM forment, pour $n$ grand, une bande quasi continue. Un semi-conducteur a une bande de valence pleine et une bande de conduction vide séparées par un gap $E_g$.

### Q3.1
> [!INDICATION]
> Deux OA 1s → une OM liante σ et une OM antiliante σ*. Placer les 2 électrons de H₂ selon le principe de stabilité (plus basse énergie, Pauli).

#### Solution
Les deux OA 1s se combinent en $\sigma_{1s}$ (liante, basse) et $\sigma_{1s}^{*}$ (antiliante, haute). Les 2 électrons de H₂ peuplent l'OM liante (spins opposés) : configuration $(\sigma_{1s})^2$.

```
 E ↑
        ───── σ*₁ₛ        (vacante)
 1s ─────      ───── 1s   (OA des deux atomes H)
        ──↑↓── σ₁ₛ        (2 électrons appariés)
```

### Q3.2
> [!INDICATION]
> Étudier les variations de $\cos(p\pi/(n+1))$ pour $p$ de 1 à $n$ : l'argument reste dans $]0,\pi[$ où le cosinus est monotone et borné. Ne pas oublier le signe de $\beta$.

#### Solution
Pour $1 \leqslant p \leqslant n$, $\dfrac{p\pi}{n+1} \in \,]0,\pi[$ où $\cos$ décroît de presque $+1$ à presque $-1$. Avec $\beta < 0$ :

$$\alpha + 2\beta \ < \ E_p \ < \ \alpha - 2\beta$$

Bornes : $\alpha + 2\beta$ (niveau le plus bas, liant, $p=1$) et $\alpha - 2\beta$ (le plus haut, antiliant, $p=n$) ; largeur $4|\beta|$.

### Q3.3
> [!INDICATION]
> Évaluer l'écart entre deux niveaux consécutifs quand $n\to\infty$ : que devient-il, et combien de niveaux pour une largeur fixe ?

#### Solution
$$E_{p+1} - E_p = 2\beta\left[\cos\frac{(p+1)\pi}{n+1} - \cos\frac{p\pi}{n+1}\right] \xrightarrow[n\to\infty]{} 0$$

Les $n$ niveaux se serrent dans un intervalle fixe de largeur $4|\beta|$ : leur espacement s'annule, le nombre de niveaux par intervalle d'énergie diverge → **quasi-continuum** = **bande d'énergie**.

### Q3.4
> [!INDICATION]
> Compter les électrons (1 par atome H) et les répartir, à 0 K, du bas vers le haut, 2 par OM.

#### Solution
$n$ atomes → $n$ électrons ; 2 par OM. À 0 K, les $n/2$ OM basses sont pleines (moitié inférieure de la bande), la moitié supérieure vide : la bande est **à demi remplie**, le plus haut niveau occupé au milieu de la bande ($E \approx \alpha$).

> [!METHODE]
> Le plus haut niveau occupé à 0 K est le **niveau de Fermi**. Bande partiellement remplie (Fermi dans la bande) → caractère **métallique** ; bande pleine surmontée d'un gap → **isolant** (grand gap) ou **semi-conducteur** (petit gap, comme ici TiO₂ avec $E_g = 3{,}2$ eV).

### Q3.5
> [!INDICATION]
> Longueur d'onde maximale ⇔ énergie minimale ⇔ énergie du gap. Convertir le gap en joules (via l'eV) et appliquer $E = hc/\lambda$.

#### Solution
$$\lambda_{max} = \frac{hc}{E_g} = \frac{6{,}62\times10^{-34}\times 3\times10^{8}}{3{,}2\times 1{,}6\times10^{-19}}$$

$$\boxed{\lambda_{max} \approx 3{,}9\times10^{2}\ \text{nm} \approx 388\ \text{nm}}$$

(proche UV / limite violette, cohérent avec l'emploi du rayonnement UV).

> [!METHODE]
> Pour un seuil énergétique : $\lambda_{seuil} = hc/E_g$. Mémoriser $hc \approx 1{,}24\ \text{eV}\cdot\mu\text{m}$ : $\lambda_{max} = 1{,}24/3{,}2 \approx 0{,}39\ \mu\text{m}$ (contrôle sans calculatrice).

### Q3.6
> [!INDICATION]
> Si l'électron n'est pas piégé (donc stabilisé), que fait-il de l'énergie en retombant vers le trou ?

#### Solution
Faute de piégeage, l'électron de la bande de conduction retombe dans le trou de la bande de valence : **recombinaison de la paire électron-trou** (restitution d'énergie en chaleur ou lumière). En concurrence avec le piégeage, elle abaisse le rendement photocatalytique.

#### Compléments de cours — Partie 3 (OM, Hückel, bandes)

**Diagramme d'OM diatomique.** Deux OA de même énergie se combinent en une OM liante (stabilisée) et une antiliante (déstabilisée). Remplissage par ordre d'énergie croissante (Pauli, Hund) : pour H₂, $(\sigma_{1s})^2$, ordre de liaison 1.

**Méthode de Hückel sur une chaîne.** Pour $n$ atomes alignés, $E_p = \alpha + 2\beta\cos\dfrac{p\pi}{n+1}$ ($1\leqslant p\leqslant n$), $\alpha$ énergie de l'OA, $\beta < 0$ intégrale de résonance. Les énergies s'étalent sur $[\alpha+2\beta,\ \alpha-2\beta]$ (largeur $4|\beta|$).

**Passage aux bandes.** Quand $n\to\infty$, les niveaux deviennent infiniment serrés : bande quasi continue. Remplissage à 0 K selon le nombre d'électrons apportés : bande demi-remplie (métal) ou pleine (isolant/semi-conducteur). Un **semi-conducteur** a une bande de valence pleine et une bande de conduction vide séparées par un gap $E_g$ ; un photon d'énergie $\geqslant E_g$ ($\lambda \leqslant hc/E_g$) crée une paire électron-trou, qui peut se recombiner si elle n'est pas piégée.

## Premier problème — 4. Cinétique de dégradation

Spectrophotométrie et mécanisme de Langmuir-Hinshelwood. **Rappel de cours** : loi de Beer-Lambert $A = \varepsilon \ell c$ (additive, sous conditions) ; une cinétique d'ordre 1 se reconnaît à la linéarité de $\ln(C_0/C)$ en fonction du temps.

### Q4.1
> [!INDICATION]
> Donner l'expression $A = \varepsilon \ell c$ (avec $A = \log(I_0/I)$) puis lister les conditions (monochromaticité, dilution, pas d'interaction ni de réaction de l'absorbeur, milieu homogène).

#### Solution
$$A = \log\frac{I_0}{I} = \varepsilon\,\ell\,c$$

**Conditions** : lumière monochromatique ; solutions diluées ($c \lesssim 10^{-2}$ mol·L⁻¹) ; espèce absorbante qui n'interagit pas (ni association/dissociation, ni réaction photochimique), milieu homogène, transparent, non diffusant ; pas de fluorescence. Les absorbances de plusieurs espèces s'additionnent.

> [!JURY]
> Énoncer la loi sans ses conditions de validité est une faute classique : on attend l'expression **et** les hypothèses (monochromaticité, dilution, non-interaction de l'absorbeur). C'est précisément la dilution qui justifiera, en Q4.7, la dégénérescence d'ordre.

### Q4.2
> [!INDICATION]
> Produits incolores ⇒ un seul absorbeur. Qu'implique Beer-Lambert sur le lien entre $A$ et la concentration en AB80 ?

#### Solution
Seul AB80 absorbe : $A = \varepsilon\ell\,c_{AB80}$, donc $A \propto c_{AB80}$ et $A/A_0 = c/c_0$. Suivre $A(t)$ suit $c_{AB80}(t)$ : la cinétique est accessible par spectrophotométrie.

### Q4.3
> [!INDICATION]
> Où la sensibilité est-elle maximale sur un spectre d'absorption, et pourquoi y est-on aussi peu sensible à une petite erreur sur $\lambda$ ?

#### Solution
La longueur d'onde du **maximum d'absorption** de AB80 (pic de la Fig. 4) : $\varepsilon$ maximal → meilleure sensibilité, et sommet « plat » → faible erreur sur $A$. AB80 étant bleu, ce maximum est dans l'orange-rouge (ordre de 600–630 nm) ; valeur exacte lue sur la Fig. 4, non reproduite.

### Q4.4
> [!INDICATION]
> Comparer les trois expériences : qu'apporte la lumière seule ? TiO₂ seul (obscurité) ? les deux ensemble ? Conclure sur ce qui est réellement nécessaire.

#### Solution
Seul **lumière + TiO₂** (courbe ▲) dégrade fortement. À l'obscurité (avec TiO₂), faible baisse initiale = **adsorption** puis plateau ; lumière sans TiO₂ = photolyse négligeable. **Conclusion** : la dégradation efficace exige à la fois le rayonnement **et** le catalyseur → il s'agit bien d'une **photocatalyse**.

### Q4.5
> [!INDICATION]
> Transposer l'isotherme de Langmuir (Q2.1) en remplaçant $P$ par $C$ : le recouvrement $\Theta$ donne la quantité de colorant adsorbé. La vitesse d'oxydation est d'ordre 1 en AB80 adsorbé et en HO•.

#### Solution
$\Theta = \dfrac{K C/C°}{1 + K C/C°}$ ; l'oxydation (ordre 1 en $\Theta$ et en HO•) donne (Langmuir-Hinshelwood) :

$$v = k\,[\text{HO}^{\bullet}]\,\frac{K\,\dfrac{C}{C°}}{1 + K\,\dfrac{C}{C°}}$$

### Q4.6
> [!INDICATION]
> La Fig. 6 ($\ln(C_0/C)$ affine en $t$) impose un ordre 1. Quelle simplification du dénominateur de Q4.5 redonne une loi d'ordre 1 ? Identifier alors $k_{app}$ et le lire comme la pente.

#### Solution
$\ln(C_0/C)$ affine ⇒ ordre 1 apparent. Il faut $K\,C/C° \ll 1$ (dénominateur ≈ 1) ; alors $v = \dfrac{k[\text{HO}^{\bullet}]K}{C°}\,C = k_{app}\,C$, soit $\ln(C_0/C) = k_{app}\,t$ et $k_{app}$ = pente de la Fig. 6 :

$$\boxed{k_{app} \approx 3{,}5\times10^{-2}\ \text{min}^{-1}}$$

(lecture graphique de la Fig. 6, non reproduite ; ordre de grandeur $3$–$4\times10^{-2}\ \text{min}^{-1}$).

### Q4.7
> [!INDICATION]
> Évaluer numériquement $K\,C/C°$ avec les valeurs données et comparer à 1.

#### Solution
$$K\,\frac{C}{C°} = 5\times10^{3}\times\frac{10^{-5}}{1} = 5\times10^{-2} \ll 1$$

La condition de Q4.6 est vérifiée : **l'hypothèse était justifiée**.

> [!METHODE]
> La « dégénérescence d'ordre » (ici pseudo-ordre 1) consiste à simplifier une loi de vitesse complexe sous une condition de concentration, puis à vérifier a posteriori que la condition est satisfaite.

#### Compléments de cours — Partie 4 (spectrophotométrie et cinétique)

**Loi de Beer-Lambert.** $A = \log(I_0/I) = \varepsilon \ell c$, additive sur les espèces. Valable en lumière monochromatique, solution diluée, sans interaction ni réaction de l'absorbeur. On suit au $\lambda_{max}$ (sensibilité maximale). Si un seul composé absorbe, $A \propto c$ : la spectrophotométrie est une sonde directe de concentration.

**Cinétique formelle.** Ordre 1 : $-\mathrm dC/\mathrm dt = k_{app}C$ ⇒ $\ln(C_0/C) = k_{app}t$ (droite). La pente donne $k_{app}$, en unité inverse du temps.

**Langmuir-Hinshelwood.** Pour une réaction catalysée en surface précédée d'une adsorption de Langmuir : $v = k\,\dfrac{K C/C°}{1 + K C/C°}$ (à oxydant constant). Deux limites : fort recouvrement ($K C/C° \gg 1$, ordre 0) ; faible recouvrement ($K C/C° \ll 1$, ordre 1 avec $k_{app} = kK/C°$). On vérifie a posteriori l'hypothèse ($KC/C° = 0{,}05 \ll 1$ ici).

## Deuxième problème — 1. Acide de Mosher et détermination de configurations absolues

Préparation et dédoublement de l'acide de Mosher (1.1), puis son usage en RMN pour déterminer des configurations absolues (1.2). **Rappel de cours** : une molécule à un seul carbone asymétrique est chirale ; une synthèse achirale en donne un racémique, optiquement inactif. Le dédoublement sépare les énantiomères via des sels (ou dérivés) **diastéréoisomères**, séparables car de propriétés physiques différentes. Priorités CIP : comparer les atomes directement liés, puis les suivants par ordre décroissant.

*Acide de Mosher 1 = acide 3,3,3-trifluoro-2-méthoxy-2-phénylpropanoïque : Ph–C(OCH₃)(CF₃)–COOH (C2 stéréogène). Structures en notation semi-développée ; représentations spatiales décrites (figures non reproduites).*

**1.1 — Préparation de l'acide de Mosher énantiomériquement pur**

### Q1.1.1
> [!INDICATION]
> CN⁻ est un bon nucléophile : sur quel site de Ph–CO–CF₃ s'additionne-t-il ? L'intermédiaire non isolé, immédiatement méthylé à l'étape suivante, est probablement l'alcoolate (et non l'alcool protoné).

#### Solution
**3** (alcoolate de cyanhydrine) : Ph–C(O⁻)(CF₃)–C≡N. **Mécanisme** : addition nucléophile du doublet de CN⁻ sur le carbone du carbonyle (très électrophile à cause de CF₃), le doublet π basculant sur l'oxygène qui devient alcoolate.

### Q1.1.2
> [!INDICATION]
> CH₃I méthyle un nucléophile : lequel, dans 3 ? Quel type de substitution ?

#### Solution
CH₃I méthyle l'alcoolate ($S_N2$ de l'oxygène). **4** : Ph–C(OCH₃)(CF₃)–C≡N.

### Q1.1.3
> [!INDICATION]
> Distinguer deux choses : la molécule est-elle chirale ? est-elle obtenue optiquement active ? Penser à la nature achirale des réactifs.

#### Solution
C2 porte 4 groupes différents ⇒ molécule **chirale**. Mais synthèse achirale ⇒ **racémique** (50/50) ⇒ **pas d'activité optique** (les rotations se compensent).

> [!PIEGE]
> Chiral ≠ optiquement actif. Un racémique est fait de molécules chirales mais ne dévie pas la lumière polarisée.

### Q1.1.4
> [!INDICATION]
> 1 est un acide carboxylique (penser à l'effet attracteur de CF₃) ; pour l'amine, le $pK_a$ pertinent est celui de son acide conjugué (ammonium).

#### Solution
$pK_a(1) \approx 3$ (acide carboxylique α-trifluoré, 3–4) ; $pK_a(\text{R–NH}_3^+) \approx 10$ (amine aliphatique). Écart d'environ 7 unités.

### Q1.1.5
> [!INDICATION]
> Avec un tel écart de $pK_a$, la réaction acide-base est totale : quel type de composé (sel) se forme ? L'amine étant un seul énantiomère, comparer les deux sels obtenus avec les deux énantiomères de l'acide.

#### Solution
Réaction acide-base quasi totale ⇒ **sels** carboxylate/ammonium. L'amine (R) « trie » :

- **5** (précipité) : ammonium (R) · carboxylate (R) ;
- **6** (filtrat) : ammonium (R) · carboxylate (S).

L'ammonium étant R dans les deux, le carboxylate R ou S : **5 et 6 sont diastéréoisomères** (propriétés, dont solubilité, différentes → précipitation sélective de 5).

### Q1.1.6
> [!INDICATION]
> Comment nomme-t-on la séparation d'un racémique par passage par des diastéréoisomères séparables ?

#### Solution
C'est un **dédoublement** (résolution) de racémique par formation de sels diastéréoisomères avec une base chirale énantiopure, puis cristallisation sélective et libération de l'acide.

### Q1.1.7
> [!INDICATION]
> Dextrogyre = (+) : c'est l'énantiomère opposé au S (lévogyre) → le R. Établir l'ordre CIP sur C2, placer la priorité la plus faible en arrière et vérifier le sens horaire.

#### Solution
Dextrogyre = **(R)**. CIP sur C2 : OCH₃ > CF₃ > COOH > C₆H₅. **Cram du (R)** : phényle (priorité 4) en arrière (pointillés) ; dans le plan, OCH₃ → CF₃ → COOH en sens **horaire**. Par exemple COOH vers le haut, CF₃ à droite, OCH₃ à gauche, Ph en arrière.

> [!METHODE]
> CIP sur C2 de Mosher : CF₃ (voisins F,F,F) l'emporte sur COOH (O,O,O) car F > O ; COOH (O,O,O) l'emporte sur Ph (C,C,C). Seul OCH₃ (O direct) dépasse CF₃.

**1.2 — Propriétés spectroscopiques des dérivés de l'acide de Mosher**

### Q1.2.1
> [!INDICATION]
> Le (−)-menthol est un stéréoisomère naturel bien précis du 2-isopropyl-5-méthylcyclohexanol. Donner les configurations de ses trois centres (C1 porteur de OH, C2 porteur de l'isopropyle, C5 porteur du méthyle).

#### Solution
C'est le **$(1R,2S,5R)$-(−)-menthol** : $C_1 = R$, $C_2 = S$, $C_5 = R$.

### Q1.2.2
> [!INDICATION]
> SOCl₂ sur un acide carboxylique : quelle fonction obtient-on ?

#### Solution
**Chlorure d'acyle** 7 : Ph–C(OCH₃)(CF₃)–COCl.

### Q1.2.3
> [!INDICATION]
> Chlorure d'acyle + alcool (le menthol) → ? Et Et₃N sert à neutraliser quoi ?

#### Solution
**Ester** 8 : Ph–C(OCH₃)(CF₃)–CO–O–(menthyle). **Et₃N** = base non nucléophile qui **capte le HCl** libéré (déplace l'estérification).

### Q1.2.4
> [!INDICATION]
> 9 est le même ester à partir du (S)-Mosher et du même menthol : comparer 8 et 9 (un seul centre change).

#### Solution
**9** : Ph–C(OCH₃)(CF₃)–CO–O–(menthyle) de partie Mosher S. 8 (Mosher R) et 9 (Mosher S), partie menthyle identique ⇒ **diastéréoisomères**.

### Q1.2.5.a
> [!INDICATION]
> Chaise la plus stable d'un cyclohexane trisubstitué : chercher la conformation qui place le maximum de gros substituants en équatorial.

#### Solution
Chaise **tout-équatorial** (OH, isopropyle et méthyle équatoriaux), qui minimise les interactions 1,3-diaxiales ; les configurations $(1R,2S,5R)$ la rendent accessible et très majoritaire.

### Q1.2.5.b
> [!INDICATION]
> Utiliser la représentation simplifiée (CO₂ omis) et le fait que CF₃, CO₂ et C1–H sont coplanaires. En projection de Newman (C1 devant), placer H, O et le cycle à l'avant ; CF₃, OCH₃, Ph à l'arrière. Le phényle est orthogonal au plan de référence et bascule d'un côté pour 8, de l'autre pour 9.

#### Solution
Avant (C1 menthyle) : H, O (ester), cycle (C2, C6). Arrière (Cα Mosher) : CF₃, OCH₃, C₆H₅. CF₃ (quasi) éclipse C1–H (plan CF₃–Cα–C1–H). Le phényle, orthogonal à ce plan, pointe d'un côté dans **8** (R) et de l'autre dans **9** (S) : les deux projections sont **symétriques** par rapport au plan de référence, le phényle ombrageant une moitié du menthyle dans 8 et l'autre dans 9. (Tracé précis au brouillon ; limite signalée en revue.)

### Q1.2.6
> [!INDICATION]
> $\delta_{SR} = \delta_S - \delta_R$ mesure l'écart d'anisotropie du phényle entre 9 et 8. Qu'implique une valeur quasi nulle sur la position du proton ? Pourquoi H3 et H6 (des CH₂) ont-ils deux valeurs ?

#### Solution
$\delta_{SR} \approx 0$ : le proton subit le **même** blindage dans 8 et 9 (loin du cône, ou dans le plan de référence). **H3 et H6** : les deux H d'un même CH₂ sont **diastéréotopes** (axial/équatorial), chacun avec son propre $\delta_{SR}$.

### Q1.2.7
> [!INDICATION]
> Le phényle crée une zone de blindage (+) et une de déblindage (−), et il bascule d'un côté dans 8, de l'autre dans 9. Relier le signe de $\delta_{SR}$ au côté du carbinol où se trouve chaque proton.

#### Solution
Le phényle blinde une moitié de la molécule dans 8 (R), l'autre dans 9 (S). Protons à $\delta_{SR} < 0$ (H7 = −155, H8 = −50, H9 = −60, H2 = −20, H3) : plus blindés dans **9**, côté vers lequel pointe le phényle dans l'ester S. Protons à $\delta_{SR} > 0$ (H6 = +30/+65, H10 = +15) : plus blindés dans **8** (R). Le signe cartographie la position de chaque proton autour du carbinol.

### Q1.2.8
> [!INDICATION]
> Convertir la plus grande valeur (en Hz) en ppm via la fréquence de l'appareil (500 MHz). H7 est le méthine de l'isopropyle : que dit son fort $\delta_{SR}$ négatif sur la position de l'isopropyle ?

#### Solution
$$|\delta_{SR}(H_7)| = \frac{155}{500} = 0{,}31\ \text{ppm}$$

H7 (méthine isopropyle) a le plus fort $\delta_{SR}$, négatif : l'isopropyle (avec H8, H9 également très négatifs) est fortement blindé dans 9, donc **du côté vers lequel pointe le phényle dans l'ester (S)-9** (même côté du carbinol que les protons à $\delta_{SR}$ négatif).

### Q1.2.9
> [!INDICATION]
> Comparer la structure proposée (CF₃–CH(Ph)–COOH) à celle de 1 : qu'a-t-on perdu en remplaçant OCH₃ par H ? Penser à l'énolisation d'un H en α du carbonyle et au rôle conformationnel du méthoxy.

#### Solution
Remplacer OCH₃ par H crée un **H en α du carbonyle, énolisable** (risque de **racémisation**) ; de plus, le méthoxy est indispensable pour **fixer la conformation réactive** (plan CF₃–C–CO coplanaire à C1–H) qui rend l'anisotropie du phényle reproductible. Sans OCH₃, les signes de $\delta_{SR}$ ne sont plus interprétables.

### Q1.2.10
> [!INDICATION]
> Même méthode que pour le menthol : le signe de $\delta_{SR}$ classe les protons de part et d'autre du carbinol C13. Placer le fragment à $\delta_{SR} > 0$ (C10/C11) d'un côté, celui à $\delta_{SR} < 0$ (C14/C15) de l'autre, puis conclure via les priorités CIP autour de C13.

#### Solution
Modèle de Mosher : O (ester) en haut, H en bas, chaînes à gauche/droite ; $\delta_{SR} > 0$ = côté blindé dans l'ester R, $\delta_{SR} < 0$ = côté blindé dans l'ester S. Tableau 3 : H10 (+36), H11 (+12, +6) positifs ; H14 (−30), H15 (−30, −90) négatifs. Le fragment **C9–C12** est d'un côté, le fragment **C14–C16** de l'autre. En plaçant la chaîne positive (C10/C11) et la chaîne négative (C14/C15) de part et d'autre, avec l'oxygène prioritaire et H en dernier (CIP), on conclut :

$$\boxed{C_{13} \text{ est de configuration } (R)}$$

> [!PIEGE]
> L'attribution R/S finale dépend de l'ordre CIP des deux chaînes autour de C13, qui se lit sur la structure (non reproduite). La partie sûre est la **méthode** : signes de $\delta_{SR}$ → répartition spatiale. Voir revue.

#### Compléments de cours — Partie 1 du problème 2 (chiralité, dédoublement, méthode de Mosher)

**Chiralité et activité optique.** Un carbone asymétrique (4 substituants différents) rend la molécule chirale. Une synthèse à partir de réactifs achiraux donne un **racémique** (mélange équimolaire d'énantiomères), optiquement **inactif**.

**Dédoublement.** Pour séparer des énantiomères, on les transforme en **diastéréoisomères** (par réaction avec un réactif chiral énantiopur : ici, sel avec une amine chirale). Les diastéréoisomères ont des propriétés physiques différentes (solubilité) : on les sépare (cristallisation), puis on régénère chaque énantiomère.

**Réactif et méthode de Mosher.** L'acide de Mosher (MTPA) estérifie un alcool chiral ; les deux esters obtenus avec les deux énantiomères du réactif sont diastéréoisomères, donc de déplacements chimiques RMN différents. Le groupe **méthoxy** fixe la conformation (plan CF₃–C–CO coplanaire à C–H du carbinol) et le **phényle**, orthogonal, blinde sélectivement une moitié de la molécule. Le signe de $\Delta\delta^{SR} = \delta_S - \delta_R$ classe les protons de part et d'autre du carbinol : on en déduit la **configuration absolue** du carbinol (ici C13 de l'amphidinolide T1). L'absence d'H énolisable sur le carbone quaternaire du réactif garantit sa stabilité configurationnelle.

**Priorités CIP (rappel).** On compare les atomes directement liés au centre (numéro atomique décroissant), puis, en cas d'égalité, les atomes de rang suivant, en traitant une liaison multiple comme autant de liaisons simples vers des atomes « fantômes ». Sur le C2 de Mosher : OCH₃ (O lié directement) l'emporte ; puis CF₃ (voisins F, F, F) devance COOH (O, O, O) car F > O ; enfin COOH (O, O, O) devance Ph (C, C, C). La configuration R/S se lit en plaçant la priorité la plus faible à l'arrière et en regardant le sens 1 → 2 → 3.

**Protons diastéréotopes.** Deux H portés par un même carbone sont diastéréotopes s'ils ne sont pas échangeables par une symétrie de la molécule : ils ont alors des déplacements chimiques (et des $\Delta\delta^{SR}$) distincts, d'où les valeurs multiples observées pour les CH₂ en C3 et C6 du menthol (Q1.2.6).

## Deuxième problème — 2. Synthèse totale de l'amphidinolide T1

Assemblage de trois synthons A, B, C. **Rappel de cours** : réactions à connaître — tosylation d'un alcool (bon groupe partant), réduction DIBAl-H d'un ester en aldéhyde (1 équiv., froid), addition de Grignard sur un carbonyle (nouveau C–C, nouveau centre), $S_N2$ au cyanure, hémiacétal (addition intramoléculaire d'un OH sur un carbonyle), aldolisation et alkylation **d'Evans** (auxiliaire oxazolidinone, énolate de bore/lithium chélaté, Zimmerman-Traxler), protection MOM/TBS, clivage de l'auxiliaire (LiBH₄, LiOH), couplage au carbodiimide (EDCI), métathèse d'alcènes, oléfination de Wittig.

*Structures en notation semi-développée ; certaines reposent sur des figures non reproduites, signalées en revue.*

**2.1 — Préparation du synthon A** (à partir de 12, ester de Roche HO–CH₂–CH(CH₃)–CO–OCH₃)

### Q2.1.1
> [!INDICATION]
> TsCl réagit sur un hydroxyle : lequel, dans 12 (primaire ou tertiaire ?) ? Et Et₃N capte quoi ? Mécanisme : attaque de l'oxygène sur le soufre.

#### Solution
Tosylation de l'alcool **primaire**. **13** : TsO–CH₂–CH(CH₃)–CO–OCH₃. **Mécanisme** : l'oxygène de l'alcool attaque le soufre électrophile de TsCl (addition/élimination sur S), Et₃N capte le HCl ; l'hydroxyle devient un excellent groupe partant (tosylate), sans toucher au carbone.

### Q2.1.2
> [!INDICATION]
> DIBAl-H (1 équiv., froid) réduit un ester : jusqu'où ? Les données IR (1740 cm⁻¹) et RMN (singulet ~10 ppm) désignent une fonction précise.

#### Solution
Réduction de l'ester en **aldéhyde** (arrêt à l'intermédiaire tétraédrique). IR 1740 (C=O aldéhyde), singulet ~10 ppm (CHO). **14** : TsO–CH₂–CH(CH₃)–CHO.

### Q2.1.3
> [!INDICATION]
> Le réactif « MgBr » allylique s'additionne sur l'aldéhyde → alcool secondaire. Un nouveau centre stéréogène est créé : la réaction est-elle stéréosélective ? Sinon, quel autre produit ?

#### Solution
Addition du bromure d'allylmagnésium sur l'aldéhyde → **alcool secondaire**, nouveau carbone stéréogène (S). **15** : TsO–CH₂–CH(CH₃)–CH(OH)–CH₂–CH=CH₂. **Mécanisme** : addition nucléophile du carbanion allylique sur C=O, puis protonation (H₃O⁺). **Ce n'est pas le seul produit** : le nouveau centre est mal contrôlé → le **diastéréoisomère** (carbinol R) se forme aussi (mélange).

### Q2.1.4
> [!INDICATION]
> KCN sur un tosylate : type de réaction et produit ?

#### Solution
$S_N2$ : CN⁻ remplace OTs. **16** : N≡C–CH₂–CH(CH₃)–CH(OH)–CH₂–CH=CH₂.

### Q2.1.5
> [!INDICATION]
> Réduire le nitrile en aldéhyde, puis en milieu acide faire réagir cet aldéhyde avec l'hydroxyle de la même molécule : addition intramoléculaire → cycle. Quelle fonction (deux oxygènes sur un même carbone, dont un OH) ?

#### Solution
Nitrile → aldéhyde : OHC–CH₂–CH(CH₃)–CH(OH)–CH₂–CH=CH₂. En milieu acide, l'OH s'additionne **intramoléculairement** sur l'aldéhyde → cycle à 5 chaînons. **17** : **hémiacétal cyclique (lactol)** de type 2-hydroxytétrahydrofurane, portant un méthyle et une chaîne allylique. **Mécanisme** : protonation de l'aldéhyde, addition intramoléculaire de l'OH, déprotonation de l'oxonium. **Fonction formée** : hémiacétal (lactol).

**2.2 — Préparation du synthon B** (aldolisation d'Evans à partir de 18, Xp–CO–CH₂–CH₃)

### Q2.2.1.a
> [!INDICATION]
> Compter les électrons de valence du bore. A-t-il une lacune ? Rôle du triflate ?

#### Solution
Le bore n'a que 6 électrons de valence (orbitale 2p vacante) : **acide de Lewis**. Le triflate (bon groupe partant électroattracteur) renforce l'électrophilie du bore.

### Q2.2.1.b
> [!INDICATION]
> Déprotoner le CH₂ en α du carbonyle donne un énolate ; sa double liaison C=C peut avoir deux géométries. Dessiner les deux.

#### Solution
Deux **énolates de bore** : **Z** (OBL₂ et CH₃ du même côté de C=C) et **E**.

### Q2.2.1.c
> [!INDICATION]
> Deux géométries de la même double liaison : quelle relation d'isomérie ?

#### Solution
Stéréoisomères **Z/E** (diastéréoisomères).

### Q2.2.2
> [!INDICATION]
> Aldolisation via un état de transition cyclique à 6 centres où le bore ponte les deux oxygènes (énolate et aldéhyde). Donner le produit 19.

#### Solution
**Aldolisation** via état de transition à 6 centres (Zimmerman-Traxler). **19** : Xp–CO–CH(CH₃)–CH(OH)–C(CH₃)=CH₂.

### Q2.2.3.a
> [!INDICATION]
> Chaise à 6 centres (B, 2 O, et les carbones) : placer le substituant de la méthacroléine en équatorial (moins d'interactions 1,3-diaxiales) et justifier par la stabilité.

#### Solution
Chaise B–O–C···C–O ; le substituant de l'aldéhyde (C(CH₃)=CH₂) en **équatorial** (plus stable), H de l'aldéhyde axial. Justification : minimisation des interactions 1,3-diaxiales.

### Q2.2.3.b
> [!INDICATION]
> Pour chaque géométrie d'énolate (Z puis E), la chaise la plus basse conduit à un aldol de stéréochimie relative définie (syn ou anti).

#### Solution
Énolate **Z** → aldol **syn** ; énolate **E** → aldol **anti** (corrélation Zimmerman-Traxler).

### Q2.2.3.c
> [!INDICATION]
> On observe CH₃/OH **syn** dans 19 : remonter à la géométrie de l'énolate via la corrélation de Q2.2.3.b.

#### Solution
Aldol **syn** ⇒ **énolate Z**.

> [!METHODE]
> Aldolisation de type Zimmerman-Traxler : énolate Z → aldol syn, énolate E → aldol anti. C'est la corrélation à mémoriser.

### Q2.2.4
> [!INDICATION]
> NaH déprotone l'OH ; MOMCl (CH₃OCH₂Cl) alkyle l'alcoolate. Quelle fonction (éther) obtient-on ? Mécanisme $S_N2$.

#### Solution
Protection de l'OH en **éther MOM**. **20** : Xp–CO–CH(CH₃)–CH(OMOM)–C(CH₃)=CH₂. **Mécanisme** : déprotonation de O–H par l'hydrure (dégagement H₂), puis $S_N2$ de l'alcoolate sur MOMCl.

### Q2.2.5
> [!INDICATION]
> LiBH₄ clive réductivement l'acyle-oxazolidinone en libérant l'auxiliaire : quelle fonction porte le carbone libéré (IR large à 3600 cm⁻¹) ?

#### Solution
Clivage réducteur de l'imide → **alcool primaire** (IR 3600, O–H). **21** : HO–CH₂–CH(CH₃)–CH(OMOM)–C(CH₃)=CH₂.

### Q2.2.6
> [!INDICATION]
> Deux transformations déductibles : protéger l'alcool primaire (silylation TBS) et couper l'alcène terminal (ozonolyse) en carbonyle. Donner réactifs et conditions.

#### Solution
1. **Silylation** de l'OH primaire (TBSCl, Et₃N ou imidazole, CH₂Cl₂) ;
2. **Ozonolyse** de l'alcène terminal C(CH₃)=CH₂ (O₃, CH₂Cl₂, puis Me₂S) → cétone.

(Structure complète de B — deux OTBS, un SO₂Ph, un Cl — via d'autres étapes non détaillées ; voir revue.)

**2.3 — Préparation du synthon C** (à partir de 22, X'p–CO–CH₂–CH₃)

### Q2.3.1.a
> [!INDICATION]
> Comparer le $pK_a$ de la diisopropylamine (acide conjugué du LDA) à celui de l'H en α du carbonyle de l'imide. Pourquoi un base encombrée non nucléophile ?

#### Solution
$pK_a(\text{iPr}_2\text{NH}) \approx 36 \gg pK_a(\text{H}_\alpha) \approx 20$–25 : déprotonation **quasi totale**. LDA encombré et non nucléophile → déprotone sans s'additionner.

### Q2.3.1.b
> [!INDICATION]
> Li⁺ chélate O1 et O2 : cela fige l'énolate et masque une face. De quel côté approche l'électrophile (bromure d'allyle) ?

#### Solution
Li⁺ chélate O1 et O2, rigidifiant l'énolate et masquant la face du groupe benzyle de l'auxiliaire : le bromure d'allyle approche par la **face opposée, la moins encombrée** (alkylation diastéréosélective).

### Q2.3.1.c
> [!INDICATION]
> α-allylation de 22 : écrire 23 en cohérence avec la structure du synthon C.

#### Solution
**23** : X'p–CO–CH(CH₃)–CH₂–CH=CH₂ (nouveau centre α contrôlé par l'auxiliaire).

### Q2.3.1.d
> [!INDICATION]
> La chélation par Li⁺ impose une géométrie d'énolate : laquelle ?

#### Solution
**Énolate de lithium chélaté de géométrie Z** (O1 et O2 du même côté, maintenus par Li⁺).

### Q2.3.2
> [!INDICATION]
> LiOH/H₂O coupe l'acyle-oxazolidinone : fonction obtenue ? Les données (IR 1708 et 3081, RMN 11,3 ppm) confirment.

#### Solution
Hydrolyse de l'imide → **acide carboxylique** (IR 1708 C=O, 3081 O–H, RMN 11,3 ppm COOH). **24** : HOOC–CH(CH₃)–CH₂–CH=CH₂ (acide 2-méthylpent-4-énoïque).

### Q2.3.3
> [!INDICATION]
> Un sous-produit « urée » (–NH–CO–NH–) trahit l'emploi d'un carbodiimide (EDCI) : quelle réaction d'activation/couplage ? 25 est le produit de couplage de l'acide 24 avec le partenaire hydroxylé.

#### Solution
**Estérification (couplage) au carbodiimide** : EDCI active l'acide (O-acylisourée), le partenaire attaque, le carbodiimide devient l'urée. **25** = ester (ou amide) de couplage de 24 avec le fragment porteur du groupe t-BuO.

**2.4 — Fin de la synthèse** (à partir de 26)

### Q2.4.1
> [!INDICATION]
> La métathèse crée une nouvelle double liaison : les deux stéréoisomères diffèrent par sa géométrie. Quelle spectroscopie, et quel paramètre, les distingue ?

#### Solution
27a/27b = **isomères géométriques Z/E** (diastéréoisomères) de la double liaison formée. **RMN ¹H** : constante de couplage des H éthyléniques ($J_{trans} \approx 12$–18 Hz, $J_{cis} \approx 6$–12 Hz) ou effet nOe.

### Q2.4.2
> [!INDICATION]
> H₂/Pd-C réduit la double liaison. Si l'on supprime la double liaison, que deviennent les deux isomères Z/E ?

#### Solution
Hydrogénation de C=C → **28** saturé. Les deux isomères Z/E donnent le **même produit saturé** : inutile de les séparer.

### Q2.4.3
> [!INDICATION]
> Ph₃P=CH₂ est un ylure : réaction nommée ? Sur quelle fonction de 28 agit-il, et en quoi la transforme-t-il ?

#### Solution
**Oléfination de Wittig** (méthylénation) : l'ylure transforme une **cétone** de 28 en **alcène exocyclique** C=CH₂. **29** porte un =CH₂ à la place du C=O.

### Q2.4.4
> [!INDICATION]
> Il reste à retirer les groupes protecteurs (OTBS, OMOM) pour révéler les hydroxyles du produit naturel. Proposer réactifs (silyle, acétal).

#### Solution
**Déprotections** : cliver les OTBS (TBAF, THF) et l'éther MOM (hydrolyse acide douce) pour libérer les hydroxyles (dont celui de C13). Ordre et conditions selon la stabilité des autres fonctions ; une séquence TBAF puis acide ménagé est proposée.

#### Compléments de cours — Partie 2 du problème 2 (synthèse multi-étapes)

**Activation et réduction.** Tosylation (TsCl, base) : OH → OTs (bon groupe partant). DIBAl-H à froid (1 équiv.) : ester → aldéhyde (arrêt à l'intermédiaire tétraédrique) ; en excès, jusqu'à l'alcool.

**Création de liaisons C–C.** Grignard allylique sur un aldéhyde : alcool secondaire, nouveau centre souvent peu contrôlé (mélange de diastéréoisomères). $S_N2$ au cyanure : introduction d'un nitrile (futur acide/aldéhyde/amine).

**Hémiacétal/lactol.** Addition intramoléculaire d'un OH sur un aldéhyde (catalyse acide) : cycle à 5 ou 6 chaînons portant un C(OH)(OR) ; fonction hémiacétal (lactol).

**Chimie d'Evans.** L'oxazolidinone (auxiliaire chiral) fixe la face d'attaque. Énolate de bore (Bu₂BOTf, Et₃N) pour l'**aldolisation** : état de transition chaise de Zimmerman-Traxler, énolate Z → aldol syn. Énolate de lithium chélaté (LDA) pour l'**alkylation** : Li⁺ ponte O1/O2, l'électrophile approche par la face dégagée. L'auxiliaire se clive en fin de séquence : LiBH₄ (→ alcool primaire), LiOH (→ acide).

**Protections.** MOM (MOMCl/base) et TBS (TBSCl/base) masquent les hydroxyles ; déprotection par acide (MOM) ou fluorure TBAF (TBS).

**Couplages et oléfinations.** Carbodiimide (EDCI) : couplage acide + alcool/amine (sous-produit urée). Métathèse : recombinaison de deux alcènes (perte d'éthylène), formant une double liaison Z/E. Wittig (Ph₃P=CH₂) : carbonyle → alcène terminal (=CH₂).

**Lire les indices spectroscopiques.** Beaucoup de structures se confirment par IR et RMN : bande IR vers 1740 cm⁻¹ + singulet RMN vers 9–10 ppm = **aldéhyde** (Q2.1.2) ; bande large vers 3600 cm⁻¹ = **O–H d'alcool** (Q2.2.5) ; bandes vers 1708 cm⁻¹ (C=O) et 2500–3200 cm⁻¹ (large) + pic RMN vers 11 ppm = **acide carboxylique** (Q2.3.2). Un sous-produit « urée » (motif –NH–CO–NH–) signe un **carbodiimide** (Q2.3.3). Pour un alcène, les constantes de couplage des H vinyliques distinguent $Z$ (6–12 Hz) et $E$ (12–18 Hz) (Q2.4.1).

**Stéréosélectivité des auxiliaires d'Evans.** L'oxazolidinone impose la face d'attaque de l'énolate ; la combinaison « géométrie de l'énolate + état de transition Zimmerman-Traxler » fixe la stéréochimie relative (syn/anti), tandis que l'auxiliaire fixe la stéréochimie absolue. Après usage, l'auxiliaire est clivé sans toucher aux centres créés (LiBH₄ → alcool, LiOH → acide), puis recyclé.

## Bilan

**Méthodes à retenir.**

- *Équilibres liquide-vapeur et distillation* (1.1–1.15) : activités ($a_\ell = x$, $a_g = yP/P°$), van't Hoff avec condition au corps pur ($K_i(T_{eb,i}) = 1$), lecture de diagramme binaire et théorème des moments, droite opératoire d'une colonne à reflux et notion de reflux total. Conclusion quantitative (bouilleur $x_{Ti}\approx 0{,}84 \approx$ initial) : pas de purification.
- *Adsorption* (2.1–2.10) : isotherme de Langmuir et sa linéarisation (surface spécifique $\Sigma \approx 12\ \text{m}^2\cdot\text{g}^{-1}$), thermodynamique isostérique ($\Delta_{ads}H^{\perp}/R$ = pente de $\ln P$ vs $1/T$, $\approx -14\ \text{kJ}\cdot\text{mol}^{-1}$, physisorption ; entropie par l'ordonnée à l'origine), adsorption dissociative ($\sqrt P$).
- *OM et bandes* (3.1–3.6) : diagramme de H₂, chaîne de Hückel ($\alpha+2\beta$ à $\alpha-2\beta$), quasi-continuum, bande demi-remplie, seuil $\lambda = hc/E_g \approx 388$ nm, recombinaison.
- *Cinétique* (4.1–4.7) : Beer-Lambert, Langmuir-Hinshelwood et dégénérescence d'ordre ($KC/C° \ll 1$ → ordre 1, vérifié).
- *Stéréochimie et méthode de Mosher* (pb 2, 1.x) : chiralité vs activité optique, dédoublement par diastéréoisomères, CIP, méthode de Mosher (signe de $\Delta\delta^{SR}$ → configuration).
- *Synthèse multi-étapes* (pb 2, 2.x) : réactions nommées (tosylation, DIBAl-H, Grignard, $S_N2$, hémiacétal, Evans, protections, EDCI, métathèse, Wittig), mécanismes et relations de stéréo-isomérie.

**Pré-requis à revoir** : diagrammes binaires et théorème des moments ; van't Hoff et son intégration ; isotherme de Langmuir ; méthode de Hückel et théorie des bandes ; loi de Beer-Lambert et ordres de réaction ; règles CIP, projections de Cram et de Newman, analyse conformationnelle ; mécanismes d'addition nucléophile, $S_N2$, aldolisation ; auxiliaires d'Evans ; réactions nommées (Wittig, métathèse, couplage au carbodiimide).

**Questions classiques transposables** : lecture de diagramme binaire + moments (1.7) ; droite opératoire d'une colonne (1.10–1.14) ; linéarisation d'une isotherme (2.2–2.3) ; thermodynamique isostérique (2.5–2.7) ; seuil photonique $hc/E_g$ (3.5) ; dégénérescence d'ordre d'une loi de Langmuir-Hinshelwood (4.6–4.7) ; dédoublement d'un racémique (1.1.5–1.1.6) ; attribution de configuration par la méthode de Mosher (1.2.7–1.2.10) ; corrélation énolate Z/E → aldol syn/anti (2.2.3).

**Limites** (détaillées en revue) : l'ensemble des figures (diagramme binaire, colonne Fig. 1, structures organiques, spectres Fig. 4–6, cône aromatique Fig. 7, projections de Newman, structure de l'amphidinolide T1 et des synthons) n'est pas reproduit. Les méthodes et réponses déductibles du texte sont données ; les lectures graphiques ($x_{A1}$, $x_{A,b}$ par interpolation du tableau 1 ; $k_{app}$ sur la Fig. 6) et les attributions reposant sur un dessin (configuration de C13, formules exactes des synthons B et C) sont signalées.
