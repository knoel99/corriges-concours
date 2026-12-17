# Mines-Ponts MP — Informatique 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Peut-on retrouver, dans tout automate accessible reconnaissant $L$, une copie « par blocs » du plus petit automate reconnaissant $L$ ?** L'épreuve répond à cette question en trois constructions : parcourir simultanément deux automates, regrouper des états par une relation compatible avec les transitions, puis déterminer quels regroupements préservent le langage.

- **I, Q1–Q5 :** lire des automates à deux états et traduire une parité en expression rationnelle.
- **II, Q6–Q8 :** parcourir un graphe et changer les numéros de ses sommets.
- **III, Q9–Q17 :** comprendre les quatre obligations d'un morphisme, puis programmer un test qui ne tente pas toutes les applications possibles.
- **IV, Q18–Q28 :** construire le produit et deux sortes de projections : sur une coordonnée, puis sur une classe d'équivalence.
- **V, Q29–Q37 :** prouver l'unicité du minimum, étudier des fusions et programmer la minimisation.

**Organisation possible en 3 heures :** 15 minutes pour I, 20 pour II, 40 pour III, 45 pour IV, 50 pour V et 10 de relecture. Q6, Q14–Q16 et Q22–Q24 sont courtes. Q29–Q32 demandent peu de calcul si l'on réutilise les résultats de IV. Mieux vaut leur réserver du temps plutôt que de s'attarder sur un dessin.

**Conventions.** Un automate est complet : de chaque état part exactement une transition par lettre. Il est déterministe : la destination d'un mot depuis un état est unique. Un état doublement cerclé est final. L'extraction a perdu les cercles et les pointes de flèches ; pour ne pas confondre un invariant lisible avec un marquage supposé, on notera $i_j$ l'initial de $A_j$, et $f_j(s)$ le booléen « $s$ final dans $A_j$ ».

```ocaml
type automate = int * (int * int) array * bool array
type morphisme = int array
```

## Partie I — Premiers exemples

Pour chacun des deux premiers automates, on peut remplacer un long calcul de transitions par le suivi d'un seul bit. Il reste à savoir quelle valeur de ce bit est acceptée.

### Q1
> [!INDICATION]
> Comparer le sommet de départ et celui d'arrivée après zéro, une, puis deux lettres, sans préciser lesquelles.

#### Solution

Les deux liaisons entre $A,B$ portent toutes deux $a,b$ : chaque pas change de sommet. Après deux pas on retrouve son point de départ. **Les mots de longueur paire conduisent à l'initial ; les mots de longueur impaire conduisent à l'autre état.** Le langage est constitué des mots dont cette destination est finale. Le choix entre « longueur paire » et « longueur impaire », dans le cas d'un seul état final, exige le double cercle.

> [!PIEGE]
> Le mot vide ne suit aucun arc. Il est accepté exactement quand l'état initial est final ; il permet de trancher entre les deux parités sur un dessin complet.

### Q2
> [!INDICATION]
> Examiner séparément ce que change l'insertion d'un $a$ et ce que change celle d'un $b$.

#### Solution

Les $a$ sont sur les boucles et la lecture de $b$ change de sommet. On peut donc effacer tous les $a$ avant de déterminer l'état d'arrivée. **Un nombre pair de $b$ conduit à $i_2$, un nombre impair à l'autre état**, noté $\bar i_2$. Le langage retient les parités dont l'état est final. Cette fois deux mots de même longueur, tels que $a$ et $b$, n'ont pas la même destination.

### Q3
> [!INDICATION]
> Chercher un bloc de longueur fixe qui ramène à l'état de départ ; utiliser l'étoile pour autoriser un nombre quelconque de ces blocs.

#### Solution

Écrivons $X=(a+b)$, qui dénote une lettre quelconque. Découper un mot de longueur paire en paires consécutives donne $(XX)^*$. Pour une longueur impaire, mettre à part la première lettre : on obtient $X(XX)^*$.

L'expression cherchée est donc **$(XX)^*$ si l'initial est le seul final, $X(XX)^*$ si l'autre est le seul final**. Si les deux sont finals, il n'y a aucune restriction : $X^*$. Si aucun ne l'est, le langage est $\varnothing$.

### Q4
> [!INDICATION]
> Repérer les seules lettres à grouper par paires. Où peuvent se trouver les autres lettres entre deux de ces paires ?

#### Solution

Avant le premier $b$, il peut y avoir $a^*$. Pour ajouter deux $b$, avec leurs suites éventuelles de $a$, on ajoute le bloc $ba^*ba^*$. D'où, pour un nombre pair de $b$,

$$V=a^*(ba^*ba^*)^*.$$

Pour un nombre impair, on isole le dernier $b$ et les $a$ qui le suivent : l'expression est **$Vba^*$**. Le choix est $V$ si seul $i_2$ est final, $Vba^*$ si seul $\bar i_2$ l'est ; les cas de deux ou zéro états finals donnent $(a+b)^*$ ou $\varnothing$.

> [!PIEGE]
> $(bb)^*$ ne laisse rien s'intercaler entre les deux $b$. Tester par exemple le mot $bab$ pour vérifier que l'expression d'une parité paire autorise bien cette insertion.

### Q5
> [!INDICATION]
> Dans une case de `delta`, la position dans le couple désigne la lettre, non le numéro de l'état de départ.

#### Solution

Attribuons 0 à $i_2$, 1 à $\bar i_2$. Depuis 0, lire $a$ donne 0 et lire $b$ donne 1. Depuis 1, lire $a$ donne 1 et lire $b$ donne 0. La composante `delta` est donc complètement déterminée, même en l'absence de la flèche initiale.

```ocaml
let instance_a2 e o : automate =
  (2, [|(0, 1); (1, 0)|], [|e; o|])
```

Les arguments à fournir sont les valeurs de $f_2(i_2)$ et $f_2(\bar i_2)$ dans cet ordre. Par exemple, `instance_a2 false true` est l'instance si le double cercle n'est que sur l'état opposé à l'initial ; `instance_a2 true false` est l'instance dans le cas inverse. Ce sont les marques de la figure, non l'ordre des lettres `C,D`, qui doivent départager les deux.

## Partie II — États accessibles d'un automate

L'automate est un graphe de degré sortant deux. Restreindre la table à ses états accessibles demande deux opérations distinctes : **trouver** ces états, puis **traduire** toutes les destinations dans la nouvelle numérotation.

