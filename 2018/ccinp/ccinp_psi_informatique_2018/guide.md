# CCINP PSI — Informatique 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve d'informatique du concours CCINP, filière PSI, session 2018 (épreuve PSIIN07, vendredi 4 mai 2018, 8 h–11 h, soit **3 h**, calculatrices interdites). Le sujet comporte **4 parties indépendantes** et **22 questions** : tout se traite en **Python** (syntaxe rappelée en annexe, page 16), sauf la partie IV en **SQL**. Contrainte transversale : les fonctions `min` et `max` **ne sont pas acceptées** — les remplacer par des tests explicites. Les programmes doivent être rendus en forme définitive, expliqués et commentés (un algorithme sans explication ne suffit pas).

**Thème** : le système d'aide à l'arbitrage **Hawk-Eye** au tennis — 10 caméras haute vitesse (jusqu'à 1 000 images/s) réparties autour du court ; l'étude porte sur le *tracking* de la balle, la reconstruction 3D de sa trajectoire et la décision IN/OUT à partir du point d'impact au sol.

**Découpage et notions mobilisées** :

- **Partie I — présentation** (aucune question) : le système et les 7 étapes de l'algorithme ;
- **Partie II — modélisation physique (Q1–Q2)** : équations du mouvement avec traînée de l'air (∝ $V^2$) et effet Magnus (∝ $V\Omega$) ; mise sous forme de problème de Cauchy $dY/dt = F(Y,t)$ ; schéma d'Euler explicite. Notions : systèmes différentiels, discrétisation, complexité ;
- **Partie III — tracking et reconstruction (Q3–Q18)** : taille mémoire des images et mémoires (III.1, Q3–Q6) ; détection 2D de la balle par différence d'images, seuillage, filtrage des pixels isolés, suivi par zone de recherche (III.2, Q7–Q12) ; triangularisation stéréo (III.3, Q13–Q14) ; assemblage des positions 3D (III.4, Q15) ; impact au sol et décision IN/OUT (III.5, Q16–Q17) ; visualisation 3D (III.6, Q18). Notions : tableaux `list`/numpy (`zeros`, `arange`, `array`, `dot`), traitement d'image élémentaire, géométrie stéréo (disparité, matrices de rotation/translation) ;
- **Partie IV — SQL (Q19–Q22)** : tables MATCHS et POINTS d'un tournoi ; clé primaire, `SELECT`/`WHERE`/`MAX`, jointure.

**Difficulté et gestion du temps** : 3 h pour 22 questions, soit environ 8 minutes par question en moyenne. **Questions rapides à ne pas manquer** : Q3–Q6 (calculs directs), Q8, Q13, Q15, Q17, Q19–Q22 (SQL et définitions courtes). **Questions plus longues** : Q7, Q11 (plusieurs fonctions à écrire), Q16, Q10 (commentaires). **Pièges transversaux** : `min`/`max` interdits partout ; saturation de $\Delta$ à 255 par un `if` ; minimum de 3 pixels pour la zone de recherche ; convention de « liste plate » pour les coordonnées ; `range(p-1, p+1)` qui s'arrête à $p$ (piège du voisinage en Q9).

**Limite de la source** : extraction texte sans OCR ; les figures 1 à 7 sont des images sans texte. Aucune question n'en dépend de manière bloquante : les schémas demandés en Q9 sont tracés en blocs texte, la figure 5 (zone de recherche) est décrite textuellement, et les formules de triangularisation (Q13) figurent dans le texte. Aucune valeur de figure n'est inventée.

## Partie I — Présentation générale du système

Pas de question dans cette partie : elle situe le problème (10 caméras, 1 000 img/s) et décompose l'algorithme en 7 étapes (limites du terrain, calibrage des caméras, détection 2D, triangularisation 3D, assemblage, impact au sol, reconstruction 3D affichée). **Point-clé à retenir pour la suite** : la modélisation physique seule (Partie II) est insuffisante pour arbitrer (vent, déformation de la balle, aléas non modélisés) — d'où le tracking direct de la balle image par image (Partie III).

## Partie II — Modélisation de la trajectoire de la balle

**Rappel de cours.** Un système d'équations différentielles du premier ordre s'écrit $dY/dt = F(Y,t)$ avec la condition initiale $Y(0) = Y_0$ (problème de Cauchy). Le schéma d'Euler explicite discrétise au pas constant $\Delta t = T/N$ : $Y_{i+1} = Y_i + \Delta t\,F(t_i, Y_i)$. Ici le mouvement est plan ($v_z = 0$), la traînée de l'air est dirigée selon $-\vec{t}$ avec une norme en $V^2$, et la force de Magnus (effet de la rotation $\Omega$ selon $\vec{z}$) est dirigée selon $\vec{n}$ avec une norme en $V\Omega$.

### Q1
> [!INDICATION]
> Exprimer $\cos\alpha$ et $\sin\alpha$ en fonction des composantes $u$ et $v$ de la vitesse : $\alpha$ est l'angle entre la vitesse et le plan horizontal, et $V = \sqrt{u^2+v^2}$ puisque $v_z = 0$.

> [!INDICATION]
> Poser le vecteur d'état $Y = (u, v, x, y)^T$ avec $u = dx/dt$, $v = dy/dt$. Introduire deux coefficients $a$ et $b$ regroupant toutes les constantes, et réécrire $\ddot{x}$ et $\ddot{y}$ uniquement en fonction de $u$ et $v$ (utiliser $V^2\cos\alpha = V\,u$, $V\Omega\sin\alpha = \Omega\,v$, etc.).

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

> [!METHODE]
> Pour mettre un système d'EDO sous forme de Cauchy : constituer le vecteur d'état (d'abord les vitesses, puis les positions), éliminer les dérivées secondes et la norme $V$ au profit des seules composantes de la vitesse.

### Q2
> [!INDICATION]
> Le schéma est imposé : $Y_{i+1} = Y_i + \Delta t\,F(t_i, Y_i)$. Quelles sont les deux zones à compléter ? Attention : `t = arange(0, T, T/N)` contient $N$ valeurs $t_0 \dots t_{N-1}$, et `Y` est une matrice de taille `(len(Y0), N)`.

> [!INDICATION]
> La boucle va de 1 à $N-1$ : à chaque itération, la colonne $i$ se calcule à partir de la colonne $i-1$, de l'instant $t[i-1]$ et du pas $T/N$. Ne pas oublier la condition initiale.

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

La colonne $Y[:, i]$ contient l'approximation de $Y(t_i)$ ; le schéma d'Euler explicite est appliqué avec le pas constant $\Delta t = T/N$. Complexité : $N$ évaluations de $F$, soit $O(N)$ pour un $F$ en $O(1)$ sur un vecteur de taille fixée.

> [!PIEGE]
> Deux oublis classiques : la condition initiale `Y[:, 0] = Y0`, et l'indice de `t` — pour calculer la colonne `i`, on évalue `F` en `t[i-1]`, pas en `t[i]`.

## Partie III.1 — Détermination de la taille des fichiers récupérés

**Rappel de cours.** Une image couleur de résolution $n \times m$ stocke $n \times m \times 3$ entiers sur $[0, 255]$ (R, V, B) ; un entier de $[0,255]$ tient sur **1 octet** (8 bits = 256 valeurs). Conversions : $1\ \text{Mo} = 10^6$ octets, $1\ \text{Mio} = 2^{20}$ octets ; $1\ \text{Go} = 10^9$ octets, $1\ \text{To} = 10^{12}$ octets. La **mémoire vive** (RAM) est volatile (contenu effacé hors tension), rapide et adressable directement, mais de capacité limitée ; le **stockage de masse** (disque dur, SSD, bande) est persistant et de grande capacité.

### Q3
> [!INDICATION]
> Quelles sont les trois dimensions du tableau `image1` ? Que vaut `len` à chaque niveau d'imbrication : `image1`, puis `image1[x]`, puis `image1[x][y]` ?

> [!INDICATION]
> `image1[x][y]` est la liste des 3 composantes RVB du pixel. Quel est le type de `image1[x][y][2]` — et `len` s'applique-t-elle à un entier ?

#### Solution
L'image est un tableau `list` à trois dimensions de taille $n \times m \times 3$ avec $n = 1024$ et $m = 768$ :

- `len(image1)` = **1024** (dimension selon $x$, c'est-à-dire le nombre de « lignes » `image1[x]`) ;
- `len(image1[12][244])` = **3** (les trois composantes rouge, vert, bleu du pixel $(x=12, y=244)$) ;
- `image1[12][244][2]` est un **entier (`int`)** compris entre 0 et 255 (composante bleue) ; `len` ne s'applique qu'à des objets conteneurs (liste, chaîne…) : l'expression `len(image1[12][244][2])` est donc **invalide** (elle lève une `TypeError`).

### Q4
> [!INDICATION]
> Nombre total de valeurs = $n \times m \times 3$. Chaque valeur étant dans $[0,255]$, sur combien d'octets est-elle codée ?

#### Solution
Le tableau contient $n \times m \times 3$ valeurs :

$$N_{valeurs} = 1024 \times 768 \times 3 = 2\,359\,296$$

Chaque valeur étant un entier compris entre 0 et 255, codable sur **1 octet** :

$$\boxed{M_{image} = 2\,359\,296\ \text{octets} \approx 2{,}36\ \text{Mo} \; (\approx 2{,}25\ \text{Mio})}$$

(Remarque : en pratique, une `list` Python stocke des références de 8 octets vers des objets `int` d'environ 28 octets, soit environ 36 octets par valeur et ≈ 85 Mo pour l'image complète ; le calcul attendu ici est celui des données brutes, 1 octet par niveau.)

### Q5
> [!INDICATION]
> Images par point = 10 caméras × 1 000 img/s × 10 s de durée moyenne. Multiplier par la taille d'une image, puis par 100 points par set. Donner un ordre de grandeur en Go puis en To.

> [!INDICATION]
> Quel support de stockage atteint des dizaines de To, persiste hors tension et reste abordable ?

#### Solution
Un point joué dure en moyenne 10 s ; les 10 caméras fournissent 1 000 images/s chacune, soit :

$$N_{images,\,point} = 10 \times 1000 \times 10 = 10^{5}\ \text{images par point}$$

$$M_{point} = 10^{5} \times 2{,}36 \times 10^{6}\ \text{octets} \approx 2{,}4 \times 10^{11}\ \text{octets} \approx 236\ \text{Go par point}$$

Un set comporte en moyenne 100 points joués :

$$\boxed{M_{set} = 100 \times M_{point} \approx 2{,}4 \times 10^{13}\ \text{octets} \approx 23{,}6\ \text{To} \;(\approx 24\ \text{To}) \text{ par set}}$$

**Moyen de stockage** : un stockage de masse persistant et de grande capacité — disques durs (baie RAID, NAS), éventuellement bandes magnétiques pour l'archivage — est indispensable ; la mémoire vive ne convient pas (voir Q6).

### Q6
> [!INDICATION]
> Définition usuelle de la mémoire vive. Pourquoi un volume de centaines de Go à dizaines de To ne tient-il pas en RAM, et pourquoi la RAM est-elle inadaptée à la *sauvegarde* ?

#### Solution
La **mémoire vive** (RAM, *Random Access Memory*) est la mémoire **volatile** de l'ordinateur, directement adressable par le processeur : elle contient les programmes et les données en cours d'utilisation, avec un accès très rapide, mais son contenu est **effacé à la mise hors tension** et sa capacité reste limitée (quelques dizaines de Go) pour un coût au gigaoctet bien supérieur à celui d'un disque.

**Inconvénients pour les données de la question précédente** : le volume à stocker (≈ 236 Go par point, ≈ 24 To par set) dépasse de très loin la capacité d'une RAM usuelle et coûterait extrêmement cher ; de plus, la RAM est volatile, donc inadaptée à la sauvegarde : les images doivent être écrites sur un **stockage de masse non volatile** (disques durs), la RAM ne servant que pour les traitements courants (images en cours d'analyse).

## Partie III.2 — Calcul de la position 2D de la balle (étape 3)

**Rappel de cours.** Détection de mouvement par **différence d'images** : pour chaque pixel, $\Delta = (r_1-r_2)^2 + (g_1-g_2)^2 + (b_1-b_2)^2$, saturé à 255 ; seuillage binaire (0/1) ; filtrage des pixels isolés (voisinage 8-connexe) ; puis **suivi par fenêtre de recherche** centrée sur la position extrapolée. Ici `min`/`max` sont interdits : saturation et minimum par `if` explicites.

### Q7
> [!INDICATION]
> Parcourir tous les pixels $(x, y)$ des deux images ; calculer $\Delta$ canal par canal ; garantir $0 \le \Delta \le 255$ par un test explicite (pas de `min`).

> [!INDICATION]
> Construire un nouveau tableau `list` de listes de dimension $n \times m$, rempli de 0, et y recopier $\Delta$ saturé. Quelle instruction affecte le résultat à `image_gray` à partir de `im1`, `im2` ?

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
> [!INDICATION]
> Nouveau tableau de même dimension que `image` ; chaque élément vaut 0 si la valeur est **strictement inférieure** au seuil, 1 sinon. Le seuil est un paramètre (réglable caméra par caméra).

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

Le tableau renvoyé vaut 1 aux pixels dont le niveau de gris atteint le seuil (objets en mouvement retenus), 0 ailleurs (parties figées éliminées). Complexité : $O(n\,m)$.

### Q9
> [!INDICATION]
> Un pixel « isolé » vaut 1 mais ses **8 voisins** (4 orthogonaux + 4 diagonaux) valent 0. Dessiner le voisinage 3×3 dans les deux cas : pixel isolé (à éliminer) et pixel conservé (au moins un voisin à 1).

> [!INDICATION]
> Parmi les 4 tests, lequel (i) ne s'applique qu'aux pixels à 1, (ii) parcourt bien les 8 voisins, (iii) exclut le pixel central du compte, (iv) élimine le pixel si aucun voisin n'est à 1 ? Méfiance : `range(p-1, p+1)` s'arrête à $p$…

#### Solution
Un pixel est **isolé** si, valant 1, aucun de ses 8 voisins ne vaut 1 ; il est alors éliminé. Schémas (voisinage 3×3) :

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

> [!PIEGE]
> `range(a, b)` exclut `b` : `range(p-1, p+1)` vaut `[p-1, p]` et non `[p-1, p, p+1]` — c'est exactement le défaut du Test 4. Pour un voisinage complet, écrire la liste explicite `[p-1, p, p+1]`.

### Q10
> [!INDICATION]
> `listdir` renvoie les noms des fichiers d'un dossier, dans un ordre quelconque. `image[6:11]` extrait les 5 chiffres du nom `image_#####.bmp`. À quoi sert la première boucle `for` ? Et la seconde ?

> [!INDICATION]
> Première boucle : calculer `index_max`, le plus grand indice de la séquence. Seconde boucle : ne retenir que les 3 000 dernières images, charger deux images consécutives (`image1 = deepcopy(image2)` puis `image2 = imread(...)`) et appeler `traitement(image1, image2)` ; le résultat s'ajoute à `seq_balle`.

#### Solution
- **Ligne 2** : `dirs = listdir("sequence_" + point)` récupère la liste de tous les noms de fichiers du dossier `sequence_####` contenant les images du point joué (noms du type `image_#####.bmp`). **Ligne 3** : `for image in dirs:` itère sur chaque nom de fichier image de la séquence.
- **Première boucle `for` (lignes 3–7)** : elle parcourt tous les noms de fichiers pour calculer `index_max`, le plus grand numéro d'image de la séquence (`index = int(image[6:11])` extrait les 5 chiffres du nom `image_#####.bmp`). Intérêt : `listdir` ne renvoie pas les noms dans l'ordre, il faut donc explorer toute la liste pour trouver le dernier indice.
- **Deuxième boucle `for` (lignes 11–19)** : elle analyse la fenêtre des 3 000 dernières images (`index_init = index_max - 3000`). Quand le fichier courant est le premier de la fenêtre, on charge `image2` ; pour chaque fichier suivant, on décale (`image1 = deepcopy(image2)`, puis `image2 = imread(...)`) et on appelle `traitement(image1, image2)`, qui détecte les positions des balles possibles entre deux images consécutives ; le résultat est ajouté à `seq_balle`. Intérêt : construire, image par image, la liste `seq_balle` des positions détectées de la balle pour le point analysé.
- **Intérêt du programme** : extraire automatiquement, pour un point litigieux choisi par l'arbitre, la séquence des positions de la balle à partir des images de la caméra, séquence qui servira ensuite (Q11) à ne retenir que les « balles bonnes » et à reconstruire la trajectoire.

> [!METHODE]
> Pour lire une séquence d'images dont les noms contiennent un numéro : extraire le numéro par slicing (`image[6:11]`), passer à `int`, et retenir le maximum — `listdir` ne garantit aucun ordre.

### Q11
> [!INDICATION]
> **a)** Le vecteur déplacement est `pos2 - pos1`, composante par composante ; les éléments des listes sont des `int` (coordonnées pixel). Dimensions de la zone : $L_x = 2|dx|+1$ et $L_y = 2|dy|+1$, avec un **minimum de 3** (test `if`, `min` interdit).

> [!INDICATION]
> **b)** `liste_balle_i` est une liste **plate** $[x_1, y_1, x_2, y_2, \dots]$ : la parcourir par pas de 2 (`range(0, len(...), 2)`) et renvoyer la liste des $(x - x_c)^2 + (y - y_c)^2$.

