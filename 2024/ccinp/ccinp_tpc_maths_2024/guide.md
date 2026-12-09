# CCINP TPC — Maths 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Mathématiques du concours CCINP, filière TPC, session 2024 (TPC1M, durée 4 h, calculatrices autorisées). Le sujet comporte **deux exercices et un problème indépendants**, soit **26 questions** :

- **Exercice 1 (Q1–Q5)** : chaîne de Markov à trois états modélisant la couleur quotidienne d'un drapeau de baignade (vert V, jaune J, rouge R). On établit la récurrence $X_{n+1}=AX_n$, on détermine le spectre de $A$, on réduit $A$ sous forme de Jordan (non diagonalisable), on calcule $T^n$ par le binôme de Newton, puis les expressions explicites de $v_n$, $j_n$, $r_n$ et leur limite. Notions mobilisées : probabilités totales, valeurs propres, réduction, croissance comparée.
- **Exercice 2 (Q6–Q10)** : fonction impaire $2\pi$-périodique égale à $x(\pi-x)$ sur $[0,\pi]$. On calcule ses coefficients de Fourier (deux intégrations par parties), on discute la convergence (Dirichlet + convergence normale), puis on évalue la série en $x=\frac{\pi}{2}$ et on applique Parseval pour calculer $\sum 1/(2n+1)^6$ et $\sum 1/n^6$. Notions mobilisées : séries de Fourier, théorèmes de convergence, Parseval.
- **Problème (Q11–Q26)** : les polynômes de Tchebychev. Partie A : trigonométrie (formules de linéarisation). Partie B : le poids $\frac{1}{\sqrt{1-t^2}}$ définit un produit scalaire sur $\mathbb R[X]$. Partie C : $f_n(x)=\cos(n\arccos x)$ et la récurrence $T_{n+2}=2XT_{n+1}-T_n$. Partie D : orthogonalité via le changement de variable $t=\cos\theta$. Partie E : minimisation d'une intégrale à paramètres par projection orthogonale. Notions mobilisées : produit scalaire, changement de variable, bases orthogonales, projection.

**Difficulté et gestion du temps** : 4 h pour 26 questions, soit environ 9 minutes par question en moyenne. Les questions rapides et sûres sont Q1–Q2, Q6b–Q6c, Q9, Q10, Q14–Q15, Q19, Q24–Q26 ; ne pas les manquer. Les questions plus longues sont Q3 (réduction de Jordan), Q4 (calcul matriciel), Q22 et Q26. Le problème est très guidé : les questions préliminaires servent exactement aux suivantes.

**Limite de la source** : extraction en texte du sujet ; le graphe de transition de l'exercice 1 est illisible en tant qu'image, mais toutes les probabilités de transition figurent dans le texte, donc la matrice $A$ est entièrement déductible du texte. La matrice $T$ et le vecteur $e_3'$ de Q3 ont été restitués par cohérence avec les valeurs et vecteurs propres de Q2 (voir la revue).

## Exercice 1 — Drapeau de baignade (chaîne de Markov)

**Rappel de cours.** Une chaîne de Markov homogène à trois états est décrite par sa matrice de transition $A$ : le coefficient $A_{ij}$ est la probabilité de passer de l'état $j$ à l'état $i$ (les colonnes de $A$ sont des distributions de probabilité, de somme 1). Si $X_n$ est le vecteur des probabilités des trois états au jour $n$, alors $X_{n+1} = A X_n$, obtenu par la formule des probabilités totales avec le système complet des états au jour $n$. Une matrice stochastique admet toujours 1 comme valeur propre.

### Q1
> [!INDICATION]
> Prendre le système complet d'événements $(V_n, J_n, R_n)$ au jour $n$ et appliquer la formule des probabilités totales ; les probabilités de transition se lisent directement dans l'énoncé (le graphe est illisible mais inutile).

> [!INDICATION]
> Depuis V : $\frac{1}{2}$ vers V, $\frac{1}{4}$ vers J, le reste $\frac{1}{4}$ vers R. Depuis J : $\frac{1}{4}$ vers V, $\frac{1}{2}$ vers J, le reste $\frac{1}{4}$ vers R. Depuis R : $\frac{1}{2}$ vers V, $\frac{1}{2}$ vers R, et 0 vers J.

#### Solution

a) $(V_n, J_n, R_n)$ est un système complet d'événements. Par la formule des probabilités totales :

$$v_{n+1} = P(V_{n+1}\mid V_n)\,v_n + P(V_{n+1}\mid J_n)\,j_n + P(V_{n+1}\mid R_n)\,r_n$$

$$v_{n+1} = \frac{1}{2}v_n + \frac{1}{4}j_n + \frac{1}{2}r_n$$

b) De même :

$$j_{n+1} = \frac{1}{4}v_n + \frac{1}{2}j_n$$

$$r_{n+1} = \frac{1}{4}v_n + \frac{1}{4}j_n + \frac{1}{2}r_n$$

(Un drapeau rouge ne peut pas devenir jaune le lendemain : le coefficient de $r_n$ dans $j_{n+1}$ est nul.)

c) Le drapeau est vert le jour numéro 0 :

$$X_0 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}$$

et les relations de a) et b) s'écrivent matriciellement :

$$X_{n+1} = A X_n$$

$$A = \begin{pmatrix} \frac{1}{2} & \frac{1}{4} & \frac{1}{2} \\ \frac{1}{4} & \frac{1}{2} & 0 \\ \frac{1}{4} & \frac{1}{4} & \frac{1}{2} \end{pmatrix}$$

