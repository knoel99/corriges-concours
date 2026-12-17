# Centrale-Supélec MP — Informatique 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cette épreuve d’option informatique (4 heures, calculatrice autorisée) pose une question de conception : **dans quel ordre visiter une famille d’objets ?** Si l’on veut calculer le rang d’un objet, l’ordre lexicographique est commode. Si l’on veut mettre à jour une grandeur à chaque visite, il vaut mieux que deux objets successifs se ressemblent.

- **Partie I, Q1–Q13.** On construit deux parcours des mots binaires. La réflexion qui définit le second, celui de Gray, donne à la fois une récurrence sur les listes, une formule sur les bits et un circuit logique.
- **Partie II, Q14–Q29.** On énumère des sous-ensembles à nombre d’éléments fixé. Leur rang mène à une écriture des entiers en coefficients binomiaux. En fin d’épreuve, le code de Gray permet de modifier une sélection d’objets sans recommencer les sommes de masses et de valeurs.

**Organisation possible.** Consacrer environ 1 h 20 à la partie I et 1 h 15 à l’ordre lexicographique et aux preuves de décomposition. Il reste alors 1 h 25 pour le sac à dos, le parcours à poids fixé et la relecture. Les circuits de Q11–Q13 et les boucles de Q14 sont accessibles même si une preuve précédente manque. Garder du temps pour Q27 : connaître les deux extrémités de chaque bloc est la clé de cette question.

En Caml, distinguer une donnée immuable d’une cellule modifiable. En mathématiques, distinguer **la valeur d’un mot** de **son rang dans une énumération**. Ces deux distinctions interviennent dès le début et servent jusqu’à la dernière question.

## Partie I — Code binaire de Gray

Le mot est écrit poids fort à gauche. L’ordre lexicographique est alors celui des valeurs binaires croissantes ; ce ne sera plus vrai pour les valeurs lues sur les mots du code de Gray.

### I.A — Ordre lexicographique

### Q1
> [!INDICATION]
> Poser l’addition de 1 sur l’exemple du sujet. À quel moment faut-il modifier un bit situé à gauche ?

> [!INDICATION]
> Donner un sens au booléen renvoyé par l’appel sur le suffixe. Choisir ensuite une représentation dans laquelle chaque position peut effectivement être écrite.

#### Solution

Avec des entiers dans une `int list`, la modification en place demandée est impossible : `::` construit un maillon immuable. En revanche, on peut conserver la **même liste** et modifier le contenu d’une référence à chaque position. On utilise donc le type `int ref list`, sans partager les références de deux positions différentes.

```ocaml
let rec suivant (t : int ref list) : bool =
  match t with
  | [] -> false
  | b :: s ->
      if suivant s then true
      else if !b = 0 then (b := 1; true)
      else (b := 0; false)
```

Le contrat récursif est le suivant : sur un suffixe non maximal, la fonction produit son successeur et renvoie `true`. Sur un suffixe maximal, elle le remet à zéro et renvoie `false`. Pour le suffixe vide, il n’y a rien à modifier et la retenue doit passer à gauche : c’est le cas `[]`.

Au retour de l’appel sur `s`, un succès ne demande aucune écriture en `b`. Un échec demande d’y ajouter la retenue. Dans l’exemple $0100111$, les trois 1 terminaux sont ainsi remis à zéro, le 0 qui les précède passe à 1 et le préfixe $010$ est conservé. On obtient bien $0101000$.

> [!METHODE]
> Renforcer le contrat dans le cas d’échec peut simplifier la récursion. Le sujet n’impose pas l’état final en cas de débordement ; choisir « tous les bits à zéro » permet au niveau supérieur de traiter la retenue sans reparcourir le suffixe.

### Q2
> [!INDICATION]
> Séparer l’affichage d’un état de la décision de passer au suivant. Vérifier à la main les deux affichages pour $n=1$.

#### Solution

La fonction d’affichage reçoit des entiers ordinaires, celle d’incrémentation des références. Une lecture de toutes les références donne l’instantané à afficher.

```ocaml
let affiche_nuplet (t : int list) : unit =
  print_endline ("[" ^ String.concat "; " (List.map string_of_int t) ^ "]")

let affiche_tous (n : int) : unit =
  let frais (_ : int) : int ref = ref 0 in
  let lire (b : int ref) : int = !b in
  let t = List.init n frais in
  let ecrire () : unit = affiche_nuplet (List.map lire t) in
  ecrire ();
  while suivant t do ecrire () done
```

Le mot nul n’est le successeur d’aucun mot dans cet ordre non cyclique : il faut l’afficher avant la boucle. Ensuite chaque succès de `suivant` donne exactement un nouveau mot à afficher. L’appel sur le mot maximal échoue ; sa remise à zéro n’entraîne pas de second affichage du mot nul.

> [!PIEGE]
> Il ne faut pas créer une unique référence `ref 0` et la répéter $n$ fois. Écrire dans une position modifierait alors toutes les autres. Ici `frais` est appelée séparément pour chaque indice.

### I.B — Construction réfléchie

### Q3
> [!INDICATION]
> Identifier les deux niveaux de listes : sur lequel porte la récursion et sur lequel faut-il ajouter un élément ?

#### Solution

La tête de la liste extérieure est un mot entier `t`. On lui adjoint `a`, puis on place le nouveau mot en tête du résultat obtenu sur les mots restants.

```ocaml
(* ajout : 'a -> 'a list list -> 'a list list *)
let rec ajout a = function
  | [] -> []
  | t :: s -> (a :: t) :: ajout a s
```

Les deux `::` n’ont pas le même rôle : le premier allonge un mot, le second construit une liste de mots. La fonction n’examine pas la valeur de `a` ; son type est donc polymorphe et comprend le cas des entiers demandé.

