# CCINP PSI — Maths 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Mathématiques du concours CCINP, filière PSI, session 2016 (PSIMA02, mardi 3 mai, 14 h – 18 h, calculatrices autorisées). Le sujet est un problème de 27 questions en quatre parties, consacré à l'étude des **puissances d'une matrice stochastique** :

- **Partie I — Cas n = 2 (Q1–Q7)** : diagonalisation explicite de $A(\alpha,\beta)=\begin{pmatrix}1-\alpha&\alpha\\ \beta&1-\beta\end{pmatrix}$, calcul de $A^p$, limite de la suite des puissances, puis application à la transmission d'un message binaire de longueur $\ell$ dans un réseau de relais (chaîne de Markov à deux états) ;
- **Partie II — Spectre des matrices stochastiques (Q8–Q17)** : coefficients, stabilité par produit, norme infinie, rayon spectral $\rho(A)=1$, disques de Gershgorin, matrices à diagonale strictement dominante, et pour une matrice strictement stochastique, rang de $A-I_n$ et valeurs propres autres que 1 de module strictement inférieur à 1 ;
- **Partie III — Probabilité invariante (Q18–Q22)** : marche d'une particule sur quatre points, matrice de transition $Q$, probabilité invariante $\Pi$, diagonalisabilité, convergence de $Q^p$ et limite de la loi ;
- **Partie IV — Puissances d'une matrice strictement stochastique (Q23–Q27)** : encadrement colonne par colonne des coefficients de $A^p$, minoration des écarts, contraction de facteur $1-2m$, suites adjacentes, convergence vers une matrice stochastique à lignes identiques.

Notations de l'énoncé : $\|x\|_\infty=\max_i|x_i|$, $\rho(A)=\max\{ |\lambda| : \lambda\in\mathrm{Sp}(A)\}$. **Limite de la source** : le sujet a été extrait en texte brut ; la longueur du message de la partie I.2 (notée $\ell$ dans ce corrigé) et quelques exposants sont illisibles dans le fichier mais déductibles du contexte. Aucune figure n'est nécessaire.

## Partie I — Cas n = 2

On fixe $\alpha,\beta\in[0,1]$ avec $(\alpha,\beta)\neq(0,0)$, on note $A(\alpha,\beta)=\begin{pmatrix}1-\alpha&\alpha\\ \beta&1-\beta\end{pmatrix}$ et $\lambda=1-(\alpha+\beta)$.

### Q1
#### Solution
Chaque ligne de $A(\alpha,\beta)$ somme à 1 :
$$
A(\alpha,\beta)\begin{pmatrix}1\\1\end{pmatrix}=\begin{pmatrix}(1-\alpha)+\alpha\\ \beta+(1-\beta)\end{pmatrix}=\begin{pmatrix}1\\1\end{pmatrix}.
$$
Donc $1\in\mathrm{Sp}(A(\alpha,\beta))$. De plus $A-I_2=\begin{pmatrix}-\alpha&\alpha\\ \beta&-\beta\end{pmatrix}$ a ses deux lignes non nulles et proportionnelles puisque $(\alpha,\beta)\neq(0,0)$, donc son rang vaut 1 et :
$$
\boxed{E_1=\ker\bigl(A(\alpha,\beta)-I_2\bigr)=\mathrm{Vect}\begin{pmatrix}1\\1\end{pmatrix}}.
$$

### Q2
#### Solution
Le polynôme caractéristique vaut :
$$
\chi_A(X)=\det\begin{pmatrix}1-\alpha-X&\alpha\\ \beta&1-\beta-X\end{pmatrix}=(1-\alpha-X)(1-\beta-X)-\alpha\beta=(X-1)(X-\lambda).
$$
Comme $(\alpha,\beta)\neq(0,0)$, on a $\lambda\neq 1$ : les deux valeurs propres $1$ et $\lambda$ sont réelles et distinctes, donc $A(\alpha,\beta)$ est diagonalisable dans $M_2(\mathbb{R})$. Un vecteur propre associé à $\lambda$ est $(\alpha,-\beta)$, car $A-\lambda I_2=\begin{pmatrix}\beta&\alpha\\ \beta&\alpha\end{pmatrix}$. Avec
$$
P=\begin{pmatrix}1&\alpha\\ 1&-\beta\end{pmatrix},\qquad \det P=-(\alpha+\beta)\neq 0,
$$
on obtient la diagonalisation :
$$
\boxed{A(\alpha,\beta)=P\begin{pmatrix}1&0\\0&\lambda\end{pmatrix}P^{-1},\qquad P^{-1}=\frac{1}{\alpha+\beta}\begin{pmatrix}\beta&\alpha\\ 1&-1\end{pmatrix}}.
$$

