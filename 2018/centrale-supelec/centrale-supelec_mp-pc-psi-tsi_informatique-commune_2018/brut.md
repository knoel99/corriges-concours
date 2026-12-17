# Centrale-Supélec MP-PC-PSI-TSI — Informatique commune 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve d'**informatique commune** du concours Centrale-Supélec, session 2018, filières MP, PC, PSI et TSI (durée 3 h, calculatrices autorisées). Langages autorisés : **Python** et **SQL**. Le sujet, « Simulation de la cinétique d'un gaz parfait », fait construire pas à pas une **simulation à événements** d'un gaz parfait monoatomique confiné dans un récipient à 1, 2 ou 3 dimensions. Chaque particule est représentée par une liste `[position, vitesse]` de deux `np.ndarray` de même dimension que l'espace.

**Découpage en cinq parties, 36 questions** :

- **Partie I — Initialisation** (Q1–Q13) : placement aléatoire de sphères sans chevauchement sur un segment (méthode par rejets, Q1–Q9), version « rapide » par particules virtuelles (Q10–Q11), allure des histogrammes (Q12), généralisation en dimension quelconque (Q13) ;
- **Partie II — Mouvement des particules** (Q14–Q19) : trajectoire entre deux événements, formules du choc élastique en 1D (masses quelconques, égales, très différentes), fonctions `vol`, `rebond`, `choc` ;
- **Partie III — Inventaire des événements** (Q20–Q27) : temps de prochain rebond `tr` et de prochain choc `tc` en 1D, catalogue ordonné par temps décroissants (`ajoutEv`, `ajout1p`, `initCat`), doublons et complexité ;
- **Partie IV — Simulation** (Q28–Q33) : algorithme à événements (`etape`, `majCat`, `simulation`), gestion des doublons, discussion sur la représentation des temps ;
- **Partie V — Exploitation des résultats** (Q34–Q36) : trois requêtes SQL sur le schéma SIMULATION / PARTICULE / REBOND.

