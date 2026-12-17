# ENS MP — Informatique 2002 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Un entier peut passer de 83 à plus de mille en une étape, puis devenir gigantesque, alors que le programme qui engendre ces entiers finit toujours par s’arrêter. **Quelle quantité décroît à chaque étape ?** C’est le problème posé par *Ordres pour la terminaison des programmes et suites de Goodstein*.

L’épreuve dure quatre heures. Ses 29 questions sont numérotées à partir de 1 dans chacune des cinq parties. Une référence comme **3.8** désigne la question 8 de la partie 3.

| Partie | Travail demandé | Point de repère |
| --- | --- | --- |
| 1 | Manipuler les ordres, les listes et les arbres | Suivre l’accumulateur de `R`. |
| 2 | Programmer les changements de base et l’arithmétique sur les arbres | Distinguer un exposant de l’arbre qui le code. |
| 3 | Construire un ordre qui prouve l’arrêt des suites de Goodstein | Restreindre l’ordre aux arbres ordonnés. |
| 4 | Ordonner tous les arbres, puis comparer les deux ordres | Distinguer le successeur d’une borne supérieure sans prédécesseur. |
| 5 | Passer des lettres aux mots | Raisonner sur une suite de contre-exemples de longueur minimale. |

**Gestion du temps.** On peut prévoir 15 minutes pour la partie 1, une heure pour la partie 2, une heure pour la partie 3, 65 minutes pour la partie 4 et 40 minutes pour la partie 5. Les questions 2.1 à 2.5 se prêtent à des vérifications sur de petits entiers. En cas de blocage sur les retenues, on peut passer à 3.1 à 3.7 ou à 4.1 à 4.5. La question 4.8 est la plus longue. Garder du temps pour la partie 5, indépendante.

**Rappel de cours.** Un ordre strict est transitif et irréflexif. Sa version large autorise l’égalité. Il est bien fondé s’il n’admet aucune suite infinie strictement décroissante. Pour prouver qu’une boucle s’arrête, il suffit donc d’associer à son état un élément d’un tel ordre et de prouver que cet élément décroît strictement à chaque tour.

On note $O$ la feuille. Le nœud de fils gauche $G$ et de fils droit $D$ s’écrit $G\cdot D$. La taille $|A|$ compte les nœuds internes de l’arbre $A$. Les algorithmes sont donnés en pseudo-code, comme dans la figure 1.

## Partie 1 — Introduction

Une liste est vide ou s’écrit `B :: l`, avec une tête `B` et une queue `l`. Un appel récursif en dernière position se traduit en boucle en remplaçant les paramètres courants par ceux de l’appel suivant.

### Q1

> [!INDICATION]
> Supposer que deux éléments sont reliés dans les deux sens. Quelle comparaison la transitivité impose-t-elle alors ?

#### Solution

Soit $R$ un ordre strict. Si $xRy$ et $yRx$, la transitivité impose $xRx$, en contradiction avec l’irréflexivité. Ainsi **deux comparaisons strictes opposées sont impossibles**. Cela entraîne l’antisymétrie demandée et, pour l’ordre large associé, deux comparaisons opposées imposent l’égalité.

On a même établi l’asymétrie de $R$. L’antisymétrie seule permettrait que les deux comparaisons aient lieu lorsque les éléments sont égaux.

### Q2

> [!INDICATION]
> Observer quelle donnée raccourcit à chaque appel de $R$. Où placer la tête extraite pour pouvoir poursuivre avec la queue ?

#### Solution

```text
fonction R(A, l)
    tant que l ≠ [] faire
        B ← hd(l)
        l ← tl(l)
        A ← B · A
    retourner A
```

Le passage de $(A,B::l)$ à $(B\cdot A,l)$ conserve la valeur de $R$ par sa définition. La longueur de la liste décroît de un à chaque tour. À l’arrêt, $R(A,[\,])$ vaut $A$, ce qui justifie le retour. **Pour calculer `renv(l)`, on lance `R(O,l)`.**

Avec la liste $[X;Y]$, le premier tour construit $X\cdot A$ et le second construit $Y\cdot(X\cdot A)$. En particulier,

$$
\operatorname{renv}([X;Y])=Y\cdot(X\cdot O).
$$

Le parcours consomme une cellule et construit un nœud à chaque tour. Son coût est linéaire en la longueur de la liste.

> [!METHODE]
> Pour vérifier une boucle issue d’une récursion, conserver comme invariant la valeur mathématique à calculer. Les paramètres peuvent tous changer sans que cette valeur change.

## Partie 2 — Décomposition complète d’un nombre dans une base et suites de Goodstein

La base $b$ est un entier au moins égal à 2. Pour $n>0$, `dec1(b,n)` renvoie un couple $(p,q)$. L’exposant $p$ est le plus grand entier tel que $b^p\le n$. Le reste $q$ s’obtient en retirant cette puissance. On note $T_b(n)$ l’arbre `arbre(b,n)` et $V_b(A)$ la valeur `erbra(b,A)`.

**Rappel de cours.** Dans une écriture usuelle en base $b$, le chiffre de rang $p$ indique combien de copies de $b^p$ on utilise. La décomposition complète remplace aussi chaque exposant par sa propre décomposition. Pour la lire sur un arbre, on descend à droite pour parcourir la somme et on descend à gauche pour lire l’exposant du terme courant.

### Q1

> [!INDICATION]
> Décomposer d’abord 4 en puissances de 3. Dans chaque exposant, recommencer jusqu’à ne plus avoir à décomposer que 0.

#### Solution

En base 3, on retire de 4 une puissance de rang 1 et une de rang 0. Puisque $1=3^0$, on trouve

$$
\boxed{4=3^{3^0}+3^0}.
$$

De 83, on retire $3^4$, soit 81, puis deux unités. Le remplacement de l’exposant 4 donne

$$
\boxed{83=3^{\,3^{3^0}+3^0}+3^0+3^0}.
$$

> [!PIEGE]
> L’écriture $3^4+2$ donne la bonne valeur. Pour qu’elle soit complète, il reste à développer 4 dans l’exposant et à faire apparaître les deux occurrences de l’unité.

### Q2

> [!INDICATION]
> Pour appliquer une récurrence forte, il faut borner les deux arguments à décomposer. Comparer un exposant $p$ à $2^p$.

#### Solution

La base étant fixée, l’opération d’exponentiation utilisée est $x\mapsto b^x$. Raisonnons par récurrence forte sur $n$. La constante 0 suffit pour le cas initial. Pour $n>0$, écrivons $n=b^p+q$ avec $p$ maximal. On a $q<n$ et, puisque $b^p\ge p+1$, on a aussi $p<n$.

Pour la dernière estimation, $b^p$ majore $2^p$, qui majore $1+p$ par la formule du binôme. Même pour $n=1$, l’exposant et le reste sont donc strictement plus petits que l’argument initial.

En remplaçant l’exposant et le reste par leurs expressions obtenues par récurrence, on construit $n$ avec **0, l’addition et l’exponentiation de base $b$**. Si l’on veut écrire aussi la base avec la seule constante 0, on peut retenir la convention du produit vide $0^0=1$. La base s’écrit alors comme somme de $b$ copies de $0^0$.

> [!METHODE]
> La soustraction sert à chercher le reste pendant la construction. Elle disparaît de l’expression finale. Distinguer les opérations utilisées pour construire une formule de celles qui figurent dans cette formule.

### Q3

> [!INDICATION]
> Écrire 1 comme une puissance de rang nul avec un reste nul. Pour chacun des autres nombres, séparer la plus grande puissance de son reste avant de dessiner les fils.

> [!INDICATION]
> L’équation $n=b^p+q$ à elle seule détermine-t-elle le couple renvoyé par `dec1` ? Reprendre la définition de l’exposant maximal.

#### Solution

La feuille code zéro. Au premier nœud, le fils gauche code l’exposant maximal et le fils droit code le reste. Avec $I=O\cdot O$, on obtient les quatre arbres suivants.

| Entier | Exposant maximal | Reste | Arbre |
| --- | --- | --- | --- |
| $1$ | $0$ | $0$ | $I$ |
| $b$ | $1$ | $0$ | $I\cdot O$ |
| $b+1$ | $1$ | $1$ | $I\cdot I$ |
| $b^b$ | $b$ | $0$ | $(I\cdot O)\cdot O$ |

En effet, $b+1<b^2$ dès la base 2. Les équations de **`arbre`** sont

$$
T_b(0)=O.
$$

Pour $n>0$, si $(p,q)=\operatorname{dec1}(b,n)$,

$$
\boxed{T_b(n)=T_b(p)\cdot T_b(q)}.
$$

La question précédente assure que les deux appels portent sur des entiers strictement plus petits. La maximalité de $p$ assure l’unicité de la décomposition.

On peut retrouver le dessin de la page 5. Le fils gauche de la racine est $T_3(4)$, donc $I\cdot I$. Le fils droit code deux unités successives, donc $O\cdot I$. On lit bien

$$
T_3(83)=(I\cdot I)\cdot(O\cdot I).
$$

> [!PIEGE]
> Par exemple, en base 3, on peut aussi écrire $4=3^0+3$. Ce choix ferait apparaître la petite puissance avant la grande et changerait l’arbre.

### Q4

> [!INDICATION]
> Suivre un appel qui vient de retirer une puissance. Quelle partie du travail est suspendue pendant le calcul de l’exposant ?

