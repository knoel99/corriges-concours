# X MP — Informatique (option) 2002 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures et porte sur le paiement exact, la minimisation du nombre d'espèces dans un portefeuille fini et la reconnaissance des systèmes monétaires canoniques. Les listes des deux premières parties sont triées par ordre décroissant. La dernière partie utilise des tableaux de multiplicités. Le langage choisi est **Caml, en syntaxe OCaml**.

## Préambule

### Q1

#### Solution

La somme vide vaut zéro. Pour une liste non vide, on ajoute la dénomination de tête à la valeur de la queue.

```ocaml
type systeme = int list
type somme = int list

let rec valeur (s : somme) =
  match s with
  | [] -> 0
  | d :: suite -> d + valeur suite
```

## I. Payer le compte exact.

### Q2

#### Solution

**a)** Pour un reste strictement positif, la dénomination $1$ fournit toujours une espèce admissible. Donner la plus grande espèce admissible fait décroître strictement le reste, qui demeure naturel. Il atteint donc zéro. La somme des espèces données vaut alors le prix initial.

**b)** Une dénomination supérieure au reste peut être écartée définitivement. Après un choix, on garde la même liste de dénominations puisque le stock est illimité.

```ocaml
let rec glouton (sys : systeme) p : somme =
  if p = 0 then []
  else
    match sys with
    | [] -> assert false
    | d :: suite ->
        if d > p then glouton suite p
        else d :: glouton sys (p - d)
```

Les espèces renvoyées sont décroissantes. Pour $k$ espèces produites et $n$ dénominations, le coût est **$O(n+k)$**.

### Q3

#### Solution

**a)** Avec le portefeuille européen $(5,2,2,2)$ et un prix de $6$, le glouton donne $5$, puis échoue sur le reste $1$. Le paiement **$(2,2,2)$** est pourtant possible.

**b)** Chaque occurrence est examinée une seule fois. Le choix glouton est définitif. L'accumulateur contient en ordre inverse les espèces déjà retenues et le reste est le prix initial diminué de leur valeur. On renvoie l'accumulateur remis en ordre lorsque le reste s'annule. Si le portefeuille s'épuise avant, on renvoie la liste vide.

```ocaml
let paye_glouton (pf : somme) p : somme =
  let rec payer disponibles reste choisies =
    if reste = 0 then List.rev choisies
    else
      match disponibles with
      | [] -> []
      | d :: suite ->
          if d > reste then payer suite reste choisies
          else payer suite (reste - d) (d :: choisies)
  in
  payer pf p []
```

### Q4

#### Solution

Pour un reste nul, l'extrait vide est l'unique possibilité, car les espèces sont strictement positives. Pour un reste positif, les paiements se répartissent en deux classes disjointes selon qu'ils prennent ou écartent l'occurrence de tête. Prendre une espèce de valeur $d$ ramène le prix à payer à $p-d$ avec la queue du portefeuille.

```ocaml
let rec compte_paiements (pf : somme) p =
  if p = 0 then 1
  else
    match pf with
    | [] -> 0
    | d :: suite ->
        let sans = compte_paiements suite p in
        if d > p then sans
        else sans + compte_paiements suite (p - d)
```

Les branches portent sur les positions du portefeuille. En particulier, **trois** extraits paient $2$ avec $(2,2,2)$. Le pire cas est en **$\Theta(2^m)$** opérations pour $m$ espèces, par exemple avec $m$ pièces de $1$ et un prix $m+1$.

## II. Payer le compte exact et optimal.

### Q5

#### Solution

**a)** On recopie les éléments strictement supérieurs à $d$, puis on insère $d$ devant le suffixe restant.

```ocaml
let rec ajoute (s : somme) d : somme =
  match s with
  | x :: suite when x > d -> x :: ajoute suite d
  | _ -> d :: s
```

**b)** Si les têtes sont égales, elles s'annulent. Si la tête de la première liste est plus grande, aucune espèce de la seconde ne peut l'annuler. Si la tête de la seconde est plus grande, elle ne peut annuler aucune espèce de la première.

```ocaml
let rec diff (s : somme) (t : somme) : somme =
  match s, t with
  | [], _ -> []
  | _, [] -> s
  | x :: suite_s, y :: suite_t ->
      if x = y then diff suite_s suite_t
      else if x > y then x :: diff suite_s t
      else diff s suite_t
```

Les coûts sont respectivement **$O(|s|+1)$** et **$O(|s|+|t|+1)$**. Les deux résultats sont triés.

### Q6

#### Solution

