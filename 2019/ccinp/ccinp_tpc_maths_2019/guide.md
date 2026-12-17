# CCINP TPC — Maths 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière TPC, session 2019 (lundi 29 avril, 14 h – 18 h, 4 h, calculatrices autorisées). Le sujet comporte **cinq exercices indépendants** et **28 questions**, ce qui laisse environ 8–9 minutes par question en moyenne : il faut avancer sans se bloquer.

**Découpage et notions mobilisées** :

- **Exercice 1** (Q1–Q6) : algèbre linéaire dans $\mathbb{R}_2[X]$ — endomorphisme de matrice paramétrée, vecteur propre, diagonalisation, produit scalaire $\phi(p,q)=p_0q_0+p_1q_1+2p_2q_2$, orthogonalité de sous-espaces propres, procédé de Gram-Schmidt, projection vectorielle et sa matrice ;
- **Exercice 2** (Q7–Q14) : analyse et suites — étude de $f(x)=\dfrac{3}{1+x^2}$, point fixe $\alpha$, factorisation de $h=f\circ f-\mathrm{id}$, signe de $h$, suites extraites $(u_{2n})$ et $(u_{2n+1})$ via $g=f\circ f$ croissante, convergence selon $u_0$ ;
- **Exercice 3** (Q15–Q17) : intégration et calcul de l'intégrale de Gauss — convergence d'intégrales généralisées par comparaison, inégalité $\ln(1+x)\le x$, encadrement $u_n\le I_n\le v_n$, changements de variable, intégrales de Wallis et théorème des gendarmes ;
- **Exercice 4** (Q18–Q24) : probabilités discrètes — dénombrement au lancer de deux dés, répartition aléatoire des 16 parties de $I$, lois binomiales conditionnelles, probabilités totales, formule de Bayes ;
- **Exercice 5** (Q25–Q28) : probabilités et séries entières — loi géométrique de la longueur $n$, loi binomiale des 1, probabilité conditionnelle $P(S_k\mid T_k)$ par dérivation terme à terme de $\frac{1}{1-x}$.

**Difficulté et gestion du temps** : les exercices 1, 4 et 5 sont très classiques et rapportent des points sûrs (Q1, Q2, Q3, Q5, Q6, Q18–Q24, Q25–Q28). L'exercice 2 demande du soin sur les signes de $h$ et les intervalles $[0,\beta]$, $[\beta',3]$ (Q8b, Q11, Q14) ; l'exercice 3 repose sur une chaîne d'inégalités à reconstruire (Q16) avant le calcul final (Q17c). **Questions abordables à ne pas manquer** : Q1–Q3, Q5–Q6, Q7–Q10, Q15, Q18–Q22, Q25–Q27. **Pièges fréquents** : oublier la pondération 2 de $\phi$ sur $X^2$ (exercice 1), confondre sens de variation des suites paires et impaires (Q11c), mal poser le signe de $h$ (Q8b), oublier que $S_k\subset T_k$ (exercice 5).

**Limite de la source** : extraction textuelle du PDF, quelques symboles de formules perdus ; les formules retenues sont celles qu'impose la cohérence avec les questions lisibles et sont signalées dans la revue.

## Exercice 1 — Endomorphisme de $\mathbb{R}_2[X]$, produit scalaire et projection

Cette partie enchaîne la recherche d'un couple $(a,b)$ rendant $P_1$ vecteur propre (Q1), la diagonalisation (Q2), la vérification d'un produit scalaire pondéré (Q3), l'orthogonalité des sous-espaces propres (Q4), une orthogonalisation de Gram-Schmidt (Q5) et une projection vectorielle (Q6). **Rappel de cours** : $X$ vecteur propre de valeur propre $\lambda$ signifie $A\,[X]_{B_0}=\lambda\,[X]_{B_0}$ ; un endomorphisme de dimension finie $n$ ayant $n$ valeurs propres distinctes est diagonalisable ; un produit scalaire est une forme bilinéaire symétrique définie positive ; dans une base orthogonale, les coordonnées s'obtiennent par $\frac{\phi(P,Q_i)}{\phi(Q_i,Q_i)}$.

### Q1
> [!INDICATION]
> Écrire la condition « $P_1$ vecteur propre » en coordonnées dans $B_0$ : $A\begin{pmatrix}1\\1\\1\end{pmatrix}$ doit être colinéaire à $\begin{pmatrix}1\\1\\1\end{pmatrix}$.

> [!INDICATION]
> Comparer composante par composante : la troisième impose la valeur propre, les deux autres donnent $a$ et $b$. Pour b), penser déterminant nul pour montrer que $-1$ est valeur propre, puis résoudre un système linéaire pour le noyau.

#### Solution

**a)** $A\begin{pmatrix}1\\1\\1\end{pmatrix}=\begin{pmatrix}a-3\\ b\\ 1\end{pmatrix}$. La condition $(a-3,b,1)=\lambda(1,1,1)$ donne $\lambda=1$, $a=4$, $b=1$, d'où l'unicité :

$$\boxed{(a,b)=(4,1)}$$

$$\boxed{\lambda=1}$$

**b)** Pour $(a,b)=(4,1)$, $A+I_3=\begin{pmatrix}5&-1&-2\\-4&2&4\\5&-1&-2\end{pmatrix}$ a deux lignes égales, donc $\det(A+I_3)=0$ : $-1$ est valeur propre. Le système $(A+I_3)X=0$ ($5x-y-2z=0$, $-4x+2y+4z=0$) donne $x=0$, $y=-2z$ :

$$\boxed{\ker(f+\mathrm{Id})=\mathrm{Vect}(X^2-2X)}$$

> [!METHODE]
> Pour montrer qu'un polynôme est vecteur propre d'un endomorphisme donné par sa matrice : multiplier la matrice par le vecteur coordonnées et lire la colinéarité.

### Q2
> [!INDICATION]
> Calculer le polynôme caractéristique $\chi_f(X)=\det(XI_3-A)$ ; reconnaître ses racines.

> [!INDICATION]
> Trois valeurs propres distinctes en dimension 3 : conclure. Puis résoudre $(A-\lambda I_3)X=0$ pour chaque valeur propre pour trouver les vecteurs propres.

#### Solution

$$\chi_f(X)=\det(XI_3-A)=(X+1)(X-1)(X-2)$$

