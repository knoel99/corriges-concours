# ENS PC — Informatique 2002 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve **« Ordres pour la terminaison des programmes et suites de Goodstein »** est commune aux ENS de Paris et de Lyon pour le groupe I de la filière PC. Elle dure quatre heures. Elle pose une question qui traverse les cinq parties. Comment prouver l’arrêt d’un calcul dont les résultats intermédiaires deviennent gigantesques ?

Les 29 questions sont numérotées à partir de 1 dans chaque partie. Une référence comme 2.6 désigne la question 6 de la partie 2.

| Partie | Travail à faire | Temps indicatif |
| --- | --- | --- |
| 1 | Passer d’une définition récursive à une boucle | 10 min |
| 2 | Coder un entier, changer de base et calculer sur les arbres | 65 min |
| 3 | Trouver l’ensemble où la descente des arbres garantit l’arrêt | 55 min |
| 4 | Construire un ordre sur tous les arbres et comparer les deux ordres | 65 min |
| 5 | Extraire des sous-suites et raisonner sur les mots | 35 min |

Ce découpage laisse dix minutes de relecture. Les questions 1.2, 2.1 à 2.5 et 4.3 permettent d’avancer tôt sur les algorithmes. Le sujet autorise un pseudo-code commenté. Les premières questions des parties 3 et 4 se traitent même si l’arithmétique des arbres résiste. La partie 5 est indépendante. On peut l’aborder avant 4.8, qui demande le travail d’abstraction le plus long.

On désigne la feuille par $O$. Le nœud $G\cdot D$ a pour fils gauche $G$ et pour fils droit $D$. La taille $|T|$ compte ses nœuds internes. Le symbole $\cdot$ conserve la parenthésation et l’ordre des fils. Le nombre et la position des feuilles importent donc dans les dessins comme dans les formules.

## Partie 1 — Introduction

On commence par isoler deux outils qui serviront dans toute la suite, la comparaison stricte et la lecture d’une liste.

**Rappel de cours.** Un ordre strict est transitif et irréflexif. L’ordre large associé ajoute l’égalité. L’antisymétrie affirme que deux comparaisons larges opposées imposent l’égalité. La totalité demande que deux éléments distincts soient toujours comparables. La bonne fondation interdit une suite infinie de comparaisons strictement descendantes.

Pour une boucle, l’**invariant** décrit ce qui reste vrai après chaque tour. Un **variant** entier naturel doit décroître strictement à chaque tour. L’un justifie le résultat à la sortie, l’autre garantit qu’on atteint cette sortie.

### Q1

> [!INDICATION]
> Supposer que deux éléments se comparent strictement dans les deux sens. Appliquer une seule fois la transitivité.

#### Solution

Si $xRy$ et $yRx$, la transitivité impose $xRx$, ce qui contredit l’irréflexivité. **Un ordre strict est asymétrique**, donc en particulier antisymétrique. Pour l’ordre large associé, deux comparaisons opposées imposent ainsi l’égalité.

L’implication qui définit l’antisymétrie reste vraie si son hypothèse est impossible. Pour un ordre strict, il faut aller jusqu’à l’impossibilité, car même le cas de deux éléments égaux est interdit.

### Q2

> [!INDICATION]
> Repérer dans l’appel récursif le nouvel arbre et la partie de la liste qui reste à traiter.

> [!INDICATION]
> Suivre une liste de trois arbres différents pour vérifier de quel côté de la racine se place la tête lue.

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

**Lecture sur trois éléments.** Les valeurs successives de l’accumulateur aident à lire la figure 1 de la partie suivante.

| Tête qui vient d’être lue | Accumulateur |
| --- | --- |
| Aucune | $A$ |
| $B$ | $B\cdot A$ |
| $C$ | $C\cdot(B\cdot A)$ |
| $D$ | $D\cdot(C\cdot(B\cdot A))$ |

Le dernier élément lu se retrouve au sommet. Une liste formée par ajouts en tête a déjà été renversée une fois. Le calcul de `renv` restitue alors l’ordre dans lequel on avait trouvé ses éléments.

> [!METHODE]
> Pour transformer une récursion terminale en boucle, remplacer les paramètres courants par les arguments de l’appel suivant. Lorsque l’un des arguments dépend encore de l’ancienne valeur d’un paramètre, il faut calculer cet argument avant d’écraser cette valeur.

## Partie 2 — Décomposition complète d’un nombre dans une base et suites de Goodstein

On fixe une base entière $b\ge 2$. Pour $n>0$, `dec1(b,n)` renvoie l’exposant maximal $p$ et le reste $q$. Ce reste vaut $n-b^p$. On note $T_b(n)$ l’arbre demandé et $V_b(T)$ sa valeur, calculée par `erbra`.

**Rappel de cours.** Dans une écriture en base $b$, le chiffre de rang $p$ compte les occurrences de $b^p$. Il appartient à l’ensemble $\{0,\ldots,b-1\}$. Lorsque deux écritures diffèrent, la plus grande position où les chiffres diffèrent détermine l’ordre. En effet, le total maximal des contributions strictement en dessous de la position $p$ est

$$
(b-1)(1+b+\cdots+b^{p-1})=b^p-1.
$$

Une unité à la position $p$ pèse donc plus que tout ce total. Pour $p=0$, la somme vide vaut 0. La décomposition **complète** recommence le travail sur les exposants. Il faut donc décider à chaque étape si l’on traite un exposant ou le reste d’une somme.

### Q1

> [!INDICATION]
> Commencer par les puissances de 3 immédiatement inférieures ou égales à chacun des nombres.

> [!INDICATION]
> Inspecter ensuite les exposants qui subsistent. Décomposer à nouveau tout exposant positif.

#### Solution

En base 3, on retire $3^1$ de 4, puis on développe l’exposant 1 en $3^0$. Pour 83, on retire $3^4$ et il reste deux unités. On obtient

$$
\boxed{4=3^{3^0}+3^0}
$$

$$
\boxed{83=3^{\,3^{3^0}+3^0}+3^0+3^0}
$$

L’écriture $3^4+2$ donne bien la valeur de 83. Elle cache les deux unités et la structure de l’exposant 4. Ces deux informations seront utilisées séparément lors du changement de base.

### Q2

> [!INDICATION]
> Chercher une récurrence qui autorise deux appels de tailles différentes.

> [!INDICATION]
> Pour borner l’exposant, comparer la puissance de base $b$ à celle de base 2, puis à une fonction affine de l’exposant.

#### Solution

