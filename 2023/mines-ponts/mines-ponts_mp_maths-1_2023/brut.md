# Mines-Ponts MP — Maths 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c7b60c8ddcbfd9b015b46695b582371b41c5d577#diff-53c934ad8ac6203465efaa25c254ef7506665e1e7474b048c3261ce4c16c713f) |

## Présentation du sujet

Épreuve de Mathématiques I (A2023) du concours Mines-Ponts, filière MP, session 2023 (durée 3 h, calculatrice et tout dispositif électronique interdits). Problème unique de 5 pages, en 20 questions et trois parties, consacré au **théorème de stabilité de Liapounov** pour le système différentiel $y' = \varphi(y)$ au voisinage d'un point d'équilibre 0 :

- **Partie A (Q1–Q3)** : étude de la norme subordonnée sur $\mathcal{L}(E)$, $E$ sous-espace vectoriel de $\mathbb{K}^n$ ($\mathbb{K} = \mathbb{R}$ ou $\mathbb{C}$) : existence, axiomes de norme, sous-multiplicativité et majoration de $\widetilde{u^k}$ ;
- **Partie B (Q4–Q14)** : pour $a \in \mathcal{L}(\mathbb{C}^n)$, somme directe des sous-espaces caractéristiques $\mathbb{C}^n = \bigoplus_i \ker(a - \lambda_i\,\mathrm{id})^{m_i}$, projecteurs $q_i p_i$, formule $e^{ta} = \sum_i q_i e^{t a_i} p_i$, croissance polynomiale fois exponentielle de $\widetilde{e^{ta}}$, comparaison des normes réelle et complexe, caractérisation spectrale de la convergence vers 0 des solutions, puis décroissance exponentielle quand toutes les valeurs propres sont à partie réelle strictement négative ;
- **Partie C (Q15–Q20)** : démonstration du théorème de Liapounov par la construction du produit scalaire $b(x,y) = \int_0^{+\infty} \langle e^{ta}x, e^{ta}y\rangle\,\mathrm{d}t$, l'identité $dq(x)(a(x)) = -\|x\|^2$, une inégalité différentielle le long des trajectoires et la méthode du facteur intégrant, aboutissant à la stabilité exponentielle locale $\|f_{x_0}(t)\| \le C e^{-\gamma t}\|x_0\|$.

**Notions mobilisées** : norme subordonnée, compacité de la sphère unité en dimension finie ; polynôme minimal scindé, lemme des noyaux, sous-espaces caractéristiques, endomorphisme nilpotent ; séries entières d'endomorphismes ; spectre et partie réelle ; équations différentielles linéaires et exponentielle d'endomorphisme ; produit scalaire, forme quadratique et différentielle, intégration, inégalité de Cauchy–Schwarz, méthode du facteur intégrant.

**Gestion du temps** : 3 h pour 20 questions, dont beaucoup de questions courtes (Q1–Q3, Q5–Q7, Q15–Q17) ; les questions charnières à ne pas manquer sont Q4, Q9–Q11, Q13–Q14 et Q18–Q20.

## Partie A — Étude d'une norme sur $\mathcal{L}(E)$

Soit $E$ un sous-espace vectoriel de $\mathbb{K}^n$ et $u$ un endomorphisme de $E$. On s'intéresse au quotient $\|u(x)\|/\|x\|$ pour $x \in E \setminus \{0\}$.

L'énoncé suppose implicitement $E \neq \{0\}$ en Q1–Q3. Si $E = \{0\}$, les deux ensembles de Q1 sont vides et n'ont pas de borne supérieure réelle. On peut alors attribuer la norme $0$ à l'unique endomorphisme, ce qui vérifie directement Q2 et les inégalités de Q3.

### Q1
#### Solution
**Existence des bornes supérieures.** $E$ est de dimension finie, donc toute application linéaire sur $E$ est continue : il existe $M \ge 0$ tel que $\|u(x)\| \le M\|x\|$ pour tout $x \in E$.

L'ensemble $A = \{\|u(x)\|/\|x\| : x \in E,\ x \neq 0\}$ est donc non vide et majoré par $M$ : $\sup A$ existe dans $\mathbb{R}$.

D'autre part, la sphère unité $S = \{x \in E : \|x\| = 1\}$ est compacte (partie fermée bornée d'un espace de dimension finie) et $x \mapsto \|u(x)\|$ est continue, donc $\sup_{x \in S}\|u(x)\|$ existe et est atteint.

**Égalité.** Pour $x \in E \setminus \{0\}$, posons $v = x/\|x\| \in S$. Par linéarité de $u$ et homogénéité de la norme :

$$
\begin{aligned}
\frac{\|u(x)\|}{\|x\|} &= \left\|u\left(\frac{x}{\|x\|}\right)\right\| \\
&= \|u(v)\|
\end{aligned}
$$

