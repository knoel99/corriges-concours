# ENS PC — Informatique 2002 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Le problème **« Ordres pour la terminaison des programmes et suites de Goodstein »** dure quatre heures. Les cinq parties introduisent les listes et les arbres, construisent une arithmétique sur les arbres, prouvent la terminaison des suites de Goodstein par deux ordres différents et étudient enfin les beaux ordres sur les mots. Les 29 questions reprennent la numérotation du sujet, qui recommence à 1 dans chaque partie.

On note $O$ la feuille. Le nœud $G\cdot D$ a pour fils gauche $G$ et pour fils droit $D$. La taille $|T|$ compte les nœuds internes de $T$. Les algorithmes sont écrits en pseudo-code, comme le permet le sujet.

## Partie 1 — Introduction

### Q1

#### Solution

Si $xRy$ et $yRx$, la transitivité impose $xRx$, ce qui contredit l’irréflexivité. **Un ordre strict est asymétrique**, donc en particulier antisymétrique. Pour l’ordre large associé, deux comparaisons opposées imposent ainsi l’égalité.

### Q2

#### Solution

On conserve dans $A$ le résultat des insertions déjà faites.

```text
R(A, l)
    tant que l ≠ [] faire
        A ← hd(l) · A
        l ← tl(l)
    retourner A
```

Pour toute tête $B$ et toute queue $l'$, la définition donne

$$
R(A,B::l')=R(B\cdot A,l').
$$

La valeur cherchée est donc invariante. La longueur de la liste diminue d’une unité à chaque tour. À l’arrêt, $R(A,[\,])=A$. **La fonction `renv` s’obtient en initialisant l’accumulateur à $O$.**

## Partie 2 — Décomposition complète d’un nombre dans une base et suites de Goodstein

On fixe une base entière $b\ge 2$. Pour $n>0$, `dec1(b,n)` renvoie l’exposant maximal $p$ et le reste $q$. Ce reste vaut $n-b^p$. On note $T_b(n)$ l’arbre demandé et $V_b(T)$ sa valeur, calculée par `erbra`.

### Q1

#### Solution

En base 3, on retire $3^1$ de 4, puis on développe l’exposant 1 en $3^0$. Pour 83, on retire $3^4$ et il reste deux unités. On obtient

$$
\boxed{4=3^{3^0}+3^0}
$$

$$
\boxed{83=3^{\,3^{3^0}+3^0}+3^0+3^0}
$$

### Q2

#### Solution

Par récurrence forte sur $n$, le cas nul est acquis. Pour $n>0$, on écrit $n=b^p+q$. L’inégalité $b^p\ge p+1$ se prouve immédiatement par récurrence sur $p$. Ainsi $p<n$ et $q<n$. En remplaçant $p$ et $q$ par leurs expressions obtenues par récurrence, on n’emploie que **la constante 0, l’addition et l’opération $x\mapsto b^x$**.

Si l’on entend l’exponentiation comme une opération binaire et que l’on exige d’expliciter la base elle-même, la convention du produit vide donne $0^0=1$. La somme de $b$ exemplaires de $0^0$ fournit alors la constante $b$.

### Q3

#### Solution

Le fils gauche code l’exposant maximal et le fils droit le reste. Pour 1 et pour $b$, les couples sont respectivement $(0,0)$ et $(1,0)$. Le passage de $b$ à $b+1$ ajoute une unité au reste. Pour $b^b$, l’exposant vaut la base elle-même et le reste est nul. Donc

$$
\boxed{T_b(1)=O\cdot O}
$$

$$
\boxed{T_b(b)=(O\cdot O)\cdot O}
$$

$$
\boxed{T_b(b+1)=(O\cdot O)\cdot(O\cdot O)}
$$

$$
\boxed{T_b(b^b)=((O\cdot O)\cdot O)\cdot O}
$$

Le cas de base de la fonction `arbre` est

$$
\operatorname{arbre}(b,0)=O.
$$

Pour $n>0$, on prend $(p,q)=\operatorname{dec1}(b,n)$. La relation de récurrence est

$$
\boxed{\operatorname{arbre}(b,n)=\operatorname{arbre}(b,p)\cdot\operatorname{arbre}(b,q)}.
$$

Les deux appels portent sur des entiers strictement plus petits d’après Q2. L’exposant maximal est indispensable pour retrouver l’arbre de la décomposition prescrite.

### Q4

#### Solution

| Variable | Type | Rôle |
| --- | --- | --- |
| `liste_res` | Liste d’arbres | Exposants déjà traités, du dernier au premier |
| `courant` | Couple d’un naturel et d’une liste d’arbres | Reste à décomposer et résultats de l’appel actif |
| `pile` | Liste de couples de ce même type | Appels suspendus, le plus récent en tête, cadre d’arrêt au fond |

Dans un appel initialement chargé de $x$, si les exposants déjà traités sont $p_1,\ldots,p_j$, le couple actif $(k,L)$ vérifie

$$
L=[T_b(p_j),\ldots,T_b(p_1)].
$$

$$
R(T_b(k),L)=T_b(x).
$$

Initialement $k=x$ et la liste est vide. Si $k=b^m+r$, on empile $(r,L)$ pendant le calcul de $T_b(m)$. Au retour, la nouvelle liste est $T_b(m)::L$. L’équation de la partie 1 donne bien

