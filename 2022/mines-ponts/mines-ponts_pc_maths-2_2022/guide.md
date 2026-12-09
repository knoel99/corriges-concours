# Mines-Ponts PC — Maths 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière PC, session 2022 (durée 3 heures, **calculatrice interdite**). Le problème, intitulé « Le théorème matriciel de Kreiss », établit la **version de Spijker (1991) du théorème matriciel de Kreiss (1962)** : si les puissances d'une matrice $M \in M_n(\mathbb{C})$ sont bornées en norme d'opérateur ($M \in \mathcal{B}_n$), alors $b(M) \le e\,n\,b_0(M)$, avec

$b(M) = \sup_{k\in\mathbb{N}} \lVert M^k\rVert_{op}$

où $b_0(M) = \sup\{\phi_M(z) ; z \in \mathbb{C}\setminus\mathcal{D}\}$ ne fait intervenir que la résolvante $R_z(M) = (zI_n - M)^{-1}$ hors du disque unité. La constante $e\,n$ est asymptotiquement optimale.

**Découpage et notions mobilisées** — six parties, 20 questions :

- **Partie 1 (Q1–Q2)** : norme d'opérateur $\lVert M\rVert_{op} = \max_{\Sigma_n}\lVert MX\rVert$ (compacité en dimension finie), sous-multiplicativité, et la formule bilinéaire $\lVert M\rVert_{op} = \max_{\Sigma_n^2}\lvert X^TMY\rvert$ (Cauchy–Schwarz) ;
- **Partie 2 (Q3–Q4)** : l'ensemble $\mathcal{B}_n$ ; spectre dans $\mathcal{D}$ (rayon spectral), contre-exemple du bloc de Jordan ;
- **Partie 3 (Q5–Q10)** : résolvante et propriété P (fractions rationnelles à dénominateur $\chi_M$), série de Neumann, coefficients de Fourier, représentation intégrale de $X^TM^kY$ ;
- **Partie 4 (Q11–Q13)** : variation totale $V(f) = \int_{-\pi}^{\pi}\lvert f'\rvert$ ; non-équivalence avec $\lVert\cdot\rVert_\infty$ sur $\mathcal{C}^1$ ; inégalité de Bernstein $V(f) \le 2\max_y N(y)\,\lVert f\rVert_\infty$ par comptage des préimages ;
- **Partie 5 (Q14–Q17)** : fractions rationnelles $F \in \mathcal{R}_n$ sans pôle sur $\mathcal{U}$, $f(t) = F(e^{it})$ ; équation $f_u = y$ et polynôme de degré $\le 2n$ ; intégrale de $\lvert a\cos u + b\sin u\rvert$ ; inégalité de Spijker $V(f) \le 2\pi n\lVert f\rVert_\infty$ ;
- **Partie 6 (Q18–Q20)** : interpolation de la résolvante par $F_r \in \mathcal{R}_n$ à pôles dans $\mathcal{D}_{1/r}$, intégration par parties périodique, optimisation en $r$ (constante $e$).

D'après l'énoncé, les parties 4 et 5 sont indépendantes des parties 1, 2 et 3 ; dans la partie 3, les questions 7 à 10 sont indépendantes des questions 5 et 6.

**Difficulté et gestion du temps** : 3 h pour 20 questions, soit environ 9 minutes par question. On peut traiter les parties 1, 2 et 4 en un premier balayage rapide. **Questions abordables à ne pas manquer** : Q1–Q4 (cours direct), Q8, Q9, Q11, Q13, Q15 (calculs guidés), Q17, Q19. La partie 6 est la plus délicate : Q18 demande de reconnaître la structure de Q10, Q20 demande d'optimiser un paramètre auxiliaire $r$ avec $(1+1/p)^p \le e$. Prévoir 45–60 min pour les parties 5 et 6.

**Mode d'emploi de ce corrigé guidé** : chercher chaque question seul, lire la première indication en cas de blocage, réessayer, puis lire la seconde indication, et seulement ensuite la solution.

## Partie 1 — Norme d'opérateur sur $M_n(\mathbb{C})$

Cette partie définit l'outil central du problème, la norme d'opérateur, et établit le pont entre norme d'opérateur et formes bilinéaires $\lvert X^TMY\rvert$, qui servira dans tout le problème. **Rappel de cours** : en dimension finie, toute partie fermée bornée est compacte, et une fonction continue sur un compact y atteint son maximum ; la norme euclidienne $\lVert X\rVert = (\sum\lvert x_i\rvert^2)^{1/2}$ vérifie l'inégalité de Cauchy–Schwarz $\lvert\sum v_i u_i\rvert \le \lVert V\rVert\lVert U\rVert$.

### Q1
> [!INDICATION]
> Pour l'existence du maximum : invoquer la compacité de $\Sigma_n$ (fermée bornée en dimension finie) et la continuité de $X \mapsto \lVert MX\rVert$.

> [!INDICATION]
> Pour la formule du max : normaliser un vecteur $X \neq 0$ quelconque. Pour la sous-multiplicativité : majorer $\lVert M'MX\rVert$ pour $X \in \Sigma_n$ en appliquant deux fois la définition de la norme d'opérateur, puis passer au max.

#### Solution
La sphère unité $\Sigma_n$ est fermée et bornée dans l'espace vectoriel de dimension finie $M_{n,1}(\mathbb{C})$, donc **compacte** ; l'application $X \mapsto \lVert MX\rVert$ est continue, donc elle atteint son maximum sur $\Sigma_n$. Ainsi $\lVert M\rVert_{op} = \max_{X\in\Sigma_n}\lVert MX\rVert$ est bien défini.

Soit $X \neq 0$. Alors $X/\lVert X\rVert \in \Sigma_n$, donc

$$\begin{aligned}
\frac{\lVert MX\rVert}{\lVert X\rVert} &= \left\lVert M\frac{X}{\lVert X\rVert}\right\rVert\\
&\le \lVert M\rVert_{op}.
\end{aligned}$$

Si $X_0 \in \Sigma_n$ réalise le maximum, l'égalité a lieu pour $X = X_0$. D'où

$$\boxed{\lVert M\rVert_{op} = \max_{X\in M_{n,1}(\mathbb{C})\setminus\{0\}} \frac{\lVert MX\rVert}{\lVert X\rVert}}$$

Pour la sous-multiplicativité, soit $X \in \Sigma_n$. On a $\lVert MX\rVert \le \lVert M\rVert_{op}\lVert X\rVert = \lVert M\rVert_{op}$, puis

$$\begin{aligned}
\lVert M'MX\rVert &\le \lVert M'\rVert_{op}\lVert MX\rVert\\
&\le \lVert M'\rVert_{op}\lVert M\rVert_{op}.
\end{aligned}$$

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

