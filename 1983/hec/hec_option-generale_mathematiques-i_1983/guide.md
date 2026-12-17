# HEC Option générale — Mathématiques I 1983 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques I du concours d'admission HEC, option générale, session 1983 (calculatrices et tout matériel électronique interdits). Pour un réel $a$ fixé ($a > 0$ en partie I), le sujet comporte deux parties et neuf questions (notées ici **Q1 à Q9 en continu** : Q1–Q4 = questions 1 à 4 de la partie I, Q5–Q9 = questions 1 à 5 de la partie II) :

- **Partie I — Suites récurrentes et exponentielle** : étude de la suite affine $u_{n+1} = a + \frac{u_n}{2}$ ($u_0 = a$), d'une suite « dominée » $v_{n+1} \le a + \frac{v_n}{2}$, d'inégalités sur $e^{-x}$ et d'intégrales, puis d'une suite $w_{n+1} \le a + \frac{w_n}{4}\int_0^n e^{-x}\,dx$. Notions mobilisées : suites monotones, point fixe d'une contraction affine, comparaison de suites, étude de fonction, intégration.
- **Partie II — Majoration d'une fonction continue (lemme de Gronwall)** : pour $f$ continue sur $\mathbb{R}_+$, on majore $f$ sous une hypothèse intégrale du type $f(x) \le a + \int_0^x f(t)e^{-t}\,dt$, en trois cas (f croissante, f positive, cas général), puis avec un noyau $h \ge 0$ intégrable, et enfin on établit la borne optimale $f(x) \le a\,e^{1-e^{-x}}$ par itération. Notions mobilisées : compacité et bornes atteintes, continuité, intégration, inégalité de Gronwall et facteur intégrant.

**Difficulté et gestion du temps.** La partie I est très classique et entièrement faisable ; la partie II demande plus d'initiative (Q6(c) et Q9(b) sont les questions les plus délicates). **Questions à ne pas manquer** : Q1, Q2(a)-(b), Q3, Q5, Q6(a), Q8, Q9(c)-(d). Le temps gagné sur la partie I permet de soigner Q6 et Q9.

**Convention de lecture de la source.** L'extraction du sujet a perdu les signes « moins » des exposants (ainsi $e^{-x}$, $e^{-t}$, $e^{-3t}$ apparaissent comme « e x », « e t ») et quelques constantes sont peu lisibles. Les lectures retenues sont les seules qui rendent chaque énoncé démontrable ; elles sont rappelées dans chaque solution et discutées dans la revue.

## Partie I — Suites récurrentes et exponentielle ($a > 0$)

**Rappel de cours.** Pour une suite récurrente affine $u_{n+1} = \alpha u_n + \beta$ avec $\alpha \ne 1$, le point fixe est $\ell = \frac{\beta}{1-\alpha}$ et l'on a $u_n - \ell = \alpha^n (u_0 - \ell)$ : la suite converge si et seulement si $|\alpha| < 1$ (ou $u_0 = \ell$), vers $\ell$. Théorème des suites monotones : une suite croissante et majorée (resp. décroissante et minorée) converge. Pour comparer deux suites récurrentes, on compare les relations de récurrence terme à terme. Enfin, pour les inégalités sur $e^{-x}$ : étudier la différence des deux membres (fonction auxiliaire) en dérivant jusqu'à un signe connu.

### Q1
> [!INDICATION]
> Pour (a), une récurrence immédiate ; penser au point fixe de l'application $x \mapsto a + x/2$.

> [!INDICATION]
> Pour (b), exprimer $u_{n+1} - u_n$ en fonction de $u_n$ et utiliser (a).

> [!INDICATION]
> Pour (c), invoquer le théorème des suites monotones, puis passer à la limite dans la relation de récurrence (licite par continuité).

#### Solution

On a $u_0 = a$ et, pour tout $n \in \mathbb{N}$ :

$$u_{n+1} = a + \frac{u_n}{2}.$$

