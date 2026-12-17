# Centrale-Supélec MP — Informatique 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Un système de vote** est une épreuve de 4 heures, calculatrice autorisée, en 28 questions. Un bulletin est une permutation des candidats. Le sujet demande successivement ce que l'on peut déduire des bulletins, comment désigner des vainqueurs, puis comment la suppression de certains candidats peut changer l'issue du vote.

| Partie | Travail demandé | Notions à mobiliser |
|---|---|---|
| I, Q1–Q9 | Passer de l'urne à une matrice puis, pour certaines matrices, faire le trajet inverse | Listes Caml, tableaux, antisymétrie, construction par contributions élémentaires |
| II, Q10–Q23 | Dépasser les cycles majoritaires en comparant les meilleurs chemins | Programmation dynamique, invariant de Floyd-Warshall, transitivité, graphes finis |
| III, Q24–Q28 | Transformer une formule en une élection où les choix de candidats codent les valeurs de vérité | Satisfiabilité, preuve d'équivalence, réduction en temps polynomial |

**Organisation possible :** 60 minutes pour I, 100 pour II, 60 pour III et 20 pour relire. Les fonctions de Q1, Q4, Q11, Q19 et Q20 se déduisent des définitions ; il ne faut pas les laisser de côté si une preuve résiste. Réserver du temps à Q22 et à la fin de la partie III : une comparaison dans un seul sens ne suffit ni pour la transitivité ni pour la réduction.

Pour les programmes, on suppose les bulletins valides, conformément au sujet. On compte les opérations élémentaires sur les entiers en temps constant. Pour travailler le guide, essayer d'abord chaque question avec la seule définition des objets ; ne lire la seconde indication, lorsqu'il y en a une, qu'après avoir essayé la première.

## Partie I — Vote par préférence

L'entrée est une liste de bulletins ; la sortie du dépouillement sera une matrice dont la **ligne** désigne l'origine de l'arc. Pour la construction inverse, on cherchera au contraire des bulletins qui ne modifient qu'une paire de coefficients opposés.

### I.A — Premier exemple

### Q1
> [!INDICATION]
> Sur un bulletin lu de gauche à droite, à quel instant sait-on déjà lequel des deux candidats est préféré ?

> [!INDICATION]
> Séparer le traitement d'un bulletin de l'accumulation des réponses sur l'urne.

#### Solution

Fixons deux candidats distincts. Si $i$ est le premier des deux à apparaître, ce bulletin augmente d'une unité le nombre de voix pour $i$ contre $j$. Si c'est $j$, la contribution à la différence est négative. Il n'est pas nécessaire de calculer les deux rangs, ni même de lire la fin du bulletin.

```ocaml
type candidat = int
type bulletin = candidat list
type urne = bulletin list

let duel (i : candidat) (j : candidat) (u : urne) =
  let rec signe = function
    | [] -> invalid_arg "duel : bulletin incomplet"
    | x :: xs ->
        if x = i then 1
        else if x = j then -1
        else signe xs
  in
  if i = j then 0
  else List.fold_left (fun s b -> s + signe b) 0 u
```

L'accumulateur de `fold_left` est la marge calculée sur les bulletins déjà traités. Le cas d'erreur de `signe` est inaccessible pour les entrées spécifiées. Dans le premier exemple, pour 0 contre 1, les contributions sont successivement $+1,-1,-1$ : on retrouve **la marge $-1$**.

> [!METHODE]
> Pour fixer le signe d'une différence électorale, tester mentalement la fonction sur un seul bulletin qui classe le premier argument en tête.

### I.B — Deuxième exemple

### Q2
> [!INDICATION]
> Faire une ligne de comptage par paire non ordonnée. Tenir compte des deux occurrences du même bulletin.

#### Solution

Voici le comptage avant toute suppression d'arcs du dessin :

| Paire $(i,j)$ | Bulletins avec $i$ avant $j$ | Bulletins avec $j$ avant $i$ | Marge de $i$ |
|---|---:|---:|---:|
| $(0,1)$ | 3 | 1 | 2 |
| $(0,2)$ | 3 | 1 | 2 |
| $(1,2)$ | 2 | 2 | 0 |

Sur le dessin, on fait partir la flèche du candidat préféré et on inscrit la **différence**, non le nombre de voix favorables. On obtient

$$1 \xleftarrow{2} 0 \xrightarrow{2} 2.$$

Il n'y a aucune flèche à dessiner entre 1 et 2. Dans la matrice complète, les arcs inverses de ceux figurés ont un coefficient négatif :

$$M=\begin{pmatrix}0&2&2\\-2&0&0\\-2&0&0\end{pmatrix}.$$

> [!PIEGE]
> L'absence de flèche sur le dessin simplifié ne signifie pas que le graphe de calcul est incomplet. La matrice conserve les poids nuls **et** les poids négatifs.

### I.C — Construction du graphe de préférence

### Q3
> [!INDICATION]
> Noter séparément les deux nombres de voix d'un duel. Que sait-on de leur somme avant même de connaître les bulletins ?

#### Solution

Soit $N_{ij}$ le nombre d'électeurs classant $i$ avant $j$, avec $i\ne j$. La différence $N_{ij}-N_{ji}$ est la marge lue en ligne $i$, colonne $j$. Lire la case transposée revient à prendre la différence dans l'autre sens : $M[j,i]=-M[i,j]$. La diagonale a été fixée à zéro. C'est exactement **l'antisymétrie**.