### Q4
> [!INDICATION]
> Écrire les deux blocs de la liste montante. Pour la liste descendante, imaginer qu’on lit toute la page de bas en haut, et pas seulement les mots du second bloc.

#### Solution

Dans le sens montant, le bloc de préfixe 0 contient les suffixes dans le sens montant, puis celui de préfixe 1 les contient dans le sens descendant. En sens inverse, on rencontre le préfixe 1 en premier, avec des suffixes redevenus montants. Ensuite vient le préfixe 0, avec les suffixes descendants.

```ocaml
let rec monte (n : int) : int list list =
  if n = 1 then [[0]; [1]]
  else ajout 0 (monte (n - 1)) @ ajout 1 (descend (n - 1))
and descend (n : int) : int list list =
  if n = 1 then [[1]; [0]]
  else ajout 1 (monte (n - 1)) @ ajout 0 (descend (n - 1))
```

Les cas de base sont bien inverses l’un de l’autre. Si la propriété est acquise pour $n-1$, la description des deux blocs montre que `descend n` est le renversement de `monte n`. En particulier, pour $n=2$, on lit $00,01,11,10$ dans le sens montant et $10,11,01,00$ dans l’autre.

### Q5
> [!INDICATION]
> Dessiner l’arbre des appels pour $n=3$. Bien distinguer un appel en cours de ses deux enfants.

#### Solution

Un nœud de paramètre 1 ne crée pas d’enfant, mais compte comme un appel. Tout nœud de paramètre supérieur crée deux enfants de paramètre diminué d’une unité. On peut donc compter par étages : 1 appel à la racine, 2 à l’étage suivant, jusqu’à $2^{n-1}$ feuilles.

$$\boxed{T(n)=\sum_{i=0}^{n-1}2^i=2^n-1}$$

C’est un nombre total d’appels en $\Theta(2^n)$. Hors racine, les appels vont par paires, un à chaque fonction. Si la racine est `monte`, le total se répartit en $2^{n-1}$ appels à `monte` et $2^{n-1}-1$ appels à `descend`. Si l’on ne compte que les appels déclenchés par la racine, directement ou indirectement, il faut ôter la racine, soit $2^n-2$ appels en tout.

### Q6
> [!INDICATION]
> Les deux enfants d’un nœud produisent-ils réellement deux informations différentes ? Penser à conserver le résultat dans un `let`.

#### Solution

Une seule des deux listes de suffixes suffit, puisque l’autre en est le renversement :

```ocaml
let rec monte_partage (n : int) : int list list =
  if n = 1 then [[0]; [1]]
  else
    let l = monte_partage (n - 1) in
    ajout 0 l @ ajout 1 (List.rev l)
```

Le `let` assure que `monte_partage (n - 1)` n’est évalué qu’une fois. Pour obtenir la liste descendante finale, on peut de même renverser le résultat. L’arbre d’appels à la fonction génératrice est devenu une chaîne de longueur $n$ : **le nombre d’appels est linéaire**.

> [!PIEGE]
> Ce n’est pas un algorithme d’affichage en temps linéaire. Même sans aucun calcul redondant, il y a $2^n$ mots à rendre, et afficher intégralement chaque mot demande d’en lire les $n$ bits. La question porte sur un compteur précis.

### I.C — Numéro et valeur d’un mot de Gray

### Q7
> [!INDICATION]
> Enlever le préfixe du mot d’indice $2^n+r$. Où se trouve le suffixe dans une liste de longueur $2^n$ que l’on lit en sens contraire ?

#### Solution

La largeur $n+1$ suffit pour représenter l’indice donné. Choisir plus large ne changerait pas $g(k)$ : la première moitié d’une liste de Gray reproduit la liste précédente avec un 0 en tête.

L’indice $2^n+r$ est à la position $r$, comptée depuis 0, dans la seconde moitié. Son préfixe vaut 1, de valeur $2^n$. Le dernier suffixe de l’ancienne liste est utilisé en premier, l’avant-dernier en deuxième, etc. Le suffixe voulu a donc pour indice $2^n-1-r$ dans l’ancienne liste. En ajoutant sa valeur à celle du préfixe :

$$\boxed{g(2^n+r)=2^n+g(2^n-1-r)}$$

Au bord $r=0$, on retrouve que les deux mots de part et d’autre de la jonction ont le même suffixe. Pour $n=0$, la formule est simplement la relation entre $g(1)=1$ et $g(0)=0$.

### Q8
> [!INDICATION]
> Écrire $2^n-1$ avec exactement $n$ bits, puis lui soustraire $r$. Qu’arrive-t-il à chaque bit ?

> [!INDICATION]
> Dans une récurrence sur la largeur, traiter séparément le premier bit du suffixe : il n’a pas le même voisin supérieur avant et après le préfixage.

#### Solution

On prouve la formule pour tous les mots d’une largeur donnée, même s’ils commencent par 0. Cette précaution permet d’appliquer l’hypothèse de récurrence à un suffixe dont on ignore le poids fort. Sur un bit, le code de Gray rend le bit lui-même, c’est donc bien son XOR avec le 0 placé au-dessus.

Passons de $n$ à $n+1$ bits d’indice $b_n\cdots b_0$.

- **Si $b_n=0$**, on recopie le mot de Gray du suffixe avec un 0 en tête. Le bit ajouté est correct ; pour le suffixe, c’est exactement l’hypothèse de récurrence, avec un voisin supérieur nul.
- **Si $b_n=1$**, on ajoute un 1 en tête. D’après Q7, on code dans le suffixe l’indice $2^n-1-r$. Puisque $2^n-1$ s’écrit avec $n$ chiffres tous égaux à 1, la soustraction remplace chacun des $n$ bits de $r$ par son complément. Le premier bit codé de ce suffixe vaut donc $\bar b_{n-1}$, c’est-à-dire $b_{n-1}\oplus b_n$. Plus bas, les XOR portent sur deux bits tous deux complémentés. Or deux bits complémentés diffèrent exactement quand les bits initiaux diffèrent : leur XOR n’a pas changé.

