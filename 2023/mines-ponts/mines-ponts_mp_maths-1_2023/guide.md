# Mines-Ponts MP — Maths 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c7b60c8ddcbfd9b015b46695b582371b41c5d577#diff-d9a05299ba82960f36186c3344e818185d65b3f3b90be269861b9c6c6b94502d) |

## Présentation du sujet

Épreuve de Mathématiques I (A2023) du concours Mines-Ponts, filière MP, session 2023 : **3 heures, calculatrice et tout dispositif électronique interdits**.

Le sujet comporte 5 pages de texte et un seul problème, en **20 questions** réparties en trois parties, qui construit pas à pas le **théorème de stabilité de Liapounov**.

Pour le système différentiel $y' = \varphi(y)$ avec $\varphi\in C^1(\mathbb{R}^n,\mathbb{R}^n)$, $\varphi(0) = 0$ et $d\varphi(0)$ à spectre strictement dans le demi-plan gauche, l'équilibre 0 est **exponentiellement stable**.

Toute solution issue d'un $x_0$ assez voisin vérifie $\|f_{x_0}(t)\| \le C e^{-\gamma t}\|x_0\|$ sur $\mathbb{R}_+$.

**Découpage et notions mobilisées** :

- **Partie A (Q1–Q3)** — *une norme sur $\mathcal{L}(E)$* : définition de la norme subordonnée $\widetilde{u} = \sup_{x\in E\setminus\{0\}}\|u(x)\|/\|x\|$, existence (compacité de la sphère unité en dimension finie), axiomes de norme, sous-multiplicativité $\widetilde{uv} \le \widetilde{u}\,\widetilde{v}$ et conséquence $\widetilde{u^k} \le \widetilde{u}^{\,k}$ ;
- **Partie B (Q4–Q14)** — *le système linéaire* sur $\mathbb{C}^n$ puis $\mathbb{R}^n$. La somme directe des sous-espaces caractéristiques et les projecteurs $q_i p_i$ donnent $e^{ta} = \sum_i q_i e^{t a_i} p_i$. La nilpotence permet de majorer chaque bloc par une exponentielle multipliée par un polynôme en $|t|$. La comparaison des normes réelle et complexe conduit au critère spectral de Q13 puis à la décroissance exponentielle de Q14.
- **Partie C (Q15–Q20)** — *démonstration du théorème* : produit scalaire de Liapounov $b(x,y) = \int_0^{+\infty}\langle e^{ta}x, e^{ta}y\rangle\,dt$, identité $dq(x)(a(x)) = -\|x\|^2$, inégalité différentielle le long des trajectoires grâce à $\psi(x) = \varphi(x) - a(x) = o(\|x\|)$, méthode du facteur intégrant, conclusion exponentielle.

**Difficulté et gestion du temps** : 3 h pour 20 questions, soit 9 minutes par question en moyenne. Beaucoup de questions sont courtes et très classiques (Q1–Q3, Q5–Q7, Q15–Q17) : il faut les enchaîner sans s'arrêter. Les questions charnières, qui portent la démonstration, sont **Q4, Q9, Q10–Q11, Q13–Q14, Q18–Q20** ; la partie C est largement indépendante des parties A et B, hormis le résultat de Q14. **Questions abordables à ne pas laisser passer** : Q1–Q3 (norme subordonnée), Q6–Q7 (stabilité et projecteurs), Q15–Q17 (calcul différentiel direct), Q19 (facteur intégrant). Il faut distinguer la majoration locale de Q18 et le raisonnement par continuité qui la rend applicable à tout instant en Q19.

**Méthode de travail conseillée** : chercher chaque question seul, lire l'indication en cas de blocage, réessayer, puis seulement lire la solution. Les indications ci-dessous sont graduées (de la plus vague à la plus précise) et ne donnent jamais le résultat.

## Partie A — Étude d'une norme sur $\mathcal{L}(E)$

Soit $E$ un sous-espace vectoriel de $\mathbb{K}^n$ ($\mathbb{K} = \mathbb{R}$ ou $\mathbb{C}$) et $u$ un endomorphisme de $E$.
On veut définir une norme « naturelle » sur $\mathcal{L}(E)$.

L'énoncé suppose implicitement $E \neq \{0\}$ en Q1–Q3. Si $E = \{0\}$, les deux ensembles de Q1 sont vides et n'ont pas de borne supérieure réelle. On peut alors attribuer la norme $0$ à l'unique endomorphisme, ce qui vérifie directement Q2 et les inégalités de Q3.

**Rappel de cours.** En dimension finie, toute application linéaire est continue ; la sphère unité $S = \{x : \|x\| = 1\}$ est compacte ; une fonction réelle continue sur un compact non vide est bornée et atteint ses bornes. Une norme sur un espace vectoriel $F$ est une application $N : F \to \mathbb{R}_+$ vérifiant : séparation ($N(x)=0 \Rightarrow x=0$), homogénéité ($N(\lambda x) = |\lambda|N(x)$), inégalité triangulaire.

### Q1
> [!INDICATION]
> Justifier d'abord que les deux bornes supérieures existent : pourquoi la norme de l'image par $u$ atteint-elle un maximum sur la sphère unité ?

> [!INDICATION]
> Pour $x \neq 0$, quel vecteur de la sphère unité est colinéaire à $x$ ? Comparer alors $\|u(x)\|/\|x\|$ à une valeur de $\|u(\cdot)\|$ sur la sphère unité.

#### Solution
$E$ est de dimension finie, donc $u$ est continue : il existe $M \ge 0$ tel que $\|u(x)\| \le M\|x\|$ pour tout $x \in E$.

L'ensemble $A = \{\|u(x)\|/\|x\| : x \neq 0\}$ est non vide et majoré par $M$ : $\sup A$ existe.

La sphère unité $S$ est compacte et $x \mapsto \|u(x)\|$ est continue, donc $\sup_{S}\|u(x)\|$ existe et est atteint.

Pour $x \neq 0$, avec $v = x/\|x\| \in S$ :

$$
\begin{aligned}
\frac{\|u(x)\|}{\|x\|} &= \left\|u\left(\frac{x}{\|x\|}\right)\right\| \\
&= \|u(v)\|
\end{aligned}
$$

Réciproquement, tout $v\in S$ est obtenu en prenant $x=v$. Les deux ensembles de valeurs sont donc égaux, d'où

$$\boxed{\sup_{x \in E,\, x \neq 0} \frac{\|u(x)\|}{\|x\|} = \sup_{x \in E,\, \|x\| = 1} \|u(x)\|}$$

