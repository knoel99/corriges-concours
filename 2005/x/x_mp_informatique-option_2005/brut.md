# X MP — Informatique (option) 2005 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

**Langage choisi** · Caml (syntaxe OCaml).

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, traite des « Circuits PLA et additionneurs ». La partie I (Q1 à Q13) construit des formes normales disjonctives réduites par opérations sur les masques de bits, puis en déduit des circuits PLA. La partie II (Q14 à Q18) construit des additionneurs et compare leur profondeur et leur nombre de portes.

## Partie I — Génération de circuits PLA

### Q1
#### Solution

Soit $p$ la position du bit à 1 le moins significatif de $x$. Dans $x-1$, ce bit passe à 0, les bits inférieurs passent à 1 et les bits supérieurs restent inchangés. Le ET de $x$ et de $x-1$ conserve donc exactement les bits à 1 de $x$ aux positions strictement supérieures à $p$. Il est nul si et seulement si $x$ a un seul bit à 1. **Sous l'hypothèse $x>0$, le test caractérise les puissances de 2.**

### Q2
#### Solution

Les bits à 1 de $x\mathbin{\oplus}y$ sont exactement les positions où les entrées diffèrent. On teste que le résultat est non nul et on applique Q1.

```ocaml
let aDistUn x y =
  let d = x lxor y in
  d <> 0 && (d land (d - 1)) = 0
```

Le nombre d'opérations est constant. **Temps $\Theta(1)$.**

### Q3
#### Solution

Les valeurs 1, 3, 4 et 6 de $h^{-1}(1)$ donnent chacune un minterme. Ils s'écrivent dans cet ordre.

$$
\boxed{h=x_0\overline{x_1}\overline{x_2}\lor x_0x_1\overline{x_2}\lor \overline{x_0}\overline{x_1}x_2\lor \overline{x_0}x_1x_2}
$$

### Q4
#### Solution

Dans chacune des deux paires successives de Q3, le facteur qui dépend de $x_1$ devient $\overline{x_1}\lor x_1$, soit 1.

$$
\boxed{h=\bigl(x_0\overline{x_2}\bigr)\lor\bigl(\overline{x_0}x_2\bigr)}
$$

Un produit qui couvrirait à la fois une affectation de chaque paire ne fixerait ni $x_0$ ni $x_2$. Il couvrirait alors aussi une affectation où $x_0$ et $x_2$ sont égaux, qui annule $h$. **Deux produits sont nécessaires.**

### Q5
#### Solution

Dans un produit valide, les bits à 1 de $v$ appartiennent au masque $m$. Une fusion est possible si les masques sont égaux et si les valeurs diffèrent sur un seul bit. Ce bit vaut 1 dans leur XOR. On l'efface du masque commun et le ET des valeurs conserve les seuls littéraux positifs communs.

```ocaml
type produit = { v : int; m : int }
type somme = produit list
type fnd = somme list

let varEliminable p q =
  p.m = q.m && aDistUn p.v q.v

let unifier p q =
  let difference = p.v lxor q.v in
  { v = p.v land q.v; m = p.m lxor difference }
```

L'appel à `unifier` suppose `varEliminable p q` vrai. **Les deux fonctions coûtent $\Theta(1)$.**

### Q6
#### Solution

On partitionne les produits d'après les 30 bits du masque, puis les 30 bits de la valeur. Chaque groupe terminal contient des produits identiques. On en conserve un représentant.

```ocaml
let unique (a : somme) : somme =
  let rec garder rang produits acc =
    match produits with
    | [] -> acc
    | [p] -> p :: acc
    | p :: _ when rang = 60 -> p :: acc
    | _ ->
        let bit = 1 lsl (rang mod 30) in
        let zeros, uns =
          List.partition
            (fun p ->
              let champ = if rang < 30 then p.m else p.v in
              (champ land bit) = 0)
            produits
        in
        let acc = garder (rang + 1) uns acc in
        garder (rang + 1) zeros acc
  in
  garder 0 a []
```

