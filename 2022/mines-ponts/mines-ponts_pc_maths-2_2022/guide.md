# Mines-Ponts PC — Maths 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/25dc945ec9f25aec9d2056fd663787301173ec4f#diff-c748ec721751b6a66d4d5e9af05e55785f7b01bcbe3f51105e22cbf0f682960e) |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière PC, session 2022 (durée 3 heures, **calculatrice interdite**). Le problème, intitulé « Le théorème matriciel de Kreiss », établit la **version de Spijker (1991) du théorème matriciel de Kreiss (1962)** : si les puissances d'une matrice $M \in M_n(\mathbb{C})$ sont bornées en norme d'opérateur ($M \in \mathcal{B}_n$), alors $b(M) \le e\,n\,b_0(M)$, avec

$b(M) = \sup_{k\in\mathbb{N}} \lVert M^k\rVert_{op}$

où $b_0(M) = \sup\{\phi_M(z) ; z \in \mathbb{C}\setminus\mathcal{D}\}$ ne fait intervenir que la résolvante $R_z(M) = (zI_n - M)^{-1}$ hors du disque unité. La constante $e\,n$ est asymptotiquement optimale.

**Découpage et notions mobilisées** — six parties, 20 questions :

- **Partie 1 (Q1–Q2)** : norme d'opérateur $\lVert M\rVert_{op} = \max_{\Sigma_n}\lVert MX\rVert$ (théorème des bornes atteintes), sous-multiplicativité, et la formule bilinéaire $\lVert M\rVert_{op} = \max_{\Sigma_n^2}\lvert X^TMY\rvert$ (Cauchy–Schwarz) ;
- **Partie 2 (Q3–Q4)** : l'ensemble $\mathcal{B}_n$ ; spectre dans $\mathcal{D}$ (rayon spectral), contre-exemple du bloc de Jordan ;
- **Partie 3 (Q5–Q10)** : résolvante et propriété P (fractions rationnelles à dénominateur $\chi_M$), série de Neumann, coefficients de Fourier, représentation intégrale de $X^TM^kY$ ;
- **Partie 4 (Q11–Q13)** : variation totale $V(f) = \int_{-\pi}^{\pi}\lvert f'\rvert$ et norme uniforme sur $\mathcal{C}^1([-\pi,\pi])$. Pour $f$ réelle avec un nombre fini de points critiques, le comptage des antécédents donne $V(f) \le 2\max_y N(y)\,\lVert f\rVert_\infty$.
- **Partie 5 (Q14–Q17)** : fractions rationnelles $F \in \mathcal{R}_n$ sans pôle sur $\mathcal{U}$, $f(t) = F(e^{it})$ ; équation $f_u = y$ et polynôme de degré $\le 2n$ ; intégrale de $\lvert a\cos u + b\sin u\rvert$ ; inégalité de Spijker $V(f) \le 2\pi n\lVert f\rVert_\infty$ ;
- **Partie 6 (Q18–Q20)** : construction de $F_r$ à partir de la résolvante, localisation des pôles dans $\mathcal{D}_{1/r}$, intégration par parties périodique, optimisation en $r$ (constante $e$).

D'après l'énoncé, les parties 4 et 5 sont indépendantes des parties 1, 2 et 3 ; dans la partie 3, les questions 7 à 10 sont indépendantes des questions 5 et 6.

**Difficulté et gestion du temps** : 3 h pour 20 questions, soit environ 9 minutes par question. On peut traiter les parties 1, 2 et 4 en un premier balayage rapide. **Questions abordables à ne pas manquer** : Q1–Q4 (cours direct), Q8, Q9, Q11, Q13, Q15 (calculs guidés), Q17, Q19. La partie 6 est la plus délicate : Q18 demande de reconnaître la structure de Q10, Q20 demande d'optimiser un paramètre auxiliaire $r$ avec $(1+1/p)^p \le e$. Prévoir 45–60 min pour les parties 5 et 6.

**Mode d'emploi de ce corrigé guidé** : chercher chaque question seul, lire la première indication en cas de blocage, réessayer, puis lire la seconde indication, et seulement ensuite la solution.

## Partie 1 — Norme d'opérateur sur $M_n(\mathbb{C})$

Cette partie définit l'outil central du problème, la norme d'opérateur, et établit le pont entre norme d'opérateur et formes bilinéaires $(X,Y)\mapsto X^TMY$, qui servira dans tout le problème. **Rappel de cours** : en dimension finie, une fonction réelle continue sur un fermé borné non vide y atteint son maximum. La norme euclidienne $\lVert X\rVert = (\sum\lvert x_i\rvert^2)^{1/2}$ vérifie l'inégalité de Cauchy–Schwarz $\lvert\sum v_i u_i\rvert \le \lVert V\rVert\lVert U\rVert$.

### Q1
> [!INDICATION]
> Vérifier les hypothèses du théorème des bornes atteintes sur $\Sigma_n$ pour l'application $X \mapsto \lVert MX\rVert$.

> [!INDICATION]
> Pour la formule du max : normaliser un vecteur $X \neq 0$ quelconque. Pour la sous-multiplicativité : majorer $\lVert M'MX\rVert$ pour $X \in \Sigma_n$ en appliquant deux fois la définition de la norme d'opérateur, puis passer au max.

#### Solution
La sphère unité $\Sigma_n$ est non vide, fermée et bornée dans l'espace de dimension finie $M_{n,1}(\mathbb{C})$. L'application $X \mapsto \lVert MX\rVert$ est continue par composition d'une application linéaire et de la norme. Le théorème des bornes atteintes assure donc qu'elle atteint son maximum sur $\Sigma_n$. Ainsi $\lVert M\rVert_{op} = \max_{X\in\Sigma_n}\lVert MX\rVert$ est bien défini.

Soit $X \neq 0$. Alors $X/\lVert X\rVert \in \Sigma_n$, donc

$$
\begin{aligned}
\frac{\lVert MX\rVert}{\lVert X\rVert} &= \left\lVert M\frac{X}{\lVert X\rVert}\right\rVert\\
&\le \lVert M\rVert_{op}.
\end{aligned}
$$

Si $X_0 \in \Sigma_n$ réalise le maximum, l'égalité a lieu pour $X = X_0$. D'où

$$\boxed{\lVert M\rVert_{op} = \max_{X\in M_{n,1}(\mathbb{C})\setminus\{0\}} \frac{\lVert MX\rVert}{\lVert X\rVert}}$$

Pour la sous-multiplicativité, soit $X \in \Sigma_n$. On a $\lVert MX\rVert \le \lVert M\rVert_{op}\lVert X\rVert = \lVert M\rVert_{op}$, puis

$$
\begin{aligned}
\lVert M'MX\rVert &\le \lVert M'\rVert_{op}\lVert MX\rVert\\
&\le \lVert M'\rVert_{op}\lVert M\rVert_{op}.
\end{aligned}
$$

En passant au maximum sur $X \in \Sigma_n$ :

$$\boxed{\lVert M'M\rVert_{op} \le \lVert M'\rVert_{op}\lVert M\rVert_{op}}$$

> [!METHODE]
> Norme d'opérateur : penser « maximum sur la sphère unité », et utiliser la version « quotient » $\lVert M\rVert_{op} = \max_{X\neq 0} \lVert MX\rVert/\lVert X\rVert$ dès qu'il faut faire intervenir un vecteur non normalisé.

