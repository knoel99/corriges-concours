# Mines-Ponts MP — Maths 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Mathématiques I (A2023) du concours Mines-Ponts, filière MP, session 2023 : **3 heures, calculatrice et tout dispositif électronique interdits**. Le sujet comporte 5 pages de texte et un seul problème, en **20 questions** réparties en trois parties, qui construit pas à pas le **théorème de stabilité de Liapounov** : pour le système différentiel $y' = \varphi(y)$ avec $\varphi(0) = 0$ et $d\varphi(0)$ à spectre strictement dans le demi-plan gauche, l'équilibre 0 est **exponentiellement stable**, au sens où toute solution issue d'un $x_0$ assez voisin vérifie $\|f_{x_0}(t)\| \le C e^{-\gamma t}\|x_0\|$ sur $\mathbb{R}_+$.

**Découpage et notions mobilisées** :

- **Partie A (Q1–Q3)** — *une norme sur $\mathcal{L}(E)$* : définition de la norme subordonnée $\widetilde{u} = \sup \|u(x)\|/\|x\|$, existence (compacité de la sphère unité en dimension finie), axiomes de norme, sous-multiplicativité $\widetilde{uv} \le \widetilde{u}\,\widetilde{v}$ et conséquence $\widetilde{u^k} \le \widetilde{u}^{\,k}$ ;
- **Partie B (Q4–Q14)** — *le système linéaire* $y' = a(y)$ sur $\mathbb{C}^n$ puis $\mathbb{R}^n$ : décomposition de Dunford $\mathbb{C}^n = \bigoplus_i \ker(a-\lambda_i\,\mathrm{id})^{m_i}$ (lemme des noyaux, polynôme minimal scindé), projecteurs $p_i, q_i$, formule $e^{ta} = \sum_i q_i e^{t a_i} p_i$, minoration par nilpotent ($\|e^{t a_i}\|_i \le |e^{t\lambda_i}| \times$ polynôme en $|t|$), croissance globale $\widetilde{e^{ta}}_C \le P(|t|) e^{t\sigma}$, égalité des normes réelle et complexe, caractérisation spectrale de la convergence vers 0 (Q13), décroissance exponentielle si $\sigma < 0$ (Q14) ;
- **Partie C (Q15–Q20)** — *démonstration du théorème* : produit scalaire de Liapounov $b(x,y) = \int_0^{+\infty}\langle e^{ta}x, e^{ta}y\rangle\,dt$, identité $dq(x)(a(x)) = -\|x\|^2$, inégalité différentielle le long des trajectoires grâce à $\psi = \varphi - a = o(\|x\|)$, lemme de Gronwall, conclusion exponentielle.

**Difficulté et gestion du temps** : 3 h pour 20 questions, soit 9 minutes par question en moyenne. Beaucoup de questions sont courtes et très classiques (Q1–Q3, Q5–Q7, Q15–Q17) : il faut les enchaîner sans s'arrêter. Les questions charnières, qui portent la démonstration, sont **Q4, Q9, Q10–Q11, Q13–Q14, Q18–Q20** ; la partie C est largement indépendante des parties A et B, hormis le résultat de Q14. **Questions abordables à ne pas laisser passer** : Q1–Q3 (norme subordonnée), Q6–Q7 (stabilité et projecteurs), Q15–Q17 (calcul différentiel direct), Q19 (Gronwall). En revanche Q18 demande un vrai argument (lemme local + bootstrap) : ne pas la bâcler.

**Méthode de travail conseillée** : chercher chaque question seul, lire l'indication en cas de blocage, réessayer, puis seulement lire la solution. Les indications ci-dessous sont graduées (de la plus vague à la plus précise) et ne donnent jamais le résultat.

**Source** : extraction texte (OCR) de l'énoncé ; aucune figure. Quelques formules d'énoncé sont dégradées par l'OCR (membre de gauche de l'inégalité de Q18, symbole de la troisième constante du théorème et de Q20) : les énoncés retenus sont les formes mathématiques usuelles, cohérentes avec la suite du sujet ; chaque restitution est signalée dans la revue, et rien n'a été inventé.

## Partie A — Étude d'une norme sur $\mathcal{L}(E)$

Soit $E$ un sous-espace vectoriel de $\mathbb{K}^n$ ($\mathbb{K} = \mathbb{R}$ ou $\mathbb{C}$) et $u$ un endomorphisme de $E$. On veut définir une norme « naturelle » sur $\mathcal{L}(E)$.

**Rappel de cours.** En dimension finie, toute application linéaire est continue ; la sphère unité $S = \{x : \|x\| = 1\}$ est compacte ; une fonction continue sur un compact est bornée et atteint ses bornes. Une norme sur un espace vectoriel $F$ est une application $N : F \to \mathbb{R}_+$ vérifiant : séparation ($N(x)=0 \Rightarrow x=0$), homogénéité ($N(\lambda x) = |\lambda|N(x)$), inégalité triangulaire.

### Q1
> [!INDICATION]
> Justifier d'abord que les deux bornes supérieures existent : pourquoi $u$ est-elle bornée, et pourquoi le sup sur la sphère unité est-il atteint ?

