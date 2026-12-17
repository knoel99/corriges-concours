# ENS MP-PC — Informatique 2002 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie la bonne fondation et son lien avec la terminaison. Les cinq parties introduisent les arbres et les listes, représentent les écritures complètes en base et les suites de Goodstein, construisent deux ordres sur les arbres, puis étudient les beaux ordres sur les mots. La numérotation des 29 questions recommence à chaque partie.

On note $O$ l’arbre réduit à une feuille, $A\cdot B$ l’arbre dont les fils sont $A$ et $B$, et $|A|$ le nombre de nœuds internes. Les bases sont des entiers $b\ge 2$. Pour chaque ordre strict, le passage à l’ordre large signifie l’ajout du cas d’égalité.

## Partie 1 — Introduction

### Q1

#### Solution

Soit $R$ un ordre strict. Si $xRy$ et $yRx$, la transitivité donne $xRx$, ce qui contredit l’irréflexivité. **Les deux comparaisons strictes opposées sont incompatibles.** Il s’ensuit que l’ordre large associé $R\cup{=}$ est antisymétrique.

### Q2

#### Solution

```text
fonction R(A, l) :
    tant que l est non vide :
        B ← hd(l)
        A ← B · A
        l ← tl(l)
    retourner A
```

Chaque tour préserve la valeur de $R(A,l)$ d’après la seconde équation de définition et diminue de un la longueur de $l$. À la sortie $l$ est vide, donc la valeur cherchée est l’accumulateur $A$.

## Partie 2 — Décomposition complète d’un nombre dans une base et suites de Goodstein

On prend une base entière $b\ge 2$. Pour $n>0$, la fonction `dec1(b,n)` choisit l’exposant maximal $p$ tel que $b^p\le n$, puis renvoie cet exposant et le reste $n-b^p$. On note $T_b(n)$ l’arbre `arbre(b,n)`.

### Q1

#### Solution

En base 3, le premier terme de 4 est $3^1$ et il reste 1. L’exposant 1 est lui-même $3^0$. Les décompositions complètes sont donc

$$
\boxed{4=3^{3^0}+3^0}
$$

$$
\boxed{83=3^{\,3^{3^0}+3^0}+3^0+3^0}
$$

### Q2

#### Solution

On raisonne par récurrence forte sur $n$. Le nombre 0 est déjà sous la forme voulue. Pour $n>0$, écrivons $n=b^p+q$ avec $(p,q)=\operatorname{dec1}(b,n)$. On a $b^p\ge 2^p\ge p+1$, donc $p<n$. De plus, $0\le q<n$. Par hypothèse de récurrence, $p$ et $q$ s’expriment entièrement avec la base $b$, le nombre 0, l’addition et l’exponentiation. Substituer ces expressions dans $b^p+q$ donne **une expression complète de $n$ sans autre constante ni opération**.

Avec l’exponentiation entière définie par le produit vide, on a $0^0=1$. Pour une base fixée, remplacer $b$ par la somme de $b$ copies de $0^0$ donne alors une expression dont l’unique constante est 0.


### Q3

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

### Q4

#### Solution

`pile` est une liste de couples formés d’un naturel et d’une liste d’arbres. `courant` est un tel couple. Sa seconde composante, `liste_res`, est une liste d’arbres.

Dans le traitement d’un naturel, on retire successivement ses puissances maximales. L’état courant $(k,L)$ conserve le reste $k$ à traiter et, dans $L$, les arbres des exposants déjà traités dans cet appel, du plus récent au plus ancien. Une décomposition $k=b^m+r$ suspend l’appel en empilant $(r,L)$ et lance le calcul de $T_b(m)$ avec une liste vide. Quand le reste courant vaut 0, `renv(L)` reconstruit l’arbre de l’appel qui vient de se terminer, car `renv` replace les arbres de $L$ dans leur ordre initial le long de la branche droite. Le dépilement ajoute cet arbre en tête de la liste du calcul suspendu.

Le cadre d’arrêt $(0,[\,])$, placé au fond de la pile à l’initialisation, attend le résultat du calcul complet. Quand ce cadre est dépilé, **`courant` vaut $(0,[T_b(n)])$**, y compris pour $n=0$. Le résultat est la tête de cette liste.