Comme les classements sont complets et sans ex aequo dans un bulletin, les électeurs d'un duel se répartissent en deux groupes d'effectifs $N_{ij}$ et $p-N_{ij}$. En soustrayant le second effectif du premier,

$$M[i,j]=2N_{ij}-p.$$

Le premier terme est pair, d'où **$M[i,j]\equiv p\pmod 2$**. La restriction aux cases hors diagonale compte : pour trois votants, par exemple, les marges entre candidats distincts sont impaires, mais la diagonale reste nulle.

### Q4
> [!INDICATION]
> Une solution consiste à appeler `duel` pour chaque paire. Pour éviter de relire plusieurs fois les mêmes préfixes, se demander plutôt ce qu'un seul bulletin apporte à toute la matrice.

> [!INDICATION]
> Au moment de traiter la tête d'une liste, quels candidats sait-on classés après elle ?

#### Solution

Lorsque le bulletin s'écrit `i :: suite`, chacune des comparaisons de `i` aux éléments de `suite` est connue. Pour chaque `j` de cette suite, on ajoute une unité à la case d'origine `i` et on en retranche une à la case transposée. Il reste à faire exactement le même travail sur `suite`.

```ocaml
let depouillement n (u : urne) =
  let m = Array.make_matrix n n 0 in
  let rec ajoute = function
    | [] -> ()
    | i :: suite ->
        List.iter
          (fun j ->
             m.(i).(j) <- m.(i).(j) + 1;
             m.(j).(i) <- m.(j).(i) - 1)
          suite;
        ajoute suite
  in
  List.iter ajoute u;
  m
```

Deux candidats distincts ont, sur un bulletin, un unique premier et un unique second. Leur paire est donc traitée exactement au passage sur le premier. La diagonale n'est jamais modifiée. Après chaque appel de `ajoute` sur un bulletin entier, `m` est la matrice des marges cumulées sur tous les bulletins traités.

> [!METHODE]
> L'ordre des boucles peut changer le coût sans changer la formule. Ici, parcourir les bulletins puis leurs paires fait directement le travail utile : une mise à jour par paire et par vote. Ce choix servira en Q21.

### I.D — Théorème de McGarvey

### Q5
> [!INDICATION]
> Que donneraient un bulletin et son renversé ? Chercher comment empêcher l'annulation sur une seule paire.

> [!INDICATION]
> Placer les deux candidats distingués côte à côte. Échanger deux voisins ne modifie leur classement relatif avec aucun troisième candidat.

#### Solution

Prenons une liste $L$ contenant une fois chacun des candidats autres que $i$ et $j$. Construisons :

1. un bulletin commençant par $i,j$ et se terminant par $L$ ;
2. un bulletin commençant par $L$ en ordre inverse et se terminant par $i,j$.

Il y a trois types de duels à vérifier :

| Candidats comparés | Effet des deux bulletins |
|---|---|
| $i$ et $j$ | $i$ est chaque fois avant $j$ : marge $+2$ pour $i$. |
| Deux membres de $L$ | L'ordre interne de $L$ est inversé : les contributions s'annulent. |
| Un membre de $L$ et un membre de la paire distinguée | Le bloc $L$ est une fois après, une fois avant la paire : les contributions s'annulent. |

Ainsi la case $(i,j)$ vaut $2$, sa transposée vaut $-2$, et toutes les autres valent zéro. **L'urne à deux bulletins réalise bien $E_{i,j,n}$.** La construction reste valable si $L$ est vide.

### Q6
> [!INDICATION]
> Suivre la contribution à un duel fixé lors du transvasement de deux urnes dans une troisième.

#### Solution

Pour le duel $(i,j)$, les voix favorables à $i$ s'ajoutent d'une urne à l'autre ; les voix favorables à $j$ aussi. La différence dans l'urne réunie est donc la somme des deux différences. L'argument vaut pour chaque case :

$$\boxed{\operatorname{Mat}(U_1\cup U_2)=M_1+M_2}.$$

> [!PIEGE]
> Une urne est ici une collection **avec multiplicités**. Deux électeurs qui votent à l'identique comptent pour deux, y compris si leurs bulletins proviennent de deux urnes différentes.

### Q7
> [!INDICATION]
> Quelle partie de la matrice suffit à déterminer toutes les autres cases ? Isoler une de ces cases à l'aide de Q5.

> [!INDICATION]
> Un nombre d'exemplaires d'une urne ne peut pas être négatif. Comment traiter un coefficient de signe défavorable ?

#### Solution

Il suffit de réaliser le triangle supérieur : l'antisymétrie donne le triangle inférieur et impose une diagonale nulle. Fixons $i<j$ et notons $v=M[i,j]$. Par Q5, l'ajout de l'urne élémentaire dans le sens $(i,j)$ apporte deux unités dans cette case et ne touche aucune autre paire. Dans le sens $(j,i)$, il en retranche deux.

On réunit donc $|v|/2$ exemplaires de l'urne élémentaire, orientée suivant le signe de $v$. Pour $v=0$, aucun bulletin n'est nécessaire. La parité garantit que la multiplicité demandée est entière. En répétant pour toutes les paires, Q6 assure que les marges ainsi réalisées s'ajoutent, sans qu'une nouvelle paire défasse le travail effectué sur les précédentes. **La matrice finale est $M$.**

> [!METHODE]
> Une preuve d'existence constructive peut devenir immédiatement un algorithme : isoler une composante, régler son coefficient, puis utiliser une loi d'addition. Ici les composantes sont des paires de cases transposées, pas des cases individuelles.

