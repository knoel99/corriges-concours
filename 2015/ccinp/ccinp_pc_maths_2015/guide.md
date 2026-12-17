# CCINP PC — Maths 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière PC, session 2015 : **4 heures, calculatrices interdites**, deux problèmes indépendants. Le candidat doit indiquer le numéro de la question utilisée lorsqu'un raisonnement réutilise un résultat antérieur — le guidé ci-dessous respecte cette convention (chaque solution rappelle les questions invoquées).

**Problème 1 — Analyse et probabilités (47 % du sujet environ).** La partie 1 (questions 1 à 5, soit Q1–Q17 ici) étudie la suite de fonctions $f_n(t) = \frac{e^{-t}t^n}{n!}$ sur $\mathbb{R}_+$ : variations et maximum (Q1), équivalence de Stirling (Q2), convergence uniforme vers la fonction nulle (Q3), intégrales $\int_0^{+\infty} e^{-t}t^x\,dt$ et dérivabilité sous le signe somme (Q4–Q6), calcul de $\int f_n = 1$ (Q7–Q8), fonction $H_n(x) = \frac{1}{n!}\int_x^{+\infty} e^{-t}t^n\,dt$ (Q9–Q12), lecture de la figure 1 (Q13–Q14), convergence simple et normale de $\sum f_n$ (Q15–Q17). La partie 2 (Q18–Q28) est probabiliste : loi de Poisson, $S_n = \sum X_k$, $S_n^* = (S_n-n)/\sqrt n$, formule de Bernstein $P(S_n^* \le 0) = e^{-n}\sum_{k=0}^n n^k/k!$ via Taylor avec reste intégral (Q20–Q22), monotonie et limite $\ell$ (Q23–Q25), fonctions génératrices et limite $e^{(\ln t)^2/2}$ (Q26–Q28). **Notions mobilisées** : Stirling, convergence uniforme/normale, théorèmes sur les intégrales à paramètre, IPP, série entière de l'exponentielle, Poisson, Taylor reste intégral, fonctions génératrices.

**Problème 2 — Algèbre (Q29–Q47).** Matrices à coefficients dans $\{-1,1\}$ : exemples en dimensions 2, 3, 4 (Q29–Q34), ensembles $B_n \subset G_n \subset H_n$ et cardinal $2^{n^2}$ (Q35), caractérisation des matrices de Hadamard (Q36), transformation de Gauss adaptée et divisibilité du déterminant par $2^{n-1}$ (Q37–Q39), conséquence $|\det A| = n^{n/2}$ et $4 \mid n$ (Q40), construction d'une matrice inversible à tout ordre $n \ge 4$ (Q41–Q43), exemple dans $G_6 \setminus H_6$ (Q44), et majoration spectrale $|\lambda| \le n$ atteinte par $J_n$ (Q45–Q47). **Notions mobilisées** : produit scalaire canonique, matrice orthogonale, déterminant et opérations sur les lignes, théorème spectral, vecteurs propres.

