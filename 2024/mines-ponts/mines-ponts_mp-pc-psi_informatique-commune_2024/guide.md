# Mines-Ponts MP-PC-PSI — Informatique commune 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3f30204aac23c21c74f726c270b274001d1c5fc5#diff-37bf366d471cf6caa4cb095a1aeab9b4ff5f80b369b4118c3adaa6189b7d1266) |

## Présentation du sujet

Alice veut transmettre un texte à Bob. **Compresser** consiste à représenter ce texte avec peu de bits ; **décoder après transmission** consiste ici à estimer les symboles qu’Alice a émis, sachant que le canal a pu les altérer. Ces deux objectifs donnent deux parties indépendantes.

- **Q1 à Q14 — Compression.** On compare plusieurs manières de compter des caractères, on extrait des fréquences d’une base SQL, puis on utilise ces fréquences pour associer un intervalle à un texte. Les outils essentiels sont les parcours de chaînes, les listes et les dictionnaires, les agrégats SQL et les changements d’échelle.
- **Q15 à Q25 — Décodage.** Le problème probabiliste devient un problème de chemin dans un graphe en couches. La difficulté est de distinguer le poids d’un arc, le poids d’un chemin et le meilleur poids obtenu parmi plusieurs chemins. Cette distinction explique la différence entre le glouton et la programmation dynamique.

**Gestion des 2 heures.** Une répartition possible est de consacrer 50 minutes à la compression, 60 minutes au graphe et 10 minutes à la relecture. Les parcours de Q2 et Q7, la requête de Q8, le dénombrement de Q15 et la recherche de maximum de Q18 peuvent être traités sans avoir réussi les calculs voisins. En revanche, prendre le temps de bien orienter les indices en Q16 facilite Q19 et Q23. Les programmes ci-dessous n’utilisent pas les fonctions de liste ou de chaîne interdites par le sujet.

## 1 — Compression du message d’Alice : codage arithmétique

On commence par coder les caractères séparément. Le codage arithmétique changera ensuite de point de vue : un seul intervalle représentera la chaîne tout entière.

### Q1
> [!INDICATION]
> Représenter les bits par les branches d’un arbre binaire. Une feuille qui représente déjà un caractère ne doit pas être traversée pour en lire un autre.

> [!INDICATION]
> Réserver une feuille au caractère fréquent, puis utiliser l’autre branche pour distinguer les deux caractères restants. Tenir compte de l’ordre imposé.

#### Solution

Prenons **`0` pour `a`, `10` pour `b`, `11` pour `c`**. Ces représentations sont dans l’ordre demandé. Pour vérifier le décodage, plaçons-nous au début d’un caractère : si le bit lu est `0`, le caractère est terminé. S’il vaut `1`, il reste exactement un bit à lire. On sait donc, dans les deux cas, où commence le caractère suivant.

Pour `abaabaca`, les groupes de bits sont `0 10 0 0 10 0 11 0`. Les cinq `a` coûtent cinq bits ; les deux `b` et le `c` en coûtent six. Le message occupe **11 bits**, sans séparateur.

> [!METHODE]
> Pour justifier qu’un code est décodable, décrire la lecture du premier caractère et montrer que l’on retrouve une position de départ pour le suivant. La propriété « aucun mot de code n’est préfixe d’un autre » suffit.

## 1.1 — Analyse du texte source

### Q2
> [!INDICATION]
> Quelle information sur le préfixe déjà lu faut-il conserver pour pouvoir traiter le caractère suivant ?

#### Solution

Un compteur suffit. Il est nul sur le préfixe vide et ne change que lorsque le caractère rencontré est `c`.

```python
def nbCaracteres(c, s):
    nb = 0
    for x in s:
        if x == c:
            nb += 1
    return nb
```

Après chaque tour, `nb` est le nombre d’occurrences de `c` parmi les caractères examinés. Cela justifie aussi la réponse pour la chaîne vide. Pour une chaîne de longueur $n$, on effectue $n$ tests d’égalité entre caractères, à coût constant chacun : le temps est **$\Theta(n)$**.

