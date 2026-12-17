# ENS de Lyon Second concours — Informatique 2009 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures, intitulée « Graphes de communications », contient 18 questions. Deux objets à portée radio sont reliés par une arête non orientée. Dans ce modèle, une émission atteint tous les voisins de l’émetteur.

- **Partie 1 — Chemins et distance.** L’adjacence borne l’écart de distance à une source. Un parcours en largeur calcule ces distances par couches.
- **Partie 2 — Multi-points relais, routage et diffusion.** Il faut couvrir les sommets à deux sauts par un choix de relais, puis démontrer ce que ce choix garantit pour les routes et pour la transmission d’un message.
- **Partie 3 — Ensembles dominants.** Les priorités données par les identifiants permettent de justifier les suppressions. Un argument géométrique et un calcul de probabilité bornent le nombre moyen de sommets conservés.
- **Partie 4 — Coloration.** Deux algorithmes distribués réduisent le nombre de couleurs d’un arbre. Il faut suivre les tours sur les figures et montrer que les mises à jour simultanées préservent un coloriage valide.

Les questions Q1.1, Q2.2, Q2.3 et Q4.1 peuvent se traiter rapidement. Dans la partie 2, garder du temps pour distinguer le problème de routage du déroulement réel de la diffusion. Dans les deux dernières parties, poser les invariants avant de détailler la preuve permet de maîtriser la longueur de la rédaction. Les figures et les deux algorithmes sont lus sur le PDF du sujet.

## Partie 1 — Chemins et distance

**Rappel de cours.** Dans un graphe sans poids, la longueur d’un chemin est son nombre d’arêtes. Depuis un sommet source, la couche d’indice $k$ contient les sommets dont un plus court chemin utilise exactement $k$ arêtes. Une file suit l’ordre d’arrivée des sommets, ce qui permet de traiter les couches successivement.

### Q1.1

> [!INDICATION]
> Partir d’un plus court chemin qui arrive à l’une des extrémités de l’arête et regarder ce que coûte sa prolongation.

#### Solution

On prolonge un plus court chemin de $x$ à $y$ par l’arête $\{y,z\}$ lorsque ce chemin existe. La distance de $x$ à $z$ est au plus la longueur obtenue.

$$
d_G(x,z)\le d_G(x,y)+1
$$

Le graphe est non orienté. En partant d’un plus court chemin vers $z$, l’arête peut être utilisée en sens inverse.

$$
d_G(x,y)\le d_G(x,z)+1
$$

**Lorsque les distances sont finies, leur écart absolu est au plus 1.** L’existence d’un chemin vers l’une des deux extrémités entraîne celle d’un chemin vers l’autre. En l’absence de tels chemins, les deux distances valent $+\infty$.

> [!PIEGE]
> Des sommets voisins peuvent appartenir à une même couche. Dans un triangle, les deux voisins de la source sont tous les deux à distance 1.

### Q1.2

> [!INDICATION]
> Organiser les découvertes autour de la source en examinant d’abord ses voisins, puis les sommets atteints au saut suivant.

> [!INDICATION]
> Choisir une structure qui traite les sommets dans leur ordre de découverte. Se demander à quel moment un sommet doit être marqué pour éviter plusieurs insertions.

#### Solution

On lance un parcours en largeur depuis $x$. Une étiquette infinie signifie que le sommet n’a pas encore été découvert. Les opérations sur la file sont supposées en temps constant.

```text
pour tout v dans V
    d[v] ← +∞
d[x] ← 0
F ← file contenant x
tant que F est non vide
    u ← défiler F
    si u = y
        renvoyer d[u]
    pour tout v dans N(u)
        si d[v] = +∞
            d[v] ← d[u] + 1
            enfiler v dans F
renvoyer +∞
```

Le sommet $x$ constitue la couche 0. Supposons qu’on commence à traiter les sommets de la couche $k$, tous déjà découverts, et que les couches précédentes aient été traitées. Lorsqu’un voisin inédit d’un sommet de cette couche reçoit l’étiquette $k+1$, la route formée en ajoutant l’arête montre que sa distance est au plus $k+1$. Les sommets à distance au plus $k$ sont déjà découverts, donc sa distance vaut exactement $k+1$.

Réciproquement, tout sommet à distance $k+1$ a sur un plus court chemin un prédécesseur dans la couche $k$. Il est donc découvert avant la fin du traitement de cette couche. La file place tous les nouveaux sommets en queue, derrière ceux de la couche en cours. Ce raisonnement par récurrence justifie l’étiquette renvoyée, y compris si $x=y$. Si $y$ est inaccessible, il ne peut être découvert et la file finit par se vider.

Avec $n=|V|$ et $m=|E|$, l’initialisation coûte $O(n)$. Chaque sommet est enfilé au plus une fois et chaque entrée d’une liste d’adjacence est examinée au plus une fois. Une arête apparaît dans deux listes. **Le temps est en $O(n+m)$ et l’espace supplémentaire en $O(n)$.**

> [!METHODE]
> Pour calculer des distances dans un graphe sans poids, prouver les deux sens de l’invariant de couche. Une découverte donne une route de longueur annoncée, et chaque sommet de la prochaine couche possède un prédécesseur dans la couche courante.

