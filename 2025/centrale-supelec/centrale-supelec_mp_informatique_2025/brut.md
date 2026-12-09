# Centrale-Supélec MP — Informatique 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'épreuve d'option informatique (4 heures, calculatrice autorisée) comporte 42 questions. Elle construit une file de priorité persistante, étudie les minima pour un ordre produit, puis applique cette notion aux langages réguliers et aux chemins d'un réseau ferroviaire. Les programmes sont en OCaml. On distingue l'ordre produit, noté $\preceq$, de l'ordre lexicographique utilisé par le tas. Les comparaisons d'étiquettes du tas sont comptées à coût constant, comme dans l'énoncé.

## Partie I — Une file de priorité

**I.1 — Tas d'appariement**

### Q1
#### Solution

```ocaml
type 'a arbre = Vide | Noeud of 'a * 'a arbre list

let min_valeur = function
  | Vide -> invalid_arg "min_valeur"
  | Noeud (x, _) -> x
```

Par transitivité des inégalités le long de chaque branche, la racine est inférieure ou égale à toute étiquette. **Coût dans le pire cas : $\Theta(1)$.**

### Q2
#### Solution

```ocaml
let fusion a b =
  match a, b with
  | Vide, h | h, Vide -> h
  | Noeud (x, f), Noeud (y, g) ->
      if x <= y then Noeud (x, b :: f)
      else Noeud (y, a :: g)
```

La seule nouvelle relation parent-enfant respecte l'ordre de tas ; les deux arbres initiaux ne sont pas modifiés.

### Q3
#### Solution

```ocaml
let insere x h = fusion (Noeud (x, [])) h
```

La création d'une feuille et la fusion sont à coût constant : **$\Theta(1)$ dans le pire cas**.

### Q4
#### Solution

Notons $x(f_1,\ldots,f_k)$ un nœud d'enfants $f_1,\ldots,f_k$, de gauche à droite. Après les insertions, le tas est $0(6,5,4,3,2,1)$. La première suppression apparie les feuilles en $5(6),3(4),1(2)$, puis donne $1(5(6),3(4),2)$. À la seconde suppression, les deux premiers enfants donnent $3(5(6),4)$, à fusionner avec $2$. **Tas final :**

```text
2
└─ 3
   ├─ 5
   │  └─ 6
   └─ 4
```

### Q5
#### Solution

```ocaml
let rec fusion_par_paires = function
  | [] -> Vide
  | [a] -> a
  | a :: b :: r ->
      let p = fusion a b in
      let h = fusion_par_paires r in
      fusion p h
```

La paire de gauche est formée à la descente ; elle est fusionnée avec le résultat de toutes les paires à sa droite à la remontée.

### Q6
#### Solution

```ocaml
let suppression_min = function
  | Vide -> Vide
  | Noeud (_, enfants) -> fusion_par_paires enfants
```

Pour $k$ enfants, le coût est $\Theta(1+k)$. Il peut y avoir $n-1$ enfants dans un tas à $n$ nœuds, notamment après des insertions strictement croissantes. **Pire cas : $\Theta(n)$.**

**I.2 — Tri par tas**

### Q7
#### Solution

```ocaml
let tri l =
  let h = List.fold_left (fun t x -> insere x t) Vide l in
  (* extraire : 'a arbre -> 'a list ; trie le contenu du tas. *)
  let rec extraire t =
    match t with
    | Vide -> []
    | Noeud _ -> min_valeur t :: extraire (suppression_min t)
  in
  extraire h
```

Le tas contient initialement toutes les occurrences de la liste. Chaque extraction restitue la plus petite occurrence restante. Les $n$ insertions et les $n$ lectures et suppressions du minimum ont, globalement, un coût en **$O(n\log n)$** par le résultat admis.

### Q8
#### Solution

