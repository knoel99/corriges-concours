# Mines-Ponts MP — Informatique 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure **3 heures**, sans calculatrice. Elle part d'une distinction utile en compression : déterminer **quelles lettres sont fréquentes** et retrouver rapidement **le code déjà attribué à une lettre** sont deux problèmes différents.

- **Q1 à Q21 : compter.** On passe d'un accès direct dans un grand tableau à des listes de collisions, puis à un tableau dont seules certaines entrées sont significatives. Les outils sont les listes OCaml, les tableaux mutables, les invariants et l'espérance d'une somme d'indicatrices.
- **Q22 à Q33 : chercher.** On code d'abord la recherche dans un arbre binaire ordonné. On choisit ensuite sa forme par programmation dynamique. Les dernières questions demandent de comparer des arbres optimaux quand un poids varie ; elles sont sensiblement plus difficiles que la construction de l'algorithme lui-même.

Une gestion possible du temps est de réserver environ une heure à la première partie, de traiter ensuite Q22 à Q27 d'un seul tenant et de garder le reste pour la preuve de monotonie et la relecture. En cas de difficulté en Q11 ou Q30, poursuivre : ni le tableau creux ni la conception de l'algorithme quadratique ne dépendent de la résolution de ces difficultés.

On garde les types et les primitives fournis. Dans la première partie, trois nombres doivent rester distincts : $\lambda$ est le nombre de lettres **possibles**, $n=|t|$ le nombre de lettres **lues** et $v=[w]$ le nombre de lettres **distinctes lues**. En espace, l'entrée ne sera pas comptée ; la pile sera signalée quand elle change la réponse.

## Partie 1 — Fonction de distribution des lettres d'un texte

## 1.1 — Avec un tableau exhaustif et une liste

Un tableau permet un accès en temps constant par numéro de lettre. Reste à déterminer le prix que l'on paie pour les cases correspondant à des lettres absentes.

### Q1
> [!INDICATION]
> Regarder le type renvoyé au cas vide, puis distinguer la valeur de l'affectation et la valeur de la branche non vide.

> [!INDICATION]
> Pour l'hérédité, énoncer une propriété portant sur toutes les cases du tableau, pas simplement sur celle de la tête de liste.

#### Solution

L'argument a le type `texte`, donné dans la déclaration. Le cas vide crée un tableau rempli de l'entier `0`. Dans l'autre branche, l'affectation est suivie de `theta` : on renvoie le tableau, pas le résultat de l'affectation. D'où le type **`texte -> int array`**.

La propriété de récurrence est : « Pour tout texte de longueur $n$, le résultat est de longueur $\lambda$ et, pour tout $u$, sa case $u$ contient le nombre d'occurrences de la lettre de numéro $u$. »

- Si $n=0$, le tableau a la longueur annoncée et chaque fréquence est nulle.
- Pour le texte `u::s`, l'hypothèse de récurrence s'applique à `s`, plus court d'une lettre. Le tableau a déjà la bonne longueur. Pour un numéro différent de `u`, le nombre d'occurrences est celui de `s`, et la case est conservée. Pour `u`, le nombre et la case augmentent tous les deux de un.

La propriété vaut donc à toute longueur.

### Q2
> [!INDICATION]
> Une fois les fréquences disponibles, que faut-il filtrer pour passer d'une fonction définie sur tout l'alphabet à une répartition ?

#### Solution

On appelle `fonction1` **une seule fois**. Un parcours complet du tableau trouve toutes les lettres présentes, y compris si les numéros rencontrés sont très éloignés les uns des autres.

```ocaml
let cree_repartition (t : texte) : repartition =
  let f = fonction1 t in
  let r = ref [] in
  for u = lambda - 1 downto 0 do
    if f.(u) > 0 then r := (u, f.(u)) :: !r
  done;
  !r
```

Après le traitement de l'indice `u`, `!r` contient les couples utiles dont l'indice est au moins `u`. Le parcours décroissant suivi de l'insertion en tête produit même une liste par indices croissants, ce qui n'était pas exigé.

> [!METHODE]
> Si l'ordre de sortie est libre, construire une liste avec `::`. Ajouter chaque couple à la fin par concaténation ferait reparcourir la liste déjà construite.

### Q3
> [!INDICATION]
> Distinguer les opérations payées une fois par lettre du texte de celles payées une fois par case du tableau.

#### Solution

La descente et la remontée de `fonction1` font un travail constant par cellule de texte. Une seule création de tableau est effectuée, dans le cas vide, mais elle initialise $\lambda$ entiers. La boucle de `cree_repartition` teste ensuite chacune des $\lambda$ cases ; une insertion éventuelle est de coût constant. Le temps total est donc **$\Theta(\lambda+n)$**. Même pour un texte vide, les opérations sur l'alphabet entier subsistent.

### Q4
> [!INDICATION]
> Compter les données présentes au même instant. Que reste-t-il à exécuter lorsque `fonction1` arrive au cas vide ?

#### Solution

Le tableau de fréquences occupe $\Theta(\lambda)$ mots. La répartition en construction ne contient pas plus de $\lambda$ couples ; elle ne change donc pas cet ordre de grandeur. **Si l'on compte les structures de données seulement, la réponse en fonction de $\lambda$ est $\Theta(\lambda)$.**

Pour la consommation effective, il faut également examiner `fonction1`. Après son appel récursif, cette fonction doit relire `u`, incrémenter une case et renvoyer le tableau. L'appel n'est pas terminal. À l'initialisation du tableau, il y a autant de cadres en attente que de lettres du texte. **Pile comprise, le pic d'espace est $\Theta(\lambda+n)$**. Une borne en fonction de $\lambda$ seul ne serait alors pas correcte : même sur un alphabet à une seule lettre, le texte peut être arbitrairement long.

### Q5
> [!INDICATION]
> Compter les couples de la liste renvoyée, non les cases qui ont servi à la produire.

#### Solution

La sortie contient **exactement $v$ couples**. Son ordre de grandeur est $\Theta(v)$ pour $v>0$, ou $\Theta(1+v)$ si l'on inclut la valeur représentant la liste vide.

