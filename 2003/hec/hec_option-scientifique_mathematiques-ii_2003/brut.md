# HEC Option scientifique — Mathématiques II 2003 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques II de l'option scientifique du concours HEC, session 2003 (mercredi 7 mai 2003, de 14 h à 18 h ; calculatrice et tout matériel électronique interdits). Le problème est consacré à la **fonction génératrice des moments** $\varphi_X(s) = \mathbb{E}(e^{sX})$ et aux **lois du $\chi^2$**, centrée puis décentrée :

- **Préliminaire (Q1 à Q3)** : intégrales gaussiennes $\int e^{-at^2}\,dt$ et $\int e^{-at^2+bt}\,dt$ ; calcul de $\varphi_U$ pour $U \sim \mathcal{N}(0,1)$ puis de $\varphi_{U^2}$ ; règle affine $\varphi_{\beta X+\alpha}$ ; loi gamma $\gamma(\nu)$ et loi de $2X$ ;
- **Partie I (Q4 à Q7)** : loi du $\chi^2$ centrée à $r$ degrés de liberté (densité, variations, moments, fonction génératrice) ; somme de $n$ carrés de $\mathcal{N}(0,1)$ ; application statistique : $S^2$ estimateur sans biais et convergent de $\sigma^2$ dans un modèle $\mathcal{N}(m,\sigma^2)$, et intervalle de confiance de $\sigma^2$ au risque $\alpha$ ;
- **Partie II (Q8 à Q9)** : loi du $\chi^2$ décentrée $\chi^2(n,\lambda_n)$ : moments et fonction génératrice ;
- **Partie III (Q10 à Q11)** : formule des espérances totales discrètes $(*)$, vérifiée sur l'exemple du maximum de variables uniformes ; nombre aléatoire de degrés de liberté et mélange de Poisson, qui fait réapparaître la loi $\chi^2(n,2\lambda)$ ;
- **Partie IV (Q12 à Q13)** : estimateur de James-Stein — construction d'un estimateur $\theta^*$ de risque quadratique strictement inférieur à celui de l'estimateur usuel $\hat\theta$.

**Notations du sujet.** $D_X$ est l'ensemble des réels $s$ tels que $e^{sX}$ admet une espérance, et $\varphi_X(s) = \mathbb{E}(e^{sX})$ ; $U$ désigne une variable de loi $\mathcal{N}(0,1)$ ; on admet l'unicité de la loi par coïncidence des fonctions génératrices sur un intervalle ouvert non vide, l'indépendance de fonctions de blocs disjoints de variables indépendantes, et $\mathbb{E}(XY) = \mathbb{E}(X)\mathbb{E}(Y)$ pour $X,Y$ indépendantes intégrables.

**Limite de la source** : l'extraction textuelle du sujet comporte des formules illisibles par endroits ; les lectures retenues, déductibles du contexte mathématique, sont signalées dans la revue. Aucun graphique n'accompagne la question de la courbe de $f_{X_r}$ dans l'extraction : son allure est décrite à partir de l'étude des variations.

## Préliminaire

### Q1
#### Solution

**a)** Soit $a \neq 0$. Si $a < 0$, $e^{-at^2} = e^{|a|t^2} \to +\infty$ quand $|t| \to +\infty$ : l'intégrande ne tend pas vers 0, l'intégrale diverge. Si $a > 0$, pour $|t| \ge 1$ on a $t^2 \ge |t|$, donc $e^{-at^2} \le e^{-a|t|}$, qui est intégrable au voisinage de $\pm\infty$ : l'intégrale converge. Par le changement de variable $u = \sqrt{a}\,t$ et le rappel $\int_{-\infty}^{+\infty} e^{-u^2/2}\,du = \sqrt{2\pi}$ :

$$\boxed{\int_{-\infty}^{+\infty} e^{-at^2}\,dt = \frac{1}{\sqrt{a}}\int_{-\infty}^{+\infty} e^{-u^2}\,du = \sqrt{\frac{\pi}{a}}}$$

**b)** En $\pm\infty$, $-at^2 + bt \sim -at^2$, donc l'intégrale $\int e^{-at^2+bt}\,dt$ converge si et seulement si $a > 0$. Pour $a > 0$, on complète le carré :

