# CCINP PSI — Maths 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de mathématiques du concours CCINP, filière PSI, session 2017 (mardi 2 mai, 14 h – 18 h, **4 heures**, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, soit **30 questions** :

- **Problème 1 — algèbre (Q1 à Q9)** : matrices antisymétriques réelles et **transformation de Cayley**. La partie I fait tout calculer à la main en dimension 2 (Q1–Q3) ; la partie II généralise à la dimension $n$ (Q4–Q8) et se termine par le cas $n=3$ des rotations (Q9). Notions mobilisées : réduction (valeurs propres), orthogonalité, déterminant, commutation de polynômes en une même matrice.
- **Problème 2 — analyse (Q10 à Q30)** : le **phénomène de Gibbs**. Partie I : lemmes de Riemann–Lebesgue (Q10–Q13, intégration par parties, théorème de Weierstrass). Partie II : l'intégrale de Dirichlet $\int_0^{+\infty}\frac{\sin t}{t}\,dt=\frac{\pi}{2}$, obtenue via la transformée de Laplace de $f(t)=\frac{1}{1+t^2}$ et la variation des constantes (Q14–Q21). Partie III : série de Fourier de la fonction créneau, convergence simple mais pas uniforme, avec le **dépassement de Gibbs** $\frac{2}{\pi}\int_0^\pi\frac{\sin x}{x}\,dx-1\approx0{,}179$ (Q22–Q30).

**Difficulté et gestion du temps** : 4 h pour 30 questions, environ 8 minutes par question en moyenne. Le problème 1 est globalement abordable : Q1–Q4 et Q7 sont des applications directes de cours, Q5 et Q8 demandent un peu de soin dans les calculs matriciels. Dans le problème 2, les questions Q10–Q15 et Q21–Q24 sont classiques ; Q16–Q20 (convergence dominée, dérivation sous le signe somme, variation des constantes) et Q27–Q30 (convergence dominée, séries alternées) sont les plus techniques. **Questions à ne pas manquer** : Q1–Q4, Q7, Q10–Q11, Q14–Q15, Q21, Q23–Q24, Q26, Q30 (les dernières rapportent gros et concluent le sujet).

**Méthode de travail conseillée** : chercher chaque question seul, lire l'indication en cas de blocage, réessayer, puis seulement lire la solution.

## Problème 1 — Partie I : Un exemple en dimension 2

Cette partie fait découvrir la **transformation de Cayley** $A \mapsto (I+A)^{-1}(I-A)$ sur un exemple 2×2 : on y calcule explicitement une matrice orthogonale de déterminant 1 (Q2) et on retrouve une matrice antisymétrique à partir d'une rotation (Q3). **Rappel de cours** : une matrice 2×2 est orthogonale de déterminant 1 si et seulement si elle s'écrit $\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ ; le polynôme caractéristique de $\begin{pmatrix}0&t\\-t&0\end{pmatrix}$ se calcule directement.

### Q1
> [!INDICATION]
> Écrire la matrice $XI_2-A$ et calculer son déterminant.

> [!INDICATION]
> Résoudre $\chi_A(X)=0$ dans $\mathbb{C}$.

#### Solution
$$A=\begin{pmatrix}0&t\\-t&0\end{pmatrix},\qquad \chi_A(X)=\det(XI_2-A)=X^2+t^2$$

$$\boxed{\operatorname{Sp}(A)=\{it,\,-it\}}$$

Les valeurs propres complexes de $A$ sont $it$ et $-it$ (imaginaires purs ; si $t=0$, $0$ est valeur propre double).

> [!METHODE]
> Pour une matrice 2×2, le polynôme caractéristique est $\chi_A(X)=X^2-\operatorname{tr}(A)X+\det A$ ; ici trace nulle et déterminant $t^2$.

### Q2
> [!INDICATION]
> Inverser $I_2-A$ (matrice 2×2, déterminant $1+t^2$), puis multiplier par $I_2+A$.

> [!INDICATION]
> Pour l'orthogonalité : utiliser $A^T=-A$ et le fait que $I_2+A$ et $I_2-A$ commutent, plutôt que de calculer $R^TR$ à la main.

#### Solution
$$I_2-A=\begin{pmatrix}1&-t\\t&1\end{pmatrix},\qquad (I_2-A)^{-1}=\frac{1}{1+t^2}\begin{pmatrix}1&t\\-t&1\end{pmatrix}$$

$$R=(I_2+A)(I_2-A)^{-1}=\frac{1}{1+t^2}\begin{pmatrix}1-t^2&2t\\-2t&1-t^2\end{pmatrix}$$

Les matrices $I_2+A$ et $I_2-A$ commutent (polynômes en $A$), et $A^T=-A$, donc

$$R^T=(I_2+A)^{-1}(I_2-A)$$

$$R^TR=(I_2+A)^{-1}(I_2-A)(I_2+A)(I_2-A)^{-1}=I_2$$

car $(I_2-A)(I_2+A)=I_2-A^2=(I_2+A)(I_2-A)$. Ainsi $R$ est orthogonale, et

$$\det R=\frac{\det(I_2+A)}{\det(I_2-A)}=\frac{1+t^2}{1+t^2}=1$$

$$\boxed{R\in SO(2)}$$

C'est la rotation d'angle $\theta$ tel que $\cos\theta=\frac{1-t^2}{1+t^2}$ et $\sin\theta=\frac{2t}{1+t^2}$, c'est-à-dire $t=\tan\frac{\theta}{2}$.

> [!METHODE]
> Si deux matrices $P,Q$ commutent, alors $(PQ^{-1})^T = P^T(Q^T)^{-1}$ se simplifie bien quand $P^T=Q$ et $Q^T=P$ : penser « Cayley » plutôt que de développer le produit.

> [!PIEGE]
> Ne pas oublier de justifier l'inversibilité de $I_2-A$ : son déterminant est $1+t^2\neq0$.

### Q3
> [!INDICATION]
> Vérifier d'abord que $I_2+R_\theta$ est inversible (son déterminant vaut $2(1+\cos\theta)$, non nul car $\theta\notin\pi\mathbb{Z}$).

> [!INDICATION]
> Calculer le produit $(I_2+R_\theta)^{-1}(I_2-R_\theta)$ ; utiliser $\sin\theta=2\sin\frac{\theta}{2}\cos\frac{\theta}{2}$ et $1+\cos\theta=2\cos^2\frac{\theta}{2}$ pour simplifier.

#### Solution
$$\det(I_2+R_\theta)=(1+\cos\theta)^2+\sin^2\theta=2(1+\cos\theta)\neq 0$$

$$M=(I_2+R_\theta)^{-1}(I_2-R_\theta)=\frac{1}{2(1+\cos\theta)}\begin{pmatrix}0&2\sin\theta\\-2\sin\theta&0\end{pmatrix}$$

$$\boxed{M=\begin{pmatrix}0&\tan\frac{\theta}{2}\\-\tan\frac{\theta}{2}&0\end{pmatrix}}$$

$M$ est antisymétrique, de la même forme que la matrice $A$ de Q1 avec $t=\tan\frac{\theta}{2}$ : la transformation de Q2 et sa réciproque se lisent l'une sur l'autre.

#### Compléments de cours — Partie I du problème 1

