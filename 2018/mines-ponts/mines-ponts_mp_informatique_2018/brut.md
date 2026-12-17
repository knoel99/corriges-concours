# Mines-Ponts MP — Informatique 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème comporte 24 questions, à traiter en 3 heures sans calculatrice. Il compare la recherche naïve d'un motif, la recherche par automate de Knuth–Morris–Pratt et la recherche simultanée de plusieurs motifs.

Une occurrence est repérée par sa **position de fin, numérotée à partir de 1**. Les programmes sont écrits en Caml, en syntaxe OCaml. Les mots ont le type `int list`, y compris en Q5 et Q20 où la signature imprimée emploie `string`. La constante `lambda` est celle de l'énoncé.

## Partie I — Recherche naïve d'un motif

### Q1
#### Solution

**Oui.** Prenons le motif `aaa` dans le texte `aaaa`. Ses occurrences se terminent en $y=3$ et $y'=4$. Le début de la seconde est en position $4-3+1=2$, strictement avant la fin de la première.

### Q2
#### Solution

Une occurrence ne peut finir ni avant la position $k$, faute de $k$ lettres lues, ni après la position $n$. Il y a donc au plus $n-k+1$ fins possibles. Pour une lettre $a$ de l'alphabet, le motif $a^k$ dans le texte $a^n$ se termine à chacune des positions de $k$ à $n$. Ainsi :

$$\boxed{N_{\max}=n-k+1}$$

### Q3
#### Solution

```ocaml
let longueur l =
  let rec compte n = function
    | [] -> n
    | _ :: suite -> compte (n + 1) suite
  in
  compte 0 l
```

Chaque maillon est visité une fois. Le temps est **$\Theta(n)$** pour une liste non vide, et la récursion est terminale.

### Q4
#### Solution

```ocaml
let rec prefixe (s : int list) t =
  match s, t with
  | [], _ -> true
  | _ :: _, [] -> false
  | a :: xs, b :: ys -> a = b && prefixe xs ys
```

On compare au plus $\min(k,n)$ paires de lettres. Cette borne est atteinte lorsque les listes coïncident sur toute la longueur de la plus courte. Le temps dans le pire cas est **$\Theta(1+\min(k,n))$**.

### Q5
#### Solution

```ocaml
let recherche_naive s t =
  let rec cherche fin reste =
    match reste with
    | [] -> []
    | _ :: suite ->
        if prefixe s reste then fin :: cherche (fin + 1) suite
        else cherche (fin + 1) suite
  in
  cherche (longueur s) t
```

Pour le suffixe de `t` commençant à la position $d$, `fin` vaut $d+k-1$. Cette valeur est insérée exactement si `s` est préfixe du suffixe. Les positions sont produites **dans l'ordre croissant**, sans sauter les chevauchements.

### Q6
#### Solution

La longueur du motif est calculée une seule fois, en $\Theta(k)$. Pour un suffixe du texte de longueur $\ell$, le test compare au plus $\min(k,\ell)$ lettres. Le motif $a^k$ et le texte $a^n$ réalisent ce maximum pour chacun des suffixes. Le temps dans le pire cas, pour ce programme et des mots non vides, est donc :

$$\boxed{\Theta\bigl(k+n\min(k,n)\bigr)}$$

En effet, la somme des $\min(k,\ell)$ pour $\ell$ allant de 1 à $n$ est au plus $n\min(k,n)$, et les suffixes de longueur au moins $n/2$ en réalisent à eux seuls une fraction constante. En particulier, **pour $k\le n$, le pire cas est en $\Theta(nk)$**.

## Partie II — Automates finis déterministes à repli

### Q7
#### Solution

Tant que l'état est strictement positif, chaque repli diminue son numéro d'au moins 1. Partant de $q$, on atteint donc 0 en au plus $q$ replis, puis on y reste par repli. Or $\delta(0,\alpha)$ est définie pour toute lettre $\alpha$. **Un exposant convenable existe** ; même si on en exige un strictement positif, $q+1$ convient.

Pour le fonctionnement de l'automate, on prend le plus petit exposant **$j\ge 0$** qui convient : une transition déjà définie est suivie sans repli, conformément à l'exemple de l'énoncé.

### Q8
#### Solution

L'état initial est 0, l'unique état final est 3. Voici la table complète :