En tête, le bit de Gray est toujours $b_n$. Poser $b_{n+1}=0$ permet donc de couvrir aussi ce bit :

$$\boxed{a_j=b_j\oplus b_{j+1}\qquad(0\le j\le n)}$$

> [!METHODE]
> Quand une définition procède par réflexion, traduire d’abord la réflexion en une opération sur les **indices**. Ici la soustraction à un mot de 1 devient un complément, qui disparaît ensuite dans les XOR intérieurs.

### Q9
> [!INDICATION]
> Quel entier écrit en binaire présente, à la position $j$, l’ancien bit de position $j+1$ ?

#### Solution

Le quotient entier de $k$ par 2 s’obtient en décalant les bits d’un cran vers la droite. Le XOR de cet entier et de $k$ réalise donc tous les XOR de Q8 à la fois :

$$\boxed{g(k)=k\oplus\lfloor k/2\rfloor}$$

Par exemple, $7$ s’écrit $111$, son quotient par 2 s’écrit $011$ sur trois bits, et leur XOR donne $100$. C’est bien le dernier mot de la liste à trois bits. Pour 0, les deux opérandes sont nuls.

### Q10
> [!INDICATION]
> Le XOR par un bit fixé s’annule quand on le fait deux fois. À quelle extrémité du mot connaît-on déjà une condition initiale ?

#### Solution

**Rappel de cours.** Le XOR est associatif et vérifie $x\oplus x=0$ et $x\oplus0=x$. Connaissant $b_{j+1}$, on peut donc résoudre l’équation de Q8 en $b_j$ :

$$b_j=a_j\oplus b_{j+1}$$

On part de $b_{n+1}=0$. Le premier bit calculé est $b_n=a_n$ ; le suivant incorpore en plus $a_{n-1}$. En poursuivant vers la droite, on obtient :

$$\boxed{b_j=\bigoplus_{i=j}^{n}a_i}$$

Pour tout mot de sortie, cette procédure **construit** un antécédent, ce qui donne la surjectivité à largeur fixée. À chaque étape, le bit est **imposé**, ce qui donne l’injectivité. Enfin des zéros initiaux supplémentaires donnent uniquement des zéros initiaux supplémentaires au décodage. L’existence et l’unicité portent donc sur les entiers eux-mêmes, et pas seulement sur les mots d’une longueur donnée.

### I.D — Circuits logiques

### Q11
> [!INDICATION]
> Écrire la formule de Q8 pour chacun des trois fils de sortie et simplifier celle du poids fort.

#### Solution

Sur le dessin, `[ XOR ]` est une porte à deux entrées. Un couple à gauche désigne les deux fils qui y arrivent ; répéter un nom de fil signifie que le signal est distribué à plusieurs destinations.

```text
 b2       ─────────────────→ a2
(b2, b1)  ──→ [ XOR ] ─────→ a1
(b1, b0)  ──→ [ XOR ] ─────→ a0
```

Le voisin au-dessus de $b_2$ est nul : aucun calcul n’est nécessaire sur cette ligne. Les deux autres sorties sont disponibles après **un seul étage de portes**, bien qu’il y ait deux portes.

### Q12
> [!INDICATION]
> Au lieu de recalculer chaque somme XOR depuis le poids fort, chercher une sortie que l’on peut réutiliser comme entrée.

#### Solution

On commence encore par une liaison directe. Dès que $b_1$ est connu, il contient déjà la contribution de $a_2$ et de $a_1$. Il suffit de le combiner avec $a_0$ :

```text
 a2       ─────────────────→ b2
(b2, a1)  ──→ [ XOR ] ─────→ b1
(b1, a0)  ──→ [ XOR ] ─────→ b0
```

Il y a toujours deux portes, mais le signal sortant de la première alimente la seconde. Ainsi les deux circuits n’ont pas la même profondeur.

### Q13
> [!INDICATION]
> Pour justifier un minimum, une construction ne suffit pas : se demander combien de sorties distinctes ne peuvent pas être obtenues par de simples fils.

#### Solution

Pour coder, on relie directement le bit de rang $n-1$ à la sortie de même rang. Pour chaque autre rang $j$, on installe une porte qui reçoit $b_{j+1}$ et $b_j$ et envoie le XOR sur $a_j$. Toutes ces portes peuvent travailler en parallèle.

Pour décoder, on relie directement $a_{n-1}$ à $b_{n-1}$. On installe ensuite une porte d’entrées $b_{j+1}$ et $a_j$, de sortie $b_j$, pour $j$ allant de $n-2$ à 0. C’est la cascade de Q12 étendue à tout le mot.

**Dans chaque sens, le nombre de portes est $n-1$, et il est minimal.** En effet, les sorties autres que celle du poids fort sont des fonctions dépendant d’au moins deux variables : aucune ne peut être un fil d’entrée. Ces fonctions sont deux à deux distinctes, puisqu’elles ne font pas intervenir les mêmes ensembles de bits. Il leur faut donc au moins $n-1$ sorties de portes distinctes.

## Partie II — Énumération des combinaisons

Dans l’ordre lexicographique, toutes les combinaisons qui ont un préfixe donné sont consécutives. Cette observation explique à la fois comment écrire un successeur et comment compter les mots que l’on saute. Pour le sac à dos, on changera d’ordre plutôt que de changer l’ensemble parcouru.

### II.A — Combinaisons de trois éléments