> [!INDICATION]
> Associer à un couple actif $(k,L)$ le résultat qu’il faut encore rendre au niveau précédent. Utiliser $R$ avec l’arbre du reste comme accumulateur.

#### Solution

`liste_res` est une **liste d’arbres**. `courant` est un **couple d’un naturel et d’une liste d’arbres**. `pile` est une **liste de tels couples**, dont la tête est le sommet.

Pour `courant` égal à $(k,L)$, le reste est $k$ et $L$ contient les arbres des exposants déjà calculés au niveau actif, le plus récent en tête. Notons $X_{k,L}$ le résultat attendu à ce niveau. Il vérifie

$$
X_{k,L}=R(T_b(k),L).
$$

- Si $k=b^m+r$ est positif, la valeur attendue est $R(T_b(m)\cdot T_b(r),L)$. On empile $(r,L)$ et on calcule $T_b(m)$ en partant de $(m,[\,])$.
- Si $k=0$, le résultat de ce niveau est $X=\operatorname{renv}(L)$. Le dépilement d’un couple $(q,l)$ reprend le calcul avec $(q,X::l)$. Or $R(T_b(q),X::l)$ vaut précisément $R(X\cdot T_b(q),l)$, ce qu’attendait le niveau suspendu.

Le dernier couple dépilé est le couple initial $(0,[\,])$. Après la dernière affectation de la figure, **`liste_res` vaut $[T_b(n)]$** et la fonction en renvoie la tête. Pour $n=0$, cette liste est $[O]$.

Pour la terminaison, soit $S$ la somme des premières composantes de `courant` et des couples empilés. Notons $h$ la longueur de la pile. Le variant naturel $2S+h$ décroît strictement. En effet, l’empilement de la décomposition de $k$ diminue $S$ de $b^m-m$. Cette quantité est au moins 1, tandis que la hauteur n’augmente que de 1. Un dépilement conserve $S$ et diminue $h$ d’une unité.

**Trace pour 4 en base 3.** On pose $Z=(0,[\,])$ et $P=(1,[\,])$. La pile se lit du sommet vers le fond. On conserve la notation $I=O\cdot O$.

| Après l’opération | `courant` | `pile` |
| --- | --- | --- |
| Initialisation | $(4,[\,])$ | $[Z]$ |
| Décomposition de 4 | $P$ | $[P;Z]$ |
| Décomposition de l’exposant 1 | $Z$ | $[Z;P;Z]$ |
| Retour de la feuille | $(0,[O])$ | $[P;Z]$ |
| Retour de l’exposant 1 | $(1,[I])$ | $[Z]$ |
| Décomposition du reste 1 | $Z$ | $[(0,[I]);Z]$ |
| Retour de l’exposant 0 | $(0,[O;I])$ | $[Z]$ |
| Retour final | $(0,[I\cdot I])$ | $[\,]$ |

L’avant-dernière ligne montre pourquoi on appelle `renv`. La liste commence par l’exposant 0 calculé en dernier. En la parcourant avec $R$, on remet en tête l’arbre de l’exposant 1.

> [!PIEGE]
> Dans la boucle, `liste_res` est une variable locale recopiée depuis `courant`. Après le dernier dépilement, il faut encore exécuter l’affectation qui suit la boucle pour lire le résultat final.

### Q5

> [!INDICATION]
> Partir de la signification d’un nœud de `arbre` pour retrouver sa valeur. Compter ensuite les appels sur les feuilles aussi bien que sur les nœuds internes.

#### Solution

```text
fonction erbra(b, A)
    si A = O alors retourner 0
    écrire A = G · D
    p ← erbra(b, G)
    q ← erbra(b, D)
    retourner b^p + q
```

Les appels portent sur des sous-arbres stricts. Vérifions par récurrence forte sur $n$ la valeur renvoyée pour $T_b(n)$. Pour $n=0$, on obtient bien 0. Sinon, les deux appels retrouvent par récurrence l’exposant $p$ et le reste $q$ de `dec1`. On obtient alors $b^p+q$, donc **$V_b(T_b(n))=n$**.

Pour une taille $t$, l’arbre a $t$ nœuds internes et $t+1$ feuilles. L’algorithme effectue exactement $2t+1$ appels, appel initial compris. Avec les coûts unitaires de l’énoncé, le temps est **$\Theta(t+1)$**.

Pour retrouver le nombre de feuilles, compter les arêtes. Chaque nœud interne en fournit deux. Chaque sommet sauf la racine en reçoit une. Il y a donc $2t+1$ sommets en tout, dont on retire les $t$ nœuds internes.

> [!PIEGE]
> L’identité prouvée est orientée. En base 2, $O\cdot(O\cdot O)$ et $(O\cdot O)\cdot O$ valent tous deux 2. Seul le second est l’arbre canonique de 2. Il faudra justifier à quel moment on peut reconstruire un arbre après l’avoir évalué.

### Q6

> [!INDICATION]
> Pour remonter d’un rang, annuler d’abord la soustraction de 1. Décomposer le nombre obtenu en base 3 et examiner ses chiffres à tous les étages.

> [!INDICATION]
> Pour la minoration, chercher une expression en $k$ que le changement de base transforme en la même expression en $k+1$. Revoir le dernier arbre du tableau de la question 3.

> [!INDICATION]
> Une fonction strictement croissante à valeurs entières peut-elle rapprocher deux entiers ? Comparer les écarts à partir du rang 5.

#### Solution

Notons $F_{b,c}(n)=V_c(T_b(n))$ pour $c\ge b$. La suite commence au rang 2. Pour chaque terme non nul, la règle de passage est

$$
g_{k+1}=F_{k,k+1}(g_k)-1.
$$

**Ce changement de base est strictement croissant.** En effet, si les chiffres de $n$ en base $b$ sont les $d_i$, la décomposition complète donne, en sommant sur les rangs de chiffre non nul,

$$
F_{b,c}(n)=\sum_i d_i\,c^{F_{b,c}(i)}.
$$

Prouvons la croissance sur $[0,M]$ par récurrence sur $M$. Elle est immédiate pour $M=0$. Tous les rangs utilisés jusqu’à $M$ sont strictement inférieurs à $M$ par la question 2. Leurs images sont donc distinctes et dans le même ordre par récurrence. Les chiffres restent inférieurs à $c$. Le plus haut rang où deux écritures diffèrent décide ainsi de leur comparaison dans les deux bases.

Dans cette preuve, les positions laissées libres en base $c$ portent des zéros. Pour vérifier le critère du dernier rang de désaccord, la somme maximale des contributions de rang strictement inférieur à $j$ vaut $c^j-1$. Elle ne peut compenser l’écart d’une unité au rang $j$.

**Calcul des termes.** Il faut trouver l’antécédent de $83+1$ par $F_{2,3}$. En base 3, on a $84=3^{3+1}+3$. L’unité se conserve lors du changement de base. L’expression suggère donc d’essayer $2^{2+1}+2$, soit 10. C’est bien son écriture en puissances de 2, avec l’exposant 3 lui-même décomposé. On vérifie

$$
F_{2,3}(10)=3^{3+1}+3.
$$

L’injectivité donne

$$
\boxed{g_2=10}.
$$

Dans l’écriture de 83 de la question 1, l’exposant 4 devient $4+1$ et les deux unités restent inchangées. Il vient

$$
g_4=4^{4+1}+2-1.
$$

$$
\boxed{g_4=1025}.
$$

Comme il reste une unité après la puissance de rang $4+1$, le passage suivant donne

$$
g_5=5^{5+1}.
$$

On peut contrôler le calcul sans manipuler de grands exposants. Les écritures de $g_3$ et $g_4$ ont respectivement deux et une unités isolées. Au rang 5, la dernière unité a été retirée. On ne peut donc plus extrapoler cette forme telle quelle.

**Minoration.** Posons $d_k=g_k-k^k$. On a $d_5=12500$. Par la question 3, le changement de base envoie $k^k$ sur $(k+1)^{k+1}$. Sur les entiers, une fonction strictement croissante à valeurs entières augmente d’au moins 1 par unité d’argument. Tant que $d_k$ est positif, il s’ensuit

$$
F_{k,k+1}(g_k)\ge (k+1)^{k+1}+d_k.
$$

La soustraction finale coûte une unité, donc $d_{k+1}\ge d_k-1$. De 5 à 1000, la perte cumulée est au plus 995. Le minorant reste positif, ce qui garantit par récurrence l’existence de tous ces termes et donne

$$
\boxed{g_{1000}\ge 1000^{1000}+11505}.
$$

> [!METHODE]
> Pour comparer une suite à un seuil gigantesque, transporter une valeur de référence par la même opération. Ici, la forme de l’arbre de $k^k$ reste fixe, ce qui réduit le calcul à la perte maximale d’écart.

### Q7

> [!INDICATION]
> Pour la première version, composer les conversions. Pour la seconde, lire la branche droite comme une somme de puissances, avec répétitions.

> [!INDICATION]
> Commencer par ajouter une seule puissance. Si le chiffre correspondant est déjà maximal, quel arbre faut-il modifier pour représenter le rang de la retenue ?

> [!INDICATION]
> Chercher une mesure de terminaison qui diminue aussi bien quand on descend dans un exposant que quand on retire tout un bloc de puissances.

#### Solution

**Avec les entiers.** Pour $A=T_b(m)$ et $B=T_b(n)$, la question 5 justifie directement

```text
fonction somme_directe(b, A, B)
    retourner arbre(b, erbra(b, A) + erbra(b, B))
```

