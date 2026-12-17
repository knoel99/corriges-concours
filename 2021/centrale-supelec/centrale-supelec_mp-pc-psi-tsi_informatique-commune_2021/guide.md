# Centrale-Supélec MP-PC-PSI-TSI — Informatique commune 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fce6949686b3f24cb0607afa8d33f6a6601e1141#diff-64fe4192841afbaa18b30374d7d8b69a4889b01d3dfed4cee2c49998677c3694) |

## Présentation du sujet

Pour dessiner une sphère, il ne suffit pas de savoir qu’un rayon la coupe. Il faut déterminer si une autre sphère est devant elle, quelles sources éclairent le point vu et, si la surface est réfléchissante, ce qu’on y voit par réflexion. Les 30 questions construisent ces décisions dans cet ordre.

| Partie | Questions | Ce qu’on construit |
|---|---|---|
| I — Géométrie | Q1–Q8 | Des opérations sur trois coordonnées, puis l’intersection rayon-sphère |
| II — Optique | Q9–Q13 | Un test d’ombre, une couleur diffusée et une direction réfléchie |
| III — Enregistrement des scènes | Q14–Q17 | Des requêtes de sélection, de comptage et de mise en relation |
| IV — Lancer de rayons | Q18–Q24 | Une image de pixels et une évaluation du coût de calcul |
| V — Améliorations | Q25–Q30 | Des trajets à plusieurs impacts et un précalcul des occultants possibles |

**Organisation possible des 3 heures.** Consacrer une heure aux deux premières parties, 20 minutes au SQL, 45 minutes à la partie IV et 45 minutes à la partie V laisse 10 minutes de relecture. Les premières fonctions et les requêtes Q14–Q16 sont abordables. La difficulté se concentre sur les changements de sens des rayons et sur les conditions d’arrêt. Si une fonction résiste, noter son contrat : on peut l’utiliser dans la suite sans en réécrire l’algorithme.

Les codes supposent disponibles `math`, `numpy as np` et les variables globales du sujet. Pour travailler le guidé, essayer chaque question avant de lire son indication ; pour les questions de code, vérifier aussi **le type du résultat**.

## Partie I — Géométrie

Les points et les vecteurs ont la même représentation en mémoire, mais pas le même rôle. Une direction unitaire a un intérêt précis : avancer de $t$ fois cette direction fait parcourir la distance $t$, pour $t\geq 0$.

### Q1
> [!INDICATION]
> Quel déplacement faut-il appliquer au point de départ pour obtenir le point d’arrivée ?

#### Solution

La relation $A+\overrightarrow{AB}=B$ fixe le sens de la soustraction. Sur des tableaux NumPy, elle s’effectue coordonnée par coordonnée.

```python
def vec(A, B):
    return B - A
```

### Q2
> [!INDICATION]
> Le résultat demandé a-t-il encore trois composantes ? Chercher dans l’annexe une opération adaptée à deux tableaux à une dimension.

#### Solution

Dans le repère orthonormé, le produit scalaire est la somme des produits des coordonnées de même rang. C’est l’opération `np.inner` pour les deux tableaux considérés.

```python
def ps(v1, v2):
    return float(np.inner(v1, v2))
```

> [!PIEGE]
> `v1 * v2` seul est un tableau, pas un scalaire. Ce produit terme à terme servira pour les couleurs ; ici il faudrait encore en sommer les composantes.

### Q3
> [!INDICATION]
> Relier le carré de la longueur à l’opération déjà écrite en Q2.

#### Solution

Le carré de la norme euclidienne de $v$ est $v\cdot v$. La norme est sa racine carrée positive ou nulle.

```python
def norme(v):
    return math.sqrt(ps(v, v))
```

### Q4
> [!INDICATION]
> Chercher un changement de longueur qui n’altère ni la direction ni le sens du vecteur.

#### Solution

Multiplier par l’inverse de la norme conserve le sens, puisque ce facteur est positif, et donne une norme égale à un.

```python
def unitaire(v):
    return v / norme(v)
```

La précondition « vecteur non nul » est indispensable. On la retrouvera à chaque construction d’une direction à partir de deux points.

