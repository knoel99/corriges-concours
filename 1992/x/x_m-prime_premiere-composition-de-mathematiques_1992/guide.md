# X M prime — Première composition de mathématiques 1992 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures. Elle suit une même somme trigonométrique depuis ses premières estimations jusqu’à l’étude détaillée de sa singularité en $0$.

- La partie I (Q1 à Q3) introduit la sommation par parties et les estimations uniformes loin de $0$. Elle montre aussi comment récupérer un coefficient en intégrant la somme contre un sinus.
- La partie II (Q4 et Q5) cherche une condition portant uniquement sur les coefficients pour obtenir la convergence uniforme jusque sur le bord $x=0$.
- La partie III (Q6 à Q8) traite la convergence de l’intégrale impropre. La majoration de $|f|$ se fait par intervalles. La réciproque relie une intégrale partielle à une somme de coefficients.
- La partie IV (Q9 à Q11) établit une formule de sommes de Riemann sur un intervalle non borné. Elle l’applique à une série dont la somme possède une singularité logarithmique.

Les Q1 à Q3 et la Q7 donnent des points d’entrée accessibles. En temps limité, rédige soigneusement l’estimation de Q2, qui sert plusieurs fois, puis réserve du temps aux Q8 et Q10. Elles demandent de relier plusieurs estimations et forment le passage vers l’exemple final. Pour travailler avec ce corrigé, cherche chaque sous-question, ouvre une indication en cas de blocage, puis reprends le calcul avant de lire la solution.

## Partie I

Pour $n\ge 1$, on reprend les notations de l’énoncé.

$$E_n(x)=\sum_{k=1}^n\sin(kx).$$

$$A_n(x)=\sum_{k=1}^n(b_k-b_{k+1})E_k(x).$$

$$f_n(x)=\sum_{k=1}^n b_k\sin(kx).$$

**Rappels de cours.** Si $U_k=\sum_{j=1}^k u_j$ et $U_0=0$, écrire $u_k=U_k-U_{k-1}$ puis regrouper la somme $\sum a_k u_k$ constitue une sommation par parties. La méthode est particulièrement efficace pour $a_k$ décroissant et $U_k$ borné. Une limite uniforme de fonctions continues est continue. Sur un segment, la convergence uniforme permet aussi d’intégrer terme à terme.

### Q1

> [!INDICATION]
> En a), transforme le produit de sinus en différence de cosinus. Quels arguments reviennent en passant de $k$ à $k+1$ ?

> [!INDICATION]
> En b) et c), exprime le sinus à partir de deux sommes partielles consécutives. Pour majorer ensuite les termes, repère le signe des différences de coefficients.

#### Solution

**a)** L’identité produit-somme donne

$$2\sin(x/2)\sin(kx)=\cos((k-\tfrac12)x)-\cos((k+\tfrac12)x).$$

En sommant de $1$ à $n$, il reste

$$\boxed{2\sin(x/2)E_n(x)=\cos(x/2)-\cos((n+\tfrac12)x).}$$

**b)** Posons $E_0=0$. En remplaçant $\sin(kx)$ par $E_k(x)-E_{k-1}(x)$ et en décalant l’indice de la seconde somme, on obtient

$$f_n(x)=b_nE_n(x)+\sum_{k=1}^{n-1}(b_k-b_{k+1})E_k(x).$$

Le terme de rang $n$ dans $A_n$ vaut $(b_n-b_{n+1})E_n(x)$, d’où

$$\boxed{f_n(x)=A_n(x)+b_{n+1}E_n(x).}$$

**c)** D’après **a)**, $\sin(x/2)|E_k(x)|\le 1$ sur $[0,\pi]$. Les différences $b_k-b_{k+1}$ étant positives ou nulles, l’inégalité triangulaire et le télescopage de ces différences donnent, pour $n<p$,

$$\boxed{\sin(x/2)|A_n(x)|\le b_1-b_{n+1}.}$$

$$\boxed{\sin(x/2)|A_p(x)-A_n(x)|\le b_{n+1}-b_{p+1}.}$$

Puis **b)** donne

$$\sin(x/2)|f_p(x)-f_n(x)|\le b_{n+1}-b_{p+1}+b_{p+1}+b_{n+1}.$$

Ainsi

$$\boxed{\sin(x/2)|f_p(x)-f_n(x)|\le 2b_{n+1}.}$$