### Q6
> [!INDICATION]
> Un courriel en français exploite-t-il, même une seule fois, une fraction importante de l'alphabet Unicode ?

#### Solution

Le nombre $\lambda=1\,114\,112$ est fixé par Unicode, pas par le contenu du message. Dans un courriel usuel, les lettres accentuées, chiffres, espaces et signes de ponctuation accroissent un peu la valence, mais l'on reste typiquement à quelques dizaines de caractères distincts. La longueur elle-même est ordinairement petite devant le million.

Le **temps** de Q3 est alors dominé par les parcours du tableau. L'**espace de pointe** est aussi dominé par ce tableau, tandis que la **liste rendue** n'a qu'un couple par caractère distinct. Le paradoxe apparent disparaît : le résultat est petit, mais sa construction n'a pas exploité cette petitesse.

## 1.2 — Avec une table modulaire

La case de numéro `u mod m` remplace la case de numéro `u`. Plusieurs lettres peuvent désormais partager une liste : il faut conserver leur numéro en plus de leur fréquence.

### Q7
> [!INDICATION]
> En parcourant la liste, séparer les cas « clé trouvée », « clé différente » et « liste épuisée ».

#### Solution

```ocaml
let rec incremente_repartition (r : repartition) (u : unicode)
    : repartition =
  match r with
  | [] -> [(u, 1)]
  | (x, k) :: s ->
      if x = u then (x, k + 1) :: s
      else (x, k) :: incremente_repartition s u
```

Si l'on atteint `[]`, toutes les clés ont été examinées et la nouvelle fréquence vaut un. Si l'on trouve la clé, inutile de regarder le suffixe, car une répartition contient un seul couple par lettre présente. En particulier, l'algorithme ne crée pas de doublon à la deuxième occurrence.

### Q8
> [!INDICATION]
> Décrire ce que doit contenir la table après la lecture d'un préfixe. Combien de ses cases changent à la lecture de la lettre suivante ?

#### Solution

```ocaml
let cree_modulaire (t : texte) m : repartition array =
  let a = array_make m [] in
  let rec lire = function
    | [] -> ()
    | u :: s ->
        let j = u mod m in
        a.(j) <- incremente_repartition a.(j) u;
        lire s
  in
  lire t;
  a
```

Initialement toutes les répartitions sont vides. Après chaque préfixe lu, la case `j` décrit exactement les lettres de ce préfixe de résidu `j`. La prochaine lettre n'affecte pas les autres classes. L'appel à Q7 renvoie une **nouvelle liste** ; il est donc nécessaire de la réaffecter à la case.

> [!PIEGE]
> La clé conservée dans le couple est `u`, pas `j`. Conserver uniquement le résidu confondrait deux lettres différentes entrant en collision.

### Q9
> [!INDICATION]
> Dans combien de listes une même lettre peut-elle apparaître ? Dans sa liste, combien de couples lui correspondent ?

#### Solution

Une lettre présente appartient à une unique classe de congruence, et elle fournit un seul couple dans cette classe. La valence est donc la somme des longueurs des listes.

```ocaml
let valence (a : repartition array) =
  let total = ref 0 in
  for j = 0 to array_length a - 1 do
    total := !total + list_length a.(j)
  done;
  !total
```

Il ne faut pas sommer les fréquences : on retrouverait alors la longueur du texte, et non sa valence.

### Q10
> [!INDICATION]
> Écrire l'effectif d'une case comme une somme d'indicatrices. Isoler le seul indice sur lequel porte la condition.

#### Solution

Pour $i\ne i_0$, l'événement $X_{i_0}=\ell_0$ ne modifie pas la loi de $X_i$, par indépendance. L'espérance conditionnelle de $\mathbf{1}_{\{X_i=\ell\}}$ vaut donc $1/m$. Pour $i=i_0$, cette indicatrice vaut avec certitude 1 si $\ell=\ell_0$, et 0 sinon. Par linéarité de l'espérance conditionnelle,

$$\boxed{\mathbb{E}[Z_\ell\mid X_{i_0}=\ell_0]=\frac{v-1}{m}+\mathbf{1}_{\{\ell=\ell_0\}}.}$$

La case du symbole fixé n'est pas une case tirée au hasard indépendamment de lui : elle contient déjà ce symbole.

### Q11
> [!INDICATION]
> Majorer le coût d'un accès par la charge finale de sa propre case. Raisonner pour une position fixée avant de sommer sur tout le texte.

> [!INDICATION]
> Pour un tirage de lettres distinctes, compter les numéros encore disponibles après fixation d'un numéro. Les classes modulo $m$ n'ont pas obligatoirement la même taille.

#### Solution

Précisons le modèle habituel de cette moyenne. On fixe le **motif d'égalité** entre les positions : par exemple, le motif d'un texte à quatre positions pourrait être « première lettre, deuxième lettre, première lettre, troisième lettre ». On attribue uniformément des numéros distincts aux $v$ lettres ainsi distinguées. Cela revient à choisir uniformément l'ensemble des numéros, puis à les attribuer sans biais aux lettres du motif. Les fréquences peuvent être très inégales sans dépendre des numéros attribués.

À une position fixée, conditionnons par le numéro $u$ de la lettre. Parmi les $\lambda-1$ numéros disponibles pour une autre lettre, $s-1$ ont le même résidu que $u$, où $s$ est le cardinal de sa classe. Les numéros de même résidu étant espacés de $m$,

$$s-1\le\left\lfloor\frac{\lambda-1}{m}\right\rfloor.$$

Si $\lambda>1$, la probabilité de collision d'une autre lettre avec celle de la position fixée est donc au plus $1/m$. En sommant les indicatrices sur les $v-1$ autres lettres, on obtient **au plus $(v-1)/m$ autres couples en moyenne** dans la case finale. Cela reste vrai après déconditionnement sur $u$. Si $\lambda=1$, il n'y a simplement pas d'autre couple.

