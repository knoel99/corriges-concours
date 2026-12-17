# ENS MP-MPI — Informatique fondamentale 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/534b0ebdfd9c98efc7ef1aa379dee7271b216aef#diff-63824dc150156d35a72686792b2ab684694504d0db88e1d398828b1f93983dc0) |

## Présentation du sujet

L’épreuve de quatre heures porte sur la couverture minimale d’un graphe. Les six parties abordent successivement les propriétés de la couverture, le cas des arbres, les heuristiques d’approximation, la complexité paramétrée, puis deux constructions de noyaux. Les 37 questions suivent l’ordre de l’énoncé et leur repère d’origine figure dans chaque solution.

## Partie I

### Q1

#### Solution

*I.1.* Les arêtes sont $ab$, $bc$, $bd$ et $cd$. La paire d’arêtes disjointes $\{ab,cd\}$ forme un couplage de taille maximale sur quatre sommets et impose au moins deux sommets dans toute couverture. L’ensemble $\{b,c\}$ couvre les quatre arêtes.

Un indépendant prend au plus un sommet dans chacune des paires $\{a,b\}$ et $\{c,d\}$. L’ensemble $\{a,c\}$ atteint cette borne.

$$
\boxed{\tau(G)=2}
$$

$$
\boxed{\alpha(G)=2}
$$

$$
\boxed{\mu(G)=2}
$$

### Q2

#### Solution

*I.2.* Dans $K_n$, omettre deux sommets laisse leur arête sans couverture. Omettre un seul sommet convient.

$$
\boxed{\tau(K_n)=n-1}
$$

Dans $P_n$, les sommets pairs couvrent toutes les arêtes. Les arêtes $\{1,2\},\{3,4\},\ldots$ sont disjointes et imposent autant de sommets distincts dans toute couverture.

$$
\boxed{\tau(P_n)=\left\lfloor\frac n2\right\rfloor}
$$

Pour $n\ge3$, le cycle a $n$ arêtes et chaque sommet en couvre au plus deux. Pour atteindre la borne, prendre les sommets pairs et, si $n$ est impair, ajouter $n$ pour couvrir $\{n,1\}$.

Pour $n=2$, l’ajout de l’arête des extrémités de $P_2$ laisse le graphe simple à une seule arête. La formule vaut donc pour tout cycle défini dans le sujet, à partir de $n=2$.

$$
\boxed{\tau(C_n)=\left\lceil\frac n2\right\rceil}
$$

Dans $K_{a,b}$, la plus petite partie est une couverture. Associer chacun de ses sommets à un sommet distinct de l’autre partie donne autant d’arêtes disjointes.

$$
\boxed{\tau(K_{a,b})=\min(a,b)}
$$

### Q3

#### Solution

*I.3.* Un ensemble $X$ couvre le graphe si et seulement si aucune arête n’a ses deux extrémités dans $V(G)\setminus X$, autrement dit si ce complémentaire est indépendant. Les deux tailles étant complémentaires, minimiser la première revient à maximiser la seconde.

$$
\boxed{\tau(G)=|V(G)|-\alpha(G)}
$$

### Q4

#### Solution

*I.4.* Toute couverture doit rencontrer chaque arête d’un couplage. Les arêtes du couplage étant disjointes, chacune exige un sommet différent. En prenant un couplage maximum, on obtient

$$
\boxed{\tau(G)\ge\mu(G)}
$$

### Q5

#### Solution

*I.5.* Énumérer les sous-ensembles de sommets en décidant pour chacun des $n$ sommets s’il appartient au candidat. Pour chaque candidat, marquer ses sommets et parcourir le triangle supérieur de la matrice pour vérifier que chaque arête possède une extrémité marquée. Conserver le plus petit candidat accepté. Tous les ensembles couvrants sont examinés, et $V(G)$ est un candidat accepté. Les $2^n$ candidats coûtent chacun $O(n^2)$ à préparer et à vérifier.

$$
\boxed{T(n)=O(2^n n^2)}
$$

## Partie II

### Q6

#### Solution

*II.1.* Soit $S$ une couverture minimum. Si $u$ appartient à $S$, alors $v$ en est absent, car on pourrait sinon retirer $v$ et l’arête $uv$ resterait couverte.

Si $u$ est absent de $S$, l’arête $uv$ impose $v\in S$.