> [!METHODE]
> Le regroupement de b) ne dépend pas du sinus. Avec une suite de poids décroissants, la somme des différences de poids entre deux rangs est la différence des poids aux extrémités. C’est ce qui rend les majorations indépendantes du nombre de termes.

### Q2

> [!INDICATION]
> Fixe d’abord une extrémité gauche $\alpha>0$. Cherche sur ce segment un minorant positif du facteur qui multiplie le reste en Q1c.

> [!INDICATION]
> Applique le critère de Cauchy sur ce segment et examine à part la valeur de chaque somme partielle en $0$.

#### Solution

Pour $0<\alpha<\pi$, la fonction $x\mapsto \sin(x/2)$ est croissante sur $[\alpha,\pi]$. Sa valeur en $\alpha$ est strictement positive, donc la division par ce facteur donne une estimation indépendante de $x$. Pour $p>n$, la Q1c donne

$$\sup_{x\in[\alpha,\pi]}|f_p(x)-f_n(x)|\le \frac{2b_{n+1}}{\sin(\alpha/2)}.$$

Le majorant tend vers $0$. Le critère de Cauchy uniforme donne la convergence uniforme sur $[\alpha,\pi]$, et donc la convergence simple sur $]0,\pi]$. Comme $f_n(0)=0$ pour tout $n$, la convergence simple s’étend à $[0,\pi]$.

**La fonction est continue sur $]0,\pi]$ et s’annule en $0$ et en $\pi$.** La continuité en $0$ peut faire défaut, comme le montre l’exemple de la Q11 après la modification des deux premiers coefficients décrite en Q11a.

En laissant $p$ tendre vers l’infini dans la Q1c, on obtient, pour $0<x\le\pi$,

$$\boxed{|f(x)-f_n(x)|\le \frac{2b_{n+1}}{\sin(x/2)}.}$$

> [!PIEGE]
> Le majorant comporte $1/\sin(x/2)$, qui grandit au voisinage de $0$. Pour passer de la convergence locale à la convergence uniforme sur l’intervalle entier, il faut une estimation qui tient compte simultanément de $n$ et de $x$. C’est le rôle de Q4.

### Q3

> [!INDICATION]
> En a), compare le graphe du sinus à sa corde. Quel signe a sa dérivée seconde sur l’intervalle proposé ?

> [!INDICATION]
> En b), multiplie le reste de Q2 par le nouveau sinus et compare les ordres des deux sinus près de $0$. Pour l’intégrale, commence par une somme finie.

#### Solution

**a)** Sur $[0,\pi/2]$, la dérivée seconde du sinus vaut $-\sin t\le 0$. Sa courbe est donc au-dessus de la corde joignant $(0,0)$ à $(\pi/2,1)$, d’où

$$\boxed{\sin t\ge \frac{2t}{\pi}.}$$

**b)** Pour $0<x\le\pi$, on a $\sin(x/2)\ge x/\pi$ et $|\sin(mx)|\le mx$. La Q2 donne

$$|\sin(mx)(f(x)-f_n(x))|\le 2\pi m b_{n+1}.$$

Cette inégalité vaut aussi en $0$, où le membre de gauche s’annule. Les fonctions $x\mapsto \sin(mx)f_n(x)$ convergent donc uniformément vers $x\mapsto\sin(mx)f(x)$. **Cette dernière est continue sur $[0,\pi]$.**

Dans l’intégrale de la somme finie, l’indice $m$ est fixé et $k$ parcourt les fréquences de $f_n$.

Pour $k\ne m$, la formule produit-somme ramène l’intégrale de $\sin(kx)\sin(mx)$ à des intégrales de cosinus de fréquences entières non nulles, qui s’annulent sur $[0,\pi]$.

Pour $k=m$, la moyenne de $\sin^2(mx)$ sur $[0,\pi]$ vaut $1/2$. Pour tout $n\ge m$,

$$\int_0^\pi \sin(mx)f_n(x)\,dx=\frac{\pi}{2}b_m.$$

La convergence uniforme permet de passer à la limite sous l’intégrale, d’où

$$\boxed{\int_0^\pi \sin(mx)f(x)\,dx=\frac{\pi}{2}b_m.}$$

> [!METHODE]
> Lorsque le reste est majoré par une quantité divisée par $x$, une multiplication par une fonction qui s’annule au moins linéairement en $0$ peut rendre cette estimation uniforme. Ici cette régularisation donne un accès direct aux coefficients.

## Partie II

