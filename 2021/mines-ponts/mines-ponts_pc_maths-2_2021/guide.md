# Mines-Ponts PC — Maths 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a8df723d2b8f589d9f000b447fc2f118a27a071d#diff-d9324d4371d902861a19bd210eb7ebd3792529aa3095d7934c2e4b20c9546e7a) |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière PC, session 2021 (durée 3 heures, calculatrice et tout dispositif électronique interdits ; le sujet comporte 6 pages de texte). Le problème, « Polynômes à racines toutes réelles », comporte **31 questions** réparties en six sections :

- **Log-concavité des suites** (Q1–Q3) : log-concavité, log-concavité ultra, unimodalité ;
- **Polynômes réels à racines toutes réelles** (Q4–Q8) : stabilité par dérivation, polynôme réciproque, opérateur différentiel $Q(D)$ ;
- **Quelques exemples** (Q9–Q16) : matrices symétriques et racine carrée (Q9–Q11), polynômes de Laguerre (Q12–Q14), sommes de Bernoulli (Q15–Q16) ;
- **Théorème de Hermite-Sylvester** (Q17–Q21) : formes de Vandermonde et forme quadratique $q$ ;
- **Suite multiplicative de Polya-Schur** (Q22–Q25) : lemmes sur les suites multiplicatives ;
- **Théorème de Polya-Schur** (Q26–Q31) : caractérisation des suites strictement positives multiplicatives, avec le théorème de composition de Schur admis (théorème 1).

**Difficulté et gestion du temps** : 3 h pour 31 questions, soit environ 6 minutes par question en moyenne. Les questions courtes et sûres (Q1–Q3, Q9–Q10, Q12, Q15, Q22, Q26, Q28–Q29) doivent être enchaînées sans hésitation. Les questions charnières qui font la différence sont Q6 (ultra log-concavité), Q7–Q8 (opérateur différentiel), Q14 (racines de $L_n$), Q17–Q21 (Hermite-Sylvester), Q24 (zéros terminaux) et Q27/Q31 (théorème de Polya-Schur, où le théorème 1 admis est le ressort). La Q31 accepte explicitement toute tentative partielle.

**Notions mobilisées** : théorème de Rolle et multiplicités, discriminant, théorème spectral, Gram-Schmidt, fonctions génératrices, Vandermonde, formes quadratiques, relations entre coefficients et racines, séries entières, passage à la limite dans une suite de polynômes à racines toutes réelles.

## Log-concavité des suites

Cette section est un échauffement purement calculatoire sur les suites : log-concavité (Q1–Q2) puis unimodalité (Q3). **Rappel de cours** : une suite $(a_k)$ est log-concave si $a_j^2\ge a_{j-1}a_{j+1}$ pour tout $j$ ; elle est unimodale s'il existe un indice $j_0$ tel que la suite croisse jusqu'à $j_0$ puis décroisse. Pour les suites strictement positives, la log-concavité se lit sur les rapports successifs $r_j=a_j/a_{j-1}$ : elle équivaut à la décroissance de $(r_j)$.

### Q1
> [!INDICATION]
> Exprimer le rapport $\binom{n}{j}^{2}/\bigl(\binom{n}{j-1}\binom{n}{j+1}\bigr)$ à l'aide des factorielles, puis le comparer à 1.

> [!INDICATION]
> Le numérateur et le dénominateur sont des produits d'entiers consécutifs : calculer leur différence après simplification.

#### Solution

Soit $1\le j\le n-1$. Par définition des coefficients binomiaux,

$$\frac{\binom{n}{j}^{2}}{\binom{n}{j-1}\binom{n}{j+1}}=\frac{(j+1)(n-j+1)}{j(n-j)}.$$

Or

$$(j+1)(n-j+1)-j(n-j)=n+1>0,$$

donc le rapport est strictement supérieur à $1$, d'où

$$\boxed{\binom{n}{j}^{2}>\binom{n}{j-1}\binom{n}{j+1}\quad(1\le j\le n-1)}$$

La suite binomiale est donc log-concave (même strictement).

> [!METHODE]
> Pour montrer qu'une suite à termes strictement positifs est log-concave, comparer $a_j^2$ et $a_{j-1}a_{j+1}$ via leur **rapport**, qui se simplifie souvent beaucoup.

### Q2
> [!INDICATION]
> Poser $b_k=a_k/\binom{n}{k}$ et traduire l'hypothèse « ultra log-concave » sur les $b_k$.

> [!INDICATION]
> Revenir aux $a_k$ en multipliant par $\binom{n}{j}^2$, et utiliser Q1 ; discuter selon le signe de $a_{j-1}a_{j+1}$.

#### Solution

Posons $b_k=\dfrac{a_k}{\binom{n}{k}}$. L'hypothèse s'écrit $b_j^2\ge b_{j-1}b_{j+1}$, donc

$$a_j^2=\binom{n}{j}^{2}b_j^2\ge \binom{n}{j}^{2}b_{j-1}b_{j+1}=a_{j-1}a_{j+1}\,\frac{\binom{n}{j}^{2}}{\binom{n}{j-1}\binom{n}{j+1}}.$$

D'après Q1, le rapport $\dfrac{\binom{n}{j}^{2}}{\binom{n}{j-1}\binom{n}{j+1}}$ est $\ge1$. Si $a_{j-1}a_{j+1}\le0$, alors $a_j^2\ge0\ge a_{j-1}a_{j+1}$. Si $a_{j-1}a_{j+1}>0$, alors

$$a_j^2\ge a_{j-1}a_{j+1}\cdot\frac{\binom{n}{j}^{2}}{\binom{n}{j-1}\binom{n}{j+1}}\ge a_{j-1}a_{j+1}.$$

Dans les deux cas $a_j^2\ge a_{j-1}a_{j+1}$ : la suite $(a_k)$ est log-concave.

> [!PIEGE]
> On ne peut pas conclure directement « rapport $\ge1$ donc $a_j^2\ge a_{j-1}a_{j+1}$ » sans regarder le signe de $a_{j-1}a_{j+1}$ : c'est le cas négatif qui est trivial, le cas positif qui utilise Q1.

### Q3
> [!INDICATION]
> Les $a_k$ étant strictement positifs, passer aux rapports $r_j=a_j/a_{j-1}$ ; que dit la log-concavité sur la suite $(r_j)$ ?

> [!INDICATION]
> Choisir le dernier indice $j_0$ tel que $r_{j_0}\ge1$ et vérifier la croissance avant $j_0$, la décroissance après.

#### Solution

Les rapports $r_j=\dfrac{a_j}{a_{j-1}}$ ($1\le j\le n$) sont bien définis, et la log-concavité $a_j^2\ge a_{j-1}a_{j+1}$ équivaut, après division par $a_{j-1}a_j>0$, à $r_j\ge r_{j+1}$ : la suite $(r_j)$ est décroissante.

Soit $j_0$ le plus grand indice $j\in\{1,\dots,n\}$ tel que $r_j\ge1$, s'il en existe, et $j_0=0$ sinon. Pour $1\le i\le j_0$, on a $r_i\ge r_{j_0}\ge1$, donc $a_i\ge a_{i-1}$. Pour $j_0<i\le n$, la maximalité de $j_0$ donne $r_i<1$, donc $a_i<a_{i-1}$. Ainsi

$$\boxed{a_0\le a_1\le\cdots\le a_{j_0}\ge a_{j_0+1}\ge\cdots\ge a_n}$$

La suite $(a_k)$ est donc unimodulaire.

#### Compléments de cours — Log-concavité et unimodalité

**Log-concavité.** Une suite $(a_k)_{0\le k\le n}$ est log-concave si $a_j^2\ge a_{j-1}a_{j+1}$ pour $1\le j\le n-1$ ; elle est **ultra** log-concave si $(a_k/\binom{n}{k})$ est log-concave. Pour une suite strictement positive, log-concavité équivaut à la décroissance des rapports $r_j=a_j/a_{j-1}$ (Q3) : c'est le critère pratique. La suite binomiale est le modèle de suite log-concave (Q1), et elle sert de « jauge » pour la log-concavité ultra (Q2).

**Unimodalité.** Une suite strictement positive et log-concave est unimodale : le « pic » est l'indice où le rapport $r_j$ passe sous 1. Réciproquement, une suite unimodale n'est pas forcément log-concave : la log-concavité est plus forte (elle interdit les « creux » : $a_j^2\ge a_{j-1}a_{j+1}$ empêche la suite de remonter après avoir décru).

## Polynômes réels à racines toutes réelles

Cette section établit les trois outils de stabilité qui porteront tout le problème : la dérivation (Q4), le polynôme réciproque (Q5), et l'opérateur $D-\beta$ (Q7), combinés en Q8. **Rappel de cours** : théorème de Rolle ; si $a$ est racine de multiplicité $m$ de $P$, c'est racine de multiplicité $m-1$ de $P'$ ; un trinôme réel $AX^2+BX+C$ ($A\neq0$) est à racines toutes réelles si et seulement si son discriminant $B^2-4AC\ge0$ ; croissance comparée $x^k e^{-\alpha x}\to0$.

### Q4
> [!INDICATION]
> Noter les racines distinctes de $P$ et leurs multiplicités ; une racine de multiplicité $m$ de $P$ est racine de multiplicité $m-1$ de $P'$.

> [!INDICATION]
> Appliquer Rolle entre deux racines distinctes consécutives, puis compter : on doit trouver exactement $\deg P'$ racines réelles.

#### Solution