$$
R(T_b(r),T_b(m)::L)=R(T_b(k),L).
$$

Pour $k=0$, `renv(L)` est donc le résultat complet de l’appel. Le dépilement du cadre initial $(0,[\,])$ donne `courant` égal à $(0,[T_b(n)])$. Après la dernière affectation, **`liste_res` contient le seul arbre $T_b(n)$**, même pour $n=0$.

Pour la terminaison, on additionne les tailles $|T_b(k)|$ pour le courant et tous les entiers des cadres empilés. Soit $S$ cette somme. Le variant

$$
W=2S+\operatorname{longueur}(\mathrm{pile})
$$

diminue d’une unité à chaque tour. Un empilement remplace un arbre par ses deux fils et ajoute un cadre. Un dépilement supprime un cadre et ne retire du calcul qu’une feuille de taille nulle. Après le dernier dépilement, le courant a pour reste 0 et la pile est vide. Le variant final est donc nul, d’où exactement **$2|T_b(n)|+1$ tours**.

### Q5

#### Solution

```text
erbra(b, T)
    si T = O alors retourner 0
    décomposer T en G · D
    retourner b ^ erbra(b, G) + erbra(b, D)
```

Sur $T_b(n)$, la fonction rend 0 si $n=0$. Sinon, par récurrence forte sur $n$, les appels sur les fils rendent $p$ et $q$. Le résultat est donc $b^p+q$, soit $n$.

Un arbre de taille $t$ possède $t+1$ feuilles par induction structurelle. Il y a $2t+1$ appels dont $t$ effectuent une exponentiation et une addition. Sous les hypothèses du sujet, **le coût est $\Theta(t+1)$**.

### Q6

#### Solution

Notons $H_b(n)=V_{b+1}(T_b(n))$. Cette fonction est strictement croissante. En effet, dans la branche droite de $T_b(n)$, chaque exposant apparaît autant de fois que l’indique le chiffre correspondant en base $b$. Les exposants sont rangés par ordre décroissant au sens large.

Raisonnons par récurrence forte sur le plus grand des deux entiers à comparer. Tous leurs exposants sont strictement inférieurs à ce maximum, et 0 n’a aucun terme. La récurrence assure donc que la transformation des exposants par $H_b$ conserve leurs comparaisons. Leurs multiplicités restent inférieures à la nouvelle base. Le plus grand exposant où les chiffres diffèrent reste ainsi décisif, avec le même sens de comparaison. Le cas où le plus petit entier vaut 0 est immédiat.

Pour remonter de $g_3$ à $g_2$, il faut obtenir 84 avant la soustraction. L’écriture $10=2^{2+1}+2$ devient $3^{3+1}+3$, soit 84. Ici l’unité abrège la puissance d’exposant nul et chaque base isolée abrège la puissance d’exposant un. L’injectivité donne l’unicité. Dans l’autre sens, l’exposant 4 de Q1 devient 5 en base 4 et les deux unités restent des unités. Ainsi

$$
\boxed{g_2=10}
$$

$$
g_4=4^5+2-1
$$

$$
\boxed{g_4=1025}
$$

À l’étape suivante, $4^5+1$ devient $5^6+1$ avant soustraction. Ainsi $g_5=15625$.

Pour $x\ge y$, la stricte croissance à valeurs entières donne, en sommant les accroissements unitaires,

$$
H_k(x)-H_k(y)\ge x-y.
$$

Or $H_k(k^k)=(k+1)^{k+1}$. Posons $d_k=g_k-k^k$. Tant que $d_k$ est positif ou nul, le terme suivant existe et

$$
d_{k+1}\ge d_k-1.
$$

Comme $d_5=12500$, une récurrence jusqu’au rang 1000 donne $d_k\ge12500-(k-5)$ sur cet intervalle. En particulier,

$$
\boxed{g_{1000}\ge1000^{1000}+11505}.
$$

### Q7

#### Solution

**Avec addition entière**, l’algorithme évalue les deux termes puis redécompose la somme. Son résultat est

$$
\boxed{S=\operatorname{arbre}(b,\operatorname{erbra}(b,A)+\operatorname{erbra}(b,B))}.
$$

**Avec addition limitée aux chiffres**, on lit tout arbre comme la liste de ses fils gauches le long de la branche droite. La feuille code la liste vide. Réciproquement, `chaîne` reconstruit l’arbre par insertion des éléments de la liste, du dernier au premier, devant $O$.

On compare les arbres canoniques en mettant la feuille en premier, puis en comparant récursivement les fils gauches et, en cas d’égalité, les fils droits. Cette comparaison est celle des valeurs. En effet, un exposant maximal plus grand impose une valeur plus grande, et à exposant égal on compare les restes. Cela justifie le comparateur par induction sur la somme des tailles.

Pour ajouter une puissance d’exposant représenté par $E$, on repère le bloc des occurrences de $E$. Le plus grand chiffre autorisé $d$, de valeur $b-1$, est une constante de la base. Le symbole `++` désigne la concaténation de listes. Le test `et` s’évalue de gauche à droite et s’arrête dès que la première condition est fausse, ce qui évite de lire la tête d’une liste vide.