**Matrices orthogonales de déterminant 1 en dimension 2.** $SO(2)$ est exactement l'ensemble des rotations $\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$. **Liens avec la tangente moitié-angle** : $\cos\theta=\frac{1-t^2}{1+t^2}$, $\sin\theta=\frac{2t}{1+t^2}$ pour $t=\tan\frac{\theta}{2}$ (formules de Weierstrass) : c'est le cœur de la transformation de Cayley en dimension 2.

## Problème 1 — Partie II : Matrices antisymétriques et matrices orthogonales

Cette partie généralise : on montre que $A\mapsto R=(I_n+A)^{-1}(I_n-A)$ échange matrices antisymétriques réelles et matrices orthogonales de déterminant 1 telles que $I_n+R$ soit inversible. **Rappel de cours** : $A$ antisymétrique signifie $A^T=-A$ ; deux polynômes en une même matrice commutent ; $\det M=\det M^T$.

### Q4
> [!INDICATION]
> Multiplier l'égalité $BC=CB$ à gauche puis à droite par $C^{-1}$ (qui existe).

#### Solution
Si $BC=CB$, en multipliant à gauche par $C^{-1}$ il vient $C^{-1}BC=B$, puis en multipliant à droite par $C^{-1}$ :

$$\boxed{BC^{-1}=C^{-1}B}$$

### Q5
> [!INDICATION]
> Calculer ${}^t(AX)\,\overline{X}$ de deux façons : directement (cela fait apparaître $\lambda$), et en faisant passer la transposée ($A^T=-A$, et $A\overline{X}=\overline{\lambda}\,\overline{X}$).

> [!INDICATION]
> Conclure avec $\|X\|^2={}^tX\overline{X}>0$ car $X\neq0$.

#### Solution
On calcule de deux façons ${}^t(AX)\,\overline{X}$. D'une part :

$${}^t(AX)\overline{X}=\lambda\,{}^tX\overline{X}=\lambda\|X\|^2$$

D'autre part, comme $A^T=-A$ et $A\overline{X}=\overline{AX}=\overline{\lambda}\,\overline{X}$ :

$${}^t(AX)\overline{X}={}^tX A^T\overline{X}=-{}^tX A\overline{X}=-\overline{\lambda}\,{}^tX\overline{X}=-\overline{\lambda}\|X\|^2$$

Comme $X\neq 0$, on a $\|X\|^2>0$, donc $\lambda=-\overline{\lambda}$ :

$$\boxed{\operatorname{Re}(\lambda)=0}$$

Toute valeur propre complexe de $A$ est un imaginaire pur (éventuellement nul).

> [!PIEGE]
> Il faut la barre de conjugaison ($\overline{X}$) : avec la seule transposée ${}^t(AX)X$, le scalaire ${}^tXX$ peut être nul pour un vecteur complexe non nul, et la preuve échoue.

### Q6
> [!INDICATION]
> Q5 montre que $-1$ n'est pas valeur propre de $A$ : en déduire que $I_n+A$ est inversible.

> [!INDICATION]
> Pour la commutation : $(I_n-A)(I_n+A)=I_n-A^2=(I_n+A)(I_n-A)$. Pour l'orthogonalité de $R$ : calculer $R^T$ avec $A^T=-A$, puis utiliser que tous les facteurs commutent.

#### Solution
D'après Q5, le spectre de $A$ est inclus dans $i\mathbb{R}$, donc $-1$ n'est pas valeur propre de $A$ : $I_n+A$ est inversible. De plus $(I_n-A)(I_n+A)=I_n-A^2=(I_n+A)(I_n-A)$, d'où, en multipliant à gauche et à droite par $(I_n+A)^{-1}$ :

$$\boxed{(I_n-A)(I_n+A)^{-1}=(I_n+A)^{-1}(I_n-A)}$$

Posons $R=(I_n+A)^{-1}(I_n-A)$. Alors $R^T=(I_n+A)(I_n-A)^{-1}$ (car $A^T=-A$), et tous ces facteurs commutent deux à deux (polynômes en $A$), donc

$$R^TR=(I_n+A)(I_n-A)^{-1}(I_n+A)^{-1}(I_n-A)=I_n$$

$$\boxed{R\in O(n)}$$

### Q7
> [!INDICATION]
> Écrire $\det R$ comme un quotient de déterminants, puis utiliser $\det(I_n-A)=\det((I_n-A)^T)=\det(I_n+A)$.

#### Solution
$$\det R=\frac{\det(I_n-A)}{\det(I_n+A)}$$

Or $\det(I_n-A)=\det\big((I_n-A)^T\big)=\det(I_n+A)$, donc

$$\boxed{\det R=1}$$

### Q8
> [!INDICATION]
> Écrire $A^T$ avec $R^T=R^{-1}$, puis tout remettre en fonction de $R$ : $I_n-R^{-1}=-(I_n-R)R^{-1}$ et $(I_n+R^{-1})^{-1}=R(I_n+R)^{-1}$.

> [!INDICATION]
> Conclure en utilisant que $I_n-R$ et $I_n+R$ commutent.

#### Solution
$A=(I_n+R)^{-1}(I_n-R)$. Comme $R$ est orthogonale, $R^T=R^{-1}$, donc

$$A^T=(I_n-R^T)\big((I_n+R)^T\big)^{-1}=(I_n-R^{-1})(I_n+R^{-1})^{-1}$$

Or $I_n-R^{-1}=-(I_n-R)R^{-1}$ et $(I_n+R^{-1})^{-1}=R(I_n+R)^{-1}$, d'où

$$A^T=-(I_n-R)(I_n+R)^{-1}=-(I_n+R)^{-1}(I_n-R)=-A$$

$$\boxed{A^T=-A}$$

### Q9
> [!INDICATION]
> Quelles sont les valeurs propres de la matrice d'une rotation d'angle $\theta\in]-\pi,\pi[$ ? Pourquoi $-1$ n'en fait-il pas partie ?

> [!INDICATION]
> Appliquer Q8 à $R$ : $A=(I_3+R)^{-1}(I_3-R)$ convient ; pour conclure, tirer $R$ de la relation $(I_3+R)A=I_3-R$.

#### Solution
Les valeurs propres de la matrice $R$ d'une rotation d'angle $\theta\in]-\pi,\pi[$ sont $1$, $e^{i\theta}$, $e^{-i\theta}$ ; comme $\theta\neq\pm\pi$, $-1$ n'est pas valeur propre de $R$, donc $I_3+R$ est inversible. D'après Q8, la matrice

$$A=(I_3+R)^{-1}(I_3-R)$$

est antisymétrique réelle, et de $(I_3+R)A=I_3-R$ on tire $R(I_3+A)=I_3-A$, d'où

$$\boxed{R=(I_3+A)^{-1}(I_3-A)}$$

(On peut préciser $A=-\tan\frac{\theta}{2}\,\Omega_u$, où $\Omega_u$ est la matrice de l'endomorphisme $v\mapsto u\wedge v$ ; c'est la formule de Rodrigues revisitée par Cayley.)

> [!METHODE]
> En dimension 3, « rotation d'angle $\theta\neq\pm\pi$ » équivaut à « $I_3+R$ inversible » : c'est ce qui permet d'appliquer la réciproque de Cayley.

#### Compléments de cours — Partie II du problème 1

**Transformation de Cayley.** Pour $A$ antisymétrique réelle, $R=(I_n+A)^{-1}(I_n-A)$ est orthogonale de déterminant 1 (Q6–Q7) ; réciproquement, si $R$ est orthogonale et $I_n+R$ inversible, $A=(I_n+R)^{-1}(I_n-R)$ est antisymétrique (Q8). Le point clé est toujours la **commutation des polynômes en une même matrice**, qui évite tout calcul brutal de transposée de produit. **Spectre d'une matrice antisymétrique réelle** : imaginaire pur (Q5). **En dimension 3** : les rotations d'angle $\theta\neq\pm\pi$ sont exactement les éléments de $SO(3)$ tels que $I_3+R$ soit inversible, et $A=-\tan\frac{\theta}{2}\Omega_u$ avec $\Omega_u v=u\wedge v$ (Q9).

## Problème 2 — Partie I : Résultats préliminaires

Cette partie établit le **lemme de Riemann–Lebesgue** sous une forme utile au problème : si $\varphi$ est $2\pi$-périodique continue de moyenne nulle, alors $\int_a^b f(t)\varphi(nt)\,dt\to0$ pour toute $f$ continue par morceaux. **Rappel de cours** : intégration par parties ; une primitive d'une fonction périodique de moyenne nulle est périodique (Q11) ; théorème de Weierstrass (admis dans l'énoncé) : les polynômes sont denses dans les fonctions continues sur un segment pour la norme uniforme.

