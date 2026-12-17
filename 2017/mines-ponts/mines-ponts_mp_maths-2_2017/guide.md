# Mines-Ponts MP — Maths 2 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière MP, session 2017 (durée 4 h, calculatrice et tout dispositif électronique interdits). Le sujet est un problème en cinq parties indépendantes, 22 questions, intitulé « Sous-groupes compacts du groupe linéaire » : on y construit le théorème du point fixe de Markov-Kakutani (partie D) et on l'applique pour montrer que tout sous-groupe compact de $GL_n(\mathbb{R})$ est conjugué à un sous-groupe de $O(n)$ (partie E).

**Découpage et notions mobilisées** :

- **Partie A (Q1–Q3)** — matrices symétriques définies positives : réduction des endomorphismes symétriques réels (base orthonormée de vecteurs propres), spectre, factorisation $S = R^T R$ (Q2), convexité (Q3) ;
- **Partie B (Q4–Q6)** — préliminaires topologiques : enveloppe convexe d'un compact (Q4), endomorphismes conservant l'orthogonalité (Q5), compacité de $O(n)$ pour le produit scalaire de Hilbert-Schmidt $\langle A, B\rangle = \mathrm{Tr}(A^T B)$ (Q6) ;
- **Partie C (Q7–Q10)** — compacité en dimension finie : suites $\delta$-séparées (Q7), recouvrement fini par des boules (Q8), nombre de Lebesgue (Q9), propriété des intersections finies (Q10) ;
- **Partie D (Q11–Q18)** — Markov-Kakutani : norme invariante $N_G$ et stricte convexité (Q11–Q12), moyennes de Cesàro et point fixe (Q13–Q14), alignement strict (Q15–Q17), point fixe commun (Q18) ;
- **Partie E (Q19–Q22)** — application : $\varphi_A(M) = A^T M A$, $K = \mathrm{Conv}\{A^T A\}$, conjugaison dans $O(n)$, et le corollaire $K = O(n)$.

**Difficulté et gestion du temps** : 4 h pour 22 questions, soit environ 10 minutes par question en moyenne. Les parties A, B, C sont des questions de cours bien balisées (à ne pas manquer : Q1–Q4, Q6–Q8). La partie D est le cœur du problème : Q11–Q13 sont abordables, Q15–Q17 demandent de bien manipuler le cas d'égalité de l'inégalité triangulaire. La partie E réutilise intégralement D et B (Q5 en particulier en Q22). **Questions transposables classiques** : Q4 (compacité de Conv), Q5 (orthogonalité), Q8–Q10 (compacité), Q13 (point fixe par moyennes), Q21 (conjugaison dans $O(n)$).

**Limite de la source** : extraction texte avec quelques glyphes dégradés rétablis d'après le contexte (voir la revue) ; aucune figure dans l'énoncé, donc aucune question ne dépend d'un document image.

## A — Préliminaires sur les matrices symétriques

Cette partie établit les trois faits de base sur $S_n^{++}(\mathbb{R})$ qui serviront en E : caractérisation spectrale (Q1), factorisation $S = R^T R$ (Q2), convexité (Q3). **Rappel de cours** : toute matrice symétrique réelle est diagonalisable dans une base orthonormée — il existe $P \in O(n)$ telle que $S = P^T D P$ avec $D$ diagonale réelle ; les valeurs propres sont réelles. Une matrice symétrique $S$ est dite définie positive si $X^T S X > 0$ pour tout $X \neq 0$.

### Q1
> [!INDICATION]
> Passer dans une base orthonormée de vecteurs propres de $S$ (réduction des matrices symétriques réelles).

> [!INDICATION]
> Exprimer $X^T S X$ en fonction des coordonnées de $Y = P X$ dans la base propre et des valeurs propres $\lambda_i$.

> [!INDICATION]
> Pour la réciproque, évaluer la forme quadratique sur chaque vecteur de la base propre.

#### Solution
$S \in S_n(\mathbb{R})$ est diagonalisable dans une base orthonormée : il existe $P \in O(n)$ et $D = \mathrm{diag}(\lambda_1,\dots,\lambda_n)$ telles que $S = P^T D P$, et le spectre de $S$ est $\{\lambda_1,\dots,\lambda_n\}$. Pour $X \in M_{n,1}(\mathbb{R})$, posons $Y = P X$ ; alors $X \neq 0 \iff Y \neq 0$ et

$$\begin{aligned}
X^T S X &= Y^T D Y \\
&= \sum_{i=1}^n \lambda_i y_i^2.
\end{aligned}$$

Si tous les $\lambda_i$ sont strictement positifs, alors pour $X \neq 0$ (au moins un $y_i \neq 0$) :

$$X^T S X = \sum_{i=1}^n \lambda_i y_i^2 > 0$$

donc $S$ est définie positive.

Réciproquement, si $S$ est définie positive, pour chaque $i$ le vecteur $X = P^T e_i$ est non nul, donc

$$\lambda_i = e_i^T D e_i = X^T S X > 0.$$

$$\boxed{S \in S_n^{++}(\mathbb{R}) \iff \mathrm{Sp}(S) \subset \mathbb{R}_+^*.}$$

> [!METHODE]
> Pour une matrice symétrique, « définie positive » et « valeurs propres strictement positives » sont équivalentes : c'est le critère spectral usuel, à retenir tel quel.

### Q2
> [!INDICATION]
> Utiliser Q1 : toutes les valeurs propres de $S$ sont strictement positives, donc on peut prendre leurs racines carrées.

> [!INDICATION]
> Poser $R = D^{1/2} P$ où $D^{1/2}$ est la matrice diagonale des $\sqrt{\lambda_i}$ ; vérifier que $R$ est inversible.

> [!INDICATION]
> Réciproque : pour $S = R^T R$, reconnaître une norme au carré.

#### Solution
Si $S \in S_n^{++}(\mathbb{R})$, avec les notations de Q1 les $\lambda_i$ sont $> 0$. Posons $D^{1/2} = \mathrm{diag}(\sqrt{\lambda_1},\dots,\sqrt{\lambda_n})$ et $R = D^{1/2} P$. Alors

$$R^T R = P^T D^{1/2} D^{1/2} P = P^T D P = S$$

et $\det R = \det(D^{1/2})\,\det P = \pm(\lambda_1\cdots\lambda_n)^{1/2} \neq 0$, donc $R \in GL_n(\mathbb{R})$.

Réciproquement, si $S = R^T R$ avec $R \in GL_n(\mathbb{R})$, alors $S^T = S$, donc $S \in S_n(\mathbb{R})$, et pour $X \neq 0$ on a $R X \neq 0$, d'où

$$X^T S X = X^T R^T R X = \|R X\|^2 > 0.$$

Ainsi $R^T R \in S_n^{++}(\mathbb{R})$.

> [!METHODE]
> $S = R^T R$ est la « racine carrée » matricielle de $S$ : elle ramène toute question sur $S_n^{++}$ à une congruence. C'est cette factorisation qui sera utilisée en Q21 pour changer de produit scalaire.

