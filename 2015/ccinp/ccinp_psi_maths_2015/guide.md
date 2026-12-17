# CCINP PSI — Maths 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Mathématiques du concours CCINP, filière PSI, session 2015 (PSIMA02, 4 heures, calculatrices autorisées, 7 pages). Un seul problème en **trois parties indépendantes** (sauf la question I.2, réutilisée partout), soit **28 questions**, autour du système différentiel linéaire $X'(t) = A(t)X(t)$ à coefficients continus.

**Découpage et notions mobilisées** :

- **Partie I (Q1–Q7)** : équations différentielles linéaires — théorème de Cauchy-Lipschitz linéaire (existence, unicité globale, dimension $n$ de l'espace des solutions), vecteurs propres communs de $A(t)$ et réduction à une équation scalaire $\alpha' = \lambda\alpha$ ; deux exemples explicites en dimension 2 (réduction, trace/déterminant) ;
- **Partie II (Q8–Q18)** : cas $A$ constante — norme matricielle subordonnée et sous-multiplicativité, formule de Taylor avec reste intégral, séries entières et exponentielle matricielle $e^{tA}$, puis exemple en dimension 4 mené par division euclidienne par le polynôme caractéristique et théorème de Cayley-Hamilton ;
- **Partie III (Q19–Q28)** : analyse — intégrales à paramètre et convergence dominée, intégration par parties sous le signe intégral, intégrale de Gauss $\int_0^{+\infty} e^{-t^2}dt = \sqrt{\pi}/2$ obtenue **sans coordonnées polaires** (constante $F+G$), puis les fonctions $u, v$ (transformées de Laplace de $x^{-1/2}$) ramenées à un système $2\times2$ étudié via Q2.

**Difficulté et gestion du temps** : compter environ 1 h 20 par partie. La partie I est très guidée (Q2 est la clé réutilisée en I.3, I.4 et III.2.4) ; la partie II demande de l'aisance (Taylor avec reste intégral en Q11–Q12, astuce de division euclidienne en Q14–Q16) ; la partie III est astucieuse mais chaque question est une application directe du cours d'intégration. **Questions abordables à ne pas manquer** : Q1, Q2, Q6, Q8, Q9, Q17, Q19, Q22, Q23, Q26. Ne pas bloquer plus de quelques minutes sur Q12 ou Q18 : la méthode (reste intégral, Cayley-Hamilton) rapporte même sans le calcul final.

**Limite de la source** : extraction texte du sujet ; l'exposant ² de l'intégrale définissant $F$ en III.1.2 est illisible et a été restauré ($F = I^2$), seule lecture cohérente avec III.1.3–III.1.5 — voir Q20 et la revue. Aucune figure n'est nécessaire.

## Partie I — Quelques exemples d'étude d'un système différentiel

Cette partie pose le cadre (Cauchy-Lipschitz linéaire, Q1) puis exhibe le mécanisme-clé : un **vecteur propre commun** de tous les $A(t)$ réduit le système à une équation scalaire (Q2). Les questions Q3–Q7 en sont des applications en dimension 2.

**Rappels de cours.** Pour un système linéaire $X' = A(t)X$ à coefficients continus sur $I$, le théorème de Cauchy-Lipschitz linéaire donne, pour tout $t_0 \in I$ et tout $X_0$, une unique solution définie sur $I$ tout entier avec $X(t_0) = X_0$ ; l'espace des solutions est donc un espace vectoriel de dimension $n$. Pour une équation scalaire $\alpha' = \lambda(t)\alpha$ avec $\lambda$ continue, les solutions sont les $c\,e^{\int_{t_0}^t \lambda(s)ds}$.

### Q1 (I.1)
> [!INDICATION]
> Énoncer la forme du théorème de Cauchy-Lipschitz pour un système linéaire à coefficients continus : unicité globale, existence pour toute condition initiale.

> [!INDICATION]
> L'application « évaluation en $t_0$ » est linéaire, injective (unicité) et surjective (existence) de l'espace des solutions vers $\mathbb{C}^n$ : c'est un isomorphisme. Quelle dimension en déduire ?

#### Solution
Le théorème de Cauchy-Lipschitz linéaire affirme que, $A$ étant continue sur $I$ :

- pour tout $t_0 \in I$ et tout $X_0 \in \mathbb{C}^n$, il existe une **unique solution de $(E)$ définie sur $I$ tout entier** telle que $X(t_0) = X_0$ ;
- l'application $X \mapsto X(t_0)$ est un **isomorphisme** du $\mathbb{C}$-espace vectoriel des solutions de $(E)$ sur $\mathbb{C}^n$.

En particulier, l'ensemble des solutions de $(E)$ est un **espace vectoriel de dimension $n$**.

> [!METHODE]
> Pour tout système linéaire continu, « dimension de l'espace des solutions = $n$ » et « une base de solutions s'obtient en évaluant en un point » : le Wronskian en un point suffit à tester l'indépendance.

### Q2 (I.2)
> [!INDICATION]
> Poser $X = \alpha V$, calculer $X'$, et utiliser l'hypothèse $A(t)V = \lambda(t)V$ : il reste une équation sur $\alpha$ seule.

> [!INDICATION]
> C'est une équation linéaire du premier ordre $\alpha' = \lambda\alpha$ ; écrire ses solutions avec une primitive de $\lambda$ (continue) et une exponentielle.

#### Solution
Soit $X(t) = \alpha(t)V$. Alors $X'(t) = \alpha'(t)V$ et, comme $A(t)V = \lambda(t)V$ :

X est solution de $(E)$ si et seulement si $\alpha'(t)V = \alpha(t)\lambda(t)V$, et comme $V \neq 0$ :

$$
\alpha'(t) = \lambda(t)\,\alpha(t)
$$

L'équation obtenue est l'équation différentielle linéaire du premier ordre

$$
\alpha'(t) - \lambda(t)\,\alpha(t) = 0
$$

dont les solutions sont, $\lambda$ étant continue sur $I$ :

$$
\alpha(t) = c\,\exp\!\left(\int_{t_0}^{t} \lambda(s)\,ds\right), \qquad c \in \mathbb{C}
$$

**Conclusion** : les solutions de $(E)$ de la forme $\alpha V$ sont exactement les $X(t) = c\,e^{\int_{t_0}^t \lambda} V$. C'est ce résultat qui sera appliqué en I.3, I.4 et III.2.4.

> [!METHODE]
> Dès qu'un vecteur non nul $V$ est propre commun à tous les $A(t)$, chercher les solutions sous la forme $\alpha(t)V$ : le système se réduit à une équation scalaire.

### Q3 (I.3)
> [!INDICATION]
> Remarquer que $\binom{1}{1}$ est vecteur propre de $A$ ; pour quelle valeur propre ?

> [!INDICATION]
> La seconde valeur propre s'obtient par la trace ou le déterminant ; que signifie l'hypothèse $a-1-b \neq 0$ ?

> [!INDICATION]
> Trouver un vecteur propre pour la seconde valeur propre, appliquer Q2, et conclure avec la dimension 2 (Q1) après avoir testé l'indépendance (déterminant en $t=0$).

#### Solution
$$
A = \begin{pmatrix} a & 1-a \\ b & 1-b \end{pmatrix}
$$

On a $A\binom{1}{1} = \binom{1}{1}$ : $V_1 = \binom{1}{1}$ est vecteur propre pour la valeur propre $1$.

De plus $\det A = a(1-b) - b(1-a) = a-b$ et $\operatorname{tr} A = a+1-b$, donc la seconde valeur propre est $\lambda_2 = \operatorname{tr}A - 1 = a-b$ ; l'hypothèse $a-1-b \neq 0$ signifie $a-b \neq 1$ : **les deux valeurs propres sont distinctes**.

Un vecteur propre pour $a-b$ est $V_2 = \binom{1-a}{-b}$ (non nul, sinon $a = 1$ et $b = 0$, ce qui est exclu) :

$$
A V_2 = (a-b)\,V_2
$$

D'après Q2, les applications $X_1 : t \mapsto e^{t}\binom{1}{1}$ et $X_2 : t \mapsto e^{(a-b)t}\binom{1-a}{-b}$ sont solutions de $(E)$. Elles sont linéairement indépendantes : en $t = 0$, le déterminant de leurs vecteurs initiaux vaut :

$$
\det\begin{pmatrix} 1 & 1-a \\ 1 & -b \end{pmatrix} = a-b-1 \neq 0
$$

L'espace des solutions étant de dimension 2 (Q1), on conclut :

$$
\boxed{\text{Une base de l'espace des solutions est } \left\{ t \mapsto e^{t}\binom{1}{1},\ t \mapsto e^{(a-b)t}\binom{1-a}{-b} \right\}}
$$

### Q4 (I.4.1)
> [!INDICATION]
> Cas $\mu = 1$ : la matrice est symétrique. Tester les vecteurs $\binom{1}{1}$ et $\binom{1}{-1}$.

> [!INDICATION]
> Appliquer Q2 avec les fonctions propres trouvées ; conclure avec l'indépendance (déterminant en $t_0$).

#### Solution
Si $\mu = 1$ :

$$
A(t) = \begin{pmatrix} a(t) & b(t) \\ b(t) & a(t) \end{pmatrix}
$$

On vérifie :

$$
A(t)\binom{1}{1} = (a(t)+b(t))\binom{1}{1}
$$

$$
A(t)\binom{1}{-1} = (a(t)-b(t))\binom{1}{-1}
$$

D'après Q2, en notant $\Lambda_{\pm}(t) = \int_{t_0}^{t} (a(s) \pm b(s))\,ds$ :

$$
\boxed{X_1 : t \mapsto e^{\Lambda_+(t)}\binom{1}{1}, \quad X_2 : t \mapsto e^{\Lambda_-(t)}\binom{1}{-1} \text{ forment une base des solutions}}
$$

(elles sont indépendantes : déterminant en $t_0$ égal à $-2$ ; l'espace des solutions est de dimension 2).

### Q5 (I.4.2)
> [!INDICATION]
> Commencer par $V_1 = \binom{1}{1}$ : calculer $A(t)V_1$ et simplifier la seconde composante.

> [!INDICATION]
> Pour $V_2$, essayer un vecteur de la forme $\binom{\mu}{-1}$ ; calculer $A(t)V_2$ et reconnaître un multiple de $V_2$.

#### Solution
Posons $V_1 = \binom{1}{1}$ et $V_2 = \binom{\mu}{-1}$ (vecteurs non nuls). Avec $V_1$ :

$$
A(t)V_1 = \binom{a(t)+\mu b(t)}{b(t)+a(t)+(\mu-1)b(t)}
$$

$$
b(t)+a(t)+(\mu-1)b(t) = a(t)+\mu b(t)
$$

donc $A(t)V_1 = \lambda_1(t)V_1$ avec $\lambda_1(t) = a(t)+\mu b(t)$. Avec $V_2$ :

$$
A(t)V_2 = \binom{\mu a(t)-\mu b(t)}{\mu b(t)-a(t)-(\mu-1)b(t)}
$$

$$
\mu b(t)-a(t)-(\mu-1)b(t) = b(t)-a(t)
$$

$$
A(t)V_2 = (a(t)-b(t))\binom{\mu}{-1}
$$

Ainsi $\lambda_1 = a+\mu b$ avec $V_1 = \binom{1}{1}$, et $\lambda_2 = a-b$ avec $V_2 = \binom{\mu}{-1}$.

Les fonctions $\lambda_1, \lambda_2$ sont continues comme combinaisons de $a$ et $b$.

### Q6 (I.4.3)
> [!INDICATION]
> Calculer $\lambda_1(t) - \lambda_2(t)$ avec les expressions de Q5 ; utiliser que $b$ ne s'annule jamais sur $I$.

#### Solution
D'après Q5 :

$$
\lambda_1(t) - \lambda_2(t) = (\mu+1)\,b(t)
$$

Comme $b$ ne s'annule jamais sur $I$ :

$$
\forall t \in I,\ \lambda_1(t) \neq \lambda_2(t) \iff \mu+1 \neq 0
$$

$$
\boxed{\text{Condition nécessaire et suffisante : } \mu \neq -1}
$$

> [!PIEGE]
> Ne pas oublier l'hypothèse « $b$ ne s'annule jamais » : c'est elle qui permet de conclure quel que soit $t$.

### Q7 (I.4.4)
> [!INDICATION]
> Sous la condition de Q6, montrer que $V_1, V_2$ forment une base de $\mathbb{C}^2$ (calculer leur déterminant).

> [!INDICATION]
> Appliquer Q2 à chaque couple $(V_i, \lambda_i)$ ; conclure avec la dimension 2.

#### Solution
Si $\mu \neq -1$ :

$$
\det\begin{pmatrix} 1 & \mu \\ 1 & -1 \end{pmatrix} = -1-\mu \neq 0
$$

$V_1$ et $V_2$ forment une base de $\mathbb{C}^2$. D'après Q2, $X_1 : t \mapsto e^{\Lambda_1(t)}V_1$ et $X_2 : t \mapsto e^{\Lambda_2(t)}V_2$, avec

$$
\Lambda_1(t) = \int_{t_0}^{t} \big(a(s)+\mu b(s)\big)\,ds
$$

$$
\Lambda_2(t) = \int_{t_0}^{t} \big(a(s)-b(s)\big)\,ds
$$

sont deux solutions indépendantes de $(E)$. L'espace des solutions étant de dimension 2 (Q1) :

$$
\boxed{\left\{ t \mapsto e^{\Lambda_1(t)}\binom{1}{1},\ t \mapsto e^{\Lambda_2(t)}\binom{\mu}{-1} \right\} \text{ est une base de l'espace des solutions}}
$$

#### Compléments de cours — Partie I (systèmes linéaires et vecteurs propres communs)

**Cauchy-Lipschitz linéaire.** Si $A : I \to \mathcal{M}_n(\mathbb{C})$ est continue, le système $X' = A(t)X$ admet, pour toute condition initiale $X(t_0) = X_0$, une unique solution définie sur $I$ tout entier. L'application $X \mapsto X(t_0)$ identifie l'espace des solutions à $\mathbb{C}^n$ : dimension $n$, et une famille de $n$ solutions est une base si et seulement si les vecteurs initiaux forment une base de $\mathbb{C}^n$ (Wronskian en $t_0$ non nul).

**Vecteur propre commun (Q2).** Si $A(t)V = \lambda(t)V$ pour tout $t$ avec $V \neq 0$, les solutions cherchées sous la forme $X = \alpha V$ correspondent aux solutions de $\alpha' = \lambda\alpha$, soit $\alpha = c\,e^{\int\lambda}$. Si l'on trouve $n$ tels vecteurs formant une base de $\mathbb{C}^n$, on a une base de l'espace des solutions.

**Exemple I.3.** Pour la matrice $A$ de Q3 (coefficients $a, 1-a, b, 1-b$) : $\binom{1}{1}$ est propre pour 1, $\det A = a-b$, $\operatorname{tr}A = a+1-b$, donc la seconde valeur propre est $a-b$ ; l'hypothèse $a-b \neq 1$ les distingue, et $\binom{1-a}{-b}$ est propre pour $a-b$.

**Exemple I.4.** Pour la matrice $A(t)$ de Q5 (coefficients $a, \mu b, b, a+(\mu-1)b$) : $\binom{1}{1}$ est propre pour $\lambda_1 = a+\mu b$ et $\binom{\mu}{-1}$ pour $\lambda_2 = a-b$ ; les valeurs propres sont distinctes en tout $t$ si et seulement si $(\mu+1)b(t) \neq 0$, i.e. $\mu \neq -1$ puisque $b$ ne s'annule pas.

## Partie II — Développement en série entière des solutions pour A constante

Cette partie établit la formule $X(t) = e^{tA}X(0) = \sum_k \frac{t^k}{k!}A^kX_0$ (Q10–Q12), après avoir montré que la norme subordonnée est sous-multiplicative (Q8–Q9) — ce qui sert à majorer les restes. L'exemple Q13–Q18 calcule explicitement $e^{tA}X_0$ en dimension 4 par division euclidienne par $P_A$ et Cayley-Hamilton.

**Rappels de cours.** Norme subordonnée $N(A) = \sup_{X\neq0} \|AX\|/\|X\|$ : c'est une norme, et $N(AB) \leq N(A)N(B)$. Formule de Taylor avec reste intégral à l'ordre $p$ pour $f \in \mathcal{C}^{p+1}$ : $f(t) = \sum_{k=0}^p \frac{t^k}{k!}f^{(k)}(0) + \int_0^t \frac{(t-u)^p}{p!}f^{(p+1)}(u)du$. Théorème de Cayley-Hamilton : $P_A(A) = 0$, donc pour $k \geq \deg P_A$, $A^k$ s'exprime via le reste de la division de $X^k$ par $P_A$. Série entière $\sum a_k t^k$ : rayon $R$ donné par d'Alembert $\left|\frac{a_{k+1}}{a_k}\right| \to 1/R$ ; $\sum \frac{t^k}{k!} = e^t$.

### Q8 (II.1.1)
> [!INDICATION]
> Vérifier les trois axiomes d'une norme. Pour « $N(A)=0 \Rightarrow A=0$ », appliquer $AX=0$ aux vecteurs de la base canonique.

#### Solution
- $N(A) \geq 0$ est clair ; si $N(A) = 0$, alors $AX = 0$ pour tout $X \in \mathbb{C}^n$, donc $A = 0$ en prenant $X = e_k$ (base canonique) ; réciproquement $N(0) = 0$.
- Homogénéité : $N(\lambda A) = |\lambda|\,N(A)$ par homogénéité de la norme vectorielle.
- Inégalité triangulaire : pour tout $X$, $\|(A+B)X\| \leq \|AX\| + \|BX\| \leq (N(A)+N(B))\|X\|$, d'où en passant au sup sur $X \neq 0$ :

$$
N(A+B) \leq N(A) + N(B)
$$

**$N$ est donc bien une norme sur $\mathcal{M}_n(\mathbb{C})$.**

### Q9 (II.1.2)
> [!INDICATION]
> Partir de $\|ABX\|$, majorer par $N(A)\|BX\|$, puis par $N(A)N(B)\|X\|$, et passer au sup.

#### Solution
Pour tout $X \neq 0$ : $\|ABX\| \leq N(A)\,\|BX\| \leq N(A)\,N(B)\,\|X\|$. En passant au sup sur $X \neq 0$ :

$$
\boxed{N(AB) \leq N(A)\,N(B)}
$$

> [!METHODE]
> La sous-multiplicativité de la norme subordonnée est l'outil qui permet de sommer/majorer des produits de matrices : $\|A^k X\| \leq N(A)^k\|X\|$.

### Q10 (II.2.1)
> [!INDICATION]
> Récurrence sur $k$ : si $X \in \mathcal{C}^k$ et $X^{(k)} = A^kX$, alors $X^{(k)} = A^kX \in \mathcal{C}^k$ (car $A$ constante), donc $X \in \mathcal{C}^{k+1}$ et dériver $X^{(k)} = A^kX$.

#### Solution
Montrons par récurrence que $X \in \mathcal{C}^k$ et $X^{(k)} = A^k X$ pour tout $k \geq 0$. Initialisation ($k = 0$) : $X^{(0)} = X = A^0 X$. Hérédité : si $X \in \mathcal{C}^k$ et $X^{(k)} = A^k X$, alors $X^{(k)} = A^k X \in \mathcal{C}^k$ (car $X \in \mathcal{C}^k$ et $A$ est constante), donc $X \in \mathcal{C}^{k+1}$ et $X^{(k+1)} = (A^kX)' = A^kX' = A^k(AX) = A^{k+1}X$.

**Ainsi $X \in \mathcal{C}^{\infty}(I)$ et :**

$$
\boxed{\forall k \in \mathbb{N},\ \forall t \in I,\ X^{(k)}(t) = A^k X(t)}
$$

### Q11 (II.2.2)
> [!INDICATION]
> Écrire la formule de Taylor avec reste intégral à l'ordre $p$ en 0 (licite car $X \in \mathcal{C}^{p+1}$ par Q10), puis remplacer $X^{(k)}(0) = A^kX_0$ et $X^{(p+1)}(u) = A^{p+1}X(u)$.

#### Solution
$X$ étant $\mathcal{C}^{\infty}$ (Q10), la formule de Taylor avec reste intégral à l'ordre $p$ en 0 s'écrit :

$$
X(t) = \sum_{k=0}^{p} \frac{t^k}{k!} X^{(k)}(0) + \int_0^t \frac{(t-u)^p}{p!}\,X^{(p+1)}(u)\,du
$$

En remplaçant $X^{(k)}(0) = A^k X_0$ et $X^{(p+1)}(u) = A^{p+1}X(u)$ (Q10) :

$$
\boxed{X(t) = \sum_{k=0}^{p} \frac{t^k}{k!} A^k X_0 + \int_0^t \frac{(t-u)^p}{p!} A^{p+1} X(u)\,du}
$$

### Q12 (II.2.3)
> [!INDICATION]
> Majorer le reste : $X$ continue sur le segment compact entre 0 et $t$, donc $\|X\|$ y est bornée ; utiliser Q9 pour sortir $N(A)^{p+1}$.

> [!INDICATION]
> Le terme $N(A)^{p+1}|t|^{p+1}/(p+1)!$ tend vers 0 (les factorielles l'emportent) : conclure $X(t) = \sum_k \frac{t^k}{k!}A^kX_0$.

> [!INDICATION]
> Pour les coordonnées : majorer $|(A^kX_0)_j|$ par $N(A)^k\|X_0\|$ et reconnaître une série entière de rayon $+\infty$.

#### Solution
Notons $R_p(t)$ le reste intégral. Sur le segment compact entre 0 et $t$, $X$ est continue, donc $M_t = \sup \|X(u)\| < +\infty$. Alors :

$$
\|R_p(t)\| \leq M_t\, N(A)^{p+1}\, \frac{|t|^{p+1}}{(p+1)!}
$$

Or la série $\sum_k \frac{N(A)^k |t|^k}{k!}$ converge (série de $e^{N(A)|t|}$), donc son terme général tend vers 0 : $\|R_p(t)\| \to 0$ quand $p \to +\infty$. Ainsi, pour tout $t$ :

$$
X(t) = \sum_{k=0}^{+\infty} \frac{t^k}{k!} A^k X_0
$$

$$
\boxed{X(t) = e^{tA} X_0 \quad \text{pour tout } t \in \mathbb{R}}
$$

Chaque coordonnée $x_j(t) = \sum_k \frac{t^k}{k!} (A^k X_0)_j$ est majorée en module par $\|X_0\| \sum_k \frac{(N(A)|t|)^k}{k!}$ : c'est une **série entière de rayon de convergence $+\infty$**. Les coordonnées de $X$ sont donc développables en série entière sur $\mathbb{R}$.

> [!PIEGE]
> Ne pas oublier de justifier que $\|X(u)\|$ est bornée entre 0 et $t$ (continuité sur un compact) ; le cas $t < 0$ se traite de même avec $|t|$ et $\int_t^0$.

### Q13 (II.3.1)
> [!INDICATION]
> Calculer $\det(XI_4 - A)$ en développant par rapport à la première colonne, deux fois de suite.

#### Solution
$$
A = \begin{pmatrix} 1 & 0 & -1 & 1 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 1 & 0 \end{pmatrix}
$$

$$
X I_4 - A = \begin{pmatrix} X-1 & 0 & 1 & -1 \\ 0 & X-1 & -1 & 0 \\ 0 & 0 & X-1 & 0 \\ 0 & 0 & -1 & X \end{pmatrix}
$$

En développant par rapport à la première colonne, puis à nouveau par rapport à la première colonne du mineur :

$$
P_A(X) = (X-1)\,(X-1)\,\det\begin{pmatrix} X-1 & 0 \\ -1 & X \end{pmatrix}
$$

$$
\boxed{P_A(X) = X\,(X-1)^3}
$$

### Q14 (II.3.2)
> [!INDICATION]
> Les degrés de $1, X, X(X-1), X(X-1)^2$ sont $0,1,2,3$ : famille échelonnée en degrés, donc base de $\mathbb{C}_3[X]$.

> [!INDICATION]
> Écrire le reste $R = a + bX + cX(X-1) + dX(X-1)^2$. Comme $0$ est racine simple et $1$ racine triple de $P_A$, égaler $R(0)$ à $0^k$, et $R(1), R'(1), R''(1)$ à $1, k, k(k-1)$.

#### Solution
Les polynômes $1$, $X$, $X(X-1)$, $X(X-1)^2$ ont pour degrés $0, 1, 2, 3$ : la famille est **échelonnée en degrés**, c'est donc une base de $\mathbb{C}_3[X]$.

Soit $k \geq 1$. La division euclidienne de $X^k$ par $P_A$ s'écrit $X^k = Q\,P_A + R$ avec $\deg R \leq 3$, donc $R = a + bX + cX(X-1) + dX(X-1)^2$. Comme $0$ est racine simple et $1$ racine triple de $P_A$, $R$ coïncide avec $X^k$ en 0, et avec $X^k$ et ses dérivées jusqu'à l'ordre 2 en 1 :

- $R(0) = 0^k = 0$ donne $a = 0$ ;
- $R(1) = 1$ donne $b = 1$ ;
- $R'(1) = k$ donne $b + c = k$, soit $c = k-1$ ;
- $R''(1) = k(k-1)$ donne $2c + 2d = k(k-1)$, soit $d = \frac{(k-1)(k-2)}{2}$.

$$
\boxed{R(X) = X + (k-1)\,X(X-1) + \frac{(k-1)(k-2)}{2}\,X(X-1)^2}
$$

> [!METHODE]
> Pour diviser $X^k$ par un polynôme scindé à racines multiples, exprimer le reste dans une base adaptée aux racines et égaler valeurs et dérivées (méthode de Hermite).

### Q15 (II.3.3)
> [!INDICATION]
> Cayley-Hamilton : $P_A(A) = 0$. En évaluant la division de Q14 en $A$, il vient $A^k = R(A)$ pour $k \geq 1$.

#### Solution
Par le théorème de Cayley-Hamilton, $P_A(A) = A(A-I_4)^3 = 0$. Pour $k \geq 1$, $A^k = Q(A)\,P_A(A) + R(A) = R(A)$, donc d'après Q14 :

$$
\boxed{A^k = A + (k-1)\,A(A-I_4) + \frac{(k-1)(k-2)}{2}\,A(A-I_4)^2 \qquad (k \geq 1)}
$$

### Q16 (II.3.4)
> [!INDICATION]
> Calculer $A - I_4$ puis $A(A-I_4)$ directement. Repérer que $A(A-I_4)$ n'a qu'une entrée non nulle.

> [!INDICATION]
> Pour $A(A-I_4)^2 = B(A-I_4)$ avec $B = A(A-I_4)$ : la seule ligne non nulle de $B$ est la deuxième ; regarder la troisième ligne de $A-I_4$.

#### Solution
$$
A - I_4 = \begin{pmatrix} 0 & 0 & -1 & 1 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & -1 \end{pmatrix}
$$

$$
A(A-I_4) = \begin{pmatrix} 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix}
$$

Notons $B = A(A-I_4)$ : sa seule entrée non nulle est le coefficient $(2,3)$, égal à 1. Alors $A(A-I_4)^2 = B(A-I_4)$ a pour seule ligne éventuellement non nulle sa deuxième ligne, qui est la troisième ligne de $A-I_4$, laquelle est nulle :

$$
\boxed{A(A-I_4)^2 = 0}
$$

### Q17 (II.3.5)
> [!INDICATION]
> Rayon : appliquer le critère de d'Alembert à $a_n = (n-1)/n!$.

> [!INDICATION]
> Somme : séparer $\sum (n-1)t^n/n!$ en $\sum n t^n/n! - \sum t^n/n!$, et reconnaître $te^t$ et $e^t - 1$.

#### Solution
Posons $a_n = \frac{n-1}{n!}$ pour $n \geq 1$. Le rapport $\left|\frac{a_{n+1}}{a_n}\right| = \frac{n}{(n+1)(n-1)}$ tend vers 0 (critère de d'Alembert), donc :

$$
\boxed{R = +\infty}
$$

Pour la somme, pour tout $t \in \mathbb{R}$ :

$$
\sum_{n=1}^{+\infty} \frac{(n-1)\,t^n}{n!} = 
\sum_{n=1}^{+\infty} \frac{n\,t^n}{n!} - \sum_{n=1}^{+\infty} \frac{t^n}{n!}
$$

$$
\sum_{n=1}^{+\infty} \frac{n\,t^n}{n!} = t\sum_{n=1}^{+\infty} \frac{t^{n-1}}{(n-1)!}
$$

$$
t\sum_{n=1}^{+\infty} \frac{t^{n-1}}{(n-1)!} = t\,e^t
$$

$$
\sum_{n=1}^{+\infty} \frac{t^n}{n!} = e^t - 1
$$

$$
\boxed{\sum_{n=1}^{+\infty} \frac{(n-1)\,t^n}{n!} = (t-1)\,e^t + 1}
$$

### Q18 (II.3.6)
> [!INDICATION]
> Assembler Q12, Q15 et Q16 : écrire $X(t) = X_0 + \sum_{k\geq1} \frac{t^k}{k!}A^kX_0$ avec $A^k = A + (k-1)B$, $B = A(A-I_4)$, et utiliser Q17 pour sommer.

> [!INDICATION]
> Calculer $AX_0$ et $BX_0$ pour $X_0 = (1,0,1,0)^T$, assembler, puis vérifier $X(0) = X_0$ et $X' = AX$.

#### Solution
D'après Q16, pour $k \geq 1$ : $A^k = A + (k-1)\,B$ avec $B = A(A-I_4)$. D'après Q12, avec $X_0 = (1,0,1,0)^T$ :

$$
X(t) = X_0 + \sum_{k=1}^{+\infty} \frac{t^k}{k!} A^k X_0
$$

$$
X(t) = X_0 + \Big(\sum_{k=1}^{+\infty}\frac{t^k}{k!}\Big) A X_0 + \Big(\sum_{k=1}^{+\infty}\frac{(k-1)t^k}{k!}\Big) B X_0
$$

Avec Q17 : $\sum_{k\geq1} \frac{t^k}{k!} = e^t - 1$ et $\sum_{k\geq1} \frac{(k-1)t^k}{k!} = (t-1)e^t + 1$. De plus $A X_0 = (0,1,1,1)^T$ et $B X_0 = (0,1,0,0)^T$. Donc :

$$
X(t) = \begin{pmatrix}1\\0\\1\\0\end{pmatrix} + (e^t-1)\begin{pmatrix}0\\1\\1\\1\end{pmatrix} + \big((t-1)e^t+1\big)\begin{pmatrix}0\\1\\0\\0\end{pmatrix}
$$

$$
\boxed{X(t) = \begin{pmatrix} 1 \\ t\,e^t \\ e^t \\ e^t - 1 \end{pmatrix}}
$$

Vérification : $X(0) = (1,0,1,0)^T = X_0$ et $X'(t) = (0,(t+1)e^t,e^t,e^t)^T = A X(t)$ ; l'unicité de Cauchy-Lipschitz conclut.

> [!METHODE]
> Pour calculer $e^{tA}X_0$ quand $P_A$ est scindé : reste de la division de $X^k$ par $P_A$ (base adaptée aux racines), Cayley-Hamilton, puis sommation des séries entières $\sum t^k/k!$ et $\sum (k-1)t^k/k!$.

#### Compléments de cours — Partie II (norme subordonnée, exponentielle matricielle, puissances)

**Norme subordonnée.** $N(A) = \sup_{X \neq 0} \frac{\|AX\|}{\|X\|}$ est une norme sur $\mathcal{M}_n(\mathbb{C})$ et vérifie $N(AB) \leq N(A)N(B)$ (Q8–Q9). Conséquence : $\|A^k X\| \leq N(A)^k \|X\|$, ce qui majore toutes les séries de puissances matricielles.

**Exponentielle matricielle.** Pour $A$ constante, toute solution de $X' = AX$ est $\mathcal{C}^{\infty}$ avec $X^{(k)} = A^kX$ (Q10). Taylor avec reste intégral (Q11) puis majoration du reste (Q12) donnent $X(t) = \sum_k \frac{t^k}{k!}A^k X_0 = e^{tA}X_0$, série entière de rayon $+\infty$ coordonnée par coordonnée. Le reste se majore grâce à la continuité de $X$ sur le compact entre 0 et $t$ et à $N(A)^{p+1}|t|^{p+1}/(p+1)! \to 0$.

**Puissances d'une matrice via Cayley-Hamilton.** Si $P_A$ est scindé, le reste de la division de $X^k$ par $P_A$ s'exprime dans une base de $\mathbb{C}_{n-1}[X]$ adaptée aux racines (ici $1, X, X(X-1), X(X-1)^2$ pour $P_A = X(X-1)^3$) ; en évaluant en $A$ (Cayley-Hamilton), on obtient $A^k$ comme combinaison de puissances de $A$ et de $(A-I)$. Ici $A(A-I_4) = E_{2,3}$ et $A(A-I_4)^2 = 0$, donc $A^k = A + (k-1)E_{2,3}$ pour $k \geq 1$, ce qui rend $e^{tA}X_0$ explicite (Q18).

## Partie III — Étude de deux fonctions

La partie III.1 calcule l'intégrale de Gauss **sans coordonnées polaires** : on introduit $F = I^2$ (où $I(x) = \int_0^x e^{-t^2}dt$) et $G(x) = \int_0^1 \frac{e^{-x^2(1+t^2)}}{1+t^2}dt$, on montre que $F' + G' = 0$ donc $F+G$ est constante égale à $G(0) = \pi/4$, et comme $G \to 0$, on lit $\lim I = \sqrt{\pi}/2$. La partie III.2 applique ce résultat à $u(0)$ et ramène $u, v$ à un système différentiel (Q25) résolu par Q2 (Q27).

**Rappels de cours.** Intégrales à paramètre : si $g(x,t)$ et $\partial g/\partial x$ sont continues sur $[a,b]\times J$ (ou dominées), alors $x \mapsto \int g(x,t)dt$ est $\mathcal{C}^1$ et on dérive sous le signe intégral. Convergence dominée : une domination par une fonction intégrable indépendante du paramètre permet de passer à la limite/dériver. Intégration par parties sur $[0,+\infty[$ avec des termes de bord nuls. Changement de variable $u = xt$. Valeurs propres d'une matrice $2\times2$ dépendant d'un paramètre réel.

### Q19 (III.1.1)
> [!INDICATION]
> Sur $[1,+\infty[$, comparer $e^{-t^2}$ à une fonction intégrable simple (par exemple $e^{-t}$, car $t^2 \geq t$) ; sur $[0,1]$, $f$ est continue.

#### Solution
Pour $t \geq 1$, $t^2 \geq t$ donc $0 \leq e^{-t^2} \leq e^{-t}$, et $\int_1^{+\infty} e^{-t}\,dt = e^{-1} < +\infty$. Sur $[0,1]$, $f$ est continue. Par comparaison de fonctions positives :

$$
\boxed{\int_0^{+\infty} e^{-t^2}\,dt \text{ converge}}
$$

### Q20 (III.1.2)
> [!INDICATION]
> Dans le texte extrait, l'exposant ² de $F$ est illisible : il est restauré ici, $F = I^2$ avec $I(x) = \int_0^x e^{-t^2}dt$ (seule lecture cohérente avec III.1.3–III.1.5). $I$ est $\mathcal{C}^{\infty}$, donc $F' = 2e^{-x^2}I$.

> [!INDICATION]
> Pour $G$ : théorème de dérivation sous le signe intégral — l'intégrande et sa dérivée partielle en $x$ sont continues sur $\mathbb{R}_+\times[0,1]$, avec domination sur tout compact.

#### Solution
**Lecture de l'énoncé.** L'exposant de l'intégrale définissant $F$ est illisible dans l'extraction ; les questions III.1.3–III.1.5 (annulation de $F'+G'$, $\lim F = \pi/4$, puis $\sqrt{\pi}/2$) imposent $F = I^2$ avec $I(x) = \int_0^x e^{-t^2}\,dt$. C'est cette définition que l'on retient :

$$
F(x) = \Big(\int_0^x e^{-t^2}\,dt\Big)^2
$$

$$
G(x) = \int_0^1 \frac{e^{-x^2(1+t^2)}}{1+t^2}\,dt
$$

$I$ est $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ (théorème fondamental de l'analyse), donc $F \in \mathcal{C}^1(\mathbb{R}_+)$ et :

$$
F'(x) = 2\,e^{-x^2}\int_0^x e^{-t^2}\,dt
$$

L'intégrande $g(x,t) = \frac{e^{-x^2(1+t^2)}}{1+t^2}$ et sa dérivée partielle $\frac{\partial g}{\partial x} = -2x\,e^{-x^2(1+t^2)}$ sont continues sur $\mathbb{R}_+ \times [0,1]$ ; par dérivation sous le signe intégral (convergence dominée sur tout compact), $G \in \mathcal{C}^1(\mathbb{R}_+)$ et :

$$
G'(x) = -2x\int_0^1 e^{-x^2(1+t^2)}\,dt
$$

### Q21 (III.1.3)
> [!INDICATION]
> Dans l'intégrale de $G'$, poser le changement de variable $u = xt$ pour faire apparaître $I(x) = \int_0^x e^{-u^2}du$.

> [!INDICATION]
> En déduire $G' = -F'$ sur $]0,+\infty[$ (et en 0 par continuité), donc $F+G$ constante ; calculer la constante en 0 avec $\int_0^1 \frac{dt}{1+t^2} = \arctan 1$.

#### Solution
Pour $x > 0$, le changement de variable $u = xt$ dans l'intégrale de $G'$ donne :

$$
\int_0^1 e^{-x^2 t^2}\,dt = \frac{1}{x}\int_0^x e^{-u^2}\,du
$$

$$
G'(x) = -2x\,e^{-x^2}\int_0^1 e^{-x^2 t^2}\,dt
$$

$$
G'(x) = -2\,e^{-x^2}\int_0^x e^{-u^2}\,du
$$

Or $F'(x) = 2\,e^{-x^2}\int_0^x e^{-u^2}\,du$ (Q20), donc $F'(x) + G'(x) = 0$ sur $]0,+\infty[$ ; en $x = 0$, $F'(0) = G'(0) = 0$. Ainsi $F+G$ est constante sur $\mathbb{R}_+$ :

$$
F(x) + G(x) = F(0) + G(0)
$$

$$
F(0) + G(0) = \int_0^1 \frac{dt}{1+t^2}
$$

$$
\int_0^1 \frac{dt}{1+t^2} = \arctan(1)
$$

$$
\arctan(1) = \frac{\pi}{4}
$$

$$
\boxed{F(x) + G(x) = \frac{\pi}{4} \quad \forall x \in \mathbb{R}_+}
$$

> [!METHODE]
> Astuce classique de l'intégrale de Gauss sans polaires : faire apparaître la dérivée de $I^2$ dans $G'$ par le changement $u = xt$, de sorte que $I^2 + G$ soit constante.

### Q22 (III.1.4)
> [!INDICATION]
> Majorer $G(x)$ en remplaçant $e^{-x^2(1+t^2)}$ par $e^{-x^2}$ dans l'intégrale ; reconnaître $\pi/4$.

> [!INDICATION]
> Passer à la limite $x \to +\infty$ dans la constante $F+G = \pi/4$ de Q21.

#### Solution
Pour tout $x \geq 0$ :

$$
G(x) \leq e^{-x^2}\int_0^1 \frac{dt}{1+t^2}
$$

$$
\int_0^1 \frac{dt}{1+t^2} = \frac{\pi}{4}
$$

$$
G(x) \leq \frac{\pi}{4}\,e^{-x^2}
$$

$$
\boxed{\lim_{x\to+\infty} G(x) = 0}
$$

Comme $F + G = \pi/4$ (Q21) :

$$
\boxed{\lim_{x\to+\infty} F(x) = \frac{\pi}{4}}
$$

### Q23 (III.1.5)
> [!INDICATION]
> $I(x) = \int_0^x e^{-t^2}dt$ est croissante et positive ; $F = I^2 \to \pi/4$ (Q22) donne la limite de $I$ par continuité de la racine carrée.

#### Solution
$I(x) = \int_0^x e^{-t^2}\,dt$ est croissante et positive sur $\mathbb{R}_+$, et $F(x) = I(x)^2 \to \pi/4$ (Q22). Donc $I(x)$ admet une limite $L \geq 0$ avec $L^2 = \pi/4$, d'où $L = \sqrt{\pi}/2$ :

$$
\boxed{\int_0^{+\infty} e^{-t^2}\,dt = \frac{\sqrt{\pi}}{2}}
$$

### Q24 (III.2.1)
> [!INDICATION]
> Convergence : majorer $|\frac{e^{-x}}{\sqrt{x}}\cos(tx)|$ par $\frac{e^{-x}}{\sqrt{x}}$, intégrable en 0 ($\sim x^{-1/2}$) et en $+\infty$ ($\leq e^{-x}$).

> [!INDICATION]
> Classe $\mathcal{C}^1$ : les dérivées formelles sont majorées par $\sqrt{x}e^{-x}$, intégrable sur $\mathbb{R}_+$ ; conclure par convergence dominée.

#### Solution
**Convergence.** $|e^{-x}\cos(tx)/\sqrt{x}| \leq e^{-x}/\sqrt{x}$. Au voisinage de 0, $e^{-x}/\sqrt{x} \sim 1/\sqrt{x}$ est intégrable ; à l'infini, $e^{-x}/\sqrt{x} \leq e^{-x}$. Donc $\int_0^{+\infty} e^{-x}/\sqrt{x}\,dx$ converge, et $u(t)$, $v(t)$ sont bien définies sur $\mathbb{R}$.

**Classe $\mathcal{C}^1$.** Les dérivées formelles des intégrandes sont majorées en module par $\sqrt{x}\,e^{-x}$, intégrable sur $\mathbb{R}_+$ car $\int_0^{+\infty}\sqrt{x}\,e^{-x}\,dx = \Gamma(3/2) < +\infty$. Par convergence dominée, $u, v \in \mathcal{C}^1(\mathbb{R})$ avec :

$$u'(t) = -\int_0^{+\infty} \sqrt{x}\,e^{-x}\sin(tx)\,dx$$

$$
v'(t) = \int_0^{+\infty} \sqrt{x}\,e^{-x}\cos(tx)\,dx
$$

### Q25 (III.2.2)
> [!INDICATION]
> Former $v'(t) - iu'(t) = \int_0^{+\infty} \sqrt{x}\,e^{-x}e^{itx}\,dx = \int_0^{+\infty} x^{1/2}e^{-\alpha x}dx$ avec $\alpha = 1-it$.

> [!INDICATION]
> Intégration par parties pour faire baisser la puissance de $x$ : $\int_0^{+\infty} x^{1/2}e^{-\alpha x}dx = \frac{1}{2\alpha}\int_0^{+\infty} x^{-1/2}e^{-\alpha x}dx = \frac{w(t)}{2(1-it)}$ (termes de bord nuls).

> [!INDICATION]
> Développer $2(1-it)(v'-iu') = u+iv$, identifier parties réelle et imaginaire, résoudre le système linéaire en $u', v'$.

#### Solution
Posons $w = u + iv = \int_0^{+\infty} x^{-1/2} e^{-(1-it)x}\,dx$ et $\alpha = 1-it$ ($\operatorname{Re}\alpha = 1 > 0$). Alors :

$$
v'(t) - i\,u'(t) = \int_0^{+\infty} x^{1/2} e^{-\alpha x}\,dx
$$

Par intégration par parties (les termes de bord sont nuls en 0 et en $+\infty$ car $x^{1/2}e^{-x} \to 0$) :

$$
\int_0^{+\infty} x^{1/2} e^{-\alpha x}\,dx = \frac{1}{2\alpha}\int_0^{+\infty} x^{-1/2} e^{-\alpha x}\,dx
$$

$$
v'(t) - i\,u'(t) = \frac{w(t)}{2(1-it)}
$$

Donc $2(1-it)(v' - iu') = u + iv$. En développant le membre de gauche :

$$
2(v' - t u') - 2i\,(u' + t v') = u + iv
$$

d'où le système $v' - t u' = u/2$ et $u' + t v' = -v/2$, que l'on résout en $u', v'$ :

$$u'(t) = -\frac{t\,u(t) + v(t)}{2(1+t^2)}$$

$$
v'(t) = \frac{u(t) - t\,v(t)}{2(1+t^2)}
$$

Ainsi $X = \binom{u}{v}$ est solution de $(E_1)$ avec :

$$
\boxed{A(t) = \frac{1}{2(1+t^2)}\begin{pmatrix} -t & -1 \\ 1 & -t \end{pmatrix}}
$$

> [!METHODE]
> Pour trouver l'équation différentielle satisfaite par une intégrale à paramètre, dériver sous le signe intégral puis faire une IPP pour ramener l'intégrale dérivée à l'intégrale de départ (ici de $x^{1/2}$ à $x^{-1/2}$).

### Q26 (III.2.3)
> [!INDICATION]
> Écrire $A(t) = \frac{1}{2(1+t^2)}B(t)$ où $B(t)$ est la matrice $2\times2$ de coefficients $-t, -1, 1, -t$ ; calculer son polynôme caractéristique.

> [!INDICATION]
> Pour chaque valeur propre, calculer le noyau de $B - \lambda I_2$ (une seule équation indépendante).

#### Solution
$$
A(t) = \frac{1}{2(1+t^2)}\,B(t), \qquad B(t) = \begin{pmatrix} -t & -1 \\ 1 & -t \end{pmatrix}
$$

Le polynôme caractéristique de $B(t)$ est $(X+t)^2 + 1$, de racines $-t \pm i$, donc :

$$
\boxed{\operatorname{Sp} A(t) = \left\{ \frac{-t+i}{2(1+t^2)},\ \frac{-t-i}{2(1+t^2)} \right\}}
$$

Pour $\lambda_1 = \frac{-t+i}{2(1+t^2)}$ :

$$
B(t) - (-t+i)I_2 = \begin{pmatrix} -i & -1 \\ 1 & -i \end{pmatrix}
$$

de noyau $\operatorname{vect}\binom{1}{-i}$ (équation $-ix - y = 0$). De même :

$$
E_{\frac{-t+i}{2(1+t^2)}} = \operatorname{vect}\binom{1}{-i}
$$

$$
E_{\frac{-t-i}{2(1+t^2)}} = \operatorname{vect}\binom{1}{i}
$$

### Q27 (III.2.4)
> [!INDICATION]
> Appliquer Q2 avec $V_1 = \binom{1}{-i}$, $\lambda_1 = \frac{-t+i}{2(1+t^2)}$ et $V_2 = \binom{1}{i}$, $\lambda_2 = \overline{\lambda_1}$ (Q26).

> [!INDICATION]
> Calculer les primitives : $\int \frac{-t}{2(1+t^2)}dt = -\frac14\ln(1+t^2)$ et $\int \frac{i}{2(1+t^2)}dt = \frac{i}{2}\arctan t$. Conclure avec la dimension 2 (Q1).

#### Solution
D'après Q26, $A(t)\binom{1}{-i} = \lambda_1(t)\binom{1}{-i}$ et $A(t)\binom{1}{i} = \lambda_2(t)\binom{1}{i}$, avec $\lambda_1(t) = \frac{-t+i}{2(1+t^2)}$ et $\lambda_2 = \overline{\lambda_1}$. D'après Q2, deux solutions de $(E_1)$ sont $X_1 = e^{\Lambda_1}\binom{1}{-i}$ et $X_2 = e^{\Lambda_2}\binom{1}{i}$, où :

$$
\Lambda_1(t) = \int_0^t \lambda_1(s)\,ds
$$

$$
\Lambda_1(t) = -\frac14\ln(1+t^2) + \frac{i}{2}\arctan t
$$

$$
\Lambda_2(t) = \overline{\Lambda_1(t)}
$$

$$
\Lambda_2(t) = -\frac14\ln(1+t^2) - \frac{i}{2}\arctan t
$$

Les vecteurs $\binom{1}{-i}$ et $\binom{1}{i}$ forment une base de $\mathbb{C}^2$, donc $X_1, X_2$ sont deux solutions indépendantes ; l'espace des solutions de $(E_1)$ étant de dimension 2 (Q1) :

$$
\boxed{\text{Base des solutions sur } \mathbb{C} :\ (1+t^2)^{-1/4} e^{\frac{i}{2}\arctan t}\binom{1}{-i},\ (1+t^2)^{-1/4} e^{-\frac{i}{2}\arctan t}\binom{1}{i}}
$$

**Solution générale** : $X = \alpha X_1 + \beta X_2$ avec $\alpha, \beta \in \mathbb{C}$.

### Q28 (III.2.5)
> [!INDICATION]
> $u(0) = \int_0^{+\infty} \frac{e^{-x}}{\sqrt{x}}dx$ : poser $x = s^2$ pour faire apparaître l'intégrale de Gauss (Q23) ; $v(0) = 0$ est immédiat.

> [!INDICATION]
> Écrire la solution $X = \alpha X_1 + \beta X_2$ de Q27, imposer $X(0) = \binom{u(0)}{v(0)}$, résoudre $\alpha, \beta$, puis prendre la partie réelle (combinaison $e^{i\theta}\binom{1}{-i} + e^{-i\theta}\binom{1}{i}$).

#### Solution
$u(0) = \int_0^{+\infty} \frac{e^{-x}}{\sqrt{x}}\,dx$. Par le changement de variable $x = s^2$ ($dx = 2s\,ds$) :

$$u(0) = 2\int_0^{+\infty} e^{-s^2}\,ds$$

$$u(0) = 2\cdot\frac{\sqrt{\pi}}{2}$$

$$u(0) = \sqrt{\pi}$$

$$
v(0) = \int_0^{+\infty} \frac{e^{-x}}{\sqrt{x}}\sin(0)\,dx = 0
$$

La solution de $(E_1)$ telle que $X(0) = \binom{\sqrt{\pi}}{0}$ s'écrit $X = \alpha X_1 + \beta X_2$ (Q27) ; en $t = 0$ : $\alpha\binom{1}{-i} + \beta\binom{1}{i} = \binom{\sqrt{\pi}}{0}$, ce qui donne $\alpha + \beta = \sqrt{\pi}$ et $\alpha = \beta$, donc $\alpha = \beta = \sqrt{\pi}/2$. Avec $\theta = \frac12\arctan t$ :

$$
e^{i\theta}\binom{1}{-i} + e^{-i\theta}\binom{1}{i} = \binom{2\cos\theta}{2\sin\theta}
$$

$$
\boxed{u(t) = \sqrt{\pi}\,(1+t^2)^{-1/4}\cos\!\Big(\frac{\arctan t}{2}\Big)}
$$

$$
\boxed{v(t) = \sqrt{\pi}\,(1+t^2)^{-1/4}\sin\!\Big(\frac{\arctan t}{2}\Big)}
$$

> [!PIEGE]
> Ne pas oublier la condition initiale $v(0) = 0$ : c'est elle qui force $\alpha = \beta$ (et donc des fonctions réelles pures en cosinus/sinus). Inversement, $u(0) = \sqrt{\pi}$ vient de Q23 via le changement $x = s^2$.

#### Compléments de cours — Partie III (intégrale de Gauss, intégrales à paramètre)

**Intégrale de Gauss sans coordonnées polaires.** Avec $I(x) = \int_0^x e^{-t^2}dt$, $F = I^2$ et $G(x) = \int_0^1 \frac{e^{-x^2(1+t^2)}}{1+t^2}dt$ : on a $G'(x) = -2xe^{-x^2}\int_0^1 e^{-x^2t^2}dt$, et le changement $u = xt$ donne $G' = -2e^{-x^2}I = -F'$ (Q21). Donc $F+G = F(0)+G(0) = \arctan 1 = \pi/4$. Comme $0 \leq G(x) \leq \frac{\pi}{4}e^{-x^2} \to 0$ (Q22), on obtient $I(x)^2 \to \pi/4$, d'où $I(x) \to \sqrt{\pi}/2$ (Q23) : $\int_0^{+\infty} e^{-t^2}dt = \sqrt{\pi}/2$.

**Intégrales à paramètre et convergence dominée.** Pour $u(t) = \int_0^{+\infty} \frac{e^{-x}}{\sqrt{x}}\cos(tx)dx$ : convergence absolue par domination $e^{-x}/\sqrt{x}$ (intégrable en 0 et en $+\infty$) ; classe $\mathcal{C}^1$ car la dérivée formelle est dominée par $\sqrt{x}e^{-x}$ (intégrable, $\Gamma(3/2)$) — Q24. L'IPP de Q25 ramène $\int x^{1/2}e^{-\alpha x}$ à $\int x^{-1/2}e^{-\alpha x}$ (termes de bord nuls), ce qui fournit l'équation différentielle vérifiée par $w = u+iv$.

**Lien avec la Partie I.** Le système $X' = A(t)X$ de Q25 a pour vecteurs propres communs $\binom{1}{\mp i}$ (Q26), de valeurs propres $\frac{-t\pm i}{2(1+t^2)}$ ; Q2 donne alors une base de solutions (Q27), et la condition initiale $X(0) = (\sqrt{\pi}, 0)$ (Q28, via Q23) sélectionne la solution réelle $u, v$. On peut aussi reconnaître $w(t) = \sqrt{\pi}(1-it)^{-1/2}$, cohérent avec $w' = \lambda_1 w$.

## Bilan

**Méthodes à retenir** :

- **Systèmes linéaires (Partie I)** : Cauchy-Lipschitz linéaire → espace des solutions de dimension $n$, test d'indépendance par le Wronskian en un point (Q1) ; vecteur propre commun $A(t)V = \lambda(t)V$ → solutions $c\,e^{\int\lambda}V$ (Q2), utilisé en I.3, I.4 et III.2.4. En dimension 2, chercher les vecteurs propres explicites (trace, déterminant).
- **Exponentielle matricielle (Partie II)** : norme subordonnée sous-multiplicative (Q8–Q9) ; $X \in \mathcal{C}^{\infty}$, $X^{(k)} = A^kX$ (Q10) ; Taylor avec reste intégral (Q11) + majoration $N(A)^{p+1}|t|^{p+1}/(p+1)! \to 0$ → $X(t) = e^{tA}X_0 = \sum_k \frac{t^k}{k!}A^kX_0$, rayon $+\infty$ (Q12). Puissances de $A$ par division euclidienne de $X^k$ par $P_A$ dans une base adaptée aux racines + Cayley-Hamilton (Q13–Q16), puis sommation des séries (Q17–Q18).
- **Analyse (Partie III)** : intégrale de Gauss sans polaires par la constante $I^2 + G = \pi/4$ (Q19–Q23) ; convergence dominée pour la régularité $\mathcal{C}^1$ de $u, v$ (Q24) ; IPP sous le signe intégral pour obtenir l'ED de $w = u+iv$ (Q25) ; spectre de $A(t)$ (Q26) ; base de solutions via Q2 (Q27) ; condition initiale $u(0) = \sqrt{\pi}$ par $x = s^2$ et Q23 (Q28).

**Pré-requis à revoir** : théorème de Cauchy-Lipschitz linéaire et dimension de l'espace des solutions ; réduction en dimension 2 (trace, déterminant, vecteurs propres) ; norme subordonnée et sous-multiplicativité ; formule de Taylor avec reste intégral ; séries entières (d'Alembert, rayon, $e^t$) ; théorème de Cayley-Hamilton et division euclidienne dans $\mathbb{C}[X]$ ; intégrales à paramètre, convergence dominée, dérivation sous le signe intégral, IPP sur un intervalle non borné ; intégrale de Gauss.

**Questions classiques transposables** : Q2 (vecteur propre commun → équation scalaire, repris en III.2.4) ; Q12 ($e^{tA}$ par série entière, rayon infini) ; Q14–Q16 (puissances d'une matrice par le reste de division par $\chi_A$) ; Q21–Q23 (Gauss par $F+G$ constant) ; Q25 (IPP sous le signe intégral pour trouver une ED) ; Q27–Q28 (résolution d'un système $2\times2$ à coefficients variables par Q2).

**Limites** : l'exposant ² de $F$ (III.1.2), illisible dans l'extraction texte du sujet, a été restauré — seule lecture cohérente avec III.1.3–III.1.5 ; signalé en Q20 et détaillé dans la revue. Aucune figure n'est requise ; aucune autre donnée du sujet n'est illisible.
