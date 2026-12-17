# Centrale-Supélec MP-PC-PSI-TSI — Informatique commune 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/03583965d992003055bccab882f7f1a78257f746#diff-962fc3f1cc00b9505c12255c10630493f265d7565b60fa4e61c2d71acb9ad8c5) |

## Présentation du sujet

L’épreuve, d’une durée de 3 heures avec calculatrice autorisée, comporte 29 questions. Les parties I et II portent sur la représentation, la validation et le tracé d’un circuit. La partie III calcule un temps minimal de parcours sous contraintes de vitesse, d’accélération et de freinage. La partie IV interroge en SQL une base de résultats sportifs. Les imports `import math, numpy as np, turtle` et les fonctions fournies par l’énoncé sont supposés disponibles.

## Partie I — Modélisation sommaire d’un circuit

**I.A – Validité de la représentation d’un circuit**

### Q1
#### Solution

Seules les instructions `"A"` contribuent à la longueur, chacune pour `d` mètres.

```python
def longueur1(c, d):
    return d * c.count("A")
```

### Q2
#### Solution

`nbg` est le **nombre algébrique de quarts de tour à gauche, modulo 4**, accumulés depuis le dernier `"A"`, ou depuis le début s’il n’y a pas encore eu de `"A"`. Une rotation à droite compte pour $-1$.

Pour le bloc `["G", "D", "G", "G", "G"]`, ses valeurs successives sont `1, 0, 1, 2, 3`. À la lecture du dernier `"A"`, `virages[3]` fournit `["D"]`. Le résultat est **`["A", "A", "D", "A"]`**.

### Q3
#### Solution

La fonction conserve chaque avancée et remplace chaque bloc de rotations sur place, y compris en début ou en fin de liste, par un bloc de longueur minimale ayant le même effet sur l’orientation. Pour les restes `0, 1, 2, 3`, il faut respectivement zéro, un, deux et un quarts de tour au minimum. Le demi-tour est codé par `["G", "G"]`. **Les déplacements successifs et l’orientation finale sont conservés.**

### Q4
#### Solution

On réduit les blocs de rotations du trajet. La réduction code un demi-tour par `["G", "G"]`. Si le circuit est fermé, les blocs de fin et de début se rejoignent entre deux tours. S’il reste un quart de tour de même sens à chaque bord après réduction, leur somme est un demi-tour. La fonction auxiliaire met à jour la position et le cap pour vérifier la fermeture dans ce cas.

```python
PAS = ((1, 0), (0, 1), (-1, 0), (0, -1))

def étape1(x, y, cap, e):
    """État après e, en unités de segment et en quarts de tour depuis l'est."""
    if e == "G":
        return x, y, (cap + 1) % 4
    if e == "D":
        return x, y, (cap - 1) % 4
    dx, dy = PAS[cap]
    return x + dx, y + dy, cap

def contient_demi_tour1(c):
    m = représentation_minimale(c)
    for i in range(1, len(m)):
        if m[i - 1] == m[i] == "G":
            return True
    if len(m) < 2 or m[0] == "A" or m[0] != m[-1]:
        return False
    x = y = cap = 0
    for e in m:
        x, y, cap = étape1(x, y, cap, e)
    return (x, y, cap) == (0, 0, 0)
```

Si l’on entend par demi-tour une **paire d’instructions écrites**, même à l’intérieur d’un bloc non minimal, le test linéaire littéral est `any(c[i - 1] == c[i] != "A" for i in range(1, len(c)))`.

### Q5
#### Solution

La fonction `étape1` de Q4 prend le segment comme unité et l’est comme direction initiale. Les caps `0, 1, 2, 3` correspondent à l’est, au nord, à l’ouest et au sud.

```python
def est_fermé1(c):
    x = y = cap = 0
    for e in c:
        x, y, cap = étape1(x, y, cap, e)
    return (x, y, cap) == (0, 0, 0)
```

### Q6
#### Solution

