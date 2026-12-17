# Centrale-Supélec MP-PC-PSI-TSI — Informatique commune 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fce6949686b3f24cb0607afa8d33f6a6601e1141#diff-6fef6a486327efe85ba73f6eed425f29468502621cc84550d116e04771d97b0a) |

## Présentation du sujet

L’épreuve de 3 heures, calculatrice autorisée, comporte 30 questions. On programme en Python le rendu d’une scène composée de sphères : géométrie des intersections (I), visibilité et optique (II), stockage en SQL (III), construction de l’image et complexité (IV), réflexions successives et optimisation (V).

On utilise les imports `math` et `numpy as np`, les fonctions fournies en Q5 et les variables globales de l’énoncé. Les directions des rayons sont unitaires.

## Partie I — Géométrie

### Q1
#### Solution

```python
def vec(A, B):
    return B - A
```

### Q2
#### Solution

```python
def ps(v1, v2):
    return float(np.inner(v1, v2))
```

### Q3
#### Solution

```python
def norme(v):
    return math.sqrt(ps(v, v))
```

### Q4
#### Solution

```python
def unitaire(v):
    return v / norme(v)
```

La division est définie puisque le vecteur donné est non nul.

### Q5
#### Solution

- `pt(r, t)` renvoie le **point du rayon** situé à la distance $t$ de son origine, dans le sens de sa direction. L’assertion impose $t\geq 0$.
- `dir(A, B)` renvoie le **vecteur unitaire dirigé de $A$ vers $B$**, pour deux points distincts.
- `ra(A, B)` renvoie le **rayon d’origine $A$ passant par $B$**, représenté par le couple `(A, dir(A, B))`.

### Q6
#### Solution

Le rayon de la sphère cherchée est la distance $AB$.

```python
def sp(A, B):
    return A, norme(vec(A, B))
```

On a $A\ne B$ pour une sphère de rayon strictement positif.

### Q7
#### Solution

Prenons le vecteur directeur $\vec u$ unitaire, comme pour les rayons. Les points de la droite sont les $M=A+t\vec u$, pour $t\in\mathbb R$. Un tel point appartient à la sphère si et seulement si

$$\left\|\overrightarrow{CA}+t\vec u\right\|^2=r^2.$$

Le développement du carré scalaire donne exactement

$$\boxed{t^2+2t\bigl(\vec u\cdot\overrightarrow{CA}\bigr)+\|\overrightarrow{CA}\|^2-r^2=0.}$$

Chaque racine réelle donne un point commun, et réciproquement. Le trinôme a deux racines réelles distinctes si la droite traverse la sphère, une racine double en cas de tangence, et aucune racine réelle sinon. Avec un directeur non normalisé, le coefficient de $t^2$ serait $\|\vec u\|^2$.

### Q8
#### Solution

On calcule le discriminant réduit du trinôme de Q7 et on examine ses racines dans l’ordre croissant. La première racine positive ou nulle est aussi la distance cherchée, car $\vec u$ est unitaire.

```python
def premiere_intersection(r, s, inclure_origine):
    A, u = r
    C, rayon = s
    v = vec(C, A)
    b = ps(u, v)
    c = ps(v, v) - rayon * rayon
    d = b * b - c
    if d < 0:
        return None
    h = math.sqrt(d)
    for t in (-b - h, -b + h):
        if t > 0 or (inclure_origine and t == 0):
            return pt(r, t), t
    return None

def intersection(r, s):
    return premiere_intersection(r, s, True)
```

La tangence est admise, ainsi que le contact à $t=0$ lorsque l’origine est sur la sphère. L’auxiliaire permet aussi de chercher le premier contact strictement après le départ en Q11 et en Q25.

## Partie II — Optique

### II.A — Visibilité

### Q9
#### Solution

Le plan tangent en $P$ a pour normale extérieure $\overrightarrow{CP}$. Le point $S$ est **strictement au-dessus de l’horizon** si et seulement si

$$\boxed{\overrightarrow{CP}\cdot\overrightarrow{PS}>0.}$$

L’égalité correspond à une source sur l’horizon.

### Q10
#### Solution

```python
def au_dessus(s, P, src):
    C, _ = s
    return ps(vec(C, P), vec(P, src)) > 0.0
```

### Q11
#### Solution

Après le test de l’horizon, on parcourt le rayon **de la source vers $P$**. La surface d’une autre sphère masque la source si elle rencontre le segment ouvert entre la source et $P$. Le calcul des racines reste valable si la source est à l’intérieur d’une autre sphère. La seule racine positive donne alors le point de sortie.

```python
def visible(obj, j, P, src):
    if not au_dessus(obj[j], P, src):
        return False
    r = ra(src, P)
    distance = norme(vec(src, P))
    for k, sphere in enumerate(obj):
        if k != j:
            hit = premiere_intersection(r, sphere, False)
            if hit is not None and hit[1] < distance:
                return False
    return True
```

### II.B — Diffusion

### Q12
#### Solution

