# Mines-Ponts MP — Informatique 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cette épreuve de 3 heures comporte 33 questions en deux parties indépendantes. La première compare trois représentations des fréquences des lettres ; la seconde optimise le coût de recherche des mots de code dans un arbre binaire de recherche. On emploie les types et les primitives OCaml de l'énoncé. On note $\Sigma$ l'alphabet, $\lambda$ son cardinal, $n=|t|$ la longueur du texte et, dans la première partie, $v=[w]$ sa valence. Les espaces annoncés excluent le stockage de l'entrée.

## Partie 1 — Fonction de distribution des lettres d'un texte

## 1.1 — Avec un tableau exhaustif et une liste

### Q1
#### Solution

Le type de `fonction1` est **`texte -> int array`**. Le tableau renvoyé a longueur $\lambda$ et sa case d'indice $u$ vaut $|w|_{\sigma_u}$.

Pour le texte vide, `array_make lambda 0` donne exactement les fréquences du mot vide. Supposons la propriété vraie pour le texte `tprime`. Pour `u::tprime`, le tableau obtenu récursivement contient donc les fréquences du suffixe. Ajouter la lettre $\sigma_u$ augmente de un sa fréquence et ne change aucune autre fréquence : c'est exactement la modification effectuée avant de renvoyer `theta`. La propriété en résulte par récurrence sur la longueur.

### Q2
#### Solution

```ocaml
let cree_repartition (t : texte) : repartition =
  let f = fonction1 t in
  let r = ref [] in
  for u = lambda - 1 downto 0 do
    if f.(u) > 0 then r := (u, f.(u)) :: !r
  done;
  !r
```

### Q3
#### Solution

L'initialisation du tableau coûte $\Theta(\lambda)$, les appels de `fonction1` hors initialisation $\Theta(1+n)$, et le parcours final $\Theta(\lambda)$. Le temps est donc **$\Theta(\lambda+n)$**.

### Q4
#### Solution

Le tableau occupe $\Theta(\lambda)$ mots et la liste construite a au plus $\lambda$ couples. **Hors pile d'appels, l'espace est $\Theta(\lambda)$.** Avec la pile OCaml, `fonction1` n'est pas terminale : au fond de la récursion, $n$ incrémentations restent en attente. **L'espace de la fonction telle qu'écrite est alors $\Theta(\lambda+n)$** et ne se borne pas en fonction de $\lambda$ seul.

### Q5
#### Solution

**$v=[w]$ couples**, soit $\Theta(v)$ mots de mémoire pour une répartition non vide.

### Q6
#### Solution

Pour un courriel ordinaire, la longueur $n$ est usuellement très inférieure à $\lambda=1\,114\,112$ et seules quelques dizaines de symboles distincts peuvent suffire. Le temps et l'espace de travail sont alors dominés par le tableau Unicode, de l'ordre du million de cases. La taille du résultat, proportionnelle à $v$, est bien moindre. Ce sont des ordres de grandeur d'usage, non des bornes imposées à un courriel.

## 1.2 — Avec une table modulaire

### Q7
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

### Q8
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

### Q9
#### Solution

```ocaml
let valence (a : repartition array) =
  let v = ref 0 in
  for j = 0 to array_length a - 1 do
    v := !v + list_length a.(j)
  done;
  !v
```

### Q10
#### Solution

On écrit $Z_\ell=\sum_{i=1}^v \mathbf{1}_{\{X_i=\ell\}}$. Sous la condition $X_{i_0}=\ell_0$, le terme d'indice $i_0$ est fixé. Chacun des autres a toujours pour espérance $1/m$ par indépendance. Ainsi,

$$\boxed{\mathbb{E}[Z_\ell\mid X_{i_0}=\ell_0]=\mathbf{1}_{\{\ell=\ell_0\}}+\frac{v-1}{m}.}$$

### Q11
#### Solution

Considérons le modèle de **renommage uniforme** : le motif du texte (positions égales entre elles) est fixé et les $v$ lettres de ce motif reçoivent des numéros distincts tirés uniformément sans remise. Leur ensemble est bien une partie uniforme à $v$ éléments.

Fixons une position du texte, puis le numéro $u$ de sa lettre. Soit $s$ le nombre de numéros de l'alphabet congrus à $u$ modulo $m$. Pour $\lambda>1$, chacun des $v-1$ autres symboles du motif a probabilité $(s-1)/(\lambda-1)$ de tomber dans la même case. Or

