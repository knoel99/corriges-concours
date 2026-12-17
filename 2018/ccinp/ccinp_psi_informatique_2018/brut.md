# CCINP PSI — Informatique 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve d'informatique du concours CCINP, filière PSI, session 2018 (épreuve PSIIN07, vendredi 4 mai, 8 h–11 h, calculatrices interdites). Le sujet comporte **4 parties indépendantes** et **22 questions**, à traiter en **Python** (syntaxe rappelée en annexe, page 16), sauf les questions de bases de données traitées en **SQL**. L'utilisation des fonctions `min` et `max` n'est pas acceptée ; les programmes doivent être rendus en forme définitive, expliqués et commentés.

Le sujet porte sur le système d'aide à l'arbitrage **Hawk-Eye** au tennis (10 caméras haute vitesse, jusqu'à 1 000 images/s) :

- **Partie I — Présentation générale du système** : aucune question ; présentation du système et des 7 étapes de l'algorithme de tracking ;
- **Partie II — Modélisation de la trajectoire de la balle (Q1–Q2)** : mise sous forme de Cauchy des équations du mouvement (traînée de l'air et effet Magnus) et schéma d'Euler ;
- **Partie III — Tracking et reconstruction de la trajectoire (Q3–Q18)** : taille mémoire des images (III.1, Q3–Q6), détection de la position 2D de la balle (III.2, Q7–Q12), calcul de la position 3D par triangularisation (III.3, Q13–Q14), assemblage des positions 3D (III.4, Q15), détermination de l'impact au sol et décision IN/OUT (III.5, Q16–Q17), visualisation 3D (III.6, Q18) ;
- **Partie IV — Exploitation des données en SQL (Q19–Q22)** : tables MATCHS et POINTS d'un tournoi.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1 à 7 sont des images sans texte. Aucune question n'en dépend de manière bloquante : les schémas demandés en Q9 sont tracés en blocs texte et la figure 5 est décrite textuellement. Aucune valeur de figure n'est inventée.

## Partie I — Présentation générale du système

Aucun questionnement dans cette partie. Elle présente le système Hawk-Eye (dix caméras réparties à égale distance autour du court, enregistrant jusqu'à 1 000 images par seconde) et décompose l'algorithme de traitement en 7 étapes : limites du terrain, calibrage des caméras, détection 2D de la balle, triangularisation 3D, assemblage des images, détermination de l'impact au sol, reconstruction de la trajectoire 3D. On retiendra surtout que la modélisation physique de la Partie II, seule, est insuffisante pour l'aide à la décision arbitrale (vent, déformation de la balle, aléas non pris en compte) : il faut vérifier la position de la balle à chaque instant, ce que fait la Partie III.

## Partie II — Modélisation de la trajectoire de la balle

### Q1
#### Solution
Avec $v_z = 0$, la norme de la vitesse est $V = \sqrt{u^2 + v^2}$, et comme $\alpha$ est l'angle entre le plan horizontal $(O,\vec{x},\vec{z})$ et $\vec{V}$ :

$$\cos\alpha = \frac{u}{V}$$

$$\sin\alpha = \frac{v}{V}$$

d'où $V^2\cos\alpha = V\,u$, $V^2\sin\alpha = V\,v$, $V\Omega\sin\alpha = \Omega\,v$ et $V\Omega\cos\alpha = \Omega\,u$. On pose :

$$a = \frac{\pi R^2\,\rho_{air}\,C_1}{2m}$$

$$b = \frac{\rho_{air}\,R^3\,C_2\,\Omega}{m}$$

Les équations (2) et (3) donnent alors $\ddot{x} = -a\,V\,u - b\,v$ et $\ddot{y} = -g - a\,V\,v + b\,u$. Avec $Y = (u, v, x, y)^T$, le problème de Cauchy s'écrit :

$$
\frac{dY}{dt} = F(Y,t) =
\begin{pmatrix}
-a\,V\,u - b\,v \\
-g - a\,V\,v + b\,u \\
u \\
v
\end{pmatrix}
$$

La fonction $F$ ne dépend pas explicitement de $t$ (problème autonome) ; la condition initiale est $Y(0) = (u_0, v_0, x_0, y_0)^T$.

### Q2
#### Solution
```python
def euler(T, N, F, Y0):
    Y = zeros((len(Y0), N))
    t = arange(0, T, T / N)
    Y[:, 0] = Y0                                  # conditions initiales
    for i in range(1, N):
        Y[:, i] = Y[:, i-1] + (T / N) * F(t[i-1], Y[:, i-1])   # Yi = Yi-1 + dt*F(ti-1, Yi-1)
    return (t, Y)
```

La colonne $Y[:, i]$ contient l'approximation de $Y(t_i)$ ; le schéma d'Euler explicite $Y_{i+1} = Y_i + \Delta t\,F(t_i, Y_i)$ est appliqué avec le pas constant $\Delta t = T/N$. Complexité : $N$ évaluations de $F$, soit $O(N)$ (pour un $F$ en $O(1)$ sur un vecteur de taille fixée).

## Partie III.1 — Détermination de la taille des fichiers récupérés

### Q3
#### Solution
L'image est un tableau `list` à trois dimensions de taille $n \times m \times 3$ avec $n = 1024$ et $m = 768$ :

- `len(image1)` = **1024** (dimension selon $x$, c'est-à-dire le nombre de « lignes » `image1[x]`) ;
- `len(image1[12][244])` = **3** (les trois composantes rouge, vert, bleu du pixel $(x=12, y=244)$) ;
- `image1[12][244][2]` est un **entier (`int`)** compris entre 0 et 255 (composante bleue) ; `len` ne s'applique qu'à des objets conteneurs (liste, chaîne…) : l'expression `len(image1[12][244][2])` est donc **invalide** (elle lève une `TypeError`).

### Q4
#### Solution
Le tableau contient $n \times m \times 3$ valeurs :

$$N_{valeurs} = 1024 \times 768 \times 3 = 2\,359\,296$$

Chaque valeur étant un entier compris entre 0 et 255, codable sur **1 octet** :

$$\boxed{M_{image} = 2\,359\,296\ \text{octets} \approx 2{,}36\ \text{Mo} \; (\approx 2{,}25\ \text{Mio})}$$

(Remarque : en pratique, une `list` Python stocke des références de 8 octets vers des objets `int` d'environ 28 octets, soit environ 36 octets par valeur et ≈ 85 Mo pour l'image complète ; le calcul attendu ici est celui des données brutes, 1 octet par niveau.)

### Q5
#### Solution
Un point joué dure en moyenne 10 s ; les 10 caméras fournissent 1 000 images/s chacune, soit :

$$N_{images,\,point} = 10 \times 1000 \times 10 = 10^{5}\ \text{images par point}$$

$$M_{point} = 10^{5} \times 2{,}36 \times 10^{6}\ \text{octets} \approx 2{,}4 \times 10^{11}\ \text{octets} \approx 236\ \text{Go par point}$$

Un set comporte en moyenne 100 points joués :

$$\boxed{M_{set} = 100 \times M_{point} \approx 2{,}4 \times 10^{13}\ \text{octets} \approx 23{,}6\ \text{To} \;(\approx 24\ \text{To}) \text{ par set}}$$

**Moyen de stockage** : un stockage de masse persistant et de grande capacité — disques durs (baie de disques RAID, NAS), éventuellement bandes magnétiques pour l'archivage — est indispensable ; la mémoire vive ne convient pas (voir Q6).

### Q6
#### Solution
La **mémoire vive** (RAM, *Random Access Memory*) est la mémoire **volatile** de l'ordinateur, directement adressable par le processeur : elle contient les programmes et les données en cours d'utilisation, avec un accès très rapide, mais son contenu est **effacé à la mise hors tension** et sa capacité reste limitée (quelques dizaines de Go) pour un coût au gigaoctet bien supérieur à celui d'un disque.

**Inconvénients pour les données de la question précédente** : le volume à stocker (≈ 236 Go par point, ≈ 24 To par set) dépasse de très loin la capacité d'une RAM usuelle et coûterait extrêmement cher ; de plus, la RAM est volatile, donc inadaptée à la sauvegarde : les images doivent être écrites sur un **stockage de masse non volatile** (disques durs), la RAM ne servant que pour les traitements courants (images en cours d'analyse).

## Partie III.2 — Calcul de la position 2D de la balle (étape 3)

### Q7
#### Solution
```python
def detection(image1, image2):
    n = len(image1)
    m = len(image1[0])
    image_gray = [[0 for j in range(m)] for i in range(n)]
    for x in range(n):
        for y in range(m):
            r1, g1, b1 = image1[x][y][0], image1[x][y][1], image1[x][y][2]
            r2, g2, b2 = image2[x][y][0], image2[x][y][1], image2[x][y][2]
            delta = (r1 - r2)**2 + (g1 - g2)**2 + (b1 - b2)**2
            if delta > 255:            # saturation (min/max interdits : test explicite)
                delta = 255
            image_gray[x][y] = delta
    return image_gray
```

Affectation : `image_gray = detection(im1, im2)`.

La fonction renvoie un tableau $n \times m$ de niveaux de gris : $\Delta$ vaut 0 pour un pixel identique sur les deux images (fond fixe) et jusqu'à 255 pour un pixel fortement modifié (objet en mouvement). Complexité : $O(n\,m)$ par paire d'images.

### Q8
#### Solution
```python
def filtre(image, seuil):
    n = len(image)
    m = len(image[0])
    res = [[0 for j in range(m)] for i in range(n)]
    for i in range(n):
        for j in range(m):
            if image[i][j] < seuil:
                res[i][j] = 0
            else:
                res[i][j] = 1
    return res
```

Le tableau renvoyé vaut 1 aux pixels dont le niveau de gris atteint le seuil (objets en mouvement retenus), 0 ailleurs (parties figées éliminées). Le seuil est réglable caméra par caméra suivant la luminosité et la météo. Complexité : $O(n\,m)$.

### Q9
#### Solution
Un pixel est **isolé** si, valant 1, aucun de ses 8 voisins (les 4 voisins orthogonaux et les 4 voisins diagonaux) ne vaut 1 ; il est alors éliminé. Schémas (voisinage 3×3) :

```
pixel isolé (éliminé) :        pixel conservé (un voisin à 1) :

0 0 0                           0 1 0
0 1 0                           1 1 0
0 0 0                           0 0 0
```

Parmi les 4 tests, le bon est le **Test 3** : il ne s'applique qu'aux pixels à 1 (`if image[p][c] == 1`), compte les voisins à 1 dans le voisinage 3×3 complet (`k in [p-1, p, p+1]`, `j in [c-1, c, c+1]`) en initialisant `nb_pixel = -1` pour exclure le pixel central lui-même, et élimine le pixel si ce compte est nul.

- Test 1 : faux — le `or` élimine le pixel dès qu'un seul voisin diagonal vaut 0, et il ne teste pas les 4 voisins orthogonaux ;
- Test 2 : faux — le `and` exige que les 4 voisins diagonaux soient tous à 0, mais ignore les voisins orthogonaux (un pixel avec un voisin orthogonal à 1 serait éliminé à tort) ;
- Test 4 : faux — `range(p-1, p+1)` ne contient que `p-1` et `p` : le voisinage est incomplet (il manque la ligne/colonne `+1`).

### Q10
#### Solution
- **Ligne 2** : `dirs = listdir("sequence_" + point)` récupère la liste de tous les noms de fichiers du dossier `sequence_####` contenant les images du point joué (noms du type `image_#####.bmp`). **Ligne 3** : `for image in dirs:` itère sur chaque nom de fichier image de la séquence.
- **Première boucle `for` (lignes 3–7)** : elle parcourt tous les noms de fichiers pour calculer `index_max`, le plus grand numéro d'image de la séquence (`index = int(image[6:11])` extrait les 5 chiffres du nom `image_#####.bmp`). Intérêt : `listdir` ne renvoie pas les noms dans l'ordre, il faut donc explorer toute la liste pour trouver le dernier indice.
- **Deuxième boucle `for` (lignes 11–19)** : elle analyse la fenêtre des 3 000 dernières images (`index_init = index_max - 3000`). Quand le fichier courant est le premier de la fenêtre, on charge `image2` ; pour chaque fichier suivant, on décale (`image1 = deepcopy(image2)`, puis `image2 = imread(...)`) et on appelle `traitement(image1, image2)`, qui détecte les positions des balles possibles entre deux images consécutives ; le résultat est ajouté à `seq_balle`. Intérêt : construire, image par image, la liste `seq_balle` des positions détectées de la balle pour le point analysé.
- **Intérêt du programme** : extraire automatiquement, pour un point litigieux choisi par l'arbitre, la séquence des positions de la balle à partir des images de la caméra, séquence qui servira ensuite (Q11) à ne retenir que les « balles bonnes » et à reconstruire la trajectoire.

### Q11
#### Solution
**a)** `pos1` et `pos2` sont des listes de 2 éléments de type `int` (coordonnées pixel) ; le vecteur déplacement est une liste de 2 `int` :

```python
def deplacement(pos1, pos2):
    dx = pos2[0] - pos1[0]
    dy = pos2[1] - pos1[1]
    return [dx, dy]
```

Dimensions de la zone de recherche (avec le minimum de 3 pixels, et sans `min`/`max`) :

```python
dep = deplacement(pos1, pos2)
Lx = 2 * abs(dep[0]) + 1
if Lx < 3:
    Lx = 3
Ly = 2 * abs(dep[1]) + 1
if Ly < 3:
    Ly = 3
```

**b)** `liste_balle_i` est la liste « plate » des coordonnées des balles candidates de l'image $i$ (structure $[x_1, y_1, x_2, y_2, \dots]$) :

```python
def distance_quad(xc, yc, liste_balle_i):
    d = []
    for k in range(0, len(liste_balle_i), 2):
        dx = liste_balle_i[k] - xc
        dy = liste_balle_i[k+1] - yc
        d.append(dx*dx + dy*dy)
    return d
```

**c)** On ne garde que les balles situées dans le rectangle de centre $(x_c, y_c)$ et de dimensions $L_x \times L_y$, puis on choisit la plus proche du centre (distance au carré minimale, sans `min`) :