### Q5
> [!INDICATION]
> Pour chaque fonction, regarder son résultat : s’agit-il d’un emplacement, d’une direction ou d’un couple contenant les deux ?

#### Solution

Dans `pt`, le couple `r` est décomposé en une origine $S$ et une direction unitaire $\vec u$. Le résultat est le **point** $S+t\vec u$. Le test initial interdit de se placer derrière l’origine ; $t$ est la distance parcourue.

`dir(A, B)` normalise le déplacement $\overrightarrow{AB}$ : le résultat est un **vecteur unitaire**, pas un point. Il faut $A\ne B$.

`ra(A, B)` associe l’origine $A$ à cette direction : le résultat représente la **demi-droite** issue de $A$ passant par $B$. Elle ne s’arrête pas en $B$.

> [!METHODE]
> Pour tester le sens des arguments, imaginer que l’on part de `A` sur `ra(A, B)`. À la distance `norme(vec(A, B))`, on doit arriver en `B`.

### Q6
> [!INDICATION]
> Parmi les deux informations qui définissent une sphère en Python, laquelle est donnée directement et laquelle doit être calculée ?

#### Solution

Le centre est $A$. Puisque $B$ est sur la surface, le rayon vaut la longueur de $\overrightarrow{AB}$, et non son vecteur ni son carré.

```python
def sp(A, B):
    return A, norme(vec(A, B))
```

Les deux points doivent être distincts pour correspondre à la définition d’une sphère de rayon strictement positif.

### Q7
> [!INDICATION]
> Décrire un point quelconque de la droite avec un seul paramètre réel. Quelle condition doit satisfaire ce point pour être aussi sur la sphère ?

> [!INDICATION]
> Avant de développer un carré de norme, repérer dans le paramétrage le vecteur dont la norme vaut un.

#### Solution

On prend $\vec u$ unitaire. Le paramétrage $M=A+t\vec u$ parcourt la droite entière quand $t$ parcourt $\mathbb R$. Par la relation de Chasles,

$$\overrightarrow{CM}=\overrightarrow{CA}+t\vec u.$$

La sphère est la **surface** d’équation $\|\overrightarrow{CM}\|^2=r^2$. Or le développement du produit scalaire avec lui-même donne

$$\|\overrightarrow{CA}+t\vec u\|^2=\|\overrightarrow{CA}\|^2+2t\bigl(\vec u\cdot\overrightarrow{CA}\bigr)+t^2.$$

Appartenir à la fois à la droite et à la sphère équivaut donc à

$$\boxed{t^2+2t\bigl(\vec u\cdot\overrightarrow{CA}\bigr)+\|\overrightarrow{CA}\|^2-r^2=0.}$$

Deux racines distinctes repèrent un point d’entrée et un point de sortie ; une racine double repère un point de tangence. Sans racine réelle, il n’existe pas de point commun. C’est bien une équivalence, car chaque valeur réelle de $t$ repère un unique point de la droite et chaque point de la droite a un tel paramètre.

> [!PIEGE]
> Être « directeur » ne suffit pas à faire disparaître le coefficient de $t^2$. Si l’on choisit un directeur quelconque, ce coefficient vaut $\|\vec u\|^2$. L’équation du sujet utilise le directeur normalisé.

### Q8
> [!INDICATION]
> Séparer deux décisions : la droite support touche-t-elle la sphère ? Si oui, les points trouvés sont-ils dans le sens du rayon ?

> [!INDICATION]
> Ordonner les solutions avant de les tester, pour ne pas renvoyer le point de sortie à la place du point d’entrée.

#### Solution

On écrit le trinôme sous la forme $t^2+2bt+c$. Son discriminant réduit est $d=b^2-c$. Si $d$ est négatif, il n’y a rien à renvoyer. Sinon, les racines sont $-b-\sqrt d$ et $-b+\sqrt d$, déjà rangées dans l’ordre croissant. On retient la première qui appartient à la demi-droite.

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

