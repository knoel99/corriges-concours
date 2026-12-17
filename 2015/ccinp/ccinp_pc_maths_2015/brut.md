# CCINP PC — Maths 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière PC, session 2015 (durée 4 h, calculatrices interdites). Le sujet comporte **deux problèmes indépendants**.

- **Problème 1 — Analyse et probabilités.** On étudie la suite de fonctions $f_n(t) = \dfrac{e^{-t} t^n}{n!}$ sur $\mathbb{R}_+$ : variations, maximum, équivalence via Stirling, convergence uniforme vers la fonction nulle (partie 1, questions 1 à 5), intégrales de type Gamma et fonction $H_n$ (questions 2–3), convergence simple/normale de la série $\sum f_n$ (question 5). La partie 2 donne une interprétation probabiliste : pour $(X_n)_{n\ge1}$ iid de loi de Poisson de paramètre 1 et $S_n = X_1 + \dots + X_n$, on établit la formule de Bernstein $P(S_n^* \le 0) = e^{-n}\sum_{k=0}^n n^k/k!$ grâce à la formule de Taylor avec reste intégral, on montre que cette probabilité décroît vers une limite $\ell \in [0,1[$, et les fonctions génératrices conduisent à la valeur $\ell = 1/2$ (théorème central limite).
- **Problème 2 — Algèbre.** Matrices à coefficients dans $\{-1,1\}$ (matrices « binaires ») : exemples en dimensions 2, 3, 4 ; inclusions $H_n \subset G_n \subset B_n$ et $|B_n| = 2^{n^2}$ ; équivalence $A \in H_n \iff$ colonnes orthogonales $\iff \frac{1}{\sqrt n}A$ orthogonale ; transformation de Gauss adaptée montrant que $\det A$ est un multiple de $2^{n-1}$, d'où $|\det A| = n^{n/2}$ et $4 \mid n$ pour une matrice de Hadamard d'ordre $n \ge 3$ ; construction explicite d'une matrice de $G_n$ pour tout $n \ge 4$ ; majoration spectrale $|\lambda| \le n$.

Notions mobilisées : formule de Stirling, convergence uniforme et normale, intégrales dépendant d'un paramètre, intégration par parties, série entière de l'exponentielle, loi de Poisson et stabilité par somme, formule de Taylor avec reste intégral, fonctions génératrices, produit scalaire canonique sur $\mathcal{M}_{n,1}(\mathbb{R})$, matrices orthogonales, déterminant et opérations sur les lignes, valeurs propres.

**Limite de la source** : la figure 1 (famille de courbes $C_a, \dots, C_e$) est illisible dans l'extraction textuelle du sujet ; la question 4.a est traitée par la méthode et les caractéristiques déductibles (position et hauteur du maximum), sans inventer de correspondance aux lettres.

## Problème 1 — Analyse et probabilités

**Partie 1 — Analyse.** On pose $f(t) = 0$ et $f_n(t) = \dfrac{e^{-t}t^n}{n!}$ pour $t \in \mathbb{R}_+$.

### Q1
#### Solution
(Question 1.a.) Pour $n \ge 1$ et $t \in \mathbb{R}_+$ :

$$f_n'(t) = \frac{e^{-t}}{n!}\left(n t^{n-1} - t^n\right) = \frac{e^{-t} t^{n-1}(n-t)}{n!}$$

Donc $f_n'(t) > 0$ sur $]0,n[$ et $f_n'(t) < 0$ sur $]n,+\infty[$ : $f_n$ est strictement croissante sur $[0,n]$, strictement décroissante sur $[n,+\infty[$. Le maximum est atteint en $t = n$ :

$$\boxed{\max_{\mathbb{R}_+} f_n = f_n(n) = \frac{e^{-n} n^n}{n!}}$$

### Q2
#### Solution
(Question 1.b.) Par la formule de Stirling $n! \sim \sqrt{2\pi n}\,(n/e)^n$ :

$$f_n(n) = \frac{e^{-n}n^n}{n!} \sim \frac{e^{-n}n^n}{\sqrt{2\pi n}\, n^n e^{-n}}$$

$$\boxed{f_n(n) \sim \frac{1}{\sqrt{2\pi n}}}$$

### Q3
#### Solution
(Question 1.c.) D'après Q1, $\sup_{t \in \mathbb{R}_+} |f_n(t) - f(t)| = \sup_{t \ge 0} f_n(t) = f_n(n)$. D'après Q2, $f_n(n) \sim 1/\sqrt{2\pi n} \to 0$. Donc $\sup_{\mathbb{R}_+}|f_n - f| \to 0$ :

$$\boxed{(f_n) \text{ converge uniformément vers } f = 0 \text{ sur } \mathbb{R}_+}$$

### Q4
#### Solution
(Question 2.a.) Soit $x \in \mathbb{R}$. Au voisinage de $0^+$ : $e^{-t}t^x \sim t^x$, intégrable ssi $x > -1$. En $+\infty$ : pour tout $x \in \mathbb{R}$, $t^x = O(e^{t/2})$, donc $e^{-t}t^x = O(e^{-t/2})$, intégrable. Ainsi :

$$\boxed{D = \left]-1, +\infty\right[ \quad\text{et}\quad \mathbb{R}_+ \subset D}$$

### Q5
#### Solution
(Question 2.b.) Soit $x \in \mathbb{R}_+$. Au voisinage de $0^+$ : $|\ln t|\,e^{-t}t^x \le |\ln t|\,t^x$, et $\int_0^1 |\ln t|\,t^x\,dt$ converge pour $x \ge 0$ (pour $x = 0$, $\int_0^1 |\ln t|\,dt = 1$). En $+\infty$ : $|\ln t|\,e^{-t}t^x = O(e^{-t/2})$ car $\ln t = O(e^{t/2})$ et $t^x = O(e^{t/2})$. Donc l'intégrale converge :

$$\boxed{\int_0^{+\infty} (\ln t)\,e^{-t}t^x\,dt \text{ converge pour } x \in \mathbb{R}_+}$$

### Q6
#### Solution
(Question 2.c.) Posons $F(x) = \int_0^{+\infty} e^{-t}t^x\,dt$ pour $x \in \mathbb{R}_+$. La fonction $(t,x) \mapsto e^{-t}t^x$ est continue sur $\mathbb{R}_+ \times \mathbb{R}_+$ et $\partial_x(e^{-t}t^x) = (\ln t)e^{-t}t^x$. Soit $[a,b] \subset \mathbb{R}_+$ un segment. Pour $0 < t \le 1$ et $x \in [a,b]$ : $t^x \le t^a$, donc $|\ln t|e^{-t}t^x \le |\ln t|\,t^a$, intégrable au voisinage de 0 (Q5). Pour $t \ge 1$ : $t^x \le t^b$, donc $|\ln t|e^{-t}t^x \le |\ln t|e^{-t}t^b$, intégrable en $+\infty$ (Q5). Par le théorème de dérivation sous le signe somme (domination par une fonction intégrable indépendante de $x$ sur $[a,b]$), $F$ est de classe $C^1$ sur $\mathbb{R}_+$, de dérivée $F'(x) = \int_0^{+\infty}(\ln t)e^{-t}t^x\,dt$.

$$\boxed{F : x \mapsto \int_0^{+\infty} e^{-t}t^x\,dt \text{ est de classe } C^1 \text{ sur } \mathbb{R}_+}$$

### Q7
#### Solution
(Question 2.d.) Pour $n \in \mathbb{N}$, $n \ge 0 > -1$, donc d'après Q4 l'intégrale $\int_0^{+\infty} f_n(t)\,dt = \frac{1}{n!}\int_0^{+\infty} e^{-t}t^n\,dt$ converge.

$$\boxed{\forall n \in \mathbb{N},\ \int_0^{+\infty} f_n(t)\,dt \text{ converge}}$$

### Q8
#### Solution
(Question 2.e.) Posons $I_n = \int_0^{+\infty} e^{-t}t^n\,dt$. On a $I_0 = \int_0^{+\infty} e^{-t}\,dt = 1$. Pour $n \ge 1$, intégration par parties ($u = t^n$, $dv = e^{-t}dt$) :

$$I_n = \left[-e^{-t}t^n\right]_0^{+\infty} + n\int_0^{+\infty} e^{-t}t^{n-1}\,dt = n I_{n-1}$$

Par récurrence, $I_n = n!$ pour tout $n \in \mathbb{N}$, donc :

$$\boxed{\int_0^{+\infty} f_n(t)\,dt = \frac{I_n}{n!} = 1}$$

### Q9
#### Solution
(Question 3.a.) D'après Q8, $\int_0^{+\infty} f_n(t)\,dt = 1$, donc en coupant l'intégrale en $x$ :

$$H_n(x) = \frac{1}{n!}\int_x^{+\infty} e^{-t}t^n\,dt = 1 - \int_0^x f_n(t)\,dt$$

$$\boxed{H_n(x) = 1 - \int_0^x f_n(t)\,dt}$$

### Q10
#### Solution
(Question 3.b.) D'après Q9, $H_n(x) = 1 - \frac{1}{n!}\int_0^x e^{-t}t^n\,dt$. Par le théorème fondamental du calcul, $x \mapsto \int_0^x e^{-t}t^n\,dt$ est $C^1$ sur $\mathbb{R}_+$ de dérivée $e^{-x}x^n$. Donc $H_n$ est $C^1$ sur $\mathbb{R}_+$ et :

$$\boxed{H_n'(x) = -f_n(x) = -\frac{e^{-x}x^n}{n!}}$$

### Q11
#### Solution
(Question 3.c.) Par continuité de $H_n$ en $0$ (Q10) et Q9, avec Q8 :

$$\lim_{x \to 0} H_n(x) = H_n(0) = 1$$

L'intégrale $\int_0^{+\infty} e^{-t}t^n\,dt$ converge (Q7), donc $\int_x^{+\infty} e^{-t}t^n\,dt \to 0$ quand $x \to +\infty$ :

$$\lim_{x \to +\infty} H_n(x) = 0$$

### Q12
#### Solution
(Question 3.d.) Soit $x \in \mathbb{R}_+$ fixé. D'après Q9 :

$$0 \le \int_0^x f_n(t)\,dt \le x \sup_{t \in [0,x]} f_n(t) \le x \, f_n(n)$$

et $f_n(n) \to 0$ (Q2, Q3). Donc $\int_0^x f_n \to 0$ quand $n \to +\infty$, d'où :

$$\boxed{\forall x \in \mathbb{R}_+,\ \lim_{n \to +\infty} H_n(x) = 1}$$

### Q13
#### Solution
(Question 4.a.) La figure 1 est illisible dans l'extraction textuelle ; on caractérise les courbes de façon déductible. D'après Q1, $\mathcal{C}_{f_n}$ admet un unique maximum, atteint en $t = n$, de hauteur $f_n(n) = e^{-n}n^n/n!$, avec $f_n(0) = 0$ pour $n \ge 1$ ; les hauteurs $f_n(n)$ décroissent avec $n$ (Q2). Ainsi, parmi $C_a, \dots, C_e$ :

- $f_1$ est la courbe dont le sommet est en $(1, e^{-1})$, avec $e^{-1} \approx 0{,}37$ (le plus haut des maxima) ;
- $f_5$ est la courbe dont le sommet est en $(5, 5^5 e^{-5}/5!)$, avec $5^5 e^{-5}/5! \approx 0{,}18$.

La correspondance exacte aux lettres se lit sur la figure : repérer l'abscisse du sommet ($t = n$) puis sa hauteur $f_n(n)$.

### Q14
#### Solution
(Question 4.b.) La figure illustre les propriétés démontrées : chaque courbe $\mathcal{C}_{f_n}$ culmine en $t = n$ avec une hauteur $f_n(n) \to 0$ (Q2), ce qui traduit la convergence uniforme de $(f_n)$ vers 0 (Q3). La « cloche » se décale vers la droite ($t = n \to +\infty$) tout en s'écrasant, alors que l'aire $\int_0^{+\infty} f_n = 1$ (Q8) reste constante : la masse « fuit » vers $+\infty$. C'est exactement ce qui explique que, pour $x$ fixé, $\int_0^x f_n \to 0$ donc $H_n(x) \to 1$ (Q12), et que la série $\sum f_n$ converge simplement vers 1 sur $\mathbb{R}_+$ (Q15) mais pas normalement (Q17).

### Q15
#### Solution
(Question 5.a.) Pour $t \in \mathbb{R}_+$ fixé, la série $\sum_{n \ge 0} f_n(t) = e^{-t}\sum_{n \ge 0} \frac{t^n}{n!}$ est la série entière de l'exponentielle (rayon $+\infty$) :

$$\sum_{n=0}^{+\infty} f_n(t) = e^{-t} e^t = 1$$

$$\boxed{\sum f_n \text{ converge simplement sur } \mathbb{R}_+,\ \text{de somme } 1}$$

### Q16
#### Solution
(Question 5.b.) Soit $a \in \mathbb{R}_+^*$. Pour $n \ge a$, $f_n$ est croissante sur $[0,a]$ (Q1), donc $\sup_{t \in [0,a]}|f_n(t)| = f_n(a) = e^{-a}a^n/n!$. Or $\sum_n f_n(a) = e^{-a}\sum_n a^n/n! = e^{-a}e^a = 1 < +\infty$ (Q15). Les termes d'indices $n < a$, en nombre fini, ne changent rien : $\sum_n \sup_{[0,a]}|f_n| < +\infty$.

$$\boxed{\sum f_n \text{ converge normalement sur } [0,a]}$$

### Q17
#### Solution
(Question 5.c.) D'après Q1, $\sup_{\mathbb{R}_+}|f_n| = f_n(n) \sim \dfrac{1}{\sqrt{2\pi n}}$ (Q2). La série $\sum_n \dfrac{1}{\sqrt{2\pi n}} = \dfrac{1}{\sqrt{2\pi}}\sum_n n^{-1/2}$ diverge (série de Riemann d'exposant $1/2 \le 1$). Donc $\sum_n \sup_{\mathbb{R}_+}|f_n|$ diverge :

$$\boxed{\sum f_n \text{ ne converge pas normalement sur } \mathbb{R}_+}$$

**Partie 2 — Probabilités.** $(X_n)_{n \ge 1}$ variables aléatoires mutuellement indépendantes, $X_n \sim \mathcal{P}(1)$ ; $S_n = \sum_{k=1}^n X_k$ et $S_n^* = \dfrac{S_n - n}{\sqrt n}$.

### Q18
#### Solution
(Question 1.a.) La somme de variables de Poisson indépendantes suit une loi de Poisson de paramètre la somme des paramètres : $S_n \sim \mathcal{P}(n)$. Donc :

$$\boxed{E(S_n) = n, \qquad V(S_n) = n}$$

### Q19
#### Solution
(Question 1.b.) Par linéarité de l'espérance et indépendance :

$$E(S_n^*) = \frac{E(S_n) - n}{\sqrt n} = 0$$

$$V(S_n^*) = \frac{V(S_n)}{(\sqrt n)^2} = \frac{n}{n} = 1$$

$$\boxed{E(S_n^*) = 0, \qquad V(S_n^*) = 1}$$

### Q20
#### Solution
(Question 1.c.) $S_n^* \le 0 \iff S_n \le n$, et $S_n(\Omega) = \mathbb{N}$, donc $S_n^* \le 0 \iff S_n \in \{0, 1, \dots, n\}$. Avec $P(S_n = k) = e^{-n} n^k/k!$ :

$$\boxed{P(S_n^* \le 0) = \sum_{k=0}^n e^{-n}\frac{n^k}{k!} = e^{-n}\sum_{k=0}^n \frac{n^k}{k!}}$$

### Q21
#### Solution
(Question 2.) Appliquons la formule de Taylor avec reste intégral à l'ordre $r = n$ à $f = \exp$ sur $I = \mathbb{R}$, avec $a = 0$, $b = n$. Comme $f^{(k)} = \exp$ pour tout $k$ :

$$e^n = \sum_{k=0}^n \frac{n^k}{k!} + \int_0^n e^t\,\frac{(n-t)^n}{n!}\,dt$$

Dans le reste, le changement de variable $u = n - t$ donne $\int_0^n e^t (n-t)^n/n!\,dt = \int_0^n e^{n-u} u^n/n!\,du$. Donc :

$$\boxed{e^n = \sum_{k=0}^n \frac{n^k}{k!} + \int_0^n e^{n-t}\,\frac{t^n}{n!}\,dt}$$

### Q22
#### Solution
(Question 3.a.) D'après Q20 et Q21 :

$$P(S_n^* \le 0) = e^{-n}\sum_{k=0}^n \frac{n^k}{k!} = e^{-n}\left(e^n - \int_0^n e^{n-t}\frac{t^n}{n!}\,dt\right) = 1 - \int_0^n e^{-t}\frac{t^n}{n!}\,dt$$

D'après Q8 ($\int_0^{+\infty} f_n = 1$) et Q9 :

$$1 - \int_0^n f_n(t)\,dt = \frac{1}{n!}\int_n^{+\infty} e^{-t}t^n\,dt = H_n(n)$$

$$\boxed{P(S_n^* \le 0) = \frac{1}{n!}\int_n^{+\infty} e^{-t}t^n\,dt = H_n(n)}$$

### Q23
#### Solution
(Question 3.b.) D'après Q22, $P(S_n^* \le 0) = H_n(n)$ et $P(S_{n+1}^* \le 0) = H_{n+1}(n+1)$. Intégration par parties :

$$\int_n^{+\infty} e^{-t}t^{n+1}\,dt = e^{-n}n^{n+1} + (n+1)\int_n^{+\infty} e^{-t}t^n\,dt$$

En divisant par $(n+1)!$ : $H_{n+1}(n) = \dfrac{e^{-n}n^{n+1}}{(n+1)!} + H_n(n)$. Par ailleurs $H_{n+1}(n) - H_{n+1}(n+1) = \dfrac{1}{(n+1)!}\displaystyle\int_n^{n+1} e^{-t}t^{n+1}\,dt$. En combinant :

$$\boxed{P(S_n^* \le 0) - P(S_{n+1}^* \le 0) = \int_n^{n+1} \frac{e^{-t}t^{n+1}}{(n+1)!}\,dt - \frac{e^{-n}n^{n+1}}{(n+1)!}}$$

### Q24
#### Solution
(Question 3.c.) Sur $[n, n+1]$, $f_{n+1}$ est croissante (Q1, son maximum est en $t = n+1$), donc $\int_n^{n+1} f_{n+1}(t)\,dt \ge f_{n+1}(n) = \dfrac{e^{-n}n^{n+1}}{(n+1)!}$. D'après Q23, la différence $P(S_n^* \le 0) - P(S_{n+1}^* \le 0)$ est donc positive : la suite $(P(S_n^* \le 0))_{n \ge 1}$ est décroissante. Minorée par 0, elle converge vers une limite $\ell \ge 0$. Enfin $P(S_1^* \le 0) = P(X_1 \le 1) = 2e^{-1} < 1$, donc $\ell \le 2/e < 1$ :

$$\boxed{(P(S_n^* \le 0))_{n\ge1} \text{ décroissante, de limite } \ell \in [0,1[}$$

### Q25
#### Solution
(Question 3.d.) **Méthode numérique** : calculer $P(S_n^* \le 0) = e^{-n}\sum_{k=0}^n n^k/k!$ (ou $H_n(n)$) pour des $n$ de plus en plus grands (ex. $n = 10, 50, 100, 500$) ; on observe une convergence vers $\approx 0{,}5$. Avantages : valeurs concrètes, mise en évidence expérimentale de la limite. Inconvénients : convergence lente (erreur en $O(1/\sqrt n)$), instabilité numérique des grandes sommes (termes énormes et compensation) qui impose un algorithme stable ; surtout, cela ne prouve pas la limite. **Méthode probabiliste** : par le théorème central limite, $S_n^* = (S_n - n)/\sqrt n$ converge en loi vers $\mathcal{N}(0,1)$ ; comme le singleton $\{0\}$ est négligeable pour la loi normale, $P(S_n^* \le 0) \to \Phi(0) = 1/2$. Avantages : preuve rigoureuse de la valeur de la limite. Inconvénient : ne fournit pas la vitesse de convergence (la question 4.c en donne d'ailleurs une version élémentaire par les fonctions génératrices).

$$\boxed{\text{Les deux méthodes conjecturent } \ell = \frac12}$$

### Q26
#### Solution
(Question 4.a.) $S_n \sim \mathcal{P}(n)$, donc pour $t \in \mathbb{R}$ :

$$G_{S_n}(t) = E(t^{S_n}) = \sum_{k=0}^{+\infty} e^{-n}\frac{n^k}{k!} t^k = e^{-n} e^{nt}$$

$$\boxed{G_{S_n}(t) = e^{n(t-1)}}$$

### Q27
#### Solution
(Question 4.b.) Pour $t \in \mathbb{R}_+^*$ et $n \ge 1$ : $t^{S_n^*} = t^{-\sqrt n}\,(t^{1/\sqrt n})^{S_n}$. Comme $t^{1/\sqrt n} > 0$, la fonction génératrice est définie en ce point, donc $E(t^{S_n^*})$ existe et :

$$E(t^{S_n^*}) = t^{-\sqrt n}\, G_{S_n}\!\left(t^{1/\sqrt n}\right)$$

$$\boxed{E(t^{S_n^*}) = \frac{1}{t^{\sqrt n}}\, G_{S_n}\!\left(t^{1/\sqrt n}\right)}$$

### Q28
#### Solution
(Question 4.c.) D'après Q26 et Q27 :

$$\ln E(t^{S_n^*}) = -\sqrt n \ln t + n\left(t^{1/\sqrt n} - 1\right)$$

Or $t^{1/\sqrt n} = \exp\!\left(\dfrac{\ln t}{\sqrt n}\right) = 1 + \dfrac{\ln t}{\sqrt n} + \dfrac{(\ln t)^2}{2n} + o\!\left(\dfrac1n\right)$, donc :

$$n\left(t^{1/\sqrt n} - 1\right) = \sqrt n \ln t + \frac{(\ln t)^2}{2} + o(1)$$

Les termes en $\sqrt n \ln t$ se compensent avec le premier terme, d'où $\ln E(t^{S_n^*}) \to \dfrac{(\ln t)^2}{2}$ :

$$\boxed{\forall t \in \mathbb{R}_+^*,\ \lim_{n \to +\infty} E(t^{S_n^*}) = e^{(\ln t)^2/2}}$$

On reconnaît $e^{s^2/2}$ avec $s = \ln t$, c'est-à-dire la transformée de Laplace de la loi $\mathcal{N}(0,1)$ en $s$ : on retrouve le théorème central limite.

## Problème 2 — Algèbre : matrices binaires, matrices de Hadamard, spectre

Notations du sujet : $B_n = \{A \in \mathcal{M}_n(\mathbb{R}) : \forall (i,j),\ A_{i,j} \in \{-1,1\}\}$, $G_n = \{A \in B_n : A \text{ inversible}\}$, $H_n = \{A \in B_n : A^T A = n I_n\}$ ; produit scalaire canonique $\langle X, Y\rangle = X^T Y$ sur $\mathcal{M}_{n,1}(\mathbb{R})$ ; $n \ge 2$.

### Q29
#### Solution
(Question 1.) Prenons la matrice de Hadamard d'ordre 2 et la matrice de rang 1 :

$$A_2 = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \in H_2 \quad (A_2^T A_2 = 2I_2)$$

$$\tilde A_2 = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} \in B_2 \setminus G_2 \quad (\det \tilde A_2 = 0)$$

### Q30
#### Solution
(Question 2.) Tous les coefficients de $A_3$ sont dans $\{-1,1\}$ : $A_3 \in B_3$. Ses colonnes sont $C_1 = (1,1,1)^T$, $C_2 = (-1,1,1)^T$, $C_3 = (-1,-1,1)^T$ et $\langle C_1, C_2\rangle = -1 + 1 + 1 = 1 \ne 0$ : $A_3 \notin H_3$. Enfin, en développant suivant la première ligne :

$$\det A_3 = 1\cdot(1 - (-1)) - (-1)\cdot(1 - (-1)) + (-1)\cdot(1 - 1) = 2 + 2 + 0 = 4 \ne 0$$

$$\boxed{A_3 \in B_3 \cap G_3, \qquad A_3 \notin H_3}$$

### Q31
#### Solution
(Question 3.a.) Les colonnes de $A_4$ sont $C_1 = (1,1,-1,-1)^T$, $C_2 = (1,1,1,1)^T$, $C_3 = (-1,1,-1,1)^T$, $C_4 = (-1,1,1,-1)^T$. Chacune vérifie $\|C_j\|^2 = 4$, et leurs produits scalaires deux à deux sont nuls (par exemple $\langle C_1, C_2\rangle = 1 + 1 - 1 - 1 = 0$). Donc $A_4^T A_4 = 4 I_4$ :

$$\boxed{A_4 \in H_4}$$

### Q32
#### Solution
(Question 3.b.) $S = \frac12 A_4$. La matrice $A_4$ est symétrique ($A_4^T = A_4$), donc $S^T = S$, et d'après Q31 :

$$S^2 = \frac14 A_4^T A_4 = I_4$$

Ainsi $\phi$ (endomorphisme canoniquement associé à $S$) est une symétrie orthogonale : ses valeurs propres sont dans $\{-1, 1\}$. Comme $\operatorname{tr}(S) = \frac12(1 + 1 - 1 - 1) = 0$, les deux valeurs propres sont présentes (sinon la trace vaudrait $\pm 4$) :

$$\boxed{\operatorname{Sp}(S) = \{-1, 1\}}$$

### Q33
#### Solution
(Question 3.c.) $S$ est symétrique réelle, donc diagonalisable (théorème spectral). Comme $A_4 = 2S$, $A_4$ est diagonalisable et $\operatorname{Sp}(A_4) = 2\operatorname{Sp}(S)$ :

$$\boxed{A_4 \text{ diagonalisable, } \operatorname{Sp}(A_4) = \{-2, 2\}}$$

### Q34
#### Solution
(Question 3.d.) **Méthode** : diagonaliser la matrice symétrique réelle $A_4$. Les valeurs propres sont $2$ et $-2$ (Q33). On détermine une base orthonormée de chaque sous-espace propre — résolution de $(A_4 - 2I_4)X = 0$ et $(A_4 + 2I_4)X = 0$, puis orthonormalisation de Gram–Schmidt — et on forme la matrice $P$ dont les colonnes sont ces vecteurs orthonormés ; $D = \operatorname{diag}(2,2,-2,-2)$. Alors $P$ est orthogonale, $P^{-1} = P^T$, et $A_4 = P D P^{-1}$. Explicitement, $E_2 = \operatorname{Vect}\big((1,1,0,0), (0,2,1,1)\big)$ et $E_{-2} = \operatorname{Vect}\big((1,-1,0,2), (0,0,1,-1)\big)$, d'où :

$$P = \begin{pmatrix} \frac{1}{\sqrt2} & -\frac12 & \frac{1}{\sqrt6} & \frac{1}{2\sqrt3} \\[4pt] \frac{1}{\sqrt2} & \frac12 & -\frac{1}{\sqrt6} & -\frac{1}{2\sqrt3} \\[4pt] 0 & \frac12 & 0 & \frac{3}{2\sqrt3} \\[4pt] 0 & \frac12 & \frac{2}{\sqrt6} & -\frac{1}{2\sqrt3} \end{pmatrix}, \qquad D = \begin{pmatrix} 2 & 0 & 0 & 0 \\ 0 & 2 & 0 & 0 \\ 0 & 0 & -2 & 0 \\ 0 & 0 & 0 & -2 \end{pmatrix}$$

et $A_4 = P D P^T$.

### Q35
#### Solution
(Question 4.) Si $A \in H_n$, alors $A^T A = nI_n$, donc $\det(A)^2 = \det(A^T A) = \,n^n \ne 0$ : $A$ est inversible, i.e. $H_n \subset G_n$. Par définition $G_n \subset B_n$. Enfin $B_n$ est fini : chaque coefficient $A_{i,j}$ prend 2 valeurs possibles, indépendamment des autres, donc :

$$\boxed{H_n \subset G_n \subset B_n, \qquad |B_n| = 2^{n^2}}$$

### Q36
#### Solution
(Question 5.) i) $\Rightarrow$ ii) : $A^T A = nI_n$ se lit coefficient par coefficient : $\langle C_j, C_k\rangle = n\delta_{j,k}$, la famille $(C_j)_{1 \le j \le n}$ est orthogonale (de vecteurs non nuls). ii) $\Rightarrow$ iii) : si les colonnes sont orthogonales, comme $\|C_j\|^2 = \sum_i A_{i,j}^2 = n$, on a $A^T A = nI_n$, soit $\left(\frac{1}{\sqrt n}A\right)^T\left(\frac{1}{\sqrt n}A\right) = I_n$ : la matrice $\frac{1}{\sqrt n}A$ est orthogonale. iii) $\Rightarrow$ i) en développant le produit. Les trois propositions sont équivalentes.

