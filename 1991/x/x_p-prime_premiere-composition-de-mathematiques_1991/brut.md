# X P prime — Première composition de mathématiques 1991 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie le problème de Dirichlet sur un rectangle discret. La partie I établit une récurrence pour les polynômes caractéristiques de matrices tridiagonales et en déduit une orthogonalité. La partie II résout une récurrence vectorielle à valeurs imposées aux deux extrémités. La partie III l'applique au problème de Dirichlet. La partie IV calcule explicitement les valeurs et vecteurs propres des matrices de la partie I.

## Partie I

On note $A_n=\alpha I_n+\beta J_n$, où $\alpha,\beta$ sont réels et $\beta\ne0$. La matrice $J_n$ a des $1$ sur les deux diagonales voisines de la diagonale principale et des $0$ ailleurs. On utilise les polynômes caractéristiques $P_n$ de $A_n$ et la convention $P_0=1$.

### Q1

#### Solution

Pour $n\ge1$, la matrice $A_n$ est réelle symétrique. Elle est donc diagonalisable dans une base orthonormée réelle et son spectre est réel. Puisque $P_n$ est son polynôme caractéristique, **tous les zéros de $P_n$ sont réels**.

### Q2

#### Solution

Chaque $P_n$ est réel, unitaire et de degré $n$. Pour tout $d\ge0$, la famille $(P_0,\ldots,P_d)$ est libre, car le terme de plus haut degré d'une combinaison linéaire non triviale ne peut s'annuler. Comme elle a $d+1$ éléments, c'est une base de $\mathbb C_d[X]$, l'espace des polynômes de degré au plus $d$.

Pour $Q\in\mathbb C[X]$, on note $\lambda_n(Q)$ sa coordonnée dans cette base pour tout $d$ tel que $Q$ et $P_n$ appartiennent à $\mathbb C_d[X]$. Agrandir $d$ ne change aucune coordonnée déjà calculée, puisque l'on complète la décomposition par des zéros. Les coordonnées sont linéaires, comme on le vérifie en plaçant deux polynômes dans un même $\mathbb C_d[X]$. Elles sont les seules qui vérifient

$$
\boxed{Q=\sum_{n\ge0}\lambda_n(Q)P_n}
$$

La somme est finie pour chaque $Q$.

### Q3

#### Solution

Pour $n\ge2$, développons $\det(XI_n-A_n)$ selon la première ligne. L'entrée diagonale $X-\alpha$ contribue pour $(X-\alpha)P_{n-1}$. La deuxième entrée vaut $-\beta$ et son cofacteur porte un signe moins. Dans le mineur correspondant, la première colonne a pour seule entrée non nulle $-\beta$, en première ligne. Son déterminant vaut donc $-\beta P_{n-2}$, avec la convention du déterminant vide pour $n=2$. Ainsi

$$
\boxed{P_n=(X-\alpha)P_{n-1}-\beta^2P_{n-2}}
$$

### Q4

#### Solution

La définition de $P_1$ donne

$$
\boxed{XP_0=P_1+\alpha P_0}
$$

La récurrence de la question I.3 au rang $n+1$ donne, pour $n\ge1$,

$$
\boxed{XP_n=P_{n+1}+\alpha P_n+\beta^2P_{n-1}}
$$

Toutes les autres coordonnées sont nulles.

### Q5

#### Solution

**a) Coefficient de $P_0$ dans $X^mP_n$.** Montrons par récurrence sur $m\ge0$ les deux formules suivantes. Pour $m<n$,

$$
\boxed{\lambda_0(X^mP_n)=0}
$$

Pour $m=n$,

$$
\boxed{\lambda_0(X^nP_n)=\beta^{2n}}
$$

Pour $m=0$, les coordonnées de $P_n$ dans sa propre base donnent les deux résultats. Supposons-les établis au rang $m$ et prenons $n\ge m+1$. La question I.4 donne

$$
\lambda_0(X^{m+1}P_n)=\lambda_0(X^mP_{n+1})+\alpha\lambda_0(X^mP_n)+\beta^2\lambda_0(X^mP_{n-1})
$$

Les deux premiers termes sont nuls puisque $m<n$. Si $n>m+1$, le troisième l'est aussi. Si $n=m+1$, le troisième vaut $\beta^2\beta^{2(n-1)}$, soit $\beta^{2n}$.