**(a)** Montrons par récurrence que $u_n \le 2a$ pour tout $n$. Initialisation : $u_0 = a \le 2a$ car $a > 0$. Hérédité : si $u_n \le 2a$, alors

$$u_{n+1} = a + \frac{u_n}{2} \le a + a = 2a,$$

ce qui achève la récurrence.

**(b)** Pour tout $n$, d'après (a) :

$$u_{n+1} - u_n = a - \frac{u_n}{2} = \frac{2a - u_n}{2} \ge 0,$$

donc la suite $(u_n)$ est croissante.

**(c)** D'après (a) et (b), $(u_n)$ est croissante et majorée par $2a$ : elle converge vers une limite $\ell$. Par continuité de $x \mapsto a + x/2$, le passage à la limite dans la relation de récurrence donne

$$\ell = a + \frac{\ell}{2},$$

d'où $\ell = 2a$. On peut expliciter la suite : le point fixe est $2a$ et $u_0 - 2a = -a$, donc

$$\boxed{u_n = 2a - \frac{a}{2^n}}$$

ce qui confirme la limite :

$$\boxed{\lim_{n \to \infty} u_n = 2a.}$$

> [!METHODE]
> Suite affine $u_{n+1} = \alpha u_n + \beta$ : poser $\ell = \frac{\beta}{1-\alpha}$ et écrire $u_n - \ell = \alpha^n(u_0 - \ell)$. Ici $\alpha = \frac{1}{2}$, $\ell = 2a$.

### Q2
> [!INDICATION]
> Dérouler la relation (2), ou comparer $(v_n)$ à $(u_n)$ par récurrence.

> [!INDICATION]
> Lemme utile : montrer par récurrence que $v_n \le u_n + \frac{v_0-a}{2^n}$ pour tout $n$ ; l'initialisation $v_0 \le a$ est sous-entendue par l'énoncé.

> [!INDICATION]
> Pour (c), chercher une suite qui alterne entre deux valeurs simples, par exemple $a$ et $0$.

#### Solution

**(a)** L'énoncé sous-entend la condition initiale $v_0 \le a$ (sans elle l'assertion est fausse : $v_0 = 3a$ et $v_1 = a + \frac{3a}{2} = \frac{5a}{2}$ donnent $v_1 > u_1 = \frac{3a}{2}$). Montrons par récurrence la borne plus précise : pour tout entier $n$,

$$v_n \le u_n + \frac{v_0 - a}{2^n}.$$

Pour $n = 0$, c'est une égalité. Si la propriété est vraie au rang $n$, alors, d'après (2) :

$$v_{n+1} \le a + \frac{v_n}{2} \le a + \frac{u_n}{2} + \frac{v_0 - a}{2^{n+1}} = u_{n+1} + \frac{v_0 - a}{2^{n+1}},$$

ce qui achève la récurrence. En particulier, dès que $v_0 \le a$ :

$$\boxed{v_n \le u_n \quad \text{pour tout } n \ge 1.}$$

**(b)** D'après (a), pour tout $n \ge 1$, en utilisant $u_n \le 2a$ (Q1) et $2^n \ge 1$ :

$$v_n \le u_n + \frac{v_0 - a}{2^n} \le 2a + \max(v_0 - a,\, 0).$$

La suite $(v_n)$ est donc majorée :

$$\boxed{v_n \le 2a + \max(v_0 - a,\, 0).}$$

**(c)** Prenons la suite définie par $v_n = a$ si $n$ est pair et $v_n = 0$ si $n$ est impair. Vérifions (2) : si $n$ est pair, $v_{n+1} = 0 \le a + \frac{a}{2}$ ; si $n$ est impair, $v_{n+1} = a \le a + 0$. La relation (2) est satisfaite, et $(v_n)$ n'est pas convergente (deux valeurs d'adhérence $0$ et $a$). Une suite vérifiant (2) n'est donc pas nécessairement convergente.

> [!PIEGE]
> Ne pas oublier la condition initiale : sans $v_0 \le a$, l'inégalité $v_n \le u_n$ est fausse dès le rang 1. Et (2) étant une inégalité, la croissance de $(v_n)$ n'est pas acquise : d'où le contre-exemple (c).