Remplacer $v$ par $u$ conserve la taille et couvre encore cette arête, la seule incidente à $v$. **Il existe donc une couverture minimum contenant $u$ et omettant $v$.**

### Q7

#### Solution

*II.2.* Pour les deux algorithmes, on suppose que la représentation fournie permet d’énumérer les éléments de $T[i]$ en $O(1+|T[i]|)$, par exemple grâce à une liste des voisins. Les quatre opérations en temps constant de l’énoncé ne garantissent pas ce parcours. Avec une simple table de présence et un compteur par sommet, tester toutes les paires pour construire les listes demanderait un temps quadratique.

On conserve des listes fixes $L$ des voisins initiaux et on utilise les ensembles $T$ pour maintenir les voisinages résiduels. Les sommets isolés restent dans le tableau.

```text
S ← ensemble vide
F ← file des sommets de degré résiduel 1
tant que F n’est pas vide
    v ← défiler F
    si taille(T[v]) = 1
        u ← l’unique élément de L[v] présent dans T[v]
        ajouter u à S
        pour chaque w dans L[u]
            si w appartient à T[u]
                retirer w de T[u]
                retirer u de T[w]
                si taille(T[w]) = 1
                    enfiler w dans F
renvoyer S
```

Le résidu est une forêt. Si $v$ est une feuille de degré un, II.1 s’applique dans sa composante et assure l’existence d’une couverture minimum du résidu contenant $u$. En retirer $u$ donne une couverture du nouveau résidu. Réciproquement, ajouter $u$ à toute couverture du nouveau résidu couvre les arêtes supprimées. Le minimum résiduel diminue donc d’exactement un à chaque ajout à $S$. La file contient tous les sommets de degré un, avec éventuellement des entrées devenues isolées. Lorsqu’elle se vide, le résidu est sans arête, car toute composante d’une forêt possédant une arête a une feuille de degré un. **L’ensemble renvoyé est une couverture minimum.**

L’initialisation parcourt $n$ sommets et $2(n-1)$ entrées d’adjacence. Les degrés décroissent, donc un sommet entre au plus une fois dans la file. On parcourt sa liste initiale au plus une fois pour identifier son voisin lorsqu’il est une feuille et au plus une fois lorsqu’on le choisit pour couvrir ses arêtes résiduelles. Chaque test d’appartenance et chaque mise à jour coûtent un temps constant. **Le temps total est $O(n)$.**

### Q8

#### Solution

*II.3.* Soit $r$ une racine et $F(v)$ l’ensemble des enfants de $v$. Inclure $v$ laisse le choix dans chaque sous-arbre enfant. Exclure $v$ impose d’inclure tous ses enfants. Les sous-arbres sont disjoints et leurs coûts s’additionnent.

$$
D_{\in}(v)=1+\sum_{w\in F(v)}D(w)
$$

$$
D_{\notin}(v)=\sum_{w\in F(v)}D_{\in}(w)
$$

$$
D(v)=\min\bigl(D_{\in}(v),D_{\notin}(v)\bigr)
$$

```text
procédure calculer(v, parent)
    avec ← 1
    sans ← 0
    pour chaque voisin w de v
        si w ≠ parent
            calculer(w, v)
            avec ← avec + D[w]
            sans ← sans + D_dedans[w]
    D_dedans[v] ← avec
    D_dehors[v] ← sans
    D[v] ← min(avec, sans)

choisir une racine r
calculer(r, aucun)
renvoyer D[r]
```

Chaque sommet reçoit un appel. Avec le coût d’énumération précisé en II.2, le travail hors appels récursifs est constant par sommet et par entrée d’adjacence. Il y a $2(n-1)$ entrées. **On obtient $\tau(T)=D(r)$ en temps $O(n)$.**

## Partie III

### Q9

#### Solution

*III.1.* À chaque itération, toute arête supprimée possède le sommet choisi pour extrémité. Comme le graphe résiduel ne contient plus d’arête à la fin, chaque arête initiale a ainsi rencontré un sommet de $S$. **L’ensemble $S$ est couvrant.**

### Q10

#### Solution

*III.2.* Pour $n\ge2$, prendre l’étoile $K_{1,n-1}$. Le sommet de la première partie joue le rôle de centre, même pour $n=2$. Ce sommet suffit à couvrir le graphe et l’existence d’une arête impose au moins un sommet. On peut choisir successivement les $n-1$ sommets de l’autre partie, car chacun reste de degré un jusqu’à son choix.

