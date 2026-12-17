# CCINP PSI — Maths 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Mathématiques du concours CCINP, filière PSI, session 2016 (PSIMA02, mardi 3 mai, 14 h – 18 h, 4 h, calculatrices autorisées). Le sujet est un **problème de 27 questions en quatre parties**, consacré à l'étude des puissances d'une matrice stochastique. Notions du programme mobilisées : réduction des endomorphisms (valeurs propres, diagonalisation), norme subordonnée $\|\cdot\|_\infty$ et rayon spectral, chaînes de Markov à espaces d'états finis (matrice de transition, loi invariante), suites adjacentes et théorème du rang.

**Découpage et ce que fait chaque partie** :

- **Partie I — Cas n = 2 (Q1–Q7)** : on diagonalise explicitement $A(\alpha,\beta)=\begin{pmatrix}1-\alpha&\alpha\\ \beta&1-\beta\end{pmatrix}$, on calcule $A^p$ et sa limite, puis on applique à un canal de transmission binaire modélisé par une chaîne de Markov à deux états (Q5–Q7) ;
- **Partie II — Spectre des matrices stochastiques (Q8–Q17)** : propriétés élémentaires (coefficients, produit), norme infinie et rayon spectral $\rho(A)=1$, disques de Gershgorin, inversibilité des matrices à diagonale strictement dominante, puis, pour $A$ strictement stochastique, rang de $A-I_n$ et stricte majoration des valeurs propres $\lambda\neq 1$ ;
- **Partie III — Probabilité invariante (Q18–Q22)** : marche aléatoire d'une particule sur 4 points ; on construit la matrice de transition $Q$, on trouve la probabilité invariante $\Pi$, on diagonalise $Q$ et on en déduit la convergence géométrique de $Q^p$ ;
- **Partie IV — Puissances d'une matrice strictement stochastique (Q23–Q27)** : preuve « à la main » de la convergence de $A^p$ vers une matrice stochastique à lignes identiques, par encadrement colonne par colonne et contraction de facteur $1-2m$.

**Difficulté et gestion du temps** : 4 h pour 27 questions, soit environ 8 minutes par question en moyenne. Les questions courtes et sûres (Q1, Q8–Q12, Q14, Q18–Q20) rapportent vite des points : les commencer tôt. Les questions de synthèse (Q4, Q17, Q22, Q26–Q27) concluent les parties et demandent d'avoir suivi la logique de la partie. **Questions abordables à ne pas manquer** : Q1–Q2 (diagonalisation 2×2 classique), Q9–Q12 (propriétés immédiates), Q13–Q14 (Gershgorin, à connaître), Q18–Q21 (chaîne de Markov sur 4 points), Q23 (encadrement direct).

**Limite de la source** : extraction en texte brut ; la longueur du message de la partie I.2 (notée $\ell$ ici) et quelques exposants sont illisibles dans le fichier mais déductibles du contexte. Aucune figure n'est nécessaire.

## Partie I — Cas n = 2

Cette partie diagonalise une matrice stochastique 2×2 explicite, calcule ses puissances et leur limite, puis applique le résultat à un canal binaire bruité (I.2). **Rappels de cours** : une matrice 2×2 réelle est diagonalisable dès qu'elle a deux valeurs propres réelles distinctes ; si $A=PDP^{-1}$ alors $A^p=PD^pP^{-1}$. Pour une chaîne de Markov à deux états de matrice de transition $P$, la loi au rang $n$ s'obtient en itérant : $\mu_{n+1}=P\mu_n$, et $\mathbb{P}(X_n=j\mid X_0=i)=(P^n)_{ji}$.

### Q1
> [!INDICATION]
> Tester l'action de $A(\alpha,\beta)$ sur le vecteur $e=(1,1)^T$ : que vaut chaque composante de $Ae$ ?

> [!INDICATION]
> Pour la dimension du sous-espace propre, examiner le rang de $A-I_2$ (ses deux lignes sont-elles proportionnelles ? peuvent-elles être nulles toutes les deux ?).

#### Solution
Chaque ligne de $A(\alpha,\beta)$ somme à 1 :
$$
A(\alpha,\beta)\begin{pmatrix}1\\1\end{pmatrix}=\begin{pmatrix}(1-\alpha)+\alpha\\ \beta+(1-\beta)\end{pmatrix}=\begin{pmatrix}1\\1\end{pmatrix}.
$$
Donc $1\in\mathrm{Sp}(A(\alpha,\beta))$. De plus $A-I_2=\begin{pmatrix}-\alpha&\alpha\\ \beta&-\beta\end{pmatrix}$ a ses deux lignes non nulles et proportionnelles puisque $(\alpha,\beta)\neq(0,0)$, donc son rang vaut 1 et :
$$
\boxed{E_1=\ker\bigl(A(\alpha,\beta)-I_2\bigr)=\mathrm{Vect}\begin{pmatrix}1\\1\end{pmatrix}}.
$$

> [!METHODE]
> Pour toute matrice stochastique, le vecteur $e=(1,\dots,1)^T$ est toujours vecteur propre pour la valeur propre 1 : c'est la traduction matricielle du fait que les lignes somment à 1.

### Q2
> [!INDICATION]
> Calculer le polynôme caractéristique de $A(\alpha,\beta)$ ; reconnaître ses deux racines (l'une est 1, l'autre fait intervenir $\alpha+\beta$).

> [!INDICATION]
> Deux valeurs propres réelles distinctes suffisent à diagonaliser dans $M_2(\mathbb{R})$. Construire une matrice de passage $P$ avec un vecteur propre par colonne, et vérifier qu'elle est inversible.

#### Solution
Le polynôme caractéristique vaut :
$$
\chi_A(X)=\det\begin{pmatrix}1-\alpha-X&\alpha\\ \beta&1-\beta-X\end{pmatrix}=(1-\alpha-X)(1-\beta-X)-\alpha\beta=(X-1)(X-\lambda)
$$
avec $\lambda=1-(\alpha+\beta)$. Comme $(\alpha,\beta)\neq(0,0)$, on a $\lambda\neq 1$ : les deux valeurs propres $1$ et $\lambda$ sont réelles et distinctes, donc $A(\alpha,\beta)$ est diagonalisable dans $M_2(\mathbb{R})$. Un vecteur propre associé à $\lambda$ est $(\alpha,-\beta)$, car $A-\lambda I_2=\begin{pmatrix}\beta&\alpha\\ \beta&\alpha\end{pmatrix}$. Avec
$$
P=\begin{pmatrix}1&\alpha\\ 1&-\beta\end{pmatrix},\qquad \det P=-(\alpha+\beta)\neq 0,
$$
on obtient :
$$
\boxed{A(\alpha,\beta)=P\begin{pmatrix}1&0\\0&\lambda\end{pmatrix}P^{-1},\qquad P^{-1}=\frac{1}{\alpha+\beta}\begin{pmatrix}\beta&\alpha\\ 1&-1\end{pmatrix}}.
$$

