# Mines-Ponts MP — Informatique 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Ce problème de 3 heures comporte 37 questions. Il relie les parcours de graphes, les morphismes d'automates et la construction de l'automate minimal d'un langage. Tous les automates sont déterministes et complets sur $\{a,b\}$. En Caml, l'état initial porte le numéro 0.

```ocaml
type automate = int * (int * int) array * bool array
type morphisme = int array
```

**Limite de lecture.** L'extraction conserve les noms des sommets et les étiquettes, mais pas les doubles cercles ni les flèches initiales. On note $i_j$ l'initial de $A_j$ et $f_j(s)$ la finalité de $s$ dans $A_j$. Les réponses dépendant d'un marquage perdu sont données en fonction de celui-ci.

## Partie I — Premiers exemples

### Q1
#### Solution

Chaque lettre échange les deux états. **Les mots de longueur paire sont acceptés si et seulement si l'initial est final ; les mots de longueur impaire le sont si et seulement si l'autre état est final.** Le double cercle manquant empêche de sélectionner la parité sur l'extrait.

### Q2
#### Solution

$a$ laisse l'état inchangé et $b$ échange les deux états. **La parité pertinente est celle du nombre de $b$** : un nombre pair conduit à l'initial, un nombre impair à l'autre état. Sont acceptées les parités correspondant aux états finals.

### Q3
#### Solution

Posons $X=(a+b)$. Pour **l'initial seul final**, l'expression est $(XX)^*$ ; pour **l'autre état seul final**, c'est $X(XX)^*$. Si les deux états sont finals, c'est $X^*$ ; si aucun ne l'est, c'est $\varnothing$.

### Q4
#### Solution

Posons $V=a^*(ba^*ba^*)^*$. Pour **l'initial seul final**, la réponse est $V$ ; pour **l'autre état seul final**, c'est $Vba^*$. Les deux autres marquages donnent respectivement $(a+b)^*$ pour deux états finals et $\varnothing$ pour aucun.

### Q5
#### Solution

La numérotation initial = 0, autre = 1 ne dépend pas du nom de l'initial. Voici l'instance paramétrée par les deux marques de finalité de la figure :

```ocaml
let instance_a2 e o : automate =
  (2, [|(0, 1); (1, 0)|], [|e; o|])
```

Ainsi, `instance_a2 true false` correspond aux nombres pairs de $b$, et `instance_a2 false true` aux nombres impairs.

## Partie II — États accessibles d'un automate

### Q6
#### Solution

```ocaml
let numero n l =
  let t = Array.make n (-1) in
  let rec remplir k = function
    | [] -> ()
    | x :: suite ->
        t.(x) <- k;
        remplir (k + 1) suite
  in
  remplir 0 l;
  t
```

### Q7
#### Solution

```ocaml
let etats_accessibles ((n, d, _) : automate) =
  let vu = Array.make n false and ordre = ref [] in
  let rec visiter p =
    if not vu.(p) then begin
      vu.(p) <- true;
      ordre := p :: !ordre;
      let a, b = d.(p) in
      visiter a;
      visiter b
    end
  in
  visiter 0;
  List.rev !ordre
```

Pour $r$ états accessibles, le parcours examine $2r$ transitions. Avec l'initialisation du tableau, le **temps est $\Theta(n+r)=\Theta(n)$** et l'espace est $O(n)$.

### Q8
#### Solution

```ocaml
let partie_accessible (aut : automate) : automate =
  let n, d, f = aut in
  let l = etats_accessibles aut in
  let num = numero n l in
  let anciens = Array.of_list l in
  let r = Array.length anciens in
  let transitions = Array.init r (fun k ->
    let a, b = d.(anciens.(k)) in
    (num.(a), num.(b))) in
  let finaux = Array.init r (fun k -> f.(anciens.(k))) in
  (r, transitions, finaux)
```

L'initial vient en tête de `l` ; les successeurs d'un état accessible sont accessibles.

## Partie III — Morphismes d'automates

**3.1 Exemples de morphismes d'automates**

### Q9
#### Solution

