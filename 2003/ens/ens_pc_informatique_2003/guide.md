# ENS PC — Informatique 2003 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment trouver toutes les occurrences d’un motif en un seul parcours du texte ? Que gagne-t-on à préparer un index si les recherches se multiplient ? Ce sujet de quatre heures des ENS de Paris et Lyon (PC, groupe I) étudie les deux situations. Il comporte 26 questions. La numérotation recommence à 1 dans chaque partie.

- La **partie 1** fixe les notions de facteur et de répétition. Les premières questions sont accessibles dès que les bornes des boucles sont posées.
- La **partie 2** réutilise des égalités entre un préfixe et des facteurs déjà lus. Le calcul à la main de Q1 permet de vérifier l’algorithme de Q4.
- La **partie 3** construit un arbre des suffixes. Les questions 5 à 10 concentrent la difficulté. Elles demandent de comprendre quand une insertion est utile et de compter les déplacements dans l’arbre.
- La **partie 4** résout plusieurs problèmes par parcours d’arbre. On peut la traiter en admettant les résultats de la partie 3.

Les trois premières parties sont indépendantes. Une répartition possible est de consacrer 40 minutes à chacune des deux premières, 1 h 40 à la troisième, 50 minutes à la dernière et 10 minutes à la vérification des indices. Si la construction linéaire résiste, les questions 1 et 2 de la partie 4 restent abordables.

**Conventions de lecture.** Les indices commencent à 1. Les bornes sont incluses, donc $s[i..i+k]$ contient $k+1$ lettres. Pour un facteur de longueur $\ell$, sa dernière position est $i+\ell-1$. On corrige en conséquence les bornes imprimées pour la recherche de motifs et la sous-chaîne commune. En partie 1, Q1 et Q5 utilisent bien un décalage et non une longueur.

Le pseudo-code suit les conventions du sujet. Un test composé est évalué de gauche à droite et s’arrête dès que son résultat est connu. Une tranche désigne le mot par ses bornes. L’accès à une lettre et la représentation d’une tranche prennent un temps constant.

## Partie 1 — Quelques problèmes d’algorithmique des mots

**Rappel de cours.** Un facteur occupe des positions consécutives. Un préfixe est un facteur qui commence à la première position, un suffixe en est un qui finit à la dernière. Dans `aba`, le mot `aa` est une sous-suite, mais il ne constitue pas un facteur.

### Q1

> [!INDICATION]
> Commencer par le cas $k=0$. Combien de lettres faut-il alors comparer de chaque côté ?

> [!INDICATION]
> Séparer les tests qui portent sur les entiers des comparaisons qui nécessitent un accès à une lettre.

#### Solution

Les entrées $i,j,k$ sont positives ou nulles. Un départ nul est interdit. Comme le dernier décalage vaut $k$, les derniers indices consultés seront $i+k$ et $j+k$. Ils peuvent être égaux à la longueur du mot correspondant.

```text
COMPARE_SOUS_CHAÎNE(s, t, i, j, k)
    si i = 0 ou j = 0 ou i + k > |s| ou j + k > |t|
        renvoyer faux
    pour h de 0 à k
        si s[i + h] ≠ t[j + h]
            renvoyer faux
    renvoyer vrai
```

Au début du tour de décalage $h$, les $h$ premières paires concordent. Une différence suffit à rejeter la comparaison, et sortir normalement de la boucle garantit l’égalité sur toute la tranche.

Un rejet sur les indices ou sur la première lettre coûte un temps constant. Avec deux facteurs égaux, on compare toutes les paires. Le coût au pire est **$\Theta(k+1)$ en temps et $\Theta(1)$ en espace auxiliaire**.

> [!PIEGE]
> Le sujet autorise à extraire une tranche en temps constant. Il ne fournit comme test d’égalité élémentaire que la comparaison de deux caractères. Deux tranches distinctes peuvent représenter le même mot.

### Q2

> [!INDICATION]
> Fixer une occurrence du motif. Quelle contrainte reste-t-il sur le texte qui la précède et sur celui qui la suit ?

> [!INDICATION]
> Pour l’absence du motif, partir d’un automate reconnaissant sa présence. Vérifier qu’il lit tout mot en suivant un unique calcul.

#### Solution

Le motif $c$ est fixé. Si une occurrence débute en $i$, on décompose $t$ en $xcy$, où $x$ est le préfixe de longueur $i-1$ et $y$ la fin du texte après cette occurrence. Inversement, toute écriture $xcy$ donne une occurrence au départ $|x|+1$. Le langage des textes qui contiennent $c$ est

$$\boxed{\mathcal L=\mathcal A^*\{c\}\mathcal A^*}$$

**Rappel de cours.** Les langages finis sont rationnels. La classe des langages rationnels est stable par union finie, concaténation et étoile. L’alphabet étant fini, l’expression obtenue prouve la rationalité de $\mathcal L$.

Un langage rationnel est reconnu par un automate fini déterministe complet. Tout texte y atteint un unique état après lecture. En déclarant finals exactement les anciens états non finals, on reconnaît les textes qui ne contiennent pas $c$. **Les deux langages sont donc rationnels.**

Si $c=\varepsilon$, tout texte le contient, y compris le texte vide. Les langages obtenus sont $\mathcal A^*$ et $\varnothing$.

### Q3

> [!INDICATION]
> Aligner la dernière lettre de $c$ sur la dernière lettre du texte. En déduire le dernier départ à tester.

> [!INDICATION]
> Pour construire une liste dans l’ordre croissant avec l’ajout en tête, choisir le sens de parcours des départs.

#### Solution

Pour $m=|c|$ non nul, on veut comparer $m$ lettres à partir de $i$. L’indice $i+m-1$ doit rester inférieur ou égal à $n=|t|$. Les départs admissibles vont donc de 1 à $n-m+1$. La dernière lettre du motif a pour décalage $m-1$.

```text
RECHERCHE(c, t)
    m ← |c|
    n ← |t|
    si m = 0
        renvoyer la liste des entiers de 1 à n + 1
    R ← []
    pour i de n − m + 1 à 1 par pas de −1
        si COMPARE_SOUS_CHAÎNE(t, c, i, 1, m − 1)
            R ← i :: R
    renvoyer R
```

Un départ est ajouté exactement lorsque les $m$ lettres coïncident. On examine tous les départs, même après un succès. Par exemple, `aa` est trouvé aux positions 1 et 2 de `aaa`. Le pas de la boucle évite toute répétition d’un même indice.

Si le motif est plus long que le texte, la boucle est vide. Pour un motif vide, l’appel à Q1 demanderait un décalage négatif. On traite directement les $n+1$ coupures, avant la première lettre, entre deux lettres et après la dernière.

Pour $1\le m\le n$, chacun des $n-m+1$ tests coûte au plus un temps proportionnel à $m$. L’ajout en tête est constant. Le coût au pire est donc **$O(m(n-m+1))$, en particulier $O(mn)$**. L’énumération pour le motif vide coûte $O(n+1)$.

> [!PIEGE]
> Si le texte et le motif sont identiques et non vides, il faut effectuer exactement un essai. Une boucle qui finit en $n-m$ n’en effectuerait aucun.

### Q4

> [!INDICATION]
> La borne demandée n’est pas symétrique en $n$ et $m$. Dans quel mot faut-il énumérer les candidats pour que les puissances supplémentaires portent sur $m$ ?

> [!INDICATION]
> Réutiliser la recherche précédente comme test d’existence. Choisir l’ordre des longueurs pour pouvoir s’arrêter au premier succès.

#### Solution

On prend $n=|s|$ et $m=|t|$. Tout facteur commun est un facteur de $t$ dont la longueur ne dépasse pas la plus petite des deux longueurs. On peut donc essayer chaque tranche de $t$ et chercher son contenu dans $s$.

