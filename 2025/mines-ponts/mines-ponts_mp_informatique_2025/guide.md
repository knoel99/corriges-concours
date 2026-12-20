# Mines-Ponts MP — Informatique 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3ccf7b0280f31c3efec4f37ddac31c03ec503691#diff-dce84a5f495a621ebbf83f5a83d6c240655d78b53082e03aa73249e03d8cbfc2) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c9cd07965b0ba75fb59b3d0e17ed95a85b35c132#diff-dce84a5f495a621ebbf83f5a83d6c240655d78b53082e03aa73249e03d8cbfc2) |

## Présentation du sujet

L’épreuve dure **3 heures**, sans calculatrice. Ses 28 questions traitent un problème d’apprentissage exact : on ne connaît pas le langage $L$, mais on peut demander si un mot lui appartient et si un automate le reconnaît. L’intérêt de la seconde requête tient à la réponse négative : l’oracle ne se contente pas de refuser l’automate, il donne un mot sur lequel celui-ci se trompe.

| Partie | Questions | Travail à accomplir |
|---|---|---|
| Alphabets, mots et automates | Q1–Q9 | Représenter les mots par des listes et exécuter un parcours d’automate. |
| Séparabilité | Q10–Q13 | Relier les continuations d’un mot au nombre d’états nécessaires. |
| Arbre discriminant | Q14–Q21 | Classer un mot par une suite de tests et borner le nombre de feuilles. |
| Apprentissage | Q22–Q28 | Transformer l’arbre en automate, puis exploiter un contre-exemple pour affiner l’arbre. |

**Gestion possible du temps :** 35 minutes pour la première partie, 25 pour la deuxième, 45 pour la troisième, 65 pour la quatrième et 10 pour la relecture. Les fonctions de Q8–Q10 et Q16 sont courtes ; les preuves de Q18–Q21 utilisent surtout les définitions. Il vaut la peine de les traiter même si un programme antérieur reste inachevé.

La difficulté de la fin est de distinguer **cribler tout un préfixe** et **lire ce préfixe, lettre après lettre, dans l’automate proposé**. L’énoncé comporte aussi une difficulté de fond : la coupure annoncée après Q24 ne garantit pas le raffinement demandé. On donnera d’abord la réponse sous les admissions, puis une coupure qui rend l’algorithme d’apprentissage correct.

## Partie I — Alphabets, mots et automates

Une lettre est un constructeur `A` ou `B` ; un mot est une liste de lettres. Un état est représenté lui aussi par un mot, mais ce mot est alors une **étiquette** : l’évolution de l’état est donnée par le champ `transitions`.

### Q1
> [!INDICATION]
> Raisonner sur le couple des deux constructeurs. Combien de couples faut-il distinguer avant de regrouper les cas d’égalité ?

#### Solution

```ocaml
let cmp_letter (x1:letter) (x2:letter) : int =
  match x1, x2 with
  | A, B -> -1
  | B, A -> 1
  | _ -> 0
```

Les deux premiers motifs traitent les couples de lettres distinctes. Le dernier ne peut donc recevoir que deux lettres égales. Seul le signe de l’entier est imposé.

### Q2
> [!INDICATION]
> Comparer deux mots comme deux entrées d’un dictionnaire. Quand peut-on décider sans examiner les lettres restantes ?

> [!INDICATION]
> Traiter séparément l’épuisement d’une liste et la comparaison de deux têtes de listes non vides.

#### Solution

```ocaml
let rec cmp_word (w1:word) (w2:word) : int =
  match w1, w2 with
  | [], [] -> 0
  | [], _ -> -1
  | _, [] -> 1
  | x :: u, y :: v ->
      let k = cmp_letter x y in
      if k = 0 then cmp_word u v else k
```

Deux têtes identiques forment un préfixe commun que l’on peut supprimer. En cas de différence, leur comparaison décide de l’ordre des mots entiers. Si une seule liste est épuisée, le mot correspondant est un préfixe strict de l’autre : il vient en premier.

> [!PIEGE]
> L’ordre lexicographique n’est pas l’ordre par longueur puis par lettres. Par exemple, $aa$ précède $b$ malgré sa longueur supérieure.

### Q3
> [!INDICATION]
> Chercher une structure dans laquelle le signe de `cmp_word` permet, à chaque étape de la recherche, d’écarter une partie des clés.

#### Solution

Un **arbre binaire de recherche immuable** convient. Chaque nœud contient une clé et sa valeur ; les deux sous-arbres sont du même type que l’arbre entier.

```ocaml
type 'a dico =
  | Vide
  | Branche of 'a dico * word * 'a * 'a dico
```

Les clés présentes forment un ensemble fini, sans répétition, muni de l’ordre total lexicographique. L’invariant est le suivant à **chaque nœud** de clé $w$ :

- toute clé du sous-arbre gauche précède strictement $w$ ;
- toute clé du sous-arbre droit suit strictement $w$.

