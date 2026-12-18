# CCINP PSI — Informatique 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/caed23cd48e0b02e729e3fb1246a477fe4f7d78d#diff-5a468587530efe072d569fd0eb4a7193c18c5ebe06fae69687aff28a60b7b05b) |

## Présentation du sujet

Épreuve d'informatique du concours CCINP, filière PSI, session 2019 (épreuve PSIIN07, vendredi 3 mai, 8 h–11 h, **calculatrices interdites**). Le sujet (11 pages + annexe de syntaxe Python page 12) porte sur une application d'**intelligence artificielle en médecine** : à partir d'une base de données de patients décrits par **six attributs biomécaniques** du bassin et du rachis lombaire (angle d'incidence du bassin, angle d'orientation du bassin, angle de lordose, pente du sacrum, rayon du bassin, glissement de spondylolisthésis), prédire l'état du patient : 0 = « normal », 1 = « hernie discale », 2 = « spondylolisthésis ».

**Découpage et notions mobilisées** — trois parties indépendantes, **23 questions** :

- **Partie I — Présentation** : aucune question, elle pose le modèle de données (tables SQL PATIENT et MEDICAL) ;
- **Partie II — Analyse des données (Q1–Q8)** : requêtes SQL (SELECT, WHERE, JOIN, GROUP BY, COUNT DISTINCT), intérêt et taille mémoire de Numpy (float32, uint8), séparation par groupe, matrice de visualisation matplotlib (scatter + histogrammes) ;
- **Partie III.1 — KNN (Q9–Q16)** : normalisation min-max, distance euclidienne, tri fusion, K plus proches voisins, matrice de confusion, validation ;
- **Partie III.2 — Naïf bayésien (Q17–Q23)** : théorème de Bayes et hypothèse d'indépendance, loi gaussienne, moyenne/variance, synthèse par classe, prédiction par probabilité maximale (a priori × vraisemblance), astuce du logarithme.

**Langages imposés** : Python (numpy et matplotlib.pyplot supposés déjà importés) et SQL pour Q1–Q3. Les programmes doivent être rendus « en forme définitive », expliqués et commentés.

