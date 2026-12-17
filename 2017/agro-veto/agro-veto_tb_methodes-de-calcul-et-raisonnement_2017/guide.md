# Agro-Véto TB — Méthodes de calcul et raisonnement 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

Les exercices d’algèbre, de probabilités et d’analyse sont traités intégralement, avec le graphe demandé et les sous-questions.

## Algèbre. Changement de base

### 1.a. Rang et nullité

> [!INDICATION]
> Comparer les lignes de $A$ et appliquer le théorème du rang.

#### Solution

Les deux premières lignes sont identiques et la troisième en est indépendante. Le rang vaut 2 et $\dim\ker f=3-2=1$.

### 1.b. Noyau

> [!INDICATION]
> Il suffit de trouver un vecteur non nul dans le noyau de dimension 1.

#### Solution

$A(1,1,1)^{\mathsf T}=0$, puisque chaque ligne a pour somme zéro. Le vecteur non nul $u=(1,1,1)$ engendre donc le noyau.

### 1.c. Antécédent

> [!INDICATION]
> Écrire les première et troisième composantes de $f(x,y,-1)$.

#### Solution

L’égalité $x+1=1$ donne $x=0$. Puis $2x-y+1=1$ donne $y=0$. On choisit $v=(0,0,-1)$.

### 1.d. Base de trois vecteurs

> [!INDICATION]
> Résoudre la relation de dépendance composante par composante.

#### Solution

$\alpha u+\beta v+\gamma w=(\alpha,\alpha+\gamma,\alpha-\beta)$. Si ce vecteur est nul, $\alpha=\beta=\gamma=0$. Les trois vecteurs indépendants forment une base de $\mathbb R^3$.

### 2.a. Image de $w$

> [!INDICATION]
> Lire la deuxième colonne de la matrice.

#### Solution

$w=(0,1,0)$, donc $f(w)=(0,0,-1)=v$.

### 2.b. Matrice dans la base

> [!INDICATION]
> Écrire les coordonnées de $0,u,v$ dans l’ordre $u,v,w$.

#### Solution

$f(u)=0$, $f(v)=u$, $f(w)=v$. Les colonnes sont $(0,0,0)$, $(1,0,0)$ et $(0,1,0)$, donc la matrice est $N$.

### 2.c. Passage

> [!INDICATION]
> Placer en colonnes les trois vecteurs exprimés dans la base canonique.

#### Solution

On obtient $P=\begin{pmatrix}1&0&0\\1&0&1\\1&-1&0\end{pmatrix}$ et $[x]_{\rm can}=P[x]_{(u,v,w)}$.

### 2.d. Inverse

> [!INDICATION]
> Reprendre les composantes de la combinaison de 1.d.

#### Solution

Les coordonnées de $(x,y,z)$ dans la base sont $(x,x-z,y-x)$. Ainsi $P^{-1}=\begin{pmatrix}1&0&0\\1&0&-1\\-1&1&0\end{pmatrix}$.

### 2.e. Similitude

> [!INDICATION]
> Appliquer les changements de base aux coordonnées d’un vecteur et de son image.

#### Solution

La relation $AP=PN$ exprime les trois images de 2.b en coordonnées canoniques. En multipliant à gauche par $P^{-1}$, on obtient $P^{-1}AP=N$.

### 3.a. Premières puissances de $N$

> [!INDICATION]
> Suivre ce que deviennent les trois vecteurs de la base sous deux ou trois applications.

#### Solution

$N^2$ a pour unique coefficient non nul un 1 en ligne 1, colonne 3. $N^3$ est nulle.

### 3.b. Puissances suivantes

> [!INDICATION]
> Isoler le facteur $N^3$.

#### Solution

Pour $n\ge3$, $N^n=N^3N^{n-3}=0$.

### 3.c. Puissances de $A$

> [!INDICATION]
> Conjuguer les résultats précédents et distinguer le rang zéro.

#### Solution

$A^0=I_3$, $A^1=A$. Le produit $A^2$ a pour trois lignes identiques $(-1,1,0)$. Pour $n\ge3$, $A^n=PN^nP^{-1}=0$.

### 4.a. Endomorphisme nul

> [!INDICATION]
> Identifier la matrice de la composée dans la base canonique.

#### Solution

$f^3$ est représenté par $A^3=0$. Il envoie donc tout vecteur sur le vecteur nul.

### 4.b. Valeur propre

> [!INDICATION]
> Itérer l’égalité caractérisant un vecteur propre non nul.

