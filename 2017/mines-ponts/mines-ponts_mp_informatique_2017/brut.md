# Mines-Ponts MP — Informatique 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique de la filière MP du concours Mines-Ponts 2017 (également posée au concours Centrale-Supélec cycle international, au concours Mines-Télécom et au concours commun TPE/EIVP) : durée 3 h, calculatrice et tout dispositif électronique interdits, **Caml seul langage de programmation autorisé**, énoncé de 7 pages, **27 questions** en deux parties.

- **Première partie — langages et automates** (Q1 à Q12) : langages unaires $L(\alpha,\beta)=\{a^{k\alpha+\beta}\mid k\in\mathbb{N}\}$ sur l'alphabet $\{a\}$, automates finis unaires, automates « de la forme F » (un chemin initial puis un unique circuit), caractérisation des langages unaires rationnels infinis, et non-rationalité de langages du type $\{a^{u_n}\}$ ou $\{a^{n^2}\}$.
- **Seconde partie — algorithmique et programmation** (Q13 à Q27) : calcul de $a^n$ dans un monoïde $(U,\times,e)$, « suites pour l'obtention de la puissance $n$ », algorithmes `par_division` et `par_decomposition_binaire` (au plus $2\lfloor\log_2 n\rfloor$ multiplications), suites ad hoc pour $n=3^k$ et $n=5^k$, puis programmation en Caml (listes avec les fonctions fournies `empiler`, `depiler`, `longueur`, `inverse` ; vecteurs avec `vect_length`) et énumération exhaustive d'une suite optimale.

**Limite de la source** : `sujet.txt` est une extraction texte du PDF sans OCR ; les dessins des automates $\mathcal{A}_\alpha$ (Q2) et $\mathcal{A}_\beta$ (Q3) sont des images dont seuls les états et leur disposition sont lisibles. Pour les questions qui s'y appuient (Q2 à Q5), la méthode de lecture est donnée et la réponse sous forme paramétrique ; aucune valeur non lisible n'est inventée (limite signalée dans la revue).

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

Sur le dessin, les cinq états $0,1,2,3,4$ sont en chaîne ($0\to1\to2\to3\to4$) et un arc de retour ferme le circuit. Si cet arc va de l'état $4$ vers l'état $k$ et si l'état final est l'état d'arrivée de l'arc (l'état $4$ sur le dessin), le circuit $k\to k+1\to\cdots\to4\to k$ a pour longueur $\alpha=5-k$ et l'état final est à la distance $\beta=4$ de l'état initial, d'où :

$$L(\mathcal{A}_\alpha)=L(5-k,\,4)$$

**Limite** : l'arc de retour et le double cercle de l'état final figurent sur une image non extraite en texte ; les valeurs numériques exactes du couple $(\alpha,\beta)$ ne sont pas lisibles dans la source texte et ne sont pas inventées ici (voir revue).

### Q3
#### Solution
D'après le dessin, $\mathcal{A}_\beta$ possède deux branches issues de l'état initial $0$ : $0\to1\to2\to3$ (branche haute) et $0\to4\to5\to6$ (branche basse). Il est **non déterministe** (deux transitions étiquetées $a$ partent de $0$), ce qui est cohérent avec l'affirmation de l'énoncé : $\mathcal{A}_\beta$ n'est pas de la forme F.

Chaque branche, une fois refermée par son arc de retour (sur la figure), est un lasso : si la branche haute a pour arc de retour $3\to u$ avec état final $3$, elle reconnaît $L(3-u,\,3)$ ; si la branche basse a pour arc $6\to v$ avec état final $6$, elle reconnaît $L(6-v,\,6)$. D'où :

$$L=L(3-u,\,3)\ \cup\ L(6-v,\,6)$$

**Limite** : arcs de retour et états finals non lisibles en texte → réponse paramétrique (voir revue).

### Q4
#### Solution
Déterminisation classique (automate des parties) : les états de $\mathcal{A}_\gamma$ sont des sous-ensembles de $\{0,\dots,6\}$ ; l'état initial est $\{0\}$ ; la transition est donnée par

$$\delta'(S,a)=\bigcup_{q\in S}\delta(q,a)$$

et les états finals sont les sous-ensembles qui contiennent au moins un état final de $\mathcal{A}_\beta$. On construit les états accessibles depuis $\{0\}$ ; d'après la disposition des branches sur le dessin : $\{0\}\xrightarrow{a}\{1,4\}\xrightarrow{a}\{2,5\}\xrightarrow{a}\{3,6\}\xrightarrow{a}\cdots$, la suite du graphe dépendant des arcs de retour de la figure. On émonde ensuite (on ne garde que les états accessibles depuis l'état initial et co-accessibles vers un état final). D'après l'énoncé, le résultat est de la forme F : un lasso d'ensembles.