Pour une liste strictement décroissante, parcourue de gauche à droite par `fold_left`, chaque insertion rend l'ancien tas fils unique de la nouvelle racine. Le tas est une chaîne ; chaque suppression coûte $\Theta(1)$. La lecture de la liste et la production des $n$ éléments imposent un coût au moins linéaire. **Meilleur cas : $\Theta(n)$.**

## Partie II — Optimums de Pareto

### Q9
#### Solution

**(d) domine strictement (b) et (f).** Son poids $(5,1,40)$ améliore le prix de $(5,1,50)$ à durée et nombre de correspondances égaux. Par rapport à $(5,2,100)$, il améliore le nombre de correspondances et le prix, à durée égale.

**II.1 — Notion d'optimum de Pareto et ordre partiel**

### Q10
#### Solution

Si $y\prec x$ pour l'ordre produit, alors, au premier indice où leurs attributs diffèrent, celui de $y$ est strictement plus petit. Ainsi $y$ précède strictement $x$ pour l'ordre lexicographique. Si $x$ est le minimum lexicographique de $X$, un tel $y\in X$ n'existe pas : **$x\in\min(X)$**.

**II.2 — Cas de la dimension 1**

### Q11
#### Solution

```ocaml
let element_minimal = function
  | [] -> invalid_arg "element_minimal"
  | x :: r -> List.fold_left min x r
```

L'accumulateur est le minimum du préfixe lu.

**II.3 — Cas de la dimension 2**

### Q12
#### Solution

$$\boxed{\{(1,3),(2,2),(4,1)\}}$$

### Q13
#### Solution

```ocaml
type tuple = int * int

let inferieur ((a, b) : tuple) ((c, d) : tuple) =
  a <= c && b <= d
```

### Q14
#### Solution

$$\boxed{1\leq \operatorname{card}(\min(X))\leq n}$$

Le minimum lexicographique du fini non vide $X$ est minimal d'après Q10, et $\min(X)\subseteq X$. La borne inférieure est atteinte pour les $(i,i)$, $1\leq i\leq n$, qui forment une chaîne. La borne supérieure est atteinte pour les $(i,-i)$ aux mêmes indices, deux à deux incomparables.

### Q15
#### Solution

Désignons les couples, **dans l'ordre du tri**, par $A=(1,3)$, $B=(1,4)$, $C=(2,2)$, $D=(2,9)$, $E=(3,3)$, $F=(4,1)$ et $G=(5,7)$. La trace de `w` est :

```text
-> w [A;B;C;D;E;F;G]
  -> w [A;C;D;E;F;G]
    -> w [C;D;E;F;G]
      -> w [C;E;F;G]
        -> w [C;F;G]
          -> w [F;G]
            -> w [F]
            <- [F]
          <- [F]
        <- [C;F]
      <- [C;F]
    <- [C;F]
  <- [A;C;F]
<- [A;C;F]
```

### Q16
#### Solution

Le tri termine par hypothèse. Pour `w`, le variant est la longueur de son argument, entier naturel. Si la longueur vaut au moins deux, chacun des deux appels récursifs possibles reçoit une liste de longueur diminuée de un. Sinon, il n'y a pas d'appel récursif. **La fonction termine.**

### Q17
#### Solution

À chaque étape non terminale, `w` fait un test sur deux couples d'entiers et un nombre constant d'opérations de liste ; elle passe de la longueur $m$ à $m-1$. Son coût est $\Theta(n)$ pour $n\geq 1$. En incluant le tri, **la complexité est en $O(n\log n)$**.

### Q18
#### Solution

Montrons par récurrence sur la longueur que `w` rend les éléments minimaux de toute liste triée lexicographiquement sans doublons. Le résultat est immédiat en longueur zéro ou un. Soit une liste `x :: y :: z`. Par Q10, $x$ est minimal.