## Partie 2 — Multi-points relais, routage et diffusion

On fixe d’abord le sommet $x$ qui choisit ses relais. Soit $U$ l’ensemble des sommets à distance exactement deux de $x$. À chaque voisin $v$ de $x$, on associe sa contribution à cette couverture.

$$
S(v)=N(v)\setminus\bigl(N(x)\cup\{x\}\bigr).
$$

**Rappel de cours.** Une famille d’ensembles couvre $U$ si son union contient chacun de ses éléments. Ici, chaque $S(v)$ est inclus dans $U$. Couvrir $U$ équivaut donc à obtenir exactement cet ensemble pour union. L’énoncé dit **optimal** pour une couverture minimale par inclusion et **optimum** pour une couverture de plus petit cardinal.

### Q2.1

> [!INDICATION]
> Sur la figure, relever les voisins du sommet central, puis dresser la liste des sommets à deux sauts accessibles par chacun d’eux.

> [!INDICATION]
> Chercher les sommets à deux sauts qui ne sont couverts que par un seul candidat. Regarder ce qu’il reste à couvrir une fois ces candidats retenus.

#### Solution

Les candidats sont $x_1,\ldots,x_7$. Pour chacun, on suit ses arêtes et on écarte le sommet central et les candidats eux-mêmes.

| Relais candidat | Sommets couverts dans $U$ |
| --- | --- |
| $x_1$ | $x_8$, $x_9$, $x_{19}$, $x_{20}$, $x_{22}$ |
| $x_2$ | $x_9$, $x_{10}$, $x_{11}$, $x_{23}$, $x_{24}$ |
| $x_3$ | $x_{11}$, $x_{12}$ |
| $x_4$ | $x_{12}$, $x_{13}$ |
| $x_5$ | $x_{14}$, $x_{15}$, $x_{16}$ |
| $x_6$ | $x_{15}$, $x_{16}$, $x_{17}$, $x_{18}$ |
| $x_7$ | $x_{17}$, $x_{18}$, $x_{19}$ |

Le sommet $x_{21}$ n’apparaît pas. Il est accessible en trois sauts, par exemple via $x_1$ et $x_8$. Le tableau suffit pour lire tous les sommets à couvrir.

Les sommets $x_8,x_{10},x_{13},x_{14}$ n’ont chacun qu’un relais possible. Ils imposent respectivement $x_1,x_2,x_4,x_5$. L’union des quatre lignes imposées laisse précisément $x_{17}$ et $x_{18}$ à couvrir. Il faut donc au moins cinq relais. La ligne de $x_6$ couvre les deux, si bien que l’ensemble suivant atteint cette borne.

$$
\boxed{A=\{x_1,x_2,x_4,x_5,x_6\}}
$$

Remplacer $x_6$ par $x_7$ donne également un ensemble optimum.

> [!METHODE]
> Une couverture explicite donne une borne supérieure sur le nombre de relais requis. Les éléments à couverture unique, puis ceux qui restent à couvrir, donnent ici la borne inférieure.

### Q2.2

> [!INDICATION]
> Reprendre l’idée du sommet à deux sauts qui impose un relais. Construire un témoin de ce type pour chaque voisin de $x$.

#### Solution

On prend quatre branches disjointes hors de $x$, de la forme $x,a_i,b_i$ pour $i$ de 1 à 4. Dans chaque branche les arêtes sont $\{x,a_i\}$ et $\{a_i,b_i\}$. Il n’y a aucune autre arête.

L’ensemble des sommets à distance deux est formé des quatre $b_i$. Pour chacun, la seule manière de le couvrir est de choisir $a_i$, son unique voisin. Ainsi **tout ensemble de relais vaut $N(x)$ et possède quatre éléments**. Cette construction fonctionne avec un nombre arbitraire de branches.

### Q2.3

> [!INDICATION]
> Demander à quelle condition une couverture vide suffit. Cette condition porte sur les sommets à deux sauts.

#### Solution

On prend une étoile à quatre feuilles et on choisit son centre pour $x$. Le sommet $x$ a bien quatre voisins. Les seuls sommets atteints en parcourant deux arêtes à partir de $x$ sont les retours au centre.

$$
N(N(x))=\{x\}.
$$

Une fois le centre et ses voisins exclus, il ne reste aucun sommet à couvrir. **L’ensemble vide appartient donc à $\operatorname{MPR}(x)$.**

### Q2.4

> [!INDICATION]
> Pour une recherche exacte, préciser dans quel ordre énumérer les sous-ensembles pour que le premier succès certifie le minimum.

> [!INDICATION]
> Exprimer le coût d’un essai à l’aide des listes $S(v)$, après avoir séparé le calcul du voisinage à deux sauts.

#### Solution

On précalcule $U$ et les listes $S(v)$. On énumère ensuite les combinaisons de voisins par cardinal croissant, en incluant le cardinal zéro.

```text
pour k de 0 à |N(x)|
    pour chaque partie A de N(x) de cardinal k
        couverts ← ensemble vide
        pour tout v dans A
            ajouter tous les sommets de S(v) à couverts
        si |couverts| = |U|
            renvoyer A
```

