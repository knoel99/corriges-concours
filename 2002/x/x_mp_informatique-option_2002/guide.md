# X MP — Informatique (option) 2002 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Épreuve de quatre heures, calculatrice interdite. Le problème étudie le paiement exact avec un système monétaire dont les dénominations décroissent jusqu'à $1$. Le langage choisi est **Caml, en syntaxe OCaml**. Les listes représentent les espèces dans les deux premières parties. Dans la troisième, les tableaux donnent les multiplicités par dénomination.

- **Q1 à Q4** passent de la somme d'une liste à la stratégie gloutonne et au comptage des paiements. La question du stock est déterminante.
- **Q5 à Q7** introduisent les opérations sur les portefeuilles et cherchent un paiement exact avec le moins d'espèces possible. Q7 demande de justifier la transition entre deux niveaux.
- **Q8 à Q12** étudient le glouton à stock illimité. L'ordre lexicographique et le plus petit contre-exemple permettent de construire un test de canonicité.

Les questions sur les listes et les quotients gloutons sont des points d'entrée rapides. Garder un temps substantiel pour Q7 et pour l'enchaînement des preuves de Q10 à Q12. Avant de lire une solution, essayer la première piste et reprendre le raisonnement sur un petit portefeuille.

## Préambule

Une **somme** est un paiement représenté par une liste. Sa valeur est la somme des dénominations et sa taille est le nombre d'occurrences. Ainsi, $(5,5,1)$ a pour valeur $11$ et pour taille $3$.

### Q1

> [!INDICATION]
> Scinder la liste selon qu'elle est vide ou possède une tête et une queue. Quel est l'élément neutre de l'addition ?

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

> [!METHODE]
> Une récursion structurelle sur une liste comporte un cas vide et un appel sur la queue. Ici, la longueur diminue à chaque appel et chaque espèce contribue une fois. L'expression formée en remontant les appels est une addition par occurrence.

## I. Payer le compte exact.

Un algorithme glouton prend à chaque étape la meilleure décision immédiate selon un critère fixé. Ici, il choisit la plus grande dénomination qui ne dépasse pas le reste. La preuve de terminaison et la possibilité de payer dépendent des espèces réellement disponibles.

### Q2

> [!INDICATION]
> Pour la réussite, chercher un entier naturel qui décroît à chaque espèce donnée.

> [!INDICATION]
> Pour l'implantation, examiner séparément ce qu'on fait de la tête quand elle est trop grande et quand on peut l'utiliser. Le stock est illimité.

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

> [!METHODE]
> Pour un algorithme sur des entiers, distinguer l'invariant du variant. Pendant toute l'exécution, la valeur versée et le reste ont pour somme le prix initial. Le variant est le reste lors d'un choix d'espèce. La fonction saute aussi des dénominations trop grandes, ce qui raccourcit alors la liste encore examinée.

### Q3

> [!INDICATION]
> Construire un montant qui s'obtient avec plusieurs petites pièces, puis ajouter au portefeuille une pièce plus grosse que chacune d'elles.

> [!INDICATION]
> Chercher un exemple où le choix de cette grosse pièce laisse un reste inférieur à toute dénomination encore disponible. Pour programmer, suivre simultanément les espèces restantes et celles déjà retenues.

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

> [!PIEGE]
> En Q2, l'appel après un choix conserve la tête du système. Ici, tout examen fait passer à la queue du portefeuille. Deux occurrences de même valeur restent utilisables si elles occupent deux positions distinctes. Le retour vide en cas d'échec doit effacer le paiement partiel.

La liste de départ est triée, les décisions suivent donc l'ordre décroissant. Le renversement de l'accumulateur ne se fait qu'une fois, en cas de succès. Chaque occurrence entraîne au plus un appel et au plus une insertion dans l'accumulateur, d'où un coût en $O(|P|+1)$.

### Q4

> [!INDICATION]
> Classer les paiements selon que la première position du portefeuille intervient ou non.

> [!INDICATION]
> Dans le sous-problème de la prise, diminuer le prix. Pour le cas de base du prix nul, compter les extraits possibles, même si le portefeuille est déjà vide.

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

> [!METHODE]
> Nommer une pièce par sa position rend les deux branches disjointes, même si elles peuvent produire la même liste de dénominations. Par exemple, pour payer $4$ par deux pièces dans $(2,2,2)$, on choisit la position de la pièce omise. On obtient trois paiements.