À chaque rang, les groupes sont disjoints et chaque occurrence est examinée au plus une fois. La profondeur est bornée par 60. **Le temps est $O(1+\ell)$, linéaire en $\ell$ pour une liste non vide.**

### Q7
#### Solution

Chaque tête est comparée aux produits de sa queue. Cela traite chaque paire de positions une fois. On élimine ensuite les produits obtenus plusieurs fois.

```ocaml
let nouveauxProduits (a : somme) : somme =
  let rec balayer reste acc =
    match reste with
    | [] -> unique acc
    | p :: suite ->
        let acc =
          List.fold_left
            (fun acc q ->
              if varEliminable p q then unifier p q :: acc else acc)
            acc suite
        in
        balayer suite acc
  in
  balayer a []
```

Il y a $\ell(\ell-1)/2$ tests et au plus autant de candidats à dédoublonner. Avec Q5 et Q6, **le temps est $\Theta(1+\ell^2)$ pour ce parcours.**

### Q8
#### Solution

On note les littéraux de $x_0$ à $x_2$, bit de poids faible en premier.

$$
a_0=\{\texttt{100},\texttt{110},\texttt{001},\texttt{011}\}
$$

Les deux premières écritures se fusionnent en supprimant $x_1$. Les deux dernières se fusionnent de la même manière. Les paires croisées diffèrent sur au moins deux variables.

$$
a_1=\{\texttt{1-0},\texttt{0-1}\}
$$

Les deux produits de $a_1$ diffèrent sur $x_0$ et sur $x_2$. La tentative suivante donne **$a_2=\varnothing$**, qui marque l'arrêt.

### Q9
#### Solution

On ajoute chaque niveau non vide en tête de la liste des niveaux déjà obtenus. On conserve toujours le niveau initial, y compris dans le cas de la fonction nulle.

```ocaml
let developper (a : somme) : fnd =
  let rec boucle courant niveaux =
    match nouveauxProduits courant with
    | [] -> niveaux
    | suivant -> boucle suivant (suivant :: niveaux)
  in
  boucle a [a]
```

Chaque fusion enlève un littéral. À partir de produits d'au plus $n$ littéraux, on ne peut donc obtenir plus de $n$ niveaux supplémentaires. On applique Q7 une fois sur chaque niveau, y compris sur le dernier niveau stocké.

$$
\boxed{T_{\mathrm{dev}}=\Theta\!\left(\sum_{i=0}^{k}(1+\ell_i^2)\right)}
$$

### Q10
#### Solution

Le produit $p$ est couvert par $q$ s'il comporte strictement plus de littéraux et si tous ceux de $q$ se retrouvent dans $p$ avec les mêmes signes. On vérifie l'inclusion stricte des masques, puis on compare les signes sur le masque de $q$.

```ocaml
let couvertPar p q =
  p.m <> q.m
  && (p.m land q.m) = q.m
  && (p.v land q.m) = q.v
```

Les littéraux supplémentaires peuvent alors être supprimés un à un pour passer de $p$ à $q$. **Temps $\Theta(1)$.**

### Q11
#### Solution

On rassemble les produits des niveaux, on dédoublonne, puis on conserve les produits pour lesquels aucune couverture stricte n'est trouvée.

```ocaml
let reduire (s : fnd) : fnd =
  let produits =
    unique
      (List.fold_left (fun acc niveau -> List.rev_append niveau acc) [] s)
  in
  let gardes =
    List.filter
      (fun p ->
        not (List.exists (fun q -> couvertPar p q) produits))
      produits
  in
  [gardes]
```

Un produit retiré est couvert par un produit conservé. En effet, la chaîne des couvertures strictes se termine puisque le nombre de littéraux décroît. Tout point qui satisfaisait un produit retiré satisfait donc encore un produit gardé. Réciproquement, les produits gardés appartiennent à la disjonction initiale. En outre, chaque produit engendré au cours du développement est égal à la disjonction de ses deux parents. L'ajouter à la somme des niveaux précédents ne change donc pas la fonction calculée. La disjonction des niveaux de `developper` est celle de $a_0$.