> [!METHODE]
> Norme subordonnée : par homogénéité, il suffit toujours de prendre le sup sur la sphère unité, compacte en dimension finie — c'est ce qui rend la définition utilisable.

### Q2
> [!INDICATION]
> Vérifier les trois axiomes d'une norme pour $\widetilde{u}$. Pour la séparation, utiliser la définition du sup ; pour l'inégalité triangulaire, passer par l'inégalité point par point puis au sup.

#### Solution
**Séparation.** La borne supérieure de quotients positifs ou nuls est positive ou nulle. Si $\widetilde{u} = 0$, alors pour tout $x \neq 0$, $\|u(x)\|/\|x\| \le 0$, donc $u(x) = 0$ et $u = 0$.

**Homogénéité** : pour $\lambda \in \mathbb{K}$ et $x \neq 0$, $\|\lambda u(x)\|/\|x\| = |\lambda|\,\|u(x)\|/\|x\|$, d'où $\widetilde{\lambda u} = |\lambda|\widetilde{u}$.

**Inégalité triangulaire** : pour $x \neq 0$,

$$
\begin{aligned}
\frac{\|(u+v)(x)\|}{\|x\|} &\le \frac{\|u(x)\|}{\|x\|} + \frac{\|v(x)\|}{\|x\|} \\
&\le \widetilde{u} + \widetilde{v}
\end{aligned}
$$

d'où $\widetilde{u+v} \le \widetilde{u} + \widetilde{v}$ au sup. Ainsi $\widetilde{\cdot}$ est une norme sur $\mathcal{L}(E)$.

### Q3
> [!INDICATION]
> Pour la sous-multiplicativité : appliquer la définition de $\widetilde{u}$ au vecteur $v(x)$, puis celle de $\widetilde{v}$.

> [!INDICATION]
> Pour $\widetilde{u^k}$ : récurrence sur $k$, en utilisant la sous-multiplicativité ; ne pas oublier le cas $k = 0$ ($u^0 = \mathrm{id}_E$, de norme 1).

#### Solution
La définition donne $\|u(y)\|\le\widetilde{u}\,\|y\|$ pour $y\ne 0$, et l'inégalité reste vraie pour $y=0$. En l'appliquant à $y=v(x)$, pour $x\neq 0$, on obtient

$$
\begin{aligned}
\|uv(x)\| &\le \widetilde{u}\,\|v(x)\| \\
&\le \widetilde{u}\,\widetilde{v}\,\|x\|
\end{aligned}
$$

donc $\|uv(x)\|/\|x\| \le \widetilde{u}\,\widetilde{v}$, d'où au sup :

$$\boxed{\widetilde{uv} \le \widetilde{u}\,\widetilde{v}}$$

Par récurrence sur $k \in \mathbb{N}$, avec $\widetilde{u^0} = \widetilde{\mathrm{id}_E} = 1$ et $\widetilde{u^{k+1}} \le \widetilde{u}\,\widetilde{u^k}$ :

$$
\begin{aligned}
\widetilde{u^{k+1}} &= \widetilde{u \circ u^k} \\
&\le \widetilde{u}\,\widetilde{u^k} \\
&\le \widetilde{u}^{\,k+1}
\end{aligned}
$$

$$\boxed{\forall k \in \mathbb{N},\ \widetilde{u^k} \le \widetilde{u}^{\,k}}$$

> [!METHODE]
> La majoration des puissances garantit la convergence normale de la série exponentielle sur tout segment (Q9). Pour $|t|\le R$, on compare la norme du terme de rang $k$ à $(R\,\widetilde{u})^k/k!$.

#### Compléments de cours — Partie A (norme subordonnée)

**Continuité des applications linéaires en dimension finie.** Si $E$ est de dimension finie, toute application linéaire $u : E \to F$ est continue. Ici, dans une base orthonormée de $E$, $\|u(x)\| \le \sqrt{n}\max_j\|u(e_j)\|\,\|x\|$. Conséquence : la norme subordonnée $\widetilde{u}$ est finie et atteinte sur la sphère unité (Q1).

**Norme subordonnée usuelle.** On retiendra que $\widetilde{\mathrm{id}} = 1$ et que $\widetilde{\lambda u} = |\lambda|\widetilde{u}$.

**Sous-multiplicativité.** $\widetilde{uv} \le \widetilde{u}\widetilde{v}$ se lit « la norme du composé est au plus le produit des normes » ; par récurrence, $\widetilde{u^k} \le \widetilde{u}^{\,k}$, ce qui rend convergente la série exponentielle $\sum \frac{t^k}{k!} u^k$ (rayon de convergence infini) et permet de sommer terme à terme.

## Partie B — Stabilité en 0 du système linéaire

Dans cette partie, $a$ désigne un endomorphisme de $\mathbb{C}^n$, et l'on s'intéresse aux solutions de $y' = a(y)$, notées $g_{x_0}$, avec $g_{x_0}(t) = e^{ta}x_0$.

**Rappel de cours.** Polynôme minimal $\mu_a$ : polynôme unitaire de plus petit degré qui annule $a$ ; il divise le polynôme caractéristique (Cayley–Hamilton) et a les mêmes facteurs irréductibles, donc il est scindé sur $\mathbb{C}$.

**Lemme des noyaux** : si $P = P_1 \cdots P_r$ avec les $P_i$ deux à deux premiers entre eux et $P(a) = 0$, alors $E = \bigoplus_i \ker P_i(a)$. Pour les facteurs $(X-\lambda_i)^{m_i}$ du polynôme minimal, on obtient la somme directe des sous-espaces caractéristiques.

Un endomorphisme $N$ est nilpotent si $N^m = 0$ pour un certain $m$ ; alors $e^{tN} = \sum_{k=0}^{m-1} \frac{(tN)^k}{k!}$ est un polynôme en $t$.

**Spectre** : $\mathrm{Sp}(a) = \{\lambda_1, \dots, \lambda_r\}$.

### Q4
> [!INDICATION]
> Sur $\mathbb{C}$, comment factoriser le polynôme minimal de $a$ en regroupant les facteurs linéaires de même racine ?

> [!INDICATION]
> Ces facteurs sont deux à deux premiers entre eux et leur produit annule $a$ : appliquer le lemme des noyaux.

#### Solution
Le polynôme minimal $\mu_a$ est scindé sur $\mathbb{C}$ et s'écrit de façon unique à l'ordre des facteurs près :

