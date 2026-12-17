# ENS MP — Informatique 2007 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve **Graphes et jeux à deux joueurs** dure quatre heures, sans calculatrice. La première partie calcule les distances dans un graphe orienté pondéré. La seconde étudie l’existence de stratégies positionnelles pour trois conditions de gain. Les algorithmes utilisent des tableaux indexés à partir de 1. On note $n$ le nombre de sommets et $m$ le nombre d’arêtes.

## 1 — Chemins optimaux

### Q1.1

#### Solution

Entre deux occurrences d’un même sommet, un chemin contient un cycle de longueur positive. Le supprimer conserve les extrémités et ne peut augmenter le poids, puisque aucun cycle n’a de poids négatif. La longueur décroît strictement à chaque suppression.

Tout chemin de $s$ à $t$ se réduit donc à un chemin sans répétition, de longueur au plus $n-1$. Si $s=t$, il reste le chemin trivial. L’ensemble de ces chemins réduits est fini et non vide par hypothèse. **Le plus petit de leurs poids est le minimum demandé**, même si tous les poids valent $\infty$.

### Q1.2

#### Solution

Dans l’ordre des sommets de la figure 1, la ligne indique le départ. La matrice des poids est

$$
W=\begin{pmatrix}
0&3&\infty&\infty\\
0&0&\infty&2\\
-1&-2&0&-1\\
-3&\infty&1&0
\end{pmatrix}.
$$

En autorisant un arrêt intermédiaire, on minimise sur ses quatre emplacements possibles. La diagonale nulle permet de conserver les trajets plus courts. On obtient

$$
W\ast W=\begin{pmatrix}
0&3&\infty&5\\
-1&0&3&2\\
-4&-2&0&-1\\
-3&-1&1&0
\end{pmatrix}.
$$

Avec une troisième arête, seule la case $(1,3)$ s’améliore, par le trajet $1\to2\to4\to3$ de poids $3+2+1$. Trois arêtes suffisent d’après Q1.1, d’où

$$
\boxed{D^w=\begin{pmatrix}
0&3&6&5\\
-1&0&3&2\\
-4&-2&0&-1\\
-3&-1&1&0
\end{pmatrix}}.
$$

### Q1.3

#### Solution

```text
fonction produit(M, N, n)
    créer P de taille n × n
    pour s de 1 à n
        pour t de 1 à n
            meilleur ← ∞
            pour u de 1 à n
                meilleur ← min(meilleur, M[s][u] + N[u][t])
            P[s][t] ← meilleur
    renvoyer P
```

Après le passage en $u$, la variable `meilleur` contient le minimum sur les indices de 1 à $u$, par récurrence à partir du minimum vide. La fonction calcule donc $M\ast N$.

Les $n^2$ coefficients exigent chacun $n$ mises à jour de coût constant. **Le temps est $\Theta(n^3)$ et le résultat occupe $\Theta(n^2)$ cases.**

### Q1.4

#### Solution

Si le préfixe $\sigma_1$ et le suffixe $\sigma_2$ ont des poids finis, remplacer $\tau$ par un chemin de mêmes extrémités et de poids strictement inférieur diminuerait strictement le poids du chemin entier. L’optimalité de $\sigma$ exclut ce remplacement. **En particulier, tout sous-chemin d’un chemin optimal de poids fini est optimal.**

La condition (2) n’impose pas qu’une arête présente ait un poids fini. Considérons pour seules arêtes $1\to2$ de poids infini, $2\to3$ de poids 1 et les deux arêtes de $2\to4\to3$ de poids nul. Ce graphe est acyclique. Tout chemin de 1 à 3 coûte l’infini, donc $(1,2,3)$ est optimal. Pourtant $(2,3)$ coûte davantage que $(2,4,3)$. **L’assertion sans restriction est fausse.**

### Q1.5

#### Solution

Pour $h$ entier naturel, soit $L_h(s,t)$ le poids minimal d’un chemin de longueur au plus $h$, avec la convention du minimum vide. La matrice $L_0$ vaut 0 sur la diagonale et $\infty$ ailleurs. C’est l’élément neutre du produit min-plus. De plus $L_1=W$.

Pour deux entiers naturels $p,q$, on a

$$
L_{p+q}=L_p\ast L_q.
$$

En effet, tout chemin admissible se coupe après $p$ arêtes, ou à son extrémité s’il est plus court. Le poids des deux morceaux est minoré en utilisant les deux minima pour le sommet de coupe. Réciproquement, chaque somme finie du produit est réalisée en concaténant deux chemins minimaux. Cela couvre aussi l’absence de candidat fini.

Ainsi $L_h$ est la puissance $W^{\ast h}$ pour ce produit. Par Q1.1, ces puissances se stabilisent à la distance dès l’exposant $n-1$. En particulier,

