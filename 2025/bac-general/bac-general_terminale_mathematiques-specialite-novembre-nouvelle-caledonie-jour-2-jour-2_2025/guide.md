# Bac général Terminale — Mathématiques (spécialité) — Nouvelle-Calédonie, novembre 2025, jour 2 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0cfb2a47db8acd9c1232b73aba53038c4b1bfe8f#diff-846570d29261bd7f54145e8daad62163291e3ce6dea024209fc64abf390cfc01) |

## Présentation du sujet

L’épreuve dure quatre heures. La calculatrice en mode examen et la calculatrice sans mémoire de type collège sont autorisées. Les quatre exercices sont indépendants. Dans l’exercice 2, les parties B et C peuvent se traiter séparément à partir des aires de la partie A.

- **Exercice 1 (4 points).** Quatre affirmations à justifier avec les coordonnées du cube, le produit scalaire et le dénombrement de paires.
- **Exercice 2 (6 points).** Les intégrales donnent les aires des zones. Elles servent de probabilités pour construire un arbre et calculer l’espérance et la variance d’un gain.
- **Exercice 3 (5 points).** Les premiers calculs préparent l’encadrement de deux termes successifs par récurrence. La convergence permet ensuite de déterminer la limite par une équation de point fixe.
- **Exercice 4 (5 points).** L’étude des variations d’une fonction établit l’existence et l’unicité de son zéro. Son signe intervient ensuite dans la recherche du minimum d’une distance au carré.

Les aires, l’arbre et le calcul du premier terme de la suite sont des points d’entrée rapides. Garder du temps pour rédiger l’hérédité de l’exercice 3, justifier l’unicité du zéro sur tout le domaine à l’exercice 4 et vérifier les extrémités des intervalles. En cas de blocage, lire une indication, reprendre le calcul, puis ouvrir la solution.

## Exercice 1 (4 points)

On adopte le repère orthonormé $(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE})$. Les coordonnées d’un sommet se lisent en comptant les déplacements unitaires suivant les trois directions du repère.

**Rappel de cours.** Les composantes d’un vecteur s’obtiennent en soustrayant les coordonnées du point de départ à celles du point d’arrivée. Dans un repère orthonormé, la norme au carré est la somme des carrés des composantes. Le produit scalaire s’obtient en multipliant les composantes de même rang et en additionnant ces produits.

### Q1

> [!INDICATION]
> Placer $H$, $A$ et $C$ dans le repère du cube. Comparer les trois distances au carré, puis utiliser ce qu’elles révèlent sur le triangle.

#### Solution

Le point $C(1\,;1\,;0)$ est dans la face de base. Le point $H(0\,;1\,;1)$ est au-dessus de $D$. En utilisant aussi $A(0\,;0\,;0)$, on calcule

$$
\begin{aligned}
HA^2 &= 0^2+(-1)^2+(-1)^2 \\
AC^2 &= 1^2+1^2+0^2 \\
CH^2 &= (-1)^2+0^2+1^2
\end{aligned}
$$

Ces trois carrés valent $2$, donc le triangle est équilatéral. Ses angles mesurent chacun $60^\circ$. **L’affirmation 1 est fausse.**

### Q2

> [!INDICATION]
> Déduire les coordonnées de $I$ de la relation vectorielle qui le définit. Écrire ensuite une représentation paramétrique pour chaque droite.

> [!INDICATION]
> Pour chercher un point commun, égaler les cotes et les abscisses des deux points paramétrés. Vérifier ensuite l’égalité des ordonnées.

#### Solution

On a $B(1\,;0\,;0)$ et $F(1\,;0\,;1)$. Le vecteur $\overrightarrow{FB}$ fait donc descendre d’une unité selon l’axe vertical. Pour aller de $F$ à $I$, on effectue un tiers de ce déplacement. On obtient $I\left(1\,;0\,;\frac23\right)$.

À partir de $H(0\,;1\,;1)$, la direction $\overrightarrow{HF}$ a pour composantes $(1\,;-1\,;0)$. Un point de $(HF)$ a donc pour coordonnées $(t\,;1-t\,;1)$, où $t$ est un réel.

À partir de $D(0\,;1\,;0)$, la direction $\overrightarrow{DI}$ a pour composantes $\left(1\,;-1\,;\frac23\right)$. Un point de $(DI)$ a donc pour coordonnées $\left(s\,;1-s\,;\frac23s\right)$, où $s$ est un réel.