$$\mu_a(X) = \prod_{i=1}^{r} (X - \lambda_i)^{m_i}$$

avec $r \in \mathbb{N}^*$, les $\lambda_i$ deux à deux distincts et $m_i \in \mathbb{N}^*$. Ses racines sont les valeurs propres de $a$ et, par définition, $\mu_a(a) = 0$.

Les $(X-\lambda_i)^{m_i}$ étant deux à deux premiers entre eux, le lemme des noyaux donne, avec $E_i := \ker\big((a - \lambda_i\,\mathrm{id}_{\mathbb{C}^n})^{m_i}\big)$ :

$$\boxed{\mathbb{C}^n = \bigoplus_{i=1}^{r} E_i}$$

> [!PIEGE]
> $E_i = \ker(a-\lambda_i\mathrm{id})^{m_i}$ est le **sous-espace caractéristique**, qui peut contenir strictement le sous-espace propre $\ker(a-\lambda_i\mathrm{id})$. Ici, $m_i$ est la multiplicité de $\lambda_i$ dans le polynôme minimal. Les multiplicités du polynôme caractéristique conviendraient aussi, par Cayley–Hamilton.

### Q5
> [!INDICATION]
> Que vaut $q_i u p_i(x)$ pour $x \in \mathbb{C}^n$ ? Exprimer sa norme avec la composante $x_i = p_i(x)$, puis majorer $\|x_i\|$ par $C_i\|x\|$.

> [!INDICATION]
> Comment la continuité de $p_i$ permet-elle de choisir une constante $C_i$ indépendante de $u$ ?

#### Solution
$q_i u p_i$ est l'endomorphisme de $\mathbb{C}^n$ qui vaut $u$ sur $E_i$ et $0$ sur $\bigoplus_{j \neq i} E_j$.

Pour $x \in \mathbb{C}^n$ :

$$\|q_i u p_i(x)\| = \|u(p_i(x))\| \le \widetilde{u}_i\,\|p_i(x)\|$$

Posons $C_i = \widetilde{q_i p_i}_C$. Cette constante est finie d'après Q1 et vaut au moins $1$ car $q_i p_i$ fixe les vecteurs de $E_i$, qui contient un vecteur propre non nul associé à $\lambda_i$.

Comme $q_i$ est une inclusion isométrique, $\|p_i(x)\| = \|q_i p_i(x)\| \le C_i\|x\|$. D'où, pour $x \neq 0$, $\|q_i u p_i(x)\|/\|x\| \le C_i\widetilde{u}_i$, et au sup

$$\boxed{\forall u \in \mathcal{L}(E_i),\ \widetilde{q_i u p_i}_C \le C_i\,\widetilde{u}_i}$$

### Q6
> [!INDICATION]
> $a$ commute avec tout polynôme en $a$, en particulier avec $(a - \lambda_i\,\mathrm{id})^{m_i}$ : appliquer cette égalité à un élément $x$ de $E_i$.

#### Solution
Pour $x \in E_i$ :

$$
\begin{aligned}
(a - \lambda_i\,\mathrm{id})^{m_i}(a(x)) &= a\big((a - \lambda_i\,\mathrm{id})^{m_i}(x)\big) \\
&= a(0) \\
&= 0
\end{aligned}
$$

$$\boxed{E_i \text{ est stable par } a}$$

### Q7
> [!INDICATION]
> Pour $y \in E_j$, quelle est la composante de $y$ dans $E_i$ selon la somme directe ? En déduire $p_i q_j$.

> [!INDICATION]
> $q_i p_i$ est un projecteur de $\mathbb{C}^n$ : lequel ? Écrire la décomposition de $x$ et sommer sur $i$ pour exprimer la somme des $q_i p_i$.

#### Solution
Pour $y \in E_j$, $q_j(y) = y$ a pour composante dans $E_i$ : $y$ si $i = j$, $0$ sinon. Donc :

$$
\boxed{p_i q_j =
\begin{cases}
\mathrm{id}_{E_j} & \text{si } i=j,\\
0_{E_j\to E_i} & \text{si } i\neq j.
\end{cases}}
$$

et $q_i p_i = \pi_i$ est le projecteur sur $E_i$ parallèlement à $\bigoplus_{j \neq i} E_j$ ; comme $x = \sum_j q_j p_j(x)$ :

$$\boxed{\sum_{i=1}^{r} q_i p_i = \mathrm{id}_{\mathbb{C}^n}}$$

> [!PIEGE]
> Pour $i \neq j$, le produit $q_i p_j$ n'est pas défini. C'est $p_i q_j$ qui est nul, d'où $(q_i p_i)(q_j p_j)=0$. Les sous-espaces $E_i$ et $E_j$ ne sont pas nécessairement orthogonaux.

### Q8
> [!INDICATION]
> Écrire $x = \sum_j q_j p_j(x)$, appliquer $a$, et utiliser la stabilité de chaque $E_j$ par $a$ (Q6) pour faire entrer $a$ « dans » le projecteur.

> [!INDICATION]
> La relation $a q_j = q_j p_j a q_j$ sur $E_j$ fait apparaître $a_j = p_j a q_j$ ; conclure.

#### Solution
Pour $x \in \mathbb{C}^n$ : $a(x) = \sum_j a q_j p_j(x)$.

Comme $a$ stabilise $E_j$, on a $a q_j = q_j p_j a q_j$ (sur $y \in E_j$, les deux membres valent $a(y)$). Donc, avec $a_j = p_j a q_j$ :

$$
\begin{aligned}
a(x) &= \sum_{j=1}^{r} q_j\,(p_j a q_j)\,p_j(x) \\
&= \sum_{j=1}^{r} q_j a_j p_j(x)
\end{aligned}
$$

$$\boxed{a = \sum_{i=1}^{r} q_i a_i p_i}$$

### Q9
> [!INDICATION]
> Élever la décomposition de Q8 à la puissance $k$ : quels produits croisés $(q_i a_i p_i)(q_j a_j p_j)$ disparaissent grâce à Q7 ?

> [!INDICATION]
> Justifier la sommation terme à terme de $\sum_k \frac{t^k}{k!} a^k$ (Q3), puis reconnaître $e^{t a_i}$.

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

$$a^k = \sum_i q_i a_i^{\,k} p_i.$$

La série $\sum_k \frac{t^k}{k!}a^k$ converge normalement sur tout segment car $\widetilde{a^k} \le \widetilde{a}^{\,k}$ (Q3). Il en va de même pour chaque $a_i$. La somme sur $i$ est finie et $u\mapsto q_i u p_i$ est continue par Q5, d'où

