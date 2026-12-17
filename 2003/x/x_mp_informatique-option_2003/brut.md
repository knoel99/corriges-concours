# X MP — Informatique (option) 2003 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve « Routage dans un réseau arborescent » dure quatre heures. Ses dix-sept questions se répartissent en trois parties indépendantes. La première calcule le plus proche ancêtre commun à partir du tableau des pères. La deuxième construit un étiquetage infixe des arbres binaires complets et exploite la divisibilité par les puissances de deux. La troisième construit des étiquettes pour les arbres généraux en distinguant les fils lourds et légers.

Les programmes sont écrits en **OCaml**, avec les types ci-dessous. On note $h(a)$ la hauteur du sommet $a$, comme dans le sujet. Les coûts comptent les opérations élémentaires sur les entiers et les accès aux tableaux.

```ocaml
type vint = int array
type lint = int list
type vlint = lint array
```

## I. Fonctions élémentaires

### Q1

#### Solution

Les chaînes de $1$, $2$ et $5$ passent par $4$. Celles de $6$ et $7$ passent par $6$. Pour chaque paire, on prend le premier sommet de la chaîne du premier argument qui figure aussi dans la chaîne du second. La matrice $M$ de ces valeurs, avec les lignes et les colonnes dans l'ordre de $0$ à $7$, est

$$
M=\begin{pmatrix}
0&0&0&0&0&0&0&0\\
0&1&4&0&4&4&0&0\\
0&4&2&0&4&2&0&0\\
0&0&0&3&0&0&0&0\\
0&4&4&0&4&4&0&0\\
0&4&2&0&4&5&0&0\\
0&0&0&0&0&0&6&6\\
0&0&0&0&0&0&6&7
\end{pmatrix}
$$

### Q2

#### Solution

Chaque passage au père d'un sommet non racine fait baisser la hauteur d'une unité. Le nombre d'étapes jusqu'à $0$ est donc la hauteur cherchée.

```ocaml
let hauteur (pere : vint) a =
  let rec remonter sommet distance =
    if sommet = 0 then distance
    else remonter pere.(sommet) (distance + 1)
  in
  remonter a 0
```

Le coût est $\Theta(1+h(a))$.

### Q3

#### Solution

Chaque sommet autre que $0$ apparaît exactement une fois dans les listes de fils. En parcourant la liste d'un sommet, on inscrit ce sommet comme père de chacun de ses fils. La case $0$ garde la valeur d'initialisation.

```ocaml
let filsEnPere (fils : vlint) : vint =
  let pere = Array.make (Array.length fils) 0 in
  Array.iteri
    (fun a enfants -> List.iter (fun b -> pere.(b) <- a) enfants)
    fils;
  pere
```

Les $n$ listes contiennent au total $n-1$ entrées. Le coût est $\Theta(n)$.

### Q4

#### Solution

À hauteurs égales, on remonte les deux sommets simultanément. Tant qu'ils diffèrent, aucun des deux ne peut être ancêtre de l'autre. Le premier sommet commun rencontré a donc la plus grande hauteur parmi leurs ancêtres communs.

À hauteurs différentes, la hauteur d'un ancêtre commun est au plus la plus petite des deux hauteurs. On remonte donc le sommet le plus profond jusqu'à ramener les deux sommets au même niveau, puis on applique la fonction précédente.

```ocaml
let rec ppacMemeH (pere : vint) a b =
  if a = b then a
  else ppacMemeH pere pere.(a) pere.(b)

let ppac (pere : vint) a b =
  let rec remonter sommet ecart =
    if ecart = 0 then sommet
    else remonter pere.(sommet) (ecart - 1)
  in
  let ha = hauteur pere a in
  let hb = hauteur pere b in
  if ha > hb then ppacMemeH pere (remonter a (ha - hb)) b
  else ppacMemeH pere a (remonter b (hb - ha))
```

Le coût de $ppac$ est $\Theta(1+h(a)+h(b))$, calcul des hauteurs compris.

## II. Arbres binaires complets

### Q5

#### Solution

La racine est le seul sommet de hauteur $0$. À tout niveau $k<h$, chaque sommet a deux fils distincts, et chaque sommet du niveau suivant a un seul père. Ainsi $s_{k+1}=2s_k$, d'où

$$\boxed{s_k=2^k}$$

