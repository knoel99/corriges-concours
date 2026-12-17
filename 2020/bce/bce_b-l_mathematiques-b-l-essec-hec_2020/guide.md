# BCE B/L — Mathématiques B/L (ESSEC-HEC) 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6254d69c908f8ea190636453a48e2daea5f48507#diff-9fcd1b0a6952a3680bb4f85e139fbed47993634c35e65ec4921d4f8ecc71a137) |

## Présentation du sujet

Épreuve de **Mathématiques B/L** (conception HEC Paris – ESSEC, programme ENS B/L) de la banque **BCE**, session **2020** : code sujet 284, sujet daté du jeudi 30 avril 2020, de 8 h à 12 h (4 heures), calculatrice et documents interdits, règle graduée autorisée. L'énoncé (8 pages) comporte deux exercices et un problème, soit **18 questions numérotées**. La numérotation repart de 1 dans chaque exercice et dans le problème ; les sous-questions (a), (b)… sont traitées dans la solution de leur question.

- **Exercice 1** (Q1 à Q5) — probabilités à densité. Une densité $f$ portée par $[0,1]$, l'espérance, la variance et la fonction de répartition d'une variable $X$ de densité $f$, puis la densité de la somme $Z = X + Y$ de deux variables indépendantes de densité $f$. Outils : primitives en logarithme, formule de Koenig-Huygens, fonction de répartition, espérance et variance d'une somme de variables indépendantes.
- **Exercice 2** (Q1 à Q4) — suites et séries. Nature de la suite des produits $p_n = u_1 u_2 \cdots u_n$ sur des exemples, puis lien entre ces produits et la série de terme général $T_n = \frac{a_n}{p_n}$ lorsque $u_n = 1 + a_n$. Outils : produits et sommes télescopiques, récurrence, encadrement, suites monotones.
- **Problème** (Q1 à Q9) — algèbre linéaire, dénombrement et probabilités. La partie I exprime la trace de $A^n$ à l'aide des valeurs propres quand $A$ est diagonalisable. La partie II compte les colorations correctes d'une figure formée de $n$ copies d'un segment, grâce à une matrice de compatibilité. Outils : valeurs propres et sous-espaces propres, diagonalisation, produit matriciel, loi uniforme, loi binomiale.

**Difficulté et gestion du temps.** Le sujet est long mais très guidé : presque tous les résultats sont donnés par l'énoncé, ce qui permet de contrôler ses calculs et de poursuivre après une question non résolue. Compter environ 50 minutes par exercice et 2 h 15 pour le problème. Questions abordables à ne pas manquer : exercice 1, Q1, Q2(a), Q3(a) et Q5(a) ; exercice 2, Q1 et Q2 ; problème, Q1 à Q4, Q6, Q7 et Q8. Les questions les plus délicates sont Q5(b) de l'exercice 1, Q4(c) de l'exercice 2, Q9(b) et Q9(d) du problème. L'énoncé demande d'encadrer les résultats.

## Exercice 1

La densité $f$ est nulle hors de $[0,1]$ : toutes les intégrales de l'exercice se ramènent à des intégrales de fonctions continues sur un segment, sans aucune étude de convergence délicate. La fin de l'exercice (Q4 et Q5) calcule la densité d'une somme de deux variables indépendantes ; tout repose sur la recherche des valeurs de $t$ pour lesquelles $f(t)f(x-t)$ n'est pas nul.

### Q1
> [!INDICATION]
> Trois points sont à vérifier : la positivité, la continuité sauf en un nombre fini de points, et la valeur de l'intégrale sur $\mathbb{R}$.

> [!INDICATION]
> L'intégrale se réduit à une intégrale sur $[0,1]$ ; reconnaître la dérivée de $t \mapsto \ln(1+t)$.

#### Solution
La fonction $f$ est positive sur $\mathbb{R}$ : elle est nulle hors de $[0,1]$ et, sur $[0,1]$, on a $\ln 2 > 0$ et $1 + t > 0$. Elle est continue sur $\mathbb{R}$ sauf en $0$ et en $1$ : sur $[0,1]$, c'est l'inverse d'une fonction continue qui ne s'annule pas, et elle est nulle ailleurs. Enfin, comme $f$ est nulle hors de $[0,1]$ :

$$\int_{-\infty}^{+\infty} f(t)\,dt = \frac{1}{\ln 2}\int_0^1 \frac{dt}{1+t} = \frac{1}{\ln 2}\Bigl[\ln(1+t)\Bigr]_0^1 = \frac{\ln 2}{\ln 2} = 1$$

**Donc $f$ est une densité de probabilité.**

### Q2
> [!INDICATION]
> (a) Hors de $[0,1]$ la densité est nulle : l'intégrale qui définit l'espérance est celle d'une fonction continue sur un segment. Pour la calculer, faire apparaître $1 + t$ au numérateur.

> [!INDICATION]
> (b) Calculer d'abord $\mathbb{E}(X^2)$ : l'identité de l'énoncé, divisée par $1 + z$, ramène à une intégrale immédiate et à celle de (a). Conclure avec la formule de Koenig-Huygens.

#### Solution
**(a)** La fonction $t \mapsto t f(t)$ est nulle hors de $[0,1]$ et continue sur le segment $[0,1]$ : l'intégrale $\int_{-\infty}^{+\infty} t f(t)\,dt$ converge absolument, donc $X$ admet une espérance. En écrivant $\frac{t}{1+t} = 1 - \frac{1}{1+t}$ :

$$\mathbb{E}(X) = \frac{1}{\ln 2}\int_0^1 \frac{t}{1+t}\,dt = \frac{1}{\ln 2}\Bigl[t - \ln(1+t)\Bigr]_0^1$$

$$\boxed{\mathbb{E}(X) = \frac{1 - \ln 2}{\ln 2}}$$

**(b)** De même, $t \mapsto t^2 f(t)$ est nulle hors de $[0,1]$ et continue sur $[0,1]$ : $X$ admet un moment d'ordre 2, donc une variance. L'identité $t^2 = t(1+t) - t$ donne $\frac{t^2}{1+t} = t - \frac{t}{1+t}$, d'où, avec le calcul de (a) :

$$\mathbb{E}(X^2) = \frac{1}{\ln 2}\int_0^1 t\,dt - \frac{1}{\ln 2}\int_0^1 \frac{t}{1+t}\,dt = \frac{1}{2\ln 2} - \frac{1 - \ln 2}{\ln 2} = \frac{2\ln 2 - 1}{2\ln 2}$$

Par la formule de Koenig-Huygens, $\mathbb{V}(X) = \mathbb{E}(X^2) - \bigl(\mathbb{E}(X)\bigr)^2$ :

$$\mathbb{V}(X) = \frac{2\ln 2 - 1}{2\ln 2} - \frac{(1-\ln 2)^2}{(\ln 2)^2} = \frac{(2\ln 2 - 1)\ln 2 - 2(1 - \ln 2)^2}{2(\ln 2)^2}$$

Le numérateur vaut $2(\ln 2)^2 - \ln 2 - 2 + 4\ln 2 - 2(\ln 2)^2 = 3\ln 2 - 2$. Donc :

