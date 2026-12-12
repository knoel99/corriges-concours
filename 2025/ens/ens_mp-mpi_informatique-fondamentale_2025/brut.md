# ENS MP-MPI — Informatique fondamentale 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique fondamentale (épreuve n° 10, ULSR) du concours ENS 2025, filière MP-MPI (vendredi 18 avril 2025, 14 h–18 h, durée 4 h, calculatrices interdites). Sujet de 12 pages, **34 questions** en cinq parties : les parties I et II sont à traiter en premier ; les parties III, IV et V sont indépendantes.

- **Partie I — Semi-groupes (Q1–Q7)** : unicité de l'élément neutre, idempotents, semi-groupe de transition $T(X)$ (composition dans l'ordre inversé), morphismes de semi-groupes ; exemple fil rouge $\Psi_a : \{a,b\}^* \to (\mathbb{B},\oplus)$ (parité du nombre de $a$) ; lien automates finis–semi-groupes finis : $L = \psi^{-1}(F')$, qui illustre le lemme 1 (caractérisation des langages réguliers).
- **Partie II — Forêts de factorisation (Q8–Q10)** : définition des arbres de factorisation d'un mot pour un morphisme $\varphi : \Sigma^+ \to S$ (règle de l'idempotence pour les nœuds à au moins 3 enfants), exemples sur $\Psi_a$, énoncé du théorème 1 (hauteur $\le 3|S|$, construction en temps linéaire).
- **Partie III — Cas des groupes (Q11–Q18)** : preuve du théorème 1 pour $S = \mathbb{Z}/k\mathbb{Z}$ : récurrence sur $p = |P(w)|$ (valeurs des préfixes stricts), construction d'arbres de hauteur $\le 3p$, d'où hauteur $\le 3|S|$.
- **Partie IV — Semi-groupe de Brandt (Q19–Q25)** : idempotents de $B_n$, cas $\varphi(a) = M_{1,2}$, $\varphi(b) = M_{2,1}$ (image $M_{1,1}$ ssi $w \in (ab)^+$), décomposition selon les facteurs $ab$, et hauteur constante $C = 3n$ pour les mots d'image non nulle.
- **Partie V — Recherche infixe (Q26–Q34)** : problème RECHERCHE-INFIXE$L$ (tester si des facteurs $w[i..j]$ appartiennent à un langage régulier $L$) ; solution naïve en $O(|Q|\,|w|^2 + n)$ par programmation dynamique sur un AFD, puis solution en $O(|w| + |I|)$ par forêts de factorisation et descente dans l'arbre (`CalculePhi`).

Notions mobilisées : semi-groupes et morphismes, automates finis déterministes, langages réguliers, arbres étiquetés et récurrence structurelle, arithmétique modulaire, matrices élémentaires, complexité algorithmique. **Limite de la source** : les figures du sujet (arbres des exemples 6, 7 et 12, algorithme de la figure 1) sont extraites en images ; les arbres sont redessinés en blocs texte et l'algorithme est retranscrit. Deux coquilles apparentes du texte source sont traitées et signalées : Q26 « calcule $w$ » (lire « calcule $T_w$ ») et, figure 1, la condition de la ligne 15 (lire $r = \ell+1$) et la ligne 18 (produit sur tous les enfants intermédiaires).

## Partie I — Semi-groupes

### Q1
#### Solution
Soient $e$ et $e'$ deux éléments neutres de $S$. Comme $e'$ est neutre :

$$e \cdot e' = e$$

et comme $e$ est neutre :

$$e \cdot e' = e'$$

Donc $e = e'$. **L'élément neutre, s'il existe, est unique.**

### Q2
#### Solution
Pour tout $h \in T(X)$ : $\mathrm{id} \# h = h \circ \mathrm{id} = h$ et $h \# \mathrm{id} = \mathrm{id} \circ h = h$, donc **id est neutre** de $T(X)$.

$g$ est constante égale à $a$, donc pour tout $x \in X$, $g(g(x)) = g(x)$, d'où $g \# g = g \circ g = g$ : **g est idempotent**.

$g$ n'est pas neutre : $g \# f = f \circ g$, et $(f \circ g)(b) = f(g(b)) = f(a) = b$ alors que $f(b) = a$, donc $f \circ g \neq f$ : **g n'est pas neutre**.

### Q3
#### Solution
$B = \{\mathrm{id}, f\}$ est stable pour $\#$ : $\mathrm{id}\#h = h\#\mathrm{id} = h$ et $f\#f = f \circ f = \mathrm{id}$ car $f$ est une involution ($f(f(a)) = a$, $f(f(b)) = b$). Table de multiplication :

| $\#$ | id | f |
|---|---|---|
| **id** | id | f |
| **f** | f | id |