> [!METHODE]
> Pour une chaîne de Markov, la colonne $j$ de la matrice de transition est la distribution de probabilité de l'état au jour $n+1$ sachant qu'on est dans l'état $j$ au jour $n$ : chaque colonne somme à 1.

### Q2
> [!INDICATION]
> Calculer le polynôme caractéristique $\det(\lambda I - A)$ ; une valeur propre évidente existe car $A$ est stochastique (somme des colonnes = 1).

> [!INDICATION]
> Pour les sous-espaces propres, résoudre $(A-\lambda I)X = 0$ ; vérifier les dimensions pour conclure sur la diagonalisabilité.

#### Solution

a)

$$\chi_A(\lambda) = \det(\lambda I - A) = \det\begin{pmatrix} \lambda-\frac{1}{2} & -\frac{1}{4} & -\frac{1}{2} \\ -\frac{1}{4} & \lambda-\frac{1}{2} & 0 \\ -\frac{1}{4} & -\frac{1}{4} & \lambda-\frac{1}{2} \end{pmatrix} = (\lambda-1)\left(\lambda-\frac{1}{4}\right)^2$$

Valeurs propres : $\lambda_1 = 1$ (simple) et $\lambda_2 = \frac{1}{4}$ (double).

b) Pour $\lambda = 1$, $(A-I)X = 0$ équivaut à $x = 2y$ et $z = \frac{3}{2}y$ :

$$E_1 = \mathrm{vect}\left\{\begin{pmatrix} 4 \\ 2 \\ 3 \end{pmatrix}\right\}$$

Pour $\lambda = \frac{1}{4}$, $(A-\frac{1}{4}I)X = 0$ équivaut à $x + y = 0$ et $z = 0$ :

$$E_{1/4} = \mathrm{vect}\left\{\begin{pmatrix} 1 \\ -1 \\ 0 \end{pmatrix}\right\}$$

c) $\dim E_{1/4} = 1 < 2$ (multiplicité algébrique de $\frac{1}{4}$) : **$A$ n'est pas diagonalisable**.

> [!PIEGE]
> Ne pas confondre multiplicité algébrique (racine double de $\chi_A$) et dimension du sous-espace propre : c'est leur comparaison qui décide de la diagonalisabilité.

### Q3
> [!INDICATION]
> La colonne $k$ de la matrice de $f$ dans $B'$ est le vecteur des coordonnées de $f(e_k')$ dans $B'$ : lire $T$ colonne par colonne. Remarquer que $e_1'$ et $e_2'$ sont des vecteurs propres (Q2).

> [!INDICATION]
> La troisième colonne de $T$ impose $(A-\frac{1}{4}I)e_3' = 4e_2'$ ; poser $e_3' = (a,0,b)$ et résoudre ce système linéaire, puis vérifier que $B'$ est une base (déterminant non nul).

#### Solution

a) Les colonnes de $T$ donnent :

$$f(e_1') = e_1'$$

$$f(e_2') = \frac{1}{4}e_2'$$

$$f(e_3') = 4e_2' + \frac{1}{4}e_3'$$

Les deux premières relations sont acquises car $e_1'\in E_1$ et $e_2'\in E_{1/4}$. La troisième équivaut à $(A-\frac{1}{4}I)e_3' = 4e_2'$. Avec $e_3' = (a, 0, b)^T$ :

$$(A-\tfrac{1}{4}I)\begin{pmatrix} a \\ 0 \\ b \end{pmatrix} = \begin{pmatrix} \frac{a}{4}+\frac{b}{2} \\ \frac{a}{4} \\ \frac{a}{4}+\frac{b}{4} \end{pmatrix} = \begin{pmatrix} 4 \\ -4 \\ 0 \end{pmatrix}$$

d'où $a = -16$ et $b = 16$. De plus $\det(e_1', e_2', e_3') = -144 \neq 0$, donc $B'$ est bien une base de $\mathbb R^3$.

$$\boxed{a = -16}$$

$$\boxed{b = 16}$$

b) La matrice de passage de $B$ à $B'$ a pour colonnes les coordonnées de $e_1'$, $e_2'$, $e_3'$ dans $B$ :

$$Q = \begin{pmatrix} 4 & 1 & -16 \\ 2 & -1 & 0 \\ 3 & 0 & 16 \end{pmatrix}$$

$$\det Q = -144$$

$$Q^{-1} = \begin{pmatrix} \frac{1}{9} & \frac{1}{9} & \frac{1}{9} \\ \frac{2}{9} & -\frac{7}{9} & \frac{2}{9} \\ -\frac{1}{48} & -\frac{1}{48} & \frac{1}{24} \end{pmatrix}$$

c) On écrit $T = D + N$ avec

$$D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \frac{1}{4} & 0 \\ 0 & 0 & \frac{1}{4} \end{pmatrix}$$

$$N = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 4 \\ 0 & 0 & 0 \end{pmatrix}$$

$D$ et $N$ commutent ($DN = ND$) et $N^2 = 0$. Par le binôme de Newton, pour $n \geq 1$ :

$$T^n = D^n + n\,D^{n-1}N$$

$$T^n = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 4^{-n} & 16n\,4^{-n} \\ 0 & 0 & 4^{-n} \end{pmatrix}$$

(La formule vaut encore $I_3$ pour $n = 0$.)

> [!METHODE]
> Pour une matrice de Jordan $D+N$ avec $N$ nilpotente d'indice 2 et $DN=ND$, le binôme de Newton s'arrête : $(D+N)^n = D^n + nD^{n-1}N$. C'est la version matricielle de $(d+n)^2 = d^2 + 2dn + n^2$ avec $n^2 = 0$.

d) $A = QTQ^{-1}$, donc $A^n = QT^nQ^{-1}$ et :