Notons $\bar i_2$ l'état de $A_2$ autre que $i_2$. Dans $A_3$, $E$ est l'état de départ : aucun des deux états $F,G$ ne peut mener à $E$, et $A_3$ est utilisé comme automate accessible en Q30.

| $q$ | $\varphi(q)$ |
|---|---|
| $E$ | $i_2$ |
| $F$ | $i_2$ |
| $G$ | $\bar i_2$ |

Soit **$(C,C,D)$ si $C$ est initial, $(D,D,C)$ sinon**.

### Q10
#### Solution

$a$ échange $H,I$ et échange $J,K$ ; $b$ passe d'une de ces paires à l'autre. **La paire parmi $\{H,I\},\{J,K\}$ contenant $i_4$ a pour image $i_2$, l'autre a pour image $\bar i_2$.** Par exemple, si les initiaux sont $H$ et $C$, les images dans l'ordre $H,I,J,K$ sont $C,C,D,D$.

### Q11
#### Solution

Depuis $A$ dans $A_1$, $a$ et $b$ ont la même destination $B$. Un morphisme imposerait donc que, depuis $\varphi(A)$ dans $A_2$, les deux lettres aient la même destination. Or $a$ fixe cet état et $b$ l'échange avec l'autre. **Aucun morphisme n'existe.**

### Q12
#### Solution

L'arc $b$ entre $L,M$ impose des images opposées ; l'arc $a$ entre $M,N$ impose des images égales. Ainsi, dans l'ordre $L,M,N$, le seul candidat est **$(u,\bar u,\bar u)$**, avec $u$ déterminé par l'image de l'initial. Les transitions sont compatibles avec ce tableau pour la grande liaison $N\xrightarrow{b}L$.

Le contrôle décisif est alors celui des doubles cercles : il faudrait que $f_5(L)=f_2(u)$ et que $M,N$ aient tous deux la finalité de $\bar u$. Une seule discordance suffit à exclure le morphisme. **L'extrait ne permet pas d'attester la discordance sur un état nommé** : les étiquettes de transition seules ne prouvent pas la non-existence demandée.

**3.2 Propriétés des morphismes d'automates**

### Q13
#### Solution

Par récurrence sur la longueur du mot, simultanément pour tout $q$,

$$\varphi(\delta_A^*(q,w))=\delta_B^*(\varphi(q),w).$$

C'est immédiat pour $\varepsilon$. Pour $\sigma v$, on applique l'hypothèse à $\delta_A(q,\sigma)$ et on utilise (3) sur la première lettre. Partant de $i_A$, la condition (2) donne le départ en $i_B$ ; par (4), les deux états d'arrivée sont finals simultanément. **Les langages sont égaux.**

### Q14
#### Solution

Une surjection entre ensembles finis de même cardinal est bijective. Son inverse est surjectif et envoie $i_B$ sur $i_A$. Pour $r\in Q_B$, appliquer (3) à $\varphi^{-1}(r)$ puis prendre l'image par $\varphi^{-1}$ donne

$$\varphi^{-1}(\delta_B(r,\sigma))=\delta_A(\varphi^{-1}(r),\sigma).$$

Enfin $r\in F_B$ équivaut à $\varphi^{-1}(r)\in F_A$ par (4). **L'inverse est un morphisme.**

### Q15
#### Solution

Soient $\varphi:A\to B$ et $\psi:B\to C$. La composée est surjective et envoie $i_A$ sur $i_C$. Pour chaque transition, appliquer la commutation avec $\varphi$, puis avec $\psi$, donne

$$(\psi\circ\varphi)(\delta_A(q,\sigma))=\delta_C((\psi\circ\varphi)(q),\sigma).$$

La finalité de $q$ équivaut à celle de $\varphi(q)$, elle-même équivalente à celle de $\psi(\varphi(q))$. **La composée est un morphisme.**

**3.3 Existence de morphismes d'automates entre automates accessibles**

### Q16
#### Solution

Pour tout $r\in Q_B$, l'accessibilité donne un mot $w$ menant de $i_B$ à $r$. Par (2), (3) et la récurrence de Q13,