Pour la terminaison, on somme les poids $2k+1$ des premières composantes du courant et de tous les cadres dans la pile. Une décomposition remplace le poids $2k+1$ par les poids $2m+1$ et $2r+1$. Comme $m+r<k$, la somme diminue d’au moins 1. Un dépilement retire le poids $1$ du courant de reste nul et transfère le poids du cadre dépilé au courant. Ce variant naturel décroît à chaque tour.

### Q5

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

### Q6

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

### Q7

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

### Q8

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

## Partie 3 — Un ordre sur les arbres

### Q1

#### Solution

L’arbre $O$ ne domine aucun arbre. Pour un nœud, l’irréflexivité résulte par induction structurelle de celle des deux fils, car se dominer soi-même exigerait qu’un des fils se domine lui-même.

Pour la transitivité, supposons $A\succ B$ et $B\succ C$, et faisons une induction structurelle sur $(A,B,C)$. Si $C=O$, alors $A\ne O$ et $A\succ C$. Sinon, les trois arbres sont des nœuds. Leurs fils gauches sont successivement décroissants au sens large. Si l’une des deux comparaisons est stricte, le fils gauche de $A$ domine celui de $C$, par substitution d’une égalité ou par l’hypothèse d’induction sur les trois fils gauches. Si les trois fils gauches sont égaux, l’hypothèse d’induction sur les trois fils droits donne la comparaison stricte des extrémités. **Dans chaque cas, $A\succ C$.**

### Q2

#### Solution

Posons $X_0=(O\cdot O)\cdot O$, puis $X_{i+1}=O\cdot X_i$. La comparaison des fils gauches donne $X_0\succ X_1$. Les arbres $X_{i+1}$ et $X_{i+2}$ ont le même fils gauche $O$. Leurs fils droits sont respectivement $X_i$ et $X_{i+1}$. Ainsi la comparaison $X_i\succ X_{i+1}$ entraîne $X_{i+1}\succ X_{i+2}$. **La suite $(X_i)_{i\ge 0}$ est infinie et strictement décroissante.**

### Q3

#### Solution

L’ordre proposé est lexicographique. L’irréflexivité suit de celle des deux ordres. Dans une chaîne de deux comparaisons strictes de couples, les premières composantes décroissent au sens large. Si au moins une de leurs comparaisons est stricte, la première composante initiale domine la finale. Si elles sont toutes égales, les secondes composantes décroissent strictement, et leur transitivité départage les deux couples extrêmes.

Dans une suite strictement décroissante de couples, la suite des premières composantes ne peut connaître une infinité de diminutions strictes, qui donneraient une suite strictement décroissante dans $A$. Elle est donc stationnaire à partir d’un certain rang. À partir de ce rang, les secondes composantes décroissent strictement dans $B$. Cela contredit la bonne fondation de $B$. **L’ordre produit est strict et bien fondé.**

### Q4

#### Solution

L’ordre du dictionnaire est strict. L’irréflexivité découle de la définition et la transitivité s’obtient en comparant les premières lettres, puis en appliquant le même raisonnement aux suffixes si les trois lettres initiales sont égales. Le mot vide est minimum. Si l’ordre sur $A^{\mathrm{dec}}$ est bien fondé, sa restriction aux mots d’une lettre l’est et reproduit l’ordre sur $A$.

Réciproquement, supposons l’ordre sur $A$ bien fondé. Par induction bien fondée sur $a\in A$, montrons qu’aucune suite strictement décroissante de mots de $A^{\mathrm{dec}}$ ne commence par un mot de tête $a$. Supposons les cas de toutes les lettres strictement inférieures à $a$ acquis. Dans une telle suite infinie, chaque mot serait non vide et les premières lettres décroîtraient au sens large. Si l’une était strictement inférieure à $a$, la queue de la suite contredirait un cas acquis. Toutes les premières lettres seraient donc $a$.

Écrivons les mots sous la forme $a^{k_i}v_i$, où $k_i\ge 1$ et où $v_i$ est vide ou commence par une lettre strictement inférieure à $a$. Les entiers $k_i$ décroissent au sens large. En effet, à la première position suivant le bloc initial du mot qui a le moins de $a$, ce mot s’arrête ou porte une lettre inférieure à $a$. Les $k_i$ se stabilisent donc. Après suppression de ce préfixe commun, les suffixes forment encore une suite infinie strictement décroissante. Son premier mot est non vide et commence par une lettre strictement inférieure à $a$, ce qui contredit l’hypothèse d’induction. **L’ordre sur les mots décroissants est bien fondé.**

