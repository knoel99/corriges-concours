# X TA — Deuxième épreuve de mathématiques 1989 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures calcule des sommes trigonométriques en les identifiant à des solutions de l’équation $-y''+\alpha^2y=f$ munie de conditions aux limites. La partie I étudie deux fonctions périodiques et leurs coefficients de Fourier. La partie II justifie le passage des séries aux équations, y compris pour un second membre qui présente un saut. La partie III résout les équations et en déduit les sommes. Les 25 sous-questions sont numérotées de Q1 à Q25, avec leur repère d’origine au début de chaque solution.

On prend comme coefficient constant la moyenne sur une période. Pour les entiers $n\geq 1$, les coefficients cosinus d’une fonction paire et les coefficients sinus d’une fonction impaire se calculent sur $[0,\pi]$ avec le facteur $2/\pi$.

## Partie I — Développements en séries de Fourier

### Q1

#### Solution

**I-1 a) — Graphe et régularité de $\varphi$.**

La parité donne, sur $[-\pi,\pi]$,

$$
\boxed{\varphi(t)=\frac{\pi}{2}-|t|}.
$$

Le tracé sur une période est la ligne brisée qui joint les points d’abscisses $-\pi$, $0$ et $\pi$.

```text
 π/2                ●
                  ╱   ╲
                ╱       ╲
   0          ╱           ╲
            ╱               ╲
          ╱                   ╲
−π/2    ●                       ●
       −π           0           π   t
```

On la répète par translations horizontales de longueur $2\pi$. Les valeurs coïncident aux raccords, donc **$\varphi$ est continue sur $\mathbb R$**. Les pentes successives sont $1$ et $-1$. La dérivée existe exactement hors de $\pi\mathbb Z$, car les deux pentes latérales diffèrent à chaque sommet.

### Q2

#### Solution

**I-1 b) — Coefficients de Fourier de $\varphi$.**

Les coefficients sinus sont nuls par parité. La moyenne est nulle, car

$$
\int_0^\pi \left(\frac{\pi}{2}-t\right)\,dt=0.
$$

Dans l’intégrale du coefficient cosinus, on fait une intégration par parties. Le terme de bord est nul, puisque $\sin(nt)$ s’annule en $0$ et en $\pi$.

$$
a_n=\frac{2}{\pi n}\int_0^\pi\sin(nt)\,dt.
$$

$$
\boxed{a_n=\frac{2(1-(-1)^n)}{\pi n^2}}.
$$

En particulier, $a_{2p+1}=4/(\pi(2p+1)^2)$ pour $p\geq 0$, et les coefficients d’indice pair sont nuls.

### Q3

#### Solution

**I-1 c) — Somme de la série de $\varphi$.**

Le théorème de convergence de Dirichlet s’applique à cette fonction périodique continue et de classe $\mathcal C^1$ par morceaux. La somme vaut $\varphi$ en tout point. Pour $-\pi\leq t\leq\pi$,

$$
\boxed{\frac{4}{\pi}\sum_{p=0}^\infty\frac{\cos((2p+1)t)}{(2p+1)^2}=\frac{\pi}{2}-|t|}.
$$

La série converge aussi normalement sur $\mathbb R$ par sommabilité des $|a_n|$.

### Q4

#### Solution

**I-2 a) — Graphe et régularité de $\psi$.**

L’imparité prolonge la formule $\psi(t)=-t$ à tout $]-\pi,\pi[$. La périodicité donne $\psi(-\pi)=\psi(\pi)$ et l’imparité donne $\psi(-\pi)=-\psi(\pi)$. La valeur aux deux bornes est donc nulle. Plus généralement, si $k\in\mathbb Z$ et $t$ appartient à $](2k-1)\pi,(2k+1)\pi[$,

$$
\boxed{\psi(t)=2k\pi-t}.
$$

Aux raccords,

$$
\boxed{\psi((2k+1)\pi)=0}.
$$

Le graphe sur une période est le segment ouvert de $(-\pi,\pi)$ à $(\pi,-\pi)$, complété par les points pleins $(-\pi,0)$ et $(\pi,0)$. Les cercles vides marquent les limites au raccord.

```text
 π      ○                       ○
            ╲
                ╲
 0      ●           ●           ●
                        ╲
                            ╲
−π      ○                       ○
       −π           0           π   t
```

On répète ce motif de période $2\pi$. À chaque multiple impair de $\pi$, la limite à gauche vaut $-\pi$ et celle à droite vaut $\pi$. La fonction est **discontinue en ces points** et **dérivable de dérivée $-1$ partout ailleurs**.

### Q5

#### Solution

**I-2 b) — Coefficients de Fourier de $\psi$.**