- Si $x\preceq y$, alors $x\prec y$ puisqu'ils sont distincts. Supprimer $y$ conserve les minimaux : tout autre élément dominé par $y$ l'est aussi par $x$. L'appel sur `x :: z` convient par récurrence.
- Sinon, notons $x=(a,b)$ et $y=(c,d)$. Le tri impose $a\leq c$, donc $d<b$. Tout couple de `z` dominé par $x$ a une première coordonnée au moins égale à $c$ par le tri, et une seconde au moins égale à $b$, donc supérieure à $d$. Il est alors dominé par $y$. Retirer $x$ ne crée donc aucun nouveau minimal dans la queue ; il faut restituer $x$ en plus des minimaux de `y :: z`, comme le fait la fonction.

Les sous-listes sont toujours triées sans doublons. Le tri initial ne change pas l'ensemble : **la spécification est vérifiée**.

**II.4 — Cas général**

### Q19
#### Solution

```ocaml
let existe_plus_petit u liste =
  List.exists (fun v -> inferieur v u) liste
```

Ici et en Q20–Q21, `inferieur` est le prédicat abstrait de II.4.

### Q20
#### Solution

```ocaml
let ajoute_plus_petit u liste =
  u :: List.filter (fun v -> not (inferieur u v)) liste
```

### Q21
#### Solution

```ocaml
let elements_minimaux liste =
  List.fold_left
    (fun m u ->
       if existe_plus_petit u m then m
       else ajoute_plus_petit u m)
    [] liste
```

L'accumulateur `m` contient exactement les minimaux du préfixe traité. Dans un ensemble fini, tout élément est supérieur ou égal à un minimal, par descente finie. Un ancien élément domine donc le nouveau $u$ si et seulement si un ancien minimal le domine. Dans ce cas les minimaux sont inchangés ; sinon $u$ devient minimal et seuls les anciens minimaux dominés par $u$ cessent de l'être. Ceci établit l'invariant à partir de `[]`. L'accumulateur est une antichaîne de $X$ : sa taille est au plus $k$. Les deux parcours font au plus $2k$ tests par élément, soit **$O(nk)$ appels à `inferieur`**.

## Partie III — Éléments minimaux d'un langage régulier

**III.1 — Éléments minimaux d'un langage**

### Q22
#### Solution

Le mot vide est inférieur ou égal à tout mot et strictement inférieur à tout mot non vide. S'il appartient à $L$, il en est donc l'unique minimal. Réciproquement, $\min(L)\subseteq L$ : si $\min(L)=\{\varepsilon\}$, alors $\varepsilon\in L$.

### Q23
#### Solution

Soit $\ell$ la plus petite longueur d'un mot de $L$. Les mots de cette longueur dans $L$ forment un ensemble fini non vide puisque $\Sigma$ est fini. Prenons son minimum lexicographique $u$. Un mot de $L$ strictement inférieur à $u$ devrait être plus court, ou de même longueur et strictement antérieur pour l'ordre lexicographique. Les deux cas sont impossibles. **$u$ est minimal.**

### Q24
#### Solution

$$\boxed{\min(L_1)=\{a^i b\mid i\geq 1\}}$$

Les expressions régulières $aa^*bb^*$ et $aa^*b$ dénotent respectivement $L_1$ et $\min(L_1)$. **Les deux langages sont réguliers.**

### Q25
#### Solution

**(a)** Si $j>i$, remplacer $a^i b^j c^k$ par $a^{i+1}b^{j-1}c^k$ donne un mot admissible strictement inférieur : un $b$ est devenu $a$. Si $j\leq i<k$, enlever le dernier $c$ donne un préfixe propre encore admissible. Il ne reste comme candidats que les mots $u=a^i b^j c^i$ avec $1\leq j\leq i$.

Si $v=a^h b^\ell c^m\in L_2$ vérifie $v\preceq u$, son premier $b$ ne peut tomber dans les $a$ de $u$, ni son premier $c$ avant les $c$ de $u$. Ainsi $h\geq i$ et $h+\ell\geq i+j$. Or $m\geq h\geq i$ et $|v|\leq |u|$. Il faut donc $m=h=i$ et $\ell=j$. D'où

$$\boxed{\min(L_2)=\{a^i b^j c^i\mid 1\leq j\leq i\}}$$

