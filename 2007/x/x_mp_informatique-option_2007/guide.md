# X MP — Informatique (option) 2007 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, étudie l'encodage de Reed–Solomon. Le message de longueur $k$ représente un polynôme $A$ et le mot codé contient ses valeurs aux $n$ points prescrits. Le sujet se concentre sur le calcul de ces valeurs. La redondance vient de l'inégalité $k<n$.

- **Partie I, Q1 à Q3**. L'algorithme de Horner fournit une première solution de coût $O(nk)$.
- **Partie II, Q4 à Q9**. On met en place les opérations sur les polynômes représentés par des listes, jusqu'à la division euclidienne.
- **Partie III, Q10 à Q13**. Karatsuba réduit le nombre de produits récursifs. La division rapide réemploie cette multiplication et effectue deux divisions de taille réduite.
- **Partie IV, Q14 à Q16**. Un arbre des sous-produits permet de partager le calcul des restes entre plusieurs points.

Les parties I à III peuvent se traiter indépendamment. Q1 à Q6 et Q10 offrent des entrées courtes. Pour Q12 et Q15, prévoir du temps pour vérifier les degrés, en particulier lorsque les tailles sont impaires. Les programmes sont en Caml, avec les coefficients de chaque polynôme rangés par degré croissant. On compte les opérations dans $\mathbb F_p$ à coût unitaire.

## Partie I — Codage de Reed-Solomon, première version

**Rappel de cours.** Dans $\mathbb F_p$, on représente chaque classe par un entier de $0$ à $p-1$. Quand un calcul intermédiaire est négatif, la fonction auxiliaire de réduction rétablit ce représentant. Horner repose sur la mise en facteur de $X$ après extraction du terme constant.

### Q1

> [!INDICATION]
> Que représente la queue de la liste si on la lit elle-même comme un polynôme ?

> [!INDICATION]
> Isoler le terme constant, puis mettre une puissance de $X$ en facteur dans les termes restants.

#### Solution

Si la liste est de la forme `a :: suite`, le polynôme s'écrit $U(X)=a+XU_1(X)$, où $U_1$ est représenté par `suite`. On évalue cette décomposition récursivement. On suppose `p` et `inv` disponibles comme dans l'énoncé.

```ocaml
type poly = int list;;

let reduire a =
  let r = a mod p in
  if r < 0 then r + p else r;;

let valeur (u : poly) x =
  let x = reduire x in
  let rec horner = function
    | [] -> 0
    | a :: suite -> (a + x * horner suite) mod p
  in
  horner u;;
```

Après réduction de $x$, chaque entier intermédiaire dans Horner est au plus $p(p-1)<2^{30}$.

Par exemple, sur $\mathbb F_7$, la liste `[3; 0; 2]` représente $3+2X^2$. Pour $x=-2$, la fonction travaille avec le représentant $5$. Les trois étapes, en remontant la récursion, donnent $2$, puis $3$ car $5\cdot 2$ laisse le reste $3$, puis $4$ car $3+5\cdot 3$ laisse le reste $4$.

> [!PIEGE]
> Le terme en tête de la liste est le terme constant. Un Horner qui accumule en lisant directement de la tête vers la queue évalue les coefficients dans l'ordre inverse de celui voulu.

### Q2

> [!INDICATION]
> Dans l'ordre de la liste des points, quelle opération doit-on faire subir au même message ?

#### Solution

On évalue le même polynôme en tous les éléments de la liste, dans leur ordre.

```ocaml
let rec codage alpha a =
  match alpha with
  | [] -> []
  | x :: suite -> valeur a x :: codage suite a;;
```

Pour le même message sur $\mathbb F_7$, les points `[0; 1; 2]` donnent `[3; 5; 4]`. Un point répété contribue autant de fois qu'il apparaît dans la liste.

> [!METHODE]
> Lorsqu'une transformation s'applique élément par élément, recopier la structure de la récursion sur la liste d'entrée conserve l'ordre.

### Q3

> [!INDICATION]
> Compter les opérations pour un coefficient dans Horner, puis compter les évaluations lancées.

#### Solution

Horner effectue au plus une multiplication et une addition dans $\mathbb F_p$ par coefficient de $U$. Pour un message de longueur $k$, **`valeur` coûte $O(k)$**. Comme `codage` effectue $n$ évaluations, **il coûte $O(nk)$**.

