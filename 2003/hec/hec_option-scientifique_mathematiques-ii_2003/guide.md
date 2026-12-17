# HEC Option scientifique — Mathématiques II 2003 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques II de l'option scientifique du concours HEC, session 2003 (mercredi 7 mai 2003, de 14 h à 18 h, **calculatrice interdite**). C'est un **problème d'analyse-probabilités** qui construit pas à pas la loi du $\chi^2$ et en fait un usage statistique : la fonction génératrice des moments $\varphi_X(s) = \mathbb{E}(e^{sX})$ est l'outil de reconnaissance des lois (théorème d'unicité admis), et le $\chi^2$ décentré apparaît naturellement comme loi d'une somme de carrés de gaussiennes non centrées, puis comme mélange de Poisson de $\chi^2$ centraux.

**Découpage et notions mobilisées** — un préliminaire et quatre parties, **13 questions** (Q1 à Q13) :

- **Préliminaire (Q1–Q3)** : calcul intégral (intégrales gaussiennes), définition de $D_X$ et $\varphi_X$, théorème de transfert, règle affine $\varphi_{\beta X+\alpha}$, lois gamma $\gamma(\nu)$ ;
- **Partie I (Q4–Q7)** : loi du $\chi^2$ centrée $\chi^2(r)$ — étude de densité, moments, fonction génératrice ; $W_n = \sum U_i^2 \sim \chi^2(n)$ ; application : estimateur $S^2$ de $\sigma^2$ dans $\mathcal{N}(m,\sigma^2)$ (sans biais, convergent) et intervalle de confiance ;
- **Partie II (Q8–Q9)** : loi du $\chi^2$ décentrée $\chi^2(n,\lambda_n)$ : moments et fonction génératrice $(1-2s)^{-n/2}e^{\lambda_n s/(1-2s)}$ ;
- **Partie III (Q10–Q11)** : formule des espérances totales discrètes $(*)$, vérifiée sur le maximum de uniformes ; nombre aléatoire de degrés de liberté $H_n = \sum_{i=1}^{n+2K}U_i^2$ avec $K \sim \mathcal{P}(\lambda)$ : on retrouve $\chi^2(n,2\lambda)$ ;
- **Partie IV (Q12–Q13)** : estimateur de James-Stein $\theta^* = (1 - c/\hat b_0)\hat\theta$ et comparaison des risques quadratiques.

**Difficulté et gestion du temps** : 4 h pour 13 questions bien enchaînées. Le préliminaire et la partie I sont très abordables (Q1–Q6 quasi immédiates si le cours est su) ; la partie III demande de bien manipuler la formule $(*)$ et les séries de Poisson ; la partie IV repose sur une identité admise (lemme de Stein) qu'il ne faut pas chercher à redémontrer. **Questions à ne pas manquer** : Q1–Q3 (calculs de base), Q5–Q6 (moments et mgf du $\chi^2$), Q7 (estimateur, intervalle de confiance), Q11.d (mélange de Poisson), Q13.b (condition $0 < c < 2(p-2)$ et optimum $c = p-2$).

**Limite de la source** : l'extraction textuelle du sujet comporte des formules illisibles par endroits ; les lectures retenues, déductibles du contexte, sont signalées dans la revue. La courbe de la question Q4 n'existe pas dans l'extraction : elle est décrite à partir de l'étude des variations.

## Préliminaire

**Rappel de cours.** Pour une variable aléatoire réelle $X$ à densité $f_X$, on note $D_X$ l'ensemble des $s \in \mathbb{R}$ tels que $e^{sX}$ admet une espérance, et $\varphi_X(s) = \mathbb{E}(e^{sX}) = \int_{-\infty}^{+\infty} e^{sx}f_X(x)\,dx$ (théorème de transfert). Deux lois dont les fonctions génératrices coïncident sur un intervalle ouvert non vide sont égales. On rappelle $\int_{-\infty}^{+\infty} e^{-t^2/2}\,dt = \sqrt{2\pi}$.

### Q1
> [!INDICATION]
> Pour la convergence, comparer l'exposant à une fonction intégrable de référence au voisinage de $\pm\infty$, en discutant le signe de $a$.

> [!INDICATION]
> Pour la valeur, poser $u = \sqrt{a}\,t$ et utiliser le rappel gaussien ; en b), compléter le carré $-at^2+bt$ avant de conclure.

#### Solution

**a)** Si $a < 0$, $e^{-at^2} = e^{|a|t^2} \to +\infty$ quand $|t| \to +\infty$ : l'intégrande ne tend pas vers 0, l'intégrale diverge. Si $a > 0$, pour $|t| \ge 1$, $t^2 \ge |t|$ donc $e^{-at^2} \le e^{-a|t|}$ intégrable au voisinage de $\pm\infty$ : l'intégrale converge. Par $u = \sqrt{a}\,t$ :

$$\boxed{\int_{-\infty}^{+\infty} e^{-at^2}\,dt = \frac{1}{\sqrt{a}}\int_{-\infty}^{+\infty} e^{-u^2}\,du = \sqrt{\frac{\pi}{a}}}$$

**b)** En $\pm\infty$, $-at^2+bt \sim -at^2$ : même condition de convergence, $a > 0$. En complétant le carré :

$$-at^2 + bt = -a\left(t - \frac{b}{2a}\right)^2 + \frac{b^2}{4a}$$

puis $u = \sqrt{a}(t - b/(2a))$ :

$$\boxed{\int_{-\infty}^{+\infty} e^{-at^2+bt}\,dt = e^{b^2/(4a)}\sqrt{\frac{\pi}{a}}}$$

> [!METHODE]
> Toute intégrale de la forme $\int e^{-at^2+bt}\,dt$ se ramène à l'intégrale de Gauss par complétion du carré : c'est la technique à retenir (elle resservira en Q2 et Q8.c).

### Q2
> [!INDICATION]
> $D_U$ : la fonction génératrice d'une gaussienne est finie pour tout $s$ réel — le justifier proprement par une comparaison exponentielle.