**Vérifications.** Deux racines négatives signifient que toute l’intersection est derrière le rayon. Une racine double positive est un impact valable. Enfin, la demi-droite contient son origine. On compte donc le contact à distance nulle en Q8. L’auxiliaire permet aussi de chercher le premier contact strictement après l’origine. Il examine les deux racines, ce qui lui permet de retenir la seconde si la première est nulle.

## Partie II — Optique

Un obstacle entre une source et un point crée une ombre. Mais, même sans obstacle, la source n’éclaire pas le point si elle est du mauvais côté de son plan tangent. L’ordre de ces deux tests évite des calculs inutiles.

### II.A — Visibilité

### Q9
> [!INDICATION]
> Se placer en $P$ et chercher une normale au plan tangent qui indique sans ambiguïté le côté extérieur.

#### Solution

Le rayon géométrique allant du centre $C$ au point $P$ est perpendiculaire à la surface et dirigé vers l’extérieur. La composante de $\overrightarrow{PS}$ suivant cette normale est donc positive pour une source au-dessus de l’horizon. La condition est

$$\boxed{\overrightarrow{CP}\cdot\overrightarrow{PS}>0.}$$

Un produit nul signifie « sur l’horizon » : on retient ici le sens strict d’« au-dessus ». À cette incidence rasante, la diffusion de Lambert est de toute façon nulle.

### Q10
> [!INDICATION]
> La décision changerait-elle si on multipliait les deux vecteurs du test par des facteurs strictement positifs ?

#### Solution

Seul le signe du produit de Q9 compte. On construit donc les deux déplacements sans les normaliser.

```python
def au_dessus(s, P, src):
    C, _ = s
    return ps(vec(C, P), vec(P, src)) > 0.0
```

Le rayon numérique de la sphère ne sert pas : c’est la direction centre-point qui détermine le plan tangent.

### Q11
> [!INDICATION]
> Distinguer la sphère à laquelle appartient $P$ des sphères qui peuvent lui faire de l’ombre.

> [!INDICATION]
> Un rayon est infini alors que le trajet de la source au point est fini. Quelle information supplémentaire renvoyée par Q8 permet de faire la différence ?

#### Solution

Si la source n’est pas au-dessus de l’horizon, la réponse est immédiatement fausse. Sinon, on se place en `src` et on vise `P`. Une autre sphère masque la source si sa surface coupe le segment ouvert entre `src` et `P`. On demande donc à l’auxiliaire de Q8 le premier contact à distance strictement positive et on vérifie qu’il précède $P$. Si la source est à l’intérieur d’une autre sphère, le trinôme a encore une racine positive, celle du point de sortie.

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

> [!METHODE]
> Un seul obstacle suffit pour répondre `False`. En revanche, après le test d’une seule sphère non occultante, on ne peut pas encore répondre `True` : cette sortie doit se trouver **après** la boucle.

### II.B — Diffusion

### Q12
> [!INDICATION]
> À incidence normale, la lumière arrive droit sur le point et le facteur de Lambert doit être maximal. Quel est alors le sens du vecteur du rayon par rapport à la normale extérieure ?

#### Solution

La direction incidente $\vec u$ est orientée de la source vers $P$. C’est donc $-\vec u$ qui, placé en $P$, pointe vers la source. Comme les directions sont unitaires, le cosinus recherché est $(-\vec u)\cdot\vec N$. La source est supposée visible : ce facteur n’est pas négatif.

```python
def couleur_diffusée(r, Cs, N, kd):
    _, u = r
    return (-ps(u, N)) * (kd * Cs)
```

À incidence normale, on obtient `kd * Cs`. À incidence rasante, on obtient le noir. Ces deux cas vérifient le signe sans faire appel à un calcul d’angle.

> [!PIEGE]
> Les deux produits n’ont pas le même sens. Les directions donnent **un nombre** par produit scalaire ; les coefficients et la couleur donnent **trois composantes** par produit terme à terme.

### II.C — Réflexion

### Q13
> [!INDICATION]
> Décomposer la direction incidente en une composante dans le plan tangent et une composante perpendiculaire à ce plan.