$$\begin{aligned}
\max_{(X,Y)\in\Sigma_n\times\Sigma_n} \lvert X^TMY\rvert &= \max_{Y\in\Sigma_n}\lVert MY\rVert\\
&= \boxed{\lVert M\rVert_{op}}
\end{aligned}$$

> [!PIEGE]
> $V^TU$ est une forme **bilinéaire** (transposée, pas adjointe) : le vecteur qui réalise le max n'est pas $U$ mais son conjugué $\overline{U}$. Ne pas confondre avec le produit hermitien $V^*U$.

#### Compléments de cours — Partie 1 (norme d'opérateur)

**Norme subordonnée.** Pour une norme $\lVert\cdot\rVert$ sur $M_{n,1}(\mathbb{C})$, la norme d'opérateur $\lVert M\rVert_{op} = \max_{\lVert X\rVert=1}\lVert MX\rVert = \max_{X\neq 0}\lVert MX\rVert/\lVert X\rVert$ est bien définie (compacité de la sphère unité en dimension finie), et elle est sous-multiplicative : $\lVert M'M\rVert_{op} \le \lVert M'\rVert_{op}\lVert M\rVert_{op}$. C'est la norme « subordonnée » à la norme vectorielle choisie.

**Formes bilinéaires et norme d'opérateur.** Pour la norme euclidienne, $\max_{\lVert V\rVert=1}\lvert V^TU\rvert = \lVert U\rVert$ (Cauchy–Schwarz, égalité pour $V = \overline{U}/\lVert U\rVert$), d'où $\lVert M\rVert_{op} = \max_{\lVert X\rVert=\lVert Y\rVert=1}\lvert X^TMY\rvert$. Cette formule « à deux variables » sera réutilisée en Q18 et Q20.

## Partie 2 — L'ensemble $\mathcal{B}_n$

Cette partie caractérise partiellement les matrices à puissances bornées : le spectre doit être dans le disque unité, mais ce n'est pas suffisant. **Rappel de cours** : le rayon spectral $\rho(M) = \max\lvert\lambda\rvert$ vérifie $\rho(M) \le \lVert M\rVert_{op}$ pour toute norme subordonnée, car un vecteur propre $X$ de valeur propre $\lambda$ donne $\lvert\lambda\rvert\lVert X\rVert = \lVert MX\rVert \le \lVert M\rVert_{op}\lVert X\rVert$.

### Q3
> [!INDICATION]
> Pour la suite $(M^kX)$ : utiliser la définition de la norme d'opérateur pour majorer $\lVert M^kX\rVert$ par $\lVert M^k\rVert_{op}\lVert X\rVert$, puis conclure avec $b(M)$.

> [!INDICATION]
> Pour le spectre : si $MX = \lambda X$, exprimer $M^kX$, puis écrire la majoration $\lvert\lambda\rvert^k \le b(M)$ pour tout $k$ et conclure sur $\lvert\lambda\rvert$.

#### Solution
Soit $M \in \mathcal{B}_n$ et $X \in M_{n,1}(\mathbb{C})$. Pour tout $k$,

$$\begin{aligned}
\lVert M^kX\rVert &\le \lVert M^k\rVert_{op}\lVert X\rVert\\
&\le b(M)\lVert X\rVert
\end{aligned}$$

puisque $b(M) = \sup_k\lVert M^k\rVert_{op} < +\infty$. La suite $(M^kX)_{k\in\mathbb{N}}$ est donc bornée.

Si $\lambda \in \sigma(M)$ avec vecteur propre $X \neq 0$, alors, pour tout $k \in \mathbb{N}$,

$\boxed{M^kX = \lambda^kX}$

La majoration ci-dessus s'écrit $\lvert\lambda\rvert^k\lVert X\rVert \le b(M)\lVert X\rVert$, soit $\lvert\lambda\rvert^k \le b(M)$ pour tout $k$. Si $\lvert\lambda\rvert > 1$, le membre de gauche tend vers $+\infty$ : absurde. Donc $\lvert\lambda\rvert \le 1$, c'est-à-dire

$$\boxed{\sigma(M) \subset \mathcal{D}}$$

### Q4
> [!INDICATION]
> Chercher un bloc de Jordan de taille 2 de valeur propre 1, plongé dans $M_n(\mathbb{C})$ (complété par des zéros) pour rester triangulaire supérieure.

> [!INDICATION]
> Calculer ses puissances (récurrence) et minorer $\lVert M^k\rVert_{op}$ par l'image d'un vecteur bien choisi de la base canonique.

#### Solution
Pour $n \ge 2$, posons

$$M = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} \oplus 0_{n-2}.$$

$M$ est triangulaire supérieure, $\sigma(M) = \{0,1\} \subset \mathcal{D}$. Par récurrence,

$$M^k = \begin{pmatrix} 1 & k \\ 0 & 1 \end{pmatrix} \oplus 0_{n-2}.$$

Avec $e_2$ le deuxième vecteur de la base canonique, $M^ke_2$ a pour coordonnées $(k,1,0,\dots,0)$, de norme $\sqrt{1+k^2}$, qui tend vers $+\infty$ quand $k \to \infty$. Donc

$\lVert M^k\rVert_{op} \ge \lVert M^ke_2\rVert$

La suite $(\lVert M^k\rVert_{op})$ n'est pas bornée : **$M \notin \mathcal{B}_n$**.

> [!METHODE]
> Dès qu'une condition spectrale ne suffit pas à borner les puissances, penser au **bloc de Jordan** : $\begin{pmatrix}\lambda & 1\\ 0 & \lambda\end{pmatrix}^k = \begin{pmatrix}\lambda^k & k\lambda^{k-1}\\ 0 & \lambda^k\end{pmatrix}$ fait apparaître un terme en $k$.

#### Compléments de cours — Partie 2 (matrices à puissances bornées)

**Rayon spectral.** $\rho(M) = \max\{\lvert\lambda\rvert ; \lambda\in\sigma(M)\} \le \lVert M\rVert_{op}$ : si $MX = \lambda X$, alors $\lvert\lambda\rvert\lVert X\rVert \le \lVert M\rVert_{op}\lVert X\rVert$. Plus généralement $\rho(M) = \lim_k \lVert M^k\rVert_{op}^{1/k}$ (formule du rayon spectral). Ainsi $M \in \mathcal{B}_n$ entraîne $\rho(M) \le 1$.

**La réciproque est fausse.** Un bloc de Jordan $J(\lambda)$ avec $\lvert\lambda\rvert = 1$ a $\rho = 1$ mais $\lVert J(\lambda)^k\rVert_{op} \sim k\lvert\lambda\rvert^{k-1}$ : les puissances explosent. C'est le phénomène que quantifie le théorème de Kreiss : la borne $b(M)$ dépend de la **résolvante** hors du disque, pas seulement du spectre.

