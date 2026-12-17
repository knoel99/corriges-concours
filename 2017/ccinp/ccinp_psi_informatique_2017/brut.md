# CCINP PSI — Informatique 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière PSI, session 2017 (PSIIN07, vendredi 5 mai 2017, 8 h – 11 h ; calculatrices et documentation interdites). L'épreuve doit être traitée en **Python** (syntaxe rappelée en annexe 2 : `from numpy import *`, vecteurs `array`, matrices, `zeros`, `plot(x, y, "o")`). Le sujet comporte 15 pages de texte et 2 pages d'annexes, en quatre parties et **19 questions** ; la partie I est introductive (objectifs et démarche, sans question).

Le sujet porte sur l'étude de la **capacité et de la congestion de l'autoroute A7** : tronçon de 8,5 km à 3 voies, sans entrée ni sortie, un seul sens de circulation étudié, équipé de stations de mesure RAD (boucles électromagnétiques doubles mesurant le débit $q^{exp}$ et la vitesse moyenne $v^{exp}$ par tranches de 6 min) de M8A à M8P ; l'étude se focalise sur la station **M8B**.

- **Partie II — Traitement des données expérimentales (Q1–Q5)** : requêtes SQL sur les tables STATIONS et COMPTAGES, agrégation des trois voies de M8B, tracé du diagramme fondamental $(c^{exp}, q^{exp})$, état de congestion par la médiane des vitesses (tri par insertion) ;
- **Partie III — Première simulation par mécanique des fluides (Q6–Q15)** : modèle continu ($q = c\,v$, équation de conservation $\frac{\partial q}{\partial x} + \frac{\partial c}{\partial t} = 0$), modèle de Greenshields, discrétisation et schémas d'Euler avant/arrière en espace, schéma de Lax-Friedrichs, conditions aux limites périodiques, puis régression polynomiale d'ordre 3 du diagramme fondamental expérimental ;
- **Partie IV — Simulation de Nagel-Schreckenberg (Q16–Q19)** : automate cellulaire à 4 étapes (accélération, décélération, aléa, déplacement), pas d'espace 7,5 m, pas de temps 1,2 s, conditions périodiques, formation d'embouteillages fantômes.

**Limite de la source** : le sujet a été extrait en texte brut ; les figures (cartographie, nuage de points, profils de concentration, affichages de `Route`) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur graphique n'est inventée.

## Partie II — Traitement des données expérimentales

### Q1
#### Solution
Jointure entre COMPTAGES et STATIONS sur la clé `id_station`, puis filtre sur le nom de la station ; on ne sélectionne que les cinq attributs demandés :

```sql
SELECT c.id_comptage, c.date, c.voie, c.q_exp, c.v_exp
FROM COMPTAGES c
JOIN STATIONS s ON c.id_station = s.id_station
WHERE s.nom = 'M8B';
```

(Équivalent en syntaxe ancienne : `SELECT ... FROM COMPTAGES, STATIONS WHERE COMPTAGES.id_station = STATIONS.id_station AND STATIONS.nom = 'M8B'`.)