$$-at^2 + bt = -a\left(t - \frac{b}{2a}\right)^2 + \frac{b^2}{4a}$$

et le changement de variable $u = \sqrt{a}\left(t - \frac{b}{2a}\right)$ donne :

$$\boxed{\int_{-\infty}^{+\infty} e^{-at^2+bt}\,dt = e^{b^2/(4a)}\sqrt{\frac{\pi}{a}}}$$

### Q2
#### Solution

**a)** Pour tout réel $s$, $e^{su}e^{-u^2/2} = e^{-(u-s)^2/2}e^{s^2/2}$ est intégrable sur $\mathbb{R}$, donc :

$$\boxed{D_U = \mathbb{R}}$$

Par le théorème de transfert appliqué à la densité $\frac{1}{\sqrt{2\pi}}e^{-u^2/2}$ de $U$ :

$$\varphi_U(s) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{+\infty} e^{su}e^{-u^2/2}\,du = \frac{e^{s^2/2}}{\sqrt{2\pi}}\int_{-\infty}^{+\infty} e^{-(u-s)^2/2}\,du$$

$$\boxed{\varphi_U(s) = e^{s^2/2}}$$

**b)** Posons $Z = U^2$. Par transfert :

$$\varphi_Z(s) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{+\infty} e^{su^2}e^{-u^2/2}\,du = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{+\infty} e^{-(1-2s)u^2/2}\,du$$

Cette intégrale converge si et seulement si $1 - 2s > 0$, et vaut alors $\sqrt{2\pi/(1-2s)}$ d'après Q1.a :

$$\boxed{D_Z = \left]-\infty, \frac{1}{2}\right[}$$

et pour tout $s < \frac{1}{2}$ :

$$\boxed{\varphi_Z(s) = (1-2s)^{-1/2}}$$

### Q3
#### Solution

**a)** Soit $s \in \mathbb{R}$. On a $e^{s(\beta X+\alpha)} = e^{\alpha s}e^{(\beta s)X}$, et $e^{\alpha s}$ est une constante non nulle ; donc $e^{s(\beta X+\alpha)}$ admet une espérance si et seulement si $e^{(\beta s)X}$ en admet une, c'est-à-dire si et seulement si $\beta s \in D_X$. Dans ce cas, par transfert :

$$\varphi_{\beta X+\alpha}(s) = \int_{-\infty}^{+\infty} e^{s(\beta x+\alpha)}f_X(x)\,dx = e^{\alpha s}\int_{-\infty}^{+\infty} e^{(\beta s)x}f_X(x)\,dx$$

$$\boxed{\varphi_{\beta X+\alpha}(s) = e^{\alpha s}\,\varphi_X(\beta s)}$$

