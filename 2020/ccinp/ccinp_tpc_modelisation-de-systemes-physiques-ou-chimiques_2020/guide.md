# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/16f769ffe1cd1a37aae46035caceba1158131703#diff-3c3aace2231554baadd390703152aaf0004a0acb0ac00d2441f4be893a7cf8b3) |

## Présentation du sujet

Épreuve de Modélisation de la filière TPC du concours CCINP, session 2020 (mercredi 6 mai, 8 h – 12 h, **durée 4 h**, calculatrices autorisées, sujet de 12 pages dont une annexe numpy). Le sujet s'intéresse au **calcul de la contribution de la rotation interne du groupe méthyle à l'entropie de la molécule d'éthane C₂H₆**, un problème classique de chimie-physique : les logiciels de chimie quantique calculent mal cette contribution, qu'il faut corriger à la main.

**Découpage et notions mobilisées** — deux parties, **30 questions** :

- **Partie I — conformations de l'éthane (Q1–Q4)** : stéréoisomérie (isomérie de conformation, conformères), représentations de Cram et de Newman, énergie potentielle de torsion $V(\theta)$ sinusoïdale et barrière $V_{max}$ (figure 2) ;
- **Partie II — entropie de rotation interne $S_{ri}$ (Q5–Q30)** : distinction rotation libre / empêchée selon $V_{max}$ devant $RT$ (Q5) ; modèle de la rotation libre (Q6–Q7 : moment d'inertie d'un méthyle, entropie à 298,15 K) ; modèle de l'oscillateur harmonique quantique (Q8–Q10 : équation de Schrödinger réduite) résolu numériquement par la **méthode de Numerov** (Q11–Q15) et une **dichotomie** sur l'énergie, avec **programmation Python/numpy** (Q16–Q27) ; comparaison des trois modèles à l'aide du tableau 2 (Q28–Q30).

**Difficulté et gestion du temps** : 4 h pour 30 questions, soit environ 8 minutes par question en moyenne. Les questions de cours ou de calcul direct (Q1, Q3, Q5, Q6, Q7, Q9, Q11, Q14, Q16, Q19, Q20, Q27) rapportent vite des points : les traiter en priorité. La chaîne Numerov (Q12–Q15) et le code (Q21–Q26) demandent du soin mais suivent un schéma imposé.

**Questions abordables à ne pas laisser passer** : Q1–Q5 (cours et comparaisons simples), Q6–Q7 (calculs numériques guidés), Q19–Q20, Q22 (code court), Q24 (recopie du listing), Q26 (boucle while), Q27 (lecture de tableau), Q28–Q30 (commentaires qualitatifs du tableau 2).

## Partie I — Étude des conformations de la molécule d'éthane

Cette partie est entièrement qualitative : il faut reconnaître le type d'isomérie, nommer et dessiner les deux conformations remarquables, puis lire la barrière d'énergie sur la courbe de torsion. **Rappel de cours** : les isomères sont des espèces de même formule brute mais de structures différentes ; ceux qui ne diffèrent que par rotation autour d'une liaison simple forment la famille des isomères de conformation (ou conformères). En projection de Newman, on regarde la molécule dans l'axe de la liaison C–C : le carbone avant est un point, le carbone arrière un cercle.

### Q1
> [!INDICATION]
> Deux espèces qui ne diffèrent que par la rotation autour d'une liaison simple C–C : à quelle famille d'isomérie appartiennent-elles ?

> [!INDICATION]
> Comment nomme-t-on les isomères de cette famille ?

#### Solution
Il s'agit d'**isomérie de conformation** (stéréoisomérie de conformation) : les deux espèces ont la même formule brute et la même connectivité, mais diffèrent par l'angle de rotation autour de la liaison simple C–C. Les isomères correspondants sont les **isomères de conformation**, appelés **conformères**.

> [!METHODE]
> Isomérie de constitution = formules différentes ; stéréoisomérie = même formule, disposition spatiale différente ; parmi elles, la stéréoisomérie de conformation joue sur la rotation autour d'une liaison simple, celle de configuration sur des centres stéréogènes ou des doubles liaisons.

### Q2
> [!INDICATION]
> Projection de Newman = vue dans l'axe C–C, carbone avant au centre (traits pleins), carbone arrière en cercle. Quelles sont les deux conformations extrêmes de l'éthane ?

> [!INDICATION]
> Dans l'une, les trois liaisons C–H d'un méthyle passent entre celles de l'autre groupe ; dans l'autre, elles sont alignées deux à deux. Laquelle est laquelle ?

#### Solution
Projections de Newman : on regarde la molécule dans l'axe C–C. Le carbone avant est le point central, d'où partent ses trois liaisons C–H ; le carbone arrière est le cercle, d'où partent les siennes. H désigne un hydrogène du carbone avant, H' un hydrogène du carbone arrière.

```text
  Conformation décalée

            H
            |
    H'      |       H'
      \     |     /
        \   |   /
          ( C )
        /   |   \
      /     |     \
    H       |       H
            H'

  Conformation éclipsée

            H  H'
            | /
            |/
          ( C )
        //     \\
      //         \\
  H' H             H' H
```

En conformation éclipsée, les liaisons C–H' sont exactement derrière les liaisons C–H : on les dessine légèrement décalées pour qu'elles restent visibles.

Projections de Cram : la liaison C–C est dans le plan de la feuille. Sur chaque carbone, une liaison C–H est dans ce plan (trait simple), une pointe vers l'avant (« av. », à dessiner en coin plein) et une vers l'arrière (« arr. », à dessiner en trait hachuré).

