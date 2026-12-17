# CCINP MP — Maths 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Mathématiques 2 du concours CCINP, filière MP, session 2018 (jeudi 3 mai 2018, 8 h – 12 h, **calculatrices interdites**). Le sujet comporte **deux exercices et un problème, tous indépendants, soit 23 questions** :

- **Exercice I (Q1–Q3)** : produit scalaire usuel sur $E=C([-1,1],\mathbb{R})$, base orthonormée de $F=\operatorname{vect}\{u,v\}$ ($u:t\mapsto 1$, $v:t\mapsto t$), projeté orthogonal de $w:t\mapsto e^t$, et minimum quadratique $\inf_{(a,b)\in\mathbb{R}^2}\int_{-1}^1(e^t-(a+bt))^2\,\mathrm{d}t$ ;
- **Exercice II (Q4–Q6)** : approximation de la loi binomiale par la loi de Poisson, appliquée au nombre de candidats convoqués le jour de leur anniversaire ;
- **Problème (Q7–Q23)** : réduction de matrices par blocs $\begin{pmatrix}aA&bA\\cA&dA\end{pmatrix}\in M_{2n}(\mathbb{R})$ — caractérisation de la diagonalisabilité par un polynôme scindé à racines simples, deux exemples ($V=\begin{pmatrix}4&2\\-3&-1\end{pmatrix}$ diagonalisable, $E=\begin{pmatrix}3&-2\\2&-1\end{pmatrix}$ trigonalisable), conditions de diagonalisabilité/trigonalisabilité, puis applications (sous-espaces stables, diagonalisation $4\times4$, système différentiel, exponentielle de matrice).

**Difficulté et gestion du temps** : 4 h pour 23 questions, soit environ 10 minutes par question en moyenne. Les exercices I et II sont rapides et indépendants du reste : les commencer rapporte des points sûrs (Q1–Q3 et Q4–Q6 sont très abordables). Dans le problème, Q7–Q8 sont des questions de cours (lemme des noyaux) à ne pas manquer ; Q9–Q10 sont du calcul direct ; Q15–Q16 et Q20–Q23 demandent plus de soin. **Questions abordables à ne pas laisser passer** : Q1, Q2, Q4, Q5, Q6, Q7, Q8, Q9, Q13, Q18, Q19.

**Notions mobilisées** : produit scalaire, projection orthogonale, Pythagore ; lois binomiale et de Poisson ; lemme des noyaux, polynômes annulateurs, similitude ; calcul par blocs (produits de Kronecker implicites) ; systèmes différentiels linéaires et exponentielle de matrice.

**Limite de la source** : le sujet a été extrait en texte brut ; quelques glyphes (flèches $\mapsto$, signes $\in$) sont illisibles dans l'extraction et ont été restitués par le contexte. Il n'y a aucune figure dans ce sujet : toutes les matrices et formules sont lisibles, aucune valeur n'a été inventée.

## Exercice I — Produit scalaire sur $C([-1,1],\mathbb{R})$

