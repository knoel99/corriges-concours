# ENS MP-MPI — Informatique fondamentale 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3c6dc7e6d6e5b2ca4b4b4d9bd9e9ff2812486bde#diff-40d0f606e91a2c7f69728a457db7014499bbbb5bb72b1a89876086df40c2e0ca) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1bc4d74824de45a73a1c1e8e9b563cd95b4aa504#diff-40d0f606e91a2c7f69728a457db7014499bbbb5bb72b1a89876086df40c2e0ca) |

## Présentation du sujet

Épreuve d'informatique fondamentale (épreuve n° 10, ULSR) du concours ENS 2025, filière MP-MPI (vendredi 18 avril 2025, 14 h–18 h, durée 4 h, **calculatrices interdites**). Sujet de 12 pages, **34 questions** en cinq parties : les parties I et II sont à traiter en premier ; les parties III, IV et V sont indépendantes et peuvent être abordées dans n'importe quel ordre.

**Découpage et notions mobilisées** :

- **Partie I — Semi-groupes (Q1–Q7)** : définitions de base (élément neutre, idempotent, morphisme), le semi-groupe de transition $T(X)$ où la loi $\#$ compose dans l'ordre inverse de $\circ$, l'exemple fil rouge $\Psi_a : \{a,b\}^* \to (\mathbb{B}, \oplus)$ qui vaut la parité du nombre de $a$, et le lien automates finis–semi-groupes finis ($L = \psi^{-1}(F')$), prototype du lemme 1 (un langage est régulier ssi c'est l'image réciproque d'un sous-ensemble d'un semi-groupe fini par un morphisme). Notions du programme : structures algébriques, automates finis déterministes, langages réguliers.
- **Partie II — Forêts de factorisation (Q8–Q10)** : définition inductive des arbres de factorisation d'un mot pour un morphisme $\varphi : \Sigma^+ \to S$ ; la règle 2 (deux enfants) est inconditionnelle, la règle 3 (au moins trois enfants) exige que toutes les images $\varphi$ des enfants soient égales et idempotentes. Exemples sur $\Psi_a$. Énoncé du théorème 1 : si $S$ est fini, tout mot non vide admet un arbre de factorisation de hauteur $\le 3|S|$, calculable en temps linéaire.
- **Partie III — Cas des groupes (Q11–Q18)** : preuve de la borne de hauteur du théorème 1 pour $S = \mathbb{Z}/k\mathbb{Z}$ par récurrence sur $p = |P(w)|$ (nombre de valeurs des préfixes stricts) ; construction d'arbres de hauteur $\le 3p$. Notions : arithmétique modulaire, récurrence, arbres.
- **Partie IV — Semi-groupe de Brandt (Q19–Q25)** : étude de $\mathcal{B}_n = \{0_n\} \cup \{M_{i,j}\}$ avec la multiplication matricielle ; idempotents, cas $\varphi(a) = M_{1,2}$, $\varphi(b) = M_{2,1}$, décomposition d'un mot selon les occurrences d'un facteur $ab$, et borne de hauteur dépendant du seul alphabet pour les mots d'image non nulle. Notions : matrices, produits de matrices élémentaires.
- **Partie V — Recherche infixe (Q26–Q34)** : le problème $\text{RECHERCHE-INFIXE}_L$ (décider, pour une liste de paires $(i,j)$, si $w[i..j] \in L$) ; solution naïve en $O(|Q|\,|w|^2 + n)$ par programmation dynamique sur un AFD, puis solution en $O(|w| + |I|)$ grâce aux forêts de factorisation et à la descente `CalculePhi` dans l'arbre. Notions : complexité, récurrence sur la hauteur d'un arbre, programmation dynamique.

**Difficulté et gestion du temps** : 4 h pour 34 questions, soit environ 7 minutes par question en moyenne. Les parties I, II et V sont les plus abordables (Q1–Q7, Q8–Q10, Q26–Q28, Q32–Q34 sont quasiment immédiates) ; les parties III et IV demandent de bien comprendre la construction de Q17 et le rôle des valeurs de préfixes. **Questions à ne pas manquer** : Q1, Q4–Q7 (semi-groupes), Q8–Q10 (arbres), Q12–Q17 (récurrence), Q19–Q22 (Brandt), Q26–Q27, Q29–Q34 (complexité). En Q13 et Q29, partir des définitions pour initialiser les deux récurrences.

**Lecture du sujet.** La loi de $T(X)$, que le sujet imprime comme un point-virgule gras, est notée ici $\#$ : $f\#g=g\circ f$ (composition dans l'ordre de lecture). En Q26, le tableau $T_w$ est l'objet à calculer. En Q31, le test de la ligne 15 de la figure 1 est rectifié conformément au commentaire. La ligne 18 est conservée.

## Partie I — Semi-groupes

Cette partie manipule des définitions : neutre, idempotent, morphisme, et le semi-groupe de transition $T(X)$ où $f \# g = g \circ f$.

Un semi-groupe est un ensemble muni d'une loi interne associative ; un élément $e$ est neutre si $ey = ye = y$ pour tout $y$ ; $x$ est idempotent si $x^2 = x$ (tout neutre est idempotent, la réciproque est fausse).

Un morphisme $\varphi : (S,\cdot) \to (T,\star)$ vérifie $\varphi(x \cdot y) = \varphi(x) \star \varphi(y)$. Point d'attention sur $T(X)$ : l'ordre de composition est inversé par rapport à $\circ$.

### Q1
> [!INDICATION]
> Soient $e$ et $e'$ deux neutres. Exprimer $e \cdot e'$ de deux façons.

#### Solution
Soient $e$ et $e'$ deux éléments neutres.

Comme $e'$ est neutre, $e \cdot e' = e$ ; comme $e$ est neutre, $e \cdot e' = e'$. Donc $e = e'$ :

$$\boxed{\text{l'élément neutre, s'il existe, est unique}}$$

### Q2
> [!INDICATION]
> Pour « id est neutre » : écrire la définition de $f \# g = g \circ f$ avec $f = \mathrm{id}$ ou $g = \mathrm{id}$. Pour « g idempotent » : remarquer que $g$ est constante. Pour « g non neutre » : tester $g \# f$ et comparer à $f$.