$$
\boxed{D^w=W^{\ast(n-1)}}.
$$

### Q1.6

#### Solution

```text
fonction distances(W, n)
    B ← W
    h ← 1
    tant que h < n - 1
        B ← produit(B, B, n)
        h ← 2 × h
    renvoyer B
```

L’invariant $B=L_h$ résulte de Q1.5 en prenant les deux longueurs égales à $h$. À la sortie, la borne sur la longueur suffit pour tous les couples. Pour $n=1$ ou $n=2$, la matrice initiale convient déjà.

On effectue $O(\log n)$ produits de Q1.3, soit **un temps $O(n^3\log n)$** et un espace de travail $O(n^2)$ en réutilisant les matrices.

### Q1.7

#### Solution

Sans intermédiaire, on ne dispose que du chemin trivial ou d’une arête. Ainsi

$$
\boxed{d_0^w(s,t)=w(s,t)}.
$$

Pour $u$ compris entre 1 et $n$, la récurrence est

$$
\boxed{d_u^w(s,t)=\min\bigl(d_{u-1}^w(s,t),\,d_{u-1}^w(s,u)+d_{u-1}^w(u,t)\bigr)}.
$$

Chaque terme fini du minimum est réalisable, le second par concaténation en $u$. Inversement, la suppression des cycles de Q1.1 préserve la restriction sur les intermédiaires. S’il existe un optimum fini, on le choisit sans répétition. Ou bien $u$ n’est pas intérieur, ou bien il l’est une seule fois et la coupe en ce point fournit deux chemins dont les intermédiaires sont plus petits que $u$. Le minimum affiché ne dépasse donc pas l’optimum. Si aucun chemin admissible n’a de poids fini, les deux termes sont infinis.

### Q1.8

#### Solution

On copie $W$ dans $D$. Pour chaque $u$ de 1 à $n$, on parcourt tous les couples $(s,t)$ et on effectue la mise à jour

$$
D[s][t]\gets\min\bigl(D[s][t],\,D[s][u]+D[u][t]\bigr).
$$

Au début du tour $u$, la matrice représente $d_{u-1}^w$. Le chemin trivial est optimal du pivot à lui-même, donc le coefficient diagonal vaut zéro. La ligne et la colonne de $u$ restent donc inchangées pendant le tour. On applique bien Q1.7 avec les anciennes valeurs et on obtient $d_u^w$.

À la fin, tous les intermédiaires sont admis. **L’algorithme de Floyd-Warshall donne $D^w$ en temps $\Theta(n^3)$ avec $\Theta(n^2)$ cases.**

### Q1.9

#### Solution

Si $s=t$, on renvoie $[s]$. Sinon, on calcule $D^w$ par Q1.8.

Supposons d’abord $d^w(s,t)$ finie. Pour $u\ne v$, une case $W_{u,v}$ finie garantit l’existence de l’arête par (2). Parmi ces arêtes, on retient celles dont les extrémités sont à distance finie de $t$ et qui vérifient

$$
d^w(u,t)=w(u,v)+d^w(v,t).
$$

Un chemin optimal sans répétition de $s$ à $t$ n’utilise que ces arêtes, par optimalité de ses suffixes en Q1.4.

On effectue un parcours en sens inverse depuis $t$. Quand $u$ est découvert pour la première fois via $v$, on pose `suivant[u] ← v`. On renvoie la liste obtenue en suivant ces pointeurs de $s$ à $t$.

L’ordre de découverte décroît strictement à chaque pas, ce qui interdit les boucles. En additionnant les égalités sur ce chemin, il reste le poids $d^w(s,t)$ puisque $d^w(t,t)=0$. Le parcours lit au plus $n$ colonnes de taille $n$. **Le temps total est $O(n^3)$.**

Si la distance est infinie et que les poids de toutes les arêtes sont finis, on renvoie la liste vide. **Si des arêtes de poids infini sont autorisées, les données fournies ne permettent pas toujours de répondre.** Sur deux sommets, l’absence de toute arête et la présence de la seule arête $1\to2$ de poids infini donnent la même matrice. Il faudrait renvoyer respectivement $[\,]$ et $[1,2]$. Si l’adjacence est fournie en plus, un parcours ordinaire suffit dans ce cas. Tout chemin trouvé est optimal, et on renvoie la liste vide en cas d’échec.

### Q1.10

#### Solution

Soit $b_h(v)$ le poids minimal d’un chemin d’au plus $h$ arêtes, d’origine quelconque et d’arrivée $v$. Le nombre de chemins considérés est fini.

On initialise $b_0(v)=0$ pour chaque sommet. Pour $h$ de 0 à $n-1$, on applique la récurrence suivante à l’aide de deux tableaux distincts. L’indice $u$ parcourt tous les sommets.