**Avec des chiffres seulement.** Fixons la base et son chiffre maximal $D=b-1$. Notons $L(A)$ la liste des fils gauches rencontrés en suivant les fils droits jusqu’à $O$. La liste vide code $O$. Pour reconstruire l’arbre d’une liste $E::l$, on forme $E\cdot\operatorname{reconstruire}(l)$.

Dans $L(T_b(m))$, les arbres représentent les exposants dans l’ordre décroissant au sens large. La longueur de chaque bloc d’exposants identiques est un chiffre, donc au plus $D$. On compare deux arbres canoniques en plaçant $O$ en premier, puis en comparant récursivement les fils gauches et, à égalité, les fils droits. Cette comparaison est correcte par induction sur la somme des tailles. Le plus grand exposant maximal donne le plus grand entier, et à exposant égal il suffit de comparer les restes.

On cherche une opération `insérer(A,E)` qui ajoute une copie de la puissance d’exposant $e=V_b(E)$ à l’entier codé par $A$. Le programme n’a besoin d’évaluer ni $e$ ni la puissance. Le test d’égalité de deux exposants est une comparaison d’arbres, puisqu’ils sont canoniques dans la même base.

Dans le pseudo-code, `++` concatène des listes. On sépare les blocs en parcourant la liste avec le comparateur précédent. L’égalité à $D$ se teste en partant de zéro et en incrémentant un chiffre pour chaque élément du bloc égal, sans jamais dépasser $D$.

```text
fonction insérer(A, E)
    (P, C, S) ← découper L(A) selon les exposants > E, = E, < E
    si le compteur de C est inférieur à D alors
        retourner reconstruire(P ++ [E] ++ C ++ S)
    F ← insérer(E, O)
    B ← reconstruire(P ++ S)
    retourner insérer(B, F)

fonction additionner(A, B)
    pour chaque E de L(B) faire
        A ← insérer(A, E)
    retourner A
```

Montrons par induction sur $|A|$ que `insérer(A,E)` ajoute $b^e$, où $e=V_b(E)$, et rend un arbre canonique. Si le bloc n’est pas plein, y ajouter une copie préserve l’ordre et les chiffres autorisés. Cela couvre aussi $A=O$.

Sinon, l’ajout complète un groupe de $b$ copies de $b^e$, à remplacer par une copie de $b^{e+1}$. L’arbre $E$ est alors un sous-arbre strict de $A$. Ainsi `insérer(E,O)` calcule par induction l’arbre de $e+1$ en ajoutant $b^0$. Supprimer le bloc plein donne aussi un arbre $B$ de taille strictement plus petite. L’induction justifie donc la seconde insertion, retenues ultérieures comprises.

En parcourant le second opérande, on ajoute exactement ses termes, avec leurs multiplicités. **Le résultat est $T_b(m+n)$ et les seuls incréments numériques portent sur des chiffres.**

**Exemple de retenue en cascade.** En base 2, la liste des exposants de 3 est $[I;O]$. Pour ajouter 1, on insère $O$. Son bloc est plein dès une occurrence. On le retire et on reporte $I$. Le bloc de $I$ est plein lui aussi. Il faut alors construire l’arbre de l’exposant 2, soit $I\cdot O$. Il reste une liste à un seul élément, donc l’arbre $(I\cdot O)\cdot O$ de 4.

> [!PIEGE]
> Le calcul de $e+1$ par une addition ordinaire sur l’exposant violerait la contrainte dès que $e$ devient très grand. L’appel récursif sur $E$ réalise ce calcul sans sortir des représentations par arbres.

### Q8

> [!INDICATION]
> Distribuer le produit des deux sommes de puissances. Pour un seul couple de termes, identifier l’opération à effectuer sur les arbres des exposants.

#### Solution

Chaque occurrence d’exposant $e$ dans le premier arbre et chaque occurrence d’exposant $f$ dans le second fournissent un terme $b^{e+f}$. On utilise les deux opérations bornées de la question 7.

```text
fonction multiplier(A, B)
    C ← O
    pour chaque E de L(A) faire
        pour chaque F de L(B) faire
            H ← additionner(E, F)
            C ← insérer(C, H)
    retourner C
```

Après chaque itération interne, $C$ est l’arbre canonique de la somme des produits déjà traités. En effet, `H` code la somme des deux exposants et l’insertion ajoute la puissance correspondante. Les listes sont finies et un facteur nul entraîne une liste vide. Par distributivité, **le résultat est $T_b(mn)$**. Les parcours utilisent les liens des listes et toutes les opérations numériques restent bornées comme en question 7.

En base 3, le produit de 2 par 2 fournit quatre couples d’occurrences de l’exposant nul. Les trois premières insertions donnent une retenue au rang 1, la quatrième ajoute une unité. On retrouve $I\cdot I$, l’arbre de 4 obtenu dans la trace de la question 4.

> [!METHODE]
> Un produit de chiffres peut lui-même dépasser la base. En parcourant les occurrences avec leur multiplicité, on peut effectuer la distribution sans calculer un seul produit de chiffres.

## Partie 3 — Un ordre sur les arbres

Pour $\succ$, tout nœud domine $O$. Deux nœuds se comparent d’abord par le fils gauche, puis, en cas d’égalité, par le fils droit. On écrit $\succeq$ pour la comparaison large.

**Rappel de cours.** Dans une induction structurelle, on suppose la propriété établie pour les sous-arbres stricts avant de la prouver au nœud courant. Pour un couple ou un triplet, on peut aussi raisonner sur la somme des tailles. Remplacer un ou plusieurs arbres par des sous-arbres, dont au moins un strict, fait décroître cette somme.

L’objectif est de comprendre pourquoi l’ordre du dictionnaire peut admettre une descente infinie et comment l’interdire en contrôlant les lettres des mots. La partie s’achève par l’application aux suites de Goodstein.

### Q1

> [!INDICATION]
> Séparer l’irréflexivité de la transitivité. Pour celle-ci, distinguer le cas où les trois fils gauches coïncident.

#### Solution

Par induction structurelle sur $A$, on a $A\not\succ A$. En effet, $O$ ne domine rien et un nœud ne pourrait se dominer que si l’un de ses fils se dominait.

Supposons $A\succ B$ et $B\succ C$. Raisonnons par induction sur la somme des tailles des trois arbres. Si $C=O$, alors $A$ est composé et le domine. Sinon, les trois arbres sont composés. Notons leurs fils par les indices 1 et 2.

- Si l’une des comparaisons entre fils gauches est stricte, on a $A_1\succ C_1$ par substitution d’une égalité ou par induction sur $(A_1,B_1,C_1)$.
- Si les trois fils gauches sont égaux, les fils droits décroissent strictement. L’induction sur $(A_2,B_2,C_2)$ donne $A_2\succ C_2$.

Dans les deux cas, $A\succ C$. **L’ordre est strict.** Il est même total, car deux arbres distincts se départagent par la première différence trouvée en comparant récursivement les fils, la feuille étant minimale.

Cette dernière affirmation se formalise par induction sur la somme des tailles des deux arbres. Si les arbres composés sont distincts, ou bien leurs fils gauches diffèrent, ou bien les fils droits diffèrent alors que les gauches sont égaux. Dans les deux cas, la comparaison est ramenée à une paire plus petite.

### Q2

> [!INDICATION]
> Au dictionnaire avec $a<b$, comparer les trois premiers mots de la suite $(b,ab,aab,\ldots)$. Comment ajouter une même lettre en tête du mot lu sur la branche droite d’un arbre ?

#### Solution

Partons de $X_0=(O\cdot O)\cdot O$ et posons

$$
X_{j+1}=O\cdot X_j.
$$

Le fils gauche de $X_0$ domine celui de $X_1$, donc $X_0\succ X_1$. Si $X_j\succ X_{j+1}$, préfixer les deux arbres par $O$ conserve la comparaison en la reportant sur leurs fils droits. Ainsi $X_{j+1}\succ X_{j+2}$. **Cette descente infinie exclut la bonne fondation sur l’ensemble des arbres.**

La taille augmente de un à chaque étape. La priorité donnée au fils gauche permet de classer un grand arbre avant un arbre plus petit. On verra en question 5 que $X_1$ enfreint déjà la condition imposée aux arbres ordonnés.

### Q3

> [!INDICATION]
> Observer les premières composantes d’une hypothétique descente infinie. Que se passe-t-il après leur dernière baisse stricte ?

#### Solution

L’irréflexivité de l’ordre lexicographique découle de celles des deux facteurs. Pour la transitivité, dans deux comparaisons strictes successives, les premières composantes décroissent au sens large. S’il y a une baisse stricte, les premières composantes extrêmes sont strictement comparées. Sinon, elles sont toutes égales et la transitivité du second ordre s’applique.

Dans une descente infinie de couples, une infinité de baisses strictes de la première composante fournirait une descente infinie dans $A$. La première composante est donc constante à partir d’un certain rang. Dès ce rang, la seconde décroît strictement à chaque pas, ce qu’exclut la bonne fondation sur $B$. **Le produit lexicographique est un ordre strict bien fondé.**

> [!METHODE]
> Quand une suite décroît au sens large dans un ordre bien fondé, on peut supprimer les répétitions consécutives. Si l’on obtenait une suite infinie, elle serait strictement décroissante. La suite initiale est donc stationnaire.

### Q4

> [!INDICATION]
> Pour une implication, ne garder que les mots les plus courts qui contiennent une lettre. Pour l’autre, supposer qu’il existe une descente infinie et examiner ses premières lettres.