### Q10
> [!INDICATION]
> Intégrer par parties avec $u=f(t)$ et $dv=\cos(nt)\,dt$ ; le terme de bord s'annule car $\sin(2\pi n)=0$.

#### Solution
Par intégration par parties ($f$ est $C^1$ sur $[0,2\pi]$) :

$$\int_0^{2\pi}f(t)\cos(nt)\,dt=\left[\frac{f(t)\sin(nt)}{n}\right]_0^{2\pi}-\frac1n\int_0^{2\pi}f'(t)\sin(nt)\,dt$$

Le crochet est nul, donc

$$\left|\int_0^{2\pi}f(t)\cos(nt)\,dt\right|\le\frac1n\int_0^{2\pi}|f'(t)|\,dt\xrightarrow[n\to\infty]{}0$$

### Q11
> [!INDICATION]
> Montrer que $\Phi(x)=\int_0^x\varphi$ vérifie $\Phi(x+2\pi)=\Phi(x)$ : la différence est l'intégrale de $\varphi$ sur une période, nulle par hypothèse.

> [!INDICATION]
> Pour la limite : écrire $\varphi(nt)=\frac1n\frac{d}{dt}\Phi(nt)$ et intégrer par parties ; utiliser que $\Phi$ est bornée.

#### Solution
Soit $\Phi(x)=\int_0^x\varphi(t)\,dt$. Alors

$$\Phi(x+2\pi)-\Phi(x)=\int_x^{x+2\pi}\varphi(t)\,dt=\int_0^{2\pi}\varphi(t)\,dt=0$$

par $2\pi$-périodicité de $\varphi$ : $\Phi$ est $2\pi$-périodique, continue, donc bornée sur $\mathbb{R}$ : $|\Phi|\le M$. Pour $f\in C^1([a,b])$, comme $\varphi(nt)=\frac1n\frac{d}{dt}\Phi(nt)$, une intégration par parties donne

$$\int_a^b f(t)\varphi(nt)\,dt=\frac1n\Big[f(t)\Phi(nt)\Big]_a^b-\frac1n\int_a^b f'(t)\Phi(nt)\,dt$$

d'où