### Q3
> [!INDICATION]
> Revenir à la définition : pour $X \neq 0$, minorer $X^T((1-\lambda)S + \lambda T)X$.

> [!INDICATION]
> Les deux termes $(1-\lambda) X^T S X$ et $\lambda X^T T X$ sont positifs ou nuls ; discuter selon que $\lambda$ vaut 0, 1 ou est strictement entre les deux.

#### Solution
Soient $S, T \in S_n^{++}(\mathbb{R})$ et $\lambda \in [0,1]$. La matrice $A = (1-\lambda)S + \lambda T$ est symétrique. Pour $X \neq 0$ :

$$X^T A X = (1-\lambda)\, X^T S X + \lambda\, X^T T X.$$

Les deux termes sont positifs ou nuls, et au moins l'un est strictement positif (si $\lambda < 1$, le premier ; si $\lambda = 1$, le second), donc $X^T A X > 0$ : $A \in S_n^{++}(\mathbb{R})$.

$$\boxed{S_n^{++}(\mathbb{R}) \text{ est convexe}.}$$

> [!PIEGE]
> Ne pas oublier le cas $\lambda = 0$ (ou $\lambda = 1$) : la stricte positivité vient alors d'un seul des deux termes.

## B — Autres préliminaires

Trois questions indépendantes : compacité de l'enveloppe convexe d'un compact (Q4), structure des endomorphismes conservant l'orthogonalité (Q5), compacité de $O(n)$ (Q6). **Rappel de cours** : en dimension finie, un compact est un fermé borné ; l'image d'un compact par une application continue est compacte ; un produit fini de compacts est compact ; en espace métrique, compact équivaut à séquentiellement compact. Un endomorphisme orthogonal conserve la norme, donc le produit scalaire (polarisation).

### Q4
> [!INDICATION]
> Définir $\varphi((\lambda_i), (x_i)) = \sum \lambda_i x_i$ et reconnaître la caractérisation admise de $\mathrm{Conv}(K)$.

> [!INDICATION]
> Montrer que le simplexe $H$ est compact (fermé borné de $\mathbb{R}^{n+1}$) et que $\varphi$ est continue.

> [!INDICATION]
> Conclure : $\mathrm{Conv}(K)$ est l'image du compact $H \times K^{n+1}$ par $\varphi$ continue.

#### Solution
On définit $\varphi : \mathbb{R}^{n+1} \times E^{n+1} \to E$ par

$$\varphi\big((\lambda_1,\dots,\lambda_{n+1}), (x_1,\dots,x_{n+1})\big) = \sum_{i=1}^{n+1} \lambda_i x_i.$$

D'après la caractérisation admise de l'enveloppe convexe :

$$\mathrm{Conv}(K) = \Big\{ \sum_{i=1}^{n+1} \lambda_i x_i : x_i \in K,\ (\lambda_i) \in H \Big\} = \varphi(H \times K^{n+1}).$$

$H = \{\lambda \in (\mathbb{R}_+)^{n+1} : \sum \lambda_i = 1\}$ est fermé (intersection du fermé $(\mathbb{R}_+)^{n+1}$ avec la fibre au-dessus du fermé $\{1\}$ de la forme linéaire continue $\lambda \mapsto \sum \lambda_i$) et borné ($0 \le \lambda_i \le 1$), donc compact. $K^{n+1}$, produit fini de compacts, est compact, donc $H \times K^{n+1}$ est compact. $\varphi$ est continue, somme finie d'applications bilinéaires continues $(\lambda_i, x_i) \mapsto \lambda_i x_i$. L'image d'un compact par une application continue est compacte :

$$\boxed{\mathrm{Conv}(K) = \varphi(H \times K^{n+1}) \text{ est un compact de } E.}$$

> [!METHODE]
> Pour montrer qu'une enveloppe convexe est compacte : l'écrire comme image continue d'un produit de compacts (simplexe × produit du compact). C'est le résultat clé de Q20.

### Q5
> [!INDICATION]
> Dans une base orthonormée $(e_i)$, utiliser les vecteurs $e_1 + e_i$ et $e_1 - e_i$, qui sont orthogonaux, pour montrer que $\|g(e_i)\|$ ne dépend pas de $i$.

> [!INDICATION]
> En déduire aussi que les $g(e_i)$ sont deux à deux orthogonaux (les $e_i$ le sont).

> [!INDICATION]
> Calculer $\|g(x)\|^2$ pour $x = \sum x_i e_i$ ; conclure en posant $h = g/k$ si $k > 0$.

#### Solution
Soit $(e_1,\dots,e_n)$ une base orthonormée de $E$. Pour $i \in \{2,\dots,n\}$, $\langle e_1 + e_i, e_1 - e_i\rangle = \|e_1\|^2 - \|e_i\|^2 = 0$, donc par hypothèse :

$$\begin{aligned}
\langle g(e_1+e_i), g(e_1-e_i)\rangle &= 0 \\
\|g(e_1)\|^2 - \|g(e_i)\|^2 &= 0,
\end{aligned}$$

d'où $\|g(e_i)\| = \|g(e_1)\| =: k \ge 0$ pour tout $i$. De plus, pour $i \neq j$, $\langle e_i, e_j\rangle = 0$ donne $\langle g(e_i), g(e_j)\rangle = 0$.

Pour $x = \sum x_i e_i \in E$ :

$$\begin{aligned}
\|g(x)\|^2 &= \sum_{i=1}^n x_i^2 \|g(e_i)\|^2 + 2\sum_{i<j} x_i x_j \langle g(e_i), g(e_j)\rangle \\
&= k^2 \sum_{i=1}^n x_i^2 \\
&= k^2 \|x\|^2.
\end{aligned}$$

Donc $\|g(x)\| = k\|x\|$ pour tout $x \in E$. Si $k = 0$, $g = 0$. Si $k > 0$, posons $h = k^{-1} g$ : alors $\|h(x)\| = \|x\|$ pour tout $x$, donc $h$ conserve le produit scalaire (identité de polarisation) et $h \in O(E)$. Dans les deux cas, $g$ est la composée d'une homothétie de rapport $k$ et d'un endomorphisme orthogonal :

$$\boxed{\exists k \geq 0,\ \forall x \in E,\ \|g(x)\| = k\|x\|}$$

$$\boxed{g = k \cdot h \text{ avec } h \in O(E)}$$

> [!PIEGE]
> L'astuce $e_1 \pm e_i$ ne donne que l'égalité des normes ; il faut aussi utiliser $e_i \perp e_j$ ($i \neq j$) pour obtenir l'orthogonalité des $g(e_i)$, sinon le calcul de $\|g(x)\|^2$ ne se simplifie pas.

> [!METHODE]
> Retenir : « conserve l'orthogonalité » ⟹ « homothétie × orthogonal ». C'est ce résultat qui fera conclure Q22.

### Q6
> [!INDICATION]
> Vérifier que $O(n) = \{A : A^T A = I_n\}$ est un sous-groupe de $GL_n(\mathbb{R})$ (stabilité par produit et inverse).

