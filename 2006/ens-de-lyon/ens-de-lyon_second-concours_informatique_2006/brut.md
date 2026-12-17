# ENS de Lyon Second concours — Informatique 2006 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve « Autour de la notion de plus court chemin » dure trois heures, sans calculatrice. Les questions 1 à 7 portent sur les itinéraires d’un réseau routier, selon des critères de durée et de fiabilité. Les questions 8 à 14 modélisent les transvasements entre trois jarres par un graphe d’états. Les algorithmes sont donnés en Python, le langage étant au choix.

## Partie 1 — Recherche du meilleur itinéraire dans un réseau routier

### Q1

#### Solution

On compte le trajet vide de $u$ à $u$, de durée nulle. On adopte $\min\varnothing=+\infty$. Tout itinéraire non vide de longueur au plus $k+1$ se décompose en un préfixe de longueur au plus $k$ et une dernière route $(w,v)$. Son préfixe coûte au moins $d^{(k)}(u,w)$. Réciproquement, pour chaque $(w,v)\in R$ dont le préfixe optimal a un coût fini, prolonger ce préfixe par la route $(w,v)$ réalise le coût candidat. Le minimum fini est atteint, puisque le nombre de trajets de longueur bornée est fini.

La formule de l’énoncé vaut donc pour $u\ne v$. Sur la diagonale, le trajet vide donne $d^{(k+1)}(u,u)=0$. Par exemple, pour une ville isolée et $u=v$, le membre droit de l’énoncé vaut $+\infty$. La récurrence valable dans tous les cas est

$$\boxed{d^{(k+1)}(u,v)=\min\!\left\{d^{(k)}(u,v),\min_{(w,v)\in R}\bigl(d^{(k)}(u,w)+\delta(w,v)\bigr)\right\}}.$$

On initialise $d^{(0)}(u,u)$ à $0$ et $d^{(0)}(u,v)$ à $+\infty$ pour $v\ne u$.

### Q2

#### Solution

Si un itinéraire visite deux fois la même ville, la portion comprise entre ces visites peut être supprimée. Les extrémités restent les mêmes et la durée ne croît pas, car les durées sont positives ou nulles. En répétant l’opération, on obtient un itinéraire sans ville répétée, de longueur au plus $n-1$. Le trajet vide convient pour $u=v$. L’optimum est donc atteint parmi ces itinéraires courts dès que la destination est accessible. En cas d’inaccessibilité, toutes les valeurs sont infinies.

Pour tout $k\ge n-1$, on a donc

$$\boxed{d^{(k)}(u,v)=d^{(n-1)}(u,v).}$$

### Q3

#### Solution

On fixe $u$ et on numérote les villes de $0$ à $n-1$. Une passe examine la liste des $m=|R|$ routes, représentées par des triplets `(départ, arrivée, durée)`. Les relaxations lisent toutes les distances de la passe précédente. Pour chaque nouvelle distance, on mémorise le prédécesseur choisi, ou `None` si la valeur de la couche précédente est conservée.

```python
def plus_courts(n, arcs, source):
    infini = float("inf")
    distances = [infini] * n
    distances[source] = 0
    couches = []
    for _ in range(n - 1):
        suivantes = distances[:]
        predecesseurs = [None] * n
        for depart, arrivee, poids in arcs:
            if distances[depart] == infini:
                continue
            candidat = distances[depart] + poids
            if candidat < suivantes[arrivee]:
                suivantes[arrivee] = candidat
                predecesseurs[arrivee] = depart
        distances = suivantes
        couches.append(predecesseurs)
    return distances, couches


def itineraire(cible, distances, couches):
    if distances[cible] == float("inf"):
        return None
    ville = cible
    chemin = [ville]
    for predecesseurs in reversed(couches):
        precedent = predecesseurs[ville]
        if precedent is not None:
            ville = precedent
            chemin.append(ville)
    chemin.reverse()
    return chemin
```

