# Mines-Ponts MP — Informatique 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d455afb08aebdac08ba16cbffb40094d7f919c06#diff-4aa3d6b1e1bccd313a178e5c5f8f6da10ace8523ca12c7ab20811791f23c742b) |

## Présentation du sujet

Épreuve d'informatique de la filière MP du concours Mines-Ponts 2017 (également posée au concours Centrale-Supélec cycle international, au concours Mines-Télécom et au concours commun TPE/EIVP) : durée 3 h, calculatrice et tout dispositif électronique interdits, **Caml seul langage de programmation autorisé**, énoncé de 7 pages, **27 questions** en deux parties.

- **Première partie — langages et automates** (Q1 à Q12) : langages unaires $L(\alpha,\beta)=\{a^{k\alpha+\beta}\mid k\in\mathbb{N}\}$ sur l'alphabet $\{a\}$, automates finis unaires, automates « de la forme F » (un chemin initial puis un unique circuit), caractérisation des langages unaires rationnels infinis, et non-rationalité de langages du type $\{a^{u_n}\}$ ou $\{a^{n^2}\}$.
- **Seconde partie — algorithmique et programmation** (Q13 à Q27) : calcul de $a^n$ dans un monoïde $(U,\times,e)$, « suites pour l'obtention de la puissance $n$ », algorithmes `par_division` et `par_decomposition_binaire` (au plus $2\lfloor\log_2 n\rfloor$ multiplications), suites ad hoc pour $n=3^k$ et $n=5^k$, puis programmation en Caml (listes avec les fonctions fournies `empiler`, `depiler`, `longueur`, `inverse` ; vecteurs avec `vect_length`) et énumération exhaustive d'une suite optimale.

## Première partie — Langages et automates

### Q1
#### Solution
$L(\alpha,\beta)=\{a^{k\alpha+\beta}\mid k\in\mathbb{N}\}$. Si $\alpha\ge 1$, les mots $a^{k\alpha+\beta}$ sont deux à deux distincts, donc $L(\alpha,\beta)$ est infini. Si $\alpha=0$, tous les $k$ donnent le même mot $a^{\beta}$.

$$L(\alpha,\beta)\text{ fini}\iff\alpha=0$$

et dans ce cas :

$$\boxed{\operatorname{card}L(0,\beta)=1}$$

### Q2
#### Solution
Lecture d'un automate « en lasso » (de la forme F) : si le chemin initial mène en $\beta$ transitions à l'unique état final et si le circuit comporte $\alpha$ transitions, le langage reconnu est $L(\alpha,\beta)$.

Lecture de la figure de $A_1$ :

```text
0 → 1 → 2 → 3 → 4 → 1      (état initial 0, état final 2)
```

Le circuit $1\to2\to3\to4\to1$ a pour longueur 4. L'unique état final 2 est atteint après 2 transitions, puis de nouveau à chaque tour de circuit : les mots reconnus sont les $a^{4k+2}$.

$$\boxed{L(A_1)=L(4,2)}$$

soit $\alpha_1=4$ et $\beta_1=2$.

### Q3
#### Solution
Lecture de la figure de $A_2$ :

```text
0 → 1 et 0 → 4          (état initial 0)
1 → 2 → 3 → 1           (branche haute, état final 2)
4 → 5 → 6 → 5           (branche basse, état final 6)
```

Deux transitions partent de l'état 0 : $A_2$ n'est pas déterministe, et $L_2$ est l'union des langages reconnus le long des deux branches.

- Branche haute : circuit $1\to2\to3\to1$ de longueur 3, état final 2 atteint après 2 transitions. Elle reconnaît $L(3,2)$.
- Branche basse : circuit $5\to6\to5$ de longueur 2, état final 6 atteint après 3 transitions. Elle reconnaît $L(2,3)$.

$$\boxed{L_2=L(3,2)\cup L(2,3)}$$

soit $(\alpha_2,\beta_2)=(3,2)$ et $(\alpha_3,\beta_3)=(2,3)$, ou l'inverse.

### Q4
#### Solution
Les états de $A_3$ sont les ensembles d'états de $A_2$ accessibles depuis $\{0\}$ ; depuis un ensemble $S$, la lecture de $a$ mène à l'ensemble des successeurs des éléments de $S$. Avec les transitions relevées en Q3 :

$$\{0\}\to\{1,4\}\to\{2,5\}\to\{3,6\}\to\{1,5\}\to\{2,6\}\to\{3,5\}\to\{1,6\}\to\{2,5\}$$

