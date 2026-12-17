# CCINP TPC — Maths 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière TPC, session 2016 (code TPCMA02, mardi 3 mai, 14 h – 18 h, 4 h, calculatrices autorisées). Le sujet comporte **deux exercices et un problème indépendants**, soit **54 questions** numérotées ici Q1 à Q54 dans l'ordre du sujet (le repère local du sujet est rappelé dans chaque solution).

**Découpage et notions mobilisées** :

- **Exercice 1** (Q1–Q15) : algèbre linéaire dans $M_3(\mathbb{R})$ — valeur propre et déterminant ($\det(A-\lambda I)=0$), polynôme caractéristique, diagonalisabilité (valeurs propres distinctes, théorème spectral pour les symétriques), réduction $P^{-1}BP=D$, équation de commutant $BN=NB$, sous-espace engendré, spectre factorisé par opération élémentaire sur les colonnes, discussion des multiplicités via le discriminant $b^2-bc+c^2$.
- **Exercice 2** (Q16–Q26) : partie I, série géométrique et dérivées terme à terme de séries entières ($S$, $S_1$, $S_2$, $T$, $U$) ; partie II, probabilités — formule des probabilités totales, événements indépendants de Bernoulli, récurrence linéaire d'ordre 2 et équation caractéristique, espérance et variance d'une variable aléatoire à valeurs entières via $\sum n\,q_n$ et $\sum n^2 q_n$.
- **Problème** (Q27–Q54) : fonctions ch et sh (parité, identité $\mathrm{ch}^2-\mathrm{sh}^2=1$, dérivées, variations) ; courbe paramétrée (réduction d'étude par symétrie, points stationnaires, tableau de variations, conique foyer-directrice, construction géométrique) ; fonction th (formule de Leibniz, coefficients du DSE, récurrence sur les $a_n$, parité des dérivées, DL à l'ordre 5) ; fonction $f=\frac{\ln\circ\mathrm{ch}}{x}$ prolongée (continuité, dérivabilité, classe $C^1$ puis $C^\infty$ par série entière, développement asymptotique, intégrale généralisée par équivalence).

**Difficulté et gestion du temps** : 4 h pour 54 questions, moins de 5 minutes par question en moyenne — avancer sans s'arrêter. Questions abordables à ne pas manquer : Q1, Q3, Q4, Q5, Q10, Q11, Q12, Q16, Q17, Q19, Q23, Q27, Q28, Q29, Q33, Q38, Q40, Q43, Q46, Q49, Q53 (questions de cours ou calculs directs). Les questions plus délicates mais centrales : Q13 (factorisation de $\chi_M$), Q15 (discussion des multiplicités), Q22 (récurrence probabiliste), Q24 (équation caractéristique), Q36 (réciproque foyer-directrice), Q41–Q42 (Leibniz), Q50 (série entière de $f$), Q52 (développement asymptotique).

**Limite de la source** : extraction texte du PDF ; la formule annoncée en Exercice 2, II.5)b a perdu ses exposants. La formule retenue, $q_n=\frac{2^{n+1}+4(-1)^n}{3^{n+1}}$, est l'unique solution de la récurrence de II.5)a avec $q_2=\frac49$, $q_3=\frac4{27}$ (détail dans la revue). Aucune figure dans le sujet.

## Exercice 1 — Spectre, diagonalisabilité, commutant dans $M_3(\mathbb{R})$

Cette partie enchaîne trois études : le spectre d'une matrice paramétrée $A$ (Q1–Q3), la diagonalisation d'une matrice symétrique $B$ et son commutant (Q4–Q9), puis le spectre d'une famille de matrices $M(a,b,c)$ (Q10–Q15). **Rappel de cours** : $\lambda$ est valeur propre de $M$ ssi $\det(M-\lambda I)=0$ ; le polynôme caractéristique $\chi_M(X)=\det(XI-M)$ est scindé sur $\mathbb{R}$, et $M$ est diagonalisable ssi pour chaque valeur propre $\lambda$, $\dim\ker(M-\lambda I)$ égale la multiplicité de $\lambda$ (en particulier si $M$ a $n$ valeurs propres distinctes en dimension $n$, ou si $M$ est symétrique réelle — théorème spectral). Une matrice diagonale par blocs commute avec les matrices de même structure bloc.

### Q1
> [!INDICATION]
> 5 est valeur propre de $A$ si et seulement si $A-5I_3$ est non inversible, c'est-à-dire de déterminant nul.

> [!INDICATION]
> Développer $\det(A-5I_3)$ selon la ligne qui ne contient qu'un seul coefficient non nul.

#### Solution
*(Exercice 1, 1)a)* 5 est valeur propre de $A$ si et seulement si $\det(A-5I_3)=0$. Or

$$A-5I_3=\begin{pmatrix}\alpha-3&2&2\\2&0&0\\2&0&\alpha-1\end{pmatrix}$$

et le développement selon la deuxième ligne donne

$$\det(A-5I_3)=2\times(-1)^{2+1}\det\begin{pmatrix}2&2\\0&\alpha-1\end{pmatrix}=-4(\alpha-1)$$

Ainsi $\det(A-5I_3)=0$ si et seulement si $\alpha=1$ : la valeur est unique, et

$$\boxed{\alpha=1}$$

> [!METHODE]
> « $\lambda$ valeur propre » se traduit toujours par $\det(A-\lambda I)=0$ ; choisir la ligne ou la colonne la plus creuse pour le calcul.

### Q2
> [!INDICATION]
> Calculer le polynôme caractéristique $\chi_A(X)=\det(XI_3-A)$ pour $\alpha=1$.

> [!INDICATION]
> 5 est racine de $\chi_A$ (Q1) : factoriser par $X-5$, il reste un trinôme à factoriser.

#### Solution
*(Exercice 1, 1)b)* Pour $\alpha=1$,

$$A=\begin{pmatrix}3&2&2\\2&5&0\\2&0&5\end{pmatrix}$$

$$\chi_A(X)=\det\begin{pmatrix}X-3&-2&-2\\-2&X-5&0\\-2&0&X-5\end{pmatrix}=(X-3)(X-5)^2-8(X-5)$$

$$\chi_A(X)=(X-5)(X^2-8X+7)$$

$$\boxed{\chi_A(X)=(X-1)(X-5)(X-7)}$$

$$\boxed{\mathrm{Sp}(A)=\{1,\,5,\,7\}}$$

### Q3
> [!INDICATION]
> Combien de valeurs propres distinctes A admet-elle, en dimension combien ?

#### Solution
*(Exercice 1, 1)c)* Oui. La matrice $A$ admet trois valeurs propres distinctes (1, 5, 7) en dimension 3, donc elle est diagonalisable dans $M_3(\mathbb{R})$ :

$$\boxed{\text{A est diagonalisable dans } M_3(\mathbb{R})}$$

> [!METHODE]
> En dimension $n$, $n$ valeurs propres distinctes entraînent la diagonalisabilité (les sous-espaces propres sont de dimension 1 et en somme directe, de dimension $n$).

### Q4
> [!INDICATION]
> La matrice B se découpe en blocs : le vecteur $e_2$ est isolé, et il reste un bloc $2\times2$ sur $(e_1,e_3)$.

> [!INDICATION]
> Les valeurs propres du bloc $\begin{pmatrix}a+c&c\\c&a+c\end{pmatrix}$ s'obtiennent directement (matrice de la forme $\alpha I+\beta J$).

#### Solution
*(Exercice 1, 2)a)*

$$B=\begin{pmatrix}a+c&0&c\\0&a+2c&0\\c&0&a+c\end{pmatrix}$$

Le vecteur $e_2$ est vecteur propre pour $a+2c$, et le bloc $2\times2$ sur $(e_1,e_3)$ a pour valeurs propres $(a+c)\pm c$, soit $a$ et $a+2c$. Donc

