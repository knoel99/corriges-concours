# ENS de Lyon Second concours — Informatique 2006 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

« Autour de la notion de plus court chemin » est une épreuve de trois heures, sans calculatrice. Le sujet autorise le langage de son choix et insiste sur la justification des coûts. Les algorithmes sont donnés ici en Python. Les preuves utilisent des graphes orientés, des récurrences, des invariants et des parcours avec mémorisation des prédécesseurs.

- Les Q1 à Q7 partent d’un réseau routier et traitent successivement la durée minimale, la sécurité, le compromis entre les deux critères, la rencontre de deux équipes et la recherche d’un itinéraire de durée exacte.
- Les Q8 à Q14 construisent un graphe de transvasements. On réduit le nombre d’états par conservation et par la règle d’arrêt d’un geste, puis on optimise le nombre d’opérations ou le volume total déplacé.

Le sujet demande de changer plusieurs fois de représentation. Les questions Q1, Q4 et Q8 se prêtent à une réponse courte une fois le bon invariant ou changement de coût trouvé. Le tableau de Q9 sert directement à Q10 et fournit un exemple de contrôle pour Q13 et Q14. Sur trois heures, on peut consacrer environ 80 minutes à chaque partie et garder les 20 dernières minutes pour vérifier les cas limites, les reconstructions et les complexités. Si une preuve bloque, l’énoncé permet d’admettre un résultat précédent et de poursuivre.

## Partie 1 — Recherche du meilleur itinéraire dans un réseau routier

Les villes sont les sommets et les routes sont les arcs. Le sens de chaque arc compte. Les couches successives permettent de raisonner sur le nombre de routes autorisées, même quand les poids décrivent autre chose qu’une durée.

**Rappel de cours.** La longueur d’un chemin est son nombre d’arcs. Son coût est la somme des poids de ces arcs. Le chemin vide a une longueur et un coût nuls. Pour des coûts non négatifs, supprimer une portion qui revient à son point de départ préserve les extrémités et peut diminuer le coût. Une liste de sorties donne directement les routes qui partent du sommet courant.

### Q1

> [!INDICATION]
> Coupez un itinéraire juste avant sa dernière route. Quelle borne sur le nombre de routes reste-t-il au préfixe ?

> [!INDICATION]
> Testez aussi une ville isolée comme point de départ et d’arrivée. Quel trajet faut-il envisager avant d’exiger une dernière route ?

#### Solution

On compte le trajet vide de $u$ à $u$, de durée nulle. On adopte $\min\varnothing=+\infty$. Tout itinéraire non vide de longueur au plus $k+1$ se décompose en un préfixe de longueur au plus $k$ et une dernière route $(w,v)$. Son préfixe coûte au moins $d^{(k)}(u,w)$. Réciproquement, pour chaque $(w,v)\in R$ dont le préfixe optimal a un coût fini, prolonger ce préfixe par la route $(w,v)$ réalise le coût candidat. Le minimum fini est atteint, puisque le nombre de trajets de longueur bornée est fini.

La formule de l’énoncé vaut donc pour $u\ne v$. Sur la diagonale, le trajet vide donne $d^{(k+1)}(u,u)=0$. Par exemple, pour une ville isolée et $u=v$, le membre droit de l’énoncé vaut $+\infty$. La récurrence valable dans tous les cas est

$$\boxed{d^{(k+1)}(u,v)=\min\!\left\{d^{(k)}(u,v),\min_{(w,v)\in R}\bigl(d^{(k)}(u,w)+\delta(w,v)\bigr)\right\}}.$$

On initialise $d^{(0)}(u,u)$ à $0$ et $d^{(0)}(u,v)$ à $+\infty$ pour $v\ne u$.

La valeur héritée de la couche $k$ rend le trajet vide disponible à chaque étape. Une formulation équivalente consiste à mettre à part la diagonale, où la distance reste nulle, et à appliquer la formule de l’énoncé aux couples de villes distinctes. On peut aussi ajouter à chaque ville une boucle fictive de coût nul. Elle fournit un dernier arc au trajet vide et conserve les valeurs des minima.

> [!METHODE]
> Dans une récurrence obtenue en retirant le dernier geste, examinez à part les solutions qui ne comportent aucun geste. Un trajet de longueur au plus zéro est précisément le cas de base.