$$
b_{h+1}(v)=\min_u\bigl(b_h(u)+w(u,v)\bigr).
$$

La diagonale nulle permet de conserver le coût précédent. Les autres termes finis correspondent au choix de la dernière arête. **On signale un cycle négatif si et seulement si $b_n$ diffère de $b_{n-1}$.**

Sans cycle négatif, Q1.1 permet de se limiter à $n-1$ arêtes. Inversement, en cas d’égalité, le tableau commun $b$ est fini grâce aux chemins triviaux. Pour chaque arête de poids fini,

$$
b(v)-b(u)\le w(u,v).
$$

La somme sur un cycle de poids fini donne un poids positif ou nul. Un cycle de poids infini ne peut pas non plus être négatif. Les $n$ tours parcourent chacun $n^2$ couples, soit **un temps $O(n^3)$**.

## 2 — Jeux sur une arène

Une stratégie fixe un successeur à chaque sommet du joueur. Sauf mention contraire, on la complète par un coup légal quelconque là où le choix est indifférent. Une partie compatible laisse libres tous les coups adverses.

### Q2.1.1

#### Solution

Dans la figure 2, les deux carrés 0 et 2 imposent le retour en 1. Le joueur 0 choisit $f_0(1)=2$. Le joueur 1 joue $f_1(0)=1$ et $f_1(2)=1$.

Depuis 1 ou 2, l’alternance entre ces deux sommets évite 0. Depuis 0, la visite interdite a déjà eu lieu à l’instant initial. **Le jeu est positionnel**, avec

$$
\boxed{R_0=\{1,2\}}.
$$

$$
\boxed{R_1=\{0\}}.
$$

### Q2.1.2

#### Solution

Une stratégie du joueur 0 envoie toujours 1 vers le même carré. L’autre carré est donc visité au plus une fois, au départ. Aucune telle stratégie ne gagne.

L’unique stratégie du joueur 1 autorise pourtant, depuis tout départ, une partie où les sorties de 1 alternent entre les deux carrés. Cette partie visite 0 et 2 infiniment souvent et fait perdre le joueur 1. Ainsi, depuis 1, aucun des joueurs ne peut garantir son gain avec une stratégie au sens de l’énoncé. **Le jeu n’est pas positionnel.**

### Q2.2

#### Solution

Si un sommet appartenait aux deux régions, on construirait depuis ce sommet une partie en appliquant à chaque pas la stratégie gagnante du propriétaire courant. Cette partie infinie serait compatible avec les deux stratégies. Elle devrait à la fois appartenir à $\mathcal W$ et ne pas lui appartenir. Ainsi

$$
\boxed{R_0\cap R_1=\varnothing}.
$$

## 2.1 — Jeux d’accessibilité

### Q2.3

#### Solution

Le joueur 0 possède tous les sommets. On note $\delta(s)$ la longueur minimale d’un chemin de $s$ vers $T$. Elle vaut $\infty$ si aucun chemin n’existe. Une partie gagnante contient un préfixe atteignant $T$, donc tout sommet de $X_0$ a une distance finie.

En chaque sommet de distance finie strictement positive, on choisit le premier pas d’un plus court chemin vers $T$. Ce pas diminue la distance d’une unité, car toute amélioration du suffixe raccourcirait le chemin choisi. La même stratégie conduit donc le jeton depuis tout sommet de distance finie jusqu’à $T$, y compris en zéro coup pour les sommets déjà dans $T$. **Elle gagne sur tout $X_0$, qui est exactement l’ensemble des sommets de distance finie à la cible.**

### Q2.4

#### Solution

On remonte les arêtes à partir de toutes les cibles. La pile contient les sommets marqués dont les prédécesseurs restent à examiner.

```text
fonction strategie_matrice(V, n, T)
    créer F et vu de taille n
    P ← pile vide
    pour s de 1 à n
        vu[s] ← faux
        t ← 1
        tant que V[s][t] = 0
            t ← t + 1
        F[s] ← t
    pour t dans T
        vu[t] ← vrai
        empiler(P, t)
    tant que P est non vide
        t ← dépiler(P)
        pour s de 1 à n
            si V[s][t] = 1 et non vu[s]
                vu[s] ← vrai
                F[s] ← t
                empiler(P, s)
    renvoyer F
```

Chaque ligne contient au moins un 1, donc la première boucle définit partout un coup légal. Chaque sommet marqué hors de $T$ pointe vers un sommet marqué plus tôt. En suivant ces choix, on atteint nécessairement $T$. À la fin, tout prédécesseur d’un sommet marqué est marqué. Par récurrence sur la longueur d’un chemin vers $T$, tous les sommets de $X_0$ sont donc couverts.

L’initialisation lit au plus $n^2$ cases. Chaque sommet est empilé au plus une fois, puis sa colonne est lue en temps $O(n)$. **Le temps total est $O(n^2)$.**

