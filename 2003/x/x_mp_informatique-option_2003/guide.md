# X MP — Informatique (option) 2003 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve « Routage dans un réseau arborescent » dure quatre heures. Ses dix-sept questions se répartissent en trois parties indépendantes. La première calcule le plus proche ancêtre commun à partir du tableau des pères. La deuxième construit un étiquetage infixe des arbres binaires complets et exploite la divisibilité par les puissances de deux. La troisième construit des étiquettes pour les arbres généraux en distinguant les fils lourds et légers.

Les programmes sont écrits en **OCaml**, avec les types ci-dessous. On note $h(a)$ la hauteur du sommet $a$, comme dans le sujet. Les coûts comptent les opérations élémentaires sur les entiers et les accès aux tableaux.

Sur les quatre heures, les fonctions de remontée et les exemples de la figure 1 donnent des points d'appui pour les preuves. En partie II, dessiner les intervalles autour de la racine prépare Q9 et Q10. En partie III, écrire à la main les cimes et les étiquettes sur quelques branches fournit des cas de contrôle pour Q15 à Q17. Cherchez d'abord chaque question. Si une indication propose un invariant, essayez de le formuler avant de lire la solution.

```ocaml
type vint = int array
type lint = int list
type vlint = lint array
```

## I. Fonctions élémentaires

**Rappel de cours.** Dans un arbre enraciné, le chemin d'un sommet à la racine est unique. La hauteur compte les arêtes de ce chemin et les ancêtres d'un sommet comprennent le sommet lui-même. Les ancêtres communs à deux sommets forment une chaîne qui remonte de leur plus proche ancêtre commun à la racine.

### Q1

> [!INDICATION]
> Écrivez la chaîne des ancêtres de chaque sommet en partant de lui-même. Comment la symétrie du tableau permet-elle de réduire le nombre de cases à remplir ?

> [!INDICATION]
> Pour une paire de sommets dans des branches différentes, cherchez où leurs chaînes se rejoignent. Traitez aussi les paires où un sommet est ancêtre de l'autre.

#### Solution

Les chaînes de $1$, $2$ et $5$ passent par $4$. Celles de $6$ et $7$ passent par $6$. Pour chaque paire, on prend le premier sommet de la chaîne du premier argument qui figure aussi dans la chaîne du second. La matrice $M$ de ces valeurs, avec les lignes et les colonnes dans l'ordre de $0$ à $7$, est

$$
M=\begin{pmatrix}
0&0&0&0&0&0&0&0\\
0&1&4&0&4&4&0&0\\
0&4&2&0&4&2&0&0\\
0&0&0&3&0&0&0&0\\
0&4&4&0&4&4&0&0\\
0&4&2&0&4&5&0&0\\
0&0&0&0&0&0&6&6\\
0&0&0&0&0&0&6&7
\end{pmatrix}
$$

Pour vérifier un calcul, les chaînes de $5$ et de $1$ sont respectivement $\langle5,2,4,0\rangle$ et $\langle1,4,0\rangle$. Leur première rencontre est $4$. Le couple $(2,5)$ donne $2$, puisque $2$ appartient à la chaîne de $5$.

> [!METHODE]
> Dans une matrice d'ancêtres communs, contrôlez la symétrie, la diagonale et la ligne de la racine avec les définitions. Vérifiez ensuite une paire dans une même branche et une paire dans des branches différentes.

### Q2

> [!INDICATION]
> Traduisez la définition de la hauteur en une relation entre le sommet courant et son père. Repérez le cas où remonter d'un cran ne change plus de sommet.

#### Solution

Chaque passage au père d'un sommet non racine fait baisser la hauteur d'une unité. Le nombre d'étapes jusqu'à $0$ est donc la hauteur cherchée.

```ocaml
let hauteur (pere : vint) a =
  let rec remonter sommet distance =
    if sommet = 0 then distance
    else remonter pere.(sommet) (distance + 1)
  in
  remonter a 0
```

Le coût est $\Theta(1+h(a))$.