| État | $a$ | $b$ |
|---|---:|---:|
| 0 | 1 | 0 |
| 1 | 1 | 2 |
| 2 | 3 | 0 |
| 3 | 1 | 2 |

Les replis de $A_1$ peuvent être conservés : ils ne sont plus utilisés.

### Q9
#### Solution

**Le langage est l'ensemble des mots de $\{a,b\}^*$ qui se terminent par `aba`.**

### Q10
#### Solution

Avec les types du sujet, dont voici l'écriture en OCaml :

```ocaml
type 'a vect = 'a array

type afdr = {
  final : bool vect;
  transition : int vect vect;
  repli : int vect
}

let copie_vect = Array.copy

let copie_afdr a =
  { final = copie_vect a.final;
    transition = Array.map copie_vect a.transition;
    repli = copie_vect a.repli }
```

`Array.map` crée un nouveau tableau extérieur et `copie_vect` crée une nouvelle ligne à chaque appel. **Aucun tableau n'est partagé avec l'entrée.**

### Q11
#### Solution

```ocaml
let enleve_repli a =
  let b = copie_afdr a in
  let d = b.transition in
  for q = 1 to Array.length b.final - 1 do
    for c = 0 to lambda - 1 do
      if d.(q).(c) = -1 then
        d.(q).(c) <- d.(b.repli.(q)).(c)
    done
  done;
  b
```

La ligne 0 est complète. Par récurrence sur $q$, à l'entrée dans la ligne $q$, la ligne de $\rho(q)$ est complète et donne les destinations effectives, puisque $\rho(q)<q$. Recopier l'une de ses cases remplace donc exactement un repli suivi du traitement de la même lettre. Les transitions déjà définies sont conservées. L'état après chaque lettre, donc le langage accepté, est inchangé.

La copie et le parcours de la table prennent un temps **$\Theta(k\lambda)$**, où $k$ est ici le nombre d'états.

### Q12
#### Solution

Partir de l'état 0 avec un compteur nul et une liste vide. Pour chaque lettre, dans l'ordre du mot :

1. incrémenter le compteur et suivre la transition de cette lettre ;
2. si l'état atteint est final, placer la valeur du compteur en tête de liste.

Renvoyer la liste renversée. Après la lettre d'indice $i$, l'état est celui atteint sur le préfixe de longueur $i$ : le test enregistre exactement les indices demandés. Chaque lettre coûte un temps constant, et le renversement porte sur au plus $n$ indices. **Le temps est en $O(n)$.**

### Q13
#### Solution

```ocaml
let occurrences a liste =
  let rec lire i q acc = function
    | [] -> List.rev acc
    | c :: suite ->
        let p = a.transition.(q).(c) in
        let acc' = if a.final.(p) then i :: acc else acc in
        lire (i + 1) p acc' suite
  in
  lire 1 0 [] liste
```

Le temps est **$\Theta(n)$** pour $n\ge 1$, indépendamment du nombre d'états et de $\lambda$ : les tableaux de l'AFDC sont déjà construits et leurs accès sont directs.

## Partie III — Automate de Knuth–Morris–Pratt

### Q14
#### Solution

L'état initial est 0, l'ensemble final est $\{5\}$. Un tiret désigne une transition non définie.

| État | $a$ | $b$ | $c$ | Repli |
|---|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 |
| 1 | — | 2 | — | 0 |
| 2 | 3 | — | — | 0 |
| 3 | — | 4 | — | 1 |
| 4 | — | — | 5 | 2 |
| 5 | — | — | — | 0 |

### Q15
#### Solution

**Le langage reconnu est $\Sigma^*s$**, l'ensemble des mots dont $s$ est un suffixe.

### Q16
#### Solution

Notons $P_i=u_1\ldots u_i$ et $P_0=\varepsilon$. Un *bord* de $P_i$ est un préfixe propre qui en est aussi un suffixe.

**La formule est fausse pour $i=1$.** On a $\rho(1)=0$, alors que tout repli de $\rho(0)$ donne 0 et que $\delta(0,u_1)=1$. Il faut initialiser $\rho(1)$ à 0 et établir la formule pour $2\le i\le k$.

Pour ces indices, les longueurs des bords de $P_{i-1}$ sont, dans l'ordre décroissant, $\rho(i-1)$ puis ses replis successifs jusqu'à 0. En effet, si $P_r$ est le plus long bord, les bords strictement plus courts sont exactement les bords de $P_r$ : leurs lettres de fin peuvent se lire sur ce suffixe $P_r$.

