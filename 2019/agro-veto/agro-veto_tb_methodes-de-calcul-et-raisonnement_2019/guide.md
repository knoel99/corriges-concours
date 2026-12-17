# Agro-Véto TB — Méthodes de calcul et raisonnement 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

Les trois exercices sont traités intégralement, avec les sous-questions de calcul et les justifications demandées.

## Analyse. Suite auxiliaire

### 1.1. Premiers termes

> [!INDICATION]
> Appliquer deux fois la relation $u_{n+1}=u_n/2+1$.

#### Solution

Depuis $u_0=4$, on trouve $u_1=3$ puis $u_2=5/2$.

### 1.2. Point fixe

> [!INDICATION]
> Regrouper les deux termes qui contiennent $L$.

#### Solution

$L=L/2+1$ donne $L/2=1$ et $L=2$.

### 1.3. Suite géométrique

> [!INDICATION]
> Soustraire le point fixe de part et d’autre de la récurrence.

#### Solution

Pour $a_n=u_n-2$, $a_{n+1}=u_n/2-1=a_n/2$. La raison vaut $1/2$ et $a_0=2$.

### 1.4. Expression explicite

> [!INDICATION]
> Revenir de $a_n$ à $u_n$.

#### Solution

La formule géométrique donne $a_n=2(1/2)^n$, donc $u_n=2+2^{1-n}$.

### 1.5. Limite

> [!INDICATION]
> Utiliser la valeur absolue de la raison.

#### Solution

Puisque $0<1/2<1$, $2^{1-n}$ tend vers zéro et $u_n\to2$.

## Analyse. Deuxième suite

### 2.1. Existence et signe

> [!INDICATION]
> Vérifier que le dénominateur de la récurrence reste strictement positif.

#### Solution

$v_0=1/4>0$. Si $v_n$ est défini et positif, le dénominateur $1+2v_n$ et le numérateur $2v_n$ sont positifs. Le quotient $v_{n+1}$ existe et est positif, ce qui termine la récurrence.

### 2.2. Inverse

> [!INDICATION]
> La positivité autorise la prise des inverses.

#### Solution

$1/v_{n+1}=(1+2v_n)/(2v_n)=1/(2v_n)+1$.

### 2.3. Convergence

> [!INDICATION]
> Comparer la suite des inverses à la suite auxiliaire.

#### Solution

L’inverse vaut 4 au rang zéro et vérifie exactement la récurrence de $u_n$. Donc $v_n=1/u_n=1/[2(1+2^{-n})]\to\ell=1/2$.

### 2.4. Équivalent

> [!INDICATION]
> Réduire la différence au même dénominateur avant de passer à la limite.

#### Solution

$v_n-\ell=-2^{-n}/[2(1+2^{-n})]\sim-2^{-n-1}$. Le signe négatif correspond à l’approche par valeurs inférieures.

## Probabilités. Normalisation de la densité

### 1.1. Somme des intégrales

> [!INDICATION]
> Combiner les intégrandes sur le même intervalle.

#### Solution

$I+J=\int_0^\pi(\sin^2x+\cos^2x)\,\mathrm dx=\pi$.

### 1.2. Intégrale de fréquence double

> [!INDICATION]
> Appliquer la règle de dérivation composée.

#### Solution

La dérivée de $\tfrac12\sin(2x)$ vaut $\cos(2x)$. Ainsi $K=[\tfrac12\sin(2x)]_0^\pi=0$.

### 1.3. Différence

> [!INDICATION]
> Retrouver la formule de l’angle double.

#### Solution

$J-I=\int_0^\pi\cos(2x)\,\mathrm dx=K=0$.

### 1.4. Valeur de $I$

> [!INDICATION]
> Résoudre le système formé de la somme et de la différence.

#### Solution

On a $I=J$ et $2I=\pi$, donc $I=\pi/2$.

### 1.5. Densité

> [!INDICATION]
> Une densité positive doit avoir intégrale 1.

#### Solution

La fonction est continue par morceaux et positive pour $a\ge0$. Son intégrale vaut $a\pi/2$, ce qui impose $a=2/\pi$.

## Probabilités. Espérance de X

### 2.1. Primitive

> [!INDICATION]
> Dériver un cosinus d’angle double pour vérifier le coefficient.

#### Solution

Une primitive de $\tfrac12\sin(2x)$ est $-\tfrac14\cos(2x)$.