$$\boxed{\mathbb{V}(X) = \frac{3\ln 2 - 2}{2(\ln 2)^2}}$$

> [!PIEGE]
> La variance n'est pas $\mathbb{E}(X^2)$ : il faut retrancher $\bigl(\mathbb{E}(X)\bigr)^2$. Contrôle rapide : une variance est positive, et l'on a bien $3\ln 2 - 2 > 0$ puisque $\ln 2 \approx 0{,}69 > \frac23$. Comme $X$ est à valeurs dans $[0,1]$, on doit aussi trouver $0 \leq \mathbb{E}(X) \leq 1$ : ici $\mathbb{E}(X) \approx 0{,}44$.

### Q3
> [!INDICATION]
> (a) Distinguer trois cas selon la position de $x$ par rapport à $0$ et à $1$.

> [!INDICATION]
> (b) $F$ ne peut prendre la valeur $\frac12$ que sur $[0,1]$. Résoudre l'équation sur cet intervalle, puis vérifier que la solution trouvée lui appartient.

> [!INDICATION]
> (c) Étudier le signe et le sens de variation de $F'$ sur $]0,1[$, puis calculer les pentes des demi-tangentes en $0$ et en $1$ : c'est là que sert la valeur approchée de $\ln 2$.

#### Solution
**(a)** Pour tout réel $x$, $F(x) = \int_{-\infty}^{x} f(t)\,dt$. Si $x < 0$, $f$ est nulle sur $]-\infty, x]$ et $F(x) = 0$. Si $0 \leq x \leq 1$ :

$$F(x) = \frac{1}{\ln 2}\int_0^x \frac{dt}{1+t} = \frac{\ln(1+x)}{\ln 2}$$

Si $x > 1$, $F(x) = \int_0^1 f(t)\,dt = 1$. En résumé :

$$\boxed{F(x) = \begin{cases} 0 & \text{si } x < 0 \\ \dfrac{\ln(1+x)}{\ln 2} & \text{si } 0 \leq x \leq 1 \\ 1 & \text{si } x > 1 \end{cases}}$$

**(b)** Si $x < 0$, $F(x) = 0 \neq \frac12$ ; si $x > 1$, $F(x) = 1 \neq \frac12$. Si $0 \leq x \leq 1$ :

$$F(x) = \frac12 \iff \ln(1+x) = \frac{\ln 2}{2} = \ln\sqrt{2} \iff 1 + x = \sqrt{2} \iff x = \sqrt{2} - 1$$

Comme $1 < \sqrt{2} < 2$, le réel $\sqrt{2} - 1$ appartient bien à $[0,1]$. **L'équation a donc une unique solution :**

$$\boxed{x_0 = \sqrt{2} - 1 \approx 0{,}41}$$