Les segments sont des arêtes unitaires du quadrillage entier. À l’intersection d’une horizontale et d’une verticale, les deux coordonnées sont entières : le point est donc une extrémité de chacune des deux arêtes. Deux arêtes colinéaires qui se superposent sur une longueur non nulle coïncident.

On enregistre le **sommet de départ de chaque avancée**. Dans une marche fermée sans demi-tour, ces sommets doivent être distincts : une répétition signale un second passage. Le test du demi-tour exclut la reprise immédiate d’une même arête en sens inverse. L’arrivée finale à l’origine n’est pas comptée comme un nouveau départ. Après le tri de la liste des départs, deux occurrences du même sommet seraient voisines.

```python
def circuit_convenable1(c):
    if contient_demi_tour1(c):
        return False
    départs = []
    x = y = cap = 0
    for e in c:
        if e == "A":
            départs.append((x, y))
        x, y, cap = étape1(x, y, cap, e)
    if (x, y, cap) != (0, 0, 0):
        return False
    départs.sort()
    for i in range(1, len(départs)):
        if départs[i - 1] == départs[i]:
            return False
    return True
```

### Q7
#### Solution

**I.B – Tracé d’un circuit.** Dans l’état initial de la tortue indiqué par l’énoncé :

```python
def dessine_circuit1(c, d):
    for e in c:
        if e == "A":
            turtle.forward(d)
        elif e == "G":
            turtle.left(90)
        else:
            turtle.right(90)
```

## Partie II — Modélisation plus réaliste d’un circuit

**II.A – Validation**

### Q8
#### Solution

On attend des entiers Python, et non des booléens. L’intervalle des angles exclut ses bornes mais contient zéro.

```python
def élément_valide2(e):
    if type(e) is int:
        return e > 0
    if not isinstance(e, tuple) or len(e) != 2:
        return False
    r, alpha = e
    return (type(r) is int and type(alpha) is int
            and r > 0 and -360 < alpha < 360)
```

**II.B – Première méthode de tracé à l’écran**

### Q9
#### Solution

On multiplie les longueurs par l’échelle. Pour parcourir l’arc en marche avant, on passe à `circle` un angle positif et on donne au rayon le signe du virage.

```python
def dessine_circuit2(c, échelle):
    for e in c:
        if isinstance(e, int):
            turtle.forward(échelle * e)
        else:
            r, alpha = e
            if alpha != 0:
                rayon = échelle * r if alpha > 0 else -échelle * r
                turtle.circle(rayon, abs(alpha))
```

**II.C – Tracé pixel par pixel**

### Q10
#### Solution

Pour $\theta=\pi t/180$, la matrice cherchée est

$$R(t)=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}.$$

```python
def matrot(t):
    theta = math.radians(t)
    c, s = math.cos(theta), math.sin(theta)
    return np.array([[c, -s], [s, c]])
```

### Q11
#### Solution

- `pos` est le vecteur NumPy à deux coordonnées du point d’entrée du virage.
- `dir` est le cap à l’entrée, un angle entier en degrés entre l’axe horizontal positif et la tangente orientée au trajet.
- `r` est le rayon, un nombre réel strictement positif exprimé dans l’unité des coordonnées de `pos`.
- `alpha` est l’angle orienté du virage, entier en degrés.

Dans le repère de la voiture, le centre est à distance `r` sur la normale gauche si `alpha > 0`, droite si `alpha < 0`. `matrot(dir)` exprime ce déplacement dans le repère fixe ; l’addition à `pos` donne **le vecteur NumPy des coordonnées du centre**. Si `alpha == 0`, `cc` renvoie `pos` par convention et il n’y a aucun arc à parcourir.

### Q12
#### Solution

On conserve la position géométrique non arrondie. Pour un arc de centre $C$ partant de $P$, la nouvelle position est $C+R(\alpha)(P-C)$. Pour le tracé, on décale le centre comme le point de départ arrondi afin de conserver le rayon. Le même décalage s’applique à l’arrivée de l’arc dessiné. Si son pixel diffère de celui de l’arrivée géométrique, on relie les deux pixels, dont les coordonnées diffèrent d’au plus une unité sur chaque axe.