**Rappel de cours.** Un produit scalaire sur un $\mathbb{R}$-espace vectoriel $E$ est une forme bilinéaire symétrique définie positive. Sur $E=C([-1,1],\mathbb{R})$, la forme $(f\,|\,g)=\int_{-1}^1 f(t)g(t)\,\mathrm{d}t$ convient : le seul point à justifier est le caractère défini, qui vient de la continuité de $f$ (une fonction continue positive d'intégrale nulle est nulle). **Gram-Schmidt** : à partir d'une base $(u,v)$ de $F$, on orthonormalise. **Projection orthogonale** : si $(e_1,\dots,e_p)$ est une base orthonormée de $F$, alors $p_F(w)=\sum_i (w\,|\,e_i)e_i$, et le théorème de **Pythagore** donne $\|w\|^2=\|p_F(w)\|^2+\|w-p_F(w)\|^2$ ; le minimum de $\|w-v\|$ sur $v\in F$ est la distance $\|w-p_F(w)\|$ à $F$.

### Q1
> [!INDICATION]
> Quatre propriétés à vérifier : bilinéarité, symétrie, positivité, caractère défini.
>
> [!INDICATION]
> Pour le caractère défini : si l'intégrale d'une fonction continue et positive sur $[-1,1]$ est nulle, que vaut la fonction en chaque point ?

#### Solution
Posons $(f\,|\,g)=\int_{-1}^1 f(t)g(t)\,\mathrm{d}t$. Par linéarité de l'intégrale, la forme est **linéaire en chaque argument** ; elle est **symétrique** car $f(t)g(t)=g(t)f(t)$ ; elle est **positive** car $(f\,|\,f)=\int_{-1}^1 f(t)^2\,\mathrm{d}t\ge 0$. Reste le caractère **défini** : si $(f\,|\,f)=0$, alors $t\mapsto f(t)^2$ est continue, positive, d'intégrale nulle sur le segment $[-1,1]$, donc nulle en tout point (lemme classique : une fonction continue positive d'intégrale nulle est nulle), d'où $f(t)=0$ pour tout $t$, i.e. $f=0$.

C'est donc un **produit scalaire** sur $E$.

> [!METHODE]
> Pour montrer qu'une intégrale définit un produit scalaire sur un espace de fonctions continues, le seul argument non trivial est toujours le caractère défini, traité par continuité + positivité.

### Q2
> [!INDICATION]
> Calculer $(u\,|\,u)$, $(u\,|\,v)$, $(v\,|\,v)$ : l'un de ces trois produits scalaires est nul, que peut-on en déduire ?
>
> [!INDICATION]
> Normaliser chaque vecteur (Gram-Schmidt dégénère ici en une simple normalisation).

#### Solution
On a :

$$(u\,|\,u)=\int_{-1}^1 \mathrm{d}t=2$$

$$(u\,|\,v)=\int_{-1}^1 t\,\mathrm{d}t=0$$

$$(v\,|\,v)=\int_{-1}^1 t^2\,\mathrm{d}t=\frac{2}{3}$$

La famille $(u,v)$ est **orthogonale** (l'intégrande $t$ est impaire sur un segment symétrique). Il suffit de normaliser :

$$e_1=\frac{u}{\sqrt{(u\,|\,u)}}=\frac{1}{\sqrt{2}}\,u$$

$$e_2=\frac{v}{\sqrt{(v\,|\,v)}}=\sqrt{\frac{3}{2}}\,v$$

$$\boxed{\Bigl(t\mapsto\frac{1}{\sqrt{2}},\; t\mapsto\sqrt{\frac{3}{2}}\,t\Bigr)\text{ est une base orthonormée de }F}$$

> [!PIEGE]
> Ne pas oublier la racine carrée dans la normalisation : $\|v\|=\sqrt{2/3}$, donc $e_2=v/\sqrt{2/3}=\sqrt{3/2}\,v$.

### Q3
> [!INDICATION]
> Exprimer le projeté orthogonal $p_F(w)$ avec la base orthogonale $(u,v)$ de Q2 (pas besoin de la rendre orthonormée).
>
> [!INDICATION]
> Calculer $(w\,|\,u)$ et $(w\,|\,v)$ (intégration par parties ou primitive directe pour le second).
>
> [!INDICATION]
> Pour le minimum : penser au théorème de Pythagore, le minimum de $\|w-v\|^2$ sur $v\in F$ vaut $\|w\|^2-\|p_F(w)\|^2$.

#### Solution
Le projeté orthogonal de $w$ sur $F$ est :

$$p_F(w)=\frac{(w\,|\,u)}{(u\,|\,u)}\,u+\frac{(w\,|\,v)}{(v\,|\,v)}\,v$$

avec :

$$(w\,|\,u)=\int_{-1}^1 e^t\,\mathrm{d}t=e-e^{-1}=2\sinh 1$$

$$(w\,|\,v)=\int_{-1}^1 t\,e^t\,\mathrm{d}t=\Bigl[e^t(t-1)\Bigr]_{-1}^{1}=2e^{-1}$$

Donc :

$$\boxed{p_F(w)(t)=\frac{2\sinh 1}{2}\cdot 1+\frac{2e^{-1}}{2/3}\,t=\sinh(1)+\frac{3}{e}\,t}$$

Le minimum demandé est atteint en $(a,b)=(\sinh 1,\,3/e)$. Par Pythagore ($w-p_F(w)\perp F$) :

$$\inf_{(a,b)\in\mathbb{R}^2}\int_{-1}^1\bigl(e^t-(a+bt)\bigr)^2\,\mathrm{d}t=\|w-p_F(w)\|^2=\|w\|^2-\|p_F(w)\|^2$$

avec :

$$\|w\|^2=\int_{-1}^1 e^{2t}\,\mathrm{d}t=\frac{e^2-e^{-2}}{2}=\sinh 2$$

$$\|p_F(w)\|^2=\frac{(w\,|\,u)^2}{(u\,|\,u)}+\frac{(w\,|\,v)^2}{(v\,|\,v)}=\frac{(2\sinh 1)^2}{2}+\frac{(2e^{-1})^2}{2/3}=2\sinh^2 1+\frac{6}{e^2}$$

D'où $\inf=\sinh 2-2\sinh^2 1-\frac{6}{e^2}$, et comme $\sinh 2-2\sinh^2 1=2\sinh 1(\cosh 1-\sinh 1)=2\sinh 1\,e^{-1}=1-e^{-2}$ :

$$\boxed{\inf_{(a,b)\in\mathbb{R}^2}\int_{-1}^1\bigl(e^t-(a+bt)\bigr)^2\,\mathrm{d}t=1-\frac{7}{e^2}\approx 0{,}0527}$$

> [!METHODE]
> Minimum quadratique sur un sous-espace : c'est un carré de distance, toujours traité par Pythagore — jamais en développant le trinôme en $a,b$ (trop long).

## Exercice II — Approximation de la loi binomiale par une loi de Poisson

**Rappel de cours.** Si $X\sim\mathcal{B}(n,p)$, alors $P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}$. La loi de Poisson $\mathcal{P}(\lambda)$ a pour probabilités $P(Y=k)=e^{-\lambda}\frac{\lambda^k}{k!}$. Si $p=\lambda/n$ avec $\lambda$ fixé, on reconnaît dans $P(X_n=k)$ le produit d'un terme $\binom{n}{k}p^k$ et d'un terme $(1-p)^{n-k}$ qu'il faut mettre en forme pour faire apparaître $e^{-\lambda}$.

### Q4
> [!INDICATION]
> Écrire $\binom{n}{k}(\frac{\lambda}{n})^k$ sous forme de produit de $k$ fractions $\frac{n-j}{n}$ fois $\frac{\lambda^k}{k!}$.
>
> [!INDICATION]
> Mettre $(1-\frac{\lambda}{n})^{n-k}$ sous la forme $(1-\frac{\lambda}{n})^n\times(1-\frac{\lambda}{n})^{-k}$ et passer à la limite ($k$ est fixé).

#### Solution
Pour $k\ge 1$ fixé, $0<\lambda<1$ :

$$\binom{n}{k}\Bigl(\frac{\lambda}{n}\Bigr)^k\Bigl(1-\frac{\lambda}{n}\Bigr)^{n-k}=\frac{n(n-1)\cdots(n-k+1)}{n^k}\cdot\frac{\lambda^k}{k!}\cdot\Bigl(1-\frac{\lambda}{n}\Bigr)^n\cdot\Bigl(1-\frac{\lambda}{n}\Bigr)^{-k}$$

Chaque facteur a une limite :

$$\frac{n(n-1)\cdots(n-k+1)}{n^k}=\prod_{j=0}^{k-1}\Bigl(1-\frac{j}{n}\Bigr)\xrightarrow[n\to+\infty]{}1$$

$$\Bigl(1-\frac{\lambda}{n}\Bigr)^n\xrightarrow[n\to+\infty]{}e^{-\lambda}$$

$$\Bigl(1-\frac{\lambda}{n}\Bigr)^{-k}\xrightarrow[n\to+\infty]{}1$$

Donc :

$$\boxed{\lim_{n\to+\infty}\binom{n}{k}\Bigl(\frac{\lambda}{n}\Bigr)^k\Bigl(1-\frac{\lambda}{n}\Bigr)^{n-k}=\frac{\lambda^k e^{-\lambda}}{k!}}$$

Avec $p=\lambda/n$, $P(X_n=k)=\binom{n}{k}p^k(1-p)^{n-k}$ tend vers $\dfrac{\lambda^k e^{-\lambda}}{k!}=P(Y=k)$ où $Y\sim\mathcal{P}(\lambda)$ : c'est l'approximation poissonienne.

> [!PIEGE]
> L'exposant est $n-k$, pas $n$ : il faut isoler le facteur $(1-\frac{\lambda}{n})^{-k}$, qui tend vers 1, avant d'utiliser la limite classique $(1-\frac{\lambda}{n})^n\to e^{-\lambda}$.

### Q5
> [!INDICATION]
> Pour un candidat fixé, quelle est la probabilité que sa date de naissance soit le jour de la convocation ? Les candidats sont indépendants.
>
> [!INDICATION]
> Reconnaître une loi binomiale ; l'espérance vaut $np$.

#### Solution
Pour chaque candidat, la date de naissance est uniformément répartie sur les 365 jours de 1998, donc la probabilité d'être convoqué le jour de son anniversaire (c'est-à-dire que le jour de la convocation tombe un jour anniversaire) est $\frac{1}{365}$, indépendamment des autres candidats. Ainsi $X_n$ compte le nombre de succès de $n$ épreuves de Bernoulli indépendantes de probabilité $\frac{1}{365}$ :

$$\boxed{X_n\sim\mathcal{B}\Bigl(n,\frac{1}{365}\Bigr)}$$

$$\boxed{\mathbb{E}[X_n]=n\times\frac{1}{365}=\frac{n}{365}}$$

### Q6
> [!INDICATION]
> Vérifier les trois conditions de validité de l'approximation de Q4 avec $n=219$, $p=\frac{1}{365}$ ; calculer $\lambda=np$.
>
> [!INDICATION]
> Appliquer la formule de Poisson pour $k=2$ et utiliser $e^{-0{,}6}\approx 0{,}55$.

#### Solution
Pour $n=219$ et $p=\frac{1}{365}$ : $n\ge 50$, $p\le 0{,}01$, et $\lambda=np=\frac{219}{365}=0{,}6<10$. L'approximation de Q4 s'applique :

$$P(X_{219}=2)\approx e^{-0{,}6}\,\frac{0{,}6^2}{2!}$$

Avec $e^{-0{,}6}\approx 0{,}55$ :

$$\boxed{P(X_{219}=2)\approx 0{,}55\times\frac{0{,}36}{2}=0{,}55\times 0{,}18=0{,}099}$$

## Problème — Réduction de matrices par blocs

**Rappel de cours.** Lemme des noyaux : si $P_1,\dots,P_r$ sont des polynômes deux à deux premiers entre eux et si $(P_1\cdots P_r)(u)=0$, alors $\ker(P_1\cdots P_r)(u)=\bigoplus_i\ker P_i(u)$. En particulier, si $Q=\prod(X-\mu_i)$ avec les $\mu_i$ distincts annule $u$, alors $\mathbb{R}^n$ est somme directe des $\ker(u-\mu_i\,\mathrm{id})$, ce qui caractérise la diagonalisabilité. Produit par blocs : $\begin{pmatrix}A&B\\C&D\end{pmatrix}\begin{pmatrix}A'&B'\\C'&D'\end{pmatrix}=\begin{pmatrix}AA'+BC'&AB'+BD'\\CA'+DC'&CB'+DD'\end{pmatrix}$. Une matrice par blocs $\begin{pmatrix}aA&bA\\cA&dA\end{pmatrix}$ s'écrit $V\otimes A$ (produit de Kronecker), et la similitude $V=PDP^{-1}$ passe aux blocs via $P\otimes I_n$. Déterminant triangulaire par blocs : $\det\begin{pmatrix}A&B\\0&C\end{pmatrix}=\det A\cdot\det C$. Polynôme d'une matrice bloc triangulaire avec blocs diagonaux égaux : $\begin{pmatrix}A&B\\0&A\end{pmatrix}^k=\begin{pmatrix}A^k&kA^{k-1}B\\0&A^k\end{pmatrix}$ dès que $A$ et $B$ commutent.

### Q7
> [!INDICATION]
> Traduire « $u$ diagonalisable » en décomposition de $\mathbb{R}^n$ en somme directe de sous-espaces propres.
>
> [!INDICATION]
> Évaluer $P(u)$ sur un vecteur propre : les facteurs $u-\lambda_j\,\mathrm{id}$ commutent, l'un d'eux annule le vecteur.

#### Solution
$u$ diagonalisable de valeurs propres distinctes $\lambda_1,\dots,\lambda_p$ ($p\ge 1$) signifie :

$$\mathbb{R}^n=\bigoplus_{i=1}^p\ker(u-\lambda_i\,\mathrm{id})$$

Soit $P=\prod_{i=1}^p(X-\lambda_i)$. Les endomorphismes $u-\lambda_j\,\mathrm{id}$ commutent deux à deux. Pour $x\in\ker(u-\lambda_i\,\mathrm{id})$, le facteur d'indice $i$ annule $x$, donc :

$$P(u)(x)=\prod_{j=1}^p(u-\lambda_j\,\mathrm{id})(x)=0$$

Ceci vaut sur chaque somme directe, d'où $P(u)=0$ : **$P$ est un polynôme annulateur de $u$**.

### Q8
> [!INDICATION]
> Appliquer le lemme des noyaux aux polynômes $X-\mu_i$ (deux à deux premiers entre eux car les $\mu_i$ sont distincts).
>
> [!INDICATION]
> Sur chaque noyau, que vaut la restriction de $u$ ? Et pour le spectre : évaluer $Q(u)$ sur un vecteur propre.

#### Solution
$Q=\prod_{i=1}^r(X-\mu_i)$ avec les $\mu_i$ distincts deux à deux, donc les polynômes $X-\mu_i$ sont deux à deux premiers entre eux. Le **lemme des noyaux** appliqué à $Q(u)=0$ donne :

$$\mathbb{R}^n=\bigoplus_{i=1}^r\ker(u-\mu_i\,\mathrm{id})$$

Sur chaque $\ker(u-\mu_i\,\mathrm{id})$, $u$ induit $\mu_i\,\mathrm{id}$ : en réunissant des bases de ces sous-espaces, on obtient une base de vecteurs propres de $u$, donc **$u$ est diagonalisable sur $\mathbb{R}$**. De plus, si $\lambda$ est une valeur propre de $u$ et $x\neq 0$ un vecteur propre associé, $0=Q(u)(x)=Q(\lambda)x$, donc $Q(\lambda)=0$ :

$$\boxed{\operatorname{Sp}(u)\subset\{\mu_1,\dots,\mu_r\}}$$

> [!METHODE]
> « Polynôme scindé à racines simples qui annule » ⇔ « diagonalisable » : c'est le critère fondamental de diagonalisabilité, obtenu ici par le lemme des noyaux (Q7–Q8).

### Q9
> [!INDICATION]
> Calculer le polynôme caractéristique de $V$ ; s'il est scindé à racines simples, conclure.
>
> [!INDICATION]
> Déterminer un vecteur propre par valeur propre, puis assembler $P$ et calculer $P^{-1}$ (det $P=1$ ici).

#### Solution
$V=\begin{pmatrix}4&2\\-3&-1\end{pmatrix}$ :

$$\chi_V(X)=\det(XI_2-V)=\det\begin{pmatrix}X-4&-2\\3&X+1\end{pmatrix}=X^2-3X+2=(X-1)(X-2)$$

Scindé à racines simples, donc **$V$ est diagonalisable sur $\mathbb{R}$**. Espaces propres :

- $\ker(V-I)$ : $3x+2y=0$, engendré par $\begin{pmatrix}2\\-3\end{pmatrix}$ ;
- $\ker(V-2I)$ : $x+y=0$, engendré par $\begin{pmatrix}1\\-1\end{pmatrix}$.

Avec $P=\begin{pmatrix}2&1\\-3&-1\end{pmatrix}$, $\det P=-2+3=1$, donc $P^{-1}=\begin{pmatrix}-1&-1\\3&2\end{pmatrix}$ :

$$\boxed{V=PDP^{-1}\quad\text{avec}\quad P=\begin{pmatrix}2&1\\-3&-1\end{pmatrix},\quad P^{-1}=\begin{pmatrix}-1&-1\\3&2\end{pmatrix},\quad D=\begin{pmatrix}1&0\\0&2\end{pmatrix}}$$

### Q10
> [!INDICATION]
> Voir $Q$ comme la matrice de passage $P$ « dilatée » par $I_n$ ; montrer l'inversibilité en exhibant l'inverse par blocs (produit $P^{-1}$ dilatée).
>
> [!INDICATION]
> Calculer $Q^{-1}MQ$ par blocs, comme un produit de matrices $2\times2$ à coefficients dans $M_n(\mathbb{R})$.

#### Solution
Avec $(\alpha,\beta,\gamma,\delta)=(2,1,-3,-1)$ :

$$Q=\begin{pmatrix}2I_n&I_n\\-3I_n&-I_n\end{pmatrix}$$

Le produit par blocs avec $Q'=\begin{pmatrix}-I_n&-I_n\\3I_n&2I_n\end{pmatrix}$ donne $QQ'=\begin{pmatrix}I_n&0\\0&I_n\end{pmatrix}$ (c'est $P\,P^{-1}=I_2$ « dilatée »), donc **$Q$ est inversible** et :

$$Q^{-1}=\begin{pmatrix}-I_n&-I_n\\3I_n&2I_n\end{pmatrix}$$

Posons $M=\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}=V\otimes A$. Par blocs :

$$MQ=\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}\begin{pmatrix}2I_n&I_n\\-3I_n&-I_n\end{pmatrix}=\begin{pmatrix}2A&2A\\-3A&-2A\end{pmatrix}$$