### 2.2. Intégration par parties

> [!INDICATION]
> Dériver $x$ et intégrer $\cos(2x)$.

#### Solution

Les deux fonctions sont de classe $C^1$. L’intégrale vaut $[x\sin(2x)/2]_0^\pi-\int_0^\pi\sin(2x)/2\,\mathrm dx=0$, puisque le crochet est nul et que $\cos(2\pi)=\cos0$.

### 2.3. Linéarisation

> [!INDICATION]
> Exprimer $\cos(2x)$ en fonction de $\sin^2x$.

#### Solution

$\sin^2x=(1-\cos(2x))/2$, donc $\alpha=1/2$ et $\beta=-1/2$.

### 2.4. Espérance

> [!INDICATION]
> Insérer la densité et utiliser l’intégrale précédente.

#### Solution

$X$ est bornée presque sûrement, donc intégrable. On trouve $\mathbb E X=\pi^{-1}\int_0^\pi[x-x\cos(2x)]\,\mathrm dx=\pi/2$.

## Probabilités. Fonction de répartition

### 3.1. Primitive du sinus carré

> [!INDICATION]
> Intégrer séparément les deux termes de la linéarisation.

#### Solution

Une primitive est $S(x)=x/2-\sin(2x)/4$.

### 3.2. Hors du support

> [!INDICATION]
> Distinguer les deux composantes du complémentaire.

#### Solution

Pour $x<0$, $\mathbb P(X\le x)=0$. Pour $x>\pi$, cette probabilité vaut 1.

### 3.3. Fonction de répartition

> [!INDICATION]
> Pour un point intérieur, intégrer la densité de 0 à ce point.

#### Solution

Sur $[0,\pi]$, $F(x)=(2/\pi)[S(x)-S(0)]=x/\pi-\sin(2x)/(2\pi)$. Elle est nulle à gauche de 0 et vaut 1 à droite de $\pi$. Les raccords donnent bien 0 et 1.

### 3.4. Probabilité centrale

> [!INDICATION]
> La variable est positive presque sûrement.

#### Solution

$\mathbb P(\lvert X\rvert\le\pi/2)=F(\pi/2)=1/2$.

## Probabilités. Espérance de cos(X)

### 4.1. Intégrale

> [!INDICATION]
> Reconnaître la dérivée d’une puissance de $\sin x$.

#### Solution

$\int_0^\pi\cos x\sin^2x\,\mathrm dx=[\sin^3x/3]_0^\pi=0$.

### 4.2. Transfert

> [!INDICATION]
> Intégrer la fonction de $X$ contre la densité de $X$.

#### Solution

Le théorème de transfert donne $\mathbb E[\cos X]=(2/\pi)\int_0^\pi\cos x\sin^2x\,\mathrm dx=0$.

## Algèbre. Diagonalisation de J

### 1.1. Inverse de P

> [!INDICATION]
> Multiplier la matrice candidate par $P$ et examiner le facteur diagonal.

#### Solution

En appelant $B$ la matrice entière proposée, le produit $PB=3I_3$. Ainsi $P$ est inversible, $P^{-1}=B/3$ et $a=1/3$.

### 1.2. Valeur propre nulle

> [!INDICATION]
> Chercher un vecteur non nul dont la somme des coordonnées est nulle.

#### Solution

$J(1,-1,0)^{\mathsf T}=0$ avec $(1,-1,0)
e0$, donc 0 est valeur propre.

### 1.3. Base du noyau

> [!INDICATION]
> Résoudre une seule équation de somme nulle.

#### Solution

$E_0=\{(x,y,z):x+y+z=0\}$. Les vecteurs $(1,-1,0)$ et $(0,1,-1)$ sont indépendants et engendrent ce plan. Ils en forment une base.

### 1.4. Autre valeur propre

> [!INDICATION]
> Calculer explicitement l’image du vecteur proposé.

#### Solution

$J(1,1,1)^{\mathsf T}=3(1,1,1)^{\mathsf T}$. Le vecteur est non nul et correspond à la valeur propre 3.

### 1.5. Dimension de l’espace associé

> [!INDICATION]
> Exploiter à la fois un mineur et une dépendance des lignes.

#### Solution

Les lignes de $J-3I_3$ ont pour somme zéro. Le mineur supérieur gauche vaut $4-1=3
e0$, donc le rang est 2. Le théorème du rang donne $\dim E_3=3-2=1$.