La loi $\#$ est associative (restriction de la loi associative de $T(X)$) et $\mathrm{id} \in B$ en est le neutre : **$(B, \#)$ est un semi-groupe**, dont la table est celle du OU exclusif $\oplus$ en identifiant $\mathrm{id} \leftrightarrow 0$ et $f \leftrightarrow 1$.

### Q4
#### Solution
Montrons par récurrence sur $|w|$ que $\Psi_a(w) \equiv N_a(w) \pmod 2$, où $N_a(w)$ est le nombre de lettres $a$ de $w$. Initialisation : $\Psi_a(\varepsilon) = 0 = N_a(\varepsilon) \bmod 2$. Hérédité, pour $w = w'\sigma$ :
- si $\sigma = a$ : $\Psi_a(w) = \Psi_a(w') \oplus 1 \equiv N_a(w') + 1 \pmod 2$ ;
- si $\sigma = b$ : $\Psi_a(w) = \Psi_a(w') \equiv N_a(w') \pmod 2$.

Ainsi :

$$\boxed{\Psi_a(w) = 0 \iff w \text{ contient un nombre pair de } a}$$

### Q5
#### Solution
Pour $u, v \in \Sigma^*$ et $q \in Q$, l'identité (1) donne :

$$\psi(uv)(q) = \delta^*(q, uv) = \delta^*(\delta^*(q, u), v)$$

Or $\delta^*(q,u) = \psi(u)(q)$, donc $\delta^*(\delta^*(q,u), v) = \psi(v)(\psi(u)(q))$, et comme $f \# g = g \circ f$ :