```python
def cherche_balle(xc, yc, Lx, Ly, liste_balle_i):
    demi_x = (Lx - 1) // 2
    demi_y = (Ly - 1) // 2
    candidats = []
    for k in range(0, len(liste_balle_i), 2):
        x = liste_balle_i[k]
        y = liste_balle_i[k+1]
        if abs(x - xc) <= demi_x and abs(y - yc) <= demi_y:
            candidats.append([x, y])
    if candidats == []:
        return [None, None]
    liste_c = [c for balle in candidats for c in balle]   # liste plate des candidats
    d = distance_quad(xc, yc, liste_c)
    ind = 0
    for k in range(1, len(d)):
        if d[k] < d[ind]:
            ind = k
    return candidats[ind]
```

**d)** `seq_balle` est la liste des listes d'une image : `seq_balle[0] = [x0, y0]` et `seq_balle[i]` est la liste plate des candidates de l'image $i$ :

```python
def traj_balle(seq_balle, vit_init):
    traj = [seq_balle[0][0], seq_balle[0][1]]   # [x0, y0]
    pos = seq_balle[0]                          # dernière balle retenue
    dep = [vit_init[0], vit_init[1]]            # vecteur déplacement initial
    for i in range(1, len(seq_balle)):
        xc = pos[0] + dep[0]
        yc = pos[1] + dep[1]
        Lx = 2 * abs(dep[0]) + 1
        if Lx < 3:
            Lx = 3
        Ly = 2 * abs(dep[1]) + 1
        if Ly < 3:
            Ly = 3
        balle = cherche_balle(xc, yc, Lx, Ly, seq_balle[i])
        if balle[0] is None:
            traj += [None, None]                # aucune balle dans la zone
            continue                            # on garde le même déplacement
        traj += balle                           # [xi, yi] retenu
        dep = deplacement(pos, balle)
        pos = balle
    return traj
```