> [!INDICATION]
> Écrire $O(n)$ comme image réciproque de $\{I_n\}$ par l'application continue $A \mapsto A^T A$ : c'est un fermé.

> [!INDICATION]
> Bornitude : les colonnes de $A \in O(n)$ forment une base orthonormée, donc $\mathrm{Tr}(A^T A) = n$. Conclure (fermé borné en dimension finie).

#### Solution
$O(n) = \{A \in M_n(\mathbb{R}) : A^T A = I_n\}$. C'est un sous-groupe de $GL_n(\mathbb{R})$ : $I_n \in O(n)$ ; si $A, B \in O(n)$, $(AB)^T(AB) = B^T A^T A B = B^T B = I_n$ ; et $A^T = A^{-1} \in O(n)$.

$O(n) = f^{-1}(\{I_n\})$ où $f : A \mapsto A^T A$ est continue, donc $O(n)$ est fermé dans $M_n(\mathbb{R})$. Il est borné : si $A \in O(n)$, ses colonnes forment une base orthonormée de $\mathbb{R}^n$, donc $|a_{ij}| \le 1$ pour tous $i, j$, et en particulier

$$\|A\|_F^2 = \mathrm{Tr}(A^T A) = \mathrm{Tr}(I_n) = n.$$

Fermé et borné dans $M_n(\mathbb{R}) \simeq \mathbb{R}^{n^2}$ (dimension finie), $O(n)$ est compact :

$$\boxed{O(n) \text{ est un sous-groupe compact de } GL_n(\mathbb{R}).}$$

## C — Quelques propriétés de la compacité

Cette partie rassemble les outils de compacité utilisés en D : une suite $\delta$-séparée n'a pas de limite d'extraction (Q7), tout compact est recouvrable par un nombre fini de boules de rayon $\delta$ (Q8), tout recouvrement ouvert d'un compact admet un nombre de Lebesgue $\varepsilon$ et un sous-recouvrement fini (Q9), propriété des intersections finies (Q10). **Rappel de cours** : en espace métrique, compact équivaut à séquentiellement compact ; une suite convergente est de Cauchy ; l'inégalité triangulaire donne $B(x, r) \subset B(y, r + \|x - y\|)$.

### Q7
> [!INDICATION]
> Par l'absurde : une suite extraite convergente est de Cauchy, ce qui contredit la séparation $\|x_n - x_p\| > \delta$.

#### Solution
Raisonnons par l'absurde : supposons qu'il existe une extractrice $\varphi$ telle que $x_{\varphi(k)} \to \ell \in E$. Toute suite convergente est de Cauchy : pour $\varepsilon = \delta > 0$, il existe $K$ tel que pour tous $k, p \ge K$ :

$$\|x_{\varphi(k)} - x_{\varphi(p)}\| < \delta.$$

Mais pour $k \neq p$, $\varphi(k) \neq \varphi(p)$, et l'hypothèse de l'énoncé donne $\|x_{\varphi(k)} - x_{\varphi(p)}\| > \delta$ : contradiction. La suite $(x_n)$ n'admet donc aucune suite extraite convergente.

### Q8
> [!INDICATION]
> Raisonnement par l'absurde : si aucun recouvrement fini par des boules de rayon $\delta$ n'existe, construire par récurrence une suite $(x_p)$ de $K$ telle que $x_{p+1} \notin \bigcup_{i \le p} B(x_i, \delta)$.

> [!INDICATION]
> Cette suite vérifie $\|x_n - x_p\| \ge \delta$ pour $n \neq p$ : appliquer Q7 (avec $\delta/2$).

> [!INDICATION]
> Contradiction : une suite à valeurs dans le compact $K$ admet une suite extraite convergente.