### Q3
> [!INDICATION]
> Introduire la différence des deux membres $\varphi(x) = 1 - x + \frac{x^2}{2} - e^{-x}$ et étudier son signe en dérivant deux fois.

> [!INDICATION]
> Pour (b), intégrer l'inégalité (a) entre $0$ et $1$ (les bornes se calculent explicitement).

> [!INDICATION]
> Pour (c), primitive de $e^{-x}$, limite en $+\infty$ ; pour la seconde inégalité, minorer $e$ par $2$.

#### Solution

**(a)** Posons, pour $x \in [0,1]$, $\varphi(x) = 1 - x + \frac{x^2}{2} - e^{-x}$. Alors $\varphi(0) = 0$ et

$$\varphi'(x) = -1 + x + e^{-x}$$

$$\varphi''(x) = 1 - e^{-x}.$$

Sur $[0,1]$, on a $e^{-x} \le 1$, donc $\varphi''(x) \ge 0$ : $\varphi'$ est croissante, et comme $\varphi'(0) = 0$, on a $\varphi'(x) \ge 0$ sur $[0,1]$. Ainsi $\varphi$ est croissante sur $[0,1]$, donc $\varphi(x) \ge \varphi(0) = 0$, c'est-à-dire :

$$\boxed{e^{-x} \le 1 - x + \frac{x^2}{2} \quad \text{pour tout } x \in [0,1].}$$

**(b)** En intégrant l'inégalité (a) entre $0$ et $1$ :

$$\int_0^1 e^{-x}\,dx \le \int_0^1 \left(1 - x + \frac{x^2}{2}\right) dx = \left[x - \frac{x^2}{2} + \frac{x^3}{6}\right]_0^1 = \frac{2}{3},$$

$$\boxed{\int_0^1 e^{-x}\,dx \le \frac{2}{3}.}$$

**(c)** Pour $X > 0$ :

$$\int_0^X e^{-x}\,dx = 1 - e^{-X} \xrightarrow[X \to +\infty]{} 1,$$

donc l'intégrale $\int_0^{+\infty} e^{-x}\,dx$ est convergente (et vaut $1$). De plus :

$$\int_1^{+\infty} e^{-x}\,dx = e^{-1} \le \frac{1}{2},$$

car $e \ge 2$ (par exemple $e = \sum_{k \ge 0} \frac{1}{k!} \ge 1 + 1 = 2$). En particulier, pour tout $n$ :

$$\int_0^n e^{-x}\,dx = 1 - e^{-n} \le 1.$$

> [!METHODE]
> Pour montrer une inégalité entre fonctions sur un intervalle, poser la différence et dériver jusqu'à obtenir un signe constant (ici $\varphi'' \ge 0$, $\varphi(0) = \varphi'(0) = 0$ entraîne $\varphi \ge 0$). C'est le schéma des inégalités de Taylor alternées pour $e^{-x}$.

### Q4
> [!INDICATION]
> Majorer l'intégrale $\int_0^n e^{-x}\,dx$ grâce à Q3(c) : elle vaut $1 - e^{-n}$, donc elle est $\le 1$.

> [!INDICATION]
> On se ramène alors à $w_{n+1} \le a + \frac{w_n}{4}$ : comparer $(w_n)$ à la suite affine $(z_n)$ de même récurrence et de même terme initial $z_0 = w_0$, et expliciter $(z_n)$.

#### Solution

On lit la relation (3) sous la forme : pour tout $n \in \mathbb{N}$,

$$w_{n+1} \le a + \frac{w_n}{4}\int_0^n e^{-x}\,dx.$$

D'après Q3(c), $\int_0^n e^{-x}\,dx = 1 - e^{-n} \le 1$, donc :

$$w_{n+1} \le a + \frac{w_n}{4}.$$

