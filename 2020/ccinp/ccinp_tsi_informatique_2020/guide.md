# CCINP TSI — Informatique 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

Dans **Autour du séquençage du génome**, une séquence est un mot sur un alphabet de quatre lettres. Le fil conducteur est la recherche d’un bloc de lettres consécutives dans un texte beaucoup plus long. L’épreuve dure **3 h sans calculatrice**. Les réponses se rédigent sur les douze pages du document réponse (DR).

| Partie | Questions | Travail demandé |
|---|---|---|
| I | Q1 à Q4 | Lire une tranche, générer une chaîne, analyser une boucle et prouver sa terminaison. |
| II | Q5 à Q20 | Programmer la recherche naïve, suivre KMP, trier et chercher dans une liste, puis évaluer une empreinte et un polynôme. |
| III | Q21 à Q24 | Choisir les lignes et colonnes utiles, relier deux tables et compter par groupe en SQL. |

La difficulté principale tient aux **indices**. En Q12, il faut suivre deux positions dans un même motif. En Q18, la position dans la liste et le degré du monôme évoluent en sens inverses.

**Gestion du temps.** On peut réserver 20 minutes à la partie I, 2 h à la partie II, 25 minutes au SQL et 15 minutes à la relecture. Les trois parties et les sous-parties de II sont indépendantes. Si la trace de KMP prend trop de temps, les Q14 à Q17 et les requêtes SQL restent accessibles. Pour s’entraîner, essayer d’abord chaque question sur le DR, puis ouvrir les indications une à une.

## Partie I — Génération d’une séquence d’ADN

**Rappel de cours.** Les indices d’une chaîne non vide de longueur $n$ vont de 0 à $n-1$. Une boucle `for` sur `range(n)` parcourt ces indices. Pour prouver la terminaison d’une boucle `while`, on étudie l’évolution des variables qui interviennent dans le test.

### Q1

> [!INDICATION]
> Écrire les indices au-dessus des premières lettres. Comparer le rôle du nombre placé après les deux-points à celui de la borne d’arrêt de `range`.

#### Solution

Il suffit de numéroter le début de `'ATCGTACGTACG'`.

| Indice | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Lettre | A | T | C | G | T | A | C |

L’indice 3 désigne la quatrième lettre. **`seq[3]` renvoie `'G'`**. La tranche `seq[2:6]` commence à l’indice 2 et s’arrête avant l’indice 6. En lisant les cases 2, 3, 4 et 5, on obtient **`'CGTA'`**.

> [!METHODE]
> Pour une tranche `seq[a:b]` avec des bornes positives ou nulles dans l’ordre et sans dépassement, vérifier que le résultat contient `b - a` caractères.

### Q2

> [!INDICATION]
> Relire la double inégalité de l’annexe pour choisir les paramètres de `randint`. Le plus grand chiffre prévu par l’énoncé doit pouvoir sortir.

> [!INDICATION]
> Écrire les lettres dans l’ordre des quatre tirages possibles. Comment passer d’un chiffre compris entre 1 et 4 à un indice de chaîne commençant à 0 ?

#### Solution

L’annexe utilise `numpy.random.randint`. Pour inclure 4 dans les tirages, on place la borne d’arrêt à 5. La chaîne `"ACGT"` joue le rôle d’un tableau de correspondance.

| Tirage `k` | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Indice `k - 1` | 0 | 1 | 2 | 3 |
| Lettre | A | C | G | T |

```python
from numpy.random import randint

def generation(n):
    seq = ""
    for _ in range(n):
        k = randint(1, 5)
        seq += "ACGT"[k - 1]
    return seq
```

Après $r$ tours de boucle, `seq` contient les $r$ lettres correspondant aux $r$ tirages déjà faits. Pour un entier naturel `n`, la fonction renvoie donc **une chaîne de `n` lettres de l’alphabet demandé**. Si `n` vaut 0, elle renvoie la chaîne vide.

> [!PIEGE]
> Deux fonctions Python portent le nom `randint`. Celle du module standard `random` inclut la borne droite. Celle de NumPy, indiquée ici, l’exclut. L’import fixe la convention utilisée par le programme.

### Q3

> [!INDICATION]
> Suivre les compteurs du DR3 sur un mot court contenant deux fois la même lettre. Examiner ensuite ce que la dernière ligne fait de chacun de ces compteurs.

#### Solution

La lecture commence sur la dernière lettre. À chaque tour, une seule branche est exécutée, puis `i` diminue. Les trois tests explicites dénombrent `A`, `C` et `G`. Comme seules quatre lettres sont autorisées, le `else` dénombre `T`.

Pour une chaîne non vide, la dernière ligne divise chaque effectif par la longueur totale et le multiplie par 100. On obtient donc **les pourcentages de A, C, G et T sous forme de liste**, dans cet ordre.

Par exemple, avec `'CAAT'`, les compteurs valent 2, 1, 0 et 1. Le résultat en Python 3 est `[50.0, 25.0, 0.0, 25.0]`. La somme vaut bien 100.