#### Solution
Raisonnons par l'absurde : supposons que pour tout $p \ge 1$ et tous $x_1,\dots,x_p \in E$, $K \not\subset \bigcup_{i=1}^p B(x_i, \delta)$. On construit alors par récurrence une suite $(x_p)$ d'éléments de $K$ telle que $x_{p+1} \in K \setminus \bigcup_{i=1}^p B(x_i, \delta)$ (possible car $K$ n'est pas recouvert par ces boules ; on prend $x_1 \in K$ quelconque). Alors, pour $n > p$, $x_n \notin B(x_p, \delta)$, donc $\|x_n - x_p\| \ge \delta > \delta/2$. D'après Q7 (appliquée avec $\delta/2$), la suite $(x_p)$ n'admet aucune suite extraite convergente. Pourtant $(x_p)$ est à valeurs dans le compact $K$, donc elle admet une suite extraite convergente (en espace métrique, compact équivaut à séquentiellement compact) : contradiction.

Il existe donc $p \ge 1$ et $x_1,\dots,x_p \in K$ tels que

$$\boxed{K \subset \bigcup_{i=1}^p B(x_i, \delta).}$$

> [!PIEGE]
> La suite construite doit être à valeurs dans $K$ (et pas seulement dans $E$) pour conclure par compacité séquentielle ; c'est pourquoi on choisit $x_{p+1} \in K \setminus \bigcup B(x_i, \delta)$.

### Q9
> [!INDICATION]
> Nombre de Lebesgue : par l'absurde, pour $\varepsilon = 1/n$ choisir $x_n \in K$ tel que $B(x_n, 1/n)$ n'est contenu dans aucun $U_i$, puis extraire une suite convergente $x_{\varphi(n)} \to x \in K$.

> [!INDICATION]
> Comme $x \in U_{i_0}$ pour un $i_0$, choisir $r > 0$ avec $B(x, r) \subset U_{i_0}$ ; pour $n$ grand, $B(x_{\varphi(n)}, 1/\varphi(n)) \subset B(x, r)$ par l'inégalité triangulaire.

> [!INDICATION]
> Recouvrement fini : appliquer Q8 avec $\delta = \varepsilon$ (centres dans $K$), puis la propriété du nombre de Lebesgue en chaque centre.

#### Solution
**Nombre de Lebesgue.** Par l'absurde, supposons que pour tout $\varepsilon > 0$ il existe $x \in K$ tel que pour tout $i \in I$, $B(x, \varepsilon) \not\subset U_i$. Appliqué à $\varepsilon = 1/n$, cela fournit $x_n \in K$ tel que pour tout $i \in I$, $B(x_n, 1/n) \not\subset U_i$. $K$ étant compact, il existe une extractrice $\varphi$ telle que $x_{\varphi(n)} \to x \in K$. Puisque $K \subset \bigcup_{i \in I} U_i$, il existe $i_0 \in I$ avec $x \in U_{i_0}$ ; $U_{i_0}$ étant ouvert, il existe $r > 0$ tel que $B(x, r) \subset U_{i_0}$. Pour $n$ assez grand, $\|x_{\varphi(n)} - x\| < r/2$ et $1/\varphi(n) < r/2$ ; alors pour tout $y \in B(x_{\varphi(n)}, 1/\varphi(n))$ :

$$\|y - x\| \le \|y - x_{\varphi(n)}\| + \|x_{\varphi(n)} - x\| < \frac{1}{\varphi(n)} + \frac{r}{2} < r,$$

donc $B(x_{\varphi(n)}, 1/\varphi(n)) \subset B(x, r) \subset U_{i_0}$, ce qui contredit le choix de $x_{\varphi(n)}$. Ainsi :

$$\exists \varepsilon > 0,\ \forall x \in K,\ \exists i \in I,\ B(x, \varepsilon) \subset U_i.$$

**Recouvrement fini.** D'après Q8 (les centres peuvent être choisis dans $K$), il existe $p \ge 1$ et $x_1,\dots,x_p \in K$ tels que $K \subset \bigcup_{j=1}^p B(x_j, \varepsilon)$. Pour chaque $j$, la propriété ci-dessus donne $i_j \in I$ tel que $B(x_j, \varepsilon) \subset U_{i_j}$. Donc

$$\boxed{K \subset \bigcup_{k=1}^p U_{i_k}.}$$

> [!METHODE]
> Le nombre de Lebesgue $\varepsilon$ d'un recouvrement ouvert d'un compact est l'outil standard pour passer d'une propriété locale (tout point a une boule contenue dans un ouvert du recouvrement) à un recouvrement fini.

### Q10
> [!INDICATION]
> Passer aux complémentaires : $U_i = E \setminus F_i$ est ouvert et $K \subset \bigcup_{i \in I} U_i$.

> [!INDICATION]
> Appliquer Q9 pour extraire un sous-recouvrement fini, puis prendre les complémentaires.

#### Solution
Pour $i \in I$, posons $U_i = E \setminus F_i$ ; c'est un ouvert de $E$ car $F_i$ est fermé. L'hypothèse $\bigcap_{i \in I} F_i = \varnothing$ équivaut à $K \subset \bigcup_{i \in I} U_i$. D'après Q9, il existe une sous-famille finie $(U_{i_1},\dots,U_{i_p})$ telle que $K \subset \bigcup_{k=1}^p U_{i_k}$. Alors, puisque $F_{i_k} \subset K$ :

$$\bigcap_{k=1}^p F_{i_k} = K \setminus \bigcup_{k=1}^p U_{i_k} \subset K \setminus K = \varnothing.$$

$$\boxed{\bigcap_{k=1}^p F_{i_k} = \varnothing.}$$

> [!METHODE]
> C'est la contraposée de la compacité : une famille de fermés d'un compact d'intersection vide admet une sous-famille finie d'intersection vide — la « propriété des intersections finies », qui servira en Q18.

## D — Théorème du point fixe de Markov-Kakutani

C'est le cœur du problème. On munit $E$ de la norme invariante $N_G(x) = \sup_{u \in G} \|u(x)\|$ (Q11), on montre qu'elle est strictement convexe (Q12), puis on fait « tendre vers la moyenne » un endomorphisme $u$ stabilisant un compact convexe $K$ via les moyennes de Cesàro (Q13–Q14), et on en déduit un point fixe commun à un sous-groupe compact (Q18). **Rappel de cours** : le sup d'une fonction continue sur un compact est atteint (c'est un max) ; pour une norme euclidienne, le cas d'égalité $\|a + b\| = \|a\| + \|b\|$ avec $a \neq 0$ équivaut à $b = \lambda a$, $\lambda \ge 0$ (stricte convexité de la boule unité euclidienne).

### Q11
> [!INDICATION]
> Pour $x$ fixé, $u \mapsto \|u(x)\|$ est continue sur le compact $G$ : le sup est un max, donc $N_G(x)$ est bien définie.

> [!INDICATION]
> Vérifier les trois axiomes ; utiliser $\mathrm{Id} \in G$ pour la séparation ($N_G(x) = 0 \implies x = 0$).

#### Solution
Pour $x \in E$ fixé, l'application $u \mapsto \|u(x)\|$ est continue sur $G$ (composée de l'évaluation $u \mapsto u(x)$, linéaire donc continue en dimension finie, et de la norme). $G$ étant compact, cette application y atteint son maximum :

$$N_G(x) = \max_{u \in G} \|u(x)\|$$

est bien définie et finie.

Vérifions les axiomes de norme.

- Positivité : $N_G(x) \ge 0$ ; si $N_G(x) = 0$, comme $\mathrm{Id} \in G$, $\|x\| = \|\mathrm{Id}(x)\| \le N_G(x) = 0$, donc $x = 0$. Réciproquement $N_G(0) = 0$.
- Homogénéité : pour $\lambda \in \mathbb{R}$, $N_G(\lambda x) = \max_u \|\lambda u(x)\| = |\lambda| \max_u \|u(x)\| = |\lambda| N_G(x)$.
- Inégalité triangulaire : pour $x, y \in E$,

$$\begin{aligned}
N_G(x+y) &= \max_{u \in G} \|u(x) + u(y)\| \\
&\le \max_{u \in G} \big(\|u(x)\| + \|u(y)\|\big) \\
&\le \max_{u \in G} \|u(x)\| + \max_{u \in G} \|u(y)\| \\
&= N_G(x) + N_G(y).
\end{aligned}$$

$$\boxed{N_G \text{ est une norme sur } E.}$$

### Q12
> [!INDICATION]
> Invariance : pour $u \in G$, la translation $v \mapsto vu$ bijecte $G$, donc $N_G(u(x)) = N_G(x)$.

> [!INDICATION]
> Égalité dans la triangulaire : choisir $u_0$ réalisant le max de $\|u(x+y)\|$, puis enchaîner $\|u_0(x)+u_0(y)\| \le \|u_0(x)\| + \|u_0(y)\| \le N_G(x) + N_G(y)$.

> [!INDICATION]
> Conclure avec le cas d'égalité de la norme euclidienne : $u_0(y) = \lambda u_0(x)$, $\lambda \ge 0$ (penser que $\|u_0(x)\| = N_G(x) > 0$). La réciproque est immédiate.

#### Solution
**Invariance.** Soit $u \in G$. L'application $v \mapsto v u$ est une bijection de $G$ sur lui-même, donc

$$N_G(u(x)) = \max_{v \in G} \|v(u(x))\| = \max_{w \in G} \|w(x)\| = N_G(x).$$

**Caractérisation de l'égalité.** Soient $x \neq 0$, $y \in E$, et supposons $N_G(x+y) = N_G(x) + N_G(y)$. Par continuité de $u \mapsto \|u(x+y)\|$ et compacité de $G$, il existe $u_0 \in G$ tel que $N_G(x+y) = \|u_0(x+y)\|$. Alors

$$\begin{aligned}
N_G(x) + N_G(y) &= \|u_0(x) + u_0(y)\| \\
&\le \|u_0(x)\| + \|u_0(y)\| \\
&\le N_G(x) + N_G(y),
\end{aligned}$$

