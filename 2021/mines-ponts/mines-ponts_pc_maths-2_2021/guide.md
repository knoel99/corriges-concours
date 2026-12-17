# Mines-Ponts PC — Maths 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière PC, session 2021 (durée 3 heures, calculatrice et tout dispositif électronique interdits ; le sujet comporte 6 pages de texte). Le problème, « Polynômes à racines toutes réelles », comporte **31 questions** réparties en six sections :

- **Log-concavité des suites** (Q1–Q3) : log-concavité, log-concavité ultra, unimodalité ;
- **Polynômes réels à racines toutes réelles** (Q4–Q8) : stabilité par dérivation, polynôme réciproque, opérateur différentiel $Q(D)$ ;
- **Quelques exemples** (Q9–Q16) : matrices symétriques et racine carrée (Q9–Q11), polynômes de Laguerre (Q12–Q14), sommes de Bernoulli (Q15–Q16) ;
- **Théorème de Hermite-Sylvester** (Q17–Q21) : formes de Vandermonde et forme quadratique $q$ ;
- **Suite multiplicative de Polya-Schur** (Q22–Q25) : lemmes sur les suites multiplicatives ;
- **Théorème de Polya-Schur** (Q26–Q31) : caractérisation des suites strictement positives multiplicatives, avec le théorème de composition de Schur admis (théorème 1).

**Difficulté et gestion du temps** : 3 h pour 31 questions, soit environ 6 minutes par question en moyenne. Les questions courtes et sûres (Q1–Q3, Q9–Q10, Q12, Q15, Q22, Q26, Q28–Q29) doivent être enchaînées sans hésitation. Les questions charnières qui font la différence sont Q6 (ultra log-concavité), Q7–Q8 (opérateur différentiel), Q14 (racines de $L_n$), Q17–Q21 (Hermite-Sylvester), Q24 (zéros terminaux) et Q27/Q31 (théorème de Polya-Schur, où le théorème 1 admis est le ressort). La Q31 accepte explicitement toute tentative partielle.

**Notions mobilisées** : théorème de Rolle et multiplicités, discriminant, théorème spectral, Gram-Schmidt, fonctions génératrices, Vandermonde, formes quadratiques, sommes de Newton, séries entières, continuité des racines.

**Limite de la source** : extraction OCR imparfaite (indices/exposants dégradés en Q17 et Q29–Q30 notamment) ; aucune figure. Les lectures retenues sont signalées dans la revue.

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

: la suite binomiale est log-concave (même strictement).

> [!METHODE]
> Pour montrer qu'une suite de signe constant est log-concave, comparer $a_j^2$ et $a_{j-1}a_{j+1}$ via leur **rapport**, qui se simplifie souvent beaucoup.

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

: la suite $(a_k)$ est unimodulaire.

#### Compléments de cours — Log-concavité et unimodalité

**Log-concavité.** Une suite $(a_k)_{0\le k\le n}$ est log-concave si $a_j^2\ge a_{j-1}a_{j+1}$ pour $1\le j\le n-1$ ; elle est **ultra** log-concave si $(a_k/\binom{n}{k})$ est log-concave. Pour une suite strictement positive, log-concavité équivaut à la décroissance des rapports $r_j=a_j/a_{j-1}$ (Q3) : c'est le critère pratique. La suite binomiale est le modèle de suite log-concave (Q1), et elle sert de « jauge » pour la log-concavité ultra (Q2).

**Unimodalité.** Une suite positive log-concave est unimodale : le « pic » est l'indice où le rapport $r_j$ passe sous 1. Réciproquement, une suite unimodale n'est pas forcément log-concave : la log-concavité est plus forte (elle interdit les « creux » : $a_j^2\ge a_{j-1}a_{j+1}$ empêche la suite de remonter après avoir décru).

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
> Pour compter les racines de $P'$ : multiplicité diminuée d'un unité aux racines multiples + Rolle entre racines distinctes consécutives. C'est le comptage standard qui « remplit » exactement le degré.

### Q5
> [!INDICATION]
> $Q(X)=X^nP(1/X)=\sum a_jX^{n-j}$ est un polynôme ; écrire $P(X)=X^mR(X)$ avec $R(0)\neq0$ pour préciser le degré de $Q$.

> [!INDICATION]
> Quelles sont les racines de $Q$ en fonction de celles de $P$ ?

#### Solution

Soit $m$ la multiplicité de $0$ comme racine de $P$ ($m=0$ si $a_0\neq0$) et $P(X)=X^mR(X)$ avec $R(0)\neq0$, $\deg R=n-m$. Alors

$$Q(X)=X^{n-m}R(1/X),$$

donc $\deg Q=n-m$ (en particulier $\deg Q=n$ si $P(0)\neq0$). Les racines de $Q$ sont $0$, de multiplicité $n-m$, et les $\dfrac{1}{\beta}$ pour $\beta$ racine non nulle de $P$, avec les mêmes multiplicités : elles sont toutes réelles. Ainsi $Q$ est à racines toutes réelles.

> [!PIEGE]
> Le degré de $Q$ n'est $n$ que si $P(0)\neq0$ : la racine $0$ de $P$ « raccourcit » le polynôme réciproque. C'est pourquoi l'énoncé demande de préciser le degré.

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

Un polynôme réel de degré $\le2$ est à racines toutes réelles si et seulement si son discriminant est positif. Avec $A=\frac{a_{k-1}(k-1)!(n-k+1)!}{2}$, $B=a_k k!(n-k)!$, $C=\frac{a_{k+1}(k+1)!(n-k-1)!}{2}$, on a $B^2-4AC\ge0$, soit