### Q8
> [!INDICATION]
> Écrire d'abord une fonction locale qui ajoute à un accumulateur les deux bulletins d'une urne élémentaire.

> [!INDICATION]
> Choisir le sens de la paire avant de répéter l'ajout. Il n'est pas nécessaire de trier les bulletins dans l'urne finale.

#### Solution

Les candidats non distingués sont accumulés dans `reste`. En parcourant les indices à rebours et en insérant en tête, on obtient une liste `l` croissante, mais n'importe quel ordre conviendrait. La seule contrainte est de réutiliser **l'ordre inverse** pour le second bulletin.

```ocaml
let mcgarvey (m : int array array) : urne =
  let n = Array.length m in
  let ajoute_deux a b acc =
    let reste = ref [] in
    for x = n - 1 downto 0 do
      if x <> a && x <> b then reste := x :: !reste
    done;
    let l = !reste in
    let b1 = a :: b :: l in
    let b2 = List.rev_append l [a; b] in
    b1 :: b2 :: acc
  in
  let u = ref [] in
  for i = 0 to n - 1 do
    for j = i + 1 to n - 1 do
      let v = m.(i).(j) in
      let a, b = if v >= 0 then (i, j) else (j, i) in
      for r = 1 to abs v / 2 do
        u := ajoute_deux a b !u
      done
    done
  done;
  !u
```

`List.rev_append l [a; b]` représente la liste renversée de `l` suivie de `[a; b]` ; le bloc final `[a; b]` n'est **pas** renversé. Une fois une paire traitée, l'urne possède les deux marges prescrites sur cette paire. Les ajouts futurs n'y changeront rien. Pour la matrice nulle, le code renvoie l'urne vide, qui convient.

> [!PIEGE]
> Parcourir tous les couples ordonnés et appliquer la construction à chacun doublerait les marges : l'ajout destiné à la case $(i,j)$ règle déjà la case $(j,i)$.

### Q9
> [!INDICATION]
> Distinguer le coût de lecture du triangle supérieur du coût de fabrication des bulletins. Compter les appels à `ajoute_deux` avant de les majorer.

#### Solution

Le triangle supérieur compte $\binom n2$ cases, lues même si aucun vote n'est finalement produit. Pour une case de valeur $v$, la boucle fait $|v|/2$ appels à `ajoute_deux`. Dans le code de Q8, **chaque appel reconstruit les listes** : le seul parcours des indices des candidats prend déjà $\Theta(n)$, et renverser `l` ne coûte pas davantage.

En notant $P$ le nombre de bulletins produits, on obtient

$$P=\sum_{i<j}|M[i,j]|.$$

La durée est $\Theta(n^2+nP)$. Pour passer à la majoration demandée, remarquons qu'à tout coefficient négatif correspond un coefficient positif opposé. Le plus grand coefficient $q$ majore donc aussi toutes les valeurs absolues. On a $P\le\binom n2 q$. Cette borne est atteinte en plaçant $q$ partout au-dessus de la diagonale et $-q$ partout au-dessous. Ainsi le **pire cas** demande

$$\boxed{\Theta(n^2+n^3q)}.$$

> [!METHODE]
> La complexité porte sur un code, pas seulement sur une construction mathématique. En Caml, on pourrait fabriquer les deux listes une seule fois par paire non nulle et réemployer les mêmes bulletins immuables. Chaque nouvelle occurrence ne coûterait alors que l'insertion de sa référence dans l'urne ; ce n'est pas ce que fait la boucle de Q8.

## Partie II — Recherche du vainqueur

Trois matrices joueront des rôles distincts : $M$ mesure les duels directs, $I$ les forces des meilleurs chemins, $S$ compare ces forces en sens opposés. Il est utile de noter sur son brouillon, pour chaque fonction, laquelle de ces matrices elle reçoit.

### II.A — Vainqueur de Condorcet

### Q10
> [!INDICATION]
> Retraduire le signe d'une case sortante en résultat d'une élection limitée à deux candidats.

#### Solution

Opposons $i$ à un adversaire $j$ et ne regardons que l'ordre relatif de ces deux candidats sur chaque bulletin. Si $M[i,j]$ est positif, $i$ bat $j$ à la majorité ; si la marge est nulle, il y a égalité. Un vainqueur de Condorcet au sens du sujet est donc **un candidat que personne ne bat en duel direct**. C'est en ce sens qu'il peut être qualifié de vainqueur.

La définition ne demande pas qu'il arrive le plus souvent premier sur les bulletins. Elle n'exige pas non plus une victoire stricte face à chaque adversaire.

### Q11
> [!INDICATION]
> Un seul coefficient défavorable suffit à éliminer une ligne. Quel test universel effectuer sur les coefficients de cette ligne ?

#### Solution

Une ligne correspond à tous les duels sortant du candidat dont elle porte l'indice. On teste donc que chaque entrée est au moins nulle. Le coefficient diagonal, égal à zéro, passe le test et ne nécessite aucun traitement particulier.

```ocaml
let condorcet (m : int array array) : candidat list =
  let gagnants = ref [] in
  for i = Array.length m - 1 downto 0 do
    if Array.for_all (fun v -> v >= 0) m.(i) then
      gagnants := i :: !gagnants
  done;
  !gagnants
```