### Q2
> [!INDICATION]
> Majorer $\lvert V^TU\rvert = \lvert\sum_i V_iU_i\rvert$ par Cauchy–Schwarz (ici sans conjugaison : $\sum\lvert V_i\rvert\lvert U_i\rvert \le \lVert V\rVert\lVert U\rVert$), puis exhiber un $V \in \Sigma_n$ qui réalise l'égalité.

> [!INDICATION]
> Pour le max sur $(X,Y)$ : appliquer le premier résultat à $U = MY$ avec $Y$ fixé, puis maximiser en $Y$ et conclure avec Q1.

#### Solution
Pour $V \in \Sigma_n$, l'inégalité de Cauchy–Schwarz donne $\lvert V^TU\rvert \le \sum_i \lvert V_i\rvert\lvert U_i\rvert \le \lVert V\rVert\lVert U\rVert = \lVert U\rVert$. Si $U \neq 0$, le choix $V = \overline{U}/\lVert U\rVert \in \Sigma_n$ donne $V^TU = \sum_i \overline{U_i}U_i/\lVert U\rVert = \lVert U\rVert$ : l'égalité est atteinte. Si $U = 0$, c'est trivial. Donc

$$\boxed{\max_{V\in\Sigma_n} \lvert V^TU\rvert = \lVert U\rVert}$$

Appliqué à $U = MY$ : pour $Y$ fixé, $\max_{X\in\Sigma_n}\lvert X^TMY\rvert = \lVert MY\rVert$. En maximisant en $Y \in \Sigma_n$ et avec Q1 :

$$
\begin{aligned}
\max_{(X,Y)\in\Sigma_n\times\Sigma_n} \lvert X^TMY\rvert &= \max_{Y\in\Sigma_n}\lVert MY\rVert\\
&= \boxed{\lVert M\rVert_{op}}
\end{aligned}
$$

> [!PIEGE]
> La forme $(V,U)\mapsto V^TU$ est **bilinéaire**. Pour $U\neq 0$, choisir $V=\overline U/\lVert U\rVert$ afin que les produits $V_iU_i$ soient réels positifs et que $V$ soit unitaire. Avec $U/\lVert U\rVert$, les termes peuvent se compenser.

#### Compléments de cours — Partie 1 (norme d'opérateur)

**Norme subordonnée.** Pour une norme $\lVert\cdot\rVert$ sur $M_{n,1}(\mathbb{C})$, la norme d'opérateur $\lVert M\rVert_{op} = \max_{\lVert X\rVert=1}\lVert MX\rVert = \max_{X\neq 0}\lVert MX\rVert/\lVert X\rVert$ est bien définie (théorème des bornes atteintes, comme en Q1), et elle est sous-multiplicative : $\lVert M'M\rVert_{op} \le \lVert M'\rVert_{op}\lVert M\rVert_{op}$. C'est la norme « subordonnée » à la norme vectorielle choisie.

**Formes bilinéaires et norme d'opérateur.** Pour la norme euclidienne, $\max_{\lVert V\rVert=1}\lvert V^TU\rvert = \lVert U\rVert$ (Cauchy–Schwarz, si $U\neq 0$, égalité pour $V = \overline{U}/\lVert U\rVert$), d'où $\lVert M\rVert_{op} = \max_{\lVert X\rVert=\lVert Y\rVert=1}\lvert X^TMY\rvert$. Cette formule « à deux variables » sera réutilisée en Q18 et Q20.

## Partie 2 — L'ensemble $\mathcal{B}_n$

Cette partie caractérise partiellement les matrices à puissances bornées : le spectre doit être dans le disque unité, mais cette condition ne suffit pas pour $n\ge 2$. Le **rayon spectral** $\rho(M) = \max_{\lambda\in\sigma(M)}\lvert\lambda\rvert$ vérifie $\rho(M) \le \lVert M\rVert_{op}$ pour toute norme subordonnée, car un vecteur propre $X$ de valeur propre $\lambda$ donne $\lvert\lambda\rvert\lVert X\rVert = \lVert MX\rVert \le \lVert M\rVert_{op}\lVert X\rVert$.

### Q3
> [!INDICATION]
> Pour la suite $(M^kX)$ : utiliser la définition de la norme d'opérateur pour majorer $\lVert M^kX\rVert$ par $\lVert M^k\rVert_{op}\lVert X\rVert$, puis conclure avec $b(M)$.

> [!INDICATION]
> Pour le spectre : si $MX = \lambda X$, exprimer $M^kX$, puis écrire la majoration $\lvert\lambda\rvert^k \le b(M)$ pour tout $k$ et conclure sur $\lvert\lambda\rvert$.

#### Solution
Soit $M \in \mathcal{B}_n$ et $X \in M_{n,1}(\mathbb{C})$. Pour tout $k$,

$$
\begin{aligned}
\lVert M^kX\rVert &\le \lVert M^k\rVert_{op}\lVert X\rVert\\
&\le b(M)\lVert X\rVert
\end{aligned}
$$

puisque $b(M) = \sup_k\lVert M^k\rVert_{op} < +\infty$. La suite $(M^kX)_{k\in\mathbb{N}}$ est donc bornée.

Si $\lambda \in \sigma(M)$ avec vecteur propre $X \neq 0$, alors, pour tout $k \in \mathbb{N}$,

$\boxed{M^kX = \lambda^kX}$

La majoration ci-dessus s'écrit $\lvert\lambda\rvert^k\lVert X\rVert \le b(M)\lVert X\rVert$, soit $\lvert\lambda\rvert^k \le b(M)$ pour tout $k$. Si $\lvert\lambda\rvert > 1$, le membre de gauche tend vers $+\infty$ : absurde. Donc $\lvert\lambda\rvert \le 1$, c'est-à-dire

$$\boxed{\sigma(M) \subset \mathcal{D}}$$

### Q4
> [!INDICATION]
> Chercher d'abord une matrice triangulaire de taille 2 avec deux coefficients diagonaux égaux à 1. Comment la compléter par des zéros en dimension supérieure ?

> [!INDICATION]
> Calculer ses puissances à l'aide de la formule du binôme et minorer $\lVert M^k\rVert_{op}$ par la norme de l'image d'un vecteur bien choisi de la base canonique.

#### Solution
Pour $n \ge 2$, posons $J=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ et

$$M = J \oplus 0_{n-2}.$$

Pour $n=2$, on omet le bloc nul dans toutes les formules, donc $M=J$.

La matrice $M$ est triangulaire supérieure. Son spectre est $\{1\}$ si $n=2$ et $\{0,1\}$ si $n>2$, donc il est inclus dans $\mathcal{D}$.

Comme $(J-I_2)^2=0$, la formule du binôme donne $J^k=I_2+k(J-I_2)$. Pour $k\ge 1$, on a donc

$$M^k = \begin{pmatrix} 1 & k \\ 0 & 1 \end{pmatrix} \oplus 0_{n-2}.$$

Avec $e_2$ le deuxième vecteur de la base canonique, $M^ke_2$ a pour coordonnées $(k,1,0,\dots,0)$, de norme $\sqrt{1+k^2}$, qui tend vers $+\infty$ quand $k \to \infty$. Donc

$\lVert M^k\rVert_{op} \ge \lVert M^ke_2\rVert$.

La suite $(\lVert M^k\rVert_{op})$ n'est pas bornée : **$M \notin \mathcal{B}_n$**.

