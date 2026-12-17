# B/L · Mathématiques · 14 juin 2023 · Planche 1 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Préparation à l’oral

La préparation dure 90 minutes. Les deux exercices seront présentés dans l’ordre choisi. Pour les 10 à 15 minutes conseillées en ouverture, on peut exposer l’élimination dans le système des moments, puis dessiner les branches de la tangente et justifier les deux limites.

## Exercice 1 · Retrouver une loi à partir de ses moments

La variable $X$ prend ses valeurs dans $\{1,2,3\}$ avec les probabilités respectives $p,q,r$.

### Question 1.1

> [!INDICATION]
> Les trois valeurs possibles forment un système complet d’événements.

#### Solution

Sommer les probabilités des trois valeurs revient à prendre la probabilité de l’événement certain. Cela donne $p+q+r=1$. Comme ce sont des probabilités, chacune est comprise entre zéro et un.

### Question 1.2

> [!INDICATION]
> Pour chaque espérance, multiplier la valeur prise par sa probabilité.

#### Solution

À la valeur $2$ de $X$ correspond la valeur $4$ de $X^2$, avec la même probabilité $q$. De même, $3$ devient $9$ avec probabilité $r$. En additionnant les trois contributions, on trouve $\mathbb E(X)=1p+2q+3r$ et $\mathbb E(X^2)=1p+4q+9r$.

### Question 1.3a

> [!INDICATION]
> Retrouver le second moment à partir de la variance et de l’espérance.

#### Solution

La relation de normalisation fournit la première équation. L’espérance fournie dans l’énoncé donne la deuxième. Pour employer la variance dans un système linéaire, ajoutons $\mathbb E(X)^2$ aux deux membres de l’identité de la variance. On en tire $\mathbb E(X^2)=10/3$. On doit donc résoudre $p+q+r=1$, $p+2q+3r=5/3$ et $p+4q+9r=10/3$.

### Question 1.3b

> [!INDICATION]
> Éliminer p en soustrayant deux lignes consécutives.

#### Solution

La deuxième équation moins la première s’écrit $q+2r=2/3$. La troisième moins la deuxième s’écrit $2q+6r=5/3$. Deux fois la première de ces nouvelles relations donne $2q+4r=4/3$. La différence isole $r=1/6$, puis $q=1/3$. La masse restante vaut $p=1/2$. Pour contrôle, ces poids donnent bien $\mathbb E(X)=5/3$ et $\mathbb E(X^2)-25/9=5/9$.

## Exercice 2 · Un problème aux limites et les branches de la tangente

