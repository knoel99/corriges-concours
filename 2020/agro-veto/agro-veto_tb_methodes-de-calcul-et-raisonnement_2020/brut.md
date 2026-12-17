# Agro-Véto TB — Méthodes de calcul et raisonnement 2020 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

Les trois exercices de l’épreuve A TB–0520 sont traités intégralement, avec les notations de chaque partie.

## Algèbre. Matrices de rotation

### 1.a. Trois cas particuliers

$M_0=I_2$, $M_{\pi/2}=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ et $M_\pi=-I_2$.

### 1.b. Retrouver un angle

$\cos a=\sin a=\sqrt2/2$ donne $a=\pi/4$ dans $[0,2\pi[$.

### 2.a. Déterminant et noyau

$\det M_a=\cos^2a+\sin^2a=1$. La matrice est inversible, donc $f_a$ est bijective et son noyau est $\{(0,0)\}$.

### 2.b. Images de la base

$f_a(1,0)=(\cos a,\sin a)$ et $f_a(0,1)=(-\sin a,\cos a)$. Leurs normes valent toutes deux 1.

### 2.c. Conservation de la norme

Notons $c=\cos a$ et $s=\sin a$. Alors $\|f_a(x,y)\|^2=(cx-sy)^2+(sx+cy)^2=(c^2+s^2)(x^2+y^2)=x^2+y^2$. Prendre les racines positives donne l’égalité voulue.

### 2.d. Valeurs propres réelles possibles

$f_a(u)=\lambda u$ donne $\|f_a(u)\|=|\lambda|\|u\|$. Comme $f_a$ conserve la norme, on peut diviser par $\|u\|>0$. Ainsi $|\lambda|=1$, soit $\lambda=1$ ou $-1$ dans $\mathbb R$.

### 3.a. Produit complexe

$(z-e^{ia})(z-e^{-ia})=z^2-(e^{ia}+e^{-ia})z+1=z^2-2\cos(a)z+1$. Donc $\alpha=\cos a$, $\beta=1$.

### 3.b. Déterminant caractéristique

$\det(M_a-\lambda I_2)=(c-\lambda)^2+s^2=\lambda^2-2c\lambda+1=(\lambda-e^{ia})(\lambda-e^{-ia})$.

### 3.c. Non-inversibilité

$M_a-\lambda I_2$ est non inversible exactement pour $\lambda=e^{ia}$ ou $e^{-ia}$.

### 3.d. Spectre complexe

Une valeur propre sur $\mathbb C$ correspond à un noyau non nul de $M_a-\lambda I_2$. Le spectre est donc $\{e^{ia},e^{-ia}\}$, avec coïncidence des deux valeurs si $a$ est multiple de $\pi$.

### 4. Changement de base

La matrice triangulaire affichée a pour valeurs propres 5 et −4, de modules 5 et 4. Les valeurs propres de $M_a$ sont toutes de module 1. Aucun changement de base ne peut produire cette matrice.

### 5. Loi de composition

Les coefficients diagonaux de $M_aM_b$ sont $\cos a\cos b-\sin a\sin b=\cos(a+b)$. En bas à gauche on obtient $\sin a\cos b+\cos a\sin b=\sin(a+b)$, et son opposé en haut à droite. Ainsi $M_aM_b=M_{a+b}$.

### 6. Puissance égale à l’identité

Par récurrence, $M_a^n=M_{na}$. Pour $n\ge2$, $a=2\pi/n$ appartient à $]0,2\pi[$ et $M_a^n=M_{2\pi}=I_2$.

## Analyse. Arctangente

### 1. Valeurs remarquables

$\arctan(0)=0$ et $\arctan(1)=\pi/4$.

### 2. Limite à droite

$\lim_{x\to+\infty}\arctan(x)=\pi/2$.

### 3. Dérivée d’une composée

Pour $x
e0$, $f'(x)=(-1/x^2)/(1+1/x^2)=-1/(1+x^2)$.

### 4. Somme des dérivées

$\arctan'(x)+f'(x)=1/(1+x^2)-1/(1+x^2)=0$ pour $x
e0$.

### 5. Identité sur les positifs

Sur $]0,+\infty[$, la fonction $x\mapsto\arctan(x)+\arctan(1/x)$ est dérivable de dérivée nulle, donc constante. Sa valeur en 1 est $2\arctan(1)=\pi/2$.

### 6. Identité sur les négatifs

Par imparité de l’arctangente, la somme en $x<0$ est l’opposée de la somme en $y$. Elle vaut donc $-\pi/2$.

### 7. Hypothèse d’intervalle

Sur $\mathbb R^*$, la somme précédente a une dérivée nulle en tout point et prend pourtant deux valeurs distinctes. Le théorème ne s’étend donc pas tel quel à un domaine non connexe.

### 8. Taux d’accroissement

$\lim_{x\to0}[\arctan(x)-\arctan(0)]/(x-0)=\arctan'(0)=1$.

### 9. Changement de variable

Quand $x\to+\infty$, $t\to0^+$. Par la question 8, $x\arctan(1/x)=\arctan(t)/t\to1$.

### 10. Équivalent de la suite

Pour $n>0$, $u_n=\pi/2-\arctan(n)=\arctan(1/n)$. Puisque $nu_n\to1$, $u_n\sim1/n$.

## Probabilités. Cinq jetons indépendants

### 1.1. Nombre de jetons dans a

Le nombre $X$ de jetons placés en a suit la loi binomiale $\mathcal B(5,1/2)$.

### 1.2. Urnes vides

L’urne a est vide si $X=0$, et l’urne b est vide si $X=5$, puisque b contient $5-X$ jetons.

### 1.3. Une des deux urnes vides

$\mathbb P(X=0)+\mathbb P(X=5)=2(1/2)^5=1/16$.

### 2.1. Événement élémentaire

$\overline E_i$ signifie que le jeton $i$ va dans a, de probabilité $1/3$. Ainsi $\mathbb P(E_i)=2/3$.

### 2.2. Absence de tous les jetons

$V_a=\bigcap_{i=1}^{5}E_i$.

### 2.3. Probabilité qu’une urne fixée soit vide

$\mathbb P(V_a)=\prod_i\mathbb P(E_i)=(2/3)^5=32/243$. La même valeur vaut pour b et c par symétrie.

### 3.1. Trois urnes vides

$N=3$ signifierait que les trois urnes sont vides, alors que chaque jeton se trouve dans l’une des urnes. L’événement est impossible et sa probabilité est nulle.

### 3.2. Une seule urne occupée donnée

$\overline V_a\cap V_b\cap V_c$ signifie que seule a est occupée. Tous les jetons doivent être placés en a, d’où une probabilité $(1/3)^5=1/243$.

### 3.3. Deux urnes vides

Les trois cas « seule a », « seule b » et « seule c » sont équiprobables et disjoints. Leur union est $\{N=2\}$, donc $\mathbb P(N=2)=3/243=1/81$.

### 4.1. Indicatrices

Chacune de $Z_a,Z_b,Z_c$ suit la loi de Bernoulli de paramètre $32/243$ et a pour espérance $32/243$.

### 4.2. Nombre d’urnes vides

Pour toute répartition des jetons, $N=Z_a+Z_b+Z_c$.

### 4.3. Espérance

$\mathbb E(N)=3(32/243)=32/81$.

### 5.1. Calcul alternatif de l’espérance

$N\in\{0,1,2\}$, donc $\mathbb E(N)=\mathbb P(N=1)+2\mathbb P(N=2)=32/81$.

### 5.2. Une seule urne vide

$\mathbb P(N=1)=32/81-2/81=30/81=10/27$.

### 5.3. Loi de N

$\begin{array}{c|cccc}n&0&1&2&3\\ \hline \mathbb P(N=n)&50/81&30/81&1/81&0\end{array}$.