> [!INDICATION]
> Pour $x \neq 0$, quel vecteur de la sphère unité est colinéaire à $x$ ? Comparer alors $\|u(x)\|/\|x\|$ à une valeur de $\|u(\cdot)\|$ sur la sphère unité.

#### Solution
$E$ est de dimension finie, donc $u$ est continue : il existe $M \ge 0$ tel que $\|u(x)\| \le M\|x\|$ pour tout $x \in E$ (par exemple via la matrice de $u$ dans une base orthonormée de $E$). L'ensemble $A = \{\|u(x)\|/\|x\| : x \neq 0\}$ est non vide et majoré par $M$ : $\sup A$ existe. La sphère unité $S$ est compacte et $x \mapsto \|u(x)\|$ est continue, donc $\sup_{S}\|u(x)\|$ existe et est atteint. Pour $x \neq 0$, avec $v = x/\|x\| \in S$ :

$$
\begin{aligned}
\frac{\|u(x)\|}{\|x\|} &= \left\|u\left(\frac{x}{\|x\|}\right)\right\| \\
&= \|u(v)\|
\end{aligned}
$$

Les deux ensembles sont égaux, d'où :

$$\boxed{\sup_{x \in E,\, x \neq 0} \frac{\|u(x)\|}{\|x\|} = \sup_{x \in E,\, \|x\| = 1} \|u(x)\|}$$

> [!METHODE]
> Norme subordonnée : par homogénéité, il suffit toujours de prendre le sup sur la sphère unité, compacte en dimension finie — c'est ce qui rend la définition utilisable.

### Q2
> [!INDICATION]
> Vérifier les trois axiomes d'une norme pour $\widetilde{u}$. Pour la séparation, utiliser la définition du sup ; pour l'inégalité triangulaire, passer par l'inégalité point par point puis au sup.

#### Solution
**Séparation** : si $\widetilde{u} = 0$, alors pour tout $x \neq 0$, $\|u(x)\|/\|x\| \le 0$, donc $u(x) = 0$ et $u = 0$. **Homogénéité** : pour $\lambda \in \mathbb{K}$ et $x \neq 0$, $\|\lambda u(x)\|/\|x\| = |\lambda|\,\|u(x)\|/\|x\|$, d'où $\widetilde{\lambda u} = |\lambda|\widetilde{u}$. **Inégalité triangulaire** : pour $x \neq 0$,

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
Pour $x \neq 0$ :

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
> La sous-multiplicativité $\widetilde{u^k} \le \widetilde{u}^{\,k}$ est l'outil qui garantit la convergence normale sur tout segment des séries $\sum \frac{t^k}{k!} u^k$ (utilisé en Q9) : c'est le « critère de comparaison » des séries d'endomorphismes en dimension finie.

#### Compléments de cours — Partie A (norme subordonnée)

**Continuité des applications linéaires en dimension finie.** Si $E$ est de dimension finie, toute application linéaire $u : E \to F$ est continue : dans une base orthonormée, $\|u(x)\| \le \sqrt{n}\max_j\|u(e_j)\|\,\|x\|$. Conséquence : la norme subordonnée $\widetilde{u}$ est finie et atteinte sur la sphère unité (Q1).

**Norme subordonnée usuelle.** Pour une matrice, $\widetilde{u}$ est la plus grande valeur singulière (normage spectral) ; on ne l'utilise pas ici, mais on retiendra que $\widetilde{\mathrm{id}} = 1$ et que $\widetilde{\lambda u} = |\lambda|\widetilde{u}$.

**Sous-multiplicativité.** $\widetilde{uv} \le \widetilde{u}\widetilde{v}$ se lit « la norme du composé est au plus le produit des normes » ; par récurrence, $\widetilde{u^k} \le \widetilde{u}^{\,k}$, ce qui rend convergente la série exponentielle $\sum \frac{t^k}{k!} u^k$ (rayon de convergence infini) et permet de sommer terme à terme.

## Partie B — Stabilité en 0 du système linéaire

Dans cette partie, $a$ désigne un endomorphisme de $\mathbb{C}^n$, et l'on s'intéresse aux solutions de $y' = a(y)$, notées $g_{x_0}$, avec $g_{x_0}(t) = e^{ta}x_0$.

**Rappel de cours.** Polynôme minimal $\mu_a$ : polynôme unitaire de plus petit degré qui annule $a$ ; il divise le polynôme caractéristique (Cayley–Hamilton) et a les mêmes facteurs irréductibles, donc il est scindé sur $\mathbb{C}$. **Lemme des noyaux** : si $P = P_1 \cdots P_r$ avec les $P_i$ deux à deux premiers entre eux et $P(a) = 0$, alors $E = \bigoplus_i \ker P_i(a)$ ; version $(X-\lambda_i)^{m_i}$ = décomposition de Dunford. Un endomorphisme $N$ est nilpotent si $N^m = 0$ pour un certain $m$ ; alors $e^{tN} = \sum_{k=0}^{m-1} \frac{(tN)^k}{k!}$ est un polynôme en $t$. **Spectre** : $\mathrm{Sp}(a) = \{\lambda_1, \dots, \lambda_r\}$.