**b)** Si $X \sim \gamma(\nu)$ avec $\nu > 0$, de densité $f_X(x) = \dfrac{x^{\nu-1}e^{-x}}{\Gamma(\nu)}$ sur $]0,+\infty[$ :

$$\varphi_X(s) = \frac{1}{\Gamma(\nu)}\int_0^{+\infty} x^{\nu-1}e^{-(1-s)x}\,dx$$

converge si et seulement si $1-s > 0$, et le changement de variable $u = (1-s)x$ donne :

$$\boxed{D_X = \left]-\infty, 1\right[}$$

et pour tout $s < 1$ :

$$\boxed{\varphi_X(s) = (1-s)^{-\nu}}$$

De même, d'après **a)** avec $\beta = 2$ et $\alpha = 0$ :

$$\boxed{D_{2X} = \left]-\infty, \frac{1}{2}\right[}$$

$$\boxed{\varphi_{2X}(s) = \varphi_X(2s) = (1-2s)^{-\nu}}$$

## Partie I — Loi du $\chi^2$ centrée

### Q4
#### Solution

La densité de $X_r \sim \chi^2(r)$ est $f_{X_r}(x) = \dfrac{1}{2^{r/2}\Gamma(r/2)}x^{r/2-1}e^{-x/2}$ pour $x > 0$, et $f_{X_r}(x) = 0$ pour $x \le 0$. Pour $x > 0$ :

$$f_{X_r}'(x) = \frac{1}{2^{r/2}\Gamma(r/2)}e^{-x/2}x^{r/2-2}\left(\frac{r-2}{2} - \frac{x}{2}\right)$$

Le signe de $f_{X_r}'$ est celui de $r-2-x$.

- **$r = 1$** : $f_{X_1}(x) = \frac{1}{\sqrt{2\pi}}x^{-1/2}e^{-x/2}$, strictement décroissante sur $]0,+\infty[$, avec $\lim_{x\to 0^+}f_{X_1}(x) = +\infty$ et $\lim_{x\to+\infty}f_{X_1}(x) = 0$ ;
- **$r = 2$** : $f_{X_2}(x) = \frac{1}{2}e^{-x/2}$, strictement décroissante, $f_{X_2}(0^+) = \frac{1}{2}$, $\lim_{x\to+\infty}f_{X_2}(x) = 0$ ;
- **$r \ge 3$** : $f_{X_r}(0^+) = 0$ ; $f_{X_r}$ croît sur $]0,r-2[$, décroît sur $]r-2,+\infty[$, avec un maximum en $x = r-2$ :

$$f_{X_r}(r-2) = \frac{(r-2)^{r/2-1}e^{-(r-2)/2}}{2^{r/2}\Gamma(r/2)}$$

et $\lim_{x\to+\infty}f_{X_r}(x) = 0$.

**Allure de la courbe représentative** (repère orthogonal ; la courbe est tracée dans le demi-plan $x>0$ et admet l'axe des abscisses pour asymptote horizontale en $+\infty$) : pour $r \ge 3$, courbe « en cloche » issue de l'origine, maximale au point d'abscisse $r-2$ ; pour $r = 2$, courbe décroissante depuis le point $(0, 1/2)$ ; pour $r = 1$, courbe décroissante, avec l'axe des ordonnées pour asymptote verticale au voisinage de $0$.

### Q5
#### Solution

**a)** Posons $Y = X_r/2$. Par changement de variable affine sur la densité, pour $y > 0$ :

$$f_Y(y) = 2f_{X_r}(2y) = \frac{1}{2^{r/2}\Gamma(r/2)}\cdot 2(2y)^{r/2-1}e^{-y} = \frac{y^{r/2-1}e^{-y}}{\Gamma(r/2)}$$

donc $Y \sim \gamma(r/2)$. Pour $Y \sim \gamma(\nu)$, les intégrales gamma donnent $\mathbb{E}(Y) = \Gamma(\nu+1)/\Gamma(\nu) = \nu$ et $\mathbb{E}(Y^2) = \Gamma(\nu+2)/\Gamma(\nu) = \nu(\nu+1)$, d'où $\mathbb{V}(Y) = \nu$. Ainsi :

$$\boxed{\mathbb{E}(X_r) = 2\cdot\frac{r}{2} = r}$$

$$\boxed{\mathbb{V}(X_r) = 4\cdot\frac{r}{2} = 2r}$$

**b)** D'après Q3.a avec $\beta = 2$ : $s \in D_{X_r} \iff 2s \in D_{X_r/2} = \left]-\infty,1\right[$, donc :

$$\boxed{D_{X_r} = \left]-\infty, \frac{1}{2}\right[}$$

et pour $s < 1/2$, avec Q3.b appliqué à $\gamma(r/2)$ :

$$\boxed{\varphi_{X_r}(s) = \varphi_{X_r/2}(2s) = (1-2s)^{-r/2}}$$

### Q6
#### Solution

On pose $Z_i = U_i^2$ pour tout $i \in [\![1,n]\!]$.

**a)** D'après Q2.b, pour tout $s < 1/2$ :

$$\varphi_{Z_i}(s) = \varphi_{U^2}(s) = (1-2s)^{-1/2}$$

et d'après Q5.b :

$$\varphi_{X_1}(s) = (1-2s)^{-1/2}$$

Les fonctions génératrices coïncident sur l'intervalle ouvert non vide $]-\infty,1/2[$ : par le théorème d'unicité admis, **$Z_i = U_i^2$ et $X_1$ ont même loi**, c'est-à-dire $U_i^2 \sim \chi^2(1)$.

**b)** $W_n = \sum_{i=1}^n Z_i$. Les $Z_i$ sont mutuellement indépendantes (fonctions des $U_i$, indépendantes, résultat admis), donc pour $s < 1/2$ :

$$\varphi_{W_n}(s) = \prod_{i=1}^n \varphi_{Z_i}(s) = (1-2s)^{-n/2}$$

