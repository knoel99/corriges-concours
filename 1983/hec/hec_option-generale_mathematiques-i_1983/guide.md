# HEC Option générale — Mathématiques I 1983 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/226582c011736684e9bc3f15444ddae2253c2311#diff-40b60d6e07e03a3b9a62301d33257a742f3364f1b297cf1a909a83567c18947a) |

## Présentation du sujet

Épreuve de Mathématiques I du concours d'admission HEC, option générale, session 1983 (calculatrices et tout matériel électronique interdits). Pour un réel $a$ fixé ($a \ge 0$ en partie I), le sujet comporte deux parties et neuf questions (notées ici **Q1 à Q9 en continu** : Q1–Q4 = questions 1 à 4 de la partie I, Q5–Q9 = questions 1 à 5 de la partie II) :

- **Partie I — Suites récurrentes et exponentielle** : étude de la suite $u_{n+1} = a + \frac{1-e^{-n}}{2}\,u_n$ ($u_0 = a$), d'une suite « dominée » $v_{n+1} \le a + \frac{1-e^{-n}}{2}\,v_n$, d'inégalités sur $e^{-x}$ et d'intégrales de $e^{-x^3}$, puis d'une suite $w_{n+1} \le a + \frac{w_n}{4}\int_0^n e^{-x^3}\,dx$. Notions mobilisées : suites monotones, passage à la limite, comparaison de suites, étude de fonction, intégration.
- **Partie II — Majoration d'une fonction continue (lemme de Gronwall)** : pour $f$ continue sur $\mathbb{R}_+$, on majore $f$ sous une hypothèse intégrale du type $f(x) \le a + \int_0^x f(t)e^{-t}\,dt$, en trois cas (f croissante, f positive, cas général), puis avec un noyau $h \ge 0$ intégrable, et enfin on établit la borne optimale $f(x) \le a\,e^{1-e^{-x}}$ par itération. Notions mobilisées : compacité et bornes atteintes, continuité, intégration, inégalité de Gronwall et facteur intégrant.

**Difficulté et gestion du temps.** La partie I est très classique et entièrement faisable ; la partie II demande plus d'initiative (Q6(c) et Q9(b) sont les questions les plus délicates). **Questions à ne pas manquer** : Q1, Q2(a)-(b), Q3, Q5, Q6(a), Q8, Q9(c)-(d). Le temps gagné sur la partie I permet de soigner Q6 et Q9.

**Convention de lecture de la source.** Le texte extrait du PDF perd les signes « moins » des exposants (ainsi $e^{-x^3}$ apparaît comme « e x 3 ») ; les énoncés ont été relus sur l'image du PDF, qui est lisible : relations (1) et (2) avec le coefficient $\frac{1-e^{-n}}{2}$, intégrales de I.3 et relation (3) en $e^{-x^3}$, relation (5) en $e^{-t^3}$. L'image porte « $a \ge 0$ » en partie I (le texte extrait porte « $a > 0$ ») ; seul le contre-exemple de I.2(c) suppose $a > 0$.

## Partie I — Suites récurrentes et exponentielle ($a \ge 0$)

**Rappel de cours.** Pour une suite récurrente affine $u_{n+1} = \alpha u_n + \beta$ avec $\alpha \ne 1$, le point fixe est $\ell = \frac{\beta}{1-\alpha}$ et l'on a $u_n - \ell = \alpha^n (u_0 - \ell)$ : la suite converge si et seulement si $|\alpha| < 1$ (ou $u_0 = \ell$), vers $\ell$. Théorème des suites monotones : une suite croissante et majorée (resp. décroissante et minorée) converge. Pour comparer deux suites récurrentes, on compare les relations de récurrence terme à terme. Enfin, pour les inégalités sur $e^{-x}$ : étudier la différence des deux membres (fonction auxiliaire) en dérivant jusqu'à un signe connu.

