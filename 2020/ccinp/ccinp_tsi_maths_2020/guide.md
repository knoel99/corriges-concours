# CCINP TSI — Maths 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5062c38c12950250d4fb604581be002aa181d06d#diff-5f19f3a6486a751662e76fdcfc4643b1aa4ef716ffa164696536f33e1dfee572) |

## Présentation du sujet

Épreuve spécifique de mathématiques de la filière TSI, durée 4 heures, calculatrices interdites. Le sujet comporte **trois problèmes indépendants**, de difficulté progressive, pour 42 questions au total.

- **Problème 1 (questions 1 à 13)** : algèbre bilinéaire euclidienne et analyse de Fourier. On construit le produit scalaire usuel $\phi(f,g) = \frac{1}{2\pi}\int_0^{2\pi} f(t)g(t)\,\mathrm{d}t$ sur l'espace $E$ des fonctions $C^1$ et $2\pi$-périodiques, on relie la projection orthogonale sur la droite $\operatorname{Vect}(\cos(kx))$ au coefficient de Fourier $a_k$, puis on calcule explicitement la série de Fourier de $f(x) = |\sin(2x)|$ et on en déduit la somme de la série $\sum (-1)^n/(4n^2-1)$.
- **Problème 2 (questions 14 à 23)** : algèbre linéaire. Un endomorphisme $f$ vérifie la relation $f^2 = \frac{1}{2}(f + \mathrm{Id})$ ; on en déduit son inverse, une décomposition de $E$ en somme directe de noyaux, puis une formule explicite des puissances $f^n = a_n f + b_n\mathrm{Id}$ et les limites de $(a_n)$, $(b_n)$.
- **Problème 3 (questions 24 à 42)** : intégration et équations différentielles. Convergence et calcul des intégrales gaussiennes $I_n = \int_{-\infty}^{+\infty} t^n e^{-t^2}\,\mathrm{d}t$ ; étude d'une fonction de deux variables $F(x,y) = \frac{1}{\sqrt{\pi}}\int_{-\infty}^{+\infty}(t-x)^2(t-y)^2 e^{-t^2}\,\mathrm{d}t$ (points critiques, extremum local) ; puis dérivation sous le signe somme de $S(x) = \int_0^{+\infty}\sin(xt)e^{-t^2}\,\mathrm{d}t$, équation différentielle et solution explicite.

Notions du programme mobilisées : produit scalaire, projection orthogonale, séries de Fourier et théorème de Dirichlet, réduction des endomorphismes (valeurs propres, base de vecteurs propres), noyaux/images et théorème du rang, intégration par parties, comparaisons et croissance comparée, formule de Taylor avec reste intégral, dérivabilité d'une intégrale à paramètre établie à la main (le théorème général n'est pas au programme de TSI), équation différentielle linéaire du premier ordre et méthode du facteur intégrant.

