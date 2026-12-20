# X TA — Deuxième épreuve de mathématiques 1985 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2bf23c5dc58754d5877aef1f070c25e9b9663115#diff-6f6e1bb2202bbdc9b391f5a3ff09fed78db48961343437f858a4dda0221428bd) |

## Présentation du sujet

L’épreuve de quatre heures comprend deux problèmes et onze questions. Dans le premier problème, les trois premières questions font apparaître les sommes de coefficients binomiaux de rang pair, puis de rang fixé modulo $3$ et modulo $4$. La partie II généralise le calcul à tout module en inversant la matrice des puissances d’une racine de l’unité. La partie III est indépendante des deux premières et regroupe des termes de la série entière de l’exponentielle.

Le deuxième problème porte sur la série de Fourier du prolongement périodique de $x^2$. Une fois les coefficients et les valeurs aux sauts établis, le produit de convolution permet de passer des inverses des carrés aux inverses des puissances quatrièmes.

Les questions I.1 et II.1 du premier problème demandent des calculs courts. La partie III peut être abordée dès que l’on maîtrise les séries de l’exponentielle, du sinus et du cosinus. Dans le second problème, garder du temps pour le raccord de la convolution en $0$ et pour les signes des coefficients de sa série. Les outils mobilisés sont le binôme, les sommes géométriques, le produit matriciel, la convergence absolue et les intégrations par parties.

## Problème n° 1 — Partie I

**Rappel de cours.** Le coefficient de $X^m$ dans $(1+X)^n$ est $\binom nm$. Si $\zeta^p=1$, la valeur de $\zeta^m$ dépend seulement du reste de $m$ modulo ce module. Une évaluation du polynôme en $\zeta$ fournit donc une relation entre les sommes cherchées. Une évaluation complexe peut fournir deux relations réelles, à condition de distinguer la partie réelle et le coefficient de $i$.

### Q1

> [!INDICATION]
> Chercher deux réels dont les puissances distinguent ou réunissent les indices pairs et impairs.

#### Solution

La somme $S_{p,q}(n)$ réunit les coefficients binomiaux de rang congru à $q$ modulo $p$.

$$
S_{p,q}(n)=\sum_{t=0}^{\lfloor(n-q)/p\rfloor}\binom{n}{pt+q}
$$

Une somme dont la borne supérieure est négative est vide. Posons $P_n(X)=(1+X)^n$. Pour $n>0$, le binôme évalué en $1$ et en $-1$ donne

$$
S_{2,0}(n)+S_{2,1}(n)=2^n
$$

$$
S_{2,0}(n)-S_{2,1}(n)=0
$$

L’évaluation en $-1$ introduit le facteur $(-1)^m$. Son signe est positif pour les rangs pairs et négatif pour les rangs impairs. Puisque $n$ est strictement positif, $P_n(-1)$ vaut zéro. Le système fournit à la fois la somme et la différence des deux inconnues. En additionnant et en soustrayant ses deux équations, on obtient

$$
\boxed{S_{2,0}(n)=2^{n-1}}
$$

$$
\boxed{S_{2,1}(n)=2^{n-1}}
$$

> [!METHODE]
> L’évaluation en $1$ additionne tous les coefficients du polynôme. Celle en $-1$ effectue une somme signée. On peut employer le même couple d’évaluations pour séparer les coefficients pairs et impairs de tout polynôme.

### Q2

> [!INDICATION]
> Séparer d’abord les rangs du binôme suivant leur reste dans la division par trois.

> [!INDICATION]
> Évaluer le polynôme en $1$ et en $j$. Pour obtenir le système réel, identifier séparément les deux composantes de la seconde évaluation.

#### Solution

Soit $j=-\tfrac12+i\tfrac{\sqrt3}{2}$. On a $j^3=1$ et $1+j=e^{i\pi/3}$. Écrivons $S_r=S_{3,r}(n)$ pour cette question.

$$
P_n(j)=S_0+jS_1+j^2S_2
$$