**(c)** Sur $]0,1[$, $F'(x) = \frac{1}{(\ln 2)(1+x)}$ est strictement positive et décroissante : $F$ y est strictement croissante et concave. La courbe est donc formée de trois morceaux :

- la demi-droite d'équation $y = 0$ pour $x \leq 0$ ;
- pour $0 \leq x \leq 1$, un arc croissant et concave qui joint le point $(0, 0)$ au point $(1, 1)$, situé au-dessus du segment d'équation $y = x$ joignant ces deux points, et qui passe par le point $\left(\sqrt{2} - 1, \frac12\right)$ trouvé en (b) ;
- la demi-droite d'équation $y = 1$ pour $x \geq 1$.

$F$ est continue sur $\mathbb{R}$ : les morceaux se raccordent en $(0,0)$ et en $(1,1)$. Avec $\ln 2 \approx 0{,}7$, la demi-tangente à droite en $0$ a pour pente $\frac{1}{\ln 2} \approx 1{,}4$ et la demi-tangente à gauche en $1$ a pour pente $\frac{1}{2\ln 2} \approx 0{,}7$ ; de l'autre côté, les demi-tangentes sont horizontales. La courbe a donc un point anguleux en $(0,0)$ et un autre en $(1,1)$.

> [!METHODE]
> Le réel $x_0$ est la médiane de $X$ : $\mathbb{P}(X \leq x_0) = \frac12$. Pour tracer une fonction de répartition, on place d'abord les paliers $0$ et $1$, puis les demi-tangentes aux points de raccord, enfin un ou deux points connus (ici la médiane).

### Q4
> [!INDICATION]
> (a) Pour quels réels $u$ a-t-on $f(u) \neq 0$ ? Appliquer cette condition à $u = t$ et à $u = x - t$, puis regrouper les quatre inégalités obtenues.

> [!INDICATION]
> (b) L'unicité du couple est admise : il suffit de vérifier que le couple proposé convient. Réduire au même dénominateur la somme $\frac{1}{1+t} + \frac{1}{1+x-t}$.

#### Solution
**(a)** D'après la définition de $f$, on a $f(u) \neq 0$ si et seulement si $u \in [0,1]$. Un produit est non nul si et seulement si ses deux facteurs le sont, donc :

$$f(t)f(x-t) \neq 0 \iff \bigl(0 \leq t \leq 1 \ \text{et}\ 0 \leq x - t \leq 1\bigr) \iff \bigl(0 \leq t \leq 1 \ \text{et}\ x - 1 \leq t \leq x\bigr)$$

Dire que $t$ est supérieur à $0$ et à $x-1$, c'est dire que $t \geq \max(0, x-1)$ ; dire que $t$ est inférieur à $1$ et à $x$, c'est dire que $t \leq \min(1, x)$. D'où :

$$\boxed{f(t)f(x-t) \neq 0 \iff \max(0, x-1) \leq t \leq \min(1, x)}$$

**(b)** Pour tout $t$ de l'intervalle $[\max(0,x-1), \min(1,x)]$, les réels $1+t$ et $1+x-t$ sont strictement positifs (car $t \geq 0$ et $x - t \geq 0$) et, en réduisant au même dénominateur :

$$\frac{1}{1+t} + \frac{1}{1+x-t} = \frac{(1+x-t) + (1+t)}{(1+t)(1+x-t)} = \frac{x+2}{(1+t)(1+x-t)}$$

Comme $x + 2 > 0$, on peut diviser par $x+2$ :

$$\frac{1}{(1+t)(1+x-t)} = \frac{1}{x+2}\times\frac{1}{1+t} + \frac{1}{x+2}\times\frac{1}{1+x-t}$$

Le couple $\left(\frac{1}{x+2}, \frac{1}{x+2}\right)$ convient donc. Le couple $(A,B)$ étant unique (admis par l'énoncé) :

$$\boxed{A = B = \frac{1}{x+2}}$$

> [!PIEGE]
> Identifier les coefficients d'un polynôme en $t$ suppose que l'égalité soit vraie pour une infinité de valeurs de $t$. Or, pour $x = 0$ ou $x = 2$, l'intervalle $[\max(0,x-1), \min(1,x)]$ est réduit à un point. Vérifier que le couple proposé convient, puis invoquer l'unicité admise, règle la question pour tout $x$ de $[0,2]$.

### Q5
> [!INDICATION]
> (a) L'espérance est linéaire. Pour la variance d'une somme, quelle hypothèse de l'énoncé est indispensable ?

> [!INDICATION]
> (b) Pour $x$ hors de $[0,2]$, montrer que la fonction intégrée est nulle. Pour $x$ dans $[0,2]$, la question 4(a) donne les bornes utiles et la question 4(b) une décomposition dont chaque terme a une primitive logarithmique.

> [!INDICATION]
> (b) Distinguer $x \leq 1$ et $x > 1$ pour expliciter $\max(0,x-1)$ et $\min(1,x)$.

#### Solution
**(a)** $X$ et $Y$ ont la même loi, donc la même espérance et la même variance. Par linéarité de l'espérance :

$$\boxed{\mathbb{E}(Z) = 2\,\mathbb{E}(X) = \frac{2(1-\ln 2)}{\ln 2}}$$

$X$ et $Y$ étant indépendantes, la variance de leur somme est la somme de leurs variances :

$$\boxed{\mathbb{V}(Z) = 2\,\mathbb{V}(X) = \frac{3\ln 2 - 2}{(\ln 2)^2}}$$

**(b)** *Cas $x \notin [0,2]$.* Si $f(t)f(x-t) \neq 0$, alors $t \in [0,1]$ et $x - t \in [0,1]$, donc $x = t + (x-t) \in [0,2]$. Par contraposée, si $x \notin [0,2]$, la fonction $t \mapsto f(t)f(x-t)$ est nulle sur $\mathbb{R}$ et $h(x) = 0$.

*Cas $x \in [0,2]$.* Notons $\alpha = \max(0,x-1)$ et $\beta = \min(1,x)$ ; on a $\alpha \leq \beta$. D'après 4(a), $f(t)f(x-t)$ est nul hors de $[\alpha,\beta]$ et vaut $\frac{1}{(\ln 2)^2}\,\varphi_x(t)$ sur $[\alpha, \beta]$. Avec 4(b) :

$$h(x) = \frac{1}{(\ln 2)^2}\int_{\alpha}^{\beta} \frac{dt}{(1+t)(1+x-t)} = \frac{1}{(\ln 2)^2 (x+2)}\int_{\alpha}^{\beta}\left(\frac{1}{1+t} + \frac{1}{1+x-t}\right)dt$$

Une primitive de $t \mapsto \frac{1}{1+x-t}$ est $t \mapsto -\ln(1+x-t)$, donc :

$$h(x) = \frac{1}{(\ln 2)^2 (x+2)}\Bigl[\ln(1+t) - \ln(1+x-t)\Bigr]_{\alpha}^{\beta}$$

- Si $0 \leq x \leq 1$ : $\alpha = 0$ et $\beta = x$. Le crochet vaut $\bigl(\ln(1+x) - \ln 1\bigr) - \bigl(\ln 1 - \ln(1+x)\bigr) = 2\ln(1+x)$.
- Si $1 < x \leq 2$ : $\alpha = x - 1$ et $\beta = 1$. Le crochet vaut $(\ln 2 - \ln x) - (\ln x - \ln 2) = 2(\ln 2 - \ln x)$.

On obtient bien :

$$\boxed{h(x) = \begin{cases} \dfrac{2\ln(1+x)}{(\ln 2)^2 (x+2)} & \text{si } 0 \leq x \leq 1 \\ \dfrac{2(\ln 2 - \ln x)}{(\ln 2)^2 (x+2)} & \text{si } 1 < x \leq 2 \\ 0 & \text{sinon} \end{cases}}$$

> [!PIEGE]
> La variable d'intégration est $t$, et $x$ est fixé : la dérivée de $t \mapsto \ln(1+x-t)$ est $-\frac{1}{1+x-t}$. Oublier ce signe moins fait disparaître le facteur 2 et donne $h = 0$. Contrôle : les deux expressions de $h$ coïncident en $x = 1$ (valeur $\frac{2}{3\ln 2}$) et $h$ s'annule en $0$ et en $2$.

## Exercice 2

L'exercice étudie des « produits infinis ». Deux idées reviennent : écrire chaque facteur comme un quotient pour que le produit se simplifie de proche en proche, et, dans la question 4, transformer une somme en somme télescopique. Attention au vocabulaire propre à l'énoncé, rappelé dans le premier encadré.

### Q1
> [!INDICATION]
> Écrire chaque $u_k$ sous la forme d'un quotient : les facteurs du produit se simplifient de proche en proche.

> [!INDICATION]
> (c) Factoriser $(k+1)^2 - 1$ comme une différence de deux carrés.

#### Solution
Dans les trois cas, les $u_n$ sont tous non nuls.

**(a)** On a $u_k = \frac{k+1}{k}$, et le produit est télescopique :

$$p_n = \frac{2}{1}\times\frac{3}{2}\times\cdots\times\frac{n+1}{n}$$

$$\boxed{p_n = n + 1}$$

$p_n \to +\infty$ : la suite $(p_n)$ n'a pas de limite finie, **elle est divergente.**

**(b)** On a $u_k = \frac{k}{k+1}$, donc :

$$p_n = \frac{1}{2}\times\frac{2}{3}\times\cdots\times\frac{n}{n+1}$$

$$\boxed{p_n = \frac{1}{n+1}}$$

$p_n \to 0$ : **la suite $(p_n)$ est convergente.**

**(c)** On a $u_k = \frac{(k+1)^2 - 1}{(k+1)^2} = \frac{k(k+2)}{(k+1)^2} = \frac{k}{k+1}\times\frac{k+2}{k+1}$. Les deux produits obtenus sont télescopiques :

$$p_n = \prod_{k=1}^{n}\frac{k}{k+1}\times\prod_{k=1}^{n}\frac{k+2}{k+1} = \frac{1}{n+1}\times\frac{n+2}{2}$$

$$\boxed{p_n = \frac{n+2}{2(n+1)}}$$

$p_n \to \frac12 \neq 0$ : **la suite $(p_n)$ est bien convergente**, de limite $\frac12$.

> [!PIEGE]
> Le vocabulaire est celui de l'énoncé, pas celui du cours. Ici, « convergente » signifie « de limite nulle », « bien convergente » signifie « de limite finie non nulle », et « divergente » couvre tous les autres cas. La suite $\left(\frac{1}{n+1}\right)$ est donc « convergente » sans être « bien convergente ».

### Q2
> [!INDICATION]
> (a) Calculer le produit $u_{2k}\,u_{2k+1}$ pour $k \geq 1$, puis raisonner par récurrence sur $n$.

> [!INDICATION]
> (b) Écrire $p_{2n+1}$ à l'aide de $p_{2n}$.

#### Solution
**(a)** Pour tout entier $k \geq 1$ :

$$u_{2k} = 1 + \frac{1}{2k} = \frac{2k+1}{2k}$$

$$u_{2k+1} = 1 - \frac{1}{2k+1} = \frac{2k}{2k+1}$$

Donc $u_{2k}\,u_{2k+1} = 1$. Montrons par récurrence que $p_{2n} = u_{2n}$ pour tout $n \geq 1$. Pour $n = 1$ : $p_2 = u_1 u_2 = u_2$ car $u_1 = 1$. Si $p_{2n} = u_{2n}$ pour un entier $n \geq 1$, alors :

$$p_{2n+2} = p_{2n}\,u_{2n+1}\,u_{2n+2} = \bigl(u_{2n}\,u_{2n+1}\bigr)\,u_{2n+2} = u_{2n+2}$$

Comme $u_{2n} = 1 + \frac{1}{2n}$ :

$$\boxed{\forall n \geq 1,\quad p_{2n} = 1 + \frac{1}{2n}}$$

**(b)** D'après (a), $p_{2n} \to 1$. De plus, pour tout $n \geq 1$ :

$$p_{2n+1} = p_{2n}\,u_{2n+1} = \frac{2n+1}{2n}\times\frac{2n}{2n+1} = 1$$

La suite $(p_{2n+1})$ est constante égale à 1. **Les suites $(p_{2n})$ et $(p_{2n+1})$ convergent toutes les deux vers 1.**

### Q3
> [!INDICATION]
> (a) Raisonner par récurrence ; l'hérédité repose sur l'identité $(1-y)(1+y) = 1 - y^2$.

> [!INDICATION]
> (b) Comparer d'abord les exposants $2^n$ et $n$, puis utiliser $0 < a < 1$.

> [!INDICATION]
> (c) Encadrer $a^{2^{n+1}}$ grâce à (b), puis passer à la limite dans la relation (a).

#### Solution
**(a)** Par récurrence sur $n \geq 1$. Pour $n = 1$ : $(1-a^2)p_1 = (1-a^2)(1+a^2) = 1 - a^4 = 1 - a^{2^2}$. Supposons $(1-a^2)p_n = 1 - a^{2^{n+1}}$ pour un entier $n \geq 1$. Comme $p_{n+1} = p_n u_{n+1}$ :

$$(1-a^2)p_{n+1} = \bigl(1 - a^{2^{n+1}}\bigr)\bigl(1 + a^{2^{n+1}}\bigr) = 1 - \bigl(a^{2^{n+1}}\bigr)^2 = 1 - a^{2^{n+2}}$$

car $2 \times 2^{n+1} = 2^{n+2}$. D'où :

$$\boxed{\forall n \geq 1,\quad (1-a^2)\,p_n = 1 - a^{2^{n+1}}}$$

**(b)** Montrons d'abord par récurrence que $2^n \geq n$ pour tout $n \geq 1$ : $2^1 = 2 \geq 1$, et si $2^n \geq n$, alors $2^{n+1} = 2^n + 2^n \geq n + 1$ puisque $2^n \geq 1$. L'entier $2^n - n$ est donc positif et, comme $0 < a < 1$, on a $0 < a^{2^n - n} \leq 1$. En multipliant par $a^n > 0$ :

$$\boxed{a^{2^n} = a^n \times a^{2^n - n} \leq a^n}$$

**(c)** D'après (b) au rang $n+1$, $0 < a^{2^{n+1}} \leq a^{n+1}$. Comme $0 < a < 1$, $a^{n+1} \to 0$, donc $a^{2^{n+1}} \to 0$ par encadrement. Comme $1 - a^2 \neq 0$, la relation (a) donne $p_n = \frac{1 - a^{2^{n+1}}}{1 - a^2}$, d'où :

$$\boxed{p = \lim_{n \to +\infty} p_n = \frac{1}{1-a^2}}$$

> [!PIEGE]
> L'énoncé le souligne : $a^{2^n}$ désigne $a^{(2^n)}$, pas $(a^2)^n = a^{2n}$. Élever $a^{2^{n+1}}$ au carré multiplie l'exposant par 2 : on obtient $a^{2^{n+2}}$, et non $a^{2^{2n+2}}$.

### Q4
> [!INDICATION]
> (a) Exprimer $a_n$ à l'aide du quotient $\frac{p_n}{p_{n-1}}$.

> [!INDICATION]
> (b) La somme partielle est télescopique à partir du rang 2 ; le terme $T_1$, que (a) ne couvre pas, se traite à part.

> [!INDICATION]
> (c) Quel est le sens de variation de $(p_n)$ ? Que peut faire une suite monotone qui n'est pas « bien convergente » ?

#### Solution
Pour tout $n$, $u_n = 1 + a_n \geq 1$ : les $u_n$ sont non nuls et $p_n \geq 1$, donc $T_n$ est bien défini.

**(a)** Soit $n \geq 2$. On a $p_n = p_{n-1}u_n = p_{n-1}(1 + a_n)$, donc $a_n = \frac{p_n - p_{n-1}}{p_{n-1}}$ et :

$$T_n = \frac{p_n - p_{n-1}}{p_{n-1}\,p_n}$$

$$\boxed{T_n = \frac{1}{p_{n-1}} - \frac{1}{p_n}}$$

**(b)** Soit $N \geq 2$. D'après (a), la somme est télescopique :

$$\sum_{n=1}^{N} T_n = T_1 + \sum_{n=2}^{N}\left(\frac{1}{p_{n-1}} - \frac{1}{p_n}\right) = T_1 + \frac{1}{p_1} - \frac{1}{p_N}$$

Or $p_1 = u_1 = 1 + a_1$, donc $T_1 + \frac{1}{p_1} = \frac{a_1 + 1}{1 + a_1} = 1$. Ainsi :

$$\sum_{n=1}^{N} T_n = 1 - \frac{1}{p_N}$$

Si $(p_n)$ converge vers $p > 0$, alors $\frac{1}{p_N} \to \frac{1}{p}$ : la série de terme général $T_n$ converge et

$$\boxed{\sum_{n=1}^{+\infty} T_n = 1 - \frac{1}{p}}$$

**(c)** La suite $(p_n)$ est croissante : $p_{n+1} = p_n u_{n+1} \geq p_n$ car $p_n > 0$ et $u_{n+1} \geq 1$. Une suite croissante converge si elle est majorée et tend vers $+\infty$ sinon. Si $(p_n)$ convergeait, sa limite serait supérieure ou égale à $p_1 \geq 1$, donc non nulle, et $(p_n)$ serait bien convergente, ce qui est exclu. Donc $p_N \to +\infty$, $\frac{1}{p_N} \to 0$ et, d'après l'égalité établie en (b), la série converge avec :

$$\boxed{\sum_{n=1}^{+\infty} T_n = 1}$$

> [!METHODE]
> Une série dont le terme général s'écrit $v_{n-1} - v_n$ se somme par télescopage : la somme partielle vaut $v_0 - v_N$ (ou $v_1 - v_N$ selon le premier rang), et la série converge si et seulement si la suite $(v_n)$ converge. On établit l'égalité sur les sommes partielles avant toute hypothèse de convergence : elle sert ici deux fois, en (b) et en (c).

## Problème — Partie I.A : étude d'un exemple

La partie I établit, sur un exemple puis en général, que la trace de $A^n$ est la somme des puissances $n$-ièmes des valeurs propres de $A$ lorsque $A$ est diagonalisable. La matrice de l'exemple resservira à la question 9(c).

### Q1
> [!INDICATION]
> Un réel $\lambda$ est valeur propre de $A$ si et seulement si le système $AX = \lambda X$ a une solution non nulle. Il faut montrer que $-1$ et $2$ conviennent, et qu'aucun autre réel ne convient.

> [!INDICATION]
> Introduire la somme $s = x + y + z$ : chaque équation du système s'écrit simplement avec $s$.

#### Solution
Soit $\lambda$ un réel et $X$ le vecteur colonne de coordonnées $(x, y, z)$. Posons $s = x + y + z$. En ajoutant $x$, $y$, $z$ aux deux membres des équations respectives, l'égalité $AX = \lambda X$ s'écrit :

$$\begin{cases} y + z = \lambda x \\ x + z = \lambda y \\ x + y = \lambda z \end{cases} \iff \begin{cases} s = (\lambda+1)x \\ s = (\lambda+1)y \\ s = (\lambda+1)z \end{cases}$$

En ajoutant les trois équations du second système, on obtient $3s = (\lambda+1)s$, soit $(\lambda - 2)s = 0$.

- Si $\lambda \neq 2$ et $\lambda \neq -1$ : alors $s = 0$, puis $(\lambda+1)x = 0$ donne $x = 0$, et de même $y = z = 0$. La seule solution est $X = 0$ : $\lambda$ n'est pas valeur propre.
- Si $\lambda = -1$ : le système équivaut à $s = 0$, c'est-à-dire $x + y + z = 0$. Il a des solutions non nulles, par exemple $(1,-1,0)$ : $-1$ est valeur propre.
- Si $\lambda = 2$ : le système s'écrit $s = 3x = 3y = 3z$ ; il équivaut à $x = y = z$ (si $x = y = z$, on a bien $s = 3x$). Il a des solutions non nulles, par exemple $(1,1,1)$ : $2$ est valeur propre.

**Les valeurs propres de $A$ sont donc exactement $-1$ et $2$.**

> [!METHODE]
> « Vérifier que les valeurs propres sont $-1$ et $2$ » demande deux choses : ces deux réels sont valeurs propres, et il n'y en a pas d'autre. Résoudre $AX = \lambda X$ avec $\lambda$ en paramètre répond aux deux, et donne en prime les sous-espaces propres de la question 2.

### Q2
> [!INDICATION]
> (a) Les deux sous-espaces propres ont été décrits à la question 1. Pour celui de $-1$, trouver d'abord sa dimension : deux vecteurs non colinéaires d'un plan en forment une base.

> [!INDICATION]
> (b) Comparer la somme des dimensions des sous-espaces propres à l'ordre de la matrice.

#### Solution
**(a)** D'après la question 1, le sous-espace propre associé à $2$ est l'ensemble des vecteurs tels que $x = y = z$ :

$$E_2 = \left\{ \begin{pmatrix} x \\ x \\ x \end{pmatrix},\ x \in \mathbb{R} \right\} = \operatorname{Vect}\begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}$$

Le vecteur de coordonnées $(1,1,1)$ est non nul et engendre $E_2$ : **il en constitue une base.**

Le sous-espace propre associé à $-1$ est l'ensemble des vecteurs tels que $x + y + z = 0$, c'est-à-dire $z = -x-y$ :

$$E_{-1} = \left\{ \begin{pmatrix} x \\ y \\ -x-y \end{pmatrix},\ (x,y) \in \mathbb{R}^2 \right\} = \operatorname{Vect}\left(\begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix}, \begin{pmatrix} 0 \\ 1 \\ -1 \end{pmatrix}\right)$$