Le test de cardinal est suffisant, car les sommets ajoutés appartiennent tous à $U$. L’ensemble de tous les voisins couvre $U$, donc la recherche termine. Lorsqu’elle s’arrête, chaque cardinal inférieur a été examiné sans succès. **La solution finale est de cardinal minimum.** En particulier, le premier essai réussit si $U$ est vide.

**Coût du prétraitement.** On repère $x$ et $N(x)$ dans un tableau de marques indexé par les sommets. Un passage sur la liste d’adjacence de chaque voisin de $x$ permet de former les $S(v)$ et de lister chaque élément de $U$ une seule fois. Cela prend un temps en $O(n+\sum_{v\in N(x)}|N(v)|)$.

**Coût de l’énumération.** On note $d=|N(x)|$ et $s=\sum_{v\in N(x)}|S(v)|$. On peut générer les parties d’un cardinal fixé en construisant chaque combinaison à partir des voisins dans l’ordre de leurs indices, avec au plus $O(1+d)$ de travail par combinaison.

Pour tester une partie, on remet à zéro les marques sur $U$, puis on compte les nouvelles marques en parcourant ses listes $S(v)$. Comme $|U|\le s$, cela prend $O(1+d+s)$ par essai, énumération comprise.

$$
\boxed{T=O\left(n+\sum_{v\in N(x)}|N(v)|+2^d(1+d+s)\right)}
$$

On stocke les listes précalculées, les marques et un candidat à la fois, soit $O(n+s)$ d’espace supplémentaire. Une famille à branches comme en Q2.2 force l’énumération jusqu’au dernier cardinal et peut donc nécessiter $2^d$ essais.

### Q2.5

> [!INDICATION]
> Partir d’une couverture certaine. Chercher une décision locale qui conserve la couverture et dont on peut justifier le caractère définitif.

> [!INDICATION]
> Pour tester le retrait d’un relais, compter combien d’autres relais couvrent chaque sommet de sa liste.

#### Solution

On parcourt une fois les voisins de $x$ dans un ordre quelconque. Dans la couverture courante $A$, un sommet ne peut être retiré que si chacun des éléments qu’il couvre est aussi couvert par un autre relais. Le tableau $c$ est initialisé en comptant les couvertures apportées par tous les voisins.

```text
A ← copie de N(x)
pour tout z dans U
    c[z] ← 0
pour tout v dans N(x)
    pour tout z dans S(v)
        c[z] ← c[z] + 1
pour tout v dans N(x)
    si pour tout z dans S(v), c[z] ≥ 2
        retirer v de A
        pour tout z dans S(v)
            c[z] ← c[z] - 1
renvoyer A
```

Au départ, tout compteur sur $U$ est strictement positif. Une suppression fait perdre au plus une unité à chaque compteur concerné, dont la valeur était au moins deux. La couverture est donc préservée. Lorsqu’un voisin est conservé, au moins un sommet qu’il couvre a un compteur égal à un. Puisque les compteurs ne font que décroître et doivent rester positifs, ce sommet reste couvert uniquement par ce voisin. **Chaque voisin de la couverture finale est indispensable dans cette couverture.**

Les listes sont parcourues au plus une fois pour l’initialisation, une fois pour le test et une fois pour la mise à jour. Les retraits se font par des marques indexées. En ajoutant le prétraitement, **le temps est en $O(n+\sum_{v\in N(x)}|N(v)|)$**, donc en $O(n+m)$.

> [!PIEGE]
> L’ordre des retraits peut modifier le cardinal final. Trois candidats de contributions $\{a,b\}$, $\{a\}$ et $\{b\}$ suffisent à l’illustrer. Retirer d’abord le premier oblige à garder les deux suivants, alors que le premier seul couvre $\{a,b\}$.

### Q2.6

> [!INDICATION]
> Fixer la source et raisonner par couches de distance dans $G$. Pour le dernier sommet d’un plus court chemin, examiner les relais que ce sommet a lui-même choisis.

> [!INDICATION]
> Regarder deux arêtes en arrière sur le chemin. Une arête issue d’un choix de relais peut être utilisée dans les deux sens dans $G_M(x)$.

#### Solution

À distance 0, on a le sommet $x$. Pour chaque sommet à distance 1, l’arête vers la source est dans $G_M(x)$ par définition. Prenons un sommet $y$ à distance $k\ge 2$.

Sur un plus court chemin depuis la source jusqu’à $y$, notons $w$ le sommet situé deux arêtes avant l’arrivée. La portion terminale est un plus court chemin de $w$ à $y$. Une arête directe entre eux aurait raccourci le chemin initial.

Comme $w$ est à deux sauts de $y$, il doit être couvert par $M(y)$. Il existe un relais $u\in M(y)$ adjacent à $w$. Par définition, l’arête $\{u,y\}$ est alors présente dans le sous-graphe.

En arrivant à $w$ depuis $x$, puis en prenant l’arête vers $u$, on obtient

$$
d_G(x,u)\le k-1.
$$

Comme $u$ est adjacent à $y$, on a aussi

$$
d_G(x,u)\ge k-1.
$$

