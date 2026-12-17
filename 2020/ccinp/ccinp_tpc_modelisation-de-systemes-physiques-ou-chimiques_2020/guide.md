# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Modélisation de la filière TPC du concours CCINP, session 2020 (mercredi 6 mai, 8 h – 12 h, **durée 4 h**, calculatrices autorisées, sujet de 12 pages dont une annexe numpy). Le sujet s'intéresse au **calcul de la contribution de la rotation interne du groupe méthyle à l'entropie de la molécule d'éthane C₂H₆**, un problème classique de chimie-physique : les logiciels de chimie quantique calculent mal cette contribution, qu'il faut corriger à la main.

**Découpage et notions mobilisées** — deux parties, **30 questions** :

- **Partie I — conformations de l'éthane (Q1–Q4)** : stéréoisomérie (isomérie de conformation, conformères), représentations de Cram et de Newman, énergie potentielle de torsion $V(\theta)$ sinusoïdale et barrière $V_{max}$ (figure 2) ;
- **Partie II — entropie de rotation interne $S_{ri}$ (Q5–Q30)** : distinction rotation libre / empêchée selon $V_{max}$ devant $RT$ (Q5) ; modèle de la rotation libre (Q6–Q7 : moment d'inertie d'un méthyle, entropie à 298,15 K) ; modèle de l'oscillateur harmonique quantique (Q8–Q10 : équation de Schrödinger réduite) résolu numériquement par la **méthode de Numerov** (Q11–Q15) et une **dichotomie** sur l'énergie, avec **programmation Python/numpy** (Q16–Q27) ; comparaison des trois modèles à l'aide du tableau 2 (Q28–Q30).

**Difficulté et gestion du temps** : 4 h pour 30 questions, soit environ 8 minutes par question en moyenne. Les questions de cours ou de calcul direct (Q1, Q3, Q5, Q6, Q7, Q9, Q11, Q14, Q16, Q19, Q20, Q27) rapportent vite des points : les traiter en priorité. La chaîne Numerov (Q12–Q15) et le code (Q21–Q26) demandent du soin mais suivent un schéma imposé. Ne pas bloquer sur une figure illisible : la méthode suffit souvent.

**Questions abordables à ne pas laisser passer** : Q1–Q5 (cours et comparaisons simples), Q6–Q7 (calculs numériques guidés), Q19–Q20, Q22 (code court), Q24 (recopie du listing), Q26 (boucle while), Q27 (lecture de tableau), Q28–Q30 (commentaires qualitatifs du tableau 2).

**Limite de la source** : extraction texte sans OCR ; les figures 1 à 5 sont des images. Pour les questions qui s'y appuient (Q2, Q4, Q16–Q18), la méthode est donnée et la réponse déductible du texte ou du cours, avec la limite signalée (voir la revue).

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
```text
   Vue dans l'axe C-C : C = carbone avant, (C) = carbone arrière (cercle).

   DÉCALÉE :                            ÉCLIPSÉE :

        H (avant)                        H (avant)
          \                                |
     H —  C  — H                   H —  C  — H
          /                                |
        H (avant)                        H (avant)
       (C)                              (C)
       / | \                            | | |
      H  H  H                          H  H  H
   (décalés de 60°)                 (à l'aplomb des H avant)
```

