# Centrale-Supélec MP — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/453fe700b51fec9076c047e0c694148594dde215#diff-5849c2f6d9718ab6636de8db69a5594d916f21710516654c88e42320bb5184d6) |

## Présentation du sujet

Cette épreuve d'option informatique comporte **39 questions en 4 heures**, calculatrice autorisée. Elle demande de passer d'une définition mathématique à un automate ou à un programme OCaml, puis de prouver que la construction respecte la définition jusque dans les cas limites.

- **I — Langages et automates (Q1 à Q10).** On insère un mot dans un autre, puis on étudie deux opérations de rotation. Le point commun est la coupure d'un mot en deux facteurs ; dans un automate, elle correspond à un état intermédiaire.
- **II — Représentations classiques d'ensembles (Q11 à Q19).** Le tri ne procure pas les mêmes avantages dans une liste, un tableau et un arbre. La primitive à bien comprendre est la partition d'un arbre autour d'une clé.
- **III — Arbres binaires complets (Q20 à Q32).** Un booléen résume la présence d'éléments dans tout un intervalle. La difficulté est moins de programmer les accès que de prouver le coût du successeur en fonction de la **distance** au résultat.
- **IV — Arbres de van Emde Boas (Q33 à Q39).** L'univers est découpé en blocs de largeur égale à sa racine carrée. Le minimum, le maximum et un résumé des blocs non vides permettent de choisir **une seule** recherche récursive.

**Organisation possible.** Réserver 50 minutes à I, 45 à II, 75 à III, 55 à IV et 15 à la relecture. La partie I est indépendante. Q11–Q16, Q20–Q23 et l'exemple de Q33 peuvent être traités sans avoir résolu les preuves les plus longues. En relecture, essayer un ensemble vide, un singleton et une demande de successeur du maximum : ces trois tests révèlent la plupart des erreurs de bord.

## Partie I — Langages et automates

**Rappel.** Un langage régulier est reconnu par un automate fini ; il admet aussi une expression régulière. Ces deux descriptions donnent deux méthodes de preuve différentes : construire des chemins, ou raisonner par induction sur une expression.

### Q1
> [!INDICATION]
> Dans $L\triangleright K$, identifier d'abord le mot qui sert de support. Marquer sur ce mot l'endroit où l'on insère un bloc.

> [!INDICATION]
> Pour un support $(ab)^n$, distinguer les coupures de rang pair et impair. Pour le dernier langage, chercher quels mots supports sont autorisés avec $p=0$.

#### Solution

Le support de la première insertion est constitué uniquement de $b$. Ce qu'il reste à gauche et à droite de la coupure est donc dans $b^*$ ; inversement, deux blocs quelconques de $b$ peuvent constituer ces deux morceaux. Ainsi :

$$\boxed{a^*\triangleright b^*=b^*a^*b^*}$$

Pour le deuxième langage, coupons d'abord entre deux paires $ab$. Nous obtenons $(ab)^i(ba)^k(ab)^j$, et tous les choix d'exposants naturels sont possibles, y compris avec une coupure à une extrémité.

Coupons maintenant entre le $a$ et le $b$ d'une même paire. Le morceau central devient $a(ba)^kb=(ab)^{k+1}$. Le résultat entier appartient déjà à $(ab)^*$, présent dans la première famille pour $k=0$. Finalement :

$$\boxed{(ba)^*\triangleright(ab)^*=(ab)^*(ba)^*(ab)^*}$$

Pour la dernière insertion, le résultat a nécessairement un seul $b$. Cela donne une inclusion dans $a^*ba^*$.

Pour l'autre inclusion, visons $a^iba^j$ sans imposer de relation entre $i$ et $j$. Partons de $ba^j$, qui vérifie la contrainte initiale, et insérons $a^i$ au début. On obtient :

$$\boxed{a^*\triangleright\{a^pba^q:p\le q,\ p,q\in\mathbb N\}=a^*ba^*}$$

> [!METHODE]
> Pour identifier un langage, distinguer une propriété nécessaire des mots produits et une construction de **chaque** mot proposé en réponse. La conservation du nombre de $b$ ne prouve, à elle seule, que la première inclusion.

### Q2
> [!INDICATION]
> Fixer une décomposition du mot support. Dans un produit, où se trouve la coupure par rapport aux facteurs ?

> [!INDICATION]
> Dans une étoile, examiner séparément la décomposition qui ne comporte aucun facteur.

#### Solution

Les formules pour la réunion et le produit sont :

$$\boxed{L\triangleright(K_1\cup K_2)=(L\triangleright K_1)\cup(L\triangleright K_2)}$$

$$\boxed{L\triangleright(K_1K_2)=(L\triangleright K_1)K_2\cup K_1(L\triangleright K_2)}$$

Pour l'étoile, prenons un support $w\in K_1^*$. S'il est écrit comme produit de zéro facteur, c'est $\varepsilon$ et l'on obtient le mot inséré, sans rien ajouter à ses extrémités.

Sinon, écrivons $w=w_1\cdots w_m$ avec $m\ge1$. Il existe un facteur $w_j$ dans lequel placer la coupure. Une frontière entre facteurs peut être rattachée à l'un de ses voisins. Le préfixe avant $w_j$ et le suffixe après $w_j$ appartiennent à $K_1^*$.

Réciproquement, entourer un mot de $L\triangleright K_1$ de deux produits de facteurs de $K_1$ revient à pratiquer une insertion dans leur produit avec le facteur central. On a donc :

$$\boxed{L\triangleright K_1^*=L\cup K_1^*(L\triangleright K_1)K_1^*}$$

> [!PIEGE]
> Le terme isolé $L$ ne peut pas toujours se reconstruire avec les seuls langages auxiliaires mentionnés dans la question. Prendre $K_1=K_2=\varnothing$. Les deux $L\triangleright K_i$ sont alors vides pour tout choix de $L$. Une insertion dans $K_1^*$ produit pourtant exactement $L$.

### Q3
> [!INDICATION]
> Choisir lequel des deux langages décomposer en expression régulière. Q2 fournit les étapes d'hérédité pour un choix bien précis.

#### Solution

Fixons $L$, supposé régulier. On montre par induction sur **l'expression de $K$** que $L\triangleright K$ est régulier.

- Pour $K=\varnothing$, il n'y a pas de support : le résultat est vide.
- Pour $K=\{\varepsilon\}$, le résultat est $L$.
- Pour une lettre $x$, les deux coupures du support $x$ donnent $L\{x\}\cup\{x\}L$, qui est régulier.

Supposons ensuite la propriété établie pour les sous-expressions. Chaque ligne de Q2 n'utilise à droite que des langages déjà réguliers, combinés par réunion, concaténation et étoile. Ce sont des opérations de clôture des langages réguliers. L'induction couvre toute expression régulière : **$L\triangleright K$ est régulier**.

### Q4
> [!INDICATION]
> Reprendre l'exemple de Q1 où l'insertion fait disparaître une inégalité entre deux exposants.

> [!INDICATION]
> Si deux longueurs de préfixe conduisaient au même état, chercher un suffixe commun qui teste précisément la plus petite longueur.

#### Solution

Prenons $L=a^*$ et $K=\{a^pba^q:p\le q,\ p,q\in\mathbb N\}$. Q1 donne $L\triangleright K=a^*ba^*$, donc un langage régulier.

Reste à exclure la régularité de $K$. S'il était régulier, il aurait un automate fini déterministe. Depuis l'état initial, lisons successivement les préfixes $\varepsilon,a,a^2,\ldots$. Il y en a une infinité et l'automate n'a qu'un nombre fini d'états : pour deux entiers $i<j$, les lectures de $a^i$ et $a^j$ aboutissent au même état.