> [!INDICATION]
> Examiner ces deux composantes sur l’image d’un vecteur par la symétrie miroir du plan tangent.

#### Solution

La composante normale de la direction incidente est $\vec u_n=(\vec u\cdot\vec N)\vec N$. La composante tangentielle est $\vec u-\vec u_n$. Après réflexion, la première devient $-\vec u_n$ et la seconde est conservée. Ainsi,

$$\boxed{\vec w=\vec u-2(\vec u\cdot\vec N)\vec N.}$$

La norme ne change pas, puisque les deux composantes sont orthogonales et que l’on ne change que le signe de l’une d’elles. On isole le calcul pour pouvoir l’appliquer plus tard à une direction incidente déjà connue.

```python
def miroir(s, P, u):
    normale = dir(s[0], P)
    return P, u - 2.0 * ps(u, normale) * normale

def rayon_réfléchi(s, P, src):
    return miroir(s, P, dir(src, P))
```

Le résultat comprend **l’origine $P$** du nouveau rayon. Comme contrôle, une arrivée suivant $-\vec N$ doit donner un départ suivant $+\vec N$.

## Partie III — Enregistrement des scènes

`Objet` et `Source` décrivent des présences **dans une scène**. `Sphere` et `Ponctuelle` décrivent des propriétés des entités ainsi placées. Pour choisir les jointures, on peut partir de la colonne demandée et chercher la table qui la porte.

### Q14
> [!INDICATION]
> Repérer laquelle des deux dates de la scène intervient. L’annexe fournit une opération sur les différentes parties d’un horodatage.

#### Solution

On sélectionne les scènes dont l’année de **création** est 2021 et on projette sur le nom.

```sql
SELECT sc_nom
FROM Scene
WHERE EXTRACT(YEAR FROM sc_creation) = 2021;
```

La date de dernière modification ne permettrait pas de répondre : une scène créée auparavant a pu être modifiée en 2021.

### Q15
> [!INDICATION]
> Tester mentalement la requête sur une scène sans aucune ligne correspondante dans `Source`. Doit-elle apparaître dans le résultat ?

> [!INDICATION]
> Compter les sources par scène dans `Source`. Quelle opération ensembliste permet de retrouver les scènes qui manquent à ce résultat ?

#### Solution

Les deux premières sélections associent zéro à chaque identifiant de scène. Leur différence conserve les scènes absentes de `Source`. On ajoute ensuite par union les comptes positifs obtenus en regroupant les lignes de `Source` par scène.

```sql
SELECT sc_id, 0 AS nb_sources FROM Scene
EXCEPT
SELECT sc_id, 0 FROM Source
UNION
SELECT sc_id, COUNT(*) FROM Source GROUP BY sc_id;
```

> [!PIEGE]
> Un regroupement de la seule table `Source` omet les scènes sans source. Il faut les réintégrer avec un compte de zéro.

### Q16
> [!INDICATION]
> Localiser séparément le nom de la scène, la position d’une sphère dans cette scène et le rayon propre à la sphère.

#### Solution

Le nom sélectionne une ligne de `Scene`. Son identifiant conduit aux lignes de placement dans `Objet`, qui fournissent les coordonnées. L’identifiant d’objet conduit à `Sphere`, qui fournit le rayon.

```sql
SELECT sp.sp_id, ob.ob_x, ob.ob_y, ob.ob_z, sp.sp_rayon
FROM Scene AS sc
JOIN Objet AS ob ON ob.sc_id = sc.sc_id
JOIN Sphere AS sp ON sp.sp_id = ob.ob_id
WHERE sc.sc_nom = 'woodbox';
```

L’identifiant de sphère et l’identifiant d’objet sont égaux sur chaque ligne retenue par la seconde jointure.

### Q17
> [!INDICATION]
> Combien de rôles différents une ligne de la table `Objet` peut-elle jouer dans un appel à `OCCULTE` ?

> [!INDICATION]
> Former les combinaisons dans une même scène avant d’appliquer le prédicat. Une paire récepteur-occultant peut-elle être traitée comme une paire non ordonnée ?

#### Solution