Si l'on note $\ell_U$ la longueur de la représentation donnée à `valeur`, c'est cette longueur qui borne son coût. Un coefficient de haut degré égal à zéro est tout de même lu et traité par ce programme. La liste des points impose bien $n$ appels, quel que soit le degré réel du message.

## Partie II — Polynômes

**Rappel de cours.** L'addition et la soustraction se font coefficient par coefficient. Multiplier par $X^e$ revient à préfixer la liste par $e$ zéros. La division euclidienne, elle, annule les plus hauts degrés en premier. Le coefficient dominant du diviseur est inversible parce que $\mathbb F_p$ est un corps.

### Q4

> [!INDICATION]
> Associer les deux coefficients de tête. Quand une liste est épuisée, interpréter ses coefficients manquants.

#### Solution

On additionne les coefficients de même rang. Dès qu'une liste est épuisée, le suffixe de l'autre est celui du résultat.

```ocaml
let rec addition u v =
  match u, v with
  | [], _ -> v
  | _, [] -> u
  | a :: us, b :: vs -> (a + b) mod p :: addition us vs;;
```

Il y a **$\min(\ell_U,\ell_V)$ additions** dans $\mathbb F_p$.

Par exemple, sur $\mathbb F_7$, l'addition de `[1; 3]` et `[6; 2; 4]` donne `[0; 5; 4]`. Le premier zéro est le terme constant et doit rester en place. Le suffixe `[4]` peut être réutilisé directement car une liste Caml est immuable.

### Q5

> [!INDICATION]
> Étudier séparément le cas où le premier opérande est épuisé et celui où c'est le second.

#### Solution

Quand seul le second opérande possède encore des coefficients, on prend leurs opposés.

```ocaml
let rec soustraction u v =
  match u, v with
  | _, [] -> u
  | [], b :: vs -> reduire (-b) :: soustraction [] vs
  | a :: us, b :: vs -> reduire (a - b) :: soustraction us vs;;
```

Chaque coefficient de $V$ est traité une fois. **Le coût est $O(\ell_V)$**.

Sur $\mathbb F_7$, soustraire `[3; 2]` à `[1]` donne `[5; 5]`. La tête vient de $1-3$, et le terme linéaire vient de $0-2$.

> [!PIEGE]
> Quand seule la liste de $V$ subsiste, ses termes arrivent avec un signe moins. Penser aussi à remettre les différences négatives dans l'intervalle des représentants.

### Q6

> [!INDICATION]
> Suivre l'effet d'une multiplication par un scalaire sur chacun des coefficients.

#### Solution

On multiplie chaque coefficient par $s$, soit **$\ell_U$ multiplications** dans $\mathbb F_p$.

```ocaml
let rec produitParScalaire u s =
  match u with
  | [] -> []
  | a :: suite -> (a * s) mod p :: produitParScalaire suite s;;
```

La fonction préserve les positions de tous les coefficients. Lorsque $s=0$, elle renvoie une liste de zéros de même longueur que l'entrée. Cette liste et la liste vide représentent toutes deux le polynôme nul. Garder la longueur peut être utile quand un algorithme fixe la taille de ses données.

### Q7

> [!INDICATION]
> Reprendre la décomposition du premier polynôme utilisée pour Horner.

> [!INDICATION]
> Traduire en opérations sur les listes l'effet d'un produit par un scalaire et celui d'un produit par $X$.

#### Solution

Pour $U=a+XU_1$, le produit est $aV+X(U_1V)$. La multiplication par $X$ s'obtient en préfixant la liste par un zéro.

```ocaml
let produit u v =
  let rec multiplier = function
    | [] -> []
    | [a] -> produitParScalaire v a
    | a :: suite ->
        addition (produitParScalaire v a) (0 :: multiplier suite)
  in
  match v with
  | [] -> []
  | _ -> multiplier u;;
```

Chaque étape multiplie $\ell_V$ coefficients par un scalaire et effectue au plus $\ell_V$ additions. **Le coût est $O(\ell_U\ell_V)$**. Pour deux listes non vides, le résultat a $\ell_U+\ell_V-1$ coefficients, quitte à conserver des zéros de plus haut degré.

Pour deux listes de deux coefficients, les contributions de $u_0V$ et de $u_1XV$ se recouvrent au degré un. Le coefficient commun reçoit les contributions $u_0v_1$ et $u_1v_0$. Ce regroupement par degré est exactement celui du produit par convolution.