Ainsi chaque sommet à distance $k$ possède dans le sous-graphe une arête vers un sommet de la couche $k-1$. Par récurrence, tout sommet accessible est relié à la source. **Si $G$ est connexe, $G_M(x)$ l’est aussi.**

### Q2.7

> [!INDICATION]
> Comparer d’abord les distances par inclusion des arêtes. Reprendre ensuite l’arête construite en Q2.6 et compter les sauts jusqu’à la source.

#### Solution

Chaque chemin de $G_M(x)$ est un chemin de $G$ de même longueur. On en déduit

$$
d_G(x,y)\le d_{G_M(x)}(x,y).
$$

Si $y$ est accessible, la construction précédente donne dans le sous-graphe un chemin qui descend les couches une par une, en partant de $y$ et en s’arrêtant à $x$. La distance à $x$ mesurée dans $G$ décroît d’exactement une unité à chaque arête, d’où

$$
d_{G_M(x)}(x,y)\le d_G(x,y).
$$

Si $y$ est inaccessible dans $G$, il l’est aussi dans le sous-graphe. On a donc dans tous les cas

$$
\boxed{d_{G_M(x)}(x,y)=d_G(x,y)}.
$$

> [!METHODE]
> Pour prouver qu’un sous-graphe préserve une distance à la source, exhiber pour chaque sommet une arête conservée vers la couche précédente. L’inclusion des arêtes fournit l’autre inégalité.

### Q2.8

> [!INDICATION]
> Supposer qu’un sommet reste sans message et le choisir au bord de l’ensemble des sommets déjà informés.

> [!INDICATION]
> Pour exploiter la condition de première réception, chercher un émetteur extrémal dans l’ordre chronologique parmi ceux à deux sauts du sommet visé.

#### Solution

On se place dans le modèle d’émissions du sujet. Chaque émission délivre le message à tous les voisins de son émetteur. Les premières réceptions se lisent donc dans l’ordre de ces émissions. La source connaît le message et l’émet une première fois. Chaque autre sommet peut émettre au plus une fois.

Supposons qu’un sommet reste inatteint à la fin. Un chemin depuis la source vers un tel sommet possède une première arête qui quitte l’ensemble des sommets informés. Prenons le sommet inatteint $y$ à l’extrémité de cette arête et notons $v$ son voisin informé.

Le sommet $v$ ne peut avoir émis, puisque tous ses voisins auraient reçu le message. Il a reçu le message d’un voisin émetteur. Cet émetteur est à distance au plus deux de $y$, et sa distance est réellement deux puisque $y$ n’a rien reçu. Considérons alors le **premier** émetteur $z$ situé à distance deux de $y$.

L’ensemble $M(z)$ contient au moins un voisin $u$ de $y$. Toute émission antérieure qui aurait atteint ce relais proviendrait d’un sommet à distance au plus deux de $y$. Un sommet plus proche aurait déjà informé $y$, et un sommet à distance deux contredirait le choix chronologique de $z$.

Le sommet $u$ reçoit donc le message pour la première fois de $z$. Il est dans $M(z)$, réémet, et informe son voisin $y$. La contradiction prouve que **tous les sommets sont informés**.

> [!PIEGE]
> Un chemin dans $G_M(x)$ peut emprunter une arête dans le sens inverse du choix de relais. De plus, une copie tardive du message peut arriver après la première réception. La preuve de diffusion doit donc établir les deux conditions de réémission.

## Partie 3 — Ensembles dominants

On exploite l’ordre des identifiants pour conserver les témoins d’une suppression le temps de l’effectuer. Dans la question probabiliste, ces mêmes identifiants déterminent combien de sommets peuvent servir de témoins.

**Rappel de cours.** Le graphe induit par un ensemble de sommets retient les arêtes dont les deux extrémités sont dans cet ensemble. La connexité de l’ensemble se vérifie dans ce graphe induit. La définition de domination donnée ici exige un voisin dans l’ensemble dominant pour tout sommet du graphe, même s’il appartient déjà à l’ensemble.

### Q3.1

> [!INDICATION]
> Choisir un ordre de suppression qui garantit la présence des voisins de plus petit identifiant au moment où l’on en a besoin.

> [!INDICATION]
> Examiner séparément une portion de chemin traversant le sommet supprimé et un sommet qui perd l’un de ses voisins.

#### Solution

La condition imprimée $N(x)\in N(Y)$ s’interprète comme l’inclusion suivante.

$$
N(x)\subseteq N(Y).
$$

Chaque voisin de $x$ est alors adjacent à au moins un élément de $Y$, l’ensemble des voisins de $x$ de plus petit identifiant. On marque les sommets à éliminer selon le test dans le graphe initial. Pour la preuve, on supprime ces sommets dans l’ordre décroissant des identifiants. Lors de la suppression de $x$, tous les sommets de $Y$ sont encore présents.

**Connexité.** Prenons un chemin simple entre deux sommets qui restent présents. S’il passe par $x$, le sommet juste avant et celui juste après appartiennent à $N(x)$. Chacun a un voisin dans $Y$. La connexité de cet ensemble fournit un chemin entre ces deux voisins. On remplace ainsi le passage par $x$ par une route qui reste dans le graphe après suppression. On peut retirer les boucles éventuelles de la route pour en faire un chemin simple.