$$
\begin{aligned}
e^{ta} &= \sum_{k=0}^{+\infty}\frac{t^k}{k!}a^k \\
&= \sum_{i=1}^{r} q_i\left(\sum_{k=0}^{+\infty}\frac{t^k}{k!}a_i^{\,k}\right)p_i
\end{aligned}
$$

$$\boxed{\forall t \in \mathbb{R},\ e^{ta} = \sum_{i=1}^{r} q_i e^{t a_i} p_i}$$

> [!METHODE]
> Dans une base adaptée à la somme directe, la matrice de $a$ est diagonale par blocs. On peut donc calculer son exponentielle bloc par bloc.

### Q10
> [!INDICATION]
> Sur $E_i$, poser $N_i = a_i - \lambda_i\,\mathrm{id}_{E_i}$ : que vaut $N_i^{m_i}$ par définition de $E_i$ ?

> [!INDICATION]
> Développer $e^{t a_i} = e^{t\lambda_i} e^{tN_i}$ (les deux commutent), utiliser le nilpotent, puis conclure par sous-multiplicativité (Q3). Quelle est la valeur de $|e^{t\lambda_i}|$ ?

#### Solution
Par Q6 et Q8, $a_i$ est la restriction de $a$ à $E_i$. Ainsi $N_i = a_i-\lambda_i\,\mathrm{id}_{E_i}$ vérifie $N_i^{m_i}=0$.

Comme $N_i$ commute avec $\lambda_i\,\mathrm{id}_{E_i}$,

$$
\begin{aligned}
e^{t a_i} &= e^{t\lambda_i} e^{t N_i} \\
&= e^{t\lambda_i}\sum_{k=0}^{m_i-1}\frac{(tN_i)^k}{k!}
\end{aligned}
$$

d'où, avec $|e^{t\lambda_i}| = e^{t\,\mathrm{Re}(\lambda_i)}$ et $\widetilde{N_i^k}_i \le \widetilde{N_i}_i^{\,k}$ :

$$\boxed{\widetilde{e^{t a_i}}_i \le |e^{t\lambda_i}| \sum_{k=0}^{m_i-1} \frac{|t|^k}{k!}\,\widetilde{N_i}_i^{\,k}}$$

> [!PIEGE]
> La somme s'arrête à $m_i - 1$ (et non $m_i$) car $N_i^{m_i} = 0$ ; ne pas oublier la valeur absolue sur $t$ et le module $|e^{t\lambda_i}| = e^{t\mathrm{Re}\lambda_i}$.

### Q11
> [!INDICATION]
> Majorer $\widetilde{e^{ta}}_C$ en combinant Q9 et Q5 (chaque bloc $q_i e^{ta_i} p_i$), puis Q10.

> [!INDICATION]
> Comment majorer par un même polynôme les facteurs polynomiaux obtenus pour les différents blocs ? Garder les exponentielles dans la somme pour traiter les deux signes de $t$.

#### Solution
Pour chaque $i$, posons

$$P_i(X) = C_i \sum_{k=0}^{m_i-1} \frac{\widetilde{N_i}_i^{\,k}}{k!} X^k.$$

D'après Q9, puis Q5 et Q10, pour tout $t \in \mathbb{R}$,

$$
\begin{aligned}
\widetilde{e^{ta}}_C &\le \sum_{i=1}^{r} \widetilde{q_i e^{ta_i} p_i}_C \\
&\le \sum_{i=1}^{r} C_i \widetilde{e^{t a_i}}_i \\
&\le \sum_{i=1}^{r} P_i(|t|)\, e^{t\,\mathrm{Re}(\lambda_i)}
\end{aligned}
$$

Le polynôme $P = \sum_{i=1}^r P_i$ est à coefficients réels positifs ou nuls. Pour $s \ge 0$, chaque $P_i(s)$ est majoré par $P(s)$. On obtient donc

$$\boxed{\forall t \in \mathbb{R},\ \widetilde{e^{ta}}_C \le P(|t|)\sum_{i=1}^r e^{t\,\mathrm{Re}(\lambda_i)}}$$

Pour $t \ge 0$, posons $\sigma = \max_i \mathrm{Re}(\lambda_i)$. En majorant chaque exponentielle par $e^{t\sigma}$ dans la somme pondérée par les $P_i(t)$, on obtient aussi

$$\widetilde{e^{ta}}_C \le P(t)\,e^{t\sigma}.$$

> [!METHODE]
> Pour $t<0$, l'ordre des parties réelles s'inverse quand on les multiplie par $t$. C'est alors la partie réelle minimale qui donne la plus grande exponentielle.

### Q12
> [!INDICATION]
> Pour une matrice réelle $B$ et un vecteur complexe $z = x + iy$, écrire $Bz = Bx + iBy$ et calculer $\|Bz\|^2$ en fonction de $\|Bx\|$ et $\|By\|$.

> [!INDICATION]
> En restreignant le supremum aux vecteurs réels, quelle comparaison obtient-on entre les deux normes ?

#### Solution
Soit $B = e^{tA}$, matrice réelle commune à $e^{tu_A}$ et $e^{tv_A}$. Pour $z = x + iy \in \mathbb{C}^n$ avec $x,y$ réels,

$$
\begin{aligned}
\|Bz\|^2 &= \|Bx\|^2 + \|By\|^2 \\
&\le \widetilde{B}_R^{\,2}(\|x\|^2+\|y\|^2) \\
&= \widetilde{e^{tu_A}}_R^{\,2}\,\|z\|^2
\end{aligned}
$$

donc $\widetilde{e^{tv_A}}_C \le \widetilde{e^{tu_A}}_R$ ; l'inclusion $\mathbb{R}^n \subset \mathbb{C}^n$ donne l'inégalité inverse. La constante $C = 1$ convient donc puisque

$$\boxed{\widetilde{e^{t u_A}}_R = \widetilde{e^{t v_A}}_C}$$

### Q13
> [!INDICATION]
> Écrire $g_{x_0}(t) = e^{tu_A}x_0$ et majorer $\|g_{x_0}(t)\|$ par la norme d'opérateur.

> [!INDICATION]
> Pour la condition suffisante, si $\sigma = \max \mathrm{Re}(\mathrm{Sp}(A)) < 0$, utiliser Q11 + Q12 pour montrer que $\widetilde{e^{tu_A}}_R \to 0$ (polynôme fois exponentielle décroissante).