Ces deux générateurs ne sont pas colinéaires : $E_{-1}$ est de dimension 2. Les vecteurs de coordonnées $(1,-1,0)$ et $(1,0,-1)$ appartiennent à $E_{-1}$ (la somme de leurs coordonnées est nulle) et ne sont pas colinéaires : ils forment une famille libre de deux vecteurs dans un espace de dimension 2, **donc une base de $E_{-1}$.**

**(b)** On a $\dim E_{-1} + \dim E_2 = 2 + 1 = 3$, qui est l'ordre de la matrice $A$. **Donc $A$ est diagonalisable.**

### Q3
> [!INDICATION]
> (a) Mettre $P$ en facteur dans la relation admise pour l'écrire sous la forme $P \times M = 3I$.

> [!INDICATION]
> (b) Vérifier d'abord $AP = PD$ en raisonnant colonne par colonne, puis conclure par récurrence.

> [!INDICATION]
> (c) Calculer $PD^n$ (chaque colonne de $P$ est multipliée par un coefficient diagonal), puis multiplier à droite par $P^{-1}$. Pour (d), additionner les coefficients diagonaux.

#### Solution
**(a)** La relation admise s'écrit $P(P^2 - 2P + 3I) = 3I$, et aussi $(P^2 - 2P + 3I)P = 3I$. Donc $P$ est inversible et :