$$s-1\le \left\lfloor\frac{\lambda-1}{m}\right\rfloor.$$

La longueur moyenne de la liste finale de cette case est donc au plus $1+(v-1)/m$. La mise à jour ne parcourt pas davantage que cette liste et a un coût fixe supplémentaire. En sommant sur les $n$ positions et en comptant l'initialisation, on obtient

$$\boxed{\mathbb{E}[T]=O\!\left(m+n+\frac{(v-1)n}{m}\right).}$$

Le cas $\lambda=1$ est immédiat. Contrairement à Q10, les numéros sont ici tirés **sans remise** ; l'indépendance des résidus n'est pas requise.

**Limite de l'hypothèse littérale.** L'uniformité du seul ensemble des lettres ne précise pas comment leurs multiplicités leur sont attribuées. Si le texte peut, après le tirage de cet ensemble, répéter systématiquement la dernière lettre de la case la plus chargée, le coût par répétition est celui du **maximum** des charges. L'estimation précédente concerne des accès dont le motif n'est pas choisi en fonction des collisions.

### Q12
#### Solution

**$\Theta(m+v)$** en espace de pointe, table comprise.

### Q13
#### Solution

**$m=256$** est un choix possible : la table reste petite et les numéros distincts compris entre 0 et 255, qui couvrent notamment les caractères usuels de Latin-1, ont des résidus distincts. Les autres caractères restent traités correctement. Il n'y a pas de valeur optimale chiffrée sans données sur le texte.

## 1.3 — Avec un tableau creux

### Q14
#### Solution

Notons $B_v$ les $v$ premières lettres de $\Sigma$ et $P$ l'ensemble des lettres présentes. La condition (ii) donne $P\subseteq I(B_v)$. Or $|P|=v$ et l'image d'un ensemble à $v$ éléments a au plus $v$ éléments. Donc **$I(B_v)=P$**, y compris pour $v=0$.

### Q15
#### Solution

Si $\sigma$ est présente, il existe $\tau\in B_v$ tel que $I(\tau)=\sigma$. Par (iii), $A(\sigma)=\tau$. Ainsi $A(\sigma)\in B_v$ et $I(A(\sigma))=\sigma$. Réciproquement, ces deux conditions placent $\sigma$ dans $I(B_v)$, donc dans $P$ par Q14. En indices, le critère est **$0\le A[u]<v$ et $I[A[u]]=u$**.

### Q16
#### Solution

```ocaml
let est_present ((v, _, i, a) : creux) (u : unicode) =
  let j = a.(u) in
  0 <= j && j < v && i.(j) = u
```

C'est le critère de Q15. Le court-circuit de `&&` empêche la lecture de `i.(j)` si `j` n'est pas un indice actif. Le nombre d'opérations est borné et il n'y a ni appel récursif ni boucle : la fonction termine.

### Q17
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

La mise à jour est destructive. Dans le second cas, $v<\lambda$ puisque $u$ était absent ; le nouveau couple d'indices vérifie `a.(i.(v)) = v`.

### Q18
#### Solution

```ocaml
let cree_tableaucreux (t : texte) : creux =
  let rec lire theta = function
    | [] -> theta
    | u :: s -> lire (incremente_tableaucreux theta u) s
  in
  lire (make_creux lambda) t
```

### Q19
#### Solution

`make_creux` est supposée de temps constant et chaque lettre demande un nombre borné d'accès aux tableaux. Le temps est **$\Theta(1+n)$**.

### Q20
#### Solution

**$\Theta(\lambda)$** pour les trois tableaux de longueur $\lambda$ ; **$\Theta(1)$** espace auxiliaire au-delà du résultat avec le parcours terminal de Q18.

### Q21
#### Solution

Oui, pour une table isolée. Avec $b$ octets par case entière, les trois tableaux représentent environ $3\lambda b$ octets. Pour $b=8$, cela fait **$25{,}5$ Mio**, hors en-têtes ; pour $b=4$, **$12{,}75$ Mio**. C'est réalisable sur un ordinateur ou un téléphone moderne, mais disproportionné pour un seul courriel de faible valence. L'initialisation en temps constant est une hypothèse du sujet, pas une propriété de `array_make`.

## Partie 2 — Un encodeur optimal

## 2.1 — Codes et codages

### Q22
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

### Q23
#### Solution

Pour $\sigma$, la recherche visite $d_\sigma=\operatorname{prof}_A(\sigma)$ sommets et la concaténation copie les $|c(\sigma)|$ bits de son premier argument. Le temps est

