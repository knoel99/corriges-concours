# X MP — Informatique (option) 2001 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, relie trois problèmes par une même structure, l'arbre binaire complet ordonné. Le sujet propose un choix entre Caml et Pascal. Le corrigé utilise le Caml Light de l'énoncé, dont les vecteurs sont indicés à partir de zéro.

- La partie I (Q1 à Q4) part d'un parcours d'arbre et d'une propriété locale modulo 4. Elle aboutit à un dénombrement exact et à une moyenne sur tous les flots, y compris ceux qui échouent au dernier test.
- La partie II (Q5 à Q8) ramène une configuration géométrique à une récursion sur des intervalles de sommets. Elle demande d'abord de reconnaître une triangulation, puis de la convertir dans les deux sens.
- La partie III (Q9 à Q12) passe du dénombrement à la construction d'un objet de rang donné. L'épreuve utilise ensuite le résultat admis issu du théorème des quatre couleurs pour garantir l'arrêt d'une recherche exhaustive.

Q1, Q3a et Q5 permettent de fixer rapidement les invariants de taille. Soignez ensuite la convention gauche-droite en Q2, car elle détermine l'ordre étudié en Q4. Pour Q7 et Q8, un même dessin au brouillon peut servir à suivre les bornes des appels dans les deux sens. En fin d'épreuve, gardez du temps pour justifier l'unicité des rangs en Q10 et Q11, puis la terminaison en Q12.

## Partie I — Vérification de la compatibilité des flots

**Rappel de cours.** Le filtrage sur `Feuille` et `Interne (g, d)` donne les deux cas de la récurrence structurelle. Dans un parcours postfixe gauche-droite, on traite le fils gauche, puis le fils droit, puis leur parent. Les feuilles sont donc lues de gauche à droite, chacune au moment de sa visite.

Les valeurs sont les restes de division par 4. À chaque nœud, on peut réduire la somme des valeurs des fils, ce qui donne le même reste que la somme de toutes les feuilles du sous-arbre. Q2 utilise le parcours postfixe pour contrôler les valeurs intermédiaires. Q4 étudie le premier contrôle qui échoue.

### Q1

> [!INDICATION]
> Identifiez le cas de base dans le type `arbre`. Pour un nœud interne, repérez la contribution que doit apporter chacun des deux fils.

#### Solution

On reprend les types de l'énoncé en Caml Light.

```ocaml
type arbre = Feuille | Interne of arbre * arbre;;
type flot == int vect;;

let rec compte_feuilles = function
  | Feuille -> 1
  | Interne (g, d) -> compte_feuilles g + compte_feuilles d;;
```

Une feuille compte pour une unité. À un nœud interne, les feuilles des deux fils forment une partition des feuilles du nœud, d'où l'addition des deux comptes.

> [!METHODE]
> Sur un type récursif, écrivez d'abord la signification de la valeur renvoyée par l'appel courant. Ici, compter les feuilles du sous-arbre courant permet de combiner les deux résultats indépendamment de la profondeur du nœud.

### Q2

> [!INDICATION]
> Dans un même parcours, faites avancer un curseur sur le vecteur et calculez la valeur de chaque sous-arbre au retour de l'appel récursif.

> [!INDICATION]
> Le nœud courant ne peut être évalué qu'après ses deux fils. Rendez l'ordre des deux appels explicite et choisissez un mécanisme qui interrompt aussi les appels encore en attente.

#### Solution

Le flot est lu dans l'ordre des visites de feuilles. À chaque nœud interne, on calcule la valeur du fils gauche, puis celle du fils droit, puis le reste de leur somme.

```ocaml
exception Flot_incompatible;;

let compatible a (f : flot) =
  let indice = ref 0 in
  let rec valeur = function
    | Feuille ->
        let v = f.(!indice) in
        indice := !indice + 1;
        v
    | Interne (g, d) ->
        let vg = valeur g in
        let vd = valeur d in
        let v = (vg + vd) mod 4 in
        if v = 0 then raise Flot_incompatible else v
  in
  try
    let _ = valeur a in
    true
  with Flot_incompatible -> false;;
```

À l'entrée d'un appel à `valeur`, `indice` désigne la prochaine case à lire. Si l'appel réussit, il a lu exactement les feuilles de son sous-arbre et renvoie la valeur de sa racine selon la récurrence de l'énoncé. La taille de `f` est égale au nombre de feuilles, donc chaque accès est valide. Une valeur nulle à un nœud interne lève l'exception, qui remonte directement à `compatible`. **Aucune addition modulo 4 n'est alors exécutée après celle qui a produit zéro.**

