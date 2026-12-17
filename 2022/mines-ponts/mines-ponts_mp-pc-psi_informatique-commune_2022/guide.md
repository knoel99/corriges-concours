# Mines-Ponts MP-PC-PSI — Informatique commune 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/471b1201a0dcdfa616b08754cd071e955b9afcba#diff-b760e61bd38b61bd1292ca4e923f0634311d23ec1ac3355cfb292fe81ce0b8a5) |

## Présentation du sujet

Comment passe-t-on des orientations de spins individuels à une aimantation mesurable ? Le sujet propose deux modèles. Le premier donne directement une équation sur l’aimantation moyenne. Le second décrit chaque spin : il faut alors choisir une représentation des données, simuler les changements d’état et identifier les régions de même orientation.

| Partie | Questions | Travail à effectuer |
|---|---|---|
| I | Q1 à Q5 | Transformer une équation en recherche de zéro, contrôler la précision et construire un échantillonnage. |
| II | Q6 à Q9 | Interroger une base d’offres : jointures, minimum avec ex æquo, moyenne par matériau. |
| III | Q10 à Q21 | Indexer une grille périodique, calculer une variation locale d’énergie, simuler et analyser le coût. |
| IV | Q22 à Q24 | Reconnaître des composantes connexes et les parcourir, par récursion puis avec une pile. |

**Gestion des deux heures.** Une répartition possible est de consacrer 25 minutes à la partie I, 15 à la partie II, 50 à la partie III, 20 à la partie IV et 10 à la relecture. Q1, Q2, Q6, Q10 et Q12 sont accessibles indépendamment des questions plus délicates. Il vaut la peine de vérifier Q13 sur un coin de la grille : les fonctions d’énergie et d’exploration utiliseront le même voisinage. Aucune formule de magnétisme n’est à retrouver de mémoire ; la difficulté est de traduire les formules données sans perdre les signes, les facteurs ni les conditions aux bords.

## Partie I — Transition paramagnétique/ferromagnétique sans champ magnétique extérieur

La température réduite $t$ est un paramètre. Pour chaque température, on résout une équation à une seule inconnue. Il faut distinguer deux opérations : **choisir la branche physique**, puis **approcher sa valeur numérique**.

### Q1
> [!INDICATION]
> Quelle forme d’import permet d’appeler une fonction sans préfixer son nom par celui du module ?

#### Solution

```python
from math import exp, tanh
from random import randrange, random
```

Ces instructions rendent disponibles les quatre noms demandés, et eux seuls parmi les fonctions de ces modules. Dans la suite, on écrira par exemple `tanh(x)` et non `math.tanh(x)`.

### Q2
> [!INDICATION]
> Pour tester si deux expressions ont même valeur, construire une quantité qui s’annule exactement en cas d’égalité.

#### Solution

Pour $t>0$ fixé, $x$ est une aimantation solution si et seulement si $\tanh(x/t)-x$ est nul. On choisit donc le résidu suivant :

```python
def f(x, t):
    return tanh(x / t) - x
```

Le résidu opposé conviendrait aussi. Ici, $f(0,t)=0$ pour toute température positive. La présence de ce zéro exact aura une conséquence en Q5 : un bon algorithme de recherche de zéro peut renvoyer une **mauvaise branche physique** si l’intervalle est mal choisi.

### Q3
> [!INDICATION]
> Une fois un intervalle coupé en deux, quelle information permet d’écarter une moitié sans perdre le zéro ?

> [!INDICATION]
> Traiter séparément une valeur nulle à une borne. Pour le critère d’arrêt, raisonner sur la plus grande distance possible entre le milieu et un point de l’intervalle.

#### Solution

On travaille avec $a\le b$ et `eps` strictement positif. Si une borne est un zéro, la recherche est terminée. Sinon, on demande que les valeurs aux deux bornes soient de signes opposés. Par continuité, l’intervalle contient alors un zéro. À chaque tour, **une borne a une image négative et l’autre une image positive ou nulle**.

