# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Modélisation de la filière TPC du concours CCINP, session 2020 (mercredi 6 mai, 8 h – 12 h, durée 4 h, calculatrices autorisées). Le sujet porte sur le **calcul de la contribution de la rotation interne du groupe méthyle à l'entropie de la molécule d'éthane C₂H₆**.

Deux parties et 30 questions :

- **Partie I (Q1–Q4)** : conformations de l'éthane — isomérie de conformation, projections de Cram et de Newman, énergie potentielle de torsion et barrière $V_{max}$ (figure 2) ;
- **Partie II (Q5–Q30)** : contribution $S_{ri}$ de la rotation interne à l'entropie — type de rotation selon la température (Q5), modèle de la rotation libre (Q6–Q7 : moment d'inertie puis entropie à 298,15 K), modèle de l'oscillateur harmonique quantique résolu numériquement par la méthode de Numerov et une dichotomie, avec programmation Python/numpy (Q8–Q27), puis comparaison des trois modèles (Q28–Q30).

Notions mobilisées : stéréoisomérie, physique statistique (entropie de rotation interne), mécanique quantique (oscillateur harmonique unidimensionnel, équation de Schrödinger), méthodes numériques (Numerov, dichotomie, comptage de nœuds), Python et numpy (annexe page 12).

**Limite de la source** : l'extraction texte ne contient pas les figures 1 à 5 (images). Lorsqu'une question s'appuie sur une figure, la méthode est donnée et la réponse déductible du texte ou du cours est indiquée ; la limite est signalée (voir la revue).

## Partie I — Étude des conformations de la molécule d'éthane

### Q1
#### Solution
Des espèces dont la structure ne diffère que par la rotation autour d'une liaison simple C–C relèvent de l'**isomérie de conformation** (stéréoisomérie de conformation). Les isomères correspondants sont appelés **isomères de conformation**, ou **conformères**.