> [!PIEGE]
> Ne pas oublier de justifier l'inversibilité de $P$ : $\det P=-(\alpha+\beta)\neq 0$ vient de $(\alpha,\beta)\neq(0,0)$, pas d'une hypothèse oubliée.

### Q3
> [!INDICATION]
> Appliquer la formule $A^p=PD^pP^{-1}$ avec $D=\mathrm{diag}(1,\lambda)$, c'est-à-dire $D^p=\mathrm{diag}(1,\lambda^p)$.

> [!INDICATION]
> Effectuer le produit des trois matrices 2×2 ; le résultat se met en évidence en faisant apparaître $\lambda^p$ et $1-\lambda^p$. Vérifier le cas $p=0$ (on doit retrouver $I_2$).

#### Solution
Par diagonalisation, pour tout $p\in\mathbb{N}$ :
$$
A(\alpha,\beta)^p=P\begin{pmatrix}1&0\\0&\lambda^p\end{pmatrix}P^{-1}.
$$
En effectuant le produit matriciel :
$$
\boxed{A(\alpha,\beta)^p=\frac{1}{\alpha+\beta}\begin{pmatrix}\beta+\alpha\lambda^p&\alpha(1-\lambda^p)\\ \beta(1-\lambda^p)&\alpha+\beta\lambda^p\end{pmatrix}}.
$$
(Pour $p=0$, on retrouve bien $I_2$.)

### Q4
> [!INDICATION]
> Étudier le signe et la valeur absolue de $\lambda=1-(\alpha+\beta)$ selon les valeurs de $(\alpha,\beta)\in[0,1]^2$. Quand a-t-on $|\lambda|<1$ ?

> [!INDICATION]
> Le cas limite restant est $(\alpha,\beta)=(1,1)$ : que vaut $A$ dans ce cas, et que valent ses puissances selon la parité de $p$ ?