```text
pour ℓ de min(n, m) à 1 par pas de −1
    pour j de 1 à m − ℓ + 1
        u ← t[j..j + ℓ − 1]
        si RECHERCHE(u, s) ≠ []
            renvoyer u
renvoyer ε
```

Quand on trouve un candidat, son appartenance aux deux mots est établie, et toutes les longueurs strictement supérieures ont déjà échoué ou étaient impossibles. Plusieurs solutions de même longueur peuvent exister. Le sujet en demande une seule. À défaut de succès, $\varepsilon$ est commun aux deux mots.

Il y a $m-\ell+1$ facteurs de longueur $\ell$ comptés avec leurs positions. Le nombre total d’essais est majoré par

$$m+(m-1)+\cdots+1=\frac{m(m+1)}{2}$$

Pour une longueur donnée, la recherche d’un candidat coûte $O(n\ell)$, donc $O(nm)$. Le coût global est **$O(nm^3)$** lorsque les mots sont non vides. Si l’un est vide, on renvoie aussitôt $\varepsilon$.

### Q5

> [!INDICATION]
> Fixer la distance entre les deux occurrences. Que devient cette distance lorsqu’on les prolonge simultanément d’une lettre ?

> [!INDICATION]
> Écrire deux copies décalées du mot et marquer les colonnes où les lettres sont égales. Examiner les deux extrémités de chaque suite de marques.

> [!INDICATION]
> Deux triplets différents peuvent désigner le même mot. Pour identifier ce mot par son contenu, penser à un arbre dans lequel on lit une lettre par arête.

#### Solution

Posons $n=|s|$ et $d=i_2-i_1$. Pour cet écart, on compare $s[p]$ et $s[p+d]$ pour $p$ allant de 1 à $n-d$. Si l’égalité est vraie de $a$ à $p-1$ inclus, les deux copies du facteur commencent en $a$ et $a+d$. La longueur vaut $p-a$ et le décalage de la dernière lettre vaut $p-a-1$.

```text
R ← []
pour d de 1 à n − 1
    p ← 1
    tant que p ≤ n − d
        si s[p] ≠ s[p + d]
            p ← p + 1
        sinon
            a ← p
            tant que p ≤ n − d et s[p] = s[p + d]
                p ← p + 1
            R ← (a, a + d, p − a − 1) :: R
renvoyer R
```

**Maximalité.** Au début de chaque plage, soit $a=1$, soit la comparaison précédente a échoué. Une extension à gauche est impossible. La boucle interne s’arrête par différence ou par épuisement de la seconde copie, donc l’extension à droite est également impossible. Réciproquement, un triplet maximal ne peut commencer ou finir à l’intérieur d’une telle plage. Il est donc émis au passage de son écart.

Par exemple, sur `aaaa` et pour $d=1$, trois colonnes successives concordent. On émet $(1,2,2)$, qui représente `aaa`. Les deux copies se chevauchent. L’écart 2 donne `aa` et l’écart 3 donne `a`.

**Coût.** Les deux boucles portant sur $p$ partagent le même compteur, qui ne recule jamais. La somme des longueurs parcourues est

$$(n-1)+(n-2)+\cdots+1=\frac{n(n-1)}2$$

Le temps est **$\Theta(n^2)$**, l’espace constant hors liste de sortie.

**Détection des doublons.** Construisons un arbre de préfixes non compacté en insérant les suffixes de $s$ lettre par lettre. À chaque sommet, on réutilise le fils de la lettre lue s’il existe, sinon on le crée. Pendant l’insertion du suffixe de départ $a$, on enregistre dans $V[a,\ell]$ la référence au sommet atteint après $\ell$ lettres.

Pour chaque triplet $(a,b,j)$ de la liste, on incrémente le compteur du sommet $V[a,j+1]$. Un mot détermine un unique chemin, quel que soit son départ dans $s$. Les sommets dont le compteur dépasse 1 désignent donc exactement les mots produits plusieurs fois. La somme des longueurs de tous les suffixes est quadratique. L’alphabet étant fixe, le temps et l’espace de cette détection sont **$O(n^2)$**.

> [!METHODE]
> Distinguer une occurrence, un couple d’occurrences et le mot qu’elles ont en commun. Par exemple, dans `abacada`, plusieurs paires de positions portent la répétition maximale `a`. Un même sommet de l’arbre reçoit alors plusieurs incréments.

## Partie 2 — Algorithme avancé pour la recherche de motifs

Le nombre $L(i)$ mesure combien de lettres consécutives du préfixe de $s$ on retrouve à partir de la position $i$. La table des $L(i)$ est aussi appelée **table Z**. L’enjeu est de ne pas recommencer la comparaison au début du préfixe pour chaque position.

**Rappel de cours.** Dans une analyse amortie, on borne le coût total d’une suite d’opérations. Une itération peut être longue si elle fait progresser une quantité bornée dont les itérations suivantes profitent.

### Q1

> [!INDICATION]
> Repérer d’abord les positions où la première lettre du mot réapparaît. Pour chacune, comparer la suite des lettres au début du mot.

> [!INDICATION]
> Tenir un second relevé pour les extrémités droites. Ne changer de départ que si la nouvelle extrémité est strictement plus loin.

#### Solution

On lit `aabcaabdaaabc`, soit les blocs `aabc`, `aabd` et `aaabc`. Un suffixe qui commence par `b`, `c` ou `d` a une longueur commune nulle avec le préfixe. Pour les six autres départs après la première lettre, les comparaisons donnent les résultats suivants.

```text
Départ   Préfixe commun    Arrêt
   2           a           b face à a
   5           aab         d face à c
   6           a           b face à a
   9           aa          a face à b
  10           aabc        fin du mot
  11           a           b face à a
```

Pour tout départ $j$ de longueur non nulle, la dernière position atteinte est $j+L(j)-1$. Au départ 5, la fenêtre retenue passe de $[2,2]$ à $[5,7]$. Le départ 6 n’améliore pas cette fenêtre. Elle passe ensuite à $[9,10]$ puis à $[10,13]$. On obtient la table complète.

```text
i     |  2  3  4  5  6  7  8  9 10 11 12 13
s[i]  |  a  b  c  a  a  b  d  a  a  a  b  c
L(i)  |  1  0  0  3  1  0  0  2  4  1  0  0
g_i   |  2  2  2  5  5  5  5  9 10 10 10 10
d_i   |  2  2  2  7  7  7  7 10 13 13 13 13
```

> [!PIEGE]
> Un $L(i)$ nul n’efface pas le record précédent. Les indices $g_i$ et $d_i$ décrivent le meilleur bord droit obtenu depuis le départ 2, même si ce bord est déjà derrière $i$.

### Q2

> [!INDICATION]
> Quand $k$ est à droite de la fenêtre précédente, compter les lettres communes avant la première différence. Prévoir aussi le cas où le suffixe se termine.

#### Solution

On abrège $g_{k-1}$ en $g$ et $d_{k-1}$ en $d$. On initialise ces deux valeurs à zéro avant le départ 2. Ici $k>d$, donc la fenêtre précédente ne donne aucune lettre du nouveau facteur.

La première comparaison oppose $s[k]$ à $s[1]$. Si la première différence est de rang $i$, les $i-1$ comparaisons précédentes ont réussi. Si le suffixe est épuisé sans échec, il contenait $n-k+1$ lettres. On attribue alors à $i$ la valeur $n-k+2$, sans consulter $s[n+1]$.

$$\boxed{L(k)=i-1}$$

- Si $i=1$, le facteur commun est vide. La définition du maximum exclut ce départ. On garde **$(g_k,d_k)=(g,d)$**.
- Si $i>1$, même la première lettre est au-delà de l’ancien bord. La dernière est à la position $k+(i-1)-1$. On prend **$(g_k,d_k)=(k,k+i-2)$**.

### Q3