> [!INDICATION]
> Une fois la première lettre stabilisée, suivre le nombre de ses répétitions en tête. Que peut-on dire de la première lettre restante après suppression de ce bloc ?

#### Solution

Le dictionnaire définit un ordre strict par récurrence sur la longueur des mots pour l’irréflexivité et sur la somme des longueurs de trois mots pour la transitivité. Le mot vide est minimal. Pour trois mots non vides dans une chaîne stricte, une baisse des premières lettres suffit, et si les trois premières lettres coïncident on applique la récurrence aux suffixes. Les mots d’une lettre reproduisent l’ordre sur l’alphabet. La bonne fondation sur les mots décroissants implique donc celle sur $A$.

Réciproquement, supposons $A$ bien fondé et considérons une descente infinie de mots décroissants au sens large. Aucun n’est vide. Les premières lettres décroissent au sens large, donc finissent par être égales à une même lettre $a$. À partir de là, écrivons chaque mot

$$
w_i=a^{r_i}v_i
$$

où $r_i$ est maximal. Le suffixe $v_i$ est vide ou commence par une lettre strictement inférieure à $a$. Ainsi plus de copies initiales de $a$ donneraient un mot strictement plus grand. Les entiers $r_i$ décroissent donc au sens large et se stabilisent.

En retirant le bloc devenu commun, on obtient encore une descente infinie. Aucun suffixe n’y est vide. En répétant le raisonnement, la nouvelle lettre stabilisée est strictement inférieure à $a$. On construit de proche en proche une descente infinie de lettres, contradiction. **Les deux bonnes fondations sont équivalentes.**

Par exemple, avec les entiers comme lettres, le mot $(4,4,1)$ domine tout mot commençant par un unique 4 suivi d’une lettre plus petite que 4. La longueur de la fin de ce second mot n’intervient pas. C’est ce qui permet de stabiliser le nombre de 4 initiaux.

> [!PIEGE]
> Supprimer une seule lettre stabilisée à chaque étape ne garantit pas une baisse stricte de la lettre suivante. Le choix du bloc maximal garantit cette baisse. La condition de décroissance à l’intérieur des mots est indispensable.

### Q5

> [!INDICATION]
> Utiliser la liste $L(A)$ de la partie 2. Au dictionnaire, comment fabriquer le plus petit prolongement strict d’un mot ?

#### Solution

La liste $L(A)$ des fils gauches rencontrés le long de la branche droite caractérise entièrement $A$. L’ordre $\succ$ est l’ordre du dictionnaire sur ces listes, car la tête est le fils gauche et la suite code le fils droit.

Ajoutons la lettre minimale $O$ **à la fin** de $L(A)$. La liste obtenue prolonge strictement $L(A)$. Toute liste plus grande que $L(A)$ ou bien diffère déjà par une lettre plus grande, ou bien la prolonge par au moins une lettre. Dans le premier cas elle dépasse aussi la nouvelle liste, dans le second elle lui est supérieure ou égale puisque sa première lettre supplémentaire domine $O$ au sens large.

Pour un arbre ordonné, les lettres sont ordonnées et décroissent au sens large. Ajouter $O$ à la fin conserve ces propriétés. Le successeur appartient donc à $\mathcal O$ et vérifie

$$
\boxed{s_{\succ}(O)=O\cdot O}.
$$

$$
\boxed{s_{\succ}(G\cdot D)=G\cdot s_{\succ}(D)}.
$$

La construction remplace la feuille tout à droite par un nœud ayant deux feuilles. Pour $I=O\cdot O$, elle envoie $I\cdot O$ sur $I\cdot I$. Le même argument prouve la minimalité parmi tous les arbres, même avant la restriction à $\mathcal O$.

> [!PIEGE]
> La formule $O\cdot A$ ajouterait une lettre au début. La question 2 donne précisément un cas où cette opération fait diminuer l’arbre pour $\succ$.

### Q6

> [!INDICATION]
> L’induction doit porter sur la borne $A$. Si elle est composée, quelle borne plus petite contrôle les premières lettres des arbres de $\mathcal O_A$ ?

> [!INDICATION]
> Utiliser ensuite l’ordre interne de chaque arbre de $\mathcal O_A$ pour contrôler toutes ses lettres et appliquer la question 4.

#### Solution

Le segment $\mathcal O_A$ rassemble les arbres ordonnés $B$ vérifiant $B\preceq A$. Raisonnons par induction structurelle sur **la borne $A$**, qui peut être quelconque. Si $A=O$, le segment $\mathcal O_A$ est réduit à $O$.

Soit $A=G\cdot D$. Par induction, $\mathcal O_G$ est bien fondé. Considérons un arbre composé $B$ de $\mathcal O_A$. La comparaison à $A$ donne $B_1\preceq G$. Toutes les lettres de $L(B)$ sont ordonnées et inférieures ou égales à $B_1$, puisque $B$ est ordonné. Elles appartiennent donc à $\mathcal O_G$.

La lecture $B\mapsto L(B)$ identifie $\mathcal O_A$ à une partie des mots décroissants sur $\mathcal O_G$. La feuille a pour image le mot vide. L’application est injective par reconstruction de la branche droite et conserve les comparaisons dans les deux sens par la question 5. La question 4 donne la bonne fondation sur ces mots, donc sur l’image. **Le segment $\mathcal O_A$ est bien fondé.**

Il n’est pas nécessaire que tous les mots décroissants sur cet alphabet appartiennent à l’image. Par exemple, avec $A=O\cdot O$, l’alphabet ne contient que $O$. Le mot de deux lettres identiques coderait déjà un arbre strictement au-dessus de $A$.

> [!METHODE]
> Pour transmettre la bonne fondation, une application qui transforme toute baisse stricte en baisse stricte suffit. La surjectivité sur l’ensemble d’arrivée ne joue aucun rôle.

### Q7

> [!INDICATION]
> Dans quel segment vit une suite qui décroît à partir de son premier terme ?

#### Solution

Une descente infinie d’arbres ordonnés issue de $A_0$ serait tout entière contenue dans $\mathcal O_{A_0}$ par transitivité. C’est impossible par la question 6. **L’ordre $\succ$ est bien fondé sur $\mathcal O$.**

Le premier terme de la suite fournit sa propre borne. On n’a donc à chercher aucune borne commune à l’ensemble de tous les arbres ordonnés.

### Q8

> [!INDICATION]
> Faire une seule récurrence forte sur le plus grand entier. Inclure dans l’hypothèse à la fois le caractère ordonné et toutes les comparaisons avec des entiers plus petits.

> [!INDICATION]
> Pour tester l’ordre au nœud, comparer l’exposant maximal du nombre à celui de son reste lorsque celui-ci est non nul.

#### Solution

Fixons $b\ge 2$. Procédons par récurrence forte sur $m$. On veut prouver que $T_b(m)$ est ordonné et qu’il domine tous les $T_b(n)$ pour $n<m$. Au rang 0, la feuille est ordonnée et il n’y a aucune comparaison à faire.

Pour $m>0$, prenons $(p,r)=\operatorname{dec1}(b,m)$. Comme $p$ et $r$ sont strictement inférieurs à $m$, les deux fils sont ordonnés par récurrence. Si $r=0$, cela suffit. Sinon, le reste est plus petit que le nombre initial. Son exposant maximal $t$ est donc au plus $p$. L’hypothèse donne $T_b(p)\succeq T_b(t)$, exactement la condition supplémentaire à la racine. Donc **$T_b(m)$ est ordonné**.

Il domine la feuille. Pour $n$ strictement compris entre 0 et $m$, prenons $(q,s)=\operatorname{dec1}(b,n)$. Nécessairement $q\le p$.

- Si $p>q$, la récurrence donne $T_b(p)\succ T_b(q)$.
- Si $p=q$, la soustraction de la même puissance donne $r>s$, donc $T_b(r)\succ T_b(s)$ par récurrence.

La comparaison des nœuds donne dans les deux cas **$T_b(m)\succ T_b(n)$**.

Cette preuve justifie aussi la comparaison structurelle des exposants utilisée pour l’addition. À base fixée, les entiers et leurs arbres canoniques se comparent exactement dans le même sens. Cette conclusion ne s’étend pas à tous les arbres ordonnés, car une même puissance peut y être répétée trop de fois.

### Q9

> [!INDICATION]
> Considérer l’arbre du terme courant en base courante. Décomposer un pas en deux opérations et chercher l’effet de chacune sur cet arbre.

> [!INDICATION]
> Vérifier que les chiffres de l’ancienne base restent autorisés et que les arbres qui codent les exposants se reconstruisent eux aussi dans la nouvelle base.

#### Solution

**Stabilité avant soustraction.** Pour $c\ge b$, reprenons $F_{b,c}(n)=V_c(T_b(n))$. Montrons par récurrence forte sur $n$ que

$$
T_c(F_{b,c}(n))=T_b(n).
$$

Le cas 0 est immédiat. Pour $n>0$, les exposants $i$ de son écriture sont strictement inférieurs à $n$. Par la question 2.6, leurs images restent dans le même ordre strict et les chiffres sont conservés aux nouveaux rangs. Il n’y a aucune retenue puisque chaque multiplicité est inférieure à $b$, donc à $c$. Lors de la reconstruction en base $c$, chaque rang $F_{b,c}(i)$ a pour arbre $T_b(i)$ par récurrence. On retrouve la même liste de fils gauches, donc le même arbre.