```text
insérer(T, E)
    L ← liste(T)
    P ← préfixe maximal de L formé de termes strictement supérieurs à E
    Q ← partie de L après P
    S ← Q
    c ← 0
    tant que S ≠ [] et hd(S) = E faire
        c ← c + 1
        S ← tl(S)
    si c < d alors
        retourner chaîne(P ++ [E] ++ Q)
    F ← insérer(E, O)
    retourner insérer(chaîne(P ++ S), F)

additionner(A, B)
    T ← A
    tant que B ≠ O faire
        décomposer B en E · D
        T ← insérer(T, E)
        B ← D
    retourner T
```

La liste `Q` est conservée intacte pendant le parcours de `S`. Si le bloc n’est pas plein, l’insertion conserve le rangement et la borne des chiffres. Sinon, pour $e=V_b(E)$, les $b$ occurrences obtenues valent ensemble $b^{e+1}$. L’appel `insérer(E, O)` ajoute $b^0$ à l’exposant, et le dernier appel propage cette retenue après suppression du bloc plein.

La correction et la terminaison de `insérer` se prouvent par récurrence forte sur $V_b(T)$. En cas de retenue, $T$ contient $b^e$, strictement supérieur à $e$. Le premier appel porte donc sur un arbre de valeur moindre. La suppression du bloc diminue aussi strictement la valeur du premier argument du second appel. Le compteur $c$ ne dépasse jamais $d$ sur une entrée canonique. Les grandes valeurs ne servent qu’à la preuve.

Chaque tour de `additionner` transfère un terme du second arbre dans le premier en conservant la somme. **Le résultat est $T_b(m+n)$ avec pour seule addition numérique l’incrément d’un chiffre.**

### Q8

#### Solution

On distribue les produits des puissances, en parcourant chaque occurrence même si plusieurs sont égales.

```text
multiplier(A, B)
    T ← O
    pour chaque E dans liste(A) faire
        pour chaque F dans liste(B) faire
            G ← additionner(E, F)
            T ← insérer(T, G)
    retourner T
```

Si les deux exposants valent $e$ et $f$, leur produit de puissances vaut $b^{e+f}$. Q7 donne l’arbre de l’exposant somme, puis normalise l’insertion. Le résultat partiel est donc l’arbre canonique de la somme des produits déjà traités. Les parcours sont finis et un facteur nul laisse le résultat à $O$. **On obtient $T_b(mn)$ en opérant uniquement sur les arbres et sur des chiffres strictement inférieurs à $b$.**

## Partie 3 — Un ordre sur les arbres

On écrit $w(T)$ pour le mot des fils gauches rencontrés en descendant à droite. Le mot $w(O)$ est vide. On obtient $w(G\cdot D)$ en préfixant $w(D)$ par la lettre $G$. L’ordre $\succ$ compare ces mots dans l’ordre du dictionnaire, avec $\succ$ comme comparaison des lettres.

### Q1

#### Solution

L’irréflexivité se prouve par induction sur $T$. La feuille ne domine rien. Un nœud ne pourrait se dominer que si l’un de ses fils se dominait.

Pour la transitivité, supposons $A\succ B$ et $B\succ C$. Raisonnons par induction sur le triplet $(A,B,C)$ pour l’ordre de sous-arbres du sujet. Si $C=O$, le fait que $A$ soit composé suffit. Sinon, les trois arbres sont composés. Leurs fils gauches décroissent au sens large. Si l’une des comparaisons est stricte, une substitution ou l’induction sur les trois fils gauches donne $A_1\succ C_1$. Si les trois fils gauches sont égaux, l’induction sur les trois fils droits donne $A_2\succ C_2$. Dans les deux cas $A\succ C$.

**L’ordre est strict.** Il est aussi total, car pour deux arbres distincts la comparaison récursive des fils gauches puis, à égalité, des fils droits, finit par opposer une feuille à un nœud.

### Q2

#### Solution

Posons

$$
X_0=(O\cdot O)\cdot O.
$$

$$
X_{i+1}=O\cdot X_i.
$$

On a $X_0\succ X_1$ par comparaison des fils gauches. Préfixer les deux mots par $O$ conserve toute comparaison stricte, donc $X_i\succ X_{i+1}$ pour tout $i$. **Cette descente infinie exclut la bonne fondation sur $\mathcal A$.**

### Q3

#### Solution

Un couple ne se domine pas, par irréflexivité sur chaque facteur. Dans deux comparaisons strictes successives, les premières composantes décroissent au sens large. Si l’une des deux baisses est stricte, les premières composantes extrêmes sont strictement ordonnées. Sinon, la transitivité dans le second facteur conclut.

Dans une descente infinie, les baisses strictes de première composante ne peuvent être en nombre infini, car on en extrairait une descente infinie dans $A$. La première composante est donc finalement constante, ce qui impose ensuite une descente infinie dans $B$. Cette contradiction prouve que **le produit lexicographique est un ordre strict bien fondé**.

### Q4

#### Solution

Les mots d’une lettre reproduisent l’ordre de l’alphabet. La bonne fondation sur les mots décroissants implique donc celle de l’alphabet.

Réciproquement, supposons l’alphabet bien fondé et considérons les premières lettres possibles du premier mot d’une descente infinie dans $A^{\mathrm{dec}}$. Aucun mot d’une telle suite n’est vide. Si l’ensemble de ces lettres est non vide, il admet un élément minimal $a$, faute de quoi on pourrait y descendre indéfiniment. Parmi les descentes commençant ainsi, choisissons-en une dont le premier mot est de longueur minimale.

