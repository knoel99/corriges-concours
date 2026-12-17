# Agro-Véto TB — Méthodes de calcul et raisonnement 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

Épreuve A TB–0521. Les trois exercices sont traités intégralement, dans l’ordre du sujet.

## Algèbre. Diagonaliser une matrice triangulaire

### 1. Valeur propre 1

> [!INDICATION]
> Lire la première colonne de $A$.

#### Solution

$A(1,0,0)^{\mathsf T}=(1,0,0)^{\mathsf T}$. Le vecteur étant non nul, il est propre pour 1.

### 2. Valeur propre 4

> [!INDICATION]
> Examiner d’abord l’équation sur la deuxième coordonnée.

#### Solution

$Av=4v$ donne $z=y$ puis $y+2z=3x$, donc $x=y=z$. Ainsi $(1,1,1)$, non nul, est propre pour 4.

### 3. Valeur propre 3

> [!INDICATION]
> Comparer les premières coordonnées de $A(a,1,0)^{\mathsf T}$ et de $3(a,1,0)^{\mathsf T}$.

#### Solution

$a+1=3a$, d’où $a=1/2$.

### 4. Passage à une base propre

> [!INDICATION]
> Aligner les colonnes sur l’ordre de la diagonale.

#### Solution

$D=\operatorname{diag}(1,3,4)$ et $P_0=\begin{pmatrix}1&1/2&1\\0&1&1\\0&0&1\end{pmatrix}$. Son déterminant vaut 1. Ses colonnes propres donnent $AP_0=P_0D$.

### 5. Sous-espace propre

> [!INDICATION]
> Réécrire la condition sous forme d’un noyau.

#### Solution

$F=\ker(u-4\operatorname{Id})$. Le noyau d’une application linéaire est un sous-espace vectoriel de $\mathbb R^3$.

### 6. Base de F

> [!INDICATION]
> Reprendre les solutions du système de la question 2.

#### Solution

$F=\{t(1,1,1):t\in\mathbb R\}$. Le vecteur $(1,1,1)$ est non nul et engendre $F$, il en forme une base.

### 7. Produits matriciels

> [!INDICATION]
> La multiplication à droite par une diagonale agit sur les colonnes.

#### Solution

$MD=\begin{pmatrix}1&3a&4x\\0&3&4y\\0&0&4z\end{pmatrix}$ et $AM=\begin{pmatrix}1&a+1&x+y+2z\\0&3&3y+z\\0&0&4z\end{pmatrix}$.

### 8. Équivalence

> [!INDICATION]
> Comparer séparément les trois colonnes.

#### Solution

Les deux premières colonnes sont égales car $3a=a+1$. Pour la troisième, l’égalité signifie précisément $u(x,y,z)=4(x,y,z)$. C’est la condition d’appartenance à $F$, même quand le vecteur est nul.

### 9. Unicité de la matrice de passage

> [!INDICATION]
> Changer l’échelle d’un vecteur propre.

#### Solution

Non. Par exemple $Q=2P_0$ est inversible, distincte de $P_0$, et $Q^{-1}AQ=(P_0^{-1}/2)A(2P_0)=D$.

## Probabilités A. Une variable de Bernoulli

### 1. Événement $V=2$

> [!INDICATION]
> Calculer $2^0$ et $2^1$.

#### Solution

$V=2^U$. L’événement $V=2$ coïncide avec $U=1$, de probabilité $p$.

### 2. Loi de V

> [!INDICATION]
> Associer à chaque issue sa probabilité.

#### Solution

$\begin{array}{c|cc}v&1&2\\ \hline \mathbb P(V=v)&1-p&p\end{array}$

### 3. Calcul de $g_U$

> [!INDICATION]
> Employer l’espérance d’une variable discrète.

#### Solution

$g_U=\mathbb E(V)=1(1-p)+2p=1+p$.

### 4. Cas certain

> [!INDICATION]
> Quelle valeur doit alors prendre $p$ ?

#### Solution

$1+p=2$ implique $p=1$ et $\mathbb P(U=1)=1$. La loi de $U$ est la loi certaine en 1.