### Q1
> [!INDICATION]
> Pour (a), une récurrence immédiate, en majorant le coefficient $c_n = \frac{1-e^{-n}}{2}$ par $\frac12$ (et en utilisant $c_n \ge 0$).

> [!INDICATION]
> Pour (b), montrer par récurrence que $u_{n+1} \ge u_n$ : la croissance de $c_n$ et la positivité de $u_n$ suffisent.

> [!INDICATION]
> Pour (c), invoquer le théorème des suites monotones, puis passer à la limite dans la relation de récurrence (licite car $c_n \to \frac12$).

#### Solution

On a $u_0 = a$ et, pour tout $n \in \mathbb{N}$ :

$$u_{n+1} = a + c_n\,u_n, \qquad c_n = \frac{1 - e^{-n}}{2}.$$

Les coefficients vérifient $c_0 = 0$, $0 \le c_n \le \frac12$, et $(c_n)$ est croissante de limite $\frac12$.

**(a)** Montrons par récurrence que $u_n \le 2a$ pour tout $n$. Initialisation : $u_0 = a \le 2a$ car $a \ge 0$. Hérédité : si $u_n \le 2a$, alors, puisque $0 \le c_n \le \frac12$,

$$u_{n+1} = a + c_n u_n \le a + c_n \cdot 2a \le a + a = 2a,$$

ce qui achève la récurrence.

**(b)** Montrons par récurrence que $u_{n+1} \ge u_n$. Pour $n = 0$ : $u_1 = a + c_0 u_0 = a = u_0$. Supposons la suite croissante jusqu'au rang $n \ge 1$ : alors $u_n \ge u_0 = a \ge 0$ et $u_n \ge u_{n-1}$. Comme $c_n \ge c_{n-1} \ge 0$,

$$u_{n+1} = a + c_n u_n \ge a + c_{n-1} u_n \ge a + c_{n-1} u_{n-1} = u_n,$$

ce qui achève la récurrence : la suite $(u_n)$ est croissante.

**(c)** D'après (a) et (b), $(u_n)$ est croissante et majorée par $2a$ : elle converge vers une limite $\ell$. Comme $c_n \to \frac12$ et $u_n \to \ell$, le passage à la limite dans $u_{n+1} = a + c_n u_n$ donne

$$\ell = a + \frac{\ell}{2},$$

d'où $\ell = 2a$ (il n'y a pas de formule explicite simple pour $u_n$ ici). Ainsi :

$$\boxed{\lim_{n \to \infty} u_n = 2a.}$$

> [!METHODE]
> Une suite $u_{n+1} = a + c_n u_n$ dont le coefficient converge (ici $c_n \to \frac12$) se traite à la manière d'une suite affine : on borne, on montre la monotonie, puis on passe à la limite dans la relation.

### Q2
> [!INDICATION]
> Dérouler la relation (2), ou comparer $(v_n)$ à $(u_n)$ par récurrence.

> [!INDICATION]
> Comparer $v_n$ à $u_n$ par récurrence à partir de $n = 1$ : $v_1 \le a + c_0 v_0 = a = u_1$, car $c_0 = 0$ ; aucune hypothèse sur $v_0$ n'est nécessaire.

> [!INDICATION]
> Pour (c), chercher une suite qui alterne entre deux valeurs simples, par exemple $a$ et $0$.

#### Solution

**(a)** Montrons que $v_n \le u_n$ pour tout $n \ge 1$, sans aucune hypothèse sur $v_0$. Pour $n = 1$ : $v_1 \le a + c_0 v_0 = a = u_1$, car $c_0 = 0$. Si $v_n \le u_n$ pour un $n \ge 1$, alors, comme $c_n \ge 0$, la relation (2) donne

$$v_{n+1} \le a + c_n v_n \le a + c_n u_n = u_{n+1},$$

ce qui achève la récurrence. Ainsi :

$$\boxed{v_n \le u_n \quad \text{pour tout } n \ge 1.}$$