La moyenne sur une période et les coefficients cosinus sont nuls par imparité. Pour $n\geq1$, une intégration par parties donne

$$
b_n=\frac{2}{\pi}\int_0^\pi(-t)\sin(nt)\,dt.
$$

$$
b_n=\frac{2}{\pi}\left[\frac{t\cos(nt)}{n}-\frac{\sin(nt)}{n^2}\right]_0^\pi.
$$

$$
\boxed{b_n=\frac{2(-1)^n}{n}}.
$$

### Q6

#### Solution

**I-2 c) — Somme de la série de $\psi$.**

Par le théorème de Dirichlet, la somme vaut $-t$ pour $-\pi<t<\pi$. Aux points $-\pi$ et $\pi$, elle vaut la demi-somme des limites latérales, soit zéro. Chaque terme sinus est d’ailleurs nul aux deux bornes. Ainsi, **la somme sur $[-\pi,\pi]$ est $\psi(t)$**.

$$
2\sum_{n=1}^\infty\frac{(-1)^n\sin(nt)}{n}=\psi(t).
$$

## Partie II — Équations différentielles vérifiées par les fonctions $C$ et $S$

Pour $n\geq1$, les dénominateurs $n^2+\alpha^2$ sont strictement positifs, y compris pour $\alpha=0$. On note

$$
C(t)=\sum_{n=1}^\infty\frac{a_n\cos(nt)}{n^2+\alpha^2}.
$$

$$
S(t)=\sum_{n=1}^\infty\frac{b_n\sin(nt)}{n^2+\alpha^2}.
$$

### Q7

#### Solution

**II-1 a) — Définition et symétries.**

Si $|a_n|\leq M$ et $|b_n|\leq M$ pour tout $n$, chacun des deux termes généraux est majoré en valeur absolue par $M/n^2$. Les deux séries convergent donc absolument en tout $t\in\mathbb R$. La parité et la périodicité des sommes partielles passent à la limite. **Les deux sommes sont $2\pi$-périodiques, $C$ est paire et $S$ est impaire.**

### Q8

#### Solution

**II-1 b) — Convergence normale, continuité et moyennes.**

Le majorant $M/n^2$ est uniforme en $t$, donc la convergence est normale sur $\mathbb R$. Elle est ainsi uniforme et **$C$ et $S$ sont continues**. L’intégration terme à terme sur $[0,\pi]$ donne

$$
\boxed{\frac1\pi\int_0^\pi C(t)\,dt=0}.
$$

$$
\boxed{\frac1\pi\int_0^\pi S(t)\,dt=\frac{2}{\pi}\sum_{\substack{n\geq1\\ n\ \mathrm{impair}}}\frac{b_n}{n(n^2+\alpha^2)}}.
$$

La moyenne de $S$ sur $[0,\pi]$ annoncée nulle dans l’énoncé vaut $2/(\pi(1+\alpha^2))$ lorsque $b_1=1$ et que tous les autres $b_n$ sont nuls. **La moyenne de $S$ est nulle sur une période entière**, par imparité.

### Q9

#### Solution

**II-2 a) — Première dérivation.**

Les normes uniformes des termes de $C$ et $S$ sont majorées par $|a_n|/n^2$ et $|b_n|/n^2$. Ces majorants sont sommables puisque $\sum |a_n|/n$ et $\sum |b_n|/n$ convergent. Les normes des premières dérivées sont majorées respectivement par $|a_n|/n$ et $|b_n|/n$, grâce à l’inégalité