Le parcours décroissant, combiné à l'insertion en tête, renvoie les indices dans l'ordre croissant. On peut obtenir plusieurs candidats ou la liste vide. Dans le pire cas, le test parcourt toutes les cases : son coût est $O(n^2)$.

> [!PIEGE]
> Tester `v > 0` sur toute la ligne rejetterait tout candidat à cause de la diagonale. Même en sautant la diagonale, cela rejetterait à tort les égalités permises par le sujet.

### Q12
> [!INDICATION]
> Pour que personne ne gagne, chaque candidat doit avoir un adversaire qui le bat. Chercher un arrangement cyclique plutôt qu'un classement général.

> [!INDICATION]
> Partir d'un classement des trois candidats et envisager ses rotations pour construire les deux autres votes.

#### Solution

Prenons les bulletins `[0; 1; 2]`, `[1; 2; 0]` et `[2; 0; 1]`. Le premier et le troisième classent 0 avant 1. Le premier et le deuxième classent 1 avant 2. Le deuxième et le troisième classent 2 avant 0. Dans chaque comparaison, le bulletin restant vote dans l'autre sens. Le graphe des arcs positifs est donc le cycle

$$0\xrightarrow{1}1\xrightarrow{1}2\xrightarrow{1}0.$$

Pour reconstituer le graphe complet, on ajoute les trois arcs inverses de poids $-1$. Chaque sommet a une marge sortante négative : 0 contre 2, 1 contre 0, 2 contre 1. **Aucun candidat n'est vainqueur de Condorcet.** Ce sont les préférences collectives qui présentent un cycle, pas les classements individuels.

### II.B — Graphe intermédiaire de Schultze

### Q13
> [!INDICATION]
> Repérer deux occurrences d'un même sommet. Que devient le minimum d'une liste de poids lorsqu'on en retire certains éléments ?

#### Solution

Écrivons un chemin sous la forme d'une suite de sommets. Si le même sommet apparaît aux positions $a<b$, on peut arriver à sa première occurrence puis en repartir comme à sa seconde occurrence. Si la seconde occurrence est le dernier sommet, on s'arrête simplement à la première. Dans tous les cas, on a supprimé des arcs sans en introduire de nouveau.

Le poids est un **minimum** : la suppression peut l'augmenter ou le laisser inchangé, jamais l'abaisser. Et il reste au moins un arc puisque les extrémités sont distinctes. Tant qu'une répétition subsiste, on peut recommencer ; la longueur décroît à chaque opération.

Par conséquent, tout poids obtenu par un chemin est majoré par le poids d'un chemin sans répétition. Ces derniers forment un ensemble fini, non vide grâce à l'arc direct. Le meilleur d'entre eux est lui-même admissible parmi tous les chemins. **Les deux maxima sont égaux et atteints.**

> [!METHODE]
> Cette suppression de cycles résout aussi un problème d'existence : bien que les chemins avec répétitions puissent être en nombre infini, on n'a à comparer qu'un nombre fini de chemins simples.

### Q14
> [!INDICATION]
> Construire un chemin de $i$ à $k$ avec les deux chemins dont les poids apparaissent dans l'inégalité.

#### Solution

Choisissons un meilleur chemin de $i$ à $j$, puis un meilleur chemin de $j$ à $k$. Q13 garantit l'existence de ces choix. Dans leur concaténation, les arcs proviennent des deux chemins ; le moins bon arc a donc pour poids le minimum des deux forces optimales.

La concaténation fournit **une possibilité** pour aller de $i$ à $k$, pas nécessairement la meilleure. D'où le sens de l'inégalité :

$$\boxed{I[i,k]\ge\min(I[i,j],I[j,k])}.$$

> [!METHODE]
> Lecture par seuil : pour deux sommets distincts, $I[u,v]\ge t$ signifie que, si l'on ne garde que les arcs de poids au moins $t$, il reste un chemin de $u$ à $v$. Cette lecture permet de raisonner avec des chemins sans avoir à calculer leurs poids exacts.

### Q15
> [!INDICATION]
> Dans Floyd-Warshall, l'étape est indexée par les sommets autorisés à l'intérieur du chemin, et non par sa longueur.

> [!INDICATION]
> Distinguer les chemins qui utilisent le nouveau pivot des autres. Quelle opération combine deux tronçons en série ? Quelle opération choisit entre deux trajets concurrents ?

#### Solution

Avant l'étape de pivot $k$, posons comme invariant : pour $i\ne j$, $d[i,j]$ est le meilleur poids avec sommets **intérieurs** pris dans $\{0,\ldots,k-1\}$. Lorsque cet ensemble est vide, il n'y a que l'arc direct : on part donc d'une copie de $M$, poids négatifs compris.

Pour autoriser $k$, considérons un chemin optimal sans répétition :

- s'il n'utilise pas $k$ à l'intérieur, l'ancienne case suffit ;
- s'il passe par $k$, il y passe une fois. Chacun des deux tronçons est admissible pour l'étape précédente, donc le chemin ne peut pas faire mieux que $\min(d[i,k],d[k,j])$.

Cette dernière valeur est réalisable en concaténant les deux meilleurs tronçons ; si la concaténation répète un sommet, Q13 permet de simplifier sans perdre de force. On garde le meilleur des deux choix.

```ocaml
let intermediaire (m : int array array) =
  let n = Array.length m in
  let d = Array.map Array.copy m in
  for k = 0 to n - 1 do
    for i = 0 to n - 1 do
      for j = 0 to n - 1 do
        if i <> j && i <> k && j <> k then
          d.(i).(j) <-
            max d.(i).(j) (min d.(i).(k) d.(k).(j))
      done
    done
  done;
  d
```