La fonction renvoie la liste plate des « balles bonnes » $[x_0, y_0, x_1, y_1, \dots]$. (Le cas de deux images successives sans balle dans la zone n'est pas traité, comme le permet l'énoncé ; en cas d'égalité de distance, l'arbitraire du parcours convient.)

### Q12
#### Solution
Limites et défauts de l'algorithme :

- **Hypothèse de vitesse quasi constante** entre deux images successives : fausse à haute vitesse ou après un rebond (la zone de recherche, centrée sur la position extrapolée, peut manquer la balle) ;
- **Pas de modèle d'accélération** : le déplacement précédent est simplement recopié ; en cas d'absence de balle dans la zone, on renvoie `[None, None]` et la trajectoire est rompue (deux absences successives ne sont pas traitées) ;
- **Choix arbitraire en cas d'égalité** de distance au centre lorsque plusieurs candidates sont présentes ;
- **Faux positifs possibles** : tout objet en mouvement de taille compatible (joueur, ombre, reflet, arbitre) peut être retenu comme « balle », la trajectoire n'étant utilisée que pour lever les ambiguïtés, pas pour valider la forme ou la couleur ;
- **Sensibilité au seuil** de `filtre` (luminosité, météo) et au prétraitement (pixels isolés, objets trop grands) ;
- **Perte de la balle** si elle sort du champ de la caméra ou si sa vitesse apparente dépasse la demi-zone ;
- la position initiale $[x_0, y_0]$ et la vitesse initiale `vit_init` sont supposées fournies par un autre traitement : une mauvaise initialisation propage l'erreur sur toute la trajectoire.

