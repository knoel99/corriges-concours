# B/L · Mathématiques · 14 juin 2023 · Planche 1 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Exercice 1 · Retrouver une loi à partir de ses moments

La variable $X$ prend ses valeurs dans $\{1,2,3\}$ avec les probabilités respectives $p,q,r$.

### Question 1.1

Les événements $\{X=1\}$, $\{X=2\}$ et $\{X=3\}$ sont disjoints et couvrent tous les cas. Ainsi $p+q+r=1$, avec $p,q,r\ge0$.

### Question 1.2

La formule de l’espérance donne $\mathbb E(X)=p+2q+3r$ et $\mathbb E(X^2)=p+4q+9r$.

### Question 1.3a

L’identité $\operatorname{Var}(X)=\mathbb E(X^2)-\mathbb E(X)^2$ impose $\mathbb E(X^2)=5/9+25/9=10/3$. Le système est donc
$$
p+q+r=1,\qquad p+2q+3r=5/3,\qquad p+4q+9r=10/3.
$$

### Question 1.3b

Les différences entre lignes successives donnent $q+2r=2/3$ et $2q+6r=5/3$. En retranchant deux fois la première relation à la seconde, on trouve $2r=1/3$. Ainsi $r=1/6$, $q=1/3$ et $p=1/2$. Ces probabilités positives ont bien pour somme 1.

## Exercice 2 · Un problème aux limites et les branches de la tangente

On fixe $0<\varepsilon\le1$. On cherche $c>0$ et une fonction $M$ de classe $C^2$, non identiquement nulle, vérifiant $M''=-(\varepsilon^2/c^2)M$ sur $]-1,0[$, avec $M'(-1)=0$ et $M'(0)=-\varepsilon^2M(0)$.

### Question 2.1

Pour tous $A,B$, $M''(t)=-\omega^2M(t)$. Il suffit donc que $\omega^2=\varepsilon^2/c^2$. Cette égalité est nécessaire car le choix $A=1,B=0$ donne une fonction qui n’est pas identiquement nulle sur $]-1,0[$. Les deux possibilités sont $\omega=\pm\varepsilon/c$. On conserve $\omega=\varepsilon/c>0$.

### Question 2.2

On a $M(0)=A\ne0$ et $M'(0)=\omega B$. La condition en zéro impose $B=-\varepsilon^2 A/\omega=-c\varepsilon A$. La condition en $-1$ s’écrit alors
$$
0=\omega A\big(\sin\omega-c\varepsilon\cos\omega\big).
$$
Une solution ne peut avoir $\cos\omega=0$, car alors $\sin\omega=\pm1$. Il vient $\tan(\varepsilon/c)=c\varepsilon$. Réciproquement, pour toute racine positive $c$, choisissons $A\ne0$ et $B=-c\varepsilon A$. Les deux conditions sont vérifiées. L’équivalence caractérise donc l’existence d’une telle solution. Pour une fonction dont les coefficients sont déjà fixés, l’égalité sur $B$ reste nécessaire.

### Question 2.3

Sur $[0,3\pi/2]$, la tangente s’annule en $0$ et $\pi$. Elle a une asymptote en $\pi/2$ et une autre à l’extrémité $3\pi/2$. Pour $x>0$, les courbes $1/x$, $0{,}1/x$, $0{,}01/x$ décroissent et sont rangées dans cet ordre, de haut en bas. Le graphique montre leurs intersections avec la tangente.

![Tangente et hyperboles pour les trois valeurs de ε². Les points marquent les intersections. La fenêtre de droite agrandit le voisinage de π.](figures/tangente-et-hyperboles.svg)

### Question 2.4

Posons $D(x)=\tan x-\varepsilon^2/x$. Sa dérivée $1/\cos^2x+\varepsilon^2/x^2$ est strictement positive sur chaque intervalle de définition. Sur $]0,\pi/2[$, $D$ va de $-\infty$ à $+\infty$. Elle y possède une unique racine $x_\varepsilon$ par continuité et stricte croissance. Sur $]\pi/2,\pi]$, la tangente est négative ou nulle tandis que $\varepsilon^2/x>0$. Enfin, $D(\pi)=-\varepsilon^2/\pi<0$ et $D(x)\to+\infty$ lorsque $x\uparrow3\pi/2$. Il y a une seule autre racine $y_\varepsilon\in]\pi,3\pi/2[$. Les points où un membre est indéfini sont exclus.

### Question 2.5

Pour $0\le u<\pi/2$, $\tan u\ge u$ car $(\tan u-u)'=\tan^2u\ge0$. D’où $x_\varepsilon^2\le x_\varepsilon\tan x_\varepsilon=\varepsilon^2$. Par périodicité,
$$
0<y_\varepsilon-\pi\le\tan(y_\varepsilon-\pi)=\varepsilon^2/y_\varepsilon\le\varepsilon^2/\pi.
$$
Par encadrement, $x_\varepsilon\to0$ et $y_\varepsilon\to\pi$ lorsque $\varepsilon\downarrow0$.

### Question 2.6

Posons $u=\varepsilon/f(\varepsilon)>0$. L’équation équivaut à $u\tan u=\varepsilon^2$ et à $f(\varepsilon)^2=\tan u/u$. Le développement donné impose $a_0=\lim f(\varepsilon)\ge0$.

Si $a_0>0$, alors $u\to0$ et $f^2\to1$, donc $a_0=1$. Comme $u=O(\varepsilon)$ et $\tan u/u=1+O(u^2)$, $f=1+O(\varepsilon^2)$ et $a_1=0$. Cette branche est réalisée par $u=x_\varepsilon$, pour lequel $u\to0$.

Si $a_0=0$, alors $a_1=\lim f(\varepsilon)/\varepsilon\ge0$. Pour $a_1>0$, $u\to1/a_1$ et $\sin u=\varepsilon f(\varepsilon)\cos u\to0$. Ainsi $1/a_1=k\pi$ avec $k\ge1$ entier. Chacun de ces cas se réalise. Sur $]k\pi,k\pi+\pi/2[$, $u\tan u$ croît de zéro à l’infini, donc admet une unique racine de $u\tan u=\varepsilon^2$, notée $u_k$. On a $0<u_k-k\pi\le\varepsilon^2/(k\pi)$. Le choix $f=\varepsilon/u_k$ donne le couple $(0,1/(k\pi))$. Pour $k=1$, il s’agit déjà de $y_\varepsilon$ du graphique.

Enfin, le seul développement limité en zéro n’impose pas la continuité sur $]0,1]$. En prenant $k=\lceil1/\varepsilon\rceil$ dans cette construction, on obtient $0<f\le\varepsilon^2/\pi$, donc $(a_0,a_1)=(0,0)$. Les hypothèses imprimées ne déterminent pas un couple unique. Sur la seule branche principale, le couple est $(1,0)$.
