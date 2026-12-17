# École polytechnique MP — Informatique (option) 2000 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Première partie. Parties d’un ensemble

### Question 1

Une liste vide a pour cardinal zéro. Une cellule supplémentaire augmente de un le cardinal de sa queue. Le parcours suivant visite chaque cellule une fois, sans appeler de fonction de longueur.

```ocaml
let rec card = function
  | [] -> 0
  | _ :: suite -> 1 + card suite
;;
```

### Question 2

Si les deux têtes sont égales, cet indice appartient aux deux parties et on le supprime des deux entrées. Sinon, la plus petite tête est absente de l’autre liste, dont les éléments suivants sont encore plus grands. On produit cette tête et on avance dans sa liste. Si une liste est vide, toute la liste restante convient.

```ocaml
let rec delta p q =
  match p, q with
  | [], reste -> reste
  | reste, [] -> reste
  | x :: xs, y :: ys ->
      if x = y then delta xs ys
      else if x < y then x :: delta xs q
      else y :: delta p ys
;;
```

Chaque appel retire au moins un élément. Le résultat est trié, sans répétition, et le temps est **$O(m+n)$**.

### Question 3

Les indices à commuter sont exactement ceux de $P\mathbin{\triangle}Q$. Le programme les imprime dans l’ordre croissant. Pour la suite, isolons l’impression d’un indice.

```ocaml
let ecrire i =
  print_int i;
  print_string " "
;;

let rec afficher = function
  | [] -> print_newline ()
  | i :: suite -> ecrire i; afficher suite
;;

let test p q = afficher (delta p q);;
```

## Deuxième partie. Énumération des parties par incrément

### Question 4

Si $\ell$ est le premier indice absent, les bits $0$ à $\ell-1$ passent de 1 à 0 et le bit $\ell$ passe de 0 à 1. Les indices suivants restent en place. On partage la fin de la liste d’entrée.

```ocaml
let succ p =
  let rec retenue i reste =
    match reste with
    | x :: xs when x = i -> retenue (i + 1) xs
    | _ -> i :: reste
  in retenue 0 p
;;
```

La fonction effectue $\ell$ suppressions et une insertion, soit **$O(\ell+1)$** opérations, donc $O(\ell)$ pour $\ell\ge1$ et un temps constant quand $\ell=0$.

### Question 5(a)

La première partie qui dépasse $I_n$ est $[n]$, représentant $2^n$. Au lieu d’actionner cet indice extérieur, on revient directement de la dernière configuration à la configuration vide.

```ocaml
let test_incr n =
  let rec parcours p =
    let q = succ p in
    if q = [n] then test p []
    else (test p q; parcours q)
  in parcours []
;;
```

Pour $n=0$, le premier successeur est déjà $[0]$ et aucun indice n’est imprimé.

### Question 5(b)

Pour $0\le j<N$, le bit $j$ change tous les $2^j$ incréments. Sur le cycle des $2^N$ incréments, retour final inclus, il change $2^{N-j}$ fois. Le coût total est

$$\boxed{\sum_{j=0}^{N-1}2^{N-j}=2^{N+1}-2.}$$

La somme vide vaut zéro pour $N=0$.

## Troisième partie. Énumération des parties par un code de Gray

### Question 6(a)

La suite des commutations est

$$\boxed{T(4)=(0,1,0,2,0,1,0,3,0,1,0,2,0,1,0).}$$

### Question 6(b)

Les configurations successives sont données par le tableau.

| $i$ | $S_i$ | $i$ | $S_i$ |
|---:|:---|---:|:---|
| 0 | $\varnothing$ | 8 | $\{2,3\}$ |
| 1 | $\{0\}$ | 9 | $\{0,2,3\}$ |
| 2 | $\{0,1\}$ | 10 | $\{0,1,2,3\}$ |
| 3 | $\{1\}$ | 11 | $\{1,2,3\}$ |
| 4 | $\{1,2\}$ | 12 | $\{1,3\}$ |
| 5 | $\{0,1,2\}$ | 13 | $\{0,1,3\}$ |
| 6 | $\{0,2\}$ | 14 | $\{0,3\}$ |
| 7 | $\{2\}$ | 15 | $\{3\}$ |

### Question 7(a)

Pour $n=0$, $S_{2^0-1}=S_0=\varnothing$. Pour $n\ge1$, le mot $T(n)$ comporte deux fois $T(n-1)$ et une commutation de l’indice $n-1$. Chaque indice du mot répété intervient donc un nombre pair de fois. Il reste exactement **$S_{2^n-1}=\{n-1\}$**.