#### Solution

Si $f(z)=\lambda z$ et $z
e0$, alors $0=f^3(z)=\lambda^3z$. Ainsi $\lambda^3=0$ et $\lambda=0$.

### 4.c. Conséquence d’une diagonalisation

> [!INDICATION]
> Toute base de diagonalisation est formée de vecteurs propres.

#### Solution

La seule valeur propre possible étant 0, chacun des vecteurs d’une telle base vérifierait $f(z)=0$ et appartiendrait au noyau.

### 4.d. Conclusion

> [!INDICATION]
> Comparer la dimension du noyau à celle de l’espace.

#### Solution

Une droite de dimension 1 ne peut contenir trois vecteurs indépendants. Par contradiction, $f$ n’est pas diagonalisable.

## Probabilités. Cours et transfert

### 1.1. Répartition sur les négatifs

> [!INDICATION]
> Utiliser le support d’une variable exponentielle.

#### Solution

Pour $x<0$, $F_X(x)=\mathbb P(X\le x)=0$ car $X\ge0$ presque sûrement.

### 1.2. Espérance de $X$

> [!INDICATION]
> Rappeler la moyenne d’une loi exponentielle de taux $\lambda$.

#### Solution

$\mathbb E X=1/\lambda=1$.

### 1.3.a. Intégrale

> [!INDICATION]
> Évaluer une primitive sur un intervalle fini puis prendre la limite.

#### Solution

$\int_0^\infty e^{-2t}\,\mathrm dt=[-e^{-2t}/2]_0^\infty=1/2$.

### 1.3.b. Espérance de $Y$

> [!INDICATION]
> Multiplier la fonction transformante par la densité de $X$.

#### Solution

Par transfert, $\mathbb E Y=\int_0^\infty e^{-t}e^{-t}\,\mathrm dt=1/2$.

## Probabilités. Répartition de la transformée

### 2.1. Inéquation

> [!INDICATION]
> Distinguer une borne non positive avant de prendre un logarithme.

#### Solution

Pour $a\le0$, l’inéquation $e^{-x}\le a$ n’a aucune solution. Si $a>0$, elle équivaut à $-x\le\ln a$, soit $x\ge-\ln a$.

### 2.2.a. Événements

> [!INDICATION]
> Remplacer $x$ par la valeur de $X$ dans l’équivalence.

#### Solution

Pour $a>0$, les événements $\{Y\le a\}$ et $\{X\ge-\ln a\}$ coïncident et ont donc même probabilité.

### 2.2.b. Fonction de répartition

> [!INDICATION]
> Justifier le passage de l’inégalité stricte à l’inégalité large.

#### Solution

$F_Y(a)=1-\mathbb P(X<-\ln a)=1-F_X(-\ln a)$, puisque $X$ admet une densité et ne porte aucune masse ponctuelle.

### 2.2.c. Au-delà de 1

> [!INDICATION]
> Le logarithme d’un nombre supérieur à 1 est positif.

#### Solution

Pour $a>1$, $-\ln a<0$ et $F_X(-\ln a)=0$, donc $F_Y(a)=1$.

### 2.2.d. Segment unité

> [!INDICATION]
> Traiter à part la borne où le logarithme n’existe pas.

#### Solution

Pour $0<a\le1$, $-\ln a\ge0$, d’où $F_Y(a)=e^{\ln a}=a$. Pour $a=0$, $Y>0$ presque sûrement et $F_Y(0)=0$.

### 2.3. Négatifs

> [!INDICATION]
> Une exponentielle est strictement positive.

#### Solution

Pour $a<0$, l’événement $\{Y\le a\}$ est impossible, donc $F_Y(a)=0$.

### 2.4. Graphe

> [!INDICATION]
> Relier les deux points de raccord par la fonction identité.

#### Solution

La courbe est horizontale de hauteur 0 jusqu’à $(0,0)$, droite de pente 1 de $(0,0)$ à $(1,1)$, puis horizontale de hauteur 1.

![Fonction de répartition de la variable Y.](figures/p2-repartition.svg)

## Probabilités. Densité

### 3.1.a. Régularité

> [!INDICATION]
> Comparer les limites latérales aux valeurs des deux raccords.

#### Solution

Les trois morceaux sont affines et donc dérivables dans chacun des intervalles ouverts. Ils coïncident en 0 et en 1 par continuité, donc $F_Y$ est continue sur $\mathbb R$.

### 3.1.b. Dérivée par morceaux