$$\boxed{\mathrm{Sp}(B)=\{a,\ a+2c\}\quad (a+2c\ \text{valeur propre double})}$$

### Q5
> [!INDICATION]
> Reconnaître une propriété de B qui entraîne la diagonalisabilité.

#### Solution
*(Exercice 1, 2)b)* Oui : $B$ est symétrique réelle, donc diagonalisable d'après le théorème spectral, dans une base orthonormée de vecteurs propres :

$$\boxed{\text{B est diagonalisable dans } M_3(\mathbb{R})}$$

> [!METHODE]
> Toute matrice symétrique réelle est diagonalisable dans une base orthonormée : réflexe à avoir dès que la matrice est symétrique.

### Q6
> [!INDICATION]
> Chercher des vecteurs propres évidents de B (sommes/différences de coordonnées pour le bloc $2\times2$, et $e_2$).

> [!INDICATION]
> Assembler ces vecteurs propres en colonnes dans P ; vérifier que P est inversible et que D a la forme demandée $\mathrm{diag}(\lambda,\mu,\mu)$.

#### Solution
*(Exercice 1, 2)c)* Des vecteurs propres sont : $(1,0,-1)$ pour $a$ ; $(1,0,1)$ et $(0,1,0)$ pour $a+2c$. En posant

$$P=\begin{pmatrix}1&1&0\\0&0&1\\-1&1&0\end{pmatrix}$$

$$D=\begin{pmatrix}a&0&0\\0&a+2c&0\\0&0&a+2c\end{pmatrix}$$

on a $\det P=-2\neq0$ et $BP=PD$, donc

$$\boxed{P^{-1}BP=D,\qquad \lambda=a,\quad \mu=a+2c}$$

### Q7
> [!INDICATION]
> Écrire $B=PDP^{-1}$ et multiplier l'équation $BN=NB$ à gauche par $P^{-1}$ et à droite par $P$.

#### Solution
*(Exercice 1, 2)d)* De $P^{-1}BP=D$ on tire $B=PDP^{-1}$. En notant $\tilde N=P^{-1}NP$, et en multipliant $BN=NB$ à gauche par $P^{-1}$ et à droite par $P$ :

$$BN=NB\iff PDP^{-1}N=NPDP^{-1}\iff DP^{-1}NP=P^{-1}NPD\iff D\tilde N=\tilde N D$$

Donc $N$ est solution de (E1) si et seulement si $\tilde N=P^{-1}NP$ est solution de (E2).

> [!METHODE]
> Un changement de base $N\mapsto P^{-1}NP$ transforme une équation matricielle en une équation équivalente sur la matrice réduite : c'est le principe de la réduction.

### Q8
> [!INDICATION]
> Écrire $D\tilde N=\tilde ND$ coefficient par coefficient : que vaut $(D\tilde N-\tilde ND)_{ij}$ en fonction de $n_{ij}$ ?

> [!INDICATION]
> Utiliser $c\neq0$ pour savoir quelles différences $d_i-d_j$ sont nulles ou non.

#### Solution
*(Exercice 1, 2)e)* Posons $D=\mathrm{diag}(d_1,d_2,d_3)$ avec $d_1=a$, $d_2=d_3=a+2c$, et $\tilde N=(n_{ij})$. L'égalité $D\tilde N=\tilde ND$ s'écrit

$$(d_i-d_j)\,n_{ij}=0\qquad\text{pour tous } i,j$$

Comme $c\neq0$, on a $d_1\neq d_2=d_3$ : on obtient $n_{12}=n_{13}=n_{21}=n_{31}=0$, les cinq autres coefficients étant libres. Les solutions de (E2) sont les matrices diagonales par blocs $\mathrm{diag}(\alpha,M)$, $M\in M_2(\mathbb{R})$ :

$$\boxed{\tilde N=\begin{pmatrix}n_{11}&0&0\\0&n_{22}&n_{23}\\0&n_{32}&n_{33}\end{pmatrix},\qquad (n_{11},n_{22},n_{23},n_{32},n_{33})\in\mathbb{R}^5}$$

> [!PIEGE]
> Si $c=0$, on aurait $\lambda=\mu$ et toutes les matrices commuteraient avec $D$ : c'est pourquoi l'énoncé suppose $c\neq0$ ici.

### Q9
> [!INDICATION]
> Revenir à N par la formule de changement de base.

#### Solution
*(Exercice 1, 2)f)* D'après Q7 et Q8, les solutions de (E1) sont exactement les matrices

$$\boxed{N=P\begin{pmatrix}\alpha&0&0\\0&m_{11}&m_{12}\\0&m_{21}&m_{22}\end{pmatrix}P^{-1},\qquad (\alpha,m_{11},m_{12},m_{21},m_{22})\in\mathbb{R}^5}$$

### Q10
> [!INDICATION]
> Exprimer $M(a,b,c)$ comme combinaison linéaire de matrices fixes ne dépendant pas de $(a,b,c)$.

#### Solution
*(Exercice 1, 3)a)*

$$M(a,b,c)=a\,I_3+b\,J+c\,K$$

avec

$$J=\begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix},\qquad K=\begin{pmatrix}1&0&1\\0&2&0\\1&0&1\end{pmatrix}$$

Donc $F=\mathrm{Vect}(I_3,J,K)$ : c'est un sous-espace vectoriel de $M_3(\mathbb{R})$ (stable par combinaisons linéaires, contenant la matrice nulle).

### Q11
> [!INDICATION]
> Montrer que la famille $(I_3,J,K)$ est libre : que peut-on lire directement sur les coefficients de $M(a,b,c)$ ?

#### Solution
*(Exercice 1, 3)b)* L'application $(a,b,c)\mapsto M(a,b,c)$ est linéaire et injective (on lit $b=M_{12}$, $c=M_{13}$, puis $a=M_{11}-c$). La famille $(I_3,J,K)$ est donc libre et engendre $F$ :

$$\boxed{\mathcal{B}_F=(I_3,\,J,\,K),\qquad \dim F=3}$$

### Q12
> [!INDICATION]
> Calculer l'image de $(1,1,1)^T$ par $M(a,b,c)$.

#### Solution
*(Exercice 1, 3)c)*

$$M(a,b,c)\begin{pmatrix}1\\1\\1\end{pmatrix}=(a+b+2c)\begin{pmatrix}1\\1\\1\end{pmatrix}$$

Donc $(1,1,1)^T$ est vecteur propre de $M(a,b,c)$ pour la valeur propre

$$\boxed{\lambda_1=a+b+2c}$$

### Q13
> [!INDICATION]
> Pour factoriser $\chi_M$, faire apparaître $X-\lambda_1$ en facteur : quelle opération élémentaire sur les colonnes fait apparaître le vecteur propre $(1,1,1)^T$ ?

> [!INDICATION]
> Après factorisation, il reste un déterminant $2\times2$ en $u=X-a$ ; calculer son discriminant et utiliser $b^2-bc+c^2=\left(b-\frac c2\right)^2+\frac{3c^2}{4}$.

#### Solution
*(Exercice 1, 3)d)* $\chi_M(X)=\det(XI_3-M)$. L'opération $C_1\leftarrow C_1+C_2+C_3$ fait apparaître $X-\lambda_1$ en facteur dans toute la première colonne :

$$\chi_M(X)=(X-\lambda_1)\det\begin{pmatrix}1&-b&-c\\1&X-a-2c&0\\1&0&X-a-b-c\end{pmatrix}$$

Puis $L_2\leftarrow L_2-L_1$, $L_3\leftarrow L_3-L_1$ :