En posant $L=\sum_{i=0}^k\ell_i$, le parcours des niveaux coûte $O(k+1+L)$ et les recherches de couverture coûtent au plus $O(L^2)$.

$$
\boxed{T_{\mathrm{red}}=O\!\left(k+1+\left(\sum_{i=0}^{k}\ell_i\right)^2\right)}
$$

### Q12
#### Solution

Au niveau $i$, chaque produit a $i$ variables libres. On choisit ces variables, puis le signe de chacune des $n-i$ autres. Comme les niveaux sont sans doublons, on obtient

$$
\ell_i\le \binom{n}{i}2^{n-i}
$$

Sur tous les niveaux, un produit se code par trois choix pour chacune des $n$ variables (littéral positif, littéral négatif ou variable absente).

$$
\sum_{i=0}^{k}\ell_i\le 3^n
$$

La somme des carrés des longueurs est majorée par le carré de leur somme. La construction de $a_0$ est linéaire dans le nombre d'antécédents de 1, qui est au plus $2^n$. En ajoutant les coûts de Q9 et Q11, on obtient **une borne $O(9^n)$ dans le modèle à 30 bits du sujet.**

### Q13
#### Solution

**a)** Les inverseurs fournissent les littéraux négatifs. Chaque colonne de la partie ET réalise la conjonction des littéraux qui lui sont connectés. Dans la partie OU, chaque sortie reçoit les colonnes des produits de sa f.n.d. Un produit commun peut alimenter plusieurs sorties. Le produit vide vaut 1 et la somme vide vaut 0.

La table de vérité donne $g=\overline{x_0}\lor x_1$, car $g$ s'annule seulement pour $x_0=1$ et $x_1=0$. Pour $h$, on reprend les deux produits de Q4. Voici le schéma des connexions. Une croix indique la connexion d'une ligne à la colonne correspondante.

| Ligne | $P_1$ | $P_2$ | $P_3$ | $P_4$ |
| --- | :---: | :---: | :---: | :---: |
| ET · $x_0$ | | | × | |
| ET · $\overline{x_0}$ | × | | | × |
| ET · $x_1$ | | × | | |
| ET · $\overline{x_1}$ | | | | |
| ET · $x_2$ | | | | × |
| ET · $\overline{x_2}$ | | | × | |
| OU · $f_0$ | × | × | | |
| OU · $f_1$ | | | × | × |

**b)** Si $\mathcal P_i$ est l'ensemble des produits retenus pour $f_i$, le partage des colonnes identiques donne

$$
\boxed{k=\left|\bigcup_{i=0}^{m-1}\mathcal P_i\right|}
$$

**L'exemple utilise quatre colonnes.** Dans la grille régulière à deux lignes de littéraux par entrée et une ligne par sortie, le nombre d'emplacements de connexion est $k(2n+m)$. À pas de grille fixé, la surface de ces deux plans est proportionnelle à ce nombre. On réduit $k$ en simplifiant les f.n.d., en supprimant les produits déjà couverts par la réunion des autres et en choisissant, si possible, des produits communs aux sorties.

## Partie II — Génération de circuits combinatoires

### Q14
#### Solution

Le bit de somme est la parité des trois entrées. La retenue vaut 1 si au moins deux entrées valent 1. Il suffit que $x'$ et $y'$ valent 1, ou que $r'$ vaille 1 avec au moins l'une des deux autres entrées à 1.

```ocaml
type circuit =
  | Bit of int
  | Et of circuit * circuit
  | Ou of circuit * circuit
  | Non of circuit

let oux x y =
  Ou (Et (x, Non y), Et (Non x, y))

let bitAdd x y r =
  oux (oux x y) r

let bitRetenue x y r =
  Ou (Et (x, y), Et (Ou (x, y), r))
```