Cette étape donne l’identité dans le sens délicat signalé en 2.5. Elle vaut pour l’arbre canonique d’un entier lorsqu’on agrandit la base. Dans l’autre sens, un chiffre de la grande base pourrait atteindre la petite base et créer une retenue.

**Décroissance après soustraction.** Posons $A_k=T_k(g_k)$ et $M_k=V_{k+1}(A_k)$. Si $g_k>0$, alors $M_k$ est positif. L’identité précédente et la définition de la suite donnent

$$
A_k=T_{k+1}(M_k).
$$

$$
A_{k+1}=T_{k+1}(M_k-1).
$$

Par la question 8, ce sont deux arbres ordonnés et $A_k\succ A_{k+1}$. Une suite qui n’atteindrait jamais zéro contredirait donc la question 7. **Toute suite de Goodstein atteint zéro**, y compris celle qui débute déjà à zéro.

Sur l’exemple de 83, le changement de base donne 1026 avec le même arbre. Retirer une unité raccourcit le bloc final d’unités. La valeur entière 1025 est bien supérieure à 83, tandis que son arbre en base 4 est strictement inférieur à celui de 83 en base 3.

> [!METHODE]
> Pour obtenir un variant, distinguer une transformation qui conserve la représentation et une transformation qui la fait strictement décroître. La comparaison finale se fait à base commune.

## Partie 4 — Un autre ordre sur les arbres

Écrivons $>_\star$ pour le triangle plein $\blacktriangleright$ de l’énoncé et $\ge_\star$ pour l’ordre large associé. La feuille est minimale. Pour $A=A_1\cdot A_2$ et $B=B_1\cdot B_2$, les règles qui permettent de conclure $A>_\star B$ sont les suivantes.

| Règle | Hypothèse |
| --- | --- |
| 1 | $A_1>_\star B_1$ et $A>_\star B_2$ |
| 2 | $A_1=B_1$ et $A_2>_\star B_2$ |
| 3 | $A_2\ge_\star B$ |

**Rappel de cours.** Un ordre strict est total si deux éléments distincts sont toujours comparables. Pour établir qu’une relation récursive définit un tel ordre, on doit prouver séparément transitivité, irréflexivité et comparabilité. Dans cette partie, le fils droit intervient même lorsque les fils gauches diffèrent. Il faut donc garder les trois règles sous les yeux.

### Q1

> [!INDICATION]
> Commencer par la transitivité. Dans une chaîne de trois arbres, examiner en priorité les comparaisons obtenues par la règle 3.

> [!INDICATION]
> Pour l’irréflexivité, remarquer que tout nœud domine son fils droit. Pour la totalité, si les fils gauches diffèrent, comparer l’un des arbres au fils droit de l’autre.

#### Solution

Pour un nœud $A$, si $A_2\ge_\star X$, alors $A>_\star X$. C’est la règle 3 ou la minimalité de $O$. En particulier, **tout nœud domine son fils droit**.

**Transitivité.** Supposons $A>_\star B$ et $B>_\star C$. Procédons par induction sur $|A|+|B|+|C|$. Si $C=O$, le résultat est immédiat. Sinon les trois arbres sont composés.

1. Si $A_2\ge_\star B$, l’égalité ou l’induction sur $(A_2,B,C)$ donne $A_2>_\star C$. La règle 3 conclut.
2. Dans le cas contraire, la première comparaison provient de 1 ou 2. On a alors $A_1\ge_\star B_1$ et $A>_\star B_2$. Cette dernière inégalité résulte de la règle 1 directement, ou de $A_2>_\star B_2$ et de la remarque initiale. Si $B_2\ge_\star C$, l’égalité ou l’induction sur $(A,B_2,C)$ conclut.
3. Il reste deux comparaisons relevant de 1 ou 2. On a aussi $B_1\ge_\star C_1$ et $B>_\star C_2$. L’induction sur $(A,B,C_2)$ donne $A>_\star C_2$. Si une comparaison des fils gauches est stricte, l’égalité de l’autre paire ou l’induction sur les trois fils gauches donne $A_1>_\star C_1$. On applique 1. Si tous les fils gauches coïncident, les deux comparaisons relèvent de 2. L’induction sur les trois fils droits donne $A_2>_\star C_2$, ce qui permet d’appliquer 2.

**Irréflexivité.** Raisonnons par induction structurelle sur $A$. La feuille ne domine rien. Pour obtenir $A>_\star A$ sur un nœud, les règles 1 et 2 exigeraient qu’un fils se domine lui-même. La règle 3 exigerait $A_2>_\star A$, l’égalité étant exclue par les tailles. Comme $A>_\star A_2$, la transitivité donnerait $A_2>_\star A_2$, également impossible.

**Totalité.** Comparons deux arbres distincts par induction sur la somme de leurs tailles. Le cas d’une feuille est réglé. À fils gauches égaux, l’induction compare les fils droits et la règle 2 s’applique. Sinon, par induction et quitte à échanger les arbres, supposons $A_1>_\star B_1$. L’induction compare $A$ à $B_2$. Si $A>_\star B_2$, la règle 1 donne $A>_\star B$. Si $B_2\ge_\star A$, la règle 3 donne $B>_\star A$.

Ainsi **$>_\star$ est un ordre strict total sur $\mathcal A$**.

> [!PIEGE]
> La transitivité n’est disponible qu’après sa démonstration. Dans la deuxième étape de cette démonstration, le passage de $A_2>_\star B_2$ à $A>_\star B_2$ vient directement de la définition. L’invoquer par transitivité sans préciser les arbres de l’induction laisserait un raisonnement circulaire.

### Q2

> [!INDICATION]
> Le fils droit est déjà traité. Pour le fils gauche, chercher à dominer en même temps chacun de ses sous-arbres, lui-même compris.

#### Solution

Prouvons par induction structurelle sur $A$ qu’il domine tous ses sous-arbres stricts. La feuille $O$ n’a aucun sous-arbre strict. Pour $A=G\cdot D$, on a $A>_\star D$. L’induction sur $D$ et la transitivité traitent tous les sous-arbres de $D$.

Prenons un sous-arbre $X$ de $G$, éventuellement $G$ lui-même. Montrons $A>_\star X$ par une seconde induction sur $|X|$. La feuille est dominée. Si $X=X_1\cdot X_2$, alors $X_1$ est un sous-arbre strict de $G$. L’induction principale donne $G>_\star X_1$. L’induction secondaire donne $A>_\star X_2$. La règle 1 permet de conclure. Ainsi **$A\triangleright B$ entraîne $A>_\star B$**.

Les deux inductions ont des rôles différents. La première compare $G$ à ses propres sous-arbres. La seconde garde le même arbre $A$ à gauche de la comparaison et descend à droite dans $X$. C’est pourquoi elle permet d’aller jusqu’au cas $X=G$.

### Q3

> [!INDICATION]
> Après les deux cas où figure une feuille, traduire chaque règle en un test. Vérifier la décroissance d’une mesure commune à tous les appels.

#### Solution

On utilise l’égalité structurelle pour le test `=`.

```text
fonction domine(A, B)
    si A = O alors retourner faux
    si B = O alors retourner vrai
    écrire A = G · D et B = H · F
    si D = B ou domine(D, B) alors retourner vrai
    si G = H alors retourner domine(D, F)
    retourner domine(G, H) et domine(A, F)
```

La somme $|A|+|B|$ diminue à chaque appel. Par induction sur cette somme, le premier test après décomposition reconnaît la règle 3. Si ce test échoue, l’égalité des fils gauches ne laisse que la règle 2 et leur différence ne laisse que la règle 1. **Le booléen rendu est vrai exactement lorsque $A>_\star B$.**

Pour tester le sens des arguments, comparer $O\cdot B$ à un arbre composé $B$. Le test `D = B` réussit. Inverser les arguments doit fournir faux, même si le fils gauche de $B$ domine $O$.

> [!PIEGE]
> Le test sur $A=O$ doit aussi traiter le couple de deux feuilles. Commencer par renvoyer vrai dès que $B=O$ donnerait une réponse fausse pour ce couple.

### Q4

> [!INDICATION]
> Pour construire un majorant strict, placer l’arbre donné comme fils droit. Choisir le fils gauche aussi petit que possible.

> [!INDICATION]
> Pour la minimalité, écrire un arbre strictement supérieur sous forme de nœud et distinguer le cas où son fils gauche est la feuille.

#### Solution

Le candidat $O\cdot A$ domine $A$ par la question 2. Montrons par induction structurelle sur $A$ que tout $B>_\star A$ le majore. Écrivons $B=G\cdot D$.

Si $G\ne O$, ce fils gauche domine la feuille. Comme $B>_\star A$, la règle 1 donne directement $B>_\star O\cdot A$.

Si $G=O$, il suffit d’obtenir $D\ge_\star A$. C’est acquis pour $A=O$. Sinon la règle 1 est exclue dans la comparaison de $B$ à $A$. La règle 3 donne le résultat voulu. Dans le cas de la règle 2, on a $A=O\cdot A_2$ et $D>_\star A_2$. L’induction appliquée à $A_2$ donne $D\ge_\star O\cdot A_2$, comme voulu. L’égalité ou la règle 2 conclut donc dans tous les cas où $G=O$.

$$
\boxed{s_\star(A)=O\cdot A}.
$$

Pour $A=I\cdot O$, avec $I=O\cdot O$, ce successeur se lit comme le mot $(O,I)$. Le successeur de la partie 3 se lisait $(I,O)$. Dans le premier cas on ajoute une feuille en tête de la liste des fils gauches, dans le second on l’ajoute à la fin.