Avec $a$ billets de $10$, $b$ billets de $5$ et $c$ pièces de $1$, on obtient $5(2a+b)+c$. Les intervalles d'entiers $\{2a,2a+1,2a+2\}$ pour $a$ de $0$ à $3$ couvrent tous les entiers de $0$ à $8$. L'ensemble des prix payables est donc

undefined

L'énoncé donne la liste vide aux prix impossibles. Littéralement, le domaine du niveau zéro est donc

$$T(0)=\{0\}\cup(\mathbb N\setminus A).$$

La fonction $M_0$ vaut la somme vide sur tout ce domaine. Pour les niveaux suivants, l'examen des espèces seules et des paires donne

$$T(1)=\{1,5,10\}.$$

$$T(2)=\{6,11,15,20\}.$$

| Niveau du prix $q$ | $q$ | $M(q)$ |
| --- | ---: | --- |
| 1 | 1 | $(1)$ |
| 1 | 5 | $(5)$ |
| 1 | 10 | $(10)$ |
| 2 | 6 | $(5,1)$ |
| 2 | 11 | $(10,1)$ |
| 2 | 15 | $(10,5)$ |
| 2 | 20 | $(10,10)$ |

$M_1$ prolonge $M_0$ par les trois valeurs du niveau $1$. $M_2$ prolonge $M_1$ par les quatre valeurs du niveau $2$. Dans la représentation finie de Q7, le **niveau zéro réalisable est $\{0\}$**.

### Q7

#### Solution

**a)** La liste d'un niveau contient tous ses prix **réalisables**, y compris ceux qui dépassent le prix cible $p$. Seules les cases de $0$ à $p$ de `tab` sont utilisées. Cette convention représente le niveau zéro par `[0]` et laisse implicitement vides les cases des prix impossibles.

Avec le portefeuille $(9,7,4,3,3,1)$, le prix $18$ a pour unique paiement $(7,4,3,3,1)$. En prenant le billet de $9$, il faudrait encore faire $9$. Parmi les autres espèces, prendre $7$ laisserait $2$ à payer. Prendre $4$ sans $7$ laisserait $5$ à payer avec des $3$ et un $1$. Sans $7$ ni $4$, la valeur disponible est $7$. Ainsi le billet de $9$ est exclu et les cinq autres espèces sont toutes nécessaires pour atteindre $18$.

En retranchant une espèce de ce paiement, on obtient l'un des prix $11,14,15,17$. Chacun se paie en moins de quatre espèces, respectivement par $(7,4)$, $(9,4,1)$, $(9,3,3)$ et $(9,7,1)$. Un niveau de paiements optimaux à quatre espèces ne peut donc engendrer $18$ par prolongement.

On calcule les minima en traitant les occurrences une par une. Après traitement d'un préfixe des espèces parcourues, la case $q$ contient une taille minimale et un paiement correspondant, ou `None` si le prix est impossible avec ce préfixe. Pour une nouvelle espèce $d$, le meilleur paiement pour $q$ la laisse de côté ou l'ajoute à un paiement minimal pour $q-d$ avec les seules espèces précédentes. Le parcours décroissant des indices préserve cette ancienne case jusqu'à sa lecture. On traite les espèces par dénominations croissantes pour pouvoir préfixer $d$ à la liste conservée.

```ocaml
let minima_portefeuille (pf : somme) =
  let meilleurs = Array.make (valeur pf + 1) None in
  meilleurs.(0) <- Some (0, []);
  List.iter
    (fun d ->
      for q = Array.length meilleurs - 1 downto d do
        match meilleurs.(q - d) with
        | None -> ()
        | Some (taille, paiement) ->
            let nouvelle_taille = taille + 1 in
            (match meilleurs.(q) with
            | Some (ancienne_taille, _) when ancienne_taille <= nouvelle_taille ->
                ()
            | _ ->
                meilleurs.(q) <- Some (nouvelle_taille, d :: paiement))
      done)
    (List.rev pf);
  meilleurs

(* tab est le tableau global de sommes donné par l'énoncé. *)
let etape_avec meilleurs p ti =
  match ti with
  | [] -> []
  | q :: _ ->
      let rang =
        match meilleurs.(q) with
        | Some (taille, _) -> taille
        | None -> assert false
      in
      let suivants = ref [] in
      for r = 1 to Array.length meilleurs - 1 do
        match meilleurs.(r) with
        | Some (taille, paiement) when taille = rang + 1 ->
            (if r <= p then tab.(r) <- paiement);
            suivants := r :: !suivants
        | _ -> ()
      done;
      !suivants

let etape (pf : somme) p ti =
  etape_avec (minima_portefeuille pf) p ti
```