À chaque mise à jour, la liste courante ne peut pas être plus longue que la liste finale de sa case. Q7 dépense un temps au plus proportionnel à un plus cette longueur. La linéarité de l'espérance s'applique même si la même lettre est utilisée à plusieurs positions. En ajoutant la création des $m$ listes, on trouve

$$\boxed{\mathbb{E}[T]=O\!\left(m+n+\frac{(v-1)n}{m}\right).}$$

> [!PIEGE]
> Q10 est un modèle de tirages indépendants ; Q11 porte sur des lettres distinctes. Le raisonnement « nombre moyen d'autres lettres qui entrent en collision » se transpose, mais pas l'hypothèse d'indépendance.

**Pourquoi préciser la loi des accès ?** L'uniformité du seul support, prise littéralement, n'empêche pas de répéter la dernière clé de la plus longue liste après avoir vu les numéros. Voici pourquoi ce biais peut même changer l'ordre de grandeur. Prenons $v=m$, avec $m$ classes de $h$ numéros chacune. Pour $h$ fixé et $m$ grand, la probabilité qu'une classe donnée soit entièrement dans le support uniforme vaut

$$\prod_{k=0}^{h-1}\frac{m-k}{mh-k}\ \longrightarrow\ h^{-h}.$$

Le nombre $Y$ de classes pleines a donc une espérance qui tend vers l'infini. Deux indicatrices de classes pleines ont une covariance négative ou nulle : conditionner par le remplissage de l'une réduit la proportion des numéros encore à sélectionner parmi les numéros restants. Ainsi $\operatorname{Var}(Y)\le\mathbb{E}[Y]$ et $\mathbb{P}(Y=0)\le 1/\mathbb{E}[Y]$. Avec probabilité tendant vers un, il existe donc une liste de longueur $h$. Insérons d'abord les $m$ clés, puis répétons $m$ fois la dernière clé d'une plus longue liste. Q7 en conserve l'ordre : chaque répétition coûte alors de l'ordre de $h$ s'il y a une classe pleine. Comme $h$ peut être choisi arbitrairement grand, une borne uniforme en $O(m)$ pour ces textes de longueur $2m$ ne découle pas du seul tirage du support. Le renommage uniforme utilisé dans le calcul évite précisément cette sélection a posteriori.

### Q12
> [!INDICATION]
> Compter les cases, puis le nombre total de couples, sans multiplier les deux nombres.

#### Solution

L'espace est **$\Theta(m+v)$** : $m$ cases et $v$ couples répartis entre elles. Les cellules temporaires et la pile de Q7 pour une mise à jour ont une taille au plus proportionnelle à la longueur de la liste concernée. Le parcours du texte en Q8 est terminal. Le résultat est un espace **de pointe**, pas le cumul des allocations pendant toute l'exécution.

### Q13
> [!INDICATION]
> Chercher un compromis numérique : un tableau bien plus court que celui d'Unicode, sans longues listes pour les caractères usuels du français.

#### Solution

On peut choisir **$m=256$**. Deux numéros différents de l'intervalle de 0 à 255 n'entrent alors pas en collision ; cet intervalle contient les lettres latines de base et de nombreux caractères accentués utiles en français. Les signes typographiques ou autres caractères hors de cet intervalle ne sont pas perdus : ils peuvent seulement allonger une liste.

Ce choix n'est pas un optimum universel. Même si l'on prend l'expression de Q11 comme critère, équilibrer les deux termes qui dépendent de $m$ conduirait à viser un $m$ de l'ordre de $\sqrt{(v-1)n}$ pour $v>1$. Ni $v$ ni $n$ n'est donné numériquement pour le courriel considéré.

## 1.3 — Avec un tableau creux

Le mot « creux » qualifie ici les **valeurs significatives**, pas la taille des tableaux alloués. Le mécanisme consiste à maintenir une liste compacte des clés présentes avec un indice de retour pour chacune.

### Q14
> [!INDICATION]
> Comparer le nombre de lettres à couvrir au nombre d'emplacements actifs disponibles pour les couvrir.

#### Solution

Soit $B_v$ le préfixe de l'alphabet de longueur $v$ ; c'est l'ensemble vide pour $v=0$. Soit $P$ l'ensemble des lettres présentes. D'après (ii), chaque lettre de $P$ est l'image par $I$ d'au moins un élément de $B_v$. On a donc

$$P\subseteq I(B_v).$$

Or $P$ a exactement $v$ éléments et $I(B_v)$ en a au plus $v$. L'inclusion est une égalité. **Toute case active de $I$ contient une lettre présente.** En particulier, aucune de ces cases ne peut être gaspillée par un doublon.

### Q15
> [!INDICATION]
> Dans le sens direct, partir d'un témoin de (ii) et lui appliquer (iii). Dans le sens réciproque, réutiliser Q14.

#### Solution

Si $\sigma$ est présente, on peut écrire $\sigma=I(\tau)$ avec $\tau\in B_v$. Sur les indices actifs, la condition (iii) donne $A(I(\tau))=\tau$. Donc $A(\sigma)$ appartient à $B_v$, et en repassant par $I$, on retrouve bien $\sigma$.

Réciproquement, si $A(\sigma)\in B_v$, la lettre $I(A(\sigma))$ est présente par Q14. Si c'est précisément $\sigma$, la présence est démontrée. **Les deux tests sont nécessaires** : un indice de retour non significatif pourrait par hasard être dans le préfixe actif, mais y désigner une autre lettre.

### Q16
> [!INDICATION]
> Traduire l'appartenance au préfixe actif en tests sur un entier. Ne lire la case de retour qu'après avoir vérifié l'indice.

#### Solution

```ocaml
let est_present ((v, _, i, a) : creux) (u : unicode) =
  let j = a.(u) in
  0 <= j && j < v && i.(j) = u
```

Les indices des cases actives sont compris entre 0 inclus et `v` exclu. Dans cet intervalle, `i.(j) = u` est la seconde condition de Q15. Cela prouve la correction. Si la première ou la deuxième comparaison échoue, OCaml n'évalue pas le membre suivant de `&&` : même un indice non significatif hors du tableau ne conduit pas à une lecture invalide. Le calcul est une suite finie de lectures et de comparaisons ; il termine aussi lorsque `v = 0`.