L'invariant de l'auxiliaire est que la distance déjà comptée, augmentée de la hauteur du sommet courant, donne la hauteur du sommet de départ. À la racine, la hauteur restante est nulle.

> [!PIEGE]
> Dans le tableau du sujet, remonter depuis $0$ redonne $0$. Conditionnez la récursion à l'identité du sommet courant et initialisez le compteur d'arêtes à zéro.

### Q3

> [!INDICATION]
> Pour chaque entrée rencontrée dans une liste de fils, demandez-vous quelle case du tableau de sortie elle permet de renseigner.

#### Solution

Chaque sommet autre que $0$ apparaît exactement une fois dans les listes de fils. En parcourant la liste d'un sommet, on inscrit ce sommet comme père de chacun de ses fils. La case $0$ garde la valeur d'initialisation.

```ocaml
let filsEnPere (fils : vlint) : vint =
  let pere = Array.make (Array.length fils) 0 in
  Array.iteri
    (fun a enfants -> List.iter (fun b -> pere.(b) <- a) enfants)
    fils;
  pere
```

Les $n$ listes contiennent au total $n-1$ entrées. Le coût est $\Theta(n)$.

Le tableau de sortie est indexé par les fils. Par exemple, en traitant la liste de $4$ dans la figure 1, on renseigne les cases $1$ et $2$. L'égalité des pères à ces deux indices se vérifie sur les arêtes du dessin.

### Q4

> [!INDICATION]
> À hauteur égale, comparez les sommets courants avant toute remontée. Réfléchissez à la hauteur du premier ancêtre commun que vous pouvez rencontrer.

> [!INDICATION]
> À hauteurs différentes, bornez la hauteur de tout ancêtre commun en utilisant le sommet le moins profond. Comment revenir au cas précédent en conservant les candidats pertinents ?

#### Solution

À hauteurs égales, on remonte les deux sommets simultanément. Tant qu'ils diffèrent, aucun des deux ne peut être ancêtre de l'autre. Le premier sommet commun rencontré a donc la plus grande hauteur parmi leurs ancêtres communs.

À hauteurs différentes, la hauteur d'un ancêtre commun est au plus la plus petite des deux hauteurs. On remonte donc le sommet le plus profond jusqu'à ramener les deux sommets au même niveau, puis on applique la fonction précédente.

```ocaml
let rec ppacMemeH (pere : vint) a b =
  if a = b then a
  else ppacMemeH pere pere.(a) pere.(b)

let ppac (pere : vint) a b =
  let rec remonter sommet ecart =
    if ecart = 0 then sommet
    else remonter pere.(sommet) (ecart - 1)
  in
  let ha = hauteur pere a in
  let hb = hauteur pere b in
  if ha > hb then ppacMemeH pere (remonter a (ha - hb)) b
  else ppacMemeH pere a (remonter b (hb - ha))
```

Le coût de $ppac$ est $\Theta(1+h(a)+h(b))$, calcul des hauteurs compris.

Sur la figure 1, comparons $5$ et $1$. Le sommet $5$ remonte d'abord à $2$, à la même hauteur que $1$. Les sommets $2$ et $1$ remontent ensuite chacun à $4$. Si les sommets coïncident dès la mise à niveau, comme pour $5$ et $2$, la fonction rend directement le sommet atteint.

> [!METHODE]
> Pour prouver une mise à niveau, vérifiez que les étapes préliminaires conservent l'ensemble des ancêtres communs. Une fois les hauteurs égales, la baisse de la hauteur commune justifie l'arrêt.

## II. Arbres binaires complets

**Rappel de cours.** Une visite infixe passe par le premier sous-arbre, puis le sommet, puis le second sous-arbre. Un sous-arbre est visité d'un seul tenant. La hauteur $h$ qui définit la classe $\mathcal{B}(h)$ est celle des feuilles mesurée depuis la racine de l'arbre entier.

### Q5

> [!INDICATION]
> Regardez les niveaux strictement au-dessus des feuilles. Comptez les sommets du niveau suivant en regroupant les fils par père.

#### Solution