> [!INDICATION]
> Pour $\varphi_U(s)$ et $\varphi_{U^2}(s)$, appliquer le théorème de transfert et compléter le carré dans l'exposant, comme en Q1.

#### Solution

**a)** Pour tout $s \in \mathbb{R}$, $e^{su}e^{-u^2/2} = e^{-(u-s)^2/2}e^{s^2/2}$ est intégrable sur $\mathbb{R}$ :

$$\boxed{D_U = \mathbb{R}}$$

Par transfert :

$$\varphi_U(s) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{+\infty} e^{su}e^{-u^2/2}\,du = \frac{e^{s^2/2}}{\sqrt{2\pi}}\int_{-\infty}^{+\infty} e^{-(u-s)^2/2}\,du$$

$$\boxed{\varphi_U(s) = e^{s^2/2}}$$

**b)** Posons $Z = U^2$. Par transfert :

$$\varphi_Z(s) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{+\infty} e^{su^2}e^{-u^2/2}\,du = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{+\infty} e^{-(1-2s)u^2/2}\,du$$

converge si et seulement si $1-2s > 0$, et vaut $\sqrt{2\pi/(1-2s)}$ (Q1.a) :

$$\boxed{D_Z = \left]-\infty, \frac{1}{2}\right[}$$

$$\boxed{\varphi_Z(s) = (1-2s)^{-1/2}}$$

> [!PIEGE]
> Ne pas confondre : $D_U = \mathbb{R}$ tout entier, mais $D_{U^2} = \left]-\infty,\frac{1}{2}\right[$ — le carré d'une gaussienne a une queue « trop lourde » pour les grands $s > 0$.

### Q3
> [!INDICATION]
> Revenir à la définition de $D_X$ : $e^{s(\beta X+\alpha)}$ intégrable équivaut à $e^{(\beta s)X}$ intégrable, car $e^{\alpha s}$ est constant.

> [!INDICATION]
> Pour la loi gamma, poser $u = (1-s)x$ dans l'intégrale de transfert ; pour $2X$, appliquer la règle affine avec $\beta = 2$, $\alpha = 0$.

#### Solution

**a)** On a $e^{s(\beta X+\alpha)} = e^{\alpha s}e^{(\beta s)X}$ avec $e^{\alpha s} \neq 0$ constant, donc $s \in D_{\beta X+\alpha} \iff \beta s \in D_X$. Dans ce cas, par transfert :

$$\varphi_{\beta X+\alpha}(s) = \int_{-\infty}^{+\infty} e^{s(\beta x+\alpha)}f_X(x)\,dx = e^{\alpha s}\varphi_X(\beta s)$$

$$\boxed{\varphi_{\beta X+\alpha}(s) = e^{\alpha s}\,\varphi_X(\beta s)}$$