### Q2

> [!INDICATION]
> Prenez un itinéraire qui revient à une ville déjà visitée. Repérez la portion que l’on peut enlever en gardant les mêmes extrémités.

> [!INDICATION]
> Comptez les routes d’un trajet dont toutes les villes sont distinctes. Reliez ce nombre à la borne commune cherchée.

#### Solution

Si un itinéraire visite deux fois la même ville, la portion comprise entre ces visites peut être supprimée. Les extrémités restent les mêmes et la durée ne croît pas, car les durées sont positives ou nulles. En répétant l’opération, on obtient un itinéraire sans ville répétée, de longueur au plus $n-1$. Le trajet vide convient pour $u=v$. L’optimum est donc atteint parmi ces itinéraires courts dès que la destination est accessible. En cas d’inaccessibilité, toutes les valeurs sont infinies.

Pour tout $k\ge n-1$, on a donc

$$\boxed{d^{(k)}(u,v)=d^{(n-1)}(u,v).}$$

Le raccordement reste valide même avec des sens uniques. Si les positions $i<j$ portent la même ville, la route qui suivait la position $j$ peut suivre la position $i$. Si $j$ est la dernière position, on termine à la position $i$. Chaque suppression réduit strictement le nombre de routes, y compris lorsque la portion enlevée a une durée nulle.

Un chemin de longueur $p$ sans répétition rencontre $p+1$ villes. Voilà pourquoi la borne porte sur $n-1$ routes. Elle est uniforme sur les couples de villes. Une chaîne orientée de $n$ villes, avec seulement une route de chaque ville vers la suivante, a besoin des $n-1$ routes pour joindre ses extrémités.

### Q3

> [!INDICATION]
> Fixez la ville de départ et cherchez quelles valeurs une même passe peut calculer pour toutes les arrivées.

> [!INDICATION]
> Pour reconstruire un chemin, conservez l’origine de chaque amélioration. Demandez-vous à quelle couche elle appartient et comment repérer une valeur simplement conservée.

#### Solution

**Rappel de cours.** Une relaxation par l’arc $(a,b)$ consiste à comparer le meilleur coût déjà trouvé pour $b$ au coût obtenu en prolongeant un trajet vers $a$. Ici, l’indice de couche donne un sens précis à chacun de ces coûts. Une couche neuve commence par une copie de l’ancienne. Les mises à jour de la couche neuve s’accumulent pendant le balayage, tandis que les candidats sont calculés à partir de la couche ancienne.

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

Pour lire le code, on peut prendre trois villes et les seuls arcs $0\to1$ et $1\to2$, tous deux de coût $1$. À la première passe, la ville $2$ reste à coût infini. Elle apparaît à la deuxième passe, et sa chaîne de prédécesseurs remonte alors de $2$ vers $1$, puis vers $0$. Une mise à jour en place aurait pu utiliser la valeur toute neuve de la ville $1$ dès la première passe. La garantie « au plus $k$ routes » dépend donc bien des deux couches.

Le calcul des durées seules se fait avec deux tableaux de taille $n$. Ici, on garde en plus les choix de toutes les passes pour pouvoir reconstruire un témoin. Lorsqu’une amélioration est à égalité avec la valeur courante, le code conserve le choix déjà mémorisé. L’égalité des coûts permet ce choix sans changer l’optimum.

> [!PIEGE]
> Une entrée `None` dans une couche signifie que la solution passe à la couche précédente en restant dans la même ville. Le signal d’inaccessibilité est la distance infinie.

### Q4

> [!INDICATION]
> Exprimez la probabilité d’accident à partir de la probabilité donnée dans le sujet.

> [!INDICATION]
> Cherchez une fonction qui transforme un produit en somme tout en convertissant la maximisation en minimisation. Isolez les routes qui annulent le produit.

#### Solution

La probabilité d’accident est $1-\pi(\gamma)$. On maximise donc le produit $\pi(\gamma)$. Pour les routes avec $\pi(r)>0$, on prend le coût non négatif

$$c(r)=-\ln\pi(r).$$