### Q6
> [!INDICATION]
> Quelle information peut-on écrire à l'adresse `x` au moment même où l'on rencontre `x` dans la liste ?

#### Solution

On initialise les cases à la sentinelle $-1$. Plaçons-nous au début d'un appel `remplir k suite` : les $k$ premiers éléments ont été traités et le prochain a pour indice $k$. On connaît donc l'information à inscrire sans chercher dans la liste.

```ocaml
let numero n l =
  let t = Array.make n (-1) in
  let rec remplir k = function
    | [] -> ()
    | x :: suite ->
        t.(x) <- k;
        remplir (k + 1) suite
  in
  remplir 0 l;
  t
```

Sur un doublon, la dernière position écrase la première ; le sujet autorise l'indice de **l'une** des occurrences. Sur une liste vide, toutes les cases restent à $-1$.

### Q7
> [!INDICATION]
> Dans un parcours en profondeur, distinguer le moment où l'on découvre un sommet du moment où l'on en a fini avec ses descendants.

> [!INDICATION]
> Construire une liste par ajouts en tête est peu coûteux ; déterminer si un renversement final est nécessaire.

#### Solution

Au premier appel sur un état, on le marque et on le note **avant** de lancer les appels sur ses deux successeurs. Un appel ultérieur sur cet état s'arrête immédiatement, y compris s'il s'agit de revenir par une boucle. On choisit de visiter la branche $a$ avant la branche $b$.

```ocaml
let etats_accessibles ((n, d, _) : automate) =
  let vu = Array.make n false and ordre = ref [] in
  let rec visiter p =
    if not vu.(p) then begin
      vu.(p) <- true;
      ordre := p :: !ordre;
      let a, b = d.(p) in
      visiter a;
      visiter b
    end
  in
  visiter 0;
  List.rev !ordre
```

La liste en cours de construction commence par l'état découvert **le plus récemment**. Le renversement redonne l'ordre des premières rencontres. Pour $r$ états accessibles, on traite $r$ découvertes et $2r$ arcs. L'initialisation coûte $\Theta(n)$ même si $r$ est petit : le total est **$\Theta(n)$ en temps**, avec un espace $O(n)$, pile d'appels comprise.

### Q8
> [!INDICATION]
> Il faut aller dans deux sens : du nouveau numéro vers l'ancienne ligne à lire, et de l'ancienne destination vers le nouveau numéro à écrire.

#### Solution

Posons `anciens.(k)` égal à l'ancien numéro du $k$-ième état découvert. Réciproquement `num.(p)` vaut le nouveau numéro de l'ancien état `p` s'il est conservé. Pour produire la ligne `k`, on lit l'ancienne ligne `anciens.(k)`, on renumérote ses deux destinations et on copie sa finalité.

```ocaml
let partie_accessible (aut : automate) : automate =
  let n, d, f = aut in
  let l = etats_accessibles aut in
  let num = numero n l in
  let anciens = Array.of_list l in
  let r = Array.length anciens in
  let transitions = Array.init r (fun k ->
    let a, b = d.(anciens.(k)) in
    (num.(a), num.(b))) in
  let finaux = Array.init r (fun k -> f.(anciens.(k))) in
  (r, transitions, finaux)
```

Le premier état découvert est 0 : l'initial garde le bon numéro. Si $w$ mène à un état accessible, $wa$ et $wb$ mènent à ses deux successeurs. Aucune destination recopiée ne peut donc recevoir le numéro $-1$.

> [!METHODE]
> Dans une reconstruction de graphe, écrire la signification exacte de `anciens` et de `num` avant les boucles. Une confusion entre les deux peut laisser le programme bien typé mais produire des arcs faux.

## Partie III — Morphismes d'automates

Il faut une application **surjective** qui transporte l'initial, commute à chaque transition étiquetée et **préserve et reflète** la finalité. La commutation signifie qu'on obtient le même résultat en suivant une flèche puis en prenant l'image, ou en prenant l'image puis en suivant la flèche.

**3.1 Exemples de morphismes d'automates**

### Q9
> [!INDICATION]
> Une fois l'image du point de départ fixée, suivre un chemin d'une lettre dans chacun des deux automates.

#### Solution

Dans $A_3$, les boucles $a$ en $F,G$ et l'échange de ces deux sommets sur $b$ forment une partie dont on ne peut plus sortir. L'accessibilité utilisée en Q30 force donc le départ en $E$. Sa transition $a$ va à $F$ et sa transition $b$ à $G$. Dans $A_2$, les destinations depuis $i_2$ sont respectivement $i_2$ et $\bar i_2$.

| État de $A_3$ | Image dans $A_2$ |
|---|---|
| $E$ | $i_2$ |
| $F$ | $i_2$ |
| $G$ | $\bar i_2$ |

**En noms de sommets :** si $i_2=C$, remplir la colonne par $C,C,D$ ; si $i_2=D$, par $D,D,C$. L'énoncé demande un morphisme : sa condition sur les finals impose en particulier que $E,F$ aient même finalité.

### Q10
> [!INDICATION]
> Regrouper d'abord les sommets que l'action de $a$ ne pourra pas distinguer dans l'automate d'arrivée.

#### Solution

Les côtés étiquetés $a$ relient $H$ à $I$ et $J$ à $K$ dans les deux sens. Puisque $a$ fixe chaque état de $A_2$, l'image doit être constante sur chacune des deux paires. Les liaisons $b$ relient $H$ à $J$ et $I$ à $K$, donc changent de paire, comme elles changent d'état dans $A_2$.

La réponse est **d'envoyer la paire contenant $i_4$ sur $i_2$ et la seconde paire sur $\bar i_2$**. En particulier, avec les départs $H$ et $C$, cela donne $H,I\mapsto C$ et $J,K\mapsto D$. La règle par l'initial s'applique sans supposer ces deux marques visibles.

### Q11
> [!INDICATION]
> Chercher deux chemins très courts dont les destinations sont confondues dans la source mais nécessairement distinctes dans la cible.

#### Solution

Dans $A_1$, depuis $A$, suivre $a$ ou suivre $b$ mène dans les deux cas à $B$. Par conséquent les deux transitions depuis $\varphi(A)$ dans $A_2$ devraient avoir la même destination $\varphi(B)$. Mais $a$ boucle et $b$ change d'état. **La condition (3) est impossible**, indépendamment des initiaux et des finals.