> [!METHODE]
> Pour le **bloc de Jordan** $J(\lambda)=\begin{pmatrix}\lambda & 1\\ 0 & \lambda\end{pmatrix}$, le même calcul donne, pour $k\ge 1$, $J(\lambda)^k=\begin{pmatrix}\lambda^k & k\lambda^{k-1}\\ 0 & \lambda^k\end{pmatrix}$. Le terme hors diagonale a pour module $k$ si $\lvert\lambda\rvert=1$.

#### Compléments de cours — Partie 2 (matrices à puissances bornées)

**Rayon spectral.** Pour tout vecteur propre $X$ associé à $\lambda$, on a $\lvert\lambda\rvert\lVert X\rVert \le \lVert M\rVert_{op}\lVert X\rVert$. Ainsi $\rho(M) = \max\{\lvert\lambda\rvert ; \lambda\in\sigma(M)\} \le \lVert M\rVert_{op}$. La question 3 donne directement $\rho(M)\le 1$ si $M\in\mathcal{B}_n$.

**La réciproque est fausse.** Le bloc $J(\lambda)$ ci-dessus avec $\lvert\lambda\rvert=1$ a pour rayon spectral 1, alors que $\lVert J(\lambda)^k\rVert_{op}\ge k$ en considérant la deuxième colonne. Le théorème de Kreiss fait intervenir la **résolvante** hors du disque pour contrôler les puissances des matrices de $\mathcal{B}_n$.

## Partie 3 — Résolvante d'un élément de $M_n(\mathbb{C})$

Cette partie prépare la formule intégrale des $X^TM^kY$. Pour $z \notin \sigma(M)$, $R_z(M) = (zI_n-M)^{-1}$ est la résolvante. Ses coefficients sont des fractions rationnelles en $z$ de dénominateur $\chi_M$ (propriété P admise à partir de Q6).

Pour $M\in\mathcal{B}_n$ et $\lvert z\rvert>1$, Q7 développe la résolvante en série. En Q9, la convergence absolue de $\sum_j c_j$ permettra de retrouver chaque coefficient par intégration terme à terme.

### Q5
> [!INDICATION]
> Commencer par $D$ diagonale : $R_z(D)$ est diagonale, et $\chi_D(z) = \prod_j(z-\lambda_j)$ ; écrire chaque $1/(z-\lambda_i)$ avec le dénominateur $\chi_D(z)$.

> [!INDICATION]
> Cas général $M = PDP^{-1}$ : utiliser $R_z(M) = P R_z(D) P^{-1}$, $\chi_M = \chi_D$, et sommer sur l'indice diagonal.

#### Solution
**Cas diagonal.** $D = \mathrm{diag}(\lambda_1,\dots,\lambda_n)$ : $R_z(D) = \mathrm{diag}(1/(z-\lambda_i))$ et $\chi_D(z) = \prod_j(z-\lambda_j)$. Pour $z \notin \sigma(D)$,

$$
\begin{aligned}
(R_z(D))_{i,i} &= \frac{1}{z-\lambda_i}\\
&= \frac{\prod_{j\neq i}(z-\lambda_j)}{\chi_D(z)},
\end{aligned}
$$

avec $\prod_{j\neq i}(z-\lambda_j) \in \mathbb{C}_{n-1}[X]$, et $(R_z(D))_{i,j} = 0$ si $i\neq j$. Les matrices diagonales vérifient P.

**Cas diagonalisable.** $M = PDP^{-1}$ donne $R_z(M) = P R_z(D)P^{-1}$ et $\chi_M = \chi_D$, donc

$$
\begin{aligned}
(R_z(M))_{i,j} &= \sum_{k=1}^n P_{i,k}(P^{-1})_{k,j}\frac{1}{z-\lambda_k}\\
&= \frac{1}{\chi_M(z)}\sum_{k=1}^n P_{i,k}(P^{-1})_{k,j}\prod_{l\neq k}(z-\lambda_l).
\end{aligned}
$$

Le numérateur, combinaison de polynômes de degré $\le n-1$, est dans $\mathbb{C}_{n-1}[X]$. **Toute matrice diagonalisable vérifie P.**

### Q6
> [!INDICATION]
> Développer $X^TR_z(M)Y = \sum_{i,j}x_iy_j(R_z(M))_{i,j}$ et appliquer P à chaque coefficient de la résolvante.

#### Solution
Pour $z \in \mathbb{C}\setminus\sigma(M)$,

$$
\begin{aligned}
X^TR_z(M)Y &= \sum_{i=1}^n\sum_{j=1}^n x_iy_j(R_z(M))_{i,j}\\
&= \frac{1}{\chi_M(z)}\sum_{i,j}x_iy_jP_{M,i,j}(z).
\end{aligned}
$$

Le polynôme $P_{M,X,Y} = \sum_{i,j}x_iy_jP_{M,i,j}$ est dans $\mathbb{C}_{n-1}[X]$ :

$\boxed{X^TR_z(M)Y = \frac{P_{M,X,Y}(z)}{\chi_M(z)}}$

### Q7
> [!INDICATION]
> Convergence de $\sum_j M^j/z^{j+1}$ : majorer $\lVert M^j/z^{j+1}\rVert_{op}$ par $b(M)/\lvert z\rvert^{j+1}$ (série géométrique, $\lvert z\rvert>1$), puis conclure par le fait admis sur les séries absolument convergentes en dimension finie.

> [!INDICATION]
> Développer $(zI_n-M)\sum_{j=0}^m M^j/z^{j+1}$ et repérer les termes qui se compensent. Utiliser $b(M)$ pour passer à la limite.

#### Solution
Soit $z$ avec $\lvert z\rvert > 1$. Alors

$$
\begin{aligned}
\sum_{j=0}^{+\infty}\left\lVert\frac{M^j}{z^{j+1}}\right\rVert_{op} &\le \sum_{j=0}^{+\infty}\frac{b(M)}{\lvert z\rvert^{j+1}}\\
&= \frac{b(M)}{\lvert z\rvert-1}
\end{aligned}
$$

fini car $\lvert z\rvert > 1$.

La série est absolument convergente dans $(M_n(\mathbb{C}),\lVert\cdot\rVert_{op})$, espace de dimension finie : d'après le fait admis, **elle converge**. Notons $S$ sa somme. Pour $m \in \mathbb{N}$, le télescopage donne

$$\boxed{(zI_n-M)\sum_{j=0}^{m}\frac{M^j}{z^{j+1}} = I_n - \frac{M^{m+1}}{z^{m+1}}}$$

car $(zI_n-M)M^j/z^{j+1} = M^j/z^j - M^{j+1}/z^{j+1}$. Or $\lVert M^{m+1}/z^{m+1}\rVert_{op} \le b(M)/\lvert z\rvert^{m+1} \to 0$. À la limite, $(zI_n-M)S = I_n$ ; comme $z \notin\sigma(M)$, $zI_n-M$ est inversible et $S = (zI_n-M)^{-1}$ :

$$\boxed{R_z(M) = \sum_{j=0}^{+\infty}\frac{M^j}{z^{j+1}}}$$

> [!METHODE]
> Série de Neumann : pour $\lvert z\rvert$ assez grand (ici $>1$ car $M\in\mathcal{B}_n$), $(zI-M)^{-1} = \sum_{j\ge0} M^j/z^{j+1}$. C'est la version matricielle de $\frac{1}{z-a} = \sum_j a^j/z^{j+1}$.

### Q8
> [!INDICATION]
> Appliquer la norme d'opérateur à la série de Neumann de Q7 et sommer la série géométrique des $b(M)/\lvert z\rvert^{j+1}$.