Sur tout itinéraire de probabilité positive, la somme des coûts vaut $-\ln\pi(\gamma)$. La fonction $-\ln$ est strictement décroissante sur $]0,1]$. **On applique Q3 au sous-graphe des routes de probabilité positive, avec le poids $c$.** Si ce sous-graphe ne relie pas $u$ à $v$, tout itinéraire réalisable a une fiabilité nulle. Une exécution de Q3 avec toutes les routes fournit alors un itinéraire, ou constate que $v$ est inaccessible.

Pour un itinéraire $\gamma$ de routes successives $r_1,\ldots,r_p$ et de probabilité positive, le calcul utilisé pour justifier la transformation est

$$\sum_{i=1}^{p}c(r_i)=-\ln\!\left(\prod_{i=1}^{p}\pi(r_i)\right).$$

Une route parfaitement fiable a un coût nul. Le trajet vide, avec une probabilité égale au produit vide $1$, a lui aussi un coût nul. Ces cas rentrent dans Q2 et Q3. Il est important de distinguer la valeur de l’optimum du statut de la destination. Une destination joignable uniquement par une route de probabilité nulle possède encore un itinéraire optimal, même si sa probabilité d’accident vaut $1$.

### Q5

> [!INDICATION]
> Reprenez les deux coûts additifs disponibles après Q4. Comment les réunir dans une seule valeur qui reste additive le long d’un itinéraire ?

> [!INDICATION]
> Comparez l’optimum à un trajet hypothétique qui améliore un critère et conserve l’autre. Quel rôle joue le signe des coefficients ?

#### Solution

On fixe deux coefficients strictement positifs $\alpha$ et $\beta$. Sur le sous-graphe des routes avec $\pi(r)>0$, on donne à chaque route le poids

$$c_{\alpha,\beta}(r)=\alpha\,\delta(r)-\beta\ln\pi(r).$$

Ce poids est non négatif. La somme sur un itinéraire $\gamma$ vaut $\alpha\,\delta(\gamma)-\beta\ln\pi(\gamma)$. On applique donc Q3 avec ce poids. Le rapport $\alpha/\beta$ règle l’importance relative de la durée et de la fiabilité. Un trajet au moins aussi rapide et au moins aussi fiable, avec une amélioration stricte sur l’un des critères, aurait un coût strictement inférieur. **L’itinéraire renvoyé est un compromis non dominé.** Si tous les itinéraires réalisables ont une fiabilité nulle, on choisit le plus rapide, à condition que la destination soit accessible.

Le compromis dépend de l’unité de durée. Par exemple, on peut comparer la durée à une durée de référence $T_0>0$ en prenant $\alpha=1/T_0$. Le coefficient $\beta$ exprime alors le poids accordé à la perte de fiabilité mesurée sur l’échelle logarithmique.

Lorsque $\gamma_1$ est plus rapide et moins fiable que $\gamma_2$, avec des probabilités toutes deux positives, $\gamma_1$ est préféré par ce critère si le gain de temps pondéré dépasse le surcoût de risque. La comparaison s’écrit

$$\alpha\bigl(\delta(\gamma_2)-\delta(\gamma_1)\bigr)>\beta\ln\!\left(\frac{\pi(\gamma_2)}{\pi(\gamma_1)}\right).$$

Cela précise le sens du compromis. Les poids permettent de décider quelle amélioration on accepte d’échanger contre une dégradation de l’autre critère.

> [!METHODE]
> Pour reprendre un algorithme de plus court chemin, vérifiez que le critère global se décompose en une somme de coûts de routes. C’est cette propriété qui permet de relaxer une route à la fois.

### Q6

> [!INDICATION]
> Fixez provisoirement l’étape de rencontre. Que font les deux équipes pendant ce temps, et à quel moment la jonction est-elle terminée ?

> [!INDICATION]
> Regardez quelles données Q3 fournit en une seule exécution depuis un départ. Exploitez-les pour comparer toutes les étapes possibles.

#### Solution

On représente les étapes par des sommets et les sections constructibles par des arêtes. Une section est représentée par deux arcs de poids égal à son temps de construction, en supposant que ce temps est identique dans les deux sens. Les deux équipes travaillent simultanément. Si elles doivent se rejoindre à une étape $x$, soient $D_1(x)$ et $D_2(x)$ les meilleurs temps de construction jusqu’à $x$ depuis leurs départs respectifs.