$$P^{-1} = \frac13\bigl(P^2 - 2P + 3I\bigr)$$

Le calcul donne :

$$P^2 = \begin{pmatrix} 0 & 0 & 3 \\ -1 & -2 & 0 \\ 1 & -1 & 0 \end{pmatrix}$$

$$P^2 - 2P + 3I = \begin{pmatrix} 1 & -2 & 1 \\ 1 & 1 & -2 \\ 1 & 1 & 1 \end{pmatrix}$$

$$\boxed{P^{-1} = \frac13\begin{pmatrix} 1 & -2 & 1 \\ 1 & 1 & -2 \\ 1 & 1 & 1 \end{pmatrix}}$$

**(b)** Notons $C_1$, $C_2$, $C_3$ les colonnes de $P$. D'après la question 2, $AC_1 = -C_1$, $AC_2 = -C_2$ et $AC_3 = 2C_3$. Les colonnes de $AP$ sont $AC_1$, $AC_2$, $AC_3$ et celles de $PD$ sont $-C_1$, $-C_2$, $2C_3$ : donc $AP = PD$, puis $A = PDP^{-1}$ puisque $P$ est inversible.

Montrons par récurrence que $A^n = PD^nP^{-1}$ pour tout $n \geq 1$. C'est vrai pour $n = 1$. Si $A^n = PD^nP^{-1}$ pour un entier $n \geq 1$, alors :

$$A^{n+1} = A^n A = PD^n P^{-1} P D P^{-1} = P D^{n+1} P^{-1}$$

**Donc $A^n = PD^nP^{-1}$ pour tout $n \geq 1$.**

**(c)** $D$ étant diagonale, $D^n = \operatorname{diag}\bigl((-1)^n, (-1)^n, 2^n\bigr)$. On calcule d'abord :

$$PD^n = \begin{pmatrix} (-1)^n & (-1)^n & 2^n \\ -(-1)^n & 0 & 2^n \\ 0 & -(-1)^n & 2^n \end{pmatrix}$$

puis, en multipliant à droite par $P^{-1}$ :

$$\boxed{A^n = \frac13\begin{pmatrix} 2^n + 2(-1)^n & 2^n - (-1)^n & 2^n - (-1)^n \\ 2^n - (-1)^n & 2^n + 2(-1)^n & 2^n - (-1)^n \\ 2^n - (-1)^n & 2^n - (-1)^n & 2^n + 2(-1)^n \end{pmatrix}}$$

