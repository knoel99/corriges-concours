# CCINP MPI — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique du concours CCINP, filière MPI, session 2023 (épreuve mutualisée avec E3A-Polytech, code MPI5IN), durée **4 h**, **calculatrices interdites**. Trois parties indépendantes, **37 questions** :

- **Partie I — Palindromes (Q1–Q13)** : dénombrement des facteurs palindromes d'un mot. Notions mobilisées : miroirs de mots, complexité (pire cas), programmation dynamique sur les intervalles, astuce d'insertion de séparateurs, algorithme de Manacher et son analyse amortie.
- **Partie II — Traversée de rivière (Q14–Q19)** : modélisation d'un puzzle par un tableau d'entiers, écriture de fonctions OCaml de test et de transition, puis résolution par **parcours en largeur** du graphe des états.
- **Partie III — Coupe minimum d'un graphe (Q20–Q37)** : contraction d'arêtes dans un multigraphe, algorithme probabiliste de Karger, minoration de probabilité de succès (lemme des poignées de main, produit télescopique), amplification, puis **implémentation en C** avec Union-Find.

**Difficulté et gestion du temps** : 4 h pour 37 questions, soit environ 6 minutes par question en moyenne — avancer sans s'arrêter. Questions rapides et sûres : Q1, Q3–Q5, Q14–Q17, Q25–Q27, Q33–Q36. Ne pas bloquer sur Q24 (figure 2 illisible en extraction texte) ni sur les preuves longues de Q21–Q23 : les écrire proprement suffit. Les questions de code (Q14–Q19, Q33–Q36) rapportent beaucoup pour un coût faible.

**Limite de la source** : extraction texte sans OCR ; les figures 1 et 2 sont des images sans texte. Pour les questions qui s'y appuient (Q20, Q24), la méthode est donnée et la réponse déductible du texte, la limite étant signalée dans la revue.

## Partie I — Palindromes

Cette partie fait enchaîner un algorithme naïf (Q1–Q2), la programmation dynamique (Q3–Q5), l'astuce du mot transformé $u^{\#}$ (Q6–Q9), puis l'algorithme de Manacher et son analyse linéaire (Q10–Q13). **Rappels de cours** : le miroir $\bar u$ de $u = u_0\cdots u_{n-1}$ est $u_{n-1}\cdots u_0$ ; $u$ est un palindrome ssi $u = \bar u$ (le mot vide est exclu ici) ; un facteur de $u$ est un mot $u[i,j] = u_i\cdots u_{j-1}$ avec $0 \le i < j \le |u|$ ; complexité au pire cas = nombre d'opérations élémentaires maximal en fonction de la taille de l'entrée ; principe de la programmation dynamique : définir un tableau de sous-problèmes (ici les intervalles), les initialiser, puis les remplir par tailles croissantes grâce à une relation de récurrence.

### Q1
> [!INDICATION]
> Lister tous les facteurs $u[i,j]$ de `babb` (il y en a $\frac{4\times5}{2} = 10$), par longueur croissante, et comparer chacun à son miroir.

> [!INDICATION]
> Les lettres seules sont toujours des palindromes ; pour les longueurs 2, 3, 4, comparer première et dernière lettre, puis l'intérieur.

#### Solution
Facteurs de $u = b\,a\,b\,b$ : longueur 1 : $b$, $a$, $b$, $b$ (4 palindromes) ; longueur 2 : $ba$ non, $ab$ non, $bb$ oui (1) ; longueur 3 : $bab$ oui, $abb$ non (1) ; longueur 4 : $babb$ non (0).

$$\boxed{6 \text{ palindromes}}$$

> [!METHODE]
> Pour compter les palindromes d'un petit mot : énumérer les facteurs par longueur croissante et tester $u[i,j] = \overline{u[i,j]}$, c'est-à-dire $u_{i+m} = u_{j-1-m}$ pour tout $m$.

### Q2
> [!INDICATION]
> Compter les comparaisons élémentaires de la boucle la plus interne ; quel mot rend tous les facteurs palindromes, de sorte que la boucle interne aille toujours à son terme ?