Soit $(z_n)$ la suite définie par $z_0 = w_0$ et $z_{n+1} = a + \frac{z_n}{4}$. Par récurrence (même comparaison qu'en Q2), $w_n \le z_n$ pour tout $n$. Or le point fixe de $z \mapsto a + z/4$ est $L = \frac{4a}{3}$, d'où la forme explicite

$$z_n = \frac{4a}{3} + \frac{w_0 - \frac{4a}{3}}{4^n},$$

et finalement :

$$\boxed{w_n \le \frac{4a}{3} + \left|w_0 - \frac{4a}{3}\right|}$$

la suite $(w_n)$ est majorée. (Si la constante lue sur la source est $\frac{3}{4}$ au lieu de $\frac{1}{4}$, le point fixe est $4a$ : même méthode, même conclusion — voir revue.)

> [!METHODE]
> Dès qu'une inégalité de récurrence fait intervenir un coefficient $< 1$ (ici $\frac{1}{4}$ après majoration de l'intégrale), comparer à la suite affine associée et conclure par le point fixe.

## Partie II — Majoration d'une fonction continue (lemme de Gronwall)

Dans cette partie, $a$ désigne un réel quelconque et $f$ une fonction continue sur $\mathbb{R}_+$ à valeurs réelles.

**Rappel de cours.** Sur un compact, une fonction continue est bornée et atteint ses bornes (son image est compacte). Inégalité de Gronwall : si $G$ est dérivable, $G' \le G\,k$ avec $k \ge 0$, alors en posant $K(x) = \int_0^x k$, on a $(G e^{-K})' = (G' - Gk)e^{-K} \le 0$, donc $G(x) \le G(0)e^{K(x)}$ (méthode du facteur intégrant). C'est l'outil central de toute la partie II.

### Q5
> [!INDICATION]
> Pour l'existence de la borne supérieure : $[0,x]$ est compact et $f$ est continue, que vaut $f([0,x])$ ?

> [!INDICATION]
> Pour la continuité de $g$, majorer $g(y) - g(x)$ (pour $x \le y$) par $\sup_{t \in [x,y]} |f(t) - f(x)|$ et conclure.

#### Solution

Pour $x \in \mathbb{R}_+$, l'intervalle $[0,x]$ est compact et $f$ est continue, donc $f([0,x])$ est une partie compacte de $\mathbb{R}$ : elle est bornée et admet une borne supérieure dans $\mathbb{R}$. Ainsi

$$g(x) = \sup_{t \in [0,x]} f(t)$$

est bien définie.

**Croissance.** Si $x \le y$, alors $[0,x] \subset [0,y]$, donc $g(x) \le g(y)$ : $g$ est croissante.

**Continuité.** Soient $0 \le x \le y$. On a $g(y) = \max\left(g(x), \sup_{t \in [x,y]} f(t)\right)$, donc

$$0 \le g(y) - g(x) \le \sup_{t \in [x,y]} f(t) - f(x) \le \sup_{t \in [x,y]} \left|f(t) - f(x)\right|.$$

Lorsque $y \to x^+$, le membre de droite tend vers $0$ par continuité de $f$ au voisinage de $x$ (continuité uniforme sur un compact) ; le même argument vaut lorsque $x \to y^-$. La fonction $g$ est donc continue sur $\mathbb{R}_+$.

> [!METHODE]
> La fonction « sup glissant » $g(x) = \sup_{[0,x]} f$ est croissante et continue dès que $f$ l'est ; c'est elle qui permet de se ramener au cas croissant en Q6.

### Q6
> [!INDICATION]
> (a) Couper l'intégrale de (4) en $\int_0^k + \int_k^x$, et majorer $f(t)$ par $f(x)$ sur $[k,x]$ grâce à la croissance de $f$.

> [!INDICATION]
> (a) Isoler $f(x)$ : le coefficient $1 - e^{-k} + e^{-x}$ est minoré par $1 - e^{-k} > 0$. Penser aussi à majorer $f$ sur $[0,k]$.

> [!INDICATION]
> (b) Le supremum est atteint sur le compact $[0,x]$ : écrire $g(x) = f(t_x)$ avec $t_x \in [0,x]$, puis utiliser $f \le g$ et $g \ge 0$.

> [!INDICATION]
> (b)-(c) Montrer que $g$ (resp. $g^+ = \max(g,0)$) vérifie (4), puis appliquer (a) à cette fonction croissante.

#### Solution

On suppose que $f$ vérifie, pour tout $x \in \mathbb{R}_+$, la relation (4) :

$$f(x) \le a + \int_0^x f(t)e^{-t}\,dt.$$

**(a)** Supposons $f$ croissante. Soient $k \in \mathbb{N}$ et $x > k$. En coupant l'intégrale :

$$\int_0^x f(t)e^{-t}\,dt = \int_0^k f(t)e^{-t}\,dt + \int_k^x f(t)e^{-t}\,dt.$$

Sur $[k,x]$, la croissance donne $f(t) \le f(x)$, donc

$$\int_k^x f(t)e^{-t}\,dt \le f(x)\int_k^x e^{-t}\,dt = f(x)\left(e^{-k} - e^{-x}\right).$$

En reportant dans (4) :

$$\boxed{f(x) \le a + \int_0^k f(t)e^{-t}\,dt + \left(e^{-k} - e^{-x}\right)f(x) \qquad (x > k).}$$

On isole $f(x)$ :

$$f(x)\left(1 - e^{-k} + e^{-x}\right) \le a + \int_0^k f(t)e^{-t}\,dt =: C_k,$$

où $C_k$ est une constante finie ($f$ continue sur le compact $[0,k]$). Comme $1 - e^{-k} + e^{-x} \ge 1 - e^{-k} > 0$ pour $x > k$ :

$$f(x) \le \frac{C_k}{1 - e^{-k} + e^{-x}}$$

et, le dénominateur étant au moins $1 - e^{-k}$ :

$$f(x) \le \frac{\max(C_k, 0)}{1 - e^{-k}} \qquad (x > k).$$

Sur $[0,k]$, la croissance donne $f(x) \le f(k)$. Finalement, $f$ est majorée sur $\mathbb{R}_+$ tout entière.

**(b)** Supposons $f \ge 0$. Soit $g$ la fonction de Q5. Pour $x \in \mathbb{R}_+$, le supremum est atteint (continuité de $f$ sur le compact $[0,x]$) : il existe $t_x \in [0,x]$ tel que $g(x) = f(t_x)$. Alors :

$$g(x) = f(t_x) \le a + \int_0^{t_x} f(t)e^{-t}\,dt \le a + \int_0^{t_x} g(t)e^{-t}\,dt,$$

car $f \le g$ pointvement. Comme $g \ge f \ge 0$, on a $\int_{t_x}^x g(t)e^{-t}\,dt \ge 0$, donc

$$g(x) \le a + \int_0^x g(t)e^{-t}\,dt :$$

la fonction $g$ vérifie (4). Or $g$ est croissante (Q5), donc d'après (a) appliquée à $g$, $g$ est majorée. Comme $f \le g$, **la fonction $f$ est majorée**.

**(c)** Sans hypothèse sur $f$. Posons $g^+ = \max(g, 0)$, où $g$ est la fonction de Q5 : $g^+$ est continue, croissante et positive. Vérifions que $g^+$ vérifie une inégalité de type (4), avec la constante $|a|$. Si $g(x) \le 0$, alors $g^+(x) = 0 \le |a| + \int_0^x g^+(t)e^{-t}\,dt$. Si $g(x) > 0$, il existe $t_x \in [0,x]$ tel que $g(x) = f(t_x)$, d'où

$$g^+(x) = g(x) = f(t_x) \le a + \int_0^{t_x} f(t)e^{-t}\,dt \le a + \int_0^{t_x} g^+(t)e^{-t}\,dt \le |a| + \int_0^x g^+(t)e^{-t}\,dt.$$

La fonction $g^+$, croissante, vérifie donc (4) (avec $|a|$) : d'après (a), elle est majorée. Comme $f \le g \le g^+$, **la fonction $f$ est majorée**.

> [!PIEGE]
> En (b) et (c), c'est l'extension de l'intégrale de $[0,t_x]$ à $[0,x]$ qui exige un signe constant : c'est pourquoi on travaille avec $g \ge 0$ (ou $g^+ \ge 0$), et non avec $g$ quelconque.

### Q7
> [!INDICATION]
> Poser $G(x) = a + \int_0^x f(t)e^{-3t}\,dt$ ; alors $f \le G$ et l'on peut majorer $G'(x)$ par $G(x)e^{-3x}$.

> [!INDICATION]
> Appliquer le facteur intégrant : dériver $H(x) = G(x)\,e^{\frac{e^{-3x}}{3}}$ et conclure.

#### Solution

On suppose que $f$ vérifie, pour tout $x \in \mathbb{R}_+$, la relation (5) :

$$f(x) \le a + \int_0^x f(t)e^{-3t}\,dt.$$

Posons $G(x) = a + \int_0^x f(t)e^{-3t}\,dt$. Alors $f \le G$, $G$ est dérivable, et

$$G'(x) = f(x)e^{-3x} \le G(x)e^{-3x}.$$

Considérons $H(x) = G(x)\,e^{\frac{e^{-3x}}{3}}$. Alors

$$H'(x) = \left(G'(x) - G(x)e^{-3x}\right)e^{\frac{e^{-3x}}{3}} \le 0,$$