**(b)** Pour $n \ge 1$, $v_n \le u_n \le 2a$ d'après (a) et Q1(a). La suite $(v_n)$ est donc majorée, par $\max(v_0, 2a)$ :

$$\boxed{v_n \le \max(v_0,\, 2a) \quad \text{pour tout } n.}$$

**(c)** Pour $a > 0$, prenons la suite définie par $v_n = a$ si $n$ est pair et $v_n = 0$ si $n$ est impair. Vérifions (2) : si $n$ est pair, $v_{n+1} = 0 \le a + c_n a$ ; si $n$ est impair, $v_{n+1} = a \le a + c_n \cdot 0$. La relation (2) est satisfaite, et $(v_n)$ n'est pas convergente (deux valeurs d'adhérence $0$ et $a$). Une suite vérifiant (2) n'est donc pas nécessairement convergente.

> [!PIEGE]
> Le coefficient de $v_0$ dans (2) est $c_0 = 0$ : la relation donne $v_1 \le a$ quelle que soit $v_0$, et il ne faut pas supposer $v_0 \le a$. Comme (2) est une inégalité, $(v_n)$ n'est en général ni croissante ni convergente : d'où le contre-exemple (c).

### Q3
> [!INDICATION]
> Introduire la différence des deux membres $\varphi(x) = 1 - x + \frac{x^2}{2} - e^{-x}$ et étudier son signe en dérivant deux fois.

> [!INDICATION]
> Pour (b), remplacer $x$ par $x^3$ dans (a) (licite car $x^3 \in [0,1]$), puis intégrer entre $0$ et $1$.

> [!INDICATION]
> Pour (c), comparer $e^{-x^3}$ à $e^{-x}$ sur $[1, +\infty)$ (car $x^3 \ge x$) ; minorer $e$ par $2$.

#### Solution

**(a)** Posons, pour $x \in [0,1]$, $\varphi(x) = 1 - x + \frac{x^2}{2} - e^{-x}$. Alors $\varphi(0) = 0$ et

$$\varphi'(x) = -1 + x + e^{-x}$$

$$\varphi''(x) = 1 - e^{-x}.$$

Sur $[0,1]$, on a $e^{-x} \le 1$, donc $\varphi''(x) \ge 0$ : $\varphi'$ est croissante, et comme $\varphi'(0) = 0$, on a $\varphi'(x) \ge 0$ sur $[0,1]$. Ainsi $\varphi$ est croissante sur $[0,1]$, donc $\varphi(x) \ge \varphi(0) = 0$, c'est-à-dire :

$$\boxed{e^{-x} \le 1 - x + \frac{x^2}{2} \quad \text{pour tout } x \in [0,1].}$$

**(b)** Pour $x \in [0,1]$, $x^3 \in [0,1]$ : on peut donc remplacer $x$ par $x^3$ dans (a), soit $e^{-x^3} \le 1 - x^3 + \frac{x^6}{2}$. En intégrant entre $0$ et $1$ :

$$\int_0^1 e^{-x^3}\,dx \le \int_0^1 \left(1 - x^3 + \frac{x^6}{2}\right) dx = \left[x - \frac{x^4}{4} + \frac{x^7}{14}\right]_0^1 = 1 - \frac{1}{4} + \frac{1}{14} = \frac{23}{28}.$$

Comme $\frac{23}{28} \le \frac{5}{6}$ (soit $138 \le 140$) :

$$\boxed{\int_0^1 e^{-x^3}\,dx \le \frac{5}{6}.}$$

**(c)** Pour $x \ge 1$, $x^3 \ge x$, donc $0 < e^{-x^3} \le e^{-x}$. Pour $X \ge 1$ :

$$0 \le \int_1^X e^{-x^3}\,dx \le \int_1^X e^{-x}\,dx = e^{-1} - e^{-X} \le e^{-1} \le \frac{1}{2},$$

car $e \ge 2$ (par exemple $e = \sum_{k \ge 0} \frac{1}{k!} \ge 1 + 1 = 2$). La fonction $X \mapsto \int_1^X e^{-x^3}\,dx$ est donc croissante et majorée : l'intégrale $\int_1^{+\infty} e^{-x^3}\,dx$ converge et