Or d'après Q5.b, $\varphi_{X_n}(s) = (1-2s)^{-n/2}$ ; par unicité, **$W_n \sim \chi^2(n)$**, c'est-à-dire que $W_n$ admet pour densité (pour $x > 0$, nulle sinon) :

$$\boxed{f_{W_n}(x) = \frac{x^{n/2-1}e^{-x/2}}{2^{n/2}\Gamma(n/2)}}$$

**c)** On a directement :

$$\boxed{D_{W_n} = \left]-\infty, \frac{1}{2}\right[}$$

et pour tout $s \in D_{W_n}$ :

$$\boxed{\varphi_{W_n}(s) = (1-2s)^{-n/2}}$$

La relation entre les fonctions génératrices est, pour tout $s \in D_{W_n}$ :

$$\boxed{\varphi_{W_n}(s) = \prod_{i=1}^{n}\varphi_{Z_i}(s)}$$

### Q7
#### Solution

**a)** Posons $\bar T = \frac{1}{n}\sum_{i=1}^n T_i$ et $S^2 = \frac{1}{n-1}\sum_{i=1}^n (T_i-\bar T)^2$. Avec $Z_i = (T_i-m)/\sigma$, i.i.d. de loi $\mathcal{N}(0,1)$ :

$$\frac{(n-1)S^2}{\sigma^2} = \sum_{i=1}^n Z_i^2 - n\bar Z^2$$

En complétant $(Z_1,\dots,Z_n)$ en une base orthonormée de $\mathbb{R}^n$ dont le premier vecteur est $\frac{1}{\sqrt n}(1,\dots,1)$, les coordonnées dans cette base, $Y_1 = \sqrt n\,\bar Z, Y_2,\dots,Y_n$, sont i.i.d. de loi $\mathcal{N}(0,1)$ (image d'un vecteur gaussien centré réduit par une matrice orthogonale) et $\sum_{i=1}^n Z_i^2 = \sum_{j=1}^n Y_j^2$. Donc, d'après Q6 :

$$\frac{(n-1)S^2}{\sigma^2} = \sum_{j=2}^n Y_j^2 \sim \chi^2(n-1)$$

Par Q5.a, $\mathbb{E}(\chi^2(n-1)) = n-1$ et $\mathbb{V}(\chi^2(n-1)) = 2(n-1)$, d'où :

$$\boxed{\mathbb{E}(S^2) = \sigma^2}$$

$$\boxed{\mathbb{V}(S^2) = \frac{2\sigma^4}{n-1} \xrightarrow[n\to+\infty]{} 0}$$

$S^2$ est donc **sans biais** et **convergent** : $\mathbb{E}\big[(S^2-\sigma^2)^2\big] = \mathbb{V}(S^2) \to 0$, donc $S^2 \to \sigma^2$ en moyenne quadratique, a fortiori en probabilité.

**b)** Soit $\alpha \in \left]0,1\right[$ et $q = q_{\alpha,n} > 0$ tel que $\mathbb{P}(W_{n-1} \le q) = 1-\alpha$, où $W_{n-1} \sim \chi^2(n-1)$. Comme $\frac{(n-1)S^2}{\sigma^2} \sim \chi^2(n-1)$ en loi :

$$\mathbb{P}\left(\frac{(n-1)S^2}{\sigma^2} \le q\right) = 1-\alpha$$

ce qui équivaut à $\mathbb{P}\left(\sigma^2 \ge \frac{(n-1)S^2}{q}\right) = 1-\alpha$. **L'intervalle $\left[\frac{(n-1)S^2}{q_{\alpha,n}}, +\infty\right[$ est donc un intervalle de confiance de $\sigma^2$ au risque $\alpha$.**

## Partie II — Loi du $\chi^2$ décentré

### Q8
#### Solution

Dans toute cette question, $n = 1$ et $U_1 \sim \mathcal{N}(m_1,1)$, avec $\lambda_1 = m_1^2$.

**a)** Soit $U \sim \mathcal{N}(0,1)$. La fonction $u \mapsto u^3 e^{-u^2/2}$ est impaire et intégrable sur $\mathbb{R}$, donc :

$$\boxed{\mathbb{E}(U^3) = 0}$$