### Q3
> [!INDICATION]
> Suivre seulement les positions auxquelles la liste change. La fonction effectue-t-elle un tri ?

#### Solution

Sur `abaabaca`, les caractères d’indices 0 et 1, `a` et `b`, provoquent chacun un ajout. Les caractères suivants figurent déjà dans la liste jusqu’au `c` d’indice 6. Le dernier `a` ne change plus rien.

La liste renvoyée est donc **`['a', 'b', 'c']`**. En général, `listeCar` contient chaque caractère rencontré exactement une fois et conserve **l’ordre de première apparition**, qui n’est pas nécessairement alphabétique.

### Q4
> [!INDICATION]
> Distinguer le nombre de passages dans la boucle de la longueur de la liste explorée à chaque passage.

> [!INDICATION]
> Pour tester si la majoration est atteinte, faire apparaître les caractères distincts tôt dans le texte, puis répéter un caractère coûteux à retrouver.

#### Solution

La boucle est exécutée $n$ fois et la liste ne dépasse jamais $k$ éléments. En comptant jusqu’à $k$ comparaisons pour `in`, on obtient la borne supérieure $O(nk)$.

Pour construire un pire cas, commençons par $k$ caractères distincts. La recherche du premier échoue dans la liste vide, celle du deuxième échoue après une comparaison, et ainsi de suite. Répétons ensuite $n-k$ fois le dernier caractère inséré : il faut aller au bout de la liste pour le retrouver. Le nombre de comparaisons est alors

$$
\frac{k(k-1)}{2}+(n-k)k.
$$

Avec le coût des $n$ tours, le coût de cette chaîne est d’ordre $nk$, y compris quand $k=n$ et que toute la dépense de recherche provient des premières apparitions. Pour $1\leq k\leq n$, le pire cas est donc **$\Theta(nk)$**.

> [!PIEGE]
> `in` n’a pas un coût fixé par sa seule syntaxe : sur une liste, la recherche peut examiner toutes les cases. L’hypothèse de coût constant de Q7 concernera un dictionnaire.

### Q5
> [!INDICATION]
> Séparer deux tâches : déterminer dans quel ordre les couples sont créés et trouver sur quelle chaîne porte chaque comptage.

#### Solution

La variable `l` fournit l’ordre des caractères à traiter. Pour chacun d’eux, `nbCaracteres(c, s)` porte sur la chaîne **entière**. `R` est donc une liste de couples, et non une liste de fréquences relatives.

Dans `babaaaabca`, `b` apparaît en premier et revient trois fois au total ; `a` apparaît ensuite et totalise six occurrences ; `c` apparaît une fois. La valeur est **`[('b', 3), ('a', 6), ('c', 1)]`**. On peut contrôler le comptage : les effectifs ont pour somme 10, longueur de la chaîne.

### Q6
> [!INDICATION]
> Évaluer séparément la construction de `l` et la succession des appels faits dans la boucle sur `l`.

#### Solution

La construction de `l` coûte au plus $O(nk)$ d’après Q4. La boucle a ensuite $k$ tours et chaque tour déclenche un parcours complet de $s$, indépendamment du nombre d’occurrences finalement trouvées. Les seuls comptages coûtent donc déjà $\Theta(nk)$. Les ajouts de couples, à coût constant amorti chacun, ne changent pas le résultat : **$\Theta(nk)$ dans le pire cas**.

> [!METHODE]
> Deux phases successives ont des coûts qui s’additionnent. Dans la seconde phase, en revanche, il faut multiplier le coût d’un appel par le nombre de tours qui l’exécutent.

### Q7
> [!INDICATION]
> Au lieu de repartir à la recherche de toutes les occurrences d’un caractère, demander quelle information on peut mettre à jour au moment où on le lit.

> [!INDICATION]
> Distinguer le cas d’une première rencontre de celui d’une clé déjà présente.

#### Solution

On associe à chaque caractère son nombre d’occurrences dans le préfixe lu :

```python
def analyseTexte(s):
    effectifs = {}
    for c in s:
        if c in effectifs:
            effectifs[c] += 1
        else:
            effectifs[c] = 1
    return effectifs
```