La direction $\vec u$ du rayon va de la source vers $P$. Le cosinus d’incidence est donc $-\vec u\cdot\vec N$. Le produit des coefficients de diffusion et de la couleur de la source est terme à terme.

```python
def couleur_diffusée(r, Cs, N, kd):
    _, u = r
    return (-ps(u, N)) * (kd * Cs)
```

### II.C — Réflexion

### Q13
#### Solution

La réflexion conserve la composante tangentielle de $\vec u$ et change le signe de sa composante normale. La direction émergente est unitaire et vaut

$$\boxed{\vec w=\vec u-2(\vec u\cdot\vec N)\vec N.}$$

```python
def miroir(s, P, u):
    normale = dir(s[0], P)
    return P, u - 2.0 * ps(u, normale) * normale

def rayon_réfléchi(s, P, src):
    return miroir(s, P, dir(src, P))
```

## Partie III — Enregistrement des scènes

### Q14
#### Solution

```sql
SELECT sc_nom
FROM Scene
WHERE EXTRACT(YEAR FROM sc_creation) = 2021;
```

### Q15
#### Solution

```sql
SELECT sc_id, 0 AS nb_sources FROM Scene
EXCEPT
SELECT sc_id, 0 FROM Source
UNION
SELECT sc_id, COUNT(*) FROM Source GROUP BY sc_id;
```

La différence conserve les scènes sans source avec un compte nul. L’union ajoute les comptes des scènes présentes dans `Source`.

### Q16
#### Solution

```sql
SELECT sp.sp_id, ob.ob_x, ob.ob_y, ob.ob_z, sp.sp_rayon
FROM Scene AS sc
JOIN Objet AS ob ON ob.sc_id = sc.sc_id
JOIN Sphere AS sp ON sp.sp_id = ob.ob_id
WHERE sc.sc_nom = 'woodbox';
```

### Q17
#### Solution

```sql
SELECT rec.ob_id AS objr_id, lum.so_id, occ.ob_id AS objo_id
FROM Scene AS sc
JOIN Objet AS rec ON rec.sc_id = sc.sc_id
JOIN Source AS lum ON lum.sc_id = sc.sc_id
JOIN Objet AS occ ON occ.sc_id = sc.sc_id AND occ.ob_id <> rec.ob_id
WHERE sc.sc_nom = 'woodbox'
  AND OCCULTE(sc.sc_id, rec.ob_id, lum.so_id, occ.ob_id);
```

Les deux occurrences de `Objet` désignent deux objets distincts de la même scène dans des rôles ordonnés : récepteur, puis occultant.

## Partie IV — Lancer de rayons

### IV.A — Écran

### Q18
#### Solution

Le pas vaut $\delta/N$. La colonne $j$ croît vers les $x$ croissants et la ligne $i$ vers les $y$ décroissants. On se place à un demi-pas du bord de chaque case.

```python
def grille(i, j):
    pas = Delta / N
    x = -Delta / 2 + (j + 0.5) * pas
    y = Delta / 2 - (i + 0.5) * pas
    return np.array([x, y, 0.0])
```

### Q19
#### Solution

```python
def rayon_écran(omega, i, j):
    return ra(omega, grille(i, j))
```

### IV.B — Couleur d’un pixel

### Q20
#### Solution

On conserve le point et l’indice associés à la plus petite distance rencontrée. En Q20, aucune sphère n’est exclue. En Q25, l’auxiliaire écarte la sphère qui vient d’être frappée et cherche uniquement des points à distance strictement positive.

```python
def premiere_interception(r, exclu=None):
    meilleur = None
    tmin = math.inf
    for k, sphere in enumerate(Objet):
        if k == exclu:
            continue
        hit = premiere_intersection(r, sphere, inclure_origine=(exclu is None))
        if hit is not None and hit[1] < tmin:
            P, tmin = hit
            meilleur = (P, k)
    return meilleur

def interception(r):
    return premiere_interception(r)
```

Si aucune intersection n’existe, `meilleur` reste égal à `None`.

### Q21
#### Solution

```python
def couleur_diffusion(P, j):
    normale = dir(Objet[j][0], P)
    total = noir
    for k, src in enumerate(Source):
        if visible(Objet, j, P, src):
            r = ra(src, P)
            total = total + couleur_diffusée(r, ColSrc[k], normale, KdObj[j])
    return total
```

La somme est noire si aucune source n’est visible. Le rayon passé à `couleur_diffusée` est orienté dans le sens de propagation de la lumière incidente.

### IV.C — Constitution de l’image

### Q22
#### Solution

```python
def lancer(omega, fond):
    im = np.empty((N, N, 3))
    for i in range(N):
        for j in range(N):
            r = rayon_écran(omega, i, j)
            hit = interception(r)
            if hit is None:
                im[i, j] = fond
            else:
                P, k = hit
                im[i, j] = couleur_diffusion(P, k)
    return im
```

### IV.D — Complexités

### Q23
#### Solution