### Q14
> [!INDICATION]
> Fixer le premier élément, puis le deuxième. Quels choix doit-on interdire pour laisser assez de places aux éléments suivants ?

#### Solution

On parcourt exactement les triplets qui vérifient $0\le i<j<k<n$. Pour le premier élément, il faut réserver deux places ; pour le second, il en faut encore une.

```ocaml
let comb3 (n : int) : unit =
  for i = 0 to n - 3 do
    for j = i + 1 to n - 2 do
      for k = j + 1 to n - 1 do
        affiche_nuplet [i; j; k]
      done
    done
  done
```

L’indice `k` varie le plus vite. Tant que `i` et `j` restent fixés, tous les triplets correspondants sont émis avant que `j` augmente, ce qui donne l’ordre demandé. Pour $n=3$, les trois boucles n’ont chacune qu’une itération ; pour $n<3$, l’extérieure est vide.

### II.B — Ordre lexicographique et rang

### Q15
> [!INDICATION]
> Pour une position fixée, compter combien de places doivent rester de chaque côté.

#### Solution

L’élément en position $i$ a $i$ prédécesseurs distincts, donc ne peut être inférieur à $i$. Après lui, on doit encore placer $p-1-i$ éléments sans dépasser $n-1$. Sa valeur maximale est donc $n-p+i$.

Atteindre partout la borne inférieure donne la **première** combinaison $(0,1,\ldots,p-1)$. Atteindre partout la borne supérieure donne la **dernière** $(n-p,n-p+1,\ldots,n-1)$. Si $p=n$, les deux extrêmes coïncident, conformément au fait que l’ensemble tout entier est l’unique choix.

### Q16
> [!INDICATION]
> Pour obtenir le successeur immédiat, chercher à conserver le plus long préfixe possible. Examiner pour cela le tableau à partir de sa fin.

> [!INDICATION]
> Une fois une coordonnée augmentée, le suffixe peut avoir besoin d’être diminué. Lui donner les plus petites valeurs légales.

#### Solution

Une position $j$ est saturée si $c_j=n-p+j$. Le plus grand indice non saturé existe puisque la combinaison donnée n’est pas la dernière. Toute la partie à sa droite est saturée : la changer seule ne pourrait pas donner de combinaison plus grande. En revanche, on peut ajouter 1 à $c_j$ et remplir les positions restantes par des entiers consécutifs. Le dernier de ces entiers sera au plus $n-1$, précisément parce que $c_j$ n’était pas saturé.

```ocaml
let comb_suivante (n : int) (c : int array) : unit =
  let p = Array.length c in
  let j = ref (p - 1) in
  while !j >= 0 && c.(!j) = n - p + !j do decr j done;
  if !j < 0 then invalid_arg "comb_suivante";
  c.(!j) <- c.(!j) + 1;
  for i = !j + 1 to p - 1 do
    c.(i) <- c.(i - 1) + 1
  done
```

Le préfixe conservé est le plus long possible, l’augmentation est la plus petite possible, et le suffixe reconstruit est minimal : c’est bien le successeur immédiat. Par exemple, pour $n=6$, le successeur de $(0,3,5)$ est $(0,4,5)$, puis celui-ci a pour successeur $(1,2,3)$.

> [!PIEGE]
> L’indication imprimée dit « plus petit indice ». Avec les coordonnées dans l’ordre du sujet et une sentinelle $c_p=n$, c’est le **dernier** écart disponible qui convient. Dans $(0,2,4)$ pour $n=6$, il y a déjà un écart après 0 ; pourtant le successeur est $(0,2,5)$.

### Q17
> [!INDICATION]
> Chercher un test de fin qui n’exige pas de construire un second tableau contenant la dernière combinaison.

#### Solution

La première coordonnée atteint sa valeur maximale $n-p$ seulement dans la dernière combinaison : à sa droite, il reste alors exactement $p-1$ valeurs entières utilisables. On peut donc afficher le tableau avant chaque décision d’avancer.

```ocaml
let enumere (n : int) (p : int) : unit =
  let identite (i : int) : int = i in
  let c = Array.init p identite in
  affiche_nuplet (Array.to_list c);
  while p > 0 && c.(0) < n - p do
    comb_suivante n c;
    affiche_nuplet (Array.to_list c)
  done
```

La première combinaison est créée par `Array.init`. L’affichage suivant ne survient qu’après un appel autorisé à `comb_suivante`. On traite donc exactement une fois chaque combinaison, dernière comprise. La condition `p > 0` étend sans difficulté le programme à l’unique combinaison vide : `&&` n’évalue pas son membre droit lorsque le membre gauche est faux.

### Q18
> [!INDICATION]
> Classer les combinaisons à compter d’après la première coordonnée où elles diffèrent de celle du sujet.

> [!INDICATION]
> Pour simplifier le résultat, essayer de compter celles qui viennent **après**. Peut-on choisir d’un seul coup tous leurs éléments à partir de la première différence ?

#### Solution

Le nombre demandé est le rang **à partir de 0**. Pour le calculer directement, fixons la première position différente $i$. Les positions antérieures sont imposées. Si la nouvelle valeur est $t<c_i$, elle doit aussi être strictement supérieure à $c_{i-1}$, où l’on pose $c_{-1}=-1$. Après $t$, il reste $n-1-t$ valeurs utilisables, parmi lesquelles il faut en choisir $p-1-i$. Les classes ainsi définies ne se recouvrent pas :

$$R(c)=\sum_{i=0}^{p-1}\ \sum_{t=c_{i-1}+1}^{c_i-1}\binom{n-1-t}{p-1-i}$$