**Difficulté et gestion du temps** : sujet classique et progressif, idéal pour réviser les convergences de suites/ séries de fonctions et le TCL « à la main ». Compter environ 2 h par problème. **Questions abordables à ne pas manquer** : Q2 (Stirling direct), Q8 (IPP), Q15 (série de l'exponentielle), Q18–Q20 (Poisson), Q26 (fonction génératrice), Q29–Q31 (exemples), Q35 (cardinal), Q45–Q47 (spectre). **Piège du sujet** : la question 4.a (Q13) porte sur une figure ; la question 3.d (Q25) demande des *méthodes* de conjecture, pas une preuve.

**Limite de la source** : la figure 1 (courbes $C_a, \dots, C_e$) est illisible dans l'extraction textuelle du sujet ; Q13 est traitée par la méthode et les caractéristiques déductibles (abscisse et hauteur du sommet), sans inventer de correspondance aux lettres.

## Problème 1 — Analyse et probabilités

**Partie 1 — Analyse.** On pose $f(t) = 0$ et $f_n(t) = \dfrac{e^{-t}t^n}{n!}$ sur $\mathbb{R}_+$. **Rappel de cours** : $f_n$ ressemble à la densité d'une loi de Gamma ; sa dérivée se factorise par $t^{n-1}$, ce qui rend le signe immédiat. La formule de Stirling, rappelée dans l'énoncé ($n! \sim \sqrt{2\pi n}(n/e)^n$), sert à donner un équivalent du maximum. Pour la convergence uniforme vers une fonction $f$ : $\sup_{x \in I}|f_n(x) - f(x)| \to 0$. Pour la convergence normale de $\sum f_n$ sur $I$ : $\sum_n \sup_I |f_n| < +\infty$ (plus forte que la convergence simple, elle entraîne la convergence uniforme de la série et la continuité de la somme si les $f_n$ sont continues).

### Q1
> [!INDICATION]
> Dériver $f_n$ et factoriser la dérivée par $t^{n-1}$ pour faire apparaître un facteur $(n - t)$.

> [!INDICATION]
> Lire le signe de $f_n'$ de part et d'autre de $t = n$ ; le maximum est atteint là où la dérivée s'annule.

#### Solution
(Question 1.a.) Pour $n \ge 1$ et $t \in \mathbb{R}_+$ :

$$f_n'(t) = \frac{e^{-t}}{n!}\left(n t^{n-1} - t^n\right) = \frac{e^{-t} t^{n-1}(n-t)}{n!}$$

Donc $f_n'(t) > 0$ sur $]0,n[$ et $f_n'(t) < 0$ sur $]n,+\infty[$ : $f_n$ est strictement croissante sur $[0,n]$, strictement décroissante sur $[n,+\infty[$. Le maximum est atteint en $t = n$ :

$$\boxed{\max_{\mathbb{R}_+} f_n = f_n(n) = \frac{e^{-n} n^n}{n!}}$$

> [!METHODE]
> Pour les variations d'une fonction de la forme $e^{-t}t^n$, dériver et factoriser : le signe ne dépend que de $(n-t)$.

### Q2
> [!INDICATION]
> Appliquer la formule de Stirling rappelée dans l'énoncé au dénominateur de $f_n(n) = e^{-n}n^n/n!$.

#### Solution
(Question 1.b.) Par Stirling, $n! \sim \sqrt{2\pi n}\,(n/e)^n$, donc :

$$f_n(n) = \frac{e^{-n}n^n}{n!} \sim \frac{e^{-n}n^n}{\sqrt{2\pi n}\, n^n e^{-n}}$$

$$\boxed{f_n(n) \sim \frac{1}{\sqrt{2\pi n}}}$$

### Q3
> [!INDICATION]
> La convergence uniforme de $(f_n)$ vers $f = 0$ sur $\mathbb{R}_+$ se teste sur $\sup_{\mathbb{R}_+}|f_n|$.

> [!INDICATION]
> D'après Q1, ce sup est le maximum $f_n(n)$ ; conclure avec l'équivalent de Q2.

#### Solution
(Question 1.c.) D'après Q1, $\sup_{t \in \mathbb{R}_+}|f_n(t) - f(t)| = f_n(n)$. D'après Q2, $f_n(n) \to 0$. Donc $\sup_{\mathbb{R}_+}|f_n - f| \to 0$ :

$$\boxed{(f_n) \text{ converge uniformément vers } f = 0 \text{ sur } \mathbb{R}_+}$$

> [!PIEGE]
> La convergence simple ne suffit pas : ici elle est triviale ($f_n(t) \to 0$ pour chaque $t$ fixé), c'est bien le sup qui compte.

### Q4
> [!INDICATION]
> Couper l'étude de la convergence en deux : au voisinage de $0^+$ (comparer à une puissance $t^x$) et en $+\infty$ (l'exponentielle l'emporte sur toute puissance).

#### Solution
(Question 2.a.) Soit $x \in \mathbb{R}$. En $0^+$ : $e^{-t}t^x \sim t^x$, intégrable ssi $x > -1$. En $+\infty$ : $t^x = O(e^{t/2})$ pour tout $x$, donc $e^{-t}t^x = O(e^{-t/2})$, intégrable. D'où :

$$\boxed{D = \left]-1, +\infty\right[ \quad\text{et}\quad \mathbb{R}_+ \subset D}$$

### Q5
> [!INDICATION]
> Même découpage qu'en Q4. En $0^+$, utiliser que $|\ln t|\,t^x$ reste intégrable pour $x \ge 0$ ; en $+\infty$, que $\ln t$ est négligeable devant $e^{t/2}$.

#### Solution
(Question 2.b.) Soit $x \in \mathbb{R}_+$. En $0^+$ : $|\ln t|e^{-t}t^x \le |\ln t|t^x$ et $\int_0^1 |\ln t|t^x dt$ converge pour $x \ge 0$ (pour $x=0$ : $\int_0^1|\ln t|dt = 1$). En $+\infty$ : $|\ln t|e^{-t}t^x = O(e^{-t/2})$. Donc :

$$\boxed{\int_0^{+\infty}(\ln t)e^{-t}t^x\,dt \text{ converge}}$$

### Q6
> [!INDICATION]
> Appliquer le théorème de dérivation sous le signe somme : il faut dominer $\left|\frac{\partial}{\partial x}(e^{-t}t^x)\right| = |\ln t|e^{-t}t^x$ sur tout segment $[a,b] \subset \mathbb{R}_+$, par une fonction intégrable indépendante de $x$.

> [!INDICATION]
> Sur $]0,1]$, minorer l'exposant $x \ge a$ ; sur $[1,+\infty[$, le majorer par $b$ ; conclure avec Q5.

#### Solution
(Question 2.c.) Posons $F(x) = \int_0^{+\infty} e^{-t}t^x\,dt$. Pour $x \in [a,b] \subset \mathbb{R}_+$ : si $0 < t \le 1$, $t^x \le t^a$ donc $|\ln t|e^{-t}t^x \le |\ln t|t^a$ (intégrable en 0, Q5) ; si $t \ge 1$, $t^x \le t^b$ donc $|\ln t|e^{-t}t^x \le |\ln t|e^{-t}t^b$ (intégrable en $+\infty$, Q5). La domination étant valable sur tout segment, $F$ est $C^1$ sur $\mathbb{R}_+$ :

$$\boxed{F \text{ est de classe } C^1 \text{ sur } \mathbb{R}_+,\quad F'(x) = \int_0^{+\infty}(\ln t)e^{-t}t^x\,dt}$$

> [!METHODE]
> Théorème-clé : continuité/dérivabilité d'une intégrale à paramètre = domination locale de la dérivée partielle par une fonction intégrable indépendante du paramètre.

### Q7
> [!INDICATION]
> $f_n(t) = e^{-t}t^n/n!$ rentre dans le cadre de la question 2.a : quel est l'exposant $x$ ?

#### Solution
(Question 2.d.) Pour $n \in \mathbb{N}$, $n \ge 0 > -1$, donc Q4 s'applique avec $x = n$ :

$$\boxed{\forall n \in \mathbb{N},\ \int_0^{+\infty} f_n(t)\,dt \text{ converge}}$$

### Q8
> [!INDICATION]
> Poser $I_n = \int_0^{+\infty} e^{-t}t^n dt$, calculer $I_0$, puis une intégration par parties avec $u = t^n$, $dv = e^{-t}dt$.

> [!INDICATION]
> La récurrence obtenue est $I_n = n I_{n-1}$ ; conclure.

#### Solution
(Question 2.e.) $I_0 = \int_0^{+\infty}e^{-t}dt = 1$. Pour $n \ge 1$, IPP :

$$I_n = \left[-e^{-t}t^n\right]_0^{+\infty} + n\int_0^{+\infty} e^{-t}t^{n-1}\,dt = n I_{n-1}$$

Par récurrence $I_n = n!$, donc :

$$\boxed{\int_0^{+\infty} f_n(t)\,dt = \frac{I_n}{n!} = 1}$$

> [!METHODE]
> $\int_0^{+\infty} e^{-t}t^n dt = n!$ (intégrale de Gamma en les entiers) : résultat à connaître, obtenu en une IPP.

### Q9
> [!INDICATION]
> Couper $\int_0^{+\infty} f_n = \int_0^x f_n + \int_x^{+\infty} f_n$ et utiliser Q8.

#### Solution
(Question 3.a.) Avec Q8 ($\int_0^{+\infty} f_n = 1$) :

$$H_n(x) = \frac{1}{n!}\int_x^{+\infty} e^{-t}t^n\,dt = 1 - \int_0^x f_n(t)\,dt$$

$$\boxed{H_n(x) = 1 - \int_0^x f_n(t)\,dt}$$

### Q10
> [!INDICATION]
> Réécrire $H_n$ avec la forme de Q9 et dériver avec le théorème fondamental du calcul.

#### Solution
(Question 3.b.) $H_n(x) = 1 - \frac{1}{n!}\int_0^x e^{-t}t^n\,dt$ ; le théorème fondamental du calcul donne :

$$\boxed{H_n'(x) = -\frac{e^{-x}x^n}{n!} = -f_n(x)}$$

et $H_n$ est $C^1$ sur $\mathbb{R}_+$.

### Q11
> [!INDICATION]
> En $0$ : utiliser la continuité de $H_n$ (Q10). En $+\infty$ : la convergence de l'intégrale $\int_0^{+\infty} e^{-t}t^n dt$ (Q7) force la queue à tendre vers 0.

#### Solution
(Question 3.c.)

$$\lim_{x\to0} H_n(x) = H_n(0) = 1 \qquad (\text{Q9 et Q8})$$

$$\lim_{x\to+\infty} H_n(x) = 0 \qquad (\text{convergence de l'intégrale, Q7})$$

### Q12
> [!INDICATION]
> Majorer $\int_0^x f_n$ par $x \sup_{[0,x]} f_n$, puis utiliser la convergence uniforme de $(f_n)$ vers 0 (Q3).

#### Solution
(Question 3.d.) Pour $x \in \mathbb{R}_+$ fixé, d'après Q9 :

$$0 \le \int_0^x f_n(t)\,dt \le x\sup_{[0,x]} f_n \le x\, f_n(n) \xrightarrow[n\to+\infty]{} 0$$

$$\boxed{\forall x \in \mathbb{R}_+,\ \lim_{n\to+\infty} H_n(x) = 1}$$

> [!PIEGE]
> On ne peut pas conclure $H_n(x) \to 1$ par convergence dominée terme à terme de $\int_0^{+\infty}$ : la limite des intégrales sur $\mathbb{R}_+$ n'est pas l'intégrale des limites (la masse fuit vers $+\infty$). C'est précisément le rôle de la convergence uniforme sur le segment $[0,x]$.

### Q13
> [!INDICATION]
> Sur chaque courbe, repérer l'abscisse du sommet et sa hauteur. D'après Q1, le sommet de $\mathcal{C}_{f_n}$ est en $t = n$, de hauteur $f_n(n)$.

> [!INDICATION]
> Calculer numériquement $f_1(1) = e^{-1}$ et $f_5(5) = 5^5 e^{-5}/5!$ pour identifier les deux courbes.

#### Solution
(Question 4.a.) La figure 1 est illisible dans l'extraction textuelle ; on raisonne sur les caractéristiques déductibles. D'après Q1, $\mathcal{C}_{f_n}$ admet un unique maximum en $t = n$, de hauteur $f_n(n) = e^{-n}n^n/n!$, avec $f_n(0) = 0$ pour $n \ge 1$ ; les hauteurs décroissent avec $n$ (Q2). Donc, parmi $C_a, \dots, C_e$ :

- $f_1$ est la courbe de sommet $(1, e^{-1})$, avec $e^{-1} \approx 0{,}37$ (le plus haut maximum) ;
- $f_5$ est la courbe de sommet $(5, 5^5 e^{-5}/5!)$, avec $5^5 e^{-5}/5! \approx 0{,}18$.

La correspondance aux lettres se lit sur la figure en repérant l'abscisse du sommet ($t=n$) puis sa hauteur $f_n(n)$.

### Q14
> [!INDICATION]
> Relire la figure à la lumière de Q1–Q3 (sommet en $t=n$, hauteur $\to 0$), de Q8 (aire constante 1) et de Q12 (fuite de la masse vers $+\infty$).

#### Solution
(Question 4.b.) Chaque courbe culmine en $t = n$ avec une hauteur $f_n(n) \to 0$ (Q2) : c'est la convergence uniforme vers 0 (Q3). La cloche se décale vers la droite tout en s'écrasant, alors que l'aire $\int_0^{+\infty} f_n = 1$ (Q8) reste constante : la masse fuit vers $+\infty$. C'est ce qui explique $H_n(x) \to 1$ pour $x$ fixé (Q12), la convergence simple de $\sum f_n$ vers 1 (Q15) et l'absence de convergence normale sur $\mathbb{R}_+$ (Q17).

### Q15
> [!INDICATION]
> Pour $t$ fixé, reconnaître dans $\sum_n f_n(t)$ la série entière de l'exponentielle multipliée par $e^{-t}$.

#### Solution
(Question 5.a.) Pour $t \in \mathbb{R}_+$ : $\sum_{n=0}^{+\infty} f_n(t) = e^{-t}\sum_{n=0}^{+\infty}\frac{t^n}{n!} = e^{-t}e^t = 1$ (série entière de rayon $+\infty$).

$$\boxed{\sum f_n \text{ converge simplement sur } \mathbb{R}_+,\ \text{de somme } 1}$$

### Q16
> [!INDICATION]
> Sur $[0,a]$, pour $n$ assez grand ($n \ge a$), $f_n$ est croissante (Q1) : le sup est donc $f_n(a)$.

> [!INDICATION]
> Conclure en invoquant la convergence de $\sum f_n(a)$ (Q15).

#### Solution
(Question 5.b.) Soit $a > 0$. Pour $n \ge a$ : $\sup_{[0,a]}|f_n| = f_n(a) = e^{-a}a^n/n!$, et $\sum_n f_n(a) = e^{-a}e^a = 1 < +\infty$ (Q15). Les termes $n < a$, en nombre fini, ne changent rien :

$$\boxed{\sum f_n \text{ converge normalement sur } [0,a]}$$

> [!METHODE]
> Sur un segment $[0,a]$, le sup de $f_n$ finit par être en $a$ (car le maximum de $f_n$ est en $n \to +\infty$) : c'est le réflexe « pour $n$ assez grand, $f_n$ est monotone sur le segment ».

### Q17
> [!INDICATION]
> Sur $\mathbb{R}_+$ tout entière, le sup de $f_n$ est son maximum $f_n(n)$ (Q1) ; utiliser l'équivalent de Q2.

> [!INDICATION]
> Reconnaître une série de Riemann divergente.

#### Solution
(Question 5.c.) $\sup_{\mathbb{R}_+}|f_n| = f_n(n) \sim \dfrac{1}{\sqrt{2\pi n}}$ (Q1, Q2), et $\sum_n n^{-1/2}$ diverge (Riemann, exposant $1/2 \le 1$). Donc $\sum_n \sup_{\mathbb{R}_+}|f_n| = +\infty$ :

$$\boxed{\sum f_n \text{ ne converge pas normalement sur } \mathbb{R}_+}$$

> [!PIEGE]
> Convergence simple sur $\mathbb{R}_+$ (Q15) et non-convergence normale (Q17) coexistent : la normale est une propriété « globale » (sup sur tout l'ensemble), la simple est ponctuelle.

#### Compléments de cours — Partie 1 (analyse)

**Convergence uniforme et normale.** $(f_n)$ converge uniformément vers $f$ sur $I$ si $\sup_{x\in I}|f_n(x)-f(x)| \to 0$. La série $\sum f_n$ converge normalement sur $I$ si $\sum_n \sup_I |f_n| < +\infty$ ; la convergence normale entraîne la convergence uniforme de la série (et la continuité de la somme). Ici, $\sup_{\mathbb{R}_+} f_n = f_n(n) \sim 1/\sqrt{2\pi n}$ : la série des sup diverge (Riemann $1/2$), d'où Q17, tandis que sur tout $[0,a]$ le sup finit par être $f_n(a)$ (Q16).

**Intégrales à paramètre.** Si $(t,x) \mapsto g(t,x)$ est continue et si $\partial_x g$ est dominée localement (sur tout segment en $x$) par une fonction intégrable en $t$, alors $x \mapsto \int g(t,x)dt$ est $C^1$ et on dérive sous le signe somme (Q6). L'hypothèse de domination locale est essentielle : c'est elle qui permet de conclure sur tout $\mathbb{R}_+$.

**La masse fuit vers $+\infty$.** $\int_0^{+\infty} f_n = 1$ (Q8) mais $\sup f_n \to 0$ (Q3) : la « cloche » de $f_n$ a son sommet en $t = n$ et s'étale en fuyant vers $+\infty$. Conséquence : pour $x$ fixé, $\int_0^x f_n \to 0$ donc $H_n(x) \to 1$ (Q12), et $\sum f_n$ converge simplement vers 1 sans converger normalement (Q15, Q17).

**Partie 2 — Probabilités.** $(X_n)_{n\ge1}$ iid, $X_n \sim \mathcal{P}(1)$ ; $S_n = \sum_{k=1}^n X_k$, $S_n^* = \frac{S_n-n}{\sqrt n}$. **Rappel de cours** : si $X \sim \mathcal{P}(\lambda)$, alors $X(\Omega) = \mathbb{N}$, $P(X=k) = e^{-\lambda}\frac{\lambda^k}{k!}$, $E(X) = V(X) = \lambda$. La somme de variables de Poisson indépendantes est Poisson de paramètre la somme des paramètres. La fonction génératrice d'une variable à valeurs dans $\mathbb{N}$ est $G_X(t) = E(t^X) = \sum_k P(X=k)t^k$. La formule de Taylor avec reste intégral à l'ordre $r$ : $f(b) = \sum_{k=0}^r f^{(k)}(a)\frac{(b-a)^k}{k!} + \int_a^b f^{(r+1)}(t)\frac{(b-t)^r}{r!}dt$. Le TCL affirme que $S_n^*$ converge en loi vers $\mathcal{N}(0,1)$.

### Q18
> [!INDICATION]
> Utiliser la stabilité de la loi de Poisson par somme de variables indépendantes.

#### Solution
(Question 1.a.) $S_n = X_1 + \dots + X_n$ avec $X_k$ iid $\sim \mathcal{P}(1)$ : $S_n \sim \mathcal{P}(n)$. Donc :

$$\boxed{E(S_n) = n, \qquad V(S_n) = n}$$

### Q19
> [!INDICATION]
> Linéarité de l'espérance ; pour la variance, indépendance des $X_k$ et $V(aX+b) = a^2 V(X)$.

#### Solution
(Question 1.b.)

$$E(S_n^*) = \frac{E(S_n)-n}{\sqrt n} = 0$$

$$V(S_n^*) = \frac{V(S_n)}{n} = 1$$

$$\boxed{E(S_n^*) = 0, \qquad V(S_n^*) = 1}$$

### Q20
> [!INDICATION]
> Traduire l'événement $\{S_n^* \le 0\}$ en événement sur $S_n$, en utilisant que $S_n$ est à valeurs dans $\mathbb{N}$.

> [!INDICATION]
> Sommer les $P(S_n = k) = e^{-n}n^k/k!$ pour $k = 0, \dots, n$.

#### Solution
(Question 1.c.) $S_n^* \le 0 \iff S_n \le n \iff S_n \in \{0,\dots,n\}$ (car $S_n(\Omega) = \mathbb{N}$) :

$$\boxed{P(S_n^*\le0) = e^{-n}\sum_{k=0}^n \frac{n^k}{k!}}$$

### Q21
> [!INDICATION]
> Appliquer la formule de Taylor avec reste intégral donnée dans l'énoncé à $f = \exp$, avec $a=0$, $b=n$, à l'ordre $r=n$ (toutes les dérivées de exp valent exp).

> [!INDICATION]
> Dans le reste intégral, faire le changement de variable $u = n - t$ pour faire apparaître $e^{n-t}t^n$.

#### Solution
(Question 2.) Taylor pour $f = \exp$ en $a=0$, $b=n$, ordre $r=n$ :

$$e^n = \sum_{k=0}^n \frac{n^k}{k!} + \int_0^n e^t\frac{(n-t)^n}{n!}\,dt$$

Avec $u = n-t$ dans le reste : $\int_0^n e^t(n-t)^n/n!\,dt = \int_0^n e^{n-u}u^n/n!\,du$. Donc :

$$\boxed{e^n = \sum_{k=0}^n \frac{n^k}{k!} + \int_0^n e^{n-t}\frac{t^n}{n!}\,dt}$$

> [!METHODE]
> La formule de Taylor avec reste intégral appliquée à exp entre 0 et $n$ relie la somme partielle de $e^n$ à une intégrale « de la forme $f_{n+1}$ » : c'est le pont entre analyse (partie 1) et probabilités (partie 2).

### Q22
> [!INDICATION]
> Partir de Q20, remplacer $\sum_{k=0}^n n^k/k!$ grâce à l'identité de Q21, et faire apparaître $e^{-t}t^n/n!$.

> [!INDICATION]
> Reconnaître $H_n(n)$ en utilisant Q8 ($\int_0^{+\infty} f_n = 1$) et Q9.

#### Solution
(Question 3.a.) D'après Q20 et Q21 :

$$P(S_n^*\le0) = e^{-n}\sum_{k=0}^n\frac{n^k}{k!} = e^{-n}\left(e^n - \int_0^n e^{n-t}\frac{t^n}{n!}dt\right) = 1 - \int_0^n e^{-t}\frac{t^n}{n!}dt$$

$$= \frac{1}{n!}\int_n^{+\infty} e^{-t}t^n\,dt = H_n(n) \qquad (\text{Q8, Q9})$$

$$\boxed{P(S_n^*\le0) = H_n(n) = \frac{1}{n!}\int_n^{+\infty} e^{-t}t^n\,dt}$$

### Q23
> [!INDICATION]
> Écrire la différence avec $H_n(n)$ et $H_{n+1}(n+1)$ (Q22) ; faire une IPP sur $\int_n^{+\infty} e^{-t}t^{n+1}dt$ pour relier $H_{n+1}(n)$ à $H_n(n)$.

> [!INDICATION]
> Exprimer $H_{n+1}(n) - H_{n+1}(n+1)$ comme l'intégrale sur $[n, n+1]$.

#### Solution
(Question 3.b.) IPP : $\int_n^{+\infty} e^{-t}t^{n+1}dt = e^{-n}n^{n+1} + (n+1)\int_n^{+\infty}e^{-t}t^n dt$, donc en divisant par $(n+1)!$ :

$$H_{n+1}(n) = \frac{e^{-n}n^{n+1}}{(n+1)!} + H_n(n)$$

De plus $H_{n+1}(n) - H_{n+1}(n+1) = \frac{1}{(n+1)!}\int_n^{n+1} e^{-t}t^{n+1}dt$. En combinant (Q22) :

$$\boxed{P(S_n^*\le0) - P(S_{n+1}^*\le0) = \int_n^{n+1}\frac{e^{-t}t^{n+1}}{(n+1)!}dt - \frac{e^{-n}n^{n+1}}{(n+1)!}}$$

### Q24
> [!INDICATION]
> Montrer que la différence de Q23 est positive : sur $[n,n+1]$, que vaut le signe de $f_{n+1}'$ ?

> [!INDICATION]
> Conclure (suite décroissante minorée) ; pour la limite $< 1$, évaluer le premier terme $P(S_1^* \le 0)$.

#### Solution
(Question 3.c.) Sur $[n, n+1]$, $f_{n+1}$ est croissante (Q1 : son maximum est en $n+1$), donc $\int_n^{n+1}f_{n+1} \ge f_{n+1}(n)$. D'après Q23, la différence est $\ge 0$ : la suite est décroissante. Minorée par 0, elle converge vers $\ell \ge 0$. Enfin $P(S_1^*\le0) = P(X_1 \le 1) = 2e^{-1} < 1$, donc $\ell < 1$ :

$$\boxed{\ell \in [0,1[}$$

> [!METHODE]
> Pour montrer qu'une différence de probabilités est positive, revenir à une intégrale de $f_{n+1}$ sur $[n,n+1]$ et utiliser la monotonie de $f_{n+1}$ là-bas.

### Q25
> [!INDICATION]
> Méthode numérique : évaluer $e^{-n}\sum_{k=0}^n n^k/k!$ (ou $H_n(n)$) pour $n$ grand, avec un outil de calcul.

> [!INDICATION]
> Méthode probabiliste : appliquer le théorème central limite à $S_n^*$ et évaluer la fonction de répartition de $\mathcal{N}(0,1)$ en 0.

#### Solution
(Question 3.d.) **Numérique** : on calcule $P(S_n^*\le0)$ pour $n = 10, 50, 100, 500, \dots$ et on observe la convergence vers $\approx 0{,}5$. Avantages : concret, met en évidence la limite. Inconvénients : convergence lente (erreur en $O(1/\sqrt n)$), instabilité numérique pour les grands $n$ (sommes de termes énormes), et surtout aucune preuve. **Probabiliste** : le TCL donne $S_n^* \xrightarrow{\mathcal{L}} \mathcal{N}(0,1)$ ; comme $\{0\}$ est négligeable pour la loi normale, $P(S_n^*\le0) \to \Phi(0) = \frac12$. Avantage : preuve rigoureuse de $\ell = 1/2$. Inconvénient : pas de vitesse de convergence (Q28 en donne une version élémentaire).

$$\boxed{\text{Conjecture } \ell = \frac12 \text{ (obtenue numériquement et prouvée par le TCL)}}$$

### Q26
> [!INDICATION]
> $S_n \sim \mathcal{P}(n)$ : écrire $G_{S_n}(t) = \sum_k e^{-n}\frac{n^k}{k!}t^k$ et reconnaître la série de $e^{nt}$.

#### Solution
(Question 4.a.)

$$G_{S_n}(t) = \sum_{k=0}^{+\infty} e^{-n}\frac{(nt)^k}{k!} = e^{-n}e^{nt}$$

$$\boxed{G_{S_n}(t) = e^{n(t-1)}}$$

### Q27
> [!INDICATION]
> Écrire $t^{S_n^*}$ en fonction de $t^{S_n}$ : $S_n^* = (S_n-n)/\sqrt n$, donc $t^{S_n^*} = t^{-\sqrt n}\,(t^{1/\sqrt n})^{S_n}$.

#### Solution
(Question 4.b.) Pour $t > 0$ : $E(t^{S_n^*}) = t^{-\sqrt n} E\big((t^{1/\sqrt n})^{S_n}\big) = t^{-\sqrt n} G_{S_n}(t^{1/\sqrt n})$, la fonction génératrice étant définie en tout réel positif :

$$\boxed{E(t^{S_n^*}) = \frac{1}{t^{\sqrt n}} G_{S_n}\!\left(t^{1/\sqrt n}\right)}$$

### Q28
> [!INDICATION]
> Avec Q26 et Q27, passer au logarithme : $\ln E(t^{S_n^*}) = -\sqrt n\ln t + n(t^{1/\sqrt n}-1)$.

> [!INDICATION]
> Développer $t^{1/\sqrt n} = \exp(\ln t/\sqrt n)$ à l'ordre 2 en $1/\sqrt n$ ; les termes en $\sqrt n\ln t$ se compensent.

#### Solution
(Question 4.c.) $t^{1/\sqrt n} = 1 + \frac{\ln t}{\sqrt n} + \frac{(\ln t)^2}{2n} + o(1/n)$, donc $n(t^{1/\sqrt n}-1) = \sqrt n\ln t + \frac{(\ln t)^2}{2} + o(1)$, d'où :

$$\ln E(t^{S_n^*}) \to \frac{(\ln t)^2}{2}$$

$$\boxed{\lim_{n\to+\infty} E(t^{S_n^*}) = e^{(\ln t)^2/2}}$$

> [!METHODE]
> $e^{s^2/2}$ avec $s = \ln t$ est la transformée de Laplace de $\mathcal{N}(0,1)$ en $s$ : la convergence des fonctions génératrices (ici, pour $t>0$) redonne le TCL — c'est la « preuve par les fonctions génératrices » de Q25.

#### Compléments de cours — Partie 2 (probabilités)

**Loi de Poisson.** $X \sim \mathcal{P}(\lambda)$ : $P(X=k) = e^{-\lambda}\lambda^k/k!$, $E(X)=V(X)=\lambda$. Stabilité : la somme de Poisson indépendantes est Poisson. Ici $S_n \sim \mathcal{P}(n)$, d'où $E(S_n)=V(S_n)=n$ et $E(S_n^*)=0$, $V(S_n^*)=1$ (Q18–Q19).

**Formule de Bernstein.** $P(S_n \le n) = e^{-n}\sum_{k=0}^n n^k/k! = H_n(n)$ (Q20, Q22). L'identité de Taylor pour exp entre 0 et $n$ (Q21) exprime le reste $\sum_{k>n}$ comme $e^n H_n(n)$ : la probabilité que la Poisson dépasse sa moyenne. La suite de ces probabilités est décroissante (Q24, car $f_{n+1}$ croît sur $[n,n+1]$) et tend vers $\ell$ ; le TCL donne $\ell = \Phi(0) = 1/2$ (Q25, Q28).

**Fonctions génératrices.** Pour $X$ à valeurs dans $\mathbb{N}$, $G_X(t) = E(t^X)$. Ici $G_{S_n}(t) = e^{n(t-1)}$ (Q26) et $E(t^{S_n^*}) = t^{-\sqrt n}G_{S_n}(t^{1/\sqrt n}) \to e^{(\ln t)^2/2}$ (Q27–Q28), limite qui caractérise la loi $\mathcal{N}(0,1)$ via sa transformée de Laplace $s \mapsto e^{s^2/2}$.

## Problème 2 — Algèbre : matrices binaires, matrices de Hadamard, spectre

**Rappel de cours.** Produit scalaire canonique sur $\mathcal{M}_{n,1}(\mathbb{R})$ : $\langle X,Y\rangle = X^T Y$ ; la $j$-ième colonne $C_j(A)$ a pour norme $\sqrt{\sum_i A_{i,j}^2}$. Une matrice $U$ est orthogonale si $U^T U = I_n$ (ses colonnes forment une base orthonormée). Opérations élémentaires sur les lignes et déterminant : échanger deux lignes change le signe ; multiplier une ligne par $\lambda$ multiplie le déterminant par $\lambda$ ; ajouter à une ligne un multiple d'une autre ne change pas le déterminant. Théorème spectral : toute matrice symétrique réelle est diagonalisable dans une base orthonormée. Pour une valeur propre $\lambda$ : il existe $x \ne 0$ avec $Ax = \lambda x$.

### Q29
> [!INDICATION]
> En dimension 2, la matrice de Hadamard classique convient pour $H_2$ ; pour $B_2 \setminus G_2$, prendre une matrice à coefficients $\pm1$ de rang $< 2$.

#### Solution
(Question 1.)

$$A_2 = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \in H_2 \qquad \tilde A_2 = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} \in B_2 \setminus G_2$$

($A_2^T A_2 = 2I_2$ ; $\det \tilde A_2 = 0$.)

### Q30
> [!INDICATION]
> $B_3$ : vérifier les coefficients. $H_3$ : tester l'orthogonalité des colonnes (produit scalaire $C_1 \cdot C_2$). $G_3$ : calculer le déterminant.

#### Solution
(Question 2.) $A_3 \in B_3$ (coefficients tous dans $\{-1,1\}$). $\langle C_1, C_2\rangle = -1+1+1 = 1 \ne 0$ : $A_3 \notin H_3$. Développement suivant la première ligne : $\det A_3 = 1(1+1) + 1(1+1) + (-1)(0) = 4 \ne 0$ :

$$\boxed{A_3 \in B_3 \cap G_3, \ A_3 \notin H_3}$$

### Q31
> [!INDICATION]
> Calculer les normes des colonnes de $A_4$ et leurs produits scalaires deux à deux ; conclure sur $A_4^T A_4$.

#### Solution
(Question 3.a.) Colonnes $C_1 = (1,1,-1,-1)^T$, $C_2 = (1,1,1,1)^T$, $C_3 = (-1,1,-1,1)^T$, $C_4 = (-1,1,1,-1)^T$ : $\|C_j\|^2 = 4$ et $\langle C_j, C_k\rangle = 0$ pour $j \ne k$ (vérifier les six produits scalaires, tous nuls). Donc $A_4^T A_4 = 4I_4$ :

$$\boxed{A_4 \in H_4}$$

### Q32
> [!INDICATION]
> $S = \frac12 A_4$ : montrer que $S$ est symétrique et que $S^2 = I_4$ (utiliser Q31).

> [!INDICATION]
> Une matrice symétrique de carré $I$ est une symétrie orthogonale, de spectre dans $\{-1,1\}$ ; la trace tranche pour savoir si les deux valeurs sont présentes.

#### Solution
(Question 3.b.) $A_4^T = A_4$, donc $S^T = S$, et $S^2 = \frac14 A_4^T A_4 = I_4$ (Q31). $\phi$ est donc une symétrie orthogonale, $\operatorname{Sp}(S) \subset \{-1,1\}$. Comme $\operatorname{tr}S = \frac12(1+1-1-1) = 0$ et $S \ne \pm I_4$ :

$$\boxed{\operatorname{Sp}(S) = \{-1, 1\}}$$

### Q33
> [!INDICATION]
> $A_4 = 2S$ avec $S$ symétrique réelle : appliquer le théorème spectral, puis mettre à l'échelle le spectre.

#### Solution
(Question 3.c.) $S$ symétrique réelle est diagonalisable, donc $A_4 = 2S$ aussi, et $\operatorname{Sp}(A_4) = 2\operatorname{Sp}(S)$ :

$$\boxed{A_4 \text{ diagonalisable, } \operatorname{Sp}(A_4) = \{-2, 2\}}$$

### Q34
> [!INDICATION]
> Diagonaliser la matrice symétrique $A_4$ : résoudre $(A_4 - 2I)X = 0$ et $(A_4 + 2I)X = 0$, orthonormaliser (Gram–Schmidt), former $P$ et $D$.

#### Solution
(Question 3.d.) Méthode : $E_2 = \operatorname{Vect}((1,1,0,0),(0,2,1,1))$, $E_{-2} = \operatorname{Vect}((1,-1,0,2),(0,0,1,-1))$ ; après orthonormalisation :

$$P = \begin{pmatrix} \frac{1}{\sqrt2} & -\frac12 & \frac{1}{\sqrt6} & \frac{1}{2\sqrt3} \\[4pt] \frac{1}{\sqrt2} & \frac12 & -\frac{1}{\sqrt6} & -\frac{1}{2\sqrt3} \\[4pt] 0 & \frac12 & 0 & \frac{3}{2\sqrt3} \\[4pt] 0 & \frac12 & \frac{2}{\sqrt6} & -\frac{1}{2\sqrt3} \end{pmatrix}, \qquad D = \operatorname{diag}(2,2,-2,-2)$$

$P$ orthogonale et $A_4 = P D P^T = P D P^{-1}$.

> [!METHODE]
> Pour $A = PDP^{-1}$ avec $P$ orthogonale : diagonaliser la matrice *symétrique* (toujours diagonalisable, base orthonormée de vecteurs propres).

### Q35
> [!INDICATION]
> $H_n \subset G_n$ : prendre le déterminant de $A^T A = nI_n$. $G_n \subset B_n$ : définition. Cardinal de $B_n$ : compter les choix de chaque coefficient.

#### Solution
(Question 4.) Si $A \in H_n$ : $\det(A)^2 = \det(nI_n) = n^n \ne 0$, donc $A \in G_n$. $G_n \subset B_n$ par définition. Chaque coefficient de $A \in B_n$ a 2 choix, indépendamment : 

$$\boxed{H_n \subset G_n \subset B_n, \qquad |B_n| = 2^{n^2}}$$

### Q36
> [!INDICATION]
> Lire $A^T A = nI_n$ coefficient par coefficient : que dit le coefficient $(j,k)$ ?

> [!INDICATION]
> Relier « colonnes orthogonales de norme $\sqrt n$ » à l'orthogonalité de $\frac{1}{\sqrt n}A$.

#### Solution
(Question 5.) i) $\Leftrightarrow$ ii) : $A^TA = nI_n$ signifie $\langle C_j, C_k\rangle = n\delta_{j,k}$ ; comme $\|C_j\|^2 = n$ (coefficients $\pm1$), la famille $(C_j)$ est orthogonale. ii) $\Leftrightarrow$ iii) : $\left(\frac{1}{\sqrt n}A\right)^T\left(\frac{1}{\sqrt n}A\right) = \frac1n A^TA = I_n$ ssi $A^TA = nI_n$. Les trois propositions sont équivalentes.

> [!METHODE]
> Pour une matrice à coefficients $\pm1$, la norme de chaque colonne est toujours $\sqrt n$ : « $A \in H_n$ » ne demande donc que l'orthogonalité deux à deux des colonnes.

### Q37
> [!INDICATION]
> Décomposer l'opération $L_i \leftarrow A_{1,1}L_i - A_{i,1}L_1$ en deux opérations élémentaires et appliquer les règles du déterminant.

#### Solution
(Question 6.a.) $L_i \leftarrow A_{1,1}L_i$ multiplie le déterminant par $A_{1,1}$ ; $L_i \leftarrow L_i - A_{i,1}L_1$ ne le change pas. Pour $i = 2,\dots,n$ (soit $n-1$ lignes) :

$$\det(\tilde A) = A_{1,1}^{\,n-1}\det(A)$$

et comme $A_{1,1} = \pm1$ : $|\det A| = |\det\tilde A|$.

### Q38
> [!INDICATION]
> Calculer les coefficients de $L_i(\tilde A)$ : premier coefficient (nul) et suivants (différence de deux produits de $\pm1$).

> [!INDICATION]
> Développer $\det \tilde A$ suivant la première colonne pour en déduire l'inversibilité de $B$.

#### Solution
(Question 6.b.) Pour $i \ge 2$ : premier coefficient de $L_i(\tilde A)$ nul ; pour $j \ge 2$, coefficient $= A_{1,1}A_{i,j} - A_{i,1}A_{1,j} \in \{-2,0,2\}$. Donc $\tilde A$ a la forme par blocs annoncée, avec $B \in \mathcal{M}_{n-1}(\mathbb{R})$ à coefficients dans $\{-2,0,2\}$. Développement suivant la première colonne : $\det\tilde A = A_{1,1}\det B$, d'où $\det B = A_{1,1}^{\,n-2}\det A \ne 0$ : $B$ inversible.

### Q39
> [!INDICATION]
> Combiner Q37 et Q38 pour exprimer $\det A$ en fonction de $\det B$.

> [!INDICATION]
> Mettre en facteur 2 dans chaque ligne (ou colonne) de $B$ : $B = 2B'$ avec $B'$ à coefficients entiers.

#### Solution
(Question 6.c.) $\det A = A_{1,1}^{\,n-1}\det\tilde A = A_{1,1}^{\,n}\det B$. Comme $B = 2B'$, $B' \in \mathcal{M}_{n-1}(\mathbb{Z})$ : $\det B = 2^{n-1}\det B'$. Donc $\det A = \pm 2^{n-1}\det B'$ :

$$\boxed{\det A \text{ multiple de } 2^{n-1}}$$

> [!PIEGE]
> Ne pas oublier que $A_{1,1} = \pm1$, donc $A_{1,1}^{\,n}$ est aussi $\pm1$ : le signe ne change pas la divisibilité.

### Q40
> [!INDICATION]
> Si $A \in H_n$, que vaut $\det(A^TA) = \det(nI_n)$ ? En déduire $|\det A|$.

> [!INDICATION]
> Égaler $n^{n/2}$ à $2^{n-1}|k|$ (Q39) et raisonner sur la valuation 2-adique de $n$ (cas $n$ impair, puis $v_2(n) = 1$).

#### Solution
(Question 6.d.) $A \in H_n \Rightarrow \det(A)^2 = n^n \Rightarrow |\det A| = n^{n/2}$ (Q35). Avec Q39 : $n^{n/2} = 2^{n-1}|k|$, $k \in \mathbb{Z}$. Si $n$ est impair, $n^{n/2}$ est impair (entier) — contradiction avec le membre de droite pair. Si $v_2(n) = 1$, alors $v_2(n^{n/2}) = n/2 \ge n-1$ impose $n \le 2$, exclu ($n \ge 3$). Donc $v_2(n) \ge 2$ :

$$\boxed{|\det A| = n^{n/2} \text{ et } 4 \mid n}$$

> [!METHODE]
> Argument de valuation 2-adique : écrire $n = 2^\alpha m$ ($m$ impair), comparer $v_2(n^{n/2}) = \alpha n/2$ et $v_2(2^{n-1}|k|) \ge n-1$ ; il vient $\alpha \ge 2 - 2/n > 1$ pour $n \ge 3$.

### Q41
> [!INDICATION]
> Linéarité de $\tau_r$ ; que vaut $\tau_r \circ \tau_r$ ?

#### Solution
(Question 7.a.) $\tau_r$ échange les deux premières coordonnées : elle est linéaire et $\tau_r \circ \tau_r = \operatorname{id}$, donc bijective :

$$\boxed{\tau_r \in \operatorname{GL}(\mathbb{R}^r), \ \tau_r^{-1} = \tau_r}$$

### Q42
> [!INDICATION]
> Écrire les images des vecteurs de la base canonique de $\mathbb{R}^r$.

#### Solution
(Question 7.b.) $\tau_r(e_1) = e_2$, $\tau_r(e_2) = e_1$, $\tau_r(e_j) = e_j$ ($j \ge 3$) :

$$T_r = \begin{pmatrix} 0 & 1 & 0 & \cdots & 0 \\ 1 & 0 & 0 & \cdots & 0 \\ 0 & 0 & 1 & \ddots & \vdots \\ \vdots & \vdots & \ddots & \ddots & 0 \\ 0 & 0 & \cdots & 0 & 1 \end{pmatrix}$$

($\det T_r = -1$ : c'est une transposition.)

### Q43
> [!INDICATION]
> Écrire explicitement les lignes de $A$ : $2T_r$ échange les colonnes 2 et 3 du bloc, donc $L_2(A) = (0,0,2,0,\dots,0)$, $L_3(A) = (0,2,0,\dots,0)$, $L_i(A) = 2e_i$ pour $i \ge 4$.

> [!INDICATION]
> Après $L_i \leftarrow L_1 - L_i$ : les coefficients de $\tilde A$ sont $\pm1$ ; le déterminant est conservé et se calcule par développement suivant la première colonne.

#### Solution
(Question 7.c.) $L_1(A) = (1,\dots,1)$ ; pour $i \ge 2$, $L_i(\tilde A) = L_1(A) - L_i(A)$ a pour coefficients $1$ ou $-1$, donc $\tilde A \in B_n$. Les opérations $L_i \leftarrow L_1 - L_i$ ne changent pas le déterminant, donc :

$$\det \tilde A = \det A = \det(2T_r) = 2^{n-1}\det T_r = -2^{n-1} \ne 0$$

$$\boxed{\tilde A \in G_n}$$

> [!METHODE]
> Construction d'une matrice binaire inversible à tout ordre $n \ge 4$ : première ligne de 1, puis pivot « à la Gauss » adapté. Le déterminant vaut $\pm 2^{n-1}$, cohérent avec Q39.

### Q44
> [!INDICATION]
> Reprendre la matrice $\tilde A$ de Q43 avec $n = 6$ ; vérifier $\det \ne 0$ (donc $G_6$) et un produit scalaire de colonnes non nul (donc pas $H_6$).

#### Solution
(Question 8.)

$$A = \begin{pmatrix} 1 & 1 & 1 & 1 & 1 & 1 \\ 1 & 1 & -1 & 1 & 1 & 1 \\ 1 & -1 & 1 & 1 & 1 & 1 \\ 1 & 1 & 1 & -1 & 1 & 1 \\ 1 & 1 & 1 & 1 & -1 & 1 \\ 1 & 1 & 1 & 1 & 1 & -1 \end{pmatrix} \in G_6 \setminus H_6$$

($\det A = -2^5 = -32 \ne 0$ ; $\langle C_1, C_2\rangle = 4 \ne 0$.)

### Q45
> [!INDICATION]
> $\lambda \in \operatorname{Sp}(A)$ : il existe un vecteur propre non nul $x \in \mathbb{C}^n$ tel que $Ax = \lambda x$, ce qui se lit ligne par ligne.

> [!INDICATION]
> Pour ii), choisir $k$ réalisant le maximum des $|x_j|$.

#### Solution
(Question 9.a.) Il existe $x = (x_1,\dots,x_n)^T \in \mathbb{C}^n \setminus \{0\}$ tel que $Ax = \lambda x$, soit i). Pour ii), on prend $k$ tel que $|x_k| = \max_j |x_j| > 0$ : alors $x_k \ne 0$ et $|x_j| \le |x_k|$ pour tout $j$.

### Q46
> [!INDICATION]
> Partir de la ligne $k$ de $Ax = \lambda x$ : $\lambda x_k = \sum_j A_{k,j}x_j$, et majorer avec l'inégalité triangulaire.

> [!INDICATION]
> Utiliser $|A_{k,j}| = 1$ et ii) ($|x_j| \le |x_k|$), puis simplifier par $|x_k| \ne 0$.

