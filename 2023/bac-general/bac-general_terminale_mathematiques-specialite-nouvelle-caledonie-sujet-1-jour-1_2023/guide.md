# Bac général Terminale — Mathématiques (spécialité) — Nouvelle-Calédonie sujet 1, jour 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/de51323e499af7c520b561cc2803c27fa8b5c512#diff-a9da1ff1cb23ba021e8f6e290550400705bc29bfdabfb353ea6adccd8d4843a6) |

## Présentation du sujet

Sujet de Nouvelle-Calédonie, jour 1, session 2023 (code 23MATJ1NC1, cinq pages) : épreuve de quatre heures, calculatrice en mode examen autorisée, quatre exercices indépendants notés chacun sur 5 points. Le sujet parcourt quatre chapitres centraux du programme de spécialité de terminale. Il ne présente pas de difficulté théorique majeure, mais il demande des calculs propres et des justifications complètes.

- **Exercice 1 — Probabilités (location de bateaux).** La partie A construit un arbre pondéré à partir de pourcentages, retrouve une probabilité manquante par la formule des probabilités totales, puis inverse un conditionnement. La partie B étudie les avaries selon l'option PILOTE et demande un nombre moyen d'avaries. La partie C introduit une loi binomiale et une probabilité du type « au moins ».
- **Exercice 2 — Suites.** La suite est définie par $u_0=3$ et $u_{n+1}=5u_n-4n-3$. On calcule des termes, on conjecture, on minore par récurrence et on en déduit la limite par comparaison. Une suite auxiliaire géométrique donne ensuite la forme explicite et le sens de variation. Un programme Python de seuil termine l'exercice.
- **Exercice 3 — QCM sans justification.** Une primitive, puis quatre questions de géométrie dans l'espace : positions relatives de deux droites, d'une droite et d'un plan, de deux plans, et mesure d'un angle par le produit scalaire.
- **Exercice 4 — Fonction logarithme.** La fonction $f(x)=5x^2+2x-2x^2\ln(x)$ est étudiée sur $]0\,;+\infty[$. Au programme : limites par croissances comparées, dérivées première et seconde, convexité, variations de la dérivée, existence et encadrement d'un réel $\alpha$ qui annule la dérivée, puis expression et encadrement du maximum.

**Notions du programme mobilisées.** Probabilités conditionnelles, formule des probabilités totales, espérance et linéarité, loi binomiale ; raisonnement par récurrence, théorème de comparaison, suites géométriques, algorithme de seuil en Python ; primitives ; représentations paramétriques, équations cartésiennes, vecteurs normaux et produit scalaire dans l'espace ; logarithme népérien, croissances comparées, convexité, corollaire du théorème des valeurs intermédiaires.

**Difficulté et longueur.** Sujet classique, de difficulté moyenne. Les exercices 1, 2 et 3 sont très guidés. L'exercice 4 est le plus long : il enchaîne dix questions qui s'appuient chacune sur la précédente, et sa dernière question cache une subtilité d'amplitude (voir Q35).

**Gestion du temps.** Compter environ 50 minutes pour l'exercice 1, 50 minutes pour l'exercice 2, 30 minutes pour le QCM et 70 minutes pour l'exercice 4, en gardant 20 minutes de relecture. Le QCM ne pénalise pas les erreurs : ne laisser aucune question sans réponse.

**Questions à ne pas laisser passer.** Toute la partie A de l'exercice 1, les questions 1, 3.a, 3.b et 3.c de l'exercice 2, les questions 1, 4 et 5 du QCM, et les calculs de dérivées de l'exercice 4 (questions 2 et 3.a) rapportent des points avec peu de risque.

**Deux remarques sur l'énoncé.** À la question 3 du QCM, les deux dernières propositions portent par erreur la même lettre c. À la question 5.b de l'exercice 4, l'encadrement de $\alpha$ obtenu en 4.a ne suffit pas pour atteindre l'amplitude demandée : il faut l'affiner (voir Q35).

**Repères et mode d'emploi.** Les repères Q1 à Q35 suivent l'ordre des questions et sous-questions ; le numéro d'origine figure sous chaque repère. Chercher seul, lire la première indication en cas de blocage, réessayer, puis lire la suivante, et seulement ensuite la solution.

## Exercice 1 — Probabilités, partie A

La partie A traduit l'énoncé en arbre pondéré, puis exploite les trois formules de base des probabilités conditionnelles. Toute la difficulté est de bien lire ce que représente chaque pourcentage.

**Rappels de cours.**

- Si $P(A)\neq 0$, la probabilité conditionnelle est définie par $P_A(B)=\frac{P(A\cap B)}{P(A)}$.
- Formule des probabilités composées : $P(A\cap B)=P(A)\times P_A(B)$. Sur un arbre, la probabilité d'un chemin est le produit des probabilités portées par ses branches.
- La somme des probabilités des branches issues d'un même nœud vaut 1.
- Formule des probabilités totales : si $A$ et $\overline{A}$ forment une partition de l'univers, alors $P(B)=P(A\cap B)+P(\overline{A}\cap B)$. Sur l'arbre, on additionne les probabilités des chemins qui mènent à $B$.

### Q1

*Partie A, question 1 du sujet*

> [!INDICATION]
> Repérer la nature de chaque donnée : un pourcentage portant sur l'ensemble des clients est une probabilité « simple », un pourcentage introduit par « parmi eux » est une probabilité conditionnelle. Laquelle se place au premier niveau de l'arbre ?

> [!INDICATION]
> Le premier niveau porte sur le type de bateau, le second sur l'option. Les 42 % ne correspondent à aucune branche : ils serviront plus tard. Les branches issues de $\overline{V}$ restent provisoirement sans valeur.

#### Solution

L'énoncé donne $P(V)=0{,}6$ et, « parmi eux », $P_V(L)=0{,}2$. On en déduit $P(\overline{V})=0{,}4$ et $P_V(\overline{L})=0{,}8$, car la somme des branches issues d'un même nœud vaut 1. Les branches issues de $\overline{V}$ sont complétées grâce à la question 4. Dans l'arbre, « non V » et « non L » désignent $\overline{V}$ et $\overline{L}$.

```text
Client
├─ 0,6 → V
│  ├─ 0,2 → L
│  └─ 0,8 → non L
└─ 0,4 → non V
   ├─ 0,75 → L        (question 4)
   └─ 0,25 → non L    (question 4)
```

> [!METHODE]
> « Parmi les clients qui… », « sachant que… », « lorsque… » signalent une probabilité conditionnelle : elle se place sur une branche du second niveau, issue de l'événement qui sert de condition.

> [!PIEGE]
> Les 42 % ne se placent pas sur une branche du second niveau. C'est la probabilité $P(L)$ sur l'ensemble des clients : elle se lit comme la somme de deux chemins, pas comme une probabilité conditionnelle.

### Q2

*Partie A, question 2 du sujet*

> [!INDICATION]
> « Choisir un bateau à voile et ne pas prendre l'option » : c'est une intersection, qui correspond à un chemin de l'arbre.

> [!INDICATION]
> La probabilité d'un chemin est le produit des probabilités le long de ce chemin.

#### Solution

L'événement cherché est $V\cap\overline{L}$. D'après la formule des probabilités composées :

$$
\begin{aligned}
P(V\cap\overline{L}) &= P(V)\times P_V(\overline{L}) \\
&= 0{,}6\times 0{,}8 \\
&= 0{,}48
\end{aligned}
$$

**La probabilité que le client choisisse un bateau à voile sans prendre l'option PILOTE est 0,48.**

### Q3

*Partie A, question 3 du sujet*

> [!INDICATION]
> Un client qui ne prend pas de voilier prend un bateau à moteur : l'événement cherché s'écrit avec $\overline{V}$.

> [!INDICATION]
> Les 42 % donnent $P(L)$. Écrire la formule des probabilités totales avec la partition formée par $V$ et $\overline{V}$, puis isoler l'inconnue.

#### Solution

Un client qui ne choisit pas un bateau à voile choisit un bateau à moteur : l'événement cherché est $\overline{V}\cap L$. On calcule d'abord :

$$
\begin{aligned}
P(V\cap L) &= P(V)\times P_V(L) \\
&= 0{,}6\times 0{,}2 \\
&= 0{,}12
\end{aligned}
$$

Les événements $V$ et $\overline{V}$ forment une partition de l'univers. D'après la formule des probabilités totales :

$$
P(L)=P(V\cap L)+P(\overline{V}\cap L)
$$

D'où, avec $P(L)=0{,}42$ :

$$
\begin{aligned}
P(\overline{V}\cap L) &= P(L)-P(V\cap L) \\
&= 0{,}42-0{,}12 \\
&= 0{,}30
\end{aligned}
$$

**La probabilité que le client choisisse un bateau à moteur et prenne l'option PILOTE est bien égale à 0,30.**

> [!METHODE]
> Probabilités totales « à l'envers » : quand on connaît la probabilité totale d'un événement et l'un des chemins qui y mènent, l'autre chemin s'obtient par différence. C'est le ressort de très nombreux exercices de baccalauréat.

### Q4

*Partie A, question 4 du sujet*

> [!INDICATION]
> Revenir à la définition d'une probabilité conditionnelle : quotient de la probabilité d'une intersection par la probabilité de l'événement qui sert de condition.

#### Solution

Comme $P(\overline{V})=0{,}4$ est non nulle :

$$
\begin{aligned}
P_{\overline{V}}(L) &= \frac{P(\overline{V}\cap L)}{P(\overline{V})} \\
&= \frac{0{,}30}{0{,}4} \\
&= 0{,}75
\end{aligned}
$$

$$
\boxed{P_{\overline{V}}(L)=0{,}75}
$$

On en déduit $P_{\overline{V}}(\overline{L})=0{,}25$, ce qui complète l'arbre de la question 1. Autrement dit, les trois quarts des clients qui louent un bateau à moteur prennent l'option PILOTE.

> [!PIEGE]
> Ne pas confondre $P(\overline{V}\cap L)$, probabilité d'un chemin, avec $P_{\overline{V}}(L)$, probabilité portée par une branche. La seconde se lit « parmi les clients qui ont choisi un bateau à moteur ».

### Q5

*Partie A, question 5 du sujet*

> [!INDICATION]
> L'information connue est « le client a pris l'option PILOTE » : c'est la condition. Quelle probabilité conditionnelle cherche-t-on ?

> [!INDICATION]
> L'arbre donne $P_V(L)$, pas $P_L(V)$ : revenir à la définition, avec $P(V\cap L)$ au numérateur.

#### Solution

On cherche $P_L(V)$. Comme $P(L)=0{,}42$ est non nulle :

$$
\begin{aligned}
P_L(V) &= \frac{P(V\cap L)}{P(L)} \\
&= \frac{0{,}12}{0{,}42} \\
&= \frac{2}{7}
\end{aligned}
$$

$$
\boxed{P_L(V)\approx 0{,}29}
$$

**Sachant qu'un client a pris l'option PILOTE, la probabilité qu'il ait choisi un bateau à voile vaut environ 0,29.**

> [!PIEGE]
> Répondre 0,2 confond $P_L(V)$ et $P_V(L)$. Ici la condition est l'événement $L$, qui n'est pas au premier niveau de l'arbre : on « remonte » l'arbre par la définition.

> [!METHODE]
> Pour inverser un conditionnement : au numérateur, la probabilité du chemin lue sur l'arbre ; au dénominateur, la probabilité totale de l'événement qui sert de condition. Donner la valeur exacte, ici une fraction, avant l'arrondi demandé.

## Exercice 1 — Probabilités, partie B

La partie B ajoute un troisième événement, l'avarie $A$, dont la probabilité dépend de l'option choisie. On raisonne avec un nouvel arbre dont le premier niveau porte sur l'option.

**Rappel de cours.** Si une variable aléatoire $Y$ vaut 1 avec la probabilité $p$ et 0 sinon, alors $E(Y)=p$. L'espérance d'une somme de variables aléatoires est la somme de leurs espérances (linéarité), sans hypothèse d'indépendance.

### Q6

*Partie B, question 1 du sujet*

> [!INDICATION]
> Traduire les deux données de l'énoncé : « lorsqu'un client ne prend pas l'option » et « si le client prend l'option » introduisent des probabilités conditionnelles, sachant $\overline{L}$ ou sachant $L$.

> [!INDICATION]
> Construire un arbre dont le premier niveau est l'option et le second l'avarie : chaque intersection demandée est un chemin.

#### Solution

L'énoncé donne $P_{\overline{L}}(A)=0{,}12$ et $P_L(A)=0{,}005$. De plus, $P(L)=0{,}42$ et $P(\overline{L})=0{,}58$. Dans l'arbre suivant, « non L » et « non A » désignent $\overline{L}$ et $\overline{A}$.

```text
Client
├─ 0,42 → L
│  ├─ 0,005 → A
│  └─ 0,995 → non A
└─ 0,58 → non L
   ├─ 0,12 → A
   └─ 0,88 → non A
```

$$
\begin{aligned}
P(L\cap A) &= P(L)\times P_L(A) \\
&= 0{,}42\times 0{,}005 \\
&= 0{,}0021
\end{aligned}
$$

$$
\begin{aligned}
P(\overline{L}\cap A) &= P(\overline{L})\times P_{\overline{L}}(A) \\
&= 0{,}58\times 0{,}12 \\
&= 0{,}0696
\end{aligned}
$$

$$
\boxed{P(L\cap A)=0{,}0021}
$$

$$
\boxed{P(\overline{L}\cap A)=0{,}0696}
$$

> [!PIEGE]
> $P(L\cap A)$ n'est pas $P_L(A)$ : l'intersection tient compte de la proportion de clients qui prennent l'option, d'où le facteur 0,42.

### Q7

*Partie B, question 2 du sujet*

> [!INDICATION]
> Commencer par calculer $P(A)$ avec la formule des probabilités totales.

> [!INDICATION]
> « À combien d'avaries peut-elle s'attendre » demande une espérance : écrire le nombre d'avaries comme une somme de 1000 variables qui valent 1 en cas d'avarie et 0 sinon.

#### Solution

Les événements $L$ et $\overline{L}$ forment une partition de l'univers. D'après la formule des probabilités totales :

$$
\begin{aligned}
P(A) &= P(L\cap A)+P(\overline{L}\cap A) \\
&= 0{,}0021+0{,}0696 \\
&= 0{,}0717
\end{aligned}
$$

Chaque location est assimilée au choix d'un client au hasard. Pour $i$ allant de 1 à 1000, soit $Y_i$ la variable aléatoire qui vaut 1 si le $i$-ième bateau loué subit une avarie et 0 sinon. Son espérance est $E(Y_i)=P(A)$. Le nombre d'avaries est $N=Y_1+Y_2+\cdots+Y_{1000}$.

Dans la moyenne pondérée qui définit $E(N)$, on peut regrouper les termes par bateau. Pour le $i$-ième bateau, seuls les cas d'avarie contribuent, pour un poids total de $P(A)$.

$$
\begin{aligned}
E(N) &= E(Y_1)+\cdots+E(Y_{1000}) \\
&= 1000\times P(A) \\
&= 1000\times 0{,}0717 \\
&= 71{,}7
\end{aligned}
$$

**L'entreprise peut s'attendre à environ 72 avaries pour 1000 bateaux loués.**

> [!METHODE]
> Le nombre moyen de réalisations d'un événement de probabilité $p$ sur $n$ essais est $np$, par linéarité de l'espérance. Si les essais sont de plus indépendants, le nombre de réalisations suit la loi binomiale de paramètres $n$ et $p$, dont l'espérance est bien $np$.

> [!PIEGE]
> 71,7 est une moyenne : on répond par un ordre de grandeur, « environ 72 avaries », sans prétendre qu'il y en aura exactement autant.

## Exercice 1 — Probabilités, partie C

La partie C change de point de vue : on observe un échantillon de 40 clients et l'on compte ceux qui prennent l'option.

**Rappels de cours.** On répète $n$ fois, de façon indépendante, une épreuve de Bernoulli dont le succès a la probabilité $p$. Le nombre de succès $X$ suit alors la loi binomiale de paramètres $n$ et $p$. Pour tout entier $k$ compris entre 0 et $n$ :

$$
P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}
$$

