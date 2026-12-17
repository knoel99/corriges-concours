# Mines-Ponts MP-PC-PSI — Informatique commune 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de 1 h 30, étudie les mesures du niveau de la mer effectuées par une bouée. Ses 21 questions portent sur le stockage d'une campagne, le découpage d'un signal en vagues, le tri et le contrôle statistique de leurs propriétés, l'interrogation d'une base en SQL et le calcul récursif d'une transformée de Fourier. Le langage de programmation demandé est Python.

## Partie I — Stockage interne des données

### Q1

#### Solution

Pour une durée $D$ en secondes et une fréquence $f$ en hertz, le nombre de mesures est $fD$. On enregistre donc $2\times 20\times 60=2\,400$ mesures. Les huit caractères d'une ligne, fin de ligne comprise, occupent huit octets. Hors en-tête :

$$\boxed{V_{20}=19\,200\ \text{octets}}$$

### Q2

#### Solution

Il y a deux séquences par heure, soit $15\times 24\times 2=720$ séquences. Le volume des mesures est donc :

$$V_{\mathrm{campagne}}=720\times 19\,200=13\,824\,000\ \text{octets}$$

L'en-tête est négligeable à cette échelle. Le fichier occupe **environ 14 Mo**, de l'ordre de $10^7$ octets. **Une carte de 1 Go suffit.**

### Q3

#### Solution

Supprimer un chiffre fait passer chaque ligne de huit à sept octets. Le gain rapporté à la taille initiale des mesures est de $(8-7)/8$, soit **12,5 %**. Le gain relatif sur le fichier entier est pratiquement identique, l'en-tête étant inchangé.

### Q4

#### Solution

```python
with open("donnees.txt", "r") as fichier:
    fichier.readline()
    liste_niveaux = [float(ligne) for ligne in fichier]
```

`readline()` consomme l'en-tête ; `float` accepte le caractère de fin de ligne après le nombre.

## Partie II — Analyse « vague par vague »

### Q5

#### Solution

On repère, dans l'ordre, les abscisses $Z_i$ où la courbe traverse **en descente** la droite de niveau $m=2$. Posons $Z_0=0$. Notons $C_i$ le maximum et $B_i$ le minimum de $\eta$ sur $[Z_i,Z_{i+1}]$. Les lectures à effectuer sont :

| Grandeur | Différence à lire sur la figure 2 |
|---|---|
| $H_1$ | $C_0-B_1$ |
| $H_2$ | $C_1-B_2$ |
| $H_3$ | $C_2-B_3$ |
| $T_1$ | $Z_2-Z_1$ |
| $T_2$ | $Z_3-Z_2$ |

**Les cinq valeurs numériques ne sont pas déductibles de l'extrait** : il donne le niveau moyen, mais pas la courbe graduée.

### Q6

#### Solution

La moyenne arithmétique est la somme des niveaux divisée par leur nombre, non nul par hypothèse.

```python
def moyenne(liste_niveaux):
    return sum(liste_niveaux) / len(liste_niveaux)
```

### Q7

#### Solution

Le pas est $h=0{,}5\,\mathrm{s}$. Entre deux mesures $y_i$ et $y_{i+1}$, l'aire du trapèze vaut $h(y_i+y_{i+1})/2$.

**Convention de bord :** pour les 2 400 mesures de Q1 datées à partir de zéro, le dernier instant mesuré est $1\,199{,}5\,\mathrm{s}$. Pour estimer l'intégrale jusqu'à $1\,200\,\mathrm{s}$, on prolonge ici le dernier niveau par une constante sur la demi-seconde restante.

```python
def integrale_precise(liste_niveaux):
    h = 0.5
    aire = 0.0
    for i in range(len(liste_niveaux) - 1):
        aire += h * (liste_niveaux[i] + liste_niveaux[i + 1]) / 2
    duree_mesuree = (len(liste_niveaux) - 1) * h
    return aire + (20 * 60 - duree_mesuree) * liste_niveaux[-1]

def moyenne_precise(liste_niveaux):
    return integrale_precise(liste_niveaux) / (20 * 60)
```

Si l'on ne conserve que les trapèzes entre mesures, on écrit simplement `return aire`. Diviser alors par $1\,200$ donne l'estimation qui néglige la bande terminale ; diviser par la durée mesurée donne la moyenne sur le seul intervalle couvert par les trapèzes.