> [!METHODE]
> Pour compter les additions, regarder la zone de recouvrement des listes plutôt que la longueur du résultat. Ici le premier opérande de l'addition est toujours de longueur $\ell_V$.

### Q8

> [!INDICATION]
> Quel coefficient doit-on faire disparaître au premier tour de la division euclidienne ?

> [!INDICATION]
> Renverser les listes pour accéder à ce coefficient en tête. Repérer jusqu'où se propage la correction lors d'un tour.

#### Solution

On parcourt le dividende de haut en bas. Si le coefficient courant de degré $j$ est $a$, avec $j\ge d_V$, on ajoute au quotient le terme de degré $j-d_V$ et de coefficient $a/v_{d_V}$. La soustraction du multiple correspondant de $V$ annule le coefficient de degré $j$. Les coefficients de degrés inférieurs sont mis à jour avant l'étape suivante.

```ocaml
let rec longueur = function
  | [] -> 0
  | _ :: suite -> 1 + longueur suite;;

let renverser liste =
  let rec aux resultat = function
    | [] -> resultat
    | a :: suite -> aux (a :: resultat) suite
  in
  aux [] liste;;

let rec sauterZeros = function
  | 0 :: suite -> sauterZeros suite
  | liste -> liste;;

let quotientReste u v =
  let v_decroissant = sauterZeros (renverser v) in
  match v_decroissant with
  | [] -> failwith "Diviseur nul"
  | b :: suite_v ->
      let nb = longueur u - longueur v_decroissant + 1 in
      if nb <= 0 then ([], u)
      else
        let inverse = inv b in
        let rec diviser nb courant quotient =
          if nb = 0 then (quotient, renverser courant)
          else
            match courant with
            | [] -> failwith "Dividende trop court"
            | a :: suite_u ->
                let q = (a * inverse) mod p in
                let suite_corrigee =
                  soustraction suite_u (produitParScalaire suite_v q)
                in
                diviser (nb - 1) suite_corrigee (q :: quotient)
        in
        diviser nb (renverser u) [];;

let division u v =
  let q, _ = quotientReste u v in
  q;;
```

À chaque étape, `courant` représente en ordre décroissant le dividende diminué des multiples de $V$ déjà soustraits. On peut donc retirer sa tête après annulation. Les coefficients trouvés sont préfixés au quotient, qui se retrouve en ordre croissant. À l'arrêt, le reste a au plus $d_V$ coefficients. Le cas d'un dividende initialement trop court donne directement le quotient nul.

Pour un diviseur de longueur exacte $\ell_V$, on effectue $\max(0,\ell_U-\ell_V+1)$ étapes de coût $O(\ell_V)$, avec une seule inversion si ce nombre est positif. La borne est **$O(\ell_V\max(0,\ell_U-\ell_V+1))$** en opérations dans $\mathbb F_p$.

Sur $\mathbb F_7$, prenons `U = [6; 2; 6]` et `V = [2; 3]`. L'inverse du coefficient dominant $3$ vaut $5$. Au premier tour, le produit du coefficient $6$ par $5$ donne $2$ dans le corps. On retire donc le multiple $2XV$. La liste décroissante restante est `[5; 6]`. Au second tour, le coefficient de quotient vaut $4$. Le reste est `[5]` et le quotient `[4; 2]`.

> [!METHODE]
> L'invariant peut s'écrire en suivant le degré courant $j$. Le dividende de départ est la somme du produit des termes de quotient déjà trouvés par $V$ et du polynôme courant. En ôtant un terme de tête devenu nul, on diminue le degré maximal que la liste doit encore représenter. Même si un coefficient de quotient est nul, il conserve sa position.

### Q9

> [!INDICATION]
> À la fin de l'algorithme précédent, que représentent les coefficients encore présents dans le dividende courant ?

#### Solution

Le calcul précédent fournit le reste en même temps que le quotient.

```ocaml
let modulo u v =
  let _, r = quotientReste u v in
  r;;
```

La borne de Q8 s'applique avec $\deg V+1$ pour longueur du diviseur. Comme cette longueur est au plus $\ell_V$, le coût est notamment **$O(\ell_U\ell_V)$**, même si la liste du diviseur non nul comporte des zéros aux degrés les plus élevés.