### Q2.5

#### Solution

```text
fonction strategie_listes(Succ, n, T)
    créer Pred, F et vu de taille n
    P ← pile vide
    pour s de 1 à n
        Pred[s] ← liste vide
        vu[s] ← faux
        F[s] ← tête(Succ[s])
    pour s de 1 à n
        pour t dans Succ[s]
            ajouter s en tête de Pred[t]
    pour t dans T
        vu[t] ← vrai
        empiler(P, t)
    tant que P est non vide
        t ← dépiler(P)
        pour s dans Pred[t]
            si non vu[s]
                vu[s] ← vrai
                F[s] ← t
                empiler(P, s)
    renvoyer F
```

Chaque liste `Pred[t]` énumère exactement les indices où la colonne de Q2.4 contient un 1. La preuve de correction est donc identique. Chaque arête donne lieu à une insertion puis à au plus une lecture lors du parcours. L’ensemble coûte $O(n+m)$. Chaque sommet ayant un successeur, on a $m\ge n$, soit **un temps $O(m)$**.

### Q2.6.1

#### Solution

Pour tout sommet de $R_0=\operatorname{Attr}(T)$, on appelle rang le premier indice $i$ auquel le sommet appartient à $\operatorname{Attr}_i(T)$. Pour un rang $i$ strictement positif, la règle d’entrée dans l’attracteur donne deux cas.

- En un sommet du joueur 0, on choisit un successeur de rang strictement plus petit.
- En un sommet du joueur 1, tous les successeurs ont un rang strictement plus petit.

Toute partie compatible atteint le rang nul en au plus autant de coups que le rang initial. **Le joueur 0 force ainsi la visite de $T$ depuis tout $R_0$.**

### Q2.6.2

#### Solution

La suite croissante qui définit l’attracteur se stabilise sur l’ensemble fini $S$. Dans son complément $R_1$, un sommet du joueur 0 n’a aucun successeur dans l’attracteur, et un sommet du joueur 1 a au moins un successeur dans $R_1$. Sinon la règle correspondante aurait ajouté ce sommet.

Le joueur 1 choisit toujours un tel successeur dans $R_1$. La partie y reste, donc évite $T$. **Il gagne depuis tout $R_1$. Avec Q2.6.1, cela prouve que le jeu est positionnel.**

### Q2.7

#### Solution

On construit les listes `Pred` de Q2.5. On marque et empile les cibles. Pour chaque sommet du joueur 1, on initialise un compteur au nombre de ses successeurs. Quand on dépile $t$, on examine chaque prédécesseur $s$ encore non marqué.

- Si $s\in S_0$, on fixe le coup $s\to t$, on marque $s$ et on l’empile.
- Si $s\in S_1$, on décrémente son compteur. Quand celui-ci atteint zéro, on marque $s$ et on l’empile.

Pour un sommet encore non marqué du joueur 1, le compteur dénombre, après chaque traitement, les successeurs qui n’ont pas encore été dépilés. Chaque marquage est donc justifié par les règles de l’attracteur. À l’arrêt, l’ensemble marqué contient $T$ et est stable par ces règles. Il contient ainsi chaque $\operatorname{Attr}_i(T)$ et coïncide avec l’attracteur.

Hors de $T$, tout coup prescrit au joueur 0 et tout coup possible du joueur 1 dans la région marquée ramènent à un sommet marqué plus tôt. **La stratégie gagne depuis l’attracteur en imposant la visite de $T$.** La construction prend **$O(m)$ opérations**, chaque arête étant traitée un nombre borné de fois et chaque sommet au plus une fois dans la pile.

### Q2.8

#### Solution

Il y a $2ab$ sommets. La dernière coordonnée $z$ désigne le propriétaire, ce qui donne bien une partition. Si $x\ne y$, on peut retrancher une fois la plus petite coordonnée de la plus grande. Toute soustraction autorisée maintient les deux coordonnées dans leurs bornes et échange les joueurs. Sur la diagonale, pour $x$ compris entre 1 et $\min(a,b)$, la seule arête est la boucle sur $(x,x,z)$.

On dispose donc d’une arène et la condition donnée définit un ensemble de parties infinies. Avant la diagonale, la somme $x+y$ décroît strictement. Toute partie atteint donc un sommet diagonal et y reste. **Le joueur 0 gagne exactement si la boucle finale a $z=1$**, car les visites à $S_0$ sont alors en nombre fini.

### Q2.8.1

#### Solution

Notons $r$ le quotient de la plus grande coordonnée par la plus petite et $\varphi=(1+\sqrt5)/2$. On a

$$
\gamma(x,y)=\left\lfloor r-\frac1r\right\rfloor.
$$