Son espérance est $E(X)=np$.

### Q8

*Partie C, question 1 du sujet*

> [!INDICATION]
> Identifier le nombre de répétitions et la probabilité du « succès » pour un client.

#### Solution

$$
\boxed{X\sim\mathcal{B}(40\,;\,0{,}42)}
$$

**Paramètres : $n=40$ et $p=0{,}42$.**

> [!METHODE]
> Justification, même si elle n'est pas demandée ici : l'épreuve « le client prend l'option PILOTE » est une épreuve de Bernoulli de succès 0,42. Elle est répétée 40 fois de façon supposée indépendante (échantillon aléatoire), et $X$ compte les succès.

### Q9

*Partie C, question 2 du sujet*

> [!INDICATION]
> « Au moins 15 » : passer à l'événement contraire, qui s'exprime avec une probabilité cumulée.

> [!INDICATION]
> La calculatrice donne directement les probabilités du type $P(X\leq k)$ : attention à la valeur de $k$ à saisir.

#### Solution

L'événement contraire de $\{X\geq 15\}$ est $\{X\leq 14\}$, donc :

$$
P(X\geq 15)=1-P(X\leq 14)
$$

La calculatrice (fonction de répartition de la loi binomiale de paramètres 40 et 0,42) donne $P(X\leq 14)\approx 0{,}232\,06$. Ainsi :