**Rappels de cours.** Le critère de Cauchy uniforme porte sur $\sup_x|f_p(x)-f_n(x)|$ lorsque $n$ et $p$ sont grands. Il s’applique même si le point où l’on teste l’écart varie avec $n$.

Le sinus vérifie $|\sin t|\le |t|$ pour tout réel $t$, par le théorème des accroissements finis. La borne par $1$ est également utile, suivant la taille de l’angle.

### Q4

> [!INDICATION]
> Utilise la coupure $p$ proposée. Sur la première tranche, majore chaque sinus par la valeur absolue de son argument et compte le nombre de termes.

> [!INDICATION]
> Sur la queue, reprends la borne de Q2 avec le rang immédiatement précédent. Compare $n+p$ à $\pi/x$ avant de prendre un supremum en $x$.

#### Solution

**a)** Posons $\varepsilon_n=\sup_{k\ge n}kb_k$ et $p=\lfloor\pi/x\rfloor$ pour $0<x\le\pi$. Chaque terme de la première tranche vérifie $|b_k\sin(kx)|\le xkb_k\le x\varepsilon_n$. Comme cette tranche a $p$ termes et que $px\le\pi$,

$$\boxed{\left|\sum_{k=n}^{n+p-1}b_k\sin(kx)\right|\le\pi\varepsilon_n.}$$

Pour la seconde tranche, les Q2 et Q3a donnent

$$\left|\sum_{k=n+p}^{\infty}b_k\sin(kx)\right|\le \frac{2\pi b_{n+p}}{x}.$$

Comme $n+p\ge p+1>\pi/x$, on a

$$\frac{2\pi b_{n+p}}{x}\le \frac{2\pi\varepsilon_n}{(n+p)x}.$$

Il vient donc

$$\boxed{\left|\sum_{k=n+p}^{\infty}b_k\sin(kx)\right|\le 2\varepsilon_n.}$$

**b)** Avec $f_0=0$, la somme des deux tranches est $f(x)-f_{n-1}(x)$. En $0$, ce reste est nul. Par conséquent

$$\|f-f_{n-1}\|_\infty\le(\pi+2)\varepsilon_n.$$

L’hypothèse $kb_k\to 0$ entraîne $\varepsilon_n\to 0$. **La convergence est uniforme sur $[0,\pi]$.**

> [!METHODE]
> Le rang de coupure varie comme $1/x$. La première borne paie $x$ par terme sur un nombre de termes de cet ordre. La seconde borne gagne un facteur de l’ordre de $x$ sur le coefficient qui commence la queue. Les deux mécanismes donnent une borne qui reste utilisable quand $x$ approche de $0$.

### Q5

> [!INDICATION]
> Teste le bloc d’indices $n+1$ à $2n$ en un point qui dépend de $n$. Place tous les angles dans un intervalle où le sinus est minoré par une constante positive.

> [!INDICATION]
> Utilise la décroissance pour remplacer les coefficients du bloc par l’un d’entre eux. Pense ensuite aux indices qui ne sont pas de la forme $2n$.

#### Solution

Posons $x_n=\pi/(4n)$. Pour $n+1\le k\le 2n$, l’angle $kx_n$ appartient à $[\pi/4,\pi/2]$.

Sur cette tranche, $\sin(kx_n)\ge 1/\sqrt{2}$ et $b_k\ge b_{2n}$. Ainsi

$$f_{2n}(x_n)-f_n(x_n)\ge \frac{n b_{2n}}{\sqrt{2}}.$$

Par convergence uniforme, la différence du membre de gauche tend vers $0$. On en déduit $2nb_{2n}\to 0$. Pour les indices impairs, la décroissance donne

$$(2n+1)b_{2n+1}\le \left(1+\frac{1}{2n}\right)(2nb_{2n}).$$

Les deux sous-suites de parités fixées tendent vers $0$. Avec la Q4, on en déduit que **la convergence uniforme sur $[0,\pi]$ équivaut à la convergence de $nb_n$ vers $0$.**

> [!METHODE]
> Dans une réciproque de convergence uniforme, on peut choisir les points où un bloc de termes s’additionne avec un même signe. Ici une échelle proportionnelle à $1/n$ maintient les angles du bloc dans un quadrant favorable.

## Partie III

Il s’agit de prouver l’équivalence des trois conditions suivantes.