Les valeurs propres $-1,1,2$ sont simples et $\dim E=3$ : $f$ est diagonalisable. Les noyaux donnent :

$$E_{-1}=\mathrm{Vect}(X^2-2X)$$

$$E_1=\mathrm{Vect}(1+X+X^2)$$

$$E_2=\mathrm{Vect}(1+X^2)$$

$$
\boxed{\mathcal{B}'=(X^2-2X,\ 1+X+X^2,\ 1+X^2)}
$$

> [!METHODE]
> En dimension $n$, $n$ valeurs propres distinctes ⇒ diagonalisable, et la base de diagonalisation est la concaténation des vecteurs propres.

> [!PIEGE]
> Ne pas écrire « base de vecteurs propres » sans les avoir trouvés : résoudre $(A-\lambda I)X=0$ pour chaque valeur propre, et vérifier que les vecteurs obtenus sont non nuls.

### Q3
> [!INDICATION]
> Quelles sont les trois propriétés à vérifier pour qu'une forme bilinéaire symétrique soit un produit scalaire ?

> [!INDICATION]
> Bilinéarité et symétrie sont évidentes sur la formule ; pour la positivité, calculer $\phi(P,P)$ et discuter le signe de chaque terme.

#### Solution

$\phi$ est bilinéaire symétrique. Pour $P=p_0+p_1X+p_2X^2$ :

$$\phi(P,P)=p_0^2+p_1^2+2p_2^2\ge 0$$

avec égalité ssi $p_0=p_1=p_2=0$. Donc $\phi$ est un produit scalaire sur $E$.

> [!PIEGE]
> Ne pas oublier le coefficient 2 devant $p_2q_2$ : c'est lui qui rend la forme définie positive (avec un coefficient négatif, elle ne le serait pas).

### Q4
> [!INDICATION]
> Exprimer la condition $\phi(P_{-1},Q)=0$ sur les coordonnées $(q_0,q_1,q_2)$ de $Q$, puis tester les vecteurs propres trouvés en Q2.

> [!INDICATION]
> Pour b) : une base est orthogonale si tous les produits scalaires deux à deux sont nuls ; calculer ceux de $\mathcal{B}'$.

#### Solution

**a)** Avec $P_{-1}=X^2-2X$ (coordonnées $(0,-2,1)$) :

$$\phi(P_{-1},Q)=-2q_1+2q_2$$

s'annule ssi $q_1=q_2$. Les vecteurs de $E_1$ (coordonnées $(1,1,1)$) conviennent, pas ceux de $E_2$ ($(1,0,1)$) : $E_{-1}\perp E_1$, donc $\boxed{\mu=1}$.

**b)** Non : $\phi(X^2-2X,\,1+X^2)=2\ne0$. $\mathcal{B}'$ n'est pas orthogonale pour $\phi$.

### Q5
> [!INDICATION]
> a) Trois vecteurs en dimension 3 : empiler leurs coordonnées en colonnes et calculer le déterminant.

> [!INDICATION]
> b) Poser $Q_1=C_1$, puis $Q_{i+1}=C_{i+1}-\sum\frac{\phi(C_{i+1},Q_j)}{\phi(Q_j,Q_j)}Q_j$. Ici, calculer d'abord $\phi(C_2,Q_1)$.

> [!INDICATION]
> c) Norme = racine carrée de $\phi(Q_i,Q_i)$ ; ne pas oublier le poids 2 sur la coordonnée en $X^2$.

#### Solution

**a)** $\det\begin{pmatrix}1&0&1\\1&2&0\\1&-1&1\end{pmatrix}=-1\ne0$ : $C$ est une base de $E$.

**b)** $Q_1=C_1=1+X+X^2$. $\phi(C_2,Q_1)=\phi(2X-X^2,1+X+X^2)=2-2=0$, donc $Q_2=C_2=2X-X^2$. Puis avec $\phi(Q_1,Q_1)=4$, $\phi(Q_2,Q_2)=6$, $\phi(C_3,Q_1)=3$, $\phi(C_3,Q_2)=-2$ :

$$Q_3=C_3-\frac34Q_1+\frac13Q_2=3-X-X^2$$

On vérifie $\phi(Q_1,Q_3)=\phi(Q_2,Q_3)=0$ ; la famille est orthogonale donc libre, de cardinal 3 en dimension 3 : c'est une base. Les conditions sur les $\mathrm{Vect}$ sont satisfaites.

$$\boxed{(Q_1,Q_2,Q_3)=\bigl(1+X+X^2,\ 2X-X^2,\ 3-X-X^2\bigr)}$$

**c)**

$$\boxed{\|Q_1\|=2}$$

$$\boxed{\|Q_2\|=\sqrt6}$$

$$\boxed{\|Q_3\|=2\sqrt3}$$

> [!METHODE]
> Gram-Schmidt pour un produit scalaire quelconque : la formule est la même qu'en euclidien, avec $\phi$ à la place du produit scalaire usuel — c'est le poids 2 sur $X^2$ qui change les coefficients.

### Q6
> [!INDICATION]
> a) Prendre le produit scalaire de $P=\alpha Q_1+\beta Q_2+\gamma Q_3$ avec chaque $Q_i$ : l'orthogonalité élimine les deux autres termes.

> [!INDICATION]
> b) Montrer $F\cap G=\{0\}$ grâce à l'orthogonalité, puis conclure par les dimensions.

> [!INDICATION]
> c) La projection sur $F$ parallèlement à $G$ s'écrit $p(P)=\frac{\phi(P,Q_1)}{\phi(Q_1,Q_1)}Q_1$ ; pour la matrice dans $B_0$, calculer $p(1)$, $p(X)$, $p(X^2)$.

#### Solution

**a)**

$$\alpha=\frac{\phi(P,Q_1)}{4}$$

$$\beta=\frac{\phi(P,Q_2)}{6}$$

$$\gamma=\frac{\phi(P,Q_3)}{12}$$

**b)** $F\perp G$ (base orthogonale) donc $F\cap G=\{0\}$ (si $X\in F\cap G$, $\phi(X,X)=0$ donc $X=0$) ; $\dim F+\dim G=3$ :

$$\boxed{E=F\oplus G}$$

**c)** $p(P)=\frac{p_0+p_1+2p_2}{4}(1+X+X^2)$. Images de $1$, $X$, $X^2$ : $\frac14(1+X+X^2)$, $\frac14(1+X+X^2)$, $\frac12(1+X+X^2)$. D'où