$$r=\varphi(\delta_A^*(i_A,w)).$$

Ainsi $\varphi$ est **surjective**. L'accessibilité de la cible suffit, sans utiliser (4).

### Q17
#### Solution

Chaque chemin depuis l'initial impose l'image de sa destination. On propage ces contraintes et on vérifie toute image déjà imposée.

```ocaml
let existe_morphisme ((n, d, f) : automate)
                     ((_, e, g) : automate) : bool * morphisme =
  let h = Array.make n (-1) in
  let rec imposer p r =
    if h.(p) <> -1 then h.(p) = r
    else begin
      h.(p) <- r;
      let pa, pb = d.(p) in
      let ra, rb = e.(r) in
      f.(p) = g.(r) && imposer pa ra && imposer pb rb
    end
  in
  let ok = imposer 0 0 in
  (ok, h)
```

En cas de succès, tous les états du premier automate ont été atteints et (2), (3), (4) sont vérifiées ; Q16 assure (1). En cas de conflit, aucune autre image ne pouvait être choisie le long du chemin qui l'a imposée.

## Partie IV — Constructions de morphismes d'automates

**4.1 Automate produit**

### Q18
#### Solution

Notons $h=i_4$ et $h_v=\delta_4^*(h,v)$. Les quatre sommets du losange sont $h,h_a,h_b,h_{ab}$ ; les deux lettres y commutent. Notons $e=f_2(i_2)$ et $o=f_2(\bar i_2)$. Le dessin de la partie accessible est donné par la table suivante ; la première ligne est initiale.

| Sommet | $a$ | $b$ | Finalité |
|---|---|---|---|
| $(E,h)$ | $(F,h_a)$ | $(G,h_b)$ | $e$ |
| $(F,h)$ | $(F,h_a)$ | $(G,h_b)$ | $e$ |
| $(F,h_a)$ | $(F,h)$ | $(G,h_{ab})$ | $e$ |
| $(G,h_b)$ | $(G,h_{ab})$ | $(F,h)$ | $o$ |
| $(G,h_{ab})$ | $(G,h_b)$ | $(F,h_a)$ | $o$ |

**Il y a cinq états.** Si $h=H$, les noms $h_a,h_b,h_{ab}$ sont respectivement $I,J,K$.

### Q19
#### Solution

On code $(p,q)$ par $pm+q$, où $m$ est le nombre d'états du second automate.

```ocaml
let produit ((n, d, f) : automate) ((m, e, g) : automate) : automate =
  let id p q = p * m + q in
  let t = Array.init (n * m) (fun k ->
    let p, q = k / m, k mod m in
    let pa, pb = d.(p) in
    let qa, qb = e.(q) in
    (id pa qa, id pb qb)) in
  let finaux = Array.init (n * m) (fun k ->
    f.(k / m) && g.(k mod m)) in
  (n * m, t, finaux)
```

### Q20
#### Solution

Un mot $w$ atteint $(q,q')$ dans le produit. Par définition des transitions, il atteint $q$ et $q'$ dans les deux facteurs. Il appartient au langage commun si et seulement si $q$ est final, et si et seulement si $q'$ est final. **Les deux finalités coïncident.**

### Q21
#### Solution

Prenons les **deux projections**. Chacune conserve l'initial et commute aux transitions. Pour un couple accessible, par Q20, les deux composantes ont même finalité : appartenir à $F_A\times F_{A'}$ équivaut à avoir sa composante projetée finale. Enfin chaque état d'un facteur est atteint par un mot ; ce mot, lu dans le produit, fournit un antécédent accessible. Les projections sont bien des morphismes.

**4.2 Diagramme d'automates**

### Q22
#### Solution

La chaîne réduite à $p$ prouve la réflexivité. Renverser une chaîne prouve la symétrie, car chaque maillon est une égalité d'images. Concaténer deux chaînes à extrémité commune prouve la transitivité. **$\equiv$ est une relation d'équivalence.**

### Q23
#### Solution