- (i) L’intégrale impropre $\int_0^\pi f(x)\,dx$ converge.
- (ii) L’intégrale $\int_0^\pi |f(x)|\,dx$ converge.
- (iii) La série $\sum_{n\ge1} b_n/n$ converge.

**Rappels de cours.** L’intégrale impropre de $h$ en $0$ est la limite de $\int_\delta^\pi h(x)\,dx$ quand $\delta\to0^+$. Pour $h\ge 0$, une suite de coupures décroissant vers $0$ suffit à contrôler cette limite, par monotonie.

Pour $h$ de signe quelconque, le critère de Cauchy demande que les intégrales entre deux coupures proches de $0$ deviennent petites. Un contrôle absolu suffit à le vérifier.

### Q6

> [!INDICATION]
> Pour la borne locale, sépare la somme partielle et le reste. Sur chaque intervalle, utilise sa longueur et un majorant de $1/x$.

> [!INDICATION]
> Pour la série qui contient $s_n$, développe d’abord une somme finie. Quand le coefficient $b_k$ apparaît-il pour la première fois ?

#### Solution

**a)** On pose $s_n=\sum_{k=1}^n b_k$. Sur $I_n=[\pi/(n+1),\pi/n]$, on a $|f_n(x)|\le s_n$. Par les Q2 et Q3a,

$$|f(x)-f_n(x)|\le \frac{2\pi b_{n+1}}{x}.$$

Sur $I_n$, $1/x\le(n+1)/\pi$. En intégrant la somme des deux majorants sur l’intervalle, dont la longueur est $\pi/(n(n+1))$, on obtient

$$\boxed{\int_{\pi/(n+1)}^{\pi/n}|f(x)|\,dx\le\pi\left(\frac1n-\frac1{n+1}\right)s_n+\frac{2\pi}{n}b_{n+1}.}$$

**b)** Le terme $b_k$ contribue à $s_k$, puis à toutes les sommes partielles jusqu’à $s_N$. Sa contribution dans le calcul qui suit commence donc à l’indice $n=k$. Pour $N\ge1$, en inversant l’ordre des deux sommes finies, il vient

$$\sum_{n=1}^N\left(\frac1n-\frac1{n+1}\right)s_n=\sum_{k=1}^N b_k\sum_{n=k}^N\left(\frac1n-\frac1{n+1}\right).$$

Par télescopage,

$$\sum_{n=1}^N\left(\frac1n-\frac1{n+1}\right)s_n=\sum_{k=1}^N\frac{b_k}{k}-\frac{s_N}{N+1}.$$

Sous (iii), les sommes du membre de gauche sont donc bornées. De plus, $b_{n+1}/n\le 2b_{n+1}/(n+1)$, de sorte que $\sum_{n\ge1}b_{n+1}/n$ converge. En sommant **a)**, on borne uniformément $\int_{\pi/(N+1)}^\pi|f(x)|\,dx$. Par positivité, cette borne vaut aussi pour les intégrales à partir de tout $x>0$. Leur limite quand $x\to0^+$ existe et est finie. **Ainsi (iii) implique (ii).** La convergence absolue implique la convergence par le critère de Cauchy, donc **(ii) implique (i)**.

> [!METHODE]
> Lorsqu’une borne fait intervenir une somme partielle cumulative, échange d’abord les deux sommes sur un tronçon fini. Le contrôle dépend alors directement de chaque coefficient et le terme de bord garde un signe exploitable.

### Q7

> [!INDICATION]
> Identifie $s_n/n$ comme une moyenne. Coupe les termes entre un début fixé et une queue dont tous les coefficients sont petits.

#### Solution

Appliquons la méthode du théorème de Cesàro. Pour $\varepsilon>0$, fixons $M$ tel que $b_k\le\varepsilon$ dès que $k>M$.

Pour $n\ge M$, séparons les $M$ premiers termes, qui forment une somme fixe, des $n-M$ suivants, chacun au plus égal à $\varepsilon$.

$$0\le\frac{s_n}{n}.$$

$$\frac{s_n}{n}\le\frac{s_M}{n}+\varepsilon.$$

Comme $M$ est fixe, $s_M/n\to0$. Le majorant peut donc être rendu arbitrairement petit en choisissant d’abord $\varepsilon$, puis $n$.

$$\boxed{\lim_{n\to\infty}\frac{s_n}{n}=0.}$$

### Q8

> [!INDICATION]
> En a), intègre d’abord sur $[x,\pi]$ pour $x$ fixé. Traite les contributions à la borne $\pi$ par un critère de convergence de séries.

