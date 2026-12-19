# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/16f769ffe1cd1a37aae46035caceba1158131703#diff-47dab958925687a49ebf942e00d090d7a54dc6e5cb1894a1b10d1f2422aca238) |

## Présentation du sujet

Épreuve de Modélisation de la filière TPC du concours CCINP, session 2020 (mercredi 6 mai, 8 h – 12 h, durée 4 h, calculatrices autorisées). Le sujet porte sur le **calcul de la contribution de la rotation interne du groupe méthyle à l'entropie de la molécule d'éthane C₂H₆**.

Deux parties et 30 questions :

- **Partie I (Q1–Q4)** : conformations de l'éthane — isomérie de conformation, projections de Cram et de Newman, énergie potentielle de torsion et barrière $V_{max}$ (figure 2) ;
- **Partie II (Q5–Q30)** : contribution $S_{ri}$ de la rotation interne à l'entropie — type de rotation selon la température (Q5), modèle de la rotation libre (Q6–Q7 : moment d'inertie puis entropie à 298,15 K), modèle de l'oscillateur harmonique quantique résolu numériquement par la méthode de Numerov et une dichotomie, avec programmation Python/numpy (Q8–Q27), puis comparaison des trois modèles (Q28–Q30).

Notions mobilisées : stéréoisomérie, physique statistique (entropie de rotation interne), mécanique quantique (oscillateur harmonique unidimensionnel, équation de Schrödinger), méthodes numériques (Numerov, dichotomie, comptage de nœuds), Python et numpy (annexe page 12).

## Partie I — Étude des conformations de la molécule d'éthane

### Q1
#### Solution
Des espèces dont la structure ne diffère que par la rotation autour d'une liaison simple C–C relèvent de l'**isomérie de conformation** (stéréoisomérie de conformation). Les isomères correspondants sont appelés **isomères de conformation**, ou **conformères**.

### Q2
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

### Q3
#### Solution
Les **minima** de la courbe de la figure 2 (0°, 120°, 240°, 360°) correspondent à la conformation **décalée** ; les **maxima** (60°, 180°, 300°) à la conformation **éclipsée**.

Origine de la variation : les **répulsions entre les doublets liants des liaisons C–H** des deux groupes méthyle (interactions H···H dites éclipsées), maximales quand les liaisons C–H sont éclipsées, minimales quand elles sont décalées (contrainte de torsion).

### Q4
#### Solution
La barrière d'énergie potentielle se lit comme l'écart entre un maximum et le minimum suivant de la courbe :

$$
V_{max} = E_{max} - E_{min}
$$

Sur la figure 2, les minima sont à 0 et les maxima sur la droite en pointillés graduée à 11,2 kJ·mol⁻¹ :

$$
\boxed{V_{max} = 11{,}2\ \mathrm{kJ\cdot mol^{-1}}}
$$

Cette barrière est franchie trois fois par tour (maxima en 60°, 180° et 300°).

## Partie II — Contribution de la rotation interne du groupe méthyle à l'entropie de la molécule d'éthane

### Q5
#### Solution
$$
RT(100\ \mathrm{K}) = 8{,}314 \times 100 \approx 831\ \mathrm{J\cdot mol^{-1}} \approx 0{,}83\ \mathrm{kJ\cdot mol^{-1}}
$$

$$
RT(2\,000\ \mathrm{K}) = 8{,}314 \times 2\,000 \approx 16{,}6\ \mathrm{kJ\cdot mol^{-1}}
$$

Avec $V_{max} = 11{,}2\ \mathrm{kJ\cdot mol^{-1}}$ (Q4) :

- à **100 K** : $RT \approx 0{,}83\ \mathrm{kJ\cdot mol^{-1}} < V_{max}$ → **rotation empêchée** ;
- à **2 000 K** : $RT \approx 16{,}6\ \mathrm{kJ\cdot mol^{-1}} > V_{max}$ → **rotation libre**.

**II.1 — Calcul de la contribution à l'entropie pour une rotation libre**

### Q6
#### Solution
Le carbone du groupe méthyle est sur l'axe de rotation : seuls les trois atomes d'hydrogène contribuent. La distance de chaque H à l'axe (C–C) est :

$$
r = d_{CH}\,\sin(\widehat{CCH})
$$