donc $H(x) \le H(0) = a$, c'est-à-dire

$$\boxed{f(x) \le G(x) \le a\,e^{\frac{1 - e^{-3x}}{3}}.}$$

Si $a > 0$, cette borne majore $f(x)$ par $a e^{1/3}$ ; si $a \le 0$, elle est $\le 0$. Dans les deux cas, **la fonction $f$ est majorée**.

(Si le « 3 » de la source se lit comme un coefficient devant l'intégrale plutôt qu'un exposant, on obtient de même $f(x) \le a e^{3(1-e^{-x})} \le a e^3$ : même conclusion — voir revue.)

> [!METHODE]
> C'est exactement le schéma de Gronwall avec le noyau $k(t) = e^{-3t}$ : $G' \le Gk$ entraîne $G(x) \le G(0)e^{\int_0^x k}$.

### Q8
> [!INDICATION]
> Généraliser Q7 : poser $K(x) = \int_0^x h(t)\,dt$ et $G(x) = a + \int_0^x f(t)h(t)\,dt$ ; utiliser $h \ge 0$ pour majorer $G'(x)$ par $G(x)h(x)$.

> [!INDICATION]
> Dériver $G e^{-K}$ (facteur intégrant) et conclure grâce à la convergence de $\int_0^{+\infty} h(t)\,dt$.