$$X_n = A^n X_0 = Q\,T^n\,Q^{-1}X_0$$

### Q4
> [!INDICATION]
> Calculer d'abord $Q^{-1}X_0$ (c'est la première colonne de $Q^{-1}$ car $X_0 = (1,0,0)^T$), puis appliquer $T^n$ (Q3c), puis remultiplier par $Q$.

#### Solution

$$Q^{-1}X_0 = \begin{pmatrix} \frac{1}{9} \\ \frac{2}{9} \\ -\frac{1}{48} \end{pmatrix}$$

$$T^n Q^{-1}X_0 = \begin{pmatrix} \frac{1}{9} \\ \frac{2/9 - n/3}{4^n} \\ -\frac{1}{48\cdot 4^n} \end{pmatrix}$$

enfin $X_n = Q\,(T^nQ^{-1}X_0)$ :

$$\boxed{v_n = \frac{4}{9} + \frac{5-3n}{9\cdot 4^n}}$$

$$\boxed{j_n = \frac{2}{9} + \frac{3n-2}{9\cdot 4^n}}$$

$$\boxed{r_n = \frac{4^n-1}{3\cdot 4^n}}$$

> [!PIEGE]
> Ne pas oublier que $A^n = QT^nQ^{-1}$ et non $Q^{-1}T^nQ$ : l'ordre des facteurs compte. On vérifie que $v_n+j_n+r_n = 1$ et que $n=0$ redonne $(1,0,0)$.

### Q5
> [!INDICATION]
> Passer à la limite dans les formules de Q4 : comparer la croissance de $4^n$ et de $n$ (croissance comparée).

#### Solution

$\frac{5-3n}{4^n}\to 0$ et $\frac{3n-2}{4^n}\to 0$, donc :

$$\lim_{n\to+\infty} v_n = \frac{4}{9}$$

$$\lim_{n\to+\infty} j_n = \frac{2}{9}$$

$$\lim_{n\to+\infty} r_n = \frac{1}{3}$$

**Au bout d'un grand nombre de jours, le drapeau est le plus probablement vert** ($\frac{4}{9}\approx 0{,}44$, contre $\frac{1}{3}$ pour le rouge et $\frac{2}{9}$ pour le jaune).

> [!METHODE]
> La limite d'une chaîne de Markov ergodique est la distribution stationnaire $\pi$ (solution de $\pi A = \pi$, $\sum\pi_i = 1$) : ici $\pi = (\frac{4}{9}, \frac{2}{9}, \frac{1}{3})$, ce qui corrobore le résultat.

#### Compléments de cours — Exercice 1 (chaînes de Markov et réduction)

**Matrice de transition.** Pour une chaîne homogène à $p$ états, $A_{ij} = P(X_{n+1}=i \mid X_n = j)$ : les colonnes sommées valent 1, et $X_{n+1} = AX_n$. La matrice $A$ admet 1 comme valeur propre (le vecteur $(1,\ldots,1)$ est vecteur propre de $A^T$), et toutes ses valeurs propres sont de module $\leq 1$.

**Réduction de Jordan.** Si $A$ n'est pas diagonalisable, on cherche une base dans laquelle sa matrice est $T = D + N$, avec $D$ diagonale (les valeurs propres) et $N$ nilpotente ($N^k = 0$) ; ici $N^2 = 0$ et $DN = ND$, ce qui permet le binôme de Newton tronqué. La matrice de passage $Q$ a pour colonnes les vecteurs de la nouvelle base exprimés dans l'ancienne, et $A = QTQ^{-1}$.

**Comportement asymptotique.** Si la chaîne est ergodique (ici : en deux pas, tous les états communiquent), $A^n$ converge vers la matrice dont chaque colonne est la distribution stationnaire $\pi$ solution de $\pi A = \pi$ avec $\sum \pi_i = 1$. Ici $\pi = (\frac{4}{9}, \frac{2}{9}, \frac{1}{3})$.

## Exercice 2 — Série de Fourier de $x(\pi-x)$

**Rappel de cours.** Pour $f$ $2\pi$-périodique et $C^1$ par morceaux : $a_n = \frac{1}{\pi}\int_{-\pi}^{\pi}f(t)\cos(nt)\,dt$, $b_n = \frac{1}{\pi}\int_{-\pi}^{\pi}f(t)\sin(nt)\,dt$ ; si $f$ est impaire, tous les $a_n$ sont nuls et $b_n = \frac{2}{\pi}\int_0^\pi f(t)\sin(nt)\,dt$. Théorème de Dirichlet : convergence simple en tout point vers $\frac{f(x^+)+f(x^-)}{2}$. Si de plus $\sum(|a_n|+|b_n|)$ converge, la convergence est normale. Parseval : $\frac{1}{\pi}\int_{-\pi}^{\pi}f^2 = \frac{a_0^2}{2}+\sum(a_n^2+b_n^2)$.

### Q6
> [!INDICATION]
> a) Exploiter l'imparité et la $2\pi$-périodicité : il suffit de tracer la parabole sur $[0,\pi]$ et de compléter par symétrie centrale puis par périodicité ; repérer zéros, sommets, tangentes.

> [!INDICATION]
> b) Développer $t^2(\pi-t)^2$ et intégrer terme à terme (puissances de $\pi$).

