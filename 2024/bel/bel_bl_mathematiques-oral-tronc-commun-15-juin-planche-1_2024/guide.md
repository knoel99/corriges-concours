# BEL BL — Mathématiques (oral, tronc commun) — 15 juin, planche 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6123a723a0965f42557acae30c54c12c596e4b95#diff-f64de82b28b449ec57394ab9dd108ffb323bda78cd6b05c46dd7a7d1ff028385) |

## Présentation du sujet

Planche 1 de l'épreuve orale de mathématiques (tronc commun) du concours BEL BL, session 2024, passée le 15 juin 2024. Après 90 minutes de préparation, le candidat présente les **deux exercices indépendants** dans l'ordre de son choix. L'interrogation dure environ 30 minutes, échange avec le jury compris. Pour l'exposé initial sans intervention du jury, 10 à 15 minutes sont recommandées. Un exposé plus court est admis sans pénalité et le jury interrompt l'exposé au bout de 15 minutes. Le jury peut revenir sur des questions que le candidat n'a pas eu le temps d'aborder pendant la préparation.

**Contenu de la planche** :

- **Exercice 1 — Probabilités (4 questions)** : $X$ et $Y$ indépendantes à valeurs dans $\mathbb{N}$. Objectif : l'inégalité
$$P(X=Y) \le \sqrt{\Bigl(\sum_{i=0}^{+\infty} p_X(i)^2\Bigr)\Bigl(\sum_{j=0}^{+\infty} p_Y(j)^2\Bigr)}.$$
Les questions s'enchaînent logiquement : Q1 (la somme des $p_X(n)$ vaut 1) et Q3 (Cauchy-Schwarz sur les sommes partielles) préparent Q4, via le lemme de passage à la limite établi en Q2.
- **Exercice 2 — Récurrences linéaires d'ordre 2 (7 questions)** : pour $N \ge 2$ et $a,b \in \mathbb{R}$, l'ensemble $E$ des $(u_0,\dots,u_N) \in \mathbb{R}^{N+1}$ tels que $u_{n+2} = a u_{n+1} + b u_n$ est un espace vectoriel de dimension 2 ; on en exhibe une base explicite grâce au polynôme caractéristique $p(x) = x^2 - ax - b$, d'abord avec deux racines réelles distinctes (Q4a), puis avec une racine double (Q4b), avant deux exemples numériques entièrement résolus (Q5a, Q5b).

**Notions mobilisées** : système complet d'événements, indépendance, continuité monotone (limite croissante) d'une probabilité, inégalité de Cauchy-Schwarz dans $\mathbb{R}^{n+1}$ ; sous-espace vectoriel, application linéaire, noyau, isomorphisme, dimension ; suites récurrentes linéaires d'ordre 2 et équation caractéristique.

**Difficulté et gestion du temps** : l'exercice 1 est très guidé (les trois premières questions préparent Q4) ; l'exercice 2 est classique, son seul point délicat est le cas de la racine double (Q4b), notamment le cas dégénéré $r = 0$. Questions à ne pas laisser passer : Q2 (continuité croissante), Q4a (base dans le cas de racines distinctes), Q5a et Q5b (résolutions explicites). En 90 minutes, compter environ 40 minutes par exercice en visant les résultats encadrés.

## Exercice 1 — Indépendance et inégalité de Cauchy-Schwarz

Cet exercice établit une majoration de $P(X=Y)$ en appliquant Cauchy-Schwarz à des vecteurs de probabilités de longueur finie, puis en passant à la limite. Soient $X$ et $Y$ deux variables aléatoires indépendantes à valeurs dans $\mathbb{N} = \{0,1,2,\dots\}$, avec $p_X(n) = P(X=n)$ et $p_Y(n) = P(Y=n)$.

**Rappel de cours** : si $(A_n)_{n\ge0}$ est une suite **croissante** d'événements, alors $P\bigl(\bigcup_n A_n\bigr) = \lim_n P(A_n)$ (continuité croissante, ou limite monotone, de la probabilité). Inégalité de Cauchy-Schwarz : pour $x, y \in \mathbb{R}^{n+1}$ à coordonnées positives,
$$\sum_{i=0}^{n} x_i y_i \le \Bigl(\sum_{i=0}^{n} x_i^2\Bigr)^{1/2}\Bigl(\sum_{i=0}^{n} y_i^2\Bigr)^{1/2}.$$

