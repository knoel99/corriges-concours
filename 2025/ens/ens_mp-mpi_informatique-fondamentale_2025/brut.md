# ENS MP-MPI — Informatique fondamentale 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3c6dc7e6d6e5b2ca4b4b4d9bd9e9ff2812486bde#diff-e67d34e8205c06eb3a3f7dd27cd6d286da728d0cdd1d3cd9443431c3ff7e6910) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1bc4d74824de45a73a1c1e8e9b563cd95b4aa504#diff-e67d34e8205c06eb3a3f7dd27cd6d286da728d0cdd1d3cd9443431c3ff7e6910) |

## Présentation du sujet

Épreuve d'informatique fondamentale (épreuve n° 10, ULSR) du concours ENS 2025, filière MP-MPI (vendredi 18 avril 2025, 14 h–18 h, durée 4 h, calculatrices interdites). Sujet de 12 pages, **34 questions** en cinq parties : les parties I et II sont à traiter en premier ; les parties III, IV et V sont indépendantes.

- **Partie I — Semi-groupes (Q1–Q7)** : unicité de l'élément neutre, idempotents, semi-groupe de transition $T(X)$ (composition dans l'ordre inversé), morphismes de semi-groupes ; exemple fil rouge $\Psi_a : \{a,b\}^* \to (\mathbb{B},\oplus)$ (parité du nombre de $a$) ; lien automates finis–semi-groupes finis : $L = \psi^{-1}(F')$, qui illustre le lemme 1 (caractérisation des langages réguliers).
- **Partie II — Forêts de factorisation (Q8–Q10)** : définition des arbres de factorisation d'un mot pour un morphisme $\varphi : \Sigma^+ \to S$ (règle de l'idempotence pour les nœuds à au moins 3 enfants), exemples sur $\Psi_a$, énoncé du théorème 1 (hauteur $\le 3|S|$, construction en temps linéaire).
- **Partie III — Cas des groupes (Q11–Q18)** : preuve de la borne de hauteur du théorème 1 pour $S = \mathbb{Z}/k\mathbb{Z}$ : récurrence sur $p = |P(w)|$ (valeurs des préfixes stricts), construction d'arbres de hauteur $\le 3p$, d'où hauteur $\le 3|S|$.
- **Partie IV — Semi-groupe de Brandt (Q19–Q25)** : idempotents de $\mathcal{B}_n$, cas $\varphi(a) = M_{1,2}$, $\varphi(b) = M_{2,1}$ (reconnaissance de $(ab)^+$), décomposition selon les facteurs $ab$, et borne de hauteur $C = 3|\Sigma|$ pour les mots d'image non nulle.
- **Partie V — Recherche infixe (Q26–Q34)** : problème $\text{RECHERCHE-INFIXE}_L$ (tester si des facteurs $w[i..j]$ appartiennent à un langage régulier $L$) ; solution naïve en $O(|Q|\,|w|^2 + n)$ par programmation dynamique sur un AFD, puis solution en $O(|w| + |I|)$ par forêts de factorisation et descente dans l'arbre (`CalculePhi`).

Notions mobilisées : semi-groupes et morphismes, automates finis déterministes, langages réguliers, arbres étiquetés et récurrence structurelle, arithmétique modulaire, matrices élémentaires, complexité algorithmique.

**Lecture du sujet.** La loi de $T(X)$, que le sujet imprime comme un point-virgule gras, est notée ici $\#$ : $f\#g=g\circ f$ (composition dans l'ordre de lecture). En Q26, le tableau $T_w$ est l'objet à calculer. En Q31, le test de la ligne 15 de la figure 1 est rectifié conformément au commentaire. La ligne 18 est conservée.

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
Pour tout $s \in T(X)$ : $\mathrm{id} \# s = s \circ \mathrm{id} = s$ et $s \# \mathrm{id} = \mathrm{id} \circ s = s$, donc **id est neutre** de $T(X)$.

$g$ est constante égale à $a$, donc pour tout $x \in X$, $g(g(x)) = g(x)$, d'où $g \# g = g \circ g = g$ : **g est idempotent**.

$g$ n'est pas neutre : $g \# f = f \circ g$, et $(f \circ g)(b) = f(g(b)) = f(a) = b$ alors que $f(b) = a$, donc $f \circ g \neq f$ : **g n'est pas neutre**.

### Q3
#### Solution
$\mathbb{B} = \{\mathrm{id}, f\}$ est stable pour $\#$.

Pour tout $s\in \mathbb{B}$, $\mathrm{id}\#s = s\#\mathrm{id} = s$ et $f\#f = f \circ f = \mathrm{id}$ car $f$ est une involution ($f(f(a)) = a$, $f(f(b)) = b$). Table de multiplication :