#### Solution
(Question 9.b.)

$$|\lambda|\,|x_k| \le \sum_{j=1}^n |A_{k,j}|\,|x_j| \le \sum_{j=1}^n |x_k| = n|x_k|$$

$$\boxed{|\lambda| \le n}$$

> [!METHODE]
> Majoration spectrale classique : choisir la ligne d'indice du max des $|x_j|$ (« ligne dominante »), sommer en valeur absolue.

### Q47
> [!INDICATION]
> Q46 donne la majoration par $n$. Pour l'égalité, exhiber une matrice de $B_n$ ayant $n$ comme valeur propre.

> [!INDICATION]
> Penser à la matrice $J_n$ de tous les 1 et à son vecteur propre $(1,\dots,1)^T$.

#### Solution
(Question 9.c.) Q46 donne $\sup \le n$. La matrice $J_n$ (tous coefficients 1) est dans $B_n$ et $J_n(1,\dots,1)^T = n(1,\dots,1)^T$ : $n \in \operatorname{Sp}(J_n)$. Donc :

$$\boxed{\sup\{|\lambda| : \lambda \in \operatorname{Sp}(A), A \in B_n\} = n}$$

#### Compléments de cours — Problème 2 (algèbre)

**Matrices de Hadamard.** $A \in H_n \iff A^TA = nI_n \iff$ colonnes orthogonales deux à deux (elles ont automatiquement pour norme $\sqrt n$ puisque les coefficients sont $\pm1$) $\iff \frac{1}{\sqrt n}A$ orthogonale (Q36). Alors $|\det A| = n^{n/2}$ (Q35, Q40) et $\det A$ est multiple de $2^{n-1}$ (Q39), ce qui impose $4 \mid n$ pour $n \ge 3$ (Q40) : condition nécessaire d'existence d'une matrice de Hadamard d'ordre $n$.