Posons $c=\cos(n\pi/3)$ et $s=\sin(n\pi/3)$. En évaluant $P_n(1)$ puis en prenant les parties réelle et imaginaire de $P_n(j)=e^{in\pi/3}$, on obtient le système réel suivant.

$$
S_0+S_1+S_2=2^n
$$

$$
S_0-\frac{S_1+S_2}{2}=c
$$

$$
\frac{\sqrt3}{2}(S_1-S_2)=s
$$

Pour isoler $S_0$, on ajoute à la première équation deux fois la deuxième. La première équation permet alors de retrouver $S_1+S_2$, tandis que la troisième livre leur différence. Cette dernière utilise $\operatorname{Im}(j)=\sqrt3/2$ et $\operatorname{Im}(j^2)=-\sqrt3/2$. On en déduit

$$
\boxed{S_{3,0}(n)=\frac{2^n+2c}{3}}
$$

$$
\boxed{S_{3,1}(n)=\frac{2^n-c+\sqrt3\,s}{3}}
$$

$$
\boxed{S_{3,2}(n)=\frac{2^n-c-\sqrt3\,s}{3}}
$$

Les corrections trigonométriques sont bornées. Pour $r\in\{0,1,2\}$, lorsque $n$ tend vers $+\infty$,

$$
\boxed{S_{3,r}(n)\sim\frac{2^n}{3}}
$$

> [!PIEGE]
> L’argument de $j$ est $2\pi/3$. Le nombre que l’on élève à la puissance $n$ est $1+j$, dont l’argument vaut $\pi/3$. Pour contrôler le signe des termes en sinus, essayer $n=1$. La classe $1$ contient alors le coefficient de $X$ et la classe $2$ est vide.

### Q3

> [!INDICATION]
> Repérer quelles classes s’additionnent ou se retranchent dans une évaluation en $-1$.

> [!INDICATION]
> Calculer les quatre premières puissances de $i$. Puis passer à la forme trigonométrique de $1+i$ avant de l’élever à la puissance $n$.

#### Solution

Écrivons $S_r=S_{4,r}(n)$ pour cette question. Pour $n\ge1$, les évaluations en $1$ et $-1$ donnent

$$
S_0+S_1+S_2+S_3=2^n
$$

$$
S_0-S_1+S_2-S_3=0
$$

Ainsi, les deux sommes $S_0+S_2$ et $S_1+S_3$ valent $2^{n-1}$. Comme $i^4=1$, l’évaluation en $i$ donne

$$
P_n(i)=(S_0-S_2)+i(S_1-S_3)
$$

D’autre part, $P_n(i)=2^{n/2}e^{in\pi/4}$. Posons $C=\cos(n\pi/4)$ et $D=\sin(n\pi/4)$. Les parties réelle et imaginaire donnent respectivement $S_0-S_2=2^{n/2}C$ et $S_1-S_3=2^{n/2}D$. Il vient

$$
\boxed{S_{4,0}(n)=2^{n-2}+2^{n/2-1}C}
$$

$$
\boxed{S_{4,1}(n)=2^{n-2}+2^{n/2-1}D}
$$

$$
\boxed{S_{4,2}(n)=2^{n-2}-2^{n/2-1}C}
$$

$$
\boxed{S_{4,3}(n)=2^{n-2}-2^{n/2-1}D}
$$

La valeur absolue de la correction est au plus $2^{n/2-1}$, qui est négligeable devant $2^{n-2}$. Pour tous les rangs $r$ de $0$ à $3$,

$$
\boxed{S_{4,r}(n)\sim\frac{2^n}{4}}
$$

> [!METHODE]
> Les évaluations en $1$ et $-1$ séparent les parités comme en I.1. La partie réelle de l’évaluation en $i$ sépare ensuite les deux classes paires. La partie imaginaire fait de même pour les deux classes impaires. Pour l’asymptotique, la correction peut croître en valeur absolue et rester négligeable devant le terme principal. Ici son rapport à ce terme est borné par $2^{1-n/2}$.

## Problème n° 1 — Partie II

