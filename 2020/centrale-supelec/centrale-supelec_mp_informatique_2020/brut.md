# Centrale-Supélec MP — Informatique 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve d'option informatique, d'une durée de 4 heures, étudie **un système de vote par préférence**. La partie I construit la matrice des marges électorales et démontre le théorème de McGarvey. La partie II calcule les vainqueurs de Schulze par une adaptation de Floyd-Warshall. La partie III réduit SAT à un problème de sélection de candidats. Les programmes sont écrits en Caml ; seuls `Array`, `List` et les fonctions de base sont utilisés.

## Partie I — Vote par préférence

### I.A — Premier exemple

### Q1
#### Solution

Pour deux candidats distincts, le premier rencontré sur un bulletin détermine la contribution de celui-ci : $+1$ si c'est $i$, $-1$ si c'est $j$. On somme ces contributions. Pour un candidat comparé à lui-même, on renvoie la valeur diagonale conventionnelle $0$.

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

### I.B — Deuxième exemple

### Q2
#### Solution

Le candidat 0 précède chacun de ses adversaires sur trois bulletins contre un. Les candidats 1 et 2 se précèdent mutuellement sur deux bulletins chacun. Le graphe réduit aux arcs de poids strictement positif est donc

$$1 \xleftarrow{2} 0 \xrightarrow{2} 2.$$

Dans l'ordre $0,1,2$, **la matrice d'adjacence** est

$$M=\begin{pmatrix}0&2&2\\-2&0&0\\-2&0&0\end{pmatrix}.$$

### I.C — Construction du graphe de préférence

### Q3
#### Solution

Pour $i\ne j$, notons $N_{ij}$ le nombre de bulletins plaçant $i$ avant $j$. La marge est $M[i,j]=N_{ij}-N_{ji}$. Échanger les indices change son signe et la diagonale est nulle : **$M$ est antisymétrique**.

Chaque bulletin classe exactement l'un des deux candidats avant l'autre, donc $N_{ji}=p-N_{ij}$. Il vient

$$M[i,j]=2N_{ij}-p.$$

**Tous les coefficients hors diagonale ont la parité de $p$.**

### Q4
#### Solution

On examine chaque bulletin de gauche à droite. Un candidat $i$ précède exactement les candidats du suffixe restant : pour chacun d'eux, on actualise les deux marges opposées.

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

Chaque paire non ordonnée est traitée une fois par bulletin. Le tableau renvoyé contient donc les sommes des contributions de Q1.

### I.D — Théorème de McGarvey

### Q5
#### Solution

Soit $L$ la liste de tous les candidats autres que $i$ et $j$, dans un ordre quelconque. On prend les deux bulletins suivants, où $L^{\mathrm{rev}}$ désigne la liste renversée :

- $i,j$, puis $L$ ;
- $L^{\mathrm{rev}}$, puis $i,j$.

Tous deux placent $i$ avant $j$. Deux candidats de $L$ sont classés en sens contraires sur les deux bulletins. De même, un candidat de $L$ est une fois après et une fois avant chacun de $i,j$. Les seules marges non nulles sont donc $+2$ en $(i,j)$ et $-2$ en $(j,i)$. **Cette urne réalise $E_{i,j,n}$.**

### Q6
#### Solution

La réunion des urnes conserve toutes les occurrences de bulletins, même identiques. Les contributions à chaque duel s'ajoutent coefficient par coefficient :

$$\boxed{M_3=M_1+M_2}.$$

### Q7
#### Solution

Pour chaque paire $i<j$, posons $v=M[i,j]$.

- Si $v>0$, prenons $v/2$ exemplaires de l'urne de Q5 orientée de $i$ vers $j$.
- Si $v<0$, prenons $|v|/2$ exemplaires de l'urne orientée de $j$ vers $i$.
- Si $v=0$, n'ajoutons rien.

Ces multiplicités sont entières par parité. Pour chaque paire, on obtient $v$ et $-v$ aux deux positions prescrites, sans modifier les autres paires. La diagonale de $M$ est nécessairement nulle. Par Q6, **la réunion des urnes ainsi construites a pour matrice $M$**, ce qui démontre le théorème.

### Q8
#### Solution

La fonction locale `ajoute_deux a b` ajoute les deux bulletins de Q5 dans le sens favorable à `a` contre `b`. `List.rev_append l [a; b]` place la liste renversée des autres candidats avant `a` et `b`.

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

Le triangle supérieur est parcouru une seule fois ; Q7 établit la correction de la fonction.

### Q9
#### Solution