**b)** Si $X \sim \gamma(\nu)$ ($\nu > 0$), de densité $\frac{x^{\nu-1}e^{-x}}{\Gamma(\nu)}$ sur $]0,+\infty[$ :

$$\varphi_X(s) = \frac{1}{\Gamma(\nu)}\int_0^{+\infty} x^{\nu-1}e^{-(1-s)x}\,dx$$

converge si et seulement si $1-s > 0$, et $u = (1-s)x$ donne $\Gamma(\nu)/(1-s)^\nu$ :

$$\boxed{D_X = \left]-\infty, 1\right[}$$

$$\boxed{\varphi_X(s) = (1-s)^{-\nu}}$$

De même, avec $\beta = 2$, $\alpha = 0$ :

$$\boxed{D_{2X} = \left]-\infty, \frac{1}{2}\right[}$$

$$\boxed{\varphi_{2X}(s) = (1-2s)^{-\nu}}$$

#### Compléments de cours — Préliminaire (intégrales gaussiennes et fonctions génératrices)

**Intégrale de Gauss.** Pour $a > 0$, $\int_{-\infty}^{+\infty} e^{-at^2}\,dt = \sqrt{\pi/a}$, obtenu par $u = \sqrt a\,t$ à partir du rappel $\int e^{-u^2/2}\,du = \sqrt{2\pi}$. Toute exponentielle d'un trinôme du second degré s'y ramène par complétion du carré : $\int e^{-at^2+bt}\,dt = e^{b^2/(4a)}\sqrt{\pi/a}$ (Q1). Le terme linéaire ne change jamais la nature de l'intégrale en $\pm\infty$, seulement sa valeur.

**Fonction génératrice des moments.** Pour $X$ à densité $f_X$, $\varphi_X(s) = \mathbb{E}(e^{sX}) = \int e^{sx}f_X(x)\,dx$ dès que l'intégrale converge absolument ; $D_X$ est l'ensemble des $s$ où cela a lieu. Propriétés admises dans l'énoncé : unicité de la loi (coïncidence de $\varphi$ sur un intervalle ouvert), indépendance de $g_1(X_1,\dots,X_p)$ et $g_2(X_{p+1},\dots,X_n)$, et $\mathbb{E}(XY)=\mathbb{E}(X)\mathbb{E}(Y)$ pour $X,Y$ indépendantes intégrables. Conséquence : pour des variables indépendantes, $\varphi_{X+Y} = \varphi_X\varphi_Y$ (Q6, Q9).

**Règle affine (Q3.a).** $s \in D_{\beta X+\alpha} \iff \beta s \in D_X$ et $\varphi_{\beta X+\alpha}(s) = e^{\alpha s}\varphi_X(\beta s)$. Cas usuels : $\varphi_{\mathcal N(0,1)}(s) = e^{s^2/2}$ sur $\mathbb R$ ; $\varphi_{U^2}(s) = (1-2s)^{-1/2}$ sur $]-\infty,\frac12[$ (Q2) ; $\varphi_{\gamma(\nu)}(s) = (1-s)^{-\nu}$ sur $]-\infty,1[$ (Q3.b).

## Partie I — Loi du $\chi^2$ centrée

**Rappel de cours.** $X_r \sim \chi^2(r)$ a pour densité $f_{X_r}(x) = \frac{1}{2^{r/2}\Gamma(r/2)}x^{r/2-1}e^{-x/2}$ sur $]0,+\infty[$. Pour $Y \sim \gamma(\nu)$ de densité $\frac{y^{\nu-1}e^{-y}}{\Gamma(\nu)}$, on a $\mathbb{E}(Y) = \nu$ et $\mathbb{V}(Y) = \nu$ (intégrales gamma). Le théorème d'unicité admis : si $\varphi_X = \varphi_Y$ sur un intervalle ouvert non vide, alors $X$ et $Y$ ont même loi.

### Q4
> [!INDICATION]
> Dériver $f_{X_r}$ pour $x>0$ et discuter le signe de la dérivée ; distinguer soigneusement les cas $r=1$, $r=2$ et $r \ge 3$.

> [!INDICATION]
> Étudier les limites en $0^+$ et en $+\infty$ ; pour $r \ge 3$, donner l'abscisse du maximum. Décrire l'allure de la courbe (aucune figure dans l'extraction : description textuelle).

#### Solution

Pour $x > 0$ :

$$f_{X_r}'(x) = \frac{1}{2^{r/2}\Gamma(r/2)}e^{-x/2}x^{r/2-2}\left(\frac{r-2}{2} - \frac{x}{2}\right)$$

Le signe de $f_{X_r}'$ est celui de $r-2-x$.

- **$r = 1$** : $f_{X_1}(x) = \frac{1}{\sqrt{2\pi}}x^{-1/2}e^{-x/2}$, strictement décroissante sur $]0,+\infty[$, $\lim_{0^+} = +\infty$, $\lim_{+\infty} = 0$ ;
- **$r = 2$** : $f_{X_2}(x) = \frac{1}{2}e^{-x/2}$, strictement décroissante, $f_{X_2}(0^+) = \frac{1}{2}$, $\lim_{+\infty} = 0$ ;
- **$r \ge 3$** : $f_{X_r}(0^+) = 0$, croissance sur $]0,r-2[$, décroissance sur $]r-2,+\infty[$, maximum en $x = r-2$ :

$$f_{X_r}(r-2) = \frac{(r-2)^{r/2-1}e^{-(r-2)/2}}{2^{r/2}\Gamma(r/2)}$$

**Allure** (repère orthogonal, demi-plan $x>0$, asymptote horizontale $y=0$ en $+\infty$) : pour $r \ge 3$, cloche issue de l'origine, de sommet $(r-2, f_{X_r}(r-2))$ ; pour $r=2$, décroissance depuis $(0,1/2)$ ; pour $r=1$, décroissance avec asymptote verticale $x=0$.

> [!METHODE]
> Pour étudier une densité de la forme $x^{\alpha}e^{-x/2}$, dériver et factoriser : le signe se lit sur un facteur affine en $x$. Les trois régimes $r=1$, $r=2$, $r\ge 3$ sont classiques.

### Q5
> [!INDICATION]
> En a), poser $Y = X_r/2$ et faire le changement de variable affine sur la densité pour reconnaître une loi gamma ; utiliser les moments de la gamma.

> [!INDICATION]
> En b), appliquer la règle affine de Q3.a avec $\beta = 2$, puis la formule de Q3.b pour la gamma.

#### Solution

**a)** Pour $y > 0$ :

$$f_Y(y) = 2f_{X_r}(2y) = \frac{y^{r/2-1}e^{-y}}{\Gamma(r/2)}$$

donc $Y = X_r/2 \sim \gamma(r/2)$. Comme $\mathbb{E}(\gamma(\nu)) = \nu$ et $\mathbb{V}(\gamma(\nu)) = \nu$ :

$$\boxed{\mathbb{E}(X_r) = r}$$

$$\boxed{\mathbb{V}(X_r) = 2r}$$

**b)** $s \in D_{X_r} \iff 2s \in D_{X_r/2} = \left]-\infty,1\right[$ :

$$\boxed{D_{X_r} = \left]-\infty, \frac{1}{2}\right[}$$

et pour $s < 1/2$ :

$$\boxed{\varphi_{X_r}(s) = \varphi_{X_r/2}(2s) = (1-2s)^{-r/2}}$$

### Q6
> [!INDICATION]
> En a), comparer $\varphi_{U^2}$ (Q2.b) et $\varphi_{X_1}$ (Q5.b) sur $]-\infty,1/2[$ et conclure par le théorème d'unicité admis.

> [!INDICATION]
> En b) et c), utiliser l'indépendance des $Z_i$ (fonctions de $U_i$ indépendantes) : produit des fonctions génératrices, puis unicité.

#### Solution

On pose $Z_i = U_i^2$.

**a)** Pour $s < 1/2$, Q2.b donne $\varphi_{Z_i}(s) = (1-2s)^{-1/2}$ et Q5.b donne $\varphi_{X_1}(s) = (1-2s)^{-1/2}$ ; par unicité, $U_i^2 \sim \chi^2(1)$.

**b)** $W_n = \sum_{i=1}^n Z_i$ ; les $Z_i$ sont indépendantes, donc pour $s < 1/2$ :

$$\varphi_{W_n}(s) = \prod_{i=1}^n \varphi_{Z_i}(s) = (1-2s)^{-n/2} = \varphi_{X_n}(s)$$

Par unicité, $W_n \sim \chi^2(n)$, de densité $\frac{x^{n/2-1}e^{-x/2}}{2^{n/2}\Gamma(n/2)}$ sur $]0,+\infty[$.

**c)** On a :

$$\boxed{D_{W_n} = \left]-\infty, \frac{1}{2}\right[}$$

$$\boxed{\varphi_{W_n}(s) = (1-2s)^{-n/2}}$$

et la relation entre fonctions génératrices :