**Rappel de cours.** Pour une suite géométrique finie de raison $z$, multiplier la somme par $1-z$ fait disparaître tous les termes intermédiaires. La division par $1-z$ est permise lorsque $z\ne1$. Pour une racine primitive d’ordre $p$, les puissances égales à $1$ sont exactement celles dont l’exposant est multiple de $p$. Ces deux faits suffisent pour calculer le produit de matrices.

### Q1

> [!INDICATION]
> Écrire la somme avec l’indice $m-1$ pour reconnaître une somme géométrique. Examiner la raison avant d’utiliser la formule.

#### Solution

Pour $p>0$, on pose $\alpha=e^{2i\pi/p}$. Si $p$ divise $\ell$, alors $\alpha^\ell=1$. Les termes de la somme valent tous un. Sinon, $\alpha^\ell\ne1$. Dans ce cas, la formule de la somme géométrique donne

$$
\sum_{m=1}^{p}\alpha^{\ell(m-1)}=\frac{1-(\alpha^\ell)^p}{1-\alpha^\ell}
$$

Le numérateur est nul, puisque $\alpha^p=1$. Même si $\ell$ est négatif, on écrit $\alpha^\ell=e^{2i\pi\ell/p}$. L’exponentielle vaut $1$ exactement quand l’angle est un multiple de $2\pi$. Ainsi, si $p$ divise $\ell$,

$$
\boxed{\sum_{m=1}^{p}\alpha^{\ell(m-1)}=p}
$$

Dans l’autre cas,

$$
\boxed{\sum_{m=1}^{p}\alpha^{\ell(m-1)}=0}
$$

### Q2

> [!INDICATION]
> Dans le coefficient du produit, écrire la conjugaison comme l’inversion d’une puissance de $\alpha$.

> [!INDICATION]
> Après avoir regroupé les exposants, quel entier relatif joue le rôle de $\ell$ dans la question précédente ?

#### Solution

Le coefficient de $A_p$ d’indices $(u,v)$ est $\alpha^{(u-1)(v-1)}$. Comme $\overline\alpha=\alpha^{-1}$, la règle du produit matriciel donne

$$
(A_p\overline{A_p})_{u,v}=\sum_{m=1}^{p}\alpha^{(u-v)(m-1)}
$$

La différence $u-v$ est un multiple de $p$ seulement si $u=v$, car $|u-v|\le p-1<p$. La question précédente donne donc

$$
\boxed{A_p\overline{A_p}=pI_p}
$$

Le produit a pour déterminant $p^p\ne0$, d’où l’inversibilité de $A_p$ et la formule

$$
\boxed{A_p^{-1}=\frac{1}{p}\overline{A_p}}
$$

> [!METHODE]
> Le produit matriciel compare deux familles de puissances. La conjugaison change le signe du second exposant, ce qui fait apparaître l’écart $u-v$. Dans une matrice dont les coefficients sont des puissances d’une même racine de l’unité, chercher cet écart permet de ramener l’inversion à une somme géométrique.

### Q3

> [!INDICATION]
> Évaluer le binôme aux puissances successives de $\alpha$. Regrouper les rangs ayant le même reste.

> [!INDICATION]
> Après inversion du système, isoler l’évaluation en $1$ et apparier les évaluations conjuguées. Comparer leurs modules pour l’équivalent.

#### Solution

On suppose $0\le q\le p-1<n$ comme dans l’énoncé. Si $m=pt+q$, alors $(\alpha^k)^m=\alpha^{kq}$. En regroupant les termes du binôme évalué en $\alpha^k$, on obtient, pour $0\le k\le p-1$,

$$
\sum_{q=0}^{p-1}\alpha^{kq}S_{p,q}(n)=(1+\alpha^k)^n
$$

Les inconnues sont rangées par $q$ croissant. Les lignes suivent l’ordre croissant des indices d’évaluation. Le coefficient en ligne $k+1$ et colonne $q+1$ est $\alpha^{kq}$. La matrice du système est donc $A_p$. La formule de l’inverse donne