Pour une combinaison **postérieure**, il est inutile de préciser $t$. À partir de la première différence, choisir le suffixe revient exactement à choisir $p-i$ éléments tous strictement supérieurs à $c_i$. Les ranger par ordre croissant détermine le suffixe sans autre choix. Il y a $n-1-c_i$ éléments disponibles. En retirant de l’effectif total ces combinaisons et la combinaison $c$ elle-même :

$$\boxed{R(c)=\binom np-1-\sum_{i=0}^{p-1}\binom{n-1-c_i}{p-i}}$$

On prend $\binom uv=0$ lorsque $0\le u<v$. Pour la dernière combinaison, aucun suffixe ne dispose d’assez de places pour dépasser le suffixe actuel ; la somme est donc nulle et le rang vaut bien $\binom np-1$.

> [!METHODE]
> Compter par première différence évite les doubles comptes. Choisir entre « avant » et « après » peut faire disparaître toute une sommation, même si la question ne demande que le nombre d’objets antérieurs.

### Q19
> [!INDICATION]
> Faire varier la taille de l’ensemble de départ, sans changer le degré demandé. Interpréter $N$ comme l’effectif d’une fin de liste.

#### Solution

Fixons $p\ge1$. Le nombre $\binom np$ de combinaisons tend vers l’infini avec $n$ : pour le voir, il suffit de fixer les $p-1$ premiers éléments à leurs valeurs minimales et de faire varier le dernier. On peut donc choisir $n$ tel que la liste contienne **strictement plus** de $N$ éléments. Elle contient alors une combinaison avec exactement $N$ successeurs au sens large de « combinaisons situées après elle » : c’est la combinaison de rang $\binom np-1-N$.

La somme finale de Q18 compte précisément ces combinaisons postérieures. Changeons l’indice de sommation en posant $k=p-i$. L’indice inférieur du binomial devient $k$, et son indice supérieur devient $n_k=n-1-c_{p-k}$. Lorsque $k$ augmente, $c_{p-k}$ diminue strictement, donc $n_k$ augmente strictement. En outre $n_1\ge0$ car aucun élément n’excède $n-1$. Ainsi :

$$\boxed{N=\sum_{k=1}^{p}\binom{n_k}{k},\qquad 0\le n_1<\cdots<n_p}$$

Cette construction ne suppose pas que chaque terme soit positif. Pour $N=0$, la dernière combinaison donne $n_k=k-1$ à toutes les positions.

### Q20
> [!INDICATION]
> Utiliser la symétrie du coefficient binomial pour rendre constant l’un de ses indices. Chercher ensuite deux termes consécutifs dont la différence est le terme à sommer.

#### Solution

**Rappel de cours.** La formule de Pascal exprime $\binom{u}{v-1}$ comme la différence $\binom{u+1}{v}-\binom{u}{v}$. Ici l’écart entre l’indice supérieur $m-k$ et l’indice inférieur $p-k$ est constant et vaut $m-p$.

Par symétrie, on peut donc remplacer l’indice inférieur par $m-p$. En notant $d=m-p+1$, Pascal donne :

$$\binom{m-k}{p-k}=\binom{m-k+1}{d}-\binom{m-k}{d}$$

Dans la somme, le terme négatif correspondant à $k$ est l’opposé du terme positif correspondant à $k+1$. Pour $p\ge1$, le premier terme positif est $\binom{m+1}{d}$ et le dernier terme négatif est $-\binom{d}{d}=-1$. Une dernière symétrie donne :

$$\boxed{\sum_{k=0}^{p-1}\binom{m-k}{p-k}=\binom{m+1}{p}-1}$$

Si $p=0$, il n’y a aucun terme à sommer et le membre de droite est également nul.

### Q21
> [!INDICATION]
> Supposer connu le plus grand indice supérieur $n_p$. Quelle est la plus grande somme que l’on puisse obtenir avec cette contrainte ?

> [!INDICATION]
> Comparer ce maximum avec le seul dernier terme que donnerait l’indice supérieur suivant.

#### Solution

Écrivons $m=n_p$. Comme il y a $p$ indices supérieurs distincts dans $\{0,\ldots,m\}$, on a $m\ge p-1$. Pour maximiser la somme à $m$ fixé, les autres indices doivent être pris aussi grands que possible : en position $i$, la borne est $m-p+i$. Les binomiaux sont croissants au sens large en leur indice supérieur. Pour $m\ge p$, la somme est donc au plus la somme de Q20, lue avec $i=p-k$. Elle est au moins égale au dernier terme, tous les autres étant positifs ou nuls. On obtient l’encadrement :

$$\boxed{\binom mp\le N<\binom{m+1}{p}}$$

Le cas $m=p-1$ donne nécessairement les indices $0,1,\ldots,p-1$ et $N=0$, ce qui vérifie encore l’encadrement.

Pourquoi cet encadrement donne-t-il l’unicité ? Pour $m\ge p-1$, la différence entre deux bornes inférieures successives est $\binom{m}{p-1}>0$. Les intervalles possibles pour $N$ sont donc disjoints. **La valeur de $N$ détermine $m$** : c’est le plus grand $m\ge p-1$ dont le binomial $\binom mp$ ne dépasse pas $N$. Une fois ce terme retiré, deux décompositions éventuelles donneraient deux décompositions du même reste au degré $p-1$. En répétant l’argument jusqu’au degré 1, on obtient les mêmes indices partout.

> [!PIEGE]
> L’unicité porte sur un **degré fixé**. Il faut aussi savoir traiter un reste nul avant d’être arrivé au dernier indice : les indices restants sont alors les plus petits autorisés, et non des indices arbitraires.

### II.C — Sac à dos à cardinal imposé

### Q22
> [!INDICATION]
> Dans Q17, remplacer l’action « afficher » par une action qui examine une solution candidate. Que faut-il mémoriser pour pouvoir rendre les indices à la fin ?