## Partie 3 — Résolvante d'un élément de $M_n(\mathbb{C})$

Cette partie prépare la formule intégrale des $X^TM^kY$. **Rappel de cours** : pour $z \notin \sigma(M)$, $R_z(M) = (zI_n-M)^{-1}$ est la résolvante ; c'est une fraction rationnelle en $z$ à dénominateur $\chi_M$ (admis ici, propriété P). Pour $\lvert z\rvert > \rho(M)$, la série de Neumann $\sum_j M^j/z^{j+1}$ converge et vaut $R_z(M)$. Les coefficients de Fourier d'une fonction $2\pi$-périodique sommable $u(t) = \sum_j c_j e^{-i(j+1)t}$ se lisent par $\frac{1}{2\pi}\int_{-\pi}^{\pi}u(t)e^{i(k+1)t}dt = c_k$.

### Q5
> [!INDICATION]
> Commencer par $D$ diagonale : $R_z(D)$ est diagonale, et $\chi_D(z) = \prod_j(z-\lambda_j)$ ; écrire chaque $1/(z-\lambda_i)$ avec le dénominateur $\chi_D(z)$.

> [!INDICATION]
> Cas général $M = PDP^{-1}$ : utiliser $R_z(M) = P R_z(D) P^{-1}$, $\chi_M = \chi_D$, et sommer sur l'indice diagonal.

#### Solution
**Cas diagonal.** $D = \mathrm{diag}(\lambda_1,\dots,\lambda_n)$ : $R_z(D) = \mathrm{diag}(1/(z-\lambda_i))$ et $\chi_D(z) = \prod_j(z-\lambda_j)$. Pour $z \notin \sigma(D)$,

$$\begin{aligned}
(R_z(D))_{i,i} &= \frac{1}{z-\lambda_i}\\
&= \frac{\prod_{j\neq i}(z-\lambda_j)}{\chi_D(z)},
\end{aligned}$$

avec $\prod_{j\neq i}(z-\lambda_j) \in \mathbb{C}_{n-1}[X]$, et $(R_z(D))_{i,j} = 0$ si $i\neq j$. Les matrices diagonales vérifient P.

**Cas diagonalisable.** $M = PDP^{-1}$ donne $R_z(M) = P R_z(D)P^{-1}$ et $\chi_M = \chi_D$, donc

$$\begin{aligned}
(R_z(M))_{i,j} &= \sum_{k=1}^n P_{i,k}(P^{-1})_{k,j}\frac{1}{z-\lambda_k}\\
&= \frac{1}{\chi_M(z)}\sum_{k=1}^n P_{i,k}(P^{-1})_{k,j}\prod_{l\neq k}(z-\lambda_l).
\end{aligned}$$

Le numérateur, combinaison de polynômes de degré $\le n-1$, est dans $\mathbb{C}_{n-1}[X]$. **Toute matrice diagonalisable vérifie P.**

### Q6
> [!INDICATION]
> Développer $X^TR_z(M)Y = \sum_{i,j}x_iy_j(R_z(M))_{i,j}$ et appliquer P à chaque coefficient de la résolvante.

#### Solution
Pour $z \in \mathbb{C}\setminus\sigma(M)$,

$$\begin{aligned}
X^TR_z(M)Y &= \sum_{i=1}^n\sum_{j=1}^n x_iy_j(R_z(M))_{i,j}\\
&= \frac{1}{\chi_M(z)}\sum_{i,j}x_iy_jP_{M,i,j}(z).
\end{aligned}$$

Le polynôme $P_{M,X,Y} = \sum_{i,j}x_iy_jP_{M,i,j}$ est dans $\mathbb{C}_{n-1}[X]$ :

$\boxed{X^TR_z(M)Y = \frac{P_{M,X,Y}(z)}{\chi_M(z)}}$

### Q7
> [!INDICATION]
> Convergence de $\sum_j M^j/z^{j+1}$ : majorer $\lVert M^j/z^{j+1}\rVert_{op}$ par $b(M)/\lvert z\rvert^{j+1}$ (série géométrique, $\lvert z\rvert>1$), puis conclure par le fait admis sur les séries absolument convergentes en dimension finie.

> [!INDICATION]
> Somme partielle : développer $(zI_n-M)\sum_{j=0}^m M^j/z^{j+1}$ (télescopage), constater que le reste $M^{m+1}/z^{m+1}$ tend vers 0, passer à la limite et conclure que la somme est $R_z(M)$.

#### Solution
Soit $z$ avec $\lvert z\rvert > 1$. Alors

$$\begin{aligned}
\sum_{j=0}^{+\infty}\left\lVert\frac{M^j}{z^{j+1}}\right\rVert_{op} &\le \sum_{j=0}^{+\infty}\frac{b(M)}{\lvert z\rvert^{j+1}}\\
&= \frac{b(M)}{\lvert z\rvert-1}
\end{aligned}$$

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
Pour $z \notin\mathcal{D}$, Q7 et la sous-multiplicativité donnent

$$\begin{aligned}
\lVert R_z(M)\rVert_{op} &\le \sum_{j=0}^{+\infty}\frac{\lVert M^j\rVert_{op}}{\lvert z\rvert^{j+1}}\\
&\le \sum_{j=0}^{+\infty}\frac{b(M)}{\lvert z\rvert^{j+1}}\\
&= \frac{b(M)}{\lvert z\rvert-1}.
\end{aligned}$$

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
> Appliquer Q7 en $z = re^{it}$ ($\lvert z\rvert = r > 1$) : poser $c_j = X^TM^jY/r^{j+1}$ et vérifier la convergence absolue de $\sum\lvert c_j\rvert$ avec $b(M)$, $\lVert X\rVert$, $\lVert Y\rVert$.

> [!INDICATION]
> Pour l'expression intégrale : appliquer Q9 à $u(t) = X^TR_{re^{it}}(M)Y$, et réexprimer $c_k$.

#### Solution
Pour $t \in \mathbb{R}$, Q7 en $z = re^{it}$ donne $R_{re^{it}}(M) = \sum_{j\ge0} M^j/(r^{j+1}e^{i(j+1)t})$. En « sandwichant » entre $X^T$ et $Y$ :

$X^TR_{re^{it}}(M)Y = \sum_{j=0}^{+\infty}c_j e^{-i(j+1)t}$

avec

$\boxed{c_j = \frac{X^TM^jY}{r^{j+1}}}$

et

$$\begin{aligned}
\lvert c_j\rvert &\le \frac{\lVert X\rVert\lVert M^j\rVert_{op}\lVert Y\rVert}{r^{j+1}}\\
&\le \frac{b(M)\lVert X\rVert\lVert Y\rVert}{r^{j+1}}
\end{aligned}$$