> [!PIEGE]
> La boucle ne s’exécute jamais sur une chaîne vide. La ligne `return` s’exécute tout de même et provoque une division par zéro.

### Q4

> [!INDICATION]
> Identifier l’instruction commune aux quatre branches. Compter le nombre de lettres qui restent à examiner juste avant un tour.

#### Solution

La variable demandée est **`i`**. Sur une entrée de longueur $n$, elle part de $n-1$. Quelle que soit la lettre lue, le tour exécute une seule fois `i -= 1`.

Un *variant de boucle* est une quantité entière naturelle qui décroît strictement à chaque itération. Ici, il reste à examiner les indices de 0 à `i` inclus. On prend donc

$$V=i+1.$$

Le variant commence à $n$ et perd une unité à chaque tour. Lorsqu’il vaut 0, `i` vaut $-1$ et le test `i >= 0` échoue. Cela prouve la terminaison de la boucle.

Il y a exactement $n$ passages. Chacun demande au plus trois comparaisons de lettres et un nombre constant de mises à jour. Le calcul des quatre pourcentages a aussi un coût constant. **Le temps est en $\Theta(n)$** et la fonction utilise un nombre constant de compteurs.

> [!METHODE]
> Une preuve de terminaison doit prendre en compte chaque branche. Si une seule des quatre branches oubliait la décrémentation, la lettre correspondante pourrait être relue indéfiniment.

## Partie II — Recherche d’un motif

Le texte $S$ de l’énoncé est appelé `T` dans les fonctions du DR. On note $n$ sa longueur et $m$ celle du motif `M`. Les lettres du motif doivent être **consécutives**. Dans `ACTGGTCACT`, `TGG` apparaît dès l’indice 2.

## II.1 — Algorithme naïf

**Rappel de cours.** Une recherche naïve examine tous les départs possibles dans l’ordre. Pour estimer son coût maximal, on compte les départs puis le nombre de comparaisons qu’un départ peut exiger.

### Q5

> [!INDICATION]
> Placer le motif tout à droite du texte. En déduire le dernier indice à essayer, puis la borne d’arrêt de la boucle extérieure.

> [!INDICATION]
> Au départ `i`, faire mesurer à `j` la longueur déjà reconnue. Distinguer l’échec d’une tentative de l’échec de la recherche entière.

#### Solution

Si l’essai commence à `i`, la dernière lettre à lire est à la position $i+m-1$. Elle peut atteindre la position $n-1$, donc le dernier départ admissible est $n-m$. On utilise `range(n - m + 1)`.

```python
def recherche(M, T):
    m, n = len(M), len(T)
    for i in range(n - m + 1):
        j = 0
        while j < m and T[i + j] == M[j]:
            j += 1
        if j == m:
            return i
    return -1
```

Au début de chaque tour de la boucle intérieure, les `j` premières lettres du motif ont été reconnues. On peut avancer tant qu’il reste une lettre à comparer et qu’il y a égalité. L’ordre des tests évite d’accéder à `M[m]`.

Quand `j == m`, le motif est entier et le parcours des départs est croissant. C’est donc **la première occurrence**. Si la boucle extérieure se termine sans succès, on renvoie **`-1`**.

| Appel | Résultat | Vérification |
|---|---:|---|
| `recherche('ACT', 'ACTGGTCACT')` | 0 | La première occurrence l’emporte sur la dernière. |
| `recherche('CACT', 'ACTGGTCACT')` | 6 | Le dernier départ possible est essayé. |
| `recherche('TAG', 'ACTGGTCACT')` | -1 | Aucun bloc contigu ne convient. |

Si le motif dépasse la longueur du texte, aucun départ n’est possible. Si le motif est vide, le premier test de succès donne 0.

> [!PIEGE]
> Un `return -1` placé dans la boucle `for` ferait échouer la recherche dès le premier mauvais départ. L’exemple `CACT` permet de repérer cette faute.

### Q6

> [!INDICATION]
> Construire mentalement un texte rempli d’une seule lettre et un motif qui diffère de ce texte seulement à sa dernière lettre. Combien de comparaisons effectue chaque essai ?

> [!INDICATION]
> Une fois le nombre d’opérations estimé, utiliser les unités du débit pour retrouver la durée en secondes.

#### Solution

Pour un motif non vide qui tient dans le texte, il y a $n-m+1$ positions de départ. On peut aller jusqu’à la dernière comparaison à chacune d’elles. Un texte entièrement constitué de `A` et un motif de 49 lettres `A` suivies d’un `C` réalisent ce cas pour la longueur demandée.

$$C_{\max}=m(n-m+1).$$

Pour $n=3\times10^9$ et $m=50$, le produit vaut $149\,999\,997\,550$. Pour estimer le temps sans calculatrice, on peut remplacer $n-49$ par $n$. En comptant une comparaison de lettres comme une opération, on obtient