> [!INDICATION]
> c) Deux intégrations par parties successives en intégrant $\sin(nt)$ (les termes de bord sont nuls car $t(\pi-t)$ s'annule en $0$ et $\pi$) ; il reste $\int \sin(nt)$.

#### Solution

a) Sur $[0,\pi]$, $f(x) = x(\pi-x)$ : parabole concave, nulle en $0$ et $\pi$, de sommet $(\frac{\pi}{2}, \frac{\pi^2}{4})$. Par imparité, sur $[-\pi,0]$ : $f(x) = x(\pi+x)$, minimum en $(-\frac{\pi}{2}, -\frac{\pi^2}{4})$ ; par $2\pi$-périodicité, le motif se répète. Sur $[-3\pi, 3\pi]$ : zéros en $k\pi$ ; maxima $\frac{\pi^2}{4}$ en $\frac{\pi}{2}+2k\pi$ ; minima $-\frac{\pi^2}{4}$ en $-\frac{\pi}{2}+2k\pi$. $f$ est continue et $C^1$ sur $\mathbb R$ ($C^2$ par morceaux).

```text
 f(x)
  π²/4 ┤    ●               ●               ●
      0 ┼──●───●─────────●───●─────────●───●───●──→ x
 -π²/4 ┤       ●         ●             ●
         -3π  -2π  -π   0   π   2π   3π   (arcs de parabole, schéma indicatif)
```

b)

$$\begin{aligned}
\int_0^\pi t^2(\pi-t)^2\,dt &= \int_0^\pi (\pi^2 t^2 - 2\pi t^3 + t^4)\,dt \\
&= \frac{\pi^5}{3} - \frac{\pi^5}{2} + \frac{\pi^5}{5} \\
&= \frac{\pi^5}{30}
\end{aligned}$$

$$\boxed{\alpha = \frac{1}{30}}$$

c) Avec $I_n = \int_0^\pi t(\pi-t)\sin(nt)\,dt$, une première IPP (les termes de bord sont nuls) donne :

$$I_n = \frac{1}{n}\int_0^\pi (\pi-2t)\cos(nt)\,dt$$

une seconde IPP donne :

$$\int_0^\pi (\pi-2t)\cos(nt)\,dt = \frac{2}{n^2}\bigl(1-\cos(n\pi)\bigr)$$

$$\boxed{I_n = \frac{2\,(1-(-1)^n)}{n^3}}$$

(nulle si $n$ pair, égale à $\frac{4}{n^3}$ si $n$ impair).

> [!PIEGE]
> Ne pas oublier le facteur $\frac{2}{\pi}$ quand on passe de l'intégrale au coefficient de Fourier $b_n$ (Q7).

### Q7
> [!INDICATION]
> $f$ impaire donc $a_n = 0$ ; utiliser Q6c avec le facteur $\frac{2}{\pi}$ ; ne garder que les indices impairs.

#### Solution

$b_n = \frac{2}{\pi}I_n = \frac{4(1-(-1)^n)}{\pi n^3}$, soit $b_{2k} = 0$ et $b_{2k+1} = \frac{8}{\pi(2k+1)^3}$ :

$$\boxed{f(x) \sim \frac{8}{\pi}\sum_{k=0}^{+\infty} \frac{\sin((2k+1)x)}{(2k+1)^3}}$$

### Q8
> [!INDICATION]
> Appliquer le théorème de Dirichlet (régularité de $f$) ; pour la convergence normale, majorer $|b_n|$ et reconnaître une série convergente.

#### Solution

$f$ est continue sur $\mathbb R$ et $C^1$ par morceaux (en fait $C^1$, $C^2$ par morceaux). Par Dirichlet, la série converge en tout point vers $\frac{f(x^+)+f(x^-)}{2} = f(x)$. De plus $b_n = O(n^{-3})$ donc $\sum|b_n|$ converge : **la série converge normalement (donc uniformément) sur $\mathbb R$ et sa somme est $f$**.

> [!METHODE]
> Rappel : si $f$ est continue et $C^1$ par morceaux, sa série de Fourier converge simplement partout vers $f$ ; si de plus les coefficients sont sommables, la convergence est normale.

### Q9
> [!INDICATION]
> Choisir $x = \frac{\pi}{2}$ : évaluer $f(\frac{\pi}{2})$ et $\sin((2k+1)\frac{\pi}{2}) = (-1)^k$, puis isoler $R$.

#### Solution

$$\frac{\pi^2}{4} = f\left(\frac{\pi}{2}\right) = \frac{8}{\pi}\sum_{k=0}^{+\infty}\frac{(-1)^k}{(2k+1)^3} = \frac{8}{\pi}R$$

$$\boxed{R = \frac{\pi^3}{32}}$$

### Q10
> [!INDICATION]
> a) Énoncer Parseval. b) Calculer $\int_{-\pi}^{\pi}f^2$ grâce à Q6b (parité), et $\sum b_n^2$ ; égaliser. c) Séparer indices pairs et impairs dans $T$.

#### Solution

a) Théorème de Parseval : si $f$ est $2\pi$-périodique et $C^1$ par morceaux :

$$\frac{1}{\pi}\int_{-\pi}^{\pi} f(x)^2\,dx = \frac{a_0^2}{2} + \sum_{n=1}^{+\infty} (a_n^2 + b_n^2)$$

b) Ici $a_0 = a_n = 0$ et $\int_{-\pi}^{\pi}f^2 = 2\int_0^\pi x^2(\pi-x)^2\,dx = \frac{\pi^5}{15}$ (Q6b) :

$$\frac{\pi^4}{15} = \sum_{n=1}^{+\infty} b_n^2 = \frac{64}{\pi^2}\sum_{n=0}^{+\infty}\frac{1}{(2n+1)^6}$$

$$\boxed{S = \sum_{n=0}^{+\infty}\frac{1}{(2n+1)^6} = \frac{\pi^6}{960}}$$

c)

$$T = \sum_{n=1}^{+\infty}\frac{1}{n^6} = \sum_{k=1}^{+\infty}\frac{1}{(2k)^6} + S = \frac{1}{64}T + S$$