Par récurrence forte sur $n$, le cas nul est acquis. Pour $n>0$, on écrit $n=b^p+q$. L’inégalité $b^p\ge p+1$ se prouve immédiatement par récurrence sur $p$. Ainsi $p<n$ et $q<n$. En remplaçant $p$ et $q$ par leurs expressions obtenues par récurrence, on n’emploie que **la constante 0, l’addition et l’opération $x\mapsto b^x$**.

Si l’on entend l’exponentiation comme une opération binaire et que l’on exige d’expliciter la base elle-même, la convention du produit vide donne $0^0=1$. La somme de $b$ exemplaires de $0^0$ fournit alors la constante $b$.

Pour la majoration utilisée, la base de la récurrence est $b^0=1$. Si $b^p\ge p+1$, alors $b^{p+1}\ge 2(p+1)$. Ce dernier entier est au moins $p+2$. On a ainsi justifié la diminution même pour un exposant égal à zéro.

> [!METHODE]
> Pour vérifier une définition récursive sur les entiers, identifier toutes les quantités qui deviennent des arguments récursifs. La décroissance du seul reste laisse ouverte la terminaison du calcul de l’exposant.

### Q3

> [!INDICATION]
> Tracer la racine en écrivant en regard de chaque fils l’entier qu’il doit coder.

> [!INDICATION]
> Commencer par le cas où le reste est nul. Dans le dernier exemple, réutiliser un des arbres déjà obtenus.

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

**Contrôle sur le dessin de 83.** Écrivons $I=O\cdot O$. Le premier exposant est 4 et le reste est 2. Le sous-arbre gauche du dessin code donc $3+1$ et le sous-arbre droit deux unités. On lit successivement

$$
T_3(4)=I\cdot I,
$$

$$
T_3(2)=O\cdot I,
$$

$$
T_3(83)=(I\cdot I)\cdot(O\cdot I).
$$

Cette écriture permet de contrôler directement la place de chacune des sept feuilles du dessin.

> [!PIEGE]
> La relation $n=b^p+q$ seule autorise plusieurs choix. Pour $n=b$, prendre $p=0$ donnerait un premier terme de valeur 1. La décomposition du sujet commence par la puissance maximale, ici $b$ lui-même.

### Q4

> [!INDICATION]
> Distinguer ce qui est sauvegardé dans la pile de ce qui vient d’être entièrement calculé.

> [!INDICATION]
> Pendant le calcul d’un exposant, repérer où attendent le reste et la liste des exposants précédents. Suivre séparément le dernier dépilement.

> [!INDICATION]
> Pour la terminaison, compter les nœuds internes encore à développer, puis tenir compte du nombre de cadres qui restent à dépiler.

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

**Trace de la figure 1 pour $n=1$.** Posons $F=(0,[\,])$ et $I=O\cdot O$. Dans la colonne de la pile, le premier élément est au sommet.

| Instant | `courant` | `pile` |
| --- | --- | --- |
| Initialisation | $(1,[\,])$ | $[F]$ |
| Lancement du calcul de l’exposant 0 | $(0,[\,])$ | $[F,F]$ |
| Retour de la feuille qui code 0 | $(0,[O])$ | $[F]$ |
| Retour du résultat qui code 1 | $(0,[I])$ | $[\,]$ |

Les deux cadres identiques ont des fonctions différentes. Celui du haut attend le résultat de l’exposant. Celui du fond attend la valeur complète. Pour $n=0$, on ne fait qu’un dépilement, après lequel la liste contient la feuille.

> [!PIEGE]
> Dans la figure, `liste_res` est affectée au début du tour puis une dernière fois après la boucle. Juste après une mise à jour de `courant`, c’est sa seconde composante qui contient la nouvelle liste. Confondre ces instants fait perdre le dernier retour.

### Q5

> [!INDICATION]
> Lire la construction récursive de l’arbre dans le sens inverse et séparer le travail des feuilles de celui des nœuds.

#### Solution

```text
erbra(b, T)
    si T = O alors retourner 0
    décomposer T en G · D
    retourner b ^ erbra(b, G) + erbra(b, D)
```

Sur $T_b(n)$, la fonction rend 0 si $n=0$. Sinon, par récurrence forte sur $n$, les appels sur les fils rendent $p$ et $q$. Le résultat est donc $b^p+q$, soit $n$.

Un arbre de taille $t$ possède $t+1$ feuilles par induction structurelle. Il y a $2t+1$ appels dont $t$ effectuent une exponentiation et une addition. Sous les hypothèses du sujet, **le coût est $\Theta(t+1)$**.

**Décompte des feuilles.** Une feuille seule vérifie la propriété. Pour un nœud ayant des fils de tailles $g$ et $d$, les deux sous-arbres fournissent en tout $(g+1)+(d+1)$ feuilles. La taille du nœud vaut $g+d+1$, d’où la différence d’une unité.

L’hypothèse de coût constant pour une puissance est décisive. Si l’on comptait les chiffres à écrire dans le résultat, une petite taille d’arbre ne suffirait plus à garantir ce temps d’exécution.

### Q6

> [!INDICATION]
> La soustraction d’une unité vient après le changement de base. Pour remonter d’un rang, annuler d’abord la dernière opération.

> [!INDICATION]
> Montrer que la transformation avant soustraction conserve strictement l’ordre des entiers. Comparer deux listes de chiffres en commençant par la plus grande puissance.

> [!INDICATION]
> Chercher un entier repère dont l’écriture change simplement quand $k$ est remplacé par $k+1$. Étudier l’écart à ce repère dès que la suite lui est supérieure.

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

**Pourquoi l’écart est exploitable.** Une fonction strictement croissante à valeurs réelles pourrait contracter les distances. Ici, entre deux entiers consécutifs, l’image augmente d’au moins une unité entière. Entre $y$ et $x$, on franchit $x-y$ intervalles de ce type.

Le repère $k^k$ est particulièrement adapté. Dans sa décomposition complète, l’exposant $k$ est lui-même la base élevée à l’unité. Les deux occurrences de la base se transforment ensemble. Au rang 4, le terme dépasse déjà le repère, mais la marge n’est encore que de 769. Au rang 5, la marge permet de payer toutes les soustractions jusqu’au rang visé.

> [!PIEGE]
> Pour inverser le changement de base, rechercher un antécédent canonique et contrôler son image. Remplacer mécaniquement une base par une base plus petite peut produire des chiffres trop grands pour celle-ci. L’injectivité donne l’unicité, sans assurer à elle seule l’existence.

### Q7

> [!INDICATION]
> Lire la branche droite comme une somme de puissances. La comparer à l’écriture usuelle, où un chiffre indique combien de fois répéter une puissance.

> [!INDICATION]
> Isoler l’ajout d’une seule puissance. Si une retenue apparaît, réfléchir à l’objet qui représente son nouvel exposant.