$$a_k^{2}(k!)^{2}\bigl((n-k)!\bigr)^{2}\ge a_{k-1}a_{k+1}(k-1)!(k+1)!(n-k+1)!(n-k-1)!,$$

ce qui, après division par $(k!)^2((n-k)!)^2$, devient

$$a_k^{2}\ge a_{k-1}a_{k+1}\,\frac{(k+1)(n-k+1)}{k(n-k)}.$$

D'après Q1, $\dfrac{(k+1)(n-k+1)}{k(n-k)}=\dfrac{\binom{n}{k}^{2}}{\binom{n}{k-1}\binom{n}{k+1}}$, donc

$$\boxed{\left(\frac{a_k}{\binom{n}{k}}\right)^{2}\ge \frac{a_{k-1}}{\binom{n}{k-1}}\cdot\frac{a_{k+1}}{\binom{n}{k+1}}\quad(1\le k\le n-1)}$$

: la suite $(a_k)$ est ultra log-concave.

> [!METHODE]
> C'est le schéma général « polynôme à racines toutes réelles de degré 2 ⇒ discriminant ≥ 0 ⇒ inégalité ultra log-concave », qu'on réutilise en Q24 et Q28.

### Q7
> [!INDICATION]
> Montrer que $e^{\alpha x}D(e^{-\alpha x}P)=P'-\alpha P$. Poser $f=e^{-\alpha x}P$ : $f$ a les mêmes racines que $P$, et les racines de $P'-\alpha P$ sont celles de $f'$.

> [!INDICATION]
> Rolle donne $\deg P-1$ racines de $f'$ ; si $\alpha\neq0$, il en manque une : la chercher au-delà de la plus grande racine (ou avant la plus petite) grâce à $f\to0$ à l'infini dans la direction où $e^{-\alpha x}$ décroît.

#### Solution