```python
def pixel(p):
    """Pixel le plus proche du point de coordonnées p."""
    return np.around(p).astype(int)

def dessine_circuit3(s, c, échelle):
    nx, ny = s.shape
    pos = np.array([nx // 2, ny // 2], dtype=float)
    cap = 0
    for e in c:
        if isinstance(e, int):
            fin = pos + matrot(cap) @ np.array([échelle * e, 0.0])
            ligne(s, pixel(pos), pixel(fin))
            pos = fin
        else:
            r, alpha = e
            if alpha != 0:
                centre = cc(pos, cap, échelle * r, alpha)
                fin = centre + matrot(alpha) @ (pos - centre)
                début = pixel(pos)
                décalage = début - pos
                arc(s, début, centre + décalage, alpha)
                fin_arc, arrivée = pixel(fin + décalage), pixel(fin)
                if tuple(fin_arc) != tuple(arrivée):
                    ligne(s, fin_arc, arrivée)
                pos = fin
                cap = (cap + alpha) % 360
```

## Partie III — Le parcours d’une voiture

**III.A – Formules de calcul des vitesses et temps de parcours**

**III.A.1)** On note $a=a_{\max}>0$, $b=-f_{\max}>0$ et $V=v_{\max}$. Les calculs utilisent les unités SI.

### Q13
#### Solution

En partant du repos à accélération maximale, $v(t)=at$. Ainsi,

$$\boxed{T=\frac{V}{a}}$$

Avec les valeurs du sujet, **$T=10\ \mathrm{s}$**.

### Q14
#### Solution

On utilise l’accélération extrême de signe approprié :

$$T_{12}=\begin{cases}
(v_2-v_1)/a & \text{si } v_2>v_1,\\
(v_1-v_2)/b & \text{si } v_2<v_1,\\
0 & \text{si } v_2=v_1.
\end{cases}$$

De 300 à 120 km/h, la vitesse diminue de $50\ \mathrm{m\,s^{-1}}$. Le temps minimal de freinage est **$2{,}5\ \mathrm{s}$**.

### Q15
#### Solution

La vitesse est positive ou nulle et $\dot v\le a$, donc $2v\dot v\le 2av$. En intégrant pendant le changement de vitesse, on obtient $v_2^2-v_1^2\le 2ad$, puisque l’intégrale de la vitesse est la distance $d$. L’égalité est atteinte en accélérant constamment à $a$. Ainsi,

$$\boxed{d=\frac{v_2^2-v_1^2}{2a_{\max}}}$$

pour la distance minimale demandée.

### Q16
#### Solution

Cette fois, $-\dot v\le b$. Le même calcul donne $v_1^2-v_2^2\le 2bd$, avec égalité au freinage maximal :

$$\boxed{d=\frac{v_1^2-v_2^2}{2b}}$$

En remplaçant les vitesses par $300/3{,}6$ et $120/3{,}6$ en mètres par seconde, on obtient **$d\simeq146\ \mathrm{m}$**.

**III.A.2)**

### Q17
#### Solution

Il faut au moins la distance d’accélération de $v_1$ à $V$. Il faut y ajouter la distance de freinage jusqu’à $v_2$. Leur somme est atteinte en enchaînant les deux phases :

$$\boxed{d_{\min}=\frac{V^2-v_1^2}{2a}+\frac{V^2-v_2^2}{2b}}$$

### Q18
#### Solution

Le surplus de distance $d-d_{\min}$ est parcouru à $V$ entre l’accélération et le freinage :

$$\boxed{T=\frac{V-v_1}{a}+\frac{d-d_{\min}}{V}+\frac{V-v_2}{b}}$$

### Q19
#### Solution

Pour $d<d_{\min}$ et des vitesses aux extrémités réalisables, il n’y a pas de palier. On accélère jusqu’à $v_3$, puis on freine jusqu’à $v_2$ :