### Q4
> [!INDICATION]
> Sur $\mathbb{C}$, quel polynôme de $a$ est scindé, avec des racines éventuellement multiples ? L'écrire comme produit de puissances de facteurs irréductibles $(X - \lambda_i)^{m_i}$.

> [!INDICATION]
> Ces facteurs sont deux à deux premiers entre eux et leur produit annule $a$ : appliquer le lemme des noyaux.

#### Solution
Le polynôme minimal $\mu_a$ est scindé sur $\mathbb{C}$ et s'écrit de façon unique :

$$\mu_a(X) = \prod_{i=1}^{r} (X - \lambda_i)^{m_i}$$

avec $r \in \mathbb{N}^*$, les $\lambda_i$ deux à deux distincts et $m_i \in \mathbb{N}^*$. Par Cayley–Hamilton, $\mu_a(a) = 0$. Les $(X-\lambda_i)^{m_i}$ étant deux à deux premiers entre eux, le lemme des noyaux donne, avec $E_i := \ker\big((a - \lambda_i\,\mathrm{id}_{\mathbb{C}^n})^{m_i}\big)$ :

$$\boxed{\mathbb{C}^n = \bigoplus_{i=1}^{r} E_i}$$

> [!PIEGE]
> $E_i = \ker(a-\lambda_i\mathrm{id})^{m_i}$ est le **sous-espace caractéristique**, en général strictement plus grand que le sous-espace propre $\ker(a-\lambda_i\mathrm{id})$ ; l'exposant $m_i$ est la multiplicité de $\lambda_i$ dans le polynôme minimal, pas dans le polynôme caractéristique.

### Q5
> [!INDICATION]
> Que vaut $q_i u p_i(x)$ pour $x \in \mathbb{C}^n$ ? Exprimer sa norme avec la composante $x_i = p_i(x)$, puis majorer $\|x_i\|$ par $C_i\|x\|$.

> [!INDICATION]
> Pourquoi la projection $p_i$ est-elle bornée (dimension finie) ? Quelle constante $C_i$ choisir ?

#### Solution
$q_i u p_i$ est l'endomorphisme de $\mathbb{C}^n$ qui vaut $u$ sur $E_i$ et 0 ailleurs. Pour $x \in \mathbb{C}^n$ :

$$\|q_i u p_i(x)\| = \|u(p_i(x))\| \le \widetilde{u}_i\,\|p_i(x)\|$$

La projection $p_i$ est continue, donc bornée : avec $C_i = \widetilde{p_i}_C$, $\|p_i(x)\| \le C_i\|x\|$. D'où, pour $x \neq 0$, $\|q_i u p_i(x)\|/\|x\| \le C_i\widetilde{u}_i$, et au sup :

$$\boxed{\forall u \in \mathcal{L}(E_i),\ \widetilde{q_i u p_i}_C \le C_i\,\widetilde{u}_i}$$