**b) Orthogonalité.** Si $m<n$, on développe $P_m$ en monômes de degré strictement inférieur à $n$ et on applique a). Le cas $m>n$ s'en déduit par commutativité du produit. Ainsi, pour $m\ne n$,

$$
\boxed{\lambda_0(P_mP_n)=0}
$$

Comme $P_n$ est unitaire, seul son terme dominant contribue lorsque $m=n$, ce qui donne

$$
\lambda_0(P_n^2)=\beta^{2n}
$$

**c) Positivité.** Écrivons $Q=\sum_j c_jP_j$. Les $P_j$ sont réels, donc $\overline Q=\sum_j\overline{c_j}P_j$. Grâce à b), les termes croisés s'annulent et

$$
\boxed{\lambda_0(Q\overline Q)=\sum_j\beta^{2j}|c_j|^2}
$$

Les poids $\beta^{2j}$ sont strictement positifs. **La quantité est positive ou nulle, et elle s'annule exactement lorsque $Q=0$.**

### Q6

#### Solution

La question I.5a donne $\lambda_0(P_nR)=0$ pour tout polynôme $R$ de degré inférieur à $n$. Si $P_n$ admettait une racine multiple $r$, celle-ci serait réelle par I.1. On pourrait alors écrire $P_n=(X-r)^2R$ avec $R$ réel non nul de degré $n-2$. Or $P_nR$ est le carré du polynôme réel non nul $(X-r)R$. Par I.5c, $\lambda_0(P_nR)>0$, ce qui contredit l'orthogonalité. **Tous les zéros de $P_n$ sont simples.**

## Partie II

Dans cette partie, $A_n=4I_n-J_n$. On utilise la norme d'opérateur induite par la norme euclidienne sur $\mathbb C^n$.

### Q1

#### Solution

Pour $Z=(z_1,\ldots,z_n)$, on pose $z_0=z_{n+1}=0$. Par définition de $J_n$, la coordonnée d'indice $j$ pour $1\le j\le n$ vaut

$$
(J_nZ)_j=z_{j-1}+z_{j+1}
$$

L'identité $|u+v|^2+|u-v|^2=2(|u|^2+|v|^2)$, sommée sur ces couples de coordonnées, donne

$$
4\|Z\|^2-\|J_nZ\|^2=2\bigl(|z_1|^2+|z_n|^2\bigr)+\sum_{j=1}^n|z_{j-1}-z_{j+1}|^2
$$

L'annulation du membre de droite impose $z_1=0$ et $z_{j+1}=z_{j-1}$ pour tout $j$. Avec $z_0=0$, tous les $z_j$ sont alors nuls. Ainsi $\|J_nZ\|<2\|Z\|$ pour $Z\ne0$. Le maximum de $\|J_nZ\|$ est atteint sur la sphère unité, qui est compacte, donc

$$
\boxed{\|J_n\|<2}
$$

### Q2

#### Solution

Soit $\mu$ une valeur propre de $A_n$ et $Z$ un vecteur propre non nul associé. La matrice $A_n$ étant réelle symétrique, $\mu$ est réelle. La relation $J_nZ=(4-\mu)Z$ donne $|4-\mu|\le\|J_n\|$. Par la question II.1, $|4-\mu|<2$, d'où

$$
\boxed{\mu>2}
$$

### Q3

#### Solution

Soit $(e_1,\ldots,e_n)$ une base propre de $A_n$ et $\mu_j$ la valeur propre associée à $e_j$. On définit $T_n$ dans cette base par $T_ne_j=t_je_j$, où

$$
t_j=\frac{\mu_j+\sqrt{\mu_j^2-4}}{2}
$$

Comme $\mu_j>2$, on a $t_j>1$. Par construction, $t_j$ résout $t_j^2-\mu_jt_j+1=0$, donc $t_j+t_j^{-1}=\mu_j$. La matrice $T_n$ est inversible et l'égalité sur la base propre donne

$$
\boxed{A_n=T_n+T_n^{-1}}
$$

Pour tout entier $k\ne0$, les valeurs propres de $T_n^k-I_n$ sont les $t_j^k-1$, toutes non nulles. **La matrice $T_n^k-I_n$ est donc inversible.**

### Q4

