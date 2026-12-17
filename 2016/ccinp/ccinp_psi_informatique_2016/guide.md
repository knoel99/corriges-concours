# CCINP PSI — Informatique 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière PSI, session 2016 (PSIIN07, vendredi 6 mai 2016, 8 h – 11 h, **durée 3 h**, calculatrices interdites). Règle essentielle de l'énoncé : **un seul langage au choix** (Python ou Scilab) pour toute l'épreuve, avec l'annexe de syntaxe (p. 12) ; les programmes doivent être écrits en forme définitive, expliqués et commentés. Ce corrigé guidé est rédigé en **Python** ; les équivalents Scilab (`unique`, `dec2bin`, `endfunction`, indices à partir de 1) suivent les mêmes lignes.

Le sujet s'appuie sur la **mission Cassini-Huygens** et comporte **24 questions** en deux parties :

- **Partie II — Acquisition d'images par l'imageur VIMS et compression des données (Q1–Q16)** : taille mémoire d'un cube hyperspectral 64 × 64 × 352 sur 12 bits et taux de compression (Q1–Q2), entropie de Shannon et codage à longueur variable (Q3–Q7), prétraitement par estimation des variations de luminance (Q8–Q11), puis compression par prédiction–mappage et codage de Rice (Q12–Q16) ;
- **Partie III — Mise en orbite de la sonde autour de Saturne (Q17–Q24)** : modélisation gravitationnelle à deux corps (Soleil + Vénus) et équations du mouvement (Q17–Q18), résolution numérique par **méthode d'Euler explicite** (Q19–Q22), calcul de l'occupation mémoire (Q23) et tracé de la norme de la vitesse de la sonde (Q24).

**Notions mobilisées** : arithmétique des tailles mémoire (bits/octets), entropie de Shannon et codage entropique, complexité algorithmique, listes et matrices en Python (`set`, `count`, boucles), produit externe de vecteurs, principe fondamental de la dynamique et loi de gravitation, discrétisation d'équations différentielles (schéma d'Euler explicite), tracé de courbes (`plot`, `xlabel`, `ylabel`, `title`).

