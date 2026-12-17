# HEC Option générale — Mathématiques I 1983 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques I du concours d'admission HEC, option générale, session 1983 (calculatrices et tout matériel électronique interdits ; seule une règle graduée est autorisée). Pour un réel $a$ fixé ($a > 0$ en partie I), le sujet comporte deux parties :

- **Partie I** : étude de la suite récurrente affine $u_{n+1} = a + \frac{u_n}{2}$, $u_0 = a$ (question 1) ; d'une suite « dominée » $v_{n+1} \le a + \frac{v_n}{2}$ (question 2) ; d'inégalités et d'intégrales liées à $e^{-x}$ (question 3) ; d'une suite $w_{n+1} \le a + \frac{w_n}{4}\int_0^n e^{-x}\,dx$ (question 4) ;
- **Partie II** : pour une fonction continue $f$ sur $\mathbb{R}_+$, majoration sous une hypothèse intégrale du type $f(x) \le a + \int_0^x f(t)e^{-t}\,dt$ (question 2, en trois cas de difficulté croissante), généralisation à un noyau $h \ge 0$ intégrable (question 4), puis obtention de la borne optimale $f(x) \le a\,e^{1-e^{-x}}$ par itération (question 5).

Les questions sont notées **Q1 à Q9 en continu** : Q1–Q4 = questions 1 à 4 de la partie I, Q5–Q9 = questions 1 à 5 de la partie II ; les sous-questions (a), (b), (c) sont traitées à l'intérieur de chaque solution.

**Convention de lecture de la source.** L'extraction du sujet a perdu les signes « moins » des exposants (ainsi $e^{-x}$, $e^{-t}$, $e^{-3t}$ apparaissent comme « e x », « e t ») et quelques constantes sont peu lisibles. Les lectures retenues ci-dessous sont les seules qui rendent chaque énoncé démontrable ; elles sont signalées au fil du texte et discutées dans la revue.

## Partie I — Suites récurrentes et exponentielle ($a > 0$)

### Q1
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

d'où $\ell = 2a$. On peut expliciter la suite : par récurrence,

$$\boxed{u_n = 2a - \frac{a}{2^n}}$$

(car $u_0 = 2a - a = a$ et $a + \frac{1}{2}\left(2a - \frac{a}{2^n}\right) = 2a - \frac{a}{2^{n+1}}$), ce qui confirme la limite :

$$\boxed{\lim_{n \to \infty} u_n = 2a.}$$

### Q2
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

**(c)** Prenons la suite définie par $v_n = a$ si $n$ est pair et $v_n = 0$ si $n$ est impair. Vérifions (2) : si $n$ est pair, $v_{n+1} = 0 \le a + \frac{a}{2}$ ; si $n$ est impair, $v_{n+1} = a \le a + 0$. La relation (2) est satisfaite, et $(v_n)$ n'est pas convergente (elle admet deux valeurs d'adhérence, $0$ et $a$). Une suite vérifiant (2) n'est donc pas nécessairement convergente.

### Q3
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

### Q4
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

## Partie II — Majoration d'une fonction continue (lemme de Gronwall)

Dans cette partie, $a$ désigne un réel quelconque et $f$ une fonction continue sur $\mathbb{R}_+$ à valeurs réelles.

### Q5
#### Solution

Pour $x \in \mathbb{R}_+$, l'intervalle $[0,x]$ est compact et $f$ est continue, donc $f([0,x])$ est une partie compacte de $\mathbb{R}$ : elle est bornée et admet une borne supérieure dans $\mathbb{R}$. Ainsi

$$g(x) = \sup_{t \in [0,x]} f(t)$$

est bien définie.

**Croissance.** Si $x \le y$, alors $[0,x] \subset [0,y]$, donc $g(x) \le g(y)$ : $g$ est croissante.

**Continuité.** Soient $0 \le x \le y$. On a $g(y) = \max\left(g(x), \sup_{t \in [x,y]} f(t)\right)$, donc

$$0 \le g(y) - g(x) \le \sup_{t \in [x,y]} f(t) - f(x) \le \sup_{t \in [x,y]} \left|f(t) - f(x)\right|.$$

Lorsque $y \to x^+$, le membre de droite tend vers $0$ par continuité de $f$ au voisinage de $x$ (continuité uniforme sur un compact) ; le même argument vaut lorsque $x \to y^-$. La fonction $g$ est donc continue sur $\mathbb{R}_+$.

### Q6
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

### Q7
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

### Q8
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

### Q9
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

## Bilan

- **Partie I.** Suite affine $u_{n+1} = a + u_n/2$ : point fixe $2a$, forme explicite $u_n = 2a - a/2^n$, convergence monotone. Comparaison de suites : $v_{n+1} \le a + v_n/2$ avec $v_0 \le a$ entraîne $v_n \le u_n$ (lemme général $v_n \le u_n + (v_0-a)/2^n$) ; la suite $(v_n)$ reste majorée mais peut diverger (contre-exemple alterné $a, 0, a, 0, \dots$). Inégalité $e^{-x} \le 1 - x + x^2/2$ sur $[0,1]$ (fonction auxiliaire, $\varphi'' \ge 0$) ; $\int_0^1 e^{-x}dx \le 2/3$ ; $\int_0^{+\infty} e^{-x}dx = 1$. Suite $w_{n+1} \le a + \frac{w_n}{4}\int_0^n e^{-x}dx \le a + w_n/4$ : comparaison à une suite affine de point fixe $4a/3$, d'où la majoration.
- **Partie II.** $g(x) = \sup_{[0,x]} f$ existe (compacité), est croissante et continue. Lemme de majoration (Gronwall) : si $f(x) \le a + \int_0^x f(t)k(t)\,dt$ avec $k \ge 0$ continue et $\int_0^{+\infty} k < +\infty$, alors $f(x) \le a e^{\int_0^x k}$ (preuve par facteur intégrant, ou par les trois cas de la question 2). Cas $k(t) = e^{-t}$ : borne optimale $f(x) \le a e^{1-e^{-x}}$, atteinte pour $f_0(x) = a e^{1-e^{-x}}$, et obtenue par itération $\varphi(x) \le \varepsilon(1-e^{-x})^n/n! \to 0$. Cas $k(t) = e^{-3t}$ : $f(x) \le a e^{(1-e^{-3x})/3} \le a e^{1/3}$.
- **Pré-requis à revoir** : suites monotones et point fixe d'une contraction affine ; continuité sur un compact, bornes atteintes ; intégration et changement de variable ; inégalité de Gronwall et méthode du facteur intégrant.
- **Limites de la source** : extraction OCR du sujet (signes « moins » des exposants perdus, quelques constantes peu lisibles en I.3, I.4, II.3) ; les lectures retenues sont celles qui rendent les énoncés démontrables — le détail figure dans la revue.