### Q1
> [!INDICATION]
> Que vaut la somme des probabilités de toutes les valeurs possibles d'une variable aléatoire à valeurs dans $\mathbb{N}$ ?

> [!INDICATION]
> Les événements $\{X=n\}$ sont-ils deux à deux disjoints ? Quelle est leur réunion lorsque $n$ parcourt $\mathbb{N}$ ?

#### Solution

La famille $(\{X=n\})_{n\in\mathbb{N}}$ forme un **système complet d'événements** : deux à deux disjoints, de réunion $\Omega$ puisque $X$ prend toutes ses valeurs dans $\mathbb{N}$. La sigma-additivité de $P$ donne donc
$$\sum_{n=0}^{+\infty} P(X=n) = P(\Omega)$$
et comme $P(\Omega) = 1$,
$$\boxed{\sum_{n=0}^{+\infty} p_X(n) = 1}$$
(la série est à termes positifs et ses sommes partielles sont majorées par 1, donc elle converge).

> [!METHODE]
> Dès qu'une variable aléatoire discrète prend ses valeurs dans un ensemble dénombrable $D$, la famille $(\{X=d\})_{d\in D}$ est un système complet d'événements et $\sum_{d\in D} P(X=d) = 1$.

### Q2
> [!INDICATION]
> Introduire les événements $A_n = \{X=Y \text{ et } X\le n\}$. Que dire de la suite $(A_n)$ et de sa réunion ?

> [!INDICATION]
> Quelle propriété de la probabilité relie $P$ de la réunion d'une suite croissante d'événements à la limite des $P(A_n)$ ? Pourquoi $(a_n)$ converge-t-elle ?

> [!INDICATION]
> Il reste à passer à la limite dans l'inégalité $P(A_n) \le a_n$ : quelles suites convergent, et que peut-on en conclure ?

#### Solution

Pour $n\ge 1$, posons $A_n = \{X = Y \text{ et } X \le n\}$. La suite $(A_n)$ est **croissante** et
$$\bigcup_{n=1}^{+\infty} A_n = \{X = Y\}$$
car chaque issue telle que $X=Y$ donne une valeur entière finie commune aux deux variables.
Pour justifier la **continuité croissante** de la probabilité, posons $B_1=A_1$ et $B_k=A_k\setminus A_{k-1}$ pour $k\ge 2$. Ces événements sont deux à deux disjoints et leur réunion jusqu'au rang $n$ est $A_n$.

Ainsi $P(A_n)$ est la somme partielle de rang $n$ de la série des $P(B_k)$, dont la somme vaut $P(X=Y)$ par sigma-additivité. On obtient donc
$$P(X=Y) = \lim_{n\to+\infty} P(A_n).$$
La suite $(a_n)$ est croissante et majorée, donc convergente ; notons $L = \lim_n a_n$. Comme $P(A_n) \le a_n$ pour tout $n$, le passage à la limite (les deux suites convergent) donne
$$\boxed{P(X=Y) \le L}$$

> [!METHODE]
> Pour passer à la limite dans une inégalité entre probabilités d'une suite croissante d'événements : poser $A_n$, identifier $\bigcup A_n$, appliquer la continuité croissante, puis passer à la limite dans $P(A_n) \le a_n$.

> [!PIEGE]
> Ne pas écrire $P(X=Y) = \lim P(A_n) \le \lim a_n$ sans justifier que $(a_n)$ converge : c'est l'hypothèse « croissante majorée » qui la garantit (théorème de la limite monotone pour les suites).

### Q3
> [!INDICATION]
> Exprimer $P(X=Y,\ X\le n)$ comme une somme finie de $P(X=i,\ Y=i)$. Que vaut $P(X=i,\ Y=i)$ quand $X$ et $Y$ sont indépendantes ?

> [!INDICATION]
> Reconnaître un produit scalaire dans cette somme et appliquer Cauchy-Schwarz dans $\mathbb{R}^{n+1}$. Faut-il une valeur absolue ?

#### Solution