La dernière transition retombe sur $\{2,5\}$ : $A_3$ a huit états, un chemin $\{0\},\{1,4\}$ puis un circuit de longueur 6. Sont finals les ensembles qui contiennent 2 ou 6, états finals de $A_2$.

| État de $A_3$ | $\{0\}$ | $\{1,4\}$ | $\{2,5\}$ | $\{3,6\}$ | $\{1,5\}$ | $\{2,6\}$ | $\{3,5\}$ | $\{1,6\}$ |
|---|---|---|---|---|---|---|---|---|
| Distance à $\{0\}$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| Final | non | non | oui | oui | non | oui | non | oui |

L'automate est déterministe par construction. Tous ses états sont accessibles et chacun mène à un état final, puisque le circuit en contient : il est déjà émondé.

### Q5
#### Solution
Le circuit de $A_3$ a pour longueur 6, donc $\alpha_4=6$. Ses quatre états finals sont à distance 2, 3, 5 et 7 de l'état initial (tableau de Q4) : ce sont les valeurs de $\beta_4$, $\beta_5$, $\beta_6$ et $\beta_7$.

$$\boxed{L_3=L(6,2)\cup L(6,3)\cup L(6,5)\cup L(6,7)}$$

Contrôle avec $L_2$ : $L(3,2)$ fournit les longueurs 2, 5, 8, 11… et $L(2,3)$ les longueurs 3, 5, 7, 9… ; leur réunion commence par 2, 3, 5, 7, 8, 9, 11, 13, ce que donnent aussi les quatre progressions de période 6.

### Q6
#### Solution
$L(1,2)$ est l'ensemble des mots $a^n$ avec $n\ge2$. On prend un chemin de deux états $q_0,q_1$, puis l'état $q_2$ muni d'une boucle, seul état final : ici $r=s=2$.

```text
→ q0 → q1 → q2 ↺        (boucle : q2 → q2)
état final : q2
```

### Q7
#### Solution
$L(2,3)$ contient les $a^n$ avec $n$ impair et $n\ge3$ ; $L(5,2)$ contient les $a^n$ avec $n\ge2$ et $n\equiv2\pmod5$. Un automate de la forme F n'a qu'un circuit : on lui donne pour longueur la période commune $\operatorname{ppcm}(2,5)=10$. On prend un chemin $q_0,q_1$ puis un circuit de 10 états, de $q_2$ à $q_{11}$.

```text
→ q0 → q1 → q2 → q3 → q4 → q5 → q6 → q7 → q8 → q9 → q10 → q11
            ↑_______________________________________________|
transition de retour : q11 → q2
états finals : q2, q3, q5, q7, q9, q11
```

L'état $q_i$ du circuit est atteint par les mots de longueur $i+10k$. Les états $q_3$, $q_5$, $q_7$, $q_9$, $q_{11}$ portent les longueurs impaires à partir de 3 ; les états $q_2$ et $q_7$ portent les longueurs congrues à 2 modulo 5. Le circuit ne peut pas commencer avant $q_2$ : $a$ n'est pas reconnu alors que $a^{11}$ l'est.

### Q8
#### Solution
Dans l'automate de Q7, les états finals pour $L(2,3)$ sont $q_3,q_5,q_7,q_9,q_{11}$ et ceux pour $L(5,2)$ sont $q_2,q_7$. On garde les mêmes états et les mêmes transitions (chemin $q_0,q_1$, circuit de $q_2$ à $q_{11}$, retour de $q_{11}$ vers $q_2$), avec $q_7$ pour seul état final : il est atteint par les mots de longueur $7+10k$.

$$\boxed{L(2,3)\cap L(5,2)=L(10,7)}$$

soit $\alpha=10$ et $\beta=7$. Vérification : un entier impair et congru à 2 modulo 5 est congru à 7 modulo 10, et réciproquement ; le plus petit est 7.