#### Solution
Pour tout $s \in T(X)$ : $\mathrm{id} \# s = s \circ \mathrm{id} = s$ et $s \# \mathrm{id} = \mathrm{id} \circ s = s$, donc **id est neutre**.

$g$ est constante égale à $a$ : pour tout $x$, $g(g(x)) = g(x)$, donc $g \# g = g \circ g = g$ : **g est idempotent**.

$g \# f = f \circ g$, et $(f \circ g)(b) = f(g(b)) = f(a) = b$ alors que $f(b) = a$, donc $f \circ g \neq f$ : **g n'est pas neutre** (il suffit d'un contre-exemple).

### Q3
> [!INDICATION]
> Utiliser la Q2 pour les produits qui font intervenir l'identité. Où vont $a$ et $b$ après deux applications de $f$ ? D'où vient l'associativité ?

#### Solution
$\mathbb{B} = \{\mathrm{id}, f\}$ est stable pour $\#$. Pour tout $s\in \mathbb{B}$, $\mathrm{id}\#s = s\#\mathrm{id} = s$ et $f\#f = f \circ f = \mathrm{id}$. Table :

$$
\begin{array}{c|cc}
\# & \mathrm{id} & f\\ \hline
\mathrm{id} & \mathrm{id} & f\\
f & f & \mathrm{id}
\end{array}
$$

$\#$ est associative (restriction de la loi de $T(X)$) et $\mathrm{id} \in \mathbb{B}$ en est le neutre : **$(\mathbb{B}, \#)$ est un semi-groupe**.

Sa table est celle du OU exclusif $\oplus$ (id $\leftrightarrow$ 0, f $\leftrightarrow$ 1).

> [!METHODE]
> Pour montrer qu'un sous-ensemble $B$ d'un semi-groupe en est un sous-semi-groupe : stabilité de la loi + associativité héritée ; le neutre, s'il est dans $B$, en fait un sous-semi-groupe avec neutre.

### Q4
> [!INDICATION]
> Récurrence sur la longueur du mot : que vaut $\Psi_a(w\sigma)$ en fonction de $\Psi_a(w)$ selon que $\sigma = a$ ou $\sigma = b$ ?

> [!INDICATION]
> Comparer les effets de l'ajout de chaque lettre sur la parité du nombre de $a$ et sur $\Psi_a$.

#### Solution
Notons $N_a(w)$ le nombre de $a$ dans $w$. Procédons par récurrence sur $|w|$. Initialisation : $\Psi_a(\varepsilon) = 0 = N_a(\varepsilon) \bmod 2$.