$$C_{\max}\simeq 50\times3\times10^9.$$

$$\boxed{C_{\max}\simeq 1{,}5\times10^{11}\ \text{opérations}}$$

La durée pour un débit $D$ exprimé en opérations par seconde est

$$t=\frac{C_{\max}}{D}.$$

Avec le débit annoncé de $10^{12}$ opérations par seconde, le rapport des puissances de dix vaut $10^{-1}$. Ainsi

$$\boxed{t\simeq 0{,}15\ \mathrm{s}}.$$

> [!METHODE]
> Une complexité en $O(nm)$ donne un ordre de croissance. Le décompte des comparaisons et la convention sur le coût d’une comparaison permettent ici de donner un temps estimé. Une occurrence trouvée au début du texte réduirait fortement la durée.

### Q7

> [!INDICATION]
> Dessiner les morceaux de la première chaîne en plaçant chaque nouveau morceau juste après le précédent. À combien de recherches de la Q6 ce découpage conduit-il ?

#### Solution

Le découpage se fait par blocs disjoints de 50 lettres. Les deux séquences ont chacune $3\times10^9$ caractères. Le nombre de recherches est donc

$$B=\frac{n}{m}.$$

$$B=6\times10^7.$$

Chaque recherche peut demander le temps calculé en Q6. La durée totale estimée dans le pire cas s’obtient par multiplication.

$$t_{\mathrm{total}}=B\,t.$$

$$t_{\mathrm{total}}\simeq 6\times10^7\times0{,}15\ \mathrm{s}.$$

$$\boxed{t_{\mathrm{total}}\simeq 9\times10^6\ \mathrm{s}}$$

En divisant par 3 600, on trouve **2 500 h**. Comme 100 jours représentent 2 400 h, il reste encore 100 h, soit 4 jours et 4 h. La durée est donc d’environ **104 jours**.

**La méthode est peu adaptée à cette comparaison.** L’essentiel du coût vient des passages répétés sur la seconde séquence. Le produit du nombre de morceaux, de l’ordre de $n/m$, par le coût maximal d’une recherche, de l’ordre de $nm$ ici, conduit à un coût global quadratique en $n$.

> [!PIEGE]
> Il y a deux décomptes. Dans la première chaîne, le début du bloc suivant avance de 50 positions. Dans la seconde, l’algorithme naïf avance d’une seule position après un échec.

## II.2 — Algorithme de Knuth-Morris-Pratt (1970)

Quand une comparaison échoue après plusieurs succès, un morceau de la zone déjà lue peut servir au prochain essai. KMP détermine à l’avance, à partir du motif seul, quelle longueur on peut conserver.

## II.2.a — Préfixe et suffixe

**Rappel de cours.** Un préfixe se lit à partir de la première lettre et un suffixe se termine à la dernière. Le sujet exclut le mot entier. On appelle *bord* un mot qui est à la fois préfixe et suffixe propres.

### Q8

> [!INDICATION]
> Pour chaque longueur autorisée, lire un bloc à gauche et un bloc à droite du motif. Conserver l’ordre de lecture des lettres dans les deux cas.

#### Solution

Le mot `ACGTAC` a six lettres. Les longueurs propres non nulles vont donc de 1 à 5.

| Longueur | Préfixe | Suffixe |
|---:|---|---|
| 1 | `A` | `C` |
| 2 | `AC` | `AC` |
| 3 | `ACG` | `TAC` |
| 4 | `ACGT` | `GTAC` |
| 5 | `ACGTA` | `CGTAC` |

Les deux colonnes donnent **tous les préfixes et suffixes non vides**. Avec la convention qui admet le mot vide, ajouter `''` de longueur 0 aux deux colonnes. L’algorithme représentera par 0 l’absence de bord non vide.

> [!PIEGE]
> Pour un suffixe de longueur 3, partir de la troisième lettre en comptant depuis la fin, puis lire vers la droite. Inverser les trois dernières lettres donnerait un autre mot.

### Q9

> [!INDICATION]
> Partir de la plus grande longueur permise et diminuer cette longueur tant que les deux blocs diffèrent. Les blocs peuvent se recouvrir.

#### Solution

Dans le tableau de Q8, les colonnes coïncident à la longueur 2 et diffèrent pour toutes les longueurs supérieures. Le plus long bord de `ACGTAC` est donc **`AC`**.

Pour `ACAACA`, on peut arrêter la comparaison au premier succès en descendant les longueurs.

| Longueur essayée | Début | Fin | Accord |
|---:|---|---|---|
| 5 | `ACAAC` | `CAACA` | Non |
| 4 | `ACAA` | `AACA` | Non |
| 3 | `ACA` | `ACA` | Oui |

Le plus long bord de `ACAACA` est **`ACA`**. La lettre `A` seule convient aussi, mais elle est plus courte.

## II.2.b — Algorithme de Knuth-Morris-Pratt