> [!INDICATION]
> Pour justifier la récursion, choisir une mesure commune à l’appel qui calcule l’exposant de la retenue et à celui qui l’insère.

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

**Exemple de deux retenues successives.** Prenons $b=3$ et additionnons 8 et 1. Pour rendre le tableau lisible, on y écrit les valeurs des exposants à la place des arbres qui les codent.

| Liste avant insertion | Exposant à insérer | Action |
| --- | --- | --- |
| $[1,1,0,0]$ | 0 | Le bloc des unités est plein. On le retire et on transporte une puissance de rang 1. |
| $[1,1]$ | 1 | Le bloc de rang 1 est plein. On le retire et on transporte une puissance de rang 2. |
| $[\,]$ | 2 | On ajoute le terme qui reste. |

Le résultat est la liste $[2]$, qui représente $3^2$. À aucun moment le compteur ne passe de 2 à 3. Il dénombre le bloc avant l’ajout. Les listes `Q` et `S` du pseudo-code permettent de conserver le bloc en entier si aucune retenue n’a lieu.

> [!METHODE]
> Pour un calcul sur des représentations, séparer l’opération locale et la remise en forme. Ici l’insertion doit à la fois augmenter la valeur de la bonne puissance et conserver une écriture que l’appel suivant pourra traiter.

### Q8

> [!INDICATION]
> Développer le produit en gardant chaque occurrence d’une puissance séparée. Repérer ce qui arrive aux exposants d’une paire de termes.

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

Avec deux facteurs de valeur $b+1$, les quatre paires d’exposants donnent, avant normalisation, les rangs $2,1,1,0$. En base 2, les deux termes de rang 1 deviennent un terme de rang 2. Celui-ci rencontre un autre terme de rang 2 et fournit un terme de rang 3. La liste finale $[3,0]$ représente 9, comme attendu pour le carré de 3.

Le parcours se fait sur les listes de départ. Si l’on itérait sur la liste résultat, les retenues modifieraient les termes qui restent à visiter. Le produit cartésien des occurrences d’origine évite aussi tout calcul d’un grand coefficient.

## Partie 3 — Un ordre sur les arbres

On écrit $w(T)$ pour le mot des fils gauches rencontrés en descendant à droite. Le mot $w(O)$ est vide. On obtient $w(G\cdot D)$ en préfixant $w(D)$ par la lettre $G$. L’ordre $\succ$ compare ces mots dans l’ordre du dictionnaire, avec $\succ$ comme comparaison des lettres.

**Rappel de cours.** L’induction structurelle sur un arbre consiste à traiter la feuille, puis à supposer le résultat pour les deux fils d’un nœud avant de l’établir pour le nœud. Avec plusieurs arbres, on peut remplacer une composante par un sous-arbre strict en laissant les autres inchangées. La somme des tailles diminue alors strictement.

Un mot est un préfixe d’un autre s’il en constitue le début. Dans l’ordre du dictionnaire, le premier désaccord décide. Si l’un des mots est un préfixe propre de l’autre, le plus court est le plus petit. Dans cette partie, « décroissant » pour les lettres d’un mot autorise les répétitions, tandis qu’une descente qui contredit la bonne fondation est strictement décroissante.

### Q1

> [!INDICATION]
> Séparer la propriété qui porte sur un arbre de celle qui en fait intervenir trois. Dans le second cas, classer les comparaisons suivant l’égalité ou la différence des fils gauches.

#### Solution

L’irréflexivité se prouve par induction sur $T$. La feuille ne domine rien. Un nœud ne pourrait se dominer que si l’un de ses fils se dominait.

Pour la transitivité, supposons $A\succ B$ et $B\succ C$. Raisonnons par induction sur le triplet $(A,B,C)$ pour l’ordre de sous-arbres du sujet. Si $C=O$, le fait que $A$ soit composé suffit. Sinon, les trois arbres sont composés. Leurs fils gauches décroissent au sens large. Si l’une des comparaisons est stricte, une substitution ou l’induction sur les trois fils gauches donne $A_1\succ C_1$. Si les trois fils gauches sont égaux, l’induction sur les trois fils droits donne $A_2\succ C_2$. Dans les deux cas $A\succ C$.

**L’ordre est strict.** Il est aussi total, car pour deux arbres distincts la comparaison récursive des fils gauches puis, à égalité, des fils droits, finit par opposer une feuille à un nœud.

Pour prouver la transitivité sur trois arbres, les comparaisons dont on a besoin concernent ensemble les trois fils gauches ou ensemble les trois fils droits. Annoncer une induction sur le triplet précise pourquoi les deux appels sont permis.

### Q2

> [!INDICATION]
> Sur deux lettres ordonnées, essayer de repousser une grande lettre de plus en plus loin dans le mot.

> [!INDICATION]
> Traduire le préfixage par une petite lettre en une opération sur les arbres. Le premier désaccord doit favoriser le mot le plus court.

#### Solution

Posons

$$
X_0=(O\cdot O)\cdot O.
$$

$$
X_{i+1}=O\cdot X_i.
$$

On a $X_0\succ X_1$ par comparaison des fils gauches. Préfixer les deux mots par $O$ conserve toute comparaison stricte, donc $X_i\succ X_{i+1}$ pour tout $i$. **Cette descente infinie exclut la bonne fondation sur $\mathcal A$.**

Posons $I=O\cdot O$. Les trois premiers mots sont $[I]$, $[O,I]$ et $[O,O,I]$. La comparaison s’arrête au premier emplacement où l’un porte $I$ et l’autre $O$. Dès le deuxième mot, les lettres remontent de $O$ à $I$. Voilà la propriété qui empêchera cet exemple d’appartenir à l’ensemble restreint de Q5.

> [!PIEGE]
> Chaque arbre de la suite contient davantage de nœuds que le précédent. Une descente pour un ordre sur les arbres n’impose une diminution de taille que si ce lien a été démontré.

### Q3

> [!INDICATION]
> Dans une suite de couples décroissante pour l’ordre lexicographique, suivre la première composante même aux étapes où elle ne décide pas la comparaison.

> [!INDICATION]
> Examiner séparément une infinité de changements de première composante et un dernier changement.

#### Solution

Un couple ne se domine pas, par irréflexivité sur chaque facteur. Dans deux comparaisons strictes successives, les premières composantes décroissent au sens large. Si l’une des deux baisses est stricte, les premières composantes extrêmes sont strictement ordonnées. Sinon, la transitivité dans le second facteur conclut.

Dans une descente infinie, les baisses strictes de première composante ne peuvent être en nombre infini, car on en extrairait une descente infinie dans $A$. La première composante est donc finalement constante, ce qui impose ensuite une descente infinie dans $B$. Cette contradiction prouve que **le produit lexicographique est un ordre strict bien fondé**.