#### Solution

Pour $k\ge0$, posons $S_k=T_n^k-T_n^{-k}$. On a $S_0=0$ puis, puisque $A_n=T_n+T_n^{-1}$, on obtient pour $k\ge2$

$$
S_k=A_n S_{k-1}-S_{k-2}
$$

Pour $k\ge1$, $S_k=T_n^{-k}(T_n^{2k}-I_n)$ est inversible par II.3. On obtient une suite qui satisfait la récurrence et les deux conditions imposées en posant, pour $0\le k\le q$,

$$
\boxed{V_k=S_kS_q^{-1}W}
$$

Réciproquement, toute suite satisfaisant la récurrence et $V_0=0$ est déterminée par $V_1$. En posant $C=S_1^{-1}V_1$, on a $V_k=S_kC$ pour tout $k$, car ces deux suites ont les mêmes premiers termes et la même récurrence. La condition $V_q=W$ impose $C=S_q^{-1}W$. **La suite est unique.**

## Partie III

Le rectangle discret $R$ a pour abscisses entières $0,\ldots,p+1$ et pour ordonnées entières $0,\ldots,q+1$. Son intérieur $R^\circ$ est formé des points avec $1\le x\le p$ et $1\le y\le q$. Sur la frontière, $F_1,F_2,F_3,F_4$ sont respectivement les côtés inférieur, supérieur, gauche et droit sans leurs extrémités, et $S$ est l'ensemble des sommets.

Une fonction $h$ sur $R$ est harmonique si, pour tout $(x,y)\in R^\circ$,

$$
4h(x,y)=h(x-1,y)+h(x+1,y)+h(x,y-1)+h(x,y+1)
$$

Le problème de Dirichlet impose en plus que $h$ coïncide avec la donnée $\varphi$ sur $\partial R$.

### Q1

#### Solution

Supposons $\varphi=0$ sur $\partial R\setminus F_2$. Pour $0\le k\le q+1$, formons le vecteur $V_k$ de coordonnées $h(i,k)$ pour $1\le i\le p$. Les valeurs aux extrémités des lignes intérieures sont nulles. Pour $2\le k\le q+1$, la somme des deux voisins horizontaux dans la ligne d'ordonnée $k-1$ est donc représentée par $J_pV_{k-1}$. Les équations d'harmonicité sur cette ligne s'écrivent

$$
4V_{k-1}=J_pV_{k-1}+V_{k-2}+V_k
$$

On obtient, pour $2\le k\le q+1$,

$$
\boxed{V_k=A_pV_{k-1}-V_{k-2}}
$$

Ici $A_p=4I_p-J_p$, puisque les vecteurs considérés appartiennent à $\mathbb C^p$. Les conditions au bas et en haut sont $V_0=0$ et $V_{q+1}=W$, où $W$ a pour coordonnées $\varphi(i,q+1)$.

Réciproquement, une suite vérifiant ce système définit $h$ sur les lignes intérieures et sur $F_1,F_2$. En complétant par les valeurs prescrites sur $F_3,F_4$ et $S$, on retrouve les équations d'harmonicité à chaque point intérieur. **Le problème a donc une unique solution**, par II.4 appliquée avec la dimension $p$ et l'indice final $q+1$.

### Q2

#### Solution

Si $\varphi$ est nulle hors de $S$, posons $h=\varphi$ sur $\partial R$ et $h=0$ sur $R^\circ$. Aucun sommet ne peut être voisin d'un point intérieur, car leurs deux coordonnées diffèrent. Toute équation d'harmonicité a donc ses deux membres nuls. Deux solutions pour cette même donnée auraient une différence harmonique de donnée nulle, laquelle est nulle d'après III.1 avec $W=0$.

Dans le cas général, écrivons $\varphi$ comme la somme de ses restrictions à $F_1,F_2,F_3,F_4,S$, chacune prolongée par zéro sur le reste de la frontière. On connaît déjà le prolongement des données portées par $F_2$ et par $S$. La réflexion $(x,y)\mapsto(x,q+1-y)$ ramène $F_1$ à $F_2$. L'échange des coordonnées $(x,y)\mapsto(y,x)$ ramène $F_4$ au côté supérieur du rectangle dont les dimensions $p$ et $q$ sont échangées. L'application $(x,y)\mapsto(y,p+1-x)$ fait de même pour $F_3$. Ces transformations préservent le voisinage et donc l'harmonicité.