### Q9
#### Solution
Soit $\mathcal{A}$ un automate déterministe émondé reconnaissant un langage unaire infini $L$, d'état initial $q_0$. L'automate étant déterministe sur l'alphabet $\{a\}$, chaque état a au plus un successeur. Si le chemin issu de $q_0$ s'arrêtait après $p$ transitions sur un état sans successeur, aucun mot de longueur supérieure à $p$ ne pourrait être lu et $L$ serait fini : on peut donc noter $q_n$ l'état atteint après lecture de $a^n$, pour tout $n\ge0$. Les états étant en nombre fini, cette suite se répète : soit $j$ le plus petit indice tel que $q_j$ soit égal à un état antérieur $q_i$, avec $i<j$. Les états $q_0,\dots,q_{j-1}$ sont alors distincts et la transition issue de $q_{j-1}$ mène en $q_i$. Tout état étant accessible depuis l'état initial (automate émondé), $\mathcal{A}$ est exactement le lasso $q_0\to\cdots\to q_{i-1}\to q_i\to\cdots\to q_{j-1}\to q_i$, c'est-à-dire un automate de la forme F avec $r=i$ et $s=j-1$ (si $i=0$, le chemin est vide et $r=0$).

**Condition nécessaire et suffisante sur les états finals** : un automate de la forme F reconnaît un langage infini si et seulement si **au moins un état final appartient au circuit** $q_r,\dots,q_s$. En effet, les longueurs acceptées sont les distances de $q_0$ aux états finals ; celles des finals situés sur le chemin initial sont en nombre fini, et un final $q_\nu$ du circuit fournit toutes les longueurs $\nu+k(s-r+1)$ avec $k\in\mathbb{N}$.

### Q10
#### Solution
$L$ étant rationnel, non vide et infini, il est reconnu par un automate déterministe émondé, donc de la forme F d'après Q9. Soit $\mu=s-r+1\ge1$ la longueur de son circuit. Comme $L$ est infini, le circuit contient au moins un état final $q_\nu$ (Q9), à la distance $\nu$ de l'état initial $q_0$. Alors $a^{\nu+k\mu}\in L$ pour tout $k\in\mathbb{N}$, avec $\mu\ge1$ et $\nu\ge0$. Les entiers $\alpha=\mu$ et $\beta=\nu$ conviennent :

$$\boxed{L(\mu,\nu)\subseteq L}$$

### Q11
#### Solution
Posons $d_n=u_{n+1}-u_n$. Les $d_n$ sont des entiers positifs ou nuls et strictement croissants, donc $d_n\ge n$ : la suite $(u_n)$ est croissante, strictement à partir du rang 1, et tend vers $+\infty$. En particulier $L=\{a^{u_n}\mid n\ge0\}$ est infini.

Supposons $L$ rationnel. D'après Q10, il existe $\mu\ge1$ et $\nu\ge0$ tels que $L(\mu,\nu)\subseteq L$. Soit $N=\mu+1$ : pour tout $n\ge N$, $d_n\ge n>\mu$. Choisissons $k$ tel que $u_p:=\nu+k\mu\ge u_N$, et soit $q>p$ l'indice tel que $u_q=\nu+(k+1)\mu=u_p+\mu$. Alors $u_{q-1}\ge u_p$, donc $u_q-u_{q-1}\le u_q-u_p=\mu$, c'est-à-dire :

$$d_{q-1}\le\mu$$

ce qui contredit $d_{q-1}>\mu$ (car $q-1\ge p\ge N$). **Conclusion** : $L$ n'est pas rationnel.

### Q12
#### Solution
Avec $u_n=n^2$, on a $u_{n+1}-u_n=2n+1$ : cette suite est positive et strictement croissante, donc Q11 s'applique et $L=\{a^{n^2}\mid n\ge0\}$ n'est pas rationnel.

Vérification directe à partir de Q10 : $L$ est infini ; s'il était rationnel, il existerait $\mu\ge1$ et $\nu\ge0$ tels que $\nu+k\mu=x_k^2$ pour tout $k\ge0$, où $(x_k)$ est une suite strictement croissante d'entiers naturels, donc de limite $+\infty$. Alors :

$$x_{k+1}^2-x_k^2=\mu$$

soit, en factorisant :

$$(x_{k+1}-x_k)(x_{k+1}+x_k)=\mu$$

Or $x_{k+1}-x_k\ge1$ (entiers distincts) et $x_{k+1}+x_k\to\infty$, donc le produit membre de gauche tend vers $+\infty$, ce qui contredit $\mu$ fixé. **Conclusion** : $L$ n'est pas rationnel.

## Seconde partie — Algorithmique et programmation (Caml)