> [!INDICATION]
> **c)** Ne garder que les balles du rectangle de centre $(x_c, y_c)$ et de dimensions $L_x \times L_y$ (soit $|x - x_c| \le (L_x-1)/2$ et idem en $y$) ; si aucune, renvoyer `[None, None]` ; sinon celle de **distance au carré minimale** — parcours à la main avec indice du minimum (`min` interdit) — en appelant `distance_quad`.

> [!INDICATION]
> **d)** Initialiser la trajectoire à `[x0, y0]` et le déplacement à `vit_init`. À chaque image $i$ : centrer la zone sur `pos + dep`, calculer $L_x, L_y$ (min 3), chercher la balle ; si trouvée, l'ajouter et mettre à jour `dep = deplacement(pos, balle)` et `pos = balle` ; si `[None, None]`, l'ajouter à la trajectoire et conserver le déplacement courant.

#### Solution
**a)**
```python
def deplacement(pos1, pos2):
    dx = pos2[0] - pos1[0]
    dy = pos2[1] - pos1[1]
    return [dx, dy]
```
`pos1` et `pos2` sont des listes de 2 éléments de type `int` ; le vecteur déplacement renvoyé est une liste de 2 `int`. Dimensions de la zone de recherche (minimum 3 pixels, sans `min`/`max`) :