> [!PIEGE]
> Les deux tests de base peuvent être vrais simultanément. Avec portefeuille vide et reste nul, on doit compter l'extrait vide. Le test du reste nul a donc priorité.

## II. Payer le compte exact et optimal.

Le portefeuille fixe les multiplicités autorisées. La programmation dynamique demande de choisir des sous-problèmes où les ressources encore disponibles sont déterminées par l'état. Un représentant optimal d'un prix sert ensuite à enregistrer une réponse dans le tableau demandé.

### Q5

> [!INDICATION]
> Pour l'insertion, comparer $d$ à la tête et déterminer le premier endroit où l'insérer.

> [!INDICATION]
> Pour la différence, utiliser les deux têtes. Chercher dans quel cas l'une d'elles peut encore être compensée par une occurrence plus loin dans l'autre liste.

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

> [!METHODE]
> Sur deux listes triées, une comparaison de têtes élimine au moins une occurrence sans retour en arrière. Par exemple, pour $(10,5,5,1)$ diminué de $(10,5,2)$, les têtes $10$ s'annulent, puis une seule des deux espèces de $5$ s'annule. L'espèce de $2$ est ignorée lorsque la première tête restante vaut $1$. Il reste $(5,1)$.

### Q6

> [!INDICATION]
> Écrire le prix à l'aide du nombre d'espèces de chaque dénomination. Quels restes modulo $5$ sont possibles avec la seule pièce de $1$ ?

> [!INDICATION]
> Après les paiements avec une seule espèce, examiner toutes les paires en écartant les valeurs déjà atteintes. Relire aussi la définition de $M(p)$ quand aucun paiement n'existe.

#### Solution

Avec $a$ billets de $10$, $b$ billets de $5$ et $c$ pièces de $1$, on obtient $5(2a+b)+c$. Les intervalles d'entiers $\{2a,2a+1,2a+2\}$ pour $a$ de $0$ à $3$ couvrent tous les entiers de $0$ à $8$. L'ensemble des prix payables est donc

$A=\{0,1,5,6,10,11,15,16,20,21,25,26,30,31,35,36,40,41\}.$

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

> [!METHODE]
> Pour compter les niveaux minimaux, produire les montants dans l'ordre du nombre d'espèces, puis retirer des niveaux ultérieurs ceux déjà atteints. Le prix $10$, payable par deux $5$, appartient au niveau $1$ grâce à son billet de $10$. Pour le portefeuille donné, la présence d'une seule pièce de $1$ impose $c\in\{0,1\}$.

### Q7

> [!INDICATION]
> Avant de prolonger un paiement optimal, demander si celui-ci et un autre paiement du même prix laissent les mêmes espèces disponibles.

> [!INDICATION]
> Construire un état qui fixe les occurrences déjà traitées. Pour une occurrence supplémentaire, distinguer sa prise et son rejet. Dans un tableau mis à jour sur place, quel sens de parcours préserve les anciens états ?

> [!INDICATION]
> Pour retrouver le rang à partir de la liste fournie, se demander si un niveau de prix réalisables peut être vide quand on considère tous les montants du portefeuille.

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

> [!METHODE]
> Dans une programmation dynamique, l'état doit garder assez d'information pour déterminer les choix encore autorisés. Ici, pour un préfixe d'occurrences déjà examiné, tous les paiements construits laissent disponible le même suffixe. À montant fixé, il suffit donc de conserver le meilleur paiement construit avec ce préfixe. La propriété utilisée compare deux paiements dans le même état.

Un parcours croissant des montants lirait une case susceptible d'avoir été modifiée par l'espèce courante. Une unique espèce de $3$, dans un portefeuille contenant aussi un billet de $7$, pourrait alors remplir la case $3$ depuis $0$, puis la case $6$ depuis cette case $3$. Le sens décroissant interdit ce second usage. Les listes sont immuables, donc un paiement conservé reste valide si le tableau remplace plus tard une case dont il réutilisait la liste.

> [!PIEGE]
> On borne les écritures dans le tableau donné au prix demandé. La liste du prochain niveau conserve tous ses prix réalisables. Avec un portefeuille contenant seulement $5$ et $1$ et un prix cible $1$, le niveau $1$ contient $5$ et $1$, même si seule la case $1$ doit être remplie. L'algorithme auxiliaire sait retrouver le rang sur l'ensemble des montants du portefeuille.