> [!PIEGE]
> La seconde composante peut augmenter lorsque la première baisse. Par exemple, dans l’ordre lexicographique usuel des couples d’entiers naturels, $(2,0)$ domine $(1,100)$. Il faut attendre la stabilisation de la première composante pour étudier la seconde seule.

### Q4

> [!INDICATION]
> Pour une implication, regarder les mots les plus courts qui contiennent une lettre. Pour l’autre, supposer qu’une descente infinie existe.

> [!INDICATION]
> Choisir d’abord une première lettre minimale parmi celles qui posent problème. Puis faire un choix de longueur minimale en conservant cette lettre.

> [!INDICATION]
> Une fois les premières lettres fixées, supprimer une même position dans tous les mots et examiner le début de la nouvelle descente.

#### Solution

Les mots d’une lettre reproduisent l’ordre de l’alphabet. La bonne fondation sur les mots décroissants implique donc celle de l’alphabet.

Réciproquement, supposons l’alphabet bien fondé et considérons les premières lettres possibles du premier mot d’une descente infinie dans $A^{\mathrm{dec}}$. Aucun mot d’une telle suite n’est vide. Si l’ensemble de ces lettres est non vide, il admet un élément minimal $a$, faute de quoi on pourrait y descendre indéfiniment. Parmi les descentes commençant ainsi, choisissons-en une dont le premier mot est de longueur minimale.

Les premières lettres décroissent au sens large. Chacune peut à son tour commencer une descente infinie en prenant une suite finale. Par minimalité de $a$, toutes sont donc égales à $a$. Effaçons cette lettre dans chaque mot. La suite reste strictement décroissante pour le dictionnaire, et aucun mot obtenu ne peut être vide. Sa première lettre est inférieure ou égale à $a$, puisque le mot initial était décroissant. Une lettre strictement inférieure contredit le choix de $a$, une lettre égale contredit le choix de la longueur.

**Les deux bonnes fondations sont équivalentes.**

**Portée du choix minimal.** Si deux lettres de l’alphabet sont incomparables, on ne peut pas toujours désigner la plus petite d’un ensemble. La preuve utilise seulement une lettre $a$ telle qu’aucune lettre strictement inférieure ne soit admissible. Cela suffit, car les premières lettres des mots d’une même descente sont comparables à $a$.

La décroissance à l’intérieur du mot intervient exactement après l’effacement. Sans elle, la première lettre restante pourrait être supérieure à celle qui vient d’être supprimée. C’est ce qui se produit pour les mots de Q2.

> [!METHODE]
> Quand une descente hypothétique peut être raccourcie, préciser ce qu’on minimise et dans quel ordre. Ici on minimise d’abord une lettre dans l’alphabet, puis une longueur dans les entiers.

### Q5

> [!INDICATION]
> Chercher le plus petit prolongement propre d’un mot dans l’ordre du dictionnaire.

> [!INDICATION]
> Vérifier à la fois le rangement des lettres et l’absence de mot intermédiaire, en distinguant prolongement et désaccord avant la fin.

#### Solution

Un arbre ordonné correspond à un mot décroissant au sens large de lettres elles-mêmes ordonnées. Adjoignons la lettre minimale $O$ à la fin de son mot. L’arbre obtenu reste ordonné et domine strictement $A$ par prolongement propre.

Tout mot strictement supérieur à $w(A)$ en diffère d’abord par une lettre plus grande, ou le prolonge. Dans le premier cas, il domine encore le mot prolongé par $O$. Dans le second, sa première lettre supplémentaire vaut au moins $O$. Le prolongement proposé est donc minimal. En notation d’arbres,

$$
\boxed{s_\succ(O)=O\cdot O}
$$

$$
\boxed{s_\succ(G\cdot D)=G\cdot s_\succ(D)}.
$$

Posons $I=O\cdot O$. Le mot $[I]$ code l’arbre $I\cdot O$. Le mot prolongé $[I,O]$ code l’arbre $I\cdot(O\cdot O)$. La modification se fait à l’extrémité de la branche droite. Les sous-arbres qui codent les anciennes lettres restent en place.

> [!PIEGE]
> L’existence d’un arbre plus grand ne prouve pas celle d’un successeur. Le candidat doit être majoré par tout arbre strictement supérieur à celui de départ.

### Q6

> [!INDICATION]
> Lire un arbre dominé par $A$ comme un mot. Utiliser la première comparaison avec $A$ pour identifier un alphabet de lettres possibles.

> [!INDICATION]
> Le premier symbole donne une borne pour tous les suivants. Vérifier ensuite qu’il suffit d’obtenir un isomorphisme sur une partie de l’ensemble des mots décroissants.

#### Solution

On raisonne par induction structurelle sur la **borne $A$**, sans la supposer ordonnée. Si $A=O$, l’ensemble $\mathcal O_A$ est réduit à la feuille.

Soit $A=G\cdot D$. Prenons un arbre composé $B$ dans $\mathcal O_A$. La première lettre de $w(B)$ est au plus $G$. Les suivantes lui sont inférieures ou égales. Toutes sont ordonnées et appartiennent donc à $\mathcal O_G$. L’application $w$ envoie ainsi $\mathcal O_A$ dans les mots décroissants sur $\mathcal O_G$, feuille comprise.

Elle est injective, puisque la lecture inverse reconstitue les nœuds à partir du $O$ terminal. Elle conserve et reflète l’ordre par définition de $\succ$. L’induction donne la bonne fondation sur $\mathcal O_G$, et Q4 l’étend aux mots décroissants de cet alphabet. La restriction à l’image de $w$ prouve **la bonne fondation sur $\mathcal O_A$**.

**Pourquoi une partie suffit.** Si la borne $A$ est le mot $[O]$, son fils gauche vaut $O$. Les mots décroissants sur l’alphabet réduit à $O$ peuvent avoir n’importe quelle longueur. Pourtant, seuls le mot vide et $[O]$ sont sous la borne au sens large. Une descente dans ce petit ensemble serait aussi une descente dans le grand.

> [!PIEGE]
> La variable d’induction est $A$. Ajouter l’hypothèse que $A$ est ordonné restreindrait la question posée. C’est la décroissance des lettres de $B$ qui sert à contrôler toute la branche droite.

### Q7

> [!INDICATION]
> Dans une descente supposée infinie, chercher une seule borne valable pour tous les termes.

#### Solution

Toute descente infinie dans $\mathcal O$ de premier terme $A$ resterait entièrement dans $\mathcal O_A$ par transitivité. Q6 l’exclut. **L’ordre $\succ$ est bien fondé sur $\mathcal O$.**