Appliquons $q_j\mapsto\delta_B(q_j,\sigma)$ à une chaîne témoin. Deux images consécutives égales par $\varphi$ restent égales par $\varphi$ après transition, par (3). Il en va de même pour $\psi$. La chaîne obtenue prouve **$\delta_B(p,\sigma)\equiv\delta_B(q,\sigma)$**.

### Q24
#### Solution

Si deux états ont même image par $\varphi$, (4) leur donne même finalité ; de même pour $\psi$. La finalité est donc constante le long de toute chaîne, **donc sur chaque classe**.

### Q25
#### Solution

Prenons pour initial $[i_B]$, pour finals les classes d'états finals, et posons

$$\delta_C([q],\sigma)=[\delta_B(q,\sigma)].$$

La transition est bien définie par Q23, la finalité par Q24. La projection $\eta:q\mapsto[q]$ est surjective, conserve l'initial, commute aux transitions et respecte la finalité dans les deux sens. Chaque classe contient un état accessible de $B$ : un mot qui l'atteint atteint sa classe dans $C$. **$C$ est accessible et $\eta:B\to C$ est un morphisme.**

### Q26
#### Solution

Pour $r\in Q_A$, choisir un antécédent $p$ par $\varphi$ et poser **$\varphi'(r)=[p]$**. Deux antécédents sont reliés par un maillon : la définition est indépendante du choix. Comme $\varphi'\circ\varphi=\eta$, $\varphi'$ est surjective et conserve l'initial. Pour $r=\varphi(p)$, la classe de $\delta_B(p,\sigma)$ est à la fois l'image de $\delta_A(r,\sigma)$ et le successeur de $\varphi'(r)$ dans $C$. Enfin $r$ est final si et seulement si $p$ est final, donc si et seulement si $[p]$ est finale.

La même définition **$\psi'(\psi(p))=[p]$** et le même raisonnement donnent le second morphisme.

### Q27
#### Solution

```ocaml
let renomme (t : int array) =
  let n = Array.length t in
  let r = Array.make n 0 and noms = ref [] and libre = ref 0 in
  for i = 0 to n - 1 do
    let x = t.(i) in
    let j =
      try List.assoc x !noms with Not_found ->
        let k = !libre in
        incr libre;
        noms := (x, k) :: !noms;
        k
    in
    r.(i) <- j
  done;
  r
```

Pour $\ell$ valeurs distinctes, la recherche dans la liste coûte $O(\ell)$ par case : **temps $O(n(1+\ell))$, espace auxiliaire $O(\ell)$** hors résultat. Le premier nom attribué est 0.

### Q28
#### Solution

On numérote les composantes connexes du graphe non orienté dont les arêtes sont les maillons autorisés.

```ocaml
let relation (phi : morphisme) (psi : morphisme) : morphisme =
  let n = Array.length phi in
  let c = Array.make n (-1) in
  let rec visiter k p =
    c.(p) <- k;
    for q = 0 to n - 1 do
      if c.(q) = -1 &&
         (phi.(p) = phi.(q) || psi.(p) = psi.(q))
      then visiter k q
    done
  in
  let libre = ref 0 in
  for p = 0 to n - 1 do
    if c.(p) = -1 then begin
      visiter !libre p;
      incr libre
    end
  done;
  c
```

Le premier parcours part de 0 avec le numéro 0. Temps $O(n^2)$.

## Partie V — Réduction d'automates

**5.1 Existence et unicité**

### Q29
#### Solution

Prenons pour $B$ la partie accessible de $A\times A'$. Par Q21, les projections donnent $B\to A$ et $B\to A'$. Les constructions de Q25 et Q26 donnent alors **un automate accessible $C$ et deux morphismes $A\to C$, $A'\to C$**.

### Q30
#### Solution

Dans la table de Q18, les classes de Q22 sont

$$X=\{(E,h),(F,h),(F,h_a)\},$$

$$Y=\{(G,h_b),(G,h_{ab})\}.$$

Dans $X$, on relie les deux premiers couples par $h$ et les deux derniers par $F$. Dans $Y$, on utilise $G$. Aucune coordonnée n'est commune aux deux classes.