$$\chi_M(X)=(X-\lambda_1)\det\begin{pmatrix}X-a-2c+b&c\\b&X-a-b\end{pmatrix}$$

En posant $u=X-a$, le déterminant $2\times2$ vaut $u^2-2cu+bc-b^2$, de discriminant $4(b^2-bc+c^2)\geq0$. D'où

$$\boxed{\chi_M(X)=(X-a-b-2c)\Bigl[(X-a-c)^2-(b^2-bc+c^2)\Bigr]}$$

et les valeurs propres sont $a+b+2c$ et $a+c\pm\sqrt{b^2-bc+c^2}$.

> [!METHODE]
> Si $v$ est vecteur propre pour $\lambda$, l'opération $C_1\leftarrow C_1+C_2+\dots+C_n$ (quand $v=(1,\dots,1)^T$) fait apparaître $X-\lambda$ en facteur dans $\det(XI-M)$ : astuce classique de factorisation.

### Q14
> [!INDICATION]
> Valeur propre triple = les trois racines de $\chi_M$ égales. Quand les deux racines $a+c\pm\sqrt{\cdot}$ coïncident-elles ?

> [!INDICATION]
> Utiliser la somme de carrés $b^2-bc+c^2=\left(b-\frac c2\right)^2+\frac{3c^2}{4}$. Et si $b=c=0$, que vaut $M$ ?

#### Solution
*(Exercice 1, 3)e)* Les deux racines $a+c\pm\sqrt{b^2-bc+c^2}$ coïncident ssi $b^2-bc+c^2=0$, soit $b=c=0$ (somme de carrés nulle) ; alors les trois valeurs propres valent $a$. Réciproquement, $M(a,0,0)=aI_3$ admet $a$ pour valeur propre triple. Condition :

$$\boxed{b=0\ \text{et}\ c=0\quad(\text{valeur propre triple } a)}$$

Dans ce cas $M=aI_3$ est déjà diagonale :

$$\boxed{\text{Oui, } M(a,0,0)=aI_3 \text{ est diagonalisable}}$$

### Q15
> [!INDICATION]
> Double non triple : exactement deux racines coïncident. Exclure le cas $\lambda_2=\lambda_3$ (qui redonne le cas triple), il reste $\lambda_1=\lambda_2$ ou $\lambda_1=\lambda_3$.

> [!INDICATION]
> $b+c=\pm\sqrt{b^2-bc+c^2}$ : élever au carré. Réciproquement, discuter le signe de $b$ (ou de $c$) quand l'autre est nul.

#### Solution
*(Exercice 1, 3)f)* Si $\lambda_2=\lambda_3$, on retombe sur $b=c=0$ (cas triple). Il faut donc $\lambda_1\in\{\lambda_2,\lambda_3\}$ :

$$a+b+2c=a+c\pm\sqrt{b^2-bc+c^2}\iff b+c=\pm\sqrt{b^2-bc+c^2}$$

Au carré : $(b+c)^2=b^2-bc+c^2\iff 3bc=0$. Réciproquement, si $b=0$, $c\neq0$ : valeurs propres $a+2c$, $a+c+|c|$, $a+c-|c|$ (double $a+2c$, simple $a$) ; si $c=0$, $b\neq0$ : double $a+b$, simple $a-b$. D'où

$$\boxed{bc=0\ \text{et}\ (b,c)\neq(0,0)}$$

#### Compléments de cours — Exercice 1 (algèbre linéaire)

**Valeurs propres et polynôme caractéristique.** $\lambda\in\mathbb{R}$ est valeur propre de $M$ ssi $\ker(M-\lambda I)\neq\{0\}$ ssi $\det(M-\lambda I)=0$. Le polynôme $\chi_M(X)=\det(XI-M)$ est unitaire de degré $n$, scindé sur $\mathbb{C}$ ; sur $\mathbb{R}$ il l'est toujours ici. Le spectre est l'ensemble des racines de $\chi_M$ (Q2, Q4, Q13).

**Diagonalisabilité.** $M$ est diagonalisable ssi $\mathbb{R}^n$ est somme directe des sous-espaces propres, i.e. pour chaque valeur propre $\lambda$ de multiplicité $m_\lambda$, $\dim\ker(M-\lambda I)=m_\lambda$. Cas usuels : $n$ valeurs propres distinctes en dimension $n$ (Q3) ; $M$ symétrique réelle (théorème spectral, Q5). Une matrice scalaire $aI_n$ est diagonalisable (Q14).

**Réduction et commutant.** Si $P^{-1}MP=D$ diagonale avec $D=\mathrm{diag}(d_1,\dots,d_n)$, alors $MN=NM\iff D\tilde N=\tilde ND$ avec $\tilde N=P^{-1}NP$, et coefficient par coefficient $(d_i-d_j)n_{ij}=0$ : si les $d_i$ sont deux à deux distincts, $\tilde N$ est diagonale ; sinon, structure par blocs selon les valeurs propres égales (Q7–Q9, ici un bloc $1\times1$ et un bloc $2\times2$).

**Opérations élémentaires et déterminant.** Ajouter à une colonne une combinaison des autres ne change pas le déterminant ; si $v=(1,\dots,1)^T$ est vecteur propre pour $\lambda$, alors $C_1\leftarrow C_1+\dots+C_n$ fait apparaître $X-\lambda$ en facteur dans $\det(XI-M)$ (Q13).

## Exercice 2 — I. Sommes de référence

Cette partie établit les sommes de séries entières utiles pour les moments de $X$ en partie II. **Rappel de cours** : la série géométrique $\sum q^n$ a pour somme $\frac{1}{1-q}$ et pour rayon de convergence 1 ; à l'intérieur du disque de convergence, une série entière se dérive terme à terme, et la série dérivée a même rayon.

### Q16
> [!INDICATION]
> Reconnaître une série géométrique de raison $q$, avec $|q|<1$.

