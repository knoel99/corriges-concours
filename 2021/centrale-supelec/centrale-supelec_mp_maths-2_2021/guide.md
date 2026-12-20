# Centrale-Supélec MP — Maths 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/319f00525756791dc8fd5f18b2f827d1f0cd42bd#diff-6ed31929480028c0ef39cbc0b6ea7d66ed54ca92a7d4f0086246d93170ada7b3) |

## Présentation du sujet

**Que peut-on dire de la pente d'une fonction dont les fréquences sont limitées ?** Pour une somme de sinus et de cosinus, la fréquence maximale est un entier $n$. Pour une fonction intégrable sur la droite, la contrainte porte sur sa transformée de Fourier, nulle hors de $[-\lambda,\lambda]$. Dans les deux cas, on veut majorer la dérivée à partir de la norme uniforme de la **fonction**, sans connaître ses coefficients.

- **Partie I, Q1 à Q19.** Les polynômes de Tchebychev relient polynômes algébriques et trigonométriques. L'étape centrale est une interpolation en des points du cercle unité : elle exprime $f'(\theta)$ à partir de valeurs décalées de $f$. Le retour au segment $[-1,1]$ demande de traiter ses extrémités.
- **Partie II, Q20 à Q34.** Les premières questions établissent les propriétés de Fourier et de la convolution nécessaires à la preuve. Une fonction plateau, égale à $1$ aux fréquences utiles, permet ensuite de reproduire $f$ par convolution et de dériver le noyau plutôt que $f$.

**Organisation des 4 heures.** Les parties sont indépendantes. Une répartition possible est de consacrer 2 heures à la partie I, 1 h 45 à la partie II et 15 minutes à la relecture. Les Q1 à Q4 et Q20 à Q24 reposent sur des outils classiques. Si le calcul de Q13 bloque, on peut repartir de la formule (I.3) fournie. En fin de partie II, mieux vaut réserver du temps à Q33 et Q34 : tout y repose sur le choix de la bonne formule d'inversion et sur un changement d'échelle.

Dans la suite, $J=[-1,1]$, $\|P\|_J$ désigne le supremum de $|P|$ sur $J$, et $\|\cdot\|_\infty$ désigne la norme uniforme sur $\mathbb R$.

## Partie I — Inégalité polynomiale de Bernstein et applications

L'outil de passage d'un cadre à l'autre est la substitution $x=\cos\theta$. Elle conserve la norme uniforme, mais la dérivation fait apparaître un facteur $\sin\theta$ : c'est l'origine du poids $\sqrt{1-x^2}$.

### I.A – Polynômes de Tchebychev

### Q1
> [!INDICATION]
> Comparer les degrés des deux termes dans la récurrence. Quel argument de dimension permet ensuite de ne démontrer que la liberté ?

#### Solution

Les degrés de $T_0=1$ et de $T_1=X$ sont $0$ et $1$. Supposons que $T_n$ et $T_{n+1}$ aient pour degrés $n$ et $n+1$. Le premier terme de $2XT_{n+1}-T_n$ a degré $n+2$, le second degré $n$. La différence conserve donc le terme de plus haut degré. Par récurrence,
$$\boxed{\deg T_n=n.}$$

Dans une relation linéaire non triviale entre $T_0,\ldots,T_n$, soit $j$ le plus grand indice de coefficient non nul. Le terme de degré $j$ de la combinaison ne peut provenir que de $T_j$, donc ne peut s'annuler. Cela prouve la liberté. Comme $\dim\mathbb C_n[X]=n+1$, **la famille est une base**.

### Q2
> [!INDICATION]
> Fixer $\theta$. Chercher une relation entre les cosinus de trois multiples consécutifs de $\theta$.

#### Solution

En additionnant les formules pour $\cos((n+1)\theta+\theta)$ et $\cos((n+1)\theta-\theta)$, on obtient
$$\cos((n+2)\theta)+\cos(n\theta)=2\cos((n+1)\theta)\cos\theta.$$
C'est la relation de récurrence satisfaite par $T_n(\cos\theta)$ après évaluation de la récurrence polynomiale en $\cos\theta$. À l'indice $0$, les deux suites valent $1$ ; à l'indice $1$, elles valent $\cos\theta$. Elles coïncident donc à tout rang :
$$\boxed{T_n(\cos\theta)=\cos(n\theta).}$$

### Q3
> [!INDICATION]
> Dans quelle base l'évaluation en $\cos\theta$ se calcule-t-elle terme à terme sans avoir à linéariser des puissances de cosinus ?

#### Solution

Décomposons $P$ dans la base de Q1 : il existe $a_0,\ldots,a_n\in\mathbb C$ tels que $P=\sum_{k=0}^n a_kT_k$. Q2 transforme chaque terme de cette somme :
$$P(\cos\theta)=a_0+\sum_{k=1}^n a_k\cos(k\theta).$$
C'est exactement la forme définissant $\mathcal S_n$, avec tous les coefficients des sinus nuls. **La fonction appartient donc à $\mathcal S_n$** pour $n\geq 1$. Si $n=0$, il s'agit simplement d'une constante ; c'est le sens de la conclusion en prolongeant la notation par l'espace $\mathcal S_0$ des constantes.

### Q4
> [!INDICATION]
> Utiliser l'image du cosinus, puis chercher un point où la majoration obtenue est atteinte.

#### Solution

Tout $x\in J$ s'écrit $\cos\theta$ avec $\theta\in[0,\pi]$. Q2 donne alors $|T_n(x)|=|\cos(n\theta)|\leq 1$. Cette majoration seule ne suffit pas pour calculer la norme. En prenant $\theta=0$, on trouve $T_n(1)=1$, même pour $n=0$. Ainsi
$$\boxed{\|T_n\|_J=1.}$$

### Q5
> [!INDICATION]
> Pour l'inégalité sur les sinus, passer d'un indice au suivant à l'aide d'une formule d'addition.