Questions abordables à ne pas laisser passer : Q1, Q2, Q5, Q6, Q7, Q9, Q10, Q14, Q16, Q17, Q24, Q25, Q29, Q35, Q36. Questions plus techniques : Q11 (signe), Q12 (périodicité $\frac{\pi}{2}$), Q18-Q19 (décomposition explicite, théorème du rang), Q22 (récurrence d'ordre 2), Q32 (système de deux équations), Q38 (Taylor + reste), Q42 (facteur intégrant). Gestion du temps : compter environ 1 h 20 par problème.

## Problème 1 — Produit scalaire et série de Fourier de $|\sin(2x)|$

Rappel de cours : si $(e_1, \dots, e_p)$ est une base orthonormée d'un sous-espace $F$ de dimension finie d'un espace préhilbertien, la projection orthogonale de $x$ sur $F$ est $p_F(x) = \sum_{i=1}^{p} \phi(x, e_i)\,e_i$. Pour une droite $F = \operatorname{Vect}(u)$ avec $u \neq 0$, on peut aussi écrire $p_F(x) = \frac{\phi(x,u)}{\phi(u,u)}\,u$.

### Q1

> [!INDICATION]
> Revenir à la définition : un sous-espace engendré par des vecteurs d'un espace vectoriel est un sous-espace vectoriel. Vérifier d'abord que $f_k$ et $g_k$ sont bien dans $E$.

> [!INDICATION]
> Pour la dimension, se demander si le générateur est nul ou non. Attention au cas $k = 0$ pour $g_k$.

#### Solution

Les fonctions $f_k : x \mapsto \cos(kx)$ et $g_k : x \mapsto \sin(kx)$ sont de classe $C^1$ sur $\mathbb{R}$ (composées de fonctions $C^1$) et $2\pi$-périodiques, donc appartiennent à $E$. Par définition, $C_k = \operatorname{Vect}(f_k)$ et $S_k = \operatorname{Vect}(g_k)$ sont des sous-espaces vectoriels de $E$.

Pour tout $k \in \mathbb{N}$, $f_k(0) = \cos(0) = 1 \neq 0$ : la famille $(f_k)$ est libre et $\dim C_k = 1$.

La fonction $g_0 : x \mapsto \sin(0) = 0$ est la fonction nulle, donc $S_0 = \{0\}$ et $\dim S_0 = 0$. Pour $k \geq 1$, $g_k\left(\frac{\pi}{2k}\right) = \sin\left(\frac{\pi}{2}\right) = 1 \neq 0$, donc la famille $(g_k)$ est libre et $\dim S_k = 1$.

> [!METHODE]
> Pour la dimension d'une droite vectorielle $\operatorname{Vect}(u)$, il suffit de tester si $u = 0$ : $\dim \operatorname{Vect}(u) = 1$ si $u \neq 0$, et $0$ sinon.

### Q2

> [!INDICATION]
> Vérifier les trois axiomes d'un produit scalaire : bilinéarité, symétrie, positivité définie. La linéarité de l'intégrale fait presque tout.

> [!INDICATION]
> Pour le caractère défini, utiliser la continuité de $f$ : une fonction continue, positive, d'intégrale nulle sur un segment est nulle.

#### Solution

**Bilinéarité** : pour tous $f, g, h \in E$ et $\lambda \in \mathbb{R}$, $\phi(f + \lambda g, h) = \frac{1}{2\pi}\int_0^{2\pi}(f(t) + \lambda g(t))h(t)\,\mathrm{d}t = \phi(f,h) + \lambda\phi(g,h)$ par linéarité de l'intégrale ; de même à droite.

**Symétrie** : $\phi(f,g) = \frac{1}{2\pi}\int_0^{2\pi}f(t)g(t)\,\mathrm{d}t = \phi(g,f)$ car le produit est commutatif.

**Positivité** : $\phi(f,f) = \frac{1}{2\pi}\int_0^{2\pi} f(t)^2\,\mathrm{d}t \geq 0$ car $f(t)^2 \geq 0$.

**Caractère défini** : si $\phi(f,f) = 0$, la fonction continue et positive $t \mapsto f(t)^2$ a une intégrale nulle sur $[0,2\pi]$, donc elle est nulle sur $[0,2\pi]$ ; par $2\pi$-périodicité, $f = 0$ sur $\mathbb{R}$. Ainsi $\phi$ est un produit scalaire sur $E$.

> [!PIEGE]
> Ne pas oublier de conclure par la $2\pi$-périodicité : l'intégrale nulle ne donne $f = 0$ que sur $[0,2\pi]$, et c'est la périodicité qui prolonge à $\mathbb{R}$.

### Q3

> [!INDICATION]
> Calculer $\|f_k\|^2 = \phi(f_k, f_k)$, en linéarisant $\cos^2(kt)$ avec la formule $\cos^2 u = \frac{1+\cos 2u}{2}$.

> [!INDICATION]
> Ne pas oublier le cas $k = 0$, où $f_0 = 1$. Normaliser ensuite le vecteur de la base de $C_k$.

#### Solution

$$\|f_k\|^2 = \phi(f_k, f_k) = \frac{1}{2\pi}\int_0^{2\pi} \cos^2(kt)\,\mathrm{d}t.$$

Pour $k \geq 1$, $\cos^2(kt) = \frac{1 + \cos(2kt)}{2}$ et $\int_0^{2\pi}\cos(2kt)\,\mathrm{d}t = 0$ (primitive sinusoïdale sur un nombre entier de périodes), donc

$$\|f_k\|^2 = \frac{1}{2\pi}\cdot\pi = \frac{1}{2}, \quad \mathrm{donc} \quad \|f_k\| = \frac{1}{\sqrt{2}}.$$

Pour $k = 0$, $f_0 = 1$ et $\|f_0\|^2 = \frac{1}{2\pi}\int_0^{2\pi} 1\,\mathrm{d}t = 1$.

Une base orthonormée de $C_k$ est donc $\left(x \mapsto \sqrt{2}\cos(kx)\right)$ pour $k \geq 1$, et $(x \mapsto 1)$ pour $k = 0$.

> [!METHODE]
> Sur $[0,2\pi]$, $\int_0^{2\pi}\cos^2(kt)\,\mathrm{d}t = \int_0^{2\pi}\sin^2(kt)\,\mathrm{d}t = \pi$ pour $k \geq 1$ : à retenir.

### Q4

> [!INDICATION]
> Écrire la projection orthogonale sur une droite à l'aide de la base orthonormée trouvée en Q3 : $p_{C_k}(f) = \phi(f, e_k)e_k$.

#### Solution

Si $e_k$ désigne le vecteur de la base orthonormée de $C_k$ (Q3), la projection orthogonale de $f$ sur $C_k$ est $p_{C_k}(f) = \phi(f, e_k)\,e_k$.

Pour $k \geq 1$, $e_k = \sqrt{2}\,f_k$, donc

$$p_{C_k}(f)(x) = 2\phi(f, f_k)\cos(kx) = \frac{1}{\pi}\left(\int_0^{2\pi} f(t)\cos(kt)\,\mathrm{d}t\right)\cos(kx).$$

Pour $k = 0$ : $p_{C_0}(f) = \phi(f, 1)\cdot 1 = \frac{1}{2\pi}\int_0^{2\pi} f(t)\,\mathrm{d}t$ (fonction constante).

### Q5

> [!INDICATION]
> Comparer la définition de $\phi(f, f_k)$ avec celle du coefficient de Fourier $a_k(f) = \frac{1}{\pi}\int_0^{2\pi} f(t)\cos(kt)\,\mathrm{d}t$ ($k \geq 1$). Traiter à part $k = 0$ : le programme définit $a_0(f)$ comme la valeur moyenne de $f$ sur une période.

#### Solution

Pour $k \geq 1$ :

$$\phi(f, f_k) = \frac{1}{2\pi}\int_0^{2\pi} f(t)\cos(kt)\,\mathrm{d}t = \frac{a_k(f)}{2},$$

où $a_k(f) = \frac{1}{\pi}\int_0^{2\pi} f(t)\cos(kt)\,\mathrm{d}t$ est le coefficient de Fourier en cosinus de $f$.

Pour $k = 0$, $a_0(f)$ est la valeur moyenne de $f$ sur une période, donc $\phi(f, f_0) = \frac{1}{2\pi}\int_0^{2\pi} f(t)\,\mathrm{d}t = a_0(f)$.

### Q6

> [!INDICATION]
> Combiner Q4 et Q5 : faire apparaître $a_k(f)$ dans l'expression de la projection.

#### Solution

D'après Q4 et Q5, pour $k \geq 1$ :

$$p_{C_k}(f) = 2\phi(f, f_k)\,f_k = a_k(f)\cos(kx) = a_k(f)\,f_k.$$

La projection de $f$ sur $C_k$ est donc exactement le $k$-ième harmonique en cosinus de la série de Fourier de $f$. Pour $k = 0$, $p_{C_0}(f) = \phi(f, f_0)\,f_0 = a_0(f)$ (fonction constante), terme constant de la série de Fourier de $f$.

> [!METHODE]
> Lien fondamental à retenir : dans la base orthonormée des cosinus/sinus, la projection sur chaque droite « harmonique » redonne le coefficient de Fourier correspondant.

### Q7

> [!INDICATION]
> Pour la parité, évaluer $f(-x)$ et utiliser l'imparité de $\sin$. Pour la périodicité, développer $\sin(2(x+T))$ et choisir $T$.

#### Solution

$f(-x) = |\sin(-2x)| = |-\sin(2x)| = |\sin(2x)| = f(x)$ : $f$ est paire.

$f\left(x + \frac{\pi}{2}\right) = |\sin(2x + \pi)| = |-\sin(2x)| = |\sin(2x)| = f(x)$ : $f$ est $\frac{\pi}{2}$-périodique.

### Q8

> [!INDICATION]
> Combiner les deux propriétés de Q7 : une fonction paire et $T$-périodique est connue dès qu'on la connaît sur une demi-période $[0, \frac{T}{2}]$. Sur cet intervalle, le signe de $\sin(2x)$ est constant, donc la valeur absolue disparaît.

> [!INDICATION]
> Pour le graphe sur $[-\pi, 2\pi]$ : placer les zéros (multiples de $\frac{\pi}{2}$) et les sommets (valeur $1$ en $\frac{\pi}{4} + k\frac{\pi}{2}$), puis raccorder par des arches.

#### Solution

$f$ est paire et $\frac{\pi}{2}$-périodique : il suffit de l'étudier sur la demi-période $[0, \frac{\pi}{4}]$. La parité donne ensuite $f$ sur $[-\frac{\pi}{4}, \frac{\pi}{4}]$, intervalle de longueur une période, puis la périodicité donne $f$ sur $\mathbb{R}$. Comme $f(\frac{\pi}{2} - x) = f(-x) = f(x)$, la courbe est symétrique par rapport à la droite $x = \frac{\pi}{4}$.

Sur $[0, \frac{\pi}{4}]$, on a $2x \in [0, \frac{\pi}{2}]$, donc $f(x) = \sin(2x)$. La dérivée $f'(x) = 2\cos(2x)$ y est positive : $f$ croît de $0$ à $1$. La tangente est horizontale en $\frac{\pi}{4}$, et la demi-tangente à droite en $0$ a pour pente $2$. Par parité, la demi-tangente à gauche en $0$ a pour pente $-2$ : la courbe a un point anguleux en chaque $k\frac{\pi}{2}$.

Sur $[-\pi, 2\pi]$, le graphe est une succession de six arches situées au-dessus de l'axe des abscisses : $f$ s'annule aux points $k\frac{\pi}{2}$ pour $k \in \{-2,-1,0,1,2,3,4\}$ et vaut $1$ aux points $\frac{\pi}{4} + k\frac{\pi}{2}$. Allure du graphe :

```text
  1      .-.     .-.     .-.     .-.     .-.     .-.
        /   \   /   \   /   \   /   \   /   \   /   \
       /     \ /     \ /     \ /     \ /     \ /     \
  0 --+-------+-------+-------+-------+-------+-------+--> x
     -π     -π/2      0      π/2      π     3π/2     2π
     sommets (valeur 1) en -3π/4, -π/4, π/4, 3π/4, 5π/4, 7π/4
```

> [!PIEGE]
> La période fondamentale de $|\sin(2x)|$ est $\frac{\pi}{2}$, pas $\pi$ : la valeur absolue « redresse » les arches négatives.

### Q9

> [!INDICATION]
> La valeur moyenne sur une période $T$ est $\frac{1}{T}\int_0^T f$. Ici $T = \frac{\pi}{2}$ et $f = \sin(2x)$ sur $[0, \frac{\pi}{2}]$.

#### Solution

La valeur moyenne de $f$ sur une période $\frac{\pi}{2}$ est :

$$
\begin{aligned}
\frac{1}{\pi/2}\int_0^{\pi/2} f(x)\,\mathrm{d}x
&= \frac{2}{\pi}\int_0^{\pi/2}\sin(2x)\,\mathrm{d}x \\
&= \frac{2}{\pi}\left[-\frac{\cos(2x)}{2}\right]_0^{\pi/2} = \frac{2}{\pi}\cdot\frac{2}{2} = \frac{2}{\pi}.
\end{aligned}
$$

C'est aussi le coefficient $a_0(f)$, que le programme définit comme la valeur moyenne sur une période : il resservira en Q12.

### Q10

> [!INDICATION]
> Linéariser le produit $\sin a \cos b$ avec la formule d'addition : $\sin a \cos b = \frac{1}{2}[\sin(a+b) + \sin(a-b)]$.

#### Solution

Avec $a = 2x$ et $b = 4nx$ :

$$\sin(2x)\cos(4nx) = \frac{1}{2}\left[\sin((4n+2)x) + \sin((2-4n)x)\right] = \frac{1}{2}\left[\sin((4n+2)x) - \sin((4n-2)x)\right],$$

car $\sin((2-4n)x) = \sin(-(4n-2)x) = -\sin((4n-2)x)$.

### Q11

> [!INDICATION]
> Intégrer l'expression linéarisée de Q10 entre $0$ et $\frac{\pi}{2}$. Attention aux signes et aux valeurs de $\cos$ en $\frac{\pi}{2}$.

> [!INDICATION]
> On utilisera $\cos((2n+1)\pi) = \cos((2n-1)\pi) = -1$.

#### Solution

$$
\begin{aligned}
\int_0^{\pi/2}\sin(2x)\cos(4nx)\,\mathrm{d}x
&= \frac{1}{2}\int_0^{\pi/2}\left[\sin((4n+2)x) - \sin((4n-2)x)\right]\mathrm{d}x \\
&= \frac{1}{2}\left[\frac{1-\cos((2n+1)\pi)}{4n+2} - \frac{1-\cos((2n-1)\pi)}{4n-2}\right] \\
&= \frac{1}{2}\left[\frac{2}{4n+2} - \frac{2}{4n-2}\right] = \frac{1}{2}\left[\frac{1}{2n+1} - \frac{1}{2n-1}\right] = -\frac{1}{4n^2-1}.
\end{aligned}
$$

$$\boxed{\int_0^{\pi/2}\sin(2x)\cos(4nx)\,\mathrm{d}x = \frac{-1}{4n^2-1}.}$$

> [!PIEGE]
> Le signe est négatif : $\frac{1}{2n+1} < \frac{1}{2n-1}$. Il donne le signe « $-$ » devant la série de Fourier (Q12) ; le $(-1)^n$ de Q13 vient, lui, de $\cos(n\pi)$.

### Q12

> [!INDICATION]
> Travailler avec la plus petite période $T = \frac{\pi}{2}$ trouvée en Q7, donc avec la pulsation $\omega = \frac{2\pi}{T}$. La parité règle le sort des $b_n$.

> [!INDICATION]
> Le coefficient $a_0$ est la valeur moyenne (Q9) ; pour $n \geq 1$, reconnaître dans $a_n(f)$ l'intégrale calculée en Q11.

#### Solution

D'après Q7, $f$ est $T$-périodique avec $T = \frac{\pi}{2}$, de pulsation $\omega = \frac{2\pi}{T} = 4$ ; elle est continue.

$f$ est paire : pour $n \geq 1$, $b_n(f) = \frac{2}{T}\int_{-T/2}^{T/2} f(x)\sin(4nx)\,\mathrm{d}x = 0$, car l'intégrande est impaire.

Le coefficient $a_0(f)$ est la valeur moyenne de $f$ sur une période : $a_0(f) = \frac{2}{\pi}$ (Q9).

Pour $n \geq 1$, d'après Q11 :

$$
\begin{aligned}
a_n(f) &= \frac{2}{T}\int_0^{T} f(x)\cos(4nx)\,\mathrm{d}x \\
&= \frac{4}{\pi}\int_0^{\pi/2}\sin(2x)\cos(4nx)\,\mathrm{d}x \\
&= \frac{4}{\pi}\cdot\frac{-1}{4n^2-1} = -\frac{4}{\pi(4n^2-1)}.
\end{aligned}
$$

Coefficients de Fourier de $f$ (période $\frac{\pi}{2}$) :

- $a_0(f) = \frac{2}{\pi}$ ;
- pour $n \geq 1$, $a_n(f) = -\frac{4}{\pi(4n^2-1)}$ ;
- $b_n(f) = 0$ pour tout $n \geq 1$.

La série de Fourier de $f$ est donc :

$$a_0(f) + \sum_{n=1}^{+\infty} a_n(f)\cos(4nx) = \frac{2}{\pi} - \frac{4}{\pi}\sum_{n=1}^{+\infty}\frac{\cos(4nx)}{4n^2-1}.$$

> [!METHODE]
> Prendre la plus petite période : avec $T = \frac{\pi}{2}$, les harmoniques sont directement les $\cos(4nx)$. Vue comme $2\pi$-périodique, $f$ a la même série : seuls ses coefficients d'indice multiple de $4$ sont non nuls, ce que confirme l'écriture $f(x) = g(2x)$ avec $g(u) = |\sin u|$ paire et $\pi$-périodique.

> [!PIEGE]
> En TSI, le coefficient $a_0(f)$ est la valeur moyenne de $f$, et la série de Fourier commence par $a_0$. Ici $a_0 = \frac{2}{\pi}$, et non $\frac{4}{\pi}$ comme avec la convention « $\frac{a_0}{2}$ » de certains ouvrages.

### Q13

> [!INDICATION]
> Évaluer la série de Fourier de Q12 en un point où $f$ vaut $1$ et où $\cos(4nx)$ se simplifie : $x = \frac{\pi}{4}$ donne $\cos(n\pi) = (-1)^n$. Justifier la convergence ponctuelle par le théorème de Dirichlet.

#### Solution

$f$ est continue sur $\mathbb{R}$ et $C^1$ par morceaux (elle est $C^1$ sauf aux points $k\frac{\pi}{2}$), donc, d'après le théorème de Dirichlet, sa série de Fourier converge en tout point $x$ vers $f(x)$. En $x = \frac{\pi}{4}$ : $f\left(\frac{\pi}{4}\right) = |\sin(\frac{\pi}{2})| = 1$ et $\cos\left(4n\cdot\frac{\pi}{4}\right) = \cos(n\pi) = (-1)^n$. D'où :

$$1 = \frac{2}{\pi} - \frac{4}{\pi}\sum_{n=1}^{+\infty}\frac{(-1)^n}{4n^2-1},$$

soit, en isolant la somme :

$$\boxed{\sum_{n=1}^{+\infty}\frac{(-1)^n}{4n^2-1} = \frac{2-\pi}{4}.}$$

> [!JURY]
> Il faut citer un théorème de convergence (Dirichlet) avant d'écrire l'égalité entre $f(x)$ et sa série : écrire la série égale à $f(x)$ sans justification coûte des points.

## Problème 2 — Endomorphisme vérifiant $f^2 = \frac{1}{2}(f + \mathrm{Id})$

Rappel de cours : les valeurs propres d'un endomorphisme sont parmi les racines de tout polynôme annulateur. Un endomorphisme est diagonalisable si et seulement si la somme de ses sous-espaces propres est égale à $E$ ; en dimension $n$, il suffit qu'il ait $n$ valeurs propres distinctes.

### Q14

> [!INDICATION]
> La matrice s'obtient en lisant les images des vecteurs de la base canonique. Pour $f^2 = \frac{1}{2}(f+\mathrm{Id})$, comparer les matrices $A^2$ et $\frac{1}{2}(A+I_2)$.

#### Solution

Images des vecteurs de la base canonique : $f(1,0) = \left(\frac{1}{4}, \frac{3}{4}\right)$ et $f(0,1) = \left(\frac{3}{4}, \frac{1}{4}\right)$, donc

$$A = \begin{pmatrix} \frac{1}{4} & \frac{3}{4} \\ \frac{3}{4} & \frac{1}{4} \end{pmatrix}.$$

Alors

$$
\begin{aligned}
A^2 &= \frac{1}{16}\begin{pmatrix} 1\cdot1 + 3\cdot3 & 1\cdot3 + 3\cdot1 \\ 3\cdot1 + 1\cdot3 & 3\cdot3 + 1\cdot1 \end{pmatrix} = \frac{1}{16}\begin{pmatrix} 10 & 6 \\ 6 & 10 \end{pmatrix} = \begin{pmatrix} \frac{5}{8} & \frac{3}{8} \\ \frac{3}{8} & \frac{5}{8} \end{pmatrix} \\
&= \frac{1}{2}\left(A + I_2\right),
\end{aligned}
$$

donc $f^2 = \frac{1}{2}(f + \mathrm{Id}_{\mathbb{R}^2})$.

### Q15

> [!INDICATION]
> Calculer le polynôme caractéristique de la matrice de Q14 et compter ses racines ; la relation de Q14 permet de contrôler le résultat. Les sous-espaces propres se lisent en résolvant $f(x,y) = \lambda(x,y)$.

#### Solution

Le polynôme caractéristique de $A$ est

$$\chi_A(X) = \left(X - \frac{1}{4}\right)^2 - \frac{9}{16} = (X-1)\left(X + \frac{1}{2}\right).$$

$f$ admet deux valeurs propres distinctes, $1$ et $-\frac{1}{2}$, en dimension $2$ : $f$ est diagonalisable. Ce sont bien des racines du polynôme annulateur $X^2 - \frac{1}{2}X - \frac{1}{2}$ fourni par Q14.

$f(x,y) = (x,y)$ équivaut à $\frac{x+3y}{4} = x$ et $\frac{3x+y}{4} = y$, soit $x = y$ : $E_1 = \ker(f - \mathrm{Id}) = \operatorname{Vect}((1,1))$.

$f(x,y) = -\frac{1}{2}(x,y)$ équivaut à $x + 3y = -2x$, soit $y = -x$ : $E_{-1/2} = \ker\left(f + \frac{1}{2}\mathrm{Id}\right) = \operatorname{Vect}((1,-1))$.

Une base de vecteurs propres de $f$ est $((1,1), (1,-1))$.

> [!METHODE]
> En TSI, on établit la diagonalisabilité par $n$ valeurs propres distinctes en dimension $n$, ou en exhibant une base de vecteurs propres. Le critère « polynôme annulateur scindé à racines simples » n'est pas au programme.

### Q16

> [!INDICATION]
> Partir de $f^2 = \frac{1}{2}(f+\mathrm{Id})$ et faire apparaître une composée égale à l'identité : multiplier la relation par 2 et factoriser par $f$.

#### Solution

De $f^2 = \frac{1}{2}(f + \mathrm{Id}_E)$ on tire $2f^2 - f = \mathrm{Id}_E$, c'est-à-dire $f \circ (2f - \mathrm{Id}_E) = \mathrm{Id}_E$. De même $(2f - \mathrm{Id}_E) \circ f = \mathrm{Id}_E$ (les deux expressions sont des polynômes en $f$, qui commutent).

Donc $f$ est inversible et

$$\boxed{f^{-1} = 2f - \mathrm{Id}_E.}$$

> [!METHODE]
> Si une relation polynomiale vérifiée par $f$ a un terme constant non nul, on isole ce terme puis on factorise par $f$ : on obtient $f \circ g = g \circ f = \mathrm{Id}_E$, donc $f^{-1} = g$. C'est la méthode du polynôme annulateur vue en première année pour inverser une matrice.

### Q17

> [!INDICATION]
> Un noyau d'application linéaire est toujours un sous-espace vectoriel ; vérifier que $f - \mathrm{Id}_E$ et $f + \frac{1}{2}\mathrm{Id}_E$ sont bien des endomorphismes de $E$.

#### Solution

$f - \mathrm{Id}_E$ et $f + \frac{1}{2}\mathrm{Id}_E$ sont des endomorphismes de $E$, comme combinaisons linéaires des endomorphismes $f$ et $\mathrm{Id}_E$ ($\mathcal{L}(E)$ est un espace vectoriel). Leurs noyaux sont donc des sous-espaces vectoriels de $E$.

### Q18

> [!INDICATION]
> Vérifier d'abord que $(f-\mathrm{Id})\circ(f+\frac{1}{2}\mathrm{Id}) = 0$ grâce à la relation. Pour écrire tout vecteur $x$ comme somme $y + z$ de deux vecteurs des noyaux, raisonner par analyse-synthèse : appliquer $f$ à $x = y + z$ et résoudre en $y$ et $z$.

> [!INDICATION]
> Pour la directe, prendre un vecteur dans l'intersection des deux noyaux et comparer les deux expressions de $f(x)$.

#### Solution

On a $(f - \mathrm{Id}_E)\circ\left(f + \frac{1}{2}\mathrm{Id}_E\right) = f^2 - \frac{1}{2}f - \frac{1}{2}\mathrm{Id}_E = 0$, et de même $\left(f + \frac{1}{2}\mathrm{Id}_E\right)\circ(f - \mathrm{Id}_E) = 0$.

Analyse : supposons $x = y + z$ avec $f(y) = y$ et $f(z) = -\frac{z}{2}$. Alors $f(x) = y - \frac{z}{2}$. En combinant avec $x = y + z$, on obtient $y = \frac{2}{3}\left(f(x) + \frac{x}{2}\right)$ et $z = \frac{2}{3}\left(x - f(x)\right)$.

Synthèse : pour tout $x \in E$, les termes en $f(x)$ se compensent et :

$$x = \frac{2}{3}\left(f + \frac{1}{2}\mathrm{Id}_E\right)(x) - \frac{2}{3}(f - \mathrm{Id}_E)(x),$$

avec $\left(f + \frac{1}{2}\mathrm{Id}_E\right)(x) \in \ker(f - \mathrm{Id}_E)$ (car $(f-\mathrm{Id})\circ(f+\frac{1}{2}\mathrm{Id}) = 0$) et $(f - \mathrm{Id}_E)(x) \in \ker\left(f + \frac{1}{2}\mathrm{Id}_E\right)$. Donc $E = \ker(f - \mathrm{Id}_E) + \ker\left(f + \frac{1}{2}\mathrm{Id}_E\right)$.

Si $x$ appartient aux deux noyaux, $f(x) = x$ et $f(x) = -\frac{x}{2}$, donc $\frac{3}{2}x = 0$ et $x = 0$ : la somme est directe.

$$\boxed{E = \ker\left(f - \mathrm{Id}_E\right) \oplus \ker\left(f + \frac{1}{2}\mathrm{Id}_E\right).}$$

> [!METHODE]
> Pour décomposer un vecteur sur deux sous-espaces propres, raisonner par analyse-synthèse : appliquer $f$ à $x = y + z$ donne un système en $(y, z)$, qu'on résout ; on vérifie ensuite que les vecteurs obtenus conviennent.

### Q19

> [!INDICATION]
> Calculer le composé faisant intervenir $f - \mathrm{Id}$ et $f + \frac{1}{2}\mathrm{Id}$ : il s'annule par la relation. Conclure par l'inclusion d'image dans le noyau, puis le théorème du rang et la dimension des noyaux (Q18).

#### Solution

On calcule

$$\left(f + \frac{1}{2}\mathrm{Id}_E\right)\circ(f - \mathrm{Id}_E) = f^2 - \frac{1}{2}f - \frac{1}{2}\mathrm{Id}_E = 0.$$

Ainsi $\operatorname{Im}(f - \mathrm{Id}_E) \subset \ker\left(f + \frac{1}{2}\mathrm{Id}_E\right)$. Par le théorème du rang et Q18 :

$$\dim\operatorname{Im}(f - \mathrm{Id}_E) = n - \dim\ker(f - \mathrm{Id}_E) = \dim\ker\left(f + \frac{1}{2}\mathrm{Id}_E\right),$$

d'où l'égalité

$$\boxed{\ker\left(f + \frac{1}{2}\mathrm{Id}_E\right) = \operatorname{Im}(f - \mathrm{Id}_E).}$$

> [!PIEGE]
> L'inclusion $\operatorname{Im}(f - \mathrm{Id}_E) \subset \ker\left(f + \frac{1}{2}\mathrm{Id}_E\right)$ ne suffit pas : l'égalité demande aussi l'égalité des dimensions, que donnent le théorème du rang et Q18.

### Q20

> [!INDICATION]
> Remplacer $f^2$ par $\frac{1}{2}(f+\mathrm{Id})$ dans $f^3 = f\circ f^2$, puis recommencer pour $f^4 = f\circ f^3$.

#### Solution

$$
\begin{aligned}
f^3 &= f \circ f^2 = f\circ\left(\frac{1}{2}f + \frac{1}{2}\mathrm{Id}\right) = \frac{1}{2}f^2 + \frac{1}{2}f = \frac{1}{2}\left(\frac{1}{2}f + \frac{1}{2}\mathrm{Id}\right) + \frac{1}{2}f = \frac{3}{4}f + \frac{1}{4}\mathrm{Id}, \\
f^4 &= f \circ f^3 = \frac{3}{4}f^2 + \frac{1}{4}f = \frac{3}{4}\left(\frac{1}{2}f + \frac{1}{2}\mathrm{Id}\right) + \frac{1}{4}f = \frac{5}{8}f + \frac{3}{8}\mathrm{Id}.
\end{aligned}
$$

### Q21

> [!INDICATION]
> Pour l'initialisation, écrire $f^0$ et $f^1$ comme combinaisons de $f$ et $\mathrm{Id}$. Pour l'hérédité, écrire $f^{n+1} = f \circ f^n$ et remplacer $f^2$.

#### Solution

Initialisation : $f^0 = \mathrm{Id}_E = 0\cdot f + 1\cdot\mathrm{Id}$, donc $a_0 = 0$ et $b_0 = 1$ ; $f^1 = f = 1\cdot f + 0\cdot\mathrm{Id}$, donc $a_1 = 1$ et $b_1 = 0$.

Hérédité : si $f^n = a_n f + b_n\mathrm{Id}_E$, alors

$$f^{n+1} = f \circ f^n = a_n f^2 + b_n f = a_n\left(\frac{1}{2}f + \frac{1}{2}\mathrm{Id}\right) + b_n f = \left(\frac{a_n}{2} + b_n\right)f + \frac{a_n}{2}\mathrm{Id}.$$

Le couple $\left(\frac{a_n}{2} + b_n, \frac{a_n}{2}\right)$ convient au rang $n+1$, ce qui achève la récurrence. On retient les suites ainsi construites, définies par $a_0 = 0$, $b_0 = 1$ et, pour tout $n \in \mathbb{N}$ :

$$
\begin{aligned}
a_{n+1} &= \frac{a_n}{2} + b_n, \\
b_{n+1} &= \frac{a_n}{2}.
\end{aligned}
$$

Ce couple n'est pas toujours le seul possible : $f = \mathrm{Id}_E$ et $f = -\frac{1}{2}\mathrm{Id}_E$ vérifient aussi la relation, et pour eux $f$ et $\mathrm{Id}_E$ sont colinéaires. On travaille donc avec les suites construites par la récurrence.

### Q22

> [!INDICATION]
> Éliminer $b$ grâce à $b_{n+1} = \frac{a_n}{2}$ pour obtenir une récurrence d'ordre 2 sur $(a_n)$ seule : $a_{n+2} = \frac{a_{n+1}}{2} + \frac{a_n}{2}$.

> [!INDICATION]
> Résoudre l'équation caractéristique $2r^2 - r - 1 = 0$, puis déterminer les constantes avec $a_0$ et $a_1$. Enfin exprimer $b_n$ avec $a_{n-1}$.

#### Solution

Comme $b_{n+1} = \frac{a_n}{2}$, on obtient $a_{n+2} = \frac{a_{n+1}}{2} + b_{n+1} = \frac{a_{n+1}}{2} + \frac{a_n}{2}$.

Équation caractéristique : $2r^2 - r - 1 = 0$, de discriminant $\Delta = 1 + 8 = 9$, donc de racines $r = \frac{1 \pm 3}{4}$, c'est-à-dire $r_1 = 1$ et $r_2 = -\frac{1}{2}$. Il existe donc $\alpha, \beta \in \mathbb{R}$ tels que $a_n = \alpha\cdot 1^n + \beta\left(-\frac{1}{2}\right)^n$. Avec $a_0 = 0$ et $a_1 = 1$ :

$$\alpha + \beta = 0, \qquad \alpha - \frac{\beta}{2} = 1,$$

d'où $\beta = -\frac{2}{3}$ et $\alpha = \frac{2}{3}$, donc

$$\boxed{a_n = \frac{2}{3}\left(1 - \left(-\frac{1}{2}\right)^n\right).}$$

Pour $n \geq 1$, $b_n = \frac{a_{n-1}}{2} = \frac{1}{3}\left(1 - \left(-\frac{1}{2}\right)^{n-1}\right)$, et $b_0 = 1$.

> [!METHODE]
> Toute suite vérifiant $u_{n+2} = \alpha u_{n+1} + \beta u_n$ se résout par l'équation caractéristique $r^2 = \alpha r + \beta$ ; si les racines $r_1 \neq r_2$ sont distinctes, $u_n = A r_1^n + B r_2^n$.

### Q23

> [!INDICATION]
> Utiliser $|-\frac{1}{2}| < 1$, donc $(-\frac{1}{2})^n \to 0$.

#### Solution

$\left(-\frac{1}{2}\right)^n \to 0$ quand $n \to +\infty$, donc

$$\lim_{n\to+\infty} a_n = \frac{2}{3}, \qquad \lim_{n\to+\infty} b_n = \frac{1}{3}.$$

Interprétation : $f^n$ « tend » vers $\frac{2}{3}f + \frac{1}{3}\mathrm{Id}$, ce qui est la projection sur $E_1$ parallèlement à $E_{-1/2}$ (cohérent avec la décomposition de Q18).

## Problème 3 — Intégrales gaussiennes, fonction de deux variables, paramètre

Rappel de cours : croissance comparée — pour tout $n \in \mathbb{N}$ et tout $\alpha > 0$, $t^n = o(e^{\alpha t^2})$ au voisinage de $+\infty$. L'intégrale de Gauss $\int_{-\infty}^{+\infty} e^{-t^2}\,\mathrm{d}t = \sqrt{\pi}$ est admise par l'énoncé.

### Q24

> [!INDICATION]
> Revenir à la définition : il s'agit de montrer que $t^2 \cdot t^n e^{-t^2}$ tend vers $0$ en $+\infty$, par croissance comparée.

#### Solution

Pour $t > 0$ :

$$t^2 \cdot t^n e^{-t^2} = t^{n+2}e^{-t^2} = \exp\left((n+2)\ln t - t^2\right) \xrightarrow[t\to+\infty]{} 0,$$

car $(n+2)\ln t - t^2 \to -\infty$ (croissance comparée, $\ln t = o(t^2)$). Donc

$$t^n e^{-t^2} = o\!\left(\frac{1}{t^2}\right) \quad (t \to +\infty).$$

### Q25

> [!INDICATION]
> Séparer le segment $[0,1]$ (fonction continue) et le voisinage de $+\infty$, où Q24 permet une comparaison avec une intégrale de Riemann.

#### Solution

Sur $[0,1]$, la fonction $t \mapsto t^n e^{-t^2}$ est continue, donc intégrable. Au voisinage de $+\infty$, $t^n e^{-t^2} = o\left(\frac{1}{t^2}\right)$ d'après Q24, et $\int_1^{+\infty}\frac{\mathrm{d}t}{t^2}$ converge (intégrale de Riemann, exposant $2 > 1$). Par comparaison de fonctions positives, $\int_0^{+\infty} t^n e^{-t^2}\,\mathrm{d}t$ converge.

> [!METHODE]
> En $+\infty$, montrer que l'intégrande est un $o\left(\frac{1}{t^2}\right)$ puis comparer à l'intégrale de Riemann $\int_1^{+\infty}\frac{\mathrm{d}t}{t^2}$ : c'est le rôle de Q24.

### Q26

> [!INDICATION]
> Découper en $\int_{-\infty}^{0} + \int_0^{+\infty}$ et faire le changement de variable $u = -t$ dans la première ; conclure avec Q25.

#### Solution

On découpe $\int_{-\infty}^{+\infty} t^n e^{-t^2}\,\mathrm{d}t = \int_{-\infty}^{0} + \int_0^{+\infty}$. Par le changement de variable $u = -t$,

$$\int_{-\infty}^{0} t^n e^{-t^2}\,\mathrm{d}t = \int_{+\infty}^{0} (-u)^n e^{-u^2}(-\mathrm{d}u) = (-1)^n\int_0^{+\infty} u^n e^{-u^2}\,\mathrm{d}u,$$

qui converge d'après Q25. L'intégrale sur $\mathbb{R}$ tout entier converge donc.

### Q27

> [!INDICATION]
> « En déduire » : écrire $P$ comme combinaison linéaire de monômes, puis utiliser Q26 et la linéarité de l'intégrale.

#### Solution

Soit $P = \sum_{k=0}^{d} c_k X^k \in \mathbb{R}[X]$. Pour tout réel $t$, $P(t)e^{-t^2} = \sum_{k=0}^{d} c_k\,t^k e^{-t^2}$. Chaque intégrale $\int_{-\infty}^{+\infty} t^k e^{-t^2}\,\mathrm{d}t$ converge (Q26). Par linéarité des intégrales convergentes, $\int_{-\infty}^{+\infty} P(t)e^{-t^2}\,\mathrm{d}t$ converge.

### Q28

> [!INDICATION]
> Intégration par parties en faisant apparaître la dérivée de $e^{-t^2}$ : poser $u = t^{n+1}$ et $\mathrm{d}v = t e^{-t^2}\,\mathrm{d}t$, de sorte que $v = -\frac{1}{2}e^{-t^2}$.

> [!INDICATION]
> Le crochet aux bornes est nul par croissance comparée.

#### Solution

Intégration par parties avec $u = t^{n+1}$ et $\mathrm{d}v = t e^{-t^2}\,\mathrm{d}t$, donc $v = -\frac{1}{2}e^{-t^2}$ :

$$I_{n+2} = \left[-\frac{1}{2}t^{n+1}e^{-t^2}\right]_{-\infty}^{+\infty} + \frac{n+1}{2}\int_{-\infty}^{+\infty} t^n e^{-t^2}\,\mathrm{d}t = \frac{n+1}{2}I_n,$$

le crochet étant nul car $t^{n+1}e^{-t^2} \to 0$ en $\pm\infty$ (croissance comparée).

### Q29

> [!INDICATION]
> Reconnaître une fonction impaire intégrable sur un intervalle symétrique.

#### Solution

La fonction $t \mapsto t^{2p+1}e^{-t^2}$ est impaire ($t^{2p+1}$ impaire, $e^{-t^2}$ paire) et intégrable sur $\mathbb{R}$ (Q26), donc son intégrale sur $\mathbb{R}$ est nulle :

$$\boxed{I_{2p+1} = 0.}$$

### Q30

> [!INDICATION]
> Appliquer Q28 aux rangs pairs : $I_{2p} = \frac{2p-1}{2}I_{2p-2}$, d'où une récurrence. Exprimer le produit des impairs $(2p-1)!!$ avec des factorielles.

#### Solution

On admet $I_0 = \sqrt{\pi}$. D'après Q28, $I_{2p} = \frac{2p-1}{2}I_{2p-2}$, d'où par récurrence immédiate :

$$I_{2p} = \frac{(2p-1)(2p-3)\cdots 3\cdot 1}{2^p}\sqrt{\pi} = \frac{(2p-1)!!}{2^p}\sqrt{\pi}.$$

Comme $(2p)! = (2p)(2p-2)\cdots 2 \cdot (2p-1)!! = 2^p p!\,(2p-1)!!$, on a $(2p-1)!! = \frac{(2p)!}{2^p p!}$, donc

$$\boxed{I_{2p} = \frac{(2p)!}{2^{2p}\,p!}\sqrt{\pi}.}$$

### Q31

> [!INDICATION]
> Développer $(t-x)^2(t-y)^2$ en polynôme en $t$ (les coefficients dépendent de $x, y$), intégrer terme à terme (licite par Q27 et linéarité), et utiliser les $I_n$ calculés. Les puissances impaires de $t$ ne contribuent pas.

#### Solution

En développant, $(t-x)^2(t-y)^2 = \left(t^2 - (x+y)t + xy\right)^2 = t^4 - 2(x+y)t^3 + (x^2 + 4xy + y^2)t^2 - 2xy(x+y)t + x^2y^2$. Les termes en $t^3$ et en $t$ ont une intégrale nulle sur $\mathbb{R}$ (fonctions impaires de $t$), donc, par linéarité de l'intégrale (Q27) :

$$F(x,y) = \frac{1}{\sqrt{\pi}}\left(I_4 + (x^2 + 4xy + y^2)I_2 + x^2y^2 I_0\right).$$

Or $I_0 = \sqrt{\pi}$, $I_2 = \frac{1}{2}I_0 = \frac{1}{2}\sqrt{\pi}$ et $I_4 = \frac{3}{2}I_2 = \frac{3}{4}\sqrt{\pi}$ (Q28, Q30), d'où

$$\boxed{F(x,y) = \frac{3}{4} + \frac{1}{2}\left(x^2 + 4xy + y^2\right) + x^2y^2.}$$

### Q32

> [!INDICATION]
> Calculer les deux dérivées partielles premières de l'expression polynomiale de Q31. Pour le système $\frac{\partial F}{\partial x} = \frac{\partial F}{\partial y} = 0$, soustraire les deux équations pour faire apparaître une factorisation.

#### Solution

$$\frac{\partial F}{\partial x}(x,y) = x + 2y + 2xy^2, \qquad \frac{\partial F}{\partial y}(x,y) = 2x + y + 2x^2y.$$

Les points critiques vérifient $\frac{\partial F}{\partial x} = \frac{\partial F}{\partial y} = 0$. En soustrayant les deux équations : $(y - x)(1 + 2xy) = 0$.

- Si $y = x$ : la première équation donne $3x + 2x^3 = x(3 + 2x^2) = 0$, donc $x = 0$ : point $(0,0)$.
- Si $xy = -\frac{1}{2}$ : la première équation donne $x + 2y + 2y(xy) = x + 2y - y = x + y = 0$, donc $y = -x$ ; avec $xy = -\frac{1}{2}$ on obtient $-x^2 = -\frac{1}{2}$, soit $x = \pm\frac{1}{\sqrt{2}}$.

Les trois points critiques sont $(0,0)$, $\left(\frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}}\right)$ et $\left(-\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\right)$.

