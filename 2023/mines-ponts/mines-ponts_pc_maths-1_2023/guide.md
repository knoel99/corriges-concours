# Mines-Ponts PC — Maths 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cb2b9e45dab387e637492416186e41ded9a33ec9#diff-8ed31c34b99c4c9b1f7e890e1b48e19b52d26bbaebc9242c050b46ec120d6519) |

## Présentation du sujet

Épreuve de Mathématiques I du concours Mines-Ponts, filière PC, session 2023 (durée 3 heures, calculatrice interdite). Le problème, « Quelques inégalités de convexité autour du déterminant », est un **problème d'algèbre linéaire** en cinq parties et **24 questions**, qui fait voyager une même idée — la convexité — des fonctions d'une variable réelle au déterminant matriciel.

**Découpage et notions mobilisées** :

- **Partie 1 (Q1–Q4)** — préliminaires : théorème spectral, caractérisation de $S_n^+(\mathbb R)$ et $S_n^{++}(\mathbb R)$ par le spectre, convexité, racine carrée d'une matrice définie positive, inégalité de Jensen discrète. C'est la boîte à outils de tout le problème.
- **Partie 2 (Q5–Q7)** — l'inégalité arithmético-géométrique matricielle : on applique Jensen à $-\ln$ sur les valeurs propres (Q5), on exprime la norme de Hilbert–Schmidt à l'aide du spectre (Q6), puis on minore l'écart entre moyenne arithmétique et moyenne géométrique des valeurs propres (Q7, à l'aide de l'inégalité admise après Q5).
- **Partie 3 (Q8–Q12)** — le cœur du sujet : réduction simultanée $A = QQ^\top$, $B = QDQ^\top$ (Q8), convexité de $\ln(1+e^t)$ (Q9), **inégalité de Minkowski pour le déterminant** $\det(A+B)^{1/n} \ge \det(A)^{1/n} + \det(B)^{1/n}$ (Q10), log-concavité de $\det$ sur $S_n^{++}$ (Q11–Q12).
- **Partie 4 (Q13–Q14)** — le polynôme $g(t) = \det(I_n + tA) = \prod(1+t\lambda_i)$ et la majoration $\ln\det(I_n+tA) \le t\,\mathrm{Tr}(A)$ pour $t \ge 0$.
- **Partie 5 (Q15–Q24)** — calcul différentiel matriciel : développements limités de $\det(A+tM)$ et de $(A+tM)^{-1}$, puis position de la courbe de $\varphi_\alpha(t) = \frac{1}{\alpha}\det(A+tM)^{-\alpha}$ par rapport à sa tangente en $0$ pour $\alpha > -1/n$ et $\alpha \ne 0$.

**Difficulté et gestion du temps** : 3 heures pour 24 questions, soit environ 7 minutes par question. Les questions Q1–Q4, Q6, Q9, Q13, Q15 sont des entrées directes ; Q5 et Q14 sont des applications immédiates de Jensen et de $\ln(1+u) \le u$ ; Q10 et Q11 sont les questions centrales à ne pas manquer (elles fondent toute la partie 3) ; Q17–Q21 s'enchaînent naturellement (chaque résultat sert au suivant) ; Q22–Q24 concluent par un argument de spectre + Cauchy–Schwarz. En cas de blocage sur Q7, passer à la partie 3 et y revenir. Aucune question ne dépend d'une figure.

## Partie 1 — Questions préliminaires

**Rappels de cours.** Théorème spectral : toute matrice symétrique réelle est diagonalisable dans une base orthonormée, à valeurs propres réelles. Produit scalaire canonique sur $M_{n,1}(\mathbb R)$ : $\langle X, Y\rangle = X^\top Y$. Une partie convexe est stable par combinaisons convexes ; une fonction convexe vérifie l'inégalité de Jensen (Q4).

### Q1
> [!INDICATION]
> Diagonaliser $S$ dans une base orthonormée de vecteurs propres et écrire $\langle SX, X\rangle$ en fonction des coordonnées de $X$ dans cette base.

> [!INDICATION]
> Pour la réciproque, choisir pour $X$ un vecteur propre de $S$.

#### Solution
Par le théorème spectral, $S = P\,\mathrm{diag}(\lambda_1,\dots,\lambda_n)\,P^\top$ avec $P$ orthogonale. Pour $X \neq 0$, en posant $Y = P^\top X \neq 0$ :

$$\langle SX, X\rangle = \sum_{i=1}^n \lambda_i\, y_i^2$$

Si $\mathrm{Sp}(S) \subset \mathbb R_+$, cette somme est positive : $S \in S_n^+(\mathbb R)$. Réciproquement, si $S \in S_n^+(\mathbb R)$, le vecteur propre $X_i$ (colonne $i$ de $P$) donne $\langle SX_i, X_i\rangle = \lambda_i \ge 0$.

