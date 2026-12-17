# ENS PC — Informatique 2007 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Le sujet **Graphes et jeux à deux joueurs** a été proposé en quatre heures, sans calculatrice, au groupe I de PC des ENS de Paris et Lyon. Une première série de questions étudie le coût d’un chemin entre deux sommets. La suite change le problème en donnant à un adversaire le contrôle de certains déplacements du jeton.

| Partie | Travail demandé | Outils à mobiliser |
|---|---|---|
| 1. Chemins optimaux | Calculer toutes les distances, extraire un chemin, détecter un cycle négatif | Récurrence, produit min-plus, programmation dynamique |
| 2. Jeux sur une arène | Distinguer les coups possibles d’une stratégie gagnante | Quantificateurs, parties infinies |
| 2.1. Jeux d’accessibilité | Forcer une première visite, puis analyser un jeu de soustractions | Parcours inverse, attracteur, rang |
| 2.2. Jeux d’accessibilité répétée | Garantir une infinité de visites | Cycles, suites décroissantes d’ensembles |
| 2.3. Jeux de parité | Construire des stratégies communes à toute une région | Limite supérieure, sous-arènes, récurrence |

**Organisation des quatre heures.** On peut consacrer 70 minutes aux chemins, 65 minutes à l’entrée dans les jeux et à l’accessibilité, 40 minutes aux visites répétées et 55 minutes à la parité. Il reste dix minutes pour vérifier les indices et les coûts. Q1.3, Q2.1.1, Q2.2 et Q2.16 se traitent directement à partir des définitions. Les deux dernières sections sont largement indépendantes. Si Q2.13 résiste, la figure de Q2.14 offre un nouveau point de départ.

**Conventions de calcul.** Les tableaux commencent à 1. Un minimum sur l’ensemble vide vaut $\infty$. Ajouter $\infty$ à un entier ou à $\infty$ donne $\infty$. Le pseudo-code compte chaque comparaison, opération arithmétique, accès à un tableau ou ajout en tête de liste pour une opération élémentaire. Une file permet d’extraire les éléments dans l’ordre de leur insertion, en temps constant par opération.

## 1 — Chemins optimaux

On cherche un minimum de poids sur des chemins dont la longueur n’est pas bornée a priori. On va d’abord obtenir une borne, puis comparer deux façons de limiter les chemins considérés à chaque étape du calcul.

**Rappel de cours.** La longueur d’un chemin fini compte ses arêtes. Son poids est la somme de leurs poids. Une arête de poids négatif peut améliorer un trajet. Jusqu’à Q1.9 incluse, l’hypothèse utile est que tout cycle a un poids positif ou nul.

### Q1.1
> [!INDICATION]
> Suivre un chemin sur lequel un même sommet apparaît deux fois. Que peut-on retirer en conservant le départ et l’arrivée ?

> [!INDICATION]
> Chercher une famille finie de chemins dont l’un des éléments est au moins aussi bon que n’importe quel chemin donné.

#### Solution

Soit un chemin de $s$ à $t$. Si les sommets aux indices $i$ et $j$, avec $i<j$, coïncident, le trajet entre ces indices est un cycle. On garde le sommet d’indice $i$ et on reprend le trajet juste après l’indice $j$. Si $j$ est l’indice final, le trajet s’arrête au sommet conservé.

On a ainsi supprimé au moins une arête. Comme le cycle était de poids positif ou nul, le trajet raccourci ne coûte pas plus cher. Cette comparaison reste vraie avec un poids infini, car on compare le poids conservé à ce même poids augmenté de celui du cycle.

En répétant cette opération, la longueur, entière et positive ou nulle, décroît strictement. On finit par obtenir un chemin sans répétition. Il comporte au plus $n$ sommets, donc au plus $n-1$ arêtes. Quand $s=t$, le chemin trivial suffit.

L’ensemble des chemins sans répétition de $s$ à $t$ est fini et il est non vide par hypothèse et par réduction. Son poids minimal est réalisé. Il minore le poids de chaque chemin initial puisque chacun se réduit à l’un des chemins de cette famille. **Le minimum demandé est donc bien défini**, même si tous les poids valent $\infty$.

> [!PIEGE]
> Un cycle de poids nul peut se parcourir autant de fois que l’on veut sans surcoût. La borne de longueur vaut pour un optimum bien choisi. Certains autres chemins optimaux peuvent être arbitrairement longs.

### Q1.2
> [!INDICATION]
> Lire la flèche de chaque arête avant son poids. Sur la diagonale de la matrice, tenir compte du chemin sans déplacement.

> [!INDICATION]
> Partir des trajets directs, puis autoriser une arête supplémentaire à chaque étape. Utiliser Q1.1 pour décider quand s’arrêter.

#### Solution

Les lignes désignent les départs et les colonnes les arrivées. Sur la figure 1, les deux diagonales vont de 3 vers 1 et de 2 vers 4. Dans le bas du dessin, le poids 1 correspond au sens de 4 vers 3. Avec les chemins triviaux, on lit

$$
W=\begin{pmatrix}
0&3&\infty&\infty\\
0&0&\infty&2\\
-1&-2&0&-1\\
-3&\infty&1&0
\end{pmatrix}.
$$

Soit $B_p$ la matrice des meilleurs poids avec au plus $p$ arêtes. On commence par $B_1=W$. Pour passer d’une étape à la suivante, on essaie chaque dernier pas $u\to t$. Le choix $u=t$ conserve le trajet déjà trouvé sans ajouter d’arête. Ainsi

$$
B_{p+1}(s,t)=\min_u\bigl(B_p(s,u)+W_{u,t}\bigr).
$$

Calculons par exemple le coefficient de ligne 3 et de colonne 1. Les quatre choix de $u$ donnent

$$
B_2(3,1)=\min(-1+0,-2+0,0-1,-1-3).
$$

Le dernier choix, soit $3\to4\to1$, donne $-4$. Pour aller de 1 à 3 en deux arêtes, il faudrait passer par 2, qui n’a aucune arête vers 3. On trouve

$$
B_2=\begin{pmatrix}
0&3&\infty&5\\
-1&0&3&2\\
-4&-2&0&-1\\
-3&-1&1&0
\end{pmatrix}.
$$

Au passage suivant, la seule amélioration concerne justement 1 et 3. Le chemin $1\to2\to4\to3$ coûte $3+2+1$, soit 6. Quatre sommets permettent de s’arrêter à trois arêtes par Q1.1. On conclut

$$
\boxed{D^w=\begin{pmatrix}
0&3&6&5\\
-1&0&3&2\\
-4&-2&0&-1\\
-3&-1&1&0
\end{pmatrix}}.
$$

> [!METHODE]
> Pour contrôler une ligne de départ $s$, vérifier qu’ajouter une arête à un trajet déjà calculé ne permet plus d’abaisser un coefficient. Pour chaque arête $u\to t$, on doit avoir $D^w_{s,t}\le D^w_{s,u}+w(u,t)$.

### Q1.3
> [!INDICATION]
> Fixer les deux indices de la case à remplir. Quelle valeur initiale convient pour accumuler un minimum, y compris si tous les candidats sont infinis ?

#### Solution

Pour $s$ et $t$ fixés, le produit min-plus teste les passages par chacun des sommets $u$. On additionne le coût de la première partie au coût de la seconde, puis on retient le meilleur choix.

```text
fonction Produit(M, N, n)
    créer P de taille n × n
    pour s de 1 à n
        pour t de 1 à n
            v ← ∞
            pour u de 1 à n
                v ← min(v, M[s][u] + N[u][t])
            P[s][t] ← v
    renvoyer P
```

Au début de la boucle intérieure, aucun candidat n’a été lu. Le minimum vide est bien $\infty$. Si après $u-1$ tours la variable $v$ vaut le minimum des candidats déjà examinés, le tour suivant l’actualise avec le candidat d’indice $u$. À la sortie, on a donc

$$
P_{s,t}=\min_u(M_{s,u}+N_{u,t}).
$$

On effectue une addition et une comparaison par triplet d’indices, en plus des accès de coût constant. Le temps est **$O(n^3)$**. La matrice de sortie occupe $O(n^2)$ cases et les variables de boucle demandent un espace constant.

### Q1.4
> [!INDICATION]
> Si le tronçon central pouvait être amélioré, essayer de le remplacer en gardant les deux autres tronçons.

> [!INDICATION]
> Relire les conditions (1) et (2) de l’énoncé. Vérifier dans quels cas une inégalité stricte le reste après addition d’un même poids.

#### Solution

Supposons d’abord le poids de $\sigma$ fini. Les poids des trois morceaux sont alors finis. Si $\tau$ n’était pas optimal, il existerait un chemin $\tau'$ de mêmes extrémités de poids strictement inférieur. Les raccords sont permis et on aurait