### Q5
#### Solution
$\mathcal{A}_\gamma$ étant de la forme F, soit $\mu$ la longueur de son circuit. Chaque état final situé sur le circuit, à la distance $\nu_i$ de l'état initial, contribue la progression $L(\mu,\nu_i)$ ; le langage reconnu est l'union des $L(\mu,\nu_i)$ sur tous les états finals du circuit, union que l'énoncé dit égale par ailleurs à un seul langage $L(\mu,\nu)$. Les valeurs de $\mu$ et des $\nu_i$ se lisent sur le dessin de $\mathcal{A}_\gamma$ (image non lisible en texte — voir revue).

### Q6
#### Solution
Automate de la forme F reconnaissant $L(\alpha,\beta)$ : $\beta+\alpha$ états $q_0,\dots,q_{\beta+\alpha-1}$ ; transitions $q_i\to q_{i+1}$ pour $0\le i<\beta+\alpha-1$ et $q_{\beta+\alpha-1}\to q_\beta$ ; état initial $q_0$ ; unique état final $q_\beta$ (ici $r=\beta$, $s=\beta+\alpha-1$ ; si $\beta=0$, le chemin est vide, $r=0$).

```text
q0 → q1 → … → qβ−1 → qβ → qβ+1 → … → qβ+α−1
                     ↑________________________|
        qβ = unique état final (double cercle)
```

Longueurs des chemins acceptés : $\beta+k\alpha$ avec $k\in\mathbb{N}$, c'est bien $L(\alpha,\beta)$.

### Q7
#### Solution
Un automate de la forme F n'a qu'un seul circuit, de longueur $\mu$ ; chaque état final situé sur le circuit, à la distance $\nu_i$ de l'état initial, contribue $L(\mu,\nu_i)$. Pour reconnaître $L(\alpha,\beta)\cup L(\gamma,\delta)$, on ramène les deux progressions à une période commune $m=\operatorname{ppcm}(\alpha,\gamma)$ : on prend un circuit de $m$ états (chemin vide, $r=0$) et on déclare finals les états dont le rang $\nu$ vérifie l'une des deux congruences :

$$\nu\equiv\beta+t\alpha\pmod m$$

$$\nu\equiv\delta+s\gamma\pmod m$$

Cas usuel $\alpha=\gamma$ : un seul circuit de $\alpha$ états et deux états finals aux rangs $\beta$ et $\delta$ (modulo $\alpha$) :

```text
q0 → q1 → … → qα−1 ↺   (circuit de longueur α : qα−1 → q0)
états finals : qβ et qδ   (rangs comptés depuis q0)
```

### Q8
#### Solution
(a) Même construction qu'en Q7 : un circuit de longueur $m=\operatorname{ppcm}(\alpha,\gamma)$, avec états finals aux rangs congrus à $\beta+t\alpha$ et à $\delta+s\gamma$ modulo $m$.

(b) Identité : pour $\alpha\ge1$, $\beta\ge0$ et $k\ge1$,

$$L(\alpha,\beta)\ \cup\ L(\alpha,\beta+k\alpha)=L(\alpha,\beta)$$