Toute jonction à $x$ prend au moins le plus grand de ces deux temps. Deux chemins optimaux vers $x$ permettent d’atteindre cette borne, l’équipe qui arrive la première pouvant attendre. S’ils se rencontrent plus tôt à une autre étape, cette étape fournit elle aussi une jonction. Le temps optimal est

$$\boxed{T_*=\min_{x\in V}\max\{D_1(x),D_2(x)\}.}$$

On lance Q3 depuis chacun des départs, puis on balaie les $n$ étapes. Si le minimum est infini, aucune jonction n’est possible. Sinon, pour une étape minimisante, on restitue les deux chemins par leurs prédécesseurs. Si les chemins ont des étapes communes avant leur extrémité, on peut les tronquer à la première étape du premier chemin qui appartient aussi au second. Les deux préfixes se rejoignent alors sans étape commune antérieure et leur temps est au plus $T_*$. Le calcul et la restitution coûtent **$O(n(n+m))$ en temps et $O(n^2)$ en mémoire auxiliaire**, où $m$ compte les arcs.

Si une jonction à l’intérieur d’une section est autorisée et que les temps de pose des portions d’une même section s’additionnent indépendamment du sens, on peut couper un plus court itinéraire entre les départs à la moitié de son temps de construction. Une jonction achevée en temps $T$ donne en effet un itinéraire de coût total au plus $2T$ en assemblant les deux tronçons construits. La coupure atteint donc la borne de la moitié du plus court temps. Un appel à Q3 et un balayage du chemin suffisent, avec les mêmes ordres de complexité.

Une façon de vérifier le critère est de placer deux sections de durées $4$ et $6$ de part et d’autre d’une étape intermédiaire. La jonction à cette étape prend $6$ unités de temps. Choisir l’un des deux départs comme jonction demande $10$ unités. Si la rencontre est possible en pleine section, la même ligne se termine en $5$ unités, à mi-chemin en temps de pose.

Dans le calcul aux étapes, on compare des valeurs indexées par la même étape. L’équipe arrivée la première peut attendre sur place. La valeur de la rencontre vient de l’équipe arrivée la seconde. Pour restituer le tracé des rails, on suit le premier chemin depuis son départ, puis le second en ordre inverse à partir de leur point de jonction.

### Q7

> [!INDICATION]
> Une arrivée dans une même ville à deux instants différents offre-t-elle les mêmes possibilités pour atteindre la durée exacte ? Enrichissez la notion d’état en conséquence.

> [!INDICATION]
> À partir de l’état courant et d’une route sortante, déterminez le nouvel état. Pensez à un marquage qui fonctionne même s’il existe des routes de durée nulle.

#### Solution

Une ville intermédiaire peut être visitée plusieurs fois sur un trajet de durée imposée. Une boucle de durée positive peut même fournir le temps manquant. Le bon objet pour le marquage doit distinguer des arrivées à des durées cumulées différentes. Comme les poids sont entiers et non négatifs, un chemin de durée totale $d$ a tous ses cumuls entre $0$ et $d$.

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

La correspondance avec le graphe d’états se vérifie dans les deux sens. Un itinéraire de durée $d$ fournit la suite de ses villes et de ses temps cumulés. Un chemin du graphe d’états fournit une suite de routes originales dont les durées s’additionnent jusqu’à $d$. Pour écrire la réponse en termes de l’indicatrice du sujet, $A(u,v,d)$ vaut $1$ exactement quand l’état $(v,d)$ est marqué.

Le test `parents[suivant] is None` réalise le marquage en temps constant grâce au codage entier. L’état de départ se marque lui-même. En remontant jusqu’à lui, on s’arrête même si une route de durée nulle ramène à la ville de départ. L’espace mémoire dépend des états et des listes de sorties. Les arcs du grand graphe sont produits pendant le parcours.

**Coût pseudo-polynomial.** Le temps dépend de la valeur numérique de $d$. L’écriture de $d$ en binaire peut être beaucoup plus courte que la liste de ses valeurs intermédiaires.

> [!PIEGE]
> Si on marque seulement les villes, une seconde arrivée dans la même ville à un autre temps peut être écartée. Si on marque les couples (ville, temps), une boucle de durée nulle est traitée sans répétition dans la file.