> [!PIEGE]
> En Caml, l'ordre d'évaluation des arguments d'une opération ne fournit pas le parcours demandé. Le calcul du fils droit doit dépendre d'un retour réussi du fils gauche. Le curseur désigne la prochaine case à lire et augmente seulement lors de la visite d'une feuille.

Dans l'exemple du préambule, le flot $[2,3,3,2,3]$ donne les valeurs $1$ et $1$ aux deux nœuds dont les fils sont des feuilles. Le nœud interne du sous-arbre droit, au-dessus du second, additionne alors $1$ et $3$. Son reste nul est détecté à la troisième addition et l'addition de la racine est abandonnée.

### Q3

> [!INDICATION]
> Pour a), écrivez la taille de l'arbre en fonction des nombres de feuilles de ses deux fils. Pour b), classez les couples de restes non nuls par reste de leur somme.

> [!INDICATION]
> Pour c), imposez l'un des couples admissibles. Demandez-vous comment les choix de flots sur les deux sous-arbres se combinent et pourquoi deux couples différents donnent des flots distincts.

#### Solution

**a)** Notons $I(a)$ le nombre de nœuds internes et $L(a)$ le nombre de feuilles. Pour une feuille, $I(a)=0$ et $L(a)=1$. Si $a=(g,d)$, l'hypothèse de récurrence sur les deux fils donne

$$I(a)=1+(L(g)-1)+(L(d)-1)$$

Comme $L(a)=L(g)+L(d)$, on obtient **$n-1$ nœuds internes** pour $a\in A_n$.

**b)** Les racines des deux fils ont chacune une valeur dans $\{1,2,3\}$. Voici les couples ordonnés de valeurs non nulles qui donnent chaque reste modulo 4.

| Valeur $f(a)$ | Couples $(f(g),f(d))$ |
| --- | --- |
| $1$ | $(2,3)$ et $(3,2)$ |
| $2$ | $(1,1)$ et $(3,3)$ |
| $3$ | $(1,2)$ et $(2,1)$ |

**c)** Pour une feuille et une valeur $v\in\{1,2,3\}$, le seul flot voulu est le singleton $[v]$. À un nœud interne, chaque couple $(u,w)$ du tableau fournit $F(g,u)F(d,w)$ flots en concaténant les deux flots des fils. Les deux couples admissibles définissent des classes disjointes. Si $g$ a $p$ feuilles et $d$ en a $q$, chaque classe a par récurrence $2^{p-1}2^{q-1}$ éléments, quelle que soit la valeur $v$ prescrite. Comme $p+q=n$, il vient

$$\boxed{F(a,v)=2^{n-1}}$$

En sommant sur les trois valeurs possibles de la racine, on obtient **$3\cdot 2^{n-1}$ flots compatibles avec $a$**.

> [!METHODE]
> L'invariant de dénombrement le plus simple porte sur une valeur **fixée** à la racine. Cette contrainte laisse exactement deux choix à chaque nœud interne. Le même tableau de couples servira à transformer un entier en flot en Q11.

Pour vérifier un petit cas, prenez un arbre à deux feuilles. Parmi les neuf couples de feuilles, trois ont pour somme zéro modulo 4. Les six autres se répartissent en trois classes de deux couples selon la valeur de la racine.

### Q4

> [!INDICATION]
> Repérez le premier nœud interne visité. Quels types d'objets peuvent être ses fils, puisqu'aucune addition n'a encore eu lieu ?

> [!INDICATION]
> Si la première addition réussit, essayez de remplacer ce premier calcul par une feuille déjà munie du résultat. Reliez les flots de l'arbre contracté aux flots de l'arbre initial.

> [!INDICATION]
> Pour la moyenne, un flot qui conduit à $m$ additions peut être compté une fois à chacun des seuils atteints de $1$ à $m$. Cherchez la probabilité d'atteindre un seuil en répétant la contraction.

#### Solution

**a)** Pour $n\ge 2$, le premier nœud interne rencontré dans le parcours postfixe a deux feuilles pour fils. Un fils interne serait visité avant lui. Sa somme modulo 4 vaut zéro exactement pour les couples de valeurs $(1,3)$, $(2,2)$ et $(3,1)$. Les $n-2$ autres feuilles sont libres. Ainsi

$$\boxed{\nu_1(a)=3^{n-1}}$$

**Cette valeur est indépendante de la forme de l'arbre.**

