# B/L · Mathématiques · 17 juin 2023 · Planche 2 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Exercice 1 · Indépendance et projection orthogonale

Le dé porte les probabilités $a_i>0$ avec $\sum_{i=1}^4a_i=1$. Les événements sont $A=\{1,3\}$ et $B=\{1,2\}$. Le vecteur $z$ a pour coordonnées $\sqrt{a_i}$. Les vecteurs $x$ et $y$ conservent les coordonnées de $z$ correspondant respectivement à $A$ et à $B$, les autres étant nulles.

### Question 1.1

On a $A\cap B=\{1\}$ et $\mathbb P(B)=a_1+a_2>0$. Ainsi $\mathbb P(A\mid B)=a_1/(a_1+a_2)$.

### Question 1.2

$\|z\|^2=\sum_{i=1}^4(\sqrt{a_i})^2=\sum_i a_i=1$. La norme vaut $1$.

### Question 1.3

Comme $\|z\|=1$, la projection orthogonale sur sa droite est $\pi(t)=\langle t,z\rangle z$. Les coordonnées non nulles donnent $\pi(x)=(a_1+a_3)z$ et $\pi(y)=(a_1+a_2)z$.

### Question 1.4

Posons $p=\mathbb P(A)=a_1+a_3$, $q=\mathbb P(B)=a_1+a_2$. Comme $\langle x,y\rangle=a_1$, $\langle x,z\rangle=p$ et $\langle y,z\rangle=q$, on obtient
$$
\langle x-pz,y-qz\rangle=a_1-pq
=\mathbb P(A\cap B)-\mathbb P(A)\mathbb P(B).
$$
L’orthogonalité équivaut donc exactement à l’indépendance.

## Exercice 2 · Intégrales et pente bornée

Sur $[-1,1]$, toutes les fonctions considérées sont nulles aux deux extrémités. La classe $A$ regroupe les fonctions continues vérifiant $|f|\le1$. La classe $B$ regroupe les fonctions de classe $C^1$ vérifiant $|f'|\le1$.

### Question 2.1a

Pour $f\in A$, $|f|\le1$ donne $\int_{-1}^1|f(x)|\,dx\le\int_{-1}^11\,dx=2$.

### Question 2.1b

Pour $n\ge1$, le polynôme $f_n(x)=1-x^{2n}$ est continu, nul en $\pm1$ et compris entre $0$ et $1$ sur $[-1,1]$. Il appartient à $A$. Sa parité donne
$$
I_n=2\int_0^1(1-x^{2n})\,dx=2-\frac{2}{2n+1}\longrightarrow 2.
$$

### Question 2.2a

Par l’inégalité des accroissements finis, $|f(x)-f(b)|\le|x-b|$ pour $b=-1$ ou $1$. Le plus proche de ces deux points est à distance au plus $1$. Comme $f(b)=0$, on a $|f(x)|\le1$.

### Question 2.2b

![Le losange délimite les graphes admissibles. La courbe intérieure représente la fonction (1 − x²)/2.](figures/enveloppe-losange.svg)

Pour tout $x$, les deux estimations donnent $|f(x)|\le\min(x+1,1-x)=1-|x|$. Il en résulte $-1+|x|\le f(x)\le 1-|x|$.

### Question 2.2c

On a $\int_{-1}^1 |f(x)|\,dx\le 2\int_0^1(1-x)\,dx=1$, tandis que $\int_{-1}^1 |f'(x)|\,dx\le2$. En additionnant, $\int_{-1}^1(|f|+|f'|)\,dx\le3$.
