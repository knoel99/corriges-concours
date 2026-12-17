# CCINP PSI — Informatique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière PSI, session 2017 (PSIIN07, vendredi 5 mai 2017, 8 h – 11 h, soit **3 h** ; calculatrices et documentation interdites). Le sujet doit être traité en **Python** : les syntaxes utiles sont rappelées en annexe 2 (`from numpy import *`, listes `L=[1,2,3]`, vecteurs `v=array([1,2,3])`, matrices `M=array(([1,2,3],[3,4,5]))`, `zeros((2,3))`, `T.shape`, `plot(x,y,"o")`). Le sujet comporte 15 pages de texte et 2 pages d'annexes (annexe 1 : algorithme de NaSch ; annexe 2 : rappels Python), en quatre parties et **19 questions** ; la partie I est introductive (objectifs, sans question).

**Thème** : étude de la capacité et de la congestion de l'autoroute A7 — tronçon de 8,5 km à 3 voies sans entrée ni sortie, un seul sens étudié, équipé de stations de mesure RAD (boucles doubles : débit $q^{exp}$ et vitesse $v^{exp}$ toutes les 6 min) de M8A à M8P ; l'étude se focalise sur la station **M8B**.

**Découpage et notions mobilisées** :

- **Partie II — Traitement des données expérimentales (Q1–Q5)** : SQL (jointure, `GROUP BY`/`SUM`), relation fondamentale $q = c\,v$ et unités, vecteurs numpy, tracé `plot`, médiane et tri par insertion ;
- **Partie III — Première simulation par mécanique des fluides (Q6–Q15)** : EDP de conservation $\frac{\partial q}{\partial x} + \frac{\partial c}{\partial t} = 0$, modèle de Greenshields, discrétisation, schémas d'Euler avant/arrière/centré, stabilité et schéma upwind, schéma de Lax-Friedrichs, conditions aux limites périodiques, régression polynomiale ;
- **Partie IV — Simulation de Nagel-Schreckenberg (Q16–Q19)** : automate cellulaire à 4 étapes, discrétisation espace/temps (7,5 m ; 1,2 s), conversion d'unités, conditions périodiques, embouteillages fantômes.

**Difficulté et gestion du temps** : 3 h pour 19 questions, soit environ 9 minutes par question en moyenne — avancer sans s'arrêter, les questions courtes rapportent vite. **Questions abordables à ne pas manquer** : Q1–Q3 (SQL et tracé directs), Q5 (lecture de seuil), Q7 (formule vectorisée), Q10 (QCM par le calcul), Q16 (conversion d'unités). Ne pas rester bloqué sur Q12–Q14 (schémas) si la récurrence de Q10 est trouvée : Q13–Q14 s'appuient dessus.

**Limite de la source** : le sujet a été extrait en texte brut ; les figures (cartographie, nuage de points, profils de concentration, affichages de `Route`) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur graphique n'est inventée.

## Partie II — Traitement des données expérimentales

Cette partie exploite une base simplifiée à deux tables : STATIONS (`id_station` clé primaire, `nom`, `nombre_voies`) et COMPTAGES (`id_comptage`, `id_station`, `date`, `voie`, `q_exp`, `v_exp`). **Rappel de cours** : en SQL, une jointure se fait sur l'égalité des clés (`JOIN ... ON` ou produit avec `WHERE`), et une agrégation se fait avec `GROUP BY attribut` combiné à une fonction d'agrégation (`SUM`, `AVG`, `COUNT`). La relation fondamentale du trafic est $q = c \times v$ ; avec q en veh/h et v en km/h, c s'exprime en veh/km. En numpy, la division de deux vecteurs est **terme à terme** (attention : sur des listes Python, `/` n'existe pas — il faut des `array`).

### Q1
> [!INDICATION]
> Quelles tables faut-il joindre, et sur quelle égalité de clés ? Quel filtre `WHERE` sélectionne la station M8B ?

> [!INDICATION]
> Ne sélectionner que les cinq attributs demandés (id comptage, date, voie, q_exp, v_exp).

#### Solution
Jointure entre COMPTAGES et STATIONS sur `id_station`, filtre sur le nom, projection des cinq attributs :

```sql
SELECT c.id_comptage, c.date, c.voie, c.q_exp, c.v_exp
FROM COMPTAGES c
JOIN STATIONS s ON c.id_station = s.id_station
WHERE s.nom = 'M8B';
```