### Q17
> [!INDICATION]
> Pour une première occurrence, quel est le premier indice libre du préfixe compact ? Quelles informations faut-il écrire avant d'en augmenter la longueur ?

#### Solution

```ocaml
let incremente_tableaucreux (theta : creux) (u : unicode) : creux =
  let (v, f, i, a) = theta in
  if est_present theta u then begin
    f.(u) <- f.(u) + 1;
    theta
  end else begin
    i.(v) <- u;
    a.(u) <- v;
    f.(u) <- 1;
    (v + 1, f, i, a)
  end
```

Pour une clé présente, `f.(u)` est significative et on ne change pas la valence. Pour une clé absente, il reste nécessairement une place dans le tableau `i`. On inscrit la clé et son indice réciproque, puis on fixe sa fréquence à un. Le quadruplet renvoyé partage les tableaux modifiés avec celui de départ : ce n'est pas une version persistante.

> [!PIEGE]
> Dans le cas absent, ne pas écrire `f.(u) <- f.(u) + 1`. Rien n'impose que l'ancienne valeur d'une fréquence non significative soit zéro.

### Q18
> [!INDICATION]
> Faire circuler le quadruplet courant dans la lecture du texte. Ses tableaux sont mutables, mais son premier champ est un entier.

#### Solution

```ocaml
let cree_tableaucreux (t : texte) : creux =
  let rec lire theta = function
    | [] -> theta
    | u :: s ->
        let suivant = incremente_tableaucreux theta u in
        lire suivant s
  in
  lire (make_creux lambda) t
```

L'accumulateur représente initialement le mot vide. Après chaque lecture, il représente le préfixe lu avec sa nouvelle valence. Il faut reprendre la **valeur renvoyée** par Q17 : même si les trois tableaux restent les mêmes, la valence peut avoir changé.

### Q19
> [!INDICATION]
> Utiliser le coût spécifié de `make_creux`, puis dénombrer les opérations pour une lettre déjà présente et pour une lettre nouvelle.

#### Solution

L'initialisation est en temps constant **par hypothèse**. Aucun des deux cas de Q17 n'effectue de balayage : même la première insertion utilise directement le numéro de la lettre et le premier emplacement libre. Le texte est parcouru une fois. Le temps est **$\Theta(1+n)$**, donc linéaire en la longueur du texte non vide et indépendant de $\lambda$ dans ce modèle.

### Q20
> [!INDICATION]
> Distinguer la longueur du préfixe actif et la capacité physique de chacun des trois tableaux.

#### Solution

Même si $v=0$, la représentation est prévue pour trois tableaux de longueur $\lambda$. Le résultat occupe **$\Theta(\lambda)$ mots**. À part lui, la boucle terminale de Q18 n'utilise qu'un nombre borné de variables vivantes : l'espace auxiliaire est **constant**.

### Q21
> [!INDICATION]
> Passer de « trois tableaux » à un nombre de cases, puis à un nombre d'octets sous une hypothèse explicite sur le mot machine.

#### Solution

Les trois tableaux représentent $3\lambda=3\,342\,336$ cases. Avec $b$ octets par case, le volume hors en-têtes est $3\lambda b$. Pour des entiers stockés dans des mots de 8 octets, cela donne $26\,738\,688$ octets, soit **$25{,}5$ Mio**. Avec des mots de 4 octets, on obtient **$12{,}75$ Mio**.

**C'est réaliste en capacité pour une table** sur un ordinateur ou un téléphone moderne. Ce n'est pas forcément judicieux : la table modulaire traite un petit courriel avec beaucoup moins de mémoire. Par ailleurs, si l'on remplace la primitive abstraite `make_creux` par trois appels à `array_make`, on paie aussi l'initialisation de toutes les cases. Il faut donc séparer faisabilité en mémoire et temps de création garanti par une implémentation réelle.

## Partie 2 — Un encodeur optimal

## 2.1 — Codes et codages

Un nœud contient à la fois une clé Unicode et le mot binaire à rendre pour cette clé. Le chemin dans l'arbre sert à **trouver** le mot binaire ; ce n'est pas ce chemin qui constitue le mot binaire.

### Q22
> [!INDICATION]
> Séparer la recherche d'une seule lettre dans l'arbre et la concaténation des réponses pour la liste de lettres.

#### Solution

```ocaml
let rec cherche u = function
  | Nil -> invalid_arg "lettre absente du code"
  | Noeud (x, b, g, d) ->
      if u = x then b
      else if u < x then cherche u g
      else cherche u d

let rec encodeur (t : texte) (a : code) : bool list =
  match t with
  | [] -> []
  | u :: s -> list_append (cherche u a) (encodeur s a)
```

La propriété d'ordre autorise à éliminer un sous-arbre entier à chaque comparaison. Pour un arbre de code sur l'alphabet annoncé et une lettre valide, le cas `Nil` de la recherche n'est jamais atteint. Le texte vide est codé par la liste vide ; pour un texte non vide, on place les bits de la première lettre **avant** le codage du suffixe.

### Q23
> [!INDICATION]
> Pour une occurrence, dénombrer d'une part les nœuds visités, d'autre part les cellules que `list_append` doit copier. Regrouper ensuite les occurrences égales.

#### Solution

La racine est de profondeur un **en nombre de sommets**. La recherche de $\sigma$ rencontre ainsi exactement $d_\sigma=\operatorname{prof}_A(\sigma)$ nœuds. Pour la concaténation, le premier argument est le code de cette lettre : son coût dépend de $|c(\sigma)|$ et non du nombre de bits déjà produits par l'appel sur le suffixe.

Une lettre $\sigma$ occasionne ces deux coûts $|w|_\sigma$ fois. Les opérations fixes par lettre sont déjà dominées par la recherche, puisque $d_\sigma\ge1$. En incluant le cas vide,

$$T=\Theta\!\left(1+\sum_{\sigma\in\Sigma}|w|_\sigma\bigl(d_\sigma+|c(\sigma)|\bigr)\right).$$