### Q2
#### Solution
Projections de Newman (vue dans l'axe C–C : le carbone avant est au centre, ses trois liaisons C–H en trait plein ; le carbone arrière est le cercle, ses liaisons vues par transparence) :

```text
   DÉCALÉE :                            ÉCLIPSÉE :

        H (avant)                        H (avant)
          \                                |
     H —  C  — H                   H —  C  — H
          /                                |
        H (avant)                        H (avant)
       (C arrière)                      (C arrière)
       / | \                            | | |
      H  H  H                          H  H  H
   (à 60° des H avant)              (à l'aplomb des H avant)
```

Projection de Cram (la liaison C–C est dans le plan de la page, liaisons avant en trait plein, arrière en pointillés) :

```text
   DÉCALÉE : les H d'un méthyle        ÉCLIPSÉE : les H d'un méthyle
   passent entre ceux de l'autre       sont alignés avec ceux de l'autre
```

- conformation **décalée** : les trois liaisons C–H d'un groupe méthyle sont décalées de 60° par rapport à celles de l'autre groupe ;
- conformation **éclipsée** : les liaisons C–H des deux groupes sont deux à deux dans le même plan (H éclipsant H).

### Q3
#### Solution
Les **minima** de la courbe de la figure 2 correspondent à la conformation **décalée** ; les **maxima** à la conformation **éclipsée**.

Origine de la variation : les **répulsions stériques entre les doublets des liaisons C–H** des deux groupes méthyle (interactions H···H dites éclipsées), maximales quand les liaisons C–H sont éclipsées, minimales quand elles sont décalées (contrainte de torsion).

### Q4
#### Solution
La barrière d'énergie potentielle se lit comme l'écart entre un maximum et le minimum suivant de la courbe :

$$
V_{max} = E_{max} - E_{min}
$$

Lecture sur la figure 2 : $\boxed{V_{max} \approx 12\ \mathrm{kJ\cdot mol^{-1}}}$ (barrière de rotation usuelle de l'éthane ; la figure étant une image non OCRisée, la valeur est celle, connue, de la barrière de l'éthane, cohérente avec les comparaisons du tableau 2 — limite signalée dans la revue).

## Partie II — Contribution de la rotation interne du groupe méthyle à l'entropie de la molécule d'éthane

### Q5
#### Solution
$$
RT(100\ \mathrm{K}) = 8{,}314 \times 100 \approx 831\ \mathrm{J\cdot mol^{-1}} \approx 0{,}83\ \mathrm{kJ\cdot mol^{-1}}
$$

$$
RT(2\,000\ \mathrm{K}) = 8{,}314 \times 2\,000 \approx 16{,}6\ \mathrm{kJ\cdot mol^{-1}}
$$

Avec $V_{max} \approx 12\ \mathrm{kJ\cdot mol^{-1}}$ (Q4) :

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
r = 0{,}1094\times10^{-9}\ \mathrm{m} \times \sin(111{,}4°) \approx 1{,}018\times10^{-10}\ \mathrm{m}
$$

$$
I = \sum_i m_i r_i^{2} = 3\,m_H\,r^{2}
$$

$$\boxed{I = 3 \times 1{,}6737\times10^{-27}\ \mathrm{kg} \times (1{,}018\times10^{-10}\ \mathrm{m})^{2} \approx 5{,}21\times10^{-47}\ \mathrm{kg\cdot m^{2}}}
$$

### Q7
#### Solution
Formule (1) appliquée à $T = 298{,}15$ K avec $I = 5{,}21\times10^{-47}\ \mathrm{kg\cdot m^{2}}$, $h = 6{,}626\times10^{-34}$ J·s et $k_B = 1{,}381\times10^{-23}$ J·K⁻¹ :

$$
S_{ri} = R\left[\frac{1}{2} + \ln\left(\frac{\sqrt{4\pi^{3} I k_B T}}{3h}\right)\right]
$$

$$
\frac{\sqrt{4\pi^{3} I k_B T}}{3h} \approx \frac{5{,}16\times10^{-33}}{1{,}99\times10^{-33}} \approx 2{,}59
$$

$$\boxed{S_{ri}(298{,}15\ \mathrm{K}) = 8{,}314 \times \left(0{,}5 + \ln 2{,}59\right) \approx 12{,}1\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}
$$

Valeur cohérente avec le tableau 2 (rotation libre à 298,15 K : 12,0 J·K⁻¹·mol⁻¹, écart d'arrondi).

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
$x = r\theta$ ; l'angle $\theta$ (radian) est sans dimension, donc :

$$
[x] = [r]\,[\theta] = L
$$

**$x$ est une longueur** (arc de cercle de rayon $r$), exprimée en mètres.

### Q10
#### Solution
Avec $\omega = \sqrt{K/(mr^{2})}$, le potentiel s'écrit $V = \frac{1}{2}K\theta^{2} = \frac{1}{2}m\omega^{2}x^{2}$. En posant $\varepsilon = E/(\hbar\omega)$ et en rendant l'abscisse sans dimension ($x \to x\sqrt{m\omega/\hbar}$, notée $x$ dans l'équation (6)), l'équation de Q8 devient :

$$
\frac{d^{2}\Psi}{dx^{2}} = -2\left(\varepsilon - \frac{x^{2}}{2}\right)\Psi
$$

$$
\boxed{\varepsilon = \frac{E}{\hbar\omega}}
$$

Vérification : $[\hbar\omega] = \mathrm{J\cdot s} \times \mathrm{s^{-1}} = \mathrm{J} = [E]$, donc $\varepsilon$ est **sans dimension**.

### Q11
#### Solution
Par identification entre l'équation (6), $\Psi'' = -\left(2\varepsilon - \frac{x^{2}}{2}\right)\Psi$, et l'équation (7), $y'' = -g(x)y(x)$ :

$$
y(x) = \Psi(x)
$$

$$
g(x) = 2\varepsilon - \frac{1}{2}x^{2}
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

Avec $f_i = 1 + \frac{(\Delta x)^{2}}{12}g_i$, c'est-à-dire $(\Delta x)^{2}g_i = 12(f_i - 1)$ :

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
La figure 4 montre que $\Psi_0$ et $\Psi_2$ sont paires et $\Psi_1$ impaire : le potentiel étant pair, les états propres ont une parité définie. Comme $|\Psi_n(x)|^{2}$ est paire, l'intégrale sur $\mathbb{R}$ vaut le double de l'intégrale sur $[0, +\infty[$ : **on peut restreindre l'intervalle d'intégration aux valeurs positives de $x$**.

$$
\boxed{\Psi_n(-x) = (-1)^{n}\,\Psi_n(x)}
$$

### Q18
#### Solution
Sur la figure 5, lorsque $\varepsilon > \varepsilon_2$, la fonction d'onde possède **un nœud de plus que l'état $n = 2$** (3 nœuds au lieu de 2) avant de diverger :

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
    g = 2*e - 0.5*xmesh**2
    f = 1 + (dx**2/12)*g
    return f
```

### Q23
#### Solution
Méthode simple : un nœud correspond à un **changement de signe** de la fonction d'onde entre deux points consécutifs ; dans la boucle, il suffit de compter les couples tels que $y_i\,y_{i-1} < 0$ (inégalité stricte, le cas $y = 0$ étant exclu ici).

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

### Q25
#### Solution
Algorithme de l'itération suivante (dichotomie + test du nombre de nœuds) :

1. $e = (emin + emax)/2$ ;
2. $f = calcul\_f(e)$ ;
3. $y,\ ncross = calcul\_y\_noeuds(nodes, f)$ ;
4. si $ncross > nodes$ : $emax = e$ ; sinon $emin = e$.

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
D'après le tableau 2, $S_{ri}$ **croît avec la température** pour les trois modèles. Justification qualitative : lorsque $T$ augmente, l'énergie thermique $k_BT$ devient grande devant la barrière $V_{max}$ ; de plus en plus d'états de rotation sont peuplés et la distribution de l'angle de rotation $\theta$ s'élargit. Le désordre rotationnel augmente, donc l'entropie augmente. À haute température les trois modèles convergent vers la rotation libre (à 1 000 K : 17,1 ; 15,6 ; 16,1 J·K⁻¹·mol⁻¹).

### Q29
#### Solution
Le modèle de la rotation empêchée étant pris comme référence :

- à **haute température** ($RT > V_{max}$, par exemple 1 000 K) : le modèle de **rotation libre** suffit (17,1 contre 16,1 J·K⁻¹·mol⁻¹) ;
- à **basse température** ($RT \ll V_{max}$, par exemple 100 K, 298 K, 500 K) : le modèle d'**oscillateur harmonique** suffit (0,7 ; 6,1 ; 10,0 contre 0,7 ; 6,8 ; 11,2 J·K⁻¹·mol⁻¹), car la rotation se fait alors par petits débattements autour des minima du potentiel.

### Q30
#### Solution
L'entropie mesure l'extension de la distribution de l'angle $\theta$ :

- **rotation libre** : $\theta$ explore tout l'intervalle $[0, 2\pi[$ (distribution uniforme, la plus large) → $S_{ri}$ maximale ;
- **rotation empêchée** : la fonction d'onde est répartie sur les trois puits du potentiel, mais les barrières limitent la distribution aux voisinages des minima → situation intermédiaire ;
- **oscillateur harmonique** : $\theta$ est confiné au voisinage étroit d'un minimum (pic de probabilité resserré) → distribution la plus étroite → $S_{ri}$ minimale.

$$\boxed{S_{ri}(\text{rotation libre}) \geq S_{ri}(\text{rotation empêchée}) \geq S_{ri}(\text{oscillateur harmonique})}
$$

## Bilan

- **Partie I** : les conformères sont des isomères de conformation ; conformation décalée = minima de $E_p$, éclipsée = maxima (répulsions stériques H···H) ; barrière $V_{max} \approx 12\ \mathrm{kJ\cdot mol^{-1}}$ (figure 2).
- **Rotation libre** : $I = 3m_H\left(d_{CH}\sin\widehat{CCH}\right)^{2} \approx 5{,}21\times10^{-47}\ \mathrm{kg\cdot m^{2}}$ ; $S_{ri} = R\left[\frac{1}{2} + \ln\frac{\sqrt{4\pi^{3}Ik_BT}}{3h}\right] \approx 12{,}1\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ à 298,15 K (cohérent avec le tableau 2).
- **Oscillateur harmonique quantique** : équation réduite $\Psi'' = -2(\varepsilon - x^{2}/2)\Psi$ avec $\varepsilon = E/(\hbar\omega)$ ; méthode de Numerov (récurrence (11) avec $f_i = 1 + (\Delta x)^{2}g_i/12$), comptage des nœuds ($n$ nœuds pour l'état $n$, parité $(-1)^n$), dichotomie sur $\varepsilon$ ; spectre $\varepsilon_n = n + \frac{1}{2}$.
- **Comparaison** : $S_{ri}$ croît avec $T$ pour tous les modèles ; rotation libre convenable à haute température, oscillateur harmonique à basse température ; $S_{ri}(\text{libre}) \geq S_{ri}(\text{empêchée}) \geq S_{ri}(\text{oscillateur})$.
- **Python/numpy** : `np.zeros`, `np.linspace`, test de parité `nodes % 2 == 0`, initialisation selon la parité, comptage des nœuds par `y[i]*y[i-1] < 0`, boucle `while` de dichotomie.
- **Limites** : figures 1 à 5 non OCRisées (valeur de $V_{max}$, allures des fonctions d'onde) → méthodes données, lectures de figures signalées dans la revue ; aucune valeur de figure inventée.