Les fonctions des DR6 et DR7 utilisent un **motif non vide**. Le DR6 compare le motif avec lui-même pour préparer une table. Le DR7 utilise ensuite cette table pour chercher le motif dans un texte.

### Q10

> [!INDICATION]
> Repérer l’objet qui suit `return`, son initialisation et les arguments des appels à `append`.

#### Solution

La variable `F` est initialisée avec `[0]`. Les ajouts successifs sont des entiers, soit `0`, soit `j + 1`. La fonction renvoie `F` tout entière. Son type Python est donc **`list`**, et ses éléments sont des **`int`**.

À l’indice `i`, on a écrit la longueur du plus long bord du mot `M[:i+1]`. Pour un mot réduit à une lettre, cette longueur est nulle, ce qui explique le premier élément de la liste. Une fois le calcul terminé, il y a une valeur par lettre de `M`.

### Q11

> [!INDICATION]
> Vérifier la ponctuation de chaque en-tête de bloc et le symbole utilisé pour tester l’égalité de deux lettres.

> [!INDICATION]
> Reprendre ensuite la fonction du début, en cherchant pour chaque nom sa première affectation ou son passage en paramètre. Que se passe-t-il au premier test de boucle ?

#### Solution

On relève deux **erreurs de syntaxe** dans le DR6.

- Ligne 6, `=` sert à affecter une valeur. Le test d’égalité demande `if M[i] == M[j]:`.
- Ligne 10, le bloc alternatif doit commencer par `else:`.

La ligne 5 pose aussi un problème à **l’exécution**. La fonction ne reçoit que `M` et ne définit jamais `m`. En l’absence de variable globale de ce nom, le premier test provoquerait une `NameError`. On remplace `m` par `len(M)`, ce qui conserve les numéros de lignes du DR6.

```python
def fonctionannexe(M):
    F = [0]
    i = 1
    j = 0
    while i < len(M):
        if M[i] == M[j]:
            F.append(j + 1)
            i = i + 1
            j = j + 1
        else:
            if j > 0:
                j = F[j - 1]
            else:
                F.append(0)
                i = i + 1
    return F
```

En cas d’égalité, on prolonge de 1 le bord essayé et on range sa longueur. En cas d’échec avec `j > 0`, il reste un bord plus court à essayer. Quand `j` est déjà nul et que les lettres diffèrent, même le bord vide ne peut se prolonger. On enregistre alors 0.

> [!METHODE]
> Pour contrôler cette fonction, vérifier qu’au début de chaque tour `len(F) == i`. Chaque ajout à la liste doit s’accompagner d’une avancée de `i`, et chaque repli doit laisser ces deux quantités inchangées.

### Q12

> [!INDICATION]
> Écrire `ACAACA` avec ses indices de 0 à 5. Repérer les deux lettres à comparer avant de modifier les indices.

> [!INDICATION]
> Une ligne du tableau du DR6 est demandée pour chaque passage dans `while`. Vérifier si toutes les branches font un `append`.

#### Solution

Le motif se lit ainsi.

| Indice | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Lettre | A | C | A | A | C | A |

Dans le tableau, la comparaison utilise les indices **avant** le tour. Les trois dernières colonnes donnent l’état **après** ce tour.

| Tour | Test et action | `i` | `j` | `F` |
|---|---|---:|---:|---|
| Initialisation | Premier bord fixé | 1 | 0 | `[0]` |
| 1 | `C` diffère de `A`, ajouter 0 | 2 | 0 | `[0, 0]` |
| 2 | Deux `A`, ajouter 1 | 3 | 1 | `[0, 0, 1]` |
| 3 | `A` diffère de `C`, se replier sur `F[0]` | 3 | 0 | `[0, 0, 1]` |
| 4 | Deux `A`, ajouter 1 | 4 | 1 | `[0, 0, 1, 1]` |
| 5 | Deux `C`, ajouter 2 | 5 | 2 | `[0, 0, 1, 1, 2]` |
| 6 | Deux `A`, ajouter 3 | 6 | 3 | `[0, 0, 1, 1, 2, 3]` |

Le troisième passage mérite une vérification. Le bord `A` de `ACA` ne se prolonge pas en `AC`, car la lettre à l’indice 3 est `A`. La ligne 12 ramène `j` à 0. Au quatrième tour, on compare donc cette même lettre à `M[0]` et on obtient le bord `A` de `ACAA`.

En fin de sixième tour, `i` atteint la longueur du motif et le test devient faux. La sortie est **`[0, 0, 1, 1, 2, 3]`**. La dernière valeur est bien la longueur du bord trouvé en Q9.

### Q13

> [!INDICATION]
> Avant le test de la ligne 6 du DR7, repérer dans le texte le bloc de lettres déjà reconnu. Exprimer son début à l’aide des deux indices.

> [!INDICATION]
> Pour les lignes 12 à 16, distinguer l’échec après plusieurs succès et l’échec dès la première lettre. Dans chaque cas, déterminer quel indice doit changer et quelle information reste valable.

#### Solution

