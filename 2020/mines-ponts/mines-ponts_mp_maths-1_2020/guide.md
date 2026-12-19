# Mines-Ponts MP — Maths 1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8d4a1c76fa61ee0fd41e9e58eded8f8ca04e2c91#diff-6d3a38752335467c1fb0cf899a9e699248b511ab581547aa95f36c8706beb391) |

## Présentation du sujet

Première épreuve de mathématiques du concours Mines-Ponts, filière MP, session 2020 (durée 3 heures, calculatrice et tout dispositif électronique interdits). Le sujet est un **problème unique en quatre parties et 24 questions**, intitulé « Espaces vectoriels d'endomorphismes nilpotents ».

Soit $E$ un $\mathbb{R}$-espace vectoriel de dimension finie $n > 0$. Un endomorphisme $u$ est **nilpotent** s'il existe $p \geq 0$ tel que $u^p = 0$ ; le plus petit de ces entiers est le **nilindice** $\nu(u)$. Un sous-espace vectoriel $V$ de $\mathcal{L}(E)$ est **nilpotent** si $V \subset \mathcal{N}(E)$. Le but du problème est le **théorème de Gerstenhaber (1958)** : si $V$ est un sous-espace vectoriel nilpotent de $\mathcal{L}(E)$, alors $\dim V \leq \frac{n(n-1)}{2}$, et si $\dim V = \frac{n(n-1)}{2}$, il existe une base de $E$ dans laquelle tout élément de $V$ est représenté par une matrice triangulaire supérieure stricte.

**Découpage et notions mobilisées** — les trois premières parties sont largement indépendantes :

- **Partie I — Généralités sur les endomorphismes nilpotents (Q1–Q5)** : trace et valeurs propres (Q1), la famille « modèle » $\mathcal{N}_B$ des matrices strictement triangulaires supérieures, de dimension $\frac{n(n-1)}{2}$ (Q2), les nilindices possibles $\llbracket 1, n\rrbracket$ (Q3), familles libres de type Jordan (Q4) et propriété $\operatorname{Im} u^{p-1} = \operatorname{Im} u \cap \ker u$ de dimension 1 quand $p \geq n-1$ (Q5) ;
- **Partie II — Endomorphismes de rang 1 d'un espace euclidien (Q6–Q7)** : tout endomorphisme d'image contenue dans une droite s'écrit $a \otimes x : z \mapsto (a|z)x$ (Riesz), et $\operatorname{tr}(a \otimes x) = (a|x)$ ;
- **Partie III — Deux lemmes (Q8–Q12)** : sur un sous-espace nilpotent $V$ non nul de nilindice générique $p$, le **lemme A** $\operatorname{tr}(u^k v) = 0$ pour tous $u, v \in V$, $k \in \mathbb{N}$, et le **lemme B** donnant un vecteur propre commun à tous les éléments de $V$ sous une hypothèse d'inclusion ($K(V) \subset \operatorname{Vect}(x) + V_x$) ;
- **Partie IV — Démonstration du théorème de Gerstenhaber (Q13–Q24)** : récurrence sur $n$, en projetant orthogonalement sur $H = \operatorname{Vect}(x)^\perp$ et en combinant les parties I–III.

**Difficulté et gestion du temps** : 3 heures pour 24 questions, soit environ 7 minutes par question en moyenne — il faut avancer sans se bloquer. Les questions « à ne pas manquer » car elles rapportent vite et structurent la suite : Q1, Q2, Q6, Q7 (cours direct), Q9, Q13–Q14, Q17, Q19 (les dimensions), Q24 (la conclusion). Le cœur difficile est Q4(ii), Q5, Q11, Q12 et Q21–Q23. La partie IV est la plus guidée (les questions enchaînent les notations $V_x, W, \bar V, Z, L$) : suivre le fil conducteur plutôt que chercher à tout réinventer.

**Limite de la source** : le sujet (5 pages) a été lu en entier et ses notations ont été contrôlées sur l'énoncé original ; il ne comporte **aucune figure** — aucune question ne dépend d'une image.

## Partie I — Généralités sur les endomorphismes nilpotents

Cette partie établit les outils de base : trace nulle d'un nilpotent (Q1), le sous-espace « modèle » strictement triangulaire de dimension $\frac{n(n-1)}{2}$ (Q2), les valeurs possibles du nilindice (Q3), et deux résultats de liberté sur les familles $(x, u(x), \ldots)$ (Q4–Q5). **Rappels de cours** : la trace d'un endomorphisme est la somme de ses valeurs propres comptées avec multiplicité (sur $\mathbb{C}$) ; le polynôme minimal d'un endomorphisme nilpotent divise une puissance de $X$, donc son polynôme caractéristique vaut $X^n$ ; une matrice strictement triangulaire supérieure $M$ vérifie $M^n = 0$ car un produit non nul de $k$ de ses coefficients exige une chaîne strictement croissante de $k+1$ indices.

### Q1
> [!INDICATION]
> Montrer que $u^k$ est nilpotent, puis conclure sur son polynôme caractéristique et ses valeurs propres.

> [!INDICATION]
> La trace est la somme des valeurs propres comptées avec multiplicité.

#### Solution
Soit $k \in \mathbb{N}^*$ et $p \in \mathbb{N}$ tel que $u^p = 0$. Alors $(u^k)^p = u^{kp} = 0$ : $u^k$ est nilpotent. Le polynôme minimal de $u^k$ divise $X^p$, donc le polynôme caractéristique de $u^k$ est $X^n$ : toutes les valeurs propres (éventuellement complexes) de $u^k$ sont nulles. La trace étant la somme des valeurs propres comptées avec multiplicité :

$$\boxed{\operatorname{tr}(u^k) = 0}$$

> [!METHODE]
> « Nilpotent ⟹ toutes les puissances sont de trace nulle » : réflexe à avoir dès qu'un endomorphisme nilpotent apparaît (on l'utilise en Q10 et Q15).

### Q2
> [!INDICATION]
> $\mathcal{N}_B$ est l'image réciproque de $T_n^{++}(\mathbb{R})$ par l'isomorphisme $u \mapsto \operatorname{Mat}_B(u)$ ; compter les coefficients strictement au-dessus de la diagonale.

> [!INDICATION]
> Pour la nilpotence : un produit de $k$ coefficients non nuls de $M \in T_n^{++}$ exige une chaîne strictement croissante de $k+1$ indices dans $\llbracket 1, n\rrbracket$.

#### Solution
L'application $\varphi : \mathcal{L}(E) \to \mathcal{M}_n(\mathbb{R})$, $u \mapsto \operatorname{Mat}_B(u)$, est un isomorphisme d'espaces vectoriels, et $T_n^{++}(\mathbb{R})$ est un sous-espace vectoriel de $\mathcal{M}_n(\mathbb{R})$ ; donc $\mathcal{N}_B = \varphi^{-1}(T_n^{++}(\mathbb{R}))$ est un sous-espace vectoriel de $\mathcal{L}(E)$, de dimension le nombre de coefficients strictement au-dessus de la diagonale :

$$\dim \mathcal{N}_B = \frac{n(n-1)}{2}$$

Soit $M \in T_n^{++}(\mathbb{R})$ : $M_{ij} = 0$ dès que $i \geq j$. Un produit de $k$ coefficients $M_{i_0 i_1} M_{i_1 i_2} \cdots M_{i_{k-1} i_k}$ ne peut être non nul que si $i_0 < i_1 < \cdots < i_k$, chaîne de $k+1$ indices distincts de $\llbracket 1, n\rrbracket$, impossible dès que $k \geq n$. Donc $(M^n)_{ij} = 0$ pour tous $i, j$ : $M^n = 0$. Ainsi tout $u \in \mathcal{N}_B$ vérifie $u^n = 0$, c'est-à-dire $\mathcal{N}_B \subset \mathcal{N}(E)$ :

$$\boxed{\mathcal{N}_B \text{ est un sous-espace vectoriel nilpotent de } \mathcal{L}(E), \text{ de dimension } \frac{n(n-1)}{2}}$$

> [!METHODE]
> $\frac{n(n-1)}{2}$ est la dimension « cible » du théorème de Gerstenhaber : le sous-espace $\mathcal{N}_B$ la réalise, c'est le cas d'égalité modèle.

### Q3
> [!INDICATION]
> Montrer d'abord que $\nu(u) \leq n$ pour tout $u$ nilpotent : choisir $x$ tel que $u^{p-1}(x) \neq 0$ et prouver que $(x, u(x), \ldots, u^{p-1}(x))$ est libre.

> [!INDICATION]
> Pour réaliser chaque $k \in \llbracket 1, n\rrbracket$ par un élément de $\mathcal{N}_B$, penser au « bloc de Jordan » nilpotent de taille $k$ : $M_k = \sum_{i=1}^{k-1} E_{i,i+1}$.