donc il y a égalité à chaque étape ; en particulier $\|u_0(x)+u_0(y)\| = \|u_0(x)\| + \|u_0(y)\|$ et $\|u_0(x)\| = N_G(x) > 0$. Le cas d'égalité de l'inégalité triangulaire pour une norme euclidienne ($a \neq 0$) est : $b = \lambda a$ avec $\lambda \ge 0$. Appliqué à $a = u_0(x)$, $b = u_0(y)$, il existe $\lambda \ge 0$ tel que $u_0(y) = \lambda u_0(x)$, d'où $y = \lambda x$.

Réciproquement, si $y = \lambda x$ avec $\lambda \ge 0$ :

$$N_G(x+y) = N_G((1+\lambda)x) = (1+\lambda)N_G(x) = N_G(x) + N_G(y).$$

$$\boxed{\forall x \neq 0,\ \forall y \in E,\quad N_G(x+y) = N_G(x) + N_G(y) \iff \exists \lambda \geq 0,\ y = \lambda x.}$$

> [!PIEGE]
> Sans la compacité de $G$, le sup ne serait pas atteint et l'argument s'effondre ; c'est aussi pourquoi on a besoin de $x \neq 0$ (pour que $u_0(x) \neq 0$ et que le cas d'égalité euclidien s'applique).

> [!METHODE]
> $N_G$ est une norme euclidienne invariante **strictement convexe** : l'égalité dans la triangulaire force l'alignement. C'est cette stricte convexité qui produira l'alignement en Q15–Q16.

### Q13
> [!INDICATION]
> $x_n$ est une combinaison convexe des $u^i(x) \in K$ : conclure $x_n \in K$ par convexité, puis extraire une suite convergente (compacité séquentielle de $K$).

> [!INDICATION]
> Télescopage : écrire $u(x_n) - x_n$ en décalant l'indice de la somme.

> [!INDICATION]
> Majorer par $\mathrm{diam}(K)/(n+1)$, puis passer à la limite sur la suite extraite avec la continuité de $u$.

#### Solution
**Valeurs dans $K$.** Par récurrence, $u^i(x) \in K$ pour tout $i \ge 0$ ($u^0(x) = x \in K$ et $u(K) \subset K$). Les coefficients $1/(n+1)$ sont positifs de somme 1, donc $x_n$ est une combinaison convexe d'éléments de $K$ : par convexité de $K$, $x_n \in K$.

**Suite extraite convergente.** $K$ compact en espace métrique est séquentiellement compact : il existe une extractrice $\varphi$ et $a \in K$ tels que $x_{\varphi(n)} \to a$.

**Majoration.** On a

$$\begin{aligned}
u(x_n) &= \frac{1}{n+1}\sum_{i=0}^n u^{i+1}(x) = \frac{1}{n+1}\sum_{i=1}^{n+1} u^i(x) \\
u(x_n) - x_n &= \frac{u^{n+1}(x) - x}{n+1},
\end{aligned}$$

donc, puisque $u^{n+1}(x), x \in K$ :

$$\|u(x_n) - x_n\| = \frac{\|u^{n+1}(x) - x\|}{n+1} \le \frac{\mathrm{diam}(K)}{n+1} \le \frac{\mathrm{diam}(K)}{n}.$$

**Point fixe.** Par continuité de $u$, $u(x_{\varphi(n)}) \to u(a)$. Alors

$$\begin{aligned}
\|u(a) - a\| &\le \|u(a) - u(x_{\varphi(n)})\| + \|u(x_{\varphi(n)}) - x_{\varphi(n)}\| + \|x_{\varphi(n)} - a\| \\
&\le \|u(a) - u(x_{\varphi(n)})\| + \frac{\mathrm{diam}(K)}{\varphi(n)} + \|x_{\varphi(n)} - a\| \xrightarrow[n\to\infty]{} 0.
\end{aligned}$$

Donc $u(a) = a$ : $a$ est un point fixe de $u$.

> [!METHODE]
> Moyennes de Cesàro : si $u$ stabilise un compact convexe $K$, les moyennes $x_n = \frac{1}{n+1}\sum_{i=0}^n u^i(x)$ sont presque invariantes ($\|u(x_n) - x_n\| = O(1/n)$) et toute valeur d'adhérence est un point fixe. C'est le ressort de tout Markov-Kakutani.

### Q14
> [!INDICATION]
> $u(x) = \frac1r \sum u_i(x)$ est une combinaison convexe des $u_i(x) \in K$ : $K$ est stable par $u$.

> [!INDICATION]
> Appliquer Q13 à cet endomorphisme $u$.

#### Solution
Pour $x \in K$, chaque $u_i(x) \in K$ et $u(x) = \frac{1}{r}\sum_{i=1}^r u_i(x)$ est une combinaison convexe d'éléments de $K$, donc $u(x) \in K$ : $K$ est stable par $u$. Comme $u \in L(E)$, la question Q13 s'applique : il existe $a \in K$ tel que

$$\boxed{u(a) = a.}$$

### Q15
> [!INDICATION]
> Comme $u(a) = a$, on a $\sum_{i=1}^r u_i(a) = r a$ ; utiliser l'invariance $N_G(u_i(a)) = N_G(a)$ (Q12) pour obtenir la première égalité.

> [!INDICATION]
> Pour la seconde, découper la somme $\sum u_i(a)$ en $u_j(a) + \sum_{i \neq j} u_i(a)$ et enchaîner les inégalités triangulaires.

> [!INDICATION]
> Les deux bouts de la chaîne sont égaux à $r N_G(a)$ : il y a égalité partout.

#### Solution
Puisque $u(a) = a$ et $u = \frac{1}{r}\sum_{i=1}^r u_i$, on a $\sum_{i=1}^r u_i(a) = r a$. Par invariance (Q12), $N_G(u_i(a)) = N_G(a)$ pour tout $i$, donc

$$N_G\Big(\frac{1}{r}\sum_{i=1}^r u_i(a)\Big) = N_G(a) = \frac{1}{r}\sum_{i=1}^r N_G(u_i(a)).$$

Fixons $j \in \{1,\dots,r\}$. En découpant la somme $\sum_{i=1}^r u_i(a) = r a$ en $u_j(a) + \sum_{i \neq j} u_i(a)$, l'inégalité triangulaire donne

$$\begin{aligned}
r N_G(a) &= N_G\Big(u_j(a) + \sum_{i \neq j} u_i(a)\Big) \\
&\le N_G(u_j(a)) + N_G\Big(\sum_{i \neq j} u_i(a)\Big) \\
&\le N_G(u_j(a)) + \sum_{i \neq j} N_G(u_i(a)) \\
&= r N_G(a),
\end{aligned}$$

donc il y a égalité partout :

$$\boxed{N_G\Big(u_j(a) + \sum_{i \neq j} u_i(a)\Big) = N_G(u_j(a)) + N_G\Big(\sum_{i \neq j} u_i(a)\Big).}$$

### Q16
> [!INDICATION]
> Appliquer Q12 à $x = u_j(a)$ (non nul si $a \neq 0$) et $y = \sum_{i \neq j} u_i(a)$, dont on vient de montrer l'égalité triangulaire.