$$
\boxed{\mathrm{Mat}_{B_0}(p)=\begin{pmatrix}1/4&1/4&1/2\\1/4&1/4&1/2\\1/4&1/4&1/2\end{pmatrix}}
$$

> [!METHODE]
> Projection orthogonale (ici, parallèlement à l'orthogonal) : la matrice s'obtient colonne par colonne en appliquant la formule aux vecteurs de la base de départ.

#### Compléments de cours — Exercice 1

**Valeurs propres et diagonalisation.** Pour $f\in\mathcal{L}(E)$ de matrice $A$ dans une base $B$, $\lambda$ est valeur propre ssi $\det(A-\lambda I)=0$ ; le sous-espace propre est $\ker(A-\lambda I)$. En dimension $n$, $n$ valeurs propres distinctes ⇒ diagonalisable. **Produit scalaire.** Forme bilinéaire symétrique définie positive ; pour $\phi(p,q)=p_0q_0+p_1q_1+2p_2q_2$, la matrice dans $B_0$ est $\mathrm{diag}(1,1,2)$. **Gram-Schmidt.** $Q_1=C_1$, $Q_{i+1}=C_{i+1}-\sum_{j\le i}\frac{\phi(C_{i+1},Q_j)}{\phi(Q_j,Q_j)}Q_j$ produit une base orthogonale engendrant les mêmes espaces emboîtés. **Projection.** Sur $F$ parallèlement à $G$ ($E=F\oplus G$) : $p(P)\in F$, $P-p(P)\in G$ ; si $F\perp G$, c'est la projection orthogonale, de formule explicite par produits scalaires.

## Exercice 2 — Suite récurrente $u_{n+1}=f(u_n)$, $f(x)=\dfrac{3}{1+x^2}$

Cet exercice étudie $f$, le point fixe $\alpha$, la factorisation de $h=f\circ f-\mathrm{id}$, puis la monotonie des suites extraites paires/impaires et la convergence selon $u_0$. **Rappel de cours** : tableau de variations (dérivée, limites) ; unicité d'une racine par stricte monotonie + TVI ; signe d'un produit par tableau de signes ; pour $u_{n+1}=f(u_n)$, les suites extraites vérifient $u_{2n+2}=g(u_{2n})$ avec $g=f\circ f$ ; si $g$ est croissante et $u_2\ge u_0$, alors $(u_{2n})$ est croissante ; une suite monotone bornée converge, et on passe à la limite dans la relation de récurrence par continuité.

### Q7
> [!INDICATION]
> Dériver $f(x)=\dfrac{3}{1+x^2}$ et dresser le tableau de variations (ne pas oublier les limites en 0 et $+\infty$).

> [!INDICATION]
> $f(x)=x$ se ramène, en multipliant par $1+x^2>0$, à $x^3+x-3=0$. Étudier $g(x)=x^3+x-3$ : dérivée strictement positive, valeurs en 1 et 2 de signes contraires.

#### Solution

**a)** $f'(x)=-\frac{6x}{(1+x^2)^2}\le0$, nulle seulement en 0 : $f$ strictement décroissante sur $\mathbb{R}_+$, de $f(0)=3$ à $\lim_{+\infty}f=0$.

**b)** $f(x)=x\iff x^3+x-3=0$. $g$ est continue strictement croissante ($g'=3x^2+1>0$), $g(1)=-1<0<7=g(2)$ : unique racine $\alpha\in\,]1,2[$, positive, donc unique solution dans $\mathbb{R}_+$ :

$$\boxed{1<\alpha<2}$$

$$\boxed{\alpha^3+\alpha=3}$$

### Q8
> [!INDICATION]
> a) Le dénominateur de $h$ est toujours positif : $h(x)=0$ ssi le numérateur s'annule. Résoudre chaque facteur et ordonner les trois racines (penser à situer $\alpha$ entre 1 et 2).

> [!INDICATION]
> b) Tableau de signes du produit $(x^2-3x+1)(x^3+x-3)$, sachant que $x^3+x-3$ est croissante de racine $\alpha$.

> [!INDICATION]
> c) Utiliser les relations coefficients-racines de $X^2-3X+1$ : $\beta+\beta'=3$ et $\beta\beta'=1$.

#### Solution

**a)** Racines de $x^2-3x+1$ : $\beta=\frac{3-\sqrt5}{2}$, $\beta'=\frac{3+\sqrt5}{2}$ ; racine de $x^3+x-3$ : $\alpha$. Avec $0<\beta<1<\alpha<2<\beta'$ :

$$\boxed{h(x)=0\iff x\in\{\beta,\alpha,\beta'\}}$$

**b)** $\mathrm{signe}(h)=-\mathrm{signe}(x^2-3x+1)\times\mathrm{signe}(x^3+x-3)$ ; tableau de signes sur $\mathbb{R}_+$ :

$$h>0 \text{ sur } [0,\beta[\cup\,]\alpha,\beta'[$$

$$h<0 \text{ sur } ]\beta,\alpha[\cup\,]\beta',+\infty[$$

**c)** $\beta^2=3\beta-1$ donc $1+\beta^2=3\beta$ :

$$\boxed{f(\beta)=\frac{3}{3\beta}=\frac1\beta=\beta'}$$

$$\boxed{f(\beta')=\frac1{\beta'}=\beta}$$

> [!PIEGE]
> Le signe de $h$ comporte le moins devant la fraction : c'est $-\mathrm{signe}(\text{numérateur})$, pas $+$. Un tableau de signes soigné évite l'erreur.

### Q9
> [!INDICATION]
> Quel est le signe de $f(x)$ pour $x\ge0$ ?

> [!INDICATION]
> Initialisation ($u_0\ge0$) et hérédité ($u_{n+1}=f(u_n)>0$) : récurrence immédiate. Peut-on aussi borner la suite ?

#### Solution

$u_0\ge0$ et $f(x)>0$ pour tout $x\ge0$ : par récurrence $u_n>0$ pour $n\ge1$. La suite est à termes positifs ; de plus $f(\mathbb{R}_+)\subset\,]0,3]$, donc $u_n\le 3$ pour $n\ge1$ : elle est bornée.

> [!METHODE]
> Avant d'étudier la convergence d'une suite récurrente, vérifier qu'elle est bornée (ici par 3) : c'est ce qui permettra le théorème des suites monotones bornées en Q11.