## Partie III.3 — Calcul de la position 3D de la balle par triangularisation (étape 4)

### Q13
#### Solution
Avec la disparité $d = x_1 - x_2$ :

```python
def pos_loc(e, f, x1, x2, y1, y2):
    d = x1 - x2
    x1i = e * x1 / d
    y1i = e * y1 / d
    z1i = e * f / d
    return [x1i, y1i, z1i]
```

La fonction renvoie la liste `pos1i = [x1i, y1i, z1i]` des coordonnées de la balle dans le repère local de la caméra 1 (profondeur $z_{1i} = ef/d$ inversement proportionnelle à la disparité).

### Q14
#### Solution
Si $R_1 = R_{y1} R_{x1}$ est la matrice de rotation de la base 1 vers la base 0 (on rappelle que $R_1 U_1 = U_0$), la position dans le repère global est $U_g = T_1 + R_1 U_1$ :

```python
def pos_glo(pos1i, T1, Rx1, Ry1):
    U1 = array(pos1i)
    R1 = Ry1.dot(Rx1)               # matrice de rotation R1 = Ry1 . Rx1
    U0 = R1.dot(U1)                 # U0 = R1 . U1
    posgi = U0 + array(T1)          # translation T1
    return [posgi[0], posgi[1], posgi[2]]
```