car $\beta+k\alpha\equiv\beta\pmod\alpha$. Par exemple :

$$L(3,1)\ \cup\ L(3,4)=L(3,1)$$

### Q9
#### Solution
Soit $\mathcal{A}$ un automate déterministe émondé reconnaissant un langage unaire infini. Sur l'alphabet $\{a\}$, chaque état a au plus un successeur ; la suite $q_0,\delta(q_0,a),\delta^2(q_0,a),\dots$ est donc un unique chemin. Les états étant en nombre fini, il existe $i<j$ avec $q_i=q_j$ ; les états $q_0,\dots,q_{j-1}$ sont distincts et $q_{j-1}\to q_i$. Tout état étant accessible depuis l'état initial (automate émondé), $\mathcal{A}$ est exactement le lasso $q_0\to\cdots\to q_{i-1}\to q_i\to\cdots\to q_{j-1}\to q_i$, c'est-à-dire un automate de la forme F avec $r=i$ et $s=j-1$ (si $i=0$, le chemin est vide et $r=0$).

**Condition nécessaire et suffisante sur les états finals** : un automate de la forme F reconnaît un langage infini si et seulement si **au moins un état final appartient au circuit** $q_r,\dots,q_s$. En effet, les longueurs acceptées sont les distances de $q_0$ aux états finals ; celles des finals situés sur le chemin initial sont en nombre fini, et un final $q_\nu$ du circuit fournit toutes les longueurs $\nu+k(s-r+1)$ avec $k\in\mathbb{N}$.

### Q10
#### Solution
$L$ étant rationnel, non vide et infini, il est reconnu par un automate déterministe émondé, donc de la forme F d'après Q9. Soit $\mu=s-r+1\ge1$ la longueur de son circuit. Comme $L$ est infini, le circuit contient au moins un état final $q_\nu$ (Q9), à la distance $\nu$ de l'état initial $q_0$. Alors $a^{\nu+k\mu}\in L$ pour tout $k\in\mathbb{N}$, avec $\mu\ge1$ et $\nu\ge0$, donc :

$$\boxed{L(\mu,\nu)\subseteq L}$$

### Q11
#### Solution
Supposons $L=\{a^{u_n}\mid n\ge0\}$ rationnel. D'après Q10, il existe $\mu\ge1$ et $\nu\ge0$ tels que $L(\mu,\nu)\subseteq L$. Posons $d_n=u_{n+1}-u_n\ge1$ ; la suite $(d_n)$ est strictement croissante, donc $d_n\ge d_0+n\to\infty$ : il existe $N$ tel que $d_n>\mu$ pour tout $n\ge N$. La suite $(u_n)$ est strictement croissante d'entiers, donc $u_n\to\infty$ : choisissons $k$ tel que $u_p:=\nu+k\mu\ge u_N$, et soit $q>p$ l'indice tel que $u_q=\nu+(k+1)\mu=u_p+\mu$. Alors $u_{q-1}\ge u_p$, donc $u_q-u_{q-1}\le u_q-u_p=\mu$, c'est-à-dire :

$$d_{q-1}\le\mu$$

ce qui contredit $d_{q-1}>\mu$ (car $q-1\ge p\ge N$). **Conclusion** : $L$ n'est pas rationnel.

