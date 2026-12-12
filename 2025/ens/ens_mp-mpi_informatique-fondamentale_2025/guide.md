# ENS MP-MPI — Informatique fondamentale 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique fondamentale (épreuve n° 10, ULSR) du concours ENS 2025, filière MP-MPI (vendredi 18 avril 2025, 14 h–18 h, durée 4 h, **calculatrices interdites**). Sujet de 12 pages, **34 questions** en cinq parties : les parties I et II sont à traiter en premier ; les parties III, IV et V sont indépendantes et peuvent être abordées dans n'importe quel ordre.

**Découpage et notions mobilisées** :

- **Partie I — Semi-groupes (Q1–Q7)** : définitions de base (élément neutre, idempotent, morphisme), le semi-groupe de transition $T(X)$ où la loi $\#$ compose dans l'ordre inverse de $\circ$, l'exemple fil rouge $\Psi_a : \{a,b\}^* \to (\mathbb{B}, \oplus)$ qui vaut la parité du nombre de $a$, et le lien automates finis–semi-groupes finis ($L = \psi^{-1}(F')$), prototype du lemme 1 (un langage est régulier ssi c'est l'image réciproque d'un sous-ensemble d'un semi-groupe fini par un morphisme). Notions du programme : structures algébriques, automates finis déterministes, langages réguliers.
- **Partie II — Forêts de factorisation (Q8–Q10)** : définition inductive des arbres de factorisation d'un mot pour un morphisme $\varphi : \Sigma^+ \to S$ ; la règle 2 (deux enfants) est inconditionnelle, la règle 3 (au moins trois enfants) exige que toutes les images $\varphi$ des enfants soient égales et idempotentes. Exemples sur $\Psi_a$. Énoncé du théorème 1 : si $S$ est fini, tout mot admet un arbre de factorisation de hauteur $\le 3|S|$, calculable en temps linéaire.
- **Partie III — Cas des groupes (Q11–Q18)** : preuve du théorème 1 pour $S = \mathbb{Z}/k\mathbb{Z}$ par récurrence sur $p = |P(w)|$ (nombre de valeurs des préfixes stricts) ; construction d'arbres de hauteur $\le 3p$. Notions : arithmétique modulaire, récurrence, arbres.
- **Partie IV — Semi-groupe de Brandt (Q19–Q25)** : deuxième preuve du théorème 1, pour $B_n = \{0_n\} \cup \{M_{i,j}\}$ avec la multiplication matricielle ; idempotents, cas $\varphi(a) = M_{1,2}$, $\varphi(b) = M_{2,1}$, décomposition d'un mot selon les occurrences d'un facteur $ab$, et hauteur constante pour les mots d'image non nulle. Notions : matrices, produits de matrices élémentaires.
- **Partie V — Recherche infixe (Q26–Q34)** : le problème RECHERCHE-INFIXE$L$ (décider, pour une liste de paires $(i,j)$, si $w[i..j] \in L$) ; solution naïve en $O(|Q|\,|w|^2 + n)$ par programmation dynamique sur un AFD, puis solution en $O(|w| + |I|)$ grâce aux forêts de factorisation et à la descente `CalculePhi` dans l'arbre. Notions : complexité, récurrence sur la hauteur d'un arbre, programmation dynamique.

**Difficulté et gestion du temps** : 4 h pour 34 questions, soit environ 7 minutes par question en moyenne. Les parties I, II et V sont les plus abordables (Q1–Q7, Q8–Q10, Q26–Q28, Q32–Q34 sont quasiment immédiates) ; les parties III et IV demandent de bien interniser la construction de Q17 et l'astuce des valeurs de préfixes. **Questions à ne pas manquer** : Q1, Q4–Q7 (semi-groupes), Q8–Q10 (arbres), Q12–Q17 (récurrence), Q19–Q22 (Brandt), Q26–Q27, Q29–Q34 (complexité). Laisser tomber une question de cours (Q13, Q29) coûte cher.

**Limite de la source** : les figures du sujet (arbres des exemples 6, 7 et 12, algorithme de la figure 1) sont extraites en images ; les arbres sont redessinés en blocs texte et l'algorithme retranscrit. Deux coquilles apparentes du texte source sont signalées dans les solutions : Q26 « calcule $w$ » (lire « calcule $T_w$ ») et, figure 1, la ligne 15 (lire $r = \ell+1$) et la ligne 18 (produit sur tous les enfants intermédiaires).

## Partie I — Semi-groupes

Cette partie manipule des définitions : neutre, idempotent, morphisme, et le semi-groupe de transition $T(X)$ où $f \# g = g \circ f$. **Rappel de cours** : un semi-groupe est un ensemble muni d'une loi interne associative ; un élément $e$ est neutre si $ey = ye = y$ pour tout $y$ ; $x$ est idempotent si $x^2 = x$ (tout neutre est idempotent, la réciproque est fausse) ; un morphisme $\varphi : S \to T$ vérifie $\varphi(x \cdot y) = \varphi(x) ? \varphi(y)$. Point d'attention sur $T(X)$ : l'ordre de composition est inversé par rapport à $\circ$.

### Q1
> [!INDICATION]
> Soient $e$ et $e'$ deux neutres. Exprimer $e \cdot e'$ de deux façons.

#### Solution
Soient $e$ et $e'$ deux éléments neutres. Comme $e'$ est neutre, $e \cdot e' = e$ ; comme $e$ est neutre, $e \cdot e' = e'$. Donc $e = e'$ :

$$\boxed{\text{l'élément neutre, s'il existe, est unique}}$$

### Q2
> [!INDICATION]
> Pour « id est neutre » : écrire la définition de $f \# g = g \circ f$ avec $f = \mathrm{id}$ ou $g = \mathrm{id}$. Pour « g idempotent » : remarquer que $g$ est constante. Pour « g non neutre » : tester $g \# f$ et comparer à $f$.

#### Solution
Pour tout $h \in T(X)$ : $\mathrm{id} \# h = h \circ \mathrm{id} = h$ et $h \# \mathrm{id} = \mathrm{id} \circ h = h$, donc **id est neutre**.