La récurrence de Q1 prouve qu’après $k$ passes le tableau contient les $d^{(k)}(u,w)$. En remontant une couche, on conserve la ville courante ou on remonte l’arc mémorisé. Dans les deux cas on retrouve un état optimal de la couche précédente. La couche $0$ atteint seulement $u$, donc la reconstruction donne un itinéraire optimal si la distance est finie.

Le calcul et une reconstruction coûtent **$O(n(n+m))$ en temps et $O(n^2)$ en mémoire auxiliaire**. Une passe prépare deux tableaux de taille $n$, puis examine $m$ routes. La reconstruction lit au plus $n-1$ couches. Les tableaux donnent **les distances et un itinéraire optimal vers toute ville accessible depuis $u$**, ainsi que l’ensemble des villes inaccessibles.

### Q4

#### Solution

La probabilité d’accident est $1-\pi(\gamma)$. On maximise donc le produit $\pi(\gamma)$. Pour les routes avec $\pi(r)>0$, on prend le coût non négatif

$$c(r)=-\ln\pi(r).$$

Sur tout itinéraire de probabilité positive, la somme des coûts vaut $-\ln\pi(\gamma)$. La fonction $-\ln$ est strictement décroissante sur $]0,1]$. **On applique Q3 au sous-graphe des routes de probabilité positive, avec le poids $c$.** Si ce sous-graphe ne relie pas $u$ à $v$, tout itinéraire réalisable a une fiabilité nulle. Une exécution de Q3 avec toutes les routes fournit alors un itinéraire, ou constate que $v$ est inaccessible.

### Q5

#### Solution

On fixe deux coefficients strictement positifs $\alpha$ et $\beta$. Sur le sous-graphe des routes avec $\pi(r)>0$, on donne à chaque route le poids

$$c_{\alpha,\beta}(r)=\alpha\,\delta(r)-\beta\ln\pi(r).$$

Ce poids est non négatif. La somme sur un itinéraire $\gamma$ vaut $\alpha\,\delta(\gamma)-\beta\ln\pi(\gamma)$. On applique donc Q3 avec ce poids. Le rapport $\alpha/\beta$ règle l’importance relative de la durée et de la fiabilité. Un trajet au moins aussi rapide et au moins aussi fiable, avec une amélioration stricte sur l’un des critères, aurait un coût strictement inférieur. **L’itinéraire renvoyé est un compromis non dominé.** Si tous les itinéraires réalisables ont une fiabilité nulle, on choisit le plus rapide, à condition que la destination soit accessible.

### Q6

#### Solution

On représente les étapes par des sommets et les sections constructibles par des arêtes. Une section est représentée par deux arcs de poids égal à son temps de construction, en supposant que ce temps est identique dans les deux sens. Les deux équipes travaillent simultanément. Si elles doivent se rejoindre à une étape $x$, soient $D_1(x)$ et $D_2(x)$ les meilleurs temps de construction jusqu’à $x$ depuis leurs départs respectifs.

Toute jonction à $x$ prend au moins le plus grand de ces deux temps. Deux chemins optimaux vers $x$ permettent d’atteindre cette borne, l’équipe qui arrive la première pouvant attendre. S’ils se rencontrent plus tôt à une autre étape, cette étape fournit elle aussi une jonction. Le temps optimal est

$$\boxed{T_*=\min_{x\in V}\max\{D_1(x),D_2(x)\}.}$$

On lance Q3 depuis chacun des départs, puis on balaie les $n$ étapes. Si le minimum est infini, aucune jonction n’est possible. Sinon, pour une étape minimisante, on restitue les deux chemins par leurs prédécesseurs. Si les chemins ont des étapes communes avant leur extrémité, on peut les tronquer à la première étape du premier chemin qui appartient aussi au second. Les deux préfixes se rejoignent alors sans étape commune antérieure et leur temps est au plus $T_*$. Le calcul et la restitution coûtent **$O(n(n+m))$ en temps et $O(n^2)$ en mémoire auxiliaire**, où $m$ compte les arcs.