> [!INDICATION]
> Pour b) et c), compare d’un côté $kt$ à $nt$ et, de l’autre, transforme le produit de l’indication du sujet. Une somme par parties permet de retrouver les poids de la série.

> [!INDICATION]
> Reviens à l’identité de a) avec la même échelle de $x$ que dans b) et c). Sous (i), que devient la primitive tronquée à cette échelle ?

#### Solution

**a)** Pour $x\in]0,\pi]$, on définit

$$F(x)=\int_x^\pi f(t)\,dt.$$

Posons $d_k=b_k/k$, $\sigma_n=\sum_{k=1}^n d_k$ et $\lambda=\sum_{k\ge1}(-1)^k d_k$. La suite $d_k$ décroît vers $0$, donc $\lambda$ existe par le critère des séries alternées.

Pour $x\in]0,\pi]$, la Q2 permet d’intégrer la série uniformément convergente sur $[x,\pi]$. On obtient

$$F(x)=\lim_{N\to\infty}\sum_{k=1}^N d_k\bigl(\cos(kx)-(-1)^k\bigr).$$

Pour chaque $N$, l’intégrale de la somme de fréquence $1$ à $N$ contient un cosinus évalué aux deux bornes. La valeur en $\pi$ est $(-1)^k$, ce qui explique l’apparition d’une série alternée.

Par convergence de cette dernière, la série de cosinus $\sum_{k\ge1}d_k\cos(kx)$ converge et a pour somme $\lambda+F(x)$. Pour chaque $k$,

$$d_k=d_k\cos(kx)+b_k\int_0^x\sin(kt)\,dt.$$

En sommant jusqu’à $n$ et en retranchant la queue de la série de cosinus, on trouve

$$\boxed{\sigma_n=\lambda+F(x)+\sum_{k=1}^n b_k\int_0^x\sin(kt)\,dt-\sum_{k=n+1}^\infty d_k\cos(kx).}$$

**b)** Pour $k\le n$, on a $|\sin(kt)|\le kt\le nt$ quand $0\le t\le 1/n$. Il en résulte

$$\left|\sum_{k=1}^n b_k\int_0^{1/n}\sin(kt)\,dt\right|\le \frac{s_n}{2n}.$$

Ce majorant tend vers $0$ d’après la Q7.

**c)** Pour $j\ge n+1$, posons $C_j=\sum_{k=n+1}^j\cos(k/n)$. L’identité

$$2\sin(1/(2n))\cos(k/n)=\sin((k+\tfrac12)/n)-\sin((k-\tfrac12)/n)$$

se télescope. Elle donne $|C_j|\le 1/\sin(1/(2n))$, puis $|C_j|\le \pi n$ par la Q3a. Pour $p\ge n+1$, la sommation par parties donne

$$\sum_{k=n+1}^{p}d_k\cos(k/n)=d_p C_p+\sum_{k=n+1}^{p-1}(d_k-d_{k+1})C_k.$$

Les poids du membre de droite sont positifs ou nuls et leur somme vaut $d_{n+1}$. Après passage à la limite en $p$,

$$\left|\sum_{k=n+1}^{\infty}d_k\cos(k/n)\right|\le\pi n d_{n+1}.$$

Or $\pi n d_{n+1}\le\pi b_{n+1}$, qui tend vers $0$. La queue demandée tend donc vers $0$.

**d)** Sous (i), $F(1/n)$ tend vers $\int_0^\pi f(t)\,dt$. En prenant $x=1/n$ dans **a)** puis en utilisant **b)** et **c)**, il vient

$$\lim_{n\to\infty}\sigma_n=\lambda+\int_0^\pi f(t)\,dt.$$

La limite est finie, ce qui établit (iii). **Les conditions (i), (ii) et (iii) sont équivalentes.**

> [!METHODE]
> La coupure $x=1/n$ donne la même échelle aux deux erreurs de a). La première fait intervenir la moyenne des coefficients. Dans la seconde, le facteur $n$ provenant de la somme des cosinus est absorbé par le dénominateur du premier poids de la queue.

## Partie IV

**Rappels de cours.** Sur un segment, la continuité assure la convergence des sommes de Riemann quand le pas tend vers $0$. Pour un intervalle impropre, il faut contrôler les portions proches de chaque borne problématique. L’intégration par parties s’applique ici aux fonctions régulières sur un segment, une fois les éventuelles singularités écartées.