**$C$ est isomorphe à $A_2$** : $X$ est initial, $a$ fixe $X,Y$, $b$ les échange ; leurs finalités sont $e,o$. Les applications sont :

- $E,F\mapsto X$ et $G\mapsto Y$ ;
- $h,h_a\mapsto X$ et $h_b,h_{ab}\mapsto Y$.

### Q31
#### Solution

Appliquons Q29 aux deux automates de taille $m_L$. Par Q13, $C$ reconnaît $L$ et, étant accessible, il a au moins $m_L$ états. La surjectivité des morphismes lui en impose au plus $m_L$. Les deux morphismes sont donc des isomorphismes par Q14. En composant le premier avec l'inverse du second, **on obtient un isomorphisme entre les deux automates**.

### Q32
#### Solution

Appliquons Q29 à $A$ et $M_L$. Le morphisme $g:M_L\to C$ est un isomorphisme par le même encadrement des cardinaux. Si $h:A\to C$ est l'autre morphisme, **$g^{-1}\circ h:A\to M_L$** convient par Q15.

**5.2 Construction d'un automate réduit par fusion d'états**

### Q33
#### Solution

Une construction qui ne suppose aucun marquage graphique est la suivante. On part du bloc $\{O,P\}$ et des autres singletons ; dès que deux éléments d'un bloc ont, pour une lettre, des successeurs dans deux blocs différents, on réunit ces derniers. À l'arrêt, soit $\pi$ la projection sur les blocs. Le dessin du quotient a pour arcs

$$\pi(s)\xrightarrow{\sigma}\pi(\delta_6(s,\sigma)).$$

Son initial est $\pi(i_6)$ ; un bloc est final si ses éléments le sont. La fusion possible annoncée en Q33 garantit l'homogénéité : toute identification effectuée est imposée à tout morphisme identifiant $O,P$. **$\pi$ est le morphisme demandé** et le nombre d'états a strictement diminué.

Précision sur le dessin : si l'on rattache les quatre $b$ de gauche au tour du quadrilatère $P,Q,O,T$, alors **$X=\{O,P\}$ impose $Y=\{Q,T\}$**, dans les deux sens possibles du tour. Au stade à quatre blocs précédant la fusion de Q35, voici la table, en lisant à droite une liaison $R\xrightarrow{b}S$ et une boucle $b$ en $S$. Les singletons sont notés par leur élément.

| Bloc | $a$ | $b$ | Finalité |
|---|---|---|---|
| $X$ | $X$ | $Y$ | $f_6(P)$ |
| $Y$ | $\pi(\delta_6(Q,a))$ | $X$ | $f_6(Q)$ |
| $R$ | $\pi(\delta_6(R,a))$ | $S$ | $f_6(R)$ |
| $S$ | $\pi(\delta_6(S,a))$ | $S$ | $f_6(S)$ |

Si les deux $a$ du haut marquent l'aller-retour $Q,R$, les destinations sur $a$ des lignes $Y,R$ sont respectivement $R,Y$ ; celle de $S$ est alors $Y$ par la fusion de Q35. La définition par blocs ne nécessite pas de deviner les pointes effacées.

### Q34
#### Solution

Sur la lecture des $b$ de Q33, supposons $Q,R$ de même image. Pour $k=1,2,3,4$, l'état atteint de $R$ par $b^k$ est $S$, tandis que les quatre destinations depuis $Q$ parcourent le quadrilatère. **Tout le quadrilatère aurait l'image de $S$**, et $R$ aussi. Un morphisme constant imposerait la même finalité aux six états, donc un langage vide ou universel, de minimum à un état. Cela contredit la taille minimale trois indiquée en Q35. Cet argument ne requiert pas de désigner un état comme doublement cerclé.

### Q35
#### Solution