Si une jonction à l’intérieur d’une section est autorisée et que les temps de pose des portions d’une même section s’additionnent indépendamment du sens, on peut couper un plus court itinéraire entre les départs à la moitié de son temps de construction. Une jonction achevée en temps $T$ donne en effet un itinéraire de coût total au plus $2T$ en assemblant les deux tronçons construits. La coupure atteint donc la borne de la moitié du plus court temps. Un appel à Q3 et un balayage du chemin suffisent, avec les mêmes ordres de complexité.

### Q7

#### Solution

À partir de la source $u$, on considère les états $(w,t)$ où $w$ est la ville courante et $t$ la durée déjà consommée, avec $0\le t\le d$. Une route $(w,x)$ de durée $c$ permet la transition suivante si $t+c\le d$.

$$(w,t)\longrightarrow(x,t+c)$$

Un chemin de $(u,0)$ à l’état $(v,d)$ correspond exactement à un itinéraire de durée $d$. On fait un parcours en largeur en marquant les états dès leur insertion dans la file et en mémorisant leur prédécesseur. On code $(w,t)$ par l’entier $tn+w$.

```python
from collections import deque


def parcours_largeur(nombre, depart, cible, voisins):
    parents = [None] * nombre
    parents[depart] = depart
    file = deque([depart])
    while file:
        sommet = file.popleft()
        if sommet == cible:
            break
        for suivant in voisins(sommet):
            if parents[suivant] is None:
                parents[suivant] = sommet
                file.append(suivant)
    return parents


def remonter(parents, depart, cible):
    if parents[cible] is None:
        return None
    chemin = [cible]
    while chemin[-1] != depart:
        chemin.append(parents[chemin[-1]])
    chemin.reverse()
    return chemin


def itineraire_exact(n, arcs, u, v, d):
    if d < 0:
        return None
    sorties = [[] for _ in range(n)]
    for depart, arrivee, duree in arcs:
        sorties[depart].append((arrivee, duree))

    def voisins(sommet):
        temps, ville = divmod(sommet, n)
        for arrivee, duree in sorties[ville]:
            nouveau_temps = temps + duree
            if nouveau_temps <= d:
                yield nouveau_temps * n + arrivee

    cible = d * n + v
    parents = parcours_largeur((d + 1) * n, u, cible, voisins)
    chemin = remonter(parents, u, cible)
    if chemin is None:
        return None
    return [sommet % n for sommet in chemin]
```

L’état cible est marqué exactement lorsqu’il est accessible. Les routes de durée nulle peuvent créer des cycles dans une couche de temps. Le marquage empêche toute répétition d’un état dans la file. Les $n(d+1)$ états potentiels conduisent à examiner au plus $m(d+1)$ routes, calculées à partir des listes de sorties. **Le temps est $O((d+1)(n+m))$ et la mémoire est $O((d+1)n+m)$.**

## Partie 2 — Jeux de jarres

### Q8

#### Solution

On prend $X,Y,Z$ entiers strictement positifs dans l’unité choisie, comme dans l’exemple en pintes. Les quantités sont comprises entre zéro et la capacité de leur jarre. La conservation du liquide donne

$$\boxed{x+y+z=X.}$$

Après un transvasement, la jarre source est vide ou la jarre destination est pleine. L’état initial satisfait lui aussi cette propriété. Ainsi, **au moins une des trois jarres est vide ou pleine** dans tout état accessible. De plus, si $g=\gcd(X,Y,Z)$, alors $x,y,z$ sont des multiples de $g$. En effet, la quantité versée est le minimum de deux multiples de $g$, le contenu de la source et la place libre dans la destination. Cette propriété se conserve à chaque étape.

### Q9

#### Solution

Avec les capacités $(8,5,3)$, on obtient $x$ en retranchant $y+z$ de $8$. Les contraintes de Q8 imposent que $(y,z)$ soit sur le bord du rectangle. En particulier, $x=0$ force le coin $(5,3)$ et $x=8$ force le coin $(0,0)$. Voici le placement des sommets, avec $y$ croissant de gauche à droite et $z$ de bas en haut.

```text
z = 3     K   L   M   N   O   P
z = 2     I                   J
z = 1     G                   H
z = 0     A   B   C   D   E   F
y         0   1   2   3   4   5
```