$$
\boxed{\frac{\mathrm{Heuristique}(K_{1,n-1})}{\mathrm{OPT}(K_{1,n-1})}\ge n-1}
$$

### Q11

#### Solution

*III.3.* Le dessin suivant donne une réalisation de $G_4$. Les occurrences d’un même sommet $a_i$ désignent le même sommet.

```text
Classe B^1                    Classe B^2

a1 --- b11                    a1 --- b21 --- a2
a2 --- b12                    a3 --- b22 --- a4
a3 --- b13
a4 --- b14

Classe B^3                    Classe B^4

a1 --- b31 --- a2             a1 --- b41 --- a2
        |                             / \
        a3                           a3 a4
```

$$
\boxed{\mathrm{OPT}(G_4)=4}
$$

$$
\boxed{\mathrm{Glouton}(G_4)=8}
$$

### Q12

#### Solution

*III.4.* La classe $B_n^1$ fournit $n$ arêtes disjointes, et $A_n$ couvre toutes les arêtes. Ainsi $\mathrm{OPT}(G_n)=n$.

Considérons une exécution qui choisit les sommets de $B_n$ par classe d’indice décroissant. Quand elle traite $B_n^k$, les classes d’indice supérieur ont disparu. Chaque sommet de $A_n$ a au plus un voisin par classe restante, donc a degré au plus $k$.

Chaque sommet encore présent dans $B_n^k$ a ses $k$ voisins initiaux, puisque $A_n$ reste intact. Les sommets des classes d’indice inférieur ont un degré strictement inférieur à $k$.

Le choix d’un sommet de $B_n^k$ est donc autorisé. Cette exécution sélectionne tout $B_n$, si bien que

$$
\frac{\mathrm{Glouton}(G_n)}{\mathrm{OPT}(G_n)}
\ge \frac{1}{n}\sum_{k=1}^n\left\lfloor\frac nk\right\rfloor
$$

Comme $\lfloor x\rfloor\ge x/2$ lorsque $x\ge1$, on obtient

$$
\frac{\mathrm{Glouton}(G_n)}{\mathrm{OPT}(G_n)}
\ge \frac12\sum_{k=1}^n\frac1k
$$

La somme harmonique diverge. **Le rapport n’est borné par aucune constante.**

### Q13

#### Solution

*III.5.* Le graphe final est le sous-graphe induit par $V(G)\setminus S$. Il n’a plus d’arête, donc $V(G)\setminus S$ est indépendant. L’équivalence établie en I.3 montre que **$S$ couvre $G$**.

### Q14

#### Solution

*III.6.* Les arêtes choisies forment un couplage $M$, car les deux extrémités d’une arête choisie sont aussitôt supprimées du résidu. Chaque arête contribue exactement deux sommets à $S$.

$$
|S|=2|M|
$$

D’après I.4, $|M|\le\tau(G)$. Ainsi

$$
\boxed{|S|\le2\,\mathrm{OPT}(G)}
$$

### Q15

#### Solution

*III.7.* Pour tout $n\ge1$, soit $H_n$ la réunion disjointe de $n$ arêtes. Une couverture minimum prend exactement une extrémité par arête. Toute exécution d’Approx sélectionne les deux extrémités de chaque arête.

$$
\boxed{\frac{\mathrm{Approx}(H_n)}{\mathrm{OPT}(H_n)}=2}
$$

Le rapport exclut toute constante $c<2$.

## Partie IV

### Q16

#### Solution

*IV.1.* Un budget négatif donne NON et un budget au moins égal à $n$ donne OUI. Pour $0\le k<n$, il suffit d’énumérer les ensembles de taille exactement $k$, car on peut compléter toute couverture plus petite en lui ajoutant des sommets. On teste chaque candidat par balayage de la matrice, en $O(n^2)$, et on accepte si l’un couvre le graphe. Le nombre de candidats est au plus $n^k$, et la génération de chaque candidat peut se faire en $O(n)$.

$$
\boxed{T(n,k)=O(n^{k+2})}
$$

### Q17

#### Solution

*IV.2.* Toute couverture de taille au plus $k$ contient $u$ ou $v$ pour couvrir $uv$.

Si elle contient $u$, le retirer donne une couverture de $G-\{u\}$ de taille au plus $k-1$. Le cas de $v$ est symétrique.