$$\boxed{\int_1^{+\infty} e^{-x^3}\,dx \le \frac{1}{2}.}$$

Comme $\int_0^1 e^{-x^3}\,dx$ est finie, $\int_0^{+\infty} e^{-x^3}\,dx$ est convergente. En particulier, pour tout $n \ge 0$ :

$$0 \le \int_0^n e^{-x^3}\,dx \le \frac{5}{6} + \frac{1}{2} = \frac{4}{3}.$$

> [!METHODE]
> Pour montrer une inégalité entre fonctions sur un intervalle, poser la différence et dériver jusqu'à obtenir un signe constant (ici $\varphi'' \ge 0$, $\varphi(0) = \varphi'(0) = 0$ entraîne $\varphi \ge 0$). C'est le schéma des inégalités de Taylor alternées pour $e^{-x}$.

### Q4
> [!INDICATION]
> Majorer $\int_0^n e^{-x^3}\,dx$ grâce à Q3(b) et (c) : elle est $\le \frac43$, donc le coefficient $\frac14\int_0^n e^{-x^3}\,dx$ est $\le \frac13$.

> [!INDICATION]
> On se ramène alors à $w_{n+1} \le a + \frac{w_n}{3}$ si $w_n \ge 0$ : montrer par récurrence que $w_n \le \max(w_0, \frac{3a}{2}, 0)$.

#### Solution

On pose $\gamma_n = \frac{1}{4}\int_0^n e^{-x^3}\,dx$ : la relation (3) s'écrit $w_{n+1} \le a + \gamma_n w_n$. D'après Q3(b) et (c), $0 \le \int_0^n e^{-x^3}\,dx \le \frac{4}{3}$ pour tout $n$, donc :

$$0 \le \gamma_n \le \frac{1}{3}.$$

Montrons par récurrence que $w_n \le M$, où $M = \max\left(w_0,\, \frac{3a}{2},\, 0\right) \ge 0$. C'est vrai pour $n = 0$. Si $w_n \le M$, alors, puisque $0 \le \gamma_n \le \frac{1}{3}$ :

$$w_{n+1} \le a + \gamma_n w_n \le a + \gamma_n M \le a + \frac{M}{3} \le M,$$

la dernière inégalité équivalant à $M \ge \frac{3a}{2}$, vraie par définition de $M$. La suite $(w_n)$ est donc majorée :

$$\boxed{w_n \le \max\left(w_0,\, \frac{3a}{2},\, 0\right) \quad \text{pour tout } n.}$$