$$\boxed{\varphi_{W_n}(s) = \prod_{i=1}^n \varphi_{Z_i}(s)}$$

> [!METHODE]
> « Somme de $n$ carrés de $\mathcal{N}(0,1)$ indépendants = $\chi^2(n)$ » : c'est la définition opérationnelle du $\chi^2$ qu'il faut retenir, obtenue ici par les fonctions génératrices.

### Q7
> [!INDICATION]
> Écrire $\frac{(n-1)S^2}{\sigma^2} = \sum Z_i^2 - n\bar Z^2$ avec $Z_i = (T_i-m)/\sigma$ i.i.d. $\mathcal{N}(0,1)$ ; compléter $(Z_i)$ en base orthonormée de premier vecteur $\frac{1}{\sqrt n}(1,\dots,1)$ pour reconnaître une somme de $n-1$ carrés indépendants.

> [!INDICATION]
> En a), conclure avec les moments de $\chi^2(n-1)$ (Q5) : biais nul, variance tendant vers 0, donc convergence en moyenne quadratique. En b), réécrire $\mathbb{P}((n-1)S^2/\sigma^2 \le q) = 1-\alpha$ comme un événement portant sur $\sigma^2$.

#### Solution

**a)** Avec $Z_i = (T_i-m)/\sigma$ et $\bar T = \frac{1}{n}\sum T_i$ :

$$\frac{(n-1)S^2}{\sigma^2} = \sum_{i=1}^n Z_i^2 - n\bar Z^2$$

Dans une base orthonormée de $\mathbb{R}^n$ de premier vecteur $\frac{1}{\sqrt n}(1,\dots,1)$, les coordonnées $Y_1 = \sqrt n\bar Z, Y_2,\dots,Y_n$ sont i.i.d. $\mathcal{N}(0,1)$ et $\sum Z_i^2 = \sum_{j=1}^n Y_j^2$, donc (Q6) :

$$\frac{(n-1)S^2}{\sigma^2} = \sum_{j=2}^n Y_j^2 \sim \chi^2(n-1)$$

D'où $\mathbb{E}(S^2) = \sigma^2$ et $\mathbb{V}(S^2) = \frac{2\sigma^4}{n-1} \to 0$ : $S^2$ est **sans biais** et **convergent** ($\mathbb{E}[(S^2-\sigma^2)^2] = \mathbb{V}(S^2) \to 0$, convergence en moyenne quadratique donc en probabilité).

**b)** Si $q = q_{\alpha,n}$ vérifie $\mathbb{P}(W_{n-1} \le q) = 1-\alpha$ avec $W_{n-1} \sim \chi^2(n-1)$, alors :

$$\mathbb{P}\left(\frac{(n-1)S^2}{\sigma^2} \le q\right) = 1-\alpha$$

ce qui équivaut à :

$$\mathbb{P}\left(\sigma^2 \ge \frac{(n-1)S^2}{q}\right) = 1-\alpha$$

**$\left[\frac{(n-1)S^2}{q_{\alpha,n}}, +\infty\right[$ est un intervalle de confiance de $\sigma^2$ au risque $\alpha$.**

> [!PIEGE]
> Ne pas confondre $S^2 = \frac{1}{n-1}\sum(T_i-\bar T)^2$ (sans biais) et $\frac{1}{n}\sum(T_i-\bar T)^2$ (biaisé, biais $-\sigma^2/n$) : le $n-1$ au dénominateur est essentiel.

#### Compléments de cours — Partie I (loi du $\chi^2$ centrée, application statistique)

**Loi du $\chi^2$ centrée.** $X_r \sim \chi^2(r)$ a pour densité $f_{X_r}(x) = \frac{x^{r/2-1}e^{-x/2}}{2^{r/2}\Gamma(r/2)}$ sur $]0,+\infty[$. Sa dérivée change de signe en $r-2$ : décroissante pour $r=1,2$ (asymptote verticale en $0$ pour $r=1$), « en cloche » de sommet $r-2$ pour $r \ge 3$ (Q4). Changement de variable affine : $X_r/2 \sim \gamma(r/2)$ (Q5.a), d'où $\mathbb{E}(X_r) = r$, $\mathbb{V}(X_r) = 2r$ et $\varphi_{X_r}(s) = (1-2s)^{-r/2}$ sur $]-\infty,\frac12[$ (Q5.b). Somme de carrés : $U^2 \sim \chi^2(1)$ et $\sum_{i=1}^n U_i^2 \sim \chi^2(n)$ (Q6), par unicité des lois via les fonctions génératrices.

**Estimateur de la variance d'un modèle gaussien (Q7).** Pour un $n$-échantillon i.i.d. de $\mathcal N(m,\sigma^2)$, la statistique $\frac{(n-1)S^2}{\sigma^2}$ suit $\chi^2(n-1)$ : on écrit $\frac{(n-1)S^2}{\sigma^2} = \sum Z_i^2 - n\bar Z^2$ avec $Z_i = (T_i-m)/\sigma$, puis on rapporte $(Z_i)$ à une base orthonormée de premier vecteur $\frac{1}{\sqrt n}(1,\dots,1)$ — l'image d'un vecteur gaussien centré réduit par une matrice orthogonale reste gaussien centré réduit. Conséquences : $\mathbb{E}(S^2) = \sigma^2$ (sans biais), $\mathbb{V}(S^2) = \frac{2\sigma^4}{n-1} \to 0$ (convergence en moyenne quadratique, donc en probabilité). Intervalle de confiance unilatéral : si $q_{\alpha,n}$ est le quantile $\mathbb{P}(W_{n-1} \le q_{\alpha,n}) = 1-\alpha$, alors $\left[\frac{(n-1)S^2}{q_{\alpha,n}}, +\infty\right[$ est un intervalle de confiance de $\sigma^2$ au risque $\alpha$.

## Partie II — Loi du $\chi^2$ décentré

**Rappel de cours.** Si $U \sim \mathcal{N}(m,1)$, alors $\mathbb{E}(U^2) = m^2+1$ et $\mathbb{E}(U^4) = m^4+6m^2+3$ (développer $(m+U)^4$ avec les moments de la $\mathcal{N}(0,1)$ : $\mathbb{E}(U)=0$, $\mathbb{E}(U^2)=1$, $\mathbb{E}(U^3)=0$, $\mathbb{E}(U^4)=3$). Pour des variables indépendantes, espérances et variances des sommes s'ajoutent, et les fonctions génératrices se multiplient.

### Q8
> [!INDICATION]
> En a), $u^3 e^{-u^2/2}$ est impaire intégrable ; pour le moment d'ordre 4, poser $I_k = \int u^k e^{-u^2/2}du$ et établir la récurrence d'intégration par parties.

> [!INDICATION]
> En b), écrire $U_1 = m_1 + U$ et développer. En c), appliquer le transfert à la densité de $\mathcal{N}(m_1,1)$ puis compléter le carré comme en Q1/Q2.