> [!INDICATION]
> Écrire sous la fenêtre $s[g..d]$ la copie du préfixe qui lui est égale. À quelle position du préfixe correspond la colonne de $k$ ?

> [!INDICATION]
> Distinguer une première différence située dans la fenêtre d’une première différence qui pourrait se situer au-delà.

> [!INDICATION]
> Pour c, numéroter les lettres du préfixe en partant de 1 sous la position $k$. Vérifier ainsi l’indice à comparer avec la première lettre qui suit la fenêtre.

#### Solution

**a. Changement d’origine.** On conserve les notations $g$ et $d$ de Q2. Cette fois $k\le d$. Puisque le préfixe recopié commence en $g$, on sait que

$$s[g..d]=s[1..L(g)]$$

Après suppression de $k-g$ lettres de part et d’autre, on obtient

$$\boxed{s[k..d]=s[k-g+1..L(g)]}$$

Appelons $r=k-g+1$ la position correspondante et $b=d-k+1$ le nombre de lettres disponibles. Comme le départ $g$ se situe entre 2 et $k-1$, l’indice $r$ est lui aussi compris entre 2 et $k-1$. La valeur $L(r)$ est déjà connue.

**b. Différence dans la fenêtre.** Supposons $L(r)<b$. Les $L(r)$ lettres égales au préfixe se retrouvent en $k$. La différence qui suit se retrouve elle aussi, car la lettre d’indice $k+L(r)$ appartient encore à la fenêtre. C’est ce dernier point qui autorise à conclure à une égalité de longueurs.

$$\boxed{L(k)=L(r)}$$

Si le facteur est non vide, son extrémité est au plus $d-1$. On conserve **$(g_k,d_k)=(g,d)$**.

**c. Toute la partie disponible coïncide.** Si $L(r)\ge b$, les $b$ premières lettres conviennent. Au-delà, la copie de a ne garantit plus rien. La lettre située en $d+1$ doit être comparée à la lettre de rang $b+1$ du préfixe. Plus généralement, pour une position $\ell$ dans le mot, le rang du préfixe est $\ell-k+1$.

On corrige donc le minimum imprimé en prenant pour $j$ la première position de $d+1$ à $n$ où $s[\ell]\ne s[\ell-k+1]$, ou $n+1$ si toutes les comparaisons réussissent. La dernière lettre commune occupe la position $j-1$.

$$\boxed{L(k)=j-k}$$

$$\boxed{d_k=j-1}$$

Si $j>d+1$, le nouveau départ a dépassé le record et **$g_k=k$**. Si $j=d+1$, le record est seulement égalé et **$g_k=g$**.

Dans le mot de Q1, au départ 10, la fenêtre est $[9,10]$. Une seule lettre est garantie et $L(2)=1$. Les comparaisons suivantes retrouvent `abc`. On arrive au bout du mot, ce qui porte la longueur commune à 4.

> [!PIEGE]
> En cas d’égalité du bord droit, $j$ et $k$ ne déterminent pas à eux seuls le départ à retenir. Dans `aaaaa` et `aabaa`, au départ 5, on a dans les deux cas $j=6$. Le record a pourtant été établi en 2 pour le premier mot et en 4 pour le second.

### Q4

> [!INDICATION]
> Utiliser une variable $h$ pour le nombre de lettres déjà justifiées. Identifier le cas où la différence suivante est, elle aussi, connue.

> [!INDICATION]
> Pour la complexité, compter séparément les comparaisons réussies et les comparaisons qui terminent une extension.

#### Solution

Hors de la fenêtre, on ne connaît aucune lettre. Dans la fenêtre, on peut reprendre la plus petite des deux longueurs $L(r)$ et $b$. Si cette valeur laisse la comparaison suivante dans la fenêtre, Q3b garantit qu’elle échouerait. Dans tous les autres cas, on doit tenter une extension.

```text
PRÉFIXES(s)
    n ← |s|
    g ← 0
    d ← 0
    pour k de 2 à n
        h ← 0
        si k ≤ d
            h ← min(L[k − g + 1], d − k + 1)
        si k + h > d
            tant que k + h ≤ n et s[k + h] = s[h + 1]
                h ← h + 1
        L[k] ← h
        si h > 0 et k + h − 1 > d
            g ← k
            d ← k + h − 1
        G[k] ← g
        D[k] ← d
    renvoyer L, G, D sur les indices de 2 à n
```

**Correction.** Au début du tour $k$, les tableaux contiennent les réponses jusqu’à $k-1$, et $g,d$ sont les deux bornes retenues après ce départ. Les questions 2 et 3 calculent la valeur exacte de $h$ dans les trois cas. Le dernier test exclut les longueurs nulles et conserve l’ancien départ en cas d’égalité, ce qui rétablit l’invariant.

L’accès à $L[k-g+1]$ n’a lieu que dans la fenêtre, à un indice déjà calculé. La condition de la boucle protège $s[k+h]$ et aussi $s[h+1]$, puisque $k$ vaut au moins 2.

**Coût.** Pour un départ donné, toutes les comparaisons réussies portent sur des positions strictement à droite de l’ancien $d$. Après l’extension, ces positions sont couvertes par le nouveau bord droit. Elles ne seront plus examinées comme positions nouvelles. Il y a donc au plus $n$ succès au total. Un départ fournit au plus un échec, d’où au plus $n-1$ échecs. Le calcul effectue **$O(n)$ comparaisons et opérations** et utilise $O(n)$ cases.

> [!METHODE]
> Pour justifier une boucle imbriquée de coût total linéaire, indiquer précisément ce qui progresse. Ici $h$ peut repartir de zéro, tandis que le bord droit $d$ ne recule jamais.

### Q5

> [!INDICATION]
> Dans le mot composé, repérer la position de la première lettre du texte. Examiner ce qui se passerait si un préfixe commun dépassait la longueur du motif.

#### Solution

Construisons $S=P\#T$, avec $m=|P|$ et $n=|T|$. Le séparateur est en position $m+1$, la première lettre de $T$ en position $m+2$. La position $i$ du texte devient donc $m+1+i$.

Pour un motif non vide, une occurrence au départ $i$ donne au moins $m$ lettres communes avec le préfixe de $S$. Une lettre supplémentaire devrait être égale à $\#$, impossible dans $T$. Réciproquement, $m$ lettres communes suffisent pour reconnaître $P$. Le critère est donc

$$\boxed{L(m+1+i)=m}$$

On parcourt une seule fois les positions correspondant au texte et on conserve les départs qui passent ce test. Il donne aussi les occurrences qui se chevauchent. Par exemple, dans `aba#ababa`, les positions 5 et 7 du mot composé donnent les départs 1 et 3 de `aba` dans `ababa`.

Le cas du motif vide se règle par la liste des $n+1$ coupures. Le calcul de Q4 porte sur $m+n+1$ lettres. **Le temps et l’espace sont $O(m+n)$.**

## Partie 3 — Arbre des suffixes

**Rappel de cours.** Dans un arbre de préfixes, deux mots partagent le chemin correspondant à leur préfixe commun. On peut compacter une chaîne de sommets sans bifurcation en une arête portant plusieurs lettres. Ici, le nœud fils mémorise les deux indices de cette arête dans le mot $s$, de longueur $N$. Pour $N=0$, on renvoie la racine seule. La suite concerne $N\ge1$.

On distinguera deux mots pour un même nœud $v$.

- $E(v)$ est le mot déjà lu **avant** son étiquette. C’est l’« étiquette depuis la racine » définie page 4.
- $W(v)$ est le mot lu **à la fin** de son étiquette. Il repère le sommet auquel on bifurque si $v$ a des fils.

Tout fils $w$ de $v$ vérifie $E(w)=W(v)$. À la racine les deux mots sont vides. Les liens suffixes relieront des sommets désignés par $W$.

### Q1

