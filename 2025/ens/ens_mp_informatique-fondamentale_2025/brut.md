# ENS MP — Informatique fondamentale 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2775127ba1167b09d3123f6cc29d031de2625d5f#diff-93716eeccc90ee13333199f65283f2216b064c03bac4d9ace3ba6ec4f02bcdd1) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/09276d5ab369ebea8a5835a39541fc65dec816ad#diff-93716eeccc90ee13333199f65283f2216b064c03bac4d9ace3ba6ec4f02bcdd1) |

## Présentation du sujet

La composition « Forêts de factorisation », commune aux filières MP et MPI, dure quatre heures, sans calculatrice. Ses 34 questions étudient comment calculer l'image d'un facteur d'un mot sans relire toutes ses lettres.

Les parties I et II relient automates et semi-groupes, puis définissent les arbres de factorisation. Les parties III et IV construisent des arbres de hauteur bornée dans deux cas particuliers. La partie V applique le théorème général, admis dans cette partie, à la recherche infixe. Les positions commencent à 1 et les deux bornes de chaque facteur sont incluses.

## Partie I — Semi-groupes

### Q1

#### Solution

Soient $e$ et $e'$ deux neutres. Par neutralité de $e$ à gauche, $ee'=e'$. Par neutralité de $e'$ à droite, $ee'=e$. Ainsi $e=e'$ et **le neutre est unique s'il existe**.

### Q2

#### Solution

La loi de $T(X)$, que le sujet écrit avec un point-virgule épais, est notée ici $\#$.