Lisons maintenant $ba^i$ depuis cet état. Dans le premier cas, le mot entier est $a^iba^i$, qui doit être accepté. Dans le second, c'est $a^jba^i$, qui doit être rejeté puisque $j>i$. Un automate déterministe ne peut avoir deux comportements sur le même suffixe depuis le même état. **$K$ n'est pas régulier.**

> [!METHODE]
> Pour montrer qu'une mémoire finie ne suffit pas, exhiber des préfixes deux à deux distinguables par une continuation. Le suffixe peut dépendre des deux préfixes choisis.

### Q5
> [!INDICATION]
> Séparer la lecture du support en deux phases : avant l'insertion et après l'insertion.

> [!INDICATION]
> Pendant la lecture du mot inséré, quelle information faudra-t-il avoir gardée pour pouvoir reprendre le chemin du support ?

#### Solution

Notons $\mathcal A_K=(Q_K,I_K,F_K,\Delta_K)$ l'automate du support, et $\mathcal A_L=(Q_L,I_L,F_L,\Delta_L)$ celui du bloc inséré. On construit deux copies de l'automate du support, avec des états $q^-$ avant l'insertion et $q^+$ après.

Lorsqu'on quitte $q^-$, on entre dans une copie de $\mathcal A_L$ portant l'indice $q$. On ne peut la quitter que depuis un de ses états finals, et uniquement pour reprendre en $q^+$.

Formellement, le quadruplet $(Q',I',F',\Delta')$ est défini par :

$$Q'=\{q^-,q^+:q\in Q_K\}\ \sqcup\ \{[q,s]:q\in Q_K,\ s\in Q_L\}$$

$$I'=\{i^-:i\in I_K\}$$

$$F'=\{f^+:f\in F_K\}$$

Pour $\Delta'$, on prend les transitions suivantes et aucune autre :

| Rôle | Transitions | Conditions |
|---|---|---|
| Lire le support | $q^-\xrightarrow{x}r^-$ et $q^+\xrightarrow{x}r^+$ | $(q,x,r)\in\Delta_K$ |
| Lire l'insertion | $[q,s]\xrightarrow{x}[q,t]$ | $q\in Q_K$, $(s,x,t)\in\Delta_L$ |
| Commencer l'insertion | $q^-\xrightarrow{\varepsilon}[q,i]$ | $q\in Q_K$, $i\in I_L$ |
| Finir l'insertion | $[q,f]\xrightarrow{\varepsilon}q^+$ | $q\in Q_K$, $f\in F_L$ |

> [!PIEGE]
> Avec une seule copie partagée de $\mathcal A_L$ et des sorties vers tous les états de reprise, un chemin pourrait quitter le support en $q$ et revenir en $r\ne q$. Les deux morceaux ne seraient plus nécessairement ceux d'un même chemin acceptant du support.

### Q6
> [!INDICATION]
> Distinguer « une rotation » de « toutes les rotations ». Pour $L_2$, séparer d'abord les mots d'après leur dernière lettre.

#### Solution

Dans $L_1$, un mot non vide a la forme $(ab)^n$. En déplaçant le dernier $b$ en tête, on obtient $(ba)^n$. Une deuxième rotation remet le $a$ final au début et redonne $(ab)^n$. Le mot vide est fixe. Ainsi :

$$\boxed{\sigma(L_1)=(ba)^*}$$

$$\boxed{\widehat L_1=(ab)^*\cup(ba)^*}$$

Dans $L_2$, les mots de la forme $a^nba$ donnent $a^{n+1}b$. Ceux de la forme $a^nb$ donnent $ba^n$. Cela décrit l'image en un coup :

$$\boxed{\sigma(L_2)=aa^*b\cup ba^*}$$

Pour l'image itérée, tous les mots ont toujours un unique $b$. Inversement, pour chaque nombre $n$ de lettres $a$, le mot $a^nb$ appartient au langage initial. En parcourant toutes ses rotations, on place le $b$ à chacune des $n+1$ positions. D'où :

$$\boxed{\widehat L_2=a^*ba^*}$$

### Q7
> [!INDICATION]
> Sur un chemin acceptant non vide, isoler la dernière transition. Comment imposer, à l'aide de $X$, que son étiquette soit un mot de longueur exactement un ?

#### Solution

Un mot non vide s'écrit $ux$ avec $x\in X$. L'automate l'accepte exactement quand il peut enchaîner les deux étapes suivantes :

- Suivre un chemin étiqueté par $u$ d'un état initial $i$ à un état $q$.
- Suivre une transition étiquetée par $x$ de $q$ à un état final $f$.

Le premier facteur est donc pris dans $L_{i,q}$. Le second est pris dans $L_{q,f}\cap X$ pour ne garder que les lettres.

Après rotation, le **second facteur passe en premier**. Réciproquement, à partir d'un mot dans le produit ainsi renversé, on remet la lettre en fin de mot et on concatène les deux chemins dans leur ordre initial. Pour $\varepsilon$, il n'y a pas de dernière transition. Il faut ajouter $D=\{\varepsilon\}$ si $I\cap F\ne\varnothing$, et $D=\varnothing$ sinon. Finalement :

$$\boxed{\sigma(L)=D\cup\bigcup_{i\in I,\,q\in Q,\,f\in F}(L_{q,f}\cap X)L_{i,q}}$$

### Q8
> [!INDICATION]
> Pour reconnaître un langage de chemins $L_{q,r}$, faut-il changer les transitions de l'automate ?

#### Solution

Gardons le graphe de l'automate, avec $q$ pour seul état initial et $r$ pour seul état final. Le langage accepté est précisément $L_{q,r}$ ; il est donc régulier. Le langage $X=\{a,b\}$, constitué de deux mots d'une lettre, est lui aussi régulier.

Dans Q7, les intersections avec $X$ sont régulières. On concatène ensuite des langages réguliers et on en fait la réunion sur un nombre **fini** de triplets d'états. Le terme $D$ est fini. Il s'ensuit que **$\sigma(L)$ est régulier**.

### Q9
> [!INDICATION]
> Raisonner par contraposition. Décrire l'opération qui annule une rotation vers la droite et reprendre le découpage de Q7 à l'autre extrémité du chemin.

#### Solution

La rotation vers la gauche $\tau$ fixe $\varepsilon$. Pour une lettre $x$, elle envoie $xu$ sur $ux$. Elle est inverse de $\sigma$ sur chaque mot.

Montrons que $\tau$ préserve la régularité. Soit $M$ régulier, reconnu par un automate dont on reprend les notations de Q7.

Pour un mot non vide, c'est maintenant la **première** transition qui porte la lettre isolée. On lit cette lettre de $i$ à $q$. L'état $q$ est le point de départ du reste du chemin, qui mène à $f$. Avec $D=M\cap\{\varepsilon\}$, on en déduit :

$$\tau(M)=D\cup\bigcup_{i\in I,\,q\in Q,\,f\in F}L_{q,f}(L_{i,q}\cap X)$$

Le membre de droite est régulier pour les mêmes raisons qu'en Q8. Si $\sigma(L)$ était régulier, son image par $\tau$ le serait aussi ; or cette image est $L$. Par contraposition, **si $L$ n'est pas régulier, $\sigma(L)$ ne l'est pas**.

> [!PIEGE]
> La bijectivité de la rotation ne suffit pas à elle seule : il faut vérifier que la **transformation inverse** préserve aussi la classe des langages réguliers.

### Q10
> [!INDICATION]
> Sur un mot fixé, caractériser une rotation d'un nombre quelconque de positions par une seule coupure du mot.