Un diviseur constant non nul laisse toujours le reste nul. Le programme l'obtient en consommant tous les coefficients du dividende. À l'inverse, si le dividende est représenté sur moins de coefficients que le diviseur épuré, il est rendu directement. Si sa liste est plus longue à cause de zéros finaux, l'algorithme peut faire des tours supplémentaires dont les coefficients de quotient sont nuls.

## Partie III — Multiplication et division rapide

**Rappel de cours.** En « diviser pour régner », on borne séparément le nombre de sous-problèmes, leur taille et le travail nécessaire pour former leurs entrées et combiner leurs résultats. La somme des coûts par niveaux dépend du rapport entre le coût global des sous-appels et le coût local. Ici, les listes peuvent représenter des polynômes dont le degré est strictement inférieur à la longueur moins un.

### Q10

> [!INDICATION]
> Développer le produit de la somme des deux parties de $U$ par la somme des deux parties de $V$.

> [!INDICATION]
> Regrouper les termes mixtes, puis regarder quels produits apparaissent aussi aux degrés de décalage extrêmes.

#### Solution

On calcule les trois produits suivants.

$$W_b=U_bV_b$$

$$W_h=U_hV_h$$

$$P=(U_b+U_h)(V_b+V_h)$$

Par développement, le terme intermédiaire est $W_m=P-W_b-W_h$. On obtient le produit sous la forme demandée.

$$\boxed{UV=X^{2e}W_h+X^eW_m+W_b}$$

Dans le développement de $P$, les deux produits des parties de même type étaient déjà nécessaires pour les termes aux extrémités. La soustraction de ces deux produits isole la somme $U_bV_h+U_hV_b$. Le gain est d'autant plus important que la recette s'applique de nouveau à chaque sous-produit.

### Q11

> [!INDICATION]
> Implémenter le découpage sans supprimer les zéros de haut degré des morceaux.

> [!INDICATION]
> Pour la complexité, compter les appels et la longueur de leurs listes à une profondeur $j$.

#### Solution

`separer` prend un préfixe et rend aussi le suffixe qui le suit. `decaler` préfixe le nombre de zéros demandé.

```ocaml
let rec separer taille liste =
  if taille = 0 then ([], liste)
  else
    match liste with
    | [] -> ([], [])
    | a :: suite ->
        let premiers, derniers = separer (taille - 1) suite in
        (a :: premiers, derniers);;

let rec decaler exposant u =
  if exposant = 0 then u
  else 0 :: decaler (exposant - 1) u;;

let rec produitRapide u v =
  match u, v with
  | [], [] -> []
  | [a], [b] -> [(a * b) mod p]
  | _ ->
      let e = longueur u / 2 in
      let ub, uh = separer e u in
      let vb, vh = separer e v in
      let wb = produitRapide ub vb in
      let wh = produitRapide uh vh in
      let p_milieu = produitRapide (addition ub uh) (addition vb vh) in
      let wm = soustraction (soustraction p_milieu wb) wh in
      addition wb (addition (decaler e wm) (decaler (2 * e) wh));;
```

Les deux opérandes ont la même longueur. Si elle est impaire, les deux sommes ont la longueur des parties hautes, car l'addition conserve les coefficients représentés. La correction découle de Q10 et d'une récurrence sur la longueur. Pour $\ell>0$, le résultat a $2\ell-1$ coefficients, puisque le terme décalé de $2e$ a cette longueur et que les autres termes sont plus courts.

Pour $\ell$ puissance de deux, les trois appels portent sur des listes de longueur $\ell/2$ et le coût local est $O(\ell)$. Au niveau $j$, le coût est $O(\ell(3/2)^j)$ jusqu'à $j=\log_2\ell$. La somme est **$O(\ell^{\gamma})$**, où $\gamma=\log_2 3$. Pour une longueur quelconque $\ell\ge 1$, on peut borner les tailles au niveau $j$ par $N/2^j$, où $N$ est la plus petite puissance de deux supérieure ou égale à $\ell$. La même somme donne $O(N^\gamma)$, donc $O(\ell^\gamma)$.

Avec cinq coefficients, les morceaux ont deux et trois coefficients. Le calcul du milieu opère sur deux listes de longueur trois. Les trois appels ont donc bien des tailles strictement inférieures à cinq. Au niveau $j$ d'une entrée de taille puissance de deux, il y a $3^j$ appels et chaque taille est $\ell/2^j$. Le travail par niveau croît selon une progression géométrique de raison $3/2$, ce qui explique que la somme soit du même ordre que le coût du dernier niveau.