#### Solution

**a)** $\mathbb{E}(U^3) = 0$ par imparité. Avec $I_k = \int_{-\infty}^{+\infty}u^k e^{-u^2/2}du$, uneIPP donne $I_k = (k-1)I_{k-2}$ ; comme $I_0 = \sqrt{2\pi}$, on a $I_4 = 3I_2 = 3\sqrt{2\pi}$, donc :

$$\boxed{\mathbb{E}(U^3) = 0}$$

$$\boxed{\mathbb{E}(U^4) = 3}$$

**b)** $Y_1 = U_1^2 = (m_1+U)^2$, donc $\mathbb{E}(Y_1) = m_1^2+1 = 1+\lambda_1$. De plus $\mathbb{E}(Y_1^2) = \mathbb{E}(U_1^4) = m_1^4+6m_1^2+3$, d'où $\mathbb{V}(Y_1) = 2m_1^2+2$ :

$$\boxed{\mathbb{E}(Y_1) = 1+\lambda_1}$$

$$\boxed{\mathbb{V}(Y_1) = 2(1+\lambda_1)}$$

**c)** Par transfert :

$$\varphi_{Y_1}(s) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{+\infty} e^{su^2}e^{-(u-m_1)^2/2}\,du$$

avec $su^2 - \frac{(u-m_1)^2}{2} = -\frac{1-2s}{2}\left(u-\frac{m_1}{1-2s}\right)^2 + \frac{m_1^2 s}{1-2s}$ ; convergence si et seulement si $1-2s>0$ :

$$\boxed{D_{Y_1} = \left]-\infty, \frac{1}{2}\right[}$$

$$\boxed{\varphi_{Y_1}(s) = (1-2s)^{-1/2}\exp\left(\frac{\lambda_1 s}{1-2s}\right)}$$

### Q9
> [!INDICATION]
> En a), sommer les résultats de Q8.b sur les $n$ variables indépendantes. En b), multiplier les fonctions génératrices (indépendance) et regrouper les $m_j^2$ en $\lambda_n$.

#### Solution

**a)** Par indépendance :

$$\boxed{\mathbb{E}(Y_n) = n+\lambda_n}$$

$$\boxed{\mathbb{V}(Y_n) = 2n+2\lambda_n}$$

**b)** Pour $s \in D_{Y_n} = \left]-\infty,\frac{1}{2}\right[$ :

$$\varphi_{Y_n}(s) = \prod_{j=1}^n \varphi_{U_j^2}(s)$$

$$\boxed{\varphi_{Y_n}(s) = (1-2s)^{-n/2}\exp\left(\frac{\lambda_n s}{1-2s}\right)}$$

> [!METHODE]
> La mgf du $\chi^2$ décentré $\chi^2(n,\lambda)$ est $(1-2s)^{-n/2}e^{\lambda s/(1-2s)}$ sur $]-\infty,1/2[$ : à reconnaître directement (elle servira en Q11.d).

#### Compléments de cours — Partie II (loi du $\chi^2$ décentré)

**Moments d'une gaussienne non centrée.** Si $U_1 \sim \mathcal N(m_1,1)$ et $U \sim \mathcal N(0,1)$, écrire $U_1 = m_1+U$ et développer : $\mathbb{E}(U_1^2) = m_1^2+1$, $\mathbb{E}(U_1^4) = m_1^4+6m_1^2+3$ (les moments impairs de $U$ sont nuls, $\mathbb{E}(U^2)=1$, $\mathbb{E}(U^4)=3$ — Q8.a obtient ce dernier par la récurrence $I_k=(k-1)I_{k-2}$ sur $\int u^k e^{-u^2/2}du$). D'où $\mathbb{V}(U_1^2) = 2(1+m_1^2)$.

**Loi du $\chi^2$ décentré.** Si $U_j \sim \mathcal N(m_j,1)$ indépendantes, $Y_n = \sum_{j=1}^n U_j^2 \sim \chi^2(n,\lambda_n)$ avec $\lambda_n = \sum m_j^2$ : par indépendance, $\mathbb{E}(Y_n) = n+\lambda_n$, $\mathbb{V}(Y_n) = 2n+2\lambda_n$, et la mgf se factorise (Q9) en $(1-2s)^{-n/2}e^{\lambda_n s/(1-2s)}$. Pour $n=1$, la même formule se retrouve par transfert direct et complétion du carré (Q8.c) : l'intégrale $\int e^{su^2}e^{-(u-m_1)^2/2}du$ converge ssi $1-2s>0$.

## Partie III — Nombre aléatoire de degrés de liberté

**Rappel de cours.** Formule admise $(*)$ : si $K$ est à valeurs dans $\mathbb{N}$ et si $X$ admet une espérance conditionnelle sachant $[K=k]$ pour tout $k \in N_K$, alors $\mathbb{E}(X) = \sum_{k \in N_K} \mathbb{E}(X \mid [K=k])\,\mathbb{P}(K=k)$. Loi du maximum de $k$ uniformes sur $[0,1]$ : $\mathbb{P}(\max_{i\le k} U_i \le x) = x^k$ sur $[0,1]$, espérance $\frac{k}{k+1}$. Loi de Poisson $\mathcal{P}(\lambda)$ : $\mathbb{P}(K=k) = \frac{\lambda^k e^{-\lambda}}{k!}$ et $\sum_{k\ge 0} \frac{x^k}{k!} = e^x$. Pour $W_m \sim \chi^2(m)$ avec $m \ge 3$, $\mathbb{E}(1/W_m) = \frac{1}{m-2}$.

### Q10
> [!INDICATION]
> En a), utiliser que sur $[K=k]$ on a $X = X_k$, et l'indépendance entre $K$ et la suite $(U_i)$.

