# Centrale-Supélec MP — Maths 2 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de quatre heures, calculatrice autorisée, comporte 37 questions. Les trois premières parties relient un produit de cosinus, l'écriture binaire des entiers et la loi d'une somme de bits indépendants. La quatrième partie passe des grilles dyadiques à l'intégrale sur $[0,1]$. La dernière utilise les développements binaires infinis pour établir la non-dénombrabilité de $[0,1[$.

## Partie I — Fonction caractéristique

### Q1
#### Solution

Les variables $Z_k=e^{it\varepsilon_k/2^k}$ sont mutuellement indépendantes, car chacune est fonction de la seule variable $\varepsilon_k$. Elles sont d'image finie, et la moyenne des deux valeurs équiprobables de $Z_k$ est $\cos(t/2^k)$. Comme $e^{itX_n}=\prod_{k=1}^n Z_k$, la factorisation de l'espérance donne
$$\boxed{\Phi_{X_n}(t)=\prod_{k=1}^n\cos(t/2^k)}.$$

### Q2
#### Solution

En itérant $\sin(2u)=2\sin u\cos u$ aux arguments $t/2,\ldots,t/2^n$, on obtient
$$\sin t=2^n\sin(t/2^n)\prod_{k=1}^n\cos(t/2^k).$$
Ainsi, pour tout réel $t$,
$$\boxed{\sin(t/2^n)\Phi_{X_n}(t)=2^{-n}\sin t}.$$

### Q3
#### Solution

Pour $t\ne0$ fixé, on a $0<|t|/2^n<\pi$ à partir d'un certain rang. On peut alors écrire
$$\Phi_{X_n}(t)=\frac{\sin t}{2^n\sin(t/2^n)}.$$
Le dénominateur tend vers $t$ car $\sin u\sim u$ en zéro. Pour $t=0$, tous les facteurs de Q1 valent $1$. On a donc la convergence simple sur $\mathbb R$ :
$$\boxed{\lim_{n\to\infty}\Phi_{X_n}(t)=\operatorname{sinc}t}.$$

### Q4
#### Solution

Le quotient $t\mapsto \sin(t)/t$ est continu sur $\mathbb R\setminus\{0\}$. Sa limite en zéro vaut $1$, valeur de $\operatorname{sinc}$ en zéro. **La fonction limite est continue sur $\mathbb R$.**

### Q5
#### Solution

Chaque vecteur de signes de $\{-1,1\}^n$ a pour probabilité $2^{-n}$ par indépendance. L'opposition permute ces vecteurs ; le vecteur $(\varepsilon_1,\ldots,\varepsilon_n)$ a donc même loi que son opposé. En appliquant la même somme pondérée aux deux vecteurs, on obtient
$$\boxed{X_n\ \text{et}\ -X_n\ \text{ont même loi}}.$$

### Q6
#### Solution

La fonction $x\mapsto\sin(tx)$ est impaire. Par Q5, son espérance en $X_n$ est égale à son opposée, donc nulle. La formule d'Euler donne alors $\varphi_n(t)=\Phi_{X_n}(t)$. Par Q3,
$$\boxed{\forall t\in\mathbb R,\qquad \lim_{n\to\infty}\varphi_n(t)=\operatorname{sinc}t}.$$

### Q7
#### Solution

Posons $t_n=2^{n+1}\pi$. Pour $1\le k\le n$, l'angle $t_n/2^k$ est multiple de $2\pi$. Ainsi $\varphi_n(t_n)=1$, tandis que $\operatorname{sinc}t_n=0$. Il s'ensuit que
$$\sup_{t\in\mathbb R}|\varphi_n(t)-\operatorname{sinc}t|\ge1.$$
**La convergence n'est pas uniforme sur $\mathbb R$.**

## Partie II — Écriture binaire

### Q8
#### Solution

Pour tout mot $(x_1,\ldots,x_n)\in\{0,1\}^n$, la somme définissant $\Phi_n$ est un entier positif ou nul, majoré par $\sum_{j=1}^n2^{n-j}=2^n-1$. Ainsi
$$\boxed{\operatorname{Im}\Phi_n\subseteq\{0,\ldots,2^n-1\}}.$$

### Q9
#### Solution