Une recherche peut ainsi choisir un seul sous-arbre. Pour ajouter une clé ou mettre à jour sa valeur, on renvoie de nouveaux nœuds sur le chemin parcouru et on réutilise les sous-arbres inchangés. L’ancien dictionnaire reste disponible. L’équilibrage améliorerait le coût des recherches, mais n’est pas une condition de validité du dictionnaire.

### Q4
> [!INDICATION]
> Traduire les deux clés en listes de lettres, puis vérifier l’ordre des arguments de `WordMap.add` : clé, valeur, dictionnaire.

#### Solution

La première colonne donne les clés communes aux trois dictionnaires. Les trois suivantes donnent les valeurs associées.

| Clé | Valeur pour `delta_a` | Valeur pour `delta_b` | Valeur pour `un_a` |
|---|---|---|---|
| `[]` | `[A]` | `[]` | `false` |
| `[A]` | `[]` | `[A]` | `true` |

```ocaml
let delta_a : word wordmap =
  WordMap.add [] [A] (WordMap.add [A] [] WordMap.empty)

let delta_b : word wordmap =
  WordMap.add [] [] (WordMap.add [A] [A] WordMap.empty)

let un_a : bool wordmap =
  WordMap.add [] false (WordMap.add [A] true WordMap.empty)
```

Le second appel à `add` reçoit le dictionnaire construit par le premier. Aucun de ces appels ne modifie `WordMap.empty`.

### Q5
> [!INDICATION]
> Suivre l’état depuis $\varepsilon$ sur des mots auxquels on ajoute tantôt un $a$, tantôt un $b$. De quelles lettres faut-il vraiment tenir le compte ?

> [!INDICATION]
> Pour écrire l’expression régulière, isoler une première occurrence utile, puis chercher un bloc que l’on peut répéter sans changer le verdict.

#### Solution

Sur la figure, la flèche entrante désigne $\varepsilon$ comme état initial et la flèche sortante désigne $a$ comme seul état final.

On démarre donc dans l’état non final. Les $b$ ne changent rien et chaque $a$ change d’état. On se trouve donc dans l’état final $a$ exactement lorsque le nombre de $a$ déjà lus est impair.

Le langage est **celui des mots ayant un nombre impair de $a$**. On autorise des $b$ en tête, on écrit un $a$ suivi de $b$ en nombre quelconque, puis on ajoute autant de paires de $a$ que nécessaire. Chaque lettre de ces paires peut elle aussi être suivie de $b$ :

$$\boxed{b^*ab^*(ab^*ab^*)^*}$$

En sens inverse, dans tout mot accepté, on peut isoler le premier $a$ et grouper tous les autres par paires. L’expression n’omet donc aucun mot du langage.

### Q6
> [!INDICATION]
> Se rappeler comment sont créés l’état initial et les états de position dans la construction de Glushkov. Quelles transitions peuvent avoir l’état initial pour destination ?

#### Solution

**Il n’existe pas de telle expression.** Dans l’automate des positions de Glushkov, chaque transition arrive à une position de lettre de l’expression. L’état initial, ajouté à ces positions, n’est l’arrivée d’aucune transition. Or l’état initial de l’exemple possède au moins sa boucle sur $b$.

On peut aussi examiner l’état $a$ : il reçoit une transition sur $a$ et une sur $b$, alors que toutes les transitions entrant dans une même position de lettre portent cette lettre.

> [!PIEGE]
> Q5 fournit bien une expression du langage. Cela ne signifie pas que la construction de Glushkov appliquée à une expression de ce langage doive produire **cet automate précis**.

### Q7
> [!INDICATION]
> Pour une transition, un argument choisit le dictionnaire à consulter ; l’autre sert de clé dans ce dictionnaire.

#### Solution

```ocaml
let automaton_example : automaton =
  { initial = [];
    transitions = (fun q x -> WordMap.find q
                     (match x with A -> delta_a | B -> delta_b));
    finals = (fun q -> WordMap.find q un_a)
  }
```

Le champ `finals` n’est pas la valeur booléenne associée à l’état initial : c’est une fonction interrogeable sur **chaque état**. La fermeture `fun q -> ...` fournit le type voulu.

### Q8
> [!INDICATION]
> Dans un parcours de gauche à droite des lettres, que doit contenir l’accumulateur juste avant de lire la lettre suivante ?

#### Solution

```ocaml
let delta_star (a:automaton) (q:state) (w:word) : state =
  List.fold_left a.transitions q w
```

L’accumulateur est l’état courant. Par exemple, sur `[x; y]`, la valeur est `a.transitions (a.transitions q x) y`. Sur `[]`, `fold_left` renvoie directement `q` : c’est bien la transition étendue au mot vide.

### Q9
> [!INDICATION]
> La question précédente autorise un départ en un état arbitraire. Quel départ et quel test terminal définissent la reconnaissance ?

