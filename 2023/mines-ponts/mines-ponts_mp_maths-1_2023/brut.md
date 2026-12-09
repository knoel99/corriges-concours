# Mines-Ponts MP — Maths 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Mathématiques I (A2023) du concours Mines-Ponts, filière MP, session 2023 (durée 3 h, calculatrice et tout dispositif électronique interdits). Problème unique de 5 pages, en 20 questions et trois parties, consacré au **théorème de stabilité de Liapounov** pour le système différentiel $y' = \varphi(y)$ au voisinage d'un point d'équilibre 0 :

- **Partie A (Q1–Q3)** : étude de la norme subordonnée sur $\mathcal{L}(E)$, $E$ sous-espace vectoriel de $\mathbb{K}^n$ ($\mathbb{K} = \mathbb{R}$ ou $\mathbb{C}$) : existence, axiomes de norme, sous-multiplicativité et majoration de $\widetilde{u^k}$ ;
- **Partie B (Q4–Q14)** : pour $a \in \mathcal{L}(\mathbb{C}^n)$, décomposition de Dunford $\mathbb{C}^n = \bigoplus_i \ker(a - \lambda_i\,\mathrm{id})^{m_i}$, projecteurs $p_i, q_i$, formule $e^{ta} = \sum_i q_i e^{t a_i} p_i$, croissance polynomiale fois exponentielle de $\widetilde{e^{ta}}$, comparaison des normes réelle et complexe, caractérisation spectrale de la convergence vers 0 des solutions, puis décroissance exponentielle quand toutes les valeurs propres sont à partie réelle strictement négative ;
- **Partie C (Q15–Q20)** : démonstration du théorème de Liapounov par la construction du produit scalaire $b(x,y) = \int_0^{+\infty} \langle e^{ta}x, e^{ta}y\rangle\,\mathrm{d}t$, l'identité $dq(x)(a(x)) = -\|x\|^2$, une inégalité différentielle le long des trajectoires et le lemme de Gronwall, aboutissant à la stabilité exponentielle $\|f_{x_0}(t)\| \le C e^{-\gamma t}\|x_0\|$.

**Notions mobilisées** : norme subordonnée, compacité de la sphère unité en dimension finie ; polynôme minimal scindé, lemme des noyaux, décomposition de Dunford, sous-espaces caractéristiques, endomorphisme nilpotent ; séries entières d'endomorphismes ; spectre et partie réelle ; équations différentielles linéaires et exponentielle d'endomorphisme ; produit scalaire, forme quadratique et différentielle, intégration, inégalité de Cauchy–Schwarz, lemme de Gronwall.

**Gestion du temps** : 3 h pour 20 questions, dont beaucoup de questions courtes (Q1–Q3, Q5–Q7, Q15–Q17) ; les questions charnières à ne pas manquer sont Q4, Q9–Q11, Q13–Q14 et Q18–Q20.

**Source** : extraction texte (OCR) de l'énoncé ; l'énoncé ne comporte aucune figure. Quelques formules d'énoncé sont dégradées par l'OCR (notamment le membre de gauche de l'inégalité de la Q18 et le symbole de la troisième constante dans l'énoncé du théorème et en Q20) : les énoncés retenus sont les formes mathématiques usuelles et cohérentes avec la suite du sujet, et chaque point est signalé dans la revue ; aucune valeur ni aucun résultat hors énoncé n'est inventé.

## Partie A — Étude d'une norme sur $\mathcal{L}(E)$

Soit $E$ un sous-espace vectoriel de $\mathbb{K}^n$ et $u$ un endomorphisme de $E$. On s'intéresse au quotient $\|u(x)\|/\|x\|$ pour $x \in E \setminus \{0\}$.