> [!METHODE]
> Pour une preuve de non-existence, il suffit de contredire une seule condition. Ici la commutation échoue avant même qu'il soit nécessaire de comparer les langages.

### Q12
> [!INDICATION]
> Dans $A_2$, que peut-on dire des images des extrémités d'un arc $a$ ? Et d'un arc $b$ ?

> [!INDICATION]
> Après avoir déterminé la seule application candidate, il reste un test qui ne porte pas sur les arcs.

#### Solution

Appelons $u$ l'image de $L$. La liaison $b$ entre $L,M$ impose $\varphi(M)=\bar u$. La liaison $a$ entre $M,N$ impose $\varphi(N)=\bar u$. Ceci vaut indépendamment du sens dans lequel on lit chacune de ces liaisons : dans la cible, $a$ est l'identité et $b$ est son propre inverse. La condition initiale fixe ensuite $u$ : c'est $i_2$ si l'initial de $A_5$ est $L$, et $\bar i_2$ sinon.

Il n'y a donc **qu'un tableau à tester**. Les boucles et allers-retours figurés ne contredisent pas ses valeurs ; la grande liaison $b$ de $N$ à $L$ est également compatible. Pour éliminer le tableau il faut constater que la colonne de finalité de $A_5$ n'est pas, dans l'ordre $L,M,N$,

$$(f_2(u),f_2(\bar u),f_2(\bar u)).$$

Par exemple, des marquages différents de $M$ et $N$ suffiraient aussitôt. **On ne peut pas dire d'après l'extrait que c'est précisément cette discordance qui intervient.** Sans les doubles cercles, le constat final demandé sur les figures n'est pas vérifiable : si l'on donnait aux trois sommets les trois marques écrites ci-dessus, le même tableau de transitions permettrait au contraire un morphisme.

**3.2 Propriétés des morphismes d'automates**

### Q13
> [!INDICATION]
> Transformer l'identité donnée pour une lettre en une identité pour un mot. Choisir une hypothèse de récurrence utilisable après avoir lu la première lettre.

#### Solution

Montrons pour tout mot $w$ la propriété portant sur **tout** état $q$ :

$$\varphi(\delta_A^*(q,w))=\delta_B^*(\varphi(q),w).$$

Pour $\varepsilon$, chaque membre vaut $\varphi(q)$. Écrivons ensuite $w=\sigma v$. Après la lettre $\sigma$, la condition (3) identifie l'image de l'état atteint dans $A$ à l'état atteint dans $B$. Appliquer l'hypothèse sur $v$ à partir de cet état de $A$ donne l'égalité pour $w$.

Partons maintenant de $i_A$ ; l'image du point de départ est $i_B$. Les deux états d'arrivée se correspondent donc par $\varphi$. La condition (4) dit que l'un est final **si et seulement si** l'autre l'est : **chaque mot a le même verdict, d'où $L(A)=L(B)$**.

> [!PIEGE]
> Avec seulement l'implication « final dans $A$ entraîne final dans $B$ », la même démonstration ne donnerait qu'une inclusion.

### Q14
> [!INDICATION]
> Séparer le fait ensembliste qui donne un inverse et les contrôles qui font de cet inverse un morphisme.

#### Solution

Les ensembles sont finis, de même cardinal, et $\varphi$ est surjective. Elle est donc bijective, et $\varphi^{-1}$ est elle-même surjective. L'unique antécédent de $i_B$ est $i_A$.

Pour vérifier les transitions depuis $r\in Q_B$, posons $p=\varphi^{-1}(r)$. La commutation pour $\varphi$ dit que l'image de $\delta_A(p,\sigma)$ est $\delta_B(r,\sigma)$. En prenant son unique antécédent, on obtient

$$\varphi^{-1}(\delta_B(r,\sigma))=\delta_A(\varphi^{-1}(r),\sigma).$$

Le « si et seulement si » de finalité se lit dans les deux sens : $r$ est final exactement quand $p$ l'est. Les quatre contrôles sont faits : **$\varphi^{-1}:B\to A$ est un morphisme**.

### Q15
> [!INDICATION]
> Suivre une transition à travers les deux applications successivement ; faire ensuite le même trajet pour le test de finalité.

#### Solution

Pour $\varphi:A\to B$ et $\psi:B\to C$, un état de $C$ a un antécédent dans $B$, qui a lui-même un antécédent dans $A$. Ainsi $\psi\circ\varphi$ est surjective. Le trajet des initiaux est $i_A\mapsto i_B\mapsto i_C$.

Pour un état $q$ et une lettre $\sigma$, on a

$$
\begin{aligned}
(\psi\circ\varphi)(\delta_A(q,\sigma))
  &=\psi(\delta_B(\varphi(q),\sigma))\\
  &=\delta_C((\psi\circ\varphi)(q),\sigma).
\end{aligned}
$$

Enfin $q$ a la finalité de $\varphi(q)$, qui a la finalité de $\psi(\varphi(q))$. **On obtient le morphisme $A\to C$ attendu.**

**3.3 Existence de morphismes d'automates entre automates accessibles**

### Q16
> [!INDICATION]
> Pour prouver la surjectivité, partir d'un état de la cible et utiliser un mot d'accès à cet état.

#### Solution

Soit $r$ dans la cible $B$. Il existe un mot $w$ menant de $i_B$ à $r$. Lisons le même mot dans $A$ : il existe une destination $p$, car l'automate est complet. Le calcul de Q13 utilisait seulement (3) pour commuter aux mots. Avec (2) pour le point de départ, il donne $\varphi(p)=r$.

**Tout état de $B$ a un antécédent.** Observer les hypothèses réellement utilisées est utile pour la suite : pas de test de finalité dans cette preuve, et seule la **cible** a eu besoin d'être accessible.

### Q17
> [!INDICATION]
> Pendant un parcours depuis l'initial de la source, conserver le sommet qui devrait être l'image du sommet courant.

> [!INDICATION]
> Un deuxième chemin peut rejoindre un sommet déjà visité. Quelle vérification faut-il alors faire au lieu de recommencer toute sa visite ?

#### Solution

Un mot d'accès $w$ à $p$ impose comme image de $p$ la destination de $w$ dans le deuxième automate. Il n'y a donc pas de choix à essayer. On initialise toutes les images à $-1$ et on impose la paire des initiaux. À la première affectation de $p$, vérifier la finalité et propager sur les deux arcs ; si $p$ est connu, comparer l'ancienne image et celle que réclame le nouvel arc.

