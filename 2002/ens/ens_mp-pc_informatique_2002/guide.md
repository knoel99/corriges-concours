# ENS MP-PC — Informatique 2002 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures et comporte 29 questions réparties en cinq parties, chacune avec sa propre numérotation. Le fil conducteur est la terminaison. Pour prouver qu’un calcul s’arrête, on peut associer à chaque état une valeur qui décroît dans un ordre bien fondé. Les suites de Goodstein montrent l’intérêt de cette méthode quand les entiers calculés commencent par croître très vite.

- La partie 1 fixe le vocabulaire des ordres, des listes et des arbres binaires. La partie 2 construit l’écriture héréditaire en base, la traduit en arbres et effectue les opérations arithmétiques sur ces représentations.
- Les parties 3 et 4 construisent deux ordres. La troisième isole une classe d’arbres qui suffit pour les suites de Goodstein. La quatrième obtient un ordre bien fondé sur tous les arbres, à l’aide d’un argument de minimalité par la taille.
- La partie 5 est indépendante. Elle caractérise les beaux ordres et transpose la méthode de la suite minimale aux mots lorsque l’on utilise l’ordre de plongement.

En temps limité, traiter d’abord les questions de définition et de calcul exact des parties 1 et 2. Dans les parties 3 et 4, rédiger les cas de l’ordre sur un arbre composé avant d’aborder la bonne fondation. La partie 5 peut se travailler dès que les autres démonstrations deviennent longues, puisqu’elle dispose de ses propres définitions.

On note $O$ l’arbre réduit à une feuille, $A\cdot B$ l’arbre de fils gauche $A$ et droit $B$, et $|A|$ son nombre de nœuds internes. On suppose toujours $b\ge 2$ pour une base $b$. Les versions larges des ordres stricts incluent l’égalité.

## Partie 1 — Introduction

L’irréflexivité et la transitivité suffisent pour exclure un aller-retour dans un ordre strict. Sur les listes, la longueur est une mesure naturelle pour justifier une boucle qui dépile un élément à chaque tour.

### Q1

> [!INDICATION]
> Appliquer la transitivité à deux comparaisons de sens opposés. Examiner ensuite la comparaison d’un élément avec lui-même.

#### Solution

Si $xRy$ et $yRx$, la transitivité fournit $xRx$, en contradiction avec l’irréflexivité. **Un ordre strict est donc asymétrique**, ce qui donne l’antisymétrie demandée. Pour vérifier l’antisymétrie de sa version large, supposons que $x$ et $y$ soient comparables dans les deux sens. Si $x\ne y$, les deux comparaisons sont strictes et l’on retombe sur la contradiction. On a donc $x=y$.

> [!METHODE]
> Une boucle de comparaisons strictes, même avec plus de deux termes, se contracte par transitivité en une comparaison stricte d’un élément avec lui-même.

### Q2

> [!INDICATION]
> Au lieu de rappeler récursivement $R$, réutiliser ses deux arguments comme état d’une boucle. Observer de quel côté l’arbre de tête est greffé.

#### Solution

```text
fonction R(A, l) :
    tant que l est non vide :
        B ← hd(l)
        A ← B · A
        l ← tl(l)
    retourner A
```

Soient $A_0$ et $l_0$ les arguments initiaux. L’invariant au début d’un tour est que $R(A,l)$ a la même valeur que $R(A_0,l_0)$. Il est vrai au départ. Quand $l$ est de la forme $B::l'$, la seconde équation de définition identifie la valeur avant le tour à $R(B\cdot A,l')$, qui est celle de l’état après le tour. La longueur de $l$ baisse d’une unité par tour, donc la boucle s’arrête. La première équation de définition donne la valeur de retour lorsque $l$ est vide.

Par exemple, avec la liste $[B;C]$, le premier tour construit $B\cdot A_0$ et le second construit $C\cdot(B\cdot A_0)$. Cette orientation explique comment `renv`, qui prend $A_0=O$, remet dans l’ordre les résultats empilés en tête dans la figure 1.

> [!PIEGE]
> Conserver les parenthèses et l’orientation des greffes. Dans un arbre binaire, déplacer un nœud d’un fils à l’autre change l’arbre.

## Partie 2 — Décomposition complète d’un nombre dans une base et suites de Goodstein

Une écriture usuelle en base $b$ décompose un entier en somme de puissances de $b$ munies de chiffres. Ici, chaque chiffre est remplacé par autant d’occurrences de la puissance, et les exposants sont à leur tour décomposés. Ces deux opérations expliquent le rôle des deux branches de l’arbre. La branche gauche code un exposant et la branche droite le reste de la somme.

On prend une base entière $b\ge 2$. Pour $n>0$, la fonction `dec1(b,n)` choisit l’exposant maximal $p$ tel que $b^p\le n$, puis renvoie cet exposant et le reste $n-b^p$. On note $T_b(n)$ l’arbre `arbre(b,n)`.

### Q1

> [!INDICATION]
> Retirer la plus grande puissance de 3 possible, puis répéter sur le reste. Soumettre aussi chaque exposant à la même règle.

#### Solution

En base 3, le premier terme de 4 est $3^1$ et il reste 1. L’exposant 1 est lui-même $3^0$. Les décompositions complètes sont donc

$$
\boxed{4=3^{3^0}+3^0}
$$

$$
\boxed{83=3^{\,3^{3^0}+3^0}+3^0+3^0}
$$

> [!METHODE]
> Dans une décomposition complète, chaque coefficient s’exprime par répétition. Un coefficient 2 apparaît comme deux termes identiques. Les exposants 1 sont eux aussi remplacés par leur décomposition.

### Q2

> [!INDICATION]
> Appliquer une récurrence forte aux deux arguments de la décomposition. Justifier que l’exposant et le reste sont tous deux strictement inférieurs au nombre de départ.

#### Solution

On raisonne par récurrence forte sur $n$. Le nombre 0 est déjà sous la forme voulue. Pour $n>0$, écrivons $n=b^p+q$ avec $(p,q)=\operatorname{dec1}(b,n)$. On a $b^p\ge 2^p\ge p+1$, donc $p<n$. De plus, $0\le q<n$. Par hypothèse de récurrence, $p$ et $q$ s’expriment entièrement avec la base $b$, le nombre 0, l’addition et l’exponentiation. Substituer ces expressions dans $b^p+q$ donne **une expression complète de $n$ sans autre constante ni opération**.

L’inégalité $2^p\ge p+1$ se démontre par récurrence en partant de $p=0$. Elle fournit l’argument de terminaison utile à la définition récursive de Q3. Il ne suffirait pas de montrer que seul le reste $q$ diminue.

Avec l’exponentiation entière définie par le produit vide, on a $0^0=1$. Pour une base fixée, remplacer $b$ par la somme de $b$ copies de $0^0$ donne alors une expression dont l’unique constante est 0.


### Q3

> [!INDICATION]
> Lire séparément le premier exposant et le reste. Construire les quatre arbres dans un ordre qui permet de réutiliser les résultats précédents.

#### Solution

Pour toute base $b\ge2$, les arbres demandés sont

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

La définition formelle de `arbre` est

$$
T_b(0)=O
$$

Pour $n>0$, si $(p,q)=\operatorname{dec1}(b,n)$, elle donne

$$
\boxed{T_b(n)=T_b(p)\cdot T_b(q)}
$$

La décroissance des deux arguments, prouvée en Q2, garantit que la définition atteint ses cas de base.

> [!PIEGE]
> Le point est un constructeur de nœuds ordonnés. La forme des arbres dépend du parenthésage et de la place des sous-arbres. Pour $b+1$, le premier sous-arbre est celui de l’exposant 1, et l’autre est celui du reste 1.

### Q4

> [!INDICATION]
> Interpréter un élément de la pile comme un calcul suspendu. À chaque empilement, répartir une quantité mesurant le travail restant entre l’exposant à calculer et le reste à reprendre.

#### Solution

`pile` est une liste de couples formés d’un naturel et d’une liste d’arbres. `courant` est un tel couple. Sa seconde composante, `liste_res`, est une liste d’arbres.

Dans le traitement d’un naturel, on retire successivement ses puissances maximales. L’état courant $(k,L)$ conserve le reste $k$ à traiter et, dans $L$, les arbres des exposants déjà traités dans cet appel, du plus récent au plus ancien. Une décomposition $k=b^m+r$ suspend l’appel en empilant $(r,L)$ et lance le calcul de $T_b(m)$ avec une liste vide. Quand le reste courant vaut 0, `renv(L)` reconstruit l’arbre de l’appel qui vient de se terminer, car `renv` replace les arbres de $L$ dans leur ordre initial le long de la branche droite. Le dépilement ajoute cet arbre en tête de la liste du calcul suspendu.

