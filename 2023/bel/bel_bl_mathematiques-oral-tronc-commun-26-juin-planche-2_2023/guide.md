# B/L · Mathématiques · 26 juin 2023 · Planche 2 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Préparation à l’oral

Pour le produit, noter l’angle au rang courant avant d’appliquer la formule de l’angle double. Pour le jeu, convenir dès le début que le gain est toujours celui d’Alice. Le rapport attend que l’indépendance des choix soit justifiée au moment du calcul de l’espérance.

## Exercice 1 · Un produit de Viète

Posons $\theta_n=\pi/2^{n+1}$ et $a_n=2\cos\theta_n$ pour $n\ge0$. Pour $n\ge1$, le nombre $a_n$ est strictement positif et $b_n=2/a_n$.

### Question 1.1

> [!INDICATION]
> Relier les angles consécutifs par la formule du cosinus de l’angle double.

#### Solution

À partir de $\cos(2t)=2\cos^2t-1$, écrire $4\cos^2t=2+2\cos(2t)$. Pour $t=\theta_{n+1}$ le membre de gauche est $a_{n+1}^2$ et celui de droite $2+a_n$. La racine positive convient car le cosinus est positif sur $]0,\pi/4]$.

### Question 1.2

> [!INDICATION]
> Commencer à $n=0$, puis utiliser quatre fois la même récurrence.

#### Solution

Le point de départ est $a_0=0$. Chaque étape consiste à ajouter deux, puis à prendre la racine positive. On trouve $a_1=\sqrt2$, $a_2=\sqrt{2+\sqrt2}$, $a_3=\sqrt{2+\sqrt{2+\sqrt2}}$ et $a_4=\sqrt{2+\sqrt{2+\sqrt{2+\sqrt2}}}$. Il y a exactement $n$ racines emboîtées dans $a_n$.

### Question 1.3

> [!INDICATION]
> Associer le nouveau facteur du produit avec le sinus du nouvel angle.

#### Solution

Au premier rang l’identité $\sin(2t)=2\sin t\cos t$ transforme $\sin\theta_1\,a_1$ en $\sin(\pi/2)=1$. Supposons ensuite $\sin\theta_n\prod_{k=1}^n a_k=1$. Dans le produit au rang suivant, isolons $a_{n+1}$. On a $\sin\theta_{n+1}\,a_{n+1}=\sin(2\theta_{n+1})=\sin\theta_n$. Le produit se réduit donc exactement à celui de l’hypothèse, ce qui termine la récurrence.

### Question 1.4

> [!INDICATION]
> Faire apparaître le quotient du sinus par son argument au voisinage de zéro.

#### Solution

On a $t_n=\pi2^{-n}\to0$ et $2^n=\pi/t_n$. Le quotient $\sin(t_n)/t_n$ est le taux d’accroissement de la fonction sinus entre zéro et $t_n$. Sa limite est $\cos(0)=1$. En remultipliant par $\pi$, on obtient $\lim_n2^n\sin(2^{-n}\pi)=\pi$.

### Question 1.5

> [!INDICATION]
> Remplacer le produit des inverses des $a_k$ à l’aide de l’identité de récurrence.

#### Solution

Chaque facteur $b_k=2/a_k$ apporte un facteur 2 au numérateur. L’expression demandée vaut $2^{n+1}/(a_1\cdots a_n)$. Le produit au dénominateur est non nul, et la question 3 donne son inverse, $\sin\theta_n$. On obtient donc la suite de la question 4 décalée de un rang. Elle converge vers $\pi$.

## Exercice 2 · Un jeu à trois signes

Les vecteurs colonnes $v=(p,f,c)^{\mathsf T}$ et $v'=(p',f',c')^{\mathsf T}$ donnent les probabilités des signes pierre, feuille et ciseaux pour Alice et pour Bob. Chacun a des coordonnées positives ou nulles de somme un. Leurs choix sont indépendants.

### Question 2.1

> [!INDICATION]
> Calculer d’abord les trois coordonnées du vecteur $Mv$.

#### Solution

La première ligne de la matrice donne $f-2c$, la deuxième $-p+3c$ et la troisième $2p-3f$. Former le produit scalaire avec $v'$ revient à pondérer ces composantes successivement par $p'$, $f'$ et $c'$. On trouve $p'(f-2c)+f'(-p+3c)+c'(2p-3f)$.

### Question 2.2

> [!INDICATION]
> Grouper les neuf résultats possibles selon le signe de Bob, et justifier les probabilités conjointes.

#### Solution

Contre un Bob jouant pierre à coup sûr, le gain moyen d’Alice vaut $f-2c$. Contre feuille il vaut $-p+3c$, contre ciseaux $2p-3f$. Comme les choix sont indépendants, les probabilités d’Alice gardent les mêmes valeurs dans ces trois calculs. Plus directement, les termes du gain total sont les gains de chaque paire multipliés par les produits des probabilités des signes. En pondérant les trois valeurs par $(p',f',c')$, on retrouve exactement le produit scalaire de la question 1, même lorsqu’une composante de $v'$ est nulle.

### Question 2.3

> [!INDICATION]
> Résoudre les deux premières lignes du système homogène et contrôler la troisième.

#### Solution

Dans ce calcul les coordonnées sont réelles, sans contrainte de probabilité. La première équation fixe la deuxième coordonnée au double de la troisième. La deuxième fixe la première au triple de la troisième. La dernière équation est alors satisfaite. Tous les vecteurs du noyau s’écrivent $r(3,2,1)$, et ce vecteur non nul forme à lui seul une base.

### Question 2.4

> [!INDICATION]
> Tester une à une les trois stratégies pures de Bob.

#### Solution

Si Bob joue toujours pierre, puis toujours feuille, puis toujours ciseaux, le gain espéré d’Alice teste successivement chacune des trois coordonnées de $Mv$. Il ne peut être partout nul que si $Mv=0$. Inversement $Mv=0$ assure le résultat pour toute stratégie mixte de Bob. Dans le noyau, les poids d’Alice sont donc dans le rapport $3:2:1$. Les normaliser pour que leur somme soit $1$ fournit $(1/2,1/3,1/6)$ et aucun autre vecteur.

![Le point du triangle représente la stratégie d’Alice qui annule son gain moyen contre tout choix de Bob.](figures/triangle-des-strategies.svg)

### Question 2.5

> [!INDICATION]
> Quelle relation à coefficients strictement positifs satisfont les trois coordonnées de $Mv$ ?

#### Solution

Les trois revenus d’Alice contre les trois choix purs de Bob sont $r=f-2c$, $s=-p+3c$ et $t=2p-3f$. Un calcul direct donne $3r+2s+t=0$. Si $v$ diffère du vecteur obtenu en question 4, ces revenus ne sont pas tous nuls. Ils ne peuvent être tous positifs ou nuls, car leur somme pondérée deviendrait strictement positive. Le même argument exclut qu’ils soient tous négatifs ou nuls. Bob dispose donc d’au moins un choix pur de chaque signe pour le gain moyen d’Alice.

## Bilan

La formule du sinus double ramène le produit emboîté à un taux d’accroissement. Pour le jeu, le noyau de la matrice fixe les proportions de l’unique stratégie équilibrée, et une somme pondérée nulle révèle les choix adverses de gains opposés.