```ocaml
let existe_morphisme ((n, d, f) : automate)
                     ((_, e, g) : automate) : bool * morphisme =
  let h = Array.make n (-1) in
  let rec imposer p r =
    if h.(p) <> -1 then h.(p) = r
    else begin
      h.(p) <- r;
      let pa, pb = d.(p) in
      let ra, rb = e.(r) in
      f.(p) = g.(r) && imposer pa ra && imposer pb rb
    end
  in
  let ok = imposer 0 0 in
  (ok, h)
```

La propagation réussie a examiné tous les sommets de la source par accessibilité. Elle donne donc une application totale, compatible avec toutes les transitions et toutes les finalités. Q16 évite un contrôle supplémentaire de surjectivité. Un échec, soit sur une finalité soit sur deux images imposées, est définitif. Le tableau partiel rendu en ce cas est autorisé par la spécification.

> [!METHODE]
> Un morphisme de source accessible, s'il existe, est unique : pour calculer sa valeur en $p$, il suffit de lire un mot d'accès à $p$ dans la cible. L'algorithme vérifie précisément que cette recette ne dépend pas du chemin choisi.

## Partie IV — Constructions de morphismes d'automates

Le produit **ajoute** de l'information : il mémorise deux positions après un même préfixe. Le quotient de la seconde sous-section en **oublie** : il ne mémorise plus que la classe d'une position. Dans les deux cas, il faut vérifier ce que devient la finalité.

**4.1 Automate produit**

### Q18
> [!INDICATION]
> Partir du seul couple initial et avancer dans les deux composantes avec la même lettre. Ne pas commencer par dessiner tout le rectangle des couples.

> [!INDICATION]
> Dans le losange, comparer les destinations de $ab$ et $ba$ ; dans $A_3$, distinguer le cas du mot vide.

#### Solution

Notons $h=i_4$ et $h_v$ la destination de $v$ depuis $h$. Dans le losange, $a$ et $b$ échangent chacun deux paires de sommets ; les lire dans l'un ou l'autre ordre donne le même sommet opposé $h_{ab}$. Si le départ est $H$, on lit $h_a=I$, $h_b=J$ et $h_{ab}=K$.

Dans $A_3$, on quitte définitivement $E$ après la première lettre. Pour un mot non vide, un nombre pair de $b$ conduit à $F$, un nombre impair à $G$. Ainsi, par exemple, $(E,h)$ et $(F,h)$ sont **deux** sommets : le premier correspond à $\varepsilon$, le second est atteint après $aa$. Voici un dessin sous forme de table d'arcs. On note $e=f_2(i_2)$ et $o=f_2(\bar i_2)$ ; les morphismes de Q9 et Q10 permettent d'écrire les finalités sans inventer de double cercle.

| Sommet | Mot d'accès | Sur $a$ | Sur $b$ | Finalité |
|---|---|---|---|---|
| $(E,h)$, initial | $\varepsilon$ | $(F,h_a)$ | $(G,h_b)$ | $e$ |
| $(F,h)$ | $aa$ | $(F,h_a)$ | $(G,h_b)$ | $e$ |
| $(F,h_a)$ | $a$ | $(F,h)$ | $(G,h_{ab})$ | $e$ |
| $(G,h_b)$ | $b$ | $(G,h_{ab})$ | $(F,h)$ | $o$ |
| $(G,h_{ab})$ | $ab$ | $(G,h_b)$ | $(F,h_a)$ | $o$ |

Les mots témoins montrent que les cinq lignes sont nécessaires ; les colonnes de transitions ne sortent pas de ces cinq lignes. Cela vérifie que la partie accessible est complète.

### Q19
> [!INDICATION]
> Numéroter les couples comme les cases d'un tableau rectangulaire parcouru ligne par ligne.

#### Solution

Si le second facteur a $m$ états, la ligne $p$ commence à l'indice $pm$. Le couple $(p,q)$ porte le numéro $pm+q$, et le quotient et le reste de la division par $m$ permettent de le décoder. Le couple des initiaux a bien pour numéro 0.

```ocaml
let produit ((n, d, f) : automate) ((m, e, g) : automate) : automate =
  let id p q = p * m + q in
  let t = Array.init (n * m) (fun k ->
    let p, q = k / m, k mod m in
    let pa, pb = d.(p) in
    let qa, qb = e.(q) in
    (id pa qa, id pb qb)) in
  let finaux = Array.init (n * m) (fun k ->
    f.(k / m) && g.(k mod m)) in
  (n * m, t, finaux)
```

Contrairement à Q18, il faut ici rendre **tout le produit**, même si certains couples sont inaccessibles. Le `&&` traduit le produit cartésien des ensembles finals : il faut que les deux composantes soient finales.

### Q20
> [!INDICATION]
> L'accessibilité du couple fournit un seul mot témoin, et non deux mots d'accès indépendants.

#### Solution

Soit $w$ menant du couple initial à $(q,q')$. La définition du produit, itérée lettre par lettre, assure que le trajet de $w$ dans $A$ finit en $q$ et son trajet dans $A'$ en $q'$. Or $A$ et $A'$ donnent le même verdict sur ce **même mot**. Ainsi

$$\boxed{q\in F_A\ \Longleftrightarrow\ q'\in F_{A'}.}$$

L'assertion ne porterait pas sur un couple quelconque : choisir séparément un état final du premier automate et un état non final du second peut parfaitement former un état du produit total.

### Q21
> [!INDICATION]
> Essayer les applications qui oublient une coordonnée. La seule condition délicate est celle qui doit marcher dans les deux sens pour les finals.

#### Solution