$$\left|\int_a^b f(t)\varphi(nt)\,dt\right|\le\frac{M}{n}\left(|f(b)|+|f(a)|+\int_a^b|f'(t)|\,dt\right)\xrightarrow[n\to\infty]{}0$$

> [!METHODE]
> C'est le schéma général du lemme de Riemann–Lebesgue : IBP + primitive bornée = convergence vers 0 en $1/n$.

### Q12
> [!INDICATION]
> Couper l'intégrale de $h$ en celle de $(h-g)$ plus celle de $g$ ; majorer la première par $\varepsilon\int|\varphi(nt)|\,dt$, et $\varphi$ étant périodique continue, elle est bornée : $M=\sup|\varphi|$ convient.

> [!INDICATION]
> Pour l'extension : approcher $f$ continue uniformément par un polynôme $g$ (Weierstrass), appliquer Q11 à $g$, et faire tendre $\varepsilon$ vers 0. Pour le cas continu par morceaux : découper le segment aux points de discontinuité.

#### Solution
$\varphi$ est continue et $2\pi$-périodique, donc bornée : posons $M=\sup_{\mathbb{R}}|\varphi|$. Alors

$$\left|\int_\alpha^\beta h(t)\varphi(nt)\,dt\right|\le\left|\int_\alpha^\beta (h-g)(t)\varphi(nt)\,dt\right|+\left|\int_\alpha^\beta g(t)\varphi(nt)\,dt\right|$$

$$\le\varepsilon\int_\alpha^\beta|\varphi(nt)|\,dt+\left|\int_\alpha^\beta g(t)\varphi(nt)\,dt\right|\le M|\beta-\alpha|\,\varepsilon+\left|\int_\alpha^\beta g(t)\varphi(nt)\,dt\right|$$

**Extension aux fonctions continues.** Soit $f$ continue sur $[a,b]$ et $\varepsilon>0$ ; par Weierstrass il existe un polynôme $g$ tel que $\sup_{[a,b]}|f-g|\le\varepsilon$. D'après ce qui précède et Q11 :

$$\limsup_{n\to\infty}\left|\int_a^b f(t)\varphi(nt)\,dt\right|\le M|b-a|\,\varepsilon$$

Comme $\varepsilon$ est arbitraire, la limite est nulle. **Cas continu par morceaux** : on découpe $[a,b]$ selon la subdivision entre points de discontinuité ; sur chaque sous-intervalle, $f$ se prolonge en une fonction continue, on applique le cas continu, et on somme.

> [!PIEGE]
> On ne peut pas appliquer Q11 directement à $f$ seulement continue : d'où l'approximation par un polynôme, étape indispensable.

### Q13
> [!INDICATION]
> Linéariser $\sin^2(nt)=\frac{1-\cos(2nt)}{2}$.

> [!INDICATION]
> Appliquer le résultat de Q12 à $\psi(u)=\cos(2u)$ (2π-périodique, moyenne nulle) pour tuer le terme en $\cos(2nt)$.

#### Solution
On écrit $\sin^2(nt)=\frac{1-\cos(2nt)}{2}$ :

$$\int_a^b f(t)\sin^2(nt)\,dt=\frac12\int_a^b f(t)\,dt-\frac12\int_a^b f(t)\cos(2nt)\,dt$$

Le résultat de Q12 appliqué à $\psi(u)=\cos(2u)$ donne $\int_a^b f(t)\cos(2nt)\,dt\to0$. D'où

$$\boxed{\lim_{n\to\infty}\int_a^b f(t)\sin^2(nt)\,dt=\frac12\int_a^b f(t)\,dt}$$

#### Compléments de cours — Partie I du problème 2

**Lemme de Riemann–Lebesgue.** Si $\varphi$ est $2\pi$-périodique continue de moyenne nulle, alors $\int_a^b f(t)\varphi(nt)\,dt\to0$ pour toute $f$ continue par morceaux (Q11–Q12). L'argument type : IBP pour $f\in C^1$ (Q10–Q11, la primitive de $\varphi$ est périodique donc bornée), puis densité des polynômes (Weierstrass) pour les fonctions continues, puis découpage pour les fonctions continues par morceaux. **Conséquence utile** (Q13) : $\int_a^b f(t)\sin^2(nt)\,dt\to\frac12\int_a^b f$, par linéarisation de $\sin^2$.

## Problème 2 — Partie II : L'intégrale de Dirichlet

Cette partie calcule $\int_0^{+\infty}\frac{\sin t}{t}\,dt=\frac{\pi}{2}$ sans passer par les résidus : on relie d'abord les intégrales de $f/t$ et $F/t^2$ par IBP (Q14–Q15), puis on étudie la **transformée de Laplace** $L(f)(x)=\int_0^{+\infty}f(t)e^{-xt}\,dt$ (Q16–Q17 : convergence dominée et dérivation sous le signe somme), on écrit l'équation différentielle satisfaite par $L(f)$ pour $f(t)=\frac{1}{1+t^2}$ (Q18), et on conclut par continuité en 0 (Q19–Q21). **Rappel de cours** : critère de Dirichlet pour les intégrales généralisées ; théorèmes de convergence dominée et de dérivation sous le signe somme ; variation des constantes.

### Q14
> [!INDICATION]
> Intégrer par parties $\int_a^X f(t)/t\,dt$ en faisant apparaître $F$ (primitive de $f$) au numérateur.

> [!INDICATION]
> Conclure avec : $F$ bornée donc $F(X)/X\to0$ et $\int_a^{+\infty}|F|/t^2\,dt$ convergente.

#### Solution
Pour $X>a$, par intégration par parties avec $F'=f$ :

$$\int_a^X\frac{f(t)}{t}\,dt=\left[\frac{F(t)}{t}\right]_a^X+\int_a^X\frac{F(t)}{t^2}\,dt=\frac{F(X)}{X}-\frac{F(a)}{a}+\int_a^X\frac{F(t)}{t^2}\,dt$$

Comme $F$ est bornée ($|F|\le M$), $\frac{F(X)}{X}\to0$ et $\int_a^{+\infty}\frac{|F(t)|}{t^2}\,dt\le\frac{M}{a}<+\infty$ : $\int_a^{+\infty}\frac{F(t)}{t^2}\,dt$ converge absolument, donc $\int_a^{+\infty}\frac{f(t)}{t}\,dt$ converge et

$$\boxed{\int_a^{+\infty}\frac{f(t)}{t}\,dt=\int_a^{+\infty}\frac{F(t)}{t^2}\,dt-\frac{F(a)}{a}}$$

### Q15
> [!INDICATION]
> Convergence : en 0 les deux intégrandes tendent vers 1 ; en $+\infty$, utiliser le critère de Dirichlet pour $\sin t/t$ et la majoration $|\sin^2 t/t^2|\le1/t^2$ pour l'autre.

> [!INDICATION]
> Égalité : intégrer par parties $\int_\varepsilon^X \sin^2 t/t^2\,dt$ (dérivée de $-\sin^2 t/t$), faire $\varepsilon\to0^+$ puis $X\to+\infty$, et reconnaître $\int\sin(2t)/t$.

#### Solution
**Convergence.** En $0$, $\frac{\sin t}{t}\to1$ et $\frac{\sin^2 t}{t^2}\to1$ : les deux intégrandes se prolongent continûment. En $+\infty$ : $\int_0^X\sin t\,dt$ est bornée et $\frac1t$ décroît vers $0$, donc le critère de Dirichlet assure la convergence de $\int_0^{+\infty}\frac{\sin t}{t}\,dt$ ; et $\left|\frac{\sin^2 t}{t^2}\right|\le\frac{1}{t^2}$, intégrable en $+\infty$, assure la convergence absolue de $\int_0^{+\infty}\frac{\sin^2 t}{t^2}\,dt$.

**Égalité.** Pour $0<\varepsilon<X$, par intégration par parties :

$$\int_\varepsilon^X\frac{\sin^2 t}{t^2}\,dt=\left[-\frac{\sin^2 t}{t}\right]_\varepsilon^X+\int_\varepsilon^X\frac{\sin(2t)}{t}\,dt$$

Quand $\varepsilon\to0^+$, $\frac{\sin^2\varepsilon}{\varepsilon}\to0$ et, par $u=2t$, $\int_\varepsilon^X\frac{\sin(2t)}{t}\,dt=\int_{2\varepsilon}^{2X}\frac{\sin u}{u}\,du\to\int_0^{2X}\frac{\sin u}{u}\,du$ ; quand $X\to+\infty$, $\frac{\sin^2 X}{X}\to0$ et $\int_0^{2X}\frac{\sin u}{u}\,du\to\int_0^{+\infty}\frac{\sin u}{u}\,du$. D'où

$$\boxed{\int_0^{+\infty}\frac{\sin t}{t}\,dt=\int_0^{+\infty}\frac{\sin^2 t}{t^2}\,dt}$$

> [!METHODE]
> « Intégrale oscillante en $+\infty$ » = penser critère de Dirichlet (primitive bornée + fonction décroissante vers 0) ; « égalité entre deux intégrales de Dirichlet » = penser IBP sur $[\varepsilon,X]$ puis passages à la limite.

### Q16
> [!INDICATION]
> Majorer $|f(t)e^{-xt}|$ par $|f(t)|$ pour $x\ge0$, utiliser l'absolue convergence de $\int_0^{+\infty}f$.

> [!INDICATION]
> Pour la continuité : convergence dominée avec la domination $|f(t)|$, valable sur $\mathbb{R}_+$ tout entière.

#### Solution
Pour $x\ge0$ et $t\ge0$, $|f(t)e^{-xt}|\le|f(t)|$, et $\int_0^{+\infty}|f(t)|\,dt<+\infty$ : l'intégrale définissant $L(f)(x)$ converge absolument, $L(f)$ est bien définie sur $\mathbb{R}_+$. Si $x_n\to x$ dans $\mathbb{R}_+$, les fonctions $t\mapsto f(t)e^{-x_n t}$ convergent simplement vers $t\mapsto f(t)e^{-xt}$ et sont dominées par $|f(t)|$ : par convergence dominée, $L(f)(x_n)\to L(f)(x)$. Donc

$$\boxed{L(f)\text{ est continue sur }\mathbb{R}_+}$$

### Q17
> [!INDICATION]
> Pour la classe $C^\infty$ : sur $[a,b]\subset]0,+\infty[$, dominer $\left|\frac{\partial^k}{\partial x^k}(f(t)e^{-xt})\right|=t^k|f(t)|e^{-xt}$ par $M t^k e^{-at}$, intégrable.

> [!INDICATION]
> Pour la limite en $+\infty$ : convergence dominée, car $e^{-xt}\to0$ pour $t>0$ avec la domination $|f(t)|$.

#### Solution
**Classe $C^\infty$ sur $]0,+\infty[$.** Soit $0<a<b$. Pour $x\in[a,b]$ et $k\in\mathbb{N}$, $f$ étant bornée ($|f|\le M$) :

$$\left|\frac{\partial^k}{\partial x^k}\big(f(t)e^{-xt}\big)\right|=t^k|f(t)|e^{-xt}\le M t^k e^{-at}$$

et $t\mapsto M t^k e^{-at}$ est intégrable sur $[0,+\infty[$. Le théorème de dérivation sous le signe somme donne $L(f)\in C^\infty(]0,+\infty[)$ avec

$$L(f)^{(k)}(x)=(-1)^k\int_0^{+\infty}t^k f(t)e^{-xt}\,dt$$

**Limite en $+\infty$.** Quand $x\to+\infty$, $e^{-xt}\to0$ pour tout $t>0$, et $|f(t)e^{-xt}|\le|f(t)|$ intégrable ; par convergence dominée,

$$\boxed{\lim_{x\to+\infty}L(f)(x)=0}$$

> [!PIEGE]
> La domination par $|f(t)|$ ne marche que pour $x\ge0$ ; la dérivabilité n'est garantie que sur $]0,+\infty[$ (en $x=0$, le facteur $t^k$ n'est plus tué par l'exponentielle).

### Q18
> [!INDICATION]
> 1. Dériver deux fois sous le signe somme (Q17) et remarquer que $t^2/(1+t^2)+1/(1+t^2)=1$.

> [!INDICATION]
> 2. Variation des constantes : poser $y=\alpha\cos+\beta\sin$ avec $\alpha'\cos+\beta'\sin=0$ ; alors $y''+y=-\alpha'\sin+\beta'\cos$. Résoudre le système 2×2 en $\alpha',\beta'$ ; prendre les primitives sous forme d'intégrales de $x$ à $+\infty$ (elles convergent par Dirichlet).

> [!INDICATION]
> 3. Dans $y=\alpha\cos x+\beta\sin x$, substituer $t=x+s$ dans les intégrales définissant $\alpha,\beta$, puis utiliser $\sin(x+s-x)=\sin s$.

#### Solution
**1.** Par dérivation sous le signe somme (Q17) :

$$L(f)''(x)=\int_0^{+\infty}\frac{t^2 e^{-xt}}{1+t^2}\,dt$$

donc

$$L(f)''(x)+L(f)(x)=\int_0^{+\infty}e^{-xt}\,dt=\frac1x$$

$$\boxed{L(f)''+L(f)=\frac1x\quad\text{sur }]0,+\infty[\ \ (E)}$$

**2.** Variation des constantes : on cherche $y=\alpha(x)\cos x+\beta(x)\sin x$ avec $\alpha'\cos x+\beta'\sin x=0$. Alors $y'=-\alpha\sin x+\beta\cos x$ et $y''+y=-\alpha'\sin x+\beta'\cos x$. Il faut donc $-\alpha'\sin x+\beta'\cos x=\frac1x$, ce qui, avec la contrainte, donne

$$\alpha'(x)=-\frac{\sin x}{x}$$

$$\beta'(x)=\frac{\cos x}{x}$$

On peut prendre (les intégrales convergent par le critère de Dirichlet pour $x>0$)

$$\alpha(x)=\int_x^{+\infty}\frac{\sin t}{t}\,dt$$

$$\beta(x)=-\int_x^{+\infty}\frac{\cos t}{t}\,dt$$

c'est-à-dire $f_1(t)=\frac{\sin t}{t}$ et $f_2(t)=-\frac{\cos t}{t}$.

**3.** Avec ces $\alpha,\beta$, en posant $t=x+s$ dans les intégrales :

$$y(x)=\int_0^{+\infty}\frac{\cos x\sin(x+s)-\sin x\cos(x+s)}{x+s}\,ds=\int_0^{+\infty}\frac{\sin s}{x+s}\,ds$$

$$\boxed{g(x)=\int_0^{+\infty}\frac{\sin t}{x+t}\,dt\text{ est solution de }(E)\text{ sur }]0,+\infty[}$$

### Q19
> [!INDICATION]
> Montrer d'abord que $g(x)\to0$ en $+\infty$ : intégrer par parties avec la primitive $-\cos t$ de $\sin t$, majorer par $2/x$.

> [!INDICATION]
> $L(f)$ et $g$ sont deux solutions de $(E)$ : leur différence est $a\cos+b\sin$. Les deux tendent vers 0 en $+\infty$ (Q17 pour $L(f)$), donc $a\cos x+b\sin x\to0$, ce qui force $a=b=0$ (évaluer en $2k\pi$ et en $\frac{\pi}{2}+2k\pi$).

#### Solution
Par intégration par parties :

$$g(x)=\left[-\frac{\cos t}{x+t}\right]_0^{+\infty}-\int_0^{+\infty}\frac{\cos t}{(x+t)^2}\,dt=\frac1x-\int_0^{+\infty}\frac{\cos t}{(x+t)^2}\,dt$$

donc

$$|g(x)|\le\frac1x+\int_0^{+\infty}\frac{dt}{(x+t)^2}=\frac2x\xrightarrow[x\to+\infty]{}0$$

D'autre part, $L(f)$ et $g$ sont deux solutions de $(E)$ sur $]0,+\infty[$, donc $L(f)-g=a\cos x+b\sin x$. Quand $x\to+\infty$, $L(f)(x)\to0$ (Q17) et $g(x)\to0$, donc $a\cos x+b\sin x\to0$ ; en évaluant en $x=2k\pi$ puis en $x=\frac{\pi}{2}+2k\pi$, on obtient $a=0$ puis $b=0$. Ainsi

$$\boxed{\forall x>0,\quad L(f)(x)=\int_0^{+\infty}\frac{\sin t}{x+t}\,dt}$$

### Q20
> [!INDICATION]
> Écrire la différence sous la forme $-x\int_0^{+\infty}\frac{\sin t}{t(x+t)}\,dt$, puis majorer : sur $[0,1]$ utiliser $|\sin t|\le t$, sur $[1,+\infty[$ utiliser $x+t\ge t$.

> [!INDICATION]
> Conclure avec $x\ln(1+1/x)\to0$ quand $x\to0^+$.

#### Solution
$$\int_0^{+\infty}\left(\frac{\sin t}{x+t}-\frac{\sin t}{t}\right)dt=-x\int_0^{+\infty}\frac{\sin t}{t(x+t)}\,dt$$

Or $|\sin t|\le t$ et $x+t\ge t$, donc

$$\left|\int_0^{+\infty}\frac{\sin t}{t(x+t)}\,dt\right|\le\int_0^1\frac{dt}{x+t}+\int_1^{+\infty}\frac{dt}{t^2}=\ln\!\left(1+\frac1x\right)+1$$

d'où

$$\left|\int_0^{+\infty}\left(\frac{\sin t}{x+t}-\frac{\sin t}{t}\right)dt\right|\le x\left(\ln\!\left(1+\frac1x\right)+1\right)\xrightarrow[x\to0^+]{}0$$

$$\boxed{\lim_{x\to0^+}\int_0^{+\infty}\frac{\sin t}{x+t}\,dt=\int_0^{+\infty}\frac{\sin t}{t}\,dt}$$

### Q21
> [!INDICATION]
> Chaîner : Q19–Q20 donnent $\lim_{x\to0^+}L(f)(x)=\int_0^{+\infty}\frac{\sin t}{t}\,dt$ ; Q16 donne la continuité de $L(f)$ en 0 ; calculer $L(f)(0)$ directement.

#### Solution
D'après Q19 et Q20, $\lim_{x\to0^+}L(f)(x)=\int_0^{+\infty}\frac{\sin t}{t}\,dt$. Or $L(f)$ est continue en $0$ (Q16), donc $\lim_{x\to0^+}L(f)(x)=L(f)(0)=\int_0^{+\infty}\frac{dt}{1+t^2}=\frac{\pi}{2}$. Ainsi

$$\boxed{\int_0^{+\infty}\frac{\sin t}{t}\,dt=\frac{\pi}{2}}$$

> [!METHODE]
> Le calcul de l'intégrale de Dirichlet par transformée de Laplace : résoudre l'EDO vérifiée par $L(f)$, identifier $L(f)$ à une intégrale de Dirichlet décalée, puis passer à la limite $x\to0^+$ par continuité. À retenir comme méthode générale.

#### Compléments de cours — Partie II du problème 2

**Critère de Dirichlet.** Si $g$ a une primitive bornée et $h$ est décroissante vers $0$, alors $\int_a^{+\infty}g(t)h(t)\,dt$ converge (Q15). **IBP avec primitive bornée** (Q14) : relie $\int f/t$ et $\int F/t^2$. **Transformée de Laplace** $L(f)(x)=\int_0^{+\infty}f(t)e^{-xt}\,dt$ : bien définie et continue sur $\mathbb{R}_+$ si $\int_0^{+\infty}|f|<+\infty$ (Q16, convergence dominée avec $|f|$) ; $C^\infty$ sur $]0,+\infty[$ et $L(f)(x)\to0$ en $+\infty$ si de plus $f$ est bornée (Q17, dérivation sous le signe somme dominée par $Mt^ke^{-at}$, et convergence dominée). **Variation des constantes** (Q18) : pour $y''+y=\frac1x$, la contrainte $\alpha'\cos+\beta'\sin=0$ donne $y''+y=-\alpha'\sin+\beta'\cos$.

## Problème 2 — Partie III : Phénomène de Gibbs

Dernière partie : on étudie la série de Fourier de la fonction créneau $f$ (impaire, $2\pi$-périodique, $f=1$ sur $]0,\pi[$) : $S_n(x)=\frac4\pi\sum_{k=0}^n\frac{\sin((2k+1)x)}{2k+1}$. On montre que $S_n$ s'exprime avec le **noyau de Dirichlet** (Q22), que $(S_n)$ converge simplement vers $f$ (Q25–Q26, grâce à Q21 et Riemann–Lebesgue), mais que le **premier maximum** de $S_n$ dépasse $f$ d'environ 18 % : c'est le phénomène de Gibbs (Q27–Q30). **Rappel de cours** : convergence dominée ; séries alternées (la somme est comprise entre deux sommes partielles consécutives) ; convergence normale d'une série de fonctions.

### Q22
> [!INDICATION]
> Dériver $S_n$ terme à terme : il apparaît $\sum_{k=0}^n\cos((2k+1)x)$.

> [!INDICATION]
> Sommer cette somme géométrique complexe (partie réelle de $\sum e^{i(2k+1)x}$) : on trouve $\frac{\sin(2(n+1)x)}{2\sin x}$. Intégrer ensuite entre 0 et $x$ (S_n(0)=0).

#### Solution
$$S_n'(x)=\frac4\pi\sum_{k=0}^n\cos\big((2k+1)x\big)$$

et l'identité $\sum_{k=0}^n\cos((2k+1)x)=\frac{\sin(2(n+1)x)}{2\sin x}$ (partie réelle de la somme géométrique $\sum_{k=0}^n e^{i(2k+1)x}$) donne

$$S_n'(x)=\frac{2}{\pi}\frac{\sin(2(n+1)x)}{\sin x}$$

Comme $S_n(0)=0$, on intègre :

$$\boxed{\forall n\in\mathbb{N},\ \forall x\in[0,\pi],\quad S_n(x)=\frac2\pi\int_0^x\frac{\sin(2(n+1)t)}{\sin t}\,dt}$$

### Q23
> [!INDICATION]
> Écrire l'identité géométrique finie $\sum_{k=0}^n(-t^2)^k=\frac{1-(-t^2)^{n+1}}{1+t^2}$, la réarranger, puis intégrer entre 0 et 1.

> [!INDICATION]
> Pour la série : majorer le reste $\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt\le\frac{1}{2n+3}$ et conclure.

#### Solution
L'identité géométrique finie s'écrit

$$\frac{1}{1+t^2}-\sum_{k=0}^n(-1)^k t^{2k}=\frac{(-1)^{n+1}t^{2n+2}}{1+t^2}$$

En intégrant entre $0$ et $1$ (avec $\int_0^1\frac{dt}{1+t^2}=\frac{\pi}{4}$ et $\int_0^1 t^{2k}\,dt=\frac{1}{2k+1}$) :

$$\boxed{\frac{\pi}{4}-\sum_{k=0}^n\frac{(-1)^k}{2k+1}=(-1)^{n+1}\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt}$$

Or $\left|\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt\right|\le\int_0^1 t^{2n+2}\,dt=\frac{1}{2n+3}\to0$, donc

$$\boxed{\sum_{k=0}^{+\infty}\frac{(-1)^k}{2k+1}=\frac{\pi}{4}}$$

> [!METHODE]
> $\frac{\pi}{4}=\arctan 1=\int_0^1\frac{dt}{1+t^2}$ et l'identité géométrique finie donnent la série de Leibniz sans passer par les séries alternées.

### Q24
> [!INDICATION]
> Évaluer $S_n$ en $\frac{\pi}{2}$ : $\sin((2k+1)\frac{\pi}{2})=(-1)^k$, puis utiliser Q23.

#### Solution
$$S_n\left(\frac{\pi}{2}\right)=\frac4\pi\sum_{k=0}^n\frac{(-1)^k}{2k+1}\xrightarrow[n\to\infty]{}\frac4\pi\cdot\frac{\pi}{4}$$

$$\boxed{\lim_{n\to\infty}S_n\left(\frac{\pi}{2}\right)=1}$$

### Q25
> [!INDICATION]
> Identité $S_n(\pi-x)=S_n(x)$ : utiliser $\sin((2k+1)(\pi-x))=\sin((2k+1)x)$.

> [!INDICATION]
> Pour la limite en $x\in]0,\frac{\pi}{2}]$ : dans Q22, écrire $\frac{1}{\sin t}=\frac1t+g(t)$ avec $g(t)=\frac{1}{\sin t}-\frac1t$ prolongée par 0 en 0 (continue) ; Riemann–Lebesgue (Q12) tue le terme en $g$, et le changement de variable $u=2(n+1)t$ + Q21 donnent la limite 1.

#### Solution
$\sin((2k+1)(\pi-x))=\sin((2k+1)x)$ (car $\cos((2k+1)\pi)=-1$), donc

$$S_n(\pi-x)=S_n(x)$$

Soit $x\in]0,\frac{\pi}{2}]$. D'après Q22,

$$S_n(x)=\frac2\pi\int_0^x\frac{\sin(2(n+1)t)}{t}\,dt+\frac2\pi\int_0^x\sin(2(n+1)t)\,g(t)\,dt$$

avec $g(t)=\frac{1}{\sin t}-\frac1t$ pour $t>0$ et $g(0)=0$ : $g$ est continue sur $[0,\pi]$. Le lemme de Riemann–Lebesgue (Q12, appliqué à $\psi(u)=\sin(2u)$) donne

$$\int_0^x\sin(2(n+1)t)\,g(t)\,dt\xrightarrow[n\to\infty]{}0$$

et par le changement de variable $u=2(n+1)t$,

$$\frac2\pi\int_0^x\frac{\sin(2(n+1)t)}{t}\,dt=\frac2\pi\int_0^{2(n+1)x}\frac{\sin u}{u}\,du\xrightarrow[n\to\infty]{}\frac2\pi\cdot\frac{\pi}{2}=1$$

(par Q21 et $2(n+1)x\to+\infty$). Donc

$$\boxed{\forall x\in]0,\tfrac{\pi}{2}],\quad\lim_{n\to\infty}S_n(x)=1}$$