$$\boxed{S \in S_n^+(\mathbb R) \iff \mathrm{Sp}(S) \subset \mathbb R_+}$$

> [!METHODE]
> Tester la forme quadratique sur les vecteurs propres donne le signe des valeurs propres. Pour la réciproque, décomposer un vecteur quelconque dans une base orthonormée de vecteurs propres.

### Q2
> [!INDICATION]
> Écrire la définition de la convexité pour $S_n^+(\mathbb R)$ : tester $\langle ((1-t)S+tT)X, X\rangle$ pour $X \neq 0$ fixé.

> [!INDICATION]
> Pour tester si ces ensembles sont des sous-espaces, examiner la matrice nulle et l'opposé de $I_n$.

#### Solution
Les deux ensembles contiennent $I_n$. Une combinaison linéaire de matrices symétriques reste symétrique.

Pour $S, T \in S_n^+(\mathbb R)$, $t \in [0,1]$, $X \neq 0$ :

$$\big\langle \big((1-t)S + tT\big)X, X\big\rangle = (1-t)\langle SX,X\rangle + t\langle TX,X\rangle \ge 0$$

Donc $S_n^+(\mathbb R)$ est convexe ; le même calcul strict montre que $S_n^{++}(\mathbb R)$ est convexe. Ce ne sont pas des sous-espaces : $0 \notin S_n^{++}(\mathbb R)$, et $-I_n \notin S_n^+(\mathbb R)$ bien que $I_n \in S_n^+(\mathbb R)$.

> [!PIEGE]
> « Convexe » ne signifie pas « sous-espace ». Si $S$ et $-S$ appartiennent à $S_n^+(\mathbb R)$, chaque valeur propre $\lambda$ de $S$ vérifie $\lambda \ge 0$ et $-\lambda \ge 0$. Le théorème spectral donne alors $S = 0$.

### Q3
> [!INDICATION]
> Utiliser la caractérisation admise après Q1 pour les matrices symétriques définies positives. Penser à la racine carrée des valeurs propres.

#### Solution
Avec $A = P\,\mathrm{diag}(\lambda_1,\dots,\lambda_n)\,P^\top$ où $P$ est orthogonale et $\lambda_i > 0$, on pose

$$S = P\,\mathrm{diag}(\sqrt{\lambda_1},\dots,\sqrt{\lambda_n})\,P^\top$$

Alors $S$ est symétrique, $\mathrm{Sp}(S) \subset \mathbb R_+^*$, donc $S \in S_n^{++}(\mathbb R)$ et $S^2 = A$.

> [!METHODE]
> La « racine carrée » d'une matrice définie positive se construit toujours spectralement ; on l'utilisera plusieurs fois (Q8, Q17, Q22).

### Q4
> [!INDICATION]
> Récurrence sur $p$. Au passage de $p$ à $p+1$, isoler le dernier terme $\lambda_{p+1} x_{p+1}$ et appliquer la définition de la convexité (cas $p=2$), puis l'hypothèse de récurrence sur les $p$ premiers points.

> [!INDICATION]
> Poser $\mu = 1 - \lambda_{p+1}$. Que se passe-t-il si $\mu = 0$ ? Sinon, normaliser les $p$ premiers poids par $\mu$. Pourquoi le point intermédiaire reste-t-il dans $I$ ?

#### Solution
Initialisation $p = 1$ triviale. Hérédité : si $\lambda_{p+1} = 1$, c'est trivial. Sinon $\mu = \sum_{i=1}^p \lambda_i > 0$ et $y = \sum_{i=1}^p \frac{\lambda_i}{\mu} x_i \in I$ car $I$ est un intervalle (donc convexe). Par hypothèse de récurrence, $f(y) \le \sum_{i=1}^p \frac{\lambda_i}{\mu} f(x_i)$, puis par convexité :

$$
\begin{aligned}
f\!\left(\sum_{i=1}^{p+1} \lambda_i x_i\right)
&\le \mu f(y) + \lambda_{p+1} f(x_{p+1}) \\
&\le \sum_{i=1}^{p+1} \lambda_i f(x_i).
\end{aligned}
$$

$$\boxed{f\!\left(\sum_{i=1}^p \lambda_i x_i\right) \le \sum_{i=1}^p \lambda_i f(x_i)}$$

> [!METHODE]
> Jensen discret se prouve par récurrence en « épluchant » un terme à la fois ; c'est la version finie de la convexité, valable dès que les poids sont positifs de somme 1.

## Partie 2 — Une première inégalité de convexité

**Rappels de cours.** Pour $M \in S_n^+(\mathbb R)$ de valeurs propres $\lambda_i \ge 0$ : $\det(M) = \prod \lambda_i$, $\mathrm{Tr}(M) = \sum \lambda_i$, et $\|M\|_2^2 = \mathrm{Tr}(M^\top M)$.

