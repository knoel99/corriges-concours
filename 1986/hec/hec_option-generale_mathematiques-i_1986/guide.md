# HEC Option générale — Mathématiques I 1986 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cb59b3cd2296d39e799e34670a1d6e2093b83142#diff-e03ab4acbaeeb4ff793a16b1f0000c1d6ea1817e1ee2afce0f1440bcc8a03a91) |

## Présentation du sujet

Épreuve de Mathématiques I du concours d'admission HEC, option générale, session 1986 (4 pages, épreuve sans document ni calculatrice électronique). Le sujet prend prétexte d'une fonction très simple, $f(t) = t^3 + t$, pour faire travailler trois outils fondamentaux sur sa réciproque $g$ :

- **Partie I — Étude de g (Q1–Q8)** : variations et réciproque, dérivabilité et formule $g' = 1/f'\circ g$, développement limité en 0 obtenu par identification, équivalent en $+\infty$, allure graphique, primitive $G$ calculée par substitution. C'est de l'analyse de base, très directe si l'on connaît le théorème de la fonction réciproque.
- **Partie II — Approximation rationnelle de g (Q9–Q17)** : sur $[0,+\infty[$, la méthode de Newton appliquée à $t^3 + t = x$ produit la suite $u_{n+1}(x) = \frac{2u_n(x)^3+x}{3u_n(x)^2+1}$, $u_0(x) = x$. Il faut établir la stabilité de $[g(x),x]$, la borne $0 \leq \varphi' \leq 2/3$, la convergence monotone, le taux linéaire $\beta_n \leq (2/3)^n a$, puis l'identité quadratique exacte, et terminer par le calcul de $u_2(1) = 59/86$.
- **Partie III — Moindres carrés (Q18–Q26)** : produit scalaire discret sur $E_n$, polynômes de Lagrange (base orthonormée), interpolation $P_g$, puis projection orthogonale $H_g$ de $P_g$ sur $E_p$ et équations normales ; dernière question : un algorithme complet qui réutilise la partie II pour calculer les $g(x_k)$.

**Notions du programme mobilisées** : fonction réciproque (théorème d'inversion, DL de la réciproque), équivalents et intégration, méthode de Newton et accroissements finis, produit scalaire en dimension finie, interpolation de Lagrange, projection orthogonale et équations normales.

**Difficulté et gestion du temps** : 26 questions réparties en trois parties liées thématiquement mais indépendantes entre elles (sauf Q26, qui réutilise la partie II) ; les questions courtes (Q1, Q4, Q10, Q11, Q18–Q20, Q22) rapportent vite des points et ne doivent pas être laissées passer. Les questions un peu plus techniques sont Q5 (limite de $x^{2/3}h$), Q12 (borne $2/3$ sur $\varphi'$), Q16 (identité quadratique) et Q25 (système linéaire). Le graphe de Q6 se décrit en quelques lignes à partir des questions précédentes.

**Questions abordables à ne pas manquer** : Q1–Q3 (réciproque et DL), Q7 (substitution), Q9–Q11 (calculs directs), Q17 ($59/86$), Q18–Q21 (produit scalaire et Lagrange), Q23–Q24 (projection).

## Partie I — Étude de g

Cette partie enchaîne des questions très classiques sur la réciproque d'une fonction polynomiale : bijection (Q1), dérivabilité (Q2), DL en 0 (Q3), équivalent en $+\infty$ (Q4–Q5), graphe (Q6), puis une primitive (Q7–Q8). **Rappel de cours** : si $f$ est de classe $C^1$ et $f' \neq 0$, sa réciproque $g$ est dérivable et $g'(x) = \frac{1}{f'(g(x))}$ ; si $f$ est $C^\infty$ avec $f' \neq 0$, $g$ est $C^\infty$ (DL à tout ordre). Un DL en 0 s'obtient souvent par identification dans la relation définissant $g$, ici $g(x)^3 + g(x) = x$. Pour un équivalent en $+\infty$, on factorise par le terme dominant.

### Q1
> [!INDICATION]
> Pour l'existence de la réciproque : dérivée strictement positive, continuité, limites en $\pm\infty$. Pour l'imparité : que vaut $f(-t)$ ?

> [!INDICATION]
> Pour la croissance stricte de $g$ : raisonner par l'absurde — si $x < y$ mais $g(x) \geq g(y)$, appliquer $f$ (qui est croissante).

#### Solution
**(I.1.a)** $f'(t) = 3t^2 + 1 > 0$ : $f$ est continue et strictement croissante sur $\mathbb{R}$, avec $\lim_{-\infty} f = -\infty$ et $\lim_{+\infty} f = +\infty$. C'est une bijection de $\mathbb{R}$ sur $\mathbb{R}$, qui admet donc une fonction réciproque $g$, et pour tout réel $x$ :

$$g(x)^3 + g(x) = x$$

De plus $f(-t) = -f(t)$ : si $y = g(x)$, alors $f(-y) = -x$, donc $g(-x) = -g(x)$. **$g$ est impaire.** Si $x < y$ et $g(x) \geq g(y)$, la croissance de $f$ donnerait $x = f(g(x)) \geq f(g(y)) = y$, contradiction : donc $g(x) < g(y)$. **$g$ est strictement croissante.**

> [!METHODE]
> « $f$ bijective » se prouve par : $f$ continue + strictement monotone + limites infinies aux deux bouts (théorème des valeurs intermédiaires).

### Q2
> [!INDICATION]
> Appliquer le théorème de dérivation de la fonction réciproque : $g'(x) = 1/f'(g(x))$.

> [!INDICATION]
> Pour le sens de variation de $g'$ sans calcul : utiliser l'imparité de $g$ (qui rend $g'$ paire) et la croissance de $g$ sur $[0,+\infty[$, avec $g(0)=0$.

#### Solution
**(I.1.b)** $f$ est $C^\infty$ et $f' \neq 0$, donc $g$ est dérivable (et $C^\infty$) sur $\mathbb{R}$ :

$$g'(x) = \frac{1}{f'(g(x))} = \frac{1}{3g(x)^2 + 1}$$

Sans calcul : $g$ impaire donc $g'$ paire ($g'(-x) = g'(x)$). Sur $[0,+\infty[$, $g$ est croissante et $g(0) = 0$, donc $g(x)^2$ croît, donc $g'(x) = \frac{1}{3g(x)^2+1}$ est **décroissante** sur $[0,+\infty[$ (et croissante sur $]-\infty,0]$ par parité), avec un maximum $g'(0) = 1$. En particulier $g' > 0$ partout.

> [!PIEGE]
> Ne pas écrire $g'(x) = 1/f'(x)$ : la dérivée de la réciproque se calcule en $g(x)$, pas en $x$.

### Q3
> [!INDICATION]
> Justifier que $g$ admet un DL à tout ordre en 0 (inversion locale $C^\infty$, puisque $f'(0) = 1 \neq 0$), puis poser $g(x) = a_1x + a_2x^2 + a_3x^3 + o(x^3)$.

> [!INDICATION]
> Substituer dans $g(x)^3 + g(x) = x$ et identifier les coefficients. Attention : le cube fait apparaître $a_1^3 x^3$.

#### Solution
**(I.2.a)** $f$ étant $C^\infty$ au voisinage de 0 avec $f'(0) = 1 \neq 0$, $g$ est $C^\infty$ au voisinage de 0 : DL à tout ordre. Avec $g(x) = a_1x + a_2x^2 + a_3x^3 + o(x^3)$ :

$$x = g(x)^3 + g(x) = a_1x + a_2x^2 + (a_3 + a_1^3)x^3 + o(x^3)$$

d'où $a_1 = 1$, $a_2 = 0$, $a_3 = -1$ :

$$\boxed{g(x) = x - x^3 + o(x^3)}$$

> [!METHODE]
> DL de la réciproque en un point : poser le DL cherché avec des coefficients inconnus, substituer dans la relation de définition, identifier. Le terme en $x^3$ vient à la fois de $g$ et de $g^3$.

### Q4
> [!INDICATION]
> Montrer d'abord que $g(x) \to +\infty$ quand $x \to +\infty$. Puis factoriser $g(x)^3 + g(x) = x$ par $g(x)^3$ et conclure sur $g(x)^3/x$.

#### Solution
**(I.2.b)** $f$ bijection croissante avec $f(t) \to +\infty$ donne $g(x) \to +\infty$. De $g^3 + g = x$ :

$$\frac{g(x)^3}{x} = \frac{1}{1 + \frac{1}{g(x)^2}} \xrightarrow[x \to +\infty]{} 1$$

Donc $g(x)^3 \sim x$, soit :

$$\boxed{g(x) \sim x^{1/3} \quad (x \to +\infty)}$$

### Q5
> [!INDICATION]
> Substituer $g = x^{1/3}(1+h)$ dans $g^3 + g = x$, diviser par $x$, et mettre la relation sous la forme « $h$ fois quelque chose = ... ».

> [!INDICATION]
> Pour la limite de $x^{2/3}h(x)$ : multiplier la relation par $x^{2/3}$ et passer à la limite en utilisant $h \to 0$.

#### Solution
**(I.2.c)** Avec $g(x) = x^{1/3}(1+h(x))$ et $h(x) \to 0$ (Q4), la relation $g^3 + g = x$ divisée par $x$ s'écrit $(1+h)^3 + x^{-2/3}(1+h) = 1$, soit :

$$\boxed{h\,(3 + 3h + h^2) = -(1+h)\,x^{-2/3}}$$

En multipliant par $x^{2/3}$ : $x^{2/3}h\,(3+3h+h^2) = -(1+h)$. Quand $x \to +\infty$, $h \to 0$, donc :

$$\boxed{\lim_{x \to +\infty} x^{2/3}h(x) = -\frac{1}{3}}$$

> [!PIEGE]
> Le signe est négatif : $g(x) < x^{1/3}$ pour $x$ assez grand, ce qui se retrouvera sur le graphe (Q6).

### Q6
> [!INDICATION]
> Assembler les résultats des questions précédentes : imparité, croissance, tangente en 0 ($g'(0)=1$), concavité sur $]0,+\infty[$ (variation de $g'$), équivalent $x^{1/3}$ en $+\infty$ par valeurs inférieures.

#### Solution
**(I.2.d)** La courbe de $g$ est impaire, strictement croissante, passe par l'origine avec la tangente $y = x$. Elle est concave sur $]0,+\infty[$ (car $g'$ y décroît, Q2) et convexe sur $]-\infty,0[$ : point d'inflexion en 0, cohérent avec $g(x) = x - x^3 + o(x^3)$. En $+\infty$ elle est équivalente à $y = x^{1/3}$, par valeurs inférieures à terme (Q5).

```text
  y
  |            ___ y = x^(1/3)
  |        ___/   .... courbe de g (concave, sous x^(1/3))
  |      _/  _/
  |    _/  _/  y = x (tangente en 0)
  |  _/ _/
  |/_/
  +-------------------- x
```

### Q7
> [!INDICATION]
> Dans $G(x) = \int_0^x g(u)\,\mathrm{d}u$, poser $u = t^3 + t$, c'est-à-dire $t = g(u)$ : les bornes deviennent 0 et $g(x)$, et $\mathrm{d}u = (3t^2+1)\,\mathrm{d}t$.

#### Solution
**(I.3.a)** Par le changement de variable $u = t^3 + t$ :

$$G(x) = \int_0^{g(x)} t(3t^2+1)\,\mathrm{d}t = \frac{3}{4}g(x)^4 + \frac{1}{2}g(x)^2$$

$$\boxed{G(x) = \frac{3}{4}g(x)^4 + \frac{1}{2}g(x)^2}$$

> [!METHODE]
> Pour intégrer une fonction de $g$, penser au changement de variable $u = f(t)$ (ici $u = t^3+t$), qui « dérive » la relation $g(f(t)) = t$. Variante : intégration par parties de $\int g$, puis même substitution.

### Q8
> [!INDICATION]
> $G' = g$ donne les variations. Parité de $G$ (car $g$ est impaire). En 0 : réinjecter le DL de Q3 dans l'expression de Q7. En $+\infty$ : intégrer l'équivalent de Q4.

#### Solution
**(I.3.b)** $G'(x) = g(x)$ : $G$ est décroissante sur $]-\infty,0]$, croissante sur $[0,+\infty[$, minimale en 0 ($G(0)=0$) ; $g$ impaire donc $G$ paire. En 0, avec $g(x) = x - x^3 + o(x^3)$ :

$$G(x) = \frac{1}{2}x^2 - \frac{1}{4}x^4 + o(x^4)$$

donc $G(x) \sim \frac{x^2}{2}$. En $+\infty$, $g(u) \sim u^{1/3}$ avec positivité, donc par intégration des équivalents :

$$\boxed{G(x) \sim \frac{3}{4}x^{4/3} \quad (x \to +\infty)}$$

#### Compléments de cours — Partie I

**Théorème de la fonction réciproque.** Si $f$ est $C^1$ sur un intervalle et $f' \neq 0$, alors $f$ est une bijection de son intervalle de départ sur son image, sa réciproque $g$ est $C^1$, et $g'(x) = \frac{1}{f'(g(x))}$. Si $f$ est $C^p$ ($p \geq 1$, ou $C^\infty$) avec $f' \neq 0$, $g$ est $C^p$ (resp. $C^\infty$) : les dérivées de $g$ s'obtiennent par récurrence en dérivant $g'(x) = 1/f'(g(x))$. Conséquence : $g$ admet en tout point un DL à tout ordre si $f$ est $C^\infty$.

**DL de la réciproque par identification.** Si $f(g(x)) = x$ et si $f$ a un DL connu, on pose le DL cherché de $g$ avec des coefficients inconnus et on identifie dans $f(g(x)) = x$ (Q3). Piège : ne pas oublier les puissances du DL de $g$ dans $f(g)$.

**Équivalents et intégration.** Si $u(x) \sim v(x)$ en $+\infty$ avec $u, v$ positives et non intégrables en $+\infty$ (intégrales divergentes), alors $\int_a^x u \sim \int_a^x v$ (Q8). Pour trouver un équivalent de $g$, factoriser la relation $g^3 + g = x$ par le terme dominant $g^3$ (Q4), puis préciser avec $g = x^{1/3}(1+h)$ (Q5).

**Primitivation par substitution.** $\int_0^x g(u)\,\mathrm{d}u$ se calcule en posant $u = f(t)$ : les bornes deviennent $g(0) = 0$ et $g(x)$, et $\mathrm{d}u = f'(t)\,\mathrm{d}t$ (Q7).

## Partie II — Approximation rationnelle de g

Sur $[0,+\infty[$, on approche $g(x)$ (unique solution de $t^3 + t = x$) par la méthode de Newton : $u_0(x) = x$, $u_{n+1}(x) = \varphi(u_n(x))$ avec $\varphi(t) = \frac{2t^3+x}{3t^2+1}$. **Rappel de cours** : la méthode de Newton pour $F(t) = 0$ itère $t_{n+1} = t_n - F(t_n)/F'(t_n)$ ; ici $F(t) = t^3 + t - x$ et $t - F(t)/F'(t) = \frac{2t^3+x}{3t^2+1}$. Le théorème des accroissements finis donne $F(t) - F(s) = F'(\xi)(t-s)$ : c'est l'outil des questions Q12–Q15.

### Q9
> [!INDICATION]
> Écrire l'équation de la tangente à $C$ au point d'abscisse $t$ : $y = f(t) + f'(t)(X-t)$, puis intersecter avec $D_x : y = x$.

#### Solution
**(II.1)** La tangente en $(t, f(t))$ est $y = t^3 + t + (3t^2+1)(X-t)$. Avec $y = x$ :

$$X = t + \frac{x - t^3 - t}{3t^2+1} = \frac{2t^3 + x}{3t^2+1}$$

$$\boxed{\text{Abscisse cherchée : } \frac{2t^3 + x}{3t^2 + 1}}$$

### Q10
> [!INDICATION]
> Calculer $t - \varphi(t)$ en réduisant au même dénominateur ; reconnaître $f(t) - x = t^3 + t - x$. Conclure avec la croissance de $f$ et $f(g(x)) = x$.

#### Solution
**(II.2.a)**

$$t - \varphi(t) = \frac{t(3t^2+1) - 2t^3 - x}{3t^2+1} = \frac{t^3 + t - x}{3t^2+1}$$

Le signe de $t^3+t-x$ est celui de $t - g(x)$ (car $f$ est croissante et $f(g(x)) = x$). Pour $t \geq 0$ :

$$\boxed{t - \varphi(t) \geq 0 \iff t \geq g(x)}$$

### Q11
> [!INDICATION]
> Dériver le quotient $\varphi(t) = \frac{2t^3+x}{3t^2+1}$ ; le numérateur fait réapparaître $t^3 + t - x$.

#### Solution
**(II.2.b)**

$$\varphi'(t) = \frac{6t^2(3t^2+1) - 6t(2t^3+x)}{(3t^2+1)^2} = \frac{6t(t^3+t-x)}{(3t^2+1)^2}$$

Pour $t \geq 0$, $\varphi'(t) \geq 0 \iff t \geq g(x)$ ; en particulier $\varphi' \geq 0$ sur $[g(x), x]$.

> [!PIEGE]
> Ne pas oublier de dériver le numérateur ($6t^2$, pas $6t$) : l'erreur classique donne un numérateur faux.

### Q12
> [!INDICATION]
> Stabilité : $\varphi$ est croissante sur $[g(x),x]$ (Q11) et $g(x)$ est point fixe de $\varphi$ ; encadrer $\varphi(t)$ entre $\varphi(g(x))$ et $\varphi(x) \leq x$.

> [!INDICATION]
> Pour la borne $2/3$ : sur $[g(x),x]$, $t \geq g(x)$ donne $t^3+t-x \geq 0$, et $t \leq x$ donne $t^3+t-x \leq t^3$ (encadrement du sujet, valable pour tout $x \geq 0$). Conclure que $6t^4/(3t^2+1)^2 \leq 2/3$.

#### Solution
**(II.2.c)** Pour $t \in [g(x), x]$ : $\varphi' \geq 0$ (Q11) donc $\varphi$ croissante, et $\varphi(g(x)) = g(x)$ car $2g^3 + x = g(3g^2+1)$. Donc $g(x) = \varphi(g(x)) \leq \varphi(t) \leq \varphi(x) \leq x$ : **$[g(x),x]$ est stable par $\varphi$**.

Pour $t \in [g(x), x]$ : $t^3+t-x \geq 0$ (car $t \geq g(x)$) et $t^3+t-x \leq t^3$ (car $t \leq x$), encadrement valable pour tout $x \geq 0$. D'où :

$$0 \leq \varphi'(t) \leq \frac{6t^4}{(3t^2+1)^2} \leq \frac{2}{3}$$

car $\frac{6t^4}{(3t^2+1)^2} \leq \frac{2}{3} \iff 18t^4 \leq 2(3t^2+1)^2 = 18t^4 + 12t^2 + 2$, toujours vrai. Donc :

$$\boxed{0 \leq \varphi'(t) \leq \frac{2}{3} \quad (t \in [g(x), x])}$$

> [!PIEGE]
> Le majorant utile est $t^3$, et non $t$ : $t \leq x$ suffit, sans hypothèse sur $x$.

### Q13
> [!INDICATION]
> Récurrence : $u_0 = x \in [g(x),x]$ (car $g(x) = x - g(x)^3 \leq x$), puis stabilité (Q12) et décroissance (Q10). La limite $\ell$ vérifie $\ell = \varphi(\ell)$ par continuité, donc $\ell^3 + \ell = x$.

#### Solution
**(II.3.a)** Par récurrence, $u_n(x) \in [g(x), x]$ et $u_{n+1}(x) \leq u_n(x)$ pour tout $n$. La suite est décroissante et minorée par $g(x)$ : elle converge vers $\ell \in [g(x),x]$, avec $\ell = \varphi(\ell)$, i.e. $\ell^3 + \ell = x$, donc $\ell = g(x)$ :

Pour tout $n$, $u_n(x) \in [g(x), x]$ et la suite est décroissante, donc :

$$\boxed{\lim_{n \to \infty} u_n(x) = g(x)}$$

> [!METHODE]
> « Suite décroissante minorée + continuité de la relation de récurrence » : la limite est un point fixe de $\varphi$, et l'unicité du point fixe (ici $g(x)$) conclut.

### Q14
> [!INDICATION]
> Appliquer le théorème des accroissements finis à $\varphi$ entre $g(x)$ (point fixe) et $u_n(x)$, puis utiliser la borne $0 \leq \varphi' \leq 2/3$ de Q12.

#### Solution
**(II.3.b)** Il existe $\xi_n \in [g(x), u_n(x)]$ tel que :

$$u_{n+1}(x) - g(x) = \varphi(u_n(x)) - \varphi(g(x)) = \varphi'(\xi_n)(u_n(x) - g(x))$$

avec $0 \leq \varphi'(\xi_n) \leq \frac{2}{3}$ (Q12), d'où :

$$\boxed{0 \leq u_{n+1}(x) - g(x) \leq \frac{2}{3}(u_n(x) - g(x))}$$

### Q15
> [!INDICATION]
> Récurrence sur $\beta_n$ : pour $n=0$, $u_0(x) - g(x) = x - g(x) \leq x \leq a$ car $g \geq 0$. Puis propager l'inégalité de Q14 au sup.

#### Solution
**(II.3.c)** $\beta_0 = \sup_{x \in [0,a]}(x - g(x)) \leq a$. Si $\beta_n \leq (2/3)^n a$, alors pour tout $x \in [0,a]$ (Q14) :

$$u_{n+1}(x) - g(x) \leq \frac{2}{3}(u_n(x)-g(x)) \leq \frac{2}{3}\beta_n \leq \left(\frac{2}{3}\right)^{n+1}a$$

donc $\beta_{n+1} \leq (2/3)^{n+1}a$, et par récurrence :

$$\boxed{\beta_n \leq \left(\frac{2}{3}\right)^n a}$$

### Q16
> [!INDICATION]
> Pour l'identité : écrire $\varphi(t) - g(x)$ au même dénominateur en remplaçant $x$ par $g(x)^3 + g(x)$, puis factoriser le trinôme en $t$ (double racine évidente en $t = g(x)$).

> [!INDICATION]
> Pour la majoration : $g(x) \leq t$ donne $2t + g(x) \leq 3t$ ; étudier (ou minorer) $\frac{3t}{3t^2+1}$, dont le maximum sur $t \geq 0$ vaut $\frac{\sqrt{3}}{2}$ (atteint en $t = 1/\sqrt{3}$).

#### Solution
**(II.3.d)** Avec $g = g(x)$ et $x = g^3 + g$ :

$$\varphi(t) - g = \frac{2t^3 - 3gt^2 + g^3}{3t^2+1} = \frac{(t-g)^2(2t+g)}{3t^2+1}$$

$$\boxed{\varphi(t) - g(x) = \frac{(t-g(x))^2(2t+g(x))}{3t^2+1}}$$

La fonction $t \mapsto \frac{2t+g(x)}{3t^2+1}$ a pour dérivée $\frac{2 - 6t^2 - 6g(x)t}{(3t^2+1)^2}$ ; en tout cas, comme $g(x) \leq t$, $\frac{2t+g(x)}{3t^2+1} \leq \frac{3t}{3t^2+1} \leq \frac{\sqrt{3}}{2}$, car $\frac{3t}{3t^2+1} \leq \frac{\sqrt{3}}{2} \iff (\sqrt{3}t - 1)^2 \geq 0$. D'où :

$$\boxed{0 \leq \varphi(t) - g(x) \leq \frac{\sqrt{3}}{2}(t-g(x))^2}$$

> [!METHODE]
> C'est la **convergence quadratique** de Newton : l'erreur est (au plus) proportionnelle au carré de l'erreur précédente, avec une constante explicite $\frac{\sqrt{3}}{2}$.

### Q17
> [!INDICATION]
> Appliquer deux fois la récurrence en $x = 1$ en réduisant au même dénominateur ($u_1(1) = 3/4$). Pour la précision : encadrer $g(1)$ entre $0{,}68$ et $0{,}69$, puis appliquer Q16 à $t = u_1(1) = 3/4$.

#### Solution
**(II.3.e)** $u_0(1) = 1$, $u_1(1) = \frac{3}{4}$, et :

$$u_2(1) = \frac{2(\frac{3}{4})^3 + 1}{3(\frac{3}{4})^2 + 1} = \frac{\frac{59}{32}}{\frac{43}{16}} = \frac{59}{86}$$

$$\boxed{u_2(1) = \frac{59}{86} \approx 0{,}6860}$$

Sans calculatrice : $0{,}68^3 + 0{,}68 < 1 < 0{,}69^3 + 0{,}69$ donne $0{,}68 < g(1) < 0{,}69$, donc $u_1(1) - g(1) < 0{,}07$ ; par Q16 avec $t = u_1(1)$, $0 \leq u_2(1) - g(1) \leq \frac{\sqrt{3}}{2}(0{,}07)^2 < 4{,}3 \times 10^{-3}$. **Deux itérations suffisent donc à approcher $g(1)$ à mieux que $4{,}3 \times 10^{-3}$ près**, ce qui illustre la convergence quadratique de Q16. (Numériquement, $g(1) \approx 0{,}6823$ et l'erreur vaut $\approx 3{,}7 \times 10^{-3}$.)

#### Compléments de cours — Partie II

**Méthode de Newton.** Pour résoudre $F(t) = 0$ avec $F$ dérivable et $F' \neq 0$ au voisinage de la racine, on itère $t_{n+1} = t_n - \frac{F(t_n)}{F'(t_n)}$. Ici $F(t) = t^3+t-x$ et $t - \frac{F(t)}{F'(t)} = \frac{2t^3+x}{3t^2+1} = \varphi(t)$ (Q9). Si $F$ est croissante et convexe et que $t_0$ est à droite de la racine, la suite est monotone et converge vers la racine (ici $u_0 = x \geq g(x)$).

**Stabilité et point fixe.** Un intervalle $I$ est stable par $\varphi$ si $\varphi(I) \subset I$ ; alors toute suite $u_{n+1} = \varphi(u_n)$ à valeurs dans $I$ reste dans $I$, et si elle est monotone et bornée elle converge vers un point fixe de $\varphi$ (par continuité). Ici $\varphi(g(x)) = g(x)$ et $g(x)$ est l'unique point fixe (Q13).

**Accroissements finis et taux de convergence.** Le théorème des accroissements finis, $\varphi(t) - \varphi(s) = \varphi'(\xi)(t-s)$, transforme une borne uniforme sur $\varphi'$ (ici $0 \leq \varphi' \leq 2/3$ sur $[g(x),x]$, Q12) en une contraction : $0 \leq u_{n+1} - g \leq \frac{2}{3}(u_n - g)$ (Q14), d'où $\beta_n \leq (2/3)^n a$ (Q15). L'identité exacte $\varphi(t) - g = \frac{(t-g)^2(2t+g)}{3t^2+1}$ (Q16) donne en outre la convergence quadratique, avec constante $\frac{\sqrt{3}}{2}$.

**Lecture de l'énoncé.** La partie II porte sur $x \in [0,+\infty[$. La stabilité, la borne $2/3$ et la convergence valent pour tout $x \geq 0$ : la borne $2/3$ n'utilise que $g(x) \leq t \leq x$ (Q12).

## Partie III — Approximation polynomiale de g par la méthode des moindres carrés

On fixe $a > 0$, des nœuds distincts $x_0,\dots,x_n \in [0,a]$, et $E_n$ l'espace des polynômes de degré $\leq n$. **Rappel de cours** : un produit scalaire sur $E_n$ peut être défini par des valeurs en $n+1$ points distincts (Q18) ; les polynômes de Lagrange forment alors une base orthonormée (Q20) ; la distance à un sous-espace vectoriel est minimale en la projection orthogonale (Q23), caractérisée par l'orthogonalité du résidu (Q24) ; en écrivant la projection sur la base canonique, on obtient les **équations normales** (Q25), dont la matrice est une matrice de Gram, donc inversible.

### Q18
> [!INDICATION]
> Vérifier bilinéarité, symétrie, positivité. Pour le caractère défini : si $\sum_k P(x_k)^2 = 0$, alors $P$ a $n+1$ racines distinctes et $\deg P \leq n$.

#### Solution
**(III.1.a)** L'application est bilinéaire et symétrique, et $(P|P) = \sum_{k=0}^n P(x_k)^2 \geq 0$. Si $(P|P) = 0$, $P(x_k) = 0$ pour $k = 0,\dots,n$ : $P$, de degré $\leq n$, a $n+1$ racines distinctes, donc $P = 0$. **C'est un produit scalaire sur $E_n$.**

### Q19
> [!INDICATION]
> Penser aux polynômes de Lagrange : $L_i(X) = \prod_{j \neq i} \frac{X - x_j}{x_i - x_j}$. Pour l'unicité : un polynôme de degré $\leq n$ nul en $n+1$ points distincts est nul.

#### Solution
**(III.1.b)** $L_i \in E_n$, $L_i(x_i) = 1$, $L_i(x_j) = 0$ si $j \neq i$. Si $L$ et $L'$ conviennent, $L - L'$ est de degré $\leq n$ et s'annule en $x_0,\dots,x_n$, donc $L = L'$. **Unicité.**

### Q20
> [!INDICATION]
> Calculer $(L_i|L_j) = \sum_k L_i(x_k)L_j(x_k)$ : il vaut $\delta_{ij}$. Conclure avec $\dim E_n = n+1$.

#### Solution
**(III.1.c)** $(L_i|L_j) = \delta_{ij}$ : la famille $B = (L_0,\dots,L_n)$ est orthonormée, et comme elle a $n+1 = \dim E_n$ éléments, c'est une **base orthonormée** de $E_n$.

### Q21
> [!INDICATION]
> $P_g$ est l'interpolateur de Lagrange de $g$ aux points $x_i$ : $P_g = \sum_i g(x_i)L_i$. Dans une base orthonormée, les composantes d'un vecteur sont ses produits scalaires avec les vecteurs de base.

#### Solution
**(III.1.d)** Par unicité de l'interpolation (Q19), $P_g = \sum_{i=0}^n g(x_i)L_i$, et :

$$(P_g|L_i) = \sum_k P_g(x_k)L_i(x_k) = P_g(x_i) = g(x_i)$$

$$\boxed{P_g = \sum_{i=0}^n g(x_i)L_i}$$

$$\boxed{(P_g \mid L_i) = g(x_i)}$$

### Q22
> [!INDICATION]
> Remplacer $g(x_k)$ par $P_g(x_k)$ dans la somme définissant $N(A)$ ; reconnaître la norme au carré d'une différence.

#### Solution
**(III.2.a)**

$$N(A) = \sum_{k=0}^n (g(x_k) - A(x_k))^2 = \sum_k (P_g(x_k) - A(x_k))^2 = (P_g - A \mid P_g - A)$$

$$\boxed{N(A) = \|P_g - A\|^2}$$

### Q23
> [!INDICATION]
> $N(A)$ est le carré de la distance de $P_g$ à $A \in E_p$. Le minimum sur le sous-espace $E_p$ est atteint en un unique point : la projection orthogonale (théorème de projection en dimension finie).

#### Solution
**(III.2.b)** Il existe un unique $H_g \in E_p$, projection orthogonale de $P_g$ sur $E_p$, tel que $N(H_g) \leq N(A)$ pour tout $A \in E_p$.

> [!METHODE]
> « Minimiser une somme de carrés = projeter orthogonalement » : c'est le cœur de la méthode des moindres carrés.

### Q24
> [!INDICATION]
> Caractérisation de la projection : le résidu $P_g - H_g$ est orthogonal à $E_p$. Comme $(X^i)_{0\leq i\leq p}$ engendre $E_p$, il suffit d'écrire l'orthogonalité contre chaque $X^i$.

#### Solution
**(III.2.c)** $H_g$ projetée orthogonale de $P_g$ sur $E_p$ équivaut à $(P_g - H_g \mid A) = 0$ pour tout $A \in E_p$, soit :

$$\boxed{(H_g \mid X^i) = (P_g \mid X^i) \quad (0 \leq i \leq p)}$$

### Q25
> [!INDICATION]
> Écrire $H_g = \sum_j \lambda_j X^j$ dans les relations de Q24. Calculer $(X^j|X^i) = \sum_k x_k^{i+j}$ et $(P_g|X^i) = \sum_k g(x_k)x_k^i$. La matrice obtenue est une matrice de Gram de la famille libre $(1,X,\dots,X^p)$, donc inversible.

#### Solution
**(III.2.d)** Pour $0 \leq i \leq p$ :

$$\sum_{j=0}^p \lambda_j (X^j \mid X^i) = (P_g \mid X^i)$$

soit, avec les sommes sur $k = 0$ à $n$ :

$$
\begin{pmatrix}
\sum_k x_k^{0} & \sum_k x_k^{1} & \cdots & \sum_k x_k^{p} \\
\sum_k x_k^{1} & \sum_k x_k^{2} & \cdots & \sum_k x_k^{p+1} \\
\vdots & \vdots & & \vdots \\
\sum_k x_k^{p} & \sum_k x_k^{p+1} & \cdots & \sum_k x_k^{2p}
\end{pmatrix}
\begin{pmatrix} \lambda_0 \\ \lambda_1 \\ \vdots \\ \lambda_p \end{pmatrix}
=
\begin{pmatrix}
\sum_k g(x_k)x_k^{0} \\
\sum_k g(x_k)x_k^{1} \\
\vdots \\
\sum_k g(x_k)x_k^{p}
\end{pmatrix}
$$

Matrice de Gram d'une famille libre pour un produit scalaire défini : **inversible, donc unique solution** $(\lambda_0,\dots,\lambda_p)$ (la question écrit $(\lambda_1,\dots,\lambda_p)$ ; la somme commence à $j = 0$).

> [!PIEGE]
> Les inconnues sont les $\lambda_j$ (coefficients de $H_g$), pas les valeurs aux nœuds ; le second membre fait intervenir les $g(x_k)$, pas $P_g$ évalué autrement.

### Q26
> [!INDICATION]
> Dérouler l'algorithme : (1) choisir les nœuds ; (2) calculer chaque $g(x_k)$ par l'itération de Newton de la partie II (suite décroissante vers $g(x_k)$, Q13, avec le taux $(2/3)^m x_k$, Q15) ; (3) assembler les équations normales de Q25 avec les valeurs approchées ; (4) résoudre le système symétrique défini positif ; (5) $H_g = \sum \lambda_j X^j$.

#### Solution
**(III.2.e)** Algorithme :

1. Fixer $a > 0$, $n \geq 1$, des nœuds distincts $x_0,\dots,x_n \in [0,a]$, et $p < n$.
2. Pour chaque $x_k$, itérer $u_0 = x_k$, $u_{m+1} = \frac{2u_m^3 + x_k}{3u_m^2+1}$ : la suite décroît vers $g(x_k)$ (Q13) ; pour tout $x_k \geq 0$, l'erreur est $\leq (2/3)^m x_k$ (Q15 avec $a = x_k$), et Q16 accélère la convergence. Retenir $\hat g_k \approx g(x_k)$.
3. Assembler $M_{ij} = \sum_{k=0}^n x_k^{i+j}$ et $b_i = \sum_{k=0}^n \hat g_k x_k^i$ ($0 \leq i,j \leq p$).
4. Résoudre $M\lambda = b$ (Cholesky ou pivot de Gauss, $M$ symétrique définie positive).
5. $H_g(X) = \sum_{j=0}^p \lambda_j X^j$ est l'unique minimiseur de $N$ sur $E_p$ (avec les $\hat g_k$ du point 2, on obtient une approximation de $H_g$).

#### Compléments de cours — Partie III

**Produit scalaire discret.** Sur $E_n$, $(P|Q) = \sum_{k=0}^n P(x_k)Q(x_k)$ avec $n+1$ points distincts est un produit scalaire (Q18) : le caractère défini vient de ce qu'un polynôme de degré $\leq n$ qui s'annule en $n+1$ points distincts est nul.

**Interpolation de Lagrange.** $L_i(X) = \prod_{j \neq i}\frac{X-x_j}{x_i-x_j}$ vaut 1 en $x_i$ et 0 ailleurs (Q19) ; la famille $(L_i)$ est une base orthonormée pour le produit scalaire discret (Q20) ; tout $P \in E_n$ s'écrit $P = \sum_i P(x_i)L_i$ (Q21 avec $P = P_g$). Dans cette base, les composantes d'un vecteur sont ses produits scalaires avec les $L_i$.

**Projection et moindres carrés.** Pour un sous-espace $F$ de dimension finie, la distance $\|v - w\|$ ($w \in F$) est minimale en un unique point $p_F(v)$, caractérisé par $v - p_F(v) \perp F$ (Q23–Q24). Appliqué à $v = P_g$ et $F = E_p$, avec $N(A) = \|P_g - A\|^2$ (Q22), cela définit $H_g$. En écrivant $H_g = \sum \lambda_j X^j$, la caractérisation donne les équations normales $\sum_j (X^j|X^i)\lambda_j = (P_g|X^i)$ (Q25) : matrice de Gram $M_{ij} = \sum_k x_k^{i+j}$ (symétrique définie positive, donc inversible) et second membre $b_i = \sum_k g(x_k)x_k^i$.

**Algorithme global (Q26).** Les seules valeurs numériques à produire sont les $g(x_k)$ ; la partie II fournit pour cela une suite convergente explicite (Newton), avec taux de convergence connu. Le reste est de l'algèbre linéaire finie (assemblage + résolution d'un système SPD).

## Bilan

**Méthodes à retenir** :

- **Réciproque (Partie I)** : bijection par stricte monotonie + limites (Q1) ; $g' = 1/f'\circ g$ (Q2) ; DL de $g$ par identification dans $f\circ g = \mathrm{id}$ (Q3) ; équivalent en factorisant par le terme dominant (Q4–Q5) ; primitive de $g$ par substitution $u = f(t)$ (Q7).
- **Newton (Partie II)** : itération explicite $\varphi(t) = t - F(t)/F'(t)$ (Q9) ; signe de $t - \varphi(t)$ et de $\varphi'$ via $F(t)$ (Q10–Q11) ; stabilité d'un intervalle et point fixe (Q12–Q13) ; contraction par accroissements finis, $0 \leq \varphi' \leq 2/3$ sur $[g(x),x]$ pour $x \geq 0$ (Q12, Q14–Q15) ; identité quadratique exacte et convergence quadratique (Q16) ; application numérique $u_2(1) = 59/86$ (Q17).
- **Moindres carrés (Partie III)** : produit scalaire discret et base de Lagrange orthonormée (Q18–Q21) ; $N(A) = \|P_g - A\|^2$, le minimiseur est la projection orthogonale $H_g$ (Q22–Q23), caractérisée par $(H_g|X^i) = (P_g|X^i)$ (Q24) ; équations normales à matrice de Gram inversible (Q25) ; algorithme complet valeurs de $g$ par Newton + résolution (Q26).

**Pré-requis à revoir** : théorème de la fonction réciproque et DL, équivalents et intégration, théorème des accroissements finis, méthode de Newton, produit scalaire en dimension finie, interpolation de Lagrange, projection orthogonale et équations normales.

**Questions classiques transposables à d'autres sujets** : Q3 (DL d'une réciproque par identification), Q5 (équivalent + terme correctif d'une racine), Q7 (primitive par substitution $u = f(t)$), Q12–Q15 (stabilité, contraction, taux de convergence d'une suite de Newton), Q16 (convergence quadratique avec constante explicite), Q17 (itération numérique exacte en fractions), Q18–Q21 (produit scalaire discret, Lagrange), Q23–Q25 (moindres carrés = projection, équations normales).

**Limites de la source** : le sujet ne comporte aucune figure ; le graphe demandé en Q6 est donc décrit en texte (allure, tangente, concavité, position relative à $y = x^{1/3}$) sans inventer de tracé. En partie II, le sujet fixe $x \in [0,+\infty[$.