$$\boxed{T=\frac{v_3-v_1}{a}+\frac{v_3-v_2}{b}}$$

**III.B – Implantation en Python**

**III.B.1) Temps pour un tour**

### Q20
#### Solution

On parcourt le circuit à rebours. Si la borne en sortie est $w$, le freinage limite la vitesse à l’entrée d’une droite de longueur $d$ à $\sqrt{w^2+2bd}$. On applique aussi la limite $V$. Dans un virage de rayon $r$, l’entrée et la sortie ont la même vitesse : la nouvelle borne est le minimum de $w$ et de `vr(r)`. Une borne nulle sur un arc de longueur positive interdit un parcours en temps fini. Q22 traite ce cas.

```python
def vitesses_entrée_max(c, vf):
    bornes = [0.0] * len(c)
    w = min(vf, VMAX)
    for i in range(len(c) - 1, -1, -1):
        e = c[i]
        if isinstance(e, int):
            w = min(VMAX, math.sqrt(w**2 - 2 * FMAX * e))
        else:
            w = min(w, vr(e[0]))
        bornes[i] = w
    return bornes
```

### Q21
#### Solution

Soit $L=\min(v_2,V)$. Une borne négative est impossible à respecter. Pour $L\ge 0$, le freinage est insuffisant si $v_1>\sqrt{L^2+2bd}$. Sinon, la plus grande vitesse de sortie réalisable sous la borne est

$$w=\min\!\left(L,\sqrt{v_1^2+2ad}\right).$$

Une sortie plus lente renforce la contrainte de freinage. On calcule directement les deux profils limites, le freinage sur toute la droite et l’accélération suivie d’un éventuel palier lorsque le plafond de sortie est atteint naturellement ou reste inactif. Dans les autres cas, `vmax_droite` donne le pic pour une sortie à la vitesse réalisable $w$.

```python
def temps_droite(d, v1, v2):
    limite = min(v2, VMAX)
    if limite < 0:
        raise ValueError("borne de sortie négative")
    entrée_max = math.sqrt(limite**2 - 2 * FMAX * d)
    if v1 > entrée_max:
        raise ValueError("freinage insuffisant")
    if v1 == entrée_max:
        return (limite - v1) / FMAX, limite
    sortie_libre = min(VMAX, math.sqrt(v1**2 + 2 * AMAX * d))
    distance_acc = (VMAX**2 - v1**2) / (2 * AMAX)
    if sortie_libre <= limite:
        temps = (sortie_libre - v1) / AMAX + max(0.0, d - distance_acc) / VMAX
        return temps, sortie_libre
    sortie = limite
    pic = vmax_droite(d, v1, sortie)
    seuil = distance_acc + (sortie**2 - VMAX**2) / (2 * FMAX)
    temps = ((pic - v1) / AMAX + (sortie - pic) / FMAX
             + max(0.0, d - seuil) / VMAX)
    return temps, sortie
```

### Q22
#### Solution

Aux bornes d’entrée, on ajoute la borne de fin de tour. En marche avant, la droite d’indice `i` a pour plafond de sortie `bornes[i+1]`. Un virage de longueur $r|\alpha|\pi/180$ est parcouru à la vitesse effective d’entrée. On signale les données ne permettant pas de parcours en temps fini.

```python
def temps_tour(c, v0, vf):
    bornes = vitesses_entrée_max(c, vf) + [min(vf, VMAX)]
    if not 0 <= v0 <= bornes[0]:
        raise ValueError("vitesse initiale incompatible")
    temps = 0.0
    v = v0
    for i, e in enumerate(c):
        if isinstance(e, int):
            dt, v = temps_droite(e, v, bornes[i + 1])
            temps += dt
        else:
            r, alpha = e
            if alpha != 0:
                if v == 0:
                    raise ValueError("virage non parcourable à vitesse nulle")
                temps += r * math.radians(abs(alpha)) / v
    return temps
```