### Q5

> [!INDICATION]
> Si un fils de $A_i$ pouvait commencer une descente infinie, à quel endroit précis pourrait-on l’insérer pour contredire le choix minimal ?

> [!INDICATION]
> Écarter d’abord la règle 3. Suivre ensuite les fils gauches et distinguer une infinité de baisses strictes d’une stabilisation.

#### Solution

Supposons qu’une descente infinie existe. À chaque rang, parmi les arbres qui prolongent le préfixe déjà choisi et permettent encore une descente infinie, il existe une taille minimale, puisque les tailles sont entières. Ces choix donnent une descente $(A_i)$. **Elle ne contient pas $O$**, car aucun terme ne pourrait suivre cette feuille. Écrivons $A_i=G_i\cdot D_i$.

Aucun fils de $A_i$ ne peut commencer une descente infinie. En effet, on garderait $A_0,\ldots,A_{i-1}$ et on ferait suivre ce préfixe de la descente issue du fils. Le raccord est strict par la question 2 et la transitivité si $i>0$, et il n’y a aucun raccord à faire si $i=0$. La taille au rang $i$ serait strictement plus petite.

En particulier, $D_i\ge_\star A_{i+1}$ est impossible. Si l’inégalité est stricte, on pourrait faire suivre $D_i$ de $A_{i+1},A_{i+2},\ldots$ et, en cas d’égalité, de $A_{i+2},A_{i+3},\ldots$. La règle 3 est donc écartée.

Les règles 1 et 2 imposent $G_i\ge_\star G_{i+1}$. Une infinité de baisses strictes fournirait, en supprimant les répétitions, une descente infinie issue d’un fils gauche. Les $G_i$ sont donc constants à partir d’un rang $j$. La seule règle possible devient la règle 2. Les $D_i$ décroissent alors strictement à partir de $D_j$, ce qui donne de nouveau une descente interdite. **L’ordre $>_\star$ est bien fondé sur tous les arbres.**

> [!PIEGE]
> On minimise la taille à préfixe fixé. Pour obtenir la contradiction, il faut préciser le premier rang modifié, conserver tous les termes précédents et vérifier la comparaison au raccord. La suite des tailles de la descente initiale pourrait très bien augmenter.

### Q6

> [!INDICATION]
> Dans le cas où les fils gauches suffisent à décider la comparaison lexicographique, quelle hypothèse manque pour appliquer la règle 1 ?

> [!INDICATION]
> Montrer qu’un arbre ordonné domine son fils droit pour l’ordre du dictionnaire. Examiner le bloc initial de lettres égales.

#### Solution

Pour tout arbre ordonné composé $B$, on a $B\succ B_2$. En effet, la liste $L(B_2)$ s’obtient en retirant la première lettre du mot décroissant $L(B)$. Si toutes les lettres sont identiques, ce retrait donne un préfixe propre. Sinon, à la fin du bloc initial de lettres égales, le mot raccourci présente plus tôt une lettre strictement plus petite.

Prenons deux arbres ordonnés $A,B$. Montrons par induction sur $|A|+|B|$ que $A\succ B$ entraîne $A>_\star B$. Le résultat est immédiat pour $B=O$. Sinon les arbres sont composés.

- Si les fils gauches coïncident, $A_2\succ B_2$ donne $A_2>_\star B_2$ par induction, puis la règle 2 conclut.
- Si $A_1\succ B_1$, on a aussi $A\succ B_2$ par transitivité et par le fait initial. Appliquée aux couples $(A_1,B_1)$ et $(A,B_2)$, l’induction fournit les deux hypothèses de la règle 1.

**L’identité de $\mathcal O$ dans $\mathcal A$ est strictement croissante.**

Le recours aux arbres ordonnés est essentiel. En 3.2, le passage de $X_0$ à $O\cdot X_0$ fait baisser l’arbre pour $\succ$. Par la question 4, cette même opération le remplace par son successeur pour $>_\star$.

### Q7

> [!INDICATION]
> Appliquer l’identité de la question précédente à chaque terme d’une éventuelle descente infinie.

#### Solution

Si une suite d’arbres ordonnés décroissait strictement pour $\succ$, la question 6 donnerait une descente stricte des mêmes arbres pour $>_\star$. La question 5 l’exclut. **On en déduit la bonne fondation de $\succ$ sur $\mathcal O$.**

On retrouve la conclusion de 3.7 sans passer par le théorème sur les mots décroissants. Les deux preuves n’utilisent donc pas la même restriction intermédiaire.

### Q8

> [!INDICATION]
> Itérer le successeur en partant de $O$ pour chacun des deux ordres. Chercher leur première borne supérieure en décrivant tous les arbres situés au-dessous.

> [!INDICATION]
> Lire un arbre comme un mot. Pour le triangle plein, quels mots sont strictement sous $T\cdot O$ ? Sur un alphabet fini, couper ensuite les mots aux occurrences de la plus grande lettre.

> [!INDICATION]
> Pour l’ordre du dictionnaire, les lettres sont elles-mêmes des mots décroissants. Les regrouper selon le nombre de copies de leur plus grande lettre possible. Comparer les deux découpages, puis passer à la borne supérieure pour (c).

#### Solution

Définissons les arbres auxiliaires suivants, pour $j$ naturel.

$$
N_0=O.
$$

$$
N_{j+1}=O\cdot N_j.
$$

$$
P_j=N_j\cdot O.
$$

$$
Q_j=P_j\cdot O.
$$

Les trois arguments de la question sont, dans l’ordre, $Q_0$, $Q_1$ et $Q_1\cdot O$. En particulier $Q_0=P_1$. Nous allons montrer pour tout $d\ge 0$ que

$$
\psi(Q_d)=P_{d+1}.
$$

**Pourquoi étudier les segments ?** Les arbres $N_j$ forment la suite des successeurs de $O$ pour les deux ordres. Le mot de $N_j$ contient exactement $j$ lettres $O$. Un arbre situé après tous ces mots ne s’atteint par aucun nombre fini d’applications du successeur à $O$. Pour identifier son image, on décrit ce qui le précède.

Le segment strict sous $X$ rassemble tous les éléments strictement inférieurs à $X$ pour l’ordre considéré. La condition de conservation des bornes supérieures impose à $\psi$ de ne pas sauter de valeur à un point qui n’a pas de prédécesseur immédiat.

**Critère de comparaison.** Considérons le segment strict sous $X$ dans le premier ordre et celui sous $Y$ dans le second. S’il existe une application strictement croissante dans chaque sens entre ces segments, alors $\psi(X)=Y$.

En effet, appelons $f$ l’application vers le second segment et $g$ celle en sens inverse. Prolongeons-les par $f(X)=Y$ et $g(Y)=X$. L’application $\psi$ est strictement croissante. En effet, pour $u\prec v$, le successeur de $u$ est au plus $v$. Par croissance, $\psi(v)$ majore donc le successeur de $\psi(u)$.

Sur le segment jusqu’à $X$, on a $\psi(t)\le_\star f(t)$. Sinon, considérons le plus petit point $t$ où cette inégalité échoue. Il existe par totalité et bonne fondation. Ce n’est pas $O$, puisque $\psi(O)=O$. Supposons que $t$ succède à $u$. Alors $f(t)$ dépasse $f(u)$ et donc $\psi(u)$. Il majore le successeur $\psi(t)$. Si $t$ n’a pas de prédécesseur immédiat, il est la borne supérieure de tous ses prédécesseurs stricts. Les images de ces prédécesseurs sont majorées par $f(t)$ par minimalité de $t$. La conservation de la borne par $\psi$ donne encore $\psi(t)\le_\star f(t)$.

Ainsi $\psi(X)\le_\star Y$. Inversement, $\psi\circ g$ est strictement croissante sur le segment jusqu’à $Y$ et y majore l’identité. Si un point avait une image strictement plus petite, les itérations à partir de ce point formeraient une descente infinie. En $Y$ on obtient $\psi(X)\ge_\star Y$, ce qui prouve le critère.

Pour préciser le cas sans prédécesseur immédiat, si un élément strictement plus petit que $t$ majorait déjà tous ses prédécesseurs, il serait le plus grand d’entre eux. Son successeur serait alors $t$. L’absence de ce plus grand élément rend donc la règle des bornes supérieures applicable.

Le critère permet de construire deux applications indépendantes. Elles n’ont pas à être réciproques. C’est utile pour gérer un bloc vide à une extrémité d’un mot.

**Les deux segments.** Identifions un arbre au mot de ses fils gauches, la feuille donnant le mot vide. Notons $S_d$ le segment strict sous $Q_d$ dans $\mathcal O$. Notons $U_d$ celui sous $P_{d+1}$ dans $\mathcal A$.

- Pour $\succ$, fixons un arbre ordonné $T$. Les arbres ordonnés strictement sous $T\cdot O$ sont les mots décroissants de lettres ordonnées strictement sous $T$. En effet, il suffit de tester la première lettre. Ainsi $S_d$ a pour lettres les arbres strictement sous $P_d$. Ces lettres sont elles-mêmes des mots décroissants sur $N_0,\ldots,N_{d-1}$, puisque les prédécesseurs stricts de $N_d$ sont exactement ces $d$ arbres.
- Pour $>_\star$, les arbres strictement sous $T\cdot O$ sont **tous** les mots de lettres strictement sous $T$. Un tel mot est dominé par $T\cdot O$ par application répétée de la règle 1, jusqu’à la feuille. Si une lettre est supérieure ou égale à $T$, le suffixe commençant à cette lettre majore $T\cdot O$ par 1 ou 2, ou lui est égal. Le mot entier majore ce suffixe par la question 2. Ainsi $U_d$ est l’ensemble des mots quelconques sur $N_0,\ldots,N_d$.