```python
dep = deplacement(pos1, pos2)
Lx = 2 * abs(dep[0]) + 1
if Lx < 3:
    Lx = 3
Ly = 2 * abs(dep[1]) + 1
if Ly < 3:
    Ly = 3
```

**b)**
```python
def distance_quad(xc, yc, liste_balle_i):
    d = []
    for k in range(0, len(liste_balle_i), 2):
        dx = liste_balle_i[k] - xc
        dy = liste_balle_i[k+1] - yc
        d.append(dx*dx + dy*dy)
    return d
```

**c)**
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

> [!METHODE]
> **Suivi par extrapolation** : la zone de recherche est centrée sur la position prédite `pos + dep` et sa taille est proportionnelle au déplacement ($2|d|+1$, minimum 3) — on compare les distances au carré (évite une racine carrée inutile).

> [!PIEGE]
> La zone de recherche est un **rectangle de dimensions $L_x \times L_y$ centré en $(x_c, y_c)$** : les inégalités sont $|x - x_c| \le (L_x-1)/2$, pas $L_x/2$. Et la liste des candidates est plate : on la parcourt par pas de 2.

### Q12
> [!INDICATION]
> Relire l'algorithme avec un œil critique : que suppose-t-on sur la vitesse entre deux images ? Que se passe-t-il si aucune balle n'est dans la zone — et deux fois de suite ? Quels objets parasites peuvent passer les filtres géométriques ? D'où viennent la position et la vitesse initiales ?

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