Les événements $\{X=i\}\cap\{Y=i\}$ sont deux à deux disjoints, donc
$$P(X=Y,\ X\le n) = \sum_{i=0}^{n} P(X=i,\ Y=i)$$
et l'indépendance donne $P(X=i,\, Y=i) = p_X(i)\,p_Y(i)$, d'où
$$P(X=Y,\ X\le n) = \sum_{i=0}^{n} p_X(i)\,p_Y(i).$$
Les $p_X(i)$ et $p_Y(i)$ étant positifs, la somme est positive et Cauchy-Schwarz dans $\mathbb{R}^{n+1}$ donne directement
$$\sum_{i=0}^{n} p_X(i)\,p_Y(i) \le \Bigl(\sum_{i=0}^{n} p_X(i)^2\Bigr)^{1/2}\Bigl(\sum_{j=0}^{n} p_Y(j)^2\Bigr)^{1/2}$$
d'où
$$\boxed{P(X=Y,\ X\le n) \le \sqrt{\Bigl(\sum_{i=0}^{n} p_X(i)^2\Bigr)\Bigl(\sum_{j=0}^{n} p_Y(j)^2\Bigr)}}$$

> [!PIEGE]
> La somme des produits est positive ou nulle, donc égale à sa valeur absolue.

### Q4
> [!INDICATION]
> Poser $a_n = \sqrt{\bigl(\sum_{i\le n}p_X(i)^2\bigr)\bigl(\sum_{j\le n}p_Y(j)^2\bigr)}$. Q3 fournit alors exactement l'hypothèse de Q2 : que reste-t-il à vérifier pour appliquer Q2 ?

> [!INDICATION]
> Montrer que $(a_n)$ est croissante et majorée. Pour la majoration, comparer $p^2$ et $p$ quand $0 \le p \le 1$, puis utiliser Q1.

> [!INDICATION]
> Conclure avec Q2, puis identifier la limite de $a_n$ grâce à la convergence des deux séries.

#### Solution

Posons
$$a_n = \sqrt{\Bigl(\sum_{i=0}^{n} p_X(i)^2\Bigr)\Bigl(\sum_{j=0}^{n} p_Y(j)^2\Bigr)}.$$
La suite $(a_n)$ est **croissante** (sommes partielles à termes positifs) et **majorée** : comme $0 \le p_X(i) \le 1$, on a $p_X(i)^2 \le p_X(i)$, d'où
$$\sum_{i=0}^{n} p_X(i)^2 \le \sum_{i=0}^{n} p_X(i)$$
et, d'après Q1,
$$\sum_{i=0}^{n} p_X(i) \le 1$$
de même $\sum_{j=0}^{n} p_Y(j)^2 \le 1$ ; donc $a_n \le 1$. D'après Q3, $P(X=Y,\ X\le n) \le a_n$ : Q2 s'applique, $(a_n)$ converge et
$$P(X=Y) \le \lim_{n\to+\infty} a_n.$$
Les deux séries $\sum_i p_X(i)^2$ et $\sum_j p_Y(j)^2$ convergent (termes positifs, sommes partielles majorées par 1), donc
$$\lim_{n\to+\infty} a_n = \sqrt{\Bigl(\sum_{i=0}^{+\infty} p_X(i)^2\Bigr)\Bigl(\sum_{j=0}^{+\infty} p_Y(j)^2\Bigr)}$$
et finalement
$$\boxed{P(X=Y) \le \sqrt{\Bigl(\sum_{i=0}^{+\infty} p_X(i)^2\Bigr)\Bigl(\sum_{j=0}^{+\infty} p_Y(j)^2\Bigr)}}$$

> [!METHODE]
> Structure type de l'exercice : une inégalité « locale » (Q3, à $n$ fixé) + un lemme de passage à la limite (Q2) + la vérification que la suite majorante convient (croissante, majorée) donnent l'inégalité « globale » (Q4).