La somme de ces $h+1$ termes vaut

$$\boxed{n=2^{h+1}-1}$$

### Q6

#### Solution

Dans le parcours infixe, on visite le sous-arbre du premier fils, le sommet, puis le sous-arbre du deuxième fils. Les inégalités de l'énoncé imposent, par récurrence, que les étiquettes soient strictement croissantes dans cet ordre. Le parcours attribue donc successivement les entiers de $1$ à $n$. Pour l'arbre $B$ de la figure 1, l'ordre est $\langle 3,2,6,0,1,5,4\rangle$.

| Sommet $a$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\ell(a)$ | 4 | 5 | 2 | 1 | 7 | 6 | 3 |

### Q7

#### Solution

L'auxiliaire reçoit la première étiquette libre et renvoie la suivante après l'étiquetage du sous-arbre. Il visite le premier sous-arbre avant d'étiqueter sa racine, puis visite le deuxième sous-arbre. La suite des étiquettes dans l'ordre infixe est bien celle de Q6.

```ocaml
let etiquettes (fils : vlint) : vint =
  let etiq = Array.make (Array.length fils) 0 in
  let rec visiter a suivant =
    match fils.(a) with
    | [] ->
        etiq.(a) <- suivant;
        suivant + 1
    | [gauche; droite] ->
        let rang = visiter gauche suivant in
        etiq.(a) <- rang;
        visiter droite (rang + 1)
    | _ -> invalid_arg "arbre binaire complet attendu"
  in
  ignore (visiter 0 1);
  etiq
```

Chaque sommet est traité une fois. Le coût est $\Theta(n)$.

### Q8

#### Solution

Les deux fils existent pour $h\ge 1$. Les sous-arbres $B_a$ et $B_b$ contiennent chacun $2^h-1$ sommets. Ils reçoivent les étiquettes avant et après celle de la racine. Dans chacun de ces deux intervalles, le sommet à sa racine occupe à son tour la position médiane, puisque ses deux sous-arbres sont de même taille. Pour $h=1$, chacun de ces intervalles se réduit à une étiquette.

$$\boxed{\ell(0)=2^h}$$

$$\boxed{\ell(a)=2^{h-1}}$$

$$\boxed{\ell(b)=3\cdot 2^{h-1}}$$

### Q9

#### Solution

Tout sous-arbre complet de hauteur $k$ reçoit en parcours infixe un intervalle de la forme $[m+1,m+2^{k+1}-1]$, où $m$ est un multiple de $2^{k+1}$. Pour l'arbre entier, $m=0$. Si $k\ge 1$, le sommet à la racine de ce sous-arbre a pour étiquette $m+2^k$. Les décalages des intervalles des deux fils sont $m$ et $m+2^k$, tous deux multiples de $2^k$. Cela établit la propriété par descente, jusqu'aux feuilles.

Soit $c=ppac(a,b)$. Les étiquettes $p$ et $q$ appartiennent à l'intervalle du sous-arbre de racine $c$. Si $c$ est l'un des deux sommets, $r=\ell(c)$ est une extrémité de l'intervalle entre $p$ et $q$. Sinon, les sommets sont dans des sous-arbres de fils différents de $c$, donc leurs étiquettes encadrent $r$.

Si le sous-arbre de racine $c$ a pour hauteur $k$, son intervalle contient **un seul multiple de $2^k$**, à savoir $m+2^k$. Aucune autre étiquette comprise entre $p$ et $q$ ne possède donc un diviseur puissance de deux au moins aussi grand. **L'étiquette $r$ est l'unique entier demandé.**

### Q10

#### Solution

Si $p=q$, on renvoie cet unique entier. Sinon l'intervalle contient un entier pair, qui a un diviseur puissance de deux supérieur à celui de tout impair. Les entiers pairs de l'intervalle sont les doubles des entiers compris entre $\lceil p/2\rceil$ et $\lfloor q/2\rfloor$. Le doublement multiplie par deux le plus grand diviseur puissance de deux, ce qui conserve le maximum recherché.

```ocaml
let rec mu p q =
  if p = q then p
  else 2 * mu (p / 2 + p mod 2) (q / 2)
```

L'écart est au moins divisé par deux à chaque appel récursif. Le coût est $O(\log_2(q-p))$ pour $q-p\ge 2$, et $O(1)$ pour les écarts $0$ et $1$.