Initialement, le dictionnaire vide est correct pour le préfixe vide. Un tour ajoute exactement l’occurrence qui vient d’être lue, sans modifier les autres compteurs. À la fin, le préfixe est la chaîne entière.

Dans le modèle de coût admis pour les dictionnaires, il y a un nombre constant d’opérations par caractère. Le **temps est $\Theta(n)$ en un seul parcours**. C’est le temps qui n’a pas de facteur $k$ ; le résultat, lui, a bien besoin d’une entrée par caractère distinct.

## 1.2 — Exploitation d’analyses existantes

### Q8
> [!INDICATION]
> Deux livres différents peuvent avoir la même valeur dans la seule colonne demandée. À quel moment faut-il éliminer les doublons ?

#### Solution

```sql
SELECT DISTINCT auteur
FROM corpus;
```

On sélectionne uniquement la colonne `auteur` ; `DISTINCT` supprime les répétitions **sur cette projection**. Sélectionner aussi `titre` ne conviendrait pas : deux titres du même auteur pourraient alors produire deux lignes différentes.

### Q9
> [!INDICATION]
> Identifier l’unité de chaque somme : au numérateur, un effectif de caractère dans un livre ; au dénominateur, la longueur d’un livre.

> [!INDICATION]
> Que devient une longueur de livre après jointure avec toutes ses lignes d’occurrences ? Comment faire figurer aussi un symbole qui n’a aucune occurrence française ?

#### Solution

Soit $C$ l’ensemble des livres du corpus et $F$ le sous-ensemble des livres en français. On note $n(c,L)$ l’effectif du caractère $c$ dans le livre $L$. On note $n(L)$ la longueur de ce livre. La fréquence demandée rapporte les occurrences françaises à la longueur de tout le corpus.

$$
f(c)=\frac{\sum_{L\in F}n(c,L)}{\sum_{L\in C}n(L)}.
$$

Le numérateur exige de relier l’effectif au symbole et à la langue du livre. Le dénominateur est indépendant du symbole et se calcule directement dans `corpus`. On suppose le total de caractères du corpus strictement positif.

```sql
SELECT f.symbole,
       1.0 * SUM(f.nb) / (
           SELECT SUM(nombreCaracteres)
           FROM corpus
       ) AS frequence
FROM (
    SELECT c.symbole, SUM(o.nombreOccurrences) AS nb
    FROM caractere AS c
    JOIN occurrences AS o ON o.idCar = c.idCar
    JOIN corpus AS l ON l.idLivre = o.idLivre
    WHERE l.langue = 'Français'
    GROUP BY c.symbole
    UNION
    SELECT symbole, 0 AS nb
    FROM caractere
) AS f
GROUP BY f.symbole;
```

La première branche additionne les effectifs des livres français par symbole. On ajoute ensuite une contribution nulle par symbole, ce qui garantit une ligne de fréquence zéro pour un caractère absent. `UNION` fusionne les deux lignes d’un symbole uniquement si son total français vaut déjà zéro. Le facteur `1.0` évite une division entière.

> [!PIEGE]
> Une moyenne des fréquences calculées livre par livre donnerait le même poids à un livre court et à un livre long. La somme des longueurs compte chaque caractère du corpus une fois. Pour calculer la fréquence parmi les seuls caractères des livres français, on ajoute `WHERE langue = 'Français'` dans la sous-requête du dénominateur.

## 1.3 — Compression

### Q10
> [!INDICATION]
> La table est graduée de 0 à 1. Comment transporter cette graduation sur l’intervalle du préfixe déjà codé ?

> [!INDICATION]
> Noter les deux bornes après chaque lettre. C’est la largeur du dernier intervalle obtenu qui sert d’échelle pour la lettre suivante.

#### Solution

Une borne relative $u$ de la table est envoyée sur $g+(d-g)u$. En particulier, les deux bornes d’une même lettre doivent être transformées avec **le même** $g$ et **la même** largeur $d-g$.