### Q9

> [!INDICATION]
> Compare la hauteur $\psi(nx)$ aux hauteurs sur chacun des deux intervalles adjacents de largeur $x$. Lequel est au-dessus du graphe ?

> [!INDICATION]
> Vérifie ce que deviennent l’intégrale sur le premier pas et celle située entre le dernier point de la grille et $a$.

#### Solution

Pour $0<x<a$, posons $p=\lfloor a/x\rfloor$. Sur $[(n-1)x,nx]$, la décroissance donne $\psi(t)\ge \psi(nx)$ pour $t>0$.

Sur $[nx,(n+1)x]$ avec $n<p$, elle donne $\psi(t)\le\psi(nx)$. Comme $\psi$ est positive, ces comparaisons donnent

$$\int_x^{px}\psi(t)\,dt\le x\sum_{n=1}^{p}\psi(nx).$$

$$x\sum_{n=1}^{p}\psi(nx)\le\int_0^{px}\psi(t)\,dt.$$

Les deux intégrales tendent vers $\int_0^a\psi(t)\,dt$ car $px\to a$ et l’intégrale converge en $0$. Ainsi

$$\boxed{\lim_{x\to0^+}\sum_{1\le n\le a/x}x\psi(nx)=\int_0^a\psi(t)\,dt.}$$

> [!PIEGE]
> La fonction peut être non bornée en $0$. Les rectangles prennent leurs valeurs aux points $nx$ pour $n\ge1$. L’intégrabilité permet de contrôler le premier intervalle sans donner une valeur à $\psi(0)$.

### Q10

> [!INDICATION]
> Pour a), contrôle d’abord les sommes finies avec un indice de début quelconque. Réutilise les différences de cosinus de Q1a, puis la décroissance des poids au-delà de $b$.

> [!INDICATION]
> Pour b), transfère la borne finie à l’intégrale sur un segment $[A,B]$ par des sommes de Riemann. Pour la limite demandée, isole aussi les points proches de $0$ et applique le résultat adapté à cette borne.

#### Solution

**a)** Pour $0<x\le\pi$ et $j\ge m$, posons $T_j=\sum_{k=m}^j\sin(kx)$. L’identité de la Q1a, sommée de $m$ à $j$, donne $|T_j|\le 1/\sin(x/2)$.

Dès que $mx\ge b$, les nombres $x\varphi(kx)$ sont positifs et décroissants pour $k\ge m$. La sommation par parties donne, pour $N\ge m$,

$$\sum_{k=m}^N x\varphi(kx)\sin(kx)=x\varphi(Nx)T_N+x\sum_{k=m}^{N-1}\bigl(\varphi(kx)-\varphi((k+1)x)\bigr)T_k.$$

En majorant les $T_k$, puis en télescopant les poids,

$$\left|\sum_{k=m}^N x\varphi(kx)\sin(kx)\right|\le \frac{x\varphi(mx)}{\sin(x/2)}.$$

Par la Q3a, le membre de droite est au plus $\pi\varphi(mx)$. Pour $x$ fixé, ce majorant tend vers $0$ lorsque $m\to\infty$. Le critère de Cauchy donne la convergence de la série.

Choisissons $A\ge b$, avec $A>0$ et $\pi\varphi(A)\le\varepsilon$. Pour $m=\lceil A/x\rceil$, la décroissance donne $\varphi(mx)\le\varphi(A)$. On obtient

$$\boxed{\left|\sum_{n\ge A/x}x\varphi(nx)\sin(nx)\right|\le\varepsilon}$$

pour tout $x\in]0,\pi]$.

**b)** Fixons $B>A\ge b$ avec $A>0$. La somme finie sur $A<nx\le B$ est bornée en valeur absolue par $\pi\varphi(A)$ d’après la preuve de **a)**.

Quand $x\to0^+$, cette somme de Riemann converge vers $\int_A^B\varphi(t)\sin t\,dt$ par continuité sur le segment. Les bords de la réunion des rectangles s’écartent de $A$ et $B$ d’au plus $x$. On en déduit

$$\left|\int_A^B\varphi(t)\sin t\,dt\right|\le\pi\varphi(A).$$

Comme $\varphi(A)\to0$, le majorant tend vers $0$ quand la borne inférieure $A$ tend vers $+\infty$, uniformément pour $B>A$.

C’est précisément le critère de Cauchy pour l’intégrale impropre en $+\infty$. Elle converge en $0$ par (i).