**Le pivot adapté (Q37–Q39).** Sur $A \in B_n$, les opérations $L_i \leftarrow A_{1,1}L_i - A_{i,1}L_1$ ($i \ge 2$) créent des zéros sous le premier pivot tout en gardant des coefficients dans $\{-2,0,2\}$ ; le déterminant est multiplié par $A_{1,1}^{\,n-1} = \pm1$, et le bloc $B$ vaut $2^{n-1}$ fois un déterminant entier : $\det A$ est multiple de $2^{n-1}$.

**Construction en tout ordre (Q41–Q43).** $\tau_r$ échange deux coordonnées : automorphisme d'inverse elle-même, matrice $T_r = I_r$ avec deux colonnes échangées, $\det T_r = -1$. La matrice $A = \begin{pmatrix} 1 & \cdots & 1 \\ 0 & & \\ \vdots & & 2T_r \\ 0 & & \end{pmatrix}$ devient, après $L_i \leftarrow L_1 - L_i$, une matrice à coefficients $\pm1$ de déterminant $-2^{n-1}$ : élément de $G_n$ pour tout $n \ge 4$ (Q43), exemple explicite en $n=6$ non dans $H_6$ (Q44).

**Spectre des matrices binaires (Q45–Q47).** Pour $Ax = \lambda x$ avec $x \ne 0$, choisir $k$ tel que $|x_k| = \max_j |x_j| > 0$ ; la ligne $k$ donne $|\lambda||x_k| \le \sum_j |x_j| \le n|x_k|$, d'où $|\lambda| \le n$. La borne est atteinte par $J_n$ (valeur propre $n$), donc le sup vaut exactement $n$.