> [!METHODE]
> Si $w_{n+1} \le a + \gamma w_n$ avec $0 \le \gamma < 1$ (ici $\gamma = \frac13$, après majoration de l'intégrale), la suite reste majorée par $\max\left(w_0, \frac{a}{1-\gamma}, 0\right)$ : même récurrence que ci-dessus, le point fixe $\frac{a}{1-\gamma}$ valant ici $\frac{3a}{2}$.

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
> (a) Isoler $f(x)$ : le coefficient $1 - e^{-k} + e^{-x}$ est minoré par $1 - e^{-k} > 0$, ce qui exige $k \ge 1$ (pour $k = 0$, il s'annule). Penser aussi à majorer $f$ sur $[0,k]$.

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

où $C_k$ est une constante finie ($f$ continue sur le compact $[0,k]$). Pour $k \ge 1$ (le cas $k = 0$ annule le coefficient $1 - e^{-k}$), $1 - e^{-k} + e^{-x} \ge 1 - e^{-k} > 0$ pour $x > k$ :

$$f(x) \le \frac{C_k}{1 - e^{-k} + e^{-x}}$$

et, le dénominateur étant au moins $1 - e^{-k}$ :

$$f(x) \le \frac{\max(C_k, 0)}{1 - e^{-k}} \qquad (x > k).$$

Sur $[0,k]$, la croissance donne $f(x) \le f(k)$. Finalement, $f$ est majorée sur $\mathbb{R}_+$ tout entière.

**(b)** Supposons $f \ge 0$. Soit $g$ la fonction de Q5. Pour $x \in \mathbb{R}_+$, le supremum est atteint (continuité de $f$ sur le compact $[0,x]$) : il existe $t_x \in [0,x]$ tel que $g(x) = f(t_x)$. Alors :

$$g(x) = f(t_x) \le a + \int_0^{t_x} f(t)e^{-t}\,dt \le a + \int_0^{t_x} g(t)e^{-t}\,dt,$$

car $f \le g$ ponctuellement. Comme $g \ge f \ge 0$, on a $\int_{t_x}^x g(t)e^{-t}\,dt \ge 0$, donc

$$g(x) \le a + \int_0^x g(t)e^{-t}\,dt :$$

la fonction $g$ vérifie (4). Or $g$ est croissante (Q5), donc d'après (a) appliquée à $g$, $g$ est majorée. Comme $f \le g$, **la fonction $f$ est majorée**.

**(c)** Sans hypothèse sur $f$. Posons $g^+ = \max(g, 0)$, où $g$ est la fonction de Q5 : $g^+$ est continue, croissante et positive. Vérifions que $g^+$ vérifie une inégalité de type (4), avec la constante $|a|$. Si $g(x) \le 0$, alors $g^+(x) = 0 \le |a| + \int_0^x g^+(t)e^{-t}\,dt$. Si $g(x) > 0$, il existe $t_x \in [0,x]$ tel que $g(x) = f(t_x)$, d'où

$$g^+(x) = g(x) = f(t_x) \le a + \int_0^{t_x} f(t)e^{-t}\,dt \le a + \int_0^{t_x} g^+(t)e^{-t}\,dt \le |a| + \int_0^x g^+(t)e^{-t}\,dt.$$

La fonction $g^+$, croissante, vérifie donc (4) (avec $|a|$) : d'après (a), elle est majorée. Comme $f \le g \le g^+$, **la fonction $f$ est majorée**.

> [!PIEGE]
> En (b) et (c), c'est l'extension de l'intégrale de $[0,t_x]$ à $[0,x]$ qui exige un signe constant : c'est pourquoi on travaille avec $g \ge 0$ (ou $g^+ \ge 0$), et non avec $g$ quelconque.

### Q7
> [!INDICATION]
> Q7 est le cas $h(t) = e^{-t^3}$ de Q8 : vérifier que $h$ est continue, positive, et d'intégrale convergente (Q3).

> [!INDICATION]
> Appliquer le facteur intégrant $e^{-K}$ avec $K(x) = \int_0^x e^{-t^3}\,dt \le \frac43$ (Q3(b) et (c)).

#### Solution

On suppose que $f$ vérifie, pour tout $x \in \mathbb{R}_+$, la relation (5) :

$$f(x) \le a + \int_0^x f(t)\,e^{-t^3}\,dt.$$

C'est la relation (6) de la question 8 avec $h(t) = e^{-t^3}$ : $h$ est continue et positive, et $\int_0^{+\infty} h$ converge avec $\int_0^{+\infty} h \le \frac{4}{3}$ (Q3). Posons $G(x) = a + \int_0^x f(t)e^{-t^3}\,dt$ et $K(x) = \int_0^x e^{-t^3}\,dt$. Alors $f \le G$, $G' = f e^{-x^3} \le G e^{-x^3}$, et $H = G e^{-K}$ vérifie $H' = (G' - G e^{-x^3})e^{-K} \le 0$ : donc $H(x) \le H(0) = a$, soit

$$\boxed{f(x) \le G(x) \le a\,e^{K(x)} \le \max(a, 0)\,e^{4/3}.}$$

Ainsi **la fonction $f$ est majorée** (par $0$ si $a \le 0$).

> [!PIEGE]
> Ne pas conclure $a\,e^{1/3}$ : le noyau est $e^{-t^3}$, et non $e^{-3t}$. La fonction $f_1(x) = a\exp\left(\int_0^x e^{-t^3}\,dt\right)$ vérifie (5) avec égalité ; pour $a > 0$, $f_1(1) \ge a\,e^{3/4}$ (car $\int_0^1 e^{-t^3}\,dt \ge \int_0^1 (1-t^3)\,dt = \frac34$), strictement plus grand que $a\,e^{1/3}$.

> [!METHODE]
> C'est le schéma de Gronwall avec le noyau $k(t) = e^{-t^3}$ : $G' \le Gk$ entraîne $G(x) \le G(0)e^{\int_0^x k}$, et $\int_0^{+\infty} k \le \frac43$.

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

- **Partie I.** Suite $u_{n+1} = a + c_n u_n$, $c_n = \frac{1-e^{-n}}{2} \to \frac12$ : croissante, majorée par $2a$, de limite $2a$ (Q1). Comparaison : $v_{n+1} \le a + c_n v_n$ avec $c_0 = 0$ entraîne $v_n \le u_n$ pour $n \ge 1$, sans hypothèse sur $v_0$ ; la suite reste majorée mais peut diverger (contre-exemple alterné $a, 0, a, 0, \dots$, pour $a > 0$) (Q2). Inégalité $e^{-x} \le 1 - x + x^2/2$ sur $[0,1]$ par étude de la différence ($\varphi'' \ge 0$), puis, avec $x^3$ pour $x$, $\int_0^1 e^{-x^3}dx \le \frac{23}{28} \le \frac56$ ; $\int_1^{+\infty} e^{-x^3}dx \le e^{-1} \le \frac12$ (Q3). Suite $w_{n+1} \le a + \gamma_n w_n$ avec $0 \le \gamma_n \le \frac13$ : majorée par $\max(w_0, \frac{3a}{2}, 0)$ (Q4).
- **Partie II.** La fonction « sup glissant » $g(x) = \sup_{[0,x]} f$ existe (compacité), est croissante et continue (Q5). Si $f(x) \le a + \int_0^x f(t)e^{-t}\,dt$ : cas $f$ croissante (couper en $\int_0^k + \int_k^x$), cas $f \ge 0$ ($g$ vérifie (4)), cas général ($g^+ = \max(g,0)$ vérifie (4) avec $|a|$) (Q6). Noyau $e^{-t^3}$ : cas particulier de Q8, $f(x) \le \max(a,0)\,e^{4/3}$ (Q7). Noyau général $h \ge 0$ intégrable : Gronwall, $f(x) \le a e^{\int_0^x h}$ (Q8). Borne optimale pour le noyau $e^{-t}$ : $f(x) \le a e^{1-e^{-x}}$, atteinte pour $f_0(x) = a e^{1-e^{-x}}$, prouvée par itération $\varphi(x) \le \varepsilon(1-e^{-x})^n/n! \to 0$ (Q9).

**Pré-requis à revoir.** Suites monotones et point fixe d'une contraction affine ; comparaison de suites par récurrence ; continuité sur un compact et bornes atteintes ; intégration, changement de variable, convergence d'intégrales impropres ; inégalité de Gronwall et méthode du facteur intégrant.

**Questions classiques transposables.** Q1 (suite à coefficient variable : monotonie, passage à la limite) ; Q2 (lemme de comparaison, contre-exemple alterné) ; Q3 (inégalité de Taylor pour $e^{-x}$, intégrales) ; Q6 (couper une intégrale, sup atteint) ; Q8-Q9 (Gronwall, facteur intégrant, itération $c^n/n!$).

**Limites de la source.** Le texte extrait du PDF perd les signes « moins » des exposants ; les énoncés ont été relus sur l'image du PDF. Aucun rapport de jury ni copie publiée ne figure dans le dossier source : les attentes du jury ne sont pas vérifiées ici.