### Q1
#### Solution
**Existence des bornes supérieures.** $E$ est de dimension finie, donc toute application linéaire sur $E$ est continue : il existe $M \ge 0$ tel que $\|u(x)\| \le M\|x\|$ pour tout $x \in E$ (écrire par exemple la matrice de $u$ dans une base orthonormée de $E$). L'ensemble $A = \{\|u(x)\|/\|x\| : x \in E,\ x \neq 0\}$ est donc non vide et majoré par $M$ : $\sup A$ existe dans $\mathbb{R}$. D'autre part, la sphère unité $S = \{x \in E : \|x\| = 1\}$ est compacte (partie fermée bornée d'un espace de dimension finie) et $x \mapsto \|u(x)\|$ est continue, donc $\sup_{x \in S}\|u(x)\|$ existe et est atteint.

**Égalité.** Pour $x \in E \setminus \{0\}$, posons $v = x/\|x\| \in S$. Par linéarité de $u$ et homogénéité de la norme :

$$
\begin{aligned}
\frac{\|u(x)\|}{\|x\|} &= \left\|u\left(\frac{x}{\|x\|}\right)\right\| \\
&= \|u(v)\|
\end{aligned}
$$

Les deux ensembles dont on prend le supremum sont donc égaux, d'où :

$$\boxed{\sup_{x \in E,\, x \neq 0} \frac{\|u(x)\|}{\|x\|} = \sup_{x \in E,\, \|x\| = 1} \|u(x)\|}$$

### Q2
#### Solution
On note $\widetilde{u}$ cette borne supérieure commune.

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
Pour $x \neq 0$ :

$$
\begin{aligned}
\|uv(x)\| &\le \widetilde{u}\,\|v(x)\| \\
&\le \widetilde{u}\,\widetilde{v}\,\|x\|
\end{aligned}
$$

donc $\|uv(x)\|/\|x\| \le \widetilde{u}\,\widetilde{v}$, et en passant au supremum :

$$\boxed{\widetilde{uv} \le \widetilde{u}\,\widetilde{v}}$$

**Majoration de $\widetilde{u^k}$.** Montrons par récurrence sur $k \in \mathbb{N}$ que $\widetilde{u^k} \le \widetilde{u}^{\,k}$. Initialisation ($k = 0$) : $u^0 = \mathrm{id}_E$ et $\widetilde{\mathrm{id}_E} = 1 = \widetilde{u}^{\,0}$. Hérédité : si $\widetilde{u^k} \le \widetilde{u}^{\,k}$, alors par sous-multiplicativité :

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
Le polynôme caractéristique de $a$ est scindé sur $\mathbb{C}$ (d'Alembert–Gauss), donc le polynôme minimal $\mu_a$ de $a$ l'est aussi ; il s'écrit de façon unique :

$$\mu_a(X) = \prod_{i=1}^{r} (X - \lambda_i)^{m_i}$$

avec $r \in \mathbb{N}^*$, des $\lambda_i \in \mathbb{C}$ deux à deux distincts et des $m_i \in \mathbb{N}^*$. Par Cayley–Hamilton, $\mu_a(a) = 0$. Les polynômes $(X - \lambda_i)^{m_i}$ sont deux à deux premiers entre eux, donc le **lemme des noyaux** donne, avec $E_i := \ker\big((a - \lambda_i\,\mathrm{id}_{\mathbb{C}^n})^{m_i}\big)$ :

$$\boxed{\mathbb{C}^n = \bigoplus_{i=1}^{r} E_i}$$

### Q5
#### Solution
Rappel des définitions : pour $x \in \mathbb{C}^n$, décomposé suivant la somme directe en $x = \sum_j x_j$ avec $x_j \in E_j$, on pose $p_i(x) = x_i \in E_i$ et $q_i(x_i) = x_i$ vu dans $\mathbb{C}^n$ (inclusion). Ainsi $p_i \in \mathcal{L}(\mathbb{C}^n, E_i)$, $q_i \in \mathcal{L}(E_i, \mathbb{C}^n)$, et $q_i u p_i$ est un endomorphisme de $\mathbb{C}^n$, nul sur $\bigoplus_{j \neq i} E_j$ et égal à $u$ sur $E_i$.

Pour $x \in \mathbb{C}^n$ :

$$\|q_i u p_i(x)\| = \|u(p_i(x))\| \le \widetilde{u}_i\,\|p_i(x)\|$$

où $\widetilde{u}_i$ est la norme subordonnée sur $\mathcal{L}(E_i)$ pour la norme induite sur $E_i$. La projection $p_i$ est continue (dimension finie), donc bornée : avec $C_i = \widetilde{p_i}_C \ge 0$, on a $\|p_i(x)\| \le C_i\|x\|$ pour tout $x$ (on a même $\widetilde{q_i}_C = 1$). Alors, pour tout $x \neq 0$ :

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
**Produit $p_i q_j$.** Pour $y \in E_j$, $q_j(y) = y$ ; la composante de $y$ dans $E_i$ vaut $y$ si $i = j$ et $0$ sinon (somme directe). Donc :

$$\boxed{p_i q_j = \delta_{ij}\,\mathrm{id}_{E_j}}$$

**Produit $q_i p_i$.** C'est le projecteur $\pi_i$ de $\mathbb{C}^n$ sur $E_i$ parallèlement à $\bigoplus_{j \neq i} E_j$. Comme tout $x$ s'écrit $x = \sum_j q_j p_j(x)$ :

$$\boxed{\sum_{i=1}^{r} q_i p_i = \mathrm{id}_{\mathbb{C}^n}}$$

### Q8
#### Solution
Soit $a_i = p_i a q_i \in \mathcal{L}(E_i)$. Pour $x \in \mathbb{C}^n$, écrivons $x = \sum_{j=1}^{r} q_j p_j(x)$ (Q7). Par linéarité de $a$ :

$$a(x) = \sum_{j=1}^{r} a\,q_j\,p_j(x)$$

Or, d'après Q6, $a$ envoie $E_j$ dans $E_j$, ce qui se traduit par $a q_j = q_j p_j a q_j$ (appliquer les deux membres à $y \in E_j$ : le membre de gauche donne $a(y)$, le membre de droite donne $q_j p_j(a(y)) = a(y)$ puisque $a(y) \in E_j$). Donc :

$$
\begin{aligned}
a(x) &= \sum_{j=1}^{r} q_j\,(p_j a q_j)\,p_j(x) \\
&= \sum_{j=1}^{r} q_j a_j p_j(x)
\end{aligned}
$$

$$\boxed{a = \sum_{i=1}^{r} q_i a_i p_i}$$

### Q9
#### Solution
D'après Q7, $p_i q_j = \delta_{ij}\,\mathrm{id}$, donc pour tous $i, j$ :

$$
\begin{aligned}
(q_i a_i p_i)(q_j a_j p_j) &= q_i a_i (p_i q_j) a_j p_j \\
&= \delta_{ij}\, q_i a_i a_j p_j
\end{aligned}
$$

En développant $a^k = \left(\sum_i q_i a_i p_i\right)^k$ (Q8), les termes croisés disparaissent et il reste, par récurrence sur $k$ :

$$a^k = \sum_{i=1}^{r} q_i a_i^{\,k} p_i$$

La série $\sum_k \frac{t^k}{k!} a^k$ converge normalement sur tout segment de $\mathbb{R}$ car $\widetilde{a^k} \le \widetilde{a}^{\,k}$ (Q3), donc on peut sommer terme à terme :

$$
\begin{aligned}
e^{ta} &= \sum_{k=0}^{+\infty} \frac{t^k}{k!} a^k \\
&= \sum_{i=1}^{r} q_i \left(\sum_{k=0}^{+\infty} \frac{t^k}{k!} a_i^{\,k}\right) p_i
\end{aligned}
$$

$$\boxed{\forall t \in \mathbb{R},\ e^{ta} = \sum_{i=1}^{r} q_i e^{t a_i} p_i}$$

### Q10
#### Solution
Sur $E_i$, posons $N_i = a_i - \lambda_i\,\mathrm{id}_{E_i}$. Par définition de $E_i$, $N_i^{m_i} = 0$ : $N_i$ est nilpotent. Comme $N_i$ commute avec $\mathrm{id}_{E_i}$ :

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
D'après Q9, $e^{ta} = \sum_i q_i e^{t a_i} p_i$, donc par Q5 et Q10, avec $\sigma = \max_{1 \le i \le r} \mathrm{Re}(\lambda_i)$ et $e^{t\,\mathrm{Re}(\lambda_i)} \le e^{t\sigma}$ :

$$
\begin{aligned}
\widetilde{e^{ta}}_C &\le \sum_{i=1}^{r} C_i\,\widetilde{e^{t a_i}}_i \\
&\le \left(\sum_{i=1}^{r} C_i \sum_{k=0}^{m_i-1} \frac{\widetilde{N_i}_i^{\,k}}{k!} |t|^k\right) e^{t\sigma}
\end{aligned}
$$

Posons $P(X) = \sum_{i=1}^{r} C_i \sum_{k=0}^{m_i-1} \frac{\widetilde{N_i}_i^{\,k}}{k!} X^k$ : c'est un polynôme à coefficients réels. Alors :

$$\boxed{\forall t \in \mathbb{R},\ \widetilde{e^{ta}}_C \le P(|t|)\, e^{t\,\max_i \mathrm{Re}(\lambda_i)}}$$

### Q12
#### Solution
Soit $A \in \mathcal{M}_n(\mathbb{R})$ et $t \in \mathbb{R}$. Les endomorphismes $u_A$ de $\mathbb{R}^n$ et $v_A$ de $\mathbb{C}^n$ ont la même matrice $A$ dans la base canonique, donc $e^{t u_A}$ et $e^{t v_A}$ ont la même matrice réelle $B = e^{tA}$. Pour $z = x + iy \in \mathbb{C}^n$ avec $x, y \in \mathbb{R}^n$, comme $B$ est réelle, $Bz = Bx + iBy$ et :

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

**Condition suffisante.** Si toutes les valeurs propres de $A$ ont une partie réelle strictement négative, posons $\sigma = \max_{\lambda \in \mathrm{Sp}(A)} \mathrm{Re}(\lambda) < 0$. D'après Q12 et Q11 :

$$
\begin{aligned}
\widetilde{e^{t u_A}}_R &= \widetilde{e^{t v_A}}_C \\
&\le C P(|t|)\, e^{t\sigma}
\end{aligned}
$$

qui tend vers 0 quand $t \to +\infty$, car l'exponentielle $e^{t\sigma}$ l'emporte sur le polynôme $P(|t|)$. Donc $\|g_{x_0}(t)\| \to 0$ quand $t \to +\infty$, pour tout $x_0 \in \mathbb{R}^n$.

**Condition nécessaire.** Raisonnons par contraposée. Supposons qu'il existe une valeur propre $\lambda = \alpha + i\beta$ avec $\alpha \ge 0$, et soit $z = x + iy \neq 0$ (avec $x, y \in \mathbb{R}^n$) un vecteur propre complexe associé. Alors $e^{tA} z = e^{t\lambda} z$, donc pour tout $t$ :

$$
\begin{aligned}
\|e^{tA} z\|^2 &= e^{2\alpha t}\|z\|^2 \\
&\ge \|z\|^2
\end{aligned}
$$

avec $\|z\|^2 > 0$. Or $A$ étant réelle, $e^{tA} z = e^{tA}x + i\,e^{tA}y$ et $\|e^{tA} z\|^2 = \|e^{tA}x\|^2 + \|e^{tA}y\|^2$. Ainsi $\max(\|g_x(t)\|, \|g_y(t)\|) \ge \|z\|/\sqrt{2} > 0$ pour tout $t$ ; comme $(x, y) \neq (0,0)$, l'un au moins des deux vecteurs réels $x, y$ est non nul et sa trajectoire ne converge pas vers 0.

$$\boxed{\forall x_0 \in \mathbb{R}^n,\ \lim_{t \to +\infty} \|g_{x_0}(t)\| = 0 \iff \mathrm{Sp}(A) \subset \{z \in \mathbb{C} : \mathrm{Re}(z) < 0\}}$$

### Q14
#### Solution
On suppose que toutes les valeurs propres de $A$ ont une partie réelle strictement négative, et on pose $\sigma = \max_{\lambda \in \mathrm{Sp}(A)} \mathrm{Re}(\lambda) < 0$. D'après Q12 et Q11, pour tout $t \in \mathbb{R}$ :

$$\widetilde{e^{t u}}_R \le C P(|t|)\, e^{t\sigma}$$

Choisissons $\alpha = -\sigma/2 > 0$. La fonction $t \mapsto P(t) e^{-\alpha t}$ est continue sur $[0, +\infty[$ et tend vers 0 en $+\infty$, donc $M := \sup_{t \ge 0} P(t) e^{-\alpha t}$ est fini. Pour $t \ge 0$, comme $\sigma = -2\alpha$ :

$$
\begin{aligned}
P(t)\, e^{t\sigma} &= P(t)\, e^{-2\alpha t} \\
&\le M e^{-\alpha t}
\end{aligned}
$$

d'où, avec $C_2 = CM > 0$ :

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

On considère $\varphi : \mathbb{R}^n \to \mathbb{R}^n$ de classe $C^1$ telle que $\varphi(0) = 0$ et $a = d\varphi(0)$ a toutes ses valeurs propres à partie réelle strictement négative. Pour $x_0 \in \mathbb{R}^n$, $f_{x_0}$ désigne la solution de $y' = \varphi(y)$, $y(0) = x_0$, définie sur $\mathbb{R}_+$ (existence admise). On pose $\psi = \varphi - a$, de sorte que $\psi(0) = 0$ et $d\psi(0) = 0$.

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

Pour la minoration, pour $t \in [0,1]$ : $\|x\| = \|e^{-ta} e^{ta}x\| \le e^{t\|a\|}\|e^{ta}x\| \le e^{\|a\|}\|e^{ta}x\|$, donc :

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
$q$ est la forme quadratique associée au produit scalaire $b$, donc $dq(x)(h) = 2b(x, h)$ pour tout $h \in \mathbb{R}^n$. En particulier :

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
(La source OCR dégrade l'énoncé de cette question ; on retient la forme usuelle, cohérente avec Q19, et signalée dans la revue.) Montrons qu'il existe $\alpha, \beta > 0$ tels que, si $q(x_0) \le \alpha$, alors pour tout $t \ge 0$ l'inégalité ci-dessous a lieu.

**Lemme local.** $\psi$ est $C^1$ avec $\psi(0) = 0$ et $d\psi(0) = 0$, donc $\|\psi(x)\| = o(\|x\|)$ quand $x \to 0$ : il existe $\delta > 0$ tel que $\|x\| \le \delta \Rightarrow \|\psi(x)\| \le \frac{1}{4C'}\|x\|$, où $C'$ est la constante de Q15. Par l'inégalité de Cauchy–Schwarz pour $b$ et l'équivalence de Q15, pour $\|x\| \le \delta$ :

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

Posons $\beta = \frac{1}{2C'} > 0$ et $\alpha = c\delta^2$ (avec $c$ de Q15).

**Passage à la trajectoire.** Soit $x_0$ avec $q(x_0) \le \alpha$ ; alors $\|x_0\|^2 \le q(x_0)/c \le \delta^2$. Notons $T = \sup\{t \ge 0 : \forall s \in [0,t],\ \|f_{x_0}(s)\| \le \delta\}$. Sur $[0, T[$, le lemme local s'applique en $x = f_{x_0}(s)$, donc avec Q17 :

$$(q \circ f_{x_0})'(s) \le -\beta\, q(f_{x_0}(s))$$

Le lemme de Gronwall donne, pour $t < T$ : $q(f_{x_0}(t)) \le q(x_0) \le \alpha$, donc $\|f_{x_0}(t)\| \le \delta$. Si $T < +\infty$ et $x_0 \neq 0$, Gronwall donne en fait $q(f_{x_0}(T)) \le e^{-\beta T} q(x_0) < q(x_0) \le c\delta^2$, donc $\|f_{x_0}(T)\| < \delta$, et par continuité de $f_{x_0}$, la trajectoire reste dans la boule un peu au-delà de $T$ : contradiction avec la définition de $T$. Donc $T = +\infty$ (le cas $x_0 = 0$ est trivial, $f_{x_0} \equiv 0$). Ainsi, il existe $\alpha, \beta > 0$ tels que, si $q(x_0) \le \alpha$, alors pour tout $t \ge 0$ :

$$\boxed{-\|f_{x_0}(t)\|^2 + 2b(f_{x_0}(t), \psi(f_{x_0}(t))) \le -\beta\, q(f_{x_0}(t))}$$

### Q19
#### Solution
Fixons $\alpha, \beta$ comme en Q18 et prenons $x_0$ avec $q(x_0) \le \alpha$ et $q(x_0) \neq 0$ (si $q(x_0) = 0$, alors $x_0 = 0$ et $f_{x_0} \equiv 0$, cas trivial). D'après Q17 et Q18, pour tout $t \ge 0$ :

$$(q \circ f_{x_0})'(t) \le -\beta\, q(f_{x_0}(t))$$

Posons $h(t) = e^{\beta t} q(f_{x_0}(t))$. Alors :

$$
\begin{aligned}
h'(t) &= e^{\beta t}\left((q \circ f_{x_0})'(t) + \beta\, q(f_{x_0}(t))\right) \\
&\le 0
\end{aligned}
$$

donc $h$ est décroissante sur $\mathbb{R}_+$, d'où $h(t) \le h(0) = q(x_0)$ pour tout $t \ge 0$ :

$$\boxed{q(x_0) \neq 0 \Rightarrow \forall t \ge 0,\ q(f_{x_0}(t)) \le e^{-\beta t}\, q(x_0)}$$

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

C'est exactement le théorème de Liapounov annoncé, avec trois constantes strictement positives $\widetilde{\alpha}$, $C$ et $\gamma$.

## Bilan

- **Partie A** : en dimension finie, la norme subordonnée existe (compacité de la sphère unité, continuité des applications linéaires) et coïncide avec le supremum sur la sphère unité (homogénéité) ; elle est sous-multiplicative, d'où $\widetilde{u^k} \le \widetilde{u}^{\,k}$, outil utilisé pour la convergence des séries d'endomorphismes (Q1–Q3).
- **Partie B** : décomposition de Dunford via le polynôme minimal scindé et le lemme des noyaux (Q4) ; projecteurs $p_i, q_i$, relations $p_i q_j = \delta_{ij}\mathrm{id}$ et $\sum_i q_i p_i = \mathrm{id}$ (Q7) ; $a = \sum_i q_i a_i p_i$ et $e^{ta} = \sum_i q_i e^{t a_i} p_i$ (Q8–Q9) ; sur chaque sous-espace caractéristique, $a_i = \lambda_i +$ nilpotent d'indice $\le m_i$, d'où $\widetilde{e^{t a_i}}_i \le |e^{t\lambda_i}| \times$ polynôme en $|t|$ (Q10–Q11) ; les normes d'opérateur réelle et complexe d'une matrice réelle sont égales (Q12) ; convergence vers 0 de toutes les solutions si et seulement si le spectre est à partie réelle strictement négative (Q13) ; dans ce cas, décroissance exponentielle $\widetilde{e^{tu}}_R \le C_2 e^{-\alpha t}$ (Q14).
- **Partie C** : le produit scalaire $b(x,y) = \int_0^{+\infty} \langle e^{ta}x, e^{ta}y\rangle\,\mathrm{d}t$ est bien défini et $q = b(\cdot,\cdot)$ est équivalent à $\|\cdot\|^2$ (Q15) ; identité-clé $dq(x)(a(x)) = -\|x\|^2$ (Q16) ; le long d'une trajectoire, $(q \circ f)' = -\|f\|^2 + 2b(f, \psi(f))$ (Q17), et le terme non linéaire $\psi(f)$ est négligeable au voisinage de 0 (car $d\psi(0) = 0$), d'où l'inégalité différentielle $(q \circ f)' \le -\beta\, q \circ f$ (Q18, avec l'argument de bootstrap) ; Gronwall donne $q(f_{x_0}(t)) \le e^{-\beta t} q(x_0)$ (Q19), puis la stabilité exponentielle $\|f_{x_0}(t)\| \le C e^{-\gamma t}\|x_0\|$ (Q20).
- **Pré-requis à revoir** : norme subordonnée et compacité en dimension finie ; lemme des noyaux, décomposition de Dunford, nilpotents ; séries entières d'endomorphismes et spectre ; formes quadratiques, inégalité de Cauchy–Schwarz, lemme de Gronwall ; méthode de la fonction de Liapounov.
- **Limites de la source** : extraction OCR de l'énoncé ; les formules d'énoncé dégradées (Q18, constante de l'exponentielle en Q20 et dans l'énoncé du théorème) ont été retenues dans leur forme mathématique usuelle, sans inventer de résultat ; le détail est dans la revue.