> [!INDICATION]
> Dériver l'identité de Q2 pour $0<\theta<\pi$. Pour établir que la borne est exacte, examiner la limite à une extrémité.

#### Solution

L'inégalité $|\sin(n\theta)|\leq n|\sin\theta|$ est vraie pour $n=0$. Pour l'hérédité, la formule d'addition et la majoration des cosinus par $1$ en module donnent
$$\begin{aligned}
|\sin((n+1)\theta)|
&\leq |\sin(n\theta)|\,|\cos\theta|+|\cos(n\theta)|\,|\sin\theta|\\
&\leq (n+1)|\sin\theta|.
\end{aligned}$$
La propriété est donc vraie pour tout $n$.

Pour $n\geq 1$, dérivons Q2 par rapport à $\theta$. Les deux signes moins se simplifient :
$$\sin\theta\,T_n'(\cos\theta)=n\sin(n\theta).$$
Sur $]0,\pi[$, la division par $\sin\theta$ est licite. L'inégalité précédente donne $|T_n'(\cos\theta)|\leq n^2$. Par continuité du polynôme dérivé, cette borne s'étend aux extrémités de $J$. De plus, lorsque $\theta\to 0^+$, le quotient $\sin(n\theta)/\sin\theta$ tend vers $n$ ; l'identité donne donc $T_n'(1)=n^2$. Enfin $T_0'=0$. Dans tous les cas,
$$\boxed{\|T_n'\|_J=n^2.}$$

> [!PIEGE]
> Substituer directement $\theta=0$ dans l'identité dérivée donne seulement $0=0$. C'est le passage à la limite dans le quotient qui détermine la dérivée en $1$.

### I.B – Inégalité de Bernstein

On fixe $n\geq 1$. Le rôle de l'interpolation est de remplacer une dérivée par une somme de valeurs. Pour estimer ensuite cette somme, il faudra connaître non seulement ses coefficients, mais la somme de leurs **modules**.

### Q6
> [!INDICATION]
> Construire pour chaque racine un polynôme valant $1$ en cette racine et $0$ en toutes les autres.

> [!INDICATION]
> Factoriser $A$ par $X-\alpha_k$, puis dériver cette factorisation pour obtenir le facteur de normalisation.

#### Solution

Écrivons $A=(X-\alpha_k)D_k$. La dérivation en $\alpha_k$ donne $D_k(\alpha_k)=A'(\alpha_k)$, non nul car $\alpha_k$ est simple. Pour $j\neq k$, on a $D_k(\alpha_j)=0$, puisque $A(\alpha_j)=0$ mais $\alpha_j-\alpha_k\neq 0$. Ainsi le polynôme
$$L_k(X)=\frac{A(X)}{(X-\alpha_k)A'(\alpha_k)}$$
a degré $2n-1$ et prend la valeur $\delta_{jk}$ en $\alpha_j$.

Posons $D=B-\sum_{k=1}^{2n}B(\alpha_k)L_k$. Ses valeurs aux $2n$ points $\alpha_j$ sont nulles. Son degré est au plus $2n-1$ car il en est ainsi de chacun des termes. Le nombre de racines impose $D=0$, ce qui donne (I.1) :
$$\boxed{B(X)=\sum_{k=1}^{2n}B(\alpha_k)\frac{A(X)}{(X-\alpha_k)A'(\alpha_k)}.}$$

> [!METHODE]
> Pour vérifier une interpolation, deux contrôles suffisent : les valeurs aux nœuds et la borne sur le degré. Sans cette dernière, on pourrait ajouter un multiple de $A$ sans modifier les valeurs.

### Q7
> [!INDICATION]
> Traduire la divisibilité par un polynôme de degré $1$ en une condition d'évaluation.

#### Solution

Évaluons le polynôme $P_\lambda$ en $1$. Ses deux termes prennent la même valeur $P(\lambda)$, donc $P_\lambda(1)=0$. Par le théorème de factorisation, **$X-1$ divise $P_\lambda$**. Cela vaut aussi pour $\lambda=0$, auquel cas $P_\lambda$ est le polynôme nul. Le quotient $Q_\lambda$ est de degré au plus $2n-1$ : il satisfait donc la condition de degré de Q6.

### Q8
> [!INDICATION]
> Pour éviter un quotient indéterminé en $1$, travailler avec l'identité de division, sans dénominateur.

#### Solution

On part de $P(\lambda X)-P(\lambda)=(X-1)Q_\lambda(X)$. Sa dérivation par rapport à $X$ donne
$$\lambda P'(\lambda X)=Q_\lambda(X)+(X-1)Q_\lambda'(X).$$
L'évaluation en $X=1$ élimine le terme contenant $Q_\lambda'$, d'où
$$\boxed{Q_\lambda(1)=\lambda P'(\lambda).}$$
On a ainsi ramené la dérivée cherchée à la valeur d'un polynôme auquel l'interpolation s'applique.

### Q9
> [!INDICATION]
> Élever chaque $\omega_k$ à la puissance $2n$. Puis comparer deux arguments modulo $2\pi$.

#### Solution

Par définition, $2n\varphi_k=\pi+2k\pi$, donc $\omega_k^{2n}=-1$. Tous les $\omega_k$ sont racines de $R$. Si deux de ces racines coïncident, la différence de leurs arguments, $(j-k)\pi/n$, est un multiple de $2\pi$. Ainsi $j-k$ est multiple de $2n$. Comme $|j-k|<2n$, les indices sont égaux.

Il y a donc $2n$ racines distinctes pour un polynôme unitaire de degré $2n$. Cela donne, sans facteur multiplicatif supplémentaire,
$$\boxed{X^{2n}+1=\prod_{k=1}^{2n}(X-\omega_k).}$$

### Q10
> [!INDICATION]
> Dans (I.1), identifier le polynôme à interpoler et celui dont les racines sont les nœuds. Simplifier la dérivée de ce dernier en chaque nœud.

> [!INDICATION]
> Évaluer seulement ensuite en $X=1$. Garder les deux facteurs $\omega_k-1$ et $1-\omega_k$ distincts jusqu'au calcul du signe.

#### Solution

Les nœuds sont les racines de $A=R$. Le polynôme à interpoler est $B=Q_\lambda$. Le poids de Lagrange fait intervenir
$$\begin{aligned}
R'(\omega_k)&=2n\omega_k^{2n-1}\\
&=-\frac{2n}{\omega_k}.
\end{aligned}$$
Ici on a utilisé $\omega_k^{2n}=-1$. Comme $R(1)=2$, aucun $\omega_k$ ne vaut $1$ ; on peut donc calculer $Q_\lambda(\omega_k)$ par le quotient de l'énoncé. La substitution dans (I.1) donne
$$\boxed{Q_\lambda(X)=-\frac{1}{2n}\sum_{k=1}^{2n}\frac{P(\lambda\omega_k)-P(\lambda)}{\omega_k-1}\frac{X^{2n}+1}{X-\omega_k}\,\omega_k.}$$

En $X=1$, le produit des deux dénominateurs vaut $-(1-\omega_k)^2$, ce qui compense le signe moins initial. Le numérateur $R(1)$ fournit le facteur $2$. Notons
$$c_k=\frac{2\omega_k}{(1-\omega_k)^2}.$$
Avec Q8, l'identité obtenue est $\lambda P'(\lambda)=(2n)^{-1}\sum_{k=1}^{2n}c_k(P(\lambda\omega_k)-P(\lambda))$. En séparant les deux contributions, on trouve (I.2) :
$$\boxed{\lambda P'(\lambda)=\frac{1}{2n}\sum_{k=1}^{2n}c_kP(\lambda\omega_k)-\frac{P(\lambda)}{2n}\sum_{k=1}^{2n}c_k.}$$

### Q11
> [!INDICATION]
> La somme à déterminer ne dépend pas de $P$. Choisir un monôme dont les valeurs sont les mêmes à tous les nœuds.

#### Solution

Notons $m$ la moyenne des $c_k$. Dans (I.2), prenons $P=X^{2n}$ et $\lambda=1$. Le membre de gauche vaut $2n$. Dans la première somme, toutes les valeurs $P(\omega_k)$ valent $-1$, donc sa contribution est $-m$. Comme $P(1)=1$, le second terme apporte encore $-m$. Il s'ensuit que
$$m=-n.$$
Revenons au polynôme $P$ et au complexe $\lambda$ quelconques. Le dernier terme de (I.2) est $-mP(\lambda)$, donc
$$\boxed{\lambda P'(\lambda)=\frac{1}{2n}\sum_{k=1}^{2n}P(\lambda\omega_k)\frac{2\omega_k}{(1-\omega_k)^2}+nP(\lambda).}$$

> [!METHODE]
> Pour calculer la somme des poids d'une formule exacte, tester la formule sur une fonction dont on connaît déjà le résultat. Ici, le monôme de degré $2n$ distingue la valeur en $1$ des valeurs aux nœuds ; un polynôme constant ne donnerait que $0=0$.

### Q12
> [!INDICATION]
> Écrire les sinus et cosinus sous forme exponentielle. Que faut-il multiplier pour faire disparaître toutes les puissances négatives de $e^{i\theta}$ ?

#### Solution

Pour $k\geq 1$, les formules d'Euler donnent
$$a_k\cos(k\theta)+b_k\sin(k\theta)
=\frac{a_k-ib_k}{2}e^{ik\theta}+\frac{a_k+ib_k}{2}e^{-ik\theta}.$$
Il existe donc des coefficients $d_{-n},\ldots,d_n$ tels que $f(\theta)=\sum_{j=-n}^n d_je^{ij\theta}$. Après multiplication par $e^{in\theta}$, les exposants sont de la forme $i(j+n)\theta$, avec $0\leq j+n\leq 2n$. On peut prendre
$$U(X)=\sum_{j=-n}^n d_jX^{j+n}.$$
Ce polynôme est dans $\mathbb C_{2n}[X]$ et vérifie
$$\boxed{f(\theta)=e^{-in\theta}U(e^{i\theta}).}$$

> [!PIEGE]
> Les coefficients de $f$ sont complexes. Il n'y a pas lieu d'imposer que $d_{-k}$ soit le conjugué de $d_k$.

### Q13
> [!INDICATION]
> Utiliser l'angle moitié pour faire apparaître le signe du poids $c_k$.

> [!INDICATION]
> Dériver les deux facteurs de Q12 avant d'appliquer Q11. Pour reconnaître une valeur de $f$ dans la somme, comparer $\lambda\omega_k$ à $e^{i(\theta+\varphi_k)}$.

#### Solution

La factorisation à l'angle moitié donne
$$1-e^{i\varphi_k}=-2i e^{i\varphi_k/2}\sin(\varphi_k/2).$$
En élevant au carré, le facteur exponentiel devient précisément $\omega_k$, qui se simplifie avec celui du numérateur de $c_k$. Il reste
$$\boxed{c_k=-\frac{1}{2\sin^2(\varphi_k/2)}.}$$

Posons $\lambda=e^{i\theta}$. D'après la règle du produit dans Q12,
$$f'(\theta)=i e^{-in\theta}\bigl(\lambda U'(\lambda)-nU(\lambda)\bigr).$$
La parenthèse est exactement la différence que Q11 exprime par une somme. D'autre part, Q12 évaluée en $\theta+\varphi_k$ donne
$$e^{-in\theta}U(\lambda\omega_k)=e^{in\varphi_k}f(\theta+\varphi_k).$$
Ainsi,
$$f'(\theta)=\frac{1}{2n}\sum_{k=1}^{2n} i e^{in\varphi_k}c_k f(\theta+\varphi_k).$$
Il reste à déterminer la phase : $n\varphi_k=\pi/2+k\pi$, donc $e^{in\varphi_k}=i(-1)^k$. Le produit des deux facteurs $i$ compense le signe moins de $c_k$. On obtient bien (I.3) :
$$\boxed{f'(\theta)=\frac{1}{2n}\sum_{k=1}^{2n} f(\theta+\varphi_k)\frac{(-1)^k}{2\sin^2(\varphi_k/2)}.}$$

> [!METHODE]
> On peut contrôler le signe sur le cas $n=1$. La formule y donne la demi-différence des valeurs en $\theta+\pi/2$ et $\theta-\pi/2$, dans cet ordre. Pour $f=\sin$ et $\theta=0$, cette demi-différence vaut bien $1$.

### Q14
> [!INDICATION]
> Après l'inégalité triangulaire, comparer la somme des valeurs absolues des poids à la somme déjà calculée en Q11.

#### Solution

Dans (I.3), chaque valeur de $f$ a un module au plus égal à $\|f\|_\infty$. Le coefficient qui la multiplie a pour module $|c_k|/(2n)$. Or Q13 montre que tous les $c_k$ sont négatifs ; on peut donc utiliser la moyenne calculée en Q11 :
$$\begin{aligned}
\frac{1}{2n}\sum_{k=1}^{2n}|c_k|
&=-\frac{1}{2n}\sum_{k=1}^{2n}c_k\\
&=n.
\end{aligned}$$
L'inégalité triangulaire donne alors
$$\boxed{|f'(\theta)|\leq n\|f\|_\infty.}$$
Le facteur $n$ est exact : la fonction $\theta\mapsto\sin(n\theta)$ a pour norme $1$ et sa dérivée en $0$ vaut $n$.

### I.C – Quelques conséquences de l'inégalité (I.4)

### Q15
> [!INDICATION]
> Appliquer l'inégalité trigonométrique à la composée de Q3. Choisir un intervalle d'angles où le sinus a un signe connu.

#### Solution

Posons $f(\theta)=P(\cos\theta)$. Par Q3, c'est un élément de $\mathcal S_n$. Comme le cosinus a pour image $J$, la norme de $f$ sur $\mathbb R$ est exactement la norme de $P$ sur $J$. D'autre part,
$$f'(\theta)=-\sin\theta\,P'(\cos\theta).$$
Appliquons Q14 et choisissons, pour un $x\in J$ donné, $\theta=\arccos x$. Cet angle appartient à $[0,\pi]$, donc son sinus est la racine positive ou nulle de $1-x^2$. Il vient
$$\boxed{|P'(x)|\sqrt{1-x^2}\leq n\|P\|_J.}$$

> [!PIEGE]
> On n'a pas encore de borne uniforme sur $P'$ seul. Le poids tend vers zéro aux extrémités et y rend l'inégalité triviale.

### Q16
> [!INDICATION]
> Pour la fonction proposée, vérifier d'abord la fréquence maximale du produit. Puis chercher en quel angle la dérivation fait apparaître $Q(1)$.

#### Solution

Par Q1 et Q2, $Q(\cos\theta)$ est combinaison de $\cos(k\theta)$ pour $0\leq k\leq n-1$. Or
$$\sin\theta\cos(k\theta)=\tfrac12\bigl(\sin((k+1)\theta)-\sin((k-1)\theta)\bigr).$$
Le produit proposé $f(\theta)=Q(\cos\theta)\sin\theta$ est donc dans $\mathcal S_n$, y compris lorsque $n=1$ et $Q$ est constant.

En dérivant,
$$f'(\theta)=Q(\cos\theta)\cos\theta-Q'(\cos\theta)\sin^2\theta.$$
En $\theta=0$, le terme contenant $Q'$ disparaît et il reste $f'(0)=Q(1)$. Enfin, $|\sin\theta|=\sqrt{1-\cos^2\theta}$ et $\cos\theta$ parcourt $J$. La norme de $f$ est ainsi le supremum de $|Q(x)|\sqrt{1-x^2}$ sur $J$. L'application de Q14 en $0$ donne
$$\boxed{|Q(1)|\leq n\sup_{x\in J}|Q(x)|\sqrt{1-x^2}.}$$

### Q17
> [!INDICATION]
> Chercher à faire de $R(t)$ une évaluation en $1$, de manière à réutiliser Q16.

> [!INDICATION]
> Comparer $|tx|$ et $|x|$ avant de comparer les poids. Il n'est pas nécessaire que $tx$ parcoure tout le segment.

#### Solution

Fixons $t\in J$ et posons $S_t(X)=R(tX)$. Ce polynôme est encore de degré au plus $n-1$, mais sa valeur en $1$ est la valeur de $R$ au point choisi. Par Q16,
$$|R(t)|\leq n\sup_{x\in J}|R(tx)|\sqrt{1-x^2}.$$
Pour chaque $x\in J$, le point $y=tx$ appartient à $J$ et vérifie $y^2\leq x^2$. Le poids au point $y$ est donc **plus grand** que le poids au point $x$. Par suite,
$$|R(tx)|\sqrt{1-x^2}\leq |R(y)|\sqrt{1-y^2}.$$
Le membre de droite est majoré par le supremum sur tout $J$, indépendamment de $x$ et de $t$. On en déduit
$$\boxed{|R(t)|\leq n\sup_{y\in J}|R(y)|\sqrt{1-y^2}.}$$

> [!PIEGE]
> Si $|t|<1$, remplacer le supremum sur les points $tx$ par celui sur $J$ est une **majoration**, pas un changement de variable bijectif sur $J$. Le raisonnement par inclusion fonctionne même pour $t=0$.

### Q18
> [!INDICATION]
> Q17 enlève un poids au prix d'un facteur. À quel polynôme l'appliquer pour que le supremum pondéré soit précisément celui de Q15 ?

#### Solution

Le choix $R=P'$ est autorisé : la dérivation ramène le degré de $P$ à au plus $n-1$. L'inégalité de Q17 est uniforme en $t$, donc elle subsiste si on prend le supremum en $t$. On obtient d'abord
$$\|P'\|_J\leq n\sup_{x\in J}|P'(x)|\sqrt{1-x^2}.$$
Par Q15, ce dernier supremum est au plus $n\|P\|_J$. On a ainsi l'inégalité de Markov :
$$\boxed{\|P'\|_J\leq n^2\|P\|_J.}$$
Le premier facteur $n$ permet de retirer le poids ; le second provient de la dérivation trigonométrique.

### Q19
> [!INDICATION]
> Revenir à une famille pour laquelle les deux normes, et pas seulement leur majoration, ont été calculées.

#### Solution

Prenons $P=T_n$. Par Q4, $\|T_n\|_J=1$. Par Q5, la norme de $T_n'$ est égale à $n^2$, valeur atteinte en $1$. **Il y a donc égalité**, et tout multiple de $T_n$ fournit encore une égalité par homogénéité. Un seul exemple non nul suffit pour établir que la constante est optimale ; il n'est pas demandé de déterminer tous les cas d'égalité.

## Partie II — Inégalités de Bernstein et transformée de Fourier

Dans cette partie, les espaces $L^1$ et $L^\infty$ sont ceux de l'énoncé : les fonctions sont continues, et la norme uniforme est un supremum sur tous les points de $\mathbb R$. La convention de Fourier met le signe moins dans la transformée directe et le facteur $1/(2\pi)$ dans l'inversion.

### II.A – Transformée de Fourier d'une fonction

### Q20
> [!INDICATION]
> Pour une intégrale à paramètre, distinguer convergence pour un paramètre fixé et continuité par rapport à ce paramètre. Quel majorant fonctionne dans les deux cas ?

#### Solution

À fréquence $\xi$ fixée, $e^{-ix\xi}$ est de module $1$. Ainsi l'intégrale définissant la transformée est absolument convergente, car l'intégrale du module est $\|f\|_1$.

Soit ensuite une suite $\xi_j\to\xi$. Pour chaque $x$, l'intégrande $f(x)e^{-ix\xi_j}$ converge vers $f(x)e^{-ix\xi}$. Tous ces intégrandes ont pour majorant en module la même fonction intégrable $|f|$. Le théorème de convergence dominée donne $\widehat f(\xi_j)\to\widehat f(\xi)$. **La transformée est donc définie et continue partout.**

> [!METHODE]
> Dans le théorème de convergence dominée, le majorant doit être intégrable dans la variable que l'on intègre, ici $x$, et indépendant de l'indice qui tend vers l'infini.

### Q21
> [!INDICATION]
> Pour une application linéaire entre espaces normés, chercher une majoration de la norme de sortie par celle de l'entrée.

#### Solution

L'intégrale définissant $\widehat f(\xi)$ est linéaire en $f$ pour chaque $\xi$, donc la transformation de Fourier est linéaire. Par l'inégalité triangulaire pour les intégrales,
$$|\widehat f(\xi)|\leq\int_{\mathbb R}|f(x)|\,dx.$$
Le membre de droite ne dépend pas de $\xi$. La transformée est ainsi bornée, et elle est continue par Q20 : elle appartient bien à l'espace d'arrivée $L^\infty$. En prenant le supremum en $\xi$,
$$\boxed{\|\widehat f\|_\infty\leq\|f\|_1.}$$
C'est le critère de continuité d'une application linéaire. La constante $1$ est même atteinte : pour $f$ intégrable positive et non nulle, $\widehat f(0)=\|f\|_1$.

### Q22
> [!INDICATION]
> Utiliser la même substitution dans l'intégrale du module et dans l'intégrale de Fourier, en transformant aussi la phase.

#### Solution

La composée $g:x\mapsto f(\lambda x)$ est continue. Comme $\lambda>0$, la substitution $u=\lambda x$ conserve l'ordre des bornes et donne
$$\int_{\mathbb R}|f(\lambda x)|\,dx=\frac{1}{\lambda}\int_{\mathbb R}|f(u)|\,du.$$
Ainsi $g\in L^1$. Pour la transformée, $x\xi$ devient $u(\xi/\lambda)$, d'où
$$\begin{aligned}
\widehat g(\xi)&=\frac{1}{\lambda}\int_{\mathbb R}f(u)e^{-iu(\xi/\lambda)}\,du\\
&=\frac{1}{\lambda}\widehat f(\xi/\lambda).
\end{aligned}$$
**Deux effets sont à conserver :** le facteur de mesure $1/\lambda$ devant l'intégrale et l'argument $\xi/\lambda$ dans la transformée. Le premier fixera la normalisation en Q33 ; le second fixera l'intervalle du plateau.

### II.B – Produit de convolution

### Q23
> [!INDICATION]
> Utiliser le facteur borné pour justifier l'intégrabilité. Ensuite seulement, échanger les rôles des facteurs par une substitution.

#### Solution

Pour tout $x$ fixé, l'intégrande de $f*g$ est continu en $t$ et vérifie
$$|f(t)g(x-t)|\leq |f(t)|\,\|g\|_\infty.$$
Le majorant est intégrable en $t$ : l'existence est établie pour chaque $x$, sans supposer $g$ intégrable. Dans l'intégrale absolument convergente, posons $u=x-t$. Le signe de $dt=-du$ est compensé par l'inversion des bornes. Il vient
$$\begin{aligned}
(f*g)(x)&=\int_{\mathbb R}f(x-u)g(u)\,du\\
&=(g*f)(x).
\end{aligned}$$
Le changement de variable assure aussi l'intégrabilité absolue de la nouvelle expression. **La convolution est commutative dans ce cadre.**

### Q24
> [!INDICATION]
> Le majorant de Q23 dépend-il du point $x$ ? Vérifier aussi que la fonction obtenue est continue pour employer la notation $L^\infty$ de l'énoncé.

#### Solution

En intégrant la majoration de Q23, on a pour chaque $x$
$$|(f*g)(x)|\leq\|g\|_\infty\int_{\mathbb R}|f(t)|\,dt.$$
La borne ne dépend pas de $x$. En outre, si $x_j\to x$, alors $g(x_j-t)\to g(x-t)$ pour chaque $t$ par continuité. La domination de Q23 est valable pour tous les $x_j$, si bien que la convergence dominée donne $(f*g)(x_j)\to(f*g)(x)$. Ainsi $f*g\in L^\infty$ et
$$\boxed{\|f*g\|_\infty\leq\|f\|_1\|g\|_\infty.}$$

### Q25
> [!INDICATION]
> Garder l'écriture où $x$ apparaît dans le facteur régulier. À chaque ordre, préciser le majorant intégrable nécessaire pour dériver sous le signe intégral.

#### Solution

Pour $0\leq j\leq k$, considérons
$$F_j(x)=\int_{\mathbb R}f(t)g^{(j)}(x-t)\,dt.$$
Le module de l'intégrande est dominé par $|f(t)|\,\|g^{(j)}\|_\infty$. Chaque $F_j$ existe et est continue, par le même raisonnement qu'en Q24.

Si $j<k$, la dérivée en $x$ de l'intégrande de $F_j$ est $f(t)g^{(j+1)}(x-t)$ ; elle est à son tour dominée par $|f(t)|\,\|g^{(j+1)}\|_\infty$. Le théorème de dérivation sous le signe intégral donne $F_j'=F_{j+1}$. En partant de $F_0=f*g$, on obtient par récurrence que **$f*g$ est $\mathcal C^k$** et que
$$\boxed{(f*g)^{(k)}=f*g^{(k)}.}$$
Pour $k=0$, il n'y a aucune dérivation à justifier : seule la continuité intervient.

> [!PIEGE]
> La commutativité ne crée aucune hypothèse de régularité sur $f$. Dans cette preuve, on doit dériver $g(x-t)$, et non $f(x-t)$.

### Q26
> [!INDICATION]
> Après l'échange admis des intégrales, identifier la transformée d'une translatée de $g$ en séparant deux facteurs dans l'exponentielle.

#### Solution

La fonction $f*g$ est supposée intégrable ; sa transformée est donc définie. On développe la convolution, puis on utilise l'interversion autorisée :
$$\widehat{f*g}(\xi)
=\int_{\mathbb R} f(t)\left(\int_{\mathbb R}e^{-ix\xi}g(x-t)\,dx\right)dt.$$
Dans l'intégrale intérieure, $t$ est fixé. La substitution $u=x-t$ sépare la phase en $e^{-it\xi}e^{-iu\xi}$, d'où
$$\int_{\mathbb R}e^{-ix\xi}g(x-t)\,dx=e^{-it\xi}\widehat g(\xi).$$
Le facteur $\widehat g(\xi)$ ne dépend pas de $t$. L'intégrale restante est précisément $\widehat f(\xi)$, donc
$$\boxed{\widehat{f*g}(\xi)=\widehat f(\xi)\widehat g(\xi).}$$
Aucun facteur $2\pi$ n'apparaît avec la convention directe de l'énoncé.

### II.C – Introduction d'une fonction plateau

On construit d'abord une fonction lisse qui devient nulle avec toutes ses dérivées. Sa primitive fournira une transition entre deux valeurs constantes ; deux transitions convenablement placées délimiteront le plateau.

### Q27
> [!INDICATION]
> Le seul point de raccord est $0$. Sur la demi-droite positive, écrire $u=1/t$ et suivre l'effet d'une dérivation sur un produit $P(u)e^{-u}$.

> [!INDICATION]
> Ne pas se contenter de la limite des expressions dérivées : examiner aussi leur taux d'accroissement au point de raccord.

#### Solution

Sur $]0,+\infty[$, on a $u=1/t$ et $du/dt=-u^2$. Si $\varphi^{(k)}(t)=P_k(u)e^{-u}$, alors
$$\frac{d}{dt}\bigl(P_k(u)e^{-u}\bigr)=u^2\bigl(P_k(u)-P_k'(u)\bigr)e^{-u}.$$
En partant de $P_0=1$, la formule suit par récurrence, avec des $P_k$ polynomiaux.

Notons $h_k$ la fonction égale à $P_k(1/t)e^{-1/t}$ pour $t>0$ et à $0$ pour $t\leq 0$. Elle est continue : quand $t\to 0^+$, la variable $u$ tend vers $+\infty$ et l'exponentielle $e^{-u}$ l'emporte sur le polynôme. Pour vérifier la dérivation au raccord, calculons pour $t>0$
$$\frac{h_k(t)-h_k(0)}{t}=uP_k(u)e^{-u}.$$
Cette quantité tend encore vers $0$. Le taux d'accroissement à gauche est nul, donc $h_k'(0)=0$. Comme $h_k'=h_{k+1}$ sur chaque demi-droite ouverte, cette identité est maintenant valable sur tout $\mathbb R$. On a $h_0=\varphi$ et tous les $h_k$ sont continus : **$\varphi$ est $\mathcal C^\infty$ et toutes ses dérivées sont nulles en $0$.**

### Q28
> [!INDICATION]
> Chercher une quantité positive exactement sur $]-1,1[$ et qui rende l'exposant intérieur identique à celui de $\varphi$.

#### Solution

Le nombre $1-t^2$ est strictement positif pour $|t|<1$. Dans ce cas, l'exposant de $\varphi(1-t^2)$ est $-1/(1-t^2)$, celui de $\psi(t)$. Si $|t|\geq 1$, l'argument $1-t^2$ est négatif ou nul, et les deux fonctions valent $0$. On a donc l'identité globale
$$\boxed{\psi(t)=\varphi(1-t^2).}$$
Le polynôme intérieur et $\varphi$ sont de classe $\mathcal C^\infty$ ; la composition l'est aussi. L'identité dispense de refaire une étude de raccord en $-1$ et en $1$.

### Q29
> [!INDICATION]
> Exprimer la différence des deux valeurs constantes par une intégrale. Quel renseignement sur le signe de $\psi$ rend cette différence non nulle ?

#### Solution

L'unique primitive prescrite est $\theta(t)=\int_0^t\psi(u)\,du$. Par le théorème fondamental de l'analyse, elle a pour dérivée $\psi$. Celle-ci étant $\mathcal C^\infty$, la primitive est elle aussi $\mathcal C^\infty$.

Sur $]-\infty,-1]$, sa dérivée est nulle ; la primitive y est constante, égale à $A=\theta(-1)$. Sur $[1,+\infty[$, elle est constante égale à $B=\theta(1)$. Pour comparer les deux valeurs, on obtient
$$B-A=\int_{-1}^1\psi(u)\,du.$$
L'intégrande est continu, positif ou nul et strictement positif dans l'intervalle ouvert. L'intégrale est strictement positive. Ainsi **$B>A$**, ce qui autorisera une normalisation par $B-A$.

### Q30
> [!INDICATION]
> Normaliser la primitive par une transformation affine pour fixer ses deux valeurs constantes.

> [!INDICATION]
> Placer une transition montante entre $-2$ et $-1$, puis une transition descendante entre $1$ et $2$. Chercher une opération qui impose l'annulation dès que l'un des facteurs est nul.

#### Solution

Posons $H(s)=(\theta(s)-A)/(B-A)$. La fonction $H$ est $\mathcal C^\infty$, vaut $0$ pour $s\leq-1$ et vaut $1$ pour $s\geq 1$. De plus, $\theta'=\psi\geq 0$, donc $0\leq H\leq 1$ sur toute la droite.

Pour construire le bord gauche du plateau, il faut un argument affine qui envoie $-2$ sur $-1$ et $-1$ sur $1$ : c'est $2t+3$. Par réflexion, $3-2t$ construit le bord droit. Prenons
$$\boxed{\rho(t)=H(2t+3)H(3-2t).}$$

- Si $-1\leq t\leq 1$, les deux arguments sont au moins égaux à $1$ : le produit vaut $1$.
- Si $t\leq-2$, le premier argument est au plus $-1$ ; si $t\geq 2$, c'est le second. Le produit vaut alors $0$.
- Partout, le produit est dans $[0,1]$ et est $\mathcal C^\infty$ par composition et multiplication.

> [!METHODE]
> Pour placer une transition lisse entre deux abscisses choisies, déterminer l'application affine par les images des deux extrémités. Il n'y a ensuite aucun raccord de dérivées à vérifier.

### II.D – Inégalités de Bernstein

Le plateau est construit dans la **variable de fréquence** $\xi$. Sa transformée inverse $r$ servira de noyau dans la **variable d'espace** $x$. Pour utiliser les deux formules d'inversion admises, il reste à établir l'intégrabilité de ce noyau.

### Q31
> [!INDICATION]
> Dériver l'exponentielle par rapport à $x$, puis utiliser le support de $\rho$ pour contrôler le facteur supplémentaire en $\xi$.

#### Solution

L'intégrale définissant $r$ converge absolument car $\rho$ est continue et nulle hors de $[-2,2]$. Pour chaque $\xi$, l'intégrande est dérivable en $x$ et sa dérivée est $i\xi e^{ix\xi}\rho(\xi)$. Le module de cette dérivée est $|\xi\rho(\xi)|$, fonction intégrable de $\xi$ à support compact, indépendante de $x$. La dérivation sous le signe intégral est donc justifiée :
$$\boxed{r'(x)=\frac{1}{2\pi}\int_{\mathbb R} i\xi e^{ix\xi}\rho(\xi)\,d\xi.}$$
La même domination donne la continuité de $r'$. Le facteur $i\xi$ (et non $-i\xi$) vient du signe plus de l'exposant dans l'intégrale de Fourier **inverse**.

### Q32
> [!INDICATION]
> Pour faire sortir une puissance de $x$, dériver l'exponentielle par rapport à $\xi$, et non par rapport à $x$.

> [!INDICATION]
> Utiliser des intégrations par parties pour transférer ces dérivées sur le plateau. Distinguer ensuite le voisinage de $0$ des deux queues de l'intégrale en $x$.

#### Solution

On a $\partial_\xi^2 e^{ix\xi}=-x^2e^{ix\xi}$. Intégrons par parties deux fois sur un segment contenant $[-2,2]$ dans son intérieur. Les termes aux bords sont nuls car $\rho$ et $\rho'$ y sont nulles. Il vient, pour tout $x$,
$$x^2r(x)=-\frac{1}{2\pi}\int_{\mathbb R}e^{ix\xi}\rho''(\xi)\,d\xi.$$
La fonction $\rho''$ est continue à support compact, donc intégrable. L'inégalité triangulaire donne $\sup_x|x^2r(x)|\leq\|\rho''\|_1/(2\pi)$.

Pour $|x|\geq 1$, on en déduit une majoration de $|r(x)|$ par $\|\rho''\|_1/(2\pi x^2)$, intégrable sur les deux demi-droites. Pour $|x|\leq 1$, on garde la majoration directe $|r(x)|\leq\|\rho\|_1/(2\pi)$, en fait valable pour tout $x$. Comme $r$ est continue, on conclut que
$$\boxed{r\in L^1(\mathbb R)\cap L^\infty(\mathbb R).}$$

> [!PIEGE]
> Une borne en $1/x^2$ prouve l'intégrabilité à l'infini, pas en $0$. Inversement, la borne uniforme issue de la définition de $r$ ne prouve pas son intégrabilité sur toute la droite.

### Q33
> [!INDICATION]
> Identifier $\widehat r$ grâce à la formule d'inversion qui part d'une fonction de fréquence. Contrôler ses hypothèses avant de l'appliquer.

> [!INDICATION]
> Prendre la transformée de la convolution proposée. Pour la comparer à $\widehat f$, distinguer l'intérieur et l'extérieur de $[-\lambda,\lambda]$.

#### Solution

**Identifier le noyau.** La fonction $\rho$ est intégrable, $r$ est définie par l'intégrale inverse de $\rho$ et Q32 assure que $r$ est intégrable. La seconde formule d'inversion de l'énoncé s'applique donc : $\widehat r=\rho$. En utilisant Q22,
$$\widehat{r_\lambda}(\xi)=\lambda^{-1}\rho(\xi/\lambda).$$

**Transformer la convolution.** Posons $h=\lambda(f*r_\lambda)$. Le noyau $r_\lambda$ est intégrable par Q22 et borné par Q32. La convolution est continue par Q24 et intégrable d'après l'hypothèse admise en Q33. Toutes les conditions de Q26 sont donc réunies, et la linéarité donne
$$\begin{aligned}
\widehat h(\xi)&=\lambda\widehat f(\xi)\widehat{r_\lambda}(\xi)\\
&=\widehat f(\xi)\rho(\xi/\lambda).
\end{aligned}$$

**Reconnaître $f$.** Si $|\xi|\leq\lambda$, alors $|\xi/\lambda|\leq 1$ et le plateau vaut exactement $1$. Si $|\xi|>\lambda$, la transformée $\widehat f(\xi)$ est nulle. Dans les deux cas, $\widehat h(\xi)=\widehat f(\xi)$. En particulier, $\widehat h$ est intégrable puisque $\widehat f$ l'est. La première formule d'inversion s'applique à $h$ et à $f$ ; leurs intégrales inverses coïncident en tout point. Ainsi
$$\boxed{f=\lambda(f*r_\lambda).}$$

> [!PIEGE]
> Sur la zone de transition $\lambda<|\xi|<2\lambda$, le plateau dilaté n'est pas nécessairement nul. Cela ne gêne pas la preuve : c'est $\widehat f$ qui est déjà nulle sur cette zone.

### Q34
> [!INDICATION]
> Dériver l'identité de Q33 en faisant porter la dérivation sur le noyau. Pour la majoration, repérer ensuite lequel des deux facteurs doit porter la norme $L^1$.

> [!INDICATION]
> Calculer la norme intégrale de la dérivée de $x\mapsto r(\lambda x)$ : distinguer le facteur issu de la dérivation de celui issu du changement de variable.

#### Solution

Par Q31, $r_\lambda$ est $\mathcal C^1$. La fonction et sa dérivée sont bornées par Q32 et le résultat admis pour $r'$. On peut donc appliquer Q25, puisque $f\in L^1$, et dériver l'identité de Q33 :
$$f'=\lambda(f*r_\lambda').$$
Le noyau dérivé est $r_\lambda'(t)=\lambda r'(\lambda t)$. Avec $u=\lambda t$, sa norme vaut
$$\begin{aligned}
\|r_\lambda'\|_1
&=\int_{\mathbb R}\lambda|r'(\lambda t)|\,dt\\
&=\|r'\|_1.
\end{aligned}$$
Cette fois, utilisons le fait que $f$ est **bornée**. Par Q23, on peut écrire la convolution dans l'ordre $r_\lambda'*f$, puis Q24 la majore par $\|r_\lambda'\|_1\|f\|_\infty$. Il en résulte
$$\boxed{\|f'\|_\infty\leq \|r'\|_1\,\lambda\,\|f\|_\infty.}$$

La constante $C=\|r'\|_1$ est finie et ne dépend que du choix initial de $\rho$. Elle est strictement positive : l'intégrale de $\rho$ est positive, donc $r(0)>0$, alors que Q32 impose $r(x)\to 0$ à l'infini. La fonction $r$ n'est pas constante, si bien que sa dérivée continue n'est pas identiquement nulle. Aucune optimalité de ce choix de $C$ n'est requise.

> [!METHODE]
> On utilise deux estimations différentes sur les mêmes facteurs. L'intégrabilité de $f$ justifie la dérivation sous l'intégrale ; pour obtenir la norme demandée, on utilise ensuite que $f$ est bornée et que le noyau dérivé est intégrable.

## Bilan

- **Interpolation et dérivation.** Pour estimer une dérivée de polynôme trigonométrique, Q8 en fait une évaluation, Q10 exprime cette évaluation par interpolation, puis Q11 détermine une somme de poids en testant un monôme. Le signe des poids, établi en Q13, permet de passer à la norme sans perdre la constante.
- **Du cercle au segment.** La substitution $x=\cos\theta$ conserve la norme mais introduit le poids $\sqrt{1-x^2}$ sur la dérivée. Pour retirer ce poids, on ne divise pas l'inégalité par celui-ci : on transporte l'estimation au bord vers chaque point du segment par $R(X)\mapsto R(tX)$. Les normes de $T_n$ et de $T_n'$ contrôlent ensuite l'optimalité.
- **Du spectre à la convolution.** Multiplier par une fonction égale à $1$ sur toutes les fréquences de $f$ ne change pas $\widehat f$. L'inversion traduit cette observation en une identité exacte pour $f$. Le calcul décisif est alors $\|r_\lambda'\|_1=\|r'\|_1$ : il explique pourquoi un seul facteur $\lambda$ subsiste.
- **Pour s'entraîner.** Refaire Q13 sur la fonction $\sin(n\theta)$ pour contrôler les signes ; puis refaire Q33 et Q34 en notant $K_\lambda(x)=\lambda r(\lambda x)$. Avec cette normalisation, l'identité est $f=f*K_\lambda$, et toute la dépendance en $\lambda$ de la borne se lit sur $\|K_\lambda'\|_1$.