Les premières lettres décroissent au sens large. Chacune peut à son tour commencer une descente infinie en prenant une suite finale. Par minimalité de $a$, toutes sont donc égales à $a$. Effaçons cette lettre dans chaque mot. La suite reste strictement décroissante pour le dictionnaire, et aucun mot obtenu ne peut être vide. Sa première lettre est inférieure ou égale à $a$, puisque le mot initial était décroissant. Une lettre strictement inférieure contredit le choix de $a$, une lettre égale contredit le choix de la longueur.

**Les deux bonnes fondations sont équivalentes.**

### Q5

#### Solution

Un arbre ordonné correspond à un mot décroissant au sens large de lettres elles-mêmes ordonnées. Adjoignons la lettre minimale $O$ à la fin de son mot. L’arbre obtenu reste ordonné et domine strictement $A$ par prolongement propre.

Tout mot strictement supérieur à $w(A)$ en diffère d’abord par une lettre plus grande, ou le prolonge. Dans le premier cas, il domine encore le mot prolongé par $O$. Dans le second, sa première lettre supplémentaire vaut au moins $O$. Le prolongement proposé est donc minimal. En notation d’arbres,

$$
\boxed{s_\succ(O)=O\cdot O}
$$

$$
\boxed{s_\succ(G\cdot D)=G\cdot s_\succ(D)}.
$$

### Q6

#### Solution

On raisonne par induction structurelle sur la **borne $A$**, sans la supposer ordonnée. Si $A=O$, l’ensemble $\mathcal O_A$ est réduit à la feuille.

Soit $A=G\cdot D$. Prenons un arbre composé $B$ dans $\mathcal O_A$. La première lettre de $w(B)$ est au plus $G$. Les suivantes lui sont inférieures ou égales. Toutes sont ordonnées et appartiennent donc à $\mathcal O_G$. L’application $w$ envoie ainsi $\mathcal O_A$ dans les mots décroissants sur $\mathcal O_G$, feuille comprise.

Elle est injective, puisque la lecture inverse reconstitue les nœuds à partir du $O$ terminal. Elle conserve et reflète l’ordre par définition de $\succ$. L’induction donne la bonne fondation sur $\mathcal O_G$, et Q4 l’étend aux mots décroissants de cet alphabet. La restriction à l’image de $w$ prouve **la bonne fondation sur $\mathcal O_A$**.

### Q7

#### Solution

Toute descente infinie dans $\mathcal O$ de premier terme $A$ resterait entièrement dans $\mathcal O_A$ par transitivité. Q6 l’exclut. **L’ordre $\succ$ est bien fondé sur $\mathcal O$.**

### Q8

#### Solution

Fixons $b$ et raisonnons par récurrence forte sur $m$. Nous prouvons simultanément que $T_b(m)$ est ordonné et qu’il domine $T_b(n)$ pour tout $n<m$. L’initialisation en 0 découle de $T_b(0)=O$.

Soit $m=b^p+r$ avec $p$ maximal. Les deux fils $T_b(p)$ et $T_b(r)$ sont ordonnés par récurrence. Si le reste est positif, son exposant maximal $t$ est au plus $p$, car $r<m$. La récurrence donne $T_b(p)\succeq T_b(t)$, comme l’exige l’ordre des deux premières lettres. Si $r=0$, la condition est immédiate. Ainsi

$$
\boxed{T_b(m)\in\mathcal O}.
$$

Pour $n=0$, la comparaison est acquise. Si $0<n<m$, écrivons $n=b^q+s$ avec $q$ maximal. Alors $q\le p$. Si $q<p$, la récurrence départage les fils gauches en faveur de $m$. Si $q=p$, alors $s<r$ et la récurrence départage les fils droits dans le même sens. Dans les deux cas,

$$
\boxed{T_b(m)\succ T_b(n)}.
$$

### Q9

#### Solution

Un arbre ordonné est canonique en base $b$ si et seulement si, dans son mot et récursivement dans ceux de ses lettres, chaque bloc de lettres égales a longueur strictement inférieure à $b$. La nécessité vient des chiffres de l’écriture usuelle. Pour la réciproque, raisonnons par induction sur la taille. La feuille code 0. Les lettres d’un nœud sont canoniques par induction et leurs valeurs sont rangées par Q8. Les longueurs de blocs donnent donc des chiffres valides à des exposants distincts. La décomposition par puissances maximales reconstitue exactement le mot et ses lettres.

Cette condition est conservée quand la base augmente. Posons $A_k=T_k(g_k)$ et $u_k=V_{k+1}(A_k)$. On a donc

$$
T_{k+1}(u_k)=A_k.
$$

Tant que $g_k>0$, l’arbre est composé et $u_k>0$. Le terme suivant est $u_k-1$, donc Q8 en base $k+1$ donne

$$
A_k\succ A_{k+1}.
$$

Tous ces arbres sont ordonnés. Si les termes restaient positifs, on contredirait Q7. **Toute suite de Goodstein atteint 0.**

## Partie 4 — Un autre ordre sur les arbres

Pour alléger les comparaisons, on écrit $>_*$ pour $\blacktriangleright$ et $\ge_*$ pour sa version large. Pour deux nœuds $A$ et $B$, on conserve les numéros des clauses du sujet.