#### Solution

On suppose $h \ge 0$ continue sur $\mathbb{R}_+$, $\int_0^{+\infty} h(t)\,dt$ convergente, et $f$ vérifie, pour tout $x \in \mathbb{R}_+$, la relation (6) :

$$f(x) \le a + \int_0^x f(t)h(t)\,dt.$$

Posons $K(x) = \int_0^x h(t)\,dt$ ; $K$ est croissante et $K(x) \le K_\infty := \int_0^{+\infty} h(t)\,dt < +\infty$. Posons $G(x) = a + \int_0^x f(t)h(t)\,dt$. Alors $f \le G$ et, comme $h \ge 0$ :

$$G'(x) = f(x)h(x) \le G(x)h(x).$$

Soit $H = G e^{-K}$ ; alors

$$H'(x) = \left(G'(x) - G(x)h(x)\right)e^{-K(x)} \le 0,$$

donc $H(x) \le H(0) = a$, soit

$$G(x) \le a\,e^{K(x)}.$$

Finalement :

$$\boxed{f(x) \le G(x) \le a\,e^{K(x)} \le \max(a, 0)\,e^{K_\infty},}$$

et **la fonction $f$ est majorée** (par $0$ si $a \le 0$).

> [!METHODE]
> Gronwall général : $f(x) \le a + \int_0^x f(t)h(t)\,dt$ avec $h \ge 0$ intégrable entraîne $f(x) \le a e^{\int_0^x h}$. Retenez la preuve (facteur intégrant $e^{-K}$), elle tombe régulièrement.