(Équivalent en syntaxe ancienne : `SELECT ... FROM COMPTAGES, STATIONS WHERE COMPTAGES.id_station = STATIONS.id_station AND STATIONS.nom = 'M8B'`.)

> [!METHODE]
> Pour « les enregistrements d'une table qui satisfont une condition sur une autre table » : jointure sur la clé étrangère, puis `WHERE`.

### Q2
> [!INDICATION]
> On veut une seule ligne par date : quelle clause d'agrégation groupe les lignes ? Quelle fonction somme les débits des trois voies ?

#### Solution
`GROUP BY date` regroupe les trois lignes synchronisées de chaque enregistrement, et `SUM(q_exp)` en fait la somme :

```sql
SELECT date, SUM(q_exp) AS q_total
FROM COMPTAGES_M8B
GROUP BY date;
```

> [!PIEGE]
> Sans `GROUP BY date`, `SUM(q_exp)` ne renverrait qu'une seule ligne (la somme de toutes les dates) ; ne pas confondre avec la moyenne des vitesses, qui n'est pas demandée ici.

### Q3
> [!INDICATION]
> L'énoncé donne la relation $c^{exp} = q^{exp}/v^{exp}$ : sur quels tableaux porte-t-elle, et comment la rendre terme à terme en numpy ? Quelle fonction de l'annexe 2 trace le nuage de points ?

#### Solution
```python
def trace(q_exp, v_exp):
    c_exp = q_exp / v_exp      # division terme à terme de deux vecteurs numpy
    plot(c_exp, q_exp, "o")    # nuage de points du diagramme fondamental (c, q)
```

q est en veh/h et v en km/h, donc c_exp est en veh/km, cohérent avec l'axe des abscisses de la figure 2 (0 à 200 veh/km).

> [!PIEGE]
> `q_exp / v_exp` exige des vecteurs numpy (`array`), pas des listes Python : sur des listes, l'opérateur `/` lève une erreur. Convertir au besoin avec `array(...)`.

### Q4
> [!INDICATION]
> Reconnaître l'algorithme : on prend `v = v_exp[i]` et on le fait « remonter » vers la gauche tant que l'élément à sa gauche est plus grand. Quel déplacement d'élément réalise ce décalage ?

> [!INDICATION]
> Pour la complexité, compter les comparaisons de la boucle `while` dans le meilleur cas (tableau déjà trié) et dans le pire cas (tableau trié en sens inverse).

#### Solution
Les deux lignes manquantes sont celles de la **proposition 2** :

```python
            v_exp[j] = v_exp[j-1]
            j = j-1
```

On décale `v_exp[j-1]` vers la droite (position j) tant qu'il est supérieur à `v`, puis `v_exp[j] = v` insère `v` : c'est le **tri par insertion**.

$$\boxed{\text{Proposition 2 ; algorithme : tri par insertion}}$$

Complexité (comparaisons de la boucle `while`) :

- **meilleur cas** (tableau déjà trié) : la boucle n'est jamais exécutée, $n-1$ comparaisons → $O(n)$ ;
- **pire cas** (tableau trié en sens inverse) : $1 + 2 + \dots + (n-1) = \frac{n(n-1)}{2}$ comparaisons → $O(n^2)$.

**Pertinence** : le tri par insertion est simple, en place, et linéaire sur un tableau trié ou presque trié — acceptable ici si `nbmesures` est modéré. Mais trier tout le tableau pour n'en extraire que la médiane n'est pas optimal : un tri en $O(n\log n)$ (tri fusion) ou un algorithme de sélection (quickselect, $O(n)$ en moyenne) seraient meilleurs pour de grandes données. Remarque : `v_exp[nbmesures//2]` est la médiane exacte si `nbmesures` est impair ; si `nbmesures` est pair, c'est la valeur centrale supérieure (la médiane usuelle serait la moyenne des deux valeurs centrales).

> [!METHODE]
> Tri par insertion : complexité $O(n)$ au mieux, $O(n^2)$ au pire — à réserver aux petits tableaux ou aux tableaux presque triés.

### Q5
> [!INDICATION]
> La fonction renvoie la médiane des vitesses. Quelles sont les deux seuils définis dans l'énoncé, et dans quelle catégorie tombe 30 km/h ?