$$
\boxed{P(X\geq 15)\approx 0{,}768}
$$

On pourrait aussi sommer directement les probabilités des valeurs 15 à 40, mais le passage au contraire est plus rapide et plus sûr :

$$
P(X\geq 15)=\sum_{k=15}^{40}\binom{40}{k}0{,}42^k\times 0{,}58^{40-k}
$$

> [!PIEGE]
> Le contraire de $X\geq 15$ est $X\leq 14$, et non $X\leq 15$. Calculer $1-P(X\leq 15)$ donnerait $P(X\geq 16)$.

> [!METHODE]
> Écrire sur la copie l'égalité qui ramène la question à une probabilité cumulée, préciser la loi utilisée, puis donner la valeur lue à la calculatrice et son arrondi.

## Exercice 2 — Suite définie par récurrence

L'exercice suit un schéma très classique : calculs de premiers termes et conjecture, minoration par récurrence et limite, suite auxiliaire géométrique et forme explicite, puis programme de seuil.

**Rappels de cours.**

- **Récurrence.** Pour démontrer qu'une propriété $\mathcal{P}(n)$ est vraie pour tout entier naturel $n$, on établit deux points. Elle est vraie au rang 0 : c'est l'initialisation. Si elle est vraie à un rang $n$ quelconque, elle l'est au rang $n+1$ : c'est l'hérédité.
- **Théorème de comparaison.** Si une suite est minorée, à partir d'un certain rang, par une suite qui tend vers $+\infty$, alors elle tend elle-même vers $+\infty$.
- **Suite géométrique.** Si $v_{n+1}=q\,v_n$ pour tout entier naturel $n$, alors $v_n=v_0\times q^n$.
- **Sens de variation.** On étudie le signe de $u_{n+1}-u_n$.

### Q10

*Question 1.a du sujet*

> [!INDICATION]
> Remplacer $n$ par 0 dans la relation de récurrence.

#### Solution

Avec $n=0$ dans la relation de récurrence :

$$
\begin{aligned}
u_1 &= 5u_0-4\times 0-3 \\
&= 15-0-3 \\
&= 12
\end{aligned}
$$

**On a bien $u_1=12$.**

### Q11

*Question 1.b du sujet*

> [!INDICATION]
> Remplacer $n$ par 1 : cette fois, le terme $-4n$ ne vaut plus 0.

#### Solution

Avec $n=1$ :

$$
\begin{aligned}
u_2 &= 5u_1-4\times 1-3 \\
&= 60-4-3 \\
&= 53
\end{aligned}
$$

$$
\boxed{u_2=53}
$$

> [!PIEGE]
> Erreur classique : oublier que $-4n$ dépend du rang et calculer $u_2=5u_1-3$. « En détaillant le calcul » demande d'écrire la substitution avant le résultat.

### Q12

*Question 1.c du sujet*

> [!INDICATION]
> Utiliser le mode suite ou le tableau de valeurs de la calculatrice, et observer une dizaine de termes.

#### Solution

La calculatrice donne les premiers termes :

$$
\begin{array}{c|rrrrrrr}
n & 0 & 1 & 2 & 3 & 4 & 5 & 6 \\
\hline
u_n & 3 & 12 & 53 & 254 & 1\,255 & 6\,256 & 31\,257
\end{array}
$$

**Conjecture : la suite $(u_n)$ est croissante et tend vers $+\infty$.**

Une conjecture n'est pas une preuve : la limite est démontrée à la question 2.b et le sens de variation à la question 3.d.

### Q13

*Question 2.a du sujet*

> [!INDICATION]
> Énoncer la propriété $\mathcal{P}(n)$, puis rédiger les trois étapes : initialisation, hérédité, conclusion.

> [!INDICATION]
> Dans l'hérédité, partir de l'hypothèse $u_n\geq n+1$, multiplier par 5, puis retrancher $4n+3$ pour faire apparaître $u_{n+1}$.

#### Solution

Pour tout entier naturel $n$, on note $\mathcal{P}(n)$ la propriété : $u_n\geq n+1$.

**Initialisation.** On a $u_0=3$, et $3\geq 0+1$ : $\mathcal{P}(0)$ est vraie.

**Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ soit vraie, c'est-à-dire $u_n\geq n+1$. Montrons que $u_{n+1}\geq n+2$. En multipliant les deux membres par 5, qui est positif :

$$
5u_n\geq 5n+5
$$