#### Solution

```ocaml
let accepts (a:automaton) (w:word) : bool =
  a.finals (delta_star a a.initial w)
```

On lit tout le mot depuis `a.initial`, puis on interroge `a.finals` sur l’état atteint. Passer provisoirement par un état final ne suffit pas à accepter le mot.

## Partie II — Relation de séparabilité par rapport à un langage

L’oracle d’appartenance renseigne sur un mot complet. Pour comparer deux préfixes, on effectue la même expérience sur chacun : leur ajouter un suffixe et comparer les réponses.

### Q10
> [!INDICATION]
> Repérer les deux mots complets à soumettre à l’oracle. Quelle opération sur les deux booléens signifie que le test les distingue ?

#### Solution

```ocaml
let separated_by (u1:word) (u2:word) (v:disc) : bool =
  Oracle.mem (u1 @ v) <> Oracle.mem (u2 @ v)
```

L’inégalité des booléens traite les deux orientations possibles de la séparation. Le discriminant est ajouté **à droite** des deux préfixes.

### Q11
> [!INDICATION]
> Au lieu de redémontrer séparément trois propriétés sur les mots, chercher un objet associé à chaque mot dont l’inséparabilité exprime l’égalité.

#### Solution

Pour un mot $u$, considérons l’ensemble de tous les suffixes qui permettent de finir dans le langage :

$$R_u=\{v\in\Sigma^*\mid uv\in\Lambda\}.$$

L’absence de discriminant entre $u_1$ et $u_2$ signifie que chaque suffixe appartient aux deux ensembles ou à aucun. C’est exactement $R_{u_1}=R_{u_2}$.

- Chaque ensemble étant égal à lui-même, la relation est réflexive.
- On peut échanger les membres d’une égalité, d’où la symétrie.
- Si deux égalités consécutives ont l’ensemble intermédiaire en commun, le premier ensemble égale le dernier, d’où la transitivité.

Ainsi **$\equiv_\Lambda$ est une relation d’équivalence**, sans hypothèse de régularité sur $\Lambda$.

### Q12
> [!INDICATION]
> Décomposer la lecture d’un mot concaténé en deux parcours consécutifs. Quelle information sur le premier parcours reste disponible au début du second ?

#### Solution

Fixons un suffixe arbitraire $v$. La définition de la transition étendue donne

$$\delta^*(q_0,u_iv)=\delta^*(\delta^*(q_0,u_i),v).$$

Cette identité se vérifie aussi par récurrence sur la longueur de $v$ : pour le suffixe vide on garde l’état courant ; ajouter une dernière lettre revient à appliquer sa transition.

Par hypothèse, les lectures de $u_1$ et $u_2$ laissent le même état courant. La même suite de lettres $v$ produit ensuite, par déterminisme, le même état d’arrivée et donc le même booléen final. Comme cela vaut pour tout $v$, **les mots sont inséparables pour $L_A$**.

> [!METHODE]
> Pour établir une borne inférieure sur le nombre d’états, utiliser cette preuve dans l’autre sens logique : exhiber un suffixe séparant deux mots interdit de les faire parvenir au même état.

### Q13
> [!INDICATION]
> Quel théorème permet de choisir un automate fini pour $L$ ? Regrouper ensuite les mots suivant l’état auquel ils mènent.

> [!INDICATION]
> Pour compter les classes, examiner si un état accessible peut correspondre à plusieurs classes et si une classe peut manquer à l’appel.

#### Solution

Le **théorème de Kleene** caractérise les langages réguliers comme ceux reconnus par un automate fini. Au besoin, on déterminise l’automate et on complète ses transitions par un état puits. Choisissons donc un automate fini déterministe complet reconnaissant $L$.

Pour chaque état accessible, choisissons un mot qui y mène. La classe de ce mot ne dépend pas du choix : Q12 montre que tous les mots arrivant à cet état sont inséparables. De plus, toute classe a un représentant et celui-ci arrive à un état accessible. On a construit une **surjection des états accessibles sur les classes**. En notant $N_L$ leur nombre,

$$\boxed{N_L\leq |Q|<\infty.}$$

> [!PIEGE]
> Q12 ne dit pas que des états différents donnent des classes différentes. Un automate inutilement grand peut avoir plusieurs états qui se comportent de la même façon sur toutes les continuations.

## Partie III — Arbre discriminant

Un sommet interne porte un **test**, une feuille porte une **réponse**, qui est un nom d’état. Le mot à classer reste le même de la racine à la feuille ; c’est le suffixe utilisé pour l’interroger qui change.

### Q14
> [!INDICATION]
> Un parcours récursif visite naturellement toutes les feuilles, mais quel serait le coût d’une concaténation de listes à chaque nœud ?

> [!INDICATION]
> Écrire une auxiliaire qui place les feuilles d’un sous-arbre **devant** une liste déjà disponible.