$$
r = 0{,}1094\times10^{-9}\ \mathrm{m} \times \sin(111{,}4°) \approx 1{,}019\times10^{-10}\ \mathrm{m}
$$

$$
I = \sum_i m_i r_i^{2} = 3\,m_H\,r^{2}
$$

$$\boxed{I = 3 \times 1{,}6737\times10^{-27}\ \mathrm{kg} \times (1{,}019\times10^{-10}\ \mathrm{m})^{2} \approx 5{,}21\times10^{-47}\ \mathrm{kg\cdot m^{2}}}
$$

### Q7
#### Solution
Formule (1) appliquée à $T = 298{,}15$ K avec $I = 5{,}21\times10^{-47}\ \mathrm{kg\cdot m^{2}}$, $h = 6{,}626\times10^{-34}$ J·s et $k_B = 1{,}381\times10^{-23}$ J·K⁻¹ :

$$
S_{ri} = R\left[\frac{1}{2} + \ln\left(\frac{\sqrt{4\pi^{3} I k_B T}}{3h}\right)\right]
$$

$$
\frac{\sqrt{4\pi^{3} I k_B T}}{3h} \approx \frac{5{,}1581\times10^{-33}}{1{,}9878\times10^{-33}} \approx 2{,}5949
$$

$$\boxed{S_{ri}(298{,}15\ \mathrm{K}) = 8{,}314 \times \left(0{,}5 + \ln 2{,}5949\right) \approx 12{,}08\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}
$$

