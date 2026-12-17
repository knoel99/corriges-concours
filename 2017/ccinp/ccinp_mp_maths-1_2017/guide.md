# CCINP MP — Mathématiques 1 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux exercices et un problème, 22 questions. **Exercice 1** : différentiabilité et matrices jacobiennes de $f(x,y)=\sin(x^2-y^2)$ et $g(x,y)=(x+y,x-y)$, composition. **Exercice 2** : familles sommables sur $\mathbb N^*\times\mathbb N^*$ (somme $\pi^4/36$, divergence par partition selon $p+q$). **Problème** : séries trigonométriques — convergence normale, lien avec les coefficients $\alpha_n,\beta_n$, exemple fondamental $f(x)=x^2$ sur $[-\pi,\pi]$ et sommes de séries remarquables ($\pi^2/6$, $\pi^2/12$, $\pi^2/8$). Questions les plus accessibles : Q1–Q3, Q5–Q6, Q9–Q10, Q13, Q19–Q20. Durée : environ 40 min par exercice, le reste pour le problème.

---

# EXERCICE 1 — Différentiabilité, matrices jacobiennes

### Q1

> [!INDICATION]
> $C^1$ implique différentiable. Jacobienne de $f$ : ligne des dérivées partielles ; $g$ est linéaire donc sa jacobienne est constante.

> [!PIEGE]
> L'existence de dérivées partielles seules n'assurerait pas la différentiabilité : ici c'est le caractère $C^1$ qui conclut. La jacobienne de $f$ est une matrice $1\times2$.

#### Solution

$J_f(x,y)=\begin{pmatrix}2x\cos(x^2-y^2)&-2y\cos(x^2-y^2)\end{pmatrix}$ et $J_g(x,y)=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$.

### Q2

> [!INDICATION]
> Méthode 1 : calculer $f\circ g$ explicitement, $(x+y)^2-(x-y)^2=4xy$. Méthode 2 : $J_{f\circ g}(x,y)=J_f(g(x,y))\,J_g(x,y)$, puis appliquer au vecteur $(u,v)$.

> [!PIEGE]
> Ne pas confondre le point $(x,y)$ et le vecteur $(u,v)$ : la différentielle en $(x,y)$ est une application linéaire de $(u,v)$.

#### Solution

Les deux méthodes donnent $d(f\circ g)(x,y)\cdot(u,v)=4(yu+xv)\cos(4xy)$.

---

# EXERCICE 2 — Familles sommables

### Q3

> [!INDICATION]
> Famille à termes positifs : utiliser le théorème de produit (Fubini discret) avec $\sum 1/n^2=\pi^2/6$.

> [!METHODE]
> Pour une famille double positive, $\sum_{(p,q)}u_pv_q=\left(\sum_p u_p\right)\left(\sum_q v_q\right)$ dès que l'une des deux séries converge (ici les deux).

#### Solution

$\sum_{(p,q)\in A}\frac{1}{p^2q^2}=\left(\frac{\pi^2}{6}\right)^2=\frac{\pi^4}{36}$.

### Q4

> [!INDICATION]
> Partitionner $A$ selon les valeurs de $p+q=n$ : le « diagonal » $D_n$ a $n-1$ éléments et chaque terme y vaut $1/n^2$. Conclure par comparaison à une série de Riemann divergente.

> [!METHODE]
> Pour une famille positive, toute sous-famille minore la somme totale : c'est le lemme qui fait diverger ici.

#### Solution

$\sum_{(p,q)}\frac{1}{(p+q)^2}\ge\sum_{n\ge2}\frac{n-1}{n^2}=+\infty$ car $\frac{n-1}{n^2}\sim\frac1n$. Famille non sommable.

---

# PROBLÈME — Séries trigonométriques

## Partie I — Exemples

### Q5

> [!INDICATION]
> Weierstrass avec $\frac1{2^n}+\frac1{3^n}$. Pour la somme, écrire $\sum e^{inx}/p^n$ comme une série géométrique de raison $e^{ix}/p$ ($p\ge2$), puis prendre partie réelle et partie imaginaire.

> [!METHODE]
> Pour sommer $\sum\cos(nx)/p^n$ et $\sum\sin(nx)/p^n$ en une seule fois, passer par la série complexe $\sum (e^{ix}/p)^n=\frac{1}{1-e^{ix}/p}$ et lire les parties réelle et imaginaire.