L'inégalité $\ln(1+u) \le u$ est valable pour $u > -1$. Une fonction $C^2$ de dérivée seconde positive est convexe.

### Q5
> [!INDICATION]
> Exprimer $\det(M)$ et $\mathrm{Tr}(M)$ à l'aide des valeurs propres de $M$, comme le suggère l'indication de l'énoncé ($-\ln$ convexe).

> [!INDICATION]
> Appliquer Jensen (Q4) à $-\ln$ sur les valeurs propres avec les poids $1/n$. Traiter à part le cas où une valeur propre est nulle.

#### Solution
Si $\det(M) = 0$, le membre de droite est nul et le membre de gauche est positif ($M$ non nulle), c'est fini. Sinon toutes les valeurs propres $\lambda_i$ sont $> 0$. La fonction $-\ln$ est convexe sur $\mathbb R_+^*$ car sa dérivée seconde vaut $1/x^2 > 0$. Jensen (Q4) donne :

$$-\ln\!\left(\frac{1}{n}\sum_{i=1}^n \lambda_i\right) \le \frac{1}{n}\sum_{i=1}^n (-\ln \lambda_i)$$

c'est-à-dire $-\ln\!\big(\frac{\mathrm{Tr}(M)}{n}\big) \le -\ln\!\big(\det(M)^{1/n}\big)$, d'où le résultat par croissance de $\ln$ :

$$\boxed{\frac{\mathrm{Tr}(M)}{n} \ge \det(M)^{1/n}}$$

> [!METHODE]
> C'est l'inégalité arithmético-géométrique « matricielle » : la moyenne arithmétique des valeurs propres domine leur moyenne géométrique. Elle se prouve exactement comme le cas scalaire, par convexité de $-\ln$.

### Q6
> [!INDICATION]
> Calculer $\|M\|_2^2 = \mathrm{Tr}(M^\top M)$ en utilisant $M^\top = M$ puis une base orthonormée de vecteurs propres.

#### Solution
$M^\top M = M^2$, et $M^2$ a pour valeurs propres $\lambda_i^2$, donc :

$$\|M\|_2^2 = \mathrm{Tr}(M^2) = \sum_{i=1}^n \lambda_i^2$$

$$\boxed{\|M\|_2 = \sqrt{\sum_{i=1}^n \lambda_i^2}}$$

### Q7
> [!INDICATION]
> Appliquer l'inégalité admise après Q5 aux valeurs propres $\lambda_i$ de $M$ : reconnaître dans le membre de droite le terme $\frac{1}{n}\|M - gI_n\|_2^2$ avec $g = \det(M)^{1/n}$.

> [!INDICATION]
> Il reste à remplacer $\max_i \lambda_i$ par quelque chose de plus maniable : comparer $\lambda_{\max}$ à $\|M\|_2$ (Q6), et utiliser Q5 pour le signe de $m - g$, où $m = \mathrm{Tr}(M)/n$.

#### Solution
Posons $g = \det(M)^{1/n}$. Alors $\|M - gI_n\|_2^2 = \mathrm{Tr}((M-gI_n)^2) = \sum (\lambda_i - g)^2$. L'inégalité admise avec $x_i = \lambda_i$ et $m = \frac{\mathrm{Tr}(M)}{n}$ donne :

$$2\lambda_{\max}\,(m - g) \ge \frac{1}{n}\|M - gI_n\|_2^2$$

D'après Q6, $\lambda_{\max} \le \sqrt{\sum \lambda_i^2} = \|M\|_2$. Comme $m - g \ge 0$ (Q5), on peut majorer le membre de gauche par $2\|M\|_2(m-g)$. Puisque $M\ne 0$, la division par $2\|M\|_2$ donne

$$\boxed{\frac{\mathrm{Tr}(M)}{n} - \det(M)^{1/n} \ge \frac{1}{2n\|M\|_2}\,\|M - \det(M)^{1/n} I_n\|_2^2}$$

> [!PIEGE]
> Ne pas oublier de justifier le sens de l'inégalité quand on remplace $\lambda_{\max}$ par $\|M\|_2$ : il faut $m - g \ge 0$, fourni par Q5.

## Partie 3 — On continue avec de la convexité

**Rappels de cours.** Si $S$ est symétrique définie positive et $B$ symétrique, alors $S^{-1}BS^{-1}$ est symétrique, donc diagonalisable dans une base orthonormée.

Par cyclicité de la trace, $\mathrm{Tr}(UV) = \mathrm{Tr}(VU)$. Pour $u,v>0$ et $t\in[0,1]$, la concavité de $\ln$ donne $(1-t)u + tv \ge u^{1-t}v^t$.

### Q8
> [!INDICATION]
> Poser $S$ racine carrée de $A$ (Q3) et considérer $C = S^{-1}BS^{-1}$, qui est symétrique : la diagonaliser dans une base orthonormée.