> [!METHODE]
> Pour passer de segments bien fondés à l’ensemble entier, justifier que toute descente hypothétique reste dans l’un des segments. Une simple réunion d’ensembles bien fondés ne suffit pas. Ainsi, les segments finis d’entiers relatifs entre $-n$ et 0 sont bien fondés, alors que leur réunion contient la descente $0,-1,-2,\ldots$.

### Q8

> [!INDICATION]
> Faire une récurrence forte sur le plus grand entier. Inclure dans la même hypothèse la forme de son arbre et toutes ses comparaisons avec les entiers plus petits.

> [!INDICATION]
> Dans la preuve du rangement, comparer les exposants maximaux du nombre et du reste. Dans la preuve de croissance, traiter à part deux nombres de même exposant maximal.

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

**Exemple de comparaison à exposant égal.** En base 3, les premiers termes de 83 et de 82 valent tous deux $3^4$. Les fils gauches coïncident. On compare donc les arbres des restes 2 et 1. Ils sont bien plus petits et l’hypothèse de récurrence s’applique.

> [!METHODE]
> Quand une propriété de forme dépend d’une propriété de comparaison, les faire avancer ensemble évite d’utiliser la croissance sur les exposants avant de l’avoir prouvée.

### Q9

> [!INDICATION]
> Distinguer la réévaluation dans la nouvelle base de la soustraction. À quel moment peut-on appliquer Q8 à deux entiers d’une même base ?

> [!INDICATION]
> Démontrer que réévaluer un ancien arbre dans la nouvelle base puis le redécomposer redonne exactement cet arbre. Examiner les répétitions de chaque lettre.

> [!INDICATION]
> Identifier une suite d’objets munis de l’ordre de Q7. Chercher ce qui serait impossible si tous les termes de Goodstein restaient positifs.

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

**Lecture d’une étape.** Pour le passage de 83 en base 3 à la base 4, la réévaluation donne 1026. L’arbre de 1026 en base 4 est exactement celui de 83 en base 3. En comparant ensuite les arbres de 1026 et de 1025 tous deux écrits en base 4, on retire la dernière unité. Ainsi, l’entier augmente entre les rangs 3 et 4 alors que l’arbre diminue.

Pour une soustraction qui exige des emprunts, le dessin peut gagner des nœuds. Q8 reste applicable car elle compare les valeurs à base fixée sans exiger la diminution de la taille.

> [!PIEGE]
> On sait que $V_b(T_b(n))=n$ pour tout entier naturel. La réciproque sur un arbre quelconque échoue. En base 2, deux unités séparées ont même valeur qu’une seule puissance de rang 1. La condition de canonicité justifie ici l’égalité des arbres.

## Partie 4 — Un autre ordre sur les arbres

Pour alléger les comparaisons, on écrit $>_*$ pour $\blacktriangleright$ et $\ge_*$ pour sa version large. Pour deux nœuds $A$ et $B$, on conserve les numéros des clauses du sujet.

| Clause | Première condition | Seconde condition |
| --- | --- | --- |
| 1 | $A_1>_* B_1$ | $A>_* B_2$ |
| 2 | $A_1=B_1$ | $A_2>_* B_2$ |
| 3 | $A_2\ge_* B$ | Aucune |

**Rappel de cours.** Un ordre strict total bien fondé permet de raisonner sur un premier contre-exemple. En effet, si un ensemble non vide n’a pas d’élément minimal, on peut choisir un élément, puis un autre strictement inférieur et poursuivre indéfiniment. Dans un ordre total, un élément minimal est le minimum. Le successeur d’un élément est le minimum de ceux qui le dominent, lorsqu’il existe.

Ici l’ordre à étudier est défini par des appels récursifs sur des arbres plus petits. On peut utiliser l’induction sur les tailles dès Q1. L’argument du premier contre-exemple pour le nouvel ordre devra attendre que sa bonne fondation soit acquise.

### Q1

> [!INDICATION]
> Montrer d’abord la transitivité. Dans une chaîne de deux comparaisons, traiter les cas où une clause 3 intervient avant de comparer les fils gauches.

> [!INDICATION]
> Pour l’irréflexivité, examiner ce que donnerait la clause 3 appliquée à deux copies du même arbre. Se servir de la comparaison d’un nœud avec son fils droit.

> [!INDICATION]
> Pour la totalité, si les fils gauches sont différents, comparer récursivement l’un des arbres entiers au fils droit de l’autre.

#### Solution

Tout nœud domine son fils droit, par la clause 3 ou par la règle de la feuille. Plus généralement, $A_2\ge_* X$ suffit pour que $A>_* X$.

**Transitivité.** Supposons $A>_* B$ et $B>_* C$. Procédons par induction sur la somme des tailles du triplet. Si $C=O$, la conclusion est immédiate. Sinon, les trois arbres sont des nœuds.

- Si la clause 3 vaut pour la première comparaison, l’égalité $A_2=B$ ou l’induction sur $(A_2,B,C)$ donne $A_2>_* C$, ce qui suffit.
- Dans les autres cas, $A>_* B_2$ par la clause 1 ou par la domination via le fils droit dans la clause 2. Si la seconde comparaison vérifie la clause 3, on conclut par $B_2=C$ ou par induction sur $(A,B_2,C)$.
- Restent les clauses 1 et 2 de part et d’autre. On a aussi $B>_* C_2$. L’induction sur $(A,B,C_2)$ donne $A>_* C_2$. Les fils gauches décroissent au sens large. Si l’une des comparaisons est stricte, une égalité ou l’induction sur les fils gauches donne $A_1>_* C_1$, puis la clause 1 conclut. Sinon, les deux comparaisons relèvent de la clause 2 et l’induction sur les fils droits donne $A_2>_* C_2$.

**Irréflexivité.** Raisonnons par induction sur $A$. La feuille ne domine rien. Pour un nœud, les clauses 1 et 2 appliquées à $A$ et lui-même contrediraient l’irréflexivité sur l’un des fils. La clause 3 imposerait $A_2>_* A$, l’égalité étant exclue par les tailles. Comme $A>_* A_2$, la transitivité donnerait $A_2>_* A_2$, impossible.

**Totalité.** Comparons deux arbres distincts par induction sur la somme de leurs tailles. Le cas d’une feuille est réglé. À fils gauches égaux, l’induction compare les fils droits et la clause 2 s’applique. Sinon, quitte à échanger les arbres, l’induction donne $A_1>_* B_1$. Comparons alors $A$ à $B_2$ par induction. Si $A>_* B_2$, la clause 1 donne $A>_* B$. Si $B_2\ge_* A$, la clause 3 donne $B>_* A$. Ainsi **$>_*$ est un ordre strict total**.