En retranchant $4n+3$ aux deux membres :

$$
5u_n-4n-3\geq 5n+5-4n-3
$$

$$
u_{n+1}\geq n+2
$$

Donc $\mathcal{P}(n+1)$ est vraie.

**Conclusion.** La propriété est vraie au rang 0 et héréditaire. D'après le principe de récurrence, pour tout entier naturel $n$ :

$$
\boxed{u_n\geq n+1}
$$

> [!METHODE]
> Pour propager une inégalité par une relation du type $u_{n+1}=au_n+b_n$ avec $a>0$, on procède en deux temps. On multiplie l'hypothèse par $a$, ce qui conserve le sens de l'inégalité, puis on ajoute $b_n$ aux deux membres.

> [!JURY]
> Exigence générale de rédaction : énoncer la propriété, écrire l'hypothèse de récurrence pour un entier fixé, signaler la multiplication par un nombre positif, et conclure en citant le principe de récurrence.

### Q14

*Question 2.b du sujet*

> [!INDICATION]
> Une suite minorée par une suite qui tend vers $+\infty$ : quel théorème s'applique ?

#### Solution

Pour tout entier naturel $n$, $u_n\geq n+1$, et $\lim\limits_{n\to+\infty}(n+1)=+\infty$. D'après le théorème de comparaison :

$$
\boxed{\lim_{n\to+\infty}u_n=+\infty}
$$

> [!PIEGE]
> La croissance seule ne suffit pas à obtenir une limite infinie : une suite croissante et majorée converge. C'est la minoration par une suite de limite infinie qui permet de conclure.

### Q15

*Question 3.a du sujet*

> [!INDICATION]
> Exprimer $v_{n+1}$ à l'aide de $u_{n+1}$, puis remplacer $u_{n+1}$ par la relation de récurrence.

> [!INDICATION]
> Simplifier, puis factoriser par 5 : l'expression de $v_n$ doit réapparaître.

#### Solution

Pour tout entier naturel $n$ :

$$
\begin{aligned}
v_{n+1} &= u_{n+1}-(n+1)-1 \\
&= 5u_n-4n-3-n-2 \\
&= 5u_n-5n-5 \\
&= 5(u_n-n-1) \\
&= 5v_n
\end{aligned}
$$

De plus, $v_0=u_0-1$, soit $v_0=2$.

**La suite $(v_n)$ est géométrique de raison $q=5$ et de premier terme $v_0=2$.**

> [!METHODE]
> Pour montrer qu'une suite auxiliaire est géométrique, on part de $v_{n+1}$, on revient à la suite $(u_n)$, puis on factorise pour retrouver $v_n$. Calculer le quotient de quelques premiers termes ne constitue pas une preuve.

> [!PIEGE]
> Attention au signe en développant $-(n+1)-1$ : on obtient $-n-2$. Une erreur ici empêche la factorisation.

### Q16

*Question 3.b du sujet*

> [!INDICATION]
> Forme explicite d'une suite géométrique de premier terme $v_0$ et de raison $q$.

#### Solution

Pour tout entier naturel $n$, $v_n=v_0\times q^n$, d'où :

$$
\boxed{v_n=2\times 5^n}
$$

> [!PIEGE]
> Ne pas écrire $10^n$ : le produit $2\times 5^n$ ne se regroupe pas en une seule puissance.

### Q17

*Question 3.c du sujet*

> [!INDICATION]
> Isoler $u_n$ dans la définition de $v_n$.

#### Solution

Pour tout entier naturel $n$, $v_n=u_n-n-1$, donc $u_n=v_n+n+1$. D'après la question 3.b :

$$
\boxed{u_n=2\times 5^n+n+1}
$$

> [!METHODE]
> Vérifier la formule sur les premiers termes : elle redonne $u_0=3$, $u_1=12$ et $u_2=53$. Ce contrôle prend dix secondes et détecte la plupart des erreurs de signe.

### Q18

*Question 3.d du sujet*

> [!INDICATION]
> Étudier le signe de $u_{n+1}-u_n$ à partir de la forme explicite.

> [!INDICATION]
> Factoriser $2\times 5^n$ dans la différence des deux puissances de 5.

#### Solution

Pour tout entier naturel $n$ :

$$
\begin{aligned}
u_{n+1}-u_n &= 2\times 5^{n+1}+(n+1)+1-\left(2\times 5^n+n+1\right) \\
&= 2\times 5^n\times(5-1)+1 \\
&= 8\times 5^n+1
\end{aligned}
$$

Comme $5^n>0$, on a $u_{n+1}-u_n>0$ pour tout entier naturel $n$.

**La suite $(u_n)$ est strictement croissante**, ce qui confirme la conjecture de la question 1.c.

> [!METHODE]
> Variante : $(u_n)$ est la somme des suites de termes généraux $2\times 5^n$ et $n+1$, toutes deux strictement croissantes. Or la somme de deux suites strictement croissantes est strictement croissante.

### Q19

*Question 4.a du sujet*

> [!INDICATION]
> La boucle doit s'arrêter dès que le seuil est atteint : la condition du `while` est la négation de $u_n\geq 10^7$.

> [!INDICATION]
> La relation de récurrence utilise le rang $n$ : la mise à jour de `u` doit employer la valeur de `n` avant son incrémentation.

#### Solution

La boucle doit tourner tant que le seuil n'est pas atteint. Le calcul de $u_{n+1}$ utilise la valeur de $n$ avant son incrémentation : la mise à jour de `u` précède donc celle de `n`, comme dans le squelette fourni.

```python
def suite():
    u=3
    n=0
    while u<10**7:
        u=5*u-4*n-3
        n=n+1
    return n
```

> [!PIEGE]
> Inverser les deux lignes du corps de boucle ferait calculer $5u_n-4(n+1)-3$ au lieu de $u_{n+1}$. Écrire `while u>=10**7` arrêterait la boucle avant le premier passage, et la fonction renverrait 0.

### Q20

*Question 4.b du sujet*

> [!INDICATION]
> Utiliser la forme explicite et la croissance de la suite : encadrer le seuil entre deux termes consécutifs.

> [!INDICATION]
> Calculer $5^9$ et $5^{10}$.

#### Solution

La fonction renvoie le premier rang $n$ tel que $u_n\geq 10^7$. D'après la question 3.c :

$$
\begin{aligned}
u_9 &= 2\times 5^9+9+1 \\
&= 2\times 1\,953\,125+10 \\
&= 3\,906\,260
\end{aligned}
$$

$$
\begin{aligned}
u_{10} &= 2\times 5^{10}+10+1 \\
&= 2\times 9\,765\,625+11 \\
&= 19\,531\,261
\end{aligned}
$$

La suite étant croissante, pour tout $n\leq 9$ on a $u_n\leq u_9$, donc $u_n<10^7$. En revanche, $u_{10}\geq 10^7$.

**La fonction renvoie 10.**

> [!METHODE]
> Un programme de seuil renvoie le premier rang qui atteint le seuil. Pour le trouver à la main, on calcule deux termes consécutifs qui encadrent le seuil ; la monotonie garantit qu'aucun terme antérieur ne l'atteint.

## Exercice 3 — Questionnaire à choix multiples

Aucune justification n'est demandée et une erreur ne coûte rien : il faut répondre à toutes les questions. Les justifications données ici servent à vérifier sa réponse et à travailler la méthode.