## Bilan

**Méthodes à retenir.**

- **Analyse (problème 1, partie 1)** : dériver $e^{-t}t^n$ en factorisant par $t^{n-1}$ (Q1) ; Stirling pour l'équivalent du maximum (Q2) ; convergence uniforme = sup du module $\to 0$ (Q3) ; intégrales à paramètre avec domination locale (Q4–Q6) ; $\int_0^{+\infty} e^{-t}t^n dt = n!$ par IPP (Q8) ; convergence simple de $\sum f_n = 1$ (Q15), normale sur $[0,a]$ via sup $= f_n(a)$ (Q16), pas normale sur $\mathbb{R}_+$ via sup $= f_n(n) \sim n^{-1/2}$ (Q17) ; la masse fuit vers $+\infty$ donc $H_n(x) \to 1$ (Q12).
- **Probabilités (problème 1, partie 2)** : Poisson stable par somme (Q18), $E(S_n^*)=0$, $V(S_n^*)=1$ (Q19) ; formule de Bernstein $P(S_n^*\le0) = e^{-n}\sum_{k=0}^n n^k/k! = H_n(n)$ par Taylor reste intégral sur exp (Q20–Q22) ; décroissance vers $\ell \in [0,1[$ (Q23–Q24), conjecture $\ell = 1/2$ par calcul direct et TCL (Q25) ; fonctions génératrices $G_{S_n}(t) = e^{n(t-1)}$, $E(t^{S_n^*}) \to e^{(\ln t)^2/2}$ (Q26–Q28).
- **Algèbre (problème 2)** : $H_n \subset G_n \subset B_n$, $|B_n| = 2^{n^2}$ (Q35) ; Hadamard $\iff$ colonnes orthogonales $\iff \frac{1}{\sqrt n}A$ orthogonale (Q36) ; pivot adapté $\Rightarrow 2^{n-1} \mid \det A$ (Q37–Q39) ; si $A \in H_n$, $|\det A| = n^{n/2}$ et $4 \mid n$ (Q40) ; construction de $G_n$ pour tout $n \ge 4$ (Q41–Q43) ; spectre : $|\lambda| \le n$, atteint par $J_n$ (Q45–Q47).

**Pré-requis à revoir** : formule de Stirling, convergences simple/uniforme/normale, théorèmes d'intégration à paramètre, IPP et séries entières, loi de Poisson et stabilité, formule de Taylor avec reste intégral, fonctions génératrices et TCL, déterminant et opérations sur les lignes, matrices orthogonales et théorème spectral, vecteurs propres.

**Questions classiques transposables à d'autres sujets** : Q2 (Stirling sur un max de fonction), Q3 (convergence uniforme par le sup), Q8 ($\Gamma$ aux entiers), Q12 (limite sous le signe somme avec convergence uniforme sur les segments), Q16–Q17 (normale sur les segments, pas sur $\mathbb{R}_+$), Q21–Q22 (Taylor reste intégral = formule de Bernstein), Q26–Q28 (fonction génératrice centrée réduite), Q37–Q40 (pivot de Gauss et divisibilité du déterminant, Hadamard $4 \mid n$), Q46–Q47 (majoration spectrale par la somme des modules sur une ligne dominante).

**Limites** : la figure 1 étant illisible dans l'extraction textuelle, Q13 (4.a) fournit la méthode (sommet en $t=n$, hauteur $f_n(n)$, valeurs $e^{-1} \approx 0{,}37$ et $5^5e^{-5}/5! \approx 0{,}18$) sans affirmer la correspondance aux lettres $C_a$–$C_e$ ; la revue détaille cette limite.