**Pourquoi l’induction sur le triplet fonctionne.** Dans l’appel sur $(A,B,C_2)$, les deux premiers arbres n’ont pas changé. La taille de la troisième composante a strictement diminué. Dans l’appel sur $(A_1,B_1,C_1)$, les trois tailles ont diminué. La même mesure convient dans les deux situations.

L’ordre de la démonstration évite aussi un cercle logique. Pour la transitivité, à chaque occurrence de la clause 3 on dispose soit d’une égalité, soit d’une comparaison stricte. Les deux possibilités se traitent sans supposer que les comparaisons opposées sont déjà exclues.

> [!PIEGE]
> Une comparaison favorable des fils gauches ne suffit plus à décider. La clause 1 contient un second test qui porte sur l’arbre entier face au fils droit adverse. C’est ce test qui permet aussi de conclure dans le sens opposé lorsqu’il échoue.

### Q2

> [!INDICATION]
> Après avoir obtenu les deux comparaisons avec les fils directs, on pourra parcourir un chemin. Le fils gauche est le cas à travailler.

> [!INDICATION]
> Renforcer l’assertion à démontrer en remplaçant le fils gauche par un arbre qu’il majore. Faire varier l’arbre à dominer dans l’induction.

#### Solution

Raisonnons par induction structurelle sur $X$. Pour tous $G,D$ tels que $G\ge_* X$, montrons que $G\cdot D>_* X$. Le cas $X=O$ est immédiat.

Écrivons maintenant $X=L\cdot R$. Pour la cible $L$, appliquons l’hypothèse au couple $(L,R)$. Elle donne $X>_* L$. De plus $X>_* R$ par Q1. Par transitivité, $G$ domine donc $L$ et $R$. L’hypothèse sur $R$ donne $G\cdot D>_* R$. La clause 1 conclut.

En prenant $X=G$, on obtient la domination du fils gauche. Celle du fils droit est déjà acquise. La transitivité le long du chemin jusqu’à un descendant donne **$A>_* B$ pour tout sous-arbre strict $B$ de $A$**.

Pour voir la nécessité du renforcement, prenons un fils gauche $X=L\cdot R$. La clause 1 impose notamment de comparer le grand arbre à $R$. Dans ce nouvel appel, son fils gauche est toujours $X$. Il faut donc que l’hypothèse d’induction autorise un fils gauche plus grand que la cible.

> [!METHODE]
> Lorsqu’une hypothèse d’induction est trop spécialisée, relever quels paramètres changent dans l’appel qui bloque. Une quantification universelle sur les autres paramètres peut fournir exactement le renforcement utile.

### Q3

> [!INDICATION]
> Traduire séparément le test portant sur les feuilles et chaque clause de la définition. Repérer où une égalité structurelle est admise.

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

> [!PIEGE]
> Inverser les deux tests de feuille sans les modifier ferait renvoyer vrai pour deux feuilles. Tester d’abord le premier argument traite correctement la feuille comparée à elle-même.

### Q4

> [!INDICATION]
> Le plus petit fils gauche possible donne un candidat naturel. S’assurer d’abord qu’il domine bien l’arbre de départ.

> [!INDICATION]
> Pour prouver la minimalité, distinguer les majorants stricts d’après leur fils gauche. Dans le cas difficile, réduire la comparaison à un fils droit.

#### Solution

Le candidat $O\cdot A$ domine $A$ par Q2. Montrons par induction sur $A$ que tout $B>_* A$ le majore. Écrivons $B=G\cdot D$.

Si $G\ne O$, la clause 1 donne $B>_* O\cdot A$. Si $G=O$, il suffit par la clause 2 ou par égalité que $D\ge_* A$. Cela vaut si $A=O$ ou si la clause 3 s’applique. Dans le cas restant, la clause 1 est impossible avec $G=O$. La clause 2 impose $A=O\cdot R$ et $D>_* R$. L’induction sur $R$ donne alors $D\ge_* O\cdot R$, comme voulu. Ainsi

$$
\boxed{s_*(A)=O\cdot A}.
$$

**Comparaison des deux successeurs.** Prenons $I=O\cdot O$ et $A=I\cdot O$. La partie 3 ajoute une lettre à droite du mot $[I]$. La partie 4 en place une à gauche.

| Ordre | Mot successeur | Arbre successeur |
| --- | --- | --- |
| $\succ$ sur les arbres ordonnés | $[I,O]$ | $I\cdot(O\cdot O)$ |
| $>_*$ sur tous les arbres | $[O,I]$ | $O\cdot(I\cdot O)$ |

Le second mot n’est même pas décroissant. Ceci explique comment les deux ordres peuvent concorder sur les arbres ordonnés tout en donnant des successeurs différents.

Le successeur dépend à la fois de l’ordre et de l’ensemble dans lequel on le cherche. Avant de réutiliser une formule de successeur dans un sous-ensemble, vérifier que le candidat y appartient.

### Q5

> [!INDICATION]
> Garder fixe tout le préfixe déjà construit. Examiner ce que permettrait une descente infinie commençant par l’un des fils du terme suivant.

> [!INDICATION]
> Tester d’abord le remplacement qui correspond à la clause 3. Attention à la possibilité d’égalité avec le terme suivant.

> [!INDICATION]
> Après cette exclusion, étudier les fils gauches. Distinguer une infinité de baisses et une stabilisation à partir d’un rang.

#### Solution

Supposons qu’il existe une descente infinie. À chaque rang, choisissons un arbre de taille minimale parmi ceux qui prolongent le préfixe déjà fixé et permettent encore une descente infinie. Un tel minimum existe dans $\mathbb N$. Aucun $A_i$ ne peut être $O$ puisqu’il est suivi d’un terme strictement inférieur. Écrivons $A_i=L_i\cdot R_i$.

Tout fils de $A_i$ a une taille strictement moindre et, si $i>0$, il est dominé par $A_{i-1}$ d’après Q2 et la transitivité. **Aucun de ces fils ne peut donc commencer une descente infinie**, car elle pourrait remplacer la suite à partir du rang $i$.

La clause 3 est exclue entre $A_i$ et $A_{i+1}$. En effet, si $R_i\ge_* A_{i+1}$, on pourrait continuer après $R_i$ par $A_{i+2},A_{i+3},\ldots$. Par les deux autres clauses, les $L_i$ décroissent au sens large. Une infinité de baisses strictes fournirait une descente infinie commençant par un fils gauche. Les $L_i$ sont donc finalement constants. Dès lors seule la clause 2 s’applique et les $R_i$ décroissent strictement, ce qui donne une descente infinie commençant par un fils droit. Cette dernière contradiction prouve **la bonne fondation de $>_*$ sur $\mathcal A$**.