Pour tracer les flèches, si $a_i$ est le contenu de la jarre de départ et $a_j$ celui de la jarre d’arrivée, on transfère le volume $q=\min(a_i,C_j-a_j)$, où $C_j$ est la capacité d’arrivée. On retient les volumes strictement positifs. Un transfert entre les jarres 1 et 2 change seulement $y$, d’où une flèche horizontale. Un transfert entre les jarres 1 et 3 change seulement $z$, d’où une flèche verticale. Un transfert entre les jarres 2 et 3 conserve $y+z$, d’où une flèche diagonale. Le tableau donne toutes les extrémités des flèches et le premier niveau atteint en partant de $A$.

| Sommet | État $(x,y,z)$ | Niveau | Destinations des flèches sortantes |
| --- | --- | ---: | --- |
| A | $(8,0,0)$ | 0 | F, K |
| B | $(7,1,0)$ | 6 | A, F, G, L |
| C | $(6,2,0)$ | 3 | A, F, I, M |
| D | $(5,3,0)$ | 2 | A, F, K, N |
| E | $(4,4,0)$ | 7 | A, F, L, O |
| F | $(3,5,0)$ | 1 | A, M, P |
| G | $(7,0,1)$ | 5 | A, B, H, K |
| H | $(2,5,1)$ | 4 | F, G, N, P |
| I | $(6,0,2)$ | 4 | A, C, J, K |
| J | $(1,5,2)$ | 5 | F, I, O, P |
| K | $(5,0,3)$ | 1 | A, D, P |
| L | $(4,1,3)$ | 7 | B, E, K, P |
| M | $(3,2,3)$ | 2 | C, F, K, P |
| N | $(2,3,3)$ | 3 | D, H, K, P |
| O | $(1,4,3)$ | 6 | E, J, K, P |
| P | $(0,5,3)$ | 2 | F, K |

Chaque sommet de niveau positif est atteint par une flèche issue du niveau précédent. On a donc **16 états accessibles**. Les sommets $A$ et $P$ ont deux sorties chacun, $F$ et $K$ trois chacun, et les douze autres quatre chacun. On compte ainsi **58 arcs orientés**. Parmi eux, 34 arcs forment 17 paires réciproques, d’où **41 paires de sommets reliés** si chaque double flèche est comptée une seule fois.

### Q10

#### Solution

Avec les sommets de Q9, voici deux chemins de $A$ à $E$.

```text
A → F → M → C → I → J → O → E
A → K → D → N → H → G → B → L → E
```

Toutes les transitions figurent dans le tableau de Q9 et chaque chemin a des sommets distincts. **Les deux procédures prennent respectivement sept et huit transvasements.**

### Q11

#### Solution

Soit $s_0=(X,0,0)$. On note $A_k(s)$ le booléen indiquant qu’on peut atteindre $s$ en au plus $k$ transvasements. On note $t\to s$ la relation de transvasement de Q9.

$$A_0(s)=\mathbf{1}_{\{s_0\}}(s)$$

$$\boxed{A_{k+1}(s)=A_k(s)\lor\bigvee_{t\to s} A_k(t)}$$

$$A(s)=\bigvee_{k\ge 0} A_k(s)$$

La récurrence s’obtient en distinguant les états déjà atteints au rang $k$ et les états obtenus par un transvasement supplémentaire. On calcule sa fermeture en partant de $s_0$, par une pile des états découverts dont les sorties restent à examiner.

```python
def transvasements(capacites, etat):
    for i in range(3):
        for j in range(3):
            if i != j:
                volume = min(etat[i], capacites[j] - etat[j])
                if volume > 0:
                    suivant = list(etat)
                    suivant[i] -= volume
                    suivant[j] += volume
                    yield tuple(suivant), volume


def etats_accessibles(X, Y, Z):
    capacites = (X, Y, Z)
    depart = (X, 0, 0)
    marques = {depart}
    pile = [depart]
    while pile:
        etat = pile.pop()
        for suivant, _ in transvasements(capacites, etat):
            if suivant not in marques:
                marques.add(suivant)
                pile.append(suivant)
    return marques
```