#### Solution

```ocaml
let states_of_disctree (t:disctree) : state list =
  let rec collect t acc =
    match t with
    | Leaf q -> q :: acc
    | Node (l, _, r) -> collect l (collect r acc)
  in
  collect t []
```

L’invariant de l’auxiliaire est que `collect t acc` donne les étiquettes des feuilles de `t`, de gauche à droite, suivies de `acc`. Au nœud, les étiquettes de droite sont placées devant `acc`, puis celles de gauche devant le tout. Une feuille ne demande qu’un `::` ; le mot qui lui sert d’étiquette n’est pas recopié.

S’il y a $k$ sommets internes et $f$ feuilles, le nombre d’arêtes est $2k$ en comptant les fils, et $k+f-1$ en comptant les sommets autres que la racine. Il y a donc $2f-1$ sommets au total. À coût constant par sommet, le parcours est en **$\Theta(f)$**.

> [!PIEGE]
> Avec `feuilles l @ feuilles r`, la liste de gauche serait recopiée. Dans un peigne où chaque fils droit est une feuille, le maillon de la feuille la plus à gauche serait ainsi recopié à chaque concaténation. Le mot lui-même reste partagé.

### Q15
> [!INDICATION]
> Avant de former à la main chaque concaténation, comparer la première lettre de $ba$ à celle des mots du langage.

#### Solution

Ici $L$ est le langage dénoté par $ab^*a$. Tous ses mots commencent par $a$. Quel que soit le discriminant $v$, le mot $bav$ commence par $b$ et chaque réponse de l’oracle est négative.

Dans $T_0$, on va donc toujours à droite. On passe successivement par les nœuds $\varepsilon$, $bbbba$ et $aba$. On obtient

$$\boxed{\lfloor ba\rfloor=b.}$$

L’exemple du sujet inverse les réponses pour le criblage de $abb$. Ce mot n’appartient pas à $L$. En lui ajoutant $b^4a$, on obtient $ab^6a$, qui appartient à $L$. C’est bien ce qui explique le chemin allant à droite puis à gauche vers la feuille $a$.

### Q16
> [!INDICATION]
> Traduire séparément le cas d’une feuille et celui d’un sommet interne. Dans l’appel récursif, quel argument doit rester inchangé ?

#### Solution

```ocaml
let rec sift (t:disctree) (u:word) : state =
  match t with
  | Leaf q -> q
  | Node (l, v, r) ->
      if Oracle.mem (u @ v) then sift l u else sift r u
```

Le mot `u @ v` sert uniquement à prendre la décision locale. Descendre ensuite avec ce mot au lieu de `u` reviendrait à accumuler les discriminants, ce qui n’est pas la définition du criblage.

### Q17
> [!INDICATION]
> Compter les tests sur un seul chemin. Pour chaque test, distinguer la fabrication de la requête et le traitement de la requête par l’oracle.

> [!INDICATION]
> Dans `u @ v`, laquelle des deux listes est recopiée ? Quelle est néanmoins la longueur du mot vu par l’oracle ?

#### Solution

Notons $P$ la liste des étiquettes internes sur le chemin parcouru. À un nœud de discriminant $v$ :

- former `u @ v` demande un temps de l’ordre de $1+|u|$, car la seconde liste peut être partagée ;
- le mot ainsi formé a pour longueur $|u|+|v|$, ce qui donne le coût de la requête ;
- le choix du fils est en temps constant.

Avec le traitement de la feuille, le coût du chemin est donc de l’ordre de

$$1+\sum_{v\in P}\bigl(1+|u|+\mu(|u|+|v|)\bigr).$$

La hauteur $h$ comptée en arêtes majore le nombre de tests. Si le coût $\mu$ est non décroissant, une borne de pire cas est

$$\boxed{O\!\left(1+h\bigl(1+|u|+\mu(|u|+M)\bigr)\right).}$$

Si $\mu$ n’est pas supposée monotone, son majorant à utiliser dans la parenthèse est $\max_{0\leq k\leq M}\mu(|u|+k)$. Pour une feuille seule, aucune longueur de discriminant n’intervient : le coût est constant. Le parcours ne visite pas tout l’arbre et n’appelle jamais `Oracle.equiv` ; c’est pourquoi ni $n$ ni $\nu$ ne sont nécessaires dans la borne.

### Q18
> [!INDICATION]
> Suivre simultanément les deux mots depuis la racine. Où se trouve une preuve de la différence de leurs chemins ?

#### Solution

Des criblats distincts correspondent à deux feuilles différentes. Les chemins coïncident d’abord, puis, à leur dernier sommet commun, prennent deux fils différents. Appelons $v$ le discriminant stocké à ce sommet.

Pour le mot allant à gauche, la concaténation avec $v$ appartient à $L$ ; pour le mot allant à droite, elle n’y appartient pas. On a donc exhibé un témoin :