Notons $\alpha_1<\dots<\alpha_r$ les racines distinctes de $P$, de multiplicités $m_1,\dots,m_r$, avec $\sum m_i=n$. Si $m_i\ge2$, $\alpha_i$ est racine de $P'$ de multiplicité $m_i-1$ ; par le théorème de Rolle, $P'$ admet au moins une racine dans chaque $]\alpha_i,\alpha_{i+1}[$. Au total, $P'$ admet au moins

$$\sum_{i=1}^{r}(m_i-1)+(r-1)=n-1$$

racines réelles comptées avec multiplicité. Comme $\deg P'=n-1$, toutes les racines de $P'$ sont réelles.

> [!METHODE]
> Pour compter les racines de $P'$ : multiplicité diminuée d'une unité aux racines multiples + Rolle entre racines distinctes consécutives. C'est le comptage standard qui « remplit » exactement le degré.

### Q5
> [!INDICATION]
> Développer $X^nP(1/X)$ : c'est bien un polynôme. Son degré dépend de la multiplicité $m$ de $0$ comme racine de $P$.

> [!INDICATION]
> Pour $z\neq0$, relier $Q(z)$ à $P(1/z)$. Le nombre $0$ peut-il être racine de $Q$ ?

#### Solution

Avec $P=\sum_{j=0}^{n}a_jX^{j}$, le développement de $X^nP(1/X)$ donne

$$Q(X)=\sum_{j=0}^{n}a_jX^{n-j},$$

qui est bien un polynôme. Soit $m$ la multiplicité de $0$ comme racine de $P$ ($m=0$ si $a_0\neq0$) : les coefficients $a_0,\dots,a_{m-1}$ sont nuls et $a_m\neq0$. Le terme de plus haut degré de $Q$ est donc $a_mX^{n-m}$ :

$$\boxed{\deg Q=n-m}$$

En particulier, $\deg Q=n$ si et seulement si $P(0)\neq0$.

Soit $z\in\mathbb C$ une racine de $Q$. Le terme constant de $Q$ est $a_n\neq0$, donc $z\neq0$. L'égalité $Q(z)=z^nP(1/z)$ donne alors $P(1/z)=0$. Comme $P$ est à racines toutes réelles, $1/z$ est réel, donc $z$ aussi.

Ainsi $Q$ est à racines toutes réelles : ses racines sont les inverses des racines non nulles de $P$, et $0$ n'en fait pas partie.

> [!PIEGE]
> Le degré de $Q$ n'est $n$ que si $P(0)\neq0$ : la racine $0$ de $P$ « raccourcit » le polynôme réciproque. C'est pourquoi l'énoncé demande de préciser le degré. En revanche $0$ n'est jamais racine de $Q$, puisque $Q(0)=a_n\neq0$.

### Q6
> [!INDICATION]
> Appliquer successivement Q4, Q5, Q4 : $Q$ est à racines toutes réelles et de degré au plus 2.

> [!INDICATION]
> Calculer les coefficients de $Q$ : seuls les termes de $Q_2$ d'exposant $\ge n-k-1$ survivent aux dérivations.

> [!INDICATION]
> Un trinôme à racines toutes réelles a un discriminant positif : écrire cette inégalité et la simplifier avec le résultat de Q1.

#### Solution

$Q_1=P^{(k-1)}$ est à racines toutes réelles, de degré $n-k+1$ (Q4 itérée). $Q_2(X)=X^{n-k+1}Q_1(1/X)$ est à racines toutes réelles (Q5), de degré $\le n-k+1$. Enfin $Q=Q_2^{(n-k-1)}$ est à racines toutes réelles (Q4 itérée), de degré $\le2$.

Calculons $Q$ :

$$Q_2(X)=\sum_{j=k-1}^{n}a_j\,\frac{j!}{(j-k+1)!}\,X^{n-j}.$$

Après $n-k-1$ dérivations, il ne subsiste que les termes d'exposant $n-j\ge n-k-1$, c'est-à-dire $j\le k+1$ :

$$Q(X)=\frac{a_{k-1}(k-1)!(n-k+1)!}{2}\,X^{2}+a_k\,k!(n-k)!\,X+\frac{a_{k+1}(k+1)!(n-k-1)!}{2}.$$

Un polynôme réel de degré $\le2$ est à racines toutes réelles si et seulement si son discriminant est positif (le cas du degré $\le1$ est inclus : le discriminant vaut alors $B^2\ge0$). Avec $A=\frac{a_{k-1}(k-1)!(n-k+1)!}{2}$, $B=a_k k!(n-k)!$, $C=\frac{a_{k+1}(k+1)!(n-k-1)!}{2}$, on a $B^2-4AC\ge0$, soit

$$a_k^{2}(k!)^{2}\bigl((n-k)!\bigr)^{2}\ge a_{k-1}a_{k+1}(k-1)!(k+1)!(n-k+1)!(n-k-1)!,$$

ce qui, après division par $(k!)^2((n-k)!)^2$, devient

$$a_k^{2}\ge a_{k-1}a_{k+1}\,\frac{(k+1)(n-k+1)}{k(n-k)}.$$

D'après Q1, $\dfrac{(k+1)(n-k+1)}{k(n-k)}=\dfrac{\binom{n}{k}^{2}}{\binom{n}{k-1}\binom{n}{k+1}}$, donc

$$\boxed{\left(\frac{a_k}{\binom{n}{k}}\right)^{2}\ge \frac{a_{k-1}}{\binom{n}{k-1}}\cdot\frac{a_{k+1}}{\binom{n}{k+1}}\quad(1\le k\le n-1)}$$

La suite $(a_k)$ est donc ultra log-concave.

> [!METHODE]
> C'est le schéma général « polynôme à racines toutes réelles de degré 2 ⇒ discriminant ≥ 0 ⇒ inégalité ultra log-concave », qu'on réutilise en Q24 et Q28.

### Q7
> [!INDICATION]
> Montrer que $e^{\alpha x}D(e^{-\alpha x}P)=P'-\alpha P$. Poser $f=e^{-\alpha x}P$ : $f$ a les mêmes racines que $P$, et les racines de $P'-\alpha P$ sont celles de $f'$.

> [!INDICATION]
> Les racines multiples de $P$ et le théorème de Rolle donnent $\deg P-1$ racines de $P'-\alpha P$ ; si $\alpha\neq0$, il en manque une : la chercher au-delà de la plus grande racine (ou avant la plus petite) grâce à $f\to0$ à l'infini dans la direction où $e^{-\alpha x}$ décroît.

#### Solution

On a $D\bigl(e^{-\alpha x}P(x)\bigr)=e^{-\alpha x}\bigl(P'(x)-\alpha P(x)\bigr)$, donc

$$e^{\alpha x}D\bigl(e^{-\alpha x}P(x)\bigr)=P'(x)-\alpha P(x)=:R(x),$$

polynôme de degré $n$ si $\alpha\neq0$, et $n-1$ si $\alpha=0$. Si $\alpha=0$, $R=P'$ et le résultat est celui de Q4. On suppose désormais $\alpha\neq0$.

Notons $x_1<\dots<x_r$ les racines distinctes de $P$, de multiplicités $m_1,\dots,m_r$ (de somme $n$), et posons $f(x)=e^{-\alpha x}P(x)$. La fonction $f$ s'annule exactement aux points $x_i$ et $f'(x)=e^{-\alpha x}R(x)$ : les racines réelles de $R$ sont les zéros de $f'$.

- Chaque $x_i$ est racine de $R$ de multiplicité au moins $m_i-1$, car $(X-x_i)^{m_i-1}$ divise à la fois $P'$ et $P$.
- Le théorème de Rolle, appliqué à $f$ sur $[x_i,x_{i+1}]$, fournit une racine de $R$ dans chaque intervalle $]x_i,x_{i+1}[$, pour $1\le i\le r-1$.
- Supposons $\alpha>0$. Alors $f(x_r)=0$ et $f(x)\to0$ quand $x\to+\infty$ (croissances comparées). Fixons $b>x_r$ : $f(b)\neq0$, et quitte à changer $f$ en $-f$, $f(b)>0$. Il existe $M>b$ tel que $f(M)<f(b)$. Continue sur le segment $[x_r,M]$, $f$ y atteint son maximum en un point $c$. Comme $f(c)\ge f(b)$ dépasse $f(x_r)$ et $f(M)$, le point $c$ est intérieur, donc $f'(c)=0$ : $R$ a une racine $c>x_r$.
- Si $\alpha<0$, le même argument sur $]-\infty,x_1]$, où $f(x)\to0$ quand $x\to-\infty$, fournit une racine $c<x_1$.

Au total, $R$ admet au moins

$$\sum_{i=1}^{r}(m_i-1)+(r-1)+1=n$$

racines réelles comptées avec multiplicité. Comme $\deg R=n$, toutes les racines de $R$ sont réelles.