$$
\frac{n}{n^2+\alpha^2}\leq\frac1n.
$$

Le théorème de dérivation terme à terme donne **$C,S\in\mathcal C^1(\mathbb R)$** et

$$
\boxed{C'(t)=-\sum_{n=1}^\infty\frac{na_n\sin(nt)}{n^2+\alpha^2}}.
$$

$$
\boxed{S'(t)=\sum_{n=1}^\infty\frac{nb_n\cos(nt)}{n^2+\alpha^2}}.
$$

### Q10

#### Solution

**II-2 b) — Seconde dérivation.**

La convergence de $\sum |a_n|$ et de $\sum |b_n|$ implique les hypothèses de Q9. Puisque $n^2/(n^2+\alpha^2)\leq 1$, les séries des secondes dérivées convergent normalement. On obtient **$C,S\in\mathcal C^2(\mathbb R)$** avec

$$
C''(t)=-\sum_{n=1}^\infty\frac{n^2a_n\cos(nt)}{n^2+\alpha^2}.
$$

$$
S''(t)=-\sum_{n=1}^\infty\frac{n^2b_n\sin(nt)}{n^2+\alpha^2}.
$$

### Q11

#### Solution

**II-3 a) — Régularité sous les hypothèses sur $\varphi$ et $\psi$.**

Ici $\varphi$ et $\psi$ sont $2\pi$-périodiques, continues et $\mathcal C^1$ par morceaux. La fonction $\varphi$ est paire de moyenne nulle et $\psi$ est impaire. On intègre par parties sur chaque morceau de $[0,\pi]$. Les termes aux raccords s’annulent par continuité. Aux extrémités, $\sin(nt)$ et $\psi(t)$ s’annulent. On trouve

$$
na_n=-\frac{2}{\pi}\int_0^\pi\varphi'(t)\sin(nt)\,dt.
$$

$$
nb_n=\frac{2}{\pi}\int_0^\pi\psi'(t)\cos(nt)\,dt.
$$

Pour une fonction $h$ continue par morceaux sur $[0,\pi]$, posons $c_n=(2/\pi)\int_0^\pi h(t)u_n(t)\,dt$, où les $u_n$ sont tous les sinus $\sin(nt)$ ou tous les cosinus $\cos(nt)$ d’indice $n\geq1$. L’orthogonalité, en développant l’intégrale du carré de $h-\sum_{n=1}^N c_nu_n$, donne l’inégalité de Bessel

$$
\sum_{n=1}^N c_n^2\leq\frac{2}{\pi}\int_0^\pi h(t)^2\,dt.
$$

Appliquée aux dérivées par morceaux, elle rend les suites $(na_n)$ et $(nb_n)$ de carré sommable. Cauchy–Schwarz, avec la suite de carré sommable $(1/n)$, donne la convergence de $\sum |a_n|$ et de $\sum |b_n|$. **Par Q10, $C$ et $S$ sont de classe $\mathcal C^2$ sur $\mathbb R$.**

### Q12

#### Solution

**II-3 b) — Équation et conditions aux limites pour $C$.**

En combinant les séries normalement convergentes de $-C''$ et de $\alpha^2C$, on annule le dénominateur $n^2+\alpha^2$. La série de Fourier résultante a pour somme $\varphi$ par le théorème de Dirichlet.

$$
\boxed{-C''(t)+\alpha^2C(t)=\varphi(t)}.
$$

La formule de Q9 annule la dérivée aux deux bornes, par les facteurs $\sin(nt)$.

$$
\boxed{C'(0)=0}.
$$

$$
\boxed{C'(\pi)=0}.
$$

### Q13

#### Solution

**II-3 c) — Équation et conditions aux limites pour $S$.**

Les coefficients de la série de $-S''+\alpha^2S$ sont les $b_n$ de $\psi$. La combinaison terme à terme est licite par convergence normale et la somme est donnée par Dirichlet.

$$
\boxed{-S''(t)+\alpha^2S(t)=\psi(t)}.
$$

Les sinus de la série de $S$ s’annulent aux bornes.

$$
\boxed{S(0)=0}.
$$

$$
\boxed{S(\pi)=0}.
$$

### Q14

#### Solution

**II-4 a) — Propriétés de la primitive $\chi$.**