### 1.6. Une base propre

> [!INDICATION]
> Reconnaître les colonnes de $P$.

#### Solution

Les deux premières colonnes sont la base de $E_0$ trouvée, la troisième engendre $E_3$. Ainsi $JP=PD$ avec $D=\operatorname{diag}(0,0,3)$, ce qui diagonalise $J$.

### 1.7. Puissances en base propre

> [!INDICATION]
> Dans le produit de matrices conjuguées, simplifier les facteurs intermédiaires.

#### Solution

Pour tout $n\ge1$, $P^{-1}J^nP=(P^{-1}JP)^n=D^n=\operatorname{diag}(0,0,3^n)$.

### 1.8. Retour à la base initiale

> [!INDICATION]
> Remarquer que $D^n$ est un multiple de $D$.

#### Solution

$D^n=3^{n-1}D$ pour $n\ge1$. En conjuguant par $P$, on obtient $J^n=3^{n-1}J$.

## Algèbre. Non-diagonalisabilité de A

### 2.1. Produits

> [!INDICATION]
> Pour les produits par $J$, observer les sommes sur chaque colonne et chaque ligne.

#### Solution

Les sommes des lignes et colonnes de $N$ sont nulles, donc $JN=NJ=0$. En écrivant $N=(1,-1,0)^{\mathsf T}(1,1,-2)$, le produit scalaire intermédiaire vaut zéro et $N^2=0$.

### 2.2. Matrice nilpotente

> [!INDICATION]
> Que peut être une matrice diagonale dont le carré est nul ?

#### Solution

Si $N$ était semblable à une diagonale $D$, on aurait $D^2=0$, donc toutes ses entrées diagonales seraient nulles. Il suivrait $N=0$, en contradiction avec son coefficient supérieur gauche égal à 1.

### 2.3.a. Décomposition

> [!INDICATION]
> Comparer d’abord la dernière ligne, puis la première entrée.

#### Solution

$A=3J+N$, soit $a=3$, $b=1$. Cette identité se vérifie coefficient par coefficient.

### 2.3.b. Preuve par contradiction

> [!INDICATION]
> Réécrire $N$ comme somme et justifier la commutation avant d’appliquer le résultat admis.

#### Solution

Si $A$ était diagonalisable, $A$ et $-3J$ seraient diagonalisables et commuteraient, car $JN=NJ=0$ et $A=3J+N$. Leur somme $N$ serait diagonalisable, ce qui contredit 2.2.

## Algèbre. Puissances de A

### 3.1. Carré et cube

> [!INDICATION]
> Les produits croisés avec $N$ s’annulent.

#### Solution

$A^2=9J^2=27J$ puis $A^3=27J(3J+N)=243J$.

### 3.2. Puissance générale

> [!INDICATION]
> Utiliser le binôme pour deux matrices qui commutent.

#### Solution

Dès $n\ge2$, tous les termes contenant $N$ s’annulent par $JN=0$ ou $N^2=0$. Il reste $A^n=3^nJ^n=3^{2n-1}J$.

## Application. Feu tricolore

### 4.1. Probabilité de rouge

> [!INDICATION]
> Conditionner sur la couleur à l’instant précédent.

#### Solution

Rouge, orange et vert forment une partition à l’instant $n$. La formule des probabilités totales, avec les probabilités conditionnelles de passage au rouge, donne $r_{n+1}=(4r_n+4o_n+v_n)/9$.

### 4.2. Orange et vert

> [!INDICATION]
> Lire la deuxième puis la troisième ligne de la matrice de transition.

#### Solution

$o_{n+1}=(2r_n+2o_n+5v_n)/9$ et $v_{n+1}=(3r_n+3o_n+3v_n)/9=1/3$.

### 4.3. Loi au rang $n$

> [!INDICATION]
> Itérer la même relation matricielle.

#### Solution

$X_{n+1}=MX_n$ entraîne $X_n=M^nX_0$ avec $M=A/9$ et $X_0=(0,0,1)^{\mathsf T}$.

### 4.4. Comportement à long terme

> [!INDICATION]
> La formule de $A^n$ s’applique dès le rang 2.

#### Solution

Pour tout $n\ge2$, $M^n=J/3$ et $X_n=(1/3,1/3,1/3)^{\mathsf T}$. La loi uniforme est donc atteinte exactement après deux transitions.