Un bord non vide de $P_i$, de longueur $h+1$, s'obtient exactement en prolongeant un bord de longueur $h$ de $P_{i-1}$ pour lequel $u_{h+1}=u_i$. Cela se vérifie en retirant, ou en ajoutant, la dernière lettre. Pour $h>0$, la transition définie sur $u_i$ est précisément celle d'un tel prolongement et mène à $h+1$. À l'état 0, la transition mène à 1 si $u_i=u_1$, à 0 sinon. La première transition définie donne donc la longueur du plus long bord prolongeable augmentée de 1, ou 0 en l'absence de prolongement. Pour l'exposant minimal $j\ge 0$ de la question :

$$\boxed{\rho(i)=\delta\bigl(\rho^j(\rho(i-1)),u_i\bigr)\qquad(2\le i\le k)}$$

### Q17
#### Solution

```ocaml
let automate_kmp s =
  let u = Array.of_list s in
  let k = Array.length u in
  let d = Array.init (k + 1) (fun _ -> Array.make lambda (-1)) in
  let r = Array.make (k + 1) 0 in
  let f = Array.make (k + 1) false in
  Array.fill d.(0) 0 lambda 0;
  for i = 1 to k do
    d.(i - 1).(u.(i - 1)) <- i
  done;
  for i = 2 to k do
    let c = u.(i - 1) in
    let p = ref r.(i - 1) in
    while d.(!p).(c) = -1 do
      p := r.(!p)
    done;
    r.(i) <- d.(!p).(c)
  done;
  f.(k) <- true;
  { final = f; transition = d; repli = r }
```

La première boucle installe les transitions directes ; la seconde calcule les replis dans l'ordre des préfixes. Les cases `r.(0)` et `r.(1)` gardent la valeur 0.

### Q18
#### Solution

Posons $p_i=\rho^{j_i}(\rho(i-1))$. Aucun des $j_i$ replis essayés avant la transition définie ne part de 0, puisque la ligne 0 est complète. Chacun diminue donc le numéro d'état d'au moins 1 :

$$p_i\le \rho(i-1)-j_i.$$

Une transition directe de l'automate KMP mène au plus à l'état suivant. Par Q16, pour $i\ge 2$, on a donc $\rho(i)\le p_i+1$. Pour $i=1$, on a $j_1=0$ et $\rho(1)=0$. Ainsi, dans tous les cas :

$$\boxed{\rho(i)\le \rho(i-1)+1-j_i}$$

En isolant $j_i$ et en sommant, les différences de replis se télescopent. Comme $\rho(0)=0$ :

$$\sum_{i=1}^k j_i\le k-\rho(k).$$

**Le nombre total de replis effectués est en $O(k)$.**

### Q19
#### Solution

La table des transitions contient $(k+1)\lambda$ cases à initialiser. La conversion du motif, les tableaux unidimensionnels et la pose des transitions directes coûtent $O(k)$, et l'initialisation de la ligne 0 coûte $O(\lambda)$. Le calcul de `r` coûte $O(k+\sum_{i=1}^k j_i)$, soit $O(k)$ par Q18. L'initialisation de la table impose à elle seule une borne inférieure du même ordre que le coût total :

$$\boxed{T_{\mathrm{construction}}=\Theta(k\lambda)}$$

### Q20
#### Solution

```ocaml
let recherche_kmp s t =
  occurrences (enleve_repli (automate_kmp s)) t
```

Par Q15, le préfixe du texte de longueur $y$ est accepté exactement si le motif se termine en $y$. La construction et la complétion de l'automate à $k+1$ états coûtent $\Theta(k\lambda)$ ; la lecture coûte $\Theta(n)$. Ainsi :

$$\boxed{T_{\mathrm{KMP}}=\Theta(k\lambda+n)}$$

À alphabet fixé, le temps est **linéaire en $k+n$**, contre un pire cas en $\Theta(kn)$ en Q6 pour $k\le n$.

## Partie IV — Ensemble de motifs et automates à repli arborescents

### Q21
#### Solution

Les chemins étiquetés lisibles depuis 0 correspondent à `a`, `b`, `aa`, `ab`, `ba`, menant respectivement aux états 1, 2, 3, 4, 5. **Ni les doubles cercles ni les destinations des pointillés ne sont lisibles dans l'extraction.** Par exemple, `aa` mène à 3, mais son acceptation dépend du caractère final de 3.