Pour $\mathbb{E}(U^4)$, posons $I_k = \int_{-\infty}^{+\infty} u^k e^{-u^2/2}\,du$. Une intégration par parties donne $I_k = (k-1)I_{k-2}$ pour $k \ge 2$, avec $I_0 = \sqrt{2\pi}$ ; donc $I_2 = I_0$ et $I_4 = 3I_2 = 3\sqrt{2\pi}$, d'où :

$$\boxed{\mathbb{E}(U^4) = 3}$$

**b)** On écrit $U_1 = m_1 + U$ avec $U \sim \mathcal{N}(0,1)$. Alors $Y_1 = U_1^2$ vérifie :

$$\mathbb{E}(Y_1) = m_1^2 + 2m_1\mathbb{E}(U) + \mathbb{E}(U^2) = m_1^2 + 1$$

$$\boxed{\mathbb{E}(Y_1) = 1 + \lambda_1}$$

Pour la variance, $\mathbb{E}(Y_1^2) = \mathbb{E}(U_1^4) = \mathbb{E}\big[(m_1+U)^4\big] = m_1^4 + 6m_1^2\mathbb{E}(U^2) + 4m_1\mathbb{E}(U^3) + \mathbb{E}(U^4)$, soit $m_1^4 + 6m_1^2 + 3$ ; d'où :

$$\mathbb{V}(Y_1) = m_1^4 + 6m_1^2 + 3 - (m_1^2+1)^2 = 2m_1^2 + 2$$

$$\boxed{\mathbb{V}(Y_1) = 2(1+\lambda_1)}$$

**c)** Par le théorème de transfert appliqué à la densité de $U_1$ :

$$\varphi_{Y_1}(s) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{+\infty} e^{su^2}e^{-(u-m_1)^2/2}\,du$$

L'exposant se réécrit :

$$su^2 - \frac{(u-m_1)^2}{2} = -\frac{1-2s}{2}\left(u - \frac{m_1}{1-2s}\right)^2 + \frac{m_1^2 s}{1-2s}$$

L'intégrale converge si et seulement si $1-2s > 0$ (Q1.a), d'où :

$$\boxed{D_{Y_1} = \left]-\infty, \frac{1}{2}\right[}$$

$$\boxed{\varphi_{Y_1}(s) = (1-2s)^{-1/2}\exp\left(\frac{\lambda_1 s}{1-2s}\right)}$$

### Q9
#### Solution

**a)** $Y_n = \sum_{j=1}^n U_j^2$, les $U_j$ étant indépendantes avec $U_j \sim \mathcal{N}(m_j,1)$ :

$$\mathbb{E}(Y_n) = \sum_{j=1}^n \mathbb{E}(U_j^2) = \sum_{j=1}^n (1+m_j^2)$$

$$\boxed{\mathbb{E}(Y_n) = n + \lambda_n}$$

Les variances s'ajoutent par indépendance, et Q8.b donne $\mathbb{V}(U_j^2) = 2(1+m_j^2)$ :

$$\mathbb{V}(Y_n) = \sum_{j=1}^n 2(1+m_j^2)$$

$$\boxed{\mathbb{V}(Y_n) = 2n + 2\lambda_n}$$

**b)** Pour $s \in D_{Y_n} = \left]-\infty,\frac{1}{2}\right[$ (admis), l'indépendance donne :

$$\varphi_{Y_n}(s) = \prod_{j=1}^n \varphi_{U_j^2}(s) = \prod_{j=1}^n (1-2s)^{-1/2}\exp\left(\frac{m_j^2 s}{1-2s}\right)$$

$$\boxed{\varphi_{Y_n}(s) = (1-2s)^{-n/2}\exp\left(\frac{\lambda_n s}{1-2s}\right)}$$

## Partie III — Nombre aléatoire de degrés de liberté

### Q10
#### Solution

**a)** Soit $k \in [\![1,n]\!]$ et $x \in \mathbb{R}$. Sur l'événement $[K=k]$, on a $X = X_k$, donc $[X \le x] \cap [K=k] = [X_k \le x] \cap [K=k]$. Par indépendance de $K$ et de la suite $(U_i)$ :

$$\mathbb{P}([X \le x] \cap [K=k]) = \mathbb{P}(X_k \le x)\,\mathbb{P}(K=k)$$

d'où :