> [!PIEGE]
> La partie réelle de $1/z$ n'est pas $1/\operatorname{Re}(z)$ : il faut écrire $\frac{p}{p-e^{ix}}=\frac{p(p-e^{-ix})}{|p-e^{ix}|^2}$.

#### Solution

Convergence normale. $\sum\frac{\cos(nx)}{p^n}=\frac{p(p-\cos x)}{p^2-2p\cos x+1}$, $\sum\frac{\sin(nx)}{p^n}=\frac{p\sin x}{p^2-2p\cos x+1}$ ; la somme demandée vaut $\frac{2(2-\cos x)}{5-4\cos x}+\frac{3\sin x}{10-6\cos x}$.

### Q6

> [!INDICATION]
> Remarquer que $\phi(x)=\operatorname{Re}(e^{e^{ix}})$, puis développer l'exponentielle en série entière.

> [!METHODE]
> $e^{\cos x}\cos(\sin x)=\operatorname{Re}(e^{\cos x+i\sin x})=\operatorname{Re}(e^{e^{ix}})$ ; la série $\sum e^{inx}/n!$ converge normalement, donc on peut prendre la partie réelle terme à terme.

#### Solution

$\phi(x)=\sum_{n=0}^{+\infty}\frac{\cos(nx)}{n!}$.

### Q7

> [!INDICATION]
> Il suffit de trouver $x$ où la série diverge. En $x=0$, $\cos(nx)=1$ : prendre $(a_n)$ tendant vers $0$ à série divergente.

> [!PIEGE]
> Ne pas confondre « non convergence normale » et « non convergence simple » : ici c'est la convergence simple qui échoue.

#### Solution

$a_n=\frac1{n+1}$ convient : en $x=0$, $\sum a_n=+\infty$.

### Q8

> [!INDICATION]
> La convergence normale exige $\sum\sup_x|u_n(x)|<+\infty$. Ici le sup vaut $1/\sqrt n$ et la série de Riemann diverge.

> [!PIEGE]
> Majorer $|\sin(nx)|$ par $1$ ne conclut rien : il faut la série des sup, pas le sup de la série.

#### Solution

$\sup_x|\sin(nx)/\sqrt n|=1/\sqrt n$, $\sum n^{-1/2}$ diverge : pas de convergence normale.

## Partie II — Propriétés

### Q9

> [!INDICATION]
> Weierstrass : $|a_n\cos(nx)+b_n\sin(nx)|\le|a_n|+|b_n|$ et $\sum(|a_n|+|b_n|)$ converge par hypothèse.

#### Solution

Convergence normale sur $\mathbb R$.

### Q10