### Q15
#### Solution

On part d'une retenue nulle et on place la dernière retenue en position $n$.

```ocaml
type mot = circuit array

let addSerie (x : mot) (y : mot) : mot =
  let n = Array.length x in
  let z = Array.make (n + 1) (Bit 0) in
  let rec remplir i retenue =
    if i = n then z.(n) <- retenue
    else begin
      z.(i) <- bitAdd x.(i) y.(i) retenue;
      remplir (i + 1) (bitRetenue x.(i) y.(i) retenue)
    end
  in
  remplir 0 (Bit 0);
  z
```

Si $r_i$ entre à la position $i$ et $z_i$ est le bit de somme, Q14 donne

$$
x_i+y_i+r_i=z_i+2r_{i+1}
$$

En multipliant cette égalité par $2^i$ et en sommant, les retenues intermédiaires s'annulent. Les $n+1$ bits produits représentent donc $x+y$.

La dernière retenue traverse $n$ étages de profondeur constante. Pour des bits d'entrée disponibles au départ, **le temps de propagation est $\Theta(n)$**. Avec la réutilisation des sous-circuits construits, il y a **$\Theta(n)$ portes**. Si chaque sortie est dépliée en un arbre indépendant, la formule de la retenue au rang $i$ contient $\Theta(i)$ portes, car la retenue précédente y apparaît une fois. Chaque bit de somme réplique cette formule un nombre constant de fois. **La forêt entièrement dépliée a $\Theta(n^2)$ occurrences de portes.**

### Q16
#### Solution

Pour chaque position, on ouvre la branche de $x_i$ avec $s$ et celle de $y_i$ avec $\overline s$. La porte OU réunit les deux branches. On suppose les deux mots de même longueur.

```ocaml
let mux s (x : mot) (y : mot) : mot =
  let non_s = Non s in
  Array.init (Array.length x)
    (fun i -> Ou (Et (s, x.(i)), Et (non_s, y.(i))))
```

Quand $s'=1$, le circuit laisse passer $x_i$. Quand $s'=0$, il laisse passer $y_i$. **La profondeur ajoutée est constante.**

### Q17
#### Solution

On prend $b=\lfloor n/2\rfloor$ bits bas et $h=n-b$ bits hauts. Le calcul du bloc bas utilise la retenue entrante $r$. La sortie de rang $b$ de ce bloc sélectionne l'une des deux additions hautes précalculées. On sélectionne aussi la retenue finale du bloc haut.

```ocaml
let rec addPar (x : mot) (y : mot) r : mot =
  let n = Array.length x in
  if n = 1 then
    [| bitAdd x.(0) y.(0) r; bitRetenue x.(0) y.(0) r |]
  else
    let b = n / 2 in
    let h = n - b in
    let bas = addPar (Array.sub x 0 b) (Array.sub y 0 b) r in
    let xh = Array.sub x b h in
    let yh = Array.sub y b h in
    let haut0 = addPar xh yh (Bit 0) in
    let haut1 = addPar xh yh (Bit 1) in
    let haut = mux bas.(b) haut1 haut0 in
    Array.append (Array.sub bas 0 b) haut
```

La base résulte de Q14. Par récurrence, si $z_b$ désigne la valeur des $b$ bits bas et $c_b$ leur retenue sortante, le résultat bas vérifie

$$
x_b+y_b+r'=z_b+2^b c_b
$$

Le multiplexeur fournit le mot de valeur $x_h+y_h+c_b$. La concaténation représente la valeur suivante.

$$
z_b+2^b(x_h+y_h+c_b)=x+y+r'
$$

Les trois sous-circuits travaillent en parallèle. La sélection ajoute au plus trois portes sur un chemin, à chaque niveau. Un chemin de la retenue finale qui passe à chaque division par la retenue du bloc haut traverse une porte de sélection ou davantage par division. **La profondeur est $\Theta(1+\log n)$ à partir des bits d'entrée.** Si les circuits d'entrée ont une profondeur maximale $D$, la profondeur totale est $O(D+1+\log n)$.