$$
S_{p,q}(n)=\frac1p\sum_{k=0}^{p-1}\alpha^{-kq}(1+\alpha^k)^n
$$

On peut aussi lire la formule comme un filtre. Dans le binôme, le coefficient d’un monôme de rang $m$ est pondéré par la moyenne des $\alpha^{k(m-q)}$ pour $0\le k\le p-1$. La question II.1 donne un poids de un si $m-q$ est divisible par $p$, et de zéro sinon.

Le terme de rang zéro vaut $2^n$ dans la somme. Pour $1\le k<p$, les termes de rangs $k$ et $p-k$ sont conjugués. Si $p$ est pair, $\alpha^{p/2}=-1$. Le terme de rang $p/2$ est donc nul puisque $n>0$. On utilise

$$
1+\alpha^k=2\cos\!\left(\frac{\pi k}{p}\right)e^{i\pi k/p}
$$

En prenant deux fois la partie réelle dans chaque paire, il vient

$$
\boxed{S_{p,q}(n)=\frac{2^n}{p}+\frac{2^{n+1}}{p}\sum_{k=1}^{\lfloor(p-1)/2\rfloor}\cos^n\!\left(\frac{\pi k}{p}\right)\cos\!\left(\frac{(n-2q)\pi k}{p}\right)}
$$

Pour $p=1$ ou $p=2$, la somme de correction est vide. Pour $p\ge3$ fixé, la somme qui multiplie $2^{n+1}/p$ est bornée en valeur absolue par $\lfloor(p-1)/2\rfloor\cos^n(\pi/p)$, qui tend vers zéro. Ainsi, à $p$ et $q$ fixés,

$$
\boxed{S_{p,q}(n)\sim\frac{2^n}{p}}
$$

Pour $p=2$, on retrouve la valeur exacte de la partie I. Pour $p=3$, le terme $k=1$ donne une correction de la forme $\tfrac23\cos(n\pi/3-2\pi q/3)$, qui redonne les trois expressions de I.2 en développant le cosinus. Pour $p=4$, la correction est $2^{n/2-1}\cos(n\pi/4-\pi q/2)$. Les quatre déphasages donnent les cosinus et sinus signés de I.3.

> [!PIEGE]
> En appariant les indices $k$ et $p-k$, traiter le rang zéro à part. Pour un module pair, vérifier aussi le rang $p/2$. La borne servant à l’équivalent utilise un module $p$ fixé : $\cos(\pi/p)$ est alors une constante indépendante de $n$, strictement inférieure à $1$ parce que $\pi/p$ n’est pas multiple de $2\pi$.

## Problème n° 1 — Partie III

**Rappel de cours.** La série de l’exponentielle converge absolument pour toute valeur complexe. Pour majorer une sous-série, on garde les termes correspondants de la série de l’exponentielle de $|x|$. Une fois la convergence absolue établie, on peut décomposer la série en un nombre fini de classes de rang. La même précaution justifie les regroupements dans les séries trigonométriques et hyperboliques.

### Q1

> [!INDICATION]
> Comparer la somme des modules à la série entière de l’exponentielle de $|x|$.

> [!INDICATION]
> Évaluer l’exponentielle en $x$, $jx$ et $j^2x$. Après avoir isolé une classe, chercher une somme d’exponentielles d’arguments opposés.

#### Solution

Pour $r$ de $0$ à $2$, on considère

$$
f_r(x)=\sum_{t=0}^{\infty}\frac{x^{3t+r}}{(3t+r)!}
$$

Pour tout $x\in\mathbb C$, la série des modules de chaque $f_r(x)$ est majorée par $\sum_{m\ge0}|x|^m/m!=e^{|x|}$. Les trois séries convergent donc absolument. Pour $j=-\tfrac12+i\tfrac{\sqrt3}{2}$, les trois classes de rang dans la série de l’exponentielle donnent

$$
e^x=f_0(x)+f_1(x)+f_2(x)
$$

$$
e^{jx}=f_0(x)+jf_1(x)+j^2f_2(x)
$$