Hérédité pour $w = w'\sigma$ : si $\sigma = a$, $\Psi_a(w) = \Psi_a(w') \oplus 1 \equiv N_a(w') + 1 \pmod 2$ ; si $\sigma = b$, $\Psi_a(w) = \Psi_a(w') \equiv N_a(w') \pmod 2$.

Donc $\Psi_a(w) \equiv N_a(w) \pmod 2$, d'où :

$$\boxed{\Psi_a(w) = 0 \iff w \text{ contient un nombre pair de } a}$$

### Q5
> [!INDICATION]
> Partir de $\psi(uv)(q) = \delta^*(q, uv)$ et utiliser l'identité (1) de l'énoncé. Attention à l'ordre : $f \# g = g \circ f$.

#### Solution
Pour $u, v \in \Sigma^*$ et $q \in Q$ :

$$
\begin{aligned}
\psi(uv)(q) &= \delta^*(q,uv)\\
             &= \delta^*(\delta^*(q,u),v)\\
             &= \psi(v)(\psi(u)(q))\\
             &= (\psi(u)\#\psi(v))(q)
\end{aligned}
$$

où la dernière égalité vient de $f \# g = g \circ f$. Donc $\psi(uv) = \psi(u) \# \psi(v)$ : **$\psi$ est un morphisme** (et $\psi(\varepsilon) = \mathrm{id}_Q$).

> [!PIEGE]
> L'ordre des transitions compte. Dans l'exemple 4, $g\#f$ est constante égale à $b$ tandis que $f\#g$ est constante égale à $a$.
> Lire $u$ puis $v$ revient à appliquer d'abord $\psi(u)$, puis $\psi(v)$.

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

Avec Q6 : $L = \psi^{-1}(F')$. Comme $T(Q)$ est fini, cela établit le sens direct du lemme 1 (tout langage régulier est de cette forme).

## Partie II — Forêts de factorisation

Cette partie introduit les arbres de factorisation. **Rappel de cours / lecture de la définition** : un arbre de factorisation d'un mot $w \in \Sigma^+$ pour $\varphi : \Sigma^+ \to S$ est un arbre étiqueté par des mots, où une feuille est une lettre (règle 1), un nœud à **2 enfants** est toujours autorisé et son étiquette est la concaténation (règle 2), et un nœud à **$n \ge 3$ enfants** n'est autorisé que si toutes les images $\varphi$ des étiquettes des enfants sont égales et idempotentes (règle 3, dite de l'idempotence). L'ordre des enfants compte. La hauteur d'une feuille est 0.

### Q8
> [!INDICATION]
> L'exemple 6 utilisait trois enfants à la racine. Comment changer ce nombre en respectant l'ordre des lettres ?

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
> Les découpages binaires sont toujours autorisés. Pour garantir une hauteur au plus $\lceil\log_2 |w|\rceil$, partager chaque bloc en deux parties de longueurs aussi proches que possible. Des découpages qui isolent toujours la première lettre donnent une hauteur $|w|-1$.

### Q9
> [!INDICATION]
> Les trois lettres ne peuvent pas être les enfants directs de la racine. Comment appliquer deux fois la règle 2 ?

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
> Quelle est la plus petite longueur possible pour un bloc non vide d'image idempotente ? Comparer la somme des longueurs à 6.

#### Solution
On regroupe en trois blocs $aa$ (règle 3 à la racine, $n = 3 \ge 3$, toutes les images $\Psi_a(aa) = 0$ égales et idempotentes) :

```text
            aaaaaa/0
                |
      =====================
      |         |         |
    aa/0      aa/0      aa/0
    /  \      /  \      /  \
  a/1  a/1  a/1  a/1  a/1  a/1
```

Chaque bloc $aa/0$ a deux enfants feuilles $a/1$ (règle 2). Hauteur 2. ($\Psi_a(aaaaaa) = 0$.)

> [!PIEGE]
> On ne peut pas appliquer la règle 3 directement aux six lettres $a$ : $\Psi_a(a) = 1$ n'est pas idempotent. Il faut d'abord regrouper par deux.

## Partie III — Cas des groupes

Cette partie établit la borne de hauteur du théorème 1 pour $S = \mathbb{Z}/k\mathbb{Z}$. Dans $\mathbb{Z}/k\mathbb{Z}$, $0$ est le seul idempotent ; $P(w)$ est l'ensemble des valeurs $\varphi(w[1..j])$ des préfixes stricts ($1 \le j \le |w|-1$).

**Idée directrice** : si une valeur $t$ apparaît plusieurs fois parmi les préfixes, les blocs entre deux occurrences successives de $t$ ont pour image $0$ (idempotent), ce qui permet de les fusionner par la règle 3 dès qu'il y en a au moins trois ; le nombre de valeurs de préfixes diminue strictement, d'où une récurrence sur $p = |P(w)|$.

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
Si $|P(w)| \le 0$, alors $P(w) = \varnothing$, ce qui impose $|w| = 1$ (si $|w| \ge 2$, $w[1]$ serait un préfixe strict non vide de $w$).

Donc $w = \sigma$ est une lettre et l'arbre réduit à une racine étiquetée $\sigma$ (règle 1) convient, de hauteur $0 \le 3 \times 0$. **H(0) est vraie.**

### Q14
> [!INDICATION]
> Écrire $w[1..j_{i+1}] = w[1..j_i] \cdot v_i$, appliquer $\varphi$, et utiliser que les deux préfixes ont la valeur $t$.

#### Solution
Par morphisme :

$$\varphi(w[1..j_{i+1}]) = \varphi(w[1..j_i]) + \varphi(v_i)$$

Les deux préfixes $w[1..j_i]$ et $w[1..j_{i+1}]$ ont pour image $t$. En retranchant $t$ dans le groupe, on obtient

$$\boxed{\varphi(v_i) = 0}$$

### Q15
> [!INDICATION]
> Montrer $P(x) \subseteq P(w)$, puis que $t \notin P(x)$ grâce au choix de $j_1$ comme plus petit indice de valeur $t$.

#### Solution
Tout préfixe strict de $x = w[1..j_1]$ est un $w[1..j]$ avec $j < j_1 \le |w|-1$, donc un préfixe strict de $w$ : $P(x) \subseteq P(w)$.

De plus $t \notin P(x)$ car $j_1$ est le **plus petit** indice de valeur $t$. Donc :

$$\boxed{|P(x)| \le |P(w)| - 1 < |P(w)|}$$

### Q16
> [!INDICATION]
> Utiliser Q12 pour exprimer l'image d'un préfixe strict de $v_i$ en fonction d'une valeur de préfixe de $w$ ; la translation $z \mapsto z - t$ conserve les cardinaux.

> [!INDICATION]
> Avant la translation, quelle valeur de $P(w)$ ne peut pas apparaître parmi les $\varphi(w[1..j])$ pour $j_i<j<j_{i+1}$ ?

#### Solution
Les préfixes stricts de $v_i = w[j_i+1..j_{i+1}]$ sont les $w[j_i+1..j]$, $j_i < j < j_{i+1}$, et par Q12 :

$$\varphi(w[j_i+1..j]) = \varphi(w[1..j]) - t$$

La translation $z \mapsto z - t$ est une bijection de $\mathbb{Z}/k\mathbb{Z}$, donc $|P(v_i)|$ égale le nombre de valeurs $\varphi(w[1..j])$ pour $j_i < j < j_{i+1}$.

Ce sont des éléments de $P(w)$ tous différents de $t$ (prochain indice de valeur $t$ : $j_{i+1}$). Comme $t \in P(w)$ :

$$\boxed{|P(v_i)| \le |P(w)| - 1 < |P(w)|}$$

### Q17
> [!INDICATION]
> Si $P(w)=\varnothing$, conclure par $H(p-1)$. Sinon, choisir $t\in P(w)$ et décomposer $w=xv_1\cdots v_{\ell-1}y$. Comment regrouper les $v_i$ en utilisant Q14 ?

> [!INDICATION]
> Distinguer les cas où il y a zéro, un, deux ou au moins trois blocs intermédiaires. À la hauteur fournie par $H(p-1)$, combien de niveaux faut-il ajouter pour ces blocs, puis pour rattacher les deux extrémités ?

#### Solution
Soit $w$ avec $|P(w)| \le p$. Si $P(w) = \varnothing$, H($p-1$) donne hauteur $\le 3(p-1) \le 3p$.

Sinon, soit $t \in P(w)$ et $j_1 < \cdots < j_\ell$ les indices des préfixes **stricts** de valeur $t$. On a donc $j_\ell<|w|$ même si $\varphi(w)=t$. On écrit $w = x v_1 \cdots v_{\ell-1} y$.

Par Q14, $\varphi(v_i) = 0$ (idempotent) ; par Q15, Q16 et l'admis sur $y$, $|P(x)|, |P(v_i)|, |P(y)| \le p-1$.

Par H($p-1$) chacun admet un arbre de hauteur $\le 3(p-1)$.

Supposons d'abord $\ell\ge 2$.

- Nœud $m$ d'étiquette $v_1 \cdots v_{\ell-1}$ : si $\ell-1 \ge 3$, règle 3 (toutes les valeurs $\varphi(v_i) = 0$ égales et idempotentes).
  Si $\ell-1 = 2$, règle 2 ; si $\ell-1 = 1$, $m$ est l'arbre de $v_1$. Hauteur $h(m) \le 1 + 3(p-1) = 3p-2$.
- Nœud d'étiquette $u=x \cdot (v_1 \cdots v_{\ell-1})$ (règle 2) : $h(u) \le 1 + \max(3(p-1), 3p-2) = 3p-1$.
- Racine $w = u \cdot y$ (règle 2) : $h(w) \le 1 + \max(3p-1, 3(p-1)) = 3p$.

Si $\ell = 1$ : $w = xy$ (règle 2), $h(w) \le 1 + 3(p-1) = 3p-2 \le 3p$. **H(p) est vraie.**

> [!METHODE]
> Construction-clé à retenir : pour fusionner des blocs de même valeur idempotente $e$, on crée un nœud à au moins trois enfants (règle 3) ; pour raccrocher les bouts restants, des nœuds binaires (règle 2, toujours licite). Chaque « étage » de cette construction ajoute au plus 1 à la hauteur, et la récurrence sur $|P|$ ajoute au plus 3 par unité de $p$.

### Q18
> [!INDICATION]
> Borner $|P(w)|$ par $|S| = k$ et appliquer H($k$).

#### Solution
$P(w) \subseteq \mathbb{Z}/k\mathbb{Z}$ donc $|P(w)| \le k = |S|$. Par Q13 et Q17, tout $w \in \Sigma^+$ admet un arbre de factorisation de hauteur :

$$\boxed{\le 3k = 3|S|}$$

On a établi la borne de hauteur du théorème 1 pour les groupes cycliques considérés ici. La Q18 ne demande pas d'étudier le temps de construction.

## Partie IV — Semi-groupe de Brandt

Cette partie cherche une borne de hauteur pour les mots d'image non nulle dans le semi-groupe de Brandt. L'énoncé définit $\mathcal{B}_n = \{0_n\} \cup \{M_{i,j}\}$ avec la multiplication matricielle ; $M_{i,j}$ a un 1 en position $(i,j)$ et des 0 ailleurs ; la règle (2) dit $M_{i,j} M_{k,\ell} = M_{i,\ell}$ si $j = k$, $0_n$ sinon.

Conséquence : $0_n$ est absorbant, et un produit de matrices de $\mathcal{B}_n$ est non nul seulement si les indices se chaînent. **Astuce utile** : si $\varphi(w) \neq 0_n$, toutes les images des préfixes non vides de $w$ sont non nulles et partagent la même ligne.

### Q19
> [!INDICATION]
> Calculer $x^2$ séparément pour $x = 0_n$, $x = M_{i,i}$ et $x = M_{i,j}$ avec $i \neq j$, en utilisant la règle (2).

#### Solution
- $0_n^2 = 0_n$ : idempotent ;
- $M_{i,i}^2 = M_{i,i}$ (règle (2) avec $j = k = i$) : idempotent ;
- $M_{i,j}^2 = 0_n \neq M_{i,j}$ si $i \neq j$ : non idempotent.

$$\boxed{\{x\in \mathcal{B}_n\mid x^2=x\}=\{0_n\}\cup\{M_{i,i}\mid i\in\{1,\ldots,n\}\}}$$

### Q20
> [!INDICATION]
> Calculer d'abord les produits de deux lettres : $M_{1,2}M_{2,1}$, $M_{2,1}M_{1,2}$, $M_{1,2}^2$, $M_{2,1}^2$. Puis distinguer selon que $w$ contient deux lettres consécutives égales ou non.

> [!INDICATION]
> Si $w$ alterne, il est de la forme $(ab)^m$, $(ba)^m$, $a(ba)^m$ ou $b(ab)^m$ ; calculer $\varphi(w)$ dans chaque cas par récurrence.

#### Solution
On a $M_{1,2}M_{2,1} = M_{1,1}$, $M_{2,1}M_{1,2} = M_{2,2}$, $M_{1,2}^2 = M_{2,1}^2 = 0_2$.

Si $w$ a deux lettres consécutives égales, $\varphi(w)$ contient un facteur $0_2$, donc $\varphi(w) = 0_2$.

Pour les deux mots d'une lettre, les images sont $M_{1,2}$ et $M_{2,1}$ par définition. Si $w$ est alterné et de longueur au moins deux, on distingue quatre cas avec $m\ge 1$. Les matrices diagonales obtenues en groupant les lettres par paires sont idempotentes (Q19).

- $w=(ab)^m$ donne $\varphi(w)=M_{1,1}^m=M_{1,1}$.
- $w=(ba)^m$ donne $\varphi(w)=M_{2,2}^m=M_{2,2}$.
- $w=a(ba)^m$ donne $\varphi(w)=M_{1,2}M_{2,2}=M_{1,2}$.
- $w=b(ab)^m$ donne $\varphi(w)=M_{2,1}M_{1,1}=M_{2,1}$.

On obtient donc

$$\boxed{\varphi(w) = M_{1,1} \iff w \in (ab)^+}$$

### Q21
> [!INDICATION]
> Utiliser les blocs $ab$ de Q20. Quelle est leur image commune ? Distinguer les cas $m=1$, $m=2$ et $m\ge 3$ pour choisir la règle applicable.

#### Solution
$m = 1$ : arbre `ab` à deux enfants `a`, `b`, hauteur 1.

$m = 2$ : racine `abab` à deux enfants `ab`, hauteur 2.

$m \ge 3$ : racine $w$ à $m \ge 3$ enfants (les arbres de hauteur 1 des blocs `ab`), règle 3 licite car $\varphi(ab) = M_{1,1}$ idempotent ; hauteur $1 + 1 = 2$. Donc :

$$\boxed{\text{hauteur} \le 2 \text{ pour tout mot de } (ab)^+}$$

### Q22
> [!INDICATION]
> Pour $A = M_{i,j}$ et $B = M_{k,\ell}$, quels indices peuvent subsister dans un produit non nul $AB$ ou $AxB$ ? Penser aussi aux matrices nulles.

> [!INDICATION]
> Pour l'idempotence : $BA \neq 0_n$ force quoi, sur les indices de $A = M_{i,j}$ et $B = M_{k,\ell}$ ? Relier à Q19.

#### Solution
Si $A = 0_n$ ou $B = 0_n$, on pose $M_{A,B} = 0_n$ et tout vaut $0_n$.

Sinon $A = M_{i,j}$, $B = M_{k,\ell}$, et on pose $M_{A,B} = M_{i,\ell}$ (ne dépend que de $A$ et $B$).

Par (2) : $AB = M_{i,\ell}$ si $j = k$, $0_n$ sinon — dans les deux cas $AB \in \{0_n, M_{A,B}\}$.

Pour $x = M_{p,q}$ : $AxB = M_{i,j}M_{p,q}M_{k,\ell}$ vaut $M_{i,\ell}$ si $j = p$ et $q = k$, $0_n$ sinon.

Si $x = 0_n$, $AxB = 0_n$. Donc $AxB \in \{0_n, M_{A,B}\}$.

Si $BA \neq 0_n$, alors $A$ et $B$ sont non nulles ($0_n$ est absorbant), donc de la forme précédente.

Or $B A = M_{k,\ell}M_{i,j} \neq 0_n$ si et seulement si $\ell = i$, donc $M_{A,B} = M_{i,\ell} = M_{i,i}$, idempotent d'après Q19.

> [!METHODE]
> Lorsque le produit est non nul, sa ligne est imposée par la matrice de gauche et sa colonne par celle de droite. C'est cette condition de non-nullité qu'il faudra vérifier en Q23.

### Q23
> [!INDICATION]
> Réécrire $w = a \cdot (b u_1 a) \cdots (b u_k a) \cdot (b u_{k+1})$ et appliquer $\varphi$. Pourquoi chaque $\varphi(b u_i a)$ est-il non nul ?

> [!INDICATION]
> Appliquer Q22 avec $A=\varphi(b)$ et $B=\varphi(a)$. Lequel des produits $AB$ et $AxB$ utiliser lorsque $u_i$ est vide ?
> Quel facteur de $w$ garantit que $BA$ est non nul ?

#### Solution
La factorisation $w = a(b u_1 a)\cdots(b u_k a)(b u_{k+1})$ donne $\varphi(w) = \varphi(a)\varphi(bu_1a)\cdots\varphi(bu_ka)\varphi(bu_{k+1})$.

Dans $\mathcal{B}_n$ un produit est nul dès qu'un facteur est nul ; comme $\varphi(w) \neq 0_n$, chaque $\varphi(b u_i a) \neq 0_n$. Posons $A=\varphi(b)$ et $B=\varphi(a)$.

La Q22 s'applique dans les deux cas, sans avoir à définir $\varphi(\varepsilon)$.

$$
\varphi(bu_i a)=
\begin{cases}
AB & \text{si } u_i=\varepsilon,\\
A\,\varphi(u_i)\,B & \text{si } u_i\ne\varepsilon.
\end{cases}
$$

Dans les deux cas, le produit appartient à $\{0_n,M_{A,B}\}$.

Donc $\varphi(b u_i a) = M_{\varphi(b),\varphi(a)}$, indépendant de $u_i$.

Enfin $\varphi(ab) = \varphi(a)\varphi(b) \neq 0_n$ (sinon $\varphi(w) = 0_n$), condition $BA \neq 0_n$ de Q22, donc $M_{\varphi(b),\varphi(a)}$ est idempotent :

$$\boxed{\varphi(b u_i a) = M_{\varphi(b),\varphi(a)} \text{ idempotent, indépendant de } u_i}$$

### Q24
> [!INDICATION]
> Repartir de la factorisation de Q23. Comment adjoindre les lettres $b$ et $a$ à chaque arbre $A_i$ pour $1\le i\le k$ ? Quelle règle permet ensuite de regrouper les blocs obtenus ?

> [!INDICATION]
> Distinguer $k=1$, $k=2$ et $k\ge 3$. Après le regroupement, quels morceaux restent à placer à gauche et à droite ? Compter les niveaux ajoutés sur chaque chemin.

#### Solution
Posons $H=\max_{1\le i\le k+1} h_i$. Pour $1\le i\le k$, on construit $Q_i$ d'étiquette $b u_i$ avec la feuille $b$ et l'arbre $A_i$ comme enfants.

Puis on construit $P_i$ d'étiquette $b u_i a$ avec $Q_i$ et la feuille $a$ comme enfants. Ces deux nœuds sont binaires, donc $h(P_i)=2+h_i$.

Regroupons les $P_i$ dans l'ordre en un arbre $M$. Si $k\ge 3$, la Q23 garantit que les images $\varphi(bu_i a)$ valent toutes le même idempotent $e$, donc la règle 3 s'applique. Si $k=2$, on utilise la règle 2.

Dans ces deux cas, $h(M)=3+\max_{1\le i\le k} h_i\le 3+H$. Si $k=1$, on garde $M=P_1$, de hauteur $2+h_1$.

La feuille $b$ et $A_{k+1}$ forment l'arbre $S$ d'étiquette $b u_{k+1}$ et de hauteur $1+h_{k+1}$.

Le nœud binaire $R$ d'enfants $M$ et $S$ a donc une hauteur au plus $4+H$.

La racine d'enfants $a$ et $R$ reconstitue $w$ en ajoutant un dernier niveau.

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
> [!INDICATION]
> Comme en partie III, compter les images des préfixes stricts. Dans un produit non nul de matrices élémentaires, de quelles lettres dépendent la ligne et la colonne de l'unique coefficient non nul ?

> [!INDICATION]
> Pour reprendre Q17, étudier les solutions $X\in \mathcal{B}_n$ de $M_{r,c}X=M_{r,c'}$. Que se passe-t-il si $c'=c$ ? Et pour les préfixes situés entre deux occurrences de la même valeur ?

#### Solution
Soit $w$ tel que $\varphi(w)\ne 0_n$. Tout facteur non vide a une image non nulle, car $0_n$ est absorbant. Notons $P(w)$ l'ensemble des images de ses préfixes stricts non vides, comme en partie III.

D'après (2), l'image d'un tel préfixe est une matrice $M_{r,c}$ dont la ligne $r$ est déterminée par la première lettre de $w$ et la colonne $c$ par la dernière lettre du préfixe. C'est aussi vrai pour un préfixe d'une lettre. Il y a donc au plus une colonne par lettre de $\Sigma$, d'où

$$|P(w)|\le \min(n,|\Sigma|).$$

Montrons par récurrence la propriété $H'(p)$ analogue à celle de la partie III, adaptée aux mots d'image non nulle. Si $|P(w)|\le p$, nous cherchons un arbre de hauteur au plus $3p$. Lorsque $P(w)$ est vide, $w$ est une lettre et la hauteur vaut 0. Cela couvre l'initialisation $p=0$.

Supposons $p\ge 1$, $H'(p-1)$ vraie et $1\le |P(w)|\le p$. Choisissons $t=M_{r,c}\in P(w)$. Comme en Q17, coupons $w=xv_1\cdots v_{\ell-1}y$ après chaque préfixe strict de valeur $t$.

La règle (2) donne le fait utile pour cette récurrence. Pour $X\in \mathcal{B}_n$, un produit non nul de la forme suivante détermine $X$.

$$
\begin{aligned}
& M_{r,c}X=M_{r,c'}\\
& \quad\Longrightarrow X=M_{c,c'}.
\end{aligned}
$$

En effet, la ligne de $X$ doit être $c$ pour que le produit soit non nul, puis sa colonne doit être $c'$.

- Entre deux coupures successives, $M_{r,c}\varphi(v_i)=M_{r,c}$. Ainsi, les $\varphi(v_i)$ valent toutes $M_{c,c}$, idempotent d'après Q19.
- Avant la première coupure, $P(x)\subseteq P(w)\setminus\{t\}$ comme en Q15.
- Soit $z$ un préfixe strict non vide de $v_i$ ou de $y$. Le préfixe de $w$ qui s'arrête à la fin de $z$ a pour image $M_{r,c}\varphi(z)$.
  Celle-ci appartient à $P(w)\setminus\{t\}$, car on est strictement entre deux coupures ou après la dernière. L'implication précédente montre que deux images distinctes de tels $z$ donnent deux images distinctes de préfixes de $w$.

Ainsi, chacun des blocs est d'image non nulle et possède au plus $p-1$ valeurs de préfixes stricts. Par $H'(p-1)$ il admet un arbre de hauteur au plus $3(p-1)$. Reprenons exactement les cas de Q17 pour assembler ces arbres, avec l'idempotent $M_{c,c}$ à la place de $0$. On ajoute au plus trois niveaux, d'où $H'(p)$.

En appliquant $H'(|\Sigma|)$, on obtient une borne indépendante de $n$, de $\varphi$ et de $w$.

$$\boxed{C=3|\Sigma|}$$

> [!METHODE]
> On peut aussi suivre directement la Q24. Notons $d(w)$ le nombre de facteurs distincts de longueur deux. Dans la décomposition (3), chaque $u_i$ non vide est un facteur de $w$ qui ne contient pas $ab$, même si $a=b$. Ainsi $d(u_i)\le d(w)-1$.
>
> Une récurrence sur $d(w)$ donne une hauteur au plus $5d(w)$. Pour $d(w)=0$, le mot est une lettre. Sinon, on applique la Q24 et les cas admis juste après, avec $h_i=0$ si $u_i$ est vide et $h_i\le 5(d(w)-1)$ sinon.
> Comme $d(w)\le|\Sigma|^2$, la constante $5|\Sigma|^2$ convient également.

## Partie V — Recherche infixe

Cette partie applique les forêts de factorisation à un problème de requêtes. **Rappel de cours** : un AFD $A = (Q, q_0, \delta, F)$ reconnaît $L$ ; $\delta^*$ est l'extension aux mots, avec $\delta^*(q, uv) = \delta^*(\delta^*(q,u), v)$ ; $w \in L \iff \delta^*(q_0, w) \in F$.

Le lemme 1 donne un semi-groupe fini $(S, \cdot)$, $F \subseteq S$ et $\varphi : \Sigma^+ \to S$ avec $\varphi^{-1}(F) = L$.

Le théorème 1 donne pour chaque $w$ un arbre $T_w$ de hauteur $\le 3|S|$ calculable en $O(|w|)$.

### Q26
> [!INDICATION]
> L'énoncé écrit « calcule $w$ ». La table $T_w$ vient d'être définie. Comment obtenir la case associée à $w[i..j]$ si l'on connaît l'état atteint juste avant la lecture de la dernière lettre ?

#### Solution
On calcule $T_w$ par longueur croissante. On numérote les états de $0$ à $|Q|-1$. Pour que les requêtes utilisent directement les indices du sujet, on laisse inutilisés la ligne et la colonne d'indice 0 dans chaque tableau. Seule la lecture d'une lettre demande de décaler son indice d'une unité en Python.

```python
def calcule_T(w, Q, delta):
    n = len(w)
    T = [[[None] * (n + 1) for _ in range(n + 1)] for _ in Q]
    for i in range(1, n + 1):
        for q in Q:
            T[q][i][i] = delta(q, w[i - 1])
    for l in range(2, n + 1):
        for i in range(1, n - l + 2):
            j = i + l - 1
            for q in Q:
                T[q][i][j] = delta(T[q][i][j - 1], w[j - 1])
    return T
```

Pour $\ell=1$, la diagonale contient $\delta(q,w[i])$, l'état atteint après la lecture de la seule lettre du facteur. Pour $\ell=j-i+1>1$, supposons les cases de longueur $\ell-1$ correctes. La transition effectuée par la boucle donne bien l'état voulu, car

$$\delta^*(q,w[i..j])=\delta\bigl(\delta^*(q,w[i..j-1]),w[j]\bigr).$$

En posant $m=|w|$, il y a $m-\ell+1$ facteurs de longueur $\ell$ comptés avec leurs positions. Le nombre de transitions est donc

$$\sum_{\ell=1}^m (m-\ell+1)|Q| = |Q|\,m(m+1)/2.$$

Les accès au tableau se font en temps constant. En incluant l'initialisation de ses $|Q|(m+1)^2$ cases, on obtient la complexité demandée.

$$\boxed{O(|Q| \cdot |w|^2)}$$

### Q27
> [!INDICATION]
> Pour lire un facteur indépendamment des lettres qui le précèdent, à partir de quel état faut-il consulter la table de Q26 ?

#### Solution
```python
def recherche_infixe_naive(w, I, Q, q0, delta, F):
    T = calcule_T(w, Q, delta)
    b = []
    for (i, j) in I:
        b.append("OUI" if T[q0][i][j] in F else "NON")
    return b
```

Correction : $T[q_0,i,j] = \delta^*(q_0, w[i..j])$, et $w[i..j] \in L \iff \delta^*(q_0, w[i..j]) \in F$. L'accès à la table et le test d'appartenance à $F$ fixé coûtent chacun un temps constant. On obtient donc $O(|Q||w|^2)$ puis $O(n)$ :

$$\boxed{O(|Q| \cdot |w|^2 + n)}$$

### Q28
> [!INDICATION]
> Lire les flèches du schéma de l'exemple 12. Distinguer la position d'une feuille dans le mot du rang de cette feuille parmi les enfants de son parent.

#### Solution
$\mathrm{Val}(e) = \Psi_a(ab) = 1$ ; $\mathrm{Val}(f) = \Psi_a(a) = 1$ ; $\mathrm{Indices}(g) = (1,1)$ ; $\mathrm{Indices}(h) = (2,2)$ ; $\mathrm{EnfantIndice}(e, 1) = 1$ ; $\mathrm{EnfantIndice}(e, 2) = 2$.

### Q29
> [!INDICATION]
> Que vaut $\mathrm{Indices}(n) = (I,J)$ pour une feuille $n$ ? Quelles valeurs peuvent prendre $(i,j)$ avec $I \le i \le j \le J$ ? Quelle ligne de l'algorithme est alors atteinte ?

#### Solution
Seule la règle 1 produit un nœud sans enfants, donc une feuille correspond à une lettre : $\mathrm{Indices}(n) = (I, J)$ avec $I = J$. Pour $I \le i \le j \le J$, on a $i = j = I = J$.

La ligne 3 ($i = I$ et $j = J$) est satisfaite et l'algorithme renvoie $\mathrm{Val}(n) = \varphi(w[I..J]) = \varphi(w[i..j])$. Donc $\mathrm{HR}_w(n)$ est vraie pour toute feuille $n$.

### Q30
> [!INDICATION]
> « Atteindre la ligne 13 » signifie que les lignes 3 et 7 ont échoué : $(i,j) \neq (I,J)$ et $\ell \neq r$.
> L'enfant $f = \mathrm{Enfant}(n,\ell)$ contient l'indice $i$ : quelles inégalités sur $\mathrm{Indices}(f) = (I_f, p)$ ? Appliquer l'hypothèse de récurrence $\mathrm{HR}_w(f)$ à $(i, p)$.

#### Solution
$f$ est l'enfant dont l'intervalle contient $i$ : $\mathrm{Indices}(f) = (I_f, p)$ avec $I_f \le i \le p \le J$.

Par récurrence sur la hauteur, $\mathrm{HR}_w(f)$ est vraie, donc pour $(i, p)$ dans l'intervalle $[I_f,p]$ :

$$\mathrm{CalculePhi}(f, i, p) = \varphi(w[i..p])$$

D'où, ligne 13 :

$$\boxed{v_f = \varphi(w[i..p])}$$

### Q31
> [!INDICATION]
> Comparer les tests des lignes 7 et 15 avec le commentaire de la ligne 15. Quel cas donne directement la concaténation du suffixe de $f$ et du préfixe de $g$ ?

> [!INDICATION]
> S'il reste au moins un enfant entre $f$ et $g$, combien d'enfants le nœud $n$ a-t-il au minimum ? Revenir à la règle 3 de la partie II.

#### Solution
**Test de la ligne 15.** La figure 1 répète le test $\ell=r$ déjà écarté à la ligne 7. Avec ce texte, l'assertion est fausse.

Dans l'arbre de $aba$ de l'exemple 12, la requête $(2,3)$ donne $v_f=0$ pour $b$ et $v_g=1$ pour $a$.

La ligne 18 compterait une seconde fois l'enfant droit et renverrait $0\oplus1\oplus1=0$, alors que $\Psi_a(ba)=1$.

On lit donc **$r=\ell+1$ à la ligne 15**, conformément à son commentaire. Pour ces enfants consécutifs, la ligne 16 renvoie bien $v_f\cdot v_g$.

À la ligne 18, les rangs vérifient $\ell\le r$ puisque les intervalles des enfants sont ordonnés et $i\le j$. Les tests des lignes 7 et 15 ont écarté $r=\ell$ et $r=\ell+1$. Il reste donc $r\ge\ell+2$.

Si $p$ est le dernier indice de l'enfant $\ell$ et $q$ le premier de l'enfant $r$, on a

$$w[i..j] = w[i..p] \cdot w[p+1..q-1] \cdot w[q..j]$$

et $w[p+1..q-1]$ est la concaténation des étiquettes des enfants $s = \ell+1, \dots, r-1$. Par morphisme :

$$\varphi(w[i..j]) = v_f \cdot \left(\prod_{s=\ell+1}^{r-1} \mathrm{Val}(\mathrm{Enfant}(n, s))\right) \cdot v_g$$

avec $v_f = \varphi(w[i..p])$ (Q30) et $v_g = \varphi(w[q..j])$ (admis).

Comme $n$ a au moins trois enfants, la règle de l'idempotence impose à **tous** ses enfants la même valeur idempotente $e$. Le produit intermédiaire comporte $r-\ell-1\ge 1$ facteurs. Puisque $e^2=e$, il vaut

$$e^{r-\ell-1}=e=\mathrm{Val}(\mathrm{Enfant}(n,\ell+1)).$$

La ligne 18, telle qu'elle est imprimée, renvoie donc exactement

$$\boxed{v_f\cdot\mathrm{Val}(\mathrm{Enfant}(n,\ell+1))\cdot v_g=\varphi(w[i..j])}$$

> [!PIEGE]
> Un nœud de hauteur 1 peut avoir autant d'enfants que le mot a de lettres. Parcourir les enfants intermédiaires ferait perdre la borne de Q32. Une seule lecture suffit grâce à l'idempotence. Quand les deux enfants sont consécutifs, la ligne 16 évite tout produit vide dans un semi-groupe sans neutre.

### Q32
> [!INDICATION]
> Poser $C(h)$ = temps max d'un appel sur un nœud de hauteur $\le h$. Un appel fait $O(1)$ de travail plus au plus 2 appels récursifs (lignes 13–14) sur des enfants de hauteur $\le h-1$. Résoudre la récurrence.

#### Solution
Notons $C(h)$ le temps maximal d'un appel sur un nœud de hauteur au plus $h$. Hors appels récursifs, chaque appel effectue un travail local borné par une constante $c$ : les fonctions d'accès et les produits dans $S$ sont en temps constant, et la ligne 18 ne lit qu'une valeur même si le nœud a beaucoup d'enfants (Q31).

Chaque appel lance au plus deux appels récursifs, sur des enfants du nœud (ligne 8, ou lignes 13 et 14). Ainsi $C(0)\le c$ et $C(h)\le 2C(h-1)+c$ pour $h\ge 1$.

Au niveau $d$ de l'arbre des appels, il y a au plus $2^d$ appels. En sommant sur les niveaux, on obtient

$$
\begin{aligned}
C(h)&\le c\sum_{d=0}^h 2^d\\
    &= c(2^{h+1}-1).
\end{aligned}
$$

Pour la racine de $T_w$ déjà construit, de hauteur $h$, il vient donc

$$\boxed{\mathrm{CalculePhi}(\mathrm{Racine}(w), i, j) \text{ coûte } O(2^h)}$$

> [!METHODE]
> Distinguer l'arbre de factorisation et l'arbre des appels. Seul le second est nécessairement de branchement au plus deux. Pour borner le temps par son nombre de nœuds, il faut aussi vérifier que chaque appel fait un travail local de coût borné.

### Q33
> [!INDICATION]
> Le théorème 1 borne $h \le 3|S|$. Que devient $O(2^h)$ quand $S$ est fixé ?

#### Solution
Comme $h\le 3|S|$, la Q32 permet de prendre $A=c(2^{3|S|+1}-1)$. Le semi-groupe et les opérations étant fixés à partir de $L$ via le lemme 1, cette constante dépend seulement de $L$.

Ainsi, $T_w$ étant donné, $\varphi(w[i..j])$ se calcule en temps $\le A$ pour chaque paire d'indices admissible.

$$\boxed{\text{temps } \le A \text{ par requête, avec } A = c(2^{3|S|+1}-1)}$$

### Q34
> [!INDICATION]
> Quelle construction peut-on partager entre toutes les requêtes ? Comment le lemme 1 permet-il de décider l'appartenance à $L$ à partir de la valeur obtenue en Q33 ?

#### Solution
Pour $L$ fixé, on dispose de l'ensemble $F$ du lemme 1, de `Racine` et de `CalculePhi` avec le test de la ligne 15 rectifié en Q31.

```python
def recherche_infixe(w, I):          # L fixé : (S, ., F, phi) du lemme 1
    T = Racine(w)                    # O(|w|)
    b = []
    for (i, j) in I:
        b.append("OUI" if CalculePhi(T, i, j) in F else "NON")   # O(A), Q33
    return b
```

Correction : par $\mathrm{HR}_w$ à la racine, $\mathrm{CalculePhi}(T, i, j) = \varphi(w[i..j])$, et $w[i..j] \in L \iff \varphi(w[i..j]) \in F$. Complexité : $O(|w|) + |I| \cdot O(A) = O(|w| + |I|)$ car $A$ est une constante :

$$\boxed{\text{RECHERCHE-INFIXE}_L \text{ en temps } O(|w| + |I|)}$$

Dans les deux solutions, une requête coûte $O(1)$ une fois la structure construite. Pour $L$ fixé, c'est le temps de préparation qui passe de $O(|w|^2)$ en Q26 à $O(|w|)$ ici.

## Bilan

**Méthodes à retenir** :

- **Semi-groupes (I)** : unicité du neutre (Q1) ; dans $T(X)$ la loi compose à l'envers ($f \# g = g \circ f$) — c'est ce qui fait marcher le morphisme $\psi$ de Q5 via l'identité (1) ; $L = \psi^{-1}(F')$ (Q6–Q7) est le prototype du lemme 1 (langages réguliers = image réciproque par un morphisme vers un semi-groupe fini).
- **Arbres de factorisation (II)** : règle 2 (binaire) toujours licite, règle 3 ($\ge 3$ enfants) exige des images égales et idempotentes ; sur $\Psi_a$, 0 est idempotent, 1 ne l'est pas (Q8–Q10).
- **Borne de hauteur pour un groupe cyclique (III)** : Q12 (division $\varphi(y) = \varphi(xy) - \varphi(x)$), Q14 (blocs intermédiaires de valeur 0), Q15–Q16 (décroissance stricte de $|P|$), puis la construction de Q17 — nœud d'idempotence sur les blocs intermédiaires + deux nœuds binaires — donne hauteur $\le 3p$, d'où $\le 3|S|$ (Q18).
- **Brandt (IV)** : idempotents = $0_n$ et $M_{i,i}$ (Q19) ; lemme $M_{A,B} = M_{i,\ell}$ (Q22) ; $\varphi(w) = M_{1,1} \iff w \in (ab)^+$, hauteur $\le 2$ (Q20–Q21).
  Blocs $b u_i a$ d'image idempotente constante (Q23) ; arbre de hauteur $\le 5 + \max h_i$ (Q24). La ligne des images des préfixes est fixe et la colonne dépend de la dernière lettre, d'où $C=3|\Sigma|$ (Q25).
- **Recherche infixe (V)** : programmation dynamique sur l'AFD, $T_w[q,i,j] = \delta^*(q, w[i..j])$ en $O(|Q||w|^2)$ (Q26–Q27).
  `CalculePhi` avec le test de Q31 descend dans l'arbre de factorisation, est correct par récurrence sur la hauteur ($\mathrm{HR}_w$, Q29–Q31) et coûte $O(2^h)$ (Q32), donc $O(1)$ par requête puisque $h \le 3|S|$ (Q33), d'où $O(|w| + |I|)$ au total (Q34).

**Pré-requis à revoir** : définitions des semi-groupes/morphismes et de $T(X)$ ; AFD, $\delta^*$, identité (1) ; langages réguliers et lemme 1 ; arithmétique modulaire ; produits de matrices élémentaires ; programmation dynamique et analyse de complexité d'une récursion arborescente.

**Questions classiques transposables** : Q1 (unicité du neutre), Q4 (parité par récurrence), Q5 (morphisme $\psi$ et ordre de $\#$), Q12–Q17 (récurrence sur $|P(w)|$ et construction d'arbre), Q22 (lemme $M_{A,B}$), Q25 (comptage des images des préfixes stricts), Q26–Q27 (table $T_w$ et complexité), Q29–Q34 (correction et coût de `CalculePhi`, complexité finale $O(|w| + |I|)$).