Pour $r\ge1$, le plancher s’annule exactement lorsque $r^2-r-1<0$, donc lorsque $r<\varphi$. Ici $r$ est rationnel, donc distinct de $\varphi$.

Si $\gamma$ est non nul, on a $r>\varphi$. On retranche de la grande coordonnée $k$ fois la petite en prenant

$$
\boxed{k=\left\lfloor r-\frac1\varphi\right\rfloor}.
$$

Cet entier est au moins 1 puisque $\varphi=1+1/\varphi$. Le nombre dont on prend le plancher est irrationnel. Ainsi $r-k$ est strictement compris entre $1/\varphi$ et $\varphi$.

La coordonnée obtenue est positive. Rapportée à la petite coordonnée initiale, elle donne $r-k$, dont l’inverse est également inférieur à $\varphi$. **Le coup est légal et le nouveau $\gamma$ est nul.**

### Q2.8.2

#### Solution

Sur la diagonale, la boucle conserve $z$, donc aucun successeur n’est de la forme demandée. Hors diagonale, si $\gamma=0$, le rapport $r$ est strictement compris entre 1 et $\varphi$, donc inférieur à 2. Seule la soustraction d’une fois la petite coordonnée est possible.

Le reste rapporté à la petite coordonnée vaut $r-1$, strictement inférieur à $1/\varphi$. Le nouveau rapport ordonné est donc $1/(r-1)$, strictement supérieur à $\varphi$. **Tout successeur qui change le joueur a un $\gamma$ non nul.**

### Q2.8.3

#### Solution

Soit $Y$ l’ensemble des positions où le joueur 0 a la main avec $\gamma$ non nul, ou le joueur 1 a la main avec $\gamma$ nul.

En chaque sommet de $Y$ appartenant au joueur 0, celui-ci applique Q2.8.1 et donne la main au joueur 1 avec $\gamma$ nul. En chaque sommet de $Y$ appartenant au joueur 1, toute soustraction rend la main au joueur 0 avec $\gamma$ non nul par Q2.8.2, et la boucle éventuelle reste dans la région. La partie finit donc sur la diagonale de cette région, où $z=1$.

Hors de $Y$, c’est le joueur 1 qui applique Q2.8.1. Chaque soustraction du joueur 0 lui rend la main avec $\gamma$ non nul. On reste hors de $Y$ jusqu’à une boucle de propriétaire 0, qui fait gagner le joueur 1. **La région gagnante du joueur 0 est donc exactement $Y$.**

## 2.2 — Jeux d’accessibilité répétée

### Q2.9

#### Solution

Ici le joueur 0 possède tous les sommets. **Un départ est gagnant exactement lorsqu’il permet d’atteindre une cible située sur un cycle non trivial.**

En effet, une partie gagnante visite infiniment souvent un même sommet $t$ de $T$, par finitude. Deux de ses visites délimitent un cycle de longueur positive. Réciproquement, choisissons un cycle de longueur positive minimale passant par $t$. Il est simple, car on pourrait sinon le raccourcir en conservant un retour à $t$. Depuis le départ considéré, on prend un plus court chemin vers l’ensemble des sommets de ce cycle. Il est sans répétition et ne rencontre le cycle qu’à son extrémité. On peut ainsi fixer sans conflit les coups qui suivent le chemin puis répètent le cycle.

Avec les poids imposés, la finitude de la distance caractérise l’existence d’un chemin. Pour chaque $t\in T$, on balaie la ligne de $t$ dans $V_G$. On cherche un successeur réel $u$ tel que $D^w_{u,t}$ soit fini. Ce test impose un premier pas et accepte aussi une boucle réelle.

S’il réussit, on ajoute au résultat tous les $s$ pour lesquels $D^w_{s,t}$ est fini.

On utilise un tableau de marques pour réaliser l’union, puis on énumère les marqués. **Le coût est $O(n\lvert T\rvert)$ pour une cible non vide.** Si $T$ est vide, on renvoie aussitôt la liste vide.

### Q2.10

#### Solution

On renvoie immédiatement la liste vide si $T$ est vide. Sinon, on construit une fois les listes de prédécesseurs. Pour chaque cible $t$, un parcours sur ces listes, initialisé en ce sommet, marque l’ensemble $P_t$ des sommets qui peuvent l’atteindre, cible comprise.

Si la liste `Succ[t]` contient un élément de $P_t$, on ajoute $P_t$ au résultat. Ce test reconnaît précisément le premier pas d’un retour non trivial à $t$. La correction suit de Q2.9.

L’inversion coûte $O(n+m)$. Pour chaque cible, la remise à zéro des marques de parcours, le parcours, le test et l’union coûtent ensemble $O(n+m)$. Puisque $m\ge n$, **le temps est $O(m\lvert T\rvert)$ pour $T$ non vide.**

### Q2.11.1

#### Solution