$$\boxed{\Theta\!\left(1+\sum_{\sigma\in\Sigma}|w|_\sigma\bigl(d_\sigma+|c(\sigma)|\bigr)\right).}$$

Une majoration utilisant $L$ est $O(1+nL+\sum_{\sigma\in\Sigma}|w|_\sigma d_\sigma)$.

## 2.2 — Arbre de code optimal

### Q24
#### Solution

Dans chaque sous-arbre non vide, toute profondeur augmente de un quand elle est mesurée dans l'arbre entier. La racine elle-même a profondeur un. En notant $W(A)$ la somme des poids des clés de $A$ et en attribuant le coût zéro à l'arbre vide,

$$\boxed{\operatorname{Prof}(A)=W(A)+\operatorname{Prof}(A_g)+\operatorname{Prof}(A_d).}$$

### Q25
#### Solution

Posons $f_i=f(\sigma_i)$, $W_{u,v}=\sum_{i=u}^v f_i$ et notons $D_{u,v}$ le coût optimal ; $D_{u,v}=0$ pour $u>v$. Une clé seule a profondeur un : **$D_{u,u}=f_u$**. Pour $u<v$,

$$\boxed{D_{u,v}=W_{u,v}+\min_{u\le r\le v}\bigl(D_{u,r-1}+D_{r+1,v}\bigr).}$$

En effet, le choix de la racine fixe les deux intervalles de clés des fils. Pour cette racine, la formule de Q24 est minimisée en prenant deux sous-arbres optimaux, que l'on peut choisir indépendamment.

### Q26
#### Solution

On emploie deux tables carrées $D,R$, la seconde mémorisant une racine optimale.

1. **Sommes.** À partir de `f`, calculer le tableau $S$ des sommes préfixes, avec $S_0=0$ et $S_{i+1}=S_i+f_i$. L'appel `poids(u,v)` renvoie $S_{v+1}-S_u$.
2. **Remplissage.** Pour les longueurs $k$ de 1 à $\lambda$, traiter tous les intervalles $[u,v]$ de longueur $k$. Tester chaque racine $r$ de $u$ à $v$ dans la récurrence de Q25, en lisant zéro pour un intervalle vide. Inscrire le minimum, poids de l'intervalle inclus, dans $D_{u,v}$, et le **plus grand** indice minimisant dans $R_{u,v}$. Toutes les lectures portent sur des intervalles plus courts.
3. **Reconstruction.** `arbre(u,v)` renvoie `Nil` si $u>v$. Sinon, pour $r=R_{u,v}$, il renvoie `Noeud (r, c.(r), arbre(u,r-1), arbre(r+1,v))` en notation schématique. Renvoyer `arbre(0,lambda-1)`.

Chaque essai est en temps constant ; le nombre d'essais est $\sum_{k=1}^{\lambda} k(\lambda-k+1)$. La reconstruction crée $\lambda$ nœuds et partage les étiquettes avec `c`. **Temps $\Theta(\lambda^3)$, espace $\Theta(\lambda^2)$.**

## 2.3 — Un arbre de code optimal calculé plus rapidement

### Q27
#### Solution

On note désormais $r_{u,v}=R_{u,v}$ la plus grande racine optimale. Initialiser $r_{u,u}=u$. Pour une longueur $k\ge2$, au lieu de chercher de $u$ à $v$, chercher **de $r_{u,v-1}$ à $r_{u+1,v}$ inclus**. L'encadrement garantit que la plus grande racine optimale reste testée.

Sur une diagonale de longueur d'intervalle $k$, le nombre d'essais vaut

$$\begin{aligned}
N_k
&=\sum_{u=0}^{\lambda-k}\bigl(1+r_{u+1,u+k-1}-r_{u,u+k-2}\bigr)\\
&=\lambda-k+1+r_{\lambda-k+1,\lambda-1}-r_{0,k-2}.
\end{aligned}$$

Il est inférieur à $2\lambda$. Le total des essais est $O(\lambda^2)$ et il y a déjà $\lambda(\lambda+1)/2$ intervalles à traiter. **Le temps est $\Theta(\lambda^2)$.**

### Q28
#### Solution

Tout fils droit de $\sigma_v$ aurait un indice strictement supérieur à $v$. Or $v$ est le maximum de l'intervalle représenté. **Ce fils n'existe pas.**

### Q29
#### Solution