`rec` représente le récepteur, `occ` l’occultant potentiel et `lum` une source. Les trois sont rattachés au même `sc_id`. On exclut l’identité des deux objets et on conserve seulement les triplets pour lesquels la fonction booléenne vaut vrai.

```sql
SELECT rec.ob_id AS objr_id, lum.so_id, occ.ob_id AS objo_id
FROM Scene AS sc
JOIN Objet AS rec ON rec.sc_id = sc.sc_id
JOIN Source AS lum ON lum.sc_id = sc.sc_id
JOIN Objet AS occ ON occ.sc_id = sc.sc_id AND occ.ob_id <> rec.ob_id
WHERE sc.sc_nom = 'woodbox'
  AND OCCULTE(sc.sc_id, rec.ob_id, lum.so_id, occ.ob_id);
```

> [!METHODE]
> Pour une autojointure, choisir des alias qui nomment les rôles. Le test est `<>` et non `<` : si un petit objet fait de l’ombre à un grand, cela ne dépend pas de l’ordre numérique de leurs identifiants.

## Partie IV — Lancer de rayons

La construction va désormais de l’œil vers l’écran, puis vers les objets. Le premier objet rencontré fixe la surface vue. Une fois cette surface identifiée, le calcul de sa diffusion utilise toujours des rayons lumineux **incidents depuis les sources**.

### IV.A — Écran

### Q18
> [!INDICATION]
> Placer d’abord les bords du carré par rapport à son centre $O$. Identifier ensuite l’indice qui varie lorsqu’on se déplace horizontalement.

> [!INDICATION]
> Pour l’indice zéro, cherche-t-on la coordonnée du bord de l’écran ou celle du milieu de la première case ?

#### Solution

Le pas d’un pixel est $h=\delta/N$. À gauche, on part du bord d’abscisse $-\delta/2$ et on avance de $j$ cases et demie case supplémentaire. En haut, on part de l’ordonnée $\delta/2$ et on **descend** de $i$ cases et demie case supplémentaire. L’écran est dans le plan $z=0$.

```python
def grille(i, j):
    pas = Delta / N
    x = -Delta / 2 + (j + 0.5) * pas
    y = Delta / 2 - (i + 0.5) * pas
    return np.array([x, y, 0.0])
```

**Contrôle de symétrie.** Les pixels `(0, 0)` et `(N-1, N-1)` doivent avoir des coordonnées opposées. Comme $N$ est pair, l’origine est au contact de quatre cases et non au centre d’une case.

### Q19
> [!INDICATION]
> Parmi les fonctions de Q5, laquelle construit l’objet attendu à partir de deux points ? Repérer celui qui doit rester l’origine.

#### Solution

L’œil est l’origine du rayon et le centre du pixel un point de passage. La normalisation est assurée par `ra`.

```python
def rayon_écran(omega, i, j):
    return ra(omega, grille(i, j))
```

En intervertissant les arguments, le rayon partirait de l’écran et se dirigerait vers l’œil, donc à l’opposé de la scène.

### IV.B — Couleur d’un pixel

### Q20
> [!INDICATION]
> Les sphères ne sont pas rangées par distance à l’œil. Quelle donnée de Q8 permet de comparer deux impacts sur le même rayon ?

> [!INDICATION]
> Maintenir le meilleur candidat du préfixe déjà parcouru. Prévoir une représentation valable tant qu’il n’y a aucun candidat.

#### Solution

On minimise la distance renvoyée par l’auxiliaire de Q8. Après chaque tour, `meilleur` vaut `None` si aucune sphère examinée n’a été touchée ; sinon c’est le point et l’indice de l’impact le plus proche, de distance `tmin`. Lorsqu’un indice à ignorer est fourni en Q25, le rayon provient d’un rebond. Le prochain impact doit alors se trouver strictement après son origine.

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

> [!PIEGE]
> `intersection` renvoie un **point et une distance** ; `interception` doit renvoyer un **point et un indice**. Renvoyer directement `hit` transmettrait à la suite du programme une distance là où elle attend un indice de liste.