Réciproquement, une couverture de $G-\{u\}$ de taille au plus $k-1$ s’étend en ajoutant $u$, qui couvre les arêtes supprimées. Le même argument vaut pour $v$.

En notant $R(H,b)$ l’existence d’une couverture de $H$ d’au plus $b$ sommets, on a

$$
\boxed{R(G,k)\ \Longleftrightarrow\ R(G-\{u\},k-1)\ \lor\ R(G-\{v\},k-1)}
$$

### Q18

#### Solution

*IV.3.*

```text
fonction décider(G, k)
    si k < 0
        renvoyer NON
    chercher une arête uv de G
    si aucune arête n’est trouvée
        renvoyer OUI
    si k = 0
        renvoyer NON
    si décider(G − {u}, k − 1) renvoie OUI
        renvoyer OUI
    renvoyer décider(G − {v}, k − 1)
```

Les arrêts traitent exactement les budgets négatifs, les graphes sans arête et les budgets nuls avec au moins une arête. Dans les autres cas, l’équivalence de IV.2 et la décroissance du budget prouvent la correction par récurrence. L’arbre de recherche est binaire et de profondeur au plus $k$ pour un budget initial non négatif. Chaque nœud coûte $O(n^2)$, y compris la recherche d’une arête et la copie éventuelle de la matrice. On peut conserver les mêmes indices et mettre à zéro la ligne et la colonne du sommet supprimé.

$$
\boxed{T(n,k)=O(2^k n^2)}
$$

### Q19

#### Solution

*IV.4.* Les composantes sont des sommets isolés, des chemins et des cycles. Dans une composante non triviale ayant un sommet de degré un, on part de ce sommet et on poursuit sans revenir en arrière. Le degré maximal empêche toute bifurcation et toute entrée dans un cycle par un chemin extérieur. Le chemin obtenu s’arrête à une autre extrémité et contient toute la composante par connexité. Dans une composante dont tous les sommets ont degré deux, le parcours se referme en un cycle qui contient toute la composante.

Avec des listes de voisins, marquer les sommets parcourus, compter la taille $s$ de chaque composante et repérer si tous ses sommets ont degré deux. D’après I.2, ajouter $\lfloor s/2\rfloor$ pour un chemin (y compris un sommet isolé) et $\lceil s/2\rceil$ pour un cycle. Les minima s’additionnent sur les composantes. Comparer leur somme à $k$. Le parcours coûte **$O(n)$ avec les listes de voisins**, puisqu’il y a au plus $2n$ entrées.

Avec la seule matrice imposée par l’énoncé, le coût est **$O(n^2)$**, et ce coût est nécessaire dans le pire cas. À budget nul, sur le graphe vide, toute paire non inspectée pourrait être l’unique arête et changer la réponse. Même si l’on exige un degré maximum exactement égal à deux, on obtient la même borne en partant d’un $P_3$ fixé, avec $k=1$, et en plaçant l’arête éventuelle entre deux des autres sommets.

### Q20

#### Solution

*IV.5.* Si une couverture contient $v$, son reste couvre $G-\{v\}$. Réciproquement, ajouter $v$ à une couverture de ce résidu couvre $G$.

Si la couverture omet $v$, elle contient tous les sommets de $N(v)$ pour couvrir les arêtes incidentes à $v$. En retirant ces $d(v)$ sommets, il reste une couverture de $G-N[v]$.

Réciproquement, ajouter $N(v)$ à une couverture de $G-N[v]$ couvre toutes les arêtes supprimées, y compris celles incidentes à $v$. Avec la notation $R$ de IV.2, les deux possibilités donnent

$$
\boxed{R(G,k)\ \Longleftrightarrow\ R(G-\{v\},k-1)\ \lor\ R(G-N[v],k-d(v))}
$$

### Q21

#### Solution

*IV.6.*

```text
fonction décider(G, k)
    si k < 0
        renvoyer NON
    calculer les degrés en parcourant la matrice de G
    si aucun sommet n’a un degré au moins 3
        renvoyer la décision par composantes de IV.4
    choisir v de degré d au moins 3
    r1 ← décider(G − {v}, k − 1)
    r2 ← décider(G − N[v], k − d)
    renvoyer r1 OU r2
```

On peut construire les listes de voisins pendant le balayage de la matrice. L’appel de IV.4 est alors linéaire après ce balayage. Les autres appels sont corrects par IV.5 et par récurrence sur le budget, avec rejet dès qu’il devient négatif.