Le calcul sur toutes les valeurs jusqu'à $W$ est pseudo-polynomial. Ce coût se mesure en fonction de la valeur totale des espèces, laquelle peut être grande devant la longueur de leur représentation binaire. La preuve de correction utilise seulement l'invariant de programmation dynamique et la positivité des dénominations.

## III. Étude des systèmes monétaires.

Le premier coefficient qui diffère décide de l'ordre lexicographique. Pour la comparaison des représentants optimaux, la taille passe en premier, puis l'ordre lexicographique départage. Ces deux règles permettent de retirer une même espèce tout en conservant la structure de la preuve.

### Q8

> [!INDICATION]
> Comparer un double d'une dénomination moyenne aux premières dénominations supérieures et suivre les choix sur le reste.

#### Solution

Pour $48$, le glouton britannique choisit $(30,12,6)$, tandis que $(24,24)$ paie le même prix en deux espèces. **L'ancien système britannique n'est pas canonique.**

> [!METHODE]
> Un paiement glouton et un paiement plus court de même valeur suffisent pour réfuter la canonicité. La comparaison porte sur les tailles, avec un stock illimité pour chaque dénomination.

### Q9

> [!INDICATION]
> À un rang fixé, chercher le nombre maximal d'espèces de la dénomination courante que le reste peut financer.

> [!INDICATION]
> Réutiliser quotient et reste de la même division. Compter les opérations en fonction du nombre de dénominations.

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

> [!PIEGE]
> Dans les tableaux de l'énoncé, une case contient une multiplicité. Le quotient donne le contenu de la case et le reste sert à traiter la dénomination suivante. Un seul passage suffit même quand une case contient un grand entier.

### Q10

> [!INDICATION]
> Pour a), regarder le premier coefficient qui diffère et comparer les deux prix résiduels juste avant cette divergence.

> [!INDICATION]
> Pour b) et c), imaginer un meilleur concurrent pour le montant réduit. Comparer son ordre à celui du représentant après l'ajout de la même espèce aux deux.

#### Solution

**a)** Si $p<q$, les deux vecteurs gloutons diffèrent, puisque leurs valeurs diffèrent. Au premier rang de divergence, les préfixes ont consommé la même valeur. Le reste pour $p$ est donc strictement inférieur au reste pour $q$. Les quotients par la dénomination courante conservent l'ordre large et, puisqu'ils diffèrent, sont strictement ordonnés.

$$\boxed{G(p)<_\ell G(q)}$$

**b)** Le vecteur $G(p)-I_k$ représente $p-d_k$. S'il existait un représentant de cette valeur strictement plus grand au sens lexicographique, on pourrait lui ajouter $I_k$. L'ajout conserve le premier rang de divergence et donnerait un représentant de $p$ strictement plus grand que $G(p)$.

$$\boxed{G(p-d_k)=G(p)-I_k}$$

**c)** Le vecteur $M(p)-I_k$ représente également $p-d_k$ dans l'hypothèse de cette question. Ajouter le même $I_k$ à deux représentants préserve leur ordre pour $\sqsubseteq$, car leurs tailles augmentent toutes deux de un et l'ordre lexicographique est conservé. Un représentant strictement meilleur que $M(p)-I_k$ fournirait, par cet ajout, un représentant strictement meilleur que $M(p)$.

$$\boxed{M(p-d_k)=M(p)-I_k}$$

> [!METHODE]
> Dans une preuve sur l'ordre lexicographique, isoler le premier rang de différence. Ici, tout préfixe commun vaut la même somme dans les deux vecteurs. Après sa soustraction, les deux restes conservent donc l'écart initial. Au dernier rang, la dénomination $1$ garantit que le vecteur code intégralement le prix, ce qui assure l'existence d'un rang de divergence.

> [!METHODE]
> La preuve de retrait transforme un meilleur concurrent hypothétique en meilleur concurrent du problème initial. Pour c), vérifier d'abord la comparaison des tailles. Le départage lexicographique intervient quand ces tailles sont égales. Il assure l'identité des vecteurs demandée par l'énoncé.

### Q11

> [!INDICATION]
> Si les deux représentants ont une dénomination en commun, tenter de construire un contre-exemple strictement plus petit à l'aide de Q10.