### Q2
#### Solution
On regroupe les lignes par date et on somme les débits des trois voies (l'hypothèse de mesures synchronisées garantit trois lignes par date) :

```sql
SELECT date, SUM(q_exp) AS q_total
FROM COMPTAGES_M8B
GROUP BY date;
```

### Q3
#### Solution
La relation $c^{exp} = q^{exp}/v^{exp}$ de l'énoncé se calcule terme à terme sur les vecteurs (q en veh/h, v en km/h, donc c en veh/km, cohérent avec la figure 2) ; avec des vecteurs numpy, la division est élément par élément :

```python
def trace(q_exp, v_exp):
    c_exp = q_exp / v_exp      # division terme à terme de deux vecteurs numpy
    plot(c_exp, q_exp, "o")    # nuage de points du diagramme fondamental (c, q)
```

### Q4
#### Solution
Dans la boucle `while`, il faut décaler vers la droite l'élément qui dépasse `v` pour insérer `v` à sa place : les deux lignes manquantes sont celles de la **proposition 2**

```python
            v_exp[j] = v_exp[j-1]
            j = j-1
```

L'algorithme est le **tri par insertion** : on insère chaque élément `v = v_exp[i]` à sa place dans la partie déjà triée, et `v_exp[j] = v` termine l'insertion.

$$\boxed{\text{Proposition 2 ; algorithme : tri par insertion}}$$

Complexité (nombre de comparaisons de la boucle `while`) :

- **meilleur cas** : tableau déjà trié, la boucle n'est jamais exécutée → $O(n)$ avec $n = $ `nbmesures` ;
- **pire cas** : tableau trié en sens inverse, soit $1 + 2 + \dots + (n-1)$ comparaisons → $O(n^2)$.

**Pertinence du choix** : le tri par insertion est simple, en place, et linéaire sur un tableau déjà trié ou presque trié, ce qui convient si `nbmesures` reste modéré. En revanche, trier tout le tableau pour n'en extraire que la médiane n'est pas optimal pour de grands jeux de données : un tri en $O(n \log n)$ (tri fusion) ou un algorithme de sélection dédié (médiane par quickselect, $O(n)$ en moyenne) seraient préférables. Remarque : `v_exp[nbmesures//2]` renvoie la médiane exacte si `nbmesures` est impair ; si `nbmesures` est pair, c'est la valeur centrale supérieure (la médiane usuelle serait la moyenne des deux valeurs centrales).

### Q5
#### Solution
La fonction renvoie la médiane des vitesses : 30 km/h. Comme 30 km/h < 40 km/h : **la situation à la station M8B est congestionnée** (elle ne serait qualifiée de fluide que si la médiane dépassait 80 km/h).

## Partie III — Élaboration d'une première simulation du trafic routier (mécanique des fluides)

Dans toute cette partie, l'autoroute est assimilée à une seule voie ; $c(t,x)$ est en veh/m, $q(t,x)$ en veh/s, $v(t,x)$ en m/s, avec $q = c\,v$, $c \le c_{max} = 1/L_0$, et l'équation de conservation (1) :

$$\frac{\partial q}{\partial x} + \frac{\partial c}{\partial t} = 0$$

### Q6
#### Solution
Le tableau C rassemble les concentrations à tous les instants et toutes les positions discrétisés :

- indice de temps $i = 0, \dots, T_{emps}/dt$, soit $T_{emps}/dt + 1$ lignes ;
- indice d'espace $j = 0, \dots, L_a/dx$, soit $L_a/dx + 1$ colonnes.

$$\boxed{\dim C = \left(T_{emps}/dt + 1\right) \times \left(L_a/dx + 1\right)}$$

(Avec les conditions aux limites périodiques, la colonne $x = L_a$ est identifiée à la colonne $x = 0$ ; on peut alors ne stocker que $L_a/dx$ colonnes distinctes.)

### Q7
#### Solution
D'après le modèle de Greenshields (2), $v = v_{max}(1 - c/c_{max})$, et $q = c\,v$, d'où $q = v_{max}\,c\,(1 - c/c_{max})$ (en veh/s, avec c en veh/m et $v_{max}$ en m/s). Le calcul est vectoriel sur la ligne :

```python
def debit(v_max, c_max, C_ligne):
    Q = v_max * C_ligne * (1 - C_ligne / c_max)   # q = c * v, v = v_max(1 - c/c_max)
    return Q
```

### Q8
#### Solution
Spécification de la fonction `diagramme` :

```python
def diagramme(v_max, c_max, C, i):
    # v_max : flottant, vitesse maximale, en m/s
    # c_max : flottant, concentration maximale, en veh/m
    # C     : tableau 2D (nb_temps x nb_positions) de concentrations, en veh/m
    # i     : entier, indice de la ligne de C correspondant à l'instant t_i
    C_ligne = C[i, :]
    Q = debit(v_max, c_max, C_ligne)   # débits à l'instant t_i, en veh/s
    plot(C_ligne, Q, "o")              # diagramme fondamental q = f(c)
    return Q                           # vecteur Q des débits, en veh/s
```

Unités : $c$ en veh/m, $v_{max}$ en m/s, $q$ en veh/s. Pour comparer au nuage expérimental (figure 2, en veh/h et veh/km) : $q_{veh/h} = 3600\,q_{veh/s}$ et $c_{veh/km} = 1000\,c_{veh/m}$.

Allure : d'après (2),

$$q(c) = v_{max}\,c\left(1 - \frac{c}{c_{max}}\right)$$

c'est une **parabole concave**, nulle en $c = 0$ et en $c = c_{max}$, maximale en $c = c_{max}/2$ :

$$\boxed{q_{max} = \frac{v_{max}\,c_{max}}{4} \quad \text{pour} \quad c = \frac{c_{max}}{2}}$$

```text
q
↑            ___
│           /   \
│          /     \
│         /       \
└────────●─────────●────→ c
         0     c_max
```

**L'allure ne dépend pas de l'instant $t_i$** : la relation $q(c)$ de Greenshields est identique à chaque instant, seules les valeurs de la ligne $C_{i,:}$ changent ; tous les points se placent sur la même parabole.

### Q9
#### Solution
Spécification :

```python
def C_depart(dx, d1, d2, c1, c2, C):
    # dx, d1, d2 : flottants (m) ; c1, c2 : flottants (veh/m)
    # C : tableau 2D de zéros déjà alloué (T_emps/dt+1 lignes, La/dx+1 colonnes)
    # résultat : C renvoyé, avec la première ligne C[0, :] initialisée
```

Avec $x_j = j\,dx$ et les divisions entières $j_1 = d_1/dx$, $j_2 = d_2/dx$ :

$$\boxed{C_{0,j} = c_2 \quad \text{pour} \quad j_1 \le j < j_2}$$

$$\boxed{C_{0,j} = c_1 \quad \text{pour} \quad 0 \le j < j_1 \ \text{et} \ j_2 \le j \le L_a/dx}$$

Le créneau de concentration $c_2$ occupe les cellules d'indices $j \in \llbracket d_1/dx \,;\, d_2/dx \llbracket$ (division entière) ; toutes les autres cellules de la première ligne valent $c_1$.

### Q10
#### Solution
Schémas d'Euler avant pour les deux dérivées :

$$\frac{\partial q}{\partial x}(t_i, x_j) \approx \frac{Q_{j+1} - Q_j}{dx}$$

$$\frac{\partial c}{\partial t}(t_i, x_j) \approx \frac{C_{i+1,j} - C_{i,j}}{dt}$$

En reportant dans l'équation (1) :

$$\boxed{C_{i+1,j} = C_{i,j} - \frac{dt}{dx}\left(Q_{j+1} - Q_j\right)}$$

**C'est la proposition 2.**

### Q11
#### Solution
```python
def resolution(C, dt, dx, c_max, v_max):
    nb_t, nb_x = C.shape              # C : (T_emps/dt + 1) x (La/dx + 1)
    for i in range(nb_t - 1):
        Q = debit(v_max, c_max, C[i, :])          # débits à l'instant t_i
        for j in range(nb_x):
            j_suiv = (j + 1) % nb_x               # voisin de droite (périodique)
            C[i+1, j] = C[i, j] - (dt / dx) * (Q[j_suiv] - Q[j])
    return C
```

La condition aux limites périodique est rendue par le modulo : le voisin de droite de la dernière cellule ($x = L_a$) est la première cellule ($x = 0$). À chaque instant $t_i$, le vecteur Q est recalculé à partir de la ligne $C_{i,:}$ avant la boucle sur j.

### Q12
#### Solution
$Q_j$ est calculé par `debit` à partir de $C_{i,j}$ seul : les flèches partent donc des points de la ligne $i$ (déjà calculés) vers $C_{i+1,j}$.

```text
Euler AVANT en espace (Q_{j+1} - Q_j)/dx : C_{i+1,j} dépend de C_{i,j} et C_{i,j+1}

   C_{i,j}   ─────┐
                  ├──►  C_{i+1,j}
   C_{i,j+1} ─────┘
```

```text
Euler ARRIÈRE en espace (Q_j - Q_{j-1})/dx : C_{i+1,j} dépend de C_{i,j} et C_{i,j-1}

   C_{i,j}   ─────┐
                  ├──►  C_{i+1,j}
   C_{i,j-1} ─────┘
```

Sur la grille de la figure 3 : en Euler avant, deux flèches partent de $C_{i,j}$ (verticalement) et de $C_{i,j+1}$ (en diagonale) vers $C_{i+1,j}$ ; en Euler arrière, elles partent de $C_{i,j}$ et de $C_{i,j-1}$.

### Q13
#### Solution
Il faut prendre la dérivée spatiale **du côté d'où arrive l'information** (schéma « upwind ») : le sens de propagation de la perturbation est donné par le signe de la vitesse caractéristique $dq/dc$. Avec Greenshields,

$$\frac{dq}{dc} = v_{max}\left(1 - \frac{2c}{c_{max}}\right)$$

- **Cas 1** (concentrations faibles, $c < c_{max}/2$) : $dq/dc > 0$, le créneau se propage vers les $x$ croissants, l'information vient de la gauche → on utilise les points $j$ et $j-1$ : **Euler arrière en espace** (c'est bien celui avec lequel le cas 1 est stable, figure 6) ;
- **Cas 2** (concentrations fortes, $c > c_{max}/2$) : $dq/dc < 0$, le créneau se propage vers les $x$ décroissants, l'information vient de la droite → on utilise les points $j$ et $j+1$ : **Euler avant en espace** (figure 5).