> [!INDICATION]
> Numéroter les dix lettres du mot imprimé. Commencer avec une seule arête qui les porte toutes. Pour chaque étape, ne dessiner que ce qui change.

> [!INDICATION]
> Lors d’une divergence au milieu d’une arête, préserver son ancienne fin et ses anciens descendants. Vérifier l’ordre des deux fils dans la fonction `ajoute`.

#### Solution

Le mot du sujet est `mississipi`. L’indexation est la suivante.

```text
Indice   1  2  3  4  5  6  7  8  9 10
Lettre   m  i  s  s  i  s  s  i  p  i
```

Au départ, la racine a pour unique fils $[1,10]$. À l’étape 2, le mot `mi` se lit déjà sur cette arête. Le stade 2 ajoute une branche commençant par `i`. L’étape 3 introduit de même une branche en `s`. L’étape 4 n’ajoute rien, car la lettre `s` a déjà son chemin.

À l’étape 5, le stade 4 demande `si`. La branche qui part de la position 3 commence par `ss`. On la coupe après son premier `s`, ce qui donne un premier fils $[4,10]$ pour l’ancienne suite et un second $[5,10]$ pour la nouvelle.

Les étapes 6 à 8 n’ajoutent rien. À l’étape 9, la lettre `p` entraîne les modifications suivantes.

```text
Stade   Mot lu avant p   Modification
  5          issi        Scission après issi
  6          ssi         Scission après ssi
  7          si          Scission après si
  8          i           Scission après i
  9          ε           Ajout en tête à la racine
```

Chaque nouvelle feuille de cette étape porte $[9,10]$. L’étape 10 trouve tous ses chemins. Voici **l’arbre final**. Le nombre entre parenthèses donne l’origine du suffixe lu depuis la racine.

```text
[1,0] ε
├── [9,10] pi                   (9)
├── [3,3] s
│   ├── [4,5] si
│   │   ├── [6,10] ssipi        (3)
│   │   └── [9,10] pi           (6)
│   └── [5,5] i
│       ├── [6,10] ssipi        (4)
│       └── [9,10] pi           (7)
├── [2,2] i
│   ├── [3,5] ssi
│   │   ├── [6,10] ssipi        (2)
│   │   └── [9,10] pi           (5)
│   └── [9,10] pi               (8)
└── [1,10] mississipi           (1)
```

Pour contrôler la feuille d’origine 4, on lit successivement `s`, `i` et `ssipi`, soit `sissipi`. Pour le suffixe d’origine 10, il suffit de lire `i` et de s’arrêter au sommet de l’arête $[2,2]$. Il y a donc neuf feuilles pour dix suffixes non vides.

> [!PIEGE]
> Les bornes stockées sur une feuille décrivent uniquement la dernière arête. Plusieurs feuilles portent `pi`, alors que leurs chemins complets depuis la racine sont différents.

### Q2

> [!INDICATION]
> Examiner l’effet de chacune des deux modifications de la fonction `ajoute` sur les chemins qui existaient déjà. Pour un départ fixé, regarder ce que garantissait l’étape précédente.

#### Solution

L’insertion d’une nouvelle branche ne touche à aucun ancien chemin. Lors d’une scission en $z$, l’étiquette $s[a..b]$ est remplacée sur les anciens chemins par la succession de $s[a..z]$ et $s[z+1..b]$. L’ancienne liste des fils est reportée sous le second morceau. Le mot lu ne change donc pas.

Montrons par récurrence qu’après l’étape $i$, tous les suffixes du préfixe $s[1..i]$ sont lisibles. Pour la première lettre, l’initialisation fournit même le mot entier sur une arête.

Au stade $j$ de l’étape $i$, deux situations se présentent.

- Si $j<i$, le chemin $s[j..i-1]$ existait en fin d’étape précédente et les premiers appels de l’étape courante l’ont conservé.
- Si $j=i$, le chemin demandé avant l’appel est vide. Il finit à la racine.

Ainsi, **avant l’appel, le chemin $s[j..i-1]$ existe**. Soit la lettre suivante est déjà accessible, soit `ajoute` installe à cet endroit une arête commençant par $s[i]$. Dans les deux cas, on peut lire $s[j..i]$ après l’appel. En traitant tous les départs, on achève la récurrence.

> [!METHODE]
> On obtient aussi tous les facteurs de $s[1..i]$. Pour lire $s[a..b]$, suivre le chemin du suffixe de départ $a$ et s’arrêter après $b-a+1$ lettres, au besoin à l’intérieur d’une arête.

### Q3

> [!INDICATION]
> Pour chaque création de fils, chercher quelle égalité de lettres aurait permis de poursuivre le chemin sans modifier l’arbre.

> [!INDICATION]
> Quand la dernière lettre d’un mot est aussi la dernière d’une arête, préciser à quel nœud rattacher l’arrêt.

#### Solution

La racine initiale n’a qu’un fils. Supposons que les initiales des fils soient deux à deux distinctes avant un appel.

- Si `flag` est faux, rien ne change.
- Si on ajoute un fils en bout d’étiquette, aucun ancien fils ne commence par $s[i]$, sinon `trouve` aurait réussi.
- Si on coupe une étiquette après la position $z$, les nouveaux fils commencent par $s[z+1]$ et $s[i]$. Ces lettres diffèrent puisque le chemin a échoué à cet endroit. L’arête raccourcie garde son initiale et la liste reportée garde ses propriétés.

**Les initiales sont donc deux à deux distinctes sous chaque sommet.** Pour lire un mot, la première lettre restant à consommer détermine au plus un fils. Sur une arête, une seule suite est possible. Par conséquent chaque mot lisible détermine un seul chemin.

Pour en désigner la fin, on retient le nœud qui porte la dernière lettre lue, y compris si ce nœud est une feuille. Pour le mot vide, on retient la position 0 de la racine. On a ainsi **unicité du nœud et de la position**.

La formulation avec deux préfixes au sens large demande une précision. Pour un mot $t$ non vide, on doit exiger que $E(v)$ soit un préfixe **strict** de $t$ et que $t$ soit préfixe de $W(v)$. Dans l’arbre de Q1, si l’on autorisait à ne rien lire dans le dernier nœud, `i` pourrait être attribué au sommet `i` et aussi au fils interne d’étiquette propre `ssi`. La règle de la dernière lettre consommée élimine cette ambiguïté.

### Q4

> [!INDICATION]
> Compter les couples d’indices parcourus. Pour borner le prix d’un appel, relier le nombre d’arêtes franchies au nombre de lettres lues.

#### Solution

À l’étape $i$, les stades vont de 1 à $i$. Le nombre d’appels est donc

$$2+3+\cdots+N=\frac{N(N+1)}{2}-1$$

Hors de la racine, les étiquettes ne sont jamais vides. Tout passage complet d’une arête consomme au moins une lettre. Pour un chemin d’au plus $N$ lettres, `trouve` a donc un coût $O(N)$ selon l’hypothèse de l’énoncé. Les changements de bornes et les manipulations des listes de fils prennent un temps constant. On en déduit **$O(N^3)$ opérations**.

### Q5

> [!INDICATION]
> Lorsqu’on crée une feuille, repérer jusqu’où va son étiquette. Quelle portion du mot reste alors disponible pour les étapes futures ?

> [!INDICATION]
> Suivre les origines des feuilles présentes au début d’une étape. Lors d’une scission, calculer où commence le morceau qui reste sur la feuille ancienne.

#### Solution

Un stade $\ell$ de l’étape $m$ teste $s[\ell..m]$. Dans le cas 1, on le lit jusqu’à la position $m$ d’une feuille. Dans le cas 2, on crée une branche. Dans le cas 3, on réussit la lecture sans être dans le cas 1.