> [!PIEGE]
> Même si la somme des deux morceaux finit par un zéro, conserver ce coefficient garantit que les deux entrées du produit du milieu ont la taille prévue.

### Q12

> [!INDICATION]
> Après le premier appel, soustraire $X^eQ_hV$ et exprimer la différence avec $R_h$ et la partie basse du dividende.

> [!INDICATION]
> Chercher quels termes restent après soustraction de $Q_bV$. Vérifier leurs degrés et la taille du second dividende pour les deux parités de $\ell$.

#### Solution

Posons $d=\ell-1$, $e=\lfloor\ell/2\rfloor$ et $t=d-e$. Soit $W$ le polynôme des $2e-1$ premiers coefficients de $U$. Pour $\ell\ge 2$, le premier appel donne le quotient $Q_h$ et le reste $R_h$ de $U_h$ par $V_h$. Avec $S$ défini dans l'énoncé, on obtient

$$U-X^e Q_h V=X^e S+W$$

Les termes de $S$ sont de degré au plus $d-1$ car $\deg R_h<t$, $\deg Q_h\le t$ et $\deg V_b<e$. Comme $2e$ vaut $d$ ou $d+1$, on a $d-1\le 2t$. Le second appel divise donc $S$ par $V_h$. Notons $Q_b$ et $R_b$ ses résultats. La borne sur $\deg S$ donne $\deg Q_b\le e-1$. L'identité précédente devient

$$U-(X^eQ_h+Q_b)V=X^eR_b+W-Q_bV_b$$

Le premier terme à droite est de degré inférieur à $e+t=d$. Les deux autres sont de degré au plus $2e-2$, donc inférieur à $d$. **Le quotient est $X^eQ_h+Q_b$**, et le membre de droite est le reste.

On programme ensemble quotient et reste pour exploiter $R_h$ et $R_b$. `ajuster` fixe la longueur d'une liste, par ajout de zéros aux degrés élevés ou suppression du suffixe. Dans les appels ci-dessous, les coefficients supprimés sont nuls. `produitAjuste` adapte la multiplication rapide à deux longueurs différentes.

```ocaml
let rec ajuster taille u =
  if taille = 0 then []
  else
    match u with
    | [] -> 0 :: ajuster (taille - 1) []
    | a :: suite -> a :: ajuster (taille - 1) suite;;

let produitAjuste u v =
  let lu = longueur u in
  let lv = longueur v in
  if lu = 0 || lv = 0 then []
  else
    let taille = max lu lv in
    let w = produitRapide (ajuster taille u) (ajuster taille v) in
    ajuster (lu + lv - 1) w;;

let rec quotientResteRapide l u v =
  match u, v with
  | [a], [b] -> ([(a * inv b) mod p], [])
  | _ ->
      let e = l / 2 in
      let m = l - e in
      let ub, uh = separer (2 * e) u in
      let vb, vh = separer e v in
      let w, bord = separer (2 * e - 1) ub in
      let qh, rh = quotientResteRapide m uh vh in
      let s =
        soustraction (addition (decaler e rh) (decaler (e - 1) bord))
          (produitAjuste qh vb)
      in
      let qb, rb = quotientResteRapide m (ajuster (2 * m - 1) s) vh in
      let q = addition (decaler e qh) qb in
      let r =
        soustraction (addition (decaler e rb) w) (produitAjuste qb vb)
      in
      (q, ajuster (l - 1) r);;

let divisionRapide u v =
  let q, _ = quotientResteRapide (longueur v) u v in
  q;;
```

La base est la division par une constante non nulle. À chaque étape, $V_h$ a exactement $m=\lceil\ell/2\rceil$ coefficients et le même coefficient dominant que $V$. Les dividendes récursifs sont représentés sur $2m-1$ coefficients. Le résultat est représenté sur $\ell$ coefficients pour le quotient et $\ell-1$ pour le reste.

Le coût local est $O(\ell^\gamma)$ d'après Q11. Lorsque $\ell$ est une puissance de deux, les deux appels sont de taille $\ell/2$ et le coût du niveau $j$ est $O(\ell^\gamma(2/3)^j)$. **Le coût total est $O(\ell^\gamma)$**. Pour une longueur quelconque, on majore de nouveau les tailles par $N/2^j$ avec $N$ la puissance de deux immédiatement supérieure ou égale à $\ell$. La série donne encore $O(\ell^\gamma)$.