Deux points justifient les tests d'indices. La case diagonale ne désigne pas un trajet à optimiser : elle doit rester nulle. Et un chemin simple commençant ou finissant en $k$ ne peut utiliser $k$ à l'intérieur. Les valeurs lues dans la ligne et la colonne de $k$ restent donc celles de l'étape précédente pendant toute l'itération. À la fin, tous les intérieurs sont autorisés : on obtient bien **la matrice intermédiaire $I$**.

> [!PIEGE]
> `Array.copy m` seul ne copierait que le tableau des lignes : modifier une case modifierait aussi la ligne de la matrice d'origine. `Array.map Array.copy m` copie chaque ligne. Autre précaution : la boucle sur le pivot doit être extérieure pour respecter l'invariant annoncé.

### Q16
> [!INDICATION]
> Combien de triplets sont examinés, y compris ceux qui échouent au test des indices ?

#### Solution

La copie porte sur $n^2$ coefficients. Pour chacun des $n$ pivots, on énumère les $n^2$ couples d'extrémités. Chaque passage effectue un nombre borné de tests, d'accès et de comparaisons, indépendamment du nombre de chemins du graphe.

**Temps : $\Theta(n^3)$.** Il n'est pas nécessaire de stocker une matrice par étape : le tableau résultat de taille $\Theta(n^2)$ suffit et les boucles utilisent seulement un nombre constant de variables supplémentaires.

### Q17
> [!INDICATION]
> Distinguer deux questions : l'algorithme usuel optimise-t-il le bon critère ? Combien de sources faudrait-il traiter pour remplir la matrice ?

#### Solution

Le Dijkstra usuel calcule des plus courts chemins **additifs** à partir d'une source, sous une hypothèse de non-négativité. Ici le poids d'un chemin n'est pas la somme de ses poids, et certains arcs sont négatifs. Utiliser directement l'algorithme usuel ne répond donc pas à la question.

On peut en revanche adapter le raisonnement glouton. Pour une source, on part d'une force théorique $+\infty$ à la source et d'étiquettes $-\infty$ ailleurs. On fixe le sommet non traité d'étiquette maximale. Depuis un sommet fixé $u$, on propose au voisin $v$ la valeur $\min(d[u],M[u,v])$ et on conserve le maximum avec l'étiquette déjà connue. Pourquoi peut-on fixer définitivement le maximum provisoire ? Si un meilleur chemin existait vers ce sommet, le premier sommet non fixé le long de ce chemin aurait déjà reçu, par son prédécesseur fixé, une étiquette au moins égale à la force de ce chemin. Cela contredirait le choix du maximum provisoire. Le signe des poids n'intervient pas dans cet argument.

Avec la matrice d'un graphe complet, chercher le maximum et parcourir les voisins prend $O(n)$ par sommet fixé. On a donc un calcul quadratique **pour une source**. Pour remplir les $n$ lignes, on retrouve un temps cubique. **L'adaptation est possible, mais n'améliore pas l'ordre de complexité ici ; Floyd-Warshall traite directement toutes les paires.**

### II.C — Graphe de préférence de Schulze

### Q18
> [!INDICATION]
> Pour l'antisymétrie, transposer la définition. Pour la parité, chercher où se lit, dans le graphe initial, la valeur numérique du minimum d'un chemin optimal.

#### Solution

Par construction, échanger $i$ et $j$ dans $S[i,j]$ échange les termes de la différence. Ainsi $S[j,i]=-S[i,j]$, et sur la diagonale on soustrait un nombre à lui-même.

Pour la parité, prenons $i\ne j$. Un chemin optimal existe et possède au moins un arc. Son minimum est nécessairement le poids de l'un des arcs qu'il contient ; $I[i,j]$ est donc l'une des marges entre deux candidats distincts. Par Q3, cette valeur a la parité du nombre de votants. Le meilleur trajet en sens inverse a la même parité, même si son poids est différent. Une différence de deux entiers de même parité est paire.

**La matrice $S$ est antisymétrique à coefficients pairs**, zéros diagonaux inclus. Il n'est pas nécessaire que $I$ soit antisymétrique : le cycle de Q12 donne justement des chemins positifs dans les deux sens.

### Q19
> [!INDICATION]
> Construire une matrice neuve. Ainsi chaque seconde lecture, à indices échangés, retrouvera encore une valeur de la matrice intermédiaire.

#### Solution

La taille se lit sur le tableau extérieur. Pour la ligne `i`, on construit la case `j` par différence des deux forces de chemin :

```ocaml
let graphe_schulze (d : int array array) =
  let n = Array.length d in
  Array.init n (fun i ->
    Array.init n (fun j -> d.(i).(j) - d.(j).(i)))
```

Le premier `Array.init` fabrique les lignes, le second les coefficients d'une ligne. La diagonale devient automatiquement nulle. Le coût est quadratique, avec une lecture de chaque orientation par case calculée.

### II.D — Vainqueur de Schulze

### Q20
> [!INDICATION]
> Partir du type de l'entrée, puis demander à chaque étape quelle fonction produit l'entrée de la suivante.

#### Solution

Le dépouillement transforme l'urne en matrice $M$. La fonction `intermediaire` transforme $M$ en $I$ ; `graphe_schulze` transforme $I$ en $S$. C'est seulement à ce moment qu'il faut effectuer le test des lignes sans coefficient négatif.