En remplaçant chaque longueur de code par sa borne $L$, il vient

$$\boxed{T=O\!\left(1+nL+\sum_{\sigma\in\Sigma}|w|_\sigma d_\sigma\right).}$$

> [!METHODE]
> Séparer le coût de production de la sortie, lié au nombre de bits, du coût d'accès aux données. À code fixé, seule la deuxième contribution peut être réduite en changeant l'arbre.

## 2.2 — Arbre de code optimal

Il s'agit d'un **arbre binaire de recherche optimal** : toutes les lettres sont des clés et leur ordre est imposé. On ne construit pas un code de Huffman, car les mots de bits, eux, ne sont pas à choisir.

### Q24
> [!INDICATION]
> Comparer la profondeur d'une clé dans le sous-arbre où elle se trouve et sa profondeur dans l'arbre entier. Traiter la racine séparément.

#### Solution

Soit $\rho$ la racine. Elle contribue $f(\rho)$ car sa profondeur vaut un. Une clé du sous-arbre gauche contribue son coût dans ce sous-arbre **plus une fois son poids**, à cause du passage par $\rho$. Il en est de même à droite. Le supplément total, racine comprise, est donc la somme $W(A)$ de tous les poids des clés de l'arbre. Avec la convention $\operatorname{Prof}(\mathrm{Nil})=0$,

$$\boxed{\operatorname{Prof}(A)=\operatorname{Prof}(A_g)+\operatorname{Prof}(A_d)+W(A).}$$

C'est le fait que le dernier terme ne dépend pas du choix de la racine, à ensemble de clés fixé, qui rend la récurrence suivante simple.

### Q25
> [!INDICATION]
> Fixer provisoirement l'indice de la racine. L'ordre des clés laisse-t-il un choix sur les ensembles représentés à sa gauche et à sa droite ?

#### Solution

Écrivons $f_i=f(\sigma_i)$, notons $D_{u,v}$ le coût optimal pour les indices de $u$ à $v$, et $W_{u,v}$ la somme de leurs poids. Pour un intervalle vide, posons $D_{u,v}=0$. Pour un singleton, il n'y a qu'un nœud et **$D_{u,u}=f_u$**.

Si la racine est $r$, le sous-arbre gauche contient exactement $[u,r-1]$ et le droit exactement $[r+1,v]$. Remplacer un sous-arbre par un meilleur sur les mêmes clés laisserait inchangé $W_{u,v}$ et améliorerait l'arbre entier. Réciproquement, deux solutions optimales de ces sous-problèmes se combinent effectivement sous la racine $r$. Il reste à choisir cette racine :

$$\boxed{D_{u,v}=W_{u,v}+\min_{u\le r\le v}\left(D_{u,r-1}+D_{r+1,v}\right).}$$

La convention sur le vide traite les deux racines extrêmes sans leur réserver des formules différentes.

### Q26
> [!INDICATION]
> Il y a beaucoup moins d'intervalles de clés que d'arbres. Ranger les intervalles dans un ordre où les deux fils ont déjà été traités.

> [!INDICATION]
> Une table de coûts ne suffit pas pour rendre l'arbre. Mémoriser aussi une décision qui permette de reconstruire la solution sans recommencer la recherche.

#### Solution

L'algorithme reçoit le tableau de mots de code `c` et le tableau de poids `f`, de même longueur. Il prépare les sommes préfixes, calcule les décisions par longueur d'intervalle croissante, puis construit l'arbre à partir des décisions. Voici une réalisation OCaml, bien que le pseudo-code soit aussi autorisé pour cette question.

```ocaml
let optimal (c : binaire array) (f : int array) : code =
  let l = array_length f in
  let pref = array_make (l + 1) 0 in
  for i = 0 to l - 1 do
    pref.(i + 1) <- pref.(i) + f.(i)
  done;

  let carre () =
    let a = array_make l [||] in
    for i = 0 to l - 1 do
      a.(i) <- array_make l 0
    done;
    a
  in
  let d = carre () and rac = carre () in
  let cout i j = if i > j then 0 else d.(i).(j) in

  for k = 1 to l do
    for i = 0 to l - k do
      let j = i + k - 1 in
      let fils h = cout i (h - 1) + cout (h + 1) j in
      let meilleur = ref i in
      for h = i + 1 to j do
        if fils h <= fils !meilleur then meilleur := h
      done;
      rac.(i).(j) <- !meilleur;
      d.(i).(j) <- pref.(j + 1) - pref.(i) + fils !meilleur
    done
  done;

  let rec arbre i j =
    if i > j then Nil
    else
      let h = rac.(i).(j) in
      Noeud (h, c.(h), arbre i (h - 1), arbre (h + 1) j)
  in
  arbre 0 (l - 1)
```

- `cout` lit un coût antérieur ou traite un intervalle vide **avant** tout accès au tableau.
- Pour l'intervalle `i,j`, `fils h` donne le terme que l'on doit minimiser. La différence de deux sommes préfixes donne le terme commun. Comme les candidats sont parcourus par indices croissants, `<=` conserve le **plus grand** minimiseur, convention utile dès Q27.
- `arbre` n'effectue plus de minimisation. Son résultat utilise les mots de code d'origine, sans les recopier bit à bit.

Il y a $\lambda-k+1$ intervalles de longueur $k$ et $k$ choix de racine pour chacun. Le nombre total de choix examinés est

$$\sum_{k=1}^{\lambda}k(\lambda-k+1)=\frac{\lambda(\lambda+1)(\lambda+2)}{6}.$$

Chaque examen coûte un temps constant. Créer les tables coûte $O(\lambda^2)$ et construire l'arbre $O(\lambda)$. **Le temps total est cubique et la mémoire quadratique.**

## 2.3 — Un arbre de code optimal calculé plus rapidement

L'idée algorithmique est d'écarter des candidats à l'aide d'intervalles voisins. La difficulté mathématique est de garantir que ce filtrage conserve **la même convention de choix** quand plusieurs racines sont optimales.