#### Solution
Seuils de l'énoncé : vitesse < 40 km/h → **congestionné** ; vitesse > 80 km/h → **fluide**. La médiane vaut 30 km/h < 40 km/h :

$$\boxed{\text{La situation à la station M8B est congestionnée}}$$

## Partie III — Élaboration d'une première simulation du trafic routier (mécanique des fluides)

Cette partie passe au modèle continu : l'autoroute est une seule voie, $c(t,x)$ en veh/m, $q(t,x)$ en veh/s, $v(t,x)$ en m/s, avec $q = c\,v$ et $c \le c_{max} = 1/L_0$. **Rappel de cours** : le bilan de conservation des véhicules sur $[x, x+dx] \times [t, t+dt]$ (pas de perte ni de création) donne l'EDP $\frac{\partial q}{\partial x} + \frac{\partial c}{\partial t} = 0$. Le modèle de Greenshields (2) ferme le système : $v = v_{max}(1 - c/c_{max})$, d'où $q = v_{max}\,c\,(1 - c/c_{max})$. Pour résoudre numériquement : discrétisation $t_i = i\,dt$, $x_j = j\,dx$, et schémas d'Euler (avant : $\frac{f_{j+1}-f_j}{dx}$ ; arrière : $\frac{f_j - f_{j-1}}{dx}$ ; centré : $\frac{f_{j+1}-f_{j-1}}{2dx}$).

### Q6
> [!INDICATION]
> Quelles valeurs prend l'indice de temps i (de 0 à ?) ? Quelles valeurs prend l'indice d'espace j (de 0 à ?) ? Quelles dimensions pour C = tableau des $C_{i,j}$ ?

#### Solution
- $i = 0, \dots, T_{emps}/dt$ → $T_{emps}/dt + 1$ lignes ;
- $j = 0, \dots, L_a/dx$ → $L_a/dx + 1$ colonnes.

$$\boxed{\dim C = \left(T_{emps}/dt + 1\right) \times \left(L_a/dx + 1\right)}$$

(Avec les conditions périodiques, la colonne $x = L_a$ est identifiée à $x = 0$ ; on peut ne stocker que $L_a/dx$ colonnes distinctes.)

### Q7
> [!INDICATION]
> Combiner $q = c\,v$ et la relation de Greenshields (2) pour exprimer q en fonction de c seul. Le calcul porte sur toute la ligne `C_ligne` : comment le vectoriser avec numpy ?

#### Solution
$q = c\,v$ avec $v = v_{max}(1 - c/c_{max})$ donne $q = v_{max}\,c\,(1 - c/c_{max})$ :

```python
def debit(v_max, c_max, C_ligne):
    Q = v_max * C_ligne * (1 - C_ligne / c_max)   # q = c * v, v = v_max(1 - c/c_max)
    return Q
```

Unités : c en veh/m, $v_{max}$ en m/s, donc Q en veh/s.