> [!PIEGE]
> Le « $1/\sin t$ » seul n'est pas intégrable en 0 contre $\sin(2(n+1)t)$ au sens de Riemann–Lebesgue directement : c'est le retrait de $1/t$ (fonction $g$ continue) qui permet d'appliquer Q12.

### Q26
> [!INDICATION]
> Assembler : Q25 sur $]0,\frac{\pi}{2}]$ ; symétrie $S_n(\pi-x)=S_n(x)$ sur $]\frac{\pi}{2},\pi[$ ; valeurs en 0 et $\pi$ ; puis imparité et $2\pi$-périodicité de $S_n$ et $f$ pour tout $\mathbb{R}$.

#### Solution
Sur $]0,\frac{\pi}{2}]$, Q25 donne $S_n(x)\to1=f(x)$. Sur $]\frac{\pi}{2},\pi[$, on écrit $x=\pi-(\pi-x)$ avec $\pi-x\in]0,\frac{\pi}{2}[$, et Q25 donne $S_n(x)=S_n(\pi-x)\to1=f(x)$. En $0$ et $\pi$, $S_n=0=f$. Enfin $S_n$ et $f$ sont $2\pi$-périodiques et impaires, ce qui étend la convergence simple à $\mathbb{R}$ :

$$\boxed{S_n\xrightarrow[n\to\infty]{}f\ \text{simplement sur }\mathbb{R}}$$

### Q27
> [!INDICATION]
> Reconnaître dans la définition de $\varphi_n$ le quotient $\frac{\sin x}{2(n+1)\sin\frac{x}{2(n+1)}}$ ; utiliser $\frac{\sin u}{u}\to1$ avec $u=\frac{x}{2(n+1)}$.

#### Solution
Pour $x\in]0,\pi]$, quand $n\to\infty$, $2(n+1)\sin\frac{x}{2(n+1)}\to x$, donc