Si `ti` est non vide, l'optimum de son premier prix donne le rang $i$. On renvoie exactement les prix réalisables de rang $i+1$ et on écrit leurs représentants dans les seules cases utiles. Le choix d'un représentant est libre parmi les ex æquo et les représentants déjà enregistrés sont conservés. Si $m$ désigne le nombre d'espèces, chaque niveau entre $0$ et $m$ est non vide sur l'ensemble des prix réalisables. La somme des $i$ plus grandes espèces, pour $i$ positif, dépasse la valeur de tout extrait de moins de $i$ espèces et se paie avec ces $i$ espèces. Un niveau vide indique donc que les niveaux suivants sont vides.

**b)** On part du niveau `[0]`, avec un tableau vide sur la plage utile. Le calcul des minima est commun à toutes les transitions du même appel.

```ocaml
let optimal (pf : somme) p : somme =
  for q = 0 to p do
    tab.(q) <- []
  done;
  if p = 0 then []
  else
    let meilleurs = minima_portefeuille pf in
    let rec chercher ti =
      if tab.(p) <> [] || ti = [] then tab.(p)
      else chercher (etape_avec meilleurs p ti)
    in
    chercher [0]
```

Pour $p$ positif, une case non vide contient un paiement optimal. Si le dernier niveau est dépassé sans avoir rempli cette case, **le prix est impossible à payer**. Avec $W=V(P)$, le coût de cette version est $O(p+(m+1)(W+1))$.

## III. Étude des systèmes monétaires.

### Q8

#### Solution

Pour $48$, le glouton britannique choisit $(30,12,6)$, tandis que $(24,24)$ paie le même prix en deux espèces. **L'ancien système britannique n'est pas canonique.**

### Q9

#### Solution

À chaque rang, le quotient du reste par la dénomination est la plus grande multiplicité compatible avec le préfixe déjà fixé. Cette multiplicité peut être retenue puisque le reste se représente avec des pièces de $1$. La suite des quotients donne donc le plus grand représentant pour l'ordre lexicographique.

```ocaml
type tsysteme = int array
type tsomme = int array

let tglouton (sys : tsysteme) p : tsomme =
  let n = Array.length sys - 1 in
  let rendu = Array.make (n + 1) 0 in
  let reste = ref p in
  for k = 1 to n do
    let d = sys.(k) in
    rendu.(k) <- !reste / d;
    reste := !reste mod d
  done;
  rendu
```

L'indice $0$ est inutilisé. Après la dénomination $1$, le reste est nul. Le coût est **$\Theta(n)$** en opérations élémentaires.

### Q10

#### Solution

**a)** Si $p<q$, les deux vecteurs gloutons diffèrent, puisque leurs valeurs diffèrent. Au premier rang de divergence, les préfixes ont consommé la même valeur. Le reste pour $p$ est donc strictement inférieur au reste pour $q$. Les quotients par la dénomination courante conservent l'ordre large et, puisqu'ils diffèrent, sont strictement ordonnés.

$$\boxed{G(p)<_\ell G(q)}$$

**b)** Le vecteur $G(p)-I_k$ représente $p-d_k$. S'il existait un représentant de cette valeur strictement plus grand au sens lexicographique, on pourrait lui ajouter $I_k$. L'ajout conserve le premier rang de divergence et donnerait un représentant de $p$ strictement plus grand que $G(p)$.

$$\boxed{G(p-d_k)=G(p)-I_k}$$

**c)** Le vecteur $M(p)-I_k$ représente également $p-d_k$ dans l'hypothèse de cette question. Ajouter le même $I_k$ à deux représentants préserve leur ordre pour $\sqsubseteq$, car leurs tailles augmentent toutes deux de un et l'ordre lexicographique est conservé. Un représentant strictement meilleur que $M(p)-I_k$ fournirait, par cet ajout, un représentant strictement meilleur que $M(p)$.

$$\boxed{M(p-d_k)=M(p)-I_k}$$

### Q11

#### Solution

**a)** Si les deux représentants comportaient une espèce de dénomination $d_k$, Q10 permettrait de retirer cette espèce aux deux. Leurs différences seraient encore distinctes et donneraient les deux représentants de $w-d_k$. Cela contredit la minimalité de $w$. **Les deux représentants n'ont aucune dénomination commune.**

**b)** Si $i=1$, le prix $w$ serait au moins $d_1$ et le premier quotient glouton serait positif. Comme $m_1$ serait également positif, cela contredirait a).

$$\boxed{i>1}$$

**c)** On a $w\ge d_i$ puisque $m_i>0$. Si $w<d_{i-1}$, le premier choix glouton serait de dénomination $d_i$, en contradiction avec a). Si $w$ valait $d_{i-1}$, l'unique paiement en une espèce serait à la fois glouton et optimal. Ainsi $w>d_{i-1}$.

Par Q10c et la minimalité de $w$,