L'identité qui définit $S$ résulte de deux gestes. Dans $U$, remplacer la partie haute $U_h$ par $Q_hV_h+R_h$. Dans le terme soustrait, développer $V$ en $V_b+X^eV_h$. Les contributions contenant $X^{2e}Q_hV_h$ s'annulent. Le coefficient `bord` est celui de degré $2e-1$ de $U$. Une fois décalé de $e-1$ dans $S$, il retrouve ce degré après multiplication par $X^e$.

| Parité de $\ell$ | Nombre $m$ de coefficients de $V_h$ | Taille prescrite pour $S$ |
|---|---|---|
| $\ell=2e$ | $e$ | $2e-1$ |
| $\ell=2e+1$ | $e+1$ | $2e+1$ |

Par exemple, pour $\ell=2$, le premier appel calcule $Q_h=u_2/v_1$ et $R_h$ est nul. Le deuxième divise le scalaire $u_1-Q_hv_0$ par $v_1$. Une fois $Q_b$ obtenu, il reste $u_0-Q_bv_0$. On retrouve ainsi les deux annulations successives de la division ordinaire.

> [!PIEGE]
> Pour $\ell$ impair, la liste de $Q_b$ peut contenir un zéro redondant au degré $e$. Additionner les listes de $Q_b$ et de $X^eQ_h$ gère ce recouvrement. Concaténer directement toute la liste basse avec la liste haute décalerait le terme de trop.

### Q13

> [!INDICATION]
> Comparer les résultats déjà calculés par l'auxiliaire de Q12 aux données exigées par le nouvel appel.

> [!INDICATION]
> La condition porte sur les degrés. Que valent les coefficients qui prolongent une représentation au-delà du degré ?

#### Solution

On lit le reste renvoyé par `quotientResteRapide`. Pour appeler cette fonction, on débarrasse $V$ des éventuels zéros de haut degré et on met $U$ à la longueur requise. Si $\deg U<\deg V$, le reste est directement $U$.

```ocaml
let epurer u =
  renverser (sauterZeros (renverser u));;

let moduloRapide u v =
  let v = epurer v in
  let l = longueur v in
  if l = 0 then failwith "Diviseur nul"
  else
    let u = epurer u in
    let taille = longueur u in
    if taille < l then u
    else if taille > 2 * l - 1 then failwith "Dividende de degre trop grand"
    else
      let _, r = quotientResteRapide l (ajuster (2 * l - 1) u) v in
      r;;
```

Le coût en opérations de corps est **$O((\deg V+1)^\gamma)$** sous l'hypothèse $\deg U\le 2\deg V$. Dans le cas de référence où $U$ et $V$ ont respectivement $2\ell-1$ et $\ell$ coefficients avec $\deg V=\ell-1$, la borne passe de $O(\ell^2)$ par Q9 à $O(\ell^\gamma)$.

Sur $\mathbb F_7$, `[1; 1; 0]` représente $V=X+1$. Pour $U=X^2+1$, le bon paramètre est $\ell=2$. On obtient le reste $2$, car $X^2$ est congru à $1$ modulo $X+1$. Cette distinction entre degré et longueur vaut aussi si le dividende possède des zéros de haut degré.

> [!METHODE]
> La mise à longueur participe à la correction de l'appel récursif. Sa justification est une borne de degré, qui permet d'ajouter ou d'écarter des zéros sans modifier le polynôme. Si l'entrée contient beaucoup de zéros de haut degré, leur lecture s'ajoute au temps passé à manipuler les listes. La complexité demandée ici compte les opérations de corps.

## Partie IV — Codage par évaluation multi-points

**Rappel de cours.** Si un polynôme $v$ divise $m$, une congruence modulo $m$ implique la même congruence modulo $v$. Le long d'une branche, on pourra donc remplacer le dividende par le reste déjà calculé au nœud parent. Le découpage équilibré contrôle la taille des calculs et la hauteur de l'arbre.

### Q14

> [!INDICATION]
> Équilibrer le nombre de points de part et d'autre de la coupure, en préservant leur ordre.

> [!INDICATION]
> Pour estimer le coût, relier le degré d'une étiquette au nombre de feuilles de son sous-arbre.

