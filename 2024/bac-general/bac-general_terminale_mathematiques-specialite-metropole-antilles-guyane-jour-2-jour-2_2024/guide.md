# Bac général Terminale — Mathématiques (spécialité) — Métropole, Antilles-Guyane jour 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/59f2afe57da9deffe6db383c1ac450614f84decd#diff-3bf6b6741fca5651bf94afa9eff8d3f5d3dce2e33c642b603af6c838413888e0) |

## Présentation du sujet

**Nature de l'épreuve.** Épreuve écrite de spécialité mathématiques du baccalauréat général, session 2024, jour 2 (sujet 24-MATJ2ME2, Métropole et Antilles-Guyane). Durée : quatre heures. La calculatrice en mode examen est autorisée ; elle sert aux exercices 1 et 2 et à l'encadrement de l'exercice 3. Les quatre exercices sont obligatoires et indépendants, notés 5, 5, 6 et 4 points.

**Ce que fait chaque exercice.**

- **Exercice 1 — Probabilités (5 points).** Une enquête sur le ressenti des étudiants après un examen. On construit un arbre pondéré, on retrouve la proportion de réussite par la formule des probabilités totales, puis on inverse le conditionnement (questions 1 à 3). La note est ensuite modélisée par une loi binomiale (seuil de récompense, question 4). Enfin, on étudie la somme et la moyenne de dix notes indépendantes jusqu'à l'inégalité de Bienaymé-Tchebychev (questions 5 et 6).
- **Exercice 2 — Suites et équation différentielle (5 points).** Le taux de chlore d'une piscine. Partie A : suite arithmético-géométrique, récurrence, convergence monotone, limite, algorithme de seuil en Python et interprétation. Partie B : modèle continu par une équation différentielle $y'=ay+b$, limite et choix des paramètres.
- **Exercice 3 — Logarithme et optimisation (6 points).** Partie A : lectures graphiques (image, nombre dérivé, convexité, solution d'une équation). Partie B : étude complète de $f(x)=x^2+2x-1+\ln(x+2)$. Partie C : distance minimale entre un point et la courbe d'un logarithme, puis perpendicularité au point optimal.
- **Exercice 4 — Géométrie dans l'espace (4 points).** Quatre affirmations à justifier : plan passant par trois points, coplanarité, intersection de deux droites, projeté orthogonal.

**Notions du programme mobilisées.** Probabilités conditionnelles et probabilités totales ; loi binomiale ; espérance et variance d'une somme de variables aléatoires indépendantes ; moyenne d'un échantillon ; inégalité de Bienaymé-Tchebychev ; raisonnement par récurrence ; théorème de convergence monotone ; algorithmique en Python ; équations différentielles $y'=ay+b$ ; fonction logarithme népérien ; convexité et point d'inflexion ; corollaire du théorème des valeurs intermédiaires ; géométrie repérée dans l'espace.

**Difficulté.** Sujet classique, sans difficulté théorique majeure, mais long : 36 réponses sont attendues. Les points délicats sont le seuil de la question 4 de l'exercice 1, le maniement de l'inégalité de Bienaymé-Tchebychev, l'arrondi de $\alpha$ à $10^{-2}$ et la simplification finale de la partie C de l'exercice 3.

**Questions à ne pas laisser passer.** Exercice 1 : questions 1 à 3, 5 et 6.b. Exercice 2 : questions A1, A2, A4 et toute la partie B. Exercice 3 : partie A, questions B1 à B5, C1 et C3.a. Exercice 4 : les quatre affirmations, qui reposent sur des calculs de coordonnées.

**Gestion du temps.** Environ 55 minutes pour chacun des exercices 1 et 2, 75 minutes pour l'exercice 3, 40 minutes pour l'exercice 4 et 15 minutes de relecture. Une question bloquante se contourne : l'énoncé donne de nombreux résultats intermédiaires ($x=0{,}9$, l'expression de $f'(x)$, celle de $h'(x)$, l'équation du plan $(ABC)$).

**Lecture du graphique de l'exercice 3.** Un carreau vaut $0{,}2$ en abscisse et $0{,}5$ en ordonnée.

**Mode d'emploi.** Chercher chaque question seul ; en cas de blocage, lire la première indication et réessayer ; passer à la suivante si nécessaire ; lire la solution en dernier.

## Exercice 1

L'exercice part d'un arbre pondéré (questions 1 à 3), passe à la loi binomiale (question 4), puis à la somme et à la moyenne de dix notes indépendantes (questions 5 et 6). La question 3 utilise la valeur de $x$ trouvée en 2.b, et la question 6 reprend les résultats de la question 5.

**Rappels de cours.**

- Pour $P(A)\neq 0$, la probabilité de $B$ sachant $A$ est $P_A(B)=\dfrac{P(A\cap B)}{P(A)}$. On en tire $P(A\cap B)=P(A)\times P_A(B)$.
- Dans un arbre pondéré, les probabilités des branches issues d'un même nœud ont pour somme 1. La probabilité d'un chemin est le produit des probabilités de ses branches.
- Formule des probabilités totales : si $A$ et $\overline{A}$ forment une partition, $P(B)=P(A\cap B)+P(\overline{A}\cap B)$.
- Si $X$ suit la loi binomiale $\mathcal{B}(n\,;p)$, alors $E(X)=np$ et $V(X)=np(1-p)$.
- L'espérance est linéaire : $E(X+Y)=E(X)+E(Y)$ et $E(aX)=aE(X)$.
- Si $X$ et $Y$ sont indépendantes, $V(X+Y)=V(X)+V(Y)$. Pour tout réel $a$, $V(aX)=a^2V(X)$.
- Inégalité de Bienaymé-Tchebychev : pour tout réel $\delta>0$, $P\big(\lvert X-E(X)\rvert\geqslant\delta\big)\leqslant\dfrac{V(X)}{\delta^2}$.

### Q1

> [!INDICATION]
> Pour chaque pourcentage de l'énoncé, se demander sur quelle population il est calculé : tous les étudiants interrogés, ou seulement une partie d'entre eux ?

> [!INDICATION]
> Une proportion calculée dans une sous-population (par exemple parmi les étudiants ayant échoué) est une probabilité conditionnelle.

#### Solution

La proportion de 91,7 % porte sur l'ensemble des étudiants interrogés : c'est une probabilité simple. Celle de 65 % porte sur les seuls étudiants ayant échoué : c'est une probabilité sachant $\overline{R}$. Donc :

$$
\boxed{P(Q)=0{,}917}
$$

$$
\boxed{P_{\overline{R}}(\overline{Q})=0{,}65}
$$

> [!PIEGE]
> $P_{\overline{R}}(\overline{Q})$ n'est pas $P(\overline{R}\cap\overline{Q})$ : 65 % est une proportion parmi les étudiants ayant échoué, pas parmi tous les étudiants.

### Q2.a

> [!INDICATION]
> Les deux données conditionnelles de l'énoncé se placent au second niveau de l'arbre ; les branches restantes se complètent par différence avec 1.

#### Solution

On a $P(R)=x$, donc $P(\overline{R})=1-x$.

Parmi les étudiants ayant réussi, 98 % ont répondu « oui » : $P_R(Q)=0{,}98$ et $P_R(\overline{Q})=0{,}02$.

Parmi les étudiants ayant échoué, 65 % ont répondu « non » : $P_{\overline{R}}(\overline{Q})=0{,}65$ et $P_{\overline{R}}(Q)=0{,}35$.

Arbre pondéré complété (chaque niveau de la liste est un niveau de l'arbre, suivi de la probabilité portée par la branche) :

- $R$ : $x$
  - $Q$ : $0{,}98$
  - $\overline{Q}$ : $0{,}02$
- $\overline{R}$ : $1-x$
  - $Q$ : $0{,}35$
  - $\overline{Q}$ : $0{,}65$

> [!METHODE]
> Au premier niveau d'un arbre figurent des probabilités simples ; au second, des probabilités conditionnelles sachant l'événement du nœud de départ. On complète chaque nœud par différence avec 1.

### Q2.b

> [!INDICATION]
> Calculer $P(Q)$ de deux manières : avec la donnée de l'énoncé, et avec l'arbre.

> [!INDICATION]
> Deux chemins mènent à $Q$, l'un par $R$, l'autre par $\overline{R}$ : formule des probabilités totales, puis équation du premier degré en $x$.

#### Solution

Les événements $R$ et $\overline{R}$ forment une partition de l'univers. D'après la formule des probabilités totales :

$$
\begin{aligned}
P(Q) &= P(R\cap Q)+P(\overline{R}\cap Q)\\
&= P(R)\times P_R(Q)+P(\overline{R})\times P_{\overline{R}}(Q)\\
&= 0{,}98x+0{,}35(1-x)\\
&= 0{,}63x+0{,}35
\end{aligned}
$$

Comme $P(Q)=0{,}917$, on obtient l'équation $0{,}63x+0{,}35=0{,}917$. Ainsi $0{,}63x=0{,}567$ et $x=\dfrac{0{,}567}{0{,}63}$, d'où :

$$
\boxed{x=0{,}9}
$$

Autrement dit, 90 % des étudiants ont réussi l'examen.

> [!METHODE]
> Quand une probabilité du premier niveau est inconnue, on l'appelle $x$, on exprime une probabilité connue par les probabilités totales et on résout l'équation obtenue.

### Q3

> [!INDICATION]
> L'information connue est « l'étudiant a répondu oui » : c'est l'événement par lequel on conditionne.

> [!INDICATION]
> Appliquer la définition de la probabilité conditionnelle ; le numérateur est la probabilité d'un chemin de l'arbre, le dénominateur est connu.

#### Solution

On cherche $P_Q(R)$, avec $P(Q)\neq 0$ :

$$
\begin{aligned}
P_Q(R) &= \frac{P(R\cap Q)}{P(Q)}\\
&= \frac{0{,}9\times 0{,}98}{0{,}917}\\
&= \frac{0{,}882}{0{,}917}
\end{aligned}
$$

$$
\boxed{P_Q(R)\approx 0{,}962}
$$

**Sachant que l'étudiant a répondu « oui », la probabilité qu'il ait réussi l'examen est d'environ 0,962.**

> [!PIEGE]
> Ne pas confondre $P_Q(R)$, demandée ici, avec $P_R(Q)=0{,}98$ lue sur l'arbre. L'arbre suit l'ordre « résultat puis réponse », la question demande le conditionnement inverse.

> [!METHODE]
> Inverser un conditionnement : $P_Q(R)=\dfrac{P(R)\times P_R(Q)}{P(Q)}$, numérateur lu sur l'arbre, dénominateur obtenu par les probabilités totales.

### Q4

> [!INDICATION]
> Récompenser « à partir de la note $k$ », c'est récompenser les étudiants dont la note est supérieure ou égale à $k$. Quelle probabilité donne la proportion de ces étudiants ?

> [!INDICATION]
> La calculatrice donne des probabilités cumulées $P(N\leqslant k)$ : passer à l'événement contraire en faisant attention au rang $k-1$.

> [!INDICATION]
> Tester les valeurs de $k$ voisines de l'espérance de $N$.

#### Solution

Si la directrice récompense les étudiants ayant obtenu au moins la note $k$, la proportion d'étudiants récompensés est $P(N\geqslant k)$. Cette probabilité diminue quand $k$ augmente. On compare les probabilités obtenues à $0{,}65$.

La variable $N$ prend des valeurs entières, donc :

$$
P(N\geqslant k)=1-P(N\leqslant k-1)
$$

Avec la fonction de répartition de la loi binomiale $\mathcal{B}(20\,;0{,}615)$, on obtient à la calculatrice les probabilités suivantes, arrondies à $10^{-3}$.

$$
\begin{array}{c|ccc}
k & 11 & 12 & 13\\
\hline
P(N\leqslant k-1) & 0{,}203 & 0{,}351 & 0{,}529\\
P(N\geqslant k) & 0{,}797 & 0{,}649 & 0{,}471
\end{array}
$$

Aucun seuil entier ne donne exactement 65 %. Avec le seuil 12, environ 64,9 % des étudiants sont récompensés, soit 65 % en arrondissant à l'unité. Le seuil 11 en récompenserait près de 80 %, le seuil 13 environ 47 %.

**La directrice doit attribuer les récompenses à partir de la note 12.**

Remarque : $0{,}649$ est légèrement inférieur à $0{,}65$. La question se lit « environ 65 % », et 12 est le seul seuil qui s'en approche ; une lecture « au moins 65 % » prise à la lettre conduirait au seuil 11, qui récompense près de 80 % des étudiants.

> [!PIEGE]
> Pour une variable à valeurs entières, $P(N\geqslant k)=1-P(N\leqslant k-1)$, et non $1-P(N\leqslant k)$. Cette seconde formule donne $P(N\geqslant k+1)$ et décale le seuil d'une unité.

> [!METHODE]
> Sur calculatrice, la fonction de répartition binomiale donne $P(N\leqslant k)$. Un tableau de valeurs de $k\mapsto 1-P(N\leqslant k-1)$ fait apparaître le seuil d'un coup d'œil.

### Q5

> [!INDICATION]
> Commencer par l'espérance et la variance d'une seule note $N_i$, de loi binomiale.

> [!INDICATION]
> L'espérance d'une somme est toujours la somme des espérances ; pour la variance, il faut une hypothèse que l'énoncé fournit.

#### Solution

Chaque $N_i$ suit la loi binomiale $\mathcal{B}(20\,;0{,}615)$, donc :

$$
\begin{aligned}
E(N_i) &= 20\times 0{,}615\\
&= 12{,}3
\end{aligned}
$$

$$
\begin{aligned}
V(N_i) &= 20\times 0{,}615\times(1-0{,}615)\\
&= 4{,}7355
\end{aligned}
$$

Par linéarité de l'espérance :

$$
\begin{aligned}
E(S) &= E(N_1)+E(N_2)+\dots+E(N_{10})\\
&= 10\times 12{,}3
\end{aligned}
$$

$$
\boxed{E(S)=123}
$$

Les variables $N_1,\dots,N_{10}$ étant indépendantes, la variance de leur somme est la somme de leurs variances :

$$
\begin{aligned}
V(S) &= V(N_1)+V(N_2)+\dots+V(N_{10})\\
&= 10\times 4{,}7355
\end{aligned}
$$

$$
\boxed{V(S)=47{,}355}
$$

> [!PIEGE]
> Ne pas écrire $V(S)=10^2\,V(N_1)$ : ce serait la variance de $10N_1$, c'est-à-dire dix fois la même note, et non celle de la somme de dix notes indépendantes.

### Q6.a

> [!INDICATION]
> Écrire $M$ à l'aide des dix notes et reconnaître une formule de statistique bien connue.

#### Solution

La variable $M$ est la somme des notes des dix étudiants, divisée par 10 :

$$
M=\frac{N_1+N_2+\dots+N_{10}}{10}
$$

**$M$ modélise la moyenne des notes obtenues à l'examen par les dix étudiants interrogés.**

### Q6.b

> [!INDICATION]
> Utiliser les règles $E(aX)=aE(X)$ et $V(aX)=a^2V(X)$ avec $a=\dfrac{1}{10}$.

#### Solution

Avec $a=\dfrac{1}{10}$ :

$$
\begin{aligned}
E(M) &= \frac{E(S)}{10}\\
&= \frac{123}{10}\\
&= 12{,}3
\end{aligned}
$$

$$
\begin{aligned}
V(M) &= \frac{V(S)}{10^2}\\
&= \frac{47{,}355}{100}\\
&= 0{,}47355
\end{aligned}
$$

On a bien $E(M)=12{,}3$ et $V(M)=0{,}47355$.

> [!PIEGE]
> La variance est quadratique : diviser $S$ par 10 divise la variance par 100, pas par 10.

> [!METHODE]
> Moyenne d'un échantillon de taille $n$ : elle a la même espérance que chaque variable et une variance divisée par $n$. Contrôle : $\dfrac{4{,}7355}{10}=0{,}47355$.

### Q6.c

> [!INDICATION]
> Repérer le centre et la demi-largeur de l'intervalle $]10{,}3\,;14{,}3[$. Le centre est-il une valeur déjà calculée ?

> [!INDICATION]
> Écrire l'événement « $10{,}3<M<14{,}3$ » avec une valeur absolue, puis appliquer l'inégalité de Bienaymé-Tchebychev à l'événement contraire.

#### Solution

Inégalité de Bienaymé-Tchebychev : pour toute variable aléatoire $X$ admettant une espérance et une variance, et pour tout réel $\delta>0$,

$$
P\big(\lvert X-E(X)\rvert\geqslant\delta\big)\leqslant\frac{V(X)}{\delta^2}
$$

Les nombres $10{,}3$ et $14{,}3$ sont à égale distance $2$ de $E(M)=12{,}3$.

Pour tout réel $m$, l'encadrement strict $10{,}3<m<14{,}3$ équivaut à $\lvert m-12{,}3\rvert<2$.

L'événement « $10{,}3<M<14{,}3$ » est donc l'événement contraire de « $\lvert M-12{,}3\rvert\geqslant 2$ ». En appliquant l'inégalité à $M$ avec $\delta=2$ :

$$
P\big(\lvert M-12{,}3\rvert\geqslant 2\big)\leqslant\frac{0{,}47355}{2^2}
$$

Or $\dfrac{0{,}47355}{4}=0{,}1183875$. Par passage à l'événement contraire :

$$
\begin{aligned}
P(10{,}3<M<14{,}3) &= 1-P\big(\lvert M-12{,}3\rvert\geqslant 2\big)\\
&\geqslant 1-0{,}1183875\\
&= 0{,}8816125
\end{aligned}
$$

**La probabilité que la moyenne des notes de dix étudiants soit strictement comprise entre 10,3 et 14,3 est supérieure ou égale à 0,88, donc à 0,8 : l'affirmation est justifiée.**

> [!PIEGE]
> L'inégalité majore la probabilité de s'écarter de l'espérance ; pour minorer celle d'en rester proche, il faut passer au contraire. Le contraire de $\lvert M-12{,}3\rvert\geqslant 2$ est $\lvert M-12{,}3\rvert<2$, avec une inégalité stricte : c'est bien « strictement comprise ».

> [!JURY]
> Exigence générale de rédaction : citer l'inégalité utilisée, la variable à laquelle on l'applique et la valeur de $\delta$ choisie, puis conclure par une phrase qui répond à l'affirmation de l'énoncé.

## Exercice 2 — Partie A : étude d'un modèle discret

Le taux de chlore suit une suite arithmético-géométrique. La partie enchaîne une récurrence (monotonie et majoration), le théorème de convergence monotone, l'interprétation de la limite, puis un algorithme de seuil.

**Rappels de cours.**

- Récurrence : on énonce une propriété $\mathcal{P}(n)$, on prouve $\mathcal{P}(0)$ (initialisation), puis que $\mathcal{P}(n)$ entraîne $\mathcal{P}(n+1)$ pour tout $n$ (hérédité), et l'on conclut.
- Théorème de convergence monotone : toute suite croissante et majorée converge ; toute suite décroissante et minorée converge.
- Si $u_{n+1}=g(u_n)$, si $(u_n)$ converge vers $\ell$ et si $g$ est continue en $\ell$, alors $g(\ell)=\ell$.
- Pour $u_{n+1}=au_n+b$ avec $a\neq 1$, la suite $(u_n-\ell)$, où $\ell=\dfrac{b}{1-a}$, est géométrique de raison $a$.
- Si $0<q<1$, alors $q^n$ tend vers $0$.
- Algorithme de seuil : la boucle `while` tourne tant que la condition d'arrêt n'est pas atteinte ; sa condition est la négation de celle que l'on cherche.

### Q1

> [!INDICATION]
> Le taux est une masse divisée par un volume : exprimer la masse en milligrammes et le volume en litres.

#### Solution

La piscine contient $50\ \text{m}^3$ d'eau, soit $50\,000$ L. On ajoute $15$ g de chlore, soit $15\,000$ mg, qui se répartissent uniformément. Le taux augmente donc de :

$$
\frac{15\,000\ \text{mg}}{50\,000\ \text{L}}=0{,}3\ \text{mg}\cdot\text{L}^{-1}
$$

**L'ajout quotidien de 15 g de chlore fait augmenter le taux de $0{,}3\ \text{mg}\cdot\text{L}^{-1}$.**

### Q2.a

> [!INDICATION]
> Rédiger une récurrence en trois étapes, avec la propriété $\mathcal{P}(n)$ écrite explicitement. L'initialisation demande de calculer $v_1$.

> [!INDICATION]
> Pour l'hérédité, appliquer aux deux inégalités de l'hypothèse les opérations qui font passer d'un terme au suivant : multiplier par $0{,}92$, puis ajouter $0{,}3$.

#### Solution

Pour tout entier naturel $n$, on note $\mathcal{P}(n)$ la propriété : « $v_n\leqslant v_{n+1}\leqslant 4$ ».

**Initialisation.** On a $v_0=0{,}7$ et $v_1=0{,}92\times 0{,}7+0{,}3$, soit $v_1=0{,}944$. Comme $0{,}7\leqslant 0{,}944\leqslant 4$, la propriété $\mathcal{P}(0)$ est vraie.

**Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ soit vraie : $v_n\leqslant v_{n+1}\leqslant 4$. Multiplier par le réel positif $0{,}92$ puis ajouter $0{,}3$ conserve l'ordre. De $v_n\leqslant v_{n+1}$, on déduit :

$$
0{,}92v_n+0{,}3\leqslant 0{,}92v_{n+1}+0{,}3
$$

c'est-à-dire $v_{n+1}\leqslant v_{n+2}$. De même, de $v_{n+1}\leqslant 4$, on déduit :

$$
0{,}92v_{n+1}+0{,}3\leqslant 0{,}92\times 4+0{,}3
$$

c'est-à-dire $v_{n+2}\leqslant 3{,}98$, donc $v_{n+2}\leqslant 4$. Ainsi $v_{n+1}\leqslant v_{n+2}\leqslant 4$ : la propriété $\mathcal{P}(n+1)$ est vraie.

**Conclusion.** La propriété est vraie au rang $0$ et elle est héréditaire. **Par récurrence, pour tout entier naturel $n$, $v_n\leqslant v_{n+1}\leqslant 4$.**

> [!METHODE]
> La fonction $g:x\mapsto 0{,}92x+0{,}3$ est croissante : l'appliquer aux deux membres d'une inégalité conserve l'ordre. C'est le ressort de toute récurrence du type $u_n\leqslant u_{n+1}\leqslant M$ pour $u_{n+1}=g(u_n)$ avec $g$ croissante.

> [!PIEGE]
> La propriété contient deux inégalités : il faut transmettre les deux dans l'hérédité, y compris le majorant 4.

> [!JURY]
> Exigence générale de rédaction : la propriété est énoncée, l'hérédité part de l'hypothèse « $\mathcal{P}(n)$ vraie pour un entier $n$ fixé », et la conclusion invoque explicitement le principe de récurrence.

### Q2.b

> [!INDICATION]
> Que dit la question précédente sur le sens de variation de la suite, et sur un majorant ?

> [!INDICATION]
> Pour la limite, utiliser la continuité de la fonction affine $g$ et passer à la limite dans $v_{n+1}=g(v_n)$.

#### Solution

D'après la question 2.a, pour tout entier naturel $n$, $v_n\leqslant v_{n+1}$ : la suite $(v_n)$ est croissante. Elle est de plus majorée par $4$. D'après le théorème de convergence monotone, **la suite $(v_n)$ converge** vers un réel $\ell$.

La fonction $g:x\mapsto 0{,}92x+0{,}3$ est continue sur $\mathbb{R}$ et $v_{n+1}=g(v_n)$ pour tout $n$. En passant à la limite dans cette relation, on obtient $\ell=g(\ell)$ :

$$
\ell=0{,}92\ell+0{,}3
$$

Donc $0{,}08\ell=0{,}3$, puis $\ell=\dfrac{0{,}3}{0{,}08}$ :

$$
\boxed{\lim_{n\to+\infty}v_n=3{,}75}
$$

> [!PIEGE]
> Être majorée par 4 ne signifie pas tendre vers 4 : un majorant n'est pas forcément la limite. Ici la limite vaut 3,75.

> [!METHODE]
> Contrôle par une suite auxiliaire : on pose $w_n=v_n-3{,}75$.
> On vérifie que $w_{n+1}=0{,}92w_n$ : la suite $(w_n)$ est géométrique de raison $0{,}92$ et de premier terme $w_0=-3{,}05$.
> Donc $v_n=3{,}75-3{,}05\times 0{,}92^n$, qui tend vers $3{,}75$ car $0<0{,}92<1$.

### Q3

> [!INDICATION]
> Situer la limite par rapport à l'intervalle préconisé $[1\,;3]$.

> [!INDICATION]
> Pour passer de la limite aux termes de la suite, utiliser la définition : tout intervalle ouvert contenant la limite contient tous les termes à partir d'un certain rang.

#### Solution

La suite $(v_n)$ converge vers $3{,}75$, valeur extérieure à l'intervalle préconisé $[1\,;3]$.

L'intervalle ouvert $]3\,;4[$ contient $3{,}75$. Par définition de la limite, il contient tous les termes de la suite à partir d'un certain rang : à partir de ce rang, $v_n>3$.

**À long terme, le taux de chlore dépasse $3\ \text{mg}\cdot\text{L}^{-1}$ : il n'est pas conforme à la préconisation des piscinistes.**

> [!PIEGE]
> La limite strictement supérieure à 3 garantit que les termes finissent par dépasser 3. La croissance assure qu'une fois le seuil franchi, le taux reste au-dessus.

### Q4

> [!INDICATION]
> La boucle doit tourner tant que le seuil n'est pas dépassé : sa condition est la négation de « $v_n>s$ ».

> [!INDICATION]
> Dans la boucle, deux mises à jour : le rang, puis le terme suivant de la suite.

#### Solution

```python
def alerte_chlore(s):
    n = 0
    v = 0.7
    while v <= s:
        n = n + 1
        v = 0.92*v + 0.3
    return n
```

En calcul exact, la boucle se poursuit tant que $v_n\leqslant s$. À chaque passage, on augmente le rang de 1 et on calcule le terme suivant. Elle s'arrête au premier rang $n$ tel que $v_n>s$, que la fonction renvoie.

Ce rang existe lorsque $s<3{,}75$, limite de la suite. Si $s\geqslant 3{,}75$, la boucle ne s'arrête pas : la suite croissante $(v_n)$ reste inférieure ou égale à sa limite.

En Python, les arrondis peuvent modifier le résultat du test si le seuil est très proche d'un terme.

> [!PIEGE]
> Écrire `while v > s` est l'erreur classique : pour $s\geqslant 0{,}7$, la boucle ne tourne jamais et la fonction renvoie 0. La condition de poursuite est le contraire de la condition d'arrêt.

> [!METHODE]
> Pour vérifier un algorithme de seuil, dérouler les premiers tours à la main ($n=0$ et $v=0{,}7$, puis $n=1$ et $v=0{,}944$) et contrôler qu'au début et à la fin de chaque tour la variable `v` contient bien $v_n$ pour la valeur courante de `n`.

### Q5

> [!INDICATION]
> La fonction renvoie le premier rang où la suite dépasse 3 : utiliser le tableau de valeurs de la suite, ou son expression explicite.

> [!INDICATION]
> Pour interpréter, traduire le rang en date : $v_n$ est le taux $n$ jours après le mercredi 19 juin.

#### Solution

L'instruction `alerte_chlore(3)` renvoie le plus petit entier $n$ tel que $v_n>3$ ; il existe car $3<3{,}75$. Le tableau de valeurs de la calculatrice donne :

$$
v_{16}\approx 2{,}947
$$

$$
v_{17}\approx 3{,}011
$$

La suite étant croissante, $v_n\leqslant v_{16}<3$ pour tout $n\leqslant 16$, et $v_{17}>3$.

**L'instruction `alerte_chlore(3)` renvoie $17$.**

Interprétation : 17 jours après le mercredi 19 juin, c'est-à-dire le samedi 6 juillet, le taux de chlore dépasse pour la première fois $3\ \text{mg}\cdot\text{L}^{-1}$, borne haute de la préconisation. La suite étant croissante, il reste ensuite au-dessus : le protocole d'ajout quotidien de 15 g conduit à un excès de chlore à partir de cette date.

> [!METHODE]
> Sans tableau de valeurs, on résout $v_n>3$ avec l'expression explicite : $3{,}05\times 0{,}92^n<0{,}75$.
> En appliquant le logarithme, $n\ln(0{,}92)<\ln\left(\dfrac{0{,}75}{3{,}05}\right)$, puis $n>\dfrac{\ln(0{,}75/3{,}05)}{\ln(0{,}92)}\approx 16{,}8$.
> Le sens de l'inégalité change car $\ln(0{,}92)<0$ ; le premier entier convenable est 17.

> [!PIEGE]
> 17 est un nombre de jours après le 19 juin, pas une date : juin compte 30 jours, d'où le 6 juillet.

## Exercice 2 — Partie B : étude d'un modèle continu

Modèle continu : une équation différentielle linéaire du premier ordre à coefficients constants. Il faut connaître la forme des solutions de $y'=ay+b$, puis exploiter une condition initiale et un comportement à long terme.

**Rappels de cours.**

- Les solutions de $y'=ay$ sont les fonctions $x\mapsto C\mathrm{e}^{ax}$, avec $C$ réel.
- Pour $a\neq 0$, la fonction constante $x\mapsto -\dfrac{b}{a}$ est solution de $y'=ay+b$. Les solutions de $y'=ay+b$ sont les fonctions $x\mapsto C\mathrm{e}^{ax}-\dfrac{b}{a}$.
- $\lim_{X\to-\infty}\mathrm{e}^{X}=0$ ; donc, pour $a<0$, $\mathrm{e}^{ax}$ tend vers $0$ quand $x$ tend vers $+\infty$.

### Q1

> [!INDICATION]
> Reconnaître une équation du type $y'=ay+b$ et identifier $a$ et $b$ (qui dépend de $q$).

> [!INDICATION]
> Chercher une solution constante, puis lui ajouter les solutions de l'équation homogène.

#### Solution

L'équation $(E)$ est du type $y'=ay+b$, avec $a=-0{,}08$ non nul. Ici $b=\dfrac{q}{50}$.

*Solution particulière constante.* Une fonction constante égale à $k$ a une dérivée nulle. Elle est solution de $(E)$ si et seulement si $0=-0{,}08k+\dfrac{q}{50}$, c'est-à-dire :

$$
\begin{aligned}
k &= \frac{q}{50\times 0{,}08}\\
&= \frac{q}{4}
\end{aligned}
$$

*Solutions de $(E)$.* Les solutions de l'équation homogène $y'=-0{,}08y$ sont les fonctions $x\mapsto C\mathrm{e}^{-0{,}08x}$, avec $C$ réel. Les solutions de $(E)$ s'obtiennent en leur ajoutant la solution particulière constante.

La fonction $f$ étant solution de $(E)$, il existe un réel $C$ tel que, pour tout $x$ positif :

$$
\boxed{f(x)=C\mathrm{e}^{-0{,}08x}+\frac{q}{4}}
$$

> [!PIEGE]
> La solution particulière constante vaut $-\dfrac{b}{a}$, et non $\dfrac{b}{a}$. Avec $a<0$ et $b>0$, elle est positive : la vérifier en la remplaçant dans l'équation.

### Q2.a

> [!INDICATION]
> Le signe du coefficient de $x$ dans l'exponentielle décide de sa limite en $+\infty$.

#### Solution

Comme $-0{,}08<0$, on a $\lim_{x\to+\infty}(-0{,}08x)=-\infty$. Puisque $\lim_{X\to-\infty}\mathrm{e}^{X}=0$, par composition :

$$
\lim_{x\to+\infty}\mathrm{e}^{-0{,}08x}=0
$$

Par produit par la constante $C$, puis par somme :

$$
\boxed{\lim_{x\to+\infty}f(x)=\frac{q}{4}}
$$

### Q2.b

> [!INDICATION]
> Traduire chacune des deux conditions par une équation portant sur $C$ et $q$.

> [!INDICATION]
> La condition « à long terme » ne fait intervenir que $q$ : commencer par elle.

#### Solution

Le mercredi 19 juin correspond à $x=0$. Comme $\mathrm{e}^0=1$, la condition $f(0)=0{,}7$ s'écrit :

$$
C+\frac{q}{4}=0{,}7
$$

Le taux se stabilise à long terme autour de $2\ \text{mg}\cdot\text{L}^{-1}$ lorsque la limite de $f$ en $+\infty$ vaut $2$. D'après la question 2.a, cette condition s'écrit :

$$
\frac{q}{4}=2
$$

On obtient $q=8$, puis $C=0{,}7-2$ :

$$
\boxed{C=-1{,}3}
$$

$$
\boxed{q=8}
$$

**Il faut ajouter 8 g de chlore par jour ; le taux est alors modélisé par $f(x)=2-1{,}3\,\mathrm{e}^{-0{,}08x}$.**

> [!METHODE]
> Condition initiale : valeur en $0$. Comportement à long terme : limite en $+\infty$. Deux conditions pour deux inconnues.

Remarque de cohérence : avec l'ajout de la partie A ($q=15$), le modèle continu tend vers $\dfrac{15}{4}=3{,}75$, la même limite que la suite $(v_n)$. Les deux modèles s'accordent : 15 g par jour, c'est trop.

## Exercice 3 — Partie A : exploitation du graphique

Cette partie se traite uniquement par lecture du graphique (un carreau vaut $0{,}2$ en abscisse et $0{,}5$ en ordonnée). Les réponses seront confirmées par le calcul dans la partie B.

**Rappels de cours.**

- Le nombre dérivé $f'(a)$ est le coefficient directeur de la tangente à la courbe au point d'abscisse $a$. Si $x_A\neq x_B$, le coefficient directeur de la droite $(AB)$ est $\dfrac{y_B-y_A}{x_B-x_A}$.
- Une fonction dérivable est convexe sur un intervalle si et seulement si sa courbe y est au-dessus de chacune de ses tangentes, si et seulement si $f'$ y est croissante. Si $f$ est deux fois dérivable, cela équivaut à $f''\geqslant 0$.
- Un point d'inflexion est un point où la courbe traverse sa tangente ; la convexité y change. Si $f''$ s'annule en changeant de signe en $a$, la courbe admet un point d'inflexion d'abscisse $a$.

### Q1

> [!INDICATION]
> $f(-1)$ est une ordonnée lue sur la courbe ; $f'(-1)$ est le coefficient directeur de la tangente $T$.

> [!INDICATION]
> La droite $T$ passe par deux points dont on connaît les coordonnées.

#### Solution

Sur le graphique, un carreau vaut $0{,}2$ en abscisse et $0{,}5$ en ordonnée. Le point $B$, d'abscisse $-1$, a pour ordonnée $-2$ :

$$
\boxed{f(-1)=-2}
$$

Le nombre $f'(-1)$ est le coefficient directeur de la tangente $T$ en $B$. Cette droite passe par $A(0\,;-1)$ et $B(-1\,;-2)$ :

$$
\begin{aligned}
f'(-1) &= \frac{y_A-y_B}{x_A-x_B}\\
&= \frac{-1-(-2)}{0-(-1)}
\end{aligned}
$$

$$
\boxed{f'(-1)=1}
$$

On lit d'ailleurs que $T$ coupe l'axe des abscisses au point d'abscisse $1$, ce qui confirme la pente $1$.

> [!PIEGE]
> Le repère n'est pas orthonormé (0,2 par carreau horizontalement, 0,5 verticalement) : compter les carreaux sans tenir compte des unités fausse la pente.

### Q2

> [!INDICATION]
> Rappeler la position d'une courbe convexe par rapport à ses tangentes.

> [!INDICATION]
> Observer la position de la courbe par rapport à la tangente $T$ tout à gauche de la figure.

#### Solution

Si une fonction est convexe sur un intervalle, sa courbe est située au-dessus de chacune de ses tangentes sur cet intervalle.

Or, sur le graphique, la courbe passe sous sa tangente $T$ à l'extrême gauche de la figure, pour des abscisses comprises entre $-2$ et environ $-1{,}7$.

**La courbe $\mathcal{C}_f$ n'est donc pas convexe sur $]-2\,;+\infty[$.** Elle paraît concave près de $-2$, puis convexe, ce que confirme la partie B (question 6).

> [!PIEGE]
> Pour montrer qu'une fonction n'est pas convexe, un contre-exemple suffit : une tangente sous laquelle la courbe passe quelque part. Pour montrer qu'elle est convexe, il faudrait le vérifier pour toutes les tangentes, d'où l'étude de $f''$ en partie B.

### Q3

> [!INDICATION]
> Les solutions de $f(x)=0$ sont les abscisses des points d'intersection de la courbe avec l'axe des abscisses.

#### Solution

Sur le graphique, la courbe $\mathcal{C}_f$ ne coupe l'axe des abscisses qu'en un seul point, entre les graduations $0$ et $0{,}2$.

On conjecture que l'équation $f(x)=0$ admet **une unique solution**, dont une valeur arrondie à $10^{-1}$ près est :

$$
\boxed{x\approx 0{,}1}
$$

> [!METHODE]
> Une lecture graphique se présente comme une conjecture, avec une précision cohérente avec le graphique ; la partie B la démontre (question 4) et l'affine.

## Exercice 3 — Partie B : étude de la fonction $f$

Étude classique d'une fonction comportant un logarithme : limite et asymptote, dérivée, variations, existence et unicité d'une solution, signe, puis convexité.

**Rappels de cours.**

- $\lim_{X\to 0^+}\ln X=-\infty$ et $\lim_{X\to+\infty}\ln X=+\infty$.
- Si $u$ est dérivable et strictement positive, $\ln(u)$ est dérivable et $(\ln u)'=\dfrac{u'}{u}$. De plus $\left(\dfrac{1}{u}\right)'=-\dfrac{u'}{u^2}$.
- Un trinôme $ax^2+bx+c$ de discriminant négatif garde le signe de $a$ ; de discriminant positif, il est du signe de $a$ à l'extérieur des racines et du signe contraire entre elles.
- D'après le corollaire du théorème des valeurs intermédiaires, une fonction continue et strictement monotone sur un intervalle prend une fois et une seule toute valeur strictement comprise entre ses limites aux bornes. Elle atteint la valeur limite à une borne si et seulement si cette borne appartient à l'intervalle.
- Une limite infinie en un réel $a$ donne une asymptote verticale d'équation $x=a$.

### Q1

> [!INDICATION]
> Séparer la partie polynomiale, qui a une limite finie en $-2$, et le logarithme.

> [!INDICATION]
> Pour $\ln(x+2)$, composer : vers quoi tend $x+2$, et quelle est la limite de $\ln$ en ce point ?

#### Solution

On a $\lim_{x\to-2}\left(x^2+2x-1\right)=-1$, car $(-2)^2+2\times(-2)-1=-1$.

Lorsque $x$ tend vers $-2$ en restant dans l'intervalle, la quantité $x+2$ tend vers zéro par valeurs positives. Comme $\lim_{X\to 0^+}\ln X=-\infty$, par composition :

$$
\lim_{x\to-2^+}\ln(x+2)=-\infty
$$

Par somme :

$$
\boxed{\lim_{x\to-2^+}f(x)=-\infty}
$$

**Interprétation graphique : la droite d'équation $x=-2$ est asymptote verticale à la courbe $\mathcal{C}_f$.**

> [!METHODE]
> Limite infinie quand $x$ tend vers un réel $a$ : asymptote verticale $x=a$.
> Limite finie $\ell$ en $+\infty$ ou $-\infty$ : asymptote horizontale $y=\ell$.

### Q2

> [!INDICATION]
> Dériver terme à terme, avec $(\ln u)'=\dfrac{u'}{u}$.