$$Q^{-1}MQ=\begin{pmatrix}-I_n&-I_n\\3I_n&2I_n\end{pmatrix}\begin{pmatrix}2A&2A\\-3A&-2A\end{pmatrix}=\begin{pmatrix}A&0\\0&2A\end{pmatrix}$$

$$\boxed{Q^{-1}\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}Q=\begin{pmatrix}A&0\\0&2A\end{pmatrix}=B}$$

> [!METHODE]
> Une matrice par blocs $\begin{pmatrix}aA&bA\\cA&dA\end{pmatrix}=V\otimes A$ se diagonalise « par blocs » : $P\otimes I_n$ la conjugue en $D\otimes A$. C'est le ressort de tout le problème.

### Q11
> [!INDICATION]
> Calculer le produit par blocs demandé : $R^{-1}AR=\Delta$ par hypothèse.
>
> [!INDICATION]
> Conclure en composant les similitudes de Q10 et de la question.

#### Solution
Si $A=R\Delta R^{-1}$ avec $\Delta$ diagonale :

$$\begin{pmatrix}R^{-1}&0\\0&R^{-1}\end{pmatrix}B\begin{pmatrix}R&0\\0&R\end{pmatrix}=\begin{pmatrix}R^{-1}AR&0\\0&2R^{-1}AR\end{pmatrix}=\begin{pmatrix}\Delta&0\\0&2\Delta\end{pmatrix}$$