#### Solution

Un paquet de $s>1$ points est scindé en un préfixe de $\lceil s/2\rceil$ points et le suffixe de $\lfloor s/2\rfloor$ points. Le cas d'un seul point donne une feuille d'étiquette $X-\alpha_i$. Toute étiquette est un produit unitaire de degré égal au nombre de feuilles qu'elle couvre. Les deux degrés fils diffèrent donc d'au plus un. À profondeur $j$, un paquet contient au plus $\lceil n/2^j\rceil$ points. La hauteur est au plus $\lceil\log_2 n\rceil$, et elle ne peut être inférieure puisque tout arbre binaire de hauteur $h$ possède au plus $2^h$ feuilles. **L'arbre est optimal et les feuilles sont dans l'ordre des points.**

```ocaml
type arbre = Vide | Noeud of poly * arbre * arbre;;

let etiquette = function
  | Vide -> failwith "Arbre vide"
  | Noeud (m, _, _) -> m;;

let arbreSousProduitsAvec multiplier alpha =
  let rec construire taille points =
    match taille, points with
    | _, [] -> Vide
    | 1, a :: _ -> Noeud ([reduire (-a); 1], Vide, Vide)
    | _ ->
        let taille_gauche = (taille + 1) / 2 in
        let a_gauche, a_droite = separer taille_gauche points in
        let gauche = construire taille_gauche a_gauche in
        let droite = construire (taille - taille_gauche) a_droite in
        let m = multiplier (etiquette gauche) (etiquette droite) in
        Noeud (m, gauche, droite)
  in
  construire (longueur alpha) alpha;;

let arbreSousProduits alpha =
  arbreSousProduitsAvec produitAjuste alpha;;
```

Pour la variante classique, on passe `produit` à `arbreSousProduitsAvec`. À un nœud de taille $s$, le coût du produit est $O(s^b)$ avec $b=2$ dans ce cas et $b=\gamma$ avec `produitAjuste`. Si $n=2^h$, les $2^j$ nœuds du niveau $j$ ont chacun la taille $n/2^j$. Le coût du niveau est $O(n^b2^{(1-b)j})$. La somme géométrique donne **$O(n^2)$ avec `produit` et $O(n^\gamma)$ avec `produitRapide`**. Pour un $n$ quelconque, les mêmes coûts résultent d'une majoration par la puissance de deux supérieure ou égale à $n$.

Pour six points, la racine sépare les indices $0,1,2$ de $3,4,5$. Chaque paquet de trois donne un paquet de deux sur la gauche et un singleton sur la droite. Les paquets de deux se divisent en deux feuilles, et les singletons s'arrêtent à la profondeur deux. On retrouve l'arbre de hauteur trois décrit par les étiquettes de la figure 2.

> [!METHODE]
> À chaque niveau, la taille des entrées décroît de moitié à l'arrondi près. Les coûts par niveau diminuent d'un facteur $2^{1-b}$ dans le cas d'une puissance de deux. Comme $b>1$, les niveaux proches de la racine suffisent à fixer l'ordre de grandeur de la somme.

### Q15

> [!INDICATION]
> Comparer l'étiquette d'un fils avec celle du père sous l'angle de la divisibilité.

> [!INDICATION]
> Tester la condition sur les degrés pour le plus petit des deux fils quand le nombre de feuilles est impair.

#### Solution

Si $m$ est l'étiquette du père et $v$ celle d'un fils, alors $v$ divise $m$. La différence entre $A$ et $A\bmod m$ est multiple de $v$, donc le reste demandé au fils est

$$A\bmod v=(A\bmod m)\bmod v$$

Pour ce fils de degré $s$, le frère a un degré au plus $s+1$. Le reste du père a donc un degré au plus $2s$, ce qui permet l'appel à `moduloRapide`. À la racine, le degré du message est inférieur à celui de l'étiquette, donc le reste est $A$. L'appel classique à la racine couvre également le cas d'un polynôme $A$ quelconque.

```ocaml
let arbreRestesAvec calculer_reste arbre a =
  let rec construire t r =
    match t with
    | Vide -> Vide
    | Noeud (_, gauche, droite) ->
        Noeud (r, descendre gauche r, descendre droite r)
  and descendre t r =
    match t with
    | Vide -> Vide
    | Noeud (m, _, _) -> construire t (calculer_reste r m)
  in
  match arbre with
  | Vide -> Vide
  | Noeud (m, _, _) -> construire arbre (modulo a m);;

let arbreRestes arbre a =
  arbreRestesAvec moduloRapide arbre a;;
```