### Q21
> [!INDICATION]
> Distinguer les grandeurs attachées à l’objet, communes à tous les termes de la somme, de celles qui changent quand on passe à la source suivante.

> [!INDICATION]
> Vérifier le contrat de Q12 : pour cette fonction, de quel côté se trouve l’origine du rayon incident ?

#### Solution

La normale et les coefficients `KdObj[j]` sont ceux de la sphère réceptrice. Pour chaque source visible, on construit le rayon **source vers point** et on applique la loi de Lambert avec la couleur de cette source.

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

Si aucune source n’éclaire le point, aucune addition n’a lieu et on renvoie `noir`. L’hypothèse d’absence de saturation dispense de modifier les composantes de la somme.

> [!PIEGE]
> Avec `total = noir` au départ, l’addition en place `total += ...` modifierait le tableau global. L’expression `total + ...` crée un nouveau tableau à chaque addition.

### IV.C — Constitution de l’image

### Q22
> [!INDICATION]
> Décrire la chaîne de calcul d’un seul pixel avant de l’insérer dans les boucles. À quel moment le choix entre fond et couleur de surface devient-il possible ?

#### Solution

Le tableau possède deux indices spatiaux et un dernier axe de longueur trois. Pour chaque paire d’indices, on lance le rayon correspondant et on remplit le triplet RVB en une affectation.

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

`np.empty` convient : dans les deux branches, le pixel reçoit une valeur. Une scène vide fournit une image uniformément de couleur `fond`, qui n’est pas nécessairement noire.

### IV.D — Complexités

### Q23
> [!INDICATION]
> Même si un pixel finit par recevoir la couleur de fond, quel travail faut-il avoir fait pour savoir que c’est la bonne décision ?

#### Solution

Un calcul vectoriel porte sur trois coordonnées et un test rayon-sphère est de coût constant. La recherche de la première interception examine les $n_o$ sphères ; elle ne peut pas s’arrêter au premier succès. Chaque pixel coûte donc au moins un parcours de cette liste et une affectation.

Si **aucun rayon primaire ne frappe la scène**, ce coût suffit : aucune source n’est examinée. Pour les $N^2$ pixels,

$$\boxed{T_{\min}=\Theta\!\left(N^2(1+n_o)\right).}$$

L’écriture usuelle pour une scène non vide est $\Theta(N^2 n_o)$. Le terme constant par pixel rend aussi compte du cas où la liste des objets est vide.

### Q24
> [!INDICATION]
> Repérer les deux façons d’éviter du travail dans `visible` : que faut-il empêcher pour que cette fonction soit coûteuse à chaque appel ?

#### Solution

Supposons que tous les pixels voient une surface. Pour chacun, après le parcours de `Objet` par `interception`, `couleur_diffusion` examine les $n_s$ sources. Si chacune est au-dessus de l’horizon et qu’aucune autre sphère ne la masque, `visible` fait jusqu’à $n_o-1$ tests d’intersection par source. Ce scénario se produit par exemple si une sphère remplit le champ, que les sources éclairent sa face vue et que les autres objets sont hors des trajets utiles.

Le coût par pixel comporte donc un parcours des objets pour le rayon primaire et un parcours des objets par source. Pour $n_o\geq 1$,

$$\boxed{T_{\max}=\Theta\!\left(N^2(1+n_o)(1+n_s)\right).}$$

Avec au moins une source, cela donne $\Theta(N^2 n_o n_s)$. Avec des objets mais sans source, il reste la recherche primaire ; sans aucun objet, le calcul coûte $\Theta(N^2)$ quel que soit le nombre de sources.

> [!METHODE]
> Ne pas multiplier automatiquement les tailles de toutes les listes. Suivre les appels : le facteur $n_s$ ne concerne que les pixels qui touchent un objet ; le second parcours des objets est **à l’intérieur** du traitement d’une source.

## Partie V — Améliorations

Il faut maintenant conserver l’ordre des impacts. Cette liste sert deux fois : on la construit en suivant un rayon depuis l’œil et on la lit en sens inverse pour transporter une couleur jusqu’à l’œil.

### V.A — Prise en compte de la réflexion