**b)** On remplace le premier nœud interne et ses deux feuilles par une unique feuille. L'arbre $a'$ ainsi obtenu a $n-1$ feuilles. Si la première addition réussit, on attribue à la nouvelle feuille la valeur non nulle issue de cette addition. Les autres valeurs de feuilles sont conservées dans leur ordre. Les nœuds internes restants sont visités dans le même ordre et calculent les mêmes valeurs dans $a'$ que dans $a$.

Réciproquement, tout flot incompatible sur $a'$ arrêté à sa $(k-1)$-ième addition possède exactement deux antécédents sur $a$. On remplace la valeur de la feuille ajoutée par l'un des deux couples qui donnent cette valeur dans le tableau de Q3. Pour $2\le k\le n-1$, on obtient donc

$$\nu_k(a)=2\nu_{k-1}(a')$$

Si l'on pose les effectifs à zéro au-delà du nombre d'additions possible, la relation vaut aussi pour $k>n-1$.

Après $k-1$ contractions, l'arbre a $n-k+1$ feuilles. L'application de a) à cet arbre donne, pour $1\le k\le n-1$,

$$\boxed{\nu_k(a)=2^{k-1}3^{n-k}}$$

**c)** Une $k$-ième addition a lieu exactement si aucune des $k-1$ premières n'a produit zéro, pour $1\le k\le n-1$. La probabilité d'un arrêt sur zéro à l'addition $j$ vaut $\nu_j(a)/3^n$, soit $\frac{1}{3}(\frac{2}{3})^{j-1}$. Par complément et sommation géométrique,

$$\mathbb P(N_+(a,f)\ge k)=\left(\frac{2}{3}\right)^{k-1}$$

Chaque flot contribue à cette somme de probabilités une fois pour chaque addition effectivement exécutée. On a donc

$$\mathbb E[N_+(a,f)]=\sum_{k=1}^{n-1}\left(\frac{2}{3}\right)^{k-1}$$

$$\boxed{\mathbb E[N_+(a,f)]=3\left(1-\left(\frac{2}{3}\right)^{n-1}\right)}$$

La formule donne zéro pour une feuille et **la moyenne tend vers $3$ additions** quand $n$ tend vers l'infini.

> [!PIEGE]
> L'addition d'indice $n-1$ peut être exécutée par un flot compatible ou par un flot dont le premier échec est à la racine. Quand on utilise $\nu_k$ pour calculer la moyenne, la contribution des flots compatibles s'ajoute au terme des incompatibles. Quand on compte les seuils atteints, ces deux cas sont déjà inclus.

Pour $n=2$, l'unique addition est exécutée dans tous les cas. Pour $n=3$, la première est toujours exécutée et la seconde l'est exactement lorsque la première fournit un reste non nul, ce qui arrive pour deux tiers des flots. Ces cas permettent de contrôler le point de départ et le dernier terme de la somme.

## Partie II — Triangulation des polygones

**Rappel de cours.** Une corde d'un polygone convexe partage le bord en deux chaînes. Leurs sommets intérieurs se trouvent de part et d'autre de la corde. Une autre corde la coupe en son intérieur exactement quand ses deux extrémités se trouvent sur des chaînes opposées et sont distinctes des extrémités de la première.

Dans la représentation où le bord est déroulé, le segment $(i,j)$ se lit comme un intervalle. Le triangle attaché à sa base fournit un point de coupure. Concevez les deux conversions à partir de cette même décomposition.

### Q5

> [!INDICATION]
> Notez séparément le nombre de cordes et le nombre de faces. Que change l'insertion d'une corde non sécante ? Combien de fois un côté du polygone et une corde seront-ils comptés si vous parcourez les bords des faces ?

#### Solution

Soit $p$ le nombre de cordes de la triangulation. Partant du polygone entier, on ajoute les cordes une à une. L'intérieur de chaque nouvelle corde est dans une seule face, qu'elle partage en deux. On obtient donc $p+1$ faces triangulaires. En comptant leurs côtés, chaque côté de $P_n$ est compté une fois et chaque corde deux fois, d'où

$$3(p+1)=n+2p$$

Ainsi, toute triangulation de $P_n$ comporte

$$\boxed{p(n)=n-3}$$

> [!METHODE]
> Le double comptage des côtés des faces fonctionne en distinguant les arêtes du bord, qui n'appartiennent qu'à une face, et les arêtes intérieures, qui séparent deux faces. Retrouvez sur le triangle puis sur le quadrilatère la différence d'une corde et d'une face lorsque le nombre de sommets augmente d'une unité.

### Q6

> [!INDICATION]
> Appliquez d'abord le critère portant sur le nombre de cordes. Pourquoi faut-il différer la comparaison des paires jusqu'à ce que ce nombre soit connu ?