## Partie 2 — Jeux de jarres

Un sommet représente les trois contenus à un instant donné. Un arc représente un geste complet, depuis un état jusqu’à l’arrêt du transvasement. La question à résoudre fixe ensuite le coût d’un arc.

**Rappel de cours.** Un graphe d’états peut être parcouru en calculant les voisins au fur et à mesure. Il faut pouvoir reconnaître efficacement un état déjà vu. Dans un graphe où chaque arc vaut une unité, la file FIFO découvre les états dans l’ordre de leur distance en nombre d’arcs. Avec des poids positifs variables, la file de priorité permet de traiter les coûts cumulés dans l’ordre croissant.

### Q8

> [!INDICATION]
> Listez ce qu’un transvasement conserve et ce qui provoque son arrêt.

> [!INDICATION]
> Si les capacités ont un diviseur entier commun, suivez ce diviseur dans le calcul de la quantité versée.

#### Solution

On prend $X,Y,Z$ entiers strictement positifs dans l’unité choisie, comme dans l’exemple en pintes. Les quantités sont comprises entre zéro et la capacité de leur jarre. La conservation du liquide donne

$$\boxed{x+y+z=X.}$$

Après un transvasement, la jarre source est vide ou la jarre destination est pleine. L’état initial satisfait lui aussi cette propriété. Ainsi, **au moins une des trois jarres est vide ou pleine** dans tout état accessible. De plus, si $g=\gcd(X,Y,Z)$, alors $x,y,z$ sont des multiples de $g$. En effet, la quantité versée est le minimum de deux multiples de $g$, le contenu de la source et la place libre dans la destination. Cette propriété se conserve à chaque étape.

**Rappel de cours.** Un invariant se prouve en deux étapes. On le vérifie dans l’état initial, puis on démontre qu’une opération qui part d’un état le satisfaisant aboutit à un état qui le satisfait aussi. La somme se conserve par retrait et ajout du même volume. Le fait d’avoir au moins une jarre vide ou pleine se vérifie directement à la fin de chaque opération par la règle d’arrêt.

Pour les bornes et les parcours des questions suivantes, les quantités entières rendent l’ensemble des états fini. Le diviseur commun donne parfois une obstruction plus forte. Avec des capacités $(10,6,4)$, la cible $(5,5,0)$ respecte la conservation, les capacités et la présence d’une jarre vide. Tous les contenus accessibles sont cependant pairs.

### Q9

> [!INDICATION]
> Placez d’abord les couples $(y,z)$ permis par Q8. Retrouvez ensuite $x$ par conservation.

> [!INDICATION]
> Depuis un sommet, examinez les six choix ordonnés d’une jarre de départ et d’une jarre d’arrivée. Lisez les niveaux successifs d’accessibilité à partir du sommet initial.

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

Par exemple, depuis $F=(3,5,0)$, vider la seconde jarre dans la première conduit à $A$. Verser de la première dans la troisième conduit à $P$. Verser de la seconde dans la troisième conduit à $M$. On peut suivre sur le dessin un déplacement horizontal, un déplacement vertical et un déplacement diagonal.

On peut aussi vérifier le total par direction. Les lignes horizontales extrêmes apportent dix arcs chacune et les deux lignes intermédiaires deux chacune, soit 24. Les deux colonnes extrêmes apportent six arcs chacune et les quatre colonnes intermédiaires deux chacune, soit 20. Sur chacune des sept diagonales de somme $y+z$ comprise entre $1$ et $7$, un transvasement entre les deux petites jarres relie les deux extrémités dans les deux sens, soit 14 arcs diagonaux.

### Q10

> [!INDICATION]
> Comparez les branches que l’on peut prendre depuis l’état initial. Pour chacune, cherchez une chaîne de flèches jusqu’à la cible.

> [!INDICATION]
> Lisez toujours dans le sens de la flèche et vérifiez que la liste des sommets obtenue n’a pas de doublon.

#### Solution

Avec les sommets de Q9, voici deux chemins de $A$ à $E$.

```text
A → F → M → C → I → J → O → E
A → K → D → N → H → G → B → L → E
```

Toutes les transitions figurent dans le tableau de Q9 et chaque chemin a des sommets distincts. **Les deux procédures prennent respectivement sept et huit transvasements.**