D'après Q10, $M=QBQ^{-1}$ ; donc $M$ est semblable, via $Q\begin{pmatrix}R&0\\0&R\end{pmatrix}$ (inversible), à la matrice diagonale $\begin{pmatrix}\Delta&0\\0&2\Delta\end{pmatrix}$ : **elle est diagonalisable sur $\mathbb{R}$**.

### Q12
> [!INDICATION]
> Si $M$ est diagonalisable, Q7–Q8 fournissent un polynôme $T$ scindé à racines simples annulant $M$. Exprimer $T(M)$ grâce à la similitude de Q10.
>
> [!INDICATION]
> $T$ d'une matrice diagonale par blocs se lit bloc par bloc : $T(M)=Q\,\mathrm{diag}(T(A),T(2A))\,Q^{-1}$.

#### Solution
Si $M=\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}$ est diagonalisable, il existe (Q7–Q8) un polynôme $T$ scindé sur $\mathbb{R}$ à racines simples tel que $T(M)=0$. D'après Q10, $M=QBQ^{-1}$ avec $B=\begin{pmatrix}A&0\\0&2A\end{pmatrix}$, donc :

$$T(M)=Q\,T(B)\,Q^{-1}=Q\begin{pmatrix}T(A)&0\\0&T(2A)\end{pmatrix}Q^{-1}$$