**Rappels de cours (géométrie dans l'espace, repère orthonormé).**

- Une représentation paramétrique d'une droite fournit un point (valeur nulle du paramètre) et un vecteur directeur (coefficients du paramètre).
- Un plan d'équation $ax+by+cz+d=0$ admet le vecteur $\vec{n}(a\,;b\,;c)$ comme vecteur normal.
- Deux droites de vecteurs directeurs colinéaires sont parallèles, strictement ou confondues. Sinon, elles sont sécantes ou non coplanaires, et l'on tranche en cherchant un point commun.
- Soit une droite de vecteur directeur $\vec{u}$ et un plan de vecteur normal $\vec{n}$. Si $\vec{u}\cdot\vec{n}=0$, la droite est parallèle au plan, incluse ou strictement parallèle. Si $\vec{u}$ et $\vec{n}$ sont colinéaires, la droite est orthogonale au plan.
- Deux plans sont parallèles si leurs vecteurs normaux sont colinéaires, sécants sinon. Ils sont perpendiculaires si leurs vecteurs normaux sont orthogonaux.
- Produit scalaire : pour $\vec{u}(x\,;y\,;z)$ et $\vec{v}(x'\,;y'\,;z')$, on a $\vec{u}\cdot\vec{v}=xx'+yy'+zz'$. On a aussi $\vec{u}\cdot\vec{v}=\lVert\vec{u}\rVert\times\lVert\vec{v}\rVert\times\cos\theta$, où $\theta$ est l'angle des deux vecteurs.

### Q21

*Question 1 du sujet*

> [!INDICATION]
> Inutile de chercher une primitive : il suffit de dériver chaque proposition et de comparer le résultat à $f$.

> [!INDICATION]
> Dérivée d'un produit : $(uv)'=u'v+uv'$, avec $(e^x)'=e^x$.

#### Solution

**Réponse a.** Pour $F(x)=1+xe^x$, la formule de dérivation d'un produit donne :

$$
\begin{aligned}
F'(x) &= e^x+xe^x \\
&= (x+1)e^x
\end{aligned}
$$

Donc $F'=f$ sur $\mathbb{R}$. Les fonctions des propositions b, c et d ont pour dérivées respectives $(x+2)e^x$, $(x+3)e^x$ et $\left(\frac{x^2}{2}+2x+1\right)e^x$.

> [!PIEGE]
> La proposition b est la fonction $f$ elle-même, puisque $(1+x)e^x=(x+1)e^x$. Elle attire les candidats qui confondent la fonction et sa primitive.

> [!METHODE]
> Dans un QCM sur les primitives, on dérive les candidats. Pour chercher soi-même une primitive de $(ax+b)e^x$, on pose $F(x)=(cx+d)e^x$ et on identifie les coefficients après dérivation.

### Q22

*Question 2 du sujet*

> [!INDICATION]
> Commencer par comparer les vecteurs directeurs : sont-ils colinéaires ?

> [!INDICATION]
> S'ils ne le sont pas, chercher un point commun : c'est un système de trois équations à deux inconnues $r$ et $s$, dont la troisième équation sert de vérification.

#### Solution

**Réponse a : les droites sont sécantes.**

Un vecteur directeur de $(d_1)$ est $\vec{u_1}(1\,;1\,;-1)$. Un vecteur directeur de $(d_2)$ est $\vec{u_2}(-1\,;1\,;-1)$. Leurs premières coordonnées sont opposées alors que leurs deuxièmes sont égales : ils ne sont pas colinéaires. On cherche un point commun en résolvant le système :

$$
\begin{cases}
2+r=1-s \\
1+r=-1+s \\
-r=2-s
\end{cases}
$$

La somme des deux premières équations donne $3+2r=0$, d'où $r=-\frac{3}{2}$. La première équation donne alors $s=\frac{1}{2}$. La troisième est vérifiée, car $-r$ et $2-s$ valent tous deux $\frac{3}{2}$. Les droites se coupent donc au point de coordonnées $\left(\frac{1}{2}\,;-\frac{1}{2}\,;\frac{3}{2}\right)$.

> [!PIEGE]
> Des vecteurs directeurs non colinéaires ne suffisent pas pour conclure : dans l'espace, deux droites peuvent être non coplanaires. Il faut vérifier que les valeurs de $r$ et $s$ tirées de deux équations satisfont aussi la troisième.

> [!PIEGE]
> Les deux paramètres sont indépendants : écrire la même lettre pour les deux droites reviendrait à chercher un point atteint « au même instant », ce qui n'a pas de sens ici.

### Q23

*Question 3 du sujet*

> [!INDICATION]
> Calculer le produit scalaire d'un vecteur directeur de la droite et d'un vecteur normal au plan.

> [!INDICATION]
> Si ce produit scalaire est nul, tester un point de la droite dans l'équation du plan pour départager « incluse » et « strictement parallèle ».

#### Solution

**Réponse b : la droite $(\Delta)$ est incluse dans le plan $(P)$.**

Un vecteur normal à $(P)$ est $\vec{n}(2\,;-1\,;1)$. Un vecteur directeur de $(\Delta)$ est $\vec{w}(1\,;1\,;-1)$.

$$
\begin{aligned}
\vec{n}\cdot\vec{w} &= 2\times 1+(-1)\times 1+1\times(-1) \\
&= 0
\end{aligned}
$$

Les vecteurs $\vec{w}$ et $\vec{n}$ sont orthogonaux. La droite $(\Delta)$ est donc parallèle au plan $(P)$. De plus, le point de paramètre $u=0$ de la droite a pour coordonnées $(2\,;4\,;1)$. Il vérifie l'équation de $(P)$ :

$$
2\times 2-4+1-1=0
$$

La droite, parallèle au plan et ayant un point dans ce plan, y est incluse. (Dans le sujet, la quatrième proposition, « orthogonale au plan (P) », porte par erreur la lettre c.)

On peut aussi substituer la représentation paramétrique dans l'équation du plan. Pour tout réel $u$ :

$$
\begin{aligned}
2(2+u)-(4+u)+(1-u)-1 &= 4+2u-4-u+1-u-1 \\
&= 0
\end{aligned}
$$

Tous les points de $(\Delta)$ sont dans $(P)$, ce qui confirme l'inclusion.

> [!PIEGE]
> Un vecteur directeur orthogonal au vecteur normal signifie que la droite est parallèle au plan, et non orthogonale au plan : c'est le contresens le plus fréquent sur ce type de question.

> [!METHODE]
> La substitution de la représentation paramétrique dans l'équation du plan donne le nombre de points communs. Une identité vraie pour tout paramètre traduit l'inclusion, une égalité impossible une droite strictement parallèle, et une valeur unique du paramètre un point d'intersection. Dans ce dernier cas, la droite est orthogonale au plan si et seulement si son vecteur directeur est colinéaire à un vecteur normal au plan.

### Q24

*Question 4 du sujet*

> [!INDICATION]
> Lire un vecteur normal de chaque plan dans les équations cartésiennes.

> [!INDICATION]
> Deux questions successives : ces vecteurs normaux sont-ils colinéaires ? Sont-ils orthogonaux ?

#### Solution

**Réponse c : les plans sont sécants et non perpendiculaires.**

Un vecteur normal à $(P_1)$ est $\vec{n_1}(1\,;-2\,;1)$. Un vecteur normal à $(P_2)$ est $\vec{n_2}(2\,;1\,;1)$. Ces vecteurs ont la même troisième coordonnée mais des premières coordonnées différentes : ils ne sont pas colinéaires, donc les plans sont sécants.

$$
\begin{aligned}
\vec{n_1}\cdot\vec{n_2} &= 1\times 2+(-2)\times 1+1\times 1 \\
&= 1
\end{aligned}
$$

Ce produit scalaire n'est pas nul : les plans ne sont pas perpendiculaires.

> [!METHODE]
> Positions de deux plans. Vecteurs normaux colinéaires : plans parallèles, strictement ou confondus, à départager avec un point. Vecteurs normaux non colinéaires : plans sécants selon une droite. Produit scalaire des normaux nul : plans perpendiculaires.

### Q25

*Question 5 du sujet*

> [!INDICATION]
> L'angle a pour sommet E : travailler avec les deux vecteurs issus de E.

> [!INDICATION]
> Exprimer le produit scalaire de deux façons, avec les coordonnées puis avec les normes et le cosinus, et en déduire le cosinus de l'angle.

#### Solution

**Réponse d : $\alpha\approx 71^\circ$.**

On a $\overrightarrow{EF}(1\,;2\,;2)$ et $\overrightarrow{EG}(-3\,;0\,;4)$.

$$
\begin{aligned}
\overrightarrow{EF}\cdot\overrightarrow{EG} &= 1\times(-3)+2\times 0+2\times 4 \\
&= 5
\end{aligned}
$$

$$
\begin{aligned}
EF &= \sqrt{1^2+2^2+2^2} \\
&= 3
\end{aligned}
$$

$$
\begin{aligned}
EG &= \sqrt{(-3)^2+0^2+4^2} \\
&= 5
\end{aligned}
$$

Or $\overrightarrow{EF}\cdot\overrightarrow{EG}=EF\times EG\times\cos\alpha$, donc :

$$
\begin{aligned}
\cos\alpha &= \frac{5}{3\times 5} \\
&= \frac{1}{3}
\end{aligned}
$$

La calculatrice donne $\alpha\approx 70{,}5^\circ$, soit environ 71° au degré près. Comme $0<\cos\alpha<1$, on a $0^\circ<\alpha<90^\circ$, ce qui exclut les propositions a, b et c.

> [!PIEGE]
> Prendre $\overrightarrow{FE}$ au lieu de $\overrightarrow{EF}$ change le signe du produit scalaire. On obtient alors l'angle supplémentaire, d'environ 109,5°, qui ferait choisir la proposition b à tort.

> [!METHODE]
> Pour deux vecteurs non nuls, un produit scalaire strictement positif indique un angle inférieur à $90^\circ$, éventuellement nul. Un produit scalaire nul indique un angle droit et un produit strictement négatif un angle supérieur à $90^\circ$, éventuellement plat.

## Exercice 4 — Étude d'une fonction

Étude complète d'une fonction qui mêle polynôme et logarithme. Le fil conducteur est une chaîne d'études de signe. Le signe de $f''$ donne les variations de $f'$. Ces variations donnent le signe de $f'$, donc les variations de $f$. On encadre la solution $\alpha$ de l'équation $f'(x)=0$ par balayage à la calculatrice. On exploite ensuite l'égalité $f'(\alpha)=0$ pour simplifier $f(\alpha)$.

**Rappels de cours.**

- **Croissances comparées.** On a $\lim\limits_{x\to 0}x\ln(x)=0$ et $\lim\limits_{x\to+\infty}\frac{\ln(x)}{x}=0$.
- **Dérivées.** Sur $]0\,;+\infty[$, la dérivée de $\ln$ est $x\mapsto\frac{1}{x}$. Pour un produit, $(uv)'=u'v+uv'$.
- **Convexité.** Une fonction deux fois dérivable sur un intervalle est convexe sur cet intervalle si et seulement si sa dérivée seconde y est positive, c'est-à-dire si sa dérivée y est croissante. Sa courbe est alors au-dessus de chacune de ses tangentes. Un point où la dérivée seconde s'annule en changeant de signe est un point d'inflexion.
- **Corollaire du théorème des valeurs intermédiaires.** Soit une fonction continue et strictement monotone sur un intervalle. Tout réel strictement compris entre les limites aux bornes est atteint exactement une fois. Une limite finie à une borne est atteinte si et seulement si cette borne appartient à l'intervalle.

### Q26

*Question 1.a du sujet*

> [!INDICATION]
> Repérer le terme qui pose problème quand $x$ tend vers 0 : il conduit à une forme indéterminée du type « zéro fois moins l'infini ».

> [!INDICATION]
> Écrire ce terme comme le produit de $x$ par $x\ln(x)$, puis utiliser une limite de croissances comparées.

#### Solution

Pour tout réel $x>0$, $x^2\ln(x)=x\times x\ln(x)$. Par croissances comparées, $\lim\limits_{x\to 0}x\ln(x)=0$. Par produit :

$$
\lim_{x\to 0}x^2\ln(x)=0
$$

De plus, $5x^2$ et $2x$ tendent vers 0 quand $x$ tend vers 0. Par somme :

$$
\boxed{\lim_{x\to 0}f(x)=0}
$$

> [!PIEGE]
> « $x^2$ tend vers 0, donc $x^2\ln(x)$ tend vers 0 » est un raisonnement faux. En effet, $\ln(x)$ tend vers $-\infty$ : le produit est une forme indéterminée, que l'on lève ici par croissances comparées.

### Q27

*Question 1.b du sujet*

> [!INDICATION]
> En $+\infty$, la somme $5x^2-2x^2\ln(x)$ est une forme indéterminée du type « l'infini moins l'infini ».

> [!INDICATION]
> Factoriser par $x^2$ et étudier la limite de la parenthèse.

#### Solution

Pour tout réel $x>0$ :

$$
f(x)=x^2\left(5+\frac{2}{x}-2\ln(x)\right)
$$

Quand $x$ tend vers $+\infty$, le quotient $\frac{2}{x}$ tend vers 0. Le logarithme tend vers $+\infty$, donc la parenthèse tend vers $-\infty$. Comme $x^2$ tend vers $+\infty$, par produit :

$$
\boxed{\lim_{x\to+\infty}f(x)=-\infty}
$$

> [!METHODE]
> Face à une forme « l'infini moins l'infini », factoriser par le terme qui domine. Ici $x^2\ln(x)$ l'emporte sur $x^2$ et sur $x$ : c'est lui qui impose le signe de la limite.

### Q28

*Question 2 du sujet*

> [!INDICATION]
> Dériver terme à terme ; le terme $-2x^2\ln(x)$ est un produit.

#### Solution

La fonction $f$ est dérivable sur $]0\,;+\infty[$ comme somme et produit de fonctions dérivables. D'après la formule de dérivation d'un produit :

$$
\begin{aligned}
\left(x^2\ln(x)\right)' &= 2x\ln(x)+x^2\times\frac{1}{x} \\
&= 2x\ln(x)+x
\end{aligned}
$$

Donc, pour tout réel $x>0$ :

$$
\begin{aligned}
f'(x) &= 10x+2-2\left(2x\ln(x)+x\right) \\
&= 10x+2-4x\ln(x)-2x \\
&= 8x+2-4x\ln(x)
\end{aligned}
$$

$$
\boxed{f'(x)=8x+2-4x\ln(x)}
$$

> [!PIEGE]
> Erreurs fréquentes : dériver $x^2\ln(x)$ en $2x\times\frac{1}{x}$, ou oublier de distribuer le facteur $-2$ sur les deux termes de la dérivée du produit.

### Q29

*Question 3.a du sujet*

> [!INDICATION]
> Dériver l'expression obtenue à la question 2 ; le terme $4x\ln(x)$ est encore un produit.

#### Solution

La dérivée de $x\mapsto x\ln(x)$ est $x\mapsto\ln(x)+1$. Donc, pour tout réel $x>0$ :

$$
\begin{aligned}
f''(x) &= 8-4\left(\ln(x)+1\right) \\
&= 4-4\ln(x) \\
&= 4\left(1-\ln(x)\right)
\end{aligned}
$$

**On a bien $f''(x)=4(1-\ln(x))$ pour tout réel $x>0$.**

> [!METHODE]
> Quand l'énoncé donne le résultat à démontrer, il sert aussi de contrôle de la question précédente : si l'on ne retombe pas sur l'expression annoncée, c'est souvent $f'$ qu'il faut revoir.

### Q30

*Question 3.b du sujet*

> [!INDICATION]
> « Au-dessus de ses tangentes » est la traduction graphique d'une propriété de la fonction : laquelle ?

> [!INDICATION]
> Cette propriété se lit sur le signe de la dérivée seconde. Résoudre l'inéquation obtenue en utilisant la stricte croissance de $\ln$.

#### Solution

La courbe $\mathcal{C}_f$ est au-dessus de ses tangentes sur un intervalle si et seulement si $f$ est convexe sur cet intervalle, ce qui équivaut à la positivité de $f''$ sur cet intervalle. La fonction $\ln$ étant strictement croissante, pour tout réel $x>0$ :

$$
\begin{aligned}
f''(x)\geq 0 &\iff 1-\ln(x)\geq 0 \\
&\iff \ln(x)\leq 1 \\
&\iff x\leq e
\end{aligned}
$$

Ainsi $f''$ est positive sur $]0\,;e]$ et strictement négative sur $]e\,;+\infty[$. La fonction $f$ est donc convexe sur $]0\,;e]$ et concave sur $[e\,;+\infty[$. Le point de $\mathcal{C}_f$ d'abscisse $e$ est un point d'inflexion.

**Le plus grand intervalle sur lequel $\mathcal{C}_f$ est au-dessus de ses tangentes est $]0\,;e]$.**

