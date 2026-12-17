# B/L · Mathématiques · 14 juin 2023 · Planche 2 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Préparation à l’oral

Pendant les 90 minutes de préparation, réserver du temps au dessin final. Les deux exercices seront présentés dans l’ordre choisi. Pour la présentation initiale de 10 à 15 minutes conseillée, montrer un calcul où intervient l’indépendance, puis établir le quotient de deux fonctions successives au tableau.

## Exercice 1 · Aire d’un rectangle aléatoire

Les longueurs indépendantes $B$ et $H$ suivent la même loi géométrique de paramètre $0<p<1$ sur les entiers strictement positifs. On écrit $q=1-p$, si bien que $\mathbb P(B=k)=p q^{k-1}$ pour $k\ge1$.

### Question 1.1

> [!INDICATION]
> Lister les couples ordonnés d’entiers strictement positifs dont le produit vaut 2.

#### Solution

Un rectangle de base 1 et de hauteur 2 et un rectangle de base 2 et de hauteur 1 correspondent à deux issues distinctes. La première a pour probabilité $\mathbb P(B=1)\mathbb P(H=2)=p(pq)$. L’indépendance justifie le produit. En additionnant les probabilités des deux issues, on obtient $2p^2(1-p)$.

### Question 1.2

> [!INDICATION]
> Écrire l’aire comme produit puis utiliser l’hypothèse portant sur les deux longueurs.

#### Solution

Une longueur géométrique sur les entiers positifs a pour espérance $1/p$. On peut le retrouver par $\mathbb E(B)=\sum_{k\ge1}\mathbb P(B\ge k)=\sum_{k\ge1}q^{k-1}=1/p$. L’indépendance des deux longueurs permet alors de multiplier leurs espérances. L’aire moyenne vaut $1/p^2$.

### Question 1.3

> [!INDICATION]
> Décomposer l’événement en fonction de la valeur commune des deux côtés.

#### Solution

Pour être un carré de côté $k$, il faut que la base et la hauteur valent toutes les deux $k$. On obtient donc $(pq^{k-1})^2$ par indépendance. Chaque carré a une unique longueur de côté, ce qui autorise la somme sur $k\ge1$. C’est une série géométrique de premier terme $p^2$ et de raison $q^2<1$. Comme $1-q^2=p(2-p)$, la probabilité demandée vaut $p/(2-p)$.

## Exercice 2 · Une suite de fonctions et ses croisements

Pour $n\ge1$ et $t>0$, on étudie $f_n(t)=(t/n)^n\exp(t+n)$.

### Question 2.1

> [!INDICATION]
> Dériver le logarithme de la fonction, qui est strictement positive.

#### Solution

Fixons $n$. La dérivée de $n\log(t/n)$ par rapport à $t$ est $n/t$. Ainsi $f'_n(t)/f_n(t)=1+n/t$. Les deux facteurs de $f'_n(t)=f_n(t)(1+n/t)$ sont strictement positifs sur le domaine. Chaque courbe monte quand $t$ augmente.

### Question 2.2

> [!INDICATION]
> Lorsque le rang varie, isoler la puissance de rang n. Lorsque la variable varie, garder n constant.

#### Solution

Fixons d’abord une abscisse $t>0$. Au-delà du rang $2et$, la base $et/n$ est au plus $1/2$. Dans $e^t(et/n)^n$, le facteur $e^t$ est constant et la puissance tend vers zéro. Fixons ensuite le rang $n$. Pour $t\ge n$ le facteur $(t/n)^n$ vaut au moins 1, et l’exponentielle tend vers $+\infty$ avec $t$. Ces deux limites décrivent respectivement une suite d’ordonnées à abscisse fixe et une seule courbe parcourue vers la droite.

### Question 2.3

> [!INDICATION]
> Prendre le logarithme de la seconde puissance. La première est son inverse.

#### Solution

Écrivons $\log((1+1/n)^n)=\log(1+1/n)/(1/n)$. Ce quotient tend vers 1, dérivée de $u\mapsto\log(1+u)$ en zéro. En revenant à l’exponentielle, on trouve $e$. Cette limite étant non nulle, l’inverse tend vers $1/e$.

### Question 2.4

> [!INDICATION]
> Former le rapport des deux fonctions au même point. Le facteur exponentiel qui dépend de t se simplifie.

#### Solution

La comparaison porte sur deux valeurs positives. Dans leur quotient, $e^{t+n+1}/e^{t+n}=e$ et $t^{n+1}/t^n=t$. Il reste $e\,t\,n^n/(n+1)^{n+1}$. Cette fonction linéaire de $t$ passe par 1 exactement en $t_n=(n+1)^{n+1}/(e n^n)$. À gauche, $f_{n+1}<f_n$. À droite, la courbe du rang $n+1$ passe au-dessus de celle du rang $n$.

### Question 2.5

> [!INDICATION]
> Faire apparaître la puissance étudiée à la question 2.3.

#### Solution

En divisant la formule de $t_n$ par $n$, on lit $e^{-1}(1+1/n)^{n+1}$. La puissance contient un facteur de plus qu’à la question 2.3. Ce facteur tend vers 1 et les $n$ autres, pris ensemble, vers $e$. Le quotient tend donc vers 1 et les abscisses de croisement partent vers $+\infty$.

### Question 2.6

> [!INDICATION]
> Placer d’abord les intersections successives, puis respecter l’ordre des deux courbes de chaque côté.

#### Solution

Prolongeons les courbes en zéro pour les dessiner. À petite abscisse positive, $f_1>f_2>f_3>f_4$, d’après le signe de chaque quotient $t/t_n$. Plaçons les points d’abscisses $t_1\simeq 1{,}47$, $t_2\simeq 2{,}48$ et $t_3\simeq 3{,}49$. Ils marquent les intersections des couples de rangs $(1,2)$, $(2,3)$ et $(3,4)$. Chaque fonction continue de croître des deux côtés. Le second dessin utilise une échelle logarithmique en ordonnée pour montrer les trois croisements. Cette échelle conserve leur position en abscisse et l’ordre des courbes.

![Les quatre premiers rangs sur axes linéaires puis logarithmiques en ordonnée. Les points repèrent les trois croisements consécutifs.](figures/courbes-et-croisements.svg)

Pour lire la limite en $n$, gardons une abscisse et imaginons y ajouter les courbes suivantes. Les ordonnées des grands rangs tendent vers zéro, alors que suivre une seule courbe vers la droite conduit à des ordonnées arbitrairement grandes.

## Bilan

Le produit des longueurs décrit l’aire et leur égalité caractérise un carré. Dans le second exercice, le quotient $f_{n+1}/f_n$ donne à lui seul les croisements et le sens du dépassement. La limite de $(1+1/n)^n$ en fixe ensuite l’échelle.