> [!INDICATION]
> En b), appliquer les probabilités totales puis la loi du maximum de uniformes ; en c), dériver $F_X$ pour obtenir la densité, puis intégrer $x f_X(x)$.

> [!INDICATION]
> En d), identifier $g(k) = \mathbb{E}(X_k) = \frac{k}{k+1}$ et comparer avec le résultat de c).

#### Solution

**a)** Pour $k \in [\![1,n]\!]$ et $x \in \mathbb{R}$, $[X \le x] \cap [K=k] = [X_k \le x] \cap [K=k]$, et par indépendance :

$$\boxed{\mathbb{P}([X \le x] \mid [K=k]) = \mathbb{P}([X_k \le x])}$$

**b)** $F_X(x) = \frac{1}{n}\sum_{k=1}^n \mathbb{P}(X_k \le x)$, avec $\mathbb{P}(X_k \le x) = x^k$ sur $[0,1]$ :

$$F_X(x) = \begin{cases} 0 & (x<0) \\ \dfrac{x(1-x^n)}{n(1-x)} & (0 \le x < 1) \\ 1 & (x \ge 1) \end{cases}$$

**c)** $F_X$ est continue et C¹ par morceaux, donc $X$ admet pour densité $f_X(x) = \frac{1}{n}\sum_{k=1}^n kx^{k-1}$ sur $]0,1[$ (nulle ailleurs), et :

$$\boxed{\mathbb{E}(X) = \frac{1}{n}\sum_{k=1}^n \frac{k}{k+1} = 1 - \frac{1}{n}\sum_{k=1}^n \frac{1}{k+1}}$$

**d)** $g(k) = \mathbb{E}(X \mid [K=k]) = \mathbb{E}(X_k) = \frac{k}{k+1}$ ; alors $\sum_{k} g(k)\mathbb{P}(K=k) = \frac{1}{n}\sum_{k=1}^n \frac{k}{k+1} = \mathbb{E}(X)$ : **la formule $(*)$ est vérifiée**.

### Q11
> [!INDICATION]
> En a), sachez que $K$ est indépendante de la suite $(U_i)$ : sachant $[K=k]$, $H_n$ est une somme fixe de $n+2k$ carrés de $\mathcal{N}(0,1)$.

> [!INDICATION]
> En b), $g(k)$ est la fonction génératrice de $W_{n+2k}$ évaluée en $s$. En c), sommer la série en reconnaissant $\sum x^k/k! = e^x$.

> [!INDICATION]
> En d), appliquer $(*)$ à $X = e^{sH_n}$ et comparer avec Q9.b. En e), utiliser $\mathbb{E}(1/\chi^2(m)) = 1/(m-2)$ pour $m \ge 3$.

#### Solution

**a)** Sachant $[K=k]$, $H_n = \sum_{i=1}^{n+2k}U_i^2$ a la loi de $W_{n+2k}$, c'est-à-dire $\chi^2(n+2k)$ (Q6).

**b)** Avec $X = e^{sH_n}$ :

$$\boxed{g(k) = \mathbb{E}(e^{sH_n} \mid [K=k]) = (1-2s)^{-(n+2k)/2}}$$

**c)** $\mathbb{E}(g(K)) = \sum_{k=0}^{+\infty} \frac{\lambda^k e^{-\lambda}}{k!}(1-2s)^{-(n+2k)/2} = (1-2s)^{-n/2}e^{-\lambda}\sum_{k=0}^{+\infty}\frac{1}{k!}\left(\frac{\lambda}{1-2s}\right)^k$, donc :

$$\boxed{\mathbb{E}(g(K)) = (1-2s)^{-n/2}\exp\left(\frac{2\lambda s}{1-2s}\right)}$$

**d)** Par $(*)$, $\varphi_{H_n}(s) = \mathbb{E}(g(K))$ pour $s < 1/2$ ; c'est la mgf de $\chi^2(n, 2\lambda)$ (Q9.b) ; par unicité :

$$\boxed{H_n \sim \chi^2(n, 2\lambda)}$$

**e)** Pour $n \ge 3$, $n+2k \ge 3$ pour tout $k$, et $\mathbb{E}(1/W_m) = \frac{1}{m-2}$ pour $m \ge 3$ (intégrale de la densité) ; d'où :

$$\boxed{\mathbb{E}\left(\frac{1}{H_n}\right) = \mathbb{E}\left(\frac{1}{n-2+2K}\right) = \sum_{k=0}^{+\infty} \frac{1}{n-2+2k}\,\frac{\lambda^k e^{-\lambda}}{k!}}$$

> [!METHODE]
> Le mélange de Poisson : $\chi^2(n, 2\lambda)$ a même loi que $\chi^2(n+2K)$ sachant $K \sim \mathcal{P}(\lambda)$. C'est le ressort de Q11.d et de la partie IV.

#### Compléments de cours — Partie III (espérances totales discrètes, mélange de Poisson)