$$
e^{j^2x}=f_0(x)+j^2f_1(x)+jf_2(x)
$$

On multiplie respectivement ces relations par $1$, $j^{-r}$ et $j^{-2r}$, puis on les additionne. Le coefficient de $f_r$ vaut $3$. Les deux autres coefficients sont nuls par l’identité $1+j+j^2=0$. Ainsi,

$$
3f_r(x)=e^x+j^{-r}e^{jx}+j^{-2r}e^{j^2x}
$$

Posons $\theta_r=\sqrt3\,x/2-2\pi r/3$. Les deux derniers termes sont $e^{-x/2}e^{i\theta_r}$ et $e^{-x/2}e^{-i\theta_r}$. L’expression demandée, valable sur $\mathbb C$ pour $r\in\{0,1,2\}$, est

$$
\boxed{f_r(x)=\frac{e^x+2e^{-x/2}\cos\!\left(\frac{\sqrt3\,x}{2}-\frac{2\pi r}{3}\right)}{3}}
$$

> [!PIEGE]
> Pour $x$ complexe, utiliser l’identité du cosinus complexe pour additionner les deux exponentielles. L’interprétation de leur somme comme deux fois une partie réelle exige ici que $\theta_r$ soit réel.

### Q2

> [!INDICATION]
> Séparer d’abord les rangs pairs et impairs, puis chercher une série dont les signes alternent dans chacune de ces parités.

#### Solution

Pour $r\in\{0,1,2,3\}$, la série des modules de $\phi_r(x)=\sum_{t\ge0}x^{4t+r}/(4t+r)!$ est majorée par $e^{|x|}$. Les quatre séries convergent absolument pour tout $x$ complexe. Regroupons les rangs pairs et impairs dans les séries hyperboliques et trigonométriques.

$$
\cosh x=\phi_0(x)+\phi_2(x)
$$

$$
\cos x=\phi_0(x)-\phi_2(x)
$$

$$
\sinh x=\phi_1(x)+\phi_3(x)
$$

$$
\sin x=\phi_1(x)-\phi_3(x)
$$

Dans les séries trigonométriques, le signe $(-1)^m$ aux rangs $2m$ et $2m+1$ distingue les deux classes dans chaque parité. Lorsque $m=2t$, le rang pair est $4t$ et le rang impair est $4t+1$, tous deux avec le signe plus. Lorsque $m=2t+1$, on obtient les rangs $4t+2$ et $4t+3$ avec le signe moins. Par addition et soustraction,

$$
\boxed{\phi_0(x)=\frac{\cosh x+\cos x}{2}}
$$

$$
\boxed{\phi_1(x)=\frac{\sinh x+\sin x}{2}}
$$

$$
\boxed{\phi_2(x)=\frac{\cosh x-\cos x}{2}}
$$

$$
\boxed{\phi_3(x)=\frac{\sinh x-\sin x}{2}}
$$

## Problème n° 2

**Rappel de cours.** Dans la convention de (1), pour toute fonction $2\pi$-périodique intégrable $u$, le terme constant est sa moyenne. Les coefficients à partir du rang $1$ sont les intégrales contre les cosinus et sinus divisées par $\pi$.

$$
a_0(u)=\frac{1}{2\pi}\int_0^{2\pi}u(t)\,dt
$$

$$
a_n(u)=\frac{1}{\pi}\int_0^{2\pi}u(t)\cos(nt)\,dt
$$

$$
b_n(u)=\frac{1}{\pi}\int_0^{2\pi}u(t)\sin(nt)\,dt
$$

L’intégrale de la fonction constante $1$ sur une période vaut $2\pi$. Pour un rang non nul, les intégrales de $\cos^2(nt)$ et $\sin^2(nt)$ valent $\pi$.

### Q1

> [!INDICATION]
> Intégrer deux fois par parties. Avant de calculer les termes de bord, relever les valeurs de $\sin(nt)$ et de $\cos(nt)$ aux extrémités.

> [!INDICATION]
> En $x=0$, qui est un point de saut de $f$, rappeler quelle valeur la série de Fourier prend en un saut. Chercher un autre point où tous les sinus s’annulent et où les cosinus alternent.

