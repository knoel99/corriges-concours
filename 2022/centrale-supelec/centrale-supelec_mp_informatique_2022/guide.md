# Centrale-Supélec MP — Informatique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/24f14477778334da412f4d080c2639ec0f5c2be3#diff-026915f7a4ad83073384a06ea346d41638f62bdc0ad5b54939cd8acd4ea49b22) |

## Présentation du sujet

Trois constructions répondent à trois questions distinctes : comment **réduire le nombre d'états** d'un automate déterministe, comment **décrire tous les chemins** d'un automate par une expression rationnelle, comment **lire une expression** à l'aide d'un petit automate non déterministe ?

- **I, Q1 à Q29.** On part de manipulations de chemins et de mots. La difficulté est ensuite de passer d'un état à une *partie* d'états, puis de donner à cette partie un nom utilisable en Caml. Les questions de minimalité reviennent aux chemins, mais lus en sens inverse.
- **II, Q30 à Q43.** Les fonctions sur la syntaxe sont des récurrences sur des arbres. Avec les matrices, c'est le choix des dimensions des blocs et la réutilisation des calculs qui décident de la complexité.
- **III, Q44 à Q50.** Une dérivée partielle est un *ensemble* d'expressions. Le calcul sur un exemple précède deux preuves différentes : l'une identifie le langage reconnu, l'autre borne le nombre d'états.

**Gestion possible des 4 heures :** 1 h 45 pour I, 1 h 20 pour II, 45 minutes pour III, 10 minutes de relecture. Les parties sont indépendantes : un blocage sur la preuve de Q27 ne doit pas empêcher de traiter Q30–Q36. Q1–Q7, les fonctions élémentaires Q17–Q23 et le raisonnement de Q46 constituent de bons points d'entrée.

## Partie I — Mots et automates

Le fil directeur est l'étiquette d'un chemin. Renverser un chemin, le couper au milieu, ou lui ajouter un suffixe donnent trois outils différents ; il importe de conserver les états à ses extrémités.

### I.A — Miroir d'un mot et automate transposé

### Q1
> [!INDICATION]
> Distinguer ce que le chemin peut lire tant qu'il reste en 0, ce qu'il doit lire pour arriver en 2, et ce qu'il peut encore lire ensuite.

> [!INDICATION]
> Dans un produit de langages, le miroir agit aussi sur l'ordre des facteurs.

#### Solution

Les deux boucles en 0 permettent de lire n'importe quel préfixe en $a,b$. Pour qu'un chemin soit acceptant, il doit à un certain moment choisir la transition $0\xrightarrow{a}1$ plutôt que la boucle sur $a$. Il n'a alors plus le choix pour la lettre suivante : il faut un $b$ pour aller en 2. Une fois en 2, seules des lettres $a$ peuvent encore être lues. Réciproquement, ces trois morceaux s'assemblent en un chemin acceptant.

$$\boxed{L_1=(a+b)^\star ab\,a^\star}$$

En lisant depuis la fin, on trouve d'abord les $a$ de la dernière boucle, puis $ba$, puis le miroir d'un préfixe quelconque, qui est encore un mot quelconque. Ainsi

$$\boxed{\widetilde L_1=a^\star ba(a+b)^\star}.$$

### Q2
> [!INDICATION]
> Suivre à rebours le chemin qui, dans le premier automate, menait à l'acceptation. Examiner séparément les boucles.

#### Solution

```text
    ↺ a                         ↺ a,b
→  [2]  ───b──→  [1]  ───a──→  [0]  →
```

On part de l'ancien état final 2. On peut y lire plusieurs $a$, puis il faut lire $b$ et $a$ pour atteindre 0, qui est maintenant final. Les boucles sur $a,b$ en 0 autorisent un suffixe quelconque. On retrouve directement la seconde expression de Q1.

### Q3
> [!INDICATION]
> Écrire la correspondance entre un chemin acceptant pour le mot et un chemin acceptant pour son miroir. Comment justifier les deux inclusions à la fois ?

#### Solution

On échange les ensembles d'extrémités : $I'=F$ et $F'=I$. On conserve les états et, pour chaque arête, sa lettre, en échangeant son origine et sa destination :