Le choix inverse (mauvais sens) fait diverger la solution numérique (figures 5 et 6) : c'est la condition de stabilité de type CFL, qui impose de décentrer dans le sens opposé à la propagation.

### Q14
#### Solution
Schéma de Lax-Friedrichs : dérivée spatiale **centrée** et $C_{i,j}$ remplacé par la moyenne de ses voisins dans la dérivée temporelle :

$$\boxed{C_{i+1,j} = \frac{C_{i,j-1} + C_{i,j+1}}{2} - \frac{dt}{2\,dx}\left(Q_{j+1} - Q_{j-1}\right)}$$

Modifications de la fonction `resolution` (Q11) :

```python
def resolution_LF(C, dt, dx, c_max, v_max):
    nb_t, nb_x = C.shape
    for i in range(nb_t - 1):
        Q = debit(v_max, c_max, C[i, :])
        for j in range(nb_x):
            j_suiv = (j + 1) % nb_x               # périodicité
            j_prec = (j - 1) % nb_x
            C[i+1, j] = 0.5 * (C[i, j_prec] + C[i, j_suiv]) \
                        - (dt / (2 * dx)) * (Q[j_suiv] - Q[j_prec])
    return C
```

La ligne $i+1$ n'est calculée qu'à partir de la ligne $i$ (non modifiée), le calcul reste simultané ; le modulo réalise les conditions périodiques aux deux extrémités.