### Q5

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

### Q6

#### Solution

Montrons la propriété par induction structurelle sur $A$, qui peut être un arbre quelconque. Si $A=O$, l’ensemble $\mathcal O_A$ se réduit à $\{O\}$. Si $A=L\cdot R$, l’hypothèse d’induction donne la bonne fondation de $\mathcal O_L$. Prenons un arbre non vide $B\in\mathcal O_A$. Comme $B\preceq A$, le premier fils gauche de sa chaîne droite est inférieur ou égal à $L$. Tous les fils gauches rencontrés ensuite sont inférieurs ou égaux au premier, et chacun est ordonné. Ils appartiennent donc à $\mathcal O_L$.

L’application qui lit la liste des fils gauches sur la chaîne droite est injective, avec reconstruction de la chaîne en partant du $O$ terminal. Elle conserve et reflète la comparaison stricte, comme en Q5. Elle est donc un isomorphisme de $\mathcal O_A$ sur son image dans les mots décroissants sur l’alphabet $\mathcal O_L$. La bonne fondation de cet ensemble de mots résulte de Q4. **Sa restriction à l’image donne la bonne fondation de $\mathcal O_A$.**

### Q7

#### Solution

Toute suite strictement décroissante d’arbres ordonnés à partir de $A_0$ resterait dans $\mathcal O_{A_0}$, par transitivité. Cet ensemble est bien fondé d’après Q6. **L’ordre $\succ$ est bien fondé sur $\mathcal O$.**

### Q8

#### Solution

Fixons une base $b\ge 2$ et posons $T(n)=\operatorname{arbre}(b,n)$. Nous démontrons simultanément, par récurrence forte sur $m$, que $T(m)$ est ordonné et domine $T(n)$ pour tout $n<m$. Le cas $m=0$ découle de $T(0)=O$.

Pour $m>0$, écrivons $m=b^p+r$ avec $p$ maximal. Comme $b^p\ge p+1$, on a $p<m$ et $r<m$. Les deux fils $T(p)$ et $T(r)$ sont donc ordonnés. Si $r>0$, son exposant maximal $q$ vérifie $q\le p$, puisque $r<m<b^{p+1}$. La récurrence donne $T(p)\succeq T(q)$, ce qui rend le nœud $T(m)$ ordonné. Si $r=0$, son fils droit est $O$ et l’ordre du nœud suit de celui de $T(p)$.

Pour la comparaison, $T(m)\succ T(0)$ par définition. Si $0<n<m$, écrivons $n=b^q+s$ avec $q$ maximal. On a $q\le p$. Si $q<p$, la récurrence donne $T(p)\succ T(q)$. Si $q=p$, alors $r>s$ et la récurrence donne $T(r)\succ T(s)$. **Dans les deux cas, la comparaison lexicographique donne $T(m)\succ T(n)$.**

### Q9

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

## Partie 4 — Un autre ordre sur les arbres

On note $\unrhd$ la clôture réflexive de $\blacktriangleright$ et on numérote les trois conditions de comparaison comme dans l’énoncé. On utilisera le fait immédiat que $L\cdot R\blacktriangleright D$ dès que $R\unrhd D$. C’est la condition 3 si $D$ est composé, et le cas de la feuille minimale sinon.

### Q1

#### Solution

**Transitivité.** On raisonne par induction sur la somme des tailles du triplet $(A,B,C)$, avec $A\blacktriangleright B$ et $B\blacktriangleright C$. Si $C=O$, la conclusion est immédiate. Sinon, les trois arbres sont composés. On note $X_1$ et $X_2$ les deux fils de $X$.