$$\varphi_n(x)=\frac{\sin x}{2(n+1)\sin\frac{x}{2(n+1)}}\xrightarrow[n\to\infty]{}\frac{\sin x}{x}=\varphi(x)$$

et $\varphi_n(0)=1=\varphi(0)$. Ainsi

$$\boxed{\varphi_n\xrightarrow[n\to\infty]{}\varphi\ \text{simplement sur }[0,\pi]}$$

### Q28
> [!INDICATION]
> Montrer d'abord que $\varphi$ est continue sur $[0,\pi]$ (prolongement par 1 en 0).

> [!INDICATION]
> Dans Q22 au point $x_n=\frac{\pi}{2(n+1)}$, faire le changement de variable $x=2(n+1)t$ : il apparaît exactement $\int_0^\pi\varphi_n(x)\,dx$. Majorer $|\varphi_n|\le\frac{\pi}{2}$ (via $\sin u\ge\frac{2u}{\pi}$ sur $[0,\frac{\pi}{2}]$) et conclure par convergence dominée. Pour la seconde limite, utiliser $f(x_n)=1$ et Q21 ($1=\frac2\pi\int_0^{+\infty}\frac{\sin x}{x}\,dx$).

#### Solution
$\varphi(x)=\frac{\sin x}{x}$ pour $x>0$ et $\varphi(0)=1$ est continue sur $[0,\pi]$ (a fortiori sur $[0,\frac{\pi}{2}]$). D'après Q22 au point $x_n=\frac{\pi}{2(n+1)}$, par le changement de variable $x=2(n+1)t$ :