> [!INDICATION]
> On obtient $\sum_{i \neq j} u_i(a) = \lambda_j u_j(a)$ avec $\lambda_j \ge 0$, d'où $u(a) = \frac{1+\lambda_j}{r} u_j(a)$.

> [!INDICATION]
> Pour montrer $\lambda_j > 0$ : écrire $a = \frac{1+\lambda_j}{r} u_j(a)$ (car $u(a) = a$) et appliquer $N_G$ ; comme $N_G(a) > 0$ si $a \neq 0$, on trouve $\lambda_j = r - 1 > 0$. Le cas $a = 0$ est trivial.

#### Solution
Fixons $j$. Si $a = 0$, on peut prendre $\lambda_j = 1$. Supposons $a \neq 0$ ; alors $u_j(a) \neq 0$. D'après Q15, on a l'égalité de la triangulaire pour $x = u_j(a) \neq 0$ et $y = \sum_{i \neq j} u_i(a)$ ; par Q12, il existe $\lambda_j \ge 0$ tel que

$$\sum_{i \neq j} u_i(a) = \lambda_j u_j(a).$$

Alors $r u(a) = u_j(a) + \sum_{i \neq j} u_i(a) = (1+\lambda_j) u_j(a)$, donc

$$u(a) = \frac{1+\lambda_j}{r}\, u_j(a).$$

Comme $u(a) = a$, en appliquant $N_G$ et l'invariance $N_G(u_j(a)) = N_G(a)$ :

$$N_G(a) = \frac{1+\lambda_j}{r} N_G(a).$$

Puisque $a \neq 0$, $N_G(a) > 0$, donc $1 + \lambda_j = r$, soit $\lambda_j = r - 1 > 0$ (car $r \ge 2$). Dans tous les cas :

$$\boxed{\exists \lambda_j > 0,\quad u(a) = \frac{1+\lambda_j}{r}\, u_j(a).}$$

> [!PIEGE]
> Q12 ne fournit a priori qu'un $\lambda_j \ge 0$ ; la stricte positivité vient de la comparaison des $N_G$ (et de $r > 1$), pas de Q12 seule.

### Q17
> [!INDICATION]
> Repartir de $u(a) = \frac{1+\lambda_j}{r} u_j(a)$ avec $\lambda_j > 0$, et utiliser $u(a) = a$.

> [!INDICATION]
> Appliquer $N_G$ à $a = \frac{1+\lambda_j}{r} u_j(a)$ : si $a \neq 0$, $N_G(a) > 0$ force $\frac{1+\lambda_j}{r} = 1$, donc $u_j(a) = a$. Le cas $a = 0$ est immédiat.

#### Solution
D'après Q16, $u(a) = \frac{1+\lambda_j}{r} u_j(a)$ avec $\lambda_j > 0$, et $u(a) = a$. Donc $a = \frac{1+\lambda_j}{r} u_j(a)$. En appliquant $N_G$ :

$$N_G(a) = \frac{1+\lambda_j}{r} N_G(u_j(a)) = \frac{1+\lambda_j}{r} N_G(a).$$

Si $a \neq 0$, $N_G(a) > 0$ donc $\frac{1+\lambda_j}{r} = 1$ et $u_j(a) = a$. Si $a = 0$, $u_j(a) = 0 = a$. Dans les deux cas :

$$\boxed{\forall j \in \{1,\dots,r\},\ u_j(a) = a.}$$

> [!METHODE]
> Bilan de Q14–Q17 : un barycentre fini d'éléments de $G$ admet un point fixe commun à tous les $u_i$. C'est le lemme de Markov.

### Q18
> [!INDICATION]
> Pour $u \in G$, poser $F_u = \{x \in K : u(x) = x\}$ ; c'est un fermé de $E$ contenu dans $K$ (continuité de $x \mapsto u(x) - x$).

> [!INDICATION]
> Montrer la propriété des intersections finies : pour $u_1,\dots,u_r \in G$, Q14–Q17 donnent un point commun à tous les $F_{u_i}$.

> [!INDICATION]
> Conclure par la contraposée de Q10 : si $\bigcap_{u \in G} F_u = \varnothing$, une sous-famille finie aurait déjà intersection vide.

#### Solution
Pour $u \in G$, posons $F_u = \{x \in K : u(x) = x\} = K \cap (u - \mathrm{Id})^{-1}(\{0\})$. L'application $x \mapsto u(x) - x$ est continue et $\{0\}$ est fermé, donc $F_u$ est un fermé de $E$ contenu dans $K$.

Montrons que la famille $(F_u)_{u \in G}$ a la propriété des intersections finies. Soient $u_1,\dots,u_r \in G$. $K$ est stable par chaque $u_i$, donc Q14–Q17 fournissent $a \in K$ tel que $u_i(a) = a$ pour tout $i$, c'est-à-dire $a \in \bigcap_{i=1}^r F_{u_i}$ : cette intersection est non vide.

Si $\bigcap_{u \in G} F_u$ était vide, Q10 donnerait une sous-famille finie d'intersection vide, contredisant la propriété des intersections finies. Donc $\bigcap_{u \in G} F_u \neq \varnothing$ :

$$\boxed{\exists a \in K,\ \forall u \in G,\ u(a) = a.}$$

> [!METHODE]
> C'est le théorème de Markov-Kakutani : tout sous-groupe compact de $GL(E)$ fixe un point de tout compact convexe non vide stable. La preuve en trois temps — norme invariante strictement convexe, moyennes de Cesàro, intersections finies — est à retenir.

## E — Sous-groupes compacts de GL_n(R)

On applique Markov-Kakutani dans $E = M_n(\mathbb{R})$ (dimension $n^2$) au groupe $H = \{\varphi_A : A \in G\}$ agissant par $\varphi_A(M) = A^T M A$ sur $K = \mathrm{Conv}\{A^T A\}$. **Rappel de cours** : $\langle A, B\rangle = \mathrm{Tr}(A^T B)$ est un produit scalaire sur $M_n(\mathbb{R})$ (Hilbert-Schmidt) ; pour $P \in O(n)$, $s_P$ est la symétrie orthogonale d'hyperplan $P$, de matrice $S_P \in O(n)$ ; pour une isométrie $u$, $E_1(u)$ et $E_{-1}(u)$ sont orthogonaux.

### Q19
> [!INDICATION]
> $\varphi_A$ est linéaire ; exhiber son inverse ($\varphi_{A^{-1}}$).

> [!INDICATION]
> $H$ est l'image de $G$ par $A \mapsto \varphi_A$ ; pour la compacité, utiliser la continuité de cette application (matrice de Kronecker $A^T \otimes A$ dans la base canonique de $M_n(\mathbb{R})$).

#### Solution
**$\varphi_A \in GL(M_n(\mathbb{R}))$.** $M \mapsto A^T M A$ est linéaire, donc $\varphi_A \in L(M_n(\mathbb{R}))$. Comme $A \in GL_n(\mathbb{R})$, $\varphi_{A^{-1}}$ est son inverse :