- Si la condition 3 s’applique à $A$ et $B$, on a $A_2\unrhd B$. Par égalité ou par induction sur $(A_2,B,C)$, on obtient $A_2\blacktriangleright C$. La condition 3 conclut.
- Sinon, la condition 1 ou 2 donne $A_1\unrhd B_1$ et $A\blacktriangleright B_2$. Pour la condition 2, cette dernière comparaison vient de $A_2\blacktriangleright B_2$. Si la condition 3 s’applique à $B$ et $C$, on a $B_2\unrhd C$. On conclut par égalité ou par induction sur $(A,B_2,C)$.
- Si les deux comparaisons viennent des conditions 1 ou 2, on a aussi $B_1\unrhd C_1$ et $B\blacktriangleright C_2$. Par induction sur $(A,B,C_2)$, on obtient $A\blacktriangleright C_2$. Si l’une des deux comparaisons entre fils gauches est stricte, une égalité ou l’induction sur $(A_1,B_1,C_1)$ donne $A_1\blacktriangleright C_1$, et on applique la condition 1. Sinon, les deux comparaisons initiales viennent de la condition 2. L’induction sur $(A_2,B_2,C_2)$ donne $A_2\blacktriangleright C_2$, et on applique la condition 2.

**Domination des fils.** Par induction structurelle sur $A$, montrons qu’il domine tous ses sous-arbres stricts. Le fils droit est dominé par le fait initial. Si $A=L\cdot R$, montrons que $A\blacktriangleright D$ pour chaque sous-arbre $D$ de $L$, y compris $L$, par induction secondaire sur la taille de $D$. Pour $D=O$, c’est immédiat. Pour $D=D_1\cdot D_2$, l’induction principale donne $L\blacktriangleright D_1$, puisque $D_1$ est un sous-arbre strict de $L$. L’induction secondaire donne $A\blacktriangleright D_2$. La condition 1 conclut, en particulier pour $D=L$. La transitivité propage la domination des fils à tous leurs sous-arbres.

**Irréflexivité.** Par induction structurelle, supposons $A\blacktriangleright A$. Pour $A=O$, c’est impossible par définition. Pour un arbre composé, les conditions 1 et 2 contredisent l’irréflexivité déjà établie sur les fils. La condition 3 donnerait $A_2\blacktriangleright A$, car les tailles excluent l’égalité. Comme $A\blacktriangleright A_2$, la transitivité donnerait $A_2\blacktriangleright A_2$, impossible.

**Totalité.** On compare deux arbres distincts par induction sur la somme de leurs tailles. Si l’un est $O$, l’autre le domine. Si leurs fils gauches sont égaux, on applique la condition 2 dans le sens de la comparaison des fils droits. Sinon, quitte à échanger les arbres, on a $A_1\blacktriangleright B_1$. L’induction compare $A$ et $B_2$. Si $A\blacktriangleright B_2$, la condition 1 donne $A\blacktriangleright B$. Si $B_2\unrhd A$, la condition 3 donne $B\blacktriangleright A$.

**La relation $\blacktriangleright$ est donc un ordre strict total.**

### Q2

#### Solution

La domination de tous les sous-arbres stricts a été établie en Q1. **Si $A\triangleright B$, alors $A\blacktriangleright B$.**

### Q3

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

### Q4

#### Solution

L’arbre $O\cdot A$ domine son fils droit $A$. Par induction structurelle sur $A$, montrons que tout $B\blacktriangleright A$ vérifie $B\unrhd O\cdot A$. Écrivons $B=B_1\cdot B_2$.

Si $B_1\ne O$, la condition 1 donne $B\blacktriangleright O\cdot A$, puisque $B_1\blacktriangleright O$ et $B\blacktriangleright A$. Supposons donc $B_1=O$. Si $A=O$, on a $B_2\unrhd A$. Si $A$ est composé, la condition 1 ne s’applique pas à $B$ et $A$. La condition 3 donne directement $B_2\unrhd A$. La condition 2 impose $A=O\cdot A_2$ et $B_2\blacktriangleright A_2$, donc $B_2\unrhd O\cdot A_2$ par induction. Dans tous les cas, $B_2\unrhd A$, d’où $B\unrhd O\cdot A$.

Ainsi, pour tout $A$,

$$
\boxed{s_{\blacktriangleright}(A)=O\cdot A}
$$

### Q5

#### Solution

Supposons qu’il existe une descente infinie et choisissons $(A_i)$ comme dans l’énoncé. À chaque rang, les tailles des arbres prolongeables en une descente infinie forment un ensemble non vide d’entiers, d’où le choix d’une taille minimale. Aucun $A_i$ ne vaut $O$, car il faut un terme strictement inférieur après lui. Écrivons $A_i=L_i\cdot R_i$.