### Q27
> [!INDICATION]
> Pour calculer une nouvelle case, utiliser les deux intervalles que l'on obtient en retirant une seule extrémité. Pour le coût total, sommer les largeurs des fenêtres sur une diagonale.

#### Solution

Pour un singleton, écrire directement $r_{u,u}=u$. Pour $u<v$, $E(\lambda-2)$ donne

$$r_{u,v-1}\le r_{u,v}\le r_{u+1,v}.$$

Les deux bornes sont déjà en table car leurs intervalles sont plus courts d'une unité. Dans Q26, il suffit de tester les candidats entre ces bornes, **bornes comprises**, et de continuer à garder le plus grand indice en cas d'égalité.

Une fenêtre particulière peut être large : rien ne permet de dire que chaque cellule devient calculable en temps constant. Fixons plutôt la longueur $k\ge2$. Pour l'intervalle qui commence en $u$, le nombre de candidats est

$$1+r_{u+1,u+k-1}-r_{u,u+k-2}.$$

Le terme de racine qui est ajouté pour $u$ est exactement celui qui est soustrait pour $u+1$. D'où

$$\begin{aligned}
N_k
&=\sum_{u=0}^{\lambda-k}\bigl(1+r_{u+1,u+k-1}-r_{u,u+k-2}\bigr)\\
&=\lambda-k+1+r_{\lambda-k+1,\lambda-1}-r_{0,k-2}\\
&<2\lambda.
\end{aligned}$$

Il y a moins de $\lambda$ diagonales non triviales. Les initialisations, les écritures et tous les essais se font donc en **$\Theta(\lambda^2)$** au total, la reconstruction restant linéaire.

> [!METHODE]
> Une borne globale peut être bien meilleure que « nombre de cellules × coût maximal d'une cellule ». Chercher si deux cellules voisines partagent l'une des bornes de leurs boucles.

### Q28
> [!INDICATION]
> Traduire l'existence d'un fils droit en une inégalité entre indices.

#### Solution

Un fils droit, et même tout descendant dans le sous-arbre droit de $\sigma_v$, devrait avoir un indice supérieur à $v$. L'intervalle de clés s'arrête précisément à $v$. **Le sous-arbre droit du maximum est donc vide.** Son sous-arbre gauche, en revanche, peut être non vide.

### Q29
> [!INDICATION]
> L'ajout donne un candidat au bon coût. Pour prouver qu'il n'existe pas mieux, partir d'un arbre arbitraire du problème agrandi et revenir au problème initial.

#### Solution

Le nouveau maximum $\sigma_{v+1}$ peut être ajouté à droite de l'ancien maximum sans violer l'ordre. Les anciennes profondeurs restent inchangées, et sa profondeur à lui est multipliée par zéro : on a un arbre de coût $D_{u,v}$.

Soit maintenant $B$ un arbre quelconque du problème agrandi. Son maximum n'a pas de fils droit ; supprimons-le en faisant remonter son éventuel fils gauche à sa place. Cette opération est licite même si le maximum était à la racine. Elle conserve l'ordre et n'augmente aucune profondeur. Comme les poids sont non négatifs, l'arbre obtenu sur $[u,v]$ coûte au plus $\operatorname{Prof}(B)$. Ce dernier coût est donc au moins $D_{u,v}$. Le candidat construit par ajout atteint ce minimum : **il est optimal**.

> [!PIEGE]
> Dans l'arbre arbitraire $B$, le maximum n'est pas nécessairement une feuille. Effacer aussi son sous-arbre gauche ferait perdre des clés et invaliderait la comparaison.

### Q30
> [!INDICATION]
> Ne faire varier le poids qu'après avoir fixé une forme d'arbre. Représenter le coût de chaque arbre en fonction de ce seul paramètre.

> [!INDICATION]
> Distinguer « tous les arbres optimaux du problème entier » de « tous les sous-problèmes possibles ». Tester la seconde assertion sur trois clés.

#### Solution

Posons $q=v+1$ et $x=f_q$. Pour une forme $T$ fixée, toutes les contributions sauf une sont constantes. Son coût est

$$C_T(x)=b_T+h_Tx,$$

où $h_T$ est la profondeur du maximum. Les formes possibles sont en nombre fini. Leur minimum est continu, affine par morceaux et concave : il suit, pour chaque abscisse, **la plus basse** des droites. En particulier, ses pentes ne peuvent qu'aller en décroissant.

Sur un intervalle ouvert $J$ où le minimum est affine, supposons $T$ optimal en un point intérieur. La différence $C_T-\pi_{u,q}$ est affine sur $J$, positive ou nulle de part et d'autre de ce point, et nulle au point. Elle est donc nulle partout sur $J$. Deux conclusions en résultent :

1. **La pente sur $J$ est $h_T$** pour tout arbre optimal en un point de $J$.
2. **L'ensemble des arbres optimaux sur $[u,q]$ est constant** sur $J$. En particulier, sa plus grande racine optimale est constante.

La conclusion demandée pour *tous* les $r_{u',v'}$ ne s'ensuit pas et est fausse. Considérons trois clés consécutives $a<b<c$ de poids respectifs $1,1,x$. Les meilleurs coûts par racine imposée sont les suivants :

| Racine | Meilleur coût |
|---|---|
| $a$ | $\min(3+3x,4+2x)$ |
| $b$ | $3+2x$ |
| $c$ | $5+x$ |

Pour $0<x<2$, la racine $b$ gagne et la fonction de coût est affine. Sur le sous-problème $[b,c]$, la racine $b$ coûte $1+2x$ et la racine $c$ coûte $2+x$. La première gagne pour $0<x<1$, la seconde pour $1<x<2$. Ce changement est **invisible** dans l'optimum de l'arbre entier : lorsque la racine est $b$, on ne consulte pas le sous-problème $[b,c]$.