**Origine d’une feuille.** Au stade $\ell$, une insertion prolonge le chemin $s[\ell..m-1]$ par toute l’arête $[m,N]$. Le mot lu jusqu’à la feuille est donc $s[\ell..N]$. On dit que son origine est $\ell$. Les scissions ultérieures conservent ce mot. Sur une feuille d’origine $p$, l’arête terminale se termine en $N$, si bien qu’une lecture de $q$ lettres depuis la racine qui s’achève sur cette arête finit à l’indice $p+q-1$.

**Invariant pour Q5 et Q6.** Au début de l’étape $m$, les feuilles ont pour origines exactement $1,\ldots,h$ et chaque arête terminale commence au plus en $m-1$. C’est vrai pour l’étape 2, avec une seule feuille d’origine 1.

Pour $\ell$ allant de 1 à $h$, le chemin $s[\ell..m]$ se lit sur le suffixe déjà installé. Son dernier caractère tombe sur l’arête terminale, puisque le début de celle-ci est au plus $m-1$. La position d’arrêt est exactement $m$. Ces $h$ stades sont en cas 1 et laissent l’arbre intact.

Ensuite, tant que les tests échouent, chaque cas 2 installe la prochaine origine manquante, avec une arête qui commence en $m$. Si l’on coupe directement l’arête terminale d’une feuille plus ancienne d’origine $p$, le chemin commun a $m-\ell$ lettres. Le morceau reporté sur cette ancienne feuille commence donc à l’indice

$$b'=p+m-\ell$$

Ce début est strictement inférieur à $m$ puisque $p<\ell$. Si la scission porte sur une arête interne, les bornes des feuilles restent inchangées. Toutes les arêtes terminales commencent donc au plus en $m$.

Q6 montre ci-dessous que le premier succès après les origines déjà installées termine les modifications de l’étape. L’invariant est alors transmis à l’étape $m+1$, avec une valeur de $h$ au moins aussi grande. **Un stade en cas 1 reste en cas 1 aux étapes suivantes.**

### Q6

> [!INDICATION]
> Choisir une feuille sous le point où le chemin a réussi. À quelle position se termine la copie du mot lue sur le suffixe de cette feuille ?

> [!INDICATION]
> Enlever les premières lettres de cette copie et appliquer la conséquence de Q2 sur les facteurs du préfixe déjà traité.

#### Solution

Dans la récurrence de Q5, considérons le premier succès au-delà des $h$ stades initiaux, après d’éventuelles insertions. À ce stade $\ell$, les origines présentes sont exactement $1,\ldots,\ell-1$.

Puisque la lecture réussit, on peut la prolonger jusqu’à une feuille d’origine $p<\ell$. Le mot $s[\ell..m]$ apparaît ainsi à partir de $p$. Sa dernière lettre se trouve en

$$p+(m-\ell)\le m-1$$

Le chemin, s’il finit sur une feuille, n’y atteint donc pas la position $m$. Ce succès est un cas 3.

La copie trouvée est entièrement incluse dans $s[1..m-1]$. En lui retirant successivement ses premières lettres, on obtient des occurrences des mots demandés aux stades $\ell+1,\ldots,m$ dans ce même préfixe. Tous leurs chemins existent par Q2. Il n’y aura donc plus d’insertion. Pour chacun de ces stades, toutes les origines disponibles sont encore strictement plus petites que le départ demandé. Le calcul précédent exclut à nouveau le cas 1.

**Le cas 3 persiste jusqu’à la fin de l’étape.** Cette preuve utilise l’invariant à l’entrée de l’étape seulement, ce qui termine la récurrence commune aux deux questions.

### Q7

> [!INDICATION]
> Représenter une étape par la suite des numéros de cas rencontrés. Où commencent les seuls appels qui modifient l’arbre ? À quel moment peut-on arrêter la boucle ?

#### Solution

D’après Q5 et Q6, une étape commence par des cas 1, se poursuit par zéro ou plusieurs cas 2 et se termine éventuellement par des cas 3. Seul le cas 2 modifie l’arbre. Pour `mississipi`, l’étape 5 donne la suite `1 1 1 2 3`. À l’étape 6, le quatrième stade fait déjà partie des cas 1.

On mémorise dans $h$ le nombre d’origines installées. On initialise $A$ avec la feuille $[1,N]$ et on complète `ajoute` par l’instruction `renvoyer flag`. La valeur vraie indique une insertion. On peut alors remplacer les deux boucles par le code suivant.

```text
h ← 1
pour m de 2 à N
    tant que h < m
        si ajoute(A, s, m, h + 1) = faux
            sortir de la boucle tant que
        h ← h + 1
renvoyer A
```

En cas de succès, on quitte uniquement la boucle intérieure. On réessaiera donc le même départ à l’étape suivante, avec une lettre de plus. En cas d’ajout au dernier stade, $h$ atteint $m$ et la boucle se termine d’elle-même.

Il y a au plus $N-1$ augmentations de $h$ et au plus un appel sans ajout par étape. On exécute donc **au plus $2(N-1)$ appels**. Chacun peut encore coûter $O(N)$ si l’on repart de la racine, ce qui donne **$O(N^2)$ opérations**.

> [!METHODE]
> La double boucle de départ effectuait déjà un nombre quadratique de stades. Le gain vient ici du passage à un nombre linéaire de stades effectivement exécutés. Il reste à réduire le coût cumulé des recherches de chemins.

### Q8

> [!INDICATION]
> Une scission est motivée par deux prolongements différents d’un même mot. Supprimer la première lettre de ce mot en gardant les deux prolongements.

> [!INDICATION]
> L’un des deux chemins vient d’une feuille plus ancienne. Utiliser sa position d’origine pour montrer qu’après suppression de la première lettre ce chemin existe déjà.

#### Solution

À l’étape $i+1$, stade $j$, posons $X=s[j..i]$ et écrivons $X=aY$ avec $Y=s[j+1..i]$. La création d’un branchement signifie que l’on pouvait lire $Xc$ pour une certaine lettre $c$, mais que l’on doit introduire une autre continuation $b=s[i+1]$.

Sur la feuille ancienne qui porte $Xc$, le départ $p$ est strictement inférieur à $j$. La dernière position de cette occurrence vérifie

$$p+(i+1-j)\le i$$

En retirant la première lettre, on voit que $Yc$ est un facteur de $s[1..i]$. Son chemin existe donc déjà d’après Q2. Le stade $j+1$ de l’étape courante demande précisément $Yb$. À son issue, ce chemin existe, qu’il ait fallu l’ajouter ou non.

Puisque $b\ne c$, les deux chemins doivent se séparer juste après $Y$. Une bifurcation ne peut se produire à l’intérieur d’une arête. **Il y a donc au plus tard à ce stade un sommet interne dont le mot complet est $Y$.** Quand $X$ est réduit à une lettre, le sommet visé est la racine.

Dans `mississipi`, l’étape 9 fait apparaître successivement les branchements `issi`, `ssi`, `si` et `i`. On peut relier chacun au suivant, puis `i` à la racine. Chaque lien enlève exactement la première lettre.

**Lecture avec l’étiquette $E$ du sujet.** Supposons que la scission crée effectivement un fils interne dont l’étiquette $E$ vaut $X$. Ce fils reprend l’ancienne suite de l’arête avec ses descendants. Il correspond donc à un branchement plus ancien de mot $XZ$, pour un mot non vide $Z$. Lors de la création de ce branchement, le raisonnement précédent a garanti le branchement $YZ$ au plus tard au stade suivant, donc au plus tard au stade $j$ actuel.

Après le stade $j+1$, les deux branchements $Y$ et $YZ$ existent. Le premier fils rencontré en allant de $Y$ vers $YZ$ est interne, puisqu’il est le sommet de $YZ$ ou l’un de ses ancêtres. Il a exactement $Y$ pour étiquette $E$. On retrouve ainsi l’implication demandée avec la définition de la page 4.