Avant une comparaison, `i` désigne la position à lire dans le texte et `j` le nombre de lettres déjà reconnues du motif. Cela donne l’**invariant** `T[i-j:i] == M[:j]`. Au départ, ces deux tranches sont vides.

| Lignes du DR7 | Interprétation |
|---|---|
| 2 | `fonctionannexe(M)` construit la table des longueurs de bords qui permettra les replis. |
| 3 et 4 | `i` et `j` partent de 0. Si le texte est non vide, on compare d’abord sa première lettre à celle du motif. |
| 5 | La boucle continue tant qu’une lettre du texte reste disponible. |
| 6 à 8 | Les lettres coïncident et `j` est l’indice de la dernière lettre du motif. L’occurrence se termine en `i`. La ligne 8 renvoie son début **`i - j`**. |
| 6, puis 9 à 11 | Les lettres coïncident et il reste des lettres du motif à reconnaître. On avance `i` et `j` ensemble. Le début de l’essai reste le même. |
| 12 à 14 | Les lettres diffèrent après `j` succès. Si `j > 0`, on remplace `j` par `F[j - 1]` et on réexamine `T[i]`. |
| 12, puis 15 et 16 | Les lettres diffèrent avec `j == 0`. Aucun succès n’est à conserver. Seul `i` avance. |
| 17 | Le texte a été parcouru sans occurrence complète. La réponse est **`-1`**. |

**Pourquoi le repli est-il correct ?** Les `j` lettres déjà lues sont `M[:j]`. Un départ plus à droite qui réutilise certaines de ces lettres doit conserver un suffixe de ce bloc, et ce suffixe doit être un préfixe du motif. Le plus long possible a pour longueur `F[j - 1]`. Conserver ce bord revient à choisir le premier départ encore possible. On ne saute donc aucune occurrence, et le premier succès est bien le plus à gauche.

Par exemple, cherchons `ACAACA` dans `ACACAACA`. Après trois succès, le `C` d’indice 3 dans le texte diffère du `A` d’indice 3 dans le motif. La valeur `F[2]` vaut 1. Le dernier `A` du bloc `ACA` déjà lu sert de début au nouvel essai. On compare le même `C` à `M[1]` et on trouve finalement le motif à **l’indice 2**.

> [!METHODE]
> Pour justifier la rapidité de KMP, compter séparément les avancées et les replis. Chaque avancée de `i` augmente `j` d’au plus 1. Chaque repli diminue strictement `j`, qui reste positif ou nul. Il ne peut donc y avoir plus de replis que d’avancées. Le même raisonnement vaut pour la construction de `F`. Le coût total est en $O(n+m)$.

## II.3 — Algorithme utilisant la structure de liste

On veut maintenant retrouver un mot parmi les sous-chaînes d’un texte. La recherche dichotomique exige une liste ordonnée. On étudie donc d’abord le tri, puis la recherche dans la liste obtenue.

### Q14

> [!INDICATION]
> Supposer que les éléments qui précèdent la case courante sont déjà triés. Quel élément faut-il sauvegarder avant de déplacer ses voisins ?

> [!INDICATION]
> Imaginer une case libre que l’on déplace vers la gauche. À chaque étape, décider si la valeur placée juste à sa gauche doit passer à sa droite.

#### Solution

Au début du tour d’indice `i`, la partie `L[:i]` est triée. C’est vrai pour `i = 1` puisqu’elle contient un seul élément. On met `L[i]` de côté dans `cle` pour pouvoir écrire dans sa case.

```python
def triinsertion(L):
    for i in range(1, len(L)):
        cle = L[i]
        j = i
        while j > 0 and L[j - 1] > cle:
            L[j] = L[j - 1]
            j -= 1
        L[j] = cle
    return L
```

Le décalage déplace exactement les valeurs strictement plus grandes que `cle`. À l’arrêt, la case `j` est soit au début de la liste, soit précédée d’un élément inférieur ou égal à la clé. En y insérant la clé, on obtient `L[:i+1]` triée avec les mêmes éléments qu’avant le tour. Cela prouve que **la liste entière est triée sur place** à la fin.

Par exemple, pour insérer 3 dans le préfixe trié de `[2, 5, 7, 3]`, on décale d’abord 7 puis 5 vers la droite. Comme 2 est inférieur à 3, on s’arrête et on écrit 3 à l’indice 1. On obtient `[2, 3, 5, 7]`.

> [!PIEGE]
> Tester `j > 0` avant de lire `L[j - 1]`. En Python, `L[-1]` désigne le dernier élément, ce qui peut masquer une erreur à l’extrémité gauche.

### Q15

> [!INDICATION]
> Repérer l’unique comparaison qui porte sur les valeurs de la liste. Examiner son sens en Python lorsque ses deux opérandes sont des chaînes.

#### Solution

**Aucune modification du code n’est nécessaire.** Python compare deux chaînes dans l’ordre lexicographique. Sur les quatre majuscules du sujet, l’ordre est A, C, G, T.