$$\boxed{1_L(u_1v)\ne 1_L(u_2v).}$$

Cette preuve ne suppose pas l’arbre accessible.

### Q19
> [!INDICATION]
> Écrire la contraposée de la propriété que l’on vient de démontrer.

#### Solution

Si les criblats étaient distincts, Q18 fournirait un discriminant. Cela contredit l’inséparabilité. Par conséquent,

$$\boxed{u_1\equiv_Lu_2\ \Longrightarrow\ \lfloor u_1\rfloor=\lfloor u_2\rfloor.}$$

La réciproque ne vaut pas pour un arbre quelconque. Avec une seule feuille, par exemple, tous les mots ont le même criblat, même lorsque le langage permet d’en séparer certains.

### Q20
> [!INDICATION]
> Cribler non plus des mots arbitraires, mais les étiquettes mêmes de deux feuilles. Exploiter l’hypothèse d’accessibilité avant de compter.

#### Solution

Soient $p$ et $q$ les étiquettes de deux feuilles distinctes. Leurs criblats sont respectivement $p$ et $q$, car l’arbre est accessible. Ils sont donc différents, et Q18 montre que $p$ et $q$ ne peuvent pas appartenir à la même classe.

Associer à chaque feuille la classe de son étiquette définit ainsi une injection dans l’ensemble des classes de $\equiv_L$. Cet ensemble est fini par Q13. La borne cherchée est

$$\boxed{f(T)\leq N_L,}$$

où $f(T)$ est le nombre de feuilles. On n’a pas besoin de connaître numériquement $N_L$ pour s’en servir dans une preuve de terminaison.

### Q21
> [!INDICATION]
> Que peut-on reconstituer de la première réponse de l’oracle quand on sait dans quelle feuille le chemin s’est terminé ?

#### Solution

Un criblat identifie une feuille unique, car les étiquettes de feuilles sont distinctes. Deux mots de même criblat ont donc pris le même fils de la racine.

Dans un arbre démêlant, la question à la racine est l’appartenance de $u\varepsilon$, c’est-à-dire de $u$, à $L$. Prendre le même fils signifie que cette question a eu la même réponse. Ainsi **$1_L(u_1)=1_L(u_2)$**.

> [!METHODE]
> Retenir les rôles distincts des hypothèses : l’accessibilité permet de cribler une étiquette vers elle-même ; la racine $\varepsilon$ permet de lire l’appartenance à $L$ dans le côté où se trouve la feuille.

## Partie IV — Automate tiré d’un arbre discriminant

Pour définir une transition, on part d’un état-étiquette, on lui ajoute une lettre, puis on crible ce nouveau mot. Reste à savoir si l’automate construit de cette façon reconnaît exactement $L$ : c’est précisément ce que vérifie la requête d’équivalence.

### Q22
> [!INDICATION]
> Énumérer les états. Pour chacun d’eux, quelles sont les deux destinations à calculer une fois pour toutes ?

> [!INDICATION]
> Les états finals peuvent être obtenus sans nouvelle interrogation de l’oracle : revenir à leur définition dans l’arbre.

#### Solution

```ocaml
let automaton_of_disctree (t:disctree) : automaton =
  let add_state d q =
    WordMap.add q (sift t (q @ [A]), sift t (q @ [B])) d
  in
  let d =
    List.fold_left add_state WordMap.empty (states_of_disctree t)
  in
  let f = match t with
    | Node (l, _, _) -> states_of_disctree l
    | Leaf _ -> assert false
  in
  { initial = [];
    transitions = (fun q x ->
      let qa, qb = WordMap.find q d in
      match x with A -> qa | B -> qb);
    finals = (fun q -> List.mem q f)
  }
```

L’entrée du dictionnaire à la clé `q` contient les destinations dans l’ordre `A`, `B`. Chacune est une étiquette de feuille, puisque `sift` renvoie une telle étiquette. On obtient ainsi deux transitions définies sur chaque état, comme l’exige un automate complet sur l’alphabet binaire.

La racine d’un crible est interne, ce qui exclut le cas `Leaf _` pour l’extraction de `f`. Enfin, les requêtes d’appartenance nécessaires aux transitions sont effectuées **pendant la construction** : l’automate obtenu peut ensuite lire un mot sans faire appel à l’oracle.

### Q23
> [!INDICATION]
> L’une des deux étiquettes de feuille est imposée. Demander son appartenance, puis chercher à faire fournir l’autre étiquette par une requête d’équivalence.

> [!INDICATION]
> Quel automate très simple se tromperait précisément sur les mots d’appartenance opposée à celle du mot imposé ?

#### Solution

Interrogeons `Oracle.mem []` et appelons `b0` la réponse. Fabriquons un automate qui répond `b0` sur tout mot :

```ocaml
let constant b0 : automaton =
  { initial = [];
    transitions = (fun _ _ -> []);
    finals = (fun _ -> b0) }
```