> [!INDICATION]
> Pour la réciproque, chercher un langage non régulier qui contienne au moins un représentant de chaque famille de mots à un seul $b$ ayant la même longueur.

#### Solution

Écrivons un mot $uv$. Déplacer toutes les lettres du suffixe $v$ par $|v|$ rotations donne $vu$. Inversement, sur un mot de longueur $m>0$, on peut réduire le nombre de rotations modulo $m$ : le résultat est de cette forme. Pour le mot vide, on prend simplement les deux facteurs vides.

Dans l'automate de $L$, une factorisation $uv$ d'un mot accepté détermine une coupure du chemin en un état $q$.

Avant la coupure, $u$ appartient à $L_{i,q}$. Après elle, $v$ appartient à $L_{q,f}$. Inversement, ces deux conditions suffisent pour que $uv$ soit accepté. Par échange des facteurs :

$$\boxed{\widehat L=\bigcup_{i\in I,\,q\in Q,\,f\in F}L_{q,f}L_{i,q}}$$

Le produit contient le mot vide seulement si ses deux facteurs peuvent être vides, donc si $i=q=f$. La formule couvre ce cas sans correction supplémentaire. **La clôture par rotation d'un langage régulier est régulière** : on a remplacé la réunion a priori infinie des itérées par une réunion finie de produits réguliers.

Pour la réciproque, prenons $K$ de Q4. Pour tout $n$, il contient $ba^n$. Par rotation, ce seul mot fournit tous les mots de longueur $n+1$ ayant exactement un $b$.

Aucun autre type de mot ne peut apparaître. Ainsi $\widehat K=a^*ba^*$ est régulier alors que $K$ ne l'est pas.

> [!METHODE]
> Dans Q7 et Q10, on échange deux morceaux du chemin. La différence est la longueur du morceau qui revient en tête : **une lettre** en Q7, **un suffixe quelconque** en Q10.

## Partie II — Représentations classiques d'ensembles

Pour exploiter le tri, il faut tenir compte du mode d'accès. Une liste donne sa tête en temps constant, un tableau donne n'importe quelle case en temps constant, un ABR permet de choisir un seul sous-arbre à partir d'une comparaison.

**II.A — Avec une liste triée**

### Q11
> [!INDICATION]
> À la première clé qui satisfait la comparaison demandée, se demander si une clé plus loin dans la liste pourrait être une meilleure réponse.

#### Solution

Les clés étant croissantes, aucune clé qui suit la première clé $>x$ ne sera plus petite qu'elle. Il suffit de sauter les têtes $\le x$. La liste vide est à la fois un cas d'entrée valide et le signe que la recherche a échoué.

```ocaml
let rec succ_list l x =
  match l with
  | [] -> -1
  | y :: suite -> if y > x then y else succ_list suite x
```

Si $x$ est au moins égal au maximum, toutes les cellules sont examinées. Le temps dans le pire cas est **$\Theta(n+1)$** pour $n$ éléments. La présence éventuelle de $x$ ne provoque pas l'arrêt : on veut son successeur strict.

**II.B — Avec un vecteur trié**

### Q12
> [!INDICATION]
> Distinguer trois coûts : lire un rang connu, trouver un rang, et faire de la place à ce rang.

#### Solution

La case 0 n'est pas une clé. Elle contient $n$, ce qui permet d'ignorer toutes les cases au-delà de $n$.

- **Maximum : $\Theta(1)$.** Si $n=0$, l'ensemble n'a pas de maximum. Sinon, la dernière clé significative `t.(n)` est la réponse, sans parcours.
- **Appartenance : $\Theta(\log_2(n+2))$ dans le pire cas.** Comparer avec la clé médiane des indices encore possibles ; conclure sur une égalité, sinon éliminer la moitié qui ne peut pas contenir $x$. Un intervalle de recherche vide indique l'absence.
- **Insertion : $\Theta(n+1)$ dans le pire cas.** Trouver le premier rang dont la valeur dépasse $x$, ou le rang $n+1$. Décaler le suffixe vers les indices supérieurs, écrire $x$ au rang libre et incrémenter le cardinal. Même si le rang est trouvé par dichotomie, une insertion en première position déplace $n$ clés.

> [!PIEGE]
> Pour un décalage vers la droite dans le même tableau, copier de la fin vers le début : l'ordre contraire écraserait la prochaine clé à copier.

### Q13
> [!INDICATION]
> Ne pas chercher une occurrence de $x$. Chercher la frontière entre les valeurs $\le x$ et les valeurs $>x$.

> [!INDICATION]
> Prévoir un rang de réponse pour « toutes les clés sont trop petites », sans supposer qu'une case du tableau existe à ce rang.

#### Solution

Notons $j$ le premier indice de clé $>x$, et posons $j=n+1$ s'il n'y en a pas. On maintient $g\le j\le d$, initialement avec $g=1$ et $d=n+1$.

Tant que $g<d$, le milieu arrondi vers le bas est strictement inférieur à $d$, donc c'est un indice de clé valide.

- Si `t.(m) <= x`, même l'indice `m` est à éliminer : on passe à `m + 1`.
- Si `t.(m) > x`, `m` peut être la réponse : on le conserve comme borne supérieure.

```ocaml
let succ_vect t x =
  let n = t.(0) in
  let rec cherche g d =
    if g = d then g
    else
      let m = g + (d - g) / 2 in
      if t.(m) <= x then cherche (m + 1) d
      else cherche g m
  in
  let j = cherche 1 (n + 1) in
  if j = n + 1 then -1 else t.(j)
```

L'écart entre les bornes décroît strictement. À l'arrêt, l'invariant impose que le rang trouvé soit $j$. Pour $n=0$, la recherche s'arrête immédiatement. Sur le tableau du sujet, la requête 5 renvoie 7 et la requête 7 renvoie $-1$, même si d'autres entiers figurent dans les cases non significatives.

### Q14
> [!INDICATION]
> Compter les rangs de réponse, y compris celui qui signale l'absence de successeur, et suivre leur nombre après une comparaison.

#### Solution

Initialement, il y a $n+1$ rangs candidats. Le test au milieu les répartit en deux groupes dont les tailles diffèrent d'au plus un. Après $k$ tests, le groupe restant contient donc au plus $\lceil(n+1)/2^k\rceil$ candidats. Un seul suffit pour terminer.

Le nombre maximal de comparaisons est $\lceil\log_2(n+1)\rceil$ : un arbre de décisions binaires de profondeur plus petite ne séparerait pas les $n+1$ rangs possibles. Chaque appel a par ailleurs un coût fixe. Ainsi le temps est **$\Theta(\log_2(n+2))$**, écriture qui couvre aussi l'appel constant sur un tableau sans clé.

### Q15
> [!INDICATION]
> Reprendre la fusion du tri fusion. Lorsque les deux premières clés encore disponibles sont égales, décider combien de clés produire et quels indices faire avancer.

#### Solution

On utilise deux indices de lecture `i`, `j` et un nombre `k` de clés déjà émises. Le prochain élément de l'union est la plus petite des têtes restantes. On l'écrit **une fois**, puis on consomme cette valeur dans chacune des entrées où elle est en tête.

On suit la convention du début de II.B. Les entrées et la sortie ont chacune $N+1$ cases, dont une pour le cardinal. Si on lit littéralement Q15 avec des entrées de longueur $N$, remplacer la longueur allouée par `Array.length t1 + 1` pour que la sortie puisse contenir $N$ clés en plus du cardinal.