On a $D\bigl(e^{-\alpha x}P(x)\bigr)=e^{-\alpha x}\bigl(P'(x)-\alpha P(x)\bigr)$, donc

$$e^{\alpha x}D\bigl(e^{-\alpha x}P(x)\bigr)=P'(x)-\alpha P(x)=:R(x),$$

polynôme de degré $n$ si $\alpha\neq0$, $n-1$ si $\alpha=0$. Posons $f(x)=e^{-\alpha x}P(x)$ ; alors $f'(x)=e^{-\alpha x}R(x)$, et $f$ a les mêmes racines que $P$ avec les mêmes multiplicités. Notons $\alpha_1\le\dots\le\alpha_n$ les racines de $P$ avec multiplicité. Comme en Q4, Rolle fournit au moins $n-1$ racines réelles de $f'$. Si $\alpha=0$, $\deg R=n-1$ et c'est terminé. Si $\alpha\neq0$, $\deg R=n$ : si $\alpha>0$, on a $f(x)\to0$ quand $x\to+\infty$ et $f(\alpha_n)=0$ ; le lemme de Rolle « à l'infini » (si $g$ continue sur $[a,+\infty[$, dérivable sur $]a,+\infty[$, avec $g(a)=\lim_{+\infty}g=0$, alors $g'$ s'annule en un point de $]a,+\infty[$, obtenu comme point où le maximum de $g$ sur un segment $[a,M]$ est atteint à l'intérieur) fournit $c>\alpha_n$ tel que $f'(c)=0$. Si $\alpha<0$, le même argument en $-\infty$ fournit $c<\alpha_1$. Dans les deux cas, $R$ admet $n$ racines réelles, donc toutes ses racines sont réelles.

> [!PIEGE]
> Ne pas oublier le cas $\alpha=0$ (alors $R=P'$, degré $n-1$, Rolle suffit) et ne pas chercher la racine manquante du mauvais côté : elle est du côté où $e^{-\alpha x}$ tend vers 0.

### Q8
> [!INDICATION]
> Factoriser $Q$ sur $\mathbb R$ en facteurs de degré 1 (ses racines sont réelles) : $Q(D)$ est un produit d'opérateurs $D-\beta_j$.

> [!INDICATION]
> Conclure par récurrence en utilisant Q7 à chaque facteur.

#### Solution

Écrivons $Q(X)=c\prod_{j=1}^{m}(X-\beta_j)$ avec $\beta_j\in\mathbb R$. Alors

$$Q(D)P=c\prod_{j=1}^{m}(D-\beta_j)\,P.$$

D'après Q7, si $R$ est à racines toutes réelles, $(D-\beta)R=R'-\beta R=e^{\beta x}D(e^{-\beta x}R)$ l'est aussi, quel que soit $\beta\in\mathbb R$. Par récurrence sur $m$, $Q(D)P$ est à racines toutes réelles.

> [!METHODE]
> Toute stabilité « locale » ($D-\beta$ préserve les racines réelles) se globalise par factorisation : c'est le principe derrière Q(D).

#### Compléments de cours — Stabilité par dérivation et opérateurs différentiels

**Rolle et multiplicités.** Si $P$ est scindé sur $\mathbb R$ et $\deg P=n$, alors $P'$ est scindé sur $\mathbb R$ (Q4) : entre deux racines distinctes consécutives, Rolle donne une racine de $P'$ ; une racine de multiplicité $m$ de $P$ en est une de multiplicité $m-1$ pour $P'$. Le compte $\sum(m_i-1)+(r-1)=n-1$ atteint exactement $\deg P'$.

**Polynôme réciproque.** $X^nP(1/X)$ échange les racines non nulles $\beta$ avec $1/\beta$ et conserve la multiplicité de 0 « en creux » (Q5) : il préserve donc le caractère scindé sur $\mathbb R$.

**Opérateur $D-\beta$.** L'astuce $e^{\beta x}D(e^{-\beta x}R)=R'-\beta R$ ramène l'opérateur à la dérivation d'une fonction auxiliaire $f=e^{-\beta x}R$, qui a les mêmes racines que $R$ et tend vers 0 du côté où $e^{-\beta x}$ décroît ; le lemme de Rolle à l'infini fournit alors la racine supplémentaire (Q7). Conséquence : $Q(D)P$ est à racines toutes réelles dès que $P$ et $Q$ le sont (Q8).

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
> Diagonaliser $A$ dans une base orthonormée (Q9) et prendre les racines carrées des valeurs propres, qui sont strictement positives.

#### Solution

Avec les notations de Q9, posons

$$C=P\,\mathrm{diag}\bigl(\sqrt{\lambda_1},\dots,\sqrt{\lambda_n}\bigr)\,P^{-1}.$$

$C$ est symétrique réelle et $C^2=P\,\mathrm{diag}(\lambda_1,\dots,\lambda_n)\,P^{-1}=A$.

### Q11
> [!INDICATION]
> Écrire $A=C^2$ (Q10) avec $C$ symétrique inversible, et chercher une matrice symétrique semblable à $AB$.

> [!INDICATION]
> Conjuguer $AB$ par $C^{-1}$ : que vaut $C^{-1}(AB)C$ ?

#### Solution

D'après Q10, $A=C^2$ avec $C$ symétrique réelle inversible (valeurs propres $\sqrt{\lambda_i}>0$). Alors

$$C^{-1}(AB)C=C^{-1}C^{2}BC=CBC,$$

donc $AB$ est semblable à la matrice symétrique réelle $CBC$. Les valeurs propres de $AB$ sont celles de $CBC$, toutes réelles.

> [!METHODE]
> Pour montrer que $AB$ a des valeurs propres réelles avec $A$ symétrique définie positive et $B$ symétrique : écrire $A=C^2$ et utiliser la similitude $AB\sim CBC$.

### Q12
> [!INDICATION]
> Bilinéarité et symétrie sont évidentes ; pour la convergence, comparer $P(x)Q(x)e^{-x}$ à $e^{-x/2}$ en $+\infty$.

> [!INDICATION]
> Pour la définie positivité : $\phi(P,P)$ est l'intégrale d'une fonction continue positive ; quand est-elle nulle ?

#### Solution

$\phi$ est clairement bilinéaire et symétrique. Pour $P,Q\in\mathbb R[X]$, $x\mapsto P(x)Q(x)e^{-x}$ est continue sur $[0,+\infty[$ et dominée au voisinage de $+\infty$ par $Me^{-x/2}$, donc intégrable : $\phi(P,Q)$ est bien défini. Si $P\neq0$, la fonction $x\mapsto P(x)^2e^{-x}$ est continue, positive sur $[0,+\infty[$ sauf en un nombre fini de points, donc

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

Pour $k<n$, $X^k\in\mathrm{Vect}(L_0,\dots,L_k)$, donc $\phi(L_n,X^k)=0$ : $L_n$ est orthogonale à tout polynôme de degré $<n$. Notons $\alpha_1<\dots<\alpha_p$ les racines réelles de $L_n$ en lesquelles $L_n$ change de signe (multiplicité impaire). Si $p<n$, posons $R(X)=\prod_{i=1}^{p}(X-\alpha_i)$, de degré $p<n$ : on a $\phi(L_n,R)=0$. Mais $L_nR$ garde un signe constant sur $\mathbb R$ et n'est pas identiquement nul, donc $x\mapsto L_n(x)R(x)e^{-x}$ est de signe constant sur $[0,+\infty[$ et strictement non nulle sur un intervalle, d'où $\int_0^{+\infty}L_nRe^{-x}\,dx\neq0$ : contradiction. Donc $p=n$ : $L_n$ a $n$ racines réelles distinctes, toutes ses racines sont réelles (et simples).

> [!PIEGE]
> L'argument du signe constant exige de ne prendre que les racines de **changement de signe** (multiplicité impaire) : c'est pourquoi on aboutit à $n$ racines distinctes, toutes simples.

### Q15
> [!INDICATION]
> Reconnaître dans $P(X)=\sum p_kX^k=\mathbb E[X^B]$ la fonction génératrice de $B$.

> [!INDICATION]
> Par indépendance, la fonction génératrice d'une somme est le produit des fonctions génératrices ; conclure sur la forme de $P$.

#### Solution

Par indépendance des $B_i$,

$$P(X)=\mathbb E\bigl[X^{B}\bigr]=\mathbb E\Bigl[X^{\sum B_i}\Bigr]=\prod_{i=1}^{n}\mathbb E\bigl[X^{B_i}\bigr]=\prod_{i=1}^{n}\bigl((1-b_i)+b_iX\bigr).$$

Chaque facteur est un polynôme réel de degré $\le1$ : $P$ est un produit de polynômes de degré 1, donc toutes ses racines sont réelles.

### Q16
> [!INDICATION]
> Montrer d'abord que toutes les racines de $P$ sont $\le0$ : que vaut $P(x)$ pour $x>0$ ?

> [!INDICATION]
> Mettre chaque facteur $(X-\alpha_j)$ sous la forme $b_j(X-\alpha_j)$ avec $b_j\in(0,1]$, et utiliser $P(1)=1$ pour normaliser le produit des $b_j$.

> [!INDICATION]
> Conclure en reconnaissant des fonctions génératrices de Bernoulli.

#### Solution

Pour $x>0$, $P(x)=\sum p_kx^k>0$ (coefficients $\ge0$, non tous nuls puisque $P(1)=1$) : $P$ n'a pas de racine $>0$. Ses racines étant toutes réelles, elles sont toutes $\le0$. Écrivons

$$P(X)=p_n\prod_{j=1}^{n}(X-\alpha_j),\qquad \alpha_j\le0.$$

Pour chaque $j$, posons $b_j=\dfrac{1}{1-\alpha_j}\in(0,1]$ (avec $b_j=1\iff\alpha_j=0$). On a $(1-b_j)+b_jX=b_j(X-\alpha_j)$, et comme $P(1)=p_n\prod(1-\alpha_j)=1$,

$$\prod_{j=1}^{n}b_j=p_n,$$

donc

$$P(X)=\prod_{j=1}^{n}\bigl((1-b_j)+b_jX\bigr).$$

Chaque facteur est la fonction génératrice d'une variable de Bernoulli de paramètre $b_j\in(0,1]$. Si les $B_j\sim\mathcal B(b_j)$ sont indépendantes, la fonction génératrice de $\sum B_j$ est exactement $P$ ; ainsi

$$\boxed{p_k=\mathbb P\Bigl(\sum_{j=1}^{n}B_j=k\Bigr)\quad\text{pour tout }k.}$$

#### Compléments de cours — Matrices symétriques, Laguerre, Bernoulli

**Racine carrée symétrique (Q9–Q11).** Toute matrice symétrique réelle $A$ s'écrit $P\,\mathrm{diag}(\lambda_i)\,P^{-1}$ avec $P$ orthogonale et $\lambda_i\in\mathbb R$ ; si les $\lambda_i>0$, $C=P\,\mathrm{diag}(\sqrt{\lambda_i})\,P^{-1}$ est symétrique et vérifie $C^2=A$, et $C$ est inversible. Conséquence : si $B$ est symétrique, $AB$ est semblable à $CBC$ (symétrique), donc à valeurs propres réelles.

**Polynômes de Laguerre (Q12–Q14).** $\phi(P,Q)=\int_0^{+\infty}PQe^{-x}\,dx$ est un produit scalaire sur $\mathbb R[X]$ (croissance comparée pour la convergence ; positive définie car $\int P^2e^{-x}=0$ force $P\equiv0$). Gram-Schmidt sur $(X^i)$ fournit les polynômes de Laguerre orthonormés $L_i$, de degré $i$, orthogonaux à $\mathbb R_{i-1}[X]$. Pour les racines : si $L_n$ changeait de signe en moins de $n$ points, le produit de $L_n$ par le polynôme de ces racines serait de signe constant, d'intégrale nulle et non nulle à la fois — d'où $n$ racines réelles simples.

**Bernoulli et fonctions génératrices (Q15–Q16).** La fonction génératrice d'une $\mathcal B(b)$ est $(1-b)+bX$ ; par indépendance, celle d'une somme est le produit. Réciproquement (Q16), un polynôme à coefficients $\ge0$, scindé sur $\mathbb R$ et normalisé par $P(1)=1$ n'a que des racines $\le0$, et chaque racine $\alpha$ fournit un facteur $b(X-\alpha)$ avec $b=1/(1-\alpha)\in(0,1]$ : c'est exactement une fonction génératrice de Bernoulli. Moralité : ce sont les seules lois « Bernoulli-sommables ».

## Théorème de Hermite-Sylvester

Cette section relie racines d'un polynôme et signe d'une forme quadratique : les sommes de Newton $s_k$ définissent $q(x)=\sum s_{i+j-2}x_ix_j$, et l'on montre que $P$ est à racines toutes réelles si et seulement si $q\ge0$ sur $\mathbb R^n$. **Rappel de cours** : matrice de Vandermonde $(\lambda^{i-1})$ inversible dès que les $\lambda$ sont distincts ; pour une forme linéaire complexe $L$, $\mathrm{Re}\,L$ et $\mathrm{Im}\,L$ sont des formes réelles, et $b\,\mathrm{Re}\,\psi+c\,\mathrm{Im}\,\psi=\frac{b-ic}{2}\psi+\frac{b+ic}{2}\bar\psi$ ; une famille de $p\le n$ formes linéaires indépendantes sur $\mathbb R^n$ réalise toutes les valeurs possibles dans $\mathbb R^p$ (surjectivité).

(Les formes se lisent $\phi_k(x)=\sum_{i=1}^{n}x_i\alpha_k^{\,i-1}$, $\psi_k(x)=\sum_{i=1}^{n}x_i\beta_k^{\,i-1}$, $\bar\psi_k(x)=\sum_{i=1}^{n}x_i\bar\beta_k^{\,i-1}$ : l'exposant $i-1$ porte sur la racine d'indice fixé $k$.)

### Q17
> [!INDICATION]
> Voir chaque forme comme une « ligne » $\lambda^{i-1}$ de la matrice des coordonnées : reconnaître une matrice de Vandermonde.

> [!INDICATION]
> Restreindre aux $r+2s$ premières colonnes $i=1,\dots,r+2s$ ; le déterminant de Vandermonde est non nul car les racines sont distinctes.

#### Solution

Les $r+2s$ nombres $\alpha_1,\dots,\alpha_r,\beta_1,\dots,\beta_s,\bar\beta_1,\dots,\bar\beta_s$ sont deux à deux distincts. Une combinaison linéaire nulle des formes s'écrit, pour tout $x\in\mathbb C^n$,

$$\sum_{\ell=1}^{r}c_\ell\sum_{i=1}^{n}x_i\alpha_\ell^{\,i-1}+\sum_{j=1}^{s}\Bigl(u_j\sum_{i=1}^{n}x_i\beta_j^{\,i-1}+v_j\sum_{i=1}^{n}x_i\bar\beta_j^{\,i-1}\Bigr)=0.$$

En ne retenant que les $r+2s$ premières coordonnées, la matrice du système est la matrice de Vandermonde $(\lambda^{i-1})$ ($\lambda$ racine distincte, $1\le i\le r+2s$), de déterminant $\prod_{\lambda<\lambda'}(\lambda'-\lambda)\neq0$. Tous les coefficients sont nuls : la famille est libre.

### Q18
> [!INDICATION]
> Développer $s_{i+j-2}$ dans la double somme et regrouper les termes en $\alpha_\ell$, $\beta_j$, $\bar\beta_j$.

#### Solution

En développant et en utilisant $\sum_{i,i'}x_ix_{i'}\lambda^{i+i'-2}=\bigl(\sum_i x_i\lambda^{i-1}\bigr)^2$ :

$$\boxed{q(x)=\sum_{i,i'=1}^{n}s_{i+i'-2}x_ix_{i'}=\sum_{\ell=1}^{r}m_\ell\phi_\ell(x)^{2}+\sum_{j=1}^{s}n_j\bigl(\psi_j(x)^{2}+\bar\psi_j(x)^{2}\bigr).}$$

### Q19
> [!INDICATION]
> Si $P$ est à racines toutes réelles, il n'y a pas de racines complexes non réelles : que devient la formule de Q18 pour $x\in\mathbb R^n$ ?

#### Solution

Si $P$ est à racines toutes réelles, alors $s=0$ et, pour $x\in\mathbb R^n$,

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

Comme $b\,\mathrm{Re}\,\psi+c\,\mathrm{Im}\,\psi=\dfrac{b-ic}{2}\psi+\dfrac{b+ic}{2}\bar\psi$, la forme complexe $L=\sum a_\ell\phi_\ell+\sum(u_j\psi_j+v_j\bar\psi_j)$ s'annule sur $\mathbb R^n$, donc sur $\mathbb C^n$ (écrire $z=x+iy$). Par Q17, tous les coefficients sont nuls, d'où $a_\ell=0$ et $b_j=c_j=0$. Les formes $\phi_1,\dots,\phi_r,\mathrm{Re}\,\psi_1,\mathrm{Im}\,\psi_1,\dots,\mathrm{Re}\,\psi_s,\mathrm{Im}\,\psi_s$ sont $\mathbb R$-linéairement indépendantes.

### Q21
> [!INDICATION]
> Le sens direct est Q19. Pour la réciproque : si $s\ge1$, remarquer que $r+2s\le n$ et que les formes de Q20, indépendantes, réalisent toutes les valeurs possibles.

> [!INDICATION]
> Choisir $x$ annulant toutes les formes sauf $\mathrm{Im}\,\psi_1(x)=1$, et utiliser $\psi^2+\bar\psi^2=2(\mathrm{Re}\,\psi)^2-2(\mathrm{Im}\,\psi)^2$ pour évaluer $q(x)$.

#### Solution

($\Rightarrow$) Q19. ($\Leftarrow$) Supposons $q\ge0$ sur $\mathbb R^n$. Sinon $s\ge1$, et comme $\sum m_\ell+2\sum n_j=n$ avec $m_\ell,n_j\ge1$, on a $r+2s\le n$. Les $r+2s$ formes indépendantes de Q20 définissent une application surjective sur $\mathbb R^{r+2s}$ ; il existe donc $x\in\mathbb R^n$ avec $\phi_\ell(x)=0$ pour tout $\ell$, $\mathrm{Re}\,\psi_1(x)=0$, $\mathrm{Im}\,\psi_1(x)=1$, et $\mathrm{Re}\,\psi_j(x)=\mathrm{Im}\,\psi_j(x)=0$ pour $j\ge2$. Alors, d'après Q18 et l'identité donnée :

$$q(x)=2n_1\bigl((\mathrm{Re}\,\psi_1(x))^{2}-(\mathrm{Im}\,\psi_1(x))^{2}\bigr)=-2n_1<0,$$

contredit $q\ge0$. Donc $s=0$ :

$$\boxed{P\text{ à racines toutes réelles}\iff q\ge0\text{ sur }\mathbb R^n.}$$

> [!METHODE]
> C'est le schéma « forme quadratique diagonalisée sur des formes indépendantes » : pour nier $q\ge0$, on annule toutes les formes de signe positif sauf une de signe négatif.

#### Compléments de cours — Hermite-Sylvester

**Sommes de Newton et forme quadratique.** Pour $P$ de degré $n$ de racines $\lambda$ (avec multiplicités), $s_k=\sum m_\lambda\lambda^k$ et la forme quadratique $q(x)=\sum_{i,i'}s_{i+i'-2}x_ix_{i'}$ se factorise en $q(x)=\sum_\lambda m_\lambda\bigl(\sum_i x_i\lambda^{i-1}\bigr)^2$ (Q18) : c'est la somme des $s_k$ « évaluées » sur le polynôme $\sum x_iX^{i-1}$.

**Vandermonde (Q17).** Les formes $\Phi_\lambda(x)=\sum_i x_i\lambda^{i-1}$, indexées par des $\lambda$ distincts, sont libres : sur les premières coordonnées, la matrice est de Vandermonde, de déterminant $\prod(\lambda'-\lambda)\neq0$.

**Signe de $q$ (Q19–Q21).** Si $P$ est scindé sur $\mathbb R$, $q$ est somme de carrés réels. Réciproquement, si une racine complexe non réelle existe, les $r+2s\le n$ formes réelles $\phi_\ell,\mathrm{Re}\,\psi_j,\mathrm{Im}\,\psi_j$ sont indépendantes (Q20, via Q17 et la complexification), donc surjectives collectivement : on peut annuler toutes les formes sauf $\mathrm{Im}\,\psi_1$, et $q$ prend alors la valeur $-2n_1<0$. D'où le critère de Hermite-Sylvester.

## Suite multiplicative de Polya-Schur

Ici, $\Gamma$ transforme les coefficients : $\Gamma(\sum a_kX^k)=\sum a_k\gamma_kX^k$, et $(\gamma_n)$ est **multiplicative** si $\Gamma$ préserve les polynômes à racines toutes réelles. Cette section prépare le théorème final par des lemmes : $XP'$ (Q22), suites décalées (Q23), structure des zéros (Q24) et du signe (Q25). **Rappel de cours** : discriminant d'un trinôme ; ultra log-concavité des coefficients d'un polynôme scindé (Q6) ; relations coefficients-racines (sommes de Newton : coefficient de $X^{m-1}$ = $-$ somme des racines, etc.).

### Q22
> [!INDICATION]
> Calculer $\Gamma(P)$ quand $\gamma_n=n$ : faire apparaître une dérivée.

#### Solution

Si $\gamma_n=n$, alors

$$\Gamma(P)=\sum_{k=0}^{n}a_k\,k\,X^{k}=XP'(X).$$

Si $P$ est à racines toutes réelles, $P'$ l'est aussi (Q4), donc $XP'$ l'est encore : la suite $(n)$ est multiplicative.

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
> Pour $m\ge k+2$, raisonner par récurrence sur les racines de $\Gamma((1+X)^m)$ : ses coefficients de $X^{m-1}$ et $X^{m-2}$ sont nuls, que valent les sommes de Newton des racines ?

#### Solution

Supposons $\gamma_k=0$, $\gamma_{k-1}\neq0$.

**Étape 1.** Si $\gamma_{k+1}\neq0$, alors $R:=\Gamma((1+X)^{k+1})$ est de degré $k+1$ et à racines toutes réelles ; Q6 à l'indice $k$ (coefficient $a_k=\binom{k+1}{k}\gamma_k=0$) donne $\gamma_{k-1}\gamma_{k+1}\le0$. D'autre part, $\Gamma(X^{k+1}-X^{k-1})=X^{k-1}(\gamma_{k+1}X^2-\gamma_{k-1})$ est à racines toutes réelles, donc le trinôme $\gamma_{k+1}X^2-\gamma_{k-1}$ l'est, de discriminant $4\gamma_{k+1}\gamma_{k-1}\ge0$ : $\gamma_{k-1}\gamma_{k+1}\ge0$. D'où $\gamma_{k-1}\gamma_{k+1}=0$, et

$$\boxed{\gamma_{k+1}=0.}$$

**Étape 2.** Récurrence : supposons $\gamma_j=0$ pour $k\le j\le m-1$. Alors

$$\Gamma((1+X)^m)=\sum_{j=0}^{k-1}\binom{m}{j}\gamma_jX^j+\gamma_mX^m$$

est à racines toutes réelles. Si $\gamma_m\neq0$, il est de degré $m$ ; ses racines $r_1,\dots,r_m$ sont réelles et, les coefficients de $X^{m-1}$ et $X^{m-2}$ étant nuls ($\gamma_{m-1}=\gamma_{m-2}=0$), les sommes de Newton donnent $\sum r_i=0$ et $\sum_{i<i'}r_ir_{i'}=0$, d'où $\sum r_i^2=0$ : toutes les racines sont nulles, et $\Gamma((1+X)^m)=\gamma_mX^m$, contredisant le coefficient non nul $\binom{m}{k-1}\gamma_{k-1}$ de $X^{k-1}$. Donc $\gamma_m=0$. Par récurrence,

$$\boxed{\gamma_m=0\quad\text{pour tout }m\ge k.}$$

> [!METHODE]
> Deux ingrédients récurrents : le discriminant d'un trinôme image, et les sommes de Newton quand deux coefficients consécutifs du haut sont nuls ($\sum r_i=0$, $\sum_{i<i'}r_ir_{i'}=0$ $\Rightarrow$ toutes les racines nulles).

### Q25
> [!INDICATION]
> Reprendre $\Gamma(X^{k+1}-X^{k-1})=X^{k-1}(\gamma_{k+1}X^2-\gamma_{k-1})$ : le discriminant est strictement positif puisque la suite ne s'annule pas.

#### Solution

Pour tout $k\ge1$, le trinôme $\gamma_{k+1}X^2-\gamma_{k-1}$ est à racines toutes réelles, de discriminant $4\gamma_{k+1}\gamma_{k-1}\ge0$ ; les deux facteurs étant non nuls, $\gamma_{k+1}\gamma_{k-1}>0$. Les termes d'indices de même parité sont donc de même signe : la suite est de signe constant si $\gamma_0\gamma_1>0$, alternée si $\gamma_0\gamma_1<0$.

#### Compléments de cours — Suites multiplicatives (lemmes)

**Opérateur $\Gamma$ et décalages.** $\Gamma$ agit coefficient par coefficient. L'identité $\Gamma(X^kP)=X^k\Gamma_k(P)$ (Q23) ramène l'étude de la suite décalée à celle de la suite, multipliée par $X^k$. En particulier $\gamma_n=n$ convient car $\Gamma(P)=XP'$ (Q22).

**Zéros et signe.** Si $\gamma_k=0$ avec $\gamma_{k-1}\neq0$, alors $\gamma_m=0$ pour tout $m\ge k$ (Q24) : les zéros forment une **suite terminale**. S'il n'y a pas de zéro, $\gamma_{k+1}\gamma_{k-1}>0$ pour tout $k$ (Q25) : le signe ne dépend que de la parité, d'où « signe constant ou alterné ».

## Théorème de Polya-Schur

On conserve l'hypothèse de positivité stricte de Q26 : $(\gamma_n)$ est strictement positive et multiplicative. Le théorème caractérise ces suites : $Q_n(X)=\sum\gamma_k\binom{n}{k}X^k$ est à racines toutes réelles et négatives (Q26), et réciproquement (Q27, via le théorème 1 admis et un passage à la limite). On en déduit log-concavité (Q28), rayon de convergence (Q29), et la caractérisation par la série $\sum\gamma_nx^n/n!$ (Q30–Q31). **Rappel de cours** : théorème 1 (composition de Schur) : si $P,Q$ sont à racines toutes réelles et si les racines de $Q$ sont toutes de même signe, alors $P\circ Q=\sum a_kb_k k!X^k$ est à racines toutes réelles ; une limite coefficient par coefficient de polynômes à racines toutes réelles de degré borné est à racines toutes réelles (continuité des racines) ; inégalités de Cauchy pour les coefficients d'une série entière.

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
> Faire tendre $m\to+\infty$ : les coefficients $c_{m,k}=\prod_{j<k}(1-j/m)$ tendent vers 1, les degrés restent $\le n$, et une limite de polynômes à racines toutes réelles de degré borné est à racines toutes réelles.

#### Solution

Supposons que pour tout $m$, $Q_m$ a toutes ses racines réelles et négatives. Fixons $P=\sum_{k=0}^{n}a_kX^k$ à racines toutes réelles. Pour $m\ge n$, $P_m(X)=Q_m(X/m)$ a toutes ses racines réelles et négatives, et

$$P_m(X)=\sum_{k=0}^{m}\frac{\gamma_k}{k!}c_{m,k}X^{k},\qquad c_{m,k}=\prod_{j=1}^{k-1}\Bigl(1-\frac{j}{m}\Bigr)\in(0,1].$$

Par le théorème 1 appliqué à $P$ et $P_m$ (racines de $P_m$ toutes de même signe) :

$$R_m(X)=P\circ P_m(X)=\sum_{k=0}^{n}a_k\gamma_kc_{m,k}X^{k}$$

est à racines toutes réelles. Quand $m\to+\infty$, $c_{m,k}\to1$, donc $R_m\to\Gamma(P)=\sum a_k\gamma_kX^k$ coefficient par coefficient, avec des degrés $\le n$ ; la limite est à racines toutes réelles. Ainsi $\Gamma(P)$ est à racines toutes réelles pour tout $P$ à racines toutes réelles : $(\gamma_n)$ est multiplicative.

> [!PIEGE]
> Le théorème 1 exige que les racines de $Q$ soient toutes de **même signe** : c'est pourquoi l'hypothèse « racines toutes négatives » est cruciale (et fausse en général sans positivité).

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

: $(\gamma_n)$ est log-concave.

### Q29
> [!INDICATION]
> Suite positive log-concave : que dire des rapports $r_k=\gamma_{k+1}/\gamma_k$ ?

> [!INDICATION]
> En déduire une croissance géométrique $\gamma_n\le AB^n$, puis le rayon de $\sum\gamma_nx^n$.

#### Solution

La log-concavité et la positivité donnent $\dfrac{\gamma_{k+1}}{\gamma_k}\le\dfrac{\gamma_k}{\gamma_{k-1}}$ : les rapports $r_k$ sont décroissants, donc tous $\le r_1=\gamma_2/\gamma_1=:M$. D'où $\gamma_n=\gamma_1r_1\cdots r_{n-1}\le\gamma_1M^{n-1}$. La série $\sum\gamma_nx^n$ converge absolument pour $|x|<1/M$ : son rayon de convergence est $\ge1/M>0$.

### Q30
> [!INDICATION]
> Majorer $\gamma_n$ géométriquement (Q29) et comparer $\sum\gamma_nx^n/n!$ à l'exponentielle : rayon infini.

> [!INDICATION]
> Poser $P_n(X)=\Gamma((1+X/n)^n)=Q_n(X/n)$ : racines toutes négatives (Q26), et $P_n\to F=\sum\gamma_nX^n/n!$ coefficient par coefficient ; contrôler la convergence uniforme sur un compact.

#### Solution

D'après Q29, $\gamma_n\le AB^n$, donc

$$\sum_{n\ge0}\frac{|\gamma_nx^n|}{n!}\le A\sum_{n\ge0}\frac{(B|x|)^n}{n!}=Ae^{B|x|}$$

pour tout $x$ : $F(X)=\sum_{n\ge0}\gamma_n\dfrac{X^n}{n!}$ est entière. Posons $P_n(X)=\Gamma\bigl((1+X/n)^n\bigr)=Q_n(X/n)$ ; d'après Q26, $P_n$ a toutes ses racines réelles et négatives, et

$$P_n(X)=\sum_{k=0}^{n}\frac{\gamma_k}{k!}c_{n,k}X^k,\qquad c_{n,k}=\prod_{j=1}^{k-1}\Bigl(1-\frac{j}{n}\Bigr),$$

avec $0<c_{n,k}\le1$ et $c_{n,k}\to1$. Sur un compact $K$ ($R=\sup_K|x|$) :

$$|P_n(x)-F(x)|\le\sum_{k=0}^{n}\frac{\gamma_k}{k!}(1-c_{n,k})R^k+\sum_{k>n}\frac{\gamma_k}{k!}R^k.$$

Le second terme tend vers 0 (reste de série convergente). Pour le premier, $1-c_{n,k}\le\frac{k(k-1)}{2n}$, donc il est majoré par $\frac{1}{2n}\sum_k\gamma_k\frac{k^2R^k}{k!}\to0$ (série convergente car $\gamma_k\le AB^k$). Donc $P_n\to F$ uniformément sur $K$ : $F$ est limite uniforme sur tout compact de polynômes à racines toutes réelles et négatives.

### Q31
> [!INDICATION]
> Écrire $F=\lim F_m$ avec $F_m$ à racines toutes négatives ; la convergence uniforme sur les compacts donne la convergence des coefficients (inégalités de Cauchy).

> [!INDICATION]
> Appliquer le théorème 1 à $P\circ F_m$ pour $P$ à racines toutes réelles fixé, puis passer à la limite (degrés $\le\deg P$).

#### Solution

Supposons $F(X)=\sum\gamma_nX^n/n!$ entière, limite uniforme sur tout compact de polynômes $F_m$ à racines toutes réelles et négatives. Soit $P=\sum_{k=0}^{n}a_kX^k$ à racines toutes réelles. Écrivons $F_m(X)=\sum b_k^{(m)}X^k$ ; la convergence uniforme sur un cercle fixe donne, par les inégalités de Cauchy, $b_k^{(m)}\to\gamma_k/k!$. Pour $\deg F_m\ge n$, le théorème 1 appliqué à $P$ et $F_m$ (racines de $F_m$ de même signe) montre que

$$P\circ F_m(X)=\sum_{k=0}^{n}a_kb_k^{(m)}k!X^k$$

est à racines toutes réelles. Ces polynômes, de degré $\le n$, tendent coefficient par coefficient vers $\Gamma(P)=\sum a_k\gamma_kX^k$, qui est donc à racines toutes réelles. Ainsi $\Gamma$ préserve les polynômes à racines toutes réelles : $(\gamma_n)$ est multiplicative.

> [!METHODE]
> Le schéma « théorème de Schur + limite de degré borné » est le cœur du théorème de Polya-Schur : la classe des polynômes à racines toutes réelles est **fermée** par limite coefficient par coefficient à degré borné, ce qui permet de passer du fini (Q_n) à l'infini (la série entière).

#### Compléments de cours — Théorème de Polya-Schur

**Énoncé.** Une suite strictement positive $(\gamma_n)$ est multiplicative (elle envoie tout polynôme à racines toutes réelles sur un tel polynôme) si et seulement si pour tout $n$, $Q_n(X)=\sum_{k=0}^n\gamma_k\binom{n}{k}X^k$ a toutes ses racines réelles et négatives (Q26–Q27).

**Conséquences (Q28–Q30).** Toute suite multiplicative positive est log-concave (Q28, par Q6 appliquée à $\Gamma((1+X)^{k+1})$), donc à croissance au plus géométrique (Q29 : rayon de $\sum\gamma_nx^n$ strictement positif), donc $\sum\gamma_nx^n/n!$ est entière (Q30) et s'obtient comme limite uniforme sur les compacts des $P_n(X)=\Gamma((1+X/n)^n)=Q_n(X/n)$, polynômes à racines toutes réelles et négatives.

**Caractérisation par la série entière (Q31).** Réciproquement, si $\sum\gamma_nx^n/n!$ est entière et limite uniforme sur les compacts de polynômes à racines toutes négatives, le théorème de composition de Schur (théorème 1) appliqué à $P\circ F_m$ puis passé à la limite (degré $\le\deg P$, continuité des racines) montre que $(\gamma_n)$ est multiplicative. C'est la forme « classe de Laguerre-Pólya » du théorème de Polya-Schur.

## Bilan

**Méthodes à retenir** :

- Stabilité des polynômes à racines toutes réelles : Rolle avec multiplicités (Q4), réciproque (Q5), opérateur $D-\beta$ via $e^{\beta x}D(e^{-\beta x}\cdot)$ et Rolle à l'infini (Q7), d'où $Q(D)P$ (Q8) ; ultra log-concavité des coefficients par le discriminant du trinôme obtenu en Q6.
- Suites log-concaves : rapport $a_j^2/(a_{j-1}a_{j+1})$ (Q1), passage par la suite binomiale (Q2), rapports successifs décroissants et unimodalité (Q3).
- Réduction à des formes quadratiques : Vandermonde (Q17), $q=\sum s_{i+j-2}x_ix_j$ (Q18), critère de Hermite-Sylvester $q\ge0\iff$ racines toutes réelles (Q19–Q21).
- Suites multiplicatives : $\Gamma(P)=XP'$ (Q22), décalages $\Gamma(X^kP)=X^k\Gamma_k(P)$ (Q23), zéros en suite terminale (Q24), signe constant ou alterné (Q25) ; théorème de Polya-Schur (Q26–Q27) avec le théorème de Schur admis, log-concavité (Q28), rayon positif (Q29), série entière $\sum\gamma_nx^n/n!$ limite de polynômes à racines négatives (Q30–Q31).

**Pré-requis à revoir** : théorème de Rolle et multiplicités, discriminant, théorème spectral et similitude, Gram-Schmidt, fonctions génératrices, matrices de Vandermonde, formes quadratiques et surjectivité, sommes de Newton, continuité des racines, inégalités de Cauchy.

**Questions classiques transposables** : Q3 (unimodalité par les rapports), Q6 (ultra log-concavité par discriminant), Q7–Q8 (opérateur $D-\beta$), Q14 (racines simples d'un polynôme orthogonal, argument du signe), Q16 (loi de Bernoulli-somme), Q17 (Vandermonde), Q21 (critère de positivité d'une forme quadratique), Q24 (sommes de Newton), Q27/Q31 (Schur + limite de degré borné).

**Limites** : le texte source est une extraction OCR imparfaite ; les lectures retenues (formes de Q17, séries de Q29–Q30, hypothèse de positivité maintenue en Q26–Q31) sont détaillées dans la revue. Aucune figure n'intervient dans le sujet.