### Question 7(b)

Pour $n>0$, après $T(n)$ et la bascule de $n$, on a $S_{2^n}=\{n-1,n\}$. Les $2^n-1$ commutations suivantes sont celles d’un nouvel exemplaire de $T(n)$. Après $i$ commutations de cet exemplaire, leur effet net est précisément $S_i$, d’où

$$\boxed{S_{2^n+i}=S_i\mathbin{\triangle}\{n-1,n\}\qquad(0\le i<2^n).}$$

### Question 7(c)

Le cas $n=0$ se réduit à la partie vide, le cas $n=1$ donne $\varnothing,\{0\}$. Supposons $n\ge1$ et toutes les parties de $I_n$ présentes exactement une fois au premier bloc. D’après 7(b), le second bloc de rang $n+1$ leur ajoute $n$ en commutant aussi $n-1$. La transformation $P\mapsto P\mathbin{\triangle}\{n-1\}$ est sa propre inverse sur les parties de $I_n$. Le second bloc contient donc exactement les parties de $I_{n+1}$ qui contiennent $n$. Les deux blocs sont disjoints et couvrent toutes les parties. **L’énumération est bijective.**

### Question 8(a)

La fonction locale parcourt $T(n)$ dans son ordre récursif. Pour $n>0$, la question 7(a) donne le seul indice à commuter pour revenir à vide.

```ocaml
let test_gray n =
  let rec mot m =
    if m > 0 then (
      mot (m - 1);
      ecrire (m - 1);
      mot (m - 1))
  in
  mot n;
  if n > 0 then ecrire (n - 1);
  print_newline ()
;;
```

### Question 8(b)

Pour $N\ge1$, le mot comporte $2^N-1$ commutations et le retour en ajoute une, soit **$2^N$ mouvements**. Un parcours fermé de $L>0$ mouvements présente au plus $L$ états distincts puisque le dernier est le premier. Visiter $2^N$ états exige donc $L\ge2^N$. Le coût obtenu est minimal. Pour $N=0$, l’unique état est celui du départ, et le coût minimal est zéro.

### Question 9(a)

Notons $\nu_2(j)$ le nombre de facteurs 2 dans l’entier $j>0$. On a $t_i=\nu_2(i+1)$. En effet les positions d’un mot sont numérotées à partir de 1. Dans $T(n+1)$, la position centrale $2^n$ porte $n$. Les positions $j$ et $2^n+j$, avec $1\le j<2^n$, reprennent le mot $T(n)$ et ont la même valuation. Cela prouve l’identité par récurrence.

Écrivons les bits de $i$ sous la forme $b_j(i)$ et posons $g_j(i)=b_j(i)\mathbin{\mathrm{xor}}b_{j+1}(i)$, où $\mathrm{xor}$ vaut 1 lorsque les deux bits diffèrent. Si $k=\nu_2(i+1)$, le passage de $i$ à $i+1$ retourne exactement les bits $0,\ldots,k$. Le seul $g_j$ qui change est donc $g_k$. Puisque tous les $g_j(0)$ sont nuls, la configuration formée de ceux qui valent 1 est précisément $S_i$.

Si $i$ est impair, ses $k\ge1$ bits de poids faible valent 1, et son bit de rang $k$ vaut 0. Alors $g_0,\ldots,g_{k-2}$ sont nuls et $g_{k-1}=1$. Il vient **$t_i=1+\min(S_i)$**.

### Question 9(b)

La parité de $|S_i|$ est celle de $i$ puisque le cardinal change de un à chaque commutation. Pour $i$ pair, $\nu_2(i+1)=0$, donc $t_i=0$. Pour $i$ impair, appliquer 9(a). La différence symétrique avec le singleton réalise la commutation, que l’indice soit déjà présent ou non.

```ocaml
let gray p =
  if card p mod 2 = 0 then delta p [0]
  else match p with
    | i :: _ -> delta p [i + 1]
    | [] -> failwith "cardinal impair impossible"
;;
```

## Quatrième partie. Système défaillant

### Question 10

On relève d’abord les interrupteurs de $P\setminus Q$, puis on baisse ceux de $Q\setminus P$. Le cardinal descend jusqu’à $|P\cap Q|$, puis remonte jusqu’à $|Q|$. Il ne dépasse jamais $\max(|P|,|Q|)\le K$. Chacun des indices de la différence symétrique doit changer au moins une fois. Le programme utilise exactement ce nombre minimal de mouvements.