Chaque nœud coûte $O(n^2)$ au plus, même si l’on copie la matrice. Pour tout budget entier $b$, le nombre de feuilles du sous-arbre correspondant est au plus $f(b+3)$, où $f$ est celle de l’énoncé. Pour $b<0$, le nœud est une feuille et $f(b+3)=1$. Un appel terminal à budget non négatif vérifie aussi la borne.

Sinon, les budgets fils sont $b-1$ et $b-d$. La fonction $f$ est croissante au sens large par sa récurrence et $d\ge3$. La somme des bornes des deux fils est donc au plus

$$
f(b+2)+f(b)=f(b+3)
$$

Comme chaque nœud interne a deux fils, le nombre total de nœuds est inférieur à deux fois le nombre de feuilles. La borne admise sur $f(k+3)$ donne

$$
\boxed{T(n,k)=O(1{,}4656^{k} n^2)}
$$

## Partie V

### Q22

#### Solution

*V.1.* Soit $(G',k')$ le noyau calculé en temps polynomial, et posons $n'=|V(G')|$. Lorsque le seuil $f(k)$ est disponible en temps polynomial, on rejette si $n'>f(k)$, puisque le cas positif satisfait la borne de taille.

Si $n'\le f(k)$, on applique IV.1, en traitant directement les budgets négatifs et les graphes d’au plus un sommet. Pour $n'\ge2$ et $k'\ge0$, le coût de cette décision est majoré à partir de

$$
(n')^{k'+2}\le f(k)^{k+2}
$$

On peut obtenir la borne même sans calculer $f$. Par croissance, les $k$ tels que $f(k)\ge4$ forment un segment terminal dont le seuil, s’il existe, est une constante. Avant ce seuil, ou pour tout budget si ce segment est vide, un noyau positif a au plus trois sommets. Il suffit donc de rejeter les sorties à partir de quatre sommets et de décider directement sur les autres. À partir du seuil, IV.3 sur le graphe initial suffit, car

$$
2^k n^2\le\frac{4^k+n^4}{2}
$$

Le terme $4^k$ est dominé par $f(k)^{k+2}$ dans ce cas. Dans les deux régimes, pour un polynôme $P$ adapté, on obtient

$$
\boxed{T(n,k)=O\bigl(P(n)+f(k)^{k+2}\bigr)}
$$

### Q23

#### Solution

*V.2.* Un sommet isolé ne participe à aucune arête. Retirer $v$ d’une couverture de $G$ conserve la couverture des mêmes arêtes et toute couverture de $G-\{v\}$ couvre $G$. Ainsi **les deux graphes ont le même minimum**, et la réponse avec budget $k$ est préservée.

### Q24

#### Solution

*V.3.* Si une couverture omet $v$, elle contient tous ses voisins, donc au moins $k+1$ sommets. Toute couverture de taille au plus $k$ doit alors contenir $v$.

Retirer $v$ de cette couverture laisse une couverture de $G-\{v\}$ de taille au plus $k-1$. Réciproquement, ajouter $v$ à une couverture de $G-\{v\}$ couvre les arêtes incidentes à $v$.

**La suppression de $v$ avec décrémentation du budget préserve la réponse.**

### Q25

#### Solution

*V.4.* Calculer tous les degrés initiaux en parcourant la matrice. Maintenir un tableau de sommets actifs et leurs degrés courants. À chaque étape, balayer les $n$ indices pour repérer une règle applicable au budget courant, puis balayer la ligne du sommet supprimé pour décrémenter les degrés de ses voisins actifs. Le calcul initial coûte $O(n^2)$ et il y a au plus $n$ suppressions à $O(n)$ chacune. La matrice réduite peut être extraite en $O(n^2)$.

$$
\boxed{T(n)=O(n^2)}
$$

### Q26

#### Solution