> [!INDICATION]
> Pour la condition nécessaire, raisonner par contraposée. S'il existe une valeur propre $\lambda = \alpha + i\beta$ avec $\alpha \ge 0$, prendre un vecteur propre complexe $z = x + iy \neq 0$ ; utiliser $e^{tA}z = e^{t\lambda}z$ et la décomposition $\|e^{tA}z\|^2 = \|e^{tA}x\|^2 + \|e^{tA}y\|^2$ pour exhiber un vecteur réel dont la trajectoire ne tend pas vers 0.

#### Solution
On a $g_{x_0}(t)=e^{tu_A}x_0$, donc $\|g_{x_0}(t)\| \le \widetilde{e^{tu_A}}_R\|x_0\|$.

**Condition suffisante.** Si $\sigma = \max_{\lambda\in\mathrm{Sp}(A)}\mathrm{Re}(\lambda) < 0$, Q12 et Q11 donnent pour $t\ge 0$ la majoration $\widetilde{e^{tu_A}}_R \le P(t)e^{t\sigma}$.

Le majorant tend vers $0$ en $+\infty$, donc $\|g_{x_0}(t)\| \to 0$ pour tout $x_0$.

**Condition nécessaire.** Si $\lambda = \alpha+i\beta \in \mathrm{Sp}(A)$ avec $\alpha \ge 0$ et si $z = x+iy \neq 0$ est un vecteur propre associé, alors $e^{tA}z=e^{t\lambda}z$. Pour $t\ge 0$,

$$
\begin{aligned}
\|g_x(t)\|^2+\|g_y(t)\|^2 &= \|e^{tA}z\|^2\\
&= e^{2\alpha t}\|z\|^2 \\
&\ge \|z\|^2 > 0.
\end{aligned}
$$

Ainsi $\max(\|g_x(t)\|,\|g_y(t)\|) \ge \|z\|/\sqrt{2}$. Les deux trajectoires réelles ne peuvent donc pas tendre toutes deux vers $0$. On a bien

$$\boxed{\left(\forall x_0 \in \mathbb{R}^n,\ \lim_{t \to +\infty} \|g_{x_0}(t)\| = 0\right) \iff \mathrm{Sp}(A) \subset \{z \in \mathbb{C} : \mathrm{Re}(z) < 0\}}$$

> [!PIEGE]
> Si $\alpha = 0$, la norme de $e^{tA}z$ reste constante et non nulle. Pour $\lambda = 0$, la trajectoire elle-même est constante. Seule l'absence de convergence vers $0$ importe ici.

### Q14
> [!INDICATION]
> Réutiliser Q11 + Q12 avec $\sigma = \max \mathrm{Re}(\mathrm{Sp}(A)) < 0$ : sur $\mathbb{R}_+$, il s'agit de majorer le produit $P(t)e^{t\sigma}$ par une exponentielle décroissante pure.

> [!INDICATION]
> Choisir $\alpha = -\sigma/2$ et utiliser que $P(t)e^{-\alpha t}$ est bornée sur $\mathbb{R}_+$ (continue, tend vers 0 en $+\infty$). Conclure aussi la majoration de $\|g_{x_0}(t)\|$.

#### Solution
Pour tout $t\ge 0$, Q11 et Q12 donnent $\widetilde{e^{tu}}_R \le P(t)e^{t\sigma}$. Posons $\alpha = -\sigma/2 > 0$.

Comme $t\mapsto P(t)e^{-\alpha t}$ est continue sur $\mathbb{R}_+$ et tend vers $0$ en $+\infty$, son supremum $M$ est fini. Pour $t \ge 0$, on obtient

$$
\begin{aligned}
P(t)e^{t\sigma} &= P(t)e^{-2\alpha t} \\
&\le M e^{-\alpha t}
\end{aligned}
$$

donc avec $C_2 = M \ge P(0)>0$,

$$\boxed{\forall t \ge 0,\ \widetilde{e^{tu}}_R \le C_2 e^{-\alpha t}}$$

et par conséquent, pour $t \ge 0$ :

$$
\begin{aligned}
\|g_{x_0}(t)\| &= \|e^{tu}x_0\| \\
&\le \widetilde{e^{tu}}_R\|x_0\| \\
&\le C_2 e^{-\alpha t}\|x_0\|
\end{aligned}
$$

$$\boxed{\forall t \ge 0,\ \|g_{x_0}(t)\| \le C_2 e^{-\alpha t}\|x_0\|}$$

> [!METHODE]
> Lorsque $\sigma < 0$, on peut majorer $P(t)e^{t\sigma}$ sur $\mathbb{R}_+$ par une constante fois une exponentielle qui décroît moins vite. La moitié du taux de décroissance suffit ici à compenser la croissance du polynôme.

#### Compléments de cours — Partie B (stabilité du système linéaire)

**Sous-espaces caractéristiques.** Pour $a \in \mathcal{L}(\mathbb{C}^n)$ de polynôme minimal $\mu_a = \prod (X-\lambda_i)^{m_i}$, on a $\mathbb{C}^n = \bigoplus_i E_i$ avec $E_i = \ker((a-\lambda_i\mathrm{id})^{m_i})$.

Comme $a$ stabilise chaque $E_i$, il commute avec les projecteurs $\pi_i = q_i p_i$. Sur $E_i$, on a $a_i = \lambda_i\mathrm{id}_{E_i} + N_i$ avec $N_i$ nilpotent.

**Exponentielle d'un endomorphisme.** $e^{ta} = \sum_k \frac{t^k}{k!}a^k$, série entière de rayon infini en dimension finie (grâce à $\widetilde{a^k} \le \widetilde{a}^{\,k}$). Si $a = \bigoplus_i a_i$ (blocs), alors $e^{ta} = \bigoplus_i e^{ta_i}$ (Q9).

**Croissance de $e^{ta}$.** Pour $t \ge 0$, on a $\widetilde{e^{ta}}_C \le P(t)e^{t\sigma}$ avec $\sigma = \max_i \mathrm{Re}(\lambda_i)$ (Q11). Les parties nilpotentes ne produisent que des facteurs polynomiaux. Si $\sigma < 0$, on a décroissance exponentielle sur $\mathbb{R}_+$ (Q14).

**Stabilité linéaire.** L'équilibre nul de $y'=Ay$ est stable si, pour tout $\varepsilon>0$, il existe $\delta>0$ tel que $\|x_0\|<\delta$ entraîne $\|e^{tA}x_0\|<\varepsilon$ pour tout $t\ge 0$.