Cet automate reconnaît le langage plein si `b0` vaut `true`, le langage vide sinon. Par l’hypothèse de Q23, `Oracle.equiv (constant b0)` fournit donc un contre-exemple `w`. Sur `w`, la vraie réponse est l’opposé de `b0`. En particulier, `w` n’est pas le mot vide.

```ocaml
let premier_crible b0 w =
  if b0 then Node (Leaf [], [], Leaf w)
  else Node (Leaf w, [], Leaf [])
```

La racine $\varepsilon$ teste directement l’appartenance. La feuille gauche est étiquetée par le mot accepté, la feuille droite par le mot refusé : chacun des deux mots rejoint donc sa propre feuille. Les trois exigences sont vérifiées : **accessibilité, racine démêlante, présence de $\varepsilon$ parmi les feuilles**.

### Q24
> [!INDICATION]
> La formule avec $c_i$ n’a de sens que tant qu’il reste une lettre à lire. Reformuler les mots $\tau_i$ en utilisant le « reste à lire » après le préfixe.

> [!INDICATION]
> Pour $i=\gamma$, rattacher un des booléens à l’expérience « cribler $c$ » et l’autre à l’expérience « lire $c$ dans $A$ ».

#### Solution

L’état initial noté $q_\varepsilon$ est $\varepsilon$. Soit $\rho_i$ le suffixe restant après $\pi_i$.

Pour $i<\gamma$, la première lettre de $\rho_i$ est $c_i$. La factorisation de $c$ impose de lire $\sigma_i=c_{i+1}\cdots c_{\gamma-1}$ pour la queue de ce suffixe. En particulier, $\sigma_{\gamma-1}=\varepsilon$.

Une fois $c$ entièrement lu, $\rho_\gamma=\varepsilon$. Les définitions prolongées sont $\tau_i=p_i\rho_i$ et $\widehat\tau_i=\widehat p_i\rho_i$, sans faire intervenir de lettre $c_\gamma$.

**Du côté du criblage.** On a $p_\gamma=\lfloor c\rfloor$. L’étiquette $p_\gamma$ se crible vers elle-même. Les mots $c$ et $p_\gamma$ ayant le même criblat dans un arbre démêlant, Q21 donne

$$1_L(\tau_\gamma)=1_L(c).$$

**Du côté de l’automate.** Pour tout état-étiquette $q$, sa feuille est à gauche de la racine si et seulement si $q\in L$, par accessibilité. Le test final de l’automate en $q$ est donc justement $1_L(q)$. Comme $\widehat p_\gamma$ est l’état où finit la lecture de $c$,

$$1_L(\widehat\tau_\gamma)=1_{L_A}(c).$$

Le mot $c$ est un contre-exemple : ces deux booléens diffèrent. Cela démontre **$1_L(\tau_\gamma)\ne 1_L(\widehat\tau_\gamma)$**, et en particulier les deux états de fin sont distincts.

### Q25
> [!INDICATION]
> Tenir deux colonnes : le criblat du véritable préfixe et l’état atteint depuis l’état initial. Comment passer à la ligne suivante dans chacune des colonnes ?

> [!INDICATION]
> Si la liste restant à lire est `x :: s`, identifier dans cette liste la lettre du pas courant et le discriminant proposé. Tester les conditions avant de passer au pas suivant.

#### Solution

Voici la recherche littérale, sous l’admission. Au début d’un appel de `scan`, `pref` est $\pi_i$, `p` est son criblat et `q` est $\widehat p_i$. Initialement, les trois valent `[]` : la feuille $\varepsilon$ existe et l’arbre est accessible.

```ocaml
let split (t:disctree) (c:word) : state * state * disc =
  let rec scan pref p q rest =
    match rest with
    | [] -> failwith "aucun indice satisfaisant les conditions"
    | x :: s ->
        let pref' = pref @ [x] in
        let pp = p @ [x] in
        let p' = sift t pref' in
        let q' = sift t (q @ [x]) in
        if p = q && p' <> q' && separated_by pp p' s then
          (pp, p', s)
        else scan pref' p' q' s
  in
  scan [] [] [] c
```

`p'` provient du criblage du **préfixe entier** prolongé d’une lettre. `q'` provient d’une **transition de l’automate**. Le premier succès donne bien le plus petit indice satisfaisant les conditions. Si l’on prend la séparation comme une conséquence admise de la divergence, son test serait redondant sous cette hypothèse.

**Pourquoi distinguer cette réponse d’un programme garanti ?** Q24 donne des états égaux au départ et distincts à la fin, donc forcément une première divergence. Elle n’identifie pas le suffixe restant comme discriminant.

Prenons $L=\{aa,aaa\}$. Le crible porte le test $\varepsilon$ à la racine, $aa$ à gauche et $\varepsilon$ à droite.