**(b)** Si un automate fini déterministe reconnaissait $L_2$, deux préfixes $a^r,a^s$, avec $1\leq r<s$, mèneraient au même état. Le suffixe $bc^r$ devrait alors donner le même verdict, alors que $a^rbc^r\in L_2$ et $a^sbc^r\notin L_2$. Le même suffixe distingue ces deux préfixes pour $\min(L_2)$. **Aucun des deux langages n'est régulier.**

### Q26
#### Solution

Prenons $L=L_2\cup\{a\}$. En retranchant le singleton régulier $\{a\}$, on retrouve $L_2$ ; par stabilité par différence, $L$ ne peut être régulier. En revanche $a$ est préfixe propre de tout mot de $L_2$, donc **$\min(L)=\{a\}$ est régulier**.

**III.2 — Automates finis non déterministes**

### Q27
#### Solution

Notons $R_{ij}$ l'union des lettres portées par les arcs de $i$ vers $j$ dans la figure 4, et $\varnothing$ en l'absence d'arc. Le symbole $+$ dénote l'union. Ajoutons une entrée ayant des arcs $\varepsilon$ vers 0 et 1, et une sortie atteinte depuis 2 par $\varepsilon$.

- **Élimination de 0.** Entre états restants $i,j\in\{1,2\}$, l'étiquette devient $S_{ij}=R_{ij}+R_{i0}R_{00}^*R_{0j}$. Depuis l'entrée, les étiquettes vers 1 et 2 deviennent respectivement $U_1=\varepsilon+R_{00}^*R_{01}$ et $U_2=R_{00}^*R_{02}$.
- **Élimination de 1.** L'étiquette d'entrée vers 2 devient $V=U_2+U_1S_{11}^*S_{12}$. La boucle en 2 devient $B=S_{22}+S_{21}S_{11}^*S_{12}$.
- **Élimination de 2.** L'expression de l'entrée à la sortie est **$VB^*$**, la dernière transition portant $\varepsilon$.

C'est l'expression de $L(A_1)$ en fonction des étiquettes orientées. L'extraction montre les lettres $a,c,c$, mais pas les flèches permettant d'attribuer chacune à un $R_{ij}$ ; elle ne fixe pas la simplification littérale.

**III.3 — Automates marqués**

### Q28
#### Solution

On note $\widehat q$ l'état de la première copie associé à $q$. La figure 5 et son langage donnent une entrée de 0 vers 1 sur $a,b$, des boucles en 1 sur $a,b,c$, et une sortie de 1 vers 2 sur $a,b$. Les deux lettres d'entrée sont nécessaires ; le séjour en 1 lit les lettres intérieures. Seules les transitions sur $a$ sont marquées.

**Initial : $\widehat 0$. Terminaux : $0,2$.** Voici les ensembles de destinations de l'automate ordinaire :

| Départ | $a$ | $b$ | $c$ |
|---|---|---|---|
| $\widehat 0$ | $1$ | $\widehat 1$ | $\varnothing$ |
| $\widehat 1$ | $1,2$ | $\widehat 1,\widehat 2$ | $\widehat 1$ |
| $\widehat 2$ | $\varnothing$ | $\varnothing$ | $\varnothing$ |
| $0$ | $1$ | $1$ | $\varnothing$ |
| $1$ | $1,2$ | $1,2$ | $1$ |
| $2$ | $\varnothing$ | $\varnothing$ | $\varnothing$ |

### Q29
#### Solution

Sur un chemin acceptant de $A^M$, on suit la première copie jusqu'à la première transition marquée, qui fait passer dans la seconde. On peut y lire tout le reste du chemin et atteindre le terminal d'origine. Réciproquement, un chemin acceptant de l'automate ordinaire part dans la première copie et finit dans la seconde ; son passage de l'une à l'autre correspond à une transition marquée. La projection qui oublie la copie donne un chemin acceptant de $A^M$ de même étiquette. **Les langages sont égaux.**