### Q37
#### Solution
(Question 6.a.) L'opération $L_i \leftarrow A_{1,1}L_i - A_{i,1}L_1$ se décompose en $L_i \leftarrow A_{1,1}L_i$ (qui multiplie le déterminant par $A_{1,1}$) suivie de $L_i \leftarrow L_i - A_{i,1}L_1$ (ajout d'un multiple d'une autre ligne, sans effet sur le déterminant). Pour les $n-1$ lignes $i = 2, \dots, n$ :

$$\det(\tilde A) = A_{1,1}^{\,n-1}\det(A)$$

Comme $A_{1,1} = \pm 1$, on a aussi $\det(A) = A_{1,1}^{\,n-1}\det(\tilde A)$ et en particulier $|\det A| = |\det \tilde A|$.

### Q38
#### Solution
(Question 6.b.) Pour $i \ge 2$, le premier coefficient de $L_i(\tilde A)$ vaut $A_{1,1}A_{i,1} - A_{i,1}A_{1,1} = 0$, et pour $j \ge 2$ le $j$-ième coefficient vaut $A_{1,1}A_{i,j} - A_{i,1}A_{1,j}$, différence de deux éléments de $\{-1,1\}$, donc élément de $\{-2, 0, 2\}$. Ainsi :

$$\tilde A = \begin{pmatrix} A_{1,1} & A_{1,2} & \cdots & A_{1,n} \\ 0 & & & \\ \vdots & & B & \\ 0 & & & \end{pmatrix}$$