L’état initial de l’automate boucle sur les deux lettres puisque $a$ et $b$ sont tous deux hors de $L$. Le mot $c=aaa$ est donc un contre-exemple autorisé.

| Longueur du préfixe | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Criblat du préfixe $p_i$ | $\varepsilon$ | $\varepsilon$ | $aa$ | $aa$ |
| État atteint $\widehat p_i$ | $\varepsilon$ | $\varepsilon$ | $\varepsilon$ | $\varepsilon$ |

Le seul indice candidat est $i=1$. Il faudrait séparer $a$ et $aa$ par le suffixe $a$. Or les concaténations $aa$ et $aaa$ **appartiennent toutes deux au langage cible**, alors que l’automate proposé les refuse toutes deux.

Le cas d’échec du programme est donc exclu par l’admission, mais pas par les définitions. Il n’existe pas de fonction totale réalisant cette spécification littérale sur tous les contre-exemples.

### Q26
> [!INDICATION]
> Une fois la feuille à remplacer trouvée, une seule requête suffit à décider l’orientation des deux fils. Laquelle ?

> [!INDICATION]
> Pour vérifier ensuite l’accessibilité, demander où arrivait le nouveau mot **avant** de remplacer la feuille.

#### Solution

```ocaml
let substitute (t:disctree) ((pp,p,s):state * state * disc) : disctree =
  let branch =
    if Oracle.mem (pp @ s) then Node (Leaf pp, s, Leaf p)
    else Node (Leaf p, s, Leaf pp)
  in
  let rec replace = function
    | Leaf q -> if q = p then branch else Leaf q
    | Node (l, v, r) -> Node (replace l, v, replace r)
  in
  replace t
```

La fonction `replace` préserve les discriminants des anciens nœuds et ne change l’étiquette d’aucune autre feuille. Le nouveau nœud a le fils `pp` à gauche exactement lorsque le test sur `pp` donne vrai. Le test sur `p` donne la réponse opposée si `s` est bien un discriminant.

**Limite de la seconde admission.** Choisir correctement la droite et la gauche à ce nouveau nœud ne suffit pas : il faut encore que les deux mots **parviennent à ce nœud**. Or l’indice de Q25 vérifie $p_j=\widehat p_j$. La définition des transitions donne alors

$$\lfloor p_jc_j\rfloor=\widehat p_{j+1}.$$

Cet état est annoncé **distinct** de $p_{j+1}$, alors que c’est la feuille $p_{j+1}$ que l’on remplace. Le criblage de `pp` passe donc ailleurs. Sa nouvelle feuille n’est pas atteinte par son étiquette, ou bien cette étiquette était déjà présente à l’autre feuille et on l’a dupliquée.

Sur l’arbre de Q25, prendre cette fois $c=aa$ illustre le problème même avec un vrai séparateur. Les mots proposés sont $a$ et $aa$, séparés par $\varepsilon$. On modifierait la feuille $aa$, dans le sous-arbre gauche. Mais $a$ est refusé dès la racine et va à droite, indépendamment de cette modification.

> [!METHODE]
> Pour scinder une classe provisoire, vérifier deux conditions séparées : les deux témoins aboutissent aujourd’hui à **la même feuille**, et le nouveau test leur donnera **deux réponses différentes**.

### Q27
> [!INDICATION]
> Distinguer trois décisions : le langage est-il vide ou plein ? L’hypothèse courante est-elle bonne ? Sinon, quelle feuille peut-on réellement scinder ?

> [!INDICATION]
> Pour trouver une coupure valide, lire un préfixe dans l’automate, puis soumettre à l’oracle son état-étiquette suivi du reste du mot. Comparer cette expérience avant et après la lecture d’une lettre de plus.

#### Solution

Sous les admissions, la boucle suggérée par le sujet proposerait `automaton_of_disctree t` puis, en cas d’erreur sur `c`, reprendrait avec `substitute t (split t c)`. Le variant est le nombre de classes restant disponibles. Pour que ce raisonnement soit effectivement applicable, corrigeons la recherche de la feuille, sans modifier `substitute`.

**1. Trouver deux mots arrivant à la même feuille.** Pour chaque position $i$, formons le booléen

$$B_i=1_L(\widehat p_i\rho_i),$$

où $\rho_i$ est le reste à lire. Au début, l’état-étiquette est $\varepsilon$ et le reste est $c$, donc $B_0=1_L(c)$. À la fin, le reste est vide et Q24 donne $B_\gamma=1_{L_A}(c)$. Ces valeurs sont différentes, puisque le mot fourni par l’oracle est un contre-exemple : il existe un indice où deux termes consécutifs diffèrent, sans qu’il soit nécessaire de supposer la suite monotone.

À cet indice, notons `q` l’état $\widehat p_i$, `x` la lettre $c_i$ et `s` le suffixe $\sigma_i$. L’expérience qui définit $B_i$ interroge le mot `(q @ [x]) @ s`. Celle qui définit $B_{i+1}$ interroge `p @ s`, où `p` est la destination de la transition depuis `q` sur `x`. On peut donc employer directement Q10 :