La racine est le seul sommet de hauteur $0$. À tout niveau $k<h$, chaque sommet a deux fils distincts, et chaque sommet du niveau suivant a un seul père. Ainsi $s_{k+1}=2s_k$, d'où

$$\boxed{s_k=2^k}$$

La somme de ces $h+1$ termes vaut

$$\boxed{n=2^{h+1}-1}$$

Le premier niveau ne consomme aucune arête et contribue un terme à la somme. L'arbre minimal, avec $h=0$, donne donc correctement un sommet. L'exemple à trois niveaux de la figure 1 en compte sept.

### Q6

> [!INDICATION]
> Sur la figure de droite, traduisez les inégalités en un ordre de visite. Quels sommets faut-il placer avant la racine, et lesquels après ?

#### Solution

Dans le parcours infixe, on visite le sous-arbre du premier fils, le sommet, puis le sous-arbre du deuxième fils. Les inégalités de l'énoncé imposent, par récurrence, que les étiquettes soient strictement croissantes dans cet ordre. Le parcours attribue donc successivement les entiers de $1$ à $n$. Pour l'arbre $B$ de la figure 1, l'ordre est $\langle 3,2,6,0,1,5,4\rangle$.

| Sommet $a$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\ell(a)$ | 4 | 5 | 2 | 1 | 7 | 6 | 3 |

Dans le sous-arbre de racine $2$, le fils $3$ est visité avant $2$ et le fils $6$ ensuite. Cette liste précède la racine $0$. L'autre sous-arbre vient en entier après $0$. Les noms des sommets indiquent les cases du tableau des étiquettes, tandis que leur position dans le parcours indique la valeur à écrire dans la case.

### Q7

> [!INDICATION]
> Faites suivre au programme l'ordre établi en Q6. Pour enchaîner deux visites, déterminez quelle information la première doit rendre disponible à la seconde.

#### Solution

L'auxiliaire reçoit la première étiquette libre et renvoie la suivante après l'étiquetage du sous-arbre. Il visite le premier sous-arbre avant d'étiqueter sa racine, puis visite le deuxième sous-arbre. La suite des étiquettes dans l'ordre infixe est bien celle de Q6.

```ocaml
let etiquettes (fils : vlint) : vint =
  let etiq = Array.make (Array.length fils) 0 in
  let rec visiter a suivant =
    match fils.(a) with
    | [] ->
        etiq.(a) <- suivant;
        suivant + 1
    | [gauche; droite] ->
        let rang = visiter gauche suivant in
        etiq.(a) <- rang;
        visiter droite (rang + 1)
    | _ -> invalid_arg "arbre binaire complet attendu"
  in
  ignore (visiter 0 1);
  etiq
```

Chaque sommet est traité une fois. Le coût est $\Theta(n)$.

Si la visite d'un sous-arbre commence au rang $r$, elle rend le rang $r$ augmenté du nombre de sommets visités. Pour une feuille, cela se vérifie après une unique affectation. Pour un sommet interne, la visite du premier sous-arbre livre le rang à inscrire au sommet et la seconde reprend au rang suivant. Ce contrat suffit pour prouver l'algorithme sans garder de compteur partagé.

### Q8

> [!INDICATION]
> Situez l'étiquette de la racine dans la suite des rangs à partir du nombre de sommets de son premier sous-arbre. Reprenez le même raisonnement à l'intérieur de chaque sous-arbre.

#### Solution

Les deux fils existent pour $h\ge 1$. Les sous-arbres $B_a$ et $B_b$ contiennent chacun $2^h-1$ sommets. Ils reçoivent les étiquettes avant et après celle de la racine. Dans chacun de ces deux intervalles, le sommet à sa racine occupe à son tour la position médiane, puisque ses deux sous-arbres sont de même taille. Pour $h=1$, chacun de ces intervalles se réduit à une étiquette.

$$\boxed{\ell(0)=2^h}$$

$$\boxed{\ell(a)=2^{h-1}}$$

$$\boxed{\ell(b)=3\cdot 2^{h-1}}$$