$$\psi(uv)(q) = \psi(v)(\psi(u)(q)) = (\psi(u) \# \psi(v))(q)$$

Donc $\psi(uv) = \psi(u) \# \psi(v)$ : **ψ est un morphisme de semi-groupes de $\Sigma^*$ dans $T(A)$** (et $\psi(\varepsilon) = \mathrm{id}_Q$, neutre de $T(Q)$).

### Q6
#### Solution
Si $\psi(w) \in F'$, alors par définition de $F'$, $\psi(w)(q_0) \in F$, c'est-à-dire $\delta^*(q_0, w) \in F$, donc $w \in L$. Ainsi :

$$\boxed{\psi^{-1}(F') \subseteq L}$$

### Q7
#### Solution
Si $w \in L$, alors $\delta^*(q_0, w) \in F$. Or $\psi(w)(q_0) = \delta^*(q_0, w)$, donc $\psi(w)(q_0) \in F$, c'est-à-dire $\psi(w) \in F'$. Ainsi :

$$\boxed{L \subseteq \psi^{-1}(F')}$$

(Avec Q6, on a $L = \psi^{-1}(F')$, ce qui est le sens du lemme 1.)

## Partie II — Forêts de factorisation

### Q8
#### Solution
Un autre arbre de factorisation de $w = bbaa$ que celui de l'exemple 6 (qui appliquait la règle de l'idempotence à la racine avec les trois enfants $b, b, aa$) : on découpe en binaire :

```text
          bbaa/0
         /      \
      bb/0      aa/0
      /   \     /   \
   b/0    b/0  a/1   a/1
```

Vérification : la racine et chaque nœud interne ont exactement 2 enfants (règle 2, qui n'exige aucune condition d'idempotence) ; les étiquettes sont les concaténations ; $\Psi_a(bbaa) = 0$, $\Psi_a(bb) = \Psi_a(aa) = 0$, $\Psi_a(b) = 0$, $\Psi_a(a) = 1$. C'est bien un arbre de factorisation de $bbaa$, distinct de celui de l'exemple 6.

### Q9
#### Solution
Comme $\Psi_a(a) = 1$ n'est pas idempotent ($1 \oplus 1 = 0 \neq 1$), la règle de l'idempotence est interdite ; on découpe $aaa = aa \cdot a$ en binaire :

```text
        aaa/1
        /   \
     aa/0    a/1
     /   \
  a/1     a/1
```

($\Psi_a(aaa) = 1 \oplus 1 \oplus 1 = 1$.) C'est un arbre de factorisation de $aaa$, de hauteur 2.

### Q10
#### Solution
On regroupe les six lettres en trois blocs $aa$ ; comme $\Psi_a(aa) = 0$ est idempotent et qu'il y a $3 \ge 3$ blocs, la règle de l'idempotence s'applique à la racine :

```text
           aaaaaa/0
           /   |   \          <- règle de l'idempotence (double barre)
       aa/0   aa/0   aa/0
       /  \   /  \   /  \
     a/1  a/1 ...  a/1   a/1
```

Chaque bloc $aa/0$ a pour enfants deux feuilles $a/1$ (règle 2). Hauteur 2. ($\Psi_a(aaaaaa) = 0$ car 6 est pair.)

## Partie III — Cas des groupes

### Q11
#### Solution
$w = b^{10}a$ a pour préfixes stricts les mots $w[1..j] = b^j$ pour $1 \le j \le 10$. Aucun ne contient de $a$, donc $\Psi_a(b^j) = 0$ (Q4). Par conséquent :

$$\boxed{P(w) = \{0\}}$$

### Q12
#### Solution
$\varphi$ étant un morphisme dans $(\mathbb{Z}/k\mathbb{Z}, +)$ :

$$\varphi(xy) = \varphi(x) + \varphi(y)$$

d'où, dans $\mathbb{Z}/k\mathbb{Z}$ :

$$\boxed{\varphi(y) = \varphi(xy) - \varphi(x)}$$

### Q13
#### Solution
Si $|P(w)| \le 0$, alors $P(w) = \varnothing$, ce qui impose $|w| = 1$ : en effet, si $|w| \ge 2$, le préfixe $w[1]$ est non vide et strict, donc appartiendrait à $P(w)$. Ainsi $w = \sigma$ est une lettre, et l'arbre réduit à une racine sans enfants étiquetée $\sigma$ (règle 1) est un arbre de factorisation de $w$, de hauteur $0 \le 3 \times 0$. **H(0) est vraie.**

### Q14
#### Solution
Pour $1 \le i \le \ell - 1$, on a $w[1..j_{i+1}] = w[1..j_i] \cdot v_i$, donc par morphisme :

$$\varphi(w[1..j_{i+1}]) = \varphi(w[1..j_i]) + \varphi(v_i)$$

Comme $\varphi(w[1..j_{i+1}]) = \varphi(w[1..j_i]) = t$, on obtient :

$$\boxed{\varphi(v_i) = 0}$$

### Q15
#### Solution
Tout préfixe strict de $x = w[1..j_1]$ est de la forme $w[1..j]$ avec $1 \le j < j_1 \le |w| - 1$, donc est un préfixe strict de $w$ : $P(x) \subseteq P(w)$. De plus $t \notin P(x)$, car $j_1$ est le plus petit indice tel que $\varphi(w[1..j_1]) = t$. Donc $P(x) \subseteq P(w) \setminus \{t\}$, d'où :

$$\boxed{|P(x)| \le |P(w)| - 1 < |P(w)|}$$

### Q16
#### Solution
Fixons $i \in \{1, \dots, \ell-1\}$. Les préfixes stricts de $v_i = w[j_i+1..j_{i+1}]$ sont les $w[j_i+1..j]$ avec $j_i < j < j_{i+1}$. D'après Q12 :

$$\varphi(w[j_i+1..j]) = \varphi(w[1..j]) - \varphi(w[1..j_i]) = \varphi(w[1..j]) - t$$

L'application $z \mapsto z - t$ est une bijection de $\mathbb{Z}/k\mathbb{Z}$, donc $|P(v_i)|$ est égal au nombre de valeurs $\varphi(w[1..j])$ pour $j_i < j < j_{i+1}$. Ces valeurs appartiennent à $P(w)$ et sont toutes différentes de $t$ (car $j_{i+1}$ est le prochain indice de valeur $t$ après $j_i$) ; comme $t \in P(w)$ :

$$\boxed{|P(v_i)| \le |P(w)| - 1 < |P(w)|}$$

### Q17
#### Solution
Soit $w$ avec $|P(w)| \le p$. Si $P(w) = \varnothing$, alors $|P(w)| = 0 \le p-1$ et H($p-1$) conclut (hauteur $\le 3(p-1) \le 3p$). Sinon, choisissons $t \in P(w)$ et écrivons $w = x\,v_1 \cdots v_{\ell-1}\,y$ comme dans l'énoncé. D'après Q14, $\varphi(v_i) = 0$ pour tout $i$, et $0$ est idempotent. D'après Q15, Q16 et le résultat admis pour $y$, on a $|P(x)|, |P(v_i)|, |P(y)| \le p-1$ ; par H($p-1$), chacun de $x, v_1, \dots, v_{\ell-1}, y$ admet un arbre de factorisation de hauteur $\le 3(p-1)$.

Construction de l'arbre de $w$ :
- si $\ell \ge 2$, on forme le nœud $m$ d'étiquette $v_1 \cdots v_{\ell-1}$ : si $\ell - 1 \ge 3$, c'est la règle de l'idempotence appliquée aux $\ell-1$ arbres des $v_i$ (toutes les valeurs $\varphi(v_i) = 0$ sont égales et idempotentes) ; si $\ell - 1 = 2$, on applique la règle 2 ; si $\ell - 1 = 1$, $m$ est l'arbre de $v_1$. Dans tous les cas $h(m) \le 1 + 3(p-1) = 3p - 2$ ;
- nœud $u$ d'étiquette $x \cdot (v_1 \cdots v_{\ell-1})$ (règle 2) : $h(u) \le 1 + \max(3(p-1), 3p-2) = 3p-1$ ;
- racine d'étiquette $w = u \cdot y$ (règle 2) : $h(w) \le 1 + \max(3p-1, 3(p-1)) = 3p$.

Si $\ell = 1$, on a directement $w = xy$ (règle 2) et $h(w) \le 1 + 3(p-1) = 3p - 2 \le 3p$. Dans tous les cas, **H(p) est vraie** : tout $w$ avec $|P(w)| \le p$ admet un arbre de factorisation de hauteur $\le 3p$. (Les seuls nœuds à 3 enfants ou plus sont les nœuds de la règle de l'idempotence, où toutes les valeurs des enfants sont égales à $0$, idempotent.)

### Q18
#### Solution
$P(w) \subseteq \mathbb{Z}/k\mathbb{Z}$, donc $|P(w)| \le k = |S|$. Par Q13 et Q17 (récurrence sur $p$ jusqu'à $k$), tout $w \in \Sigma^+$ admet un arbre de factorisation de hauteur :

$$\boxed{\le 3k = 3|S|}$$

ce qui démontre le théorème 1 dans le cas des groupes.

## Partie IV — Semi-groupe de Brandt

### Q19
#### Solution
- $0_n^2 = 0_n$ : **$0_n$ est idempotent** ;
- $M_{i,i}^2 = M_{i,i}$ par la formule (2) avec $j = k = i$ : **les $M_{i,i}$ sont idempotents** ;
- si $i \neq j$, $M_{i,j}^2 = 0_n$ par (2) avec $j \neq k = i$, et $0_n \neq M_{i,j}$ : **$M_{i,j}$ n'est pas idempotent**.

$$\boxed{x \text{ idempotent} \iff x = 0_n \text{ ou } x \in \{M_{i,i} : 1 \le i \le n\}}$$

### Q20
#### Solution
On a $M_{1,2} M_{2,1} = M_{1,1}$, $M_{2,1} M_{1,2} = M_{2,2}$, et $M_{1,2}^2 = M_{2,1}^2 = 0_n$. Si $w$ contient deux lettres consécutives égales, $\varphi(w)$ contient un facteur $0_n$, donc $\varphi(w) = 0_n$ ($0_n$ est absorbant). Si $w$ alterne, une récurrence immédiate sur $|w|$ donne :
- $w = (ab)^m$, $m \ge 1$ : $\varphi(w) = (M_{1,2}M_{2,1})^m = M_{1,1}^m = M_{1,1}$ ;
- $w = (ba)^m$ : $\varphi(w) = M_{2,2}$ ;
- $w = a(ba)^m$ : $\varphi(w) = M_{1,2} M_{2,2} = M_{1,2}$ ;
- $w = b(ab)^m$ : $\varphi(w) = M_{2,1} M_{1,1} = M_{2,1}$.

Donc :

$$\boxed{\varphi(w) = M_{1,1} \iff w \in (ab)^+}$$

### Q21
#### Solution
Soit $w = (ab)^m$, $m \ge 1$. Si $m = 1$ : arbre `ab` à deux enfants `a`, `b` (règle 2), hauteur 1. Si $m = 2$ : racine `abab` à deux enfants `ab` (règle 2), hauteur 2. Si $m \ge 3$ : racine $w$ à $m \ge 3$ enfants, chacun étant l'arbre de hauteur 1 du bloc `ab` ; comme $\varphi(ab) = M_{1,1}$ est idempotent (Q19), la règle de l'idempotence s'applique, et la hauteur vaut $1 + 1 = 2$. Dans tous les cas :

$$\boxed{\text{tout mot de } (ab)^+ \text{ admet un arbre de factorisation de hauteur } \le 2}$$

### Q22
#### Solution
Si $A = 0_n$ ou $B = 0_n$, on pose $M_{A,B} = 0_n$ : alors $AB = 0_n$ et $AxB = 0_n$. Sinon, $A = M_{i,j}$ et $B = M_{k,\ell}$ ; on pose :

$$M_{A,B} = M_{i,\ell}$$

(ligne de $A$, colonne de $B$ : ne dépend bien que de $A$ et $B$). Par la formule (2), $AB = M_{i,\ell}$ si $j = k$, et $AB = 0_n$ sinon ; dans les deux cas $AB \in \{0_n, M_{A,B}\}$. Pour $x \in B_n$ : si $x = 0_n$, $AxB = 0_n$ ; si $x = M_{p,q}$, alors $AxB = M_{i,j} M_{p,q} M_{k,\ell}$, qui vaut $M_{i,\ell}$ si $j = p$ et $q = k$, et $0_n$ sinon. Donc $AxB \in \{0_n, M_{i,\ell}\} = \{0_n, M_{A,B}\}$.

Si de plus $BA \neq 0_n$ : avec $B = M_{k,\ell}$ et $A = M_{i,j}$, on a $BA \neq 0_n$ si et seulement si $\ell = i$, donc $M_{A,B} = M_{i,\ell} = M_{i,i}$, qui est idempotent d'après Q19. **Ainsi, si $BA \neq 0_n$, $M_{A,B}$ est idempotent.**

### Q23
#### Solution
On récrit $w = a \cdot (b u_1 a) \cdot (b u_2 a) \cdots (b u_k a) \cdot (b u_{k+1})$, donc :

$$\varphi(w) = \varphi(a)\,\varphi(b u_1 a) \cdots \varphi(b u_k a)\,\varphi(b u_{k+1})$$

Dans $B_n$, un produit de matrices est nul dès qu'un facteur est nul ; comme $\varphi(w) \neq 0_n$, chaque $\varphi(b u_i a) \neq 0_n$. Appliquons Q22 avec $A := \varphi(b)$, $B := \varphi(a)$ et $x = \varphi(u_i)$ :

$$\varphi(b u_i a) = \varphi(b)\,\varphi(u_i)\,\varphi(a) \in \{0_n,\ M_{\varphi(b),\varphi(a)}\}$$

puisque $\varphi(b u_i a) \neq 0_n$, on a $\varphi(b u_i a) = M_{\varphi(b),\varphi(a)}$, **indépendant de $u_i$**. De plus $\varphi(ab) = \varphi(a)\varphi(b) \neq 0_n$ (sinon $\varphi(w) = 0_n$), ce qui est exactement la condition $BA \neq 0_n$ de Q22 (avec les rôles ci-dessus) ; donc $M_{\varphi(b),\varphi(a)}$ est **idempotent**. Conclusion :

$$\boxed{\varphi(b u_i a) = M_{\varphi(b),\varphi(a)} \text{ est idempotent et ne dépend pas de } u_i}$$

### Q24
#### Solution
Notons $e = \varphi(b u_i a)$ (idempotent, indépendant de $i$, d'après Q23). Construction, pour $k > 0$ et $u_1, \dots, u_{k+1}$ non vides :

- $Q_i$ : nœud d'étiquette $b u_i$, enfants « feuille $b$ » et $A_i$ (règle 2) ; $h(Q_i) = 1 + h_i$ ;
- $P_i$ : nœud d'étiquette $b u_i a$, enfants $Q_i$ et « feuille $a$ » (règle 2) ; $h(P_i) = 2 + h_i$ et $\varphi(P_i) = e$ ;
- $M$ : nœud d'étiquette $(b u_1 a) \cdots (b u_k a)$ — si $k \ge 3$, règle de l'idempotence sur les $k$ enfants $P_i$ (toutes les valeurs $\varphi(P_i) = e$ sont égales et idempotentes), donc $h(M) = 1 + \max h(P_i) = 3 + \max h_i$ ; si $k = 2$, règle 2, même hauteur ; si $k = 1$, $M = P_1$ et $h(M) = 2 + h_1 \le 3 + \max h_i$ ;
- $S$ : nœud d'étiquette $b u_{k+1}$, enfants « feuille $b$ » et $A_{k+1}$ (règle 2) ; $h(S) = 1 + h_{k+1}$ ;
- $R$ : nœud d'étiquette $M \cdot (b u_{k+1})$ (règle 2) ; $h(R) \le 1 + \max(3 + \max h_i,\ 1 + h_{k+1}) = 4 + \max h_i$ ;
- racine d'étiquette $a \cdot R$, c'est-à-dire $a\,(b u_1 a) \cdots (b u_k a)\, b u_{k+1} = w$ (règle 2) ; hauteur $\le 1 + h(R) \le 5 + \max(h_1, \dots, h_{k+1})$.

```text
              w
             / \
            a   R
               / \
              M   S = b u_{k+1}
             /|\   / \
          P1 P2 Pk b   A_{k+1}     (k >= 3 : règle de l'idempotence sur les P_i)
          / \
         Q_i  a
         / \
        b   A_i
```

Validité : le seul nœud à au moins 3 enfants est $M$ (quand $k \ge 3$), dont tous les enfants ont la même valeur idempotente $e$ ; tous les autres nœuds internes ont exactement 2 enfants (règle 2). C'est bien un arbre de factorisation de $w$, de hauteur :

$$\boxed{\le 5 + \max(h_1, \dots, h_{k+1})}$$

### Q25
#### Solution
Soit $w$ avec $\varphi(w) \neq 0_n$. Tout préfixe $w[1..j]$ a une image non nulle (sinon $\varphi(w) = \varphi(w[1..j])\,\varphi(w[j+1..|w|]) = 0_n$), et si $\varphi(w[1]) = M_{r,s}$, alors $\varphi(w[1..j]) = M_{r,s}\,\varphi(w[2..j]) \neq 0_n$ est nécessairement de la forme $M_{r,c_j}$. Donc :

$$P(w) \subseteq \{M_{r,c} : 1 \le c \le n\}$$

donc :

$$|P(w)| \le n$$

On reprend alors la récurrence de la partie III. Posons H'(p) : « tout $w$ avec $\varphi(w) \neq 0_n$ et $|P(w)| \le p$ admet un arbre de factorisation de hauteur $\le 3p$ ». H'(0) : $|w| = 1$, arbre réduit à une racine, hauteur 0. Hérédité : soit $t = M_{r,c} \in P(w)$ et $j_1 < \cdots < j_\ell$ les indices des préfixes de valeur $t$ ; écrivons $w = x v_1 \cdots v_{\ell-1} y$. Alors :

$$M_{r,c} = \varphi(w[1..j_{i+1}]) = \varphi(w[1..j_i])\,\varphi(v_i) = M_{r,c}\,\varphi(v_i)$$

Comme $\varphi(v_i) \neq 0_n$ (sinon le produit serait nul), écrivons $\varphi(v_i) = M_{p,q}$ avec $c = p$ ; alors $M_{r,c} M_{p,q} = M_{r,q} = M_{r,c}$ donne $q = c$, donc :

$$\varphi(v_i) = M_{c,c} \quad \text{pour tout } i$$

valeur constante et idempotente (Q19). De plus $|P(x)| < |P(w)|$ ($t \notin P(x)$ car $j_1$ est le premier indice de valeur $t$) ; $|P(v_i)| < |P(w)|$ (les préfixes stricts de $v_i$ ont pour images des $M_{c,c'}$ avec $\varphi(w[1..j]) = M_{r,c'}$, $c' \neq c$, en bijection avec des éléments de $P(w) \setminus \{t\}$) ; et de même $|P(y)| < |P(w)|$. Par H'($p-1$), $x, v_i, y$ admettent des arbres de hauteur $\le 3(p-1)$, et la construction de Q17 (nœud d'idempotence sur les $v_i$, puis deux nœuds binaires pour raccrocher $x$ et $y$) fournit un arbre de $w$ de hauteur $\le 3p$. H'(p) est vraie.

Conclusion : tout $w$ avec $\varphi(w) \neq 0_n$ vérifie $|P(w)| \le n$, donc admet un arbre de factorisation de hauteur :

$$\boxed{\le 3n =: C}$$

$C = 3n$ est une constante, qui ne dépend que des données fixées de la partie (le semi-groupe $B_n$ et $\varphi$), et en particulier pas de $w$. C'est le théorème 1 dans le cas du semi-groupe de Brandt.

## Partie V — Recherche infixe

### Q26
#### Solution
(L'énoncé écrit « calcule $w$ » ; il s'agit de la table $T_w$.) Algorithme par programmation dynamique, par longueur de facteur croissante :

```python
def calcule_T(w, Q, delta):
    n = len(w)
    T = {}                                   # T[q, i, j] = delta*(q, w[i..j])
    for i in range(1, n + 1):
        for q in Q:
            T[q, i, i] = delta(q, w[i])
    for l in range(2, n + 1):                # l = longueur du facteur
        for i in range(1, n - l + 2):
            j = i + l - 1
            for q in Q:
                T[q, i, j] = delta(T[q, i, j - 1], w[j])
    return T
```

**Correction** : par récurrence sur $\ell = j - i + 1$, on a $T[q,i,j] = \delta^*(q, w[i..j])$, car $\delta^*(q, w[i..j]) = \delta(\delta^*(q, w[i..j-1]), w[j])$ par définition de $\delta^*$. **Complexité** : $\sum_{\ell=1}^{n} (n-\ell+1)\,|Q| = |Q|\, n(n+1)/2$ calculs de $\delta$ en temps constant, donc :

$$\boxed{T_w \text{ se calcule en temps } O(|Q| \cdot |w|^2)}$$

### Q27
#### Solution
```python
def recherche_infixe_naive(w, I, Q, q0, delta, F):
    T = calcule_T(w, Q, delta)               # O(|Q| |w|^2)
    b = []
    for (i, j) in I:                         # n = |I| requêtes
        b.append(OUI if T[q0, i, j] in F else NON)
    return b
```

**Correction** : $T[q_0, i, j] = \delta^*(q_0, w[i..j])$, et $w[i..j] \in L$ si et seulement si $\delta^*(q_0, w[i..j]) \in F$ (l'AFD $A$ reconnaît $L$). Chaque requête coûte $O(1)$. **Complexité** :

$$\boxed{O(|Q| \cdot |w|^2 + n)}$$

### Q28
#### Solution
D'après l'arbre de l'exemple 12 ($w = aba$, racine `aba/0`, enfants $e = $ `ab/1` et $f = $ `a/1`, enfants de $e$ : $g = $ `a/1` et $h = $ `b/0`) : $\mathrm{Val}(e) = 1$, $\mathrm{Val}(f) = 1$, $\mathrm{Indices}(g) = (1,1)$, $\mathrm{Indices}(h) = (2,2)$, $\mathrm{EnfantIndice}(e, 1) = 1$, $\mathrm{EnfantIndice}(e, 2) = 2$.

### Q29
#### Solution
Soit $n$ une feuille de $T_w$. Une feuille correspond à une lettre : $\mathrm{Indices}(n) = (I, J)$ avec $I = J$. Pour tout $(i, j)$ tel que $I \le i \le j \le J$, on a donc $i = j = I = J$. L'algorithme atteint alors la ligne 3 ($i = I$ et $j = J$) et renvoie $\mathrm{Val}(n) = \varphi(w[I..J]) = \varphi(w[i..j])$. Ainsi :

$$\boxed{H_{R_w}(n) \text{ est vraie pour toute feuille } n}$$

### Q30
#### Solution
Atteindre la ligne 13 signifie que les lignes 3 et 7 n'ont pas renvoyé : $(i,j) \neq (I,J)$ et $\ell \neq r$. Le nœud $f = \mathrm{Enfant}(n, \ell)$ est l'enfant dont l'intervalle contient $i$ : $\mathrm{Indices}(f) = (I_f, p)$ avec $I_f \le i \le p$ et $p \le J$. Par hypothèse de récurrence $H_{R_w}(f)$ (f est un enfant de n, donc de hauteur strictement inférieure), appliquée aux indices $(i, p)$ avec $I_f \le i \le p \le p$ :

$$\mathrm{CalculePhi}(f, i, p) = \varphi(w[i..p])$$

Donc à la ligne 13 :

$$\boxed{v_f = \varphi(w[i..p])}$$

### Q31
#### Solution
Atteindre la ligne 18 signifie que les conditions des lignes 3, 7 et 15 ne sont pas satisfaites, c'est-à-dire $(i,j) \neq (I,J)$, $\ell \neq r$ et $r \neq \ell + 1$ (la condition de la ligne 15, imprimée « $\ell = r$ », se lit « $r = \ell+1$ » d'après son commentaire) ; donc $r \ge \ell + 2$. Les enfants de $n$ partitionnent $[I, J]$ en intervalles contigus ; notons $p = J_\ell$ (extrémité droite de l'enfant $\ell$) et $q = I_r$ (extrémité gauche de l'enfant $r$). Alors $w[p+1..q-1]$ est la concaténation des étiquettes des enfants $\ell+1, \dots, r-1$, et :

$$w[i..j] = w[i..p] \cdot w[p+1..q-1] \cdot w[q..j]$$

Par définition du morphisme $\varphi$ :

$$\varphi(w[i..j]) = \varphi(w[i..p]) \cdot \varphi(w[p+1..q-1]) \cdot \varphi(w[q..j])$$

c'est-à-dire, avec $v_f = \varphi(w[i..p])$ (Q30), $v_g = \varphi(w[q..j])$ (admis), et $\varphi(w[p+1..q-1])$ produit des $\mathrm{Val}(\mathrm{Enfant}(n, s))$ pour $s = \ell+1, \dots, r-1$ :

$$\varphi(w[i..j]) = v_f \cdot \prod_{s=\ell+1}^{r-1} \mathrm{Val}(\mathrm{Enfant}(n, s)) \cdot v_g$$

La ligne 18 renvoie exactement cette valeur (telle qu'imprimée, avec le seul facteur $\mathrm{Val}(\mathrm{Enfant}(n, \ell+1))$, c'est le produit complet lorsque $r = \ell+2$ ; en général le produit porte sur tous les enfants intermédiaires, comme l'indique le commentaire « enfants des indices $\ell$ à $r$ »). Donc :

$$\boxed{\text{à la ligne 18, l'algorithme renvoie } \varphi(w[i..j])}$$

### Q32
#### Solution
Soit $C(h)$ le temps maximal d'un appel $\mathrm{CalculePhi}(n, i, j)$ où $n$ est de hauteur $\le h$. Un appel effectue un travail $O(1)$ (appels à `Indices`, `EnfantIndice`, `Enfant`, `Val`, tous en temps constant) plus des appels récursifs : soit un seul (ligne 8), soit deux (lignes 13–14), toujours sur des enfants de hauteur $\le h-1$. Donc :

$$C(h) \le 2\,C(h-1) + O(1)$$

avec $C(0) = O(1)$, d'où $C(h) = O(2^h)$. Pour la racine de $T_w$, de hauteur $h$ :

$$\boxed{\mathrm{CalculePhi}(\mathrm{Racine}(w), i, j) \text{ s'exécute en temps } O(2^h)}$$

### Q33
#### Solution
D'après le théorème 1, $T_w$ est de hauteur $h \le 3|S|$. D'après Q32, chaque appel $\mathrm{CalculePhi}(\mathrm{Racine}(w), i, j)$ coûte alors $O(2^{3|S|})$, qui est une constante $A$ ne dépendant que de $S$, donc que de $L$ (car $S$, $F$ et $\varphi$ sont fixés par $L$ via le lemme 1). Ainsi, $T_w$ étant donné :

$$\boxed{\varphi(w[i..j]) \text{ se calcule en temps } \le A \text{ pour tous } i, j}$$

### Q34
#### Solution
```python
def recherche_infixe(w, I):          # L fixé : (S, ., F, phi) donnés par le lemme 1
    T = Racine(w)                    # arbre de factorisation de w, en O(|w|)
    b = []
    for (i, j) in I:
        b.append(OUI if CalculePhi(T, i, j) in F else NON)   # O(A) d'après Q33
    return b
```

**Correction** : par $H_{R_w}$ à la racine, $\mathrm{CalculePhi}(T, i, j) = \varphi(w[i..j])$, et $w[i..j] \in L$ si et seulement si $\varphi(w[i..j]) \in F$, puisque $\varphi^{-1}(F) = L$. **Complexité** : $O(|w|)$ pour `Racine(w)`, puis $|I|$ requêtes à $O(A)$ chacune, avec $A$ constante (dépendant seulement de $L$) :

$$\boxed{\text{RECHERCHE-INFIXE}_L \text{ se résout en temps } O(|w| + |I|)}$$

## Bilan

- **Partie I (semi-groupes)** : l'élément neutre, s'il existe, est unique (Q1) ; dans $T(X)$, la loi $\#$ compose dans l'ordre inversé de $\circ$, ce qui est décisif en Q5 ; $\psi : w \mapsto (q \mapsto \delta^*(q,w))$ est un morphisme $\Sigma^* \to T(Q)$ grâce à l'identité (1), et $L = \psi^{-1}(F')$ (Q6–Q7), prototype du lemme 1.
- **Partie II (forêts de factorisation)** : un nœud à 2 enfants n'exige aucune condition (règle 2), un nœud à au moins 3 enfants exige que toutes les valeurs $\varphi$ des enfants soient égales et idempotentes (règle 3) ; sur $\Psi_a$, la valeur $0$ est idempotente, la valeur $1$ ne l'est pas (Q8–Q10) ; théorème 1 : hauteur $\le 3|S|$, calcul en temps $O(|w|)$.
- **Partie III (groupes)** : lemmes clés Q12 ($\varphi(y) = \varphi(xy) - \varphi(x)$), Q14 ($\varphi(v_i) = 0$), Q15–Q16 (décroissance stricte de $|P|$) ; la récurrence H($p$) de Q17 donne hauteur $\le 3p$, d'où $\le 3|S|$ en Q18. La construction d'arbre (nœud d'idempotence sur les blocs intermédiaires, puis deux nœuds binaires) est à retenir.
- **Partie IV (Brandt)** : idempotents de $B_n$ = $0_n$ et les $M_{i,i}$ (Q19) ; $M_{A,B} = M_{i,\ell}$ pour $A = M_{i,j}$, $B = M_{k,\ell}$, idempotent si $BA \neq 0_n$ (Q22) ; $\varphi(w) = M_{1,1} \iff w \in (ab)^+$ (Q20), hauteur $\le 2$ (Q21) ; $\varphi(b u_i a)$ idempotent constant (Q23) ; arbre de hauteur $\le 5 + \max h_i$ (Q24) ; constante $C = 3n$ par le pigeonhole sur les valeurs de préfixes (Q25).
- **Partie V (recherche infixe)** : table $T_w[q,i,j] = \delta^*(q, w[i..j])$ en $O(|Q||w|^2)$ par DP (Q26), solution naïve en $O(|Q||w|^2 + n)$ (Q27) ; avec les forêts de factorisation, `CalculePhi` descend dans l'arbre, est correct ($H_{R_w}$, Q29–Q31) et coûte $O(2^h)$ (Q32), donc $O(1)$ par requête puisque $h \le 3|S|$ (Q33), d'où RECHERCHE-INFIXE en $O(|w| + |I|)$ (Q34).
- **Limites de la source** : figures extraites en images (arbres des exemples 6, 7, 12 ; figure 1) — arbres redessinés en blocs texte, algorithme retranscrit ; coquilles du texte source signalées (Q26 « calcule $w$ » lu « calcule $T_w$ » ; figure 1, ligne 15 lue « $r = \ell+1$ » et ligne 18 lue comme le produit sur tous les enfants intermédiaires). Voir la revue pour le détail.
