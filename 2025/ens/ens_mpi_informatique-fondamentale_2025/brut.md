# ENS MPI — Informatique fondamentale 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6297ec492b32d327b1af269adc5a3d6aa19b1032#diff-1880b6faf5b8d3c0338e9f49268614618df435b0222f921f02f0eee798f38034) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1a4eb3aef776919434afc02cb5e8f5650a2031f0#diff-1880b6faf5b8d3c0338e9f49268614618df435b0222f921f02f0eee798f38034) |

## Présentation du sujet

**Forêts de factorisation** est la composition commune aux filières MP et MPI du 18 avril 2025. Elle comporte 34 questions en quatre heures, sans calculatrice.

Les parties I et II relient la reconnaissance par automate à un produit dans un semi-groupe, puis organisent ce produit en arbre. Les parties III et IV établissent des bornes de hauteur pour un groupe cyclique et pour le semi-groupe de Brandt dans le cas d'un produit non nul. La partie V applique le théorème général admis à la reconnaissance de facteurs d'un mot.

On note $w[i..j]$ le facteur d'indices $i$ à $j$ inclus, à partir de 1. La hauteur d'une feuille est nulle.

## Partie I — Semi-groupes

La loi de $T(X)$, que le sujet note par un point-virgule épais, est écrite ici $\#$. Ainsi $u\mathbin{\#}v=v\circ u$. On applique d'abord $u$, puis $v$.

### Q1

#### Solution

Soient $e$ et $e'$ deux éléments neutres. Par neutralité à gauche de $e$, le produit $ee'$ vaut $e'$.

Par neutralité à droite de $e'$, le même produit vaut $e$. Ainsi **le neutre est unique** lorsqu'il existe.

### Q2

#### Solution