La fonction renvoie la liste `posgi = [xgi, ygi, zgi]` des coordonnées de la balle dans le repère global à l'instant $i$.

## Partie III.4 — Assemblage des positions 3D (étape 5)

### Q15
#### Solution
```python
def traj3D(coord_loc, T1, Rx1, Ry1):
    coord_glo = []
    for i in range(len(coord_loc)):
        posgi = pos_glo(coord_loc[i], T1, Rx1, Ry1)
        coord_glo.append(posgi)
    return coord_glo
```

La fonction renvoie la liste `coord_glo = [[xg0, yg0, zg0], [xg1, yg1, zg1], ..., [xgN, ygN, zgN]]` des $N+1$ positions de la balle dans le repère global, dans l'ordre chronologique, obtenue en appliquant `pos_glo` à chaque position locale de `coord_loc`.

## Partie III.5 — Détermination de l'impact de la balle avec le sol (étape 6)

### Q16
#### Solution
La balle (indéformable, de rayon $R = 0{,}033$ m) touche le sol quand la cote $y$ de son centre vaut $R$. On cherche d'abord une image dont la cote $y$ tombe dans la bande $[R, R+\varepsilon]$ ; à défaut, on repère l'inversion du sens de déplacement selon $y$ (descente puis remontée, c'est-à-dire un minimum local de $y$) entre deux images successives et on moyenne les coordonnées $x$ et $z$ de ces deux images :

```python
def det_impact(coord_glo, eps):
    R = 0.033
    n = len(coord_glo)
    for i in range(n):                          # bande [R, R+eps]
        y = coord_glo[i][1]
        if R <= y <= R + eps:
            return [coord_glo[i][0], coord_glo[i][2]]
    for i in range(1, n - 1):                   # inversion du sens selon y
        y_prev = coord_glo[i-1][1]
        y_i = coord_glo[i][1]
        y_next = coord_glo[i+1][1]
        if y_prev > y_i and y_i < y_next:       # minimum local : rebond
            x_imp = (coord_glo[i][0] + coord_glo[i+1][0]) / 2
            z_imp = (coord_glo[i][2] + coord_glo[i+1][2]) / 2
            return [x_imp, z_imp]
    return [None, None]
```

La fonction renvoie la liste `impact = [x_imp, z_imp]` de la position de l'impact dans le repère global (plan du sol $y = 0$).

### Q17
#### Solution
Le terrain fait $L = 24$ m de long (selon $x$) sur $l = 11$ m de large (selon $z$), l'origine $O$ du repère global étant un coin du terrain. La balle est **IN** si l'impact est dans le rectangle $[0, L] \times [0, l]$ (une balle sur la ligne est IN, d'où les inégalités larges) :

```python
def res_final(impact, L, l):
    x_imp = impact[0]
    z_imp = impact[1]
    if 0 <= x_imp <= L and 0 <= z_imp <= l:
        return "IN"
    else:
        return "OUT"
```

## Partie III.6 — Reconstruction de la trajectoire 3D de la balle (étape 7)

### Q18
#### Solution
```python
def vis_traj3D(coord_glo):
    xs = [coord_glo[i][0] for i in range(len(coord_glo))]
    ys = [coord_glo[i][1] for i in range(len(coord_glo))]
    zs = [coord_glo[i][2] for i in range(len(coord_glo))]
    gca(projection='3d').plot(xs, ys, zs)
    xlabel('x (m)')
    ylabel('y (m)')
    title('Trajectoire 3D de la balle')
```

On extrait les trois listes de coordonnées de `coord_glo` et on trace la courbe 3D avec `gca(projection='3d').plot(x, y, z)` (annexe), en ajoutant titres et labels des axes pour la visualisation par les spectateurs.

## Partie IV — Exploitation des données fournies par le Hawk-Eye (SQL)

### Q19
#### Solution
Une **clé primaire** est un attribut (ou un ensemble d'attributs) d'une table dont la valeur **identifie de manière unique chaque enregistrement** : deux lignes distinctes ne peuvent pas avoir la même valeur de clé primaire (unicité), et cette valeur ne peut pas être nulle. **Intérêt** : accès direct et rapide à un enregistrement (index automatique), intégrité des données, et possibilité de référencer la table depuis une autre table par une **clé étrangère** (ici `POINTS.mid` référence `MATCHS.id`), ce qui garantit l'intégrité référentielle et des jointures fiables.

### Q20
#### Solution
Federer peut être `joueur1` ou `joueur2` (les deux joueurs sont rangés par ordre alphabétique, donc sa position n'est pas fixe) :

```sql
SELECT id
FROM MATCHS
WHERE joueur1 = 'Federer' OR joueur2 = 'Federer';
```

### Q21
#### Solution
```sql
SELECT MAX(nombre)
FROM POINTS
WHERE mid = 4;
```

### Q22
#### Solution
Le nom du match est dans MATCHS, le nom de fichier dans POINTS : il faut joindre les deux tables par `mid = id` :

```sql
SELECT POINTS.fichier
FROM POINTS
JOIN MATCHS ON POINTS.mid = MATCHS.id
WHERE MATCHS.nom = 'Federer-Murray';
```

## Bilan

- **Modélisation (Partie II)** : avec $Y = (u, v, x, y)^T$, les équations (2)–(3) se mettent sous la forme de Cauchy $\frac{dY}{dt} = F(Y,t)$ avec $F = (-aVu - bv,\; -g - aVv + bu,\; u,\; v)^T$, où $a = \pi R^2\rho_{air}C_1/(2m)$, $b = \rho_{air}R^3C_2\Omega/m$ et $V = \sqrt{u^2+v^2}$ (Q1) ; le schéma d'Euler explicite $Y_{i+1} = Y_i + \Delta t\,F(t_i, Y_i)$ se programme en $O(N)$ évaluations de $F$ (Q2).
- **Taille des données (III.1)** : image $1024 \times 768 \times 3$ = 2 359 296 valeurs ≈ 2,36 Mo ; ≈ 236 Go par point (10 caméras × 1 000 img/s × 10 s) et ≈ 24 To par set de 100 points → stockage de masse (disques), la RAM étant volatile et limitée (Q3–Q6).
- **Détection 2D (III.2)** : différence au carré par canal saturée à 255 (`detection`), seuillage binaire (`filtre`), élimination des pixels isolés (Test 3 : voisinage 8-connexe), puis suivi par zone de recherche rectangulaire centrée sur la position extrapolée (`deplacement`, `distance_quad`, `cherche_balle`, `traj_balle`) (Q7–Q12). Pièges : `min`/`max` interdits, saturation par `if`, convention de liste plate, minimum 3 pixels pour $L_x, L_y$.
- **Triangularisation (III.3–III.4)** : profondeur $z_{1i} = ef/d$ avec $d = x_1 - x_2$ (`pos_loc`), passage au repère global par $U_g = T_1 + R_{y1}R_{x1}\,U_1$ (`pos_glo`, produits `numpy.dot`), assemblage chronologique (`traj3D`) (Q13–Q15).
- **Impact et décision (III.5)** : détection de la bande $[R, R+\varepsilon]$ selon $y$ ($R = 0{,}033$ m), sinon moyenne des deux images encadrant le rebond (`det_impact`) ; IN si $0 \le x_{imp} \le L$ et $0 \le z_{imp} \le l$ (`res_final`) (Q16–Q17).
- **Visualisation (III.6)** : `gca(projection='3d').plot(x, y, z)` (Q18).
- **SQL (Partie IV)** : clé primaire = identifiant unique non nul d'une ligne, servant aussi de cible aux clés étrangères ; `SELECT ... WHERE ... OR ...` (Q20), `MAX` avec `WHERE` (Q21), `JOIN ... ON` pour croiser MATCHS et POINTS (Q22).
- **Limites** : figures 1 à 7 non OCRisées ; aucune question n'en dépend bloquante (schémas de Q9 tracés en texte, figure 5 décrite textuellement), aucune valeur de figure n'a été inventée.