L'ajout indiqué est licite par Q28. Il ne modifie aucune ancienne profondeur et ajoute un terme nul au coût. Inversement, dans un arbre quelconque sur $[u,v+1]$, supprimer le maximum et le remplacer par son éventuel fils gauche donne un arbre sur $[u,v]$. Aucune clé conservée ne descend ; les poids étant non négatifs, son coût ne dépasse pas celui de l'arbre de départ. Celui-ci coûtait donc au moins $D_{u,v}$. **L'arbre obtenu par ajout atteint cette borne et est optimal.**

### Q30
#### Solution

Posons $q=v+1$ et $x=f_q$. Pour chaque arbre $T$ sur $[u,q]$, le coût est une droite $b_T+h_Tx$, où $h_T$ est la profondeur de $\sigma_q$. Leur minimum, $\pi_{u,q}$, est **continu, affine par morceaux et concave** car il y a un nombre fini d'arbres. La pente d'un morceau est **la profondeur de $\sigma_q$ dans tout arbre optimal à l'intérieur de ce morceau**. En effet, la différence entre sa droite et $\pi_{u,q}$ est affine et non négative sur le morceau ; si elle s'annule en un point intérieur, elle y est identiquement nulle. Ainsi, sur tout intervalle ouvert d'affinité, **l'ensemble des arbres optimaux de l'intervalle de clés entier est constant**.