```ocaml
let union_vect t1 t2 =
  let (n1, n2) = (t1.(0), t2.(0)) in
  let r = Array.make (Array.length t1) 0 in
  let (i, j, k) = (ref 1, ref 1, ref 0) in
  while !i <= n1 || !j <= n2 do
    let y =
      if !i > n1 then t2.(!j)
      else if !j > n2 then t1.(!i)
      else if t1.(!i) <= t2.(!j) then t1.(!i)
      else t2.(!j)
    in
    k := !k + 1;
    r.(!k) <- y;
    if !i <= n1 && t1.(!i) = y then i := !i + 1;
    if !j <= n2 && t2.(!j) = y then j := !j + 1
  done;
  r.(0) <- !k;
  r
```

Après chaque tour, le préfixe produit est trié, sans doublon, et contient exactement les valeurs des préfixes consommés. Au moins un indice avance. La fusion seule coûte $O(n_1+n_2+1)$ ; il faut aussi compter l'initialisation du tableau de sortie si l'on mesure le coût de l'appel complet.

**II.C — Avec un arbre binaire de recherche**

### Q16
> [!INDICATION]
> Comparer la racine à toutes les clés de son fils gauche. À quelle condition peut-on s'arrêter à la racine courante ?

#### Solution

Dès que le fils gauche est non vide, il contient des clés plus petites que la racine, alors que le fils droit n'en contient aucune. On descend donc à gauche jusqu'à un nœud sans fils gauche. Seul le cas d'un arbre vide dès l'entrée doit renvoyer $-1$.

```ocaml
type abr = Nil | Noeud of int * abr * abr

let rec min_abr a =
  match a with
  | Nil -> -1
  | Noeud (y, Nil, _) -> y
  | Noeud (_, g, _) -> min_abr g
```

Sur l'ABR d'exemple du sujet, le chemin depuis 5 s'arrête à 2. La présence de 3 dans le sous-arbre de 2 ne peut pas diminuer ce minimum.

### Q17
> [!INDICATION]
> Comparer $x$ à la racine $y$. Identifier le sous-arbre dont toutes les clés sont déjà du bon côté de $x$.

> [!INDICATION]
> Après l'unique appel récursif, replacer $y$ avec ses deux côtés dans le bon arbre de sortie. Vérifier à la fois les inégalités par rapport à $x$ et celles par rapport à $y$.

#### Solution

Si $x=y$, il n'y a rien à reconstruire : les fils gauche et droit sont les deux sorties et l'indicateur est vrai. Si l'arbre est vide, les deux sorties sont vides et l'indicateur est faux.

Supposons $x<y$. Toutes les clés du fils droit `d` sont supérieures à $y$, donc à $x$. Partitionnons seulement `g`.

Sa partie `u` de clés $<x$ est la sortie gauche définitive. Les clés de sa partie `v` vérifient $x<\text{clé}<y$ : `v` devient le fils gauche de $y$ dans la sortie droite. Le cas $y<x$ se traite en échangeant les rôles.

```ocaml
let rec partitionne_abr a x =
  match a with
  | Nil -> (false, Nil, Nil)
  | Noeud (y, g, d) ->
      if x = y then (true, g, d)
      else if x < y then
        let (b, u, v) = partitionne_abr g x in
        (b, u, Noeud (y, v, d))
      else
        let (b, u, v) = partitionne_abr d x in
        (b, Noeud (y, g, u), v)
```

> [!METHODE]
> Avec un type d'arbre non mutable, on peut reconstruire uniquement les nœuds d'un chemin. Les sous-arbres non visités sont réutilisés tels quels ; les rattacher ne coûte pas une copie de toutes leurs clés.

### Q18
> [!INDICATION]
> Ici, placer $x$ à une feuille ne suffit pas. Se demander quelles doivent être les clés des deux fils de la racine imposée.

#### Solution

Le fils gauche de la nouvelle racine doit contenir exactement les anciennes clés $<x$, et le fils droit exactement les anciennes clés $>x$. Q17 fournit ces deux arbres, que $x$ ait été présent ou non. On n'a pas besoin du booléen :

```ocaml
let insertion_abr a x =
  let (_, g, d) = partitionne_abr a x in
  Noeud (x, g, d)
```

Pour un arbre donné, la partition suit le chemin de recherche de $x$. Chaque retour reconstruit au plus un nœud, et la création de la racine finale coûte un temps constant. Le maximum sur $x$, pour un arbre non vide de hauteur $h$, est **$\Theta(h+1)$** : on peut notamment choisir la clé d'un nœud de profondeur maximale.

Si l'on ne connaît que $n=|E|$, un arbre en chaîne peut avoir hauteur $n-1$. Le pire temps est donc **$\Theta(n+1)$**, et non systématiquement logarithmique. Le cas vide ne coûte que la création de la racine.

### Q19
> [!INDICATION]
> Choisir une racine de l'union, puis utiliser Q17 pour que les deux unions récursives reçoivent uniquement des clés compatibles entre elles.

#### Solution

Lorsque les deux arbres sont non vides, choisissons la racine $x$ du premier arbre. Ses fils répartissent déjà les autres clés du premier ensemble. Il reste à répartir **le second** par rapport à la même clé. Une éventuelle occurrence de $x$ dans ce second arbre doit disparaître à ce stade, puisque l'on va créer la racine $x$.

```ocaml
let rec union_abr a b =
  match a, b with
  | Nil, _ -> b
  | _, Nil -> a
  | Noeud (x, g, d), t ->
      let (_, u, v) = partitionne_abr t x in
      Noeud (x, union_abr g u, union_abr d v)
```

Les appels récursifs portent sur des fils stricts du premier arbre. Par induction, le premier appel réunit exactement les clés $<x$ et le second celles $>x$. La racine complète donc l'union tout en préservant la propriété d'ABR.

## Partie III — Représentation par arbres binaires complets

Notons $U=2^p$ la taille de l'univers. L'idée utile pour toute la partie est d'associer à chaque nœud **l'intervalle de ses feuilles**. Un nœud est vrai si et seulement si son intervalle rencontre $E$, car son étiquette est le « ou » de celles de ses fils.

### Q20
> [!INDICATION]
> Compter les nœuds des niveaux strictement précédents, puis raisonner sur la hauteur restant à parcourir sous le nœud $i$.

#### Solution

Le niveau zéro comporte un nœud. Chaque niveau avant les feuilles possède deux fois plus de nœuds que le précédent ; le niveau $k$ en a donc $2^k$. La somme des effectifs précédents vaut $2^k-1$. La numérotation commençant à 1, les numéros du niveau $k$ forment l'intervalle entier :

$$\boxed{[2^k,\,2^{k+1}-1]}$$

Inversement, l'unique profondeur de $i$ est $k=\lfloor\log_2 i\rfloor$. Il reste $p-k$ étapes de dédoublement pour atteindre ses feuilles. Leur nombre est :

$$\boxed{2^{p-\lfloor\log_2 i\rfloor}}$$

Pour une feuille, l'exposant vaut zéro : le sous-arbre réduit à cette feuille comporte bien une feuille.

### Q21
> [!INDICATION]
> Numéroter provisoirement les positions sur un niveau à partir de zéro. Deux fils consécutifs correspondent à chaque position du niveau précédent.

#### Solution

Sur le niveau $k$, écrivons $i=2^k+j$. Avant les fils de ce nœud, on trouve les deux fils de chacun des $j$ nœuds placés à sa gauche. Le fils gauche occupe donc la position $2j$ du niveau $k+1$ et porte le numéro $2^{k+1}+2j=2i$. Le fils droit vient immédiatement après.

**Fils gauche : $2i$ ; fils droit : $2i+1$**, à condition que $i$ ne soit pas une feuille. Ces deux nombres ont le même quotient entier par 2, d'où **père de $i$ : $\lfloor i/2\rfloor$** pour $i>1$. La case 0 ne désigne pas un père de la racine.