$$\varphi_{A^{-1}}(\varphi_A(M)) = (A^{-1})^T A^T M A A^{-1} = (A A^{-1})^T M (A A^{-1}) = M.$$

Donc $\varphi_A \in GL(M_n(\mathbb{R}))$.

**$H$ est un sous-groupe.** $\varphi_I = \mathrm{Id}$ et $\varphi_A \circ \varphi_B = \varphi_{BA}$ (car $A^T B^T M B A = (BA)^T M (BA)$), donc $\varphi_{A^{-1}} = (\varphi_A)^{-1}$ : $H = \{\varphi_A : A \in G\}$ est un sous-groupe de $GL(M_n(\mathbb{R}))$.

**$H$ est compact.** Dans la base canonique $(E_{ij})$ de $M_n(\mathbb{R})$, $\varphi_A(E_{ij}) = A^T E_{ij} A = \sum_{k,l} a_{ki} a_{lj} E_{kl}$ : la matrice de $\varphi_A$ est le produit de Kronecker $A^T \otimes A$, dont les coefficients sont polynomiaux en ceux de $A$. L'application $A \mapsto \varphi_A$ de $G$ dans $L(M_n(\mathbb{R}))$ est donc continue ; $G$ compact, donc $H$ est compact.

$$\boxed{H \text{ est un sous-groupe compact de } GL(M_n(\mathbb{R})).}$$

### Q20
> [!INDICATION]
> Pour $A \in G$ et $X \neq 0$, $X^T A^T A X = \|AX\|^2 > 0$ : $\Sigma \subset S_n^{++}(\mathbb{R})$, et $\Sigma$ est compact (image continue du compact $G$).

> [!INDICATION]
> $K = \mathrm{Conv}(\Sigma)$ est compact par Q4 — attention, ici $\dim M_n(\mathbb{R}) = n^2$, donc le simplexe porte sur $n^2 + 1$ coordonnées. Comme $S_n^{++}$ est convexe (Q3) et contient $\Sigma$, $K \subset S_n^{++}$.

> [!INDICATION]
> Stabilité : $\varphi_A$ envoie $\Sigma$ dans $\Sigma$ (car $(A_i A)^T (A_i A) \in \Sigma$), donc $K = \mathrm{Conv}(\Sigma)$ dans $K$ par linéarité.

#### Solution
**$\Sigma$ est un compact de $S_n^{++}(\mathbb{R})$.** Pour $A \in G$, $A^T A \in S_n(\mathbb{R})$ et, pour $X \neq 0$, $X^T A^T A X = \|A X\|^2 > 0$ (car $A X \neq 0$) : $A^T A \in S_n^{++}(\mathbb{R})$. L'application $A \mapsto A^T A$ est continue sur le compact $G$, donc $\Sigma = \{A^T A : A \in G\}$ est compact et $\Sigma \subset S_n^{++}(\mathbb{R})$.

**$K$ est un compact de $S_n^{++}(\mathbb{R})$.** On applique Q4 dans $E = M_n(\mathbb{R})$, de dimension $n^2$ (le simplexe $H$ porte alors sur $n^2+1$ coordonnées) : $K = \mathrm{Conv}(\Sigma)$ est compact. De plus $S_n^{++}(\mathbb{R})$ est convexe (Q3) et contient $\Sigma$, donc $K = \mathrm{Conv}(\Sigma) \subset S_n^{++}(\mathbb{R})$.

**Stabilité par $H$.** Soit $\varphi_A \in H$ et $M \in K$. Écrivons $M = \sum_{i=1}^{n^2+1} \lambda_i S_i$ avec $S_i \in \Sigma$ et $(\lambda_i) \in H$. Chaque $S_i = A_i^T A_i$ avec $A_i \in G$, et

$$\varphi_A(M) = A^T M A = \sum_{i=1}^{n^2+1} \lambda_i\, (A_i A)^T (A_i A).$$

Comme $A_i A \in G$, $(A_i A)^T (A_i A) \in \Sigma$, donc $\varphi_A(M) \in \mathrm{Conv}(\Sigma) = K$. Ainsi $K$ est stable par tout élément de $H$.

> [!PIEGE]
> Dans Q4, le nombre de coordonnées du simplexe est $\dim E + 1$ ; ici $E = M_n(\mathbb{R})$ est de dimension $n^2$, pas $n$. Oublier ce point ne change pas la compacité mais fausse l'écriture de la combinaison convexe.

### Q21
> [!INDICATION]
> Appliquer le théorème de Markov-Kakutani (Q18) à $H$ (compact, Q19) agissant sur $K$ (compact convexe non vide stable, Q20) dans $E = M_n(\mathbb{R})$.

> [!INDICATION]
> On obtient $M \in K \subset S_n^{++}$ tel que $A^T M A = M$ pour tout $A \in G$ ; factoriser $M = N^T N$ par Q2.

> [!INDICATION]
> De $A^T N^T N A = N^T N$, déduire $(N A N^{-1})^T (N A N^{-1}) = I_n$ en conjuguant ; poser $G_1 = N G N^{-1} \subset O(n)$.

#### Solution
D'après Q19–Q20, $H$ est un sous-groupe compact de $GL(M_n(\mathbb{R}))$ et $K$ un compact convexe non vide de $M_n(\mathbb{R})$ stable par tous les éléments de $H$. Le théorème de Markov-Kakutani (Q18) fournit $M \in K$ tel que $\varphi_A(M) = M$ pour tout $A \in G$ :

$$A^T M A = M \qquad \text{pour tout } A \in G.$$

Or $M \in K \subset S_n^{++}(\mathbb{R})$, donc par Q2 il existe $N \in GL_n(\mathbb{R})$ tel que $M = N^T N$. Alors, pour tout $A \in G$ :

$$A^T N^T N A = N^T N.$$

En multipliant à gauche par $(N^T)^{-1}$ et à droite par $N^{-1}$ :

$$(N A N^{-1})^T (N A N^{-1}) = I_n,$$

donc $N A N^{-1} \in O(n)$. En posant $G_1 = N G N^{-1} \subset O(n)$, $G_1$ est un sous-groupe de $O(n)$ et

$$\boxed{G = N^{-1} G_1 N = \{N^{-1} B N : B \in G_1\}.}$$

> [!METHODE]
> Interprétation : $M = N^T N$ définit un nouveau produit scalaire $\langle x, y\rangle_M = x^T M y$ sur $\mathbb{R}^n$, et $A^T M A = M$ dit exactement que chaque $A \in G$ est orthogonal pour ce produit scalaire ; $N$ est la matrice de passage vers la base orthonormée. C'est le « changement de produit scalaire » classique.

### Q22
> [!INDICATION]
> $(g \circ s_P \circ g^{-1})^2 = \mathrm{Id}$ et son espace fixe est $g(P)$, hyperplan : c'est une symétrie.

> [!INDICATION]
> Sa matrice est $N S_P N^{-1}$ ; comme $S_P \in O(n) \subset K$, elle est dans $N K N^{-1} \subset O(n)$ : c'est un endomorphisme orthogonal. Pour une isométrie, $E_1$ et $E_{-1}$ sont orthogonaux, donc c'est $s_{g(P)}$.