> [!PIEGE]
> La bifurcation est repérée par $W$, tandis que ses fils portent ce même mot comme étiquette $E$. Pour `aab`, le branchement `a` créé à l’étape 3 a deux feuilles pour fils. Exiger systématiquement un fils interne dont le mot $E$ serait `a` exclurait cet exemple.

### Q9

> [!INDICATION]
> L’effet du lien sur le nombre de lettres est immédiat. Pour les nœuds, appliquer aussi la suppression de la première lettre aux préfixes qui correspondent à des sommets du premier chemin.

#### Solution

**Rappel de cours.** Une arête compactée peut représenter plusieurs lettres. La profondeur en lettres compte les lettres de $W(v)$. La quantité $\operatorname{Prof}(v)$ du sujet compte les nœuds du chemin, racine et sommet d’arrivée compris. Retrancher 1 à cette dernière donne la profondeur en arêtes.

Soit un lien de $v_1$ vers $v_2$. Écrivons $W(v_1)=aY$, donc $W(v_2)=Y$. Parcourons les sommets qui mènent à $v_1$, en omettant la racine et en gardant $v_1$. Chacun porte un mot $aU$, avec $U$ préfixe de $Y$.

D’après Q8, en fin d’étape, chacun de ces mots $U$ correspond à un sommet explicite. Ces sommets appartiennent au chemin menant à $v_2$. Ils sont distincts car les longueurs des mots $aU$ augmentent strictement. L’un des $U$ peut être vide, auquel cas il correspond à la racine.

On vient d’associer à tous les sommets du premier chemin, sauf un, des sommets distincts du second. Ainsi

$$\boxed{\operatorname{Prof}(v_1)-\operatorname{Prof}(v_2)\le 1}$$

Si l’on représente les mots par les étiquettes $E$ de deux fils, la relation sur les mots est celle qui lie les mots $W$ de leurs pères. Passer des pères aux fils ajoute une unité aux deux profondeurs et conserve la différence.

L’argument s’applique également pendant la construction à tout lien dont les ancêtres ont déjà leurs liens. On vérifiera cette condition pour les liens suivis en Q10.

### Q10

> [!INDICATION]
> Au début d’un stade, presque tout le chemin à tester est déjà connu. Représenter son extrémité par le dernier sommet entièrement atteint et le début de l’arête suivante déjà parcouru.

> [!INDICATION]
> En cas d’insertion, enlever la première lettre du chemin connu. Distinguer le cas où elle se trouve dans le mot du dernier sommet de celui où ce sommet est la racine.

> [!INDICATION]
> Pour le coût, suivre l’évolution de la profondeur en arêtes du dernier sommet atteint. Compter ce que font perdre les liens suffixes et ce que font gagner les descentes.

#### Solution

**1. Mémoriser la recherche en cours.** On conserve l’ordre des appels de Q7. À l’étape $m$, le stade à traiter est $j=h+1$. Le chemin déjà connu est celui du facteur $X=s[j..m-1]$. Il reste à tester la lettre $s[m]$.

On représente le point d’arrivée de $X$ par un sommet $v$ et un reste $u$ tels que

$$X=W(v)u$$

Le sommet $v$ est le dernier sommet entièrement atteint. Si $u$ n’est pas vide, c’est un préfixe strict de l’arête suivante. Il suffit de mémoriser sa longueur, car il se termine en $m-1$ dans le mot courant. Le couple est appelé **point actif**. À l’étape 2, pour le premier stade conservé, c’est la racine avec un reste vide.

Le sommet $v$ est interne. En effet, une feuille témoignant de la présence de $X$ a une origine $p<j$. Le suffixe qu’elle porte va jusqu’à $N$ et possède donc encore au moins une lettre après cette lecture. On n’aura besoin de liens suffixes qu’entre sommets internes.

**2. Tester une lettre.** Si $u$ est vide, il suffit de chercher parmi les fils de $v$ une arête d’initiale $s[m]$. Sinon, l’initiale de $u$ désigne une arête unique. On compare $s[m]$ à la lettre d’indice $\operatorname{debut}(w)+|u|$ sur cette arête de fils $w$. Cet indice est valide puisque $u$ est un préfixe strict. L’alphabet fixe rend les deux tests constants.

**3. Traiter un succès.** On avance le point actif de la lettre qui vient d’être reconnue. Si l’arête est épuisée, son fils devient le nouveau sommet et le reste devient vide. On a maintenant le chemin $s[j..m]$. C’est justement le chemin de départ du stade $j$ à l’étape $m+1$. On termine donc l’étape sans revenir à la racine.

**4. Traiter un échec.** On mémorise l’ancien couple $(v,u)$. Si le reste est vide, on fixe une nouvelle feuille à $v$. Sinon on coupe l’arête à l’extrémité de $u$ avant d’y fixer la feuille. Dans les deux cas, la feuille porte l’intervalle $[m,N]$. Lors d’une scission, on intercale un nouveau sommet et on raccourcit l’ancienne arête par son début. Ainsi les références aux anciens sommets restent valides.

On incrémente $h$. Lorsque $X$ est vide, on vient de traiter le dernier stade de l’étape. On reprend à la racine pour la suivante. Sinon, pour le stade $j+1$, le point à atteindre est celui de $s[j+1..m-1]$. Deux cas suffisent.

- Si $v$ diffère de la racine, on suit son lien suffixe puis on descend en lisant $u$ entier. Le lien a déjà supprimé la première lettre de $W(v)$.
- Si $v$ est la racine, alors $X=u$. On repart de la racine en lisant $u$ privé de sa première lettre.

**5. Sauter les arêtes déjà justifiées.** Q2 assure la présence du chemin visé. Inutile de comparer toutes ses lettres. La première lettre restante détermine le fils et les bornes de celui-ci donnent la longueur à sauter. Voici la descente si le reste à lire est $s[a..b]$.

```text
DESCENDRE(v, a, b)
    tant que a ≤ b
        w ← fils de v dont l’initiale est s[a]
        longueur ← fin(w) − debut(w) + 1
        si b − a + 1 < longueur
            renvoyer (v, s[a..b])
        a ← a + longueur
        v ← w
    renvoyer (v, ε)
```

Ce calcul utilise un temps constant par arête franchie et pour le dernier reste. Il serait incorrect pour une recherche dont on ignore encore si elle réussira.

**6. Construire les liens au bon moment.** Il suffit d’un pointeur vers le dernier branchement dont le lien reste à fixer. Une scission au stade précédent a créé un sommet dont le mot perd sa première lettre pour donner le $X$ courant. Le lien en attente doit donc viser le sommet de mot $X$.

- Si ce sommet existe au début du stade, on complète le lien **avant** toute avance sur la lettre $s[m]$.
- Si $X$ finit à l’intérieur d’une arête et qu’un lien est en attente, Q8 assure une scission à ce stade. On raccorde le lien précédent au sommet ainsi créé, puis on garde ce dernier comme seule origine en attente.

Une scission demande toujours un chemin non vide, donc il reste un stade pour fixer son lien. L’origine en attente a une lettre de plus que le $X$ courant. Elle ne peut se trouver ni en $v$ ni sur le chemin qui mène à $v$. Les liens nécessaires à la descente du point 4 et à la preuve de Q9 sont ainsi disponibles. On se sert bien du sommet **antérieur** à la scission pour repartir.

**7. Compter les sauts.** Prenons pour quantité à suivre la profondeur en arêtes de $v$. Elle part de zéro et reste inférieure ou égale à $N$.

- Chaque arête entièrement sautée pendant une descente augmente cette profondeur d’une unité.
- Un lien suffixe la fait diminuer d’au plus un par Q9. Le cas où l’on part de la racine ne fait rien perdre.
- Une scission sous $v$ laisse sa profondeur intacte. Une avance après succès la conserve ou l’augmente. Une fin d’étape après insertion sur le chemin vide a déjà lieu à la racine.