#### Solution

On réutilise le parcours de Q17 sans changer son ordre. Pour chaque tableau $c$, on additionne les masses $m_{c_i}$ et les valeurs $v_{c_i}$. Si la masse est strictement inférieure à $M$, on compare la valeur à la meilleure valeur admissible déjà rencontrée. En l’absence de choix mémorisé, la première combinaison admissible devient le meilleur choix ; ensuite on ne remplace ce choix que pour une amélioration stricte.

Après l’examen d’un préfixe de la liste, le meilleur choix mémorisé est donc un optimum **sur ce préfixe**. À la fin, toutes les possibilités de cardinal $p$ ont été testées : l’optimum est global. Si rien n’a été mémorisé, le problème n’a pas de solution admissible. On a suivi la contrainte « inférieure à $M$ » ; pour une capacité autorisant l’égalité, seul le test change.

> [!PIEGE]
> `comb_suivante` modifie son tableau. Mémoriser ce même tableau comme meilleure solution ferait évoluer aussi la prétendue meilleure solution aux itérations suivantes. Il faut en faire une copie, par exemple avec `Array.copy`, ou conserver une liste immuable des indices.

### Q23
> [!INDICATION]
> Commencer par le cas d’une combinaison de taille 1. Distinguer le nombre de termes du nombre d’additions qui les relient.

#### Solution

Pour former une somme de $p$ masses, on prend la première masse, puis on ajoute chacune des $p-1$ suivantes. Le calcul de valeur a le même coût. Comme chaque combinaison apparaît une fois, le calcul systématique des deux sommes coûte :

$$\boxed{2(p-1)\binom np\ \text{additions de masses ou de valeurs}}$$

Cela donne bien zéro pour $p=1$. Un programme qui initialise les accumulateurs à zéro peut exécuter une addition supplémentaire avec zéro par somme, mais elle n’est pas nécessaire pour sommer les données. Autre variante : si l’on diffère le calcul de valeur jusqu’au succès du test de masse, le premier total est calculé $\binom np$ fois et le second seulement $A$ fois, où $A$ désigne le nombre de choix admissibles. Le coût est alors $(p-1)(\binom np+A)$.

### II.D — Ordre de Gray à poids fixé

### Q24
> [!INDICATION]
> Quelle question à réponse oui ou non peut-on poser pour chacun des $n$ objets ?

#### Solution

Pour chaque objet $i$, on mémorise sa présence dans un bit $a_i$. On pose $a_i=1$ si $i$ est choisi et $a_i=0$ sinon. Le mot est écrit $a_{n-1}\cdots a_0$, de sorte que le bit de l’objet 0 est tout à droite. Par exemple, sur quatre objets, la sélection $\{0,2\}$ s’écrit $0101$.

Ce codage est bijectif : la lecture des positions à 1 reconstitue le sous-ensemble. La contrainte de cardinal devient une contrainte de **poids**, le poids d’un mot étant le nombre de ses 1. Deux mots distincts de même poids ne peuvent différer en un seul bit : il faut compenser toute sortie d’objet par une entrée.

### Q25
> [!INDICATION]
> Reprendre chaque appel de Q4 en lui transmettant le nombre de 1 qui restent à placer, une fois le préfixe choisi.

> [!INDICATION]
> Distinguer « aucun suffixe possible » et « un seul suffixe possible, qui est vide ».

#### Solution

Lorsque le préfixe est 0, le suffixe doit encore contenir $p$ bits à 1. Lorsque le préfixe est 1, il ne doit plus en contenir que $p-1$. Cela change les paramètres des appels, mais ni l’ordre des blocs ni leur orientation interne.

```ocaml
let rec monte (n : int) (p : int) : int list list =
  if p < 0 || p > n then []
  else if n = 0 then [[]]
  else
    ajout 0 (monte (n - 1) p)
    @ ajout 1 (descend (n - 1) (p - 1))
and descend (n : int) (p : int) : int list list =
  if p < 0 || p > n then []
  else if n = 0 then [[]]
  else
    ajout 1 (monte (n - 1) (p - 1))
    @ ajout 0 (descend (n - 1) p)
```

Pour un poids impossible, le résultat est `[]`, une liste de zéro mot. À longueur nulle et poids nul, le résultat est `[[]]`, une liste d’un mot. Ces cas de base et le choix du poids des suffixes montrent par récurrence que l’on obtient exactement les mots de Q4 qui ont le bon poids, dans leur ordre d’origine. En particulier, la version descendante reste l’inverse de la version montante.

### Q26
> [!INDICATION]
> Pour le premier mot, déterminer combien de temps le bloc préfixé par 0 reste non vide. Pour le dernier, tenir compte du sens du **second** bloc.

#### Solution

Notons $F_{n,p}$ le premier mot montant. Tant que $p<n$, on peut placer tous les 1 à droite d’un premier 0. Le premier mot se trouve donc dans le bloc de préfixe 0. On répète cette observation jusqu’à ce que toutes les places restantes soient nécessaires pour les 1 :

$$\boxed{F_{n,p}=0^{n-p}1^p}$$

Notons $L_{n,p}$ le dernier mot montant. Dès que $p>0$, le bloc de préfixe 1 existe. Son dernier élément porte en suffixe le dernier mot **descendant** de longueur $n-1$ et de poids $p-1$, autrement dit le premier mot montant de ces paramètres. En appliquant la formule précédente à ce suffixe :

$$\boxed{L_{n,p}=1\,0^{n-p}1^{p-1}}$$

Pour $n=5,p=2$, les extrémités sont ainsi $00011$ et $10001$. Pour $p=0$, il n’y a pas de second bloc et les deux extrémités sont $0^n$. Pour $p=n$, les deux formules donnent $1^n$.