$$
\begin{array}{c|cc}
\# & \mathrm{id} & f\\ \hline
\mathrm{id} & \mathrm{id} & f\\
f & f & \mathrm{id}
\end{array}
$$

La loi $\#$ est associative (restriction de la loi associative de $T(X)$) et $\mathrm{id} \in \mathbb{B}$ en est le neutre : **$(\mathbb{B}, \#)$ est un semi-groupe**.

Sa table est celle du OU exclusif $\oplus$ en identifiant $\mathrm{id} \leftrightarrow 0$ et $f \leftrightarrow 1$.

### Q4
#### Solution
Montrons par récurrence sur $|w|$ que $\Psi_a(w) \equiv N_a(w) \pmod 2$, où $N_a(w)$ est le nombre de lettres $a$ de $w$.

Initialisation : $\Psi_a(\varepsilon) = 0 = N_a(\varepsilon) \bmod 2$. Hérédité, pour $w = w'\sigma$ :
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

Donc $\psi(uv) = \psi(u) \# \psi(v)$ : **$\psi$ est un morphisme de semi-groupes de $\Sigma^*$ dans $T(A)$** (et $\psi(\varepsilon) = \mathrm{id}_Q$, neutre de $T(Q)$).

### Q6
#### Solution
Si $\psi(w) \in F'$, alors par définition de $F'$, $\psi(w)(q_0) \in F$, c'est-à-dire $\delta^*(q_0, w) \in F$, donc $w \in L$. Ainsi :