**III.4 — Automate des minimaux**

### Q30
#### Solution

$$\boxed{\min(L)=L\setminus\breve L}$$

En effet, on retire de $L$ exactement les mots strictement dominés par un mot de $L$. Les langages réguliers sont stables par différence.

### Q31
#### Solution

Les initiaux restent 0 et 1, le seul terminal reste 2. Avec les $R_{ij}$ de Q27, vus comme ensembles de lettres, voici la table des arcs de $\breve A_1^M$. Pour $i\in\{0,1\}$, posons $B_{ij}=\{y\in\Sigma_3\mid \exists x\in R_{ij},\ x<y\}$.

| Départ | Arrivée | Lettres non marquées | Lettres marquées |
|---|---|---|---|
| $i\in\{0,1\}$ | $j\in\{0,1,2\}$ | $R_{ij}\setminus B_{ij}$ | $B_{ij}$ |
| $2$ | $0$ ou $1$ | $\varnothing$ | $\varnothing$ |
| $2$ | $2$ | $\varnothing$ | $a,b,c$ |

Ici $B_{ij}=\{b,c\}$ si $a\in R_{ij}$, et $B_{ij}=\varnothing$ sinon, les autres étiquettes visibles étant des $c$. Un ancien $c$ parallèle à un $a$ de même sens devient marqué. **Les seules sorties de 2 sont les trois boucles marquées.** Comme en Q27, le sens des arcs de la figure 4 manque pour nommer tous les couples $(i,j)$ concernés.

### Q32
#### Solution

Soit $v\in L$ tel que $v\prec u$. Fixons un chemin acceptant de $v$ dans $A$ et arrêtons-le à sa **première** visite d'un terminal, après $r$ lettres. Jusque-là, aucune transition utilisée ne part d'un terminal. À l'étape $i\leq r$, on peut lire $u_i$ au lieu de $v_i$, par transition d'origine en cas d'égalité ou par transition marquée si $u_i>v_i$. On lit ensuite la fin de $u$ sur les boucles marquées du terminal.

Si $r<|u|$, au moins une boucle marquée est empruntée. Sinon $r=|v|=|u|$, et $v\prec u$ impose au moins une augmentation stricte de lettre. Le chemin est donc acceptant au sens marqué : **$\breve L\subseteq L(\breve A^M)$**.

### Q33
#### Solution

Fixons un chemin acceptant de $u$ dans $\breve A^M$. Jusqu'au premier terminal, on reconstruit un chemin de $A$ : pour une transition non marquée on conserve la lettre ; pour une transition marquée de $M'$ on choisit une transition d'origine de mêmes extrémités et de lettre strictement inférieure. Le mot $v$ ainsi lu mène à un terminal de $A$ ; il appartient à $L$ et $v\preceq u$.

Si le chemin marqué a continué après ce terminal, $v$ est strictement plus court que $u$. Sinon la marque exigée a été rencontrée avant ou lors de l'entrée au terminal, donc une lettre au moins est strictement inférieure. Dans les deux cas $v\prec u$ : **$L(\breve A^M)\subseteq\breve L$**.

### Q34
#### Solution

Par Q32–Q33, $\breve L$ est reconnu par l'automate marqué construit à partir d'un automate fini de $L$. Par Q29, il est reconnu par un automate fini ordinaire et est régulier. Q30 donne alors **la régularité de $\min(L)$**.

## Partie IV — Meilleurs chemins dans un graphe

### Q35
#### Solution

L'ordre OCaml sur `((temps, correspondances, prix), sommet)` compare d'abord les poids dans l'ordre lexicographique demandé. Le numéro du sommet ne départage que les priorités égales ; dans ce cas tout départage convient. **Extraire le couple minimal fournit à la fois la priorité et le sommet.**

### Q36
#### Solution