| Clause | Première condition | Seconde condition |
| --- | --- | --- |
| 1 | $A_1>_* B_1$ | $A>_* B_2$ |
| 2 | $A_1=B_1$ | $A_2>_* B_2$ |
| 3 | $A_2\ge_* B$ | Aucune |

### Q1

#### Solution

Tout nœud domine son fils droit, par la clause 3 ou par la règle de la feuille. Plus généralement, $A_2\ge_* X$ suffit pour que $A>_* X$.

**Transitivité.** Supposons $A>_* B$ et $B>_* C$. Procédons par induction sur la somme des tailles du triplet. Si $C=O$, la conclusion est immédiate. Sinon, les trois arbres sont des nœuds.

- Si la clause 3 vaut pour la première comparaison, l’égalité $A_2=B$ ou l’induction sur $(A_2,B,C)$ donne $A_2>_* C$, ce qui suffit.
- Dans les autres cas, $A>_* B_2$ par la clause 1 ou par la domination via le fils droit dans la clause 2. Si la seconde comparaison vérifie la clause 3, on conclut par $B_2=C$ ou par induction sur $(A,B_2,C)$.
- Restent les clauses 1 et 2 de part et d’autre. On a aussi $B>_* C_2$. L’induction sur $(A,B,C_2)$ donne $A>_* C_2$. Les fils gauches décroissent au sens large. Si l’une des comparaisons est stricte, une égalité ou l’induction sur les fils gauches donne $A_1>_* C_1$, puis la clause 1 conclut. Sinon, les deux comparaisons relèvent de la clause 2 et l’induction sur les fils droits donne $A_2>_* C_2$.

**Irréflexivité.** Raisonnons par induction sur $A$. La feuille ne domine rien. Pour un nœud, les clauses 1 et 2 appliquées à $A$ et lui-même contrediraient l’irréflexivité sur l’un des fils. La clause 3 imposerait $A_2>_* A$, l’égalité étant exclue par les tailles. Comme $A>_* A_2$, la transitivité donnerait $A_2>_* A_2$, impossible.

**Totalité.** Comparons deux arbres distincts par induction sur la somme de leurs tailles. Le cas d’une feuille est réglé. À fils gauches égaux, l’induction compare les fils droits et la clause 2 s’applique. Sinon, quitte à échanger les arbres, l’induction donne $A_1>_* B_1$. Comparons alors $A$ à $B_2$ par induction. Si $A>_* B_2$, la clause 1 donne $A>_* B$. Si $B_2\ge_* A$, la clause 3 donne $B>_* A$. Ainsi **$>_*$ est un ordre strict total**.

### Q2

#### Solution

Raisonnons par induction structurelle sur $X$. Pour tous $G,D$ tels que $G\ge_* X$, montrons que $G\cdot D>_* X$. Le cas $X=O$ est immédiat.

Écrivons maintenant $X=L\cdot R$. Pour la cible $L$, appliquons l’hypothèse au couple $(L,R)$. Elle donne $X>_* L$. De plus $X>_* R$ par Q1. Par transitivité, $G$ domine donc $L$ et $R$. L’hypothèse sur $R$ donne $G\cdot D>_* R$. La clause 1 conclut.

En prenant $X=G$, on obtient la domination du fils gauche. Celle du fils droit est déjà acquise. La transitivité le long du chemin jusqu’à un descendant donne **$A>_* B$ pour tout sous-arbre strict $B$ de $A$**.

### Q3

#### Solution

On utilise l’égalité structurelle des arbres. Les trois branches du test reproduisent les clauses de comparaison.

```text
domine(A, B)
    si A = O alors retourner faux
    si B = O alors retourner vrai
    décomposer A en G · D et B en L · R
    retourner (domine(G, L) et domine(A, R))
           ou (G = L et domine(D, R))
           ou (D = B ou domine(D, B))
```

Chaque appel remplace au moins un arbre par un fils sans augmenter l’autre. L’induction sur $|A|+|B|$ garantit la terminaison et l’exactitude du booléen **$A>_* B$**.

### Q4

#### Solution

Le candidat $O\cdot A$ domine $A$ par Q2. Montrons par induction sur $A$ que tout $B>_* A$ le majore. Écrivons $B=G\cdot D$.

Si $G\ne O$, la clause 1 donne $B>_* O\cdot A$. Si $G=O$, il suffit par la clause 2 ou par égalité que $D\ge_* A$. Cela vaut si $A=O$ ou si la clause 3 s’applique. Dans le cas restant, la clause 1 est impossible avec $G=O$. La clause 2 impose $A=O\cdot R$ et $D>_* R$. L’induction sur $R$ donne alors $D\ge_* O\cdot R$, comme voulu. Ainsi

$$
\boxed{s_*(A)=O\cdot A}.
$$

### Q5

#### Solution

Supposons qu’il existe une descente infinie. À chaque rang, choisissons un arbre de taille minimale parmi ceux qui prolongent le préfixe déjà fixé et permettent encore une descente infinie. Un tel minimum existe dans $\mathbb N$. Aucun $A_i$ ne peut être $O$ puisqu’il est suivi d’un terme strictement inférieur. Écrivons $A_i=L_i\cdot R_i$.