**Détail du remplacement.** Les termes conservés et ceux introduits lorsque la clause 3 est supposée vraie se lisent dans ce tableau.

| Suite | Préfixe fixé | Terme de rang $i$ | Suite restante |
| --- | --- | --- | --- |
| Initiale | $A_0,\ldots,A_{i-1}$ | $A_i$ | $A_{i+1},A_{i+2},\ldots$ |
| Modifiée | $A_0,\ldots,A_{i-1}$ | $R_i$ | $A_{i+2},A_{i+3},\ldots$ |

Le raccord de gauche se fait par transitivité si le préfixe est non vide. À droite, omettre $A_{i+1}$ permet de couvrir d’un coup les cas $R_i=A_{i+1}$ et $R_i>_* A_{i+1}$. C’est la diminution de taille à la première position modifiée qui contredit la construction.

> [!METHODE]
> Un contre-exemple minimal à préfixe fixé se construit de proche en proche. On vérifie que chaque préfixe choisi peut encore être prolongé. Dans cette question, le caractère strictement décroissant se vérifie sur chaque paire de termes consécutifs, donc persiste dans la suite infinie construite.

### Q6

> [!INDICATION]
> Pour utiliser la clause 1, identifier la comparaison qui manque lorsque les fils gauches sont déjà strictement comparés.

> [!INDICATION]
> Montrer d’abord que le mot décroissant d’un arbre ordonné est strictement supérieur à sa queue. Raisonner ensuite sur une paire d’arbres.

#### Solution

Tout arbre ordonné composé $B=L\cdot R$ vérifie $B\succ R$. En effet, si $R=O$, c’est immédiat. Sinon, écrivons $R=U\cdot V$. On a $L\succeq U$ et, par induction structurelle sur $B$, $R\succ V$. On conclut en comparant les fils gauches puis, à égalité, les fils droits.

Supposons $A\succ B$ avec $A,B$ ordonnés. Raisonnons sur la somme de leurs tailles. Pour $B=O$, on a $A>_* B$. Si les fils gauches sont égaux, l’induction sur les fils droits permet d’appliquer la clause 2. Sinon $A_1\succ B_1$ et l’on a aussi $A\succ B_2$ par le résultat précédent et la transitivité. Les deux comparaisons portent sur des paires plus petites. Par induction puis par la clause 1, $A>_* B$. **L’inclusion qui laisse chaque arbre inchangé est strictement croissante.**

Le mot $[O,I]$ avec $I=O\cdot O$ est inférieur à sa queue $[I]$ pour le dictionnaire. Pour $>_*$, il domine cette queue par Q2. La condition d’ordre sur les arbres est donc essentielle à la comparaison obtenue ici.

### Q7

> [!INDICATION]
> Transporter terme à terme une descente hypothétique par l’application de Q6. Vérifier le caractère strict de chaque comparaison obtenue.

#### Solution

Supposons qu’il existe une descente infinie pour $\succ$ dans $\mathcal O$. Elle serait aussi strictement décroissante pour $>_*$ dans $\mathcal A$ par Q6. Q5 l’interdit. On retrouve ainsi **la bonne fondation de $\succ$ sur $\mathcal O$**.

Pour transporter la bonne fondation de l’ensemble d’arrivée vers celui de départ, une application strictement croissante suffit. Une application constante conserve les inégalités larges mais ferait disparaître toutes les baisses strictes.

### Q8

> [!INDICATION]
> Construire d’abord la suite des successeurs de la feuille. Quels arbres restent strictement sous la première borne demandée ?

> [!INDICATION]
> Comparer les segments initiaux dans les deux ordres. D’un côté, décrire les mots sur un alphabet fini en coupant à chaque apparition de sa plus grande lettre. De l’autre, regrouper les lettres d’un mot décroissant d’après un même exposant de répétition.

> [!INDICATION]
> Faire varier la taille de l’alphabet pour calculer une borne supérieure. Justifier au préalable pourquoi un isomorphisme entre segments initiaux permet de déterminer une valeur de la fonction donnée.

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

**Vérification sur les premiers segments.** Le cas (a) se retrouve directement. Les successeurs successifs de la feuille sont les $N_j$ dans les deux ordres. Aucun n’est le dernier, et leur premier majorant est $(O\cdot O)\cdot O$ de part et d’autre. La conservation des bornes supérieures suffit donc pour ce premier calcul.

Dans le cas (b), on peut voir la bijection sans écrire de grands arbres. Avec $d=1$, chaque bloc $P_h$ est une suite de $O$. Désignons par $p_h$ son nombre de lettres. Du côté des mots décroissants, chaque lettre est un $N_h$. S’il y a au moins un séparateur, le groupe d’indice maximal doit être présent. C’est l’origine de l’unité supplémentaire dans sa multiplicité.

| Mot dans $X_1$ | Longueurs des blocs, de gauche à droite | Mot correspondant dans $Y_1$ |
| --- | --- | --- |
| $O\,O$ | $(2)$ | $N_0\,N_0$ |
| $N_1$ | $(0,0)$ | $N_1$ |
| $O\,N_1$ | $(1,0)$ | $N_1\,N_0$ |
| $N_1\,O$ | $(0,1)$ | $N_1\,N_1$ |
| $N_1\,N_1$ | $(0,0,0)$ | $N_2$ |

Ici $O$ écrit dans un mot désigne une lettre. Le mot vide représente, lui, l’arbre sans nœud. Les deux mots des lignes centrales qui ont chacun un $O$ et un $N_1$ sont départagés par le bloc de droite. Leurs images sont départagées par la deuxième lettre. Ce test donne le sens dans lequel lire les blocs.

> [!PIEGE]
> L’inclusion de Q6 conserve l’ordre mais peut laisser des arbres intercalés entre deux images. Pour utiliser les relations imposées à $\psi$, il faut contrôler les successeurs et les bornes supérieures. Un isomorphisme de segments initiaux assure qu’il n’y a aucun élément oublié sous la borne.

## Partie 5 — Un ordre sur les mots

Les indices d’une sous-suite sont strictement croissants. Une suite est dite mauvaise si elle ne contient aucune paire $i<j$ telle que $x_i\le x_j$.

**Rappel de cours.** Une antichaîne est une famille d’éléments distincts deux à deux incomparables. L’absence de descente infinie ne suffit pas à l’exclure. Par exemple, sur un ensemble infini, la relation stricte vide est bien fondée et l’ensemble entier est une antichaîne.

Un ordre strict étend un autre ordre sur le même ensemble lorsqu’il conserve chacune de ses comparaisons strictes. Une extension peut rendre comparables des éléments qui ne l’étaient pas. Pour étudier les suites, les répétitions comptent aussi, car une égalité entre deux termes distincts en position suffit pour former une bonne paire.