#### Solution
*(Exercice 2, I.1)* Pour $q\in\,]-1,1[$,

$$\boxed{S(q)=\sum_{n=0}^{+\infty}q^n=\frac{1}{1-q}}$$

### Q17
> [!INDICATION]
> Les séries $S_1$ et $S_2$ sont les dérivées terme à terme de la série géométrique. Justifier la dérivation terme à terme (théorème sur les séries entières) et conclure pour la convergence.

#### Solution
*(Exercice 2, I.2)* La série géométrique a un rayon de convergence 1. Par dérivation terme à terme, licite pour $|q|<1$, les séries dérivées convergent absolument et

$$S_1(q)=\sum_{n=1}^{+\infty}nq^{n-1}=S'(q)=\frac{1}{(1-q)^2}$$

$$S_2(q)=\sum_{n=2}^{+\infty}n(n-1)q^{n-2}=S''(q)=\frac{2}{(1-q)^3}$$

### Q18
> [!INDICATION]
> Pour $T$ : écrire $nq^n=q\cdot nq^{n-1}$ et sommer à partir de $n=2$ (retirer le terme $n=1$ de $S_1$).

> [!INDICATION]
> Pour $U$ : décomposer $n^2=n(n-1)+n$, puis utiliser $S_2$ et $T$.

#### Solution
*(Exercice 2, I.3)* $T(q)=q\,(S_1(q)-1)$ :

$$T(q)=q\left(\frac{1}{(1-q)^2}-1\right)=\frac{q^2(2-q)}{(1-q)^2}$$

$U(q)=q^2S_2(q)+T(q)$ :

$$U(q)=\frac{2q^2}{(1-q)^3}+\frac{q^2(2-q)}{(1-q)^2}=\frac{q^2(q^2-3q+4)}{(1-q)^3}$$

$$\boxed{T(q)=\frac{q^2(2-q)}{(1-q)^2}}$$

$$\boxed{U(q)=\frac{q^2(q^2-3q+4)}{(1-q)^3}}$$

> [!METHODE]
> Pour sommer $\sum n q^n$ ou $\sum n^2 q^n$ : revenir à la série géométrique par $nq^n=q\cdot nq^{n-1}$ et $n^2=n(n-1)+n$.

## Exercice 2 — II. Le jeu vidéo

On modélise la partie par des événements de Bernoulli indépendants $M_i$ (salle $i$ non vide, probabilité $p$) ; la partie s'arrête à la première paire de salles vides consécutives, et $X$ est le nombre de salles traversées. **Rappel de cours** : formule des probabilités totales avec un système complet d'événements ; indépendance ; pour une variable aléatoire à valeurs entières $\geq2$, $E(X)=\sum n\,P(X=n)$ et $V(X)=E(X^2)-E(X)^2$ dès que les séries convergent.

### Q19
> [!INDICATION]
> Pourquoi au moins 2 salles ? Pourquoi tout entier $n\geq2$ est-il possible ?

#### Solution
*(Exercice 2, II.1)* Il faut deux salles vides consécutives, donc $X\geq2$. Réciproquement, pour $n\geq2$, l'événement $M_1\cap\cdots\cap M_{n-2}\cap\overline{M}_{n-1}\cap\overline{M}_n$ a pour probabilité $p^{n-2}(1-p)^2>0$ et réalise $(X=n)$ :

$$\boxed{X\in\{2,3,4,\dots\}}$$

### Q20
> [!INDICATION]
> « S'arrêter en $n$ » = salles $n-1$ et $n$ vides, et pas de paire de salles vides consécutives parmi les salles anteriores. Traduire pour $n=2,3,4,5$ en intersections de $M_i$ et $\overline{M_i}$.

#### Solution
*(Exercice 2, II.2)*

$$(X=2)=\overline{M_1}\cap\overline{M_2}$$

$$(X=3)=M_1\cap\overline{M_2}\cap\overline{M_3}$$

$$(X=4)=M_2\cap\overline{M_3}\cap\overline{M_4}$$

$$(X=5)=(M_1\cup M_2)\cap M_3\cap\overline{M_4}\cap\overline{M_5}$$

> [!PIEGE]
> Pour $(X=4)$, la salle 1 est quelconque (seule la paire $(2,3)$ pouvait arrêter avant) ; pour $(X=5)$, il faut exclure l'arrêt en 2, d'où le facteur $M_1\cup M_2$.

### Q21
> [!INDICATION]
> Utiliser l'indépendance des $M_i$ et $P(M_i)=p$, $P(\overline{M_i})=1-p$.

#### Solution
*(Exercice 2, II.3)*

$$\boxed{P(X=2)=(1-p)^2}$$

$$\boxed{P(X=3)=p(1-p)^2}$$

$$\boxed{P(X=4)=p(1-p)^2}$$

$$\boxed{P(X=5)=p^2(2-p)(1-p)^2}$$

### Q22
> [!INDICATION]
> Formule des probabilités totales avec $(M_1,\overline{M_1})$. Si $M_1$ : la partie repart de la salle 2 « comme neuve », donc $X=1+X'$. Si $\overline{M_1}$ : regarder $M_2$ (si $\overline{M_2}$, alors $X=2$ ; si $M_2$, $X=2+X''$).

> [!INDICATION]
> Identifier $a$ et $b$ dans $q_n=a\,q_{n-1}+b\,q_{n-2}$.

#### Solution
*(Exercice 2, II.4)* Si $M_1$ : $X=1+X'$ avec $X'$ de même loi que $X$, indépendante, donc $P(X=n\mid M_1)=q_{n-1}$. Si $\overline{M_1}\cap M_2$ : $X=2+X''$, donc $P(X=n\mid\overline{M_1})=p\,q_{n-2}$ pour $n\geq4$. Ainsi, pour $n\geq4$ :

$$q_n=p\,q_{n-1}+(1-p)\,p\,q_{n-2}$$

$$\boxed{a=p,\qquad b=p(1-p)}$$

> [!METHODE]
> « Repartir comme une partie neuve » vient de l'indépendance des salles : c'est le cœur de la récurrence.

### Q23
> [!INDICATION]
> Remplacer $p$ par $\frac13$ dans les valeurs de $a$ et $b$.

#### Solution
*(Exercice 2, II.5)a)* $a=\frac13$, $b=\frac13\times\frac23=\frac29$ :

$$\boxed{\forall n\geq4,\quad q_n=\frac13\,q_{n-1}+\frac29\,q_{n-2}}$$

### Q24
> [!INDICATION]
> Récurrence linéaire d'ordre 2 à coefficients constants : écrire l'équation caractéristique $r^2=\frac13 r+\frac29$ et la résoudre.

> [!INDICATION]
> Déterminer les deux constantes avec $q_2$ et $q_3$ (Q21 avec $p=\frac13$).

#### Solution
*(Exercice 2, II.5)b)* L'équation caractéristique $9r^2-3r-2=0$ a pour racines $r=\frac23$ et $r=-\frac13$, donc $q_n=A\left(\frac23\right)^n+B\left(-\frac13\right)^n$. Avec $q_2=\frac49$, $q_3=\frac4{27}$ : $4A+B=4$, $8A-B=4$, d'où $A=\frac23$, $B=\frac43$. Finalement

$$\boxed{\forall n\geq2,\quad q_n=\frac{2^{n+1}+4(-1)^n}{3^{n+1}}}$$

(On vérifie $\sum_{n\geq2}q_n=1$.)

> [!PIEGE]
> Dans l'énoncé extrait en texte, les exposants de cette formule sont illisibles ; la formule ci-dessus est l'unique solution de la récurrence munie de $q_2$ et $q_3$ (voir la revue).

### Q25
> [!INDICATION]
> $E(X)=\sum_{n\geq2} n\,q_n$ : séparer $q_n$ en ses deux termes géométriques $\left(\frac23\right)^{n+1}$ et $\frac43\left(-\frac13\right)^n$, et reconnaître $T$.

#### Solution
*(Exercice 2, II.6)*

$$E(X)=\sum_{n=2}^{+\infty}n\left(\frac23\right)^{n+1}+\frac43\sum_{n=2}^{+\infty}n\left(-\frac13\right)^n=\frac23\,T\!\left(\frac23\right)+\frac43\,T\!\left(-\frac13\right)$$

$$E(X)=\frac23\times\frac{16}{3}+\frac43\times\frac{7}{48}=\frac{32}{9}+\frac{7}{36}$$

$$\boxed{E(X)=\frac{15}{4}=3{,}75}$$

En moyenne, il faut traverser $3{,}75$ salles pour terminer une partie.

### Q26
> [!INDICATION]
> $E(X^2)=\sum n^2 q_n$ avec la fonction $U$ de I.3, puis $V(X)=E(X^2)-E(X)^2$.

#### Solution
*(Exercice 2, II.7)*

$$E(X^2)=\frac23\,U\!\left(\frac23\right)+\frac43\,U\!\left(-\frac13\right)=\frac23\times\frac{88}{3}+\frac43\times\frac{23}{96}=\frac{176}{9}+\frac{23}{72}=\frac{159}{8}$$

$$V(X)=\frac{159}{8}-\left(\frac{15}{4}\right)^2=\frac{159}{8}-\frac{225}{16}$$

$$\boxed{V(X)=\frac{93}{16}}$$

#### Compléments de cours — Exercice 2 (séries et probabilités)

**Séries entières usuelles.** Pour $|q|<1$ : $\sum_{n\geq0}q^n=\frac{1}{1-q}$, $\sum_{n\geq1}nq^{n-1}=\frac{1}{(1-q)^2}$, $\sum_{n\geq2}n(n-1)q^{n-2}=\frac{2}{(1-q)^3}$ (dérivation terme à terme). En déduire $\sum_{n\geq2}nq^n=\frac{q^2(2-q)}{(1-q)^2}$ et $\sum_{n\geq2}n^2q^n=\frac{q^2(q^2-3q+4)}{(1-q)^3}$ (Q18).