### Q13
#### Solution
Soit un calcul de $a^n$ ne faisant que des multiplications, en $k$ multiplications. Notons $M_k$ l'exposant maximal des puissances calculées après $k$ multiplications : $M_0=1$ (seul $a=a^1$ est disponible initialement) et $M_{k+1}\le 2M_k$, car un produit $a^i\times a^j$ avec $i,j\le M_k$ donne $a^{i+j}$ avec $i+j\le 2M_k$. Donc $M_k\le 2^k$ par récurrence. Pour obtenir $a^n$, il faut $n\le M_k\le 2^k$, donc $k\ge\log_2 n$, et comme $k$ est entier, $k\ge\lceil\log_2 n\rceil$ :

$$k\ge\lceil\log_2 n\rceil$$

**Famille atteinte exactement** : pour $n=2^p$ ($p\ge0$), la suite $(1,2,4,\dots,2^p)$, obtenue par carrés successifs ($a^2=a\times a$, puis $a^4=a^2\times a^2$, etc.), a pour longueur $p+1$, soit exactement $p$ multiplications, avec $p=\lfloor\log_2 2^p\rfloor=\lceil\log_2 2^p\rceil$. La famille $n=2^p$ est infinie et atteint exactement la borne.

### Q14
#### Solution
L'algorithme `par_division` descend de $n$ à $\lfloor n/2\rfloor$ à chaque appel. On obtient :

- $n=15$ : $15\to7\to3\to1$, suite $(1,2,3,6,7,14,15)$, **longueur $7$** ;
- $n=16$ : $16\to8\to4\to2\to1$, suite $(1,2,4,8,16)$, **longueur $5$** ;
- $n=27$ : $27\to13\to6\to3\to1$, suite $(1,2,3,6,12,13,26,27)$, **longueur $8$** ;
- $n=125$ : $125\to62\to31\to15\to7\to3\to1$, suite $(1,2,3,6,7,14,15,30,31,62,124,125)$, **longueur $12$**.

### Q15
#### Solution
```ocaml
let rec par_division n =
  if n = 1 then [1]
  else
    let q = n / 2 in
    let s = par_division q in
    if n mod 2 = 0 then s @ [n]
    else s @ [2 * q; n]
```

Exemple : `par_division 14` renvoie `[1; 2; 3; 6; 7; 14]`.

### Q16
#### Solution
Notons $m(n)$ le nombre de multiplications effectuées par `par_division` pour $n$. On a $m(1)=0$ et, pour $n\ge2$, $m(n)\le m(\lfloor n/2\rfloor)+2$ (un carré $b\times b$, plus un produit par $a$ si $n$ est impair). Comme $\lfloor\log_2 n\rfloor=\lfloor\log_2\lfloor n/2\rfloor\rfloor+1$ pour $n\ge2$, une récurrence immédiate donne :

$$m(n)\le 2\lfloor\log_2 n\rfloor$$

**Borne atteinte une infinité de fois** : pour $n=2^p-1$ ($p\ge2$), la chaîne $2^p-1\to2^{p-1}-1\to\cdots\to3\to1$ ne passe que par des entiers impairs, donc chaque niveau coûte 2 multiplications, sur $p-1$ niveaux :

$$m(2^p-1)=2(p-1)$$

et $2(p-1)=2\lfloor\log_2(2^p-1)\rfloor$ puisque $\lfloor\log_2(2^p-1)\rfloor=p-1$.

### Q17
#### Solution
L'algorithme suit l'écriture binaire de $n$ (bits de poids croissant) : la suite contient les puissances $2,4,\dots,2^k$ (obtenues par doublement) et les sommes partielles correspondant aux bits égaux à 1. On obtient :

- $n=15=1+2+4+8$ : suite $(1,2,3,4,7,8,15)$, **longueur $7$** ;
- $n=16=2^4$ : suite $(1,2,4,8,16)$, **longueur $5$** ;
- $n=27=1+2+8+16$ : suite $(1,2,3,4,8,11,16,27)$, **longueur $8$** ;
- $n=125=1+4+8+16+32+64$ : suite $(1,2,4,5,8,13,16,29,32,61,64,125)$, **longueur $12$**.

### Q18
#### Solution
```ocaml
let rec binaire_inverse n =
  if n = 0 then []
  else (n mod 2) :: binaire_inverse (n / 2)
```

Exemple : `binaire_inverse 101` renvoie `[1; 0; 1; 0; 0; 1; 1]`.