avec $B \in \mathcal{M}_{n-1}(\mathbb{R})$ à coefficients dans $\{-2,0,2\}$. En développant $\det \tilde A$ suivant la première colonne : $\det \tilde A = A_{1,1}\det B$, donc $\det B = A_{1,1}^{\,n-2}\det A \ne 0$ (Q37 et $A \in G_n$) : $B$ est inversible.

### Q39
#### Solution
(Question 6.c.) D'après Q37 et Q38 : $\det A = A_{1,1}^{\,n-1}\det\tilde A = A_{1,1}^{\,n}\det B$. Comme $B = 2B'$ avec $B' \in \mathcal{M}_{n-1}(\mathbb{Z})$ (coefficients dans $\{-1,0,1\}$), on a $\det B = 2^{n-1}\det B'$. Donc $\det A = \pm\, 2^{n-1}\det B'$ :

$$\boxed{\det A \text{ est un multiple de } 2^{n-1}}$$

### Q40
#### Solution
(Question 6.d.) Si $A \in H_n$, alors $A^T A = nI_n$ donne $\det(A)^2 = n^n$, donc $|\det A| = n^{n/2}$ (Q35). D'après Q39, $\det A = 2^{n-1}k$ avec $k \in \mathbb{Z}$ (le déterminant d'une matrice à coefficients entiers est entier, admis dans l'énoncé), d'où :