### Q25
> [!INDICATION]
> Déterminer ce qu’il faut mémoriser d’un impact pour construire le rayon suivant. Identifier les deux motifs d’arrêt du trajet.

> [!INDICATION]
> Appliquer mentalement Q8 à la sphère que le rayon vient de quitter. Quel point de cette sphère appartient encore au nouveau rayon, même s’il est dirigé vers l’extérieur ?

#### Solution

À chaque tour, on cherche la première interception, on enregistre le couple `(P, k)`, puis on réfléchit la direction en $P$. Le principe du retour inverse permet d’utiliser la même symétrie miroir pour le rayon suivi depuis l’œil.

Le point $P$ est lui-même d’abscisse zéro sur le nouveau rayon. On cherche donc le prochain impact à distance strictement positive, y compris si plusieurs sphères se touchent en $P$. On peut également ignorer l’indice `k` dans cette recherche. Cette exclusion ne retire aucun impact ultérieur sur ce segment. En effet, pour une direction sortante unitaire $\vec w$ et pour $t>0$,

$$\|\overrightarrow{CP}+t\vec w\|^2=r^2+2t\,\overrightarrow{CP}\cdot\vec w+t^2.$$

Le produit scalaire est positif ou nul, donc cette distance au carré est strictement supérieure à $r^2$.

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

> [!PIEGE]
> Ne pas exclure toutes les sphères déjà rencontrées. Un trajet peut aller d’une sphère à une deuxième puis revenir sur la première. Seule l’auto-intersection au départ du **segment courant** doit être évitée.

### Q26
> [!INDICATION]
> Dans l’équation de récurrence, la couleur en un point dépend-elle du point qui précède ou de celui qui suit dans la liste de Q25 ?

> [!INDICATION]
> Distinguer un rayon primaire qui ne voit rien et une contribution réfléchie dont le calcul s’arrête à la profondeur imposée.

#### Solution

Pour un trajet non vide, la contribution au-delà du dernier impact est **noire**. À partir de cette valeur, on parcourt la liste à l’envers. Avant de traiter `(P, k)`, `couleur` représente la couleur provenant de la suite du chemin. Après la mise à jour, elle représente la couleur en $P$.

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

Par exemple, pour deux impacts de couleurs diffuses $D_0$ et $D_1$, le dernier fournit $D_1$, puis le premier fournit $D_0+k_{r,0}D_1$, où $k_{r,0}$ est le coefficient de l’objet au **premier** impact. La diffusion locale n’est pas multipliée par ce coefficient.

À profondeur nulle, on cherche tout de même le premier impact pour en calculer la diffusion directe. Une liste vide signifie donc toujours que le rayon initial manque la scène et donne `fond`.

> [!PIEGE]
> Initialiser la remontée par `fond` au lieu de `noir` ajouterait un reflet du fond au dernier point. Ce n’est pas la condition terminale de la relation (4).

### Q27
> [!INDICATION]
> Dans Q22, isoler ce qui dépend de la géométrie de l’écran et ce qui dépend du modèle optique.

#### Solution

La discrétisation de l’écran et le rayon primaire sont inchangés. C’est `couleur_perçue` qui décide désormais de la couleur, y compris dans le cas du fond.

```python
def lancer_complet(omega, fond, rmax):
    im = np.empty((N, N, 3))
    for i in range(N):
        for j in range(N):
            r = rayon_écran(omega, i, j)
            im[i, j] = couleur_perçue(r, rmax, fond)
    return im
```

**Test de cohérence.** Pour `rmax == 0` ou `rmax == 1`, un objet vu ne fournit que sa diffusion locale. L’image doit donc être celle de `lancer`.

### Q28
> [!INDICATION]
> Compter les recherches du prochain impact et les évaluations de diffusion par pixel. Une source supplémentaire crée-t-elle une nouvelle branche de réflexions ou seulement un test d’ombre supplémentaire ?

#### Solution

Posons $R=\max(1,\texttt{rmax})$. La construction du trajet effectue au plus $R$ recherches de première interception, chacune en $O(1+n_o)$. La remontée effectue au plus $R$ calculs de diffusion, chacun en $O(1+n_s(1+n_o))$. Il y a **un seul rayon réfléchi** par impact, donc le nombre de recherches par pixel est au plus linéaire en $R$.