Les abscisses coïncident si $t=s$. La cote commune doit valoir $1$, d’où

$$
\frac23s=1
$$

On obtient $s=\frac32$, puis $t=\frac32$. Les deux ordonnées valent alors $-\frac12$. **L’affirmation 2 est vraie. Le point d’intersection a pour coordonnées $\left(\frac32\,;-\frac12\,;1\right)$.**

> [!PIEGE]
> Pour une droite paramétrée par un point et un vecteur directeur, le paramètre parcourt $\mathbb R$. Dans le paramétrage $\overrightarrow{HM}=t\overrightarrow{HF}$, restreindre le paramètre à $[0\,;1]$ donne le segment $[HF]$.

### Q3

> [!INDICATION]
> Simplifier les composantes de $\vec u$ avec les identités du sinus. Tester ensuite le produit scalaire avec une direction du plan.

#### Solution

La symétrie du sinus donne $\sin(\pi-\alpha)=\sin(\alpha)$, et son imparité donne $\sin(-\alpha)=-\sin(\alpha)$. Le vecteur proposé s’écrit donc

$$
\vec u=\sin(\alpha)\begin{pmatrix}1\\1\\-1\end{pmatrix}
$$

Les points $A$ et $C$ appartiennent au plan $(FAC)$. Le vecteur $\overrightarrow{AC}$, de composantes $(1\,;1\,;0)$, fournit ainsi une direction à tester.

$$
\vec u\cdot\overrightarrow{AC}=2\sin(\alpha)
$$

Pour $\alpha$ strictement compris entre $0$ et $\pi$, le sinus est strictement positif. On a donc trouvé une direction du plan qui forme avec $\vec u$ un produit scalaire non nul. **L’affirmation 3 est fausse.**

> [!METHODE]
> Pour établir qu’un vecteur non nul est normal à un plan, vérifier son orthogonalité à deux directions non colinéaires de ce plan. Pour réfuter la normalité, un seul produit scalaire non nul avec une direction du plan suffit.

### Q4

> [!INDICATION]
> Compter d’abord les choix successifs des deux extrémités. Combien de choix ordonnés représentent un même segment ?

#### Solution

Le choix du premier sommet offre huit possibilités. Pour chacun, le second sommet doit être distinct, ce qui laisse sept possibilités. En choisissant $A$ puis $B$, on obtient le segment $[AB]$. Échanger les deux extrémités donne le même segment, qui correspond donc à deux choix ordonnés.

$$
\begin{aligned}
N &= \frac{8\times 7}{2} \\
  &= \boxed{28}
\end{aligned}
$$

La valeur $\frac{8^2}{2}$ de l’énoncé vaut $32$. **L’affirmation 4 est fausse.**

## Exercice 2 (6 points) — Partie A

**Rappel de cours.** On considère deux fonctions continues $p$ et $q$ sur $[a\,;b]$. Lorsque la courbe de $p$ est au-dessus de celle de $q$, l’aire entre les deux courbes est l’intégrale de $p-q$ sur cet intervalle. Une tranche verticale permet de repérer la fonction du haut et celle du bas.

### Aires des trois zones

> [!INDICATION]
> Pour une abscisse entre zéro et un, ranger les ordonnées de l’axe, de la parabole, de la diagonale et du côté supérieur du carré.

> [!INDICATION]
> Pour chaque zone, suivre une verticale d’abscisse $x$ et relever l’ordonnée des frontières haute et basse. Intégrer la différence de ces ordonnées sur $[0\,;1]$.

#### Solution

Le carré occupe les abscisses et les ordonnées de $0$ à $1$. Pour $x\in[0\,;1]$, le produit $x(1-x)$ est positif ou nul. La diagonale $y=x$ est donc au-dessus de la parabole $y=x^2$.

La zone 1 se situe entre la diagonale et le haut du carré, d’ordonnée $1$. Son aire, en unités d’aire, est

$$
\begin{aligned}
A_1 &= \int_0^1(1-x)\,\mathrm{d}x \\
    &= \left[x-\frac{x^2}{2}\right]_0^1 \\
    &= \boxed{\frac12}
\end{aligned}
$$