$$\boxed{\mathbb{P}([X \le x] \mid [K=k]) = \mathbb{P}([X_k \le x])}$$

**b)** Par la formule des probabilités totales :

$$F_X(x) = \sum_{k=1}^n \mathbb{P}(K=k)\,\mathbb{P}([X \le x] \mid [K=k]) = \frac{1}{n}\sum_{k=1}^n \mathbb{P}(X_k \le x)$$

Or $X_k = \max_{1 \le i \le k} U_i$ avec $U_i$ i.i.d. uniformes sur $[0,1]$, donc $\mathbb{P}(X_k \le x) = x^k$ pour $x \in [0,1]$. Ainsi :

$$F_X(x) = \begin{cases} 0 & (x < 0) \\ \dfrac{1}{n}\displaystyle\sum_{k=1}^n x^k = \dfrac{x(1-x^n)}{n(1-x)} & (0 \le x < 1) \\ 1 & (x \ge 1) \end{cases}$$

**c)** $F_X$ est continue sur $\mathbb{R}$ et continûment différentiable par morceaux ; $X$ admet donc une densité $f_X = F_X'$ (aux points de continuité de $F_X'$) :

$$f_X(x) = \frac{1}{n}\sum_{k=1}^n kx^{k-1}$$

pour $0 < x < 1$, et $f_X(x) = 0$ sinon.

$X$ est bornée, donc admet une espérance :

$$\mathbb{E}(X) = \int_0^1 x f_X(x)\,dx = \frac{1}{n}\sum_{k=1}^n k\int_0^1 x^k\,dx$$

$$\boxed{\mathbb{E}(X) = \frac{1}{n}\sum_{k=1}^n \frac{k}{k+1} = 1 - \frac{1}{n}\sum_{k=1}^n \frac{1}{k+1}}$$

**d)** Pour $k \in [\![1,n]\!]$, $g(k) = \mathbb{E}(X \mid [K=k]) = \mathbb{E}(X_k)$. Or $\mathbb{E}(X_k) = \int_0^1 x\cdot kx^{k-1}\,dx = \frac{k}{k+1}$. La formule $(*)$ donne alors :

$$\sum_{k \in N_K} g(k)\,\mathbb{P}(K=k) = \frac{1}{n}\sum_{k=1}^n \frac{k}{k+1} = \mathbb{E}(X)$$

**L'égalité $(*)$ est vérifiée sur cet exemple.**

### Q11
#### Solution

**a)** Soit $k \in \mathbb{N}$. Sachant $[K=k]$, et comme $K$ est indépendante de la suite $(U_i)$ :

$$H_n = \sum_{i=1}^{n+2k} U_i^2$$

a conditionnellement la loi d'une somme de $n+2k$ carrés de variables de $\mathcal{N}(0,1)$ indépendantes, c'est-à-dire la loi de $W_{n+2k}$ définie en Q6, soit $\chi^2(n+2k)$.

**b)** Avec $X = e^{sH_n}$ et $s < 1/2$, pour tout $k \in \mathbb{N}$ :

$$g(k) = \mathbb{E}(X \mid [K=k]) = \mathbb{E}(e^{sH_n} \mid [K=k]) = \varphi_{W_{n+2k}}(s)$$

$$\boxed{g(k) = (1-2s)^{-(n+2k)/2}}$$

**c)** Par définition de $g$ et de la loi de Poisson de $K$ :

$$\mathbb{E}(g(K)) = \sum_{k=0}^{+\infty} \mathbb{P}(K=k)\,g(k) = \sum_{k=0}^{+\infty} \frac{\lambda^k e^{-\lambda}}{k!}(1-2s)^{-(n+2k)/2}$$

En factorisant par $(1-2s)^{-n/2}e^{-\lambda}$ et en reconnaissant la série exponentielle :

$$\mathbb{E}(g(K)) = (1-2s)^{-n/2}e^{-\lambda}\sum_{k=0}^{+\infty} \frac{1}{k!}\left(\frac{\lambda}{1-2s}\right)^k$$

$$\boxed{\mathbb{E}(g(K)) = (1-2s)^{-n/2}\exp\left(\frac{2\lambda s}{1-2s}\right)}$$

**d)** D'après $(*)$ appliquée à $X = e^{sH_n}$ :