#### Solution
Soit $u \in \mathcal{N}(E)$ et $p = \nu(u)$. On a $p \geq 1$ car $u^0 = \operatorname{id}_E \neq 0$ ($n > 0$). De plus $u^{p-1} \neq 0$ : il existe $x \in E$ tel que $u^{p-1}(x) \neq 0$, et l'on a $u^p(x) = 0$. Si $\sum_{i=0}^{p-1} a_i u^i(x) = 0$, en appliquant $u^{p-1}$ les termes d'indice $i \geq 1$ meurent, il reste $a_0 u^{p-1}(x) = 0$, donc $a_0 = 0$ ; puis $u^{p-2}$ donne $a_1 = 0$, et ainsi de suite. La famille $(x, u(x), \ldots, u^{p-1}(x))$ est libre, ce qui impose $p \leq n$. Ainsi

$$\{\nu(u) : u \in \mathcal{N}(E)\} \subset \llbracket 1, n\rrbracket$$

Réciproquement, soit $k \in \llbracket 1, n\rrbracket$ et considérons la matrice $M_k = \sum_{i=1}^{k-1} E_{i,i+1}$ de $T_n^{++}(\mathbb{R})$ (matrice nulle si $k = 1$), par exemple pour $n = 3$, $k = 3$ :

$$\begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}$$

Pour $k \geq 2$, une récurrence sur $j$ donne, pour $1 \leq j \leq k-1$ :

$$M_k^j = \sum_{i=1}^{k-j} E_{i,i+j}$$

d'où $M_k^{k-1} = E_{1,k} \neq 0$ et $M_k^k = 0$. Pour $k = 1$, $M_1 = 0$ et $M_1^0 = I_n \neq 0$. Si $u_k \in \mathcal{N}_B$ a pour matrice $M_k$ dans $B$, on a donc $\nu(u_k) = k$. Par conséquent

$$\llbracket 1, n\rrbracket \subset \{\nu(u) : u \in \mathcal{N}_B\}$$
$$\{\nu(u) : u \in \mathcal{N}_B\} \subset \{\nu(u) : u \in \mathcal{N}(E)\}$$

(la seconde inclusion vient de $\mathcal{N}_B \subset \mathcal{N}(E)$, Q2) et, avec l'inclusion déjà établie, ces trois ensembles sont égaux :

$$\{\nu(u) : u \in \mathcal{N}_B\} = \{\nu(u) : u \in \mathcal{N}(E)\}$$
$$\boxed{\{\nu(u) : u \in \mathcal{N}(E)\} = \llbracket 1, n\rrbracket}$$

> [!PIEGE]
> Ne pas oublier que $\nu(u) \geq 1$ : par convention $u^0 = \operatorname{id}_E \neq 0$, donc le nilindice de l'endomorphisme nul est 1, pas 0.

### Q4
> [!INDICATION]
> Pour une relation $\sum a_i u^i(x) = 0$, appliquer les puissances décroissantes $u^{p-1}, u^{p-2}, \ldots$ de $u$ : à chaque étape un seul coefficient survit.

> [!INDICATION]
> Pour la seconde assertion, appliquer $u^{p-1-k}$ à la relation totale au rang $k$, séparer les termes en $x$ et en $y$, et utiliser la liberté de $(u^{p-1}(x), u^{q-1}(y))$ quand il ne reste plus qu'eux.

#### Solution
**(i)** Soit $\sum_{i=0}^{p-1} a_i u^i(x) = 0$. En appliquant $u^{p-1}$, les termes d'indice $i \geq 1$ meurent car $u^{p-1+i}(x) = 0$ ($p-1+i \geq p$), il reste $a_0 u^{p-1}(x) = 0$, donc $a_0 = 0$ puisque $u^{p-1}(x) \neq 0$. En appliquant ensuite $u^{p-2}$ à la relation restante, on obtient $a_1 u^{p-1}(x) = 0$, donc $a_1 = 0$. Par récurrence descendante (au rang $j$, on applique $u^{p-1-j}$), tous les $a_j$ sont nuls : la famille $(x, u(x), \ldots, u^{p-1}(x))$ est libre.

**(ii)** Considérons une relation

$$\sum_{i=0}^{p-1} a_i u^i(x) + \sum_{j=0}^{q-1} b_j u^j(y) = 0$$

Montrons par récurrence sur $k \in \llbracket 0, p-1\rrbracket$ que $a_k = 0$, et que $b_{k-(p-q)} = 0$ dès que $k \geq p-q$. Appliquons $u^{p-1-k}$ à la relation. Les termes en $x$ d'indice $i > k$ meurent ($p-1-k+i \geq p$) ; parmi les termes d'indice $i \leq k$, ceux d'indice $i < k$ sont déjà nuls par hypothèse de récurrence, donc il reste $a_k u^{p-1}(x)$ côté $x$. Un terme en $y$ d'indice $j$ devient $u^{p-1-k+j}(y)$, nul dès que $p-1-k+j \geq q$, c'est-à-dire $j \geq q-p+1+k$. Si $k < p-q$, aucun terme en $y$ ne subsiste, d'où $a_k u^{p-1}(x) = 0$ et $a_k = 0$. Si $k = p-q+m$ avec $m \in \llbracket 0, q-1\rrbracket$, les termes en $y$ survivants sont les $j \leq m$, d'exposant $q-1-m+j$ ; par récurrence $b_j = 0$ pour $j < m$, il ne reste que $b_m u^{q-1}(y)$. On obtient donc

$$a_{p-q+m}\, u^{p-1}(x) + b_m\, u^{q-1}(y) = 0$$

et comme la famille $(u^{p-1}(x), u^{q-1}(y))$ est libre, $a_{p-q+m} = 0$ et $b_m = 0$. La récurrence s'achève : la famille $(x, u(x), \ldots, u^{p-1}(x), y, u(y), \ldots, u^{q-1}(y))$ est libre.

> [!METHODE]
> Technique générale : face à une relation entre vecteurs de la forme $u^i(x)$, appliquer des puissances de $u$ pour tuer les termes de haut degré et lire les coefficients un par un.

### Q5
> [!INDICATION]
> L'inclusion $\operatorname{Im} u^{p-1} \subset \operatorname{Im} u \cap \ker u$ est immédiate. Pour la réciproque, prendre $z = u(y) \in \ker u$ et appliquer Q4(ii) au couple $(x, y)$ avec les entiers $p$ et $2$.

> [!INDICATION]
> Si $(u^{p-1}(x), z)$ était libre, on aurait $p+2$ vecteurs libres dans $E$ ; utiliser $p \geq n-1$ pour conclure que $z \in \operatorname{Vect}(u^{p-1}(x))$.

#### Solution
Puisque $\nu(u) = p$, il existe $x \in E$ tel que $u^{p-1}(x) \neq 0$. D'après Q4(i), la famille $(x, u(x), \ldots, u^{p-1}(x))$ est libre, donc $p \leq n$ ; avec l'hypothèse $p \geq n-1$, on a $p \in \{n-1, n\}$.

L'inclusion $\operatorname{Im} u^{p-1} \subset \operatorname{Im} u \cap \ker u$ est immédiate : $u^{p-1} = u \circ u^{p-2}$ (car $p \geq 2$) donne $\operatorname{Im} u^{p-1} \subset \operatorname{Im} u$, et $u \circ u^{p-1} = u^p = 0$ donne $\operatorname{Im} u^{p-1} \subset \ker u$.

Réciproquement, soit $z \in \operatorname{Im} u \cap \ker u$. Si $z = 0$, c'est acquis. Sinon, écrivons $z = u(y)$ ; on a $u^2(y) = u(z) = 0$ et $u(y) = z \neq 0$. Appliquons Q4(ii) au couple $(x, y)$ avec les entiers $p$ et $2$ (on a bien $p \geq 2$, $u^p(x) = 0$, $u^2(y) = 0$, $u^{p-1}(x) \neq 0$) : si $(u^{p-1}(x), u(y))$ était libre, la famille $(x, \ldots, u^{p-1}(x), y, u(y))$ serait libre, soit $p+2 \geq n+1$ vecteurs dans $E$ de dimension $n$, absurde. Donc $(u^{p-1}(x), z)$ est liée, et comme $u^{p-1}(x) \neq 0$, $z \in \operatorname{Vect}(u^{p-1}(x)) \subset \operatorname{Im} u^{p-1}$.

Finalement :

$$\operatorname{Im} u^{p-1} = \operatorname{Im} u \cap \ker u$$
$$\operatorname{Im} u \cap \ker u = \operatorname{Vect}(u^{p-1}(x))$$
$$\boxed{\dim \operatorname{Im} u^{p-1} = 1}$$