On fixe $0<\varepsilon\le1$. On cherche $c>0$ et une fonction $M$ de classe $C^2$, non identiquement nulle, vérifiant $M''=-(\varepsilon^2/c^2)M$ sur $]-1,0[$, avec $M'(-1)=0$ et $M'(0)=-\varepsilon^2M(0)$.

### Question 2.1

> [!INDICATION]
> Dériver deux fois le modèle trigonométrique. La condition demandée doit valoir pour tous les coefficients.

#### Solution

Le cosinus et le sinus de pulsation $\omega$ ont tous deux pour dérivée seconde leur produit par $-\omega^2$. L’équation officielle devient $(\omega^2-\varepsilon^2/c^2)M(t)=0$. Pour qu’elle soit vraie quels que soient $A,B$, considérons par exemple $M(t)=\cos(\omega t)$, non nul près de zéro. Le coefficient doit s’annuler. Réciproquement, une fois ce coefficient nul, toute combinaison convient. La pulsation positive est $\varepsilon/c$.

### Question 2.2

> [!INDICATION]
> Écrire la condition en zéro pour éliminer B, puis celle en −1. Vérifier le dénominateur avant de former une tangente.

#### Solution

La dérivée est $M'(t)=\omega[-A\sin(\omega t)+B\cos(\omega t)]$. En zéro, la valeur et la dérivée valent $A$ et $\omega B$. La condition $M'(0)=-\varepsilon^2M(0)$ fixe ainsi le rapport $B/A=-c\varepsilon$. En $-1$, l’imparité du sinus transforme le premier terme en $A\sin\omega$. La seconde condition exige donc $\sin\omega=c\varepsilon\cos\omega$. Cette égalité écarte les zéros du cosinus, ce qui autorise la division. On obtient bien $\tan(\varepsilon/c)=c\varepsilon$.

Pour remonter au problème initial, prenons un $c>0$ qui vérifie cette équation, choisissons $A=1$ et $B=-c\varepsilon$. Cette construction produit la solution non nulle cherchée. À coefficients prescrits, il faut garder la condition $B=-c\varepsilon A$. Enfin, $A=0$ imposerait $B=0$ par la condition en zéro.

### Question 2.3

> [!INDICATION]
> Séparer les branches de la tangente par ses asymptotes et placer les trois hyperboles positives.

#### Solution

Plaçons d’abord $0,\pi/2,\pi,3\pi/2$. Sur la première branche, la tangente croît de zéro à $+\infty$. À droite de $\pi/2$, elle repart de $-\infty$, passe par zéro en $\pi$ et monte de nouveau vers $+\infty$. Les trois courbes $\varepsilon^2/x$ montent vers $+\infty$ quand $x$ s’approche de zéro par la droite. Pour une même abscisse, la plus grande correspond à $\varepsilon^2=1$.

![Tangente et hyperboles pour les trois valeurs de ε². Les points marquent les intersections. La fenêtre de droite agrandit le voisinage de π.](figures/tangente-et-hyperboles.svg)

La fenêtre de droite permet de voir les croisements qui se resserrent vers $\pi$. Les deux segments de tangente de part et d’autre de $\pi/2$ appartiennent à deux branches distinctes.

### Question 2.4

> [!INDICATION]
> Sur chaque intervalle de continuité, étudier le signe et les variations de la différence des deux membres.

#### Solution

Le graphique suggère deux racines. Pour les compter, il faut d’abord séparer les intervalles de continuité. Sur $]0,\pi/2[$, la différence $D(x)=\tan x-\varepsilon^2/x$ tend vers $-\infty$ en zéro et vers $+\infty$ en $\pi/2$ par la gauche. Elle est continue, donc s’annule. Elle est strictement croissante, puisque $\tan x$ croît strictement et que $-\varepsilon^2/x$ croît aussi. Ce zéro est unique.

Sur $]\pi/2,\pi]$, les signes des deux membres excluent toute solution. Sur $[\pi,3\pi/2[$, le même raisonnement de continuité et de stricte croissance s’applique, en partant de $D(\pi)<0$. Cela donne $0<x_\varepsilon<\pi/2<\pi<y_\varepsilon<3\pi/2$ pour tout $\varepsilon>0$.

### Question 2.5

> [!INDICATION]
> Utiliser la minoration de la tangente par son argument sur la première branche. Pour la seconde racine, retrancher π.

#### Solution

La localisation des deux racines permet de les encadrer sans supposer leurs limites à l’avance. La dérivée de la tangente vaut au moins 1 sur $[0,\pi/2[$, d’où $\tan u\ge u$ sur cet intervalle. À la première racine, $\varepsilon^2=x_\varepsilon\tan x_\varepsilon\ge x_\varepsilon^2$, donc $0<x_\varepsilon\le\varepsilon$.

Écrivons $v=y_\varepsilon-\pi$. Alors $0<v<\pi/2$ et $v\le\tan v=\varepsilon^2/y_\varepsilon<\varepsilon^2/\pi$. Cet encadrement donne simultanément l’existence et la valeur des deux limites, respectivement $0$ et $\pi$.

### Question 2.6

> [!INDICATION]
> Poser u égal à ε divisé par f. La question ne précise pas sur quelle branche de la tangente se trouve u.

#### Solution

Le réflexe de développer $\tan(\varepsilon/f)$ en zéro suppose que son argument y tend. Vérifions-le avant de faire le calcul. Posons $u=\varepsilon/f>0$. Nous avons $\tan u=\varepsilon f$ et $\tan u/u=f^2$.

**Branche issue de zéro.** Si $f\to a_0>0$, alors $u\to0$. L’équivalent $\tan u\sim u$ donne $a_0^2=1$, donc $a_0=1$. Ensuite $u=O(\varepsilon)$ et $\tan u/u=1+O(u^2)$ donnent $f^2-1=O(\varepsilon^2)$. En divisant par $f+1$, on trouve $f-1=O(\varepsilon^2)$ et $a_1=0$. Réciproquement, le choix $f=\varepsilon/x_\varepsilon$ a bien ce comportement puisque $x_\varepsilon\to0$ et $f^2=\tan x_\varepsilon/x_\varepsilon$.

**Seconde branche du dessin.** Choisissons $f(\varepsilon)=\varepsilon/y_\varepsilon$. Cette fonction positive vérifie la même équation. Puisque $y_\varepsilon\to\pi$, on a $f=\varepsilon/\pi+o(\varepsilon)$, donc $(a_0,a_1)=(0,1/\pi)$. Ces deux exemples suffisent à établir l’absence d’unicité.

**Toutes les valeurs possibles.** La question renvoie à l’équation de 2.2, qui admet aussi des branches au-delà du dessin. Si $a_0=0$, $a_1=\lim f/\varepsilon$ est positif ou nul. Lorsque $a_1>0$, $u\to1/a_1$ et $\sin u=\varepsilon f\cos u\to0$, donc $1/a_1=k\pi$ pour un entier $k\ge1$. Sur $]k\pi,k\pi+\pi/2[$, $u\tan u$ croît continûment de zéro à l’infini. Sa solution $u_k\tan u_k=\varepsilon^2$ vérifie $0<u_k-k\pi\le\tan(u_k-k\pi)=\varepsilon^2/u_k\le\varepsilon^2/(k\pi)$. Par conséquent $f=\varepsilon/u_k$ réalise $(0,1/(k\pi))$. Si l’indice de branche peut varier avec $\varepsilon$, ce que permet le seul développement écrit, prenons $k=\lceil1/\varepsilon\rceil$. Alors $0<f\le\varepsilon^2/\pi$ réalise aussi $(0,0)$.

## Bilan

Le système des moments fixe toutes les probabilités. Dans le problème aux limites, les conditions sur la dérivée sélectionnent une équation pour la pulsation. Ses différentes racines conduisent à des comportements distincts pour le paramètre $c$.