### Q27
> [!INDICATION]
> Dans une preuve par récurrence, isoler la transition qui n’est contenue dans aucun des deux sous-problèmes.

> [!INDICATION]
> À la jonction, écrire les deux suffixes en utilisant Q26. Pour la fermeture du cycle, comparer directement les deux extrémités de la liste entière.

#### Solution

On compte les positions différentes, c’est-à-dire la distance de Hamming. Inverser le sens de parcours ne change pas cette distance. On peut donc raisonner sur `monte`, en utilisant aussi la propriété pour les blocs lus à l’envers.

**À l’intérieur d’un bloc**, le bit initial ne change pas. Une transition a exactement la distance de la transition entre suffixes, qui vaut 2 par récurrence. Il n’y a rien à prouver pour une liste d’un seul mot, en particulier dans les cas de base.

**À la jonction des blocs**, supposons $0<p<n$ et posons $m=n-1$. Le dernier mot du premier bloc est $0L_{m,p}$. Le premier du second bloc est $1L_{m,p-1}$, car ce second bloc lit les suffixes à l’envers. Le préfixe fournit déjà une différence. Pour les suffixes :

- si $p=1$, ils valent $10^{m-1}$ et $0^m$ ; ils diffèrent en tête ;
- si $p\ge2$, le premier est $1\,0^{m-p}1^{p-1}$ et le second $1\,0^{m-p+1}1^{p-2}$. Les bits de tête sont identiques et un seul 1 terminal du premier est remplacé par un 0.

La distance est donc 2 également à la jonction. La récurrence couvre tous les couples successifs de mots distincts.

**Pour fermer le cycle**, il ne suffit pas de citer la récurrence intérieure. On compare $1\,0^{n-p}1^{p-1}$ et $0^{n-p}1^p$. Le bit de poids fort et le bit de rang $p-1$ changent ; les autres sont identiques. Ainsi, dans le domaine non dégénéré, **chaque transition, y compris la dernière vers la première, retire un objet et en ajoute un**.

> [!PIEGE]
> Filtrer une liste de Gray ne conserve pas automatiquement la propriété de proximité : deux mots retenus n’étaient pas nécessairement voisins dans la liste initiale. Il faut prouver la propriété des jonctions. Pour $p=0$ ou $p=n$, le retour du mot unique à lui-même a distance 0.

### Q28
> [!INDICATION]
> Avant de programmer un saut, écrire les rangs des mots de poids 1 pour $n=3$. Vérifier dans quel sens va la différence imprimée.

> [!INDICATION]
> Le test de poids peut réussir pour plusieurs destinations. Quel ordre d’essai garantit que l’on ne saute aucun mot admissible ?

#### Solution

**Fixer le sens.** Le rang $r=g^{-1}(a)$ est le rang dans la liste complète de Gray, non le rang dans la liste filtrée. Dans `monte`, ces rangs augmentent, avec retour cyclique à la fin. Pour $n=3,p=1$, les mots sont $001,010,100$ et leurs rangs sont $1,3,7$. Dès la première transition, $1-3$ donne 6 modulo 8, alors que les puissances proposées sont 2 et 4. **La congruence telle qu’elle est imprimée est celle de `descend`.** Pour `monte`, il faut lire :