Si aucun rayon issu de l’œil ne rencontre d’objet, il n’y a aucun calcul de diffusion. Pour chacun des $N^2$ pixels, le parcours des $n_o$ sphères reste nécessaire ; un test d’intersection est de coût constant en dimension trois. Ainsi,

$$\boxed{T_{\min}=\Theta\!\left(N^2(1+n_o)\right).}$$

Pour $n_o\geq 1$, cela s’écrit $\Theta(N^2 n_o)$.

### Q24
#### Solution

Dans le pire cas, chaque rayon atteint une sphère. Pour chaque point atteint, chacune des $n_s$ sources est au-dessus de l’horizon et le test de visibilité parcourt toute la liste des objets, par exemple si aucun ne fait écran. Pour $n_o\geq 1$ :

$$\boxed{T_{\max}=\Theta\!\left(N^2(1+n_o)(1+n_s)\right).}$$

Soit **$\Theta(N^2 n_o n_s)$** pour des nombres d’objets et de sources non nuls. S’il n’y a aucun objet, le temps est $\Theta(N^2)$ indépendamment du nombre de sources.

## Partie V — Améliorations

### V.A — Prise en compte de la réflexion

### Q25
#### Solution

Après un impact, la recherche suivante retient uniquement les intersections à distance strictement positive. Cela écarte aussi le point de départ lorsque plusieurs sphères s’y touchent. On ignore la sphère frappée au rebond précédent. Le rayon réfléchi est sortant et ne peut recouper cette sphère convexe à distance strictement positive.

```python
def réflexions(r, rmax):
    impacts = []
    exclu = None
    for _ in range(rmax):
        hit = premiere_interception(r, exclu)
        if hit is None:
            break
        P, k = hit
        impacts.append((P, k))
        r = miroir(Objet[k], P, r[1])
        exclu = k
    return impacts
```

Seule la dernière sphère est exclue : on peut revenir sur une sphère après avoir rebondi sur une autre.

### Q26
#### Solution

On remonte la liste des impacts du dernier au premier, en initialisant à **noir** la contribution au-delà du dernier point. À profondeur nulle, on cherche tout de même le premier point pour calculer sa diffusion directe.

```python
def couleur_perçue(r, rmax, fond):
    impacts = réflexions(r, max(1, rmax))
    if not impacts:
        return fond
    couleur = noir
    for P, k in reversed(impacts):
        couleur = couleur_diffusion(P, k) + KrObj[k] * couleur
    return couleur
```

La liste est vide exactement quand le rayon initial manque la scène.

### Q27
#### Solution

```python
def lancer_complet(omega, fond, rmax):
    im = np.empty((N, N, 3))
    for i in range(N):
        for j in range(N):
            r = rayon_écran(omega, i, j)
            im[i, j] = couleur_perçue(r, rmax, fond)
    return im
```

### Q28
#### Solution

Posons $R=\max(1,\texttt{rmax})$. Par pixel, il y a au plus $R$ recherches d’impact, de coût $O(1+n_o)$ chacune, puis au plus $R$ diffusions, chacune de coût $O(1+n_s(1+n_o))$. La borne est donc

$$\boxed{T_{\max}=O\!\left(N^2\bigl[1+R(1+n_o)(1+n_s)\bigr]\right).}$$

Avec au moins deux objets, si chaque trajet atteint $R$ impacts et si chaque source nécessite le parcours des objets, on atteint **$\Theta(N^2 R n_o(1+n_s))$**. Sans objet, le pire cas coûte $\Theta(N^2)$. Avec un seul objet, il y a au plus un impact par rayon et le pire cas coûte $\Theta(N^2(1+n_s))$.

### V.B — Une optimisation

### Q29
#### Solution

```python
def table_risque(risque):
    res = [[[] for _ in IdSrc] for _ in IdObj]
    for id_rec, id_src, id_occ in risque:
        i = IdObj.index(id_rec)
        j = IdSrc.index(id_src)
        k = IdObj.index(id_occ)
        res[i][j].append(k)
    return res
```

Chaque case est une liste distincte. Elle contient des **indices Python** d’occultants, et non leurs identifiants SQL.

### Q30
#### Solution

```python
def visible_opt(j, k, P):
    src = Source[j]
    if not au_dessus(Objet[k], P, src):
        return False
    r = ra(src, P)
    distance = norme(vec(src, P))
    for i in TableRisque[k][j]:
        hit = premiere_intersection(r, Objet[i], False)
        if hit is not None and hit[1] < distance:
            return False
    return True
```

La table élimine les objets dont l’ombre ne peut pas atteindre la sphère réceptrice. Pour les autres, le test sur le segment reste nécessaire pour décider si **ce point $P$** est masqué.

## Bilan

Le rendu repose sur trois opérations distinctes : prendre la première intersection d’une demi-droite, tester l’absence d’obstacle sur un segment et additionner les contributions lumineuses. Avec réflexion, le trajet se construit depuis l’œil mais sa couleur se calcule en sens inverse. La table de risques réduit le nombre de tests d’ombre, sans changer le résultat.