### Q19
#### Solution
```ocaml
let par_decomposition_binaire n =
  let bits = binaire_inverse n in
  let k = longueur bits - 1 in
  let c0 = hd bits in
  let rec boucle reste j p acc suite =
    if j > k then suite
    else
      let suite = suite @ [p] in
      match reste with
      | [] -> suite
      | c :: r ->
          if c = 1 then
            if acc = 0 then boucle r (j + 1) (2 * p) p suite
            else boucle r (j + 1) (2 * p) (acc + p) (suite @ [acc + p])
          else boucle r (j + 1) (2 * p) acc suite
  in
  boucle (tl bits) 1 2 c0 [1]
```

Principe : à l'indice $j$, `p` vaut $2^j$ (on ajoute $2^j$ à la suite, obtenu par doublement) ; si le bit $c_j$ vaut 1, on met à jour la somme partielle `acc` et on l'ajoute à la suite (sauf si `acc` valait 0, auquel cas la somme partielle est $2^j$ lui-même, déjà présent). Exemple : `par_decomposition_binaire 14` renvoie `[1; 2; 4; 6; 8; 14]`.

### Q20
#### Solution
Notons $S_k$ une suite pour la puissance $3^k$, de longueur $2k+1$ et de dernier élément $3^k$. Alors $S_k$ suivie de $2\cdot3^k$ puis de $3^{k+1}$ est une suite pour $3^{k+1}$ : en effet $2\cdot3^k=3^k+3^k$ et $3^{k+1}=2\cdot3^k+3^k$, sommes de deux éléments déjà présents. Sa longueur est $(2k+1)+2=2(k+1)+1$. Initialisation : $k=0$, $S_0=(1)$, de longueur $1=2\cdot0+1$. Par récurrence, il existe une suite de longueur $2k+1$ pour $n=3^k$.

Pour $n=27=3^3$ : $S_3=(1,2,3,6,9,18,27)$, de longueur $7=2\cdot3+1$. L'algorithme `par_division` donnait une suite de longueur $8$ (Q14) : la suite construite ici est strictement meilleure.

### Q21
#### Solution
```ocaml
let rec suite_3 k =
  if k = 0 then [1]
  else
    let s = suite_3 (k - 1) in
    let m = hd (inverse s) in
    s @ [2 * m; 3 * m]
```

`m` est le dernier élément de `s`, c'est-à-dire $3^{k-1}$ (obtenu avec la fonction fournie `inverse`). Exemple : `suite_3 3` renvoie `[1; 2; 3; 6; 9; 18; 27]`.

### Q22
#### Solution
Soit $S_k$ une suite pour $5^k$ de longueur $3k+1$, de dernier élément $m=5^k$. Alors $S_k$ suivie de $2m$, $4m$, $5m$ est une suite pour $5^{k+1}$ : $2m=m+m$, $4m=2m+2m$ et $5m=4m+m$. Longueur : $(3k+1)+3=3(k+1)+1$. Initialisation : $S_0=(1)$, longueur $1=3\cdot0+1$. Par récurrence, il existe une suite de longueur $3k+1$ pour $n=5^k$.

Pour $n=125=5^3$ : $(1,2,4,5,10,20,25,50,100,125)$, de longueur $10=3\cdot3+1$. L'algorithme `par_division` donnait une suite de longueur $12$ (Q14) : la suite construite ici est strictement meilleure.

### Q23
#### Solution
La suite $(1,2,3,5,10,15)$ convient pour $n=15$ : $2=1+1$, $3=2+1$, $5=2+3$, $10=5+5$, $15=5+10$. Elle est de longueur $6$, soit $5$ multiplications. Or `par_division` et `par_decomposition_binaire` fournissent tous deux des suites de longueur $7$ pour $n=15$ (Q14 et Q17), soit $6$ multiplications. **Conclusion** : aucun des deux algorithmes étudiés n'est optimal en général.

### Q24
#### Solution
```ocaml
let chercher_indice t k =
  let valeur = t.(k) in
  let i_res = ref 0 in
  let j_res = ref 0 in
  let trouve = ref false in
  let i = ref 0 in
  while !i < k && !trouve = false do
    let j = ref !i in
    while !j < k && !trouve = false do
      if t.(!i) + t.(!j) = valeur then begin
        trouve := true;
        i_res := !i;
        j_res := !j
      end;
      j := !j + 1
    done;
    i := !i + 1
  done;
  [!i_res; !j_res]
```

Le double balayage teste au plus $k(k+1)/2$ couples $(i,j)$ avec $i\le j<k$ (le cas $i=j$ est inclus, ce qui donne par exemple `[0; 0]` pour $k=1$). Complexité :

$$C(k)=O(k^2)$$