Il est asymptotiquement stable s'il est stable et si les trajectoires issues d'un voisinage de $0$ tendent vers $0$. Il est **exponentiellement stable** s'il existe $C,\gamma>0$ tels que $\|e^{tA}x_0\| \le C e^{-\gamma t}\|x_0\|$ pour tout $x_0$ et tout $t\ge 0$.

D'après Q13 et Q14, si toutes les solutions tendent vers $0$, le spectre est à partie réelle strictement négative et l'équilibre est exponentiellement stable. Réciproquement, la majoration exponentielle entraîne la convergence vers $0$.

**Comparaison réel/complexe.** Pour une matrice réelle, les normes subordonnées sur $\mathbb{R}^n$ et sur $\mathbb{C}^n$ (normes euclidiennes) sont égales (Q12) : complexifier ne change pas la norme d'opérateur d'une matrice réelle.

## Partie C — Démonstration du théorème de Liapounov

On considère $\varphi : \mathbb{R}^n \to \mathbb{R}^n$ de classe $C^1$, $\varphi(0) = 0$, $a = d\varphi(0)$ à spectre strictement dans le demi-plan gauche.

Pour $x_0 \in \mathbb{R}^n$, $f_{x_0}$ est une solution de $y' = \varphi(y)$, $y(0) = x_0$ sur $\mathbb{R}_+$ (existence admise).

On pose $\psi = \varphi - a$. Avec les notations du sujet, $\varepsilon(y)(t)=\psi(y(t))$.

**Rappel de cours.** Si $b$ est un produit scalaire et $q(x) = b(x,x)$ sa forme quadratique, alors $dq(x)(h) = 2b(x,h)$. **Inégalité de Cauchy–Schwarz** : $|b(x,y)| \le \sqrt{q(x)q(y)}$.

**Facteur intégrant.** Si $h' \le -\beta h$ sur $\mathbb{R}_+$ avec $h \ge 0$, alors $h(t) \le e^{-\beta t}h(0)$ (dériver $e^{\beta t}h(t)$).

**DL à l'origine** : $\psi(0)=0$ et $d\psi(0)=0$ entraînent $\|\psi(x)\| = o(\|x\|)$ quand $x \to 0$. Idée directrice de la partie C : construire une « fonction de Liapounov » $q$ qui décroît strictement le long des trajectoires au voisinage de $0$, hors de l'équilibre.

### Q15
> [!INDICATION]
> Pour la convergence de l'intégrale : majorer $|\langle e^{ta}x, e^{ta}y\rangle|$ grâce à la décroissance exponentielle de Q14.

> [!INDICATION]
> Pour le caractère de produit scalaire : bilinéarité et symétrie sont évidentes ; pour la positivité, que vaut l'intégrande en $t = 0$ si $x \neq 0$ ?

> [!INDICATION]
> Montrer en outre que $q$ est équivalente à $\|\cdot\|^2$ : majorer $q(x)$ par l'intégrale de $C_2^2e^{-2\alpha t}\|x\|^2$, et minorer en restreignant à $[0,1]$ et en écrivant $x = e^{-ta}e^{ta}x$.

#### Solution
D'après Q14, $\|e^{ta}\| \le C_2 e^{-\alpha t}$ pour $t \ge 0$, donc :

$$|\langle e^{ta}x, e^{ta}y\rangle| \le C_2^2 e^{-2\alpha t}\|x\|\|y\|$$