> [!INDICATION]
> Pour deux cordes dont les extrémités sont triées, traduisez leur alternance sur le bord du polygone par des inégalités strictes.

#### Solution

Les cordes $(i,j)$ et $(k,l)$ se coupent en leur intérieur exactement lorsque leurs extrémités alternent sur le bord. En effet, la première corde sépare le polygone en deux régions convexes bordées par les deux arcs du bord entre $i$ et $j$. La seconde traverse la première si ses extrémités se trouvent strictement sur des arcs différents. Avec $i<j$ et $k<l$, les deux ordres possibles sont $i<k<j<l$ et $k<i<l<j$.

On vérifie d'abord que la liste a exactement $n-3$ éléments, puis on teste les paires. Les segments sont déjà des cordes distinctes de $P_n$, par hypothèse.

```ocaml
type segment == int * int;;
type segments == segment list;;

let triangulation n (c : segments) =
  let se_coupent (i, j) (k, l) =
    (i < k & k < j & j < l) or (k < i & i < l & l < j)
  in
  let rec bon_nombre restant = function
    | [] -> restant = 0
    | _ :: suite -> restant > 0 & bon_nombre (restant - 1) suite
  in
  let rec ne_coupe_aucune corde = function
    | [] -> true
    | autre :: suite ->
        not (se_coupent corde autre) & ne_coupe_aucune corde suite
  in
  let rec sans_croisement = function
    | [] -> true
    | corde :: suite ->
        ne_coupe_aucune corde suite & sans_croisement suite
  in
  bon_nombre (n - 3) c & sans_croisement c;;
```

La vérification du cardinal examine au plus $n-2$ cellules. La double recherche est lancée uniquement pour une liste de $n-3$ éléments et examine au plus $(n-3)(n-4)/2$ paires. Le coût est **$O(n^2)$**. La correction résulte de Q5 et du critère admis dans l'énoncé.

> [!PIEGE]
> Deux cordes de même extrémité sont autorisées. Les cordes $(1,3)$ et $(2,4)$ se croisent dans un quadrilatère convexe. Dans un pentagone, $(1,3)$ et $(3,5)$ ont seulement une extrémité commune.

L'entrée peut contenir une quantité de cordes de l'ordre de $n^2$. Comparer toutes les paires avant d'examiner la taille pourrait donc prendre un temps de l'ordre de $n^4$. Le test du cardinal peut même s'arrêter dès la première corde en trop. Le contrôle des paires s'applique ensuite à une liste de taille linéaire.

### Q7

> [!INDICATION]
> Dans la liste des segments de l'exemple, recherchez le triangle qui contient $(1,8)$. Suivez ses deux autres côtés pour continuer la construction.

> [!INDICATION]
> Dans un sous-polygone de sommets consécutifs $i$ à $j$, décrivez ses deux descendants au moyen du troisième sommet du triangle incident à $(i,j)$. Que représente l'intervalle le plus court ?

#### Solution

**a)** La liste des segments donnée par l'énoncé permet de reconstruire l'arbre. Le triangle adjacent à $(1,8)$ a pour troisième sommet $6$. Les sous-arbres correspondent donc à $(1,6)$ et à $(6,8)$. En répétant la construction, on obtient l'arbre suivant, avec le fils gauche représenté en premier.

```text
(1,8)
|-- (1,6)
|   |-- (1,3)
|   |   |-- (1,2)
|   |   `-- (2,3)
|   `-- (3,6)
|       |-- (3,5)
|       |   |-- (3,4)
|       |   `-- (4,5)
|       `-- (5,6)
`-- (6,8)
    |-- (6,7)
    `-- (7,8)
```

**b)** On part du côté $(1,n)$. À un segment $(i,j)$ on associe la partie de la triangulation comprise entre ce segment et la chaîne de côtés de $i$ à $j$ par indices croissants. Si $j=i+1$, le segment donne une feuille. Sinon, dans le sous-polygone de sommets $i,i+1,\ldots,j$, le côté $(i,j)$ borde un unique triangle, de troisième sommet $k$ avec $i<k<j$. Ses deux autres côtés $(i,k)$ et $(k,j)$ donnent respectivement les fils gauche et droit. Les deux intervalles sont strictement plus courts, ce qui assure la terminaison. Le nombre de feuilles d'un appel sur $(i,j)$ est $j-i$ par récurrence, puisque les fils fournissent $k-i$ et $j-k$ feuilles. **À la racine, on obtient un arbre de $A_{n-1}$.**

