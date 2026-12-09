# CCINP MPI — Informatique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique du concours CCINP, filière MPI, session 2023 (épreuve mutualisée avec E3A-Polytech, code MPI5IN), durée 4 h, calculatrices interdites. Le sujet comporte **trois parties indépendantes et 37 questions** :

- **Partie I — Palindromes (Q1 à Q13)** : dénombrement des facteurs palindromes d'un mot ; algorithme naïf, programmation dynamique, transformation $u^{\#}$, rayons des palindromes et algorithme de Manacher, complexité linéaire.
- **Partie II — Traversée de rivière (Q14 à Q19)** : modélisation du gué par un tableau d'entiers, fonctions OCaml de test et de transition, résolution par parcours en largeur du graphe des états.
- **Partie III — Calcul d'une coupe minimum d'un graphe (Q20 à Q37)** : contraction d'arêtes, algorithme de Karger, minoration de la probabilité de succès et nombre de coupes minimum, amplification, puis implémentation en C avec la structure Union-Find.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; la figure 1 (les cailloux) et la figure 2 (le graphe $G_0$) sont des images sans texte. Les questions qui s'y appuient (Q20, Q24) sont traitées par la méthode, avec la réponse déductible du texte ; la limite est signalée dans la revue.

## Partie I — Palindromes

### Q1
#### Solution
$u = b\,a\,b\,b$. Facteurs palindromes, par longueur croissante : les quatre lettres seules $b$, $a$, $b$, $b$ ; le facteur de longueur 2 $bb$ ; le facteur de longueur 3 $bab$ ; le facteur $babb$ de longueur 4 n'est pas un palindrome. Au total :

$$\boxed{6 \text{ palindromes}}$$

### Q2
#### Solution
Trois boucles imbriquées ($i$, $j$, $k$) ; chaque comparaison de la boucle interne est en $O(1)$, d'où un coût au pire en $O(|u|^3)$. Le pire cas est atteint par exemple pour $u = a^n$ : tous les facteurs sont des palindromes, la boucle interne va toujours à son terme, soit $\sum_{0 \le i < j \le n} (j-i) = \Theta(n^3)$ comparaisons.

$$\boxed{\text{complexité au pire des cas : } \Theta(|u|^3)}$$

(Remarque : dans le pseudo-code extrait, le test imprimé `u[i] ≠ u[j−k−1]` comporte vraisemblablement une coquille d'indice ; le test correct compare les positions symétriques $u_k$ et $u_{i+j-1-k}$ du facteur $u[i,j]$. La complexité n'en est pas changée.)

### Q3
#### Solution
Un mot est égal à son miroir si et seulement si sa première lettre égale sa dernière et si le mot intérieur est lui-même un palindrome :

$$u[i,j] \text{ palindrome} \iff u_i = u_{j-1} \text{ et } u[i+1,\,j-1] \text{ palindrome}$$

### Q4
#### Solution
En traduisant Q3 avec le tableau $P$ (et en posant $P[i][i] = \text{True}$ pour le mot vide, nécessaire à la récurrence) :

$$P[i][j] = \bigl(u_i = u_{j-1}\bigr) \wedge P[i+1][j-1] \qquad (j \ge i+2)$$

avec les initialisations $P[i][i] = \text{True}$ et $P[i][i+1] = \text{True}$.

### Q5
#### Solution
On remplit $P$ par longueurs de facteurs croissantes :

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

Complexité : $\sum_{lg=2}^{n}(n-lg+1) = O(n^2)$ pour le remplissage, $O(n^2)$ pour le décompte final, et $O(n^2)$ en mémoire :

$$\boxed{O(|u|^2) \text{ en temps et en mémoire}}$$