Le cadre d’arrêt $(0,[\,])$, placé au fond de la pile à l’initialisation, attend le résultat du calcul complet. Quand ce cadre est dépilé, **`courant` vaut $(0,[T_b(n)])$**, y compris pour $n=0$. Le résultat est la tête de cette liste.

Pour la terminaison, on somme les poids $2k+1$ des premières composantes du courant et de tous les cadres dans la pile. Une décomposition remplace le poids $2k+1$ par les poids $2m+1$ et $2r+1$. Comme $m+r<k$, la somme diminue d’au moins 1. Un dépilement retire le poids $1$ du courant de reste nul et transfère le poids du cadre dépilé au courant. Ce variant naturel décroît à chaque tour.

Pour lire la figure sur un cas simple, prenons $n=1$. La première décomposition laisse un reste nul au niveau initial et lance le calcul de l’exposant 0. Le premier dépilement remet le résultat $O$ dans la liste du niveau initial. Le second dépilement trouve cette liste égale à $[O]$, que `renv` transforme en $O\cdot O$ avant de l’ajouter à la liste du cadre d’arrêt.

> [!METHODE]
> Le variant pondère à la fois le nombre de travaux en suspens et la somme de leurs arguments. La partie constante 1 permet de mesurer aussi le dépilement d’un calcul dont le reste vaut zéro.

### Q5

> [!INDICATION]
> Associer la feuille O au cas de base. Au nœud interne, utiliser le résultat du fils gauche comme exposant et celui du fils droit comme reste.

#### Solution

```text
erbra(b, A) :
    si A = O :
        retourner 0
    sinon, écrire A = G · D :
        retourner b ^ erbra(b, G) + erbra(b, D)
```

Par récurrence sur $n$, le cas $n=0$ est immédiat. Pour $n>0$, appliqué à $T_b(n)=T_b(p)\cdot T_b(q)$, l’algorithme renvoie $b^p+q$ par les hypothèses de récurrence sur $p$ et $q$. Il renvoie donc $n$.

Un arbre de taille $t$ possède $t$ nœuds internes et $t+1$ feuilles. Le parcours effectue un appel par nœud ou feuille. Dans le modèle où l’addition et l’exponentiation coûtent un temps constant, le temps d’exécution est **$\Theta(t+1)$**.

On peut retrouver le comptage en partant de la feuille, qui a une feuille et zéro nœud interne. Assembler deux arbres par une nouvelle racine additionne leurs nombres de feuilles et ajoute un nœud interne. Le modèle de coût posé dans la question écarte le coût de la représentation des entiers, qui peuvent devenir très grands quand la valeur d’un sous-arbre sert d’exposant.

### Q6

> [!INDICATION]
> Pour remonter d’un rang, ajouter 1, puis examiner si le remplacement inverse de la base donne une écriture canonique. Pour la borne, chercher à conserver au fil des rangs un terme dominant et un reste dont la valeur amortit les soustractions.

#### Solution

Posons $F_{b,c}(n)=\operatorname{erbra}(c,T_b(n))$ pour $c\ge b$. Vérifions que $F_{b,c}$ est strictement croissante et que le changement de base laisse l’arbre canonique. Le long de la branche droite, les exposants sont décroissants au sens large et chaque exposant figure au plus $b-1$ fois, par maximalité des puissances retirées. Ce sont les chiffres usuels de $n$ en base $b$, écrits par répétition. Par récurrence forte sur une borne commune des entiers traités, l’ordre strict des exposants, tous inférieurs aux nombres positifs qu’ils décomposent, est préservé par $F_{b,c}$. Leurs arbres restent canoniques par la même hypothèse. Les chiffres, inférieurs à $c$, forment donc une écriture valide en base $c$. Pour deux nombres distincts, le plus grand exposant dont les chiffres diffèrent décide de leur ordre avant comme après le changement de base. Le cas de départ, réduit à 0, est immédiat. De plus, $F_{b,c}(n)\ge n$ par induction sur l’arbre, car $c\ge b$ et les additions et puissances sont croissantes au sens large dans leurs arguments sur ces bases.

Le passage de 2 à 3 remplace $2^{2+1}+2$ par $3^{3+1}+3$, soit $84$. L’injectivité de $F_{2,3}$ donne l’unique antécédent recherché.

$$
\boxed{g_2=10}
$$

L’écriture de $g_3$ trouvée en Q1 donne

$$
g_4=4^{4+1}+2-1
$$

$$
\boxed{g_4=1025}
$$

Un nouveau changement donne $g_5=5^6$, soit $15625$.

Pour $5\le k\le1000$, posons $r_k=1005-k$. Alors $0<r_k<k^k$ et $g_5\ge5^5+r_5$. Si $g_k\ge k^k+r_k$, l’écriture en base $k$ de $k^k+r_k$ a pour premier terme $k^k$, avec reste $r_k$. L’exposant $k$ devient $k+1$ au changement de base. Par croissance de $F_{k,k+1}$ et par $F_{k,k+1}(r_k)\ge r_k$, on obtient

$$
g_{k+1}\ge(k+1)^{k+1}+r_k-1
$$

Comme $r_{k+1}=r_k-1$, le minorant se propage jusqu’à l’indice 1000. En particulier,

$$
\boxed{g_{1000}\ge1000^{1000}+5}
$$

> [!METHODE]
> Pour comparer deux écritures dans une base $c$, la contribution du premier chiffre qui diffère domine tous les chiffres de poids inférieur. À l’exposant $j$, un écart d’au moins $c^j$ ne peut être comblé par les chiffres d’exposants inférieurs, dont la contribution maximale est $c^j-1$.

Le rang 5 est pratique parce qu’il fournit déjà un surplus de $5^6-5^5=12500$ au-dessus de $5^5$. On en réserve seulement 1000. Une fois le terme $k^k$ isolé, sa réécriture produit directement $(k+1)^{k+1}$. Le reste $r_k<k^k$ assure que l’addition du surplus laisse intact le terme de tête avant le passage de base. Il suffit alors de suivre la perte d’une unité à chaque rang.

### Q7

> [!INDICATION]
> Lire les exposants et leurs multiplicités dans les branches droites. Représenter une retenue par un nouvel arbre d’exposant, puis chercher où l’insérer dans la liste complète.

#### Solution

Un premier algorithme calcule les deux valeurs avec `erbra`, les additionne dans $\mathbb N$, puis applique `arbre` à leur somme.

Pour éviter les grands entiers, on manipule la liste des arbres d’exposants lue le long de la branche droite. L’arbre $O$ donne la liste vide. Inversement, pour reconstruire un arbre à partir d’une liste, on associe les produits binaires à droite et on termine par $O$. Dans un arbre canonique, la liste est décroissante et chaque bloc d’arbres égaux a au plus $b-1$ éléments.