**Domination.** Au départ, dans un graphe connexe d’au moins deux sommets, chaque sommet du graphe a au moins un voisin parmi les sommets présents. Supposons que c’est encore le cas avant la suppression de $x$. Un sommet qui perd son voisin $x$ appartient à $N(x)$ dans le graphe initial et possède donc un voisin dans $Y$. Cela vaut également pour un sommet supprimé lors d’une étape précédente. Ainsi chaque sommet du graphe initial conserve un voisin parmi les sommets présents.

Les deux propriétés se transmettent à chaque suppression. **L’ensemble final $D$ est connexe et dominant selon la définition de l’énoncé.** Dans le graphe simple à un sommet, aucun ensemble ne peut satisfaire cette définition puisque le sommet n’a aucun voisin.

> [!METHODE]
> Lorsque des suppressions dépendent de témoins de rang inférieur, organiser la preuve par rang décroissant. Même un témoin déclaré éliminable reste disponible au moment où il est utilisé.

### Q3.2

> [!INDICATION]
> Pour un sommet d’identifiant $k$, compter les $k$ positions qui peuvent fournir des témoins de son élimination. Formuler une condition d’occupation sur une grille finie.

> [!INDICATION]
> Pour obtenir des probabilités de cellules indépendantes de la position du sommet, paver le rectangle en entier. Le milieu entre le sommet et un voisin donne une cellule où chercher un témoin proche des deux.

> [!INDICATION]
> Écrire la taille moyenne comme une somme de probabilités de survie. Une borne qui décroît géométriquement avec l’identifiant donne une série convergente.

#### Solution

On prend le modèle usuel où les positions sont indépendantes et uniformes dans le rectangle fixé et indépendantes des identifiants. Une numérotation fixée de 0 à $n-1$ convient. La figure 2 suggère d’utiliser une grille. On découpe ici le rectangle en $K\ge 2$ cellules rectangulaires de même aire et de diamètre au plus $\delta=1/8$. Ce découpage existe par subdivisions régulières des deux côtés du rectangle. Ainsi, chaque cellule a la même probabilité $p=1/K$, y compris au bord du terrain.

**Une condition suffisante pour éliminer $x$.** Supposons que toutes les cellules contiennent au moins deux sommets d’identifiant inférieur au sien. On considère les cellules rencontrant le disque de centre $x$ et de rayon $1/2$, et l’on note $W$ l’ensemble des sommets de plus petit identifiant qui s’y trouvent.

Tout point d’une de ces cellules est à distance au plus $1/2+\delta$ de $x$. Comme $1/2+\delta<1$, l’ensemble $W$ est inclus dans l’ensemble $Y$ des voisins de plus petit identifiant.

Un témoin pris dans la cellule de $x$ est à distance au plus $\delta$ de ce sommet. Par l’inégalité triangulaire, le témoin est à distance au plus $1/2+2\delta$ de tout autre sommet de $W$. Cette borne est strictement inférieure à 1. Le graphe induit par $W$ est donc connexe.

Pour un voisin $y$ de $x$, le milieu de $[x,y]$ est dans le rectangle par convexité. Il est à moins de $1/2$ de chacun des deux sommets. Sa cellule contient deux témoins de $W$, si bien qu’on peut en choisir un distinct de $y$.

Ce témoin est à distance au plus $1/2+\delta$ de $y$. Il en résulte que $N(x)\subseteq N(W)$. Tout sommet de $Y$ hors de $W$ est en particulier relié à un témoin. Ainsi $Y$ est connexe et couvre tous les voisins du sommet testé, qui est donc éliminé.

**Une borne sur la survie de chaque identifiant.** Pour le sommet d’identifiant $k$, il y a $k$ sommets de plus petit identifiant. Pour une cellule fixée, leur nombre dans cette cellule suit une loi binomiale de paramètres $k$ et $p$.

En écrivant $q=1-p$, la probabilité que la cellule reçoive zéro ou un de ces sommets vaut $q^k+kpq^{k-1}$, avec un second terme nul pour $k=0$. Si le sommet survit, au moins une cellule est dans ce cas. En notant $P_k$ la probabilité de survie, la majoration de la probabilité d’une union donne

$$
P_k\le K(q^k+kpq^{k-1}).
$$

Les occupations de plusieurs cellules peuvent dépendre les unes des autres. Cette majoration utilise uniquement les probabilités pour chaque cellule.

**Passage à l’espérance.** La taille de $D$ est la somme des indicatrices de survie de tous les sommets. En utilisant la linéarité et la positivité des majorants, on obtient

$$
\mathbb E(|D|)\le K\bigl((1+q+q^2+\cdots)+p(1+2q+3q^2+\cdots)\bigr).
$$

La première somme vaut $1/p$. Pour la seconde, dans le produit de deux séries géométriques de raison $q$, le terme $q^{k-1}$ apparaît $k$ fois. Après multiplication par $p$, la seconde somme vaut donc aussi $1/p$. Finalement

$$
\boxed{\mathbb E(|D|)\le 2K^2}.
$$