Sur la figure 1, la racine de $B$ coupe la suite des étiquettes en deux intervalles, de $1$ à $3$ et de $5$ à $7$. Les fils prennent chacun la valeur centrale de leur intervalle. Cette vérification utilise les rangs du parcours, indépendamment des numéros inscrits sur les sommets.

### Q9

> [!INDICATION]
> Placez $a$ et $b$ par rapport à leur plus proche ancêtre commun et à ses éventuels fils. Où se trouve son étiquette par rapport aux deux rangs ?

> [!INDICATION]
> Décrivez les étiquettes d'un sous-arbre à l'aide de sa hauteur et de son décalage. Essayez de formuler une propriété de divisibilité de ce décalage que la descente vers un fils préserve.

#### Solution

Tout sous-arbre complet de hauteur $k$ reçoit en parcours infixe un intervalle de la forme $[m+1,m+2^{k+1}-1]$, où $m$ est un multiple de $2^{k+1}$. Pour l'arbre entier, $m=0$. Si $k\ge 1$, le sommet à la racine de ce sous-arbre a pour étiquette $m+2^k$. Les décalages des intervalles des deux fils sont $m$ et $m+2^k$, tous deux multiples de $2^k$. Cela établit la propriété par descente, jusqu'aux feuilles.

Soit $c=ppac(a,b)$. Les étiquettes $p$ et $q$ appartiennent à l'intervalle du sous-arbre de racine $c$. Si $c$ est l'un des deux sommets, $r=\ell(c)$ est une extrémité de l'intervalle entre $p$ et $q$. Sinon, les sommets sont dans des sous-arbres de fils différents de $c$, donc leurs étiquettes encadrent $r$.

Si le sous-arbre de racine $c$ a pour hauteur $k$, son intervalle contient **un seul multiple de $2^k$**, à savoir $m+2^k$. Aucune autre étiquette comprise entre $p$ et $q$ ne possède donc un diviseur puissance de deux au moins aussi grand. **L'étiquette $r$ est l'unique entier demandé.**

La preuve utilise le placement de l'intervalle pour localiser les multiples de $2^k$. L'intervalle est strictement entre deux multiples consécutifs de $2^{k+1}$. Le seul multiple de $2^k$ à l'intérieur est leur milieu. Par exemple, dans un arbre de hauteur $3$, le second sous-arbre de la racine reçoit les entiers de $9$ à $15$. Le seul multiple de $4$ dans cet intervalle est $12$, étiquette du second fils de la racine.

> [!PIEGE]
> Le critère compare les plus grands diviseurs puissances de deux, indépendamment de la taille des entiers testés. Le résultat peut être situé à une extrémité si l'un des deux sommets est déjà le plus proche ancêtre commun.

### Q10

> [!INDICATION]
> Dans un intervalle contenant au moins deux entiers, quelle parité peut-on écarter du calcul du meilleur diviseur ?

> [!INDICATION]
> Divisez les candidats restants par deux et déterminez les deux nouvelles bornes entières. Mesurez ensuite la diminution de l'écart entre ces bornes.

#### Solution

Si $p=q$, on renvoie cet unique entier. Sinon l'intervalle contient un entier pair, qui a un diviseur puissance de deux supérieur à celui de tout impair. Les entiers pairs de l'intervalle sont les doubles des entiers compris entre $\lceil p/2\rceil$ et $\lfloor q/2\rfloor$. Le doublement multiplie par deux le plus grand diviseur puissance de deux, ce qui conserve le maximum recherché.

```ocaml
let rec mu p q =
  if p = q then p
  else 2 * mu (p / 2 + p mod 2) (q / 2)
```

L'écart est au moins divisé par deux à chaque appel récursif. Le coût est $O(\log_2(q-p))$ pour $q-p\ge 2$, et $O(1)$ pour les écarts $0$ et $1$.

**Rappel de calcul.** Pour un entier positif $p$, la division entière par deux donne le quotient arrondi vers le bas. Ajouter le reste de cette division donne l'arrondi vers le haut. La largeur vérifie la relation suivante.