$$\boxed{\psi^{-1}(F') \subseteq L}$$

### Q7
#### Solution
Si $w \in L$, alors $\delta^*(q_0, w) \in F$. Or $\psi(w)(q_0) = \delta^*(q_0, w)$, donc $\psi(w)(q_0) \in F$, c'est-à-dire $\psi(w) \in F'$. Ainsi :

$$\boxed{L \subseteq \psi^{-1}(F')}$$

(Avec Q6, on a $L = \psi^{-1}(F')$, ce qui établit un sens du lemme 1 puisque $T(Q)$ est fini.)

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
                |
      =====================
      |         |         |
    aa/0      aa/0      aa/0
    /  \      /  \      /  \
  a/1  a/1  a/1  a/1  a/1  a/1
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
Si $|P(w)| \le 0$, alors $P(w) = \varnothing$, ce qui impose $|w| = 1$.

En effet, si $|w| \ge 2$, le préfixe $w[1]$ est non vide et strict, donc son image $\varphi(w[1])$ appartiendrait à $P(w)$.

Ainsi $w = \sigma$ est une lettre, et l'arbre réduit à une racine sans enfants étiquetée $\sigma$ (règle 1) est un arbre de factorisation de $w$, de hauteur $0 \le 3 \times 0$. **H(0) est vraie.**

### Q14
#### Solution
Pour $1 \le i \le \ell - 1$, on a $w[1..j_{i+1}] = w[1..j_i] \cdot v_i$, donc par morphisme :

$$\varphi(w[1..j_{i+1}]) = \varphi(w[1..j_i]) + \varphi(v_i)$$

Comme $\varphi(w[1..j_{i+1}]) = \varphi(w[1..j_i]) = t$, on obtient :

$$\boxed{\varphi(v_i) = 0}$$

### Q15
#### Solution
Tout préfixe strict de $x = w[1..j_1]$ est de la forme $w[1..j]$ avec $1 \le j < j_1 \le |w| - 1$, donc est un préfixe strict de $w$ : $P(x) \subseteq P(w)$.

De plus $t \notin P(x)$, car $j_1$ est le plus petit indice tel que $\varphi(w[1..j_1]) = t$. Donc $P(x) \subseteq P(w) \setminus \{t\}$, d'où :

$$\boxed{|P(x)| \le |P(w)| - 1 < |P(w)|}$$

### Q16
#### Solution
Fixons $i \in \{1, \dots, \ell-1\}$. Les préfixes stricts de $v_i = w[j_i+1..j_{i+1}]$ sont les $w[j_i+1..j]$ avec $j_i < j < j_{i+1}$. D'après Q12 :

$$\varphi(w[j_i+1..j]) = \varphi(w[1..j]) - \varphi(w[1..j_i]) = \varphi(w[1..j]) - t$$

L'application $z \mapsto z - t$ est une bijection de $\mathbb{Z}/k\mathbb{Z}$, donc $|P(v_i)|$ est égal au nombre de valeurs $\varphi(w[1..j])$ pour $j_i < j < j_{i+1}$.

Ces valeurs appartiennent à $P(w)$ et sont toutes différentes de $t$ (car $j_{i+1}$ est le prochain indice de valeur $t$ après $j_i$) ; comme $t \in P(w)$ :

$$\boxed{|P(v_i)| \le |P(w)| - 1 < |P(w)|}$$

### Q17
#### Solution
Soit $w$ avec $|P(w)| \le p$. Si $P(w) = \varnothing$, alors $|P(w)| = 0 \le p-1$ et H($p-1$) conclut (hauteur $\le 3(p-1) \le 3p$).

Sinon, choisissons $t \in P(w)$ et écrivons $w = x\,v_1 \cdots v_{\ell-1}\,y$ en coupant après tous les préfixes **stricts** d'image $t$. Ainsi $y$ est non vide, même si $\varphi(w)=t$.

D'après Q14, $\varphi(v_i) = 0$ pour tout $i$, et $0$ est idempotent. D'après Q15, Q16 et le résultat admis pour $y$, on a $|P(x)|, |P(v_i)|, |P(y)| \le p-1$.

Par H($p-1$), chacun de $x, v_1, \dots, v_{\ell-1}, y$ admet un arbre de factorisation de hauteur $\le 3(p-1)$.

Construction de l'arbre de $w$ :
- si $\ell \ge 2$, on forme le nœud $m$ d'étiquette $v_1 \cdots v_{\ell-1}$.
  Si $\ell - 1 \ge 3$, c'est la règle de l'idempotence appliquée aux $\ell-1$ arbres des $v_i$ (toutes les valeurs $\varphi(v_i) = 0$ sont égales et idempotentes).
  Si $\ell - 1 = 2$, on applique la règle 2 ; si $\ell - 1 = 1$, $m$ est l'arbre de $v_1$. Dans tous les cas $h(m) \le 1 + 3(p-1) = 3p - 2$ ;
- nœud d'étiquette $u=x \cdot (v_1 \cdots v_{\ell-1})$ (règle 2) : $h(u) \le 1 + \max(3(p-1), 3p-2) = 3p-1$ ;
- racine d'étiquette $w = u \cdot y$ (règle 2) : $h(w) \le 1 + \max(3p-1, 3(p-1)) = 3p$.

Si $\ell = 1$, on a directement $w = xy$ (règle 2) et $h(w) \le 1 + 3(p-1) = 3p - 2 \le 3p$.

Dans tous les cas, **H(p) est vraie** : tout $w$ avec $|P(w)| \le p$ admet un arbre de factorisation de hauteur $\le 3p$. (Les seuls nœuds à 3 enfants ou plus sont les nœuds de la règle de l'idempotence, où toutes les valeurs des enfants sont égales à $0$, idempotent.)

### Q18
#### Solution
$P(w) \subseteq \mathbb{Z}/k\mathbb{Z}$, donc $|P(w)| \le k = |S|$. Par Q13 et Q17 (récurrence sur $p$ jusqu'à $k$), tout $w \in \Sigma^+$ admet un arbre de factorisation de hauteur :

$$\boxed{\le 3k = 3|S|}$$

C'est la borne de hauteur du théorème 1 pour les groupes cycliques considérés ici.

## Partie IV — Semi-groupe de Brandt

### Q19
#### Solution
- $0_n^2 = 0_n$ : **$0_n$ est idempotent** ;
- $M_{i,i}^2 = M_{i,i}$ par la formule (2) avec $j = k = i$ : **les $M_{i,i}$ sont idempotents** ;
- si $i \neq j$, $M_{i,j}^2 = 0_n$ par (2) avec $j \neq k = i$, et $0_n \neq M_{i,j}$ : **$M_{i,j}$ n'est pas idempotent**.

$$\boxed{\{x\in \mathcal{B}_n\mid x^2=x\}=\{0_n\}\cup\{M_{i,i}\mid i\in\{1,\ldots,n\}\}}$$

### Q20
#### Solution
On a $M_{1,2} M_{2,1} = M_{1,1}$, $M_{2,1} M_{1,2} = M_{2,2}$, et $M_{1,2}^2 = M_{2,1}^2 = 0_2$.

Si $w$ contient deux lettres consécutives égales, $\varphi(w)$ contient un facteur $0_2$, donc $\varphi(w) = 0_2$ ($0_2$ est absorbant).

Pour $|w|=1$, les images sont $M_{1,2}$ ou $M_{2,1}$ par définition. Il reste les mots alternés de longueur au moins deux. Pour $m\ge 1$, la Q19 donne les quatre cas suivants.
- $w = (ab)^m$, $m \ge 1$ : $\varphi(w) = (M_{1,2}M_{2,1})^m = M_{1,1}^m = M_{1,1}$ ;
- $w = (ba)^m$ : $\varphi(w) = M_{2,2}$ ;
- $w = a(ba)^m$ : $\varphi(w) = M_{1,2} M_{2,2} = M_{1,2}$ ;
- $w = b(ab)^m$ : $\varphi(w) = M_{2,1} M_{1,1} = M_{2,1}$.

Donc :

$$\boxed{\varphi(w) = M_{1,1} \iff w \in (ab)^+}$$

### Q21
#### Solution
Soit $w = (ab)^m$, $m \ge 1$.

- Si $m = 1$ : arbre `ab` à deux enfants `a`, `b` (règle 2), hauteur 1.
- Si $m = 2$ : racine `abab` à deux enfants `ab` (règle 2), hauteur 2.
- Si $m \ge 3$ : racine $w$ à $m \ge 3$ enfants, chacun étant l'arbre de hauteur 1 du bloc `ab` ; comme $\varphi(ab) = M_{1,1}$ est idempotent (Q19), la règle de l'idempotence s'applique, et la hauteur vaut $1 + 1 = 2$.

Dans tous les cas :

$$\boxed{\text{tout mot de } (ab)^+ \text{ admet un arbre de factorisation de hauteur } \le 2}$$

### Q22
#### Solution
Si $A = 0_n$ ou $B = 0_n$, on pose $M_{A,B} = 0_n$ : alors $AB = 0_n$ et $AxB = 0_n$.

Sinon, $A = M_{i,j}$ et $B = M_{k,\ell}$ ; on pose :

$$M_{A,B} = M_{i,\ell}$$

(ligne de $A$, colonne de $B$ : ne dépend bien que de $A$ et $B$).

Par la formule (2), $AB = M_{i,\ell}$ si $j = k$, et $AB = 0_n$ sinon ; dans les deux cas $AB \in \{0_n, M_{A,B}\}$.

Pour $x \in \mathcal{B}_n$ : si $x = 0_n$, $AxB = 0_n$.

Si $x = M_{p,q}$, alors $AxB = M_{i,j} M_{p,q} M_{k,\ell}$, qui vaut $M_{i,\ell}$ si $j = p$ et $q = k$, et $0_n$ sinon.

Donc $AxB \in \{0_n, M_{i,\ell}\} = \{0_n, M_{A,B}\}$.

Si de plus $BA \neq 0_n$, alors $A$ et $B$ sont non nulles, car $0_n$ est absorbant : $A = M_{i,j}$ et $B = M_{k,\ell}$.

D'après (2), $BA = M_{k,\ell}M_{i,j}$ est non nul si et seulement si $\ell = i$. Donc $M_{A,B} = M_{i,\ell} = M_{i,i}$, qui est idempotent d'après Q19.

**Ainsi, si $BA \neq 0_n$, $M_{A,B}$ est idempotent.**

### Q23
#### Solution
On récrit $w = a \cdot (b u_1 a) \cdot (b u_2 a) \cdots (b u_k a) \cdot (b u_{k+1})$, donc :

$$\varphi(w) = \varphi(a)\,\varphi(b u_1 a) \cdots \varphi(b u_k a)\,\varphi(b u_{k+1})$$

Dans $\mathcal{B}_n$, un produit de matrices est nul dès qu'un facteur est nul ; comme $\varphi(w) \neq 0_n$, chaque $\varphi(b u_i a) \neq 0_n$. Posons $A=\varphi(b)$ et $B=\varphi(a)$.

La Q22 s'applique dans les deux cas, sans avoir à définir $\varphi(\varepsilon)$.

$$
\varphi(bu_i a)=
\begin{cases}
AB & \text{si } u_i=\varepsilon,\\
A\,\varphi(u_i)\,B & \text{si } u_i\ne\varepsilon.
\end{cases}
$$

Dans les deux cas, le produit appartient à $\{0_n,M_{A,B}\}$.

Puisque $\varphi(b u_i a) \neq 0_n$, on a $\varphi(b u_i a) = M_{\varphi(b),\varphi(a)}$, **indépendant de $u_i$**.

De plus $\varphi(ab) = \varphi(a)\varphi(b) \neq 0_n$ (sinon $\varphi(w) = 0_n$), ce qui est exactement la condition $BA \neq 0_n$ de Q22 (avec les rôles ci-dessus) ; donc $M_{\varphi(b),\varphi(a)}$ est **idempotent**. Conclusion :

$$\boxed{\varphi(b u_i a) = M_{\varphi(b),\varphi(a)} \text{ est idempotent et ne dépend pas de } u_i}$$

### Q24
#### Solution
Notons $e = \varphi(b u_i a)$ (idempotent, indépendant de $i$, d'après Q23). Pour $k>0$ et tous les $u_i$ non vides, posons $H=\max_{1\le i\le k+1} h_i$.

Construisons d'abord les arbres $Q_i$ et $P_i$ pour $1\le i\le k$.

- $Q_i$ : nœud d'étiquette $b u_i$, enfants « feuille $b$ » et $A_i$ (règle 2) ; $h(Q_i) = 1 + h_i$ ;
- $P_i$ : nœud d'étiquette $b u_i a$, enfants $Q_i$ et « feuille $a$ » (règle 2) ; $h(P_i) = 2 + h_i$ et $\varphi(bu_i a) = e$ ;
- $M$ regroupe les $P_i$ dans l'ordre. Si $k\ge 3$, leurs images sont toutes égales à l'idempotent $e$, ce qui autorise la règle 3. Si $k=2$, la règle 2 s'applique. Dans ces deux cas, $h(M)=3+\max_{1\le i\le k} h_i\le 3+H$.
  Si $k=1$, $M=P_1$ et $h(M)=2+h_1$.
- $S$ : nœud d'étiquette $b u_{k+1}$, enfants « feuille $b$ » et $A_{k+1}$ (règle 2) ; $h(S) = 1 + h_{k+1}$ ;
- $R$ : nœud d'étiquette $M \cdot (b u_{k+1})$ (règle 2) ; $h(R) \le 1 + \max(3 + H,\ 1 + h_{k+1}) = 4 + H$ ;
- racine d'étiquette $a \cdot R$, c'est-à-dire $a\,(b u_1 a) \cdots (b u_k a)\, b u_{k+1} = w$ (règle 2) ; hauteur $\le 1 + h(R) \le 5 + \max(h_1, \dots, h_{k+1})$.

```text
              w                     P_i (1 <= i <= k)
             / \                   /   \
            a   R                Q_i    a
               / \              /   \
              M   S            b     A_i
                 / \
                b   A_{k+1}

            M (k >= 3)
        ================
        |      |       |
       P_1    ...     P_k
```

Parmi les nœuds ajoutés, seul $M$ peut avoir au moins trois enfants. Les sous-arbres $A_i$ sont valides par hypothèse. On obtient bien un arbre de factorisation de $w$ de hauteur

$$\boxed{\le 5 + \max(h_1, \dots, h_{k+1})}$$

### Q25
#### Solution
Soit $w$ tel que $\varphi(w)\ne 0_n$. Tout facteur non vide a une image non nulle, car $0_n$ est absorbant. Notons $P(w)$ l'ensemble des images de ses préfixes stricts non vides, comme en partie III.

D'après (2), l'image d'un tel préfixe est une matrice $M_{r,c}$ dont la ligne $r$ est déterminée par la première lettre de $w$ et la colonne $c$ par la dernière lettre du préfixe. C'est aussi vrai pour un préfixe d'une lettre. Il y a donc au plus une colonne par lettre de $\Sigma$, d'où

$$|P(w)|\le \min(n,|\Sigma|).$$

On reprend la récurrence de la partie III. Notons $H'(p)$ la propriété « tout mot d'image non nulle tel que $|P(w)|\le p$ admet un arbre de hauteur au plus $3p$ ». Si $P(w)$ est vide, le mot est une lettre, de hauteur nulle. Cela établit $H'(0)$ et règle aussi ce cas pour tout $p$.

Pour $p\ge 1$, supposons $H'(p-1)$ et $1\le |P(w)|\le p$.

Soit $t=M_{r,c}\in P(w)$. Découpons $w=xv_1\cdots v_{\ell-1}y$ aux indices $j_1<\cdots<j_\ell$ de tous les préfixes stricts de valeur $t$. Entre deux coupures successives, on a

$$
\begin{aligned}
M_{r,c} &= \varphi(w[1..j_{i+1}])\\
        &= \varphi(w[1..j_i])\,\varphi(v_i)\\
        &= M_{r,c}\,\varphi(v_i).
\end{aligned}
$$

Comme $\varphi(v_i) \neq 0_n$ (sinon le produit serait nul), écrivons $\varphi(v_i) = M_{d,q}$. D'après (2), ce produit non nul impose $d = c$ et vaut $M_{r,q}$ ; l'égalité $M_{r,q} = M_{r,c}$ donne $q = c$, donc :

$$\varphi(v_i) = M_{c,c} \quad \text{pour tout } i$$

valeur constante et idempotente (Q19). Comme en Q15, $P(x)\subseteq P(w)\setminus\{t\}$.

Pour tout préfixe strict non vide $z$ de $v_i$ ou de $y$, prolonger jusqu'à $z$ le préfixe de $w$ qui précède ce bloc donne un préfixe strict de valeur $M_{r,c'}\ne t$. En effet, il n'y a aucune coupure à l'intérieur d'un bloc.

Or $M_{r,c}\varphi(z)=M_{r,c'}$ impose $\varphi(z)=M_{c,c'}$ par (2). Ainsi, la multiplication à gauche par $M_{r,c}$ envoie injectivement les images de ces préfixes dans $P(w)\setminus\{t\}$.

Chaque bloc a donc au plus $p-1$ valeurs de préfixes stricts et une image non nulle. Par $H'(p-1)$, chacun a un arbre de hauteur au plus $3(p-1)$. La construction de Q17, avec $M_{c,c}$ pour idempotent commun des $v_i$, ajoute au plus trois niveaux, y compris lorsqu'il y a moins de trois blocs intermédiaires. Cela prouve $H'(p)$.

En appliquant $H'(|\Sigma|)$, on obtient une borne indépendante de $n$, de $\varphi$ et de $w$.

$$\boxed{C=3|\Sigma|}$$

**Variante par la récurrence de l'énoncé.** Notons $d(w)$ le nombre de facteurs distincts de longueur 2 de $w$. Montrons par récurrence sur $d(w)$ qu'un mot d'image non nulle admet un arbre de hauteur au plus $5\,d(w)$.

Si $d(w)=0$, $w$ est une lettre et la hauteur est nulle. Sinon, on écrit la décomposition (3).

Chaque $u_i$ non vide est un facteur de $w$, donc d'image non nulle, et il ne contient pas le facteur $ab$ : $d(u_i)\le d(w)-1$.

Par hypothèse de récurrence, ces $u_i$ ont un arbre de hauteur au plus $5(d(w)-1)$. La Q24 et le résultat admis qui la suit donnent alors un arbre de $w$ de hauteur au plus $5\,d(w)$. Comme $d(w)\le|\Sigma|^2$, la constante $5|\Sigma|^2$ convient aussi.

## Partie V — Recherche infixe

### Q26
#### Solution
(L'énoncé écrit « calcule $w$ » ; il s'agit de la table $T_w$.)

On numérote les états de $0$ à $|Q|-1$. La table garde les indices du sujet, de $1$ à $|w|$. La lettre de rang $i$ est donc `w[i - 1]` en Python. On remplit la table par longueur de facteur croissante.

```python
def calcule_T(w, Q, delta):
    n = len(w)
    T = [[[None] * (n + 1) for _ in range(n + 1)] for _ in Q]
    for i in range(1, n + 1):
        for q in Q:
            T[q][i][i] = delta(q, w[i - 1])
    for l in range(2, n + 1):                # l = longueur du facteur
        for i in range(1, n - l + 2):
            j = i + l - 1
            for q in Q:
                T[q][i][j] = delta(T[q][i][j - 1], w[j - 1])
    return T
```

**Correction.** Pour $\ell=1$, on lit une seule lettre depuis $q$. Pour $\ell=j-i+1>1$, la case de longueur $\ell-1$ est déjà calculée. La récurrence résulte de la définition de $\delta^*$.

$$\delta^*(q,w[i..j])=\delta(\delta^*(q,w[i..j-1]),w[j])$$

**Complexité.** Pour $m=|w|$, il y a $\sum_{\ell=1}^{m}(m-\ell+1)\,|Q|=|Q|\,m(m+1)/2$ calculs de $\delta$ en temps constant. Les accès au tableau sont directs et son initialisation coûte $O(|Q|(m+1)^2)$. Ainsi

$$\boxed{T_w \text{ se calcule en temps } O(|Q| \cdot |w|^2)}$$

### Q27
#### Solution
```python
def recherche_infixe_naive(w, I, Q, q0, delta, F):
    T = calcule_T(w, Q, delta)               # O(|Q| |w|^2)
    b = []
    for (i, j) in I:                         # n = |I| requêtes
        b.append("OUI" if T[q0][i][j] in F else "NON")
    return b
```

**Correction** : $T[q_0, i, j] = \delta^*(q_0, w[i..j])$, et $w[i..j] \in L$ si et seulement si $\delta^*(q_0, w[i..j]) \in F$ (l'AFD $A$ reconnaît $L$).

Chaque requête coûte $O(1)$ car l'accès à la table est direct et l'ensemble $F$ est fixé. **Complexité** :

$$\boxed{O(|Q| \cdot |w|^2 + n)}$$

### Q28
#### Solution
Dans l'arbre de l'exemple 12, $e$ porte `ab/1` et $f$ porte `a/1`. Les deux feuilles sous $e$ sont $g$ et $h$, dans cet ordre.

$$
\begin{aligned}
\mathrm{Val}(e)&=1,\\
\mathrm{Val}(f)&=1,\\
\mathrm{Indices}(g)&=(1,1),\\
\mathrm{Indices}(h)&=(2,2),\\
\mathrm{EnfantIndice}(e,1)&=1,\\
\mathrm{EnfantIndice}(e,2)&=2.
\end{aligned}
$$

### Q29
#### Solution
Soit $n$ une feuille de $T_w$. Seule la règle 1 produit un nœud sans enfants, donc une feuille correspond à une lettre : $\mathrm{Indices}(n) = (I, J)$ avec $I = J$.

Pour tout $(i, j)$ tel que $I \le i \le j \le J$, on a donc $i = j = I = J$. L'algorithme atteint alors la ligne 3 ($i = I$ et $j = J$) et renvoie $\mathrm{Val}(n) = \varphi(w[I..J]) = \varphi(w[i..j])$. Ainsi :

$$\boxed{\mathrm{HR}_w(n) \text{ est vraie pour toute feuille } n}$$

### Q30
#### Solution
Atteindre la ligne 13 signifie que les lignes 3 et 7 n'ont pas renvoyé : $(i,j) \neq (I,J)$ et $\ell \neq r$.

Le nœud $f = \mathrm{Enfant}(n, \ell)$ est l'enfant dont l'intervalle contient $i$ : $\mathrm{Indices}(f) = (I_f, p)$ avec $I_f \le i \le p$ et $p \le J$.

Par hypothèse de récurrence $\mathrm{HR}_w(f)$ ($f$ est un enfant de $n$, donc de hauteur strictement inférieure), appliquée aux indices $(i, p)$ de l'intervalle $[I_f,p]$ :

$$\mathrm{CalculePhi}(f, i, p) = \varphi(w[i..p])$$

Donc à la ligne 13 :

$$\boxed{v_f = \varphi(w[i..p])}$$

### Q31
#### Solution
**Test de la ligne 15.** La figure 1 répète le test $\ell=r$ déjà écarté à la ligne 7. Avec ce texte, l'assertion est fausse.

Dans l'arbre de $aba$ de l'exemple 12, la requête $(2,3)$ donne $v_f=0$ pour $b$ et $v_g=1$ pour $a$.

La ligne 18 compterait une seconde fois l'enfant droit et renverrait $0\oplus1\oplus1=0$, alors que $\Psi_a(ba)=1$.

On lit donc **$r=\ell+1$ à la ligne 15**, conformément à son commentaire. Pour ces enfants consécutifs, la ligne 16 renvoie bien $v_f\cdot v_g$.

**Ligne 18.** Les enfants de $n$ partitionnent $[I,J]$ en intervalles contigus et ordonnés. Puisque $i\le j$, on a $\ell\le r$. Les lignes 7 et 15 écartent l'égalité et les rangs consécutifs, donc $r\ge\ell+2$.

Notons $p=J_\ell$ l'extrémité droite de l'enfant $\ell$ et $q=I_r$ l'extrémité gauche de l'enfant $r$. Alors $w[p+1..q-1]$ est la concaténation des étiquettes des enfants $\ell+1,\dots,r-1$, et

$$w[i..j] = w[i..p] \cdot w[p+1..q-1] \cdot w[q..j]$$

Par définition du morphisme $\varphi$ :

$$\varphi(w[i..j]) = \varphi(w[i..p]) \cdot \varphi(w[p+1..q-1]) \cdot \varphi(w[q..j])$$

c'est-à-dire, avec $v_f = \varphi(w[i..p])$ (Q30), $v_g = \varphi(w[q..j])$ (admis), et $\varphi(w[p+1..q-1])$ produit des $\mathrm{Val}(\mathrm{Enfant}(n, s))$ pour $s = \ell+1, \dots, r-1$ :

$$\varphi(w[i..j]) = v_f \cdot \left(\prod_{s=\ell+1}^{r-1} \mathrm{Val}(\mathrm{Enfant}(n, s))\right) \cdot v_g$$

Comme $n$ a au moins trois enfants, la règle de l'idempotence impose à **tous** ses enfants la même valeur idempotente $e$. Le produit intermédiaire comporte $r-\ell-1\ge 1$ facteurs. Puisque $e^2=e$, il vaut

$$e^{r-\ell-1}=e=\mathrm{Val}(\mathrm{Enfant}(n,\ell+1)).$$

La ligne 18, telle qu'elle est imprimée, renvoie donc exactement

$$\boxed{v_f\cdot\mathrm{Val}(\mathrm{Enfant}(n,\ell+1))\cdot v_g=\varphi(w[i..j])}$$

### Q32
#### Solution
Soit $C(h)$ le temps maximal d'un appel $\mathrm{CalculePhi}(n, i, j)$ où $n$ est de hauteur $\le h$.

Hors appels récursifs, un appel effectue un travail $O(1)$ : un nombre borné d'appels à `Indices`, `EnfantIndice`, `Enfant` et `Val` et au plus deux produits dans $S$, tous en temps constant. En particulier, la ligne 18 ne lit qu'une valeur intermédiaire (Q31), quel que soit le nombre d'enfants du nœud.

Il n'y a aucun appel récursif en cas de retour à la ligne 4. Sinon, il y en a soit un seul (ligne 8), soit deux (lignes 13–14), toujours sur des enfants de hauteur $\le h-1$. Donc :

$$C(h) \le 2\,C(h-1) + O(1)$$

avec $C(0)\le c$, où $c$ majore aussi le travail local d'un appel. Par récurrence, $C(h)\le c(2^{h+1}-1)$, d'où $C(h)=O(2^h)$. Pour la racine de $T_w$ déjà construit, de hauteur $h$, on obtient

$$\boxed{\mathrm{CalculePhi}(\mathrm{Racine}(w), i, j) \text{ s'exécute en temps } O(2^h)}$$

### Q33
#### Solution
D'après le théorème 1, $T_w$ est de hauteur $h\le 3|S|$. La Q32 donne donc la borne $A=c(2^{3|S|+1}-1)$ pour un appel à la racine.

Le semi-groupe et les tables d'opérations sont choisis une fois pour toutes à partir de $L$ par le lemme 1. Ainsi $A$ ne dépend que de $L$ et, $T_w$ étant donné,

$$\boxed{\varphi(w[i..j]) \text{ se calcule en temps } \le A \text{ pour tous } i, j}$$

### Q34
#### Solution
Pour $L$ fixé, on dispose de l'ensemble $F$ du lemme 1, de `Racine` et de `CalculePhi` avec le test de la ligne 15 rectifié en Q31.

```python
def recherche_infixe(w, I):          # L fixé : (S, ., F, phi) donnés par le lemme 1
    T = Racine(w)                    # arbre de factorisation de w, en O(|w|)
    b = []
    for (i, j) in I:
        b.append("OUI" if CalculePhi(T, i, j) in F else "NON")   # O(A) d'après Q33
    return b
```

**Correction** : par $\mathrm{HR}_w$ à la racine, $\mathrm{CalculePhi}(T, i, j) = \varphi(w[i..j])$, et $w[i..j] \in L$ si et seulement si $\varphi(w[i..j]) \in F$, puisque $\varphi^{-1}(F) = L$.

**Complexité** : $O(|w|)$ pour `Racine(w)`, puis $|I|$ requêtes à $O(A)$ chacune, avec $A$ constante (dépendant seulement de $L$) :

$$\boxed{\text{RECHERCHE-INFIXE}_L \text{ se résout en temps } O(|w| + |I|)}$$

## Bilan

- **Partie I (semi-groupes)** : l'élément neutre, s'il existe, est unique (Q1) ; dans $T(X)$, la loi $\#$ compose dans l'ordre inversé de $\circ$, ce qui est décisif en Q5 ; $\psi : w \mapsto (q \mapsto \delta^*(q,w))$ est un morphisme $\Sigma^* \to T(Q)$ grâce à l'identité (1), et $L = \psi^{-1}(F')$ (Q6–Q7), prototype du lemme 1.
- **Partie II (forêts de factorisation)** : un nœud à 2 enfants n'exige aucune condition (règle 2), un nœud à au moins 3 enfants exige que toutes les valeurs $\varphi$ des enfants soient égales et idempotentes (règle 3) ; sur $\Psi_a$, la valeur $0$ est idempotente, la valeur $1$ ne l'est pas (Q8–Q10) ; théorème 1 : hauteur $\le 3|S|$, calcul en temps $O(|w|)$.
- **Partie III (groupes)** : lemmes clés Q12 ($\varphi(y) = \varphi(xy) - \varphi(x)$), Q14 ($\varphi(v_i) = 0$), Q15–Q16 (décroissance stricte de $|P|$) ; la récurrence H($p$) de Q17 donne hauteur $\le 3p$, d'où $\le 3|S|$ en Q18. La construction d'arbre (nœud d'idempotence sur les blocs intermédiaires, puis deux nœuds binaires) est à retenir.
- **Partie IV (Brandt)** : idempotents de $\mathcal{B}_n$ = $0_n$ et les $M_{i,i}$ (Q19).
  $M_{A,B} = M_{i,\ell}$ pour $A = M_{i,j}$, $B = M_{k,\ell}$, idempotent si $BA \neq 0_n$ (Q22).
  $\varphi(w) = M_{1,1} \iff w \in (ab)^+$ (Q20), hauteur $\le 2$ (Q21) ; $\varphi(b u_i a)$ idempotent constant (Q23) ; arbre de hauteur $\le 5 + \max h_i$ (Q24). La colonne du produit dépend de la dernière lettre, d'où $C=3|\Sigma|$ en Q25 ; la récurrence de l'énoncé sur Q24 donne $5|\Sigma|^2$.
- **Partie V (recherche infixe)** : table $T_w[q,i,j] = \delta^*(q, w[i..j])$ en $O(|Q||w|^2)$ par programmation dynamique (Q26), solution naïve en $O(|Q||w|^2 + n)$ (Q27).
  Avec les forêts de factorisation, `CalculePhi` avec le test de Q31 descend dans l'arbre, est correct ($\mathrm{HR}_w$, Q29–Q31) et coûte $O(2^h)$ (Q32), donc $O(1)$ par requête puisque $h \le 3|S|$ (Q33), d'où RECHERCHE-INFIXE en $O(|w| + |I|)$ (Q34).