### Q15
#### Solution
Seul le calcul du vecteur Q change : il faut remplacer le modèle de Greenshields `debit(v_max, c_max, C_ligne)` par le **diagramme fondamental expérimental** $q = a_3 c^3 + a_2 c^2 + a_1 c + a_0$. Concrètement :

- calculer une fois pour toutes les coefficients par `a0, a1, a2, a3 = regression(q_exp, c_exp)` ;
- les passer en argument de `resolution` (ou les déclarer globales) et remplacer l'appel `Q = debit(v_max, c_max, C[i, :])` par :

```python
Q = a0 + a1 * C[i, :] + a2 * C[i, :]**2 + a3 * C[i, :]**3
```

Le reste de `resolution` (relation de récurrence de Q10, boucles, conditions aux limites périodiques) est **inchangé** : seule la loi $q(c)$ liant le débit à la concentration est modifiée.

## Partie IV — Deuxième simulation du trafic routier : simulation de Nagel-Schreckenberg (NaSch)

### Q16
#### Solution
Le pas d'espace doit représenter la place occupée par un véhicule sur la voie : longueur moyenne d'une voiture (environ 4,5 m) à laquelle on ajoute une marge de sécurité, d'où la valeur standard **pas_x = 7,5 m** : une cellule correspond à l'emplacement d'une voiture.

Conversion de 130 km/h en cellules par pas de temps (pas_t = 1,2 s) :

$$130\ \text{km/h} = \frac{130}{3{,}6} \approx 36{,}1\ \text{m/s}$$

$$d = 36{,}1 \times 1{,}2 \approx 43{,}3\ \text{m parcourus par pas de temps}$$

$$\boxed{v_{max} = \left\lceil \frac{43{,}3}{7{,}5} \right\rceil = \lceil 5{,}78 \rceil = 6 \ \text{cellules par pas de temps}}$$

### Q17
#### Solution
```python
from numpy import *
from numpy.random import rand

def maj(Route, Vitesses, p, vmax, i):
    nb_cellules = Route.shape[1]
    Vitesses_suivantes = zeros(nb_cellules, dtype=int)
    for j in range(nb_cellules):
        if Route[i, j] == 1:                  # seules les cellules occupées
            v = Vitesses[i, j]
            d = distance(Route, i, j)         # distance au véhicule précédent
            v = min(v + 1, vmax)              # étape 1 : accélération
            v = min(v, d - 1)                 # étape 2 : décélération
            if rand() < p:                    # étape 3 : facteur aléatoire
                v = max(v - 1, 0)
            Vitesses_suivantes[j] = v
    return Vitesses_suivantes
```

Les cellules non occupées conservent la vitesse 0.