> [!PIEGE]
> L'hypothèse $p \geq n-1$ est essentielle : sans elle, $\operatorname{Im} u^{p-1}$ peut être de dimension $> 1$ (penser à un nilpotent d'indice 2 et de rang 2 en dimension 4).

#### Compléments de cours — Partie I (nilpotence, trace, familles de Jordan)

**Nilpotence et valeurs propres.** Si $u^p = 0$, le polynôme minimal de $u$ divise $X^p$, donc le polynôme caractéristique de $u$ est $X^n$ : toutes les valeurs propres de $u$ (sur $\mathbb{C}$) sont nulles, et il en est de même de $u^k$ pour $k \geq 1$ (Q1). Inversement, en dimension finie sur $\mathbb{C}$, un endomorphisme dont toutes les valeurs propres sont nulles est nilpotent (théorème de Cayley-Hamilton) — utile pour reconnaître un nilpotent.

**Nilindice.** Si $u^{p-1} \neq 0$, il existe $x$ tel que $u^{p-1}(x) \neq 0$, et la famille $(x, u(x), \ldots, u^{p-1}(x))$ est libre (Q4) : en particulier $\nu(u) \leq n$, et les nilindices possibles sont exactement $\llbracket 1, n\rrbracket$ (Q3), réalisés par les blocs de Jordan $M_k = \sum_{i<k} E_{i,i+1}$.