Il ne peut exister de descente infinie formée de fils d’arbres $A_{i_0},A_{i_1},\ldots$ pris à des indices strictement croissants. En effet, on pourrait l’insérer immédiatement après le préfixe $A_0,\ldots,A_{i_0-1}$. Si $i_0>0$, le dernier terme du préfixe domine le premier fils par Q2 et transitivité. Le fils est plus petit en taille que $A_{i_0}$, en contradiction avec la minimalité au rang $i_0$.

Pour la même raison, $R_i\unrhd A_{i+1}$ est impossible. Si $R_i$ domine strictement $A_{i+1}$, on place après $R_i$ la suite qui commence par $A_{i+1}$. En cas d’égalité, on la fait commencer par $A_{i+2}$. Ainsi la condition 3 est exclue pour chaque comparaison $A_i\blacktriangleright A_{i+1}$. Les deux autres conditions donnent $L_i\unrhd L_{i+1}$. Des baisses strictes en nombre infini fourniraient une descente infinie de fils gauches. Les $L_i$ sont donc constants à partir d’un certain rang, où seule la condition 2 reste possible. Les $R_i$ donnent alors une descente infinie de fils droits, autre contradiction. **L’ordre est bien fondé.**

### Q6

#### Solution

Tout arbre ordonné composé $B=B_1\cdot B_2$ vérifie $B\succ B_2$. On le montre par induction structurelle sur $B$. Pour $B_2=O$, c’est immédiat. Sinon, écrivons $B_2=C\cdot D$. On a $B_1\succeq C$ par la condition d’ordre, et $B_2\succ D$ par induction. Si $B_1\succ C$, la première comparaison lexicographique conclut. Si $B_1=C$, on compare $B_2$ et $D$.

Montrons maintenant par induction sur la somme des tailles de $A$ et $B$ que, pour $A,B$ ordonnés, $A\succ B$ implique $A\blacktriangleright B$. Le cas $B=O$ est immédiat. Pour des arbres composés, si $A_1=B_1$ et $A_2\succ B_2$, on conclut par l’hypothèse d’induction et la condition 2. Si $A_1\succ B_1$, on a aussi $A\succ B_2$ par le fait précédent et transitivité. L’induction donne $A_1\blacktriangleright B_1$ et $A\blacktriangleright B_2$, puis la condition 1 conclut. **L’identité est strictement croissante.**

### Q7

#### Solution

Une descente infinie pour $\succ$ dans $\mathcal O$ serait, par Q6, une descente infinie pour $\blacktriangleright$ dans $\mathcal A$. La bonne fondation de $\blacktriangleright$ implique donc **la bonne fondation de $\succ$ sur $\mathcal O$**.

### Q8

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

## Partie 5 — Un ordre sur les mots

On prend les indices d’une sous-suite strictement croissants, au sens usuel de l’extraction.

### Q1

#### Solution

**(b) implique (d).** Pour $i<j$, on donne à la paire d’indices la couleur correspondant à l’un des trois cas suivants. Soit $x_i\le x_j$, soit $x_i>x_j$, soit $x_i$ et $x_j$ sont incomparables. On choisit un premier indice puis on garde un ensemble infini d’indices suivants dont les paires avec lui ont la même couleur. On répète cette sélection dans l’ensemble gardé. On obtient des indices croissants $i_0,i_1,\ldots$ tels que la couleur de $(i_p,i_q)$ pour $p<q$ ne dépende que de $p$. Parmi les couleurs ainsi associées aux indices, l’une apparaît une infinité de fois. On ne conserve que les indices de cette couleur. Une descente stricte et une antichaîne infinie sont exclues par (b). Tous les couples de la sous-suite restante vérifient donc $x_i\le x_j$.

**(d) implique (c).** Les deux premiers termes de la sous-suite fournissent une paire croissante au sens large.

**(c) implique (a).** Une suite strictement décroissante pour une extension du strict $>$ ne peut contenir de paire croissante au sens large pour l’ordre d’origine. Une telle paire donnerait soit une égalité, soit deux comparaisons strictes opposées dans l’extension. La suite serait mauvaise, contrairement à (c).