On suppose désormais $\psi$ impaire, $2\pi$-périodique, continue sur $[0,\pi[$ et munie d’une limite à gauche en $\pi$. Elle est bornée par ces hypothèses et les symétries, donc $\chi(t)=\int_0^t\psi(x)\,dx$ est continue, même lipschitzienne. Le changement de variable $x=-u$ et l’imparité de $\psi$ donnent $\chi(-t)=\chi(t)$. De plus, l’intégrale de $\psi$ sur toute période est égale à son intégrale sur $[-\pi,\pi]$, nulle par imparité. Par conséquent,

$$
\chi(t+2\pi)-\chi(t)=0.
$$

La fonction $\psi$ est continue sur $]-\pi,\pi[$, donc $\chi'=\psi$ sur cet intervalle. Cette dérivée possède des limites unilatérales aux deux bornes. **$\chi$ est paire, $2\pi$-périodique, continue sur $\mathbb R$ et de classe $\mathcal C^1$ par morceaux.**

### Q15

#### Solution

**II-4 b) — Coefficients cosinus de $\varphi=\chi-a_0$.**

On note $a_0$ la moyenne de $\chi$ sur $[-\pi,\pi]$. La fonction $\varphi$ est donc paire et de moyenne nulle. Sur $[0,\pi]$, on intègre son coefficient cosinus par parties, puisque $\varphi'=\psi$ sur $]0,\pi[$ avec une limite à gauche en $\pi$. Le terme de bord est nul.

$$
a_n=-\frac{2}{\pi n}\int_0^\pi\psi(t)\sin(nt)\,dt.
$$

$$
\boxed{a_n=-\frac{b_n}{n}}.
$$

### Q16

#### Solution

**II-4 c) — Développement de $\varphi$ et sommabilité.**

La fonction $\psi$ est bornée et continue par morceaux sur $[0,\pi]$. L’inégalité de Bessel de Q11 s’applique à ses coefficients sinus. Ainsi $\sum b_n^2$ converge et Cauchy–Schwarz donne **la convergence de $\sum |b_n|/n$**. La série cosinus obtenue en Q15 converge donc normalement. Comme $\varphi$ est continue et $\mathcal C^1$ par morceaux, le théorème de Dirichlet identifie sa somme en tout point.

$$
\boxed{\varphi(t)=-\sum_{n=1}^\infty\frac{b_n\cos(nt)}{n}}.
$$

### Q17

#### Solution

**II-4 d) — Équation et ordre de régularité pour $C$.**

On applique Q10 à la série de $C$ dont les coefficients sont $a_n=-b_n/n$. Ils sont absolument sommables par Q16. Par la même combinaison terme à terme qu’en Q12, on obtient sur $\mathbb R$

$$
\boxed{-C''+\alpha^2C=\varphi}.
$$