Réciproquement, tout $v\in S$ est obtenu en prenant $x=v$. Les deux ensembles dont on prend le supremum sont donc égaux, d'où

$$\boxed{\sup_{x \in E,\, x \neq 0} \frac{\|u(x)\|}{\|x\|} = \sup_{x \in E,\, \|x\| = 1} \|u(x)\|}$$

### Q2
#### Solution
On note $\widetilde{u}$ cette borne supérieure commune, positive ou nulle puisque tous les quotients le sont.

**Séparation.** Si $\widetilde{u} = 0$, alors pour tout $x \neq 0$, $\|u(x)\|/\|x\| \le 0$, donc $u(x) = 0$ ; par linéarité, $u = 0$. La réciproque est évidente.

**Homogénéité.** Pour $\lambda \in \mathbb{K}$ et $x \neq 0$ :

$$\frac{\|\lambda u(x)\|}{\|x\|} = |\lambda|\,\frac{\|u(x)\|}{\|x\|}$$

donc, en passant au supremum, $\widetilde{\lambda u} = |\lambda|\,\widetilde{u}$.

**Inégalité triangulaire.** Pour $x \neq 0$ :

$$
\begin{aligned}
\frac{\|(u+v)(x)\|}{\|x\|} &\le \frac{\|u(x)\|}{\|x\|} + \frac{\|v(x)\|}{\|x\|} \\
&\le \widetilde{u} + \widetilde{v}
\end{aligned}
$$

d'où, en passant au supremum :

$$\boxed{\widetilde{u+v} \le \widetilde{u} + \widetilde{v}}$$

Ainsi $\widetilde{\cdot}$ est une norme sur $\mathcal{L}(E)$.

### Q3
#### Solution
La définition donne $\|u(y)\|\le\widetilde{u}\,\|y\|$ pour $y\ne 0$, et l'inégalité reste vraie pour $y=0$. En l'appliquant à $y=v(x)$, pour $x\neq 0$, on obtient

$$
\begin{aligned}
\|uv(x)\| &\le \widetilde{u}\,\|v(x)\| \\
&\le \widetilde{u}\,\widetilde{v}\,\|x\|
\end{aligned}
$$

donc $\|uv(x)\|/\|x\| \le \widetilde{u}\,\widetilde{v}$, et en passant au supremum :

$$\boxed{\widetilde{uv} \le \widetilde{u}\,\widetilde{v}}$$

**Majoration de $\widetilde{u^k}$.** Montrons par récurrence sur $k \in \mathbb{N}$ que $\widetilde{u^k} \le \widetilde{u}^{\,k}$.

Initialisation ($k = 0$) : $u^0 = \mathrm{id}_E$ et $\widetilde{\mathrm{id}_E} = 1 = \widetilde{u}^{\,0}$.

Hérédité : si $\widetilde{u^k} \le \widetilde{u}^{\,k}$, alors par sous-multiplicativité :

$$
\begin{aligned}
\widetilde{u^{k+1}} &= \widetilde{u \circ u^k} \\
&\le \widetilde{u}\,\widetilde{u^k} \\
&\le \widetilde{u}^{\,k+1}
\end{aligned}
$$

$$\boxed{\forall k \in \mathbb{N},\ \widetilde{u^k} \le \widetilde{u}^{\,k}}$$

## Partie B — Stabilité en 0 du système linéaire

Dans cette partie, $a$ désigne un endomorphisme de $\mathbb{C}^n$.