#### Solution

Dans la convention de l’énoncé, $a_0$ est la moyenne de $f$. Avec $\frac{1}{2\pi}\int_0^{2\pi}t^2\,dt=\frac{1}{2\pi}\cdot\frac{8\pi^3}{3}$, on obtient

$$
\boxed{a_0=\frac{4\pi^2}{3}}
$$

Soit $n\ge1$. Par intégration par parties et par périodicité du sinus et du cosinus,

$$
\int_0^{2\pi}t\sin(nt)\,dt=-\frac{2\pi}{n}
$$

$$
\int_0^{2\pi}t\cos(nt)\,dt=0
$$

Une autre intégration par parties sur $t^2$ donne des termes de bord nuls pour $a_n$ (car $\sin(2n\pi)=0$) et égaux à $-4\pi^2/n$ pour $b_n$ (car $\cos(2n\pi)=1$). Avec ces deux intégrales, on obtient

$$
a_n=-\frac{2}{n\pi}\int_0^{2\pi}t\sin(nt)\,dt
$$

$$
b_n=-\frac{4\pi}{n}+\frac{2}{n\pi}\int_0^{2\pi}t\cos(nt)\,dt
$$

Par conséquent,

$$
\boxed{a_n=\frac{4}{n^2}}
$$

$$
\boxed{b_n=-\frac{4\pi}{n}}
$$

La fonction est périodique et de classe $\mathcal C^1$ par morceaux. Le théorème de convergence de Dirichlet donne $g(x)=f(x)$ en tout point de continuité. En $2k\pi$, les limites à gauche et à droite valent respectivement $4\pi^2$ et $0$. Leur moyenne donne $g(2k\pi)=2\pi^2$, avec $f(2k\pi)=0$.

On peut justifier directement cette convergence. Pour $N\ge1$, notons $g_N$ la somme partielle de (1). En remplaçant chaque coefficient par son intégrale puis en utilisant la périodicité, on obtient

$$
g_N(x)=\frac1{2\pi}\int_{-\pi}^{\pi} f(x-u)D_N(u)\,du
$$

Ici $D_N(u)$ est le noyau trigonométrique suivant.

$$
D_N(u)=1+2\sum_{n=1}^N\cos(nu)
$$

La somme géométrique des $e^{inu}$, pour $-N\le n\le N$, donne pour $0<u\le\pi$

$$
D_N(u)=\frac{\sin((N+\tfrac12)u)}{\sin(u/2)}
$$

Le noyau est pair et son intégrale sur $[0,\pi]$ vaut $\pi$, puisque chaque cosinus de rang non nul y est d’intégrale nulle. Soit $L_x$ la moyenne des deux limites latérales de $f$ en $x$. En repliant l’intégrale sur $[0,\pi]$, on obtient

$$
g_N(x)-L_x=\frac1{2\pi}\int_0^\pi R_x(u)\sin((N+\tfrac12)u)\,du
$$

$$
R_x(u)=\frac{f(x-u)+f(x+u)-2L_x}{\sin(u/2)}
$$

Pour $u>0$ assez petit, le numérateur est un polynôme en $u$ dont le terme constant est nul. Comme $\sin(u/2)$ a un zéro simple à l’origine, $R_x$ se prolonge avec une dérivée continue à droite de $0$. Ailleurs, le dénominateur est non nul. Le quotient est de classe $\mathcal C^1$ sur chacun des intervalles découpés par les sauts de $f(x-u)$ et de $f(x+u)$. Sur chacun de ces intervalles, une intégration par parties donne un terme de bord et une intégrale bornés après multiplication par $N+\tfrac12$. La somme comporte un nombre fini d’intervalles, donc $g_N(x)-L_x$ tend vers zéro.

En $0$, tous les sinus sont nuls et tous les cosinus valent $1$. La somme des inverses des carrés, notée $S_1$, vérifie donc

$$
2\pi^2=\frac{4\pi^2}{3}+4S_1
$$