$$T = \frac{64}{63}S$$

$$\boxed{T = \sum_{n=1}^{+\infty}\frac{1}{n^6} = \frac{\pi^6}{945}}$$

> [!METHODE]
> Classique : pour retrouver $\zeta(2m)$ à partir de la série des impairs, écrire $\zeta(2m) = \sum_{\text{pairs}} + \sum_{\text{impairs}} = \frac{1}{2^{2m}}\zeta(2m) + S_{\text{impairs}}$.

#### Compléments de cours — Exercice 2 (séries de Fourier)

**Coefficients et parité.** Si $f$ est impaire, $f(t)\cos(nt)$ est impaire : $a_n = 0$ ; et $b_n = \frac{2}{\pi}\int_0^\pi f(t)\sin(nt)\,dt$. Si $f$ est paire, c'est l'inverse.

**Convergence.** Dirichlet : en tout point, la série converge vers la moyenne des limites à gauche et à droite ; si $f$ est continue et $C^1$ par morceaux, convergence simple partout vers $f$. Convergence normale si $\sum(|a_n|+|b_n|)<\infty$ (ici $b_n = O(n^{-3})$).

**Parseval et sommes de séries.** L'égalité de Parseval relie l'intégrale de $f^2$ à la somme des carrés des coefficients ; elle sert à calculer $\sum 1/n^{2m}$. Évaluer la série en un point bien choisi (souvent $\frac{\pi}{2}$) sert à calculer des sommes alternées.

## Problème — Partie A : Questions préliminaires

**Rappel de cours.** Formules du cours : $\cos(a+b)$, $\cos(a-b)$, $\cos 2x = 2\cos^2x-1$, $\sin 2x = 2\sin x\cos x$ ; $\arccos$ est la réciproque de $\cos$ restreint à $[0,\pi]$, strictement décroissante de $[-1,1]$ sur $[0,\pi]$, de dérivée $-\frac{1}{\sqrt{1-x^2}}$.

### Q11
> [!INDICATION]
> a) Tableau de variation : dérivée, signe, valeurs remarquables ($\arccos(-1)=\pi$, $\arccos(0)=\frac{\pi}{2}$, $\arccos(1)=0$), tangentes verticales aux bornes. Les graphes de $\cos$ et $\arccos$ sont symétriques par rapport à la première bissectrice.

> [!INDICATION]
> b) Formule de duplication. c) Additionner $\cos(a+b)$ et $\cos(a-b)$. d) Écrire $\cos 3x = \cos(2x+x)$ et tout exprimer en $\cos x$.

#### Solution

a) Tableau de variation de $\arccos$ sur $[-1,1]$ :

| $x$ | $-1$ | | $0$ | | $1$ |
|---|---|---|---|---|---|
| $\arccos(x)$ | $\pi$ | ↘ | $\frac{\pi}{2}$ | ↘ | $0$ |

$\arccos'(x) = -\frac{1}{\sqrt{1-x^2}} < 0$ sur $]-1,1[$ : $\arccos$ est strictement décroissante, avec des tangentes verticales en $-1$ et $1$. Le graphe de $\cos$ sur $[0,\pi]$ relie $(0,1)$ à $(\pi,-1)$ (tangentes horizontales en $0$ et $\pi$) ; celui de $\arccos$ est son symétrique par rapport à $y=x$, avec tangentes verticales en $(-1,\pi)$ et $(1,0)$.

b) $\cos 2x = 2\cos^2 x - 1$.

c) $\cos(a+b) = \cos a\cos b - \sin a\sin b$ et $\cos(a-b) = \cos a\cos b + \sin a\sin b$ ; en additionnant :

$$\cos a\cos b = \frac{1}{2}\bigl(\cos(a+b) + \cos(a-b)\bigr)$$

d)

$$\begin{aligned}
\cos 3x &= \cos(2x+x) = \cos 2x\cos x - \sin 2x\sin x \\
&= (2\cos^2 x - 1)\cos x - 2\sin^2 x\cos x \\
&= 2\cos^3 x - \cos x - 2(1-\cos^2 x)\cos x \\
&= 4\cos^3 x - 3\cos x
\end{aligned}$$

## Problème — Partie B : Un produit scalaire

**Rappel de cours.** Une intégrale impropre $\int_a^b g(t)\,dt$ converge si $g$ est continue sur $]a,b[$ et si les équivalents aux bornes sont des fonctions intégrables (Riemann : $t^{-\alpha}$ intégrable au voisinage de 0 si $\alpha < 1$). Critères usuels d'un produit scalaire : bilinéarité, symétrie, positivité, séparation ($\varphi(P,P)=0 \Rightarrow P=0$).

### Q12
> [!INDICATION]
> a) Factoriser $1-t^2 = (1-t)(1+t)$ et chercher un équivalent de $\frac{t^k}{\sqrt{1-t^2}}$ quand $t\to 1^-$ ; conclure par comparaison avec une intégrale de Riemann convergente.

> [!INDICATION]
> b) Même démarche au voisinage de $-1$ (symétrie $t \mapsto -t$), l'intégrande étant continue sur $]-1,1[$.

#### Solution

a) $1+t \to 2$ et $t^k \to 1$ quand $t\to 1^-$ :

$$\frac{t^k}{\sqrt{1-t^2}} = \frac{t^k}{\sqrt{1-t}\,\sqrt{1+t}} \underset{t\to 1^-}{\sim} \frac{1}{\sqrt{2}\,\sqrt{1-t}}$$