$$n^{n/2} = 2^{n-1}|k|$$

Notons $\alpha = v_2(n)$ la valuation 2-adique de $n$. Si $\alpha = 0$ ($n$ impair), $n^{n/2}$ est un entier impair (car $n^n$ carré parfait impose $n$ carré parfait, et alors $n^{n/2}$ est une puissance impaire de $n$), ce qui contredit $n^{n/2} = 2^{n-1}|k|$ pair pour $n \ge 2$. Si $\alpha = 1$, l'égalité impose $\frac{n}{2} = v_2(n^{n/2}) \ge n - 1$, soit $n \le 2$, exclu car $n \ge 3$. Donc $\alpha \ge 2$ :

$$\boxed{4 \mid n}$$

### Q41
#### Solution
(Question 7.a.) $\tau_r$ est linéaire. De plus $\tau_r \circ \tau_r = \operatorname{id}_{\mathbb{R}^r}$ (échanger deux fois les deux premières coordonnées rend l'identité), donc $\tau_r$ est bijective, de réciproque elle-même :

$$\boxed{\tau_r \in \operatorname{GL}(\mathbb{R}^r), \quad \tau_r^{-1} = \tau_r}$$

### Q42
#### Solution
(Question 7.b.) Les images de la base canonique sont $\tau_r(e_1) = e_2$, $\tau_r(e_2) = e_1$, $\tau_r(e_j) = e_j$ pour $j \ge 3$. La matrice de $\tau_r$ dans la base canonique est donc $I_r$ avec les deux premières colonnes échangées :

$$T_r = \begin{pmatrix} 0 & 1 & 0 & \cdots & 0 \\ 1 & 0 & 0 & \cdots & 0 \\ 0 & 0 & 1 & \ddots & \vdots \\ \vdots & \vdots & \ddots & \ddots & 0 \\ 0 & 0 & \cdots & 0 & 1 \end{pmatrix}$$

(En particulier $\det T_r = -1$.)

### Q43
#### Solution
(Question 7.c.) Ici $A = \begin{pmatrix} 1 & 1 & \cdots & 1 \\ 0 & & & \\ \vdots & & 2T_r & \\ 0 & & & \end{pmatrix}$, c'est-à-dire $A_{1,j} = 1$ pour tout $j$, $A_{i,1} = 0$ pour $i \ge 2$, et le bloc en bas à droite vaut $2T_r$. Comme $T_r$ échange les deux premières coordonnées de $\mathbb{R}^r$ (colonnes 2 et 3 de la matrice pleine) : $L_1(A) = (1,\dots,1)$, $L_2(A) = (0,0,2,0,\dots,0)$, $L_3(A) = (0,2,0,\dots,0)$ et $L_i(A) = 2e_i$ pour $i \ge 4$. Après les opérations $L_i \leftarrow L_1 - L_i$ ($i \ge 2$), qui ne changent pas le déterminant :

- chaque ligne $L_i(\tilde A) = L_1(A) - L_i(A)$ a pour coefficients $1$ ou $1 - 2 = -1$ : $\tilde A \in B_n$ ;
- en développant suivant la première colonne, $\det \tilde A = \det A = \det(2T_r) = 2^{n-1}\det T_r = -2^{n-1} \ne 0$.

$$\boxed{\tilde A \in B_n \text{ et } \det \tilde A = -2^{n-1} \ne 0 \implies \tilde A \in G_n}$$

### Q44
#### Solution
(Question 8.) Prenons $n = 6$ dans la construction de Q43 : la matrice $\tilde A$ vaut

$$A = \begin{pmatrix} 1 & 1 & 1 & 1 & 1 & 1 \\ 1 & 1 & -1 & 1 & 1 & 1 \\ 1 & -1 & 1 & 1 & 1 & 1 \\ 1 & 1 & 1 & -1 & 1 & 1 \\ 1 & 1 & 1 & 1 & -1 & 1 \\ 1 & 1 & 1 & 1 & 1 & -1 \end{pmatrix}$$

On a $\det A = -2^5 = -32 \ne 0$, donc $A \in G_6$ ; mais $\langle C_1, C_2\rangle = 1 + 1 - 1 + 1 + 1 + 1 = 4 \ne 0$, donc $A \notin H_6$ :

$$\boxed{A \in G_6 \setminus H_6}$$

### Q45
#### Solution
(Question 9.a.) $\lambda \in \operatorname{Sp}(A)$ : il existe un vecteur propre $x = (x_1,\dots,x_n)^T \in \mathbb{C}^n$, $x \ne 0$, tel que $Ax = \lambda x$, c'est-à-dire :

$$\forall i \in [[1,n]],\ \sum_{j=1}^n A_{i,j}x_j = \lambda x_i$$

Pour ii), on choisit $k \in [[1,n]]$ tel que $|x_k| = \max_{1 \le j \le n}|x_j|$. Comme $x \ne 0$, $x_k \ne 0$, et pour tout $j$, $|x_j| \le |x_k|$.