*V.5.* À l’arrêt, aucune règle ne s’applique. Pour tout $v\in V(G')$, on a donc

$$
1\le d_{G'}(v)
$$

$$
d_{G'}(v)\le k'
$$

Supposons que $C$ couvre $G'$ et ait au plus $k'$ sommets. Chaque arête est incidente à un sommet de $C$, d’où

$$
|E(G')|\le\sum_{v\in C}d_{G'}(v)
$$

$$
\sum_{v\in C}d_{G'}(v)\le(k')^2
$$

Tout sommet hors de $C$ a au moins un voisin, qui doit être dans $C$. Il y a donc au plus $\sum_{v\in C}d_{G'}(v)$ sommets hors de $C$. On obtient les deux bornes requises.

$$
\boxed{|E(G')|\le(k')^2}
$$

$$
\boxed{|V(G')|\le k'+(k')^2}
$$

### Q27

#### Solution

*V.6.* Les règles préservent l’équivalence des instances et le budget ne croît pas. Le résultat de V.4 assure un temps polynomial. Si l’instance initiale est positive, l’instance finale l’est aussi, donc $k'\ge0$. Par V.5,

$$
|V(G')|\le k'+(k')^2
$$

$$
k'+(k')^2\le k+k^2
$$

Pour un budget initial négatif, on peut immédiatement retourner l’instance négative $(\varnothing,k)$. **On obtient un noyau de taille $k^2+k$ pour les budgets non négatifs.**

## Partie VI

### Q28

#### Solution

*VI.1.* Les arêtes du dessin sont $ab$, $bc$, $cd$, $de$, $ea$ et $ce$. Le système OLNEEC est

$$
x_a+x_b\ge1
$$

$$
x_b+x_c\ge1
$$

$$
x_c+x_d\ge1
$$

$$
x_d+x_e\ge1
$$

$$
x_e+x_a\ge1
$$

$$
x_c+x_e\ge1
$$

Pour chacun des cinq sommets $v$, on ajoute la contrainte

$$
x_v\in\{0,1\}
$$

Pour obtenir la couverture minimale, minimiser la somme des cinq variables sous ces contraintes.

### Q29

#### Solution

*VI.2.* Toutes les coordonnées proposées appartiennent à $[0,1]$. On vérifie les contraintes d’arêtes dans l’ordre des vecteurs de l’énoncé.

| Vecteur | Admissibilité et justification | Taille |
| --- | --- | ---: |
| $(\tfrac12,\tfrac12,\tfrac12,\tfrac12,\tfrac12)$ | **Oui.** La somme vaut $1$ sur chaque arête. | $\tfrac52$ |
| $(\tfrac13,\tfrac13,\tfrac23,\tfrac23,\tfrac13)$ | **Non.** Sur $ab$ et $ae$, la somme vaut $\tfrac23$. | — |
| $(1,1,0,1,0)$ | **Non.** Sur $ce$, la somme vaut $0$. | — |
| $(1,0,1,1,0)$ | **Oui.** Chaque arête rencontre $\{a,c,d\}$. | $3$ |

### Q30

#### Solution

*VI.3.* Le vecteur constant égal à $1/2$ est admissible puisque chaque contrainte d’arête est saturée. Sa taille donne

$$
\boxed{\tau_f(G)\le\frac{|V(G)|}{2}}
$$

Pour $K_n$, la question I.2 donne $\tau(K_n)=n-1$. On en déduit

$$
\tau(K_n)-\tau_f(K_n)\ge\frac n2-1
$$

Le membre de droite tend vers l’infini. **Il n’existe pas de majorant uniforme de l’écart additif.**

### Q31

#### Solution

*VI.4.* Pour un sommet de $V_0$ et un sommet de $V_0\cup V_{1/2}$, la première coordonnée est strictement inférieure à $1/2$ et la seconde au plus égale à $1/2$. Leur somme est donc strictement inférieure à $1$, ce que la contrainte d’arête interdit pour deux sommets adjacents.

**$V_0$ est indépendant et n’a aucune arête vers $V_{1/2}$.**

### Q32

#### Solution

*VI.5.* Posons $C=V_{1/2}\cup V_1$. Son complément $V_0$ étant indépendant, $C$ couvre toutes les arêtes. Chaque sommet de $C$ porte une coordonnée d’au moins $1/2$, et les autres coordonnées sont non négatives. Ainsi

$$
\frac{|C|}{2}\le\tau_f(G)
$$

$$
\tau_f(G)\le\tau(G)
$$

$$
\boxed{|C|\le2\tau(G)}
$$

Calculer un optimum fractionnaire par l’algorithme polynomial admis, puis retenir les sommets de coordonnée au moins $1/2$, donne **une 2-approximation en temps polynomial**.

### Q33

#### Solution

*VI.6.* Les arêtes qui touchent $V_1$ sont couvertes par $V_1\subseteq S$.

Toutes les autres arêtes ont leurs deux extrémités dans $V_{1/2}$ par VI.4. Comme $S^*$ les couvre, elles sont couvertes par $V_{1/2}\cap S^*$, qui est inclus dans $S$. **L’ensemble $S$ couvre donc $G$.**

### Q34

#### Solution

*VI.7.* Posons $A=V_1\setminus S^*$ et $B=V_0\cap S^*$. Si $V_0\cup V_1$ est vide, $\varepsilon$ vaut zéro. Sinon, elle est la plus petite distance au seuil $1/2$ parmi les coordonnées hors de $V_{1/2}$.

$$
\varepsilon=\min_{v\in V_0\cup V_1}\left|x_v-\frac12\right|
$$

Le passage de $x$ à $y$ enlève $\varepsilon$ sur $A$ et l’ajoute sur $B$.

Les coordonnées de $A$ restent au moins égales à $1/2$ et celles de $B$ restent au plus égales à $1/2$. Toutes restent donc dans $[0,1]$.

Une arête sans extrémité dans $A$ conserve ou augmente la somme de ses coordonnées. Pour une arête ayant une extrémité dans $A$, si l’autre est dans $V_{1/2}\cup V_1$, les deux valeurs finales sont au moins égales à $1/2$.

Si l’autre extrémité est dans $V_0$, elle appartient nécessairement à $S^*$, puisque la première est hors de $S^*$. Elle est donc dans $B$ et les deux variations s’annulent. **Le vecteur $y$ satisfait toutes les contraintes de la relaxation.**

### Q35

#### Solution

*VI.8.* Avec les notations de VI.7, la variation de l’objectif est

$$
\sum_{v\in V(G)}(y_v-x_v)=\varepsilon\bigl(|B|-|A|\bigr)
$$

Elle est non négative, puisque $x$ est optimal et $y$ admissible.

Si $V_0\cup V_1$ est non vide, $\varepsilon>0$ et donc $|B|\ge|A|$. Sinon, $A$ et $B$ sont vides et cette inégalité vaut encore.

Or $S$ s’obtient en retirant $B$ de $S^*$ puis en ajoutant $A$. On a donc $|S|\le|S^*|$.

Comme VI.6 établit que $S$ est couvrant, **$S$ est une couverture minimum**.

### Q36

#### Solution

*VI.9.* La ligne 3 rejette si $\tau_f(G)>k$. Dans ce cas, $\tau(G)>k$ puisque le minimum fractionnaire minore le minimum entier. La ligne 4 rejette si $|V_{1/2}|>2k$. Les coordonnées étant non négatives, on a

$$
\tau_f(G)\ge\frac{|V_{1/2}|}{2}
$$

Un rejet à cette ligne implique encore $\tau_f(G)>k$. **Dans les deux cas, $\tau(G)>k$.**

### Q37

#### Solution

*VI.10.* Posons $H=G-V_0-V_1$. Par VI.8, il existe une couverture minimum contenant $V_1$ et évitant $V_0$. En lui retirant $V_1$, on obtient une couverture de $H$.

Inversement, toute couverture de $H$ s’étend à $G$ en lui ajoutant $V_1$, puisque VI.4 assure que toute arête hors de $H$ touche $V_1$. Ces deux constructions donnent

$$
\boxed{\tau(G)=|V_1|+\tau(H)}
$$

Avec la notation $R$ de IV.2, l’égalité donne

$$
\boxed{R(G,k)\ \Longleftrightarrow\ R(H,k-|V_1|)}
$$

Pour construire le noyau, on calcule l’optimum fractionnaire, forme $H$ et renvoie $(H,k-|V_1|)$ à la place de l’appel à la force brute. Le calcul est polynomial par l’hypothèse de la partie VI. Le nouveau budget est au plus $k$ et, si l’instance est positive, VI.9 donne $|V(H)|\le2k$. **On obtient un noyau de taille $2k$.**

## Bilan

Les couplages fournissent une borne inférieure et une 2-approximation. Sur les arbres, l’échange d’une feuille avec son voisin et la programmation dynamique donnent deux algorithmes linéaires. Pour les graphes généraux, le branchement borne la recherche en fonction du budget, tandis que les réductions locales et la relaxation linéaire donnent des noyaux de taille $k^2+k$ et $2k$.