Sur $[0,\pi[$, $\varphi$ est de classe $\mathcal C^1$. L’égalité $C''=\alpha^2C-\varphi$ donne une dérivée continue de $C''$ sur cet intervalle. **$C$ est de classe $\mathcal C^2$ sur $\mathbb R$ et de classe $\mathcal C^3$ sur $[0,\pi[$.**

### Q18

#### Solution

**II-4 e) — Équation et conditions aux limites pour $S$.**

En dérivant la série de $C$ une fois, par Q9 appliquée aux coefficients $-b_n/n$, on obtient **$S=C'$** sur $\mathbb R$. Ainsi $S$ est de classe $\mathcal C^1$ sur $\mathbb R$ et de classe $\mathcal C^2$ sur $[0,\pi[$. On dérive l’équation de Q17 sur cet intervalle, où $\varphi'=\psi$.

$$
\boxed{-S''+\alpha^2S=\psi}.
$$

Les termes sinus donnent $S(0)=S(\pi)=0$. Par continuité globale de $S$,

$$
\boxed{\lim_{t\to\pi^-}S(t)=0}.
$$

## Partie III — Applications aux calculs de sommes de séries du type (1) ou (2)

### Q19

#### Solution

**III-1 a) — Série cosinus pour $\alpha>0$.**

On reprend la fonction $\varphi$ de I-1. Posons $m=\pi/2$ et $x=t-m$. Sur $[0,\pi]$, le second membre est $-x$. La solution générale de $-y''+\alpha^2 y=-x$ est

$$
y(t)=-\frac{x}{\alpha^2}+A\cosh(\alpha x)+B\sinh(\alpha x).
$$

En appliquant les conditions $y'(0)=0$ et $y'(\pi)=0$ à la dérivée, leur différence donne $2\alpha A\sinh(\alpha m)=0$, donc $A=0$. L’une ou l’autre donne $B=1/(\alpha^3\cosh(\alpha m))$. L’unique solution est

$$
\boxed{f_\alpha(t)=-\frac{x}{\alpha^2}+\frac{\sinh(\alpha x)}{\alpha^3\cosh(\alpha m)}}.
$$

Elle a une moyenne nulle, car l’expression en $x$ est impaire sur $[-m,m]$. D’après Q12, $C=f_\alpha$ sur $[0,\pi]$. En employant les coefficients de Q2, on obtient, pour $0\leq t\leq\pi$,

$$
\boxed{\sum_{p=0}^\infty\frac{\cos((2p+1)t)}{(2p+1)^2((2p+1)^2+\alpha^2)}=\frac{\pi}{4}\left(-\frac{x}{\alpha^2}+\frac{\sinh(\alpha x)}{\alpha^3\cosh(\alpha m)}\right)}.
$$

### Q20

#### Solution

**III-1 b) — Série cosinus pour $\alpha=0$.**

Avec les mêmes notations, l’équation est $y''=x$ et sa solution générale s’écrit $x^3/6+Ax+B$. Les deux conditions sur la dérivée donnent chacune $A=-m^2/2$. Les termes impairs ont une moyenne nulle, donc la condition de moyenne impose $B=0$.

$$
\boxed{f_0(t)=\frac{x^3}{6}-\frac{m^2x}{2}}.
$$

Pour $\alpha=0$, Q12 donne l’équation et les deux conditions sur la dérivée, tandis que Q8 donne la moyenne nulle de $C$. Cette somme est donc $f_0$. Pour $0\leq t\leq\pi$,

$$
\boxed{\sum_{p=0}^\infty\frac{\cos((2p+1)t)}{(2p+1)^4}=\frac{\pi}{4}\left(\frac{x^3}{6}-\frac{m^2x}{2}\right)}.
$$

### Q21

#### Solution

**III-1 c) — Passage à la limite.**

Pour $\alpha\geq0$, le terme de (3) est majoré en module par $(2p+1)^{-4}$, indépendamment de $t$ et de $\alpha$. La limite à $\alpha=0$ passe donc sous le signe somme. D’autre part, les développements limités au voisinage de zéro donnent, pour tout $x\in[-m,m]$,

$$
\frac{\sinh(\alpha x)}{\cosh(\alpha m)}=\alpha x+\alpha^3\left(\frac{x^3}{6}-\frac{m^2x}{2}\right)+O(\alpha^5).
$$

Dans $f_\alpha$, le terme $\alpha x$ ainsi obtenu annule exactement $-x/\alpha^2$ après division par $\alpha^3$. Il reste

$$
\lim_{\alpha\to0^+}f_\alpha(t)=\frac{x^3}{6}-\frac{m^2x}{2}.
$$

**La limite de (3) redonne la somme de Q20.**

### Q22

#### Solution

**III-2 a) — Série sinus pour $\alpha>0$.**