$$T'=\{(q',c,q)\mid(q,c,q')\in T\}.$$

Si un chemin de $A$ lit $c_1\cdots c_k$ de $i\in I$ à $f\in F$, son renversé lit $c_k\cdots c_1$ de $f\in I'$ à $i\in F'$. Réciproquement, en renversant un chemin du nouvel automate, on retrouve un chemin de l'ancien. La correspondance vaut pour $k=0$ : un état de $I\cap F$ reste à la fois initial et final. **Le langage reconnu est exactement le miroir.**

> [!METHODE]
> Pour prouver une égalité de langages par construction d'automate, transformer les chemins dans les deux sens. Ici, la même opération sert à l'aller et au retour.

### Q4
> [!INDICATION]
> Quels champs de l'enregistrement peut-on réutiliser tels quels ? Sur quel champ faut-il agir élément par élément ?

#### Solution

```ocaml
let transpose a =
  { nb = a.nb;
    init = a.final;
    final = a.init;
    trans = List.map (fun (p,c,q) -> (q,c,p)) a.trans }
```

`List.map` agit sur **chaque transition**, y compris sur une boucle, pour laquelle permuter les extrémités ne change rien. Inverser seulement l'ordre de la liste avec `List.rev` ne modifierait pas le graphe.

### Q5
> [!INDICATION]
> Distinguer le coût de lecture d'un champ du coût de parcours de toute la liste qu'il désigne.

#### Solution

Soit $m$ la longueur de `a.trans`. Il y a $m$ applications d'une fonction qui décompose puis reconstruit un triplet, en temps constant. La construction de l'enregistrement et la réutilisation des listes `init` et `final` prennent un temps constant indépendant de leurs longueurs. Au total : **$O(1+m)$**, linéaire en nombre de transitions.

### I.B — Palindromes et rationalité

### Q6
> [!INDICATION]
> Comparer les caractères qui doivent se correspondre sans fabriquer ni sous-chaîne ni chaîne miroir.

#### Solution

```ocaml
let palindrome s =
  let rec test i j =
    i >= j || (s.[i] = s.[j] && test (i+1) (j-1))
  in
  test 0 (String.length s - 1)
```

L'invariant est que toutes les paires situées à l'extérieur de l'intervalle $[i,j]$ ont déjà été trouvées égales. Si les extrémités diffèrent, la chaîne n'est pas un palindrome. Si elles coïncident, on peut les retirer du problème. Lorsque les indices se croisent ou se rejoignent, il n'y a plus de paire à vérifier.

Le court-circuit de `||` protège notamment le cas vide, où $j=-1$ au départ. Le court-circuit de `&&` permet de conclure dès la première différence. Le pire cas nécessite $\lfloor n/2\rfloor$ comparaisons pour $n$ caractères : **temps linéaire**.

### Q7
> [!INDICATION]
> Sur un alphabet à une lettre, de quelle information dépend entièrement un mot ?

#### Solution

Pour $\Sigma=\{a\}$, tout mot est déterminé par sa longueur : c'est un $a^k$. Son miroir a la même longueur et ne contient lui aussi que des $a$. Tous les mots, même le mot vide, sont donc palindromes. **L'expression $a^\star$ décrit $\mathrm{Pal}(\Sigma)$.**

### Q8
> [!INDICATION]
> Se limiter aux mots ne contenant qu'un seul $b$. Que doit retenir un automate pendant la lecture du premier bloc de $a$ ?

> [!INDICATION]
> Si deux préfixes conduisent au même état d'un déterministe, chercher un même suffixe qui devrait faire accepter l'un et refuser l'autre.

#### Solution

Choisissons $a\ne b$ dans $\Sigma$. Dans un mot de $a^\star ba^\star$, la symétrie exige exactement autant de $a$ avant le $b$ qu'après. L'intersection de ce langage avec les palindromes est donc $K=\{a^kba^k\mid k\geq0\}$.

Si $\mathrm{Pal}(\Sigma)$ était rationnel, $K$ le serait par stabilité par intersection. Il serait donc reconnu par un automate déterministe complet fini, disons à $n$ états. Après les $n+1$ mots $\varepsilon,a,\ldots,a^n$, deux états atteints coïncident. Écrivons $a^i$ et $a^j$ les préfixes correspondants, avec $i<j$. Depuis cet état commun, la lecture de $ba^i$ doit donner la même décision. Or $a^iba^i$ est dans $K$ et $a^jba^i$ n'y est pas. C'est impossible. **Les palindromes ne forment pas un langage rationnel dès que l'alphabet a au moins deux lettres.**

> [!METHODE]
> Un suffixe distinguant deux préfixes prouve que leurs états doivent être différents. Cette méthode de non-reconnaissabilité prépare la preuve de minimalité de la partie I.D.

### Q9
> [!INDICATION]
> Le graphe doit-il changer pour que « chemin de $q$ à $q'$ » devienne synonyme de « chemin acceptant » ?

#### Solution

Il suffit de déclarer $q$ unique état initial et $q'$ unique état final. L'automate $(Q,\{q\},\{q'\},T)$ est fini et reconnaît exactement $L_{q,q'}$. En particulier, si les deux états coïncident, le chemin vide est bien pris en compte.

Pour revenir à $A$, il faut autoriser tous les couples d'extrémités acceptantes. Le choix d'un chemin est existentiel, ce qui se traduit par une **union** :

$$\boxed{L_A=\bigcup_{i\in I,\ f\in F}L_{i,f}}.$$

### Q10
> [!INDICATION]
> Interpréter l'étoile des mots de longueur deux comme une condition de longueur. Couper ensuite le mot en deux morceaux de même taille.

#### Solution

Un produit de mots de longueur deux est de longueur paire ; réciproquement, tout mot de longueur paire peut se grouper par paires de lettres. Soit alors $uv$ un palindrome de longueur paire avec $|u|=|v|$. En lisant son miroir, la seconde moitié devient $\widetilde u$. Comme le mot et son miroir coïncident, $v=\widetilde u$.

Dans l'autre sens, $u\widetilde u$ est de longueur $2|u|$ et son miroir est encore $u\widetilde u$, puisque le miroir est involutif. L'argument inclut $u=\varepsilon$. On a montré

$$\mathrm{Pal}(\Sigma)\cap(\Sigma^2)^\star=\{u\widetilde u\mid u\in\Sigma^\star\}.$$

### Q11
> [!INDICATION]
> Pour $D$, partir d'un mot du langage donné. Pour $R$, partir au contraire de la contrainte sur le mot doublé par miroir.

> [!INDICATION]
> Dans le second exemple, que deviendraient un $b$ puis un $a$ placés dans cet ordre dans la première moitié ?

#### Solution

Pour $D$, le mot de départ est $a^kb$ ; on lui accole $ba^k$. On obtient exactement

$$\boxed{D(a^\star b)=\{a^kb^2a^k\mid k\geq0\}}.$$

Pour $R$, un mot de la forme $a^ib^j$ convient : en le doublant par miroir, on obtient $a^ib^{2j}a^i$. Pour la nécessité, supposons $w\widetilde w\in a^\star b^\star a^\star$. Le mot $w$ ne contient pas d'autre lettre que $a,b$. S'il contenait un $b$ suivi plus loin d'un $a$, ce $a$ se trouverait entre le $b$ et son occurrence symétrique. Il y aurait des $b$ de part et d'autre d'un $a$, ce qui est exclu. Tous les $a$ de $w$ précèdent donc tous ses $b$, avec possibilité d'un bloc vide :

$$\boxed{R(a^\star b^\star a^\star)=a^\star b^\star}.$$

### Q12
> [!INDICATION]
> Pour réfuter une conservation de la reconnaissabilité, réutiliser un des exemples de Q11.

> [!INDICATION]
> Pour l'autre opération, fixer l'état du chemin acceptant à la jonction des deux moitiés. Quelles conditions le *même* mot doit-il alors satisfaire ?

#### Solution

**Cas de $D$.** Avec $L=a^\star b$, imaginons un déterministe fini reconnaissant $D(L)$. Comme en Q8, deux préfixes $a^i$ et $a^j$ avec $i<j$ mèneraient au même état. Le suffixe $b^2a^i$ devrait pourtant conduire à des décisions différentes. Ainsi $D$ ne préserve pas la reconnaissabilité en général. Le contre-exemple nécessite deux lettres : sur un alphabet unaire, $D$ revient à remplacer chaque lettre par deux copies dans une expression du langage.

**Cas de $R$.** Pour que $w\widetilde w$ soit accepté, il doit exister $i\in I$, $q\in Q$ et $f\in F$ tels que $w$ mène de $i$ à $q$ et que $\widetilde w$ mène de $q$ à $f$. La seconde condition équivaut à $w\in\widetilde{L_{q,f}}$. Réciproquement, deux chemins ainsi choisis forment un chemin acceptant puisque leur état de jonction est le même. D'où

$$R(L)=\bigcup_{i\in I,\ q\in Q,\ f\in F}\left(L_{i,q}\cap\widetilde{L_{q,f}}\right).$$

Q9 assure la reconnaissabilité des langages de chemins, Q3 celle de leurs miroirs. L'intersection puis l'union finie conservent la reconnaissabilité. **$R(L)$ est donc toujours reconnaissable.**

> [!PIEGE]
> Il ne faut pas concaténer les deux langages de la formule : l'objet testé pour l'appartenance à $R(L)$ est $w$ seul. C'est lui qui doit vérifier simultanément les deux conditions.

### I.C — Déterminisation

### Q13
> [!INDICATION]
> Réserver un état aux frontières entre les facteurs sous l'étoile. Sur un $b$ lu à une telle frontière, l'automate a deux interprétations possibles.

#### Solution

Prenons 0 comme état de retour après chaque facteur $b$ ou $ab$. Le facteur $b$ utilise une boucle ; $ab$ utilise un état intermédiaire 1. Le dernier $ba$ est lu sur une sortie distincte, via 2 jusqu'en 3 :

```ocaml
let a2 =
  { nb = 4; init = [0]; final = [3];
    trans = [(0,'b',0); (0,'a',1); (1,'b',0);
             (0,'b',2); (2,'a',3)] }
```

Un chemin acceptant se décompose en un nombre quelconque de retours en 0, puis la sortie vers 3. Inversement, à toute factorisation d'un mot de $(b+ab)^\star ba$ correspond un tel chemin. Il y a un seul état initial et un seul final ; le non-déterminisme est porté par les deux transitions sur $b$ depuis 0.

### Q14
> [!INDICATION]
> Partir de l'ancien état final. Dans une colonne du déterminisé, réunir les destinations possibles dans le *miroir*.

> [!INDICATION]
> Si aucune destination n'existe, ne pas abandonner la colonne : la transition de l'automate des parties a quand même une valeur.

#### Solution

Dans le miroir, on part de 3 ; on a $3\xrightarrow{a}2$, puis $2\xrightarrow{b}0$. Depuis 0, les deux flèches sur $b$ mènent à 0 et 1, puisqu'elles proviennent de la boucle en 0 et de l'ancien arc de 1 à 0. Enfin, $1\xrightarrow{a}0$. En commençant par le singleton $\{3\}$, on obtient :

| Nom | Partie | Lecture de $a$ | Lecture de $b$ |
|---|---|---|---|
| $e_0$ | $\{3\}$ | $e_1$ | $e_2$ |
| $e_1$ | $\{2\}$ | $e_2$ | $e_3$ |
| $e_2$ | $\varnothing$ | $e_2$ | $e_2$ |
| $e_3$ | $\{0\}$ | $e_2$ | $e_4$ |
| $e_4$ | $\{0,1\}$ | $e_3$ | $e_4$ |

Par exemple, sur $a$ depuis $\{0,1\}$, seul 1 contribue, donnant $\{0\}$. Les cinq parties ont été découvertes depuis $e_0$ et aucun nouveau nom n'est nécessaire. **Initial : $e_0$ ; finaux : $e_3,e_4$**, puisque 0 était final dans le miroir.

### Q15
> [!INDICATION]
> Pour renverser une table déterministe, chercher les *lignes* dont la destination appartient à la partie considérée, dans la colonne de la lettre choisie.

#### Solution

On part de $\{e_3,e_4\}$. Dans la colonne $a$ de Q14, seule la ligne $e_4$ a pour destination un membre de cette partie. Dans la colonne $b$, les lignes $e_1,e_3,e_4$ conviennent. Ce calcul de prédécesseurs donne la première ligne de la nouvelle table. On le répète sur les parties découvertes :

| Nom | Partie | Lecture de $a$ | Lecture de $b$ |
|---|---|---|---|
| $q_0$ | $\{e_3,e_4\}$ | $q_1$ | $q_2$ |
| $q_1$ | $\{e_4\}$ | $q_3$ | $q_0$ |
| $q_2$ | $\{e_1,e_3,e_4\}$ | $q_4$ | $q_2$ |
| $q_3$ | $\varnothing$ | $q_3$ | $q_3$ |
| $q_4$ | $\{e_0,e_4\}$ | $q_3$ | $q_0$ |

Pour contrôler la ligne $q_2$, sur $a$ on trouve $e_0$ car il menait en $e_1$, et $e_4$ car il menait en $e_3$. **L'état initial est $q_0$ ; seul $q_4$ est final**, car lui seul contient l'ancien état initial $e_0$.

> [!PIEGE]
> L'état initial du nouveau déterministe est **une** partie, même si elle contient plusieurs anciens états. Il n'y a pas deux états initiaux $e_3$ et $e_4$ dans le déterminisé.

### Q16
> [!INDICATION]
> Suivre le langage à chaque opération plutôt que d'essayer de deviner une expression à partir de la dernière table.

#### Solution

La première transposition donne le miroir de $L_2$, et la première déterminisation ne change pas ce miroir. La seconde transposition redonne $L_2$ par involution ; la dernière déterminisation préserve encore le langage. Donc **$\mathcal A_4$ reconnaît $(b+ab)^\star ba$**. Par exemple, sa table accepte $ba$ et refuse $b$, comme elle le doit.

### Q17
> [!INDICATION]
> Décider de conserver ou non la tête de liste en examinant la queue. L'ordre à donner aux représentants n'est pas imposé.

#### Solution

```ocaml
let rec supprimer = function
  | [] -> []
  | x :: t ->
      if List.mem x t then supprimer t else x :: supprimer t
```

Si `x` figure encore dans `t`, la récursion sur `t` en gardera déjà une occurrence : il faut donc ignorer la tête. Sinon, elle est indispensable. Par induction, on obtient une liste ayant le même ensemble d'éléments, sans répétition. Avec ce choix, c'est l'ordre des **dernières** occurrences qui est préservé.

### Q18
> [!INDICATION]
> Sur quelles entrées la recherche dans la queue devra-t-elle aller au bout à chaque appel ?

#### Solution

Sur une liste de $p$ valeurs toutes distinctes, chaque `List.mem` échoue après avoir parcouru toute la queue. Les longueurs successives de ces queues sont $p-1,p-2,\ldots,0$. Le nombre de comparaisons est alors $p(p-1)/2$ ; sur une autre liste de même longueur, il ne peut pas être plus élevé. Les constructions de cellules et appels récursifs n'ajoutent qu'un coût linéaire. **Le temps est en $O(p^2)$** dans le modèle où une comparaison prend un temps constant, notamment pour des numéros d'états. Pour des valeurs structurées de type polymorphe, le décompte porte d'abord sur le nombre de comparaisons.

### Q19
> [!INDICATION]
> Interpréter la somme des puissances de deux comme une écriture en base deux. Quelles opérations arithmétiques isolent un chiffre ?

#### Solution

```ocaml
let est_dans q k = (k / pow.(q)) mod 2 = 1
```

La division entière par $2^q$ élimine les chiffres de rang strictement inférieur à $q$. Prendre le résultat modulo 2 élimine la contribution des chiffres de rang supérieur. Le chiffre restant vaut 1 exactement lorsque $q$ appartient à la partie. L'accès au tableau `pow` et les deux opérations arithmétiques ont un coût **constant** dans les bornes du sujet.

### Q20
> [!INDICATION]
> Maintenir le numéro des états déjà rencontrés. Quel test empêche une répétition de modifier ce numéro ?

#### Solution

```ocaml
let ajoute q k =
  if est_dans q k then k else k + pow.(q)

let numero l =
  List.fold_left (fun k q -> ajoute q k) 0 l
```

0 code l'ensemble vide. Si $q$ est nouveau, son bit vaut 0 ; ajouter $2^q$ le met à 1 sans modifier aucun autre bit. Si $q$ a déjà été rencontré, l'accumulateur est laissé inchangé. Cet invariant prouve la correction à chaque étape et donne, sur la liste de l'énoncé, $2^1+2^2+2^5=38$.

> [!PIEGE]
> Si le bit de rang $q$ vaut déjà 1, ajouter $2^q$ le remet à 0 et propage une retenue vers les rangs supérieurs.

### Q21
> [!INDICATION]
> Traduire littéralement « il existe un élément de la liste qui… ». Il n'est pas nécessaire de construire l'intersection.

#### Solution

```ocaml
let intersecte l k =
  List.exists (fun q -> est_dans q k) l
```

`List.exists` s'arrête au premier élément convenable. Pour une liste vide, il renvoie `false`. En particulier, le futur test de finalité fonctionnera même si l'automate de départ n'a aucun état final.

### Q22
> [!INDICATION]
> Filtrer les transitions par leur origine. Pour celles qui restent, utiliser leur lettre pour choisir lequel des deux numéros mettre à jour.

#### Solution

```ocaml
let etat_suivant k t =
  List.fold_left
    (fun (ka,kb) (p,c,q) ->
       if not (est_dans p k) then (ka,kb)
       else match c with
         | 'a' -> (ajoute q ka, kb)
         | 'b' -> (ka, ajoute q kb)
         | _ -> invalid_arg "etat_suivant")
    (0,0) t
```

Après le traitement d'un préfixe de la liste des transitions, `ka` code toutes les destinations déjà trouvées par une transition sur $a$ dont l'origine est dans $X$ ; `kb` joue ce rôle pour $b$. Une transition dont l'origine est hors de $X$ ne doit alimenter aucun accumulateur. `ajoute` évite de compter plusieurs fois une destination atteinte depuis deux origines différentes. À la fin du parcours, les deux unions sont complètes.

### Q23
> [!INDICATION]
> Le premier membre du couple est la clé ; c'est le second qu'il faut renvoyer en cas de succès.

#### Solution

```ocaml
let rec cherche (k : int) = function
  | [] -> -1
  | (u,v) :: t ->
      if k = u then v else cherche k t
```

On compare le code demandé aux clés jusqu'au premier succès. La sentinelle $-1$ ne peut être un nom valide, puisque les noms du déterminisé sont des entiers à partir de 0.

### Q24
> [!INDICATION]
> Organiser un parcours de graphe depuis la partie initiale, sans énumérer les $2^n$ parties. Les voisins d'un sommet se calculent à la demande.

> [!INDICATION]
> Distinguer les parties déjà *découvertes* de celles déjà *traitées*. À quel moment faut-il attribuer un nom pour éviter deux insertions de la même partie ?

#### Solution

On garde une pile de couples `(code, nom)` en attente et une liste d'associations `noms` qui subsiste après le traitement des sommets. `inscrire` joue deux rôles : obtenir le nom à utiliser dans une transition et, si le code est nouveau, programmer son exploration. Le compteur `nb` est le prochain nom disponible.

```ocaml
let determinise a =
  let noms = ref [] and pile = ref [] and nb = ref 0 in
  let fin = ref [] and tr = ref [] in
  let inscrire k =
    let v = cherche k !noms in
    if v <> -1 then v
    else begin
      let i = !nb in
      incr nb;
      noms := (k,i) :: !noms;
      pile := (k,i) :: !pile;
      i
    end
  in
  let initial = inscrire (numero a.init) in
  let rec explorer () =
    match !pile with
    | [] -> ()
    | (k,i) :: reste ->
        pile := reste;
        (if intersecte a.final k then fin := i :: !fin);
        let ka,kb = etat_suivant k a.trans in
        let ia = inscrire ka in
        let ib = inscrire kb in
        tr := (i,'a',ia) :: (i,'b',ib) :: !tr;
        explorer ()
  in
  explorer ();
  { nb = !nb; init = [initial]; final = !fin; trans = !tr }
```

**Correction.** La première partie est accessible par le mot vide. Les autres ne sont inscrites qu'en tant que successeurs de parties accessibles. Comme chaque code est marqué dans `noms` avant tout nouveau traitement, il ne peut être empilé deux fois : le parcours termine. À la fin, la partie initiale et tous les successeurs de toutes les parties découvertes sont inscrits ; par récurrence sur la longueur du mot, toutes les parties accessibles sont là. Les noms forment un intervalle sans trou, et `intersecte` marque exactement les parties d'où l'on peut conclure à une acceptation du mot déjà lu.

> [!PIEGE]
> Le code 0 est celui de l'ensemble vide, pas un code « absent ». Si une transition y mène, il faut créer cet état, non final, et lui donner deux transitions vers lui-même.

### Q25
> [!INDICATION]
> Compter séparément les traitements de sommets, les balayages de la liste de transitions et les recherches de noms. Borner ensuite le nombre de transitions avec l'alphabet binaire.

#### Solution

Notons $N$ le nombre de parties accessibles. Les longueurs des listes d'états initiaux, d'états finaux et de transitions sont respectivement $\ell_I$, $\ell_F$ et $\ell_T$. La pile donne lieu à $N$ traitements, pas à $2^n$ traitements systématiques. Chacun demande les opérations suivantes.

- un parcours des $\ell_T$ entrées de la liste des transitions avec opérations arithmétiques en temps constant ;
- un parcours des états finaux, soit au plus $\ell_F$ tests ;
- deux appels à `inscrire`, chacun dominé par une recherche parmi au plus $N$ couples.

La construction de la partie initiale et sa première inscription prennent $O(1+\ell_I)$. Le coût total est en $O\bigl(1+\ell_I+N(\ell_T+\ell_F+N)\bigr)$.

Si les listes codent les ensembles sans répétition, $\ell_I$ et $\ell_F$ sont majorées par $n$. Pour chaque paire ordonnée d'états, il y a au plus deux transitions, une par lettre. On a donc $\ell_T\leq2n^2$, d'où

$$\boxed{O\bigl(N(n^2+N)\bigr)}.$$

> [!METHODE]
> Le terme quadratique en $N$ vient de la **représentation des noms par une liste**, pas de la formule de transition de l'automate des parties.

### I.D — Algorithme de Brzozowski

### Q26
> [!INDICATION]
> Que devient, dans $A$, un chemin qui part de $f$ dans le miroir et atteint l'état $q$ ?

#### Solution

Notons $S_u$ la partie atteinte après $u$ depuis la partie $I$. Formellement, $\{I\}$ est l'ensemble des états initiaux du déterminisé et $I$ est son unique état initial, donc $S_u=\delta^\star(I,u)$.

L'appartenance $q\in S_u$ fournit un chemin d'un certain $i\in I$ à $q$ dans $A$ étiqueté par $u$. L'accessibilité du miroir fournit un chemin de $f$ à $q$ dans le miroir, d'étiquette $z$ par exemple. Lu à rebours dans $A$, il donne un chemin de $q$ à $f$ étiqueté par $w=\widetilde z$. La jonction en $q$ est exacte : **le mot $uw$ mène d'un état initial à l'unique état final, donc appartient à $L$**.

### Q27
> [!INDICATION]
> Fixer un état atteint après $u$, puis garder le suffixe particulier de Q26 qui permet d'accepter en passant par cet état.

> [!INDICATION]
> L'égalité de quotients donne un autre chemin acceptant. Pour identifier son état de jonction, relire son dernier morceau dans l'automate où la lecture est déterministe.

#### Solution

L'égalité $u^{-1}L=v^{-1}L$ dit que les mêmes suffixes complètent $u$ et $v$ en des mots de $L$. Soit $q\in S_u$. Choisissons un chemin de $q$ à $f$ d'étiquette $w$ comme en Q26. Alors $uw\in L$, et par l'hypothèse sur les quotients $vw\in L$.

Prenons un chemin acceptant pour $vw$ et appelons $p$ l'état de ce chemin après $v$. Nous avons deux chemins d'étiquette $w$ finissant en $f$, l'un depuis $q$, l'autre depuis $p$. En les renversant, on obtient deux lectures de $\widetilde w$ depuis le **même** état $f$ dans le miroir. Son déterminisme impose la même arrivée : $p=q$. Par conséquent, $q$ est atteint après $v$, donc $S_u\subseteq S_v$. L'argument est symétrique et donne **$S_u=S_v$**.

> [!PIEGE]
> De $vw\in L$ seul, on ne déduit pas que l'acceptation passe par $q$ après $v$. L'unicité du chemin *à rebours* est le maillon indispensable.

### Q28
> [!INDICATION]
> Identifier l'automate auquel appliquer Q27. Il doit avoir un seul état final et son miroir doit être déterministe accessible.

#### Solution

Partons d'un automate $A$ quelconque pour $L$. Posons $B=(\widetilde A)_{\mathrm{det}}$ : il est déterministe accessible par construction et son langage est $\widetilde L$. Considérons maintenant $C=\widetilde B$.

- Son langage est le miroir de $\widetilde L$, donc $L$.
- Son ensemble final est un singleton, puisque $B$ avait un unique état initial.
- Son miroir est $B$, bien déterministe accessible.

Les hypothèses de Q27 portent donc sur $C$. **$C_{\mathrm{det}}=(\widetilde B)_{\mathrm{det}}$ vérifie $(*)$** et reconnaît toujours $L$.

### Q29
> [!INDICATION]
> Traduire les deux constructions successives de Q28 par des compositions, en commençant la lecture de la formule par l'appel le plus intérieur.

#### Solution

```ocaml
let minimal a =
  determinise (transpose (determinise (transpose a)))
```

Pour comprendre la minimalité, partons d'un déterministe complet reconnaissant $L$. Si deux préfixes y atteignent le même état, la décision pour tout suffixe ultérieur est identique ; les deux quotients sont donc égaux. Il faut par conséquent **au moins un état par quotient distinct**. Dans le déterministe accessible construit ici, $(*)$ assure en outre qu'un même quotient ne peut être représenté par deux états différents. La borne inférieure est atteinte.

Cette affirmation concerne les **déterministes complets**, puisque notre déterminisation conserve le puits vide quand il est accessible. Le code reprend la représentation des parties de Q19–Q24. On fait abstraction de la taille des automates intermédiaires, comme demandé.

## Partie II — Expression rationnelle associée à un automate

On passe de la syntaxe à la sémantique à deux échelles : une expression décrit un langage ; une matrice entière décrit les langages de chemins entre tous les couples d'états. Les coûts de construction sont ceux de Caml : un nouveau constructeur peut pointer vers des valeurs existantes sans les recopier.

### II.A — Simplification d'expressions rationnelles équivalentes

**II.A.1)**

### Q30
> [!INDICATION]
> Le nombre demandé porte sur l'arbre écrit, pas sur les mots du langage. Identifier les seules feuilles qui contribuent au compte.

#### Solution

```ocaml
type exprat =
  | Vide | Epsilon | Lettre of char
  | Union of exprat * exprat
  | Concat of exprat * exprat
  | Etoile of exprat

let rec lettre = function
  | Vide | Epsilon -> 0
  | Lettre _ -> 1
  | Union (e,f) | Concat (e,f) -> lettre e + lettre f
  | Etoile e -> lettre e
```

Une étoile ne duplique pas matériellement son fils dans l'écriture. Les nœuds binaires additionnent les comptes des deux fils, même si ceux-ci contiennent la même lettre. Dans l'exemple, $a^\star b$ compte pour 2, $abba$ pour 4 et $a+\varepsilon$ pour 1 ; le total vaut **7**.

### Q31
> [!INDICATION]
> Pour l'union puis pour le produit, se demander dans quel cas on peut construire au moins un mot témoin. Pour l'étoile, penser à zéro répétition.

#### Solution

```ocaml
let rec est_vide = function
  | Vide -> true
  | Epsilon | Lettre _ | Etoile _ -> false
  | Union (e,f) -> est_vide e && est_vide f
  | Concat (e,f) -> est_vide e || est_vide f
```

Une union est vide si **ses deux** langages sont vides. Une concaténation est vide dès qu'**un seul** facteur est vide ; dans le cas contraire, choisir un mot dans chaque facteur suffit à produire un témoin dans le produit. L'étoile contient toujours le produit de zéro facteur, c'est-à-dire le mot vide.

> [!PIEGE]
> « Le langage est vide » et « le langage contient le mot vide » sont deux tests différents. Le constructeur `Epsilon` décrit un singleton, pas l'ensemble vide.

**II.A.2)**