## Probabilités B. Variable à trois valeurs

### 1. Troisième probabilité

> [!INDICATION]
> La somme des masses vaut un.

#### Solution

$\mathbb P(X=2)=1-p-q$.

### 2. Valeurs de Z

> [!INDICATION]
> Distinguer les exposants pairs et impairs.

#### Solution

$Z=(-1)^X$ vaut 1 si $X=0$ ou 2, et $-1$ si $X=1$.

### 3. Probabilité de la valeur positive

> [!INDICATION]
> Les deux issues correspondantes sont disjointes.

#### Solution

$\mathbb P(Z=1)=p+(1-p-q)=1-q$.

### 4. Espérance alternée

> [!INDICATION]
> Utiliser les deux masses de la loi de Z.

#### Solution

$h_X=1(1-q)-q=1-2q$.

### 5. Espérance de $2^X$

> [!INDICATION]
> Appliquer le transfert aux valeurs 0, 1 et 2.

#### Solution

$g_X=2^0p+2q+4(1-p-q)=4-3p-2q$.

### 6. Cas uniforme

> [!INDICATION]
> Les trois probabilités valent $1/3$.

#### Solution

$g_X=(1+2+4)/3=7/3$ et $h_X=(1-1+1)/3=1/3$.

## Probabilités C. Caractériser la loi

### 1. Résolution du système

> [!INDICATION]
> Déterminer d’abord $y$ par la première équation.

#### Solution

$1-2y=1/3$ donne $y=1/3$. Puis $4-3x-2/3=7/3$ donne $x=1/3$. Chacune des étapes est réversible.

### 2. Détermination de la loi

> [!INDICATION]
> Les inconnues du système sont les masses en zéro et en un.

#### Solution

Par B4 et B5, $(p,q)$ satisfait le système de C1, donc $p=q=1/3$. La masse restante vaut $1/3$ et la loi est uniforme sur $\{0,1,2\}$.

### 3. Équivalence

> [!INDICATION]
> Citer distinctement les deux implications.

#### Solution

La loi uniforme entraîne le couple d’espérances annoncé par B6. Réciproquement, C2 établit que ces espérances imposent la loi uniforme, sous l’hypothèse que $X$ prend ses valeurs dans $\{0,1,2\}$.

## Analyse A. Les deux fonctions exponentielles

### 1. Valeurs en zéro

> [!INDICATION]
> Utiliser $e^0=1$.

#### Solution

$f(0)=(1+1)/2=1$ et $g(0)=(1-1)/2=0$.

### 2. Parité

> [!INDICATION]
> Examiner les fonctions au point opposé.

#### Solution

Pour tout $x$, $f(-x)=(e^{-x}+e^x)/2=f(x)$, donc $f$ est paire. De même $g(-x)=-g(x)$, donc $g$ est impaire.

### 3. Dérivée de l’exponentielle composée

> [!INDICATION]
> Dériver aussi l’exposant.

#### Solution

$\frac{\mathrm d}{\mathrm dx}e^{-x}=-e^{-x}$.

### 4. Dérivée de g

> [!INDICATION]
> Tenir compte du signe situé devant $e^{-x}$.

#### Solution

$g'(x)=(e^x+e^{-x})/2=f(x)$.

### 5. Dérivée de f

> [!INDICATION]
> Dériver la demi-somme.

#### Solution

$f'(x)=(e^x-e^{-x})/2=g(x)$.

### 6.a. Signe des exponentielles

> [!INDICATION]
> L’exposant est réel, de signe quelconque.

#### Solution

$e^x>0$ et $e^{-x}>0$ sur $\mathbb R$.

### 6.b. Signe de f

> [!INDICATION]
> Utiliser la somme de deux nombres strictement positifs.

#### Solution

$f(x)=(e^x+e^{-x})/2>0$ pour tout réel $x$.

### 7.a. Variations de g

> [!INDICATION]
> Réutiliser la dérivée de g.

#### Solution