La zone 2 se situe sous la parabole, au-dessus de l’axe des abscisses.

$$
\begin{aligned}
A_2 &= \int_0^1 x^2\,\mathrm{d}x \\
    &= \left[\frac{x^3}{3}\right]_0^1 \\
    &= \boxed{\frac13}
\end{aligned}
$$

La zone 3 a la diagonale pour frontière supérieure et la parabole pour frontière inférieure.

$$
\begin{aligned}
A_3 &= \int_0^1 (x-x^2)\,\mathrm{d}x \\
    &= \left[\frac{x^2}{2}-\frac{x^3}{3}\right]_0^1 \\
    &= \boxed{\frac16}
\end{aligned}
$$

> [!METHODE]
> Pour contrôler un découpage en aires, additionner les résultats et comparer au total connu. Ici, le carré a une aire de $1$.

## Exercice 2 — Partie B — Un premier jeu

Le premier tirage décide du matériel utilisé pour le second. On note $P_T(G)$ la probabilité de gagner sachant que la fléchette a atteint la zone 3.

**Rappel de cours.** Dans un arbre pondéré, on multiplie les probabilités le long d’un chemin. Pour un événement représenté par plusieurs chemins disjoints, on additionne les probabilités de ces chemins.

### Q1

> [!INDICATION]
> Construire le premier niveau avec $T$ et son complémentaire. Pour chacun des deux cas, traduire la condition de victoire donnée par la règle du jeu.

#### Solution

La cible donne $P(T)=\frac16$ et $P(\overline T)=\frac56$. Si $T$ est réalisé, la pièce équilibrée donne autant de chances de gagner que de perdre. Si $\overline T$ est réalisé, une seule face du dé sur les six fait gagner.

L’arbre est le suivant. « Non T » désigne $\overline T$ et « non G » désigne $\overline G$.

```text
Départ
├── T (1/6)
│   ├── G (1/2)
│   └── non G (1/2)
└── non T (5/6)
    ├── G (1/6)
    └── non G (5/6)
```

### Q2

> [!INDICATION]
> Repérer toutes les extrémités de l’arbre où le joueur gagne. Associer à chacune la probabilité du chemin correspondant.

#### Solution

Une victoire arrive soit après le passage en zone 3, soit après le passage dans une autre zone. Les événements $T\cap G$ et $\overline T\cap G$ sont disjoints et leur réunion est $G$. La formule des probabilités totales donne donc

$$
\begin{aligned}
P(G) &= P(T)P_T(G)+P(\overline T)P_{\overline T}(G) \\
     &= \frac16\times\frac12+\frac56\times\frac16 \\
     &= \frac{1}{12}+\frac{5}{36} \\
     &= \frac{3+5}{36} \\
     &= \boxed{\frac29}
\end{aligned}
$$

### Q3

> [!INDICATION]
> Identifier l’événement que l’on sait réalisé. Il fixe le dénominateur de la probabilité conditionnelle.

#### Solution

L’information donnée est la victoire. On cherche donc la part des victoires obtenues après un lancer en zone 3. La probabilité de suivre le chemin qui passe par $T$ et se termine par $G$ vaut

$$
\begin{aligned}
P(T\cap G) &= \frac16\times\frac12 \\
           &= \frac{1}{12}
\end{aligned}
$$

Comme $P(G)>0$, on applique la définition de la probabilité conditionnelle.

$$
\begin{aligned}
P_G(T) &= \frac{P(T\cap G)}{P(G)} \\
       &= \frac{1/12}{2/9} \\
       &= \boxed{\frac38}
\end{aligned}
$$

> [!PIEGE]
> L’ordre des événements compte dans une probabilité conditionnelle. La condition est l’événement annoncé après « sachant que ». Les branches du second niveau de l’arbre sont conditionnées par les événements du premier niveau.

## Exercice 2 — Partie C — Un second jeu

**Rappel de cours.** L’espérance d’une variable de loi finie est une moyenne pondérée par les probabilités. Pour calculer la variance, on peut appliquer la formule de König-Huygens.

$$
V(X)=E(X^2)-[E(X)]^2
$$

L’espérance est dans l’unité du gain. La variance est dans le carré de cette unité.

### Q1.a

> [!INDICATION]
> Construire le tableau de la loi du gain à partir des numéros et des aires des zones. Appliquer ensuite la formule de la moyenne pondérée.