**c)** La triangulation `t` contient tous les côtés et toutes les cordes. Dès que l'on trouve $k$ tel que $(i,k)$ et $(k,j)$ figurent dans la liste, c'est le sommet cherché. Un second candidat $k'$ avec $k<k'$ imposerait la présence de $(i,k')$ et de $(k,j)$, qui se croiseraient. Le sommet existe par **b)**, si bien que le balayage se termine avant $j$.

```ocaml
let triangle_arbre n (t : segments) =
  let rec contient segment = function
    | [] -> false
    | tete :: suite -> tete = segment or contient segment suite
  in
  let rec construire i j =
    if j = i + 1 then Feuille
    else
      let rec sommet k =
        if contient (i, k) t & contient (k, j) t then k
        else sommet (k + 1)
      in
      let k = sommet (i + 1) in
      Interne (construire i k, construire k j)
  in
  construire 1 n;;
```

> [!METHODE]
> Pour un appel sur l'intervalle des sommets $i$ à $j$, les candidats au troisième sommet sont strictement entre $i$ et $j$. On cherche un triangle dans la triangulation donnée et dans le sous-polygone courant. Un même segment intérieur est incident à deux triangles dans le polygone initial, d'où l'importance de l'intervalle.

Pour transcrire l'exemple sans le dessin des arcs, partez de la liste imprimée et vérifiez chaque branche avec les trois côtés du triangle correspondant. Les sept feuilles doivent se lire comme les sept côtés successifs du bord déroulé.

### Q8

> [!INDICATION]
> Imaginez que vous parcourez les feuilles dans l'ordre, en avançant d'un côté du bord à chaque feuille. Au retour d'un sous-arbre, quelle information pouvez-vous transmettre au parent pour qu'il connaisse les deux extrémités de sa base ?

#### Solution

À partir d'un sommet initial $i$, on code une feuille par $(i,i+1)$. Pour un nœud interne, on parcourt d'abord son fils gauche en partant de $i$. S'il se termine en $k$, on parcourt son fils droit en partant de $k$. S'il se termine en $j$, on ajoute le segment $(i,j)$. Un appel sur un sous-arbre à $m$ feuilles renvoie $j=i+m$. Au nœud interne, le triangle de sommets $i,k,j$ et les deux sous-polygones, éventuellement réduits à des côtés, remplissent la région entre $(i,j)$ et la chaîne de $i$ à $j$. Leurs intérieurs sont disjoints. Les intervalles des fils ont seulement $k$ en commun et le segment $(i,j)$ appartient au nœud parent. Chaque segment est ainsi produit une seule fois.

La fonction auxiliaire renvoie l'extrémité droite et la liste des segments construits, ajoutés à l'accumulateur.

```ocaml
let arbre_triangle a =
  let rec construire i sous_arbre segments =
    match sous_arbre with
    | Feuille ->
        let j = i + 1 in
        (j, (i, j) :: segments)
    | Interne (g, d) ->
        let (k, avec_gauche) = construire i g segments in
        let (j, avec_droite) = construire k d avec_gauche in
        (j, (i, j) :: avec_droite)
  in
  let (_, resultat) = construire 1 a [] in
  resultat;;
```

L'appel initial produit tous les côtés $(i,i+1)$, le côté $(1,n)$ et les cordes. Chaque nœud ou feuille est visité une fois, d'où un coût en $O(n)$.

> [!PIEGE]
> L'intervalle d'un sous-arbre à $m$ feuilles comporte $m$ côtés du bord déroulé et $m+1$ sommets. Si son premier sommet est $i$, le dernier est $i+m$. L'arbre réduit à un nœud interne et deux feuilles permet de vérifier ce décalage. Il doit donner les trois côtés d'un triangle.

Un parcours unique suffit. Le fils droit commence au sommet auquel le fils gauche a abouti. Le segment du père ferme alors l'intervalle obtenu, tandis que les deux intervalles des fils ne partagent que leur sommet de raccordement.

## Partie III — Les quatre couleurs

**Rappel de cours.** Une génération est une bijection entre un intervalle d'entiers et un ensemble fini. Montrer que l'algorithme produit un objet à chaque appel ne suffit pas. Il faut que chaque objet ait un rang et un seul. Pour un produit, la division euclidienne décompose un rang en deux coordonnées. Pour une union disjointe, il faut coder la composante ainsi que le rang dans cette composante.

La partie III applique ces principes aux arbres puis aux flots. La formulation issue du théorème des quatre couleurs est admise. Elle intervient uniquement lorsque la recherche d'un flot commun doit aboutir.

### Q9

> [!INDICATION]
> Pour le produit, rangez tous les objets par valeur de leur première coordonnée. De quelle taille est chaque bloc ?

> [!INDICATION]
> Pour l'union, essayez une concaténation des intervalles de rang. Lorsque les cardinaux coïncident, cherchez une alternance décidée par un seul bit du rang.

#### Solution

Notons $c$ et $c'$ les cardinaux respectifs de $E$ et $E'$.

**a)** Si le produit est vide, on prend la bijection vide. Sinon, pour $0\le k<cc'$, on note $q$ et $r$ le quotient et le reste de la division euclidienne de $k$ par $c'$. On pose