L'assertion de constance pour **tous les sous-intervalles** est fausse. Prenons trois clés consécutives $a<b<c$ de poids $1,1,x$. La racine $b$ donne $3+2x$, la meilleure solution de racine $a$ coûte $\min(3+3x,4+2x)$ et celle de racine $c$ coûte $5+x$. L'optimum est donc affine, égal à $3+2x$ sur $]0,2[$. Pourtant, sur les seules clés $b,c$, les deux coûts sont $1+2x$ et $2+x$ : **la racine optimale change à $x=1$**.

Pour la suite, on appelle **canonique** l'arbre prenant récursivement la plus grande racine optimale. C'est l'arbre optimal dont la liste préfixe des indices est lexicographiquement maximale. Il est donc constant sur un intervalle ouvert d'affinité du problème entier. Cela suffit pour son chemin vers $\sigma_q$. Si l'on a besoin de tous les sous-problèmes à la fois, il faut raffiner le découpage par leurs propres changements de pente.

### Q31
#### Solution

Les $d_k$ sont les indices successifs sur le chemin droit de l'arbre canonique vers son maximum $q$. Ils croissent strictement tant qu'ils sont inférieurs à $q$ et finissent en $q$. Si $m$ est le dernier indice, la profondeur du maximum est $m+1$. À un changement de pente de l'enveloppe concave de Q30, la pente de gauche est strictement supérieure à celle de droite. Ainsi **$m^->m^+$**.

### Q32
#### Solution

On utilise $E(n)$ pour toutes les distributions de poids sur les intervalles concernés. Notons $T^-,T^+$ les arbres canoniques de part et d'autre de $\alpha$ ; tous deux sont optimaux en $\alpha$ par continuité. Choisissons $x_+\in I^+$ assez près de $\alpha$ pour que les arbres canoniques de **tous les suffixes** à $x_+$ soient aussi optimaux en $\alpha$ : c'est possible par le raffinement fini de Q30.

Supposons $d_0^+<d_0^-$. Au rang $m^+$, on a $d_{m^+}^+=q>d_{m^+}^-$. Soit $s$ le premier rang où $d_s^+\ge d_s^-$. Il est strictement positif.

Éliminons un dépassement strict à ce rang. À poids $x_+$ fixé, posons $G(p)=r_{p+1,q}$ pour $u\le p<q$ et $G(q)=q$. Cette application est croissante au sens large : $E(n)$ compare les racines de deux suffixes propres successifs car $v-(p+1)\le n$. Dans $T^-$, remplaçons le sous-arbre droit de la clé $p^-=d_{s-1}^-$ par le sous-arbre canonique sur $[p^-+1,q]$ à $x_+$. L'arbre obtenu est optimal en $\alpha$, par optimalité du sous-arbre de remplacement en $\alpha$. À partir du rang $s-1$, ses indices droits sont les itérés de $G$ issus de $p^-$ ; ceux de $T^+$ partent de $p^+=d_{s-1}^+<p^-$. Il atteint donc $q$ au plus tard au même rang que $T^+$. À coût égal en $\alpha$, sa pente est au plus celle de $T^+$ : à $x_+$ il est encore optimal. Or il conserve la racine $d_0^->d_0^+$, ce qui contredit la maximalité de $d_0^+$. En particulier, le premier dépassement ne peut être strict.

Il reste donc **$d_s^-=d_s^+$**, avec $s<m^+$ puisque l'inégalité au rang $m^+$ est stricte ; avant $s$, on a $d_\ell^+<d_\ell^-$. Échangeons alors dans $T^-$ et $T^+$ les **sous-arbres droits** de cette clé commune. Ils portent sur le même suffixe et sont optimaux en $\alpha$. Le nouvel arbre issu de $T^-$ reste optimal en $\alpha$ et place $q$ à la même profondeur que $T^+$, la greffe étant faite au même rang. Sa droite de coût est donc celle de $T^+$. Il est optimal sur $I^+$ avec la racine $d_0^-$, d'où la contradiction demandée. **La racine ne saute pas vers la gauche.**

### Q33
#### Solution

On raisonne par récurrence simultanément pour tous les poids non négatifs. $E(0)$ est vrai : $r_{u,u+1}$ est entre $u$ et $u+1$, racines des singletons. Supposons $E(n)$ vrai et posons $q=v+1$ avec $v-u\le n+1$. Montrons les deux inégalités, en traitant aussi les égalités de coûts aux bornes des morceaux.

**Ajout du maximum.** Notons $C_i(x)$ le coût optimal sur $[u,q]$ à racine imposée $i$, pour $x=f_q$. Si $i<j$, **$C_i-C_j$ est croissante au sens large**. En effet, après annulation de $W_{u,q}$ dans Q25, les termes variables sont les coûts des suffixes $[i+1,q]$ et $[j+1,q]$. Dans le premier, la profondeur canonique de $q$ est au moins celle du second (profondeur nulle pour le vide) : les chemins vers $q$ s'obtiennent par la même application croissante $p\mapsto r_{p+1,q}$ de Q32, en partant respectivement de $i$ et de $j$. Sur chaque morceau commun d'affinité, Q30 donne donc une pente non négative pour la différence. La continuité étend la monotonie à tout $[0,+\infty[$.

Pour $b=r_{u,v}$, Q29 donne $C_b(0)=D_{u,q}$ au poids $x=0$. Tout $i<b$ vérifie donc $C_i(x)\ge C_b(x)$ pour $x\ge0$. Si un tel $i$ est optimal, $b$ l'est aussi. Ainsi **$r_{u,v}\le r_{u,q}$**.

**Ajout du minimum.** Faisons varier $y=f_u$. Pour $j>b$, la différence $C_j(y)-C_b(y)$ est croissante au sens large : cette fois les termes variables après annulation du poids total sont les coûts des préfixes gauches. La profondeur de $u$ est au moins aussi grande dans le préfixe le plus long. En effet, $E(n)$ rend $p\mapsto r_{u,p-1}$ croissante sur les indices des racines possibles $p>u$, et on la prolonge en fixant $u$ ; en itérant, le chemin qui part de $j>b$ n'atteint pas $u$ avant celui qui part de $b$. On conclut sur les pentes comme précédemment.

Prenons $b=r_{u+1,q}$. À $y=0$, ajouter le minimum comme feuille gauche à un optimum de racine $b$ donne un optimum, par Q29 en miroir. Aucun $j>b$ ne peut alors être optimal : supprimer le minimum donnerait, sans augmentation de coût, un optimum sur $[u+1,q]$ de même racine $j>b$. Ainsi $C_j(0)>C_b(0)$ pour tout $j>b$. L'inégalité stricte persiste pour $y\ge0$, d'où **$r_{u,q}\le r_{u+1,q}$**.

Cela établit $E(n+1)$ jusqu'à la dernière longueur utile, sans restriction supplémentaire lorsque $u=0$. Finalement,

$$\boxed{r_{u,v}\le r_{u,v+1}\le r_{u+1,v+1}\qquad(0\le u\le v\le\lambda-2).}$$

## Bilan

Le tableau exhaustif coûte $\Theta(\lambda+n)$ en temps ; la table modulaire économise la mémoire au prix de recherches en liste ; le tableau creux réalise un comptage en $\Theta(1+n)$ sous l'hypothèse d'initialisation du sujet. Pour l'encodeur, seule la recherche dépend de la forme de l'arbre : la programmation dynamique minimise exactement la profondeur pondérée. La monotonie des racines abaisse de cubique à quadratique le temps de construction.