Notons $P(Y)$ l’ensemble des sommets du joueur 0 ayant au moins un successeur dans $Y$, réuni avec les sommets du joueur 1 dont tous les successeurs sont dans $Y$. On a, pour chaque indice $i$,

$$
X\cup\operatorname{Attr}_i^+(X)=\operatorname{Attr}_i(X).
$$

Les deux membres valent $X$ à l’indice nul. Sous l’hypothèse d’égalité à l’indice $i$, ils s’accroissent par union avec le même ensemble $P(\operatorname{Attr}_i(X))$.

Tout sommet de l’attracteur positif entre donc par un test de prédécesseur dans un niveau de l’attracteur ordinaire. Comme $P$ est croissant pour l’inclusion, il appartient à $P(\operatorname{Attr}(X))$. Inversement, l’attracteur ordinaire se stabilise à un rang fini. Au tour suivant, la construction positive incorpore tout $P(\operatorname{Attr}(X))$. Ainsi

$$
\boxed{\operatorname{Attr}^+(X)=P\bigl(\operatorname{Attr}(X)\bigr)}.
$$

Sur $S_0$, cette égalité garantit **au moins un successeur dans $\operatorname{Attr}(X)$** pour chaque sommet de l’attracteur positif.

### Q2.11.2

#### Solution

Pour un sommet du joueur 1, le test d’appartenance à $P(Y)$ porte sur toutes les sorties. En appliquant Q2.11.1 avec $Y=\operatorname{Attr}(X)$ dans ce test, on obtient que **tout sommet de $\operatorname{Attr}^+(X)\cap S_1$ a tous ses successeurs dans $\operatorname{Attr}(X)$.**

### Q2.12

#### Solution

Dans cette section, on omet l’argument $T$ des ensembles $W_i$ et de leur intersection $W$. La suite part de $W_0=T$ et vérifie

$$
W_{i+1}=T\cap\operatorname{Attr}^+(W_i).
$$

L’application qui à $X$ associe $T\cap\operatorname{Attr}^+(X)$ est croissante pour l’inclusion, par récurrence sur les niveaux de l’attracteur positif.

Comme $W_1\subseteq W_0$, les $W_i$ décroissent. Sur l’ensemble fini $S$, ils se stabilisent, donc

$$
W=T\cap\operatorname{Attr}^+(W).
$$

Sur $\operatorname{Attr}(W)\setminus W$, le joueur 0 applique la stratégie de rang décroissant de Q2.6.1 vers $W$. Sur ses sommets de $W$, il choisit un successeur dans $\operatorname{Attr}(W)$, possible par Q2.11.1. Sur les sommets adverses de $W$, toutes les sorties y conduisent par Q2.11.2.

Toute partie compatible avec cette stratégie et issue de l’attracteur atteint donc $W$. Après chaque visite, elle effectue un coup dans l’attracteur puis rejoint de nouveau $W$ en temps fini. Les instants de visite ainsi obtenus croissent strictement. **Le joueur 0 force une infinité de visites à $T$.**

### Q2.13

#### Solution

Posons $B_i=S\setminus\operatorname{Attr}(W_i)$. Ces ensembles croissent et se stabilisent sur $B=S\setminus\operatorname{Attr}(W)$. Pour chaque sommet de $B$, on appelle rang son premier indice d’entrée dans cette suite.

Soit $s$ de rang $i=r(s)$.

- Si $s\notin T$, on reste dans $B_i$ selon Q2.6.2. Tous les coups du joueur 0 y conduisent et le joueur 1, s’il a la main, y choisit un successeur.
- Si $s\in T$, alors $i\ge1$ car $W_0=T$. Le sommet est hors de $W_i$ puisqu’il est hors de son attracteur. La définition de $W_i$ entraîne qu’il est hors de $\operatorname{Attr}^+(W_{i-1})$.

  Dans ce second cas, l’égalité de Q2.11.1 le place hors de $P(\operatorname{Attr}(W_{i-1}))$. Tous les coups du joueur 0 conduisent alors dans $B_{i-1}$ et le joueur 1, s’il a la main, y choisit un successeur.

La stratégie ainsi définie sur les sommets du joueur 1 ne dépend que du sommet courant. Le rang reste dans les entiers naturels, ne croît jamais et décroît strictement au départ de chaque cible. **Il y a au plus $r(s_{\mathrm{init}})$ visites à $T$. Le joueur 1 gagne depuis $B$.**

## 2.3 — Jeux de parité

Comme l’arène est finie, la limite supérieure des couleurs est la plus grande couleur vue infiniment souvent. Ajouter ou supprimer un préfixe fini ne change donc pas le gagnant.

### Q2.14

#### Solution

On nomme les sommets de gauche à droite, d’abord en haut, puis en bas. Le tableau donne les couleurs et les sorties lues sur le dessin. La dernière colonne fixe le coup du propriétaire dans la stratégie proposée pour ce joueur.