| Lettre lue | Borne gauche avant la lecture | Largeur avant la lecture | Portion relative | Intervalle obtenu |
|---|---:|---:|---|---|
| `b` | $0$ | $1$ | $[0{,}2\,;\,0{,}3[$ | $[0{,}2\,;\,0{,}3[$ |
| `a` | $0{,}2$ | $0{,}1$ | $[0\,;\,0{,}2[$ | $[0{,}2\,;\,0{,}22[$ |
| `c` | $0{,}2$ | $0{,}02$ | $[0{,}3\,;\,0{,}5[$ | $[0{,}206\,;\,0{,}210[$ |

Ainsi, **`bac` donne $[0{,}206\,;\,0{,}210[$**.

> [!METHODE]
> Contrôler le calcul par les largeurs : à chaque lettre, la largeur est multipliée par sa fréquence. Ici le produit $0{,}1\times0{,}2\times0{,}2$ donne bien la largeur finale $0{,}004$. Il ne donne pas, à lui seul, la position de l’intervalle.

### Q11
> [!INDICATION]
> Choisir comme variables de boucle les seules informations dont `codeCar` aura besoin au tour suivant.

#### Solution

```python
def codage(s):
    g, d = 0.0, 1.0
    for c in s:
        g, d = codeCar(c, g, d)
    return g, d
```

**Invariant :** avant la lecture de `c`, les variables `g, d` délimitent l’intervalle du préfixe déjà lu. C’est vrai initialement pour le préfixe vide. C’est encore vrai après l’affectation, par définition de `codeCar`. L’appel emploie les deux **anciennes** bornes et l’affectation installe les deux **nouvelles**. Si `s` est vide, l’intervalle initial est renvoyé sans modification.

## 1.4 — Décodage

### Q12
> [!INDICATION]
> On connaît l’intervalle de `ad`. Ramener la position de `x` dans cet intervalle à une graduation entre 0 et 1, puis relire la table.

#### Solution

L’intervalle de départ n’est plus $[0\,;\,1[$, mais $[0{,}10\,;\,0{,}18[$. L’abscisse relative de $x$ est

$$
\frac{0{,}123-0{,}10}{0{,}08}=0{,}2875.
$$

Elle est dans la tranche relative $[0{,}2\,;\,0{,}3[$ de **`b`**. En coordonnées absolues, la borne gauche est $0{,}10+0{,}08\times0{,}2$ et la borne droite est $0{,}10+0{,}08\times0{,}3$. C’est donc **$[0{,}116\,;\,0{,}124[$** qui permet de lire le troisième caractère.

### Q13
> [!INDICATION]
> Examiner à qui appartient une borne commune de deux tranches. Une fois la première lettre lue, chercher un sous-intervalle qui conserve la même borne gauche.

#### Solution

Au premier niveau, $0{,}2$ n’appartient pas à la tranche de `a`, dont la borne droite est exclue. En revanche, il appartient à celle de `b`. On peut s’arrêter là : **`b`** est une réponse. On peut aussi raffiner cette tranche par `a`, dont la portion relative commence en zéro. L’intervalle de **`ba`** est alors $[0{,}2\,;\,0{,}22[$ et contient encore le réel proposé.

> [!PIEGE]
> Ce n’est ni une erreur d’arrondi ni une hésitation sur la lettre à une date donnée. Les tranches d’un même niveau sont disjointes. C’est **la longueur du message** que le réel, seul, ne donne pas.

### Q14
> [!INDICATION]
> Distinguer la valeur que Bob a reçue de l’intervalle de travail : laquelle change quand on passe au caractère suivant ?

> [!INDICATION]
> Placer le test d’arrêt de façon à respecter exactement le contenu demandé pour la chaîne renvoyée.

#### Solution

```python
def decodage(x):
    g, d = 0.0, 1.0
    s = ''
    while True:
        c = decodeCar(x, g, d)
        s += c
        if c == '#':
            return s
        g, d = codeCar(c, g, d)
```

Au début d’un tour, `x` appartient à l’intervalle du préfixe déjà décodé. `decodeCar` identifie la tranche de cet intervalle qui contient `x` ; `codeCar` en redonne les bornes pour le tour suivant. On n’a pas à modifier `x`. Le caractère `#` est ajouté **avant** le retour, ce qui convient même si le texte avant le marqueur était vide.

La terminaison suppose que le réel fourni code bien un message fini terminé par `#`. La justification est celle du modèle de calcul exact : en machine, des raffinements successifs peuvent rendre deux bornes indiscernables en virgule flottante.

## 2 — Décodage du message reçu par Bob à l’aide de l’algorithme de Viterbi

On change de problème : les observations de Bob sont fixées et on doit comparer plusieurs suites de symboles émis. La représentation en couches enregistre à la fois un symbole possible et la date à laquelle il aurait été émis.

## 2.1 — Modélisation du canal de communication par un graphe

### Q15
> [!INDICATION]
> Dénombrer les couples (symbole, date), puis compter les arcs dans une seule jonction entre deux dates.

#### Solution

À chaque date, il y a $K$ sommets distincts. Avec $N$ dates, cela donne **$NK$ sommets internes**.

Dans une jonction, chacun des $K$ sommets de départ a $K$ successeurs : il y a $K^2$ arcs. Il y a une jonction par paire de couches consécutives, soit $N-1$ jonctions. Le graphe compte donc **$(N-1)K^2$ arcs internes**.

Pour le graphe de la question suivante, on doit ainsi trouver six sommets internes et neuf arcs internes, en plus des liaisons avec $\sigma$ et $\tau$.

### Q16
> [!INDICATION]
> Dans `E`, fixer l’indice de ce qui est observé, puis faire varier le symbole qui aurait pu être émis.

> [!INDICATION]
> Pour un arc interne, repérer séparément la transition entre états et l’émission qui correspond à la nouvelle observation.

#### Solution

La première observation vaut 2. Les arcs issus de $\sigma$ ont pour poids **$(0{,}1\,;\,0{,}1\,;\,0{,}6)$**, dans l’ordre des symboles 0, 1 et 2 de la première couche. C’est toute la ligne `E[2]`.

À la date suivante, on observe 0. Pour aller de $S_{i,0}$ à $S_{k,1}$, il faut prendre la transition $i\to k$ et observer 0 sachant que $k$ a été émis. Le poids est donc $P_{i,k}E_{0,k}$. Par exemple, pour aller de l’état 2 à l’état 0, on obtient $0{,}2\times0{,}7=0{,}14$.

Les arcs entre les deux couches sont entièrement décrits par la matrice suivante, avec l’état de départ en ligne et celui d’arrivée en colonne, numérotés de 0 à 2 :

$$
\begin{pmatrix}
0{,}21 & 0{,}04 & 0{,}15 \\
0{,}28 & 0{,}08 & 0{,}06 \\
0{,}14 & 0{,}06 & 0{,}15
\end{pmatrix}.
$$

Enfin, chaque sommet de la seconde couche est relié à $\tau$ par **un arc de poids 1**.

> [!PIEGE]
> $0{,}14$ est le poids d’un **arc**, pas celui du chemin `[2, 0]`. Pour évaluer ce chemin, il faut aussi tenir compte du poids initial $0{,}6$.

### Q17
> [!INDICATION]
> Associer à chaque chemin sa liste de symboles, puis se demander si une liste quelconque de la bonne longueur détermine un chemin.

#### Solution

On a $K$ choix au départ. Même après avoir choisi le premier symbole, il reste $K$ possibilités pour le deuxième, car chaque état est relié à tous ceux de la couche suivante. Il en est de même à toutes les dates. Le passage final à $\tau$ n’introduit aucun choix supplémentaire. Les chemins sont donc en bijection avec les suites de $N$ symboles : **il y en a $K^N$**.

Pour $K\geq2$, même visiter chaque chemin une seule fois demande un nombre exponentiel d’opérations en $N$. **L’énumération exhaustive** peut servir sur un très petit exemple, mais pas comme méthode générale. Le fait que le graphe ait seulement $NK$ sommets internes n’empêche pas qu’il porte autant de chemins.

## 2.2 — Stratégie gloutonne

### Q18
> [!INDICATION]
> Conserver l’adresse d’un meilleur élément du préfixe examiné. Dans quel cas a-t-on vraiment besoin d’écraser cette adresse ?

#### Solution

Le maximum d’une liste vide n’étant pas défini, la fonction a pour précondition que `liste` soit non vide. On initialise l’indice sur un élément qui existe réellement :

```python
def maximumListe(liste):
    imax = 0
    for i in range(1, len(liste)):
        if liste[i] > liste[imax]:
            imax = i
    return liste[imax], imax
```

Après l’examen de l’indice `i`, `imax` est le premier indice du plus grand élément rencontré jusque-là. Une valeur strictement supérieure détrône le maximum courant ; une valeur égale ne le détrône pas. Pour une liste de longueur $m$, le temps est $\Theta(m)$ et l’espace auxiliaire constant.

> [!PIEGE]
> Initialiser la **valeur** maximale à zéro échouerait sur une liste de nombres tous négatifs. Employer `>=` au lieu de `>` renverrait le dernier indice en cas d’égalité.

### Q19
> [!INDICATION]
> À partir d’un symbole fixé, dresser la liste des poids des arcs vers toutes les destinations possibles. Quel indice de cette liste est le nouveau symbole ?

> [!INDICATION]
> Vérifier à part l’initialisation : après avoir sélectionné la première observation dans `E`, il doit rester une liste de $K$ nombres.

#### Solution

La convention du sujet est `E[observation][symbole émis]`. Le texte de l’auxiliaire contient une erreur d’indices : `Obs[0]` est un entier, donc `Obs[0][i]` n’a pas de sens. On a besoin de la **ligne** `E[Obs[0]]`, dont l’entrée d’indice `i` est `E[Obs[0]][i]`.

```python
def initialiserGlouton(Obs, E, K):
    return maximumListe(E[Obs[0]])[1]

def glouton(Obs, P, E, K, N):
    etat = initialiserGlouton(Obs, E, K)
    chemin = [etat]
    for j in range(1, N):
        poids = [P[etat][i] * E[Obs[j]][i] for i in range(K)]
        _, etat = maximumListe(poids)
        chemin.append(etat)
    return chemin
```

À la date `j`, l’état de départ est connu : c’est le dernier symbole ajouté. Seule la destination `i` varie dans le calcul des poids. L’indice renvoyé par `maximumListe` désigne directement cette destination.

**Contrôle sur Q16.** L’état initial choisi est 2. On compare alors les trois poids de la dernière ligne de la matrice des arcs : $0{,}14$, $0{,}06$ et $0{,}15$. Le résultat glouton sur **cet exemple** est `[2, 2]`.

### Q20
> [!INDICATION]
> Combien d’états de départ la marche gloutonne considère-t-elle à une date donnée ? Combien de destinations compare-t-elle depuis ce départ ?

#### Solution

Au départ, rechercher le maximum d’une ligne de `E` coûte $\Theta(K)$. À chacune des $N-1$ transitions internes, former les poids coûte $\Theta(K)$ et rechercher le premier maximum coûte encore $\Theta(K)$. Ces deux opérations sont successives, pas imbriquées. Le coût total est **$\Theta(NK)$**.

Ce coût est inférieur à celui d’un examen de **tous** les arcs : le glouton ne développe à chaque date que les arcs sortant du sommet qu’il a choisi.

### Q21
> [!INDICATION]
> Dérouler la règle locale sans anticiper. Une fois le chemin obtenu, calculer son produit de poids.

> [!INDICATION]
> Pour tester l’optimalité, essayer la première décision que le glouton a écartée et examiner ce qu’elle permet au coup suivant.

#### Solution

Dans la figure 4, la diagonale de 0 à 1 porte le poids $0{,}1$. Celle de 1 à 0 porte le poids $0{,}9$.

Le glouton choisit l’entrée de poids $0{,}6$, donc l’état 0, puis l’arc de poids $0{,}5$ plutôt que celui de poids $0{,}1$. Son chemin est **$\sigma\to S_{0,0}\to S_{0,1}\to\tau$**, soit **`[0, 0]`**. Voici la comparaison complète, le dernier arc vers $\tau$ étant de poids 1 :

| États traversés | Poids du chemin |
|---|---:|
| `[0, 0]` | $0{,}6\times0{,}5=0{,}30$ |
| `[0, 1]` | $0{,}6\times0{,}1=0{,}06$ |
| `[1, 0]` | $0{,}4\times0{,}9=0{,}36$ |
| `[1, 1]` | $0{,}4\times0{,}01=0{,}004$ |

Le meilleur chemin est ici `[1, 0]`. Sa première étape est moins favorable, mais sa seconde fait plus que compenser la perte. Il suffit d’un tel contre-exemple pour conclure que **le glouton n’est pas optimal en général**.

## 2.3 — Stratégie de programmation dynamique

### Q22
> [!INDICATION]
> Une longueur de chemin est une somme, alors que le score donné est un produit. Chercher une transformation qui fasse passer de l’un à l’autre.

> [!INDICATION]
> Prêter attention au sens de variation : l’objectif doit devenir une minimisation, et l’algorithme choisi doit accepter le signe des nouveaux coûts.

#### Solution

Pour $0<p\leq1$, affectons à l’arc le coût $c=-\ln p$. Il est non négatif et il est d’autant plus faible que l’arc est probable. Le coût total d’un chemin $C$ de poids non nul s’écrit

$$
\sum_{a\in C}c_a=-\ln\left(\prod_{a\in C}p_a\right).
$$

Le membre de droite est une fonction strictement décroissante du produit. **Un chemin de coût minimal est donc de probabilité maximale**. Les coûts non négatifs permettent d’utiliser **Dijkstra** depuis $\sigma$ jusqu’à $\tau$.

Deux cas de bord précisent l’argument. Un arc de poids 1 a un coût nul, ce qui ne gêne pas Dijkstra. Un arc de poids 0 correspond à un coût infini : on peut le supprimer pour la recherche d’un chemin de poids strictement positif. Si $\tau$ n’est alors plus accessible, tous les chemins d’origine ont un poids nul.

> [!METHODE]
> Si l’on exige des coûts *strictement* positifs sur les arcs conservés, on peut ici ajouter 1 à chaque coût : chaque chemin complet traverse exactement $N+1$ arcs et subit donc la même augmentation. Cette astuce ne préserverait pas nécessairement l’optimum dans un graphe quelconque.

### Q23
> [!INDICATION]
> Fixer le sommet d’arrivée, et non le sommet de départ comme dans le glouton. Quelles sont toutes les manières de réaliser la dernière transition vers lui ?

> [!INDICATION]
> Choisir un ordre de remplissage tel que tous les scores consultés soient déjà définitifs. Garder de la comparaison à la fois la valeur gagnante et son origine.

#### Solution

Pour arriver en $S_{i,j}$ depuis $S_{k,j-1}$, le poids du dernier arc ne dépend pas du chemin qui a conduit à $k$. On peut donc remplacer le préfixe par le meilleur préfixe qui se termine en $k$, sans diminuer le produit. Le meilleur candidat par ce prédécesseur a pour poids

$$
T_{k,j-1}\,P_{k,i}\,E_{\mathrm{obs}_j,i}.
$$

Il faut comparer ces valeurs pour **tous** les prédécesseurs $k$. À l’inverse du glouton, on ne s’engage pas sur un état unique à la date $j$ : on calcule le meilleur résultat pour **chaque** état d’arrivée $i$.

```python
def construireTableauViterbi(Obs, P, E, K, N):
    T, argT = initialiserViterbi(E, Obs[0], K, N)
    for j in range(1, N):
        for i in range(K):
            e = E[Obs[j]][i]
            candidats = [T[k][j - 1] * P[k][i] * e
                         for k in range(K)]
            T[i][j], argT[i][j] = maximumListe(candidats)
    return T, argT
```

La colonne 0 est remplie par l’auxiliaire fourni. La boucle extérieure avance dans le temps : pour calculer la colonne `j`, la colonne `j - 1` est complète. Comme la position dans `candidats` est exactement le symbole prédécesseur, le deuxième résultat de `maximumListe` peut être stocké tel quel dans `argT`.

**Vérification d’une case avec Q16.** Pour terminer en 0 à la date 1, les trois candidats ont les poids $0{,}1\times0{,}21$, $0{,}1\times0{,}28$ et $0{,}6\times0{,}14$. Le meilleur vaut $0{,}084$ et vient du symbole 2. La case de `T` contient **le produit**, celle de `argT` contient **2**.

### Q24
> [!INDICATION]
> Tous les arcs vers la cible sont de poids 1. Où lire le meilleur score d’un chemin complet avant de s’occuper de ses états précédents ?

> [!INDICATION]
> Une case de `argT` indique la ligne à consulter à la date précédente. Changer de colonne après chaque lecture.

#### Solution

À la date 7, on compare les trois scores $1{,}8\times10^{-5}$, $3{,}5\times10^{-6}$ et $1{,}3\times10^{-5}$. Le premier est maximal : le chemin se termine en **0**. On lit ensuite `argT[0][7]`, qui vaut 0 : l’état à la date 6 est donc 0. Puis `argT[0][6]` vaut 1 : l’état à la date 5 est 1. La remontée complète est :

| Date lue | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|
| État retrouvé | 0 | 0 | 1 | 1 | 2 | 0 | 0 | 2 |

Il reste à écrire la séquence **du début vers la fin** : **`[2, 0, 0, 2, 1, 1, 0, 0]`**. Le $-1$ de la colonne initiale est une sentinelle, pas un symbole du message.

> [!PIEGE]
> Ne pas prendre le maximum séparément dans chaque colonne de `T`. Les meilleurs préfixes à deux dates successives ne sont pas forcément préfixes l’un de l’autre. C’est précisément pour conserver un chemin cohérent que `argT` a été construit.

### Q25
> [!INDICATION]
> Pour le temps, compter à la fois les cases à remplir et le nombre de valeurs comparées par case. Pour l’espace, distinguer ce qui reste mémorisé de ce qui n’est que temporaire.

#### Solution

L’initialisation alloue deux tableaux de $NK$ cases. Pour chacune des $N-1$ colonnes suivantes, on traite $K$ états d’arrivée et on évalue $K$ prédécesseurs par état. Construire la liste des candidats puis y chercher le maximum a un coût **linéaire**, et non quadratique, en sa longueur. Le temps de construction est donc

$$
\Theta\bigl(NK+(N-1)K^2\bigr).
$$

Pour $N\geq2$, cela donne **$\Theta(NK^2)$**. Avec une seule observation, il n’y a aucune transition interne, et le temps est $\Theta(K)$. La sélection du dernier état prend ensuite $O(K)$ et la reconstruction suit un pointeur par date, en $O(N)$.

Les deux tables occupent **$\Theta(NK)$ d’espace de travail**. Une seule liste de $K$ candidats est nécessaire à la fois. Si l’on compte également les données d’entrée, les matrices `E` et `P` ajoutent de l’ordre de $K^2$ cases, portant l’espace total à $\Theta(NK+K^2)$.

> [!METHODE]
> Si seul le **score** final était demandé, deux colonnes de scores suffiraient, soit $O(K)$ d’espace de travail. Ici Q23 exige les tableaux complets et Q24 utilise les prédécesseurs : il ne faut pas annoncer cette complexité réduite pour la fonction écrite.

## Bilan

Trois distinctions permettent de réutiliser les méthodes du sujet :

- **Nombre de passages ou coût d’un passage ?** Une seule boucle sur la chaîne peut encore coûter $\Theta(nk)$ si chaque test parcourt une liste. Le dictionnaire de Q7 évite précisément cette recherche linéaire.
- **Position ou largeur d’un intervalle ?** La fréquence d’un caractère fixe sa largeur relative ; les fréquences cumulées fixent ses bornes. Transporter les deux bornes par la même application affine permet aussi bien de coder que de contrôler un décodage.
- **Meilleur arc ou meilleur préfixe ?** Le glouton compare les sorties d’un seul état. Viterbi compare toutes les entrées de chaque état et mémorise celle qui gagne. Pour reconstituer le chemin, on choisit le meilleur score **une seule fois à la fin**, puis on suit les prédécesseurs.