- `CAT` vient avant `CG`, car, après le `C` commun, la lettre `A` précède `G`.
- `CA` vient avant `CAT`, car un préfixe propre précède le mot qu’il commence.

Ainsi le test `L[j - 1] > cle` ordonne correctement les chaînes. Une comparaison peut toutefois lire plusieurs lettres lorsque le préfixe commun est long.

### Q16

> [!INDICATION]
> Délimiter par deux indices la zone où la valeur peut encore se trouver. Que permet d’écarter une comparaison au milieu de cette zone ?

> [!INDICATION]
> Tester au brouillon un intervalle réduit à une case. Après un échec sur cette case, la boucle doit pouvoir s’arrêter.

#### Solution

On choisit de renvoyer **un indice de la valeur cherchée**, et **`-1` en cas d’absence**. Les bornes `gauche` et `droite` sont incluses. Si la liste est vide, la borne droite vaut déjà $-1$.

```python
def recherchedichotomique(a, L):
    gauche, droite = 0, len(L) - 1
    while gauche <= droite:
        milieu = (gauche + droite) // 2
        if L[milieu] == a:
            return milieu
        if L[milieu] < a:
            gauche = milieu + 1
        else:
            droite = milieu - 1
    return -1
```

Si `L[milieu]` est trop petit, tous les éléments à sa gauche sont eux aussi trop petits. On reprend juste à droite du milieu. Dans le cas inverse, après avoir écarté l’égalité, on conserve les indices strictement inférieurs à `milieu`. Ainsi, tant que `a` est présent, au moins une occurrence reste dans la zone de recherche.

Après $k$ essais infructueux dans une liste de $N$ nombres, il reste au plus $N/2^k$ candidats. Dès que ce nombre est inférieur à 1, la zone est vide. Pour une liste non vide, le nombre maximal de tours est

$$k_{\max}=\lfloor\log_2 N\rfloor+1.$$

Chaque tour a un coût constant pour des nombres. **La recherche est en $O(\log N)$ dans le pire cas**, contre $O(N)$ pour un parcours séquentiel. Avec 1 000 éléments, 10 tours suffisent puisque $2^{10}=1\,024$.

> [!METHODE]
> Séparer le coût de préparation de celui d’une recherche. Le gain logarithmique concerne une liste déjà triée. Fabriquer puis trier la liste de tous les sous-mots peut être coûteux. Les deux indices évitent aussi de copier des tranches à chaque étape.

## II.4 — Fonction de hachage et évaluation de polynôme

**Rappel de cours.** Dans une écriture en base $b$, le chiffre de droite a pour poids 1. En allant d’un rang vers la gauche, on multiplie le poids par $b$. On retrouve donc les puissances successives de la base.

## II.4.a — Fonction de hachage, algorithme de Karp-Rabin

### Q17

> [!INDICATION]
> Recopier le codage des quatre lettres de cette sous-partie. Écrire les trois poids au-dessus des chiffres, puis effectuer la division euclidienne seulement après la conversion.

#### Solution

Le codage attribue les chiffres 0, 1, 2, 3 respectivement à `A`, `C`, `G` et `T`. Pour les chiffres $a_2$, $a_1$ et $a_0$, la valeur décimale avant réduction est

$$N=16a_2+4a_1+a_0.$$

**Pour `CCC`**, les chiffres sont `111` en base 4.

$$N=1\times16+1\times4+1.$$

$$21=1\times13+8.$$

$$\boxed{h(\mathrm{CCC})=8}$$

**Pour `ACG`**, les chiffres sont `012` en base 4.

$$N=0\times16+1\times4+2.$$

$$6=0\times13+6.$$

$$\boxed{h(\mathrm{ACG})=6}$$

**Pour `GAG`**, les chiffres sont `202` en base 4.

$$N=2\times16+0\times4+2.$$

$$34=2\times13+8.$$

$$\boxed{h(\mathrm{GAG})=8}$$

Les valeurs décimales de `CCC` et `GAG` diffèrent de 13. Leur reste est donc identique. C’est une **collision**.

> [!PIEGE]
> Des empreintes différentes permettent d’écarter une égalité. En cas d’empreintes égales, il faut encore comparer les mots pour conclure.

## II.4.b — Évaluation de polynôme, algorithme de Hörner

Le symbole $n$ désigne maintenant le degré du polynôme non nul. Sa liste de coefficients va de $a_n$ à $a_0$ et contient donc $n+1$ éléments. Les fonctions acceptent aussi `[0]` pour le polynôme nul.

### Q18

> [!INDICATION]
> Pour une liste de trois coefficients, écrire le polynôme du second degré correspondant. Associer à chaque indice de la liste l’exposant qui lui revient.

#### Solution

Le premier coefficient multiplie $b^n$ et le dernier multiplie $b^0$. Chaque augmentation de l’indice fait perdre une unité à l’exposant. On additionne les termes `P[i] * b ** (n - i)`. Le nom `eval` est imposé par le DR10.