On reprend la fonction $\psi$ de I-2. Sur $[0,\pi[$, le second membre est $-t$. La solution générale est

$$
y(t)=-\frac{t}{\alpha^2}+A\cosh(\alpha t)+B\sinh(\alpha t).
$$

La condition $y(0)=0$ fixe $A=0$. La limite nulle en $\pi$ fixe $B=\pi/(\alpha^2\sinh(\alpha\pi))$. L’unique solution est

$$
\boxed{g_\alpha(t)=-\frac{t}{\alpha^2}+\frac{\pi\sinh(\alpha t)}{\alpha^2\sinh(\alpha\pi)}}.
$$

La fonction $S$ de Q18 satisfait ces conditions, donc coïncide avec $g_\alpha$ sur $[0,\pi[$. Le membre de droite se prolonge à $\pi$ par continuité, comme $S$. En utilisant Q5, on en déduit, sur $[0,\pi]$,

$$
\boxed{\sum_{n=1}^\infty\frac{(-1)^n\sin(nt)}{n(n^2+\alpha^2)}=\frac{1}{2\alpha^2}\left(\frac{\pi\sinh(\alpha t)}{\sinh(\alpha\pi)}-t\right)}.
$$

### Q23

#### Solution

**III-2 b) — Série sinus pour $\alpha=0$.**

L’équation devient $y''=t$ sur $[0,\pi[$. En intégrant deux fois, la solution générale est $t^3/6+At+B$. La valeur en zéro donne $B=0$, puis la limite en $\pi$ donne $A=-\pi^2/6$. Le résultat de Q18 s’applique encore à $\alpha=0$, donc

$$
S(t)=\frac{t^3-\pi^2t}{6}.
$$

L’égalité se prolonge à $\pi$ par continuité. Avec les coefficients de Q5, on trouve, pour $0\leq t\leq\pi$,

$$
\boxed{\sum_{n=1}^\infty\frac{(-1)^n\sin(nt)}{n^3}=\frac{t^3-\pi^2t}{12}}.
$$

### Q24

#### Solution

**III-3 a) — Série (5).**

La série (3) est celle de $(\pi/4)f_\alpha$. On peut la dériver deux fois par Q11 appliquée à $\varphi$, ou parce que ses termes dérivés deux fois sont majorés par $(2p+1)^{-2}$ et que les séries d’ordre inférieur convergent normalement. Le facteur $-(2p+1)^2$ annule une puissance du dénominateur. Ainsi (5) vaut $-(\pi/4)f_\alpha''(t)$. Pour $0\leq t\leq\pi$,

$$
\boxed{\sum_{p=0}^\infty\frac{\cos((2p+1)t)}{(2p+1)^2+\alpha^2}=\frac{\pi\sinh(\alpha(m-t))}{4\alpha\cosh(\alpha m)}}.
$$

### Q25

#### Solution

**III-3 b) — Série (6).**

La dérivée terme à terme de (4) est justifiée par le majorant $1/n^2$ de ses termes dérivés. Elle donne les termes de (6) à partir de l’indice $1$, donc la somme de cette série vaut $1/\alpha^2+g_\alpha'(t)/2$. L’égalité des dérivées obtenue sur $]0,\pi[$ s’étend aux bornes, car la série dérivée converge uniformément et l’expression de $g_\alpha'$ admet un prolongement continu. Pour $0\leq t\leq\pi$,

$$
\boxed{\sum_{n=0}^\infty\frac{(-1)^n\cos(nt)}{n^2+\alpha^2}=\frac{1}{2\alpha^2}+\frac{\pi\cosh(\alpha t)}{2\alpha\sinh(\alpha\pi)}}.
$$

## Bilan

La division des coefficients de Fourier par $n^2+\alpha^2$ construit les solutions $C$ et $S$. La série cosinus impose des dérivées nulles aux bornes, tandis que la série sinus impose des valeurs nulles. Au cas $\alpha=0$, la moyenne fixe la constante du problème à dérivées imposées. Pour le second membre en dents de scie, le passage par une primitive continue justifie l’équation de $S$ jusqu’en $0$ et sur $[0,\pi[$, avec raccord continu en $\pi$. Les sommes (3) à (6) résultent des deux résolutions et de dérivations terme à terme.
