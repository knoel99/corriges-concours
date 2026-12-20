# ENS MP — Informatique fondamentale 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2775127ba1167b09d3123f6cc29d031de2625d5f#diff-02f512dba5359418915264fae44c0dedf51a277e6d6541f2c398e59e3eadaa75) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/09276d5ab369ebea8a5835a39541fc65dec816ad#diff-02f512dba5359418915264fae44c0dedf51a277e6d6541f2c398e59e3eadaa75) |

## Présentation du sujet

Comment tester un million de facteurs d'un même mot sans relire chacun d'eux ? La composition **« Forêts de factorisation »** part d'un test de parité et aboutit à une méthode valable pour tout langage régulier fixé. Une fois le mot préparé, il suffit de consulter un nombre borné de nœuds par intervalle.

L'épreuve commune aux filières MP et MPI dure **4 heures sans calculatrice**. Ses 34 questions font travailler les automates finis, les lois associatives, les récurrences, les arbres et la complexité. Un programme en Python est proposé chaque fois qu'un algorithme est demandé. Le sujet autorise aussi le pseudo-code.

- **I. Semi-groupes (Q1 à Q7).** Traduire la lecture d'un mot en composition de fonctions.
- **II. Forêts de factorisation (Q8 à Q10).** Construire des arbres en respectant les conditions de branchement.
- **III. Cas des groupes (Q11 à Q18).** Organiser une récurrence sur les valeurs de préfixes.
- **IV. Semi-groupe de Brandt (Q19 à Q25).** Regrouper des blocs de même image et borner la profondeur de la construction.
- **V. Recherche infixe (Q26 à Q34).** Comparer deux prétraitements et prouver la correction d'un algorithme récursif.

**Gestion du temps.** Commencer par I et II comme le demande l'énoncé. On peut leur consacrer 35 minutes, réserver 50 minutes à III, 60 à IV, 75 à V et garder 20 minutes de relecture. Les trois dernières parties sont indépendantes. En cas de blocage sur la fin d'une récurrence, les calculs de Q19 à Q21 ou la programmation de Q26 et Q27 restent accessibles.

**Conventions.** Dans $w[i,\ldots,j]$, les deux bornes sont incluses et la première position est 1. La longueur du facteur est donc $j-i+1$. Le mot vide appartient à $\Sigma^*$. On le retire pour obtenir $\Sigma^+$, domaine des morphismes employés pour les arbres.

## Partie I — Semi-groupes

Un automate peut lire un mot depuis chacun de ses états. En conservant toutes ces arrivées, on peut calculer l'effet d'une concaténation.

**Rappel de cours.** Dans un semi-groupe, l'associativité autorise à déplacer les parenthèses d'un produit en conservant l'ordre des facteurs. Un neutre agit sur tous les éléments, des deux côtés. Pour tester l'idempotence d'un élément, on examine seulement son carré.

### Q1

> [!INDICATION]
> Faire intervenir deux candidats au rôle de neutre dans un seul produit. Quelle propriété utiliser à gauche, puis à droite ?

#### Solution

Soient $e$ et $e'$ deux neutres. Par neutralité de $e$ à gauche, $ee'=e'$. Par neutralité de $e'$ à droite, $ee'=e$. Ainsi $e=e'$ et **le neutre est unique s'il existe**.

### Q2

> [!INDICATION]
> Écrire les composées dans les deux ordres. Pour la fonction constante, suivre ce que devient sa seule valeur possible lors d'une nouvelle application.

> [!INDICATION]
> Comparer ensuite cette fonction à celle dont on vient d'établir la neutralité.

#### Solution

La loi de $T(X)$, que le sujet écrit avec un point-virgule épais, est notée ici $\#$.