```python
def dicho(f, t, a, b, eps):
    fa, fb = f(a, t), f(b, t)
    if fa == 0:
        return a
    if fb == 0:
        return b
    if (fa < 0) == (fb < 0):
        raise ValueError("Pas de changement de signe aux bornes")

    while b - a > 2 * eps:
        c = a + (b - a) / 2
        if not a < c < b:
            raise ValueError("Tolérance trop fine pour la dichotomie en flottants")
        fc = f(c, t)
        if (fc < 0) == (fa < 0):
            a, fa = c, fc
        else:
            b = c
    return a + (b - a) / 2
```

Si les deux tests `fc < 0` et `fa < 0` donnent le même booléen, on conserve le demi-intervalle droit. Dans l’autre cas, on conserve le gauche. En arithmétique exacte, si le zéro est au milieu, le demi-intervalle choisi le garde comme borne. Mémoriser `fa` évite de recalculer la valeur à gauche à chaque tour. Lorsque la largeur est au plus $2\varepsilon$, la distance du milieu au zéro est au plus $\varepsilon$.

Avec des flottants, un résidu calculé nul peut résulter d’un arrondi. Le critère d’arrêt repose sur la largeur de l’intervalle. Si l’arrondi fait coïncider le milieu avec une borne avant d’atteindre la tolérance, l’instruction `raise ValueError(...)` interrompt la recherche et signale l’erreur à l’appelant.

La précision sur les hypothèses est nécessaire : sur $[0,1]$, la fonction $x\mapsto(x-1/3)^2$ est continue et possède un unique zéro, mais ses valeurs aux bornes sont toutes deux positives. L’unicité annoncée dans le sujet ne suffit donc pas, à elle seule, à justifier une dichotomie par les signes.

> [!PIEGE]
> Un petit résidu `abs(f(c, t))` ne garantit pas à lui seul une petite erreur sur `c`. Si la courbe est presque horizontale, ces deux erreurs peuvent être très différentes. Ici, la garantie vient de la largeur de l’intervalle.

### Q4
> [!INDICATION]
> Exprimer la largeur restante après un nombre quelconque de tours, puis traduire la condition qui met fin à la boucle.

#### Solution

Soit $L_0=b-a>0$ la largeur initiale. À chaque tour complet, elle est divisée par deux. Après $k$ tours :

$$L_k=\frac{L_0}{2^k}.$$

Lorsque la recherche est nécessaire et que la précision des calculs le permet, on s’arrête au premier entier $k\ge 0$ tel que $L_k\le 2\varepsilon$. Le nombre de tours est donc

$$K=\max\left(0,\left\lceil\log_2\left(\frac{L_0}{2\varepsilon}\right)\right\rceil\right).$$

Il y a deux évaluations initiales de $f$, puis une par tour. À coût constant par évaluation, le temps au pire est **$\Theta(1+K)$**, soit $\Theta(\log((b-a)/\varepsilon))$ pour un grand rapport largeur sur tolérance. Si l’intervalle est réduit à un point ou déjà assez court, le coût reste constant.

### Q5
> [!INDICATION]
> Combien d’écarts séparent 500 températures lorsque la première et la dernière doivent toutes deux être présentes ?

> [!INDICATION]
> Avant chaque appel à la dichotomie, déterminer si une recherche est nécessaire, puis vérifier que le changement de signe correspond à la racine voulue.

#### Solution

Pour $0\le k\le 499$, la température du point d’indice $k$ est

$$t_k=t_1+\frac{k}{499}(t_2-t_1).$$

Pour $t\ge 1$, l’énoncé donne directement $m=0$. Pour $0<t<1$, on veut la racine **strictement positive**. Avec le choix de signe de Q2, $f$ est positive juste à droite de 0 car sa dérivée en 0 vaut $1/t-1$. À droite, $f(1,t)<0$. On essaie l’intervalle demandé ; si sa borne gauche est déjà au-delà de la racine, on l’abaisse sans jamais choisir zéro.