**Propriété utilisable pour Q31 et Q32.** Choisissons partout la plus grande racine optimale, puis récursivement les plus grandes racines optimales des fils. L'arbre ainsi choisi, dit canonique, est aussi celui dont le parcours préfixe des indices est lexicographiquement maximal parmi les arbres optimaux : le premier indice comparé est la racine et, celle-ci fixée, les deux fils peuvent être optimisés indépendamment. Comme l'ensemble des arbres optimaux du problème entier est constant sur $J$, **son arbre canonique tout entier est constant**. Pour stabiliser également des suffixes qui n'en sont pas des sous-arbres, on peut découper $J$ aux changements de pente de ces autres problèmes ; ils sont en nombre fini.

### Q31
> [!INDICATION]
> Interpréter la suite d'indices dans un arbre canonique. Quel est le lien entre son dernier rang et la pente trouvée en Q30 ?

#### Solution

Si la racine a pour indice $d_0<q$, le maximum est dans son sous-arbre droit, dont les clés sont précisément celles de $[d_0+1,q]$. La racine canonique de ce sous-arbre est le terme $d_1$. La suite énumère donc le chemin de la racine jusqu'au maximum par fils droits successifs. Elle ne dépend pas du point choisi dans l'intervalle ouvert considéré, par la propriété correcte de Q30.

Les indices augmentent strictement à chaque pas et sont majorés par $q$ ; la suite se termine exactement lorsqu'elle atteint $q$. Pour un dernier terme de rang $m$, le chemin comporte $m+1$ sommets, donc la profondeur de $q$ est $m+1$. À gauche de $\alpha$ la pente est $m^-+1$ ; à droite elle est $m^++1$. Le minimum des droites est concave et $\alpha$ est un **changement** de pente. L'inégalité entre pentes est stricte, donc **$m^->m^+$**. La lettre qui devient plus lourde est alors recherchée à une profondeur strictement moindre.

### Q32
> [!INDICATION]
> Au dernier rang de la suite courte, comparer les deux indices. Examiner le premier rang où l'ordre initial des indices n'est plus strict.

> [!INDICATION]
> On peut greffer un optimum d'un suffixe à la place d'un autre optimum du même suffixe. Faire la comparaison en $\alpha$, où les deux arbres sont optimaux, puis comparer leurs pentes à droite.

#### Solution

Écrivons $T^-$ et $T^+$ pour les arbres canoniques associés à $I^-$ et $I^+$. Leurs droites atteignent toutes deux l'optimum en $\alpha$ par continuité. Pour utiliser aussi des suffixes qui n'apparaissent pas dans $T^+$, choisissons le représentant $x_+\in I^+$ **suffisamment près de $\alpha$**. Tous les sous-problèmes ont un nombre fini de changements de pente. On peut donc éviter tout changement strictement entre $\alpha$ et $x_+$ pour chacun d'eux. Un optimum d'un suffixe à $x_+$ est alors encore optimal en $\alpha$.

**Recherche de la rencontre.** Supposons $d_0^+<d_0^-$. La suite plus atteint $q$ au rang $m^+$, alors que la suite moins n'a pas encore atteint $q$ à ce rang, par Q31. Il existe donc un premier $s\ge1$ tel que $d_s^+\ge d_s^-$. Il faut éliminer le cas où la suite plus passerait de strictement en dessous à strictement au-dessus sans égalité.

Voici l'outil de comparaison pour ce cas. **À la seule valeur $x_+$**, notons $G(p)=r_{p+1,q}$ le prochain indice canonique après $p<q$, et posons $G(q)=q$. Pour $u\le p<q-1$, la seconde inégalité de $E(n)$ appliquée au suffixe commençant en $p+1$ donne

$$r_{p+1,q}\le r_{p+2,q}.$$

Elle s'applique bien car $v-(p+1)\le n$. Avec la convention au maximum, $G$ est donc croissante au sens large. Si l'on part au même rang de deux indices ordonnés et que l'on poursuit les deux chemins avec **ce même** $G$, les indices restent ordonnés et le plus grand atteint $q$ au plus tôt.

Si le dépassement au rang $s$ était strict, prenons les deux indices du rang précédent, $p^+=d_{s-1}^+$ et $p^-=d_{s-1}^-$, avec $p^+<p^-$. Gardons $T^-$ jusqu'à $p^-$ et remplaçons seulement son sous-arbre droit par le sous-arbre canonique sur $[p^-+1,q]$ calculé à $x_+$. Cette greffe a trois propriétés :

- En $\alpha$, elle remplace un optimum du suffixe par un optimum du même suffixe. L'arbre complet reste optimal : le décalage de profondeur dû à la greffe est le même pour le même ensemble de clés.
- Après $p^-$, le nouveau chemin est donné par les itérés de $G$. Dans $T^+$, le chemin après $p^+$ est également donné par ces itérés. Comme $p^->p^+$, le nouvel arbre place $q$ à une profondeur au plus égale à celle de $T^+$.
- Sa droite de coût part donc du même point à l'abscisse $\alpha$ et a une pente au plus égale. À $x_+$, il ne coûte pas plus que $T^+$, donc il est optimal. Mais sa racine, qui n'a pas été remplacée, est $d_0^->d_0^+$.

Le dernier point contredit le choix de la plus grande racine à $x_+$. Il exclut en particulier un dépassement strict. Ainsi **$d_s^+=d_s^-$**, et par définition de $s$ toutes les inégalités précédentes sont strictes dans le sens demandé. L'égalité ne peut avoir lieu au rang $m^+$, où seul le chemin plus est arrivé : **$s<m^+$**.

**Échange à la rencontre.** Prenons maintenant la clé commune au rang $s$. Ses descendants **droits** occupent exactement le même intervalle dans les deux arbres. Échangeons ces deux sous-arbres droits. En $\alpha$, ils ont le même coût optimal sur leur intervalle. Dans l'arbre issu de $T^-$, la clé $q$ se trouve désormais à la même profondeur que dans $T^+$, puisque la greffe a lieu au même rang. Les deux droites ont même valeur en $\alpha$ et même pente : elles coïncident. Cela construit sur $I^+$ un optimum dont la racine est toujours $d_0^-$, strictement plus grande que $d_0^+$. **L'hypothèse de départ est impossible.**