**La taille moyenne est bornée indépendamment de $n$.** Elle admet même une limite finie dans ce modèle. Pour le voir, on place les sommets successivement par identifiant croissant dans une même suite de tirages. Pour un sommet déjà placé, l’ensemble de ses voisins d’identifiant inférieur reste fixé. Tout sommet déjà conservé le reste lorsque de nouveaux voisins arrivent. En effet, un échec du test de connexité de cet ensemble persiste, de même qu’un voisin déjà présent et dépourvu de témoin. Ainsi l’effectif conservé est croissant pour ces graphes emboîtés, et son espérance croît vers une limite finie.

**Si le modèle est conditionné à la connexité.** Dès que toutes les cellules sont occupées, on peut joindre les sommets en passant entre cellules qui partagent un côté. La distance entre deux points de cellules voisines de ce type est au plus $2\delta<1$. La probabilité que le graphe soit non connexe est donc au plus $Kq^n$. L’espérance conditionnée à la connexité est majorée par $2K^2/\mathbb P(G\text{ connexe})$. Cette majoration reste bornée quand $n$ augmente. L’espérance perdue en excluant les graphes non connexes est au plus $nKq^n$, qui tend vers zéro. La limite de l’espérance est donc la même après conditionnement.

> [!METHODE]
> Lorsqu’une espérance dépend de la taille d’un ensemble aléatoire, sommer les probabilités d’appartenance élément par élément. Ici, l’identifiant sert à compter les essais disponibles et la somme des bornes est uniforme en $n$.

## Partie 4 — Coloration

**Rappel de cours.** Dans un arbre enraciné, les arêtes relient les sommets à leurs parents ou à leurs fils. Un coloriage est valide si les deux extrémités de chaque arête portent des couleurs distinctes. Un ensemble indépendant est un ensemble de sommets sans arête entre eux. Dans un tour des algorithmes, les couleurs communiquées sont celles du début du tour et les nouvelles couleurs sont calculées à partir de ces valeurs.

### Q4.1

> [!INDICATION]
> Déduire l’absence de cycle à partir du nombre d’arêtes. Utiliser ensuite le chemin simple qui relie la racine au sommet donné.

#### Solution

Dans un graphe connexe à $n$ sommets, on peut partir d’un sommet et ajouter à chaque étape une arête vers un sommet inédit jusqu’à les avoir tous atteints. Il y a donc au moins $n-1$ arêtes. L’arbre de l’énoncé en a exactement $n-1$. Si un cycle existait, retirer l’une de ses arêtes préserverait la connexité et laisserait seulement $n-2$ arêtes. L’arbre est donc acyclique. Cette propriété entraîne l’unicité du chemin simple entre deux sommets, car deux chemins simples différents contiendraient un cycle.

Soit $x$ un sommet autre que la racine et soit $y$ le sommet qui précède $x$ sur le chemin simple depuis la racine. Le chemin jusqu’à $y$ est ce même chemin raccourci d’une arête. Le sommet $y$ est donc plus proche de la racine que $x$.

Inversement, si un voisin $z$ de $x$ est plus proche de la racine, son plus court chemin depuis la racine évite $x$. Passer par ce dernier sommet imposerait au moins une arête supplémentaire après l’avoir atteint.

On peut donc prolonger ce chemin à l’aide de l’arête $\{z,x\}$ et obtenir un chemin simple jusqu’à $x$. Par unicité, il se termine par l’arête déjà trouvée. **Le voisin recherché est unique et c’est le parent de $x$.**

### Q4.2

> [!INDICATION]
> Lire les bits de droite à gauche. Pour éviter de mélanger les tours, garder les anciennes couleurs dans une colonne à part.

> [!INDICATION]
> Faire le premier calcul pour un fils de la racine dont la couleur a la même parité que celle de la racine. Puis recalculer $L$ et relire la condition de la boucle.

#### Solution

On prend les identifiants binaires indiqués sur la figure 3 et on nomme $R$ la racine. Le paramètre initial est $\lceil\log_2 9\rceil$, soit 4. La racine utilise l’indice 0. Pour les autres sommets, on recherche le premier bit différent de celui du parent en partant des unités. Concaténer le bit de valeur $b_v$ à droite de la représentation de $i_v$ revient à calculer

$$
C_v^{\mathrm{nouveau}}=2i_v+b_v.
$$

Par exemple, au premier tour, $B$ porte $\mathtt{1100}$ et son parent porte $\mathtt{1010}$. Le bit d’indice 0 est le même dans les deux couleurs. À l’indice 1, le bit de $B$ vaut 0 et celui de son parent vaut 1. La nouvelle couleur de $B$ vaut donc 2.

Le paramètre $L$ devient 3 après le premier tour et l’algorithme fait encore un tour. Pour $B$, ce deuxième calcul compare $\mathtt{010}$ à $\mathtt{000}$, trouve l’indice 1 et retient le bit 1, d’où la couleur 3.