En faisant parcourir $\{0,1\}^n$ à l'argument de $\Phi_n$, on obtient exactement les sommes définissant $A_n$. Donc
$$\boxed{\operatorname{Im}\Phi_n=A_n}.$$

### Q10
#### Solution

Pour $n=1$, les chiffres $0$ et $1$ ont pour images $0$ et $1$. Supposons tout entier de $0$ à $2^n-1$ atteint par $\Phi_n$. Soit $k\in\{0,\ldots,2^{n+1}-1\}$. Écrivons $k=2q+r$ avec $r\in\{0,1\}$. Alors $0\le q\le 2^n-1$ : il existe un mot $w$ de longueur $n$ d'image $q$. En lui adjoignant $r$ à droite, on obtient
$$\Phi_{n+1}(w,r)=2q+r.$$
L'hérédité est établie. Par récurrence,
$$\boxed{\{0,\ldots,2^n-1\}\subseteq\operatorname{Im}\Phi_n\quad(n\ge1)}.$$

### Q11
#### Solution

D'après Q10, $\Phi_n$ est surjective. Son domaine et son ensemble d'arrivée sont finis, de même cardinal $2^n$. **L'application $\Phi_n$ est donc bijective.**

### Q12
#### Solution

Ajouter un zéro à droite d'un mot ne change pas la somme $\sum_{j=1}^n x_j/2^j$. Ainsi $D_n\subseteq D_{n+1}$. Le maximum de $D_n$, atteint pour le mot tout à $1$, vaut $1-2^{-n}$. Ces maxima étant strictement croissants, les inclusions sont strictes. De plus, chaque élément de $D_n$ est positif ou nul et strictement inférieur à $1$. Donc
$$\boxed{D_n\subsetneq D_{n+1}},\qquad \boxed{D\subseteq[0,1[}.$$

### Q13
#### Solution

On applique l'encadrement de la partie entière à $2^nx$ et on divise par $2^n>0$. Il vient, pour tout $x\in\mathbb R$ et tout $n\in\mathbb N$,
$$\boxed{\pi_n(x)\le x<\pi_n(x)+2^{-n}}.$$

### Q14
#### Solution

Par définition, $d_j(x)/2^j=\pi_j(x)-\pi_{j-1}(x)$. La somme de ces différences vaut $\pi_k(x)-\pi_0(x)$. Or $\pi_0(x)=\lfloor x\rfloor=0$ pour $x\in[0,1[$. D'où
$$\boxed{\pi_k(x)=\sum_{j=1}^k\frac{d_j(x)}{2^j}}.$$
L'égalité vaut aussi pour $k=0$, avec la somme vide.

### Q15
#### Solution

Écrivons $2^{j-1}x=m+r$, où $m$ est entier et $0\le r<1$. On a
$$\begin{aligned}
d_j(x)&=\lfloor2^jx\rfloor-2\lfloor2^{j-1}x\rfloor\\
&=\lfloor2r\rfloor .
\end{aligned}$$
Comme $0\le2r<2$, on obtient $\boxed{d_j(x)\in\{0,1\}}$, pour tout réel $x$.

### Q16
#### Solution

Multiplier par $2^n$ les sommes définissant $D_n$ donne exactement $A_n$. D'après Q8 à Q10, ce dernier ensemble est $\{0,\ldots,2^n-1\}$. Ainsi
$$\boxed{x\in D_n\iff 2^nx\in\{0,\ldots,2^n-1\}}.$$

### Q17
#### Solution

L'application $\Psi_n$ est la composée de $\Phi_n$ et de $k\mapsto k/2^n$. La première est bijective par Q11, la seconde est bijective de $\{0,\ldots,2^n-1\}$ sur $D_n$ par Q16. **L'application $\Psi_n$ est bijective.**

### Q18
#### Solution

Si $k\ge n$, alors $2^kx$ est entier, donc $\pi_k(x)=x$. Si $0\le k<n$, posons $s_k=\sum_{j=1}^kx_j/2^j$. Le nombre $2^ks_k$ est entier et
$$0\le x-s_k\le 2^{-k}-2^{-n}<2^{-k},$$
par sommation des poids de rangs $k+1$ à $n$. Ainsi $\lfloor2^kx\rfloor=2^ks_k$. Dans tous les cas,
$$\boxed{\pi_k(x)=\sum_{j=1}^{\min(n,k)}\frac{x_j}{2^j}}.$$

## Partie III — Développement dyadique, loi et décomposition

### Q19
#### Solution

Les $U_k$ valent $0$ ou $1$ presque sûrement. Donc $Y_n\in D_n$ presque sûrement ; l'inclusion de Q12 donne
$$\boxed{\mathbb P(Y_n\in[0,1[)=1}.$$

### Q20
#### Solution

Posons $x=k/2^n\in D_n$. Chaque mot de $n$ bits a pour probabilité $2^{-n}$ par indépendance. Par Q17, chacun des points $j/2^n$ pour $0\le j\le k$ correspond à un seul mot. En sommant les probabilités de ces $k+1$ événements disjoints, on trouve
$$\boxed{F_n(x)=\frac{k+1}{2^n}=x+2^{-n}}.$$

### Q21
#### Solution

Avec $x=k/2^n$, il y a exactement $k$ points de $D_n$ strictement inférieurs à $x$, y compris pour $k=0$ où il n'y en a aucun. Le même décompte donne
$$\boxed{G_n(x)=\frac{k}{2^n}=x}.$$

### Q22
#### Solution

Pour tout $x\in D_n$, la différence $F_n(x)-G_n(x)$ vaut $\mathbb P(Y_n=x)$, donc $2^{-n}$ par Q20 et Q21. Ces $2^n$ masses totalisent $1$. **La loi de $Y_n$ est la loi uniforme sur $D_n$.**

### Q23
#### Solution

Sur l'événement $X_n\in D_n$, posons $(V_1,\ldots,V_n)=\Psi_n^{-1}(X_n)$, ce qui définit des variables mesurables car $D_n$ est fini. On peut les fixer à zéro sur le complémentaire, de probabilité nulle. Par construction,
$$\boxed{X_n=\sum_{k=1}^n\frac{V_k}{2^k}}$$
sur cet événement, donc partout si $X_n$ est à valeurs dans $D_n$, et presque sûrement si seule sa loi est spécifiée.

Chaque mot a pour probabilité $2^{-n}$, probabilité de son unique point image par $\Psi_n$. Fixer $m$ coordonnées distinctes laisse $2^{n-m}$ mots possibles, de probabilité totale $2^{-m}$. Pour $m=1$, cela donne les marginales de Bernoulli de paramètre $1/2$ ; pour tout $m$, c'est le produit des probabilités marginales prescrites. **Les $V_k$ sont mutuellement indépendantes.**

## Partie IV — Développement dyadique, étude asymptotique

### Q24
#### Solution

Puisque $Y_{n+1}-Y_n=U_{n+1}/2^{n+1}\ge0$ presque sûrement, l'événement $\{Y_{n+1}\le x\}$ est inclus, à un événement négligeable près, dans $\{Y_n\le x\}$. La même inclusion vaut pour les inégalités strictes. Ainsi, **pour tout $x$ fixé, les deux suites sont décroissantes au sens large**.

### Q25
#### Solution

Pour chaque $x\in\mathbb R$, les deux suites de Q24 sont décroissantes et minorées par $0$. Elles convergent donc. **Les suites de fonctions $(F_n)$ et $(G_n)$ convergent simplement sur $\mathbb R$.**

### Q26
#### Solution

Pour $x\in D$, il existe $m$ tel que $x\in D_m$, puis $x\in D_n$ pour tout $n\ge m$ par Q12. On a alors $F_n(x)=x+2^{-n}$ et $G_n(x)=x$. Pour $x=1$, les deux probabilités valent $1$ d'après Q19. Ainsi, pour $x\in D\cup\{1\}$,
$$\boxed{\lim_{n\to\infty}F_n(x)=\lim_{n\to\infty}G_n(x)=x}.$$

### Q27
#### Solution

Pour $0\le x<1$, posons $q=\pi_n(x)\in D_n$. Il n'y a aucun point de $D_n$ dans $]q,x]$, donc $F_n(x)=F_n(q)$. Par croissance de $G_n$ en son argument et par Q20–Q21,
$$q\le G_n(x)\le F_n(x)=q+2^{-n}.$$
Comme $\pi_n(x)\to x$ par Q13, et que $1$ a été traité en Q26, on obtient
$$\boxed{\forall x\in[0,1],\qquad F_n(x)\longrightarrow x,\quad G_n(x)\longrightarrow x}.$$

### Q28
#### Solution

Notons $a=\inf I$ et $b=\sup I$. Si $a<b$, alors $]a,b[\subseteq I\subseteq[a,b]$. Par conséquent,
$$G_n(b)-F_n(a)\le\mathbb P(Y_n\in I)\le F_n(b)-G_n(a).$$
Les deux bornes tendent vers $b-a$ par Q27. Si $a=b$, l'intervalle non vide est $\{a\}$ et sa probabilité est $F_n(a)-G_n(a)$, qui tend vers zéro. Ainsi
$$\boxed{\lim_{n\to\infty}\mathbb P(Y_n\in I)=\ell(I)}.$$

### Q29
#### Solution

Soit $\eta>0$. Par uniforme continuité de $f$, il existe une partition finie de $[0,1]$ en intervalles $I_j$ sur chacun desquels l'oscillation de $f$ est au plus $\eta$. Choisissons $u_j\in I_j$ et posons $s=f(u_j)$ sur $I_j$. Par Q28 et par linéarité,
$$\mathbb E(s(Y_n))\longrightarrow\sum_j f(u_j)\ell(I_j)=\int_0^1s(u)\,du.$$
Remplacer $s$ par $f$ modifie l'espérance et l'intégrale d'au plus $\eta$ chacune. L'écart limite supérieur entre l'espérance de $f(Y_n)$ et l'intégrale de $f$, en valeur absolue, est donc au plus $2\eta$. Comme $\eta$ est arbitraire,
$$\boxed{\lim_{n\to\infty}\mathbb E(f(Y_n))=\int_0^1 f(u)\,du}.$$

### Q30
#### Solution

Les variables $2U_k-1$ ont la même loi jointe que les signes $\varepsilon_k$. Il en résulte que $X_n$ de la partie I a même loi que $2Y_n-1+2^{-n}$. Le cosinus étant $1$-lipschitzien,
$$\left|\varphi_n(t)-\mathbb E\bigl(\cos(t(2Y_n-1))\bigr)\right|\le |t|2^{-n}.$$
À $t$ fixé, Q29 appliquée à $u\mapsto\cos(t(2u-1))$ donne pour limite $\int_0^1\cos(t(2u-1))\,du$. Cette intégrale vaut $\sin(t)/t$ pour $t\ne0$ et $1$ pour $t=0$. On retrouve
$$\boxed{\varphi_n(t)\longrightarrow\operatorname{sinc}t}.$$

### Q31
#### Solution

Sur $]0,1[$, le quotient $(t-1)/\ln t$ est continu. Il tend vers $0$ en $0$ et vers $1$ en $1$, donc son intégrale existe. Pour $0<t<1$, Q29 appliquée à $u\mapsto t^u$ donne
$$\mathbb E(t^{Y_n})\longrightarrow \int_0^1 t^u\,du=\frac{t-1}{\ln t}.$$
Les fonctions de $t$ à gauche sont continues sur $]0,1[$ et comprises entre $0$ et $1$. Par convergence dominée, leurs intégrales convergent vers l'intégrale cherchée. Or l'espérance est une somme finie et $\int_0^1t^u\,dt=1/(1+u)$ pour $u\ge0$, d'où
$$\int_0^1\mathbb E(t^{Y_n})\,dt=\mathbb E\left(\frac1{1+Y_n}\right).$$
Une nouvelle application de Q29 donne pour limite $\int_0^1du/(1+u)$. Ainsi
$$\boxed{\int_0^1\frac{t-1}{\ln t}\,dt=\ln 2}.$$

## Partie V — Dénombrabilité

### Q32
#### Solution

L'ensemble $D$ est une réunion dénombrable d'ensembles finis ; il est donc au plus dénombrable. Il est infini car il contient tous les $2^{-n}$ pour $n\ge1$, deux à deux distincts. **L'ensemble $D$ est dénombrable.**

### Q33
#### Solution

Si $f$ était surjective, la partie $A=\{x\in\mathbb N:x\notin f(x)\}$ aurait un antécédent $a$. La définition de $A$ donnerait $a\in A\iff a\notin f(a)$. Comme $f(a)=A$, cela équivaudrait à $a\in A\iff a\notin A$, contradiction. **Il n'existe même pas de surjection de $\mathbb N$ sur $\mathcal P(\mathbb N)$.**

### Q34
#### Solution

À une suite $u\in\{0,1\}^{\mathbb N}$, associons la partie $B(u)=\{n\in\mathbb N:u_n=1\}$. Son indicatrice est $u$. Réciproquement, $B(\mathbf 1_A)=A$ pour toute partie $A$. **L'application $\Phi$ est bijective, d'inverse $B$.**

### Q35
#### Solution

Les termes sont positifs ou nuls et majorés par ceux de la série $\sum_{n\ge0}2^{-(n+1)}$, de somme $1$. Donc $\Psi$ est bien définie à valeurs dans $[0,1]$. Pour $x\in[0,1[$, prenons $u_n=d_{n+1}(x)$. Ce sont des bits par Q15 ; la somme de leurs $m$ premiers termes pondérés vaut $\pi_m(x)$ par Q14 et tend vers $x$ par Q13. Le réel $1$ est atteint par la suite constante égale à $1$.

Les deux suites $(1,0,0,\ldots)$ et $(0,1,1,\ldots)$ ont pour même image $1/2$. Ainsi **$\Psi$ est surjective mais non injective**.

### Q36
#### Solution

Classons les écritures de même somme. Si deux suites distinctes $u,v$ ont même image, soit $p$ leur premier rang de désaccord ; supposons $u_p=1$ et $v_p=0$. Alors
$$2^{-(p+1)}=\sum_{j>p}(v_j-u_j)2^{-(j+1)}.$$
Le majorant de droite obtenu en remplaçant tous les $v_j-u_j$ par $1$ vaut exactement $2^{-(p+1)}$. L'égalité impose donc $v_j=1$ et $u_j=0$ pour tout $j>p$.

Tout $y\in D^\star$ possède une écriture finie prolongée par des zéros. En remplaçant son dernier $1$ par $0$, puis tous les chiffres suivants par $1$, on obtient une seconde écriture de $y$. Le critère précédent impose ce dernier $1$ comme seul rang de désaccord possible avec l'écriture finie : il n'y a pas de troisième écriture. Hors de $D^\star$, il ne peut y avoir de double écriture, puisque celle terminée par des zéros dans un tel couple représenterait un élément de $D^\star$. En particulier, $0$ et $1$ sont représentés respectivement par les seules suites tout à $0$ et tout à $1$.

Les trois branches de $\Lambda$ sont donc définies sur des classes disjointes et exhaustives. En notant $y=\Psi(u)$ :

- la première branche conserve $y$ et atteint une fois chaque point de $[0,1[\setminus D^\star$ ;
- sur les suites stationnaires à $1$, $y$ parcourt une fois $D^\star\cup\{1\}$ ; la valeur $y/2$ parcourt une fois $D\cap]0,1/2]$ ;
- sur les suites stationnaires à $0$ autres que la suite nulle, $y$ parcourt une fois $D^\star$ ; la valeur $(1+y)/2$ parcourt une fois $D\cap]1/2,1[$.

Les deux dernières correspondances sur les valeurs ont pour inverses respectifs $z\mapsto 2z$ et $z\mapsto 2z-1$, qui redonnent bien les dyadiques indiqués. Les trois images partitionnent $[0,1[$. **L'application $\Lambda$ est bijective.**

### Q37
#### Solution

Par Q34 et Q36, $\Lambda\circ\Phi$ est une bijection de $\mathcal P(\mathbb N)$ sur $[0,1[$. Si cet intervalle était dénombrable, on en déduirait une bijection de $\mathbb N$ sur $\mathcal P(\mathbb N)$, en contradiction avec Q33. Ainsi
$$\boxed{[0,1[\ \text{n'est pas dénombrable}}.$$

## Bilan

Un mot de $n$ bits indépendants et équitables code un point uniforme de la grille $D_n$. Les moyennes sur ces grilles convergent vers l'intégrale sur $[0,1]$, ce qui redonne notamment la limite en sinus cardinal. Pour les suites infinies de bits, les seules doubles écritures sont celles des dyadiques strictement compris entre $0$ et $1$ ; leur séparation fournit la bijection finale.