### Q10
> [!INDICATION]
> Calculer $f(1)$, $f(3/2)$, $f(2)$, $f(3/5)$ exactement (fractions), puis comparer trois termes consécutifs.

#### Solution

**a)** $u_0=1$ : $u_1=\frac32$, $u_2=\frac{12}{13}$. $u_0<u_1$ et $u_1>u_2$ : pas monotone.

**b)** $u_0=2$ : $u_1=\frac35$, $u_2=\frac{75}{34}$. $u_0>u_1$ et $u_1<u_2$ : pas monotone.

> [!PIEGE]
> « Non monotone » se prouve sur trois termes consécutifs ; ne pas conclure sur deux seulement.

### Q11
> [!INDICATION]
> a) $f$ décroissante ⇒ $f\circ f$ croissante (ou dérivée = produit de deux dérivées négatives).

> [!INDICATION]
> b) Poser $g=f\circ f$ ; alors $u_{2n+2}-u_{2n}=h(u_{2n})$. Montrer d'abord par récurrence que $u_{2n}\in[0,\beta]$ (utiliser $g([0,\beta])\subset[0,\beta]$) et $u_{2n+1}\in[\beta',3]$, puis utiliser le signe de $h$.

> [!INDICATION]
> c) Situer $1$, $\frac32$, $2$, $\frac35$ par rapport à $\beta$, $\alpha$, $\beta'$ (valeurs approchées utiles : $\beta\approx0{,}38$, $\alpha\approx1{,}21$, $\beta'\approx2{,}62$).

> [!INDICATION]
> d) et e) : $(u_{2n})$ monotone (admis) et bornée ⇒ convergente ; passer à la limite dans $u_{2n+2}=g(u_{2n})$ ; la limite annule $h$.

#### Solution

**a)** $f$ strictement décroissante sur $\mathbb{R}_+$ ⇒ $g=f\circ f$ croissante sur $\mathbb{R}_+$.

**b)** Si $u_0\in[0,\beta]$ : $g([0,\beta])=[g(0),g(\beta)]=[\frac{3}{10},\beta]\subset[0,\beta]$, donc $u_{2n}\in[0,\beta]$ ∀n ; $h\ge0$ là-dessus ⇒ $u_{2n+2}\ge u_{2n}$ : $(u_{2n})$ croissante. De même $u_1=f(u_0)\in[\beta',3]$ et $g([\beta',3])\subset[\beta',3]$ ; $h\le0$ ⇒ $u_{2n+3}\le u_{2n+1}$ : $(u_{2n+1})$ décroissante.

**c)** $u_0=1\in\,]\beta,\alpha[$ ($h(1)=-\frac1{13}<0$) : $(u_{2n})$ décroissante ; $u_1=\frac32\in\,]\alpha,\beta'[$ : $(u_{2n+1})$ croissante. $u_0=2\in\,]\alpha,\beta'[$ ($h(2)=\frac7{34}>0$) : $(u_{2n})$ croissante ; $u_1=\frac35\in\,]\beta,\alpha[$ : $(u_{2n+1})$ décroissante.

**d)** $(u_{2n})$ monotone bornée ⇒ $\ell$ existe ; continuité de $g$ dans $u_{2n+2}=g(u_{2n})$ : $\ell=g(\ell)$ donc $h(\ell)=0$ :

$$\boxed{\ell\in\{\alpha,\beta,\beta'\}}$$

**e)** Idem sur $(u_{2n+1})$ : $\boxed{\ell'\in\{\alpha,\beta,\beta'\}}$.

> [!METHODE]
> Pour $u_{n+1}=f(u_n)$ avec $f$ décroissante : étudier séparément les suites extraites via $g=f\circ f$ (croissante) et le signe de $h=g-\mathrm{id}$ ; c'est la méthode systématique des « suites récurrentes d'ordre 2 ».

### Q12
> [!INDICATION]
> $\alpha$ est point fixe de $f$ : que vaut la suite si $u_0=\alpha$ ?

> [!INDICATION]
> Montrer par récurrence que $u_n=\alpha$ pour tout $n$.

#### Solution

$f(\alpha)=\alpha$ donc $u_n=\alpha$ ∀n : suite **constante**, convergente de limite $\alpha$.

### Q13
> [!INDICATION]
> $f$ échange $\beta$ et $\beta'$ (Q8c) : écrire les premiers termes.

#### Solution

Si $u_0=\beta$ : $u_{2n}=\beta$, $u_{2n+1}=\beta'$ (et inversement si $u_0=\beta'$). Les deux suites extraites sont constantes donc convergentes, de limites distinctes : **$(u_n)$ diverge** (2-cycle).

> [!PIEGE]
> Convergence de $(u_n)$ ⟺ les deux suites extraites convergent vers la même limite ; ici ce n'est pas le cas.

### Q14
> [!INDICATION]
> a) et b) : reprendre la récurrence de Q11b avec des inégalités strictes ($u_0<\beta$, $g$ strictement croissante) ; pour b), passer par $u_1=f(u_0)\in\,]\beta',3]$.

> [!INDICATION]
> c) : $(u_{2n})$ croissante majorée par $\beta$ ⇒ limite $\ell\in\{\alpha,\beta,\beta'\}\cap[0,\beta]=\{\beta\}$ ; idem pour les impairs avec $[\beta',3]$.

> [!INDICATION]
> d) : deux extraites de limites différentes ⇒ divergence.

#### Solution

**a)** $u_{2n}\in[0,\beta[$ ∀n (récurrence, $g$ strictement croissante, $g(\beta)=\beta$).

**b)** $u_{2n+1}\in[\beta',3]$ ∀n ($u_1=f(u_0)\in\,]f(\beta),f(0)]=\,]\beta',3]$, puis $g([\beta',3])\subset[\beta',3]$).

**c)** $(u_{2n})$ croissante (Q11b), majorée par $\beta$ ⇒ $u_{2n}\to\ell$ avec $\ell\in\{\alpha,\beta,\beta'\}\cap[0,\beta]=\{\beta\}$ :

$$\boxed{u_{2n}\to\beta}$$

$(u_{2n+1})$ décroissante, minorée par $\beta'$ ⇒ $u_{2n+1}\to\ell'$ avec $\ell'\in\{\alpha,\beta,\beta'\}\cap[\beta',3]=\{\beta'\}$ :