$$
w(\sigma_1\circ\tau'\circ\sigma_2)<w(\sigma_1\circ\tau\circ\sigma_2).
$$

Cela contredit l’optimalité du chemin de départ. **Tout tronçon d’un chemin optimal de poids fini est optimal entre ses extrémités.** En particulier, la propriété demandée est exacte si toutes les arêtes ont un poids entier.

La condition (2) impose le poids infini aux couples de sommets distincts sans arête. Elle laisse possible une arête de poids infini. Dans ce cas, le remplacement peut ne rien changer au poids total. Prenons le graphe acyclique suivant, sans autre arête.

| Arête | $1\to2$ | $2\to3$ | $2\to4$ | $4\to3$ |
|---|---|---|---|---|
| Poids | $\infty$ | 2 | 0 | 0 |

Tout chemin de 1 à 3 commence par l’arête de poids infini. Le chemin $(1,2,3)$ est optimal, mais son tronçon $(2,3)$ coûte 2 alors que $(2,4,3)$ coûte 0. **Sous les seules conditions écrites, ce graphe fournit un contre-exemple.**

> [!PIEGE]
> L’addition conserve une inégalité large dans $\mathbb Z\cup\{\infty\}$. Pour conserver une inégalité stricte, la finitude du terme ajouté est essentielle.

### Q1.5
> [!INDICATION]
> Interpréter une case du produit min-plus de deux matrices de poids comme un choix de point de raccordement.

> [!INDICATION]
> Examiner ce que permet la diagonale nulle lorsqu’un chemin atteint sa destination avant la limite de longueur.

#### Solution

**Rappel de cours.** Dans le produit min-plus, le coût d’une concaténation s’obtient par addition et le choix entre plusieurs chemins par minimum. Le neutre a des zéros sur la diagonale et des $\infty$ ailleurs. En effet, chaque minimum dans un produit par cette matrice n’a qu’un seul indice susceptible d’apporter une valeur finie.

Notons ce neutre $W^{*0}$ et définissons les puissances successives par

$$
W^{*(p+1)}=W^{*p}*W.
$$

Montrons par récurrence que la case de ligne $s$ et de colonne $t$ donne le poids minimal pour **au plus $p$ arêtes**. Le minimum vaut $\infty$ s’il n’existe aucun trajet admissible.

Au rang zéro, les seuls trajets sont triviaux, ce qui donne le neutre. Supposons l’interprétation acquise pour $p$. Le coefficient suivant vaut

$$
(W^{*(p+1)})_{s,t}=\min_u\bigl((W^{*p})_{s,u}+w(u,t)\bigr).
$$

Tout chemin d’au plus $p$ arêtes est pris en compte en choisissant $u=t$. Le terme diagonal nul représente la possibilité de ne faire aucun pas supplémentaire. Pour un chemin de $p+1$ arêtes, son avant-dernier sommet fournit un candidat de poids inférieur ou égal au sien.

En sens inverse, une somme finie sous le minimum se réalise en concaténant un chemin admissible au rang $p$ et, si $u\ne t$, une arête vers $t$. Le minimum décrit donc exactement la nouvelle borne, y compris si aucune valeur finie n’est possible.

D’après Q1.1, il suffit de retenir la borne $n-1$. Ainsi

$$
\boxed{D^w=W^{*(n-1)}}.
$$

Pour $n=1$, cela donne le chemin trivial de poids nul.

### Q1.6
> [!INDICATION]
> Le coût d’un produit de matrices est déjà connu. Combien de produits peut-on se permettre dans le temps imparti par l’énoncé ?

> [!INDICATION]
> Au lieu d’ajouter une arête à un trajet, raccorder deux trajets soumis à la même limite de longueur.

#### Solution

Pour une matrice $B$ donnant les minima à au plus $p$ arêtes, $B*B$ permet de concaténer deux chemins de longueur au plus $p$. Toute concaténation a longueur au plus $2p$. Réciproquement, un chemin de longueur au plus $2p$ se coupe après sa $p$-ième arête s’il est assez long, et à son extrémité sinon. La deuxième partie peut donc être triviale.

Il s’ensuit que chaque produit de $B$ par elle-même double la longueur admise. On n’a aucune raison de s’arrêter exactement à $n-1$, puisque dépasser cette valeur ne change plus les minima.

```text
fonction Distances(W, n)
    B ← copie de W
    p ← 1
    tant que p < n - 1
        B ← Produit(B, B, n)
        p ← 2 × p
    renvoyer B
```

L’invariant est l’interprétation de $B$ pour la borne $p$. Il est vrai à l’initialisation par Q1.5, et la coupure précédente prouve sa conservation. Après $j$ tours, la borne est $2^j$. La boucle s’arrête donc avec une matrice égale à $D^w$. Pour un ou deux sommets, elle ne s’exécute pas.

Pour $n\ge2$, le nombre de produits est $\lceil\log_2(n-1)\rceil$. Par Q1.3, **le temps total est en $O(n^3\log n)$**, pour $O(n^2)$ cases mémoire en réutilisant les matrices.

> [!METHODE]
> Avant d’appliquer l’exponentiation rapide, identifier ce que représente l’exposant. Ici, c’est une borne de longueur. Cette interprétation explique pourquoi un simple doublement suffit.

### Q1.7
> [!INDICATION]
> Le paramètre de la récurrence change. Décrire ce qu’un chemin est autorisé à faire au rang zéro, même quand un numéro d’extrémité est grand.

> [!INDICATION]
> Distinguer les chemins qui utilisent le nouveau sommet comme intermédiaire. Justifier pourquoi une seule coupure suffit.

#### Solution

Au rang zéro, les sommets intermédiaires sont interdits. Si le départ et l’arrivée coïncident, le chemin trivial convient. Pour deux sommets distincts, il faut une arête directe. En son absence, le minimum vide est infini. Ainsi

$$
\boxed{d^w_0(s,t)=w(s,t)}.
$$

Fixons maintenant $u$ entre 1 et $n$. Supprimer un cycle n’ajoute aucun intermédiaire. On peut donc appliquer la réduction de Q1.1 en respectant la contrainte de numérotation. Dans un chemin réduit, deux cas se présentent.

- Le sommet $u$ n’apparaît pas à l’intérieur. Les intermédiaires sont alors tous autorisés au rang $u-1$. Cela couvre aussi le cas où $u$ est une extrémité du chemin réduit.
- Le sommet $u$ apparaît une fois à l’intérieur. Le préfixe jusqu’à $u$ et le suffixe à partir de $u$ n’ont que des intermédiaires autorisés au rang $u-1$.

Dans chaque cas, le minimum correspondant minore le poids considéré. En sens inverse, le premier minimum fini est réalisé par un chemin qui reste permis. Si la somme du second cas est finie, elle est réalisée par concaténation des deux chemins minimisants, qui peuvent avoir des sommets communs. Si les deux candidats sont infinis, la minoration suffit pour conclure. On a donc

$$
\boxed{d^w_u(s,t)=\min\bigl(d^w_{u-1}(s,t),\ d^w_{u-1}(s,u)+d^w_{u-1}(u,t)\bigr)}.
$$

> [!PIEGE]
> Un chemin optimal peut passer plusieurs fois par $u$ si un cycle a un poids nul. Il suffit de prouver qu’on peut en choisir un qui ne le fait pas.

### Q1.8
> [!INDICATION]
> Partir de la récurrence de Q1.7. Identifier les valeurs à conserver pour calculer toutes les cases d’un même rang.

#### Solution

C’est l’algorithme de Floyd-Warshall. On initialise $D$ à $W$ et on réserve un second tableau $E$ de même taille. On parcourt les sommets $u$ de 1 à $n$. Pour chacun d’eux, on remplit **toutes** les cases de $E$ selon

$$
E_{s,t}=\min(D_{s,t},D_{s,u}+D_{u,t}).
$$

Puis on échange les rôles de $D$ et de $E$. La base de Q1.7 garantit que $D$ contient les distances au rang zéro avant le premier passage. La formule garantit qu’après chaque échange $D$ contient les distances du rang qu’on vient de traiter. Après $n$ passages, aucune restriction ne subsiste sur les intermédiaires. **On renvoie donc $D^w$.**

Il y a $n^2$ mises à jour de coût constant à chaque passage. Le temps est **$O(n^3)$** et la mémoire est $O(n^2)$. Conserver les résultats de tous les rangs serait inutile.

> [!METHODE]
> La boucle extérieure doit parcourir les sommets intermédiaires. On peut même travailler sur place en l’absence de cycle négatif. La diagonale nulle empêche la ligne et la colonne de $u$ de changer au cours du passage $u$.

### Q1.9
> [!INDICATION]
> Après le calcul des distances à la destination, chercher comment reconnaître un premier pas compatible avec un optimum de poids fini.

> [!INDICATION]
> Des choix successifs de bons premiers pas peuvent tourner en rond. Construire les choix depuis la destination et enregistrer l’ordre de découverte.

> [!INDICATION]
> Pour une distance infinie, reprendre les conditions sur $w$ de Q1.4 et examiner ce que l’on peut déduire de la seule matrice.

#### Solution

Si les deux extrémités coïncident, on renvoie $[s]$. Pour des sommets distincts, on calcule d’abord les distances par Q1.8 et on pose $h(x)=d^w(x,t)$.

**Cas d’une distance finie.** On laisse de côté la diagonale de $W$, qui ne renseigne pas sur l’existence d’une boucle. On ne considère que des sommets distincts de valeurs $h$ finies et des arêtes $x\to y$ de poids fini. On retient celles pour lesquelles

$$
h(x)=w(x,y)+h(y).
$$

Par Q1.1, on peut choisir un chemin optimal de poids fini de $s$ à $t$ sans répétition. Tous ses suffixes sont optimaux par Q1.4. Les arêtes de ce chemin passent donc le test. En sens inverse, sur un chemin conservé, chaque poids est la différence entre les valeurs $h$ du départ et de l’arrivée du pas. La somme se télescope et vaut $h(s)$ puisque $h(t)=0$.

Pour éviter les cycles, on marque $t$ et on l’insère dans une file. Pour chaque $y$ retiré, on examine sa colonne dans $W$. Dès qu’un prédécesseur $x$ encore inconnu passe le test, on le marque, on enregistre $y$ comme suivant de $x$ et on insère $x$ dans la file. Le chemin optimal dont l’existence vient d’être prouvée assure que $s$ sera marqué.

On construit la liste en partant de $s$ et en suivant les pointeurs. Ils mènent à des sommets découverts strictement plus tôt, jusqu’à $t$. On renvoie ainsi **un chemin optimal sans répétition**. Le parcours des colonnes demande $O(n^2)$ opérations, la restitution au plus $O(n)$ et le calcul initial des distances $O(n^3)$. Le coût total est **$O(n^3)$**.

**Cas d’une distance infinie.** Si toutes les arêtes sont de poids fini, aucun chemin ne relie $s$ à $t$. On renvoie la liste vide. Sous les seules hypothèses de l’énoncé, deux graphes peuvent donner exactement la même entrée

$$
W=\begin{pmatrix}0&\infty\\\infty&0\end{pmatrix}.
$$

L’un n’a aucune arête. L’autre possède l’unique arête $1\to2$ de poids infini. De 1 à 2, le premier impose une liste vide et le second la liste $[1,2]$, car son seul chemin est optimal. **Aucun algorithme recevant seulement $W$ ne peut trancher en général.** Si la matrice d’adjacence est fournie, il suffit alors de chercher un chemin ordinaire. Tout chemin trouvé est optimal et l’absence de chemin conduit à la liste vide.

> [!PIEGE]
> Dans la figure 1, les arêtes $3\to4$ et $4\to3$ forment un cycle de poids nul. Pour la destination 2, les deux arêtes passent le test d’égalité. Choisir librement une arête admissible à chaque pas pourrait donc empêcher d’atteindre 2.

### Q1.10
> [!INDICATION]
> Reprendre le calcul par intermédiaires. Même sans minimum global, que représente concrètement un coefficient fini fabriqué par l’algorithme ?

> [!INDICATION]
> Pour prouver qu’aucun cycle recherché n’échappe au test, en choisir un de longueur minimale et raisonner sur ses intermédiaires.

#### Solution

On exécute les $n$ passages de Q1.8 en utilisant deux matrices et on inspecte la diagonale finale. **Le graphe possède un cycle de poids strictement négatif si et seulement si une case diagonale finale est strictement négative.**

**Fiabilité d’une détection.** Au départ, chaque valeur finie provient d’un chemin trivial ou d’une arête réelle. Une mise à jour conserve une telle valeur ou additionne les poids de deux chemins raccordables. Par récurrence, toute valeur finie est le poids d’un chemin réel. Sur la diagonale, ce chemin est fermé. Un poids strictement négatif exclut le chemin trivial.

**Détection de tout cycle négatif.** S’il en existe, considérons un cycle négatif ayant le moins possible d’arêtes. Une répétition supplémentaire de sommet donnerait deux cycles plus courts dont les poids ont une somme négative. L’un d’eux serait négatif, ce qui contredit le choix de la longueur. Le cycle retenu est donc simple, hormis le retour au départ.

Notons $D_u$ le tableau après le passage $u$. Pour tout chemin $\pi$ de $s$ à $t$ dont les sommets intérieurs sont deux à deux distincts et de numéros au plus $u$, montrons que

$$
D_u(s,t)\le w(\pi).
$$

Au rang zéro, c’est la définition de $W$. Si $u$ est absent de l’intérieur du chemin, la valeur précédente convient, et la mise à jour ne l’augmente pas. Sinon, on coupe à son unique occurrence intérieure. L’hypothèse de récurrence s’applique aux deux morceaux et la somme correspondante figure parmi les candidats du passage $u$. L’inégalité est démontrée.

Appliquée au cycle simple négatif au rang $n$, elle force un coefficient diagonal négatif. Le calcul coûte $O(n^3)$ et le contrôle final $O(n)$, donc **$O(n^3)$ au total**.

> [!METHODE]
> En présence d’un cycle négatif, faire plusieurs tours peut abaisser indéfiniment le poids. Pour démontrer le test, on remplace l’interprétation en termes de minimum par deux propriétés plus faibles, la réalisation de chaque valeur finie et la comparaison avec les chemins simples.

## 2 — Jeux sur une arène

La propriété d’un sommet, indiquée par un cercle ou un carré, détermine qui choisit le prochain coup. Le gagnant dépend de toute la partie. Un même joueur peut ainsi gagner depuis des sommets de propriétaires différents.

**Rappel de cours.** Dans cette épreuve, une stratégie du joueur $\ell$ est une fonction sur $S_\ell$ qui choisit un successeur légal. Le choix se répète à chaque visite d’un même sommet. Une partie conforme à cette stratégie respecte ces coups mais laisse à l’adversaire toute liberté, y compris celle de jouer différemment au fil des visites. Pour obtenir une stratégie définie partout, on complète toujours les choix inutilisés par un successeur quelconque.

### Q2.1.1
> [!INDICATION]
> Repérer les sommets de la figure 2 où le joueur peut vraiment choisir. Une visite interdite peut-elle déjà avoir eu lieu avant le premier coup ?

#### Solution

Le seul cercle est le sommet 1. Il possède les deux sorties vers 0 et 2. Chacun de ces deux carrés renvoie obligatoirement vers 1. Le joueur 1 a donc une seule stratégie, donnée par $f_1(0)=1$ et $f_1(2)=1$.

Depuis 1, le joueur 0 choisit $f_0(1)=2$. La partie reste entre 1 et 2 et ne visite jamais 0. Le même argument vaut en partant de 2, puisque le premier coup y est forcé. En revanche, toute partie commençant au sommet 0 viole d’emblée la condition de gain du joueur 0.

Les deux régions sont donc

$$
\boxed{R_0=\{1,2\}}.
$$

$$
\boxed{R_1=\{0\}}.
$$

Elles couvrent l’arène et chacune admet une stratégie commune. **Le jeu est positionnel.**

### Q2.1.2
> [!INDICATION]
> Commencer au centre. Tester d’abord les choix fixes du joueur 0. Pour évaluer ensuite une stratégie du joueur 1, relire la définition d’une partie conforme à celle-ci.

#### Solution

Depuis 1, une stratégie de 0 sélectionne toujours le sommet 0 ou toujours le sommet 2. Dans les deux cas, une extrémité est absente de la partie. Aucune stratégie de 0 ne gagne depuis 1.

Peut-on alors mettre 1 dans la région gagnante du joueur 1 ? Pour le vérifier, on doit considérer toutes les parties qui, en 0 ou 2, reviennent à 1. En particulier, la partie suivante est conforme à l’unique stratégie de 1.

$$
\sigma=(1,0,1,2,1,0,1,2,\ldots).
$$

Elle visite les deux extrémités infiniment souvent et fait donc gagner 0. Ainsi, 1 n’appartient à aucune région sur laquelle l’un des joueurs aurait une stratégie gagnante. **Le jeu n’est pas positionnel.**

> [!PIEGE]
> Pour réfuter la victoire d’une stratégie adverse, il suffit d’exhiber une partie compatible qui la fait perdre. Les coups de l’autre joueur sur cette partie n’ont aucune obligation de provenir d’une fonction du seul sommet.

### Q2.2
> [!INDICATION]
> Supposer qu’un sommet permette d’appliquer simultanément les deux garanties. Construire une partie à partir de ce sommet.

#### Solution

Supposons que $s$ appartienne à l’intersection. Plaçons le jeton en $s$ et appliquons à chaque visite la stratégie gagnante du propriétaire. Chaque sommet appartient à un unique joueur et chaque stratégie désigne un successeur. On obtient donc une unique partie infinie.

Cette partie est conforme à la stratégie de 0, donc appartient à $\mathcal W$. Elle est aussi conforme à celle de 1, donc n’appartient pas à $\mathcal W$. La contradiction donne

$$
\boxed{R_0\cap R_1=\varnothing}.
$$

L’argument exclut même deux stratégies opposées gagnantes depuis un seul et même sommet, sans supposer de couverture du reste de l’arène.

## 2.1 — Jeux d’accessibilité

De Q2.3 à Q2.7, une seule visite de $T$ suffit pour gagner, y compris au départ. Jusqu’à Q2.5, le joueur 0 contrôle tous les sommets. La présence du joueur 1 à partir de Q2.6 impose ensuite d’examiner toutes ses réponses possibles.

**Rappel de cours.** Parcourir un graphe à partir d’une cible en inversant les arêtes donne tous les sommets qui peuvent l’atteindre. Si l’on met toutes les cibles dans la file au départ, un parcours en largeur les traite simultanément. Un sommet est marqué au moment de son insertion pour empêcher les insertions multiples.

### Q2.3
> [!INDICATION]
> Une stratégie gagnante en un sommet donne un chemin vers la cible. Chercher une mesure entière commune à tous ces chemins et qui pourrait décroître à chaque coup.

#### Solution

Notons $\delta(s)$ le plus petit nombre d’arêtes d’un chemin de $s$ vers $T$, avec la valeur $\infty$ s’il n’existe aucun chemin. Tout sommet de $X_0$ a une valeur finie, puisque la partie gagnante issue de ce sommet atteint $T$ après un nombre fini de coups.

Fixons maintenant un sommet de distance finie strictement positive. Prenons pour $f_0(s)$ le premier successeur sur l’un des plus courts chemins de $s$ vers $T$. La fin de ce chemin a longueur $\delta(s)-1$. Si le successeur disposait d’un trajet encore plus court, le faire précéder du premier coup raccourcirait le trajet initial. On a donc

$$
\delta(f_0(s))=\delta(s)-1.
$$

Dans $T$ et aux sommets de distance infinie, choisissons un successeur quelconque. Tout départ à distance finie conduit au rang zéro, donc à $T$. **La stratégie ainsi construite gagne simultanément depuis tout $X_0$** et établit que $X_0$ est exactement l’ensemble des sommets d’où $T$ est accessible.

> [!METHODE]
> Choisir un chemin indépendamment pour chaque départ peut donner plusieurs consignes à un même sommet. En calculant une distance commune d’abord, on peut fixer ensuite un seul coup par sommet.

### Q2.4
> [!INDICATION]
> Dans la matrice, où lire tous les sommets qui ont une arête vers un sommet connu ?

> [!INDICATION]
> Au moment de découvrir un nouveau sommet à rebours, quel coup peut-on enregistrer dans le sens du jeu ? Prévoir aussi un coup légal aux sommets qui n’auront besoin d’aucune mise à jour.

#### Solution

Une entrée de ligne $s$ et de colonne $t$ valant 1 représente le coup $s\to t$. Pour remonter les arêtes vers un sommet $t$ déjà traité, on examine donc sa colonne. Au préalable, on lit chaque ligne pour fixer un coup par défaut. Comme on est dans une arène, ce coup existe toujours.

```text
fonction StrategieMatrice(V, T, n)
    créer une file vide Q
    pour s de 1 à n
        vu[s] ← faux
        F[s] ← premier t de 1 à n tel que V[s][t] = 1
    pour t dans T
        vu[t] ← vrai
        enfiler(Q, t)
    tant que Q non vide
        t ← défiler(Q)
        pour s de 1 à n
            si V[s][t] = 1 et non vu[s]
                vu[s] ← vrai
                F[s] ← t
                enfiler(Q, s)
    renvoyer F
```

**Sommets découverts.** Initialement les sommets marqués sont dans $T$. Toute découverte ultérieure ajoute un prédécesseur d’un sommet déjà relié à $T$, donc un sommet de $X_0$. Inversement, pour tout chemin vers $T$ de longueur positive, le traitement de la colonne de sa destination marque son avant-dernier sommet s’il ne l’était pas encore. En remontant ainsi les arêtes, on découvre aussi l’origine du chemin. On marque exactement $X_0$.

**Choix de la stratégie.** À chaque sommet marqué hors de $T$, le tableau $F$ pointe vers un sommet marqué strictement plus tôt. Il est impossible de suivre indéfiniment ces pointeurs sans atteindre une cible. Sur les autres sommets, le choix par défaut suffit, même pour les éléments de $T$ puisque la visite a déjà eu lieu.

**Coût.** Chaque ligne est lue au plus une fois à l’initialisation, puis chaque sommet est enfilé au plus une fois. Chaque retrait entraîne la lecture d’une colonne de longueur $n$. Le temps total est **$O(n^2)$** et la file et les tableaux supplémentaires occupent $O(n)$ cases.

### Q2.5
> [!INDICATION]
> La liste des successeurs permet d’avancer dans le sens du jeu. Construire une seconde représentation pour avancer dans l’autre sens sans chercher à chaque fois dans toutes les listes.

#### Solution

On prépare une liste `Pred[t]` pour chaque sommet $t$. Dès qu’une liste `Succ[s]` contient $t$, on ajoute $s$ en tête de `Pred[t]`. La suite du parcours reprend le sens de Q2.4.

```text
fonction StrategieListes(Succ, T, n)
    créer une file vide Q
    pour s de 1 à n
        Pred[s] ← liste vide
        vu[s] ← faux
        F[s] ← tête(Succ[s])
    pour s de 1 à n
        pour t dans Succ[s]
            ajouter s en tête de Pred[t]
    pour t dans T
        vu[t] ← vrai
        enfiler(Q, t)
    tant que Q non vide
        t ← défiler(Q)
        pour s dans Pred[t]
            si non vu[s]
                vu[s] ← vrai
                F[s] ← t
                enfiler(Q, s)
    renvoyer F
```

Par construction, la boucle sur `Pred[t]` visite exactement les prédécesseurs qui auraient été trouvés dans la colonne $t$. La preuve de Q2.4 s’applique donc. Les choix hors des sommets découverts sont légaux car aucune liste de successeurs n’est vide.

Soit $m$ le nombre d’arêtes. Les listes initiales contiennent au total $m$ entrées. Chacune provoque un ajout de coût constant, puis est examinée au plus une fois dans la représentation inverse. Il faut aussi initialiser $n$ cases et manipuler au plus $n$ sommets dans la file. Le temps et l’espace sont en $O(n+m)$. Comme toute liste de successeurs contient au moins un élément, $m\ge n$. **Le coût est donc en $O(m)$.**

> [!PIEGE]
> La borne en fonction du seul nombre d’arêtes utilise l’hypothèse d’arène. Un graphe orienté quelconque pourrait contenir beaucoup de sommets isolés.

### Q2.6.1
> [!INDICATION]
> Pour un sommet de l’attracteur, noter l’étape à laquelle il apparaît pour la première fois. Relire séparément les deux règles d’admission.

#### Solution

**Rappel de cours.** Les ensembles $\operatorname{Attr}_i(T)$ croissent avec $i$. Ils se stabilisent car toute inclusion stricte ajoute au moins un sommet et l’arène est finie. Le rang $r(s)$ d’un sommet de leur union est le premier indice $i$ pour lequel $s\in\operatorname{Attr}_i(T)$.

Le rang zéro correspond précisément à $T$. Soit $s$ de rang $i$ strictement positif. Comme il n’appartenait pas encore à l’ensemble de rang $i-1$, il y a deux situations possibles.

- Chez le joueur 0, il existe un successeur dans $\operatorname{Attr}_{i-1}(T)$. Fixons l’un d’eux comme coup de la stratégie.
- Chez le joueur 1, tous les successeurs appartiennent à $\operatorname{Attr}_{i-1}(T)$. Même le choix le plus défavorable fait diminuer le rang.

Ainsi, avant la première visite de $T$, le rang entier décroît strictement à chaque coup. Depuis $s$, la cible est atteinte en au plus $r(s)$ coups. Les choix sur la cible et hors de l’attracteur sont arbitraires. **Le joueur 0 dispose d’une stratégie gagnante sur $R_0=\operatorname{Attr}(T)$.**

### Q2.6.2
> [!INDICATION]
> Considérer l’étape où l’attracteur ne change plus. Que signifie pour un sommet le fait d’avoir échappé à chacune des règles d’admission ?

#### Solution

Posons $C=S\setminus\operatorname{Attr}(T)$. À stabilisation, les règles ont été appliquées à l’attracteur tout entier. Pour chaque sommet de $C$, on peut donc nier la condition qui aurait permis de l’ajouter.

| Propriétaire | Condition d’entrée dans l’attracteur | Propriété d’un sommet resté dans $C$ |
|---|---|---|
| 0 | Au moins un successeur est dans l’attracteur | Tous les successeurs sont dans $C$ |
| 1 | Tous les successeurs sont dans l’attracteur | Au moins un successeur est dans $C$ |

Le joueur 1 choisit en chacun de ses sommets de $C$ un successeur dans $C$. Quel que soit le comportement du joueur 0, une partie qui commence dans $C$ y reste par récurrence sur le nombre de coups. Comme $T$ est inclus dans l’attracteur, aucune cible n’est visitée.

**Le joueur 1 gagne sur $R_1=C$.** Avec Q2.6.1, on obtient deux stratégies positionnelles gagnantes sur des régions complémentaires. Le jeu d’accessibilité est donc positionnel.

### Q2.7
> [!INDICATION]
> Reprendre la remontée par les prédécesseurs. Pour quels sommets une seule arête vers la région déjà connue suffit-elle ?

> [!INDICATION]
> Pour les autres sommets, conserver le nombre de successeurs dont le traitement reste à faire. Distinguer le marquage d’un sommet de son retrait de la file.

#### Solution

On construit les listes de prédécesseurs comme en Q2.5. Pour chaque sommet de 1, on initialise un compteur au nombre de ses successeurs. Pour chaque sommet de 0, on choisit un coup légal par défaut. On marque tous les éléments de $T$ et on les place dans une file.

Tant que la file est non vide, on retire son premier élément $t$. Pour chacun de ses prédécesseurs $s$ encore non marqués, on applique la règle suivante.

1. Si $s$ est à 0, on enregistre le coup $s\to t$, on marque $s$ et on l’enfile.
2. Si $s$ est à 1, on diminue son compteur d’une unité. Lorsqu’il atteint zéro, on marque $s$ et on l’enfile.

**Invariant du compteur.** À la fin du traitement de chaque sommet retiré, le compteur d’un sommet encore non marqué de 1 est le nombre de ses successeurs qui n’ont pas encore été traités. En effet, le traitement de $t$ enlève une unité exactement aux prédécesseurs de 1 encore en attente pour lesquels $t$ est un successeur.

**Correction.** À la découverte d’un sommet de 0 hors de $T$, le coup choisi aboutit à un sommet déjà marqué. À celle d’un sommet de 1, tous ses successeurs sont déjà marqués. Une récurrence sur l’ordre des marquages montre que chaque sommet marqué est dans l’attracteur et que la stratégie fait décroître strictement les dates de marquage jusqu’à une cible.

Inversement, à l’arrêt, aucun sommet non marqué de 0 n’a de successeur marqué, et chaque sommet non marqué de 1 a encore un successeur non marqué. L’ensemble marqué contient $T$ et est stable sous les deux règles d’attraction. Il contient donc chaque $\operatorname{Attr}_i(T)$. **La procédure marque tout l’attracteur et enregistre une stratégie gagnante de 0 sur celui-ci.**

Il y a au plus un passage en file par sommet et un traitement par arête, en plus de la construction des listes. Le temps et l’espace restent en **$O(m)$**.

> [!METHODE]
> Pour valider un calcul d’attracteur, établir les deux inclusions séparément. L’ordre de marquage justifie chaque ajout. La stabilité à l’arrêt assure qu’aucun sommet nécessaire ne manque.

### Q2.8
> [!INDICATION]
> Distinguer les positions où les entiers sont égaux. Pour les autres, chercher un entier naturel qui diminue à chaque coup. En déduire la forme de la partie après un temps assez long.

#### Solution

Il y a $2ab$ sommets, en nombre fini et non nul. La valeur de $z$ fixe sans ambiguïté le propriétaire. Si $x>y$, le coup qui remplace $x$ par $x-y$ laisse une coordonnée strictement positive et ne dépasse pas la borne $a$. De même, si $y>x$, on peut soustraire $x$ à $y$.

Si $x=y$, aucune soustraction n’est légale, mais il y a une boucle sur $(x,x,z)$. Les boucles concernent les sommets de $S$, donc les valeurs de $x$ comprises entre 1 et $\min(a,b)$. Chaque sommet possède bien un successeur et la condition sur le nombre de passages dans $S_0$ définit un ensemble de parties infinies. **Le jeu est bien défini.**

Chaque soustraction diminue strictement $x+y$, qui reste au moins égal à 2. Une partie atteint donc nécessairement une position d’égalité et y reste indéfiniment. La boucle conserve le troisième indice. Si cet indice vaut 0, il y a une infinité de passages en $S_0$. S’il vaut 1, les seuls passages éventuels en $S_0$ sont antérieurs à la boucle. **Le joueur 0 gagne exactement lorsque la boucle finale appartient au joueur 1.**

### Q2.8.1
> [!INDICATION]
> Remplacer les deux rapports de la définition de $\gamma$ par un seul rapport, celui du plus grand entier au plus petit. Résoudre l’inégalité qui annule la partie entière.

> [!INDICATION]
> Après soustraction, le rapport dans l’ordre initial peut être inférieur à 1. Chercher tout l’intervalle des quotients qui conviennent, puis calculer sa longueur.

#### Solution

Posons $M=\max(x,y)$ et $p=\min(x,y)$. Pour $r=M/p$, on a $r\ge1$ et

$$
\gamma(x,y)=\left\lfloor r-\frac1r\right\rfloor.
$$

Le réel dont on prend la partie entière est positif ou nul. Pour que sa partie entière s’annule, il faut et il suffit qu’il soit strictement inférieur à 1. En multipliant par $r$, on obtient

$$
r^2-r-1<0.
$$

La racine positive du trinôme est $\varphi=(1+\sqrt5)/2$. La racine négative est exclue par $r\ge1$. Ainsi $\gamma$ est nul exactement pour $r<\varphi$.

Supposons $\gamma$ non nul. Le rapport rationnel $r$ est alors strictement supérieur à l’irrationnel $\varphi$. Si l’on soustrait $q$ fois $p$ à $M$, le rapport de la coordonnée modifiée à l’autre devient $u=r-q$. Après le coup, le plus grand rapport sera le plus grand des deux nombres $u$ et $1/u$. Il faut donc avoir à la fois $u>1/\varphi$ et $u<\varphi$.

Or $\varphi^2=\varphi+1$. En divisant par $\varphi$, on voit que l’intervalle recherché est de longueur 1. Prenons

$$
\boxed{q=\left\lfloor r-\frac1\varphi\right\rfloor}.
$$

Le nombre dont on prend la partie entière est strictement supérieur à 1 et irrationnel. Sa partie fractionnaire est donc strictement comprise entre 0 et 1. On en déduit successivement

$$
r-q>\frac1\varphi,
$$

$$
r-q<\varphi.
$$

Le multiplicateur $q$ est un entier strictement positif et la coordonnée restante est elle aussi strictement positive. Le coup est permis et donne **$\gamma(x',y')=0$**, que la coordonnée initialement la plus grande ait été $x$ ou $y$.

> [!METHODE]
> Pour tester la formule, prendre les coordonnées 7 et 3. Le multiplicateur proposé vaut 1, ce qui laisse 4 et 3. En soustrayant deux fois 3, on aurait laissé 1 et 3, dont le rapport le plus grand vaut 3.

### Q2.8.2
> [!INDICATION]
> Encadrer le nombre de multiples que l’on peut retrancher. Une fois la soustraction faite, identifier la plus grande coordonnée avant de calculer le nouveau rapport.

#### Solution

Lorsque $x=y$, la seule arête est une boucle qui laisse $z$ inchangé. Il n’existe donc aucun successeur de la forme exigée dans cette question.

Sinon, le rapport $r$ est strictement supérieur à 1. Comme $\gamma$ est nul, $r<\varphi$, donc $r<2$. Retrancher deux fois le petit entier ou davantage rendrait le résultat négatif. La seule possibilité est de le soustraire une fois.

Le rapport de la coordonnée modifiée à l’autre est alors $r-1$. Il est positif et strictement inférieur à $\varphi-1$, qui vaut $1/\varphi$. La coordonnée modifiée est désormais la plus petite. En inversant ce rapport, on obtient

$$
\frac1{r-1}>\varphi.
$$

Par le critère de Q2.8.1, **tout successeur changeant le tour a un $\gamma$ non nul**.

### Q2.8.3
> [!INDICATION]
> Combiner les deux implications précédentes en tenant compte du joueur dont c’est le tour. Quel joueur sera bloqué sur une boucle à la fin ?

> [!INDICATION]
> Pour prouver que la liste de sommets gagnants est exhaustive, chercher aussi une stratégie de l’adversaire sur le complément.

#### Solution

Chaque joueur peut fixer la règle suivante sur ses sommets. Lorsque $\gamma$ est non nul, il effectue le coup construit en Q2.8.1. Lorsque $\gamma$ est nul, il effectue le seul coup disponible, qui est une soustraction ou une boucle.

Répartissons les positions suivant le joueur qui a la main et la valeur de $\gamma$.

| Classe | Tour de | Valeur de $\gamma$ | Évolution si le joueur en indice suit sa règle |
|---|---|---|---|
| $A_0$ | 0 | Non nulle | 0 passe en $B_0$ |
| $B_0$ | 1 | Nulle | 1 revient en $A_0$ ou boucle avec $z=1$ |
| $A_1$ | 1 | Non nulle | 1 passe en $B_1$ |
| $B_1$ | 0 | Nulle | 0 revient en $A_1$ ou boucle avec $z=0$ |

Depuis $A_0$ ou $B_0$, il suffit que 0 suive sa règle. L’adversaire ne peut sortir de l’union par Q2.8.2. Comme la somme $x+y$ décroît strictement jusqu’à une boucle, cette boucle est nécessairement dans $B_0$. Elle fait gagner 0. De même, depuis $A_1$ ou $B_1$, le joueur 1 force une boucle dans $B_1$, donc une infinité de visites à $S_0$.

On obtient exactement

$$
\boxed{R_0=A_0\cup B_0}.
$$

Autrement dit, 0 gagne quand il a la main avec $\gamma$ non nul ou quand 1 a la main avec $\gamma$ nul. La stratégie de 1 dans les deux autres classes exclut toute position supplémentaire par Q2.2.

## 2.2 — Jeux d’accessibilité répétée

Il faut maintenant garantir des visites à $T$ à des instants arbitrairement grands. On traite d’abord le cas où 0 choisit tous les coups. Après Q2.10, on réintroduit l’adversaire et on cherche parmi les cibles celles qui permettent de poursuivre indéfiniment les retours.

**Rappel de cours.** Quand un ensemble fini est visité une infinité de fois, l’un de ses éléments est lui-même visité une infinité de fois. Pour obtenir un cycle non trivial entre deux visites de cet élément, il faut que les deux instants soient distincts.

### Q2.9
> [!INDICATION]
> Dans une partie gagnante, choisir deux passages à des instants distincts par une même cible. Que fait le jeton immédiatement après le premier passage ?

> [!INDICATION]
> La diagonale de la matrice des distances tient compte du chemin trivial. Pour savoir s’il existe un vrai retour, exploiter également la matrice d’adjacence.

#### Solution

**Critère de gain.** Une stratégie gagnante depuis $s$ donne une partie qui visite infiniment souvent un même $t$ de $T$. Entre deux visites distinctes, elle parcourt un cycle non trivial passant par $t$. Le sommet $s$ peut donc atteindre une cible située sur un tel cycle.

Réciproquement, supposons qu’une cible $t$ sur un cycle non trivial soit accessible depuis $s$. Choisissons un retour à $t$ de longueur strictement positive minimale. Il n’a aucune répétition intérieure, car on pourrait alors le raccourcir. Prenons ensuite un plus court chemin de $s$ vers **l’ensemble des sommets de ce cycle**. Il n’a pas de répétition et rencontre le cycle pour la première fois à son extrémité, éventuellement dès le départ.

On peut ainsi fixer un seul successeur par sommet, en suivant le chemin d’approche jusqu’au cycle puis en tournant sur celui-ci. Aucun sommet ne reçoit deux consignes incompatibles. Le joueur 0, seul à jouer ici, revient indéfiniment en $t$. On a prouvé que **les positions gagnantes sont exactement les sommets pouvant rejoindre une cible portée par un cycle non trivial**.

**Calcul.** Pour les poids de cette question, toutes les arêtes ont un poids fini. Une distance finie équivaut à l’existence d’un chemin. Initialiser un ensemble de résultats vide, puis pour chaque sommet $t$ de la liste $T$ effectuer les deux opérations suivantes.

1. Parcourir les sommets $u$ pour trouver un premier pas réel de $t$ vers $u$, donné par $V_G[t][u]=1$, suivi d’un chemin de retour, donné par $d^w(u,t)<\infty$.
2. Si l’on en trouve un, marquer tous les sommets $s$ pour lesquels $d^w(s,t)$ est fini en lisant la colonne $t$.

Le premier test équivaut à l’existence d’un cycle non trivial par $t$. Il accepte aussi une boucle si $u=t$ et si l’arête existe réellement. Le deuxième applique le critère de gain. Renvoyer l’ensemble marqué, qui est **$X_0$**.

Si $T$ est vide, renvoyer aussitôt l’ensemble vide. Sinon, une initialisation linéaire et au plus deux balayages de $n$ sommets par cible donnent **$O(n|T|)$** opérations. Les matrices sont fournies.

> [!PIEGE]
> La valeur $d^w(t,t)=0$ est vraie pour chaque sommet. Elle ne certifie aucune visite ultérieure. Dans une arène à deux sommets avec pour seuls coups $1\to2$ et $2\to2$, la cible 1 ne peut être visitée qu’une fois.

### Q2.10
> [!INDICATION]
> De l’information contenue dans $D^w$, seule l’accessibilité de la cible est utile. Quel parcours retrouve la colonne correspondante en une seule exploration ?

#### Solution

Si $T$ est vide, on renvoie l’ensemble vide. Sinon, on forme les listes de prédécesseurs par le procédé de Q2.5. On utilise deux tableaux de booléens, l’un pour la cible courante et l’autre pour la réunion des résultats, initialement vide.

Pour chaque $t$ de $T$, effacer les marques du premier tableau et effectuer un parcours à partir de $t$ dans les listes de prédécesseurs. Notons $P_t$ l’ensemble marqué par ce parcours. En inversant les chemins, $P_t$ est exactement l’ensemble des sommets pouvant atteindre $t$ dans le graphe initial.

On examine ensuite la liste `Succ[t]`. Si elle contient un membre de $P_t$, une arête issue de $t$ est suivie d’un retour possible à $t$. Dans ce cas, on ajoute tous les sommets de $P_t$ au second tableau. Si le test échoue, on laisse le résultat inchangé. Par Q2.9, **le second tableau représente $X_0$ à la fin du traitement**.

Construire les listes inverses coûte $O(n+m)$ une seule fois. Par cible, le parcours et le test coûtent $O(n+m)$, l’effacement et la réunion au plus $O(n)$. Puisque $m\ge n$, la durée totale est **$O(m|T|)$** et l’espace utilisé est $O(m)$.

### Q2.11.1
> [!INDICATION]
> Comparer les approximations ordinaires et positives de même indice. Que faut-il ajouter à l’approximation positive au rang zéro pour retrouver l’autre ?

> [!INDICATION]
> Distinguer la possibilité d’atteindre $X$ dès l’instant initial de celle d’atteindre $X$ après un premier déplacement. Examiner ce qui se passe lorsque les ensembles se stabilisent.

#### Solution

Pour un ensemble $Y$, notons $P(Y)$ l’ensemble des sommets depuis lesquels 0 peut garantir que le prochain sommet sera dans $Y$. Il se construit en retenant les sommets de 0 ayant au moins un successeur dans $Y$ et ceux de 1 dont tous les successeurs sont dans $Y$. Élargir $Y$ ne peut faire disparaître un sommet déjà retenu.

Pour alléger la récurrence, notons $A_i=\operatorname{Attr}_i(X)$ et $B_i=\operatorname{Attr}^+_i(X)$. Au rang zéro, $A_0$ vaut $X$ et $B_0$ est vide. Ensuite les deux définitions donnent

$$
A_{i+1}=A_i\cup P(A_i),
$$

$$
B_{i+1}=B_i\cup P(X\cup B_i).
$$

On en déduit par récurrence

$$
A_i=X\cup B_i.
$$

En effet, si l’identité est vraie au rang $i$, on adjoint le même ensemble $P(A_i)$ aux deux membres pour passer au rang suivant.

Tout sommet qui entre pour la première fois dans $B_{i+1}$ appartient donc à $P(A_i)$, inclus dans $P(\operatorname{Attr}(X))$. En particulier, si le sommet appartient au joueur 0, **il a un successeur dans $\operatorname{Attr}(X)$**, comme demandé.

On peut aussi prouver la réciproque utile en Q2.13. À un rang $N$ où l’attracteur ordinaire s’est stabilisé, tous les éléments de $P(A_N)$ appartiennent à $B_{N+1}$. On a donc l’identité complète

$$
\boxed{\operatorname{Attr}^+(X)=P(\operatorname{Attr}(X))}.
$$

### Q2.11.2
> [!INDICATION]
> Reprendre le premier rang d’apparition d’un sommet dans l’attracteur positif et appliquer la règle correspondant à son propriétaire.

#### Solution

Soit $s$ un sommet du joueur 1 dans $\operatorname{Attr}^+(X)$. Puisque l’approximation d’indice zéro est vide, il existe un premier rang $i+1$ auquel $s$ apparaît. Pour que la règle du joueur 1 s’applique, chacun de ses successeurs doit appartenir à $X\cup\operatorname{Attr}^+_i(X)$.

Cette union vaut $\operatorname{Attr}_i(X)$ par Q2.11.1. Elle est incluse dans l’attracteur final. On dispose donc de la garantie voulue pour **chaque réponse possible du joueur 1**,

$$
\boxed{\operatorname{Succ}(s)\subseteq\operatorname{Attr}(X)}.
$$

> [!METHODE]
> Pour nier la possibilité d’un retour forcé, utiliser l’égalité complète de Q2.11.1. À l’extérieur de l’attracteur positif, un sommet de 0 ne dispose d’aucun coup vers l’attracteur ordinaire. Un sommet de 1 dispose d’au moins un coup qui l’évite.

### Q2.12
> [!INDICATION]
> Vérifier comment l’attracteur positif varie lorsqu’on réduit la cible. En déduire le sens de variation des $W_i(T)$.

> [!INDICATION]
> Pour une cible qui subsiste à la stabilisation, distinguer le choix fait au moment de la quitter des choix qui permettent de la rejoindre.

#### Solution

Écrivons $W_i$ pour $W_i(T)$ et $W$ pour leur intersection $W(T)$ dans cette question et la suivante. L’attracteur ordinaire est croissant en sa cible, comme on le voit par récurrence sur les approximations. L’identité de Q2.11.1 et la croissance de $P$ montrent que l’attracteur positif l’est aussi.

Or $W_0=T$, et l’intersection avec $T$ impose $W_1\subseteq W_0$. Si une étape réduit l’ensemble, la croissance de l’application utilisée à chaque étape impose la même inclusion à l’étape suivante. La suite est donc décroissante. Dans l’arène finie, elle se stabilise et sa valeur stable est son intersection. Ainsi

$$
\boxed{W=T\cap\operatorname{Attr}^+(W)}.
$$

Il faut maintenant définir la stratégie sur les deux ensembles indiqués dans le sujet.

- **Hors de $W$, dans son attracteur**, choisir en chaque sommet de 0 un successeur de rang strictement plus petit pour la cible $W$. Par Q2.6.1, cette règle conduit à une première visite de $W$, malgré tous les choix de 1.
- **Dans $W$**, chaque sommet appartient aussi à l’attracteur positif de $W$. Q2.11.1 fournit donc à 0 un coup vers $\operatorname{Attr}(W)$. Si le sommet appartient à 1, Q2.11.2 donne la même garantie pour tous ses coups.

Après une visite de $W$, le coup suivant a bien lieu. Il peut conduire immédiatement dans $W$ ou amorcer une descente finie de rangs vers $W$. Il y aura donc toujours une visite strictement ultérieure. Les deux prescriptions sont disjointes et ne dépendent que du sommet. Comme $W$ est inclus dans $T$, **le joueur 0 gagne depuis tout $\operatorname{Attr}(W)$**. Si $W$ est vide, son attracteur est vide car chaque sommet a un successeur, et il n’y a alors aucun départ à traiter.

### Q2.13
> [!INDICATION]
> Un sommet hors de l’attracteur final peut en être sorti à différentes étapes du calcul. Lui affecter le premier indice où l’on constate cette exclusion.

> [!INDICATION]
> Distinguer les sommets qui sont dans $T$ des autres. Pour un sommet de $T$ éliminé à une étape, exploiter la caractérisation exacte de l’attracteur positif obtenue en Q2.11.1.

#### Solution

Pour indexer les exclusions, posons

$$
C_i=S\setminus\operatorname{Attr}(W_i).
$$

Comme les $W_i$ décroissent, les $C_i$ croissent. À la stabilisation, ils valent $S\setminus\operatorname{Attr}(W)$. Pour $s$ dans cet ensemble, notons $h(s)$ le premier indice $i$ où $s$ appartient à $C_i$. Cet entier est attaché au sommet une fois pour toutes.

**Lorsque $s$ n’est pas une cible**, prenons $i=h(s)$. Par Q2.6.2 pour la cible $W_i$, si 1 joue, il peut choisir un successeur dans $C_i$. Si 0 joue, tout successeur y est. Ainsi, pour le prochain sommet $s'$, on a

$$
h(s')\le h(s).
$$

**Lorsque $s$ est une cible**, il appartient à $W_0$, donc ne peut être dans $C_0$. Son indice $i$ est positif. Comme $s$ est extérieur à $\operatorname{Attr}(W_i)$, il ne peut appartenir à $W_i$. Or

$$
W_i=T\cap\operatorname{Attr}^+(W_{i-1}).
$$

Il manque donc à $s$ l’appartenance à $\operatorname{Attr}^+(W_{i-1})$. D’après l’égalité de Q2.11.1, il est hors de $P(\operatorname{Attr}(W_{i-1}))$. Si 1 joue, il peut choisir un successeur dans $C_{i-1}$. Si 0 joue, tous ses coups vont dans $C_{i-1}$. On obtient alors

$$
h(s')<h(s).
$$

Fixons pour le joueur 1 les choix décrits dans les deux cas. La partie reste dans la réunion des $C_i$ et les indices ne peuvent jamais croître. Chaque visite de $T$ provoque une baisse stricte au coup suivant. Il y a donc au plus $h(s_0)$ visites depuis le sommet de départ $s_0$. **Le joueur 1 gagne depuis tout $S\setminus\operatorname{Attr}(W)$.**

> [!PIEGE]
> Éviter seulement les cibles restantes dans $W$ ne suffirait pas. Le joueur 0 pourrait encore visiter indéfiniment des cibles de $T\setminus W$. La baisse stricte de l’indice s’applique à chacune de ces visites.

## 2.3 — Jeux de parité

On part d’une figure à sept sommets, puis on montre que, pour chaque joueur, des stratégies gagnant séparément depuis plusieurs départs peuvent être réunies. Cette étape sera essentielle pour résoudre le jeu par récurrence sur la couleur maximale.

**Rappel de cours.** La suite des couleurs prend un nombre fini de valeurs. Pour toute partie $\sigma$, la suite des maxima des couleurs à partir de l’instant $j$ est décroissante et finit par être constante. Les couleurs présentes seulement un nombre fini de fois ont alors disparu. La limite supérieure $v(\sigma)$ est donc **la plus grande couleur vue infiniment souvent**. Ajouter ou retirer un préfixe fini ne modifie ni cette valeur ni le gagnant.

### Q2.14
> [!INDICATION]
> Donner des noms distincts aux sommets portant la même couleur. Examiner en premier les cycles que chacun des joueurs peut maintenir malgré l’adversaire.

> [!INDICATION]
> Chercher comment revenir à la couleur 8. Pour les sommets restants, contrôler toutes les sorties que l’adversaire peut encore choisir une fois la stratégie fixée.

#### Solution

Nommons les sommets de gauche à droite sur chaque ligne, avec $a,b,c$ en haut et $d,e,f,g$ en bas. Le tableau retranscrit les coups du dessin. Les cercles sont à 0 et les carrés à 1.

| Sommet | Couleur | Joueur | Successeurs |
|---|---|---|---|
| $a$ | 8 | 0 | $b,d,f$ |
| $b$ | 3 | 1 | $a,c$ |
| $c$ | 2 | 0 | $b,f,g$ |
| $d$ | 5 | 1 | $e$ |
| $e$ | 2 | 0 | $a,d,f$ |
| $f$ | 1 | 1 | $g$ |
| $g$ | 3 | 1 | $c,f$ |

**Stratégie du joueur 0.** En $a$, descendre en $d$. Le joueur 1 est alors forcé d’aller en $e$. En $e$, remonter en $a$. Compléter la stratégie en $c$ en choisissant par exemple $b$. Depuis chacun des sommets $a,d,e$, les couleurs 8, 5 et 2 se répètent dans un ordre cyclique. Leur maximum est pair. Le joueur 0 gagne donc sur ces trois sommets avec les mêmes choix.

**Stratégie du joueur 1.** Choisir $b\to c$ pour empêcher l’accès à $a$ depuis le haut. En bas, choisir $g\to f$. Les coups $d\to e$ et $f\to g$ sont imposés. Depuis $b$ ou $c$, le joueur 0 peut rester dans l’alternance de $b$ et $c$ ou passer en $f$ ou $g$. Une fois en bas à droite, les sommets $f$ et $g$ alternent indéfiniment. Les deux alternances ont la même couleur maximale 3. Le joueur 1 gagne donc depuis $b,c,f,g$.

Les deux ensembles couvrent les sept sommets. Par Q2.2, les stratégies exposées excluent une victoire adverse depuis chacun des sommets qu’elles couvrent. Les régions exactes sont

$$
\boxed{R_0=\{a,d,e\}}.
$$

$$
\boxed{R_1=\{b,c,f,g\}}.
$$

> [!PIEGE]
> Les deux cercles de couleur 2 ont des gagnants différents. La couleur d’un sommet et le joueur qui décide du prochain coup ne suffisent pas à déterminer le gagnant depuis ce sommet.

### Q2.15
> [!INDICATION]
> Deux stratégies peuvent prescrire des coups différents à un même sommet. Les départager par une priorité fixe entre leurs indices.

> [!INDICATION]
> Lorsqu’on choisit le coup de $f_j$ sur $F_j$, regarder jusqu’au prochain tour de 0. À quelle stratégie le trajet intermédiaire peut-il encore se raccorder ?

> [!INDICATION]
> Exploiter le fait que le gain ignore tout préfixe fini. Traiter aussi le cas où 0 n’a plus jamais la main à partir d’un certain instant.

#### Solution

Pour chaque sommet $x$ de la réunion des $F_i$, notons $j(x)$ le plus petit indice $j$ tel que $x$ appartienne à $F_j$. Définissons

$$
\boxed{f(x)=f_{j(x)}(x)}.
$$

Ailleurs dans $S_0$, on fixe un successeur quelconque. Si $X_0$ est vide, cela suffit. Supposons désormais qu’une partie conforme à $f$ parte de $s_i$.

**Premier choix.** Jusqu’au premier sommet du joueur 0, la partie ne comporte que des choix de 1. Ce préfixe, s’il atteint un tel sommet, peut donc se prolonger en une $f_i$-partie depuis $s_i$. Le premier sommet où 0 joue appartient à $F_i$ et possède bien un indice de priorité.

**Passage d’un choix au suivant.** En un sommet $x$ d’indice $j$, l’appartenance à $F_j$ fournit un préfixe depuis $s_j$ jusqu’à $x$ compatible avec $f_j$. Ce préfixe peut être différent de celui de la partie en cours. On peut le prolonger par le coup $f_j(x)$, puis par les réponses constatées de 1 jusqu’au prochain sommet $y$ de 0, s’il existe. En complétant librement selon $f_j$ au-delà, on voit que $y$ est dans $F_j$. En particulier,

$$
j(y)\le j(x).
$$

**Fin de la preuve.** Si 0 joue infiniment souvent, ses indices forment une suite décroissante au sens large d’entiers positifs. Ils se stabilisent sur un certain $j$. À partir d’un sommet $x$ où cet indice est définitif, le suffixe entier suit $f_j$ aux tours de 0. Précédé d’un préfixe témoin de $s_j$ à $x$, il constitue une $f_j$-partie gagnante. Le suffixe a donc lui-même une valeur paire. Réinstaller le préfixe de la partie initiale ne change pas cette valeur.

Si 0 joue une dernière fois en $x$, on utilise le préfixe témoin pour $j(x)$, puis le dernier coup prescrit et toute la suite de choix de 1. La conclusion est la même. Si 0 ne joue jamais, la partie est d’emblée une $f_i$-partie.

Ainsi, **une seule stratégie $f$ gagne depuis tout $X_0$**. La preuve s’applique mot pour mot au joueur 1 en remplaçant la parité paire par la parité impaire.

> [!METHODE]
> Le choix du plus petit indice est un moyen d’empêcher des changements incessants de stratégie. On a seulement besoin de reconnaître un suffixe commun avec une partie gagnante connue.

### Q2.16
> [!INDICATION]
> Les couleurs sont des entiers naturels. Déterminer toutes celles qui sont possibles quand le maximum vaut zéro.

#### Solution

Si $k=0$, chaque sommet a la couleur zéro. Toute partie a donc une limite supérieure nulle, qui est paire. Toutes les stratégies de 0 sont gagnantes sur l’arène et aucune stratégie de 1 ne gagne depuis un sommet. On peut prendre

$$
\boxed{R_0=S}.
$$

$$
\boxed{R_1=\varnothing}.
$$

Les deux joueurs peuvent choisir des coups légaux arbitraires.

### Q2.17
> [!INDICATION]
> Le joueur 1 peut réunir ses stratégies sur sa région gagnante. Que peut-on dire de toute continuation après un préfixe conforme à cette stratégie ?

> [!INDICATION]
> En un sommet du complément, chercher pour chacun des deux propriétaires quelles sorties vers la région de 1 permettraient de gagner depuis ce sommet.

#### Solution

Le sujet définit $U_1$ comme l’ensemble des sommets gagnants pour 1 et $U_0$ comme son complément. À ce stade, on ignore encore si 0 gagne depuis $U_0$. Par Q2.15 appliquée à 1, fixons une stratégie $g$ gagnante depuis tout $U_1$.

Montrons d’abord qu’une $g$-partie issue de $U_1$ reste dans $U_1$. Si elle atteint un sommet $y$, tout prolongement conforme à $g$ à partir de $y$ se raccorde au préfixe déjà joué. La partie ainsi formée est gagnante pour 1. Comme son préfixe fini ne compte pas pour la parité, le prolongement est gagnant depuis $y$. Cela vaut pour tout prolongement, donc $g$ gagne depuis $y$ et $y$ est dans $U_1$.

Prenons maintenant un sommet $x$ de $U_0$.

- **Si 1 est propriétaire**, une seule arête vers $U_1$ lui permettrait de gagner, en prenant cette arête puis en suivant $g$ sur $U_1$. Ce serait bien une stratégie positionnelle puisque le jeu ne reviendrait plus en $x$. Donc tous les successeurs de $x$ sont dans $U_0$.
- **Si 0 est propriétaire**, supposons que tous ses coups entrent dans $U_1$. Le joueur 1 gagnerait alors grâce à $g$, indépendamment du premier coup. Il existe donc au moins un successeur de $x$ dans $U_0$.

Chaque sommet conserve au moins un successeur dans le graphe induit $H$. Les intersections avec $S_0$ et $S_1$ donnent une partition des sommets restants. **Lorsque $U_0$ est non vide, le triplet demandé est une arène.**

> [!PIEGE]
> La définition de $U_0$ dit seulement que 1 n’y dispose pas d’une stratégie gagnante. En déduire dès maintenant la victoire de 0 reviendrait à supposer le résultat de la récurrence.

### Q2.18
> [!INDICATION]
> Si une stratégie de 1 gagnait dans $H$, essayer de la prolonger dans l’arène entière. Quelles consignes de Q2.17 utiliser en cas de sortie ?

> [!INDICATION]
> Lorsque la couleur maximale est présente dans $H$, isoler les sommets depuis lesquels 0 peut en forcer une visite. Regarder quels joueurs peuvent quitter le complément de cette zone.

> [!INDICATION]
> Pour contrôler la stratégie finale, séparer les parties selon le nombre de visites à la couleur maximale.

#### Solution

L’affirmation est immédiate pour $U_0$ vide. Supposons-le non vide. Par Q2.17, $H$ est une arène. On utilise l’hypothèse de récurrence sur le maximum des couleurs, avec $k$ pair.

**Aucun sommet de $H$ ne permet à 1 de gagner dans $H$.** Sinon, prenons une stratégie gagnante de 1 depuis l’un de ces sommets dans $H$. Complétons-la par $g$ sur $U_1$, où $g$ est la stratégie de Q2.17. Dans le jeu entier, une partie conforme qui reste dans $H$ est gagnée par hypothèse. Si elle sort, elle entre dans $U_1$ et y reste sous $g$. Son suffixe est alors gagnant pour 1, donc la partie entière aussi. Le sommet choisi appartiendrait à $U_1$, en contradiction avec sa présence dans $H$.

**Cas sans couleur $k$ dans $H$.** Le maximum des couleurs de $H$ est alors strictement inférieur à $k$. La récurrence fournit des stratégies positionnelles gagnantes sur deux régions couvrant $H$. Celle de 1 est vide d’après ce qui précède. Le joueur 0 gagne donc partout dans $H$. La stratégie obtenue convient dans le jeu initial, puisque 0 choisit ses coups dans $H$ et que 1 n’en a aucune sortie.

**Cas où la couleur $k$ est présente.** Notons $K$ l’ensemble des sommets de $H$ de couleur $k$. Calculons l’attracteur dans $H$, en ne tenant compte que des arêtes de cette arène. Posons

$$
B=\operatorname{Attr}_H(K).
$$

$$
C=U_0\setminus B.
$$

Par la propriété du complément de l’attracteur vue en Q2.6.2, tous les coups disponibles dans $H$ pour 0 depuis $C$ restent dans $C$. Le joueur 1, lui, a toujours au moins un coup qui y reste. Si $C$ est non vide, il définit donc une arène, et toutes ses couleurs sont strictement inférieures à $k$.

Une éventuelle stratégie gagnante de 1 dans le jeu induit sur $C$ y maintiendrait le jeton même en jouant dans $H$, puisque 0 ne pourrait pas en sortir. Elle gagnerait donc dans $H$, ce qui a été exclu. La récurrence appliquée au jeu sur $C$ fournit ainsi une stratégie de 0 gagnante sur tout $C$.

On fixe les coups de 0 dans $H$ par la règle suivante.

| Position | Coup choisi par le joueur 0 |
|---|---|
| Dans $C$, si cet ensemble est non vide | Suivre la stratégie du jeu induit sur $C$ |
| Dans $B\setminus K$ | Descendre le rang d’attraction vers $K$ |
| Dans $K$ | Choisir un successeur quelconque de $H$ |

Ces trois consignes s’appliquent sur des ensembles disjoints. Les coups ainsi choisis restent dans $H$ et les coups de 1 aussi, par Q2.17. Deux possibilités épuisent toutes les parties.

1. **Il y a une infinité de visites de $K$.** La plus grande couleur récurrente est $k$, donc 0 gagne.
2. **Il n’y a qu’un nombre fini de visites de $K$.** Prenons un instant après lequel $K$ n’est jamais visité. Toute présence dans $B$ à partir de cet instant imposerait une visite de $K$ par descente stricte du rang. Toute la suite se joue donc dans $C$. Elle est gagnée par la stratégie de récurrence, et le préfixe ne change rien à la victoire. Si $C$ est vide, ce deuxième cas est impossible.

On a construit **une stratégie positionnelle du joueur 0 gagnante depuis tout $U_0$ dans le jeu initial**.

> [!METHODE]
> Dans une preuve par sous-arènes, préciser à chaque étape qui pourrait en sortir. Ici, 1 ne peut sortir de $H$. Dans $H$, c’est 0 qui ne peut sortir de $C$. Ces deux propriétés interviennent à des moments différents de la preuve.

### Q2.19
> [!INDICATION]
> Dans la preuve précédente, repérer le seul cas de partie où intervient la parité de $k$. Reprendre le raisonnement en donnant la priorité au joueur qui gagne ce cas.

#### Solution

Pour $k$ pair, Q2.15 donne une stratégie de 1 sur $U_1$ et Q2.18 une stratégie de 0 sur son complément $U_0$. Les deux garanties couvrent donc l’arène.

Pour $k$ impair, c’est 1 qui gagne si la couleur maximale est revue indéfiniment. On commence cette fois par réunir les stratégies gagnantes de 0 sur sa région de gain individuel, grâce à Q2.15. Dans le complément, s’il est non vide, on reprend Q2.17 avec les rôles inversés. Le joueur 0 ne peut en sortir et n’y gagne depuis aucun sommet, car une stratégie gagnante s’étendrait par celle de sa région initiale.

Dans ce complément, on calcule l’attracteur de la couleur $k$ pour le joueur 1, avec un choix existentiel aux sommets de 1 et universel aux sommets de 0. Hors de cet attracteur, les couleurs sont strictement inférieures à $k$ et aucun sommet ne peut être gagnant pour 0 dans le sous-jeu. La récurrence y donne la victoire à 1. La stratégie combinée de Q2.18 fonctionne alors pour 1. Si les visites à $k$ sont infinies, leur parité impaire lui donne la victoire. Sinon, la partie finit dans le sous-jeu gagné par récurrence.

Le rang initial a été établi en Q2.16 et les deux cas de l’hérédité sont prouvés. **Tout jeu de parité sur une arène finie est positionnel.**

### Q2.20
> [!INDICATION]
> Compter les choix à faire pour fixer les stratégies des deux joueurs simultanément. Quelle forme prend alors la partie depuis un sommet donné ?

> [!INDICATION]
> Pour tester une stratégie fixée de l’un des joueurs, supprimer ses autres choix dans l’arène. Utiliser Q2.19 pour savoir quels adversaires il suffit d’examiner.

> [!INDICATION]
> Une fois connue la région gagnée par chaque stratégie, examiner celle qui couvre le plus grand nombre de sommets.

#### Solution

**Évaluation d’un couple.** Une fois les deux stratégies fixées, chaque sommet possède un successeur désigné. En suivant ces successeurs à partir de $s$, on rencontre une première répétition en au plus $n$ coups. On mémorise les positions successives dans un tableau, ainsi que le premier indice d’apparition de chaque sommet. Quand un sommet réapparaît, la suite entre ses deux occurrences forme le cycle qui se répétera indéfiniment.

Le maximum des couleurs sur ce cycle donne la valeur de la partie. Il suffit de relever sa parité. On dépense $O(n)$ opérations par départ, y compris l’initialisation des tableaux, soit $O(n^2)$ par couple de stratégies.

**Évaluation d’une stratégie.** Fixons le joueur $\ell$ et énumérons toutes ses stratégies $f$ en parcourant les choix de successeurs à ses sommets. Pour chacune, initialisons un ensemble $Y_\ell(f)$ à $S$. Pour chaque stratégie positionnelle adverse, évaluons le couple pour les $n$ départs et retirons de $Y_\ell(f)$ les départs perdants. L’ensemble final contient les sommets d’où $f$ gagne contre tout adversaire positionnel.

Pour justifier ce test, construisons l’arène où le seul coup autorisé à chaque sommet de $\ell$ est celui de $f$, en conservant tous les coups adverses. Chaque sommet conserve au moins un successeur. Si une partie conforme à $f$ fait perdre $\ell$ depuis $s$, son unique stratégie dans cette arène n’est pas gagnante depuis $s$. Q2.19 y donne donc à l’adversaire une stratégie positionnelle gagnante depuis $s$. Elle figure parmi les stratégies énumérées et élimine $s$. Inversement, tout départ éliminé fournit bien une partie perdante pour $f$. Ainsi $Y_\ell(f)$ décrit la garantie de $f$ contre **toutes les parties compatibles**.

**Choix d’une stratégie commune.** Pour chaque joueur, calculer la réunion

$$
R_\ell=\bigcup_f Y_\ell(f).
$$

Garder aussi une stratégie $f_\ell$ pour laquelle le nombre de départs conservés est maximal. En effet, Q2.19 assure l’existence de deux stratégies communes gagnant sur des régions qui couvrent l’arène. Par Q2.2, un sommet de $R_\ell$ ne peut figurer dans la région de l’adversaire. La stratégie commune du joueur $\ell$ atteint donc toute la réunion. Un ensemble $Y_\ell(f)$ de cardinal maximal est nécessairement cette réunion. **On renvoie les deux régions et les deux stratégies ainsi retenues.**

**Complexité.** Un couple de stratégies choisit une arête sortante à chacun des $n$ sommets. Chaque sommet a au plus $n$ successeurs. Si $N$ est le nombre de couples, on a

$$
N=\prod_s|\operatorname{Succ}(s)|.
$$

$$
N\le n^n.
$$

Une énumération pour chacun des deux joueurs ne fait que doubler le travail. La construction des choix et les opérations sur les ensembles sont absorbées par les $O(n^2)$ opérations d’évaluation par couple. Le temps total est $O(n^{n+2})$. Comme

$$
n^{n+2}=2^{(n+2)\log_2 n},
$$

on obtient **une complexité de la forme $2^{\theta(n)}$ avec $\theta(n)=O(n\log n)$**.

> [!PIEGE]
> L’exemple de Q2.1.2 montre que l’énumération des adversaires positionnels peut être trompeuse pour une condition de gain quelconque. La justification de ce dernier algorithme repose sur le théorème de Q2.19 appliqué à l’arène restreinte.

## Bilan

**Pour reconstruire un chemin**, conserver une information qui progresse strictement. En Q1.9, la distance pondérée peut augmenter sur une arête de poids négatif ou rester constante sur une arête de poids nul. C’est l’ordre de découverte qui garantit l’arrivée, tandis que l’égalité sur les coûts garantit l’optimalité.

**Pour construire une stratégie**, identifier qui choisit le prochain sommet. Un seul bon coup suffit chez le joueur que l’on cherche à faire gagner. Tous les coups doivent convenir chez son adversaire. Ce contraste explique à la fois les rangs d’attraction et les compteurs de Q2.7.

**Pour étudier les parties infinies**, préciser quelles visites comptent. Une première visite termine le travail en Q2.6. En Q2.12, il faut garantir un départ suivi d’un nouveau passage. En Q2.18, une infinité de visites à la plus grande couleur fixe le gagnant, et un nombre fini de telles visites renvoie à une arène de couleurs plus petites.

Pour reprendre le sujet sans aide, trois preuves sont particulièrement utiles à refaire. En Q1.10, justifier un test sans supposer que les distances existent. En Q2.13, trouver un entier qui ne croît jamais et diminue à chaque passage dans la cible. En Q2.15, expliquer pourquoi la priorité entre stratégies rend leurs choix compatibles à partir d’un certain instant.