| Sommet | Parent | Couleur initiale en binaire | Après le tour à $L=4$ | Après le tour supplémentaire |
| --- | --- | --- | ---: | ---: |
| $R$ | — | $\mathtt{1010}$ | 0 | 0 |
| $A$ | $R$ | $\mathtt{1101}$ | 1 | 1 |
| $B$ | $R$ | $\mathtt{1100}$ | 2 | 3 |
| $C$ | $R$ | $\mathtt{1000}$ | 2 | 3 |
| $D$ | $B$ | $\mathtt{0011}$ | 1 | 1 |
| $E$ | $B$ | $\mathtt{0001}$ | 1 | 1 |
| $F$ | $D$ | $\mathtt{0010}$ | 0 | 0 |
| $G$ | $D$ | $\mathtt{0100}$ | 0 | 0 |
| $H$ | $G$ | $\mathtt{0110}$ | 3 | 1 |

On peut contrôler la dernière ligne en comparant d’abord $\mathtt{0110}$ à $\mathtt{0100}$. Le premier bit différent est celui d’indice 1, de valeur 1 chez $H$. Au tour suivant, $H$ porte l’entier 3 et $G$ l’entier 0. Leurs bits d’indice 0 diffèrent déjà, d’où la couleur 1 pour $H$.

### Q4.3

> [!INDICATION]
> Pour une arête parent-fils, supposer que les deux prochaines couleurs coïncident. Lire ce que la concaténation permet de déduire sur les deux indices et sur les deux bits.

#### Solution

Les identifiants initiaux sont distincts et donnent donc un coloriage valide. En supposant le coloriage valide au début d’un tour, un nœud $v$ distinct de la racine trouve forcément un bit où sa couleur diffère de celle de son parent $p$. La racine prend simplement son propre bit d’indice 0, sans attendre de message d’un parent.

Sur l’arête $\{p,v\}$, les nouvelles couleurs s’obtiennent en codant les couples $(i_p,b_p)$ et $(i_v,b_v)$. Le quotient de la division entière par 2 retrouve l’indice, et le reste retrouve le bit. Si les nouvelles couleurs étaient égales, les deux indices vaudraient un même indice $i$ et les deux bits seraient égaux. Or par définition de $i_v$, les anciennes couleurs du père et du fils diffèrent au bit $i$. Ce sont précisément les deux bits que les sommets concatènent à leur indice. L’égalité des nouvelles couleurs est donc impossible.

Cette preuve concerne toute arête et s’applique à chaque tour, ce qui établit par récurrence que **l’algorithme conserve un coloriage valide**.

### Q4.4

> [!INDICATION]
> Compter le nombre de bits nécessaires pour représenter un indice d’une ancienne couleur, puis ajouter le bit concaténé.

> [!INDICATION]
> Comparer la nouvelle longueur à $L$ pour $L$ assez grand. Examiner séparément la gamme des indices au moment du tour supplémentaire.

#### Solution

Le nombre de bits initial est $\lceil\log_2 |V|\rceil$ pour les identifiants de 0 à $|V|-1$. Supposons que chaque ancienne couleur soit représentée sur au plus $L$ bits. En ajoutant si besoin des zéros en tête, on peut comparer toutes les couleurs sur cette longueur.

Un indice $i_v$ appartient à l’intervalle entier de 0 à $L-1$. On a donc besoin d’au plus $\lceil\log_2 L\rceil$ bits pour l’indice, et d’un bit de plus pour la valeur $b_v$. C’est exactement la borne mise à jour dans le pseudo-code.

$$
L'=\lceil\log_2 L\rceil+1
$$

Pour tout entier $L\ge 4$, on a $2^{L-2}\ge L$. C’est une égalité lorsque $L=4$.

La puissance de deux double au rang suivant. Or $L+1$ vaut au plus $2L$. La propriété se transmet donc par récurrence. On en déduit

$$
L'\le L-1.
$$

Le paramètre atteint en un nombre fini de tours une valeur au plus 3. Au tour supplémentaire les indices possibles sont 0, 1 et 2, et chacun est suivi d’un bit valant 0 ou 1. Tout sommet porte donc une couleur dans la palette suivante.

$$
\boxed{C_v\in\{0,1,2,3,4,5\}}.
$$

Les couleurs obtenues forment un **coloriage valide avec au plus six couleurs** par Q4.3. Pour le cas d’un arbre à un seul sommet, on attribue la couleur 0 directement. Le pseudo-code imprimé initialiserait alors $L$ à 0, hors du domaine de son logarithme.

> [!PIEGE]
> Une couleur sur trois bits peut prendre huit valeurs. Le tour supplémentaire permet d’utiliser la borne sur l’indice et de ramener la palette à six valeurs.

### Q4.5

> [!INDICATION]
> Lire les couleurs de départ sur la figure 4. Pour chaque tour, repérer les parents qui portent la couleur à éliminer avant de recopier les autres couleurs.

#### Solution

On garde les noms de positions de Q4.2 et on part des valeurs figurant sur la figure 4. Au tour $c=5$, la racine prend 0. Les deux 5 initiaux se trouvent sur des feuilles, de sorte que tous les autres sommets recopient l’ancienne couleur de leur parent.

Au tour $c=4$, la racine passe de 0 à 1. Le sommet $D$ portait 4 et ses fils $F$ et $G$ portaient 1. Leur grand-parent $B$ portait 3. Chacun de ces deux fils prend donc la plus petite couleur différente de 1 et de 3, soit 0. Les autres descendants recopient les anciennes couleurs de leurs parents.