$$\varphi_{H_n}(s) = \mathbb{E}(e^{sH_n}) = \mathbb{E}(g(K)) = (1-2s)^{-n/2}\exp\left(\frac{2\lambda s}{1-2s}\right)$$

pour tout $s \in \left]-\infty,\frac{1}{2}\right[$. C'est, d'après Q9.b, la fonction génératrice de la loi $\chi^2(n, 2\lambda)$ (paramètre de décentrage $2\lambda$). Par unicité sur un intervalle ouvert non vide :

$$\boxed{H_n \sim \chi^2(n, 2\lambda)}$$

**e)** Pour $m \ge 3$, si $W_m \sim \chi^2(m)$, alors :

$$\mathbb{E}\left(\frac{1}{W_m}\right) = \frac{1}{2^{m/2}\Gamma(m/2)}\int_0^{+\infty} x^{m/2-2}e^{-x/2}\,dx = \frac{2^{m/2-1}\Gamma(m/2-1)}{2^{m/2}\Gamma(m/2)} = \frac{1}{m-2}$$

Pour $n \ge 3$ et tout $k \in \mathbb{N}$, $n+2k \ge 3$, donc d'après **a)** :

$$\mathbb{E}\left(\frac{1}{H_n} \,\middle|\, [K=k]\right) = \frac{1}{n+2k-2}$$

puis, par la formule des espérances totales :

$$\boxed{\mathbb{E}\left(\frac{1}{H_n}\right) = \mathbb{E}\left(\frac{1}{n-2+2K}\right) = \sum_{k=0}^{+\infty} \frac{1}{n-2+2k}\,\frac{\lambda^k e^{-\lambda}}{k!}}$$

## Partie IV — Estimateur de James-Stein

### Q12
#### Solution

Les $\hat\theta_j$ sont indépendantes, $\hat\theta_j \sim \mathcal{N}(\theta_j,1)$ ; par définition de la partie II (avec $m_j = \theta_j$ et $\lambda_p = \sum_j \theta_j^2 = b_0$) :

$$\boxed{\hat b_0 = \sum_{j=1}^p \hat\theta_j^2 \sim \chi^2(p, b_0)}$$

Son espérance (Q9.a) vaut $\mathbb{E}(\hat b_0) = p + b_0 \neq b_0$ puisque $p \ge 3$ : **$\hat b_0$ est un estimateur biaisé de $b_0$**, de biais $p$.

### Q13
#### Solution

**a)** On a $\theta^* = \left(1 - \frac{c}{\hat b_0}\right)\hat\theta$, donc $\theta^* - \theta = (\hat\theta-\theta) - \frac{c}{\hat b_0}\hat\theta$, d'où :

$$R(\theta^*,\theta) = \mathbb{E}\left\|\theta^*-\theta\right\|^2 = \mathbb{E}\|\hat\theta-\theta\|^2 - 2c\,\mathbb{E}\left(\frac{\langle\hat\theta-\theta,\hat\theta\rangle}{\hat b_0}\right) + c^2\,\mathbb{E}\left(\frac{1}{\hat b_0}\right)$$

Or $\mathbb{E}\|\hat\theta-\theta\|^2 = \sum_{j=1}^p \mathbb{E}(\hat\theta_j-\theta_j)^2 = p$, c'est-à-dire $R(\hat\theta,\theta) = p$. On admet l'identité (lemme de Stein, combiné au mélange de Poisson de Q11) :

$$\mathbb{E}\left(\frac{\langle\hat\theta-\theta,\hat\theta\rangle}{\hat b_0}\right) = (p-2)\,\mathbb{E}\left(\frac{1}{p-2+2K}\right)$$

avec $K \sim \mathcal{P}(b_0/2)$. Par ailleurs, comme $\hat b_0 \sim \chi^2(p,b_0)$, Q11.e (avec $n = p$, $\lambda = b_0/2$) donne :

$$\mathbb{E}\left(\frac{1}{\hat b_0}\right) = \mathbb{E}\left(\frac{1}{p-2+2K}\right)$$

Il vient :

$$R(\theta^*,\theta) = p + \big(c^2 - 2c(p-2)\big)\,\mathbb{E}\left(\frac{1}{p-2+2K}\right)$$

