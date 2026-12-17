# CCINP MPI — Informatique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/68f827061e11a40c2a5822f06eccbae3b0ee968f#diff-61642408a1343979a9f43a5ef959463a62a81450847a16a4876489efcca43ed5) |

## Présentation du sujet

Épreuve d'informatique du concours CCINP, filière MPI, session 2023 (épreuve mutualisée avec E3A-Polytech, code MPI5IN), durée 4 h, calculatrices interdites. Le sujet comporte **trois parties indépendantes et 37 questions** :

- **Partie I — Palindromes (Q1 à Q13)** : dénombrement des facteurs palindromes d'un mot ; algorithme naïf, programmation dynamique, transformation $u^{\#}$, rayons des palindromes et algorithme de Manacher, complexité linéaire.
- **Partie II — Traversée de rivière (Q14 à Q19)** : modélisation du gué par un tableau d'entiers, fonctions OCaml de test et de transition, résolution par parcours en largeur du graphe des états.
- **Partie III — Calcul d'une coupe minimum d'un graphe (Q20 à Q37)** : contraction d'arêtes, algorithme de Karger, minoration de la probabilité de succès et nombre de coupes minimum, amplification, puis implémentation en C avec la structure Union-Find.

## Partie I — Palindromes

### Q1
#### Solution
$u = b\,a\,b\,b$. Facteurs palindromes, par longueur croissante : les quatre lettres seules $b$, $a$, $b$, $b$ ;
le facteur de longueur 2 $bb$ ; le facteur de longueur 3 $bab$ ; le facteur $babb$ de longueur 4 n'est pas un palindrome. Au total :

$$\boxed{6 \text{ palindromes}}$$

### Q2
#### Solution
Posons $n=|u|$. Trois boucles imbriquées ($i$, $j$, $k$) ;
chaque comparaison de la boucle interne est en $O(1)$, d'où un coût au pire en $O(|u|^3)$. Le pire cas est atteint par exemple pour $u = a^n$ : tous les facteurs sont des palindromes, la boucle interne va toujours à son terme, soit $\sum_{0 \le i < j < n} (j-i) = \frac{n(n-1)(n+1)}{6}$ comparaisons.

$$\boxed{\text{complexité au pire des cas : } \Theta(|u|^3)}$$

L'algorithme imprimé omet les facteurs se terminant en $u_{n-1}$ et compte à tort les couples $j\le i$ dont la boucle interne est vide.
Pour obtenir le bon décompte, il faut faire varier $j$ de $i+1$ à $n$ et comparer $u_k$ à $u_{i+j-1-k}$. Ces corrections conservent la complexité cubique.

### Q3
#### Solution
Une lettre seule est toujours un palindrome. Un facteur de longueur 2 est un palindrome si et seulement si ses deux lettres sont égales. Son intérieur est vide, donc exclu par la définition 2. Pour $j-i\ge 3$, la lecture en sens inverse échange les extrémités et renverse le facteur intérieur. On obtient donc

$$u[i,j] \text{ palindrome} \iff u_i = u_{j-1} \text{ et } u[i+1,\,j-1] \text{ palindrome}$$

### Q4
#### Solution
On initialise $P[i][i+1]$ à vrai. On donne aussi à $P[i][i]$ la valeur vraie à titre auxiliaire pour traiter la longueur 2. Seuls les couples $i<j$ représentent des occurrences à compter. D'après Q3, pour $j\ge i+2$ on a