$$G(w-d_j)=M(w)-I_j.$$

Les composantes d'indice strictement inférieur à $i$ sont nulles dans ce vecteur. Or, pour un montant au moins égal à $d_{i-1}$, le premier choix glouton a un indice inférieur à $i$. On a donc $w-d_j<d_{i-1}$.

$$\boxed{d_{i-1}<w}$$

$$\boxed{w<d_{i-1}+d_j}$$

### Q12

#### Solution

**a)** Posons $B=G(d_{i-1}-1)$. Les deux bornes de l'encadrement admis ont le même préfixe avant $j$. Un vecteur compris entre elles dans l'ordre lexicographique doit avoir ce même préfixe. Au rang $j$, sa composante vaut donc $m_j-1$ ou $m_j$. Si elle valait $m_j$, le suffixe naturel de $B$ le rendrait supérieur ou égal à $M(w)$, dont le suffixe est nul. Cela contredirait la borne supérieure stricte. On obtient ainsi

$$\boxed{M(w)=(b_1,\ldots,b_{j-1},b_j+1,0,\ldots,0)}.$$

Dans ce vecteur, les composantes avant $i$ sont nulles puisque $d_{i-1}-1$ est inférieur à toutes les dénominations qui précèdent $d_i$.

**b)** Pour chaque couple d'indices $i,j$ avec $2\le i\le j\le n$, considérons le candidat $C_{ij}$ défini en a) et comparons sa taille à celle du glouton de même valeur. Si un candidat est strictement plus court, il témoigne que le système est non canonique. Réciproquement, en cas de non-canonicité, le représentant optimal du plus petit contre-exemple figure parmi ces candidats. Il est strictement plus court que le glouton de même valeur. À tailles égales, le glouton, lexicographiquement maximal, serait également optimal.

```ocaml
let canonique (sys : tsysteme) =
  let n = Array.length sys - 1 in
  let taille (s : tsomme) =
    let total = ref 0 in
    for k = 1 to n do
      total := !total + s.(k)
    done;
    !total
  in
  let rec verifier_ligne i =
    if i > n then true
    else
      let base = tglouton sys (sys.(i - 1) - 1) in
      let rec verifier_colonne j valeur_prefixe taille_prefixe =
        if j > n then true
        else
          let v = valeur_prefixe + base.(j) * sys.(j) in
          let k = taille_prefixe + base.(j) in
          let glouton_candidat = tglouton sys (v + sys.(j)) in
          k + 1 >= taille glouton_candidat
          && verifier_colonne (j + 1) v k
      in
      verifier_colonne i 0 0 && verifier_ligne (i + 1)
  in
  verifier_ligne 2
```

Dans la boucle sur $j$, les deux préfixes accumulés sont ceux de $B$ jusqu'au rang courant. Le candidat ajoute une espèce de dénomination $d_j$ à ce préfixe. Le coût est **$O(n^3)$** car on traite au plus $n(n-1)/2$ couples et chaque comparaison coûte $O(n)$.

**c)** Voici les évaluations pour le système européen, dans l'ordre croissant de $j$ sur chaque ligne. La troisième colonne donne les écarts de taille.

| $i$ | $V(C_{ij})$ | $\lvert C_{ij}\rvert-\lvert G(V(C_{ij}))\rvert$ |
| ---: | --- | --- |
| 2 | 600, 500, 500, 510, 500, 500, 501, 500 | 1, 2, 3, 4, 5, 6, 7, 8 |
| 3 | 200, 200, 210, 200, 200, 201, 200 | 1, 2, 3, 4, 5, 6, 7 |
| 4 | 100, 110, 100, 100, 101, 100 | 1, 2, 3, 4, 5, 6 |
| 5 | 60, 50, 50, 51, 50 | 1, 2, 3, 4, 5 |
| 6 | 20, 20, 21, 20 | 1, 2, 3, 4 |
| 7 | 10, 11, 10 | 1, 2, 3 |
| 8 | 6, 5 | 1, 2 |
| 9 | 2 | 1 |

Par exemple, les divisions gloutonnes pour $499$ donnent $(200,200,50,20,20,5,2,2)$. Pour $i=j=2$, on conserve les deux espèces de $200$ et on en ajoute une. Le candidat paie $600$ en trois espèces, contre deux pour le glouton $(500,100)$. Tous les écarts du tableau sont positifs. **Le système européen est canonique.**

## Bilan

Le glouton paie toujours exactement avec un stock illimité. En stock fini, le comptage distingue les occurrences et l'optimisation tient compte des espèces déjà traitées. Le test de canonicité ramène enfin la recherche d'un prix témoin à un nombre quadratique de candidats, chacun contrôlé en temps linéaire.