Or $\int_0^1 \frac{dt}{\sqrt{1-t}}$ converge (Riemann, exposant $\frac{1}{2}<1$) ; par comparaison de fonctions positives, $\int_0^1 \frac{t^k}{\sqrt{1-t^2}}\,dt$ converge.

b) Au voisinage de $-1$ : $\frac{|t^k|}{\sqrt{1-t^2}} \sim \frac{1}{\sqrt{2}\,\sqrt{1+t}}$ et $\int_{-1}^0 \frac{dt}{\sqrt{1+t}}$ converge. L'intégrande étant continue sur $]-1,1[$ :

$$\int_{-1}^{1} \frac{t^k}{\sqrt{1-t^2}}\,dt \text{ converge}$$

### Q13
> [!INDICATION]
> Vérifier les quatre axiomes ; pour la séparation, utiliser que $P^2/\sqrt{1-t^2}$ est continue positive sur $]-1,1[$ : intégrale nulle force la fonction nulle, donc $P$ nul sur une infinité de points.

#### Solution

Linéarité de l'intégrale : $\varphi$ bilinéaire ; symétrie évidente ; positivité : $\varphi(P,P) = \int_{-1}^{1}\frac{P(t)^2}{\sqrt{1-t^2}}\,dt \geq 0$. Si $\varphi(P,P)=0$, la fonction continue positive $t\mapsto \frac{P(t)^2}{\sqrt{1-t^2}}$ a une intégrale nulle sur $]-1,1[$, donc est nulle sur $]-1,1[$ ; $P$ admet une infinité de racines, donc $P=0$. **$\varphi$ est un produit scalaire sur $\mathbb R[X]$**.

## Problème — Partie C : Une famille de fonctions

**Rappel de cours.** $\arccos(\cos\theta) = \theta$ pour $\theta\in[0,\pi]$. Une récurrence double $u_{n+2} = 2x u_{n+1} - u_n$ avec deux conditions initiales détermine toute la suite ; deux suites vérifiant la même récurrence et les mêmes conditions initiales sont égales (récurrence double).

### Q14
> [!INDICATION]
> Appliquer Q11b et Q11d avec $\cos(\arccos x) = x$.

#### Solution

$$f_0(x) = 1$$

$$f_1(x) = x$$

$$f_2(x) = 2x^2 - 1$$

$$f_3(x) = 4x^3 - 3x$$

### Q15
> [!INDICATION]
> Poser $a = \arccos x$ et appliquer la formule de Q11c à $na$ et $a$ : $\cos(na)\cos(a) = \frac{1}{2}(\cos((n+1)a)+\cos((n-1)a))$.

#### Solution

$$f_{n+1}(x) + f_{n-1}(x) = \cos((n+1)a) + \cos((n-1)a) = 2\cos(na)\cos a$$

$$\boxed{f_{n+1}(x) + f_{n-1}(x) = 2x\,f_n(x)}$$

### Q16
> [!INDICATION]
> Récurrence double sur le degré : $2X T_{n+1}$ est de degré $\deg T_{n+1}+1$ et domine $T_n$ ; le coefficient dominant se lit sur $2X T_{n+1}$.

#### Solution

$\deg T_0 = 0$, $\deg T_1 = 1$ (coefficient dominant $1 = 2^0$). Si $\deg T_{n+1} = n+1$ (coefficient dominant $2^n$) et $\deg T_n = n$, alors $2XT_{n+1}$ est de degré $n+2$, de coefficient dominant $2^{n+1}$, et $\deg T_n = n < n+2$ : donc $\deg T_{n+2} = n+2$ avec coefficient dominant $2^{n+1}$. Conclusion :

$$\forall n \geq 1,\quad \deg T_n = n \text{ et coefficient dominant } = 2^{n-1}$$

### Q17
> [!INDICATION]
> Une famille de polynômes de degrés tous distincts est libre (famille échelonnée en degrés) ; conclure par la dimension de $\mathbb R_n[X]$.

#### Solution

$(T_0,\ldots,T_n)$ est une famille de $n+1$ polynômes de degrés échelonnés $0,\ldots,n$ : elle est libre. Comme $\dim\mathbb R_n[X] = n+1$, **c'est une base de $\mathbb R_n[X]$**.

### Q18
> [!INDICATION]
> $T_n$ et $f_n$ vérifient la même récurrence double (Q15) et ont mêmes valeurs initiales : conclure par récurrence double.

#### Solution

$T_0 = 1 = f_0$ et $T_1 = X$ donc $T_1(x) = x = f_1(x)$ sur $[-1,1]$. Si $T_k(x) = f_k(x)$ pour $k \leq n+1$, alors (Q15) :

$$f_{n+2}(x) = 2x f_{n+1}(x) - f_n(x) = 2x\,T_{n+1}(x) - T_n(x) = T_{n+2}(x)$$

$$\forall n\in\mathbb N,\ \forall x\in[-1,1],\quad T_n(x) = \cos(n\arccos x)$$

## Problème — Partie D : Une base orthogonale

**Rappel de cours.** Changement de variable dans une intégrale impropre : on découpe aux bornes et on applique le changement de variable monotone $C^1$ sur l'ouvert. Orthogonalité d'une famille : produits scalaires deux à deux nuls. Norme associée : $\|P\| = \sqrt{\langle P\mid P\rangle}$.

### Q19
> [!INDICATION]
> a) Linéariser $\cos(p\theta)\cos(q\theta)$ avec Q11c ; $\int_0^\pi \cos(k\theta)d\theta = 0$ pour tout entier $k \neq 0$. b) Pour $p=q$, utiliser $\cos^2 u = \frac{1+\cos 2u}{2}$ (et le cas $p=0$ à part).

#### Solution

a) Si $p \neq q$ :