### Q46
#### Solution
(Question 9.b.) Appliquons i) pour $i = k$ et majorons, avec $|A_{k,j}| = 1$ et ii) :

$$|\lambda|\,|x_k| = \left|\sum_{j=1}^n A_{k,j}x_j\right| \le \sum_{j=1}^n |A_{k,j}|\,|x_j| \le \sum_{j=1}^n |x_k| = n\,|x_k|$$

Comme $x_k \ne 0$, on peut simplifier par $|x_k|$ :

$$\boxed{|\lambda| \le n}$$

### Q47
#### Solution
(Question 9.c.) D'après Q46, $\sup\{|\lambda| : \lambda \in \operatorname{Sp}(A),\ A \in B_n\} \le n$. La matrice $J_n$ dont tous les coefficients valent $1$ appartient à $B_n$, et $J_n(1,\dots,1)^T = n(1,\dots,1)^T$, donc $n \in \operatorname{Sp}(J_n)$ : la borne est atteinte.

$$\boxed{\sup\{|\lambda| : \lambda \in \operatorname{Sp}(A),\ A \in B_n\} = n}$$

## Bilan

- **Problème 1, analyse** : $f_n$ croît sur $[0,n]$, décroît ensuite, max $f_n(n) = e^{-n}n^n/n! \sim 1/\sqrt{2\pi n}$ (Stirling) $\to 0$ d'où la convergence uniforme vers 0 ; $\int_0^{+\infty} f_n = 1$ par IPP ; $H_n(x) = 1 - \int_0^x f_n$, $H_n$ est $C^1$, $H_n(0) = 1$, $H_n(+\infty) = 0$, et $H_n(x) \to 1$ pour tout $x$ fixé ; $\sum f_n$ converge simplement vers 1 sur $\mathbb{R}_+$, normalement sur tout segment $[0,a]$ (sup $= f_n(a)$), mais pas sur $\mathbb{R}_+$ (sup $= f_n(n) \sim n^{-1/2}$, série de Riemann divergente).
- **Problème 1, probabilités** : $S_n \sim \mathcal{P}(n)$, $E(S_n^*) = 0$, $V(S_n^*) = 1$ ; formule de Bernstein $P(S_n^* \le 0) = e^{-n}\sum_{k=0}^n n^k/k! = H_n(n)$ (Taylor avec reste intégral sur $\exp$, IPP) ; la suite est décroissante (car $f_{n+1}$ croissante sur $[n,n+1]$) de limite $\ell \in [0,1[$, conjecturée égale à $1/2$ (TCL) ; fonctions génératrices : $G_{S_n}(t) = e^{n(t-1)}$ et $E(t^{S_n^*}) \to e^{(\ln t)^2/2}$.
- **Problème 2** : $H_n \subset G_n \subset B_n$, $|B_n| = 2^{n^2}$ ; $A \in H_n \iff$ colonnes orthogonales $\iff \frac{1}{\sqrt n}A$ orthogonale ; le pivot adapté $L_i \leftarrow A_{1,1}L_i - A_{i,1}L_1$ montre que $\det A$ est un multiple de $2^{n-1}$ ; si $A \in H_n$ alors $|\det A| = n^{n/2}$, d'où $4 \mid n$ pour $n \ge 3$ (condition de Hadamard) ; construction explicite d'un élément de $G_n$ pour tout $n \ge 4$ ; spectre : $|\lambda| \le n$ avec égalité pour $J_n$.
- **Limites** : la figure 1 étant illisible dans la source textuelle, la question 4.a donne la méthode (sommet en $t = n$, hauteur $f_n(n)$) et les valeurs numériques déductibles, sans correspondance forcée aux lettres $C_a$–$C_e$.