Notons $v:(T,C,P)$ une entrée de file. Les listes non mentionnées ne changent pas. La figure 6 extraite conserve les coûts mais pas toutes les pointes de flèches. Pour isoler la donnée manquante, notons $H_j$ l'insertion due à l'étiquette $(3\ \mathrm h,5\ \text{€})$ si son arc part de $j$, et aucune insertion sinon.

| Tour | Entrée retirée | Mise à jour de `d` | Entrées ajoutées à la file |
|---|---|---|---|
| 5 | $2:(3,0,88)$ | `d.(2) = [(3,0,88)]` | $4:(4,1,94)$, $5:(4,1,120)$ et $H_2$ |
| 6 | $4:(4,0,84)$ | `d.(4) = [(4,0,84)]` | $5:(5,1,90)$ et $H_4$ |
| 7 | $4:(4,1,94)$ | aucune | aucune |

En effet, les trajets (g) et (e) de la figure 3, à deux arcs, imposent respectivement $2\to5$ de coût $(1,32)$ et $4\to5$ de coût $(1,6)$ : via 1 ou 3 leurs poids auraient déjà été enfilés, et via 2 le trajet (e) exigerait un coût $(2,2)$ absent. Pour (f), les prolongements issus de 1 ou de 3 déjà traités ne donnent pas $(5,2,100)$ ; après le premier arc vers 2 il reste deux arcs totalisant $(2,12)$, soit les deux arcs $(1,6)$, par 4 puis 5. Au tour 7, **$(4,0,84)\preceq(4,1,94)$**, d'où le rejet.

Si $x$ est la destination de l'arc $(3,5)$, $H_2$ vaut $x:(6,1,93)$ s'il part de 2, et $H_4$ vaut $x:(7,1,89)$ s'il part de 4. Ces entrées éventuelles ne changent aucun des trois minimums extraits. Le tableau décrit les modifications de la file fournie sans attribuer une direction illisible à cet arc.

### Q37
#### Solution

`le_poids : poids -> poids -> bool` teste l'ordre produit ; `prolonge : poids -> arc -> poids` calcule le poids après un arc supplémentaire. On utilise les types du sujet.

```ocaml
let le_poids ((t,c,p) : poids) ((u,k,q) : poids) =
  t <= u && c <= k && p <= q

let prolonge ((t,c,p) : poids) (e : arc) : poids =
  (t + e.temps, c + 1, p + e.prix)

let dijkstra_pareto (g : reseau_ferroviaire) s =
  let d = Array.make (Array.length g) [] in
  let file = ref (insere ((0,-1,0), s) Vide) in
  while !file <> Vide do
    let p, v = min_valeur !file in
    file := suppression_min !file;
    if not (List.exists (fun q -> le_poids q p) d.(v)) then begin
      d.(v) <- p :: List.filter (fun q -> not (le_poids p q)) d.(v);
      List.iter
        (fun e -> file := insere (prolonge p e, e.dest) !file)
        g.(v)
    end
  done;
  d
```

Le test rejette aussi un poids déjà présent à l'identique.

### Q38
#### Solution

Entre deux occurrences du même sommet, supprimons le sous-chemin fermé, de $r\geq 1$ arcs. Les extrémités restent les mêmes. Temps et prix ne croissent pas et le nombre de correspondances diminue de $r$. Le nouveau poids est donc **strictement inférieur pour l'ordre produit**. Si tout le chemin a été supprimé, il reste le chemin vide de poids $(0,-1,0)$.

### Q39
#### Solution

Pour un suffixe d'arcs $S$, posons $D(S)=(\sum_{e\in S}t(e),|S|,\sum_{e\in S}p(e))$, les sommes portant sur les occurrences d'arcs. Prolonger un préfixe de poids $\pi$ par $S$ donne $\pi\oplus D(S)$. Si un autre chemin vers la fin du préfixe avait un poids strictement inférieur à $\pi$, le prolonger par le même suffixe donnerait un poids strictement inférieur au poids final, par invariance de l'ordre produit par translation. C'est impossible : **le poids du préfixe est optimal**.

### Q40
#### Solution