### Q32
> [!INDICATION]
> Examiner seulement la racine et la forme immédiate de son fils, sans descendre récursivement dans l'arbre.

#### Solution

```ocaml
let se = function
  | Etoile Vide | Etoile Epsilon -> Epsilon
  | Etoile (Etoile e) -> Etoile e
  | e -> e
```

Une itération quelconque de mots du langage vide ou réduit au mot vide ne peut produire que $\varepsilon$, en incluant zéro itération. Pour deux étoiles emboîtées, les regroupements de facteurs n'ajoutent aucun mot. Dans tous les autres cas, `se` n'a pas de règle à appliquer à la racine.

### Q33
> [!INDICATION]
> Partir de l'expression du langage vide au bout de la branche de droite. À quelles conditions son père, puis son grand-père, peuvent-ils disparaître ?

#### Solution

Notons $\mathsf{Vide}$ l'expression du langage vide. La concaténation la plus profonde est $b\cdot\mathsf{Vide}$. Une application de la règle absorbante la remplace par $\mathsf{Vide}$. Une nouvelle concaténation de la même forme est alors exposée. On répète l'opération jusqu'à ce que les $n$ nœuds de concaténation aient été éliminés. Il reste $a+\mathsf{Vide}$, réduit par la règle d'union.

Cela fait **$n+1$ applications**. Avant que son fils droit soit devenu $\mathsf{Vide}$, aucune des concaténations supérieures ne peut être éliminée par les règles autorisées. Il faut ensuite une règle distincte pour le nœud d'union.

