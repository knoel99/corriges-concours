# ENS MPI — Informatique fondamentale 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6297ec492b32d327b1af269adc5a3d6aa19b1032#diff-2da572388348173713fbbf3a6136206a8ec95d1799ceef6d03ad27e89b8611d2) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1a4eb3aef776919434afc02cb5e8f5650a2031f0#diff-2da572388348173713fbbf3a6136206a8ec95d1799ceef6d03ad27e89b8611d2) |

## Présentation du sujet

Comment décider si un facteur d'un mot appartient à un langage régulier sans relire ses lettres à chaque requête ? Le sujet **Forêts de factorisation**, commun à MP et MPI, construit d'abord une représentation algébrique des mots. Il étudie ensuite des arbres où un même produit peut représenter un nombre arbitraire de morceaux consécutifs.

L'épreuve du 18 avril 2025 dure quatre heures, sans calculatrice. Les 34 questions se répartissent en cinq parties.

| Partie | Questions | Travail demandé |
|---|---|---|
| I | Q1 à Q7 | Passer de l'exécution d'un automate à la composition de transformations. |
| II | Q8 à Q10 | Construire et contrôler des arbres sur des exemples. |
| III | Q11 à Q18 | Prouver une borne de hauteur par récurrence dans un groupe cyclique. |
| IV | Q19 à Q25 | Exploiter la multiplication des matrices élémentaires et trouver un paramètre de récurrence. |
| V | Q26 à Q34 | Comparer deux algorithmes de recherche infixe, prouver leur correction et borner leur coût. |

**Organisation possible.** Consacrer 45 minutes aux parties I et II, puis 50 minutes à la partie III, 60 à la partie IV et 70 à la partie V. Il reste 15 minutes pour relire les preuves et les indices. Après les deux premières parties, les trois autres sont indépendantes. Les questions Q19 à Q21 et Q26 à Q29 restent accessibles si l'une des récurrences résiste. Les passages les plus délicats sont l'assemblage de Q17, le choix de la grandeur à faire décroître en Q25 et la justification de la ligne 18 en Q31.

Dans tout le corrigé, $w[i..j]$ contient les deux lettres d'extrémité et la première lettre porte l'indice 1. Les programmes sont en Python.

## Partie I — Semi-groupes

**Rappel de cours.** Dans un semi-groupe, l'associativité autorise à déplacer les parenthèses d'un produit en conservant l'ordre des facteurs. Un neutre agit sur tous les éléments des deux côtés. L'idempotence d'un élément $e$ se vérifie sur le seul produit $e^2$.

La loi de $T(X)$, que le sujet note par un point-virgule épais, est écrite ici $\#$. Ainsi $u\mathbin{\#}v=v\circ u$. On applique d'abord $u$, puis $v$. Ce choix permettra de lire les mots de gauche à droite.

### Q1

> [!INDICATION]
> Supposer que deux éléments vérifient la définition, puis les faire intervenir dans un même produit.

#### Solution

Soient $e$ et $e'$ deux éléments neutres. Par neutralité à gauche de $e$, le produit $ee'$ vaut $e'$.

Par neutralité à droite de $e'$, le même produit vaut $e$. Ainsi **le neutre est unique** lorsqu'il existe.

### Q2

> [!INDICATION]
> Calculer l'effet de deux applications successives de la fonction constante. Pour la neutralité, utiliser Q1 ou tester le point $b$.

#### Solution