**Formule $(*)$.** Si $K$ prend ses valeurs dans $\mathbb N$ et si $X$ admet une espérance conditionnelle sachant $[K=k]$ pour tout $k$ de $N_K = \{k : \mathbb P(K=k)>0\}$, alors $\mathbb{E}(X) = \sum_{k \in N_K} \mathbb{E}(X \mid [K=k])\,\mathbb{P}(K=k)$. Q10 en vérifie le mécanisme sur un exemple explicite : $X = X_K$ où $X_n = \max_{i\le n}U_i$ (uniformes i.i.d.) et $K$ uniforme sur $[\![1,n]\!]$ indépendante de la suite. La fonction de répartition de $X$ s'obtient par probabilités totales, $F_X(x) = \frac1n \sum_{k=1}^n x^k$ sur $[0,1]$, d'où la densité $f_X(x) = \frac1n\sum kx^{k-1}$ et $\mathbb{E}(X) = \frac1n\sum \frac{k}{k+1}$ ; on retrouve la même valeur par $(*)$ avec $g(k) = \mathbb{E}(X_k) = \frac{k}{k+1}$.

**Mélange de Poisson (Q11).** Si $K \sim \mathcal P(\lambda)$ est indépendante de $(U_i)$ i.i.d. $\mathcal N(0,1)$ et $H_n = \sum_{i=1}^{n+2K}U_i^2$, alors la loi conditionnelle de $H_n$ sachant $[K=k]$ est $\chi^2(n+2k)$ ; avec $X = e^{sH_n}$, $g(k) = (1-2s)^{-(n+2k)/2}$, et la série $\sum \frac{x^k}{k!} = e^x$ donne $\varphi_{H_n}(s) = (1-2s)^{-n/2}e^{2\lambda s/(1-2s)}$, mgf de $\chi^2(n,2\lambda)$ : **le $\chi^2$ décentré est un mélange de Poisson de $\chi^2$ centraux**. On retiendra aussi $\mathbb{E}(1/W_m) = \frac{1}{m-2}$ pour $W_m \sim \chi^2(m)$, $m \ge 3$ (calcul direct sur la densité), d'où pour $n \ge 3$ : $\mathbb{E}(1/H_n) = \mathbb{E}\left(\frac{1}{n-2+2K}\right)$.

## Partie IV — Estimateur de James-Stein

**Rappel de cours.** Risque quadratique d'un estimateur $\theta^*$ de $\theta$ : $R(\theta^*,\theta) = \mathbb{E}\|\theta^*-\theta\|^2$. Ici $\hat\theta_j \sim \mathcal{N}(\theta_j,1)$ indépendantes, donc $R(\hat\theta,\theta) = p$. L'estimateur de James-Stein « rétrécit » $\hat\theta$ vers l'origine : $\theta^* = (1-c/\hat b_0)\hat\theta$. On admet l'identité de type lemme de Stein $\mathbb{E}\left(\frac{\langle\hat\theta-\theta,\hat\theta\rangle}{\hat b_0}\right) = (p-2)\mathbb{E}\left(\frac{1}{p-2+2K}\right)$ avec $K \sim \mathcal{P}(b_0/2)$.

### Q12
> [!INDICATION]
> Reconnaître la définition de la partie II : une somme de $p$ carrés de gaussiennes indépendantes de variances 1 et d'espérances $\theta_j$.

#### Solution

Par définition de la partie II avec $m_j = \theta_j$ :

$$\boxed{\hat b_0 = \sum_{j=1}^p \hat\theta_j^2 \sim \chi^2(p, b_0)}$$

et $\mathbb{E}(\hat b_0) = p + b_0 \neq b_0$ (car $p \ge 3$) : **$\hat b_0$ est un estimateur biaisé de $b_0$**, de biais $p$.

### Q13
> [!INDICATION]
> En a), développer $\|\theta^*-\theta\|^2 = \|\hat\theta-\theta\|^2 - 2c\frac{\langle\hat\theta-\theta,\hat\theta\rangle}{\hat b_0} + \frac{c^2}{\hat b_0}$, puis utiliser l'identité admise et Q11.e pour $\mathbb{E}(1/\hat b_0)$.

> [!INDICATION]
> En b), discuter le signe de $c^2 - 2c(p-2) = c(c-2(p-2))$ (sachant $\mathbb{E}(1/(p-2+2K)) > 0$) ; le minimum du trinôme en $c$ s'obtient en annulant sa dérivée.

#### Solution

**a)** Avec $\theta^* = (1 - c/\hat b_0)\hat\theta$ :

$$R(\theta^*,\theta) = p - 2c(p-2)\,\mathbb{E}\left(\frac{1}{p-2+2K}\right) + c^2\,\mathbb{E}\left(\frac{1}{\hat b_0}\right)$$

et comme $\hat b_0 \sim \chi^2(p,b_0)$, Q11.e donne $\mathbb{E}(1/\hat b_0) = \mathbb{E}(1/(p-2+2K))$, d'où :

$$\boxed{R(\theta^*,\theta) - R(\hat\theta,\theta) = \big(c^2 - 2c(p-2)\big)\,\mathbb{E}\left(\frac{1}{p-2+2K}\right)}$$

**b)** Puisque $\mathbb{E}\left(\frac{1}{p-2+2K}\right) > 0$ et $c > 0$, l'inégalité $R(\theta^*,\theta) < R(\hat\theta,\theta)$ équivaut à $c^2 - 2c(p-2) < 0$, c'est-à-dire :

$$\boxed{0 < c < 2(p-2)}$$

Le trinôme $c \mapsto c^2 - 2c(p-2)$ est minimal en :

$$\boxed{c = p-2}$$

et l'estimateur optimal est l'estimateur de James-Stein :

$$\boxed{\theta^* = \left(1 - \frac{p-2}{\hat b_0}\right)\hat\theta}$$