```python
def eval(P, b):
    n = len(P) - 1
    valeur = 0
    for i in range(n + 1):
        valeur += P[i] * b ** (n - i)
    return valeur
```

Le calcul donne **$P(b)$**. Par exemple, les chiffres de `GAG` forment la liste `[2, 0, 2]`. Pour `b = 4`, on retrouve 34 avant réduction modulo 13.

Le modèle du sujet compte $k-1$ multiplications pour former une puissance d’exposant $k$ strictement positif. La puissance d’exposant 0 ne demande aucune multiplication. Le coût des seules puissances est donc

$$C_{\mathrm{puissances}}=\frac{n(n-1)}{2}.$$

On a sommé les entiers de 0 à $n-1$. Les produits par les coefficients et les additions ne demandent qu’un travail linéaire supplémentaire. Le coût total est **quadratique dans le modèle donné**.

> [!METHODE]
> Pour déceler une inversion des coefficients, choisir une liste dont les extrémités diffèrent. Par exemple, `eval([1, 2, 3], 0)` doit donner 3, le terme constant.

### Q19

> [!INDICATION]
> Développer mentalement l’expression emboîtée pour trois coefficients. Quelle valeur faut-il garder d’une étape à l’autre pour ne calculer aucune puissance séparément ?

#### Solution

On initialise l’accumulateur au premier coefficient de la liste. Pour chaque coefficient suivant, on multiplie l’accumulateur par `b`, puis on ajoute ce coefficient.

```python
def hornerit(P, b):
    valeur = P[0]
    for i in range(1, len(P)):
        valeur = valeur * b + P[i]
    return valeur
```

Pour `P = [1, 2, 3]` et `b = 4`, l’accumulateur passe par les valeurs suivantes.

| Étape | Calcul | Valeur |
|---|---|---:|
| Initialisation | Premier coefficient | 1 |
| Indice 1 | $1\times4+2$ | 6 |
| Indice 2 | $6\times4+3$ | 27 |

Après l’indice $i$, la valeur est celle du polynôme formé des $i+1$ premiers coefficients, évalué en $b$. Multiplier par $b$ augmente de 1 chaque exposant, puis le coefficient suivant fournit le nouveau terme constant. À la fin, on a donc bien **$P(b)$**.

Les $n$ tours demandent **$n$ multiplications et $n$ additions**, avec une affectation à chaque tour en plus de l’initialisation. Le temps est linéaire et l’espace auxiliaire constant.

### Q20

> [!INDICATION]
> Identifier le rôle du dernier élément que le DR11 isole dans `s`. Écrire la relation entre le polynôme complet et celui dont la liste de coefficients est `s1`.

> [!INDICATION]
> Repérer une longueur de liste pour laquelle la valeur est connue sans effectuer le moindre appel récursif.

#### Solution

Pour plus d’un coefficient, `s` est le terme constant et `s1` représente le polynôme $Q$ dont les coefficients sont $a_n$ jusqu’à $a_1$. Les puissances portées par ces coefficients dans $Q$ sont inférieures d’une unité à celles de $P$. On a donc

$$P(b)=b\,Q(b)+a_0.$$

Avec un seul coefficient, le polynôme est constant. On peut maintenant compléter les lignes 2, 3 et 7 du DR11.

```python
def hornerrec(P, b):
    if len(P) == 1:
        return P[0]
    else:
        s = P[len(P) - 1]
        s1 = P[0:len(P) - 1]
        return b * hornerrec(s1, b) + s
```

La longueur diminue de 1 à chaque appel jusqu’à 1. En remontant les appels pour `[1, 2, 3]` en 4, on obtient d’abord 1 pour `[1]`, puis 6 pour `[1, 2]` et enfin **27** pour la liste complète. Ce sont les étapes de Q19 dans le même ordre.

> [!PIEGE]
> La version récursive conserve le nombre linéaire d’opérations arithmétiques. En Python, la tranche du DR11 crée aussi une nouvelle liste à chaque appel. Les copies portent successivement sur $n$ éléments, puis $n-1$, jusqu’à 1. Leur coût cumulé est quadratique. La boucle de Q19 évite ces copies.

## Partie III — Collection Française de Bactéries Phytopathogènes

**Rappel de cours.** Une ligne d’`Echantillon` décrit un échantillon. Une ligne de `Sequence` décrit un travail, identifié par son code. La colonne `ADN` permet de relier les deux tables. En SQL, `WHERE` filtre les lignes et `SELECT` précise quelles colonnes ou quels calculs afficher. Les requêtes ci-dessous utilisent les dates textuelles du sujet, les guillemets doubles pour les identifiants et les apostrophes pour les valeurs textuelles.

### Q21

> [!INDICATION]
> Appliquer la condition de date aux lignes visibles du tableau 2. Examiner ensuite le rôle de `COUNT(*)` et la portée des points de suspension du tableau.

#### Solution

On reprend la requête du sujet en délimitant les identifiants.