Si $S$ désigne le nombre total de sauts et $F$ celui des liens suivis, on en déduit

$$S\le N+F$$

On suit au plus un lien par insertion, et Q7 borne le nombre d’appels par une quantité linéaire. Ainsi les sauts prennent au total $O(N)$ opérations. Toutes les autres opérations sont constantes par appel, et chaque ajout crée au plus deux sommets. **La construction prend $O(N)$ en temps et en espace.**

> [!METHODE]
> Le coût constant est amorti sur les appels conservés. Une descente isolée peut traverser plusieurs arêtes. C’est la borne sur la somme des traversées qui justifie la complexité linéaire.

### Q11

> [!INDICATION]
> Dans l’arbre de Q1, chercher pourquoi le dernier suffixe n’a pas de feuille propre. Que changerait une lettre qui n’apparaît qu’à la toute dernière position ?

#### Solution

Prenons $s$ de longueur $n$ et ajoutons le caractère neuf $\#$. Par Q2, tous les suffixes non vides de $s\#$ se lisent à la fin de la construction.

Supposons que l’un soit préfixe strict d’un autre. Le plus court se termine par $\#$. Ce caractère apparaîtrait alors avant la fin du plus long, ce qui est impossible. Or toute position du chemin qui ne serait pas une feuille pourrait se prolonger jusqu’à une feuille, laquelle porte elle aussi un suffixe. Chaque suffixe aboutit donc à une feuille.

L’unicité des chemins et le fait que toute feuille représente un suffixe donnent la bijection cherchée. Les départs 1 à $n$ correspondent aux suffixes non vides de $s$ suivis de $\#$. Le départ $n+1$ correspond à $\#$ seul. Il y a **exactement $n+1$ feuilles**, même pour $s$ vide.

> [!METHODE]
> Pour $n\ge1$, la racine possède au moins deux fils, dont celui de $\#$. Tout autre sommet interne provient d’une bifurcation. Avec $I$ sommets internes et $F$ feuilles, l’arbre a $I+F-1$ arêtes, au moins $2I$ en comptant les fils. Ainsi $I\le F-1$. La taille de l’arbre compacté est linéaire.

## Partie 4 — Applications de l’arbre des suffixes

On dispose désormais, pour un mot de longueur $n$, d’un arbre construit en temps linéaire avec une feuille par départ dans le mot terminé par $\#$. **Rappel de cours.** Un parcours en profondeur peut traiter un sommet à l’arrivée, avant ses fils, ou à la remontée, après ses fils. Le premier ordre permet de transmettre une longueur depuis la racine. Le second, dit postfixe, permet de réunir des renseignements provenant des feuilles.

### Q1

> [!INDICATION]
> Pour comparer deux suffixes, repérer le premier sommet où leurs chemins se séparent. Choisir la place du terminateur dans l’alphabet en pensant au cas où un suffixe est préfixe de l’autre.

> [!INDICATION]
> Pour restituer un suffixe, relier son indice de départ à la longueur totale lue jusqu’à sa feuille.

#### Solution

On choisit $\#$ strictement inférieur à toute lettre de l’alphabet. À chaque sommet, on range les fils suivant la première lettre de leur arête. Ces initiales sont distinctes par la partie 3. Un parcours en profondeur visite alors toutes les feuilles d’un fils avant de passer au fils suivant.

Deux chemins de feuilles coïncident jusqu’à leur première bifurcation. L’ordre des deux fils à cette bifurcation est exactement celui des premières lettres différentes, donc celui des suffixes. Si un suffixe du mot initial est préfixe strict d’un autre, le premier chemin rencontre $\#$ face à une lettre ordinaire. Il est ainsi classé en premier.

On transmet une profondeur en lettres $D$, initialisée à zéro et augmentée de la longueur de chaque arête parcourue. La feuille de départ $p$ dans $s\#$ porte un suffixe qui va de $p$ à $n+1$ inclus. D’où

$$\boxed{p=n+2-D}$$

On omet la feuille de $\#$ seul et on renvoie pour chaque autre feuille le départ $p$ ou la tranche $s[p..n]$. Pour `mississipi`, les départs triés sont, dans l’ordre, **10, 8, 5, 2, 1, 9, 7, 4, 6, 3**. Les deux premiers suffixes sont `i` et `ipi`.

Le tri des fils de chaque sommet prend un temps borné puisque l’alphabet est fixe. Chaque arête est parcourue une fois à l’aller et une fois au retour. **La liste est produite en $O(n)$ opérations.**

> [!PIEGE]
> Recopier les lettres de tous les suffixes exigerait $n(n+1)/2$ écritures. La représentation par les indices suffit à donner la liste demandée.

### Q2

> [!INDICATION]
> Relier une occurrence de $P$ au début d’un suffixe de $T$. Examiner aussi le cas où le motif s’épuise à l’intérieur d’une arête.

> [!INDICATION]
> Compter les feuilles du seul sous-arbre à explorer. Pour comparer les deux méthodes, distinguer une recherche unique et une série de recherches sur un même texte.

#### Solution

Soit $m=|P|$. Si $m>n$, on rejette immédiatement. Sinon, chaque occurrence au départ $p$ correspond à un suffixe de $T\#$ ayant $P$ pour préfixe. On localise donc d’abord la fin de $P$ dans l’arbre.

À un sommet, on cherche le fils dont l’initiale est la prochaine lettre du motif. Sur l’arête, on compare les lettres une à une, car l’existence du chemin est ici inconnue. Une absence de fils ou une différence donne la liste vide.

Si le motif est entièrement lu, deux cas se présentent.

- À un sommet, on prend toutes les feuilles qui en descendent, en incluant ce sommet s’il est lui-même une feuille.
- À l’intérieur d’une arête, toutes les feuilles du fils situé à son extrémité ont le préfixe voulu. On parcourt le sous-arbre de ce fils.

Pour le motif vide, on reste à la racine et on énumère les $n+1$ coupures. Les départs des feuilles peuvent être calculés lors de la construction ou par la formule de Q1.

Dans `mississipi`, le motif `is` s’achève dans l’arête `ssi` sous le sommet `i`. On trouve les départs 2 et 5. La feuille de départ 8, sous la branche `pi` de ce même sommet `i`, est exclue.

**Complexité.** La localisation demande au plus $m$ comparaisons de lettres et des choix de fils de coût constant. Le sous-arbre retenu possède $k$ feuilles et au plus $k-1$ sommets internes s’il est non vide, pour un arbre ramifié. On obtient **$O(m+k)$ par requête** lorsque $m\le n$, donc bien $O(n+k)$. Le cas où le motif est trop long ne demande qu’une comparaison de longueurs.

- **Table des préfixes.** On relit le texte pour chaque motif, en $O(m+n)$ par recherche.
- **Arbre des suffixes.** On consacre $O(n)$ à la construction initiale. On traite ensuite un motif de longueur $m\le n$ en $O(m+k)$.

Pour une seule requête, les deux approches ont un coût global linéaire. Pour plusieurs motifs, l’arbre permet de limiter les nouveaux parcours à la lecture des motifs et à l’énumération de leurs occurrences.

### Q3

> [!INDICATION]
> Observer les deux caractères qui suivent la répétition, en tenant compte du terminateur. Où les chemins des deux suffixes doivent-ils se séparer ?

> [!INDICATION]
> Reprendre la distinction entre le mot lu jusqu’à un sommet et le mot lu avant l’étiquette de chacun de ses fils. Déterminer ensuite ce qu’il faut compter.

#### Solution

La notation de cette question emploie $t$ pour une **longueur**. Le triplet correspondant en partie 1 est donc $(i_1,i_2,t-1)$. Posons

$$U=T[i_1..i_1+t-1]$$