> [!PIEGE]
> $E(n)$ compare des intervalles à poids fixés ; il ne permet pas de comparer directement deux racines prises l'une à gauche de $\alpha$, l'autre à droite. La greffe sert à se ramener à une même valeur du paramètre.

### Q33
> [!INDICATION]
> Mener la récurrence pour toutes les distributions de poids à la fois. Commencer par l'ajout d'une lettre de poids nul.

> [!INDICATION]
> Pour ne perdre aucune égalité au point de changement de pente, comparer les coûts à racines imposées. Quand le poids du maximum varie, quel sous-arbre peut changer la différence de ces coûts ?

#### Solution

**Initialisation.** Pour deux clés consécutives, toute racine est l'une des deux clés. Or celles-ci sont les racines respectives des deux singletons. C'est $E(0)$. Supposons maintenant $E(n)$ vrai pour tous les poids. Fixons $q=v+1$ avec $v-u\le n+1$. Il faut encadrer la plus grande racine optimale sur $[u,q]$ par celles des deux intervalles obtenus en ôtant une extrémité.

**Borne inférieure : on ajoute le maximum.** Faisons varier $x=f_q$ et écrivons $C_i(x)$ pour le meilleur coût si la racine est imposée égale à $i$. La récurrence donne

$$C_i(x)=W_{u,q}(x)+D_{u,i-1}+D_{i+1,q}(x).$$

Pour $i<j$, le terme $W_{u,q}$ disparaît de $C_i-C_j$. Les termes de gauche sont constants. Il suffit donc de comparer les variations des coûts des deux suffixes droits. À poids fixés, sur les suffixes propres, $E(n)$ donne la croissance de l'application $p\mapsto r_{p+1,q}$ prolongée par $q\mapsto q$, comme en Q32. Partant de $i$, on ne peut atteindre $q$ en moins de pas qu'en partant de $j$. Le nombre de pas est précisément la profondeur de $q$ **dans le suffixe**, comptée nulle si le suffixe est vide.

Découpons l'axe des $x$ en morceaux d'affinité communs aux coûts de ces suffixes. D'après Q30, la pente pour le suffixe le plus long est au moins celle pour le plus court. Donc **$C_i-C_j$ est croissante au sens large** pour $i<j$ : elle l'est sur chaque morceau, et elle est continue aux raccords. C'est une manière de contrôler aussi les éventuelles égalités à un point isolé, en complément de Q32.

Soit $b=r_{u,v}$. À $x=0$, ajouter le maximum à l'ancien optimum de racine $b$ conserve l'optimalité par Q29. Pour tout $i<b$, on a donc $C_i(0)\ge C_b(0)$. La croissance établie implique

$$C_i(x)\ge C_b(x)\qquad(x\ge0,\ i<b).$$

Si une racine $i<b$ minimise le coût, la racine $b$ fait aussi bien. Le **plus grand** minimiseur ne peut donc pas être strictement inférieur à $b$. C'est la première inégalité.

**Borne supérieure : on ajoute le minimum.** Cette fois fixons tous les poids sauf $y=f_u$. Pour deux racines $b<j$, dans la différence $C_j(y)-C_b(y)$, les variations viennent des deux préfixes gauches. Le préfixe de $j$ est le plus long. Pour voir que la profondeur de $u$ y est au moins celle du préfixe de $b$, on suit les fils gauches : l'application « prochain indice » est $p\mapsto r_{u,p-1}$, prolongée par $u\mapsto u$. Elle est croissante par la **première** inégalité de $E(n)$ pour les préfixes propres successifs. En partant du plus grand indice, on ne peut donc pas atteindre le minimum plus tôt. Comme pour les suffixes, la comparaison des pentes et la continuité montrent que **$C_j-C_b$ est croissante au sens large en $y$**.

Prenons maintenant $b=r_{u+1,q}$. Pour $y=0$, il existe un optimum sur $[u,q]$ de racine $b$ : ajouter le minimum comme feuille gauche, comme en Q29 en inversant droite et gauche. Mieux, **aucune racine $j>b$ n'est optimale à $y=0$**. Sinon, en supprimant le minimum de cet optimum et en faisant remonter son éventuel fils droit, on ne changerait pas la racine $j$ et on obtiendrait un optimum sur $[u+1,q]$ de racine plus grande que $b$. Ainsi, pour $j>b$, la différence $C_j(0)-C_b(0)$ est strictement positive. Elle le reste pour tout $y\ge0$. La plus grande racine optimale sur $[u,q]$ ne peut donc pas dépasser $b$.

On a démontré $E(n+1)$. La preuve s'applique aussi à $u=0$ : elle ne fait intervenir aucune clé située à gauche de l'intervalle initial. Par récurrence,

$$\boxed{r_{u,v}\le r_{u,v+1}\le r_{u+1,v+1}\qquad(0\le u\le v\le\lambda-2).}$$

> [!METHODE]
> Pour comparer des optima avec départage des ex æquo, travailler avec les coûts de chaque décision imposée. Une inégalité large suffit pour garantir l'existence d'une décision au moins aussi grande ; pour exclure toutes les décisions trop grandes, repérer où l'on dispose d'une inégalité stricte.

## Bilan

Trois réflexes résument la première partie : annoncer les paramètres pertinents avant une complexité, distinguer taille finale et espace de pointe, et expliciter ce qui est aléatoire avant un calcul de coût moyen. Le test d'aller-retour du tableau creux est particulièrement réutilisable : il rend fiable une recherche sans exiger que toutes les cases inutilisées aient été initialisées à une sentinelle.

Pour la seconde partie, savoir refaire en priorité la chaîne **coût par accès → somme pondérée → choix de racine → table des intervalles → reconstruction**. L'amélioration de Q27 repose sur un télescopage, pas sur une borne uniforme pour chaque recherche de racine. Enfin, Q30 à Q33 illustrent une précaution générale : la stabilité d'un optimum global ne donne des informations que sur les sous-problèmes qu'il utilise réellement. Pour comparer d'autres sous-problèmes, il faut revenir à leurs coûts propres.