#### Solution
Pour $z \notin\mathcal{D}$, appliquons l'inégalité triangulaire et l'homogénéité de la norme aux sommes partielles de Q7, puis passons à la limite. On obtient

$$
\begin{aligned}
\lVert R_z(M)\rVert_{op} &\le \sum_{j=0}^{+\infty}\frac{\lVert M^j\rVert_{op}}{\lvert z\rvert^{j+1}}\\
&\le \sum_{j=0}^{+\infty}\frac{b(M)}{\lvert z\rvert^{j+1}}\\
&= \frac{b(M)}{\lvert z\rvert-1}.
\end{aligned}
$$

En multipliant par $(\lvert z\rvert-1) > 0$ et en posant $\phi_M(z) = (\lvert z\rvert-1)\lVert R_z(M)\rVert_{op}$ : c'est l'inégalité (1),

$\boxed{\phi_M(z) \le b(M)}$

### Q9
> [!INDICATION]
> Continuité de $u$ : la série converge normalement sur $\mathbb{R}$ (Weierstrass, majorant $\lvert c_j\rvert$ sommable), donc $u$ est limite uniforme de fonctions continues.

> [!INDICATION]
> Coefficient de Fourier : intégrer terme à terme (convergence uniforme) et utiliser l'orthogonalité $\frac{1}{2\pi}\int_{-\pi}^{\pi}e^{i(k-j)t}dt = \delta_{jk}$ pour $j,k\in\mathbb{N}$.

#### Solution
Comme $\sum_j\lvert c_j\rvert < +\infty$ et $\lvert c_je^{-i(j+1)t}\rvert = \lvert c_j\rvert$, la série définissant $u$ converge normalement sur $\mathbb{R}$ : **$u$ est continue** (et $2\pi$-périodique). La convergence uniforme permet d'intégrer terme à terme : pour $k\in\mathbb{N}$,

$$\frac{1}{2\pi}\int_{-\pi}^{\pi}u(t)e^{i(k+1)t}\,dt = \sum_{j=0}^{+\infty}c_j\frac{1}{2\pi}\int_{-\pi}^{\pi}e^{i(k-j)t}\,dt.$$

Or $\frac{1}{2\pi}\int_{-\pi}^{\pi}e^{i(k-j)t}\,dt = 1$ si $j=k$, $0$ sinon (entiers $k-j$). Donc

$$\boxed{\frac{1}{2\pi}\int_{-\pi}^{\pi}u(t)e^{i(k+1)t}\,dt = c_k}$$

### Q10
> [!INDICATION]
> Appliquer Q7 en $z = re^{it}$ et isoler les facteurs $e^{-i(j+1)t}$. Utiliser Q2 et la borne $b(M)$ pour majorer les coefficients en module.

> [!INDICATION]
> Pour l'expression intégrale : appliquer Q9 à $u(t) = X^TR_{re^{it}}(M)Y$, et réexprimer $c_k$.

#### Solution
Pour $t \in \mathbb{R}$, Q7 en $z = re^{it}$ donne $R_{re^{it}}(M) = \sum_{j\ge0} M^j/(r^{j+1}e^{i(j+1)t})$. L'application linéaire $A\mapsto X^TAY$ est continue en dimension finie. On obtient donc

$X^TR_{re^{it}}(M)Y = \sum_{j=0}^{+\infty}c_j e^{-i(j+1)t}$

avec

$\boxed{c_j = \frac{X^TM^jY}{r^{j+1}}}$

et

$$
\begin{aligned}
\lvert c_j\rvert &\le \frac{\lVert X\rVert\lVert M^j\rVert_{op}\lVert Y\rVert}{r^{j+1}}\\
&\le \frac{b(M)\lVert X\rVert\lVert Y\rVert}{r^{j+1}}
\end{aligned}
$$

d'où $\sum_j\lvert c_j\rvert \le \frac{b(M)\lVert X\rVert\lVert Y\rVert}{r-1}$ : la série converge absolument. Avec $u(t) = X^TR_{re^{it}}(M)Y$, Q9 donne $c_k = \frac{1}{2\pi}\int_{-\pi}^{\pi}u(t)e^{i(k+1)t}dt$, donc

$$\boxed{X^TM^kY = \frac{r^{k+1}}{2\pi}\int_{-\pi}^{\pi}X^TR_{re^{it}}(M)Y\,e^{i(k+1)t}\,dt}$$

> [!METHODE]
> Le coefficient de $e^{-i(k+1)t}$ dans la série de $t \mapsto X^TR_{re^{it}}(M)Y$ est $X^TM^kY/r^{k+1}$. C'est le point de départ de la partie 6 (on intégrera par parties pour faire apparaître $1/(k+1)$).

#### Compléments de cours — Partie 3 (résolvante, série de Neumann, Fourier)

**Résolvante et propriété P.** $R_z(M) = (zI_n-M)^{-1}$ est définie pour $z\notin\sigma(M)$. Toute entrée $(R_z(M))_{i,j}$ s'écrit $P_{M,i,j}(z)/\chi_M(z)$ avec $\deg P_{M,i,j} \le n-1$ (démontré pour les matrices diagonalisables en Q5, admis en général) : la résolvante est une fraction rationnelle à pôles dans le spectre. En particulier $X^TR_z(M)Y = P_{M,X,Y}(z)/\chi_M(z)$.