$$\lfloor q/2\rfloor-\lceil p/2\rceil\le\left\lfloor(q-p)/2\right\rfloor$$

Sur l'intervalle de $5$ à $10$, les candidats pairs sont $6$, $8$ et $10$. Après division, on cherche dans l'intervalle de $3$ à $5$, puis dans le singleton contenant $2$. On double le résultat à chaque retour et on obtient $8$.

> [!PIEGE]
> Traitez le singleton avant de changer les bornes. Un singleton impair, par exemple celui qui ne contient que $5$, ne fournit aucun candidat pair.

## III. Arbres généraux

**Rappel de cours.** Le poids d'un sommet compte aussi le sommet lui-même. Un parcours postfixe permet de traiter le père après le calcul des poids des fils. Pour transmettre aux fils une information sur leurs ancêtres, on emploie un parcours préfixe. Dans un arbre gauche, l'ordre de la liste des fils suffit à repérer le fils lourd. La racine est légère par convention.

### Q11

> [!INDICATION]
> Décomposez le sous-arbre en morceaux disjoints. Dans quel ordre faut-il visiter les sommets pour connaître les tailles au moment de les additionner ?

> [!INDICATION]
> Pour gauchir, repérez la seule position sur laquelle l'énoncé impose un choix. Quelle convention appliquer aux autres éléments pour fixer le résultat ?

#### Solution

Les sous-arbres des fils forment, avec le sommet lui-même, une partition de son sous-arbre. On calcule donc les poids des fils avant d'additionner leurs contributions.

$$w[a]=1+\sum_{b\in\mathrm{fils}[a]}w[b]$$

```ocaml
let poids (fils : vlint) : vint =
  let w = Array.make (Array.length fils) 0 in
  let rec calculer a =
    let total =
      List.fold_left
        (fun somme b -> somme + calculer b)
        1 fils.(a)
    in
    w.(a) <- total;
    total
  in
  ignore (calculer 0);
  w

let gauchir (fils : vlint) (w : vint) : vlint =
  let reordonner = function
    | [] -> []
    | premier :: autres as enfants ->
        let lourd =
          List.fold_left
            (fun meilleur b -> if w.(b) > w.(meilleur) then b else meilleur)
            premier autres
        in
        lourd :: List.filter (fun b -> b <> lourd) enfants
  in
  Array.map reordonner fils
```

La comparaison stricte sélectionne le premier fils de poids maximal. Il est placé en tête, avec les autres fils dans leur ordre initial. Les deux fonctions sont de coût $\Theta(n)$, chaque liste de fils étant parcourue un nombre constant de fois.

Deux parcours interviennent. Le premier agrège au père des résultats déjà calculés pour ses fils. Le second travaille sur chaque liste indépendamment à partir de poids connus. Un tri complet des fils ajouterait des comparaisons sans effet sur la condition, qui concerne uniquement le fils placé en tête.

### Q12

> [!INDICATION]
> Comparez le poids du sommet léger à celui de son frère lourd. Quelle contribution le père ajoute-t-il à la somme de ces deux poids ?

> [!INDICATION]
> Suivez les poids sur le chemin de la racine au sommet et marquez les arêtes qui aboutissent à un sommet léger. Vérifiez comment la racine intervient dans le décompte.

#### Solution

Soit $a$ léger et différent de la racine. Son père $b$ a un fils lourd $c$ distinct de $a$, de poids $w[c]\ge w[a]$. En comptant le père lui-même, on obtient

$$w[b]\ge 1+w[a]+w[c]$$

$$\boxed{w[b]>2w[a]}$$

Soit $L$ le nombre de sommets légers sur le chemin de $0$ à $a$, extrémités comprises. Ce chemin contient $L-1$ arêtes qui aboutissent à un sommet léger. Le passage sur chacune de ces arêtes divise le poids par un facteur strictement supérieur à deux. Le poids diminue aussi sur les autres arêtes. Si $L\ge 2$, il vient

$$n>2^{L-1}w[a]$$

Comme $w[a]\ge 1$, on en déduit

$$\boxed{L<1+\log_2 n}$$