> [!INDICATION]
> Si $P$ est la matrice orthogonale de passage à cette base, comment combiner $S$ et $P$ pour obtenir $Q$ ? Tester ensuite la positivité de $B$ sur des vecteurs bien choisis.

#### Solution
D'après Q3, choisissons $S \in S_n^{++}(\mathbb R)$ telle que $S^2 = A$. La matrice $C = S^{-1}BS^{-1}$ est symétrique réelle. Le théorème spectral donne $C = PDP^\top$, avec $P$ orthogonale et $D = \mathrm{diag}(d_1,\dots,d_n)$.

La matrice $Q = SP$ est inversible comme produit de deux matrices inversibles. On a

$$QQ^\top = SPP^\top S = S^2 = A$$

$$QDQ^\top = SPDP^\top S = SCS = B$$

Si $B \in S_n^{++}(\mathbb R)$, alors pour $X \neq 0$ et $Y = Q^\top X \neq 0$ : $\langle BX,X\rangle = \sum d_i y_i^2 > 0$.

Comme $Q^\top$ est inversible, on peut choisir $Y = e_i$ et on obtient $d_i > 0$. **Les éléments diagonaux de $D$ sont strictement positifs.**

> [!METHODE]
> La réduction simultanée de Q8 utilise une **congruence**. Le même changement de variables $Y = Q^\top X$ transforme les deux formes quadratiques en $\|Y\|^2$ et $\sum_i d_i y_i^2$.

### Q9
> [!INDICATION]
> Calculer les deux premières dérivées de $f(t) = \ln(1+e^t)$ et conclure sur le signe de $f''$.

#### Solution
$f'(t) = \frac{e^t}{1+e^t}$ et :

$$f''(t) = \frac{e^t}{(1+e^t)^2} > 0$$

**$f$ est strictement convexe sur $\mathbb R$.**

> [!PIEGE]
> La fonction $t \mapsto \ln(1+e^{-t})$ est elle aussi strictement convexe. En effet, $\ln(1+e^{-t})=f(t)-t$, donc les deux fonctions ont la même dérivée seconde.

### Q10
> [!INDICATION]
> Utiliser Q8 pour écrire $A = QQ^\top$, $B = QDQ^\top$ avec $D = \mathrm{diag}(d_i)$, $d_i > 0$. Exprimer les trois déterminants à l'aide de $\det(Q)$ et des $d_i$.

> [!INDICATION]
> Il reste à montrer $\big(\prod(1+d_i)\big)^{1/n} \ge 1 + \big(\prod d_i\big)^{1/n}$ : poser $t_i = \ln d_i$ et appliquer Jensen (Q4) à la fonction convexe de Q9.

#### Solution
D'après Q8, on a $A = QQ^\top$ et $B = QDQ^\top$ avec $D = \mathrm{diag}(d_i)$ et $d_i > 0$.

Ainsi $A + B = Q(I_n+D)Q^\top$, donc $\det(A+B) = \det(A)\prod(1+d_i)$ et $\det(B) = \det(A)\prod d_i$.

Avec $t_i = \ln d_i$ et $f = \ln(1+e^\cdot)$ (Q9, convexe), Jensen (Q4) donne :

$$
\begin{aligned}
\frac{1}{n}\sum \ln(1+d_i) &= \frac{1}{n}\sum f(t_i) \\
&\ge f\!\left(\frac{1}{n}\sum t_i\right) \\
&= \ln\!\left(1 + \Big(\prod d_i\Big)^{1/n}\right).
\end{aligned}
$$

D'où $\big(\prod(1+d_i)\big)^{1/n} \ge 1 + \big(\prod d_i\big)^{1/n}$, et en multipliant par $\det(A)^{1/n}$ :

$$\boxed{\det(A+B)^{1/n} \ge \det(A)^{1/n} + \det(B)^{1/n}}$$

> [!METHODE]
> Dans l'inégalité de Minkowski pour le déterminant, on obtient une minoration. La réduction simultanée (Q8) fait apparaître des produits que le logarithme transforme en sommes pour appliquer Jensen.

### Q11
> [!INDICATION]
> Appliquer Q10 non à $A$ et $B$, mais à $(1-t)A$ et $tB$ (qui restent dans $S_n^{++}$ pour $t \in ]0,1[$).

> [!INDICATION]
> Conclure avec l'inégalité des moyennes pondérées $(1-t)u + tv \ge u^{1-t}v^t$ (concavité de $\ln$), puis élever à la puissance $n$. Pour $A, B \in S_n^+$, distinguer selon que $\det(A)\det(B)$ est nul ou non.

#### Solution
Pour $A, B \in S_n^{++}(\mathbb R)$ et $0 < t < 1$, Q10 sur $(1-t)A$ et $tB$ donne $\det((1-t)A+tB)^{1/n} \ge (1-t)\det(A)^{1/n} + t\det(B)^{1/n}$.