On compare deux arbres d’exposants sans calculer leur valeur. On place $O$ en premier. Pour deux arbres non réduits à $O$, on compare récursivement les fils gauches, puis les fils droits si les fils gauches sont égaux. Sur des arbres canoniques, un exposant maximal plus grand implique une valeur plus grande, car la valeur d’un arbre d’exposant maximal $p$ appartient à $[b^p,b^{p+1}[$. Si les exposants maximaux coïncident, la comparaison se ramène aux restes. Une induction sur la somme des tailles des arbres justifie donc le résultat du comparateur.

L’opération `insérer(T,E)` ajoute à $T$ un terme dont l’exposant est représenté par l’arbre canonique $E$.

```text
insérer(T, E) :
    séparer la liste de T en trois listes consécutives P, C, S,
        d'exposants plus grands que E, égaux à E et plus petits que E
    si le nombre d'éléments de C est inférieur au chiffre maximal :
        retourner l'arbre de la concaténation P, [E], C, S
    F ← insérer(E, O)
    R ← l'arbre de la concaténation de P avec S
    retourner insérer(R, F)
```

Le chiffre maximal $b-1$ est fourni comme constante de la base. On compte les éléments de $C$ par incréments de 1 d’un chiffre initialement nul. Ce compteur reste compris entre 0 et $b-1$.

Si $C$ est plein, l’ajout de la nouvelle occurrence crée $b$ copies d’une puissance $b^e$. Leur somme vaut $b^{e+1}$, où $e$ est la valeur de $E$. La retenue $F$ est bien l’arbre de $e+1$, puisque $O$ est l’arbre de l’exposant zéro. Les deux appels récursifs ont un premier argument de valeur strictement inférieure à celle de $T$. En effet, enlever le bloc plein retire une somme positive, et $T$ contient au moins un terme $b^e$ avec $b^e>e$. Une récurrence sur la valeur du premier argument prouve ainsi la terminaison et la correction de `insérer`, notamment la conservation de l’écriture canonique.

**Pour additionner deux arbres**, on part du premier et on y insère successivement, avec multiplicité, tous les arbres d’exposants du second. La seule addition numérique requise par cette méthode est un incrément de chiffre.

En base 2, l’insertion de l’exposant zéro dans l’arbre de 3 illustre la retenue en cascade. Les exposants initiaux représentent 1 et 0. Le bloc d’exposant 0 est plein, donc l’insertion le retire et engendre un terme d’exposant 1, déjà présent. La deuxième retenue engendre l’exposant 2. On obtient finalement le seul terme de l’écriture de 4.

> [!PIEGE]
> Une retenue peut modifier un bloc d’exposant supérieur déjà parcouru. Dans `insérer`, on relance le calcul sur la concaténation de tout ce qui reste de l’arbre, préfixe compris.

### Q8

> [!INDICATION]
> Développer le produit comme si les arbres représentaient des sommes de monômes. Identifier l’opération à effectuer sur les deux arbres d’exposants puis sur l’accumulateur.

#### Solution

On distribue le produit des deux sommes de puissances. Pour chaque couple d’occurrences $E$ et $F$ dans les listes des deux arbres, on construit l’arbre de l’exposant somme en appelant `additionner`, l’algorithme borné de Q7. On insère alors cet exposant dans le résultat, initialement $O$.

```text
multiplier(T, U) :
    résultat ← O
    pour E dans la liste de T :
        pour F dans la liste de U :
            résultat ← insérer(résultat, additionner(E, F))
    retourner résultat
```

L’invariant est que le résultat représente exactement la somme des produits des occurrences déjà appariées. Chaque itération applique $b^e b^f=b^{e+f}$, puis normalise par `insérer`. Les deux listes sont finies. Si l’une d’elles est vide, le résultat est $O$. **L’arbre renvoyé est $T_b(mn)$**, avec les mêmes opérations bornées qu’en Q7.

En base 2, pour multiplier 3 par lui-même, on parcourt deux fois la liste des exposants 1 et 0. Les quatre exposants sommes sont 2, 1, 1 et 0. La première normalisation remplace les deux termes d’exposant 1 par un terme d’exposant 2. Une nouvelle retenue remplace les deux termes d’exposant 2 par un terme d’exposant 3. Cela laisse les exposants 3 et 0, ceux de l’écriture de 9.

## Partie 3 — Un ordre sur les arbres

On commence par tester si la comparaison lexicographique définit un ordre bien fondé sur tous les arbres. Le contre-exemple de Q2 conduit à imposer une condition sur les fils gauches. Cette condition s’applique automatiquement aux arbres produits par la décomposition complète et permet de suivre une suite de Goodstein malgré le changement de base.

**Rappel de cours.** Pour montrer qu’un ordre strict est bien fondé, on exclut toute suite infinie strictement décroissante. On peut alors raisonner par induction bien fondée. Si l’on peut établir une propriété en un élément en la supposant vraie pour tous les éléments strictement inférieurs, elle vaut partout. En effet, un contre-exemple aurait un autre contre-exemple strictement inférieur, et l’on pourrait répéter cette construction indéfiniment.

### Q1

> [!INDICATION]
> Comparer un nœud avec lui-même ramène la question à ses fils. Pour la transitivité, faire une induction sur le triplet d’arbres et regarder en priorité les trois fils gauches.

#### Solution

L’arbre $O$ ne domine aucun arbre. Pour un nœud, l’irréflexivité résulte par induction structurelle de celle des deux fils, car se dominer soi-même exigerait qu’un des fils se domine lui-même.

Pour la transitivité, supposons $A\succ B$ et $B\succ C$, et faisons une induction structurelle sur $(A,B,C)$. Si $C=O$, alors $A\ne O$ et $A\succ C$. Sinon, les trois arbres sont des nœuds. Leurs fils gauches sont successivement décroissants au sens large. Si l’une des deux comparaisons est stricte, le fils gauche de $A$ domine celui de $C$, par substitution d’une égalité ou par l’hypothèse d’induction sur les trois fils gauches. Si les trois fils gauches sont égaux, l’hypothèse d’induction sur les trois fils droits donne la comparaison stricte des extrémités. **Dans chaque cas, $A\succ C$.**

**Induction sur plusieurs variables.** Ici, les trois premiers fils forment un triplet strictement plus petit, de même que les trois seconds fils. On peut aussi prendre comme paramètre de récurrence la somme des tailles des trois arbres. Choisir cette induction dès le départ permet d’utiliser l’hypothèse sur les fils de chacun des trois arbres.

### Q2

> [!INDICATION]
> Construire une première comparaison stricte, puis chercher une transformation simple qui conserve le sens de cette comparaison. Elle peut consister à mettre les deux arbres à droite d’un même nœud.

#### Solution

Posons $X_0=(O\cdot O)\cdot O$, puis $X_{i+1}=O\cdot X_i$. La comparaison des fils gauches donne $X_0\succ X_1$. Les arbres $X_{i+1}$ et $X_{i+2}$ ont le même fils gauche $O$. Leurs fils droits sont respectivement $X_i$ et $X_{i+1}$. Ainsi la comparaison $X_i\succ X_{i+1}$ entraîne $X_{i+1}\succ X_{i+2}$. **La suite $(X_i)_{i\ge 0}$ est infinie et strictement décroissante.**

> [!METHODE]
> Si une opération conserve les comparaisons strictes, une seule inégalité de la forme $X_0\succ f(X_0)$ suffit à lancer une descente en itérant $f$. Ici, l’opération ajoute un nœud dont le fils gauche est $O$.

### Q3

> [!INDICATION]
> Observer les premières composantes d’une suite supposée strictement décroissante. À quoi se réduit la comparaison une fois ces composantes stationnaires ?

#### Solution

L’ordre proposé est lexicographique. L’irréflexivité suit de celle des deux ordres. Dans une chaîne de deux comparaisons strictes de couples, les premières composantes décroissent au sens large. Si au moins une de leurs comparaisons est stricte, la première composante initiale domine la finale. Si elles sont toutes égales, les secondes composantes décroissent strictement, et leur transitivité départage les deux couples extrêmes.

Dans une suite strictement décroissante de couples, la suite des premières composantes ne peut connaître une infinité de diminutions strictes, qui donneraient une suite strictement décroissante dans $A$. Elle est donc stationnaire à partir d’un certain rang. À partir de ce rang, les secondes composantes décroissent strictement dans $B$. Cela contredit la bonne fondation de $B$. **L’ordre produit est strict et bien fondé.**

> [!METHODE]
> Si la première composante change strictement aux indices $i_0<i_1<\cdots$, prendre les premières composantes juste avant ces changements. Entre deux indices choisis, il y a au moins une diminution stricte et aucune augmentation, ce qui donne la descente interdite. Cet argument n’utilise que la transitivité et vaut pour un ordre partiel.

### Q4

> [!INDICATION]
> Pour un sens, se limiter aux mots de longueur un. Dans l’autre sens, chercher une induction bien fondée sur la première lettre d’une descente supposée infinie.

> [!INDICATION]
> Que peut-on dire d’une descente qui commence toujours par la même lettre ? Compter la longueur du bloc de tête, puis l’enlever lorsqu’elle se stabilise.

#### Solution

L’ordre du dictionnaire est strict. L’irréflexivité découle de la définition et la transitivité s’obtient en comparant les premières lettres, puis en appliquant le même raisonnement aux suffixes si les trois lettres initiales sont égales. Le mot vide est minimum. Si l’ordre sur $A^{\mathrm{dec}}$ est bien fondé, sa restriction aux mots d’une lettre l’est et reproduit l’ordre sur $A$.

Réciproquement, supposons l’ordre sur $A$ bien fondé. Par induction bien fondée sur $a\in A$, montrons qu’aucune suite strictement décroissante de mots de $A^{\mathrm{dec}}$ ne commence par un mot de tête $a$. Supposons les cas de toutes les lettres strictement inférieures à $a$ acquis. Dans une telle suite infinie, chaque mot serait non vide et les premières lettres décroîtraient au sens large. Si l’une était strictement inférieure à $a$, la queue de la suite contredirait un cas acquis. Toutes les premières lettres seraient donc $a$.

Écrivons les mots sous la forme $a^{k_i}v_i$, où $k_i\ge 1$ et où $v_i$ est vide ou commence par une lettre strictement inférieure à $a$. Les entiers $k_i$ décroissent au sens large. En effet, à la première position suivant le bloc initial du mot qui a le moins de $a$, ce mot s’arrête ou porte une lettre inférieure à $a$. Les $k_i$ se stabilisent donc. Après suppression de ce préfixe commun, les suffixes forment encore une suite infinie strictement décroissante. Son premier mot est non vide et commence par une lettre strictement inférieure à $a$, ce qui contredit l’hypothèse d’induction. **L’ordre sur les mots décroissants est bien fondé.**

**Pourquoi prendre des mots décroissants ?** Dès qu’une lettre du suffixe diffère de la tête $a$, elle est strictement inférieure à $a$. Ce fait garantit à la fois la décroissance au sens large du nombre de $a$ initiaux et la possibilité d’appliquer l’induction au suffixe qui reste.

> [!PIEGE]
> L’ordre du dictionnaire sur tous les mots peut avoir une descente infinie même sur un alphabet fini. Sur deux lettres $0<1$, les mots $1$, $01$, $001$ et leurs prolongements du même type donnent une descente. Le passage de $0$ à $1$ dans ces mots viole précisément la condition imposée dans la question.

### Q5

> [!INDICATION]
> Lire les nœuds le long de la chaîne des fils droits en notant les fils gauches. Partir de la liste ainsi obtenue et chercher sa plus petite extension stricte.

#### Solution

Tout arbre s’écrit de manière unique comme une chaîne de fils droits, terminée par $O$. À cette chaîne est associée la liste des fils gauches rencontrés en chemin, de la racine au dernier nœud. La liste associée à $O$ est vide. La comparaison $\succ$ correspond exactement à l’ordre du dictionnaire sur ces listes, par la définition de $\succ$. L’ordre sur les arbres est total par comparaison récursive des fils, en commençant par la gauche.

Le successeur de $A$ s’obtient en ajoutant $O$ à la fin de sa liste de fils gauches. Le résultat est strictement plus grand puisque la liste de $A$ en est un préfixe propre. Si un arbre $B$ est strictement plus grand que $A$, soit sa liste diverge de celle de $A$ par un terme strictement supérieur avant la fin de cette dernière, soit elle la prolonge. Dans le premier cas, $B$ domine aussi le candidat. Dans le second, le premier terme ajouté est supérieur ou égal à $O$, donc $B$ domine le candidat ou lui est égal.

Lorsque $A$ est ordonné, ses fils gauches sont ordonnés et forment une liste décroissante. L’ajout final de $O$ préserve ces propriétés. Ce successeur vaut donc dans l’ensemble de tous les arbres et dans celui des arbres ordonnés. Il s’écrit récursivement

$$
s_{\succ}(O)=O\cdot O.
$$

$$
s_{\succ}(U\cdot V)=U\cdot s_{\succ}(V).
$$

**Exemple.** La liste de $(O\cdot O)\cdot O$ a pour seul terme l’arbre $O\cdot O$. Ajouter le terme $O$ à sa fin donne la liste de $(O\cdot O)\cdot(O\cdot O)$. L’opération ajoute donc un nœud à l’extrémité droite de l’arbre.

### Q6

> [!INDICATION]
> Faire l’induction structurelle sur la borne $A$. Si $A$ est un nœud, chercher une borne commune pour tous les fils gauches rencontrés sur les chaînes droites des arbres sous $A$.

> [!INDICATION]
> Déterminer dans quel intervalle déjà connu comme bien fondé se trouvent ces fils gauches. Utiliser cet intervalle comme alphabet dans Q4.

#### Solution

Montrons la propriété par induction structurelle sur $A$, qui peut être un arbre quelconque. Si $A=O$, l’ensemble $\mathcal O_A$ se réduit à $\{O\}$. Si $A=L\cdot R$, l’hypothèse d’induction donne la bonne fondation de $\mathcal O_L$. Prenons un arbre non vide $B\in\mathcal O_A$. Comme $B\preceq A$, le premier fils gauche de sa chaîne droite est inférieur ou égal à $L$. Tous les fils gauches rencontrés ensuite sont inférieurs ou égaux au premier, et chacun est ordonné. Ils appartiennent donc à $\mathcal O_L$.

L’application qui lit la liste des fils gauches sur la chaîne droite est injective, avec reconstruction de la chaîne en partant du $O$ terminal. Elle conserve et reflète la comparaison stricte, comme en Q5. Elle est donc un isomorphisme de $\mathcal O_A$ sur son image dans les mots décroissants sur l’alphabet $\mathcal O_L$. La bonne fondation de cet ensemble de mots résulte de Q4. **Sa restriction à l’image donne la bonne fondation de $\mathcal O_A$.**

> [!METHODE]
> Pour hériter de la bonne fondation, il suffit d’identifier l’ensemble étudié à un sous-ensemble d’un ordre bien fondé. Ici, la comparaison avec $A$ peut imposer des contraintes sur le suffixe des mots quand le premier terme vaut $L$. La preuve n’a besoin que de la borne commune sur les lettres.

### Q7

> [!INDICATION]
> Dans quel intervalle se trouveraient tous les termes d’une descente commençant à $A_0$ ?

#### Solution

Toute suite strictement décroissante d’arbres ordonnés à partir de $A_0$ resterait dans $\mathcal O_{A_0}$, par transitivité. Cet ensemble est bien fondé d’après Q6. **L’ordre $\succ$ est bien fondé sur $\mathcal O$.**

Une descente entière est bornée par son premier terme. On peut donc passer de la bonne fondation de chaque intervalle initial à celle de leur réunion sans imposer une borne commune à tous les arbres.

### Q8

> [!INDICATION]
> Les deux propriétés se démontrent ensemble. La récurrence forte donne accès à la comparaison des arbres des exposants et des restes.

> [!INDICATION]
> Pour les deux propriétés, comparer d’abord les exposants maximaux. Quand ils coïncident, déterminer comment sont ordonnés les restes.

#### Solution

Fixons une base $b\ge 2$ et posons $T(n)=\operatorname{arbre}(b,n)$. Nous démontrons simultanément, par récurrence forte sur $m$, que $T(m)$ est ordonné et domine $T(n)$ pour tout $n<m$. Le cas $m=0$ découle de $T(0)=O$.

Pour $m>0$, écrivons $m=b^p+r$ avec $p$ maximal. Comme $b^p\ge p+1$, on a $p<m$ et $r<m$. Les deux fils $T(p)$ et $T(r)$ sont donc ordonnés. Si $r>0$, son exposant maximal $q$ vérifie $q\le p$, puisque $r<m<b^{p+1}$. La récurrence donne $T(p)\succeq T(q)$, ce qui rend le nœud $T(m)$ ordonné. Si $r=0$, son fils droit est $O$ et l’ordre du nœud suit de celui de $T(p)$.

Pour la comparaison, $T(m)\succ T(0)$ par définition. Si $0<n<m$, écrivons $n=b^q+s$ avec $q$ maximal. On a $q\le p$. Si $q<p$, la récurrence donne $T(p)\succ T(q)$. Si $q=p$, alors $r>s$ et la récurrence donne $T(r)\succ T(s)$. **Dans les deux cas, la comparaison lexicographique donne $T(m)\succ T(n)$.**

**D’où vient la récurrence forte ?** À chaque nœud, l’exposant maximal et le reste sont inférieurs au nombre représenté, mais ils peuvent être très éloignés de lui. La majoration de l’exposant suit de $b^p\ge 2^p$, puis de $2^p\ge p+1$, que l’on obtient par récurrence élémentaire. Le reste est strictement inférieur au nombre puisque l’on a retiré une puissance positive.

### Q9

> [!INDICATION]
> Suivre la suite des arbres en évaluant chaque étape dans la base où se fait la soustraction. Qu’est-ce qui garantit que le même arbre est encore canonique après le changement de base ?

> [!INDICATION]
> Dans l’écriture où chaque puissance apparaît une fois par unité de son chiffre, la canonicité impose à la fois l’ordre des exposants et une borne sur chaque multiplicité. Étudier séparément ces deux contraintes en passant à une base plus grande.

#### Solution

Soient deux bases $b<c$. Un arbre canonique en base $b$ reste canonique quand on l’évalue en base $c$. Pour le démontrer, raisonnons sur la taille de l’arbre. Le cas $O$ est immédiat. Dans la liste des fils gauches d’un arbre canonique, chacun code un exposant de l’écriture usuelle en base $b$. La liste est décroissante et chaque exposant apparaît au plus $b-1$ fois, car sa multiplicité est le chiffre correspondant.

Par récurrence, chaque fils gauche est déjà canonique pour sa valeur en base $c$. D’après Q8, l’ordre de ces sous-arbres canoniques est le même que celui de leurs valeurs. Ainsi la liste de leurs valeurs en base $c$ est décroissante. Deux fils gauches ont la même valeur en base $c$ exactement quand ils sont égaux, puisque chacun est l’arbre canonique de cette valeur. Les multiplicités dans la nouvelle base sont donc inchangées et restent strictement inférieures à $c$. La somme des puissances de $c$ obtenue est ainsi l’écriture usuelle en base $c$, avec des arbres canoniques pour ses exposants. La reconstruction de l’arbre canonique redonne donc la liste initiale.

Appliquons ce résultat à $A_k=\operatorname{arbre}(k,g_k)$ et à $M_k=\operatorname{erbra}(k+1,A_k)$. Si $g_k>0$, alors $M_k>0$, et la canonicité de $A_k$ dans la nouvelle base donne

$$
A_k=\operatorname{arbre}(k+1,M_k).
$$

Puisque $g_{k+1}=M_k-1$, Q8 donne

$$
A_k\succ A_{k+1}.
$$

Les $A_k$ sont tous ordonnés par Q8. Si aucun $g_k$ n’était nul, on contredirait Q7 avec cette suite infinie strictement décroissante. **Toute suite de Goodstein atteint donc $0$.**

> [!PIEGE]
> Un arbre ordonné peut avoir trop de répétitions pour être canonique dans une base donnée. Par exemple, $O\cdot(O\cdot O)$ représente deux unités et est canonique en base $3$. En base $2$, ces deux unités doivent former une retenue, et l’arbre canonique de $2$ est $(O\cdot O)\cdot O$.
>
> Dans la preuve, le passage à une base plus grande conserve les multiplicités et augmente le nombre d’occurrences autorisé. Cette propriété vaut à tous les niveaux de l’arbre, y compris dans les exposants.

## Partie 4 — Un autre ordre sur les arbres

Les trois clauses de la comparaison utilisent la racine ou le fils droit. La preuve procède en deux étapes. On établit d’abord les propriétés finies de la comparaison, puis on exclut une descente infinie en minimisant successivement la taille de ses termes.

**Rappel de cours.** Une relation transitive propage une inégalité le long d’une chaîne finie. Pour prouver sa transitivité lorsqu’elle est définie récursivement, on peut raisonner sur la somme des tailles des trois objets à comparer. Pour montrer la totalité, une induction sur la taille de la paire suffit.

On note $\unrhd$ la clôture réflexive de $\blacktriangleright$ et on numérote les trois conditions de comparaison comme dans l’énoncé. On utilisera le fait immédiat que $L\cdot R\blacktriangleright D$ dès que $R\unrhd D$. C’est la condition 3 si $D$ est composé, et le cas de la feuille minimale sinon.

### Q1

> [!INDICATION]
> Pour la transitivité, utiliser une mesure sur trois arbres. Si la première comparaison vient du fils droit, réduire le premier arbre du triplet. Si c’est la seconde, chercher une comparaison du premier arbre avec ce fils droit.

> [!INDICATION]
> Pour la totalité, lorsque les fils gauches diffèrent, décider si l’arbre de gauche domine le fils droit de l’autre. Pour l’irréflexivité, chercher d’abord un lemme qui compare un arbre à chacun de ses fils.

#### Solution

**Transitivité.** On raisonne par induction sur la somme des tailles du triplet $(A,B,C)$, avec $A\blacktriangleright B$ et $B\blacktriangleright C$. Si $C=O$, la conclusion est immédiate. Sinon, les trois arbres sont composés. On note $X_1$ et $X_2$ les deux fils de $X$.

- Si la condition 3 s’applique à $A$ et $B$, on a $A_2\unrhd B$. Par égalité ou par induction sur $(A_2,B,C)$, on obtient $A_2\blacktriangleright C$. La condition 3 conclut.
- Sinon, la condition 1 ou 2 donne $A_1\unrhd B_1$ et $A\blacktriangleright B_2$. Pour la condition 2, cette dernière comparaison vient de $A_2\blacktriangleright B_2$. Si la condition 3 s’applique à $B$ et $C$, on a $B_2\unrhd C$. On conclut par égalité ou par induction sur $(A,B_2,C)$.
- Si les deux comparaisons viennent des conditions 1 ou 2, on a aussi $B_1\unrhd C_1$ et $B\blacktriangleright C_2$. Par induction sur $(A,B,C_2)$, on obtient $A\blacktriangleright C_2$. Si l’une des deux comparaisons entre fils gauches est stricte, une égalité ou l’induction sur $(A_1,B_1,C_1)$ donne $A_1\blacktriangleright C_1$, et on applique la condition 1. Sinon, les deux comparaisons initiales viennent de la condition 2. L’induction sur $(A_2,B_2,C_2)$ donne $A_2\blacktriangleright C_2$, et on applique la condition 2.

**Domination des fils.** Par induction structurelle sur $A$, montrons qu’il domine tous ses sous-arbres stricts. Le fils droit est dominé par le fait initial. Si $A=L\cdot R$, montrons que $A\blacktriangleright D$ pour chaque sous-arbre $D$ de $L$, y compris $L$, par induction secondaire sur la taille de $D$. Pour $D=O$, c’est immédiat. Pour $D=D_1\cdot D_2$, l’induction principale donne $L\blacktriangleright D_1$, puisque $D_1$ est un sous-arbre strict de $L$. L’induction secondaire donne $A\blacktriangleright D_2$. La condition 1 conclut, en particulier pour $D=L$. La transitivité propage la domination des fils à tous leurs sous-arbres.

**Irréflexivité.** Par induction structurelle, supposons $A\blacktriangleright A$. Pour $A=O$, c’est impossible par définition. Pour un arbre composé, les conditions 1 et 2 contredisent l’irréflexivité déjà établie sur les fils. La condition 3 donnerait $A_2\blacktriangleright A$, car les tailles excluent l’égalité. Comme $A\blacktriangleright A_2$, la transitivité donnerait $A_2\blacktriangleright A_2$, impossible.

**Totalité.** On compare deux arbres distincts par induction sur la somme de leurs tailles. Si l’un est $O$, l’autre le domine. Si leurs fils gauches sont égaux, on applique la condition 2 dans le sens de la comparaison des fils droits. Sinon, quitte à échanger les arbres, on a $A_1\blacktriangleright B_1$. L’induction compare $A$ et $B_2$. Si $A\blacktriangleright B_2$, la condition 1 donne $A\blacktriangleright B$. Si $B_2\unrhd A$, la condition 3 donne $B\blacktriangleright A$.

**La relation $\blacktriangleright$ est donc un ordre strict total.**

> [!METHODE]
> Établir la transitivité dès le début permet ensuite de propager une comparaison du père au fils à l’ensemble des sous-arbres et de ramener une boucle éventuelle à un fils de taille plus petite. Dans la preuve de transitivité, annoncer précisément quel triplet diminue garantit que le raisonnement ne s’appuie pas sur le résultat en cours.

### Q2

> [!INDICATION]
> Décomposer la relation de sur-arbre strict en un chemin de la racine vers un sous-arbre. Réutiliser la domination des fils et la transitivité.

#### Solution

La domination de tous les sous-arbres stricts a été établie en Q1. **Si $A\triangleright B$, alors $A\blacktriangleright B$.**

La preuve de Q1 traite d’abord les deux fils immédiats. Pour un sous-arbre plus profond, le chemin qui y descend est fini. Chacune de ses arêtes compare un père à son fils, puis la transitivité rassemble ces comparaisons. La première clause de $\blacktriangleright$ intervient dans la comparaison avec le fils gauche, tandis que la troisième traite directement le fils droit.

### Q3

> [!INDICATION]
> Reproduire les trois clauses en évaluant d’abord les deux cas où l’un des arguments est $O$. Dans chaque appel récursif, repérer quel argument a été remplacé par un fils.

#### Solution

On emploie l’égalité structurelle des arbres. Si les deux arbres sont composés, on teste les trois conditions de la définition.

```text
fonction domine(A, B)
    si A = O alors retourner faux
    si B = O alors retourner vrai

    écrire A sous la forme A1 · A2
    écrire B sous la forme B1 · B2

    retourner (domine(A1, B1) et domine(A, B2))
           ou (A1 = B1 et domine(A2, B2))
           ou (A2 = B ou domine(A2, B))
```

Chaque appel récursif diminue la somme des tailles des deux arbres. Par induction sur cette somme, les tests récursifs calculent les comparaisons demandées et la valeur renvoyée est bien celle de $A\blacktriangleright B$.

> [!PIEGE]
> Un appel conserve parfois l’arbre $A$ entier. La taille de $A$ seule ne suffit donc pas à justifier la terminaison. La somme des deux tailles convient aussi à l’appel qui conserve $B$ entier et descend dans $A$.

### Q4

> [!INDICATION]
> Chercher un arbre qui domine $A$ grâce à son seul fils droit. Pour prouver qu’il est le plus petit, examiner séparément les deux valeurs possibles du test « le fils gauche de $B$ est-il $O$ ? ».

#### Solution

L’arbre $O\cdot A$ domine son fils droit $A$. Par induction structurelle sur $A$, montrons que tout $B\blacktriangleright A$ vérifie $B\unrhd O\cdot A$. Écrivons $B=B_1\cdot B_2$.

Si $B_1\ne O$, la condition 1 donne $B\blacktriangleright O\cdot A$, puisque $B_1\blacktriangleright O$ et $B\blacktriangleright A$. Supposons donc $B_1=O$. Si $A=O$, on a $B_2\unrhd A$. Si $A$ est composé, la condition 1 ne s’applique pas à $B$ et $A$. La condition 3 donne directement $B_2\unrhd A$. La condition 2 impose $A=O\cdot A_2$ et $B_2\blacktriangleright A_2$, donc $B_2\unrhd O\cdot A_2$ par induction. Dans tous les cas, $B_2\unrhd A$, d’où $B\unrhd O\cdot A$.

Ainsi, pour tout $A$,

$$
\boxed{s_{\blacktriangleright}(A)=O\cdot A}
$$

> [!METHODE]
> La définition d’un successeur combine deux obligations. Comparer le candidat avec $A$ établit qu’il appartient à l’ensemble des majorants stricts. Le comparer à un $B$ arbitraire de cet ensemble établit qu’il en est le minimum. Cette seconde étape est celle qui distingue un successeur de tout autre arbre plus grand.

### Q5

> [!INDICATION]
> Si une descente infinie commençait à un fils de $A_i$, pourrait-on garder le même préfixe jusqu’au rang $i-1$ et remplacer $A_i$ par ce fils ?

> [!INDICATION]
> Utiliser cette substitution d’abord pour exclure une clause de comparaison entre termes consécutifs. Étudier ensuite les suites des fils gauches et des fils droits.

#### Solution

Supposons qu’il existe une descente infinie et choisissons $(A_i)$ comme dans l’énoncé. À chaque rang, les tailles des arbres prolongeables en une descente infinie forment un ensemble non vide d’entiers, d’où le choix d’une taille minimale. Aucun $A_i$ ne vaut $O$, car il faut un terme strictement inférieur après lui. Écrivons $A_i=L_i\cdot R_i$.

Il ne peut exister de descente infinie formée de fils d’arbres $A_{i_0},A_{i_1},\ldots$ pris à des indices strictement croissants. En effet, on pourrait l’insérer immédiatement après le préfixe $A_0,\ldots,A_{i_0-1}$. Si $i_0>0$, le dernier terme du préfixe domine le premier fils par Q2 et transitivité. Le fils est plus petit en taille que $A_{i_0}$, en contradiction avec la minimalité au rang $i_0$.

Pour la même raison, $R_i\unrhd A_{i+1}$ est impossible. Si $R_i$ domine strictement $A_{i+1}$, on place après $R_i$ la suite qui commence par $A_{i+1}$. En cas d’égalité, on la fait commencer par $A_{i+2}$. Ainsi la condition 3 est exclue pour chaque comparaison $A_i\blacktriangleright A_{i+1}$. Les deux autres conditions donnent $L_i\unrhd L_{i+1}$. Des baisses strictes en nombre infini fourniraient une descente infinie de fils gauches. Les $L_i$ sont donc constants à partir d’un certain rang, où seule la condition 2 reste possible. Les $R_i$ donnent alors une descente infinie de fils droits, autre contradiction. **L’ordre est bien fondé.**

> [!PIEGE]
> La minimalité porte sur la taille de l’arbre au premier rang que l’on modifie, parmi les arbres qui laissent encore une descente infinie. Elle fournit une contradiction même si les termes suivants sautent des indices et même si les tailles des termes originaux ne décroissent pas.

> [!METHODE]
> Une suite faiblement décroissante non constante à partir de tout rang possède une sous-suite strictement décroissante. Choisir successivement un indice après chaque baisse stricte. Ici ce raisonnement produit précisément la descente de fils interdite par la minimalité.

### Q6

> [!INDICATION]
> Identifier la condition supplémentaire requise par $\blacktriangleright$ lorsque les fils gauches diffèrent. Pour l’obtenir, comparer d’abord un arbre ordonné à son suffixe au moyen de $\succ$.

#### Solution

Tout arbre ordonné composé $B=B_1\cdot B_2$ vérifie $B\succ B_2$. On le montre par induction structurelle sur $B$. Pour $B_2=O$, c’est immédiat. Sinon, écrivons $B_2=C\cdot D$. On a $B_1\succeq C$ par la condition d’ordre, et $B_2\succ D$ par induction. Si $B_1\succ C$, la première comparaison lexicographique conclut. Si $B_1=C$, on compare $B_2$ et $D$.

Montrons maintenant par induction sur la somme des tailles de $A$ et $B$ que, pour $A,B$ ordonnés, $A\succ B$ implique $A\blacktriangleright B$. Le cas $B=O$ est immédiat. Pour des arbres composés, si $A_1=B_1$ et $A_2\succ B_2$, on conclut par l’hypothèse d’induction et la condition 2. Si $A_1\succ B_1$, on a aussi $A\succ B_2$ par le fait précédent et transitivité. L’induction donne $A_1\blacktriangleright B_1$ et $A\blacktriangleright B_2$, puis la condition 1 conclut. **L’identité est strictement croissante.**

> [!PIEGE]
> Pour le nouvel ordre, tout arbre domine son fils droit. Pour l’ancien, la propriété utilisée ici dépend du caractère ordonné de l’arbre. L’égalité des deux premières têtes oblige à comparer les suffixes, et c’est à cette étape qu’intervient l’induction.

### Q7

> [!INDICATION]
> Suivre l’image de chaque terme d’une éventuelle descente dans $\mathcal O$.

#### Solution

Une descente infinie pour $\succ$ dans $\mathcal O$ serait, par Q6, une descente infinie pour $\blacktriangleright$ dans $\mathcal A$. La bonne fondation de $\blacktriangleright$ implique donc **la bonne fondation de $\succ$ sur $\mathcal O$**.

> [!METHODE]
> La stricte croissance suffit à transporter la bonne fondation de l’ordre d’arrivée vers l’ordre de départ. La surjectivité n’intervient pas, puisque chacun des termes de la descente supposée possède déjà une image.

### Q8

> [!INDICATION]
> Calculer une valeur de $\psi$ revient à faire correspondre tous les arbres qui la précèdent. Écrire chaque arbre comme un mot en lisant les fils gauches le long de la branche droite.

> [!INDICATION]
> Dans le nouvel ordre, commencer par les mots dont les lettres sont prises parmi un nombre fini de $N_j$. Compter les occurrences de la plus grande lettre, puis comparer les blocs qu’elle sépare.

> [!INDICATION]
> Dans l’ancien ordre, regrouper les lettres selon le nombre de répétitions initiales de leur plus grande sous-lettre possible. Comparer ce découpage à celui des mots dans le nouvel ordre.

#### Solution

Écrivons $N_0=O$ et $N_{j+1}=O\cdot N_j$. Posons $E_j=N_j\cdot O$ et $D_j=E_j\cdot O$. Un arbre se lit comme un mot le long de sa branche droite. La première lettre est son fils gauche, et $O$ représente le mot vide. On identifie le mot $\ell_0\ldots\ell_{r-1}$ à l’arbre ainsi codé.

**Segments pour $\blacktriangleright$.** Pour toute tête fixée $T$, le segment strictement sous $T\cdot O$ est formé des mots dont toutes les têtes sont strictement sous $T$. Si toutes les lettres sont sous $T$, une induction sur la longueur montre que $T\cdot O$ domine le mot par la condition 1. Si une lettre vaut ou domine $T$, le suffixe qui commence par elle vaut ou domine $T\cdot O$ par la condition 1 ou 2. Le mot entier vaut ou domine ce suffixe par Q2. En particulier, le segment sous $E_1$ contient exactement les $N_j$, car sous $N_1$ il n’y a que $O$. Les successeurs de Q4 montrent que les têtes sous $N_{d+1}$ sont exactement $N_0,\ldots,N_d$.

Sur l’alphabet $N_0,\ldots,N_d$ avec $d\ge 1$, comparons les mots en les découpant aux occurrences de $N_d$. Le nombre d’occurrences de $N_d$ prime. Cela se montre par induction sur la somme des longueurs de deux mots. Si le mot ayant le plus d’occurrences commence par une lettre plus petite que $N_d$, son suffixe domine déjà l’autre mot. Si les deux commencent par $N_d$, on compare leurs suffixes. Si seul le premier commence par $N_d$, il domine par la condition 1, car il domine par induction le suffixe du second.

À nombre d’occurrences fixé, les blocs entre séparateurs se comparent lexicographiquement, de droite à gauche, avec l’ordre $\blacktriangleright$ sur chaque bloc. Pour le voir, écrivons deux mots non dépourvus de séparateurs sous la forme $P\,N_d\,X$ et $Q\,N_d\,Y$, où $P$ et $Q$ n’ont pas de $N_d$. Si $X$ domine $Y$, alors $N_dX$ domine $Q\,N_d\,Y$ par induction sur la longueur de $Q$. On utilise la condition 2 lorsque $Q$ est vide et la condition 1 sinon. Le mot $P\,N_d\,X$ domine donc aussi le second mot. Si $X=Y$, la comparaison de $P\,N_d\,X$ et $Q\,N_d\,X$ est celle de $P$ et $Q$. En effet, pour comparer ces deux mots, les trois conditions s’appliquent aux mêmes lettres dans $P$ et $Q$, et leurs appels sur les suffixes réduisent la somme des longueurs de $P$ et $Q$. Lorsque l’un de ces deux préfixes est vide, son arbre est le suffixe commun et Q2 donne le sens de la comparaison. On applique ce raisonnement à chaque séparateur.

**Segments pour $\succ$.** Les arbres ordonnés correspondent aux mots décroissants au sens large dont chaque lettre est elle-même un arbre ordonné. Ces mots se comparent dans l’ordre du dictionnaire. En particulier, les $N_j$ en sont les premiers éléments, dans l’ordre de $j$. Le segment strictement sous $D_d$ est formé des mots ordonnés dont les lettres sont sous $E_d$. Pour $d=0$, sa seule lettre admissible est $O$. Pour $d\ge 1$, une lettre sous $E_d$ est un mot ordonné de lettres parmi $N_0,\ldots,N_{d-1}$. Elle se décompose donc en $h$ occurrences initiales de $N_{d-1}$ suivies d’un résidu sous $E_{d-1}$. Deux telles lettres se comparent par $h$, puis par leurs résidus.

Dans un mot sous $D_d$, regroupons alors les résidus des lettres ayant le même $h$. Chaque groupe, lu dans l’ordre, est un mot sous $D_{d-1}$. Avec $n$ le plus grand $h$ présent, ou $0$ si le mot est vide, on obtient les groupes d’indices $n,\ldots,0$. Le groupe d’indice $n$ est non vide si $n>0$. Ces listes de groupes comparent les mots par $n$, puis lexicographiquement du groupe $n$ au groupe $0$. Si un groupe est un préfixe strict de l’autre, la première lettre excédentaire l’emporte sur toute lettre des groupes d’indices inférieurs.

**Isomorphismes des segments.** On construit une isomorphie $F_d$ du segment sous $E_{d+1}$ pour $\blacktriangleright$ vers le segment sous $D_d$ pour $\succ$. Pour $d=0$, c’est l’identité sur les $N_j$. Pour $d\ge 1$, un mot avec $n$ séparateurs $N_d$ détermine $n+1$ blocs sur l’alphabet inférieur. On fait correspondre les blocs, du plus à droite vers le plus à gauche, aux groupes d’indices $n,\ldots,0$, en appliquant $F_{d-1}$ à chacun. Si $n>0$, on applique en plus au groupe d’indice $n$ la bijection croissante du segment sous $D_{d-1}$ vers sa partie non vide qui décale chaque $N_j$ en $N_{j+1}$ et fixe tout autre arbre. Les comparaisons précédentes rendent $F_d$ croissante et bijective. Pour les mots sans séparateur, $F_d$ coïncide avec $F_{d-1}$.

Les segments croissent donc de manière compatible. Pour $\blacktriangleright$, leur réunion est formée des mots de têtes arbitraires parmi les $N_j$. Puisque ces têtes sont précisément sous $E_1$, la réunion est le segment sous $E_1\cdot O=D_1$. Pour $\succ$, la réunion est le segment sous $D_1\cdot O$. En effet, les lettres d’un arbre de ce segment sont sous $D_1$ et sont donc des listes finies de $N_j$. On peut prendre $d$ assez grand pour que toutes ces lettres soient sous $E_d$.

Enfin, toute isomorphie des segments strictement sous deux arbres s’étend en envoyant le premier sommet sur le second. Dans le sens de $\psi$, l’isomorphie ainsi prolongée doit coïncider avec $\psi$. Pour le prouver, considérons un éventuel premier point de désaccord. Ce point ne peut être $O$. S’il a un prédécesseur immédiat, les deux applications respectent son successeur. Sinon, ce point est la borne supérieure de tous ses prédécesseurs stricts, et les deux applications respectent cette borne. Dans les deux cas, l’accord sur les prédécesseurs exclut le désaccord.

Pour (a) et (b), on utilise les correspondances à $d=0$ et $d=1$. Pour (c), on utilise leur réunion avec celles des rangs suivants. On obtient respectivement

$$
\boxed{\psi((O\cdot O)\cdot O)=(O\cdot O)\cdot O}
$$

$$
\boxed{\psi(((O\cdot O)\cdot O)\cdot O)=(O\cdot(O\cdot O))\cdot O}
$$

$$
\boxed{\psi((((O\cdot O)\cdot O)\cdot O)\cdot O)=((O\cdot O)\cdot O)\cdot O}
$$

> [!METHODE]
> Pour visualiser les premiers blocs, prendre $d=1$. Un mot à un séparateur a la forme $O^p\,N_1\,O^q$. On compare d’abord $q$, puis $p$. Dans l’ancien ordre, les listes correspondantes ont $q+1$ copies de $N_1$ suivies de $p$ copies de $O$. Le décalage de $q$ d’une unité distingue ce cas des listes qui ne comportent aucune copie de $N_1$. La construction générale applique le même décalage sur la chaîne initiale des $N_j$, puis laisse inchangés les groupes situés au-delà de cette chaîne.

> [!PIEGE]
> Dans la question (c), les têtes des mots de la réunion peuvent être n’importe quel $N_j$, tandis que chaque mot contient seulement un nombre fini de têtes. Cette finitude justifie le passage par la réunion des alphabets finis et permet de comparer les deux bornes supérieures avec les seuls arbres.

## Partie 5 — Un ordre sur les mots

Dans cette partie, une **bonne suite** possède une paire croissante au sens large dans l’ordre des indices. Un **bel ordre** impose cette propriété à toutes ses suites infinies. La bonne fondation seule exclut les descentes strictes infinies. La caractérisation de Q1 ajoute l’absence d’antichaîne infinie, ce qui empêche aussi les suites constituées d’éléments deux à deux incomparables.


On prend les indices d’une sous-suite strictement croissants, au sens usuel de l’extraction.

### Q1

> [!INDICATION]
> Organiser les quatre propriétés en un cycle d’implications. Pour une suite infinie, examiner les trois possibilités de comparaison entre un terme et un terme ultérieur.

> [!INDICATION]
> Pour extraire une sous-suite, choisir un indice puis ne retenir que des indices suivants qui donnent tous avec lui le même type de paire. Pour tester (a) en présence d’une antichaîne, tenter d’ordonner ses éléments en descente stricte.

#### Solution

**De (b) à (d).** Colorons chaque paire d’indices $i<j$ selon que $x_i\le x_j$, que $x_i>x_j$ ou que $x_i$ et $x_j$ sont incomparables. Les trois cas sont disjoints et exhaustifs, y compris lorsque deux termes coïncident. Choisissons le premier indice dans un ensemble infini, puis écartons les indices plus petits ou égaux. Parmi les trois classes d’indices restants, définies par leur couleur avec l’indice choisi, l’une est infinie. On réserve cette classe pour toutes les sélections suivantes, puis on recommence la même opération. Ainsi, pour le $p$-ième indice choisi, toutes ses paires avec les indices que l’on choisira plus tard ont une couleur fixe $c_p$. Parmi les $c_p$, une couleur apparaît une infinité de fois. On garde les indices correspondants. Toute paire d’indices de cette extraction a la même couleur, car sa couleur est celle associée à son premier indice.

Si cette couleur correspond à $x_i>x_j$, on a une descente infinie. Si elle correspond à l’incomparabilité, tous les termes de l’extraction sont distincts et forment une antichaîne infinie. L’hypothèse (b) exclut ces deux couleurs. La couleur restante fournit la sous-suite demandée.

**De (d) à (c).** Parmi les indices de la sous-suite, ses deux premiers suffisent pour avoir une paire croissante au sens large dans la suite initiale.

**De (c) à (a).** Supposons qu’il existe une suite strictement décroissante pour une extension stricte de $>$. Par transitivité de l’extension, tout terme est strictement plus grand que tout terme ultérieur. Une paire croissante au sens large dans l’ordre de départ exigerait une égalité ou une comparaison stricte dans le sens opposé, conservée par l’extension. Les deux cas sont impossibles. On aurait donc une suite mauvaise pour l’ordre de départ, ce que (c) exclut.

**De (a) à (b).** En prenant l’ordre initial pour extension, on obtient sa bonne fondation. Supposons qu’une antichaîne infinie contienne les éléments distincts $a_0,a_1,\ldots$. Ajoutons aux arcs du strict $>$ tous les arcs $a_i\to a_j$ avec $i<j$. Définissons une nouvelle relation par l’existence d’un chemin dirigé de longueur strictement positive. Elle est transitive par concaténation de chemins. Pour qu’elle soit stricte, il faut exclure les cycles.

- Un cycle entièrement formé d’arcs initiaux est impossible par l’irréflexivité et la transitivité de $>$.
- Dans un cycle utilisant un arc ajouté, examinons les chemins d’arcs initiaux entre deux arcs ajoutés successifs, y compris lors du retour au premier arc ajouté. Leurs extrémités appartiennent à l’antichaîne. S’ils sont non vides, la transitivité donnerait une comparaison stricte entre ces extrémités, ce qui est impossible, qu’elles soient égales ou distinctes. Ils ont donc tous longueur nulle.
- Le cycle serait alors constitué d’arcs ajoutés. À chaque arc les indices augmentent strictement, ce qui empêche de revenir au point de départ.

La nouvelle relation est un ordre strict qui étend $>$. Elle admet la suite strictement décroissante $(a_i)$, en contradiction avec (a). L’antichaîne supposée n’existe donc pas. **Les quatre caractérisations donnent le même bel ordre.**

> [!METHODE]
> L’extraction utilise deux fois le principe des tiroirs sous sa forme infinie. Le premier passage stabilise la couleur vue par un indice donné. Le second sélectionne des indices qui voient tous la même couleur. Faire seulement le premier passage laisse la couleur dépendre de l’indice de départ.

### Q2

> [!INDICATION]
> Lire attentivement la règle qui préfixe deux lettres. Tester d’abord deux mots de longueur deux dont la dernière lettre est commune et dont les premières lettres sont comparables.

> [!INDICATION]
> Pour l’ordre de plongement, partir d’une suite mauvaise choisie mot par mot de longueur minimale. Utiliser Q1(d) sur les premières lettres pour choisir les suffixes à réutiliser.

#### Solution

**Lecture des règles imprimées.** La comparaison au mot vide suppose que le premier mot est non vide, comme le demande l’irréflexivité. La deuxième règle compare $a\alpha$ et $b\beta$ sous l’hypothèse stricte $\alpha\mathrel{\gtrdot}\beta$. Elle ne couvre donc pas une première lettre strictement plus grande devant des suffixes égaux. Ce manque a une conséquence quand l’alphabet est infini.

Prenons $\mathbb N$ avec son ordre usuel, qui est un bel ordre par Q1(b). Donnons la priorité à la longueur des mots, et à longueur égale et positive comparons uniquement la dernière lettre par l’ordre strict usuel. Cette relation transitive et irréflexive étend strictement l’ordre sur les lettres. Le mot vide est inférieur à chaque mot non vide. Préfixer deux mots strictement comparés par cette relation préserve la différence de longueur ou, à longueur égale et positive, leurs dernières lettres. Préfixer le plus grand au sens large le rend strictement plus long que l’autre. Les trois règles imprimées sont donc satisfaites. Pourtant, les mots $i\,0$ de longueur deux forment une antichaîne infinie. Le plus petit ordre satisfaisant les règles, en comprenant que $\alpha$ est non vide dans la première, est inclus dans cet ordre témoin et possède la même antichaîne. **L’équivalence est fausse pour les règles prises à la lettre.**

**Règle complétée et plongement.** Ajoutons le cas $a>_A b$ et $\alpha=\beta$ à la comparaison de $a\alpha$ avec $b\beta$. Pour deux mots $u$ et $v$, notons $u\preceq_{\mathrm p}v$ lorsqu’on peut choisir des positions strictement croissantes dans $v$, une par lettre de $u$, chaque lettre de $u$ étant inférieure ou égale à celle choisie dans $v$. Les positions sélectionnées peuvent être séparées par des lettres inutilisées.

La réflexivité vient du choix de toutes les positions dans l’ordre. La composition des injections et la transitivité de l’ordre sur les lettres donnent la transitivité. Dans deux plongements opposés, les mots doivent avoir la même longueur. Une injection croissante entre deux ensembles de positions de même taille associe la $j$-ième position à elle-même. L’antisymétrie de l’ordre des lettres implique alors l’égalité des mots. Ce plongement définit donc un ordre large.

Pour comparer deux mots distincts par plongement, le mot vide se traite par la première règle. Pour des mots non vides, un plongement qui saute la première lettre du mot d’arrivée se ramène au suffixe de ce mot par la dernière règle. S’il utilise cette première lettre, la comparaison lettre à lettre commence par la comparaison des têtes. Il faut ensuite soit un plongement strict des suffixes, soit des suffixes égaux et une première lettre strictement plus grande dans le mot d’arrivée. En répétant cette distinction sur des mots plus courts, on retrouve exactement les comparaisons strictes des règles complétées.

**Sens des mots vers les lettres.** Les mots de longueur un reproduisent l’ordre de l’alphabet. Une bonne paire entre deux tels mots fournit une paire de lettres croissante au sens large.

**Sens des lettres vers les mots.** Supposons que l’alphabet soit un bel ordre et qu’il existe une suite infinie mauvaise de mots. Construisons une suite mauvaise $(u_i)$ en choisissant d’abord un mot initial de longueur minimale parmi ceux qui admettent un prolongement mauvais. Après avoir choisi un préfixe, choisissons de la même façon le plus court mot qui permet encore un tel prolongement. Les choix existent à chaque étape par construction. Chaque préfixe se prolonge en une suite mauvaise, donc la suite construite est elle-même mauvaise. Aucun mot vide ne peut s’y trouver, puisque le mot vide se plonge dans tous les mots qui suivraient.

Écrivons $u_i=a_i v_i$, où $a_i$ est la première lettre et $v_i$ le suffixe. D’après Q1(d), il existe une suite strictement croissante d’indices $(i_j)$ telle que, pour $p<q$,

$$
a_{i_p}\le_A a_{i_q}
$$

Gardons le préfixe antérieur au rang $i_0$ et poursuivons avec les suffixes sélectionnés. On obtient

$$
u_0,\ldots,u_{i_0-1},v_{i_0},v_{i_1},\ldots
$$

Si une paire est croissante dans cette suite, on distingue trois positions possibles.

- Deux mots du préfixe donnent directement une paire croissante dans la suite initiale.
- Si un mot du préfixe se plonge dans $v_{i_q}$, il se plonge aussi dans $u_{i_q}$, qui contient ce suffixe.
- Si $v_{i_p}$ se plonge dans $v_{i_q}$ avec $p<q$, on décale les positions du plongement d’un cran et on associe la première lettre de $u_{i_p}$ à celle de $u_{i_q}$. L’inégalité sur les premières lettres rend valide ce plongement de $u_{i_p}$ dans $u_{i_q}$.

Dans chacun des cas, la suite initiale serait bonne. La suite modifiée est donc mauvaise et partage le préfixe choisi jusqu’au rang précédent $i_0$. Comme $v_{i_0}$ est strictement plus court que $u_{i_0}$, elle contredit le choix de longueur minimale au rang $i_0$. **Le plongement donne bien l’équivalence annoncée avec les règles complétées.**

> [!PIEGE]
> La minimalité se prend à un rang donné, parmi les mots admissibles après un préfixe fixé. Le remplacement conserve précisément ce préfixe. Une comparaison de la longueur totale de deux suites infinies ne fournirait aucun argument de minimalité.

## Bilan

- **Prouver l’arrêt d’une boucle.** Associer un invariant à la valeur calculée et un variant à la progression. La partie 1 utilise la longueur d’une liste. En partie 2, le variant de la figure 1 doit tenir compte des sous-calculs en attente dans la pile.
- **Changer de représentation.** La partie 2 sépare la construction canonique d’un arbre et son évaluation. En partie 3, cette distinction permet de suivre une suite de Goodstein sur des arbres même lorsque les valeurs entières augmentent. La comparaison après changement de base exige encore de vérifier la canonicité.
- **Écarter une suite infinie.** La partie 3 utilise des ordres lexicographiques. Les parties 4 et 5 fixent un préfixe de suite puis remplacent un terme par un objet plus petit en taille ou en longueur. Dans chaque cas, il faut vérifier que le remplacement conserve l’obstruction recherchée.

Pour s’entraîner sur des méthodes réutilisables, reprendre les questions 2.4 pour l’invariant de pile, 3.4 pour la bonne fondation lexicographique, 4.5 pour la suite décroissante minimale et 5.2 pour son analogue sur les mots.