Le balayage des paires coûte $\Theta(n^2)$. Pour une paire $(i,j)$, le code construit $|M[i,j]|/2$ couples de bulletins, en temps $\Theta(n)$ par couple. En comptant les opérations sur les entiers en temps constant, le coût est donc

$$\Theta\!\left(n^2+n\sum_{i<j}|M[i,j]|\right).$$

Par antisymétrie, le maximum $q$ des coefficients est aussi leur maximum en valeur absolue. La somme est majorée par $\binom n2 q$, borne atteinte si tout le triangle supérieur vaut $q$. Le **temps dans le pire cas** est ainsi

$$\boxed{\Theta(n^2+n^3q)}.$$

Le terme quadratique subsiste pour la matrice nulle.

## Partie II — Recherche du vainqueur

### II.A — Vainqueur de Condorcet

### Q10
#### Solution

Une marge sortante positive ou nulle signifie qu'au moins autant d'électeurs préfèrent le candidat considéré à son adversaire que l'inverse. **Un vainqueur de Condorcet ne perd donc aucun duel électoral** : il gagne ou fait match nul face à chacun des autres candidats.

### Q11
#### Solution

On garde les indices des lignes dont aucun coefficient n'est négatif. La diagonale nulle ne change pas ce test.

```ocaml
let condorcet (m : int array array) : candidat list =
  let gagnants = ref [] in
  for i = Array.length m - 1 downto 0 do
    if Array.for_all (fun v -> v >= 0) m.(i) then
      gagnants := i :: !gagnants
  done;
  !gagnants
```

### Q12
#### Solution

Prenons l'urne `[[0; 1; 2]; [1; 2; 0]; [2; 0; 1]]`. Chacun des duels figurés ci-dessous est remporté par deux voix contre une :

$$0\xrightarrow{1}1\xrightarrow{1}2\xrightarrow{1}0.$$

Les arcs inverses sont de poids $-1$. **Chaque candidat perd un duel ; il n'y a pas de vainqueur de Condorcet.**

### II.B — Graphe intermédiaire de Schultze

### Q13
#### Solution

Dans un chemin de $i$ à $j$, si un sommet apparaît deux fois, supprimons le tronçon qui va de la première occurrence à la seconde. Les extrémités sont inchangées et les arcs restants appartenaient au chemin initial. Leur minimum ne peut donc pas diminuer. Comme $i\ne j$, il reste au moins un arc.

En itérant cette opération, qui diminue strictement la longueur, on obtient un chemin sans répétition de poids au moins égal. Les chemins sans répétition sont en nombre fini et comprennent l'arc direct. **Le maximum sur ces chemins existe et vaut le maximum sur tous les chemins**, puisqu'ils sont eux-mêmes des chemins admissibles.

### Q14
#### Solution

Concaténons un chemin de poids $I[i,j]$ de $i$ à $j$ et un chemin de poids $I[j,k]$ de $j$ à $k$, qui existent d'après Q13. Le poids de la concaténation est le minimum de ces deux poids. Comme elle relie $i$ à $k$,

$$\boxed{\min(I[i,j],I[j,k])\le I[i,k]}.$$

### Q15
#### Solution

Avant le traitement du pivot $k$, `d.(i).(j)` pour $i\ne j$ est le meilleur poids en n'autorisant comme sommets intérieurs que $0,\ldots,k-1$. Initialement, seul l'arc direct est permis. Un chemin optimal sans répétition utilisant le nouveau pivot se décompose en deux chemins de l'étape précédente. Réciproquement, on peut concaténer deux tels chemins, quitte à effacer des répétitions. La nouvelle valeur pour trois indices distincts est donc

$$\max\bigl(d[i,j],\min(d[i,k],d[k,j])\bigr).$$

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

Un chemin sans répétition ayant $k$ pour extrémité n'utilise pas $k$ comme sommet intérieur. La ligne et la colonne du pivot n'ont donc pas à changer à cette étape, ce qui autorise les mises à jour en place. La diagonale reste nulle par convention. Après le dernier pivot, **la matrice obtenue est $I$**.

### Q16
#### Solution

La copie initiale coûte $\Theta(n^2)$ ; les trois boucles examinent $n^3$ triplets en temps constant par triplet. **Temps : $\Theta(n^3)$. Espace pour la matrice résultat : $\Theta(n^2)$.**

### Q17
#### Solution

Dijkstra usuel minimise une somme à partir d'une source, avec des poids non négatifs ; il ne calcule pas directement les valeurs demandées. Une adaptation est possible : extraire la plus grande étiquette provisoire et propager d'un sommet $u$ à son voisin $v$ la valeur $\min(d[u],M[u,v])$, en gardant la meilleure. Le choix glouton est valable car prolonger un chemin ne peut augmenter son minimum, même en présence de poids négatifs.