**Loi d'une variable à valeurs entières.** Si $X\in\{2,3,\dots\}$ et $q_n=P(X=n)$, alors $E(X)=\sum_{n\geq2}nq_n$, $E(X^2)=\sum_{n\geq2}n^2q_n$ (séries absolument convergentes ici), $V(X)=E(X^2)-E(X)^2$ (Q25–Q26).

**Récurrence linéaire d'ordre 2.** $q_n=a\,q_{n-1}+b\,q_{n-2}$ : équation caractéristique $r^2=ar+b$ ; si deux racines distinctes $r_1,r_2$, alors $q_n=A r_1^n+B r_2^n$, avec $A,B$ fixés par deux valeurs initiales (Q22–Q24).

**Formule des probabilités totales et indépendance.** Avec un système complet $(M_1,\overline{M_1})$ : $q_n=P(M_1)P(X=n\mid M_1)+P(\overline{M_1})P(X=n\mid\overline{M_1})$. L'indépendance des salles permet d'écrire les lois conditionnelles avec des « parties neuves » (Q22).

## Problème — I. Étude de ch et sh

**Rappel de cours** : parité (paire/impaire), dérivées usuelles, variations à partir du signe de la dérivée, limites aux bornes. ch et sh sont définies par ch$(x)=\frac{e^x+e^{-x}}{2}$, sh$(x)=\frac{e^x-e^{-x}}{2}$.

### Q27
> [!INDICATION]
> Remplacer $x$ par $-x$ dans les définitions et comparer.

#### Solution
*(Problème, I.1)*

$$\mathrm{ch}(-x)=\frac{e^{-x}+e^{x}}{2}=\mathrm{ch}(x)$$

$$\mathrm{sh}(-x)=\frac{e^{-x}-e^{x}}{2}=-\mathrm{sh}(x)$$

Donc **ch est paire et sh est impaire**.

### Q28
> [!INDICATION]
> Développer $(e^x+e^{-x})^2-(e^x-e^{-x})^2$.

#### Solution
*(Problème, I.2)*

$$\mathrm{ch}^2(x)-\mathrm{sh}^2(x)=\frac{(e^x+e^{-x})^2-(e^x-e^{-x})^2}{4}=1$$

$$\boxed{\forall x\in\mathbb{R},\quad \mathrm{ch}^2(x)-\mathrm{sh}^2(x)=1}$$

> [!METHODE]
> L'identité $\mathrm{ch}^2-\mathrm{sh}^2=1$ est l'analogue hyperbolique de $\cos^2+\sin^2=1$ ; elle sert partout (Q28, Q35, Q40).

### Q29
> [!INDICATION]
> Dériver les définitions de ch et sh.

#### Solution
*(Problème, I.3)* ch et sh sont $C^\infty$ sur $\mathbb{R}$ et

$$\mathrm{ch}'(x)=\mathrm{sh}(x)$$

$$\mathrm{sh}'(x)=\mathrm{ch}(x)$$

### Q30
> [!INDICATION]
> Signe de $\mathrm{sh}'=\mathrm{ch}$ ; limites de sh en $\pm\infty$ (comportement de $e^{\pm x}$).

#### Solution
*(Problème, I.4)* $\mathrm{sh}'=\mathrm{ch}>0$ : sh est **strictement croissante** sur $\mathbb{R}$, avec $\mathrm{sh}(0)=0$. De plus

$$\lim_{x\to-\infty}\mathrm{sh}(x)=-\infty$$

$$\lim_{x\to+\infty}\mathrm{sh}(x)=+\infty$$

### Q31
> [!INDICATION]
> Signe de $\mathrm{ch}'=\mathrm{sh}$ (négatif puis positif) ; minimum en 0 ; limites en $\pm\infty$.

#### Solution
*(Problème, I.5)* $\mathrm{ch}'=\mathrm{sh}$ : ch est strictement décroissante sur $\left]-\infty,0\right]$, strictement croissante sur $\left[0,+\infty\right[$, de minimum $\mathrm{ch}(0)=1$. De plus

$$\lim_{x\to\pm\infty}\mathrm{ch}(x)=+\infty$$

## Problème — II. Courbe paramétrée

On étudie $\Gamma:\ x=a\,\mathrm{ch}(t)$, $y=b\,\mathrm{sh}(t)$ avec $a,b>0$. **Rappel de cours** : symétrie de la courbe si le changement $t\mapsto-t$ change le signe d'une seule coordonnée ; point stationnaire si $x'(t)=y'(t)=0$ ; tableau de variations simultanées ; foyer/directrice d'une conique d'excentricité $e$ : $MF=e\cdot d(M,\Delta)$.

### Q32
> [!INDICATION]
> Que deviennent $x(-t)$ et $y(-t)$ ? Quelle symétrie de $\Gamma$ en résulte, et sur quel intervalle peut-on alors restreindre $t$ ?

#### Solution
*(Problème, II.1)* ch paire, sh impaire : $(x(-t),y(-t))=(x(t),-y(t))$. $\Gamma$ est **symétrique par rapport à $(O,\vec i)$**, et l'on peut restreindre l'étude à