### Q12
#### Solution
Supposons $L=\{a^{n^2}\mid n\ge0\}$ rationnel. Par Q10, il existe $\mu\ge1$ et $\nu\ge0$ tels que $\nu+k\mu=x_k^2$ pour tout $k\ge0$, avec $x_k\in\mathbb{N}$ strictement croissante (au moins à partir d'un certain rang) et $x_k\to\infty$. Alors :

$$x_{k+1}^2-x_k^2=\mu$$

soit, en factorisant :

$$(x_{k+1}-x_k)(x_{k+1}+x_k)=\mu$$

Or $x_{k+1}-x_k\ge1$ (entiers distincts) et $x_{k+1}+x_k\to\infty$, donc le produit membre de gauche tend vers $+\infty$, ce qui contredit $\mu$ fixé. **Conclusion** : $L$ n'est pas rationnel.

## Seconde partie — Algorithmique et programmation (Caml)

### Q13
#### Solution
Soit un calcul de $a^n$ ne faisant que des multiplications, en $k$ multiplications. Notons $M_k$ l'exposant maximal des puissances calculées après $k$ multiplications : $M_0=1$ (seul $a=a^1$ est disponible initialement) et $M_{k+1}\le 2M_k$, car un produit $a^i\times a^j$ avec $i,j\le M_k$ donne $a^{i+j}$ avec $i+j\le 2M_k$. Donc $M_k\le 2^k$ par récurrence. Pour obtenir $a^n$, il faut $n\le M_k\le 2^k$, donc $k\ge\log_2 n$, et comme $k$ est entier, $k\ge\lceil\log_2 n\rceil$ (donc a fortiori $k\ge\lfloor\log_2 n\rfloor$) :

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
  let val = t.(k) in
  let i_res = ref 0 in
  let j_res = ref 0 in
  let trouve = ref false in
  let i = ref 0 in
  while !i < k && !trouve = false do
    let j = ref !i in
    while !j < k && !trouve = false do
      if t.(!i) + t.(!j) = val then begin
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

let rec suite_optimale_rec n =
  let meilleure = ref [] in
  let rec explore suite =
    let h = longueur suite in
    let dernier = nieme suite (h - 1) in
    if dernier = n then begin
      if !meilleure = [] || longueur suite < longueur !meilleure then
        meilleure := suite
    end
    else begin
      for i = 0 to h - 1 do
        for j = i to h - 1 do
          let s = nieme suite i + nieme suite j in
          if s > dernier && s <= n then explore (suite @ [s])
        done
      done
    end
  in
  explore [1];
  !meilleure

let suite_optimale n = suite_optimale_rec n
```

Exemple : `suite_optimale 15` renvoie une suite de longueur $6$, par exemple `[1; 2; 3; 5; 10; 15]` (Q23).

## Bilan

- **Partie I (langages unaires)** : un automate unaire déterministe émondé est un lasso (forme F) — Q9 ; tout langage unaire rationnel infini contient une progression arithmétique $L(\mu,\nu)$ avec $\mu\ge1$, $\nu\ge0$ — Q10 ; conséquence : non-rationalité de $\{a^{u_n}\}$ à écarts strictement croissants (Q11) et de $\{a^{n^2}\}$ (Q12). Lecture d'un lasso : période = longueur du circuit, rang = distance de l'état initial à l'état final ; un automate de la forme F reconnaît une union de progressions de même période, toutes portées par son circuit (Q6–Q8).
- **Partie II (puissances)** : pour calculer $a^n$ par multiplications, $\lceil\log_2 n\rceil\le m(n)\le 2\lfloor\log_2 n\rfloor$ (Q13, Q16) ; `par_division` atteint la borne haute sur les $n=2^p-1$ ; `par_decomposition_binaire` suit l'écriture binaire de $n$ ; pour $n=3^k$ et $n=5^k$, des suites ad hoc de longueurs $2k+1$ et $3k+1$ battent `par_division` (Q20, Q22) ; en général aucun de ces algorithmes n'est optimal (Q23 : $n=15$ en 5 multiplications).
- **Caml** : récursions sur les listes (`@`, `inverse`, `longueur`, `hd`, `tl`), vecteurs (`t.(k)`, `vect_length`, `make_vect`), recherche d'indices par double balayage en $O(k^2)$ (Q24), calcul de $x^n$ en $O(h\,C(h))$ (Q25), énumération exhaustive exponentielle pour `suite_optimale` (Q26–Q27).
- **Limites** : les figures des automates (Q2 à Q5) ne sont pas lisibles dans l'extraction texte → méthodes et réponses paramétriques, rien d'inventé (voir revue).