Comme $Q$ est inversible, $T(M)=0$ équivaut à $T(A)=0$ et $T(2A)=0$. En particulier :

$$\boxed{T(A)=0_n}$$

Réciproquement, si $A$ est diagonalisable, Q11 montre que $M$ l'est. **Condition nécessaire et suffisante :**

$$\boxed{\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}\text{ diagonalisable sur }\mathbb{R}\iff A\text{ diagonalisable sur }\mathbb{R}}$$

> [!PIEGE]
> Ne pas conclure directement « $T(M)=0$ donc $T(A)=0$ » sans passer par la similitude : c'est la conjugaison par $Q$ (Q10) qui permet de lire $T(A)$ dans un bloc.

### Q13
> [!INDICATION]
> Polynôme caractéristique de $E$ : s'il est scindé, $E$ est trigonalisable. Quelle est sa valeur propre double ?
>
> [!INDICATION]
> Chercher une base $(v_1,v_2)$ telle que $Ev_1=v_1$ et $Ev_2=v_2-2v_1$ (forme de Jordan donnée par l'énoncé) : résoudre $(E-I)v_1=0$ puis $(E-I)v_2=-2v_1$.

#### Solution
$E=\begin{pmatrix}3&-2\\2&-1\end{pmatrix}$ :

$$\chi_E(X)=X^2-(\operatorname{tr}E)X+\det E=X^2-2X+1=(X-1)^2$$

Scindé sur $\mathbb{R}$, donc **$E$ est trigonalisable sur $\mathbb{R}$**. On cherche $P$ inversible telle que $E=P\begin{pmatrix}1&-2\\0&1\end{pmatrix}P^{-1}$, c'est-à-dire une base $(v_1,v_2)$ avec $Ev_1=v_1$ et $Ev_2=v_2-2v_1$, soit $(E-I)v_1=0$ et $(E-I)v_2=-2v_1$.

$E-I=\begin{pmatrix}2&-2\\2&-2\end{pmatrix}$ : on prend $v_1=\begin{pmatrix}1\\1\end{pmatrix}$, puis $(E-I)v_2=-2v_1$ s'écrit $2x-2y=-2$, par exemple $v_2=\begin{pmatrix}0\\1\end{pmatrix}$. Ainsi :

$$P=\begin{pmatrix}1&0\\1&1\end{pmatrix},\qquad \det P=1,\qquad P^{-1}=\begin{pmatrix}1&0\\-1&1\end{pmatrix}$$

$$\boxed{E=P\begin{pmatrix}1&-2\\0&1\end{pmatrix}P^{-1}\quad\text{avec}\quad P=\begin{pmatrix}1&0\\1&1\end{pmatrix},\ P^{-1}=\begin{pmatrix}1&0\\-1&1\end{pmatrix}}$$

### Q14
> [!INDICATION]
> Écrire $F=\begin{pmatrix}3A&-2A\\2A&-A\end{pmatrix}$ comme $E\otimes A$ et reprendre la matrice de passage de Q13, dilatée : $Q=P\otimes I_n$.

#### Solution
$F=\begin{pmatrix}3A&-2A\\2A&-A\end{pmatrix}=E\otimes A$. Avec $Q=\begin{pmatrix}I_n&0\\I_n&I_n\end{pmatrix}$ (matrice de passage de Q13 « par blocs »), $Q^{-1}=\begin{pmatrix}I_n&0\\-I_n&I_n\end{pmatrix}$, le produit par blocs donne :

$$Q^{-1}FQ=\begin{pmatrix}I_n&0\\-I_n&I_n\end{pmatrix}\begin{pmatrix}3A&-2A\\2A&-A\end{pmatrix}\begin{pmatrix}I_n&0\\I_n&I_n\end{pmatrix}=\begin{pmatrix}A&-2A\\0&A\end{pmatrix}$$

$$\boxed{Q^{-1}\begin{pmatrix}3A&-2A\\2A&-A\end{pmatrix}Q=\begin{pmatrix}A&-2A\\0&A\end{pmatrix}}$$

### Q15
> [!INDICATION]
> Utiliser la similitude de Q14 : $U(F)=0$ équivaut à $U(G)=0$ pour $G=\begin{pmatrix}A&-2A\\0&A\end{pmatrix}$.
>
> [!INDICATION]
> Calculer $G^k$ par récurrence (les blocs commutent), puis sommer avec les coefficients de $U$ ; reconnaître $U'(A)$.

#### Solution
D'après Q14, $F$ est semblable à $G=\begin{pmatrix}A&-2A\\0&A\end{pmatrix}$, donc $U(F)=0$ équivaut à $U(G)=0$. Par récurrence, comme $A$ et $-2A$ commutent :

$$G^k=\begin{pmatrix}A^k&-2kA^k\\0&A^k\end{pmatrix}$$

donc, si $U=\sum_k u_k X^k$ :

$$U(G)=\begin{pmatrix}\sum_k u_k A^k&-2\sum_k k\,u_k A^k\\0&\sum_k u_k A^k\end{pmatrix}=\begin{pmatrix}U(A)&-2AU'(A)\\0&U(A)\end{pmatrix}$$

(car $\sum_k k\,u_k A^k=A\,U'(A)$). Comme $U(F)=Q\,U(G)\,Q^{-1}=0$ et $Q$ inversible, $U(G)=0$ :

$$\boxed{\begin{pmatrix}U(A)&-2AU'(A)\\0&U(A)\end{pmatrix}=0_{2n}}$$

> [!METHODE]
> Sur un bloc de Jordan $\begin{pmatrix}A&B\\0&A\end{pmatrix}$ avec $AB=BA$, on a $U\begin{pmatrix}A&B\\0&A\end{pmatrix}=\begin{pmatrix}U(A)&BU'(A)\\0&U(A)\end{pmatrix}$ : la dérivée du polynôme apparaît toujours dans le bloc supérieur.

### Q16
> [!INDICATION]
> De Q15, on a $U(A)=0$ et $AU'(A)=0$. Comme $U$ est à racines simples, que vaut $\gcd(U,U')$ ? Penser à Bézout.
>
> [!INDICATION]
> Bézout donne $SU+TU'=1$ ; évaluer en $A$ pour montrer que $U'(A)$ est inversible, puis conclure sur $A$.

#### Solution
D'après Q15 : $U(A)=0$ et $AU'(A)=0$. Le polynôme $U$ étant scindé à racines simples, $U$ et $U'$ sont premiers entre eux : il existe des polynômes $S,T$ tels que $SU+TU'=1$. En évaluant en $A$ et comme $U(A)=0$ :

$$T(A)U'(A)=I_n$$

Ainsi $U'(A)$ est **inversible**, et $AU'(A)=0$ entraîne $A=0_n$. Le polynôme minimal $\pi_A$ divise alors $X$ ; comme $A=0_n$ :

$$\boxed{\pi_A=X\quad\text{et}\quad A=0_n}$$

> [!PIEGE]
> L'astuce est de faire apparaître l'inversibilité de $U'(A)$ via Bézout (et non de diviser par $U'(A)$). C'est le caractère « racines simples » de $U$ qui rend $U\wedge U'=1$.

### Q17
> [!INDICATION]
> Si $F$ est diagonalisable, appliquer Q7–Q8 pour obtenir un polynôme $U$ scindé à racines simples annulant $F$, puis Q15–Q16.
>
> [!INDICATION]
> Réciproquement, que vaut $F$ si $A=0$ ?

#### Solution
- Si $F=\begin{pmatrix}3A&-2A\\2A&-A\end{pmatrix}$ est diagonalisable, soit $U$ un polynôme scindé à racines simples annulateur de $F$ (Q7–Q8). Q15–Q16 donnent alors $A=0_n$.
- Réciproquement, si $A=0_n$, alors $F=0_{2n}$, qui est diagonalisable.

$$\boxed{\begin{pmatrix}3A&-2A\\2A&-A\end{pmatrix}\text{ diagonalisable sur }\mathbb{R}\iff A=0_n}$$

### Q18
> [!INDICATION]
> $F$ est semblable à $\begin{pmatrix}A&-2A\\0&A\end{pmatrix}$ (Q14) : les polynômes caractéristiques sont égaux. Utiliser la formule du déterminant triangulaire par blocs rappelée dans l'énoncé.
>
> [!INDICATION]
> Trigonalisable sur $\mathbb{R}$ ⇔ polynôme caractéristique scindé sur $\mathbb{R}$ ; conclure en comparant $\chi_F$ et $\chi_A$.

#### Solution
D'après Q14, $F$ est semblable à $G=\begin{pmatrix}A&-2A\\0&A\end{pmatrix}$, donc $\chi_F=\chi_G$. Par la formule du déterminant triangulaire par blocs :

$$\chi_F(X)=\det\begin{pmatrix}XI_n-A&2A\\0&XI_n-A\end{pmatrix}=\det(XI_n-A)^2=\chi_A(X)^2$$

$$\boxed{\chi_F=\chi_A^2}$$

$F$ est trigonalisable sur $\mathbb{R}$ si et seulement si $\chi_F$ est scindé sur $\mathbb{R}$, c'est-à-dire si et seulement si $\chi_A$ est scindé, soit si et seulement si $A$ est trigonalisable :

$$\boxed{F\text{ trigonalisable sur }\mathbb{R}\iff A\text{ trigonalisable sur }\mathbb{R}}$$

### Q19
> [!INDICATION]
> Il faut $\chi_A$ non scindé sur $\mathbb{R}$ avec $A\in M_2(\mathbb{R})$ : penser à une matrice de rotation (discriminant négatif).

#### Solution
Prenons $A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\in M_2(\mathbb{R})$ (matrice de la rotation d'angle $\frac{\pi}{2}$) :

$$\chi_A(X)=\det\begin{pmatrix}X&1\\-1&X\end{pmatrix}=X^2+1$$

non scindé sur $\mathbb{R}$. Alors $\chi_F=(X^2+1)^2$ n'est pas scindé sur $\mathbb{R}$, donc $F\in M_4(\mathbb{R})$ n'est pas trigonalisable :

$$\boxed{A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\text{ convient}}$$

## Problème — Applications

### Q20
> [!INDICATION]
> Écrire $M$ par blocs $2\times2$ et reconnaître la forme $\begin{pmatrix}aA_0&bA_0\\cA_0&dA_0\end{pmatrix}$ (comme en Q10).
>
> [!INDICATION]
> Diagonaliser la matrice $2\times2$ des coefficients ; les sous-espaces stables sont alors les « directions propres » dilatées : $\{(x,\pm x):x\in\mathbb{R}^2\}$.

#### Solution
En blocs $2\times2$, avec $A_0=\begin{pmatrix}1&3\\2&2\end{pmatrix}$ :

$$M=\begin{pmatrix}A_0&2A_0\\2A_0&A_0\end{pmatrix}=\begin{pmatrix}1&2\\2&1\end{pmatrix}\otimes A_0$$

La matrice $V_0=\begin{pmatrix}1&2\\2&1\end{pmatrix}$ a pour polynôme caractéristique $(X-1)^2-4=(X-3)(X+1)$ : elle est diagonalisable, de vecteurs propres $\begin{pmatrix}1\\1\end{pmatrix}$ (valeur propre $3$) et $\begin{pmatrix}1\\-1\end{pmatrix}$ (valeur propre $-1$). Avec $Q_0=\begin{pmatrix}I_2&I_2\\I_2&-I_2\end{pmatrix}$ (inversible, $Q_0^{-1}=\frac{1}{2}Q_0$), on obtient $Q_0^{-1}MQ_0=\begin{pmatrix}3A_0&0\\0&-A_0\end{pmatrix}$.

Considérons les deux sous-espaces de dimension 2 :

$$F_1=\{(x,x):x\in\mathbb{R}^2\}=\operatorname{vect}(e_1+e_3,\,e_2+e_4)$$

$$F_2=\{(x,-x):x\in\mathbb{R}^2\}=\operatorname{vect}(e_1-e_3,\,e_2-e_4)$$

Stabilité : si $v=(x,x)\in F_1$, alors :

$$Mv=\begin{pmatrix}A_0x+2A_0x\\2A_0x+A_0x\end{pmatrix}=\begin{pmatrix}3A_0x\\3A_0x\end{pmatrix}\in F_1$$

et si $v=(x,-x)\in F_2$, alors :

$$Mv=\begin{pmatrix}A_0x-2A_0x\\2A_0x-A_0x\end{pmatrix}=\begin{pmatrix}-A_0x\\A_0x\end{pmatrix}\in F_2$$

$$\boxed{F_1=\operatorname{vect}(e_1+e_3,\,e_2+e_4)\quad\text{et}\quad F_2=\operatorname{vect}(e_1-e_3,\,e_2-e_4)\text{ sont stables par }u,\ \dim F_1=\dim F_2=2}$$

> [!METHODE]
> Pour trouver des sous-espaces stables d'une matrice par blocs $V\otimes A_0$, chercher les vecteurs propres de $V$ : chaque direction propre $(x,\alpha x)$ de $\mathbb{R}^4$ (au sens des blocs) donne un sous-espace stable.

### Q21
> [!INDICATION]
> Reconnaître la forme du premier exemple avec $A=I_2$ : $M=\begin{pmatrix}4I_2&2I_2\\2I_2&4I_2\end{pmatrix}$. Diagonaliser $V=\begin{pmatrix}4&2\\2&4\end{pmatrix}$ (symétrique, ou calcul direct).
>
> [!INDICATION]
> Assembler $P_4=P\otimes I_2$ et $D_4=\mathrm{diag}(6I_2,2I_2)$ ; vérifier l'inversibilité de $P_4$.

#### Solution
$M=\begin{pmatrix}4&0&2&0\\0&4&0&2\\2&0&4&0\\0&2&0&4\end{pmatrix}=\begin{pmatrix}4I_2&2I_2\\2I_2&4I_2\end{pmatrix}$ est du type du premier exemple avec $A=I_2$ et $V=\begin{pmatrix}4&2\\2&4\end{pmatrix}$. $V$ est symétrique réelle, donc diagonalisable ; de plus :

$$\chi_V(X)=(X-4)^2-4=X^2-8X+12=(X-6)(X-2)$$

Vecteurs propres : $\begin{pmatrix}1\\1\end{pmatrix}$ pour $6$, $\begin{pmatrix}1\\-1\end{pmatrix}$ pour $2$. Avec $P=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ ($\det P=-2$ et $P^2=2I_2$, donc $P^{-1}=\frac{1}{2}P$) et $D=\begin{pmatrix}6&0\\0&2\end{pmatrix}$, la matrice par blocs $P_4=\begin{pmatrix}I_2&I_2\\I_2&-I_2\end{pmatrix}$ vérifie $P_4^{-1}MP_4=\begin{pmatrix}6I_2&0\\0&2I_2\end{pmatrix}$ :

$$\boxed{P_4=\begin{pmatrix}1&0&1&0\\0&1&0&1\\1&0&-1&0\\0&1&0&-1\end{pmatrix},\qquad D_4=\begin{pmatrix}6&0&0&0\\0&6&0&0\\0&0&2&0\\0&0&0&2\end{pmatrix},\qquad M=P_4D_4P_4^{-1}}$$

($P_4$ est inversible car $P_4^2=2I_4$, donc $P_4^{-1}=\frac{1}{2}P_4$ ; $M$ est bien diagonalisable, de spectre $\{6,6,2,2\}$.)

### Q22
> [!INDICATION]
> Poser $X=P_4Y$ (Q21) pour découpler le système : $Y'=D_4Y$.
>
> [!INDICATION]
> Exprimer $Y(0)$ en fonction de $X(0)$ via $P_4^{-1}=\frac12 P_4$, puis revenir à $X=P_4Y$.

#### Solution
$X'=MX$ avec $M=P_4D_4P_4^{-1}$. En posant $X=P_4Y$, le système devient $Y'=D_4Y$, soit :

$$\begin{aligned}
y_1'&=6y_1\\
y_2'&=6y_2\\
y_3'&=2y_3\\
y_4'&=2y_4
\end{aligned}$$

d'où $y_i(t)=y_i(0)e^{\lambda_i t}$ avec $(\lambda_1,\lambda_2,\lambda_3,\lambda_4)=(6,6,2,2)$. Or $Y(0)=P_4^{-1}X(0)=\frac{1}{2}\begin{pmatrix}x_1(0)+x_3(0)\\x_2(0)+x_4(0)\\x_1(0)-x_3(0)\\x_2(0)-x_4(0)\end{pmatrix}$, et $x_1=y_1+y_3$, $x_2=y_2+y_4$, $x_3=y_1-y_3$, $x_4=y_2-y_4$. Les solutions sont donc :

$$x_1(t)=\frac{x_1(0)+x_3(0)}{2}e^{6t}+\frac{x_1(0)-x_3(0)}{2}e^{2t}$$

$$x_2(t)=\frac{x_2(0)+x_4(0)}{2}e^{6t}+\frac{x_2(0)-x_4(0)}{2}e^{2t}$$

$$x_3(t)=\frac{x_1(0)+x_3(0)}{2}e^{6t}-\frac{x_1(0)-x_3(0)}{2}e^{2t}$$

$$x_4(t)=\frac{x_2(0)+x_4(0)}{2}e^{6t}-\frac{x_2(0)-x_4(0)}{2}e^{2t}$$

### Q23
> [!INDICATION]
> Utiliser $M=P_4D_4P_4^{-1}$ (Q21) : $e^M=P_4e^{D_4}P_4^{-1}$, et $e^{D_4}$ est diagonale avec $e^6,e^6,e^2,e^2$.
>
> [!INDICATION]
> Calculer le produit par blocs et regrouper les termes.

#### Solution
$e^M=P_4e^{D_4}P_4^{-1}$ avec $e^{D_4}=\begin{pmatrix}e^6I_2&0\\0&e^2I_2\end{pmatrix}$. Par blocs, avec $P_4^{-1}=\frac12 P_4$ :

$$e^M=\begin{pmatrix}I_2&I_2\\I_2&-I_2\end{pmatrix}\begin{pmatrix}e^6I_2&0\\0&e^2I_2\end{pmatrix}\frac{1}{2}\begin{pmatrix}I_2&I_2\\I_2&-I_2\end{pmatrix}=\begin{pmatrix}\alpha I_2&\beta I_2\\\beta I_2&\alpha I_2\end{pmatrix}$$

avec $\alpha=\dfrac{e^6+e^2}{2}$ et $\beta=\dfrac{e^6-e^2}{2}$, soit explicitement :

$$\boxed{e^M=\frac{1}{2}\begin{pmatrix}e^6+e^2&0&e^6-e^2&0\\0&e^6+e^2&0&e^6-e^2\\e^6-e^2&0&e^6+e^2&0\\0&e^6-e^2&0&e^6+e^2\end{pmatrix}}$$

> [!METHODE]
> Pour $e^M$ : diagonaliser d'abord ($M=PDP^{-1}$), puis $e^M=Pe^DP^{-1}$ — on n'a jamais à calculer une exponentielle « à la main » sur une matrice non diagonale.

#### Compléments de cours — Réduction et exponentielle de matrice

**Diagonalisabilité.** En dimension finie, $u$ est diagonalisable ssi il existe un polynôme scindé à racines simples annulant $u$ (Q7–Q8, via le lemme des noyaux). Le polynôme minimal caractérise la diagonalisabilité : scindé à racines simples. **Trigonalisabilité** : équivalente à « polynôme caractéristique scindé » (sur $\mathbb{R}$ : trigonalisable ssi $\chi_u$ scindé).

**Matrices par blocs $V\otimes A$.** Si $V=PDP^{-1}$, alors avec $Q=P\otimes I_n$ : $Q^{-1}(V\otimes A)Q=D\otimes A$. Conséquences : spectre de $V\otimes A$ = produits des valeurs propres ; $\chi_{V\otimes A}=\prod_i\chi_A(X-\lambda_i)$ ; pour $V$ trigonalisable non diagonalisable (bloc de Jordan), $U(V\otimes A)$ fait apparaître $U'$ dans le bloc hors diagonale (Q15–Q16).

**Systèmes différentiels linéaires.** $X'=MX$ a pour solution générale $X(t)=e^{tM}X(0)$. Si $M=PDP^{-1}$, alors $e^{tM}=Pe^{tD}P^{-1}$ et le système se découple dans la base de diagonalisation (Q21–Q23).

## Bilan

**Méthodes à retenir** :

- **Produit scalaire fonctionnel** (Q1–Q3) : le caractère défini vient de la continuité ; Gram-Schmidt sur $(1,t)$ (famille déjà orthogonale) ; minimum quadratique = distance au sous-espace, toujours par Pythagore.
- **Approximation poissonienne** (Q4–Q6) : $\binom{n}{k}(\frac{\lambda}{n})^k(1-\frac{\lambda}{n})^{n-k}\to\frac{\lambda^k e^{-\lambda}}{k!}$ (attention à l'exposant $n-k$) ; $X_n\sim\mathcal{B}(n,\frac{1}{365})$, $P(X_{219}=2)\approx0{,}099$.
- **Lemme des noyaux** (Q7–Q8) : polynôme scindé à racines simples annulateur ⇔ diagonalisable.
- **Matrices par blocs** (Q9–Q19) : écrire $\begin{pmatrix}aA&bA\\cA&dA\end{pmatrix}=V\otimes A$, conjuguer par $P\otimes I_n$ ; $\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}$ diagonalisable ssi $A$ diagonalisable ; $\begin{pmatrix}3A&-2A\\2A&-A\end{pmatrix}$ diagonalisable ssi $A=0$ (la dérivée $U'(A)$ tue $A$), trigonalisable ssi $A$ trigonalisable, avec $\chi_F=\chi_A^2$.
- **Applications** (Q20–Q23) : sous-espaces stables = directions propres dilatées $\{(x,\pm x)\}$ ; diagonalisation de la matrice $4\times4$ (spectre $\{6,6,2,2\}$) ; découplage de $X'=MX$ par $P_4$ ; $e^M=Pe^DP^{-1}$.

**Pré-requis à revoir** : axiomes du produit scalaire et lemme « continue positive d'intégrale nulle » ; Gram-Schmidt, projection orthogonale, Pythagore ; lois binomiale/Poisson et limite $(1-\frac{\lambda}{n})^n$ ; lemme des noyaux, polynôme minimal, similitude ; calcul par blocs et déterminant triangulaire par blocs ; systèmes différentiels linéaires et exponentielle de matrice.

**Questions classiques transposables à d'autres sujets** : Q3 (projeté orthogonal et minimum quadratique en dimension finie fonctionnelle), Q4 (approximation poissonienne), Q8 (lemme des noyaux), Q10/Q14 (similitude par blocs $P\otimes I_n$), Q15 (polynôme d'un bloc de Jordan), Q18 (polynôme caractéristique d'une matrice par blocs), Q21–Q23 (diagonalisation et $X'=MX$, $e^M$).

**Limites** : le sujet ne contient aucune figure ; seuls quelques glyphes de l'extraction (flèches, symboles d'appartenance) étaient illisibles et ont été restitués par le contexte, sans inventer aucune valeur.