**Matrices strictement triangulaires.** $T_n^{++}(\mathbb{R})$ est un sous-espace de dimension $\frac{n(n-1)}{2}$ ; toute matrice $M$ de $T_n^{++}$ vérifie $M^n = 0$ (chaînes strictement croissantes d'indices), donc $\mathcal{N}_B$ est un sous-espace nilpotent « modèle » de $\mathcal{L}(E)$ (Q2).

**Familles de Jordan et image de $u^{p-1}$.** Pour $u$ nilpotent d'indice $p \geq n-1$ (donc $p \in \{n-1, n\}$) et $p \geq 2$, $\operatorname{Im} u^{p-1} = \operatorname{Im} u \cap \ker u$ est une droite (Q5) : c'est le « sommet » de la décomposition en blocs de Jordan de $u$.

## Partie II — Endomorphismes de rang 1 d'un espace euclidien

Cette partie introduit la notation $a \otimes x$ pour les endomorphismes de rang au plus 1 dirigés par $x$, et établit la formule de trace $\operatorname{tr}(a \otimes x) = (a|x)$. **Rappels de cours** : théorème de Riesz (toute forme linéaire $\varphi$ sur un espace euclidien $E$ s'écrit $\varphi(z) = (a|z)$ pour un unique $a \in E$) ; dans une base orthonormée, la matrice de $z \mapsto (a|z)x$ a pour coefficient général $a_j x_i$, et sa trace est $\sum_i a_i x_i = (a|x)$.

### Q6
> [!INDICATION]
> Linéarité et injectivité sont immédiates (pour l'injectivité, évaluer en $z = a$ et utiliser $x \neq 0$).

> [!INDICATION]
> Pour la surjectivité : si $\operatorname{Im} u \subset \operatorname{Vect}(x)$, écrire $u(z) = \varphi(z) x$ avec $\varphi$ forme linéaire, puis appliquer Riesz.

#### Solution
**Bonne définition** : pour $a \in E$, l'application $z \mapsto (a|z)x$ est linéaire (le produit scalaire est linéaire en $z$) et à valeurs dans $\operatorname{Vect}(x)$ : $a \otimes x$ appartient bien à $\{u \in \mathcal{L}(E) : \operatorname{Im} u \subset \operatorname{Vect}(x)\}$.

**Linéarité** : pour $a, b \in E$, $\lambda \in \mathbb{R}$ et $z \in E$, $((a+b) \otimes x)(z) = ((a+b)|z)x = (a|z)x + (b|z)x$ et $(\lambda a \otimes x)(z) = (\lambda a|z)x = \lambda (a|z)x$, donc $(a+b) \otimes x = a \otimes x + b \otimes x$ et $\lambda a \otimes x = \lambda (a \otimes x)$.

**Injectivité** : si $a \otimes x = 0$, alors pour tout $z \in E$, $(a|z)x = 0$ ; comme $x \neq 0$, on a $(a|z) = 0$ pour tout $z$, en particulier pour $z = a$ : $\|a\|^2 = 0$, donc $a = 0$.

**Surjectivité** sur $\{u \in \mathcal{L}(E) : \operatorname{Im} u \subset \operatorname{Vect}(x)\}$ : soit un tel $u$. Pour tout $z$, $u(z) \in \operatorname{Vect}(x)$ s'écrit de façon unique $u(z) = \varphi(z)\, x$ avec $\varphi(z) \in \mathbb{R}$ ; l'application $\varphi : E \to \mathbb{R}$ est linéaire (unicité de l'écriture sur la droite $\operatorname{Vect}(x)$). D'après le théorème de Riesz, il existe un unique $a \in E$ tel que $\varphi(z) = (a|z)$ pour tout $z$. Alors $u(z) = (a|z)x = (a \otimes x)(z)$ pour tout $z$ : $u = a \otimes x$.

$$\boxed{a \mapsto a \otimes x \text{ est linéaire et bijective de } E \text{ sur } \{u \in \mathcal{L}(E) : \operatorname{Im} u \subset \operatorname{Vect}(x)\}}$$

> [!METHODE]
> En espace euclidien, tout endomorphisme de rang $\leq 1$ s'écrit $a \otimes x$ : c'est la forme normale des opérateurs de rang 1, qu'on réutilise en Q15 pour décrire $Z$.

### Q7
> [!INDICATION]
> Calculer la matrice de $a \otimes x$ dans une base orthonormée et sommer les coefficients diagonaux.

#### Solution
Soit $(e_1, \ldots, e_n)$ une base orthonormée de $E$, et écrivons $a = \sum_i a_i e_i$, $x = \sum_i x_i e_i$. Alors $(a \otimes x)(e_j) = (a|e_j)\, x = a_j x$, dont la $i$-ème composante vaut $a_j x_i$. La matrice de $a \otimes x$ dans cette base a pour coefficient général $a_j x_i$, donc sa trace vaut

$$\operatorname{tr}(a \otimes x) = \sum_{i=1}^n a_i x_i$$

$$\boxed{\operatorname{tr}(a \otimes x) = (a|x)}$$

> [!PIEGE]
> Ne pas confondre $a \otimes x$ et $x \otimes a$ : $\operatorname{tr}(x \otimes a) = (x|a) = (a|x)$ ici, mais $(a \otimes x)(z) = (a|z)x$ tandis que $(x \otimes a)(z) = (x|z)a$ — l'ordre compte pour l'image.

#### Compléments de cours — Partie II (opérateurs de rang 1 en espace euclidien)

**Forme normale.** Pour $x \neq 0$ fixé, $a \mapsto a \otimes x$ est un isomorphisme de $E$ sur le sous-espace $\{u : \operatorname{Im} u \subset \operatorname{Vect}(x)\}$ (Q6) : en particulier $\dim \{u : \operatorname{Im} u \subset \operatorname{Vect}(x)\} = n$ et ces endomorphismes sont de rang $\leq 1$ (rang 0 pour $a = 0$, rang 1 sinon, puisque $x \neq 0$).

**Trace.** Dans une base orthonormée, $\operatorname{Mat}(a \otimes x)_{ij} = a_j x_i$ et $\operatorname{tr}(a \otimes x) = \sum_i a_i x_i = (a|x)$ (Q7). On retiendra aussi $(a \otimes x)^2 = (a|x)(a \otimes x)$ : $a \otimes x$ est nilpotent si et seulement si $(a|x) = 0$ (autre preuve de $x \in L^\perp$ en Q15).

## Partie III — Deux lemmes

On fixe un sous-espace nilpotent $V$ de $\mathcal{L}(E)$ contenant un élément non nul, de nilindice générique $p = \max_{u \in V} \nu(u)$ (bien défini grâce à Q3, et $p \geq 2$). On note $V^\bullet$ l'ensemble des vecteurs appartenant à au moins un $\operatorname{Im} u^{p-1}$, $K(V) = \operatorname{Vect}(V^\bullet)$, et $V_x = \{v(x) : v \in V\}$. **Rappels de cours** : développement d'un produit $(u+tv)^k$ en polynôme en $t$ à coefficients dans $\mathcal{L}(E)$ ; un polynôme à valeurs vectorielles qui s'annule sur $\mathbb{R}$ (infini) est nul — on peut aussi invoquer la matrice de Vandermonde sur $k+1$ valeurs distinctes ; cyclicité de la trace $\operatorname{tr}(AB) = \operatorname{tr}(BA)$.

### Q8
> [!INDICATION]
> Développer $(u+tv)^k$ « mot par mot » : chaque mot de longueur $k$ en $u, v$ contribue $t^i$ fois le mot, où $i$ est son nombre de lettres $v$.

> [!INDICATION]
> Pour l'unicité : un polynôme $P \in \mathcal{L}(E)[t]$ nul pour tout $t \in \mathbb{R}$ est nul (évaluer en 0, diviser par $t$, recommencer ; ou Vandermonde).

#### Solution
**Existence** : le produit $(u+tv)^k$ se développe en une somme de mots de longueur $k$ en les lettres $u$ et $v$ ; chaque mot contenant exactement $i$ lettres $v$ contribue $t^i$ fois ce mot. En posant $f_i^{(k)}$ égale à la somme des mots contenant exactement $i$ lettres $v$, on a bien, pour tout $t \in \mathbb{R}$ :

$$(u+tv)^k = \sum_{i=0}^k t^i f_i^{(k)}$$

**Unicité** : si $\sum_i t^i f_i^{(k)} = \sum_i t^i g_i^{(k)}$ pour tout $t \in \mathbb{R}$, le polynôme $P(t) = \sum_i t^i (f_i^{(k)} - g_i^{(k)}) \in \mathcal{L}(E)[t]$ vérifie $P(t) = 0$ pour tout $t \in \mathbb{R}$. En évaluant en $t = 0$, $f_0^{(k)} = g_0^{(k)}$ ; alors $P(t)/t$ s'annule pour $t \neq 0$ et, par continuité, en $0$, d'où $f_1^{(k)} = g_1^{(k)}$ ; on conclut ainsi de proche en proche (autre argument : prendre $k+1$ valeurs distinctes de $t$ et inverser la matrice de Vandermonde).

En particulier $f_0^{(k)} = u^k$ (valeur en $t = 0$) et $f_k^{(k)} = v^k$. Les mots contenant exactement une lettre $v$, placée après $i$ lettres $u$, sont les $u^i v u^{k-1-i}$, donc

$$f_0^{(k)} = u^k$$
$$\boxed{f_1^{(k)} = \sum_{i=0}^{k-1} u^i\, v\, u^{k-1-i}}$$

### Q9
> [!INDICATION]
> Pour tout $t \in \mathbb{R}$, $u + tv \in V$ car $V$ est un sous-espace, donc $\nu(u+tv) \leq p$ par définition de $p$ : $(u+tv)^p = 0$. Conclure par l'unicité de Q8.

#### Solution
Pour tout $t \in \mathbb{R}$, $u + tv \in V$ car $V$ est un sous-espace vectoriel, donc $\nu(u+tv) \leq p$ par définition du nilindice générique $p$, d'où $(u+tv)^p = 0$. D'après l'unicité établie en Q8, tous les $f_i^{(p)}$ sont nuls. En particulier :

$$\sum_{i=0}^{p-1} u^i\, v\, u^{p-1-i} = f_1^{(p)}$$
$$\boxed{f_1^{(p)} = 0}$$

> [!METHODE]
> Dès qu'un sous-espace $V$ est nilpotent, **toute combinaison linéaire de ses éléments a un nilindice $\leq p$** : c'est la « nilpotence uniforme » qui fait marcher Q9, Q10 et Q23.

### Q10
> [!INDICATION]
> Utiliser la cyclicité de la trace pour réduire chaque $\operatorname{tr}(u^i v u^{k-i})$.

> [!INDICATION]
> Pour le lemme A : appliquer Q1 à l'endomorphisme nilpotent $u + tv$ (puissance $k+1$), développer en $t$, et identifier le coefficient de degré 1.

#### Solution
Par cyclicité de la trace, $\operatorname{tr}(u^i v u^{k-i}) = \operatorname{tr}(u^{k-i} u^i v) = \operatorname{tr}(u^k v)$, donc

$$\operatorname{tr}\bigl(f_1^{(k+1)}\bigr) = \sum_{i=0}^{k} \operatorname{tr}(u^i v u^{k-i})$$
$$\operatorname{tr}\bigl(f_1^{(k+1)}\bigr) = (k+1)\, \operatorname{tr}(u^k v)$$

**Lemme A.** Soit $k \in \mathbb{N}$. Pour tout $t \in \mathbb{R}$, $u + tv \in V$ est nilpotent, donc d'après Q1 :

$$\operatorname{tr}\bigl((u+tv)^{k+1}\bigr) = 0$$

En développant, $\sum_{i=0}^{k+1} t^i \operatorname{tr}(f_i^{(k+1)}) = 0$ pour tout $t \in \mathbb{R}$ : ce polynôme scalaire admet une infinité de racines, donc tous ses coefficients sont nuls. Celui de degré 1 donne $\operatorname{tr}(f_1^{(k+1)}) = 0$, d'où $(k+1)\operatorname{tr}(u^k v) = 0$, et comme $k+1 \neq 0$, pour tous $u, v \in V$ et tout $k \in \mathbb{N}$ :

$$\boxed{\operatorname{tr}(u^k v) = 0}$$

> [!PIEGE]
> On ne peut pas conclure $\operatorname{tr}(u^k v) = 0$ en disant que $u^k v$ est nilpotent : un produit de nilpotents n'est pas nilpotent en général. C'est bien l'argument polynomial (Q1 appliqué à $u+tv$) qui marche.

### Q11
> [!INDICATION]
> (a) Pour $s \in \mathbb{R}$, $(u+sv)^{p-1}(y) \in \operatorname{Im}(u+sv)^{p-1} \subset V^\bullet \subset K(V)$ ; développer en puissances de $s$ et conclure par Vandermonde.

> [!INDICATION]
> (b) Comparer $u\,f_1^{(p-1)}(y)$ à $f_1^{(p)}(y)$ (qui est nul d'après Q9).

#### Solution
**(a)** Soit $s \in \mathbb{R}$. Alors $u + sv \in V$, donc $(u+sv)^{p-1}(y) \in \operatorname{Im}(u+sv)^{p-1} \subset V^\bullet \subset K(V)$. Or $(u+sv)^{p-1} = \sum_{j=0}^{p-1} s^j f_j^{(p-1)}$, donc, pour tout $s \in \mathbb{R}$ :

$$\sum_{j=0}^{p-1} s^j f_j^{(p-1)}(y) \in K(V)$$

Prenons $p$ réels distincts $s_1, \ldots, s_p$ : la matrice de Vandermonde $(s_\ell^j)$ est inversible, donc chaque $f_j^{(p-1)}(y)$ est combinaison linéaire des $p$ vecteurs $(u+s_\ell v)^{p-1}(y)$, $1 \leq \ell \leq p$, qui sont dans $K(V)$ ; comme $K(V)$ est un sous-espace vectoriel, $f_j^{(p-1)}(y) \in K(V)$. En particulier :

$$f_1^{(p-1)}(y) \in K(V)$$

**(b)** On calcule

$$u\bigl(f_1^{(p-1)}(y)\bigr) = \sum_{i=0}^{p-2} u^{i+1} v u^{p-2-i}(y)$$
$$\sum_{i=0}^{p-2} u^{i+1} v u^{p-2-i}(y) = \sum_{j=1}^{p-1} u^j v u^{p-1-j}(y)$$

et d'après Q9, $f_1^{(p)}(y) = \sum_{j=0}^{p-1} u^j v u^{p-1-j}(y) = 0$, donc

$$u\bigl(f_1^{(p-1)}(y)\bigr) = f_1^{(p)}(y) - v\,u^{p-1}(y)$$
$$f_1^{(p)}(y) - v\,u^{p-1}(y) = -\,v\bigl(u^{p-1}(y)\bigr)$$

**(c)** Soit $x \in \operatorname{Im} u^{p-1}$ et écrivons $x = u^{p-1}(y)$. Alors $v(x) = -u(f_1^{(p-1)}(y))$, et comme $f_1^{(p-1)}(y) \in K(V)$ d'après (a), pour tout $x \in \operatorname{Im} u^{p-1}$ :

$$\boxed{v(x) \in u(K(V))}$$

> [!METHODE]
> L'astuce de Vandermonde (un polynôme en $s$ à valeurs dans un sous-espace $F$ pour tout $s \in \mathbb{R}$ a tous ses coefficients dans $F$) sert deux fois dans le problème (Q11(a) et Q23) : la reconnaître fait gagner du temps.

### Q12
> [!INDICATION]
> Récurrence sur $k$ : écrire $y_k \in K(V) \subset \operatorname{Vect}(x) + V_x$ sous la forme $\alpha x + v(x)$, utiliser Q11(c) pour $v(x)$, et remarquer que $u^k(x) = 0$ pour $k \geq 1$ car $x \in \operatorname{Im} u^{p-1}$ et $u^p = 0$.

> [!INDICATION]
> Conclure en prenant $k = p$ (alors $u^p = 0$), puis appliquer Q11(c) avec $u(x) = 0$ pour obtenir $v(x) = 0$.

#### Solution
Montrons par récurrence sur $k \in \mathbb{N}$ qu'il existe $\lambda_k \in \mathbb{R}$ et $y_k \in K(V)$ tels que $y = \lambda_k x + u^k(y_k)$.

- **Initialisation** ($k = 0$) : $\lambda_0 = 0$, $y_0 = y \in K(V)$, et $u^0 = \operatorname{id}_E$.
- **Hérédité** : supposons $y = \lambda_k x + u^k(y_k)$ avec $y_k \in K(V)$. Par hypothèse, $K(V) \subset \operatorname{Vect}(x) + V_x$, donc écrivons $y_k = \alpha x + v(x)$ avec $\alpha \in \mathbb{R}$ et $v \in V$. Alors $y = \lambda_k x + \alpha u^k(x) + u^k(v(x))$. Or $x \in \operatorname{Im} u^{p-1}$, disons $x = u^{p-1}(z)$ ; pour $k \geq 1$, $u^k(x) = u^{k+p-1}(z) = 0$ car $k+p-1 \geq p$ et $u^p = 0$. D'autre part, d'après Q11(c) appliquée à $x \in \operatorname{Im} u^{p-1}$, on a $v(x) \in u(K(V))$ : écrivons $v(x) = u(w)$ avec $w \in K(V)$, d'où $u^k(v(x)) = u^{k+1}(w)$. Ainsi $y = \lambda_{k+1} x + u^{k+1}(y_{k+1})$ avec $y_{k+1} = w \in K(V)$ (et $\lambda_{k+1} = \lambda_k$ si $k \geq 1$, $\lambda_{k+1} = \lambda_k + \alpha$ si $k = 0$).

Pour $k = p$ : comme $u^p = 0$, on obtient $y = \lambda_p x$. Ceci valant pour tout $y \in K(V)$ :

$$K(V) \subset \operatorname{Vect}(x)$$

En particulier $K(V) = \operatorname{Vect}(x)$, puisque $x \in \operatorname{Im} u^{p-1} \subset V^\bullet \subset K(V)$ et $x \neq 0$. Soit maintenant $v \in V$. D'après Q11(c), $v(x) \in u(K(V)) = u(\operatorname{Vect}(x)) = \operatorname{Vect}(u(x))$. Mais $x \in \operatorname{Im} u^{p-1}$ implique $u(x) \in \operatorname{Im} u^p = \{0\}$, donc $u(x) = 0$, et finalement, pour tout $v \in V$ :

$$\boxed{v(x) = 0}$$

(lemme B).

> [!PIEGE]
> Ne pas oublier de justifier $u^k(x) = 0$ pour $k \geq 1$ : cela vient de $x \in \operatorname{Im} u^{p-1}$ et de $u^p = 0$, pas de la nilpotence seule.

#### Compléments de cours — Partie III (polynômes en t, lemme de trace, lemme B)

**Polynômes à valeurs vectorielles.** Si $P(t) = \sum_i t^i f_i \in F[t]$ (où $F$ est un espace vectoriel) vérifie $P(t) = 0$ pour tout $t$ d'une partie infinie de $\mathbb{R}$, alors tous les $f_i$ sont nuls : évaluer en 0, diviser par $t$, recommencer, ou prendre $\deg P + 1$ valeurs distinctes et inverser la matrice de Vandermonde. Si de plus $P(t) \in G$ pour tout $t$, où $G \subset F$ est un sous-espace, alors chaque coefficient $f_i \in G$ (même argument, $G$ étant stable par combinaisons linéaires).

**Lemme de trace (lemme A).** Pour $u, v$ dans un sous-espace nilpotent $V$ de nilindice générique $p$, on a $\operatorname{tr}(u^k v) = 0$ pour tout $k \in \mathbb{N}$ (Q10) : la preuve combine le développement de $(u+tv)^{k+1}$ (Q8), la trace nulle des puissances d'un nilpotent (Q1) et la cyclicité de la trace. On a aussi $f_1^{(p)} = \sum_{i=0}^{p-1} u^i v u^{p-1-i} = 0$ (Q9).

**Lemme B.** Sous l'hypothèse $K(V) \subset \operatorname{Vect}(x) + V_x$ avec $x \in V^\bullet \setminus \{0\}$, tous les éléments de $V$ annulent $x$ (Q12) : $x$ est un **vecteur propre commun** (de valeur propre 0) à tout $V$. Il sert en Q24 : pour $x$ choisi dans $V^\bullet \setminus \{0\}$, il permet de prouver que $V_x = \{0\}$.

## Partie IV — Démonstration du théorème de Gerstenhaber

On démontre le théorème par récurrence sur $n$ (cas $n = 1$ admis). On fixe $E$ de dimension $n \geq 2$, un sous-espace nilpotent $V$ de $\mathcal{L}(E)$, un produit scalaire sur $E$, et un vecteur $x \in E \setminus \{0\}$. On pose $H = \operatorname{Vect}(x)^\perp$, $V_x = \{v(x) : v \in V\}$, $W = \{v \in V : v(x) = 0\}$, $\pi$ la projection orthogonale sur $H$, $\bar u : z \mapsto \pi(u(z))$ pour $u \in W$, $\bar V = \{\bar u : u \in W\}$, $Z = \{u \in W : \bar u = 0\}$. **Rappels de cours** : théorème du rang ; décomposition $E = H \oplus \operatorname{Vect}(x)$ et $u(w) = u(\pi(w))$ dès que $u(x) = 0$ ; orthogonal $L^\perp$ d'un sous-espace, $\dim L^\perp = n - \dim L$ ; si $u^k = 0$ alors $(\bar u)^k = 0$.

### Q13
> [!INDICATION]
> $V_x$ est l'image de l'évaluation $v \mapsto v(x)$ ; $W$ son noyau ; $\bar V$ l'image de $u \mapsto \bar u$ ; $Z$ le noyau de cette dernière application.

#### Solution
- $V_x = \{v(x) : v \in V\}$ est l'image de l'application linéaire $V \to E$, $v \mapsto v(x)$ : c'est un sous-espace vectoriel de $E$.
- $W = \{v \in V : v(x) = 0\}$ est le noyau de cette application : c'est un sous-espace vectoriel de $V$.
- Pour $u \in W$, $\bar u : z \mapsto \pi(u(z))$ est linéaire et à valeurs dans $H$, c'est un endomorphisme de $H$ ; l'application $W \to \mathcal{L}(H)$, $u \mapsto \bar u$, est linéaire, donc $\bar V = \{\bar u : u \in W\}$ est un sous-espace vectoriel de $\mathcal{L}(H)$.
- $Z = \{u \in W : \bar u = 0\}$ est le noyau de cette application : c'est un sous-espace vectoriel de $W$, donc de $V$.

### Q14
> [!INDICATION]
> Deux théorèmes du rang en cascade : d'abord sur $V \to V_x$, $v \mapsto v(x)$ (noyau $W$), puis sur $W \to \bar V$, $u \mapsto \bar u$ (noyau $Z$).

#### Solution
Par le théorème du rang appliqué à l'application linéaire $V \to V_x$, $v \mapsto v(x)$ (surjective par définition de $V_x$, de noyau $W$) :

$$\dim V = \dim V_x + \dim W$$

Appliqué à l'application linéaire $W \to \bar V$, $u \mapsto \bar u$ (surjective par définition de $\bar V$, de noyau $Z$) :

$$\dim W = \dim \bar V + \dim Z$$

D'où, en combinant :

$$\boxed{\dim V = \dim V_x + \dim Z + \dim \bar V}$$

### Q15
> [!INDICATION]
> Montrer que $u \in Z$ implique $\operatorname{Im} u \subset \operatorname{Vect}(x)$ (utiliser $u(x) = 0$ et la décomposition $E = H \oplus \operatorname{Vect}(x)$), puis appliquer Q6.

> [!INDICATION]
> Pour $x \in L^\perp$ : $a \otimes x \in V$ est nilpotent, donc de trace nulle (Q1), et $\operatorname{tr}(a \otimes x) = (a|x)$ (Q7).

#### Solution
Soit $u \in Z$. On a $u(x) = 0$ (car $u \in W$) et $\pi(u(z)) = 0$ pour tout $z \in H$, c'est-à-dire $u(z) \in \ker \pi = \operatorname{Vect}(x)$ pour tout $z \in H$. Tout $w \in E$ s'écrit $w = z + \lambda x$ avec $z = \pi(w) \in H$ et $\lambda \in \mathbb{R}$, donc $u(w) = u(z) + \lambda u(x) \in \operatorname{Vect}(x)$ : ainsi $\operatorname{Im} u \subset \operatorname{Vect}(x)$. D'après Q6, il existe un unique $a \in E$ tel que $u = a \otimes x$.

Posons $L = \{a \in E : a \otimes x \in Z\}$. L'application $a \mapsto a \otimes x$ est une bijection linéaire de $E$ sur $\{w \in \mathcal{L}(E) : \operatorname{Im} w \subset \operatorname{Vect}(x)\}$ (Q6), et $Z$ est un sous-espace de cet ensemble ; donc $L$ est un sous-espace vectoriel de $E$, et

$$Z = \{a \otimes x : a \in L\}$$
$$\dim L = \dim Z$$

Montrons que $x \in L^\perp$. Soit $a \in L$ : alors $a \otimes x \in Z \subset V$ est nilpotent, donc $\operatorname{tr}(a \otimes x) = 0$ (Q1), c'est-à-dire $(a|x) = 0$ (Q7). Ainsi $x$ est orthogonal à tout $a \in L$ :

$$\boxed{x \in L^\perp}$$

> [!METHODE]
> Pour reconnaître un élément de $Z$ : c'est un élément de $V$ qui annule $x$ et dont l'image sur $H$ reste dans $\operatorname{Vect}(x)$ — un endomorphisme de rang 1 « dans la direction de $x$ », d'où la forme $a \otimes x$.

### Q16
> [!INDICATION]
> Appliquer le lemme A à $u$ et $a \otimes x$ (qui est dans $Z \subset V$) ; calculer $\operatorname{tr}(u^k(a \otimes x))$ grâce à Q7.

> [!INDICATION]
> Vérifier d'abord que $u^k \circ (a \otimes x) = a \otimes u^k(x)$.

#### Solution
Soient $u \in V$ et $a \in L$. Alors $a \otimes x \in Z \subset V$, donc d'après le lemme A, pour tout $k \in \mathbb{N}$ :

$$\operatorname{tr}\bigl(u^k (a \otimes x)\bigr) = 0$$

Or $u^k \circ (a \otimes x) = a \otimes u^k(x)$, car $u^k((a|z)x) = (a|z) u^k(x)$ pour tout $z \in E$. Avec Q7 (si $u^k(x) = 0$, Q7 ne s'applique pas, mais $a \otimes u^k(x) = 0$ et les deux membres sont nuls) :

$$\operatorname{tr}\bigl(u^k (a \otimes x)\bigr) = \operatorname{tr}(a \otimes u^k(x))$$
$$\operatorname{tr}(a \otimes u^k(x)) = (a | u^k(x))$$
$$\boxed{(a | u^k(x)) = 0}$$

Cela valant pour tout $a \in L$, on a, pour tout $k \in \mathbb{N}$ et tout $u \in V$ :

$$u^k(x) \in L^\perp$$

et pour $k = 1$ :

$$\boxed{V_x \subset L^\perp}$$

### Q17
> [!INDICATION]
> Un endomorphisme nilpotent n'a pas de valeur propre non nulle : si $v(x) = \lambda x$ avec $\lambda \neq 0$, alors $v^k(x) = \lambda^k x \neq 0$ pour tout $k$.

> [!INDICATION]
> En déduire $\operatorname{Vect}(x) \cap V_x = \{0\}$, puis écrire $\operatorname{Vect}(x) \oplus V_x \subset L^\perp$ (Q15–Q16) et conclure par les dimensions.

#### Solution
Soit $\lambda \in \mathbb{R}^*$ tel que $\lambda x \in V_x$ : il existe $v \in V$ tel que $v(x) = \lambda x$. Par récurrence immédiate, $v^k(x) = \lambda^k x \neq 0$ pour tout $k \in \mathbb{N}$, ce qui contredit la nilpotence de $v$ ($v^{\nu(v)} = 0$). Donc

$$\mathbb{R}^* x \cap V_x = \varnothing$$

c'est-à-dire $\operatorname{Vect}(x) \cap V_x = \{0\}$ : la somme $\operatorname{Vect}(x) + V_x$ est directe.

D'après Q15 et Q16, $x \in L^\perp$ et $V_x \subset L^\perp$, donc $\operatorname{Vect}(x) \oplus V_x \subset L^\perp$. Par comparaison des dimensions :

$$1 + \dim V_x = \dim(\operatorname{Vect}(x) \oplus V_x)$$
$$\dim(\operatorname{Vect}(x) \oplus V_x) \leq \dim L^\perp$$
$$\dim L^\perp = n - \dim L$$

$$\boxed{\dim V_x + \dim L \leq n - 1}$$

> [!PIEGE]
> L'inégalité est large et peut être stricte pour un $x$ quelconque : c'est l'hypothèse $\dim V = \frac{n(n-1)}{2}$ qui la transformera en égalité en Q20.

### Q18
> [!INDICATION]
> Récurrence sur $k$ ; l'astuce de l'hérédité est $u(\pi(w)) = u(w)$ pour $u \in W$, car $w - \pi(w) \in \operatorname{Vect}(x)$ et $u(x) = 0$.

> [!INDICATION]
> Pour la nilpotence de $\bar V$ : si $u^{\nu(u)} = 0$, alors $(\bar u)^{\nu(u)}(z) = \pi(u^{\nu(u)}(z)) = 0$ pour $z \in H$.

#### Solution
Montrons par récurrence sur $k \in \mathbb{N}$ que $(\bar u)^k(z) = \pi(u^k(z))$ pour tout $z \in H$. Pour $k = 0$ : $(\bar u)^0(z) = z = \pi(z)$ puisque $z \in H$. Hérédité : si $(\bar u)^k(z) = \pi(u^k(z))$, alors

$$(\bar u)^{k+1}(z) = \bar u\bigl(\pi(u^k(z))\bigr)$$
$$\bar u\bigl(\pi(u^k(z))\bigr) = \pi\bigl(u(\pi(u^k(z)))\bigr)$$

Or $u \in W$ annule $x$, et tout $w \in E$ s'écrit $w = \pi(w) + \lambda x$ (décomposition $E = H \oplus \operatorname{Vect}(x)$), donc $u(w) = u(\pi(w)) + \lambda u(x) = u(\pi(w))$. Appliqué à $w = u^k(z)$ : $u(\pi(u^k(z))) = u(u^k(z)) = u^{k+1}(z)$, d'où $(\bar u)^{k+1}(z) = \pi(u^{k+1}(z))$.

Soit maintenant $\bar u \in \bar V$, avec $u \in W \subset V$. Comme $u$ est nilpotent, $u^{\nu(u)} = 0$, donc pour tout $z \in H$ :

$$(\bar u)^{\nu(u)}(z) = \pi\bigl(u^{\nu(u)}(z)\bigr)$$
$$\pi\bigl(u^{\nu(u)}(z)\bigr) = 0$$

Ainsi $\bar u$ est nilpotent ; comme $\bar V$ est un sous-espace vectoriel de $\mathcal{L}(H)$ (Q13) :

$$\boxed{\bar V \text{ est un sous-espace vectoriel nilpotent de } \mathcal{L}(H)}$$

> [!METHODE]
> « Passer au quotient/projecté » : $\bar u = \pi \circ u|_H$ hérite de la nilpotence de $u$ ; c'est le mécanisme qui permet la récurrence sur la dimension en Q19.

### Q19
> [!INDICATION]
> Assembler Q14 + Q15 + Q17 pour majorer $\dim V_x + \dim Z$, puis appliquer l'hypothèse de récurrence à $\bar V \subset \mathcal{L}(H)$ (Q18, $\dim H = n-1$).

#### Solution
Par Q14, Q15 et Q17 :

$$\dim V = \dim V_x + \dim L + \dim \bar V$$
$$\dim V \leq (n-1) + \dim \bar V$$

L'espace $H$ est de dimension $n-1$ et $\bar V$ est un sous-espace nilpotent de $\mathcal{L}(H)$ (Q18) : l'hypothèse de récurrence appliquée à $(H, \bar V)$ donne

$$\dim \bar V \leq \frac{(n-1)(n-2)}{2}$$

Donc

$$\dim V \leq (n-1) + \frac{(n-1)(n-2)}{2}$$

$$\boxed{\dim V \leq \frac{n(n-1)}{2}}$$

### Q20
> [!INDICATION]
> En cas d'égalité $\dim V = \frac{n(n-1)}{2}$, reprendre la chaîne d'inégalités de Q19 : toutes les inégalités intermédiaires sont des égalités.

> [!INDICATION]
> En déduire $L^\perp = \operatorname{Vect}(x) \oplus V_x$ par dimensions (Q17), puis utiliser Q16 pour placer les $v^k(x)$.

#### Solution
On suppose désormais $\dim V = \frac{n(n-1)}{2}$. D'après Q14 et Q15 :

$$\dim V_x + \dim L + \dim \bar V = \frac{n(n-1)}{2}$$

Or $\dim V_x + \dim L \leq n-1$ (Q17), $\dim \bar V \leq \frac{(n-1)(n-2)}{2}$ (hypothèse de récurrence, Q19) et $(n-1) + \frac{(n-1)(n-2)}{2} = \frac{n(n-1)}{2}$. Une somme de deux inégalités qui est une égalité force l'égalité dans chacune :

$$\dim V_x + \dim L = n-1$$
$$\boxed{\dim \bar V = \frac{(n-1)(n-2)}{2}}$$

D'après Q17, $\operatorname{Vect}(x) \oplus V_x \subset L^\perp$ et $\dim(\operatorname{Vect}(x) \oplus V_x) = 1 + \dim V_x = n - \dim L = \dim L^\perp$, d'où l'égalité

$$\boxed{L^\perp = \operatorname{Vect}(x) \oplus V_x}$$

et par conséquent

$$\boxed{\dim(\operatorname{Vect}(x) \oplus V_x) + \dim L = n}$$

Enfin, d'après Q16, $v^k(x) \in L^\perp = \operatorname{Vect}(x) \oplus V_x$ pour tout $v \in V$ et tout $k \in \mathbb{N}$ :

$$\boxed{\operatorname{Vect}(x) \oplus V_x \text{ contient } v^k(x) \text{ pour tout } v \in V \text{ et tout } k \in \mathbb{N}}$$

### Q21
> [!INDICATION]
> (a) En cas d'égalité, $\bar V$ a la dimension maximale dans $\mathcal{L}(H)$ : l'hypothèse de récurrence (cas d'égalité) donne une base $B'$ de $H$ où $\bar V = \mathcal{N}_{B'}$ ; appliquer Q3 à $H$ pour trouver $\bar u$ de nilindice $n-1$, puis Q18.

> [!INDICATION]
> (b) Si $V_x = \{0\}$, alors $V = W$ ; compléter $B'$ par $x$ et lire la matrice de $u$ colonne par colonne.

#### Solution
**(a)** D'après Q20, $\dim \bar V = \frac{(n-1)(n-2)}{2}$, dimension maximale d'un sous-espace nilpotent de $\mathcal{L}(H)$ puisque $\dim H = n-1$. Par l'hypothèse de récurrence (cas d'égalité), il existe une base $B' = (e_1, \ldots, e_{n-1})$ de $H$ dans laquelle tout élément de $\bar V$ a une matrice triangulaire supérieure stricte. Notons $\mathcal{N}_{B'}$ l'ensemble des endomorphismes de $H$ dont la matrice dans $B'$ est triangulaire supérieure stricte : d'après Q2, c'est un sous-espace nilpotent de $\mathcal{L}(H)$ de dimension $\frac{(n-1)(n-2)}{2}$, et il contient $\bar V$ ; par égalité des dimensions,

$$\bar V = \mathcal{N}_{B'}$$

D'après Q3 appliquée à $H$ et à la base $B'$, les nilindices des éléments de $\bar V$ parcourent $\llbracket 1, n-1\rrbracket$ : il existe $u \in W$ tel que $\nu(\bar u) = n-1$. Or $u^k = 0$ entraîne $(\bar u)^k = 0$ d'après Q18 (on a $(\bar u)^k(z) = \pi(u^k(z))$), donc $\nu(\bar u) \leq \nu(u)$, d'où $\nu(u) \geq n-1$, et finalement

$$p = \max_{v \in V} \nu(v)$$
$$\boxed{p \geq n-1}$$

**(b)** Supposons $V_x = \{0\}$. Alors tout $v \in V$ vérifie $v(x) = 0$, donc $V = W$. Reprenons la base $B' = (e_1, \ldots, e_{n-1})$ de $H$ obtenue en (a) et complétons-la en la base $B = (x, e_1, \ldots, e_{n-1})$ de $E$ (c'est possible car $x \neq 0$ et $x \notin H = \operatorname{Vect}(x)^\perp$). Soit $u \in V = W$. On a $u(x) = 0$. Pour $j \geq 1$, écrivons $u(e_j) = \pi(u(e_j)) + \lambda_j x = \bar u(e_j) + \lambda_j x$ avec $\lambda_j \in \mathbb{R}$. La matrice de $\bar u$ dans $B'$ est triangulaire supérieure stricte : le coefficient de $e_i$ dans $\bar u(e_j)$ est nul pour $i \geq j$. Dans la base $B$, la matrice de $u$ a donc sa première colonne nulle (image de $x$), et sa colonne d'indice $j+1$ a pour coefficients $(\lambda_j, m_{1j}, \ldots, m_{n-1,j})$ où $m_{ij}$ est nul pour $i \geq j$ : tous les coefficients situés sur la diagonale ou au-dessous sont nuls. La matrice de $u$ dans $B$ est triangulaire supérieure stricte.

$$\boxed{\text{Si } V_x = \{0\}, \text{ il existe une base de } E \text{ dans laquelle tout élément de } V \text{ a une matrice triangulaire supérieure stricte}}$$

> [!METHODE]
> Triangulariser simultanément tous les éléments de $V$ : il suffit de triangulariser $\bar V$ dans $H$ (récurrence) et d'ajouter $x$ en tête de base, à condition que tous les éléments de $V$ annulent $x$ ($V_x = \{0\}$).

### Q22
> [!INDICATION]
> Si $\nu(v) = p$, appliquer Q5 à $v$ ($p \geq n-1$ d'après Q21) : $\operatorname{Im} v^{p-1}$ est une droite égale à $\operatorname{Im} v \cap \ker v$. Montrer que $v^{q-1}(x)$, où $q = \min\{k : v^k(x) = 0\}$, en est un générateur.

> [!INDICATION]
> Conclure avec Q20 : $v^{q-1}(x) \in \operatorname{Vect}(x) \oplus V_x$.

#### Solution
Soit $v \in V$ tel que $v(x) \neq 0$. Si $\nu(v) \leq p-1$, alors $v^{p-1} = 0$ et $\operatorname{Im} v^{p-1} = \{0\}$, c'est acquis. Supposons donc $\nu(v) = p$. Comme $p \geq n-1$ (Q21) et $p \geq 2$, la question 5 appliquée à $v$ donne

$$\operatorname{Im} v^{p-1} = \operatorname{Im} v \cap \ker v$$
$$\dim \operatorname{Im} v^{p-1} = 1$$

Soit $q = \min\{k \geq 1 : v^k(x) = 0\}$ (l'ensemble est non vide car $v$ est nilpotent) ; on a $q \geq 2$ car $v(x) \neq 0$. Alors $v^{q-1}(x) \neq 0$, et $v^{q-1}(x) = v(v^{q-2}(x)) \in \operatorname{Im} v$ (car $q \geq 2$), tandis que $v(v^{q-1}(x)) = v^q(x) = 0$ donne $v^{q-1}(x) \in \ker v$. Donc $v^{q-1}(x) \in \operatorname{Im} v \cap \ker v = \operatorname{Im} v^{p-1}$, et comme il est non nul :

$$\operatorname{Im} v^{p-1} = \operatorname{Vect}\bigl(v^{q-1}(x)\bigr)$$

Or d'après Q20, $v^{q-1}(x) \in \operatorname{Vect}(x) \oplus V_x$. Finalement :

$$\boxed{\operatorname{Im} v^{p-1} \subset \operatorname{Vect}(x) \oplus V_x}$$

### Q23
> [!INDICATION]
> Appliquer Q22 à $w_t = v + t v_0$ pour $p$ valeurs distinctes de $t$ (évitant l'éventuelle valeur où $w_t(x) = 0$), puis inverser la matrice de Vandermonde.

#### Solution
Soit $v \in V$. Pour $t \in \mathbb{R}$, posons $w_t = v + t v_0 \in V$. On a $w_t(x) = v(x) + t v_0(x)$, qui est non nul pour tout réel $t$ sauf éventuellement une seule valeur (car $v_0(x) \neq 0$). Pour un tel $t$, Q22 appliquée à $w_t$ donne $\operatorname{Im} w_t^{p-1} \subset \operatorname{Vect}(x) \oplus V_x$.

Développons : $w_t^{p-1} = (v + t v_0)^{p-1} = \sum_{j=0}^{p-1} t^j g_j$, où $g_0 = v^{p-1}$ et chaque $g_j$ est une somme de mots en $v$ et $v_0$. Pour tout $y \in E$ et tout $t$ hors de la valeur exclue :

$$\sum_{j=0}^{p-1} t^j g_j(y) = w_t^{p-1}(y)$$
$$w_t^{p-1}(y) \in \operatorname{Vect}(x) \oplus V_x$$

Choisissons $p$ réels distincts $t_1, \ldots, t_p$ hors de la valeur exclue. La matrice de Vandermonde $(t_\ell^j)$ est inversible, donc chaque $g_j(y)$ est combinaison linéaire des $p$ vecteurs $w_{t_\ell}^{p-1}(y)$, $1 \leq \ell \leq p$, qui sont dans le sous-espace vectoriel $\operatorname{Vect}(x) \oplus V_x$ ; ainsi $g_j(y) \in \operatorname{Vect}(x) \oplus V_x$. En particulier pour $j = 0$, et ce pour tout $v \in V$ :

$$\boxed{\operatorname{Im} v^{p-1} \subset \operatorname{Vect}(x) \oplus V_x}$$

> [!PIEGE]
> Il y a au plus une valeur de $t$ à exclure ($w_t(x) = 0$) : comme $\mathbb{R}$ est infini et $p$ fini, on choisit $p$ valeurs distinctes hors de cette valeur — aucun problème.

### Q24
> [!INDICATION]
> Raisonnement par l'absurde : si un $v_0(x) \neq 0$ existait, Q23 donnerait $K(V) \subset \operatorname{Vect}(x) + V_x$, et le lemme B (Q12) donnerait $v(x) = 0$ pour tout $v \in V$, contradiction.

> [!INDICATION]
> Conclure : $V_x = \{0\}$, puis appliquer Q21(b) ; l'hérédité achève la démonstration du théorème de Gerstenhaber.

#### Solution
Raisonnons par l'absurde et supposons qu'il existe $v_0 \in V$ tel que $v_0(x) \neq 0$. D'après Q23, pour tout $v \in V$, $\operatorname{Im} v^{p-1} \subset \operatorname{Vect}(x) \oplus V_x$. Donc

$$V^\bullet = \bigcup_{v \in V} \operatorname{Im} v^{p-1}$$
$$\bigcup_{v \in V} \operatorname{Im} v^{p-1} \subset \operatorname{Vect}(x) \oplus V_x$$

d'où $K(V) = \operatorname{Vect}(V^\bullet) \subset \operatorname{Vect}(x) + V_x$. Le lemme B (Q12), appliqué à $x \in V^\bullet \setminus \{0\}$, donne alors $v(x) = 0$ pour tout $v \in V$, ce qui contredit $v_0(x) \neq 0$. L'hypothèse est donc fausse :

$$V_x = \{0\}$$

D'après Q21(b), il existe alors une base de $E$ dans laquelle tout élément de $V$ a une matrice triangulaire supérieure stricte. Avec Q19 ($\dim V \leq \frac{n(n-1)}{2}$), le théorème de Gerstenhaber est établi au rang $n$ ; la récurrence sur $n$ (initialisée en $n = 1$, cas immédiat) achève la démonstration.

$$\boxed{\dim V \leq \frac{n(n-1)}{2}}$$
$$\boxed{\text{Si } \dim V = \frac{n(n-1)}{2}, \text{ tout élément de } V \text{ est strictement triangulaire supérieur dans une base convenable}}$$

> [!METHODE]
> Schéma de la preuve de Gerstenhaber : (1) majorer la dimension par récurrence sur $H = x^\perp$ (Q19) ; (2) en cas d'égalité, montrer que le nilindice générique vaut au moins $n-1$ et que $V_x = \{0\}$ force la triangularisation (Q20–Q21) ; (3) choisir $x \in V^\bullet$ et prouver que $V_x = \{0\}$ forcément, via Q22–Q23 et le lemme B (Q24).

#### Compléments de cours — Partie IV (récurrence sur la dimension, projection orthogonale)

**Le dispositif.** Pour $x \neq 0$ fixé, $E = H \oplus \operatorname{Vect}(x)$ avec $H = \operatorname{Vect}(x)^\perp$, $\dim H = n-1$. Si $u(x) = 0$ (i.e. $u \in W$), alors $u(w) = u(\pi(w))$ pour tout $w$, et l'endomorphisme induit $\bar u = \pi \circ u|_H$ de $H$ vérifie $(\bar u)^k = \pi \circ u^k|_H$ (Q18) : la nilpotence passe au projeté.

**La formule des dimensions.** $\dim V = \dim V_x + \dim Z + \dim \bar V$ (Q14) se lit comme deux théorèmes du rang ; avec $Z = \{a \otimes x : a \in L\}$, $\dim L = \dim Z$ (Q15), on obtient $\dim V = \dim V_x + \dim L + \dim \bar V$, et $\dim V_x + \dim L \leq n-1$ (Q17) par orthogonalité ($V_x \subset L^\perp$ via le lemme A, Q16). D'où $\dim V \leq \frac{n(n-1)}{2}$ (Q19).

**Cas d'égalité.** Toutes les inégalités deviennent des égalités (Q20) : $\bar V$ est le sous-espace nilpotent maximal de $\mathcal{L}(H)$, donc $L^\perp = \operatorname{Vect}(x) \oplus V_x$ contient tous les $v^k(x)$, et le nilindice générique $p$ vaut au moins $n-1$ (Q21(a)). Si de plus $V_x = \{0\}$, la base $(x, B')$ triangularise strictement tous les éléments de $V$ (Q21(b)). Le choix $x \in V^\bullet \setminus \{0\}$ et l'argument Q22–Q24 montrent qu'on a forcément $V_x = \{0\}$, ce qui achève la preuve (Q24).

## Bilan

**Méthodes à retenir** :

- **Partie I** : nilpotent ⟹ valeurs propres nulles ⟹ traces des puissances nulles (Q1) ; $\mathcal{N}_B$ sous-espace nilpotent modèle de dimension $\frac{n(n-1)}{2}$ (Q2) ; nilindices = $\llbracket 1, n\rrbracket$ via les blocs de Jordan (Q3) ; familles $(x, u(x), \ldots, u^{p-1}(x))$ libres par puissances décroissantes de $u$ (Q4) ; si $p \geq n-1$, $\operatorname{Im} u^{p-1} = \operatorname{Im} u \cap \ker u$ est une droite (Q5).
- **Partie II** : en espace euclidien, les endomorphismes d'image dans $\operatorname{Vect}(x)$ sont les $a \otimes x$ (Riesz, Q6) et $\operatorname{tr}(a \otimes x) = (a|x)$ (Q7) ; $(a \otimes x)^2 = (a|x)(a \otimes x)$.
- **Partie III** : développement polynomial de $(u+tv)^k$ (Q8), nilpotence uniforme $u+tv \in V \Rightarrow \nu \leq p$ (Q9), lemme de trace $\operatorname{tr}(u^k v) = 0$ par Q1 + cyclicité (Q10), lemme B (vecteur propre commun) via Vandermonde et Q11 (Q12). **Astuce clé** : un polynôme en $t$ à valeurs dans un sous-espace pour tout $t \in \mathbb{R}$ a tous ses coefficients dans ce sous-espace (Vandermonde).
- **Partie IV** : récurrence sur $n$ par projection orthogonale sur $H = x^\perp$ ; sous-espaces $V_x, W, \bar V, Z$ (Q13) ; $\dim V = \dim V_x + \dim Z + \dim \bar V$ (Q14) ; $Z = \{a \otimes x : a \in L\}$ et $x \in L^\perp$ (Q15) ; lemme A donne $u^k(x) \in L^\perp$ (Q16) ; $\dim V_x + \dim L \leq n-1$ (Q17) ; nilpotence de $\bar V$ (Q18) ; d'où $\dim V \leq \frac{n(n-1)}{2}$ (Q19). En cas d'égalité (Q20–Q21) : $p \geq n-1$, et $V_x = \{0\}$ entraîne la triangularisation stricte. Le choix $x \in V^\bullet$ et Q22–Q24 (Q5 + Vandermonde + lemme B) prouvent $V_x = \{0\}$ (Q24).

**Pré-requis à revoir** : réduction des endomorphismes (valeurs propres, polynôme caractéristique, trace et cyclicité), noyau/image/rang et théorème du rang, familles libres, espaces euclidiens (Riesz, projection orthogonale, $L^\perp$), polynômes à coefficients vectoriels et Vandermonde, matrices triangulaires.

**Questions classiques transposables à d'autres sujets** : Q4–Q5 (familles de Jordan, image de $u^{p-1}$), Q6–Q7 (opérateurs de rang 1 $a \otimes x$ et leur trace), Q9–Q10 (nilpotence uniforme d'un sous-espace + lemme de trace), Q15 (caractérisation de $Z$ par des rang 1), Q17 (somme directe + orthogonalité), Q22–Q23 (génération d'une droite par $v^{q-1}(x)$, argument de Vandermonde sur $v + t v_0$).

**Limites** : le sujet ne comporte aucune figure ; ses notations (nilindice $\nu$, $\otimes$, projection $\pi$, $\oplus$, $\perp$, barres) ont été contrôlées sur l'énoncé original — aucune question ne dépend d'une image, aucune réponse n'a été inventée.