Tous les états marqués sont accessibles, par induction sur leur découverte. À la fin, l’ensemble marqué contient $s_0$ et tous les successeurs des états marqués. Il contient donc tout état accessible, par induction sur la longueur d’une suite de transvasements. Il y a un nombre fini de triplets entiers dans les bornes de Q8 et chaque triplet est empilé au plus une fois. Avec les opérations usuelles de l’ensemble en temps constant amorti, le calcul prend un temps et une mémoire linéaires en le nombre d’états accessibles, chaque état ayant au plus six successeurs.

### Q12

#### Solution

On code un état par $(y,z)$ puisqu’alors $x=X-y-z$. Les valeurs admissibles satisfont $0\le y\le Y$, $0\le z\le Z$ et $y+z\le X$. Une jarre vide ou pleine impose un point du bord de cette région. En effet, les conditions sur $y,z$ décrivent les côtés du rectangle, $x=0$ donne $y+z=X$ et $x=X$ donne l’origine.

Si $X\ge Y+Z$, la région est le rectangle entier. Deux côtés horizontaux comptent chacun $Y+1$ points entiers. Les côtés verticaux apportent chacun $Z-1$ points en plus. Le total est $2(Y+Z)$.

Si $X<Y+Z$, on pose $h=Y+Z-X$. La droite $y+z=X$ coupe le coin supérieur droit et joint $(Y,Z-h)$ à $(Y-h,Z)$. On perd $h$ points sur chacun des deux anciens côtés touchés, avec le coin commun compté deux fois. Le segment oblique ajoute $h-1$ points intérieurs au segment. Le nouveau bord compte donc $2(Y+Z)-h$ points. **Le nombre d’états accessibles est borné par**

$$\boxed{B=Y+Z+\min(X,Y+Z).}$$

En particulier, la borne vaut $X+Y+Z$ dans le cas tronqué. L’hypothèse d’intégralité dans l’unité choisie est nécessaire à l’énoncé de la borne. Les capacités $(4,5/2,3/2)$, obtenues en divisant celles de Q9 par deux, donnent encore 16 états correspondants, alors que $2(Y+Z)$ vaut $8$.

Pour énumérer les états, on numérote d’abord les points entiers du bord en faisant le tour à partir de $(0,0)$. Après le bas, on remonte par le bord droit, éventuellement oblique, puis on revient par le haut et le côté gauche. Les formules d’indice ci-dessous suivent cet ordre. Chaque transvasement positif mène à un point numéroté. Un parcours à partir de l’indice $0$ filtre les états effectivement accessibles.

```python
def graphe_jarres(X, Y, Z):
    capacites = (X, Y, Z)
    limite = min(Y, X - Z)
    couples = [(y, 0) for y in range(Y + 1)]
    couples.extend((min(Y, X - z), z) for z in range(1, Z + 1))
    couples.extend((y, Z) for y in range(limite - 1, -1, -1))
    couples.extend((0, z) for z in range(Z - 1, 0, -1))
    etats = [(X - y - z, y, z) for y, z in couples]

    def indice(etat):
        _, y, z = etat
        if z == 0:
            return y
        if y == min(Y, X - z):
            return Y + z
        if z == Z:
            return Y + Z + limite - y
        return Y + 2 * Z + limite - z

    def arcs_depuis(sommet):
        for suivant, volume in transvasements(capacites, etats[sommet]):
            yield indice(suivant), volume

    return etats, arcs_depuis


def etats_accessibles_bord(X, Y, Z):
    etats, arcs_depuis = graphe_jarres(X, Y, Z)

    def voisins(sommet):
        for suivant, _ in arcs_depuis(sommet):
            yield suivant

    parents = parcours_largeur(len(etats), 0, None, voisins)
    return [etat for etat, parent in zip(etats, parents) if parent is not None]
```

La liste contient $B$ candidats et chaque état examiné demande au plus six calculs de successeur, chacun de coût constant. **La construction et le filtrage utilisent $O(B)$ en temps et en mémoire.**

### Q13

#### Solution