Toutes les étiquettes produites sont des poids de chemins, par construction. Les priorités défilées sont lexicographiquement non décroissantes : les nouvelles entrées prolongent l'entrée défilée par un arc et ont une priorité strictement supérieure à la sienne. Une étiquette acceptée ne peut donc pas être supprimée par une priorité ultérieure strictement meilleure pour l'ordre produit (Q10, implication stricte) ; l'égalité est rejetée ligne 6.

Supposons que la priorité courante $\pi$ en $v$ soit non optimale. Il existe un poids optimal $\rho\prec\pi$ en $v$ : prendre le minimum lexicographique parmi les poids de chemins inférieurs ou égaux à $\pi$, ensemble fini car les trois entiers sont minorés et bornés supérieurement par $\pi$. Soit un chemin de poids $\rho$. Ses préfixes sont optimaux par Q39, et tous leurs poids sont strictement antérieurs à $\pi$ dans l'ordre lexicographique.

Avant l'extraction de $\pi$, chacun de ces poids de préfixes a été accepté à son sommet : le poids initial est le premier traité ; dès que le poids précédent est accepté, le suivant est enfilé et doit être défilé avant $\pi$. Étant optimal, il ne peut être refusé que s'il a déjà été accepté à l'identique. Par récurrence, $\rho$ est dans `d.(v)` et fait échouer le test. Ainsi, **toute priorité qui passe le test est optimale**.

**Optimisation : supprimer la ligne 7.** Il suffit de faire `d.(v) <- p :: d.(v)` après le test, en conservant le rejet des égalités.

### Q41
#### Solution

**Terminaison.** D'après Q38, un chemin de poids optimal est élémentaire. Le graphe fini ne possède qu'un nombre fini de chemins élémentaires. Par Q40, seuls des couples (sommet, poids) optimaux sont acceptés, chacun au plus une fois. Chaque acceptation n'ajoute qu'un nombre fini d'entrées. Le nombre total d'insertions est donc fini, et chaque itération consomme une entrée : la boucle termine.

**Correction.** Tous les poids conservés sont optimaux par Q40. Inversement, soit un chemin de poids optimal. Le poids initial est accepté. Si le poids d'un préfixe est accepté, l'arc suivant fait enfiler le poids du préfixe suivant. Cette entrée finit par être défilée ; par Q39 elle est optimale, donc acceptée ou déjà présente à l'identique. Les poids acceptés restent dans le tableau. Par récurrence, le poids du chemin entier figure à destination. **Le tableau final contient exactement les poids demandés.**

### Q42
#### Solution

`chemins_pareto : reseau_ferroviaire -> int -> int -> arc list list` renvoie chaque chemin comme liste d'arcs dans l'ordre du trajet.

```ocaml
let chemins_pareto (g : reseau_ferroviaire) s t =
  let d = dijkstra_pareto g s in
  (* visite : int -> poids -> arc list -> arc list list -> arc list list
     Ajoute aux solutions acc les prolongements optimaux vers t
     du chemin inverse r, arrive en v avec le poids p. *)
  let rec visite v p r acc =
    if v = t then List.rev r :: acc
    else
      List.fold_left
        (fun sol e ->
           let q = prolonge p e in
           if List.mem q d.(e.dest) then visite e.dest q (e :: r) sol
           else sol)
        acc g.(v)
  in
  visite s (0,-1,0) [] []
```

La recherche n'emprunte que des préfixes optimaux ; elle les considère tous par Q39. Une branche ne répète aucun sommet par Q38, donc la recherche termine. **Deux chemins distincts de même poids ne sont pas confondus.**

## Bilan

Le tas réalise le tri et ordonne les extractions de Dijkstra, mais la sélection des solutions utilise l'ordre produit. Une frontière de Pareto finie est une antichaîne. Sur les mots, la stricte domination se reconnaît par une marque ; sur les chemins, la stabilité de la domination par prolongement permet de ne développer que les poids optimaux.
