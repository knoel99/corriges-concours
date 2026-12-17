# Mines-Ponts MP-PC-PSI — Informatique commune 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le sujet distingue trois tâches que l'on pourrait croire équivalentes : **énumérer** les premiers jusqu'à une borne, **obtenir** un candidat probablement premier et **estimer combien** il y a de premiers. La sortie attendue n'est pas la même ; l'algorithme et le moyen de le contrôler changent avec elle.

| Partie | Questions | Travail demandé |
|---|---|---|
| I — Préliminaires | Q1–Q5 | Lire une récursion et raisonner sur des flottants en Python 3. |
| II — Génération | Q6–Q14 | Programmer et chiffrer le coût d'un crible ; comparer un test de Fermat à cette référence. |
| III — Dénombrement | Q15–Q24 | Passer du crible aux effectifs cumulés, puis d'une intégrale singulière à un calcul par série. |
| IV — Performances | Q25–Q26 | Interroger en SQL des résultats de tests répartis sur plusieurs machines. |

**Gestion des 90 minutes.** Une répartition possible est de consacrer 10 minutes à I, 30 à II, 35 à III, 10 à IV et 5 à la relecture. Les questions de mémoire, le cumul de Q15 et les requêtes SQL sont accessibles sans avoir résolu la difficulté principale, l'analyse de la quadrature en Q21–Q23. L'énoncé permet d'appeler une fonction antérieure même si l'on n'a pas écrit son code : il faut alors connaître son **contrat**, notamment les bornes et la forme du résultat.

## Partie I — Préliminaires

Les instructions sont courtes ; la difficulté tient à leur lecture exacte. Pour une récursion, on cherchera ce qui est compté. Pour un flottant, on distinguera la valeur mathématique du résultat enregistré.

### Q1
> [!INDICATION]
> Repérer quelles fonctions appartiennent à un module et sous quels noms on veut les appeler ensuite.

#### Solution

```python
from math import log, sqrt, floor, ceil

print(log(0.5))
```

L'importation rend les quatre noms directement accessibles. Sans deuxième argument, `log` calcule le logarithme népérien ; `round` est déjà disponible. On conserve cet import pour la suite.

### Q2
> [!INDICATION]
> Dans la tolérance relative, identifier lequel des deux arguments sert de référence. De quel type est déjà le résultat d'une comparaison ?

#### Solution

```python
def sont_proches(x, y):
    atol = 1e-5
    rtol = 1e-8
    return abs(x - y) <= atol + abs(y) * rtol
```

`atol` fixe l'écart admissible lorsque `y` est nul. Le second terme augmente la tolérance proportionnellement à la taille de `y`. Le signe `<=` accepte aussi l'égalité au seuil.

> [!PIEGE]
> La formule imposée n'est pas symétrique en `x` et `y`. La remplacer par un test portant seulement sur `abs(x - y) / abs(y)` perd la tolérance absolue et échoue pour `y == 0`.

### Q3
> [!INDICATION]
> Faire une trace des arguments jusqu'au premier passage dans le cas de base, puis remonter les retours.

#### Solution

À partir de 1001, les divisions par 10 donnent successivement, aux arrondis près, $100{,}1$, $10{,}01$ puis $1{,}001$. L'appel sur $10{,}01$ effectue encore une division. Celui sur $1{,}001$ renvoie 0. À la remontée, les résultats sont 1, 2 et enfin **3**.

> [!METHODE]
> Compter les transitions vers un nouvel argument, et non les lignes de la trace : l'appel terminal ne compte pas pour une division.

### Q4
> [!INDICATION]
> Pour une base supérieure à 1, encadrer l'argument initial par deux puissances consécutives de cette base.

> [!INDICATION]
> Examiner séparément une valeur initiale inférieure à 1 et la plus petite valeur de `b` autorisée par le texte.

#### Solution