La première projection envoie $(q,q')$ sur $q$. Elle conserve l'initial et les transitions puisque le calcul de la première composante ne dépend pas de la seconde. Elle est surjective : pour un état $q$ du premier facteur, prendre un mot d'accès à $q$ et le lire simultanément dans les deux automates. On obtient un antécédent dans le produit **accessible**.

Pour la finalité, un couple final a évidemment sa première composante finale. Réciproquement, sur la partie accessible, si $q$ est final, $q'$ l'est aussi par Q20 : le couple est donc final. La seconde projection satisfait les mêmes vérifications en intervertissant les rôles. **Les deux projections sont des morphismes.**

**4.2 Diagramme d'automates**

### Q22
> [!INDICATION]
> Interpréter la suite $q_0,\ldots,q_k$ comme un chemin dont chaque pas est réversible.

#### Solution

Une chaîne sans pas, contenant le seul sommet $p$, relie $p$ à lui-même : réflexivité. Pour la symétrie, si deux termes consécutifs ont même image, on peut lire cette égalité en sens inverse : renverser une chaîne donne donc une chaîne admissible. Pour la transitivité, joindre bout à bout une chaîne de $p$ à $q$ et une chaîne de $q$ à $r$ ; on obtient une chaîne de $p$ à $r$. **Les trois propriétés sont établies.**

> [!PIEGE]
> « Avoir même image par $\varphi$ ou par $\psi$ » n'est pas nécessairement transitif. C'est l'autorisation de plusieurs maillons, éventuellement de sortes différentes, qui donne la transitivité.

### Q23
> [!INDICATION]
> Plutôt que de chercher directement une nouvelle chaîne, transformer chacun des sommets de la chaîne connue.

#### Solution

Prenons une chaîne de $p$ à $q$. Si $\varphi(q_j)=\varphi(q_{j+1})$, suivre $\sigma$ à partir de cet état commun dans $A$ donne le même successeur. La commutation pour $\varphi$ montre alors que $\delta_B(q_j,\sigma)$ et $\delta_B(q_{j+1},\sigma)$ ont encore même image par $\varphi$. Un maillon qui utilisait $\psi$ se traite dans $A'$ de la même façon.

La suite des successeurs est donc une chaîne reliant les deux successeurs extrêmes. **La relation est stable par chaque lettre.** C'est la propriété dont on aura besoin pour définir une transition sur les classes.

### Q24
> [!INDICATION]
> Se demander ce qu'implique l'égalité d'images sur le verdict final, d'abord pour un seul maillon.

#### Solution

À travers un maillon $\varphi(p)=\varphi(q)$, la finalité de $p$ est celle de l'image commune par (4). Celle de $q$ est aussi celle de cette image. Il en va de même pour un maillon associé à $\psi$. Par propagation de proche en proche, les deux extrémités d'une chaîne ont même finalité. **Une classe ne peut pas contenir à la fois un état final et un état non final.**

### Q25
> [!INDICATION]
> Définir les données de l'automate à l'aide d'un représentant, puis vérifier séparément qu'un autre représentant donnerait les mêmes données.

#### Solution

L'ensemble d'états est celui des classes. L'initial est $[i_B]=S_0$. On déclare une classe finale si elle contient un état final : par Q24, cela signifie alors que **tous** ses membres sont finals. La transition se définit par

$$\delta_C([p],\sigma)=[\delta_B(p,\sigma)].$$

Si l'on remplace $p$ par un membre $q$ de la même classe, Q23 garantit que la classe de destination ne change pas. On a donc bien une fonction de transition, déterministe et définie partout.

L'application $\eta:p\mapsto[p]$ atteint toutes les classes. Les choix de l'initial, de la transition et des finals disent exactement qu'elle satisfait les trois autres conditions d'un morphisme. Enfin, prenons une classe et un représentant $p$. Comme $B$ est accessible, un mot mène à $p$ ; le même mot mène à $[p]$ dans $C$. **Le quotient est accessible.**

### Q26
> [!INDICATION]
> Pour savoir ce que devrait devenir un état de $A$, le relever dans $B$ à l'aide de la surjectivité.

> [!INDICATION]
> Deux relèvements du même état peuvent être différents. De combien de maillons a-t-on besoin pour comparer leurs classes ?

#### Solution

Pour $r\in Q_A$, choisir $p\in Q_B$ avec $\varphi(p)=r$. On veut que descendre directement de $B$ vers $C$, ou passer par $A$, donne la même classe : posons **$\varphi'(r)=[p]$**. Si $p'$ est un autre choix, l'égalité de leurs images suffit à relier $p,p'$ : la valeur ne dépend pas du choix.

- **Surjectivité :** $[p]$ est l'image de $\varphi(p)$.
- **Initial :** prendre le relèvement $i_B$ de $i_A$.
- **Transition :** un relèvement de $\delta_A(r,\sigma)$ est $\delta_B(p,\sigma)$. Sa classe est justement le successeur de $[p]$ dans $C$.
- **Finalité :** $r$ est final si et seulement si $p$ est final, ce qui équivaut à la finalité de sa classe.

De même, définir **$\psi'(\psi(p))=[p]$**. L'égalité d'images par $\psi$ étant elle aussi un maillon autorisé, toute la vérification s'applique. On a construit deux morphismes satisfaisant $\varphi'\circ\varphi=\eta$ et $\psi'\circ\psi=\eta$.

### Q27
> [!INDICATION]
> Attribuer un numéro au moment de la première rencontre d'une valeur. Que faut-il conserver pour les rencontres suivantes ?

#### Solution

On entretient une liste d'associations `(ancienne_valeur, nouveau_nom)` et un compteur du prochain nom libre. Le parcours se fait de gauche à droite : le premier élément obtient nécessairement 0. L'algorithme ne suppose pas que les valeurs du tableau d'entrée sont petites.

```ocaml
let renomme (t : int array) =
  let n = Array.length t in
  let r = Array.make n 0 and noms = ref [] and libre = ref 0 in
  for i = 0 to n - 1 do
    let x = t.(i) in
    let j =
      try List.assoc x !noms with Not_found ->
        let k = !libre in
        incr libre;
        noms := (x, k) :: !noms;
        k
    in
    r.(i) <- j
  done;
  r
```

Au plus $\ell$ couples sont mémorisés. Chaque recherche parcourt au plus cette liste, et les autres opérations d'une itération sont de coût constant. D'où **$O(n(1+\ell))$ en temps et $O(\ell)$ en mémoire en plus du résultat**. Pour des valeurs toutes distinctes, cette version prend un temps quadratique. Sur l'exemple proposé, les premières rencontres de 4, 5 et 0 créent dans cet ordre les noms 0, 1 et 2.

### Q28
> [!INDICATION]
> Quels sont les voisins d'un sommet $p$ si les chemins du graphe doivent représenter exactement les chaînes de Q22 ?

#### Solution

On considère un graphe non orienté sur les états de $B$. Deux sommets sont voisins si $\varphi$ **ou** $\psi$ leur donne la même image. Une chaîne de l'énoncé est donc un chemin dans ce graphe et les classes sont exactement ses composantes connexes.

On peut rechercher les voisins à la demande, sans stocker de matrice d'adjacence. On part du plus petit sommet encore non classé et on marque toute sa composante avec un nouveau numéro.

```ocaml
let relation (phi : morphisme) (psi : morphisme) : morphisme =
  let n = Array.length phi in
  let c = Array.make n (-1) in
  let rec visiter k p =
    c.(p) <- k;
    for q = 0 to n - 1 do
      if c.(q) = -1 &&
         (phi.(p) = phi.(q) || psi.(p) = psi.(q))
      then visiter k q
    done
  in
  let libre = ref 0 in
  for p = 0 to n - 1 do
    if c.(p) = -1 then begin
      visiter !libre p;
      incr libre
    end
  done;
  c
```

Les numéros sont consécutifs et `c.(0)` vaut 0 sans appel à `renomme`. Il y a $n$ visites de sommets et $n$ candidats voisins examinés par visite.

> [!METHODE]
> Si l'on souhaite accélérer cette recherche, il suffit, pour chaque fibre d'une application, de relier ses membres à **un** représentant de la fibre. Ces étoiles ont les mêmes composantes que les graphes complets des fibres et n'utilisent qu'un nombre linéaire d'arêtes.

## Partie V — Réduction d'automates

La preuve abstraite du minimum et sa construction effective utilisent deux idées différentes. Pour la première, une surjection et un encadrement de cardinaux suffisent. Pour la seconde, il faut décider quand deux états réagissent de la même façon à **tous** les suffixes.

**5.1 Existence et unicité**

### Q29
> [!INDICATION]
> Q26 demande deux morphismes de source commune. Quelle construction de la sous-section précédente fournit précisément cette configuration ?

#### Solution

Construisons $B$, partie accessible de $A\times A'$. L'égalité des langages et l'accessibilité des deux facteurs permettent d'appliquer Q21 : il existe un morphisme de $B$ vers chacun des facteurs, donné par projection.

Utilisons ces deux morphismes comme $\varphi,\psi$ dans le diagramme de 4.2. Q25 construit le quotient $C$ de $B$ et Q26 fournit **$A\to C$ et $A'\to C$**. En outre $C$ est accessible et reconnaît encore le langage commun, puisque c'est la cible d'un morphisme.

> [!PIEGE]
> Cette construction fournit une cible commune, pas encore une preuve qu'elle est minimale pour tout choix de $A,A'$.

### Q30
> [!INDICATION]
> Reprendre uniquement les cinq couples accessibles de Q18. Un pas de la relation consiste ici à conserver une coordonnée.

#### Solution

Les deux applications de départ sont les projections. Ainsi $(E,h)$ est relié à $(F,h)$ par la seconde coordonnée ; à son tour, $(F,h)$ est relié à $(F,h_a)$ par la première coordonnée. Ces trois couples constituent la classe $X$. Les deux couples $(G,h_b)$ et $(G,h_{ab})$ constituent une classe $Y$ car ils partagent $G$. Pour passer de $X$ à $Y$, il faudrait une première arête entre ces deux groupes. Il n'y en a pas : **ni leurs premières coordonnées ni leurs secondes coordonnées ne se recoupent**.

| Classe de $C$ | Sur $a$ | Sur $b$ | Finalité |
|---|---|---|---|
| $X$, initiale | $X$ | $Y$ | $e$ |
| $Y$ | $Y$ | $X$ | $o$ |

Pour $\varphi'$ depuis $A_3$, on lit dans quelle classe se trouve un couple de première coordonnée donnée : $E,F$ donnent $X$, $G$ donne $Y$. Pour $\psi'$ depuis $A_4$, $h,h_a$ donnent $X$ et $h_b,h_{ab}$ donnent $Y$. Cela précise les applications même si la flèche initiale du losange n'est pas imprimée dans l'extraction. **Le changement de noms $X\mapsto i_2$, $Y\mapsto\bar i_2$ identifie $C$ à $A_2$.**

### Q31
> [!INDICATION]
> Encadrer la taille de la cible commune en utilisant deux arguments de natures différentes : son langage et l'existence d'une surjection.

#### Solution

Soient $A,A'\in K_L$ à $m_L$ états. Par Q29 ils ont une cible commune accessible $C$. Par Q13, son langage est $L$ ; la définition du minimum impose $|Q_C|\ge m_L$. D'autre part $Q_C$ est l'image de $Q_A$ par une surjection, donc $|Q_C|\le m_L$.

Il y a égalité. Chacune des deux flèches vers $C$ est donc un isomorphisme par Q14. Suivre la flèche depuis $A$ et remonter la seconde vers $A'$ fournit un **isomorphisme de $A$ sur $A'$**.

### Q32
> [!INDICATION]
> Refaire l'encadrement précédent alors qu'un seul des deux automates est de taille minimale. Quelle flèche peut-on encore inverser ?

#### Solution

Les morphismes donnés par Q29 sont ici $h:A\to C$ et $g:M_L\to C$. La surjection $g$ donne la borne supérieure $m_L$ et l'appartenance de $C$ à $K_L$ donne la même borne inférieure. La flèche inversible est **$g$**, sans qu'il soit nécessaire que $h$ soit bijective. Ainsi

$$\boxed{\varphi=g^{-1}\circ h:A\longrightarrow M_L}$$

est un morphisme. Il associe donc à tout état de $A$ un état du minimum ; les états envoyés sur un même état ne pourront pas être distingués par la finalité après lecture d'un suffixe.

**5.2 Construction d'un automate réduit par fusion d'états**

### Q33
> [!INDICATION]
> Si deux états prennent le même nom dans le quotient, comparer les noms que doivent prendre leurs successeurs sur chacune des deux lettres.

> [!INDICATION]
> Après une première égalité forcée, recommencer : la compatibilité doit aussi valoir pour les nouveaux états identifiés.

#### Solution

Une manière de construire **précisément le quotient le moins fusionné** est de mettre $O,P$ dans le même bloc et de laisser les autres états seuls. Pour chaque bloc et chaque lettre, inspecter les destinations de ses membres. Si elles appartiennent à des blocs différents, réunir ces blocs et recommencer. Chaque réunion fait diminuer le nombre de blocs, donc le procédé s'arrête. Toute réunion est nécessaire : un morphisme ne peut pas donner deux successeurs différents au même état pour la même lettre.

Avec $\pi(s)$ le bloc final de $s$, le dessin demandé est celui des transitions $\pi(s)\xrightarrow{\sigma}\pi(\delta_6(s,\sigma))$. Le point d'entrée est $\pi(i_6)$. Une classe reçoit la finalité de ses éléments : si l'on trouvait des finalités différentes à réunir, cela prouverait au contraire l'impossibilité de la fusion proposée. Dans le cas de la fusion annoncée possible par la question, **$\pi$ est bien un morphisme** : il est surjectif et les trois autres conditions sont justement les règles de construction. Le bloc de $O,P$ garantit la diminution stricte du cardinal.

Voici ce que donne la lecture des incidences dans la disposition extraite de la figure 6, en distinguant cette lecture de la définition certaine par blocs. Si les quatre $b$ à gauche sont ceux du tour $P,Q,O,T$, le déterminisme impose un tour orienté, dont il n'est pas nécessaire de choisir le sens : les successeurs de $P,O$ sont $Q,T$ dans un ordre ou dans l'autre. Il faut donc au moins les blocs $X=\{O,P\}$ et $Y=\{Q,T\}$. Au stade où il reste quatre états, les deux autres sont les singletons $R,S$. En rattachant les $b$ à droite à une liaison vers $S$ et à une boucle en $S$, on obtient :

| État | Destination sur $a$ | Destination sur $b$ | Statut final |
|---|---|---|---|
| $X$ | $X$ | $Y$ | celui de $P$ |
| $Y$ | $\pi(\delta_6(Q,a))$ | $X$ | celui de $Q$ |
| $R$ | $\pi(\delta_6(R,a))$ | $S$ | celui de $R$ |
| $S$ | $\pi(\delta_6(S,a))$ | $S$ | celui de $S$ |

Dans la lecture où les deux $a$ en haut correspondent à $Q\xrightarrow{a}R$ et $R\xrightarrow{a}Q$, la colonne $a$ commence par $X,R,Y$. Sa dernière valeur est alors $Y$ : à l'étape suivante $R,S$ sont réunis sans réunir $Y$ à un autre bloc. Cette explicitation est conditionnelle à la lecture des arcs ; elle ne suppose jamais que tel sommet est initial ou final à cause de sa place sur la page.

### Q34
> [!INDICATION]
> Suivre plusieurs fois une même lettre depuis les deux états. Si les images coïncidaient, toutes les destinations synchrones devraient encore avoir même image.

#### Solution

Sur le circuit de gauche lu en Q33, partir de $Q$ et faire un, deux, trois, quatre pas de $b$ fait rencontrer les quatre sommets de ce circuit. À droite, partir de $R$ et faire un pas de $b$ donne $S$ ; un pas supplémentaire ne change plus rien.

Si l'image de $Q$ était celle de $R$, la commutation aux mots $b^k$ imposerait donc à **chacun des quatre sommets** l'image de $S$. L'image de $R$ serait aussi celle de $S$ puisque $Q$ est sur le circuit. Tous les états auraient ainsi une seule image. La condition (4) exigerait qu'ils soient tous finals ou tous non finals. Le langage serait respectivement le langage universel ou le langage vide, chacun reconnu par un automate à un seul état.

C'est incompatible avec la donnée de Q35 que $M_{L_6}$ a trois états. **$Q$ et $R$ ne sont donc pas fusionnables.** Ce raisonnement sur les incidences $b$ évite de prétendre lire un double cercle manquant. Sur la figure complète, il suffit aussi d'exhiber un seul suffixe dont les deux destinations ont des finalités opposées.

### Q35
> [!INDICATION]
> Partir des blocs du quotient intermédiaire, non des six sommets. Pour passer de quatre à trois, a-t-on le droit de provoquer une deuxième identification ?

#### Solution

Sur la lecture de Q33, il y a un cycle $X,Y$ sur $b$ et une destination fixe $S$ après un pas de $b$ depuis $R$ ou $S$. Si l'on identifie un des deux états de gauche à un des deux états de droite, des puissances successives de $b$ obligent les **deux** états de gauche à prendre la même image que $S$. Il resterait moins de trois états.

On ne peut pas non plus réunir seulement $X$ et $Y$ : sur $a$, les destinations seraient à recoller alors que celle de $X$ reste à gauche et celle de $Y$ est à droite. **La fusion à effectuer est donc celle de $R$ et $S$**, seule possibilité pour atteindre le cardinal demandé. Les blocs finaux de la partition sont, dans cette lecture, $\{O,P\}$, $\{Q,T\}$, $\{R,S\}$ ; « finaux de la partition » ne signifie pas « acceptants ». Pour tracer le graphe on reporte les arcs sur ces blocs, on conserve l'initial et on reporte la finalité d'un représentant par bloc.

> [!METHODE]
> Pour contrôler un dessin de fusion, choisir deux représentants du même bloc. Ils doivent avoir la même finalité et, pour chaque lettre, envoyer dans le même **bloc**, pas nécessairement dans le même ancien état.

### Q36
> [!INDICATION]
> Souligner les mots « du sommet $(p_0,q_0)$ vers le sommet $(p,q)$ ». De quel côté du chemin se trouve la condition de finalités différentes ?

> [!INDICATION]
> Éviter de recommencer un parcours depuis chacune des paires autorisées : une seule pile peut recevoir plusieurs sommets initiaux.

#### Solution

Les sommets de départ sont tous les couples mixtes, c'est-à-dire de finalités opposées. On veut marquer tout ce qu'on peut **atteindre depuis eux**. Un couple mixte est lui-même marqué (chemin de longueur nulle). Une fois un couple marqué, on propage la marque à ses deux successeurs. Aucun arc n'exige la construction explicite du graphe : ses extrémités se calculent avec la table de l'automate.

Pour réutiliser ce parcours en Q37, on sépare le moteur, `cloture_paires`, du choix du sens des arcs. L'appel `voisins p q ajoute` propose au moteur tous les couples voisins de `(p,q)` dans le sens choisi.

```ocaml
let cloture_paires n (f : bool array) voisins =
  let t = Array.make_matrix n n false in
  let pile = Stack.create () in
  let ajoute p q =
    if not t.(p).(q) then begin
      t.(p).(q) <- true;
      Stack.push (p, q) pile
    end
  in
  for p = 0 to n - 1 do
    for q = 0 to n - 1 do
      if f.(p) <> f.(q) then ajoute p q
    done
  done;
  while not (Stack.is_empty pile) do
    let p, q = Stack.pop pile in
    voisins p q ajoute
  done;
  t

let table_de_predecesseurs ((n, d, f) : automate) =
  let voisins p q ajoute =
    let pa, pb = d.(p) in
    let qa, qb = d.(q) in
    ajoute pa qa;
    ajoute pb qb
  in
  cloture_paires n f voisins
```

Au départ, chaque marque est justifiée par un chemin vide. À chaque propagation on prolonge un chemin justifié. Réciproquement, tous les sommets d'un chemin issu d'une source mixte seront marqués, par récurrence sur la longueur du chemin. Le marquage **à l'empilement** garantit que chaque couple entre au plus une fois dans la pile. Initialisation, parcours et stockage ont un coût **$O(n^2)$**.

> [!PIEGE]
> Le nom de la fonction ne signifie pas « parcourir les arcs à l'envers ». Une case vraie signifie ici : *ce couple a un prédécesseur, au sens large, de finalités différentes*. Cela ne signifie pas que les deux états de cette case sont séparables.

### Q37
> [!INDICATION]
> Comment un suffixe peut-il prouver que deux états ne doivent pas être fusionnés ? Traduire ce témoin en chemin dans le graphe des couples.

> [!INDICATION]
> Garder les sources mixtes du parcours de Q36, mais choisir le sens qui permet de retrouver les couples ayant un tel témoin. Pour la minimalité, choisir un préfixe d'accès par classe conservée.

#### Solution

**1. Calculer les séparations.** Un suffixe $v$ sépare $p,q$ si, après lecture de $v$ depuis chacun d'eux, une seule des deux destinations est finale. Cela donne un chemin **de $(p,q)$ vers un couple mixte**. Sa direction est opposée à celle de la propriété testée en Q36. On doit donc partir de tous les couples mixtes et remonter les arcs.

On construit deux listes de prédécesseurs pour chaque état, l'une pour $a$, l'autre pour $b$. Si l'on remonte un arc $a$ depuis $(p,q)$, on peut prendre **n'importe quel couple** formé d'un prédécesseur par $a$ de $p$ et d'un prédécesseur par $a$ de $q$. Il en va de même pour $b$, mais on ne mélange jamais les deux lettres.

**2. Former les classes.** Après le parcours, `not sep.(p).(q)` signifie que les suffixes acceptés depuis $p$ sont exactement les suffixes acceptés depuis $q$. L'égalité de ces ensembles est une relation d'équivalence. Elle conserve la finalité en testant le suffixe vide. Elle est stable par transition : distinguer les successeurs sur $\sigma$ par un mot $v$ distinguerait déjà les états de départ par $\sigma v$. On peut donc construire la transition et la finalité d'une classe avec n'importe lequel de ses membres.

**3. Justifier le minimum.** On a supprimé au préalable les états inaccessibles. Pour chaque classe, fixons un mot d'accès à un représentant. Deux classes différentes fournissent deux mots d'accès $u_1,u_2$ et un suffixe $v$ tel qu'un seul des mots $u_1v,u_2v$ soit accepté. Dans **tout** automate du même langage, les trajets de $u_1,u_2$ doivent donc terminer en des états distincts. Il faut au moins autant d'états que de classes. Notre quotient atteint cette borne, et la projection sur les classes conserve le langage : c'est bien **$M_L$ à renommage près**.

```ocaml
let reduit (aut : automate) : automate =
  let n, d, f = partie_accessible aut in
  let pa = Array.make n [] and pb = Array.make n [] in
  for p = 0 to n - 1 do
    let a, b = d.(p) in
    pa.(a) <- p :: pa.(a);
    pb.(b) <- p :: pb.(b)
  done;
  let voisins p q ajoute =
    let croise xs ys =
      List.iter (fun x -> List.iter (fun y -> ajoute x y) ys) xs
    in
    croise pa.(p) pa.(q);
    croise pb.(p) pb.(q)
  in
  let sep = cloture_paires n f voisins in
  let c = Array.make n (-1) and m = ref 0 in
  for p = 0 to n - 1 do
    if c.(p) = -1 then begin
      for q = p to n - 1 do
        if not sep.(p).(q) then c.(q) <- !m
      done;
      incr m
    end
  done;
  let t = Array.make !m (0, 0) and g = Array.make !m false in
  for p = 0 to n - 1 do
    let a, b = d.(p) in
    t.(c.(p)) <- (c.(a), c.(b));
    g.(c.(p)) <- f.(p)
  done;
  (!m, t, g)
```

Le premier représentant rencontré est 0 : le nouveau numéro de l'initial est bien 0. Dans la dernière boucle, plusieurs écritures dans la même ligne sont possibles, mais elles sont identiques par stabilité de la relation. Pour $n$ états accessibles, il n'y a au total que $2n^2$ arcs étiquetés à remonter, même si un couple particulier a beaucoup de prédécesseurs. La phase sur les couples et la construction des classes prennent $O(n^2)$ en temps et en espace ; l'extraction de la partie accessible est linéaire dans la taille d'entrée.

> [!PIEGE]
> Exemple qui sépare nettement Q36 de Q37 : prenons deux états 0 et 1, seul 1 final, toutes les transitions allant à 1. De la source mixte $(0,1)$, Q36 atteint $(1,1)$ : sa case est vraie. Pourtant aucun suffixe ne distingue 1 de lui-même. Il ne faut donc pas prendre le complément de la matrice de Q36 pour en faire directement les classes.

## Bilan

Trois tests permettent de retrouver les principales constructions de l'épreuve :

1. **Deux chemins atteignent le même état : imposent-ils la même image ?** C'est la question centrale du test de morphisme. L'accessibilité permet de ne faire aucun choix arbitraire d'image.
2. **Une donnée sur un représentant dépend-elle de ce représentant ?** C'est le contrôle à faire pour tout quotient, sur les transitions comme sur la finalité. Oublier le sens réciproque pour les finals peut changer le langage.
3. **Existe-t-il un mot témoin ?** Un préfixe témoigne de l'accessibilité, un suffixe de la séparabilité. Sur le graphe des couples, la position du témoin de finalités opposées — au début ou à la fin du chemin — décide du sens du parcours.

Pour refaire le sujet sans aide, un bon exercice est de reprogrammer Q17 et Q37 à partir de leurs seuls invariants : « image imposée par un chemin » pour la première, « couple pouvant atteindre un désaccord » pour la seconde.