$$\boxed{\psi(k)=(\varphi(q),\varphi'(r))}$$

Les couples d'indices appartiennent à $\{0,\ldots,c-1\}\times\{0,\ldots,c'-1\}$. Le rang correspondant à $(q,r)$ vaut $c'q+r$, ce qui donne l'unicité et l'existence de chaque antécédent.

**b)** On place d'abord les éléments de $E$, avec $\psi(k)=\varphi(k)$ pour $0\le k<c$. On place ensuite les éléments de $E'$, avec $\psi(k)=\varphi'(k-c)$ pour $c\le k<c+c'$. Les deux blocs couvrent l'union et sont disjoints.

**c)** Pour chaque indice $i$ commun aux deux générations, posons

$$\psi(2i)=\varphi(i)$$

$$\psi(2i+1)=\varphi'(i)$$

Les rangs pairs couvrent $E$ une fois et les rangs impairs couvrent $E'$ une fois. **Le calcul d'une image utilise seulement la parité du rang et son quotient par $2$.**

> [!METHODE]
> Un quotient donne le numéro de bloc et le reste donne une position dans ce bloc quand tous les blocs sont de même taille. Pour des tailles variables, il faut repérer le bloc en soustrayant les tailles successives. Cette distinction se retrouve en Q10 à deux niveaux différents.

### Q10

> [!INDICATION]
> Classez les arbres à $n$ feuilles d'après la taille du fils gauche. Cernez les deux tailles possibles les plus petites avant de rédiger la somme générale.

> [!INDICATION]
> Pour décoder le rang, localisez d'abord la classe de taille correcte. À l'intérieur de cette classe, reconnaissez un produit cartésien et réutilisez la division euclidienne.

#### Solution

**a)** L'unique arbre à une feuille est `Feuille`.

$$\boxed{N_a(1)=1}$$

Pour $n\ge 2$, chaque arbre a un unique couple ordonné de sous-arbres. Si le sous-arbre gauche a $i$ feuilles, le sous-arbre droit en a $n-i$. Les choix sont indépendants pour $i$ fixé et les classes obtenues sont disjointes.

$$\boxed{N_a(n)=\sum_{i=1}^{n-1}N_a(i)N_a(n-i)}$$

Le tableau global `na` fourni par l'énoncé est indexé directement par le nombre de feuilles. La case zéro reste inutilisée et la case $n$ est accessible. On effectue les calculs dans le type `int`, pour les effectifs représentables.

```ocaml
let calcule_na n =
  na.(1) <- 1;
  for taille = 2 to n do
    let total = ref 0 in
    for i = 1 to taille - 1 do
      total := !total + na.(i) * na.(taille - i)
    done;
    na.(taille) <- !total
  done;;
```

Tous les termes lus pour calculer `na.(taille)` ont un indice inférieur à `taille`. Le calcul prend $\Theta(n^2)$ opérations arithmétiques pour $n$ grand.

**b)** On suppose `calcule_na` exécutée jusqu'à la taille demandée. On range les arbres par blocs successifs, dans l'ordre croissant de $i$, le nombre de feuilles à gauche. Chaque bloc a $N_a(i)N_a(n-i)$ éléments. On retire les tailles des blocs qui précèdent le rang demandé. Dans le bloc retenu, le quotient et le reste par $N_a(n-i)$ donnent respectivement les rangs des fils gauche et droit.

```ocaml
let rec int_arbre n k =
  if n = 1 then Feuille
  else
    let rec cherche_bloc i rang =
      let taille_droite = n - i in
      let nombre_droite = na.(taille_droite) in
      let taille_bloc = na.(i) * nombre_droite in
      if rang < taille_bloc then
        let gauche = int_arbre i (rang / nombre_droite) in
        let droite = int_arbre taille_droite (rang mod nombre_droite) in
        Interne (gauche, droite)
      else
        cherche_bloc (i + 1) (rang - taille_bloc)
    in
    cherche_bloc 1 k;;
```