### Q33

> [!INDICATION]
> Calculer $F$ le long des deux droites $y = x$ et $y = -x$ en remplaçant dans l'expression de Q31, puis soustraire $F(0,0) = \frac{3}{4}$.

#### Solution

$$F(x,x) = \frac{3}{4} + \frac{1}{2}(x^2 + 4x^2 + x^2) + x^4 = \frac{3}{4} + 3x^2 + x^4, \quad \mathrm{donc} \quad F(x,x) - F(0,0) = 3x^2 + x^4.$$

$$F(x,-x) = \frac{3}{4} + \frac{1}{2}(x^2 - 4x^2 + x^2) + x^4 = \frac{3}{4} - x^2 + x^4, \quad \mathrm{donc} \quad F(x,-x) - F(0,0) = x^4 - x^2 = x^2(x^2 - 1).$$

### Q34

> [!INDICATION]
> Un extremum local en $(0,0)$ exigerait que $F(x,y) - F(0,0)$ garde un signe constant au voisinage de $(0,0)$. Tester les deux directions de Q33.

#### Solution

Non. Pour tout $x \neq 0$, $F(x,x) - F(0,0) = 3x^2 + x^4 > 0$, mais pour $0 < |x| < 1$, $F(x,-x) - F(0,0) = x^2(x^2-1) < 0$.