Dans le premier chemin, on verse successivement de la jarre 1 vers la 2, de la 2 vers la 3, de la 3 vers la 1, de la 2 vers la 3, de la 1 vers la 2, de la 2 vers la 3 puis de la 3 vers la 1. La quantité de chaque geste se déduit des deux états adjacents. Le second chemin débute en remplissant la jarre 3 et atteint la cible depuis $L=(4,1,3)$ en transférant les trois pintes de la jarre 3 vers la jarre 2.

### Q11

> [!INDICATION]
> Ajoutez un indice indiquant le nombre maximal d’opérations dont on dispose. Identifiez la valeur initiale en posant ce nombre à zéro.

> [!INDICATION]
> Pour construire les états qui deviennent vrais, partez de l’état initial et propagez le marquage le long des transvasements possibles.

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

La récurrence organise une propagation de la valeur vraie depuis $s_0$. À chaque état nouvellement marqué correspond un chemin de découverte. Une pile suffit ici, puisque tout ordre d’exploration qui finit par traiter chaque état découvert produit le même ensemble. Le choix de la file prendra de l’importance à Q13, lorsque l’ordre d’arrivée fixera un coût.

Écrire directement une équation de point fixe pour $A$ peut introduire des solutions booléennes parasites. Si deux états forment une composante inaccessible et que chacun a l’autre pour prédécesseur, leur attribuer la valeur $1$ peut satisfaire les équations locales. La récurrence initialisée au seul $s_0$ sélectionne la solution minimale, obtenue par propagation.

> [!PIEGE]
> Un appel récursif direct sur les prédécesseurs peut tourner en boucle. L’indice $k$ donne une récurrence bien fondée et le marquage permet de calculer sa fermeture.

### Q12

> [!INDICATION]
> Éliminez $x$ grâce à la conservation. Dessinez les inégalités restantes dans le repère $(y,z)$, puis traduisez les conditions de jarre vide ou pleine.

> [!INDICATION]
> Quand la droite $y+z=X$ coupe deux côtés du rectangle, distinguez les anciens points supprimés et les nouveaux points du segment oblique. Traitez les extrémités à part.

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

Pour $Y<X<Y+Z$, les sommets du polygone se suivent sur ce schéma.

```text
z
↑
Z  (0,Z)────────(X−Z,Z)
     │                 ╲
     │                 (Y,X−Y)
     │                   │
0  (0,0)───────────────(Y,0) → y
```

Le parcours de la liste suit ce même contour. Le bord inférieur prend les indices de $0$ à $Y$. Le bord droit et son éventuel prolongement oblique prennent ensuite un point par nouvelle valeur de $z$, jusqu’à $Z$. Sur le bord supérieur, on décroît en $y$ à partir du dernier point déjà inséré. Le bord gauche se finit en décroissant en $z$ jusqu’au point juste au-dessus de l’origine. Par exemple, si $X$ vaut $7$, $Y$ vaut $5$ et $Z$ vaut $3$, le coin supérieur droit est le seul point entier retiré. Les deux extrémités du segment oblique sont déjà comptées, et la nouvelle borne est de 15 candidats.

Le codage par indice permet de retrouver un état et de vérifier son marquage sans recherche dans le tableau. La condition $y=\min(Y,X-z)$ identifie exactement le point de droite pour chaque hauteur. Les tests suivants distinguent le haut du côté gauche. Une fois ce tableau prêt, la propagation depuis l’origine décide lesquels de ces candidats sont accessibles.

### Q13

> [!INDICATION]
> Attribuez un même prix à tous les arcs. Quelle propriété d’une file FIFO peut alors servir à calculer ce prix minimal ?

> [!INDICATION]
> Pour restituer la procédure, mémorisez pour chaque état l’opération ou le sommet qui l’a fait découvrir la première fois.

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

La preuve du parcours en largeur repose sur les couches. Quand un état de profondeur $j$ est retiré de la file, tous les états de profondeur inférieure ont déjà été traités. Un successeur encore inconnu est atteint avec $j+1$ arcs. Un trajet comportant moins d’arcs l’aurait découvert depuis une couche plus basse. Chaque indice est mis en file une seule fois, et la chaîne de parents revient d’une couche par étape.