### Q25
#### Solution
```ocaml
let puissance x t =
  let h = vect_length t in
  let res = make_vect h 0.0 in
  res.(0) <- x;
  for k = 1 to h - 1 do
    let paire = chercher_indice t k in
    let i = hd paire in
    let j = hd (tl paire) in
    res.(k) <- res.(i) *. res.(j)
  done;
  res.(h - 1)
```

`res.(k)` mémorise $x^{T(k)}$ ; chaque étape ne fait qu'une multiplication de deux valeurs déjà calculées. Complexité : $h-1$ appels à `chercher_indice`, chacun en $O(C(h))$, soit $O(h\,C(h))$ au total — avec $C(k)=O(k^2)$, cela fait $O(h^3)$.

### Q26
#### Solution
Principe de l'énumération exhaustive : une suite pour $n$ se construit incrémentalement à partir de $(1)$ en ajoutant à chaque étape une valeur $s$ somme de deux éléments déjà présents, avec $s$ strictement supérieure au dernier élément et $s\le n$. `suite_optimale n` initialise une référence `meilleure` (liste vide) et lance la récursion `suite_optimale_rec` depuis la suite $(1)$ ; `suite_optimale_rec` explore en profondeur toutes les suites possibles : si le dernier élément vaut $n$, la suite est candidate et on met à jour `meilleure` si elle est plus courte ; sinon, pour tout couple d'indices $(i,j)$ de la suite courante, si $s=\text{suite}[i]+\text{suite}[j]$ vérifie $\text{dernier}<s\le n$, on explore la suite prolongée de $s$. Terminaison : le dernier élément croît strictement à chaque appel et reste $\le n$. Coût exponentiel en $n$.

### Q27
#### Solution
```ocaml
let rec nieme l k =
  if k = 0 then hd l
  else nieme (tl l) (k - 1)

let rec suite_optimale_rec n suite meilleure =
  let h = longueur suite in
  let dernier = nieme suite (h - 1) in
  if dernier = n then begin
    if !meilleure = [] || h < longueur !meilleure then
      meilleure := suite
  end
  else begin
    for i = 0 to h - 1 do
      for j = i to h - 1 do
        let s = nieme suite i + nieme suite j in
        if s > dernier && s <= n then
          suite_optimale_rec n (suite @ [s]) meilleure
      done
    done
  end

let suite_optimale n =
  let meilleure = ref [] in
  suite_optimale_rec n [1] meilleure;
  !meilleure
```

L'énoncé écrit « `suite_optimale_rec n` renvoie une liste » : on comprend que c'est `suite_optimale n` qui renvoie la suite, la fonction récursive recevant en plus la suite en cours de construction et la référence `meilleure`.

Exemple : `suite_optimale 15` renvoie une suite de longueur $6$, par exemple `[1; 2; 3; 5; 10; 15]` (Q23).

## Bilan

- **Partie I (langages unaires)** : un automate unaire déterministe émondé est un lasso (forme F) — Q9 ; tout langage unaire rationnel infini contient une progression arithmétique $L(\mu,\nu)$ avec $\mu\ge1$, $\nu\ge0$ — Q10 ; conséquence : non-rationalité de $\{a^{u_n}\}$ à écarts strictement croissants (Q11) et de $\{a^{n^2}\}$ (Q12). Lecture d'un lasso : période = longueur du circuit, rang = distance de l'état initial à l'état final ; un automate de la forme F reconnaît une union de progressions de même période, toutes portées par son circuit (Q6–Q8).
- **Partie II (puissances)** : pour calculer $a^n$ par multiplications, $\lceil\log_2 n\rceil\le m(n)\le 2\lfloor\log_2 n\rfloor$ (Q13, Q16) ; `par_division` atteint la borne haute sur les $n=2^p-1$ ; `par_decomposition_binaire` suit l'écriture binaire de $n$ ; pour $n=3^k$ et $n=5^k$, des suites ad hoc de longueurs $2k+1$ et $3k+1$ battent `par_division` (Q20, Q22) ; en général aucun de ces algorithmes n'est optimal (Q23 : $n=15$ en 5 multiplications).
- **Caml** : récursions sur les listes (`@`, `inverse`, `longueur`, `hd`, `tl`), vecteurs (`t.(k)`, `vect_length`, `make_vect`), recherche d'indices par double balayage en $O(k^2)$ (Q24), calcul de $x^n$ en $O(h\,C(h))$ (Q25), énumération exhaustive exponentielle pour `suite_optimale` (Q26–Q27).