Pour établir l’égalité demandée, choisissons $A>\max(a,b)$ avec $\pi\varphi(A)\le\varepsilon$.

Lorsque $x\to0^+$, la somme sur $nx\le a$ converge vers l’intégrale sur $]0,a]$ par la Q9 appliquée à $\psi(t)=\varphi(t)\sin t$. La somme sur $a<nx\le A$ converge vers l’intégrale sur $[a,A]$ par continuité.

La somme sur $nx>A$ et l’intégrale sur $[A,+\infty[$ ont chacune une valeur absolue au plus $\varepsilon$. L’écart entre la somme entière et l’intégrale est donc au plus $3\varepsilon$ pour $x$ assez petit. Ainsi

$$\boxed{\lim_{x\to0^+}\sum_{n=1}^{\infty}x\varphi(nx)\sin(nx)=\int_0^\infty\varphi(t)\sin t\,dt.}$$

> [!METHODE]
> Pour passer au domaine entier, fixe d’abord la coupure $A$ grâce à une borne uniforme en $x$. Une fois $A$ fixé, les sommes sur les segments restants se traitent par convergence de Riemann. Cette chronologie garantit que le nombre de points au-delà de $A$ n’entre pas dans l’erreur.

### Q11

> [!INDICATION]
> En a), repère à partir de quel rang les coefficients vérifient les hypothèses de la partie III. Une modification d’un nombre fini de termes ajoute une fonction continue.

> [!INDICATION]
> En b), décompose $\ln n$ avec $\ln(nx)$ et $\ln x$. Avant d’utiliser la Q10, vérifie le signe de la fonction multipliée par le sinus près de $0$. Pour l’autre série, tu peux dériver une somme partielle et l’intégrer à partir de $\pi$.

> [!INDICATION]
> En c), pars du développement de b) pour obtenir un majorant en fonction de $|\ln x|$. Cherche un changement de variable qui transforme le voisinage de $0$ en une demi-droite.

#### Solution

**a)** La fonction $t\mapsto (\ln t)/t$ a pour dérivée $(1-\ln t)/t^2$ et décroît sur $[3,+\infty[$.

Pour appliquer la partie III, prenons $\widetilde b_1=2$ et $\widetilde b_2=1$. À partir du rang $3$, gardons $\widetilde b_n=(\ln n)/n$.

La série $\sum_{n\ge 3}(\ln n)/n^2$ converge, puisque son terme est dominé à partir d’un certain rang par $n^{-3/2}$. La somme associée aux $\widetilde b_n$ est absolument intégrable d’après la Q6. La somme $f$ de l’énoncé en diffère par un polynôme trigonométrique. **L’intégrale $\int_0^\pi |f(x)|\,dx$ converge.**

**b)** Posons $\varphi(t)=(\ln t)/t$. Sur $]0,1]$, la fonction $\psi(t)=-\varphi(t)\sin t$ est le produit de $-\ln t$ et de $\sin t/t$, deux fonctions positives ou nulles et décroissantes. En effet,

$$\frac{\sin t}{t}=\int_0^1\cos(st)\,ds.$$

Chaque cosinus sous l’intégrale est décroissant en $t$ sur $]0,1]$. De plus, $0\le\psi(t)\le-\ln t$, ce qui assure son intégrabilité.

La Q10 s’applique donc à $|\varphi|$. Sur $]0,1[$, la quantité $|\varphi(t)|\sin t$ est $\psi(t)$. Pour $\varphi$ elle-même, le produit avec le sinus vaut $-\psi(t)$.

À partir de $1$, les deux quantités coïncident.

Pour retrouver $\varphi$, on soustrait deux fois la contribution de $\psi$ sur $]0,1]$. La Q9 permet de faire cette soustraction aussi bien dans les sommes que dans l’intégrale. Il vient

$$\lim_{x\to0^+}\sum_{n=1}^\infty x\varphi(nx)\sin(nx)=K.$$

La constante est définie par

$$K=\int_0^\infty\frac{\ln t}{t}\sin t\,dt.$$

Soit $g$ la fonction impaire et $2\pi$-périodique de l’énoncé. L’imparité annule le terme constant et les coefficients de cosinus. Pour $n\ge 1$, le coefficient de sinus est

$$\frac1\pi\int_{-\pi}^{\pi}g(t)\sin(nt)\,dt=\frac1\pi\int_0^\pi(\pi-t)\sin(nt)\,dt.$$