### Q34
> [!INDICATION]
> Choisir le sens du parcours pour que les effets d'une simplification profonde soient déjà visibles lorsqu'on arrive au père.

#### Solution

```ocaml
let rec simplifie = function
  | Union (e,f) -> su (Union (simplifie e, simplifie f))
  | Concat (e,f) -> sc (Concat (simplifie e, simplifie f))
  | Etoile e -> se (Etoile (simplifie e))
  | e -> e
```

C'est un parcours des fils avant la racine. Supposons les fils déjà simplifiés : si le nœud reconstruit ne se réduit pas à la racine, il ne se réduit plus nulle part. S'il se réduit, les règles fournissent un fils déjà normalisé, ou une constante ; dans le cas des deux étoiles, le résultat est précisément l'étoile intérieure déjà normalisée. Cette induction justifie qu'un seul passage suffit.

> [!METHODE]
> Avant de programmer une boucle « tant que l'arbre change », regarder ce que renvoie une règle locale. Quand elle ne fait que sélectionner une constante ou un fils déjà traité, la récursion ascendante dispense de rechercher un point fixe.

### II.B — Matrices d'expressions rationnelles

**II.B.1)**

### Q35
> [!INDICATION]
> Pour chaque ligne et chaque colonne, assembler les deux expressions de mêmes indices par un seul constructeur.