### Q8
> [!INDICATION]
> Quels arguments faut-il pour désigner « une ligne de C » (l'instant $t_i$) et appeler `debit` ? Préciser le type de chacun et ses unités SI. Que renvoie la fonction ?

> [!INDICATION]
> Pour l'allure : $q(c) = v_{max}\,c\,(1 - c/c_{max})$ — reconnaître la courbe, ses zéros, son sommet. La relation dépend-elle du temps ?

#### Solution
Spécification :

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

Unités : $c$ en veh/m, $v_{max}$ en m/s, $q$ en veh/s ; pour comparer au nuage expérimental (veh/h, veh/km) : $q_{veh/h} = 3600\,q_{veh/s}$ et $c_{veh/km} = 1000\,c_{veh/m}$.

Allure :

$$q(c) = v_{max}\,c\left(1 - \frac{c}{c_{max}}\right)$$

parabole concave, nulle en $c = 0$ et $c = c_{max}$, de sommet :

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

**L'allure ne dépend pas de $t_i$** : la loi $q(c)$ est la même à chaque instant, seules les valeurs de $C_{i,:}$ changent ; tous les points tombent sur la même parabole.

> [!METHODE]
> Diagramme fondamental de Greenshields : parabole $q = v_{max}c(1-c/c_{max})$, capacité $q_{max} = v_{max}c_{max}/4$ atteinte à $c_{max}/2$ (concentration critique).

### Q9
> [!INDICATION]
> $x_j = j\,dx$ ; la zone à $c_2$ est $d_1 \le x_j < d_2$. Quelles valeurs de j cela donne-t-il, avec la division entière de l'énoncé ? Quelles valeurs de j pour $c_1$ ?

#### Solution
Spécification :

```python
def C_depart(dx, d1, d2, c1, c2, C):
    # dx, d1, d2 : flottants (m) ; c1, c2 : flottants (veh/m)
    # C : tableau 2D de zéros déjà alloué (T_emps/dt+1 lignes, La/dx+1 colonnes)
    # résultat : C renvoyé, première ligne C[0, :] initialisée
```

Avec $j_1 = d_1/dx$ et $j_2 = d_2/dx$ (divisions entières) :

$$\boxed{C_{0,j} = c_2 \quad \text{pour} \quad j_1 \le j < j_2}$$

$$\boxed{C_{0,j} = c_1 \quad \text{pour} \quad 0 \le j < j_1 \ \text{et} \ j_2 \le j \le L_a/dx}$$

Le créneau $[d_1, d_2[$ correspond aux cellules d'indices $j \in \llbracket d_1/dx \,;\, d_2/dx \llbracket$.

### Q10
> [!INDICATION]
> Écrire les deux dérivées de (1) en Euler avant (définitions rappelées dans l'énoncé), reporter dans $\frac{\partial q}{\partial x} + \frac{\partial c}{\partial t} = 0$, isoler $C_{i+1,j}$.

> [!INDICATION]
> Comparer la relation obtenue aux quatre propositions : laquelle a $(Q_{j+1} - Q_j)$ au numérateur et $dt/dx$ en facteur ?

#### Solution
Euler avant des deux côtés :

$$\frac{\partial q}{\partial x}(t_i, x_j) \approx \frac{Q_{j+1} - Q_j}{dx}$$

$$\frac{\partial c}{\partial t}(t_i, x_j) \approx \frac{C_{i+1,j} - C_{i,j}}{dt}$$

Dans (1) :

$$\boxed{C_{i+1,j} = C_{i,j} - \frac{dt}{dx}\left(Q_{j+1} - Q_j\right)}$$

**C'est la proposition 2.**

> [!PIEGE]
> La proposition 1 a le bon signe de $Q_{j+1}-Q_j$ mais inversé ; la proposition 3 échange dt et dx ; la proposition 4 utilise $Q_{j-1}$ (ce sera le schéma arrière, pas « avant »).

### Q11
> [!INDICATION]
> Structure : boucle sur les temps i ; à chaque instant, recalculer Q = debit(...) sur la ligne C[i, :] ; boucle sur j avec la récurrence de Q10. Comment rendre périodique le voisin de droite de la dernière cellule ?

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

Le modulo rend la condition périodique : le voisin de droite de $x = L_a$ est $x = 0$. Q est recalculé à chaque instant à partir de la ligne courante.

> [!PIEGE]
> Oublier le modulo (ou la périodicité) fait « sortir » les véhicules en bout de route au lieu de les réinjecter en entrée ; et ne pas recalculer Q à chaque i fige le débit à sa valeur initiale.

### Q12
> [!INDICATION]
> $Q_j$ ne dépend que de $C_{i,j}$ (via `debit`) : les flèches partent donc de la ligne i. Euler avant en espace utilise $Q_{j+1}$ et $Q_j$, donc quels points de la grille ? Euler arrière utilise $Q_j$ et $Q_{j-1}$, donc lesquels ?

#### Solution
```text
Euler AVANT en espace : C_{i+1,j} dépend de C_{i,j} et C_{i,j+1}

   C_{i,j}   ─────┐
                  ├──►  C_{i+1,j}
   C_{i,j+1} ─────┘
```

```text
Euler ARRIÈRE en espace : C_{i+1,j} dépend de C_{i,j} et C_{i,j-1}

   C_{i,j}   ─────┐
                  ├──►  C_{i+1,j}
   C_{i,j-1} ─────┘
```

Sur la grille de la figure 3 : en Euler avant, flèches de $C_{i,j}$ (verticale) et de $C_{i,j+1}$ (diagonale) vers $C_{i+1,j}$ ; en Euler arrière, flèches de $C_{i,j}$ et de $C_{i,j-1}$.

### Q13
> [!INDICATION]
> Le bon schéma est celui qui prend l'information du côté d'où vient la perturbation (schéma upwind). Quel est le sens de propagation de l'onde ? Le chercher via le signe de la vitesse caractéristique $dq/dc$.

> [!INDICATION]
> Avec Greenshields, calculer $dq/dc$ et discuter son signe selon que $c < c_{max}/2$ (cas 1, concentrations faibles) ou $c > c_{max}/2$ (cas 2, concentrations fortes). Quel point de la grille est alors « amont » ?

#### Solution
$$\frac{dq}{dc} = v_{max}\left(1 - \frac{2c}{c_{max}}\right)$$

- **Cas 1** ($c < c_{max}/2$, concentrations faibles $c_{1b}, c_{2b}$) : $dq/dc > 0$, l'onde va vers les $x$ croissants (le créneau se déplace à droite), l'information vient de la gauche → points $j$ et $j-1$ : **Euler arrière en espace**, qui stabilise le cas 1 (figure 6) ;
- **Cas 2** ($c > c_{max}/2$, concentrations fortes $c_{1h}, c_{2h}$) : $dq/dc < 0$, l'onde va vers les $x$ décroissants, l'information vient de la droite → points $j$ et $j+1$ : **Euler avant en espace**, qui stabilise le cas 2 (figure 5).

L'autre choix fait diverger (figures 5 et 6) : c'est la condition de stabilité de type CFL, qui impose de décentrer **à contre-courant** de la propagation.

> [!METHODE]
> Règle upwind : pour $\partial_t c + a\,\partial_x c = 0$, si $a > 0$ on discrétise $\partial_x$ en arrière, si $a < 0$ en avant. Ici $a = dq/dc$ ; le signe de $dq/dc$ change en la concentration critique $c_{max}/2$.

### Q14
> [!INDICATION]
> Lax-Friedrichs = dérivée spatiale centrée ($Q_{j+1} - Q_{j-1}$ sur $2dx$) + $C_{i,j}$ remplacé par la moyenne $(C_{i,j-1} + C_{i,j+1})/2$ dans la dérivée temporelle. Quelles lignes du code de Q11 sont modifiées ?

#### Solution
$$\boxed{C_{i+1,j} = \frac{C_{i,j-1} + C_{i,j+1}}{2} - \frac{dt}{2\,dx}\left(Q_{j+1} - Q_{j-1}\right)}$$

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

Seules les deux lignes du corps de la boucle sur j changent (différence centrée et moyenne des voisins) ; le modulo conserve les conditions périodiques. La ligne $i+1$ n'est lue qu'à partir de la ligne $i$, le calcul reste simultané.

> [!PIEGE]
> Ne pas oublier le facteur 2 au dénominateur ($2dx$) ni le 0,5 de la moyenne ; et ne pas lire la ligne $i+1$ en cours de remplissage (ici on ne lit que la ligne $i$, donc pas de problème).

### Q15
> [!INDICATION]
> Dans `resolution`, un seul endroit calcule q à partir de c : l'appel à `debit`. Que devient ce calcul si q(c) est le polynôme $a_3c^3 + a_2c^2 + a_1c + a_0$ ? D'où viennent les $a_i$ ?

#### Solution
Seul le calcul de Q change ; tout le reste (récurrence, boucles, périodicité) est inchangé. On calcule une fois pour toutes `a0, a1, a2, a3 = regression(q_exp, c_exp)`, on passe ces coefficients à `resolution`, et on remplace `Q = debit(v_max, c_max, C[i, :])` par :

```python
Q = a0 + a1 * C[i, :] + a2 * C[i, :]**2 + a3 * C[i, :]**3
```

La relation de récurrence de Q10 (ou le schéma de Lax-Friedrichs de Q14) s'applique ensuite inchangée avec ce nouveau Q.

#### Compléments de cours — Partie III (modèle continu et schémas numériques)

**Bilan de conservation.** Sur $[x, x+dx] \times [t, t+dt]$, la variation du nombre de véhicules égale le flux entrant moins le flux sortant, d'où $\frac{\partial c}{\partial t} + \frac{\partial q}{\partial x} = 0$ (équation (1)). C'est une équation de transport non linéaire une fois $q = q(c)$ choisie.

**Greenshields.** $v = v_{max}(1 - c/c_{max})$ (linéaire, de $v_{max}$ à $c=0$ à 0 à $c=c_{max}$), d'où $q(c) = v_{max}c(1-c/c_{max})$ : parabole, capacité $q_{max} = v_{max}c_{max}/4$ à la concentration critique $c_{max}/2$. La vitesse de l'onde (caractéristique) est $dq/dc = v_{max}(1-2c/c_{max})$ : positive en dessous de $c_{max}/2$, négative au-dessus — c'est ce qui fixe le sens de propagation des perturbations (Q13).

**Schémas d'Euler.** Avant : $\frac{f_{j+1}-f_j}{dx}$ ; arrière : $\frac{f_j-f_{j-1}}{dx}$ ; centré : $\frac{f_{j+1}-f_{j-1}}{2dx}$. En temps, Euler avant donne $C_{i+1,j}$ en fonction de la ligne $i$ (schéma explicite). La stabilité impose de décentrer en espace **à contre-courant** (upwind) : le point utilisé doit être du côté d'où arrive l'information ; c'est la condition CFL, qui limite aussi le pas de temps ($dt/dx$ assez petit).

**Lax-Friedrichs.** $C_{i+1,j} = \frac{C_{i,j-1}+C_{i,j+1}}{2} - \frac{dt}{2dx}(Q_{j+1}-Q_{j-1})$ : le terme de moyenne ajoute une diffusion numérique qui stabilise le schéma centré, au prix d'un lissage des fronts. Il fonctionne quel que soit le sens de propagation, d'où son intérêt ici (Q14, figure 7).

**Conditions aux limites périodiques.** Le domaine est un anneau : le voisin de droite de $x=L_a$ est $x=0$. En Python, l'indice `(j+1) % nb_x` réalise ce bouclage simplement.

**Régression polynomiale.** Pour remplacer le modèle théorique par le diagramme expérimental, on ajuste $q = a_3c^3+a_2c^2+a_1c+a_0$ sur les points $(c^{exp}, q^{exp})$ (moindres carrés, fonction `regression` fournie) ; dans la simulation, seule l'évaluation de $q(c)$ change (Q15).

## Partie IV — Deuxième simulation du trafic routier : Nagel-Schreckenberg (NaSch)

Cette partie change de modélisation : au lieu d'un fluide continu, un **automate cellulaire** décrit chaque véhicule individuellement. **Rappel de cours** : la route est découpée en `nb_cellules` cellules de `pas_x = 7,5` m ; le temps est découpé en pas de `pas_t = 1,2` s (temps de réaction du conducteur) ; chaque véhicule a une position $X_n$ (cellule) et une vitesse entière $v_n \in \llbracket 0, v_{max} \rrbracket$ en cellules par pas de temps. L'algorithme de NaSch (annexe 1) enchaîne 4 étapes à chaque pas de temps : (1) accélération `v → min(v+1, vmax)` ; (2) décélération `v → min(v, d_n - 1)` où $d_n$ est la distance au véhicule précédent ; (3) aléa : avec probabilité p, `v → max(v-1, 0)` ; (4) déplacement simultané `X_n → X_n + v_n`. Les conditions aux limites sont périodiques.

### Q16
> [!INDICATION]
> Justifier 7,5 m : à quoi correspond une cellule ? (longueur d'une voiture + marge de sécurité)

> [!INDICATION]
> Convertir 130 km/h en m/s, multiplier par pas_t = 1,2 s pour avoir la distance parcourue par pas de temps, diviser par pas_x = 7,5 m, et arrondir à l'entier supérieur.

#### Solution
Une cellule de 7,5 m représente la place occupée par un véhicule : longueur moyenne d'une voiture (environ 4,5 m) à laquelle on ajoute une marge (distance de sécurité), d'où le standard **pas_x = 7,5 m**.

Conversion :

$$130\ \text{km/h} = \frac{130}{3{,}6} \approx 36{,}1\ \text{m/s}$$

$$d = 36{,}1 \times 1{,}2 \approx 43{,}3\ \text{m par pas de temps}$$

$$\boxed{v_{max} = \left\lceil \frac{43{,}3}{7{,}5} \right\rceil = \lceil 5{,}78 \rceil = 6 \ \text{cellules par pas de temps}}$$

> [!PIEGE]
> L'arrondi est à l'**entier supérieur** (5,78 → 6, et non 5) : il faut pouvoir parcourir toute la distance correspondant à 130 km/h. Oublier la conversion km/h → m/s (facteur 3,6) est l'erreur classique.

### Q17
> [!INDICATION]
> Parcourir les cellules j de la ligne i ; ne traiter que les cellules occupées (`Route[i,j] == 1`). Appliquer dans l'ordre les étapes 1–3 de l'annexe 1 à la vitesse v, avec la distance d = `distance(Route, i, j)`.

> [!INDICATION]
> Quels `min` et `max` pour chaque étape ? (accélération : min(v+1, vmax) ; décélération : min(v, d-1) ; aléa : si rand() < p alors max(v-1, 0))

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

Les cellules non occupées gardent la vitesse 0.

> [!PIEGE]
> Étape 2 : c'est `d - 1` et non `d` (il faut laisser la cellule du véhicule précédent libre, sinon collision). Étape 3 : `max(v-1, 0)` interdit la marche arrière (pas de vitesse négative).

### Q18
> [!INDICATION]
> Remettre à zéro la ligne i+1 de Route et de Vitesses, puis, pour chaque véhicule de la ligne i, calculer sa nouvelle position et y écrire 1 et sa vitesse. Comment rendre le déplacement périodique ?

> [!INDICATION]
> La mise à jour doit être simultanée : lire la ligne i, écrire la ligne i+1 (jamais la ligne i+1 en cours de lecture). La nouvelle position est j + v, ramenée dans la route par un modulo.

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

Le modulo réalise la condition périodique : un véhicule sortant en $x = L_a$ réapparaît en $x = 0$ avec la même vitesse. Le plafonnement $v \le d-1$ garantit qu'aucun chevauchement n'apparaît.

> [!METHODE]
> Mise à jour simultanée d'un automate cellulaire : calculer toutes les nouvelles valeurs à partir de l'état ancien (ici dans `Vitesses_suivantes`), puis déplacer en une seule passe — comme les étapes 1–3 puis 4 de NaSch.

### Q19
> [!INDICATION]
> Rappel de l'énoncé : sur les figures, les points noirs sont les valeurs 1 de Route. Que signifient des amas de points noirs persistants sur plusieurs pas de temps successifs ? (véhicules arrêtés, zone dense = embouteillage)

> [!INDICATION]
> Pour le calage expérimental : quels paramètres du modèle règlent la densité, le comportement des conducteurs, la discrétisation ?

#### Solution
Un point noir = cellule occupée (`Route[i,j] = 1`). Sur les figures 9 et 10, on observe des **amas de points noirs persistants sur plusieurs pas de temps** et se propageant : une zone de forte concentration où les véhicules sont arrêtés ou quasi arrêtés. C'est la signature d'un **embouteillage fantôme**, parti d'une petite fluctuation (étape 3, probabilité $p$) et amplifié par les étapes 1–2 : la formation d'un embouteillage est donc bien simulée.

Paramètres sur lesquels agir pour se rapprocher des résultats expérimentaux :

- la **densité initiale** (concentration $c_0$ : nombre de véhicules placés au départ) ;
- la **probabilité $p$** de freinage aléatoire (comportement des conducteurs) ;
- la **vitesse maximale** $v_{max}$, les **pas** `pas_x` et `pas_t`, la **longueur** $L_a$ et la **durée** `Temps`.

En calant $c_0$, $p$ et les pas sur le diagramme fondamental expérimental de M8B (débit maximal, concentration critique), la simulation reproduit quantitativement les mesures.

#### Compléments de cours — Partie IV (automate cellulaire NaSch)

**Discrétisation.** Une cellule de `pas_x = 7,5` m = un « emplacement de voiture » (longueur + marge). Un pas de temps `pas_t = 1,2` s = temps de réaction du conducteur. Une vitesse de v cellules/pas correspond à v × pas_x m parcourus en pas_t s ; d'où la conversion de Q16 (130 km/h → 6 cellules/pas).

**Les 4 étapes de NaSch** (annexe 1), exécutées dans l'ordre à chaque pas de temps et pour chaque véhicule :
1. accélération : $v_n \to \min(v_n + 1, v_{max})$ ;
2. décélération (sécurité) : $v_n \to \min(v_n, d_n - 1)$ ;
3. aléa : si `rand() < p`, $v_n \to \max(v_n - 1, 0)$ ;
4. déplacement simultané : $X_n \to X_n + v_n$.

**Structures de données.** `Route[i, j]` ∈ {0, 1} (occupation), `Vitesses[i, j]` (vitesse si occupée, 0 sinon), `Vitesses_suivantes[j]` (vitesses calculées au pas i+1 avant déplacement). La fonction `distance(Route, i, j)` renvoie la distance $d_n$ au véhicule précédent (avec bouclage périodique).

**Conditions périodiques et simultanéité.** Le modulo `(j + v) % nb_cellules` boucle la route en anneau ; le déplacement se fait en une passe à partir de l'état ancien, ce qui réalise la mise à jour simultanée de tous les véhicules (sinon un véhicule « doublerait » artificiellement dans le même pas).

**Phénomène simulé.** À forte densité, une petite fluctuation de vitesse (étape 3) crée un ralentissement local qui s'amplifie et remonte le trafic : l'**embouteillage fantôme** (figures 9 et 10). Le calage sur les données réelles se fait via la densité initiale $c_0$, la probabilité $p$ et les pas de discrétisation.

## Bilan

**Méthodes à retenir** :

- **SQL et données** : jointure sur clé étrangère + `WHERE` (Q1), `GROUP BY` + `SUM` pour agréger les voies synchronisées (Q2), relation $c^{exp} = q^{exp}/v^{exp}$ terme à terme sur des vecteurs numpy puis `plot(c_exp, q_exp, "o")` (Q3), tri par insertion pour la médiane — $O(n)$ au mieux, $O(n^2)$ au pire (Q4), seuils de congestion 40/80 km/h (Q5) ;
- **Modèle fluide** : EDP $\frac{\partial q}{\partial x} + \frac{\partial c}{\partial t} = 0$, Greenshields $q = v_{max}c(1-c/c_{max})$ (parabole, capacité $v_{max}c_{max}/4$ en $c_{max}/2$, allure indépendante du temps) (Q6–Q8) ; Euler avant en temps et en espace : $C_{i+1,j} = C_{i,j} - \frac{dt}{dx}(Q_{j+1}-Q_j)$ (Q10–Q11) ; choix du schéma par le signe de $dq/dc = v_{max}(1-2c/c_{max})$ (upwind : arrière si $c<c_{max}/2$, avant si $c>c_{max}/2$) (Q12–Q13) ; Lax-Friedrichs (centré + moyenne des voisins) pour un schéma valable dans les deux cas (Q14) ; remplacement de $q(c)$ par la régression cubique expérimentale, seul Q change (Q15) ;
- **Automate cellulaire NaSch** : cellule = 7,5 m, pas_t = 1,2 s, 130 km/h → $v_{max} = 6$ cellules/pas (Q16) ; étapes 1–3 dans `maj` (Q17), déplacement simultané avec modulo périodique dans `deplacement` (Q18) ; lecture des figures 9–10 (embouteillages fantômes) et paramètres de calage $c_0$, $p$, $v_{max}$, pas, $L_a$, `Temps` (Q19).

**Pré-requis à revoir** : SQL (jointure, agrégation), numpy (vecteurs, opérations terme à terme, `zeros`, `shape`, `plot`), EDP de conservation et schémas d'Euler (avant/arrière/centré), stabilité CFL et schéma upwind, conditions aux limites périodiques (modulo), automates cellulaires et modèle de NaSch, régression polynomiale (moindres carrés).

**Questions classiques transposables à d'autres sujets** : Q1–Q2 (SQL sur deux tables), Q4 (compléter un tri, complexité), Q7/Q10 (vectorisation et schéma d'Euler sur une EDP de conservation), Q13 (choix upwind via le signe de la vitesse caractéristique), Q14 (Lax-Friedrichs), Q16 (conversion d'unités et arrondi supérieur), Q17–Q18 (automate cellulaire, mise à jour simultanée, périodicité).

**Limites** : les figures du sujet sont extraites en images sans texte (figures 1, 2, 5, 6, 7, 9, 10) ; les questions qui s'y appuient (Q8 allure, Q12 flèches, Q19 lecture) ont été traitées par la méthode et les relations de l'énoncé, sans inventer de valeurs graphiques — la revue détaille ces limites.