L’intégration par parties donne $1/n$. Ainsi $\sum_{n\ge1}\sin(nx)/n$ est bien la série de Fourier indiquée. Pour en calculer la somme directement, posons $S_N(x)=\sum_{n=1}^N\sin(nx)/n$. L’identité produit-somme de la Q8c, appliquée au pas $t$, donne sur $]0,\pi]$

$$S_N'(t)=\frac{\sin((N+\tfrac12)t)}{2\sin(t/2)}-\frac12.$$

Comme $S_N(\pi)=0$, pour $x>0$,

$$S_N(x)=\frac{\pi-x}{2}-\int_x^\pi\frac{\sin((N+\tfrac12)t)}{2\sin(t/2)}\,dt.$$

Sur $[x,\pi]$, le facteur $u(t)=1/(2\sin(t/2))$ est de classe $\mathcal C^1$. Une intégration par parties donne

$$\left|\int_x^\pi u(t)\sin((N+\tfrac12)t)\,dt\right|\le\frac{|u(x)|+|u(\pi)|+\int_x^\pi|u'(t)|\,dt}{N+\tfrac12}.$$

On obtient, pour $0<x\le\pi$,

$$\sum_{n=1}^\infty\frac{\sin(nx)}{n}=\frac{\pi-x}{2}.$$

L’identité $(\ln n)/n=x\varphi(nx)-(\ln x)/n$ est valable dès $n=1$, où le membre de gauche est nul. En sommant puis en utilisant les deux résultats précédents,

$$f(x)=\sum_{n=1}^\infty x\varphi(nx)\sin(nx)-\ln x\,\frac{\pi-x}{2}.$$

Comme $x\ln x$ tend vers $0$, on obtient, au voisinage de $0^+$,

$$\boxed{f(x)=-\frac{\pi}{2}\ln x+K+o(1).}$$

**La fonction $f$ tend vers $+\infty$ en $0^+$ et l’unique constante cherchée est $c=-\pi/2$.** Avec ce choix, la limite finie est $K$.

**c)** La Q11b donne $|f(x)|\le C(1+|\ln x|)$ pour $x>0$ assez petit, avec $C>0$. Pour tout $\delta\in]0,1[$, le changement de variable $t=-\ln x$ donne

$$\int_0^\delta(\ln x)^2\,dx=\int_{-\ln\delta}^{\infty}t^2 e^{-t}\,dt.$$

Cette dernière intégrale converge, par comparaison avec $e^{-t/2}$ près de l’infini. Comme $(1+|\ln x|)^2\le 2(1+(\ln x)^2)$ et que $f$ est continue sur $]0,\pi]$, **l’intégrale $\int_0^\pi |f(x)|^2\,dx$ converge.**

> [!PIEGE]
> Le terme de renormalisation contient $\ln x$, qui est négatif près de $0$. Déterminer $c$ revient à lire le coefficient de $\ln x$ dans l’asymptotique. Pour appliquer Q10, vérifie aussi le signe de l’intégrande près de la borne impropre.

## Bilan

- **Sommes oscillantes (Q1 à Q3).** Revenir aux sommes non pondérées, les borner par une identité trigonométrique et exploiter le signe des différences de poids. L’orthogonalité des sinus isole ensuite les coefficients.
- **Convergence uniforme (Q4 et Q5).** Couper une queue de série à une fréquence adaptée au point $x$. Pour obtenir une condition nécessaire, tester un bloc de fréquences au point où ses termes sont du même signe.
- **Intégrales impropres (Q6 à Q8).** Sur des intervalles qui se rapprochent du bord, isoler une somme partielle et contrôler son reste. Pour la réciproque, ajuster la borne d’intégration à la taille de la somme finie et estimer les erreurs sur cette échelle.
- **Sommes de Riemann (Q9 à Q11).** Combiner la décroissance près de la borne singulière, la continuité sur un segment intermédiaire et l’annulation oscillante à l’infini. Un terme qui diverge comme $-(\pi/2)\ln x$ peut ainsi être extrait d’une série dont la somme reste intégrable, tout comme son carré.

Les prérequis à reprendre sont les identités produit-somme, la sommation par parties, les critères de Cauchy uniforme et impropre, et l’intégration par parties sur un segment. Les majorations de Q4, l’échange de sommes finies de Q6b et la méthode de Q10b se réutilisent dans d’autres problèmes de séries et d’intégrales oscillantes.