**(a) implique (b).** L’ordre initial est l’une de ses extensions, donc il est bien fondé. S’il existait une antichaîne infinie, on en choisirait des éléments distincts $a_0,a_1,\ldots$ et on ajouterait les arcs $a_i\to a_j$ pour $i<j$ aux arcs de $>$. On prend la fermeture transitive. Un cycle d’arcs initiaux est impossible. Un cycle utilisant un arc ajouté ne peut contenir de chemin initial non vide entre deux arcs ajoutés consécutifs, car ce chemin donnerait une comparaison stricte entre deux éléments de l’antichaîne. Les arcs ajoutés devraient donc constituer à eux seuls le cycle, alors que leurs indices croissent strictement. La fermeture transitive est ainsi irréflexive. Cette extension fait décroître strictement la suite $(a_i)$, ce qui contredit (a). **Les quatre propriétés sont équivalentes.**

### Q2

#### Solution

**Les règles imprimées ne suffisent pas à établir l’équivalence.** On comprend $\alpha\mathrel{\gtrdot}\varepsilon$ pour $\alpha$ non vide. Prenons l’alphabet $\mathbb N$ avec son ordre usuel et comparons strictement deux mots si le premier est plus long, ou si les deux longueurs sont égales et positives et que la dernière lettre du premier est strictement plus grande. C’est un ordre strict qui étend celui sur les lettres. Il satisfait les trois règles. En particulier, si les suffixes sont strictement comparés, préfixer une lettre aux deux mots préserve l’écart de longueur ou l’inégalité des dernières lettres. Or les mots à deux lettres $i\,0$, pour $i\in\mathbb N$, sont deux à deux incomparables, alors que l’alphabet est un bel ordre. Ils restent incomparables dans le plus petit ordre engendré par les règles, qui est inclus dans cet ordre témoin.

**Avec la règle complétée, l’équivalence est vraie.** Il faut aussi autoriser $a\alpha\mathrel{\gtrdot}b\alpha$ lorsque $a>_A b$. Les règles ainsi complétées engendrent la partie stricte de l’ordre de plongement. On note $u\preceq_{\mathrm p}v$ si une injection strictement croissante des positions de $u$ dans celles de $v$ associe chaque lettre de $u$ à une lettre supérieure ou égale dans $v$. Le plongement est réflexif et transitif. Deux plongements opposés imposent des longueurs égales, des positions correspondantes, puis l’égalité lettre à lettre. Ses comparaisons strictes sont précisément obtenues en distinguant si le plongement utilise la première position du mot d’arrivée ou la saute. Dans le premier cas, la comparaison stricte vient des suffixes ou de la première lettre.

Si les mots forment un bel ordre, les mots de longueur un donnent le même résultat sur l’alphabet. Réciproquement, supposons l’alphabet muni d’un bel ordre. S’il existe une suite mauvaise de mots, on construit $u_0,u_1,\ldots$ en choisissant à chaque rang un mot de longueur minimale qui, à la suite du préfixe déjà choisi, permet un prolongement infini mauvais. Aucun $u_i$ n’est vide, car le mot vide se plonge dans chaque mot ultérieur. Écrivons $u_i=a_i v_i$ et choisissons, par Q1(d), des indices croissants $i_0,i_1,\ldots$ le long desquels les lettres $a_i$ croissent au sens large. Considérons la suite

$$
u_0,\ldots,u_{i_0-1},v_{i_0},v_{i_1},\ldots
$$

Elle est mauvaise. Une paire croissante au sein du préfixe était déjà présente dans la suite initiale. Un plongement d’un mot du préfixe dans $v_{i_q}$ donnerait un plongement dans $u_{i_q}$. Enfin, un plongement de $v_{i_p}$ dans $v_{i_q}$ pour $p<q$ donnerait celui de $u_{i_p}$ dans $u_{i_q}$ en faisant correspondre leurs premières lettres. Les trois cas contredisent le choix de la suite initiale. Or le mot $v_{i_0}$ est plus court que $u_{i_0}$. La nouvelle suite contredit la minimalité au rang $i_0$. **L’ordre de plongement sur les mots est donc un bel ordre dès que celui sur l’alphabet en est un.**

## Bilan

Les deux preuves de la bonne fondation sur les arbres ordonnés permettent de conclure à l’arrêt des suites de Goodstein par une décroissance stricte des arbres canoniques. La dernière partie applique la minimalité de longueur à un autre problème, l’existence d’une paire croissante dans une suite infinie de mots.