Au rang $d=0$, une lettre de $S_0$ est le mot vide, donc l’arbre $O$. Les deux segments sont précisément les $N_j$, dans l’ordre de $j$. L’identité convient dans les deux sens.

Pour $d=1$, les lettres du côté $S_1$ sont les mots formés uniquement de feuilles, donc les $N_j$. Un élément de $S_1$ est ainsi une liste décroissante d’indices naturels. Du côté $U_1$, on a des mots quelconques en deux lettres $N_0$ et $N_1$. Le passage d’une description à l’autre va transformer les groupes d’indices égaux en blocs séparés par $N_1$.

**Décomposition du côté $S_d$.** Supposons désormais $d\ge 1$. Chaque lettre s’écrit comme $h$ copies de $N_{d-1}$ suivies d’un résidu strictement sous $P_{d-1}$. Les lettres se comparent par $h$, puis par le résidu. Groupons donc leurs résidus selon $h$, du plus grand indice $n$ jusqu’à 0, avec des groupes vides si nécessaire. Prenons $n=0$ pour le mot vide. On obtient

$$
(G_n,\ldots,G_0)\in S_{d-1}^{\,n+1}.
$$

Si $n>0$, le groupe $G_n$ est non vide. Réciproquement ces données déterminent le mot en rétablissant les $h$ copies dans chaque lettre du groupe $G_h$. La comparaison porte d’abord sur $n$, puis sur les groupes de $G_n$ à $G_0$. Lorsqu’un groupe prolonge strictement l’autre, sa lettre supplémentaire dépasse toute lettre du groupe inférieur.

**Décomposition du côté $U_d$.** Notons $H=N_d$. Coupons le mot $W$ à chacune des $n$ occurrences de $H$, en conservant les blocs vides. Il s’écrit

$$
W=B_0\,H\,B_1\,H\,\ldots\,H\,B_n
$$

avec $B_i\in U_{d-1}$. La comparaison porte d’abord sur $n$, puis sur les blocs **de droite à gauche**, de $B_n$ à $B_0$.

Établissons d’abord qu’ajouter un même suffixe à deux mots préserve toute comparaison stricte. Cela résulte par induction sur la somme de leurs longueurs. Si le plus petit est vide, on utilise la domination des sous-arbres stricts. Sinon chaque règle de comparaison reste valable après ajout du suffixe, en appliquant l’induction aux comparaisons de mots raccourcis et en conservant les égalités.

Par exemple, la règle 1 demande de comparer les premières lettres puis le premier mot au second privé de sa tête. L’ajout du suffixe ne touche pas les premières lettres, et la seconde comparaison porte sur une somme de longueurs plus petite avant l’ajout. La règle 2 raccourcit les deux mots et la règle 3 raccourcit le premier.

Un mot qui contient $H$ domine tout mot sans $H$, car le suffixe commençant par $H$ le domine par la règle 1 répétée. Comparons maintenant $P\,H\,X$ et $R\,H\,Y$. Les préfixes $P$ et $R$ ne contiennent pas $H$. Si $X>_\star Y$, la règle 2 donne $H\,X>_\star H\,Y$. La règle 1 répétée donne alors $H\,X>_\star R\,H\,Y$, et on peut remettre $P$ à gauche par domination des suffixes. Le cas inverse est symétrique. Si $X=Y$, il suffit de comparer $P$ et $R$ par la propriété d’ajout d’un suffixe commun. Cette réduction au premier séparateur prouve par récurrence la priorité au nombre de séparateurs, puis aux blocs lus de droite à gauche.

Par exemple, en notant provisoirement 0 et 1 les lettres $N_0$ et $N_1$, le mot `10` domine `0001`. Les deux mots ont le même nombre de 1. Le bloc situé après le 1 est non vide pour le premier mot et vide pour le second. Le bloc des trois zéros initiaux ne change rien à ce verdict.

**Construction des deux applications.** Supposons construites les applications strictement croissantes dans les deux sens au rang $d-1$.

- De $S_d$ vers $U_d$, utiliser l’application du rang précédent. Elle envoie chaque groupe $G_i$ sur un bloc $B_i$ de même indice. Disposer les blocs obtenus dans l’ordre $B_0$ à $B_n$, avec une lettre $H$ entre deux blocs.
- De $U_d$ vers $S_d$, utiliser l’application en sens inverse. Elle envoie chaque bloc $B_i$ sur un groupe $G_i$ de même indice. Ajouter au-dessus de ces groupes un groupe $G_{n+1}$ formé du seul résidu $O$. Le groupe de plus haut indice est ainsi toujours non vide.

Ces applications conservent strictement l’ordre. Dans le second sens, l’indice maximal devient $n+1$ et, à $n$ fixé, le groupe ajouté est commun. Les autres comparaisons concordent bloc par bloc. La récurrence et le critère prouvent donc $\psi(Q_d)=P_{d+1}$.

**Passage à la borne supérieure.** Les prédécesseurs stricts de $P_1$ sont les $N_j$ pour les deux ordres. Sous $Q_1=P_1\cdot O$, les mots ont donc pour lettres des $N_j$. Elles sont décroissantes pour $\succ$ et en ordre quelconque pour $>_\star$.

Sous $Q_1\cdot O$ pour $\succ$, chaque lettre est ainsi une liste décroissante finie de $N_j$. Pour un mot donné, tous les indices intervenant dans ses lettres sont bornés par un même entier. Ce mot appartient donc à un $S_d$. Réciproquement tout $S_d$ est contenu dans ce segment. De même, sous $Q_1$ pour $>_\star$, tout mot appartient à un $U_d$ et réciproquement. Chaque élément strictement sous la borne proposée est ainsi dépassé par un terme de la suite correspondante. Les deux suites sont strictement croissantes et restent dans les segments considérés. On en déduit

$$
\sup_{\succ}\{Q_0,Q_1,Q_2,\ldots\}=Q_1\cdot O.
$$

$$
\sup_{\star}\{P_1,P_2,P_3,\ldots\}=Q_1.
$$

En prenant $d=0$, puis $d=1$, puis en utilisant la conservation de la borne supérieure, on obtient les trois réponses.

**(a)**

$$
\boxed{\psi((O\cdot O)\cdot O)=(O\cdot O)\cdot O}.
$$

**(b)**

$$
\boxed{\psi(((O\cdot O)\cdot O)\cdot O)=(O\cdot(O\cdot O))\cdot O}.
$$

**(c)**

$$
\boxed{\psi((((O\cdot O)\cdot O)\cdot O)\cdot O)=((O\cdot O)\cdot O)\cdot O}.
$$

> [!PIEGE]
> L’identité étudiée à la question 6 est croissante. Cela ne lui impose pas de respecter les successeurs et les bornes supérieures. Le calcul de (b) montre en particulier pourquoi on ne peut pas remplacer $\psi$ par l’identité.

## Partie 5 — Un ordre sur les mots

On entend par sous-suite une extraction à indices strictement croissants. Une bonne paire est formée de deux indices $i<j$ tels que $x_i\le x_j$. Une suite sans bonne paire est dite mauvaise.

**Rappel de cours.** Deux éléments distincts d’une antichaîne sont incomparables. Pour un ordre partiel, une suite sans bonne paire peut comporter des incomparabilités. L’absence de descentes infinies ne suffit donc pas à exclure les suites mauvaises.

La question 1 fournit un outil pour extraire des lettres comparables. La question 2 l’applique au premier caractère de mots choisis aussi courts que possible.

Les quatre formulations à relier dans la première question sont les suivantes.

| Repère | Propriété |
| --- | --- |
| (a) | Tout ordre strict qui conserve les comparaisons strictes de départ est bien fondé. |
| (b) | Il n’existe ni descente infinie ni antichaîne infinie. |
| (c) | Toute suite possède une bonne paire. |
| (d) | Toute suite possède une sous-suite infinie faiblement croissante. |

### Q1

> [!INDICATION]
> Pour relier (a) à (b), essayer d’imposer une orientation à une infinité d’éléments incomparables. Pourquoi la fermeture transitive conserverait-elle l’irréflexivité ?

> [!INDICATION]
> Pour obtenir (d) à partir de (b), répartir les couples d’indices en trois classes selon la comparaison de leurs termes. Sélectionner des indices pour lesquels la classe de tous les couples est la même.

#### Solution

**De (a) à (b).** Appliquons (a) à l’ordre initial lui-même. Il est donc bien fondé. Supposons qu’il existe une antichaîne infinie et choisissons-y des éléments distincts $a_0,a_1,\ldots$. Aux flèches de l’ordre initial, ajoutons les flèches de $a_i$ vers $a_{i+1}$ pour tout $i$, puis prenons la fermeture transitive.

Un cycle formé de flèches anciennes contredirait l’irréflexivité de $>$. Dans un cycle utilisant des flèches nouvelles, tout chemin non vide de flèches anciennes entre deux flèches nouvelles consécutives donnerait une comparaison stricte entre deux éléments de l’antichaîne, également impossible. Un cycle de seules flèches nouvelles est exclu car les indices augmentent. La fermeture est donc un ordre strict. Il étend $>$ et admet la descente infinie des $a_i$, contrairement à (a).