### Q3
#### Solution
Par diagonalisation, pour tout $p\in\mathbb{N}$ :
$$
A(\alpha,\beta)^p=P\begin{pmatrix}1&0\\0&\lambda^p\end{pmatrix}P^{-1}.
$$
En effectuant le produit matriciel :
$$
\boxed{A(\alpha,\beta)^p=\frac{1}{\alpha+\beta}\begin{pmatrix}\beta+\alpha\lambda^p&\alpha(1-\lambda^p)\\ \beta(1-\lambda^p)&\alpha+\beta\lambda^p\end{pmatrix}}.
$$

### Q4
#### Solution
Si $(\alpha,\beta)\neq(1,1)$, alors $\alpha+\beta\in\,]0,2[$, donc $|\lambda|=|1-\alpha-\beta|<1$ et $\lambda^p\to 0$ quand $p\to\infty$. Par Q3 :
$$
\boxed{L(\alpha,\beta)=\lim_{p\to\infty}A(\alpha,\beta)^p=\frac{1}{\alpha+\beta}\begin{pmatrix}\beta&\alpha\\ \beta&\alpha\end{pmatrix}}.
$$
Si $(\alpha,\beta)=(1,1)$, alors $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ et $\lambda=-1$ : $A^p=A$ si $p$ est impair, $A^p=I_2$ si $p$ est pair. **La suite $(A^p)$ diverge** (elle admet deux valeurs d'adhérence).

**I.2 — Application (transmission d'un message binaire).** Désormais $\alpha,\beta\in\,]0,1[$ ; le message binaire a une longueur $\ell$ fixée.

### Q5
#### Solution
À chaque relais, un $0$ est transmis en $0$ avec probabilité $1-\alpha$ et en $1$ avec probabilité $\alpha$ ; un $1$ est transmis en $0$ avec probabilité $\beta$ et en $1$ avec probabilité $1-\beta$. La loi du bit en sortie du relais $n+1$ s'obtient donc par :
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

### Q6
#### Solution
Les relais sont indépendants et les erreurs sur les bits sont indépendantes, donc conditionnellement à $X_0=x_0$ :
$$
\mathbb{P}(X_n=x_0\mid X_0=x_0)=\prod_{k=1}^{\ell}\mathbb{P}(X_n^k=x_0^k\mid X_0^k=x_0^k).
$$
Chaque facteur majore $r+(1-r)\lambda^n>0$ d'après Q5, donc :
$$
\boxed{Q_n=\mathbb{P}(X_n=X_0)\ge\left(r+(1-r)(1-\alpha-\beta)^n\right)^{\ell}}.
$$

### Q7
#### Solution
Si $\alpha=\beta$, alors $r=\frac12$, $\lambda=1-2\alpha$, et $A$ est symétrique : les deux probabilités conditionnelles de Q5 sont égales à $\frac{1+\lambda^n}{2}$. L'inégalité de Q6 est donc une **égalité** :
$$
Q_n=\left(\frac{1+(1-2\alpha)^n}{2}\right)^{\ell}.
$$
La probabilité d'obtenir un message erroné au $n$-ième relais vaut $e_n=1-Q_n$, et comme $\lambda^n\le|\lambda|^n$ :
$$
e_n\ge 1-\left(\frac{1+|1-2\alpha|^n}{2}\right)^{\ell}.
$$
Puisque $\alpha\in\,]0,1[$, on a $|1-2\alpha|\in\,]0,1[$, donc le membre de droite tend vers $1-2^{-\ell}$. Pour $\varepsilon\in\,]0,1[$ tel que $\varepsilon<1-2^{-\ell}$ (condition nécessaire pour que $e_n\ge\varepsilon$ pour tout $n$ assez grand, car $\liminf e_n=1-2^{-\ell}$), on pose :
$$
\boxed{n_c=\left\lceil\frac{\ln\!\bigl(2(1-\varepsilon)^{1/\ell}-1\bigr)}{\ln|1-2\alpha|}\right\rceil},
$$
et alors $e_n\ge\varepsilon$ pour tout $n\ge n_c$. (Pour $\varepsilon\ge 1-2^{-\ell}$, un tel $n_c$ n'existe pas pour tout $n\ge n_c$ : l'énoncé se lit avec $\varepsilon<1-2^{-\ell}$, seuil asymptotique de la probabilité d'erreur.)

## Partie II — Spectre des matrices stochastiques

Rappel : $A=(a_{ij})\in M_n(\mathbb{R})$, $n\ge 2$, est stochastique si $a_{ij}\ge 0$ et $\sum_{j=1}^n a_{ij}=1$ pour tout $i$ ; strictement stochastique si de plus $a_{ij}>0$.

### Q8
#### Solution
$a_{ij}\ge 0$ et $\sum_j a_{ij}=1$ (somme de $n$ termes positifs) entraînent $0\le a_{ij}\le 1$. Dans le cas strictement stochastique, $a_{ij}>0$ et $n\ge 2$ donnent $a_{ij}<1$ (sinon la somme de $n$ termes strictement positifs dépasserait 1) :
$$
\boxed{0\le a_{ij}\le 1\quad\text{et, strictement : }\quad 0<a_{ij}<1}.
$$

### Q9
#### Solution
Soit $e=(1,\dots,1)^T\in\mathbb{R}^n$. On a $(Ae)_i=\sum_{j=1}^n a_{ij}$, donc :
$$
Ae=e\iff\forall i\in\{1,\dots,n\},\ \sum_{j=1}^n a_{ij}=1.
$$
Ainsi, une matrice $A$ à coefficients positifs est stochastique si et seulement si $Ae=e$, c'est-à-dire si et seulement si $1$ est valeur propre de $A$ et $e$ est un vecteur propre associé.

### Q10
#### Solution
Soient $A,B$ stochastiques. Pour tous $i,j$ : $(AB)_{ij}=\sum_k a_{ik}b_{kj}\ge 0$ [resp. $>0$]. De plus, en échangeant les sommations :
$$
\sum_{j=1}^n(AB)_{ij}=\sum_{k=1}^n a_{ik}\Bigl(\sum_{j=1}^n b_{kj}\Bigr)=\sum_{k=1}^n a_{ik}=1.
$$
Donc $AB$ est stochastique [resp. strictement stochastique].

### Q11
#### Solution
Pour $x\in\mathbb{C}^n$ :
$$
\|Ax\|_\infty=\max_i\Bigl|\sum_{j=1}^n a_{ij}x_j\Bigr|\le\max_i\sum_{j=1}^n a_{ij}|x_j|\le\max_i\Bigl(\sum_{j=1}^n a_{ij}\Bigr)\|x\|_\infty=\|x\|_\infty.
$$
Par récurrence immédiate, pour tout $p\in\mathbb{N}$ :
$$
\boxed{\forall x\in\mathbb{C}^n,\ \forall p\in\mathbb{N},\ \|A^px\|_\infty\le\|x\|_\infty}.
$$

### Q12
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

### Q14
#### Solution
Supposons $Ax=0$ avec $x\neq 0$, et choisissons $i$ tel que $|x_i|=\|x\|_\infty>0$. Alors :
$$
|a_{ii}|\,|x_i|=\Bigl|\sum_{j\neq i}a_{ij}x_j\Bigr|\le\sum_{j\neq i}|a_{ij}|\,|x_i|<|a_{ii}|\,|x_i|,
$$
contradiction. Donc $\ker A=\{0\}$ : la matrice $A$ est inversible.

### Q15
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

### Q16
#### Solution
Par le théorème du rang :
$$
\boxed{\dim\ker(A-I_n)=n-\mathrm{rg}(A-I_n)=1}.
$$

### Q17
#### Solution
Soit $\lambda\in\mathrm{Sp}(A)\setminus\{1\}$ et $x\neq 0$ vecteur propre. Avec l'indice $i$ de Q13, comme $a_{ij}\ge 0$ et $\sum_j a_{ij}=1$ :
$$
|\lambda-a_{ii}|\le\sum_{j\neq i}a_{ij}=1-a_{ii}.
$$
Alors $|\lambda|\le|\lambda-a_{ii}|+a_{ii}\le 1$. Si $|\lambda|=1$, il y a égalité dans les deux inégalités : $|
\lambda-a_{ii}|=1-a_{ii}$ et l'égalité dans l'inégalité triangulaire $|\lambda|=|(\lambda-a_{ii})+a_{ii}|$ impose que $\lambda-a_{ii}$ soit colinéaire positif de $a_{ii}>0$, donc $\lambda=a_{ii}+(1-a_{ii})=1$, contradiction. Ainsi :
$$
\boxed{\forall\lambda\in\mathrm{Sp}(A)\setminus\{1\},\ |\lambda|<1}.
$$

## Partie III — Probabilité invariante

Une particule se déplace chaque seconde sur quatre points numérotés de 1 à 4 : si elle est au point $i$, elle y reste avec probabilité $\frac{1}{10}$ et passe en chaque point $j\neq i$ de façon équiprobable (probabilité $\frac{3}{10}$ chacun).

### Q18
#### Solution
La matrice de transition est $Q=(q_{ij})$ avec $q_{ii}=\frac{1}{10}$ et $q_{ij}=\frac{3}{10}$ pour $j\neq i$ :
$$
\boxed{Q=\begin{pmatrix}1/10&3/10&3/10&3/10\\ 3/10&1/10&3/10&3/10\\ 3/10&3/10&1/10&3/10\\ 3/10&3/10&3/10&1/10\end{pmatrix}}.
$$
La formule des probabilités totales donne $(P_1)_j=\sum_{i=1}^4 q_{ji}(P_0)_i$, soit $P_1=QP_0$, puis par récurrence :
$$
\boxed{P_n=Q^nP_0\quad\text{pour tout }n\in\mathbb{N}}.
$$

### Q19
#### Solution
Posons $\Pi=\frac14 e$ avec $e=(1,1,1,1)^T$. Chaque ligne de $Q$ somme à 1, donc $Q\Pi=\Pi$. La matrice $Q$ est strictement stochastique, donc $\dim\ker(Q-I_4)=1$ (Q16) ; comme $\Pi\neq0$ appartient à ce noyau, $\ker(Q-I_4)=\mathbb{R}\Pi$. Les conditions $p_i\ge 0$ et $\sum_i p_i=1$ sélectionnent alors un unique vecteur :
$$
\boxed{\Pi=\begin{pmatrix}1/4\\1/4\\1/4\\1/4\end{pmatrix}}.
$$

### Q20
#### Solution
$Q$ est réelle symétrique ($q_{ij}=q_{ji}$ pour tous $i,j$), donc d'après le théorème spectral elle est diagonalisable dans une base orthonormée de $\mathbb{R}^4$ :
$$
\boxed{Q\text{ est diagonalisable sur }\mathbb{R}}.
$$

### Q21
#### Solution
On écrit $Q=\frac{3}{10}J_4-\frac{1}{5}I_4$, où $J_4$ est la matrice 4×4 dont tous les coefficients valent 1. Les valeurs propres de $J_4$ sont $4$ (vecteur propre $e$) et $0$ (multiplicité 3, sur $e^\perp$). Il vient :
$$
\boxed{\mathrm{Sp}(Q)=\left\{1,-\frac15\right\}}
$$
$$
\boxed{E_1=\mathrm{Vect}(e)}
$$
$$
\boxed{E_{-1/5}=e^{\perp}=\Bigl\{x\in\mathbb{R}^4:\sum_{i=1}^4x_i=0\Bigr\},\quad\dim E_{-1/5}=3}.
$$

### Q22
#### Solution
Notons $P=\frac14 J_4$ la projection orthogonale sur $E_1=\mathrm{Vect}(e)$. La décomposition spectrale de $Q$ donne, pour tout $p$ :
$$
Q^p=P+\left(-\frac15\right)^p(I_4-P)=\frac14 J_4+\left(-\frac15\right)^p\left(I_4-\frac14 J_4\right).
$$
Donc $Q^p$ converge vers la matrice $R=\frac14 J_4$, dont chaque ligne est $\Pi^T$ (tous les coefficients valent $\frac14$) :
$$
\boxed{R=\frac14 J_4=\begin{pmatrix}1/4&1/4&1/4&1/4\\ 1/4&1/4&1/4&1/4\\ 1/4&1/4&1/4&1/4\\ 1/4&1/4&1/4&1/4\end{pmatrix}=e\,\Pi^T}.
$$
De plus, pour toute norme matricielle (par équivalence des normes) :
$$
\|Q^p-R\|=\left(\frac15\right)^p\Bigl\|I_4-\frac14 J_4\Bigr\|=O(r^p)\quad\text{avec }r=\frac15\in\,]0,1[.
$$
Enfin $P_n=Q^nP_0\to RP_0=e\,\Pi^TP_0=\Pi$ car $\sum_i(P_0)_i=1$ : **la limite est $\Pi$, indépendante de la loi initiale $P_0$**. Interprétation : au bout d'un temps long, la particule est équirépartie sur les quatre points quelle que soit sa position de départ — la chaîne oublie ses conditions initiales, et $\Pi$ est sa loi stationnaire.

## Partie IV — Puissances d'une matrice stochastique

$A=(a_{ij})\in M_n(\mathbb{R})$ est strictement stochastique, $m=\min_{i,j}a_{ij}>0$, $A^p=\bigl(a_{ij}^{(p)}\bigr)$, et pour chaque colonne $j$ : $m_j^{(p)}=\min_k a_{kj}^{(p)}$, $M_j^{(p)}=\max_k a_{kj}^{(p)}$.

### Q23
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

### Q24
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

### Q25
#### Solution
En retranchant membre à membre les deux inégalités de Q24 :
$$
M_j^{(p+1)}-m_j^{(p+1)}\le\bigl(M_j^{(p)}-m_j^{(p)}\bigr)-2m\bigl(M_j^{(p)}-m_j^{(p)}\bigr),
$$
$$
\boxed{M_j^{(p+1)}-m_j^{(p+1)}\le(1-2m)\bigl(M_j^{(p)}-m_j^{(p)}\bigr)}.
$$
(On a bien $1-2m\ge 0$ car $m\le\frac1n\le\frac12$.)

### Q26
#### Solution
D'après Q23, $(m_j^{(p)})_p$ est croissante, $(M_j^{(p)})_p$ est décroissante, et $m_j^{(p)}\le M_j^{(p)}$. Par récurrence à partir de Q25 :
$$
0\le M_j^{(p)}-m_j^{(p)}\le(1-2m)^p\bigl(M_j^{(0)}-m_j^{(0)}\bigr)\le(1-2m)^p
$$
(car $0\le a_{kj}\le 1$). Or $m>0$ donne $1-2m<1$ (et $1-2m\ge 0$), donc $(1-2m)^p\to 0$. **Les deux suites sont adjacentes** : elles convergent vers une même limite $\ell_j$.

### Q27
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

## Bilan

- **Partie I** : pour $A(\alpha,\beta)$ stochastique 2×2, $\mathrm{Sp}=\{1,\lambda\}$ avec $\lambda=1-\alpha-\beta$ ; $A^p$ explicite ; convergence vers $L=\frac{1}{\alpha+\beta}\begin{pmatrix}\beta&\alpha\\\beta&\alpha\end{pmatrix}$ si $(\alpha,\beta)\neq(1,1)$ (divergence sinon, $\lambda=-1$). Chaîne de Markov binaire : $\mathbb{P}(X_n=X_0)\ge r+(1-r)\lambda^n$, et $Q_n\ge(\dots)^\ell$ par indépendance des bits ; cas $\alpha=\beta$ : égalité, taille critique $n_c$ explicite.
- **Partie II** : $\|A^px\|_\infty\le\|x\|_\infty$ et $\rho(A)=1$ ; disque de Gershgorin (Q13) ; diagonale strictement dominante → inversable ; pour $A$ strictement stochastique, $\mathrm{rg}(A-I)=n-1$, $\dim\ker(A-I)=1$, et toute valeur propre $\lambda\neq 1$ vérifie $|\lambda|<1$.
- **Partie III** : marche sur 4 points, $Q=\frac{3}{10}J_4-\frac15 I_4$ symétrique, $\mathrm{Sp}(Q)=\{1,-\frac15\}$, $\Pi$ uniforme, $Q^p\to\frac14 J_4$ à vitesse géométrique $O((1/5)^p)$, loi limite $\Pi$ indépendante de $P_0$.
- **Partie IV** : contraction colonne par colonne $M_j^{(p+1)}-m_j^{(p+1)}\le(1-2m)(M_j^{(p)}-m_j^{(p)})$, suites adjacentes, $A^p\to L$ stochastique à lignes identiques.
- **Limites de la source** : le symbole $\ell$ (longueur du message) est illisible dans l'extraction texte et a été reconstruit ; en Q7, la condition « pour tout $\varepsilon\in\,]0,1[$ » doit se lire $\varepsilon<1-2^{-\ell}$, seuil asymptotique de la probabilité d'erreur (imprécision d'énoncé signalée, conformément au N.B. du sujet).