### Q9
> [!INDICATION]
> (a) Écrire $a\,e^{1-e^{-x}}$ comme $a$ plus l'intégrale entre $0$ et $x$ de sa dérivée, puis soustraire membre à membre dans (4).

> [!INDICATION]
> (b) Récurrence sur $n$ en injectant (a) ; le changement de variable $u = 1 - e^{-t}$ fait apparaître une puissance.

> [!INDICATION]
> (c) Passer à la limite $n \to \infty$ dans (b) : une puissance divisée par $n!$ tend vers $0$.

> [!INDICATION]
> (d) Exhiber une fonction continue qui réalise l'égalité dans (4) ; penser à la solution de l'équation avec égalité.

#### Solution

On suppose que $f$ vérifie (4) et on pose

$$\varphi(x) = f(x) - a\,e^{1 - e^{-x}}.$$

**(a)** Remarquons que $\frac{d}{dt}\left(a e^{1-e^{-t}}\right) = a e^{1-e^{-t}} e^{-t}$, donc

$$a\,e^{1-e^{-x}} = a + \int_0^x a\,e^{1-e^{-t}} e^{-t}\,dt.$$

En reportant dans (4) :

$$\varphi(x) = f(x) - a e^{1-e^{-x}} \le \int_0^x \left(f(t) - a e^{1-e^{-t}}\right) e^{-t}\,dt,$$

c'est-à-dire :

$$\boxed{\varphi(x) \le \int_0^x \varphi(t)e^{-t}\,dt \qquad (\forall x \in \mathbb{R}_+).}$$

**(b)** Soit $c \in \mathbb{R}_+$ et $\varepsilon = \sup_{x \in [0,c]} \varphi(x)$ (borne atteinte car $\varphi$ est continue sur le compact $[0,c]$). Montrons par récurrence sur $n$ que, pour tout $x \in [0,c]$ :

$$\varphi(x) \le \varepsilon\,\frac{(1-e^{-x})^n}{n!}.$$

Initialisation ($n = 0$) : $\varphi(x) \le \varepsilon$ par définition de $\varepsilon$. Hérédité : si la propriété est vraie au rang $n$, alors, d'après (a) :

$$\varphi(x) \le \int_0^x \varphi(t)e^{-t}\,dt \le \frac{\varepsilon}{n!}\int_0^x (1-e^{-t})^n e^{-t}\,dt.$$

Par le changement de variable $u = 1 - e^{-t}$ (donc $du = e^{-t}\,dt$) :

$$\int_0^x (1-e^{-t})^n e^{-t}\,dt = \int_0^{1-e^{-x}} u^n\,du = \frac{(1-e^{-x})^{n+1}}{n+1}.$$

D'où

$$\boxed{\varphi(x) \le \varepsilon\,\frac{(1-e^{-x})^{n+1}}{(n+1)!},}$$

ce qui achève la récurrence.

**(c)** Soit $x \in \mathbb{R}_+$. Pour $c > x$ fixé et $n \to \infty$, on a $\frac{(1-e^{-x})^n}{n!} \to 0$ (car $0 \le 1 - e^{-x} < 1$ si $x > 0$, et $1 - e^{-x} = 0$ si $x = 0$). D'après (b), $\varphi(x) \le 0$, donc :

$$\boxed{f(x) \le a\,e^{1-e^{-x}} \qquad (\forall x \in \mathbb{R}_+).}$$

**(d)** Soit $\psi$ une fonction telle que $f(x) \le \psi(x)$ pour tout $x \in \mathbb{R}_+$ et toute fonction continue $f$ vérifiant (4). La fonction $f_0(x) = a e^{1-e^{-x}}$ est continue et vérifie (4) avec égalité, car