```text
Sommet  Couleur  Joueur  Sorties   Choix
  a        8       0     b, d, f     d
  b        3       1     a, c        c
  c        2       0     b, f, g     b
  d        5       1     e           e
  e        2       0     a, d, f     a
  f        1       1     g           g
  g        3       1     c, f        f
```

**Le joueur 0 gagne exactement depuis $\{a,d,e\}$.** Ses choix imposent le cycle $a\to d\to e\to a$ à une rotation près, car la sortie de $d$ est forcée. Le maximum récurrent est 8.

**Le joueur 1 gagne exactement depuis $\{b,c,f,g\}$.** Avec ses choix du tableau, la partie reste sur $b\leftrightarrow c$ ou finit par alterner sur $f\leftrightarrow g$, quels que soient les coups en $c$. Les deux cycles ont pour maximum 3. Les régions couvrent le graphe et aucun gain adverse n’y est possible par Q2.2.

### Q2.15

#### Solution

Pour chaque sommet $v$ de la réunion des $F_i$, on note $j(v)$ le plus petit indice d’un ensemble qui le contient. On définit une stratégie du joueur 0 sur cette réunion par

$$
\boxed{f(v)=f_{j(v)}(v)}.
$$

Partons de $s_i$. Le premier sommet du joueur 0, s’il existe, est dans $F_i$ puisque le préfixe avant ce sommet ne contient aucun choix de 0 et peut être prolongé en une $f_i$-partie.

Supposons que le sommet courant ait pour indice $j$. Il existe donc un préfixe témoin depuis $s_j$ jusqu’à ce sommet compatible avec $f_j$. On peut le prolonger par le coup choisi en ce sommet, puis par les coups adverses jusqu’au prochain sommet du joueur 0. Ce sommet, s’il existe, est donc dans $F_j$. Les indices rencontrés ne croissent pas.

Pour une infinité de visites à $S_0$, l’indice finit par être constant. À partir de cette stabilisation, on raccorde le suffixe au préfixe témoin correspondant. On obtient une $f_j$-partie gagnante depuis $s_j$. Pour un nombre fini non nul de visites, on fait le même raccord à la dernière visite. En l’absence de visite, la partie est déjà compatible avec $f_i$.

La parité est insensible au préfixe remplacé. **La stratégie $f$ gagne donc depuis tout $X_0$.** La construction vaut aussi pour le joueur 1.

### Q2.16

#### Solution

Si $k=0$, toute couleur est nulle. Le maximum récurrent est pair pour chaque partie. **On prend $R_0=S$ et $R_1=\varnothing$**, avec des stratégies légales quelconques.

### Q2.17

#### Solution

Par Q2.15, le joueur 1 possède une stratégie $g$ gagnante depuis tout $U_1$. Toute partie compatible issue de $U_1$ reste dans $U_1$. En effet, tout prolongement compatible depuis un sommet atteint peut être précédé du préfixe qui y mène. L’invariance par préfixe montre donc que $g$ gagne aussi depuis ce sommet.

En un sommet de $S_1\cap U_0$, aucun successeur ne peut appartenir à $U_1$. Sinon, le joueur 1 y jouerait puis suivrait $g$ sur $U_1$, ce qui lui donnerait une stratégie gagnante depuis ce sommet.

En un sommet de $S_0\cap U_0$, au moins un successeur appartient à $U_0$. Dans le cas contraire, $g$ assurerait le gain de 1 quel que soit le premier coup.

Tout sommet de $U_0$ possède donc un successeur dans $U_0$. Les deux classes de propriétaires restreintes le partitionnent. **Si $U_0$ est non vide, $H$ muni de cette partition est une arène.**

### Q2.18

#### Solution

Si $U_0$ est vide, toute stratégie convient. Sinon, le joueur 1 ne gagne depuis aucun sommet dans $H$. En effet, une stratégie qui y gagnerait se prolongerait à $G$ en jouant $g$ sur $U_1$.

Une partie restant dans $H$ serait gagnée par hypothèse. Une partie qui en sort serait gagnée à partir de son entrée dans $U_1$, donc gagnée tout entière. Ce serait contraire à la définition de $U_0$.

Soit $C$ l’ensemble des sommets de $H$ de couleur $k$. Si $C$ est vide, l’hypothèse d’induction donne la positionnalité dans $H$. Le joueur 0 y gagne alors partout. Cette stratégie reste valable sur cette région dans l’arène initiale, car le joueur 1 ne peut en sortir par Q2.17.

Sinon, calculons dans $H$ l’attracteur $L$ de $C$ pour le joueur 0. Posons $B=U_0\setminus L$. Si $B$ est non vide, il induit une arène.