Pour $x\ge 1$ et $b\ge 2$, choisissons $k$ tel que $b^k\le x<b^{k+1}$. Juste après la $k$-ième division, $x/b^k$ appartient à $[1,b[$ ; aucune division supplémentaire n'est effectuée. C'est exactement ce que compte le programme. Ainsi $k=\lfloor\log_b x\rfloor$.

Pour $0<x<1$, le programme renvoie 0 sans diviser, alors que le logarithme est négatif. La formule valable pour tout $x>0$, si $b\ge 2$, est donc

$$\boxed{\max\left(0,\left\lfloor\frac{\ln x}{\ln b}\right\rfloor\right)}$$

Pour $b=1$, il n'y a pas de logarithme en base $b$. Si $x<1$, le cas de base renvoie 0. Sinon, l'appel récursif retrouve la même valeur et finit en pratique par dépasser la profondeur de récursion.

> [!PIEGE]
> La formule décrit le calcul en arithmétique exacte. En Python, `/` effectue une division flottante ; un arrondi près d'une puissance de la base peut modifier le test d'arrêt.

### Q5
> [!INDICATION]
> Pour la dernière valeur affichée, identifier les opérations dont le résultat a effectivement servi à former `x1`, puis faire de même pour `x2`.

#### Solution

En arithmétique exacte, les deux variables valent finalement $100\,000\times10^{-5}$, soit 1. En machine, $10^{-5}$ est déjà approché : son dénominateur réduit contient le facteur 5, alors qu'une fraction binaire finie a pour dénominateur une puissance de 2.

- `x1` est **remplacé** à chaque tour. Seul le dernier produit intervient dans sa valeur finale, et ce produit est arrondi à `1.0`.
- `x2` est **réutilisé** à chaque tour. L'addition suivante part de la somme déjà arrondie. Le déficit final par rapport à 1 est ici d'environ $1{,}92\times10^{-12}$.

`x1 == x2` est donc faux, alors que `sont_proches(x1, x2)` est vrai avec les tolérances de Q2. Cela n'implique pas que toute somme flottante sous-estime sa valeur exacte.

## Partie II — Génération de nombres premiers

Le crible construit une table exacte mais de taille proportionnelle à la borne. La seconde approche ne construit pas cette table : elle tire des candidats et tente de les éliminer. Le crible retrouve ensuite un rôle utile comme moyen de contrôle.

### II.a — Approche systématique

### Q6
> [!INDICATION]
> Mettre la capacité de la mémoire et la taille d'une case dans la même unité avant de diviser.

#### Solution

Un octet vaut 8 bits. Avec les 32 bits par booléen imposés, une case occupe donc 4 octets. En réservant toute la mémoire au tableau et en utilisant le Go décimal :

$$\boxed{N_{\max}\simeq\frac{4\times10^9\ \mathrm{octets}}{4\ \mathrm{octets/case}}=10^9\ \mathrm{cases}}$$

Avec la convention binaire, 4 Gio valent $4\times2^{30}$ octets : on trouve alors $2^{30}$ cases. L'ordre de grandeur est **un milliard d'entiers représentés**.

> [!PIEGE]
> C'est une estimation dans le modèle du sujet, pas une promesse d'allocation sur un interpréteur Python réel. La structure d'une liste et la mémoire déjà occupée par le programme ne sont pas comptées.

### Q7
> [!INDICATION]
> Combien d'états distincts faut-il stocker dans une case ? Comparer ensuite les tailles de deux cases, pas celles de deux mémoires.

#### Solution

Il faut distinguer vrai de faux : un **bit** suffit, avec par exemple 1 pour vrai et 0 pour faux. Si les bits sont groupés en mémoire sans espace perdu par case, les 32 bits qui représentaient une seule valeur en représentent maintenant 32. **Le gain sur $N_{\max}$ est un facteur 32.**

### Q8
> [!INDICATION]
> Écrire d'abord la correspondance entre un entier et l'indice de sa case, en se servant de l'exemple pour 4.

> [!INDICATION]
> Dans la boucle de marquage, choisir un premier multiple qui ne raye pas le nombre premier lui-même. Vérifier les bornes sur un carré parfait.

#### Solution

La table commence au nombre 1, alors que les indices Python commencent à 0. Ainsi l'entier `m` est représenté par `table[m - 1]`. On teste la borne sur le carré de `p` pour ne pas avoir à arrondir une racine carrée.

```python
def erato_iter(N):
    table = [True] * N
    table[0] = False
    p = 2
    while p * p <= N:
        if table[p - 1]:
            for m in range(2 * p, N + 1, p):
                table[m - 1] = False
        p += 1
    return table
```

Pourquoi la borne suffit-elle ? Si un entier composé $m$ s'écrit $uv$ avec $2\le u\le v$, alors $u\le\sqrt m$. Il possède donc un diviseur premier au plus égal à $\sqrt N$. Le passage sur ce premier marque $m$. Inversement, un entier rayé dans la boucle est un multiple strict d'un entier au moins égal à 2 : aucun premier ne disparaît.

> [!METHODE]
> Deux tests de bord vérifient des propriétés différentes : `erato_iter(1)` doit donner `[False]` ; `erato_iter(4)` doit inclure le passage sur 2 et donner `[False, True, True, False]`.

### Q9
> [!INDICATION]
> Les deux boucles n'effectuent pas le même travail pour chaque `p`. Pour un `p` qui déclenche un marquage, compter les valeurs de `m` dans son `range`.

> [!INDICATION]
> Séparer le coût d'initialisation, les tests de la boucle extérieure et la somme des coûts de marquage. À quelle borne faut-il appliquer l'estimation fournie ?

#### Solution

Dans le modèle où un accès à la table et un marquage ont un coût constant :

- l'initialisation écrit $N$ cases ;
- la boucle extérieure examine au plus $\sqrt N$ entiers ;
- seuls les **premiers** $p\le\sqrt N$ déclenchent une boucle intérieure. Parmi les $\lfloor N/p\rfloor$ multiples positifs de $p$ jusqu'à $N$, cette boucle les traite tous sauf $p$.

Le nombre de marquages vaut ainsi

$$M(N)=\sum_{\substack{p\le\sqrt N\\p\ \mathrm{premier}}}\left(\left\lfloor\frac{N}{p}\right\rfloor-1\right).$$

Remplacer chaque terme par $N/p$ introduit une erreur bornée par 2 par premier, donc $O(\sqrt N)$ en tout. On applique la somme d'inverses de l'énoncé avec la borne $\sqrt N$. Or

$$\ln\ln\sqrt N=\ln\ln N-\ln 2.$$

Le terme dominant est donc de l'ordre de $N\ln\ln N$. Il domine aussi l'initialisation :

$$\boxed{T(N)=\Theta(N\ln\ln N)}$$

> [!PIEGE]
> Une case déjà fausse peut être marquée à nouveau. Compter seulement le nombre de composés à éliminer sous-estimerait le travail du programme.

### Q10
> [!INDICATION]
> Quel est le plus petit entier ayant exactement $n$ chiffres en base 2 ? Quel est le premier qui en a un de plus ?

#### Solution

Choisissons la base 2. Le premier bit d'un entier positif écrit sans zéro initial vaut 1. Il en résulte $2^{n-1}\le N<2^n$. À un facteur constant près, $N$ vaut donc $2^n$. Par ailleurs, $\ln N$ est de l'ordre de $n$, si bien que $\ln\ln N$ est de l'ordre de $\ln n$. On obtient

$$\boxed{T=\Theta(2^n\ln n)}$$

Le crible est presque linéaire en la **valeur** de la borne, mais exponentiel en la **longueur de son écriture**. Il n'y a pas contradiction : ajouter un bit peut doubler le nombre de cases à construire.

### II.b — Génération rapide de nombres premiers

### Q11
> [!INDICATION]
> Écrire la somme géométrique en notant soigneusement son premier exposant. Le bit de la graine en fait-il partie ?

#### Solution

D'après la plage d'indices de Q11, $A$ reçoit une fois chaque puissance de 2 d'exposant 1 à $N-1$. La somme des puissances d'exposants 0 à $N-1$ vaut $2^N-1$. Il faut lui retirer $2^0$ :

$$\boxed{A=2^N-2}$$

Pour $N=1$, la somme est vide et la formule donne bien 0. Le squelette de la question suivante teste **aussi** $x_0$ : si l'on suit ce squelette et que tous les $x_i$ pour $i\ge 1$ considérés sont impairs, le résultat vaut $2^N-2+(x_0\bmod 2)$.

### Q12
> [!INDICATION]
> Conserver une seule lecture de l'horloge. Quelle partie en reste-t-il après soustraction du nombre entier de secondes ?

> [!INDICATION]
> Préciser ce que doit contenir `xi` au début du tour `i`. Cela fixe l'ordre du test de parité et du calcul du carré.

#### Solution

On exprime la fraction de seconde en dix-millionièmes de seconde, conformément à la résolution indiquée. L'arrondi tient compte de la représentation flottante ; le modulo garde sept positions décimales. Pour l'exemple de l'énoncé, on obtient la graine `7931523`.

```python
from time import time

def bbs(N):
    p1 = 24375763
    p2 = 28972763
    M = p1 * p2
    t = time()
    xi = round((t - int(t)) * 10**7) % (10**7)
    A = 0
    for i in range(N):
        if xi % 2 == 1:
            A += 2**i
        xi = (xi * xi) % M
    return A
```

Au début du tour `i`, `xi` contient $x_i$ et les bits de rang strictement inférieur à `i` ont déjà été décidés. Si `xi` est impair, ajouter `2**i` place un 1 au rang `i`, sans modifier ces bits. À la sortie, on a construit un entier entre 0 et $2^N-1$ inclus.

> [!PIEGE]
> Écrire deux appels à `time()` dans la soustraction peut combiner deux instants différents. De même, élever `xi` au carré avant le premier test ferait commencer la sortie avec la parité de $x_1$, et non celle de la graine.

### Q13
> [!INDICATION]
> Séparer la génération d'un candidat dans le bon intervalle et la décision de l'accepter. Que faire si le nombre de codes binaires dépasse le nombre de candidats ?

> [!INDICATION]
> Le test pour une base suppose celle-ci strictement inférieure au candidat. Examiner à part les petits candidats avant d'utiliser les quatre bases.

#### Solution

Il y a `n_max - 2` entiers entre 2 inclus et `n_max` exclu. On choisit `k` de sorte que `2**k` couvre ce nombre de possibilités ; `bbs(k)` joue le rôle d'un décalage à partir de 2. Si le candidat déborde, on recommence.

```python
def premier_rapide(n_max):
    bases = (2, 3, 5, 7)
    k, capacite = 1, 2
    while capacite < n_max - 2:
        k += 1
        capacite *= 2

    while True:
        p = 2 + bbs(k)
        if p >= n_max:
            continue
        if p in bases:
            return p
        if p > 7 and all(pow(a, p - 1, p) == 1 for a in bases):
            return p
```

Pour $p>7$ premier, le petit théorème de Fermat donne un reste de 1 pour chacune des quatre bases. Un reste différent suffit donc à éliminer $p$. `pow(a, p - 1, p)` fait le calcul modulaire sans avoir à construire la puissance entière avant de prendre le reste.

Les candidats entre 2 et 7 sont décidés exactement : 2, 3, 5 et 7 sont premiers, les autres ne le sont pas. Au-delà, passer les tests signifie **« composé non détecté, ou premier »**. Les quatre bases fixes ne donnent pas à elles seules une probabilité d'erreur universelle.

### Q14
> [!INDICATION]
> Quel résultat antérieur permet de contrôler tous les tirages avec une seule préparation ? Sur quel effectif doit porter le taux d'erreur ?

> [!INDICATION]
> Comparer « strictement inférieur » en Q13 à « inférieur ou égal » ici. Vérifier aussi la précondition de Q13 pour les petites bornes.

#### Solution

On construit une fois le crible jusqu'à $N$. Chaque résultat accepté par le générateur se contrôle ensuite en lisant une seule case. Si le même composé est trouvé deux fois, il s'agit bien de deux erreurs parmi les `nb` tirages.

```python
def stats_bbs_fermat(N, nb):
    if N < 2:
        raise ValueError("aucun candidat premier pour N < 2")
    table = erato_iter(N)
    borne = max(13, N + 1)
    faux = []
    for _ in range(nb):
        p = premier_rapide(borne)
        while p > N:
            p = premier_rapide(borne)
        if not table[p - 1]:
            faux.append(p)
    return len(faux) / nb, faux
```

Pour $N\ge 12$, l'appel avec `N + 1` suffit et la boucle `while p > N` n'a pas de tour à effectuer. Pour $2\le N<12$, utiliser la borne 13 et recommencer les tirages trop grands évite d'appeler `premier_rapide` hors contrat. Le cas $N=1$ n'a pas de solution conforme : la fonction de Q13 ne renvoie jamais 1.

> [!METHODE]
> Il s'agit d'un **taux observé sur les sorties**, pas sur les candidats essayés dans la boucle de Fermat. Un candidat rejeté avant la sortie n'appartient pas à l'échantillon contrôlé.

## Partie III — Compter les nombres premiers

Le comptage exact demande de cumuler les résultats du crible. Le comptage approché fait intervenir li : l'enjeu devient alors de bien évaluer une fonction réelle, indépendamment de l'erreur que l'on fait ensuite en l'utilisant pour approcher $\pi$.

### III.a — Calcul de $\pi(n)$ via un crible

### Q15
> [!INDICATION]
> Quand on passe de $n-1$ à $n$, quelle seule information nouvelle peut modifier $\pi$ ?

#### Solution

Le compteur augmente de 1 exactement quand l'entier courant est premier. On enregistre sa valeur **après** ce test pour inclure l'entier $n$.

```python
def Pi(N):
    table = erato_iter(N)
    resultat = []
    compte = 0
    for n in range(1, N + 1):
        if table[n - 1]:
            compte += 1
        resultat.append([n, compte])
    return resultat
```

Ainsi, pour 4, le compteur prend successivement les valeurs 0, 1, 2, 2. Le crible n'est appelé qu'une fois. Les $N$ tests de case et les $N$ ajouts en fin de liste coûtent au total $\Theta(N)$ hors crible.

> [!PIEGE]
> Refaire `sum(table[:n])` pour chaque `n` donnerait les bonnes valeurs, mais recompterait tous les préfixes. La somme de leurs longueurs est quadratique en $N$.

### Q16
> [!INDICATION]
> Traduire la négation de l'inégalité stricte. À quel moment peut-on conclure qu'elle est fausse ? À quel moment peut-on conclure qu'elle est vraie partout sur la plage ?

#### Solution

On lit chaque paire `[n, compte]` ; sa seconde composante est la valeur exacte $\pi(n)$. Pour la borne $n>5393$ indiquée dans l'extrait :

```python
def verif_Pi(N):
    for n, compte in Pi(N):
        if n > 5393 and n / (log(n) - 1) >= compte:
            return False
    return True
```

L'égalité constitue déjà un contre-exemple. La liste de Q15 inclut le couple d'abscisse $N$. Si $N=5393$, la plage des tests est vide et la réponse est `True`. Pour tester également le seuil 5393 lui-même, il suffirait de changer la garde en `n >= 5393`.

### III.b — Calcul d'une valeur approchée de $\pi(n)$

**Estimation de li par quadrature numérique**

### Q17
> [!INDICATION]
> Choisir une taille d'entrée qui compte le travail effectué, puis la relier à la longueur de l'intervalle et au pas.

#### Solution

Notons $m=(b-a)/h$ le nombre de panneaux de largeur $h$. Un rectangle demande le calcul de son abscisse droite, une évaluation de la fonction et une accumulation, le tout en temps constant par hypothèse. **Le coût est $\Theta(m)$.**

À intervalle fixé, ce coût est en $\Theta(1/h)$ : diviser le pas par deux double le nombre de rectangles. À pas fixé, c'est la longueur d'intervalle qui commande le temps. En particulier, pour l'intégration tronquée jusqu'à $x>1$, les deux morceaux totalisent $x/h-2$ panneaux sous les hypothèses de divisibilité du sujet.

### Q18
> [!INDICATION]
> Sur un panneau, quelles valeurs faut-il pour un rectangle centré ? Pour un trapèze, quelle valeur peut-on réutiliser au panneau suivant ?

#### Solution

Le rectangle centré utilise une valeur de la fonction, prise au milieu du panneau. Le trapèze utilise les deux valeurs aux extrémités. Il suffit même de $m+1$ évaluations pour $m$ trapèzes si l'on conserve la valeur à l'extrémité commune de deux panneaux consécutifs.

**Les deux méthodes sont linéaires en $m$, donc en $\Theta(1/h)$ à intervalle fixé.** C'est une comparaison à **même pas**, qui ne préjuge pas du nombre de panneaux nécessaire pour obtenir une précision donnée.

### Q19
> [!INDICATION]
> Numéroter les panneaux à partir de 1. Où se trouve le bord droit du panneau numéro `j` ?

> [!INDICATION]
> Le nombre de panneaux est un entier en mathématiques, mais son calcul utilise une division flottante. Repenser à Q5 avant d'écrire une boucle sur les abscisses.

#### Solution

La somme à calculer est

$$h\sum_{j=1}^{m}\frac{1}{\ln(a+jh)}.$$

Il est préférable d'utiliser un indice entier, plutôt que de mettre à jour une abscisse par des additions jusqu'à ce qu'elle atteigne `b`.

```python
def inv_ln_rect_d(a, b, pas):
    m = round((b - a) / pas)
    s = 0.0
    for j in range(1, m + 1):
        s += 1.0 / log(a + j * pas)
    return pas * s
```

`round` exploite l'hypothèse que le quotient est mathématiquement entier. Une troncature par `int` perdrait un panneau si le quotient était représenté par un flottant légèrement inférieur à cet entier. L'indice `j = m` compte le bord droit du dernier panneau. La borne `a` n'est jamais évaluée, ce qui permettra de partir de 0 sans calculer son logarithme.

### Q20
> [!INDICATION]
> Selon la position de $x$, le chemin de 0 à $x$ rencontre-t-il la singularité ? Dans ce cas, relire les deux bornes intérieures de la définition en valeur principale.

> [!INDICATION]
> Vérifier les cas où l'un des intervalles à intégrer se réduit à un point : la fonction de Q19 a été demandée pour deux bornes strictement ordonnées.

#### Solution

À gauche de 1, il n'y a rien à découper. À droite de 1, on omet la bande comprise entre $1-h$ et $1+h$, car l'énoncé impose $\varepsilon=h$. La valeur principale est une **limite** : à pas fixé, on n'en calcule qu'une approximation.

```python
def li_d(x, pas):
    if x < 0 or pas <= 0:
        raise ValueError("domaine ou pas incorrect")
    if x == 0:
        return 0.0
    if x == 1:
        return -float("inf")
    if x < 1:
        return inv_ln_rect_d(0.0, x, pas)

    s = 0.0
    if 1 - pas > 0:
        s += inv_ln_rect_d(0.0, 1 - pas, pas)
    if x > 1 + pas:
        s += inv_ln_rect_d(1 + pas, x, pas)
    return s
```

Par exemple, si $x=1+h$, le second morceau est vide : il n'y a pas de rectangle positif à ajouter. Pour une extrémité plus grande, le premier panneau positif **commence** en $1+h$ ; cela ne veut pas dire que la hauteur du rectangle à droite sera prise en ce point.

**Lecture du cas $x=1$.** L'extraction affiche « renvoie 1 », mais affiche également `1` pour des symboles d'infini. La convention `-float("inf")` correspond à la limite : près de 1, une primitive du terme singulier $1/(t-1)$ est $\ln|t-1|$, qui tend vers $-\infty$. Si l'on impose le `1` littéral du texte transmis comme valeur spéciale, on écrit `return 1` dans cette seule branche, sans changer la quadrature.

**Analyse des résultats de `li_d`**

### Q21
> [!INDICATION]
> Écrire le quotient qui définit un écart relatif. Un pic de ce quotient impose-t-il un pic de son numérateur ?

#### Solution

L'écart relatif à la référence est, lorsque le dénominateur est non nul,

$$\frac{\left|\mathrm{li\_d}(x,h)-\mathrm{ref\_li}(x)\right|}{\left|\mathrm{ref\_li}(x)\right|}.$$

À droite de 1, li est croissante, de dérivée $1/\ln x$. Elle passe par zéro dans la région signalée, vers $1{,}45$ ; on peut aussi situer ce zéro en cherchant le changement de signe de $\mathrm{Ei}(\ln x)$ avec la série donnée à la fin de la partie. Près de ce point, un écart absolu non nul est divisé par un très petit nombre. **C'est ce qui produit le pic relatif ; li n'y a pas de singularité.**

> [!METHODE]
> Au voisinage d'un zéro de la grandeur de référence, regarder d'abord l'erreur absolue. C'est aussi dans cette situation que le terme absolu d'un critère comme celui de Q2 est utile.

### Q22
> [!INDICATION]
> Poser $u=t-1$ et ne garder d'abord que le terme dominant de $\ln(1+u)$. Que devient la contribution de ce terme sur deux morceaux symétriques ?

> [!INDICATION]
> Prendre les deux panneaux qui touchent la bande exclue. Comparer, non leurs largeurs, mais les distances au pôle des points où leurs hauteurs sont évaluées.

#### Solution

Au voisinage de 1, on a

$$\frac{1}{\ln(1+u)}=\frac{1}{u}+\frac12+O(u).$$

Le premier terme change de signe lorsqu'on remplace $u$ par $-u$. Sa valeur principale sur un intervalle symétrique est nulle. La partie restante est bornée : omettre sa contribution sur une bande de largeur $2h$ ne coûte que $O(h)$. **L'omission de cette bande n'explique donc pas, à elle seule, un grand écart persistant.**

Regardons les deux rectangles à droite les plus proches de la bande :

| Panneau | Point d'évaluation | Contribution du seul terme $1/(t-1)$, largeur comprise |
|---|---|---|
| $[1-2h,1-h]$ | $1-h$ | $-1$ |
| $[1+h,1+2h]$ | $1+2h$ | $1/2$ |

Plus généralement, du côté gauche on échantillonne aux distances $h,2h,3h,\ldots$ ; du côté droit, seulement aux distances $2h,3h,\ldots$. Sur une zone symétrique allant jusqu'à la distance $mh$, les contributions du terme singulier se simplifient deux à deux, sauf la contribution $-1$ et la contribution extérieure $1/m$. À largeur de zone fixée, cette dernière tend vers zéro avec le pas.

Cela explique **un biais négatif d'ordre un** dans `li_d` au-delà de 1. Contrairement au phénomène de Q5, il existerait même avec des calculs parfaitement exacts : c'est le choix des points d'évaluation qui rompt la compensation.

### Q23
> [!INDICATION]
> Que faut-il imposer aux positions et aux poids des points situés de part et d'autre de 1 pour que les termes singuliers se compensent ?

#### Solution

On peut conserver les deux intervalles tronqués et utiliser les **rectangles centrés** sur chacun. Les milieux les plus proches du pôle sont alors $1-3h/2$ et $1+3h/2$. Les deux suivants sont $1-5h/2$ et $1+5h/2$. Chaque paire porte le même poids $h$ : les termes en $1/(t-1)$ s'annulent sur la partie symétrique. Le reste de l'intégrande est borné près de 1, et les parties éloignées du pôle relèvent d'une quadrature ordinaire. Il reste des erreurs qui décroissent avec le pas, mais plus le défaut d'ordre un de Q22.

Une autre modification consiste à **intégrer le pôle à part**. Pour $x>1$ :

$$\mathrm{li}(x)=\ln(x-1)+\int_0^x\left(\frac{1}{\ln t}-\frac{1}{t-1}\right)\,dt.$$

Le logarithme est la valeur principale de l'intégrale du terme soustrait. La différence entre parenthèses se prolonge en 1 par $1/2$, d'après le développement de Q22. On peut donc appliquer la quadrature à une fonction sans pôle, en utilisant ce prolongement au point 1.

**Estimation de li via Ei**

### Q24
> [!INDICATION]
> Donner deux noms différents à l'argument de li et à celui d'Ei. Auquel se rapportent le logarithme de la série et la borne de stabilité ?

> [!INDICATION]
> Au lieu de reconstruire une puissance et une factorielle, chercher le facteur qui fait passer de $u^{k-1}/(k-1)!$ à $u^k/k!$.

#### Solution

L'argument d'Ei est $u=\ln x$. La série proposée contient $\ln u$, elle exige donc $u>0$. La contrainte numérique porte elle aussi sur **$u$**, qui ne doit pas dépasser 40. Le domaine utilisé pour `li_dev` est ainsi $1<x\le e^{40}$. Cela ne signifie pas que li n'existe pas sur $]0,1[$ : c'est la série **telle qu'elle est fournie** qui ne s'y applique pas.

On initialise `s` avec la somme d'ordre zéro, $\gamma+\ln u$. Pour chaque nouvel indice, on met à jour `w`, qui contient alors $u^k/k!$, et l'on ajoute `w / k` à la somme. Les deux sommes successives sont disponibles simultanément pour le test de Q2.

```python
def li_dev(x):
    MAXIT = 100
    if not (x > 1.0):
        return False
    u = log(x)
    if u > 40.0:
        return False

    s = 0.577215664901 + log(u)
    w = 1.0
    for k in range(1, MAXIT + 1):
        w = w * u / k
        suivant = s + w / k
        if sont_proches(s, suivant):
            return suivant
        s = suivant
    return False
```

Si le centième terme permet de satisfaire le critère, le code renvoie encore la somme correspondante. Il ne renvoie `False` pour manque de convergence qu'après ce dernier essai. Il n'y a ni boucle imbriquée ni liste de termes : **$O(\texttt{MAXIT})$ en temps dans le pire cas et $O(1)$ en espace auxiliaire**.

> [!PIEGE]
> Le critère demandé porte sur deux sommes **consécutives**. Le satisfaire n'est pas, en général, une démonstration que l'erreur par rapport à la somme infinie est inférieure à la même tolérance.

## Partie IV — Analyse de performance de code

Les deux tables n'ont pas la même unité d'observation : une ligne est une machine dans `ordinateurs`, une exécution dans `fonctions`. Cette distinction détermine la clé, le sens de la jointure et la table dont il faut partir pour chaque requête.

### Q25
> [!INDICATION]
> Chercher deux événements de test différents qui doivent pourtant porter la même valeur de `nom`.

#### Solution

La fonction `li` peut être évaluée sur deux machines, ou par `rectangles` puis par `trapezes`. Ces exécutions sont des tests distincts, donc des lignes distinctes de `fonctions`, avec la même valeur dans la colonne `nom`. **Une clé primaire devant identifier une ligne de façon unique, `nom` ne convient pas.** C'est l'identifiant du test, et non le nom de la fonction mathématique, qui pourrait jouer ce rôle s'il est garanti unique.

### Q26
> [!INDICATION]
> Pour chacune des trois sorties, déterminer ce que représentera une ligne : un bilan global, une machine ou un test.

> [!INDICATION]
> Dans la deuxième demande, la négation porte sur l'existence d'un test satisfaisant plusieurs conditions à la fois. Dans la troisième, bien distinguer la grandeur qui sert au tri de celles qu'il faut afficher.

#### Solution

**1. Compter les machines et calculer leur RAM moyenne.** La table `ordinateurs` contient déjà une ligne par machine. Une jointure avec les essais risquerait de compter plusieurs fois les machines très utilisées. Les deux agrégats portent ici sur toute la table :

```sql
SELECT COUNT(*) AS nb_ordinateurs, AVG(ram) AS ram_moyenne
FROM ordinateurs;
```

La moyenne est exprimée en Go comme la colonne `ram`.

**2. Chercher les machines sans le test spécifié.** Pour chaque machine, on demande s'il existe une ligne de test qui désigne cette machine, la fonction `li` **et** l'algorithme `rectangles`. On retient la machine si la réponse est négative :

```sql
SELECT o.nom
FROM ordinateurs AS o
WHERE NOT EXISTS (
    SELECT 1
    FROM fonctions AS f
    WHERE f.teste_sur = o.nom
      AND f.nom = 'li'
      AND f.algorithme = 'rectangles'
);
```

Cette requête retient aussi une machine qui n'a encore participé à **aucun** test, comme il se doit.

**3. Afficher une ligne par test de `Ei`.** L'algorithme et le temps dépendent du test ; la puissance est un attribut de la machine. On relie la colonne `teste_sur` à la clé `ordinateurs.nom`. Le test le plus lent ayant le temps le plus grand, on trie les durées en ordre décroissant :

```sql
SELECT f.algorithme, o.nom AS pc, o.gflops
FROM fonctions AS f
JOIN ordinateurs AS o ON o.nom = f.teste_sur
WHERE f.nom = 'Ei'
ORDER BY f.temps_exec DESC;
```

> [!PIEGE]
> Trouver sur un PC un test avec un autre algorithme ne prouve pas que `rectangles` n'y a jamais été testé pour `li`. Il faut vérifier l'**absence** de la combinaison visée, et non la présence d'une combinaison différente.

## Bilan

- **Fixer une convention d'indice avant de coder.** La case `n - 1` représente $n$ dans le crible ; le bit `i` représente $2^i$ dans le générateur. Tester les petites bornes révèle immédiatement la plupart des décalages.
- **Choisir la bonne taille d'entrée pour une complexité.** Le coût du crible s'exprime très différemment en fonction de $N$ ou de sa longueur binaire. En quadrature, l'unité de travail est le panneau ; dans une série, c'est le terme, à condition de le mettre à jour par récurrence.
- **Identifier ce que mesure une erreur.** Un composé accepté par Fermat, une erreur relative près d'un zéro et une compensation manquée de part et d'autre d'un pôle sont trois phénomènes distincts, qui demandent trois contrôles différents.
- **En SQL, partir de la ligne que l'on veut rendre.** Un agrégat sur les machines, une recherche d'absence et une restitution de tests n'appellent pas la même requête, même lorsqu'ils utilisent les mêmes tables.