Pour justifier l’unicité nécessaire en Q3, on calcule $\partial_x f(x,t)=(1-\tanh^2(x/t))/t-1$. Cette dérivée est strictement décroissante pour $x>0$, car $\tanh(x/t)$ y est positive et croissante. S’il y avait deux racines positives, le théorème de Rolle appliqué entre les racines successives, en comptant celle en 0, donnerait deux points où la dérivée s’annule. La racine positive est donc unique.

```python
def construction_liste_m(t1, t2):
    if min(t1, t2) < 0:
        raise ValueError("Température réduite négative")
    valeurs = []
    for k in range(500):
        t = t2 if k == 499 else t1 + (k / 499) * (t2 - t1)
        if t >= 1:
            m = 0.0
        elif t == 0:
            m = 1.0  # limite de la branche positive, pas de division par t
        else:
            a = 0.001
            while f(a, t) < 0:
                a /= 2
            m = dicho(f, t, a, 1.0, 1e-6)
        valeurs.append(m)
    return valeurs
```

Pourquoi prévoir l’ajustement de `a` ? À $t=1$, on a $\tanh(0{,}001)<0{,}001$. Par continuité, `f(0.001, t)` peut donc être négative même avec $t<1$. En revanche, pour tout $t$ strictement compris entre 0 et 1, les divisions successives par deux finissent par atteindre la zone où $f$ est positive.

L’affectation pour $t=0$ prolonge la branche positive par sa limite. Pour $t$ positif assez petit, $f(1/2,t)>0$, donc la racine positive est supérieure à $1/2$.

Ainsi, $m/t$ tend vers l’infini lorsque $t$ tend vers zéro. L’équation $m=\tanh(m/t)$ donne alors la limite $m=1$.

> [!PIEGE]
> Remplacer systématiquement la borne gauche par 0 ne résout pas la difficulté : `dicho` renverrait aussitôt le zéro instable, même à basse température.

## Partie II — Recherche dans une base de données de matériaux magnétiques

Une ligne de `prix` représente une offre : elle relie un matériau à un fournisseur et porte le tarif. Pour choisir les tables utiles, il faut distinguer les champs servant à **filtrer**, ceux servant à **relier** les lignes et ceux à **afficher**.

### Q6
> [!INDICATION]
> Le nom à afficher et la grandeur à comparer sont-ils stockés dans la même table ?

#### Solution

Les deux champs sont dans `materiaux`. Il suffit d’en sélectionner les lignes satisfaisant le seuil, puis de ne conserver que la colonne `nom`.

```sql
SELECT nom
FROM materiaux
WHERE t_curie < 500;
```

Un matériau de température de Curie égale à 500 K est exclu : l’inégalité demandée est stricte.

### Q7
> [!INDICATION]
> Partir d’une offre de nickel : quelle clé permet de retrouver le nom attaché à l’auteur de cette offre ?

#### Solution

Le filtre sur `prix.id_mat` identifie le nickel. Pour chaque ligne retenue, `prix.id_four` désigne le fournisseur dont la clé primaire est `fournisseurs.id_fournisseur`. On joint ces deux tables et on multiplie le tarif unitaire par la masse commandée.

```sql
SELECT f.nom_fournisseur, 4.5 * p.prix_kg AS prix_total
FROM prix AS p
JOIN fournisseurs AS f ON f.id_fournisseur = p.id_four
WHERE p.id_mat = 8713;
```

Le résultat contient un nom et un **montant pour 4,5 kg**, et non le tarif d’un kilogramme. Une jointure avec `materiaux` serait superflue : on ne demande ni le nom du matériau ni sa température de Curie.

### Q8
> [!INDICATION]
> Distinguer deux recherches : celle de la valeur optimale et celle des lignes qui portent cette valeur.

> [!INDICATION]
> Vérifier que le matériau considéré est le même dans les deux recherches. Que doit-il se passer si deux offres ont exactement le même tarif ?

#### Solution