## III. Arbres généraux

### Q11

#### Solution

Les sous-arbres des fils forment, avec le sommet lui-même, une partition de son sous-arbre. On calcule donc les poids des fils avant d'additionner leurs contributions.

$$w[a]=1+\sum_{b\in\mathrm{fils}[a]}w[b]$$

```ocaml
let poids (fils : vlint) : vint =
  let w = Array.make (Array.length fils) 0 in
  let rec calculer a =
    let total =
      List.fold_left
        (fun somme b -> somme + calculer b)
        1 fils.(a)
    in
    w.(a) <- total;
    total
  in
  ignore (calculer 0);
  w

let gauchir (fils : vlint) (w : vint) : vlint =
  let reordonner = function
    | [] -> []
    | premier :: autres as enfants ->
        let lourd =
          List.fold_left
            (fun meilleur b -> if w.(b) > w.(meilleur) then b else meilleur)
            premier autres
        in
        lourd :: List.filter (fun b -> b <> lourd) enfants
  in
  Array.map reordonner fils
```

La comparaison stricte sélectionne le premier fils de poids maximal. Il est placé en tête, avec les autres fils dans leur ordre initial. Les deux fonctions sont de coût $\Theta(n)$, chaque liste de fils étant parcourue un nombre constant de fois.

### Q12

#### Solution

Soit $a$ léger et différent de la racine. Son père $b$ a un fils lourd $c$ distinct de $a$, de poids $w[c]\ge w[a]$. En comptant le père lui-même, on obtient

$$w[b]\ge 1+w[a]+w[c]$$

$$\boxed{w[b]>2w[a]}$$

Soit $L$ le nombre de sommets légers sur le chemin de $0$ à $a$, extrémités comprises. Ce chemin contient $L-1$ arêtes qui aboutissent à un sommet léger. Le passage sur chacune de ces arêtes divise le poids par un facteur strictement supérieur à deux. Le poids diminue aussi sur les autres arêtes. Si $L\ge 2$, il vient

$$n>2^{L-1}w[a]$$

Comme $w[a]\ge 1$, on en déduit

$$\boxed{L<1+\log_2 n}$$

Pour $L=1$, la même borne stricte vaut dès que $n>1$. Quand $n=1$, on a l'égalité. L'inégalité sur le poids du père s'applique aux seuls sommets légers non racines, car $pere[0]=0$.

### Q13

#### Solution

Au cours du parcours, le second paramètre de l'auxiliaire est le plus proche ancêtre léger du sommet courant, en comptant le sommet lui-même. Pour le premier fils, qui est lourd, ce paramètre donne la cime et est transmis tel quel. Pour tout autre fils, qui est léger, la cime est le père et le paramètre devient le fils.

```ocaml
let cimes (fils : vlint) : vint =
  let cime = Array.make (Array.length fils) 0 in
  let rec visiter a leger =
    match fils.(a) with
    | [] -> ()
    | lourd :: autres ->
        cime.(lourd) <- leger;
        visiter lourd leger;
        List.iter
          (fun b ->
            cime.(b) <- a;
            visiter b b)
          autres
  in
  visiter 0 0;
  cime
```

L'initialisation attribue à la racine la cime $0$ et le coût est $\Theta(n)$.

### Q14

#### Solution

Les poids des fils de $0$, dans l'ordre initial $6,4,3$, sont $2,4,1$. Les poids des fils de $4$, dans l'ordre initial $1,2$, sont $1,2$. Avec le réordonnancement de Q11, l'arbre $A'$ est donné par les listes suivantes.

| Sommet $a$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathrm{fils}[a]$ dans $A'$ | $\langle4,6,3\rangle$ | $\langle\rangle$ | $\langle5\rangle$ | $\langle\rangle$ | $\langle2,1\rangle$ | $\langle\rangle$ | $\langle7\rangle$ | $\langle\rangle$ |

Les rangs des fils commencent à $1$. La valeur $t2[a]$ compte les arêtes successives menant à des fils lourds à la fin du chemin vers $a$. L'étiquette s'obtient en ajoutant le couple des deux valeurs à l'étiquette de la cime, à partir de la liste vide à la racine.

