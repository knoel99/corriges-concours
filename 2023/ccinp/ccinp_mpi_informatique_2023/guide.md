# CCINP MPI — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/68f827061e11a40c2a5822f06eccbae3b0ee968f#diff-4eb4578b96360470db166455bf8148cfcce483e0e5e2b3748a341bf4e3d8b745) |

## Présentation du sujet

Épreuve d'informatique du concours CCINP, filière MPI, session 2023 (épreuve mutualisée avec E3A-Polytech, code MPI5IN), durée **4 h**, **calculatrices interdites**. Trois parties indépendantes, **37 questions** :

- **Partie I — Palindromes (Q1–Q13)** : dénombrement des facteurs palindromes d'un mot. Notions mobilisées : miroirs de mots, complexité (pire cas), programmation dynamique sur les intervalles, astuce d'insertion de séparateurs, algorithme de Manacher et son analyse amortie.
- **Partie II — Traversée de rivière (Q14–Q19)** : modélisation d'un puzzle par un tableau d'entiers, écriture de fonctions OCaml de test et de transition, puis résolution par **parcours en largeur** du graphe des états.
- **Partie III — Coupe minimum d'un graphe (Q20–Q37)** : contraction d'arêtes dans un multigraphe, algorithme probabiliste de Karger, minoration de probabilité de succès (lemme des poignées de main, produit télescopique), amplification, puis **implémentation en C** avec Union-Find.

**Difficulté et gestion du temps** : 4 h pour 37 questions, soit environ 6 minutes par question en moyenne — avancer sans s'arrêter. Questions rapides et sûres : Q1, Q3–Q5, Q14–Q17, Q25–Q27, Q33–Q36. Pour les Q20 et Q24, relever sur la figure 2 les arêtes parallèles et suivre leur multiplicité après chaque contraction.

## Partie I — Palindromes

Cette partie fait enchaîner un algorithme naïf (Q1–Q2), la programmation dynamique (Q3–Q5), l'astuce du mot transformé $u^{\#}$ (Q6–Q9), puis l'algorithme de Manacher et son analyse linéaire (Q10–Q13). **Rappels de cours** : le miroir $\bar u$ de $u = u_0\cdots u_{n-1}$ est $u_{n-1}\cdots u_0$ ;
$u$ est un palindrome ssi $u = \bar u$ (le mot vide est exclu ici) ; un facteur de $u$ est un mot $u[i,j] = u_i\cdots u_{j-1}$ avec $0 \le i < j \le |u|$ ; complexité au pire cas = nombre d'opérations élémentaires maximal en fonction de la taille de l'entrée ; principe de la programmation dynamique : définir un tableau de sous-problèmes (ici les intervalles), les initialiser, puis les remplir par tailles croissantes grâce à une relation de récurrence.

### Q1
> [!INDICATION]
> Lister tous les facteurs $u[i,j]$ de `babb` (il y en a $\frac{4\times5}{2} = 10$), par longueur croissante, et comparer chacun à son miroir.

> [!INDICATION]
> Les lettres seules sont toujours des palindromes ; pour les longueurs 2, 3, 4, comparer première et dernière lettre, puis examiner l'intérieur s'il est non vide.

#### Solution
Facteurs de $u = b\,a\,b\,b$ : longueur 1 : $b$, $a$, $b$, $b$ (4 palindromes) ;
longueur 2 : $ba$ non, $ab$ non, $bb$ oui (1) ; longueur 3 : $bab$ oui, $abb$ non (1) ; longueur 4 : $babb$ non (0).

$$\boxed{6 \text{ palindromes}}$$

> [!METHODE]
> Pour compter les palindromes d'un petit mot : énumérer les facteurs par longueur croissante et tester $u[i,j] = \overline{u[i,j]}$, c'est-à-dire $u_{i+m} = u_{j-1-m}$ pour $0 \le m < j-i$.

### Q2
> [!INDICATION]
> Compter les comparaisons élémentaires de la boucle la plus interne ; quel mot rend tous les facteurs palindromes, de sorte que la boucle interne aille toujours à son terme ?

#### Solution
Posons $n=|u|$. Trois boucles imbriquées ($i$, $j$, $k$), chaque comparaison en $O(1)$ : coût au pire $O(|u|^3)$.
Le pire cas est atteint pour $u = a^n$ : $\sum_{0 \le i < j < n}(j-i) = \frac{n(n-1)(n+1)}{6}$ comparaisons.

$$\boxed{\Theta(|u|^3)}$$

L'algorithme imprimé omet les facteurs se terminant en $u_{n-1}$ et compte à tort les couples $j\le i$ dont la boucle interne est vide.
Pour obtenir le bon décompte, il faut faire varier $j$ de $i+1$ à $n$ et comparer $u_k$ à $u_{i+j-1-k}$. Ces corrections conservent la complexité cubique.

> [!PIEGE]
> Ne pas répondre $O(n^2)$ : la boucle interne sur $k$ dépend de $i$ et $j$, il y a bien trois degrés de liberté.

### Q3
> [!INDICATION]
> Écrire la définition « $u[i,j]$ égale son miroir » en séparant la première lettre, la dernière, et le bloc central.

#### Solution
Une lettre seule est toujours un palindrome. Un facteur de longueur 2 est un palindrome si et seulement si ses deux lettres sont égales. Son intérieur est vide, donc exclu par la définition 2. Pour $j-i\ge 3$, la lecture en sens inverse échange les extrémités et renverse le facteur intérieur. On obtient donc

$$u[i,j] \text{ palindrome} \iff u_i = u_{j-1} \text{ et } u[i+1,\,j-1] \text{ palindrome}$$

### Q4
> [!INDICATION]
> Traduire la condition de Q3 en termes de $P[i][j]$ ; quelles initialisations faut-il pour que la récurrence fonctionne dès la longueur 2 ?

#### Solution
Toute lettre seule donne $P[i][i+1]=\text{True}$. On pose par convention $P[i][i]=\text{True}$ pour que le test à la longueur 2 se réduise à l'égalité des lettres. Cette diagonale auxiliaire reste exclue du décompte. Pour $j\ge i+2$, la Q3 donne

$$P[i][j] = \bigl(u_i = u_{j-1}\bigr) \wedge P[i+1][j-1]$$

### Q5
> [!INDICATION]
> Remplir $P$ par longueurs de facteurs croissantes (ainsi $P[i+1][j-1]$ est déjà calculé quand on calcule $P[i][j]$), puis compter les `True` avec $i < j$. Évaluer le nombre de cases remplies.

#### Solution
```
n = |u|
P = tableau (n+1) x (n+1) de booléens
pour i = 0 à n faire P[i][i] = True
pour i = 0 à n-1 faire P[i][i+1] = True
pour lg = 2 à n faire
    pour i = 0 à n-lg faire
        j = i+lg
        P[i][j] = (u[i] = u[j-1]) et P[i+1][j-1]
nb = 0
pour i = 0 à n-1 faire
    pour j = i+1 à n faire
        si P[i][j] alors nb = nb+1
retourner nb
```