### Q6
#### Solution
Dans $u^{\#} = \#\,u_0\,\#\,u_1\,\#\cdots\#\,u_{n-1}\,\#$, les positions d'indice pair sont des # et celles d'indice impair des lettres. Soit $w$ un facteur de $u^{\#}$ de longueur paire $2m$ commençant à la position $p$ ; ses deux caractères centraux sont aux positions $p+m-1$ et $p+m$, d'indices consécutifs donc de parités différentes : l'un est un #, l'autre une lettre de $\Sigma$. Comme $\# \notin \Sigma$, ils sont distincts, donc $w$ n'est pas un palindrome :

$$\boxed{\text{tout palindrome de } u^{\#} \text{ est de longueur impaire}}$$

### Q7
#### Solution
Soit $v = u[i,\,i+2k+1]$ un palindrome impair de $u$. Dans $u^{\#}$, la lettre $u_m$ occupe la position $2m+1$. Les deux palindromes de $u^{\#}$ correspondant à $v$ sont le facteur « lettres de $v$ séparées par des # » et le même facteur bordé d'un # de chaque côté, soit $u^{\#}[2i+1,\,2i+4k+2]$ (longueur $4k+1$) et $u^{\#}[2i,\,2i+4k+3]$ (longueur $4k+3$), tous deux centrés sur la lettre $u_{i+k}$, position $2i+2k+1$ de $u^{\#}$. Ce sont bien des palindromes puisque $v$ en est un (les # ajoutés sont symétriques et $\# \notin \Sigma$).

### Q8
#### Solution
Soit $v = u[i,\,i+2k]$ un palindrome pair de $u$ ($k \ge 1$). Les deux palindromes de $u^{\#}$ correspondants sont $u^{\#}[2i+1,\,2i+4k]$ (longueur $4k-1$) et $u^{\#}[2i,\,2i+4k+1]$ (longueur $4k+1$), tous deux centrés sur le # de position $2i+2k$, situé entre $u_{i+k-1}$ et $u_{i+k}$ dans $u^{\#}$.

### Q9
#### Solution
Stratégie déduite de Q6–Q8 : construire $u^{\#}$ ; tout palindrome de $u^{\#}$ est impair et centré sur un caractère de $u^{\#}$ (lettre ou #) ; chaque palindrome $v$ de $u$ fournit exactement deux facteurs palindromes de $u^{\#}$ (avec et sans les # extérieurs), et réciproquement ôter les # de tout facteur palindrome de $u^{\#}$ (autre qu'un # isolé) redonne un palindrome de $u$. On ramène donc le problème à la recherche de tous les palindromes de $u^{\#}$ en développant autour de chacun des $2n+1$ centres (coût naïf $O(n^2)$, linéaire avec Manacher, Q10–Q13) ; chaque palindrome de $u$ est alors obtenu exactement deux fois.

### Q10
#### Solution
Chaque palindrome impair de $u$ a un unique centre, une lettre ; il suffit de développer autour de chaque centre :

```
nb = 0
pour i = 0 à |u|-1 faire
    r = 0
    tant que i-r >= 0 et i+r < |u| et u[i-r] = u[i+r] faire
        nb = nb + 1
        r = r + 1
retourner nb
```

Chaque palindrome impair centré en $i$ et de rayon $r$ est compté exactement une fois. Au pire cas (exemple $u = a^n$, où il y a $\frac{n(n+1)}{2}$ palindromes impairs), le nombre total de succès de la boucle `tant que` est $\Theta(n^2)$ :

$$\boxed{\text{complexité au pire des cas : } \Theta(|u|^2)}$$

### Q11
#### Solution
Soit $P = u[i-\hat\rho_i,\,i+\hat\rho_i+1]$ le palindrome de rayon $\hat\rho_i$ centré en $i$, et $0 < j \le \hat\rho_i$. Posons $r = \min(\hat\rho_i - j,\, \hat\rho_{i-j})$.

- Si $\hat\rho_{i-j} \le \hat\rho_i - j$ : le palindrome centré en $i-j$ de rayon $\hat\rho_{i-j}$ est inclus dans $P$ ; son symétrique par rapport à $i$ est un palindrome centré en $i+j$ de rayon $\hat\rho_{i-j} = r$.
- Si $\hat\rho_{i-j} > \hat\rho_i - j$ : le facteur de $P$ centré en $i+j$ de rayon $\hat\rho_i - j$ est le symétrique du facteur de $P$ centré en $i-j$ de même rayon ; un facteur d'un palindrome, symétrique par rapport au centre de ce palindrome, est lui-même un palindrome. Il existe donc un palindrome centré en $i+j$ de rayon $\hat\rho_i - j = r$.

Dans les deux cas :

$$\hat\rho_{i+j} \ge \min(\hat\rho_i - j,\, \hat\rho_{i-j})$$

**Condition d'égalité** : si $\hat\rho_{i-j} < \hat\rho_i - j$ (palindrome miroir strictement à l'intérieur de $P$), alors $\hat\rho_{i+j} = \hat\rho_{i-j}$, car une extension centrée en $i+j$ se symétriserait en une extension centrée en $i-j$, contredisant la maximalité de $\hat\rho_{i-j}$. Si $\hat\rho_{i-j} \ge \hat\rho_i - j$, on a seulement $\hat\rho_{i+j} \ge \hat\rho_i - j$, avec égalité si et seulement si le palindrome centré en $i+j$ ne peut pas être étendu d'un cran (bord du mot atteint ou $u[i-\hat\rho_i-1] \ne u[i+\hat\rho_i+1]$).

### Q12
#### Solution
On applique l'algorithme 2 non pas à $u$ mais à $u^{\#}$ (longueur $2n+1$) : d'après Q6, tous les palindromes de $u^{\#}$ sont impairs, centrés sur l'une des $2n+1$ positions, et le nombre de palindromes de $u^{\#}$ centrés en $i$ vaut $T[i]+1$ (rayons $0$ à $T[i]$). D'après Q7–Q8, chaque palindrome de $u$ correspond à exactement deux facteurs palindromes de $u^{\#}$, et les seuls facteurs palindromes de $u^{\#}$ qui ne correspondent à aucun palindrome de $u$ sont les $n+1$ # isolés (qui se réduisent au mot vide, exclu). Donc :

$$\text{nb pal}(u^{\#}) = \sum_{i=0}^{2n} \bigl(T[i]+1\bigr) = 2\,\text{nb pal}(u) + (n+1)$$

$$\boxed{\text{nb pal}(u) = \frac{1}{2}\left(\sum_{i=0}^{2n} \bigl(T[i]+1\bigr) - (n+1)\right)}$$

(Si l'on applique l'algorithme 2 directement à $u$, $\sum_i (T[i]+1)$ ne compte que les palindromes impairs de $u$ ; les palindromes pairs se lisent sur les centres # de $u^{\#}$.)

### Q13
#### Solution
À chaque succès de la boucle `tant que`, $T[i]$ augmente de 1 et $k$ devient $i$ : la quantité $k + T[k]$ (bord droit du plus grand palindrome trouvé) augmente alors strictement de 1, et elle reste $\le |u|-1$ ; de plus, dans la branche `min`, on a $i + T[i] \le k + T[k]$. Le nombre total de succès de la boucle `tant que` sur tout l'algorithme est donc au plus $|u|-1$, et chaque position $i$ coûte $O(1)$ hors succès. D'où :

$$\boxed{\text{complexité : } O(|u|) \text{ en temps, } O(|u|) \text{ en mémoire (tableau } T\text{)}}$$

## Partie II — Traversée de rivière

### Q14
#### Solution
```ocaml
let caillou_vide c =
  let rec cherche i =
    if c.(i) = 0 then i else cherche (i + 1)
  in
  cherche 0
```

(Une fois tous les randonneurs engagés, il reste exactement un caillou libre.)

### Q15
#### Solution
```ocaml
let echange c i j =
  let c' = Array.copy c in
  c'.(i) <- c.(j);
  c'.(j) <- c.(i);
  c'
```

Le tableau initial n'est pas modifié : on permute les deux cases dans une copie.

### Q16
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

(Le randonneur survolé peut être un 1 ou un 2 : tout randonneur présent sur le caillou intermédiaire convient.)

### Q18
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

Chaque mouvement permis produit un nouvel état (copie du chemin dont on échange deux cailloux) ; la liste retournée contient tous les états suivants possibles.

### Q19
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

Parcours en largeur du graphe des états (une arête = un mouvement de Q18) : `passage nG nD` renvoie le **nombre minimal de coups** pour passer de $[1;\dots;1;0;2;\dots;2]$ à $[2;\dots;2;0;1;\dots;1]$. Ce nombre vaut $n_G n_D + n_G + n_D$ (chaque paire de randonneurs de camps opposés doit se croiser exactement une fois par un saut, auxquels s'ajoutent les avances) :

$$\boxed{\text{passage } 3\ 2 = 3\times2 + 3 + 2 = 11 \text{ coups}}$$

## Partie III — Calcul d'une coupe minimum d'un graphe

**III.1 — Contraction d'arête.**

### Q20
#### Solution
D'après la définition de la contraction, $G_0/(s_5 s_6)$ a pour ensemble de sommets $S \setminus \{s_5, s_6\} \cup \{(s_5 s_6)\}$ ; pour toute arête $(r, s_5)$ ou $(r, s_6)$ de $G_0$ avec $r \notin \{s_5, s_6\}$, on ajoute une arête $(r, (s_5 s_6))$ (deux arêtes si les deux existent, multiplicité conservée) ; les arêtes entre $s_5$ et $s_6$ deviennent des boucles et disparaissent ; les autres arêtes sont conservées. Autrement dit, le multiset des arêtes de $G_0/(s_5 s_6)$ est :

$$A(G_0/(s_5 s_6)) = \{\text{arêtes de } G_0 \text{ ne touchant ni } s_5 \text{ ni } s_6\} \cup \{(r, (s_5 s_6)) : (r,s_5) \in A \text{ ou } (r,s_6) \in A,\ r \neq s_5, s_6\}$$

La liste concrète des arêtes de $G_0$ figure sur la figure 2 (image non lisible dans l'extraction texte) : le graphe contracté, à 5 sommets, s'en déduit arête par arête en fusionnant $s_5$ et $s_6$ et en reliant $(s_5 s_6)$ au multiset des voisins de $s_5$ et de $s_6$ (limite signalée dans la revue).

### Q21
#### Solution
Récurrence sur le nombre de contractions ayant formé le supersommet $u$. Si $u = \{s\}$ (aucune contraction), le chemin trivial convient. Sinon, $u$ résulte de la fusion de deux supersommets $u_1$ et $u_2$ par contraction d'une arête $(a, b)$ du graphe courant, avec $a \in S_{u_1}$ et $b \in S_{u_2}$. Toute arête d'un graphe contracté provient d'une arête de $G_0$ (contraction ne crée que des boucles, supprimées) : il existe donc $(s', t') \in A(G_0)$ avec $s' \in S_{u_1}$, $t' \in S_{u_2}$, et cette arête a été contractée. Par hypothèse de récurrence, il existe dans $G_0$ un chemin de $s$ à $s'$ à l'intérieur de $S_{u_1}$ et un chemin de $t'$ à $t$ à l'intérieur de $S_{u_2}$, dont toutes les arêtes ont été contractées. En les concaténant avec l'arête $(s', t')$ :

$$\Gamma = \Gamma_1 \cup \{(s', t')\} \cup \Gamma_2$$

on obtient un chemin de $s$ à $t$ dans $G_0$ dont chaque arête a été contractée.

### Q22
#### Solution
Soit $(S_1', S_2')$ une coupe de $G/st$. En plaçant $s$ et $t$ du même côté que le supersommet $(st)$, on obtient une coupe $(S_1, S_2)$ de $G$ : les arêtes de $G$ entre $S_1$ et $S_2$ correspondent exactement aux arêtes de $G/st$ entre $S_1'$ et $S_2'$ (les arêtes entre $s$ et $t$ deviennent des boucles, qui ne coupent rien des deux côtés). Toute coupe de $G/st$ a donc même taille qu'une coupe de $G$, d'où :

$$\boxed{\text{taille min d'une coupe de } G/st \ \ge\ \text{taille min d'une coupe de } G}$$

### Q23
#### Solution
($\Rightarrow$) Supposons $(s,t)$ arête de **toutes** les coupes minimum de $G$, et supposons par l'absurde que $G/st$ possède une coupe minimum $C'$ de même taille que celles de $G$. En relevant $C'$ en une coupe $C$ de $G$ avec $s$ et $t$ du même côté, on a $|C| = |C'|$, donc $C$ est une coupe minimum de $G$ ne contenant pas l'arête $(s,t)$ (ses extrémités sont du même côté), contradiction.

($\Leftarrow$) Si une coupe minimum $C$ de $G$ ne contient pas $(s,t)$, alors $s$ et $t$ sont du même côté de $C$ ; $C$ induit alors une coupe de $G/st$ de même taille (l'arête $(s,t)$ ne coupe pas $C$ et devient une boucle). Avec Q22, les tailles minimum sont égales. Par contraposée :

$$\boxed{\text{la coupe min de } G/st \text{ est strictement plus grande que celle de } G \iff (s,t) \text{ appartient à toutes les coupes min de } G}$$

**III.2 — Premier algorithme (Karger).**

### Q24
#### Solution
En enchaînant les contractions de l'énoncé, les supersommets successifs sont $(s_5 s_6)$, puis $(s_5 s_6 s_2)$, puis $(s_1 s_4)$, puis $(s_5 s_6 s_2 s_3)$. Il ne reste que deux supersommets : l'algorithme renvoie la coupe

$$\boxed{\bigl(\{s_1, s_4\},\ \{s_2, s_3, s_5, s_6\}\bigr)}$$

dont la taille est le nombre d'arêtes de $G_0$ reliant ces deux ensembles (multiplicités comprises). Pour décider si c'est une coupe minimum, il faut comparer cette taille à celles des $2^6 - 2$ coupes de $G_0$ (ou exhiber une coupe strictement plus petite) ; ce décompte se lit sur la figure 2, image non lisible dans l'extraction texte : la méthode est donnée, la valeur numérique n'est pas déductible du texte seul (limite signalée dans la revue).

### Q25
#### Solution
Chaque arête $(s, t) \in A$ contribue 1 à $d(s)$ et 1 à $d(t)$. En sommant sur tous les sommets, chaque arête — y compris chaque arête parallèle d'un multigraphe — est comptée exactement deux fois :

$$\boxed{\sum_{s \in S} d(s) = 2|A|}$$

### Q26
#### Solution
Le degré moyen vaut $\frac{1}{|S|}\sum_{s \in S} d(s) = \frac{2|A|}{|S|}$, donc il existe un sommet $s_0$ de degré $d(s_0) \le \frac{2|A|}{|S|}$. La coupe « singleton » $(\{s_0\}, S \setminus \{s_0\})$ a pour taille exactement $d(s_0)$ ; une coupe minimum étant de taille minimale :

$$\boxed{|C_{\min}| \le d(s_0) \le \frac{2|A|}{|S|}}$$

### Q27
#### Solution
Tirer une arête uniformément dans $A$, c'est choisir chaque arête avec la probabilité $\frac{1}{|A|}$. Les arêtes qui traversent $C$ sont au nombre de $|C| = |C_{\min}|$, donc, avec Q26 :

$$\boxed{P(\text{l'arête tirée traverse } C) = \frac{|C|}{|A|} \le \frac{2|A|/|S|}{|A|} = \frac{2}{|S|}}$$

### Q28
#### Solution
Notons $G_i$ le graphe courant lorsqu'il reste $i$ sommets ($i$ décroissant de $|S|$ à 3). Tant qu'aucune arête de $C$ n'a été contractée, $C$ reste une coupe de $G_i$ de taille $|C|$, et d'après Q22 la coupe minimum de $G_i$ est au moins de taille $|C|$ : elle vaut donc exactement $|C|$. En appliquant Q26 à $G_i$ : $|C| \le \frac{2|A_i|}{i}$, soit $|A_i| \ge \frac{i\,|C|}{2}$. La probabilité de tirer une arête de $C$ à cette étape est $\frac{|C|}{|A_i|} \le \frac{2}{i}$, donc celle de ne pas en tirer est $\ge \frac{i-2}{i}$. Les tirages étant indépendants :

$$P(\text{Karger renvoie } C) \ge \prod_{i=3}^{|S|} \frac{i-2}{i} = \frac{1 \cdot 2 \cdots (|S|-2)}{3 \cdot 4 \cdots |S|}$$

$$\boxed{P(\text{Karger renvoie } C) \ge \frac{2}{|S|(|S|-1)}}$$

### Q29
#### Solution
L'algorithme 3 renvoie exactement une coupe ; les événements « renvoie la coupe $C$ » sont deux à deux disjoints, donc $\sum_{C \text{ coupe min}} P(\text{renvoie } C) \le 1$. Si $m$ désigne le nombre de coupes minimum, chacune a une probabilité $\ge \frac{2}{|S|(|S|-1)}$ d'après Q28, d'où :

$$m \cdot \frac{2}{|S|(|S|-1)} \le 1$$

$$\boxed{m \le \frac{|S|(|S|-1)}{2}}$$

**III.3 — Deuxième algorithme (amplification).**

### Q30
#### Solution
Les $N$ exécutions de `Karger(G,2)` sont indépendantes et repartent de $G$ à chaque fois ; chacune échoue (ne renvoie pas une coupe minimum) avec probabilité au plus $1 - \frac{2}{|S|(|S|-1)}$. Toutes échouent simultanément avec probabilité :

$$\boxed{P(\text{échec de KargerAmplifie}) \le \left(1 - \frac{2}{|S|(|S|-1)}\right)^{N}}$$

### Q31
#### Solution
En appliquant $1 + x \le e^x$ à $x = -\frac{2}{|S|(|S|-1)}$ (Q30) :

$$P(\text{succès}) \ge 1 - e^{-2N/(|S|(|S|-1))}$$

Cette probabilité dépasse $1 - c$ dès que $e^{-2N/(|S|(|S|-1))} \le c$, c'est-à-dire :

$$N \ge \frac{|S|(|S|-1)}{2} \ln\frac{1}{c}$$

$$\boxed{N_{\min} = \left\lfloor \frac{|S|(|S|-1)}{2}\ln\frac{1}{c} \right\rfloor + 1}$$

(Avec la cible $1 - \frac{1}{N}$, on obtient $N \approx \frac{|S|(|S|-1)}{2}\ln N$, soit $N = \Theta(|S|^2 \ln |S|)$.)

### Q32
#### Solution
**Algorithmes de type Monte Carlo.** Le temps d'exécution est borné de façon déterministe ($|S|-2$ contractions, chacune en temps polynomial), mais la réponse peut être fausse : la probabilité de renvoyer une coupe non minimum est strictement positive (au plus $1 - \frac{2}{|S|(|S|-1)}$ par exécution, rendu arbitrairement petit mais non nul par amplification). Un algorithme de Las Vegas serait toujours correct avec un temps d'exécution aléatoire ; ici, rien ne vérifie le résultat, donc ce n'est pas Las Vegas.

**III.4 — Implémentation en langage C.**

### Q33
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

On accède directement au nombre de sommets (`G.n`) et au nombre d'arêtes (`G.m`).

### Q34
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

La contraction est enregistrée dans la structure Union-Find ; la liste des arêtes de `G` n'est pas modifiée (les arêtes internes à un même supersommet seront simplement ignorées au comptage, Q35).

### Q35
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

Les arêtes dont les deux extrémités appartiennent au même supersommet sont les boucles du graphe contracté final : elles ne traversent pas la coupe et ne sont pas comptées.

### Q36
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

### Q37
#### Solution
`Trouver` et `Unir` (compression de chemin + union par rang) coûtent $O(\alpha(|S|))$ chacune, où $\alpha$ est l'inverse de la fonction d'Ackermann (quasi constante). La boucle `while` ne peut réussir que $|S|-2$ contractions ; en ne comptant que les itérations utiles (tirage d'une arête non boucle), chacune coûte $O(\alpha(|S|))$, et le comptage final parcourt les $|A|$ arêtes. Au pire des cas :

$$\boxed{O\bigl((|S| + |A|)\,\alpha(|S|)\bigr) \ \approx\ O(|A|\,\alpha(|S|))}$$

En pratique, les tirages d'arêtes-boucles (non contractées) ajoutent un nombre d'itérations espéré en $O(|A| \ln |S|)$ ; la complexité en espérance reste $O(|A| \ln |S|\, \alpha(|S|))$.

## Bilan

- **Partie I (palindromes)** : décompte naïf en $\Theta(n^3)$ (Q2) ; programmation dynamique en $O(n^2)$ via $P[i][j] = (u_i = u_{j-1}) \wedge P[i+1][j-1]$ (Q3–Q5) ; la transformation $u^{\#}$ ne contient que des palindromes impairs (Q6), chaque palindrome de $u$ y donne exactement deux palindromes (Q7–Q9) ; Manacher calcule tous les rayons en $O(n)$ (Q11–Q13) et $\text{nb pal}(u) = \frac{1}{2}\bigl(\sum_i (T[i]+1) - (n+1)\bigr)$ sur $u^{\#}$ (Q12). Q1 : 6 palindromes dans `babb`.
- **Partie II (rivière, OCaml)** : état = tableau d'entiers (1, 2, 0) ; fonctions de test de motifs (avance/saut, gauche/droite), fonction de transition retournant tous les états suivants, puis parcours en largeur ; nombre minimal de coups $n_G n_D + n_G + n_D$, donc `passage 3 2 = 11`.
- **Partie III (coupe minimum, Karger)** : lemme des poignées de main $\sum d(s) = 2|A|$ (Q25) ; toute coupe min a taille $\le 2|A|/|S|$ (Q26) ; probabilité de succès d'une exécution $\ge \frac{2}{|S|(|S|-1)}$ (Q28), d'où au plus $\frac{|S|(|S|-1)}{2}$ coupes minimum (Q29) ; amplification : $N_{\min} \approx \frac{|S|(|S|-1)}{2}\ln\frac{1}{c}$ pour une probabilité de succès $> 1-c$ (Q30–Q31) ; algorithmes de type **Monte Carlo** (Q32) ; en C, Union-Find + tirages aléatoires, complexité $O((|S|+|A|)\alpha(|S|))$ (Q33–Q37).
- **Limites** : figures 1 et 2 non OCRisées → Q20 et Q24 traitées par la méthode, réponses symboliques déductibles du texte, aucune valeur inventée (voir revue).