### Q4
#### Solution
Le polynôme minimal $\mu_a$ de $a$ est scindé sur $\mathbb{C}$ (d'Alembert–Gauss). À l'ordre des facteurs près, il s'écrit de façon unique

$$\mu_a(X) = \prod_{i=1}^{r} (X - \lambda_i)^{m_i}$$

avec $r \in \mathbb{N}^*$, des $\lambda_i \in \mathbb{C}$ deux à deux distincts et des $m_i \in \mathbb{N}^*$. Ses racines sont les valeurs propres de $a$ et, par définition, $\mu_a(a) = 0$.

Les polynômes $(X - \lambda_i)^{m_i}$ sont deux à deux premiers entre eux, donc le **lemme des noyaux** donne, avec $E_i := \ker\big((a - \lambda_i\,\mathrm{id}_{\mathbb{C}^n})^{m_i}\big)$ :

$$\boxed{\mathbb{C}^n = \bigoplus_{i=1}^{r} E_i}$$

### Q5
#### Solution
Rappel des définitions : pour $x \in \mathbb{C}^n$, décomposé suivant la somme directe en $x = \sum_j x_j$ avec $x_j \in E_j$, on pose $p_i(x) = x_i \in E_i$ et $q_i(x_i) = x_i$ vu dans $\mathbb{C}^n$ (inclusion).

On a $p_i \in \mathcal{L}(\mathbb{C}^n, E_i)$, $q_i \in \mathcal{L}(E_i, \mathbb{C}^n)$.

Ainsi $q_i u p_i$ est un endomorphisme de $\mathbb{C}^n$, nul sur $\bigoplus_{j \neq i} E_j$ et égal à $u$ sur $E_i$.

Pour $x \in \mathbb{C}^n$ :

$$\|q_i u p_i(x)\| = \|u(p_i(x))\| \le \widetilde{u}_i\,\|p_i(x)\|$$

où $\widetilde{u}_i$ est la norme subordonnée sur $\mathcal{L}(E_i)$ pour la norme induite sur $E_i$.

Posons $C_i = \widetilde{q_i p_i}_C$. Cette constante est finie d'après Q1 et vaut au moins $1$ car $q_i p_i$ fixe les vecteurs de $E_i$, qui contient un vecteur propre non nul associé à $\lambda_i$.

Comme $q_i$ est une inclusion isométrique, $\|p_i(x)\| = \|q_i p_i(x)\| \le C_i\|x\|$. Alors, pour tout $x \neq 0$,

$$\frac{\|q_i u p_i(x)\|}{\|x\|} \le C_i\,\widetilde{u}_i$$

d'où, en passant au supremum :

$$\boxed{\forall u \in \mathcal{L}(E_i),\ \widetilde{q_i u p_i}_C \le C_i\,\widetilde{u}_i}$$

### Q6
#### Solution
Les endomorphismes $a$ et $(a - \lambda_i\,\mathrm{id})^{m_i}$ commutent (ce sont des polynômes en $a$). Soit $x \in E_i$ ; alors :

$$
\begin{aligned}
(a - \lambda_i\,\mathrm{id})^{m_i}\big(a(x)\big) &= a\big((a - \lambda_i\,\mathrm{id})^{m_i}(x)\big) \\
&= a(0) \\
&= 0
\end{aligned}
$$

$$\boxed{a(x) \in E_i \text{ : } E_i \text{ est stable par } a}$$

### Q7
#### Solution
**Produit $p_i q_j$.**
Pour $y \in E_j$, $q_j(y) = y$. Sa composante dans $E_i$ vaut $y$ si $i = j$ et $0$ sinon, par unicité de la décomposition. Donc

$$
\boxed{p_i q_j =
\begin{cases}
\mathrm{id}_{E_j} & \text{si } i=j,\\
0_{E_j\to E_i} & \text{si } i\neq j.
\end{cases}}
$$

**Produit $q_i p_i$.** C'est le projecteur $\pi_i$ de $\mathbb{C}^n$ sur $E_i$ parallèlement à $\bigoplus_{j \neq i} E_j$.

Comme tout $x$ s'écrit $x = \sum_j q_j p_j(x)$ :

$$\boxed{\sum_{i=1}^{r} q_i p_i = \mathrm{id}_{\mathbb{C}^n}}$$

### Q8
#### Solution
Soit $a_i = p_i a q_i \in \mathcal{L}(E_i)$. Pour $x \in \mathbb{C}^n$, écrivons $x = \sum_{j=1}^{r} q_j p_j(x)$ (Q7). Par linéarité de $a$ :

$$a(x) = \sum_{j=1}^{r} a\,q_j\,p_j(x)$$

Or, d'après Q6, $a$ envoie $E_j$ dans $E_j$, ce qui se traduit par $a q_j = q_j p_j a q_j$
(appliquer les deux membres à $y \in E_j$ : le membre de gauche donne $a(y)$, le membre de droite donne $q_j p_j(a(y)) = a(y)$ puisque $a(y) \in E_j$). Donc :

$$
\begin{aligned}
a(x) &= \sum_{j=1}^{r} q_j\,(p_j a q_j)\,p_j(x) \\
&= \sum_{j=1}^{r} q_j a_j p_j(x)
\end{aligned}
$$

$$\boxed{a = \sum_{i=1}^{r} q_i a_i p_i}$$

### Q9
#### Solution
D'après Q7, pour $k \ge 0$ et tous $i,j$,

$$
\begin{aligned}
(q_i a_i^k p_i)(q_j a_j p_j) &= q_i a_i^k (p_i q_j) a_j p_j \\
&= \begin{cases}
q_i a_i^{k+1}p_i & \text{si } i=j,\\
0 & \text{si } i\neq j.
\end{cases}
\end{aligned}
$$

La formule de Q7 donne le rang $0$. En multipliant à droite par la somme de Q8, on obtient donc par récurrence, pour tout $k \in \mathbb{N}$,

$$a^k = \sum_{i=1}^{r} q_i a_i^{\,k} p_i$$

La série $\sum_k \frac{t^k}{k!} a^k$ converge normalement sur tout segment de $\mathbb{R}$ car $\widetilde{a^k} \le \widetilde{a}^{\,k}$ (Q3). De même pour chaque $a_i$. La somme sur $i$ est finie et $u\mapsto q_i u p_i$ est continue par Q5, donc on peut sommer terme à terme.

$$
\begin{aligned}
e^{ta} &= \sum_{k=0}^{+\infty} \frac{t^k}{k!} a^k \\
&= \sum_{i=1}^{r} q_i \left(\sum_{k=0}^{+\infty} \frac{t^k}{k!} a_i^{\,k}\right) p_i
\end{aligned}
$$

$$\boxed{\forall t \in \mathbb{R},\ e^{ta} = \sum_{i=1}^{r} q_i e^{t a_i} p_i}$$

### Q10
#### Solution
Sur $E_i$, posons $N_i = a_i - \lambda_i\,\mathrm{id}_{E_i}$. Comme $a_i$ est la restriction de $a$ à $E_i$ (Q6 et Q8), la définition de $E_i$ donne

$$N_i^{m_i}=0.$$

Ainsi, $N_i$ est nilpotent. Comme $N_i$ commute avec $\mathrm{id}_{E_i}$ :

$$
\begin{aligned}
e^{t a_i} &= e^{t\lambda_i} e^{t N_i} \\
&= e^{t\lambda_i} \sum_{k=0}^{m_i-1} \frac{(t N_i)^k}{k!}
\end{aligned}
$$

Par sous-multiplicativité (Q3), $\widetilde{N_i^k}_i \le \widetilde{N_i}_i^{\,k}$, et $|e^{t\lambda_i}| = e^{t\,\mathrm{Re}(\lambda_i)}$, donc :

$$\boxed{\widetilde{e^{t a_i}}_i \le |e^{t\lambda_i}| \sum_{k=0}^{m_i-1} \frac{|t|^k}{k!}\,\widetilde{N_i}_i^{\,k}}$$

### Q11
#### Solution
Pour chaque $i$, posons

$$P_i(X) = C_i \sum_{k=0}^{m_i-1} \frac{\widetilde{N_i}_i^{\,k}}{k!} X^k.$$

D'après Q9, puis Q5 et Q10, pour tout $t \in \mathbb{R}$,

$$
\begin{aligned}
\widetilde{e^{ta}}_C &\le \sum_{i=1}^{r} C_i\,\widetilde{e^{t a_i}}_i \\
&\le \sum_{i=1}^{r} P_i(|t|)\, e^{t\,\mathrm{Re}(\lambda_i)}
\end{aligned}
$$

Le polynôme $P = \sum_{i=1}^r P_i$ est à coefficients réels positifs ou nuls. Pour $s \ge 0$, chaque $P_i(s)$ est majoré par $P(s)$. On obtient donc

$$\boxed{\forall t \in \mathbb{R},\ \widetilde{e^{ta}}_C \le P(|t|)\sum_{i=1}^r e^{t\,\mathrm{Re}(\lambda_i)}}$$

Pour $t \ge 0$, posons $\sigma = \max_i \mathrm{Re}(\lambda_i)$. En majorant chaque exponentielle par $e^{t\sigma}$ dans la somme pondérée par les $P_i(t)$, on obtient aussi

$$\widetilde{e^{ta}}_C \le P(t)\,e^{t\sigma}.$$

### Q12
#### Solution
Soit $A \in \mathcal{M}_n(\mathbb{R})$ et $t \in \mathbb{R}$.

Les endomorphismes $u_A$ de $\mathbb{R}^n$ et $v_A$ de $\mathbb{C}^n$ ont la même matrice $A$ dans la base canonique.

Donc $e^{t u_A}$ et $e^{t v_A}$ ont la même matrice réelle $B = e^{tA}$.

Pour $z = x + iy \in \mathbb{C}^n$ avec $x, y \in \mathbb{R}^n$, comme $B$ est réelle, $Bz = Bx + iBy$ et :

$$
\begin{aligned}
\|Bz\|^2 &= \|Bx\|^2 + \|By\|^2 \\
&\le \widetilde{B}_R^{\,2}\,(\|x\|^2 + \|y\|^2) \\
&= \widetilde{e^{t u_A}}_R^{\,2}\,\|z\|^2
\end{aligned}
$$

donc $\widetilde{e^{t v_A}}_C \le \widetilde{e^{t u_A}}_R$. L'inclusion $\mathbb{R}^n \subset \mathbb{C}^n$ donne l'inégalité inverse, d'où l'égalité, et la constante $C = 1$ convient :

$$\boxed{\forall A \in \mathcal{M}_n(\mathbb{R}),\ \forall t \in \mathbb{R},\ \widetilde{e^{t u_A}}_R = \widetilde{e^{t v_A}}_C}$$

### Q13
#### Solution
On a $g_{x_0}(t) = e^{t u_A} x_0$, donc $\|g_{x_0}(t)\| \le \widetilde{e^{t u_A}}_R\,\|x_0\|$.

**Condition suffisante.** Si toutes les valeurs propres de $A$ ont une partie réelle strictement négative, posons $\sigma = \max_{\lambda \in \mathrm{Sp}(A)} \mathrm{Re}(\lambda) < 0$. D'après Q12 et Q11, pour $t\ge 0$,

$$
\begin{aligned}
\widetilde{e^{t u_A}}_R &= \widetilde{e^{t v_A}}_C \\
&\le P(t)\, e^{t\sigma}
\end{aligned}
$$

qui tend vers 0 quand $t \to +\infty$, car l'exponentielle $e^{t\sigma}$ l'emporte sur le polynôme $P(|t|)$. Donc $\|g_{x_0}(t)\| \to 0$ quand $t \to +\infty$, pour tout $x_0 \in \mathbb{R}^n$.

**Condition nécessaire.** Raisonnons par contraposée. Supposons qu'il existe une valeur propre $\lambda = \alpha + i\beta$ avec $\alpha \ge 0$, et soit $z = x + iy \neq 0$ (avec $x, y \in \mathbb{R}^n$) un vecteur propre complexe associé.

Alors $e^{tA} z = e^{t\lambda} z$, donc pour tout $t\ge 0$,

$$
\begin{aligned}
\|e^{tA} z\|^2 &= e^{2\alpha t}\|z\|^2 \\
&\ge \|z\|^2
\end{aligned}
$$

avec $\|z\|^2 > 0$. Or $A$ étant réelle, $e^{tA} z = e^{tA}x + i\,e^{tA}y$ et $\|e^{tA} z\|^2 = \|e^{tA}x\|^2 + \|e^{tA}y\|^2$.

Ainsi $\max(\|g_x(t)\|, \|g_y(t)\|) \ge \|z\|/\sqrt{2} > 0$ pour tout $t\ge 0$. Les deux trajectoires réelles ne peuvent donc pas tendre toutes deux vers $0$.

$$\boxed{\left(\forall x_0 \in \mathbb{R}^n,\ \lim_{t \to +\infty} \|g_{x_0}(t)\| = 0\right) \iff \mathrm{Sp}(A) \subset \{z \in \mathbb{C} : \mathrm{Re}(z) < 0\}}$$

### Q14
#### Solution
On suppose que toutes les valeurs propres de $A$ ont une partie réelle strictement négative, et on pose $\sigma = \max_{\lambda \in \mathrm{Sp}(A)} \mathrm{Re}(\lambda) < 0$. D'après Q12 et Q11, pour tout $t \ge 0$,

$$\widetilde{e^{t u}}_R \le P(t)\, e^{t\sigma}$$

Choisissons $\alpha = -\sigma/2 > 0$. La fonction $t \mapsto P(t) e^{-\alpha t}$ est continue sur $[0, +\infty[$ et tend vers 0 en $+\infty$, donc $M := \sup_{t \ge 0} P(t) e^{-\alpha t}$ est fini.

Pour $t \ge 0$, comme $\sigma = -2\alpha$ :

$$
\begin{aligned}
P(t)\, e^{t\sigma} &= P(t)\, e^{-2\alpha t} \\
&\le M e^{-\alpha t}
\end{aligned}
$$

d'où, avec $C_2 = M \ge P(0)>0$,

$$\boxed{\forall t \ge 0,\ \widetilde{e^{t u}}_R \le C_2\, e^{-\alpha t}}$$

**Majoration de la solution.** Pour $t \ge 0$ :

$$
\begin{aligned}
\|g_{x_0}(t)\| &= \|e^{t u} x_0\| \\
&\le \widetilde{e^{t u}}_R\,\|x_0\| \\
&\le C_2 e^{-\alpha t}\|x_0\|
\end{aligned}
$$

$$\boxed{\forall t \ge 0,\ \|g_{x_0}(t)\| \le C_2\, e^{-\alpha t}\,\|x_0\|}$$

## Partie C — Démonstration du théorème de Liapounov

On considère $\varphi : \mathbb{R}^n \to \mathbb{R}^n$ de classe $C^1$ telle que $\varphi(0) = 0$ et dont la différentielle $a = d\varphi(0)$ a toutes ses valeurs propres à partie réelle strictement négative.

Pour $x_0 \in \mathbb{R}^n$, $f_{x_0}$ désigne une solution de $y' = \varphi(y)$, $y(0) = x_0$, définie sur $\mathbb{R}_+$ (existence admise).

On pose $\psi = \varphi - a$, de sorte que $\psi(0) = 0$ et $d\psi(0) = 0$. Avec les notations du sujet, $\varepsilon(y)(t)=\psi(y(t))$.

### Q15
#### Solution
**Bonne définition.** D'après Q14, il existe $C_2, \alpha > 0$ tels que $\|e^{ta}\| \le C_2 e^{-\alpha t}$ pour $t \ge 0$. Donc pour $x, y \in \mathbb{R}^n$ :

$$|\langle e^{ta}x, e^{ta}y\rangle| \le \|e^{ta}x\|\,\|e^{ta}y\| \le C_2^2 e^{-2\alpha t}\|x\|\,\|y\|$$

et $t \mapsto C_2^2 e^{-2\alpha t}\|x\|\|y\|$ est intégrable sur $[0, +\infty[$ : l'intégrale définissant $b(x, y) = \int_0^{+\infty} \langle e^{ta}x, e^{ta}y\rangle\,\mathrm{d}t$ converge absolument.

**Produit scalaire.** Bilinéarité et symétrie de $b$ viennent de celles de $\langle \cdot, \cdot \rangle$. Positivité : pour $x \neq 0$,

$$b(x,x) = \int_0^{+\infty} \|e^{ta}x\|^2\,\mathrm{d}t > 0$$

car l'intégrande est continu et strictement positif en $t = 0$ (égal à $\|x\|^2 > 0$). Donc $b$ est un produit scalaire sur $\mathbb{R}^n$, de forme quadratique $q(x) = b(x,x)$.

**Équivalence avec $\|\cdot\|^2$** (servira en Q18 et Q20). Pour tout $x$ :

$$
\begin{aligned}
q(x) &\le C_2^2\|x\|^2 \int_0^{+\infty} e^{-2\alpha t}\,\mathrm{d}t \\
&= \frac{C_2^2}{2\alpha}\|x\|^2
\end{aligned}
$$

Pour les endomorphismes, $\|\cdot\|$ désigne ici la norme subordonnée. Par la série exponentielle et Q3, $\|e^{-ta}\|\le e^{t\|a\|}$ pour $t\ge 0$.

Pour la minoration, prenons $t \in [0,1]$. Alors $\|x\| = \|e^{-ta} e^{ta}x\| \le e^{t\|a\|}\|e^{ta}x\| \le e^{\|a\|}\|e^{ta}x\|$, donc :

$$
\begin{aligned}
q(x) &\ge \int_0^1 \|e^{ta}x\|^2\,\mathrm{d}t \\
&\ge e^{-2\|a\|}\|x\|^2
\end{aligned}
$$

Autrement dit, il existe $c = e^{-2\|a\|} > 0$ et $C' = C_2^2/(2\alpha) > 0$ tels que, pour tout $x \in \mathbb{R}^n$ :

$$
\begin{aligned}
c\|x\|^2 &\le q(x) \\
q(x) &\le C'\|x\|^2
\end{aligned}
$$

### Q16
#### Solution
Par bilinéarité et symétrie, $q(x+h)=q(x)+2b(x,h)+q(h)$. Or $q(h)\le C'\|h\|^2$ d'après Q15, donc $dq(x)(h)=2b(x,h)$. En particulier,

$$
\begin{aligned}
dq(x)(a(x)) &= 2b(x, a(x)) \\
&= 2\int_0^{+\infty} \langle e^{ta}x, e^{ta}a(x)\rangle\,\mathrm{d}t
\end{aligned}
$$

Or $\frac{\mathrm{d}}{\mathrm{d}t}(e^{ta}x) = e^{ta}a(x)$ (car $a$ commute avec $e^{ta}$), donc :

$$
\begin{aligned}
2\langle e^{ta}x, e^{ta}a(x)\rangle &= 2\left\langle e^{ta}x, \frac{\mathrm{d}}{\mathrm{d}t}(e^{ta}x)\right\rangle \\
&= \frac{\mathrm{d}}{\mathrm{d}t}\|e^{ta}x\|^2
\end{aligned}
$$

Par convergence de l'intégrale (Q15) :

$$
\begin{aligned}
2b(x, a(x)) &= \int_0^{+\infty} \frac{\mathrm{d}}{\mathrm{d}t}\|e^{ta}x\|^2\,\mathrm{d}t \\
&= \lim_{T \to +\infty} \|e^{Ta}x\|^2 - \|x\|^2 \\
&= -\|x\|^2
\end{aligned}
$$

la limite étant nulle d'après Q14. Finalement :

$$\boxed{\forall x \in \mathbb{R}^n,\ dq(x)(a(x)) = 2b(x, a(x)) = -\|x\|^2}$$

### Q17
#### Solution
Pour $t \ge 0$, $f_{x_0}'(t) = \varphi(f_{x_0}(t)) = a(f_{x_0}(t)) + \psi(f_{x_0}(t))$. Par dérivation des fonctions composées :

$$
\begin{aligned}
(q \circ f_{x_0})'(t) &= dq(f_{x_0}(t))(f_{x_0}'(t)) \\
&= dq(f_{x_0}(t))(a(f_{x_0}(t))) + dq(f_{x_0}(t))(\psi(f_{x_0}(t)))
\end{aligned}
$$

puis Q16 et $dq(x)(h) = 2b(x,h)$ donnent :

$$\boxed{\forall t \ge 0,\ (q \circ f_{x_0})'(t) = -\|f_{x_0}(t)\|^2 + 2b(f_{x_0}(t), \psi(f_{x_0}(t)))}$$

### Q18
#### Solution
Comme $\psi(0)=0$ et $d\psi(0)=0$, on a $\|\psi(x)\|=o(\|x\|)$ quand $x\to 0$. Il existe donc $\delta>0$ tel que, pour $\|x\|\le\delta$,

$$\|\psi(x)\|\le\frac{1}{4C'}\|x\|.$$

Par Cauchy–Schwarz pour $b$ et les majorations de Q15, on obtient alors

$$
\begin{aligned}
2b(x, \psi(x)) &\le 2\sqrt{q(x)\,q(\psi(x))} \\
&\le 2C'\|x\|\,\|\psi(x)\| \\
&\le \frac{1}{2}\|x\|^2
\end{aligned}
$$

d'où, toujours pour $\|x\| \le \delta$ :

$$
\begin{aligned}
-\|x\|^2 + 2b(x, \psi(x)) &\le -\frac{1}{2}\|x\|^2 \\
&\le -\frac{1}{2C'} q(x)
\end{aligned}
$$

Avec les constantes $c,C'$ de Q15, posons $\beta = \frac{1}{2C'} > 0$ et $\alpha = c\delta^2>0$. La lettre $\alpha$ désigne désormais ce seuil.

Pour tout $t\ge 0$ tel que $q(f_{x_0}(t))\le\alpha$, la minoration de Q15 donne $c\|f_{x_0}(t)\|^2\le c\delta^2$. On peut donc appliquer l'estimation précédente à $x=f_{x_0}(t)$. Ainsi, pour tout $t\ge 0$,

$$
\boxed{\begin{aligned}
&q(f_{x_0}(t)) \le \alpha \\
&\quad\Longrightarrow -\|f_{x_0}(t)\|^2 + 2b(f_{x_0}(t), \psi(f_{x_0}(t))) \le -\beta\, q(f_{x_0}(t)).
\end{aligned}}
$$

### Q19
#### Solution
Fixons $\alpha,\beta$ comme en Q18 et supposons $q(x_0)<\alpha$. D'après Q17 et Q18, à tout instant $t\ge 0$ où $q(f_{x_0}(t))\le\alpha$, on a

$$(q \circ f_{x_0})'(t) \le -\beta\, q(f_{x_0}(t))$$

Posons $h(t) = e^{\beta t} q(f_{x_0}(t))$. Aux mêmes instants,

$$
\begin{aligned}
h'(t) &= e^{\beta t}\left((q \circ f_{x_0})'(t) + \beta\, q(f_{x_0}(t))\right) \\
&\le 0
\end{aligned}
$$

Si $q\circ f_{x_0}$ atteignait $\alpha$, il existerait par continuité un premier instant $T>0$ où cette valeur serait atteinte, puisque $q(x_0)<\alpha$.

Sur $[0,T]$, on aurait $q\circ f_{x_0}\le\alpha$, donc $h$ serait décroissante. Il en résulterait

$$\alpha=q(f_{x_0}(T))\le e^{-\beta T}q(x_0)<\alpha,$$

ce qui est impossible. Par continuité, $q\circ f_{x_0}$ reste donc strictement inférieure à $\alpha$ sur $\mathbb{R}_+$. Ainsi $h(t)\le h(0)=q(x_0)$ pour tout $t\ge 0$, y compris si $x_0=0$.

$$\boxed{q(x_0) < \alpha \ \Rightarrow\ \forall t \in \mathbb{R}_+,\ q(f_{x_0}(t)) \le e^{-\beta t}\, q(x_0)}$$

### Q20
#### Solution
Prenons $\widetilde{\alpha} = \sqrt{\alpha/C'} > 0$ (avec $C'$ de Q15). Si $x_0 \in B(0, \widetilde{\alpha})$ (boule ouverte pour $\|\cdot\|$), alors $q(x_0) \le C'\|x_0\|^2 < \alpha$, donc Q18 et Q19 s'appliquent :

$$q(f_{x_0}(t)) \le e^{-\beta t} q(x_0)$$

Avec l'équivalence $c\|\cdot\|^2 \le q(\cdot) \le C'\|\cdot\|^2$ de Q15, pour tout $t \ge 0$ :

$$
\begin{aligned}
c\,\|f_{x_0}(t)\|^2 &\le q(f_{x_0}(t)) \\
&\le e^{-\beta t} q(x_0) \\
&\le C' e^{-\beta t}\|x_0\|^2
\end{aligned}
$$

d'où, avec $C = \sqrt{C'/c} > 0$ et $\gamma = \beta/2 > 0$ :

$$\boxed{\forall x_0 \in B(0, \widetilde{\alpha}),\ \forall t \ge 0,\ \|f_{x_0}(t)\| \le C\, e^{-\gamma t}\,\|x_0\|}$$

**Unicité.** Soient $u,v$ deux solutions de même valeur initiale sur $[0,T]$. Leurs images sont contenues dans une boule fermée sur laquelle la norme de $d\varphi$ est majorée par une constante $L$, par continuité et compacité.

L'inégalité des accroissements finis sur le segment de $v(t)$ à $u(t)$ donne $\|u'(t)-v'(t)\|\le L\|u(t)-v(t)\|$.

Par Cauchy–Schwarz, $(\|u-v\|^2)'=2\langle u-v,u'-v'\rangle\le 2L\|u-v\|^2$. La fonction $t\mapsto e^{-2Lt}\|u(t)-v(t)\|^2$ est donc décroissante, positive ou nulle et nulle en $0$. Ainsi $u=v$ sur tout segment $[0,T]$.

C'est exactement le théorème de Liapounov annoncé, avec trois constantes strictement positives $\widetilde{\alpha}$, $C$ et $\gamma$.

## Bilan

- **Partie A** : en dimension finie, la norme subordonnée existe (compacité de la sphère unité, continuité des applications linéaires) et coïncide avec le supremum sur la sphère unité (homogénéité) ; elle est sous-multiplicative, d'où $\widetilde{u^k} \le \widetilde{u}^{\,k}$, outil utilisé pour la convergence des séries d'endomorphismes (Q1–Q3).
- **Partie B** — Le lemme des noyaux appliqué au polynôme minimal scindé donne la somme directe des sous-espaces caractéristiques (Q4). Les projecteurs $q_i p_i$ ont pour somme l'identité (Q7), d'où $a=\sum_i q_i a_i p_i$ et $e^{ta}=\sum_i q_i e^{ta_i}p_i$ (Q8–Q9).
  Sur chaque bloc, $a_i=\lambda_i\,\mathrm{id}_{E_i}+N_i$ avec $N_i^{m_i}=0$. On obtient une majoration par un polynôme en $|t|$ multiplié par la somme des $e^{t\mathrm{Re}(\lambda_i)}$ (Q10–Q11).
  Les normes d'opérateur réelle et complexe d'une matrice réelle sont égales (Q12). Toutes les solutions convergent vers 0 si et seulement si le spectre est à partie réelle strictement négative (Q13). Dans ce cas, $\widetilde{e^{tu}}_R \le C_2 e^{-\alpha t}$ pour $t\ge 0$ (Q14).
- **Partie C** — Le produit scalaire $b$ est bien défini par Q14. Sa forme quadratique $q(x)=b(x,x)$ est encadrée par deux multiples strictement positifs de $\|x\|^2$ (Q15). L'identité $dq(x)(a(x))=-\|x\|^2$ (Q16) donne $(q\circ f)'=-\|f\|^2+2b(f,\psi(f))$ (Q17).
  Par Cauchy–Schwarz, le terme non linéaire est négligeable près de $0$. Tant que $q(f(t))\le\alpha$, on a $(q\circ f)'(t)\le-\beta q(f(t))$ (Q18).
  Si $q(x_0)<\alpha$, le facteur intégrant exclut toute atteinte du seuil et donne $q(f_{x_0}(t))\le e^{-\beta t}q(x_0)$ (Q19), puis $\|f_{x_0}(t)\|\le Ce^{-\gamma t}\|x_0\|$ (Q20).
- **Pré-requis à revoir** : norme subordonnée et compacité en dimension finie ; lemme des noyaux, sous-espaces caractéristiques, nilpotents ; séries entières d'endomorphismes et spectre ; formes quadratiques, inégalité de Cauchy–Schwarz, méthode du facteur intégrant ; méthode de la fonction de Liapounov.