#### Solution

Le gain en euros est le numéro de la zone atteinte. La ligne des probabilités reprend les aires de la partie A.

| Gain $k$ en euros | $1$ | $2$ | $3$ |
| --- | --- | --- | --- |
| $P(X_1=k)$ | $\frac12$ | $\frac13$ | $\frac16$ |

On multiplie chaque gain par sa probabilité.

$$
\begin{aligned}
E(X_1) &= 1\times\frac12+2\times\frac13+3\times\frac16 \\
       &= \frac{3+4+3}{6} \\
       &= \boxed{\frac53}
\end{aligned}
$$

Le gain moyen par partie est de $\frac53$ euro.

### Q1.b

> [!INDICATION]
> Conserver les probabilités de la loi et élever les gains au carré pour calculer $E(X_1^2)$. Réutiliser ensuite l’espérance déjà calculée.

#### Solution

La variable $X_1^2$ prend les valeurs 1, 4 et 9 avec les probabilités des gains correspondants.

$$
\begin{aligned}
E(X_1^2) &= 1\times\frac12+4\times\frac13+9\times\frac16 \\
         &= \frac{3+8+9}{6} \\
         &= \frac{10}{3}
\end{aligned}
$$

On soustrait ensuite le carré de l’espérance du gain.

$$
\begin{aligned}
V(X_1) &= \frac{10}{3}-\left(\frac53\right)^2 \\
       &= \frac{30-25}{9} \\
       &= \boxed{\frac59}
\end{aligned}
$$

### Q2.a

> [!INDICATION]
> Examiner le plus grand total possible. Que devient ce total si l’un des joueurs reçoit moins que le gain maximal ?

#### Solution

Si un joueur gagne au plus deux euros, les deux autres gagnent au plus six euros à eux deux et le total est au plus huit euros. Pour obtenir $Y=9$, il faut donc que les trois joueurs gagnent trois euros. Réciproquement, trois gains de trois euros donnent bien le total demandé.

Le gain de trois euros a pour probabilité $\frac16$ à chaque partie. L’indépendance autorise à multiplier ces probabilités.

$$
\begin{aligned}
P(Y=9) &= P(X_1=3)P(X_2=3)P(X_3=3) \\
       &= \left(\frac16\right)^3 \\
       &= \boxed{\frac{1}{216}}
\end{aligned}
$$

### Q2.b

> [!INDICATION]
> Appliquer la linéarité de l’espérance, puis exploiter le fait que les joueurs jouent selon les mêmes règles.

#### Solution

Comme les conditions du jeu sont les mêmes, les trois variables de gain ont la même loi et la même espérance. L’espérance du gain total se calcule par addition.

$$
\begin{aligned}
E(Y) &= E(X_1)+E(X_2)+E(X_3) \\
     &= 3\times\frac53 \\
     &= \boxed{5}
\end{aligned}
$$

> [!METHODE]
> La linéarité de l’espérance s’applique à toute somme finie de variables aléatoires d’espérance finie. Pour additionner des variances dans une situation comme celle de Q2.c, utiliser l’indépendance.

### Q2.c

> [!INDICATION]
> Retrouver l’hypothèse qui permet d’additionner les variances, puis prendre la variance d’un gain individuel déjà calculée.

#### Solution

Les variables de gain sont indépendantes puisque les parties sont indépendantes et que chaque gain dépend seulement de la partie du joueur correspondant. Elles ont toutes la même variance, calculée en Q1.b. Ainsi,

$$
\begin{aligned}
V(Y) &= V(X_1)+V(X_2)+V(X_3) \\
     &= 3\times\frac59 \\
     &= \boxed{\frac53}
\end{aligned}
$$

## Exercice 3 (5 points)

On étudie la suite $u_{n+1}=f(u_n)$ avec $f(x)=\ln(\mathrm{e}^{x/2}+2)$ et $u_0=\ln(9)$. La croissance de $f$ permet de transmettre les inégalités d’un rang au suivant. L’encadrement obtenu permet d’appliquer le théorème de convergence des suites monotones.

### Q1

> [!INDICATION]
> Poser $v(x)=\mathrm{e}^{x/2}+2$. Dériver le logarithme de cette fonction puis examiner le signe de la dérivée.

#### Solution