> [!PIEGE]
> Ne pas confondre « courbe au-dessus de ses tangentes », qui relève de la convexité et du signe de $f''$, avec « courbe au-dessus de l'axe des abscisses », qui relève du signe de $f$.

> [!METHODE]
> Convexité : signe de $f''$. Point d'inflexion : $f''$ s'annule en changeant de signe, et la courbe y traverse sa tangente.

### Q31

*Question 3.c du sujet*

> [!INDICATION]
> Le signe de $f''$ donne les variations de $f'$. Calculer la valeur de $f'$ au point où ses variations changent, en se souvenant que $\ln(e)=1$.

#### Solution

D'après la question 3.b, $f''$ est strictement positive sur $]0\,;e[$ et strictement négative sur $]e\,;+\infty[$. Donc $f'$ est strictement croissante sur $]0\,;e]$ et strictement décroissante sur $[e\,;+\infty[$. On calcule :

$$
\begin{aligned}
f'(e) &= 8e+2-4e\ln(e) \\
&= 8e+2-4e \\
&= 4e+2
\end{aligned}
$$

avec $4e+2\approx 12{,}87$. Les limites aux bornes sont celles admises par l'énoncé (la valeur 0 est exclue).

$$
\begin{array}{c|ccccc}
x & 0^+ &  & e &  & +\infty \\
\hline
\text{signe de }f''(x) &  & + & 0 & - & \\
\hline
\text{variations de }f' & 2 & \nearrow & 4e+2 & \searrow & -\infty
\end{array}
$$

> [!METHODE]
> Les limites admises par l'énoncé se démontrent comme à la question 1 : en 0, le produit $x\ln(x)$ tend vers 0 ; en $+\infty$, on factorise par $x$.

### Q32

*Question 4.a du sujet*

> [!INDICATION]
> La fonction $f'$ n'est pas monotone sur $]0\,;+\infty[$ : découper en deux intervalles suivant ses variations.

> [!INDICATION]
> Sur le premier intervalle, montrer que $f'$ ne s'annule pas en minorant ses valeurs. Sur le second, appliquer le corollaire du théorème des valeurs intermédiaires.

> [!INDICATION]
> Pour l'encadrement, balayer à la calculatrice avec un pas de 1, puis 0,1, puis 0,01, en repérant chaque changement de signe.

#### Solution

**Sur $]0\,;e]$.** La fonction $f'$ y est strictement croissante et tend vers 2 en 0. Donc, pour tout réel $x$ de cet intervalle, $f'(x)>2$. L'équation $f'(x)=0$ n'a pas de solution dans $]0\,;e]$.