$$\boxed{R(\theta^*,\theta) - R(\hat\theta,\theta) = \big(c^2 - 2c(p-2)\big)\,\mathbb{E}\left(\frac{1}{p-2+2K}\right)}$$

**b)** La variable $\frac{1}{p-2+2K}$ est strictement positive, donc son espérance est strictement positive. Comme $c > 0$ :

$$R(\theta^*,\theta) < R(\hat\theta,\theta) \iff c^2 - 2c(p-2) < 0$$

c'est-à-dire, puisque $c > 0$ :

$$\boxed{0 < c < 2(p-2)}$$

**Ainsi, $R(\theta^*,\theta) < R(\hat\theta,\theta)$ si et seulement si $0 < c < 2(p-2)$.**

La fonction $c \mapsto c^2 - 2c(p-2)$ est un trinôme en $c$, de minimum atteint en :

$$\boxed{c = p-2}$$

(valeur minimale $-(p-2)^2$). L'estimateur correspondant s'écrit :

$$\boxed{\theta^* = \left(1 - \frac{p-2}{\hat b_0}\right)\hat\theta}$$

(c'est l'estimateur de James-Stein).

## Bilan

- **Outil central** : la fonction génératrice des moments $\varphi_X(s) = \mathbb{E}(e^{sX})$ sur $D_X$ ; unicité de la loi par coïncidence sur un intervalle ouvert (Q2, Q6, Q11) ; indépendance et produit des fonctions génératrices (Q6, Q9).
- **Intégrales gaussiennes** : $\int e^{-at^2}\,dt = \sqrt{\pi/a}$ et $\int e^{-at^2+bt}\,dt = \sqrt{\pi/a}\,e^{b^2/4a}$ pour $a>0$ (Q1) ; $\varphi_U(s) = e^{s^2/2}$ (Q2) ; $\mathbb{E}(U^3)=0$, $\mathbb{E}(U^4)=3$ (Q8).
- **Règle affine** : $s \in D_{\beta X+\alpha} \iff \beta s \in D_X$ et $\varphi_{\beta X+\alpha}(s) = e^{\alpha s}\varphi_X(\beta s)$ (Q3) ; loi gamma : $D_{\gamma(\nu)} = \left]-\infty,1\right[$, $\varphi(s) = (1-s)^{-\nu}$.
- **$\chi^2$ centrée** : $U^2 \sim \chi^2(1)$ et $\sum_{i=1}^n U_i^2 \sim \chi^2(n)$ (Q6) ; $D_{\chi^2(r)} = \left]-\infty,\frac{1}{2}\right[$, $\varphi_{\chi^2(r)}(s) = (1-2s)^{-r/2}$ ; $\mathbb{E} = r$, $\mathbb{V} = 2r$ (Q5).
- **Application statistique** : $(n-1)S^2/\sigma^2 \sim \chi^2(n-1)$, $S^2$ sans biais et convergent, intervalle de confiance $\left[\frac{(n-1)S^2}{q_{\alpha,n}}, +\infty\right[$ au risque $\alpha$ (Q7).
- **$\chi^2$ décentrée** : $Y_n = \sum_{j=1}^n U_j^2 \sim \chi^2(n,\lambda_n)$ avec $U_j \sim \mathcal{N}(m_j,1)$ ; $\mathbb{E}(Y_n) = n+\lambda_n$, $\mathbb{V}(Y_n) = 2n+2\lambda_n$, $\varphi_{Y_n}(s) = (1-2s)^{-n/2}e^{\lambda_n s/(1-2s)}$ (Q8–Q9).
- **Espérances totales et mélange de Poisson** : formule $(*)$ vérifiée sur le max de uniformes (Q10) ; si $K \sim \mathcal{P}(\lambda)$ et $H_n = \sum_{i=1}^{n+2K}U_i^2$, alors $H_n \sim \chi^2(n,2\lambda)$ (Q11.d) et, pour $n \ge 3$, $\mathbb{E}(1/H_n) = \mathbb{E}(1/(n-2+2K))$ (Q11.e).
- **James-Stein** : pour $p \ge 3$, $\theta^* = \left(1-\frac{c}{\hat b_0}\right)\hat\theta$ bat $\hat\theta$ en risque quadratique si et seulement si $0 < c < 2(p-2)$, le choix optimal étant $c = p-2$ (Q12–Q13).