Pour tout réel $x$, la quantité $v(x)=\mathrm{e}^{x/2}+2$ est strictement positive. La dérivée de $\ln(v(x))$ est $\frac{v'(x)}{v(x)}$. La dérivée de l’exponentielle composée vaut

$$
v'(x)=\frac12\mathrm{e}^{x/2}
$$

Par conséquent,

$$
f'(x)=\frac{\mathrm{e}^{x/2}}{2(\mathrm{e}^{x/2}+2)}
$$

Cette fraction est strictement positive sur $\mathbb R$. **La fonction $f$ est strictement croissante sur $\mathbb R$.**

### Q2

> [!INDICATION]
> Remplacer $x$ par $2\ln(2)$ et simplifier le quotient $x/2$ dans l’exposant. Utiliser ensuite les propriétés du logarithme.

#### Solution

Le facteur $2$ dans l’argument de $f$ se simplifie avec le diviseur $2$ de l’exposant. L’exponentielle et le logarithme se compensent ensuite.

$$
\begin{aligned}
f(2\ln(2)) &= \ln\bigl(\mathrm{e}^{\ln(2)}+2\bigr) \\
           &= \ln(2+2) \\
           &= \ln(2^2) \\
           &= \boxed{2\ln(2)}
\end{aligned}
$$

Ainsi, $2\ln(2)$ est un point fixe de $f$.

### Q3

> [!INDICATION]
> Écrire $u_1$ comme image de $u_0$. Pour simplifier l’exposant, exprimer $9$ comme un carré.

#### Solution

Comme neuf est le carré de trois, la propriété $\ln(a^2)=2\ln(a)$ pour $a>0$ donne

$$
\frac{\ln(9)}{2}=\ln(3)
$$

On peut évaluer l’image de $u_0$.

$$
\begin{aligned}
u_1 &= f(u_0) \\
    &= \ln\bigl(\mathrm{e}^{\ln(3)}+2\bigr) \\
    &= \ln(3+2) \\
    &= \boxed{\ln(5)}
\end{aligned}
$$

### Q4

> [!INDICATION]
> Pour l’initialisation, écrire les trois quantités à comparer comme des logarithmes.

> [!INDICATION]
> Pour l’hérédité, appliquer $f$ aux deux inégalités du rang $n$. Reconnaître le point fixe et les termes de la suite au rang suivant.

#### Solution

Pour tout entier naturel $n$, on désigne par $P_n$ l’encadrement formé des deux inégalités

$$
\begin{aligned}
2\ln(2) &\le u_{n+1} \\
u_{n+1} &\le u_n
\end{aligned}
$$

**Initialisation.** Les trois quantités de $P_0$ sont les logarithmes de 4, 5 et 9, dans cet ordre. La fonction logarithme est croissante, donc

$$
\begin{aligned}
\ln(4) &\le \ln(5) \\
\ln(5) &\le \ln(9)
\end{aligned}
$$

**Hérédité.** Supposons $P_n$ vraie pour un entier naturel $n$. En appliquant la fonction croissante $f$, on conserve le sens des inégalités.

$$
\begin{aligned}
f(2\ln(2)) &\le f(u_{n+1}) \\
f(u_{n+1}) &\le f(u_n)
\end{aligned}
$$

L’image du point fixe reste $2\ln(2)$. L’image d’un terme de la suite par $f$ est le terme suivant. On obtient

$$
\begin{aligned}
2\ln(2) &\le u_{n+2} \\
u_{n+2} &\le u_{n+1}
\end{aligned}
$$

C’est $P_{n+1}$. **Par récurrence, l’encadrement demandé est vrai pour tout entier naturel $n$.**

### Q5

> [!INDICATION]
> Dans l’encadrement de Q4, repérer l’inégalité qui donne le sens de variation et celle qui donne une borne fixe.

#### Solution

L’inégalité $u_{n+1}\le u_n$ à tout rang assure la décroissance de la suite. L’autre inégalité donne le minorant $2\ln(2)$ pour tous les termes de rang au moins $1$. Le terme $u_0$, supérieur ou égal à $u_1$, est également au-dessus de ce minorant.

Le théorème de convergence monotone affirme que toute suite décroissante et minorée converge vers une limite réelle. **La suite $(u_n)$ converge.**

### Q6.a

> [!INDICATION]
> Chercher une factorisation du trinôme en deux polynômes du premier degré, à l’aide des coefficients de $X$ et du terme constant.

#### Solution

On cherche une factorisation de la forme $(X+a)(X+b)$. Il faut que $a+b=-1$ et $ab=-2$. Le choix $a=-2$ et $b=1$ convient.

$$
X^2-X-2=(X-2)(X+1)
$$

Le produit s’annule si et seulement si l’un de ses facteurs s’annule. **L’ensemble des solutions est $\{-1\,;2\}$.**

### Q6.b

> [!INDICATION]
> Chercher quelle expression de l’équation a pour carré $\mathrm{e}^{x}$. Préciser le signe de cette expression avant de retenir une racine du trinôme.

#### Solution

On pose $X=\mathrm{e}^{x/2}$. Par la loi des puissances, $X^2=\mathrm{e}^x$. L’équation devient alors celle de Q6.a.

$$
X^2-X-2=0
$$

Comme l’exponentielle prend des valeurs strictement positives, parmi les deux racines, seul $X=2$ convient. Le logarithme permet de revenir à l’inconnue $x$.

$$
\frac{x}{2}=\ln(2)
$$

Réciproquement, pour $x=2\ln(2)$, on a bien $\mathrm{e}^{x/2}=2$, qui est une racine du trinôme. **L’ensemble des solutions est $\{2\ln(2)\}$.**

### Q6.c

> [!INDICATION]
> Appliquer la fonction réciproque du logarithme aux deux membres. Réorganiser ensuite les termes pour retrouver une équation déjà résolue.

#### Solution

Résoudre $f(x)=x$ revient à résoudre

$$
\ln(\mathrm{e}^{x/2}+2)=x
$$

Le logarithme est défini pour tout $x$ car son argument est strictement positif. En appliquant l’exponentielle, qui est injective, on obtient l’équation équivalente

$$
\mathrm{e}^{x/2}+2=\mathrm{e}^{x}
$$

Après transposition, c’est l’équation de Q6.b. **Le seul point fixe de $f$ est $2\ln(2)$.**

### Q6.d

> [!INDICATION]
> Donner un nom à la limite établie en Q5. Utiliser la continuité de $f$ pour passer à la limite dans la relation entre deux termes successifs.

#### Solution

Soit $\ell$ la limite de $(u_n)$. Décaler les indices d’un rang laisse la limite inchangée, donc $(u_{n+1})$ tend aussi vers $\ell$.

La fonction $f$ est dérivable sur $\mathbb R$, donc continue. Ainsi, $f(u_n)$ tend vers $f(\ell)$. La relation de récurrence donne

$$
\ell=f(\ell)
$$

Comme Q6.c a établi l’unicité du point fixe, on conclut

$$
\boxed{\lim_{n\to+\infty}u_n=2\ln(2)}
$$

> [!METHODE]
> Pour une suite itérée, établir d’abord la convergence, puis utiliser la continuité pour caractériser la limite par une équation. Si plusieurs points fixes sont possibles, les bornes obtenues sur la suite peuvent aider à choisir.

## Exercice 4 (5 points)

Ici, la fonction étudiée est $f(x)=1+\frac{\ln(x)}{x^2}$ sur $]0\,;+\infty[$. L’étude de $f$ sert à connaître le signe d’une dérivée dans le problème de distance.

### Q1

> [!INDICATION]
> En $0^+$, étudier le logarithme et le facteur $1/x^2$. En $+\infty$, utiliser une croissance comparée.

#### Solution

Pour $0<x<1$, le logarithme est négatif et le facteur $\frac{1}{x^2}$ est supérieur à $1$. En multipliant le logarithme négatif par ce facteur, on obtient

$$
f(x)\le 1+\ln(x)
$$

Le membre de droite tend vers $-\infty$ en $0^+$. Il en va donc de même pour $f$.

$$
\boxed{\lim_{x\to0^+}f(x)=-\infty}
$$

En $+\infty$, on utilise

$$
\frac{\ln(x)}{x^2}=\frac{\ln(x)}{x}\times\frac1x
$$

Par croissance comparée, le premier facteur tend vers $0$. Le second tend également vers $0$. On en déduit

$$
\boxed{\lim_{x\to+\infty}f(x)=1}
$$

**La courbe $\mathcal C_f$ admet l’asymptote verticale $x=0$ et l’asymptote horizontale $y=1$.**

> [!METHODE]
> Une limite infinie lorsque $x$ tend vers une abscisse finie $a$ donne l’asymptote verticale $x=a$. Une limite finie $b$ à l’infini donne l’asymptote horizontale $y=b$.

### Q2

> [!INDICATION]
> Appliquer la formule de dérivation d’un quotient. Chercher ensuite un facteur commun au numérateur.

#### Solution

Pour un quotient $\frac uv$ avec $v\ne0$, la dérivée est $\frac{u'v-uv'}{v^2}$. Ici, le numérateur est $\ln(x)$ et le dénominateur est $x^2$. La constante ajoutée a une dérivée nulle. Pour $x>0$,

$$
\begin{aligned}
f'(x) &= \frac{\frac1x\,x^2-\ln(x)\,2x}{(x^2)^2} \\
      &= \frac{x(1-2\ln(x))}{x^4} \\
      &= \boxed{\frac{1-2\ln(x)}{x^3}}
\end{aligned}
$$

### Q3

> [!INDICATION]
> Repérer quel facteur fixe le signe de la dérivée. Résoudre l’équation qui annule ce facteur, puis reporter les signes et les limites dans le tableau.

#### Solution

Le dénominateur $x^3$ est positif sur tout le domaine. Le numérateur s’annule lorsque

$$
\ln(x)=\frac12
$$

Comme le logarithme est strictement croissant, cette valeur est atteinte uniquement pour $x=\sqrt{\mathrm{e}}$. Avant ce point, $\ln(x)$ est inférieur à $\frac12$ et le numérateur est positif. Après ce point, il est négatif. Au point de changement de signe,

$$
\begin{aligned}
f\bigl(\sqrt{\mathrm{e}}\bigr) &= 1+\frac{\ln(\sqrt{\mathrm{e}})}{(\sqrt{\mathrm{e}})^2} \\
                              &= 1+\frac{1}{2\mathrm{e}}
\end{aligned}
$$

Avec les limites de Q1, on obtient le tableau suivant.

| $x$ | $0$ | | $\sqrt{\mathrm{e}}$ | | $+\infty$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $1+\frac{1}{2\mathrm{e}}$ | $\searrow$ | $1$ |

### Q4.a

> [!INDICATION]
> Évaluer $f(1)$ et utiliser la limite en $0^+$ pour repérer un intervalle où la fonction change de signe.

> [!INDICATION]
> Justifier l’unicité avec les variations sur $]0\,;1]$. Pour $x$ supérieur ou égal à $1$, examiner le signe du logarithme.