Les données les moins précises ($h$, $k_B$, $R$, la longueur C–H, l'angle) ont quatre chiffres significatifs : le résultat s'écrit avec quatre chiffres au plus, soit 12,1 J·K⁻¹·mol⁻¹ avec trois chiffres. Le tableau 2 donne 12,0 J·K⁻¹·mol⁻¹ pour la rotation libre à 298,15 K : l'accord est à moins de 1 % près.

**II.2 — Calcul de la contribution à l'entropie pour un oscillateur harmonique**

### Q8
#### Solution
Si $r$ et $z$ sont constants, $\partial\Psi/\partial r = \partial\Psi/\partial z = 0$ et il reste :

$$
\Delta(\Psi) = \frac{1}{r^{2}}\frac{\partial^{2}\Psi}{\partial\theta^{2}}
$$

L'équation de Schrödinger (4) devient :

$$
-\frac{\hbar^{2}}{2mr^{2}}\frac{\partial^{2}\Psi}{\partial\theta^{2}} + V(\theta)\Psi = E\Psi
$$

soit, sous la forme demandée :

$$
G(\Psi) = \left(E - V(\theta)\right)\Psi
$$

avec l'opérateur :

$$
G = -\frac{\hbar^{2}}{2mr^{2}}\frac{\partial^{2}}{\partial\theta^{2}}
$$

### Q9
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

### Q10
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

Vérification : $[\hbar\omega] = \mathrm{J\cdot s} \times \mathrm{s^{-1}} = \mathrm{J} = [E]$, donc $\varepsilon$ est **sans dimension**.

### Q11
#### Solution
Par identification entre l'équation (6), $\Psi'' = -2\left(\varepsilon - \frac{x^{2}}{2}\right)\Psi$, et l'équation (7), $y'' = -g(x)y(x)$ :

$$
y(x) = \Psi(x)
$$

$$
g(x) = 2\left(\varepsilon - \frac{1}{2}x^{2}\right) = 2\varepsilon - x^{2}
$$

### Q12
#### Solution
Développement limité de $y_{i\pm1}$ à l'ordre 4 autour de $x_i$ :

$$
y_{i\pm1} = y_i \pm \Delta x\,y_i' + \frac{(\Delta x)^{2}}{2}y_i'' \pm \frac{(\Delta x)^{3}}{6}y_i''' + \frac{(\Delta x)^{4}}{24}y_i'''' + o\left((\Delta x)^{4}\right)
$$

En sommant, les termes impairs se compensent :

$$\boxed{y_{i+1} + y_{i-1} = 2y_i + (\Delta x)^{2}y_i'' + \frac{(\Delta x)^{4}}{12}y_i''''}
$$

### Q13
#### Solution
Développement limité à l'ordre 2 de $\lambda_{i\pm1}$ :

$$
\lambda_{i\pm1} = \lambda_i \pm \Delta x\,\lambda_i' + \frac{(\Delta x)^{2}}{2}\lambda_i'' + o\left((\Delta x)^{2}\right)
$$

En sommant les deux développements, les termes en $\lambda_i'$ se compensent :

$$
\lambda_{i+1} + \lambda_{i-1} - 2\lambda_i = (\Delta x)^{2}\lambda_i'' + o\left((\Delta x)^{2}\right)
$$

Comme $\lambda = y''$, on a $\lambda'' = y''''$, d'où :

$$\boxed{y_i'''' = \frac{\lambda_{i+1} + \lambda_{i-1} - 2\lambda_i}{(\Delta x)^{2}}}
$$

### Q14
#### Solution
L'équation (7) évaluée au point $x_i$ :

$$
y_i'' = -g_i\,y_i
$$

soit, avec $\lambda_i = y_i''$ :

$$\boxed{\lambda_i = -g_i\,y_i}
$$

### Q15
#### Solution
En reportant Q13 et Q14 dans (8) :

$$
y_{i+1} + y_{i-1} = 2y_i - (\Delta x)^{2}g_i y_i - \frac{(\Delta x)^{2}}{12}\left(g_{i+1}y_{i+1} + g_{i-1}y_{i-1} - 2g_i y_i\right)
$$

En regroupant les termes en $y_{i+1}$, $y_i$ et $y_{i-1}$, on retrouve la forme (10) :

$$
y_{i+1}\left(1 + g_{i+1}\frac{(\Delta x)^{2}}{12}\right) = 2y_i\left(1 - 5g_i\frac{(\Delta x)^{2}}{12}\right) - y_{i-1}\left(1 + g_{i-1}\frac{(\Delta x)^{2}}{12}\right)
$$

Avec $f_i = 1 + g_i\frac{(\Delta x)^{2}}{12}$, les parenthèses de $y_{i+1}$ et de $y_{i-1}$ valent $f_{i+1}$ et $f_{i-1}$. Dans celle de $y_i$, on remplace $g_i\frac{(\Delta x)^{2}}{12}$ par $f_i - 1$ :

$$
2\left(1 - 5(f_i - 1)\right) = 12 - 10 f_i
$$

L'équation (10) s'écrit donc :

$$
f_{i+1}y_{i+1} = \left(12 - 10 f_i\right)y_i - f_{i-1}y_{i-1}
$$

$$\boxed{y_{i+1} = \frac{(12 - 10 f_i)\,y_i - f_{i-1}\,y_{i-1}}{f_{i+1}}}
$$

### Q16
#### Solution
Sur la figure 4, $\Psi_0$ n'a aucun nœud, $\Psi_1$ en a un, $\Psi_2$ en a deux, etc. :

$$\boxed{\text{le nombre de nœuds de } \Psi_n \text{ vaut } n}
$$

### Q17
#### Solution
Sur la figure 4, les courbes de $\Psi_0$, $\Psi_2$ et $\Psi_4$ sont symétriques par rapport à l'axe des ordonnées (fonctions paires) ; celles de $\Psi_1$, $\Psi_3$ et $\Psi_5$ sont symétriques par rapport à l'origine (fonctions impaires). Les valeurs de $\Psi_n$ pour $x < 0$ se déduisent donc de celles calculées pour $x \geq 0$ : **il suffit d'intégrer numériquement l'équation (6) sur les valeurs positives de $x$**.

$$
\boxed{\Psi_n(-x) = (-1)^{n}\,\Psi_n(x)}
$$

### Q18
#### Solution
Sur la figure 5, pour $\varepsilon = \varepsilon_2$, la fonction d'onde s'annule une seule fois sur $x > 0$ (vers $x \approx 0{,}7$), puis tend vers 0 par valeurs négatives. Pour $\varepsilon > \varepsilon_2$, elle recoupe l'axe une seconde fois (au-delà de $x \approx 5$) avant de diverger vers $+\infty$ : elle possède **un nœud de plus** sur $x > 0$, donc par parité quatre nœuds au lieu de deux sur tout l'axe. Pour $\varepsilon < \varepsilon_2$, elle diverge vers $-\infty$ sans nœud supplémentaire.

$$\boxed{\varepsilon > \varepsilon_n \ \Rightarrow\ \text{nombre de nœuds} > n}
$$

### Q19
#### Solution
100 intervalles entre $x_{min}$ et $x_{max}$ donnent **101 points** :

$$\boxed{imax = 101}
$$

```python
xmin = 0
xmax = 6
imax = 101
dx = (xmax - xmin)/(imax - 1)      # dx = 6/100 = 0.06
```

### Q20
#### Solution
```python
xmesh = np.linspace(xmin, xmax, imax)
vpot = 0.5*xmesh**2
```

### Q21
#### Solution
Cas pair : $\Psi$ est paire, donc $y_{-1} = y_1$, et $g$ est paire, donc $f_{-1} = f_1$. La relation (11) écrite en $i = 0$ donne :

$$
f_1 y_1 = (12 - 10 f_0)y_0 - f_{-1}y_{-1} = (12 - 10 f_0)y_0 - f_1 y_1
$$

$$
2 f_1 y_1 = (12 - 10 f_0)\,y_0
$$

$$\boxed{y_1 = \frac{(12 - 10 f_0)\,y_0}{2 f_1}}
$$

### Q22
#### Solution
```python
def calcul_f(e):
    "Calcul du vecteur f pour l'energie reduite e"
    g = 2*(e - 0.5*xmesh**2)       # g_i = 2(e - x_i**2/2), Q11
    f = 1 + (dx**2/12)*g           # f_i = 1 + g_i*dx**2/12, Q15
    return f
```

### Q23
#### Solution
Méthode simple : un nœud correspond à un **changement de signe** de la fonction d'onde entre deux points consécutifs. Dans la boucle, on teste si $y_i\,y_{i-1} < 0$ et on incrémente alors le compteur.

L'intégration ne porte que sur $x \geq 0$ : la boucle ne détecte que les nœuds d'abscisse strictement positive. Pour que `ncross` soit le nombre total de nœuds de $\Psi_n$, celui que l'algorithme 1 compare à $n$, on utilise la parité (Q17) : chaque nœud en $x > 0$ a un symétrique en $-x$ et compte pour deux, et une fonction impaire possède en plus un nœud en $x = 0$.

### Q24
#### Solution
Code complété (les blancs du listing 1) :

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

Avec `ncross = 0` et un incrément de 1, `ncross` ne compterait que les nœuds de $x > 0$. Comparé à `nodes`, ce demi-compte ferait converger la dichotomie vers $\varepsilon_{2n}$ pour $n$ pair et vers $\varepsilon_{2n+1}$ pour $n$ impair : seul $n = 0$ redonnerait le tableau 1.

### Q25
#### Solution
`ncross` étant connu pour la valeur courante `e` :

1. si `ncross > nodes`, la fonction d'onde a trop de nœuds : `e` est supérieure à $\varepsilon_n$ (Q18) et devient la borne haute, `emax = e` ;
2. sinon, `e` est inférieure ou égale à $\varepsilon_n$ et devient la borne basse, `emin = e` ;
3. la valeur de l'itération suivante est le milieu de l'intervalle mis à jour, `e = (emin + emax)/2`.

### Q26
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

### Q27
#### Solution
Les valeurs du tableau 1 (0,5 ; 1,5 ; 2,5 ; 3,5 ; 4,5 ; 5,5) forment une suite arithmétique de raison 1 :

$$\boxed{\varepsilon_n = n + \frac{1}{2}}
$$

On retrouve le spectre de l'oscillateur harmonique : $E_n = \hbar\omega\left(n + \frac{1}{2}\right)$, soit $\varepsilon_n = E_n/(\hbar\omega) = n + \frac{1}{2}$.

**II.3 — Comparaison des différents traitements de la rotation interne**

### Q28
#### Solution
D'après le tableau 2, $S_{ri}$ **croît avec la température** pour les trois modèles. Justification qualitative : lorsque $T$ augmente, l'agitation thermique ($RT$ par mole) peuple de plus en plus de niveaux d'énergie de rotation ou de torsion, et la distribution de l'angle de rotation $\theta$ s'élargit. Le nombre d'états accessibles augmente, donc l'entropie augmente. Les écarts entre les trois modèles se réduisent quand $T$ croît (à 1 000 K : 17,1 ; 15,6 ; 16,1 J·K⁻¹·mol⁻¹).

### Q29
#### Solution
Le modèle de la rotation empêchée étant pris comme référence :

- à **basse température** ($RT \ll V_{max}$) : le modèle de l'**oscillateur harmonique** convient, car le groupe méthyle n'effectue que de petites oscillations autour d'un minimum du potentiel. Il coïncide avec la référence à 100 K (0,7 J·K⁻¹·mol⁻¹) et la sous-estime d'environ 10 % à 298,15 K et à 500 K (6,1 contre 6,8 ; 10,0 contre 11,2). La rotation libre y est inutilisable (7,5 contre 0,7 à 100 K) ;
- à **haute température** ($RT > V_{max}$, soit $T > V_{max}/R \approx 1\,350$ K, par exemple à 2 000 K) : le modèle de la **rotation libre** convient. Son écart à la référence diminue quand $T$ augmente : + 76 % à 298,15 K, + 27 % à 500 K, + 6 % à 1 000 K (17,1 contre 16,1).

À 1 000 K, $RT \approx 8{,}3\ \mathrm{kJ\cdot mol^{-1}}$ reste inférieur à $V_{max}$ : les deux modèles simples encadrent alors la référence à quelques pour cent près (15,6 et 17,1 contre 16,1).

### Q30
#### Solution
L'entropie mesure l'extension de la distribution de l'angle $\theta$ :

- **rotation libre** : $\theta$ explore tout l'intervalle $[0, 2\pi[$ (distribution uniforme, la plus large) → $S_{ri}$ maximale ;
- **rotation empêchée** : la fonction d'onde est répartie sur les trois puits du potentiel, mais les barrières limitent la distribution aux voisinages des minima → situation intermédiaire ;
- **oscillateur harmonique** : $\theta$ est confiné au voisinage étroit d'un minimum (pic de probabilité resserré : sur la figure 3, la parabole passe au-dessus du potentiel réel, le puits harmonique est donc le plus étroit) → distribution la plus étroite → $S_{ri}$ minimale.

$$\boxed{S_{ri}(\text{rotation libre}) \geq S_{ri}(\text{rotation empêchée}) \geq S_{ri}(\text{oscillateur harmonique})}
$$

## Bilan

- **Partie I** : les conformères sont des isomères de conformation ; conformation décalée = minima de $E_p$, éclipsée = maxima (répulsions stériques H···H) ; barrière $V_{max} = 11{,}2\ \mathrm{kJ\cdot mol^{-1}}$ (figure 2).
- **Rotation libre** : $I = 3m_H\left(d_{CH}\sin\widehat{CCH}\right)^{2} \approx 5{,}21\times10^{-47}\ \mathrm{kg\cdot m^{2}}$ ; $S_{ri} = R\left[\frac{1}{2} + \ln\frac{\sqrt{4\pi^{3}Ik_BT}}{3h}\right] \approx 12{,}1\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ à 298,15 K (cohérent avec le tableau 2).
- **Oscillateur harmonique quantique** : équation réduite $\Psi'' = -2(\varepsilon - x^{2}/2)\Psi$ avec $\varepsilon = E/(\hbar\omega)$ ; méthode de Numerov (récurrence (11) avec $f_i = 1 + (\Delta x)^{2}g_i/12$), comptage des nœuds ($n$ nœuds pour l'état $n$, parité $(-1)^n$), dichotomie sur $\varepsilon$ ; spectre $\varepsilon_n = n + \frac{1}{2}$.
- **Comparaison** : $S_{ri}$ croît avec $T$ pour tous les modèles ; rotation libre convenable à haute température, oscillateur harmonique à basse température ; $S_{ri}(\text{libre}) \geq S_{ri}(\text{empêchée}) \geq S_{ri}(\text{oscillateur})$.
- **Python/numpy** : `np.zeros`, `np.linspace`, test de parité `nodes % 2 == 0`, initialisation selon la parité, comptage des nœuds par `y[i]*y[i-1] < 0` (étendu à tout l'axe par parité), boucle `while` de dichotomie.