> [!INDICATION]
> Pour la borne de gauche, comparer les intervalles de prix dans lesquels le plus gros choix glouton serait $d_i$ ou $d_{i-1}$. Pour celle de droite, appliquer la minimalité au prix réduit de la plus petite dénomination présente dans $M(w)$.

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

> [!METHODE]
> Choisir le plus petit contre-exemple donne une information sur tous les montants inférieurs à $w$. Après avoir retiré une espèce du représentant optimal, le nouveau montant entre dans cet intervalle. On peut alors remplacer son représentant optimal par son glouton et exploiter une propriété spécifique des premiers choix gloutons.

L'indice $i$ désigne la plus grosse dénomination de $M(w)$ et $j$ la plus petite, car les $d_k$ décroissent. Dans la borne de droite, retirer l'espèce $d_j$ laisse le plus grand prix résiduel parmi les retraits possibles. La condition sur ses premières composantes donne directement l'inégalité stricte voulue.

### Q12

> [!INDICATION]
> Comparer les deux bornes avant, au niveau et après le rang $j$. Le suffixe de la borne supérieure a une propriété déterminante.

> [!INDICATION]
> Énumérer les couples d'indices possibles. Pour réfuter la canonicité avec un candidat, quelle comparaison suffit à sa valeur ?

> [!INDICATION]
> Pour le système européen, calculer une base gloutonne par choix de $i$, puis établir une ligne de calcul pour les différents rangs de troncature.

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

> [!METHODE]
> L'encadrement est lexicographique. Jusqu'au rang $j-1$, une divergence placerait le vecteur du même côté des deux bornes. Au rang $j$, la différence entre les bornes est d'une unité, ce qui réduit la discussion à deux entiers. Le suffixe nul de $M(w)$ élimine le cas de l'égalité au rang $j$.

Pour vérifier le calcul d'un candidat, on peut travailler avec sa valeur et sa taille sans construire son tableau. Par exemple, pour $i=8$, la base est le glouton de $4$, soit deux pièces de $2$. En s'arrêtant au rang $8$, on ajoute une troisième pièce de $2$ et le montant obtenu vaut $6$. En s'arrêtant au rang $9$, on ajoute une pièce de $1$ et on obtient $5$ avec trois espèces. Les paiements gloutons utilisent deux espèces pour $6$ et une seule pour $5$, ce qui redonne les écarts $1$ et $2$.

> [!METHODE]
> On peut aussi prouver directement la canonicité de l'euro par des échanges. Pour $u$ dans $\{1,10,100\}$, un minimum exclut deux pièces de $u$, trois pièces de $2u$, ainsi que deux pièces de $2u$ accompagnées d'une pièce de $u$. Ces paquets se remplacent respectivement par $2u$, par $5u$ et $u$, et par $5u$. Les pièces de dénominations $u$ et $2u$ pèsent donc ensemble au plus $4u$. Pour $u$ dans $\{1,10\}$, un minimum contient au plus une pièce de $5u$, puisque deux se remplacent par $10u$.
>
> On part de $u=1$, en dessous duquel la contribution est nulle. Si les espèces strictement inférieures à $u$ pèsent au plus $u-1$, celles strictement inférieures à $2u$ pèsent au plus $2u-1$. Le paquet des dénominations $u$ et $2u$ porte la borne à $5u-1$ en dessous de $5u$. Si $10u$ existe, on obtient de même la borne $10u-1$ en dessous de $10u$. Ainsi, à chaque rang, les espèces inférieures pèsent moins que la dénomination courante. La multiplicité de cette dernière est donc le quotient glouton du prix résiduel.

## Bilan

**Listes et occurrences.** Travailler sur les positions pour compter les extraits et utiliser l'ordre des listes pour insérer, filtrer ou annuler des espèces.

**Programmation dynamique.** Écrire d'abord l'invariant sur les espèces déjà traitées. Le sens décroissant des montants permet ensuite d'utiliser un seul tableau en gardant une mise à jour par occurrence.

**Glouton et preuve de canonicité.** Prouver séparément la faisabilité et l'optimalité. Le passage aux multiplicités permet de calculer le glouton par quotients, et le retrait commun ramène la preuve à des prix plus petits. À revoir en priorité, la distinction entre quantité et valeur, le premier rang de divergence et l'argument du plus petit contre-exemple.