(On a $\widetilde{q_i}_C = 1$ car $q_i$ est l'inclusion, isométrique.)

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

$$\boxed{p_i q_j = \delta_{ij}\,\mathrm{id}_{E_j}}$$

et $q_i p_i = \pi_i$ est le projecteur sur $E_i$ parallèlement à $\bigoplus_{j \neq i} E_j$ ; comme $x = \sum_j q_j p_j(x)$ :

$$\boxed{\sum_{i=1}^{r} q_i p_i = \mathrm{id}_{\mathbb{C}^n}}$$

> [!PIEGE]
> Ne pas écrire $q_i p_j = 0$ sans précaution : le produit n'a de sens direct que pour $i = j$ ; la relation utile est $p_i q_j = \delta_{ij}\mathrm{id}$, qui exprime l'orthogonalité des projecteurs pour la composition.

### Q8
> [!INDICATION]
> Écrire $x = \sum_j q_j p_j(x)$, appliquer $a$, et utiliser la stabilité de chaque $E_j$ par $a$ (Q6) pour faire entrer $a$ « dans » le projecteur.

> [!INDICATION]
> La relation $a q_j = q_j p_j a q_j$ sur $E_j$ fait apparaître $a_j = p_j a q_j$ ; conclure.

#### Solution
Pour $x \in \mathbb{C}^n$ : $a(x) = \sum_j a q_j p_j(x)$. Comme $a$ stabilise $E_j$, on a $a q_j = q_j p_j a q_j$ (sur $y \in E_j$, les deux membres valent $a(y)$). Donc, avec $a_j = p_j a q_j$ :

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
D'après Q7, $(q_i a_i p_i)(q_j a_j p_j) = q_i a_i (p_i q_j) a_j p_j = \delta_{ij} q_i a_i a_j p_j$ : les termes croisés s'annulent, d'où par récurrence $a^k = \sum_i q_i a_i^{\,k} p_i$. La série $\sum_k \frac{t^k}{k!}a^k$ converge normalement sur tout segment car $\widetilde{a^k} \le \widetilde{a}^{\,k}$ (Q3), donc :

$$
\begin{aligned}
e^{ta} &= \sum_{k=0}^{+\infty}\frac{t^k}{k!}a^k \\
&= \sum_{i=1}^{r} q_i\left(\sum_{k=0}^{+\infty}\frac{t^k}{k!}a_i^{\,k}\right)p_i
\end{aligned}
$$

$$\boxed{\forall t \in \mathbb{R},\ e^{ta} = \sum_{i=1}^{r} q_i e^{t a_i} p_i}$$

> [!METHODE]
> C'est la formule de Dunford pour l'exponentielle : on ramène l'exponentielle de $a$ à celle de ses blocs, diagonale par blocs dans la décomposition.

### Q10
> [!INDICATION]
> Sur $E_i$, poser $N_i = a_i - \lambda_i\,\mathrm{id}_{E_i}$ : que vaut $N_i^{m_i}$ par définition de $E_i$ ?

> [!INDICATION]
> Développer $e^{t a_i} = e^{t\lambda_i} e^{tN_i}$ (les deux commutent), utiliser le nilpotent, puis conclure par sous-multiplicativité (Q3). Quelle est la valeur de $|e^{t\lambda_i}|$ ?

#### Solution
$N_i^{m_i} = 0$ sur $E_i$, donc :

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
> Poser $\sigma = \max_i \mathrm{Re}(\lambda_i)$ et majorer $e^{t\mathrm{Re}\lambda_i} \le e^{t\sigma}$ : reconnaître un polynôme $P$ en $|t|$ à coefficients réels.

#### Solution
$$
\begin{aligned}
\widetilde{e^{ta}}_C &\le \sum_{i=1}^{r} \widetilde{q_i e^{ta_i} p_i}_C \\
&\le \sum_{i=1}^{r} C_i \widetilde{e^{t a_i}}_i \\
&\le \left(\sum_{i=1}^{r} C_i \sum_{k=0}^{m_i-1} \frac{\widetilde{N_i}_i^{\,k}}{k!}|t|^k\right)e^{t\sigma}
\end{aligned}
$$

Avec $P(X) = \sum_{i=1}^{r} C_i \sum_{k=0}^{m_i-1} \frac{\widetilde{N_i}_i^{\,k}}{k!}X^k$ (polynôme à coefficients réels) :

$$\boxed{\forall t \in \mathbb{R},\ \widetilde{e^{ta}}_C \le P(|t|)\, e^{t\,\max_i \mathrm{Re}(\lambda_i)}}$$

> [!METHODE]
> Croissance de $e^{ta}$ : toujours « polynôme en $|t|$ fois exponentielle $e^{t\sigma}$ » — c'est la forme canonique qui fera fonctionner Q13 et Q14 (l'exponentielle l'emporte sur le polynôme).

### Q12
> [!INDICATION]
> Pour une matrice réelle $B$ et un vecteur complexe $z = x + iy$, écrire $Bz = Bx + iBy$ et calculer $\|Bz\|^2$ en fonction de $\|Bx\|$ et $\|By\|$ et de la norme réelle de $B$.

> [!INDICATION]
> Conclure que les normes réelle et complexe de $e^{tA}$ sont égales ; quelle constante $C$ convient donc ?

#### Solution
Soit $B = e^{tA}$ (matrice réelle commune à $u_A$ et $v_A$). Pour $z = x + iy \in \mathbb{C}^n$ :

$$
\begin{aligned}
\|Bz\|^2 &= \|Bx\|^2 + \|By\|^2 \\
&\le \widetilde{B}_R^{\,2}(\|x\|^2+\|y\|^2) \\
&= \widetilde{e^{tu_A}}_R^{\,2}\,\|z\|^2
\end{aligned}
$$

donc $\widetilde{e^{tv_A}}_C \le \widetilde{e^{tu_A}}_R$ ; l'inclusion $\mathbb{R}^n \subset \mathbb{C}^n$ donne l'inégalité inverse. D'où, et la constante $C = 1$ convient :

$$\boxed{\widetilde{e^{t u_A}}_R = \widetilde{e^{t v_A}}_C}$$

### Q13
> [!INDICATION]
> Écrire $g_{x_0}(t) = e^{tu_A}x_0$ et majorer $\|g_{x_0}(t)\|$ par la norme d'opérateur.

> [!INDICATION]
> Sens direct : si $\sigma = \max \mathrm{Re}(\mathrm{Sp}(A)) < 0$, utiliser Q11 + Q12 pour montrer que $\widetilde{e^{tu_A}}_R \to 0$ (polynôme fois exponentielle décroissante).

> [!INDICATION]
> Réciproque (contraposée) : s'il existe une valeur propre $\lambda = \alpha + i\beta$ avec $\alpha \ge 0$, prendre un vecteur propre complexe $z = x + iy \neq 0$ ; utiliser $e^{tA}z = e^{t\lambda}z$ et la décomposition $\|e^{tA}z\|^2 = \|e^{tA}x\|^2 + \|e^{tA}y\|^2$ pour exhiber un vecteur réel dont la trajectoire ne tend pas vers 0.

#### Solution
On a $\|g_{x_0}(t)\| \le \widetilde{e^{tu_A}}_R\|x_0\|$. **Sens direct** : si $\sigma < 0$, Q12 + Q11 donnent $\widetilde{e^{tu_A}}_R \le C P(|t|)e^{t\sigma} \to 0$, donc $\|g_{x_0}(t)\| \to 0$ pour tout $x_0$. **Réciproque** : si $\lambda = \alpha+i\beta \in \mathrm{Sp}(A)$ avec $\alpha \ge 0$ et $z = x+iy \neq 0$ vecteur propre, alors $\|e^{tA}z\|^2 = e^{2\alpha t}\|z\|^2 \ge \|z\|^2$, et comme $\|e^{tA}z\|^2 = \|e^{tA}x\|^2 + \|e^{tA}y\|^2$, on a $\max(\|g_x(t)\|,\|g_y(t)\|) \ge \|z\|/\sqrt{2} > 0$ pour tout $t$ ; l'un des deux vecteurs réels $x, y$ est non nul et ne converge pas vers 0. D'où :

$$\boxed{\forall x_0 \in \mathbb{R}^n,\ \lim_{t\to+\infty}\|g_{x_0}(t)\| = 0 \iff \mathrm{Sp}(A) \subset \{z \in \mathbb{C} : \mathrm{Re}(z) < 0\}}$$

> [!PIEGE]
> Dans la réciproque, le cas $\alpha = 0$ (valeur propre imaginaire pure) ne donne pas divergence mais **non-convergence** (oscillation de module constant) : l'argument par le vecteur propre complexe couvre tous les cas $\alpha \ge 0$ d'un coup.

### Q14
> [!INDICATION]
> Réutiliser Q11 + Q12 avec $\sigma = \max \mathrm{Re}(\mathrm{Sp}(A)) < 0$ : il s'agit de remplacer le polynôme $P(|t|)e^{t\sigma}$ par une exponentielle décroissante pure.

> [!INDICATION]
> Choisir $\alpha = -\sigma/2$ et utiliser que $P(t)e^{-\alpha t}$ est bornée sur $\mathbb{R}_+$ (continue, tend vers 0 en $+\infty$). Conclure aussi la majoration de $\|g_{x_0}(t)\|$.

#### Solution
Pour tout $t$ : $\widetilde{e^{tu}}_R \le C P(|t|)e^{t\sigma}$. Avec $\alpha = -\sigma/2 > 0$ et $M = \sup_{t \ge 0} P(t)e^{-\alpha t} < +\infty$, pour $t \ge 0$ (où $\sigma = -2\alpha$) :

$$
\begin{aligned}
P(t)e^{t\sigma} &= P(t)e^{-2\alpha t} \\
&\le M e^{-\alpha t}
\end{aligned}
$$

donc avec $C_2 = CM$ :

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
> « Polynôme fois exponentielle » est toujours dominé par une exponentielle décroissante un cran plus forte : c'est le passage de la croissance polynomiale (Q11) à la décroissance exponentielle pure (Q14), qui fonde toute la partie C.

#### Compléments de cours — Partie B (stabilité du système linéaire)

**Décomposition de Dunford.** Pour $a \in \mathcal{L}(\mathbb{C}^n)$ de polynôme minimal $\mu_a = \prod (X-\lambda_i)^{m_i}$, on a $\mathbb{C}^n = \bigoplus_i E_i$ avec $E_i = \ker(a-\lambda_i\mathrm{id})^{m_i}$ (sous-espaces caractéristiques). Les projecteurs $\pi_i = q_i p_i$ sont des polynômes en $a$, ce qui explique que $a$ commute avec eux et les stabilise. Sur $E_i$, $a = \lambda_i\mathrm{id} + N_i$ avec $N_i$ nilpotent : c'est la décomposition de Dunford (partie diagonale + partie nilpotente).

**Exponentielle d'un endomorphisme.** $e^{ta} = \sum_k \frac{t^k}{k!}a^k$, série entière de rayon infini en dimension finie (grâce à $\widetilde{a^k} \le \widetilde{a}^{\,k}$). Si $a = \bigoplus_i a_i$ (blocs), alors $e^{ta} = \bigoplus_i e^{ta_i}$ (Q9).

**Croissance de $e^{ta}$.** Toujours $\widetilde{e^{ta}} \le P(|t|) e^{t\sigma}$ avec $\sigma = \max \mathrm{Re}(\mathrm{Sp}(a))$ et $P$ polynôme (Q11) : les blocs de Jordan nilpotents ne créent qu'une croissance polynomiale, « absorbée » par l'exponentielle. Si $\sigma < 0$, on a décroissance exponentielle $\widetilde{e^{ta}} \le C_2 e^{-\alpha t}$ sur $\mathbb{R}_+$ (Q14).

**Stabilité linéaire (définitions).** L'équilibre 0 de $y' = Ay$ est stable si les solutions restent bornées au voisinage de 0 ; asymptotiquement stable si elles tendent vers 0 ; **exponentiellement stable** s'il existe $C, \gamma > 0$ avec $\|e^{tA}x_0\| \le C e^{-\gamma t}\|x_0\|$ pour $t \ge 0$. Q13–Q14 montrent : convergence vers 0 de toutes les solutions $\iff$ spectre à partie réelle $< 0$ $\Rightarrow$ stabilité exponentielle. (La réciproque « stabilité exponentielle $\Rightarrow$ spectre $< 0$ » est vraie aussi, mais hors sujet ici.)

**Comparaison réel/complexe.** Pour une matrice réelle, les normes subordonnées sur $\mathbb{R}^n$ et sur $\mathbb{C}^n$ (normes euclidiennes) sont égales (Q12) : complexifier ne change pas la norme d'opérateur d'une matrice réelle.

## Partie C — Démonstration du théorème de Liapounov

On considère $\varphi : \mathbb{R}^n \to \mathbb{R}^n$ de classe $C^1$, $\varphi(0) = 0$, $a = d\varphi(0)$ à spectre strictement dans le demi-plan gauche. Pour $x_0 \in \mathbb{R}^n$, $f_{x_0}$ est la solution de $y' = \varphi(y)$, $y(0) = x_0$ sur $\mathbb{R}_+$ (existence admise). On pose $\psi = \varphi - a$.

**Rappel de cours.** Si $b$ est un produit scalaire et $q(x) = b(x,x)$ sa forme quadratique, alors $dq(x)(h) = 2b(x,h)$. **Inégalité de Cauchy–Schwarz** : $|b(x,y)| \le \sqrt{q(x)q(y)}$. **Lemme de Gronwall** (forme différentielle) : si $h' \le -\beta h$ sur $\mathbb{R}_+$ avec $h \ge 0$, alors $h(t) \le e^{-\beta t}h(0)$ (dériver $e^{\beta t}h(t)$). **DL à l'origine** : $\psi(0)=0$ et $d\psi(0)=0$ entraînent $\|\psi(x)\| = o(\|x\|)$ quand $x \to 0$. Idée directrice de la partie C : construire une « fonction de Liapounov » $q$ strictement décroissante le long des trajectoires.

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

intégrable sur $[0,+\infty[$ : $b(x,y) = \int_0^{+\infty}\langle e^{ta}x, e^{ta}y\rangle\,\mathrm{d}t$ est bien définie. Bilinéarité et symétrie viennent de $\langle\cdot,\cdot\rangle$. Si $x \neq 0$, l'intégrande de $b(x,x)$ est continu et vaut $\|x\|^2 > 0$ en $t=0$, donc $b(x,x) > 0$ : $b$ est un produit scalaire, de forme quadratique $q$. De plus :

$$
\begin{aligned}
q(x) &\le \frac{C_2^2}{2\alpha}\|x\|^2
\end{aligned}
$$

et, pour $t \in [0,1]$, $\|x\| = \|e^{-ta}e^{ta}x\| \le e^{\|a\|}\|e^{ta}x\|$, donc :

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
$dq(x)(h) = 2b(x,h)$, donc :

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
> Le terme gênant est $2b(f, \psi(f))$. Comme $d\psi(0) = 0$, on a $\|\psi(x)\| = o(\|x\|)$ : choisir un voisinage de 0 où $2b(x,\psi(x)) \le \frac12\|x\|^2$ (Cauchy–Schwarz + équivalence $q \sim \|\cdot\|^2$ de Q15).

> [!INDICATION]
> Conclure localement : $-\|x\|^2 + 2b(x,\psi(x)) \le -\beta q(x)$ sur une boule, avec $\beta = 1/(2C')$.

> [!INDICATION]
> Justifier que la trajectoire $f_{x_0}(t)$ reste dans cette boule pour tout $t \ge 0$ quand $q(x_0)$ est assez petit : poser $T$ le premier temps de sortie, appliquer Gronwall sur $[0,T[$ et aboutir à une contradiction (bootstrap).

#### Solution
(La source OCR dégrade l'énoncé de cette question ; on retient la forme usuelle, signalée dans la revue.) Avec $\delta$ du lemme local, $\beta = 1/(2C')$, $\alpha = c\delta^2$ : si $q(x_0) \le \alpha$, alors $\|x_0\| \le \delta$. Soit $T = \sup\{t \ge 0 : \forall s \in [0,t], \|f_{x_0}(s)\| \le \delta\}$. Sur $[0,T[$, Q17 et le lemme local donnent $(q\circ f_{x_0})' \le -\beta q\circ f_{x_0}$, donc Gronwall : $q(f_{x_0}(t)) \le q(x_0) \le \alpha$, d'où $\|f_{x_0}(t)\| \le \delta$. Si $T < +\infty$ et $x_0 \neq 0$, on a même $q(f_{x_0}(T)) \le e^{-\beta T}q(x_0) < c\delta^2$, donc $\|f_{x_0}(T)\| < \delta$ et la trajectoire reste dans la boule au-delà de $T$ : contradiction. Donc $T = +\infty$. Ainsi, il existe $\alpha, \beta > 0$ tels que, si $q(x_0) \le \alpha$, alors pour tout $t \ge 0$ :

$$\boxed{-\|f_{x_0}(t)\|^2 + 2b(f_{x_0}(t), \psi(f_{x_0}(t))) \le -\beta\, q(f_{x_0}(t))}$$

> [!PIEGE]
> L'inégalité n'est vraie a priori que **localement** (là où $\|\psi(x)\| \le \varepsilon\|x\|$) : oublier l'argument de bootstrap qui maintient la trajectoire dans la boule est l'erreur classique de cette question.

### Q19
> [!INDICATION]
> Q17 + Q18 donnent $(q\circ f_{x_0})' \le -\beta q\circ f_{x_0}$ pour $t \ge 0$ (si $q(x_0) \le \alpha$).

> [!INDICATION]
> Appliquer Gronwall sous la forme : dériver $h(t) = e^{\beta t}q(f_{x_0}(t))$ et conclure $h(t) \le h(0)$.

#### Solution
$$
\begin{aligned}
h'(t) &= e^{\beta t}((q\circ f_{x_0})'(t) + \beta q(f_{x_0}(t))) \\
&\le 0
\end{aligned}
$$

donc $h$ décroît et $h(t) \le h(0) = q(x_0)$ :

$$\boxed{q(x_0) \neq 0 \Rightarrow \forall t \ge 0,\ q(f_{x_0}(t)) \le e^{-\beta t}q(x_0)}$$

> [!METHODE]
> Gronwall est ici l'analogue de « la fonction de Liapounov décroît au moins exponentiellement » ; le cas $q(x_0) = 0$ (c'est-à-dire $x_0 = 0$) est trivial, $f_0 \equiv 0$.

### Q20
> [!INDICATION]
> Choisir $\widetilde{\alpha}$ tel que $\|x_0\| < \widetilde{\alpha} \Rightarrow q(x_0) \le \alpha$ : utiliser la majoration $q(x) \le C'\|x\|^2$ de Q15.

> [!INDICATION]
> Combiner Q19 avec l'équivalence $c\|\cdot\|^2 \le q(\cdot) \le C'\|\cdot\|^2$ pour passer de $q(f_{x_0}(t)) \le e^{-\beta t}q(x_0)$ à une inégalité sur $\|f_{x_0}(t)\|$. Quelles constantes $C$ et $\gamma$ obtient-on ?

#### Solution
Avec $\widetilde{\alpha} = \sqrt{\alpha/C'}$, pour $x_0 \in B(0,\widetilde{\alpha})$ et $t \ge 0$ :

$$
\begin{aligned}
c\|f_{x_0}(t)\|^2 &\le q(f_{x_0}(t)) \\
&\le e^{-\beta t}q(x_0) \\
&\le C'e^{-\beta t}\|x_0\|^2
\end{aligned}
$$

d'où, avec $C = \sqrt{C'/c} > 0$ et $\gamma = \beta/2 > 0$ :

$$\boxed{\forall x_0 \in B(0,\widetilde{\alpha}),\ \forall t \ge 0,\ \|f_{x_0}(t)\| \le C e^{-\gamma t}\|x_0\|}$$

C'est le théorème de Liapounov annoncé : trois constantes strictement positives $\widetilde{\alpha}$, $C$, $\gamma$.

> [!METHODE]
> Schéma général de la méthode de Liapounov : (1) construire une fonction $V = q$ strictement décroissante le long du flot linéarisé ($dV(x)(a(x)) < 0$) ; (2) la rendre scalaire (produit scalaire $b$) pour utiliser Cauchy–Schwarz ; (3) absorber le terme non linéaire $\psi$ au voisinage de 0 ; (4) conclure par Gronwall et revenir à la norme usuelle.

#### Compléments de cours — Partie C (fonction de Liapounov et stabilité)

**Fonction de Liapounov.** Pour $y' = \varphi(y)$ avec $\varphi(0)=0$, une fonction $V : \mathbb{R}^n \to \mathbb{R}_+$ de classe $C^1$, définie positive ($V(0)=0$, $V(x)>0$ si $x\neq 0$) et à dérivée le long du système négative ($dV(x)(\varphi(x)) \le 0$, strictement $<0$ hors de 0 pour l'asymptotique) garantit la stabilité (resp. la stabilité asymptotique). Ici, $V = q$ joue ce rôle : $dq(x)(a(x)) = -\|x\|^2$ (Q16), et le terme non linéaire $\psi(x) = o(\|x\|)$ ne change pas le signe au voisinage de 0 (Q18).

**Construction du produit scalaire adapté.** $b(x,y) = \int_0^{+\infty}\langle e^{ta}x, e^{ta}y\rangle\,\mathrm{d}t$ est un produit scalaire pour lequel le flot linéaire est contractant ; c'est l'ingrédient qui rend $dq(x)(a(x)) = -\|x\|^2$ exacte (et pas seulement $\le -c\|x\|^2$).

**Lemme de Gronwall (forme différentielle).** Si $h : \mathbb{R}_+ \to \mathbb{R}_+$ est $C^1$ et $h' \le -\beta h$, alors $h(t) \le e^{-\beta t}h(0)$ : poser $h(t) = e^{-\beta t}g(t)$, alors $g' = e^{\beta t}(h' + \beta h) \le 0$. Variante : si $h' \le \beta h$ avec $\beta > 0$, alors $h(t) \le e^{\beta t}h(0)$.

**Équivalence de normes en dimension finie.** Toutes les normes sont équivalentes ; ici on a montré directement $c\|x\|^2 \le q(x) \le C'\|x\|^2$, ce qui permet de conclure en norme euclidienne à partir de $q$ (Q20).

**Stabilité exponentielle.** La conclusion $\|f_{x_0}(t)\| \le C e^{-\gamma t}\|x_0\|$ pour $x_0$ dans une boule est plus forte que la simple stabilité asymptotique : elle dit que la convergence est uniforme et géométrique au voisinage de 0.

## Bilan

**Méthodes à retenir** :

- **Norme subordonnée** (Q1–Q3) : existence par compacité de la sphère unité en dimension finie, égalité des deux sup par homogénéité, sous-multiplicativité $\widetilde{uv} \le \widetilde{u}\widetilde{v}$ et $\widetilde{u^k} \le \widetilde{u}^{\,k}$ (qui rend convergentes les séries d'endomorphismes, Q9).
- **Réduction de Dunford** (Q4–Q11) : lemme des noyaux sur le polynôme minimal scindé ; projecteurs $p_i, q_i$ avec $p_iq_j = \delta_{ij}\mathrm{id}$ et $\sum_i q_ip_i = \mathrm{id}$ ; $a = \sum_i q_i a_i p_i$ et $e^{ta} = \sum_i q_i e^{ta_i}p_i$ ; sur chaque bloc $a_i = \lambda_i + N_i$ nilpotent, d'où $\widetilde{e^{ta_i}}_i \le |e^{t\lambda_i}|\times$ polynôme en $|t|$, puis $\widetilde{e^{ta}}_C \le P(|t|)e^{t\sigma}$ avec $\sigma = \max\mathrm{Re}\,\mathrm{Sp}(a)$.
- **Passage réel/complexe et stabilité linéaire** (Q12–Q14) : les normes réelle et complexe d'une matrice réelle sont égales ; $\lim_{t\to+\infty}g_{x_0}(t) = 0$ pour tout $x_0$ ssi $\mathrm{Sp}(A) \subset \{\mathrm{Re} < 0\}$ ; dans ce cas $\widetilde{e^{tu}}_R \le C_2 e^{-\alpha t}$ sur $\mathbb{R}_+$ (polynôme absorbé par l'exponentielle).
- **Méthode de Liapounov** (Q15–Q20) : produit scalaire $b(x,y) = \int_0^{+\infty}\langle e^{ta}x,e^{ta}y\rangle\,dt$ bien défini par Q14, équivalent à $\|\cdot\|^2$ ; identité $dq(x)(a(x)) = -\|x\|^2$ ; le long d'une trajectoire $(q\circ f)' = -\|f\|^2 + 2b(f,\psi(f))$ ; le terme $o(\|f\|)$ est absorbé au voisinage de 0 (Cauchy–Schwarz), d'où $(q\circ f)' \le -\beta q\circ f$ **pourvu que la trajectoire reste dans la boule** (bootstrap) ; Gronwall : $q(f_{x_0}(t)) \le e^{-\beta t}q(x_0)$ ; retour à la norme : $\|f_{x_0}(t)\| \le Ce^{-\gamma t}\|x_0\|$.

**Pré-requis à revoir** : norme subordonnée et compacité en dimension finie ; polynôme minimal, lemme des noyaux, décomposition de Dunford, nilpotents ; séries entières d'endomorphismes, spectre ; formes quadratiques et différentielle, inégalité de Cauchy–Schwarz, lemme de Gronwall ; stabilité des systèmes linéaires (définitions et critères spectraux).

**Questions classiques transposables à d'autres sujets** : Q3 (sous-multiplicativité et convergence de $\sum \frac{t^k}{k!}u^k$) ; Q4 (lemme des noyaux) ; Q9 (exponentielle par blocs) ; Q11 (croissance polynomiale × exponentielle de $e^{tA}$) ; Q13 (critère spectral de convergence) ; Q14 (décroissance exponentielle) ; Q15–Q16 (produit scalaire de Liapounov) ; Q18 (absorption du terme non linéaire au voisinage d'un équilibre) ; Q19–Q20 (Gronwall et stabilité exponentielle).

**Limites de la source** : extraction OCR de l'énoncé, sans figure ; les formules d'énoncé dégradées (Q18, constante de l'exponentielle du théorème et de Q20) ont été retenues dans leur forme mathématique usuelle, cohérente avec la suite du sujet — le détail des restitutions est dans la revue ; aucun résultat ni aucune valeur hors énoncé n'a été inventé.