Comme la masse achetée est fixée, l’offre optimale au kilogramme est aussi optimale pour le lot. La sous-requête calcule le prix minimal d’un kilogramme **de nickel**. La requête extérieure conserve chaque offre de nickel dont le tarif atteint ce minimum.

```sql
SELECT f.nom_fournisseur, 4.5 * p.prix_kg AS prix_total
FROM prix AS p
JOIN fournisseurs AS f ON f.id_fournisseur = p.id_four
WHERE p.id_mat = 8713
  AND p.prix_kg = (
      SELECT MIN(p2.prix_kg)
      FROM prix AS p2
      WHERE p2.id_mat = 8713
  );
```

L’égalité est testée sur le tarif enregistré, tandis que la multiplication par `4.5` sert à l’affichage du montant à payer. Si deux fournisseurs atteignent le minimum, leurs deux lignes satisfont le test.

> [!PIEGE]
> Trier les offres par prix croissant puis ne prendre que la première ligne ferait perdre les autres fournisseurs ex æquo.

### Q9
> [!INDICATION]
> Quelle entité doit correspondre à un groupe ? À quel moment la grandeur soumise au seuil de 50 euros devient-elle connue ?

#### Solution

La jointure associe chaque offre au matériau correspondant. On groupe ensuite par matériau ; utiliser son identifiant empêche de fusionner deux matériaux qui auraient le même nom. La condition concerne la moyenne du groupe et non les tarifs individuels.

```sql
SELECT m.nom, AVG(p.prix_kg) AS prix_moyen
FROM materiaux AS m
JOIN prix AS p ON p.id_mat = m.id_materiau
GROUP BY m.id_materiau, m.nom
HAVING AVG(p.prix_kg) < 50;
```

Un fournisseur qui ne propose pas le matériau n’a pas de ligne correspondante : il ne contribue ni au numérateur ni au dénominateur de la moyenne. Son absence ne représente pas un tarif nul.

> [!METHODE]
> `WHERE` filtre les lignes avant agrégation ; `HAVING` filtre les groupes après agrégation. Éliminer les offres chères avant de calculer la moyenne changerait la question.

## Partie III — Modèle microscopique d’un matériau magnétique

On dispose de $n=h^2$ spins stockés ligne après ligne dans une seule liste. Le point décisif de la partie est qu’une grandeur globale, l’énergie, peut avoir une **variation calculable localement**.

### Q10
> [!INDICATION]
> La configuration demandée est uniforme : la valeur à placer ne dépend pas de l’indice.

#### Solution

```python
h = 100
n = h**2

def initialisation():
    return [1] * n
```

L’expression construit à chaque appel une liste de longueur `n`. Ses éléments sont des entiers : changer plus tard une case de la liste ne change pas les autres. Il n’est pas nécessaire de déclarer `global n` pour lire `n`.

### Q11
> [!INDICATION]
> Dans la figure 3, comparer les flèches d’une même ligne, puis celles de deux cases superposées.

#### Solution

La figure 3 montre une première ligne de $+1$, puis une ligne de $-1$, et ainsi de suite. La liste suit l’ordre des lignes. Le motif de deux lignes se répète $h/2$ fois, puisque $h$ est pair.

```python
def initialisation_anti():
    return ([1] * h + [-1] * h) * (h // 2)
```

La liste contient autant de lignes de chaque signe, donc l’aimantation totale est nulle. La phrase de l’énoncé sur l’alignement antiparallèle donne un damier si elle s’applique aussi aux voisins horizontaux. Pour cette variante, on choisit le signe de la case d’après la parité de $r+c$, où $r$ est la ligne et $c$ la colonne, numérotées depuis 0.

> [!PIEGE]
> Dans les deux interprétations, le signe doit changer quand on descend d’une case. Pour $h$ pair, alterner les signes selon la seule parité de l’indice linéaire ferait commencer toutes les lignes avec le même signe.

### Q12
> [!INDICATION]
> Repérer le premier indice d’une ligne et le premier indice de la ligne suivante. Comment les tranches Python utilisent-elles leur borne de fin ?

#### Solution