Quand le partage a des coordonnées admissibles, `None` peut encore être renvoyé si la cible reste non marquée. La complexité est linéaire en $Y+Z$ dans le cas rectangulaire, et linéaire en $X+Y+Z$ avec la borne affichée pour le cas tronqué. Ces bornes comptent des états et les candidats sont construits une seule fois.

> [!METHODE]
> Le même graphe peut servir à décider l’accessibilité ou à optimiser le nombre d’opérations. Pour ce deuxième objectif, l’ordre du parcours garantit la minimalité.

### Q14

> [!INDICATION]
> Calculez le coût d’un transvasement à partir de la quantité effectivement déplacée. À quelle condition sur les poids peut-on employer un algorithme glouton de plus court chemin ?

> [!INDICATION]
> Un même sommet peut être proposé avec plusieurs coûts provisoires. Comment le reconnaître lorsqu’un ancien coût ressort de la file de priorité ?

#### Solution

**Rappel de cours.** Dijkstra maintient pour chaque sommet un coût réalisable, infini tant qu’aucun chemin n’est connu. Il choisit ensuite le plus petit coût provisoire parmi les sommets dont les sorties restent à traiter. Ce choix permet de fixer un coût définitif avec des poids non négatifs. À coût égal, l’ordre de traitement des sommets peut être choisi librement.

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

Une relaxation peut ajouter une nouvelle entrée pour un sommet déjà présent. Si le sommet figurait au coût $10$ et qu’un nouveau trajet l’atteint au coût $5$, on conserve le meilleur coût dans le tableau et on ajoute l’entrée de coût $5$. Lorsque l’entrée à $10$ est extraite, le tableau permet de l’ignorer. Avec ce tas, chaque entrée est insérée et extraite au plus une fois. Le nombre total d’entrées est borné par le nombre d’arcs augmentés de l’entrée initiale.

Dans l’exemple, le parcours pondéré fixe les coûts suivants jusqu’à la cible. Les sommets qui partagent un coût peuvent être traités dans un ordre quelconque au sein de leur ligne.

| Sommets fixés | Volume cumulé minimal (pintes) |
| --- | ---: |
| A | 0 |
| K | 3 |
| F | 5 |
| D | 6 |
| M, P | 8 |
| N | 9 |
| C, H | 11 |
| I | 13 |
| G | 16 |
| B | 17 |
| J | 18 |
| O | 19 |
| L | 20 |
| E | 22 |

La relaxation par couches de Q3 reste applicable au même graphe pondéré. Avec au plus six arcs par sommet, elle donne un calcul quadratique en $B$. Le tas ramène le temps à l’ordre annoncé en évitant de repasser sur tous les arcs à chaque couche.

> [!PIEGE]
> Le premier coût découvert pour la cible peut encore s’améliorer. On s’arrête lorsqu’elle est extraite avec son coût à jour.

## Bilan

- **Écrire une récurrence sur les chemins.** Fixer le paramètre de couche, isoler la dernière route, vérifier le trajet vide et démontrer les deux sens de la transition. Les prédécesseurs doivent conserver l’information de couche si la récurrence en dépend.
- **Transformer le critère.** Le logarithme convertit le produit des fiabilités en somme. Le signe du logarithme détermine le sens de l’optimisation. Pour une durée exacte, l’information modifiant les transitions futures, le temps consommé, entre dans l’état.
- **Réduire et parcourir les états.** Une égalité de conservation permet de supprimer une coordonnée. La règle d’arrêt impose ici un contour. La complexité dépend du nombre d’états mémorisés et des transitions réellement examinées.
- **Choisir l’ordre de traitement.** La pile suffit pour énumérer les états accessibles. La file FIFO fait apparaître les niveaux en nombre de gestes. Le tas donne la priorité au coût cumulé dans Dijkstra. Dans chaque cas, la chaîne de parents restitue une procédure vérifiable.

Les réflexes à réemployer sont l’identification d’un cas de base pour Q1, l’ajout d’une variable d’état pour Q7 et le passage d’un invariant physique à un codage compact pour Q12. Les Q13 et Q14 permettent de réviser le lien entre le critère, l’ordre du parcours et la preuve d’optimalité.