**Difficulté et gestion du temps** : 3 h pour 24 questions, soit environ 7 minutes par question en moyenne — avancer sans bloquer, les questions de cours direct (Q1–Q3, Q12, Q19–Q20, Q23) rapportent vite. **Questions abordables à ne pas manquer** : Q1–Q3 (calculs immédiats), Q4–Q7 (compléter une fonction simple), Q12–Q13 (boucles courtes), Q19–Q22 (Euler explicite, schéma classique), Q23 (ordre de grandeur mémoire). Les questions les plus délicates sont Q8–Q11 (manipulation de matrices sans `numpy` obligatoire) et Q13–Q16 (mappage et codage de Rice, bien lire l'équation (2)).

**Limite de la source** : extraction texte du sujet ; les figures 1 à 7 sont des images. Toutes les données utiles (tableaux 1 à 4, équation (2), tableau 2, constantes) figurent dans le texte : aucune question ne dépend d'une figure illisible.

## Partie II — Acquisition d'images par l'imageur VIMS et compression des données

Cette partie enchaîne des questions de calcul sur la taille des données (Q1–Q2), l'entropie de Shannon et son implémentation (Q3–Q7), un prétraitement matriciel (Q8–Q11), puis la chaîne de compression prédicteur–mappeur–encodeur de Rice (Q12–Q16). **Rappel de cours** : le taux de compression est $\tau = (T - T_c)/T$ ; l'entropie de Shannon d'une série de probabilités $(p_i)$ vaut $H = -\sum_i p_i \log_2 p_i$ (en bits par caractère) et borne inférieurement la longueur moyenne d'un codage sans perte ; le codage de Rice de paramètre $p$ code un entier $N$ par le quotient $q = N \,\texttt{div}\, 2^p$ en unaire ($q$ « 1 » suivis d'un « 0 ») et le reste $r = N \bmod 2^p$ en binaire sur $p$ bits.

### Q1
> [!INDICATION]
> Compter le nombre total de valeurs du cube (deux dimensions spatiales × dimension spectrale), chaque valeur étant un entier codé sur 12 bits.

> [!INDICATION]
> Convertir les bits en octets (1 octet = 8 bits) et conclure avec un ordre de grandeur en Mo.

#### Solution
Le cube comporte 64 × 64 pixels spatiaux et 352 longueurs d'onde :

$$N = 64 \times 64 \times 352 = 1\,441\,792 \text{ valeurs}$$

Chaque valeur étant codée sur 12 bits, la taille en octets vaut :

$$T = \frac{1\,441\,792 \times 12}{8} = 2\,162\,688 \text{ octets}$$

$$\boxed{T = 2\,162\,688 \text{ octets} \approx 2{,}16 \text{ Mo}}$$

> [!METHODE]
> Taille mémoire d'un tableau : (nombre de valeurs) × (taille en bits d'une valeur) / 8, en octets.

### Q2
> [!INDICATION]
> Appliquer la définition du taux de compression τ = (T − Tc)/T avec la contrainte du cahier des charges Tc ≤ 1 Mo.

> [!INDICATION]
> Exprimer 1 Mo en octets (convention informatique 2^20) avant le calcul numérique.

#### Solution
Avec $T_c = 1$ Mo $= 2^{20} = 1\,048\,576$ octets :

$$\tau = \frac{2\,162\,688 - 1\,048\,576}{2\,162\,688} = \frac{1\,114\,112}{2\,162\,688}$$

$$\boxed{\tau \approx 0{,}515 \text{ soit } 51{,}5\ \%}$$

(Si l'on lit 1 Mo $= 10^6$ octets : $\tau \approx 53{,}8\ \%$.)

> [!PIEGE]
> Ne pas confondre Mo (2^20 octets) et Mo décimal (10^6 octets) : la convention informatique donne 51,5 %, la convention décimale 53,8 %.

### Q3
> [!INDICATION]
> Compter les effectifs de chaque valeur de la série S_n (10 termes) et en déduire les probabilités p_i = n_i / n.

> [!INDICATION]
> Appliquer H = −Σ p_i log2(p_i) ; comparer ensuite la longueur moyenne 2,4 bits au résultat H, puis conclure sur le taux limite (4 − H)/4.

#### Solution
Effectifs : 4 → 3, 7 → 3, et 0, 1, 5, 8 → 1. Donc $p_4 = p_7 = 0{,}3$ et $p_0 = p_1 = p_5 = p_8 = 0{,}1$ :

$$H(S_n) = -\left(2 \times 0{,}3\,\log_2 0{,}3 + 4 \times 0{,}1\,\log_2 0{,}1\right)$$

$$\boxed{H(S_n) \approx 2{,}37 \text{ bits par caractère}}$$

Taux de compression limite (codage initial sur 4 bits) :

$$\tau_{\lim} = \frac{4 - H(S_n)}{4} = \frac{4 - 2{,}371}{4}$$

$$\boxed{\tau_{\lim} \approx 40{,}7\ \%}$$

La longueur moyenne du codage proposé est 2,4 bits par caractère ($\tau = 40\ \%$). Comme $2{,}4 > H \approx 2{,}37$, le codage respecte la borne de Shannon (on ne peut pas compresser sans perte sous l'entropie) et s'en approche à 0,03 bit près.

> [!METHODE]
> L'entropie de Shannon H est une borne inférieure de la longueur moyenne de tout codage sans perte : on doit toujours trouver longueur moyenne ≥ H.

### Q4
> [!INDICATION]
> La fonction set (Python) / unique (Scilab) élimine les doublons : à quoi sert la ligne valeurs = list(set(S)) dans le calcul de l'entropie ?

#### Solution
Le commentaire 1 décrit la construction de la liste des valeurs distinctes :

```python
# valeurs = liste des valeurs distinctes (sans doublon) présentes dans la série S
```

C'est la liste des $v_i$ sur lesquelles porte la somme de l'entropie (une seule fois chacune).

### Q5
> [!INDICATION]
> Pour chaque valeur distincte v_i, exprimer son nombre d'occurrences n_i (méthode count sur la liste S) puis la probabilité p_i = n_i / n, n étant le nombre de termes de S.

#### Solution
```python
n = len(S)
proba = []
for v in valeurs:
    occ_i = S.count(v)            # nombre d'occurrences de la valeur v
    proba.append(occ_i / n)       # probabilité p_i = n_i / n
```

> [!PIEGE]
> `S.count(v)` parcourt toute la liste : la complexité de cette étape est O(Nv × n) ; c'est acceptable ici mais un dictionnaire serait mieux sur de très grandes séries.

### Q6
> [!INDICATION]
> Terminer la fonction par la somme H = −Σ p_i log2(p_i) ; la fonction log2 est supposée définie dans le langage (from math import log2 en Python).

#### Solution
```python
from math import log2
H = 0
for p in proba:
    H -= p * log2(p)              # H = - somme des p_i * log2(p_i)
return H
```

La fonction `entropie(S)` complète enchaîne : `valeurs = list(set(S))` (Q4), le calcul de `proba` (Q5), puis cette boucle qui renvoie `H`.

### Q7
> [!INDICATION]
> Réutiliser la fonction entropie sur bloc_image ; chaque valeur brute étant codée sur 12 bits, le taux limite est (12 − H)/12. Afficher le résultat en pourcentage.

#### Solution
```python
H = entropie(bloc_image)          # entropie de Shannon du bloc, en bits par valeur
tau_lim = (12 - H) / 12           # taux de compression limite (valeurs sur 12 bits)
print("Taux de compression limite :", 100 * tau_lim, "%")
```

> [!METHODE]
> Taux de compression limite d'un codage sur b bits par symbole : τ_lim = (b − H)/b, avec H entropie en bits par symbole.

**Rappel de cours — entropie et codage.** Pour une série $S_n$ vue comme une variable aléatoire à $N_v$ valeurs $v_i$ de probabilités $p_i = n_i/n$ : $H = -\sum_{i=1}^{N_v} p_i \log_2 p_i$ (bits par caractère). Un codage à longueur variable attribue les codes les plus courts aux valeurs les plus probables (exemple du sujet : 24 bits pour 10 valeurs de 4 bits, soit 2,4 bits/caractère). Toute suite sans perte a une longueur moyenne ≥ H.

### Q8
> [!INDICATION]
> donnees_brutes est une matrice 32 lignes × 64 colonnes. Construire luminance_moy colonne par colonne : moyenne des 4 lignes d'indices i = 1, 11, 21, 31 (penser à la base 0 de Python).

> [!INDICATION]
> Parcourir luminance_moy pour trouver le maximum et son indice j_max, sans utiliser la fonction max.

#### Solution
```python
def pretraitement12(donnees_brutes):
    n = len(donnees_brutes)                 # 32 lignes
    m = len(donnees_brutes[0])              # 64 colonnes
    lignes = [0, 10, 20, 30]                # lignes i = 1, 11, 21, 31 (indices 0-based)
    luminance_moy = []
    for j in range(m):
        s = 0
        for i in lignes:
            s += donnees_brutes[i][j]
        luminance_moy.append(s / 4)         # moyenne des 4 lignes
    luminance_max = luminance_moy[0]
    j_max = 0
    for j in range(1, m):                   # max sans max()
        if luminance_moy[j] > luminance_max:
            luminance_max = luminance_moy[j]
            j_max = j
    return luminance_moy, luminance_max, j_max
```

> [!PIEGE]
> Les indices du sujet (i = 1, 11, 21, 31) sont en 1-based (style Scilab) ; en Python, les lignes sont 0, 10, 20, 30. Sous Scilab, on garderait 1, 11, 21, 31.

### Q9
> [!INDICATION]
> Le spectre du pixel de luminance maximale est la colonne j_max de donnees_brutes (32 composantes). Diviser chaque composante par luminance_max (division réelle).

#### Solution
```python
def pretraitement34(donnees_brutes, luminance_max, j_max):
    spectre_max = []
    for i in range(len(donnees_brutes)):    # 32 composantes (vecteur colonne)
        spectre_max.append(donnees_brutes[i][j_max] / luminance_max)
    return spectre_max                      # liste de 32 réels
```

> [!PIEGE]
> Division réelle obligatoire (`/` en Python 3) : une division entière tronquerait le spectre normalisé. Cas limite : luminance_max = 0 (ligne noire) rend la normalisation impossible — le sujet ne le rencontre pas.

### Q10
> [!INDICATION]
> matrice_modele[i][j] = spectre_max[i] * luminance_moy[j] : c'est le produit du vecteur colonne (n = 32) par la ligne (m = 64), c'est-à-dire un produit externe.

#### Solution
```python
def pretraitement5(luminance_moy, spectre_max):
    n = len(spectre_max)                    # 32
    m = len(luminance_moy)                  # 64
    matrice_modele = []
    for i in range(n):
        ligne = []
        for j in range(m):
            ligne.append(spectre_max[i] * luminance_moy[j])
        matrice_modele.append(ligne)
    return matrice_modele                   # matrice 32 x 64
```

> [!METHODE]
> Produit externe de deux vecteurs : M[i][j] = C[i] × L[j], matrice de rang 1, de taille n × m, construite par deux boucles imbriquées.

### Q11
> [!INDICATION]
> Compter les opérations de chaque fonction en fonction de n (lignes) et m (colonnes) : moyenne de 4 lignes, recherche du max, extraction d'une colonne, produit externe, puis ne pas oublier la soustraction finale.

#### Solution
- `pretraitement12` : 4 additions par colonne puis balayage de m éléments → **O(m)** ;
- `pretraitement34` : n éléments → **O(n)** ;
- `pretraitement5` : n × m multiplications → **O(n·m)** ;
- soustraction `matrice_pretraitee = donnees_brutes - matrice_modele` : O(n·m).

$$\boxed{\text{Complexité globale du prétraitement : } O(n \times m)}$$

(ici 32 × 64 = 2048 opérations, dominées par la matrice modèle).

> [!METHODE]
> La complexité se lit sur le terme dominant : ici, tout ce qui touche chaque élément de la matrice n × m est en O(n·m).

### Q12
> [!INDICATION]
> La prédiction au rang k est x̂k = x_{k-1} : l'erreur est ∆k = xk − x_{k-1}. Le premier échantillon (k = 1) est la référence : que vaut ∆1 dans le tableau 2 ?

#### Solution
```python
def prediction(x):
    n = len(x)
    erreur = [0] * n
    for k in range(1, n):
        erreur[k] = x[k] - x[k-1]       # ∆k = xk - x̂k avec x̂k = x_{k-1}
    return erreur
```

Le rang 0 (premier échantillon) est posé à 0 : dans le tableau 2, $\Delta_1$ est bien un tiret (échantillon de référence).

### Q13
> [!INDICATION]
> Traduire l'équation (2) cas par cas : calculer d'abord θk = min(x̂k, 4095 − x̂k) avec x̂k = x[k-1], puis appliquer 2∆, 2|∆|−1 ou θ+|∆| selon le signe et la valeur de ∆k.

> [!INDICATION]
> Vérifier sur deux lignes du tableau 2 (par exemple ∆ = 2 et ∆ = −1) que l'on retrouve les δk annoncés.

#### Solution
$$\delta_k = \begin{cases} 2\Delta_k & \text{si } 0 \leq \Delta_k \leq \theta_k \\ 2|\Delta_k| - 1 & \text{si } -\theta_k \leq \Delta_k < 0 \\ \theta_k + |\Delta_k| & \text{sinon} \end{cases}$$

```python
def mappage(erreur, x):
    n = len(erreur)
    delta = [0] * n
    for k in range(1, n):
        xh = x[k-1]                        # prédiction x̂k = x_{k-1}
        theta = min(xh, 4095 - xh)         # θk = min(x̂k, 4095 - x̂k)
        d = erreur[k]
        if 0 <= d <= theta:
            delta[k] = 2 * d
        elif -theta <= d < 0:
            delta[k] = 2 * abs(d) - 1
        else:
            delta[k] = theta + abs(d)
    return delta
```

Vérification (tableau 2) : $\Delta_2 = 2 \Rightarrow \delta_2 = 4$ ; $\Delta_7 = -1 \Rightarrow \delta_7 = 2|{-1}|-1 = 1$ ; $\Delta_8 = -2 \Rightarrow \delta_8 = 3$.

> [!METHODE]
> Le mappage « replie » les erreurs négatives sur les entiers impairs (2|∆|−1) et positives sur les pairs (2∆) : les petites erreurs (|∆| faible) donnent les petits δ, qui seront les plus fréquents et donc codés court.

> [!PIEGE]
> Le troisième cas (sinon) sert quand |∆k| dépasse θk : près des bornes de l'intervalle [0, 4095], θk = min(x̂k, 4095 − x̂k) est petit et le mappage « déborde » sur θk + |∆k|.

### Q14
> [!INDICATION]
> Pour p = 3, diviser chaque δk du tableau 2 par 2^3 = 8 : quotient q en unaire (q « 1 » puis un « 0 »), reste r en binaire sur 3 bits (compléter à gauche par des 0).

> [!INDICATION]
> Quels rangs du tableau 2 sont effectivement codés ? (Le rang k = 1 est la référence, en tiret.)

#### Solution
Suite codée : $\delta = 4, 10, 18, 18, 6, 1, 3$ (rangs $k = 2$ à 8) ; pour $p = 3$ :

| $\delta_k$ | $q = \delta_k \,\texttt{div}\, 8$ | $r = \delta_k \bmod 8$ | Code de Rice ($p=3$) |
|---|---|---|---|
| 4 | 0 | 4 | 0 100 |
| 10 | 1 | 2 | 10 010 |
| 18 | 2 | 2 | 110 010 |
| 18 | 2 | 2 | 110 010 |
| 6 | 0 | 6 | 0 110 |
| 1 | 0 | 1 | 0 001 |
| 3 | 0 | 3 | 0 011 |

Longueur totale : $4+5+6+6+4+4+4 = 33$ bits pour 7 valeurs, soit environ **4,7 bits** en moyenne.

> [!METHODE]
> Code de Rice de N pour le paramètre p : longueur = q + 1 + p bits avec q = N div 2^p — les petits N coûtent p+1 bits, les grands coûtent plus (d'où le choix de p_opt par analyse statistique).

### Q15
> [!INDICATION]
> Écrire le début de codage(delta_k, p_opt) : quotient q = delta_k // 2**p_opt, puis code1 = [1]*q + [0] (q fois 1 suivis d'un 0), tableau à une ligne.

#### Solution
```python
def codage(delta_k, p_opt):
    q = delta_k // 2**p_opt            # quotient de la division entière par 2^p
    code1 = [1]*q + [0]                # codage unaire : q occurrences de 1 suivies d'un 0
```

### Q16
> [!INDICATION]
> Compléter : reste r = delta_k % 2**p_opt, codé en binaire sur p_opt bits via bin(r)[2:].zfill(p_opt) (Python ; dec2bin en Scilab), puis code = code1 + code2.

#### Solution
```python
    r = delta_k % 2**p_opt
    code2 = [int(c) for c in bin(r)[2:].zfill(p_opt)]   # reste en binaire sur p_opt bits
    code = code1 + code2                               # assemblage des deux parties
    return code
```

> [!PIEGE]
> `bin(r)[2:]` enlève le préfixe `0b` ; `zfill(p_opt)` rajoute les zéros à gauche pour avoir exactement p_opt bits (ex. r = 2, p = 3 → "010", pas "10").

#### Compléments de cours — Partie II (compression de données)

**Cube hyperspectral et taille mémoire.** Un cube VIMS = 352 tranches (longueurs d'onde) de 64 × 64 pixels ; chaque pixel p_ijk est un nombre de photons codé sur 12 bits. Taille = 64 × 64 × 352 × 12 bits = 2 162 688 octets. Taux de compression $\tau = (T-T_c)/T$ ; pour $T_c = 1$ Mo, $\tau \approx 51{,}5\ \%$.

**Entropie de Shannon.** $H = -\sum_i p_i \log_2 p_i$ avec $p_i = n_i/n$ ; c'est la longueur moyenne minimale (bits/symbole) de tout codage sans perte. Implémentation Python : `valeurs = list(set(S))`, effectifs par `S.count`, probabilités `occ/n`, puis somme des `-p*log2(p)`. Le taux limite d'un codage sur b bits vaut $(b-H)/b$ (ici b = 12 pour un bloc VIMS).

**Prétraitement.** Pour réduire l'entropie, on estime les variations de luminance (qui dominent) et on les soustrait : ligne moyenne sur 4 longueurs d'onde (i = 1, 11, 21, 31), pixel de luminance max (recherche manuelle, sans `max`), spectre de ce pixel normalisé par `luminance_max`, puis matrice modèle = produit externe spectre × ligne moyenne. Soustraction terme à terme de `donnees_brutes`. Complexité : O(m) + O(n) + O(n·m) = **O(n·m)**.

**Prédiction–mappage.** Prédicteur : $\hat{x}_k = x_{k-1}$, erreur $\Delta_k = x_k - \hat{x}_k$ (le premier échantillon est la référence). Mappeur (eq. (2)) : $\delta_k = 2\Delta_k$ si $0 \le \Delta_k \le \theta_k$, $2|\Delta_k|-1$ si $-\theta_k \le \Delta_k < 0$, $\theta_k + |\Delta_k|$ sinon, avec $\theta_k = \min(\hat{x}_k, 4095-\hat{x}_k)$. Les petits $|\Delta_k|$ donnent les petits $\delta_k$.

**Codage de Rice.** $N$ codé par q = N div 2^p en unaire (q « 1 » puis « 0 ») et r = N mod 2^p en binaire sur p bits ; longueur q + 1 + p. En Python : `q = N // 2**p`, `bin(N % 2**p)[2:].zfill(p)` (Scilab : `dec2bin`). Le paramètre optimal p_opt est déterminé par une analyse statistique des δk.

## Partie III — Mise en orbite de la sonde autour de Saturne

Cette partie modélise le survol de Vénus (assistance gravitationnelle) : après le PFD et la loi de gravitation (Q17–Q18), on discrétise les équations du mouvement par **Euler explicite** (Q19–Q22), on évalue la mémoire de la simulation (Q23) et on trace la norme de la vitesse (Q24). **Rappel de cours** : dans le référentiel héliocentrique supposé galiléen, le PFD s'écrit $m\ddot{\vec{r}} = \sum \vec{F}$ ; l'attraction gravitationnelle d'un corps de masse M sur un point situé en $\vec{r}$ (corps en O) est $-GMm\vec{r}/\lVert\vec{r}\rVert^3$. Méthode d'Euler explicite : $y_{i+1} = y_i + \Delta t\, f(t_i, y_i)$.

### Q17
> [!INDICATION]
> Quel théorème relie l'accélération de la sonde à la résultante des forces qui lui sont appliquées ? Quelles sont les deux actions gravitationnelles retenues (hypothèses de l'énoncé) ?

> [!INDICATION]
> Écrire la loi de gravitation de Newton pour le Soleil (en O) puis pour Vénus (vecteur Vénus → sonde = r − rv), diviser par m et identifier les deux termes de l'équation (3).

#### Solution
On applique le **principe fondamental de la dynamique** à la sonde (point matériel de masse m) dans le référentiel héliocentrique supposé galiléen, avec seulement les actions du Soleil et de Vénus (poussée nulle) :

$$m\frac{d^2\vec{r}}{dt^2} = \vec{F}_{\text{Soleil}\to\text{sonde}} + \vec{F}_{\text{Vénus}\to\text{sonde}}$$

$$\vec{F}_{\text{Soleil}\to\text{sonde}} = -G\,m_s\,m\,\frac{\vec{r}}{\lVert\vec{r}\rVert^3}$$

$$\vec{F}_{\text{Vénus}\to\text{sonde}} = -G\,m_v\,m\,\frac{\vec{r}-\vec{r}_v}{\lVert\vec{r}-\vec{r}_v\rVert^3}$$

En divisant par m, on obtient l'équation (3) : le premier terme est l'accélération due au Soleil, le second l'accélération due à Vénus (dirigée vers Vénus, d'où le vecteur $\vec{r}-\vec{r}_v$ au numérateur).

### Q18
> [!INDICATION]
> Projeter l'équation (3) sur x et y : poser d² = (x−xv)² + (y−yv)², xv(t) = rv cos(Ωt+Φ), yv(t) = rv sin(Ωt+Φ), et écrire Sx et Sy.

> [!INDICATION]
> Écrire eval_sm(x, y, t) avec les constantes globales Gms, Gmv, rv, Omega, Phi ; penser aux puissances 3/2 = **1.5.

#### Solution
$$S_x(x,y,t) = -\frac{Gm_s\,x}{(x^2+y^2)^{3/2}} - \frac{Gm_v\,(x - x_v(t))}{d^3}$$

$$S_y(x,y,t) = -\frac{Gm_s\,y}{(x^2+y^2)^{3/2}} - \frac{Gm_v\,(y - y_v(t))}{d^3}$$

```python
from math import cos, sin

def eval_sm(x, y, t):
    # constantes globales : Gms, Gmv, rv, Omega, Phi
    xv = rv * cos(Omega*t + Phi)
    yv = rv * sin(Omega*t + Phi)
    r3 = (x**2 + y**2)**1.5
    d3 = ((x-xv)**2 + (y-yv)**2)**1.5
    Sx = -Gms*x/r3 - Gmv*(x-xv)/d3
    Sy = -Gms*y/r3 - Gmv*(y-yv)/d3
    return Sx, Sy
```

> [!PIEGE]
> $\lVert\vec{r}\rVert^3$ se calcule par `(x**2+y**2)**1.5`, pas `sqrt(...)**3` (moins lisible) ; ne pas oublier que Vénus se déplace : xv et yv dépendent de t.

### Q19
> [!INDICATION]
> Euler explicite sur du/dt = Sx et dv/dt = Sy : u_{i+1} = u_i + ∆t·Sx évalué en (x_i, y_i, t_i), idem pour v.

#### Solution
$$\boxed{u_{i+1} = u_i + \Delta t \cdot S_x(x_i, y_i, t_i)}$$

$$\boxed{v_{i+1} = v_i + \Delta t \cdot S_y(x_i, y_i, t_i)}$$

### Q20
> [!INDICATION]
> Euler explicite sur dx/dt = u et dy/dt = v, avec les vitesses prises au rang i (schéma explicite) : x_{i+1} = x_i + ∆t·u_i, y_{i+1} = y_i + ∆t·v_i.

#### Solution
$$\boxed{x_{i+1} = x_i + \Delta t \cdot u_i}$$

$$\boxed{y_{i+1} = y_i + \Delta t \cdot v_i}$$

> [!METHODE]
> Euler explicite = « on avance avec la pente au point courant » : toutes les dérivées sont évaluées au rang i, jamais au rang i+1.

### Q21
> [!INDICATION]
> Créer t = [i*deltaT for i in range(n)] et quatre listes x, y, u, v de n zéros, puis placer x0, y0, u0, v0 au rang 0.

#### Solution
```python
t = [i*deltaT for i in range(n)]       # t_i = i·∆t, i = 0..n-1
x = [0]*n
y = [0]*n
u = [0]*n
v = [0]*n
x[0] = x0                              # conditions initiales
y[0] = y0
u[0] = u0
v[0] = v0
```

> [!PIEGE]
> `arange(0, n*deltaT, deltaT)` de numpy peut donner n ou n+1 éléments selon l'arrondi ; la liste `[i*deltaT for i in range(n)]` garantit exactement n instants.

### Q22
> [!INDICATION]
> Boucle for i in range(n-1) : appeler eval_sm(x[i], y[i], t[i]), puis appliquer les 4 relations de récurrence (vitesses d'abord, positions ensuite).

#### Solution
```python
for i in range(n-1):
    Sx, Sy = eval_sm(x[i], y[i], t[i])
    u[i+1] = u[i] + deltaT*Sx          # Q19
    v[i+1] = v[i] + deltaT*Sy
    x[i+1] = x[i] + deltaT*u[i]        # Q20
    y[i+1] = y[i] + deltaT*v[i]
```

### Q23
> [!INDICATION]
> Nombre d'instants n pour 30 jours avec ∆t = 1 s (30 × 24 × 3600). Mémoire = 4 vecteurs × n flottants × 8 octets.

> [!INDICATION]
> Comparer le résultat à la RAM usuelle (quelques Go) et conclure sur la faisabilité.

#### Solution
30 jours = $30 \times 86\,400 = 2\,592\,000$ s, soit $n \approx 2{,}59\times10^6$ instants :

$$\text{Mémoire} = 4 \times 2\,592\,000 \times 8 = 82\,944\,000 \text{ octets}$$

$$\boxed{\approx 83 \text{ Mo} \ (\approx 79 \text{ Mio})}$$

(environ 104 Mo en comptant aussi le vecteur `t`). C'est très inférieur à la mémoire vive usuelle : **la simulation est faisable en mémoire** (2,6 millions d'itérations en temps constant chacune).

> [!METHODE]
> Ordre de grandeur mémoire : (nombre de pas de temps) × (nombre de vecteurs stockés) × 8 octets ; comparer systématiquement à la RAM disponible avant de lancer une simulation.

### Q24
> [!INDICATION]
> La norme de la vitesse est √(u² + v²) ; diviser par 1000 pour passer de m/s à km/s. Utiliser plot(t, vitesse), xlabel, ylabel, title (annexe p. 12).

> [!INDICATION]
> Préciser les arguments (t, u, v issus de la résolution) et la valeur retournée (le vecteur des vitesses en km/s).

#### Solution
```python
from math import sqrt

def vitesse_sonde(t, u, v):
    # arguments : vecteurs temps t et composantes u = vx, v = vy (m/s) issus de la résolution
    # retourne le vecteur des normes de vitesse en km/s et trace la courbe
    n = len(t)
    vitesse = [0]*n
    for i in range(n):
        vitesse[i] = sqrt(u[i]**2 + v[i]**2) / 1000    # m/s -> km/s
    plot(t, vitesse)
    xlabel("t (s)")
    ylabel("v (km/s)")
    title("Norme de la vitesse de la sonde en fonction du temps")
    return vitesse
```

Arguments : `t`, `u`, `v` ; retour : `vitesse` en km·s⁻¹, la courbe étant tracée avec axes légendés. Le gain de vitesse lié à l'assistance gravitationnelle se lit sur le saut de cette courbe au voisinage du survol de Vénus.

#### Compléments de cours — Partie III (gravitation et intégration numérique)

**Modélisation.** Référentiel héliocentrique galiléen ; la sonde subit l'attraction du Soleil ($Gm_s = 1{,}327\times10^{20}$ N·m²·kg⁻¹) et celle de Vénus ($Gm_v = 3{,}249\times10^{14}$) : $m\ddot{\vec{r}} = -Gm_s\vec{r}/\lVert\vec{r}\rVert^3 - Gm_v(\vec{r}-\vec{r}_v)/\lVert\vec{r}-\vec{r}_v\rVert^3$. Vénus décrit un cercle de rayon $r_v = 1{,}082\times10^{11}$ m à la pulsation $\Omega = 3{,}236\times10^{-7}$ rad/s : $x_v = r_v\cos(\Omega t+\Phi)$, $y_v = r_v\sin(\Omega t+\Phi)$. En projetant sur les deux axes, on obtient le système (4)–(5) : $\ddot{x} = S_x(x,y,t)$, $\ddot{y} = S_y(x,y,t)$.

**Euler explicite.** Pour $\dot{y} = f(t,y)$ : $y_{i+1} = y_i + \Delta t\, f(t_i, y_i)$. Ici, en posant $u = \dot{x}$, $v = \dot{y}$, le système du second ordre se ramène à 4 équations du premier ordre : $u_{i+1} = u_i + \Delta t\, S_x(x_i,y_i,t_i)$, $v_{i+1} = v_i + \Delta t\, S_y(x_i,y_i,t_i)$, $x_{i+1} = x_i + \Delta t\, u_i$, $y_{i+1} = y_i + \Delta t\, v_i$. Précision d'ordre 1 en $\Delta t$ : il faut un pas assez petit (ici 1 s convient pour le survol).

**Stockage et tracé.** 4 vecteurs de n flottants 8 octets : pour 30 jours à ∆t = 1 s, n ≈ 2,59×10⁶ donc ≈ 83 Mo (faisable). Tracé : `plot(t, vitesse)`, `xlabel("t (s)")`, `ylabel("v (km/s)")`, `title(...)` ; la norme $\lVert\vec{v}\rVert = \sqrt{u^2+v^2}$ se convertit en km/s par division par 1000.

## Bilan

**Méthodes à retenir** :

- Taille mémoire : (nombre de valeurs) × bits / 8 ; taux de compression $\tau = (T-T_c)/T$ ; attention à la convention de Mo (2^20 vs 10^6) (Q1–Q2).
- Entropie de Shannon $H = -\sum p_i\log_2 p_i$ : borne inférieure de tout codage sans perte ; implémentation par `set`/`unique` + `count` ; taux limite $(b-H)/b$ pour des symboles sur b bits (Q3–Q7).
- Prétraitement matriciel : moyenne de lignes, recherche manuelle du max, normalisation d'un spectre, produit externe pour la matrice modèle ; complexité O(n·m) (Q8–Q11).
- Compression : prédiction $\Delta_k = x_k - x_{k-1}$, mappage par morceaux (eq. (2)) avec $\theta_k = \min(\hat{x}_k, 4095-\hat{x}_k)$, codage de Rice (quotient unaire + reste binaire sur p bits, `bin`/`zfill` ou `dec2bin`) (Q12–Q16).
- Mécanique : PFD + gravitation à deux corps → composantes $S_x$, $S_y$ ; Euler explicite sur les 4 variables (u, v, x, y) ; mémoire ≈ 83 Mo pour 30 jours à 1 s, simulation faisable ; tracé légendé de $\lVert\vec{v}\rVert$ en km/s (Q17–Q24).

**Pré-requis à revoir** : conversions bits/octets/Mo, logarithme base 2, manipulation de listes et matrices en Python (indices 0-based, `set`, `count`, boucles imbriquées), complexité en O(·), PFD et loi de gravitation de Newton, schéma d'Euler explicite, fonctions de tracé (`plot`, `xlabel`, `ylabel`, `title`).

**Questions classiques transposables** : Q1–Q2 (taille mémoire et taux de compression), Q3/Q6 (entropie de Shannon), Q8–Q10 (moyenne de lignes, max manuel, produit externe), Q12–Q13 (prédiction–mappage), Q14–Q16 (codage de Rice), Q19–Q22 (Euler explicite sur un système du 2nd ordre), Q23 (ordre de grandeur mémoire d'une simulation), Q24 (tracé d'une norme de vitesse).

**Limites** : les figures 1 à 7 du sujet sont des images dans l'extraction texte, mais toutes les données utiles (tableaux 1–4, équation (2), tableau 2, constantes) figurent dans le texte ; aucune valeur n'a été inventée. Les conventions retenues (1 Mo = 2^20 octets ; indices Python 0-based pour les lignes i = 1, 11, 21, 31 ; ∆1/δ1 posés à 0) sont signalées dans la revue.