### Q22
> [!INDICATION]
> L'entier demandé détermine directement un numéro de feuille. Tester la validité de cet entier avant de fabriquer l'indice.

#### Solution

La longueur physique est $2U$, et la feuille d'une clé valide $x$ porte le numéro $U+x$. On utilise un alias de type OCaml et les tests à court-circuit :

```ocaml
type ensemble = bool array

let appartient e x =
  let u = Array.length e / 2 in
  x >= 0 && x < u && e.(u + x)
```

La lecture `e.(u + x)` n'a lieu que si $0\le x<U$. En particulier, pour une valeur négative on ne risque pas de prendre un nœud interne pour une feuille. Il y a un nombre fixe d'opérations : **temps $\Theta(1)$**, indépendamment de $|E|$ et de $p$.

### Q23
> [!INDICATION]
> Remplir d'abord toutes les feuilles. Trouver ensuite un ordre de parcours des indices qui garantisse que les deux fils sont prêts au moment de calculer le père.

#### Solution

`u` est déjà la **valeur $2^p$**, et non l'exposant $p$. On crée un tableau entièrement faux. Pour chaque clé de la liste, on marque sa feuille ; on n'a encore besoin d'aucune propagation. Les indices des fils d'un nœud étant plus grands que celui du nœud, le parcours décroissant des indices internes termine le calcul.

```ocaml
let fabrique l u =
  let e = Array.make (2 * u) false in
  let rec marque cles =
    match cles with
    | [] -> ()
    | x :: suite ->
        e.(u + x) <- true;
        marque suite
  in
  marque l;
  for j = 1 to u - 1 do
    let i = u - j in
    e.(i) <- e.(2 * i) || e.(2 * i + 1)
  done;
  e
```

L'initialisation coûte $\Theta(U)$, le marquage $O(|\ell|+1)$ et le parcours interne $O(U)$. Comme les clés sont distinctes et dans l'univers, $|\ell|\le U$. **Coût total : $\Theta(2^p)$.**

> [!METHODE]
> Lors d'une construction en bloc, calculer chaque résumé une seule fois après ses descendants. Cela donne directement la borne demandée, sans devoir analyser des remontées répétées.

### Q24
> [!INDICATION]
> Après insertion, quelles valeurs booléennes peuvent changer ? Repérer une condition d'arrêt qui ne demande pas de monter systématiquement à la racine.

#### Solution

Seuls les ancêtres de la feuille insérée, feuille comprise, peuvent changer. Sur ce chemin, les changements possibles sont exclusivement de `false` à `true`. Dès qu'on trouve un nœud déjà vrai, il contenait déjà une feuille présente ; aucun de ses ancêtres ne peut donc être faux.

```ocaml
let insere e k =
  let rec monte i =
    if i <> 0 && not e.(i) then begin
      e.(i) <- true;
      monte (i / 2)
    end
  in
  monte (Array.length e / 2 + k)
```

Le passage éventuel de l'indice 1 à l'indice 0 termine la récursion sans lire la case 0. Si la feuille était déjà vraie, un seul test suffit. Même pour une nouvelle clé, un père déjà vrai arrête immédiatement la propagation après la modification de la feuille. **Meilleur cas $\Theta(1)$ ; pire cas $\Theta(p+1)$**, par exemple sur un ensemble initialement vide.

### Q25
> [!INDICATION]
> La suppression n'est pas une simple inversion du code d'insertion. Avant d'éteindre le père, quelle information faut-il vérifier dans ses fils ?

#### Solution

Si la feuille est absente, il n'y a rien à faire. Sinon, on l'éteint. Le père ne doit s'éteindre que si ses **deux** fils sont désormais faux. S'il reste vrai, ses ancêtres restent vrais et la remontée est terminée.

```ocaml
let supprime e k =
  let rec eteint i =
    e.(i) <- false;
    if i > 1 then begin
      let j = i / 2 in
      if not (e.(2 * j) || e.(2 * j + 1)) then eteint j
    end
  in
  let i = Array.length e / 2 + k in
  if e.(i) then eteint i
```

On fait un travail constant à chaque niveau visité. Au maximum, la feuille et ses $p$ ancêtres changent d'étiquette ; cela arrive si $k$ était le seul élément. **Le pire temps est $\Theta(p+1)$.**

### Q26
> [!INDICATION]
> Dans un sous-arbre vrai, préférer un côté s'il est non vide. Une fois arrivé à une feuille, distinguer son numéro de la clé qu'elle code.

#### Solution

Si `e.(i)` est faux, tout l'intervalle est vide. Sinon, cherchons la feuille vraie la plus à gauche. Quand le fils gauche est vrai, il contient un candidat plus petit que toute valeur du fils droit. Quand il est faux, le fils droit est nécessairement vrai : on descend donc sans avoir à tester les deux fils.

```ocaml
let minlocal e i =
  let u = Array.length e / 2 in
  let rec descend j =
    if j >= u then j - u
    else if e.(2 * j) then descend (2 * j)
    else descend (2 * j + 1)
  in
  if e.(i) then descend i else -1
```

À l'arrivée, il faut retrancher `u` au numéro de feuille. Pour un sous-arbre vide, le temps est **$\Theta(1)$**. Sinon, chaque appel descend d'un niveau, depuis la profondeur $\lfloor\log_2 i\rfloor$ jusqu'à $p$. Le temps est **$\Theta(1+p-\lfloor\log_2 i\rfloor)$**. En particulier, `minlocal e 1` calcule le minimum global.

### Q27
> [!INDICATION]
> Formuler un invariant sur la portion de l'intervalle courant située strictement après $x$. Il n'est pas nécessaire que l'intervalle entier soit vide.

> [!INDICATION]
> Pour la remontée, dessiner les deux cas : le nœud courant est fils gauche, ou bien il est fils droit. Son voisin droit du même niveau n'est pas toujours son frère.

#### Solution

À tout instant, $i$ est un ancêtre de la feuille de $x$. Son bloc $B$ contient donc $x$.

Utilisons l'invariant suivant : **la partie de $B$ strictement à droite de $x$ ne contient aucune clé de $E$**. À l'initialisation, $B=\{x\}$, et cette affirmation ne dépend même pas de l'appartenance de $x$.

Pour effectuer une remontée, le voisin droit du même niveau doit exister et être vide. Examinons le bloc du père :

- si $i$ est fils gauche, son père réunit $B$ et précisément ce voisin droit vide ; la nouvelle portion à droite de $x$ ne contient toujours rien ;
- si $i$ est fils droit, le bloc ajouté par le père est entièrement à gauche de $B$ ; la portion située après $x$ n'a pas changé.

La profondeur décroît à chaque remontée ; la racine étant seule sur son niveau, la boucle termine. À l'arrêt, il y a deux possibilités. Si $i$ est le dernier du niveau, $B$ s'étend jusqu'au bout de l'univers : l'invariant exclut tout successeur. Sinon, le bloc immédiatement suivant est non vide. Il commence juste après $B$, donc son minimum est strictement supérieur à $x$ et aucune clé ne peut s'intercaler. **C'est bien le successeur.**

> [!PIEGE]
> Un parcours qui monte obligatoirement au premier ancêtre commun de $x$ et de son successeur n'est pas celui du sujet. Deux feuilles consécutives peuvent être voisines sans être sœurs ; ici on teste directement ce voisinage.

### Q28
> [!INDICATION]
> Maintenir, en plus du numéro courant, le dernier numéro de son niveau. Examiner ce que devient ce dernier numéro quand on prend son père.