**Notions mobilisées** : listes et `np.ndarray`, complexité temporelle, statistiques (loi uniforme, statistiques d'ordre), algorithmique classique (tas), SQL (agrégats, `GROUP BY`, jointure). **Gestion du temps** : 3 h pour 36 questions, très majoritairement des questions de code courtes ; les complexités (Q8, Q11, Q26, Q27) et le SQL (Q34–Q36) rapportent vite.

**Limite de la source** : l'extraction textuelle ne contient pas le contenu des figures 1 à 4 (images). La figure 1 est redonnée en code, les figures 2 et 3 sont décrites par le texte (Q7 fournit les abscisses 1, 2,5 et 4) et la figure 4 (schéma de la base) est entièrement décrite en liste : toutes les réponses sont déductibles du texte seul.

## Partie I — Initialisation

### Q1
#### Solution
La ligne 9, `p = L * np.random.rand(1)`, tire un tableau à un élément contenant une valeur aléatoire uniforme dans $[0,1[$, puis la multiplie par $L$ : **c'est l'abscisse candidate du centre d'une nouvelle particule, tirée uniformément dans $[0,L[$**.

### Q2
#### Solution
`c` est la **position candidate du centre d'une particule** (tableau `np.ndarray` à une composante) que l'on cherche à placer ; `possible` teste si ce placement est acceptable.

### Q3
#### Solution
La ligne 3 rejette tout candidat dont le centre serait à moins de $R$ d'une paroi ($c[0] < R$ ou $c[0] > L-R$) : la sphère de rayon $R$ centrée en ce point **sortirait du segment** $[0,L]$.

### Q4
#### Solution
Les lignes 4 et 5 parcourent les particules déjà placées (`res`) et rejettent le candidat si $\lvert c[0]-p[0]\rvert < 2R$ : la distance entre centres serait inférieure à la somme des rayons $2R$, donc les deux sphères **se chevaucheraient**.

### Q5
#### Solution
En une phrase : `possible(c)` renvoie `True` si et seulement si une particule de rayon $R$ centrée en `c` serait entièrement à l'intérieur du segment et sans chevauchement avec les particules déjà placées.

### Q6
#### Solution
Tirer directement l'abscisse dans l'intervalle admissible $[R, L-R]$ au lieu de $[0,L[$ :

```python
p = R + (L - 2*R) * np.random.rand(1)
```

Ce tirage évite tous les rejets dus aux parois (les rejets dus aux chevauchements restent possibles).

### Q7
#### Solution
Il faut placer une 4e particule avec $R=0{,}5$, $L=5$ : le candidat doit vérifier $c\in[0{,}5\,;\,4{,}5]$ et $\lvert c-1\rvert \geq 1$, $\lvert c-2{,}5\rvert \geq 1$, $\lvert c-4\rvert \geq 1$. Les intervalles interdits $]0,2[$, $]1{,}5,3{,}5[$, $]3,5[$ recouvrent entièrement $[0{,}5\,;\,4{,}5]$ : **tout candidat est rejeté**, la boucle `while` ne termine jamais. La fonction `placement1D` **boucle indéfiniment** (alors que $N=4 \leq N_{max}=\lfloor L/2R\rfloor = 5$ : le placement est globalement possible, mais les trois premières positions choisies le rendent impossible).

### Q8
#### Solution
Quand $N \ll N_{max}$, les rejets sont rares : il faut en espérance environ $N$ tirages pour placer les $N$ particules. Chaque test `possible` parcourt la liste `res` (taille au plus $N$), donc coûte $O(N)$. La complexité temporelle est donc, **en espérance, $O(N^2)$**.

### Q9
#### Solution
On recommence à zéro dès qu'un candidat est rejeté (lignes 7 à 11 réécrites) :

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
#### Solution
Avec $\ell = L - 2NR$ l'espace libre, on tire $N$ particules virtuelles ponctuelles uniformes dans $[0,\ell[$, on les trie, puis on décale la $i$-e particule de $R + 2R(i-1)$ (rayon + diamètres des particules déjà placées à sa gauche) :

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

Vérification : $x_i = R + v_i + 2Ri \in [R, L-R]$ et $x_{i+1} - x_i = (v_{i+1}-v_i) + 2R \geq 2R$ puisque le tri garantit $v_{i+1} \geq v_i$. (Si $2NR > L$, aucun placement valide n'existe ; si $2NR = L$, $\ell=0$ et les particules sont simplement tassées.)

### Q11
#### Solution
Le tirage et la construction coûtent $O(N)$, le tri coûte $O(N\log N)$ : la complexité est **$O(N\log N)$**, dominée par le tri. Commentaire : l'algorithme **termine toujours** dès que $2NR \leq L$, alors que `placement1D` ne coûte que $O(N^2)$ en espérance et peut boucler indéfiniment (Q7).

### Q12
#### Solution
Pour `placement1Drapide`, avec $\ell = L-2NR$, les virtuelles triées $v_{(1)}\leq\dots\leq v_{(N)}$ sont les statistiques d'ordre de $N$ uniformes sur $[0,\ell[$ et les centres sont $x_i = R + v_{(i)} + 2R(i-1)$. L'histogramme poolé (on comptabilise chaque particule de chaque run) a pour densité $h(x)=\sum_i f_{x_i}(x)$. Cas $R=1$, $L=10$ :

- **$N=1$** : $\ell=8$, $x = 1+v$ avec $v$ uniforme sur $[0,8[$ donc $x$ uniforme sur $[1,9[$ :

$$h(x) = \text{constante sur } [1,9]$$

nulle hors de $[1,9]$ : **histogramme rectangulaire** (plat sur $[1,9]$, nul sur $[0,1[$ et $]9,10]$).

- **$N=2$** : $\ell=6$. Les marginales des statistiques d'ordre donnent $f_{x_1}(x)=\frac{7-x}{18}$ sur $[1,7]$ et $f_{x_2}(x)=\frac{x-3}{18}$ sur $[3,9]$. En sommant, sur $[1,3]$ :

$$h(x) = \frac{7-x}{18}$$

sur $[3,7]$ (les deux densités se superposent et leur somme est constante) :

$$h(x) = \frac{2}{9}$$

sur $[7,9]$ :

$$h(x) = \frac{x-3}{18}$$

et $h(x)=0$ hors de $[1,9]$. Allure : **trapèze**, plat sur $[3,7]$ avec des rampes linéaires sur $[1,3]$ et $[7,9]$ (les bords, proches des parois, sont plus hauts que le plateau).

- **$N=5$** : $\ell = 10 - 2\times 5\times 1 = 0$, donc toutes les virtuelles sont à 0 et $x_i = 1 + 2(i-1)$ : les centres valent exactement $1, 3, 5, 7, 9$. Allure : **cinq pics de même hauteur aux abscisses 1, 3, 5, 7, 9**, nul ailleurs (configuration unique, tassée, puisque $N = N_{max} = \lfloor L/2R\rfloor = 5$).

Justification générale : les écarts $g_0 = x_1 - R$, $g_i = x_{i+1}-x_i-2R$, $g_N = L-R-x_N$ sont uniformément répartis sur le simplexe $g_i\geq 0$, $\sum g_i = \ell$ (loi de Dirichlet$(1,\dots,1)$) : chaque placement valide est équiprobable, et les marginales des $x_i$ se lisent sur les lois bêta des sommes partielles de gaps.

### Q13
#### Solution
On généralise `placement1D` en testant chaque composante dans $[R, L-R]$ et la distance euclidienne entre centres, avec les améliorations de Q6 (tirage dans $[R,L-R]$) et de Q9 (recommencer à zéro sur rejet) :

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

## Partie II — Mouvement des particules

### Q14
#### Solution
Entre deux événements, la particule ne subit **aucune force** (gaz parfait) : elle est en **mouvement rectiligne uniforme** — vitesse constante, position affine du temps : $\vec{x}(t) = \vec{x}_0 + \vec{v}\,t$.

### Q15
#### Solution
Si $m_1 = m_2 = m$, les formules du choc élastique 1D donnent :

$$v_1' = v_2$$

$$v_2' = v_1$$

**Les deux particules échangent leurs vitesses.** Commentaire : pour des particules identiques, le choc se ramène à un échange d'identités — tout se passe comme si les particules se traversaient sans interagir.

### Q16
#### Solution
Si $m_1 \ll m_2$ :

$$v_1' \simeq -v_1 + 2v_2$$

$$v_2' \simeq v_2$$

La particule légère « rebondit » sur la particule lourde (sa vitesse est réfléchie par rapport à $v_2$), tandis que la particule lourde garde pratiquement sa vitesse. Dans le problème étudié, ce cas correspond au **choc d'une particule sur une paroi du récipient**, modélisée comme une particule de masse infinie au repos ($v_2 = 0$) :

$$v_1' \simeq -v_1$$

c'est-à-dire le **rebond spéculaire** sur une paroi fixe.

### Q17
#### Solution
Après un vol de $t$ secondes sans choc, la position devient $\vec{x} + \vec{v}\,t$ :

```python
def vol(p, t:float) -> None:
    p[0] = p[0] + p[1] * t
```

### Q18
#### Solution
Le rebond parfait sur une paroi perpendiculaire à la dimension `d` inverse la composante normale de la vitesse et laisse les autres inchangées :

```python
def rebond(p, d:int) -> None:
    p[1][d] = -p[1][d]
```

### Q19
#### Solution
En 1D avec des masses égales, le choc échange les vitesses (Q15) :

```python
def choc(p1, p2) -> None:
    p1[1], p2[1] = p2[1], p1[1]
```

(En 2D/3D, seules les composantes de vitesse normales à la ligne des centres sont échangées ; les composantes tangentes sont conservées.)

## Partie III — Inventaire des événements

Rappel : un événement est une liste de 5 éléments `[validité, durée, indice particule 1, indice particule 2 ou None, dimension paroi ou None]`.

### Q20
#### Solution
En 1D, si $v>0$ la particule atteint la paroi $x=L$ quand son centre vaut $L-R$ ; si $v<0$, la paroi $x=0$ quand il vaut $R$ ; si $v=0$, jamais. Les deux parois étant perpendiculaires à la dimension 0, l'indice de dimension renvoyé vaut 0 :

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
#### Solution
On pose $\Delta x = x_2 - x_1$ et $\Delta v = v_2 - v_1$. Le choc a lieu quand la distance des centres vaut $2R$ :

$$\lvert \Delta x + \Delta v\, t\rvert = 2R$$

Les particules se rapprochent si et seulement si $\Delta x \cdot \Delta v < 0$ ; le premier contact a alors lieu à l'instant :

$$t = \frac{\lvert\Delta x\rvert - 2R}{\lvert\Delta v\rvert}$$

si $\lvert\Delta x\rvert > 2R$, sinon elles ne se rencontreront pas :

```python
def tc(p1, p2, R:float):
    dx = p2[0][0] - p1[0][0]
    dv = p2[1][0] - p1[1][0]
    if dv == 0 or dx * dv > 0:
        return None                 # vitesse relative nulle ou particules qui s'éloignent
    if abs(dx) <= 2 * R:
        return None                 # déjà en contact : pas de choc futur
    return (abs(dx) - 2 * R) / abs(dv)
```

### Q22
#### Solution
Le catalogue est ordonné par temps **décroissant** (le plus lointain en tête) : on insère `e` avant le premier événement de temps strictement inférieur au sien :

```python
def ajoutEv(catalogue, e) -> None:
    i = 0
    while i < len(catalogue) and catalogue[i][1] >= e[1]:
        i = i + 1
    catalogue.insert(i, e)
```

### Q23
#### Solution
On ajoute le prochain rebond de la particule `i` sur chaque paroi (une par dimension où sa vitesse est non nulle) et son prochain choc avec chaque autre particule, en maintenant l'ordre avec `ajoutEv` :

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
#### Solution
```python
def initCat(particules, R:float, L:float):
    catalogue = []
    for i in range(len(particules)):
        ajout1p(catalogue, i, R, L, particules)
    return catalogue
```

### Q25
#### Solution
Chaque **choc entre deux particules $i$ et $j$ est ajouté deux fois** : une fois par `ajout1p(i)` (événement `[..., i, j, None]`) et une fois par `ajout1p(j)` (événement `[..., j, i, None]`). Les rebonds sur une paroi, eux, n'apparaissent qu'une seule fois.

### Q26
#### Solution
En 1D, `ajout1p(i)` ajoute $N$ événements (1 rebond + $N-1$ chocs), donc le catalogue final contient $N + N(N-1) = N^2$ événements. Chaque `ajoutEv` coûte $O(\text{taille du catalogue})$ (parcours + insertion avec décalage dans une liste), soit $O(N^2)$ au pire. Au total :

$$\text{complexité de } \texttt{initCat} = O(N^4)$$

($N$ appels à `ajout1p`, chacun insérant $O(N)$ événements à coût $O(N^2)$).

### Q27
#### Solution
C'est **`ajoutEv` qu'il faut optimiser en priorité** : elle est appelée $O(N^2)$ fois et chaque appel coûte $O(N^2)$ (parcours linéaire + insertion décalée), c'est le terme dominant de `initCat`. L'algorithme classique adapté est un **tas (heap)** — par exemple le module `heapq` — qui donne insertion et extraction en $O(\log n)$ ; `initCat` passerait alors en $O(N^2 \log N)$.

## Partie IV — Simulation

### Q28
#### Solution
Supposons qu'au moins une particule, disons $i$, soit en mouvement. Dans chaque dimension $d$ où $v_d \neq 0$, la particule atteindra nécessairement une paroi du récipient borné en un temps fini ($t_d = (L-R-x_d)/v_d > 0$ si $v_d>0$, $t_d = (R-x_d)/v_d > 0$ si $v_d<0$). Il existe donc au moins un événement de rebond valide `[True, t_d, i, None, d]` dans le catalogue : **la liste n'est pas vide**. Réciproquement, si toutes les particules sont à l'arrêt, `tr` renvoie `None` pour chacune (vitesse nulle) et `tc` renvoie `None` pour chaque paire (vitesse relative nulle) : le catalogue est vide.

### Q29
#### Solution
On avance d'abord toutes les particules de la durée de l'événement, puis on applique l'événement lui-même (rebond ou choc) :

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
#### Solution
Après l'événement `e` (déjà retiré du catalogue), on recale tous les temps restants de $-e[1]$, on invalide (`False`) tout événement impliquant la ou les particules concernées, puis on recalcule les prochains événements de ces seules particules :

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

### Q31
#### Solution
Le catalogue étant ordonné par temps décroissants, l'événement le plus proche est le **dernier** élément : on le dépile avec `pop()`, on ignore les événements invalidés, on applique `etape`, on enregistre, on met à jour le catalogue avec `majCat` :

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
#### Solution
Les doublons de la Q25 sont **neutralisés par le drapeau de validité** : quand la première copie d'un choc $(i,j)$ est traitée, `majCat` marque `False` tout événement impliquant $i$ ou $j$ — donc aussi la copie symétrique $(j,i)$ — qui reste dans le catalogue mais est ignorée (non comptée) quand elle est dépilée plus tard.

### Q33
#### Solution
**Temps relatifs (représentation choisie).** Avantages : les durées stockées restent petites (au plus le temps inter-événements maximal), donc la précision relative est bonne ; le recalage de tous les événements à chaque étape coûte $O(\lvert\text{catalogue}\rvert)$, mais `majCat` parcourt de toute façon tout le catalogue pour invalider les événements, donc **le recalage n'ajoute aucun coût asymptotique**. Inconvénients : les soustractions répétées accumulent une petite erreur d'arrondi à chaque étape.

**Temps absolus (référencés au début de la simulation).** Avantages : aucun recalage nécessaire, donc `majCat` serait un peu moins cher, et pas d'accumulation d'erreurs. Inconvénients : les temps absolus croissent jusqu'à $T$ ; quand $T$ est grand devant les écarts entre événements, deux instants distincts peuvent être confondus en virgule flottante (la précision absolue d'un flottant de valeur $t$ est de l'ordre de $\varepsilon\,t$), ce qui peut inverser l'ordre de deux événements :

$$u(t) \approx \varepsilon\, t$$

**Conclusion** : oui, la représentation en temps relatifs est la mieux adaptée ici : elle privilégie la précision là où elle compte (les petits écarts de temps entre événements rapprochés) au prix d'un recalage global déjà payé par le parcours d'invalidation de `majCat`.

## Partie V — Exploitation des résultats

Schéma : `SIMULATION(SI_NUM, SI_DEB, SI_DUR, SI_DIM, SI_N, SI_L)`, `PARTICULE(PA_NUM, PA_NOM, PA_M, PA_R)`, `REBOND(SI_NUM, RE_NUM, PA_NUM, RE_T, RE_DIR, RE_VIT, RE_VP)` avec clés primaires `SI_NUM`, `PA_NUM` et `(SI_NUM, RE_NUM)`.

### Q34
#### Solution
Nombre de simulations par nombre de dimensions :

```sql
SELECT SI_DIM, COUNT(*) AS NB_SIMULATIONS
FROM SIMULATION
GROUP BY SI_DIM;
```

### Q35
#### Solution
Pour chaque simulation, nombre de rebonds et vitesse moyenne (norme `RE_VIT`) des particules frappant une paroi :

```sql
SELECT SI_NUM, COUNT(*) AS NB_REBONDS, AVG(RE_VIT) AS VITESSE_MOYENNE
FROM REBOND
GROUP BY SI_NUM;
```

### Q36
#### Solution
Pour une simulation $n$ fixée, chaque rebond sur une paroi inverse la composante normale de la vitesse, donc contribue à la variation de quantité de mouvement de $2m\lvert v_\perp\rvert = 2\,\texttt{PA\_M}\times\texttt{RE\_VP}$ ; on somme par paroi (`RE_DIR`, qui identifie la paroi et son orientation) :

```sql
SELECT R.RE_DIR, SUM(2 * P.PA_M * R.RE_VP) AS VARIATION_QDM
FROM REBOND R
JOIN PARTICULE P ON P.PA_NUM = R.PA_NUM
WHERE R.SI_NUM = :n
GROUP BY R.RE_DIR;
```

(`PA_M` étant en grammes, le résultat est en g·m·s⁻¹ ; le multiplier par $10^{-3}$ donne des kg·m·s⁻¹.)

## Bilan

- **Placement aléatoire (I)** : méthode par rejets — complexité $O(N^2)$ en espérance quand $N\ll N_{max}$, mais risque de boucle infinie (Q7) ; amélioration Q6 (tirage dans $[R,L-R]$) et Q9 (recommencer à zéro). Version rapide par particules virtuelles triées : $O(N\log N)$, toujours terminante si $2NR\le L$ (Q10–Q11). Histogrammes (Q12) : rectangle pour $N=1$, trapèze pour $N=2$, pics tassés pour $N=N_{max}$ ; justification par les statistiques d'ordre et la loi de Dirichlet des écarts.
- **Choc et mouvement (II)** : mouvement rectiligne uniforme entre événements ; choc élastique 1D, échange des vitesses si masses égales (Q15), rebond $-v_1+2v_2$ si $m_1\ll m_2$, cas limite de la paroi (Q16) ; fonctions `vol`, `rebond`, `choc`.
- **Catalogue d'événements (III)** : `tr`, `tc` (résolution de $\lvert\Delta x+\Delta v\,t\rvert=2R$), insertion ordonnée `ajoutEv`, `initCat` en $O(N^4)$ à cause des insertions dans une liste ; optimisation par **tas** (`heapq`) en $O(N^2\log N)$ (Q26–Q27) ; chaque choc apparaît en double (Q25).
- **Simulation (IV)** : boucle à événements — dépiler le plus proche, `etape`, `enregistrer`, `majCat` (recalage des temps + invalidation + recalcul local) ; doublons ignorés grâce au drapeau de validité (Q32) ; temps relatifs bien adaptés (précision, recalage gratuit asymptotiquement) (Q33).
- **SQL (V)** : agrégats avec `GROUP BY` (Q34–Q35), jointure + somme pondérée par paroi (Q36).

**Pré-requis à revoir** : `numpy` (`np.random.rand`, `np.sqrt`, `np.sum`), listes Python (`insert`, `pop`), complexité (tri $O(N\log N)$, insertions dans une liste), statistiques d'ordre, bases de données (clés, jointures, agrégats).

**Questions classiques transposables** : Q9/Q13 (rejet avec reprise à zéro), Q10 (particules virtuelles + tri), Q21 (résolution d'une équation de rencontre), Q22/Q26/Q27 (insertion ordonnée, tas), Q29–Q31 (simulation à événements), Q34–Q36 (SQL agrégé).