```ocaml
let rec difference p q =
  match p, q with
  | [], _ -> []
  | reste, [] -> reste
  | x :: xs, y :: ys ->
      if x = y then difference xs ys
      else if x < y then x :: difference xs q
      else difference p ys
;;

let test_sur p q =
  afficher (difference p q);
  afficher (difference q p)
;;
```

### Question 11(a)

Notons $s_{n,k}=\sum_{j=0}^k\binom nj$ avec $\binom nj=0$ pour $j>n$. On trouve

$$\boxed{\ell_{n,k}=s_{n,k}+\binom{n-1}{k}-1.}$$

Pour $n=1$, $k\ge1$, la formule donne 1. Pour $k=1$, le mot s’allonge de deux à chaque augmentation de $n$, donc $\ell_{n,1}=2n-1$, comme annoncé. Pour le passage de $(n,k+1),(n,k)$ à $(n+1,k+1)$, la définition donne $\ell_{n+1,k+1}+1=(\ell_{n,k+1}+1)+(\ell_{n,k}+1)$. Or $s_{n+1,k+1}=s_{n,k+1}+s_{n,k}$ et $\binom{n}{k+1}=\binom{n-1}{k+1}+\binom{n-1}k$. D’où la formule par récurrence sur $n$ pour tout $k\ge1$.

### Question 11(b)

Montrons par récurrence sur $n$, pour tout $k\ge1$, que le parcours visite toutes les parties autorisées, reste autorisé et termine en $\{n-1\}$. Pour $n=1$, il visite $\varnothing,\{0\}$. Au rang $n+1$, si la limite est 1, après $T(n,1)$ la configuration est $\{n-1\}$, puis les deux dernières commutations conduisent à $\varnothing$ et $\{n\}$. Ceci couvre tous les singletons et l’ensemble vide.

Pour une limite $k+1\ge2$, le premier mot $T(n,k+1)$ couvre les parties autorisées sans $n$ et finit en $\{n-1\}$. La bascule de $n$ donne $\{n,n-1\}$. Gardons $n$ présent. Sur les anciens indices, nous partons maintenant de l’état final de $T(n,k)$. Le mot inversé restitue dans l’ordre opposé tous ses états, car chaque commutation est sa propre inverse. On couvre donc les parties contenant $n$ et au plus $k$ anciens indices, avant de terminer en $\{n\}$. **L’ensemble des états visités est celui demandé**, même si le parcours peut répéter certains états.

### Question 12

Le paramètre booléen de la fonction locale choisit le sens. Pour la capacité 1, l’inverse commence par les deux derniers indices, dans l’ordre opposé. Pour une capacité supérieure, l’inverse commence par le mot qui était lu à rebours en fin de parcours. Par 11(b) la dernière configuration avant le retour vaut $\{n-1\}$.

```ocaml
let test_panne n k =
  let rec mot m capacite inverse =
    if m = 1 then ecrire 0
    else if capacite = 1 then (
      if inverse then (
        ecrire (m - 1); ecrire (m - 2); mot (m - 1) 1 true)
      else (
        mot (m - 1) 1 false; ecrire (m - 2); ecrire (m - 1)))
    else if inverse then (
      mot (m - 1) (capacite - 1) false;
      ecrire (m - 1);
      mot (m - 1) capacite true)
    else (
      mot (m - 1) capacite false;
      ecrire (m - 1);
      mot (m - 1) (capacite - 1) true)
  in
  if n > 0 && k > 0 then (
    mot n k false;
    ecrire (n - 1));
  print_newline ()
;;
```

Pour $N,K\ge1$, il imprime **$\ell_{N,K}+1$ indices** et ne franchit pas la capacité. Si $N=0$ ou $K=0$, aucun mouvement n’est nécessaire.

### Question 13

Soient $E$ et $O$ les nombres de parties autorisées de cardinaux respectivement pair et impair. Sur un parcours fermé non vide, les états avant chaque mouvement alternent entre les deux parités. Avec $L$ mouvements, il y a exactement $L/2$ positions de chaque parité. Pour toutes les visiter, $L\ge2\max(E,O)=E+O+|E-O|$.

Or $E+O=s_{N,K}$ et la relation de Pascal, sommée avec signes alternés, donne pour $N\ge1$

$$E-O=\sum_{j=0}^K(-1)^j\binom Nj=(-1)^K\binom{N-1}K.$$

En effet les deux sommes obtenues en décomposant $\binom Nj$ s’annulent terme à terme sauf à la dernière position. Donc **$L\ge s_{N,K}+\binom{N-1}K=\ell_{N,K}+1$**. Le programme de 12 atteint cette borne.