Les transvasements coûtent chacun une étape. On applique un parcours en largeur au graphe de Q12. La cible, lorsqu’elle est admissible, est sur le bas du rectangle, d’indice $X/2$. Pour $X$ impair ou $X/2>Y$, le partage demandé est impossible. Les sommets retirés de la file sont dans l’ordre croissant du nombre d’arcs depuis le départ. Ainsi, le premier marquage de la cible donne une suite minimale, que l’on reconstruit par les prédécesseurs.

```python
def partage_minimal(X, Y, Z):
    moitie, reste = divmod(X, 2)
    if reste or moitie > Y:
        return None
    etats, arcs_depuis = graphe_jarres(X, Y, Z)

    def voisins(sommet):
        for suivant, _ in arcs_depuis(sommet):
            yield suivant

    parents = parcours_largeur(len(etats), 0, moitie, voisins)
    chemin = remonter(parents, 0, moitie)
    if chemin is None:
        return None
    return len(chemin) - 1, [etats[i] for i in chemin]
```

Le graphe a $B=Y+Z+\min(X,Y+Z)$ sommets et au plus $6B$ arcs. La préparation, le parcours et la reconstruction coûtent **$O(B)$ en temps et en mémoire**. Dans l’exemple, la cible $E$ est au niveau $7$ de Q9. **Le premier chemin de Q10 est optimal en sept étapes.**

### Q14

#### Solution

Le poids du liquide est proportionnel à son volume pour un même liquide. À un facteur positif commun près, le coût d’un arc est donc le volume $q$ transvasé. On cherche un plus court chemin pondéré par ces volumes avec l’algorithme de Dijkstra. Le tas contient les coûts provisoires. Une extraction à jour fixe le minimum pour le sommet extrait.

En effet, après avoir fixé le départ à zéro, on suppose exacts les coûts déjà fixés. Sur un chemin optimal vers le prochain sommet extrait, le premier sommet encore non fixé a reçu un coût provisoire au plus égal au coût du préfixe, lors du traitement de son prédécesseur. Ce préfixe ne coûte pas plus que le chemin entier, car les poids sont positifs. Le coût extrait est au plus celui de ce premier sommet. Comme il représente un chemin réalisable, il est optimal.

```python
from heapq import heappop, heappush


def partage_moins_fatigant(X, Y, Z):
    moitie, reste = divmod(X, 2)
    if reste or moitie > Y:
        return None
    etats, arcs_depuis = graphe_jarres(X, Y, Z)
    couts = [float("inf")] * len(etats)
    parents = [None] * len(etats)
    couts[0] = 0
    parents[0] = 0
    priorite = [(0, 0)]
    while priorite:
        cout, sommet = heappop(priorite)
        if cout != couts[sommet]:
            continue
        if sommet == moitie:
            break
        for suivant, volume in arcs_depuis(sommet):
            candidat = cout + volume
            if candidat < couts[suivant]:
                couts[suivant] = candidat
                parents[suivant] = sommet
                heappush(priorite, (candidat, suivant))
    chemin = remonter(parents, 0, moitie)
    if chemin is None:
        return None
    return couts[moitie], [etats[i] for i in chemin]
```

Chaque arc est examiné au plus une fois et peut donner une insertion dans le tas. Le tas reçoit donc au plus $6B+1$ entrées au total, y compris celles devenues périmées. La complexité est **$O(B\log(1+B))$ en temps et $O(B)$ en mémoire**, avec $B=Y+Z+\min(X,Y+Z)$. Dans l’exemple, Dijkstra fixe $E$ au coût $22$ et le premier chemin de Q10 transfère successivement 5, 3, 3, 2, 5, 1 et 3 pintes. **Le minimum est de 22 pintes transvasées au total.**

## Bilan

Le réseau routier se traite par relaxation sur le nombre maximal de routes. La fiabilité devient additive par transformation logarithmique, et la contrainte de durée exacte est représentée dans l’état du parcours. Pour les jarres, conservation et arrêt des transvasements ramènent le graphe au bord d’un polygone. Le parcours en largeur minimise le nombre de gestes et Dijkstra minimise le volume cumulé déplacé.