Pour $n = 1$, on retrouve bien $A$.

**(d)** La somme des coefficients diagonaux de $A^n$ vaut $3 \times \frac{2^n + 2(-1)^n}{3}$, et celle de $D^n$ vaut $(-1)^n + (-1)^n + 2^n$. Donc :

$$\boxed{\operatorname{tr}(A^n) = \operatorname{tr}(D^n) = 2(-1)^n + 2^n}$$

> [!METHODE]
> Un inverse se contrôle en une minute : on vérifie que le produit de $P$ par la matrice trouvée donne $I$. De même, une formule donnant $A^n$ se teste pour $n = 1$ (on doit retrouver $A$), voire pour $n = 2$. Ces contrôles évitent de propager une erreur de signe jusqu'à la question 9.

## Problème — Partie I.B : cas général

On reprend le raisonnement de l'exemple pour une matrice diagonalisable quelconque. La seule nouveauté est la propriété de la trace démontrée à la question 4.

### Q4
> [!INDICATION]
> Écrire le coefficient diagonal d'indice $i$ du produit $UV$ avec la formule du produit matriciel, puis sommer sur $i$.

> [!INDICATION]
> On obtient une somme double finie : l'ordre des deux sommations peut être échangé.

#### Solution
Notons $u_{i,j}$ et $v_{i,j}$ les coefficients de $U$ et de $V$. Le coefficient diagonal d'indice $i$ de $UV$ est $\sum_{j=1}^{p} u_{i,j}v_{j,i}$ ; celui d'indice $j$ de $VU$ est $\sum_{i=1}^{p} v_{j,i}u_{i,j}$. Donc :

$$\operatorname{tr}(UV) = \sum_{i=1}^{p}\sum_{j=1}^{p} u_{i,j}\,v_{j,i}$$

$$\operatorname{tr}(VU) = \sum_{j=1}^{p}\sum_{i=1}^{p} v_{j,i}\,u_{i,j}$$

Ce sont deux écritures de la même somme finie : on a seulement échangé l'ordre des deux sommations. **Donc $\operatorname{tr}(UV) = \operatorname{tr}(VU)$.**

> [!PIEGE]
> Cette égalité ne dit pas que $UV = VU$ (c'est faux en général), ni que $\operatorname{tr}(UV) = \operatorname{tr}(U)\operatorname{tr}(V)$ (faux aussi : prendre $U = V = I$).

### Q5
> [!INDICATION]
> Établir $A^n = PD^nP^{-1}$ comme dans l'exemple, puis appliquer la question 4 à deux matrices bien choisies pour faire disparaître $P$ et $P^{-1}$.

#### Solution
Comme $A = PDP^{-1}$, la récurrence de la question 3(b) s'applique sans changement : $A^n = PD^nP^{-1}$ pour tout $n \geq 1$. D'après la question 4, appliquée à $U = PD^n$ et $V = P^{-1}$ :

$$\operatorname{tr}(A^n) = \operatorname{tr}\bigl((PD^n)P^{-1}\bigr) = \operatorname{tr}\bigl(P^{-1}(PD^n)\bigr) = \operatorname{tr}(D^n)$$

Enfin, le produit de deux matrices diagonales s'obtient en multipliant les coefficients diagonaux de même rang, donc $D^n = \operatorname{diag}(\lambda_1^n, \dots, \lambda_p^n)$ par une récurrence immédiate. D'où :

$$\boxed{\operatorname{tr}(A^n) = \operatorname{tr}(D^n) = \sum_{i=1}^{p}\lambda_i^n}$$

## Problème — Partie II.A : probabilités

La figure $\mathcal{F}_n$ est faite de $n$ copies $F_1, \dots, F_n$ d'un segment à deux sommets. Colorer une copie, c'est choisir un couple de couleurs distinctes dans la liste $C$ ; la figure entière est correctement colorée quand deux copies voisines (y compris $F_n$ et $F_1$) sont compatibles. Les questions 6 et 7 sont deux questions de cours : il suffit de reconnaître les lois.

### Q6
> [!INDICATION]
> Quelles valeurs prend $X$, et avec quelles probabilités ? La loi obtenue est une loi usuelle du cours.

#### Solution
La copie $F_1$ est colorée par un élément de $C = \{c_1, \dots, c_p\}$ choisi avec équiprobabilité : $X$ prend ses valeurs dans $\{1, \dots, p\}$ et $\mathbb{P}(X = i) = \frac1p$ pour tout $i$. **$X$ suit la loi uniforme sur $\{1, \dots, p\}$.** Son espérance est $\frac1p\sum_{i=1}^{p} i$, soit :

$$\boxed{\mathbb{E}(X) = \frac{p+1}{2}}$$

De plus, $\mathbb{E}(X^2) = \frac1p\sum_{i=1}^{p} i^2 = \frac{(p+1)(2p+1)}{6}$, donc $\mathbb{V}(X) = \frac{(p+1)(2p+1)}{6} - \frac{(p+1)^2}{4} = \frac{(p+1)(p-1)}{12}$ :

$$\boxed{\mathbb{V}(X) = \frac{p^2 - 1}{12}}$$

### Q7
> [!INDICATION]
> $Y$ compte un nombre de succès : préciser l'épreuve répétée, le nombre de répétitions, la probabilité de succès, et ne pas oublier l'indépendance.

#### Solution
Pour chaque $i \in \{1,\dots,n\}$, l'événement « $F_i$ est colorée par $c_1$ » a pour probabilité $\frac1p$ (équiprobabilité sur les $p$ éléments de $C$), et ces $n$ événements sont indépendants. $Y$ compte le nombre de succès dans une suite de $n$ épreuves de Bernoulli indépendantes de même paramètre $\frac1p$ : **$Y$ suit la loi binomiale $\mathcal{B}\left(n, \frac1p\right)$.** Donc :

$$\boxed{\mathbb{E}(Y) = \frac{n}{p}}$$

$$\boxed{\mathbb{V}(Y) = n \times \frac1p \times \left(1 - \frac1p\right) = \frac{n(p-1)}{p^2}}$$

## Problème — Partie II.B : matrice de compatibilité et nombre de colorations correctes

La matrice $A_C$ code les couples de colorations compatibles. La question 8 vérifie sur un petit exemple que le nombre de colorations correctes de $\mathcal{F}_n$ est la trace de $A_C^n$ ; la question 9 le démontre, puis l'applique avec le résultat de la partie I.

### Q8
> [!INDICATION]
> (a) Examiner les couples $(c_i, c_j)$ un par un. La diagonale et la symétrie de la relation de compatibilité réduisent le travail à trois couples.

> [!INDICATION]
> (b) Calculer $A_C^2$, puis $A_C^3$ : une relation simple apparaît, qui donne toutes les puissances suivantes.

> [!INDICATION]
> (c) Pour $n = 2$, il n'y a qu'une condition de compatibilité. Pour $n = 3$, les trois copies doivent être compatibles deux à deux : est-ce possible avec les éléments de $C$ ?

#### Solution
**(a)** Une coloration n'est jamais compatible avec elle-même (même première composante) : $a_{1,1} = a_{2,2} = a_{3,3} = 0$. La compatibilité est une relation symétrique, donc $a_{i,j} = a_{j,i}$. Il reste trois couples à examiner :

- $c_1 = (B,G)$ et $c_2 = (G,N)$ : $B \neq G$ et $G \neq N$, elles sont compatibles, donc $a_{1,2} = a_{2,1} = 1$ ;
- $c_1 = (B,G)$ et $c_3 = (B,N)$ : même première composante $B$, elles ne sont pas compatibles, donc $a_{1,3} = a_{3,1} = 0$ ;
- $c_2 = (G,N)$ et $c_3 = (B,N)$ : même seconde composante $N$, elles ne sont pas compatibles, donc $a_{2,3} = a_{3,2} = 0$.

$$\boxed{A_C = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}}$$