$g'=f>0$ sur $\mathbb R$, donc $g$ est strictement croissante sur $\mathbb R$.

### 7.b. Signe de g

> [!INDICATION]
> Situer $g(x)$ par rapport à $g(0)$.

#### Solution

Comme $g$ est strictement croissante et $g(0)=0$, elle est négative pour $x<0$, nulle en 0, positive pour $x>0$.

### 8. Variations de f

> [!INDICATION]
> Reporter le signe précédent sur sa dérivée.

#### Solution

$f'=g$ est négative sur $]-\infty,0[$ et positive sur $]0,+\infty[$. La fonction décroît strictement jusqu’à 0, puis croît strictement.

### 9. Tableau

> [!INDICATION]
> À chaque extrémité une exponentielle tend vers l’infini et l’autre vers zéro.

#### Solution

$\begin{array}{c|ccccc}x&-\infty&&0&&+\infty\\ \hline f(x)&+\infty&\searrow&1&
earrow&+\infty\end{array}$

## Analyse B. Identités

### 1. Produit

> [!INDICATION]
> Factoriser une différence de carrés.

#### Solution

$2f(x)g(x)=(e^x+e^{-x})(e^x-e^{-x})/2=(e^{2x}-e^{-2x})/2=g(2x)$. Ainsi $\alpha=2$.

### 2. Dérivée d’un carré

> [!INDICATION]
> Appliquer la règle de la chaîne.

#### Solution

$(f^2)'(x)=2f(x)f'(x)=2f(x)g(x)=g(2x)$.

### 3. Dérivée de u

> [!INDICATION]
> Comparer les dérivées des deux carrés.

#### Solution

$u'=2ff'-2gg'=2fg-2gf=0$.

### 4. Constante

> [!INDICATION]
> Déterminer la constante en un point simple.

#### Solution

Une fonction dérivable de dérivée nulle sur l’intervalle $\mathbb R$ est constante. Ici $u(0)=1^2-0^2=1$, donc $f(x)^2-g(x)^2=1$.

## Analyse C. Recherche d’un extremum

### 1. Sur la diagonale

> [!INDICATION]
> Employer l’identité de B4.

#### Solution

$h(x,x)=f(x)^2-g(x)^2=1$ pour tout réel $x$.

### 2.a. Dérivée partielle en x

> [!INDICATION]
> Fixer $y$ et appliquer B2.

#### Solution

$\partial_x h(x,y)=2f(x)g(x)=g(2x)$.

### 2.b. Dérivée partielle en y

> [!INDICATION]
> Seul le terme de signe négatif dépend de $y$.

#### Solution

$\partial_y h(x,y)=-2g(y)f(y)=-g(2y)$.

### 2.c. Condition nécessaire

> [!INDICATION]
> Le domaine est ouvert et les dérivées existent.

#### Solution

En un point intérieur où $h$ admet un extremum local, ses deux dérivées partielles s’annulent. L’annulation du gradient seule ne garantit pas la présence d’un extremum.

### 2.d. Point critique

> [!INDICATION]
> Utiliser le seul zéro de g.

#### Solution

$g(2x)=g(2y)=0$ impose $x=y=0$. L’origine est le seul point critique.

### 3.a. Signe sur le premier axe

> [!INDICATION]
> Remplacer $f(x)^2-1$ par un carré.

#### Solution

$h(x,0)-h(0,0)=f(x)^2-1=g(x)^2\ge0$, avec inégalité stricte si $x
e0$.

### 3.b. Signe sur le second axe

> [!INDICATION]
> Utiliser $f(0)=1$.

#### Solution

$h(0,x)-h(0,0)=-g(x)^2\le0$, avec inégalité stricte si $x
e0$.

### 4. Conclusion

> [!INDICATION]
> Considérer tout voisinage du seul point critique.

#### Solution

Dans tout voisinage de l’origine, on trouve sur les axes des valeurs strictement supérieures et strictement inférieures à $h(0,0)$. L’origine est un point selle. Puisqu’elle était le seul point critique, $h$ n’admet aucun extremum local sur $\mathbb R^2$.