d'où $\sum_j\lvert c_j\rvert \le \frac{b(M)\lVert X\rVert\lVert Y\rVert}{r-1}$ : la série converge absolument. Avec $u(t) = X^TR_{re^{it}}(M)Y$, Q9 donne $c_k = \frac{1}{2\pi}\int_{-\pi}^{\pi}u(t)e^{i(k+1)t}dt$, donc

$$\boxed{X^TM^kY = \frac{r^{k+1}}{2\pi}\int_{-\pi}^{\pi}X^TR_{re^{it}}(M)Y\,e^{i(k+1)t}\,dt}$$

> [!METHODE]
> Cette formule exprime $X^TM^kY$ comme coefficient de Fourier de la fonction $t \mapsto X^TR_{re^{it}}(M)Y$ : c'est le point de départ de la partie 6 (on intégrera par parties pour faire apparaître $1/(k+1)$).

#### Compléments de cours — Partie 3 (résolvante, série de Neumann, Fourier)

**Résolvante et propriété P.** $R_z(M) = (zI_n-M)^{-1}$ est définie pour $z\notin\sigma(M)$. Toute entrée $(R_z(M))_{i,j}$ s'écrit $P_{M,i,j}(z)/\chi_M(z)$ avec $\deg P_{M,i,j} \le n-1$ (démontré pour les matrices diagonalisables en Q5, admis en général) : la résolvante est une fraction rationnelle à pôles dans le spectre. En particulier $X^TR_z(M)Y = P_{M,X,Y}(z)/\chi_M(z)$.