**Rappel de cours — Exercice 1.** Pour une variable aléatoire discrète $X$ à valeurs dans $\mathbb{N}$, $\sum_n P(X=n) = 1$ (système complet d'événements). Si $X$ et $Y$ sont indépendantes, $P(X=i,\ Y=j) = P(X=i)P(Y=j)$. Continuité croissante : $A_n \uparrow A \Rightarrow P(A_n) \uparrow P(A)$. Cauchy-Schwarz dans $\mathbb{R}^{n+1}$ : $\sum x_i y_i \le \lVert x\rVert\,\lVert y\rVert$ pour des coordonnées positives. Enfin, si $0 \le p \le 1$ alors $p^2 \le p$, ce qui majore $\sum p(i)^2$ par $\sum p(i) = 1$.

## Exercice 2 — L'espace des suites vérifiant une récurrence linéaire d'ordre 2

Soient $N \ge 2$ un entier et $a,b$ deux réels. On note $E$ l'ensemble des vecteurs $u = (u_0,\dots,u_N) \in \mathbb{R}^{N+1}$ vérifiant, pour tout $n \in \{0,1,\dots,N-2\}$,
$$u_{n+2} = a\,u_{n+1} + b\,u_n.$$
Cet exercice illustre le va-et-vient entre algèbre linéaire (dimension, base) et suites récurrentes : la connaissance de $(u_0,u_1)$ détermine entièrement $u$.

**Rappel de cours** : un sous-espace vectoriel de $\mathbb{R}^{N+1}$ contient 0 et est stable par combinaisons linéaires. Une application linéaire $f : E \to F$ est un isomorphisme si et seulement si elle est bijective ; alors $\dim E = \dim F$. Pour une suite récurrente linéaire d'ordre 2, on essaie les suites géométriques $u_n = r^n$, ce qui conduit au **polynôme caractéristique** $p(x) = x^2 - ax - b$.

### Q1
> [!INDICATION]
> Quelles sont les deux propriétés à vérifier pour montrer que $E$ est un sous-espace vectoriel de $\mathbb{R}^{N+1}$ ?

> [!INDICATION]
> Le vecteur nul convient-il ? Si $u$ et $v$ vérifient la récurrence, que dire de $u + \lambda v$, terme par terme ?

#### Solution

- Le vecteur nul vérifie $0 = a\cdot 0 + b\cdot 0$, donc $0 \in E$.
- Si $u,v \in E$ et $\lambda \in \mathbb{R}$, alors $w = u + \lambda v$ vérifie, pour tout $n \in \{0,\dots,N-2\}$,
$$w_{n+2} = u_{n+2} + \lambda v_{n+2}$$
et comme $u_{n+2} = a u_{n+1} + b u_n$ et $v_{n+2} = a v_{n+1} + b v_n$,
$$w_{n+2} = a u_{n+1} + b u_n + \lambda\bigl(a v_{n+1} + b v_n\bigr)$$
$$a u_{n+1} + b u_n + \lambda\bigl(a v_{n+1} + b v_n\bigr) = a w_{n+1} + b w_n$$
donc $w \in E$.

Ainsi $E$ est un **sous-espace vectoriel** de $\mathbb{R}^{N+1}$.

### Q2
> [!INDICATION]
> L'application $\phi : u \mapsto (u_0,u_1)$ conserve-t-elle les combinaisons linéaires ? Pour étudier son noyau, partir de $u_0 = u_1 = 0$. Que donne la récurrence, rang par rang ?

> [!INDICATION]
> Côté surjectivité : étant donné $(\alpha,\beta) \in \mathbb{R}^2$, comment construit-on un élément de $E$ dont l'image est $(\alpha,\beta)$ ?

#### Solution

L'application $\phi : E \to \mathbb{R}^2$, $u \mapsto (u_0,u_1)$, est linéaire car prendre les deux premières coordonnées conserve les combinaisons linéaires.

**Injectivité** : si $\phi(u) = (0,0)$, alors $u_0 = u_1 = 0$ et la récurrence donne $u_2 = a u_1 + b u_0 = 0$, puis par récurrence immédiate $u_n = 0$ pour tout $n$ ; ainsi $\ker\phi = \{0\}$.

**Surjectivité** : étant donné $(\alpha,\beta) \in \mathbb{R}^2$, on pose $u_0 = \alpha$, $u_1 = \beta$, puis $u_{n+2} = a u_{n+1} + b u_n$ pour $n = 0,\dots,N-2$ : on construit un élément $u \in E$ tel que $\phi(u) = (\alpha,\beta)$.

Ainsi $\phi$ est un **isomorphisme**, et
$$\boxed{\dim E = 2}$$

> [!METHODE]
> Pour une récurrence linéaire homogène qui exprime chaque terme à partir des $d$ précédents, les $d$ premiers termes peuvent être choisis librement. L'application $u \mapsto (u_0,\dots,u_{d-1})$ est alors un isomorphisme de l'espace des solutions sur $\mathbb{R}^d$. L'existence se prouve par construction et l'unicité par récurrence.

### Q3
> [!INDICATION]
> Tester $v_r = (1,r,\dots,r^N)$ dans la récurrence : à quelle condition sur $r$ a-t-on $r^{n+2} = a r^{n+1} + b r^n$ pour tout $n$ ?

> [!INDICATION]
> Mettre $r^n$ en facteur ; quelle valeur de $n$ donne la condition la plus forte, et pourquoi est-elle suffisante ?

#### Solution

Par définition de $v_r$, on prend $r^0=1$ même si $r=0$. $v_r \in E$ si et seulement si, pour tout $n \in \{0,\dots,N-2\}$,
$$r^{n+2} = a r^{n+1} + b r^n$$
c'est-à-dire si et seulement si, pour tout $n$,
$$r^n\bigl(r^2 - ar - b\bigr) = 0.$$
Pour $n = 0$, on obtient la condition nécessaire $r^2 - ar - b = 0$, qui est aussi suffisante (multiplier par $r^n$). Donc
$$\boxed{v_r \in E \iff p(r) = 0}$$
où $p(x) = x^2 - ax - b$ : les réels cherchés sont les **racines réelles** de $p$.

> [!METHODE]
> Suites géométriques et récurrence linéaire : $u_n = r^n$ est solution si et seulement si $r$ est racine du polynôme caractéristique. C'est le réflexe de base de tout l'exercice 2.

### Q4a
> [!INDICATION]
> Si $p$ a deux racines réelles distinctes $r_1 \ne r_2$, quels vecteurs de $E$ obtient-on grâce à Q3 ? Pour montrer qu'ils forment une base, que sais-tu de $\dim E$ (Q2) ? Que reste-t-il à vérifier ?

> [!INDICATION]
> Pour la liberté de $v_{r_1}$ et $v_{r_2}$ : écrire $\alpha v_{r_1} + \beta v_{r_2} = 0$ et lire les coordonnées d'indice 0 et 1. Pourquoi l'hypothèse $r_1 \ne r_2$ permet-elle de conclure ?

> [!INDICATION]
> Exprimer $\alpha$ et $\beta$ en fonction de $u_0$ et $u_1$ en résolvant le système des deux premières coordonnées.

#### Solution

D'après Q3, $v_{r_1}$ et $v_{r_2}$ sont dans $E$. Ils sont libres : si $\alpha v_{r_1} + \beta v_{r_2} = 0$, les coordonnées d'indice $0$ et $1$ donnent
$$\alpha + \beta = 0$$
$$\alpha r_1 + \beta r_2 = 0$$
et comme $r_1 \ne r_2$, ce système a pour seule solution $\alpha = \beta = 0$. Puisque $\dim E = 2$ :
$$\boxed{(v_{r_1},\, v_{r_2}) \text{ est une base de } E}$$

Tout élément $u \in E$ s'écrit donc, pour tout $n \in \{0,\dots,N\}$,
$$\boxed{u_n = \alpha\, r_1^{\,n} + \beta\, r_2^{\,n}}$$
avec $\alpha = \dfrac{u_1 - r_2 u_0}{r_1 - r_2}$ et $\beta = \dfrac{r_1 u_0 - u_1}{r_1 - r_2}$.

> [!PIEGE]
> Ne pas oublier de justifier la liberté : deux vecteurs dans un espace de dimension 2 forment une base **si et seulement s'ils sont libres**. Ici, la matrice du système obtenu avec les deux premières coordonnées a pour déterminant $r_2 - r_1 \ne 0$.

### Q4b
> [!INDICATION]
> Si $r$ est racine double de $p$, quelles relations obtient-on entre $r$, $a$ et $b$ (utiliser $p(r)=0$ et $p'(r)=0$) ? Quelle forme prend alors la récurrence ?

> [!INDICATION]
> Vérifier, comme le suggère l'énoncé, que $w = (n r^n)_{0\le n\le N}$ est dans $E$ : calculer $w_{n+2}$ et $2r w_{n+1} - r^2 w_n$.

> [!INDICATION]
> $v_r$ et $w$ sont-ils libres ? Lire les coordonnées 0 et 1. Que se passe-t-il si $r = 0$ ?

#### Solution

Si $r$ est racine double de $p$, alors $p(r) = 0$ et $p'(r) = 2r - a = 0$, donc $a = 2r$ et $b = -r^2$ ; la récurrence s'écrit $u_{n+2} = 2r\,u_{n+1} - r^2 u_n$.

D'après Q3, $v_r = (r^n)_{0\le n\le N} \in E$. Posons $w = (n r^n)_{0\le n\le N}$, c'est-à-dire $w = (0, r, 2r^2, \dots, N r^N)$. Pour tout $n \in \{0,\dots,N-2\}$,
$$w_{n+2} = (n+2) r^{n+2}$$
et
$$2r\,w_{n+1} - r^2 w_n = 2(n+1) r^{n+2} - n r^{n+2}$$
$$2(n+1) r^{n+2} - n r^{n+2} = (n+2) r^{n+2}$$
donc $w \in E$.

- Si $r \ne 0$ : $v_r$ et $w$ sont libres (si $\alpha v_r + \beta w = 0$, la coordonnée d'indice $0$ donne $\alpha = 0$, celle d'indice $1$ donne $\beta r = 0$, donc $\beta = 0$). Comme $\dim E = 2$, $(v_r, w)$ est une base de $E$, et tout élément de $E$ s'écrit, pour tout $n \in \{0,\dots,N\}$,
$$\boxed{u_n = (\alpha + \beta n)\, r^n}$$
- Si $r = 0$ (c'est-à-dire $a = b = 0$), la récurrence devient $u_{n+2} = 0$. Les deux premières coordonnées sont arbitraires et $u_n = 0$ pour $2 \le n \le N$.
$$E = \{(s,t,0,\dots,0) \mid (s,t)\in\mathbb{R}^2\}.$$
Dans ce cas $w = 0$. Une base de $E$ est $(e_0, e_1)$ avec $e_0 = (1,0,\dots,0)$ et $e_1 = (0,1,0,\dots,0)$.

> [!PIEGE]
> Le cas $r = 0$ est dégénéré : le vecteur $(n r^n)$ est alors le vecteur nul, qui ne peut pas compléter $v_0$ en une base. Il faut traiter ce cas à part (ici $E$ est engendré par $e_0$ et $e_1$).

> [!METHODE]
> Pour une racine double $r \ne 0$, les vecteurs $(r^n)$ et $(n r^n)$ forment une base de $E$.
> Dans l'expression $u_n = (\alpha + \beta n) r^n$, les deux premières coordonnées donnent $\alpha=u_0$ et $\beta=u_1/r-u_0$.

### Q5a
> [!INDICATION]
> Identifier $a$ et $b$, former le polynôme caractéristique $p(x) = x^2 - ax - b$ et le factoriser : quelles racines obtient-on ? Quel résultat de Q4 s'applique alors ?

> [!INDICATION]
> Écrire $u_n = \alpha r_1^n + \beta r_2^n$, puis traduire $u_0 = 0$ et $u_1 = 1$ : un système linéaire en $\alpha, \beta$.

#### Solution

Ici $a = -2$ et $b = 3$, donc $p(x) = x^2 + 2x - 3 = (x-1)(x+3)$ : deux racines réelles distinctes $r_1 = 1$ et $r_2 = -3$. D'après Q4a, pour tout $n \in \{0,\dots,N\}$,
$$u_n = \alpha + \beta (-3)^n.$$
Les conditions $u_0 = 0$ et $u_1 = 1$ donnent
$$\alpha + \beta = 0$$
$$\alpha - 3\beta = 1$$
d'où $\beta = -1/4$ et $\alpha = 1/4$. Finalement, pour tout $n \in \{0,\dots,N\}$ :
$$\boxed{u_n = \frac{1 - (-3)^n}{4}}$$
(Cohérence : la formule donne $u_2 = -2$ et la récurrence donne $-2u_1 + 3u_0 = -2$.)

### Q5b
> [!INDICATION]
> Même démarche : polynôme caractéristique, discriminant, nature des racines. Quelle situation de Q4 retrouve-t-on ?

> [!INDICATION]
> Écrire la forme générale $u_n = (\alpha + \beta n) r^n$ et résoudre pour $\alpha, \beta$ avec $u_0 = 0$, $u_1 = 1$. Simplifier le résultat.

#### Solution

Ici $a = 4$ et $b = -4$, donc $p(x) = x^2 - 4x + 4 = (x-2)^2$ : racine double $r = 2 \ne 0$. D'après Q4b, pour tout $n \in \{0,\dots,N\}$,
$$u_n = (\alpha + \beta n)\, 2^n.$$
Les conditions $u_0 = 0$ et $u_1 = 1$ donnent $\alpha = 0$ et $2(\alpha + \beta) = 1$, donc $\beta = 1/2$. Finalement, pour tout $n \in \{0,\dots,N\}$ :
$$\boxed{u_n = n\,2^{n-1}}$$
(car $u_n = \frac{n}{2}\,2^n$). Cohérence : la formule donne $u_2 = 4$ et la récurrence donne $4u_1 - 4u_0 = 4$.

**Rappel de cours — Exercice 2.** Pour la récurrence $u_{n+2} = a u_{n+1} + b u_n$ : le polynôme caractéristique est $p(x) = x^2 - ax - b$. Si $p$ a deux racines réelles distinctes $r_1, r_2$, les solutions sont les $u_n = \alpha r_1^n + \beta r_2^n$ (base $(r_1^n), (r_2^n)$). Si $p$ a une racine double $r \ne 0$, les solutions sont les $u_n = (\alpha + \beta n) r^n$ (base $(r^n), (n r^n)$). Dans tous les cas, l'application $u \mapsto (u_0, u_1)$ est un isomorphisme de l'espace des solutions vers $\mathbb{R}^2$, donc l'espace des solutions est de dimension 2 et $(u_0,u_1)$ détermine $u$ tout entière. Le cas $r = 0$ (racine double, $a=b=0$) est dégénéré : $u_n = 0$ pour $n \ge 2$.

## Bilan

**Méthodes à retenir** :

- **Exercice 1 (probabilités)** : système complet d'événements ($\sum P(X=n) = 1$) ; continuité croissante de la probabilité sur $A_n = \{X=Y,\ X\le n\} \uparrow \{X=Y\}$ ; indépendance $P(X=i,Y=i) = p_X(i)p_Y(i)$ ; Cauchy-Schwarz dans $\mathbb{R}^{n+1}$ sur les sommes partielles ; passage à la limite justifié car la suite majorante $a_n = \sqrt{\sum_{i\le n}p_X(i)^2 \sum_{j\le n}p_Y(j)^2}$ est croissante et majorée par 1 ($p^2 \le p$ pour $0\le p\le 1$). Ainsi $P(X=Y)$ est majorée par la limite de $a_n$.
- **Exercice 2 (récurrences linéaires d'ordre 2)** : $E$ est un sous-espace vectoriel de dimension 2, isomorphe à $\mathbb{R}^2$ par $u \mapsto (u_0,u_1)$ (unicité par récurrence, existence par construction). Les suites géométriques $(r^n)$ sont dans $E$ si et seulement si $p(r) = 0$ avec $p(x) = x^2 - ax - b$. Deux racines réelles distinctes $r_1 \ne r_2$ : base $(v_{r_1}, v_{r_2})$, $u_n = \alpha r_1^n + \beta r_2^n$. Racine double $r \ne 0$ : base $(v_r, (nr^n))$, $u_n = (\alpha+\beta n)r^n$. Si la racine double est nulle, $u_n = 0$ pour $2\le n\le N$.

**Pré-requis à revoir** : axiomes des probabilités et système complet d'événements ; sigma-additivité et continuité croissante d'une probabilité ; inégalité de Cauchy-Schwarz ; sous-espaces vectoriels, isomorphisme, dimension ; suites récurrentes linéaires d'ordre 2 et équation caractéristique.

**Questions classiques transposables à d'autres sujets** : majorer $P(X=Y)$ pour des variables indépendantes (Cauchy-Schwarz + limite monotone) ; dimension de l'espace des suites vérifiant une récurrence linéaire ; base d'un espace de suites via le polynôme caractéristique, cas racines distinctes / racine double ; résolution explicite d'une récurrence avec conditions initiales (Q5a, Q5b : vérifier toujours le résultat sur les premiers termes).