**Sur $[e\,;+\infty[$.** La fonction $f'$ est continue, car dérivable, et strictement décroissante. De plus, $f'(e)=4e+2$ est strictement positif et $\lim\limits_{x\to+\infty}f'(x)=-\infty$. Comme 0 appartient à l'intervalle $]-\infty\,;4e+2]$, le corollaire du théorème des valeurs intermédiaires s'applique. L'équation $f'(x)=0$ admet donc une unique solution $\alpha$ dans $[e\,;+\infty[$.

**Conclusion.** L'équation $f'(x)=0$ admet une unique solution $\alpha$ sur $]0\,;+\infty[$. Elle vérifie $\alpha>e$.

**Encadrement.** Par balayage à la calculatrice :

$$
\begin{array}{r|r|c}
x & f'(x)\,\text{(valeur approchée)} & \text{signe} \\
\hline
7 & 3{,}51 & + \\
8 & -0{,}54 & - \\
7{,}8 & 0{,}311 & + \\
7{,}9 & -0{,}113 & - \\
7{,}87 & 0{,}0149 & + \\
7{,}88 & -0{,}0276 & -
\end{array}
$$

Comme $f'$ est strictement décroissante sur $[e\,;+\infty[$ et que $f'(\alpha)=0$, on obtient :

$$
\boxed{7{,}87<\alpha<7{,}88}
$$

> [!JURY]
> Exigence générale de rédaction : citer les hypothèses du corollaire (continuité, stricte monotonie, valeurs ou limites aux bornes) sur un intervalle où elles sont vraies, traiter à part l'intervalle restant, puis justifier l'encadrement par les signes des images.

> [!PIEGE]
> Appliquer le corollaire directement sur $]0\,;+\infty[$ est faux, car $f'$ n'y est pas monotone. L'unicité exige d'avoir écarté l'intervalle $]0\,;e]$.

### Q33

*Question 4.b du sujet*

> [!INDICATION]
> Le signe de $f'$ découle de la question 4.a et des variations de $f'$. Compléter ensuite le tableau avec les limites de la question 1.

#### Solution

D'après la question 4.a, $f'(x)>0$ sur $]0\,;e]$. Sur $[e\,;+\infty[$, la fonction $f'$ est strictement décroissante et s'annule en $\alpha$. Donc $f'(x)>0$ pour $e\leq x<\alpha$. De même, $f'(x)<0$ pour $x>\alpha$.

**Ainsi, $f'$ est strictement positive sur $]0\,;\alpha[$ et strictement négative sur $]\alpha\,;+\infty[$.** Elle s'annule en $\alpha$.

Avec les limites de la question 1 :

$$
\begin{array}{c|ccccc}
x & 0^+ &  & \alpha &  & +\infty \\
\hline
\text{signe de }f'(x) &  & + & 0 & - & \\
\hline
\text{variations de }f & 0 & \nearrow & f(\alpha) & \searrow & -\infty
\end{array}
$$

La fonction $f$ est strictement croissante sur $]0\,;\alpha]$. Elle est strictement décroissante sur $[\alpha\,;+\infty[$ et admet donc un maximum en $\alpha$.

> [!METHODE]
> Une fonction strictement décroissante qui s'annule en $\alpha$ est positive avant $\alpha$ et négative après. C'est le raisonnement standard pour passer des variations de $f'$ à son signe.

### Q34

*Question 5.a du sujet*

> [!INDICATION]
> Écrire l'égalité $f'(\alpha)=0$ et isoler $\ln(\alpha)$, en justifiant la division.

> [!INDICATION]
> Remplacer ensuite $\ln(\alpha)$ par l'expression obtenue dans $f(\alpha)$, puis simplifier.

#### Solution

L'égalité $f'(\alpha)=0$ s'écrit $8\alpha+2-4\alpha\ln(\alpha)=0$, soit $4\alpha\ln(\alpha)=8\alpha+2$. Comme $\alpha>0$, on peut diviser par $4\alpha$ :

$$
\begin{aligned}
\ln(\alpha) &= \frac{8\alpha+2}{4\alpha} \\
&= \frac{4\alpha+1}{2\alpha}
\end{aligned}
$$

On en déduit :

$$
\begin{aligned}
f(\alpha) &= 5\alpha^2+2\alpha-2\alpha^2\ln(\alpha) \\
&= 5\alpha^2+2\alpha-2\alpha^2\times\frac{4\alpha+1}{2\alpha} \\
&= 5\alpha^2+2\alpha-\alpha(4\alpha+1) \\
&= 5\alpha^2+2\alpha-4\alpha^2-\alpha \\
&= \alpha^2+\alpha
\end{aligned}
$$

$$
\boxed{f(\alpha)=\alpha^2+\alpha}
$$

> [!METHODE]
> Technique classique : on ne connaît pas $\alpha$, mais on connaît une équation qu'il vérifie. On s'en sert pour éliminer le logarithme et obtenir une expression polynomiale de la valeur de l'extremum.

### Q35

*Question 5.b du sujet*

> [!INDICATION]
> Le maximum de $f$ est $f(\alpha)$. La fonction $x\mapsto x^2+x$ est monotone sur $]0\,;+\infty[$ : un encadrement de $\alpha$ se transmet.

> [!INDICATION]
> Contrôler l'amplitude obtenue avec l'encadrement de la question 4.a. Si elle dépasse $10^{-1}$, affiner l'encadrement de $\alpha$ d'un chiffre.

#### Solution

D'après les questions 4.b et 5.a, le maximum de $f$ sur $]0\,;+\infty[$ est $f(\alpha)=\alpha^2+\alpha$. La fonction $g:x\mapsto x^2+x$ est strictement croissante sur $]0\,;+\infty[$, car sa dérivée $2x+1$ y est strictement positive.

L'encadrement $7{,}87<\alpha<7{,}88$ donne seulement $69{,}80<f(\alpha)<69{,}98$, d'amplitude supérieure à $10^{-1}$. On affine l'encadrement de $\alpha$ à la calculatrice :

$$
\begin{array}{r|r|c}
x & f'(x)\,\text{(valeur approchée)} & \text{signe} \\
\hline
7{,}873 & 2{,}2\times 10^{-3} & + \\
7{,}874 & -2{,}1\times 10^{-3} & -
\end{array}
$$

Comme $f'$ est strictement décroissante sur $[e\,;+\infty[$ et s'annule en $\alpha$ :

$$
7{,}873<\alpha<7{,}874
$$

Par stricte croissance de $g$ sur $]0\,;+\infty[$ :

$$
g(7{,}873)<f(\alpha)<g(7{,}874)
$$

Or $g(7{,}873)=69{,}857\,129$ et $g(7{,}874)=69{,}873\,876$. D'où :

$$
69{,}857<f(\alpha)<69{,}874
$$

$$
\boxed{69{,}8<f(\alpha)<69{,}9}
$$

**Le maximum de $f$ est compris entre 69,8 et 69,9 : c'est un encadrement d'amplitude $10^{-1}$.**

> [!PIEGE]
> L'encadrement de la question 4.a donne pour $f(\alpha)$ un encadrement d'amplitude voisine de 0,17, qui ne répond pas à la question. Une variation de 0,01 sur $\alpha$ entraîne en effet une variation d'environ $(2\alpha+1)\times 0{,}01$ sur $\alpha^2+\alpha$, soit près de 0,17.

> [!METHODE]
> Pour transmettre un encadrement par une fonction, vérifier d'abord sa monotonie sur l'intervalle utile, puis arrondir la borne inférieure par défaut et la borne supérieure par excès.

## Bilan

**Méthodes à retenir.**

- Probabilités : lire chaque pourcentage (sur toute la population ou « parmi » un groupe), placer les conditionnelles au second niveau de l'arbre, retrouver un chemin manquant par les probabilités totales « à l'envers », inverser un conditionnement par la définition.
- Espérance d'un nombre de réalisations : le produit du nombre d'essais par la probabilité, par linéarité.
- Loi binomiale : identifier les deux paramètres ; une probabilité « au moins » se traite par l'événement contraire, avec la bonne borne.
- Suites : récurrence pour une inégalité, comparaison pour une limite infinie, suite auxiliaire traitée en partant du terme de rang $n+1$, sens de variation par la différence de deux termes consécutifs.
- Python : condition de boucle égale à la négation du critère d'arrêt, et ordre des affectations dicté par la relation de récurrence.
- Espace : vecteurs directeurs et normaux, produit scalaire pour l'orthogonalité, substitution de la représentation paramétrique dans l'équation d'un plan, angle par le cosinus.
- Fonctions : croissances comparées, factorisation par le terme dominant, convexité par le signe de la dérivée seconde, corollaire du théorème des valeurs intermédiaires sur un intervalle de monotonie, balayage, élimination du logarithme grâce à l'équation vérifiée par $\alpha$.

**Prérequis à revoir.** Formules de dérivation (produit, logarithme, exponentielle), propriétés algébriques du logarithme, équations cartésiennes de plans, calculs de normes, fonctions de répartition binomiale de la calculatrice.

**Questions transposables.** L'arbre à deux niveaux avec une probabilité totale connue revient très souvent. Si $a\ne 1$, on peut ramener la récurrence $u_{n+1}=au_n+bn+c$ à une suite géométrique en retranchant à $u_n$ une expression affine du rang. Les positions relatives de droites et de plans forment le cœur des QCM d'espace. Enfin, l'expression d'un extremum en éliminant le logarithme grâce à l'équation de la dérivée est un classique des sujets d'analyse.

**Points de vigilance propres à ce sujet.** La quatrième proposition de la question 3 du QCM porte par erreur la lettre c. La question 5.b de l'exercice 4 demande d'affiner l'encadrement de $\alpha$ obtenu en 4.a pour atteindre l'amplitude $10^{-1}$.