Pour l’image entière, on obtient la borne

$$\boxed{T_{\max}=O\!\left(N^2\bigl[1+R(1+n_o)(1+n_s)\bigr]\right).}$$

Avec au moins deux objets, chaque trajet peut atteindre la limite de $R$ impacts si les rayons rebondissent entre deux sphères. Si, à chaque impact, chaque source est au-dessus de l’horizon et le test de visibilité parcourt toute la liste, le coût atteint $\Theta(N^2 R n_o(1+n_s))$. Avec un seul objet, le rayon réfléchi s’éloigne de la sphère après le premier impact. Le pire cas coûte alors $\Theta(N^2(1+n_s))$. Sans objet, chaque pixel reçoit immédiatement le fond et le coût est $\Theta(N^2)$.

### V.B — Une optimisation

### Q29
> [!INDICATION]
> Les entiers renvoyés par SQL permettraient-ils d’accéder directement à `Objet` si les identifiants de la base n’étaient pas consécutifs ?

> [!INDICATION]
> Dessiner une case de la table résultat : quelle information choisit sa ligne, laquelle choisit sa colonne, et que doit-on ajouter dans la case ?

#### Solution

La ligne est l’**indice du récepteur**, la colonne l’**indice de la source**. La valeur à ajouter est l’**indice de l’occultant**. Les listes `IdObj` et `IdSrc` associent un identifiant à chaque indice ; rechercher la position d’un identifiant avec `.index` effectue la conversion inverse. Dans une scène, les clés des tables garantissent l’unicité des identifiants de chaque catégorie.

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

Une paire récepteur-source absente du résultat SQL garde une liste vide. Les recherches `.index` sont linéaires, mais elles sont effectuées à la construction de la table, pas pour chaque pixel.

> [!PIEGE]
> Créer la grille par répétition d’une même liste vide partagerait cette liste entre plusieurs cases. Un `append` pour une source modifierait alors les risques d’une autre source. Les compréhensions créent ici une nouvelle liste à chaque case.

### Q30
> [!INDICATION]
> La requête SQL porte sur deux objets entiers. Quelles décisions géométriques dépendent encore du point précis $P$ ?

> [!INDICATION]
> Comparer l’ordre des arguments de `visible_opt` à l’ordre des dimensions de `TableRisque`.

#### Solution

Le test de l’horizon reste nécessaire. Pour l’occultation, on peut reprendre le test de Q11, mais les seuls candidats sont ceux de `TableRisque[k][j]` : la sphère réceptrice est d’indice `k`, la source d’indice `j`.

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

La table ne supprime aucun occultant effectif puisque tout objet masquant la source en $P$ projette de l’ombre sur la sphère de $P$. Inversement, être dans la table n’établit pas qu’on projette de l’ombre **en $P$** : il faut conserver le test d’intersection et de distance. Pour une liste de $m$ candidats, le coût est $O(1+m)$, au lieu d’un parcours potentiel de tous les objets.

## Bilan

- **Droite, demi-droite, segment :** le même trinôme sert dans les trois cas. Ce sont les restrictions sur le paramètre qui distinguent intersection géométrique, impact devant l’œil et occultation avant une extrémité.
- **Sens des vecteurs :** avant un produit scalaire, préciser où chaque flèche commence et finit. Le contrôle à incidence normale détecte immédiatement une erreur de signe dans la diffusion ou la réflexion.
- **Parcours :** chercher le plus proche impose de comparer tous les candidats ; prouver l’existence d’un obstacle autorise une sortie au premier succès. Cette différence explique les complexités.
- **Réflexions :** retenir les impacts dans l’ordre géométrique, puis appliquer la récurrence dans l’ordre inverse. Ne pas confondre le fond de l’image et la valeur terminale noire.
- **Passage SQL–Python :** les identifiants relient les tables, les indices adressent les listes. Une table de candidats accélère une décision locale sans se substituer à elle.