Appliquons l'inégalité $(1-t)u+tv \ge u^{1-t}v^t$, issue de la concavité de $\ln$, à $u=\det(A)^{1/n}$ et $v=\det(B)^{1/n}$. En élevant à la puissance $n$, on obtient

$$\boxed{\det((1-t)A + tB) \ge \det(A)^{1-t}\det(B)^t}$$

Toujours pour $0 < t < 1$, supposons seulement $A, B \in S_n^+(\mathbb R)$. Si $\det(A)\det(B) > 0$, alors $A, B \in S_n^{++}$ (Q1) et le cas précédent s'applique.

Si $\det(A)\det(B) = 0$, le membre de droite est nul et $(1-t)A+tB \in S_n^+$ (Q2) a un déterminant positif ou nul.

Pour toutes ces matrices, l'égalité est immédiate aux bornes. On omet le facteur d'exposant nul pour éviter $0^0$. Les deux membres valent $\det(A)$ en $t=0$ et $\det(B)$ en $t=1$.

### Q12
> [!INDICATION]
> Reprendre Q11 et passer au logarithme : que devient l'inégalité sur $\det$ ?

#### Solution
Sur $S_n^{++}(\mathbb R)$ (convexe d'après Q2), Q11 se réécrit, après passage au $\ln$ :

$$\ln\det((1-t)A + tB) \ge (1-t)\ln\det(A) + t\ln\det(B)$$

**La fonction $\ln \circ \det$ est concave sur $S_n^{++}(\mathbb R)$.**

> [!METHODE]
> La concavité de $A \mapsto \det(A)^{1/n}$ donne celle de $\ln \circ \det$ car $\ln$ est **croissante et concave**. En effet, $\ln\det(A) = n\ln\big(\det(A)^{1/n}\big)$.

## Partie 4 — Encore de la convexité !

**Rappel de cours.** Si $A$ a pour valeurs propres $\lambda_i$, alors $I_n + tA$ a pour valeurs propres $1 + t\lambda_i$, et le déterminant est le produit des valeurs propres. Inégalité $\ln(1+u) \le u$ pour $u \ge 0$.

### Q13
> [!INDICATION]
> Exprimer $g(t) = \det(I_n + tA)$ comme produit des valeurs propres de $I_n + tA$. Quel type de fonction obtient-on ?

#### Solution
Les valeurs propres de $I_n + tA$ sont $1 + t\lambda_i$ avec $\lambda_i > 0$ valeurs propres de $A$, donc :

$$g(t) = \prod_{i=1}^n (1 + t\lambda_i)$$

C'est un polynôme en $t$ de degré $n$ : **$g$ est de classe $C^\infty$ sur $\mathbb R$.**

### Q14
> [!INDICATION]
> Prendre le logarithme de l'expression de Q13, puis majorer chaque $\ln(1+t\lambda_i)$ par une quantité affine en $t$ (valable pour $t \ge 0$). Reconnaître la trace.

#### Solution
Pour $t \ge 0$ : $\ln\det(I_n+tA) = \sum \ln(1+t\lambda_i)$, et $\ln(1+u) \le u$ pour $u \ge 0$ donne :

$$\boxed{\ln\det(I_n + tA) \le \sum_{i=1}^n t\lambda_i = \mathrm{Tr}(A)\,t \qquad (t \ge 0)}$$

## Partie 5 — Et pour finir... de la convexité !

**Rappels de cours.** Le déterminant est linéaire par rapport à chacune de ses colonnes. Le développement limité à l'ordre un donne la dérivée au point considéré. La formule de Taylor–Young à l'ordre deux permettra de comparer la courbe à sa tangente. Une matrice semblable à une symétrique réelle a des valeurs propres réelles et est diagonalisable.

### Q15
> [!INDICATION]
> Écrire chaque colonne de $A+tM$ comme une somme, puis développer le déterminant par multilinéarité. Combien de facteurs $t$ peut-on obtenir au maximum ?

#### Solution
Notons $A_j$ et $M_j$ les colonnes de $A$ et de $M$. On a

$$f_A(t) = \det(A_1+tM_1,\dots,A_n+tM_n).$$

Par multilinéarité, on choisit dans chaque colonne soit $A_j$, soit $tM_j$. Si l'on choisit $k$ fois le second terme, on peut sortir un facteur $t^k$ du déterminant, avec $0 \le k \le n$.

C'est un polynôme en $t$ de degré $\le n$ : **$f_A$ est $C^\infty$ sur $\mathbb R$.**

### Q16
> [!INDICATION]
> Appliquer le théorème des bornes atteintes à $X \mapsto \langle AX,X\rangle$ sur la sphère unité et noter $m$ le minimum obtenu. Perturber par $tM$ et majorer $|\langle MX, X\rangle|$ sur cette sphère.

> [!INDICATION]
> Choisir $\varepsilon_0$ en fonction de $m$ et de $\|M\|_2$. Que se passe-t-il si $M = 0$ ?

#### Solution
La sphère unité $S$ est non vide, fermée et bornée en dimension finie. La fonction continue $X \mapsto \langle AX,X\rangle$ y atteint donc son minimum $m$, qui est strictement positif puisque $A \in S_n^{++}(\mathbb R)$.

Pour $X \in S$, l'inégalité de Cauchy–Schwarz appliquée à chaque ligne de $M$ donne $|(MX)_i|^2 \le \sum_{j=1}^n m_{ij}^2$ car $\|X\|=1$. En sommant sur $i$, on obtient

$$
\begin{aligned}
\|MX\|^2 &\le \sum_{i,j} m_{ij}^2 \\
&= \mathrm{Tr}(M^\top M) \\
&= \|M\|_2^2.
\end{aligned}
$$

Ainsi, par Cauchy–Schwarz, $|\langle MX,X\rangle| \le \|MX\| \le \|M\|_2$.

Si $M = 0$, $\varepsilon_0 = 1$ convient. Sinon, posons $\varepsilon_0 = \frac{m}{2\|M\|_2}$. Pour $|t| < \varepsilon_0$ et $X \in S$, on a

$$\langle (A+tM)X, X\rangle \ge m - |t|\|M\|_2 > 0$$

Pour $X\ne 0$, on applique ce résultat à $X/\|X\|$ puis on multiplie par $\|X\|^2$. La symétrie de $A+tM$ est immédiate.

**Donc $A + tM \in S_n^{++}(\mathbb R)$ pour $|t| < \varepsilon_0$.**

> [!METHODE]
> La stricte positivité est une condition ouverte : une petite perturbation symétrique d'une matrice définie positive reste définie positive. C'est ce qui rend les calculs de la suite licites.

### Q17
> [!INDICATION]
> Commencer par $A = I_n$ comme suggéré : écrire $\det(I_n+tM)$ avec les valeurs propres de $M$ et développer à l'ordre 1.

> [!INDICATION]
> Cas général : écrire $A + tM = S(I_n + tN)S$ avec $S^2 = A$ (Q3) et $N = S^{-1}MS^{-1}$, puis utiliser le cas $I_n$. Conclure par cyclicité de la trace.

#### Solution
Pour $A = I_n$, en notant $\mu_i$ les valeurs propres de $M$, on a

$$
\begin{aligned}
\det(I_n+tM) &= \prod(1+t\mu_i) \\
&= 1 + t\,\mathrm{Tr}(M) + o(t).
\end{aligned}
$$

Dans le cas général, choisissons $S \in S_n^{++}(\mathbb R)$ telle que $S^2=A$ (Q3). Posons $N=S^{-1}MS^{-1}$. Comme $N$ est symétrique, on peut lui appliquer le cas précédent.

La factorisation $A+tM = S(I_n+tN)S$ donne

$$
\begin{aligned}
f_A(t) &= \det(A)\det(I_n+tN) \\
&= \det(A)(1 + t\,\mathrm{Tr}(N) + o(t)).
\end{aligned}
$$

Par cyclicité, $\mathrm{Tr}(N) = \mathrm{Tr}(S^{-2}M) = \mathrm{Tr}(A^{-1}M)$. On obtient donc

$$\boxed{f_A(t) = \det(A) + \det(A)\,\mathrm{Tr}(A^{-1}M)\,t + o(t)}$$

> [!METHODE]
> « Se ramener à $I_n$ par la racine carrée » est le réflexe général pour les calculs de déterminant autour d'une matrice définie positive.

### Q18
> [!INDICATION]
> Fixer $t$ et faire varier $h$. Écrire $f_A(t+h) = \det(B + hM)$ avec $B = A+tM$. Quelle propriété de $B$ permet d'appliquer directement Q17 ?

#### Solution
Pour $|t| < \varepsilon_0$, $B = A+tM$ est symétrique définie positive par Q16. Comme $M$ est symétrique, Q17 appliquée à $B$ donne, lorsque $h \to 0$,

$$
\begin{aligned}
f_A(t+h) &= \det(B+hM) \\
&= \det(B) + h\det(B)\,\mathrm{Tr}(B^{-1}M) + o(h).
\end{aligned}
$$

Le coefficient de $h$ est la dérivée cherchée.

$$\boxed{f_A'(t) = \det(A+tM)\,\mathrm{Tr}\big((A+tM)^{-1}M\big)}$$

> [!PIEGE]
> La matrice $B^{-1}M$ n'est pas nécessairement symétrique. Le cas $A=I_n$ de Q17 ne s'applique donc pas directement à cette matrice. Le cas général de Q17 suffit pour retrouver ici la formule de Jacobi.

### Q19
> [!INDICATION]
> Dériver l'identité $\Phi(t)(A+tM) = I_n$ ; évaluer en $t = 0$ pour trouver $\Phi'(0)$.

> [!INDICATION]
> Conclure par le développement de Taylor–Young à l'ordre 1 (licite car $\Phi$ est $C^1$).

#### Solution
En dérivant : $\Phi'(t)(A+tM) + \Phi(t)M = 0$. En $t=0$ : $\Phi'(0) = -A^{-1}MA^{-1}$. Taylor–Young à l'ordre 1 :

$$\boxed{\Phi(t) = A^{-1} - A^{-1}MA^{-1}\,t + o(t)}$$

### Q20
> [!INDICATION]
> $\varphi_\alpha$ est une composée de $f_A$ (qui ne s'annule pas sur l'intervalle, grâce à Q16) et de $u \mapsto u^{-\alpha}/\alpha$ : dériver la composée.

> [!INDICATION]
> Remplacer $f_A'(t)$ par son expression de Q18 pour faire apparaître la trace.

#### Solution
Soit $\alpha \in ]-1/n,+\infty[ \setminus \{0\}$. Sur $]-\varepsilon_0,\varepsilon_0[$, $f_A(t) > 0$, donc $\varphi_\alpha(t) = \frac{1}{\alpha}f_A(t)^{-\alpha}$ est dérivable et :

$$\varphi_\alpha'(t) = -f_A(t)^{-\alpha-1}f_A'(t) = -f_A(t)^{-\alpha}\mathrm{Tr}\big((A+tM)^{-1}M\big)$$

$$\boxed{\varphi_\alpha'(t) = -\mathrm{Tr}\big((A+tM)^{-1}M\big)\,\det(A+tM)^{-\alpha}}$$

> [!PIEGE]
> Le signe moins est inévitable : la dérivée de $u^{-\alpha}$ est $-\alpha u^{-\alpha-1}$, et le $1/\alpha$ de la définition simplifie le $\alpha$. La stricte positivité de $f_A$ (Q16) garantit que cette puissance est définie pour tout $\alpha$ autorisé.

### Q21
> [!INDICATION]
> Dériver une seconde fois l'expression de Q20 (tout est $C^1$ : $f_A$ est $C^\infty$, $\Phi$ est $C^1$). Évaluer en $t = 0$ en utilisant Q17 et Q19.

#### Solution
D'après Q15 et Q16, $f_A$ est de classe $C^\infty$ et strictement positive sur l'intervalle considéré. Comme $\Phi$ est de classe $C^1$ par hypothèse, l'expression de Q20 montre que $\varphi_\alpha'$ est de classe $C^1$. On peut donc dériver à nouveau.

$$\varphi_\alpha''(t) = \alpha f_A(t)^{-\alpha-1} f_A'(t)\,\mathrm{Tr}(\Phi(t)M) - f_A(t)^{-\alpha}\,\mathrm{Tr}(\Phi'(t)M)$$

En $t = 0$, avec $f_A(0) = \det(A)$, $f_A'(0) = \det(A)\mathrm{Tr}(A^{-1}M)$ (Q17), $\Phi(0) = A^{-1}$, $\Phi'(0) = -A^{-1}MA^{-1}$ (Q19) :

$$\boxed{\varphi_\alpha''(0) = \det(A)^{-\alpha}\Big(\alpha\,\mathrm{Tr}(A^{-1}M)^2 + \mathrm{Tr}\big((A^{-1}M)^2\big)\Big)}$$

### Q22
> [!INDICATION]
> Avec $S^2 = A$ (Q3), conjuguer $A^{-1}M$ par $S$ : quelle matrice symétrique obtient-on ?

#### Solution
Choisissons $S$ symétrique définie positive telle que $S^2=A$ (Q3). Alors $S\,(A^{-1}M)\,S^{-1} = S^{-1}MS^{-1}$, et $S^{-1}MS^{-1}$ est symétrique réelle. **Donc $A^{-1}M$ est semblable à une matrice symétrique réelle**, ce qui lui assure des valeurs propres réelles.

### Q23
> [!INDICATION]
> D'après Q22, $A^{-1}M$ a des valeurs propres réelles $\mu_i$ : exprimer $\mathrm{Tr}(A^{-1}M)$ et $\mathrm{Tr}((A^{-1}M)^2)$ avec les $\mu_i$, puis discuter selon le signe de $\alpha$. Où intervient la condition $\alpha > -1/n$ ?

#### Solution
$\mathrm{Tr}(A^{-1}M) = \sum \mu_i$ et $\mathrm{Tr}((A^{-1}M)^2) = \sum \mu_i^2$.

Si $\alpha > 0$, la somme $\alpha(\sum\mu_i)^2 + \sum\mu_i^2$ est positive. Si $-1/n < \alpha < 0$, Cauchy–Schwarz $(\sum\mu_i)^2 \le n\sum\mu_i^2$ donne, en multipliant par $\alpha < 0$ :

$$\alpha\Big(\sum \mu_i\Big)^2 + \sum \mu_i^2 \ge (1 + n\alpha)\sum \mu_i^2 \ge 0$$

car $1 + n\alpha > 0$. Comme $\det(A)^{-\alpha} > 0$ :

$$\boxed{\varphi_\alpha''(0) \ge 0}$$

> [!METHODE]
> L'hypothèse $\alpha > -1/n$ sert exactement à rendre $1 + n\alpha$ positif : c'est Cauchy–Schwarz (sous la forme $(\sum\mu_i)^2 \le n\sum\mu_i^2$) qui fait le lien entre le carré de la trace et la trace du carré.

### Q24
> [!INDICATION]
> Écrire le développement de Taylor–Young de $\varphi_\alpha$ à l'ordre 2 en 0. Si $\varphi_\alpha''(0) > 0$, que peut-on dire du reste $\frac{t^2}{2}(\varphi_\alpha''(0) + o(1))$ au voisinage de 0 ?

> [!INDICATION]
> Identifier $\varphi_\alpha(0)$ et $\varphi_\alpha'(0)$ avec Q20.

#### Solution
Taylor–Young à l'ordre 2 : $\varphi_\alpha(t) = \varphi_\alpha(0) + \varphi_\alpha'(0)t + \frac{t^2}{2}(\varphi_\alpha''(0) + o(1))$. Si $\varphi_\alpha''(0) > 0$, la parenthèse tend vers un réel strictement positif. Il existe donc $\eta \in ]0,\varepsilon_0[$ tel que le terme en $t^2$ soit positif ou nul pour $|t| < \eta$. On obtient alors

$$\boxed{\frac{1}{\alpha}\det(A+tM)^{-\alpha} \ge \frac{1}{\alpha}\det(A)^{-\alpha} - \mathrm{Tr}(A^{-1}M)\,\det(A)^{-\alpha}\,t}$$

avec $\varphi_\alpha(0) = \frac{1}{\alpha}\det(A)^{-\alpha}$ et $\varphi_\alpha'(0) = -\mathrm{Tr}(A^{-1}M)\det(A)^{-\alpha}$.

> [!METHODE]
> Si la dérivée seconde est strictement positive en $0$, Taylor–Young place la courbe au-dessus de sa tangente en $0$ au voisinage de ce point. Pour conclure à la convexité sur un intervalle autour de $0$, on peut ici utiliser en plus la continuité de $\varphi_\alpha''$ établie en Q21. Elle garantit que $\varphi_\alpha''$ reste strictement positive sur un tel intervalle.

## Bilan

**Méthodes à retenir** :

- Caractériser $S_n^+$ / $S_n^{++}$ par le spectre (Q1) et construire la racine carrée spectrale (Q3) ; s'en servir pour se ramener à $I_n$ (Q8, Q17, Q22).
- Jensen discret (Q4) appliqué à $-\ln$ sur les valeurs propres → AM–GM matricielle (Q5) ; inégalité admise + $\lambda_{\max} \le \|M\|_2$ → minoration de l'écart AM–GM (Q7).
- Réduction simultanée $A = QQ^\top$, $B = QDQ^\top$ (Q8) + convexité de $\ln(1+e^t)$ (Q9) + Jensen → **Minkowski déterminant** (Q10) → **log-concavité de det sur $S_n^{++}$** (Q11–Q12).
- Polynôme $g(t) = \prod(1+t\lambda_i)$ (Q13) et $\ln(1+u) \le u$ → $\ln\det(I_n+tA) \le t\,\mathrm{Tr}(A)$ pour $t \ge 0$ (Q14).
- Calcul différentiel : $f_A(t) = \det(A)(1 + \mathrm{Tr}(A^{-1}M)t + o(t))$ (Q17), $f_A'(t) = f_A(t)\mathrm{Tr}((A+tM)^{-1}M)$ (Q18, cas affine de la formule de Jacobi), $(A+tM)^{-1} = A^{-1} - A^{-1}MA^{-1}t + o(t)$ (Q19) ; puis $\varphi_\alpha''(0) \ge 0$ pour $\alpha > -1/n$ et $\alpha \ne 0$ par le théorème spectral et Cauchy–Schwarz (Q21–Q23). Si $\varphi_\alpha''(0)>0$, la courbe est localement au-dessus de sa tangente en $0$ (Q24).

**Prérequis à revoir** — Théorème spectral, convexité des fonctions d'une variable, multilinéarité du déterminant, trace et valeurs propres, développements limités et formule de Taylor–Young.

**Questions classiques transposables à d'autres sujets** : Q5 (AM–GM sur le spectre), Q10 (Minkowski déterminant), Q11–Q12 (log-concavité du déterminant), Q17–Q18 (développement de $\det(A+tM)$ et formule de Jacobi), Q22–Q23 (similarité à une symétrique et inégalité trace/carré de la trace), Q24 (position par rapport à la tangente par Taylor–Young).