```ocaml
let schulze n (u : urne) =
  let m = depouillement n u in
  let d = intermediaire m in
  let s = graphe_schulze d in
  condorcet s
```

**Contrôle sur Q12.** En suivant le cycle de poids 1, on peut aller de tout sommet à tout autre avec une force 1, et aucun arc n'est plus fort. Les forces opposées sont donc égales pour chaque paire. La matrice $S$ est nulle : `schulze` renvoie les trois candidats ex aequo, alors que `condorcet m` ne renvoie personne.

### Q21
> [!INDICATION]
> Faire le bilan des quatre appels successifs. Pour le premier, utiliser la version du dépouillement réellement écrite.

#### Solution

| Étape | Temps | Raison |
|---|---|---|
| Dépouiller | $\Theta((p+1)n^2)$ | Initialisation, puis visite de toutes les paires de chaque bulletin |
| Calculer $I$ | $\Theta(n^3)$ | Trois boucles sur les candidats |
| Calculer $S$ | $\Theta(n^2)$ | Une différence par case |
| Rechercher les gagnants | $O(n^2)$ | Au plus toutes les cases de toutes les lignes |

Les appels sont successifs : on **additionne** leurs durées. Pour une élection avec au moins un candidat, le terme cubique absorbe les termes purement quadratiques :

$$\boxed{T(n,p)=\Theta(pn^2+n^3)}.$$

> [!METHODE]
> Si l'on avait rempli $M$ en appelant `duel` pour chaque paire, un duel aurait coûté jusqu'à $O(pn)$, ce qui aurait donné la majoration $O((p+1)n^3)$ pour l'ensemble. La distinction vient du dépouillement, pas de la méthode de Schulze elle-même.

### Q22
> [!INDICATION]
> Q14 borne le trajet de $i$ vers $k$. Pour obtenir une préférence stricte, il manque une information sur le trajet de retour.

> [!INDICATION]
> Supposer que le retour atteint la plus faible des deux forces aller. En lui adjoignant un tronçon, quelle préférence stricte de l'hypothèse risque-t-on de contredire ?

#### Solution

Supposons que $i$ batte strictement $j$ et que $j$ batte strictement $k$ au sens de Schulze. On a bien trois sommets distincts : un sommet ne se bat pas lui-même et l'antisymétrie exclut deux victoires strictes opposées. Notons $a=I[i,j]$ et $b=I[j,k]$. L'aller de $i$ à $k$ via $j$ garantit la force seuil $t=\min(a,b)$ par Q14. Montrons qu'un retour de $k$ à $i$ ne peut atteindre ce seuil.

**Premier cas : $a\le b$.** Le seuil est $a$. Si le retour de $k$ à $i$ atteignait $a$, on pourrait partir de $j$, aller à $k$ avec force $b$, puis revenir à $i$ avec force au moins $a$. Q14 donnerait $I[j,i]\ge a$. Or la victoire de $i$ contre $j$ dit précisément $I[j,i]<a$.

**Second cas : $a>b$.** Le seuil est $b$. Si le retour de $k$ à $i$ atteignait $b$, on pourrait partir de $k$, aller à $i$ puis à $j$ avec une force au moins $b$ sur l'ensemble du trajet. On aurait $I[k,j]\ge b$, contredisant la victoire de $j$ contre $k$.

Dans les deux cas, $I[k,i]<t$, tandis que $I[i,k]\ge t$. La différence est strictement positive : **$i\,R_S\,k$**.

> [!PIEGE]
> Établir seulement que l'aller de $i$ à $k$ est fort ne suffit pas. Une case de $S$ est une différence : même une grande valeur de $I[i,k]$ ne dit rien du signe si l'on ne contrôle pas $I[k,i]$.

### Q23
> [!INDICATION]
> Orienter une flèche de chaque vainqueur strict vers son adversaire battu. Un cycle de telles flèches serait-il compatible avec Q22 ?

> [!INDICATION]
> Partir d'un candidat et, tant que c'est possible, remonter vers un candidat qui le bat. Utiliser la finitude.

#### Solution

Un cycle strict entraînerait par transitivité qu'un candidat se bat lui-même. C'est impossible, car $S[i,i]=0$. Le graphe qui ne conserve que les arcs de préférence **strictement** positive est donc sans cycle.

Choisissons un candidat dans l'ensemble fini non vide des candidats. S'il est battu par un autre, remontons vers cet autre et recommençons. On ne peut pas retrouver un sommet déjà visité ; le processus doit donc s'arrêter. Le sommet d'arrêt $i$ n'est strictement battu par aucun $j$. Autrement dit, sa colonne dans $S$ ne contient que des valeurs négatives ou nulles. Par antisymétrie, sa ligne ne contient que des valeurs positives ou nulles. **C'est un vainqueur de Schulze.**

Le raisonnement prouve l'existence, pas l'unicité. Des égalités peuvent laisser plusieurs sommets sans arc strict entrant, comme en Q20.

## Partie III — Satisfiabilité d'une formule de logique propositionnelle

Le problème change : l'ensemble des candidats n'est plus fixé. On doit en garder **exactement $k$ parmi les optionnels**, en plus du champion et de tous les automatiques. Pour comparer le champion aux autres, il sera plus rapide de contrôler le premier ou le dernier arc d'un trajet que de calculer toute la matrice $I$.