### Q18
#### Solution
```python
def deplacement(Vitesses, Route, Vitesses_suivantes, i):
    nb_cellules = Route.shape[1]
    Route[i+1, :] = 0
    Vitesses[i+1, :] = 0
    for j in range(nb_cellules):
        if Route[i, j] == 1:
            v = Vitesses_suivantes[j]
            j_new = (j + v) % nb_cellules     # déplacement + condition périodique
            Route[i+1, j_new] = 1
            Vitesses[i+1, j_new] = v
    return Route, Vitesses
```

La mise à jour est **simultanée** : on lit la ligne $i$ et on écrit la ligne $i+1$ ; le modulo réalise la condition périodique (un véhicule sortant en $x = L_a$ réapparaît en $x = 0$ avec la même vitesse). Le plafonnement $v \le d-1$ de l'étape 2 garantit qu'aucun chevauchement de véhicules n'apparaît.

### Q19
#### Solution
Sur les figures 9 et 10, un point noir correspond à une cellule occupée (`Route[i,j] = 1`). On y observe des **amas de points noirs qui persistent sur plusieurs pas de temps successifs** et se propagent le long de la route : une zone de forte concentration où les véhicules sont arrêtés ou quasi arrêtés. C'est la signature d'un **embouteillage fantôme**, né d'une petite fluctuation aléatoire (étape 3, probabilité $p$) et amplifié par les étapes 1 et 2 : la formation d'un embouteillage a donc bien été simulée.

Pour rapprocher la simulation des résultats expérimentaux, on peut agir sur :

- la **densité initiale** (concentration $c_0$, c'est-à-dire le nombre de véhicules placés au départ) ;
- la **probabilité $p$** de freinage aléatoire (comportement des conducteurs) ;
- la **vitesse maximale** $v_{max}$, les **pas** `pas_x` et `pas_t` (discrétisation espace/temps), la **longueur** $L_a$ de la route et la **durée** `Temps` de l'étude.

En calant notamment $c_0$, $p$ et les pas sur le diagramme fondamental expérimental (débit maximal, concentration critique), la simulation reproduit quantitativement les mesures de la station M8B.

## Bilan

- **Partie II (données)** : SQL (jointure sur `id_station` + `WHERE`, agrégation `GROUP BY date` + `SUM(q_exp)`), $c^{exp} = q^{exp}/v^{exp}$ terme à terme puis `plot(c_exp, q_exp, "o")` ; tri par insertion (proposition 2, $O(n)$ au mieux, $O(n^2)$ au pire) pour la médiane ; médiane 30 km/h < 40 km/h → **situation congestionnée** (Q1–Q5).
- **Partie III (fluide)** : EDP de conservation $\frac{\partial q}{\partial x} + \frac{\partial c}{\partial t} = 0$ ; Greenshields $q = v_{max}\,c\,(1 - c/c_{max})$, parabole de maximum $v_{max}c_{max}/4$ en $c_{max}/2$, allure indépendante du temps ; récurrence d'Euler avant $C_{i+1,j} = C_{i,j} - \frac{dt}{dx}(Q_{j+1} - Q_j)$ (proposition 2) ; choix du schéma selon le signe de $\frac{dq}{dc} = v_{max}(1 - 2c/c_{max})$ (schéma upwind : arrière si $c < c_{max}/2$, avant si $c > c_{max}/2$) ; Lax-Friedrichs = spatial centré + moyenne des voisins ; pour le diagramme expérimental, remplacer seulement $q(c)$ par $a_3c^3 + a_2c^2 + a_1c + a_0$ (Q6–Q15).
- **Partie IV (NaSch)** : pas_x = 7,5 m (une voiture + marge), 130 km/h = 36,1 m/s → 43,3 m par pas de 1,2 s → $v_{max} = \lceil 5{,}78 \rceil = 6$ cellules/pas ; quatre étapes (accélération `min(v+1, vmax)`, décélération `min(v, d-1)`, aléa `rand() < p` avec `max(v-1, 0)`, déplacement simultané `j_new = (j+v) mod nb_cellules`) ; les figures 9–10 montrent les embouteillages fantômes ; paramètres de calage : $c_0$, $p$, $v_{max}$, pas, $L_a$, `Temps` (Q16–Q19).
- **Limites** : les figures du sujet sont extraites en images sans texte (figures 1, 2, 5, 6, 7, 9, 10) → méthodes données, réponses déduites du texte et des formules ; aucune valeur graphique inventée.