intégrable sur $[0,+\infty[$ : $b(x,y) = \int_0^{+\infty}\langle e^{ta}x, e^{ta}y\rangle\,\mathrm{d}t$ est bien définie. Bilinéarité et symétrie viennent de $\langle\cdot,\cdot\rangle$.

Si $x \neq 0$, l'intégrande de $b(x,x)$ est continu, positif ou nul et vaut $\|x\|^2 > 0$ en $t=0$, donc $b(x,x) > 0$.

Ainsi $b$ est un produit scalaire, de forme quadratique $q$. De plus :

$$
\begin{aligned}
q(x) &\le \frac{C_2^2}{2\alpha}\|x\|^2
\end{aligned}
$$

Pour les endomorphismes, $\|\cdot\|$ désigne ici la norme subordonnée. Par la série exponentielle et Q3, $\|e^{-ta}\|\le e^{t\|a\|}$ pour $t\ge 0$.

Pour $t \in [0,1]$, on a donc $\|x\| = \|e^{-ta}e^{ta}x\| \le e^{\|a\|}\|e^{ta}x\|$, d'où

$$
\begin{aligned}
q(x) &\ge \int_0^1 \|e^{ta}x\|^2\,\mathrm{d}t \\
&\ge e^{-2\|a\|}\|x\|^2
\end{aligned}
$$

Autrement dit, il existe $c = e^{-2\|a\|} > 0$ et $C' = C_2^2/(2\alpha) > 0$ tels que, pour tout $x$ :

$$
\begin{aligned}
c\|x\|^2 &\le q(x) \\
q(x) &\le C'\|x\|^2
\end{aligned}
$$

> [!METHODE]
> C'est le **produit scalaire de Liapounov** : on « transporte » la décroissance exponentielle du flot linéaire $e^{ta}$ dans un produit scalaire sur $\mathbb{R}^n$, ce qui préparera une fonction de Liapounov pour le système non linéaire.

### Q16
> [!INDICATION]
> Quelle est la différentielle de la forme quadratique $q$ associée à $b$ ?

> [!INDICATION]
> Remarquer que $\frac{\mathrm{d}}{\mathrm{d}t}\|e^{ta}x\|^2 = 2\langle e^{ta}x, e^{ta}ax\rangle$, puis intégrer de 0 à $+\infty$ (la borne en $+\infty$ vaut 0 par Q14).

#### Solution
Par bilinéarité et symétrie, $q(x+h)=q(x)+2b(x,h)+q(h)$. Or $q(h)\le C'\|h\|^2$ d'après Q15, donc $dq(x)(h)=2b(x,h)$. Comme $\frac{\mathrm{d}}{\mathrm{d}t}(e^{ta}x) = e^{ta}a(x)$ et que $e^{ta}x$ tend vers $0$ d'après Q14, on obtient

$$
\begin{aligned}
dq(x)(a(x)) &= 2b(x,a(x)) \\
&= \int_0^{+\infty} \frac{\mathrm{d}}{\mathrm{d}t}\|e^{ta}x\|^2\,\mathrm{d}t \\
&= \lim_{T\to+\infty}\|e^{Ta}x\|^2 - \|x\|^2 \\
&= -\|x\|^2
\end{aligned}
$$

$$\boxed{\forall x,\ dq(x)(a(x)) = 2b(x, a(x)) = -\|x\|^2}$$

> [!METHODE]
> Identité-clé de toute la partie C : le flot linéaire fait décroître strictement $q$ ($dq(x)(a(x)) < 0$ pour $x \neq 0$). C'est la version « infinitésimale » de la décroissance de $q(e^{ta}x)$.

### Q17
> [!INDICATION]
> Écrire $f_{x_0}'(t) = \varphi(f_{x_0}(t)) = a(f_{x_0}(t)) + \psi(f_{x_0}(t))$ et dériver $q \circ f_{x_0}$ par la règle de la chaîne.

> [!INDICATION]
> Appliquer Q16 au premier terme ; que donne $dq(x)(h) = 2b(x,h)$ au second ?

#### Solution
Par la chaîne et Q16 :

$$
\begin{aligned}
(q\circ f_{x_0})'(t) &= dq(f_{x_0}(t))(a(f_{x_0}(t))) + dq(f_{x_0}(t))(\psi(f_{x_0}(t)))
\end{aligned}
$$

$$\boxed{\forall t \ge 0,\ (q\circ f_{x_0})'(t) = -\|f_{x_0}(t)\|^2 + 2b(f_{x_0}(t), \psi(f_{x_0}(t)))}$$

### Q18
> [!INDICATION]
> Que donnent $\psi(0)=0$ et $d\psi(0)=0$ pour la taille de $\|\psi(x)\|$ par rapport à $\|x\|$ au voisinage de $0$ ?

> [!INDICATION]
> Appliquer Cauchy–Schwarz pour $b$ à $b(x,\psi(x))$, puis utiliser la majoration de Q15 pour les deux facteurs. Quelle part du terme négatif peut-on ainsi conserver ?

> [!INDICATION]
> Comment choisir $\alpha$ pour que $q(x)\le\alpha$ assure que $x$ appartient à la boule où cette estimation est valable ?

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

> [!PIEGE]
> L'hypothèse de Q18 porte sur la valeur de $q$ à l'instant $t$. C'est en Q19 qu'il faudra vérifier qu'une petite valeur initiale suffit pour rester sous le seuil.

### Q19
> [!INDICATION]
> Si $q\circ f_{x_0}$ atteint $\alpha$, considérer le premier instant où cela se produit. Sur quel intervalle peut-on alors appliquer Q18 ?

> [!INDICATION]
> Dériver $h(t)=e^{\beta t}q(f_{x_0}(t))$ sur cet intervalle. Que peut-on en déduire au premier instant où le seuil serait atteint ?

#### Solution
Fixons $\alpha,\beta$ comme en Q18 et supposons $q(x_0)<\alpha$. D'après Q17 et Q18, à tout instant $t\ge 0$ où $q(f_{x_0}(t))\le\alpha$, on a

$$(q\circ f_{x_0})'(t)\le -\beta\, q(f_{x_0}(t)).$$

Posons $h(t)=e^{\beta t}q(f_{x_0}(t))$. Aux mêmes instants,

$$
\begin{aligned}
h'(t) &= e^{\beta t}((q\circ f_{x_0})'(t) + \beta q(f_{x_0}(t))) \\
&\le 0
\end{aligned}
$$

Si $q\circ f_{x_0}$ atteignait $\alpha$, il existerait par continuité un premier instant $T>0$ où cette valeur serait atteinte, puisque $q(x_0)<\alpha$.

Sur $[0,T]$, on aurait $q\circ f_{x_0}\le\alpha$, donc $h$ serait décroissante. Il en résulterait

$$\alpha=q(f_{x_0}(T))\le e^{-\beta T}q(x_0)<\alpha,$$

ce qui est impossible. Par continuité, $q\circ f_{x_0}$ reste donc strictement inférieure à $\alpha$ sur $\mathbb{R}_+$. Ainsi $h(t)\le h(0)=q(x_0)$ pour tout $t\ge 0$, y compris si $x_0=0$.

$$\boxed{q(x_0) < \alpha \ \Rightarrow\ \forall t \in \mathbb{R}_+,\ q(f_{x_0}(t)) \le e^{-\beta t}\, q(x_0)}$$

> [!METHODE]
> L'hypothèse stricte $q(x_0)<\alpha$ garantit qu'un premier instant d'atteinte du seuil serait strictement positif. L'argument s'applique aussi à $x_0=0$ sans division par $q(x_0)$.

### Q20
> [!INDICATION]
> Choisir $\widetilde{\alpha}$ tel que $\|x_0\| < \widetilde{\alpha} \Rightarrow q(x_0) < \alpha$ : utiliser la majoration $q(x) \le C'\|x\|^2$ de Q15.

> [!INDICATION]
> Combiner Q19 avec l'équivalence $c\|\cdot\|^2 \le q(\cdot) \le C'\|\cdot\|^2$ pour passer de $q(f_{x_0}(t)) \le e^{-\beta t}q(x_0)$ à une inégalité sur $\|f_{x_0}(t)\|$. Quelles constantes $C$ et $\gamma$ obtient-on ?

#### Solution
Avec $\widetilde{\alpha} = \sqrt{\alpha/C'}$, tout $x_0 \in B(0,\widetilde{\alpha})$ vérifie $q(x_0)\le C'\|x_0\|^2<\alpha$. D'après Q15 et Q19, pour $t \ge 0$,

$$
\begin{aligned}
c\|f_{x_0}(t)\|^2 &\le q(f_{x_0}(t)) \\
&\le e^{-\beta t}q(x_0) \\
&\le C'e^{-\beta t}\|x_0\|^2
\end{aligned}
$$

d'où, avec $C = \sqrt{C'/c} > 0$ et $\gamma = \beta/2 > 0$ :

$$\boxed{\forall x_0 \in B(0,\widetilde{\alpha}),\ \forall t \ge 0,\ \|f_{x_0}(t)\| \le C e^{-\gamma t}\|x_0\|}$$

**Unicité.** Soient $u,v$ deux solutions de même valeur initiale sur $[0,T]$. Leurs images sont contenues dans une boule fermée sur laquelle la norme de $d\varphi$ est majorée par une constante $L$, par continuité et compacité.

L'inégalité des accroissements finis sur le segment de $v(t)$ à $u(t)$ donne $\|u'(t)-v'(t)\|\le L\|u(t)-v(t)\|$.

Par Cauchy–Schwarz, $(\|u-v\|^2)'=2\langle u-v,u'-v'\rangle\le 2L\|u-v\|^2$. La fonction $t\mapsto e^{-2Lt}\|u(t)-v(t)\|^2$ est donc décroissante, positive ou nulle et nulle en $0$. Ainsi $u=v$ sur tout segment $[0,T]$.

C'est le théorème de Liapounov annoncé avec les trois constantes strictement positives $\widetilde{\alpha}$, $C$ et $\gamma$.

> [!METHODE]
> On construit le produit scalaire $b$ à partir du système linéaire, puis on pose $q(x)=b(x,x)$. Cauchy–Schwarz permet de contrôler le terme non linéaire près de $0$. On vérifie ensuite que la trajectoire reste dans cette région avant de revenir à la norme usuelle.

#### Compléments de cours — Partie C (fonction de Liapounov et stabilité)

**Fonction de Liapounov.** Ici, $q(0)=0$ et $q(x)>0$ pour $x\ne 0$. La relation $dq(x)(a(x))=-\|x\|^2$ de Q16 et le contrôle du terme non linéaire en Q18 donnent $dq(x)(\varphi(x))\le -\beta q(x)$ lorsque $q(x)\le\alpha$. La dérivée le long du système est donc strictement négative dans cette région hors de l'équilibre.

**Construction du produit scalaire adapté.** $b(x,y) = \int_0^{+\infty}\langle e^{ta}x, e^{ta}y\rangle\,\mathrm{d}t$ est un produit scalaire pour lequel le flot linéaire est contractant ; c'est l'ingrédient qui rend $dq(x)(a(x)) = -\|x\|^2$ exacte (et pas seulement $\le -c\|x\|^2$).

**Lemme de Gronwall (forme différentielle).** Si $h : \mathbb{R}_+ \to \mathbb{R}_+$ est $C^1$ et $h' \le -\beta h$, alors $h(t) \le e^{-\beta t}h(0)$ : poser $h(t) = e^{-\beta t}g(t)$, alors $g' = e^{\beta t}(h' + \beta h) \le 0$.

De même, si $h' \le \beta h$ avec $\beta > 0$, on dérive $e^{-\beta t}h(t)$ pour obtenir $h(t) \le e^{\beta t}h(0)$.

**Équivalence de normes en dimension finie.** Toutes les normes sont équivalentes ; ici on a montré directement $c\|x\|^2 \le q(x) \le C'\|x\|^2$, ce qui permet de conclure en norme euclidienne à partir de $q$ (Q20).

**Stabilité exponentielle.** La conclusion $\|f_{x_0}(t)\| \le C e^{-\gamma t}\|x_0\|$ pour $x_0$ dans une boule est plus forte que la simple stabilité asymptotique : elle dit que la convergence est uniforme et géométrique au voisinage de 0.

## Bilan

**Méthodes à retenir** :

- **Norme subordonnée** (Q1–Q3) : existence par compacité de la sphère unité en dimension finie, égalité des deux sup par homogénéité, sous-multiplicativité $\widetilde{uv} \le \widetilde{u}\widetilde{v}$ et $\widetilde{u^k} \le \widetilde{u}^{\,k}$ (qui rend convergente la série exponentielle, Q9).
- **Sous-espaces caractéristiques** (Q4–Q11) — Le lemme des noyaux appliqué au polynôme minimal scindé donne la somme directe des sous-espaces caractéristiques (Q4). Les projecteurs $q_i p_i$ ont pour somme l'identité (Q7), d'où $a=\sum_i q_i a_i p_i$ et $e^{ta}=\sum_i q_i e^{ta_i}p_i$ (Q8–Q9).
  Sur chaque bloc, $a_i=\lambda_i\,\mathrm{id}_{E_i}+N_i$ avec $N_i^{m_i}=0$. On obtient une majoration par un polynôme en $|t|$ multiplié par la somme des $e^{t\mathrm{Re}(\lambda_i)}$ (Q10–Q11).
- **Passage réel/complexe et stabilité linéaire** (Q12–Q14) : les normes réelle et complexe d'une matrice réelle sont égales ; $\lim_{t\to+\infty}g_{x_0}(t) = 0$ pour tout $x_0$ ssi $\mathrm{Sp}(A) \subset \{\mathrm{Re} < 0\}$ ; dans ce cas $\widetilde{e^{tu}}_R \le C_2 e^{-\alpha t}$ sur $\mathbb{R}_+$ (polynôme absorbé par l'exponentielle).
- **Méthode de Liapounov** (Q15–Q20) — Le produit scalaire $b$ est bien défini par Q14. Sa forme quadratique $q(x)=b(x,x)$ est encadrée par deux multiples strictement positifs de $\|x\|^2$ (Q15). L'identité $dq(x)(a(x))=-\|x\|^2$ (Q16) donne $(q\circ f)'=-\|f\|^2+2b(f,\psi(f))$ (Q17).
  Par Cauchy–Schwarz, le terme non linéaire est négligeable près de $0$. Tant que $q(f(t))\le\alpha$, on a $(q\circ f)'(t)\le-\beta q(f(t))$ (Q18).
  Si $q(x_0)<\alpha$, le facteur intégrant exclut toute atteinte du seuil et donne $q(f_{x_0}(t))\le e^{-\beta t}q(x_0)$ (Q19), puis $\|f_{x_0}(t)\|\le Ce^{-\gamma t}\|x_0\|$ (Q20).

**Pré-requis à revoir** : norme subordonnée et compacité en dimension finie ; polynôme minimal, lemme des noyaux, sous-espaces caractéristiques, nilpotents ; séries entières d'endomorphismes, spectre ; formes quadratiques et différentielle, inégalité de Cauchy–Schwarz, méthode du facteur intégrant ; stabilité des systèmes linéaires (définitions et critères spectraux).

**Questions classiques transposables à d'autres sujets** : Q3 (sous-multiplicativité et convergence de $\sum \frac{t^k}{k!}u^k$) ; Q4 (lemme des noyaux) ; Q9 (exponentielle par blocs) ; Q11 (croissance polynomiale × exponentielle de $e^{tA}$) ; Q13 (critère spectral de convergence) ; Q14 (décroissance exponentielle) ; Q15–Q16 (produit scalaire de Liapounov) ; Q18 (absorption du terme non linéaire au voisinage d'un équilibre) ; Q19–Q20 (facteur intégrant et stabilité exponentielle).