**Rappel de cours.** **Stéréo simple** : deux caméras identiques, à la même hauteur, plans focaux parallèles, écartées de $e$ (*baseline*). Si $d = x_1 - x_2$ est la **disparité** (écart des abscisses de la balle dans les deux images), la profondeur dans le repère de la caméra 1 est $z = ef/d$ (inversement proportionnelle à la disparité), d'où $x_{1i} = e\,x_1/d$ et $y_{1i} = e\,y_1/d$. **Changement de repère** : si $R_1$ est la matrice de rotation de la base caméra vers la base globale, $R_1 U_1 = U_0$ et la position globale vaut $U_g = T_1 + R_1 U_1$ (rotation d'abord, translation ensuite).

### Q13
> [!INDICATION]
> Les formules sont données dans l'énoncé : $x_{1i} = e\,x_1/d$, $y_{1i} = e\,y_1/d$, $z_{1i} = e\,f/d$, avec la disparité $d = x_1 - x_2$. Programmer directement et renvoyer la liste `[x1i, y1i, z1i]`.

#### Solution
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
> [!INDICATION]
> Rappel : $R_1 U_1 = U_0$ avec $U_0$ dans la base globale. Comment obtient-on la position globale ? $U_g = T_1 + R_1 U_1$, avec $R_1 = R_{y1} R_{x1}$ (composition des deux rotations données). Utiliser numpy : `array` pour les vecteurs, `dot` pour les produits matrice-vecteur (annexe).