```text
  Conformation décalée

          H                           H av.
           \                         /
  H arr. -- C --------------------- C -- H arr.
           /                         \
      H av.                           H

  Conformation éclipsée

          H                           H
           \                         /
  H arr. -- C --------------------- C -- H arr.
           /                         \
      H av.                           H av.
```

- conformation **décalée** : les trois liaisons C–H d'un groupe méthyle sont décalées de 60° par rapport à celles de l'autre groupe ;
- conformation **éclipsée** : les liaisons C–H des deux groupes sont deux à deux dans le même plan (H éclipsant H).

> [!PIEGE]
> Ne pas inverser : c'est la conformation décalée qui minimise les répulsions H···H, pas l'éclipsée.

### Q3
> [!INDICATION]
> Sur une courbe sinusoïdale, les minima sont les positions les plus stables : à quelle conformation correspondent-ils ?

> [!INDICATION]
> Quelle interaction entre les doublets des liaisons C–H des deux groupes méthyle est maximale quand les H sont éclipsés ?

#### Solution
Les **minima** de la figure 2 correspondent à la conformation **décalée** ; les **maxima** à la conformation **éclipsée**. L'origine de la variation d'énergie potentielle est l'**encombrement stérique** : les répulsions entre les doublets des liaisons C–H des deux groupes méthyle (interactions H···H éclipsées) sont maximales en conformation éclipsée et minimales en conformation décalée (contrainte de torsion).

### Q4
> [!INDICATION]
> La barrière d'énergie potentielle se lit directement sur le graphe : c'est l'écart vertical entre un maximum et le minimum qui le suit.

#### Solution
$$
V_{max} = E_{max} - E_{min}
$$

Sur la figure 2, les minima sont à 0 et les maxima sur la droite en pointillés graduée à 11,2 kJ·mol⁻¹ :

$$
\boxed{V_{max} = 11{,}2\ \mathrm{kJ\cdot mol^{-1}}}
$$

Cette barrière est franchie trois fois par tour (maxima en 60°, 180° et 300°).

> [!METHODE]
> Sur un graphe d'énergie potentielle de torsion, toujours lire la barrière comme max − min consécutifs, et compter combien de fois elle est franchie par tour complet (ici 3, à cause de la symétrie d'ordre 3 du méthyle).

## Partie II — Contribution de la rotation interne du groupe méthyle à l'entropie de la molécule d'éthane

Cette partie enchaîne trois modèles de la rotation interne (libre, oscillateur harmonique, empêchée) et une résolution numérique complète. **Rappel de cours** : l'entropie mesure le désordre ; plus la distribution de l'angle de rotation $\theta$ est étendue, plus la contribution rotationnelle $S_{ri}$ est grande. Côté quantique : oscillateur harmonique 1D, équation de Schrödinger stationnaire, niveaux $E_n = \hbar\omega(n+\frac{1}{2})$, fonctions d'onde de parité $(-1)^n$ avec $n$ nœuds.

### Q5
> [!INDICATION]
> Calculer $RT$ à 100 K puis à 2 000 K (R = 8,314 J·K⁻¹·mol⁻¹) et comparer à $V_{max}$ (Q4).

#### Solution
$$
RT(100\ \mathrm{K}) \approx 831\ \mathrm{J\cdot mol^{-1}} \approx 0{,}83\ \mathrm{kJ\cdot mol^{-1}}
$$

$$
RT(2\,000\ \mathrm{K}) \approx 16{,}6\ \mathrm{kJ\cdot mol^{-1}}
$$

Avec $V_{max} = 11{,}2\ \mathrm{kJ\cdot mol^{-1}}$ (Q4) :

- à **100 K** : $RT < V_{max}$ → **rotation empêchée** ;
- à **2 000 K** : $RT > V_{max}$ → **rotation libre**.

> [!PIEGE]
> Ne pas oublier de convertir : comparer $RT$ (J·mol⁻¹) et $V_{max}$ (kJ·mol⁻¹) exige la même unité.

**II.1 — Calcul de la contribution à l'entropie pour une rotation libre**