$g$ est constante égale à $a$ : pour tout $x$, $g(g(x)) = g(x)$, donc $g \# g = g \circ g = g$ : **g est idempotent**.

$g \# f = f \circ g$, et $(f \circ g)(b) = f(g(b)) = f(a) = b$ alors que $f(b) = a$, donc $f \circ g \neq f$ : **g n'est pas neutre** (il suffit d'un contre-exemple).

### Q3
> [!INDICATION]
> Calculer les quatre produits de B (rappel : $f \circ f = \mathrm{id}$ car $f$ échange $a$ et $b$). Conclure : stabilité, associativité héritée, neutre dans B.

#### Solution
$B = \{\mathrm{id}, f\}$ est stable pour $\#$ : $\mathrm{id}\#h = h\#\mathrm{id} = h$ et $f\#f = f \circ f = \mathrm{id}$. Table :

| $\#$ | id | f |
|---|---|---|
| **id** | id | f |
| **f** | f | id |

$\#$ est associative (restriction de la loi de $T(X)$) et $\mathrm{id} \in B$ en est le neutre : **$(B, \#)$ est un semi-groupe**. Sa table est celle du OU exclusif $\oplus$ (id $\leftrightarrow$ 0, f $\leftrightarrow$ 1).

> [!METHODE]
> Pour montrer qu'un sous-ensemble $B$ d'un semi-groupe en est un sous-semi-groupe : stabilité de la loi + associativité héritée ; le neutre, s'il est dans $B$, en fait un sous-semi-groupe avec neutre.

### Q4
> [!INDICATION]
> Récurrence sur la longueur du mot : que vaut $\Psi_a(w\sigma)$ en fonction de $\Psi_a(w)$ selon que $\sigma = a$ ou $\sigma = b$ ?

> [!INDICATION]
> Montrer que $\Psi_a(w) \equiv N_a(w) \pmod 2$, où $N_a(w)$ est le nombre de $a$ de $w$.