> [!INDICATION]
> Lire la pente de chacun des trois segments.

#### Solution

$F'_Y=0$ sur $]-\infty,0[$ et $]1,+\infty[$, tandis que $F'_Y=1$ sur $]0,1[$.

### 3.2. Loi

> [!INDICATION]
> Les valeurs de la densité en deux points sont sans incidence.

#### Solution

Une densité est l’indicatrice de $[0,1]$. On reconnaît $Y\sim\mathcal U([0,1])$, d’espérance $1/2$ comme en 1.3.b.

## Analyse. Fonction rationnelle

### 1.1. Dérivée

> [!INDICATION]
> Dériver l’inverse d’une fonction affine.

#### Solution

Sur $]-a/k,+\infty[$, $f'(x)=-k/(kx+a)^2$.

### 1.2. Limites

> [!INDICATION]
> Le dénominateur reste positif sur l’intervalle.

#### Solution

Quand $x\to(-a/k)^+$, $kx+a\to0^+$ et $f(x)\to+\infty$. Quand $x\to+\infty$, $f(x)\to0^+$.

### 1.3. Variations

> [!INDICATION]
> Utiliser $k>0$ pour fixer le signe de $f'$.

#### Solution

La dérivée est strictement négative partout. Sur $]-a/k,+\infty[$, le tableau se lit $+\infty\searrow0$.

### 1.4. Identité différentielle

> [!INDICATION]
> Mettre au même dénominateur la dérivée et le carré.

#### Solution

$f'(x)+kf(x)^2=-k/(kx+a)^2+k/(kx+a)^2=0$.

### 1.5.a. Présence de zéro

> [!INDICATION]
> Comparer la borne gauche à zéro.

#### Solution

Pour $a,k>0$, $-a/k<0$, donc $0\in]-a/k,+\infty[$.

### 1.5.b. Valeur initiale

> [!INDICATION]
> Remplacer $x$ par 0 dans la fonction.

#### Solution

$f(0)=1/a$, donc $f(0)=1$ impose $a=1$.

## Analyse. Équation différentielle

### 2.1.a. Inversion d’une solution

> [!INDICATION]
> Utiliser explicitement la propriété admise de non-annulation.

#### Solution

Une solution non nulle ne s’annule en aucun point de $I$. Son inverse $u=1/y$ est donc défini et dérivable sur $I$, avec $u'=-y'/y^2$.

### 2.1.b. Dérivée constante

> [!INDICATION]
> Remplacer $y'$ par son expression issue de l’équation.

#### Solution

Comme $y'=-ky^2$, on trouve $u'=k$ en tout point de $I$.

### 2.1.c. Expression des solutions

> [!INDICATION]
> Intégrer la dérivée constante sur un intervalle.

#### Solution

Il existe $a\in\mathbb R$ tel que $u(x)=kx+a$. Donc $y(x)=1/(kx+a)$ sur $I$, où le dénominateur doit rester non nul. La solution identiquement nulle, exclue par hypothèse, satisfait aussi l’équation.

### 2.2.a. Continuité

> [!INDICATION]
> Rappeler le lien entre dérivabilité et continuité.

#### Solution

Les trois fonctions sont supposées dérivables sur $I$. Elles y sont donc continues.

### 2.2.b. Exclusion de $y_3$

> [!INDICATION]
> Utiliser les signes aux abscisses 1 et 2.

#### Solution

Comme $y_3(1)=1/5>0$ et $y_3(2)=-1/4<0$, la continuité assure un zéro dans $]1,2[$. La fonction est non identiquement nulle et s’annule, ce que la propriété admise exclut pour une solution.

### 2.2.c. Tableau des inverses

> [!INDICATION]
> Vérifier si les valeurs aux quatre abscisses équidistantes sont en progression arithmétique.

#### Solution

Aux abscisses $0,1,2,3$, l’inverse de $y_1$ vaut $1,3,5,7$ et celui de $y_2$ vaut $1/9,1/5,1/3,1/2$. Seule la première liste est compatible avec une fonction affine. Les données permettent donc d’écarter $y_2$ et de retenir $y_1$ comme candidate.

### 2.2.d. Paramètres

> [!INDICATION]
> Lire l’ordonnée à l’origine et la pente des valeurs inverses.

#### Solution

En supposant $y_1$ effectivement solution, $a=1$ et $k=2$. Ainsi $y_1(x)=1/(2x+1)$ sur son intervalle de définition contenant $[0,3]$.