$$\boxed{u_{2n+1}\to\beta'}$$

**d)** Non : limites $\beta\ne\beta'$ pour les deux extraites, donc $(u_n)$ diverge.

#### Compléments de cours — Exercice 2

**Étude de fonction et point fixe.** Tableau de variations (signe de la dérivée, limites). L'équation $f(x)=x$ se ramène ici à $g(x)=0$ avec $g$ strictement monotone : unicité de la racine par TVI. **Suites récurrentes $u_{n+1}=f(u_n)$.** Si $f$ est décroissante, $g=f\circ f$ est croissante et $u_{2n+2}=g(u_{2n})$ : la monotonie de $(u_{2n})$ est celle de $u_2-u_0=h(u_0)$, et se propage par croissance de $g$. Les points fixes de $g$ (racines de $h$) sont les limites possibles. **Passage à la limite.** Suite monotone bornée ⇒ convergente ; si $u_{n+1}=F(u_n)$ avec $F$ continue, la limite $\ell$ vérifie $\ell=F(\ell)$. **Convergence de $(u_n)$.** $(u_n)$ converge ssi $(u_{2n})$ et $(u_{2n+1})$ convergent vers la même limite.

## Exercice 3 — Intégrale de Gauss $I=\int_0^{+\infty}e^{-x^2}\,dx$

Cet exercice établit la convergence de $I$ (Q15), l'inégalité $\ln(1+x)\le x$ et ses conséquences (Q16), puis exprime les suites $u_n$, $v_n$ à l'aide des intégrales de Wallis $a_n$ (Q17a,b) pour conclure par encadrement (Q17c). **Rappel de cours** : convergence d'une intégrale généralisée de fonction positive par comparaison ($e^{-x^2}\le e^{-x}$ pour $x\ge1$, ou $O(1/x^2)$) ; inégalité $\ln(1+x)\le x$ sur $]-1,+\infty[$ (étude de $x-\ln(1+x)$ ou concavité de $\ln$) ; changement de variable dans une intégrale ; intégrales de Wallis $a_n=\int_0^{\pi/2}\cos^n x\,dx$ avec $a_n\sim\sqrt{\frac{\pi}{2n}}$ ; théorème des gendarmes.

### Q15
> [!INDICATION]
> a) Pour $x\ge1$, comparer $e^{-x^2}$ à une fonction de référence intégrable ($e^{-x}$ convient car $x^2\ge x$).

> [!INDICATION]
> b) Couper l'intégrale en $\int_0^1$ (intégrale propre, fonction continue) + $\int_1^{+\infty}$ (Q15a).

#### Solution

**a)** $0\le e^{-x^2}\le e^{-x}$ sur $[1,+\infty[$ et $\int_1^{+\infty}e^{-x}dx$ converge : par comparaison, $\int_1^{+\infty}e^{-x^2}dx$ converge.

**b)** $\int_0^1 e^{-x^2}dx$ existe (fonction continue sur un segment) ; avec a), $I$ converge.

### Q16
> [!INDICATION]
> a) Étudier $\psi(x)=x-\ln(1+x)$ sur $]-1,+\infty[$ (dérivée, signe, minimum en 0). Alternative : concavité de $\ln$.

> [!INDICATION]
> b) i) Appliquer a) à $-u$ avec $u=t^2/n\in[0,1]$, puis passer à l'exponentielle et prendre la racine carrée. ii) Appliquer a) à $+u$, passer à l'exponentielle puis inverser.

> [!INDICATION]
> c) i) Majorer $\frac{1}{(1+t^2/n)^n}$ par $\frac{n^n}{t^{2n}}$ pour $t\ge1$ et conclure par comparaison avec $\int t^{-2n}$. ii) Élever i) à la puissance $2n$. iii) Élever ii) à la puissance $n$ et intégrer.

#### Solution

**a)** $\psi'(x)=\frac{x}{1+x}$ ; $\psi$ minimale en 0 avec $\psi(0)=0$ :

$$\boxed{\ln(1+x)\le x\quad (x>-1)}$$

**b) i)** $\ln(1-u)\le-u$ donne $1-u\le e^{-u}$, puis $\sqrt{1-u}\le e^{-u/2}$ :

$$\sqrt{1-\frac{t^2}{n}}\le\exp\!\left(-\frac{t^2}{2n}\right)$$

**ii)** $\ln(1+u)\le u$ donne $1+u\le e^{u}$ :

$$\exp\!\left(-\frac{t^2}{n}\right)\le\frac{1}{1+\frac{t^2}{n}}$$

**c) i)** Pour $t\ge1$ : $\frac{1}{(1+t^2/n)^n}\le\frac{n^n}{t^{2n}}$ ; $\int_1^{+\infty}t^{-2n}dt$ converge ($2n\ge2>1$) : $v_n$ converge.

**ii)** i) à la puissance $2n$ : $(1-t^2/n)^n\le e^{-t^2}$ sur $[0,\sqrt n]$, donc $u_n\le I_n$.

**iii)** ii) à la puissance $n$ : $e^{-t^2}\le(1+t^2/n)^{-n}$, donc $I_n\le\int_0^{\sqrt n}(1+t^2/n)^{-n}dt\le v_n$ :

$$\boxed{u_n\le I_n\le v_n}$$

> [!METHODE]
> La chaîne $u_n\le I_n\le v_n$ s'obtient en encadrant ponctuellement l'intégrande $e^{-t^2}$ sur $[0,\sqrt n]$, puis en intégrant : c'est plus sûr que d'encadrer les intégrales directement.

> [!PIEGE]
> En b) i), c'est $\sqrt{1-u}\le e^{-u/2}$ (et non $e^{-u}$) qu'il faut établir : élever ensuite à la puissance $2n$ redonne exactement $(1-t^2/n)^n\le e^{-t^2}$, ce qui sert en ii).

### Q17
> [!INDICATION]
> a) Dans $a_{2n+1}$, poser $t=\sqrt n\sin x$ : exprimer $\cos x\,dx$ et $\cos^{2n}x$ en fonction de $t$, et le nouveau domaine.

> [!INDICATION]
> b) Dans $v_n$, poser $t=\sqrt n\tan x$ : utiliser $1+\tan^2x=\frac{1}{\cos^2x}$ et $dt=\sqrt n\frac{dx}{\cos^2x}$ ; reconnaître une intégrale de Wallis.