#### Solution

```ocaml
type mat = exprat array array

let somme (a : mat) (b : mat) =
  Array.mapi (fun i ligne ->
    Array.mapi (fun j e -> Union (e, b.(i).(j))) ligne) a
```

Le `mapi` extérieur fournit l'indice de ligne. Le `mapi` intérieur fournit l'indice de colonne et l'entrée de `a`. Chaque appel à `Union` crée un nœud dont les fils pointent vers les entrées existantes. Avec un tableau à construire par ligne et un nœud par case, le coût est $O(1+n+np)$, soit **$O(np)$** pour des dimensions positives.

### Q36
> [!INDICATION]
> Reprendre la boucle sur l'indice de contraction du produit matriciel ordinaire. Quel langage doit représenter l'accumulateur avant le premier terme ?

#### Solution

```ocaml
let produit (a : mat) (b : mat) =
  let p = Array.length b in
  let q = if p = 0 then 0 else Array.length b.(0) in
  Array.init (Array.length a) (fun i ->
    Array.init q (fun j ->
      let s = ref Vide in
      for k = 0 to p-1 do
        s := Union (!s, Concat (a.(i).(k), b.(k).(j)))
      done;
      !s))
```

On suppose les dimensions compatibles. Le coefficient $(i,j)$ rassemble les choix de l'indice intermédiaire $k$. Pour chaque choix, on lit d'abord une expression issue de la ligne $i$ de `a`, puis une expression issue de la colonne $j$ de `b`. L'union initialisée à `Vide` n'introduit aucun mot supplémentaire.

Un tableau sans ligne ne stocke aucune largeur. On convient qu'il représente la matrice de taille $0\times 0$. Lorsqu'il constitue le second facteur, le résultat possède $n$ lignes vides.

On alloue un tableau par ligne, puis chaque case demande $p$ passages à coût constant. Le temps est $O(1+n+npq)$, soit **$O(npq)$** pour des dimensions positives. Ce calcul porte sur la construction des expressions avec partage des sous-expressions.