Tout fils de $A_i$ a une taille strictement moindre et, si $i>0$, il est dominé par $A_{i-1}$ d’après Q2 et la transitivité. **Aucun de ces fils ne peut donc commencer une descente infinie**, car elle pourrait remplacer la suite à partir du rang $i$.

La clause 3 est exclue entre $A_i$ et $A_{i+1}$. En effet, si $R_i\ge_* A_{i+1}$, on pourrait continuer après $R_i$ par $A_{i+2},A_{i+3},\ldots$. Par les deux autres clauses, les $L_i$ décroissent au sens large. Une infinité de baisses strictes fournirait une descente infinie commençant par un fils gauche. Les $L_i$ sont donc finalement constants. Dès lors seule la clause 2 s’applique et les $R_i$ décroissent strictement, ce qui donne une descente infinie commençant par un fils droit. Cette dernière contradiction prouve **la bonne fondation de $>_*$ sur $\mathcal A$**.

### Q6

#### Solution

Tout arbre ordonné composé $B=L\cdot R$ vérifie $B\succ R$. En effet, si $R=O$, c’est immédiat. Sinon, écrivons $R=U\cdot V$. On a $L\succeq U$ et, par induction structurelle sur $B$, $R\succ V$. On conclut en comparant les fils gauches puis, à égalité, les fils droits.

Supposons $A\succ B$ avec $A,B$ ordonnés. Raisonnons sur la somme de leurs tailles. Pour $B=O$, on a $A>_* B$. Si les fils gauches sont égaux, l’induction sur les fils droits permet d’appliquer la clause 2. Sinon $A_1\succ B_1$ et l’on a aussi $A\succ B_2$ par le résultat précédent et la transitivité. Les deux comparaisons portent sur des paires plus petites. Par induction puis par la clause 1, $A>_* B$. **L’inclusion qui laisse chaque arbre inchangé est strictement croissante.**

### Q7

#### Solution

Supposons qu’il existe une descente infinie pour $\succ$ dans $\mathcal O$. Elle serait aussi strictement décroissante pour $>_*$ dans $\mathcal A$ par Q6. Q5 l’interdit. On retrouve ainsi **la bonne fondation de $\succ$ sur $\mathcal O$**.

### Q8

#### Solution

Posons $N_0=O$ et $N_{j+1}=O\cdot N_j$. Pour $d$ entier naturel, définissons

$$
U_d=N_d\cdot O.
$$

$$
V_d=U_d\cdot O.
$$

Les trois arguments sont $V_0$, $V_1$ et $V_1\cdot O$. Dans les deux ordres, on identifie un arbre au mot de ses fils gauches le long de la branche droite. Nous allons établir, pour tout $d$,

$$
\psi(V_d)=U_{d+1}.
$$

**Principe.** Les segments considérés ci-dessous sont stricts, donc excluent leur borne. Il suffit de construire une bijection croissante entre les segments strictement sous les deux bornes. En l’étendant aux bornes, on obtient un isomorphisme qui coïncide avec $\psi$. En effet, un premier désaccord existerait par bonne fondation et totalité. Il est impossible en $O$ ou au successeur d’un point d’accord. Tout autre point est la borne supérieure de ses prédécesseurs stricts, car ceux-ci n’ont pas de plus grand élément. L’image des prédécesseurs par l’isomorphisme est exactement le segment sous l’image du point. Celle-ci en est donc la borne supérieure. La règle des bornes supérieures pour $\psi$ exclut ainsi le dernier cas.

**Segment dans le second ordre.** Le segment $X_d$ sous $U_{d+1}$ est l’ensemble des mots quelconques sur $N_0,\ldots,N_d$. En effet, sous $T\cdot O$ se trouvent exactement les mots dont toutes les lettres sont strictement sous $T$. La suffisance se prouve par induction sur la longueur, avec la clause 1. Pour la nécessité, une lettre au moins égale à $T$ ouvrirait un suffixe au moins égal à $T\cdot O$ par les clauses 1 ou 2, et le mot majore ce suffixe par Q2.

Enfin, les prédécesseurs stricts de $N_{d+1}$ sont exactement les $N_j$ d’indice au plus $d$ par Q4.

Pour $d>0$, séparons un mot $x$ en blocs aux occurrences de sa plus grande lettre autorisée $K=N_d$. S’il y a $r$ occurrences de cette lettre, on écrit

$$
x=P_0\,K\,P_1\,K\cdots K\,P_r.
$$

Pour $r=0$, le mot est son unique bloc $P_0$. Chaque bloc, éventuellement vide, appartient à $X_{d-1}$. **On compare d’abord $r$, puis les blocs de $P_r$ à $P_0$.**

En effet, un mot contenant $K$ domine tout mot sans $K$ par la propriété précédente appliquée à $K\cdot O$.

Comparons $P K x$ et $Q K y$, les préfixes $P,Q$ étant dépourvus de séparateurs. Si $x>_* y$, la clause 2 donne $Kx>_* Ky$. La clause 1 permet de préfixer successivement $Ky$ par les lettres de $Q$, de la dernière à la première, tout en gardant $Kx$ au-dessus. Q2 permet ensuite de préfixer $Kx$ par $P$.