Pour $L=1$, la même borne stricte vaut dès que $n>1$. Quand $n=1$, on a l'égalité. L'inégalité sur le poids du père s'applique aux seuls sommets légers non racines, car $pere[0]=0$.

Le logarithme vient d'un produit de facteurs le long du chemin. Une suite de fils lourds peut être très longue. Le facteur deux se justifie précisément aux étapes où l'on choisit un fils léger, grâce au sous-arbre qui subsiste à côté et dont le poids est au moins égal. Une chaîne sans embranchement peut avoir une grande hauteur et a pour seul sommet léger sa racine.

> [!PIEGE]
> La convention sur le père de la racine sert à définir les tableaux et n'introduit aucune arête au-dessus de $0$.

### Q13

> [!INDICATION]
> Pour calculer la cime du fils lourd, demandez-vous quel ancêtre léger était déjà connu chez le père. Regardez ce que devient cette information en entrant chez un fils léger.

#### Solution

Au cours du parcours, le second paramètre de l'auxiliaire est le plus proche ancêtre léger du sommet courant, en comptant le sommet lui-même. Pour le premier fils, qui est lourd, ce paramètre donne la cime et est transmis tel quel. Pour tout autre fils, qui est léger, la cime est le père et le paramètre devient le fils.

```ocaml
let cimes (fils : vlint) : vint =
  let cime = Array.make (Array.length fils) 0 in
  let rec visiter a leger =
    match fils.(a) with
    | [] -> ()
    | lourd :: autres ->
        cime.(lourd) <- leger;
        visiter lourd leger;
        List.iter
          (fun b ->
            cime.(b) <- a;
            visiter b b)
          autres
  in
  visiter 0 0;
  cime
```

L'initialisation attribue à la racine la cime $0$ et le coût est $\Theta(n)$.

Le paramètre de parcours et la valeur stockée dans le tableau ont deux sens distincts. Par exemple, $6$ est léger dans $A'$, et sa cime est $0$. Au traitement de son fils lourd $7$, le paramètre transporté depuis $6$ vaut $6$. C'est donc $6$ qui est la cime de $7$.

### Q14

> [!INDICATION]
> Reprenez les listes de la figure 1 de gauche et partez du bas pour calculer les poids. Une fois les fils réordonnés, repérez les suites d'arêtes qui mènent à des fils lourds.

> [!INDICATION]
> Pour chaque sommet, repérez la cime dont l'étiquette fournit le préfixe. Identifiez le sens de chacune des deux valeurs du dernier couple.

#### Solution

Les poids des fils de $0$, dans l'ordre initial $6,4,3$, sont $2,4,1$. Les poids des fils de $4$, dans l'ordre initial $1,2$, sont $1,2$. Avec le réordonnancement de Q11, l'arbre $A'$ est donné par les listes suivantes.

| Sommet $a$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathrm{fils}[a]$ dans $A'$ | $\langle4,6,3\rangle$ | $\langle\rangle$ | $\langle5\rangle$ | $\langle\rangle$ | $\langle2,1\rangle$ | $\langle\rangle$ | $\langle7\rangle$ | $\langle\rangle$ |

Les rangs des fils commencent à $1$. La valeur $t2[a]$ compte les arêtes successives menant à des fils lourds à la fin du chemin vers $a$. L'étiquette s'obtient en ajoutant le couple des deux valeurs à l'étiquette de la cime, à partir de la liste vide à la racine.

| $a$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $t1[a]$ | 0 | 2 | 1 | 3 | 1 | 1 | 2 | 1 |
| $t2[a]$ | 0 | 0 | 2 | 0 | 1 | 3 | 0 | 1 |
| $\lambda(a)$ | $\langle\rangle$ | $\langle1,1,2,0\rangle$ | $\langle1,2\rangle$ | $\langle3,0\rangle$ | $\langle1,1\rangle$ | $\langle1,3\rangle$ | $\langle2,0\rangle$ | $\langle2,0,1,1\rangle$ |

