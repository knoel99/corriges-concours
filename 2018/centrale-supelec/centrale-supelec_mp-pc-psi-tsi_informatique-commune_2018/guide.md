# Centrale-Supélec MP-PC-PSI-TSI — Informatique commune 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve d'**informatique commune** du concours Centrale-Supélec, session 2018, filières MP, PC, PSI et TSI (durée 3 h, calculatrices autorisées). Langages autorisés : **Python** et **SQL**. Le sujet, « Simulation de la cinétique d'un gaz parfait », fait construire pas à pas une **simulation à événements** d'un gaz parfait monoatomique confiné dans un récipient à 1, 2 ou 3 dimensions. Chaque particule est représentée par une liste `[position, vitesse]` de deux `np.ndarray` de même dimension que l'espace ; un **événement** (choc ou rebond) est une liste de 5 éléments `[validité, durée, indice 1, indice 2 ou None, dimension ou None]`.

**Découpage et notions mobilisées** — cinq parties, **36 questions** :

- **Partie I — Initialisation (Q1–Q13)** : listes et `np.ndarray`, placement aléatoire par rejets, complexité, particules virtuelles et tri, statistiques d'ordre (histogrammes), généralisation en dimension $D$ ;
- **Partie II — Mouvement (Q14–Q19)** : mouvement rectiligne uniforme, choc élastique en 1D (conservation de la quantité de mouvement et de l'énergie), fonctions `vol`, `rebond`, `choc` ;
- **Partie III — Inventaire des événements (Q20–Q27)** : temps de rencontre (équation du second degré), insertion dans une liste ordonnée, complexité, tas (`heapq`) ;
- **Partie IV — Simulation (Q28–Q33)** : algorithme à événements, gestion des doublons par drapeau de validité, précision des flottants et représentation des temps ;
- **Partie V — Exploitation (Q34–Q36)** : SQL — agrégats, `GROUP BY`, jointure, somme pondérée.

**Difficulté et gestion du temps** : 3 h pour 36 questions, soit 5 minutes par question en moyenne ; la plupart sont des questions de code courtes (Q1–Q7, Q17–Q24, Q29–Q31) qui rapportent vite. Les questions à ne pas manquer : Q10 (algorithme astucieux), Q12 (allure d'histogrammes), Q15–Q16 (choc), Q21 (équation de rencontre), Q26–Q27 (complexité et tas), Q31 (boucle principale), Q34–Q36 (SQL). Les pièges : la boucle infinie de Q7, le double comptage de Q25, la précision de Q33.

**Limite de la source** : extraction textuelle sans les images des figures 1 à 4. La figure 1 est redonnée en code dans l'énoncé, les figures 2 et 3 sont décrites par le texte (Q7 fournit les abscisses 1, 2,5 et 4) et la figure 4 (schéma de la base) est entièrement décrite en liste : tout est déductible du texte seul.

## Partie I — Initialisation

Cette partie fait d'abord lire et comprendre une fonction de placement par rejets (`placement1D`, Q1–Q9), puis propose une construction « rapide » par particules virtuelles (Q10–Q11), en vérifie le caractère uniforme par des histogrammes (Q12), et généralise en dimension quelconque (Q13). **Rappels de cours** : `np.random.rand(1)` renvoie un tableau à un élément uniforme sur $[0,1[$ ; deux sphères de rayon $R$ ne se chevauchent pas si et seulement si la distance de leurs centres est $\geq 2R$ ; complexité d'un parcours de liste : $O(\text{taille})$.

### Q1
> [!INDICATION]
> Que renvoie exactement `np.random.rand(1)` (type, taille, loi) ? Que devient cette valeur après multiplication par `L` ?

#### Solution
`np.random.rand(1)` renvoie un tableau `np.ndarray` à **un élément**, tiré selon la loi uniforme sur $[0,1[$. Multiplié par $L$, ce scalaire donne un tableau à un élément : $p$ contient **l'abscisse candidate du centre d'une nouvelle particule, tirée uniformément dans $[0,L[$**.

### Q2
> [!INDICATION]
> Dans `possible(c)`, `c` n'est pas une particule placée : quel objet représente-t-il ?

#### Solution
`c` est la **position candidate du centre d'une particule** (tableau à une composante) que l'on envisage de placer ; `possible` renvoie `True` si ce placement est valide.

### Q3
> [!INDICATION]
> Une sphère de rayon $R$ centrée en $c$ sort du segment $[0,L]$ dès que son centre est à quelle distance d'une paroi ?

#### Solution
La ligne 3 rejette le candidat si $c[0] < R$ ou $c[0] > L-R$ : si le centre est à moins de $R$ d'une paroi, la sphère **déborde du segment**.

### Q4
> [!INDICATION]
> Deux sphères de rayon $R$ se chevauchent dès que la distance de leurs centres est inférieure à quelle valeur ?

#### Solution
Les lignes 4–5 parcourent les particules déjà placées (`res`) et rejettent si $\lvert c[0]-p[0]\rvert < 2R$ : le candidat **chevaucherait** une particule existante (distance des centres $< 2R$, somme des rayons).

### Q5
> [!INDICATION]
> Résumer en une phrase les deux tests effectués (lignes 3 puis 4–5).

#### Solution
`possible(c)` renvoie `True` si et seulement si une particule de rayon $R$ centrée en `c` serait **entièrement dans le segment et sans chevauchement** avec les particules déjà placées.

### Q6
> [!INDICATION]
> Puisque la ligne 3 impose $c[0]\in[R, L-R]$, pourquoi ne pas tirer directement dans cet intervalle ? Comment obtenir un uniforme sur $[R, L-R]$ à partir d'un uniforme sur $[0,1[$ ?

#### Solution
Un affine transforme une uniforme : si $u$ est uniforme sur $[0,1[$, alors $R + (L-2R)u$ est uniforme sur $[R, L-R]$. Nouvelle ligne 9 :

```python
p = R + (L - 2*R) * np.random.rand(1)
```

qui évite **tous les rejets de paroi** (les rejets de chevauchement restent possibles).

> [!METHODE]
> Pour tirer uniformément dans $[a,b[$ à partir de `np.random.rand` (uniforme sur $[0,1[$) : `a + (b-a)*np.random.rand(...)`.

### Q7
> [!INDICATION]
> Avec $R=0{,}5$, quelles sont les contraintes sur la 4e abscisse (parois, puis distance $\geq 2R=1$ aux centres 1, 2,5 et 4) ?

> [!INDICATION]
> Les intervalles interdits par les trois particules placées sont $]0,2[$, $]1{,}5,3{,}5[$, $]3,5[$ : que vaut leur union ? Recouvre-t-elle tout $[0{,}5\,;\,4{,}5]$ ?

#### Solution
Le candidat doit vérifier $c\in[0{,}5\,;\,4{,}5]$ et $\lvert c-1\rvert\geq1$, $\lvert c-2{,}5\rvert\geq1$, $\lvert c-4\rvert\geq1$. Les intervalles interdits $]0,2[\cup]1{,}5,3{,}5[\cup]3,5[ = \,]0,5[$ recouvrent tout $[0{,}5\,;\,4{,}5]$ : **chaque tirage est rejeté**, la boucle `while len(res) < N` ne termine jamais. Déroulement : tirages infinis dans $[0,5[$, tous rejetés par `possible` ; `placement1D(4, 0.5, 5)` **ne renvoie jamais** (alors que $N_{max}=\lfloor 5/1\rfloor=5$ : un placement de 4 particules existe, mais pas avec ces trois premières positions).

> [!PIEGE]
> Ne pas conclure « 4 particules tiennent dans $[0,5]$ donc la boucle termine » : l'algorithme glouton peut se bloquer (d'où la reprise à zéro de Q9).

### Q8
> [!INDICATION]
> Quand $N\ll N_{max}$, quelle est la probabilité de rejet d'un tirage ? Combien de tirages faut-il en espérance ? Et combien coûte chaque appel à `possible` (parcours de `res`) ?

#### Solution
Les rejets sont rares : il faut environ $N$ tirages acceptés. Chaque `possible` parcourt `res` (taille $\leq N$) : $O(N)$ par tirage. Total **en espérance : $O(N^2)$**.

### Q9
> [!INDICATION]
> « Recommencer à zéro dès qu'une particule est rejetée » : que faut-il remettre à zéro dans le corps de la boucle, et où placer cette réinitialisation (branche `else` du `if`) ?

#### Solution
Lignes 7–11 réécrites :

```python
res = []
while len(res) < N:
    p = L * np.random.rand(1)
    if possible(p):
        res.append(p)
    else:
        res = []          # rejet : on recommence le placement à zéro
return res
```

### Q10
> [!INDICATION]
> Quel est l'espace libre $\ell$ laissé par $N$ sphères de diamètre $2R$ dans $[0,L]$ ? Après avoir tiré $N$ virtuelles uniformes dans $[0,\ell[$ et les avoir triées, de combien faut-il décaler la $i$-e pour obtenir une sphère valide (penser au rayon $R$ contre la paroi de gauche, puis aux diamètres des particules déjà placées) ?

> [!INDICATION]
> Vérifier que le résultat est dans $[R, L-R]$ et que deux centres consécutifs sont à distance $\geq 2R$. Pourquoi le tri est-il indispensable ?

#### Solution
Avec $\ell = L-2NR$, on tire $v = \ell\times\texttt{np.random.rand(N)}$, on trie, et le centre de la $i$-e particule réelle est $x_i = R + v_i + 2R\,i$ :

```python
def placement1Drapide(N:int, R:float, L:float) -> [np.ndarray]:
    l = L - 2*N*R                    # espace laissé libre par les N particules
    v = l * np.random.rand(N)        # N particules virtuelles dans [0, l[
    v.sort()                         # tri croissant
    res = []
    for i in range(N):
        res.append(np.array([R + v[i] + 2*R*i]))
    return res
```

Vérifications : $x_i \in [R, L-R]$ car $v_i < \ell$ ; et $x_{i+1}-x_i = (v_{i+1}-v_i) + 2R \geq 2R$ car le tri assure $v_{i+1}\geq v_i$. Sans le tri, deux virtuelles proches produiraient deux centers à moins de $2R$. (Si $2NR > L$, aucun placement n'existe ; si $2NR=L$, $\ell=0$ et les particules sont tassées.)

> [!METHODE]
> « Particules virtuelles + tri + décalages cumulés » est la construction standard d'un placement uniforme de bâtonnets (hard rods) : les écarts entre particules et parois deviennent uniformes sur le simplexe.

### Q11
> [!INDICATION]
> Quelles sont les trois étapes de `placement1Drapide` et leurs coûts ? Lequel domine ? L'algorithme termine-t-il toujours ?

#### Solution
Tirage $O(N)$, tri $O(N\log N)$, construction $O(N)$ : complexité **$O(N\log N)$**, dominée par le tri. Commentaire : l'algorithme **termine toujours** dès que $2NR\leq L$, alors que `placement1D` coûte $O(N^2)$ en espérance et peut boucler indéfiniment (Q7).

### Q12
> [!INDICATION]
> Exprimer les centres réels $x_i$ en fonction des statistiques d'ordre $v_{(i)}$ des virtuelles. Pour $N=1$, quelle est la loi de $x$ ?

> [!INDICATION]
> Pour $N=2$ ($\ell=6$), calculer les marginales de $x_1 = 1+v_{(1)}$ et $x_2 = 3+v_{(2)}$ (densité conjointe des statistiques d'ordre : $2/\ell^2$ sur le triangle $0\leq a\leq b\leq \ell$), puis les sommer (histogramme poolé). Pour $N=5$, que vaut $\ell$ ?

#### Solution
Avec $\ell = L-2NR$ et $x_i = R + v_{(i)} + 2R(i-1)$, pour $R=1$, $L=10$ :

- **$N=1$** : $\ell=8$, $x=1+v$ uniforme sur $[1,9[$ :

$$h(x) = \text{constante sur } [1,9]$$

nulle ailleurs : **rectangle** plat sur $[1,9]$.

- **$N=2$** : $\ell=6$, densité conjointe de $(v_{(1)},v_{(2)})$ égale à $2/36=1/18$ sur $0\leq a\leq b\leq6$, d'où $f_{x_1}(x)=\frac{7-x}{18}$ sur $[1,7]$ et $f_{x_2}(x)=\frac{x-3}{18}$ sur $[3,9]$. L'histogramme poolé $h=f_{x_1}+f_{x_2}$ vaut, sur $[1,3]$ :

$$h(x) = \frac{7-x}{18}$$

sur $[3,7]$ :

$$h(x) = \frac{2}{9}$$

sur $[7,9]$ :

$$h(x) = \frac{x-3}{18}$$

et $0$ hors de $[1,9]$ : **trapèze**, plat sur $[3,7]$ avec rampes linéaires sur $[1,3]$ et $[7,9]$ (bords plus hauts que le plateau, proches des parois).

- **$N=5$** : $\ell = 10-10 = 0$, donc $v_i=0$ pour tout $i$ et $x_i = 1+2(i-1)$, soit exactement $1,3,5,7,9$ : **cinq pics de même hauteur** à ces abscisses, nul ailleurs ($N=N_{max}=5$, configuration tassée unique).

Justification : les écarts $g_0=x_1-R$, $g_i=x_{i+1}-x_i-2R$, $g_N=L-R-x_N$ suivent une loi de Dirichlet$(1,\dots,1)$ sur le simplexe $\sum g_i=\ell$ (chaque placement valide équiprobable) ; les marginales des $x_i$ sont des lois bêta de sommes partielles de gaps.

> [!PIEGE]
> L'histogramme poolé n'est **pas** plat pour $N=2$ : seuls les centres loin des parois sont uniformes ; près des parois, la densité est plus forte (jusqu'à $1/3$ contre $2/9$ au bord).

### Q13
> [!INDICATION]
> Quelles généralisations de `placement1D` faut-il faire passer en dimension $D$ : test des parois (composante par composante), test de chevauchement (quelle distance ?), tirage (Q6), reprise à zéro (Q9) ?

#### Solution
Test des parois sur chaque composante $c[k]\in[R,L-R]$ ; chevauchement si la **distance euclidienne** $\lVert c-p\rVert < 2R$ ; tirage dans $[R,L-R]^D$ ; reprise à zéro sur rejet :

```python
def placement(D:int, N:int, R:float, L:float) -> [np.ndarray]:
    def possible(c:np.ndarray) -> bool:
        for k in range(D):
            if c[k] < R or c[k] > L - R:
                return False
        for p in res:
            if np.sqrt(np.sum((c - p)**2)) < 2*R:
                return False
        return True

    res = []
    while len(res) < N:
        p = R + (L - 2*R) * np.random.rand(D)   # Q6 : tirage dans [R, L-R]
        if possible(p):
            res.append(p)
        else:
            res = []                            # Q9 : on recommence à zéro
    return res
```

#### Compléments de cours — Partie I (placement aléatoire, complexité, statistiques)

**Placement par rejets.** Tirer un candidat dans le domaine admissible puis tester sa validité ; si la probabilité de rejet est faible, le nombre de tirages est environ le nombre de particules. Le test de chevauchement contre les $k$ particules déjà placées coûte $O(k)$ : d'où $O(N^2)$ au total. **Piège** : si le domaine admissible restant est vide, la boucle ne termine pas (Q7) ; remède simple : reprendre à zéro (Q9), ou mieux, construire directement un placement valide (Q10).

**Construction par particules virtuelles.** L'espace libre $\ell = L-2NR$ est réparti en $N+1$ écarts (avant la 1re particule, entre particules, après la dernière) uniformément sur le simplexe $\sum g_i = \ell$ — ce qui réalise exactement la loi uniforme sur l'ensemble des placements valides. Les centres s'obtiennent en triant les virtuelles et en ajoutant les décalages cumulés $R + 2Ri$. Coût : $O(N\log N)$.

**Statistiques d'ordre.** Si $u_1,\dots,u_N$ sont iid uniformes sur $[0,\ell[$, les statistiques d'ordre $u_{(1)}\leq\dots\leq u_{(N)}$ ont pour densité conjointe $N!/\ell^N$ sur le simplexe ordonné ; la marginale de $u_{(k)}$ est une loi bêta $\mathrm{Beta}(k, N+1-k)$ ramenée à $[0,\ell]$. C'est ce qui donne les allures d'histogrammes de Q12 (somme des marginales pour l'histogramme poolé).

## Partie II — Mouvement des particules

Cette partie établit la physique du modèle : mouvement rectiligne uniforme entre événements (Q14), formules du choc élastique 1D (Q15–Q16), puis les trois fonctions de mise à jour `vol`, `rebond`, `choc` (Q17–Q19). **Rappels de cours** : choc élastique = conservation de la quantité de mouvement $m_1v_1+m_2v_2$ et de l'énergie cinétique $\frac12 m_1v_1^2+\frac12 m_2v_2^2$ ; en l'absence de force, $\vec{x}(t)=\vec{x}_0+\vec{v}t$.

### Q14
> [!INDICATION]
> Quelles actions s'exercent sur une particule entre deux événements dans le modèle du gaz parfait ?

#### Solution
Aucune (pesanteur négligée, pas d'action à distance) : la particule est en **mouvement rectiligne uniforme**, vitesse constante et $\vec{x}(t)=\vec{x}_0+\vec{v}\,t$.

### Q15
> [!INDICATION]
> Faire $m_1=m_2=m$ dans les formules de l'énoncé : que deviennent les coefficients $\frac{m_1-m_2}{m_1+m_2}$, $\frac{2m_2}{m_1+m_2}$, etc. ?

#### Solution
Avec $m_1=m_2=m$ :

$$v_1' = v_2$$

$$v_2' = v_1$$

**Échange des vitesses** : pour des particules identiques, le choc équivaut à ce que les particules se traversent (échange d'identités).

> [!METHODE]
> Choc de deux particules identiques en 1D = permutation des vitesses — très utile en simulation (fonction `choc`, Q19).

### Q16
> [!INDICATION]
> Faire tendre $m_1/m_2$ vers 0 dans les formules : quels coefficients tendent vers $-1$, $2$, $0$, $1$ ?

> [!INDICATION]
> Quel objet du problème joue le rôle d'une particule de masse infinie au repos ?

#### Solution
Si $m_1\ll m_2$ :

$$v_1' \simeq -v_1 + 2v_2$$

$$v_2' \simeq v_2$$

La particule légère est réfléchie par rapport à la vitesse de la lourde, qui est inchangée. Ce cas correspond au **choc sur une paroi du récipient**, modélisée comme une particule de masse infinie au repos ($v_2=0$) :

$$v_1' \simeq -v_1$$

c'est le rebond spéculaire (inversion de la composante normale), utilisé par `rebond` (Q18).

### Q17
> [!INDICATION]
> Après un vol de $t$ secondes à vitesse constante, quelle est la nouvelle position ? Attention : la fonction modifie la particule en place et renvoie `None`.

#### Solution
$\vec{x} \leftarrow \vec{x} + \vec{v}\,t$ :

```python
def vol(p, t:float) -> None:
    p[0] = p[0] + p[1] * t
```

### Q18
> [!INDICATION]
> Quelles composantes de la vitesse le rebond parfait modifie-t-il ? Laquelle change de signe ?

#### Solution
Seule la composante **normale à la paroi** (d'indice `d`) change de signe ; les composantes parallèles sont conservées :

```python
def rebond(p, d:int) -> None:
    p[1][d] = -p[1][d]
```

### Q19
> [!INDICATION]
> En 1D avec masses égales, que donne le résultat de Q15 ? Comment permuter deux éléments en Python ?

#### Solution
Échange des vitesses (Q15) :

```python
def choc(p1, p2) -> None:
    p1[1], p2[1] = p2[1], p1[1]
```

En 2D/3D, seules les composantes normales à la ligne des centres sont échangées (les tangentes sont conservées).

#### Compléments de cours — Partie II (choc élastique)

**Choc élastique en 1D.** Conservation de $m_1v_1+m_2v_2$ et de $\frac12m_1v_1^2+\frac12m_2v_2^2$ donnent, avec les notations de l'énoncé :

$$v_1' = \frac{m_1-m_2}{m_1+m_2}v_1 + \frac{2m_2}{m_1+m_2}v_2$$

$$v_2' = \frac{2m_1}{m_1+m_2}v_1 + \frac{m_2-m_1}{m_1+m_2}v_2$$

Cas particuliers à retenir : masses égales → échange des vitesses ; $m_1\ll m_2$ avec $v_2=0$ → $v_1'=-v_1$ (rebond sur paroi fixe, masse infinie). Dans le gaz parfait étudié, toutes les masses valent $m$, donc `choc` se contente d'échanger les vitesses.

## Partie III — Inventaire des événements

Un événement est `[validité, durée, i, j ou None, d ou None]`, avec exactement un `None` parmi les deux derniers éléments. Le catalogue est une **liste ordonnée par temps décroissants** : le plus lointain en tête, le plus proche en queue. **Rappels de cours** : insertion dans une liste Python (`list.insert`) décale les éléments → coût $O(n)$ ; équation du second degré pour la rencontre de deux points matériels.

### Q20
> [!INDICATION]
> Si $v>0$, à quelle abscisse du centre la particule touche-t-elle la paroi $x=L$ ? Et si $v<0$ pour la paroi $x=0$ ? Dans quel cas renvoie-t-on `None` ?

> [!INDICATION]
> En 1D, quelle est la dimension perpendiculaire aux deux parois ?

#### Solution
Si $v>0$ : contact quand le centre vaut $L-R$, d'où $t=(L-R-x)/v$ ; si $v<0$ : contact en $x=R$, d'où $t=(R-x)/v$ ; si $v=0$ : jamais (`None`). Les deux parois étant perpendiculaires à la dimension 0, l'indice renvoyé vaut 0 :

```python
def tr(p, R:float, L:float):
    x = p[0][0]
    v = p[1][0]
    if v > 0:
        return ((L - R - x) / v, 0)
    if v < 0:
        return ((R - x) / v, 0)
    return None
```

### Q21
> [!INDICATION]
> Poser $\Delta x = x_2-x_1$ et $\Delta v = v_2-v_1$. À quelle condition sur $\Delta x\cdot\Delta v$ les particules se rapprochent-elles ? Résoudre alors la condition de contact (distance des centres = $2R$).

#### Solution
Le choc a lieu quand :

$$\lvert \Delta x + \Delta v\, t\rvert = 2R$$

Les particules se rapprochent si et seulement si $\Delta x\cdot\Delta v < 0$ ; le premier contact a lieu à :

$$t = \frac{\lvert\Delta x\rvert - 2R}{\lvert\Delta v\rvert}$$

si $\lvert\Delta x\rvert > 2R$, sinon `None` :

```python
def tc(p1, p2, R:float):
    dx = p2[0][0] - p1[0][0]
    dv = p2[1][0] - p1[1][0]
    if dv == 0 or dx * dv > 0:
        return None                 # s'éloignent ou vitesse relative nulle
    if abs(dx) <= 2 * R:
        return None                 # déjà en contact
    return (abs(dx) - 2 * R) / abs(dv)
```

### Q22
> [!INDICATION]
> Le catalogue est trié par temps décroissants : où insérer un événement de durée `e[1]` ? Parcourir la liste jusqu'où, puis appeler quelle opération de liste ?

#### Solution
On insère avant le premier élément de temps strictement inférieur (les égalités restent avant `e`) :

```python
def ajoutEv(catalogue, e) -> None:
    i = 0
    while i < len(catalogue) and catalogue[i][1] >= e[1]:
        i = i + 1
    catalogue.insert(i, e)
```

> [!PIEGE]
> `list.insert(i, e)` décale tous les éléments suivants : coût $O(\text{taille})$ — c'est ce qui fera le coût de Q26.

### Q23
> [!INDICATION]
> Quels événements ajouter pour la particule `i` : un rebond par dimension où sa vitesse est non nulle (formule de Q20 appliquée à chaque composante), et un choc avec chaque `j != i` (fonction `tc`). Comment maintenir l'ordre ?

#### Solution
```python
def ajout1p(catalogue, i:int, R:float, L:float, particules) -> None:
    p = particules[i]
    D = p[0].shape[0]
    for d in range(D):                          # rebonds sur les parois
        v = p[1][d]
        if v > 0:
            t = (L - R - p[0][d]) / v
        elif v < 0:
            t = (R - p[0][d]) / v
        else:
            continue
        ajoutEv(catalogue, [True, t, i, None, d])
    for j in range(len(particules)):            # chocs avec les autres particules
        if j != i:
            t = tc(p, particules[j], R)
            if t is not None:
                ajoutEv(catalogue, [True, t, i, j, None])
```

### Q24
> [!INDICATION]
> `initCat` : partir d'un catalogue vide et appeler `ajout1p` pour chaque indice de particule.

#### Solution
```python
def initCat(particules, R:float, L:float):
    catalogue = []
    for i in range(len(particules)):
        ajout1p(catalogue, i, R, L, particules)
    return catalogue
```

### Q25
> [!INDICATION]
> Relire `ajout1p` : pour une paire $(i,j)$, combien de fois le choc apparaît-il dans le catalogue final, et sous quelles formes ?

#### Solution
Chaque choc $(i,j)$ est ajouté **deux fois** : `[..., i, j, None]` par `ajout1p(i)` et `[..., j, i, None]` par `ajout1p(j)`. Les rebonds de paroi n'apparaissent qu'une fois.

### Q26
> [!INDICATION]
> En 1D, combien d'événements ajoute `ajout1p(i)` (1 rebond + $N-1$ chocs) ? Quelle taille atteint le catalogue ? Combien coûte chaque `ajoutEv` (parcours + `insert`) ? Conclure pour les $N$ appels.

#### Solution
`ajout1p(i)` ajoute $N$ événements ; le catalogue atteint $N + N(N-1) = N^2$ éléments ; chaque `ajoutEv` coûte $O(\text{taille}) \leq O(N^2)$. D'où, pour les $N$ appels à `ajout1p` :

$$\texttt{initCat} = O(N^4)$$

### Q27
> [!INDICATION]
> Quelle fonction est appelée le plus souvent et à quel coût unitaire ? Quel algorithme classique de file de priorité connaît-on (insertion/extraction en $O(\log n)$) ?

#### Solution
C'est **`ajoutEv`** qu'il faut optimiser en priorité (appelée $O(N^2)$ fois, à coût $O(N^2)$ chacune). L'algorithme classique est le **tas binaire (heap)**, par exemple le module `heapq` de Python : insertion et extraction en $O(\log n)$, ce qui ramènerait `initCat` à $O(N^2\log N)$.

> [!METHODE]
> Dès qu'on insère/extrait repeatedly dans un ensemble ordonné, penser tas (`heapq`) plutôt que liste triée + `insert`.

#### Compléments de cours — Partie III (événements, listes ordonnées, tas)

**Temps de rencontre.** Deux points matériels de positions/vitesses relatives $\Delta x$, $\Delta v$ (en 1D, en ignorant parois et autres particules) se touchent quand $\lvert\Delta x+\Delta v\,t\rvert = 2R$ ; si $\Delta x\cdot\Delta v<0$ (rapprochement), le premier contact est à $t=(\lvert\Delta x\rvert-2R)/\lvert\Delta v\rvert$. En dimension $D$, la condition devient un trinôme en $t$ (discriminant = paramètre d'impact), mais l'énoncé admet qu'on dispose de versions 2D/3D de `tr` et `tc`.

**Liste ordonnée par insertions.** Maintenir l'ordre en insérant à la bonne place (`while` + `list.insert`) coûte $O(n)$ par insertion à cause du décalage. Avec $M$ événements insérés dans une liste qui atteint la taille $M$, le coût total est $O(M^2)$ — d'où le $O(N^4)$ de `initCat` ($M=N^2$ événements en 1D).

**Tas (heap).** Arbre binaire complet où chaque nœud est plus petit que ses fils ; `heapq.heappush`/`heappop` en $O(\log n)$. Pour un catalogue d'événements triés par temps croissants, on empile `(-t, ...)` ou on inverse l'ordre : la simulation dépile alors le plus proche en $O(\log n)$.

## Partie IV — Simulation

C'est le cœur de l'épreuve : la boucle à événements. **Rappel de cours** : à chaque étape, seul l'événement le plus proche a lieu ; après traitement, seuls les événements des particules concernées sont à recalculer, les autres restent valides à un décalage de temps près. **Rappel flottants** : la précision absolue d'un flottant de valeur $t$ est de l'ordre de $\varepsilon\,t$ ($\varepsilon\approx 2{,}2\times10^{-16}$ en double précision).

### Q28
> [!INDICATION]
> Si une particule au moins bouge, exhiber un événement du catalogue (penser au rebond sur une paroi dans la direction de sa vitesse). Réciproquement, si toutes sont à l'arrêt, que renvoient `tr` et `tc` ?

#### Solution
Si la particule $i$ a une composante de vitesse $v_d\neq0$, elle atteint une paroi en un temps fini $t_d>0$ (récipient borné) : l'événement `[True, t_d, i, None, d]` est dans le catalogue, qui n'est donc **pas vide**. Si toutes les particules sont à l'arrêt, `tr` renvoie `None` partout ($v=0$) et `tc` aussi (vitesse relative nulle) : catalogue vide. D'où l'équivalence.

### Q29
> [!INDICATION]
> Dans quel ordre : avancer toutes les particules de `e[1]`, puis appliquer l'événement. Comment distinguer rebond et choc dans `e` (lequel des deux derniers champs vaut `None`) ?

#### Solution
```python
def etape(particules, e) -> None:
    for p in particules:
        vol(p, e[1])
    if e[4] is not None:                    # rebond sur une paroi
        rebond(particules[e[2]], e[4])
    else:                                   # choc entre deux particules
        choc(particules[e[2]], particules[e[3]])
```

### Q30
> [!INDICATION]
> Trois opérations : recaler tous les temps de $-e[1]$ ; marquer `False` les événements impliquant `e[2]` ou `e[3]` (tester aussi le 4e champ `ev[3]`) ; recalculer les prochains événements de ces particules avec `ajout1p`.

#### Solution
```python
def majCat(catalogue, particules, e, R:float, L:float) -> None:
    i = e[2]
    j = e[3]
    for ev in catalogue:
        ev[1] = ev[1] - e[1]                        # recalage temporel
        if ev[2] == i or ev[2] == j or ev[3] == i or ev[3] == j:
            ev[0] = False                           # événement invalidé
    ajout1p(catalogue, i, R, L, particules)
    if j is not None:
        ajout1p(catalogue, j, R, L, particules)
```

> [!PIEGE]
> Ne pas oublier de tester `ev[3]` (la deuxième particule d'un choc) : un choc `(j, i)` doit aussi être invalidé. Et ne pas oublier le recalage `ev[1] -= e[1]` pour **tous** les événements restants.

### Q31
> [!INDICATION]
> Le catalogue est ordonné par temps décroissants : où est l'événement le plus proche ? (`pop()` sans argument dépile la fin.) Gérer les événements invalidés (`e[0]` faux) et l'arrêt à la durée `T`.

#### Solution
```python
def simulation(bdd, d:int, N:int, R:float, L:float, T:float) -> int:
    particules = situationInitiale(d, N, R, L)
    catalogue = initCat(particules, R, L)
    t = 0.0
    nb = 0
    while t < T and len(catalogue) > 0:
        e = catalogue.pop()                 # événement le plus proche (fin de liste)
        if not e[0]:
            continue                        # événement invalidé (doublon, Q32)
        if t + e[1] > T:
            break                           # au-delà de la durée de simulation
        etape(particules, e)
        t = t + e[1]
        nb = nb + 1
        enregistrer(bdd, t, e, particules)
        majCat(catalogue, particules, e, R, L)
    return nb
```

### Q32
> [!INDICATION]
> Relire Q25 et Q30 : que devient la copie symétrique d'un choc traité, et que fait la boucle de `simulation` quand elle la dépile ?

#### Solution
Quand la copie $(i,j)$ d'un choc est traitée, `majCat` invalide (`False`) tous les événements touchant $i$ ou $j$, donc aussi la copie $(j,i)$ : celle-ci reste dans le catalogue mais est **ignorée** (non comptée) au dépilage. Les doublons sont ainsi neutralisés sans retirer d'éléments de la liste.

### Q33
> [!INDICATION]
> Comparer les deux représentations : qui doit être recalé à chaque étape ? Où vivent les grandes valeurs de temps (risque de perte de précision quand on compare deux grands flottants proches) ? Le recalage coûte-t-il cher en plus, sachant que `majCat` parcourt déjà tout le catalogue ?

#### Solution
**Temps relatifs (choisi)** : durées petites (bonnes précision relative) ; recalage de tout le catalogue à chaque étape en $O(\lvert\text{catalogue}\rvert)$, mais ce parcours est déjà payé pour l'invalidation dans `majCat` → **aucun surcoût asymptotique** ; petit défaut : accumulation d'erreurs d'arrondi à chaque soustraction. **Temps absolus** : pas de recalage, mais les temps croissent jusqu'à $T$ et deux instants proches peuvent être confondus (précision absolue $\varepsilon\,t$) :

$$u(t) \approx \varepsilon\, t$$

ce qui peut inverser l'ordre des événements. **Conclusion** : oui, la représentation relative est la mieux adaptée ici — meilleure précision là où elle compte, à coût nul en complexité.

#### Compléments de cours — Partie IV (simulation à événements, flottants)

**Algorithme à événements (event-driven simulation).** État + catalogue ordonné des prochains événements ; à chaque itération : dépiler le plus proche, avancer l'état de sa durée, appliquer l'événement, ne recalculer que les événements des particules impliquées (les autres restent valides, décalés). C'est la méthode standard en dynamique moléculaire (here : chocs/rebonds de sphères dures).

**Doublons et validité.** Un choc $(i,j)$ étant calculé deux fois (depuis $i$ et depuis $j$), on garde les deux entrées mais on invalide la seconde quand la première est traitée (drapeau `bool`), ce qui évite de retirer des éléments d'une liste (coûteux).

**Précision des flottants.** Un double a une précision *relative* constante $\varepsilon$ ; la précision *absolue* d'une valeur $t$ est $\approx\varepsilon\,t$. Stocker des temps absolus jusqu'à $T$ grand dégrade la résolution des petits écarts ; stocker des temps relatifs garde les valeurs petites (bonne résolution) au prix d'un recalage global à chaque étape — recalage ici gratuit en complexité car `majCat` parcourt déjà tout le catalogue.

## Partie V — Exploitation des résultats

Trois tables : `SIMULATION` (clé `SI_NUM`), `PARTICULE` (clé `PA_NUM`, masse en grammes), `REBOND` (clé `(SI_NUM, RE_NUM)`, avec `PA_NUM`, temps `RE_T`, paroi `RE_DIR`, norme `RE_VIT`, composante normale `RE_VP`). **Rappels de cours** : `COUNT(*)`, `AVG`, `SUM` avec `GROUP BY` ; jointure `JOIN ... ON` ; une variation de quantité de mouvement de $2m\lvert v_\perp\rvert$ par rebond (composante normale inversée).

### Q34
> [!INDICATION]
> « Nombre de simulations pour chaque nombre de dimensions » : compter par groupe de `SI_DIM`.

#### Solution
```sql
SELECT SI_DIM, COUNT(*) AS NB_SIMULATIONS
FROM SIMULATION
GROUP BY SI_DIM;
```

### Q35
> [!INDICATION]
> « Pour chaque simulation » → grouper `REBOND` par `SI_NUM` ; compter les rebonds (`COUNT(*)`) et moyenner quelle colonne pour la vitesse des particules qui frappent la paroi (`RE_VIT` = norme) ?

#### Solution
```sql
SELECT SI_NUM, COUNT(*) AS NB_REBONDS, AVG(RE_VIT) AS VITESSE_MOYENNE
FROM REBOND
GROUP BY SI_NUM;
```

### Q36
> [!INDICATION]
> Pour la simulation $n$ : joindre `REBOND` à `PARTICULE` (pour la masse `PA_M`), filtrer `SI_NUM = n`, grouper par paroi `RE_DIR`, et sommer la variation de quantité de mouvement par rebond, $2m\lvert v_\perp\rvert$. Quelle colonne contient $\lvert v_\perp\rvert$ ?

#### Solution
```sql
SELECT R.RE_DIR, SUM(2 * P.PA_M * R.RE_VP) AS VARIATION_QDM
FROM REBOND R
JOIN PARTICULE P ON P.PA_NUM = R.PA_NUM
WHERE R.SI_NUM = :n
GROUP BY R.RE_DIR;
```

`PA_M` étant en grammes, le résultat est en g·m·s⁻¹ (×$10^{-3}$ pour des kg·m·s⁻¹). `RE_DIR` identifie la paroi et son orientation (ex. $-2$ = paroi $y=0$, $+1$ = paroi $x=L$).

> [!PIEGE]
> Ne pas sommer `RE_VIT` (norme) au lieu de `RE_VP` (composante normale) : la variation de quantité de mouvement fait intervenir $\lvert v_\perp\rvert$. Ne pas oublier la jointure avec `PARTICULE` pour obtenir la masse.

#### Compléments de cours — Partie V (SQL)

**Agrégats et groupes.** `COUNT(*)`, `SUM(expr)`, `AVG(expr)` appliqués à chaque groupe défini par `GROUP BY colonne` ; sans `GROUP BY`, une seule ligne de résultat. `WHERE` filtre les lignes avant agrégation.

**Jointures.** `FROM A JOIN B ON A.cle = B.cle` apparie les lignes ; ici `REBOND.PA_NUM = PARTICULE.PA_NUM` pour récupérer la masse. **Schéma de la base** : `SIMULATION(SI_NUM, SI_DEB, SI_DUR, SI_DIM, SI_N, SI_L)` ; `PARTICULE(PA_NUM, PA_NOM, PA_M, PA_R)` ; `REBOND(SI_NUM, RE_NUM, PA_NUM, RE_T, RE_DIR, RE_VIT, RE_VP)` — `RE_DIR` entier non nul de $[-SI\_DIM, SI\_DIM]$ donnant la normale à la paroi.

## Bilan

**Méthodes à retenir** :

- **Placement aléatoire (I)** : rejets avec test de validité ($O(N^2)$ en espérance, risque de blocage Q7, remèdes Q6/Q9) ; construction directe par virtuelles triées + décalages ($O(N\log N)$, Q10) ; histogrammes via statistiques d'ordre et loi de Dirichlet des écarts (Q12 : rectangle $N=1$, trapèze $N=2$, pics $N=N_{max}$) ; généralisation $D$ par distance euclidienne (Q13).
- **Physique du choc (II)** : MRU entre événements ; formules du choc élastique 1D ; masses égales → échange des vitesses (Q15, fonction `choc`) ; $m_1\ll m_2$, $v_2=0$ → rebond $-v_1$ sur la paroi (Q16, fonction `rebond`) ; `vol` = $\vec{x}+\vec{v}t$.
- **Catalogue d'événements (III)** : `tr`/`tc` (rencontre à distance $2R$), insertion ordonnée `ajoutEv`, `initCat` en $O(N^4)$ à cause des `insert` dans une liste, optimisation par **tas** `heapq` en $O(N^2\log N)$ (Q26–Q27) ; chocs présents en double (Q25).
- **Simulation (IV)** : boucle dépiler-traiter-recalculer (`simulation`, Q31) ; `majCat` = recalage −$e[1]$ + invalidation + `ajout1p` local (Q30) ; doublons ignorés via le drapeau (Q32) ; temps relatifs bien adaptés (précision, coût nul) (Q33).
- **SQL (V)** : `GROUP BY` + agrégats (Q34–Q35), jointure + somme par paroi (Q36).

**Pré-requis à revoir** : `numpy` (`rand`, `sqrt`, `sum`, `sort`), listes (`insert`, `pop`, `append`), complexité (tri, insertions, tas), statistiques d'ordre et loi uniforme, choc élastique 1D, SQL (agrégats, jointures), précision des flottants.

**Questions classiques transposables à d'autres sujets** : Q6 (tirage uniforme sur un intervalle), Q9 (reprise à zéro), Q10 (virtuelles + tri), Q21 (équation de rencontre), Q22/Q26/Q27 (liste ordonnée vs tas), Q29–Q31 (boucle à événements), Q33 (flottants : relatif vs absolu), Q34–Q36 (SQL agrégé).

**Limites** : figures 1–4 en images non OCRisées, mais le texte seul suffit (placements de la figure 3 donnés en Q7, schéma de la figure 4 décrit en liste) ; voir la revue pour le détail.