#### Solution
Récurrence sur $|w|$. Initialisation : $\Psi_a(\varepsilon) = 0 = N_a(\varepsilon) \bmod 2$. Hérédité pour $w = w'\sigma$ : si $\sigma = a$, $\Psi_a(w) = \Psi_a(w') \oplus 1 \equiv N_a(w') + 1 \pmod 2$ ; si $\sigma = b$, $\Psi_a(w) = \Psi_a(w') \equiv N_a(w') \pmod 2$. Donc $\Psi_a(w) \equiv N_a(w) \pmod 2$, d'où :

$$\boxed{\Psi_a(w) = 0 \iff w \text{ contient un nombre pair de } a}$$

### Q5
> [!INDICATION]
> Partir de $\psi(uv)(q) = \delta^*(q, uv)$ et utiliser l'identité (1) de l'énoncé. Attention à l'ordre : $f \# g = g \circ f$.

#### Solution
Pour $u, v \in \Sigma^*$ et $q \in Q$ :

$$\psi(uv)(q) = \delta^*(q, uv) = \delta^*(\delta^*(q, u), v) = \psi(v)(\psi(u)(q)) = (\psi(u) \# \psi(v))(q)$$

où la dernière égalité vient de $f \# g = g \circ f$. Donc $\psi(uv) = \psi(u) \# \psi(v)$ : **ψ est un morphisme** (et $\psi(\varepsilon) = \mathrm{id}_Q$).

> [!PIEGE]
> L'ordre inversé de $\#$ est le piège classique : on obtient $\psi(uv) = \psi(u)\#\psi(v)$ et non l'inverse — ici les deux coïncident presque, mais le calcul doit justifier l'ordre.

### Q6
> [!INDICATION]
> Déplier la définition de $F'$ : $\psi(w) \in F'$ signifie $\psi(w)(q_0) \in F$. Que vaut $\psi(w)(q_0)$ ?

#### Solution
Si $\psi(w) \in F'$, alors $\psi(w)(q_0) \in F$. Or $\psi(w)(q_0) = \delta^*(q_0, w)$, donc $\delta^*(q_0, w) \in F$, c'est-à-dire $w \in L$ (l'AFD reconnaît $L$) :

$$\boxed{\psi^{-1}(F') \subseteq L}$$

### Q7
> [!INDICATION]
> Même dépliage, dans l'autre sens : $w \in L$ donne $\delta^*(q_0, w) \in F$.

#### Solution
Si $w \in L$, alors $\delta^*(q_0, w) \in F$. Comme $\psi(w)(q_0) = \delta^*(q_0, w)$, on a $\psi(w)(q_0) \in F$, donc $\psi(w) \in F'$ :

$$\boxed{L \subseteq \psi^{-1}(F')}$$

Avec Q6 : $L = \psi^{-1}(F')$, ce qui est le sens « facile » du lemme 1.

## Partie II — Forêts de factorisation

Cette partie introduit les arbres de factorisation. **Rappel de cours / lecture de la définition** : un arbre de factorisation d'un mot $w \in \Sigma^+$ pour $\varphi : \Sigma^+ \to S$ est un arbre étiqueté par des mots, où une feuille est une lettre (règle 1), un nœud à **2 enfants** est toujours autorisé et son étiquette est la concaténation (règle 2), et un nœud à **$n \ge 3$ enfants** n'est autorisé que si toutes les images $\varphi$ des étiquettes des enfants sont égales et idempotentes (règle 3, dite de l'idempotence). L'ordre des enfants compte. La hauteur d'une feuille est 0.

### Q8
> [!INDICATION]
> L'exemple 6 utilisait la règle de l'idempotence à la racine (enfants $b, b, aa$). Construire plutôt un arbre binaire : couper $bbaa$ en deux mots de longueur 2.

#### Solution
On découpe $bbaa = bb \cdot aa$, puis chaque bloc en deux lettres (règle 2 partout, aucune condition d'idempotence) :

```text
          bbaa/0
         /      \
      bb/0      aa/0
      /   \     /   \
   b/0    b/0  a/1   a/1
```

Vérification des valeurs : $\Psi_a(b) = 0$, $\Psi_a(bb) = 0$, $\Psi_a(a) = 1$, $\Psi_a(aa) = 0$, $\Psi_a(bbaa) = 0$. C'est un arbre de factorisation de $bbaa$, distinct de celui de l'exemple 6 (qui avait 3 enfants à la racine).

> [!METHODE]
> Dès qu'on demande « un arbre différent », penser d'abord aux découpages binaires, toujours autorisés : ils donnent une hauteur $\le \lceil \log_2 |w| \rceil$.

### Q9
> [!INDICATION]
> $\Psi_a(a) = 1$ n'est pas idempotent, donc la règle 3 est interdite. Découper $aaa$ en binaire, par exemple $aaa = aa \cdot a$.

#### Solution
```text
        aaa/1
        /   \
     aa/0    a/1
     /   \
  a/1     a/1
```

Racine et nœud interne à 2 enfants (règle 2) ; $\Psi_a(aaa) = 1 \oplus 1 \oplus 1 = 1$. Hauteur 2. C'est un arbre de factorisation de $aaa$.

### Q10
> [!INDICATION]
> Il faut utiliser la règle de l'idempotence, donc trouver un découpage en au moins 3 facteurs de même image idempotente. Quelles longueurs de blocs ont une image idempotente pour $\Psi_a$ ?

> [!INDICATION]
> $\Psi_a(aa) = 0$ est idempotent ; découper $aaaaaa$ en trois blocs $aa$.

#### Solution
On regroupe en trois blocs $aa$ (règle 3 à la racine, $n = 3 \ge 3$, toutes les images $\Psi_a(aa) = 0$ égales et idempotentes) :

```text
           aaaaaa/0
           /   |   \          <- règle de l'idempotence (double barre)
       aa/0   aa/0   aa/0
       /  \   /  \   /  \
     a/1  a/1 a/1  a/1 a/1 a/1
```

Chaque bloc $aa/0$ a deux enfants feuilles $a/1$ (règle 2). Hauteur 2. ($\Psi_a(aaaaaa) = 0$.)

> [!PIEGE]
> On ne peut pas appliquer la règle 3 directement aux six lettres $a$ : $\Psi_a(a) = 1$ n'est pas idempotent. Il faut d'abord regrouper par deux.

## Partie III — Cas des groupes

Cette partie démontre le théorème 1 pour $S = \mathbb{Z}/k\mathbb{Z}$. **Rappel de cours** : dans $\mathbb{Z}/k\mathbb{Z}$, $0$ est le seul idempotent ; $P(w)$ est l'ensemble des valeurs $\varphi(w[1..j])$ des préfixes stricts ($1 \le j \le |w|-1$). **Idée directrice** : si une valeur $t$ apparaît plusieurs fois parmi les préfixes, les blocs entre deux occurrences successives de $t$ ont pour image $0$ (idempotent), ce qui permet de les fusionner par la règle 3 ; le nombre de valeurs de préfixes diminue strictement, d'où une récurrence sur $p = |P(w)|$.

### Q11
> [!INDICATION]
> Lister les préfixes stricts de $b^{10}a$ et calculer leur image par $\Psi_a$ (Q4).

#### Solution
Les préfixes stricts de $w = b^{10}a$ ($|w| = 11$) sont $w[1..j] = b^j$ pour $1 \le j \le 10$. Ils ne contiennent aucun $a$, donc $\Psi_a(b^j) = 0$. Ainsi :

$$\boxed{P(w) = \{0\}}$$

### Q12
> [!INDICATION]
> Écrire la propriété de morphisme pour $xy$, puis isoler $\varphi(y)$.

#### Solution
$\varphi(xy) = \varphi(x) + \varphi(y)$ (morphisme dans $(\mathbb{Z}/k\mathbb{Z}, +)$), donc :

$$\boxed{\varphi(y) = \varphi(xy) - \varphi(x)}$$

C'est la « division » dans le groupe : elle sert à transporter les valeurs des préfixes de $w$ vers celles des blocs intermédiaires.

### Q13
> [!INDICATION]
> Que vaut $|w|$ si $P(w) = \varnothing$ ? Quel arbre convient alors ?

#### Solution
Si $|P(w)| \le 0$, alors $P(w) = \varnothing$, ce qui impose $|w| = 1$ (si $|w| \ge 2$, $w[1]$ serait un préfixe strict non vide de $w$). Donc $w = \sigma$ est une lettre et l'arbre réduit à une racine étiquetée $\sigma$ (règle 1) convient, de hauteur $0 \le 3 \times 0$. **H(0) est vraie.**

### Q14
> [!INDICATION]
> Écrire $w[1..j_{i+1}] = w[1..j_i] \cdot v_i$, appliquer $\varphi$, et utiliser que les deux préfixes ont la valeur $t$.

#### Solution
Par morphisme :

$$\varphi(w[1..j_{i+1}]) = \varphi(w[1..j_i]) + \varphi(v_i)$$

Comme les deux membres de gauche valent $t$ :

$$\boxed{\varphi(v_i) = 0}$$

### Q15
> [!INDICATION]
> Montrer $P(x) \subseteq P(w)$, puis que $t \notin P(x)$ grâce au choix de $j_1$ comme plus petit indice de valeur $t$.

#### Solution
Tout préfixe strict de $x = w[1..j_1]$ est un $w[1..j]$ avec $j < j_1 \le |w|-1$, donc un préfixe strict de $w$ : $P(x) \subseteq P(w)$. De plus $t \notin P(x)$ car $j_1$ est le **plus petit** indice de valeur $t$. Donc :

$$\boxed{|P(x)| \le |P(w)| - 1 < |P(w)|}$$

### Q16
> [!INDICATION]
> Utiliser Q12 pour exprimer l'image d'un préfixe strict de $v_i$ en fonction d'une valeur de préfixe de $w$ ; la translation $z \mapsto z - t$ conserve les cardinaux.

> [!INDICATION]
> Montrer que ces valeurs sont dans $P(w)$ et toutes différentes de $t$, et que $t \in P(w)$.

#### Solution
Les préfixes stricts de $v_i = w[j_i+1..j_{i+1}]$ sont les $w[j_i+1..j]$, $j_i < j < j_{i+1}$, et par Q12 :

$$\varphi(w[j_i+1..j]) = \varphi(w[1..j]) - t$$

La translation $z \mapsto z - t$ est une bijection de $\mathbb{Z}/k\mathbb{Z}$, donc $|P(v_i)|$ égale le nombre de valeurs $\varphi(w[1..j])$ pour $j_i < j < j_{i+1}$ ; ce sont des éléments de $P(w)$ tous différents de $t$ (prochain indice de valeur $t$ : $j_{i+1}$). Comme $t \in P(w)$ :

$$\boxed{|P(v_i)| \le |P(w)| - 1 < |P(w)|}$$

### Q17
> [!INDICATION]
> Si $P(w) = \varnothing$, conclure par H($p-1$). Sinon, choisir $t \in P(w)$, décomposer $w = x v_1 \cdots v_{\ell-1} y$, et assembler : un nœud d'idempotence sur les $v_i$ (Q14 : toutes de valeur 0), puis deux nœuds binaires pour raccrocher $x$ et $y$. Compter les hauteurs.

> [!INDICATION]
> Pour le comptage : les arbres de $x, v_i, y$ ont hauteur $\le 3(p-1)$ par H($p-1$) (Q15, Q16, admis pour $y$) ; le nœud sur les $v_i$ ajoute 1 (règle 3 si $\ell-1 \ge 3$, règle 2 si $\ell-1 = 2$), et chaque nœud binaire ajoute 1.

#### Solution
Soit $w$ avec $|P(w)| \le p$. Si $P(w) = \varnothing$, H($p-1$) donne hauteur $\le 3(p-1) \le 3p$. Sinon, soit $t \in P(w)$ et $j_1 < \cdots < j_\ell$ les indices des préfixes de valeur $t$ ; on écrit $w = x v_1 \cdots v_{\ell-1} y$. Par Q14, $\varphi(v_i) = 0$ (idempotent) ; par Q15, Q16 et l'admis sur $y$, $|P(x)|, |P(v_i)|, |P(y)| \le p-1$, donc par H($p-1$) chacun admet un arbre de hauteur $\le 3(p-1)$.

- Nœud $m$ d'étiquette $v_1 \cdots v_{\ell-1}$ : si $\ell-1 \ge 3$, règle 3 (toutes les valeurs $\varphi(v_i) = 0$ égales et idempotentes) ; si $\ell-1 = 2$, règle 2 ; si $\ell-1 = 1$, $m$ est l'arbre de $v_1$. Hauteur $h(m) \le 1 + 3(p-1) = 3p-2$.
- Nœud $u$ d'étiquette $x \cdot (v_1 \cdots v_{\ell-1})$ (règle 2) : $h(u) \le 1 + \max(3(p-1), 3p-2) = 3p-1$.
- Racine $w = u \cdot y$ (règle 2) : $h(w) \le 1 + \max(3p-1, 3(p-1)) = 3p$.

Si $\ell = 1$ : $w = xy$ (règle 2), $h(w) \le 1 + 3(p-1) = 3p-2 \le 3p$. **H(p) est vraie.**

> [!METHODE]
> Construction-clé à retenir : pour fusionner des blocs de même valeur idempotente $e$, on crée un nœud à $k \ge 3$ enfants (règle 3) ; pour raccrocher les bouts restants, des nœuds binaires (règle 2, toujours licite). Chaque « étage » de cette construction ajoute au plus 1 à la hauteur, et la récurrence sur $|P|$ ajoute 3 par unité de $p$.

### Q18
> [!INDICATION]
> Borner $|P(w)|$ par $|S| = k$ et appliquer H($k$).

#### Solution
$P(w) \subseteq \mathbb{Z}/k\mathbb{Z}$ donc $|P(w)| \le k = |S|$. Par Q13 et Q17, tout $w \in \Sigma^+$ admet un arbre de factorisation de hauteur :

$$\boxed{\le 3k = 3|S|}$$

C'est le théorème 1 pour les groupes.

## Partie IV — Semi-groupe de Brandt

Cette partie refait la preuve du théorème 1 pour le semi-groupe de Brandt $B_n$. **Rappel de cours** : $B_n = \{0_n\} \cup \{M_{i,j}\}$ avec la multiplication matricielle ; $M_{i,j}$ a un 1 en position $(i,j)$ et des 0 ailleurs ; la règle (2) dit $M_{i,j} M_{k,\ell} = M_{i,\ell}$ si $j = k$, $0_n$ sinon. Conséquence : $0_n$ est absorbant, et un produit de matrices de $B_n$ est non nul seulement si les indices se chaînent. **Astuce utile** : si $\varphi(w) \neq 0_n$, toutes les images des préfixes de $w$ sont non nulles et partagent la même ligne.

### Q19
> [!INDICATION]
> Calculer $x^2$ séparément pour $x = 0_n$, $x = M_{i,i}$ et $x = M_{i,j}$ avec $i \neq j$, en utilisant la règle (2).

#### Solution
- $0_n^2 = 0_n$ : idempotent ;
- $M_{i,i}^2 = M_{i,i}$ (règle (2) avec $j = k = i$) : idempotent ;
- $M_{i,j}^2 = 0_n \neq M_{i,j}$ si $i \neq j$ : non idempotent.

$$\boxed{x \text{ idempotent} \iff x = 0_n \text{ ou } x = M_{i,i}}$$

### Q20
> [!INDICATION]
> Calculer d'abord les produits de deux lettres : $M_{1,2}M_{2,1}$, $M_{2,1}M_{1,2}$, $M_{1,2}^2$, $M_{2,1}^2$. Puis distinguer selon que $w$ contient deux lettres consécutives égales ou non.

> [!INDICATION]
> Si $w$ alterne, il est de la forme $(ab)^m$, $(ba)^m$, $a(ba)^m$ ou $b(ab)^m$ ; calculer $\varphi(w)$ dans chaque cas par récurrence.

#### Solution
On a $M_{1,2}M_{2,1} = M_{1,1}$, $M_{2,1}M_{1,2} = M_{2,2}$, $M_{1,2}^2 = M_{2,1}^2 = 0_n$. Si $w$ a deux lettres consécutives égales, $\varphi(w)$ contient un facteur $0_n$, donc $\varphi(w) = 0_n$. Si $w$ alterne : $w = (ab)^m$ donne $\varphi(w) = M_{1,1}^m = M_{1,1}$ ; $w = (ba)^m$ donne $M_{2,2}$ ; $w = a(ba)^m$ donne $M_{1,2}M_{2,2} = M_{1,2}$ ; $w = b(ab)^m$ donne $M_{2,1}M_{1,1} = M_{2,1}$. Donc :

$$\boxed{\varphi(w) = M_{1,1} \iff w \in (ab)^+}$$

### Q21
> [!INDICATION]
> $w = (ab)^m$ : si $m \ge 3$, appliquer la règle de l'idempotence à la racine avec les $m$ blocs $ab$ (dont l'image $M_{1,1}$ est idempotente, Q19). Traiter $m = 1$ et $m = 2$ en binaire.

#### Solution
$m = 1$ : arbre `ab` à deux enfants `a`, `b`, hauteur 1. $m = 2$ : racine `abab` à deux enfants `ab`, hauteur 2. $m \ge 3$ : racine $w$ à $m \ge 3$ enfants (les arbres de hauteur 1 des blocs `ab`), règle 3 licite car $\varphi(ab) = M_{1,1}$ idempotent ; hauteur $1 + 1 = 2$. Donc :

$$\boxed{\text{hauteur} \le 2 \text{ pour tout mot de } (ab)^+}$$

### Q22
> [!INDICATION]
> Si $A = M_{i,j}$ et $B = M_{k,\ell}$, poser $M_{A,B} = M_{i,\ell}$ (ligne de $A$, colonne de $B$). Vérifier $AB$ et $AxB$ (distinguer $x = 0_n$ et $x = M_{p,q}$) avec la règle (2).

> [!INDICATION]
> Pour l'idempotence : $BA \neq 0_n$ force quoi, sur les indices de $A = M_{i,j}$ et $B = M_{k,\ell}$ ? Relier à Q19.

#### Solution
Si $A = 0_n$ ou $B = 0_n$, on pose $M_{A,B} = 0_n$ et tout vaut $0_n$. Sinon $A = M_{i,j}$, $B = M_{k,\ell}$, et on pose $M_{A,B} = M_{i,\ell}$ (ne dépend que de $A$ et $B$). Par (2) : $AB = M_{i,\ell}$ si $j = k$, $0_n$ sinon — dans les deux cas $AB \in \{0_n, M_{A,B}\}$. Pour $x = M_{p,q}$ : $AxB = M_{i,j}M_{p,q}M_{k,\ell}$ vaut $M_{i,\ell}$ si $j = p$ et $q = k$, $0_n$ sinon ; si $x = 0_n$, $AxB = 0_n$. Donc $AxB \in \{0_n, M_{A,B}\}$.

Si $BA \neq 0_n$ : $B A = M_{k,\ell}M_{i,j} \neq 0_n$ si et seulement si $\ell = i$, donc $M_{A,B} = M_{i,\ell} = M_{i,i}$, idempotent d'après Q19.

> [!METHODE]
> Q22 est le lemme technique central de la partie IV : « multiplier à gauche et à droite ne change pas la paire (ligne de gauche, colonne de droite) ». Il sert en Q23.

### Q23
> [!INDICATION]
> Réécrire $w = a \cdot (b u_1 a) \cdots (b u_k a) \cdot (b u_{k+1})$ et appliquer $\varphi$. Pourquoi chaque $\varphi(b u_i a)$ est-il non nul ?

> [!INDICATION]
> Appliquer Q22 à $A = \varphi(b)$, $B = \varphi(a)$, $x = \varphi(u_i)$ ; conclure que $\varphi(b u_i a) = M_{\varphi(b),\varphi(a)}$. Pour l'idempotence, utiliser la condition $BA \neq 0_n$ de Q22 : que vaut $\varphi(ab)$ ?

#### Solution
La factorisation $w = a(b u_1 a)\cdots(b u_k a)(b u_{k+1})$ donne $\varphi(w) = \varphi(a)\varphi(bu_1a)\cdots\varphi(bu_ka)\varphi(bu_{k+1})$. Dans $B_n$ un produit est nul dès qu'un facteur est nul ; comme $\varphi(w) \neq 0_n$, chaque $\varphi(b u_i a) \neq 0_n$. Par Q22 avec $A := \varphi(b)$, $B := \varphi(a)$, $x = \varphi(u_i)$ :

$$\varphi(b u_i a) = \varphi(b)\varphi(u_i)\varphi(a) \in \{0_n, M_{\varphi(b),\varphi(a)}\}$$

donc $\varphi(b u_i a) = M_{\varphi(b),\varphi(a)}$, indépendant de $u_i$. Enfin $\varphi(ab) = \varphi(a)\varphi(b) \neq 0_n$ (sinon $\varphi(w) = 0_n$), condition $BA \neq 0_n$ de Q22, donc $M_{\varphi(b),\varphi(a)}$ est idempotent :

$$\boxed{\varphi(b u_i a) = M_{\varphi(b),\varphi(a)} \text{ idempotent, indépendant de } u_i}$$

### Q24
> [!INDICATION]
> Construire, pour chaque $i$, un petit arbre de hauteur $2 + h_i$ pour le bloc $b u_i a$ (deux nœuds binaires au-dessus de $A_i$), puis fusionner les $k$ blocs (règle 3 si $k \ge 3$, car leurs images sont toutes l'idempotent $e$ de Q23), puis raccrocher le $a$ initial et le $b u_{k+1}$ final par deux nœuds binaires. Compter : chaque étage ajoute 1.

#### Solution
Avec $e = \varphi(b u_i a)$ (Q23) : pour chaque $i$, $Q_i$ = nœud `b u_i` (enfants : feuille `b`, $A_i$), puis $P_i$ = nœud `b u_i a` (enfants : $Q_i$, feuille `a`) ; $h(P_i) = 2 + h_i$ et $\varphi(P_i) = e$. Le nœud $M$ d'étiquette $(b u_1 a)\cdots(b u_k a)$ : si $k \ge 3$, règle 3 sur les $P_i$ (images toutes $= e$ idempotent), $h(M) = 3 + \max h_i$ ; si $k = 2$, règle 2, même hauteur ; si $k = 1$, $M = P_1$. Ensuite $S$ = nœud `b u_{k+1}` (enfants : feuille `b`, $A_{k+1}$), $h(S) = 1 + h_{k+1}$ ; $R$ = nœud `M · (b u_{k+1})` (règle 2), $h(R) \le 4 + \max h_i$ ; racine `a · R` $= w$ (règle 2), hauteur $\le 5 + \max h_i$. Schéma :

```text
              w
             / \
            a   R
               / \
              M   S = b u_{k+1}
             /|\   / \
          P1 P2 Pk b   A_{k+1}
          / \
         Q_i  a
         / \
        b   A_i
```

Le seul nœud à $\ge 3$ enfants est $M$ (si $k \ge 3$), licite car toutes les images des enfants valent $e$ idempotent ; tous les autres nœuds internes sont binaires. C'est bien un arbre de factorisation de $w$, de hauteur :

$$\boxed{\le 5 + \max(h_1, \dots, h_{k+1})}$$

### Q25
> [!INDICATION]
> Si $\varphi(w) \neq 0_n$, toutes les images des préfixes de $w$ sont non nulles (pourquoi ?) et de la forme $M_{r,c}$ avec un $r$ fixé (lequel ?). Donc $|P(w)| \le n$. Reprendre alors la récurrence de la partie III (Q13–Q17) : choisir $t = M_{r,c} \in P(w)$, décomposer aux occurrences de $t$, montrer que les blocs intermédiaires ont pour image $M_{c,c}$ (idempotent, Q19).

> [!INDICATION]
> Pour la décroissance de $|P|$ : utiliser que $\varphi(w[1..j]) = M_{r,c}\,\varphi(\text{bloc})$ détermine le bloc quand le produit est non nul ; les préfixes stricts des blocs intermédiaires s'envoient bijectivement sur des éléments de $P(w) \setminus \{t\}$.

#### Solution
Soit $w$ avec $\varphi(w) \neq 0_n$. Si un préfixe avait une image nulle, $\varphi(w) = \varphi(w[1..j])\varphi(w[j+1..|w|]) = 0_n$ : tous les préfixes ont une image non nulle. Si $\varphi(w[1]) = M_{r,s}$, alors $\varphi(w[1..j]) = M_{r,s}\varphi(w[2..j]) \neq 0_n$ est de la forme $M_{r,c_j}$. Donc $P(w) \subseteq \{M_{r,c}\}$, d'où $|P(w)| \le n$.

Récurrence H'(p) : « tout $w$ avec $\varphi(w) \neq 0_n$ et $|P(w)| \le p$ admet un arbre de hauteur $\le 3p$ ». H'(0) : $|w| = 1$, hauteur 0. Hérédité : $t = M_{r,c} \in P(w)$, indices $j_1 < \cdots < j_\ell$, $w = x v_1 \cdots v_{\ell-1} y$. Alors $M_{r,c} = M_{r,c}\,\varphi(v_i)$ ; comme $\varphi(v_i) \neq 0_n$, écrivons $\varphi(v_i) = M_{p,q}$ : la règle (2) impose $p = c$ et $M_{r,q} = M_{r,c}$ donne $q = c$, donc $\varphi(v_i) = M_{c,c}$ pour tout $i$ : valeur constante, idempotente (Q19). De plus $|P(x)| < |P(w)|$ ($t \notin P(x)$), $|P(v_i)| < |P(w)|$ et $|P(y)| < |P(w)|$ (mêmes arguments qu'en Q15–Q16, en remplaçant la translation de $\mathbb{Z}/k\mathbb{Z}$ par l'unicité du chaînage : $\varphi(w[1..j]) = M_{r,c}\varphi(\text{bloc}) = M_{r,c'}$ détermine $\varphi(\text{bloc}) = M_{c,c'}$, et $c' \neq c$). Par H'($p-1$) et la construction de Q17, $w$ a un arbre de hauteur $\le 3p$.

Conclusion : tout $w$ avec $\varphi(w) \neq 0_n$ a $|P(w)| \le n$, donc un arbre de hauteur :

$$\boxed{\le 3n =: C}$$

$C = 3n$ ne dépend que des données fixées (le semi-groupe $B_n$ et $\varphi$), pas de $w$. C'est le théorème 1 pour $B_n$.

> [!METHODE]
> L'argument « valeurs de préfixes + pigeonhole » est la version générale de la preuve de la partie III : dans un semi-groupe fini, si $\varphi(w)$ est inversible à gauche (ici non nul dans $B_n$), les valeurs des préfixes sont peu nombreuses et une valeur répétée fournit un bloc d'image idempotente.

## Partie V — Recherche infixe

Cette partie applique les forêts de factorisation à un problème de requêtes. **Rappel de cours** : un AFD $A = (Q, q_0, \delta, F)$ reconnaît $L$ ; $\delta^*$ est l'extension aux mots, avec $\delta^*(q, uv) = \delta^*(\delta^*(q,u), v)$ ; $w \in L \iff \delta^*(q_0, w) \in F$. Le lemme 1 donne un semi-groupe fini $(S, \cdot)$, $F \subseteq S$ et $\varphi : \Sigma^+ \to S$ avec $\varphi^{-1}(F) = L$. Le théorème 1 donne pour chaque $w$ un arbre $T_w$ de hauteur $\le 3|S|$ calculable en $O(|w|)$.

### Q26
> [!INDICATION]
> (L'énoncé écrit « calcule $w$ » ; il s'agit de la table $T_w$.) Remplir $T_w[q,i,j]$ par longueur de facteur croissante : $T_w[q,i,i] = \delta(q, w[i])$, puis $T_w[q,i,j] = \delta(T_w[q,i,j-1], w[j])$. Compter : combien de triplets $(q,i,j)$ ?

#### Solution
```python
def calcule_T(w, Q, delta):
    n = len(w)
    T = {}                                   # T[q, i, j] = delta*(q, w[i..j])
    for i in range(1, n + 1):
        for q in Q:
            T[q, i, i] = delta(q, w[i])
    for l in range(2, n + 1):
        for i in range(1, n - l + 2):
            j = i + l - 1
            for q in Q:
                T[q, i, j] = delta(T[q, i, j - 1], w[j])
    return T
```

Correction par récurrence sur $\ell = j-i+1$ : $T[q,i,j] = \delta^*(q, w[i..j])$. Complexité : $\sum_{\ell=1}^n (n-\ell+1)|Q| = |Q|n(n+1)/2$ :

$$\boxed{O(|Q| \cdot |w|^2)}$$

### Q27
> [!INDICATION]
> Calculer $T_w$ (Q26), puis répondre à chaque requête $(i_k, j_k)$ par le test $T_w[q_0, i_k, j_k] \in F$. Justifier ce test par la définition de $L(A)$.

#### Solution
```python
def recherche_infixe_naive(w, I, Q, q0, delta, F):
    T = calcule_T(w, Q, delta)
    b = []
    for (i, j) in I:
        b.append(OUI if T[q0, i, j] in F else NON)
    return b
```

Correction : $T[q_0,i,j] = \delta^*(q_0, w[i..j])$, et $w[i..j] \in L \iff \delta^*(q_0, w[i..j]) \in F$. Complexité : $O(|Q||w|^2)$ puis $O(n)$ :

$$\boxed{O(|Q| \cdot |w|^2 + n)}$$

### Q28
> [!INDICATION]
> Relire l'exemple 12 : $e$ correspond au facteur $w[1..2] = ab$, $f$ à $w[3..3] = a$, $g$ à $w[1..1]$, $h$ à $w[2..2]$. Utiliser $\Psi_a$ et la définition de `EnfantIndice`.

#### Solution
$\mathrm{Val}(e) = \Psi_a(ab) = 1$ ; $\mathrm{Val}(f) = \Psi_a(a) = 1$ ; $\mathrm{Indices}(g) = (1,1)$ ; $\mathrm{Indices}(h) = (2,2)$ ; $\mathrm{EnfantIndice}(e, 1) = 1$ ; $\mathrm{EnfantIndice}(e, 2) = 2$.

### Q29
> [!INDICATION]
> Que vaut $\mathrm{Indices}(n) = (I,J)$ pour une feuille $n$ ? Quelles valeurs peuvent prendre $(i,j)$ avec $I \le i \le j \le J$ ? Quelle ligne de l'algorithme est alors atteinte ?

#### Solution
Une feuille correspond à une lettre : $\mathrm{Indices}(n) = (I, J)$ avec $I = J$. Pour $I \le i \le j \le J$, on a $i = j = I = J$, donc la ligne 3 ($i = I$ et $j = J$) est satisfaite et l'algorithme renvoie $\mathrm{Val}(n) = \varphi(w[I..J]) = \varphi(w[i..j])$. Donc $H_{R_w}(n)$ est vraie pour toute feuille $n$.

### Q30
> [!INDICATION]
> « Atteindre la ligne 13 » signifie que les lignes 3 et 7 ont échoué : $(i,j) \neq (I,J)$ et $\ell \neq r$. L'enfant $f = \mathrm{Enfant}(n,\ell)$ contient l'indice $i$ : quelles inégalités sur $\mathrm{Indices}(f) = (I_f, p)$ ? Appliquer l'hypothèse de récurrence $H_{R_w}(f)$ à $(i, p)$.

#### Solution
$f$ est l'enfant dont l'intervalle contient $i$ : $\mathrm{Indices}(f) = (I_f, p)$ avec $I_f \le i \le p \le J$. Par récurrence sur la hauteur, $H_{R_w}(f)$ est vraie, donc pour $(i, p)$ avec $I_f \le i \le p \le p$ :

$$\mathrm{CalculePhi}(f, i, p) = \varphi(w[i..p])$$

D'où, ligne 13 :

$$\boxed{v_f = \varphi(w[i..p])}$$

### Q31
> [!INDICATION]
> Ligne 18 atteinte : $\ell \neq r$ et $r \neq \ell+1$ (ligne 15 lue « $r = \ell+1$ »), donc $r \ge \ell+2$. Les enfants de $n$ forment une partition contiguë de $[I,J]$ : écrire $w[i..j] = w[i..p] \cdot w[p+1..q-1] \cdot w[q..j]$ et appliquer le morphisme $\varphi$. Le morceau central est la concaténation des enfants $\ell+1..r-1$.

#### Solution
Avec $p = J_\ell$ et $q = I_r$ :

$$w[i..j] = w[i..p] \cdot w[p+1..q-1] \cdot w[q..j]$$

et $w[p+1..q-1]$ est la concaténation des étiquettes des enfants $s = \ell+1, \dots, r-1$. Par morphisme :

$$\varphi(w[i..j]) = v_f \cdot \prod_{s=\ell+1}^{r-1} \mathrm{Val}(\mathrm{Enfant}(n, s)) \cdot v_g$$

avec $v_f = \varphi(w[i..p])$ (Q30) et $v_g = \varphi(w[q..j])$ (admis). La ligne 18 renvoie cette valeur (imprimée avec le seul facteur $\mathrm{Val}(\mathrm{Enfant}(n,\ell+1))$, ce qui est le produit complet quand $r = \ell+2$ ; en général le produit porte sur tous les enfants intermédiaires, comme l'indique le commentaire) :

$$\boxed{\text{ligne 18 : renvoi de } \varphi(w[i..j])}$$

> [!PIEGE]
> Ne pas oublier les enfants intermédiaires : si $r \ge \ell+3$, il y en a plusieurs, et la valeur de $w[i..j]$ est le produit de toutes leurs `Val`, pas seulement celle du premier.

### Q32
> [!INDICATION]
> Poser $C(h)$ = temps max d'un appel sur un nœud de hauteur $\le h$. Un appel fait $O(1)$ de travail plus au plus 2 appels récursifs (lignes 13–14) sur des enfants de hauteur $\le h-1$. Résoudre la récurrence.

#### Solution
$C(h) \le 2C(h-1) + O(1)$ et $C(0) = O(1)$, donc $C(h) = O(2^h)$. Pour la racine de $T_w$ (hauteur $h$) :

$$\boxed{\mathrm{CalculePhi}(\mathrm{Racine}(w), i, j) \text{ coûte } O(2^h)}$$

> [!METHODE]
> Un algorithme qui « descend en largeur » dans un arbre en faisant au plus 2 appels récursifs par nœud coûte $O(2^h)$ sur un arbre de hauteur $h$ : c'est le branchement binaire qui domine.

### Q33
> [!INDICATION]
> Le théorème 1 borne $h \le 3|S|$. Que devient $O(2^h)$ quand $S$ est fixé ?

#### Solution
$h \le 3|S|$, donc chaque appel coûte $O(2^{3|S|})$ : c'est une constante $A$ ne dépendant que de $S$, donc que de $L$ (via le lemme 1). Ainsi, $T_w$ étant donné, $\varphi(w[i..j])$ se calcule en temps $\le A$ pour tous $i, j$ :

$$\boxed{\text{temps } \le A \text{ par requête, avec } A = O(2^{3|S|})}$$

### Q34
> [!INDICATION]
> Algorithme : calculer $T_w = \mathrm{Racine}(w)$ en $O(|w|)$, puis pour chaque $(i_k, j_k) \in I$ tester si $\mathrm{CalculePhi}(T_w, i_k, j_k) \in F$. Justifier par $H_{R_w}$ et $\varphi^{-1}(F) = L$. Conclure sur la complexité totale.

#### Solution
```python
def recherche_infixe(w, I):          # L fixé : (S, ., F, phi) du lemme 1
    T = Racine(w)                    # O(|w|)
    b = []
    for (i, j) in I:
        b.append(OUI if CalculePhi(T, i, j) in F else NON)   # O(A), Q33
    return b
```

Correction : par $H_{R_w}$ à la racine, $\mathrm{CalculePhi}(T, i, j) = \varphi(w[i..j])$, et $w[i..j] \in L \iff \varphi(w[i..j]) \in F$. Complexité : $O(|w|) + |I| \cdot O(A) = O(|w| + |I|)$ car $A$ est une constante :

$$\boxed{\text{RECHERCHE-INFIXE}_L \text{ en temps } O(|w| + |I|)}$$

C'est le gain décisif des forêts de factorisation : la hauteur constante ($\le 3|S|$) rend chaque requête $O(1)$, contre $O(|w|^2)$ en naïf.

## Bilan

**Méthodes à retenir** :

- **Semi-groupes (I)** : unicité du neutre (Q1) ; dans $T(X)$ la loi compose à l'envers ($f \# g = g \circ f$) — c'est ce qui fait marcher le morphisme $\psi$ de Q5 via l'identité (1) ; $L = \psi^{-1}(F')$ (Q6–Q7) est le prototype du lemme 1 (langages réguliers = image réciproque par un morphisme vers un semi-groupe fini).
- **Arbres de factorisation (II)** : règle 2 (binaire) toujours licite, règle 3 ($\ge 3$ enfants) exige des images égales et idempotentes ; sur $\Psi_a$, 0 est idempotent, 1 ne l'est pas (Q8–Q10).
- **Preuve du théorème 1 pour un groupe (III)** : Q12 (division $\varphi(y) = \varphi(xy) - \varphi(x)$), Q14 (blocs intermédiaires de valeur 0), Q15–Q16 (décroissance stricte de $|P|$), puis la construction de Q17 — nœud d'idempotence sur les blocs intermédiaires + deux nœuds binaires — donne hauteur $\le 3p$, d'où $\le 3|S|$ (Q18).
- **Brandt (IV)** : idempotents = $0_n$ et $M_{i,i}$ (Q19) ; lemme $M_{A,B} = M_{i,\ell}$ (Q22) ; $\varphi(w) = M_{1,1} \iff w \in (ab)^+$, hauteur $\le 2$ (Q20–Q21) ; blocs $b u_i a$ d'image idempotente constante (Q23) ; arbre de hauteur $\le 5 + \max h_i$ (Q24) ; constante $C = 3n$ par pigeonhole sur les valeurs de préfixes, toutes de la forme $M_{r,c}$ quand $\varphi(w) \neq 0_n$ (Q25).
- **Recherche infixe (V)** : DP sur l'AFD, $T_w[q,i,j] = \delta^*(q, w[i..j])$ en $O(|Q||w|^2)$ (Q26–Q27) ; version efficace : `CalculePhi` descend dans l'arbre de factorisation, est correct par récurrence sur la hauteur ($H_{R_w}$, Q29–Q31) et coûte $O(2^h)$ (Q32), donc $O(1)$ par requête puisque $h \le 3|S|$ (Q33), d'où $O(|w| + |I|)$ au total (Q34).

**Pré-requis à revoir** : définitions des semi-groupes/morphismes et de $T(X)$ ; AFD, $\delta^*$, identité (1) ; langages réguliers et lemme 1 ; arithmétique modulaire ; produits de matrices élémentaires ; programmation dynamique et analyse de complexité d'une récursion arborescente.

**Questions classiques transposables** : Q1 (unicité du neutre), Q4 (parité par récurrence), Q5 (morphisme $\psi$ et ordre de $\#$), Q12–Q17 (récurrence sur $|P(w)|$ et construction d'arbre), Q22 (lemme $M_{A,B}$), Q25 (pigeonhole sur les valeurs de préfixes), Q26–Q27 (table $T_w$ et complexité), Q29–Q34 (correction et coût de `CalculePhi`, complexité finale $O(|w| + |I|)$).

**Limites de la source** : figures extraites en images (arbres des exemples 6, 7, 12 ; figure 1 de l'algorithme `CalculePhi`) — arbres redessinés en blocs texte, algorithme retranscrit ; coquilles apparentes du texte source traitées : Q26 (« calcule $w$ » lu « calcule $T_w$ »), figure 1 ligne 15 (lue « $r = \ell+1$ ») et ligne 18 (produit sur tous les enfants intermédiaires $\ell+1..r-1$). Voir la revue pour le détail.