**Série de Neumann.** Si la série $\sum_j \lVert M^j\rVert_{op}/\lvert z\rvert^{j+1}$ converge (c'est le cas pour $\lvert z\rvert>1$ quand $M\in\mathcal{B}_n$), alors $R_z(M) = \sum_{j\ge0}M^j/z^{j+1}$ : le produit télescopique $(zI-M)\sum_{j=0}^m M^j/z^{j+1} = I - M^{m+1}/z^{m+1}$ passe à la limite.

**Coefficients de Fourier.** Si $\sum\lvert c_j\rvert < +\infty$, la fonction $u(t) = \sum_j c_je^{-i(j+1)t}$ est continue $2\pi$-périodique et $\frac{1}{2\pi}\int_{-\pi}^{\pi}u(t)e^{i(k+1)t}dt = c_k$ (orthogonalité des exponentielles $e^{imt}$, $m\in\mathbb{Z}$).

## Partie 4 — Variation totale et norme uniforme

Cette partie, indépendante des précédentes, établit l'inégalité de Bernstein $V(f) \le 2\max_y N(y)\lVert f\rVert_\infty$ pour les fonctions $\mathcal{C}^1$ réelles dont la dérivée s'annule un nombre fini de fois. **Rappel de cours** : la variation totale de $f$ sur $[-\pi,\pi]$ est $V(f) = \int_{-\pi}^{\pi}\lvert f'(t)\rvert\,dt$ ; si $f'$ garde un signe constant sur un intervalle, $f$ y est monotone et $\int_a^b\lvert f'\rvert = \lvert f(b)-f(a)\rvert$.

### Q11
> [!INDICATION]
> Construire une suite de fonctions de norme infinie bornée (voire constante) mais de variation totale non bornée : penser aux oscillations rapides, par exemple $t \mapsto \sin(mt)$.

> [!INDICATION]
> Calculer $V(f_m)$ explicitement : changement de variable $s = mt$ et intégrale de $\lvert\cos\rvert$ sur une période.

#### Solution
Pour $m \in \mathbb{N}^*$, posons $f_m(t) = \sin(mt)$. Alors $\lVert f_m\rVert_\infty = 1$ et

$$\begin{aligned}
V(f_m) &= \int_{-\pi}^{\pi}m\lvert\cos(mt)\rvert\,dt\\
&= \int_{-m\pi}^{m\pi}\lvert\cos s\rvert\,ds\\
&= 2m\int_0^{\pi}\lvert\cos s\rvert\,ds\\
&= 4m.
\end{aligned}$$

Ainsi $V(f_m) = 4m\lVert f_m\rVert_\infty \to +\infty$ : aucun $C > 0$ ne peut satisfaire $V(f) \le C\lVert f\rVert_\infty$ pour tout $f \in \mathcal{C}^1$. **Conclusion : il n'existe pas de tel $C$.**

> [!PIEGE]
> Sur $\mathcal{C}^1([-\pi,\pi])$, la norme uniforme ne contrôle pas la dérivée : la topologie de la convergence uniforme est strictement plus faible que celle de la convergence $\mathcal{C}^1$. C'est pourquoi on introduit la variation totale.

### Q12
> [!INDICATION]
> Sur $[t_j,t_{j+1}]$, $f'$ est continue et ne s'annule pas à l'intérieur : elle garde un signe constant (théorème des valeurs intermédiaires), donc $f$ est monotone et $\int_{t_j}^{t_{j+1}}\lvert f'\rvert = \lvert f(t_{j+1})-f(t_j)\rvert$. Sommer sur $j$.

> [!INDICATION]
> Pour les $\psi_j$ : $\psi_j$ est l'indicatrice de l'intervalle d'extrémités $f(t_j)$ et $f(t_{j+1})$ ; son intégrale vaut la longueur de cet intervalle, et son support est dans $[-\lVert f\rVert_\infty,\lVert f\rVert_\infty]$.

#### Solution
Sur $[t_j,t_{j+1}]$, $f'$ est continue et ne s'annule pas sur $]t_j,t_{j+1}[$ (les zéros de $f'$ dans $]-\pi,\pi[$ sont exactement les $t_i$). Elle y garde donc un signe constant, $f$ est strictement monotone sur $[t_j,t_{j+1}]$, et

$$\begin{aligned}
\int_{t_j}^{t_{j+1}}\lvert f'(s)\rvert\,ds &= \left\lvert\int_{t_j}^{t_{j+1}}f'(s)\,ds\right\rvert\\
&= \lvert f(t_{j+1})-f(t_j)\rvert.
\end{aligned}$$

Les intervalles $[t_j,t_{j+1}]$ partitionnent $[-\pi,\pi]$, d'où

$$\boxed{V(f) = \sum_{j=0}^{\ell}\lvert f(t_{j+1})-f(t_j)\rvert}$$

Soit $\psi_j$ l'indicatrice de l'intervalle d'extrémités $f(t_j)$ et $f(t_{j+1})$ (convention $[f(t_j),f(t_{j+1})[$ ; les extrémités sont de mesure nulle). Alors $\int_{\mathbb{R}}\psi_j(y)\,dy = \lvert f(t_{j+1})-f(t_j)\rvert$ et $\psi_j$ est à support dans $[-\lVert f\rVert_\infty,\lVert f\rVert_\infty]$, donc

$$\boxed{V(f) = \int_{-\lVert f\rVert_\infty}^{\lVert f\rVert_\infty}\sum_{j=0}^{\ell}\psi_j(y)\,dy}$$

### Q13
> [!INDICATION]
> Les $[t_j,t_{j+1}[$ partitionnent $[-\pi,\pi[$ et $f$ y est strictement monotone : au plus une solution de $f=y$ par intervalle, d'où $N(y)\le\ell+1$.

> [!INDICATION]
> $y$ a un antécédent dans $[t_j,t_{j+1}[$ ssi $\psi_j(y)=1$ : donc $N(y) = \sum_j\psi_j(y)$. Reporter dans Q12 et majorer $N(y)$ par son max.

#### Solution
Les intervalles $[t_j,t_{j+1}[$, $j=0,\dots,\ell$, partitionnent $[-\pi,\pi[$, et sur chacun $f$ est strictement monotone : l'équation $f(t)=y$ y admet au plus une solution. Donc $f^{-1}(\{y\})\cap[-\pi,\pi[$ est fini et

$$\boxed{N(y) \le \ell+1}$$

De plus, $y$ a un antécédent dans $[t_j,t_{j+1}[$ si et seulement si $y\in f([t_j,t_{j+1}[)$, c'est-à-dire si et seulement si $\psi_j(y)=1$. D'où

$$\boxed{N(y) = \sum_{j=0}^{\ell}\psi_j(y)}$$

En reportant dans l'expression de Q12 :

$V(f) = \int_{-\lVert f\rVert_\infty}^{\lVert f\rVert_\infty}N(y)\,dy$

Comme $N(y) \le \max_{y\in\mathbb{R}}N(y)$ pour tout $y$, ce qui est l'inégalité (2) :

$$\boxed{V(f) \le 2\max\{N(y);y\in\mathbb{R}\}\,\lVert f\rVert_\infty}$$

> [!METHODE]
> Inégalité de Bernstein « par comptage » : la variation totale se lit comme l'aire sous la courbe $y \mapsto N(y)$ (couche de gâteau), et $N(y)$ est le nombre de fois où $f$ traverse le niveau $y$. C'est l'analogue continu de « $\int\lvert f'\rvert = \int N(y)\,dy$ » (formule de la couche de gâteau).

#### Compléments de cours — Partie 4 (variation totale)

**Variation totale.** Pour $f \in \mathcal{C}^1([-\pi,\pi])$, $V(f) = \int_{-\pi}^{\pi}\lvert f'\rvert$ mesure la longueur totale du parcours vertical. Il n'existe pas de constante universelle $C$ avec $V(f) \le C\lVert f\rVert_\infty$ (Q11 : $\sin(mt)$ oscille de plus en plus vite à amplitude fixée).

**Formule de la couche de gâteau.** Si $f'$ a un nombre fini de zéros $t_1<\dots<\ell$ dans $]-\pi,\pi[$, alors $f$ est monotone sur chaque $[t_j,t_{j+1}]$ et $V(f) = \sum_j\lvert f(t_{j+1})-f(t_j)\rvert = \int_{-\lVert f\rVert_\infty}^{\lVert f\rVert_\infty} N(y)\,dy$, où $N(y) = \mathrm{Card}(f^{-1}(\{y\})\cap[-\pi,\pi[) \le \ell+1$ (Q12–Q13). D'où $V(f) \le 2\max_y N(y)\,\lVert f\rVert_\infty$.

## Partie 5 — L'inégalité de Spijker

Cette partie, indépendante des parties 1–3, majore la variation totale de $f(t) = F(e^{it})$ pour une fraction rationnelle $F \in \mathcal{R}_n$ sans pôle sur le cercle unité. **Rappel de cours** : pour $\lvert z\rvert=1$, $\overline{Q(z)} = \overline{Q}(1/z)$ ; le polynôme réfléchi-conjugué $Q^*(X) = X^n\overline{Q}(1/X)$ vérifie $Q^*(e^{it}) = e^{int}\overline{Q(e^{it})}$. Formule d'Euler : $\mathrm{Re}(w) = (w+\overline{w})/2$.

### Q14
> [!INDICATION]
> Écrire la condition $f_u(t)=y$ sous la forme $\mathrm{Re}(e^{-iu}P(z)/Q(z)) = y$ avec $z=e^{it}$, puis utiliser $\mathrm{Re}(w)=(w+\overline{w})/2$ et multiplier par $Q(z)\overline{Q(z)}\neq 0$.

> [!INDICATION]
> Pour obtenir un polynôme en $z$ : multiplier par $z^n$ et faire apparaître $P^*(z) = z^n\overline{P(1/z)}$, $Q^*(z) = z^n\overline{Q(1/z)}$. Montrer que $S\not\equiv 0$ grâce à « $f_u$ non constante » et $Q\neq 0$ sur $\mathcal{U}$, puis conclure sur le nombre de racines.

#### Solution
Posons $z = e^{it}$. Avec $P^*(X) = X^n\overline{P}(1/X)$ et $Q^*(X) = X^n\overline{Q}(1/X)$, on a pour $\lvert z\rvert = 1$ : $Q^*(z) = z^n\overline{Q(z)}$, donc $Q(z)Q^*(z) = z^n\lvert Q(z)\rvert^2 \neq 0$ (car $Q\neq 0$ sur $\mathcal{U}$).

Par la formule d'Euler, $f_u(t) = y$ équivaut à

$$e^{-iu}\frac{P(z)}{Q(z)} + e^{iu}\frac{\overline{P(z)}}{\overline{Q(z)}} = 2y.$$

En multipliant par $Q(z)\overline{Q(z)}$ puis par $z^n$, cette condition équivaut à $S(e^{it}) = 0$ avec

$\boxed{S(X) = e^{-iu}P(X)Q^*(X) + e^{iu}P^*(X)Q(X) - 2y\,Q(X)Q^*(X)}$

C'est un élément de $\mathbb{C}_{2n}[X]$.

Si $S\equiv 0$, alors $f_u(t) = y$ pour tout $t$ (car $Q(e^{it})\neq 0$), donc $f_u$ constante : contradiction. Donc $S\not\equiv 0$ et $S$ a au plus $\deg S \le 2n$ racines. Les $t\in[-\pi,\pi[$ tels que $S(e^{it})=0$ sont donc en nombre $\le 2n$ :

$$\boxed{\mathrm{Card}\bigl(f_u^{-1}(\{y\})\cap[-\pi,\pi[\bigr) \le 2n}$$

> [!PIEGE]
> Sur le cercle unité, $\overline{P(e^{it})}$ n'est pas un polynôme en $e^{it}$ : c'est $e^{-int}P^*(e^{it})$. C'est le facteur $z^n$ qui « rentre » le conjugué dans le monde des polynômes.

### Q15
> [!INDICATION]
> $|\t{\cos}|$ est $\pi$-périodique (donc $2\pi$-périodique) : ramener l'intégrale translatée à $\int_{-\pi}^{\pi}\lvert\cos v\rvert\,dv$ et calculer (valeur 4).

> [!INDICATION]
> Pour $(a,b)$ : écrire $a\cos u + b\sin u = \sqrt{a^2+b^2}\cos(u-\omega)$ avec $\cos\omega = a/\sqrt{a^2+b^2}$, $\sin\omega = b/\sqrt{a^2+b^2}$.

#### Solution
$\lvert\cos\rvert$ est $\pi$-périodique ; par le changement de variable $v = u-\omega$ sur un intervalle de longueur $2\pi$ :

$$\begin{aligned}
\int_{-\pi}^{\pi}\lvert\cos(u-\omega)\rvert\,du &= \int_{-\pi}^{\pi}\lvert\cos v\rvert\,dv\\
&= 2\int_{-\pi/2}^{\pi/2}\cos v\,dv\\
&= \boxed{4}
\end{aligned}$$

Soit $(a,b)\in\mathbb{R}^2$. Si $(a,b)=(0,0)$ c'est évident ; sinon, avec $r = \sqrt{a^2+b^2}$, il existe $\omega$ tel que $\cos\omega = a/r$ et $\sin\omega = b/r$, d'où $a\cos u + b\sin u = r\cos(u-\omega)$. Alors

$$\begin{aligned}
\int_{-\pi}^{\pi}\lvert a\cos u + b\sin u\rvert\,du &= r\times 4\\
&= \boxed{4\sqrt{a^2+b^2}}
\end{aligned}$$

### Q16
> [!INDICATION]
> Dériver $f_u(t) = g(t)\cos u + h(t)\sin u$ par rapport à $t$, puis appliquer Q15 en intégrant en $u$ avec $a = g'(t)$, $b = h'(t)$.

> [!INDICATION]
> Reconnaître $\sqrt{g'^2+h'^2} = \lvert f'\rvert$ et intégrer en $t$ pour faire apparaître $V(f)$.

#### Solution
On a $f_u'(t) = g'(t)\cos u + h'(t)\sin u$. Pour $t$ fixé, Q15 avec $a = g'(t)$, $b = h'(t)$ donne

$$\begin{aligned}
\int_{-\pi}^{\pi}\lvert f_u'(t)\rvert\,du &= 4\sqrt{g'(t)^2+h'(t)^2}\\
&= 4\lvert f'(t)\rvert.
\end{aligned}$$

En intégrant en $t$ :

$\boxed{\int_{-\pi}^{\pi}\int_{-\pi}^{\pi}\lvert f_u'(t)\rvert\,du\,dt = 4V(f)}$

### Q17
> [!INDICATION]
> Appliquer Q12–Q13 à $f_u$ (les zéros de $f_u'$ sont finis par hypothèse admise quand $f_u$ n'est pas constante) : $V(f_u) \le 2\max_y N_u(y)\lVert f_u\rVert_\infty$, avec $N_u(y)\le 2n$ (Q14) et $\lVert f_u\rVert_\infty \le \lVert f\rVert_\infty$.

> [!INDICATION]
> Relier $\int_{-\pi}^{\pi}V(f_u)\,du$ à $V(f)$ par l'égalité de Fubini admise et Q16, puis conclure.

#### Solution
Soit $u \in [-\pi,\pi]$. Si $f_u$ n'est pas constante, les zéros de $f_u'$ dans $]-\pi,\pi[$ sont finis (admis), donc Q12–Q13 s'appliquent à $f_u$ : avec $N_u(y) = \mathrm{Card}(f_u^{-1}(\{y\})\cap[-\pi,\pi[) \le 2n$ (Q14) et $\lVert f_u\rVert_\infty \le \lVert f\rVert_\infty$ (car $\lvert f_u\rvert = \lvert\mathrm{Re}(e^{-iu}f)\rvert \le \lvert f\rvert$) :

$$\begin{aligned}
V(f_u) &\le 2\max_y N_u(y)\,\lVert f_u\rVert_\infty\\
&\le 4n\lVert f\rVert_\infty.
\end{aligned}$$

Si $f_u$ est constante, $V(f_u) = 0$. Donc pour tout $u$ : $V(f_u) \le 4n\lVert f\rVert_\infty$. Par Fubini (admis) et Q16 :

$$\begin{aligned}
4V(f) &= \int_{-\pi}^{\pi}\int_{-\pi}^{\pi}\lvert f_u'(t)\rvert\,du\,dt\\
&= \int_{-\pi}^{\pi}V(f_u)\,du\\
&\le 2\pi\times 4n\lVert f\rVert_\infty.
\end{aligned}$$

D'où l'inégalité de Spijker (3) :

$$\boxed{V(f) \le 2\pi n\,\lVert f\rVert_\infty}$$

#### Compléments de cours — Partie 5 (fractions rationnelles sur le cercle)

**Polynôme réfléchi-conjugué.** Pour $Q \in \mathbb{C}_n[X]$, $Q^*(X) = X^n\overline{Q}(1/X) \in \mathbb{C}_n[X]$ vérifie, pour $z = e^{it}$ : $Q^*(z) = z^n\overline{Q(z)}$. C'est l'astuce qui transforme une équation avec conjugués sur $\mathcal{U}$ en une équation polynomiale : $f_u(t) = y \iff S(e^{it}) = 0$ avec $\deg S \le 2n$ (Q14), d'où au plus $2n$ antécédents de chaque niveau.

**Intégrale de $\lvert a\cos+b\sin\rvert$.** $\int_{-\pi}^{\pi}\lvert\cos(u-\omega)\rvert du = 4$ (périodicité de $\lvert\cos\rvert$), et $a\cos u + b\sin u = \sqrt{a^2+b^2}\cos(u-\omega)$, d'où $\int_{-\pi}^{\pi}\lvert a\cos u+b\sin u\rvert du = 4\sqrt{a^2+b^2}$ (Q15). Appliquée à $f_u'$ avec $a = g'(t)$, $b = h'(t)$, elle donne $\int_{-\pi}^{\pi}\lvert f_u'(t)\rvert du = 4\lvert f'(t)\rvert$ (Q16).

**Inégalité de Spijker.** En moyennant en $u$ la borne de Bernstein $V(f_u) \le 4n\lVert f\rVert_\infty$ (Q13 + Q14), on obtient $V(f) \le 2\pi n\lVert f\rVert_\infty$ (Q17) : la constante $2\pi n$ vient du degré $n$ de la fraction rationnelle.

## Partie 6 — La version de Spijker du théorème matriciel de Kreiss

C'est la conclusion : on majore $b(M)$ par $b_0(M)$ au prix d'un facteur $e\,n$. **Rappel de cours** : intégration par parties sur $[-\pi,\pi]$ d'une fonction $2\pi$-périodique (les termes de bord se compensent) ; inégalité $(1+1/p)^p \le e$ pour $p \ge 1$, avec minimum de $r^m/(r-1)$ atteint en $r = m/(m-1)$.

### Q18
> [!INDICATION]
> Poser $F_r(z) = X^TR_{rz}(M)Y$. Montrer que $F_r \in \mathcal{R}_n$ : utiliser Q6 pour écrire $F_r = \tilde P/\tilde Q$ avec $\tilde Q(z) = \chi_M(rz)/r^n$ unitaire de degré $n$, et Q3 pour localiser les pôles dans $\mathcal{D}_{1/r}$.

> [!INDICATION]
> (ii) est exactement la formule intégrale de Q10. Pour (i) : appliquer la définition de $b_0(M)$ en $rz$ (avec $\lvert rz\rvert>1$) et utiliser $\lvert X^TAY\rvert \le \lVert A\rVert_{op}$ pour $X,Y\in\Sigma_n$ (Q2).

#### Solution
Posons $F_r(z) = X^TR_{rz}(M)Y$. D'après Q6 en $w = rz$, $F_r(z) = P_{M,X,Y}(rz)/\chi_M(rz)$. Avec

$$\begin{aligned}
\tilde{Q}(z) &= \frac{\chi_M(rz)}{r^n},\\
\tilde{P}(z) &= \frac{P_{M,X,Y}(rz)}{r^n}.
\end{aligned}$$

on a $\tilde Q$ unitaire de degré $n$, $\tilde P \in \mathbb{C}_n[X]$, donc $F_r = \tilde P/\tilde Q \in \mathcal{R}_n$. Ses pôles sont des $\lambda/r$, $\lambda \in \sigma(M)$ ; comme $M \in \mathcal{B}_n$, Q3 donne $\sigma(M)\subset\mathcal{D}$, donc **tous les pôles de $F_r$ sont dans $\mathcal{D}_{1/r}$**.

**(ii)** C'est Q10 avec $u(t) = F_r(e^{it}) = X^TR_{re^{it}}(M)Y$ :

Pour tout $k\in\mathbb{N}$ :

$\boxed{X^TM^kY = \frac{r^{k+1}}{2\pi}\int_{-\pi}^{\pi}F_r(e^{it})\,e^{i(k+1)t}\,dt}$

**(i)** Soit $z \notin\mathcal{D}_{1/r}$ : $\lvert rz\rvert > 1$, donc par définition de $b_0(M)$,

$$\begin{aligned}
\phi_M(rz) &= (r\lvert z\rvert-1)\lVert R_{rz}(M)\rVert_{op}\\
&\le b_0(M).
\end{aligned}$$

Comme $X,Y\in\Sigma_n$, Q2 donne $\lvert F_r(z)\rvert = \lvert X^TR_{rz}(M)Y\rvert \le \lVert R_{rz}(M)\rVert_{op}$, d'où

$$\boxed{\lvert F_r(z)\rvert \le \frac{b_0(M)}{r\lvert z\rvert-1}}$$

### Q19
> [!INDICATION]
> Poser $f(t) = F_r(e^{it})$ et intégrer par parties dans Q18 (ii) : les termes de bord s'annulent car $f$ est $2\pi$-périodique. Il vient $\lvert X^TM^kY\rvert \le \frac{r^{k+1}}{2\pi(k+1)}V(f)$.

> [!INDICATION]
> Majorer $V(f)$ par (3) (car $F_r\in\mathcal{R}_n$) et $\lVert f\rVert_\infty$ par Q18 (i) sur le cercle unité ($\lvert z\rvert = 1$).

#### Solution
Soit $f(t) = F_r(e^{it})$ : $f$ est $\mathcal{C}^1$, $2\pi$-périodique (pôles dans $\mathcal{D}_{1/r}$, $1/r<1$), et $F_r \in \mathcal{R}_n$. Intégrons par parties dans (ii), avec $v = e^{i(k+1)t}/(i(k+1))$ :

$$\int_{-\pi}^{\pi}f(t)e^{i(k+1)t}\,dt = \Bigl[f(t)v(t)\Bigr]_{-\pi}^{\pi} - \int_{-\pi}^{\pi}f'(t)v(t)\,dt.$$

Le terme de bord est nul ($f(\pi)=f(-\pi)$ et $e^{i(k+1)\pi}=e^{-i(k+1)\pi}$), donc

$$\begin{aligned}
\left\lvert\int_{-\pi}^{\pi}f(t)e^{i(k+1)t}\,dt\right\rvert &\le \frac{1}{k+1}\int_{-\pi}^{\pi}\lvert f'(t)\rvert\,dt\\
&= \frac{V(f)}{k+1}.
\end{aligned}$$

d'où $\lvert X^TM^kY\rvert \le \frac{r^{k+1}}{2\pi(k+1)}V(f)$. Par (3) : $V(f) \le 2\pi n\lVert f\rVert_\infty$ ; par Q18 (i) sur $\mathcal{U}$ : $\lVert f\rVert_\infty \le \frac{b_0(M)}{r-1}$. Donc

Pour tout $k\in\mathbb{N}$ :

$$\begin{aligned}
\lvert X^TM^kY\rvert &\le \frac{r^{k+1}}{2\pi(k+1)}\times 2\pi n\times\frac{b_0(M)}{r-1}\\
&= \boxed{\frac{r^{k+1}\,n\,b_0(M)}{(k+1)(r-1)}}
\end{aligned}$$

> [!PIEGE]
> L'intégration par parties exige la périodicité de $f$ (ou des termes de bord nuls) : c'est précisément parce que les pôles de $F_r$ sont **strictement** à l'intérieur du disque ($\mathcal{D}_{1/r}$) que $t \mapsto F_r(e^{it})$ est $\mathcal{C}^1$ et $2\pi$-périodique sur $[-\pi,\pi]$.

### Q20
> [!INDICATION]
> Q2 donne $\lVert M^k\rVert_{op} = \max_{\Sigma_n^2}\lvert X^TM^kY\rvert$, donc Q19 majore $\lVert M^k\rVert_{op}$ pour **tout** $r>1$ : il reste à optimiser en $r$ pour $k$ fixé.

> [!INDICATION]
> Poser $m = k+1$ et minimiser $r \mapsto r^m/(r-1)$ sur $]1,+\infty[$ (dérivée, minimum en $r = m/(m-1)$ pour $m\ge2$) ; conclure avec $(1+1/(m-1))^{m-1} \le e$. Passer au sup sur $k$.

#### Solution
D'après Q2, $\lVert M^k\rVert_{op} = \max_{(X,Y)\in\Sigma_n^2}\lvert X^TM^kY\rvert$, donc pour tout $r>1$ :

$$\lVert M^k\rVert_{op} \le \frac{r^{k+1}\,n\,b_0(M)}{(k+1)(r-1)}.$$

Fixons $k$, posons $m = k+1 \ge 1$, et minimisons $g(r) = r^m/(r-1)$ sur $]1,+\infty[$ :

$$g'(r) = \frac{r^{m-1}((m-1)r - m)}{(r-1)^2}.$$

Si $m=1$, $\inf_{r>1}g(r) = 1$. Si $m \ge 2$, le minimum est en $r_m = m/(m-1)$ et vaut

$$\begin{aligned}
\frac{r_m^m}{r_m-1} &= \frac{m^m}{(m-1)^{m-1}}\\
&= m\left(1+\frac{1}{m-1}\right)^{m-1}\\
&\le e\,m.
\end{aligned}$$

Dans les deux cas $\inf_{r>1} r^m/(r-1) \le e\,m$, donc

$$\begin{aligned}
\lVert M^k\rVert_{op} &\le \frac{n\,b_0(M)}{m}\times e\,m\\
&= e\,n\,b_0(M).
\end{aligned}$$

pour tout $k$. En passant au supremum sur $k$ (avec $b(M) = \sup_{k\in\mathbb{N}}\lVert M^k\rVert_{op}$), c'est l'inégalité (4) :

$\boxed{b(M) \le e\,n\,b_0(M)}$

> [!METHODE]
> Optimisation d'un paramètre auxiliaire : quand une inégalité vaut pour tout $r>1$, on optimise **avant** de passer au sup sur $k$ (chaque $k$ a son propre $r$ optimal $r_m = m/(m-1)$). La constante $e$ vient de $(1+1/p)^p \uparrow e$.

#### Compléments de cours — Partie 6 (théorème matriciel de Kreiss, version de Spijker)

**Énoncé.** Si $M \in \mathcal{B}_n$ (puissances bornées en norme d'opérateur), alors $b(M) = \sup_k\lVert M^k\rVert_{op} \le e\,n\,b_0(M)$ avec $b_0(M) = \sup_{\lvert z\rvert>1}(\lvert z\rvert-1)\lVert R_z(M)\rVert_{op}$. Kreiss (1962) obtenait une constante de l'ordre de $n^2$ (ou $e\,n$ avec une autre normalisation) ; Spijker (1991) obtient $e\,n$, asymptotiquement optimale.

**Schéma de la preuve.** (1) La résolvante hors du disque est contrôlée par $b(M)$ : $\phi_M \le b(M)$ (Q8, série de Neumann). (2) Réciproquement, $X^TM^kY$ s'exprime comme coefficient de Fourier de $X^TR_{re^{it}}(M)Y$ (Q10) ; cette fonction de $t$ est $F_r(e^{it})$ avec $F_r \in \mathcal{R}_n$ à pôles dans $\mathcal{D}_{1/r}$ (Q18). (3) Une intégration par parties (périodicité) fait apparaître $V(F_r(e^{i\cdot}))/(k+1)$, que l'inégalité de Spijker $V \le 2\pi n\lVert\cdot\rVert_\infty$ (Q17) majore par $2\pi n\,b_0(M)/(r-1)$ (Q19). (4) Optimisation en $r$ : $r = (k+1)/k$ donne le facteur $e$ (Q20).

## Bilan

**Méthodes à retenir** :

- Norme d'opérateur : maximum sur la sphère unité (compacité en dimension finie), formule du quotient, sous-multiplicativité, et $\lVert M\rVert_{op} = \max_{\Sigma_n^2}\lvert X^TMY\rvert$ (Q1–Q2) ;
- $\mathcal{B}_n$ : spectre dans $\mathcal{D}$ nécessaire, pas suffisant (bloc de Jordan, Q3–Q4) ;
- Résolvante : série de Neumann $R_z(M) = \sum_j M^j/z^{j+1}$ pour $\lvert z\rvert>1$ si $M\in\mathcal{B}_n$, d'où $\phi_M(z) \le b(M)$ (Q7–Q8) ; coefficients de Fourier et formule intégrale de $X^TM^kY$ (Q9–Q10) ;
- Variation totale : $V(f) = \int\lvert f'\rvert$, non comparable à $\lVert\cdot\rVert_\infty$ sur $\mathcal{C}^1$ (Q11) ; si $f'$ a un nombre fini de zéros, $V(f) = \sum_j\lvert f(t_{j+1})-f(t_j)\rvert$ et $V(f) \le 2\max_y N(y)\lVert f\rVert_\infty$ par comptage des préimages (Q12–Q13) ;
- Fractions rationnelles sur $\mathcal{U}$ : $f_u=y \iff S(e^{it})=0$, $\deg S\le 2n$ (polynômes réfléchis-conjugués, Q14) ; $\int_{-\pi}^{\pi}\lvert a\cos u+b\sin u\rvert du = 4\sqrt{a^2+b^2}$ (Q15) ; inégalité de Spijker $V(f) \le 2\pi n\lVert f\rVert_\infty$ (Q16–Q17) ;
- Kreiss–Spijker : interpolation $F_r$ de la résolvante (Q18), intégration par parties périodique + (3) (Q19), optimisation en $r = m/(m-1)$ donnant $e$ (Q20).

**Pré-requis à revoir** : compacité en dimension finie et norme subordonnée ; rayon spectral et blocs de Jordan ; série de Neumann et propriété de la résolvante ; séries de Fourier (orthogonalité des $e^{ikt}$) ; intégration par parties d'une fonction périodique ; inégalité $(1+1/p)^p \le e$.

**Questions classiques transposables à d'autres sujets** : Q2 (max d'une forme bilinéaire sur la sphère), Q7–Q8 (Neumann + borne de la résolvante, ex. stabilité de schémas numériques), Q9–Q10 (lecture de coefficients de Fourier), Q13 (Bernstein par comptage de préimages), Q15 (intégrale de $\lvert a\cos+b\sin\rvert$, norme $L^1$ des harmoniques), Q19 (intégration par parties périodique), Q20 (optimisation d'un paramètre auxiliaire dans une inégalité valable pour tout $r>1$).

**Limites de la source** : le sujet a été fourni en texte intégral, sans figure ; aucune question ne dépend d'un document graphique, donc aucune limite de lecture à signaler.