> [!INDICATION]
> Réduire au même dénominateur $x+2$, puis développer le numérateur.

#### Solution

La fonction $u:x\mapsto x+2$ est dérivable et strictement positive sur $]-2\,;+\infty[$. Donc $\ln(u)$ y est dérivable, de dérivée $\dfrac{u'}{u}$. Par somme, $f$ est dérivable sur cet intervalle et, pour tout $x>-2$ :

$$
f'(x)=2x+2+\frac{1}{x+2}
$$

En réduisant au même dénominateur :

$$
\begin{aligned}
f'(x) &= \frac{(2x+2)(x+2)+1}{x+2}\\
&= \frac{2x^2+4x+2x+4+1}{x+2}\\
&= \frac{2x^2+6x+5}{x+2}
\end{aligned}
$$

**Pour tout $x>-2$, $f'(x)=\dfrac{2x^2+6x+5}{x+2}$.**

### Q3

> [!INDICATION]
> Sur l'intervalle d'étude, le dénominateur a un signe constant.

> [!INDICATION]
> Le numérateur est un trinôme du second degré : calculer son discriminant.

#### Solution

Pour $x>-2$, on a $x+2>0$ : $f'(x)$ est du signe du trinôme $2x^2+6x+5$, de discriminant :

$$
\begin{aligned}
\Delta &= 6^2-4\times 2\times 5\\
&= -4
\end{aligned}
$$

Comme $\Delta<0$, le trinôme ne s'annule pas et garde le signe de son coefficient dominant $2$, strictement positif. Ainsi $f'(x)>0$ pour tout $x>-2$.

**La fonction $f$ est strictement croissante sur $]-2\,;+\infty[$.**

Avec la limite obtenue à la question 1 et la limite admise en $+\infty$, le tableau de variations complet est :

$$
\begin{array}{c|ccc}
x & -2 & & +\infty\\
\hline
\text{signe de }f'(x) & \Vert & + & \\
\hline
\text{variations de }f & -\infty & \nearrow & +\infty
\end{array}
$$

> [!PIEGE]
> Un tableau de variations « complet » comporte les limites aux bornes de l'intervalle ; la valeur interdite $-2$ se signale par une double barre.

### Q4

> [!INDICATION]
> Rassembler les hypothèses du corollaire du théorème des valeurs intermédiaires : continuité, stricte monotonie, et position de 0 par rapport aux limites aux bornes.

> [!INDICATION]
> Pour arrondir à $10^{-2}$, encadrer $\alpha$ assez finement pour savoir de quel côté de $0{,}115$ il se trouve.

#### Solution

Sur l'intervalle $]-2\,;+\infty[$, la fonction $f$ est :

- continue, car dérivable ;
- strictement croissante (question 3) ;
- de limite $-\infty$ en $-2$ et de limite $+\infty$ en $+\infty$.

Le réel $0$ est compris entre ces deux limites. D'après le corollaire du théorème des valeurs intermédiaires, appliqué à une fonction continue et strictement monotone, **l'équation $f(x)=0$ admet une unique solution $\alpha$ dans $]-2\,;+\infty[$.**

Valeurs obtenues à la calculatrice :

$$
\begin{array}{c|ccc}
x & 0{,}11 & 0{,}115 & 0{,}12\\
\hline
f(x) & \approx -0{,}021 & \approx -0{,}008 & \approx 0{,}006
\end{array}
$$

On a $f(0{,}115)<0<f(0{,}12)$, soit $f(0{,}115)<f(\alpha)<f(0{,}12)$. Comme $f$ est strictement croissante, on en déduit $0{,}115<\alpha<0{,}12$, donc :

$$
\boxed{\alpha\approx 0{,}12}
$$

> [!PIEGE]
> L'encadrement $0{,}11<\alpha<0{,}12$ ne suffit pas pour arrondir à $10^{-2}$ : il faut savoir si $\alpha$ est avant ou après $0{,}115$.
> Ici $f(0{,}115)<0$, donc $\alpha>0{,}115$ ; plus précisément, $\alpha\approx 0{,}118$.

> [!JURY]
> Exigence générale de rédaction : énoncer les hypothèses du corollaire (continuité, stricte monotonie, limites aux bornes) avant d'en tirer la conclusion, et justifier l'arrondi par un encadrement explicite.

### Q5

> [!INDICATION]
> Utiliser la stricte croissance de $f$ et l'égalité $f(\alpha)=0$ : comparer $f(x)$ à $f(\alpha)$.

#### Solution

La fonction $f$ est strictement croissante sur $]-2\,;+\infty[$ et $f(\alpha)=0$.

- Si $-2<x<\alpha$, alors $f(x)<f(\alpha)$, c'est-à-dire $f(x)<0$.
- Si $x>\alpha$, alors $f(x)>f(\alpha)$, c'est-à-dire $f(x)>0$.

$$
\begin{array}{c|ccccc}
x & -2 & & \alpha & & +\infty\\
\hline
\text{signe de }f(x) & \Vert & - & 0 & + &
\end{array}
$$

**La fonction $f$ est strictement négative sur $]-2\,;\alpha[$, s'annule en $\alpha$ et est strictement positive sur $]\alpha\,;+\infty[$.**

### Q6

> [!INDICATION]
> Un point d'inflexion correspond à un changement de signe de la dérivée seconde.

> [!INDICATION]
> Dériver l'écriture $f'(x)=2x+2+\dfrac{1}{x+2}$ plutôt que la forme quotient : le calcul est plus court.

> [!INDICATION]
> Le signe de $f''(x)$ se ramène à celui d'un trinôme, ou à une inégalité portant sur $(x+2)^2$.

#### Solution

Pour tout $x>-2$, $f'(x)=2x+2+\dfrac{1}{x+2}$ (question 2). La fonction $f'$ est dérivable sur cet intervalle. Comme la dérivée de $\dfrac{1}{u}$ est $-\dfrac{u'}{u^2}$, on obtient :

$$
f''(x)=2-\frac{1}{(x+2)^2}
$$

En réduisant au même dénominateur :

$$
\begin{aligned}
f''(x) &= \frac{2(x+2)^2-1}{(x+2)^2}\\
&= \frac{2x^2+8x+7}{(x+2)^2}
\end{aligned}
$$

Le dénominateur est strictement positif : $f''(x)$ est du signe du trinôme $2x^2+8x+7$, de discriminant :

$$
\begin{aligned}
\Delta &= 8^2-4\times 2\times 7\\
&= 8
\end{aligned}
$$

Ses deux racines sont :

$$
\begin{aligned}
x_1 &= \frac{-8-\sqrt{8}}{4}\\
&= -2-\frac{\sqrt{2}}{2}
\end{aligned}
$$

$$
\begin{aligned}
x_2 &= \frac{-8+\sqrt{8}}{4}\\
&= -2+\frac{\sqrt{2}}{2}
\end{aligned}
$$

On a $x_1\approx -2{,}71$, extérieur à l'intervalle, et $x_2\approx -1{,}29$, qui lui appartient. Le trinôme, de coefficient dominant positif, est négatif entre ses racines et positif à l'extérieur. Comme $x_1<-2<x_2$ :

- $f''(x)<0$ pour $-2<x<x_2$ : $f$ est concave sur $]-2\,;x_2]$ ;
- $f''(x)>0$ pour $x>x_2$ : $f$ est convexe sur $[x_2\,;+\infty[$.

La dérivée seconde s'annule en changeant de signe en $x_2$, et seulement en ce point de l'intervalle. **La courbe $\mathcal{C}_f$ admet donc un unique point d'inflexion**, d'abscisse :

$$
\boxed{x_2=-2+\frac{\sqrt{2}}{2}}
$$

soit environ $-1{,}29$.

> [!METHODE]
> Variante sans discriminant : pour $x>-2$, $f''(x)\geqslant 0$ équivaut à $(x+2)^2\geqslant\dfrac{1}{2}$.
> Comme $x+2>0$ et que la racine carrée est croissante, cela équivaut à $x+2\geqslant\dfrac{\sqrt{2}}{2}$.

> [!PIEGE]
> Vérifier que chaque racine appartient à l'ensemble de définition : $-2-\dfrac{\sqrt{2}}{2}$ est hors de $]-2\,;+\infty[$ et ne donne aucun point d'inflexion.

Sur $]-2\,;x_2[$, la dérivée seconde est strictement négative. La fonction $f$ n'est donc pas convexe sur tout son domaine, comme on l'a vu en partie A.

Le point $B$, d'abscisse $-1$, est dans la zone de convexité : près de $B$, la courbe est au-dessus de sa tangente $T$, comme sur la figure.

## Exercice 3 — Partie C : une distance minimale

Problème d'optimisation : minimiser une distance revient à minimiser son carré, dont la dérivée (admise) s'exprime avec $f$. On termine par une propriété géométrique du point optimal.

**Rappels de cours.**

- Dans un repère orthonormé, $AB^2=(x_B-x_A)^2+(y_B-y_A)^2$.
- La fonction racine carrée est strictement croissante sur $[0\,;+\infty[$.
- Dans un repère orthonormé, deux droites non parallèles aux axes, de coefficients directeurs $m$ et $m'$, sont perpendiculaires si et seulement si $mm'=-1$.
- La tangente au point d'abscisse $a$ a pour coefficient directeur $g'(a)$.

### Q1

> [!INDICATION]
> Écrire les coordonnées de $J$ et de $M$, puis appliquer la formule de la distance dans un repère orthonormé.

#### Solution

Dans le repère orthonormé $(O\,;I,J)$, on a $J(0\,;1)$ et $M\big(x\,;\ln(x+2)\big)$. La formule de la distance donne :

$$
\begin{aligned}
JM^2 &= (x_M-x_J)^2+(y_M-y_J)^2\\
&= (x-0)^2+\big(\ln(x+2)-1\big)^2
\end{aligned}
$$

Ainsi, pour tout $x>-2$ :

$$
\boxed{h(x)=x^2+\big[\ln(x+2)-1\big]^2}
$$

### Q2.a

> [!INDICATION]
> Justifier que $h'(x)$ a le signe de $f(x)$ ; ce signe est connu depuis la partie B.

#### Solution

Pour tout $x>-2$, le dénominateur $x+2$ est strictement positif. Donc $h'(x)$ est du signe de $f(x)$, étudié à la question 5 de la partie B :

$$
\begin{array}{c|ccccc}
x & -2 & & \alpha & & +\infty\\
\hline
\text{signe de }h'(x) & \Vert & - & 0 & + & \\
\hline
\text{variations de }h & & \searrow & h(\alpha) & \nearrow &
\end{array}
$$

**La fonction $h$ est strictement décroissante sur $]-2\,;\alpha]$ et strictement croissante sur $[\alpha\,;+\infty[$.**

> [!METHODE]
> On peut vérifier l'expression admise : la dérivée de $\big[\ln(x+2)-1\big]^2$ est $\dfrac{2\big(\ln(x+2)-1\big)}{x+2}$.
> En ajoutant $2x$ et en réduisant au même dénominateur, le numérateur vaut $2\big(x^2+2x-1+\ln(x+2)\big)$, soit $2f(x)$.

### Q2.b

> [!INDICATION]
> Relier les variations de $JM$ à celles de $h=JM^2$.

#### Solution

D'après le tableau, la fonction $h$ admet sur $]-2\,;+\infty[$ un minimum atteint uniquement en $\alpha$. Pour tout $x\neq\alpha$, on a $h(x)>h(\alpha)$.

Une distance étant positive, $JM=\sqrt{h(x)}$. La fonction racine carrée est strictement croissante sur $[0\,;+\infty[$ : la distance $JM$ est minimale exactement lorsque $h(x)$ est minimal.

**La distance $JM$ est minimale pour $x=\alpha$.**

> [!PIEGE]
> Minimiser $JM$ et minimiser $JM^2$ reviennent au même parce que $JM$ est positive et que la racine carrée est croissante : il faut l'écrire, c'est tout l'objet de la question.

### Q3.a

> [!INDICATION]
> Que vaut $f(\alpha)$, par définition de $\alpha$ ?

#### Solution

Par définition, $\alpha$ est solution de l'équation $f(x)=0$ :

$$
\alpha^2+2\alpha-1+\ln(\alpha+2)=0
$$

En isolant le logarithme :

$$
\boxed{\ln(\alpha+2)=1-2\alpha-\alpha^2}
$$

### Q3.b

> [!INDICATION]
> Coefficient directeur de la tangente en $M_\alpha$ : nombre dérivé de $g$ en $\alpha$. Coefficient directeur de $(JM_\alpha)$ : quotient des différences de coordonnées.

> [!INDICATION]
> Remplacer $\ln(\alpha+2)$ grâce à la question 3.a, puis factoriser le numérateur par $\alpha$.

#### Solution

*Tangente à $\mathcal{C}_g$ en $M_\alpha$.* La fonction $g$ est dérivable sur $]-2\,;+\infty[$, avec $g'(x)=\dfrac{1}{x+2}$. Le coefficient directeur de la tangente en $M_\alpha$ est :

$$
\begin{aligned}
m_1 &= g'(\alpha)\\
&= \frac{1}{\alpha+2}
\end{aligned}
$$

*Droite $(JM_\alpha)$.* D'après la question 4 de la partie B, $0{,}115<\alpha<0{,}12$, donc $\alpha\neq 0$. Les points $J(0\,;1)$ et $M_\alpha\big(\alpha\,;\ln(\alpha+2)\big)$ n'ont donc pas la même abscisse : la droite qui les joint n'est pas parallèle à l'axe des ordonnées. Son coefficient directeur est, d'après la question 3.a :

$$
\begin{aligned}
m_2 &= \frac{\ln(\alpha+2)-1}{\alpha-0}\\
&= \frac{1-2\alpha-\alpha^2-1}{\alpha}\\
&= \frac{-\alpha(\alpha+2)}{\alpha}\\
&= -(\alpha+2)
\end{aligned}
$$

*Produit des coefficients directeurs.* Comme $\alpha+2\neq 0$ :

$$
\begin{aligned}
m_1\times m_2 &= \frac{1}{\alpha+2}\times\big(-(\alpha+2)\big)\\
&= -1
\end{aligned}
$$

Dans un repère orthonormé, deux droites dont le produit des coefficients directeurs vaut $-1$ sont perpendiculaires.

**La tangente à $\mathcal{C}_g$ au point $M_\alpha$ et la droite $(JM_\alpha)$ sont perpendiculaires.**

> [!PIEGE]
> Simplifier par $\alpha$ suppose $\alpha\neq 0$ : l'encadrement de la partie B le garantit, il faut le citer.

> [!METHODE]
> Interprétation : le point de la courbe le plus proche de $J$ est celui où le segment $[JM]$ est perpendiculaire à la tangente. Cette propriété du point le plus proche se retrouve dans de nombreux sujets d'optimisation de distance.

## Exercice 4

Quatre affirmations indépendantes de géométrie repérée dans l'espace. Le sujet précise : « Chaque réponse doit être justifiée. Une réponse non justifiée ne rapporte aucun point. »

**Rappels de cours.**

- Trois points $A$, $B$, $C$ définissent un plan si et seulement s'ils ne sont pas alignés, c'est-à-dire si $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires.
- Un point appartient au plan d'équation $ax+by+cz+d=0$ si et seulement si ses coordonnées vérifient l'équation. Le vecteur de coordonnées $(a\,;b\,;c)$ est normal au plan.
- La droite passant par $A$ et dirigée par $\vec{u}$ est l'ensemble des points $M$ tels que $\overrightarrow{AM}=t\vec{u}$, avec $t$ réel.
- Deux droites de l'espace sont soit coplanaires (sécantes ou parallèles), soit non coplanaires.
- Le projeté orthogonal $H$ d'un point $D$ sur un plan est l'unique point du plan tel que $\overrightarrow{DH}$ soit colinéaire à un vecteur normal au plan.

### Q1

> [!INDICATION]
> Deux vérifications : les trois points définissent-ils un plan ? Leurs coordonnées vérifient-elles l'équation proposée ?

> [!INDICATION]
> Pour le premier point, tester la colinéarité de deux vecteurs formés avec ces points.

#### Solution

**Affirmation 1 : vraie.**

On a $\overrightarrow{AC}\begin{pmatrix}2\\4\\1\end{pmatrix}$ et $\overrightarrow{AD}\begin{pmatrix}-2\\0\\4\end{pmatrix}$.

Ces vecteurs ne sont pas colinéaires : la deuxième coordonnée de $\overrightarrow{AD}$ est nulle mais pas celle de $\overrightarrow{AC}$, alors que $\overrightarrow{AD}$ n'est pas le vecteur nul. Les points $A$, $C$ et $D$ ne sont donc pas alignés : ils définissent un plan.

On vérifie que leurs coordonnées satisfont l'équation proposée. Pour $A(2\,;0\,;0)$ :

$$
8\times 2-5\times 0+4\times 0-16=0
$$

Pour $C(4\,;4\,;1)$ :

$$
8\times 4-5\times 4+4\times 1-16=0
$$

Pour $D(0\,;0\,;4)$ :

$$
8\times 0-5\times 0+4\times 4-16=0
$$

L'équation $8x-5y+4z-16=0$ est celle d'un plan, puisque le vecteur $\begin{pmatrix}8\\-5\\4\end{pmatrix}$ n'est pas nul. Ce plan contient les trois points non alignés $A$, $C$ et $D$ : c'est le plan $(ACD)$, seul plan passant par ces trois points.

> [!PIEGE]
> Vérifier seulement que les trois points satisfont l'équation ne suffit pas : s'ils étaient alignés, une infinité de plans les contiendraient, et l'expression « le plan défini par $A$, $C$ et $D$ » n'aurait pas de sens.

### Q2

> [!INDICATION]
> Quatre points sont coplanaires lorsque le quatrième appartient au plan défini par les trois autres : réutiliser l'affirmation 1.

#### Solution

**Affirmation 2 : fausse.**

D'après l'affirmation 1, le plan $(ACD)$ est le plan $\mathcal{P}$. Les quatre points sont coplanaires si et seulement si $B$ appartient à ce plan. Pour $B(0\,;4\,;3)$ :

$$
8\times 0-5\times 4+4\times 3-16=-24
$$

Comme $-24\neq 0$, le point $B$ n'appartient pas au plan $\mathcal{P}$.

**Les points $A$, $B$, $C$ et $D$ ne sont pas coplanaires.**

### Q3

> [!INDICATION]
> Vérifier d'abord que les droites ne sont pas parallèles.

> [!INDICATION]
> Écrire une représentation paramétrique de chaque droite avec deux paramètres différents, puis résoudre le système de trois équations à deux inconnues.

#### Solution

**Affirmation 3 : vraie.**

La droite $(AC)$ passe par $A(2\,;0\,;0)$ et a pour vecteur directeur $\overrightarrow{AC}\begin{pmatrix}2\\4\\1\end{pmatrix}$. Une représentation paramétrique, avec $t$ réel, est :

$$
\begin{cases}
x=2+2t\\
y=4t\\
z=t
\end{cases}
$$

La droite $(BH)$ passe par $B(0\,;4\,;3)$ et a pour vecteur directeur $\overrightarrow{BH}\begin{pmatrix}-1\\-3\\-1\end{pmatrix}$. Une représentation paramétrique, avec $s$ réel, est :

$$
\begin{cases}
x=-s\\
y=4-3s\\
z=3-s
\end{cases}
$$

Les vecteurs directeurs ne sont pas colinéaires : le rapport des premières coordonnées vaut $-2$, celui des troisièmes vaut $-1$. Les droites ne sont donc pas parallèles ; elles sont sécantes si et seulement si le système suivant admet une solution :

$$
\begin{cases}
2+2t=-s\\
4t=4-3s\\
t=3-s
\end{cases}
$$

La troisième équation donne $t=3-s$. En reportant dans la première :

$$
2+2(3-s)=-s
$$

d'où $8-2s=-s$, soit $s=8$, puis $t=-5$. La deuxième équation est vérifiée :

$$
4\times(-5)=4-3\times 8
$$

car les deux membres valent $-20$. Le système admet donc la solution $t=-5$ et $s=8$. Avec $t=-5$ dans la représentation de $(AC)$, on obtient le point commun de coordonnées $(-8\,;-20\,;-5)$.

**Les droites $(AC)$ et $(BH)$, non parallèles et ayant un point commun, sont sécantes.**

> [!PIEGE]
> Utiliser le même paramètre $t$ pour les deux droites impose que les deux points mobiles se trouvent au même endroit pour la même valeur du paramètre. Ici, le système obtenu serait incompatible, et l'on conclurait à tort que les droites ne se coupent pas.

> [!METHODE]
> Variante avec l'équation admise de $(ABC)$ : $H$ vérifie $x-y+2z-2=0$, donc $H$ appartient au plan $(ABC)$.
> Les droites $(AC)$ et $(BH)$ sont alors contenues dans ce plan ; coplanaires et non parallèles, elles sont sécantes.

### Q4

> [!INDICATION]
> Le projeté orthogonal de $D$ sur un plan est caractérisé par deux conditions : l'une porte sur le point $H$, l'autre sur le vecteur $\overrightarrow{DH}$.

> [!INDICATION]
> Lire un vecteur normal au plan $(ABC)$ sur son équation cartésienne.

#### Solution

**Affirmation 4 : vraie.**

Le plan $(ABC)$ a pour équation $x-y+2z-2=0$ ; le vecteur $\vec{n}\begin{pmatrix}1\\-1\\2\end{pmatrix}$ lui est normal.

*Le point $H$ appartient au plan $(ABC)$.* Pour $H(-1\,;1\,;2)$ :

$$
-1-1+2\times 2-2=0
$$

*La droite $(DH)$ est orthogonale au plan $(ABC)$.* On a $\overrightarrow{DH}\begin{pmatrix}-1\\1\\-2\end{pmatrix}$, donc :

$$
\overrightarrow{DH}=-\vec{n}
$$

Le vecteur $\overrightarrow{DH}$ est colinéaire au vecteur normal $\vec{n}$ : la droite $(DH)$ est orthogonale au plan $(ABC)$.

Le point $H$ appartient au plan $(ABC)$ et la droite $(DH)$ est orthogonale à ce plan. **Le point $H$ est donc le projeté orthogonal de $D$ sur le plan $(ABC)$.**

> [!PIEGE]
> Les deux conditions sont indispensables. Un point de la droite passant par $D$ et dirigée par $\vec{n}$, mais hors du plan, n'est pas le projeté ; un point du plan tel que $\overrightarrow{DH}$ ne soit pas normal non plus.

> [!METHODE]
> Méthode générale quand $H$ n'est pas donné : le point de coordonnées $(t\,;-t\,;4+2t)$ parcourt la droite passant par $D$ et dirigée par $\vec{n}$.
> Il appartient au plan lorsque $t+t+2(4+2t)-2=0$, soit $6t+6=0$, donc pour $t=-1$ : on retrouve $H(-1\,;1\,;2)$.

## Bilan

**Méthodes à retenir.**

- Probabilités : traduire chaque donnée en probabilité simple ou conditionnelle ; compléter l'arbre par différence avec 1 ; probabilités totales pour une probabilité inconnue ; définition de la probabilité conditionnelle pour inverser un conditionnement.
- Loi binomiale : un seuil se cherche avec $P(N\geqslant k)=1-P(N\leqslant k-1)$ et un tableau de valeurs.
- L'espérance d'une somme est la somme des espérances. L'indépendance suffit pour additionner les variances. Diviser une variable par $n$ divise sa variance par $n^2$.
- Bienaymé-Tchebychev : centrer l'intervalle sur l'espérance, choisir $\delta$ égal à la demi-largeur, puis passer à l'événement contraire.
- Suites : récurrence avec une fonction croissante ; convergence monotone ; limite par l'équation $\ell=g(\ell)$ ; contrôle par une suite géométrique auxiliaire.
- Algorithme de seuil : la condition de la boucle `while` est la négation du critère cherché.
- Pour $y'=ay+b$ avec $a\neq 0$, on ajoute la solution constante $-\dfrac{b}{a}$ aux solutions $C\mathrm{e}^{ax}$ de l'équation homogène. Ici, la condition initiale et la limite fixent les paramètres.
- Fonctions : limites par composition avec $\ln$ ; signe d'une dérivée par un trinôme ; corollaire du théorème des valeurs intermédiaires et encadrement adapté à l'arrondi ; point d'inflexion par changement de signe de $f''$.
- Optimisation : minimiser une distance, c'est minimiser son carré.
- Espace : trois points non alignés pour définir un plan ; appartenance par l'équation ; intersection de droites avec deux paramètres ; projeté orthogonal par deux conditions.

**Prérequis à revoir.** Tableau de valeurs et fonctions binomiales de la calculatrice ; propriétés de l'espérance et de la variance ; trinôme du second degré ; dérivées de $\ln(u)$ et de $\dfrac{1}{u}$ ; formule de la distance ; produit des coefficients directeurs de deux droites perpendiculaires ; représentations paramétriques de droites.

**Questions classiques transposables.**

- Exercice 1, questions 2 et 3 : arbre à probabilité inconnue, puis inversion du conditionnement.
- Exercice 1, question 6 : moyenne d'un échantillon et inégalité de Bienaymé-Tchebychev sur un intervalle centré.
- Exercice 2, partie A : suite arithmético-géométrique, récurrence de monotonie et de majoration, algorithme de seuil.
- Exercice 2, partie B : équation $y'=ay+b$ avec conditions initiale et asymptotique.
- Exercice 3, partie C : distance d'un point à une courbe, minimum et perpendicularité.
- Exercice 4 : appartenance à un plan, coplanarité, droites sécantes, projeté orthogonal.