$$\boxed{I=[0,+\infty[}$$

### Q33
> [!INDICATION]
> Un point stationnaire exige $x'(t)=y'(t)=0$ ; calculer $x'$ et $y'$ et conclure (on peut aussi minorer $x'^2+y'^2$).

#### Solution
*(Problème, II.2)* $x'(t)=a\,\mathrm{sh}(t)$, $y'(t)=b\,\mathrm{ch}(t)$. $x'(t)=y'(t)=0$ exigerait $\mathrm{sh}(t)=\mathrm{ch}(t)=0$, impossible car $\mathrm{ch}\geq1$. En fait

$$x'(t)^2+y'(t)^2=a^2\mathrm{sh}^2(t)+b^2\mathrm{ch}^2(t)\geq b^2>0$$

$$\boxed{\Gamma \text{ n'admet pas de point stationnaire}}$$

### Q34
> [!INDICATION]
> Signe de $x'=a\,\mathrm{sh}(t)$ et de $y'=b\,\mathrm{ch}(t)$ pour $t\geq0$ ; dresser le tableau de variations simultanées.

#### Solution
*(Problème, II.3)* Pour $t\geq0$ : $x'(t)\geq0$ (nul en 0 seulement), $y'(t)>0$. Tableau :

| $t$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $x'(t)$ | $0$ | $+$ | $+$ |
| $x(t)$ | $a$ | $\nearrow$ | $+\infty$ |
| $y'(t)$ | | $+$ | $+$ |
| $y(t)$ | $0$ | $\nearrow$ | $+\infty$ |

### Q35
> [!INDICATION]
> Calculer $MF^2=(a\,\mathrm{ch}(t)-c)^2+b^2\mathrm{sh}^2(t)$ en utilisant $\mathrm{ch}^2-\mathrm{sh}^2=1$ et $c^2=a^2+b^2$ ; reconnaître un carré.

> [!INDICATION]
> Exprimer $MH$ (distance à la droite verticale $\Delta: x=\frac{a^2}{c}$) puis comparer à $e\cdot MH$ avec $e=\frac ca$.

#### Solution
*(Problème, II.4)a)* Soit $M=(a\,\mathrm{ch}(t),b\,\mathrm{sh}(t))$, $c=\sqrt{a^2+b^2}$, $e=\frac ca$ :

$$MF^2=(a\,\mathrm{ch}(t)-c)^2+b^2\mathrm{sh}^2(t)=(c\,\mathrm{ch}(t)-a)^2$$

et $c\,\mathrm{ch}(t)-a>0$, donc $MF=c\,\mathrm{ch}(t)-a$. D'autre part $MH=x-\frac{a^2}{c}=\frac{a}{c}(c\,\mathrm{ch}(t)-a)$, donc

$$e\cdot MH=\frac{c}{a}\times\frac{a}{c}(c\,\mathrm{ch}(t)-a)=c\,\mathrm{ch}(t)-a=MF$$

$$\boxed{\forall M\in\Gamma,\quad MF=e\cdot MH}$$

> [!METHODE]
> Pour une conique de foyer $F$, directrice $\Delta$, excentricité $e$ : montrer $MF=e\cdot d(M,\Delta)$ en coordonnées, en reconnaissant un carré parfait.

### Q36
> [!INDICATION]
> Partir de $MF=e\cdot MH$ avec $H$ projeté sur $\Delta$ : exprimer $MH$ grâce à $x\geq a$, élever au carré, simplifier avec $c^2=a^2+b^2$.

> [!INDICATION]
> On trouve l'équation d'une hyperbole ; utiliser la bijectivité de ch sur $[0,+\infty[$ pour conclure $x=a\,\mathrm{ch}(t)$, puis le signe de $y$.

#### Solution
*(Problème, II.4)b)* Comme $x\geq a>\frac{a^2}{c}$, on a $MH=x-\frac{a^2}{c}$ et $MF=\frac ca x-a$. Au carré, $(x-c)^2+y^2=\left(\frac ca x-a\right)^2$, ce qui se simplifie en

$$\frac{x^2}{a^2}-\frac{y^2}{b^2}=1$$

ch réalise une bijection de $[0,+\infty[$ sur $[1,+\infty[$, donc il existe un unique $t\geq0$ tel que $x=a\,\mathrm{ch}(t)$ ; alors $y^2=b^2\mathrm{sh}^2(t)$, d'où $y=\pm b\,\mathrm{sh}(t)=b\,\mathrm{sh}(\pm t)$. Dans les deux cas :

$$\boxed{M\in\Gamma}$$

### Q37
> [!INDICATION]
> Construction point par point d'une conique foyer-directrice : pour chaque distance $r$ à la directrice, couper la droite parallèle à $\Delta$ à distance $r$ par le cercle de centre $F$ et de rayon $e\,r$.

#### Solution
*(Problème, II.4)c)* Ici $a=1$, $b=3$ : $c=\sqrt{10}$, $e=\sqrt{10}$, $F=(\sqrt{10},0)$, $\Delta: x=\frac{1}{\sqrt{10}}$. Pour chaque $r\geq1-\frac{1}{\sqrt{10}}$, la droite verticale $x=\frac{1}{\sqrt{10}}+r$ (parallèle à $\Delta$, à distance $r$) coupe le cercle de centre $F$ et de rayon $\sqrt{10}\,r$ en des points de $\Gamma$, symétriques par rapport à $(O,\vec i)$. En faisant varier $r$, on construit $\Gamma$ point par point, sans calcul de coordonnées.

#### Compléments de cours — Problème, parties I et II (ch, sh, courbe paramétrée)

**Fonctions hyperboliques.** ch paire, sh impaire, $\mathrm{ch}\geq1$, $\mathrm{ch}'=\mathrm{sh}$, $\mathrm{sh}'=\mathrm{ch}$, identité $\mathrm{ch}^2-\mathrm{sh}^2=1$ (Q27–Q31). Conséquence : $\frac{1}{\mathrm{ch}^2}=1-\mathrm{th}^2$ (Q40).

**Courbes paramétrées.** Réduction d'étude par symétrie (ici $t\mapsto-t$ inverse le signe de $y$) ; point stationnaire ssi $x'=y'=0$ (Q33) ; variations simultanées dans un tableau (Q34).

**Coniques, définition foyer-directrice.** Une conique de foyer $F$, directrice $\Delta$, excentricité $e>0$ est le lieu des $M$ tels que $MF=e\cdot d(M,\Delta)$. Ici $\Gamma$ est la branche $x\geq a$ de l'hyperbole $\frac{x^2}{a^2}-\frac{y^2}{b^2}=1$ (car $e=\frac ca>1$), de foyer $F(c,0)$ et directrice $x=\frac{a^2}{c}$ avec $c=\sqrt{a^2+b^2}$ (Q35–Q36). Construction point par point : cercles $(F,e\,r)$ et droites parallèles à $\Delta$ à distance $r$ (Q37).

## Problème — III. Étude de th

**Rappel de cours** : formule de Leibniz $(uv)^{(n)}=\sum_{k=0}^n\binom nk u^{(k)}v^{(n-k)}$ ; série entière, coefficients $a_n=\frac{f^{(n)}(0)}{n!}$ ; parité et dérivées (la dérivée d'une fonction impaire est paire, et réciproquement).

### Q38
> [!INDICATION]
> th est un quotient de fonctions $C^\infty$ ; que vaut le dénominateur ?

#### Solution
*(Problème, III.1)* $\mathrm{ch}(x)\geq1>0$ : th est bien définie et $C^\infty$ sur $\mathbb{R}$ comme quotient de fonctions $C^\infty$ à dénominateur non nul :

$$\boxed{\text{th est de classe } C^\infty \text{ sur } \mathbb{R}}$$

### Q39
> [!INDICATION]
> Signe de $\mathrm{th}'=\frac{1}{\mathrm{ch}^2}$ ; limites de $\frac{e^x-e^{-x}}{e^x+e^{-x}}$ en $\pm\infty$.

#### Solution
*(Problème, III.2)* $\mathrm{th}'=\frac{1}{\mathrm{ch}^2}>0$ : th est strictement croissante, $\mathrm{th}(0)=0$, et

$$\lim_{x\to-\infty}\mathrm{th}(x)=-1$$

$$\lim_{x\to+\infty}\mathrm{th}(x)=1$$

### Q40
> [!INDICATION]
> Dériver le quotient th = sh/ch et utiliser $\mathrm{ch}^2-\mathrm{sh}^2=1$.

#### Solution
*(Problème, III.3)a)*

$$\mathrm{th}'(x)=\frac{\mathrm{ch}^2(x)-\mathrm{sh}^2(x)}{\mathrm{ch}^2(x)}=\frac{1}{\mathrm{ch}^2(x)}=1-\mathrm{th}^2(x)$$

$$\boxed{\forall x\in\mathbb{R},\quad \mathrm{th}'(x)=1-\mathrm{th}^2(x)}$$

### Q41
> [!INDICATION]
> $\mathrm{th}^{(n+1)}=(\mathrm{th}')^{(n)}=(1-\mathrm{th}^2)^{(n)}$ : appliquer la formule de Leibniz au produit $\mathrm{th}\times\mathrm{th}$.

#### Solution
*(Problème, III.3)b)*

$$\mathrm{th}^{(n+1)}(x)=-(\mathrm{th}^2)^{(n)}(x)=-\sum_{k=0}^{n}\binom{n}{k}\mathrm{th}^{(k)}(x)\,\mathrm{th}^{(n-k)}(x)$$

$$\boxed{\mathrm{th}^{(n+1)}(x)=-\sum_{k=0}^{n}\binom{n}{k}\mathrm{th}^{(k)}(x)\,\mathrm{th}^{(n-k)}(x)}$$

### Q42
> [!INDICATION]
> Évaluer Q41 en $x=0$ et exprimer $\mathrm{th}^{(k)}(0)=k!\,a_k$ ; diviser par $(n+1)!$.

#### Solution
*(Problème, III.4)* En $x=0$ :

$$\mathrm{th}^{(n+1)}(0)=-n!\sum_{k=0}^{n}a_k a_{n-k}$$

d'où, avec $a_{n+1}=\frac{\mathrm{th}^{(n+1)}(0)}{(n+1)!}$ :

$$\boxed{\forall n\in\mathbb{N},\quad a_{n+1}=-\frac{1}{n+1}\sum_{k=0}^{n}a_k a_{n-k}}$$

### Q43
> [!INDICATION]
> th est impaire : quelle est la parité de $\mathrm{th}^{(2n)}$ ? Que vaut une fonction impaire en 0 ?

#### Solution
*(Problème, III.5)* th est impaire ; or la dérivée d'une fonction impaire est paire, et la dérivée d'une fonction paire est impaire : par récurrence, $\mathrm{th}^{(2n)}$ est impaire pour tout $n$. Une fonction impaire dérivable s'annule en 0 :

$$\boxed{\forall n\in\mathbb{N},\quad \mathrm{th}^{(2n)}(0)=0\quad\text{et}\quad a_{2n}=0}$$

### Q44
> [!INDICATION]
> Écrire le DSE de th avec les $a_n$ ; que reste-t-il d'après Q43 ?

#### Solution
*(Problème, III.6)a)*

$$\boxed{\mathrm{th}(x)=\sum_{n=0}^{+\infty}a_n x^n=\sum_{n=0}^{+\infty}a_{2n+1}\,x^{2n+1}}$$

### Q45
> [!INDICATION]
> Calculer $a_1$ (dérivée en 0), puis $a_3$ et $a_5$ par la récurrence de Q42.

#### Solution
*(Problème, III.6)b)* $a_0=0$, $a_1=\mathrm{th}'(0)=1$. La récurrence donne $a_2=0$, $a_3=-\frac13$, $a_4=0$, $a_5=\frac{2}{15}$ :

$$\boxed{\mathrm{th}(x)=x-\frac{x^3}{3}+\frac{2x^5}{15}+o(x^5)}$$

avec $b_0=0$, $b_1=1$, $b_2=0$, $b_3=-\frac13$, $b_4=0$, $b_5=\frac{2}{15}$.

#### Compléments de cours — Problème, partie III (th, Leibniz, DSE)

**Formule de Leibniz.** $(uv)^{(n)}=\sum_{k=0}^n\binom nk u^{(k)}v^{(n-k)}$. Appliquée à $\mathrm{th}^2$ avec $\mathrm{th}'=1-\mathrm{th}^2$, elle donne la relation de récurrence sur les dérivées (Q41–Q42) : $a_{n+1}=-\frac{1}{n+1}\sum_{k=0}^n a_k a_{n-k}$.

**Parité et dérivées.** La dérivée d'une fonction impaire est paire, et réciproquement ; donc les dérivées d'ordre pair d'une fonction impaire sont impaires et s'annulent en 0 (Q43) : ici $a_{2n}=0$, th a un DSE impair (Q44), et le DL à l'ordre 5 est celui de tanh (Q45).

## Problème — IV. Fonction définie par morceaux

On étudie $f(x)=\frac{\ln(\mathrm{ch}(x))}{x}$ pour $x\neq0$, $f(0)=0$. **Rappel de cours** : équivalents usuels ($\ln(1+u)\sim u$, $\mathrm{ch}(x)-1\sim\frac{x^2}{2}$ en 0), continuité et dérivabilité en un point par les limites du taux d'accroissement, classe $C^k$, séries entières (rayon de convergence, analyticité), développements asymptotiques, intégrales généralisées et critère de comparaison.

### Q46
> [!INDICATION]
> Sur $\mathbb{R}^*$, f est un quotient de fonctions continues. En 0 : écrire $\frac{\ln(\mathrm{ch}(x))}{x}=\frac{\ln(\mathrm{ch}(x))}{\mathrm{ch}(x)-1}\times\frac{\mathrm{ch}(x)-1}{x}$ et passer à la limite.

#### Solution
*(Problème, IV.1)* Sur $\mathbb{R}^*$, f est continue (ch $>0$). En 0, comme $\mathrm{ch}(x)-1\sim\frac{x^2}{2}$ :

$$f(x)=\frac{\ln(\mathrm{ch}(x))}{\mathrm{ch}(x)-1}\times\frac{\mathrm{ch}(x)-1}{x}\xrightarrow[x\to0]{}1\times\mathrm{ch}'(0)=0=f(0)$$

$$\boxed{f\text{ est continue sur } \mathbb{R}}$$

### Q47
> [!INDICATION]
> Taux d'accroissement en 0 : $\frac{f(x)-f(0)}{x}=\frac{\ln(\mathrm{ch}(x))}{x^2}$ ; conclure avec $\mathrm{ch}(x)-1\sim\frac{x^2}{2}$.

#### Solution
*(Problème, IV.2)*

$$\frac{f(x)-f(0)}{x}=\frac{\ln(\mathrm{ch}(x))}{x^2}\xrightarrow[x\to0]{}\frac12$$

Donc f est dérivable en 0 et

$$\boxed{f'(0)=\frac12}$$

### Q48
> [!INDICATION]
> Pour $x\neq0$, calculer $f'(x)=\frac{x\,\mathrm{th}(x)-\ln(\mathrm{ch}(x))}{x^2}$ ; montrer que $f'(x)\to f'(0)$ en 0 par des DL ($\ln(\mathrm{ch}(x))$ à l'ordre 4, th à l'ordre 3).

#### Solution
*(Problème, IV.3)* Sur $\mathbb{R}^*$, $f'(x)=\frac{x\,\mathrm{th}(x)-\ln(\mathrm{ch}(x))}{x^2}$. Au voisinage de 0, $\ln(\mathrm{ch}(x))=\frac{x^2}{2}-\frac{x^4}{12}+o(x^4)$ et $x\,\mathrm{th}(x)=x^2-\frac{x^4}{3}+o(x^4)$, donc

$$f'(x)=\frac12-\frac{x^2}{4}+o(x^2)\xrightarrow[x\to0]{}\frac12=f'(0)$$

Ainsi $f'$ est continue en 0, donc sur $\mathbb{R}$ :

$$\boxed{f\text{ est de classe } C^1 \text{ sur } \mathbb{R}}$$

### Q49
> [!INDICATION]
> Dériver $\ln\circ\mathrm{ch}$ par la formule de dérivation des composées.

#### Solution
*(Problème, IV.4)a)* ch est $C^\infty$ et $>0$, donc

$$(\ln\circ\mathrm{ch})'(x)=\frac{\mathrm{ch}'(x)}{\mathrm{ch}(x)}=\mathrm{th}(x)$$

### Q50
> [!INDICATION]
> $\ln\circ\mathrm{ch}$ est analytique en 0 (composition de fonctions analytiques) ; son rayon est la distance de 0 au plus proche zéro complexe de ch. Lequel ?

> [!INDICATION]
> $\ln\circ\mathrm{ch}$ est paire : son DSE n'a que des puissances paires ; diviser par $x$ pour obtenir celui de $f$. Quel intervalle $J$ obtient-on ?

#### Solution
*(Problème, IV.4)b)* Les zéros complexes de ch sont les $i\left(\frac{\pi}{2}+k\pi\right)$, $k\in\mathbb{Z}$ ; le plus proche de 0 est à distance $\frac{\pi}{2}$, donc le rayon de convergence du DSE de $\ln\circ\mathrm{ch}$ en 0 est $R=\frac{\pi}{2}$. Cette fonction étant paire, $\ln(\mathrm{ch}(x))=\sum_{n\geq1}\gamma_n x^{2n}$ pour $|x|<\frac{\pi}{2}$, et en divisant par $x$ sur $J=\left]-\frac{\pi}{2},\frac{\pi}{2}\right[$ :

$$\boxed{f(x)=\sum_{n=1}^{+\infty}\gamma_n x^{2n-1}\quad\text{sur } J=\left]-\frac{\pi}{2},\frac{\pi}{2}\right[}$$

### Q51
> [!INDICATION]
> Sur $J$, f est somme d'une série entière (donc $C^\infty$) ; sur $\mathbb{R}^*$, c'est un quotient de fonctions $C^\infty$. Conclure.

#### Solution
*(Problème, IV.4)c)* Sur $J$, f est analytique donc $C^\infty$ ; sur $\mathbb{R}^*$, f est quotient de fonctions $C^\infty$ à dénominateur non nul, donc $C^\infty$. Ces ouverts recouvrent $\mathbb{R}$ :

$$\boxed{f\text{ est de classe } C^\infty \text{ sur } \mathbb{R}}$$

### Q52
> [!INDICATION]
> Factoriser ch$(x)$ par $e^x/2$ : $\mathrm{ch}(x)=\frac{e^x}{2}(1+e^{-2x})$ ; prendre le logarithme et utiliser $\ln(1+u)=u-\frac{u^2}{2}+o(u^2)$ avec $u=e^{-2x}$ ; diviser par $x$.

#### Solution
*(Problème, IV.5)a)*

$$\ln(\mathrm{ch}(x))=x-\ln2+e^{-2x}-\frac{e^{-4x}}{2}+o(e^{-4x})$$

$$f(x)=1-\frac{\ln2}{x}+\frac{e^{-2x}}{x}-\frac{e^{-4x}}{2x}+o\left(\frac{e^{-4x}}{x}\right)$$

C'est la forme $c_1+\frac{c_2}{x}+c_3\frac{e^{-\alpha x}}{x}+o\left(\frac{e^{-\alpha x}}{x}\right)$ avec

$$\boxed{c_1=1,\qquad c_2=-\ln2,\qquad c_3=1,\qquad \alpha=2}$$

### Q53
> [!INDICATION]
> Quelle est la limite de chaque terme du développement asymptotique de Q52 ?

#### Solution
*(Problème, IV.5)b)*

$$\boxed{\lim_{x\to+\infty}f(x)=c_1=1}$$

### Q54
> [!INDICATION]
> En $+\infty$, quel est l'équivalent de $1-f(x)$ d'après Q52 ? Comparer avec une intégrale de Riemann. Et en 0, l'intégrande est-elle prolongeable par continuité ?

#### Solution
*(Problème, IV.6)* $1-f$ est continue sur $[0,+\infty[$ et positive (car $f(x)<1$ pour $x>0$, puisque $\mathrm{ch}(x)<e^x$). En $+\infty$ :

$$1-f(x)=\frac{\ln2}{x}-\frac{e^{-2x}}{x}+o\left(\frac{e^{-2x}}{x}\right)\sim\frac{\ln2}{x}$$

L'intégrale $\int_1^{+\infty}\frac{dx}{x}$ diverge (Riemann, exposant 1) : par équivalence de fonctions positives,

$$\boxed{\int_0^{+\infty}(1-f(x))\,dx=+\infty\quad\text{(intégrale divergente)}}$$

#### Compléments de cours — Problème, partie IV (régularité, asymptotique)

**Continuité/dérivabilité en un point par prolongement.** Si $g$ est continue en dehors de 0 et si $g(x)\to L$ en 0, poser $g(0)=L$ rend $g$ continue (Q46). Pour la dérivabilité : limite du taux d'accroissement $\frac{g(x)-g(0)}{x}$ (Q47). Pour la classe $C^1$ : calculer $g'$ hors de 0 et montrer que $g'(x)\to g'(0)$ (Q48), en utilisant des DL.

**Séries entières et classe $C^\infty$.** Une fonction somme d'une série entière sur un ouvert est analytique, donc $C^\infty$ sur cet ouvert (Q50–Q51). Le rayon du DSE de $\ln\circ\mathrm{ch}$ en 0 est la distance de 0 au plus proche zéro de ch dans $\mathbb{C}$, soit $\frac{\pi}{2}$ (les zéros de ch sont $i(\frac{\pi}{2}+k\pi)$).

**Développement asymptotique en $+\infty$.** Factoriser par le terme dominant ($\mathrm{ch}(x)=\frac{e^x}{2}(1+e^{-2x})$), puis $\ln(1+u)=u-\frac{u^2}{2}+o(u^2)$ ; diviser par $x$ (Q52). En déduire les limites (Q53) et, par équivalence $1-f(x)\sim\frac{\ln2}{x}$ puis critère de Riemann, la divergence de $\int_0^{+\infty}(1-f(x))\,dx$ (Q54).

## Bilan

**Méthodes à retenir** :

- Valeurs propres : $\det(A-\lambda I)=0$, factorisation de $\chi_M$ par opération élémentaire quand on connaît un vecteur propre (Q1, Q2, Q13) ; diagonalisabilité par valeurs propres distinctes ou théorème spectral (Q3, Q5) ; commutant lu après réduction, bloc par bloc (Q7–Q9).
- Séries entières : géométrique, dérivées terme à terme, $\sum nq^n$ et $\sum n^2q^n$ par $nq^n=q\cdot nq^{n-1}$ et $n^2=n(n-1)+n$ (Q16–Q18) ; loi d'une variable entière, $E(X)=\sum nq_n$, $V(X)=E(X^2)-E(X)^2$ (Q25–Q26) ; récurrence probabiliste par « partie neuve » et équation caractéristique (Q22, Q24).
- ch/sh : parité, $\mathrm{ch}^2-\mathrm{sh}^2=1$, dérivées croisées (Q27–Q31) ; courbe paramétrée : symétrie, points stationnaires, variations (Q32–Q34) ; conique foyer-directrice $MF=e\cdot MH$ et construction point par point (Q35–Q37).
- th : Leibniz sur $(1-\mathrm{th}^2)^{(n)}$, récurrence sur les $a_n$, parité $\Rightarrow a_{2n}=0$, DL à l'ordre 5 (Q40–Q45).
- $f=\frac{\ln\circ\mathrm{ch}}{x}$ : continuité/dérivabilité en 0 par équivalents, $C^1$ par DL de $f'$, $C^\infty$ par série entière de rayon $\frac{\pi}{2}$ (Q46–Q51) ; DA en $+\infty$ par factorisation de ch, divergence de l'intégrale par $1-f\sim\frac{\ln2}{x}$ (Q52–Q54).

**Pré-requis à revoir** : déterminant et opérations élémentaires, polynôme caractéristique et diagonalisabilité (théorème spectral), réduction et commutant ; dérivation terme à terme des séries entières ; probabilités (Bernoulli, indépendance, probabilités totales, espérance/variance) ; formules de Leibniz et DSE ; courbes paramétrées et coniques ; équivalents, DL, DA, intégrales généralisées (Riemann, comparaison).

**Questions classiques transposables à d'autres sujets** : Q1–Q3 (spectre paramétré), Q7–Q9 (commutant par réduction), Q13–Q15 (factorisation de $\chi$, multiplicités), Q17–Q18 (sommes de séries), Q22–Q24 (récurrence probabiliste, équation caractéristique), Q25–Q26 (moments via les sommes de référence), Q35–Q37 (foyer-directrice, construction), Q41–Q45 (Leibniz et coefficients de DSE), Q46–Q51 (prolongement, classe $C^k$, série entière), Q52–Q54 (DA et intégrale divergente).

**Limite** : la formule annoncée en II.5)b, dont les exposants sont perdus dans l'extraction texte du sujet, a été reconstruite en solution unique de la récurrence de II.5)a avec $q_2=\frac49$, $q_3=\frac4{27}$ (voir la revue).