#### Solution

La fonction $f$ est continue sur $]0\,;+\infty[$ puisqu’elle y est dérivable.

La limite à droite de zéro assure l’existence de $a\in]0\,;1[$ tel que $f(a)<0$. À l’autre extrémité de l’intervalle $[a\,;1]$, on a

$$
f(1)=1
$$

Le théorème des valeurs intermédiaires sur $[a\,;1]$ donne un zéro $\alpha$ dans $]a\,;1[$. Comme $1<\sqrt{\mathrm{e}}$, la fonction est strictement croissante sur $]0\,;1]$. Elle y prend donc la valeur $0$ une seule fois.

Pour $x\ge1$, on a $\ln(x)\ge0$. Le dénominateur étant positif, $f(x)\ge1$. **Il existe donc un unique zéro $\alpha$ sur $]0\,;+\infty[$.**

### Q4.b

> [!INDICATION]
> Utiliser la table de valeurs de la calculatrice pour trouver deux centièmes consécutifs auxquels $f$ prend des valeurs de signes opposés.

#### Solution

La calculatrice donne

$$
f(0{,}65)\approx -0{,}0196
$$

$$
f(0{,}66)\approx 0{,}0461
$$

Le changement de signe et la continuité donnent un zéro entre les deux abscisses. Ce zéro est $\alpha$ par unicité. L’écart des bornes est exactement $0{,}01$.

$$
\boxed{\alpha\in]0{,}65\,;0{,}66[}
$$

### Q4.c

> [!INDICATION]
> Comparer $f(x)$ à $f(\alpha)$ sur $]0\,;1]$. Réutiliser ensuite l’argument de Q4.a pour $x\ge1$.