$$P[i][j] = \bigl(u_i = u_{j-1}\bigr) \wedge P[i+1][j-1]$$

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
Dans $u^{\#} = \#\,u_0\,\#\,u_1\,\#\cdots\#\,u_{n-1}\,\#$, les positions d'indice pair sont des # et celles d'indice impair des lettres. Soit $w$ un facteur de $u^{\#}$ de longueur paire $2m$ commençant à la position $p$ ;
ses deux caractères centraux sont aux positions $p+m-1$ et $p+m$, d'indices consécutifs donc de parités différentes : l'un est un #, l'autre une lettre de $\Sigma$. Comme $\# \notin \Sigma$, ils sont distincts, donc $w$ n'est pas un palindrome :

$$\boxed{\text{tout palindrome de } u^{\#} \text{ est de longueur impaire}}$$

### Q7
#### Solution
Soit $v = u[i,\,i+2k+1]$ un palindrome impair de $u$. Dans $u^{\#}$, la lettre $u_m$ occupe la position $2m+1$.
Les deux palindromes de $u^{\#}$ correspondant à $v$ sont le facteur « lettres de $v$ séparées par des # » et le même facteur bordé d'un # de chaque côté,
soit $u^{\#}[2i+1,\,2i+4k+2]$ (longueur $4k+1$) et $u^{\#}[2i,\,2i+4k+3]$ (longueur $4k+3$),
tous deux centrés sur la lettre $u_{i+k}$, position $2i+2k+1$ de $u^{\#}$. Ce sont bien des palindromes puisque $v$ en est un (les # ajoutés sont symétriques et $\# \notin \Sigma$).

### Q8
#### Solution
Soit $v = u[i,\,i+2k]$ un palindrome pair de $u$ ($k \ge 1$).
Les deux palindromes de $u^{\#}$ correspondants sont $u^{\#}[2i+1,\,2i+4k]$ (longueur $4k-1$) et $u^{\#}[2i,\,2i+4k+1]$ (longueur $4k+1$),
tous deux centrés sur le # de position $2i+2k$, situé entre $u_{i+k-1}$ et $u_{i+k}$ dans $u^{\#}$.

### Q9
#### Solution
Stratégie déduite de Q6–Q8 : construire $u^{\#}$ ; tout palindrome de $u^{\#}$ est impair et centré sur un caractère de $u^{\#}$ (lettre ou #) ;
chaque palindrome $v$ de $u$ fournit exactement deux facteurs palindromes de $u^{\#}$ (avec et sans les # extérieurs), et réciproquement ôter les # de tout facteur palindrome de $u^{\#}$ (autre qu'un # isolé) redonne un palindrome de $u$.
On ramène donc le problème à la recherche de tous les palindromes de $u^{\#}$ en développant autour de chacun des $2n+1$ centres ; chaque palindrome de $u$ est alors obtenu exactement deux fois. Le calcul des rayons maximaux et du nombre d'occurrences prend $O(n^2)$ par développement direct et $O(n)$ avec Manacher (Q10–Q13). La liste explicite des occurrences peut avoir une taille quadratique.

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

Chaque palindrome impair est compté une seule fois, à son centre et à son rayon. On admet le rayon zéro pour une lettre seule, comme dans l'exemple de la définition 3. Pour $u=a^n$, tous les facteurs de longueur impaire sont palindromes, ce qui maximise le nombre de succès. Pour chaque longueur $2h+1\le n$, il y a $n-2h$ départs possibles. La somme des termes de cette progression arithmétique vaut

$$\sum_{h=0}^{\lfloor(n-1)/2\rfloor}(n-2h)=\left\lfloor\frac{(n+1)^2}{4}\right\rfloor.$$

Il reste au plus un test infructueux par centre.

$$\boxed{\text{complexité au pire des cas : } \Theta(|u|^2)}$$

### Q11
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

### Q12
#### Solution
On applique l'algorithme 2 à $u^{\#}$ (longueur $2n+1$) : d'après Q6, tous les palindromes de $u^{\#}$ sont impairs, centrés sur l'une des $2n+1$ positions,
et le nombre de palindromes de $u^{\#}$ centrés en $i$ vaut $T[i]+1$ (rayons $0$ à $T[i]$).
D'après Q7–Q8, chaque palindrome de $u$ correspond à exactement deux facteurs palindromes de $u^{\#}$, et les seuls facteurs palindromes de $u^{\#}$ qui ne correspondent à aucun palindrome de $u$ sont les $n+1$ # isolés (qui se réduisent au mot vide, exclu). Donc :

$$
\begin{aligned}
\text{nb pal}(u^{\#}) &= \sum_{i=0}^{2n} \bigl(T[i]+1\bigr)\\
&=2\,\text{nb pal}(u)+(n+1).
\end{aligned}
$$

$$\boxed{\text{nb pal}(u) = \frac{1}{2}\left(\sum_{i=0}^{2n} \bigl(T[i]+1\bigr) - (n+1)\right)}$$

(Si l'on applique l'algorithme 2 directement à $u$, $\sum_i (T[i]+1)$ ne compte que les palindromes impairs de $u$ ; les palindromes pairs se lisent sur les centres # de $u^{\#}$.)

### Q13
#### Solution
Pour un mot non vide, suivons le bord droit $B=k+T[k]$, initialement nul. Au début du traitement de $i$, les rayons des centres précédents sont exacts, car la Q11 donne un rayon initial valide et la boucle l'étend jusqu'au premier échec.

- Si $i>B$, le premier succès porte le bord à $i+1>B$.
- Si $i\le B$, on initialise $T[i]$ au minimum de $T[2k-i]$ et de $B-i$. Si $T[i]<B-i$, la Q11 garantit que le rayon est déjà maximal. Sinon, le premier succès éventuel porte le bord à $B+1$.

À chaque succès, $k$ devient $i$ et les succès suivants au même centre augmentent le bord de 1. Le bord croît donc d'au moins 1 par succès sans dépasser $|u|-1$. Il y a au plus $|u|-1$ succès et un seul test d'arrêt par centre. L'initialisation et le reste du parcours sont linéaires.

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

$$\boxed{\text{passage } 3\ 2 = 3\times2 + 3 + 2 = 11 \text{ coups}}$$

## Partie III — Calcul d'une coupe minimum d'un graphe

**III.1 — Contraction d'arête.**

### Q20
#### Solution
Posons $x=(s_5s_6)$. Les sommets sont $s_1,s_2,s_3,s_4,x$. D'après la figure 2, les deux arêtes entre $s_5$ et $s_6$ disparaissent. Les deux arêtes issues de $s_3$ deviennent parallèles. Le graphe contracté a donc **six arêtes**, énumérées avec leurs multiplicités.

$$\boxed{(s_1,s_4),\ (s_1,x),\ (s_4,x),\ (s_2,x),\ (s_3,x),\ (s_3,x)}$$

### Q21
#### Solution
Raisonnons par récurrence sur le nombre de contractions. Au départ, chaque bloc est un singleton et le chemin trivial convient. Une contraction ne change pas les blocs autres que les deux blocs fusionnés $S_{u_1}$ et $S_{u_2}$.

Si $s$ et $t$ sont dans le même ancien bloc, le chemin fourni par l'hypothèse de récurrence convient encore. Sinon, quitte à échanger les indices, $s\in S_{u_1}$ et $t\in S_{u_2}$.
Chaque contraction conserve l'origine des arêtes restantes en remplaçant seulement leurs extrémités. L'arête choisie entre $u_1$ et $u_2$ provient donc d'une arête $(s',t')$ de $G_0$ joignant ces blocs.

Par récurrence, on relie $s$ à $s'$ dans le premier bloc et $t'$ à $t$ dans le second par des chemins d'arêtes déjà contractées. On les concatène avec $(s',t')$, qui vient d'être contractée. On obtient le chemin demandé dans $G_0$.

### Q22
#### Solution
Pour les Q22 et Q23, on suppose $|S|\ge 3$ afin que le graphe contracté admette encore une coupe.

Soit $(S_1', S_2')$ une coupe de $G/st$.
En plaçant $s$ et $t$ du même côté que le supersommet $(st)$,
on obtient une coupe $(S_1, S_2)$ de $G$ : les arêtes de $G$ entre $S_1$
et $S_2$ correspondent exactement aux arêtes de $G/st$ entre $S_1'$ et $S_2'$ (les arêtes entre $s$ et $t$ deviennent des boucles, qui ne coupent rien des deux côtés).
Toute coupe de $G/st$ a donc même taille qu'une coupe de $G$, d'où :

$$\boxed{\text{taille min d'une coupe de } G/st \ \ge\ \text{taille min d'une coupe de } G}$$

### Q23
#### Solution
($\Leftarrow$) Supposons $(s,t)$ arête de **toutes** les coupes minimum de $G$, et supposons par l'absurde que $G/st$ possède une coupe minimum $C'$ de même taille que celles de $G$.
En relevant $C'$ en une coupe $C$ de $G$ avec $s$ et $t$ du même côté,
on a $|C| = |C'|$, donc $C$ est une coupe minimum de $G$ ne contenant pas l'arête $(s,t)$ (ses extrémités sont du même côté), contradiction. Avec Q22, la taille minimum augmente donc strictement.

($\Rightarrow$) Si une coupe minimum $C$ de $G$ ne contient pas $(s,t)$,
alors $s$ et $t$ sont du même côté de $C$ ;
$C$ induit alors une coupe de $G/st$ de même taille (l'arête $(s,t)$ ne coupe pas $C$ et devient une boucle). Avec Q22, les tailles minimum sont égales. Par contraposée, si la taille augmente strictement, toute coupe minimum de $G$ contient $(s,t)$.

$$\boxed{\text{la coupe min de } G/st \text{ est strictement plus grande que celle de } G \iff (s,t) \text{ appartient à toutes les coupes min de } G}$$

**III.2 — Premier algorithme (Karger).**

Pour Karger, on suppose $G$ **connexe** et $n=|S|\ge 2$. On identifie les coupes qui ne diffèrent que par l'ordre des deux parts. Comme l'indique le texte, l'algorithme 3 s'arrête dès qu'il reste deux sommets. Il faut donc effectuer $n-2$ contractions, sans exécuter le corps de boucle à l'indice 2.

### Q24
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

$$\boxed{P(\text{l'arête tirée traverse } C) = \frac{|C|}{|A|} \le \frac{2}{|S|}}$$

La borne est atteinte sur un cycle de $n\ge 3$ sommets. Une coupe y traverse au moins deux arêtes car il faut changer de part puis revenir à la part de départ. Isoler un sommet suffit pour atteindre deux arêtes sur les $n$ du cycle. Pour $n=2$, toutes les arêtes traversent l'unique coupe.

### Q28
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

$$\boxed{P(\text{Karger renvoie } C) \ge \frac{2}{|S|(|S|-1)}}$$

### Q29
#### Solution
L'algorithme 3 renvoie exactement une coupe ; les événements « renvoie la coupe $C$ » sont deux à deux disjoints, donc $\sum_{C \text{ coupe min}} P(\text{renvoie } C) \le 1$. Si $m$ désigne le nombre de coupes minimum, chacune a une probabilité $\ge \frac{2}{|S|(|S|-1)}$ d'après Q28, d'où :

$$m \cdot \frac{2}{|S|(|S|-1)} \le 1$$

$$\boxed{m \le \frac{|S|(|S|-1)}{2}}$$

L'hypothèse de connexité manque dans l'énoncé. Sans elle, Karger peut manquer d'arêtes avant d'atteindre deux sommets. Par exemple, cinq sommets isolés admettent $(2^5-2)/2=15$ coupes, toutes de taille nulle, alors que la borne annoncée vaut 10.

**III.3 — Deuxième algorithme (amplification).**

### Q30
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
#### Solution
Les algorithmes 3 et 4 sont de type **Monte Carlo**. Avec un tirage uniforme élémentaire, ils effectuent respectivement $n-2$ et $N(n-2)$ contractions, donc leur temps est borné. La suite de choix de Q24 a une probabilité positive et produit une coupe non minimale. Elle peut se répéter lors des $N$ essais. Un algorithme de Las Vegas garantirait une réponse correcte à chaque terminaison.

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
    for (int i = 0; i < G.m; i = i + 1) {
        Arete a = G.aretes[i];
        if (Trouver(subsets, a.s) != Trouver(subsets, a.t))
            compteur = compteur + 1;
    }
    return compteur;
}
```

Les arêtes dont les deux extrémités appartiennent au même supersommet sont les boucles du graphe contracté final : elles ne traversent pas la coupe et ne sont pas comptées.

### Q36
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

### Q37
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

## Bilan

- **Partie I (palindromes)** : décompte naïf en $\Theta(n^3)$ (Q2) ; programmation dynamique en $O(n^2)$ via $P[i][j] = (u_i = u_{j-1}) \wedge P[i+1][j-1]$ (Q3–Q5) ;
  la transformation $u^{\#}$ ne contient que des palindromes impairs (Q6), chaque palindrome de $u$ y donne exactement deux palindromes (Q7–Q9) ; Manacher calcule tous les rayons en $O(n)$ (Q11–Q13) et $\text{nb pal}(u) = \frac{1}{2}\bigl(\sum_i (T[i]+1) - (n+1)\bigr)$ sur $u^{\#}$ (Q12). Q1 : 6 palindromes dans `babb`.
- **Partie II (rivière, OCaml)** : état = tableau d'entiers (1, 2, 0) ; fonctions de test de motifs (avance/saut, gauche/droite), fonction de transition retournant tous les états suivants, puis parcours en largeur ; pour deux groupes non vides, nombre minimal de coups $n_G n_D + n_G + n_D$, donc `passage 3 2 = 11`.
- **Partie III (coupe minimum, Karger)** : lemme des poignées de main $\sum d(s) = 2|A|$ (Q25) ; toute coupe min a taille $\le 2|A|/|S|$ (Q26) ; sur un graphe connexe, probabilité de succès d'une exécution $\ge \frac{2}{|S|(|S|-1)}$ (Q28), d'où au plus $\frac{|S|(|S|-1)}{2}$ coupes minimum (Q29).
  Pour $N$ essais indépendants, la condition $2N\ge c\,|S|(|S|-1)\ln N$ suffit pour dépasser $1-1/N^c$ (Q30–Q31). Les algorithmes sont de type **Monte Carlo** (Q32). En C, les tirages rejetés peuvent être arbitrairement nombreux (Q33–Q37).