### Q8

#### Solution

```python
def ind_premier_pzd(liste_niveaux):
    m = moyenne(liste_niveaux)
    for i in range(len(liste_niveaux) - 1):
        if liste_niveaux[i] > m > liste_niveaux[i + 1]:
            return i
    return -1
```

Le parcours croissant renvoie le premier indice convenable, du côté **précédant** le passage.

### Q9

#### Solution

```python
def ind_dernier_pzd(liste_niveaux, m=None):
    if m is None:
        m = moyenne(liste_niveaux)
    for i in range(len(liste_niveaux) - 2, -1, -1):
        if liste_niveaux[i] > m > liste_niveaux[i + 1]:
            return i
    return -2
```

Le premier succès dans ce parcours décroissant est le dernier passage cherché. **Si la moyenne est déjà disponible** et fournie en argument, la recherche est en $\Theta(1)$ dans le meilleur cas et en $\Theta(n)$ dans le pire cas. Si on appelle la fonction avec la seule liste, le calcul de la moyenne coûte déjà $\Theta(n)$, même si le premier test réussit.

### Q10

#### Solution

Lignes 6 et 7, dans le corps de la boucle :

```python
if liste_niveaux[i] > m > liste_niveaux[i + 1]:
    successeurs.append(i + 1)
```

L'indice succédant strictement au passage est **`i + 1`**, et non `i`.

### Q11

#### Solution

```python
def decompose_vagues(liste_niveaux):
    s = construction_successeurs(liste_niveaux)
    vagues = []
    for i in range(len(s) - 1):
        vagues.append(liste_niveaux[s[i]:s[i + 1]])
    return vagues
```

Une vague commence en `s[i]` inclus et s'arrête en `s[i + 1]` exclu. Pour l'exemple, les successeurs sont `[1, 4, 8]` ; on obtient bien `[[-1, -2, 2], [-2, -1, 6, 4]]`. S'il y a moins de deux successeurs, le résultat est `[]`.

### Q12

#### Solution

**Pour une vague définie par un bloc de Q11**, sa hauteur est l'écart entre les niveaux extrêmes de ce bloc. Si ses bornes sont les indices successeurs $a$ et $b$, la durée estimée entre les passages est $(b-a)/f$ secondes. Le bloc contient précisément $b-a$ mesures.

```python
def proprietes(liste_niveaux):
    resultat = []
    for vague in decompose_vagues(liste_niveaux):
        resultat.append([max(vague) - min(vague), len(vague) / 2])
    return resultat
```

**Distinction avec la définition continue de Q5 :** celle-ci associe à un PND la crête *avant* ce PND et le creux *après* lui. Si l'on applique littéralement cette définition aux échantillons, la période est inchangée mais il faut prendre le maximum sur le bloc précédent, y compris le tronçon initial pour $H_1$. La variante correspondante est :

```python
def proprietes_pnd(liste_niveaux):
    s = construction_successeurs(liste_niveaux)
    resultat = []
    precedent = 0
    for i in range(len(s) - 1):
        a, b = s[i], s[i + 1]
        hauteur = max(liste_niveaux[precedent:a]) - min(liste_niveaux[a:b])
        resultat.append([hauteur, (b - a) / 2])
        precedent = a
    return resultat
```

## Partie III — Contrôle des données

### Q13

#### Solution

```python
def hauteur_max(liste_niveaux):
    p = proprietes(liste_niveaux)
    if not p:
        raise ValueError("aucune vague complète")
    return max(h for h, t in p)
```

On maximise la première composante des propriétés. S'il n'y a pas de vague complète, $H_{\max}$ n'est pas défini.

### Q14

#### Solution

Pour une liste non vide, le premier appel est **`triRapide(liste, 0, len(liste) - 1)`** : les deux bornes sont incluses. On peut prendre pour pivot la hauteur de l'élément central de la sous-liste. Ligne 2 :

```python
pivot = liste[(g + d) // 2][0]
```

Pour une liste vide, on n'appelle pas l'algorithme 2 tel quel, car il lirait un pivot inexistant.

### Q15

#### Solution

La sous-liste contient $d-g+1$ éléments. Insérer au début de `triRapide`, avant le choix du pivot :