### Q6
> [!INDICATION]
> Quels atomes du groupe méthyle contribuent au moment d'inertie autour de l'axe C–C ? (Le carbone est sur l'axe.)

> [!INDICATION]
> Exprimer la distance $r$ de chaque H à l'axe à l'aide de $d_{CH}$ et de l'angle $\widehat{CCH}$, puis appliquer $I = \sum m_i r_i^2$.

#### Solution
Seuls les trois H contribuent. La distance de chaque H à l'axe est la projection perpendiculaire :

$$
r = d_{CH}\,\sin(\widehat{CCH})
$$

$$
r = 0{,}1094\times10^{-9}\ \mathrm{m} \times \sin(111{,}4°) \approx 1{,}019\times10^{-10}\ \mathrm{m}
$$

$$
I = \sum_i m_i r_i^{2} = 3\,m_H\,r^{2}
$$

$$\boxed{I = 3 \times 1{,}6737\times10^{-27} \times (1{,}019\times10^{-10})^{2} \approx 5{,}21\times10^{-47}\ \mathrm{kg\cdot m^{2}}}
$$

> [!PIEGE]
> Piège classique : oublier le $\sin$ de l'angle et prendre $r = d_{CH}$, ou oublier que les trois H identiques donnent le facteur 3. Tout passer en SI (nm → m, 10⁻⁹).

### Q7
> [!INDICATION]
> Appliquer la formule (1) avec le $I$ de Q6 et $T = 298{,}15$ K ; poser le calcul intermédiaire $\sqrt{4\pi^3 I k_B T}/(3h)$ avant le logarithme.

> [!INDICATION]
> Vérifier l'ordre de grandeur du résultat avec le tableau 2 (rotation libre à 298,15 K).

#### Solution
$$
S_{ri} = R\left[\frac{1}{2} + \ln\left(\frac{\sqrt{4\pi^{3} I k_B T}}{3h}\right)\right]
$$

$$
\frac{\sqrt{4\pi^{3} I k_B T}}{3h} \approx \frac{5{,}16\times10^{-33}}{1{,}99\times10^{-33}} \approx 2{,}59
$$

$$\boxed{S_{ri}(298{,}15\ \mathrm{K}) = 8{,}314 \times \left(0{,}5 + \ln 2{,}59\right) \approx 12{,}1\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}
$$

Le tableau 2 annonce 12,0 J·K⁻¹·mol⁻¹ pour la rotation libre à 298,15 K : le calcul est cohérent (écart inférieur à 1 %).

> [!METHODE]
> Toujours vérifier un résultat numérique de formule de cours contre une valeur du sujet (tableau, énoncé) : cela détecte une erreur d'unité ou de constante.

**II.2 — Calcul de la contribution à l'entropie pour un oscillateur harmonique**

### Q8
> [!INDICATION]
> Si $r$ et $z$ sont constants, quels termes du laplacien cylindrique (5) disparaissent ?

> [!INDICATION]
> Réécrire (4) sous la forme $G(\Psi) = (E - V(\theta))\Psi$ et identifier l'opérateur $G$.

#### Solution
$\partial\Psi/\partial r = \partial\Psi/\partial z = 0$, donc :

$$
\Delta(\Psi) = \frac{1}{r^{2}}\frac{\partial^{2}\Psi}{\partial\theta^{2}}
$$

L'équation (4) devient :

$$
-\frac{\hbar^{2}}{2mr^{2}}\frac{\partial^{2}\Psi}{\partial\theta^{2}} + V(\theta)\Psi = E\Psi
$$

$$
G(\Psi) = \left(E - V(\theta)\right)\Psi
$$

$$
G = -\frac{\hbar^{2}}{2mr^{2}}\frac{\partial^{2}}{\partial\theta^{2}}
$$

### Q9
> [!INDICATION]
> L'énoncé pose $x = \sqrt{m\omega/\hbar}\;r\theta$. Quelle est la dimension de $\hbar$, une énergie multipliée par un temps ? En déduire celle de $m\omega/\hbar$.

> [!INDICATION]
> Quelle est la dimension du produit $r\theta$, sachant que le radian est sans dimension ?

#### Solution
L'énoncé pose $x = \sqrt{m\omega/\hbar}\;r\theta$. Comme $\hbar$ est une énergie multipliée par un temps, sa dimension est $M\,L^{2}\,T^{-1}$, d'où :

$$
\left[\frac{m\omega}{\hbar}\right] = \frac{M\,T^{-1}}{M\,L^{2}\,T^{-1}} = L^{-2}
$$

Le facteur $\sqrt{m\omega/\hbar}$ est donc l'inverse d'une longueur. Le produit $r\theta$ est une longueur, car l'angle $\theta$ (en radians) est sans dimension :

$$
[x] = L^{-1} \times L = 1
$$

**L'abscisse réduite $x$ est sans dimension.**

> [!PIEGE]
> Ne pas s'arrêter à $r\theta$, qui est une longueur (arc de cercle) : c'est le facteur $\sqrt{m\omega/\hbar}$ qui rend l'abscisse « réduite », c'est-à-dire sans dimension.

### Q10
> [!INDICATION]
> Exprimer la constante $K$ à l'aide de la pulsation $\omega$ définie par l'énoncé, puis réécrire $V(\theta) = \frac{1}{2}K\theta^{2}$ en fonction de l'abscisse réduite.

> [!INDICATION]
> Poser $\alpha = \sqrt{m\omega/\hbar}$, de sorte que $x = \alpha r\theta$. Exprimer $\mathrm{d}^{2}\Psi/\mathrm{d}\theta^{2}$ en fonction de $\mathrm{d}^{2}\Psi/\mathrm{d}x^{2}$. Diviser ensuite l'équation de Q8 par le coefficient de la dérivée seconde, puis identifier avec (6).

#### Solution
On pose $\alpha = \sqrt{m\omega/\hbar}$ : alors $x = \alpha r\theta$, soit $\theta = x/(\alpha r)$. La dérivée seconde devient :

$$
\frac{\mathrm{d}^{2}\Psi}{\mathrm{d}\theta^{2}} = \alpha^{2}r^{2}\,\frac{\mathrm{d}^{2}\Psi}{\mathrm{d}x^{2}}
$$

et, comme $K = m r^{2}\omega^{2}$ :

$$
\begin{aligned}
V(\theta) &= \frac{1}{2}K\theta^{2} \\
&= \frac{m r^{2}\omega^{2}}{2}\times\frac{\hbar\,x^{2}}{m\omega r^{2}} \\
&= \frac{1}{2}\hbar\omega\,x^{2}
\end{aligned}
$$

Le facteur de la dérivée seconde dans l'équation de Q8 vaut $\frac{\hbar^{2}}{2mr^{2}}\,\alpha^{2}r^{2} = \frac{\hbar\omega}{2}$, et cette équation s'écrit :

$$
-\frac{\hbar\omega}{2}\,\frac{\mathrm{d}^{2}\Psi}{\mathrm{d}x^{2}} = \left(E - \frac{1}{2}\hbar\omega\,x^{2}\right)\Psi
$$

En divisant par $-\hbar\omega/2$ :

$$
\frac{\mathrm{d}^{2}\Psi}{\mathrm{d}x^{2}} = -2\left(\frac{E}{\hbar\omega} - \frac{1}{2}x^{2}\right)\Psi
$$

Par identification avec l'équation (6) :

$$
\boxed{\varepsilon = \frac{E}{\hbar\omega}}
$$

Vérification : $[\hbar\omega] = \mathrm{J\cdot s}\times\mathrm{s^{-1}} = \mathrm{J} = [E]$, donc $\varepsilon$ est **sans dimension**.

> [!METHODE]
> Analyse dimensionnelle systématique : poser $\varepsilon = E/(\hbar\omega)$ est le réflexe standard pour rendre l'équation de l'oscillateur harmonique sans dimension.

### Q11
> [!INDICATION]
> Identifier terme à terme (6) et (7) : $\Psi'' = -g\Psi$.

#### Solution
$$
y(x) = \Psi(x)
$$

$$
g(x) = 2\left(\varepsilon - \frac{1}{2}x^{2}\right) = 2\varepsilon - x^{2}
$$

### Q12
> [!INDICATION]
> Écrire le DL de $y_{i+1}$ et de $y_{i-1}$ à l'ordre 4 (les dérivées $y'$, $y'''$ sont utiles). Sommer : que deviennent les termes impairs ?

#### Solution
$$
y_{i\pm1} = y_i \pm \Delta x\,y_i' + \frac{(\Delta x)^{2}}{2}y_i'' \pm \frac{(\Delta x)^{3}}{6}y_i''' + \frac{(\Delta x)^{4}}{24}y_i'''' + o\left((\Delta x)^{4}\right)
$$

En sommant, $y_i'$ et $y_i'''$ disparaissent :

$$\boxed{y_{i+1} + y_{i-1} = 2y_i + (\Delta x)^{2}y_i'' + \frac{(\Delta x)^{4}}{12}y_i''''}
$$

> [!PIEGE]
> S'arrêter à l'ordre 2 fait perdre le terme en $y''''$ qui est indispensable pour Numerov ; l'ordre 4 est le premier ordre suffisant ici.

### Q13
> [!INDICATION]
> DL de $\lambda_{i+1}$ et $\lambda_{i-1}$ à l'ordre 2 ; sommer et faire apparaître $\lambda_i''$. Conclure avec $\lambda = y''$.

#### Solution
Développement limité à l'ordre 2 de $\lambda_{i\pm1}$ :

$$
\lambda_{i\pm1} = \lambda_i \pm \Delta x\,\lambda_i' + \frac{(\Delta x)^{2}}{2}\lambda_i'' + o\left((\Delta x)^{2}\right)
$$

En sommant les deux développements, les termes en $\lambda_i'$ se compensent :

$$
\lambda_{i+1} + \lambda_{i-1} - 2\lambda_i = (\Delta x)^{2}\lambda_i'' + o\left((\Delta x)^{2}\right)
$$

Comme $\lambda = y''$, on a $\lambda'' = y''''$ :

$$\boxed{y_i'''' = \frac{\lambda_{i+1} + \lambda_{i-1} - 2\lambda_i}{(\Delta x)^{2}}}
$$

### Q14
> [!INDICATION]
> Évaluer l'équation (7), $y'' = -g y$, au point $x_i$.

#### Solution
$$
\lambda_i = y_i'' = -g_i\,y_i
$$

$$\boxed{\lambda_i = -g_i\,y_i}
$$

### Q15
> [!INDICATION]
> Reporter Q13 et Q14 dans (8) ; tout exprimer avec les $g_j$ puis avec $f_i = 1 + (\Delta x)^{2}g_i/12$.

> [!INDICATION]
> Vérifier que le coefficient de $y_i$ devient $12 - 10 f_i$ (car $(\Delta x)^{2}g_i = 12(f_i - 1)$).

#### Solution
En reportant Q13 et Q14 dans (8) :

$$
y_{i+1} + y_{i-1} = 2y_i - (\Delta x)^{2}g_i y_i - \frac{(\Delta x)^{2}}{12}\left(g_{i+1}y_{i+1} + g_{i-1}y_{i-1} - 2g_i y_i\right)
$$

En regroupant les termes en $y_{i+1}$, $y_i$ et $y_{i-1}$, on retrouve la forme (10) :

$$
y_{i+1}\left(1 + g_{i+1}\frac{(\Delta x)^{2}}{12}\right) = 2y_i\left(1 - 5g_i\frac{(\Delta x)^{2}}{12}\right) - y_{i-1}\left(1 + g_{i-1}\frac{(\Delta x)^{2}}{12}\right)
$$

Avec $f_i = 1 + g_i\frac{(\Delta x)^{2}}{12}$, les parenthèses des termes en $y_{i\pm1}$ valent $f_{i\pm1}$. Dans celle de $y_i$, on remplace $g_i\frac{(\Delta x)^{2}}{12}$ par $f_i - 1$ :

$$
2\left(1 - 5(f_i - 1)\right) = 12 - 10 f_i
$$

L'équation (10) s'écrit donc :

$$
f_{i+1}y_{i+1} = \left(12 - 10 f_i\right)y_i - f_{i-1}y_{i-1}
$$

$$\boxed{y_{i+1} = \frac{(12 - 10 f_i)\,y_i - f_{i-1}\,y_{i-1}}{f_{i+1}}}
$$

> [!METHODE]
> C'est la relation de récurrence de Numerov pour $\Psi'' = -g\Psi$ : à retenir, elle s'utilise telle quelle en TP et en concours.

### Q16
> [!INDICATION]
> Compter les intersections avec l'axe des abscisses sur chacune des courbes $\Psi_0, \Psi_1, \Psi_2, \dots$ de la figure 4.

#### Solution
$\Psi_0$ n'a aucun nœud, $\Psi_1$ en a un, $\Psi_2$ en a deux, etc. :

$$\boxed{\text{nombre de nœuds de } \Psi_n = n}
$$

> [!METHODE]
> Propriété générale (théorie de Sturm-Liouville, hors programme : l'énoncé l'admet) : le n-ième état propre (par énergie croissante) a exactement n nœuds — c'est ce qui fonde la méthode de tir (comptage des nœuds).

### Q17
> [!INDICATION]
> Lire la symétrie des courbes $\Psi_0$ à $\Psi_5$ de la figure 4. Connaissant $\Psi_n$ pour $x \geq 0$, peut-on en déduire ses valeurs pour $x < 0$ ?

#### Solution
Sur la figure 4, les courbes de $\Psi_0, \Psi_2, \Psi_4$ sont symétriques par rapport à l'axe des ordonnées (fonctions paires) ; celles de $\Psi_1, \Psi_3, \Psi_5$ sont symétriques par rapport à l'origine (fonctions impaires), ce qu'on attend d'un potentiel pair. Les valeurs de $\Psi_n$ pour $x < 0$ se déduisent donc de celles calculées pour $x \geq 0$ : **il suffit d'intégrer numériquement l'équation (6) sur les valeurs positives de $x$**.

$$
\boxed{\Psi_n(-x) = (-1)^{n}\,\Psi_n(x)}
$$

### Q18
> [!INDICATION]
> Sur la figure 5, qui ne montre que $x \geq 0$, compter les nœuds de la courbe obtenue pour $\varepsilon > \varepsilon_2$ et les comparer à ceux de la courbe obtenue pour $\varepsilon = \varepsilon_2$.

#### Solution
Sur la figure 5, pour $\varepsilon = \varepsilon_2$, la fonction d'onde s'annule une seule fois sur $x > 0$ (vers $x \approx 0{,}7$), puis tend vers 0 par valeurs négatives. Pour $\varepsilon > \varepsilon_2$, elle recoupe l'axe une seconde fois, au-delà de $x \approx 5$, avant de diverger vers $+\infty$. Elle possède donc **un nœud de plus** sur $x > 0$, soit par parité quatre nœuds au lieu de deux sur tout l'axe. Pour $\varepsilon < \varepsilon_2$, elle diverge vers $-\infty$ sans nœud supplémentaire. On retient :

$$\boxed{\varepsilon > \varepsilon_n \ \Rightarrow\ \text{nombre de nœuds} > n}
$$

C'est cette observation qui fonde la dichotomie : si le nombre de nœuds dépasse $n$, l'énergie testée est trop haute.

### Q19
> [!INDICATION]
> 100 intervalles de longueur égale entre $x_{min}$ et $x_{max}$ : combien de points au total ? Le pas se calcule comment ?

#### Solution
100 intervalles → **101 points** :

$$\boxed{imax = 101}
$$

```python
xmin = 0
xmax = 6
imax = 101
dx = (xmax - xmin)/(imax - 1)      # dx = 0.06
```

> [!PIEGE]
> Le pas est (xmax − xmin)/(imax − 1), pas /(imax) : il y a imax − 1 intervalles entre imax points.

### Q20
> [!INDICATION]
> Quelle fonction de l'annexe crée `imax` valeurs régulièrement réparties entre `xmin` et `xmax`, bornes comprises ? Le potentiel $V_i = \frac{1}{2}x_i^{2}$ se calcule ensuite d'un coup sur tout le vecteur.

#### Solution
```python
xmesh = np.linspace(xmin, xmax, imax)
vpot = 0.5*xmesh**2
```

### Q21
> [!INDICATION]
> Cas pair : utiliser la parité de Q17, $y_{-1} = y_1$, et la parité de $g$ donc $f_{-1} = f_1$. Appliquer la relation (11) en $i = 0$.

#### Solution
Cas pair : $\Psi$ est paire, donc $y_{-1} = y_1$. De même, $g$ est paire, donc $f_{-1} = f_1$. La relation (11) écrite en $i = 0$ donne :

$$
f_1 y_1 = (12 - 10 f_0)y_0 - f_{-1}y_{-1} = (12 - 10 f_0)y_0 - f_1 y_1
$$

$$
2 f_1 y_1 = (12 - 10 f_0)\,y_0
$$

$$\boxed{y_1 = \frac{(12 - 10 f_0)\,y_0}{2 f_1}}
$$

> [!METHODE]
> Pour initialiser une récurrence d'ordre 2, la parité fournit la condition au bord en $x = 0$ : $y_{-1} = y_1$ (pair) ou $y_{-1} = -y_1$ (impair, mais ici $y_0 = 0$ suffit).

### Q22
> [!INDICATION]
> $g_i = 2\left(e - \frac{1}{2}x_i^{2}\right)$ (Q11 avec $\varepsilon = e$) ; puis $f = 1 + (dx)^{2}g/12$ (Q15). Vectoriellement avec numpy.

#### Solution
```python
def calcul_f(e):
    "Calcul du vecteur f pour l'energie reduite e"
    g = 2*(e - 0.5*xmesh**2)       # g_i = 2(e - x_i**2/2), Q11
    f = 1 + (dx**2/12)*g           # f_i = 1 + g_i*dx**2/12, Q15
    return f
```

### Q23
> [!INDICATION]
> Un nœud = un point où la fonction d'onde change de signe entre deux abscisses consécutives. Quel test simple sur les valeurs successives de $y$ ?

> [!INDICATION]
> La boucle ne parcourt que $x \geq 0$, alors que l'algorithme 1 compare à $n$ le nombre de nœuds sur tout l'axe : comment passer de l'un à l'autre (Q17) ?

#### Solution
Méthode simple : un nœud correspond à un **changement de signe** de la fonction d'onde entre deux points consécutifs. Dans la boucle, on teste si $y_i\,y_{i-1} < 0$ (le produit de deux valeurs consécutives est négatif de part et d'autre d'un nœud) et on incrémente alors le compteur.

L'intégration ne porte que sur $x \geq 0$ : la boucle ne détecte que les nœuds d'abscisse strictement positive. Pour que `ncross` soit le nombre total de nœuds de $\Psi_n$, celui que l'algorithme 1 compare à $n$, on utilise la parité (Q17). Chaque nœud en $x > 0$ a un symétrique en $-x$ et compte pour deux ; une fonction impaire possède en plus un nœud en $x = 0$.

### Q24
> [!INDICATION]
> Reprendre les blancs du listing 1 dans l'ordre : vecteur nul de taille `imax` (annexe), test de parité de `nodes`, valeurs initiales données par l'énoncé (Q21), initialisation de `ncross` (Q23 : nœud en $x = 0$ d'une fonction impaire), indices qui restent à calculer, relation (11) réindexée pour obtenir `y[i]`, comptage de Q23.

#### Solution
```python
def calcul_y_noeuds(nodes, f):
    "Calcul des valeurs de la fonction d'onde et du nombre de nœuds"

    # Calcul des valeurs initiales y0 et y1
    # Initialisation de la variable y
    y = np.zeros(imax)
    # Nombre pair de nœuds
    if nodes % 2 == 0:
        y[0] = 1
        y[1] = (12 - 10*f[0])*y[0]/(2*f[1])
    # Nombre impair de nœuds
    else:
        y[0] = 0
        y[1] = 1

    # Intégration et comptage du nombre de nœuds
    # Initialisation de la valeur de ncross
    ncross = nodes % 2              # fonction impaire : un nœud en x = 0
    # Boucle de calcul des valeurs de y et du nombre de nœuds
    for i in range(2, imax):
        # Calcul la valeur de y[i]
        y[i] = ((12 - 10*f[i-1])*y[i-1] - f[i-2]*y[i-2])/f[i]
        # Calcul du nombre de nœuds
        if y[i]*y[i-1] < 0:
            ncross = ncross + 2     # nœud en x > 0 et son symétrique en -x
    # Arguments de sortie de la fonction calcul_y_noeuds
    return y, ncross
```

Avec `ncross = 0` et un incrément de 1, `ncross` ne compterait que les nœuds de $x > 0$. Comparé à `nodes`, ce demi-compte ferait converger la dichotomie vers le niveau d'indice $2n$ ou $2n+1$ selon la parité de `nodes` : seul $n = 0$ redonnerait le tableau 1.

> [!PIEGE]
> La boucle commence à `i = 2` (on calcule y[2] à partir de y[0] et y[1]) et va jusqu'à `imax - 1` inclus : `range(2, imax)`. Un `range(2, imax-1)` ferait perdre le dernier point.

### Q25
> [!INDICATION]
> Dichotomie : selon la comparaison de `ncross` à `nodes` (Q18), quelle borne de l'intervalle `[emin, emax]` faut-il remplacer par `e` ? Où prendre ensuite la nouvelle valeur de `e` ?

#### Solution
`ncross` étant connu pour la valeur courante `e` :

1. si `ncross > nodes`, la fonction d'onde a trop de nœuds : `e` est supérieure à $\varepsilon_n$ (Q18) et devient la borne haute, `emax = e` ;
2. sinon, `e` est inférieure ou égale à $\varepsilon_n$ et devient la borne basse, `emin = e` ;
3. la valeur de l'itération suivante est le milieu de l'intervalle mis à jour, `e = (emin + emax)/2`.

### Q26
> [!INDICATION]
> Boucle `while (emax - emin) > 1e-10` ; à chaque tour : milieu de l'intervalle, appels de `calcul_f(e)` puis de `calcul_y_noeuds(nodes, f)`, mise à jour des bornes (Q25). Initialiser `emin = 0` et `emax = np.max(vpot)`.

#### Solution
```python
emin = 0
emax = np.max(vpot)
while (emax - emin) > 1e-10:
    e = (emin + emax)/2            # dichotomie
    f = calcul_f(e)
    y, ncross = calcul_y_noeuds(nodes, f)
    if ncross > nodes:
        emax = e
    else:
        emin = e
```

> [!METHODE]
> Méthode de dichotomie générale : encadrer la racine, couper en deux, éliminer la moitié où le critère (ici le nombre de nœuds) est violé ; convergence géométrique, d'où la tolérance 10⁻¹⁰.

### Q27
> [!INDICATION]
> Lire le tableau 1 : quel écart constant entre deux valeurs successives de $\varepsilon_n$ ?

#### Solution
Les valeurs 0,5 ; 1,5 ; 2,5 ; 3,5 ; 4,5 ; 5,5 forment une suite arithmétique de raison 1 :

$$\boxed{\varepsilon_n = n + \frac{1}{2}}
$$

On retrouve le spectre analytique de l'oscillateur harmonique : $E_n = \hbar\omega(n + \frac{1}{2})$, soit $\varepsilon_n = E_n/(\hbar\omega) = n + \frac{1}{2}$. La résolution numérique redonne bien le résultat quantique connu.

#### Compléments de cours — Partie II.2 (oscillateur harmonique quantique et méthode de Numerov)

**Équation de Schrödinger de l'oscillateur harmonique 1D.** Avec la longueur d'arc $s = r\theta$, le potentiel s'écrit $V = \frac{1}{2}m\omega^{2}s^{2}$. L'abscisse réduite $x = s\sqrt{m\omega/\hbar}$, sans dimension, et $\varepsilon = E/(\hbar\omega)$ donnent l'équation $\Psi''(x) = -2(\varepsilon - x^{2}/2)\Psi$. Niveaux : $\varepsilon_n = n + \frac{1}{2}$, soit $E_n = \hbar\omega(n+\frac{1}{2})$ ; fonctions d'onde $\Psi_n$ de parité $(-1)^n$, avec exactement $n$ nœuds.

**Méthode de Numerov.** Pour une équation de la forme $y'' = -g(x)y$, la discrétisation à l'ordre 4 donne la récurrence :

$$
y_{i+1} = \frac{(12 - 10 f_i)y_i - f_{i-1}y_{i-1}}{f_{i+1}}, \qquad f_i = 1 + \frac{(\Delta x)^{2}}{12}g_i
$$

Elle est bien plus précise qu'un schéma d'Euler pour un coût comparable : son erreur locale est en $(\Delta x)^{6}$ par pas, son erreur globale en $(\Delta x)^{4}$.

**Méthode de tir (shooting) et dichotomie.** Pour trouver la valeur propre $\varepsilon_n$ : on intègre la récurrence depuis $x = 0$ avec les conditions initiales de parité, on compte les nœuds de la solution obtenue, et on ajuste $\varepsilon$ par dichotomie : trop de nœuds → $\varepsilon$ trop grand. Critère d'arrêt : $|emax - emin| < 10^{-10}$.

**numpy (annexe).** `np.zeros(n)` : vecteur nul de taille n ; `np.linspace(a, b, n)` : n points équirépartis entre a et b inclus ; `np.max(v)` : maximum d'un vecteur. Les opérations sur vecteurs (`xmesh**2`, `2*(e - 0.5*xmesh**2)`) sont vectorisées.

**II.3 — Comparaison des différents traitements de la rotation interne**

### Q28
> [!INDICATION]
> Lire le tableau 2 colonne par colonne : comment évolue $S_{ri}$ avec T pour chaque modèle ?

> [!INDICATION]
> Justification statistique : comment évolue le nombre d'états de rotation ou de torsion peuplés quand l'énergie thermique $RT$ augmente devant $V_{max}$ ?

#### Solution
Pour les trois modèles, $S_{ri}$ **croît avec la température**. Justification qualitative : quand $T$ augmente, l'énergie thermique $RT$ (par mole) croît devant la barrière $V_{max}$. De plus en plus de niveaux d'énergie de rotation ou de torsion sont peuplés et la distribution de l'angle $\theta$ s'élargit ; à très haute température, le rotor explore tout $[0, 2\pi[$. Le nombre d'états accessibles augmente, donc l'entropie augmente. Les écarts entre les trois modèles se réduisent quand $T$ croît (à 1 000 K : 17,1 ; 15,6 ; 16,1 J·K⁻¹·mol⁻¹).

### Q29
> [!INDICATION]
> Le modèle empêché est la référence. Quand $RT > V_{max}$ (haute T), quel modèle simple s'en rapproche ? Quand $RT \ll V_{max}$ (basse T) ?

> [!INDICATION]
> Sur le tableau 2, calculer à chaque température l'écart relatif de chacun des deux modèles simples à la rotation empêchée : comment évolue-t-il avec $T$ ? À partir de quelle température a-t-on $RT > V_{max}$ ?

#### Solution
Le modèle de la rotation empêchée étant pris comme référence :

- à **basse température** ($RT \ll V_{max}$) : le modèle de l'**oscillateur harmonique** convient, car le groupe méthyle n'effectue que de petites oscillations autour d'un minimum du potentiel. Il coïncide avec la référence à 100 K (0,7 J·K⁻¹·mol⁻¹) et la sous-estime d'environ 10 % à 298,15 K et à 500 K (6,1 contre 6,8 ; 10,0 contre 11,2). La rotation libre y est inutilisable (7,5 contre 0,7 à 100 K) ;
- à **haute température** ($RT > V_{max}$, soit $T > V_{max}/R \approx 1\,350$ K, par exemple à 2 000 K) : le modèle de la **rotation libre** convient. Son écart à la référence diminue quand $T$ augmente : + 76 % à 298,15 K, + 27 % à 500 K, + 6 % à 1 000 K (17,1 contre 16,1).

À 1 000 K, $RT \approx 8{,}3\ \mathrm{kJ\cdot mol^{-1}}$ reste inférieur à $V_{max}$ : les deux modèles simples encadrent alors la référence à quelques pour cent près (15,6 et 17,1 contre 16,1).

### Q30
> [!INDICATION]
> Classer les trois modèles selon l'extension de la distribution de probabilité de l'angle $\theta$ : uniforme sur $[0,2\pi[$, répartie sur 3 puits, ou concentrée en un puits étroit.

#### Solution
L'entropie mesure l'extension de la distribution de $\theta$ :

- **rotation libre** : $\theta$ uniforme sur $[0, 2\pi[$ → distribution la plus large → $S_{ri}$ maximale ;
- **rotation empêchée** : répartition sur les 3 puits, barrières entre les puits → intermédiaire ;
- **oscillateur harmonique** : $\theta$ confiné au voisinage d'un minimum → distribution la plus étroite → $S_{ri}$ minimale.

$$\boxed{S_{ri}(\text{libre}) \geq S_{ri}(\text{empêchée}) \geq S_{ri}(\text{oscillateur harmonique})}
$$

> [!METHODE]
> Pour comparer des entropies de rotation, toujours se demander « dans quel intervalle de $\theta$ la particule est-elle autorisée à se trouver ? » : plus l'intervalle est grand, plus l'entropie est grande.

#### Compléments de cours — Partie II.1 et II.3 (entropie de rotation interne)

**Rotation libre d'un rotateur interne.** Sous sa forme générale, la contribution à l'entropie molaire fait intervenir le moment d'inertie réduit $I_r$ de la rotation interne et le nombre de symétrie $\sigma$ :

$$
S_{ri} = R\left[\frac{1}{2} + \ln\left(\frac{\sqrt{8\pi^{3} I_r k_B T}}{\sigma h}\right)\right]
$$

Pour deux groupes méthyle identiques de moment d'inertie $I$, le moment réduit vaut $I_r = I/2$, d'où $8\pi^{3}I_r = 4\pi^{3}I$. Avec $\sigma = 3$ (trois positions équivalentes par tour), on retrouve la forme (1) du sujet. Elle croît comme $\frac{1}{2}R\ln T$ : l'entropie de rotation libre augmente lentement avec la température. Le moment d'inertie d'un méthyle autour de l'axe C–C vaut $I = 3m_H(d_{CH}\sin\widehat{CCH})^{2}$ (le carbone est sur l'axe).

**Régimes de rotation.** Si $V_{max} < RT$ : rotation quasi libre (haute température). Si $V_{max} \gg RT$ : petites oscillations autour des minima, modélisées par un oscillateur harmonique (basse température) ; l'entropie y est faible car peu d'états sont peuplés. Entre les deux, la rotation empêchée (puits à 3 minima) doit être traitée quantiquement.

**Lecture d'un tableau de modèles.** Pour comparer des modèles, regarder à chaque température l'écart à la valeur de référence : le modèle valide est celui dont l'écart reste faible dans le régime où il s'applique.

## Bilan

**Méthodes à retenir** :

- Isomérie de conformation et conformères ; représentations de Cram/Newman ; barrière de torsion lue comme max − min sur le graphe de $V(\theta)$, ici $V_{max} = 11{,}2\ \mathrm{kJ\cdot mol^{-1}}$ (Q1–Q4).
- Comparaison $V_{max}$ / $RT$ pour choisir le régime de rotation (Q5) — toujours dans la même unité.
- Moment d'inertie d'un méthyle : $I = 3m_H(d_{CH}\sin\widehat{CCH})^{2} \approx 5{,}21\times10^{-47}\ \mathrm{kg\cdot m^{2}}$ ; entropie de rotation libre $S_{ri} = R[\frac{1}{2} + \ln(\sqrt{4\pi^{3}Ik_BT}/3h)] \approx 12{,}1\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ à 298,15 K (Q6–Q7).
- Oscillateur harmonique quantique : adimensionnement $\varepsilon = E/(\hbar\omega)$, $x$ sans dimension, équation $\Psi'' = -2(\varepsilon - x^{2}/2)\Psi$ (Q8–Q10) ; spectre $\varepsilon_n = n + \frac{1}{2}$ (Q27).
- Méthode de Numerov : récurrence $y_{i+1} = [(12-10f_i)y_i - f_{i-1}y_{i-1}]/f_{i+1}$ avec $f_i = 1 + (\Delta x)^{2}g_i/12$ (Q12–Q15) ; nombre de nœuds de l'état $n$ égal à $n$, parité $(-1)^n$ (Q16–Q17) ; méthode de tir + dichotomie (Q18, Q25–Q26).
- Python/numpy : `np.zeros`, `np.linspace`, `np.max`, opérations vectorisées, test de parité `nodes % 2 == 0`, comptage des nœuds `y[i]*y[i-1] < 0`, étendu à tout l'axe par parité (Q19–Q26).
- Comparaison de modèles : $S_{ri}$ croît avec T ; libre valable à haute T, oscillateur à basse T ; $S_{ri}(\text{libre}) \geq S_{ri}(\text{empêchée}) \geq S_{ri}(\text{oscillateur})$ (Q28–Q30).

**Pré-requis à revoir** : stéréoisomérie (conformation/configuration), projections de Cram et Newman, physique statistique de la rotation interne, équation de Schrödinger et oscillateur harmonique 1D, développements limités et discrétisation, méthodes numériques (Numerov, dichotomie), bases de Python/numpy.

**Questions classiques transposables à d'autres sujets** : Q6 (moment d'inertie d'un groupement méthyle), Q7 (formule d'entropie de rotation libre), Q12–Q15 (Numerov, à recopier), Q16–Q18 (nœuds et parité des états propres, méthode de tir), Q19–Q26 (schéma complet de résolution numérique en Python), Q28–Q30 (comparaison qualitative de modèles via un tableau de valeurs).