> [!INDICATION]
> c) Écrire $u_n=\sqrt n\,a_{2n+1}$ et $v_n=\sqrt n\,a_{2n-2}$, utiliser l'équivalent $a_m\sim\sqrt{\pi/(2m)}$, faire tendre : $u_n\to\frac{\sqrt\pi}{2}$, $v_n\to\frac{\sqrt\pi}{2}$ ; conclure avec $u_n\le I_n\le v_n$ et $I_n\to I$.

#### Solution

**a)** $t=\sqrt n\sin x$ ⇒ $\cos x\,dx=\frac{dt}{\sqrt n}$, $\cos^{2n}x=(1-t^2/n)^n$, $t\in[0,\sqrt n]$ :

$$\boxed{u_n=\sqrt n\,a_{2n+1}}$$

**b)** $t=\sqrt n\tan x$ ⇒ $\frac{dt}{(1+t^2/n)^n}=\sqrt n\cos^{2n-2}x\,dx$, $x\in[0,\frac\pi2[$ :

$$\boxed{v_n=\sqrt n\,a_{2n-2}}$$

**c)** $I_n\to I$ (définition). $u_n=\sqrt n\,a_{2n+1}\sim\sqrt n\sqrt{\frac{\pi}{4n}}\to\frac{\sqrt\pi}{2}$ ; $v_n=\sqrt n\,a_{2n-2}\sim\sqrt n\sqrt{\frac{\pi}{4n}}\to\frac{\sqrt\pi}{2}$. Avec $u_n\le I_n\le v_n$ et les gendarmes :

$$\boxed{I=\int_0^{+\infty}e^{-x^2}dx=\frac{\sqrt\pi}{2}}$$

> [!PIEGE]
> Ne pas diviser l'encadrement par $\sqrt n$ avant de passer à la limite : c'est $u_n$ et $v_n$ directement qui tendent vers $\frac{\sqrt\pi}{2}$ (car $a_{2n+1}\sim\frac{1}{2}\sqrt{\frac{\pi}{n}}$).

> [!METHODE]
> Schéma classique du calcul de l'intégrale de Gauss : encadrer $e^{-t^2}$ par $(1-t^2/n)^n$ et $(1+t^2/n)^{-n}$ sur $[0,\sqrt n]$, reconnaître ces deux fonctions comme des changements de variable des intégrales de Wallis, et conclure par équivalents + gendarmes.

#### Compléments de cours — Exercice 3

**Convergence des intégrales généralisées.** Pour une fonction positive, comparaison avec une intégrale de référence convergente ($e^{-x}$, $1/x^{\alpha}$ avec $\alpha>1$). **Inégalité de la concavité.** $\ln(1+x)\le x$ sur $]-1,+\infty[$, d'où $\sqrt{1-u}\le e^{-u/2}$ et $e^{-u}\le\frac{1}{1+u}$ pour $u\ge0$. **Intégrales de Wallis.** $a_n=\int_0^{\pi/2}\cos^nx\,dx$, $a_n\sim\sqrt{\frac{\pi}{2n}}$ ; les changements de variable $t=\sqrt n\sin x$ et $t=\sqrt n\tan x$ transforment les intégrales « gaussiennes tronquées » en intégrales de Wallis : $u_n=\sqrt n\,a_{2n+1}$, $v_n=\sqrt n\,a_{2n-2}$. **Gendarmes.** Si $u_n\le I_n\le v_n$ avec $u_n,v_n\to L$ et $I_n\to I$, alors $I=L$.

## Exercice 4 — Jeu d'énigme à deux sources d'information

Cet exercice mêle dénombrement (Q18–Q19), probabilités conditionnelles simples (Q20) et lois binomiales (Q21–Q22), puis la formule de Bayes (Q23–Q24). **Rappel de cours** : probabilité uniforme sur les $36$ couples de dés ; pour $S=s$, il y a $\min(s-1,13-s)$ couples ; une partie de $I$ contenant $i_4$ s'écrit $\{i_4\}\cup J$ ; si un joueur tire uniformément parmi 8 informations dont $k$ « gagnantes », probabilité $k/8$ ; $n$ tirages indépendants de probabilité $p$ : loi binomiale $\mathcal{B}(n,p)$ ; probabilités totales et formule de Bayes $P(A\mid C)=\frac{P(A\cap C)}{P(C)}$.

### Q18
> [!INDICATION]
> Le couple de dés a 36 issues équiprobables ; l'événement $A$ est « la somme $S$ vaut au plus 6 ».

> [!INDICATION]
> Pour chaque somme $s\in\{2,\dots,6\}$, combien de couples $(i,j)$ réalisent $i+j=s$ ? Sommer.

#### Solution

$1+2+3+4+5=15$ couples sur 36 :

$$\boxed{P(A)=\frac{5}{12}}$$

$$\boxed{P(B)=\frac{7}{12}}$$

### Q19
> [!INDICATION]
> Une information est une partie de $I=\{i_1,i_2,i_3,i_4\}$ ; celles qui contiennent $i_4$ s'écrivent $\{i_4\}\cup J$ avec $J\subset\{i_1,i_2,i_3\}$.

> [!INDICATION]
> Compter selon le cardinal : $J$ peut avoir 0, 1, 2 ou 3 éléments ; sommer les $\binom{3}{c}$.

#### Solution

$\binom30+\binom31+\binom32+\binom33=1+3+3+1$ :

$$\boxed{8 \text{ informations contiennent } i_4}$$

### Q20
> [!INDICATION]
> Chaque joueur tire une information uniformément parmi les 8 de la source interrogée (tirage indépendant pour chaque joueur).

> [!INDICATION]
> $S_A$ contient $k$ informations avec $i_4$ sur ses 8 ; comme 8 au total contiennent $i_4$ (Q19), $S_B$ en contient $8-k$ sur ses 8.

#### Solution

$$\boxed{P(C_i)=\frac{k}{8}}$$

$$\boxed{P(C_i')=\frac{8-k}{8}}$$

### Q21
> [!INDICATION]
> « Exactement deux informations avec $i_4$ » parmi les trois joueurs : conditionnellement à la source, combien vaut la probabilité que le nombre de joueurs « gagnants » soit exactement 2 ?

> [!INDICATION]
> Loi binomiale $\mathcal{B}(3,k/8)$ si $S_A$ est interrogée, $\mathcal{B}(3,(8-k)/8)$ si c'est $S_B$ ; conclure par les probabilités totales avec $P(A)=5/12$, $P(B)=7/12$, et réduire.

#### Solution

$$P=\frac{5}{12}\binom32\left(\frac{k}{8}\right)^2\frac{8-k}{8}+\frac{7}{12}\binom32\left(\frac{8-k}{8}\right)^2\frac{k}{8}$$

$$\boxed{P=\frac{k(8-k)(28-k)}{1024}}$$

### Q22
> [!INDICATION]
> « Chacun des trois joueurs obtient $i_4$ » : les trois tirages doivent être gagnants ; indépendance conditionnelle à la source.

> [!INDICATION]
> $P=\frac{5}{12}(k/8)^3+\frac{7}{12}((8-k)/8)^3$ par les probabilités totales ; réduire au même dénominateur 6144.

#### Solution

$$\boxed{P=\frac{5k^3+7(8-k)^3}{6144}}$$

### Q23
> [!INDICATION]
> Formule de Bayes : $P(A\mid C)=\frac{P(A\cap C)}{P(C)}$ avec $C$ = « trois informations avec $i_4$ » ; $P(A\cap C)=\frac{5}{12}(k/8)^3$ et $P(C)$ est la question Q22.

#### Solution

$$\boxed{P(A\mid \text{trois } i_4)=\frac{5k^3}{5k^3+7(8-k)^3}}$$

> [!METHODE]
> Dès qu'on demande « sachant que l'événement observé a eu lieu, quelle source l'a produit », penser Bayes avec les probabilités a priori $P(A)$, $P(B)$.

### Q24
> [!INDICATION]
> Résoudre l'inégalité $\frac{5k^3}{5k^3+7(8-k)^3}\ge0{,}8$ pour $k\in\{0,\dots,8\}$ : la réécrire $\frac{k}{8-k}\ge\sqrt[3]{5{,}6}$ puis tester les valeurs entières (k=5 échoue, k=6 réussit).

#### Solution

$k=5$ : $\frac{625}{814}\approx0{,}77<0{,}8$ ; $k=6$ : $\frac{1080}{1136}\approx0{,}95\ge0{,}8$ ; $k=7,8$ conviennent :

$$\boxed{k\in\{6,7,8\}}$$

> [!METHODE]
> Pour une inégalité du type $\frac{5k^3}{5k^3+7(8-k)^3}\ge0{,}8$ avec $k$ entier dans un petit ensemble : la réécrire sous forme de rapport $\frac{k}{8-k}\ge\sqrt[3]{5{,}6}\approx1{,}78$, puis tester les valeurs entières (ou tester directement 0…8 à la calculatrice, comme le suggère l'énoncé).

#### Compléments de cours — Exercice 4

**Dénombrement au dés.** Somme de deux dés : $P(S=s)=\frac{s-1}{36}$ pour $2\le s\le7$, $\frac{13-s}{36}$ pour $8\le s\le12$ ; ici $P(S\le6)=\frac{15}{36}=\frac5{12}$. **Loi binomiale.** $n$ épreuves de Bernoulli indépendantes de probabilité $p$ : $P(X=k)=\binom nk p^k(1-p)^{n-k}$. **Probabilités totales et Bayes.** Si $(A_i)$ est un système complet : $P(C)=\sum P(A_i\cap C)$ et $P(A_i\mid C)=\frac{P(A_i\cap C)}{P(C)}$.

## Exercice 5 — Simulation de listes de 0 et 1

Dernière partie : loi de la longueur $n$ (Q25–Q26), loi binomiale conditionnelle (Q27), puis calcul de $P(S_k\mid T_k)$ par dérivation d'une série entière (Q28). **Rappel de cours** : série géométrique $\sum_{n\ge1}p^n=\frac{p}{1-p}$ pour $p\in\,]0,1[$ ; loi binomiale ; série entière $\sum x^n=\frac{1}{1-x}$ de rayon 1, dérivable terme à terme sur $]-1,1[$ avec $f^{(k)}(x)=\frac{k!}{(1-x)^{k+1}}$ ; $P(S_k\mid T_k)=\frac{P(S_k\cap T_k)}{P(T_k)}$ (et ici $S_k\subset T_k$).

### Q25
> [!INDICATION]
> $(P(X=n))_{n\ge1}$ est une distribution de probabilité : la somme des $a\,p^n$ vaut 1.

> [!INDICATION]
> $\sum_{n\ge1}p^n$ est une série géométrique de raison $p\in\,]0,1[$ et de premier terme $p$ : sommer, puis isoler $a$.

#### Solution

$$a\sum_{n\ge1}p^n=a\,\frac{p}{1-p}=1\implies \boxed{a=\frac{1-p}{p}}$$

### Q26
> [!INDICATION]
> $T_k$ = « la liste contient au moins $k$ valeurs » = « l'entier $n$ tiré vaut au moins $k$ ».

> [!INDICATION]
> $P(T_k)=\sum_{n\ge k}a\,p^n$ : série géométrique tronquée, premier terme $a\,p^k$, raison $p$ ; remplacer $a$ par $\frac{1-p}{p}$ (Q25).

#### Solution

$$P(T_k)=\sum_{n\ge k}a\,p^n=a\,\frac{p^k}{1-p}\implies \boxed{P(T_k)=p^{k-1}}$$

### Q27
> [!INDICATION]
> a) Sachant $L_j$, les $j$ valeurs sont des Bernoulli indépendantes de paramètre $\lambda$ : loi binomiale.

> [!INDICATION]
> Remarquer que $S_k\subset T_k$ (k fois la valeur 1 implique au moins k valeurs) : $S_k\cap T_k=S_k$.

> [!INDICATION]
> b) Formule des probabilités totales sur les $L_j$, $j\ge k$ ; remplacer $a$ par $\frac{1-p}{p}$, écrire $\binom jk=\frac{j(j-1)\cdots(j-k+1)}{k!}$ et factoriser $(\lambda p)^k$ pour faire apparaître la formule demandée.

#### Solution

**a)** $P(S_k\mid L_j)=\binom jk\lambda^k(1-\lambda)^{j-k}$.

**b)**