En effet, dans $H$, toutes les sorties des sommets de $B$ appartenant à 0 restent dans $B$. Le joueur 1 dispose d’au moins une telle sortie en chacun de ses sommets de $B$, par Q2.6.2.

Lorsque $B$ est non vide, une stratégie gagnante de 1 dans cette sous-arène lui permettrait donc de gagner dans $H$ depuis le même sommet en maintenant la partie dans $B$. C’est impossible. Les couleurs de $B$ étant strictement inférieures à $k$, l’induction fournit une stratégie de 0 gagnante sur tout $B$ dans cette sous-arène.

Le joueur 0 joue sur ses sommets selon les trois règles suivantes.

- Dans $B$, s’il est non vide, il suit la stratégie obtenue par induction.
- Dans $L\setminus C$, il fait décroître le rang d’attraction vers $C$.
- Dans $C$, il choisit un successeur quelconque dans $H$.

On complète les choix hors de $H$ arbitrairement. Depuis $U_0$, la partie reste dans $H$. Si $C$ revient infiniment souvent, le maximum récurrent est $k$, pair.

Sinon, après la dernière visite éventuelle à $C$, on ne peut plus passer dans $L\setminus C$, car cela imposerait un retour à $C$. Le suffixe reste donc dans $B$ et gagne par induction. **Le joueur 0 gagne depuis tout $U_0$ dans $G$.**

### Q2.19

#### Solution

On conclut l’induction forte sur $k$ commencée en Q2.16. Pour $k$ pair, on réunit la stratégie uniforme de 1 sur $U_1$ et celle de 0 sur son complément donnée par Q2.18.

Pour $k$ impair, on part de la région où 0 a une stratégie gagnante, rendue uniforme par Q2.15. Sur son complément, on reprend la preuve de Q2.17 en échangeant les rôles des deux joueurs. On y calcule ensuite l’attracteur de la couleur $k$ pour le joueur 1. Hors de cet attracteur, l’induction donne le gain de 1, car une victoire de 0 s’étendrait à l’arène initiale. En cas de visites infinies à la couleur maximale, sa parité impaire assure le gain de 1. Les mêmes deux cas qu’en Q2.18 donnent ainsi une stratégie uniforme sur le complément.

Les deux régions couvrent donc toujours $S$. **Tout jeu de parité est positionnel.**

### Q2.20

#### Solution

Pour chaque joueur $\ell$, on énumère ses stratégies $f$. Dans le graphe $G_f$, on garde le seul coup prescrit aux sommets de $\ell$ et toutes les arêtes aux sommets adverses.

Soit $v$ un sommet de couleur $p$ de parité défavorable à $\ell$. On le marque si l’on peut y revenir en au moins un coup dans le sous-graphe de $G_f$ induit par les couleurs au plus $p$. On répète ce test pour chacun de ces sommets.

Comme en Q2.10, on utilise un parcours inverse depuis $v$ et un test sur ses successeurs. On effectue ensuite un parcours inverse depuis tous les sommets marqués dans **tout** $G_f$.

Les départs atteints par ce dernier parcours permettent de rejoindre puis de répéter un cycle dont le maximum est défavorable. Réciproquement, dans une partie perdante compatible, soit $p$ la plus grande couleur récurrente. Après la dernière apparition éventuelle d’une couleur supérieure, un même sommet de couleur $p$ revient infiniment souvent. Deux visites donnent le retour testé. Le complément des départs atteints est donc exactement l’ensemble $Y_f$ depuis lequel $f$ garantit le gain.

Pour chaque joueur, on renvoie **une stratégie maximisant le cardinal de $Y_f$ et la région $R_\ell=Y_f$ correspondante**. Par Q2.19, une des stratégies énumérées couvre toute la région gagnante du joueur. Par Q2.2, aucune ne gagne ailleurs. Le maximum fournit donc la région complète et les deux régions couvrent $S$.

Chaque évaluation demande $O(n(n+m))$ opérations. On énumère les choix au moyen des listes de successeurs, à raison de $O(n)$ opérations au plus par stratégie produite.

Le nombre de stratégies par joueur est majoré par $n^{\lvert S_\ell\rvert}$, et il y a au plus $n^2$ arêtes. Le coût total est majoré par $O(n^{n+3})$, donc satisfait la borne

$$
\boxed{2^{O(n\log n)}}.
$$

## Bilan

Les puissances min-plus bornent le nombre d’arêtes, tandis que Floyd-Warshall borne les sommets intermédiaires autorisés. Ces deux calculs donnent les mêmes distances. Dans une arène, le rang d’attraction assure une première visite. L’itération de l’attracteur positif avec intersection par la cible détermine les sommets de celle-ci où l’on peut imposer des retours successifs. Enfin, l’invariance de la parité par préfixe fini permet de réunir les stratégies locales et de raisonner par induction sur la couleur maximale.