$$a + \int_0^x f_0(t)e^{-t}\,dt = a + a\left[e^{1-e^{-t}}\right]_0^x = a + a\left(e^{1-e^{-x}} - 1\right) = f_0(x).$$

On a donc $f_0(x) \le \psi(x)$, c'est-à-dire :

$$\boxed{\psi(x) \ge a\,e^{1-e^{-x}} \qquad (\forall x \in \mathbb{R}_+).}$$

La borne obtenue en (c) est donc optimale.

> [!METHODE]
> Itération de Gronwall : de $\varphi(x) \le \int_0^x \varphi(t)e^{-t}\,dt$ et $\varphi \le \varepsilon$ sur $[0,c]$, on tire $\varphi(x) \le \varepsilon\frac{(1-e^{-x})^n}{n!}$ pour tout $n$, puis $\varphi \le 0$ à la limite. C'est la preuve « élémentaire » de la borne $a e^{1-e^{-x}}$.

## Bilan

**Méthodes à retenir.**

- **Partie I.** Suite affine $u_{n+1} = a + u_n/2$ : point fixe $2a$, forme explicite $u_n = 2a - a/2^n$ (Q1). Comparaison de suites : $v_{n+1} \le a + v_n/2$ avec $v_0 \le a$ entraîne $v_n \le u_n$ via le lemme $v_n \le u_n + (v_0-a)/2^n$ ; la suite reste majorée mais peut diverger (contre-exemple alterné $a, 0, a, 0, \dots$) (Q2). Inégalité $e^{-x} \le 1 - x + x^2/2$ sur $[0,1]$ par étude de la différence ($\varphi'' \ge 0$) ; $\int_0^1 e^{-x}dx \le 2/3$ ; $\int_0^{+\infty} e^{-x}dx = 1$ (Q3). Suite $w_{n+1} \le a + \frac{w_n}{4}\int_0^n e^{-x}dx \le a + w_n/4$ : comparaison à une suite affine de point fixe $4a/3$ (Q4).
- **Partie II.** La fonction « sup glissant » $g(x) = \sup_{[0,x]} f$ existe (compacité), est croissante et continue (Q5). Si $f(x) \le a + \int_0^x f(t)e^{-t}\,dt$ : cas $f$ croissante (couper en $\int_0^k + \int_k^x$), cas $f \ge 0$ ($g$ vérifie (4)), cas général ($g^+ = \max(g,0)$ vérifie (4) avec $|a|$) (Q6). Noyau $e^{-3t}$ : facteur intégrant, $f(x) \le a e^{(1-e^{-3x})/3}$ (Q7). Noyau général $h \ge 0$ intégrable : Gronwall, $f(x) \le a e^{\int_0^x h}$ (Q8). Borne optimale pour le noyau $e^{-t}$ : $f(x) \le a e^{1-e^{-x}}$, atteinte pour $f_0(x) = a e^{1-e^{-x}}$, prouvée par itération $\varphi(x) \le \varepsilon(1-e^{-x})^n/n! \to 0$ (Q9).

**Pré-requis à revoir.** Suites monotones et point fixe d'une contraction affine ; comparaison de suites par récurrence ; continuité sur un compact et bornes atteintes ; intégration, changement de variable, convergence d'intégrales impropres ; inégalité de Gronwall et méthode du facteur intégrant.

**Questions classiques transposables.** Q1 (suite affine, forme explicite) ; Q2 (lemme de comparaison, contre-exemple alterné) ; Q3 (inégalité de Taylor pour $e^{-x}$, intégrales) ; Q6 (couper une intégrale, sup atteint) ; Q8-Q9 (Gronwall, facteur intégrant, itération $c^n/n!$).

**Limites de la source.** Extraction OCR du sujet : signes « moins » des exposants perdus, quelques constantes peu lisibles (I.3(b), I.3(c), I.4, II.3) ; les lectures retenues sont celles qui rendent les énoncés démontrables — le détail figure dans la revue.