$$S_n\left(\frac{\pi}{2(n+1)}\right)=\frac2\pi\int_0^{\pi}\frac{\sin x}{2(n+1)\sin\frac{x}{2(n+1)}}\,dx=\frac2\pi\int_0^\pi\varphi_n(x)\,dx$$

Pour $x\in[0,\pi]$, $u=\frac{x}{2(n+1)}\in[0,\frac{\pi}{2}]$ et $\sin u\ge\frac{2u}{\pi}$, donc

$$|\varphi_n(x)|=\frac{\sin x}{2(n+1)\sin u}\le\frac{x}{\frac{2x}{\pi}}=\frac{\pi}{2}$$

Par convergence dominée (Q27 + borne uniforme) :

$$\boxed{\lim_{n\to\infty}S_n\left(\frac{\pi}{2(n+1)}\right)=\frac2\pi\int_0^\pi\frac{\sin x}{x}\,dx}$$

Pour $n$ assez grand, $x_n\in]0,\pi[$ donc $f(x_n)=1$, et Q21 donne $1=\frac2\pi\int_0^{+\infty}\frac{\sin x}{x}\,dx$, d'où

$$\boxed{\lim_{n\to\infty}\left[f\left(\frac{\pi}{2(n+1)}\right)-S_n\left(\frac{\pi}{2(n+1)}\right)\right]=\frac2\pi\int_\pi^{+\infty}\frac{\sin x}{x}\,dx}$$

> [!METHODE]
> Le point $x_n=\frac{\pi}{2(n+1)}$ est (au signe près) le premier maximum de $S_n$ : c'est là que le dépassement de Gibbs se lit. La convergence dominée a besoin d'une **borne uniforme** en $n$ : ici $|\varphi_n|\le\frac{\pi}{2}$.

### Q29
> [!INDICATION]
> Développer $\sin x$ en série entière, diviser par $x$, intégrer terme à terme sur $[0,\pi]$ (convergence normale).

> [!INDICATION]
> Pour la seconde égalité : reprendre Q28 et remplacer $\int_0^\pi\frac{\sin x}{x}\,dx$ par sa série.

#### Solution
La série $\frac{\sin x}{x}=\sum_{n=0}^{+\infty}\frac{(-1)^n x^{2n}}{(2n+1)!}$ converge normalement sur $[0,\pi]$ (car $\sum\frac{\pi^{2n}}{(2n+1)!}<+\infty$), donc on intègre terme à terme :

$$\boxed{\int_0^\pi\frac{\sin x}{x}\,dx=\sum_{n=0}^{+\infty}\frac{(-1)^n\pi^{2n+1}}{(2n+1)(2n+1)!}}$$

D'après Q28, $\lim_n\left[S_n(x_n)-f(x_n)\right]=\frac2\pi\int_0^\pi\frac{\sin x}{x}\,dx-1$, c'est-à-dire

$$\boxed{\lim_{n\to\infty}\left[S_n\left(\frac{\pi}{2(n+1)}\right)-f\left(\frac{\pi}{2(n+1)}\right)\right]=2\sum_{n=0}^{+\infty}\frac{(-1)^n\pi^{2n}}{(2n+1)(2n+1)!}-1}$$

### Q30
> [!INDICATION]
> Poser $a_n=\frac{\pi^{2n}}{(2n+1)(2n+1)!}$ : montrer que $(a_n)$ décroît vers 0, donc la série alternée $\sum(-1)^n a_n$ a une somme $A$ **minorée par sa somme partielle d'ordre 3** (comparer la série infinie et la somme finie jusqu'à 3).