> [!PIEGE]
> Le langage neutre pour accumuler une **union** est $\varnothing$. Commencer à $\varepsilon$ introduirait le mot vide dans toutes les cases, même lorsqu'aucun terme du produit ne le contient.

**II.B.2) Étude de l'étoile d'une matrice de taille 2**

### Q37
> [!INDICATION]
> Pour un chemin fermé, découper aux passages successifs par son sommet de départ. Pour un chemin d'un sommet à l'autre, couper à la première arrivée à destination.

#### Solution

En partant de 0, un premier retour non vide en 0 utilise soit la boucle $a$, soit l'arc $b$ vers 1, un nombre quelconque de boucles $d$, et l'arc $c$ vers 0. Un chemin fermé se décompose en une suite quelconque de tels retours. L'expression de $L_{0,0}$ est donc $U=(a+bd^\star c)^\star$. En échangeant les rôles des sommets, celle de $L_{1,1}$ est $V=(d+ca^\star b)^\star$.

Un chemin de 0 à 1 doit, avant sa première arrivée en 1, lire $a^\star b$. Le reste est un chemin fermé en 1, possiblement vide. Un chemin de 1 à 0 se décrit de même en commençant par $d^\star c$. La réponse, ligne de départ et colonne d'arrivée, est

$$\begin{pmatrix}
U & a^\star bV\\
d^\star cU & V
\end{pmatrix}.$$

Chaque expression se vérifie dans les deux sens : tout chemin admet le découpage annoncé, et tout choix des facteurs indiqués fournit effectivement un chemin.

**II.B.3) Étoile d'une matrice carrée de taille quelconque**

### Q38
> [!INDICATION]
> Écrire les dimensions des blocs : distinguer en particulier le produit ligne-colonne du produit colonne-ligne.

> [!INDICATION]
> Nommer les sous-produits réutilisés. Pour résoudre la récurrence, diviser par le facteur exponentiel produit par les appels récursifs.

#### Solution

Posons $r=n-1$. Le bloc $B$ est une ligne et $C$ une colonne. Une fois calculées l'étoile scalaire $a^\star$ et l'étoile récursive $D^\star$, formons la ligne $P=a^\star B$ et la colonne $H=D^\star C$. Les calculs se répartissent ainsi :

| Opération | Explication du coût | Temps |
|---|---|---|
| $P$ | un produit par case de la ligne | $O(r)$ |
| $H$ | un produit matrice-colonne | $O(r^2)$ |
| $BH$ | un seul coefficient avec $r$ termes | $O(r)$ |
| $A'=(a+BH)^\star$ une fois $BH$ connu | somme et étoile scalaires | $O(1)$ |
| $CP$ | $r^2$ cases d'un seul terme | $O(r^2)$ |
| $D+CP$ | somme de deux matrices carrées | $O(r^2)$ |
| $B'=PD'$ | produit ligne-matrice | $O(r^2)$ |
| $C'=HA'$ | produit colonne-scalaire | $O(r)$ |

Il faut calculer deux étoiles de taille $r$ : $D^\star$, déjà utilisée pour $H$, puis $D'=(D+CP)^\star$. Les autres étoiles sont scalaires. Le coût des copies de blocs est au plus quadratique ; d'où

$$C(n)=2C(n-1)+O(n^2).$$

Pour une constante $K$ assez grande, la division par $2^n$ donne, en sommant les inégalités successives,

$$\frac{C(n)}{2^n}\leq \frac{C(1)}2+K\sum_{k=2}^n\frac{k^2}{2^k}.$$

La série converge, donc **$C(n)=O(2^n)$**. L'algorithme décrit effectuant réellement ses deux appels de taille $n-1$, le nombre de feuilles donne aussi une minoration proportionnelle à $2^n$.

### Q39
> [!INDICATION]
> Faire la liste des étoiles qu'il faut réellement calculer si l'on conserve les résultats déjà obtenus. Évaluer ensuite le travail à une profondeur fixée de l'arbre.

#### Solution

Soit $h=n/2$. Les quatre blocs sont maintenant carrés d'ordre $h$. On calcule et on conserve :

1. les deux étoiles $A^\star$ et $D^\star$, puis les produits $P=A^\star B$ et $H=D^\star C$ ;
2. les produits $BH$ et $CP$, puis les deux sommes $A+BH$ et $D+CP$ ;
3. les étoiles de ces deux sommes, à savoir $A'$ et $D'$, puis les produits $PD'$ et $HA'$.

Cela fait **quatre** appels récursifs d'ordre $h$, **six** produits en $O(h^3)$ chacun et **deux** sommes en $O(h^2)$ chacune. Le découpage et le recollement ne dépassent pas $O(n^2)$, d'où

$$C(n)=4C(n/2)+O(n^3).$$

À la profondeur $j$, il y a $4^j$ problèmes de taille $n/2^j$. Le travail cumulé de ce niveau, hors sous-appels, est majoré à une constante près par

$$4^j\left(\frac{n}{2^j}\right)^3=\frac{n^3}{2^j}.$$

La somme géométrique est en $O(n^3)$ et les $n^2$ feuilles ne changent pas la borne. **Le partage équilibré donne un algorithme cubique.**

> [!METHODE]
> Compter les résultats récursifs *distincts*, puis écrire le programme de façon à les conserver. Une même sous-formule recopiée deux fois dans du code peut provoquer deux calculs bien réels.

### Q40
> [!INDICATION]
> Comparer avec la puissance de deux immédiatement supérieure. On peut soit agrandir la matrice, soit seulement se servir de cette taille pour majorer l'arbre des appels.

#### Solution

Pour $n\geq1$, soit $p$ la plus petite puissance de deux supérieure ou égale à $n$. On a $n\leq p<2n$. Une première solution consiste à ajouter $p-n$ sommets isolés. On conserve la matrice d'origine en haut à gauche et on remplit le reste de $\mathsf{Vide}$. Aucun chemin entre anciens sommets ne peut emprunter un nouveau sommet. Le bloc extrait après le calcul de l'étoile à la taille $p$ représente donc les mêmes langages de chemins entre sommets d'origine. Le coût est en $O(p^3)$, donc en **$O(n^3)$**.

On peut éviter ce remplissage. On prend des blocs diagonaux de tailles $\lfloor n/2\rfloor$ et $\lceil n/2\rceil$. À la profondeur $j$ de l'arbre, jusqu'aux feuilles, les tailles sont majorées par $p/2^j$ et le nombre d'appels par $4^j$. La même majoration géométrique s'applique. C'est ce second choix qui est programmé en Q41.

### Q41
> [!INDICATION]
> Traiter le scalaire à part, puis retranscrire les sous-calculs communs de Q39. Vérifier l'ordre des quatre blocs passés à `recoller`.

#### Solution

```ocaml
let rec etoile (m : mat) : mat =
  let n = Array.length m in
  if n = 0 then [||]
  else if n = 1 then [| [| Etoile (m.(0).(0)) |] |]
  else
    let h = n / 2 in
    let a,b,c,d = decouper m h (n-h) in
    let sa = etoile a and sd = etoile d in
    let p = produit sa b and r = produit sd c in
    let aa = etoile (somme a (produit b r)) in
    let dd = etoile (somme d (produit c p)) in
    recoller aa (produit p dd) (produit r aa) dd
```

Pour $n\geq2$, les deux tailles diagonales sont strictement comprises entre 0 et $n$ : la récursion termine même si $n$ est impair. `p` contient $A^\star B$ et `r` contient $D^\star C$. Ainsi `aa` est l'étoile de $A+BD^\star C$ et `dd` celle de $D+CA^\star B$. Les produits en haut à droite et en bas à gauche sont respectivement $A^\star BD'$ et $D^\star CA'$. Ces vérifications donnent à la fois les bonnes dimensions et le bon ordre des concaténations.