#### Solution

Sur $]0\,;1]$, la fonction $f$ est strictement croissante. Les abscisses inférieures à $\alpha$ donnent donc des valeurs strictement négatives, et celles de $]\alpha\,;1]$ donnent des valeurs strictement positives. Pour $x>1$, on a encore $f(x)\ge1$. On résume le signe sur tout le domaine.

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $f(x)$ | | $-$ | $0$ | $+$ | |

### Q5.a

> [!INDICATION]
> Exprimer l’ordonnée de $M$ à partir de son abscisse, puis appliquer la formule de la distance dans un repère orthonormé.

#### Solution

Le point $M$ appartient à la courbe de $g$ et son ordonnée vaut $g(x)=\ln(x)$. Le vecteur $\overrightarrow{OM}$ a donc pour composantes $x$ et $\ln(x)$. Par la formule de la norme dans un repère orthonormé,

$$
\boxed{OM^2=x^2+\bigl(\ln(x)\bigr)^2}
$$

### Q5.b

> [!INDICATION]
> Dériver la fonction qui donne $OM^2$. Mettre en facteur $2x$ pour faire apparaître une fonction déjà étudiée.

> [!INDICATION]
> Se servir du signe de cette dérivée de part et d’autre de $\alpha$ pour déterminer les variations du carré de la distance.