La fermeture transitive ajoute une flèche de $x$ à $y$ dès qu’un chemin de longueur positive les relie dans ce sens. Un retour de $x$ à lui-même est donc l’unique obstacle à l’irréflexivité. Le raisonnement inclut le cas d’un cycle avec une seule flèche nouvelle, en considérant le chemin qui la relie à elle-même.

**De (b) à (d).** Donnons à chaque paire $i<j$ une couleur selon que $x_i\le x_j$, que $x_i>x_j$ ou que les deux termes sont incomparables.

Partons de l’ensemble infini des indices. Retenons son plus petit indice $i_0$. Parmi les indices ultérieurs, une infinité donnent avec $i_0$ la même couleur. Ne gardons que ceux-là et recommençons. On construit ainsi des indices strictement croissants $i_p$ et des couleurs $c_p$. Pour tout $q>p$, la paire $(i_p,i_q)$ est de couleur $c_p$.

Une même couleur apparaît pour une infinité de $p$. En gardant les $i_p$ correspondants, toutes les paires ont cette couleur. La deuxième couleur donnerait une descente infinie, la troisième une antichaîne infinie. Seule la première est possible, d’où une sous-suite faiblement croissante.

Le premier tri ne suffit pas à rendre toutes les paires de la même couleur. Il fixe seulement la couleur des paires **issues d’un même indice retenu**. C’est le second choix infini, parmi les $c_p$, qui rend la couleur commune à toute la sous-suite.

**De (d) à (c).** Les deux premiers termes de la sous-suite extraite forment une bonne paire.

**De (c) à (a).** Dans une descente stricte pour un ordre étendant $>$, toute paire d’indices croissants donne une comparaison stricte dans le sens descendant, par transitivité. Une bonne paire pour l’ordre initial imposerait une égalité ou une comparaison stricte opposée dans l’extension. C’est impossible. Donc toute extension stricte est bien fondée.

**Les quatre propriétés sont équivalentes.**

> [!PIEGE]
> Une extraction dont les indices pourraient rester constants rendrait (d) automatique. La stricte croissance porte sur les indices. Les termes extraits, eux, peuvent être égaux.

### Q2

> [!INDICATION]
> Tester la deuxième règle sur deux mots de deux lettres qui se terminent par la même lettre. Distinguer la comparaison stricte de sa version large.

> [!INDICATION]
> Pour le plongement de mots, choisir une suite mauvaise en minimisant la longueur à chaque rang, comme les tailles en 4.5. Enlever la première lettre des mots après avoir sélectionné une sous-suite de premières lettres.

> [!INDICATION]
> Conserver le préfixe antérieur au premier mot raccourci. Examiner séparément les bonnes paires qui seraient dans le préfixe, à cheval sur la coupure ou entre deux suffixes.

#### Solution

**Lecture de l’énoncé.** Notons $>_{\mathrm m}$ la relation stricte sur les mots. La première règle doit concerner les mots non vides, sinon elle donne $\varepsilon>_{\mathrm m}\varepsilon$. Même avec cette précision, la deuxième règle exige une comparaison **stricte** des suffixes. L’équivalence demandée ne résulte pas des règles imprimées.

Prenons l’alphabet $\mathbb N$ avec son ordre usuel. C’est un bel ordre par la question 1(b). Définissons une comparaison stricte entre mots en donnant priorité à la longueur puis, à longueur égale positive, en comparant uniquement la dernière lettre. Le mot le plus long, ou celui de plus grande dernière lettre en cas d’égalité des longueurs, domine l’autre.

Par exemple, pour cet ordre témoin, le mot $(2,0)$ et le mot $(7,0)$ ont les mêmes critères de comparaison. Ils sont distincts et incomparables. En revanche, $(7,1)$ domine les deux.

C’est un ordre strict qui reproduit celui de l’alphabet sur les mots d’une lettre. Tout mot non vide domine le mot vide. Préfixer deux suffixes strictement comparés conserve l’écart de longueur ou, à longueur égale, la comparaison stricte des dernières lettres. Enfin, si un suffixe majore un mot, ajouter une lettre en tête du suffixe donne un mot strictement plus long. Les trois règles sont satisfaites.

Or les mots de deux lettres $(i,0)$ forment une antichaîne infinie. Ils le font aussi dans le plus petit ordre engendré par les règles et les comparaisons de lettres, puisque cet ordre est inclus dans l’ordre témoin. **L’affirmation est donc fausse pour les seules règles données.**

**Complément de la deuxième règle.** Ajoutons le cas des suffixes égaux. Pour $a>_A b$, on autorise

$$
a\alpha>_{\mathrm m}b\alpha.
$$

Les règles ainsi complétées engendrent l’ordre strict associé au **plongement des mots**. On écrit $u\le_{\mathrm m}v$ si l’on peut associer aux positions de $u$ des positions strictement croissantes de $v$ de sorte que chaque lettre choisie majore celle qu’elle représente.

L’identité et la composition des injections donnent la réflexivité et la transitivité. Des plongements dans les deux sens imposent des longueurs égales. Les injections croissantes sont alors l’identité sur les positions et l’antisymétrie sur les lettres donne $u=v$.

Les règles donnent bien des plongements stricts. Réciproquement, raisonnons sur la longueur du mot d’arrivée. Le mot de départ vide est traité par la première règle pour une comparaison stricte. Si la première position d’arrivée est sautée, le mot de départ se plonge dans le suffixe, ce qui donne la règle 3. Si elle est utilisée, les premières lettres sont comparées au sens large. Les suffixes sont soit strictement comparés, soit égaux avec première lettre strictement plus grande à l’arrivée. L’induction et la règle 2 complétée couvrent ces deux cas.

Par exemple, $(1,3)$ se plonge dans $(2,0,3)$ en choisissant les positions 1 et 3. On peut à la fois sauter des lettres et en remplacer par de plus grandes. Pour plonger $(1,3)$ dans $(2,3)$, les deux suffixes après la première lettre coïncident. C’est exactement le cas ajouté.

**Équivalence pour le plongement.** Si les mots forment un bel ordre, toute suite de mots d’une lettre possède une bonne paire. Le plongement entre deux tels mots est exactement la comparaison des lettres. L’alphabet est donc un bel ordre par la question 1(c).

Réciproquement, supposons que l’alphabet soit un bel ordre et qu’il existe une suite mauvaise de mots. À chaque rang, choisissons un mot $w_i$ de longueur minimale parmi ceux qui permettent encore, après le préfixe fixé, un prolongement infini mauvais. La suite obtenue est mauvaise, car toute bonne paire apparaîtrait déjà dans un préfixe fini. Aucun mot n’est vide puisque le mot vide se plonge dans tout mot ultérieur.

Écrivons $w_i=a_i u_i$. Par la question 1(d), on peut extraire des premières lettres une sous-suite faiblement croissante, d’indices strictement croissants $i_0,i_1,\ldots$. Formons la suite

$$
z=(w_0,\ldots,w_{i_0-1},u_{i_0},u_{i_1},u_{i_2},\ldots).
$$

Le préfixe est vide si $i_0=0$. Puisque $u_{i_0}$ est strictement plus court que $w_{i_0}$, la minimalité impose une bonne paire dans cette nouvelle suite. Or les trois possibilités sont exclues.

- Deux mots du préfixe donneraient déjà une bonne paire initiale.
- Un mot du préfixe se plongeant dans $u_{i_q}$ se plongerait aussi dans $w_{i_q}$ en sautant sa première lettre.
- Supposons que $u_{i_p}$ se plonge dans $u_{i_q}$ pour $p<q$. Puisque $a_{i_p}\le_A a_{i_q}$, on obtiendrait un plongement de $w_{i_p}$ dans $w_{i_q}$ en appariant les premières lettres.

Cette contradiction établit que **les mots munis de l’ordre de plongement forment un bel ordre si et seulement si l’alphabet en forme un**.

> [!METHODE]
> Dans la dernière possibilité, le plongement des suffixes peut être une égalité. La preuve permet ainsi de retrouver le cas qui manque dans la règle imprimée, indépendamment du contre-exemple.

## Bilan

**Trois questions pour choisir une preuve de terminaison.**

1. **Que mesure-t-on ?** En 2.4, le contenu de la pile et sa hauteur fournissent un entier. En 2.7, la taille du premier arbre diminue dans chacun des appels de retenue. En 3.9, c’est l’arbre canonique tout entier que l’on compare.
2. **Sur quel ensemble l’ordre est-il bien fondé ?** Le dictionnaire suffit pour les listes décroissantes de la partie 3. Le contre-exemple de 3.2 montre pourquoi on doit vérifier que chaque étape reste dans l’ensemble choisi. L’ordre de la partie 4 accepte tous les arbres et son successeur ajoute un nœud à la racine.
3. **Que conserver lors d’un raisonnement par minimalité ?** Les questions 4.5 et 5.2 gardent le préfixe déjà choisi. Pour les arbres il suffit de vérifier le raccord avec une descente stricte. Pour les mots, il faut exclure toute bonne paire, même si ses deux indices sont éloignés.

**À savoir refaire.** Retrouver sur 83 la différence entre valeur et représentation, justifier l’arrêt d’une retenue en base 2 et démontrer la stabilisation d’une suite faiblement décroissante dans un ordre bien fondé. Ces trois exercices reprennent les outils essentiels du problème.

**Point de vigilance.** Le plongement autorise l’égalité des suffixes lorsque la première lettre augmente strictement. Sans ce cas, les mots $(i,0)$ de la dernière question empêchent de déduire l’équivalence annoncée.