### II.C — Algorithme de Conway

### Q42
> [!INDICATION]
> Développer le coefficient de la matrice à une case. Quel coefficient neutre laisse un chemin inchangé ? Quel coefficient en interdit la sélection ?

#### Solution

Le vecteur ligne $X$ sélectionne les départs. On prend $x_i=\varepsilon$ sur les états initiaux et $\mathsf{Vide}$ ailleurs. Le vecteur colonne $Y$ sélectionne les arrivées. On prend $y_j=\varepsilon$ sur les états finaux et $\mathsf{Vide}$ ailleurs.

Le coefficient $(0,0)$ du produit est une union de termes $x_i[M_A^\star]_{i,j}y_j$. Le langage vide est absorbant pour la concaténation, donc un terme ne peut contribuer que pour un couple initial-final. Pour un tel couple, concaténer $\varepsilon$ des deux côtés ne change pas le langage. Le terme représente donc $L_{i,j}$ par la propriété admise. L'union de ces langages est précisément celle de Q9. Ainsi

$$\boxed{\mathcal L\bigl([XM_A^\star Y]_{0,0}\bigr)=L_A}.$$

Le cas où un état est à la fois initial et final ne demande aucun traitement particulier : le chemin de longueur nulle est déjà compté sur la diagonale de l'étoile.

### Q43
> [!INDICATION]
> Initialiser toutes les cases avec l'expression du langage vide, puis réunir les étiquettes des transitions de mêmes extrémités. Les deux vecteurs se construisent directement depuis les listes du record.

#### Solution

```ocaml
let langage a =
  let n = a.nb in
  if n = 0 then Vide
  else
    let m = Array.init n (fun _ -> Array.make n Vide) in
    List.iter (fun (i,c,j) ->
      m.(i).(j) <- su (Union (m.(i).(j), Lettre c))) a.trans;
    let x = [| Array.make n Vide |] in
    let y = Array.init n (fun _ -> [| Vide |]) in
    List.iter (fun i -> x.(0).(i) <- Epsilon) a.init;
    List.iter (fun j -> y.(j).(0) <- Epsilon) a.final;
    (produit (produit x (etoile m)) y).(0).(0)
```

La création séparée des lignes évite que l'écriture dans une case modifie une autre ligne. `su` enlève à la racine l'union initiale avec `Vide` ; plusieurs lettres entre les mêmes états sont bien réunies et non écrasées. L'absence totale d'états est traitée avant la construction des matrices.

Notons $\ell_I$, $\ell_F$ et $\ell_T$ les longueurs des listes d'états initiaux, d'états finaux et de transitions.

Pour $n\geq 1$, l'initialisation de `m` coûte $O(n^2)$ et son remplissage $O(\ell_T)$. La construction des deux vecteurs coûte $O(n+\ell_I+\ell_F)$.

L'étoile coûte $O(n^3)$. Le produit d'une ligne par cette matrice coûte $O(n^2)$ et le dernier produit ligne-colonne $O(n)$. Le total est en $O(n^3+\ell_I+\ell_F+\ell_T)$.

Si les listes codent des ensembles sans répétition, cela donne **$O(n^3+|T|)$**, donc **$O(n^3)$ pour un alphabet fixé**, car $|T|\leq|\Sigma|n^2$.

> [!PIEGE]
> Cette borne compte les opérations de **construction** de l'expression en mémoire, avec partage de ses sous-expressions. Développer puis écrire chaque occurrence sous forme de texte est un autre calcul, dont la sortie peut être bien plus longue.

## Partie III — Automate des dérivées d'Antimirov

Une dérivée décrit les continuations possibles après lecture d'une lettre. Plusieurs expressions distinctes peuvent en résulter : c'est ce qui crée des transitions non déterministes. Le quotient $w^{-1}L$, lui, est un *langage* ; on le retrouvera en réunissant les langages des expressions dérivées.

### Q44
> [!INDICATION]
> Isoler le facteur étoilé et le suffixe $ba$. Commencer par dériver l'intérieur de l'étoile.

> [!INDICATION]
> Dans un produit, examiner si le premier facteur peut ne consommer aucune lettre : la lettre lue peut alors provenir du second facteur.

#### Solution

Écrivons $K=(ab+b)^\star$, $E=K(ba)$ et $P=(bK)(ba)$, en fixant ainsi les parenthèses des états qui seront réutilisés en Q45. Dans $ab+b$, la lecture de $a$ ne peut provenir que de $ab$ et il reste $b$. La lecture de $b$ ne peut provenir que du terme $b$ et il reste $\varepsilon$. Pour dériver $K$, il faut remettre $K$ à droite de chaque reste. On a ainsi :

| Expression dérivée | Par $a$ | Par $b$ |
|---|---|---|
| $ab+b$ | $\{b\}$ | $\{\varepsilon\}$ |
| $K$ | $\{bK\}$ | $\{K\}$ |
| $ba$ | $\varnothing$ | $\{a\}$ |

Le langage de $K$ contient $\varepsilon$. Dans $E$, il faut donc prendre en compte **deux origines possibles** de la lettre : une occurrence dans $K$, en gardant le suffixe $ba$, ou la première lettre de $ba$ directement. On obtient

$$\boxed{\partial_a(E)=\{P\}}$$

$$\boxed{\partial_b(E)=\{E,a\}}.$$

Dans la deuxième formule, $E$ correspond à la lecture d'un facteur $b$ sous l'étoile ; $a$ correspond à la décision de lire le $b$ du dernier $ba$.

### Q45
> [!INDICATION]
> Placer l'expression initiale sur un sommet, puis traiter successivement chaque expression nouvellement obtenue. La finalité se teste sur le langage d'un sommet, pas sur son nombre de successeurs.

#### Solution

Q44 a créé les sommets $P$ et $a$ en plus de $E$. Dans $P=(bK)(ba)$, la première lettre doit être $b$ ; la lire redonne exactement $K(ba)=E$. Depuis l'expression $a$, seule la lecture de $a$ est possible, et le reste est l'expression $\varepsilon$. Enfin, les deux dérivées de $\varepsilon$ sont vides. Le calcul est fermé :

| État | Dérivée par $a$ | Dérivée par $b$ |
|---|---|---|
| $E$ | $\{P\}$ | $\{E,a\}$ |
| $P$ | $\varnothing$ | $\{E\}$ |
| $a$ | $\{\varepsilon\}$ | $\varnothing$ |
| $\varepsilon$ | $\varnothing$ | $\varnothing$ |

```text
→ [E] ──a──→ [P] ──b──→ [E]
  [E] ──b──→ [E]
  [E] ──b──→ [a] ──a──→ [ε] →
```

Le même nom désigne partout le même sommet. **$Q=\{E,P,a,\varepsilon\}$** : tous sont accessibles. L'état initial est $E$ et le seul final est $\varepsilon$, car les trois autres expressions imposent encore au moins une lettre. On retrouve, à renommage près, le graphe proposé en Q13.

> [!PIEGE]
> Une dérivée vide signifie qu'il n'y a **pas de transition** sur la lettre, et non qu'il existe une transition vers l'état $\varepsilon$. Il ne s'agit pas ici de l'automate complet des parties.

### Q46
> [!INDICATION]
> Prendre un mot test dans le membre de gauche et appliquer la définition du quotient deux fois, en conservant l'ordre des préfixes.

#### Solution

Pour tout mot $t$, on a les équivalences