| $a$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $t1[a]$ | 0 | 2 | 1 | 3 | 1 | 1 | 2 | 1 |
| $t2[a]$ | 0 | 0 | 2 | 0 | 1 | 3 | 0 | 1 |
| $\lambda(a)$ | $\langle\rangle$ | $\langle1,1,2,0\rangle$ | $\langle1,2\rangle$ | $\langle3,0\rangle$ | $\langle1,1\rangle$ | $\langle1,3\rangle$ | $\langle2,0\rangle$ | $\langle2,0,1,1\rangle$ |

### Q15

#### Solution

On parcourt l'arbre de la racine vers les feuilles en transmettant $t2[a]$. Pour le premier fils, on ajoute une unité. Pour les autres, on remet le compteur à zéro. La cime d'un sommet non racine est un ancêtre strict. Son étiquette est donc disponible quand on construit celle du sommet.

```ocaml
let etiquettes (fils : vlint) (cime : vint) : vlint =
  let etiquette = Array.make (Array.length fils) [] in
  let rec visiter a longueur =
    let traiter b rang longueur_b =
      etiquette.(b) <- etiquette.(cime.(b)) @ [rang; longueur_b];
      visiter b longueur_b
    in
    match fils.(a) with
    | [] -> ()
    | premier :: autres ->
        traiter premier 1 (longueur + 1);
        List.iteri (fun i b -> traiter b (i + 2) 0) autres
  in
  visiter 0 0;
  etiquette
```

Chaque concaténation a un coût linéaire en la longueur de l'étiquette construite. Avec la borne de Q17, le temps total est $O(n(1+\log_2 n))$.

### Q16

#### Solution

On lit les étiquettes par couples en partant de la racine. Pour un sommet lourd, le couple $(1,d)$ représente les $d$ arêtes de fils lourd qui séparent sa cime du sommet. Pour un sommet léger non racine, le couple $(i,0)$ représente l'arête du père vers son $i$-ème fils, avec $i\ge 2$. En partant du sommet cherché et en remontant de cime en cime, on atteint la racine, car toute cime d'un sommet non racine est un ancêtre strict. La définition de $\lambda$ range les couples dans l'ordre inverse de cette remontée. En suivant les couples depuis la racine, on parcourt donc les mêmes segments dans le sens descendant et on aboutit au sommet cherché.

```ocaml
let trouve (fils : vlint) (etiq : lint) =
  let rec suivre_lourds a longueur =
    if longueur = 0 then a
    else suivre_lourds (List.hd fils.(a)) (longueur - 1)
  in
  let rec lire a = function
    | [] -> a
    | 1 :: longueur :: suite -> lire (suivre_lourds a longueur) suite
    | rang :: 0 :: suite when rang >= 2 ->
        lire (List.nth fils.(a) (rang - 1)) suite
    | _ -> invalid_arg "étiquette mal formée"
  in
  lire 0 etiq
```

### Q17

#### Solution

**a)** Soit $L$ le nombre d'ancêtres légers de $a$, racine comprise. Par Q16, l'étiquette code le chemin de $0$ à $a$ en découpant ce chemin en arêtes isolées vers les fils légers et en suites maximales d'arêtes vers les fils lourds. Il y a $L-1$ arêtes du premier type. Toute suite lourde commence à un sommet léger, puisque la racine est légère et que les autres débuts de suites lourdes suivent une arête vers un sommet léger. Il y a donc au plus $L$ suites lourdes. Chaque élément du découpage coûte deux entiers.

$$|\lambda(a)|\le 4L-2$$

On obtient en particulier la **majoration demandée par $4L$**.

**b)** On compare $u$ et $v$ par couples et on conserve le plus long préfixe de couples identiques. Si l'une des listes s'arrête, ce préfixe est l'étiquette cherchée. Sinon, si les deux couples suivants ont la forme $(1,d)$ et $(1,e)$, on ajoute $(1,\min(d,e))$ au préfixe. Dans tous les autres cas, on renvoie le préfixe sans ajout.

## Bilan

Les trois constructions calculent le même plus proche ancêtre commun. La remontée par les pères utilise la hauteur des sommets. Dans l'arbre binaire complet, le parcours infixe traduit la recherche en un maximum de divisibilité. Dans l'arbre général, les fils légers bornent le nombre de segments à coder et le plus proche ancêtre commun se lit en comparant ces segments.