$$I_{p,q} = \frac{1}{2}\int_0^\pi \bigl(\cos((p+q)\theta) + \cos((p-q)\theta)\bigr)\,d\theta$$

$p+q \geq 1$ et $p-q \in \mathbb Z^*$ donnent deux intégrales nulles :

$$\boxed{I_{p,q} = 0 \quad (p \neq q)}$$

b) $I_{0,0} = \pi$ ; si $p = q \geq 1$ :

$$\boxed{I_{p,p} = \frac{\pi}{2}}$$

### Q20
> [!INDICATION]
> Changement de variable $t = \cos\theta$ : poser $\theta = \arccos t$, utiliser $\sqrt{1-t^2} = \sin\theta$ sur $[0,\pi]$ et Q18 pour remplacer $T_n(\cos\theta)$ par $\cos(n\theta)$.

#### Solution

$$\langle T_p \mid T_q\rangle = \int_{-1}^{1}\frac{T_p(t)T_q(t)}{\sqrt{1-t^2}}\,dt = \int_0^\pi \cos(p\theta)\cos(q\theta)\,d\theta = I_{p,q}$$

Donc $(T_0,\ldots,T_n)$ est une **base orthogonale** de $\mathbb R_n[X]$, avec $\|T_0\|^2 = \pi$ et $\|T_n\|^2 = \frac{\pi}{2}$ ($n\geq 1$). **Elle n'est pas orthonormale.**

### Q21
> [!INDICATION]
> Tout $P \in \mathbb R_{n-1}[X]$ est combinaison linéaire des $T_0,\ldots,T_{n-1}$ (Q17) ; conclure par orthogonalité (Q20).

#### Solution

$P = \sum_{k=0}^{n-1}\lambda_k T_k$, donc

$$\langle T_n \mid P\rangle = \sum_{k=0}^{n-1}\lambda_k \langle T_n \mid T_k\rangle = 0$$

**$T_n$ est orthogonal à $\mathbb R_{n-1}[X]$** pour $n \geq 1$.

### Q22
> [!INDICATION]
> Résultat du cours : décomposition d'un vecteur dans une base orthogonale. Puis remarquer que $T_n - 2^{n-1}X^n$ est de degré $< n$ (Q16), donc orthogonal à $T_n$ (Q21).

#### Solution

$$X^n = \sum_{k=0}^{n} \frac{\langle X^n \mid T_k\rangle}{\|T_k\|^2}\,T_k$$

$T_n - 2^{n-1}X^n \in \mathbb R_{n-1}[X]$ (Q16), donc (Q21) :

$$\langle T_n - 2^{n-1}X^n \mid T_n\rangle = 0$$

$$\langle X^n \mid T_n\rangle = \frac{\|T_n\|^2}{2^{n-1}} = \frac{\pi/2}{2^{n-1}}$$

$$\boxed{\langle X^n \mid T_n\rangle = \frac{\pi}{2^n}}$$

#### Compléments de cours — Problème, parties C et D (Tchebychev et orthogonalité)