La ligne $r$ commence à l’indice $rh$. La borne $(r+1)h$ est le premier indice à ne pas prendre ; elle peut donc être employée directement comme borne de fin de tranche.

```python
def repliement(s):
    return [s[r * h:(r + 1) * h] for r in range(h)]
```

On obtient bien `repliement(s)[r][c] == s[r*h + c]`. Cette conversion sert à l’affichage ; la réutiliser pour accéder aux voisins serait contraire à la consigne et recopierait inutilement les spins.

### Q13
> [!INDICATION]
> Décomposer l’indice en deux coordonnées avant de traiter les bords : une seule des deux doit changer pour chaque voisin.

> [!INDICATION]
> Tester le déplacement vers la gauche depuis la colonne 0. Le site obtenu doit encore appartenir à la ligne de départ.

#### Solution

Le quotient de `i` par `h` est le numéro de ligne ; le reste est le numéro de colonne. Les lignes sont rangées du haut vers le bas : aller en dessous augmente le numéro de ligne. On applique le modulo à la coordonnée déplacée, puis on reconstruit l’indice.

```python
def liste_voisins(i):
    r, c = i // h, i % h
    return [r * h + (c - 1) % h,
            r * h + (c + 1) % h,
            ((r + 1) % h) * h + c,
            ((r - 1) % h) * h + c]
```

L’ordre est **gauche, droite, dessous, dessus**. En Python, `(-1) % h` vaut `h - 1`, ce qui traite directement le raccord périodique.

> [!METHODE]
> Vérifier un coin à la main. Pour `i = 0`, la liste doit être `[h-1, 1, h, n-h]`. En particulier, le voisin de gauche n’est pas `n-1` : celui-ci serait sur la dernière ligne.

### Q14
> [!INDICATION]
> Suivre une seule liaison entre deux sites : combien de fois apparaît-elle lorsque chacun des sites est pris comme centre du voisinage ?

#### Solution

Le produit $s_i s_j$ apparaît une fois depuis $i$, puis une fois depuis $j$. On peut donc reprendre directement la double somme du sujet, en divisant par deux à la fin. L’échange vaut $J=1$.

```python
def energie(s):
    total = 0
    for i in range(n):
        for j in liste_voisins(i):
            total += s[i] * s[j]
    return -(total // 2)
```

La division entière est exacte parce que la somme est paire. Pour contrôler le signe et le facteur, prenons la configuration uniforme. Les $4n$ produits de la double somme valent $+1$, d’où **$E=-2n$**.

Pour les lignes alternées de la figure 3, chaque spin a deux voisins de même signe et deux de signe opposé, d’où **$E=0$**. Dans la variante en damier, les quatre voisins sont de signe opposé, d’où **$E=+2n$**. L’état uniforme est le plus favorable des trois.

### Q15
> [!INDICATION]
> Séparer la décision certaine de la décision aléatoire. Pour la seconde, chercher un événement associé à un tirage uniforme dont la probabilité soit celle prescrite.

#### Solution