$$
\boxed{\sum_{n=1}^{\infty}\frac{1}{n^2}=\frac{\pi^2}{6}}
$$

En $\pi$, on a $g(\pi)=\pi^2$ et $\cos(n\pi)=(-1)^n$. Notons $S_2$ la somme alternée des inverses des carrés dont le premier terme vaut $1$. On obtient

$$
\pi^2=\frac{4\pi^2}{3}-4S_2
$$

$$
\boxed{\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n^2}=\frac{\pi^2}{12}}
$$

> [!PIEGE]
> Au raccord de la période, la valeur de $f$ est fixée par l’intervalle semi-ouvert de l’énoncé. Pour la somme de Fourier, employer la moyenne des limites latérales. Dans le calcul de $S_2$, le cosinus donne $(-1)^n$, tandis que l’alternance de l’énoncé commence par un terme positif.

### Q2

> [!INDICATION]
> Pour $x$ fixé dans une période, repérer le point où $x-t$ change de signe et ramener chaque intervalle dans la période de définition de $f$.

> [!INDICATION]
> Développer les carrés pour ramener la continuité à celle d’intégrales à borne variable. Comparer ensuite les deux valeurs aux extrémités.

#### Solution

La périodicité de $f$ donne $F(x+2\pi)=F(x)$ pour tout $x$ réel. Pour $0\le x<2\pi$, on a $x-t\in[0,2\pi[$ lorsque $0\le t\le x$. Lorsque $x<t\le2\pi$, on utilise le représentant $x-t+2\pi$ dans $[0,2\pi[$. Ainsi,

$$
\boxed{F(x)=\int_0^x h(t)(x-t)^2\,dt+\int_x^{2\pi}h(t)(x-t+2\pi)^2\,dt}
$$

Le choix de la valeur de l’intégrande au point isolé $t=x$ est sans effet. En développant les carrés, on fait intervenir les fonctions $x\mapsto\int_0^x t^j h(t)\,dt$ pour $j\in\{0,1,2\}$. Elles sont continues sur $[0,2\pi]$ car $t^j h(t)$ y est bornée. La formule affichée définit donc une fonction continue sur le segment fermé. Aux deux extrémités, elle vaut $\int_0^{2\pi}h(t)(2\pi-t)^2\,dt$. Le raccord périodique montre que **$F$ est continue sur $\mathbb R$.**

> [!METHODE]
> Quand un argument de la forme $x-t$ traverse la coupure d’un prolongement périodique, scinder l’intégrale au point de traversée. La partie mobile se contrôle à l’aide de primitives continues. Au bord de la période, la vérification porte sur les limites de l’intégrale entière.

### Q3

> [!INDICATION]
> Sous l’intégrale, repérer les arguments où $f$ et $g$ diffèrent. Quelle incidence ces arguments ont-ils sur l’intégrale ?

> [!INDICATION]
> Utiliser les formules d’addition, puis chercher comment la réflexion $t\mapsto -t$ agit sur chaque famille de coefficients. Évaluer la convolution en un point où elle devient l’intégrale d’un carré.

#### Solution

Fixons $x$. Sur l’intervalle d’intégration, $f(x-t)$ et $g(x-t)$ coïncident sauf lorsque $t-x\in 2\pi\mathbb Z$. Ces points ne modifient pas l’intégrale. En intégrant la série de $g(x-t)$ terme à terme comme le permet l’énoncé, et en développant $\cos(n(x-t))$ et $\sin(n(x-t))$, on obtient

$$
F(x)=A_0+\sum_{n=1}^{\infty}\bigl(A_n\cos(nx)+B_n\sin(nx)\bigr)
$$

Le coefficient de $\cos(nx)$ avant intégration est $a_n\cos(nt)-b_n\sin(nt)$. Le signe moins provient de la formule du sinus d’une différence. Le coefficient de $\sin(nx)$ est $a_n\sin(nt)+b_n\cos(nt)$. Avec $\alpha_0,\alpha_n,\beta_n$ les coefficients de Fourier de $h$ dans la même convention, on obtient

$$
\boxed{A_0=2\pi a_0\alpha_0}
$$

$$
\boxed{A_n=\pi(a_n\alpha_n-b_n\beta_n)}
$$

$$
\boxed{B_n=\pi(a_n\beta_n+b_n\alpha_n)}
$$

En effet, l’intégrale de $h$ sur la période vaut $2\pi\alpha_0$. Ses intégrales contre les cosinus valent $\pi\alpha_n$ et celles contre les sinus valent $\pi\beta_n$. L’orthogonalité trigonométrique donne par l’inégalité de Bessel $\sum_{n\ge1}(\alpha_n^2+\beta_n^2)<\infty$. Comme $\sum_{n\ge1}(a_n^2+b_n^2)<\infty$, l’inégalité de Cauchy–Schwarz donne $\sum_{n\ge1}(|A_n|+|B_n|)<\infty$. Cette convergence normale permet, par intégration et orthogonalité, d’identifier $A_0,A_n,B_n$ aux coefficients de Fourier de $F$.

Pour retrouver la borne de Bessel utilisée ici, soustraire à $h$ sa somme de Fourier d’ordre $N$ et intégrer le carré de la différence. En développant, les produits croisés entre fonctions trigonométriques orthogonales s’annulent. La valeur de ce carré intégré est non négative, d’où

$$
\pi\sum_{n=1}^N(\alpha_n^2+\beta_n^2)\le\int_0^{2\pi}h(t)^2\,dt
$$

Le membre de droite est fini et indépendant de $N$.

Prenons $h(t)=f(-t)$. Le changement de variable $u=2\pi-t$ donne $\alpha_0=a_0$ et $\alpha_n=a_n$. Comme le sinus est impair, $\beta_n=-b_n$. Les termes sinus s’annulent. Le coefficient de $\cos(nx)$ vaut alors $\pi(a_n^2+b_n^2)$. En évaluant la série en $0$, avec $S_3$ la somme des inverses des puissances quatrièmes,

$$
F(0)=\frac{32\pi^5}{9}+16\pi S_3+16\pi^3 S_1
$$

D’après la définition intégrale,

$$
F(0)=\int_0^{2\pi} f(-t)^2\,dt
$$

Sur $]0,2\pi[$, on a $f(-t)=(2\pi-t)^2$. Il vient

$$
F(0)=\frac{32\pi^5}{5}
$$

En reportant $S_1=\pi^2/6$, on trouve $16\pi S_3=8\pi^5/45$. Finalement,

$$
\boxed{\sum_{n=1}^{\infty}\frac1{n^4}=\frac{\pi^4}{90}}
$$

> [!METHODE]
> La réflexion conserve les coefficients cosinus et change le signe des coefficients sinus. Dans cette convolution, les deux familles de coefficients se retrouvent au carré dans le terme cosinus. La valeur en zéro relie alors leur somme à une intégrale calculable de deux façons. Conserver le facteur $\pi$ issu des intégrales trigonométriques et le facteur $2\pi$ du terme constant.

## Bilan

- **Sélectionner des rangs par congruence.** Partir du binôme et choisir des évaluations dont les puissances dépendent du reste. Refaire I.2 et II.3 avec d’autres coefficients de polynôme pour retrouver le rôle de la somme géométrique.
- **Regrouper des séries entières.** Justifier d’abord la convergence absolue, puis utiliser les phases ou les signes pour distinguer les classes. La partie III fait travailler cette méthode avec la série de l’exponentielle et les séries de sinus et cosinus.
- **Évaluer une série de Fourier.** Vérifier si le point choisi est un point de continuité et relever les valeurs des sinus et cosinus en ce point. Les évaluations en $0$ et $\pi$ illustrent ces deux contrôles.
- **Étudier une convolution périodique.** Scinder l’intégrale lorsque l’argument traverse le raccord. Pour la série, revoir les formules d’addition, les normalisations des coefficients et l’effet de la réflexion sur les termes sinus. La dernière question combine ces trois calculs.