$$P(S_k\cap T_k)=\sum_{j\ge k}\binom jk\lambda^k(1-\lambda)^{j-k}a\,p^j=\frac{a(\lambda p)^k}{k!}\sum_{j\ge k}j(j-1)\cdots(j-k+1)(1-\lambda)^{j-k}p^{j-k}$$

### Q28
> [!INDICATION]
> a) Série géométrique : $f(x)=\sum_{n\ge0}x^n$, rayon 1.

> [!INDICATION]
> b) Énoncer le théorème de dérivation terme à terme d'une série entière sur $]-R,R[$. Poser $x=p(1-\lambda)$ et appliquer le résultat admis $f^{(k)}(x)=\frac{k!}{(1-x)^{k+1}}$ à la somme de Q27b ; diviser par $P(T_k)=p^{k-1}$.

#### Solution

**a)** $f(x)=\frac{1}{1-x}=\sum_{n\ge0}x^n$, rayon de convergence $R=1$.

**b)** Si $\sum a_nx^n$ a pour rayon $R$, sa somme est dérivable sur $]-R,R[$ et on dérive terme à terme (même rayon). Avec $x=p(1-\lambda)$ :

$$\sum_{j\ge k}j(j-1)\cdots(j-k+1)x^{j-k}=f^{(k)}(x)=\frac{k!}{(1-x)^{k+1}}$$

donc $P(S_k\cap T_k)=\frac{a(\lambda p)^k}{(1-p+p\lambda)^{k+1}}$, et :

$$\boxed{P(S_k\mid T_k)=\frac{(1-p)\,\lambda^k}{(1-p+p\lambda)^{k+1}}}$$

> [!PIEGE]
> Ne pas oublier de diviser par $P(T_k)=p^{k-1}$ (et non par 1) : c'est le conditionnement qui fait disparaître la dépendance en $p$ selon les puissances. Vérifier le résultat en sommant sur $k$ : on retrouve bien une distribution.

> [!METHODE]
> Pour sommer $\sum_{j\ge k}j(j-1)\cdots(j-k+1)\,x^{j-k}$, reconnaître la $k$-ième dérivée de $\sum x^j=\frac{1}{1-x}$ : c'est le ressort des séries entières « avec factorielle descendante ».

#### Compléments de cours — Exercice 5

**Loi géométrique décalée.** $P(X=n)=a\,p^n$ sur $\mathbb{N}^*$ avec $a=\frac{1-p}{p}$ ; $P(X\ge k)=p^{k-1}$. **Conditionnement.** Sachant $L_j$, les 1 suivent $\mathcal{B}(j,\lambda)$. **Séries entières.** $\frac{1}{1-x}=\sum x^n$ (rayon 1) ; dérivation terme à terme sur $]-1,1[$ ; $f^{(k)}(x)=\frac{k!}{(1-x)^{k+1}}$ ; d'où $\sum_{j\ge k}\binom jk x^{j-k}=\frac{1}{(1-x)^{k+1}}$. **Résultat final.** $P(S_k\mid T_k)=\frac{(1-p)\lambda^k}{(1-p+p\lambda)^{k+1}}$.

## Bilan

**Méthodes à retenir** :

- **Algèbre linéaire (exercice 1)** : vecteur propre par $A X=\lambda X$ ; $n$ valeurs propres distinctes en dimension $n$ ⇒ diagonalisable ; produit scalaire pondéré $\phi$ (attention au poids 2) ; orthogonalité de sous-espaces propres par la condition sur les coordonnées ; Gram-Schmidt avec $\phi$ ; projection sur $F$ parallèlement à $G$ : matrice colonne par colonne.
- **Suites récurrentes (exercice 2)** : étude de $f$ (dérivée, limites) ; point fixe unique par stricte monotonie ; $f$ décroissante ⇒ étudier $g=f\circ f$ croissante et le signe de $h=g-\mathrm{id}$ ; $u_{2n+2}-u_{2n}=h(u_{2n})$ ; invariance des intervalles $[0,\beta]$ et $[\beta',3]$ par $g$ ; limites possibles = racines de $h$ ; convergence de $(u_n)$ ⟺ mêmes limites pour paires et impaires.
- **Intégrale de Gauss (exercice 3)** : convergence par comparaison ; $\ln(1+x)\le x$ ⇒ $\sqrt{1-u}\le e^{-u/2}$ et $e^{-u}\le\frac{1}{1+u}$ ; encadrement $u_n\le I_n\le v_n$ ; changements de variable $t=\sqrt n\sin x$, $t=\sqrt n\tan x$ ⇒ $u_n=\sqrt n\,a_{2n+1}$, $v_n=\sqrt n\,a_{2n-2}$ ; Wallis $a_n\sim\sqrt{\pi/(2n)}$ ; gendarmes ⇒ $I=\frac{\sqrt\pi}{2}$.
- **Probabilités discrètes (exercices 4 et 5)** : dénombrement uniforme (36 couples de dés, 16 parties de $I$) ; loi binomiale pour les tirages indépendants ; probabilités totales ; Bayes pour remonter à la source ; loi géométrique $P(n)\propto p^n$, $P(T_k)=p^{k-1}$ ; dérivation terme à terme d'une série entière pour sommer $\sum j\cdots(j-k+1)x^{j-k}$.

**Pré-requis à revoir** : diagonalisation et réduction des endomorphismes, produits scalaires et procédé de Gram-Schmidt, projections ; études de fonctions et TVI, suites récurrentes $u_{n+1}=f(u_n)$ et suites extraites ; intégrales généralisées, changements de variable, intégrales de Wallis, équivalents et gendarmes ; dénombrement, lois usuelles (géométrique, binomiale), probabilités conditionnelles et Bayes ; séries entières et dérivation terme à terme.

**Questions classiques transposables à d'autres sujets** : Q1–Q2 (matrice paramétrée, vecteur propre imposé), Q5 (Gram-Schmidt avec produit scalaire exotique), Q6c (matrice d'une projection), Q7–Q8 (point fixe, factorisation de $f\circ f-\mathrm{id}$), Q11–Q14 (suites extraites d'une récurrence avec $f$ décroissante), Q16–Q17 (encadrement de $e^{-x^2}$ et intégrale de Gauss), Q18 (somme de deux dés), Q23–Q24 (Bayes avec test numérique), Q28 (sommation par dérivation de série entière).

**Limites** : quelques formules de l'énoncé ont été reconstruites après perte de symboles à l'extraction textuelle (elles sont cohérentes avec les questions lisibles et détaillées dans la revue) ; aucune question n'est restée sans réponse.