Si la variation est négative ou nulle, on accepte immédiatement. Si elle est positive et que la température est strictement positive, la loi de Boltzmann donne une probabilité $p$ entre 0 et 1. Pour un tirage uniforme $U$ sur $[0,1[$, l’événement $U<p$ a pour probabilité $p$.

```python
def test_boltzmann(delta_e, T):
    if delta_e <= 0:
        return True
    if T == 0:
        return False
    return random() < exp(-delta_e / T)
```

La variable `T` du programme désigne l’énergie thermique $k_B T$ de la formule : on ne multiplie pas à nouveau par la constante de Boltzmann. À température nulle, un saut d’énergie strictement positif est rejeté par passage à la limite. La fonction renvoie une **décision booléenne**, pas la probabilité elle-même.

### Q16
> [!INDICATION]
> Dans « énergie après moins énergie avant », barrer toutes les liaisons dont aucun des deux spins n’a changé.

> [!INDICATION]
> Pour une liaison restante, écrire sa contribution avec le signe moins de l’énergie, d’abord avant, puis après le retournement.

#### Solution

Comptée une seule fois, la liaison entre $i$ et $j$ contribue pour $-s_i s_j$ avant le retournement et pour $+s_i s_j$ après. Sa variation est donc $2s_i s_j$.

Seules les liaisons issues du spin retourné changent d’énergie. On obtient

$$\boxed{\Delta E=2s_i\sum_{j\in V_i}s_j}$$

C’est le calcul de la seconde fonction de l’énoncé.

```python
def calcul_delta_e2(s, i):
    delta_e = 0
    for j in liste_voisins(i):
        delta_e = delta_e + 2 * s[i] * s[j]
    return delta_e
```

La première version copie toute la configuration puis la parcourt deux fois pour les deux énergies : son coût est $\Theta(n)$. La seconde ne lit que le spin choisi et ses quatre voisins : **temps et espace auxiliaire constants**. Elle ne retourne pas encore le spin ; la décision appartient au test de Boltzmann.

> [!METHODE]
> Pour vérifier une variation locale, partir d’un état dont l’énergie est facile à lire. Dans l’état uniforme, un retournement rend quatre liaisons défavorables au lieu de favorables. Le coût doit être positif et valoir 8 pour $J=1$.

### Q17
> [!INDICATION]
> À quel moment faut-il modifier la liste pour que le test suivant voie la bonne configuration, y compris lorsque deux sites successivement choisis sont voisins ?

#### Solution

Chaque essai tire un indice avec remise. On évalue le coût du retournement sur la liste **courante**. C’est uniquement en cas d’acceptation que la case change.

```python
def monte_carlo(s, T, n_tests):
    for _ in range(n_tests):
        i = randrange(n)
        delta_e = calcul_delta_e2(s, i)
        if test_boltzmann(delta_e, T):
            s[i] = -s[i]
```

`randrange(n)` inclut l’indice 0 et exclut l’indice `n`, qui serait hors de la liste. Le contrat est une modification en place : il n’y a pas de liste à renvoyer.

> [!PIEGE]
> Le compteur porte sur les **essais**, pas sur les retournements acceptés. Un refus consomme un essai, et un même site peut être tiré plusieurs fois.

### Q18
> [!INDICATION]
> La moyenne demandée porte-t-elle sur les instants successifs de la simulation ou sur les sites d’une seule configuration ?

#### Solution

On prépare un état neuf, on le fait évoluer, puis on calcule une moyenne spatiale sur l’état final.

```python
def aimantation_moyenne(n_tests, T):
    s = initialisation()
    monte_carlo(s, T, n_tests)
    return sum(s) / n
```

Si $N_+$ et $N_-$ désignent les nombres de spins positifs et négatifs à la fin, cette fonction renvoie

$$m=\frac{N_+-N_-}{n}.$$

Le résultat appartient à $[-1,1]$. On ne prend pas de valeur absolue et on ne divise pas par `n_tests`. En particulier, sans aucun essai, l’état initial uniforme donne 1.

### Q19
> [!INDICATION]
> Dresser la liste des opérations faites une seule fois ; les distinguer de celles qui sont répétées à chaque tentative.

#### Solution

| Étape | Coût d’une exécution | Nombre d’exécutions |
|---|---|---|
| Construire la liste initiale | $\Theta(n)$ | 1 |
| Tirer un site, évaluer la variation locale, décider | $\Theta(1)$ | `n_tests` |
| Sommer les spins de la liste finale | $\Theta(n)$ | 1 |

Le voisinage a toujours quatre éléments, quelle que soit la taille du réseau. Les tirages sont de coût constant d’après l’annexe ; on compte aussi les opérations numériques élémentaires à coût constant. Les trois étapes se **succèdent**, donc leurs coûts s’ajoutent :

$$\boxed{\Theta(n+n_{\mathrm{tests}})}$$

En particulier, si l’on choisit autant d’essais qu’il y a de sites, le coût total est linéaire en $n$, et non quadratique.

### Q20
> [!INDICATION]
> Pour un site fixé, compter les liaisons dont l’énergie change. Ne pas les confondre avec toutes les liaisons présentes dans la grille entière.

#### Solution

Si chaque spin interagit avec tous les autres, la somme locale de Q16 comporte $n-1$ termes. Une tentative reste moins chère qu’un recalcul des deux énergies globales : seules les liaisons incidentes au site choisi sont modifiées. Mais leur nombre n’est plus constant.

**Avec une sommation directe**, un essai coûte $\Theta(n)$. L’initialisation et le calcul de la moyenne restent linéaires, ce qui donne

$$\boxed{\Theta\bigl(n(1+n_{\mathrm{tests}})\bigr)}$$

Pour au moins un essai, on peut aussi écrire $\Theta(n\,n_{\mathrm{tests}})$.

**Portée de la réponse.** Il s’agit du coût de l’algorithme adapté en allongeant la liste des voisins. Si tous les couplages sont identiques et valent 1, une autre implémentation peut mémoriser la somme $S$ de tous les spins. La somme des voisins est alors $S-s_i$. Après un retournement accepté, on retranche à $S$ le double de l’ancienne valeur de $s_i$. Cette optimisation particulière rétablit un coût constant par essai.

### Q21
> [!INDICATION]
> Relier la possibilité de créer une liaison défavorable à la dépendance en température de la probabilité d’acceptation. Qu’indiquerait une prédominance des cases d’une couleur sur l’aimantation ?

#### Solution

À variation d’énergie strictement positive fixée, $\exp(-\Delta E/T)$ augmente avec la température du programme. Un spin peut donc plus facilement prendre une orientation défavorable par rapport à ses voisins.

À basse température, l’alignement est favorisé : de grandes régions peuvent porter le même signe et une orientation prédomine dans un état aimanté. En chauffant, l’agitation thermique affaiblit cet ordre. **Au-dessus de la température de Curie, l’ordre ferromagnétique à longue distance disparaît : le matériau est paramagnétique.** Le seuil indiqué est $T_C=2{,}269$ dans les unités de la simulation.

Dans la figure 5, les grandes plages de même signe visibles à $T=0{,}5$ se morcellent quand la température augmente. À $T=5$, le mélange des deux orientations est beaucoup plus fin.

La différence entre les proportions de cases foncées et claires donne directement l’aimantation signée. Sur un instantané de la grille finie, ces proportions peuvent différer même en phase paramagnétique.

## Partie IV — Exploration des domaines de Weiss

On considère le graphe des sites en ne gardant que les liaisons entre voisins de même signe. Un domaine de Weiss est une **composante connexe** de ce graphe. Les valeurs des spins restent dans `s` ; les marques du parcours sont placées dans une autre liste, `weiss`.

### Q22
> [!INDICATION]
> Deux sites voisins peuvent se rappeler l’un l’autre. À quel moment faut-il marquer un site pour empêcher ce cycle ?

> [!INDICATION]
> Un appel doit conserver le numéro du domaine et ne propager le parcours qu’à travers les liaisons autorisées.

#### Solution

On entre dans la fonction sur un site encore libre. On l’étiquette immédiatement, puis on appelle la même fonction sur chacun de ses voisins admissibles.

```python
def explorer_voisinage(s, i, weiss, num):
    weiss[i] = num
    for j in liste_voisins(i):
        if weiss[j] == -1 and s[j] == s[i]:
            explorer_voisinage(s, j, weiss, num)
```

Le marquage précède tout appel issu de `i` : un voisin ne pourra donc pas relancer une exploration de `i`. Chaque appel ajoute un site nouveau, ce qui assure la terminaison sur une grille finie.

Le parcours ne sort pas du domaine, puisqu’il ne franchit que des liaisons entre spins égaux. Réciproquement, le long de tout chemin de spins égaux partant du site initial, chaque site, une fois atteint, fait examiner le suivant. Ainsi **tout le domaine, et lui seul, reçoit le numéro `num`**. Sur un grand domaine, la profondeur des appels peut cependant dépasser la capacité de récursion de Python.

### Q23
> [!INDICATION]
> Que représente un indice placé dans la pile : un site déjà entièrement traité ou un travail qui reste à faire ?

> [!INDICATION]
> Si le marquage se fait au dépilement, un autre chemin a pu conduire au même site depuis son empilement. Prévoir ce cas avant d’examiner ses voisins.

#### Solution

On prend pour convention que l’appelant fournit une pile vide. La fonction y dépose l’indice de départ. Elle récupère ensuite le dernier indice ajouté ; si le site est encore libre, elle le marque et empile les voisins à examiner.

```python
def explorer_voisinage_pile(s, i, weiss, num, pile):
    pile.append(i)
    while pile:
        k = pile.pop()
        if weiss[k] != -1:
            continue  # déjà traité en suivant un autre chemin
        weiss[k] = num
        for j in liste_voisins(k):
            if weiss[j] == -1 and s[j] == s[k]:
                pile.append(j)
```

Les sites de la pile sont tous accessibles depuis le départ par un chemin de spins identiques. Un indice présent plusieurs fois ne provoque pas plusieurs développements : à sa deuxième extraction, sa marque impose de passer à la suite. Pour un domaine de $d$ sites, chaque premier traitement examine quatre voisins et provoque au plus quatre ajouts. Le travail est donc $\Theta(d)$, doublons compris.

> [!METHODE]
> Une pile explicite remplace les appels récursifs en attente. Elle ne rend pas la mémoire nécessaire constante, mais elle évite de dépendre de la limite de profondeur des appels Python.

### Q24
> [!INDICATION]
> Après l’exploration complète d’un domaine, comment reconnaître le premier site d’un domaine encore inconnu ?

> [!INDICATION]
> Faire progresser séparément l’indice parcourant la grille et le numéro à attribuer au prochain domaine.

#### Solution

Au départ, tous les marqueurs valent $-1$. On balaie les indices dans l’ordre croissant. Un site déjà étiqueté appartient à un domaine traité ; un site encore libre déclenche l’exploration complète d’un nouveau domaine.

```python
def construire_domaines_weiss(s):
    weiss = [-1] * n
    pile = []
    num = 0
    for i in range(n):
        if weiss[i] == -1:
            explorer_voisinage_pile(s, i, weiss, num, pile)
            num += 1
    return weiss
```

L’exploration vide la pile, qui peut être réutilisée au prochain départ. Le site 0 reçoit bien le numéro 0 ; on n’incrémente le numéro qu’une fois par domaine. Le balayage coûte $\Theta(n)$ et, sur l’ensemble des explorations, chaque site ne fait développer son voisinage qu’une fois. **L’étiquetage complet coûte donc $\Theta(n)$ en temps.**

Sur l’état uniforme, le résultat est `[0] * n`. Avec les lignes alternées de la figure 3, chaque ligne forme un domaine, donc `weiss[i] == i // h`. Dans la variante en damier sur une grille périodique de côté pair, aucun voisin n’a le même signe. Chaque site forme alors un domaine et le résultat est `list(range(n))`.

## Bilan

- **Dichotomie :** préciser la branche, vérifier l’encadrement et relier l’erreur au diamètre de l’intervalle. La condition d’arrêt doit garantir la précision sur l’inconnue.
- **SQL :** retrouver d’abord l’entité représentée par une ligne. Une valeur minimale et les lignes qui l’atteignent sont deux objets distincts ; une condition sur une moyenne ne se traite pas comme une condition sur une offre.
- **Simulation :** vérifier les indices sur un coin, puis les signes et les facteurs sur une configuration uniforme. Avant de recalculer une grandeur globale, chercher quelles contributions ont réellement changé.
- **Parcours :** séparer la donnée physique, la marque « déjà affecté » et le travail en attente. Le même raisonnement sert à numéroter les régions connexes d’une image, même lorsque la couleur de départ ne prend pas seulement deux valeurs.