Prenons une application $u$ de $X$ dans lui-même. Par définition, $\mathrm{id}\mathbin{\#}u=u\circ\mathrm{id}$ et $u\mathbin{\#}\mathrm{id}=\mathrm{id}\circ u$. Ces deux composées valent $u$, donc **l'identité est neutre**.

La fonction $g$ est constante de valeur $a$ et fixe $a$. Ainsi $g\mathbin{\#}g=g$. Comme $g(b)=a$ diffère de $b$, l'unicité de Q1 montre que **$g$ est idempotent sans être neutre**.

> [!METHODE]
> Pour une application $u$ d'un ensemble dans lui-même, l'idempotence signifie que tout point de son image est fixe. Évaluer $u\circ u$ en un point quelconque permet de retrouver cette caractérisation.

### Q3

> [!INDICATION]
> Placer d'abord dans la table les produits faisant intervenir l'identité. Examiner ensuite l'effet de deux échanges successifs.

#### Solution

La permutation $f$ échange les deux lettres, donc $f\circ f=\mathrm{id}$. Avec Q2, on obtient la table suivante, le facteur de gauche étant lu en ligne.

```text
 #  | id   f
----+--------
 id | id   f
 f  | f    id
```

Les quatre produits appartiennent à $\mathbb B$. La restriction à $\mathbb B$ hérite de l'associativité de la composition. **$(\mathbb B,\#)$ est un semi-groupe**, dont la loi devient le OU exclusif en codant $\mathrm{id}$ par 0 et $f$ par 1.

### Q4

> [!INDICATION]
> Comparer l'évolution du compteur de lettres à celle de la valeur booléenne quand on lit la dernière lettre.

> [!INDICATION]
> Formuler un invariant valable pour les deux valeurs possibles du booléen. Penser à commencer par le mot vide.

#### Solution

Notons $N_a(w)$ le nombre de lettres $a$ dans $w$. Montrons par récurrence sur la longueur que $\Psi_a(w)$ est le reste de $N_a(w)$ modulo 2.

Pour le mot vide, les deux nombres valent 0. Ajouter $b$ laisse les deux inchangés. Ajouter $a$ augmente le compteur d'une unité et échange 0 et 1 par le OU exclusif avec 1. La propriété est donc héréditaire.

Ainsi **$\Psi_a(w)=0$ si et seulement si le nombre de $a$ est pair**.

Par exemple, au fil de la lecture de $aaba$, les valeurs successives, en incluant le départ, sont $0,1,0,0,1$. La troisième lettre conserve l'état atteint au bout des deux premières.

### Q5

> [!INDICATION]
> Pour comparer deux applications, les évaluer sur un état quelconque.

> [!INDICATION]
> Repérer dans l'identité (1) l'état intermédiaire obtenu après lecture du premier mot. Relire ensuite la définition de $\#$.

#### Solution

L'automate étant complet, chaque mot $w$ définit la transformation $\psi(w)$ qui envoie chaque état $q$ sur l'état atteint après lecture de ce mot. Pour deux mots $u$ et $v$, l'identité (1) donne en tout état

$$
\begin{aligned}
\psi(uv)(q) &= \delta^*(q,uv) \\
&= \delta^*(\delta^*(q,u),v) \\
&= \psi(v)(\psi(u)(q)) \\
&= (\psi(u)\mathbin{\#}\psi(v))(q).
\end{aligned}
$$

L'égalité en tout état prouve la propriété de morphisme

$$\boxed{\psi(uv)=\psi(u)\mathbin{\#}\psi(v)}$$

> [!PIEGE]
> Dans $g\circ f$, c'est $f$ qui agit d'abord. La notation $f\mathbin{\#}g$ permet d'écrire en premier la transformation correspondant au premier mot lu. Tester seulement l'état initial ne prouverait pas l'égalité des transformations.

### Q6

> [!INDICATION]
> Partir de l'appartenance à une image réciproque et déplier successivement les définitions de $F'$ puis de $\psi$.

#### Solution

Soit $w\in\psi^{-1}(F')$. La transformation $\psi(w)$ appartient à $F'$, l'ensemble des applications qui envoient $q_0$ dans un état final. Comme $\psi(w)(q_0)=\delta^*(q_0,w)$, l'automate accepte $w$. D'où

$$\boxed{\psi^{-1}(F')\subseteq L}$$

### Q7

> [!INDICATION]
> Partir cette fois d'une exécution acceptante de l'automate. Quelle propriété de la transformation du mot suffit pour qu'elle appartienne à $F'$ ?

#### Solution

Soit $w\in L$. L'état atteint en lisant $w$ depuis $q_0$ est final. Ainsi $\psi(w)(q_0)\in F$, ce qui place $\psi(w)$ dans $F'$. On obtient

$$\boxed{L\subseteq\psi^{-1}(F')}$$

Les deux inclusions donnent **$L=\psi^{-1}(F')$**.

> [!METHODE]
> Distinguer les objets que l'on teste. L'ensemble $L$ contient des mots, $F'$ des transformations et $F$ des états. L'écriture $\psi^{-1}(F')$ ne suppose aucune bijectivité de $\psi$.

## Partie II — Forêts de factorisation

Un arbre décrit un découpage du mot. Lire ses feuilles de gauche à droite doit reproduire le mot initial, avec toutes ses répétitions.

**Rappel de cours.** Une feuille représente une lettre et sa hauteur vaut 0. Un père a pour hauteur 1 plus la plus grande hauteur de ses enfants. Le sujet autorise deux enfants sans restriction de valeur. À partir de trois, toutes leurs images doivent être égales à un même idempotent. Une seule branche sous un père est interdite.

La notation `mot/valeur` permet de contrôler ces conditions sur le dessin. Pour le morphisme de parité, l'étiquette `ab/1` de l'exemple 6 est correcte, puisque $ab$ contient un seul $a$. La phrase située sous ce dessin comporte une coquille.

### Q8

> [!INDICATION]
> Repartir du mot entier de l'exemple 6. Que devient la racine si l'on choisit une seule coupure dans ce mot ?

#### Solution

On sépare les deux $b$ des deux $a$. Chaque étiquette indique le mot puis son image par $\Psi_a$.

```text
          bbaa/0
         /      \
      bb/0      aa/0
     /   \      /   \
   b/0   b/0  a/1   a/1
```

Les deux facteurs ont un nombre pair de $a$. Tous les nœuds internes sont binaires. **La racine a deux enfants**, alors que celle de l'exemple 6 en a trois.

En remontant des feuilles, on lit $0\oplus 0$ à gauche et $1\oplus 1$ à droite. On combine ensuite les deux résultats pour contrôler la racine.

### Q9

> [!INDICATION]
> Localiser précisément ce qui rend le dessin barré de l'énoncé incorrect. Peut-on changer le nombre d'enfants de sa racine ?

#### Solution

On regroupe les deux premières lettres.

```text
        aaa/1
       /     \
     aa/0    a/1
    /    \
  a/1    a/1
```

L'image de $aa$ est 0 et celle de $aaa$ est 1. **Les deux branchements sont binaires**, donc autorisés sans condition d'idempotence.

> [!PIEGE]
> Trois images identiques ne suffisent pas. La valeur 1 ne convient pas à un branchement ternaire, car $1\oplus 1=0$. En revanche, une feuille d'image 1 peut parfaitement figurer sous un père binaire.

### Q10

> [!INDICATION]
> Chercher une longueur de bloc pour laquelle la parité est idempotente.

> [!INDICATION]
> Le découpage doit fournir au moins trois blocs. Commencer par former les sous-arbres de ces blocs.

#### Solution

On découpe $a^6$ en trois facteurs $aa$, chacun d'image $1\oplus 1=0$. La valeur 0 est idempotente puisque $0\oplus 0=0$.

```text
              aaaaaa/0
                  |
      ============+============
      |           |           |
    aa/0        aa/0        aa/0
   /    \      /    \      /    \
 a/1    a/1  a/1    a/1  a/1    a/1
```

**La racine utilise la règle de l'idempotence.** Ses trois enfants ont chacun deux feuilles, d'où une hauteur totale de 2.

> [!METHODE]
> Avec des branchements uniquement binaires, une hauteur 2 permet au plus quatre feuilles. Ici, la double barre du dessin explique comment loger six feuilles à cette même hauteur. La hauteur compte les arêtes du plus long chemin vers une feuille.

## Partie III — Cas des groupes

L'objectif est de construire des arbres dont la hauteur reste bornée quand les mots s'allongent. Pour un mot de longueur $m$, on observe les $m-1$ coupures intérieures et on note la valeur du préfixe qui précède chacune d'elles.

**Rappel de cours.** Dans le groupe additif $\mathbb Z/k\mathbb Z$, tout élément a un opposé. Une translation est donc une bijection. On peut s'en servir pour comparer les cardinaux de deux ensembles, même lorsque l'un n'est pas inclus dans l'autre.

La propriété $H(p)$ porte sur les mots dont les préfixes stricts prennent au plus $p$ valeurs. Elle affirme qu'une hauteur de $3p$ suffit. Un même rang de récurrence peut donc couvrir des mots de longueurs très différentes.

### Q11

> [!INDICATION]
> Déterminer la dernière position où l'on peut couper avant la fin du mot. Quelles lettres a-t-on alors déjà lues ?

#### Solution

Par définition, $P(w)$ recueille les images des préfixes de longueurs 1 à $|w|-1$. Les préfixes stricts non vides de $b^{10}a$ sont $b,b^2,\ldots,b^{10}$. Aucun ne contient de $a$. Tous ont donc la même image 0, d'où

$$\boxed{P(b^{10}a)=\{0\}}$$

> [!PIEGE]
> Il y a dix coupures, mais un ensemble ne compte qu'une fois chaque valeur. Ajouter l'image du mot complet introduirait ici une valeur de trop.

### Q12

> [!INDICATION]
> Traduire la concaténation dans la loi d'arrivée, puis utiliser l'existence des opposés.

#### Solution

La propriété de morphisme donne $\varphi(xy)=\varphi(x)+\varphi(y)$. En ajoutant l'opposé de $\varphi(x)$ dans le groupe commutatif $\mathbb Z/k\mathbb Z$, on obtient

$$\boxed{\varphi(y)=\varphi(xy)-\varphi(x)}$$

Les opérations s'effectuent modulo $k$. Par exemple, modulo 5, si la valeur du préfixe est 4 et celle du mot entier 1, la différence se lit comme la classe de $-3$, donc 2.

### Q13

> [!INDICATION]
> Raisonner par contraposée sur la longueur. Peut-on trouver une coupure intérieure dès que le mot a deux lettres ?

#### Solution

Si $w$ avait au moins deux lettres, l'image de sa première lettre appartiendrait à $P(w)$. Ainsi, lorsque $P(w)$ est vide, le mot non vide $w$ est une lettre. L'arbre réduit à cette feuille est de hauteur 0. **$H(0)$ est vraie.**

### Q14

> [!INDICATION]
> Écrire deux préfixes successifs de valeur $t$ comme un mot et son prolongement. À quel facteur peut-on appliquer Q12 ?

#### Solution

Notons $s_j=\varphi(w[1,\ldots,j])$. Pour $t\in P(w)$, on énumère dans l'ordre croissant les positions $j_1,\ldots,j_\ell$ des préfixes stricts d'image $t$. Le préfixe qui finit en $j_{i+1}$ s'obtient en ajoutant $v_i$ à celui qui finit en $j_i$. On applique Q12 au préfixe qui finit en $j_i$ et au bloc $v_i$.

$$\varphi(v_i)=s_{j_{i+1}}-s_{j_i}$$

Les deux termes valent $t$. Pour chaque bloc intermédiaire, il vient donc

$$\boxed{\varphi(v_i)=0}$$

Si une seule coupure a la valeur $t$, il n'existe aucun bloc $v_i$. On retrouvera ce cas en Q17.

### Q15

> [!INDICATION]
> Repérer où peut finir un préfixe strict de $x$ sur l'échelle des positions de $w$. Utiliser le choix de la toute première coupure de valeur $t$.

#### Solution

Le mot $x$ est le préfixe de $w$ qui se termine en $j_1$. Tout préfixe strict de $x$ est donc un préfixe strict de $w$ qui se termine avant $j_1$. Par minimalité de $j_1$, son image diffère de $t$. Ainsi

$$P(x)\subseteq P(w)\setminus\{t\}$$

Comme $t$ appartient à l'ensemble fini $P(w)$, on conclut

$$\boxed{|P(x)|<|P(w)|}$$

### Q16

> [!INDICATION]
> Un préfixe de $v_i$ commence après le début de $w$. Le prolonger à gauche pour obtenir un préfixe de $w$.

> [!INDICATION]
> Comparer les images avant et après ce prolongement. Quelle application sur les valeurs pourrait donner une injection ?

#### Solution

Soit $z$ un préfixe strict non vide de $v_i$. Posons $j=j_i+|z|$. Cet indice est strictement compris entre $j_i$ et $j_{i+1}$. Ces deux occurrences de $t$ étant consécutives, $s_j$ diffère de $t$. Par le morphisme,

$$t+\varphi(z)=s_j$$

La translation $u\mapsto t+u$ envoie donc $P(v_i)$ dans $P(w)\setminus\{t\}$. Elle est injective car on peut soustraire $t$. Il vient

$$\boxed{|P(v_i)|<|P(w)|}$$

**Exemple.** Travaillons modulo 5, sur le mot $abca$. Les valeurs des lettres $a,b,c$ sont respectivement 1, 2 et 3. Les préfixes stricts ont pour valeurs successives 1, 3 et 1. Entre les deux occurrences de 1, le bloc $bc$ n'a qu'un préfixe strict, $b$, d'image 2. Or 2 ne figure pas dans $P(abca)$. La translation par 1 envoie bien 2 sur 3.

> [!PIEGE]
> On ne peut donc pas reprendre telle quelle l'inclusion de Q15. C'est l'ensemble translaté qui est inclus dans les valeurs restantes.

### Q17

> [!INDICATION]
> Vérifier d'abord sur quels mots on peut utiliser l'hypothèse de récurrence. Repérer ceux dont les images permettent un branchement à plus de deux enfants.

> [!INDICATION]
> Dessiner la partie centrale de l'arbre avant d'ajouter les deux extrémités. Distinguer les cas selon le nombre de blocs centraux, y compris zéro.

#### Solution

Fixons un entier $p$ entre 1 et $k$ et supposons $H(p-1)$. Prenons un mot non vide $w$ tel que $|P(w)|\le p$. Si $|P(w)|<p$, l'hypothèse suffit. Sinon, choisissons $t\in P(w)$ et écrivons

$$w=xv_1\cdots v_{\ell-1}y$$

Ici $x$ s'arrête à la première coupure de valeur $t$ et $y$ commence juste après la dernière.

Les facteurs $x$ et $y$ sont non vides car les coupures sont intérieures à $w$. Deux coupures successives délimitent aussi un bloc non vide. D'après Q15, Q16 et le résultat admis pour $y$, chaque facteur de cette écriture possède au plus $p-1$ valeurs de préfixes stricts. Chacun admet donc un arbre de hauteur au plus $d=3(p-1)$.

Si $\ell=1$, une racine binaire réunissant $x$ et $y$ suffit. La hauteur est alors au plus $d+1$.

Sinon, réunissons les $m=\ell-1$ arbres intermédiaires dans leur ordre.

- Pour $m=1$, on conserve l'arbre de $v_1$.
- Pour $m=2$, on crée une racine binaire.
- Pour $m\ge 3$, on crée une racine à $m$ enfants. Q14 donne à tous les enfants la même image 0, idempotente pour l'addition.

L'arbre central est de hauteur au plus $d+1$. On lui adjoint $x$ à gauche par un nœud binaire, puis $y$ à droite par un second. La hauteur est au plus $d+3$, soit $3p$. **On a établi $H(p)$.**

**Cas du suffixe.** En ajoutant un préfixe strict de $y$ aux $j_\ell$ premières lettres, on obtient un préfixe strict de $w$. La valeur du préfixe ainsi prolongé ne peut plus être $t$, par maximalité de $j_\ell$. La translation de Q16 fournit donc encore l'injection voulue.

> [!METHODE]
> Pour compter les étages ajoutés, suivre le trajet d'une feuille depuis un bloc central. Elle passe au plus une fois par le nœud qui réunit ces blocs, puis par les deux nœuds qui ajoutent les bords. Un nombre arbitraire de blocs centraux coûte donc au plus trois étages.

### Q18

> [!INDICATION]
> Dans quel ensemble fini se trouvent toutes les images des préfixes ? Choisir alors le bon rang de la récurrence.

#### Solution

Q13 et Q17 établissent $H(p)$ par récurrence jusqu'à $p=k$. Or $P(w)$ est inclus dans $S$, de cardinal $k$.

Par $H(k)$, tout mot non vide possède donc un arbre de factorisation $T_w$ dont la hauteur $h(T_w)$ vérifie

$$\boxed{h(T_w)\le 3|S|}$$

On a même une borne propre au mot en prenant $p=|P(w)|$. L'intérêt de passer ensuite à $k$ est de disposer d'une borne avant de connaître le mot.

## Partie IV — Semi-groupe de Brandt

Ici, le produit peut s'annuler. L'essentiel est de décrire les indices qu'un produit non nul conserve, puis de choisir des découpages où ces indices se répètent.

**Rappel de cours.** La matrice $M_{i,j}$ a un seul coefficient non nul, égal à 1, en ligne $i$ et colonne $j$. Pour le produit $M_{i,j}M_{k,\ell}$, la somme qui définit un coefficient ne peut comporter un terme non nul que si la colonne du premier 1 coïncide avec la ligne du second. C'est la règle (2) du sujet.

On peut représenter $M_{i,j}$ par une flèche de $i$ vers $j$. Un produit non nul correspond à un chemin que l'on parcourt de gauche à droite. Dès qu'un raccord échoue, le produit est nul et le reste, puisque $0_n$ est absorbant.

### Q19

> [!INDICATION]
> Faire suivre une flèche d'une seconde copie d'elle-même. Sous quelle condition le raccord est-il possible ? Traiter aussi la matrice nulle.

#### Solution

La matrice nulle est idempotente. D'après la règle (2), le carré de $M_{i,j}$ vaut $M_{i,i}$ si $i=j$. Sinon, son carré est nul et diffère de $M_{i,j}$. L'ensemble des idempotents de $\mathcal B_n$ est donc

$$\boxed{\{0_n\}\cup\{M_{1,1},\ldots,M_{n,n}\}}$$

Par exemple, pour $n=2$, on peut comparer les deux carrés suivants.

$$\begin{pmatrix}1&0\\0&0\end{pmatrix}^{2}=\begin{pmatrix}1&0\\0&0\end{pmatrix}$$

$$\begin{pmatrix}0&1\\0&0\end{pmatrix}^{2}=\begin{pmatrix}0&0\\0&0\end{pmatrix}$$

Le deuxième carré est idempotent, alors que la matrice que l'on a élevée au carré ne l'est pas.

### Q20

> [!INDICATION]
> Pour un sens de l'équivalence, calculer l'image d'un bloc de deux lettres. Pour l'autre, chercher les facteurs qui annuleraient tout le produit.

> [!INDICATION]
> L'alternance laisse plusieurs possibilités. Exploiter les deux indices de la matrice d'arrivée pour déterminer les extrémités du mot.

#### Solution

En multipliant $\varphi(a)=M_{1,2}$ par $\varphi(b)=M_{2,1}$, on obtient $\varphi(ab)=M_{1,1}$. Par Q19, toute puissance strictement positive de cette matrice vaut encore $M_{1,1}$. Le morphisme envoie donc tout mot de $(ab)^+$ sur cette matrice.

Réciproquement, supposons $\varphi(w)=M_{1,1}$. Les facteurs $aa$ et $bb$ ont pour image la matrice nulle, absorbante. Le mot $w$ alterne donc les deux lettres. Dans un produit non nul, la règle (2) conserve la ligne du premier facteur et la colonne du dernier, de proche en proche. La ligne 1 impose alors une première lettre $a$ et la colonne 1 une dernière lettre $b$.

Un tel mot alterné est une puissance strictement positive de $ab$. Ainsi **les mots d'image $M_{1,1}$ sont exactement ceux de $(ab)^+$**.

**Contrôle par les lettres extrêmes.** Dans un mot alterné, les flèches se raccordent toujours.

- De $a$ à $a$, le produit vaut $M_{1,2}$.
- De $a$ à $b$, il vaut $M_{1,1}$.
- De $b$ à $a$, il vaut $M_{2,2}$.
- De $b$ à $b$, il vaut $M_{2,1}$.

Le premier et le dernier cas couvrent aussi les mots d'une seule lettre.

### Q21

> [!INDICATION]
> Choisir des sous-arbres dont la hauteur ne dépend pas du nombre de répétitions. Avant de les réunir, vérifier leur valeur par Q20.

#### Solution

Écrivons $w=(ab)^m$ avec $m\ge 1$. Pour chaque occurrence de $ab$, on construit un arbre binaire de hauteur 1, de feuilles $a$ puis $b$.

Si $m=1$, cet arbre suffit. Si $m=2$, on réunit les deux arbres par une racine binaire. Pour $m\ge 3$, les mots étiquetant les racines des $m$ arbres ont la même image idempotente $M_{1,1}$, donc on peut réunir ces arbres sous une seule racine. **La hauteur vaut 1 dans le premier cas et 2 dans les autres.**

> [!PIEGE]
> Si le mot ne comporte qu'un bloc, ajouter une racine au-dessus de ce bloc créerait un nœud à un seul enfant. Conserver directement le sous-arbre déjà formé.

### Q22

> [!INDICATION]
> Quand les produits sont non nuls, quels indices peuvent encore dépendre de la matrice du milieu ?

> [!INDICATION]
> Tracer les flèches représentant $A$ et $B$, puis les regarder dans l'ordre inverse pour exploiter l'hypothèse sur $BA$.

#### Solution

Lorsqu'une des deux matrices $A$ et $B$ est nulle, les deux produits sont nuls. On prend alors $M_{A,B}=0_n$. Sinon, écrivons $A=M_{i,j}$ et $B=M_{k,\ell}$. Posons

$$\boxed{M_{A,B}=M_{i,\ell}}$$

Le produit $AB$ vaut cette matrice lorsque $j=k$, et vaut zéro sinon. Si $x=0_n$, le produit $AxB$ est nul. Pour $x=M_{s,t}$, les deux raccords nécessaires sont $j=s$ et $t=k$. S'ils sont satisfaits, la règle (2) donne $M_{i,\ell}$. Sinon le produit est nul. Ainsi

$$\{AB,AxB\}\subseteq\{0_n,M_{A,B}\}$$

Si de plus $BA\ne 0_n$, ses deux facteurs sont non nuls et $\ell=i$. La matrice $M_{A,B}$ est alors $M_{i,i}$, **idempotente** par Q19.

**Exemple.** Prenons $A=M_{1,2}$ et $B=M_{3,1}$ dans $\mathcal B_3$. Le raccord direct est impossible, donc $AB$ est nul. La matrice $x=M_{2,3}$ comble l'intervalle entre les deux flèches. Cette fois $AxB=M_{1,1}$ et $BA=M_{3,2}$. L'exemple montre pourquoi prendre systématiquement $AB$ pour $M_{A,B}$ échouerait.

### Q23

> [!INDICATION]
> Un facteur non vide du mot peut-il avoir une image nulle ? Utiliser ensuite les deux produits étudiés en Q22 selon que le mot situé entre les lettres extrêmes est vide ou non.

> [!INDICATION]
> Dans le bloc considéré, relever la première et la dernière lettre. Où trouve-t-on ces lettres dans l'ordre inverse ?

#### Solution

Par hypothèse, $\varphi(w)\ne 0_n$. Tout facteur non vide de $w$ a donc une image non nulle, car une image nulle annulerait le produit entier. Dans la décomposition

$$w=(abu_1)\cdots(abu_{k+1})$$

cela s'applique à $ab$ ainsi qu'aux blocs $bu_i a$ pour $1\le i\le k$. Chacun de ces blocs commence dans une occurrence retenue de $ab$ et finit dans la suivante.

Prenons $A=\varphi(b)$ et $B=\varphi(a)$. Si $u_i$ est vide, l'image de $bu_i a$ est $AB$. Sinon, elle est $A\varphi(u_i)B$. Dans les deux cas, Q22 et la non-nullité imposent

$$\boxed{\varphi(bu_i a)=M_{A,B}}$$

Pour le morphisme fixé, cette valeur ne dépend que des deux lettres. De plus, $BA$ est l'image non nulle de $ab$. Par Q22, **la valeur commune est idempotente**.

Plus explicitement, si $\varphi(a)=M_{r,s}$, le produit $BA$ impose la ligne $s$ pour l'image de la seconde lettre. Tous les blocs reviennent alors à l'indice de départ et ont pour image $M_{s,s}$.

> [!PIEGE]
> Le morphisme est défini sur $\Sigma^+$. Écrire $\varphi(\varepsilon)$ supposerait une extension qui n'est pas donnée. C'est précisément pour éviter cette difficulté que Q22 traite aussi le produit à deux facteurs.

### Q24

> [!INDICATION]
> Dans la décomposition (3), déplacer les coupures pour faire apparaître successivement les blocs étudiés à la question précédente.

> [!INDICATION]
> Écrire à part ce qui reste à gauche et à droite. Pour chaque opération de réunion, calculer la nouvelle hauteur à partir de la plus grande hauteur des enfants.

#### Solution

Sous les hypothèses de la question, $k$ est strictement positif et chaque $u_i$ est non vide. On utilise le regroupement

$$w=a\,(bu_1a)\cdots(bu_ka)\,(bu_{k+1})$$

Posons $H=\max(h_1,\ldots,h_{k+1})$. Notons $(U,V)$ la réunion ordonnée de deux arbres sous un père binaire, étiqueté par la concaténation des deux mots. Une lettre désigne sa feuille.

Pour chaque indice de 1 à $k$, on forme l'arbre $D_i=((b,A_i),a)$. Il représente $bu_i a$ et sa hauteur vaut $h_i+2$. Construisons un arbre $D$ pour la suite de ces blocs.

- Si $k=1$, prenons $D_1$.
- Si $k=2$, prenons $(D_1,D_2)$.
- Si $k\ge 3$, mettons les $D_i$ dans l'ordre sous une même racine. L'égalité et l'idempotence requises résultent de Q23.

Ainsi la hauteur de $D$ est au plus $H+3$. Le dernier bloc est représenté par $E=(b,A_{k+1})$, de hauteur au plus $H+1$. L'arbre recherché est

$$\boxed{T_w=((a,D),E)}$$

Les deux derniers branchements sont binaires et les feuilles épellent $w$ dans l'ordre. La hauteur de $(a,D)$ est majorée par $H+4$. **Celle de $T_w$ est donc au plus $H+5$.**

**Vérification sur trois occurrences de $ab$.** Pour $k=2$, le mot $abu_1abu_2abu_3$ se relit de la façon suivante.

```text
a | b u1 a | b u2 a | b u3
    bloc 1   bloc 2   fin
```

Le dernier $b$ reste avec $u_3$. Un père binaire suffit pour réunir les deux blocs centraux.

```text
Construction                         Hauteur au plus
Arbres fournis                            H
Ajout du b à gauche                       H + 1
Ajout du a à droite des blocs centraux    H + 2
Réunion de ces blocs                      H + 3
Ajout de la feuille initiale              H + 4
Raccord du dernier bloc                   H + 5
```

### Q25

> [!INDICATION]
> La décroissance de la longueur garantit que la construction se termine. Quelle quantité, bornée dès le départ en fonction de l'alphabet, pourrait décroître elle aussi ?

> [!INDICATION]
> Comparer les facteurs de longueur deux du mot de départ et ceux d'un seul mot $u_i$. Distinguer les occurrences des facteurs et les facteurs distincts.

#### Solution

Notons $D(z)$ l'ensemble des facteurs distincts de longueur 2 du mot $z$, et $d(z)$ son cardinal. Montrons par récurrence forte sur $d(w)$ que tout mot non vide d'image non nulle admet un arbre de hauteur au plus $5d(w)$.

Si $d(w)=0$, le mot est une lettre et la hauteur 0 convient. Sinon, prenons pour $ab$ les deux premières lettres de $w$. Retenons cette occurrence, puis, dans le suffixe restant, la première occurrence de $ab$, et ainsi de suite. Ces occurrences disjointes donnent la décomposition (3), même si $a=b$. Par choix de la première occurrence disponible à chaque étape, aucun des mots $u_i$ entre deux occurrences ou après la dernière ne contient $ab$.

Tout facteur de longueur 2 de $u_i$ est aussi facteur de $w$. Ainsi

$$D(u_i)\subseteq D(w)\setminus\{ab\}$$

Chaque $u_i$ non vide a une image non nulle et vérifie $d(u_i)\le d(w)-1$. Par récurrence, on peut donc prendre $h_i\le 5(d(w)-1)$. Cette majoration vaut aussi avec la convention $h_i=0$ pour un intervalle vide.

Q24 et les cas admis à sa suite donnent une hauteur au plus $5+5(d(w)-1)$, soit $5d(w)$. La récurrence est établie. Comme $D(w)$ est inclus dans $\Sigma^2$, une constante convenable est

$$\boxed{C=5|\Sigma|^2}$$

**Et si les occurrences se chevauchent ?** Dans $a^5$, on retient les positions 1 et 2, puis 3 et 4. Il reste une lettre. Le premier intervalle est vide et le dernier est $a$. Aucun ne contient $aa$, bien que le mot initial en contienne quatre occurrences en comptant les chevauchements.

> [!METHODE]
> Dans une récurrence sur une hauteur, c'est le maximum des hauteurs des fils qui intervient. Il suffit donc qu'une possibilité disparaisse dans chaque fils. Le nombre de fils peut rester arbitrairement grand. Ici la borne obtenue vaut simultanément pour toutes les tailles de matrices et tous les morphismes sur l'alphabet fixé.

## Partie V — Recherche infixe

Pour un mot de longueur $m$ et une liste de $n$ requêtes, on distinguera le coût de préparation du mot et celui d'une consultation.

**Rappel de cours.** L'automate teste si l'état atteint depuis l'état initial est final. Le lemme 1 fournit un autre test portant sur l'image du mot dans un semi-groupe fini. Dans les deux cadres, l'ensemble des valeurs acceptées est noté $F$.

Le symbole $T_w$ désigne le tableau de transitions en Q26 et Q27, puis l'arbre de factorisation à partir de Q28. Seul le second algorithme utilise le théorème 1.

### Q26

> [!INDICATION]
> Fixer un état de départ et la borne gauche du facteur. Quand la borne droite avance d'un cran, quelle partie du calcul précédent peut-on réutiliser ?

> [!INDICATION]
> Décrire l'état courant avant la première lecture, puis juste après chaque lecture. Compter les cases du tableau qu'il faut réellement remplir.

#### Solution

L'objet à calculer est le tableau $T_w$ défini juste avant la question, dont seul l'indice $w$ apparaît dans la consigne. On numérote les $d=|Q|$ états à partir de 0. La fonction `delta` prend un état et une lettre et renvoie l'état suivant en temps constant. Les indices de facteurs restent ceux du sujet, donc la lettre de position $j$ se lit `w[j - 1]` en Python.

```python
def table_facteurs(w, d, delta):
    m = len(w)
    if m == 0:
        return []
    table = [[[None] * (m + 1) for _ in range(m + 1)]
             for _ in range(d)]
    for q in range(d):
        for i in range(1, m + 1):
            etat = q
            for j in range(i, m + 1):
                etat = delta(etat, w[j - 1])
                table[q][i][j] = etat
    return table
```

Pour $q$ et $i$ fixés, on part de l'état $q$ avant toute lecture. À chaque tour, on lit une lettre supplémentaire. Par définition récursive de $\delta^*$, l'état enregistré après la lecture de la lettre de rang $j$ vérifie

$$T_w[q,i,j]=\delta^*(q,w[i,\ldots,j])$$

Chaque case utile est remplie une fois. Pour $m=|w|$, le nombre de transitions est $|Q|m(m+1)/2$. L'initialisation comprise, **le temps et l'espace sont en $O(|Q|\,|w|^2)$**. Si le mot est vide, aucune case n'est requise.

**Lecture d'une ligne de la table.** Avec l'automate de parité, l'état initial 0 représente un nombre pair de $a$. Prenons $w=aababb$ et le début de facteur $i=2$. L'état de départ est réinitialisé à 0 avant de lire la deuxième lettre.

```text
Position j          2   3   4   5   6
Lettre lue          a   b   a   b   b
État enregistré     1   1   0   0   0
```

Pour un départ $i$ quelconque, on lit $m-i+1$ lettres. Le nombre de lectures par état est donc la somme des entiers de 1 à $m$.

> [!PIEGE]
> Recopier une tranche de chaîne à chaque tour ferait payer sa longueur à chaque case. La boucle interne accède à une seule lettre. L'indice 0 des deux dernières dimensions du tableau reste inutilisé.

### Q27

> [!INDICATION]
> La table fournit un état d'arrivée pour chaque état de départ. Lequel convient quand on soumet un facteur isolé à l'automate ?

#### Solution

Le tableau booléen `finaux` indique pour chaque état son appartenance à $F$.

```python
def recherche_table(w, requetes, q0, delta, finaux):
    table = table_facteurs(w, len(finaux), delta)
    reponses = []
    for i, j in requetes:
        etat = table[q0][i][j]
        reponses.append("OUI" if finaux[etat] else "NON")
    return reponses
```

D'après Q26, l'état consulté est celui atteint depuis $q_0$ en lisant exactement le facteur demandé. Il est final si et seulement si ce facteur appartient à $L$. Les réponses sont ajoutées dans l'ordre des requêtes, y compris en cas de répétition.

Après le calcul du tableau, chaque test prend un temps constant et les $n$ ajouts coûtent au total $O(n)$. **Le temps total est $O(|Q|\,|w|^2+n)$.**

Pour vérifier le dernier intervalle de l'exemple 11, la ligne étudiée en Q26 suffit. La case correspondant à la fin du mot contient 0. Le facteur $ababb$ est donc accepté, même si le mot entier comporte trois lettres $a$.

### Q28

> [!INDICATION]
> Pour les deux feuilles de gauche, distinguer leur position dans le mot et leur rang parmi les enfants de leur père. Pour les deux nœuds du dessus, relire les étiquettes après la barre oblique.

#### Solution

Dans l'arbre de $aba$, le fils gauche $e$ porte $ab$. Le fils droit $f$ porte $a$. Chacun de ces mots contient un seul $a$. Les feuilles $g$ et $h$ sous $e$ portent respectivement la première et la deuxième lettre du mot. On obtient les **six réponses** suivantes.

$$
\begin{aligned}
\mathrm{Val}(e)&=1 \\
\mathrm{Val}(f)&=1 \\
\mathrm{Indices}(g)&=(1,1) \\
\mathrm{Indices}(h)&=(2,2) \\
\mathrm{EnfantIndice}(e,1)&=1 \\
\mathrm{EnfantIndice}(e,2)&=2
\end{aligned}
$$

Le dessin se lit en conservant les positions du mot initial.

```text
             aba/0   [1,3]
             /          \
      e : ab/1 [1,2]    f : a/1 [3,3]
        /          \
g : a/1 [1,1]   h : b/0 [2,2]
```

Ainsi `EnfantIndice` renvoie un rang local. Pour la position 3, son résultat à la racine est 2.

### Q29

> [!INDICATION]
> Quelles bornes de requête sont compatibles avec l'intervalle d'une feuille ? Suivre les premières lignes de la fonction dans cet ordre.

#### Solution

La propriété $\mathrm{HR}_w(n)$ demande que `CalculePhi` renvoie l'image exacte de chaque facteur dont les deux bornes sont dans le nœud $n$.

Une feuille représente une unique position $I$. La seule paire admissible est donc $(I,I)$, qui coïncide avec `Indices(n)`. Le test de la ligne 3 réussit et la ligne 4 renvoie `Val(n)`, l'image de la lettre $w[I]$. **$\mathrm{HR}_w(n)$ est vraie pour toute feuille.**

> [!PIEGE]
> Le test d'égalité des intervalles doit précéder tout appel à `EnfantIndice`. Une feuille n'a aucun enfant et la primitive y provoquerait une erreur.

### Q30

> [!INDICATION]
> Identifier le rôle de $p$ à la ligne 11. Avant d'utiliser l'hypothèse d'induction, prouver que la paire transmise à l'appel récursif est admissible.

#### Solution

Les enfants découpent le facteur du parent en intervalles consécutifs ordonnés. Aux lignes 5 et 6, $\ell$ et $r$ sont les rangs des enfants qui contiennent respectivement le début et la fin de la requête. Comme $i\le j$ et que le test de la ligne 7 a échoué, on a $\ell<r$.

Le fils $f$ de rang $\ell$ contient la position $i$. La ligne 11 donne sa dernière position $p$. L'intervalle $[i,p]$ est donc inclus dans celui de $f$. En appliquant l'hypothèse $\mathrm{HR}_w(f)$ à cet intervalle, on obtient après l'affectation de la ligne 13

$$\boxed{v_f=\varphi(w[i,\ldots,p])}$$

À droite, $q$ est la première position de $g$, qui contient la position $j$. On peut donc appliquer $\mathrm{HR}_w(g)$ à $[q,j]$. La ligne 14 donne alors

$$v_g=\varphi(w[q,\ldots,j])$$

Le fils de gauche fournit un suffixe de son mot, celui de droite un préfixe du sien. Ces morceaux peuvent avoir une seule lettre.

### Q31

> [!INDICATION]
> Suivre la fonction sur une requête qui rencontre deux enfants voisins sans couvrir le parent entier. Comparer le commentaire de la ligne 15 à la condition qui y figure.

> [!INDICATION]
> S'il existe des enfants strictement intermédiaires, que sait-on du nombre d'enfants du père ? En déduire la forme du produit des images des enfants entièrement couverts.

#### Solution

**Avec le test imprimé, l'affirmation est fausse.** La ligne 15 répète le test $\ell=r$ déjà écarté à la ligne 7. Dans l'arbre de Q28, interrogeons la racine de $aba$ sur l'intervalle $[2,3]$. On ne couvre pas tout le mot et les deux rangs sont 1 et 2. L'appel dans le fils gauche suit la ligne 8 jusqu'à la feuille $b$ et renvoie 0. L'appel dans le fils droit porte sur la feuille $a$ et renvoie 1.

La ligne 18 insère en plus la valeur 1 du deuxième enfant. Elle renvoie $0\oplus 1\oplus 1$, soit 0, alors que $\Psi_a(ba)=1$.

Conformément au commentaire qui décrit deux enfants consécutifs, **on remplace à la ligne 15 le test par $r=\ell+1$**. La ligne 18 reste inchangée.

Avec cette correction, la ligne 18 n'est atteinte que si $r\ge\ell+2$. Le nœud a donc au moins trois enfants. Par la règle de l'idempotence, leurs images sont toutes égales à un même idempotent $e$. Entre les deux enfants extrêmes figurent $s=r-\ell-1$ enfants entiers, avec $s\ge 1$. Le produit de leurs images vaut $e^s$. La première puissance vaut $e$, et chaque multiplication supplémentaire laisse cette valeur inchangée puisque $e^2=e$.

L'intervalle demandé se compose du suffixe gauche, de ces enfants entiers, puis du préfixe droit. Par Q30, le premier morceau a pour image $v_f$. Le dernier, qui occupe l'intervalle $[q,j]$, a pour image $v_g$ par le même raisonnement. Le morphisme préserve l'ordre des trois facteurs.

$$\varphi(w[i,\ldots,j])=v_f\cdot e\cdot v_g$$

Or $e$ est précisément $\mathrm{Val}(\mathrm{Enfant}(n,\ell+1))$. **La ligne 18 renvoie donc l'image cherchée.**

Pour deux enfants voisins, les deux morceaux se suivent directement et la ligne 16 renvoie leur produit. Si les deux indices sont dans le même enfant, la ligne 8 applique l'hypothèse d'induction à cet enfant. Enfin la ligne 4 traite tout intervalle égal à celui du nœud. Avec Q29, cela établit $\mathrm{HR}_w$ pour l'algorithme corrigé.

**Les trois cas après le test de couverture totale.**

- Si $\ell=r$, tout tient dans un seul enfant (ligne 8).
- Si $r=\ell+1$, il suffit de joindre un suffixe et un préfixe (ligne 16).
- Si $r\ge\ell+2$, des enfants entiers séparent le suffixe et le préfixe (ligne 18).

Par exemple, si les extrémités appartiennent aux enfants 2 et 6, les enfants 3, 4 et 5 sont pris intégralement. Le produit des trois valeurs vaut déjà la valeur du troisième enfant. Les deux morceaux extrêmes peuvent avoir des images différentes, car ils ne couvrent pas nécessairement leurs enfants en entier.

> [!PIEGE]
> Pour des enfants voisins, il n'y a aucun bloc intermédiaire. Chercher à donner une valeur au produit vide supposerait l'existence d'un neutre.

### Q32

> [!INDICATION]
> Tracer l'arbre des appels récursifs pour un seul intervalle. Combien d'appels peuvent être issus directement de la même invocation ?

#### Solution

On compte ici la consultation de la racine de l'arbre déjà construit. La construction elle-même est comptée en Q34. Chaque appel effectue un travail local borné par une constante $c$, les primitives et les produits dans $S$ étant à coût constant. Il lance au plus deux appels récursifs, chacun sur un enfant de hauteur strictement inférieure.

À profondeur $d$ dans l'arbre des appels, il y a donc au plus $2^d$ appels. Chaque descente faisant perdre au moins une unité de hauteur, la profondeur de l'arbre des appels est au plus $h$. La somme géométrique donne

$$1+2+\cdots+2^h=2^{h+1}-1$$

Ainsi **le coût d'une requête est en $O(2^h)$**, indépendamment du nombre d'enfants d'un nœud.

> [!METHODE]
> Compter les appels, puis le travail effectué par appel en dehors de la récursion. Le nœud du mot peut avoir des milliers d'enfants. Malgré cela, les deux rangs et la valeur intermédiaire se lisent en un nombre borné d'accès. Une boucle sur tous les enfants intermédiaires ferait perdre cette garantie.

### Q33

> [!INDICATION]
> Séparer les paramètres qui dépendent du langage de ceux qui dépendent du mot. Remplacer la hauteur par sa majoration uniforme dans le décompte de Q32.

#### Solution

Pour le langage fixé $L$, choisissons une fois pour toutes le semi-groupe fini $S$ et le morphisme du lemme 1. Pour chaque mot, on utilise l'arbre $T_w$ construit par l'algorithme du théorème 1, dont la hauteur est au plus $3|S|$. La constante $c$ de Q32 peut inclure le coût d'accès à la racine. On obtient alors la majoration

$$\boxed{A=c\bigl(2^{3|S|+1}-1\bigr)}$$

Cette constante ne dépend que de $L$. L'arbre étant donné, **chaque paire admissible** peut être traitée en temps au plus $A$.

Le quantificateur « pour tous $i$ et $j$ » signifie que la même majoration s'applique à n'importe quelle requête. Produire simultanément les réponses à tous les intervalles demanderait déjà d'écrire $m(m+1)/2$ résultats.

### Q34

> [!INDICATION]
> Identifier ce qui peut être calculé une fois pour le mot entier et ce qui doit être refait pour chaque paire d'indices.

> [!INDICATION]
> Pour prouver la correction, relier la valeur renvoyée à la racine au critère de reconnaissance du lemme 1. Pour le coût, compter séparément les invocations de construction et celles de consultation.

#### Solution

On utilise les primitives du sujet et le test corrigé de Q31. Pour le langage fixé, `produit(x, y)` calcule le produit dans $S$ et `accepte(x)` teste l'appartenance à l'ensemble $F$ du lemme 1. Ces deux opérations se font par consultation de tables fixes.

```python
def CalculePhi(noeud, i, j):
    if (i, j) == Indices(noeud):
        return Val(noeud)
    gauche = EnfantIndice(noeud, i)
    droite = EnfantIndice(noeud, j)
    f = Enfant(noeud, gauche)
    if gauche == droite:
        return CalculePhi(f, i, j)
    g = Enfant(noeud, droite)
    _, p = Indices(f)
    q, _ = Indices(g)
    vf = CalculePhi(f, i, p)
    vg = CalculePhi(g, q, j)
    if droite == gauche + 1:
        return produit(vf, vg)
    milieu = Val(Enfant(noeud, gauche + 1))
    return produit(produit(vf, milieu), vg)


def recherche_infixe(w, requetes):
    racine = Racine(w)
    reponses = []
    for i, j in requetes:
        valeur = CalculePhi(racine, i, j)
        reponses.append("OUI" if accepte(valeur) else "NON")
    return reponses
```

Par $\mathrm{HR}_w$ à la racine, la valeur testée est $\varphi(w[i,\ldots,j])$. Comme $L=\varphi^{-1}(F)$ sur les mots non vides, chaque réponse est correcte, et le parcours conserve l'ordre de la liste.

On construit l'arbre une seule fois en $O(|w|)$ par le théorème 1. La consultation de sa racine et chaque requête ont ensuite un coût constant par Q33. **Le temps total est $O(|w|+|I|)$.**

**Contrôle sur l'exemple 11.** Pour la parité du nombre de $a$ dans un facteur non vide, la valeur acceptée est 0. Les deux algorithmes donnent, sur $aababb$, les résultats suivants.

```text
Intervalle   Facteur   Image   Réponse
  [1,2]        aa        0       OUI
  [3,5]        bab       1       NON
  [1,4]        aaba      1       NON
  [2,6]        ababb     0       OUI
```

**Pourquoi l'accès au rang est-il plausible ?** Le sujet admet le coût constant de `EnfantIndice`. On peut, pour chaque nœud interne, préparer un tableau donnant pour chaque position de son intervalle le rang de l'enfant qui la contient. On remplit ce tableau en parcourant les intervalles des enfants. À profondeur fixée, les intervalles des nœuds sont disjoints, donc on écrit au plus $m$ cases. La hauteur étant bornée pour le langage fixé, le coût cumulé reste linéaire en temps et en espace.

## Bilan

- Le **tableau de transitions** demande $O(|Q|m^2)$ pour la préparation, puis $O(1)$ par requête, soit $O(|Q|m^2+n)$ au total.
- L'**arbre de factorisation** demande $O(m)$ pour la préparation, puis $O(1)$ par requête, soit $O(m+n)$ au total.

**Le gain porte sur la préparation du mot.** La table calcule à l'avance l'effet de tous les intervalles. L'arbre conserve seulement certains blocs et reconstitue la valeur demandée en descendant vers les deux extrémités.

Trois méthodes de preuve méritent d'être reprises sur d'autres sujets.

- **Comparer des ensembles par une injection.** En Q16, la translation replace les préfixes locaux dans le mot initial. Le choix de deux coupures consécutives garantit qu'une valeur manque à l'image.
- **Choisir un paramètre de récurrence borné.** En Q17 on compte les valeurs de préfixes stricts, en Q25 les facteurs distincts de longueur deux. Dans chaque cas, la disparition d'une possibilité suffit pour borner le nombre d'étages.
- **Séparer la preuve de correction et le calcul du coût.** En Q31, l'idempotence justifie la valeur unique lue au milieu. En Q32, cette même simplification garantit le coût constant du travail local.

Pour réviser, refaire d'abord la composition des transitions de Q5, puis les cas de branchement de Q17. Terminer en retraçant la requête $[2,3]$ sur $aba$ et en expliquant pourquoi deux enfants voisins demandent un traitement particulier.