**Polynômes de Tchebychev.** $T_n(\cos\theta) = \cos(n\theta)$ ; relation $T_{n+2} = 2XT_{n+1} - T_n$ ; $\deg T_n = n$, coefficient dominant $2^{n-1}$ ($n\geq 1$) ; $T_n$ a $n$ racines réelles distinctes dans $]-1,1[$. **Poids de Tchebychev.** Avec le changement de variable $t = \cos\theta$, le poids $\frac{1}{\sqrt{1-t^2}}$ devient la mesure uniforme sur $[0,\pi]$ : $\langle T_p \mid T_q\rangle = \int_0^\pi \cos(p\theta)\cos(q\theta)\,d\theta$, d'où l'orthogonalité et les normes $\pi$ ($n=0$) et $\frac{\pi}{2}$ ($n\geq 1$).

## Problème — Partie E : Minimiser une intégrale à paramètres

**Rappel de cours.** Dans un espace euclidien, la distance d'un vecteur $u$ à un sous-espace $F$ est atteinte en l'unique point $p(u)$, projection orthogonale de $u$ sur $F$, et $\mathrm{dist}(u,F)^2 = \|u - p(u)\|^2$. Si $(e_0,\ldots,e_m)$ est une base orthonormale de $F$ : $p(u) = \sum \langle u \mid e_k\rangle e_k$.

### Q23
> [!INDICATION]
> L'intégrale est $\|X^2 - (a_0+a_1X)\|^2$ ; quand $(a_0,a_1)$ décrit $\mathbb R^2$, $a_0+a_1X$ décrit $\mathbb R_1[X]$ : reconnaître une distance à un sous-espace, minimale en la projection orthogonale.

#### Solution

$$\int_{-1}^{1}\frac{(t^2-(a_0+a_1 t))^2}{\sqrt{1-t^2}}\,dt = \|X^2 - (a_0+a_1 X)\|^2$$

$$\boxed{I = \|X^2 - p(X^2)\|^2}$$

### Q24
> [!INDICATION]
> Normaliser la base orthogonale $(1, X)$ de $\mathbb R_1[X]$ avec les normes de Q20.

#### Solution

$$e_0 = \frac{1}{\sqrt{\pi}}$$

$$e_1 = \sqrt{\frac{2}{\pi}}\,X$$

### Q25
> [!INDICATION]
> $p(X^2) = \langle X^2\mid e_0\rangle e_0 + \langle X^2\mid e_1\rangle e_1$ ; calculer $\langle X^2\mid 1\rangle$ par le changement de variable $t=\cos\theta$, et $\langle X^2\mid X\rangle$ par imparité.

#### Solution

$$\langle X^2 \mid 1\rangle = \int_{-1}^{1}\frac{t^2}{\sqrt{1-t^2}}\,dt = \int_0^\pi \cos^2\theta\,d\theta = \frac{\pi}{2}$$

$$\langle X^2 \mid X\rangle = \int_{-1}^{1}\frac{t^3}{\sqrt{1-t^2}}\,dt = 0 \quad \text{(intégrande impaire)}$$

$$p(X^2) = \frac{\pi/2}{\pi}\,T_0 + 0$$

$$\boxed{p(X^2) = \frac{1}{2}}$$

### Q26
> [!INDICATION]
> $I = \|X^2-\frac{1}{2}\|^2$ ; repasser à l'intégrale, faire $t=\cos\theta$, et utiliser $t^2-\frac{1}{2} = \frac{\cos 2\theta}{2}$.

#### Solution

$$I = \int_{-1}^{1}\frac{(t^2-\frac{1}{2})^2}{\sqrt{1-t^2}}\,dt = \int_0^\pi \frac{\cos^2(2\theta)}{4}\,d\theta = \frac{1}{4}\cdot\frac{\pi}{2}$$

$$\boxed{I = \frac{\pi}{8}}$$

> [!METHODE]
> Minimiser $\|u - v\|$ pour $v$ dans un sous-espace $F$, c'est projeter $u$ orthogonalement sur $F$ : le minimum vaut la distance à $F$. C'est la version géométrique de la méthode des moindres carrés.

#### Compléments de cours — Problème, partie E (projection orthogonale)

**Caractérisation de la projection.** $p(u)$ est l'unique élément de $F$ tel que $u - p(u) \perp F$ ; alors $\|u-v\|^2 = \|u-p(u)\|^2 + \|p(u)-v\|^2 \geq \|u-p(u)\|^2$ pour tout $v\in F$, avec égalité ssi $v = p(u)$. **Base orthonormale et projection.** Si $(e_k)$ est une base orthonormale de $F$, $p(u) = \sum_k \langle u\mid e_k\rangle e_k$. Ici, avec $F = \mathbb R_1[X]$, $e_0 = \frac{1}{\sqrt\pi}$, $e_1 = \sqrt{\frac{2}{\pi}}X$, on trouve $p(X^2) = \frac{1}{2}$, et le minimum $I = \|X^2 - \frac{1}{2}\|^2 = \frac{\pi}{8}$.

## Bilan

**Méthodes à retenir** :

- **Chaînes de Markov (Exercice 1)** : système complet + probabilités totales → $X_{n+1}=AX_n$ ; spectre (1 valeur propre évidente pour une matrice stochastique) ; si $A$ non diagonalisable, forme de Jordan $T=D+N$, $N^2=0$, $DN=ND$, et $T^n$ par Newton ; $X_n = QT^nQ^{-1}X_0$ ; limite = distribution stationnaire $\pi A = \pi$. Formules finales : $v_n = \frac{4}{9}+\frac{5-3n}{9\cdot4^n}$, $j_n = \frac{2}{9}+\frac{3n-2}{9\cdot4^n}$, $r_n = \frac{4^n-1}{3\cdot4^n}$ ; drapeau vert le plus probable ($\frac{4}{9}$).
- **Séries de Fourier (Exercice 2)** : parité → $a_n=0$ ; IPP répétées sur $\int t(\pi-t)\sin(nt)$ → $b_n = \frac{4(1-(-1)^n)}{\pi n^3}$ ; Dirichlet + coefficients sommables → convergence normale vers $f$ ; évaluation en $x=\frac{\pi}{2}$ → $\sum\frac{(-1)^k}{(2k+1)^3} = \frac{\pi^3}{32}$ ; Parseval → $\sum\frac{1}{(2n+1)^6} = \frac{\pi^6}{960}$ et $\sum\frac{1}{n^6} = \frac{\pi^6}{945}$.
- **Tchebychev et produit scalaire (Problème)** : $T_n(\cos\theta)=\cos(n\theta)$, $T_{n+2}=2XT_{n+1}-T_n$, $\deg T_n=n$, coefficient dominant $2^{n-1}$ ; poids $\frac{1}{\sqrt{1-t^2}}$ → produit scalaire ; $t=\cos\theta$ → orthogonalité, $\|T_0\|^2=\pi$, $\|T_n\|^2=\frac{\pi}{2}$ ; $\langle X^n\mid T_n\rangle = \frac{\pi}{2^n}$ ; projection : $p(X^2)=\frac{1}{2}$, minimum $I=\frac{\pi}{8}$.

**Pré-requis à revoir** : probabilités totales et chaînes de Markov, réduction des endomorphismes (valeurs propres, Jordan, binôme de Newton matriciel), séries de Fourier (coefficients, Dirichlet, Parseval), intégration par parties et intégrales impropres (comparaison, Riemann), changements de variable, produits scalaires sur les polynômes, bases orthogonales et projection.

**Questions classiques transposables à d'autres sujets** : Q1–Q2 (mise en équation d'une chaîne de Markov), Q3c (puissance d'une matrice de Jordan), Q6c (IPP double), Q9 (évaluation d'une série de Fourier en un point), Q10 (Parseval + séparation pairs/impairs), Q15–Q18 (récurrence double et identification), Q20 (changement de variable $t=\cos\theta$), Q22 (projection dans une base orthogonale), Q23–Q26 (moindres carrés continus).

**Limites** : le graphe de transition de l'exercice 1 (figure illisible) n'a pas été nécessaire car toutes les probabilités figurent dans le texte ; les tracés de Q6a et Q11a sont décrits en texte précis ; la matrice $T$ de Q3 a été restituée par cohérence (voir la revue).