Les deux suffixes qui commencent en $i_1$ et $i_2$ partagent le préfixe $U$. S’ils avaient encore la même lettre après ce préfixe, la répétition se prolongerait à droite. Si la seconde occurrence finit à la dernière lettre du texte, elle est suivie de $\#$ tandis que la première est suivie d’une lettre ordinaire. La différence existe donc aussi dans ce cas.

Le point atteint après lecture de $U$ a deux continuations distinctes. C’est un sommet de branchement $v$ dont le mot $W(v)$ est $U$. Les deux chemins partent alors dans deux fils distincts. **Chacun de ces fils a pour étiquette depuis la racine le mot $U$**, car $E$ s’arrête avant la lecture de sa propre étiquette.

Chaque mot répété maximal désigne un sommet de branchement unique. Deux mots différents ne peuvent désigner le même sommet. Avec $n+1$ feuilles, il y a au plus $n$ sommets internes pour $n\ge1$. On a donc **$O(n)$ répétitions maximales distinctes**.

> [!PIEGE]
> La liste de tous les triplets peut être quadratique. Dans le mot $(\mathtt{aaab})^q$, choisir le premier `a` d’un bloc et le deuxième `a` d’un bloc quelconque. Ils commencent deux copies de `aa`. À gauche, on trouve le début du mot ou `b` pour la première copie et `a` pour l’autre. À droite, on trouve `a` et `b`. Après rangement des deux départs, ces choix donnent $q^2$ triplets maximaux pour un seul mot.

### Q4

> [!INDICATION]
> La bifurcation détecte une différence à droite. Pour l’autre côté, quelle donnée peut-on lire dans le texte à partir de l’origine d’une feuille ?

> [!INDICATION]
> Chercher un résumé des contextes gauches qu’on puisse calculer en remontant des fils vers leur père.

> [!INDICATION]
> Il faut une seule paire de feuilles qui diffère des deux côtés. Si deux feuilles de fils distincts ont le même contexte gauche, comment utiliser une troisième feuille ?

#### Solution

Associons à la feuille d’origine $p$ la lettre qui précède son suffixe, $T[p-1]$, lorsque $p>1$. Si $p=1$, on utilise un symbole spécial de début, distinct des lettres. C’est le **contexte gauche** de l’occurrence.

On calcule à chaque sommet l’ensemble des contextes gauches de ses feuilles. On garde aussi un départ témoin pour pouvoir désigner son mot par deux indices. Le paramètre $D$ est la profondeur en lettres.

```text
VISITER(v, D)
    si v est une feuille
        p ← n + 2 − D
        si p = 1
            renvoyer ({DÉBUT}, p)
        renvoyer ({T[p − 1]}, p)
    C ← ensemble vide
    pour chaque fils w de v
        longueur ← fin(w) − debut(w) + 1
        (B, p) ← VISITER(w, D + longueur)
        C ← C ∪ B
    si v est différent de la racine et a au moins deux fils et |C| ≥ 2
        émettre (p, p + D − 1)
    renvoyer (C, p)
```

L’appel initial est `VISITER(racine, 0)`. Pour un sommet interne, n’importe lequel des départs transmis par ses fils convient, notamment celui du dernier fils visité.

**Nécessité.** Deux occurrences maximales se séparent dans deux fils par Q3. Elles ont aussi deux contextes gauches distincts, sans quoi elles pourraient se prolonger à gauche. Le sommet du mot sera donc émis.

**Suffisance.** Prenons deux feuilles dans des fils différents d’un sommet retenu. Si leurs contextes gauches diffèrent, elles fournissent la paire cherchée. Sinon, l’ensemble calculé contient le contexte différent d’une troisième feuille. Cette troisième feuille appartient à un fils différent de celui d’au moins l’une des deux premières. On obtient ainsi deux occurrences qui diffèrent simultanément à gauche et à droite.

La racine est écartée pour ne pas produire le mot vide. Chaque autre sommet est traité une seule fois. Pour `mississipi`, on trouve les mots **`i`, `s` et `issi`**. Le facteur `ssi` se ramifie à droite mais il est toujours précédé de `i`, donc il est écarté.

L’alphabet est de cardinal fixé. On peut représenter chaque ensemble de contextes par un tableau de booléens de taille constante. Le degré est également borné. On obtient **$O(n)$ en temps et en espace**, avec une seule émission par mot retenu.

### Q5

> [!INDICATION]
> Réunir les mots dans un texte unique tout en empêchant qu’un facteur commun traverse la frontière. Conserver l’origine de chaque suffixe.

> [!INDICATION]
> Chercher jusqu’où deux chemins provenant de mots différents peuvent rester confondus. Choisir la bonne mesure de profondeur dans l’arbre compacté.

#### Solution

Construisons l’arbre du mot $s\#t\diamond$, où $\#$ et $\diamond$ sont deux symboles distincts absents des deux mots. Le second joue le rôle de terminateur final. Pour $n=|s|$ et $m=|t|$, l’arbre a $n+m+2$ feuilles.

On colore chaque feuille en fonction du départ de son suffixe. Les positions de 1 à $n$ reçoivent la couleur de $s$. Les positions de $n+2$ à $n+m+1$ reçoivent celle de $t$. Les départs sur les deux séparateurs restent sans couleur.

Comme en Q4, un parcours postfixe propage l’union des couleurs. On mémorise aussi à chaque sommet, s’il existe, un départ dans $s$ parmi les feuilles de son sous-arbre. On sélectionne un sommet bicolore de profondeur maximale **en lettres**.

**Pourquoi le mot sélectionné convient.** Un sommet bicolore porte un préfixe commun à deux suffixes de départs différents, l’un dans $s$, l’autre dans $t$. Aucune lettre de séparation ne peut appartenir à ce préfixe, car chaque séparateur apparaît une seule fois. Le mot lu est donc un facteur des deux mots d’origine.

**Pourquoi il est de longueur maximale.** Tout facteur commun se lit sur deux chemins menant à des feuilles de couleurs différentes. S’il finit à l’intérieur d’une arête, la fin de l’arête est encore commune aux deux chemins. Il existe donc toujours un sommet bicolore dont le mot est au moins aussi long que ce facteur.

Soient $p$ le départ témoin et $D$ la profondeur en lettres du meilleur sommet. La réponse, si $D$ est positif, est

$$\boxed{u=s[p..p+D-1]}$$

Si aucun sommet bicolore de profondeur positive n’existe, on renvoie $\varepsilon$. Cela couvre aussi le cas d’un mot vide. La construction linéaire puis un parcours à coût constant par sommet donnent **$O(n+m)$ en temps et en espace**.

## Bilan

Les trois problèmes de la partie 1 se retrouvent à la fin du sujet. Les informations à conserver dans l’arbre varient selon la question.

- **Recherche d’un motif.** Les feuilles sous la fin du chemin livrent les $k$ occurrences en $O(m+k)$ pour $m\le n$.
- **Répétitions maximales.** La diversité des fils et des contextes gauches repère les mots cherchés en $O(n)$.
- **Plus long facteur commun.** Les deux couleurs signalent les facteurs communs. La profondeur en lettres permet de choisir le plus long en $O(n+m)$ sur l’arbre commun.

Deux raisonnements de complexité sont à savoir refaire. Pour la table des préfixes, chaque succès supplémentaire dépasse un bord qui ne recule jamais. Pour l’arbre, une descente peut être longue, mais les liens suffixes ne font perdre qu’un niveau à la fois.

Pour vérifier les indices, reprendre un motif d’une lettre, deux occurrences qui se chevauchent et un suffixe qui finit au bord du texte. Pour vérifier la construction, refaire l’étape 9 de `mississipi` puis comparer le nombre de feuilles avant et après ajout du terminateur. Ces essais permettent de distinguer la position dans une étiquette, la profondeur en lettres et la profondeur en arêtes.