Remplissage : $\sum_{lg=2}^{n}(n-lg+1) = O(n^2)$ ; décompte final $O(n^2)$ ; mémoire $O(n^2)$ :

$$\boxed{O(|u|^2) \text{ en temps et en mémoire}}$$

> [!METHODE]
> Programmation dynamique sur les intervalles : toujours remplir par **longueurs croissantes**, pour que les sous-intervalles soient déjà résolus.

### Q6
> [!INDICATION]
> Dans $u^{\#}$, quelle est la parité de la position des # et celle des lettres ? Examiner les deux caractères centraux d'un facteur de longueur paire.

#### Solution
$u^{\#} = \#\,u_0\,\#\,u_1\,\#\cdots\#\,u_{n-1}\,\#$ : positions paires = #, positions impaires = lettres. Un facteur de longueur paire $2m$ commençant en $p$ a ses deux caractères centraux aux positions $p+m-1$ et $p+m$, d'indices consécutifs donc de parités différentes : l'un est un #, l'autre une lettre, distincts car $\# \notin \Sigma$.

$$\boxed{\text{tout palindrome de } u^{\#} \text{ est de longueur impaire}}$$

### Q7
> [!INDICATION]
> Quelle est la position de la lettre $u_m$ dans $u^{\#}$ ? Écrire les deux facteurs de $u^{\#}$ centrés sur la lettre du milieu de $v$ : sans les # extérieurs, puis avec.

#### Solution
La lettre $u_m$ est à la position $2m+1$ de $u^{\#}$.
Pour $v = u[i,\,i+2k+1]$, les deux palindromes de $u^{\#}$ correspondants sont $u^{\#}[2i+1,\,2i+4k+2]$ (longueur $4k+1$)
et $u^{\#}[2i,\,2i+4k+3]$ (longueur $4k+3$), centrés sur la lettre $u_{i+k}$ (position $2i+2k+1$). Ce sont des palindromes car $v$ en est un et les # ajoutés sont symétriques.

### Q8
> [!INDICATION]
> Même démarche, mais le centre de $v$ tombe entre deux lettres : c'est un # de $u^{\#}$. Quels indices de $u^{\#}$ encadrent $v$ ?

#### Solution
Pour $v = u[i,\,i+2k]$ ($k \ge 1$),
les deux palindromes de $u^{\#}$ correspondants sont $u^{\#}[2i+1,\,2i+4k]$ (longueur $4k-1$) et $u^{\#}[2i,\,2i+4k+1]$ (longueur $4k+1$),
centrés sur le # de position $2i+2k$ (entre $u_{i+k-1}$ et $u_{i+k}$).

> [!PIEGE]
> Ne pas écrire « $v$ et $\#v\#$ » comme facteurs de $u^{\#}$ : dans $u^{\#}$ les lettres de $v$ sont **séparées par des #** ;
> en posant $j=i+2k$, le facteur bordé est $\#\,u_i\,\#\,u_{i+1}\,\#\cdots\#\,u_{j-1}\,\#$.

### Q9
> [!INDICATION]
> Q6–Q8 établissent une correspondance entre palindromes de $u$ et palindromes de $u^{\#}$ : laquelle, et combien de palindromes de $u^{\#}$ par palindrome de $u$ ? En déduire la stratégie.

#### Solution
Stratégie : construire $u^{\#}$ ; chercher tous les palindromes de $u^{\#}$ (tous impairs, centrés sur l'un des $2n+1$ caractères de $u^{\#}$) en développant autour de chaque centre ; ôter les # de chacun. Chaque palindrome de $u$ est obtenu exactement deux fois (Q7–Q8), et les seuls palindromes de $u^{\#}$ qui ne donnent rien sont les # isolés (mot vide exclu).

### Q10
> [!INDICATION]
> Tout palindrome impair a un unique centre, une lettre de $u$. Pour chaque centre $i$, combien de palindromes impairs centrés en $i$ ? Les compter en développant tant que les caractères symétriques sont égaux. Quel mot maximise le travail total ?

#### Solution
```
nb = 0
pour i = 0 à |u|-1 faire
    r = 0
    tant que i-r >= 0 et i+r < |u| et u[i-r] = u[i+r] faire
        nb = nb + 1
        r = r + 1
retourner nb
```

Chaque palindrome impair est compté une seule fois, à son centre et à son rayon. On admet le rayon zéro pour une lettre seule, comme dans l'exemple de la définition 3. Pour $u=a^n$, tous les facteurs de longueur impaire sont palindromes, ce qui maximise le nombre de succès. Pour chaque longueur $2h+1\le n$, il y a $n-2h$ départs possibles. La somme des termes de cette progression arithmétique vaut

$$\sum_{h=0}^{\lfloor(n-1)/2\rfloor}(n-2h)=\left\lfloor\frac{(n+1)^2}{4}\right\rfloor.$$

Il reste au plus un test infructueux par centre.

$$\boxed{\Theta(|u|^2) \text{ au pire des cas}}$$

### Q11
> [!INDICATION]
> Utiliser le grand palindrome $P$ centré en $i$ et sa symétrie : le symétrique d'un palindrome inclus dans $P$ est un palindrome. Distinguer selon que le palindrome centré en $i-j$ reste à l'intérieur de $P$, atteint son bord gauche ou le dépasse. Quand a-t-on égalité ?

#### Solution
Notons $R=\hat\rho_i$ et $P=u[i-R,i+R+1]$. Posons $a=\hat\rho_{i-j}$, $d=R-j$ et $r=\min(a,d)$.

Le facteur de rayon $r$ centré en $i-j$ est un palindrome puisqu'il est concentrique à celui de rayon $a$.
Il est inclus dans $P$ puisque $j+r\le R$. Par symétrie de $P$, son reflet est le même palindrome centré en $i+j$. Ainsi

$$\hat\rho_{i+j} \ge \min(\hat\rho_i - j,\, \hat\rho_{i-j})$$

**Condition d'égalité.** Trois cas se présentent.

- Si $a<d$, étendre le palindrome de centre $i+j$ d'un cran resterait dans $P$. Par réflexion, on pourrait aussi étendre celui de centre $i-j$, ce qui contredirait la maximalité de $a$. Il y a donc égalité.
- Si $a>d$, la symétrie autour de $i-j$ donne $u_{i-R-1}=u_{i+R-2j+1}$.
  Par symétrie dans $P$, cette dernière lettre vaut $u_{i-R+2j-1}$. Une extension en $i+j$ l'égalerait à $u_{i+R+1}$ et prolongerait ainsi $P$, ce qui est impossible. Il y a encore égalité.
- Si $a=d$, il y a égalité exactement quand l'extension au rayon $d+1$ échoue, donc quand $i+R+1=n$ ou, si cet indice existe, $u_{i-R+2j-1}\ne u_{i+R+1}$.

> [!METHODE]
> C'est le cœur de Manacher : la symétrie d'un palindrome connu évite de retester les positions déjà couvertes ; c'est ce qui rend l'algorithme linéaire (Q13).

### Q12
> [!INDICATION]
> Appliquer l'algorithme 2 à $u^{\#}$ plutôt qu'à $u$ : combien de palindromes de $u^{\#}$ sont centrés en $i$ ? Combien de palindromes de $u^{\#}$ correspondent à chaque palindrome de $u$, et lesquels ne correspondent à rien ?

#### Solution
Sur $u^{\#}$ (longueur $2n+1$), le nombre de palindromes centrés en $i$ vaut $T[i]+1$ (rayons $0$ à $T[i]$).
Chaque palindrome de $u$ correspond à exactement deux palindromes de $u^{\#}$ (Q7–Q8) ; les seuls palindromes de $u^{\#}$ sans correspondant sont les $n+1$ # isolés. Donc :

$$\sum_{i=0}^{2n} \bigl(T[i]+1\bigr) = 2\,\text{nb pal}(u) + (n+1)$$

$$\boxed{\text{nb pal}(u) = \frac{1}{2}\left(\sum_{i=0}^{2n} \bigl(T[i]+1\bigr) - (n+1)\right)}$$

> [!PIEGE]
> Ne pas oublier la correction des $n+1$ # isolés (le mot vide n'est pas un palindrome ici) ; ne pas diviser bêtement par 2.

### Q13
> [!INDICATION]
> Montrer que chaque succès de la boucle `tant que` fait augmenter strictement la quantité $k + T[k]$, et que celle-ci reste bornée par $|u|-1$ ; en déduire le nombre total de succès.

#### Solution
Pour un mot non vide, suivons le bord droit $B=k+T[k]$, initialement nul. Au début du traitement de $i$, les rayons des centres précédents sont exacts, car la Q11 donne un rayon initial valide et la boucle l'étend jusqu'au premier échec.

- Si $i>B$, le premier succès porte le bord à $i+1>B$.
- Si $i\le B$, on initialise $T[i]$ au minimum de $T[2k-i]$ et de $B-i$. Si $T[i]<B-i$, la Q11 garantit que le rayon est déjà maximal. Sinon, le premier succès éventuel porte le bord à $B+1$.

À chaque succès, $k$ devient $i$ et les succès suivants au même centre augmentent le bord de 1. Le bord croît donc d'au moins 1 par succès sans dépasser $|u|-1$. Il y a au plus $|u|-1$ succès et un seul test d'arrêt par centre. L'initialisation et le reste du parcours sont linéaires.

$$\boxed{O(|u|) \text{ en temps, } O(|u|) \text{ en mémoire}}$$

#### Compléments de cours — Partie I (palindromes, programmation dynamique, Manacher)

**Miroir et palindrome.** $\bar u = u_{n-1}\cdots u_0$ ; un mot non vide $u$ est un palindrome si et seulement si $u=\bar u$.
Facteurs : $u[i,j] = u_i\cdots u_{j-1}$, $0 \le i < j \le n$. Pour deux lettres, on teste leur égalité. Dès la longueur 3, un palindrome se caractérise par $u_i = u_{j-1}$ et $u[i+1,j-1]$ palindrome (Q3).

**Programmation dynamique sur les intervalles.** Tableau $P[i][j]$ = « $u[i,j]$ est un palindrome » ; diagonale auxiliaire et intervalles de longueur 1 initialisés à vrai ; récurrence $P[i][j] = (u_i = u_{j-1}) \wedge P[i+1][j-1]$ ; remplissage par **longueurs croissantes** ; coût $O(n^2)$ (Q4–Q5), contre $\Theta(n^3)$ pour le décompte naïf (Q2).

**Transformation $u^{\#}$.** En insérant # entre les lettres et aux extrémités, tout palindrome de $u^{\#}$ est impair (Q6) : les palindromes pairs de $u$ deviennent des palindromes centrés sur un # de $u^{\#}$. Chaque palindrome de $u$ donne exactement deux palindromes de $u^{\#}$ (Q7–Q8).

**Rayon et algorithme de Manacher.** Palindrome centré en $i$ de rayon $\rho$ : $u[i-\rho,\,i+\rho+1]$ palindrome (conditions de bord Q10). Lemme de symétrie (Q11) : $\hat\rho_{i+j} \ge \min(\hat\rho_i - j, \hat\rho_{i-j})$, avec égalité si le palindrome miroir est strictement intérieur.
Conséquence : la boucle d'extension de l'algorithme 2 réussit au total $O(n)$ fois, d'où une complexité **linéaire** $O(n)$ (Q13), et le décompte $\text{nb pal}(u) = \frac{1}{2}(\sum_i (T[i]+1) - (n+1))$ sur $u^{\#}$ (Q12).

## Partie II — Traversée de rivière

Cette partie modélise le gué par un tableau (`1` = randonneur de gauche allant vers la droite, `2` = de droite allant vers la gauche, `0` = caillou libre) et demande des fonctions OCaml de test (Q14–Q17), une fonction de transition (Q18), puis la résolution par exploration du graphe des états (Q19). **Rappels de cours** : en OCaml, `Array.length`, `Array.copy`, l'accès `c.(i)`, la mutation `c.(i) <- v`, les boucles `for i = a to b do ... done`, la récursivité terminale ; `List.init n (fun _ -> v)` construit une liste de $n$ valeurs $v$ ; l'égalité structurelle `=` sur les tableaux compare le contenu (utile pour reconnaître l'état final) ; le **parcours en largeur** (BFS) sur un graphe d'états, avec liste des états visités, donne un chemin de longueur minimale.

### Q14
> [!INDICATION]
> Parcourir le tableau jusqu'à trouver la case contenant 0 ; OCaml : boucle `for` avec une référence, ou fonction récursive.

#### Solution
```ocaml
let caillou_vide c =
  let rec cherche i =
    if c.(i) = 0 then i else cherche (i + 1)
  in
  cherche 0
```

### Q15
> [!INDICATION]
> Copier le tableau (`Array.copy`), puis échanger les contenus des cases `i` et `j` dans la copie ; le tableau initial ne doit pas être modifié.

#### Solution
```ocaml
let echange c i j =
  let c' = Array.copy c in
  c'.(i) <- c.(j);
  c'.(j) <- c.(i);
  c'
```

> [!PIEGE]
> Ne pas oublier la copie : `c.(i) <- c.(j); c.(j) <- c.(i)` sur le tableau initial écraserait une valeur avant de la réutiliser et modifierait l'entrée.

### Q16
> [!INDICATION]
> Un randonneur de gauche avance s'il y a un motif `1 0` adjacent (1 en i, 0 en i+1). Parcourir les positions et tester.

#### Solution
```ocaml
let randonneurG_avance c =
  let n = Array.length c in
  let trouve = ref false in
  for i = 0 to n - 2 do
    if c.(i) = 1 && c.(i + 1) = 0 then trouve := true
  done;
  !trouve
```

### Q17
> [!INDICATION]
> Un saut de gauche correspond au motif `1 x 0` avec $x \ne 0$ (le randonneur survolé peut être un 1 ou un 2) ; l'atterrissage est deux cases plus loin.

#### Solution
```ocaml
let randonneurG_saute c =
  let n = Array.length c in
  let trouve = ref false in
  for i = 0 to n - 3 do
    if c.(i) = 1 && c.(i + 1) <> 0 && c.(i + 2) = 0 then trouve := true
  done;
  !trouve
```

### Q18
> [!INDICATION]
> Quatre motifs à tester : avance/saut × gauche/droite. Chaque motif trouvé produit un nouvel état, obtenu en échangeant les deux cailloux concernés (avance : cases i et i+1 ; saut : cases i et i+2). Retourner la liste de tous ces états.

#### Solution
```ocaml
let mouvement_chemin c =
  let n = Array.length c in
  let res = ref [] in
  let ajoute i j = res := echange c i j :: !res in
  (* (i) avance d'un randonneur de gauche : 1 0 -> 0 1 *)
  for i = 0 to n - 2 do
    if c.(i) = 1 && c.(i + 1) = 0 then ajoute i (i + 1)
  done;
  (* (ii) avance d'un randonneur de droite : 0 2 -> 2 0 *)
  for i = 0 to n - 2 do
    if c.(i) = 0 && c.(i + 1) = 2 then ajoute i (i + 1)
  done;
  (* (iii) saut d'un randonneur de gauche : 1 x 0 -> 0 x 1 *)
  for i = 0 to n - 3 do
    if c.(i) = 1 && c.(i + 1) <> 0 && c.(i + 2) = 0 then ajoute i (i + 2)
  done;
  (* (iv) saut d'un randonneur de droite : 0 x 2 -> 2 x 0 *)
  for i = 0 to n - 3 do
    if c.(i) = 0 && c.(i + 1) <> 0 && c.(i + 2) = 2 then ajoute i (i + 2)
  done;
  !res
```

> [!METHODE]
> La fonction `ajoute i j` crée un état avec `echange c i j` et l'insère en tête de `!res`. On peut alors se concentrer sur les quatre motifs.

### Q19
> [!INDICATION]
> Construire l'état initial $[1;\dots;1;0;2;\dots;2]$ et l'état final. Dans le graphe des états, chaque arc correspond à un mouvement. Comment explorer les états par nombre croissant de coups ?

> [!INDICATION]
> File de couples (état, profondeur) ; l'égalité `=` d'OCaml compare structurellement les tableaux, elle reconnaît l'état final.

#### Solution
L'appel `passage nG nD` impose deux arguments, alors que la signature imprimée `int -> int` n'en prévoit qu'un. On choisit `passage : int -> int -> int` pour renvoyer le **nombre minimal de coups**.

Dans le code, `List.exists f l` teste si au moins un élément de `l` vérifie `f` et `List.map f l` applique `f` à chaque élément en conservant l'ordre. L'égalité `=` compare les contenus des tableaux.

```ocaml
let passage nG nD =
  let etat gauche vide droite =
    let c = Array.make (nG + nD + 1) droite in
    for i = 0 to vide - 1 do c.(i) <- gauche done;
    c.(vide) <- 0;
    c
  in
  let depart = etat 1 nG 2 in
  let arrivee = etat 2 nD 1 in
  let rec bfs visites file =
    match file with
    | [] -> failwith "pas de solution"
    | (c, p) :: reste ->
        if c = arrivee then p
        else if List.exists (fun v -> v = c) visites then bfs visites reste
        else bfs (c :: visites)
               (reste @ List.map (fun c' -> (c', p + 1)) (mouvement_chemin c))
  in
  bfs [] [ (depart, 0) ]
```

Le parcours en largeur ajoute les successeurs de Q18 en fin de file, à la profondeur suivante. Les états sortent donc par profondeur croissante. Chaque état n'est développé qu'une fois, ce qui assure la terminaison sur ce graphe fini. La première arrivée donne la distance minimale.

Pour deux groupes non vides, une traversée réussie ne comporte aucun saut au-dessus d'un coéquipier. En effet, juste avant un saut de type `110 → 011`, aucun `2` ne peut être à gauche des deux `1` concernés. En remontant les coups, le vide reste à leur droite, car ces deux `1` ne peuvent reculer vers le vide et aucun saut ne franchit deux personnes. Les deux `1` restent donc fixes en remontant jusqu'au départ, où tous les `2` sont à leur droite. Aucun `2` n'a pu franchir ce bloc avant le saut. Après celui-ci, le vide reste bloqué à gauche de ces deux `1`, ce qui empêche les `2` de passer. Le cas opposé est symétrique.

Chaque paire de camps opposés inverse son ordre exactement une fois, soit $n_G n_D$ sauts. Le déplacement total est $n_G(n_D+1)+n_D(n_G+1)$ cases. En retirant deux cases par saut, il reste $n_G+n_D$ avances. Pour l'exemple, une traversée est

```text
111022 → 110122 → 112102 → 112120 → 112021 → 102121
       → 012121 → 210121 → 212101 → 212011 → 202111 → 220111
```

$$\boxed{\text{passage } 3\ 2 = 3\times2 + 3 + 2 = 11}$$

#### Compléments de cours — Partie II (tableaux OCaml, parcours en largeur)

**Tableaux OCaml.** `Array.length c`, `Array.copy c`, accès `c.(i)`, mutation `c.(i) <- v`, boucle `for i = a to b do ... done`, référence `ref`/`!`/` :=` pour les accumulateurs. L'égalité `=` est structurelle : deux tableaux de même contenu sont égaux (utile pour comparer des états).

**Construction des états.** `Array.make n v` crée un tableau de $n$ cases initialisées à `v`. L'opérateur `@` concatène deux listes et permet ici d'ajouter les voisins en fin de file.

**Parcours en largeur (BFS).** Pour trouver un plus court chemin dans un graphe non pondéré : file de sommets avec leur profondeur, ensemble des sommets visités, on développe les voisins de chaque sommet dans l'ordre d'arrivée. Ici le graphe est implicite : les voisins d'un état sont donnés par `mouvement_chemin`. Le BFS garantit que la première fois qu'on atteint l'état final, la profondeur est minimale.

## Partie III — Calcul d'une coupe minimum d'un graphe

Cette partie introduit la contraction d'arêtes (III.1, Q20–Q23), l'algorithme de Karger et l'analyse de sa probabilité de succès (III.2, Q24–Q29), l'amplification (III.3, Q30–Q32), puis l'implémentation en C avec Union-Find (III.4, Q33–Q37). **Rappels de cours** : multigraphe non orienté sans boucles, coupe = partition non triviale $(S_1, S_2)$ de $S$, taille = nombre d'arêtes entre $S_1$ et $S_2$ (multiplicités comprises) ;
degré $d(s)$, lemme des poignées de main $\sum_s d(s) = 2|A|$ ; probabilité uniforme sur les arêtes, probabilités conditionnelles et essais indépendants, inégalité $1 + x \le e^x$ ; structure **Union-Find** (Trouver avec compression de chemin, Unir par rang) en temps amorti quasi constant $O(\alpha(n))$ ; algorithme **Monte Carlo** (temps borné, réponse possiblement fausse) vs **Las Vegas** (toujours juste, temps aléatoire).

**III.1 — Contraction d'arête.** Fusionner les extrémités $s,t$ d'une arête en un supersommet $(st)$, rebrancher toutes les arêtes incidentes (avec multiplicité), supprimer les arêtes entre $s$ et $t$ (devenues des boucles).

### Q20
> [!INDICATION]
> Appliquer la définition de la contraction à l'arête $(s_5, s_6)$ : quels sommets restent, quelles arêtes vers le nouveau supersommet, que deviennent les arêtes entre $s_5$ et $s_6$ ?

#### Solution
Posons $x=(s_5s_6)$. Les sommets sont $s_1,s_2,s_3,s_4,x$. D'après la figure 2, les deux arêtes entre $s_5$ et $s_6$ disparaissent. Les deux arêtes issues de $s_3$ deviennent parallèles. Le graphe contracté a donc **six arêtes**, énumérées avec leurs multiplicités.

$$\boxed{(s_1,s_4),\ (s_1,x),\ (s_4,x),\ (s_2,x),\ (s_3,x),\ (s_3,x)}$$

### Q21
> [!INDICATION]
> Récurrence sur le nombre de contractions formant le supersommet $u$ : à la dernière contraction, une arête de $G_0$ entre les deux morceaux a été contractée ; conclure en concaténant.

#### Solution
Raisonnons par récurrence sur le nombre de contractions. Au départ, chaque bloc est un singleton et le chemin trivial convient. Une contraction ne change pas les blocs autres que les deux blocs fusionnés $S_{u_1}$ et $S_{u_2}$.

Si $s$ et $t$ sont dans le même ancien bloc, le chemin fourni par l'hypothèse de récurrence convient encore. Sinon, quitte à échanger les indices, $s\in S_{u_1}$ et $t\in S_{u_2}$.
Chaque contraction conserve l'origine des arêtes restantes en remplaçant seulement leurs extrémités. L'arête choisie entre $u_1$ et $u_2$ provient donc d'une arête $(s',t')$ de $G_0$ joignant ces blocs.

Par récurrence, on relie $s$ à $s'$ dans le premier bloc et $t'$ à $t$ dans le second par des chemins d'arêtes déjà contractées. On les concatène avec $(s',t')$, qui vient d'être contractée. On obtient le chemin demandé dans $G_0$.

### Q22
> [!INDICATION]
> Toute coupe de $G/st$ se « relève » en une coupe de $G$ en plaçant $s$ et $t$ du côté du supersommet : comparer les arêtes qui traversent des deux côtés.

#### Solution
Pour les Q22 et Q23, on suppose $|S|\ge 3$ afin que le graphe contracté admette encore une coupe.

Soit $(S_1', S_2')$ une coupe de $G/st$.
En plaçant $s$ et $t$ du même côté que $(st)$, on obtient une coupe $(S_1, S_2)$ de $G$ ;
les arêtes de $G$ traversant $(S_1, S_2)$ correspondent bijectivement aux arêtes de $G/st$ traversant $(S_1', S_2')$ (les arêtes $s$–$t$ deviennent des boucles, qui ne traversent rien).
Toute coupe de $G/st$ a donc même taille qu'une coupe de $G$ :

$$\boxed{\text{taille min d'une coupe de } G/st \ \ge\ \text{taille min d'une coupe de } G}$$

### Q23
> [!INDICATION]
> Pour chaque sens de l'équivalence, examiner à quelle condition une coupe minimum de $G$ peut survivre à la fusion de $s$ et $t$. Utiliser le relèvement de Q22.

#### Solution
($\Leftarrow$) Supposons que $(s,t)$ appartienne à toutes les coupes minimum de $G$.
Une coupe min $C'$ de $G/st$ de taille égale à celle de $G$ se relève en une coupe min $C$
de $G$ avec $s,t$ du même côté, donc ne contenant pas $(s,t)$ — contradiction avec l'hypothèse. La Q22 exclut toute diminution. La taille minimum augmente donc strictement.

($\Rightarrow$) Si une coupe min $C$ de $G$ ne contient pas $(s,t)$,
alors $s,t$ sont du même côté et $C$ induit une coupe de $G/st$ de même taille ; avec Q22, les tailles min sont égales. Par contraposée, une augmentation stricte implique que $(s,t)$ appartient à toutes les coupes minimum de $G$.

$$\boxed{\text{stricte augmentation} \iff (s,t) \text{ appartient à toutes les coupes minimum de } G}$$

> [!METHODE]
> C'est ce résultat qui justifie Karger : tant qu'on ne contracte pas une arête de **toutes** les coupes min, une coupe min survit.

**III.2 — Algorithme de Karger.** Tant qu'il reste plus de 2 sommets, tirer une arête uniformément et la contracter ; la coupe entre les deux derniers supersommets est renvoyée.

Pour Karger, on suppose $G$ **connexe** et $n=|S|\ge 2$. On identifie les coupes qui ne diffèrent que par l'ordre des deux parts. Comme l'indique le texte, l'algorithme 3 s'arrête dès qu'il reste deux sommets. Il faut donc effectuer $n-2$ contractions, sans exécuter le corps de boucle à l'indice 2.

### Q24
> [!INDICATION]
> Enchaîner mécaniquement les quatre contractions de l'énoncé et noter les supersommets obtenus ; à la fin, la coupe renvoyée est le partage entre les deux derniers supersommets.

> [!INDICATION]
> Compter les arêtes entre les deux derniers blocs. Pour tester la minimalité, chercher dans le graphe initial un sommet de petit degré et l'isoler.

#### Solution
Avec $x=(s_5s_6)$ comme en Q20, posons $y=(x s_2)$, $z=(s_1s_4)$ et $w=(y s_3)$. Voici chaque graphe contracté. Le symbole $\times 2$ indique deux arêtes parallèles.

$$
\begin{array}{ccl}
\text{Contraction} & \text{Sommets restants} & \text{Arêtes restantes}\\
\hline
(s_5,s_6) & s_1,s_2,s_3,s_4,x & (s_1,s_4), (s_1,x), (s_4,x), (s_2,x), (s_3,x)\times 2\\
(x,s_2) & s_1,s_3,s_4,y & (s_1,s_4), (s_1,y), (s_4,y), (s_3,y)\times 2\\
(s_1,s_4) & s_3,y,z & (z,y)\times 2, (s_3,y)\times 2\\
(y,s_3) & z,w & (z,w)\times 2
\end{array}
$$

Les deux derniers sommets donnent la coupe

$$\boxed{\bigl(\{s_1, s_4\},\ \{s_2, s_3, s_5, s_6\}\bigr)}$$

Elle a **taille 2** car les arêtes $(s_1,s_5)$ et $(s_4,s_5)$ la traversent. Elle **n'est pas minimum**. Isoler $s_2$ ne coupe que $(s_2,s_6)$, et la connexité exclut une coupe de taille nulle. Le minimum vaut donc **1**.

### Q25
> [!INDICATION]
> Compter combien de fois chaque arête apparaît quand on somme les degrés : une extrémité chez chaque sommet.

#### Solution
Chaque arête $(s,t)$ contribue 1 à $d(s)$ et 1 à $d(t)$ ; chaque arête (même parallèle) est comptée exactement deux fois :

$$\boxed{\sum_{s \in S} d(s) = 2|A|}$$

### Q26
> [!INDICATION]
> Le degré moyen vaut $2|A|/|S|$ (Q25) ; il existe donc un sommet de degré $\le$ la moyenne. Quelle coupe a pour taille le degré d'un sommet ?

#### Solution
Il existe $s_0$ avec $d(s_0) \le \frac{2|A|}{|S|}$. La coupe singleton $(\{s_0\}, S \setminus \{s_0\})$ a pour taille $d(s_0)$ ; une coupe minimum étant minimale :

$$\boxed{|C_{\min}| \le \frac{2|A|}{|S|}}$$

### Q27
> [!INDICATION]
> Probabilité uniforme sur les $|A|$ arêtes ; les arêtes traversant $C$ sont $|C| = |C_{\min}|$ ; conclure avec Q26.

#### Solution
Le tirage est uniforme parmi les $|A|$ arêtes, dont $|C|$ traversent la coupe minimum. La Q26 donne donc

$$\boxed{P(\text{l'arête tirée traverse } C) = \frac{|C|}{|A|} \le \frac{2}{|S|}}$$

La borne est atteinte sur un cycle de $n\ge 3$ sommets. Une coupe y traverse au moins deux arêtes car il faut changer de part puis revenir à la part de départ. Isoler un sommet suffit pour atteindre deux arêtes sur les $n$ du cycle. Pour $n=2$, toutes les arêtes traversent l'unique coupe.

### Q28
> [!INDICATION]
> Supposer que les premières contractions ont épargné $C$. Pourquoi reste-t-elle minimum d'après la Q22 ? Appliquer la Q27 au graphe courant et multiplier les probabilités conditionnelles de survie.

#### Solution
Fixons une suite de contractions qui a épargné $C$ jusqu'au graphe $G_i$ à $i$ sommets et d'ensemble d'arêtes $A_i$.
Chaque supersommet est tout entier dans une part de $C$, qui reste donc une coupe de taille $|C|$. Par Q22, la taille minimum ne peut avoir diminué. La coupe $C$ reste ainsi minimum.

D'après Q27, la probabilité conditionnelle de tirer maintenant une arête de $C$ vaut $|C|/|A_i|\le 2/i$. La probabilité de l'éviter est donc au moins $(i-2)/i$ pour chaque historique qui l'a préservée. Cette borne reste valable en conditionnant seulement par la survie de $C$ jusque-là.

À deux sommets, la coupe est $C$ exactement si elle a survécu à toutes les étapes. La formule des probabilités composées donne

$$
\begin{aligned}
P(\text{Karger renvoie } C)&\ge \prod_{i=3}^{n} \frac{i-2}{i}\\
&=\frac{2(n-2)!}{n!}.
\end{aligned}
$$

$$\boxed{P \ge \frac{2}{|S|(|S|-1)}}$$

> [!METHODE]
> Produit télescopique : $\prod_{i=3}^{n}\frac{i-2}{i} = \frac{2}{n(n-1)}$ — les termes intermédiaires se simplifient deux à deux.

### Q29
> [!INDICATION]
> L'algorithme renvoie exactement une coupe : les événements « renvoie $C$ » sont disjoints, donc leurs probabilités somment à $\le 1$. Combien de coupes min $m$, chacune de probabilité $\ge \frac{2}{|S|(|S|-1)}$ ?

#### Solution
Notons $m$ le nombre de coupes minimum. Les événements « renvoyer $C$ » sont deux à deux disjoints puisque chaque exécution renvoie une seule coupe. En sommant la minoration de Q28, on obtient

$$m \cdot \frac{2}{|S|(|S|-1)} \le \sum_{C \text{ min}} P(\text{renvoie } C) \le 1$$

$$\boxed{m \le \frac{|S|(|S|-1)}{2}}$$

L'hypothèse de connexité manque dans l'énoncé. Sans elle, Karger peut manquer d'arêtes avant d'atteindre deux sommets. Par exemple, cinq sommets isolés admettent $(2^5-2)/2=15$ coupes, toutes de taille nulle, alors que la borne annoncée vaut 10.

**III.3 — Amplification.** On exécute $N$ fois Karger et on garde la plus petite coupe trouvée.

### Q30
> [!INDICATION]
> Distinguer la probabilité de trouver une coupe minimum fixée de celle d'en trouver une quelconque. Quand les $N$ essais indépendants échouent-ils tous ?

> [!INDICATION]
> Pour discuter le mot « maximale », examiner le cas d'égalité dans la Q26, puis modifier légèrement les multiplicités de deux côtés d'un cycle.

#### Solution
Posons $p=2/[n(n-1)]$ et notons $q$ la probabilité qu'une exécution renvoie une coupe minimum quelconque. La Q28 donne $q\ge p$. Les $N\ge 1$ exécutions indépendantes repartent du graphe initial. L'algorithme amplifié échoue exactement si toutes échouent, donc

$$\boxed{P(\text{échec total})=(1-q)^N\le (1-p)^N}$$

Pour $n=2$, l'échec est impossible. Pour $n\ge 3$, le « maximum » de l'énoncé est une **borne supérieure non atteinte** sur les multigraphes connexes à $n$ sommets.

- S'il y a plusieurs coupes minimum, la Q29 donne $q\ge 2p$ par disjonction.
- Si la coupe minimum est unique, au moins une coupe isolant un sommet est plus grande. Le degré moyen est donc strictement supérieur à la taille minimum. La majoration de Q27 est stricte au premier tirage, d'où $q>p$ par le produit de Q28.

Pour approcher la borne, prenons un cycle de $n$ sommets avec $k\ge 1$ arêtes parallèles sur deux côtés choisis et $k+1$ sur chacun des autres. Toute coupe traverse au moins deux côtés. L'unique minimum, de taille $2k$, sépare les deux chemins obtenus en retirant les deux côtés choisis.

Tant que cette coupe survit, il reste à $i\ge 3$ sommets les deux côtés de multiplicité $k$ et $i-2$ de multiplicité $k+1$. On a donc

$$
\begin{aligned}
q&=\prod_{i=3}^{n}\frac{(i-2)(k+1)}{2k+(i-2)(k+1)}\\
&\xrightarrow[k\to\infty]{}\prod_{i=3}^{n}\frac{i-2}{i}=p.
\end{aligned}
$$

La probabilité d'échec tend bien vers $(1-p)^N$.

### Q31
> [!INDICATION]
> Vérifier le signe de l'exposant en appliquant $1+x\le e^x$ au facteur d'échec. Comparer ensuite la borne d'échec à $N^{-c}$. Quelle est la valeur de la cible pour un seul essai ?

#### Solution
Le signe positif de l'exposant imprimé donne un minorant négatif, donc trivial. Pour obtenir le minorant utile, on applique la Q30 et l'inégalité $1-p<e^{-p}$, stricte car $p>0$.

$$P(\text{succès})\ge 1-(1-p)^N>1-e^{-2N/(n(n-1))}.$$

Pour $c>0$, la cible $1-1/N^c$ est donc strictement dépassée dès que $e^{-pN}\le N^{-c}$, soit

$$\frac{2N}{n(n-1)}\ge c\ln N.$$

Pour $N=1$, la cible vaut zéro et la probabilité de succès est positive par Q28. Le plus petit nombre d'essais demandé est donc

$$\boxed{N_{\min}=1}$$

Si l'on cherche un seuil à partir duquel cette garantie reste valable, la cible dépend elle-même de $N$. Pour $N\ge 3$, la fonction $x\mapsto x/\ln x$ est croissante sur $[3,+\infty[$ et tend vers l'infini.
Le premier entier $N\ge 3$ tel que $N/\ln N\ge A$, où $A=c\,n(n-1)/2$, fournit donc un seuil suffisant.

Pour $c$ fixé et $n$ assez grand, on a $\ln(A\ln A)>\ln A$ et $\ln(2A\ln A)<2\ln A$.
La condition $N\ge A\ln N$ échoue donc en $A\ln A$ et est satisfaite en $2A\ln A$. Ce seuil est d'ordre $n^2\ln n$.

### Q32
> [!INDICATION]
> Quelles sont les deux propriétés définissant Monte Carlo et Las Vegas ? Le temps d'exécution de Karger est-il borné ? La réponse est-elle toujours correcte ?

#### Solution
Les algorithmes 3 et 4 sont de type **Monte Carlo**. Avec un tirage uniforme élémentaire, ils effectuent respectivement $n-2$ et $N(n-2)$ contractions, donc leur temps est borné. La suite de choix de Q24 a une probabilité positive et produit une coupe non minimale. Elle peut se répéter lors des $N$ essais. Un algorithme de Las Vegas garantirait une réponse correcte à chaque terminaison.

**III.4 — Implémentation en C.** Le graphe est codé par sa liste d'arêtes ; les supersommets par une structure Union-Find (`Trouver` avec compression de chemin, `Unir` par rang, non à réécrire).

### Q33
> [!INDICATION]
> Deux `struct` : une arête = deux entiers ; un graphe = nombre de sommets, nombre d'arêtes, tableau d'arêtes (accès direct à `n` et `m`).

#### Solution
```c
typedef struct {
    int s;   /* première extrémité */
    int t;   /* deuxième extrémité */
} Arete;

typedef struct {
    int n;          /* nombre de sommets */
    int m;          /* nombre d'arêtes */
    Arete *aretes;  /* tableau des m arêtes */
} Graphe;
```

### Q34
> [!INDICATION]
> `Trouver` les supersommets des deux extrémités ; s'ils sont égaux, l'arête est une boucle : ne rien contracter (renvoyer 0) ; sinon `Unir` et renvoyer −1.

#### Solution
```c
int contracteArete(Graphe G, subset subsets[], Arete a) {
    int Su = Trouver(subsets, a.s);
    int Sv = Trouver(subsets, a.t);
    if (Su == Sv)
        return 0;              /* arête devenue boucle : pas de contraction */
    Unir(subsets, Su, Sv);
    return -1;                 /* contraction effectuée */
}
```

### Q35
> [!INDICATION]
> Parcourir toutes les arêtes du graphe initial : une arête traverse la coupe finale ssi ses extrémités sont dans des supersommets différents (`Trouver(s) != Trouver(t)`) ; les autres sont les boucles du graphe contracté.

#### Solution
```c
int compteAretesCoupe(Graphe G, subset subsets[]) {
    int compteur = 0;
    for (int i = 0; i < G.m; i = i + 1) {
        Arete a = G.aretes[i];
        if (Trouver(subsets, a.s) != Trouver(subsets, a.t))
            compteur = compteur + 1;
    }
    return compteur;
}
```

### Q36
> [!INDICATION]
> Tirer un indice parmi toutes les arêtes initiales. Comment utiliser le résultat de `contracteArete` pour compter les supersommets restants ? Pourquoi faut-il parfois rejeter des valeurs de `rand()` pour obtenir un indice uniforme ?

#### Solution
On suppose le graphe connexe, avec $n\ge 2$ sommets numérotés de $0$ à $n-1$ et $m$ arêtes. On modélise les appels à `rand()` par des tirages indépendants et uniformes entre 0 et `RAND_MAX` inclus. Un simple reste modulo $m$ est biaisé si $m$ ne divise pas `RAND_MAX + 1` et peut même rendre certains indices inaccessibles.

```c
#include <stdlib.h>

/* Indice uniforme entre 0 et m - 1, pour m > 0. */
int indice(int m) {
    int limite = RAND_MAX - RAND_MAX % 2;
    int i = m;
    while (i >= m) {  /* recommencer si l'indice est hors du tableau */
        i = 0;
        for (int k = m - 1; k > 0; k = k / 2) {
            int x = rand();
            while (x >= limite)
                x = rand();     /* garder un nombre pair de valeurs possibles */
            i = 2 * i + x % 2;  /* ajouter un bit uniforme */
        }
    }
    return i;
}

int kargerMinCut(Graphe G0) {
    int n = G0.n;
    subset *subsets = malloc(n * sizeof(subset));
    if (subsets == NULL)
        return -1;               /* échec d'allocation */
    for (int s = 0; s < n; s = s + 1) {
        subsets[s].parent = s;   /* supersommet initial : le sommet lui-même */
        subsets[s].rang = 0;
    }
    int restantes = n;           /* nombre de supersommets courants */
    while (restantes > 2) {
        int i = indice(G0.m);    /* une case par arête, même parallèle */
        Arete a = G0.aretes[i];
        if (contracteArete(G0, subsets, a) == -1)
            restantes = restantes - 1;
    }
    int coupe = compteAretesCoupe(G0, subsets);
    free(subsets);
    return coupe;
}
```

Les valeurs conservées pour `x` se répartissent à égalité entre les deux parités. La boucle qui divise $m-1$ par 2 jusqu'à zéro effectue $b=\lceil\log_2 m\rceil$ itérations. Chacune fournit un bit indépendant par la parité de `x`. L'entier construit est uniforme entre 0 et $2^b-1$. Recommencer s'il dépasse $m-1$ donne donc une loi uniforme sur les $m$ indices, y compris pour $m=1$ où l'indice vaut toujours 0.

À partition fixée, rejeter les arêtes internes laisse toutes les arêtes du graphe contracté équiprobables. La connexité garantit qu'il en reste tant qu'il y a plus de deux blocs. Chaque contraction utile diminue le nombre de blocs d'une unité, puis la Q35 donne la taille de la coupe.

> [!PIEGE]
> Ne pas oublier d'initialiser **parent et rang** pour chaque sommet, et de ne décrémenter `restantes` que quand `contracteArete` renvoie −1 (une arête-boucle tirée ne change rien).

### Q37
> [!INDICATION]
> Après une contraction, peut-on tirer à nouveau la même arête ? Distinguer le nombre de contractions réussies du nombre total de tentatives.

#### Solution
Le nombre de contractions réussies est $n-2$, mais le **temps au pire n'a pas de borne finie**. Sur un chemin à quatre sommets, après la première contraction, l'arête choisie reste dans le tableau. La tirer de nouveau $r$ fois de suite a une probabilité $(1/3)^r>0$ pour tout $r$, sans aucune diminution du nombre de blocs.

En revanche, pour $m=|A|$, quand il reste $i>2$ blocs, la connexité assure au moins $i-1$ arêtes utiles. Le nombre moyen de tirages d'indices avant la prochaine contraction est donc au plus $m/(i-1)$. En sommant, on obtient

$$
\begin{aligned}
\mathbb E[\text{nombre de tirages d'indices}]&\le m\sum_{i=3}^n\frac{1}{i-1}\\
&=O(m\ln n).
\end{aligned}
$$

Dans `indice`, chaque essai est accepté avec probabilité supérieure à $1/2$, et chaque bit nécessite en moyenne un nombre borné d'appels à `rand()`. Un indice coûte donc $O(1+\ln m)$ en moyenne.

L'union par rang borne la hauteur des arbres par $\log_2 n$, car un rang $h$ exige au moins $2^h$ sommets par fusion de deux arbres de même rang. La compression de chemin ne peut qu'abaisser la hauteur. En incluant l'initialisation et le parcours final des $m$ arêtes, on obtient ainsi un temps **en espérance** en $O(m\ln n\,(1+\ln m))$, puisque $m\ge n-1$.

#### Compléments de cours — Partie III (coupes, Karger, Union-Find, complexité)

**Coupe d'un multigraphe.** Partition non triviale $(S_1, S_2)$ de $S$ ; taille = nombre d'arêtes entre $S_1$ et $S_2$, multiplicités comprises.
Lemme des poignées de main : $\sum_s d(s) = 2|A|$ (Q25) ; degré moyen $= 2|A|/|S|$, donc coupe min $\le 2|A|/|S|$ via la coupe singleton d'un sommet de degré minimal (Q26).

**Contraction et Karger.** Contracter $(s,t)$ : fusionner en un supersommet, rebrancher les arêtes incidentes, supprimer les boucles. La coupe min ne peut que croître (Q22), strictement ssi $(s,t)$ appartient à toutes les coupes min (Q23).
Sur un graphe connexe, Karger contracte au hasard jusqu'à 2 sommets : à $i$ sommets restants, si la coupe minimum fixée $C$ subsiste encore, la probabilité de l'épargner au prochain tirage est au moins $1-2/i$ (Q26–Q27) ; produit télescopique $\prod_{i=3}^{n}(i-2)/i = \frac{2}{n(n-1)}$ (Q28). Conséquences : au plus $\frac{|S|(|S|-1)}{2}$ coupes minimum (Q29, par disjonction des événements « renvoie $C$ »).

**Amplification et type.** $N$ exécutions indépendantes : probabilité d'échec $\le (1 - \frac{2}{|S|(|S|-1)})^N \le e^{-2N/(|S|(|S|-1))}$ (Q30–Q31). La condition $2N\ge c\,|S|(|S|-1)\ln N$ suffit pour un succès de probabilité supérieure à $1-1/N^c$. Les algorithmes 3 et 4 sont de type **Monte Carlo** (Q32).

**Union-Find en C.** `Trouver` (compression de chemin) et `Unir` (union par rang) en temps amorti $O(\alpha(n))$ avec $\alpha$ l'inverse de la fonction d'Ackermann ; la contraction d'une arête se réduit à un `Unir` (Q34), le comptage final à un parcours des arêtes avec deux `Trouver` (Q35), la boucle principale à $|S|-2$ contractions réussies et un nombre non borné de tentatives dans le pire cas (Q36–Q37).

## Bilan

**Méthodes à retenir** :

- Palindromes : décompte naïf $\Theta(n^3)$ → programmation dynamique sur intervalles $O(n^2)$ → transformation $u^{\#}$ (palindromes tous impairs, 2 palindromes de $u^{\#}$ par palindrome de $u$) → **Manacher** linéaire $O(n)$ par symétrie des rayons (Q1–Q13) ;
  décompte final $\frac{1}{2}(\sum_i (T[i]+1) - (n+1))$ sur $u^{\#}$.
- OCaml : tableaux, copie avant mutation, reconnaissance de motifs, `Array.make`, égalité structurelle, **parcours en largeur** pour un plus court chemin dans le graphe des états (Q14–Q19) ; pour deux groupes non vides, nombre minimal de coups $n_G n_D + n_G + n_D$ (`passage 3 2 = 11`).
- Coupe minimum : lemme des poignées de main, coupe min $\le 2|A|/|S|$, contraction (la coupe min croît, strictement ssi l'arête est dans toutes les coupes min), sur un graphe connexe, Karger a une probabilité de succès $\ge \frac{2}{|S|(|S|-1)}$, au plus $\frac{|S|(|S|-1)}{2}$ coupes min, amplification par essais indépendants, type **Monte Carlo** (Q20–Q32).
- C (Q33–Q37). Les types `Arete` et `Graphe` décrivent le graphe initial. `Trouver` et `Unir` gèrent les contractions. Le rejet des arêtes internes préserve l'uniformité du tirage et empêche de borner le temps au pire.

**Pré-requis à revoir** : miroirs de mots et complexité (pire cas, $O$, $\Theta$) ; programmation dynamique sur les intervalles ; tableaux et listes OCaml, BFS ; graphes (degré, coupe, multigraphe), probabilités (uniforme, indépendance, $1+x \le e^x$) ; Union-Find ; Monte Carlo vs Las Vegas.

**Questions classiques transposables** : Q1–Q2 (dénombrement naïf), Q5 (DP intervalles), Q6–Q9 (astuce des séparateurs), Q11–Q13 (Manacher linéaire), Q18–Q19 (BFS OCaml), Q25–Q28 (poignées de main + produit télescopique), Q29 (comptage de coupes min), Q31 (amplification, $1+x \le e^x$), Q34–Q36 (Union-Find en C).