Si $x=y$, on compare $P$ et $Q$. En effet, ajouter un suffixe commun préserve l’ordre par induction sur la somme des longueurs des préfixes. Face au préfixe vide, Q2 conclut. Sinon chaque clause reste vraie après ajout, par induction sur les comparaisons de queues et conservation des égalités. La totalité donne la réciproque. Par récurrence sur le nombre total de séparateurs, la comparaison des suffixes après le premier $K$ départage donc d’abord les nombres de séparateurs, puis les blocs de droite à gauche. Les blocs initiaux ne servent qu’en cas d’égalité des suffixes.

**Segment dans l’ordre du dictionnaire.** Notons $Y_d$ le segment sous $V_d$ dans $\mathcal O$. Il est formé des mots décroissants de lettres strictement sous $U_d$, par l’ordre du dictionnaire. Pour $d=0$, seuls les mots de lettres $O$ conviennent. Ainsi $Y_0$ et $X_0$ sont tous deux la suite des $N_j$ dans l’ordre des indices.

Pour $d>0$, chaque lettre sous $U_d$ est elle-même un mot décroissant sur $N_0,\ldots,N_{d-1}$, les premiers arbres ordonnés d’après la partie 3, Q5. En notant $L$ cette lettre, on a l’écriture unique

$$
L=N_{d-1}^{\,h}\,Z,
$$

où l’exposant indique une répétition et où $Z$ est strictement sous $U_{d-1}$. On compare ces lettres par $h$, puis par $Z$.

Regroupons dans un mot de $Y_d$ les résidus $Z$ de même indice $h$. Chaque groupe $G_h$ est un mot de $Y_{d-1}$. Posons $r$ égal au plus grand indice présent, avec $r=0$ pour le mot vide. Les groupes absents sont vides. On compare d’abord $r$, puis $G_r,\ldots,G_0$ dans cet ordre. En effet, une lettre supplémentaire dans un groupe l’emporte sur toutes les lettres du groupe suivant.

**Correspondance.** Supposons obtenue une bijection croissante de $X_{d-1}$ sur $Y_{d-1}$. On l’applique à chaque $P_h$ pour former $G_h$. La seule contrainte supplémentaire est que $G_r$ soit non vide si $r>0$. Dans ce cas, on compose pour ce seul groupe avec la bijection croissante de $Y_{d-1}$ sur sa partie non vide qui envoie $N_j$ sur $N_{j+1}$ et fixe tous les autres mots. Elle convient car les $N_j$ forment un segment initial, avec $N_0$ pour mot vide. Les deux règles de comparaison coïncident, et la reconstruction est unique dans les deux sens. Cela achève l’induction et justifie la formule pour $\psi(V_d)$.

**(a)** Pour $d=0$, on trouve

$$
\boxed{\psi((O\cdot O)\cdot O)=(O\cdot O)\cdot O}.
$$

**(b)** Pour $d=1$, on trouve

$$
\boxed{\psi(((O\cdot O)\cdot O)\cdot O)=(O\cdot(O\cdot O))\cdot O}.
$$

**(c)** La réunion des $X_d$ contient exactement les mots finis de lettres $N_j$. Les $N_j$ sont précisément les arbres sous $U_1$ pour $>_*$. Cette réunion est donc le segment strict sous $U_1\cdot O$, soit $V_1$.

Pour $\succ$, un mot strictement sous $V_1\cdot O$ a toutes ses lettres sous $V_1$. Ces lettres sont donc des mots décroissants finis de $N_j$. Leurs indices admettent une borne commune dans chaque arbre fini. On obtient donc exactement la réunion des $Y_d$.

Les suites $(U_{d+1})$ et $(V_d)$ sont strictement croissantes par comparaison de leurs fils gauches. Chaque arbre strictement sous la borne de la réunion est dépassé par un terme de la suite correspondante. On a donc les deux bornes supérieures

$$
\sup_*\{U_1,U_2,\ldots\}=V_1,
$$

$$
\sup_\succ\{V_0,V_1,\ldots\}=V_1\cdot O.
$$

La conservation des bornes supérieures par $\psi$ donne

$$
\boxed{\psi((((O\cdot O)\cdot O)\cdot O)\cdot O)=((O\cdot O)\cdot O)\cdot O}.
$$

## Partie 5 — Un ordre sur les mots

Les indices d’une sous-suite sont strictement croissants. Une suite est dite mauvaise si elle ne contient aucune paire $i<j$ telle que $x_i\le x_j$.

### Q1

#### Solution

**De (a) à (b).** L’ordre $>$ est sa propre extension, donc il est bien fondé. Supposons qu’il existe une antichaîne infinie et choisissons-y des éléments distincts $a_0,a_1,\ldots$. Définissons $R$ en conservant toutes les comparaisons de $>$. Pour chaque couple d’indices $i<j$, ajoutons toutes les comparaisons allant d’un majorant de $a_i$ à un minorant de $a_j$, égalité aux bornes comprise.

Aucune nouvelle comparaison ne peut relier un élément à lui-même, sinon $a_j\ge a_i$. Composer une ancienne comparaison et une nouvelle donne une nouvelle comparaison par transitivité de l’ordre large. Pour deux nouvelles comparaisons d’indices $(i,j)$ et $(k,l)$, le point intermédiaire impose $a_j\ge a_k$. L’antichaîne impose alors $j=k$. Le couple $(i,l)$ convient. L’extension est donc stricte et transitive, mais elle rend la suite des $a_i$ strictement décroissante. Cela contredit (a).