#### Solution

Au niveau des feuilles, le dernier numéro est `Array.length e - 1`. Si un niveau finit en $2^{k+1}-1$, le quotient entier de ce numéro par 2 est $2^k-1$, dernier numéro du niveau précédent. On peut donc faire évoluer la borne `fin` aussi simplement que l'indice `i`.

```ocaml
let successeur e x =
  let u = Array.length e / 2 in
  let rec cherche i fin =
    if i = fin then -1
    else if e.(i + 1) then minlocal e (i + 1)
    else cherche (i / 2) (fin / 2)
  in
  if x < 0 then minlocal e 1
  else if x >= u then -1
  else cherche (u + x) (Array.length e - 1)
```

On traite le bord **avant** l'accès au voisin : `i + 1` n'est pas un voisin du même niveau si `i = fin`. Les deux gardes initiales permettent aussi d'utiliser la fonction hors univers. Pour un entier négatif, le premier élément strictement supérieur, s'il existe, est le minimum global. Dans l'univers, la correction est exactement celle de Q27.

### Q29
> [!INDICATION]
> Mesurer la hauteur de recherche depuis les feuilles plutôt que la profondeur depuis la racine. Quelle est la longueur d'un bloc après plusieurs remontées ?

> [!INDICATION]
> Si la dernière remontée a été nécessaire, un bloc voisin entier venait d'être déclaré vide. Le situer par rapport aux deux clés.

#### Solution

Soient $y$ le successeur de $x$ et $r$ le nombre de remontées accomplies avant de le localiser dans le bloc voisin. À ce moment, les blocs ont $2^r$ feuilles. L'appel à `minlocal` parcourt $r$ arêtes en descente.

Comme chaque test de bord ou de présence coûte un temps borné, le coût total est au plus $A+Br$ pour des constantes universelles $A,B$.

Pour $r=0$, on a trouvé la feuille voisine : le coût est constant. Pour $r\ge1$, regardons le niveau **précédant** la dernière remontée. À ce niveau, le bloc de $x$ n'a, d'après l'invariant, aucune clé après $x$. Son voisin droit existe, est vide et comporte $2^{r-1}$ positions. Puisque $y$ existe, il se trouve au-delà de toutes ces positions. Par conséquent :

$$y-x\ge 2^{r-1}+1$$

On obtient $r\le 1+\log_2(y-x)$. En augmentant au besoin une constante $K$, on a dans tous les cas :

$$\boxed{T(x)\le K\bigl(\log_2(y-x)+2\bigr)}$$

Ce résultat est plus précis que $O(p+1)$. Si $y=x+1$, le successeur est trouvé en temps constant même lorsque $p$ est grand. Pour l'appel sur le maximum, on utilisera en Q31 la borne de même forme donnée par l'énoncé, avec la distance à $2^p$.

### Q30
> [!INDICATION]
> Chercher le premier élément une seule fois, puis passer d'un élément visité au suivant. Choisir une condition d'arrêt valable aussi pour l'ensemble vide.

#### Solution

Le minimum fournit un point de départ. À chaque clé effectivement rencontrée, on incrémente un accumulateur et on demande son successeur. La sentinelle $-1$ ne désigne jamais une clé de l'univers.

```ocaml
let cardinal e =
  let rec compte x n =
    if x = -1 then n
    else compte (successeur e x) (n + 1)
  in
  compte (minlocal e 1) 0
```

À l'entrée de `compte`, `n` est le nombre de clés déjà comptées et `x` la première clé restant à compter, ou $-1$ s'il n'y en a plus. Le caractère strict du successeur assure la progression. Pour un arbre vide, `minlocal` rend immédiatement $-1$ et la réponse est zéro.

### Q31
> [!INDICATION]
> Ne pas multiplier le pire coût d'un successeur par le nombre de clés. Écrire le coût de chaque appel avec **son propre écart**.

> [!INDICATION]
> Ajouter une borne fictive après le maximum pour inclure le dernier appel. On connaît alors la somme des écarts ; la concavité relie la moyenne de leurs logarithmes au logarithme de leur moyenne.

#### Solution

Si $n=0$, la racine fausse suffit pour terminer en **temps $\Theta(1)$**. Supposons maintenant $n\ge1$ et rangeons les clés sous la forme $x_1<\cdots<x_n$.

Posons $x_{n+1}=U$, où $U=2^p$, et $d_i=x_{i+1}-x_i$. Tous les écarts sont au moins égaux à 1. Leur somme vaut $\sum_i d_i=U-x_1$.

Le minimum initial coûte $\Theta(p+1)$. Viennent ensuite $n$ appels à `successeur`, dont le dernier échoue. La majoration admise pour ce dernier est précisément celle qui permet d'utiliser $d_n$. Q29 donne donc :

$$T=O\left(p+1+n+\sum_{i=1}^n\log_2 d_i\right)$$

Pour une fonction concave, la moyenne des images est inférieure ou égale à l'image de la moyenne. Ici :

$$\frac{1}{n}\sum_{i=1}^n\log_2 d_i\le\log_2\left(\frac{U-x_1}{n}\right)$$

Le membre de droite ne dépasse pas $\log_2(U/n)$. D'autre part, $p=\log_2 n+\log_2(U/n)$, si bien que le premier parcours est absorbé dans $O(n(1+\log_2(U/n)))$.

**Cette borne est atteinte en ordre de grandeur dans le pire cas.** Pour $n=1$, le seul parcours vers le minimum coûte déjà $\Theta(p+1)$. Pour $n\ge2$, choisissons des clés régulièrement espacées, $0,s,\ldots,(n-1)s$. On prend pour $s$ la plus grande puissance de deux ne dépassant pas $U/n$. Ces clés sont bien dans l'univers.

Si un successeur est trouvé après $r$ remontées, les deux clés sont dans deux blocs adjacents de longueur $2^r$, donc distantes d'au plus $2^{r+1}-1$. Un écart $s$ impose donc au moins $\log_2 s$ remontées, en plus du travail fixe.

Or $\log_2 s=\lfloor\log_2(U/n)\rfloor$, et il y a $n-1$ appels réussis. On conclut :

$$\boxed{T_{\mathrm{pire}}(p,n)=\Theta\bigl(n(1+\log_2(2^p/n))\bigr)\qquad(n\ge1)}$$

> [!METHODE]
> L'analyse par les écarts distingue un parcours dense d'une suite de recherches isolées. Quand $n$ est de l'ordre de $U$, l'écart moyen est borné et le coût total est linéaire en $n$, même si certains appels sont plus longs que les autres.

### Q32
> [!INDICATION]
> Comparer séparément l'accès à une clé, la recherche ordonnée et l'espace occupé. Demander de quel paramètre dépend l'espace lorsque l'ensemble est presque vide.

#### Solution

L'accès direct à la feuille donne **l'appartenance en $\Theta(1)$**. Contrairement au vecteur trié, une insertion ou une suppression ne décale pas un suffixe : elle ne concerne que $p+1$ nœuds au plus. Contrairement à l'ABR non équilibré, l'arbre ne se déforme pas avec l'ordre des insertions.

Un tableau de présence ordinaire offrirait déjà l'appartenance, et même les mises à jour, en temps constant. Ce qu'apportent ici les **nœuds internes**, c'est la possibilité de sauter des blocs vides dans une recherche de minimum ou de successeur. Q31 montre aussi que la liste ordonnée d'un ensemble dense peut être énumérée en temps linéaire en son cardinal.