> [!INDICATION]
> Factoriser : $a\cos x+b\sin x=R\cos(x-\varphi)$ avec $R=\sqrt{a^2+b^2}$. (Variante : Cauchy-Schwarz sur $(a,b)\cdot(\cos x,\sin x)$, avec le cas d'égalité.)

> [!METHODE]
> C'est la formule de transformation $a\cos x+b\sin x=R\cos(x-\varphi)$ $a\cos x+b\sin x=R\cos(x-\varphi)$ avec $R=\sqrt{a^2+b^2}$ et $\tan\varphi=b/a$ ; le max de la valeur absolue est $R$, atteint quand $\cos(x-\varphi)=\pm1$.

#### Solution

$\max_x|a\cos x+b\sin x|=\sqrt{a^2+b^2}$, atteint pour $x=\varphi$ mod $2\pi$.

### Q11

> [!INDICATION]
> La convergence normale donne $\sum M_n<+\infty$, $M_n=\sup_x|a_n\cos(nx)+b_n\sin(nx)|=\sqrt{a_n^2+b_n^2}$ (Q10). En déduire $a_n,b_n\to0$ puis $\sum|a_n|\le\sum M_n<+\infty$.

> [!PIEGE]
> « $a_n\cos(nx)+b_n\sin(nx)\to0$ pour chaque $x$ » n'entraîne pas $a_n\to0$ seul : c'est la convergence **uniforme** du terme général (donnée par la normale) qui conclut, via Q10.

#### Solution

$a_n\to0$, $b_n\to0$, et $\sum|a_n|$, $\sum|b_n|$ convergent.

### Q12

> [!INDICATION]
> Deux ingrédients : continuité de chaque terme, et convergence uniforme (entraînée par la normale). La périodicité se lit sur chaque terme.

> [!METHODE]
> Théorème de continuité des sommes de séries de fonctions : continuité des termes + convergence uniforme sur tout segment (ici sur $\mathbb R$) ⇒ continuité de la somme.

#### Solution

$f$ est continue et $2\pi$-périodique : $f\in C_{2\pi}$.

### Q13

> [!INDICATION]
> Linéariser $\cos^2(nx)=\frac{1+\cos(2nx)}2$ pour $n\ge1$ ; le cas $n=0$ est direct. Pour la seconde intégrale, parité.

#### Solution

$\int_{-\pi}^{\pi}\cos^2(nx)dx=\pi$ ($n\ge1$), $=2\pi$ ($n=0$) ; $\int_{-\pi}^{\pi}\sin(kx)\cos(nx)dx=0$ pour $k\neq n$.

### Q14

> [!INDICATION]
> Intervertir somme et intégrale (justifiée par la convergence normale, donc uniforme sur $[-\pi,\pi]$), puis utiliser l'orthogonalité : $\int\cos(kx)\cos(nx)=\pi\delta_{kn}$ et $\int\sin(kx)\cos(nx)=0$.

> [!PIEGE]
> Ne pas oublier le cas $n=0$ : $\int_{-\pi}^{\pi}1\,dx=2\pi$, d'où le facteur $2$ dans $\alpha_0(f)=2a_0$.

#### Solution

$\alpha_n(f)=a_n$ pour $n\ge1$, et $\alpha_0(f)=2a_0$.

### Q15

> [!INDICATION]
> Appliquer Q14 à $g$ elle-même : ses coefficients trigonométriques sont $\alpha_0(f)/2$, $\alpha_k(f)$, $\beta_k(f)$.

> [!PIEGE]
> Ici $f$ est seulement continue $2\pi$-périodique (l'hypothèse de Q14 n'est plus supposée) : c'est $g$, somme normalement convergente, qui joue le rôle de « $f$ » dans Q14.

#### Solution

$\alpha_n(g)=\alpha_n(f)$ et $\beta_n(g)=\beta_n(f)$ pour tout $n\ge0$.

### Q16

> [!INDICATION]
> Poser $h=f-g$, vérifier que $h\in C_{2\pi}$ et que tous ses coefficients sont nuls, conclure avec l'admis.

> [!PIEGE]
> Ne pas oublier de justifier que $h$ est continue $2\pi$-périodique avant d'appliquer l'admis.

#### Solution

$h\equiv0$, donc $g=f$ sur $\mathbb R$.

### Q17

> [!INDICATION]
> Si $f$ est paire, $f(x)\sin(nx)$ est impaire : intégrale nulle sur un segment symétrique. Pour $\alpha_n$, couper en deux et recoller.

#### Solution

$\beta_n(f)=0$ et $\alpha_n(f)=\frac2\pi\int_0^{\pi}f(x)\cos(nx)dx$.

### Q18

> [!INDICATION]
> Tracer des paraboles $x^2$ sur chaque $[(2k-1)\pi,(2k+1)\pi]$ (raccords continus car $f(-\pi)=f(\pi)$). Coefficients : $\beta_n=0$, $\alpha_0=\frac1\pi\int_{-\pi}^{\pi}x^2dx$, et $\alpha_n$ par deux intégrations par parties. La série $\pi^2/3+\sum 4(-1)^n\cos(nx)/n^2$ converge normalement car $\sum 4/n^2<+\infty$.

> [!METHODE]
> Détail du calcul : $\int_0^\pi x^2\cos(nx)dx=\left[\frac{x^2\sin(nx)}n\right]_0^\pi-\frac2n\int_0^\pi x\sin(nx)dx=\frac{2\pi(-1)^n}{n^2}$ ; multiplier par $\frac2\pi$ (Q17) donne $\alpha_n(f)=\frac{4(-1)^n}{n^2}$.

> [!PIEGE]
> Beaucoup d'erreurs de calcul ici, et elles coûtent cher à Q19 : poser soigneusement les deux IPP.

#### Solution

$\alpha_0(f)=\frac{2\pi^2}{3}$, $\alpha_n(f)=\frac{4(-1)^n}{n^2}$, $\beta_n(f)=0$ ; $f(x)=\frac{\pi^2}{3}+\sum_{n\ge1}\frac{4(-1)^n}{n^2}\cos(nx)$, convergence normale sur $\mathbb R$.

### Q19

> [!INDICATION]
> Évaluer la formule de Q18 en $x=\pi$ (où $(-1)^n\cos(n\pi)=1$) puis en $x=0$. Pour les impairs, retrancher la sous-famille paire de $\sum 1/n^2$.

#### Solution

$\sum\frac1{n^2}=\frac{\pi^2}{6}$, $\sum\frac{(-1)^n}{n^2}=-\frac{\pi^2}{12}$, $\sum_{n\ge0}\frac1{(2n+1)^2}=\frac{\pi^2}{8}$.

### Q20

> [!INDICATION]
> Intégrabilité : équivalent $1$ en $0$. Développement en série entière de $\ln(1+x)$, diviser par $x$. Pour intervertir : les sommes partielles de la série alternée sont majorées par $1$ (premier terme), donc convergence dominée sur $[0,1]$.

> [!PIEGE]
> Le seul fait d'être développable en série entière ne justifie pas l'interversion sur $[0,1]$ (la convergence n'y est pas normale) : c'est la domination par $1$ qui marche.

#### Solution

$\int_0^1\frac{\ln(1+x)}xdx=\sum_{n\ge1}\frac{(-1)^{n+1}}{n^2}=\frac{\pi^2}{12}$.

### Q21

> [!INDICATION]
> Contre-exemple : la fonction $x^2$ périodique de Q18, somme normalement convergente mais non dérivable aux points anguleux $(2k+1)\pi$. Condition suffisante : théorème de dérivation terme à terme avec $\sum n|a_n|$ et $\sum n|b_n|$ convergentes.

> [!METHODE]
> Théorème de dérivation des séries de fonctions : si les termes sont $C^1$, si la série dérivée converge normalement (ici grâce à $\sum n|a_n|$, $\sum n|b_n|$) et si la série converge simplement en un point, alors la somme est $C^1$ et on dérive terme à terme.

#### Solution

Non. Si $\sum n|a_n|<+\infty$ et $\sum n|b_n|<+\infty$, la série dérivée converge normalement, donc la somme est $C^1$.

### Q22

> [!INDICATION]
> Même technique qu'en Q5 avec $p=3$, mais la somme démarre à $n=1$ : $\sum_{n\ge1}z^n=\frac{z}{1-z}$.

#### Solution

$\sum_{n=1}^{+\infty}\frac{\cos(nx)}{3^n}=\operatorname{Re}\frac{e^{ix}}{3-e^{ix}}=\frac{3\cos x-1}{10-6\cos x}$.

---

## Bilan

- Exercice 1 : $d(f\circ g)=J_f(g)\,J_g$ (chain rule matricielle) ; le calcul direct $f\circ g=\sin(4xy)$ sert de vérification.
- Exercice 2 : produit de familles sommables ($\pi^4/36$) ; divergence par partition selon $p+q=n$ ($n-1$ termes en $1/n^2$).
- Problème : Weierstrass pour la convergence normale ; le cœur est le double rôle de Q10 ($\sup_x|a\cos x+b\sin x|=\sqrt{a^2+b^2}$) dans Q11 ; orthogonalité des cosinus pour Q14 ; l'exemple $f=x^2$ donne $\alpha_n=4(-1)^n/n^2$ et toutes les sommes classiques ($\pi^2/6$, $-\pi^2/12$, $\pi^2/8$, $\pi^2/12$).
- Pièges relevés par le jury : places des valeurs absolues dans les majorations (Q5, Q8, Q9), interversion somme/intégrale à justifier (Q14, Q20), continuité de $h=f-g$ (Q16), facteur $1/\pi$ (Q17).
- Formules à retenir : $\max_x|a\cos x+b\sin x|=\sqrt{a^2+b^2}$ (Q10) ; $f=x^2$ périodique $=\frac{\pi^2}{3}+4\sum\frac{(-1)^n}{n^2}\cos(nx)$ (Q18) ; $\sum\frac{\cos(nx)}{p^n}=\frac{p(p-\cos x)}{p^2-2p\cos x+1}$ (Q5) ; $\sum_{n\ge1}\frac{\cos(nx)}{p^n}=\frac{p\cos x-1}{p^2-2p\cos x+1}$ pour $p>1$ (Q22).
- Conseils de rédaction du jury : citer tous les théorèmes (Weierstrass, convergence dominée, dérivation terme à terme), rappeler les hypothèses au moment où elles servent, souligner ou encadrer les résultats, et réutiliser les questions précédentes (Q10 sert à Q11, Q14 à Q15, Q18 à Q19 et Q21).