#### Solution
```python
def pos_glo(pos1i, T1, Rx1, Ry1):
    U1 = array(pos1i)
    R1 = Ry1.dot(Rx1)               # matrice de rotation R1 = Ry1 . Rx1
    U0 = R1.dot(U1)                 # U0 = R1 . U1
    posgi = U0 + array(T1)          # translation T1
    return [posgi[0], posgi[1], posgi[2]]
```

La fonction renvoie la liste `posgi = [xgi, ygi, zgi]` des coordonnées de la balle dans le repère global à l'instant $i$.

> [!PIEGE]
> Ne pas oublier la translation `T1` (ajoutée **après** la rotation), et ne pas écrire `U1.dot(R1)` : c'est la matrice qui multiplie le vecteur, pas l'inverse.

## Partie III.4 — Assemblage des positions 3D (étape 5)

### Q15
> [!INDICATION]
> `coord_loc` est la liste des positions locales successives `[[x10,y10,z10], ..., [x1N,y1N,z1N]]`. Appliquer `pos_glo` à chaque élément, dans l'ordre chronologique, et accumuler les résultats dans une liste renvoyée.

#### Solution
```python
def traj3D(coord_loc, T1, Rx1, Ry1):
    coord_glo = []
    for i in range(len(coord_loc)):
        posgi = pos_glo(coord_loc[i], T1, Rx1, Ry1)
        coord_glo.append(posgi)
    return coord_glo
```