$$g^{-1}(a')-g^{-1}(a)\equiv 2^j\pmod{2^n}$$

Les deux formulations se correspondent en échangeant les deux voisins et en inversant le parcours.

**Recherche du voisin.** À partir de $r$, on essaie, dans le sens choisi, des déplacements de longueurs $2^1,2^2,\ldots,2^{\max(p,n-p)}$. On réduit le rang modulo $2^n$, on le recode en Gray et on teste son poids. Le véritable voisin est dans ces essais d’après la propriété d’écart, orientée comme ci-dessus. Le **premier** succès est ce voisin : un succès à moindre distance serait déjà un mot de poids $p$ rencontré en chemin. L’unicité de l’exposant pour un couple de voisins donné ne dit pas que tous les autres essais ont un poids incorrect.

**Réalisation en Caml.** `decode` et `encode` parcourent les bits de gauche à droite selon Q10 et Q8. Leur paramètre `haut` est le bit **binaire** précédent, initialement 0. Pour ajouter ou retrancher une puissance de 2, il est plus commode d’avoir les petits poids en tête : on renverse donc le rang décodé. La fonction `deplace` laisse les $j$ premiers bits inchangés ; ensuite elle ajoute ou retranche une unité à la partie restante.

```ocaml
let rec decode (haut : int) (a : int list) : int list =
  match a with
  | [] -> []
  | x :: s ->
      let b = haut lxor x in b :: decode b s

let rec encode (haut : int) (r : int list) : int list =
  match r with
  | [] -> []
  | b :: s -> (haut lxor b) :: encode b s

let poids (a : int list) : int = List.fold_left (+) 0 a

let rec deplace (plus : bool) (j : int) (r : int list) : int list =
  match r with
  | [] -> []
  | b :: s ->
      if j > 0 then b :: deplace plus (j - 1) s
      else
        let propage = if plus then b = 1 else b = 0 in
        (1 - b) :: (if propage then deplace plus 0 s else s)

let voisin (plus : bool) (a : int list) : int list =
  let n = List.length a and p = poids a in
  if p = 0 || p = n then a
  else
    let r = List.rev (decode 0 a) in
    let rec essai (j : int) : int list =
      if j > max p (n - p) then failwith "aucun saut"
      else
        let r' = deplace plus j r in
        let a' = encode 0 (List.rev r') in
        if poids a' = p then a' else essai (j + 1)
    in
    essai 1

let suivant (a : int list) : int list = voisin true a
let suivant_descend (a : int list) : int list = voisin false a
```

Le cas `[]` de `deplace` perd la dernière retenue ou le dernier emprunt : c’est exactement le calcul modulo $2^n$, sans avoir à stocker cet entier dans un `int`. Par exemple, dans le sens montant, depuis $010$ de rang 3 en largeur 3, le saut de 2 donne le rang 5 et le mot $111$, rejeté. Le saut de 4 donne le rang 7 et le mot $100$, accepté. Chaque essai coûte $O(n)$ opérations sur des bits ; il y a au plus $\max(p,n-p)$ essais.

**Vérification du signe et de la propriété d’écart.** On peut aussi retrouver les sauts montants sans prendre la congruence comme hypothèse. D’après Q10, changer les bits de Gray aux positions $h$ et $\ell<h$ retourne exactement les bits binaires de $\ell+1$ à $h$ : plus bas, les deux changements se compensent dans le XOR.

- À la jonction de Q27 pour $p=1$, seul le bit **binaire** de poids fort change, de 0 à 1. Le rang augmente de $2^{n-1}$.
- À cette jonction pour $p\ge2$, les bits **de Gray** changés sont aux positions $n-1$ et $p-2$. Dans le rang binaire avant le saut, la tranche de $n-1$ à $p-1$ est un 0 suivi de 1, car le mot de Gray commence par $01$ suivi de zéros jusqu’au rang $p-1$ inclus. Retourner la tranche transforme ce 0 suivi de 1 en un 1 suivi de zéros : c’est ajouter $2^{p-1}$.
- Au retour cyclique, les deux changements de Gray retournent les bits binaires de $p$ à $n-1$, qui étaient tous à 1. C’est ajouter $2^p$ modulo $2^n$.

À l’intérieur d’un bloc, les écarts positifs sont hérités d’une largeur inférieure : dans le bloc réfléchi, le rang de suffixe $s$ devient $2^n-1-s$ et l’ordre des suffixes est inversé, ce qui conserve les longueurs de saut. Les bornes des exposants des deux sous-problèmes ne dépassent pas $\max(p,n-p)$. On retrouve donc par récurrence les puissances annoncées, avec le signe utilisé par `suivant`.

### II.E — Remplissage optimal

### Q29
> [!INDICATION]
> Reprendre l’invariant « meilleur choix déjà vu » de Q22. Ajouter un second invariant portant sur la masse et la valeur du mot **courant**.

> [!INDICATION]
> Le parcours est cyclique. Choisir un critère d’arrêt qui traite bien le dernier choix, sans traiter deux fois le premier.

#### Solution

Les entrées sont les deux collections de valeurs et de masses, de même longueur $n$, le cardinal $p$ et la capacité $M$. Voici l’algorithme, sans avoir à construire la liste de toutes les combinaisons.

1. **Initialisation.** Prendre le premier mot $F_{n,p}=0^{n-p}1^p$. Avec la convention de Q24, il sélectionne les objets $0,\ldots,p-1$. Calculer leurs totaux de masse $S$ et de valeur $V$. Aucun meilleur choix n’a encore été enregistré.
2. **Examen.** Si $S<M$, comparer $V$ à la meilleure valeur admissible connue. Si aucun choix n’est enregistré ou si $V$ est strictement meilleur, conserver le mot courant et sa valeur. Il faut en conserver un instantané si sa représentation est modifiable.
3. **Passage au suivant.** Calculer le mot suivant par Q28. S’il est égal au mot initial, terminer le parcours. Sinon, comparer ses bits à ceux du mot courant. Par Q27, on repère exactement un objet $u$ qui sort et un objet $v$ qui entre. Retrancher la masse et la valeur de $u$, puis ajouter celles de $v$ :
   
   $$S\leftarrow S-m_u+m_v$$
   
   $$V\leftarrow V-v_u+v_v$$
   
   Adopter le nouveau mot et reprendre à l’étape 2.
4. **Résultat.** Lire dans le meilleur mot les $p$ positions à 1 et rendre **les indices des objets**, dans l’ordre croissant. S’il n’y a pas eu de meilleur mot, signaler qu’aucun ensemble de $p$ objets ne satisfait la contrainte.

Les mises à jour garantissent que $S$ et $V$ sont toujours les totaux du mot que l’on s’apprête à examiner. L’ordre cyclique parcourt une fois et une seule chaque sélection avant le retour. Le meilleur choix est donc optimal. En cas d’égalité de valeur, garder le premier choix suffit.

> [!METHODE]
> Le gain concerne le calcul des totaux : après les deux sommes initiales, deux soustractions et deux additions suffisent par nouvelle sélection. Cela ne signifie pas que **toute** l’itération est en temps constant : rechercher le successeur et identifier les positions modifiées ont aussi un coût.

## Bilan

Trois méthodes sont à retenir :

- **Conserver le plus long préfixe possible** pour fabriquer un successeur lexicographique ; classer par première différence pour calculer un rang.
- **Séparer les transitions internes des jonctions** dans une construction récursive par blocs. Les extrémités de Q26 servent à la fois à la preuve de distance, au contrôle du sens des sauts et à l’initialisation du dernier algorithme.
- **Choisir un ordre adapté au calcul à maintenir.** L’ordre lexicographique rend les comptages simples. L’ordre de Gray à poids fixé fait apparaître directement l’objet à retirer et l’objet à ajouter, sans changer les solutions candidates.

Pour contrôler une copie, trois petits tests ciblent les erreurs les plus coûteuses : le débordement d’un mot tout à 1, le successeur d’une combinaison dont la fin est saturée, et les rangs $1,3,7$ des mots de poids 1 en largeur 3. Ils vérifient respectivement le contrat de mutation, le choix du pivot et le signe du déplacement cyclique.