**Sur la lecture des incidences de Q33, la fusion restante est $R$ avec $S$.** En effet, identifier un état du cycle $X,Y$ à $R$ ou $S$ identifie aussi $X$ à $Y$ par itération de $b$, soit plus d'une fusion. Identifier seulement $X$ à $Y$ est impossible : sur $a$, $X$ reste à gauche et $Y$ part à droite, ce qui imposerait encore une fusion. La seule réunion compatible avec le passage de quatre à trois blocs est donc $\{R,S\}$. Le morphisme envoie chaque état sur son bloc ; l'initial et les finalités s'héritent comme en Q33.

### Q36
#### Solution

On parcourt **dans le sens des arcs de $\mathcal P$**, à partir de tous les couples de finalités différentes, en incluant les chemins de longueur nulle.

```ocaml
let cloture_paires n (f : bool array) voisins =
  let t = Array.make_matrix n n false in
  let pile = Stack.create () in
  let ajoute p q =
    if not t.(p).(q) then begin
      t.(p).(q) <- true;
      Stack.push (p, q) pile
    end
  in
  for p = 0 to n - 1 do
    for q = 0 to n - 1 do
      if f.(p) <> f.(q) then ajoute p q
    done
  done;
  while not (Stack.is_empty pile) do
    let p, q = Stack.pop pile in
    voisins p q ajoute
  done;
  t

let table_de_predecesseurs ((n, d, f) : automate) =
  let voisins p q ajoute =
    let pa, pb = d.(p) in
    let qa, qb = d.(q) in
    ajoute pa qa;
    ajoute pb qb
  in
  cloture_paires n f voisins
```

Chaque couple est empilé au plus une fois, avec deux arcs sortants. **Temps et espace $O(n^2)$.**

### Q37
#### Solution

On prend d'abord la partie accessible. Deux états sont séparables si et seulement si un mot conduit leur couple à un couple de finalités différentes. On part donc des mêmes sources qu'en Q36 mais on parcourt **le graphe inverse**.

Les couples non séparables forment la relation d'équivalence « mêmes suffixes acceptés ». Elle respecte la finalité (suffixe $\varepsilon$) et les transitions (préfixer un suffixe par une lettre). Le quotient est donc un automate accessible du même langage. Il est minimal : choisissons un mot d'accès par classe. Pour deux classes distinctes, un suffixe distingue ces mots d'accès. Dans tout automate de $L$, ils conduisent nécessairement à deux états distincts. Il faut donc au moins autant d'états que de classes.

```ocaml
let reduit (aut : automate) : automate =
  let n, d, f = partie_accessible aut in
  let pa = Array.make n [] and pb = Array.make n [] in
  for p = 0 to n - 1 do
    let a, b = d.(p) in
    pa.(a) <- p :: pa.(a);
    pb.(b) <- p :: pb.(b)
  done;
  let voisins p q ajoute =
    let croise xs ys =
      List.iter (fun x -> List.iter (fun y -> ajoute x y) ys) xs
    in
    croise pa.(p) pa.(q);
    croise pb.(p) pb.(q)
  in
  let sep = cloture_paires n f voisins in
  let c = Array.make n (-1) and m = ref 0 in
  for p = 0 to n - 1 do
    if c.(p) = -1 then begin
      for q = p to n - 1 do
        if not sep.(p).(q) then c.(q) <- !m
      done;
      incr m
    end
  done;
  let t = Array.make !m (0, 0) and g = Array.make !m false in
  for p = 0 to n - 1 do
    let a, b = d.(p) in
    t.(c.(p)) <- (c.(a), c.(b));
    g.(c.(p)) <- f.(p)
  done;
  (!m, t, g)
```

La classe de 0 porte le numéro 0. Pour $N$ états en entrée et $n$ accessibles, le temps est $O(N+n^2)$ : le graphe des couples a $2n^2$ arcs étiquetés. **Le résultat est $M_L$ à isomorphisme près.**

## Bilan

Un morphisme conserve le parcours de chaque mot et le verdict final. Le produit accessible fournit deux projections ; le quotient par les chaînes d'égalités d'images fournit une cible commune. La réduction effective fusionne exactement les états qu'aucun suffixe ne distingue. Le sens du parcours sur les couples différencie le calcul de Q36 de celui de Q37.