La fonction renvoie la liste `coord_glo = [[xg0, yg0, zg0], [xg1, yg1, zg1], ..., [xgN, ygN, zgN]]` des $N+1$ positions de la balle dans le repère global, dans l'ordre chronologique.

> [!METHODE]
> Un « assemblage » n'est qu'une boucle qui réutilise la fonction de changement de repère sur chaque élément d'une liste : penser `pos_glo` (Q14) pour chaque `coord_loc[i]`.

## Partie III.5 — Détermination de l'impact de la balle avec le sol (étape 6)

**Rappel de cours.** Le plan $(O, \vec{x}, \vec{z})$ est horizontal et $y$ est la cote verticale (la pesanteur est $-g\vec{y}$). La balle, indéformable et de rayon $R = 0{,}033$ m, touche le sol quand la cote de son centre vaut $R$. Si aucune image ne tombe dans la bande $[R, R+\varepsilon]$, on repère l'**inversion du sens de déplacement selon $y$** (descente puis remontée = minimum local de $y$) et on moyenne les coordonnées $x$ et $z$ des deux images encadrant le rebond.

### Q16
> [!INDICATION]
> Première passe : chercher une image dont la cote $y$ est dans $[R, R+\varepsilon]$ et renvoyer `[x, z]` de cette image. Sinon : détecter un **minimum local** de $y$ (test $y_{i-1} > y_i$ et $y_i < y_{i+1}$) et renvoyer la moyenne des $x$ et des $z$ des deux images concernées. Que renvoyer si rien n'est trouvé ?