Avec réutilisation des circuits déjà construits, si $G(n)$ compte les portes, on a

$$
G(n)=G(b)+2G(h)+\Theta(n)
$$

La sélection construit un nombre linéaire de portes. Il y a trois appels par nœud interne et les feuilles se trouvent aux profondeurs $\lfloor\log_2 n\rfloor$ et $\lceil\log_2 n\rceil$ (une seule profondeur lorsque $n$ est une puissance de 2). À la profondeur $d$, le nombre de portes locales est $O(n(3/2)^d)$, car il y a au plus $3^d$ appels de taille au plus $\lceil n/2^d\rceil$. Leur somme est du même ordre que le nombre de feuilles. **Il y a $\Theta(n^{\log_2 3})$ portes construites.**

Dans la forêt entièrement dépliée, soit $C(n)$ le nombre de portes de la seule retenue finale et $F(n)$ celui de l'ensemble des sorties. Les entrées sont des feuilles et les constantes restent en place dans les formules. La retenue haute sélectionnée reprend deux fois le sélecteur bas et une fois chacune des deux retenues hautes.

$$
C(n)=2C(b)+2C(h)+4
$$

L'arbre de cette récurrence a quatre branches par nœud interne et la même plage de profondeurs que le précédent. Ainsi $C(n)$ est d'ordre $n^2$. Pour toute la forêt, les $h+1$ multiplexeurs recopient chacun deux fois la retenue basse, qui est retirée du mot bas avant concaténation.

$$
F(n)=F(b)+2F(h)+(2h+1)C(b)+4(h+1)
$$

Le terme local est d'ordre $n^3$. Les deux tailles de sous-blocs sont au plus $2n/3$ pour $n\ge 2$. On en déduit la majoration suivante.

$$
b^3+2h^3\le \frac89 n^3
$$

La récurrence donne **$\Theta(n^3)$ occurrences de portes dans la forêt dépliée.**

### Q18
#### Solution

Un PLA est programmable et régulier. Les produits peuvent être partagés entre sorties, qui se calculent en parallèle. Avec des portes d'arité arbitraire, le chemin comporte au plus une inversion, un étage ET et un étage OU.

La retenue finale d'une addition de deux mots de $n$ bits vaut 1 exactement lorsque $x+y\ge 2^n$. Les $2^n-1$ couples $(x,2^n-x)$ pour $1\le x<2^n$ sont des affectations vraies distinctes. Si un même produit est vrai sur deux de ces affectations, il est aussi vrai sur leur ET bit à bit. En effet, chaque littéral du produit avait la même valeur imposée dans les deux affectations. Comme les affectations sont distinctes et ont la même somme, leur ET efface au moins un bit à 1 de l'une d'elles. Sa somme est alors strictement inférieure à $2^n$, ce qui contredit la validité du produit.

**La seule retenue finale impose au moins $2^n-1$ colonnes** dans un PLA. La même borne s'applique à l'addition avec retenue entrante en fixant celle-ci à 0. Le nombre de colonnes et la surface de la grille croissent donc exponentiellement. Avec des portes binaires, la disjonction de ces produits demande de plus une profondeur $\Omega(n)$. Les additionneurs de Q15 et Q17 exploitent la factorisation du calcul des retenues et ont une taille polynomiale.

## Bilan

La représentation par masques rend les tests de fusion et de couverture constants. Elle donne une f.n.d. formée de produits maximaux parmi ceux qui ont été engendrés. La synthèse du PLA peut encore réduire le nombre de colonnes en utilisant des couvertures communes aux sorties. La structure d'un additionneur permet de conserver une taille polynomiale et, par précalcul des retenues possibles, de ramener la profondeur à l'ordre de $\log n$.