Prenons une application $u$ de $X$ dans lui-même. Par définition, $\mathrm{id}\mathbin{\#}u=u\circ\mathrm{id}$ et $u\mathbin{\#}\mathrm{id}=\mathrm{id}\circ u$. Ces deux composées valent $u$, donc **l'identité est neutre**.

La fonction $g$ est constante de valeur $a$ et fixe $a$. Ainsi $g\mathbin{\#}g=g$. Comme $g(b)=a$ diffère de $b$, l'unicité de Q1 montre que **$g$ est idempotent sans être neutre**.

### Q3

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

#### Solution

Notons $N_a(w)$ le nombre de lettres $a$ dans $w$. Montrons par récurrence sur la longueur que $\Psi_a(w)$ est le reste de $N_a(w)$ modulo 2.

Pour le mot vide, les deux nombres valent 0. Ajouter $b$ laisse les deux inchangés. Ajouter $a$ augmente le compteur d'une unité et échange 0 et 1 par le OU exclusif avec 1. La propriété est donc héréditaire.

Ainsi **$\Psi_a(w)=0$ si et seulement si le nombre de $a$ est pair**.

### Q5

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

### Q6

#### Solution

Soit $w\in\psi^{-1}(F')$. La transformation $\psi(w)$ appartient à $F'$, l'ensemble des applications qui envoient $q_0$ dans un état final. Comme $\psi(w)(q_0)=\delta^*(q_0,w)$, l'automate accepte $w$. D'où

$$\boxed{\psi^{-1}(F')\subseteq L}$$

### Q7

#### Solution

Soit $w\in L$. L'état atteint en lisant $w$ depuis $q_0$ est final. Ainsi $\psi(w)(q_0)\in F$, ce qui place $\psi(w)$ dans $F'$. On obtient

$$\boxed{L\subseteq\psi^{-1}(F')}$$

Les deux inclusions donnent **$L=\psi^{-1}(F')$**.

## Partie II — Forêts de factorisation

### Q8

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

### Q9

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

### Q10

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

## Partie III — Cas des groupes

### Q11

#### Solution

Par définition, $P(w)$ recueille les images des préfixes de longueurs 1 à $|w|-1$. Les préfixes stricts non vides de $b^{10}a$ sont $b,b^2,\ldots,b^{10}$. Aucun ne contient de $a$. Tous ont donc la même image 0, d'où

$$\boxed{P(b^{10}a)=\{0\}}$$

### Q12

#### Solution

La propriété de morphisme donne $\varphi(xy)=\varphi(x)+\varphi(y)$. En ajoutant l'opposé de $\varphi(x)$ dans le groupe commutatif $\mathbb Z/k\mathbb Z$, on obtient

$$\boxed{\varphi(y)=\varphi(xy)-\varphi(x)}$$

### Q13

#### Solution

Si $w$ avait au moins deux lettres, l'image de sa première lettre appartiendrait à $P(w)$. Ainsi, lorsque $P(w)$ est vide, le mot non vide $w$ est une lettre. L'arbre réduit à cette feuille est de hauteur 0. **$H(0)$ est vraie.**

### Q14

#### Solution

Notons $s_j=\varphi(w[1,\ldots,j])$. Pour $t\in P(w)$, on énumère dans l'ordre croissant les positions $j_1,\ldots,j_\ell$ des préfixes stricts d'image $t$. Le préfixe qui finit en $j_{i+1}$ s'obtient en ajoutant $v_i$ à celui qui finit en $j_i$. On applique Q12 au préfixe qui finit en $j_i$ et au bloc $v_i$.

$$\varphi(v_i)=s_{j_{i+1}}-s_{j_i}$$

Les deux termes valent $t$. Pour chaque bloc intermédiaire, il vient donc

$$\boxed{\varphi(v_i)=0}$$

### Q15

#### Solution

Le mot $x$ est le préfixe de $w$ qui se termine en $j_1$. Tout préfixe strict de $x$ est donc un préfixe strict de $w$ qui se termine avant $j_1$. Par minimalité de $j_1$, son image diffère de $t$. Ainsi

$$P(x)\subseteq P(w)\setminus\{t\}$$

Comme $t$ appartient à l'ensemble fini $P(w)$, on conclut

$$\boxed{|P(x)|<|P(w)|}$$

### Q16

#### Solution

Soit $z$ un préfixe strict non vide de $v_i$. Posons $j=j_i+|z|$. Cet indice est strictement compris entre $j_i$ et $j_{i+1}$. Ces deux occurrences de $t$ étant consécutives, $s_j$ diffère de $t$. Par le morphisme,

$$t+\varphi(z)=s_j$$

La translation $u\mapsto t+u$ envoie donc $P(v_i)$ dans $P(w)\setminus\{t\}$. Elle est injective car on peut soustraire $t$. Il vient

$$\boxed{|P(v_i)|<|P(w)|}$$

### Q17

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

### Q18

#### Solution

Q13 et Q17 établissent $H(p)$ par récurrence jusqu'à $p=k$. Or $P(w)$ est inclus dans $S$, de cardinal $k$.

Par $H(k)$, tout mot non vide possède donc un arbre de factorisation $T_w$ dont la hauteur $h(T_w)$ vérifie

$$\boxed{h(T_w)\le 3|S|}$$

## Partie IV — Semi-groupe de Brandt

### Q19

#### Solution

La matrice nulle est idempotente. D'après la règle (2), le carré de $M_{i,j}$ vaut $M_{i,i}$ si $i=j$. Sinon, son carré est nul et diffère de $M_{i,j}$. L'ensemble des idempotents de $\mathcal B_n$ est donc

$$\boxed{\{0_n\}\cup\{M_{1,1},\ldots,M_{n,n}\}}$$

### Q20

#### Solution

En multipliant $\varphi(a)=M_{1,2}$ par $\varphi(b)=M_{2,1}$, on obtient $\varphi(ab)=M_{1,1}$. Par Q19, toute puissance strictement positive de cette matrice vaut encore $M_{1,1}$. Le morphisme envoie donc tout mot de $(ab)^+$ sur cette matrice.

Réciproquement, supposons $\varphi(w)=M_{1,1}$. Les facteurs $aa$ et $bb$ ont pour image la matrice nulle, absorbante. Le mot $w$ alterne donc les deux lettres. Dans un produit non nul, la règle (2) conserve la ligne du premier facteur et la colonne du dernier, de proche en proche. La ligne 1 impose alors une première lettre $a$ et la colonne 1 une dernière lettre $b$.

Un tel mot alterné est une puissance strictement positive de $ab$. Ainsi **les mots d'image $M_{1,1}$ sont exactement ceux de $(ab)^+$**.

### Q21

#### Solution

Écrivons $w=(ab)^m$ avec $m\ge 1$. Pour chaque occurrence de $ab$, on construit un arbre binaire de hauteur 1, de feuilles $a$ puis $b$.

Si $m=1$, cet arbre suffit. Si $m=2$, on réunit les deux arbres par une racine binaire. Pour $m\ge 3$, les mots étiquetant les racines des $m$ arbres ont la même image idempotente $M_{1,1}$, donc on peut réunir ces arbres sous une seule racine. **La hauteur vaut 1 dans le premier cas et 2 dans les autres.**

### Q22

#### Solution

Lorsqu'une des deux matrices $A$ et $B$ est nulle, les deux produits sont nuls. On prend alors $M_{A,B}=0_n$. Sinon, écrivons $A=M_{i,j}$ et $B=M_{k,\ell}$. Posons

$$\boxed{M_{A,B}=M_{i,\ell}}$$

Le produit $AB$ vaut cette matrice lorsque $j=k$, et vaut zéro sinon. Si $x=0_n$, le produit $AxB$ est nul. Pour $x=M_{s,t}$, les deux raccords nécessaires sont $j=s$ et $t=k$. S'ils sont satisfaits, la règle (2) donne $M_{i,\ell}$. Sinon le produit est nul. Ainsi

$$\{AB,AxB\}\subseteq\{0_n,M_{A,B}\}$$

Si de plus $BA\ne 0_n$, ses deux facteurs sont non nuls et $\ell=i$. La matrice $M_{A,B}$ est alors $M_{i,i}$, **idempotente** par Q19.

### Q23

#### Solution

Par hypothèse, $\varphi(w)\ne 0_n$. Tout facteur non vide de $w$ a donc une image non nulle, car une image nulle annulerait le produit entier. Dans la décomposition

$$w=(abu_1)\cdots(abu_{k+1})$$

cela s'applique à $ab$ ainsi qu'aux blocs $bu_i a$ pour $1\le i\le k$. Chacun de ces blocs commence dans une occurrence retenue de $ab$ et finit dans la suivante.

Prenons $A=\varphi(b)$ et $B=\varphi(a)$. Si $u_i$ est vide, l'image de $bu_i a$ est $AB$. Sinon, elle est $A\varphi(u_i)B$. Dans les deux cas, Q22 et la non-nullité imposent

$$\boxed{\varphi(bu_i a)=M_{A,B}}$$

Pour le morphisme fixé, cette valeur ne dépend que des deux lettres. De plus, $BA$ est l'image non nulle de $ab$. Par Q22, **la valeur commune est idempotente**.

Plus explicitement, si $\varphi(a)=M_{r,s}$, le produit $BA$ impose la ligne $s$ pour l'image de la seconde lettre. Tous les blocs reviennent alors à l'indice de départ et ont pour image $M_{s,s}$.

### Q24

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

### Q25

#### Solution

Notons $D(z)$ l'ensemble des facteurs distincts de longueur 2 du mot $z$, et $d(z)$ son cardinal. Montrons par récurrence forte sur $d(w)$ que tout mot non vide d'image non nulle admet un arbre de hauteur au plus $5d(w)$.

Si $d(w)=0$, le mot est une lettre et la hauteur 0 convient. Sinon, prenons pour $ab$ les deux premières lettres de $w$. Retenons cette occurrence, puis, dans le suffixe restant, la première occurrence de $ab$, et ainsi de suite. Ces occurrences disjointes donnent la décomposition (3), même si $a=b$. Par choix de la première occurrence disponible à chaque étape, aucun des mots $u_i$ entre deux occurrences ou après la dernière ne contient $ab$.

Tout facteur de longueur 2 de $u_i$ est aussi facteur de $w$. Ainsi

$$D(u_i)\subseteq D(w)\setminus\{ab\}$$

Chaque $u_i$ non vide a une image non nulle et vérifie $d(u_i)\le d(w)-1$. Par récurrence, on peut donc prendre $h_i\le 5(d(w)-1)$. Cette majoration vaut aussi avec la convention $h_i=0$ pour un intervalle vide.

Q24 et les cas admis à sa suite donnent une hauteur au plus $5+5(d(w)-1)$, soit $5d(w)$. La récurrence est établie. Comme $D(w)$ est inclus dans $\Sigma^2$, une constante convenable est

$$\boxed{C=5|\Sigma|^2}$$

## Partie V — Recherche infixe

### Q26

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

### Q27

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

### Q28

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

### Q29

#### Solution

La propriété $\mathrm{HR}_w(n)$ demande que `CalculePhi` renvoie l'image exacte de chaque facteur dont les deux bornes sont dans le nœud $n$.

Une feuille représente une unique position $I$. La seule paire admissible est donc $(I,I)$, qui coïncide avec `Indices(n)`. Le test de la ligne 3 réussit et la ligne 4 renvoie `Val(n)`, l'image de la lettre $w[I]$. **$\mathrm{HR}_w(n)$ est vraie pour toute feuille.**

### Q30

#### Solution

Les enfants découpent le facteur du parent en intervalles consécutifs ordonnés. Aux lignes 5 et 6, $\ell$ et $r$ sont les rangs des enfants qui contiennent respectivement le début et la fin de la requête. Comme $i\le j$ et que le test de la ligne 7 a échoué, on a $\ell<r$.

Le fils $f$ de rang $\ell$ contient la position $i$. La ligne 11 donne sa dernière position $p$. L'intervalle $[i,p]$ est donc inclus dans celui de $f$. En appliquant l'hypothèse $\mathrm{HR}_w(f)$ à cet intervalle, on obtient après l'affectation de la ligne 13

$$\boxed{v_f=\varphi(w[i,\ldots,p])}$$

### Q31

#### Solution

**Avec le test imprimé, l'affirmation est fausse.** La ligne 15 répète le test $\ell=r$ déjà écarté à la ligne 7. Dans l'arbre de Q28, interrogeons la racine de $aba$ sur l'intervalle $[2,3]$. On ne couvre pas tout le mot et les deux rangs sont 1 et 2. L'appel dans le fils gauche suit la ligne 8 jusqu'à la feuille $b$ et renvoie 0. L'appel dans le fils droit porte sur la feuille $a$ et renvoie 1.

La ligne 18 insère en plus la valeur 1 du deuxième enfant. Elle renvoie $0\oplus 1\oplus 1$, soit 0, alors que $\Psi_a(ba)=1$.

Conformément au commentaire qui décrit deux enfants consécutifs, **on remplace à la ligne 15 le test par $r=\ell+1$**. La ligne 18 reste inchangée.

Avec cette correction, la ligne 18 n'est atteinte que si $r\ge\ell+2$. Le nœud a donc au moins trois enfants. Par la règle de l'idempotence, leurs images sont toutes égales à un même idempotent $e$. Entre les deux enfants extrêmes figurent $s=r-\ell-1$ enfants entiers, avec $s\ge 1$. Le produit de leurs images vaut $e^s$. La première puissance vaut $e$, et chaque multiplication supplémentaire laisse cette valeur inchangée puisque $e^2=e$.

L'intervalle demandé se compose du suffixe gauche, de ces enfants entiers, puis du préfixe droit. Par Q30, le premier morceau a pour image $v_f$. Le dernier, qui occupe l'intervalle $[q,j]$, a pour image $v_g$ par le même raisonnement. Le morphisme préserve l'ordre des trois facteurs.

$$\varphi(w[i,\ldots,j])=v_f\cdot e\cdot v_g$$

Or $e$ est précisément $\mathrm{Val}(\mathrm{Enfant}(n,\ell+1))$. **La ligne 18 renvoie donc l'image cherchée.**

Pour deux enfants voisins, les deux morceaux se suivent directement et la ligne 16 renvoie leur produit. Si les deux indices sont dans le même enfant, la ligne 8 applique l'hypothèse d'induction à cet enfant. Enfin la ligne 4 traite tout intervalle égal à celui du nœud. Avec Q29, cela établit $\mathrm{HR}_w$ pour l'algorithme corrigé.

### Q32

#### Solution

On compte ici la consultation de la racine de l'arbre déjà construit. La construction elle-même est comptée en Q34. Chaque appel effectue un travail local borné par une constante $c$, les primitives et les produits dans $S$ étant à coût constant. Il lance au plus deux appels récursifs, chacun sur un enfant de hauteur strictement inférieure.

À profondeur $d$ dans l'arbre des appels, il y a donc au plus $2^d$ appels. Chaque descente faisant perdre au moins une unité de hauteur, la profondeur de l'arbre des appels est au plus $h$. La somme géométrique donne

$$1+2+\cdots+2^h=2^{h+1}-1$$

Ainsi **le coût d'une requête est en $O(2^h)$**, indépendamment du nombre d'enfants d'un nœud.

### Q33

#### Solution

Pour le langage fixé $L$, choisissons une fois pour toutes le semi-groupe fini $S$ et le morphisme du lemme 1. Pour chaque mot, on utilise l'arbre $T_w$ construit par l'algorithme du théorème 1, dont la hauteur est au plus $3|S|$. La constante $c$ de Q32 peut inclure le coût d'accès à la racine. On obtient alors la majoration

$$\boxed{A=c\bigl(2^{3|S|+1}-1\bigr)}$$

Cette constante ne dépend que de $L$. L'arbre étant donné, **chaque paire admissible** peut être traitée en temps au plus $A$.

### Q34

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

## Bilan

Les valeurs des préfixes stricts donnent la borne de hauteur $3|S|$ dans le groupe cyclique. Dans le semi-groupe de Brandt, la disparition d'un facteur de longueur deux à chaque étape donne la borne $5|\Sigma|^2$ pour les mots d'image non nulle.

Pour un langage régulier fixé, l'arbre de factorisation ramène le prétraitement de quadratique à linéaire en la longueur du mot. Les deux méthodes répondent ensuite en temps constant par requête.