> [!INDICATION]
> $g$ conserve l'orthogonalité : pour $x \perp y$, prendre $P = x^\perp$ (qui contient $y$) et appliquer l'égalité précédente en $g(x)$.

> [!INDICATION]
> Conclure avec Q5 : $g = k h$, $h \in O(n)$, $k > 0$ ; alors $N = kH$ et $N A N^{-1} = H A H^{-1} \in O(n)$ pour $A \in K$, donc $A \in H^{-1} O(n) H = O(n)$.

#### Solution
Notons $S_P$ la matrice de $s_P$ dans la base canonique ; $S_P \in O(n) \subset K$.

**$g \circ s_P \circ g^{-1}$ est une symétrie.** $(g \circ s_P \circ g^{-1})^2 = g \circ s_P^2 \circ g^{-1} = \mathrm{Id}$ : c'est une involution. Son espace de points fixes est $g(P)$ : $x \in P \iff s_P(x) = x$, donc $g \circ s_P \circ g^{-1}(g(x)) = g(x)$. Comme $g$ est un automorphisme, $g(P)$ est un hyperplan de $\mathbb{R}^n$. Une involution dont l'espace fixe est un hyperplan est une symétrie (par rapport à cet hyperplan).

**Elle est orthogonale.** La matrice de $g \circ s_P \circ g^{-1}$ dans la base canonique est $N S_P N^{-1}$. Comme $S_P \in K$, $N S_P N^{-1} \in N K N^{-1} \subset O(n)$ : $g \circ s_P \circ g^{-1}$ est un endomorphisme orthogonal.

**Identification.** Pour une isométrie $u$, les sous-espaces propres $E_1(u)$ et $E_{-1}(u)$ sont orthogonaux ; ici $E_1 = g(P)$ (hyperplan), donc $E_{-1} = g(P)^\perp$ (une droite). Ainsi $g \circ s_P \circ g^{-1}$ agit par $+1$ sur $g(P)$ et $-1$ sur $g(P)^\perp$ :

$$\boxed{g \circ s_P \circ g^{-1} = s_{g(P)}.}$$

**$g$ conserve l'orthogonalité.** Soient $x, y \in \mathbb{R}^n$ avec $\langle x, y\rangle = 0$, $x \neq 0$, $y \neq 0$ (si l'un est nul, c'est évident). Posons $P = x^\perp$ ; c'est un hyperplan contenant $y$, et $s_P(x) = -x$, $s_P(y) = y$. En appliquant l'égalité précédente au vecteur $g(x)$ :

$$s_{g(P)}(g(x)) = g(s_P(x)) = -g(x),$$

donc $g(x) \in E_{-1}(s_{g(P)}) = g(P)^\perp$. En particulier, comme $g(y) \in g(P)$, $\langle g(x), g(y)\rangle = 0$. Ainsi $g$ préserve l'orthogonalité.

**Conclusion.** D'après Q5, il existe $k > 0$ (car $g$ est un automorphisme) et $h \in O(n)$ tels que $g = k h$. Notons $H$ la matrice de $h$ dans la base canonique ; la matrice de $g$ est $N = k H$. Pour $A \in K$, l'hypothèse donne $N A N^{-1} \in O(n)$, mais

$$N A N^{-1} = (kH) A (kH)^{-1} = H A H^{-1}.$$

Donc $H A H^{-1} \in O(n)$, c'est-à-dire $A \in H^{-1} O(n) H = O(n)$ (car $H \in O(n)$). Ainsi $K \subset O(n)$, et comme $O(n) \subset K$ par hypothèse :

$$\boxed{K = O(n).}$$

> [!METHODE]
> Le facteur d'échelle $k$ de $g = k h$ est « absorbé » par la conjugaison : c'est pourquoi la condition $N K N^{-1} \subset O(n)$ ne dépend en fait que de la partie orthogonale de $g$. Moralité : un compact de $GL_n(\mathbb{R})$ qui contient $O(n)$ et dont un conjugué est dans $O(n)$ est $O(n)$ lui-même.

## Bilan

**Méthodes à retenir** :

- **Matrices définies positives (A)** : spectre strictement positif $\iff$ définie positive (Q1) ; factorisation $S = R^T R$ par les racines carrées des valeurs propres (Q2) — le « changement de produit scalaire » de Q21 ; convexité de $S_n^{++}$ (Q3).
- **Compacité (B, C)** : image continue d'un compact (Q4, Q19, Q20) ; fermé borné en dimension finie (Q6) ; compact $\iff$ séquentiellement compact en métrique (Q7, Q8, Q13) ; nombre de Lebesgue et sous-recouvrement fini (Q9) ; propriété des intersections finies (Q10).
- **Orthogonalité (B5, E22)** : « conserve l'orthogonalité » ⟹ homothétie × orthogonal, via $e_1 \pm e_i$ et l'orthogonalité des images (Q5) ; une involution orthogonale d'espace fixe un hyperplan $H$ est $s_H$ (Q22).
- **Norme invariante strictement convexe (D11–D12)** : $N_G(x) = \max_{u\in G}\|u(x)\|$ (max atteint par compacité) ; invariance par $v \mapsto vu$ ; égalité dans la triangulaire $\iff$ alignement ($\lambda \ge 0$), grâce au cas d'égalité euclidien.
- **Point fixe de Markov-Kakutani (D13–D18)** : moyennes de Cesàro $x_n$, télescopage $\|u(x_n)-x_n\| \le \mathrm{diam}(K)/n$, valeur d'adhérence fixe (Q13) ; barycentre $u = \frac1r\sum u_i$ et alignement strict $\lambda_j = r-1 > 0$ (Q14–Q17) ; point fixe commun par intersections finies (Q18).
- **Application (E)** : $H = \{\varphi_A\}$ compact, $K = \mathrm{Conv}\{A^T A\} \subset S_n^{++}$ compact convexe stable, point fixe $M = N^T N$, d'où $G = N^{-1} G_1 N$ avec $G_1 \subset O(n)$ (Q19–Q21) ; corollaire $K = O(n)$ (Q22).

**Pré-requis à revoir** : réduction des endomorphismes symétriques et orthogonaux ; compacité en dimension finie (fermé borné, compacité séquentielle, image continue d'un compact) ; convexité et combinaisons convexes ; cas d'égalité de l'inégalité triangulaire pour une norme euclidienne ; changements de produit scalaire.

**Questions classiques transposables à d'autres sujets** : Q4 (compacité de $\mathrm{Conv}(K)$), Q5 (homothétie × orthogonal), Q8–Q10 (recouvrements finis, nombre de Lebesgue, intersections finies), Q13 (point fixe par moyennes de Cesàro), Q21 (tout sous-groupe compact de $GL_n(\mathbb{R})$ est conjugué à un sous-groupe de $O(n)$), Q22 (un compact de $GL_n$ contenant $O(n)$ est $O(n)$).