La cime de $5$ est $0$, puisque le chemin depuis la racine comporte trois arêtes lourdes consécutives. L'étiquette de $5$ contient donc le seul couple $(1,3)$. La cime de $1$ est $4$, puisque $1$ est le second fils de $4$. On prolonge alors le couple $(1,1)$ qui code $4$ par le couple $(2,0)$.

### Q15

> [!INDICATION]
> Choisissez un ordre de parcours qui garantit que l'étiquette de tout ancêtre est déjà prête lorsque vous arrivez au sommet.

> [!INDICATION]
> Le rang du fils est connu en parcourant la liste de son père. Quel compteur transmettre lors du passage au premier fils et lors du passage à un autre fils ?

#### Solution

On parcourt l'arbre de la racine vers les feuilles en transmettant $t2[a]$. Pour le premier fils, on ajoute une unité. Pour les autres, on remet le compteur à zéro. La cime d'un sommet non racine est un ancêtre strict. Son étiquette est donc disponible quand on construit celle du sommet.

```ocaml
let etiquettes (fils : vlint) (cime : vint) : vlint =
  let etiquette = Array.make (Array.length fils) [] in
  let rec visiter a longueur =
    let traiter b rang longueur_b =
      etiquette.(b) <- etiquette.(cime.(b)) @ [rang; longueur_b];
      visiter b longueur_b
    in
    match fils.(a) with
    | [] -> ()
    | premier :: autres ->
        traiter premier 1 (longueur + 1);
        List.iteri (fun i b -> traiter b (i + 2) 0) autres
  in
  visiter 0 0;
  etiquette
```

Chaque concaténation a un coût linéaire en la longueur de l'étiquette construite. Avec la borne de Q17, le temps total est $O(n(1+\log_2 n))$.

Pour un fils léger, le compteur repart de zéro même si son père est lourd. L'opérateur de concaténation recopie le préfixe, donc un seul parcours des arêtes ne suffit pas à conclure à un coût linéaire. Le stockage de l'ensemble des étiquettes est borné lui aussi par $O(n(1+\log_2 n))$ entiers.

### Q16

> [!INDICATION]
> Lisez ensemble les deux entiers ajoutés à l'étiquette d'une cime. À quels déplacements dans l'arbre correspondent les deux cas ?

> [!INDICATION]
> Vérifiez comment convertir un rang de l'énoncé en indice pour une opération sur une liste OCaml.

#### Solution

On lit les étiquettes par couples en partant de la racine. Pour un sommet lourd, le couple $(1,d)$ représente les $d$ arêtes de fils lourd qui séparent sa cime du sommet. Pour un sommet léger non racine, le couple $(i,0)$ représente l'arête du père vers son $i$-ème fils, avec $i\ge 2$. En partant du sommet cherché et en remontant de cime en cime, on atteint la racine, car toute cime d'un sommet non racine est un ancêtre strict. La définition de $\lambda$ range les couples dans l'ordre inverse de cette remontée. En suivant les couples depuis la racine, on parcourt donc les mêmes segments dans le sens descendant et on aboutit au sommet cherché.

```ocaml
let trouve (fils : vlint) (etiq : lint) =
  let rec suivre_lourds a longueur =
    if longueur = 0 then a
    else suivre_lourds (List.hd fils.(a)) (longueur - 1)
  in
  let rec lire a = function
    | [] -> a
    | 1 :: longueur :: suite -> lire (suivre_lourds a longueur) suite
    | rang :: 0 :: suite when rang >= 2 ->
        lire (List.nth fils.(a) (rang - 1)) suite
    | _ -> invalid_arg "étiquette mal formée"
  in
  lire 0 etiq
```

Décodons l'étiquette de $7$ dans $A'$. Le couple $(2,0)$ sélectionne le deuxième fils de $0$, à savoir $6$. Le couple $(1,1)$ descend ensuite d'un cran et atteint $7$. Sur des listes chaînées, suivre un premier fils coûte un temps constant tandis que l'accès au fils de rang $i$ coûte $O(i)$. Chaque liste consultée appartient à un sommet distinct du chemin, si bien que le coût est $O(n)$ dans le pire cas.