Pour un nœud de degré $s$, la réduction a un coût $O(s^\gamma)$ avec `moduloRapide` et $O(s^2)$ avec `modulo`, car le dividende a au plus $2s+1$ coefficients. Pour le message, la racine n'effectue aucune opération de corps. La somme par niveaux de Q14 donne **$O(n^\gamma)$ avec les fonctions rapides et $O(n^2)$ avec les fonctions classiques**, même si $n$ n'est pas une puissance de deux. Pour un $A$ de longueur $\ell_A$ quelconque, il faut ajouter le coût $O((n+1)\max(0,\ell_A-n))$ de la réduction classique à la racine.

Quand un père a degré cinq et que ses fils ont les degrés trois et deux, le reste du père peut être de degré quatre. Il est encore admissible pour la division rapide au plus petit fils, dont le double du degré vaut quatre. À la racine, l'inégalité $k<n$ écarte cette difficulté, car $A$ est déjà de degré suffisamment petit.

> [!PIEGE]
> La divisibilité des étiquettes suffit à propager les restes, même si les points d'évaluation se répètent. La condition de degré utilisée pour la division rapide, elle, vient de l'équilibrage.

### Q16

> [!INDICATION]
> Écrire la division euclidienne par le polynôme qui étiquette une feuille et l'évaluer au point associé.

> [!INDICATION]
> Réfléchir à l'ordre des appels si le parcours préfixe ses résultats à une liste déjà construite.

#### Solution

Le reste de $A$ par $X-\alpha_i$ est constant. En évaluant la division euclidienne en $\alpha_i$, on voit que cette constante vaut $A(\alpha_i)$. On lit donc les étiquettes des feuilles de gauche à droite, avec un accumulateur représentant le suffixe déjà construit. La liste vide représente le reste nul.

```ocaml
let codageArbre alpha a =
  let produits = arbreSousProduits alpha in
  let restes = arbreRestes produits a in
  let rec lire t suite =
    match t with
    | Vide -> suite
    | Noeud (r, Vide, Vide) ->
        let valeur_feuille = match r with [] -> 0 | b :: _ -> b in
        valeur_feuille :: suite
    | Noeud (_, gauche, droite) ->
        let suite = lire droite suite in
        lire gauche suite
  in
  lire restes [];;
```

La lecture est linéaire en nombre de nœuds. Les deux constructions donnent un coût total **$O(n^{\log_2 3})$** en opérations de corps.

À chaque feuille, on a une identité de division

$$A(X)=(X-\alpha_i)Q_i(X)+r_i$$

Le terme contenant $Q_i$ s'annule au point $\alpha_i$, d'où $r_i=A(\alpha_i)$. La lecture construit la liste du fils droit avant de préfixer celle du fils gauche. On obtient donc l'ordre gauche-droite sans concaténations répétées.

> [!METHODE]
> Comparer les bornes en tenant compte de $k$. Lorsque $k$ est du même ordre que $n$, $O(n^{\log_2 3})$ améliore la borne quadratique du codage par évaluations séparées. Pour $k$ fixé et petit, $O(nk)$ est déjà linéaire en $n$.

## Bilan

L'épreuve relie trois gestes qui se réemploient dans d'autres problèmes.

- En traitant des polynômes par listes, distinguer la **longueur écrite** et le **degré réel**. Horner exploite la tête de la liste croissante. La division ordinaire, qui commence par annuler le coefficient dominant, justifie le parcours inverse.
- Pour accélérer un algorithme récursif, diminuer le nombre de sous-calculs et additionner le coût des niveaux. Karatsuba utilise trois produits au lieu de quatre. La division rapide réemploie les deux restes de ses appels, ce qui maintient deux sous-divisions.
- Pour partager des évaluations, chercher une relation qui se propage le long d'un arbre. Ici, la divisibilité des étiquettes donne les restes successifs. L'équilibre des sous-arbres permet à la fois de contrôler le coût par niveau et d'utiliser la division rapide.

Pour refaire Q12, commencer avec deux puis trois coefficients de diviseur afin d'observer les deux parités. À Q15, vérifier de nouveau le degré admissible en se plaçant au plus petit fils.