```sql
SELECT COUNT(*)
FROM "Sequence"
WHERE "Date" = '01-03-2018';
```

On part de `Sequence`, on retient les travaux du 1er mars 2018 et on compte toutes les lignes retenues. Sans regroupement, le résultat est **une seule ligne contenant un seul entier**, le nombre de travaux du jour.

Les codes `A` et `B` satisfont la condition. La ligne `AGZ` est datée du 10 mars. Sur les trois lignes explicites, le résultat est donc **2**. Comme d’autres lignes sont omises, le total de la table complète est **au moins 2**. Sa valeur exacte reste inconnue.

### Q22

> [!INDICATION]
> Lire l’expression d’algèbre relationnelle de l’intérieur vers l’extérieur. Distinguer la condition qui sélectionne des lignes de l’attribut qui doit apparaître dans le résultat.

#### Solution

La sélection, notée $\sigma$, retient les lignes pour lesquelles le champ `Gène` vaut `leuS`. La projection, notée $\pi$, ne garde que le champ `ADN`. La projection en algèbre relationnelle donne un ensemble de valeurs. On emploie donc **`DISTINCT`**.

```sql
SELECT DISTINCT "ADN"
FROM "Sequence"
WHERE "Gène" = 'leuS';
```

Par exemple, le code `AGZ` fait apparaître l’identifiant 2028 dans le résultat. Un second travail portant sur le même identifiant et le même gène ne doit pas le faire apparaître deux fois.

### Q23

> [!INDICATION]
> Dans quelle table se trouvent les critères de date et d’employé ? Dans quelle table se trouve l’information à afficher ? Repérer le champ commun.

#### Solution

Les critères sont dans `Sequence`, désignée par l’alias `s`. La colonne `Espèce` appartient à `Echantillon`, désignée par `e`. La jointure associe un travail à son échantillon par égalité des identifiants `ADN`. On filtre ensuite les travaux de Martin le 10 mars 2018.

```sql
SELECT DISTINCT e."Espèce"
FROM "Sequence" AS s
JOIN "Echantillon" AS e ON e."ADN" = s."ADN"
WHERE s."Employé" = 'Martin'
  AND s."Date" = '10-03-2018';
```

**Chaque espèce retenue apparaît une seule fois**, même si plusieurs travaux ou plusieurs échantillons conduisent à cette espèce.

> [!PIEGE]
> La ligne `AGZ` fournit bien l’identifiant 2028 pour Martin à cette date. L’extrait d’`Echantillon` ne montre aucune ligne pour 2028. On peut écrire la jointure sans pouvoir déduire du tableau le nom de l’espèce correspondante.

### Q24

> [!INDICATION]
> Observer les lignes `B` et `AGZ`. Quelles valeurs se répètent alors que les codes sont différents ? Choisir l’unité à dénombrer avant d’écrire l’agrégat.

> [!INDICATION]
> Déterminer quelle colonne doit être commune à toutes les lignes d’un groupe pour obtenir un résultat par employé.

#### Solution

Un échantillon est repéré par `ADN`. Les codes `B` et `AGZ` correspondent tous deux à Martin et à l’identifiant 2028. Sur ces deux lignes, on compte deux travaux et **un seul échantillon**.

On interprète donc la demande comme le nombre d’échantillons distincts traités par chaque employé. `GROUP BY` constitue un groupe par employé et `COUNT(DISTINCT ...)` compte les identifiants différents à l’intérieur de ce groupe.

```sql
SELECT "Employé", COUNT(DISTINCT "ADN") AS nb_echantillons
FROM "Sequence"
GROUP BY "Employé";
```

Remplacer l’agrégat par `COUNT(*)` donnerait le nombre de travaux par employé. Si le terme « prélevés » désigne littéralement le geste de prélèvement, les tables ne suffisent pas pour l’attribuer. Elles renseignent uniquement le responsable de l’obtention de la séquence.

## Bilan

Pour vérifier sa copie, on peut reprendre cinq contrôles courts.

- **Bornes et terminaison.** Sur une tranche, identifier la première position exclue. Pour une boucle, écrire le nombre d’éléments encore à traiter et vérifier son évolution dans chaque branche.
- **Coût d’une recherche.** Distinguer les positions essayées dans le texte et les blocs découpés dans l’autre chaîne. Une recherche de 0,15 s répétée 60 millions de fois conduit à environ 104 jours.
- **KMP.** Refaire le troisième tour de Q12, puis expliquer avec le DR7 pourquoi une lettre du texte peut être comparée plusieurs fois sans que l’indice du texte recule.
- **Polynômes.** Tester les trois fonctions sur une constante et sur `[1, 2, 3]` en 0 puis en 4. Les deux dernières valeurs attendues sont 3 et 27.
- **SQL.** Préciser ce que décrit une ligne avant de compter. Les codes `B` et `AGZ` permettent de distinguer un comptage de lignes d’un comptage d’identifiants distincts.

FIN