**(b)** Le produit matriciel donne :

$$\boxed{A_C^2 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{pmatrix}}$$

puis $A_C^3 = A_C^2 A_C = A_C$ : multiplier à gauche par $A_C^2$ conserve les deux premières lignes et annule la troisième, qui est déjà nulle dans $A_C$. Montrons par récurrence sur $k \geq 1$ que $A_C^{2k} = A_C^2$ et $A_C^{2k+1} = A_C$. C'est vrai pour $k = 1$. Si c'est vrai au rang $k$, alors $A_C^{2k+2} = A_C^{2k+1}A_C = A_C^2$ et $A_C^{2k+3} = A_C^{2k+2}A_C = A_C^3 = A_C$. Donc, pour $n \geq 2$ :

$$\boxed{A_C^n = A_C^2 \ \text{ si } n \text{ est pair}, \qquad A_C^n = A_C \ \text{ si } n \text{ est impair}}$$

**(c)** La figure $\mathcal{F}_2 = (F_1, F_2)$ est correctement colorée si et seulement si $F_1$ et $F_2$ sont compatibles (la condition « $F_2$ et $F_1$ compatibles » est la même). D'après (a), les seules colorations compatibles de $C$ sont $c_1$ et $c_2$. Il y a donc exactement deux figures $\mathcal{F}_2$ correctement colorées : $F_1 = (B,G)$ et $F_2 = (G,N)$, ou bien $F_1 = (G,N)$ et $F_2 = (B,G)$. Dans le schéma ci-dessous, chaque ligne est une copie (premier sommet à gauche, second à droite) et les traits verticaux sont les liaisons entre les deux copies :

```text
Figure 1              Figure 2
F1 :  B ---- G        F1 :  G ---- N
      |      |              |      |
F2 :  G ---- N        F2 :  B ---- G
```

$$\boxed{u_2(C) = 2}$$

Pour $\mathcal{F}_3 = (F_1,F_2,F_3)$, il faut que $F_1$ et $F_2$, $F_2$ et $F_3$, $F_3$ et $F_1$ soient compatibles : les trois colorations doivent être compatibles deux à deux. Or $c_3$ n'est compatible avec aucun élément de $C$, donc seules $c_1$ et $c_2$ peuvent servir ; parmi trois copies colorées par $c_1$ ou $c_2$, deux au moins portent la même coloration, et une coloration n'est pas compatible avec elle-même. Il n'y a donc aucune coloration correcte :

$$\boxed{u_3(C) = 0}$$

**(d)** D'après (b), $\operatorname{tr}(A_C^2) = 1 + 1 + 0 = 2$ et $\operatorname{tr}(A_C^3) = \operatorname{tr}(A_C) = 0$. **On a bien $u_2(C) = \operatorname{tr}(A_C^2)$ et $u_3(C) = \operatorname{tr}(A_C^3)$.**

> [!PIEGE]
> Les copies sont distinguées : colorer $F_1$ par $(B,G)$ et $F_2$ par $(G,N)$ n'est pas la même coloration que l'inverse. On compte donc des couples ordonnés, et $u_2(C)$ vaut 2 et non 1.

### Q9
> [!INDICATION]
> (a) Traduire « $F_j$ et $F_{j+1}$ sont compatibles » par la valeur d'un coefficient de $A$. Que vaut un produit de nombres tous égaux à 0 ou à 1 ?

> [!INDICATION]
> (b) D'après (a), $u_n(C)$ est une somme, sur tous les $n$-uplets d'indices, de produits valant 0 ou 1. Comparer avec l'expression d'un coefficient diagonal de $A^n$ obtenue en itérant la formule du produit matriciel.

> [!INDICATION]
> (c) et (d) Écrire la matrice $A_C$. En (c), on reconnaît une matrice déjà étudiée. En (d), chercher les valeurs propres de $A_C$ (deux lignes égales renseignent sur le noyau ; essayer des vecteurs à coordonnées $1$ ou $-1$) pour appliquer la question 5. La probabilité est un quotient « cas favorables sur cas possibles ».

#### Solution
**(a)** La coloration obtenue est correcte si et seulement si $F_j$ et $F_{j+1}$ sont compatibles pour tout $j \in \{1,\dots,n-1\}$ et $F_n$ et $F_1$ sont compatibles, c'est-à-dire, par définition de la matrice $A$ :

$$a_{i_1,i_2} = a_{i_2,i_3} = \cdots = a_{i_{n-1},i_n} = a_{i_n,i_1} = 1$$

Chaque coefficient de $A$ vaut 0 ou 1 : le produit de ces $n$ coefficients vaut 1 si tous valent 1, et 0 si l'un d'eux est nul. **La coloration est donc correcte si et seulement si :**

$$\boxed{a_{i_1,i_2}\times a_{i_2,i_3}\times\cdots\times a_{i_{n-1},i_n}\times a_{i_n,i_1} = 1}$$

**(b)** Les copies $F_1, \dots, F_n$ étant distinguées, colorer $\mathcal{F}_n$ avec des éléments de $C$ revient à choisir un $n$-uplet $(i_1,\dots,i_n)$ d'indices de $\{1,\dots,p\}$. D'après (a), le produit $a_{i_1,i_2}\,a_{i_2,i_3}\cdots a_{i_n,i_1}$ vaut 1 pour une coloration correcte et 0 sinon. Le nombre de colorations correctes est donc la somme de ces produits sur tous les $n$-uplets :

$$u_n(C) = \sum_{(i_1,\dots,i_n)} a_{i_1,i_2}\,a_{i_2,i_3}\cdots a_{i_{n-1},i_n}\,a_{i_n,i_1}$$

Par ailleurs, montrons par récurrence sur $n \geq 2$ que le coefficient d'indice $(i,j)$ de $A^n$ est :

$$\bigl(A^n\bigr)_{i,j} = \sum_{(i_2,\dots,i_n)} a_{i,i_2}\,a_{i_2,i_3}\cdots a_{i_{n-1},i_n}\,a_{i_n,j}$$