```ocaml
let split_valide (t:disctree) (c:word) : state * state * disc =
  let rec scan q = function
    | [] -> assert false
    | x :: s ->
        let pp = q @ [x] in
        let p = sift t pp in
        if separated_by pp p s then (pp, p, s)
        else scan p s
  in
  scan [] c
```

Ici `[] -> assert false` est réellement justifié par les deux valeurs extrêmes. La différence essentielle avec Q25 est que l’ancienne feuille à remplacer est calculée comme **le criblat de `pp`**, et non comme le criblat du préfixe entier du contre-exemple.

**2. Vérifier que le raffinement est valide.** Les mots `pp` et `p` se criblaient tous deux vers `p` : pour le premier c’est sa construction, pour le second c’est l’accessibilité. Ils sont distincts car `s` les sépare. Si `pp` était une étiquette déjà présente, l’accessibilité imposerait que son criblat soit `pp`, en contradiction avec ce qui précède.

La substitution crée donc une feuille réellement nouvelle. Les deux mots empruntent leur ancien chemin commun jusqu’au nouveau test, puis prennent chacun la branche portant leur étiquette. Les autres étiquettes ne passaient pas par la feuille modifiée et restent accessibles. Enfin, l’ancienne étiquette `p` est conservée, même si c’est $\varepsilon$, et la racine démêlante est inchangée. **Le nouvel arbre est un crible ayant exactement une feuille de plus.**

**3. Piloter l’apprentissage.** On réutilise `constant` et `premier_crible` de Q23.

```ocaml
let learn () : automaton =
  let b0 = Oracle.mem [] in
  let a0 = constant b0 in
  let rec boucle t =
    let a = automaton_of_disctree t in
    match Oracle.equiv a with
    | Oracle.Yes -> a
    | Oracle.Counterexample c ->
        boucle (substitute t (split_valide t c))
  in
  match Oracle.equiv a0 with
  | Oracle.Yes -> a0
  | Oracle.Counterexample w -> boucle (premier_crible b0 w)
```

Le premier test traite aussi bien le langage vide que le langage plein : dans ces deux cas, l’automate constant choisi à partir de `b0` est déjà correct. Sinon, on dispose des deux étiquettes nécessaires pour commencer.

**4. Prouver l’arrêt.** L’invariant de `boucle` est « `t` est un crible ». Le variant est

$$\boxed{V(T)=N_L-f(T).}$$

Par Q20, c’est un entier non négatif. Chaque contre-exemple fait augmenter $f(T)$ de un, donc diminuer strictement le variant. Les opérations d’une itération sont finies : l’arbre est fini, tout comme le mot donné par l’oracle. La boucle termine. La réponse `Oracle.Yes`, seule branche renvoyant un automate, en certifie la correction.

> [!METHODE]
> Un variant de preuve n’a pas à être calculable par le programme. Ici on ignore $N_L$ pendant l’apprentissage, mais son existence empêche une suite infinie de raffinements.

### Q28
> [!INDICATION]
> Une borne vaut pour tous les automates qui reconnaissent $L$ ; une autre vaut pour tous les cribles. Dans quels sens encadrent-elles le nombre d’états à l’instant où l’oracle répond `Yes` ?

#### Solution

Deux mots appartenant à deux classes d’inséparabilité différentes ne peuvent mener au même état dans un automate reconnaissant $L$ : c’est Q12. Il faut donc **au moins $N_L$ états** à tout automate solution.

À l’inverse, le crible final a **au plus $N_L$ feuilles** par Q20, et l’automate construit a un état par feuille. Or il reconnaît $L$, si bien que la borne inférieure lui est aussi applicable. Son nombre d’états est exactement $N_L$ : **il est minimal**.

Dans le cas du langage vide ou du langage plein, on s’est arrêté avant de construire un crible. L’automate renvoyé n’a qu’un état et il en faut au moins un pour disposer d’un état initial.

## Bilan

- **Programmation sur listes :** pour respecter l’ordre des lettres, employer un pli gauche ; pour rassembler des feuilles en temps linéaire, construire la liste résultat avec `::` et un accumulateur.
- **Preuve de séparabilité :** dans un automate, un suffixe distinguant deux mots impose deux états différents ; dans un arbre, un embranchement où deux chemins divergent fournit lui-même un tel suffixe.
- **Exploitation d’un contre-exemple :** comparer une suite d’expériences dont les deux extrémités donnent des réponses opposées. La différence entre deux expériences consécutives localise un test utile.
- **Vérification du raffinement :** avant de remplacer une feuille, contrôler où arrivent ses deux futurs représentants. C’est cette vérification locale qui permet ensuite d’utiliser la borne globale $N_L$, d’abord pour terminer, puis pour conclure à la minimalité.