> [!PIEGE]
> Ne pas oublier le cas $\alpha=0$ (alors $R=P'$, degré $n-1$, Q4 suffit) et ne pas chercher la racine manquante du mauvais côté : elle est du côté où $e^{-\alpha x}$ tend vers 0. Le théorème de Rolle ne s'applique pas tel quel sur un intervalle non borné : on revient au maximum de $f$ sur un segment.

### Q8
> [!INDICATION]
> Factoriser $Q$ sur $\mathbb R$ en facteurs de degré 1 (ses racines sont réelles) : $Q(D)$ est un produit d'opérateurs $D-\beta_j$.

> [!INDICATION]
> Conclure par récurrence en utilisant Q7 à chaque facteur.

#### Solution

Écrivons $Q(X)=c\prod_{j=1}^{m}(X-\beta_j)$ avec $\beta_j\in\mathbb R$. Alors

$$Q(D)P=c\prod_{j=1}^{m}(D-\beta_j)\,P.$$

D'après Q7, si $R$ est à racines toutes réelles, $(D-\beta)R=R'-\beta R=e^{\beta x}D(e^{-\beta x}R)$ l'est aussi, quel que soit $\beta\in\mathbb R$. Par récurrence sur $m$, $Q(D)P$ est à racines toutes réelles.

Seul cas dégénéré : si $0$ est racine de $Q$ avec une multiplicité strictement supérieure à $\deg P$, alors $Q(D)P$ est le polynôme nul, pour lequel la question ne se pose pas.

> [!METHODE]
> Toute stabilité « locale » ($D-\beta$ préserve les racines réelles) se globalise par factorisation : c'est le principe derrière Q(D).

#### Compléments de cours — Stabilité par dérivation et opérateurs différentiels

**Rolle et multiplicités.** Si $P$ est scindé sur $\mathbb R$ et $\deg P=n$, alors $P'$ est scindé sur $\mathbb R$ (Q4) : entre deux racines distinctes consécutives, Rolle donne une racine de $P'$ ; une racine de multiplicité $m$ de $P$ en est une de multiplicité $m-1$ pour $P'$. Le compte $\sum(m_i-1)+(r-1)=n-1$ atteint exactement $\deg P'$.

**Polynôme réciproque.** $X^nP(1/X)$ échange les racines non nulles $\beta$ avec $1/\beta$ et conserve la multiplicité de 0 « en creux » (Q5) : il préserve donc le caractère scindé sur $\mathbb R$.

**Opérateur $D-\beta$.** L'astuce $e^{\beta x}D(e^{-\beta x}R)=R'-\beta R$ ramène l'opérateur à la dérivation d'une fonction auxiliaire $f=e^{-\beta x}R$, qui a les mêmes racines que $R$ et tend vers 0 du côté où $e^{-\beta x}$ décroît ; un extremum de $f$ sur un segment situé au-delà de la dernière racine fournit alors la racine supplémentaire (Q7). Conséquence : $Q(D)P$ est à racines toutes réelles dès que $P$ et $Q$ le sont (Q8).

## Quelques exemples

Cette section applique les outils précédents à trois exemples : matrices symétriques (Q9–Q11), polynômes orthogonaux de Laguerre pour le poids $e^{-x}$ sur $[0,+\infty[$ (Q12–Q14), et lois de Bernoulli (Q15–Q16). **Rappel de cours** : théorème spectral (toute matrice symétrique réelle est diagonalisable dans une base orthonormée, à valeurs propres réelles) ; produit scalaire sur $\mathbb R[X]$ et procédé de Gram-Schmidt ; fonction génératrice $\mathbb E[X^B]$ d'une variable aléatoire, produit des fonctions génératrices pour une somme de variables indépendantes.

### Q9
> [!INDICATION]
> Appliquer le théorème spectral à la matrice symétrique réelle $A$.

#### Solution

Il existe $P\in O(n)$ et $\lambda_1,\dots,\lambda_n\in\mathbb R$ telles que $A=P\,\mathrm{diag}(\lambda_1,\dots,\lambda_n)\,P^{-1}$. Alors

$$\chi_A(X)=\prod_{i=1}^{n}(X-\lambda_i)$$

est scindé sur $\mathbb R$ : toutes les racines de $\chi_A$ sont réelles.

### Q10
> [!INDICATION]
> Diagonaliser $A$ dans une base orthonormée (Q9) et prendre les racines carrées des valeurs propres, qui sont positives.

#### Solution

Avec les notations de Q9, les $\lambda_i$ sont positives ($\lambda_i\ge0$). Posons

$$C=P\,\mathrm{diag}\bigl(\sqrt{\lambda_1},\dots,\sqrt{\lambda_n}\bigr)\,P^{-1}.$$

$C$ est réelle, et symétrique car $P^{-1}=P^{\mathsf T}$. De plus $C^2=P\,\mathrm{diag}(\lambda_1,\dots,\lambda_n)\,P^{-1}=A$.

### Q11
> [!INDICATION]
> Écrire $A=C^2$ (Q10) avec $C$ symétrique, et chercher une matrice symétrique réelle dont les valeurs propres contiennent celles de $AB$.

> [!INDICATION]
> Si $ABU=\lambda U$ avec $\lambda\neq0$ et $U\neq0$, regarder le vecteur $V=CBU$ : de quelle matrice est-il vecteur propre ?

#### Solution

D'après Q10, $A=C^2$ avec $C$ symétrique réelle. La matrice $CBC$ est réelle et symétrique, car $(CBC)^{\mathsf T}=C^{\mathsf T}B^{\mathsf T}C^{\mathsf T}=CBC$ ; d'après Q9, ses valeurs propres complexes sont toutes réelles.

Soit $\lambda\in\mathbb C$ une valeur propre de $AB$ et $U\in\mathcal M_{n,1}(\mathbb C)$ non nul tel que $ABU=\lambda U$. Si $\lambda=0$, $\lambda$ est réel. Sinon, posons $V=CBU$. Comme $C^2=A$,

$$CV=ABU=\lambda U\neq0,$$

donc $V\neq0$, et

$$\begin{aligned}(CBC)V&=CB(CV)\\&=\lambda\,CBU\\&=\lambda V.\end{aligned}$$

Ainsi $\lambda$ est valeur propre de $CBC$, donc $\lambda$ est réel. **Les valeurs propres de $AB$ sont toutes réelles.**

> [!METHODE]
> Pour montrer que $AB$ a des valeurs propres réelles avec $A$ symétrique positive et $B$ symétrique : écrire $A=C^2$ et transporter un vecteur propre $U$ de $AB$ en $V=CBU$, vecteur propre de la matrice symétrique $CBC$. Si $A$ est de plus inversible, $C$ l'est aussi et l'on a directement la similitude $C^{-1}(AB)C=CBC$.

> [!PIEGE]
> « Positives » signifie $\lambda_i\ge0$ : rien ne dit que $A$, donc $C$, est inversible. Une preuve qui écrit $C^{-1}$ ne traite que le cas où toutes les valeurs propres de $A$ sont strictement positives.

### Q12
> [!INDICATION]
> Bilinéarité et symétrie sont évidentes ; pour la convergence, comparer $P(x)Q(x)e^{-x}$ à $e^{-x/2}$ en $+\infty$.

> [!INDICATION]
> Pour la définie positivité : $\phi(P,P)$ est l'intégrale d'une fonction continue positive ; quand est-elle nulle ?

#### Solution

$\phi$ est clairement bilinéaire et symétrique. Pour $P,Q\in\mathbb R[X]$, $x\mapsto P(x)Q(x)e^{-x}$ est continue sur $[0,+\infty[$ et dominée au voisinage de $+\infty$ par $Me^{-x/2}$, donc intégrable : $\phi(P,Q)$ est bien défini. Pour tout $P$, $\phi(P,P)\ge0$ comme intégrale d'une fonction positive. Si $P\neq0$, la fonction $x\mapsto P(x)^2e^{-x}$ est continue, positive, et strictement positive sur $[0,+\infty[$ sauf aux racines de $P$, en nombre fini ; elle n'est pas identiquement nulle, donc

$$\phi(P,P)=\int_0^{+\infty}P(x)^2e^{-x}\,dx>0.$$

Ainsi $\phi$ est définie positive : c'est un produit scalaire sur $\mathbb R[X]$.

### Q13
> [!INDICATION]
> La famille $(1,X,X^2,\dots)$ est libre (degrés échelonnés) : appliquer le procédé de Gram-Schmidt dans $(\mathbb R[X],\phi)$.

> [!INDICATION]
> Vérifier que la base orthonormée obtenue respecte les degrés : $\mathrm{Vect}(L_0,\dots,L_i)=\mathrm{Vect}(1,\dots,X^i)$.

#### Solution

Le procédé d'orthonormalisation de Gram-Schmidt appliqué à la base $(X^i)_{i\ge0}$ fournit une famille orthonormée $(L_i)_{i\in\mathbb N}$ telle que $\mathrm{Vect}(L_0,\dots,L_i)=\mathrm{Vect}(1,X,\dots,X^i)$ pour tout $i$ ; en particulier $\deg L_i=i$ et $\phi(L_i,L_j)=\delta_{i,j}$.

### Q14
> [!INDICATION]
> Montrer d'abord que $L_n$ est orthogonale à tout polynôme de degré $<n$.

> [!INDICATION]
> Si $L_n$ avait moins de $n$ changements de signe, multiplier $L_n$ par le polynôme des racines de changement de signe : l'intégrale $\phi(L_n,R)$ serait à la fois nulle et non nulle.

#### Solution

Pour $k<n$, $X^k\in\mathrm{Vect}(L_0,\dots,L_k)$, donc $\phi(L_n,X^k)=0$ : $L_n$ est orthogonale à tout polynôme de degré $<n$. Notons $\alpha_1<\dots<\alpha_p$ les racines réelles de $L_n$ en lesquelles $L_n$ change de signe (multiplicité impaire). Si $p<n$, posons $R(X)=\prod_{i=1}^{p}(X-\alpha_i)$, de degré $p<n$ : on a $\phi(L_n,R)=0$. Mais $L_nR$ garde un signe constant sur $\mathbb R$ (chaque changement de signe de $L_n$ est compensé par celui de $R$) et, polynôme non nul, ne s'annule qu'un nombre fini de fois ; donc $x\mapsto L_n(x)R(x)e^{-x}$ est continue, de signe constant et non identiquement nulle sur $[0,+\infty[$, d'où $\int_0^{+\infty}L_nRe^{-x}\,dx\neq0$ : contradiction. Donc $p=n$ : $L_n$ a $n$ racines réelles distinctes, toutes ses racines sont réelles (et simples).

> [!PIEGE]
> L'argument du signe constant exige de ne prendre que les racines de **changement de signe** (multiplicité impaire) : c'est pourquoi on aboutit à $n$ racines distinctes, toutes simples.

### Q15
> [!INDICATION]
> Reconnaître dans $P(X)=\sum p_kX^k=\mathbb E[X^B]$ la fonction génératrice de $B$.

> [!INDICATION]
> Par indépendance, la fonction génératrice d'une somme est le produit des fonctions génératrices ; conclure sur la forme de $P$.

#### Solution

$P(X)=\mathbb E\bigl[X^{B}\bigr]$ est la fonction génératrice de $B=\sum_{i=1}^nB_i$. Par indépendance des $B_i$,

$$\begin{aligned}P(X)&=\prod_{i=1}^{n}\mathbb E\bigl[X^{B_i}\bigr]\\&=\prod_{i=1}^{n}\bigl((1-b_i)+b_iX\bigr).\end{aligned}$$

Chaque facteur est un polynôme réel de degré au plus $1$, et $P$ n'est pas nul puisque $P(1)=1$ : les racines de $P$ sont celles des facteurs de degré $1$, donc toutes réelles.

### Q16
> [!INDICATION]
> Montrer d'abord que toutes les racines de $P$ sont $\le0$ : que vaut $P(x)$ pour $x>0$ ?

> [!INDICATION]
> Mettre chaque facteur $(X-\alpha_j)$ sous la forme $b_j(X-\alpha_j)$ avec $b_j\in\,]0,1]$, et utiliser $P(1)=1$ pour normaliser le produit des $b_j$.

> [!INDICATION]
> Conclure en reconnaissant des fonctions génératrices de Bernoulli.

#### Solution

Pour $x>0$, $P(x)=\sum p_kx^k>0$ (coefficients $\ge0$, non tous nuls puisque $P(1)=1$) : $P$ n'a pas de racine $>0$. Ses racines étant toutes réelles, elles sont toutes $\le0$. Supposons d'abord $p_n\neq0$ et écrivons, avec des $\alpha_j\le0$,

$$P(X)=p_n\prod_{j=1}^{n}(X-\alpha_j).$$

Pour chaque $j$, posons $b_j=\dfrac{1}{1-\alpha_j}\in\,]0,1]$ (avec $b_j=1\iff\alpha_j=0$). On a $(1-b_j)+b_jX=b_j(X-\alpha_j)$, et comme $P(1)=p_n\prod(1-\alpha_j)=1$,

$$\prod_{j=1}^{n}b_j=p_n,$$

donc

$$P(X)=\prod_{j=1}^{n}\bigl((1-b_j)+b_jX\bigr).$$

Chaque facteur est la fonction génératrice d'une variable de Bernoulli de paramètre $b_j\in\,]0,1]$. Si les $B_j\sim\mathcal B(b_j)$ sont indépendantes, la fonction génératrice de $\sum B_j$ est le produit des fonctions génératrices, c'est-à-dire $P$ ; en identifiant les coefficients,

$$\boxed{p_k=\mathbb P\Bigl(\sum_{j=1}^{n}B_j=k\Bigr)\quad\text{pour tout }k=0,\dots,n.}$$

Si $\deg P=d<n$, le même raisonnement fournit $d$ variables ; on les complète par $n-d$ variables de Bernoulli de paramètre $0$ (presque sûrement nulles, de fonction génératrice $1$), l'ensemble étant choisi indépendant : la somme a la même loi.

#### Compléments de cours — Matrices symétriques, Laguerre, Bernoulli

**Racine carrée symétrique (Q9–Q11).** Toute matrice symétrique réelle $A$ s'écrit $P\,\mathrm{diag}(\lambda_i)\,P^{-1}$ avec $P$ orthogonale et $\lambda_i\in\mathbb R$ ; si les $\lambda_i$ sont positives, $C=P\,\mathrm{diag}(\sqrt{\lambda_i})\,P^{-1}$ est symétrique et vérifie $C^2=A$. Conséquence : si $B$ est symétrique, toute valeur propre non nulle de $AB$ est valeur propre de la matrice symétrique $CBC$, donc réelle. Lorsque les $\lambda_i$ sont strictement positives, $C$ est inversible et $AB$ est même semblable à $CBC$.

**Polynômes de Laguerre (Q12–Q14).** $\phi(P,Q)=\int_0^{+\infty}PQe^{-x}\,dx$ est un produit scalaire sur $\mathbb R[X]$ (croissance comparée pour la convergence ; positive définie car $\int P^2e^{-x}=0$ force $P\equiv0$). Gram-Schmidt sur $(X^i)$ fournit les polynômes de Laguerre orthonormés $L_i$, de degré $i$, orthogonaux à $\mathbb R_{i-1}[X]$. Pour les racines : si $L_n$ changeait de signe en moins de $n$ points, le produit de $L_n$ par le polynôme de ces racines serait de signe constant, d'intégrale nulle et non nulle à la fois — d'où $n$ racines réelles simples.

**Bernoulli et fonctions génératrices (Q15–Q16).** La fonction génératrice d'une $\mathcal B(b)$ est $(1-b)+bX$ ; par indépendance, celle d'une somme est le produit. Réciproquement (Q16), un polynôme à coefficients $\ge0$, scindé sur $\mathbb R$ et normalisé par $P(1)=1$ n'a que des racines $\le0$, et chaque racine $\alpha$ fournit un facteur $b(X-\alpha)$ avec $b=1/(1-\alpha)\in\,]0,1]$ : c'est exactement une fonction génératrice de Bernoulli. Moralité : les lois sur $\{0,\dots,n\}$ dont le polynôme générateur est à racines toutes réelles sont exactement les lois de sommes de variables de Bernoulli indépendantes.

## Théorème de Hermite-Sylvester

Cette section relie racines d'un polynôme et signe d'une forme quadratique : les sommes de Newton $s_k$ définissent $q(x)=\sum s_{i+j-2}x_ix_j$, et l'on montre que $P$ est à racines toutes réelles si et seulement si $q\ge0$ sur $\mathbb R^n$. **Rappel de cours** : matrice de Vandermonde $(\lambda^{i-1})$ inversible dès que les $\lambda$ sont distincts ; pour une forme linéaire complexe $L$, $\mathrm{Re}\,L$ et $\mathrm{Im}\,L$ sont des formes réelles, et $b\,\mathrm{Re}\,\psi+c\,\mathrm{Im}\,\psi=\frac{b-ic}{2}\psi+\frac{b+ic}{2}\bar\psi$ sur $\mathbb R^n$ (où $\bar\psi$ prend les valeurs conjuguées de celles de $\psi$) ; une famille de $p\le n$ formes linéaires indépendantes sur $\mathbb R^n$ réalise toutes les valeurs possibles dans $\mathbb R^p$ (surjectivité).

Notations de l'énoncé : $\phi_k(x)=\sum_{i=1}^{n}x_i\alpha_k^{\,i-1}$, $\psi_k(x)=\sum_{i=1}^{n}x_i\beta_k^{\,i-1}$ et $\bar\psi_k(x)=\sum_{i=1}^{n}x_i\bar\beta_k^{\,i-1}$ pour $x=(x_1,\dots,x_n)$.

### Q17
> [!INDICATION]
> Voir chaque forme comme une « ligne » $\lambda^{i-1}$ de la matrice des coordonnées : reconnaître une matrice de Vandermonde.

> [!INDICATION]
> Évaluer une combinaison linéaire nulle sur les $r+2s$ premiers vecteurs de la base canonique (pourquoi $r+2s\le n$ ?) ; le déterminant de Vandermonde est non nul car les racines sont distinctes.

#### Solution

Posons $N=r+2s$ et notons $\lambda_1,\dots,\lambda_N$ les nombres $\alpha_1,\dots,\alpha_r,\beta_1,\bar\beta_1,\dots,\beta_s,\bar\beta_s$. Ce sont les racines complexes distinctes de $P$ : ils sont deux à deux distincts, et $N\le n$ puisque la somme des multiplicités vaut $n$. Les formes de l'énoncé sont les $\Phi_p:x\mapsto\sum_{i=1}^{n}x_i\lambda_p^{\,i-1}$, pour $1\le p\le N$.

Soit $c_1,\dots,c_N\in\mathbb C$ tels que $\sum_{p=1}^{N}c_p\Phi_p=0$. En évaluant cette forme sur le $i$-ième vecteur de la base canonique de $\mathbb C^n$, on obtient, pour tout $i\in\{1,\dots,N\}$,

$$\sum_{p=1}^{N}c_p\lambda_p^{\,i-1}=0.$$

C'est un système linéaire homogène carré d'inconnues $c_1,\dots,c_N$. Sa matrice $(\lambda_p^{\,i-1})_{1\le i,p\le N}$ est une matrice de Vandermonde (transposée), de déterminant

$$\prod_{1\le p<q\le N}(\lambda_q-\lambda_p)\neq0.$$

Le système n'a donc que la solution nulle : tous les $c_p$ sont nuls, et la famille est libre.

### Q18
> [!INDICATION]
> Développer le carré $\bigl(\sum_i x_i\lambda^{i-1}\bigr)^2$ en une somme double, puis regrouper les termes en $\alpha_\ell$, $\beta_j$, $\bar\beta_j$ pour reconnaître $s_{i+j-2}$.

#### Solution

Pour tout $\lambda\in\mathbb C$ et tout $x\in\mathbb C^n$, en développant le carré,

$$\Bigl(\sum_{i=1}^{n}x_i\lambda^{i-1}\Bigr)^{2}=\sum_{i,i'=1}^{n}x_ix_{i'}\lambda^{i+i'-2}.$$

Appliquons ceci à $\lambda=\alpha_\ell$, $\beta_j$ et $\bar\beta_j$ dans la définition de $q$, puis regroupons :

$$q(x)=\sum_{i,i'=1}^{n}x_ix_{i'}\Bigl[\sum_{\ell=1}^{r}m_\ell\alpha_\ell^{\,i+i'-2}+\sum_{j=1}^{s}n_j\bigl(\beta_j^{\,i+i'-2}+\bar\beta_j^{\,i+i'-2}\bigr)\Bigr].$$

Le crochet est exactement $s_{i+i'-2}$, d'où

$$\boxed{q(x)=\sum_{i,i'=1}^{n}s_{i+i'-2}\,x_ix_{i'}.}$$

### Q19
> [!INDICATION]
> Si $P$ est à racines toutes réelles, il n'y a pas de racines complexes non réelles : que devient la formule de Q18 pour $x\in\mathbb R^n$ ?

#### Solution

Si $P$ est à racines toutes réelles, alors $s=0$ et, d'après Q18, pour $x\in\mathbb R^n$,

$$q(x)=\sum_{\ell=1}^{r}m_\ell\phi_\ell(x)^{2}\ge0,$$

car chaque $\phi_\ell(x)$ est réel. Donc

$$\boxed{q(x)\ge0\quad\text{pour tout }x\in\mathbb R^n.}$$

### Q20
> [!INDICATION]
> Écrire la combinaison réelle nulle avec $\mathrm{Re}\,\psi,\mathrm{Im}\,\psi$, puis la réécrire comme combinaison complexe de $\psi$ et $\bar\psi$.

> [!INDICATION]
> Une forme complexe nulle sur $\mathbb R^n$ est nulle sur $\mathbb C^n$ ; conclure avec Q17.

#### Solution

Supposons $r<n$ et soit une combinaison réelle nulle sur $\mathbb R^n$ :

$$\sum_{\ell=1}^{r}a_\ell\phi_\ell+\sum_{j=1}^{s}\bigl(b_j\,\mathrm{Re}\,\psi_j+c_j\,\mathrm{Im}\,\psi_j\bigr)=0.$$

Pour $x\in\mathbb R^n$, $\bar\psi_j(x)$ est le conjugué de $\psi_j(x)$, donc $\mathrm{Re}\,\psi_j=\dfrac{\psi_j+\bar\psi_j}{2}$ et $\mathrm{Im}\,\psi_j=\dfrac{\psi_j-\bar\psi_j}{2i}$ sur $\mathbb R^n$. En posant $u_j=\dfrac{b_j-ic_j}{2}$ et $v_j=\dfrac{b_j+ic_j}{2}$, la forme linéaire complexe

$$L=\sum_{\ell=1}^{r}a_\ell\phi_\ell+\sum_{j=1}^{s}\bigl(u_j\psi_j+v_j\bar\psi_j\bigr)$$

s'annule donc sur $\mathbb R^n$, puis sur $\mathbb C^n$ tout entier : tout $z\in\mathbb C^n$ s'écrit $z=x+iy$ avec $x,y\in\mathbb R^n$, et $L(z)=L(x)+iL(y)=0$. D'après Q17, $a_\ell=0$ et $u_j=v_j=0$, donc $b_j=u_j+v_j=0$ et $c_j=i(u_j-v_j)=0$. Les formes $\phi_1,\dots,\phi_r,\mathrm{Re}\,\psi_1,\mathrm{Im}\,\psi_1,\dots,\mathrm{Re}\,\psi_s,\mathrm{Im}\,\psi_s$ sont $\mathbb R$-linéairement indépendantes.

### Q21
> [!INDICATION]
> Le sens direct est Q19. Pour la réciproque : si $s\ge1$, remarquer que $r+2s\le n$ et que les formes de Q20, indépendantes, réalisent toutes les valeurs possibles.

> [!INDICATION]
> Choisir $x$ annulant toutes les formes sauf $\mathrm{Im}\,\psi_1(x)=1$, et utiliser $\psi^2+\bar\psi^2=2(\mathrm{Re}\,\psi)^2-2(\mathrm{Im}\,\psi)^2$ pour évaluer $q(x)$.

#### Solution

($\Rightarrow$) C'est Q19.

($\Leftarrow$) Supposons $q\ge0$ sur $\mathbb R^n$ et, par l'absurde, que $P$ a une racine non réelle : $s\ge1$. Comme $\sum m_\ell+2\sum n_j=n$ avec $m_\ell,n_j\ge1$, on a $r+2s\le n$. Les $r+2s$ formes réelles indépendantes de Q20 définissent une application linéaire de $\mathbb R^n$ dans $\mathbb R^{r+2s}$, de rang $r+2s$, donc surjective (c'est l'existence que l'énoncé autorise à utiliser sans justification). Il existe donc $x\in\mathbb R^n$ avec $\phi_\ell(x)=0$ pour tout $\ell$, $\mathrm{Re}\,\psi_1(x)=0$, $\mathrm{Im}\,\psi_1(x)=1$, et $\mathrm{Re}\,\psi_j(x)=\mathrm{Im}\,\psi_j(x)=0$ pour $j\ge2$. Alors, d'après Q18 et l'identité $\psi^2+\bar\psi^2=2(\mathrm{Re}\,\psi)^2-2(\mathrm{Im}\,\psi)^2$ de l'énoncé :

$$q(x)=2n_1\bigl((\mathrm{Re}\,\psi_1(x))^{2}-(\mathrm{Im}\,\psi_1(x))^{2}\bigr)=-2n_1<0,$$

ce qui contredit $q\ge0$. Donc $s=0$ :

$$\boxed{P\text{ à racines toutes réelles}\iff q\ge0\text{ sur }\mathbb R^n.}$$

> [!METHODE]
> C'est le schéma « forme quadratique écrite sur des formes linéaires indépendantes » : pour nier $q\ge0$, on choisit un vecteur qui annule toutes les formes sauf une, affectée d'un signe négatif.

#### Compléments de cours — Hermite-Sylvester

**Sommes de Newton et forme quadratique.** Pour $P$ de degré $n$ de racines $\lambda$ (avec multiplicités), $s_k=\sum m_\lambda\lambda^k$ et la forme quadratique $q(x)=\sum_{i,i'}s_{i+i'-2}x_ix_{i'}$ s'écrit $q(x)=\sum_\lambda m_\lambda\bigl(\sum_i x_i\lambda^{i-1}\bigr)^2$ (Q18) : c'est la somme des $T(\lambda)^2$ sur les racines $\lambda$ de $P$ comptées avec multiplicité, où $T=\sum_i x_iX^{i-1}$.

**Vandermonde (Q17).** Les formes $\Phi_\lambda(x)=\sum_i x_i\lambda^{i-1}$, indexées par $N\le n$ nombres $\lambda$ distincts, sont libres : évaluée sur les $N$ premiers vecteurs de la base canonique, une combinaison nulle donne un système de Vandermonde, de déterminant non nul.

**Signe de $q$ (Q19–Q21).** Si $P$ est scindé sur $\mathbb R$, $q$ est somme de carrés réels. Réciproquement, si une racine complexe non réelle existe, les $r+2s\le n$ formes réelles $\phi_\ell,\mathrm{Re}\,\psi_j,\mathrm{Im}\,\psi_j$ sont indépendantes (Q20, via Q17 et la complexification), donc surjectives collectivement : on peut annuler toutes les formes sauf $\mathrm{Im}\,\psi_1$, et $q$ prend alors la valeur $-2n_1<0$. D'où le critère de Hermite-Sylvester.

## Suite multiplicative de Polya-Schur

Ici, $\Gamma$ transforme les coefficients : $\Gamma(\sum a_kX^k)=\sum a_k\gamma_kX^k$, et $(\gamma_n)$ est **multiplicative** si $\Gamma$ préserve les polynômes à racines toutes réelles. Cette section prépare le théorème final par des lemmes : $XP'$ (Q22), suites décalées (Q23), structure des zéros (Q24) et du signe (Q25). **Rappel de cours** : discriminant d'un trinôme ; ultra log-concavité des coefficients d'un polynôme scindé (Q6) ; relations entre coefficients et racines rappelées par l'énoncé (pour un polynôme $\sum c_jX^j$ de degré $m$ et de racines $r_i$ : $c_{m-1}^2-2c_mc_{m-2}=c_m^2\sum r_i^2$).

### Q22
> [!INDICATION]
> Calculer $\Gamma(P)$ quand $\gamma_n=n$ : faire apparaître une dérivée.

#### Solution

Si $\gamma_n=n$, alors

$$\Gamma(P)=\sum_{k=0}^{n}a_k\,k\,X^{k}=XP'(X).$$

Si $P$ est à racines toutes réelles, $P'$ l'est aussi (Q4), donc $XP'$ l'est encore (la multiplication par $X$ ajoute la racine $0$) : la suite $(n)$ est multiplicative. (Pour $P$ constant, $\Gamma(P)$ est le polynôme nul : cas dégénéré, sans objet.)

### Q23
> [!INDICATION]
> Exprimer $\Gamma(X^kP)$ en fonction de l'opérateur $\Gamma_k$ de la suite décalée.

> [!INDICATION]
> $X^kP$ est à racines toutes réelles ; diviser le résultat par $X^k$.

#### Solution

Soit $\Gamma_k$ l'opérateur de la suite $(\gamma_{k+j})_{j\ge0}$. Pour $P=\sum a_jX^j$,

$$\Gamma(X^{k}P)=\sum_{j\ge0}a_j\gamma_{j+k}X^{j+k}=X^{k}\,\Gamma_k(P).$$

Si $P$ est à racines toutes réelles, $X^kP$ l'est aussi, donc $\Gamma(X^kP)$ l'est encore, et $X^k$ divise ce polynôme ; le quotient $\Gamma_k(P)$ est à racines toutes réelles. La suite $(\gamma_n)_{n\ge k}$ est multiplicative.

### Q24
> [!INDICATION]
> Commencer par $\gamma_{k+1}$ : appliquer Q6 à l'indice $k$ (coefficient nul) du polynôme $\Gamma((1+X)^{k+1})$, et le discriminant à $\Gamma(X^{k+1}-X^{k-1})$.

> [!INDICATION]
> Pour $m\ge k+2$, raisonner par récurrence sur les racines de $\Gamma((1+X)^m)$ : ses coefficients de $X^{m-1}$ et $X^{m-2}$ sont nuls, que dit alors la relation rappelée par l'énoncé sur la somme des carrés des racines ?

#### Solution

Supposons $\gamma_k=0$ et $\gamma_{k-1}\neq0$, avec $k>0$.

**Étape 1 : $\gamma_{k+1}=0$.** Raisonnons par l'absurde et supposons $\gamma_{k+1}\neq0$. Alors $\Gamma((1+X)^{k+1})=\sum_{j=0}^{k+1}\binom{k+1}{j}\gamma_jX^j$ est de degré $k+1$ et à racines toutes réelles. D'après Q6, la suite de ses coefficients $a_j=\binom{k+1}{j}\gamma_j$ est ultra log-concave : la suite des $a_j/\binom{k+1}{j}=\gamma_j$, pour $0\le j\le k+1$, est log-concave. À l'indice $k$, où $\gamma_k=0$ :

$$0=\gamma_k^{2}\ge\gamma_{k-1}\gamma_{k+1}.$$

D'autre part, $X^{k+1}-X^{k-1}=X^{k-1}(X-1)(X+1)$ est à racines toutes réelles, donc

$$\Gamma(X^{k+1}-X^{k-1})=X^{k-1}\bigl(\gamma_{k+1}X^{2}-\gamma_{k-1}\bigr)$$

l'est aussi. Le trinôme $\gamma_{k+1}X^2-\gamma_{k-1}$, de degré $2$, est donc à racines toutes réelles : son discriminant $4\gamma_{k+1}\gamma_{k-1}$ est positif. Finalement $\gamma_{k-1}\gamma_{k+1}=0$, ce qui est absurde puisque $\gamma_{k-1}$ et $\gamma_{k+1}$ sont non nuls. Donc

$$\boxed{\gamma_{k+1}=0.}$$

**Étape 2 : récurrence.** Soit $m\ge k+2$ ; supposons $\gamma_j=0$ pour $k\le j\le m-1$. Alors

$$\Gamma((1+X)^m)=\sum_{j=0}^{k-1}\binom{m}{j}\gamma_jX^j+\gamma_mX^m$$

est à racines toutes réelles. Supposons $\gamma_m\neq0$ : il est de degré $m$ ; notons $r_1,\dots,r_m$ ses racines (toutes réelles) et $c_j$ son coefficient de $X^j$. La relation rappelée par l'énoncé s'écrit

$$c_{m-1}^{2}-2c_mc_{m-2}=c_m^{2}\sum_{i=1}^{m}r_i^{2}.$$

Or $c_{m-1}$ et $c_{m-2}$ sont nuls, car $\gamma_{m-1}=\gamma_{m-2}=0$ (on a $m-2\ge k$), et $c_m=\gamma_m\neq0$. Donc $\sum r_i^2=0$ : les $r_i$, réelles, sont toutes nulles, et $\Gamma((1+X)^m)=\gamma_mX^m$. Cela contredit le coefficient non nul $\binom{m}{k-1}\gamma_{k-1}$ de $X^{k-1}$. Donc $\gamma_m=0$. Par récurrence,

$$\boxed{\gamma_m=0\quad\text{pour tout }m\ge k.}$$

> [!METHODE]
> Deux ingrédients récurrents : le discriminant d'un trinôme image, et la somme des carrés des racines quand les deux coefficients qui suivent le coefficient dominant sont nuls ($\sum r_i^2=0$ avec des $r_i$ réelles $\Rightarrow$ toutes les racines sont nulles).

> [!PIEGE]
> L'argument $\sum r_i^2=0\Rightarrow r_i=0$ n'a de sens que parce que les racines sont réelles : c'est là que sert l'hypothèse « à racines toutes réelles ».

### Q25
> [!INDICATION]
> Reprendre $\Gamma(X^{k+1}-X^{k-1})=X^{k-1}(\gamma_{k+1}X^2-\gamma_{k-1})$ : le discriminant est strictement positif puisque la suite ne s'annule pas.

#### Solution

Pour tout $k\ge1$, $X^{k+1}-X^{k-1}$ est à racines toutes réelles, donc $\Gamma(X^{k+1}-X^{k-1})=X^{k-1}(\gamma_{k+1}X^2-\gamma_{k-1})$ l'est aussi. Comme $\gamma_{k+1}\neq0$, le trinôme $\gamma_{k+1}X^2-\gamma_{k-1}$ est de degré $2$ et à racines toutes réelles : son discriminant $4\gamma_{k+1}\gamma_{k-1}$ est positif. Les deux facteurs étant non nuls, $\gamma_{k+1}\gamma_{k-1}>0$. Les termes d'indices de même parité sont donc de même signe (celui de $\gamma_0$ pour les indices pairs, celui de $\gamma_1$ pour les indices impairs) : la suite est de signe constant si $\gamma_0\gamma_1>0$, alternée si $\gamma_0\gamma_1<0$.

#### Compléments de cours — Suites multiplicatives (lemmes)

**Opérateur $\Gamma$ et décalages.** $\Gamma$ agit coefficient par coefficient. L'identité $\Gamma(X^kP)=X^k\Gamma_k(P)$ (Q23) ramène l'étude de la suite décalée à celle de la suite, multipliée par $X^k$. En particulier $\gamma_n=n$ convient car $\Gamma(P)=XP'$ (Q22).

**Zéros et signe.** Si $\gamma_k=0$ avec $\gamma_{k-1}\neq0$, alors $\gamma_m=0$ pour tout $m\ge k$ (Q24) : après son premier zéro, la suite est **nulle**. S'il n'y a pas de zéro, $\gamma_{k+1}\gamma_{k-1}>0$ pour tout $k$ (Q25) : le signe ne dépend que de la parité, d'où « signe constant ou alterné ».

## Théorème de Polya-Schur

Dans toute cette section, la suite $(\gamma_n)$ est strictement positive. Elle est de plus supposée multiplicative en Q26 et en Q28–Q30 ; en Q27 et en Q31, la multiplicativité est au contraire ce qu'il faut démontrer. Le théorème caractérise les suites strictement positives multiplicatives : les $Q_n(X)=\sum\gamma_k\binom{n}{k}X^k$ sont à racines toutes réelles et négatives (Q26), et réciproquement (Q27, via le théorème 1 admis et un passage à la limite). On en déduit log-concavité (Q28), rayon de convergence (Q29), et la caractérisation par la série $\sum\gamma_nx^n/n!$ (Q30–Q31).

**Outils** : théorème 1 de l'énoncé (composition de Schur, admis) : si $P,Q$ sont à racines toutes réelles et si les racines de $Q$ sont toutes de même signe, alors $P\circ Q=\sum a_kb_k k!X^k$ est à racines toutes réelles. Le cours ne dit rien des racines d'une limite de polynômes : le passage à la limite se fait à la main, grâce à la minoration $|S(z)|\ge|c|\,|\mathrm{Im}\,z|^{d}$ vérifiée par tout polynôme $S$ de degré $d$, de coefficient dominant $c$, à racines toutes réelles (établie en Q27).

### Q26
> [!INDICATION]
> Reconnaître $Q_n$ comme l'image de $(1+X)^n$ par $\Gamma$.

> [!INDICATION]
> $Q_n$ est à racines toutes réelles ; ses coefficients sont tous $>0$ : peut-elle avoir une racine $\ge0$ ?

#### Solution

$Q_n(X)=\sum_{k=0}^{n}\gamma_k\binom{n}{k}X^k=\Gamma((1+X)^n)$. Comme $(1+X)^n$ est à racines toutes réelles, $Q_n$ l'est aussi. De plus $\gamma_n>0$ donne $\deg Q_n=n$, et tous les coefficients de $Q_n$ sont strictement positifs, donc $Q_n(x)>0$ pour $x\ge0$ : aucune racine $\ge0$. Les $n$ racines, toutes réelles, sont strictement négatives.

### Q27
> [!INDICATION]
> Fixer $P$ à racines toutes réelles de degré $n$. Poser $P_m(X)=Q_m(X/m)$ et appliquer le théorème 1 à $P\circ P_m$.

> [!INDICATION]
> Faire tendre $m\to+\infty$ : les coefficients $c_{m,k}=\prod_{j<k}(1-j/m)$ tendent vers 1. Pour conserver « racines toutes réelles » à la limite, minorer $|S(z)|$ en fonction de $|\mathrm{Im}\,z|$ lorsque $S$ est à racines toutes réelles.

#### Solution

Supposons que pour tout $m$, $Q_m$ a toutes ses racines réelles et négatives. Fixons $P=\sum_{k=0}^{n}a_kX^k$ à racines toutes réelles, avec $a_n\neq0$. Pour $m\ge\max(n,1)$, posons $P_m(X)=Q_m(X/m)$ ; ses racines sont celles de $Q_m$ multipliées par $m>0$, donc toutes réelles et négatives. De plus, puisque $\binom{m}{k}\dfrac{1}{m^{k}}=\dfrac{1}{k!}\prod_{j=0}^{k-1}\Bigl(1-\dfrac{j}{m}\Bigr)$,

$$P_m(X)=\sum_{k=0}^{m}\frac{\gamma_k}{k!}\,c_{m,k}\,X^{k},$$

où $c_{m,k}=\prod_{j=1}^{k-1}\Bigl(1-\dfrac{j}{m}\Bigr)$ appartient à $]0,1]$ pour $k\le m$.

Par le théorème 1 appliqué à $P$ et $P_m$ (racines de $P_m$ toutes de même signe) :

$$R_m(X)=P\circ P_m(X)=\sum_{k=0}^{n}a_k\gamma_k\,c_{m,k}\,X^{k}$$

est à racines toutes réelles. Il est de degré $n$, de coefficient dominant $a_n\gamma_nc_{m,n}\neq0$.

**Passage à la limite.** Soit $S$ un polynôme réel de degré $d$, de coefficient dominant $c$, à racines toutes réelles $\rho_1,\dots,\rho_d$. Pour tout $z\in\mathbb C$, on a $|z-\rho_i|\ge|\mathrm{Im}(z-\rho_i)|=|\mathrm{Im}\,z|$, donc

$$\begin{aligned}|S(z)|&=|c|\prod_{i=1}^{d}|z-\rho_i|\\&\ge|c|\,|\mathrm{Im}\,z|^{d}.\end{aligned}$$

Appliquée à $R_m$, cette minoration donne, pour tout $z\in\mathbb C$ et tout $m\ge n$,

$$|R_m(z)|\ge|a_n|\,\gamma_n\,c_{m,n}\,|\mathrm{Im}\,z|^{n}.$$

Quand $m\to+\infty$, $c_{m,k}\to1$ pour chaque $k\le n$, donc $R_m(z)$, somme de $n+1$ termes, tend vers $\Gamma(P)(z)$. À la limite,

$$|\Gamma(P)(z)|\ge|a_n|\,\gamma_n\,|\mathrm{Im}\,z|^{n}.$$

Si $z$ n'est pas réel, le membre de droite est strictement positif, donc $\Gamma(P)(z)\neq0$ : toutes les racines de $\Gamma(P)$ sont réelles. Ceci valant pour tout $P$ à racines toutes réelles, $(\gamma_n)$ est multiplicative.

> [!METHODE]
> Pour montrer qu'une limite de polynômes à racines toutes réelles l'est encore, on ne dispose d'aucun théorème de cours sur la « continuité des racines ». On passe à la limite dans une inégalité : $|S(z)|\ge|c|\,|\mathrm{Im}\,z|^{d}$ interdit toute racine hors de l'axe réel, pourvu que le degré reste constant et que le coefficient dominant ne tende pas vers $0$.

> [!PIEGE]
> Le théorème 1 exige que les racines de $Q$ soient toutes de **même signe** : c'est pourquoi l'on applique le théorème à $P_m$, dont les racines sont toutes négatives, et non à un polynôme à racines réelles quelconque.

### Q28
> [!INDICATION]
> Appliquer Q6 à l'indice $k$ du polynôme $\Gamma((1+X)^{k+1})$ (de degré $k+1$ car $\gamma_{k+1}>0$).

> [!INDICATION]
> Les coefficients binomiaux se simplifient exactement : il reste $\gamma_k^2\ge\gamma_{k-1}\gamma_{k+1}$.

#### Solution

$R:=\Gamma((1+X)^{k+1})=\sum_{j=0}^{k+1}\binom{k+1}{j}\gamma_jX^j$ est à racines toutes réelles de degré $k+1$. Q6 à l'indice $k$, avec $a_j=\binom{k+1}{j}\gamma_j$, donne

$$\Bigl(\binom{k+1}{k}\gamma_k\Bigr)^{2}\ge \binom{k+1}{k-1}\gamma_{k-1}\gamma_{k+1}\cdot\frac{\binom{k+1}{k}^{2}}{\binom{k+1}{k-1}}.$$

Comme $\binom{k+1}{k}=k+1$ et $\binom{k+1}{k-1}=\frac{k(k+1)}{2}$, les deux membres contiennent le facteur $(k+1)^2$, d'où

$$\boxed{\gamma_k^{2}\ge\gamma_{k-1}\gamma_{k+1}\quad(k\ge1)}$$

La suite $(\gamma_n)$ est donc log-concave.

### Q29
> [!INDICATION]
> Suite strictement positive et log-concave : que dire des rapports $r_k=\gamma_{k+1}/\gamma_k$ ?

> [!INDICATION]
> En déduire une croissance géométrique $\gamma_n\le AB^n$, puis le rayon de $\sum\gamma_nx^n$.

#### Solution

La log-concavité et la positivité donnent $\dfrac{\gamma_{k+1}}{\gamma_k}\le\dfrac{\gamma_k}{\gamma_{k-1}}$ pour $k\ge1$ : les rapports $r_k=\dfrac{\gamma_{k+1}}{\gamma_k}$, pour $k\ge0$, forment une suite décroissante. Ils sont donc tous majorés par $M=r_0=\dfrac{\gamma_1}{\gamma_0}$, d'où, pour tout $n\ge0$,

$$\gamma_n=\gamma_0\,r_0r_1\cdots r_{n-1}\le\gamma_0M^{n}.$$

Pour $|x|<\dfrac1M$, on a $|\gamma_nx^n|\le\gamma_0(M|x|)^n$, terme général d'une série géométrique convergente. Par comparaison, la série $\sum\gamma_nx^n$ converge absolument pour $|x|<1/M$ : son rayon de convergence est $\ge1/M>0$.

### Q30
> [!INDICATION]
> Majorer $\gamma_n$ géométriquement (Q29) et comparer $\sum\gamma_nx^n/n!$ à l'exponentielle : rayon infini.

> [!INDICATION]
> Poser $P_n(X)=\Gamma((1+X/n)^n)=Q_n(X/n)$ : racines toutes négatives (Q26), et $P_n\to F=\sum\gamma_nX^n/n!$ coefficient par coefficient ; contrôler la convergence uniforme sur un segment $[-R,R]$ en majorant $1-c_{n,k}$.

#### Solution

D'après Q29, $\gamma_n\le AB^n$ pour tout $n$, avec $A=\gamma_0$ et $B=M$. Alors

$$\sum_{n\ge0}\frac{|\gamma_nx^n|}{n!}\le A\sum_{n\ge0}\frac{(B|x|)^n}{n!}=Ae^{B|x|}$$

pour tout $x\in\mathbb R$ : la série entière $F(X)=\sum_{n\ge0}\gamma_n\dfrac{X^n}{n!}$ a un rayon de convergence infini.

Posons $P_n(X)=\Gamma\bigl((1+X/n)^n\bigr)=Q_n(X/n)$ ; d'après Q26, $Q_n$ a toutes ses racines réelles et négatives, donc $P_n$ aussi. De plus

$$P_n(X)=\sum_{k=0}^{n}\frac{\gamma_k}{k!}\,c_{n,k}\,X^k,$$

où $c_{n,k}=\prod_{j=1}^{k-1}\Bigl(1-\dfrac{j}{n}\Bigr)$ vérifie $0<c_{n,k}\le1$ pour $k\le n$ (calcul de Q27). Tout intervalle fermé borné étant inclus dans un segment $[-R,R]$, il suffit d'établir la convergence uniforme sur $[-R,R]$, où $R>0$ est fixé. Pour $|x|\le R$,

$$|P_n(x)-F(x)|\le\sum_{k=0}^{n}\frac{\gamma_k}{k!}(1-c_{n,k})R^k+\sum_{k>n}\frac{\gamma_k}{k!}R^k.$$

Le second terme, indépendant de $x$, tend vers $0$ (reste d'une série convergente). Pour le premier, on utilise l'inégalité $\prod_j(1-u_j)\ge1-\sum_ju_j$, valable pour des $u_j\in[0,1]$ (récurrence immédiate sur le nombre de facteurs) : elle donne $1-c_{n,k}\le\sum_{j=1}^{k-1}\frac{j}{n}$, c'est-à-dire $1-c_{n,k}\le\frac{k(k-1)}{2n}$. Le premier terme est donc majoré par $\frac{1}{2n}\sum_{k\ge0}\gamma_k\frac{k^2R^k}{k!}$, où la série converge puisque $\gamma_k\le AB^k$ ; il tend vers $0$. Ainsi $P_n\to F$ uniformément sur $[-R,R]$ : $F$ est limite uniforme, sur tout intervalle fermé borné, de polynômes à racines toutes réelles et négatives.

> [!PIEGE]
> La convergence de chaque coefficient $c_{n,k}\to1$ ne suffit pas : le nombre de termes de $P_n$ croît avec $n$. Il faut une majoration de l'écart valable pour tous les $x$ du segment à la fois, d'où le contrôle explicite de $1-c_{n,k}$ et du reste de la série.

### Q31
> [!INDICATION]
> Plan : appliquer le théorème 1 à $P$ et à $F_m$, puis passer à la limite comme en Q27. Il faut pour cela que les coefficients de $F_m$ convergent vers ceux de $F$ : c'est le point délicat.

> [!INDICATION]
> Les racines de $F_m$ sont négatives et $F_m(0)\to\gamma_0>0$ : quel est le signe des coefficients de $F_m$ ? En déduire une majoration de ces coefficients, uniforme en $m$, à partir de la valeur $F_m(2)$.

> [!INDICATION]
> Obtenir la limite du coefficient d'indice $k$ par récurrence sur $k$, en divisant $F_m(x)-\sum_{j<k}b_j^{(m)}x^j$ par $x^k$ et en choisissant $x$ petit.

#### Solution

Supposons que $F(x)=\sum_{k\ge0}\dfrac{\gamma_k}{k!}x^{k}$ a un rayon de convergence infini et qu'il existe des polynômes $F_m$, à racines toutes réelles et négatives, qui convergent vers $F$ uniformément sur tout segment de $\mathbb R$. Écrivons $F_m(X)=\sum_{k\ge0}b_k^{(m)}X^{k}$ (somme finie) et fixons $P=\sum_{k=0}^{n}a_kX^k$ à racines toutes réelles, avec $a_n\neq0$. Le point délicat est l'étape 2 : la convergence uniforme sur les segments ne donne pas, à elle seule, la convergence des coefficients.

**Étape 1 : les coefficients de $F_m$ sont positifs.** Comme $F_m(0)\to F(0)=\gamma_0>0$, on a $F_m(0)>0$ pour $m$ assez grand, ce que l'on suppose désormais. Les racines de $F_m$ sont alors strictement négatives : en les notant $-\rho_1,\dots,-\rho_d$ avec $\rho_i>0$,

$$F_m(X)=F_m(0)\prod_{i=1}^{d}\Bigl(1+\frac{X}{\rho_i}\Bigr).$$

En développant ce produit, $b_k^{(m)}\ge0$ pour tout $k$.

**Étape 2 : $b_k^{(m)}\to\gamma_k/k!$ pour tout $k$.** La suite $(F_m(2))_m$ converge, donc elle est majorée par une constante $C$. Les coefficients étant positifs, $b_j^{(m)}2^{j}\le F_m(2)$, donc $b_j^{(m)}\le C\,2^{-j}$ pour tous $j$ et $m$.

Raisonnons par récurrence forte sur $k$ : supposons $b_j^{(m)}\to\gamma_j/j!$ pour tout $j<k$ (rien à supposer si $k=0$). Pour $x\in\,]0,1]$, posons

$$\begin{aligned}D_m(x)&=\frac{1}{x^{k}}\Bigl(F_m(x)-\sum_{j<k}b_j^{(m)}x^{j}\Bigr),\\D(x)&=\frac{1}{x^{k}}\Bigl(F(x)-\sum_{j<k}\frac{\gamma_j}{j!}x^{j}\Bigr).\end{aligned}$$

On a $D_m(x)-b_k^{(m)}=\sum_{j>k}b_j^{(m)}x^{j-k}$. Comme $x^{j-k}\le x$ pour $j>k$, et comme $\sum_{j>k}2^{-j}\le1$,

$$0\le D_m(x)-b_k^{(m)}\le Cx.$$

De même, $D(x)-\dfrac{\gamma_k}{k!}=\sum_{j>k}\dfrac{\gamma_j}{j!}x^{j-k}$, d'où

$$0\le D(x)-\frac{\gamma_k}{k!}\le F(1)\,x.$$

Enfin, à $x$ fixé, $D_m(x)\to D(x)$ quand $m\to+\infty$, par convergence de $F_m(x)$ vers $F(x)$ et par hypothèse de récurrence. Soit $\varepsilon>0$. Fixons $x\in\,]0,1]$ tel que $(C+F(1))\,x\le\varepsilon$, puis $m_0$ tel que $|D_m(x)-D(x)|\le\varepsilon$ pour $m\ge m_0$. Pour $m\ge m_0$, l'inégalité triangulaire donne

$$\Bigl|b_k^{(m)}-\frac{\gamma_k}{k!}\Bigr|\le Cx+|D_m(x)-D(x)|+F(1)\,x\le2\varepsilon.$$

Donc $b_k^{(m)}\to\gamma_k/k!$, ce qui achève la récurrence.

**Étape 3 : conclusion.** Le théorème 1, appliqué à $P$ et à $F_m$ (dont les racines sont toutes négatives, donc de même signe), montre que

$$P\circ F_m(X)=\sum_{k=0}^{n}a_k\,b_k^{(m)}\,k!\,X^{k}$$

est à racines toutes réelles (les termes d'indice $k>\deg F_m$ sont nuls). D'après l'étape 2, son coefficient de $X^k$ tend vers $a_k\gamma_k$. En particulier, pour $m$ assez grand, ce polynôme est de degré $n$, de coefficient dominant $a_nb_n^{(m)}n!\neq0$. La minoration établie en Q27 donne, pour tout $z\in\mathbb C$,

$$|P\circ F_m(z)|\ge|a_n|\,b_n^{(m)}\,n!\,|\mathrm{Im}\,z|^{n},$$

puis, en faisant tendre $m$ vers $+\infty$,

$$|\Gamma(P)(z)|\ge|a_n|\,\gamma_n\,|\mathrm{Im}\,z|^{n}.$$

Ainsi $\Gamma(P)$ ne s'annule en aucun $z$ non réel : il est à racines toutes réelles. Ceci valant pour tout $P$ à racines toutes réelles, $(\gamma_n)$ est multiplicative.

> [!METHODE]
> Le schéma « théorème de Schur, puis passage à la limite dans la minoration de Q27 » est le cœur du théorème de Polya-Schur : il sert en Q27 avec les $Q_m$ et en Q31 avec la série entière. Le jour de l'épreuve, l'énoncé annonce que toute réponse partielle sera considérée : donner ce plan en signalant que la convergence des coefficients reste à justifier est déjà une réponse recevable.

> [!PIEGE]
> La convergence uniforme sur tout segment n'entraîne pas, en général, la convergence des coefficients : elle contrôle les valeurs des polynômes, pas leurs dérivées en $0$. Ici, c'est la positivité des coefficients de $F_m$, conséquence des racines négatives, qui permet de conclure.

#### Compléments de cours — Théorème de Polya-Schur

**Énoncé.** Une suite strictement positive $(\gamma_n)$ est multiplicative (elle envoie tout polynôme à racines toutes réelles sur un tel polynôme) si et seulement si pour tout $n$, $Q_n(X)=\sum_{k=0}^n\gamma_k\binom{n}{k}X^k$ a toutes ses racines réelles et négatives (Q26–Q27).

**Conséquences (Q28–Q30).** Toute suite multiplicative strictement positive est log-concave (Q28, par Q6 appliquée à $\Gamma((1+X)^{k+1})$), donc à croissance au plus géométrique (Q29 : rayon de $\sum\gamma_nx^n$ strictement positif), donc $\sum\gamma_nx^n/n!$ a un rayon de convergence infini (Q30) et s'obtient comme limite uniforme sur tout segment des $P_n(X)=\Gamma((1+X/n)^n)=Q_n(X/n)$, polynômes à racines toutes réelles et négatives.

**Caractérisation par la série entière (Q31).** Réciproquement, si $\sum\gamma_nx^n/n!$ a un rayon de convergence infini et est limite uniforme sur tout segment de polynômes $F_m$ à racines toutes réelles et négatives, les coefficients de $F_m$ sont positifs et convergent vers ceux de la série ; le théorème de composition de Schur (théorème 1) appliqué à $P$ et $F_m$, puis le passage à la limite dans la minoration de Q27, montrent que $(\gamma_n)$ est multiplicative. Pour la culture : les fonctions ainsi obtenues forment ce qu'on appelle la classe de Laguerre-Pólya (hors programme).

## Bilan

**Méthodes à retenir** :

- Stabilité des polynômes à racines toutes réelles : Rolle avec multiplicités (Q4), réciproque (Q5), opérateur $D-\beta$ via $e^{\beta x}D(e^{-\beta x}\cdot)$ et extremum sur un segment au-delà de la dernière racine (Q7), d'où $Q(D)P$ (Q8) ; ultra log-concavité des coefficients par le discriminant du trinôme obtenu en Q6.
- Suites log-concaves : rapport $a_j^2/(a_{j-1}a_{j+1})$ (Q1), passage par la suite binomiale (Q2), rapports successifs décroissants et unimodalité (Q3).
- Réduction à des formes quadratiques : Vandermonde (Q17), $q=\sum s_{i+j-2}x_ix_j$ (Q18), critère de Hermite-Sylvester $q\ge0\iff$ racines toutes réelles (Q19–Q21).
- Suites multiplicatives : $\Gamma(P)=XP'$ (Q22), décalages $\Gamma(X^kP)=X^k\Gamma_k(P)$ (Q23), suite nulle après son premier zéro (Q24), signe constant ou alterné (Q25) ; théorème de Polya-Schur (Q26–Q27) avec le théorème de Schur admis, log-concavité (Q28), rayon positif (Q29), série entière $\sum\gamma_nx^n/n!$ limite de polynômes à racines négatives (Q30–Q31).
- Passage à la limite sans théorème de cours : la minoration $|S(z)|\ge|c|\,|\mathrm{Im}\,z|^{d}$ pour un polynôme à racines toutes réelles (Q27, Q31), et la positivité des coefficients d'un polynôme à racines négatives pour faire converger les coefficients (Q31).

**Pré-requis à revoir** : théorème de Rolle et multiplicités, théorème des bornes atteintes, discriminant, théorème spectral, valeurs propres complexes d'une matrice réelle, Gram-Schmidt, fonctions génératrices, matrices de Vandermonde, formes linéaires indépendantes et rang, relations entre coefficients et racines, séries entières, convergence uniforme sur un segment.

**Questions classiques transposables** : Q3 (unimodalité par les rapports), Q6 (ultra log-concavité par discriminant), Q7–Q8 (opérateur $D-\beta$), Q11 (valeurs propres réelles de $AB$), Q14 (racines simples d'un polynôme orthogonal, argument du signe), Q16 (loi d'une somme de Bernoulli), Q17 (Vandermonde), Q21 (critère de positivité d'une forme quadratique), Q24 (somme des carrés des racines), Q27/Q31 (Schur puis passage à la limite).