> [!PIEGE]
> Dans $(1,d)$, le rang $1$ se répète $d$ fois le long de la chaîne. Dans $(i,0)$, le zéro indique le statut léger et le décodage descend d'une arête.

### Q17

> [!INDICATION]
> Pour a), découpez un chemin en déplacements isolés vers des fils légers et en suites de déplacements vers des fils lourds. Reliez le nombre de débuts de suites au nombre de sommets légers rencontrés.

> [!INDICATION]
> Pour b), cherchez le premier couple où les chemins peuvent se séparer. Étudiez le cas où les deux couples décrivent une descente le long des premiers fils.

#### Solution

**a)** Soit $L$ le nombre d'ancêtres légers de $a$, racine comprise. Par Q16, l'étiquette code le chemin de $0$ à $a$ en découpant ce chemin en arêtes isolées vers les fils légers et en suites maximales d'arêtes vers les fils lourds. Il y a $L-1$ arêtes du premier type. Toute suite lourde commence à un sommet léger, puisque la racine est légère et que les autres débuts de suites lourdes suivent une arête vers un sommet léger. Il y a donc au plus $L$ suites lourdes. Chaque élément du découpage coûte deux entiers.

$$|\lambda(a)|\le 4L-2$$

On obtient en particulier la **majoration demandée par $4L$**.

**b)** On compare $u$ et $v$ par couples et on conserve le plus long préfixe de couples identiques. Si l'une des listes s'arrête, ce préfixe est l'étiquette cherchée. Sinon, si les deux couples suivants ont la forme $(1,d)$ et $(1,e)$, on ajoute $(1,\min(d,e))$ au préfixe. Dans tous les autres cas, on renvoie le préfixe sans ajout.

Une même chaîne de premiers fils est représentée d'un seul bloc jusqu'à ce que le chemin s'arrête ou prenne une arête vers un fils léger. En b), si les premiers couples différents décrivent deux longueurs dans la même chaîne, les chemins coïncident jusqu'à la fin du bloc court. À cet endroit, le chemin court s'arrête ou prend une arête vers un fils léger, tandis que le chemin long suit le premier fils. Si les couples divergents sont, par exemple, $(1,d)$ et $(3,0)$, les chemins se séparent dès la première arête après le préfixe.

Dans $A'$, les étiquettes de $2$ et $5$ sont composées des couples $(1,2)$ et $(1,3)$ respectivement. La règle donne $(1,2)$, qui code le sommet $2$. Pour $1$ et $5$, le bloc lourd de l'étiquette de $1$ s'arrête après une arête avant d'emprunter une arête légère. Le résultat est $\langle1,1\rangle$, l'étiquette de $4$.

> [!METHODE]
> Comparez des couples complets et traitez le bloc lourd commun partiel au premier désaccord. Le préfixe commun de deux listes lues entier par entier peut s'arrêter au milieu d'un couple et ne représente alors aucun sommet.

## Bilan

Pour le plus proche ancêtre commun, entraînez-vous à prouver la conservation des ancêtres communs pendant la mise à niveau, puis à justifier l'arrêt sur la première rencontre. Le même schéma s'emploie dès que deux chaînes vers la racine peuvent être parcourues simultanément.

Dans un arbre binaire complet, le rang infixe donne des intervalles contigus et le retrait de la médiane laisse deux sous-intervalles de même taille. Refaites la preuve d'alignement des intervalles de Q9 sur un arbre à quatre niveaux, notamment pour un sous-arbre du côté droit. Pour Q10, repérez l'opération qui réduit la largeur et justifiez son effet sur le critère maximisé.

Dans un arbre gauche, revoyez l'argument de doublement de Q12 et le rôle des cimes de Q13 dans la construction des couples. L'étiquette comporte $O(1+\log_2 n)$ entiers. Pour calculer le plus proche ancêtre commun, il suffit de comparer ces entiers par couples et, si nécessaire, de raccourcir le dernier bloc lourd commun. Le nombre d'entiers d'une étiquette et le coût du parcours nécessaire pour la décoder sont deux grandeurs différentes.