**De (b) à (d).** Pour deux indices $i<j$, distinguons trois cas selon que $x_i\le x_j$, que $x_i>x_j$ ou que les termes sont incomparables. Dans un ensemble infini d’indices, prenons le premier et gardons un ensemble infini d’indices suivants qui sont tous dans le même cas par rapport à lui. Répétons ce choix dans l’ensemble conservé. Chaque indice retenu a ainsi un même type de comparaison avec tous les indices choisis après lui. Un type revient infiniment souvent. En ne gardant que les indices de ce type, on obtient une sous-suite homogène. Une descente stricte et une antichaîne infinie étant exclues, cette sous-suite est faiblement croissante.

**De (d) à (c).** Les deux premiers termes de la sous-suite extraite donnent la paire voulue.

**De (c) à (a).** Dans une descente stricte infinie pour une extension de $>$, une paire croissante au sens large pour l’ordre initial donnerait soit une égalité, soit une comparaison stricte opposée à celle de l’extension. Les deux cas sont impossibles. Par (c), une telle descente n’existe pas.

**Les quatre propriétés sont équivalentes.**

### Q2

#### Solution

**Lecture des règles imprimées.** Il faut réserver la première règle aux mots non vides à gauche. Sinon, elle ferait dominer le mot vide par lui-même. Même avec cette précision, la deuxième règle exige que les suffixes soient strictement comparés. L’équivalence demandée est alors fausse pour le plus petit ordre strict prolongeant celui des lettres et satisfaisant ces règles.

En effet, sur l’alphabet $\mathbb N$ muni de l’ordre usuel, considérons l’ordre témoin suivant. Un mot domine un autre si sa longueur est plus grande ou si, à longueur positive égale, sa dernière lettre est strictement supérieure. C’est un ordre strict par comparaison lexicographique de la longueur puis de la dernière lettre. Il prolonge l’ordre des lettres. Préfixer deux mots strictement comparés conserve leur différence de longueur ou leur différence de dernière lettre. Préfixer seulement le plus grand au sens large le rend strictement plus long. Les trois règles sont donc satisfaites.

Or les mots de deux lettres $i\,0$ forment une antichaîne infinie dans cet ordre et, par inclusion, dans le plus petit ordre engendré. L’alphabet est pourtant bien ordonné au sens usuel, donc vérifie (b). **Les règles imprimées ne suffisent pas.**

**Équivalence avec la règle complétée.** Ajoutons la possibilité de comparer strictement $a\alpha$ à $b\alpha$ lorsque $a>_A b$. On obtient la partie stricte de l’ordre de plongement. On écrit $u\preceq_p v$ si les lettres de $u$ peuvent être associées, dans l’ordre et à des positions strictement croissantes, à des lettres de $v$ qui les majorent.

L’identité et la composition des injections donnent réflexivité et transitivité. Des plongements opposés imposent une même longueur, donc des injections identiques sur les positions, puis l’égalité des lettres. Pour retrouver les règles, on distingue si la première position de $v$ est sautée ou utilisée. Si elle est utilisée, la comparaison stricte vient des suffixes ou, à suffixes égaux, des premières lettres. Cette distinction réduit la longueur de $v$ et justifie par récurrence que les règles complétées engendrent exactement cet ordre strict.

Si les mots forment un bel ordre, on se restreint aux mots d’une lettre pour conclure sur $A$. Réciproquement, supposons que l’ordre sur $A$ soit un bel ordre au sens de Q1 et supposons qu’il existe une mauvaise suite de mots. Choisissons à chaque rang un mot de longueur minimale permettant, après le préfixe fixé, un prolongement infini mauvais. La suite obtenue est mauvaise, car chaque préfixe admet un tel prolongement.

Aucun mot n’est vide car le mot vide se plonge dans tous les suivants. Écrivons $u_i=a_i v_i$. Q1(d) fournit des indices strictement croissants $i_0,i_1,\ldots$ pour lesquels les $a_{i_j}$ croissent au sens large. Formons la suite

$$
S=(u_0,\ldots,u_{i_0-1},v_{i_0},v_{i_1},\ldots).
$$

Une bonne paire dans le préfixe en était déjà une auparavant. Un mot du préfixe qui se plonge dans $v_{i_j}$ se plonge aussi dans $u_{i_j}$. Enfin, un plongement entre deux suffixes dans l’ordre des indices se prolonge aux deux mots par association des premières lettres. Dans tous les cas, on contredirait le caractère mauvais de la suite initiale.

La nouvelle suite est donc mauvaise alors que son terme de rang $i_0$ est plus court. Cette contradiction prouve par Q1(c) que **l’ordre de plongement sur les mots est un bel ordre si et seulement si l’ordre de l’alphabet est un bel ordre**.

## Bilan

À partir de $g_3=83$, on obtient $g_{1000}>1000^{1000}$, bien que la suite finisse par atteindre 0. Le changement de base conserve l’arbre canonique, et la soustraction d’une unité le fait strictement décroître. Les deux ordres étudiés justifient cette terminaison. Le choix d’un contre-exemple de taille minimale à préfixe fixé sert aussi à établir le résultat sur les mots, avec la règle de comparaison complétée.