Sur ce graphe complet représenté par une matrice, il faut $\Theta(n^2)$ opérations par source avec recherche linéaire de la meilleure étiquette. Pour obtenir $I$, il faut recommencer pour les $n$ sources. **Pas de gain asymptotique sur Floyd-Warshall pour le problème posé.**

### II.C — Graphe de préférence de Schulze

### Q18
#### Solution

Comme $S=I-I^{\mathsf T}$, la matrice **$S$ est antisymétrique** et sa diagonale est nulle. Hors diagonale, $I[i,j]$ est le poids d'un chemin optimal non vide ; son minimum est le poids de l'un de ses arcs. Il a donc la parité de $p$ d'après Q3. Il en est de même de $I[j,i]$. Leur différence est paire : **tous les coefficients de $S$ sont pairs**.

### Q19
#### Solution

On construit une nouvelle matrice en soustrayant les deux forces de chemin opposées.

```ocaml
let graphe_schulze (d : int array array) =
  let n = Array.length d in
  Array.init n (fun i ->
    Array.init n (fun j -> d.(i).(j) - d.(j).(i)))
```

### II.D — Vainqueur de Schulze

### Q20
#### Solution

Il suffit de chercher les vainqueurs de Condorcet de la matrice $S$ calculée à partir de l'urne.

```ocaml
let schulze n (u : urne) =
  condorcet (graphe_schulze (intermediaire (depouillement n u)))
```

### Q21
#### Solution

Q4 traite les $\binom n2$ paires de chaque bulletin après une initialisation quadratique. Le dépouillement prend $\Theta((p+1)n^2)$ pour $n\ge1$. Le calcul de $I$ prend $\Theta(n^3)$, celui de $S$ prend $\Theta(n^2)$ et le test de Condorcet prend $O(n^2)$. D'où, **pour les fonctions écrites ici**,

$$\boxed{\Theta(pn^2+n^3)}.$$

### Q22
#### Solution

Supposons $i\,R_S\,j$ et $j\,R_S\,k$. Les trois sommets sont distincts, car la diagonale est nulle et deux préférences strictes opposées sont impossibles. Posons $a=I[i,j]$ et $b=I[j,k]$. Les hypothèses donnent $I[j,i]<a$ et $I[k,j]<b$. Par Q14, $I[i,k]\ge\min(a,b)$.

- Si $a\le b$, le trajet de $j$ à $i$ via $k$ donne $I[j,i]\ge\min(b,I[k,i])$. Puisque $I[j,i]<a$, on a nécessairement $I[k,i]<a$.
- Si $a>b$, le trajet de $k$ à $j$ via $i$ donne $I[k,j]\ge\min(I[k,i],a)$. Puisque $I[k,j]<b$, il faut $I[k,i]<b$.

Dans les deux cas, le retour de $k$ à $i$ est strictement plus faible que $\min(a,b)$, tandis que l'aller atteint au moins ce seuil. Ainsi $S[i,k]>0$ : **$R_S$ est transitive.**

### Q23
#### Solution

La relation stricte $R_S$ est irréflexive et transitive, donc elle n'a pas de cycle : un cycle entraînerait $i\,R_S\,i$ par transitivité. Sur l'ensemble fini non vide des candidats, il existe alors un sommet $i$ sans arc strict entrant. Sinon, en remontant indéfiniment d'un sommet à un prédécesseur, on répéterait un sommet.

Pour ce $i$, tous les coefficients $S[j,i]$ sont négatifs ou nuls. Par antisymétrie, tous les $S[i,j]$ sont positifs ou nuls. **Ce candidat est vainqueur de Condorcet pour $S$, donc vainqueur de Schulze.**

## Partie III — Satisfiabilité d'une formule de logique propositionnelle

### Q24
#### Solution

Numérotons les variables et énumérons les $2^n$ interprétations. Pour chacune, on stocke les valeurs de vérité dans un tableau et l'on teste les clauses : un accès suffit pour lire la valeur d'une variable, que l'on nie si nécessaire. On accepte dès qu'une interprétation satisfait toutes les clauses ; si aucune ne convient, on refuse.

Les $m$ occurrences de littéraux se testent en $O(m)$ par interprétation. Le coût $O(n)$ de préparation d'une interprétation est absorbé car $n\le m$. Le cas vide se décide directement. **Le coût total est $O(2^n m)$.**

### Q25
#### Solution