Dans tout voisinage de $(0,0)$, $F$ prend donc des valeurs strictement supérieures et strictement inférieures à $F(0,0) = \frac{3}{4}$ : $(0,0)$ n'est pas un extremum local (c'est un point col).

> [!METHODE]
> Pour réfuter un extremum local en un point critique, il suffit d'exhiber deux courbes passant par ce point le long desquelles la différence change de signe.

### Q35

> [!INDICATION]
> Majorer $|\sin(xt)| \leq 1$ et $|\cos(xt)| \leq 1$, puis reconnaître des intégrales convergentes déjà étudiées ($e^{-t^2}$ et $t e^{-t^2}$).

#### Solution

On a $|\sin(xt)e^{-t^2}| \leq e^{-t^2}$ et $\int_0^{+\infty} e^{-t^2}\,\mathrm{d}t = \frac{\sqrt{\pi}}{2}$ converge. De même $|t\cos(xt)e^{-t^2}| \leq t e^{-t^2}$, intégrable sur $[0,+\infty[$ (Q25 avec $n = 1$). Par comparaison, les deux intégrales de l'énoncé convergent (absolument).

### Q36

> [!INDICATION]
> Énoncer la formule de Taylor avec reste intégral à l'ordre $n$, avec ses hypothèses : $f$ de classe $C^{n+1}$ sur le segment entre $a$ et $x$.

#### Solution

Formule de Taylor avec reste intégral à l'ordre $n$ : si $f$ est de classe $C^{n+1}$ sur le segment d'extrémités $a$ et $x$, alors

$$f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x-a)^k + \int_a^x \frac{(x-t)^n}{n!}\,f^{(n+1)}(t)\,\mathrm{d}t.$$

### Q37

> [!INDICATION]
> Appliquer Q36 à $\sin$ à l'ordre $1$ entre $a$ et $a+\lambda$. Majorer le reste intégral en utilisant $|\sin| \leq 1$ ; pour traiter d'un coup les deux signes de $\lambda$, poser $t = a + \lambda u$.

#### Solution

Appliquée à $\sin$ (de classe $C^\infty$) à l'ordre $1$, entre $a$ et $a + \lambda$ :

$$\sin(a+\lambda) = \sin a + \lambda\cos a + \int_a^{a+\lambda} (a+\lambda-t)(-\sin t)\,\mathrm{d}t.$$

Par le changement de variable affine $t = a + \lambda u$ (valable quel que soit le signe de $\lambda$), ce reste vaut $-\lambda^2\int_0^1 (1-u)\sin(a+\lambda u)\,\mathrm{d}u$. Comme $|\sin| \leq 1$, son module est au plus $\lambda^2\int_0^1 (1-u)\,\mathrm{d}u = \frac{\lambda^2}{2}$, d'où

$$\left|\sin(a+\lambda) - \sin a - \lambda\cos a\right| \leq \frac{\lambda^2}{2}.$$

### Q38

> [!INDICATION]
> Écrire $S(x+h) - S(x)$ comme une intégrale, appliquer Q37 à $\sin$ avec $a = xt$ et $\lambda = ht$, puis majorer le reste global par $|h|$ fois une intégrale convergente.

#### Solution

Par Q37 avec $a = xt$ et $\lambda = ht$ :

$$\sin((x+h)t) - \sin(xt) = ht\cos(xt) + R_h(t), \quad \mathrm{avec} \ |R_h(t)| \leq \frac{h^2t^2}{2}.$$

En intégrant contre $e^{-t^2}$ sur $[0,+\infty[$ (les intégrales convergent, Q35) :

$$S(x+h) - S(x) = h\int_0^{+\infty} t\cos(xt)e^{-t^2}\,\mathrm{d}t + \int_0^{+\infty} R_h(t)e^{-t^2}\,\mathrm{d}t = hC(x) + \int_0^{+\infty} R_h(t)e^{-t^2}\,\mathrm{d}t,$$

d'où

$$\left|\frac{S(x+h) - S(x)}{h} - C(x)\right| \leq \frac{|h|}{2}\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t \xrightarrow[h\to 0]{} 0,$$

car $\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t$ converge (Q25).

> [!METHODE]
> Le théorème de dérivation sous le signe intégrale n'est pas au programme de TSI : on le remplace par une majoration directe de l'écart entre le taux d'accroissement et la dérivée attendue, par $|h|$ fois une intégrale convergente.

### Q39

> [!INDICATION]
> Q38 dit exactement que le taux d'accroissement de $S$ en $x$ tend vers $C(x)$ : conclure à la dérivabilité.

#### Solution

D'après Q38, $\frac{S(x+h)-S(x)}{h} \to C(x)$ quand $h \to 0$ : $S$ est dérivable sur $\mathbb{R}$ et

$$\boxed{S'(x) = C(x).}$$

### Q40

> [!INDICATION]
> Intégration par parties dans l'intégrale définissant $C(x)$, en dérivant $\cos(xt)$ et en primitivant $t e^{-t^2}$ (comme en Q28). Le crochet donne $\frac{1}{2}$.

#### Solution

Intégration par parties avec $u = \cos(xt)$ et $\mathrm{d}v = t e^{-t^2}\,\mathrm{d}t$, donc $v = -\frac{1}{2}e^{-t^2}$ :

$$
\begin{aligned}
C(x) &= \left[-\frac{1}{2}\cos(xt)e^{-t^2}\right]_0^{+\infty} - \int_0^{+\infty}\left(-\frac{1}{2}e^{-t^2}\right)\left(-x\sin(xt)\right)\mathrm{d}t \\
&= \left(0 + \frac{1}{2}\right) - \frac{x}{2}\int_0^{+\infty}\sin(xt)e^{-t^2}\,\mathrm{d}t.
\end{aligned}
$$

$$\boxed{C(x) = \frac{1}{2} - \frac{x}{2}S(x).}$$

### Q41

> [!INDICATION]
> Combiner Q39 et Q40 pour éliminer $C$ : on obtient une équation différentielle linéaire du premier ordre en $S$.

#### Solution

D'après Q39 et Q40, $S$ est solution sur $\mathbb{R}$ de l'équation différentielle linéaire du premier ordre :

$$\boxed{S'(x) + \frac{x}{2}S(x) = \frac{1}{2}.}$$

### Q42

> [!INDICATION]
> Résoudre l'équation différentielle de Q41 par la méthode du facteur intégrant $\mu(x) = e^{\int \frac{x}{2}\,\mathrm{d}x} = e^{x^2/4}$. Utiliser la condition initiale $S(0) = 0$.

#### Solution

Multiplions l'équation $S'(x) + \frac{x}{2}S(x) = \frac{1}{2}$ par le facteur intégrant $\mu(x) = e^{x^2/4}$ :

$$\left(e^{x^2/4}S(x)\right)' = e^{x^2/4}S'(x) + \frac{x}{2}e^{x^2/4}S(x) = \frac{1}{2}e^{x^2/4}.$$

Comme $S(0) = \int_0^{+\infty}\sin(0)\,e^{-t^2}\,\mathrm{d}t = 0$, en intégrant entre $0$ et $x$ :

$$e^{x^2/4}S(x) - S(0) = \frac{1}{2}\int_0^x e^{t^2/4}\,\mathrm{d}t,$$

d'où

$$\boxed{S(x) = \frac{1}{2}e^{-x^2/4}\int_0^x e^{t^2/4}\,\mathrm{d}t.}$$

> [!METHODE]
> Équation linéaire du premier ordre $y' + a(x)y = b(x)$ : facteur intégrant $e^{A(x)}$ avec $A' = a$, puis $(e^{A}y)' = e^{A}b$, et on intègre entre la condition initiale et $x$.

## Bilan

- **Problème 1** : $\phi$ est un produit scalaire sur $E$ ; la base orthonormée de $C_k$ est $\sqrt{2}\cos(kx)$ ($k \geq 1$), et la projection sur $C_k$ redonne l'harmonique de Fourier $a_k\cos(kx)$. Pour $f(x) = |\sin(2x)|$, $\frac{\pi}{2}$-périodique et paire : $f(x) = \frac{2}{\pi} - \frac{4}{\pi}\sum_{n\geq1} \frac{\cos(4nx)}{4n^2-1}$, d'où $\sum_{n\geq1} \frac{(-1)^n}{4n^2-1} = \frac{2-\pi}{4}$ (théorème de Dirichlet en $x = \frac{\pi}{4}$).
- **Problème 2** : de $f^2 = \frac{1}{2}(f+\mathrm{Id})$ on déduit $f^{-1} = 2f - \mathrm{Id}$, $E = \ker(f-\mathrm{Id}) \oplus \ker(f+\frac{1}{2}\mathrm{Id})$ (décomposition explicite par analyse-synthèse), $\ker(f+\frac{1}{2}\mathrm{Id}) = \operatorname{Im}(f-\mathrm{Id})$ (théorème du rang), puis $f^n = a_n f + b_n\mathrm{Id}$ avec $a_n = \frac{2}{3}(1-(-\frac{1}{2})^n) \to \frac{2}{3}$ et $b_n \to \frac{1}{3}$.
- **Problème 3** : moments gaussiens $I_{2p} = \frac{(2p)!}{2^{2p}p!}\sqrt{\pi}$ et $I_{2p+1} = 0$ (IPP avec $t e^{-t^2}$, parité) ; $F(x,y) = \frac{3}{4} + \frac{1}{2}(x^2+4xy+y^2) + x^2y^2$ a trois points critiques et $(0,0)$ n'est pas un extremum local (test le long de $y = \pm x$) ; $S'(x) = C(x) = \frac{1}{2} - \frac{x}{2}S(x)$ (Taylor avec reste intégral), donc $S(x) = \frac{1}{2}e^{-x^2/4}\int_0^x e^{t^2/4}\,\mathrm{d}t$ (facteur intégrant).

Méthodes à retenir : linéariser un produit trigonométrique avant d'intégrer ; utiliser parité et périodicité pour annuler des coefficients de Fourier ; analyse-synthèse + rang pour les décompositions en noyaux ; récurrence linéaire d'ordre 2 (équation caractéristique) pour les puissances d'un endomorphisme ; IPP avec la dérivée de $e^{-t^2}$ ; croissance comparée pour les gaussiennes ; Taylor avec reste intégral pour dériver sous le signe somme ; facteur intégrant pour une équation linéaire du premier ordre.

Prérequis à revoir si besoin : théorème de Dirichlet et coefficients de Fourier ; critères de diagonalisabilité ($n$ valeurs propres distinctes, base de vecteurs propres) ; théorème du rang ; formule de Taylor avec reste intégral ; intégration par parties ; équations différentielles linéaires du premier ordre.