### Q24
> [!INDICATION]
> Distinguer le coût pour vérifier une interprétation donnée du nombre d'interprétations à essayer.

#### Solution

Une interprétation est un tableau de $n$ booléens, une case par variable. Pour tester un littéral, on lit la case correspondante et on nie éventuellement la valeur. Pour tester une clause, on cherche au moins un littéral vrai ; pour tester la formule, il faut que chaque clause réussisse ce test.

Ainsi un essai complet coûte $O(m)$ pour les $m$ occurrences, en supposant les variables numérotées. Le nombre de clauses non vides n'est pas supérieur au nombre d'occurrences. Une clause vide suffit à conclure « faux » et une conjonction vide est vraie. Si une numérotation préalable est nécessaire, même une recherche linéaire parmi les variables déjà vues ne coûte que $O(nm)$ en tout.

On énumère les $2^n$ tableaux possibles, en acceptant dès qu'un tableau convient. Préparer un tableau coûte au plus $O(n)$ et $n\le m$ dès que la formule comporte des variables. La numérotation préalable est également absorbée dans la borne. **Le temps est $O(2^n m)$, le cas vide se réglant séparément.**

> [!METHODE]
> Une méthode exhaustive distingue un **choix** (ici l'interprétation) et un **test** (ici l'évaluation). Dans la réduction qui suit, le choix sera remplacé par un ensemble de candidats ; le test devra conserver la même réponse.

### Q25
> [!INDICATION]
> Construire le graphe de la formule après l'étape d'ajout de clauses, pas seulement celui des clauses de départ.

> [!INDICATION]
> Après chacun des deux choix possibles, examiner les arcs qui entrent dans le sommet de la clause opposée au littéral retenu.

#### Solution

La formule a une variable. À ses deux clauses s'ajoute $x\vee\neg x$. On crée donc trois automatiques $a_+$, $a_-$ et $a_t$ pour, respectivement, $x\vee x$, $\neg x\vee\neg x$ et la tautologie. Les deux optionnels sont $b_+=b_x$ et $b_-=b_{\neg x}$. Avec $c$, cela donne six sommets et un budget de un.

Voici le graphe par sa liste d'arcs positifs ; chaque destination indiquée sur une ligne reçoit un arc du poids donné.

| Origine | Destination(s) | Poids |
|---|---|---:|
| $a_+$ | $c$ | $4$ |
| $a_-$ | $c$ | $4$ |
| $a_t$ | $c$ | $4$ |
| $c$ | $b_+,b_-$ | $6$ |
| $b_+$ | $a_+,a_t$ | $6$ |
| $b_-$ | $a_-,a_t$ | $6$ |

Mettre le poids opposé en sens inverse et zéro sur les autres cases termine la construction. Les répétitions de $x$ dans la première clause ne doublent pas le poids : c'est la **présence** du littéral dans la clause qui compte.

Si l'on choisit $b_+$, l'unique entrée positive de $a_-$ disparaît avec $b_-$. Aucun chemin vers $a_-$ ne peut avoir un minimum strictement positif. On atteint même $a_-$ depuis $c$ avec force zéro via $b_+$, puisque le second arc est nul. En sens inverse, $a_-$ dispose de l'arc direct de poids $4$ vers $c$. Le champion perd donc face à $a_-$. Si l'on choisit $b_-$, on échange les rôles des deux clauses et $c$ perd face à $a_+$. **La réponse est non.**

### Q26
> [!INDICATION]
> Examiner en priorité les candidats automatiques créés par l'ajout des tautologies. Quelles sont leurs entrées strictement positives ?

> [!INDICATION]
> Une fois une contrainte obtenue pour chaque variable, comparer le nombre de variables au nombre total de choix autorisés.

#### Solution

Dans le graphe restreint aux candidats conservés, appelons une clause $D$ **couverte** lorsqu'on a sélectionné au moins un littéral de cette clause, c'est-à-dire son candidat optionnel. Si $D$ n'est pas couverte, aucun arc positif n'entre dans $a_D$. En effet, les seuls arcs de ce type avant suppression venaient des candidats de ses littéraux. Le dernier arc de tout chemin de $c$ à $a_D$ est alors de poids au plus zéro, donc $I[c,a_D]\le0$. Mais $a_D$ conserve son arc direct de poids $4$ vers $c$. Le champion perd contre $a_D$.

Nous avons ainsi une condition nécessaire : **pour que le champion gagne, toutes les clauses doivent être couvertes**. Appliquons-la à la clause ajoutée $x\vee\neg x$. Elle impose de retenir $b_x$ ou $b_{\neg x}$. Les groupes de deux optionnels associés aux différentes variables sont disjoints. Prendre au moins un membre de chacun des $k$ groupes utilise déjà tout le budget. **On a donc choisi exactement l'un des deux signes de chaque variable.**

> [!PIEGE]
> Le budget compte les optionnels **gardés**, pas ceux qui sont supprimés. L'interdiction de garder les deux signes d'une variable vient du comptage global, et non d'un duel entre ces deux signes.

### Q27
> [!INDICATION]
> Pour lire une interprétation sur un choix gagnant, utiliser Q26. Pour la réciproque, construire des chemins à partir des littéraux vrais.

> [!INDICATION]
> Il faut comparer le champion à deux sortes d'adversaires. Chercher une seule borne portant sur tous les chemins de retour vers le champion.

#### Solution