Le prix est un tableau de $2U$ cases, même s'il ne contient qu'une seule clé présente, et une borne d'univers à fixer à l'avance. Cette structure convient donc à **un univers borné de taille raisonnable, avec des tests d'appartenance fréquents et un besoin d'ordre**. Pour quelques clés dispersées dans un univers immense, un ABR en espace $\Theta(n)$ évite une allocation disproportionnée.

## Partie IV — Arbres de van Emde Boas

Pour un ordre $N>2$, posons $b=\sqrt N$. Une clé se décompose en $x=bh+\ell$ : le quotient $h$ choisit le bloc, le reste $\ell$ est la clé locale. À retenir avant de programmer : **le minimum global n'est dans aucun bloc** ; le résumé contient des **indices de blocs**, pas des clés locales. Les champs `mini` et `maxi` se lisent en temps constant.

### Q33
> [!INDICATION]
> Enlever le minimum avant de calculer les quotients et restes. Pour préciser la case 3, recommencer le même travail à l'ordre inférieur sur l'ensemble local.

#### Solution

À l'ordre 16, les blocs ont largeur 4. La racine mémorise les extrêmes 0 et 14. L'ensemble à répartir n'est donc pas l'ensemble initial tout entier, mais $\{2,3,5,7,13,14\}$.

| Case | Clés globales à répartir | Contenu local |
|---|---|---|
| 0 | 2, 3 | $\{2,3\}$ |
| 1 | 5, 7 | $\{1,3\}$ |
| 2 | aucune | $\varnothing$ |
| 3 | 13, 14 | $\{1,2\}$ |
| 4 | indices des blocs occupés | $\{0,1,3\}$ |

Précisons la case 3. Ce n'est pas une feuille : son ordre est 4. Ses extrêmes sont 1 et 2. Une fois 1 retiré, il faut répartir 2 avec des blocs de largeur 2. Le quotient est 1 et le reste 0. Le premier bloc est donc vide, le second représente $\{0\}$ et le résumé représente $\{1\}$. Ces trois enfants sont d'ordre 2, donc sans tableau d'enfants :

```ocaml
{ mini = 1; maxi = 2;
  table = [| { mini = -1; maxi = -1; table = [||] };
             { mini = 0; maxi = 0; table = [||] };
             { mini = 1; maxi = 1; table = [||] } |] }
```

> [!PIEGE]
> Le 0 du résumé de la racine ne vient pas du minimum global 0. Il est présent parce qu'après retrait du minimum, le bloc d'indice 0 contient encore les clés 2 et 3.

### Q34
> [!INDICATION]
> À quel paramètre $p$ correspond le tableau vide ? Pour les autres ordres, exprimer la largeur des blocs en fonction de $p-1$.

> [!INDICATION]
> Les sous-arbres vides ont les mêmes valeurs à la création, mais ils seront modifiés indépendamment. Choisir le constructeur de tableau en conséquence.

#### Solution

Pour $p=0$, on a $N=2$ : les champs à $-1$ et un tableau vide suffisent. Sinon, chaque enfant a pour ordre $2^{2^{p-1}}$, soit le paramètre $p-1$. Il faut autant de blocs que cet ordre, plus le résumé.

Pour calculer l'ordre en arithmétique entière, on part de $2$ et on élève au carré à chaque niveau, car $2^{2^r}=(2^{2^{r-1}})^2$ pour $r\ge1$.

```ocaml
type veb = { mutable mini : int; mutable maxi : int; table : veb array }

let rec creer_veb p =
  if p = 0 then { mini = -1; maxi = -1; table = [||] }
  else
    let rec ordre r =
      if r = 0 then 2
      else
        let b = ordre (r - 1) in
        b * b
    in
    let b = ordre (p - 1) in
    { mini = -1; maxi = -1;
      table = Array.init (b + 1) (fun _ -> creer_veb (p - 1)) }
```

> [!PIEGE]
> `Array.make (b + 1) (creer_veb (p - 1))` ne ferait qu'un seul appel à `creer_veb` et recopierait la référence obtenue. Insérer dans un bloc modifierait alors aussi les autres et le résumé. `Array.init` exécute ici une création distincte pour chaque indice.

### Q35
> [!INDICATION]
> Compter les prises de racine carrée nécessaires pour atteindre 2. Travailler sur l'exposant extérieur $s$ plutôt que directement sur $q$.

#### Solution

Partons de $q=2^{2^s}$. Pour $s>0$, sa racine carrée vaut $2^{2^{s-1}}$. Chaque application de la récurrence fait donc perdre exactement une unité à $s$.

Après $s$ étapes, l'ordre vaut 2. Si le surcoût par étape est borné par $A$, on a $C(q)\le C(2)+As$.

Or $s=\log_2\log_2 q$. Avec un coût initial borné :

$$\boxed{C(q)=O(1+\log_2\log_2 q)}$$

Le $1$ couvre l'ordre de base 2. Asymptotiquement, on écrit simplement $O(\log\log q)$. La récurrence avec **seulement** $O(1)$ de surcoût donne une majoration ; si chaque étape a réellement un coût borné inférieurement par une constante positive, on obtient aussi la minoration du même ordre.

### Q36
> [!INDICATION]
> Éliminer les réponses décidables par les deux extrêmes avant de calculer un indice. Pour les clés restantes, un seul quotient est possible.

#### Solution

Si l'arbre est vide, ou si $x$ est hors de l'intervalle des extrêmes, la réponse est fausse. Ce test accepte en entrée un entier quelconque et garantit qu'un indice de bloc ultérieur sera valide. Une égalité avec l'un des extrêmes donne la réponse vraie, ce qui est notamment indispensable pour le minimum non stocké dans les blocs.

À l'ordre 2, aucune clé supplémentaire n'existe. Sinon, le quotient choisit le seul bloc pertinent et c'est le **reste** qu'il faut y chercher.

```ocaml
let rec appartient_veb v x =
  if v.mini = -1 || x < v.mini || x > v.maxi then false
  else if x = v.mini || x = v.maxi then true
  else if Array.length v.table = 0 then false
  else
    let b = Array.length v.table - 1 in
    appartient_veb v.table.(x / b) (x mod b)
```

On ne recalcule pas $N$ : la longueur du tableau non vide fournit directement $b$ après retrait de la case du résumé. Un appel coûte $O(1)$ hors d'un éventuel appel d'ordre $b$. Par Q35, cela donne une majoration en $O(1+\log_2\log_2 N)$.

Cette profondeur est possible. Prenons un univers plein et définissons des clés par $z_2=0$ et $z_{b^2}=b+z_b$. À chaque ordre supérieur à 2, la clé est intérieure aux extrêmes et appartient au bloc 1, plein puisque le minimum retiré était dans le bloc 0. La recherche y recommence sur $z_b$ et va jusqu'à l'ordre 2. **Le pire temps est $\Theta(1+\log_2\log_2 N)$.**

### Q37
> [!INDICATION]
> Pour une requête ni trop petite ni trop grande, tester en temps constant si le bloc de $x$ contient une clé strictement supérieure à $x$.

> [!INDICATION]
> En cas de changement de bloc, la question récursive porte sur des indices de blocs. Une fois le bon indice obtenu, quelle information est déjà disponible sans descendre dans ce bloc ?

#### Solution

Traitons d'abord les cas tranchés par les champs de la racine. Un arbre vide ou un entier au moins égal au maximum n'a pas de successeur à fournir. Pour $x$ inférieur au minimum, la réponse est le minimum, même si $x$ est négatif. À l'ordre 2, s'il reste un cas après ces tests, l'ensemble est $\{0,1\}$ et $x=0$ : on renvoie le maximum.

Il reste le cas $N>2$ avec $x$ entre le minimum inclus et le maximum exclu. Le minimum global ne peut plus être le successeur. Écrivons $x=bh+\ell$ et regardons le maximum local du bloc $h$.