**Série de Neumann.** Si la série $\sum_j \lVert M^j\rVert_{op}/\lvert z\rvert^{j+1}$ converge (c'est le cas pour $\lvert z\rvert>1$ quand $M\in\mathcal{B}_n$), alors $R_z(M) = \sum_{j\ge0}M^j/z^{j+1}$ : le produit télescopique $(zI-M)\sum_{j=0}^m M^j/z^{j+1} = I - M^{m+1}/z^{m+1}$ passe à la limite.

**Coefficients de Fourier.** Si $\sum\lvert c_j\rvert < +\infty$, la fonction $u(t) = \sum_j c_je^{-i(j+1)t}$ est continue $2\pi$-périodique et $\frac{1}{2\pi}\int_{-\pi}^{\pi}u(t)e^{i(k+1)t}dt = c_k$ (orthogonalité des exponentielles $e^{imt}$, $m\in\mathbb{Z}$).

## Partie 4 — Variation totale et norme uniforme

Cette partie, indépendante des précédentes, établit l'inégalité (2) $V(f) \le 2\max_y N(y)\lVert f\rVert_\infty$ pour les fonctions $\mathcal{C}^1$ réelles dont la dérivée s'annule un nombre fini de fois. **Rappel de cours** : la variation totale de $f$ sur $[-\pi,\pi]$ est $V(f) = \int_{-\pi}^{\pi}\lvert f'(t)\rvert\,dt$ ; si $f'$ garde un signe constant sur un intervalle, $f$ y est monotone et $\int_a^b\lvert f'\rvert = \lvert f(b)-f(a)\rvert$.

### Q11
> [!INDICATION]
> Construire une suite de fonctions de norme uniforme constante dont les oscillations sont de plus en plus rapides.

> [!INDICATION]
> Pour une fonction sinusoïdale de pulsation entière $m$, utiliser le changement de variable $s=mt$ et l'intégrale de $\lvert\cos\rvert$ sur une période.

#### Solution
Pour $m \in \mathbb{N}^*$, posons $f_m(t) = \sin(mt)$. Alors $\lVert f_m\rVert_\infty = 1$ et

$$
\begin{aligned}
V(f_m) &= \int_{-\pi}^{\pi}m\lvert\cos(mt)\rvert\,dt\\
&= \int_{-m\pi}^{m\pi}\lvert\cos s\rvert\,ds\\
&= 2m\int_0^{\pi}\lvert\cos s\rvert\,ds\\
&= 4m.
\end{aligned}
$$

Ainsi $V(f_m) = 4m\lVert f_m\rVert_\infty \to +\infty$ : aucun $C > 0$ ne peut satisfaire $V(f) \le C\lVert f\rVert_\infty$ pour tout $f \in \mathcal{C}^1$. **Conclusion : il n'existe pas de tel $C$.**

> [!PIEGE]
> Une petite norme uniforme ne garantit pas une petite variation totale. Par exemple, $\sin(mt)/m$ tend uniformément vers zéro, mais sa variation totale reste égale à $4$.

### Q12
> [!INDICATION]
> Sur $[t_j,t_{j+1}]$, $f'$ est continue et ne s'annule pas à l'intérieur : elle garde un signe constant (théorème des valeurs intermédiaires), donc $f$ est monotone et $\int_{t_j}^{t_{j+1}}\lvert f'\rvert = \lvert f(t_{j+1})-f(t_j)\rvert$. Sommer sur $j$.

> [!INDICATION]
> Distinguer les branches croissantes et décroissantes. Quelle est l'image de $[t_j,t_{j+1}[$ dans chaque cas ? Relier sa longueur à l'intégrale de son indicatrice.

#### Solution
Sur $[t_j,t_{j+1}]$, $f'$ est continue et ne s'annule pas sur $]t_j,t_{j+1}[$ (les zéros de $f'$ dans $]-\pi,\pi[$ sont exactement les $t_i$). Elle y garde donc un signe constant, $f$ est strictement monotone sur $[t_j,t_{j+1}]$, et

$$
\begin{aligned}
\int_{t_j}^{t_{j+1}}\lvert f'(s)\rvert\,ds &= \left\lvert\int_{t_j}^{t_{j+1}}f'(s)\,ds\right\rvert\\
&= \lvert f(t_{j+1})-f(t_j)\rvert.
\end{aligned}
$$

La relation de Chasles donne alors

$$\boxed{V(f) = \sum_{j=0}^{\ell}\lvert f(t_{j+1})-f(t_j)\rvert}$$

**Précision sur l'énoncé.** Sur une branche décroissante, l'intervalle $[f(t_j),f(t_{j+1})[$ écrit dans le sujet est vide au sens usuel. Par exemple, pour $f(t)=-t$, on aurait $\psi_0=0$ alors que $V(f)=2\pi$. Pour compter les antécédents de Q13, on prend pour $\psi_j$ l'indicatrice de l'image de $[t_j,t_{j+1}[$. Par continuité et stricte monotonie,

$$
f([t_j,t_{j+1}[)=
\begin{cases}
[f(t_j),f(t_{j+1})[ & \text{si } f \text{ est croissante},\\
]f(t_{j+1}),f(t_j)] & \text{si } f \text{ est décroissante}.
\end{cases}
$$

Dans les deux cas, l'intervalle image est contenu dans $[-\lVert f\rVert_\infty,\lVert f\rVert_\infty]$ et l'intégrale de son indicatrice vaut sa longueur. Ainsi

$$\int_{-\lVert f\rVert_\infty}^{\lVert f\rVert_\infty}\psi_j(y)\,dy=\lvert f(t_{j+1})-f(t_j)\rvert.$$

D'où, en sommant,

$$\boxed{V(f) = \sum_{j=0}^{\ell}\int_{-\lVert f\rVert_\infty}^{\lVert f\rVert_\infty}\psi_j(y)\,dy}$$

### Q13
> [!INDICATION]
> Utiliser la stricte monotonie sur chaque intervalle $[t_j,t_{j+1}[$. Pourquoi faut-il exclure la borne de droite ?

> [!INDICATION]
> Relier l'existence d'un antécédent sur chaque branche à la valeur de $\psi_j(y)$ avec la convention précisée en Q12. Utiliser ensuite la linéarité de l'intégrale.

#### Solution
Les intervalles $[t_j,t_{j+1}[$, $j=0,\dots,\ell$, partitionnent $[-\pi,\pi[$, et sur chacun $f$ est strictement monotone : l'équation $f(t)=y$ y admet au plus une solution. Donc $f^{-1}(\{y\})\cap[-\pi,\pi[$ est fini et

$$\boxed{N(y) \le \ell+1}$$

De plus, $y$ a un antécédent dans $[t_j,t_{j+1}[$ si et seulement si $y\in f([t_j,t_{j+1}[)$, c'est-à-dire si et seulement si $\psi_j(y)=1$. D'où

$$\boxed{N(y) = \sum_{j=0}^{\ell}\psi_j(y)}$$

En reportant dans l'expression de Q12 :

$V(f) = \int_{-\lVert f\rVert_\infty}^{\lVert f\rVert_\infty}N(y)\,dy$

Comme la fonction $N$ prend ses valeurs dans l'ensemble fini $\{0,\ldots,\ell+1\}$, elle admet un maximum. En majorant l'intégrande par ce maximum sur un intervalle de longueur $2\lVert f\rVert_\infty$, on obtient l'inégalité (2).

$$\boxed{V(f) \le 2\max\{N(y);y\in\mathbb{R}\}\,\lVert f\rVert_\infty}$$

> [!METHODE]
> Pour compter les antécédents d'un niveau $y$, retenir chaque branche dont l'image contient $y$. Un extremum intérieur doit être compté une seule fois, même si la courbe y touche le niveau sans le traverser.

#### Compléments de cours — Partie 4 (variation totale)

**Variation totale.** Pour $f \in \mathcal{C}^1([-\pi,\pi])$, $V(f) = \int_{-\pi}^{\pi}\lvert f'\rvert$ mesure la longueur du chemin décrit par $f$ dans le plan complexe. Il n'existe pas de constante universelle $C$ avec $V(f) \le C\lVert f\rVert_\infty$ (Q11 : $\sin(mt)$ oscille de plus en plus vite à amplitude fixée).

**Comptage des antécédents.** Si $f$ est réelle et si $f'$ a un nombre fini de zéros $t_1<\dots<t_\ell$ dans $]-\pi,\pi[$, alors $f$ est monotone sur chaque $[t_j,t_{j+1}]$ et $V(f) = \sum_j\lvert f(t_{j+1})-f(t_j)\rvert = \int_{-\lVert f\rVert_\infty}^{\lVert f\rVert_\infty} N(y)\,dy$, où $N(y) = \mathrm{Card}(f^{-1}(\{y\})\cap[-\pi,\pi[) \le \ell+1$ (Q12–Q13). D'où $V(f) \le 2\max_y N(y)\,\lVert f\rVert_\infty$.

## Partie 5 — L'inégalité de Spijker

Cette partie, indépendante des parties 1–3, majore la variation totale de $f(t) = F(e^{it})$ pour une fraction rationnelle $F \in \mathcal{R}_n$ sans pôle sur le cercle unité. **Rappel de cours** : pour $\lvert z\rvert=1$, $\overline{Q(z)} = \overline{Q}(1/z)$ ; le polynôme réfléchi-conjugué $Q^*(X) = X^n\overline{Q}(1/X)$ vérifie $Q^*(e^{it}) = e^{int}\overline{Q(e^{it})}$. Formule d'Euler : $\mathrm{Re}(w) = (w+\overline{w})/2$.

### Q14
> [!INDICATION]
> Écrire la condition $f_u(t)=y$ sous la forme $\mathrm{Re}(e^{-iu}P(z)/Q(z)) = y$ avec $z=e^{it}$, puis utiliser $\mathrm{Re}(w)=(w+\overline{w})/2$ et multiplier par $Q(z)\overline{Q(z)}\neq 0$.

> [!INDICATION]
> Sur le cercle unité, remplacer $\overline z$ par $1/z$ dans $\overline{P(z)}$ et $\overline{Q(z)}$. Multiplier par $z^n$ pour éliminer les puissances négatives. Utiliser l'hypothèse « $f_u$ non constante » pour exclure le polynôme nul.

#### Solution
Posons $z = e^{it}$. Notons $\overline P$ et $\overline Q$ les polynômes obtenus en conjuguant les coefficients de $P$ et $Q$.

Avec $P^*(X) = X^n\overline{P}(1/X)$ et $Q^*(X) = X^n\overline{Q}(1/X)$, on a sur le cercle unité

$$
\begin{aligned}
P^*(z)&=z^n\overline{P(z)},\\
Q^*(z)&=z^n\overline{Q(z)}.
\end{aligned}
$$

Ainsi $Q(z)Q^*(z) = z^n\lvert Q(z)\rvert^2 \neq 0$, puisque $Q$ ne s'annule pas sur $\mathcal{U}$.

Par la formule d'Euler, $f_u(t) = y$ équivaut à

$$e^{-iu}\frac{P(z)}{Q(z)} + e^{iu}\frac{\overline{P(z)}}{\overline{Q(z)}} = 2y.$$

En multipliant par $Q(z)\overline{Q(z)}$ puis par $z^n$, cette condition équivaut à $S(e^{it}) = 0$ avec

$\boxed{S(X) = e^{-iu}P(X)Q^*(X) + e^{iu}P^*(X)Q(X) - 2y\,Q(X)Q^*(X)}$

C'est un élément de $\mathbb{C}_{2n}[X]$.

Si $S\equiv 0$, alors $f_u(t) = y$ pour tout $t$ (car $Q(e^{it})\neq 0$), donc $f_u$ constante : contradiction.

Donc $S\not\equiv 0$ et $S$ a au plus $\deg S \le 2n$ racines. Comme $t\mapsto e^{it}$ est injective sur $[-\pi,\pi[$, chaque racine fournit au plus un antécédent sur cet intervalle. Ainsi

$$\boxed{\mathrm{Card}\bigl(f_u^{-1}(\{y\})\cap[-\pi,\pi[\bigr) \le 2n}$$

> [!PIEGE]
> Sur le cercle unité, $\overline{P(z)}=\overline P(1/z)$ contient en général des puissances négatives de $z$. Le facteur $z^n$ les élimine puisque $\deg P\le n$.

### Q15
> [!INDICATION]
> Utiliser la périodicité de $\lvert\cos\rvert$ pour ramener l'intégrale à un intervalle fixe, puis tenir compte du signe du cosinus.

> [!INDICATION]
> Traiter séparément le cas $(a,b)=(0,0)$. Sinon, écrire $a\cos u + b\sin u = \sqrt{a^2+b^2}\cos(u-\omega)$ avec $\cos\omega = a/\sqrt{a^2+b^2}$, $\sin\omega = b/\sqrt{a^2+b^2}$.

#### Solution
$\lvert\cos\rvert$ est $\pi$-périodique ; par le changement de variable $v = u-\omega$ sur un intervalle de longueur $2\pi$ :

$$
\begin{aligned}
\int_{-\pi}^{\pi}\lvert\cos(u-\omega)\rvert\,du &= \int_{-\pi}^{\pi}\lvert\cos v\rvert\,dv\\
&= 2\int_{-\pi/2}^{\pi/2}\cos v\,dv\\
&= \boxed{4}
\end{aligned}
$$

Soit $(a,b)\in\mathbb{R}^2$. Si $(a,b)=(0,0)$ c'est évident ; sinon, avec $r = \sqrt{a^2+b^2}$, il existe $\omega$ tel que $\cos\omega = a/r$ et $\sin\omega = b/r$, d'où $a\cos u + b\sin u = r\cos(u-\omega)$. Alors

$$
\begin{aligned}
\int_{-\pi}^{\pi}\lvert a\cos u + b\sin u\rvert\,du &= r\times 4\\
&= \boxed{4\sqrt{a^2+b^2}}
\end{aligned}
$$

### Q16
> [!INDICATION]
> Dériver $f_u(t) = g(t)\cos u + h(t)\sin u$ par rapport à $t$, puis appliquer Q15 en intégrant en $u$ avec $a = g'(t)$, $b = h'(t)$.

> [!INDICATION]
> Reconnaître $\sqrt{(g')^2+(h')^2} = \lvert f'\rvert$ et intégrer en $t$ pour faire apparaître $V(f)$.

#### Solution
On a $f_u'(t) = g'(t)\cos u + h'(t)\sin u$. Pour $t$ fixé, Q15 avec $a = g'(t)$, $b = h'(t)$ donne

$$
\begin{aligned}
\int_{-\pi}^{\pi}\lvert f_u'(t)\rvert\,du &= 4\sqrt{g'(t)^2+h'(t)^2}\\
&= 4\lvert f'(t)\rvert.
\end{aligned}
$$

En intégrant en $t$ :

$\boxed{\int_{-\pi}^{\pi}\int_{-\pi}^{\pi}\lvert f_u'(t)\rvert\,du\,dt = 4V(f)}$

### Q17
> [!INDICATION]
> Appliquer Q12–Q13 à $f_u$ (les zéros de $f_u'$ sont finis par hypothèse admise quand $f_u$ n'est pas constante) : $V(f_u) \le 2\max_y N_u(y)\lVert f_u\rVert_\infty$, avec $N_u(y)\le 2n$ (Q14) et $\lVert f_u\rVert_\infty \le \lVert f\rVert_\infty$.

> [!INDICATION]
> Relier $\int_{-\pi}^{\pi}V(f_u)\,du$ à $V(f)$ par l'égalité de Fubini admise et Q16, puis conclure.

#### Solution
Soit $u \in [-\pi,\pi]$. Si $f_u$ n'est pas constante, les zéros de $f_u'$ dans $]-\pi,\pi[$ sont finis (admis), donc Q12–Q13 s'appliquent à $f_u$ : avec $N_u(y) = \mathrm{Card}(f_u^{-1}(\{y\})\cap[-\pi,\pi[) \le 2n$ (Q14) et $\lVert f_u\rVert_\infty \le \lVert f\rVert_\infty$ (car $\lvert f_u\rvert = \lvert\mathrm{Re}(e^{-iu}f)\rvert \le \lvert f\rvert$) :

$$
\begin{aligned}
V(f_u) &\le 2\max_y N_u(y)\,\lVert f_u\rVert_\infty\\
&\le 4n\lVert f\rVert_\infty.
\end{aligned}
$$

Si $f_u$ est constante, $V(f_u) = 0$. Donc pour tout $u$ : $V(f_u) \le 4n\lVert f\rVert_\infty$. Par Fubini (admis) et Q16 :

$$
\begin{aligned}
4V(f) &= \int_{-\pi}^{\pi}\int_{-\pi}^{\pi}\lvert f_u'(t)\rvert\,du\,dt\\
&= \int_{-\pi}^{\pi}V(f_u)\,du\\
&\le 2\pi\times 4n\lVert f\rVert_\infty.
\end{aligned}
$$

D'où l'inégalité de Spijker (3) :

$$\boxed{V(f) \le 2\pi n\,\lVert f\rVert_\infty}$$

#### Compléments de cours — Partie 5 (fractions rationnelles sur le cercle)

**Polynôme réfléchi-conjugué.** Pour $Q \in \mathbb{C}_n[X]$, $Q^*(X) = X^n\overline{Q}(1/X) \in \mathbb{C}_n[X]$ vérifie, pour $z = e^{it}$ : $Q^*(z) = z^n\overline{Q(z)}$. C'est l'astuce qui transforme une équation avec conjugués sur $\mathcal{U}$ en une équation polynomiale : $f_u(t) = y \iff S(e^{it}) = 0$ avec $\deg S \le 2n$ (Q14). Si $f_u$ n'est pas constante, $S$ est non nul et chaque niveau a au plus $2n$ antécédents dans $[-\pi,\pi[$.

**Intégrale de $\lvert a\cos+b\sin\rvert$.** $\int_{-\pi}^{\pi}\lvert\cos(u-\omega)\rvert du = 4$ (périodicité de $\lvert\cos\rvert$), et $a\cos u + b\sin u = \sqrt{a^2+b^2}\cos(u-\omega)$, d'où $\int_{-\pi}^{\pi}\lvert a\cos u+b\sin u\rvert du = 4\sqrt{a^2+b^2}$ (Q15). Appliquée à $f_u'$ avec $a = g'(t)$, $b = h'(t)$, elle donne $\int_{-\pi}^{\pi}\lvert f_u'(t)\rvert du = 4\lvert f'(t)\rvert$ (Q16).

**Inégalité de Spijker.** En moyennant en $u$ la borne $V(f_u) \le 4n\lVert f\rVert_\infty$ (Q13 + Q14), on obtient $V(f) \le 2\pi n\lVert f\rVert_\infty$ (Q17) : la constante $2\pi n$ vient de la borne $n$ sur les degrés de $P$ et $Q$.

## Partie 6 — La version de Spijker du théorème matriciel de Kreiss

On majore $b(M)$ par $b_0(M)$ au prix d'un facteur $e\,n$. Dans l'intégration par parties de Q19, les deux facteurs du terme de bord sont $2\pi$-périodiques. En Q20, on optimise ensuite la majoration pour chaque $k$ fixé.

### Q18
> [!INDICATION]
> Dans la résolvante sous l'intégrale de Q10, remplacer $e^{it}$ par $z$. Appliquer Q6 pour obtenir une fraction rationnelle, puis Q3 pour localiser ses pôles.

> [!INDICATION]
> (ii) est exactement la formule intégrale de Q10. Pour (i) : appliquer la définition de $b_0(M)$ en $rz$ (avec $\lvert rz\rvert>1$) et utiliser $\lvert X^TAY\rvert \le \lVert A\rVert_{op}$ pour $X,Y\in\Sigma_n$ (Q2).

#### Solution
Pour $rz\notin\sigma(M)$, posons $F_r(z) = X^TR_{rz}(M)Y$. D'après Q6 en $w = rz$, $F_r(z) = P_{M,X,Y}(rz)/\chi_M(rz)$. Avec

$$
\begin{aligned}
\tilde{Q}(z) &= \frac{\chi_M(rz)}{r^n},\\
\tilde{P}(z) &= \frac{P_{M,X,Y}(rz)}{r^n},
\end{aligned}
$$

on a $\tilde Q$ unitaire de degré $n$ et $\tilde P \in \mathbb{C}_n[X]$.

Les pôles de $F_r=\tilde P/\tilde Q$ sont parmi les racines de $\tilde Q$, de la forme $\lambda/r$ avec $\lambda\in\sigma(M)$.

D'après Q3, $\sigma(M)\subset\mathcal D$, donc **tous les pôles de $F_r$ sont dans $\mathcal{D}_{1/r}$**.

Comme $1/r<1$, aucun n'appartient à $\mathcal U$, d'où $F_r\in\mathcal R_n$.

**(ii)** C'est Q10 avec $u(t) = F_r(e^{it}) = X^TR_{re^{it}}(M)Y$ :

Pour tout $k\in\mathbb{N}$ :

$\boxed{X^TM^kY = \frac{r^{k+1}}{2\pi}\int_{-\pi}^{\pi}F_r(e^{it})\,e^{i(k+1)t}\,dt}$

**(i)** Soit $z \notin\mathcal{D}_{1/r}$ : $\lvert rz\rvert > 1$, donc par définition de $b_0(M)$,

$$
\begin{aligned}
\phi_M(rz) &= (r\lvert z\rvert-1)\lVert R_{rz}(M)\rVert_{op}\\
&\le b_0(M).
\end{aligned}
$$

Comme $X,Y\in\Sigma_n$, Q2 donne $\lvert F_r(z)\rvert = \lvert X^TR_{rz}(M)Y\rvert \le \lVert R_{rz}(M)\rVert_{op}$, d'où

$$\boxed{\lvert F_r(z)\rvert \le \frac{b_0(M)}{r\lvert z\rvert-1}}$$

### Q19
> [!INDICATION]
> Poser $f(t) = F_r(e^{it})$ et intégrer par parties dans Q18 (ii). Comparer les valeurs du produit aux deux bornes et faire apparaître $V(f)$.

> [!INDICATION]
> Majorer $V(f)$ par (3) (car $F_r\in\mathcal{R}_n$) et $\lVert f\rVert_\infty$ par Q18 (i) sur le cercle unité ($\lvert z\rvert = 1$).

#### Solution
Soit $f(t) = F_r(e^{it})$ : $f$ est $\mathcal{C}^1$, $2\pi$-périodique (pôles dans $\mathcal{D}_{1/r}$, $1/r<1$), et $F_r \in \mathcal{R}_n$. Intégrons par parties dans (ii), avec $v = e^{i(k+1)t}/(i(k+1))$ :

$$\int_{-\pi}^{\pi}f(t)e^{i(k+1)t}\,dt = \Bigl[f(t)v(t)\Bigr]_{-\pi}^{\pi} - \int_{-\pi}^{\pi}f'(t)v(t)\,dt.$$

Le terme de bord est nul ($f(\pi)=f(-\pi)$ et $e^{i(k+1)\pi}=e^{-i(k+1)\pi}$), donc

$$
\begin{aligned}
\left\lvert\int_{-\pi}^{\pi}f(t)e^{i(k+1)t}\,dt\right\rvert &\le \frac{1}{k+1}\int_{-\pi}^{\pi}\lvert f'(t)\rvert\,dt\\
&= \frac{V(f)}{k+1}.
\end{aligned}
$$

d'où $\lvert X^TM^kY\rvert \le \frac{r^{k+1}}{2\pi(k+1)}V(f)$. Par (3) : $V(f) \le 2\pi n\lVert f\rVert_\infty$ ; par Q18 (i) sur $\mathcal{U}$ : $\lVert f\rVert_\infty \le \frac{b_0(M)}{r-1}$. Donc

Pour tout $k\in\mathbb{N}$ :

$$
\begin{aligned}
\lvert X^TM^kY\rvert &\le \frac{r^{k+1}}{2\pi(k+1)}\times 2\pi n\times\frac{b_0(M)}{r-1}\\
&= \boxed{\frac{r^{k+1}\,n\,b_0(M)}{(k+1)(r-1)}}
\end{aligned}
$$

> [!PIEGE]
> La périodicité sert ici à annuler le terme de bord, une fois l'intégration par parties effectuée. Vérifier les valeurs aux bornes **des deux facteurs** $f$ et $v$. La régularité de $f$ résulte de l'absence de pôles de $F_r$ sur le cercle unité.

### Q20
> [!INDICATION]
> Q2 donne $\lVert M^k\rVert_{op} = \max_{\Sigma_n^2}\lvert X^TM^kY\rvert$, donc Q19 majore $\lVert M^k\rVert_{op}$ pour **tout** $r>1$ : il reste à optimiser en $r$ pour $k$ fixé.

> [!INDICATION]
> Poser $m=k+1$ et étudier $r\mapsto r^m/(r-1)$ sur $]1,+\infty[$. Distinguer le cas $m=1$ et utiliser $\ln(1+x)\le x$ pour majorer le minimum lorsque $m\ge 2$.

#### Solution
D'après Q2, $\lVert M^k\rVert_{op} = \max_{(X,Y)\in\Sigma_n^2}\lvert X^TM^kY\rvert$, donc pour tout $r>1$ :

$$\lVert M^k\rVert_{op} \le \frac{r^{k+1}\,n\,b_0(M)}{(k+1)(r-1)}.$$

Fixons $k$, posons $m = k+1 \ge 1$, et minimisons $g(r) = r^m/(r-1)$ sur $]1,+\infty[$ :

$$g'(r) = \frac{r^{m-1}((m-1)r - m)}{(r-1)^2}.$$

Si $m=1$, $g(r)=1+1/(r-1)$ décroît vers $1$ quand $r\to+\infty$, donc $\inf_{r>1}g(r) = 1$.

Si $m \ge 2$, le minimum est en $r_m = m/(m-1)$ et vaut

$$
\begin{aligned}
\frac{r_m^m}{r_m-1} &= \frac{m^m}{(m-1)^{m-1}}\\
&= m\left(1+\frac{1}{m-1}\right)^{m-1}\\
&\le e\,m.
\end{aligned}
$$

Pour $p\ge 1$, l'inégalité $\ln(1+1/p)\le 1/p$ donne $(1+1/p)^p\le e$ par exponentiation. Dans les deux cas $\inf_{r>1} r^m/(r-1) \le e\,m$, donc

$$
\begin{aligned}
\lVert M^k\rVert_{op} &\le \frac{n\,b_0(M)}{m}\times e\,m\\
&= e\,n\,b_0(M).
\end{aligned}
$$

Cette borne vaut pour tout $k$. En passant au supremum sur $k$ (avec $b(M) = \sup_{k\in\mathbb{N}}\lVert M^k\rVert_{op}$), c'est l'inégalité (4) :

$\boxed{b(M) \le e\,n\,b_0(M)}$

> [!METHODE]
> Optimiser **avant** de passer au supremum sur $k$. Pour $k\ge 1$, le choix optimal $r=(k+1)/k$ dépend de $k$. Pour $k=0$, la borne tend vers son infimum quand $r\to+\infty$.

#### Compléments de cours — Partie 6 (théorème matriciel de Kreiss, version de Spijker)

**Énoncé.** Si $M \in \mathcal{B}_n$ (puissances bornées en norme d'opérateur), alors $b(M) = \sup_k\lVert M^k\rVert_{op} \le e\,n\,b_0(M)$ avec $b_0(M) = \sup_{\lvert z\rvert>1}(\lvert z\rvert-1)\lVert R_z(M)\rVert_{op}$. Comme l'indique le sujet, ce résultat de Spijker (1991) améliore le théorème de Kreiss (1962) et la constante $e\,n$ est asymptotiquement optimale.

**Schéma de la preuve.** (1) La série de Q7 donne $\phi_M \le b(M)$ (Q8).

(2) Le coefficient de $e^{-i(k+1)t}$ dans le développement de $X^TR_{re^{it}}(M)Y$ est $X^TM^kY/r^{k+1}$ (Q10). Cette fonction de $t$ s'écrit $f(t)=F_r(e^{it})$ avec $F_r \in \mathcal{R}_n$ à pôles dans $\mathcal{D}_{1/r}$ (Q18).

(3) L'intégration par parties fait apparaître $V(f)/(k+1)$. Les questions 17 et 18 donnent $V(f)\le 2\pi n\,b_0(M)/(r-1)$ (Q19).

(4) Pour $k\ge 1$, le choix $r=(k+1)/k$ donne le facteur $(1+1/k)^k\le e$. Pour $k=0$, on fait tendre $r$ vers $+\infty$ (Q20).

## Bilan

**Méthodes à retenir** :

- Norme d'opérateur : maximum sur la sphère unité (théorème des bornes atteintes), formule du quotient, sous-multiplicativité, et $\lVert M\rVert_{op} = \max_{\Sigma_n^2}\lvert X^TMY\rvert$ (Q1–Q2) ;
- $\mathcal{B}_n$ : spectre dans $\mathcal{D}$ nécessaire, insuffisant pour $n\ge 2$ (bloc de Jordan, Q3–Q4) ;
- Résolvante : série de Neumann $R_z(M) = \sum_j M^j/z^{j+1}$ pour $\lvert z\rvert>1$ si $M\in\mathcal{B}_n$, d'où $\phi_M(z) \le b(M)$ (Q7–Q8) ; coefficients de Fourier et formule intégrale de $X^TM^kY$ (Q9–Q10) ;
- Variation totale : $V(f) = \int\lvert f'\rvert$, non comparable à $\lVert\cdot\rVert_\infty$ sur $\mathcal{C}^1$ (Q11) ; si $f$ est réelle et $f'$ a un nombre fini de zéros, $V(f) = \sum_j\lvert f(t_{j+1})-f(t_j)\rvert$ et $V(f) \le 2\max_y N(y)\lVert f\rVert_\infty$ par comptage des préimages (Q12–Q13) ;
- Fractions rationnelles sur $\mathcal{U}$ : pour $f_u$ non constante, $f_u(t)=y \iff S(e^{it})=0$, $\deg S\le 2n$ (polynômes réfléchis-conjugués, Q14) ; $\int_{-\pi}^{\pi}\lvert a\cos u+b\sin u\rvert du = 4\sqrt{a^2+b^2}$ (Q15) ; inégalité de Spijker $V(f) \le 2\pi n\lVert f\rVert_\infty$ (Q16–Q17) ;
- Kreiss–Spijker : construction de $F_r$ à partir de la résolvante (Q18), intégration par parties et inégalité (3) (Q19), optimisation en $r$ pour $k\ge 1$ et passage à la limite pour $k=0$ (Q20).

**Prérequis à revoir** — Théorème des bornes atteintes en dimension finie, valeurs propres, calcul matriciel, séries géométriques, convergence normale, intégration terme à terme et par parties, inégalité $\ln(1+x)\le x$ pour $x\ge 0$.

**Questions classiques transposables à d'autres sujets** : Q2 (max d'une forme bilinéaire sur la sphère), Q7–Q8 (Neumann + borne de la résolvante, ex. stabilité de schémas numériques), Q9–Q10 (lecture de coefficients de Fourier), Q13 (comptage des antécédents), Q15 (intégrale de $\lvert a\cos+b\sin\rvert$, norme $L^1$ des harmoniques), Q19 (intégration par parties périodique), Q20 (optimisation d'un paramètre auxiliaire dans une inégalité valable pour tout $r>1$).

**Limites de la source** : le sujet a été fourni en texte intégral, sans figure ; aucune question ne dépend d'un document graphique, donc aucune limite de lecture à signaler.