```python
    if d - g + 1 <= 15:
        triInsertion(liste, g, d)
        return
```

Les appels récursifs restent inchangés : chacun effectue ce test sur sa propre sous-liste.

### Q16

#### Solution

```python
def triInsertion(liste, g, d):
    for i in range(g + 1, d + 1):
        j = i - 1
        tmp = liste[i]
        while j >= g and liste[j][0] > tmp[0]:
            liste[j + 1] = liste[j]
            j -= 1
        liste[j + 1] = tmp
```

La partie d'indices $g$ à $i-1$ est triée avant l'insertion. On décale ses éléments de hauteur strictement supérieure à `tmp[0]`, puis on insère **le couple entier** dans la place libérée.

### Q17

#### Solution

La moyenne des hauteurs ne dépend pas de l'indice de boucle. Il suffit de la calculer une seule fois, comme l'écart type. Pour $n\ge 3$ et un écart type non nul :

```python
def skewness(liste_hauteurs):
    n = len(liste_hauteurs)
    mu = moyenne(liste_hauteurs)
    et3 = ecartType(liste_hauteurs) ** 3
    s = 0.0
    for h in liste_hauteurs:
        s += (h - mu) ** 3
    return n * s / ((n - 1) * (n - 2) * et3)
```

Avec les calculs usuels de moyenne et d'écart type en temps linéaire, le temps passe de **$\Theta(n^2)$ à $\Theta(n)$**.

### Q18

#### Solution

**Non.** Une fois la moyenne et l'écart type calculés, chaque hauteur contribue à la somme par un nombre constant d'opérations, que la puissance soit trois ou quatre. Les facteurs de normalisation coûtent un temps constant. Les deux évaluations sont donc en **$\Theta(n)$**, sur leurs domaines de définition respectifs.

## Partie IV — Base de données relationnelle

### Q19

#### Solution

**Bouées localisées en Méditerranée :**

```sql
SELECT idBouee, nomSite
FROM Bouee
WHERE localisation = 'Mediterranee';
```

**Bouées sans aucune tempête enregistrée :**

```sql
SELECT b.idBouee
FROM Bouee AS b
WHERE NOT EXISTS (
    SELECT 1
    FROM Tempete AS t
    WHERE t.idBouee = b.idBouee
);
```

**Hauteur maximale de tempête pour chaque site :**

```sql
SELECT b.nomSite, MAX(t.Hmax) AS HmaxSite
FROM Bouee AS b
LEFT JOIN Tempete AS t ON t.idBouee = b.idBouee
GROUP BY b.nomSite;
```

La jointure externe conserve les sites sans tempête, avec `NULL` pour maximum. Pour n'afficher que les sites ayant une mesure de tempête, remplacer `LEFT JOIN` par `JOIN`.

## Partie V — Analyse « spectrale »

### Q20

#### Solution

Les deux appels sur $N/2$ éléments et la combinaison en temps linéaire donnent $C(N)=2C(N/2)+\Theta(N)$. Chacun des $\log_2 N$ niveaux de combinaison coûte au total $\Theta(N)$, donc **$C(N)=\Theta(N\log N)$**.

### Q21

#### Solution

```python
from cmath import exp
from math import pi

def fft(x):
    n = len(x)
    if n == 1:
        return [x[0]]

    p = fft(x[::2])
    imp = fft(x[1::2])
    m = n // 2
    w = exp(-2j * pi / n)
    wk = 1
    X = [0j] * n
    for k in range(m):
        terme = wk * imp[k]
        X[k] = p[k] + terme
        X[k + m] = p[k] - terme
        wk *= w
    return X
```

Le cas de base est la TFD d'un singleton. Dans la boucle, `wk` vaut $w^k$ au début de l'itération $k$ ; les deux affectations sont les formules d'entrelacement de l'énoncé.

## Bilan

La campagne occupe environ 14 Mo. Dans l'analyse temporelle, la distinction entre l'indice précédant un passage et son successeur détermine à la fois le découpage en vagues et le calcul des périodes. Le contrôle porte ensuite sur les couples hauteur-période. Dans l'analyse spectrale, la réutilisation des deux demi-transformées ramène le coût de la TFD à $\Theta(N\log N)$ pour une longueur puissance de deux.