- S'il dépasse $\ell$, une réponse existe dans le bloc courant et précède toute réponse dans un bloc ultérieur. On calcule le successeur local puis on ajoute la base $bh$.
- Sinon, le bloc courant n'a plus rien à offrir. On cherche le successeur de **$h$** dans le résumé. Dans le premier bloc ultérieur occupé, le **minimum** est la réponse locale.

```ocaml
let rec successeur_veb v x =
  if v.mini = -1 || x >= v.maxi then -1
  else if x < v.mini then v.mini
  else if Array.length v.table = 0 then v.maxi
  else
    let b = Array.length v.table - 1 in
    let (h, l) = (x / b, x mod b) in
    let c = v.table.(h) in
    if l < c.maxi then
      b * h + successeur_veb c l
    else
      let j = successeur_veb v.table.(b) h in
      if j = -1 then -1 else b * j + v.table.(j).mini
```

Un bloc vide a `maxi = -1` : la condition `l < c.maxi` y est bien fausse. Le test du maximum local évite de lancer une recherche dans le bloc courant pour découvrir ensuite qu'il faut aussi interroger le résumé. **Une seule branche récursive est payée**, d'où $O(1+\log_2\log_2 N)$. Dans les univers pleins de Q36, les clés $z_N$ ont à chaque niveau un successeur dans leur bloc plein, jusqu'à l'ordre 2. Le pire coût est donc bien **$\Theta(1+\log_2\log_2 N)$**.

### Q38
> [!INDICATION]
> Distinguer un arbre vide d'un arbre contenant déjà un minimum. Si une nouvelle clé devient minimum, déterminer laquelle des deux valeurs doit maintenant apparaître dans les blocs.

> [!INDICATION]
> Quand le bloc visé passe de vide à non vide, il faut modifier aussi le résumé. Chercher pourquoi, dans ce cas précis, l'une des deux modifications est de coût constant.

#### Solution

Pour transformer un arbre vide en singleton, on écrit seulement ses extrêmes. Ses descendants doivent rester vides puisque l'unique clé est aussi le minimum. Une égalité avec un extrême ne demande aucun travail. À l'ordre 2, la mise à jour des deux extrêmes suffit dans tous les cas.

Dans le cas général, on distingue la valeur demandée `x` de la valeur `y` **à faire descendre**. Si `x` est inférieure à l'ancien minimum, elle prend sa place et `y` est l'ancien minimum ; sinon, `y` est `x`. On actualise le maximum puis on décompose `y` en indice et valeur locale.

```ocaml
let remplit_vide v x =
  v.mini <- x;
  v.maxi <- x

let rec insertion_veb v x =
  if v.mini = -1 then remplit_vide v x
  else if x = v.mini || x = v.maxi then ()
  else if Array.length v.table = 0 then begin
    if x < v.mini then v.mini <- x
    else if x > v.maxi then v.maxi <- x
  end
  else begin
    let y =
      if x < v.mini then begin
        let ancien = v.mini in
        v.mini <- x;
        ancien
      end else x
    in
    if y > v.maxi then v.maxi <- y;
    let b = Array.length v.table - 1 in
    let (h, l) = (y / b, y mod b) in
    let c = v.table.(h) in
    if c.mini = -1 then begin
      remplit_vide c l;
      insertion_veb v.table.(b) h
    end else
      insertion_veb c l
  end
```

**Justification du coût.** Si `c` était vide, il devient singleton en $O(1)$ ; l'unique appel récursif porte sur le résumé pour y ajouter `h`. Si `c` n'était pas vide, `h` appartient déjà au résumé et l'unique appel porte sur `c`. Une clé déjà présente à l'intérieur des blocs finit par être reconnue sans créer de doublon. La récurrence majorante de Q35 donne **$O(1+\log_2\log_2 N)$**, soit la complexité demandée.

> [!PIEGE]
> Lorsqu'on insère une valeur plus petite que l'unique clé d'un arbre, l'ancien minimum devient une clé ordinaire à stocker dans un bloc, même s'il est toujours le maximum. Mettre seulement les extrêmes de la racine à jour laisserait le résumé incorrect pour $N>2$.

### Q39
> [!INDICATION]
> Pour l'espace, compter tous les enfants alloués, pas seulement celui qui serait visité par une requête. Compter aussi les cases du tableau du parent.

> [!INDICATION]
> Pour résoudre la récurrence, commencer par compter les feuilles d'ordre 2. Chercher une quantité faisant apparaître le facteur $b+1$ quand on passe de $b$ à $b^2$.

#### Solution

À l'ordre 2, l'arbre occupe une place constante. Pour $N=b^2>2$, il y a $b$ blocs et un résumé. Ces $b+1$ arbres sont d'ordre $b$. Les champs du parent et ses $b+1$ cases coûtent $\Theta(b)$ en plus de ces sous-arbres. La récurrence est donc :

$$\boxed{M(N)=(\sqrt N+1)M(\sqrt N)+\Theta(\sqrt N)}$$

Pour la résoudre, notons $F(N)$ le nombre de feuilles dans l'arbre des allocations. On part de $F(2)=1$. À chaque séparation :

$$F(b^2)=(b+1)F(b)$$

La factorisation $b^2-1=(b+1)(b-1)$ donne aussitôt par induction **$F(N)=N-1$**. Cela fournit déjà une minoration linéaire de l'espace.

Vérifions que les nœuds internes et les tableaux ne conduisent pas à un coût supérieur. S'il y a $J$ nœuds internes et $F$ feuilles, l'arbre a $J+F-1$ arêtes. Chaque nœud interne a au moins deux enfants, donc ce nombre d'arêtes vaut au moins $2J$. Il en résulte $J\le F-1$.

Le nombre total de nœuds est ainsi $O(F)$. Surtout, **chaque case d'un tableau d'enfants représente exactement une arête** : la somme des longueurs des tableaux est elle aussi en $O(F)$. En ajoutant les champs et en-têtes de taille fixe par nœud :

$$\boxed{M(N)=\Theta(N)}$$

> [!METHODE]
> Temps et espace obéissent ici à des récurrences différentes : la requête choisit un enfant, mais la construction a alloué tous les enfants. La petite profondeur explique la vitesse des opérations, pas à elle seule la taille de la structure.

## Bilan

Trois réflexes permettent de retrouver l'essentiel du corrigé :

1. **Traduire une coupure de mot en coupure de chemin.** Une transition isolée décrit une rotation d'une lettre ; une coupure quelconque décrit l'ensemble des rotations. Le caractère fini de l'ensemble des états fournit alors la bonne preuve de régularité.
2. **Nommer l'invariant avant d'écrire la recherche.** Pour le vecteur, c'est l'intervalle des rangs possibles ; pour l'ABR, ce sont les inégalités strictes de part et d'autre du pivot ; pour l'arbre complet, c'est l'absence de clé après $x$ dans le bloc courant. Chacun de ces invariants explique à la fois un test et une condition d'arrêt.
3. **Compter le travail réellement effectué.** En Q31, il faut sommer les logarithmes des écarts plutôt que multiplier le nombre de clés par la hauteur. En Q37–Q38, il faut montrer pourquoi le bloc et le résumé ne déclenchent pas deux recherches coûteuses. En Q39, au contraire, aucun enfant alloué ne peut être oublié.

Pour retravailler les points délicats, on peut refaire Q17 en dessinant les trois sous-arbres à rattacher, Q27 avec une clé située en fin de bloc et Q38 en insérant un nouveau minimum dans un singleton. Ces petits cas mettent directement à l'épreuve les invariants.