Chaque droite est parcourue en temps minimal avec la sortie la plus rapide compatible avec la suite. Une vitesse d’entrée plus élevée, tant qu’elle respecte la borne de Q20, ne ralentit pas l’élément suivant : elle permet une vitesse au moins aussi grande en tout point de cet élément. Le parcours obtenu est donc optimal.

**III.B.2) Temps de course**

### Q23
#### Solution

La course est un parcours unique de la liste répétée `n` fois. La seule borne à l’arrivée est la limite physique `VMAX`.

```python
def temps_course(c, n):
    return temps_tour(n * c, 0.0, VMAX)
```

Ainsi le freinage est anticipé à chaque jonction entre deux tours, sans être imposé pour un tour supplémentaire après l’arrivée.

### Q24
#### Solution

Pour $m=\operatorname{len}(c)$ et $n,m\ge1$, `n * c` construit une liste de $nm$ éléments. Les passages arrière et avant sont linéaires, `vr` et `vmax_droite` étant de coût constant. **La complexité temporelle dans le pire cas est $\Theta(nm)$.** L’espace auxiliaire de cette implantation est également en $\Theta(nm)$.

## Partie IV — Gestion des résultats

### Q25
#### Solution

**Le nom de famille n’est pas nécessairement unique.** Deux pilotes homonymes doivent avoir deux lignes distinctes. L’identifiant `pi_id`, unique, permet aussi de référencer un pilote indépendamment de l’orthographe de son nom.

### Q26
#### Solution

Une ligne correspond à un tour effectué par un participant à une course. En prenant 1950 à 2021 inclus comme période de référence, environ 20 courses par saison, 20 pilotes par course et 60 tours par pilote, l’estimation est

$$N\simeq 72\times20\times20\times60.$$

Soit **environ $1{,}7\times10^6$ lignes, de l’ordre du million**. Le nombre réel dépend notamment des variations historiques du calendrier et des tours non effectués par les pilotes ayant abandonné.

### Q27
#### Solution

```sql
SELECT g.gp_date, c.ci_nom
FROM GrandPrix AS g
JOIN Circuit AS c ON c.ci_id = g.ci_id
WHERE c.ci_pays = 'France'
ORDER BY g.gp_date ASC;
```

### Q28
#### Solution

On sélectionne la participation classée première et on somme ses temps au tour, course par course.

```sql
SELECT c.ci_nom, p.pi_nom, SUM(t.to_temps) AS temps_course
FROM GrandPrix AS g
JOIN Circuit AS c ON c.ci_id = g.ci_id
JOIN Participation AS a ON a.gp_id = g.gp_id
JOIN Pilote AS p ON p.pi_id = a.pi_id
JOIN Tour AS t ON t.pa_id = a.pa_id
WHERE EXTRACT(YEAR FROM g.gp_date) = 2021
  AND a.pa_cla = 1
GROUP BY g.gp_id, a.pa_id, c.ci_nom, p.pi_nom;
```

### Q29
#### Solution

**Telle qu’elle est transcrite, la requête est invalide.** Dans le `SELECT` et le `GROUP BY` de la sous-requête, `ci_id` est ambigu entre `Circuit` et `GrandPrix` : écrire `Circuit.ci_id`. À la ligne 13, remplacer `to_tmps = mtt` par `Tour.to_temps = rdc.mtt`.

La sous-requête calcule alors le meilleur temps au tour par circuit, toutes courses confondues. Les jointures externes à cette sous-requête retrouvent **chaque tour ayant égalé ce record** et affichent le nom du circuit, le nom du pilote, la date du grand prix et le temps au tour, par nom de circuit croissant. Les ex æquo sont conservés ; un circuit sans temps enregistré n’apparaît pas.

## Bilan

La validation du premier modèle repose sur l’état `(position, cap)` et la visite des sommets du quadrillage. Dans le second, le calcul géométrique reste indépendant de l’arrondi aux pixels. L’optimisation du temps distingue les **plafonds de vitesse**, calculés à rebours, des **vitesses atteintes**, calculées en marche avant. Enfin, les identifiants de course et de participation fixent le niveau auquel agréger les temps en SQL.