Soit $u$ une application de $X$ dans lui-même. Les deux produits $\mathrm{id}\mathbin{\#}u$ et $u\mathbin{\#}\mathrm{id}$ valent $u$. **L'identité est neutre.**

La constante $g$ envoie tout point sur $a$ et fixe $a$. Ainsi $g\circ g=g$, donc $g$ est **idempotent**. Comme $g(b)=a$, elle diffère de l'identité et **n'est pas neutre** par Q1.

On peut aussi constater directement l'échec d'une égalité exigée du neutre. Composons $g$ avec l'identité. Leur produit prend la valeur $a$ en $b$, alors que l'identité y prend la valeur $b$.

### Q3

> [!INDICATION]
> Trois cases résultent de Q2. Pour la quatrième, suivre les deux points de $X$ sous deux échanges successifs.

#### Solution

La permutation $f$ échange les deux points, donc $f\circ f=\mathrm{id}$. Avec le facteur de gauche en ligne, on obtient la table suivante.

| $\#$ | $\mathrm{id}$ | $f$ |
|---|---|---|
| $\mathrm{id}$ | $\mathrm{id}$ | $f$ |
| $f$ | $f$ | $\mathrm{id}$ |

Les quatre produits appartiennent à $\mathbb B$ et l'associativité est héritée de $T(X)$. **$(\mathbb B,\#)$ est un semi-groupe.**

En écrivant 0 à la place de l'identité et 1 à la place de l'échange, on lit la table du OU exclusif. Le bit de sortie indique si la transformation résultante échange les deux points.

> [!METHODE]
> Pour une loi restreinte à un sous-ensemble, vérifier la stabilité avant d'invoquer l'associativité de la loi ambiante. Une table dont toutes les entrées restent dans le sous-ensemble prouve cette stabilité.

### Q4

> [!INDICATION]
> Comparer ce que deviennent le nombre de $a$ et la valeur calculée lorsque l'on ajoute une lettre à droite.

> [!INDICATION]
> Formuler une propriété de récurrence qui couvre simultanément les deux valeurs possibles du bit.

#### Solution

Notons $N_a(w)$ le nombre d'occurrences de $a$ dans $w$. Montrons par récurrence sur la longueur que

$$
\Psi_a(w)=N_a(w)\bmod 2.
$$

Pour $\varepsilon$, les deux membres valent zéro. Ajouter un $b$ les conserve. Ajouter un $a$ augmente le compteur d'une unité et applique $\oplus\,1$ à la valeur du morphisme, ce qui change la parité dans les deux membres. La formule vaut donc pour toute longueur. **La valeur est nulle exactement pour un nombre pair de $a$.**

> [!PIEGE]
> Dans l'exemple 6, la phrase sous l'arbre de $ab$ contient une coquille. Le mot $ab$ contient exactement un $a$, donc $\Psi_a(ab)=1$, comme l'indique le dessin.

### Q5

> [!INDICATION]
> Les objets à comparer sont des fonctions sur les états. Les évaluer en un état $q$ quelconque.

> [!INDICATION]
> Introduire l'état atteint juste après la lecture du premier des deux mots. Vérifier ensuite l'ordre de la loi $\#$.

#### Solution

Pour tout état $q$, l'identité (1) donne

$$
\psi(uv)(q)=\delta^*(\delta^*(q,u),v).
$$

Le membre de droite est $\psi(v)(\psi(u)(q))$. Par définition de $\#$, c'est l'image de $q$ par $\psi(u)\mathbin{\#}\psi(v)$. Les deux applications coïncident sur $Q$ tout entier, d'où

$$
\boxed{\psi(uv)=\psi(u)\mathbin{\#}\psi(v)}.
$$

C'est la propriété de morphisme.

Le mot vide agit par ailleurs comme l'identité sur chaque état. L'égalité précédente tient aussi si l'un des deux mots est vide.

> [!PIEGE]
> Évaluer les transformations seulement en $q_0$ ne prouverait pas leur égalité. L'égalité est exigée en chaque état de $Q$, même inaccessible depuis l'état initial.

### Q6

> [!INDICATION]
> Déplier successivement l'appartenance à une image réciproque puis la définition de $F'$.

#### Solution

**Rappel de cours.** Soient $u$ une application et $D$ une partie de son ensemble d'arrivée. Appartenir à $u^{-1}(D)$ signifie avoir son image dans $D$. Cette notation a un sens même si $u$ n'est pas bijective.

Soit $w\in\psi^{-1}(F')$. Alors $\psi(w)$ appartient à $F'$, donc $\psi(w)(q_0)$ est final.

C'est précisément l'état atteint en lisant $w$ depuis $q_0$. L'automate accepte $w$, d'où

$$
\boxed{\psi^{-1}(F')\subseteq L}.
$$

### Q7

> [!INDICATION]
> Partir cette fois d'un mot accepté. Traduire le critère d'acceptation en une propriété de la transformation associée au mot.

#### Solution

Pour $w\in L$, l'état $\delta^*(q_0,w)$ appartient à $F$. Ainsi $\psi(w)$ envoie $q_0$ dans $F$.

Cette fonction appartient donc à $F'$. On a donc $L\subseteq\psi^{-1}(F')$. Avec Q6,

$$
\boxed{L=\psi^{-1}(F')}.
$$

L'ensemble des états est fini. Il n'existe que $|Q|^{|Q|}$ applications de $Q$ dans lui-même. On a donc bien construit un semi-groupe fini qui reconnaît $L$, ce qui justifie un des sens du lemme 1.

> [!METHODE]
> Garder en vue les types des objets. Un élément de $L$ est un mot, un élément de $F'$ est une fonction et un élément de $F$ est un état.

## Partie II — Forêts de factorisation

**Rappel de cours.** Les feuilles, lues de gauche à droite, doivent épeler le mot. Un nœud interne représente la concaténation des mots de ses enfants, dans cet ordre. Deux enfants sont toujours permis. À partir de trois, il faut que toutes les images soient égales et que leur valeur commune soit idempotente.

On écrit le mot et sa valeur de part et d'autre d'une barre oblique. Une double barre horizontale indique l'application de la règle d'idempotence.

### Q8

> [!INDICATION]
> Changer d'abord le nombre d'enfants de la racine de l'exemple 6, puis poursuivre les découpages jusqu'aux lettres.

#### Solution

On sépare les deux $b$ des deux $a$. On utilise uniquement des nœuds internes binaires.

```text
          bbaa/0
         /      \
      bb/0      aa/0
      /  \      /  \
    b/0  b/0  a/1  a/1
```

Les deux blocs ont chacun un nombre pair de $a$. **La racine a deux enfants**, alors que celle de l'exemple 6 en a trois.

La plus longue descente de la racine à une feuille emprunte deux arêtes. Cet arbre et celui de l'exemple ont la même hauteur malgré leurs découpages différents.

### Q9

> [!INDICATION]
> La difficulté ne porte que sur les nœuds ayant au moins trois enfants. Chercher un parenthésage du produit des trois lettres.

#### Solution

On isole le dernier $a$.

```text
        aaa/1
        /   \
     aa/0   a/1
     /  \
   a/1  a/1
```

**Les deux nœuds internes sont binaires.** Les deux feuilles sœurs sous $aa$ peuvent donc avoir pour image 1, bien que cette valeur ne soit pas idempotente.

Les valeurs se lisent de bas en haut. Les deux premières lettres donnent $1\oplus 1$, soit 0, puis la dernière change cette valeur en 1.

> [!PIEGE]
> Les trois feuilles ont la même image. Cela ne suffit pas pour les placer directement sous une unique racine, car le carré de 1 pour $\oplus$ vaut 0.

### Q10

> [!INDICATION]
> Chercher les éléments idempotents du OU exclusif.

> [!INDICATION]
> Découper ensuite le mot en au moins trois blocs non vides ayant chacun une image convenable.

#### Solution

Chaque bloc $aa$ a pour image $1\oplus 1$, soit 0. Comme $0\oplus 0=0$, on peut réunir les trois blocs en une fois.

```text
             aaaaaa/0
       +========+========+
     aa/0     aa/0     aa/0
     /  \     /  \     /  \
   a/1  a/1 a/1  a/1 a/1  a/1
```

**La racine applique la règle de l'idempotence** et les trois nœuds inférieurs appliquent la règle binaire. La hauteur vaut 2.

> [!METHODE]
> Contrôler séparément l'étiquette de chaque parent et la légalité du nombre de ses enfants. Pour un nœud à plusieurs enfants, une image totale idempotente ne garantit pas à elle seule la règle 3.

## Partie III — Cas des groupes

Dans cette partie, les images sont des sommes modulo $k$. On cherche à borner la hauteur même lorsque le mot possède un très grand nombre de préfixes.

**Rappel de cours.** Une récurrence peut porter sur toute quantité entière naturelle associée à l'objet. Ici, $P(w)$ rassemble les valeurs des préfixes non vides de longueur strictement inférieure à celle de $w$. Dans $H(p)$, on exige un arbre de hauteur au plus $3p$ pour **tous** les mots ayant au plus $p$ valeurs distinctes dans cet ensemble.

### Q11

> [!INDICATION]
> Repérer d'abord la dernière position que l'un des préfixes autorisés peut atteindre.

#### Solution

Les préfixes stricts non vides de $b^{10}a$ sont les dix mots $b^j$ pour $j$ de 1 à 10. Aucun ne contient de $a$. Par Q4, tous ont la même image, donc

$$
\boxed{P(b^{10}a)=\{0\}}.
$$

> [!PIEGE]
> La dernière lettre du mot change sa parité. Inclure le mot entier introduirait donc une valeur supplémentaire. Par ailleurs, une valeur répétée ne compte qu'une fois dans un ensemble.

### Q12

> [!INDICATION]
> Exprimer d'abord l'image du mot complet. Quelle opération du groupe permet de retirer la contribution du premier morceau ?

#### Solution

Dans $\mathbb Z/k\mathbb Z$, la propriété de morphisme s'écrit $\varphi(xy)=\varphi(x)+\varphi(y)$. En ajoutant l'opposé de $\varphi(x)$ et en utilisant la commutativité, on trouve

$$
\boxed{\varphi(y)=\varphi(xy)-\varphi(x)}.
$$

Par exemple, modulo 5, si l'image du mot entier est 1 et celle du premier morceau 4, la différence se représente par 2. On retrouve bien 1 en ajoutant 4 à 2 modulo 5.

### Q13

> [!INDICATION]
> Chercher la plus petite longueur à partir de laquelle l'ensemble des préfixes stricts non vides contient forcément un élément.

#### Solution

Si $P(w)$ est vide, $w$ ne peut avoir deux lettres ou plus, car sa première lettre serait un préfixe strict non vide. Ainsi $w$ est une lettre. Son arbre réduit à une feuille a hauteur zéro, ce qui établit **$H(0)$**.

> [!PIEGE]
> L'ensemble vide a pour cardinal zéro. L'ensemble réduit à la valeur 0 a pour cardinal un. Le mot de Q11 illustre le second cas.

### Q14

> [!INDICATION]
> Écrire le préfixe qui s'arrête à la deuxième coupure en fonction de celui qui s'arrête à la première, puis appliquer Q12.

#### Solution

Posons $U_j=w[1..j]$. Les indices $j_1,\ldots,j_\ell$ sont ceux des **préfixes stricts non vides** d'image $t$, dans l'ordre croissant. Pour chaque paire de coupures consécutives, on a $U_{j_{i+1}}=U_{j_i}v_i$. Par Q12, l'image de $v_i$ est la différence $t-t$, d'où

$$
\boxed{\varphi(v_i)=0}.
$$

Voici un exemple qui servira aussi aux questions suivantes. Pour $\Psi_a$ et le mot $w=baaaaaab$, les sept valeurs des préfixes stricts sont les suivantes.

| Longueur | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Valeur | 0 | 1 | 0 | 1 | 0 | 1 | 0 |

Avec $t=0$, on coupe après les positions 1, 3, 5 et 7. Le découpage est $b\mid aa\mid aa\mid aa\mid b$. Chacun des trois blocs intérieurs ramène la valeur à 0.

> [!METHODE]
> Même si la valeur du mot entier est aussi $t$, on s'arrête à la dernière occurrence dans la liste des préfixes stricts. Le suffixe $y$ contient ainsi au moins une lettre.

### Q15

> [!INDICATION]
> Comparer les longueurs des préfixes stricts de $x$ à l'indice de la première coupure. Quelle valeur manque nécessairement ?

#### Solution

Tout préfixe strict non vide de $x$ est un $U_j$ de longueur strictement inférieure à $j_1$. Par minimalité de $j_1$, son image est différente de $t$. Ainsi

$$
P(x)\subseteq P(w)\setminus\{t\}.
$$

Comme $t$ appartient à l'ensemble fini $P(w)$, on obtient **$|P(x)|<|P(w)|$**.

Dans l'exemple de Q14, $x$ est réduit au premier $b$. Son ensemble de valeurs de préfixes stricts est donc vide, ce qui illustre qu'on peut perdre plus d'une valeur.

### Q16

> [!INDICATION]
> Un préfixe de $v_i$ commence au milieu du mot. Lui adjoindre à gauche la partie manquante pour obtenir un préfixe de $w$.

> [!INDICATION]
> Chercher l'application qui relie les deux valeurs ainsi obtenues. Montrer qu'elle préserve le cardinal et préciser une valeur absente à l'arrivée.

#### Solution

Soit $z$ un préfixe strict non vide de $v_i$. Le mot $U_{j_i}z$ est un préfixe de $w$. Sa longueur est strictement comprise entre $j_i$ et $j_{i+1}$.

Son image est $t+\varphi(z)$ et ne peut être $t$, car les deux indices sont consécutifs dans la liste. Par conséquent,

$$
t+P(v_i)\subseteq P(w)\setminus\{t\}.
$$

La translation par $t$ est bijective, d'inverse la translation par $-t$. L'ensemble de gauche a donc le cardinal de $P(v_i)$, d'où

$$
\boxed{|P(v_i)|<|P(w)|}.
$$

L'argument pour $y$ est identique. Si $z$ en est un préfixe strict non vide, alors $U_{j_\ell}z$ est encore un préfixe strict de $w$ et il finit après la dernière coupure. Son image diffère de $t$. La même translation donne $|P(y)|<|P(w)|$.

> [!PIEGE]
> On ne peut pas en général inclure directement $P(v_i)$ dans $P(w)$. Prenons $\varphi(a)=1$ et $\varphi(b)=2$ modulo 3. Pour $w=abab$, les trois valeurs de préfixes stricts sont 1, 0 et 1.
>
> Entre les deux retours à 1, le bloc $ba$ a un unique préfixe strict non vide, $b$. Son image 2 est absente de $P(w)$. La translation par 1 la transforme en 0.

### Q17

> [!INDICATION]
> Appliquer l'hypothèse de récurrence à chaque morceau en vérifiant les cardinaux. Combien de niveaux reste-t-il pour les réunir ?

> [!INDICATION]
> Distinguer les cas selon le nombre de blocs entre $x$ et $y$. Examiner à part celui où aucune paire de coupures n'existe.

#### Solution

Fixons un entier $p$ de 1 à $k$ et supposons $H(p-1)$. Prenons $w$ tel que $|P(w)|\le p$.

Si $|P(w)|<p$, l'hypothèse suffit. Sinon on choisit $t\in P(w)$ et on effectue la décomposition

$$
w=xv_1\cdots v_{\ell-1}y.
$$

Les coupures sont distinctes et intérieures au mot, donc tous les morceaux sont non vides. Par Q15, Q16 et le résultat admis pour $y$, chaque morceau a au plus $p-1$ valeurs de préfixes stricts. Par $H(p-1)$, il admet un arbre de hauteur au plus $d=3(p-1)$.

- Si $\ell=1$, on réunit $x$ et $y$ sous une racine binaire. La hauteur est au plus $d+1$.
- Sinon, posons $m=\ell-1$. Pour $m=1$, on garde l'arbre de $v_1$. Pour $m=2$, on réunit les deux arbres sous une racine binaire. Pour $m\ge 3$, on les réunit sous une seule racine par Q14, car toutes leurs images valent l'idempotent 0.

Dans le second cas, l'arbre de $v_1\cdots v_m$ a hauteur au plus $d+1$. On lui adjoint $x$ à gauche, puis $y$ à droite, par deux nœuds binaires successifs.

La hauteur est au plus $d+3$, soit $3p$. **On a prouvé $H(p)$.**

Sur l'exemple de Q14, les trois sous-arbres de $aa$ ont hauteur 1. La règle d'idempotence les réunit à la hauteur 2, comme en Q10. En ajoutant les deux $b$ par les raccords indiqués, on obtient la hauteur 4 pour un mot où $p=2$. La borne de 6 est donc respectée sans que l'arbre ait besoin d'être optimal.

> [!METHODE]
> Le coût en hauteur d'un raccord est indépendant du nombre de ses enfants. On prend le maximum de leurs hauteurs, puis on ajoute un. Avec un seul arbre à raccorder, on le garde tel quel, car aucun nœud à un enfant n'est autorisé.

### Q18

> [!INDICATION]
> Quelle majoration de la taille de $P(w)$ vaut pour tous les mots dès que le groupe est fixé ?

#### Solution

La récurrence des Q13 à Q17 donne $H(k)$. Or $P(w)$ est inclus dans $S$, de cardinal $k$. Il existe donc pour tout $w$ non vide un arbre $T_w$ vérifiant

$$
\boxed{h(T_w)\le 3|S|}.
$$

La partie III établit la borne de hauteur pour ces groupes. La partie V utilisera aussi la garantie de construction de l'arbre en temps linéaire donnée par le théorème 1.

## Partie IV — Semi-groupe de Brandt

Les éléments non nuls de $\mathcal B_n$ sont des matrices qui possèdent un unique coefficient non nul, égal à 1. Leur produit peut donner la matrice nulle.

**Rappel de cours.** Pour retenir la formule (2), représenter $M_{i,j}$ par une flèche allant de $i$ à $j$. Deux flèches se suivent si l'arrivée de la première est le départ de la seconde. Dans ce cas le produit conserve les extrémités du trajet. Sinon il est nul, et tout produit plus long qui le contient reste nul. Cette description s'étend à une suite de matrices par associativité.

### Q19

> [!INDICATION]
> Reprendre la règle de multiplication avec deux facteurs identiques. Examiner aussi l'élément qui ne s'écrit pas sous la forme $M_{i,j}$.

#### Solution

La matrice nulle est absorbante, donc idempotente. Par (2), le carré de $M_{i,j}$ vaut $M_{i,i}$ si $i=j$. Sinon il vaut $0_n$ et diffère de la matrice initiale.

**Les idempotents de $\mathcal B_n$ sont exactement $0_n$ et les $M_{i,i}$.**

> [!PIEGE]
> Une matrice dont le carré est nul n'est idempotente que si elle est elle-même nulle. Il faut comparer le carré à la matrice initiale.

### Q20

> [!INDICATION]
> Qu'arrive-t-il si deux lettres consécutives sont identiques ?

> [!INDICATION]
> Pour les mots restants, regarder ce que les indices de la matrice cible indiquent sur la première et la dernière lettre.

#### Solution

Le mot $ab$ a pour image $M_{1,2}M_{2,1}$, soit $M_{1,1}$. Cette matrice est idempotente par Q19, donc tout mot de $(ab)^+$ a cette même image.

Réciproquement, un mot d'image $M_{1,1}$ ne contient ni $aa$ ni $bb$, car leurs images sont nulles et la matrice nulle est absorbante. Il est donc alterné. Un produit non nul conserve la ligne du premier facteur et la colonne du dernier, par application répétée de (2). La ligne 1 impose une première lettre $a$ et la colonne 1 une dernière lettre $b$. Le mot est donc une répétition non vide de $ab$. Ainsi

$$
\boxed{\varphi^{-1}(\{M_{1,1}\})=(ab)^+}.
$$

On peut résumer le calcul pour les mots alternés dans ce tableau. Les lignes donnent la première lettre, les colonnes la dernière.

| Début et fin | $a$ | $b$ |
|---|---|---|
| $a$ | $M_{1,2}$ | $M_{1,1}$ |
| $b$ | $M_{2,2}$ | $M_{2,1}$ |

Par exemple, $ba$ est bien alterné, mais il suit le trajet qui part de 2 et revient en 2. Ce mot ne convient donc pas.

### Q21

> [!INDICATION]
> Revenir à l'arbre construit en Q10. Quel rôle la valeur commune des blocs y joue-t-elle ?

#### Solution

Écrivons $w=(ab)^m$ avec $m\ge 1$. Chaque bloc $ab$ a un arbre binaire de hauteur 1. Pour un seul bloc, on le conserve. Pour deux, on ajoute une racine binaire. Pour au moins trois blocs, on les place tous sous une même racine, car ils ont la même image idempotente $M_{1,1}$. **La hauteur est au plus 2** dans tous les cas.

> [!METHODE]
> Pour prouver une borne uniforme sur les puissances d'un mot, isoler l'arbre d'une copie et examiner son image. Si cette image est idempotente, un seul niveau supplémentaire suffit pour toutes les puissances d'exposant au moins deux.

### Q22

> [!INDICATION]
> Fixer les matrices aux deux extrémités du produit. Quels indices d'un produit non nul ne peuvent plus changer, quelle que soit la matrice du milieu ?

> [!INDICATION]
> Répéter la lecture des indices pour le produit pris en sens inverse.

#### Solution

Si $A$ ou $B$ est nul, posons $M_{A,B}=0_n$. Alors les deux produits demandés sont nuls. Sinon écrivons $A=M_{i,j}$ et $B=M_{k,\ell}$. Posons

$$
\boxed{M_{A,B}=M_{i,\ell}}.
$$

Par (2), $AB$ vaut cette matrice si $j=k$ et vaut zéro sinon. Pour $x=0_n$, le produit $AxB$ est nul.

Si $x=M_{p,q}$, un produit non nul exige à la fois $j=p$ et $q=k$. Ces deux conditions réunies donnent précisément $M_{i,\ell}$. Les deux produits appartiennent bien à $\{0_n,M_{A,B}\}$.

Enfin, si $BA\ne 0_n$, alors $A$ et $B$ sont non nuls et (2) impose $\ell=i$. La matrice choisie est alors $M_{i,i}$, **idempotente** par Q19.

Dans $\mathcal B_3$, prenons $A=M_{1,2}$ et $B=M_{3,1}$. Le produit $AB$ est nul. On peut pourtant intercaler $M_{2,3}$ et obtenir $M_{1,1}$.

Le produit $BA$ vaut $M_{3,2}$, ce qui est compatible avec l'idempotence de la matrice choisie.

> [!PIEGE]
> Choisir systématiquement $AB$ pour matrice $M_{A,B}$ ferait échouer l'exemple précédent. Un élément intermédiaire peut rendre le produit non nul.

### Q23

> [!INDICATION]
> Repérer le morceau $bu_i a$ entre deux occurrences consécutives de $ab$ dans la décomposition (3). Pourquoi son image ne peut-elle pas être nulle ?

> [!INDICATION]
> Choisir l'ordre des deux matrices de Q22 pour que le produit inverse corresponde à un facteur déjà présent dans $w$.

#### Solution

Tout facteur non vide de $w$ a une image non nulle, car un facteur d'image nulle annulerait le produit entier. En particulier, $\varphi(ab)\ne 0_n$. Il existe donc des indices $r,s,t$ tels que $\varphi(a)=M_{r,s}$ et $\varphi(b)=M_{s,t}$.

Appliquons Q22 avec $A=\varphi(b)$ et $B=\varphi(a)$. Chacun des $k$ facteurs $bu_i a$ va de la seconde lettre d'une occurrence choisie de $ab$ à la première de la suivante.

Son image est $AB$ si $u_i$ est vide, et $A\varphi(u_i)B$ sinon. Comme elle est non nulle, Q22 donne

$$
\boxed{\varphi(bu_i a)=M_{s,s}}.
$$

Cette valeur est idempotente et indépendante de $u_i$. Le raisonnement vaut aussi si $a=b$.

> [!PIEGE]
> Le domaine du morphisme est $\Sigma^+$. Si $u_i$ est vide, le facteur se lit directement $ba$. Écrire une valeur pour $\varphi(\varepsilon)$ introduirait une hypothèse supplémentaire.

### Q24

> [!INDICATION]
> Déplacer les coupures pour faire apparaître les facteurs étudiés en Q23. Quelles lettres restent aux deux extrémités ?

> [!INDICATION]
> Construire les arbres des blocs intérieurs, puis celui de leur concaténation. Compter les étages à chaque raccord.

#### Solution

Notons $(U,V)$ l'arbre de racine binaire dont les sous-arbres sont $U$ et $V$. Une lettre désigne aussi la feuille correspondante. Dans cette question $k$ est strictement positif et les $u_i$ sont non vides. Regroupons le mot sous la forme

$$
w=a\,(bu_1a)\cdots(bu_ka)\,(bu_{k+1}).
$$

Pour chacun des $k$ blocs intérieurs, prenons $D_i=((b,A_i),a)$, de hauteur $h_i+2$. Le dernier morceau a pour arbre $E=(b,A_{k+1})$, de hauteur $h_{k+1}+1$.

Posons $H=\max(h_1,\ldots,h_{k+1})$. Si $k=1$, prenons $D=D_1$. Si $k=2$, prenons $D=(D_1,D_2)$.

Si $k\ge 3$, réunissons dans l'ordre les $D_i$ sous une même racine, ce qui est permis par Q23. Dans tous les cas $D$ a hauteur au plus $H+3$.

**L'arbre $(a,(D,E))$ convient.** À chaque nœud interne, on inscrit la concaténation des mots de ses enfants. La lecture des feuilles redonne $w$ et les deux derniers raccords sont binaires. Sa hauteur vérifie

$$
\boxed{h(T_w)\le 5+H}.
$$

Pour voir d'où viennent les cinq étages, suivons une branche qui part d'un des arbres $A_i$ du milieu.

| Étape | Majoration de la hauteur |
|---|---|
| Arbre de $u_i$ | $H$ |
| Ajout du $b$ puis du $a$ | $H+2$ |
| Réunion des blocs du milieu | $H+3$ |
| Ajout du dernier bloc $bu_{k+1}$ | $H+4$ |
| Ajout du premier $a$ | $H+5$ |

Le dernier bloc est construit séparément. Sa hauteur est au plus $H+1$, donc il ne fait pas dépasser les bornes des deux dernières lignes.

> [!METHODE]
> Pour contrôler le découpage, effacer mentalement les parenthèses. À chaque frontière entre deux blocs consécutifs du milieu, on retrouve la fin $a$ du premier et le début $b$ du suivant. C'est l'occurrence de $ab$ qui avait servi à couper.

### Q25

> [!INDICATION]
> La diminution stricte de la longueur assure la terminaison. Pour borner la profondeur indépendamment de la longueur initiale, chercher une autre quantité, bornée dès que l'alphabet est fixé.

> [!INDICATION]
> Observer ce qui disparaît simultanément de tous les morceaux $u_i$ lors d'une étape. Distinguer un facteur du nombre de ses occurrences.

#### Solution

Soit $D(z)$ l'ensemble des facteurs distincts de longueur deux de $z$. Posons $d(z)=|D(z)|$. Montrons par récurrence forte sur $d(w)$ que tout mot non vide d'image non nulle admet un arbre de hauteur au plus $5d(w)$.

Si $d(w)=0$, le mot est une lettre et la hauteur zéro convient. Sinon, prenons pour $ab$ les deux premières lettres de $w$. Après cette première occurrence, retenons à chaque fois la première occurrence de $ab$ dans le suffixe restant, puis reprenons après elle.

On obtient (3), y compris si $a=b$. Aucun des $u_i$ ne contient $ab$ et chacun est facteur de $w$ s'il est non vide. Donc

$$
D(u_i)\subseteq D(w)\setminus\{ab\}.
$$

Tout $u_i$ non vide a une image non nulle et vérifie $d(u_i)\le d(w)-1$. La récurrence donne un arbre de hauteur au plus $5(d(w)-1)$ pour chacun. Pour les $u_i$ vides, la hauteur conventionnelle zéro vérifie aussi cette borne.

Par Q24 et son extension admise, y compris pour $k=0$, l'assemblage ajoute au plus cinq niveaux. La hauteur obtenue est donc au plus $5+5(d(w)-1)$, soit $5d(w)$.

Enfin $D(w)\subseteq\Sigma^2$. On peut donc choisir, indépendamment de $n$, de $\varphi$ et de $w$,

$$
\boxed{C=5|\Sigma|^2}.
$$

**Exemple avec chevauchement.** Dans $aaaaa$, le facteur initial est $aa$. On retient les positions 1 à 2, puis 3 à 4. Il reste un premier morceau vide et un dernier morceau $a$. Les occurrences qui se chevauchent n'empêchent donc pas de faire disparaître $aa$ dans chacun des morceaux récursifs.

> [!PIEGE]
> Sur un alphabet à une lettre, le nombre d'occurrences de $aa$ peut être arbitrairement grand. Le nombre de facteurs distincts de longueur deux vaut au plus un. C'est cette distinction qui donne une borne indépendante de la longueur. Une borne contenant la taille $n$ des matrices ne répondrait pas à la dépendance demandée.

## Partie V — Recherche infixe

On dispose de plusieurs requêtes sur le même mot. Les Q26 et Q27 calculent une table avant la première requête. À partir de Q28, l'arbre de factorisation remplace cette table.

**Rappel de cours.** Dans un automate déterministe complet, chaque couple formé d'un état et d'une lettre détermine un unique état suivant. Pour prolonger d'une lettre une lecture déjà effectuée, connaître l'état atteint suffit. On suppose ici l'accès à la transition en temps constant.

### Q26

> [!INDICATION]
> Repérer l'objet défini juste au-dessus de Q26. Pour un état de départ et un indice gauche fixés, comparer deux facteurs dont les indices droits sont consécutifs.

> [!INDICATION]
> Écrire un invariant décrivant l'état courant juste après la lecture de la lettre d'indice $j$.

#### Solution

On lit « calculer $T_w$ » à la Q26, puisque $w$ est donné et que le tableau vient d'être défini. Posons $m=|w|$. Les états sont numérotés de 0 à $|Q|-1$. Les indices du tableau commencent à 1 pour les positions du mot, avec accès à la lettre de rang $j$ par `w[j - 1]` en Python.

```python
def table_transitions(w, nb_etats, delta):
    m = len(w)
    if m == 0:
        return []
    table = [[[None] * (m + 1) for i in range(m + 1)]
             for q in range(nb_etats)]
    for q in range(nb_etats):
        for i in range(1, m + 1):
            etat = q
            for j in range(i, m + 1):
                etat = delta(etat, w[j - 1])
                table[q][i][j] = etat
    return table
```

Pour chaque couple $(q,i)$, la lecture commence dans l'état $q$ avant d'avoir lu la moindre lettre. À chaque tour, on lit la lettre suivante. Par définition récursive de $\delta^*$, après le tour d'indice $j$ on a

$$
\mathrm{etat}=\delta^*(q,w[i..j]).
$$

Chaque case utile reçoit donc la bonne valeur. Il y a $m(m+1)/2$ transitions par état, chacune à coût constant. Allocation comprise, **le temps et l'espace sont en $O(|Q|\,m^2)$** pour un mot non vide. Pour le mot vide, il n'y a aucune case à calculer.

Dans l'exemple 11, suivons la parité du nombre de $a$ à partir de la position 2 de $aababb$. Avant la première transition, on a compté zéro occurrence.

| Dernière position lue | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| Lettre | $a$ | $b$ | $a$ | $b$ | $b$ |
| Parité après lecture | impaire | impaire | paire | paire | paire |

Chaque colonne demande une seule transition. La ligne de calcul est réinitialisée dès que la position de départ change.

> [!PIEGE]
> Reprendre la lecture depuis $i$ à chaque valeur de $j$ introduirait un coût proportionnel à la longueur du facteur. Même la copie d'une tranche Python peut entraîner ce surcoût. Ici, on lit seulement la nouvelle lettre.

### Q27

> [!INDICATION]
> Une fois la table construite, choisir la bonne valeur du premier indice. Quel test effectue un automate lorsqu'il vient de lire la dernière lettre ?

#### Solution

On code l'ensemble des états finaux par un tableau de booléens `final` et on note `depart` l'état $q_0$.

```python
def recherche_table(w, intervalles, nb_etats, depart, delta, final):
    table = table_transitions(w, nb_etats, delta)
    reponses = []
    for i, j in intervalles:
        arrivee = table[depart][i][j]
        reponses.append("OUI" if final[arrivee] else "NON")
    return reponses
```

D'après Q26, `arrivee` est l'état atteint depuis $q_0$ après lecture du facteur demandé. Il est final exactement lorsque ce facteur appartient à $L$. La boucle fournit donc les réponses dans l'ordre, répétitions comprises. Pour $n=|I|$, les $n$ lectures et tests coûtent $O(n)$ au total, ajouts en fin de liste compris. Le temps total vérifie

$$
\boxed{C_{\mathrm{table}}(w,I)=O(|Q|\,|w|^2+n)}.
$$

Sur l'exemple 11, les deux premiers facteurs $aa$ et $bab$ contiennent respectivement deux et un $a$. Les suivants, $aaba$ et $ababb$, en contiennent trois et deux. Le résultat est donc **(OUI, NON, NON, OUI)**.

> [!METHODE]
> Séparer le temps de préparation, payé une seule fois, et le temps total des requêtes. Si seul l'état initial est utile, on pourrait aussi ne construire que la tranche de la table qui lui correspond.

### Q28

> [!INDICATION]
> Suivre les flèches de l'exemple 12. Pour les deux derniers appels, numéroter les enfants à partir du nœud qui est le premier argument.

#### Solution

**Nouvelle représentation.** Pour la suite, $F$ est une partie du semi-groupe $S$. La valeur d'un nœud est l'image par $\varphi$ du facteur qu'il représente. Les intervalles des enfants forment, dans l'ordre, une partition de celui de leur parent.

Le nœud $e$ représente le préfixe $ab$. Le nœud $f$ représente le dernier $a$ de $aba$. Chacun contient un seul $a$.

Les enfants $g$ et $h$ de $e$ sont respectivement les feuilles des positions 1 et 2. On obtient les six résultats suivants.

| Appel | Résultat |
|---|---|
| `Val(e)` | $1$ |
| `Val(f)` | $1$ |
| `Indices(g)` | $(1,1)$ |
| `Indices(h)` | $(2,2)$ |
| `EnfantIndice(e, 1)` | $1$ |
| `EnfantIndice(e, 2)` | $2$ |

> [!PIEGE]
> Les positions renvoyées par `Indices` sont absolues dans le mot. Le rang renvoyé par `EnfantIndice` est relatif au parent. Sur le dessin, $e$ est bien l'enfant gauche de la racine, malgré le nom $f$ donné par inadvertance dans la dernière remarque de l'exemple.

### Q29

> [!INDICATION]
> Combien d'intervalles non vides une feuille contient-elle ? Repérer le premier test effectué par la fonction.

#### Solution

Une feuille $n$ correspond à une seule lettre, à la position $I$. Le seul intervalle admissible est $(I,I)$, celui du nœud entier. Le test de la ligne 3 réussit et la ligne 4 renvoie `Val(n)`, soit $\varphi(w[I..I])$. Aucun accès à un enfant n'a lieu. **$HR_w(n)$ est vraie pour toute feuille.**

> [!METHODE]
> La propriété d'induction porte sur tout intervalle admissible dans le nœud. Pour un nœud interne, un appel récursif peut ne viser qu'un suffixe ou un préfixe. Une hypothèse limitée au nœud entier serait trop faible.

### Q30

> [!INDICATION]
> Revenir à la définition des indices de $f$. Vérifier les bornes du couple transmis avant d'invoquer l'hypothèse d'induction.

#### Solution

À la ligne 13, le test de la ligne 7 a échoué. Les enfants couvrant des intervalles consécutifs et ordonnés, on a $\ell<r$. L'intervalle de l'enfant $f$ contient $i$ et se termine en $p$.

L'intervalle $[i,p]$ est donc non vide et inclus dans celui de $f$. L'hypothèse $HR_w(f)$ appliquée à l'appel de la ligne 13 donne, à son retour,

$$
\boxed{v_f=\varphi(w[i..p])}.
$$

De même, l'enfant $g$ commence en $q$ et contient $j$. La ligne 14 donne donc $v_g=\varphi(w[q..j])$.

Les indices $p$ et $q$ sont les bornes intérieures des deux enfants extrêmes. Dans le schéma suivant, chaque barre verticale représente une frontière entre enfants.

```text
          enfant f                               enfant g
    | ...... i ------ p | enfants complets | q ------ j ...... |
```

Le suffixe qui commence à $i$ comprend la lettre de rang $p$. Le préfixe qui se termine à $j$ comprend celle de rang $q$. Il peut aussi n'y avoir aucun enfant entre $f$ et $g$.

### Q31

> [!INDICATION]
> Comparer les tests des lignes 7 et 15. Essayer l'algorithme sur une requête qui chevauche les deux enfants de la racine de l'exemple 12 sans prendre le mot entier.

> [!INDICATION]
> Distinguer deux enfants adjacents de deux enfants séparés. Lire le commentaire de la ligne 15 pour retrouver le test attendu.

> [!INDICATION]
> S'il existe des enfants strictement intermédiaires, quelle règle de construction a nécessairement servi pour le parent ? Examiner les puissances positives de la valeur d'un enfant entier.

#### Solution

**La propriété est fausse pour la figure 1 telle qu'imprimée.** La ligne 15 répète le test $\ell=r$ de la ligne 7, qui a déjà échoué. Considérons dans l'exemple 12 la requête $(2,3)$ sur $aba$. À la racine, on traverse deux enfants adjacents. Les deux appels renvoient respectivement 0 pour le suffixe $b$ de l'enfant gauche et 1 pour l'enfant droit $a$. La ligne 18 intercale en plus la valeur du deuxième enfant, ce qui donne

$$
0\oplus 1\oplus 1=0.
$$

Or $\Psi_a(ba)=1$. Ce contre-exemple satisfait bien les hypothèses sur les enfants, car toute requête dans $ab$ porte sur le nœud entier ou sur une feuille.

**On corrige la ligne 15 en testant $r=\ell+1$**, conformément à son commentaire. Pour deux enfants adjacents, la ligne 16 renvoie alors le produit des images des deux morceaux contigus. Par Q30 et la propriété de morphisme, ce produit est l'image du facteur demandé.

À la ligne 18 ainsi atteinte, $r\ge\ell+2$. Le nœud a au moins trois enfants. Leurs images sont donc toutes égales à un même idempotent $e$. Le morceau central $w[p+1..q-1]$ est constitué des $r-\ell-1$ enfants entiers intermédiaires. Ce nombre est au moins 1. Comme chaque multiplication par une nouvelle copie de $e$ conserve $e$, on a

$$
e^{r-\ell-1}=e.
$$

C'est exactement $\mathrm{Val}(\mathrm{Enfant}(n,\ell+1))$. Le facteur demandé est la concaténation du suffixe de $f$, de ce morceau central et du préfixe de $g$. En respectant cet ordre, la propriété de morphisme et Q30 donnent

$$
\boxed{\varphi(w[i..j])=v_f\cdot e\cdot v_g}.
$$

C'est la valeur renvoyée par la **ligne 18 inchangée**. Quand la requête couvre le nœud entier, on renvoie sa valeur stockée. Si elle est contenue dans un seul enfant, l'hypothèse d'induction s'applique directement à cet enfant. Avec Q29, la correction de `CalculePhi` est donc établie pour la version rectifiée.

Voici la fonction rectifiée, où `produit` est la loi de $S$ et les accès aux nœuds sont ceux du sujet.

```python
def CalculePhi(n, i, j):
    if Indices(n) == (i, j):
        return Val(n)
    gauche = EnfantIndice(n, i)
    droite = EnfantIndice(n, j)
    f = Enfant(n, gauche)
    if gauche == droite:
        return CalculePhi(f, i, j)
    g = Enfant(n, droite)
    _, p = Indices(f)
    q, _ = Indices(g)
    vf = CalculePhi(f, i, p)
    vg = CalculePhi(g, q, j)
    if droite == gauche + 1:
        return produit(vf, vg)
    milieu = Val(Enfant(n, gauche + 1))
    return produit(produit(vf, milieu), vg)
```

**Exemple avec deux enfants intermédiaires.** Pour $a^8$, prenons quatre blocs $aa$ sous la racine et demandons les positions 2 à 7. La requête lit un $a$ dans le premier enfant, deux enfants $aa$ en entier et un $a$ dans le dernier.

Le milieu a pour image $0\oplus 0$, donc 0. Le calcul donne $1\oplus 0\oplus 1$, soit 0, comme attendu pour six lettres $a$.

> [!PIEGE]
> L'idempotence concerne les images des enfants entiers. Le suffixe et le préfixe aux extrémités peuvent avoir d'autres images. Il faut garder les deux appels récursifs. À l'inverse, parcourir les enfants du milieu un par un ferait dépendre le temps du nombre d'enfants du nœud.

### Q32

> [!INDICATION]
> Dessiner l'arbre des appels récursifs pour une seule requête. Combien d'appels fils un appel peut-il déclencher, même si le nœud visité a de très nombreux enfants ?

> [!INDICATION]
> Compter les appels par profondeur, en incluant l'appel initial.

#### Solution

L'arbre est disponible. Hors appels récursifs, un appel effectue un nombre borné d'accès et au plus deux multiplications dans $S$, en temps constant par hypothèse. Il engendre au plus deux appels sur des enfants de hauteur strictement moindre.

À la profondeur $d$, on compte au plus $2^d$ appels. Les profondeurs possibles vont de zéro à la hauteur $h$ de l'arbre. Pour $h=0$, il y a un seul appel. En général, le nombre total d'appels est majoré par la somme géométrique

$$
1+2+\cdots+2^h=2^{h+1}-1.
$$

**Le temps d'une requête est en $O(2^h)$.**

On peut aussi noter $C(h)$ le temps maximal d'une requête pour une hauteur au plus $h$. Avec une borne $c$ sur le coût local et pour $h$ strictement positif, on obtient

$$
C(h)\le 2C(h-1)+c.
$$

Le cas initial coûte au plus $c$. En ajoutant $c$ des deux côtés, on voit que $C(h)+c$ fait au plus doubler la quantité correspondante au rang précédent. On retrouve la majoration géométrique.

> [!METHODE]
> Le nombre de nœuds de l'arbre de factorisation et le nombre d'appels pour une requête sont deux quantités différentes. Le rang de l'enfant contenant un indice est fourni en temps constant par hypothèse.

### Q33

> [!INDICATION]
> Reprendre la borne de hauteur du théorème 1. Quelles données sont fixées avant même que le mot et la requête soient connus ?

#### Solution

On fixe pour $L$ un semi-groupe fini $S$ et un morphisme de reconnaissance comme dans le lemme 1. Le théorème 1 donne $h\le 3|S|$. Si $c$ majore le coût local de chaque appel, Q32 permet de prendre pour borne du temps de calcul d'une requête

$$
\boxed{A=c\bigl(2^{3|S|+1}-1\bigr)}.
$$

Cette constante ne dépend que de $L$, une fois sa représentation choisie. Elle s'applique à chaque couple admissible d'indices sur l'arbre donné.

> [!PIEGE]
> La même constante convient pour chaque intervalle choisi. Si l'on voulait écrire la liste de toutes les valeurs, il y aurait déjà $|w|(|w|+1)/2$ résultats à produire.

### Q34

> [!INDICATION]
> Identifier ce qui peut être calculé avant de lire la première paire d'indices. Réutiliser ensuite la caractérisation de $L$ par image réciproque.

#### Solution

On construit une seule fois l'arbre garanti par le théorème 1. Les éléments de $S$ sont numérotés et `accepte` est le tableau indicateur de $F\subseteq S$. On utilise `CalculePhi` avec le test de Q31.

```python
def recherche_infixe(w, intervalles, accepte):
    racine = Racine(w)
    reponses = []
    for i, j in intervalles:
        valeur = CalculePhi(racine, i, j)
        reponses.append("OUI" if accepte[valeur] else "NON")
    return reponses
```

La propriété $HR_w$ à la racine assure que `valeur` est l'image de $w[i..j]$. Par $L=\varphi^{-1}(F)$, le test produit la réponse voulue. L'ordre est celui de $I$. La construction coûte $O(|w|)$ et Q33 borne uniformément chaque requête. Le temps total vérifie donc

$$
\boxed{C_{\mathrm{arbre}}(w,I)=O(|w|+|I|)}.
$$

Si la liste est vide, la boucle ne s'exécute pas et le résultat est la liste vide. Si un intervalle apparaît plusieurs fois, il fournit une réponse à chaque occurrence, sans qu'il soit nécessaire de trier la liste.

> [!METHODE]
> Dans le calcul du coût, distinguer la construction de l'arbre, couverte par le théorème 1, et l'accès à sa racine une fois construite. L'appel à `Racine(w)` est placé avant la boucle.

## Bilan

Pour décider si un facteur appartient au langage, le premier algorithme consulte l'état atteint depuis l'état initial. Le second calcule l'image du facteur dans le semi-groupe qui reconnaît le langage.

| Pour un mot de longueur $m$ et un langage fixé | Préparation | Une requête | Pour $n$ requêtes, préparation comprise |
|---|---|---|---|
| Table de transitions | $O(m^2)$ | $O(1)$ | $O(m^2+n)$ |
| Arbre de factorisation | $O(m)$ | $O(1)$ | $O(m+n)$ |

**Trois raisonnements à savoir refaire.**

- **Changer de point de départ (Q5 et Q16).** Dans un automate, conserver l'action du mot sur chaque état permet d'enchaîner les lectures. Dans un groupe, translater les valeurs rétablit le préfixe qui manque pour se replacer au début du mot.
- **Choisir une quantité de récurrence (Q17 et Q25).** Les valeurs de préfixes stricts sont prises dans un groupe fini. Les facteurs de longueur deux sont pris dans un ensemble fini fixé par l'alphabet. Dans les deux cas, la perte d'une possibilité à chaque étape borne la profondeur.
- **Réduire un produit (Q31 et Q32).** Quand la requête traverse des enfants entiers intermédiaires, une seule valeur représente leur produit. La descente récursive se limite aux deux extrémités. Il faut traiter séparément le cas où ces extrémités sont voisines.

Pour reprendre le sujet sans aide, commencer par reconstruire les arbres de Q8 à Q10, puis justifier la décroissance en Q16 et en Q25. Enfin, tracer les appels de Q31 sur un intervalle contenu dans un enfant, sur deux enfants adjacents, puis sur quatre enfants. Ces trois essais permettent de vérifier chaque branche du programme.