#### Solution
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
> [!INDICATION]
> Le terrain est le rectangle $[0, L] \times [0, l]$ du plan du sol, l'origine $O$ étant un coin du terrain ($L = 24$ m selon $x$, $l = 11$ m selon $z$). Au tennis, une balle sur la ligne est IN : quelles inégalités (larges ou strictes) faut-il écrire ?

#### Solution
La balle est **IN** si l'impact est dans le rectangle $[0, L] \times [0, l]$ (une balle sur la ligne est IN, d'où les inégalités larges) :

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
> [!INDICATION]
> Annexe : `gca(projection='3d').plot(x, y, z)` trace une courbe 3D à partir de trois listes de coordonnées ; `xlabel`, `ylabel`, `title` ajoutent labels et titre. Extraire les trois listes de coordonnées de `coord_glo` (listes en compréhension) puis tracer.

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

**Rappel de cours.** **Clé primaire** : attribut (ou groupe d'attributs) identifiant chaque ligne de façon **unique** et **non nulle** ; il crée un index automatique et peut être référencé par une **clé étrangère** (`POINTS.mid` → `MATCHS.id`). **Requêtes** : `SELECT ... FROM ... WHERE ...` ; agrégat `MAX(colonne)` ; jointure `JOIN ... ON table1.cle = table2.cle` pour croiser deux tables.

### Q19
> [!INDICATION]
> Définition : un attribut (ou un groupe d'attributs) dont la valeur identifie de manière unique chaque enregistrement, sans valeur nulle. Intérêts : unicité/intégrité, accès rapide par index, cible des clés étrangères (ici `POINTS.mid` référence `MATCHS.id`).

#### Solution
Une **clé primaire** est un attribut (ou un ensemble d'attributs) d'une table dont la valeur **identifie de manière unique chaque enregistrement** : deux lignes distinctes ne peuvent pas avoir la même valeur de clé primaire (unicité), et cette valeur ne peut pas être nulle. **Intérêt** : accès direct et rapide à un enregistrement (index automatique), intégrité des données, et possibilité de référencer la table depuis une autre table par une **clé étrangère** (ici `POINTS.mid` référence `MATCHS.id`), ce qui garantit l'intégrité référentielle et des jointures fiables.

### Q20
> [!INDICATION]
> Federer peut être `joueur1` **ou** `joueur2` (les joueurs sont rangés par ordre alphabétique, sa position n'est donc pas fixe) : deux conditions reliées par `OR` sur la même table.

#### Solution
```sql
SELECT id
FROM MATCHS
WHERE joueur1 = 'Federer' OR joueur2 = 'Federer';
```

### Q21
> [!INDICATION]
> Nombre d'échanges **maximum** d'un match donné : agrégat `MAX` sur l'attribut `nombre`, filtré par `mid = 4`.

#### Solution
```sql
SELECT MAX(nombre)
FROM POINTS
WHERE mid = 4;
```

### Q22
> [!INDICATION]
> Le nom du match est dans MATCHS, le nom de fichier dans POINTS : il faut une **jointure** `JOIN MATCHS ON POINTS.mid = MATCHS.id`, filtrée sur `MATCHS.nom = 'Federer-Murray'`, et on sélectionne `POINTS.fichier`.

#### Solution
```sql
SELECT POINTS.fichier
FROM POINTS
JOIN MATCHS ON POINTS.mid = MATCHS.id
WHERE MATCHS.nom = 'Federer-Murray';
```

> [!METHODE]
> En SQL, commencer par repérer **dans quelle table** se trouve chaque attribut du `SELECT` et du `WHERE` : c'est ce qui dicte la jointure et sa condition `ON`.

> [!PIEGE]
> En Q20, oublier le `OR joueur2 = 'Federer'` fait rater tous les matchs où Federer est classé deuxième par ordre alphabétique.

## Bilan

**Méthodes à retenir** :

- **Mise sous forme de Cauchy (Q1)** : vecteur d'état (vitesses puis positions), éliminer la norme $V$ via $\cos\alpha = u/V$, $\sin\alpha = v/V$ ; puis schéma d'Euler explicite $Y_{i+1} = Y_i + \Delta t\,F(t_i, Y_i)$ en $O(N)$ évaluations de $F$ (Q2) — retenir l'indice `t[i-1]` et la condition initiale `Y[:,0] = Y0`.
- **Taille des données et mémoires (Q3–Q6)** : $n \times m \times 3$ valeurs de 1 octet ; ordres de grandeur (Mo/Go/To) ; RAM = volatile, rapide, limitée, pour le traitement courant ; stockage de masse = persistant, grande capacité, pour la sauvegarde.
- **Détection 2D (Q7–Q12)** : différence au carré par canal saturée à 255 (`if`, pas `min`), seuillage binaire, filtrage des pixels isolés par voisinage 8-connexe complet (`[p-1, p, p+1]`, pas `range(p-1, p+1)`), puis suivi par zone rectangulaire centrée sur la position extrapolée, de taille $2|d|+1$ (min 3), choix de la candidate la plus proche au **carré** (Q11). Toujours penser « liste plate parcourue par pas de 2 ».
- **Triangularisation et changement de repère (Q13–Q15)** : profondeur $z = ef/d$ avec la disparité $d = x_1 - x_2$ ; passage au repère global par $U_g = T_1 + R_1 U_1$ (`R1 = Ry1.dot(Rx1)`, produits `numpy.dot`) ; assemblage = boucle de `pos_glo`.
- **Impact et décision (Q16–Q17)** : bande $[R, R+\varepsilon]$ sur la cote verticale, sinon moyenne au voisinage du rebond (minimum local de $y$) ; IN si l'impact est dans $[0,L] \times [0,l]$, **ligne comprise** (inégalités larges).
- **Visualisation (Q18)** : `gca(projection='3d').plot(x, y, z)` + labels/titre (annexe).
- **SQL (Q19–Q22)** : clé primaire (unicité, non-nullité, index, clé étrangère) ; `WHERE ... OR ...` (Q20), `MAX` + `WHERE` (Q21), `JOIN ... ON` (Q22).

**Pré-requis à revoir** : tableaux `list` et numpy (`zeros`, `arange`, `array`, `dot`, `shape`), listes en compréhension et slicing de chaînes, complexité en $O(\cdot)$, mémoires vive/masse, traitement d'image élémentaire (différence, seuillage, voisinage), géométrie des rotations (matrices, changement de base), bases de données relationnelles (clé primaire/étrangère, jointure, agrégats).

**Questions classiques transposables à d'autres sujets** : Q2 (Euler explicite sur un système physique), Q4–Q5 (taille mémoire et ordres de grandeur), Q7–Q9 (différence d'images, seuillage, voisinage — `range` piège), Q11 (suivi par fenêtre de recherche, listes plates, min/max interdits), Q13–Q14 (stéréo et changement de repère `dot`), Q16–Q17 (détection d'événement sur une trajectoire + test d'appartenance à un rectangle), Q20–Q22 (SQL : `OR`, `MAX`, `JOIN`).

**Limites** : les figures 1 à 7 sont des images non OCRisées ; aucune question n'en dépend de manière bloquante (schémas de Q9 tracés en blocs texte, figure 5 décrite textuellement en Q11), et aucune valeur de figure n'a été inventée.