Notons $a_+$, $a_-$ et $a_t$ les candidats des clauses $x\vee x$, $\neg x\vee\neg x$ et $x\vee\neg x$, respectivement. Notons $b_+$ et $b_-$ les candidats des deux littéraux. Avec le champion $c$, le graphe est entièrement décrit par ses arcs positifs :

| Origine | Destination(s) | Poids de chaque arc |
|---|---|---:|
| $a_+,a_-,a_t$ | $c$ | $4$ |
| $c$ | $b_+,b_-$ | $6$ |
| $b_+$ | $a_+,a_t$ | $6$ |
| $b_-$ | $a_-,a_t$ | $6$ |

Les arcs inverses ont le poids opposé ; tous les autres coefficients valent zéro.

Si l'on conserve seulement $b_+$, tous les arcs entrant dans $a_-$ ont un poids négatif ou nul. Tout chemin de $c$ à $a_-$ a donc un poids au plus nul, tandis que l'arc de $a_-$ à $c$ vaut $4$. Si l'on conserve $b_-$, c'est $a_+$ qui bat $c$ pour la même raison. **Aucun des deux choix ne fait gagner $c$.**

### Q26
#### Solution

Disons qu'une clause est **couverte** si au moins un de ses littéraux a son candidat optionnel conservé. Si une clause $D$ n'est pas couverte, tous les arcs entrant dans $a_D$ sont négatifs ou nuls : les seuls arcs positifs qui y entraient venaient des littéraux de $D$. Ainsi $I[c,a_D]\le0$, alors que $I[a_D,c]\ge4$ par l'arc direct. Un choix qui fait gagner $c$ doit donc couvrir toutes les clauses de $\psi$.

En particulier, la clause $x\vee\neg x$ impose de garder au moins l'un de $b_x,b_{\neg x}$. Il y a $k$ variables et exactement $k$ candidats à garder. **Il en est donc retenu exactement un pour chaque variable.**

### Q27
#### Solution

**Si le choix est gagnant**, affectons à $x$ la valeur vraie si $b_x$ est retenu, et fausse sinon. Par Q26, les candidats retenus correspondent exactement aux littéraux vrais de cette interprétation. Chaque clause étant couverte, chaque clause de $\psi$, donc de $\varphi$, est vraie.

**Si $\varphi$ est satisfiable**, une interprétation qui la satisfait satisfait aussi les tautologies ajoutées. Gardons pour chaque variable le candidat de son littéral vrai. Ce choix a la taille $k$ et couvre chaque clause $D$. Pour un littéral retenu $\ell$ de $D$, le chemin

$$c\xrightarrow{6}b_\ell\xrightarrow{6}a_D$$

a pour poids $6$. De plus, chaque candidat optionnel conservé est accessible directement depuis $c$ avec le poids $6$. En sens inverse, tout chemin arrivant en $c$ finit par un arc de poids au plus $4$. Ainsi, face à chaque adversaire, la force de chemin de $c$ est strictement supérieure à celle du retour. Le champion est vainqueur de Schulze.

**Les deux instances ont donc la même réponse.** Le graphe construit est bien réalisable par une urne : sa matrice est antisymétrique à coefficients pairs, et Q7 s'applique.

### Q28
#### Solution

Soient $s$ le nombre de clauses de $\varphi$ et $m$ son nombre d'occurrences de littéraux. Pour les clauses non vides, $s\le m$ ; une clause vide permet de répondre immédiatement que la formule est insatisfiable. Le nombre $n$ de variables est au plus $m$. La transformation crée $s+n$ candidats automatiques et $2n$ optionnels. Avec le champion, le nombre de candidats est

$$N=1+s+3n\le 1+4m.$$

Initialiser la matrice demande $O(N^2)$ opérations. Les coefficients imposés se placent en parcourant les clauses et leurs occurrences, y compris les $2n$ occurrences ajoutées. La construction est polynomiale en $m$.

Si CONTROL-ADD-ALT se résolvait en temps polynomial en $N$, on construirait l'instance puis on lui appliquerait cet algorithme. Par Q27, on déciderait ainsi SAT en temps polynomial en $m$, contrairement à la conjecture. **Sous cette conjecture, un tel algorithme pour CONTROL-ADD-ALT n'existe pas.**

## Bilan

Le dépouillement additionne des marges, tandis que Schulze compare des **maxima de minima** sur les chemins. Cette comparaison stricte est transitive et garantit l'existence d'un vainqueur, même en présence d'un cycle de majorités directes. Calculer les vainqueurs pour un ensemble fixé de candidats est polynomial ; sélectionner un ensemble de candidats qui fasse gagner le champion est, par la réduction de SAT, un problème d'une autre difficulté.