La borne sur $k$ assure que la recherche atteint un bloc. Les deux appels récursifs portent sur des arbres plus petits. Par récurrence, ils réalisent chacun une bijection, et les constructions de Q9 combinent ces bijections en une **génération de $A_n$**.

Pour $n=4$, les tailles des fils peuvent être $(1,3)$, $(2,2)$ et $(3,1)$. Les classes contiennent respectivement deux, un et deux arbres. Un rang global parmi les cinq indique donc d'abord la classe, puis un rang local. C'est le rang local qui doit être divisé par le nombre de possibilités du fils droit.

> [!PIEGE]
> Dans `calcule_na`, quand vous calculez la case d'indice $m$, les deux indices utilisés dans chaque produit doivent appartenir aux cases déjà remplies. Le cas $m=1$ s'initialise directement.

### Q11

> [!INDICATION]
> Fixez la valeur de la racine. D'après Q3b, combien de choix reste-t-il pour les valeurs des deux fils d'un nœud interne ?

> [!INDICATION]
> Prenez un ordre déterministe pour les nœuds internes. Comment associer le rang à la suite de choix et comment retrouver cette suite en partant d'un flot compatible ?

#### Solution

Pour chaque valeur de racine $v$, on ordonne les deux couples de valeurs des fils donnés en Q3b. On associe à chaque nœud interne un bit qui choisit l'un des deux couples. En préordre (racine, gauche, droite), les $n-1$ bits sont lus du poids faible au poids fort dans l'écriture binaire de $k$, complétée par des zéros de poids fort si nécessaire. Chaque feuille reçoit la valeur qui lui a été imposée par son père, ou $v$ si l'arbre est réduit à une feuille.

On sépare le remplissage de la lecture des bits. Dans `ecrit`, `i` est le premier indice à remplir dans le sous-arbre courant et le résultat est le premier indice libre après ce sous-arbre.

```ocaml
let couple_racines valeur choix =
  match valeur with
  | 1 -> if choix = 0 then (2, 3) else (3, 2)
  | 2 -> if choix = 0 then (1, 1) else (3, 3)
  | _ -> if choix = 0 then (1, 2) else (2, 1);;

let flot_depuis_choix n a v prochain_choix =
  let f = make_vect n 0 in
  let rec ecrit sous_arbre valeur i =
    match sous_arbre with
    | Feuille ->
        f.(i) <- valeur;
        i + 1
    | Interne (g, d) ->
        let (vg, vd) = couple_racines valeur (prochain_choix ()) in
        let j = ecrit g vg i in
        ecrit d vd j
  in
  let _ = ecrit a v 0 in
  f;;

let int_flot n a v k =
  let rang_restant = ref k in
  let prochain_choix () =
    let bit = !rang_restant mod 2 in
    rang_restant := !rang_restant / 2;
    bit
  in
  flot_depuis_choix n a v prochain_choix;;
```

Par récurrence sur les sous-arbres, chaque sommet prend la valeur qui lui a été attribuée. La valeur d'une feuille est écrite directement. À un nœud interne, les valeurs des deux fils ont pour somme la valeur voulue modulo $4$. Toutes les valeurs sont dans $\{1,2,3\}$. Réciproquement, en évaluant un flot compatible de valeur $v$, on retrouve le bit de chaque nœud en identifiant le couple des valeurs de ses fils. Ainsi chaque flot correspond à une unique suite de bits. Les rangs de $0$ à $F(a,v)-1$ codent exactement toutes les suites de $n-1$ bits, puisque $F(a,v)=2^{n-1}$. **La génération est bijective** et produit un flot en $\Theta(n)$ opérations pour un rang représentable.

> [!METHODE]
> Distinguez l'ordre des décisions et l'ordre d'écriture du vecteur. On choisit les valeurs des fils avant de descendre dans leurs sous-arbres, puis on écrit une valeur quand on visite une feuille. Visiter le fils gauche avant le droit garantit l'ordre des cases, même si les choix internes sont pris du parent vers les enfants.

Un arbre à une seule feuille n'a aucune décision interne. Pour une racine de valeur $v$, son unique flot est $[v]$ et son unique rang est zéro. Plus généralement, les zéros de poids fort d'un rang correspondent à des choix internes au même titre que ses bits non nuls.

### Q12

> [!INDICATION]
> Énumérez systématiquement les flots compatibles avec l'un des deux arbres. Étudiez ce que la garantie d'existence impose à cette énumération avant qu'elle s'épuise.

> [!INDICATION]
> Pour le tirage des arbres, utilisez les générations de Q10. Demandez-vous quel intervalle de rangs donne un arbre uniformément distribué.