Avec la figure complète, on relève les états finals et complète chaque transition absente à l'aide des replis comme en Q8. **Si** les replis sont ceux des plus longs suffixes propres présents dans l'arbre et si les états finals sont exactement les trois feuilles, le langage est celui des mots terminés par `aa`, `ab` ou `ba`. Cette identification est conditionnelle : le langage exact de $A_2$ n'est pas déterminé par le texte seul.

### Q22
#### Solution

Voici un AFDR convenable, d'état initial 0 et d'ensemble final **$\{3,4,5\}$**.

| État | Préfixe | $a$ | $b$ | $c$ | Repli |
|---|---|---:|---:|---:|---:|
| 0 | $\varepsilon$ | 0 | 1 | 0 | 0 |
| 1 | `b` | 2 | — | 3 | 0 |
| 2 | `ba` | 4 | 5 | — | 0 |
| 3 | `bc` | — | — | — | 0 |
| 4 | `baa` | — | — | — | 0 |
| 5 | `bab` | — | — | — | 1 |

### Q23
#### Solution

```ocaml
let rec recherche_dictionnaire_kmp motifs t =
  match motifs with
  | [] -> []
  | s :: autres ->
      let ici = recherche_kmp s t in
      ici @ recherche_dictionnaire_kmp autres t
```

Soit $m=|S|$ et soit $L$ la somme des longueurs des motifs. On construit un automate par motif et on lit $m$ fois le texte. Chaque concaténation recopie seulement la liste `ici`, de longueur au plus $n$. Le coût est donc $O(\lambda L+mn)$, d'où, pour une longueur maximale $k$ :

$$\boxed{T=O\bigl(m(k\lambda+n)\bigr)}$$

Le dictionnaire vide renvoie immédiatement `[]`.

### Q24
#### Solution

Construire un **arbre des préfixes** des motifs, de racine $\varepsilon$, avec une arête par prolongement d'une lettre. Marquer les nœuds qui représentent des motifs. Avec $M$ nœuds, on a $M\le 1+L$. Numéroter par profondeur croissante.

Le repli d'un nœud non racine est son plus long suffixe propre présent dans l'arbre. Calculer les replis et la table de transitions complète $D$ par **parcours en largeur** :

1. À la racine, garder les arcs vers ses fils et boucler sur 0 pour les lettres restantes. Chaque fils de la racine se replie sur 0.
2. Pour une vraie arête $q\xrightarrow{c}v$ de l'arbre, avec $q\ne 0$, garder cette transition et poser $\rho(v)=D(\rho(q),c)$. En l'absence d'arête sur $c$ depuis $q$, poser $D(q,c)=D(\rho(q),c)$. La ligne utilisée est déjà calculée, car le repli a une profondeur strictement inférieure.
3. Rendre final un nœud marqué **ou dont le repli est final** ; appliquer cette règle par profondeur croissante, avec la racine non finale. On tient ainsi compte des motifs suffixes d'un autre préfixe.
4. Lire le texte une seule fois, comme en Q13. L'état représente le plus long suffixe du texte lu présent dans l'arbre. Un état final signale donc exactement une position de fin à retenir.

Les difficultés sont de distinguer les arêtes de l'arbre des transitions ajoutées, d'ordonner le calcul des replis et de propager correctement les sorties. L'insertion des motifs et le calcul des tables coûtent $O(L+M\lambda)$. Pour la liste des **positions distinctes**, le temps total est :

$$\boxed{O(L+M\lambda+n)}$$

C'est $O(mk\lambda+n)$ pour un dictionnaire non vide, au lieu de $O(mk\lambda+mn)$ en Q23. Si l'on exige chaque couple (motif, position), on conserve aussi un lien vers le prochain suffixe marqué sur la chaîne des replis ; l'énumération ajoute un coût $O(z)$ pour $z$ couples produits.

## Bilan

L'automate transforme une recherche de facteurs en un test de suffixe après chaque lettre lue. Pour un motif, les bords permettent de calculer tous les replis en temps linéaire en sa longueur ; la représentation dense coûte $\Theta(k\lambda)$. Pour plusieurs motifs, l'arbre partage les préfixes et ramène la recherche à **une seule lecture du texte**.