**Difficulté et gestion du temps** : 3 h pour 23 questions, majoritairement courtes (beaucoup de code à écrire proprement). Avancer dans l'ordre sans s'arrêter : les questions « sûres » et rapides sont Q1–Q5, Q9–Q11, Q13, Q17, Q19, Q21, Q23. Garder du temps pour les explications (le sujet pénalise les réponses qui se cantonnent à l'algorithme sans commentaire) et pour Q14–Q16 (KNN) qui demandent du recul.

**Questions abordables à ne pas manquer** : Q1–Q3 (SQL direct), Q5 (calcul d'octets), Q9–Q11 (formule + petites fonctions), Q13 (compléter trois lignes), Q17/Q19 (fonctions immédiates), Q23 (deux traces de matrice, chacune divisée par l'effectif de sa matrice).

**Lecture des figures** : les figures 1 à 3 illustrent les données ; la figure 4 (taux de réussite en fonction de K), sur laquelle porte Q16, est lue sur le PDF du sujet, à environ 0,5 point près.

## Partie I — Présentation

Pas de question dans cette partie. Retenir le schéma de la base : table PATIENT (id, nom, prenom, adresse, email, naissance) et table MEDICAL (id, data1, data2, …, idpatient, etat), reliées par `PATIENT.id = MEDICAL.idpatient`. Les six attributs biomécaniques sont stockés dans un tableau numpy `data` à N lignes × 6 colonnes (float32) et les labels dans un vecteur `etat` (uint8, valeurs 0, 1, 2).

## Partie II — Analyse des données

**Rappel de cours** : en SQL, `SELECT ... FROM ... WHERE ...` filtre des lignes ; `JOIN ... ON` relie deux tables par leurs clés ; `GROUP BY attribut` regroupe les lignes et permet d'agréger avec `COUNT(*)` (nombre de lignes) ou `COUNT(DISTINCT colonne)` (nombre de valeurs distinctes). En numpy, un tableau 2D `M` s'accède par `M[i, j]`, une ligne par `M[i, :]`, une colonne par `M[:, j]`, et `M.shape` donne ses dimensions. Un flottant IEEE 754 sur 32 bits occupe 4 octets, un entier sur 8 bits 1 octet.

### Q1
> [!INDICATION]
> L'attribut `etat` et la clé étrangère vers le patient se trouvent dans la table MEDICAL : une seule table suffit.

#### Solution
```sql
SELECT idpatient
FROM MEDICAL
WHERE etat = 'hernie discale';
```

La clause `WHERE` filtre les relevés dont l'état est « hernie discale » ; on projette sur `idpatient`, qui est l'identifiant du patient (clé étrangère vers PATIENT.id).

### Q2
> [!INDICATION]
> Les nom et prénom sont dans PATIENT, l'état dans MEDICAL : il faut relier les deux tables par la clé commune.

> [!INDICATION]
> Deux écritures possibles : JOIN ... ON, ou une sous-requête IN sur la clé étrangère.

#### Solution
```sql
SELECT PATIENT.nom, PATIENT.prenom
FROM PATIENT
JOIN MEDICAL ON PATIENT.id = MEDICAL.idpatient
WHERE MEDICAL.etat = 'spondylolisthésis';
```

Équivalent : `SELECT nom, prenom FROM PATIENT WHERE id IN (SELECT idpatient FROM MEDICAL WHERE etat = 'spondylolisthésis');`

### Q3
> [!INDICATION]
> « Nombre de patients pour chaque état » : regrouper par etat et agréger. Attention : un patient peut avoir plusieurs relevés dans MEDICAL.

#### Solution
```sql
SELECT etat, COUNT(DISTINCT idpatient) AS nb_patients
FROM MEDICAL
GROUP BY etat;
```

`GROUP BY etat` forme un groupe par état ; `COUNT(DISTINCT idpatient)` compte les patients distincts (alors que `COUNT(*)` compterait les relevés médicaux, éventuellement plusieurs par patient).

### Q4
> [!INDICATION]
> Penser stockage (type homogène compact, bloc contigu) et calcul (boucles compilées en C, pas d'interpréteur Python par élément).

#### Solution
Pour de grandes tailles, Numpy est intéressant parce que (1) le tableau est stocké dans un **bloc mémoire contigu de type homogène** — très compact comparé à une liste d'objets Python ; (2) les opérations sont **vectorisées**, exécutées en boucle compilée (C) : bien plus rapides qu'une boucle Python élément par élément ; (3) il fournit broadcasting et algèbre linéaire.

### Q5
> [!INDICATION]
> Compter les octets : data = N × 6 flottants 32 bits ; etat = N entiers 8 bits. 1 Mo = 10⁶ octets.

#### Solution
Float32 = 4 octets, uint8 = 1 octet, N = 100 000, 6 attributs :

$$M_{data} = 100\,000 \times 6 \times 4 = 2\,400\,000\ \text{octets}$$

$$M_{etat} = 100\,000 \times 1 = 100\,000\ \text{octets}$$

$$\boxed{M_{totale} = 2\,500\,000\ \text{octets} = 2{,}5\ \text{Mo}}$$

### Q6
> [!INDICATION]
> Construire une liste de 3 listes vides, puis parcourir les N lignes de data en rangant chaque ligne dans la sous-liste d'indice etat[i].

#### Solution
```python
def separationParGroupe(data, etat):
    groupes = [[], [], []]
    for i in range(len(data)):
        groupes[etat[i]].append(data[i])
    return groupes
```

Chaque ligne `data[i]` (un n-uplet de 6 attributs) est rangée dans `groupes[etat[i]]` ; la fonction renvoie une liste de taille 3 de sous-tableaux (ici des listes de lignes, ce que le sujet autorise).

> [!METHODE]
> Classer des éléments selon une étiquette entière : une liste de listes indicée par l'étiquette, remplie en un parcours. Réutilisé en Q18.

### Q7
> [!INDICATION]
> `subplot(a, b, k)` prend la k-ième sous-figure d'une matrice a×b numérotée de 1 à a×b en partant du haut gauche : exprimer k en fonction de i, j et n.

> [!INDICATION]
> TEST doit distinguer la diagonale (i == j → histogramme) du reste (nuage de points). ARGS2 utilise les colonnes i et j du groupe k ; ARGS3 l'histogramme de la colonne i sur toutes les données.

#### Solution
- **ARGS1** = `(n, n, i*n + j + 1)` avec `n = len(data[0]) = 6` ;
- **TEST** = `(i != j)` ;
- **ARGS2** = `(groupes[k][:, i], groupes[k][:, j], marker=mark[k])` (abscisse = attribut i, ordonnée = attribut j du groupe k, symbole `mark[k]`) ;
- **ARGS3** = `(data[:, i],)` (histogramme de l'attribut i sur l'ensemble des patients).

### Q8
> [!INDICATION]
> Diagonale = distribution d'un seul attribut ; hors diagonale = deux attributs l'un en fonction de l'autre, points étiquetés par classe.

#### Solution
- **Diagonale** : histogramme des fréquences de chaque attribut → distribution de chaque attribut isolément (centre, dispersion, forme), et pertinence d'une normalisation avant classification ;
- **Hors diagonale** : nuage de points de l'attribut i en fonction de l'attribut j avec un symbole par état → séparation visible (ou non) des classes dans chaque projection 2D, et redondance éventuelle entre attributs corrélés.

## Partie III.1 — Méthode KNN

**Rappel de cours** : KNN = k plus proches voisins. Après avoir calculé la distance euclidienne entre la donnée à classer z et chaque échantillon connu, on retient les K plus proches et on vote à la majorité. Normalisation min-max : ramener chaque attribut entre 0 et 1 pour qu'aucun attribut ne domine par son échelle. Distance euclidienne entre deux n-uplets : $\sqrt{\sum_i (x_i - z_i)^2}$. Tri fusion : diviser en deux, trier récursivement, fusionner — O(N log N).

### Q9
> [!INDICATION]
> Transformation affine qui envoie min(X) sur 0 et max(X) sur 1.

#### Solution
$$\boxed{x_{norm,j} = \frac{x_j - \min(X)}{\max(X) - \min(X)}}$$

On a bien $x_{norm} = 0$ pour $x = \min(X)$ et $x_{norm} = 1$ pour $x = \max(X)$, et toutes les valeurs sont dans [0, 1].

### Q10
> [!INDICATION]
> Un seul parcours, deux variables initialisées sur le premier élément, mises à jour si l'élément courant est plus petit / plus grand.

#### Solution
```python
def min_max(X):
    mini = X[0]
    maxi = X[0]
    for x in X:
        if x < mini:
            mini = x
        if x > maxi:
            maxi = x
    return mini, maxi
```

Complexité **linéaire** O(len(X)) : un unique parcours du vecteur.

### Q11
> [!INDICATION]
> Parcourir les N lignes de data ; pour chaque ligne x, accumuler la somme des (x[i] − z[i])² puis prendre la racine carrée (norme euclidienne).

#### Solution
```python
def distance(z, data):
    dist = []
    for x in data:
        s = 0
        for i in range(len(z)):
            s += (x[i] - z[i]) ** 2
        dist.append(s ** 0.5)
    return dist
```

Variante vectorisée numpy : `return list(np.sqrt(((data - z) ** 2).sum(axis=1)))`.

> [!PIEGE]
> Ne pas oublier la racine carrée : la somme des carrés n'est pas la distance euclidienne.

### Q12
> [!INDICATION]
> Nommer l'algorithme : couper en deux, trier chaque moitié, fusionner les deux listes triées. Le comparer au tri par insertion (complexités).

> [!INDICATION]
> Inconvénient du code proposé : que se passe-t-il en mémoire à chaque appel (tmp1, tmp2, tranches, concaténations) ?

#### Solution
C'est le **tri fusion** (*merge sort*). Son intérêt par rapport au tri par insertion : complexité **O(N log N) dans tous les cas**, contre O(N²) au pire (et en moyenne sur ordre aléatoire) pour l'insertion. Inconvénient du programme proposé : il n'est **pas en place** — chaque appel crée de nouvelles listes (`tmp1`, `tmp2`, `T1[1:]`, `[T1[0]] + fct(...)`) et la consommation mémoire est forte. Pour fusionner deux listes de longueur totale m, chaque appel de `fct` recopie une tranche et concatène des listes pour placer un seul élément : la fusion coûte O(m²), et le tri entier O(N²), comme le tri par insertion. Enfin, `fct` s'appelle récursivement une fois par élément placé : au-delà d'environ 1 000 éléments (limite de récursion par défaut de Python), le programme s'arrête sur une erreur.

### Q13
> [!INDICATION]
> La fusion de deux listes triées : si l'une est vide, renvoyer l'autre ; sinon comparer les têtes et placer la plus petite en premier, puis continuer récursivement.

#### Solution
```python
def fct(T1, T2):
    if T1 == []:
        return T2                          # ligne 1
    if T2 == []:
        return T1                          # ligne 2
    if T1[0][0] < T2[0][0]:
        return [T1[0]] + fct(T1[1:], T2)
    else:
        return [T2[0]] + fct(T1, T2[1:])   # ligne 3
```

Le tri compare les distances `T[0][0]` (premier élément de chaque couple [distance, indice]).

### Q14
> [!INDICATION]
> Partie 1 : que construit-on à partir de dist, et que fait le tri ? Partie 2 : que compte select sur les K premières lignes de T ? Partie 3 : que renvoie-t-on ?

> [!INDICATION]
> Attention : tri renvoie une nouvelle liste — que faut-il écrire à la ligne 7 pour que T soit effectivement trié ?

#### Solution
- **Partie 1 (lignes 3–7)** : `dist` = liste des N distances de z à chaque échantillon ; T = liste des couples `[distance, indice i]` ; le tri range T par distance croissante. Il faut écrire **`T = tri(T)`** (ligne 7) : `tri` renvoie une nouvelle liste et `tri(T)` seul ne modifie pas T.
- **Partie 2 (lignes 10–12)** : `select` = compteur par classe ; pour les K plus proches voisins (K premières lignes de T trié), `select[etat[T[i][1]]] += 1`.
- **Partie 3 (lignes 15–21)** : `ind` = indice du maximum de `select` (classe majoritaire), renvoyé comme prédiction.
- Variables : `T` = couples [distance, indice] triés ; `dist` = distances de z aux échantillons ; `select` = histogramme des classes parmi les K voisins ; `ind` = classe majoritaire.

> [!PIEGE]
> `T[i][1]` est l'**indice** de l'échantillon dans data/etat, pas sa classe : la classe est `etat[T[i][1]]`.

### Q15
> [!INDICATION]
> D'après le code, mat[réel, prédit] += 1 : les lignes sont les vrais états, les colonnes les états prédits. La diagonale compte les succès.

#### Solution
$$\begin{pmatrix} 23 & 4 & 7 \\ 7 & 11 & 1 \\ 5 & 2 & 40 \end{pmatrix}$$

- **Diagonale** : patients bien classés par classe (vrais positifs) ; trace = 23 + 11 + 40 = 74 succès sur 100, soit **74 %** ;
- **Première ligne** (34 patients réellement d'état 0) : 23 bien classés (≈ 67,6 %), 4 prédits 1, 7 prédits 2 ;
- **Première colonne** (35 prédits d'état 0) : 23 corrects (précision ≈ 65,7 %), 7 hernies et 5 spondylolisthésis faussement prédits « normal ».

**Rôle** : évaluer le classifieur globalement (taux de réussite = trace/total) et classe par classe (précision, rappel, erreurs caractéristiques).

### Q16
> [!INDICATION]
> Lire d'abord la courbe : entre quelles valeurs varie le taux, pour quels K est-il minimal et maximal ? La valeur pour K = 8 est-elle cohérente avec Q15 ?

> [!INDICATION]
> Interpréter l'effet de K : K très petit (décision très locale, bruit) ; K très grand (la classe majoritaire du voisinage écrase tout). Où se situe le meilleur compromis ?

> [!INDICATION]
> Critiquer : le taux maximal suffit-il pour un diagnostic ? Le gain obtenu en réglant K est-il significatif sur 100 patients ? Sur quelles données faut-il choisir K ?

#### Solution
**Lecture de la courbe** (à environ 0,5 point près) : le taux de réussite reste compris entre 69 % et 75 %. Il vaut environ 70 % pour K = 1 et 2, passe par son minimum (≈ 69 %) pour K = 3, croît ensuite irrégulièrement jusqu'à ≈ 74 % pour K = 8 (cohérent avec les 74 % de la matrice de Q15) et K = 11, puis redescend vers ≈ 71 % pour K = 18 et 19.

**Interprétation** : pour K petit, la prédiction est sensible au bruit et aux points atypiques ; pour K grand, le voisinage déborde sur les autres classes et le vote favorise la classe la plus représentée. Le taux **passe par un maximum pour K intermédiaire**, vers K = 8 à 11.

**Critique** : au mieux, environ un patient sur quatre est mal classé, ce qui ne suffit pas pour poser seul un diagnostic médical. Le réglage de K ne fait gagner qu'environ 5 points, et sur 100 patients test des écarts de 1 à 2 points entre valeurs voisines de K ne sont pas significatifs (courbe en dents de scie). Choisir K d'après ce même jeu test rend le taux affiché optimiste : il faudrait régler K par **validation croisée** sur les données d'apprentissage et garder le jeu test pour l'évaluation finale. Avec trois classes, le vote peut donner des égalités dès que K ≥ 2, que K soit pair ou impair ; le code les tranche en faveur du plus petit numéro d'état (comparaison stricte, ligne 18) : « normal » l'emporte dès qu'il est à égalité. Enfin, chaque prédiction recalcule N distances et trie N couples : le coût croît avec la taille de la base.

## Partie III.2 — Classifieur naïf bayésien

**Rappel de cours** : théorème de Bayes $P(Y=y_j \mid X=x) \propto P(Y=y_j)\,P(X \mid Y=y_j)$ ; hypothèse naïve d'indépendance des attributs : $P(X_0=x_0,\dots,X_{n-1}=x_{n-1} \mid Y=y_j) = \prod_i P(X_i=x_i \mid Y=y_j)$ ; modèle gaussien par attribut et par classe : $P(X_i=z_i \mid Y=y_j) = \frac{1}{\sqrt{2\pi\sigma^2}}\exp\!\left(-\frac{(z_i-\mu)^2}{2\sigma^2}\right)$, avec $\mu = \frac{1}{n}\sum x_i$ et $\sigma^2 = \frac{1}{n}\sum (x_i - \mu)^2$. On retient la classe qui maximise le numérateur de Bayes.

### Q17
> [!INDICATION]
> Moyenne = somme / effectif ; variance = somme des écarts à la moyenne au carré, divisée par n (formule de l'énoncé). Un parcours par fonction.

#### Solution
```python
def moyenne(x):
    n = len(x)
    s = 0
    for xi in x:
        s += xi
    return s / n

def variance(x):
    n = len(x)
    m = moyenne(x)
    s = 0
    for xi in x:
        s += (xi - m) ** 2
    return s / n
```

Complexité linéaire O(n) pour chacune, dans tous les cas (la variance appelle `moyenne` une seule fois, hors de la boucle, puis fait un second parcours).

### Q18
> [!INDICATION]
> Réutiliser separationParGroupe (Q6), convertir chaque groupe en array, puis pour chaque colonne j calculer [moyenne, variance] avec les fonctions de Q17.

#### Solution
```python
def synthese(data, etat):
    groupes = separationParGroupe(data, etat)
    res = []
    for g in groupes:
        g = array(g)
        ligne = []
        for j in range(len(g[0])):
            colonne = g[:, j]
            ligne.append([moyenne(colonne), variance(colonne)])
        res.append(ligne)
    return res
```

Structure renvoyée : 3 listes (une par état) de 6 doublets `[moyenne, variance]`, une par attribut, au format de la table de l'énoncé.

> [!PIEGE]
> Le tableau donné après la question contient des **écarts-types**, pas des variances (le modèle de liste écrit d'ailleurs σ) : lues comme variances, ses valeurs donneraient pour le patient de Q21 une probabilité du groupe 0 de l'ordre de 10⁻⁵², au lieu de 1,1·10⁻¹⁵. Incohérence d'énoncé à signaler ; pour réutiliser ce tableau dans `gaussienne(a, moy, v)`, élever au carré sa seconde valeur.

### Q19
> [!INDICATION]
> Écrire la densité de la loi normale de moyenne moy et de variance v évaluée en a (formule de l'énoncé).

#### Solution
```python
from numpy import pi, exp, sqrt

def gaussienne(a, moy, v):
    return (1 / sqrt(2 * pi * v)) * exp(-(a - moy) ** 2 / (2 * v))
```

### Q20
> [!INDICATION]
> Pour chaque groupe j : partir de l'a priori P(Y = yj) (fréquence de la classe dans etat), puis multiplier par gaussienne(z[i], moy, var) pour chaque attribut i, avec [moy, var] lu dans synthese(data, etat).

#### Solution
```python
def probabiliteGroupe(z, data, etat):
    stats = synthese(data, etat)
    N = len(data)
    n = len(z)
    nb = len(stats)
    probas = []
    for j in range(nb):
        p = list(etat).count(j) / N        # a priori P(Y = yj)
        for i in range(n):
            moy, var = stats[j][i]
            p = p * gaussienne(z[i], moy, var)
        probas.append(p)
    return probas
```

`etat` est un array numpy, sans méthode `count` : `list(etat)` le convertit d'abord en liste (ou bien `(etat == j).sum()`). La liste renvoyée contient les 3 numérateurs de Bayes (a priori × vraisemblance sous indépendance).

> [!METHODE]
> Classifieur bayésien naïf gaussien : apprendre = estimer (moyenne, variance) de chaque attribut dans chaque classe ; prédire = argmax_j [log ou non] P(yj) ∏ P(xi | yj).

### Q21
> [!INDICATION]
> Appeler probabiliteGroupe puis renvoyer l'indice du maximum (parcours classique d'argmax).

#### Solution
```python
def prediction(z, data, etat):
    probas = probabiliteGroupe(z, data, etat)
    ind = 0
    for k in range(1, len(probas)):
        if probas[k] > probas[ind]:
            ind = k
    return ind
```

`prediction(z, data, etat)` renvoie le numéro du groupe le plus probable pour z. Avec les valeurs de l'énoncé (1,1·10⁻¹⁵ ; 7,4·10⁻¹⁶ ; 5,4·10⁻¹³), c'est le groupe **2** (spondylolisthésis). C'est cohérent avec le glissement de 28,34 mm : il est à plus de quatre écarts-types des moyennes des groupes 0 et 1 (2,18 et 2,48 mm, écarts-types 6,27 et 5,48 mm), mais à 0,6 écart-type seulement de celle du groupe 2 (51,89 mm, écart-type 39,97 mm, voir le piège de Q18).

### Q22
> [!INDICATION]
> Que vaut un produit de nombreux nombres < 1 en virgule flottante ? Que devient un produit après passage au log, et l'argmax est-il conservé ?

#### Solution
Un produit de nombreuses probabilités < 1 devient rapidement inférieur à la plus petite valeur positive représentable (sous-flot → 0.0) : avec 6 attributs, l'exemple atteint déjà 10⁻¹³–10⁻¹⁵, et davantage d'attributs mènerait sous 10⁻³⁰⁸. Au logarithme, les produits deviennent des sommes :

$$\log\!\Bigl(P(Y=y_j)\prod_i P(X_i=z_i \mid Y=y_j)\Bigr) = \log P(Y=y_j) + \sum_i \log P(X_i=z_i \mid Y=y_j)$$

log étant croissante, **l'argmax est conservé** : on maximise la somme des log-probabilités, numériquement stable.

### Q23
> [!INDICATION]
> Taux de réussite = trace de la matrice de confusion / nombre de patients testés, c'est-à-dire la somme de **tous** les coefficients. Calculer cette somme pour chaque matrice avant de diviser.

> [!INDICATION]
> Discussion : quelle méthode l'emporte ici, et les deux matrices portent-elles sur le même jeu test ? Quelles hypothèses fait chacune (indépendance des attributs pour le bayésien ; aucune pour KNN, mais dépendance à K et à la normalisation) ? Dans le tableau 1, comparer incidence_bassin à orientation_bassin + pente_sacrum.

#### Solution
KNN (K = 8), effectif 34 + 19 + 47 = 100 :

$$\begin{pmatrix} 23 & 4 & 7 \\ 7 & 11 & 1 \\ 5 & 2 & 40 \end{pmatrix} \qquad \text{trace} = 74$$

$$\boxed{\text{KNN} : \frac{74}{100} = 74\ \%}$$

Naïf bayésien, effectif 40 + 20 + 60 = 120 :

$$\begin{pmatrix} 23 & 9 & 8 \\ 9 & 10 & 1 \\ 10 & 1 & 49 \end{pmatrix} \qquad \text{trace} = 82$$

$$\boxed{\text{naïf bayésien} : \frac{82}{120} \approx 68{,}3\ \%}$$

**Erreur d'énoncé à signaler** : l'énoncé annonce le jeu de 100 données test de KNN, mais la matrice totalise 120 patients (40, 20 et 60 par état réel, contre 34, 19 et 47 pour KNN) : ce n'est pas le même jeu test, et c'est l'effectif de la matrice qui compte.

**Discussion** : sur cet exemple, KNN (74 %) fait un peu mieux que le naïf bayésien (≈ 68 %), sur des jeux test différents toutefois. Les deux reconnaissent bien le spondylolisthésis (≈ 85 % et ≈ 82 %) mais confondent souvent patients normaux et hernies discales (≈ 68 % et ≈ 58 % de bien classés pour KNN, 57,5 % et 50 % pour le bayésien), dont les points se mêlent sur la figure 3. L'hypothèse d'indépendance est fausse ici : dans le tableau 1, incidence_bassin = orientation_bassin + pente_sacrum (63,03 = 22,55 + 40,48, et de même, à l'arrondi près, sur les autres lignes), ce qui pénalise le bayésien naïf. Il a en revanche une prédiction peu coûteuse (O(n) par groupe une fois `synthese` calculée), quand KNN recalcule N distances et trie à chaque patient. À environ 70 % de réussite, aucune des deux méthodes ne suffit pour poser seule un diagnostic ; pour les départager loyalement, il faudrait un même jeu test, idéalement une **validation croisée**.

> [!PIEGE]
> Ne pas diviser par 100 par réflexe : la matrice du bayésien totalise 120 patients. Écrire 82/100 = 82 % ferait conclure, à tort, que le bayésien l'emporte.

#### Compléments de cours — Partie III (apprentissage supervisé)

**KNN.** Apprentissage = mémoriser les données étiquetées (apprentissage « paresseux », rien à apprendre). Prédiction de z : distances euclidiennes à tous les échantillons, tri, K plus proches, vote majoritaire. K petit = variance élevée (bruit), K grand = biais élevé (classe majoritaire) ; K se règle par validation croisée. La matrice de confusion mat[réel, prédit] résume les erreurs ; taux de réussite = trace / total.

**Classifieur naïf bayésien.** Bayes : $P(Y=y_j \mid X=z) \propto P(Y=y_j)\prod_i P(X_i=z_i \mid Y=y_j)$ sous hypothèse d'indépendance. Modèle gaussien : chaque attribut de chaque classe est modélisé par une normale de paramètres (μ, σ²) estimés sur les données d'apprentissage (Q17–Q18). Prédiction : groupe qui maximise l'a priori × la vraisemblance (Q21). Le logarithme (Q22) évite le sous-flot des produits de petites probabilités et transforme le produit en somme, sans changer l'argmax.

## Bilan

**Méthodes à retenir** :

- **SQL** : jointure `JOIN ... ON` ou sous-requête `IN` (Q2), `GROUP BY` + `COUNT(DISTINCT idpatient)` pour compter des patients distincts (Q3) ;
- **Numpy** : stockage compact contigu, calculs vectorisés en C (Q4) ; tailles mémoire float32 = 4 o, uint8 = 1 o → 2,5 Mo pour 100 000 × 6 (Q5) ; accès ligne `M[i, :]`, colonne `M[:, j]` ;
- **Visualisation** : `subplot(n, n, i*n+j+1)`, `scatter(x, y, marker=...)` avec un marqueur par classe hors diagonale, `hist` sur la diagonale (Q6–Q8) ;
- **KNN** : normalisation min-max $x_{norm} = (x - \min)/(\max - \min)$ (Q9), min/max en un parcours O(n) (Q10), distance euclidienne (Q11), tri fusion O(N log N) en principe, mais O(N²) et non en place dans la version proposée (Q12–Q13), vote majoritaire sur K voisins avec `T = tri(T)` (Q14), matrice de confusion ligne = réel / colonne = prédit (Q15), taux de 69 % à 74 % selon K, K à régler par validation croisée (Q16) ;
- **Naïf bayésien** : moyenne/variance en O(n) (Q17), synthèse (μ, σ²) par attribut et par classe (Q18), densité gaussienne (Q19), probabilité de groupe = a priori × produit des conditionnelles (Q20), argmax (Q21), log contre le sous-flot (Q22), taux = trace / effectif de la matrice : 74 % pour KNN contre 82/120 ≈ 68 % pour le bayésien (Q23).

**Pré-requis à revoir** : requêtes SQL (jointures, agrégats, DISTINCT) ; numpy (types, tailles mémoire, vectorisation, indexation) ; matplotlib (subplot, scatter, hist) ; algorithmique du tri (fusion vs insertion, complexité, en place ou non) ; apprentissage supervisé (KNN, validation, matrice de confusion, Bayes, loi normale, hypothèse d'indépendance).

**Questions classiques transposables** : Q1–Q3 (SQL de base), Q5 (calcul d'occupation mémoire), Q6 + Q18 (regrouper par étiquette puis agréger par colonne), Q9–Q11 (normalisation et distance), Q12–Q13 (tri fusion à compléter), Q14–Q16 (KNN et validation), Q17 + Q19–Q22 (bayésien naïf gaussien et astuce du log), Q23 (taux de réussite = trace / total).

**Erreurs d'énoncé à signaler sur la copie** : la ligne 7 de `KNN` doit être `T = tri(T)` (Q14) ; le tableau de Q18 donne des écarts-types et non des variances ; la matrice du bayésien (Q23) totalise 120 patients et non 100. Les valeurs de la figure 4 (Q16) sont lues à environ 0,5 point près.