**Du choix gagnant à la formule.** D'après Q26, pour chaque variable on a gardé exactement l'un des deux candidats. Déclarons $x$ vraie si l'on a gardé $b_x$, fausse si l'on a gardé $b_{\neg x}$. C'est une interprétation cohérente, et les littéraux dont les candidats ont été gardés sont vrais. Par la condition nécessaire prouvée en Q26, chaque clause de $\psi$ contient un de ces littéraux. L'interprétation satisfait donc $\psi$, en particulier toutes les clauses de $\varphi$.

**De la formule au choix gagnant.** Soit une interprétation satisfaisant $\varphi$. Elle satisfait automatiquement les clauses supplémentaires, qui sont des tautologies. Pour chaque variable, gardons le candidat de son littéral vrai. On a bien $k$ optionnels, et chaque clause a un littéral retenu.

Reste à établir une victoire **au sens de Schulze**, et pas seulement à constater que les clauses sont couvertes :

| Adversaire du champion | Chemin depuis $c$ | Force garantie |
|---|---|---:|
| Un automatique $a_D$ | $c\to b_\ell\to a_D$, où $\ell$ est retenu dans $D$ | $6$ |
| Un optionnel retenu $b_\ell$ | $c\to b_\ell$ | $6$ |

En retour, le dernier arc vers $c$ vient soit d'un automatique (poids $4$), soit d'un optionnel (poids $-6$). Aucun de ces chemins ne peut donc avoir un minimum supérieur à $4$. Le champion l'emporte strictement contre tout adversaire dans $S$. Les candidats non retenus, eux, n'appartiennent plus à l'élection.

Ainsi **$\varphi$ est satisfiable si et seulement si l'instance construite admet un choix gagnant**. De plus, il s'agit d'une véritable instance électorale : les poids sont pairs et antisymétriques, donc le théorème de McGarvey garantit l'existence d'une urne. Retirer des candidats ne change pas l'ordre relatif des candidats restants sur les bulletins, ce qui justifie de travailler avec le sous-graphe indiqué.

> [!METHODE]
> Pour prouver qu'un meilleur chemin est plus fort qu'un autre, on n'a pas forcément besoin des deux optimums exacts. Un chemin explicite fournit une borne inférieure à l'aller ; une contrainte sur **tout** dernier arc fournit une borne supérieure au retour.

### Q28
> [!INDICATION]
> Imaginer que l'on dispose déjà de l'algorithme polynomial annoncé pour le problème électoral. Comment l'utiliser pour répondre à une question de satisfiabilité ?

> [!INDICATION]
> Avant de composer les temps de calcul, borner le nombre de candidats, puis le coût d'écriture de la matrice.

#### Solution

Mesurons l'entrée de SAT par le nombre $m$ d'occurrences des littéraux. Notons $s$ le nombre de clauses initiales et $n$ le nombre de variables. S'il existe une clause vide, SAT répond immédiatement « faux » ; sinon chaque clause compte au moins une occurrence, d'où $s\le m$. On a aussi $n\le m$.

Comptons séparément les candidats créés :

- un champion ;
- $s$ automatiques pour les clauses initiales et $n$ pour les tautologies ;
- deux optionnels par variable.

Le total est $N=1+s+3n$, donc **$N\le1+4m$**. Initialiser la matrice nulle de ce graphe coûte $O(N^2)$. On peut ensuite parcourir les occurrences de $\psi$ pour affecter les arcs entre littéraux et clauses ; une occurrence répétée réécrit le même poids. Il n'y a que $m+2n$ occurrences à parcourir. L'identification préalable des variables, les arcs du champion et le calcul du budget ont eux aussi un coût polynomial. On n'a pas besoin d'énumérer des interprétations pour effectuer la transformation.

Supposons maintenant qu'un algorithme pour CONTROL-ADD-ALT ait un temps majoré par un polynôme en $N$. Construisons le graphe à partir de la formule et exécutons cet algorithme dessus. Son temps est polynomial en $m$ puisque $N$ est borné linéairement en $m$, et le coût de construction l'est également. Par Q27, le booléen obtenu est la réponse exacte à SAT. Cela contredit la conjecture du sujet. **Si cette conjecture est vraie, CONTROL-ADD-ALT n'a pas d'algorithme polynomial en nombre de candidats.**

> [!PIEGE]
> Le sens de la réduction est essentiel : on transforme **SAT en élection**, car c'est un hypothétique solveur électoral rapide que l'on veut utiliser pour résoudre SAT. La conclusion est conditionnelle ; elle n'établit pas à elle seule la conjecture sur SAT.

## Bilan

- **Du vote à la matrice :** une marge est une somme de signes. Cela donne la parité, un dépouillement en une visite de chaque paire par bulletin et l'additivité par réunion d'urnes. La construction de McGarvey exploite l'annulation de tous les duels sauf un.
- **Du duel au chemin :** pour Schulze, deux tronçons en série se combinent par un minimum et deux trajets concurrents par un maximum. Retrouver ces opérations depuis la définition est plus sûr que mémoriser une variante de Floyd-Warshall.
- **De la force à la préférence :** une minoration à l'aller ne détermine pas une victoire. Le contrôle du retour est le point décisif en Q22 comme en Q27. La transitivité obtenue exclut les cycles de victoires strictes et assure l'existence d'un candidat invaincu.
- **De l'algorithme à la réduction :** calculer le résultat pour des candidats fixés et chercher un choix de candidats qui force un résultat sont deux problèmes distincts. Une réduction exige un codage des choix, une preuve dans les deux sens et une borne sur le coût de transformation.