> [!INDICATION]
> Calculer cette somme partielle d'ordre 3 (valeurs approchées de $\pi^2,\pi^4,\pi^6$) pour obtenir $2A-1>0{,}17$. Conclure par l'absurde : si la convergence était uniforme sur $]0,\frac{\pi}{2}[$, le sup de $|S_n-f|$ tendrait vers 0, contredit par l'évaluation en $x_n=\frac{\pi}{2(n+1)}$.

#### Solution
Posons $a_n=\frac{\pi^{2n}}{(2n+1)(2n+1)!}$ et $A=\sum_{n=0}^{+\infty}(-1)^n a_n$. La suite $(a_n)$ est positive, décroissante — car $\frac{a_{n+1}}{a_n}=\frac{\pi^2(2n+1)}{(2n+3)^2(2n+2)}<1$ — et tend vers $0$ : la série est alternée, donc sa somme $A$ est comprise entre deux sommes partielles consécutives ; en particulier la somme partielle d'ordre 3 minore la somme :

$$A>\sum_{n=0}^{3}\frac{(-1)^n\pi^{2n}}{(2n+1)(2n+1)!}=1-\frac{\pi^2}{18}+\frac{\pi^4}{600}-\frac{\pi^6}{35280}\approx 0{,}5868$$

D'après Q29, la limite cherchée vaut $2A-1$, donc

$$\boxed{\lim_{n\to\infty}\left[S_n\left(\frac{\pi}{2(n+1)}\right)-f\left(\frac{\pi}{2(n+1)}\right)\right]=2A-1>2\times0{,}5868-1\approx0{,}1736>0{,}17}$$

Si $(S_n)$ convergeait uniformément vers $f$ sur $]0,\frac{\pi}{2}[$, on aurait $\sup_{]0,\pi/2[}|S_n-f|\to0$ ; mais au point $x_n=\frac{\pi}{2(n+1)}\in]0,\frac{\pi}{2}[$, $|S_n(x_n)-f(x_n)|\to2A-1>0{,}17>0$, contradiction. Donc

$$\boxed{(S_n)\text{ ne converge pas uniformément vers }f\text{ sur }]0,\tfrac{\pi}{2}[}$$

> [!METHODE]
> Pour minorer une série alternée $\sum(-1)^n a_n$ à termes décroissants : la somme est toujours comprise entre deux sommes partielles consécutives ; les sommes d'ordre impair minorent. C'est le ressort du 0,17.

> [!JURY]
> La non-uniformité se prouve par l'absurde via un point bien choisi ($x_n\to0$ mais $|S_n(x_n)-f(x_n)|$ ne tend pas vers 0) : c'est le schéma général « convergence simple + limite non uniforme en un point d'accumulation ».

#### Compléments de cours — Partie III du problème 2

**Série de Fourier de la fonction créneau.** $f$ impaire $2\pi$-périodique, $f=1$ sur $]0,\pi[$ a pour série de Fourier $\frac4\pi\sum_{k=0}^{+\infty}\frac{\sin((2k+1)x)}{2k+1}$ ; les sommes partielles $S_n$ s'écrivent avec le noyau de Dirichlet $S_n(x)=\frac2\pi\int_0^x\frac{\sin(2(n+1)t)}{\sin t}\,dt$ (Q22). **Convergence simple** vers $f$ (Q25–Q26, via Riemann–Lebesgue et $\int_0^{+\infty}\frac{\sin u}{u}\,du=\frac{\pi}{2}$). **Phénomène de Gibbs** : au premier maximum $x_n=\frac{\pi}{2(n+1)}$, $S_n(x_n)\to\frac2\pi\int_0^\pi\frac{\sin x}{x}\,dx=\frac2\pi\operatorname{Si}(\pi)\approx1{,}179$, soit un dépassement d'environ $0{,}179>0{,}17$ (Q27–Q30) ; la convergence n'est donc pas uniforme au voisinage de 0. **Séries alternées** : si $a_n\downarrow0$, la somme de $\sum(-1)^n a_n$ est comprise entre deux sommes partielles consécutives (Q30). **Convergence dominée** : pour passer la limite dans $\int_0^\pi\varphi_n$, il faut une domination uniforme, ici $|\varphi_n|\le\frac{\pi}{2}$ (Q28).

## Bilan

**Méthodes à retenir** :

- **Algèbre (problème 1)** : spectre d'une matrice antisymétrique réelle = imaginaire pur (Q5, produit hermitien calculé deux fois) ; transformation de Cayley $A\mapsto(I_n+A)^{-1}(I_n-A)$ entre matrices antisymétriques et $SO(n)$ (Q6–Q8), la commutation des polynômes en $A$ fait tout ; en dimension 3, $A=-\tan\frac{\theta}{2}\Omega_u$ (Q9) ; en dimension 2, $t=\tan\frac{\theta}{2}$ (Q2–Q3).
- **Riemann–Lebesgue (Q10–Q13)** : IBP pour $C^1$, primitive périodique bornée, Weierstrass + densité pour les continues, découpage pour les continues par morceaux ; $\int f\sin^2(nt)\to\frac12\int f$.
- **Intégrale de Dirichlet (Q14–Q21)** : IBP avec $F$ bornée ; critère de Dirichlet ; transformée de Laplace (convergence dominée, dérivation sous le signe somme, limite en $+\infty$) ; EDO $y''+y=1/x$ résolue par variation des constantes ; continuité en 0 pour conclure $\int_0^{+\infty}\frac{\sin t}{t}\,dt=\frac{\pi}{2}$.
- **Gibbs (Q22–Q30)** : noyau de Dirichlet, convergence simple via Riemann–Lebesgue + Dirichlet, premier maximum $S_n(\frac{\pi}{2(n+1)})=\frac2\pi\int_0^\pi\varphi_n$ avec convergence dominée ($|\varphi_n|\le\frac{\pi}{2}$), limite $\frac2\pi\operatorname{Si}(\pi)\approx1{,}179$, dépassement $>0{,}17$ par série alternée, non-uniformité par l'absurde.

**Pré-requis à revoir** : réduction des matrices antisymétriques, groupe orthogonal et déterminant, intégration par parties et critères de convergence des intégrales généralisées, théorèmes de convergence dominée et de dérivation sous le signe somme, variation des constantes, séries de Fourier (noyau de Dirichlet) et séries alternées.

**Questions classiques transposables à d'autres sujets** : Q2–Q3 (Cayley en dimension 2), Q5–Q8 (Cayley en dimension $n$), Q10–Q12 (Riemann–Lebesgue), Q14–Q15 (IBP et Dirichlet), Q16–Q17 (transformée de Laplace), Q18 (variation des constantes), Q21 ($\int\sin t/t=\pi/2$), Q22 (noyau de Dirichlet), Q23 (série de Leibniz), Q25–Q26 (convergence simple des séries de Fourier), Q28 (convergence dominée), Q30 (série alternée et non-uniformité).