Pour $n = 2$, c'est la formule du produit matriciel : $(A^2)_{i,j} = \sum_{i_2=1}^{p} a_{i,i_2}\,a_{i_2,j}$. Si la formule est vraie au rang $n$, alors, comme $A^{n+1} = A^nA$ :

$$\bigl(A^{n+1}\bigr)_{i,j} = \sum_{k=1}^{p}\bigl(A^n\bigr)_{i,k}\,a_{k,j} = \sum_{(i_2,\dots,i_n,k)} a_{i,i_2}\cdots a_{i_n,k}\,a_{k,j}$$

ce qui est la formule au rang $n+1$, avec $i_{n+1} = k$. En prenant $j = i = i_1$, puis en sommant sur $i_1$ :

$$\operatorname{tr}(A^n) = \sum_{i_1=1}^{p}\bigl(A^n\bigr)_{i_1,i_1} = \sum_{(i_1,\dots,i_n)} a_{i_1,i_2}\cdots a_{i_n,i_1}$$

$$\boxed{u_n(C) = \operatorname{tr}(A_C^n)}$$

**(c)** Ici $p = 3$, avec $c_1 = (B,G)$, $c_2 = (G,N)$ et $c_3 = (N,B)$. Deux colorations distinctes de $C$ sont toujours compatibles : pour $c_1$ et $c_2$, $B \neq G$ et $G \neq N$ ; pour $c_1$ et $c_3$, $B \neq N$ et $G \neq B$ ; pour $c_2$ et $c_3$, $G \neq N$ et $N \neq B$. Donc :

$$A_C = \begin{pmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix}$$

C'est la matrice $A$ de la partie I.A. D'après 9(b) et 3(d), $u_n(C) = \operatorname{tr}(A_C^n) = 2^n + 2(-1)^n$. Les $n$ copies étant colorées indépendamment et avec équiprobabilité, les $3^n$ colorations possibles de $\mathcal{F}_n$ sont équiprobables. La probabilité cherchée est donc :

$$\boxed{\frac{u_n(C)}{3^n} = \frac{2^n + 2(-1)^n}{3^n}}$$

**(d)** Ici $p = 4$. Notons $c_1 = (B,G)$, $c_2 = (G,B)$, $c_3 = (B,N)$ et $c_4 = (N,B)$. Les colorations $c_1$ et $c_3$ ne sont pas compatibles (même première composante $B$), $c_2$ et $c_4$ non plus (même seconde composante $B$) ; les quatre autres couples de colorations distinctes sont compatibles. Donc :

$$A_C = \begin{pmatrix} 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \end{pmatrix}$$

Cherchons ses valeurs propres. Pour un vecteur colonne $X$ de coordonnées $(x,y,z,t)$ :

$$A_C\begin{pmatrix} x \\ y \\ z \\ t \end{pmatrix} = \begin{pmatrix} y+t \\ x+z \\ y+t \\ x+z \end{pmatrix}$$

- $A_CX = 0$ si et seulement si $z = -x$ et $t = -y$ : $0$ est valeur propre, et son sous-espace propre, engendré par les vecteurs non colinéaires $(1,0,-1,0)$ et $(0,1,0,-1)$, est de dimension 2 ;
- pour $X = (1,1,1,1)$, $A_CX = (2,2,2,2) = 2X$ : $2$ est valeur propre ;
- pour $X = (1,-1,1,-1)$, $A_CX = (-2,2,-2,2) = -2X$ : $-2$ est valeur propre.

La somme des dimensions des sous-espaces propres vaut au moins $2 + 1 + 1 = 4$ et ne peut pas dépasser l'ordre 4 de la matrice : elle vaut 4. Donc $A_C$ est diagonalisable, avec $D = \operatorname{diag}(-2, 0, 0, 2)$. D'après 9(b) et la question 5 :

$$u_n(C) = \operatorname{tr}(A_C^n) = (-2)^n + 0^n + 0^n + 2^n = 2^n\bigl(1 + (-1)^n\bigr)$$

Les $4^n$ colorations possibles de $\mathcal{F}_n$ étant équiprobables, la probabilité cherchée vaut $\frac{u_n(C)}{4^n} = \frac{1 + (-1)^n}{2^n}$, c'est-à-dire :

$$\boxed{\frac{u_n(C)}{4^n} = \begin{cases} \dfrac{1}{2^{n-1}} & \text{si } n \text{ est pair} \\ 0 & \text{si } n \text{ est impair} \end{cases}}$$

> [!METHODE]
> Contrôler une formule de dénombrement sur les petits cas. En (c), pour $n = 2$, il faut deux colorations distinctes : $3 \times 2 = 6$ cas sur 9, et la formule donne bien $\frac{4+2}{9}$ ; pour $n = 3$, les trois colorations doivent être distinctes : $6$ cas sur 27, et la formule donne $\frac{8-2}{27}$. En (d), pour $n = 2$, la matrice $A_C$ contient 8 coefficients égaux à 1 : 8 cas sur 16, soit $\frac12$. La nullité pour $n$ impair se comprend directement : $c_1$ et $c_3$ ne sont compatibles qu'avec $c_2$ et $c_4$, et inversement, donc les copies doivent alterner entre ces deux groupes en faisant le tour de la figure, ce qui est impossible avec un nombre impair de copies.

## Bilan

- **Méthodes à retenir** : vérifier une densité en trois points ; ramener les moments d'une variable à densité à des intégrales sur un segment ; simplifier un produit ou une somme par télescopage, en isolant le premier terme ; chercher les valeurs propres en résolvant $AX = \lambda X$ avec $\lambda$ en paramètre ; calculer $A^n$ par $A^n = PD^nP^{-1}$ ; compter des configurations « en boucle » par la trace d'une puissance de matrice.
- **Prérequis à revoir** : densité, fonction de répartition, espérance et variance (formule de Koenig-Huygens, variance d'une somme de variables indépendantes) ; suites monotones et théorème d'encadrement ; séries et sommes partielles ; sous-espaces propres et critère de diagonalisabilité par les dimensions ; lois uniforme et binomiale.
- **Questions classiques transposables** : la densité d'une somme de deux variables indépendantes, où tout tient dans les bornes $\max(0,x-1)$ et $\min(1,x)$ (exercice 1, Q4 et Q5) ; le produit infini $\prod (1 + a^{2^n})$ (exercice 2, Q3) ; l'égalité $\operatorname{tr}(UV) = \operatorname{tr}(VU)$ et son corollaire $\operatorname{tr}(A^n) = \sum \lambda_i^n$ (problème, Q4 et Q5) ; le lien entre les coefficients de $A^n$ et les chaînes de $n$ étapes compatibles (problème, Q9).
- **Résultats du sujet** : $\mathbb{E}(X) = \frac{1-\ln 2}{\ln 2}$, $\mathbb{V}(X) = \frac{3\ln 2 - 2}{2(\ln 2)^2}$, $x_0 = \sqrt{2} - 1$ ; $p = \frac{1}{1-a^2}$ ; $u_n(C) = \operatorname{tr}(A_C^n)$, d'où les probabilités $\frac{2^n + 2(-1)^n}{3^n}$ en 9(c) et $\frac{1 + (-1)^n}{2^n}$ en 9(d).