Soit $u$ une application de $X$ dans lui-même. Les deux produits $\mathrm{id}\mathbin{\#}u$ et $u\mathbin{\#}\mathrm{id}$ valent $u$. **L'identité est neutre.**

La constante $g$ envoie tout point sur $a$ et fixe $a$. Ainsi $g\circ g=g$, donc $g$ est **idempotent**. Comme $g(b)=a$, elle diffère de l'identité et **n'est pas neutre** par Q1.

### Q3

#### Solution

La permutation $f$ échange les deux points, donc $f\circ f=\mathrm{id}$. Avec le facteur de gauche en ligne, on obtient la table suivante.

| $\#$ | $\mathrm{id}$ | $f$ |
|---|---|---|
| $\mathrm{id}$ | $\mathrm{id}$ | $f$ |
| $f$ | $f$ | $\mathrm{id}$ |

Les quatre produits appartiennent à $\mathbb B$ et l'associativité est héritée de $T(X)$. **$(\mathbb B,\#)$ est un semi-groupe.**

### Q4

#### Solution

Notons $N_a(w)$ le nombre d'occurrences de $a$ dans $w$. Montrons par récurrence sur la longueur que

$$
\Psi_a(w)=N_a(w)\bmod 2.
$$

Pour $\varepsilon$, les deux membres valent zéro. Ajouter un $b$ les conserve. Ajouter un $a$ augmente le compteur d'une unité et applique $\oplus\,1$ à la valeur du morphisme, ce qui change la parité dans les deux membres. La formule vaut donc pour toute longueur. **La valeur est nulle exactement pour un nombre pair de $a$.**

### Q5

#### Solution

Pour tout état $q$, l'identité (1) donne

$$
\psi(uv)(q)=\delta^*(\delta^*(q,u),v).
$$

Le membre de droite est $\psi(v)(\psi(u)(q))$. Par définition de $\#$, c'est l'image de $q$ par $\psi(u)\mathbin{\#}\psi(v)$. Les deux applications coïncident sur $Q$ tout entier, d'où

$$
\boxed{\psi(uv)=\psi(u)\mathbin{\#}\psi(v)}.
$$

C'est la propriété de morphisme.

### Q6

#### Solution

Soit $w\in\psi^{-1}(F')$. Alors $\psi(w)$ appartient à $F'$, donc $\psi(w)(q_0)$ est final.

C'est précisément l'état atteint en lisant $w$ depuis $q_0$. L'automate accepte $w$, d'où

$$
\boxed{\psi^{-1}(F')\subseteq L}.
$$

### Q7

#### Solution

Pour $w\in L$, l'état $\delta^*(q_0,w)$ appartient à $F$. Ainsi $\psi(w)$ envoie $q_0$ dans $F$.

Cette fonction appartient donc à $F'$. On a donc $L\subseteq\psi^{-1}(F')$. Avec Q6,

$$
\boxed{L=\psi^{-1}(F')}.
$$

## Partie II — Forêts de factorisation

### Q8

#### Solution

On sépare les deux $b$ des deux $a$. On utilise uniquement des nœuds internes binaires.

```text
          bbaa/0
         /      \
      bb/0      aa/0
      /  \      /  \
    b/0  b/0  a/1  a/1
```

Les deux blocs ont chacun un nombre pair de $a$. **La racine a deux enfants**, alors que celle de l'exemple 6 en a trois.

### Q9

#### Solution

On isole le dernier $a$.

```text
        aaa/1
        /   \
     aa/0   a/1
     /  \
   a/1  a/1
```

**Les deux nœuds internes sont binaires.** Les deux feuilles sœurs sous $aa$ peuvent donc avoir pour image 1, bien que cette valeur ne soit pas idempotente.

### Q10

#### Solution

Chaque bloc $aa$ a pour image $1\oplus 1$, soit 0. Comme $0\oplus 0=0$, on peut réunir les trois blocs en une fois.

```text
             aaaaaa/0
       +========+========+
     aa/0     aa/0     aa/0
     /  \     /  \     /  \
   a/1  a/1 a/1  a/1 a/1  a/1
```

**La racine applique la règle de l'idempotence** et les trois nœuds inférieurs appliquent la règle binaire. La hauteur vaut 2.

## Partie III — Cas des groupes

On note $P(w)$ l'ensemble des images des préfixes stricts non vides de $w$. On travaille dans le groupe cyclique d'ordre $k$. La propriété $H(p)$ affirme l'existence d'un arbre de hauteur au plus $3p$ dès que $|P(w)|\le p$.

### Q11

#### Solution

Les préfixes stricts non vides de $b^{10}a$ sont les dix mots $b^j$ pour $j$ de 1 à 10. Aucun ne contient de $a$. Par Q4, tous ont la même image, donc

$$
\boxed{P(b^{10}a)=\{0\}}.
$$

### Q12

#### Solution

Dans $\mathbb Z/k\mathbb Z$, la propriété de morphisme s'écrit $\varphi(xy)=\varphi(x)+\varphi(y)$. En ajoutant l'opposé de $\varphi(x)$ et en utilisant la commutativité, on trouve

$$
\boxed{\varphi(y)=\varphi(xy)-\varphi(x)}.
$$

### Q13

#### Solution

Si $P(w)$ est vide, $w$ ne peut avoir deux lettres ou plus, car sa première lettre serait un préfixe strict non vide. Ainsi $w$ est une lettre. Son arbre réduit à une feuille a hauteur zéro, ce qui établit **$H(0)$**.

### Q14

#### Solution

Posons $U_j=w[1..j]$. Les indices $j_1,\ldots,j_\ell$ sont ceux des **préfixes stricts non vides** d'image $t$, dans l'ordre croissant. Pour chaque paire de coupures consécutives, on a $U_{j_{i+1}}=U_{j_i}v_i$. Par Q12, l'image de $v_i$ est la différence $t-t$, d'où

$$
\boxed{\varphi(v_i)=0}.
$$

### Q15

#### Solution

Tout préfixe strict non vide de $x$ est un $U_j$ de longueur strictement inférieure à $j_1$. Par minimalité de $j_1$, son image est différente de $t$. Ainsi

$$
P(x)\subseteq P(w)\setminus\{t\}.
$$

Comme $t$ appartient à l'ensemble fini $P(w)$, on obtient **$|P(x)|<|P(w)|$**.

### Q16

#### Solution

Soit $z$ un préfixe strict non vide de $v_i$. Le mot $U_{j_i}z$ est un préfixe de $w$. Sa longueur est strictement comprise entre $j_i$ et $j_{i+1}$.

Son image est $t+\varphi(z)$ et ne peut être $t$, car les deux indices sont consécutifs dans la liste. Par conséquent,

$$
t+P(v_i)\subseteq P(w)\setminus\{t\}.
$$

La translation par $t$ est bijective, d'inverse la translation par $-t$. L'ensemble de gauche a donc le cardinal de $P(v_i)$, d'où

$$
\boxed{|P(v_i)|<|P(w)|}.
$$

### Q17

#### Solution

Fixons un entier $p$ de 1 à $k$ et supposons $H(p-1)$. Prenons $w$ tel que $|P(w)|\le p$.

Si $|P(w)|<p$, l'hypothèse suffit. Sinon on choisit $t\in P(w)$ et on effectue la décomposition

$$
w=xv_1\cdots v_{\ell-1}y.
$$

Les coupures sont distinctes et intérieures au mot, donc tous les morceaux sont non vides. Par Q15, Q16 et le résultat admis pour $y$, chaque morceau a au plus $p-1$ valeurs de préfixes stricts. Par $H(p-1)$, il admet un arbre de hauteur au plus $d=3(p-1)$.

- Si $\ell=1$, on réunit $x$ et $y$ sous une racine binaire. La hauteur est au plus $d+1$.
- Sinon, posons $m=\ell-1$. Pour $m=1$, on garde l'arbre de $v_1$. Pour $m=2$, on réunit les deux arbres sous une racine binaire. Pour $m\ge 3$, on les réunit sous une seule racine par Q14, car toutes leurs images valent l'idempotent 0.

Dans le second cas, l'arbre de $v_1\cdots v_m$ a hauteur au plus $d+1$. On lui adjoint $x$ à gauche, puis $y$ à droite, par deux nœuds binaires successifs.

La hauteur est au plus $d+3$, soit $3p$. **On a prouvé $H(p)$.**

### Q18

#### Solution

La récurrence des Q13 à Q17 donne $H(k)$. Or $P(w)$ est inclus dans $S$, de cardinal $k$. Il existe donc pour tout $w$ non vide un arbre $T_w$ vérifiant

$$
\boxed{h(T_w)\le 3|S|}.
$$

## Partie IV — Semi-groupe de Brandt

### Q19

#### Solution

La matrice nulle est absorbante, donc idempotente. Par (2), le carré de $M_{i,j}$ vaut $M_{i,i}$ si $i=j$. Sinon il vaut $0_n$ et diffère de la matrice initiale.

**Les idempotents de $\mathcal B_n$ sont exactement $0_n$ et les $M_{i,i}$.**

### Q20

#### Solution

Le mot $ab$ a pour image $M_{1,2}M_{2,1}$, soit $M_{1,1}$. Cette matrice est idempotente par Q19, donc tout mot de $(ab)^+$ a cette même image.

Réciproquement, un mot d'image $M_{1,1}$ ne contient ni $aa$ ni $bb$, car leurs images sont nulles et la matrice nulle est absorbante. Il est donc alterné. Un produit non nul conserve la ligne du premier facteur et la colonne du dernier, par application répétée de (2). La ligne 1 impose une première lettre $a$ et la colonne 1 une dernière lettre $b$. Le mot est donc une répétition non vide de $ab$. Ainsi

$$
\boxed{\varphi^{-1}(\{M_{1,1}\})=(ab)^+}.
$$

### Q21

#### Solution

Écrivons $w=(ab)^m$ avec $m\ge 1$. Chaque bloc $ab$ a un arbre binaire de hauteur 1. Pour un seul bloc, on le conserve. Pour deux, on ajoute une racine binaire. Pour au moins trois blocs, on les place tous sous une même racine, car ils ont la même image idempotente $M_{1,1}$. **La hauteur est au plus 2** dans tous les cas.

### Q22

#### Solution

Si $A$ ou $B$ est nul, posons $M_{A,B}=0_n$. Alors les deux produits demandés sont nuls. Sinon écrivons $A=M_{i,j}$ et $B=M_{k,\ell}$. Posons

$$
\boxed{M_{A,B}=M_{i,\ell}}.
$$

Par (2), $AB$ vaut cette matrice si $j=k$ et vaut zéro sinon. Pour $x=0_n$, le produit $AxB$ est nul.

Si $x=M_{p,q}$, un produit non nul exige à la fois $j=p$ et $q=k$. Ces deux conditions réunies donnent précisément $M_{i,\ell}$. Les deux produits appartiennent bien à $\{0_n,M_{A,B}\}$.

Enfin, si $BA\ne 0_n$, alors $A$ et $B$ sont non nuls et (2) impose $\ell=i$. La matrice choisie est alors $M_{i,i}$, **idempotente** par Q19.

### Q23

#### Solution

Tout facteur non vide de $w$ a une image non nulle, car un facteur d'image nulle annulerait le produit entier. En particulier, $\varphi(ab)\ne 0_n$. Il existe donc des indices $r,s,t$ tels que $\varphi(a)=M_{r,s}$ et $\varphi(b)=M_{s,t}$.

Appliquons Q22 avec $A=\varphi(b)$ et $B=\varphi(a)$. Chacun des $k$ facteurs $bu_i a$ va de la seconde lettre d'une occurrence choisie de $ab$ à la première de la suivante.

Son image est $AB$ si $u_i$ est vide, et $A\varphi(u_i)B$ sinon. Comme elle est non nulle, Q22 donne

$$
\boxed{\varphi(bu_i a)=M_{s,s}}.
$$

Cette valeur est idempotente et indépendante de $u_i$. Le raisonnement vaut aussi si $a=b$.

### Q24

#### Solution

Notons $(U,V)$ l'arbre de racine binaire dont les sous-arbres sont $U$ et $V$. Une lettre désigne aussi la feuille correspondante. Dans cette question $k$ est strictement positif et les $u_i$ sont non vides. Regroupons le mot sous la forme

$$
w=a\,(bu_1a)\cdots(bu_ka)\,(bu_{k+1}).
$$

Pour chacun des $k$ blocs intérieurs, prenons $D_i=((b,A_i),a)$, de hauteur $h_i+2$. Le dernier morceau a pour arbre $E=(b,A_{k+1})$, de hauteur $h_{k+1}+1$.

Posons $H=\max(h_1,\ldots,h_{k+1})$. Si $k=1$, prenons $D=D_1$. Si $k=2$, prenons $D=(D_1,D_2)$.

Si $k\ge 3$, réunissons dans l'ordre les $D_i$ sous une même racine, ce qui est permis par Q23. Dans tous les cas $D$ a hauteur au plus $H+3$.

**L'arbre $(a,(D,E))$ convient.** À chaque nœud interne, on inscrit la concaténation des mots de ses enfants. La lecture des feuilles redonne $w$ et les deux derniers raccords sont binaires. Sa hauteur vérifie

$$
\boxed{h(T_w)\le 5+H}.
$$

### Q25

#### Solution

Soit $D(z)$ l'ensemble des facteurs distincts de longueur deux de $z$. Posons $d(z)=|D(z)|$. Montrons par récurrence forte sur $d(w)$ que tout mot non vide d'image non nulle admet un arbre de hauteur au plus $5d(w)$.

Si $d(w)=0$, le mot est une lettre et la hauteur zéro convient. Sinon, prenons pour $ab$ les deux premières lettres de $w$. Après cette première occurrence, retenons à chaque fois la première occurrence de $ab$ dans le suffixe restant, puis reprenons après elle.

On obtient (3), y compris si $a=b$. Aucun des $u_i$ ne contient $ab$ et chacun est facteur de $w$ s'il est non vide. Donc

$$
D(u_i)\subseteq D(w)\setminus\{ab\}.
$$

Tout $u_i$ non vide a une image non nulle et vérifie $d(u_i)\le d(w)-1$. La récurrence donne un arbre de hauteur au plus $5(d(w)-1)$ pour chacun. Pour les $u_i$ vides, la hauteur conventionnelle zéro vérifie aussi cette borne.

Par Q24 et son extension admise, y compris pour $k=0$, l'assemblage ajoute au plus cinq niveaux. La hauteur obtenue est donc au plus $5+5(d(w)-1)$, soit $5d(w)$.

Enfin $D(w)\subseteq\Sigma^2$. On peut donc choisir, indépendamment de $n$, de $\varphi$ et de $w$,

$$
\boxed{C=5|\Sigma|^2}.
$$

## Partie V — Recherche infixe

### Q26

#### Solution

On lit « calculer $T_w$ » à la Q26, puisque $w$ est donné et que le tableau vient d'être défini. Posons $m=|w|$. Les états sont numérotés de 0 à $|Q|-1$. Les indices du tableau commencent à 1 pour les positions du mot, avec accès à la lettre de rang $j$ par `w[j - 1]` en Python.

```python
def table_transitions(w, nb_etats, delta):
    m = len(w)
    if m == 0:
        return []
    table = [[[None] * (m + 1) for i in range(m + 1)]
             for q in range(nb_etats)]
    for q in range(nb_etats):
        for i in range(1, m + 1):
            etat = q
            for j in range(i, m + 1):
                etat = delta(etat, w[j - 1])
                table[q][i][j] = etat
    return table
```

Pour chaque couple $(q,i)$, la lecture commence dans l'état $q$ avant d'avoir lu la moindre lettre. À chaque tour, on lit la lettre suivante. Par définition récursive de $\delta^*$, après le tour d'indice $j$ on a

$$
\mathrm{etat}=\delta^*(q,w[i..j]).
$$

Chaque case utile reçoit donc la bonne valeur. Il y a $m(m+1)/2$ transitions par état, chacune à coût constant. Allocation comprise, **le temps et l'espace sont en $O(|Q|\,m^2)$** pour un mot non vide. Pour le mot vide, il n'y a aucune case à calculer.

### Q27

#### Solution

On code l'ensemble des états finaux par un tableau de booléens `final` et on note `depart` l'état $q_0$.

```python
def recherche_table(w, intervalles, nb_etats, depart, delta, final):
    table = table_transitions(w, nb_etats, delta)
    reponses = []
    for i, j in intervalles:
        arrivee = table[depart][i][j]
        reponses.append("OUI" if final[arrivee] else "NON")
    return reponses
```

D'après Q26, `arrivee` est l'état atteint depuis $q_0$ après lecture du facteur demandé. Il est final exactement lorsque ce facteur appartient à $L$. La boucle fournit donc les réponses dans l'ordre, répétitions comprises. Pour $n=|I|$, les $n$ lectures et tests coûtent $O(n)$ au total, ajouts en fin de liste compris. Le temps total vérifie

$$
\boxed{C_{\mathrm{table}}(w,I)=O(|Q|\,|w|^2+n)}.
$$

### Q28

#### Solution

Le nœud $e$ représente le préfixe $ab$. Le nœud $f$ représente le dernier $a$ de $aba$. Chacun contient un seul $a$.

Les enfants $g$ et $h$ de $e$ sont respectivement les feuilles des positions 1 et 2. On obtient les six résultats suivants.

| Appel | Résultat |
|---|---|
| `Val(e)` | $1$ |
| `Val(f)` | $1$ |
| `Indices(g)` | $(1,1)$ |
| `Indices(h)` | $(2,2)$ |
| `EnfantIndice(e, 1)` | $1$ |
| `EnfantIndice(e, 2)` | $2$ |

### Q29

#### Solution

Une feuille $n$ correspond à une seule lettre, à la position $I$. Le seul intervalle admissible est $(I,I)$, celui du nœud entier. Le test de la ligne 3 réussit et la ligne 4 renvoie `Val(n)`, soit $\varphi(w[I..I])$. Aucun accès à un enfant n'a lieu. **$HR_w(n)$ est vraie pour toute feuille.**

### Q30

#### Solution

À la ligne 13, le test de la ligne 7 a échoué. Les enfants couvrant des intervalles consécutifs et ordonnés, on a $\ell<r$. L'intervalle de l'enfant $f$ contient $i$ et se termine en $p$.

L'intervalle $[i,p]$ est donc non vide et inclus dans celui de $f$. L'hypothèse $HR_w(f)$ appliquée à l'appel de la ligne 13 donne, à son retour,

$$
\boxed{v_f=\varphi(w[i..p])}.
$$

De même, l'enfant $g$ commence en $q$ et contient $j$. La ligne 14 donne donc $v_g=\varphi(w[q..j])$.

### Q31

#### Solution

**La propriété est fausse pour la figure 1 telle qu'imprimée.** La ligne 15 répète le test $\ell=r$ de la ligne 7, qui a déjà échoué. Considérons dans l'exemple 12 la requête $(2,3)$ sur $aba$. À la racine, on traverse deux enfants adjacents. Les deux appels renvoient respectivement 0 pour le suffixe $b$ de l'enfant gauche et 1 pour l'enfant droit $a$. La ligne 18 intercale en plus la valeur du deuxième enfant, ce qui donne

$$
0\oplus 1\oplus 1=0.
$$

Or $\Psi_a(ba)=1$. Ce contre-exemple satisfait bien les hypothèses sur les enfants, car toute requête dans $ab$ porte sur le nœud entier ou sur une feuille.

**On corrige la ligne 15 en testant $r=\ell+1$**, conformément à son commentaire. Pour deux enfants adjacents, la ligne 16 renvoie alors le produit des images des deux morceaux contigus. Par Q30 et la propriété de morphisme, ce produit est l'image du facteur demandé.

À la ligne 18 ainsi atteinte, $r\ge\ell+2$. Le nœud a au moins trois enfants. Leurs images sont donc toutes égales à un même idempotent $e$. Le morceau central $w[p+1..q-1]$ est constitué des $r-\ell-1$ enfants entiers intermédiaires. Ce nombre est au moins 1. Comme chaque multiplication par une nouvelle copie de $e$ conserve $e$, on a

$$
e^{r-\ell-1}=e.
$$

C'est exactement $\mathrm{Val}(\mathrm{Enfant}(n,\ell+1))$. Le facteur demandé est la concaténation du suffixe de $f$, de ce morceau central et du préfixe de $g$. En respectant cet ordre, la propriété de morphisme et Q30 donnent

$$
\boxed{\varphi(w[i..j])=v_f\cdot e\cdot v_g}.
$$

C'est la valeur renvoyée par la **ligne 18 inchangée**. Quand la requête couvre le nœud entier, on renvoie sa valeur stockée. Si elle est contenue dans un seul enfant, l'hypothèse d'induction s'applique directement à cet enfant. Avec Q29, la correction de `CalculePhi` est donc établie pour la version rectifiée.

Voici la fonction rectifiée, où `produit` est la loi de $S$ et les accès aux nœuds sont ceux du sujet.

```python
def CalculePhi(n, i, j):
    if Indices(n) == (i, j):
        return Val(n)
    gauche = EnfantIndice(n, i)
    droite = EnfantIndice(n, j)
    f = Enfant(n, gauche)
    if gauche == droite:
        return CalculePhi(f, i, j)
    g = Enfant(n, droite)
    _, p = Indices(f)
    q, _ = Indices(g)
    vf = CalculePhi(f, i, p)
    vg = CalculePhi(g, q, j)
    if droite == gauche + 1:
        return produit(vf, vg)
    milieu = Val(Enfant(n, gauche + 1))
    return produit(produit(vf, milieu), vg)
```

### Q32

#### Solution

L'arbre est disponible. Hors appels récursifs, un appel effectue un nombre borné d'accès et au plus deux multiplications dans $S$, en temps constant par hypothèse. Il engendre au plus deux appels sur des enfants de hauteur strictement moindre.

À la profondeur $d$, on compte au plus $2^d$ appels. Les profondeurs possibles vont de zéro à la hauteur $h$ de l'arbre. Pour $h=0$, il y a un seul appel. En général, le nombre total d'appels est majoré par la somme géométrique

$$
1+2+\cdots+2^h=2^{h+1}-1.
$$

**Le temps d'une requête est en $O(2^h)$.**

### Q33

#### Solution

On fixe pour $L$ un semi-groupe fini $S$ et un morphisme de reconnaissance comme dans le lemme 1. Le théorème 1 donne $h\le 3|S|$. Si $c$ majore le coût local de chaque appel, Q32 permet de prendre pour borne du temps de calcul d'une requête

$$
\boxed{A=c\bigl(2^{3|S|+1}-1\bigr)}.
$$

Cette constante ne dépend que de $L$, une fois sa représentation choisie. Elle s'applique à chaque couple admissible d'indices sur l'arbre donné.

### Q34

#### Solution

On construit une seule fois l'arbre garanti par le théorème 1. Les éléments de $S$ sont numérotés et `accepte` est le tableau indicateur de $F\subseteq S$. On utilise `CalculePhi` avec le test de Q31.

```python
def recherche_infixe(w, intervalles, accepte):
    racine = Racine(w)
    reponses = []
    for i, j in intervalles:
        valeur = CalculePhi(racine, i, j)
        reponses.append("OUI" if accepte[valeur] else "NON")
    return reponses
```

La propriété $HR_w$ à la racine assure que `valeur` est l'image de $w[i..j]$. Par $L=\varphi^{-1}(F)$, le test produit la réponse voulue. L'ordre est celui de $I$. La construction coûte $O(|w|)$ et Q33 borne uniformément chaque requête. Le temps total vérifie donc

$$
\boxed{C_{\mathrm{arbre}}(w,I)=O(|w|+|I|)}.
$$

## Bilan

Les produits de transformations reconnaissent les mots d'un langage régulier. Les arbres construits en partie III ont hauteur au plus $3k$. En partie IV, la borne $5|\Sigma|^2$ convient à tous les mots d'image non nulle. Pour la recherche infixe, l'idempotence permet de représenter tous les enfants intermédiaires par un seul produit déjà connu. À langage fixé, un prétraitement linéaire suffit alors pour répondre en temps constant par intervalle.