#### Solution
Si $(\alpha,\beta)\neq(1,1)$ (et $(\alpha,\beta)\neq(0,0)$), alors $\alpha+\beta\in\,]0,2[$, donc $|\lambda|=|1-\alpha-\beta|<1$ et $\lambda^p\to 0$ quand $p\to\infty$. Par Q3 :
$$
\boxed{L(\alpha,\beta)=\lim_{p\to\infty}A(\alpha,\beta)^p=\frac{1}{\alpha+\beta}\begin{pmatrix}\beta&\alpha\\ \beta&\alpha\end{pmatrix}}.
$$
Si $(\alpha,\beta)=(1,1)$, alors $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ (matrice de permutation de la transposition) et $\lambda=-1$ : $A^p=A$ si $p$ est impair, $A^p=I_2$ si $p$ est pair. **La suite $(A^p)$ diverge** (deux valeurs d'adhérence).

> [!METHODE]
> Pour la convergence des puissances d'une matrice diagonalisable $A=P\,\mathrm{diag}(\lambda_i)\,P^{-1}$ : $A^p$ converge si et seulement si chaque $|\lambda_i|<1$ ou $\lambda_i=1$ (avec $\lambda_i^p$ convergent), et la limite est $P\,\mathrm{diag}(\varepsilon_i)\,P^{-1}$ où $\varepsilon_i=1$ si $\lambda_i=1$, $0$ si $|\lambda_i|<1$.

### Q5
> [!INDICATION]
> Écrire la loi de $X_{n+1}$ en fonction de celle de $X_n$ à l'aide de l'arbre des probabilités (formule des probabilités totales, conditionnellement à $X_n$) : on doit reconnaître le produit matriciel par $A(\alpha,\beta)$.

> [!INDICATION]
> Les probabilités conditionnelles demandées sont les coefficients diagonaux de $A^n$ : les lire sur la formule de Q3. Pour la minoration, distinguer selon que $r=\frac{\alpha}{\alpha+\beta}$ ou $r=\frac{\beta}{\alpha+\beta}$ ; dans chaque cas, l'une des deux probabilités conditionnelles vaut exactement $r+(1-r)\lambda^n$ et l'autre la majore (utiliser $|\lambda|\le 1$).

#### Solution
À chaque relais, un $0$ est transmis en $0$ avec probabilité $1-\alpha$ et en $1$ avec probabilité $\alpha$ ; un $1$ est transmis en $0$ avec probabilité $\beta$ et en $1$ avec probabilité $1-\beta$. Donc :
$$
\begin{pmatrix}\mathbb{P}(X_{n+1}=0)\\ \mathbb{P}(X_{n+1}=1)\end{pmatrix}=\begin{pmatrix}1-\alpha&\beta\\ \alpha&1-\beta\end{pmatrix}\begin{pmatrix}\mathbb{P}(X_n=0)\\ \mathbb{P}(X_n=1)\end{pmatrix}.
$$
D'après Q3, pour $n>0$ :
$$
\mathbb{P}(X_n=0\mid X_0=0)=(A^n)_{11}=\frac{\beta+\alpha\lambda^n}{\alpha+\beta},
$$
$$
\mathbb{P}(X_n=1\mid X_0=1)=(A^n)_{22}=\frac{\alpha+\beta\lambda^n}{\alpha+\beta}.
$$
Posons $r=\min\left(\frac{\alpha}{\alpha+\beta},\frac{\beta}{\alpha+\beta}\right)$. Si $\alpha\le\beta$ (donc $r=\frac{\alpha}{\alpha+\beta}$), alors $\mathbb{P}(X_n=1\mid X_0=1)=r+(1-r)\lambda^n$ exactement, et :
$$
\mathbb{P}(X_n=0\mid X_0=0)-\bigl(r+(1-r)\lambda^n\bigr)=\frac{\beta-\alpha}{\alpha+\beta}\,(1-\lambda^n)\ge 0
$$
car $|\lambda|\le 1$. Le cas $\beta\le\alpha$ est symétrique. Ainsi, quelle que soit la loi de $X_0$ :
$$
\boxed{\mathbb{P}(X_n=X_0)\ge r+(1-r)(1-\alpha-\beta)^n}.
$$

> [!PIEGE]
> La minoration ne vaut pas terme à terme pour les deux probabilités conditionnelles simultanément : c'est le min $r$ qui « règle » la bonne, et l'autre la majore. C'est pourquoi on discute selon le signe de $\alpha-\beta$.

### Q6
> [!INDICATION]
> Conditionner par le message initial $X_0$ et utiliser l'indépendance des erreurs sur les $\ell$ bits : la probabilité de conformité du message entier est le produit des conformités bit à bit.

> [!INDICATION]
> Appliquer la minoration de Q5 à chaque facteur (elle est positive), puis conclure en moyennant sur la loi de $X_0$. L'exposant $\ell$ apparaît naturellement.

#### Solution
Les relais sont indépendants et les erreurs sur les bits sont indépendantes, donc conditionnellement à $X_0=x_0$ :
$$
\mathbb{P}(X_n=x_0\mid X_0=x_0)=\prod_{k=1}^{\ell}\mathbb{P}(X_n^k=x_0^k\mid X_0^k=x_0^k).
$$
Chaque facteur majore $r+(1-r)\lambda^n>0$ d'après Q5, donc :
$$
\boxed{Q_n=\mathbb{P}(X_n=X_0)\ge\left(r+(1-r)(1-\alpha-\beta)^n\right)^{\ell}}.
$$

> [!METHODE]
> Dès qu'interviennent des bits indépendants, penser « produit des probabilités » : la conformité du message entier est l'intersection des conformités bit à bit, d'où le produit, puis la puissance $\ell$ de la minoration.

### Q7
> [!INDICATION]
> Quand $\alpha=\beta$, que devient $r$ ? que devient $\lambda$ ? La matrice $A$ est symétrique : que dire des deux probabilités conditionnelles de Q5 ? L'inégalité de Q6 devient-elle une égalité ?

> [!INDICATION]
> La probabilité d'erreur au $n$-ième relais est $1-Q_n$. La minorer par $1-\bigl(\frac{1+|1-2\alpha|^n}{2}\bigr)^\ell$, faire tendre $n\to\infty$, puis résoudre l'inéquation en $n$ (passage au logarithme) pour obtenir $n_c$. Attention à la condition de positivité du membre de droite.

#### Solution
Si $\alpha=\beta$, alors $r=\frac12$, $\lambda=1-2\alpha$, et $A$ est symétrique : les deux probabilités conditionnelles de Q5 sont égales à $\frac{1+\lambda^n}{2}$. L'inégalité de Q6 est donc une **égalité** :
$$
Q_n=\left(\frac{1+(1-2\alpha)^n}{2}\right)^{\ell}.
$$
La probabilité d'erreur au $n$-ième relais vaut $e_n=1-Q_n$, et comme $\lambda^n\le|\lambda|^n$ :
$$
e_n\ge 1-\left(\frac{1+|1-2\alpha|^n}{2}\right)^{\ell}.
$$
Puisque $\alpha\in\,]0,1[$, on a $|1-2\alpha|\in\,]0,1[$, donc le membre de droite tend vers $1-2^{-\ell}$. Pour $\varepsilon\in\,]0,1[$ tel que $\varepsilon<1-2^{-\ell}$ (condition nécessaire pour que $e_n\ge\varepsilon$ pour tout $n$ assez grand, car $\liminf e_n=1-2^{-\ell}$), on pose :
$$
\boxed{n_c=\left\lceil\frac{\ln\!\bigl(2(1-\varepsilon)^{1/\ell}-1\bigr)}{\ln|1-2\alpha|}\right\rceil},
$$
et alors $e_n\ge\varepsilon$ pour tout $n\ge n_c$. (Pour $\varepsilon\ge 1-2^{-\ell}$, un tel $n_c$ n'existe pas pour tout $n\ge n_c$ : l'énoncé se lit avec $\varepsilon<1-2^{-\ell}$, seuil asymptotique de la probabilité d'erreur — imprécision signalée conformément au N.B. du sujet.)

> [!PIEGE]
> Ne pas oublier la valeur absolue : si $\alpha>\frac12$, $\lambda=1-2\alpha<0$ et $\lambda^n$ alterne de signe ; c'est $|1-2\alpha|^n$ qui pilote la décroissance.

#### Compléments de cours — Partie I (diagonalisation 2×2 et chaîne de Markov binaire)

**Diagonalisation d'une matrice 2×2.** Si $\chi_A$ est scindé à racines simples $\lambda_1\neq\lambda_2$, alors $A$ est diagonalisable et $A=P\mathrm{diag}(\lambda_1,\lambda_2)P^{-1}$ où les colonnes de $P$ sont des vecteurs propres. Alors $A^p=P\mathrm{diag}(\lambda_1^p,\lambda_2^p)P^{-1}$ pour tout $p\in\mathbb{N}$ (récurrence immédiate).

**Chaîne de Markov à deux états.** Si la matrice de transition est $A=\begin{pmatrix}1-\alpha&\beta\\ \alpha&1-\beta\end{pmatrix}$ (loi de $X_{n+1}$ en colonne, image de la loi de $X_n$), alors $\mathbb{P}(X_n=j\mid X_0=i)=(A^n)_{ji}$. Ici les valeurs propres sont 1 et $\lambda=1-\alpha-\beta$, ce qui donne la formule explicite de $A^n$ (Q3). La probabilité de conformité $\mathbb{P}(X_n=X_0)$ se minore par $r+(1-r)\lambda^n$ avec $r=\min\frac{\alpha,\beta}{\alpha+\beta}$ (Q5).

**Message binaire bruité.** Pour un message de $\ell$ bits transmis indépendamment, la probabilité de conformité totale est le produit des conformités bit à bit, d'où la puissance $\ell$ (Q6). Dans le cas symétrique $\alpha=\beta$, on a égalité : $Q_n=\bigl(\frac{1+(1-2\alpha)^n}{2}\bigr)^\ell$, et la probabilité d'erreur au rang $n$ tend vers $1-2^{-\ell}$ (Q7).

## Partie II — Spectre des matrices stochastiques

Cette partie établit les outils généraux sur les matrices stochastiques : bornes sur les coefficients (Q8), caractérisation par le vecteur $e$ (Q9), stabilité par produit (Q10), contraction pour la norme infinie (Q11) d'où $\rho(A)=1$ (Q12), disques de Gershgorin (Q13–Q14), puis le fait que pour une matrice strictement stochastique, 1 est valeur propre simple (Q15–Q16) et les autres valeurs propres sont de module $<1$ (Q17). **Rappels de cours** : norme subordonnée $\|A\|_\infty=\max_i\sum_j|a_{ij}|$ ; inégalité triangulaire ; théorème du rang ; disque de Gershgorin : tout valeur propre appartient à un disque $D(a_{ii},\sum_{j\neq i}|a_{ij}|)$ ; une matrice à diagonale strictement dominante est inversible.

### Q8
> [!INDICATION]
> Un coefficient est positif et la somme de la ligne vaut 1 : chaque coefficient est majoré par la somme. Dans le cas strictement positif, utiliser $n\ge 2$.

#### Solution
$a_{ij}\ge 0$ et $\sum_j a_{ij}=1$ (somme de $n$ termes positifs) entraînent $0\le a_{ij}\le 1$. Dans le cas strictement stochastique, $a_{ij}>0$ et $n\ge 2$ donnent $a_{ij}<1$ (sinon la somme de $n$ termes strictement positifs dépasserait 1) :
$$
\boxed{0\le a_{ij}\le 1\quad\text{et, strictement : }\quad 0<a_{ij}<1}.
$$

### Q9
> [!INDICATION]
> Calculer $(Ae)_i$ pour $e=(1,\dots,1)^T$ : c'est la somme de la ligne $i$. Conclure par équivalence.

#### Solution
Soit $e=(1,\dots,1)^T\in\mathbb{R}^n$. On a $(Ae)_i=\sum_{j=1}^n a_{ij}$, donc :
$$
Ae=e\iff\forall i\in\{1,\dots,n\},\ \sum_{j=1}^n a_{ij}=1.
$$
Ainsi, une matrice $A$ à coefficients positifs est stochastique si et seulement si $Ae=e$, c'est-à-dire si et seulement si $1$ est valeur propre de $A$ et $e$ est un vecteur propre associé.

### Q10
> [!INDICATION]
> Positivité des coefficients du produit : somme de produits de positifs. Pour les sommes de lignes, échanger l'ordre des sommations et utiliser que $B$ est stochastique.

#### Solution
Soient $A,B$ stochastiques. Pour tous $i,j$ : $(AB)_{ij}=\sum_k a_{ik}b_{kj}\ge 0$ [resp. $>0$]. De plus, en échangeant les sommations :
$$
\sum_{j=1}^n(AB)_{ij}=\sum_{k=1}^n a_{ik}\Bigl(\sum_{j=1}^n b_{kj}\Bigr)=\sum_{k=1}^n a_{ik}=1.
$$
Donc $AB$ est stochastique [resp. strictement stochastique].

> [!METHODE]
> Le produit de matrices stochastiques est stochastique : c'est ce qui fonde la notion de puissance $A^p$ stochastique, utilisée en partie IV.

### Q11
> [!INDICATION]
> Majorer $|\sum_j a_{ij}x_j|$ par $\sum_j a_{ij}|x_j|$, puis $\sum_j a_{ij}|x_j|\le(\sum_j a_{ij})\|x\|_\infty=\|x\|_\infty$. Conclure par récurrence sur $p$.

#### Solution
Pour $x\in\mathbb{C}^n$ :
$$
\|Ax\|_\infty=\max_i\Bigl|\sum_{j=1}^n a_{ij}x_j\Bigr|\le\max_i\sum_{j=1}^n a_{ij}|x_j|\le\max_i\Bigl(\sum_{j=1}^n a_{ij}\Bigr)\|x\|_\infty=\|x\|_\infty.
$$
Par récurrence immédiate, pour tout $p\in\mathbb{N}$ :
$$
\boxed{\forall x\in\mathbb{C}^n,\ \forall p\in\mathbb{N},\ \|A^px\|_\infty\le\|x\|_\infty}.
$$

> [!PIEGE]
> C'est la norme **infinie** qui convient ici (pas la norme euclidienne), précisément parce que les lignes somment à 1.

### Q12
> [!INDICATION]
> Appliquer Q11 à un vecteur propre non nul $x$ de $A$ pour $\lambda$ : $|\lambda|\|x\|_\infty=\|Ax\|_\infty\le\|x\|_\infty$. Conclure avec Q9.

#### Solution
Soit $\lambda\in\mathrm{Sp}(A)$ et $x\neq 0$ un vecteur propre associé. D'après Q11 appliquée à $p=1$ :
$$
|\lambda|\,\|x\|_\infty=\|\lambda x\|_\infty=\|Ax\|_\infty\le\|x\|_\infty,
$$
d'où $|\lambda|\le 1$ pour toute valeur propre : $\rho(A)\le 1$. Comme $1\in\mathrm{Sp}(A)$ d'après Q9 :
$$
\boxed{\rho(A)=1}.
$$

### Q13
> [!INDICATION]
> Écrire la $i$-ième ligne de $Ax=\lambda x$ pour un indice $i$ où $|x_i|$ est maximal. Isoler $(\lambda-a_{ii})x_i$ et conclure par inégalité triangulaire.

#### Solution
Soit $x\neq 0$ vecteur propre pour $\lambda$, et soit $i$ un indice tel que $|x_i|=\|x\|_\infty>0$. La $i$-ième ligne de $Ax=\lambda x$ donne :
$$
(\lambda-a_{ii})x_i=\sum_{j\neq i}a_{ij}x_j.
$$
Par inégalité triangulaire, puis $|x_j|\le|x_i|$ :
$$
|\lambda-a_{ii}|\,|x_i|\le\sum_{j\neq i}|a_{ij}|\,|x_j|\le\Bigl(\sum_{j\neq i}|a_{ij}|\Bigr)|x_i|,
$$
et finalement :
$$
\boxed{|\lambda-a_{ii}|\le\sum_{j=1,\,j\neq i}^{n}|a_{ij}|}.
$$

> [!METHODE]
> C'est le **lemme de Gershgorin** : toute valeur propre appartient à la réunion des disques $D\bigl(a_{ii},\sum_{j\neq i}|a_{ij}|\bigr)$. L'astuce est toujours de choisir l'indice $i$ où la composante du vecteur propre est maximale.

### Q14
> [!INDICATION]
> Raisonnement par l'absurde : si $Ax=0$ avec $x\neq 0$, choisir $i$ tel que $|x_i|=\|x\|_\infty$, écrire la $i$-ième ligne, et nier la stricte dominance diagonale.

#### Solution
Supposons $Ax=0$ avec $x\neq 0$, et choisissons $i$ tel que $|x_i|=\|x\|_\infty>0$. Alors :
$$
|a_{ii}|\,|x_i|=\Bigl|\sum_{j\neq i}a_{ij}x_j\Bigr|\le\sum_{j\neq i}|a_{ij}|\,|x_i|<|a_{ii}|\,|x_i|,
$$
contradiction. Donc $\ker A=\{0\}$ : la matrice $A$ est inversible.

### Q15
> [!INDICATION]
> Exprimer $|a_{ii}-1|$ grâce à la somme de la ligne $i$ de $A$ (jusqu'à l'indice $n$). La stricte positivité de $a_{in}$ fait apparaître une inégalité stricte entre le terme diagonal de $A_1-I_{n-1}$ et la somme des autres termes de sa ligne.

> [!INDICATION]
> Conclure avec Q14 : le mineur principal d'ordre $n-1$ de $A-I_n$ est inversible, donc $\mathrm{rg}(A-I_n)\ge n-1$ ; utiliser Q9 pour la singularité.

#### Solution
Pour $i\le n-1$, comme la ligne $i$ de $A$ somme à 1 :
$$
|(A_1-I_{n-1})_{ii}|=|a_{ii}-1|=1-a_{ii}=\sum_{j=1,\,j\neq i}^{n}a_{ij}=\sum_{j=1,\,j\neq i}^{n-1}a_{ij}+a_{in}.
$$
Puisque $A$ est strictement stochastique, $a_{in}>0$, donc :
$$
|(A_1-I_{n-1})_{ii}|>\sum_{j=1,\,j\neq i}^{n-1}|(A_1-I_{n-1})_{ij}|.
$$
$A_1-I_{n-1}$ est à diagonale strictement dominante, donc inversible (Q14) : le mineur principal d'ordre $n-1$ de $A-I_n$ est non nul, d'où $\mathrm{rg}(A-I_n)\ge n-1$. Mais $1\in\mathrm{Sp}(A)$ (Q9), donc $A-I_n$ est singulière et finalement :
$$
\boxed{\mathrm{rg}(A-I_n)=n-1}.
$$

> [!PIEGE]
> C'est le coefficient $a_{in}$ (hors du bloc $A_1$) qui assure la **stricte** dominance : sans stricte positivité, on n'aurait qu'une dominance large et le rang pourrait chuter.

### Q16
> [!INDICATION]
> Appliquer le théorème du rang à $A-I_n$ avec le résultat de Q15.

#### Solution
Par le théorème du rang :
$$
\boxed{\dim\ker(A-I_n)=n-\mathrm{rg}(A-I_n)=1}.
$$

> [!METHODE]
> Pour une matrice strictement stochastique, 1 est **valeur propre simple** : le noyau de $A-I$ est une droite, engendrée par un vecteur strictement positif.

### Q17
> [!INDICATION]
> Reprendre Q13 avec $a_{ij}\ge 0$ et somme de ligne égale à 1 : le disque de Gershgorin est $D(a_{ii},1-a_{ii})$. Montrer que ce disque, avec $0<a_{ii}<1$, ne rencontre le cercle unité qu'au point 1.

> [!INDICATION]
> Pour le point 1 : écrire $|\lambda|\le|\lambda-a_{ii}|+a_{ii}\le 1$ et discuter le cas d'égalité (inégalité triangulaire) pour conclure $\lambda=1$, exclu.

#### Solution
Soit $\lambda\in\mathrm{Sp}(A)\setminus\{1\}$ et $x\neq 0$ vecteur propre. Avec l'indice $i$ de Q13, comme $a_{ij}\ge 0$ et $\sum_j a_{ij}=1$ :
$$
|\lambda-a_{ii}|\le\sum_{j\neq i}a_{ij}=1-a_{ii}.
$$
Alors $|\lambda|\le|\lambda-a_{ii}|+a_{ii}\le 1$. Si $|\lambda|=1$, il y a égalité dans les deux inégalités : $|\lambda-a_{ii}|=1-a_{ii}$ et l'égalité dans l'inégalité triangulaire $|\lambda|=|(\lambda-a_{ii})+a_{ii}|$ impose que $\lambda-a_{ii}$ soit colinéaire positif de $a_{ii}>0$, donc $\lambda=a_{ii}+(1-a_{ii})=1$, contradiction. Ainsi :
$$
\boxed{\forall\lambda\in\mathrm{Sp}(A)\setminus\{1\},\ |\lambda|<1}.
$$

> [!METHODE]
> Géométriquement, le disque $D(a,1-a)$ avec $a\in\,]0,1[$ est tangent intérieurement au cercle unité en 1 : c'est pourquoi la stricte stochasticité exclut toute autre valeur propre de module 1.

#### Compléments de cours — Partie II (matrices stochastiques, norme infinie, Gershgorin)

**Matrice stochastique.** $A\in M_n(\mathbb{R})$ stochastique : coefficients positifs, lignes de somme 1. Conséquences : $Ae=e$ (donc 1 est valeur propre, $e$ vecteur propre) ; produit de stochastiques stochastique ; coefficients dans $[0,1]$. Strictement stochastique : coefficients $>0$, d'où $a_{ij}<1$ pour $n\ge 2$.

**Norme infinie et rayon spectral.** $\|x\|_\infty=\max|x_i|$ ; la norme subordonnée est $\|A\|_\infty=\max_i\sum_j|a_{ij}|$, qui vaut 1 pour $A$ stochastique, d'où $\|A^px\|_\infty\le\|x\|_\infty$ et $\rho(A)\le 1$, puis $\rho(A)=1$ (Q11–Q12).

**Disques de Gershgorin.** Toute valeur propre $\lambda$ de $A\in M_n(\mathbb{C})$ vérifie $|\lambda-a_{ii}|\le\sum_{j\neq i}|a_{ij}|$ pour au moins un $i$ (lemme de Q13). Si $A$ est à diagonale strictement dominante ($|a_{ii}|>\sum_{j\neq i}|a_{ij}|$ pour tout $i$), alors 0 n'est pas valeur propre : $A$ est inversible (Q14). Pour $A$ strictement stochastique, le bloc $A_1-I_{n-1}$ hérite d'une dominance stricte grâce au coefficient $a_{in}>0$, d'où $\mathrm{rg}(A-I_n)=n-1$ et $\dim\ker(A-I_n)=1$ (Q15–Q16), et les valeurs propres $\lambda\neq 1$ vérifient $|\lambda|<1$ (Q17).

## Partie III — Probabilité invariante

Une particule se déplace chaque seconde sur 4 points : depuis le point $i$, elle y reste avec probabilité $\frac{1}{10}$ et passe en chaque $j\neq i$ avec probabilité $\frac{3}{10}$. Cette partie construit la chaîne de Markov associée (Q18), détermine sa probabilité invariante (Q19), exploite la symétrie de $Q$ pour la diagonaliser (Q20–Q21) et en déduit la convergence de $Q^p$ et de la loi (Q22). **Rappels de cours** : si $Q$ est la matrice de transition ($q_{ij}=\mathbb{P}(X_{n+1}=j\mid X_n=i)$), alors $P_{n+1}=QP_n$ ; une probabilité invariante est un vecteur $\Pi\ge 0$, de somme 1, tel que $Q\Pi=\Pi$ ; le théorème spectral dit qu'une matrice réelle symétrique est diagonalisable dans une base orthonormée.

### Q18
> [!INDICATION]
> Écrire la matrice de transition $Q=(q_{ij})$ avec $q_{ij}=\mathbb{P}(X_1=j\mid X_0=i)$ : $\frac{1}{10}$ sur la diagonale, $\frac{3}{10}$ ailleurs (les trois $j\neq i$ sont équiprobables).

> [!INDICATION]
> La formule des probabilités totales conditionnellement à $X_0$ donne $(P_1)_j=\sum_i q_{ji}(P_0)_i$ : reconnaître $P_1=QP_0$, puis itérer.

#### Solution
La matrice de transition est :
$$
\boxed{Q=\begin{pmatrix}1/10&3/10&3/10&3/10\\ 3/10&1/10&3/10&3/10\\ 3/10&3/10&1/10&3/10\\ 3/10&3/10&3/10&1/10\end{pmatrix}}.
$$
La formule des probabilités totales donne $(P_1)_j=\sum_{i=1}^4 q_{ji}(P_0)_i$, soit $P_1=QP_0$, puis par récurrence :
$$
\boxed{P_n=Q^nP_0\quad\text{pour tout }n\in\mathbb{N}}.
$$

### Q19
> [!INDICATION]
> Chercher $\Pi$ uniforme (par symétrie du problème) et vérifier $Q\Pi=\Pi$. Pour l'unicité, utiliser le résultat de la partie II : $Q$ est strictement stochastique, donc $\dim\ker(Q-I_4)=1$.

#### Solution
Posons $\Pi=\frac14 e$ avec $e=(1,1,1,1)^T$. Chaque ligne de $Q$ somme à 1, donc $Q\Pi=\Pi$. La matrice $Q$ est strictement stochastique, donc $\dim\ker(Q-I_4)=1$ (Q16) ; comme $\Pi\neq0$ appartient à ce noyau, $\ker(Q-I_4)=\mathbb{R}\Pi$. Les conditions $p_i\ge 0$ et $\sum_i p_i=1$ sélectionnent alors un unique vecteur :
$$
\boxed{\Pi=\begin{pmatrix}1/4\\1/4\\1/4\\1/4\end{pmatrix}}.
$$

> [!METHODE]
> Unicité d'une probabilité invariante : dès que $\dim\ker(Q-I)=1$, il y a au plus une probabilité invariante. L'existence est donnée ici par la stricte stochasticité (vecteur positif dans le noyau).

### Q20
> [!INDICATION]
> « Sans calcul » : reconnaître une propriété de symétrie de $Q$ et invoquer le théorème spectral.

#### Solution
$Q$ est réelle symétrique ($q_{ij}=q_{ji}$ pour tous $i,j$), donc d'après le théorème spectral elle est diagonalisable dans une base orthonormée de $\mathbb{R}^4$ :
$$
\boxed{Q\text{ est diagonalisable sur }\mathbb{R}}.
$$

### Q21
> [!INDICATION]
> Mettre $Q$ sous la forme $\alpha J_4+\beta I_4$ (où $J_4$ est la matrice de coefficients tous égaux à 1). Quels sont les vecteurs propres et valeurs propres de $J_4$ ?

> [!INDICATION]
> En déduire le spectre de $Q$ et les sous-espaces propres : $e$ pour la valeur propre 1, et le sous-espace $e^\perp$ pour l'autre.

#### Solution
On écrit $Q=\frac{3}{10}J_4-\frac{1}{5}I_4$. Les valeurs propres de $J_4$ sont $4$ (vecteur propre $e$) et $0$ (multiplicité 3, sur $e^\perp$). Il vient :
$$
\boxed{\mathrm{Sp}(Q)=\left\{1,-\frac15\right\}}
$$
$$
\boxed{E_1=\mathrm{Vect}(e)}
$$
$$
\boxed{E_{-1/5}=e^{\perp}=\Bigl\{x\in\mathbb{R}^4:\sum_{i=1}^4x_i=0\Bigr\},\quad\dim E_{-1/5}=3}.
$$

> [!PIEGE]
> Ne pas confondre $J_4$ (tous coefficients 1, de rang 1) avec $I_4$ : c'est la décomposition $Q=\frac{3}{10}J_4-\frac15 I_4$ qui rend le spectre lisible.

### Q22
> [!INDICATION]
> Écrire la décomposition spectrale $Q=P+\mu(I-P)$ où $P$ est la projection sur $E_1$ et $\mu=-\frac15$ ; alors $Q^p=P+\mu^p(I-P)$. Identifier $P=\frac14 J_4$.

> [!INDICATION]
> La limite est $R=P=\frac14 J_4$ (matrice à lignes $\Pi^T$). La vitesse est géométrique de raison $|\mu|=\frac15$. Pour la loi, écrire $P_n=Q^nP_0$ et passer à la limite.

#### Solution
Notons $P=\frac14 J_4$ la projection orthogonale sur $E_1=\mathrm{Vect}(e)$. La décomposition spectrale de $Q$ donne, pour tout $p$ :
$$
Q^p=P+\left(-\frac15\right)^p(I_4-P)=\frac14 J_4+\left(-\frac15\right)^p\left(I_4-\frac14 J_4\right).
$$
Donc $Q^p$ converge vers $R=\frac14 J_4$, dont chaque ligne est $\Pi^T$ :
$$
\boxed{R=\frac14 J_4=\begin{pmatrix}1/4&1/4&1/4&1/4\\ 1/4&1/4&1/4&1/4\\ 1/4&1/4&1/4&1/4\\ 1/4&1/4&1/4&1/4\end{pmatrix}=e\,\Pi^T}.
$$
De plus, pour toute norme matricielle (par équivalence des normes) :
$$
\|Q^p-R\|=\left(\frac15\right)^p\Bigl\|I_4-\frac14 J_4\Bigr\|=O(r^p)\quad\text{avec }r=\frac15\in\,]0,1[.
$$
Enfin $P_n=Q^nP_0\to RP_0=e\,\Pi^TP_0=\Pi$ car $\sum_i(P_0)_i=1$ : **la limite est $\Pi$, indépendante de la loi initiale $P_0$**. Interprétation : au bout d'un temps long, la particule est équirépartie sur les quatre points quelle que soit sa position de départ — la chaîne oublie ses conditions initiales, et $\Pi$ est sa loi stationnaire.

> [!METHODE]
> Chaîne de Markov ergodique : si $Q$ est strictement stochastique, $Q^p$ converge vers la matrice à lignes identiques $\Pi^T$, et la loi au rang $n$ tend vers $\Pi$ quelle que soit la loi initiale. Ici la vitesse est explicite : $O((1/5)^p)$.

#### Compléments de cours — Partie III (chaînes de Markov finies, probabilité invariante)

**Matrice de transition et lois.** Si $q_{ij}=\mathbb{P}(X_{n+1}=j\mid X_n=i)$, alors la loi $P_n$ (vecteur colonne) vérifie $P_{n+1}=QP_n$, donc $P_n=Q^nP_0$. **Probabilité invariante** : vecteur $\Pi\ge 0$, $\sum_i\Pi_i=1$, tel que $Q\Pi=\Pi$ ; c'est un point fixe de l'application loi $\mapsto Q\times$loi.

**Diagonalisation d'une matrice symétrique.** $Q$ réelle symétrique $\Rightarrow$ diagonalisable dans une base orthonormée de $\mathbb{R}^n$ (théorème spectral). Ici $Q=\frac{3}{10}J_4-\frac15 I_4$ commute avec $J_4$, de spectre $\{4,0\}$, d'où $\mathrm{Sp}(Q)=\{1,-\frac15\}$ avec $E_1=\mathrm{Vect}(e)$ et $E_{-1/5}=e^\perp$.

**Convergence.** Si $Q=P+\mu(I-P)$ avec $P$ projection sur $E_1$ et $|\mu|<1$, alors $Q^p\to P$ à vitesse géométrique $O(|\mu|^p)$, et $P_n=Q^nP_0\to P P_0=\Pi$ (car $\Pi^TP_0=1$). Interprétation : oubli des conditions initiales, loi stationnaire $\Pi$.

## Partie IV — Puissances d'une matrice stochastique

Dernière partie : preuve directe (sans réduction) que $A^p$ converge quand $A$ est strictement stochastique. On fixe une colonne $j$ et on suit le min $m_j^{(p)}$ et le max $M_j^{(p)}$ des coefficients de cette colonne dans $A^p$ : Q23 les encadre, Q24 les fait progresser d'au moins $m$ fois l'écart, Q25 en déduit une contraction de facteur $1-2m$, Q26 conclut par le théorème des suites adjacentes, Q27 par encadrement. **Rappels de cours** : $A^{p+1}=AA^p$, donc $a_{ij}^{(p+1)}=\sum_k a_{ik}a_{kj}^{(p)}$ ; les lignes de $A$ somment à 1 et $a_{ik}\ge m$ ; suites adjacentes : l'une croissante, l'autre décroissante, différence tendant vers 0 $\Rightarrow$ même limite.

### Q23
> [!INDICATION]
> $A^p$ est strictement stochastique (récurrence + Q10), donc ses coefficients sont $>0$. Écrire $a_{ij}^{(p+1)}=\sum_k a_{ik}a_{kj}^{(p)}$ (produit $A\times A^p$) et encadrer chaque $a_{kj}^{(p)}$ par $m_j^{(p)}$ et $M_j^{(p)}$, sachant que $\sum_k a_{ik}=1$.

#### Solution
Par récurrence et Q10, $A^p$ est strictement stochastique pour tout $p$, donc $a_{ij}^{(p)}>0$. Comme $A^{p+1}=AA^p$ :
$$
a_{ij}^{(p+1)}=\sum_{k=1}^n a_{ik}a_{kj}^{(p)}.
$$
Or $\sum_k a_{ik}=1$ et $m_j^{(p)}\le a_{kj}^{(p)}\le M_j^{(p)}$ pour tout $k$, donc pour tout $i$ :
$$
m_j^{(p)}\le a_{ij}^{(p+1)}\le M_j^{(p)}.
$$
En passant au min et au max sur $i$ :
$$
\boxed{0<m_j^{(p)}\le m_j^{(p+1)}\le M_j^{(p+1)}\le M_j^{(p)}}.
$$

> [!METHODE]
> Pour encadrer les coefficients d'un produit $AA^p$, écrire le produit dans ce sens (ligne de $A$ × colonne de $A^p$) : la somme des $a_{ik}$ vaut 1, ce qui permet d'encadrer la moyenne pondérée.

### Q24
> [!INDICATION]
> Pour minorer $a_{ij}^{(p+1)}$, isoler dans la somme le terme $k_0$ où $a_{k_0j}^{(p)}=M_j^{(p)}$, minorer les autres par $m_j^{(p)}$, et utiliser $\sum_k a_{ik}=1$ ; conclure avec $a_{ik_0}\ge m$.

> [!INDICATION]
> Pour majorer, isoler le terme $k_1$ où $a_{k_1j}^{(p)}=m_j^{(p)}$ et majorer les autres par $M_j^{(p)}$ : on obtient une majoration de $M_j^{(p+1)}$.

#### Solution
Fixons $p\ge 1$ et $j$. Soit $k_0$ tel que $a_{k_0j}^{(p)}=M_j^{(p)}$. Pour tout $i$, comme $a_{ik}\ge m$ pour tout $k$ et $a_{kj}^{(p)}\ge m_j^{(p)}$ pour $k\neq k_0$ :
$$
a_{ij}^{(p+1)}=\sum_{k=1}^n a_{ik}a_{kj}^{(p)}\ge a_{ik_0}M_j^{(p)}+\bigl(1-a_{ik_0}\bigr)m_j^{(p)}=m_j^{(p)}+a_{ik_0}\bigl(M_j^{(p)}-m_j^{(p)}\bigr)\ge m_j^{(p)}+m\bigl(M_j^{(p)}-m_j^{(p)}\bigr).
$$
En passant au min sur $i$ :
$$
\boxed{m_j^{(p+1)}-m_j^{(p)}\ge m\bigl(M_j^{(p)}-m_j^{(p)}\bigr)}.
$$
Soit maintenant $k_1$ tel que $a_{k_1j}^{(p)}=m_j^{(p)}$. Pour tout $i$, comme $a_{kj}^{(p)}\le M_j^{(p)}$ pour $k\neq k_1$ :
$$
a_{ij}^{(p+1)}\le a_{ik_1}m_j^{(p)}+\bigl(1-a_{ik_1}\bigr)M_j^{(p)}=M_j^{(p)}-a_{ik_1}\bigl(M_j^{(p)}-m_j^{(p)}\bigr)\le M_j^{(p)}-m\bigl(M_j^{(p)}-m_j^{(p)}\bigr).
$$
D'où :
$$
\boxed{M_j^{(p)}-M_j^{(p+1)}\ge m\bigl(M_j^{(p)}-m_j^{(p)}\bigr)}.
$$

> [!PIEGE]
> Le « $m$ » qui apparaît est le min **global** des coefficients de $A$ (positif car $A$ strictement stochastique) : c'est lui qui quantifie le mélange des lignes à chaque itération.

### Q25
> [!INDICATION]
> Retrancher membre à membre les deux inégalités de Q24 : les deux membres de gauche se télescopent en $M_j^{(p+1)}-m_j^{(p+1)}$.

#### Solution
En retranchant membre à membre les deux inégalités de Q24 :
$$
M_j^{(p+1)}-m_j^{(p+1)}\le\bigl(M_j^{(p)}-m_j^{(p)}\bigr)-2m\bigl(M_j^{(p)}-m_j^{(p)}\bigr),
$$
$$
\boxed{M_j^{(p+1)}-m_j^{(p+1)}\le(1-2m)\bigl(M_j^{(p)}-m_j^{(p)}\bigr)}.
$$
(On a bien $1-2m\ge 0$ car $m\le\frac1n\le\frac12$ : les $n$ coefficients d'une ligne, tous $\ge m$, somment à 1.)

> [!METHODE]
> C'est une **contraction** : l'amplitude de la colonne $j$ est multipliée par au plus $1-2m<1$ à chaque puissance. C'est le cœur de la preuve de convergence.

### Q26
> [!INDICATION]
> Vérifier les trois conditions des suites adjacentes avec Q23 (monotonie, ordre) et Q25 (différence tend vers 0 par récurrence, car $0\le 1-2m<1$).

#### Solution
D'après Q23, $(m_j^{(p)})_p$ est croissante, $(M_j^{(p)})_p$ est décroissante, et $m_j^{(p)}\le M_j^{(p)}$. Par récurrence à partir de Q25 :
$$
0\le M_j^{(p)}-m_j^{(p)}\le(1-2m)^p\bigl(M_j^{(0)}-m_j^{(0)}\bigr)\le(1-2m)^p
$$
(car $0\le a_{kj}\le 1$). Or $m>0$ donne $1-2m<1$ (et $1-2m\ge 0$), donc $(1-2m)^p\to 0$. **Les deux suites sont adjacentes** : elles convergent vers une même limite $\ell_j$.

### Q27
> [!INDICATION]
> Chaque coefficient $a_{ij}^{(p)}$ de la colonne $j$ est encadré par $m_j^{(p)}$ et $M_j^{(p)}$, qui tendent vers $\ell_j$ : conclure par le théorème d'encadrement, puis vérifier que la limite est stochastique et à lignes identiques.

#### Solution
Pour tous $i,j$, l'encadrement $m_j^{(p)}\le a_{ij}^{(p)}\le M_j^{(p)}$ et Q26 donnent par encadrement :
$$
a_{ij}^{(p)}\xrightarrow[p\to\infty]{}\ell_j.
$$
Ainsi :
$$
\boxed{A^p\xrightarrow[p\to\infty]{}L=(\ell_j)_{1\le i,j\le n}},
$$
où toutes les lignes de $L$ sont identiques, égales à $(\ell_1,\dots,\ell_n)$. Enfin $L$ est stochastique : ses coefficients sont limites de coefficients strictement positifs (en fait $a_{ij}^{(p)}\ge m_j^{(1)}\ge m>0$) et chaque ligne somme à 1 par passage à la limite.

> [!METHODE]
> C'est le **théorème ergodique des chaînes de Markov finies** (version Doeblin) : une matrice strictement stochastique a une unique probabilité invariante strictement positive, et $A^p$ converge vers la matrice à lignes identiques $\Pi^T$. La partie IV en est une preuve élémentaire, colonne par colonne.

#### Compléments de cours — Partie IV (convergence des puissances d'une matrice strictement stochastique)

**Encadrement colonne par colonne.** Pour $A$ strictement stochastique et $m=\min a_{ij}>0$, les coefficients de la colonne $j$ de $A^p$ restent dans $[m_j^{(p)},M_j^{(p)}]$ avec $m_j^{(p)}\nearrow$, $M_j^{(p)}\searrow$ (Q23). Chaque itération mélange les lignes : $m_j^{(p+1)}-m_j^{(p)}\ge m(M_j^{(p)}-m_j^{(p)})$ et $M_j^{(p)}-M_j^{(p+1)}\ge m(M_j^{(p)}-m_j^{(p)})$ (Q24), d'où la contraction $M_j^{(p+1)}-m_j^{(p+1)}\le(1-2m)(M_j^{(p)}-m_j^{(p)})$ (Q25). Comme $m\le 1/n$, on a $1-2m\in[0,1[$, donc l'écart tend vers 0 géométriquement (Q26). **Conclusion** : $A^p$ converge vers une matrice stochastique $L$ dont toutes les lignes sont identiques (Q27) ; chaque ligne est la probabilité invariante de la chaîne.

## Bilan

**Méthodes à retenir** :

- **Diagonalisation 2×2 et puissances** : $A(\alpha,\beta)$ a pour valeurs propres 1 et $\lambda=1-\alpha-\beta$ ; $A^p$ explicite (Q2–Q3) ; convergence si $|\lambda|<1$, divergence oscillante pour $(\alpha,\beta)=(1,1)$ (Q4).
- **Chaînes de Markov à deux états** : loi itérée par la matrice de transition (Q5) ; $\mathbb{P}(X_n=X_0)\ge r+(1-r)\lambda^n$ ; indépendance des bits $\Rightarrow$ puissance $\ell$ (Q6) ; cas symétrique $\alpha=\beta$ : égalité et taille critique $n_c=\lceil\ln(2(1-\varepsilon)^{1/\ell}-1)/\ln|1-2\alpha|\rceil$ (Q7, avec la condition $\varepsilon<1-2^{-\ell}$).
- **Matrices stochastiques générales** : $Ae=e$ (Q9), stabilité par produit (Q10), $\|A^px\|_\infty\le\|x\|_\infty$ et $\rho(A)=1$ (Q11–Q12), lemme et disques de Gershgorin (Q13), diagonale strictement dominante $\Rightarrow$ inversible (Q14), stricte stochasticité $\Rightarrow$ $\mathrm{rg}(A-I)=n-1$ et valeurs propres $\lambda\neq1$ de module $<1$ (Q15–Q17).
- **Probabilité invariante** : marche sur 4 points, $Q=\frac{3}{10}J_4-\frac15 I_4$ symétrique, spectre $\{1,-\frac15\}$, $\Pi$ uniforme (Q18–Q21), $Q^p\to\frac14 J_4$ à vitesse $O((1/5)^p)$, loi limite indépendante de $P_0$ (Q22).
- **Convergence des puissances** : contraction colonne par colonne de facteur $1-2m$, suites adjacentes, $A^p\to L$ stochastique à lignes identiques (Q23–Q27).

**Pré-requis à revoir** : réduction d'endomorphismes en dimension 2, norme subordonnée $\|\cdot\|_\infty$ et rayon spectral, théorème du rang, inégalité triangulaire et suites adjacentes, chaînes de Markov finies (matrice de transition, probabilité invariante, théorème spectral pour les matrices symétriques).

**Questions classiques transposables à d'autres sujets** : Q2–Q3 (diagonalisation et puissances d'une matrice 2×2), Q5 (matrice de transition d'une chaîne à deux états), Q11–Q12 (rayon spectral d'une matrice stochastique), Q13–Q14 (Gershgorin et dominance diagonale), Q15–Q17 (valeur propre 1 simple d'une matrice strictement stochastique), Q21–Q22 (spectre de $aJ+bI$ et convergence géométrique), Q24–Q27 (preuve de Doeblin par contraction).

**Limites de la source** : le symbole $\ell$ (longueur du message binaire) est illisible dans l'extraction texte et a été reconstruit du contexte ; en Q7, l'expression « pour tout $\varepsilon\in\,]0,1[$ » a été lue avec la condition $\varepsilon<1-2^{-\ell}$, seule compatible avec la limite $1-2^{-\ell}$ de la probabilité d'erreur (imprécision d'énoncé signalée, conformément au N.B. du sujet). Aucune figure n'était nécessaire.