### Q1

> [!INDICATION]
> Organiser les implications en un circuit. Repérer celle qui se lit sur les deux premiers termes d’une sous-suite.

> [!INDICATION]
> Pour construire une extension qui ne soit pas bien fondée, ranger une famille d’éléments incomparables dans le sens d’une descente. Ajouter aussi les comparaisons requises par transitivité.

> [!INDICATION]
> Pour obtenir une sous-suite, classer les paires d’indices par type de comparaison. Chaque sélection doit laisser une infinité de candidats aux étapes suivantes.

#### Solution

**De (a) à (b).** L’ordre $>$ est sa propre extension, donc il est bien fondé. Supposons qu’il existe une antichaîne infinie et choisissons-y des éléments distincts $a_0,a_1,\ldots$. Définissons $R$ en conservant toutes les comparaisons de $>$. Pour chaque couple d’indices $i<j$, ajoutons toutes les comparaisons allant d’un majorant de $a_i$ à un minorant de $a_j$, égalité aux bornes comprise.

Aucune nouvelle comparaison ne peut relier un élément à lui-même, sinon $a_j\ge a_i$. Composer une ancienne comparaison et une nouvelle donne une nouvelle comparaison par transitivité de l’ordre large. Pour deux nouvelles comparaisons d’indices $(i,j)$ et $(k,l)$, le point intermédiaire impose $a_j\ge a_k$. L’antichaîne impose alors $j=k$. Le couple $(i,l)$ convient. L’extension est donc stricte et transitive, mais elle rend la suite des $a_i$ strictement décroissante. Cela contredit (a).

**De (b) à (d).** Pour deux indices $i<j$, distinguons trois cas selon que $x_i\le x_j$, que $x_i>x_j$ ou que les termes sont incomparables. Dans un ensemble infini d’indices, prenons le premier et gardons un ensemble infini d’indices suivants qui sont tous dans le même cas par rapport à lui. Répétons ce choix dans l’ensemble conservé. Chaque indice retenu a ainsi un même type de comparaison avec tous les indices choisis après lui. Un type revient infiniment souvent. En ne gardant que les indices de ce type, on obtient une sous-suite homogène. Une descente stricte et une antichaîne infinie étant exclues, cette sous-suite est faiblement croissante.

**De (d) à (c).** Les deux premiers termes de la sous-suite extraite donnent la paire voulue.

**De (c) à (a).** Dans une descente stricte infinie pour une extension de $>$, une paire croissante au sens large pour l’ordre initial donnerait soit une égalité, soit une comparaison stricte opposée à celle de l’extension. Les deux cas sont impossibles. Par (c), une telle descente n’existe pas.

**Les quatre propriétés sont équivalentes.**

**Le double choix dans (b) vers (d).** Au premier passage, on fabrique des indices $i_0,i_1,\ldots$. Pour un indice $i_p$ fixé, toutes les paires qui commencent par lui ont la même couleur parmi les indices choisis après lui. Cette couleur peut encore dépendre de $p$. Au second passage, on garde une infinité d’indices ayant reçu la même couleur. Cette fois chaque paire de la sous-suite a cette couleur. Si c’est l’incomparabilité, les termes sont aussi tous distincts puisque deux termes égaux seraient comparables.

Une extraction doit employer des indices strictement croissants. Une suite constante d’indices produirait toujours une sous-suite constante de valeurs et rendrait (d) automatique, quel que soit l’ordre.

### Q2

> [!INDICATION]
> Tester les règles sur le mot vide, puis sur deux mots qui ne diffèrent que par leur première lettre. Examiner le signe de comparaison exigé entre les suffixes.

> [!INDICATION]
> Pour tester la portée des règles imprimées, chercher un ordre sur les mots qui ne retienne qu’une partie de leurs lettres tout en respectant les trois implications.

> [!INDICATION]
> Pour le plongement, partir d’une mauvaise suite minimale en longueur à chaque rang. Extraire une sous-suite de premières lettres et raisonner sur les queues en conservant le préfixe qui précède la première extraction.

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

**Exemple de plongement.** Sur les entiers naturels, le mot $(2,1)$ se plonge dans $(0,3,1)$ en choisissant les deuxième et troisième positions. La première position est sautée, puis 2 est majoré par 3, et les suffixes d’une lettre sont égaux. La règle ajoutée rend précisément possible cette dernière comparaison des mots $(2,1)$ et $(3,1)$.

La preuve par minimalité ne requiert aucune comparaison de lettres consécutives dans un même mot. Il suffit que les premières lettres choisies, prises dans des mots différents, soient faiblement croissantes. C’est à cet endroit qu’intervient la propriété (d), plus commode que la seule existence d’une bonne paire.

> [!PIEGE]
> En remplaçant tous les mots par leurs suffixes dès le début, on perdrait le préfixe sur lequel porte le choix minimal. Garder les termes antérieurs à $i_0$ impose d’étudier aussi les paires qui traversent la coupure.

## Bilan

Le contraste entre les rangs 3 et 1000 résume le problème. Partant de 83 au rang 3, on franchit $1000^{1000}$ au plus tard au rang 1000. Pourtant, chaque étape fait baisser l’arbre dans un ordre qui exclut les descentes infinies. La preuve d’arrêt n’exige donc aucune estimation du dernier rang.

| Question à se poser | Outil à retenir | Où le revoir |
| --- | --- | --- |
| Que reste-t-il à calculer après un retour de fonction ? | Invariant de la pile et rôle du cadre initial | 1.2 et 2.4 |
| Comment éviter de manipuler de trop grands entiers ? | Chiffres représentés par répétition et retenues sur des arbres | 2.7 et 2.8 |
| Qu’est-ce qui diminue à chaque étape ? | Changement de base canonique, puis comparaison à base fixée | 3.8 et 3.9 |
| Comment exclure une descente ou une mauvaise suite ? | Choix minimal après un préfixe fixé et remplacement par des objets plus courts | 4.5 et 5.2 |
| Comment distinguer deux comparaisons de mots ? | Premier désaccord pour le dictionnaire, positions choisies pour le plongement | 3.4 et 5.2 |

Pour refaire le sujet sans aide, commencer par reconstruire l’arbre de 83 et exécuter un changement de base sur cet arbre. Puis reprendre le contre-exemple de 3.2 et expliquer pourquoi il ne fonctionne ni sur les arbres ordonnés ni pour le second ordre. On peut enfin retrouver la preuve de 5.2 en écrivant les trois emplacements possibles d’une bonne paire dans la suite raccourcie.