Au tour $c=3$, la racine repasse à 0. Le sommet $D$ portait 3, et les sommets $B,F,G$ portaient 0 au début de ce tour. Ainsi $F$ et $G$ évitent tous deux la couleur 0 et choisissent 1. Le sommet $E$ portait aussi 3 et est une feuille.

| Sommet | Parent | Figure 4 | Après $c=5$ | Après $c=4$ | Après $c=3$ |
| --- | --- | ---: | ---: | ---: | ---: |
| $R$ | — | 3 | 0 | 1 | 0 |
| $A$ | $R$ | 2 | 3 | 0 | 1 |
| $B$ | $R$ | 4 | 3 | 0 | 1 |
| $C$ | $R$ | 5 | 3 | 0 | 1 |
| $D$ | $B$ | 1 | 4 | 3 | 0 |
| $E$ | $B$ | 2 | 4 | 3 | 0 |
| $F$ | $D$ | 5 | 1 | 0 | 1 |
| $G$ | $D$ | 0 | 1 | 0 | 1 |
| $H$ | $G$ | 3 | 0 | 1 | 0 |

La dernière colonne utilise deux couleurs sur cet arbre. Sur chaque arête, les deux valeurs sont différentes.

### Q4.6

> [!INDICATION]
> Décomposer un tour en un décalage des couleurs le long des arêtes, puis une correction aux endroits où la couleur à éliminer subsiste.

> [!INDICATION]
> Après le décalage, comparer les couleurs de tous les fils d’un même sommet. Vérifier aussi la couleur à éviter lorsque le parent est la racine.

#### Solution

Fixons un tour d’élimination de $c$ et appelons $C_v$ la couleur de départ de $v$. On introduit un coloriage intermédiaire $\widetilde C$. Pour tout sommet $v$ autre que la racine, sa couleur intermédiaire est l’ancienne couleur de son parent.

$$
\widetilde C_v=C_{\operatorname{parent}(v)}
$$

La racine prend la plus petite couleur différente de $C_R$. Cette couleur intermédiaire vaut 0 ou 1. Le décalage donne un coloriage valide. Le long d’une arête entre un fils de la racine et la racine, on compare $C_R$ à une couleur choisie différente. Le long d’une arête de parent $p$ distinct de la racine, les deux couleurs intermédiaires sont $C_p$ et $C_{\operatorname{parent}(p)}$. Elles diffèrent puisque $p$ et son parent étaient voisins dans le coloriage de départ.

Tous les sommets dont la couleur intermédiaire est $c$ constituent donc un ensemble indépendant. La racine, qui porte 0 ou 1, est hors de cet ensemble. Pour un sommet $v$ de cet ensemble, tous ses fils ont pris la même couleur intermédiaire, $C_v$. Le parent de $v$ a pris l’ancienne couleur du grand-parent lorsque celui-ci existe. **Pour un fils de la racine, on remplace la référence au grand-parent par la couleur intermédiaire de la racine.** Celle-ci se calcule à partir de l’ancienne couleur de la racine, que le premier envoi a transmise. Cette règle manquante dans le pseudo-code s’applique si la racine portait $c$ au début du tour.

Il y a ainsi au plus deux couleurs de voisinage à éviter pour $v$. Parmi 0, 1 et 2, au moins une est disponible. On choisit la plus petite admissible. Aucun voisin de $v$ n’est recolorié simultanément à cette étape, puisque les sommets visés sont indépendants. Le coloriage obtenu reste valide et $c$ en disparaît.

Le décalage réutilise des couleurs anciennes ou attribue à la racine une couleur de $\{0,1\}$. Les nouvelles couleurs de la seconde opération appartiennent à $\{0,1,2\}$. Ainsi un tour ne réintroduit aucune couleur déjà éliminée. Après les tours pour 5, 4 et 3, **le coloriage est valide et sa palette est incluse dans $\{0,1,2\}$**.

> [!METHODE]
> L’arbre peut avoir des sommets de degré élevé. Le décalage donne à tous les fils du sommet recolorié une couleur commune, ce qui ramène à deux le nombre de couleurs à éviter dans son voisinage.

## Bilan

- **Parcours en largeur.** Retenir le marquage à l’insertion, l’ordre de la file et la preuve par couches. Pour un sous-graphe, une arête vers la couche précédente à chaque sommet suffit à préserver les distances depuis la source.
- **Couverture et diffusion.** Savoir donner un témoin qui impose un relais. La recherche exhaustive certifie le plus petit cardinal et le retrait glouton certifie la minimalité par inclusion. Pour prouver qu’un message se propage, raisonner sur l’ordre des premières réceptions.
- **Élection.** Organiser les suppressions selon l’ordre qui maintient les témoins disponibles. Dans le modèle aléatoire, l’occupation des cellules fournit une condition déterministe d’élimination. Les probabilités par identifiant se somment ensuite.
- **Coloration distribuée.** Examiner un tour en figeant les anciennes valeurs. L’algorithme 1 sépare les anciennes couleurs adjacentes à l’aide d’un indice et d’un bit. L’algorithme 2 décale les couleurs puis recolore un ensemble indépendant.