#### Solution
Trois boucles imbriquées ($i$, $j$, $k$), chaque comparaison en $O(1)$ : coût au pire $O(|u|^3)$. Le pire cas est atteint pour $u = a^n$ : $\sum_{0 \le i < j \le n}(j-i) = \Theta(n^3)$ comparaisons.

$$\boxed{\Theta(|u|^3)}$$

(Remarque : le test imprimé `u[i] ≠ u[j−k−1]` comporte vraisemblablement une coquille d'indice ; le test correct compare les positions symétriques $u_k$ et $u_{i+j-1-k}$. La complexité est inchangée.)

> [!PIEGE]
> Ne pas répondre $O(n^2)$ : la boucle interne sur $k$ dépend de $i$ et $j$, il y a bien trois degrés de liberté.

### Q3
> [!INDICATION]
> Écrire la définition « $u[i,j]$ égale son miroir » en séparant la première lettre, la dernière, et le bloc central.

#### Solution
$$u[i,j] \text{ palindrome} \iff u_i = u_{j-1} \text{ et } u[i+1,\,j-1] \text{ palindrome}$$

### Q4
> [!INDICATION]
> Traduire la condition de Q3 en termes de $P[i][j]$ ; quelles initialisations faut-il pour que la récurrence fonctionne dès la longueur 2 ?

#### Solution
Initialisations $P[i][i] = \text{True}$ (mot vide, utile à la récurrence) et $P[i][i+1] = \text{True}$ (lettre seule, énoncé). Pour $j \ge i+2$ :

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
La lettre $u_m$ est à la position $2m+1$ de $u^{\#}$. Pour $v = u[i,\,i+2k+1]$, les deux palindromes de $u^{\#}$ correspondants sont $u^{\#}[2i+1,\,2i+4k+2]$ (longueur $4k+1$) et $u^{\#}[2i,\,2i+4k+3]$ (longueur $4k+3$), centrés sur la lettre $u_{i+k}$ (position $2i+2k+1$). Ce sont des palindromes car $v$ en est un et les # ajoutés sont symétriques.

### Q8
> [!INDICATION]
> Même démarche, mais le centre de $v$ tombe entre deux lettres : c'est un # de $u^{\#}$. Quels indices de $u^{\#}$ encadrent $v$ ?

#### Solution
Pour $v = u[i,\,i+2k]$ ($k \ge 1$), les deux palindromes de $u^{\#}$ correspondants sont $u^{\#}[2i+1,\,2i+4k]$ (longueur $4k-1$) et $u^{\#}[2i,\,2i+4k+1]$ (longueur $4k+1$), centrés sur le # de position $2i+2k$ (entre $u_{i+k-1}$ et $u_{i+k}$).

> [!PIEGE]
> Ne pas écrire « $v$ et $\#v\#$ » comme facteurs de $u^{\#}$ : dans $u^{\#}$ les lettres de $v$ sont **séparées par des #** ; le facteur correspondant est $\#\,u_i\,\#\,u_{i+1}\,\#\cdots\#\,u_{j-1}\,\#$.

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

Chaque palindrome impair centré en $i$ de rayon $r$ est compté une fois. Pire cas $u = a^n$ : $\frac{n(n+1)}{2}$ palindromes impairs :

$$\boxed{\Theta(|u|^2) \text{ au pire des cas}}$$

### Q11
> [!INDICATION]
> Utiliser le grand palindrome $P$ centré en $i$ et sa symétrie : le symétrique d'un palindrome inclus dans $P$ est un palindrome. Distinguer selon que le palindrome centré en $i-j$ touche ou non le bord gauche de $P$. Quand a-t-on égalité ?

#### Solution
Posons $r = \min(\hat\rho_i - j,\, \hat\rho_{i-j})$. Si $\hat\rho_{i-j} \le \hat\rho_i - j$, le symétrique du palindrome centré en $i-j$ (inclus dans $P$) est un palindrome centré en $i+j$ de rayon $\hat\rho_{i-j} = r$. Si $\hat\rho_{i-j} > \hat\rho_i - j$, le facteur de $P$ centré en $i+j$ de rayon $\hat\rho_i - j$ est symétrique (par rapport à $i$) d'un facteur de $P$, donc est un palindrome. Dans les deux cas :

$$\hat\rho_{i+j} \ge \min(\hat\rho_i - j,\, \hat\rho_{i-j})$$

Égalité : si $\hat\rho_{i-j} < \hat\rho_i - j$, alors $\hat\rho_{i+j} = \hat\rho_{i-j}$ (toute extension centrée en $i+j$ se symétriserait en une extension centrée en $i-j$, impossible par maximalité). Si $\hat\rho_{i-j} \ge \hat\rho_i - j$, on a seulement l'inégalité, avec égalité ssi le palindrome centré en $i+j$ ne peut pas être étendu (bord atteint ou caractères extérieurs inégaux).

> [!METHODE]
> C'est le cœur de Manacher : la symétrie d'un palindrome connu évite de retester les positions déjà couvertes ; c'est ce qui rend l'algorithme linéaire (Q13).

### Q12
> [!INDICATION]
> Appliquer l'algorithme 2 à $u^{\#}$ plutôt qu'à $u$ : combien de palindromes de $u^{\#}$ sont centrés en $i$ ? Combien de palindromes de $u^{\#}$ correspondent à chaque palindrome de $u$, et lesquels ne correspondent à rien ?

#### Solution
Sur $u^{\#}$ (longueur $2n+1$), le nombre de palindromes centrés en $i$ vaut $T[i]+1$ (rayons $0$ à $T[i]$). Chaque palindrome de $u$ correspond à exactement deux palindromes de $u^{\#}$ (Q7–Q8) ; les seuls palindromes de $u^{\#}$ sans correspondant sont les $n+1$ # isolés. Donc :

$$\sum_{i=0}^{2n} \bigl(T[i]+1\bigr) = 2\,\text{nb pal}(u) + (n+1)$$

$$\boxed{\text{nb pal}(u) = \frac{1}{2}\left(\sum_{i=0}^{2n} \bigl(T[i]+1\bigr) - (n+1)\right)}$$

> [!PIEGE]
> Ne pas oublier la correction des $n+1$ # isolés (le mot vide n'est pas un palindrome ici) ; ne pas diviser bêtement par 2.

### Q13
> [!INDICATION]
> Montrer que chaque succès de la boucle `tant que` fait augmenter strictement la quantité $k + T[k]$, et que celle-ci reste bornée par $|u|-1$ ; en déduire le nombre total de succès.

#### Solution
À chaque succès, $T[i] \mathrel{+}= 1$ et $k = i$, donc $k + T[k]$ augmente strictement de 1 ; or $k + T[k] \le |u|-1$ toujours, et dans la branche `min` on a $i + T[i] \le k + T[k]$. Nombre total de succès $\le |u|-1$, chaque position coûte $O(1)$ hors succès :

$$\boxed{O(|u|) \text{ en temps, } O(|u|) \text{ en mémoire}}$$

#### Compléments de cours — Partie I (palindromes, programmation dynamique, Manacher)

**Miroir et palindrome.** $\bar u = u_{n-1}\cdots u_0$ ; $u$ palindrome ssi $u = \bar u$. Facteurs : $u[i,j] = u_i\cdots u_{j-1}$, $0 \le i < j \le n$. Un palindrome de longueur $\ge 2$ se caractérise par $u_i = u_{j-1}$ et $u[i+1,j-1]$ palindrome (Q3).

**Programmation dynamique sur les intervalles.** Tableau $P[i][j]$ = « $u[i,j]$ est un palindrome » ; initialisation sur les intervalles de longueur 0 et 1 ; récurrence $P[i][j] = (u_i = u_{j-1}) \wedge P[i+1][j-1]$ ; remplissage par **longueurs croissantes** ; coût $O(n^2)$ (Q4–Q5), contre $\Theta(n^3)$ pour le décompte naïf (Q2).

**Transformation $u^{\#}$.** En insérant # entre les lettres et aux extrémités, tout palindrome de $u^{\#}$ est impair (Q6) : les palindromes pairs de $u$ deviennent des palindromes centrés sur un # de $u^{\#}$. Chaque palindrome de $u$ donne exactement deux palindromes de $u^{\#}$ (Q7–Q8).

**Rayon et algorithme de Manacher.** Palindrome centré en $i$ de rayon $\rho$ : $u[i-\rho,\,i+\rho+1]$ palindrome (conditions de bord Q10). Lemme de symétrie (Q11) : $\hat\rho_{i+j} \ge \min(\hat\rho_i - j, \hat\rho_{i-j})$, avec égalité si le palindrome miroir est strictement intérieur. Conséquence : la boucle d'extension de l'algorithme 2 réussit au total $O(n)$ fois, d'où une complexité **linéaire** $O(n)$ (Q13), et le décompte $\text{nb pal}(u) = \frac{1}{2}(\sum_i (T[i]+1) - (n+1))$ sur $u^{\#}$ (Q12).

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
> Un mouvement = un échange de deux cailloux dans une copie : écrire une fois `ajoute i j = echange c i j` et ne raisonner que sur les motifs.

### Q19
> [!INDICATION]
> Construire le état initial $[1;\dots;1;0;2;\dots;2]$ et l'état final avec `List.init` ; explorer le graphe des états (arêtes = états renvoyés par `mouvement_chemin`) en largeur, en mémorisant les états visités ; retourner la profondeur de l'état final.

> [!INDICATION]
> File de couples (état, profondeur) ; l'égalité `=` d'OCaml compare structurellement les tableaux, elle reconnaît l'état final.

#### Solution
```ocaml
let passage nG nD =
  let depart  = Array.of_list (List.init nG (fun _ -> 1) @ [0] @ List.init nD (fun _ -> 2)) in
  let arrivee = Array.of_list (List.init nD (fun _ -> 2) @ [0] @ List.init nG (fun _ -> 1)) in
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

Le parcours en largeur renvoie le **nombre minimal de coups** ; on peut le prédire : chaque paire de randonneurs de camps opposés se croise une fois par un saut, plus les avances, soit $n_G n_D + n_G + n_D$ coups :

$$\boxed{\text{passage } 3\ 2 = 3\times2 + 3 + 2 = 11}$$

#### Compléments de cours — Partie II (tableaux OCaml, parcours en largeur)

**Tableaux OCaml.** `Array.length c`, `Array.copy c`, accès `c.(i)`, mutation `c.(i) <- v`, boucle `for i = a to b do ... done`, référence `ref`/`!`/` :=` pour les accumulateurs. L'égalité `=` est structurelle : deux tableaux de même contenu sont égaux (utile pour comparer des états).

**Construction de listes.** `List.init n (fun _ -> v)` = liste de $n$ fois $v$ ; `Array.of_list` convertit une liste en tableau ; `@` concatène des listes.

**Parcours en largeur (BFS).** Pour trouver un plus court chemin dans un graphe non pondéré : file de sommets avec leur profondeur, ensemble des sommets visités, on développe les voisins de chaque sommet dans l'ordre d'arrivée. Ici le graphe est implicite : les voisins d'un état sont donnés par `mouvement_chemin`. Le BFS garantit que la première fois qu'on atteint l'état final, la profondeur est minimale.

## Partie III — Calcul d'une coupe minimum d'un graphe

Cette partie introduit la contraction d'arêtes (III.1, Q20–Q23), l'algorithme de Karger et l'analyse de sa probabilité de succès (III.2, Q24–Q29), l'amplification (III.3, Q30–Q32), puis l'implémentation en C avec Union-Find (III.4, Q33–Q37). **Rappels de cours** : multigraphe non orienté sans boucles, coupe = partition non triviale $(S_1, S_2)$ de $S$, taille = nombre d'arêtes entre $S_1$ et $S_2$ (multiplicités comprises) ; degré $d(s)$, lemme des poignées de main $\sum_s d(s) = 2|A|$ ; probabilité uniforme sur les arêtes, événements indépendants, inégalité $1 + x \le e^x$ ; structure **Union-Find** (Trouver avec compression de chemin, Unir par rang) en temps quasi constant $O(\alpha(n))$ ; algorithme **Monte Carlo** (temps borné, réponse possiblement fausse) vs **Las Vegas** (toujours juste, temps aléatoire).

**III.1 — Contraction d'arête.** Fusionner les extrémités $s,t$ d'une arête en un supersommet $(st)$, rebrancher toutes les arêtes incidentes (avec multiplicité), supprimer les arêtes entre $s$ et $t$ (devenues des boucles).

### Q20
> [!INDICATION]
> Appliquer la définition de la contraction à l'arête $(s_5, s_6)$ : quels sommets restent, quelles arêtes vers le nouveau supersommet, que deviennent les arêtes entre $s_5$ et $s_6$ ?

#### Solution
Sommets de $G_0/(s_5 s_6)$ : $S \setminus \{s_5, s_6\} \cup \{(s_5 s_6)\}$. Arêtes : celles de $G_0$ ne touchant ni $s_5$ ni $s_6$, plus une arête $(r, (s_5 s_6))$ pour chaque arête $(r, s_5)$ ou $(r, s_6)$ avec $r \notin \{s_5, s_6\}$ (multiplicité conservée) ; les arêtes entre $s_5$ et $s_6$ deviennent des boucles et disparaissent :

$$A(G_0/(s_5 s_6)) = \{\text{arêtes ne touchant ni } s_5 \text{ ni } s_6\} \cup \{(r, (s_5 s_6)) : (r,s_5) \in A \text{ ou } (r,s_6) \in A,\ r \neq s_5, s_6\}$$

La liste concrète des arêtes de $G_0$ est sur la figure 2 (image non lisible dans l'extraction texte) : le graphe à 5 sommets s'en déduit arête par arête (limite signalée dans la revue).

### Q21
> [!INDICATION]
> Récurrence sur le nombre de contractions formant le supersommet $u$ : à la dernière contraction, une arête de $G_0$ entre les deux morceaux a été contractée ; conclure en concaténant.

#### Solution
Si $u = \{s\}$, chemin trivial. Sinon $u = u_1 \cup u_2$ résultat de la contraction d'une arête $(a,b)$ avec $a \in S_{u_1}$, $b \in S_{u_2}$ ; cette arête provient d'une arête $(s', t')$ de $G_0$, $s' \in S_{u_1}$, $t' \in S_{u_2}$, qui a été contractée. Par récurrence, chemins $\Gamma_1$ de $s$ à $s'$ et $\Gamma_2$ de $t'$ à $t$ dans $G_0$ dont toutes les arêtes ont été contractées. Alors $\Gamma = \Gamma_1 \cup \{(s',t')\} \cup \Gamma_2$ convient.

### Q22
> [!INDICATION]
> Toute coupe de $G/st$ se « relève » en une coupe de $G$ en plaçant $s$ et $t$ du côté du supersommet : comparer les arêtes qui traversent des deux côtés.

#### Solution
Soit $(S_1', S_2')$ une coupe de $G/st$. En plaçant $s$ et $t$ du même côté que $(st)$, on obtient une coupe $(S_1, S_2)$ de $G$ ; les arêtes de $G$ traversant $(S_1, S_2)$ correspondent bijectivement aux arêtes de $G/st$ traversant $(S_1', S_2')$ (les arêtes $s$–$t$ deviennent des boucles, qui ne traversent rien). Toute coupe de $G/st$ a donc même taille qu'une coupe de $G$ :

$$\boxed{\text{coupe min de } G/st \ \ge\ \text{coupe min de } G}$$

### Q23
> [!INDICATION]
> ($\\Rightarrow$) si $(s,t)$ est dans toute coupe min et si $G/st$ avait une coupe min de même taille, la relever donnerait une coupe min de $G$ sans $(s,t)$ : contradiction. ($\Leftarrow$) si une coupe min de $G$ évite $(s,t)$, elle induit une coupe de $G/st$ de même taille.

#### Solution
($\Rightarrow$) Par l'absurde : une coupe min $C'$ de $G/st$ de taille égale à celle de $G$ se relève en une coupe min $C$ de $G$ avec $s,t$ du même côté, donc ne contenant pas $(s,t)$ — contradiction avec l'hypothèse.
($\Leftarrow$) Si une coupe min $C$ de $G$ ne contient pas $(s,t)$, alors $s,t$ sont du même côté et $C$ induit une coupe de $G/st$ de même taille ; avec Q22, les tailles min sont égales. Par contraposée :

$$\boxed{\text{stricte augmentation} \iff (s,t) \text{ appartient à toutes les coupes minimum de } G}$$

> [!METHODE]
> C'est ce résultat qui justifie Karger : tant qu'on ne contracte pas une arête de **toutes** les coupes min, une coupe min survit.

**III.2 — Algorithme de Karger.** Tant qu'il reste plus de 2 sommets, tirer une arête uniformément et la contracter ; la coupe entre les deux derniers supersommets est renvoyée.

### Q24
> [!INDICATION]
> Enchaîner mécaniquement les quatre contractions de l'énoncé et noter les supersommets obtenus ; à la fin, la coupe renvoyée est le partage entre les deux derniers supersommets.

> [!INDICATION]
> La taille de cette coupe est le nombre d'arêtes de $G_0$ entre les deux ensembles ; pour la minimalité, comparer aux autres coupes (énumération des $2^6-2$ coupes). La figure 2 étant une image, donner la méthode et la coupe symbolique.

#### Solution
Supersommets successifs : $(s_5 s_6)$, $(s_5 s_6 s_2)$, $(s_1 s_4)$, $(s_5 s_6 s_2 s_3)$. Il reste deux supersommets, d'où la coupe :

$$\boxed{\bigl(\{s_1, s_4\},\ \{s_2, s_3, s_5, s_6\}\bigr)}$$

de taille égale au nombre d'arêtes de $G_0$ entre ces deux ensembles. La minimalité se décide en comparant cette taille aux $2^6 - 2$ coupes possibles ; ce décompte se lit sur la figure 2, image non lisible dans l'extraction texte — aucune valeur numérique n'est affirmée (limite signalée dans la revue).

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
$$\boxed{P = \frac{|C|}{|A|} \le \frac{2|A|/|S|}{|A|} = \frac{2}{|S|}}$$

### Q28
> [!INDICATION]
> Tant qu'aucune arête de $C$ n'est contractée, $C$ reste une coupe du graphe courant $G_i$ (à $i$ sommets), et sa taille est encore minimale (Q22 + Q26 appliqués à $G_i$) ; en déduire $|A_i| \ge i|C|/2$, puis la probabilité de succès à l'étape $i$, puis le produit télescopique.

#### Solution
À l'étape à $i$ sommets, $P(\text{tirer une arête de } C) = \frac{|C|}{|A_i|} \le \frac{2}{i}$, donc $P(\text{succès à l'étape } i) \ge \frac{i-2}{i}$. Par indépendance :

$$P(\text{Karger renvoie } C) \ge \prod_{i=3}^{|S|} \frac{i-2}{i} = \frac{1 \cdot 2 \cdots (|S|-2)}{3 \cdot 4 \cdots |S|}$$

$$\boxed{P \ge \frac{2}{|S|(|S|-1)}}$$

> [!METHODE]
> Produit télescopique : $\prod_{i=3}^{n}\frac{i-2}{i} = \frac{2}{n(n-1)}$ — les termes intermédiaires se simplifient deux à deux.

### Q29
> [!INDICATION]
> L'algorithme renvoie exactement une coupe : les événements « renvoie $C$ » sont disjoints, donc leurs probabilités somment à $\le 1$. Combien de coupes min $m$, chacune de probabilité $\ge \frac{2}{|S|(|S|-1)}$ ?

#### Solution
$$m \cdot \frac{2}{|S|(|S|-1)} \le \sum_{C \text{ min}} P(\text{renvoie } C) \le 1$$

$$\boxed{m \le \frac{|S|(|S|-1)}{2}}$$

**III.3 — Amplification.** On exécute $N$ fois Karger et on garde la plus petite coupe trouvée.

### Q30
> [!INDICATION]
> Les $N$ exécutions sont indépendantes et partent de $G$ ; chacune échoue avec probabilité au plus $1 - \frac{2}{|S|(|S|-1)}$ (Q28) ; multiplier.

#### Solution
$$\boxed{P(\text{échec total}) \le \left(1 - \frac{2}{|S|(|S|-1)}\right)^{N}}$$

### Q31
> [!INDICATION]
> Appliquer $1 + x \le e^x$ à la probabilité d'échec ; résoudre l'inéquation $e^{-2N/(|S|(|S|-1))} \le c$ en $N$.

#### Solution
$$P(\text{succès}) \ge 1 - e^{-2N/(|S|(|S|-1))}$$

On veut $P(\text{succès}) > 1 - c$, assuré dès que $e^{-2N/(|S|(|S|-1))} \le c$, soit :

$$N \ge \frac{|S|(|S|-1)}{2} \ln\frac{1}{c}$$

$$\boxed{N_{\min} = \left\lfloor \frac{|S|(|S|-1)}{2}\ln\frac{1}{c} \right\rfloor + 1}$$

(Avec $c = 1/N$ : $N \approx \frac{|S|(|S|-1)}{2}\ln N$, soit $N = \Theta(|S|^2 \ln |S|)$.)

### Q32
> [!INDICATION]
> Quelles sont les deux propriétés définissant Monte Carlo et Las Vegas ? Le temps d'exécution de Karger est-il borné ? La réponse est-elle toujours correcte ?

#### Solution
**Monte Carlo** : le temps d'exécution est borné (déterministe : $|S|-2$ contractions), mais la réponse peut être fausse (probabilité d'erreur $> 0$, rendue $< c$ par amplification). Ce n'est pas Las Vegas, qui serait toujours correct avec un temps aléatoire — rien ici ne vérifie le résultat.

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
    for (int i = 0; i < G.m; i++) {
        Arete a = G.aretes[i];
        if (Trouver(subsets, a.s) != Trouver(subsets, a.t))
            compteur++;
    }
    return compteur;
}
```

### Q36
> [!INDICATION]
> Initialiser `subsets` (parent = s, rang = 0) ; répéter : tirer un indice d'arête au hasard (`rand() % G0.m`), tenter la contraction, décrémenter le nombre de supersommets quand elle réussit ; s'arrêter à 2 supersommets ; renvoyer le compte de Q35.

#### Solution
```c
int kargerMinCut(Graphe G0) {
    int n = G0.n;
    subset *subsets = malloc(n * sizeof(subset));
    for (int s = 0; s < n; s++) {
        subsets[s].parent = s;   /* supersommet initial : le sommet lui-même */
        subsets[s].rang = 0;
    }
    int restantes = n;           /* nombre de supersommets courants */
    while (restantes > 2) {
        int i = rand() % G0.m;   /* tirage uniforme d'une arête (RAND_MAX >= 32767) */
        Arete a = G0.aretes[i];
        if (contracteArete(G0, subsets, a) == -1)
            restantes--;
    }
    int coupe = compteAretesCoupe(G0, subsets);
    free(subsets);
    return coupe;
}
```

> [!PIEGE]
> Ne pas oublier d'initialiser **parent et rang** pour chaque sommet, et de ne décrémenter `restantes` que quand `contracteArete` renvoie −1 (une arête-boucle tirée ne change rien).

### Q37
> [!INDICATION]
> Coût de `Trouver`/`Unir` (compression de chemin + union par rang) : $O(\alpha(|S|))$ ; nombre de contractions réussies : $|S|-2$ ; comptage final : $|A|$ arêtes. Que dire des tirages d'arêtes-boucles ?

#### Solution
Au pire des cas (en ne comptant que les itérations utiles) :

$$\boxed{O\bigl((|S| + |A|)\,\alpha(|S|)\bigr) \ \approx\ O(|A|\,\alpha(|S|))}$$

Les tirages d'arêtes-boucles, non contractées, ajoutent en espérance un facteur $O(\ln |S|)$ sur le nombre d'itérations : complexité en espérance $O(|A| \ln |S|\, \alpha(|S|))$.

#### Compléments de cours — Partie III (coupes, Karger, Union-Find, complexité)

**Coupe d'un multigraphe.** Partition non triviale $(S_1, S_2)$ de $S$ ; taille = nombre d'arêtes entre $S_1$ et $S_2$, multiplicités comprises. Lemme des poignées de main : $\sum_s d(s) = 2|A|$ (Q25) ; degré moyen $= 2|A|/|S|$, donc coupe min $\le 2|A|/|S|$ via la coupe singleton d'un sommet de degré minimal (Q26).

**Contraction et Karger.** Contracter $(s,t)$ : fusionner en un supersommet, rebrancher les arêtes incidentes, supprimer les boucles. La coupe min ne peut que croître (Q22), strictement ssi $(s,t)$ appartient à toutes les coupes min (Q23). Karger contracte au hasard jusqu'à 2 sommets : à $i$ sommets restants, probabilité d'éviter une coupe min fixée $C$ $\ge 1 - 2/i$ (Q26–Q27 appliqué au graphe courant) ; produit télescopique $\prod_{i=3}^{n}(i-2)/i = \frac{2}{n(n-1)}$ (Q28). Conséquences : au plus $\frac{|S|(|S|-1)}{2}$ coupes minimum (Q29, par disjonction des événements « renvoie $C$ »).

**Amplification et type.** $N$ exécutions indépendantes : probabilité d'échec $\le (1 - \frac{2}{|S|(|S|-1)})^N \le e^{-2N/(|S|(|S|-1))}$ (Q30–Q31), d'où $N \approx \frac{|S|(|S|-1)}{2}\ln\frac{1}{c}$ pour un succès $> 1-c$. Algorithme de **Monte Carlo** : temps borné, réponse possiblement fausse (Q32).

**Union-Find en C.** `Trouver` (compression de chemin) et `Unir` (union par rang) en $O(\alpha(n))$ quasi constant ; la contraction d'une arête se réduit à un `Unir` (Q34), le comptage final à un parcours des arêtes avec deux `Trouver` (Q35), la boucle principale à $|S|-2$ contractions réussies et des tirages `rand() % m` (Q36–Q37).

## Bilan

**Méthodes à retenir** :

- Palindromes : décompte naïf $\Theta(n^3)$ → programmation dynamique sur intervalles $O(n^2)$ → transformation $u^{\#}$ (palindromes tous impairs, 2 palindromes de $u^{\#}$ par palindrome de $u$) → **Manacher** linéaire $O(n)$ par symétrie des rayons (Q1–Q13) ; décompte final $\frac{1}{2}(\sum_i (T[i]+1) - (n+1))$ sur $u^{\#}$.
- OCaml : tableaux, copie avant mutation, reconnaissance de motifs, `List.init`, égalité structurelle, **parcours en largeur** pour un plus court chemin dans le graphe des états (Q14–Q19) ; nombre minimal de coups $n_G n_D + n_G + n_D$ (`passage 3 2 = 11`).
- Coupe minimum : lemme des poignées de main, coupe min $\le 2|A|/|S|$, contraction (la coupe min croît, strictement ssi l'arête est dans toutes les coupes min), Karger : probabilité $\ge \frac{2}{|S|(|S|-1)}$, au plus $\frac{|S|(|S|-1)}{2}$ coupes min, amplification $N \approx \frac{|S|(|S|-1)}{2}\ln(1/c)$, type **Monte Carlo** (Q20–Q32).
- C : `struct Arete`/`Graphe`, Union-Find (`Trouver`/`Unir` en $O(\alpha(n))$), contraction = `Unir`, comptage des arêtes traversant la coupe, tirage `rand() % m`, complexité $O((|S|+|A|)\alpha(|S|))$ (Q33–Q37).

**Pré-requis à revoir** : miroirs de mots et complexité (pire cas, $O$, $\Theta$) ; programmation dynamique sur les intervalles ; tableaux et listes OCaml, BFS ; graphes (degré, coupe, multigraphe), probabilités (uniforme, indépendance, $1+x \le e^x$) ; Union-Find ; Monte Carlo vs Las Vegas.

**Questions classiques transposables** : Q1–Q2 (dénombrement naïf), Q5 (DP intervalles), Q6–Q9 (astuce des séparateurs), Q11–Q13 (Manacher linéaire), Q18–Q19 (BFS OCaml), Q25–Q28 (poignées de main + produit télescopique), Q29 (comptage de coupes min), Q31 (amplification, $1+x \le e^x$), Q34–Q36 (Union-Find en C).

**Limites** : les figures 1 et 2 étant des images non OCRisées, Q20 et Q24 sont traitées par la méthode, avec les réponses symboliques déductibles du texte (coupe `({s1,s4},{s2,s3,s5,s6})` en Q24) ; aucune arête ni aucune taille de coupe n'a été inventée — la revue détaille ces limites.