La somme des cinq prolongements est harmonique par linéarité et prend la donnée $\varphi$ sur $\partial R$. L'unicité découle de nouveau de III.1 appliquée à la différence de deux solutions. **Le problème de Dirichlet a une unique solution pour toute donnée $\varphi$.**

## Partie IV

Le sujet admet l'existence des polynômes $Q_n$ de degré $n$ qui vérifient, pour tout angle $x$ tel que $\sin x\ne0$,

$$
Q_n(\cos x)=\frac{\sin((n+1)x)}{\sin x}
$$

### Q1

#### Solution

Pour $n\ge2$, les formules d'addition du sinus donnent

$$
\sin((n+1)x)=2\cos x\,\sin(nx)-\sin((n-1)x)
$$

Pour $x\in(0,\pi)$, on divise par $\sin x$ et on applique la définition des $Q_j$ à chacun des trois termes. Comme le cosinus parcourt $(-1,1)$ sur cet intervalle, les deux polynômes coïncident sur une infinité de points. On obtient

$$
\boxed{Q_n(X)=2XQ_{n-1}(X)-Q_{n-2}(X)}
$$

### Q2

#### Solution

La définition trigonométrique donne $Q_0=1$ et $Q_1=2X$. En notant $P_n^{(\alpha,\beta)}$ les $P_n$ de la partie I, la récurrence de I.3 appliquée à $(\alpha,\beta)=(0,1)$ et évaluée en $2X$ est celle de IV.1. Les deux premiers termes coïncident, donc, pour tout $n\ge0$,

$$
\boxed{Q_n(X)=P_n^{(0,1)}(2X)}
$$

### Q3

#### Solution

Pour les paramètres généraux $\alpha,\beta$, la suite des polynômes $\beta^nQ_n((X-\alpha)/(2\beta))$ vérifie la récurrence de I.3 par IV.1. Ses deux premiers termes sont $1$ et $X-\alpha$. On a donc

$$
P_n^{(\alpha,\beta)}(X)=\beta^nQ_n\left(\frac{X-\alpha}{2\beta}\right)
$$

Pour $1\le j\le n$, posons $\theta_j=j\pi/(n+1)$. Comme $\theta_j\in(0,\pi)$, le quotient qui définit $Q_n(\cos\theta_j)$ est bien défini et vaut zéro. Les $\cos\theta_j$ sont distincts, donc ces $n$ zéros épuisent ceux de $Q_n$, de degré $n$. Les valeurs propres de $A_n$ sont ainsi les $\lambda_j$, pour $1\le j\le n$, données par

$$
\boxed{\lambda_j=\alpha+2\beta\cos\left(\frac{j\pi}{n+1}\right)}
$$

### Q4

#### Solution

Soit $\lambda$ une valeur propre de $A_n$. Pour les coordonnées d'indice $i$ entre $0$ et $n-1$, posons

$$
v_i=\beta^{-i}P_i(\lambda)
$$

Prolongeons cette liste par $v_{-1}=v_n=0$. Le terme $v_n$ coïncide avec $\beta^{-n}P_n(\lambda)$ puisque $P_n(\lambda)=0$. En évaluant les relations de I.4 en $\lambda$ puis en divisant par $\beta^i$, on obtient pour $0\le i\le n-1$

$$
\lambda v_i=\beta v_{i-1}+\alpha v_i+\beta v_{i+1}
$$

À $i=0$, on utilise la relation pour $XP_0$ et le terme fictif $v_{-1}=0$. Le membre de droite représente l'action de $A_n$ avec les bonnes conditions aux extrémités. Comme $v_0=1$, le vecteur est non nul. **Il convient donc de prendre pour chaque indice $i$**

$$
\boxed{\nu_i=\beta^{-i}}
$$

## Bilan

La récurrence du déterminant donne l'orthogonalité des $P_n$, puis la simplicité de leurs zéros. Pour le rectangle discret, la majoration stricte de $\|J_n\|$ permet de résoudre la récurrence vectorielle avec deux conditions de bord. Les symétries et la linéarité étendent cette résolution à toute donnée sur la frontière. La récurrence trigonométrique fournit enfin une description explicite du spectre.