> [!METHODE]
> James-Stein : pour $p \ge 3$, « rétrécir » l'estimateur usuel vers 0 diminue strictement le risque quadratique ; le facteur optimal est $1 - \frac{p-2}{\sum \hat\theta_j^2}$. L'hypothèse $p \ge 3$ est indispensable (c'est elle qui rend $\mathbb{E}(1/\hat b_0)$ fini via $p-2+2K > 0$).

#### Compléments de cours — Partie IV (risque quadratique, estimateur de James-Stein)

**Risque quadratique.** Pour un estimateur $\theta^*$ du paramètre vectoriel $\theta \in \mathbb R^p$, $R(\theta^*,\theta) = \mathbb{E}\|\theta^*-\theta\|^2 = \sum_{j=1}^p \mathbb{E}(\theta^*_j-\theta_j)^2$. Ici $\hat\theta_j \sim \mathcal N(\theta_j,1)$ indépendantes, donc $R(\hat\theta,\theta) = \sum_j \mathbb{V}(\hat\theta_j) = p$. L'estimateur $\hat b_0 = \|\hat\theta\|^2$ de $b_0 = \|\theta\|^2$ est biaisé : $\mathbb{E}(\hat b_0) = p + b_0$ (Q12).

**Inégalité de Stein (admise).** Pour $\hat\theta \sim \mathcal N(\theta, I_p)$ et $g(x) = x/\|x\|^2$, le lemme de Stein $\mathbb{E}\langle g(\hat\theta), \hat\theta-\theta\rangle = \mathbb{E}(\operatorname{div} g(\hat\theta))$ donne $\mathbb{E}\left(\frac{\langle\hat\theta-\theta,\hat\theta\rangle}{\hat b_0}\right) = (p-2)\,\mathbb{E}\left(\frac{1}{\hat b_0}\right)$, et le mélange de Poisson (Q11.e) réécrit $\mathbb{E}(1/\hat b_0) = \mathbb{E}\left(\frac{1}{p-2+2K}\right)$ avec $K \sim \mathcal P(b_0/2)$.

**Lecture du résultat.** En développant $\|\theta^*-\theta\|^2$ avec $\theta^* = (1-c/\hat b_0)\hat\theta$, on obtient $R(\theta^*,\theta) - R(\hat\theta,\theta) = (c^2-2c(p-2))\,\mathbb{E}\left(\frac{1}{p-2+2K}\right)$ ; le signe est celui de $c(c-2(p-2))$ puisque l'espérance est $>0$, d'où la condition $0<c<2(p-2)$ et l'optimum $c = p-2$ : c'est le célèbre **estimateur de James-Stein**, qui domine l'estimateur usuel pour $p \ge 3$.

## Bilan

**Méthodes à retenir**

- **Fonction génératrice des moments** : définition sur $D_X$, théorème de transfert, règle affine $\varphi_{\beta X+\alpha}(s) = e^{\alpha s}\varphi_X(\beta s)$, unicité sur un intervalle ouvert, produit pour des sommes de variables indépendantes (Q2, Q3, Q6, Q9).
- **Calcul gaussien** : $\int e^{-at^2}\,dt = \sqrt{\pi/a}$, $\int e^{-at^2+bt}\,dt = \sqrt{\pi/a}\,e^{b^2/4a}$ (complétion du carré) ; $\varphi_{\mathcal{N}(0,1)}(s) = e^{s^2/2}$ ; moments $\mathbb{E}(U^3)=0$, $\mathbb{E}(U^4)=3$ par la récurrence $I_k = (k-1)I_{k-2}$ (Q1, Q2, Q8).
- **Lois gamma et $\chi^2$ centrée** : $\varphi_{\gamma(\nu)}(s) = (1-s)^{-\nu}$ sur $]-\infty,1[$ ; $\chi^2(r)$ : $D = \left]-\infty,\frac{1}{2}\right[$, $\varphi(s) = (1-2s)^{-r/2}$, $\mathbb{E}=r$, $\mathbb{V}=2r$ ; $U^2 \sim \chi^2(1)$ et $\sum_{i=1}^n U_i^2 \sim \chi^2(n)$ (Q3, Q5, Q6).
- **$\chi^2$ décentrée** : $\chi^2(n,\lambda)$ a pour mgf $(1-2s)^{-n/2}e^{\lambda s/(1-2s)}$, $\mathbb{E} = n+\lambda$, $\mathbb{V} = 2n+2\lambda$ (Q8–Q9).
- **Statistique** : $(n-1)S^2/\sigma^2 \sim \chi^2(n-1)$ (base orthonormée), $S^2$ sans biais et convergent, intervalle de confiance unilatéral $\left[\frac{(n-1)S^2}{q_{\alpha,n}},+\infty\right[$ (Q7).
- **Espérances totales et Poisson** : formule $(*)$ (Q10) ; mélange de Poisson $\chi^2(n,2\lambda) = \chi^2(n+2K)$ avec $K \sim \mathcal{P}(\lambda)$, et $\mathbb{E}(1/H_n) = \mathbb{E}(1/(n-2+2K))$ pour $n \ge 3$ (Q11).
- **James-Stein** : pour $p \ge 3$, $\theta^* = (1-c/\hat b_0)\hat\theta$ domine $\hat\theta$ en risque quadratique ssi $0 < c < 2(p-2)$, optimum $c = p-2$ (Q12–Q13).

**Pré-requis à revoir** : intégrales gaussiennes et changements de variable, fonctions génératrices des moments et unicité, lois gamma/exponentielle, théorème de transfert, indépendance et moments, loi du maximum, loi de Poisson et série exponentielle, estimateurs (biais, convergence en moyenne quadratique), intervalles de confiance, risque quadratique d'un estimateur.

**Questions classiques transposables** : Q1 (intégrales gaussiennes), Q2–Q3 (mgf usuelles), Q5–Q6 (moments et mgf du $\chi^2$), Q7 (estimateur de la variance et IC), Q8–Q9 ($\chi^2$ décentré), Q10 (formule $(*)$ sur un exemple), Q11 (mélange de Poisson), Q13 (James-Stein).

**Limites** : formules illisibles de l'extraction textuelle relues à partir du contexte (voir la revue) ; courbe de Q4 décrite textuellement, aucune figure inventée.