#### Solution

Pour $x>0$, posons $h(x)=x^2+(\ln(x))^2$. La règle de dérivation d’un carré donne

$$
\begin{aligned}
h'(x) &= 2x+2\ln(x)\times\frac1x \\
      &= 2x\left(1+\frac{\ln(x)}{x^2}\right) \\
      &= 2xf(x)
\end{aligned}
$$

Comme $2x$ est strictement positif sur le domaine, le signe de $h'$ est exactement celui de $f$. D’après Q4.c, $h'$ est strictement négative avant $\alpha$ et strictement positive après ce point. Elle s’annule en $\alpha$.

La fonction $h$ décroît jusqu’à $\alpha$, puis croît à partir de $\alpha$.

**Le carré de la distance $OM$ atteint donc son minimum global en $x=\alpha$.**

> [!METHODE]
> Un changement de signe de la dérivée de $-$ vers $+$ donne un minimum. Ici, le signe est connu sur chacun des deux intervalles couvrant le domaine, ce qui justifie que le minimum est global.

### Q5.c

> [!INDICATION]
> Passer du minimum du carré à celui de la distance. Utiliser ensuite $f(\alpha)=0$ pour exprimer $\ln(\alpha)$ en fonction de $\alpha$.

#### Solution

La racine carrée est strictement croissante sur $[0\,;+\infty[$. Elle conserve donc l’ordre des valeurs du carré de la distance. Le minimum de $OM$ est atteint pour $x=\alpha$ et vaut $\sqrt{h(\alpha)}$.

Comme $f(\alpha)=0$ et $\alpha>0$, on a

$$
\ln(\alpha)=-\alpha^2
$$

On remplace le logarithme dans la formule de distance et on extrait le facteur $\alpha$ qui est positif.

$$
\begin{aligned}
d &= \sqrt{\alpha^2+\bigl(\ln(\alpha)\bigr)^2} \\
  &= \sqrt{\alpha^2+\alpha^4} \\
  &= \boxed{\alpha\sqrt{1+\alpha^2}}
\end{aligned}
$$

## Bilan

- **Géométrie dans l’espace.** Se servir du repère pour établir les longueurs et les directions. Pour l’intersection de deux droites, vérifier les trois coordonnées du point candidat. Le test du vecteur normal et le comptage de paires sont deux questions classiques à savoir justifier en quelques lignes.
- **Intégrales et probabilités.** Revoir le calcul d’une aire entre deux courbes et la lecture d’un arbre dans les deux sens. Dans un calcul de gain total, repérer les questions qui demandent l’indépendance et celles qui découlent de la linéarité.
- **Suites récurrentes.** Isoler le rôle du point fixe dans l’hérédité, puis distinguer les étapes de la preuve de convergence et du calcul de la limite.
- **Étude de fonction et optimisation.** Sur un intervalle, combiner continuité et stricte monotonie pour justifier un zéro unique. Prolonger l’étude du signe à tout le domaine avant de l’utiliser pour établir un minimum global.