$$\begin{aligned}
t\in v^{-1}(u^{-1}L)
 &\iff vt\in u^{-1}L\\
 &\iff u(vt)\in L\\
 &\iff (uv)t\in L\\
 &\iff t\in(uv)^{-1}L.
\end{aligned}$$

On a utilisé l'associativité, non la commutativité de la concaténation. Les deux ensembles ont les mêmes éléments, donc **$v^{-1}(u^{-1}L)=(uv)^{-1}L$**.

### Q47
> [!INDICATION]
> Étendre d'abord la propriété admise d'une expression à un ensemble pour une seule lettre.

> [!INDICATION]
> Pour l'étape de récurrence sur le mot, séparer sa dernière lettre et appliquer Q46.

#### Solution

Pour une lettre $x$, un mot $t$ vérifie $xt\in\mathcal L(S)$ exactement s'il existe $G\in S$ tel que $xt\in\mathcal L(G)$. Le quotient commute donc à l'union. En utilisant l'identité admise pour une expression, on obtient

$$\begin{aligned}
\mathcal L(\partial_x(S))
 &=\bigcup_{G\in S}\mathcal L(\partial_x(G))\\
 &=\bigcup_{G\in S}x^{-1}\mathcal L(G)\\
 &=x^{-1}\mathcal L(S).
\end{aligned}$$

Pour le mot vide, la dérivée de l'ensemble est $S$ lui-même et le quotient ne change pas non plus le langage. Supposons maintenant le résultat établi pour $u$. Dériver par $ux$ revient, par définition et réunion sur les éléments, à dériver par $x$ l'ensemble déjà obtenu après $u$. Ainsi

$$\begin{aligned}
\mathcal L(\partial_{ux}(S))
 &=x^{-1}\mathcal L(\partial_u(S))\\
 &=x^{-1}(u^{-1}\mathcal L(S))\\
 &=(ux)^{-1}\mathcal L(S).
\end{aligned}$$

La dernière égalité est Q46. La récurrence établit **$\mathcal L(\partial_w(S))=w^{-1}\mathcal L(S)$** pour tout $w$.

### Q48
> [!INDICATION]
> Faire une récurrence analogue, mais cette fois avec des ensembles de *sommets*. Comment progresse-t-on d'une lettre dans un automate non déterministe ?

#### Solution

Notons $H_w$ l'ensemble des états atteints depuis $E$ par un chemin d'étiquette $w$. Pour le mot vide, on reste en $E$, donc $H_\varepsilon=\{E\}=\partial_\varepsilon(E)$.

Si $H_u=\partial_u(E)$, un chemin étiqueté par $ux$ se compose d'un chemin menant à un état de $H_u$ puis d'une transition sur $x$. Réciproquement, chacun de ces prolongements est un chemin d'étiquette $ux$.

Pour chaque $G\in H_u$, les éléments de $\partial_x(G)$ appartiennent à $\partial_{ux}(E)$, donc à $Q$. Ils sont ainsi exactement les successeurs de $G$ par $x$. Il vient

$$\begin{aligned}
H_{ux}
 &=\bigcup_{G\in H_u}\partial_x(G)\\
 &=\partial_x(\partial_u(E))\\
 &=\partial_{ux}(E).
\end{aligned}$$

On a prouvé une égalité d'**ensembles d'états**, et pas seulement l'égalité des langages qu'ils représentent.

### Q49
> [!INDICATION]
> Traduire « un état final est atteint » à l'aide de Q48 et de la définition de la finalité. Quel mot tester ensuite dans le quotient ?

#### Solution

Après $w$, les états possibles sont précisément les éléments de $\partial_w(E)$. Il y en a un final si et seulement si l'un de leurs langages contient $\varepsilon$. Cela revient à tester $\varepsilon$ dans la réunion de ces langages. En appliquant Q47 au singleton $\{E\}$, on a donc

$$\begin{aligned}
w\in L_A
 &\iff \varepsilon\in\mathcal L(\partial_w(E))\\
 &\iff \varepsilon\in w^{-1}\mathcal L(E)\\
 &\iff w\in\mathcal L(E).
\end{aligned}$$

La dernière ligne vient de $w\varepsilon=w$. Le raisonnement admet aussi $w=\varepsilon$ : dans ce cas, le test consiste simplement à savoir si l'état initial est final.

### Q50
> [!INDICATION]
> Faire une induction sur l'expression, et non sur la longueur d'un mot : il faut borner une réunion portant sur *tous* les mots non vides.

> [!INDICATION]
> Dans les inclusions fournies, regrouper les dérivées associées à des suffixes non vides. Pour compter, comparer le cardinal de l'image d'un ensemble à celui de l'ensemble de départ.

#### Solution

**Feuilles.** Aucun mot non vide ne fournit d'expression dérivée à partir de $\mathsf{Vide}$ ou de $\varepsilon$. Les deux ensembles correspondants ont pour cardinal 0, le nombre de lettres de ces expressions. Pour une lettre $x$, seule la lecture du mot $x$ fournit un état dérivé, à savoir $\varepsilon$. Le cardinal vaut donc 1.

**Union.** La réunion de (III.1) sur tous les mots non vides donne $Q(G+H)=Q(G)\cup Q(H)$. Le cardinal est au plus la somme des deux cardinaux. L'hypothèse d'induction la majore par $\|G\|+\|H\|$, le nombre de lettres de $G+H$.

**Concaténation.** Dans (III.2), le mot dérivant $G$ est non vide, et tout suffixe utilisé pour dériver $H$ l'est aussi. D'où

$$Q(GH)\subseteq \bigl(Q(G)\cdot\{H\}\bigr)\cup Q(H).$$

L'ensemble de gauche dans cette union est l'image de $Q(G)$ par l'application « concaténer $H$ à droite ». Son cardinal est au plus $|Q(G)|$. En ajoutant au plus $|Q(H)|$, on obtient la borne $\|G\|+\|H\|=\|GH\|$.

**Étoile.** Par (III.3), tout état dérivé par un mot non vide appartient à $Q(G)\cdot\{G^\star\}$. À nouveau, le facteur droit est fixe : le cardinal est au plus $|Q(G)|$, donc au plus $\|G\|$. Or l'étoile n'ajoute aucune occurrence de lettre.

L'induction prouve **$|Q(E)|\leq\|E\|$**. Il reste une différence entre cet ensemble et l'ensemble des états de l'automate : la dérivation par le mot vide fournit l'état initial $E$. Cet état contribue pour *au plus* un sommet supplémentaire. **L'automate est fini, accessible, et possède au plus $\|E\|+1$ états.**

> [!METHODE]
> Borner chaque dérivée prise séparément ne suffirait pas : une infinité de petits ensembles pourrait avoir une réunion infinie. Les inclusions syntaxiques fournissent ici un même ensemble majorant pour tous les mots non vides.

## Bilan

- **Pour raisonner sur un automate**, fixer les extrémités du chemin. Q12 exige un même état de jonction ; Q27 s'appuie sur une même origine dans le miroir déterministe. C'est cette précision qui rend les deux preuves concluantes.
- **Pour programmer la déterminisation**, séparer le contenu d'un état (sa partie d'origine), son code binaire et son nom final. L'invariant « nommé dès la découverte » donne à la fois la terminaison et le décompte des traitements.
- **Pour estimer un algorithme récursif**, noter les dimensions et identifier les sous-calculs réutilisés avant d'écrire la récurrence. Ici, un changement de découpage fait passer d'un coût exponentiel à un coût cubique.
- **Pour les dérivées partielles**, distinguer trois objets : une expression, un ensemble d'expressions et le langage réunion. Q48 porte sur les états, Q47 sur leur sémantique et Q50 sur la taille de leur ensemble.