En projection de Cram (liaison C–C dans le plan, liaisons avant en trait plein, arrière en pointillés) : en conformation **décalée**, les H d'un méthyle se placent entre ceux de l'autre ; en conformation **éclipsée**, ils sont alignés deux à deux (à l'aplomb les uns des autres).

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

Lecture sur la figure 2 : $\boxed{V_{max} \approx 12\ \mathrm{kJ\cdot mol^{-1}}}$. (La figure est une image non OCRisée dans l'extraction : la valeur retenue est la barrière de rotation usuelle de l'éthane, cohérente avec le tableau 2 — à 100 K les modèles empêché et oscillateur coïncident, ce qui n'est possible que si $RT < V_{max}$. Limite signalée dans la revue.)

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

Avec $V_{max} \approx 12\ \mathrm{kJ\cdot mol^{-1}}$ :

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
r = 0{,}1094\times10^{-9}\ \mathrm{m} \times \sin(111{,}4°) \approx 1{,}018\times10^{-10}\ \mathrm{m}
$$

$$
I = \sum_i m_i r_i^{2} = 3\,m_H\,r^{2}
$$

$$\boxed{I = 3 \times 1{,}6737\times10^{-27} \times (1{,}018\times10^{-10})^{2} \approx 5{,}21\times10^{-47}\ \mathrm{kg\cdot m^{2}}}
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

Le tableau 2 annonce 12,0 J·K⁻¹·mol⁻¹ pour la rotation libre à 298,15 K : le calcul est cohérent (écart d'arrondi).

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
> $x = r\theta$ : quelle est la dimension de $r$ ? du radian ?

#### Solution
$$
[x] = [r]\,[\theta] = L
$$

**$x$ est une longueur** (arc de cercle de rayon $r$), en mètres : le radian est sans dimension.

### Q10
> [!INDICATION]
> Avec $\omega = \sqrt{K/(mr^{2})}$, réécrire $V = \frac{1}{2}K\theta^{2}$ en fonction de $x$ et $\omega$, puis poser $\varepsilon = E/(\hbar\omega)$.

> [!INDICATION]
> Pour obtenir (6), rendre l'abscisse sans dimension ($x \to x\sqrt{m\omega/\hbar}$). Vérifier que $[\hbar\omega] = [E]$.

#### Solution
$V = \frac{1}{2}K\theta^{2} = \frac{K}{2r^{2}}x^{2} = \frac{1}{2}m\omega^{2}x^{2}$. L'équation de Q8 s'écrit alors, avec l'abscisse sans dimension notée $x$ dans (6) :

$$
\frac{d^{2}\Psi}{dx^{2}} = -2\left(\varepsilon - \frac{x^{2}}{2}\right)\Psi
$$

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
g(x) = 2\varepsilon - \frac{1}{2}x^{2}
$$

### Q12
> [!INDICATION]
> Écrire le DL de $y_{i+1}$ et de $y_{i-1}$ à l'ordre 4 (les dérivées $y'$, $y'''$ sont utiles). Sommmer : que deviennent les termes impairs ?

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
$$
y_{i+1} + y_{i-1} = 2y_i - (\Delta x)^{2}g_i y_i - \frac{(\Delta x)^{2}}{12}\left(g_{i+1}y_{i+1} + g_{i-1}y_{i-1} - 2g_i y_i\right)
$$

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
> Propriété générale des Sturm-Liouville : le n-ième état propre (par énergie croissante) a exactement n nœuds — c'est ce qui fonde la méthode de tir (comptage des nœuds).

### Q17
> [!INDICATION]
> Lire la parité de $\Psi_0$, $\Psi_1$, $\Psi_2$ sur la figure 4. Pourquoi la densité de probabilité permet-elle de se restreindre à $x \geq 0$ ?

#### Solution
$\Psi_0$ et $\Psi_2$ sont paires, $\Psi_1$ impaire : le potentiel étant pair, les états propres ont une parité définie. $|\Psi_n(x)|^{2}$ étant paire, l'intégrale sur $\mathbb{R}$ vaut le double de celle sur $[0, +\infty[$ : **on restreint l'intégration à $x \geq 0$**.

$$
\boxed{\Psi_n(-x) = (-1)^{n}\,\Psi_n(x)}
$$

### Q18
> [!INDICATION]
> Sur la figure 5, compter les nœuds de la courbe obtenue pour $\varepsilon > \varepsilon_2$ et comparer à $n = 2$.

#### Solution
Pour $\varepsilon > \varepsilon_2$, la fonction d'onde possède **un nœud de plus** (3 au lieu de 2) avant de diverger :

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
> `np.linspace(xmin, xmax, imax)` crée directement le vecteur des abscisses. Le potentiel est $V_i = \frac{1}{2}x_i^{2}$.

#### Solution
```python
xmesh = np.linspace(xmin, xmax, imax)
vpot = 0.5*xmesh**2
```

### Q21
> [!INDICATION]
> Cas pair : utiliser la parité de Q17, $y_{-1} = y_1$, et la parité de $g$ donc $f_{-1} = f_1$. Appliquer la relation (11) en $i = 0$.

#### Solution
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
> $g_i = 2e - \frac{1}{2}x_i^{2}$ (Q11 avec $\varepsilon = e$) ; puis $f = 1 + (dx)^{2}g/12$ (Q15). Vectoriellement avec numpy.

#### Solution
```python
def calcul_f(e):
    "Calcul du vecteur f pour l'energie reduite e"
    g = 2*e - 0.5*xmesh**2
    f = 1 + (dx**2/12)*g
    return f
```

### Q23
> [!INDICATION]
> Un nœud = un point où la fonction d'onde change de signe entre deux abscisses consécutives. Quel test simple sur les valeurs successives de $y$ ?

#### Solution
On compte les changements de signe : dans la boucle, le test `y[i]*y[i-1] < 0` ajoute 1 au compteur à chaque nœud franchi (le produit de deux valeurs consécutives est négatif de part et d'autre d'un nœud).

### Q24
> [!INDICATION]
> Remplir chaque blanc du listing 1 avec les expressions établies en Q19–Q23 : `np.zeros(imax)`, test `nodes % 2 == 0`, initialisations, `ncross = 0`, boucle `for i in range(2, imax)`, récurrence (11) réindexée, test de signe, `return y, ncross`.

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
    ncross = 0
    # Boucle de calcul des valeurs de y et du nombre de nœuds
    for i in range(2, imax):
        # Calcul la valeur de y[i]
        y[i] = ((12 - 10*f[i-1])*y[i-1] - f[i-2]*y[i-2])/f[i]
        # Calcul du nombre de nœuds
        if y[i]*y[i-1] < 0:
            ncross = ncross + 1
    # Arguments de sortie de la fonction calcul_y_noeuds
    return y, ncross
```

> [!PIEGE]
> La boucle commence à `i = 2` (on calcule y[2] à partir de y[0] et y[1]) et s'arrête à `imax - 1` exclus : `range(2, imax)`. Un `range(2, imax-1)` ferait perdre le dernier point.

### Q25
> [!INDICATION]
> Dichotomie : $e$ au milieu de $[emin, emax]$ ; calculer $f$ puis compter les nœuds ; selon le test (Q18), réaffecter $emax$ ou $emin$.

#### Solution
Algorithme de l'itération suivante :

1. $e = (emin + emax)/2$ ;
2. $f = calcul\_f(e)$ ;
3. $y,\ ncross = calcul\_y\_noeuds(nodes, f)$ ;
4. si $ncross > nodes$ : $emax = e$ ; sinon $emin = e$.

### Q26
> [!INDICATION]
> Boucle `while (emax - emin) > 1e-10` ; à l'intérieur, les trois appels de Q25. Initialiser `emin = 0` et `emax = np.max(vpot)`.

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

**Équation de Schrödinger de l'oscillateur harmonique 1D.** Pour $V = \frac{1}{2}m\omega^{2}x^{2}$, l'équation sans dimension est $\Psi''(\xi) = -2(\varepsilon - \xi^{2}/2)\Psi$ avec $\xi = x\sqrt{m\omega/\hbar}$ et $\varepsilon = E/(\hbar\omega)$. Niveaux : $\varepsilon_n = n + \frac{1}{2}$, soit $E_n = \hbar\omega(n+\frac{1}{2})$ ; fonctions d'onde $\Psi_n$ de parité $(-1)^n$, avec exactement $n$ nœuds.

**Méthode de Numerov.** Pour une équation de la forme $y'' = -g(x)y$, la discrétisation à l'ordre 4 donne la récurrence :

$$
y_{i+1} = \frac{(12 - 10 f_i)y_i - f_{i-1}y_{i-1}}{f_{i+1}}, \qquad f_i = 1 + \frac{(\Delta x)^{2}}{12}g_i
$$

Elle est bien plus précise qu'Euler (erreur en $(\Delta x)^{4}$ par pas) pour un coût de calcul identique.

**Méthode de tir (shooting) et dichotomie.** Pour trouver la valeur propre $\varepsilon_n$ : on intègre la récurrence depuis $x = 0$ avec les conditions initiales de parité, on compte les nœuds de la solution obtenue, et on ajuste $\varepsilon$ par dichotomie : trop de nœuds → $\varepsilon$ trop grand. Critère d'arrêt : $|emax - emin| < 10^{-10}$.

**numpy (annexe).** `np.zeros(n)` : vecteur nul de taille n ; `np.linspace(a, b, n)` : n points équirépartis entre a et b inclus ; `np.max(v)` : maximum d'un vecteur. Les opérations sur vecteurs (`xmesh**2`, `2*e - 0.5*xmesh**2`) sont vectorisées.

**II.3 — Comparaison des différents traitements de la rotation interne**

### Q28
> [!INDICATION]
> Lire le tableau 2 colonne par colonne : comment évolue $S_{ri}$ avec T pour chaque modèle ?

> [!INDICATION]
> Justification statistique : que devient le peuplement des états de rotation quand $k_BT$ dépasse $V_{max}$ ?

#### Solution
Pour les trois modèles, $S_{ri}$ **croît avec la température**. Justification qualitative : quand $T$ augmente, $k_BT$ devient grand devant la barrière $V_{max}$ ; de plus en plus d'états de rotation sont peuplés et la distribution de l'angle $\theta$ s'élargit (le rotor explore tout $[0, 2\pi[$). Le désordre rotationnel augmente, donc l'entropie augmente. À haute température, les trois modèles convergent vers la rotation libre (à 1 000 K : 17,1 ; 15,6 ; 16,1 J·K⁻¹·mol⁻¹).

### Q29
> [!INDICATION]
> Le modèle empêché est la référence. Quand $RT > V_{max}$ (haute T), quel modèle simple s'en rapproche ? Quand $RT \ll V_{max}$ (basse T) ?

> [!INDICATION]
> Vérifier sur le tableau 2 : à 100 K et 1 000 K, lequel des deux autres modèles est le plus proche de la valeur empêchée ?

#### Solution
- **haute température** ($RT > V_{max}$, ex. 1 000 K) : le modèle de **rotation libre** suffit (17,1 contre 16,1 J·K⁻¹·mol⁻¹) ;
- **basse température** ($RT \ll V_{max}$, ex. 100 K, 298 K, 500 K) : le modèle d'**oscillateur harmonique** suffit (0,7 ; 6,1 ; 10,0 contre 0,7 ; 6,8 ; 11,2 J·K⁻¹·mol⁻¹), car la rotation se fait par petits débattements autour des minima.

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

**Rotation libre d'un rotateur interne.** La contribution à l'entropie molaire s'écrit, avec le nombre de symétrie $\sigma = 3$ du groupe méthyle :

$$
S_{ri} = R\left[\frac{1}{2} + \ln\left(\frac{\sqrt{8\pi^{3} I k_B T}}{\sigma h}\right)\right]
$$

qui est la forme (1) du sujet (avec $\sigma = 3$ au dénominateur). Elle croît comme $\frac{1}{2}R\ln T$ : l'entropie de rotation libre augmente lentement avec la température. Le moment d'inertie d'un méthyle autour de l'axe C–C vaut $I = 3m_H(d_{CH}\sin\widehat{CCH})^{2}$ (le carbone est sur l'axe).

**Régimes de rotation.** Si $V_{max} < RT$ : rotation quasi libre (haute température). Si $V_{max} \gg RT$ : petits oscillations autour des minima, modélisées par un oscillateur harmonique (basse température) ; l'entropie y est faible car peu d'états sont peuplés. Entre les deux, la rotation empêchée (puits à 3 minima) doit être traitée quantiquement.

**Lecture d'un tableau de modèles.** Pour comparer des modèles, regarder à chaque température l'écart à la valeur de référence : le modèle valide est celui dont l'écart reste faible dans le régime où il s'applique.

## Bilan

**Méthodes à retenir** :

- Isomérie de conformation et conformères ; représentations de Cram/Newman ; barrière de torsion lue comme max − min sur le graphe de $V(\theta)$ (Q1–Q4).
- Comparaison $V_{max}$ / $RT$ pour choisir le régime de rotation (Q5) — toujours dans la même unité.
- Moment d'inertie d'un méthyle : $I = 3m_H(d_{CH}\sin\widehat{CCH})^{2} \approx 5{,}21\times10^{-47}\ \mathrm{kg\cdot m^{2}}$ ; entropie de rotation libre $S_{ri} = R[\frac{1}{2} + \ln(\sqrt{4\pi^{3}Ik_BT}/3h)] \approx 12{,}1\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ à 298,15 K (Q6–Q7).
- Oscillateur harmonique quantique : adimensionnement $\varepsilon = E/(\hbar\omega)$, $x$ sans dimension, équation $\Psi'' = -2(\varepsilon - x^{2}/2)\Psi$ (Q8–Q10) ; spectre $\varepsilon_n = n + \frac{1}{2}$ (Q27).
- Méthode de Numerov : récurrence $y_{i+1} = [(12-10f_i)y_i - f_{i-1}y_{i-1}]/f_{i+1}$ avec $f_i = 1 + (\Delta x)^{2}g_i/12$ (Q12–Q15) ; nombre de nœuds de l'état $n$ égal à $n$, parité $(-1)^n$ (Q16–Q17) ; méthode de tir + dichotomie (Q18, Q25–Q26).
- Python/numpy : `np.zeros`, `np.linspace`, `np.max`, opérations vectorisées, test de parité `nodes % 2 == 0`, comptage des nœuds `y[i]*y[i-1] < 0` (Q19–Q26).
- Comparaison de modèles : $S_{ri}$ croît avec T ; libre valable à haute T, oscillateur à basse T ; $S_{ri}(\text{libre}) \geq S_{ri}(\text{empêchée}) \geq S_{ri}(\text{oscillateur})$ (Q28–Q30).

**Pré-requis à revoir** : stéréoisomérie (conformation/configuration), projections de Cram et Newman, physique statistique de la rotation interne, équation de Schrödinger et oscillateur harmonique 1D, développements limités et discrétisation, méthodes numériques (Numerov, dichotomie), bases de Python/numpy.

**Questions classiques transposables à d'autres sujets** : Q6 (moment d'inertie d'un groupement méthyle), Q7 (formule d'entropie de rotation libre), Q12–Q15 (Numerov, à recopier), Q16–Q18 (nœuds et parité des états propres, méthode de tir), Q19–Q26 (schéma complet de résolution numérique en Python), Q28–Q30 (comparaison qualitative de modèles via un tableau de valeurs).

**Limites** : les figures 1 à 5 sont des images non OCRisées ; seules la méthode et les réponses déductibles du texte ou du cours ont été données (notamment $V_{max} \approx 12\ \mathrm{kJ\cdot mol^{-1}}$ en Q4, valeur usuelle de la barrière de l'éthane). Voir la revue pour le détail.