#### Solution

**a)** On énumère les flots compatibles avec $a$ en parcourant les trois valeurs de sa racine et, pour chacune, toutes les suites de choix de Q11. Un tableau de bits sert de compteur, la case $0$ portant le poids faible. L'incrément remet à zéro les bits à $1$ rencontrés jusqu'au premier bit à $0$. S'ils valaient tous $1$, le compteur est revenu à zéro et signale que la valeur de racine suivante doit être essayée. Pour un tableau vide, on traite l'unique suite vide, puis l'incrément signale la fin de l'énumération de cette racine.

```ocaml
let trouve_compatible n a b =
  let choix = make_vect (n - 1) 0 in
  let rec incremente i =
    if i = n - 1 then false
    else if choix.(i) = 0 then begin
      choix.(i) <- 1;
      true
    end
    else begin
      choix.(i) <- 0;
      incremente (i + 1)
    end
  in
  let rec cherche v =
    let position = ref 0 in
    let prochain_choix () =
      let i = !position in
      position := i + 1;
      choix.(i)
    in
    let f = flot_depuis_choix n a v prochain_choix in
    if compatible b f then f
    else if incremente 0 then cherche v
    else if v < 3 then cherche (v + 1)
    else failwith "Enumeration epuisee"
  in
  cherche 1;;
```

Chaque candidat est compatible avec $a$ par construction. Pour $n\ge 2$, le théorème admis dans l'énoncé, appliqué aux arbres associés à deux triangulations de $P_{n+1}$, garantit l'existence d'un candidat également compatible avec $b$. Pour $n=1$, les deux arbres sont des feuilles et le premier candidat convient. La bijection de Q11 garantit que l'énumération atteint un tel candidat en **au plus $3\cdot 2^{n-1}$ essais**, ce qui exclut la branche d'épuisement. Le compteur représente un rang par $n-1$ bits. La borne d'essais intervient uniquement dans la preuve.

**b)** On initialise le tableau des effectifs puis on tire deux rangs indépendants dans l'intervalle de génération des arbres à $n$ feuilles.

```ocaml
let quatre_couleurs n =
  calcule_na n;
  let nombre = na.(n) in
  let rang_a = random_int nombre in
  let rang_b = random_int nombre in
  let a = int_arbre n rang_a in
  let b = int_arbre n rang_b in
  trouve_compatible n a b;;
```

Les arbres sont tirés uniformément et indépendamment par la bijection de Q10b. **La fonction renvoie un flot compatible avec les deux arbres tirés.**

Pour voir la différence entre les deux tests, prenez $( (F,F),F )$ et $(F,(F,F))$, où $F$ représente une feuille. Le flot $[1,1,3]$ convient au premier arbre, car les sommes successives ont pour restes $2$ et $1$. Il échoue sur le second, dont le fils droit vaut zéro. Le flot $[1,1,1]$ convient aux deux.

> [!PIEGE]
> Un tirage indépendant des deux arbres peut donner deux fois le même arbre. La question demande deux tirages parmi tous les arbres à $n$ feuilles, sans condition de distinction. Les tirages portent sur les arbres. La terminaison de la recherche du flot s'obtient par énumération et par le résultat d'existence admis.

## Bilan

- **Parcours et récurrence structurelle.** Sur un arbre binaire complet, vérifiez d'abord les feuilles, puis le nœud construit à partir de deux sous-arbres. En Q2 et Q4, l'ordre effectif des appels compte autant que la relation locale qui calcule une valeur.
- **Coût moyen avec arrêt anticipé.** Pour une variable entière positive ou nulle, comptez les étapes effectivement atteintes. La moyenne devient une somme de probabilités de franchir des seuils, souvent plus simple à évaluer que la somme des durées pondérées.
- **Correspondance entre structures.** Pour convertir une triangulation en arbre ou l'inverse, notez ce que représente chaque appel. Ici, un intervalle de sommets se coupe en deux au troisième sommet du triangle de base. La même convention d'intervalle explique la feuille, la racine et l'ordre des descendants.
- **Génération indexée.** Une union disjointe se traite par blocs ou par alternance, un produit par quotient et reste. Pour une structure récursive, vérifiez que le rang détermine chaque choix et que tout objet permet de retrouver ces choix. Révisez Q9 à Q11 ensemble pour réutiliser ce raisonnement dans d'autres dénombrements d'arbres.
- **Arrêt de la recherche.** En Q12, la borne vient de la taille de l'espace des flots compatibles avec le premier arbre. La garantie de trouver une réponse vient de l'existence admise d'un flot commun.
