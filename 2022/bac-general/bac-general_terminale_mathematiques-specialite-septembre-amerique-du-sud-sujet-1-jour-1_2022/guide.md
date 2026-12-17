# Bac général Terminale — Mathématiques (spécialité) (septembre) — Amérique du Sud sujet 1, jour 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/64a5ece0090dea715b7967e6468a3340ae00f91e#diff-db9c083641f5acd93d2966a165ce1420a7d179e8c9752b47b6518b9199284e34) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat choisit et traite trois des quatre exercices, chacun noté sur 7 points. Le total est ramené sur 20. La calculatrice est autorisée avec le mode examen actif ou, pour un modèle « type collège », sans mémoire. Les traces de recherche sont prises en compte. Le corrigé couvre les quatre exercices.

- **Exercice 1, probabilités.** Arbre d’une alarme, comptage des défaillances par la loi binomiale et taille minimale de prélèvement.
- **Exercice 2, suites.** Encadrement par récurrence, convergence et expression explicite obtenue à l’aide du logarithme.
- **Exercice 3, logarithme.** Zéro unique d’une fonction, concavité et comparaison avec une corde.
- **Exercice 4, géométrie dans l’espace.** Calculs de coordonnées et changement de base d’un tétraèdre pour retrouver une hauteur.

Les arbres, les premiers termes d’une suite et les coordonnées des sommets donnent des questions abordables. Le seuil strict de l’exercice 1 et la distance finale de l’exercice 4 demandent davantage de vérifications. On peut prévoir un quart d’heure pour choisir ses exercices, 70 minutes pour chacun des trois exercices et un quart d’heure de relecture. Pour s’entraîner, chercher d’abord seul, puis reprendre le calcul après chaque indication.

## Exercice 1 — Probabilités · Partie A

**Rappel de cours.** Dans un arbre pondéré, on multiplie les poids le long d’un chemin et on additionne les probabilités de chemins disjoints.

### Q1

> [!INDICATION]
> Séparer les situations selon la présence d’un danger, puis selon l’activation de l’alarme. Introduire une inconnue pour le poids conditionnel que l’énoncé ne donne pas.

#### Solution

Le premier embranchement sépare $D$ et son contraire. La branche de $D$ a pour poids $0{,}01$. Après $D$, l’activation de l’alarme a pour poids $0{,}97$. On pose $q=P_{\overline D}(A)$ pour le poids encore inconnu. À chaque embranchement, les deux poids ont pour somme $1$. Dans l’arbre, « non D » et « non A » désignent les événements contraires de $D$ et de $A$.

```text
Situation
├── 0,01 → D
│   ├── 0,97 → A
│   └── 0,03 → non A
└── 0,99 → non D
    ├── q → A
    └── 1 − q → non A
```

> [!PIEGE]
> Le poids $P_D(A)$ porte sur la branche issue du nœud $D$. La donnée $P(A)$ porte sur toutes les issues qui se terminent par $A$.

### Q2

> [!INDICATION]
> Pour a, suivre le chemin qui réalise les deux événements. Pour b, identifier l’événement sous lequel on conditionne et utiliser le résultat de a.

#### Solution

**a.** On multiplie les poids le long du chemin qui joint $D$ puis $A$.

$$
P(D\cap A)=P(D)P_D(A)
$$

$$
P(D\cap A)=0{,}01\times 0{,}97
$$

$$
\boxed{P(D\cap A)=0{,}0097}
$$

**b.** La condition « sachant que l’alarme s’active » désigne $A$, de probabilité strictement positive. On applique la définition de la probabilité conditionnelle.

$$
P_A(D)=\frac{P(D\cap A)}{P(A)}
$$

$$
P_A(D)=\frac{0{,}0097}{0{,}01465}
$$

$$
\boxed{P_A(D)\approx 0{,}662}
$$

> [!METHODE]
> Pour inverser un conditionnement, calculer d’abord la probabilité de l’intersection. Diviser ensuite par la probabilité de la nouvelle condition.

### Q3

> [!INDICATION]
> Repérer tous les chemins qui aboutissent à l’activation de l’alarme.

> [!INDICATION]
> Écrire leur somme en fonction de $q$, puis utiliser la probabilité d’activation donnée dans le texte.

#### Solution

L’activation $A$ est la réunion des deux événements disjoints $D\cap A$ et $\overline D\cap A$. En additionnant les probabilités de ces deux chemins, on obtient

$$
P(A)=P(D)P_D(A)+P(\overline D)P_{\overline D}(A)
$$

$$
0{,}01465=0{,}0097+0{,}99q
$$

On retranche la probabilité du chemin déjà calculé, puis on divise par le poids de la branche $\overline D$.

$$
q=\frac{0{,}01465-0{,}0097}{0{,}99}
$$

$$
\boxed{P_{\overline D}(A)=0{,}005}
$$

Dans l’arbre, la branche de $\overline D$ vers $A$ a pour poids **$0{,}005$**. La branche complémentaire a pour poids **$0{,}995$**.

### Q4

> [!INDICATION]
> Repérer les deux chemins de l’arbre où la réaction de l’alarme est inadaptée à la situation.

#### Solution

Notons $S$ l’événement « l’alarme ne fonctionne pas normalement ». Il réunit $D\cap\overline A$ et $\overline D\cap A$. Les deux chemins se séparent au premier embranchement, donc leurs probabilités s’additionnent.

$$
P(S)=P(D)P_D(\overline A)+P(\overline D)P_{\overline D}(A)
$$

$$
P(S)=0{,}01\times 0{,}03+0{,}99\times 0{,}005
$$

$$
\boxed{P(S)=0{,}00525}
$$

Cette probabilité est **strictement inférieure à $0{,}01$**.

## Exercice 1 — Probabilités · Partie B

**Rappel de cours.** Le nombre de succès en $n$ épreuves de Bernoulli indépendantes de même probabilité de succès $p$ suit la loi $\mathcal B(n\,;p)$. Le coefficient $\binom{n}{k}$ compte les choix des $k$ positions des succès.

### Q1

> [!INDICATION]
> Identifier le succès au sens de la variable $X$. Relever ce qui justifie l’indépendance des prélèvements.

#### Solution

Le succès compté par $X$ est le dysfonctionnement, de probabilité $p=0{,}00525$. Le prélèvement est assimilé à un tirage avec remise, donc les cinq épreuves sont indépendantes et la probabilité de succès reste la même. On obtient

$$
\boxed{X\sim\mathcal B(5\,;0{,}00525)}
$$

### Q2

> [!INDICATION]
> Calculer la probabilité d’une configuration avec une seule défaillance à une position fixée. Compter ensuite les positions possibles.

#### Solution

Une position du succès étant fixée, les quatre autres systèmes doivent fonctionner. Par indépendance, cela a pour probabilité $p(1-p)^4$. Les cinq positions possibles donnent des configurations disjointes.

$$
P(X=1)=\binom51p(1-p)^4
$$

$$
P(X=1)=5\times 0{,}00525\times (0{,}99475)^4
$$

$$
\boxed{P(X=1)\approx 0{,}0257}
$$

### Q3

> [!INDICATION]
> Traduire « au moins un » par un événement sur $X$. Chercher l’événement contraire, qui correspond à une seule configuration.

#### Solution

L’événement $\{X\ge 1\}$ a pour contraire $\{X=0\}$. Celui-ci impose cinq systèmes fonctionnant normalement, avec une probabilité $(1-p)^5$ par indépendance.

$$
P(X\ge 1)=1-(1-p)^5
$$

$$
P(X\ge 1)=1-(0{,}99475)^5
$$

$$
\boxed{P(X\ge 1)\approx 0{,}0260}
$$

## Exercice 1 — Probabilités · Partie C

**Rappel de cours.** Le logarithme transforme l’exposant d’une puissance en facteur. Diviser par un nombre négatif inverse le sens d’une inégalité.

### Q1

> [!INDICATION]
> Reprendre le calcul par l’événement contraire en remplaçant cinq prélèvements par $n$.

> [!INDICATION]
> Isoler la puissance, appliquer le logarithme et examiner le signe du coefficient de $n$ avant de diviser.

#### Solution

La probabilité qu’un système fonctionne normalement vaut $1-0{,}00525$, soit $0{,}99475$. Avec $n$ prélèvements indépendants, la probabilité qu’il y ait au moins une défaillance vaut $1-(0{,}99475)^n$. La condition du sujet s’écrit

$$
1-(0{,}99475)^n>0{,}07
$$

En isolant la puissance, on obtient

$$
(0{,}99475)^n<0{,}93
$$

Les deux membres sont positifs. Le logarithme est strictement croissant, donc l’inégalité équivaut à

$$
n\ln(0{,}99475)<\ln(0{,}93)
$$

La base $0{,}99475$ est comprise entre $0$ et $1$, donc son logarithme est négatif. En divisant par ce nombre, on trouve

$$
n>\frac{\ln(0{,}93)}{\ln(0{,}99475)}
$$

Le quotient vaut environ $13{,}7867$. Le plus petit entier admissible est **$n=14$**. Les valeurs de part et d’autre du seuil le confirment.

$$
1-(0{,}99475)^{13}\approx 0{,}06614
$$

$$
1-(0{,}99475)^{14}\approx 0{,}07104
$$

> [!PIEGE]
> Le seuil est strict. Si le quotient obtenu était un entier, il faudrait prendre l’entier suivant.

## Exercice 2 — Suites

**Rappel de cours.** Une suite décroissante et minorée converge. Si une suite qui vérifie $u_{n+1}=f(u_n)$ converge vers $\ell$ et que la fonction est continue en ce point, alors $\ell=f(\ell)$.

### Q1

> [!INDICATION]
> Pour a, appliquer la relation de récurrence deux fois. Pour b, préciser le rang du terme contenu dans la variable `u` avant la première entrée dans la boucle et compter les mises à jour.

#### Solution

**a.** On applique deux fois la relation de récurrence à partir de $u_0=4$.

$$
u_1=\frac{4^2}{5}
$$

$$
\boxed{u_1=3{,}2}
$$

$$
u_2=\frac{(3{,}2)^2}{5}
$$

$$
\boxed{u_2=2{,}048}
$$

**b.** La variable `u` reçoit d’abord le terme de rang $0$. Après l’itération d’indice `i`, elle contient le terme de rang `i`. Pour atteindre le rang `p`, on fait aller l’indice de $1$ à `p` inclus.

```python
def suite_u(p):
    u = 4
    for i in range(1, p + 1):
        u = u**2 / 5
    return u
```

Si `p` vaut $0$, la boucle est vide et la fonction renvoie directement $u_0$.

> [!PIEGE]
> En Python, la borne supérieure de `range` est exclue. Avec un premier indice fixé à $1$, il faut une borne supérieure égale à `p + 1` pour effectuer `p` mises à jour.

### Q2

> [!INDICATION]
> Pour a, encadrer le carré d’un terme qui vérifie l’hypothèse de récurrence. Vérifier que la borne supérieure obtenue pour le terme suivant reste dans l’intervalle voulu.

> [!INDICATION]
> Pour b, factoriser la différence de deux termes consécutifs et utiliser l’encadrement de a. Pour c, repérer une borne inférieure commune à tous les termes.

#### Solution

**a.** On démontre par récurrence que $u_n$ appartient à $]0\,;4]$.

**Initialisation.** Le terme $u_0=4$ appartient à l’intervalle.

**Hérédité.** Supposons $u_n\in]0\,;4]$ à un rang $n$. Sur les réels positifs, l’ordre est préservé par le passage au carré. On a donc

$$
u_n^2\in]0\,;16]
$$

En divisant par $5$, on obtient

$$
u_{n+1}\in\left]0\,;\frac{16}{5}\right]
$$

Or $\frac{16}{5}<4$. Le rang $n+1$ vérifie donc aussi la propriété. Par récurrence, **$0<u_n\le 4$ pour tout entier naturel $n$**.

**b.** Pour connaître le sens de variation, on factorise la différence.

$$
u_{n+1}-u_n=\frac{u_n^2}{5}-u_n
$$

$$
u_{n+1}-u_n=\frac{u_n}{5}(u_n-5)
$$

La borne inférieure stricte donne $\frac{u_n}{5}>0$ et la borne supérieure donne $u_n-5<0$. La différence est strictement négative à tout rang. **La suite $(u_n)$ est strictement décroissante.**

**c.** La borne $0$ est un minorant commun à tous les termes. Le théorème de convergence des suites monotones s’applique à la suite décroissante $(u_n)$. **Elle converge vers un réel $\ell\in[0\,;4]$.**

### Q3

> [!INDICATION]
> Pour a, considérer la limite des deux membres de la relation de récurrence. Préciser la propriété de la fonction qui autorise ce passage à la limite.

> [!INDICATION]
> Pour b, ramener l’équation à un produit nul. Tester les valeurs obtenues avec l’encadrement de la question précédente.

#### Solution

**a.** La suite décalée $(u_{n+1})$ tend elle aussi vers $\ell$. La fonction $f:x\mapsto x^2/5$ est continue. Ainsi, $f(u_n)$ tend vers $f(\ell)$. Comme $u_{n+1}=f(u_n)$, les deux membres ont la même limite.

$$
\boxed{\ell=\frac{\ell^2}{5}}
$$

**b.** On multiplie par $5$, on regroupe les termes et on factorise.

$$
\ell(\ell-5)=0
$$

L’une des deux valeurs $0$ ou $5$ doit être la limite. Comme $u_n\in]0\,;4]$ à tout rang, le passage à la limite donne $\ell\in[0\,;4]$. Parmi les deux racines, seule $0$ appartient à cet intervalle. **La limite est donc $\ell=0$.**

> [!METHODE]
> Une équation de point fixe donne des limites possibles. Pour conclure, établir d’abord la convergence, puis utiliser les bornes de la suite pour choisir parmi les racines.

### Q4

> [!INDICATION]
> Pour a, appliquer les propriétés du logarithme d’un quotient et d’une puissance à la relation sur $u_{n+1}$.

> [!INDICATION]
> Pour b, écrire la relation au rang $n+1$ pour la suite $w$ et faire apparaître $w_n$. Pour c, partir du premier terme de la suite géométrique.

#### Solution

**a.** La stricte positivité démontrée en Q2 permet de prendre le logarithme des termes. Pour tout entier naturel $n$,

$$
v_{n+1}=\ln\left(\frac{u_n^2}{5}\right)
$$

$$
v_{n+1}=\ln(u_n^2)-\ln(5)
$$

Pour $u_n>0$, la relation $\ln(u_n^2)=2\ln(u_n)$ donne

$$
\boxed{v_{n+1}=2v_n-\ln(5)}
$$

**b.** On retranche $\ln(5)$ à $v_{n+1}$ selon la définition de $w_{n+1}$.

$$
w_{n+1}=2v_n-2\ln(5)
$$

$$
w_{n+1}=2\bigl(v_n-\ln(5)\bigr)
$$

$$
w_{n+1}=2w_n
$$

**La suite $(w_n)$ est géométrique de raison $2$.**

**c.** Comme $u_0=4$, on a $v_0=\ln(4)$. Le premier terme de la suite géométrique est $w_0=\ln(4)-\ln(5)$, soit $\ln(4/5)$. La formule du terme général donne, pour tout entier naturel $n$,

$$
w_n=w_0\,2^n
$$

$$
\boxed{w_n=\ln\left(\frac45\right)2^n}
$$

On revient à la suite $v$ en ajoutant $\ln(5)$.

$$
\boxed{v_n=\ln\left(\frac45\right)2^n+\ln(5)}
$$

> [!METHODE]
> Dans une récurrence affine $v_{n+1}=av_n+b$, on peut chercher une valeur fixe $L$ qui vérifie $L=aL+b$. L’écart $v_n-L$ est alors multiplié par $a$ à chaque étape. Ici, $L=\ln(5)$.

### Q5

> [!INDICATION]
> Examiner le signe du coefficient de $2^n$ dans $v_n$. Pour revenir à $u_n$, appliquer la fonction réciproque du logarithme.

#### Solution

Puisque $\frac45<1$ et que $\ln(1)=0$, on a $\ln(4/5)<0$. Le facteur $2^n$ tend vers $+\infty$, donc le produit tend vers $-\infty$. L’ajout de $\ln(5)$ donne

$$
\boxed{\lim_{n\to+\infty}v_n=-\infty}
$$

La définition de $v_n$ donne $u_n=e^{v_n}$. D’après la limite de l’exponentielle en $-\infty$,

$$
\boxed{\lim_{n\to+\infty}u_n=0}
$$

## Exercice 3 — Fonctions, fonction logarithme · Partie A

**Rappel de cours.** Le logarithme est strictement croissant sur $]0\,;+\infty[$ et s’annule en $1$. Si une fonction est continue sur un intervalle et y prend deux valeurs de signes opposés, le théorème des valeurs intermédiaires assure qu’elle s’annule entre les deux abscisses. La stricte monotonie sur l’intervalle assure l’unicité.

### Q1

> [!INDICATION]
> Remplacer $x$ par $e$ dans la définition et utiliser la valeur de $\ln(e)$.

#### Solution

On utilise $\ln(e)=1$.

$$
g(e)=1+e^2(1-2)
$$

$$
g(e)=1-e^2
$$

L’inégalité $e>1$ donne $e^2>1$. Ainsi, **$g(e)$ est strictement négatif**.

### Q2

> [!INDICATION]
> Étudier séparément $x^2$ et $1-2\ln(x)$ en $+\infty$. Avant de conclure sur le produit, examiner le signe de chacun des facteurs.

#### Solution

Quand $x$ tend vers $+\infty$, le logarithme tend vers $+\infty$. Par conséquent,

$$
\lim_{x\to+\infty}(1-2\ln(x))=-\infty
$$

Le produit de ce facteur par $x^2$, qui tend vers $+\infty$, tend donc vers $-\infty$. L’ajout du terme constant $1$ donne

$$
\boxed{\lim_{x\to+\infty}g(x)=-\infty}
$$

> [!METHODE]
> Pour $x\ge e$, le facteur $1-2\ln(x)$ est inférieur ou égal à $-1$. On obtient donc le majorant $g(x)\le 1-x^2$. Il tend vers $-\infty$, ce qui donne aussi la limite par comparaison.

### Q3

> [!INDICATION]
> Pour a, dériver les deux facteurs du produit. Pour b, étudier le signe de la dérivée obtenue de part et d’autre de $1$.

> [!INDICATION]
> Pour c, utiliser la valeur en $1$ et le signe obtenu en Q1 pour l’existence. Reprendre ensuite la variation sur l’intervalle demandé pour l’unicité.

> [!INDICATION]
> Pour d, chercher deux centièmes consécutifs où la fonction prend des valeurs de signes opposés.

#### Solution

**a.** La dérivée du logarithme est $1/x$ pour $x>0$. En appliquant la règle de dérivation d’un produit, on obtient

$$
g'(x)=2x(1-2\ln(x))-2x^2\frac{1}{x}
$$

Après développement, le terme $2x$ est compensé par $-2x$. Il reste

$$
\boxed{g'(x)=-4x\ln(x)}
$$

**b.** Le facteur $-4x$ est toujours strictement négatif sur le domaine. Le signe de $g'$ est donc opposé à celui de $\ln(x)$.

$$
\begin{array}{c|ccc}
x & ]0\,;1[ & 1 & ]1\,;+\infty[ \\
\hline
\text{Signe de }\ln(x) & - & 0 & + \\
\text{Signe de }g'(x) & + & 0 & -
\end{array}
$$

Ainsi, **$g$ est strictement croissante sur $]0\,;1]$ et strictement décroissante sur $[1\,;+\infty[$**.

**c.** La fonction $g$ est continue sur $[1\,;e]$, avec $g(1)=2$. D’après Q1, $g(e)<0$. Le théorème des valeurs intermédiaires fournit un zéro $\alpha\in]1\,;e[$. Par stricte décroissance, **c’est l’unique solution de $g(x)=0$ sur $[1\,;+\infty[$**.

**d.** Deux évaluations à la calculatrice donnent

$$
g(1{,}89)\approx 0{,}02427
$$

$$
g(1{,}90)\approx -0{,}02419
$$

Puisque $g$ est continue et que ces valeurs ont des signes opposés, l’unique zéro se situe strictement entre ces deux abscisses. La différence des bornes vaut $0{,}01$.

$$
\boxed{\alpha\in]1{,}89\,;1{,}90[}
$$

> [!METHODE]
> Pour justifier un encadrement, donner les deux abscisses et vérifier les signes de la fonction en ces points. Les valeurs approchées de la fonction servent à établir ces signes.

### Q4

> [!INDICATION]
> Comparer $g(x)$ à $g(\alpha)$ en tenant compte de la décroissance.

#### Solution

La stricte décroissance permet de comparer chaque valeur à $g(\alpha)=0$. Si $x\in[1\,;\alpha[$, alors $g(x)>g(\alpha)$. Si $x\in]\alpha\,;+\infty[$, alors $g(x)<g(\alpha)$.

$$
\begin{array}{c|ccc}
x & [1\,;\alpha[ & \alpha & ]\alpha\,;+\infty[ \\
\hline
\text{Signe de }g(x) & + & 0 & -
\end{array}
$$

## Exercice 3 — Fonctions, fonction logarithme · Partie B

**Rappel de cours.** Une fonction deux fois dérivable dont la dérivée seconde est négative sur un intervalle y est concave. Sa courbe se situe au-dessus de chaque corde entre deux points de cet intervalle.

### Q1

> [!INDICATION]
> Partir de $x\ge 1$ pour obtenir le signe de $\ln(x)+1$, puis prendre en compte le facteur $-4$.

#### Solution

Pour $x\in[1\,;\alpha]$, la croissance du logarithme donne

$$
\ln(x)\ge \ln(1)
$$

Comme $\ln(1)=0$, le facteur $\ln(x)+1$ est supérieur ou égal à $1$. L’expression admise dans le sujet donne donc

$$
g''(x)\le -4
$$

Sur l’intervalle considéré, la dérivée seconde est strictement négative. **La fonction $g$ est concave sur $[1\,;\alpha]$.**

### Q2

> [!INDICATION]
> Pour a, déterminer les ordonnées de $A$ et de $B$ à partir de leurs abscisses. Écrire l’équation de la droite à l’aide de sa pente et d’un de ces points.

> [!INDICATION]
> Pour b, comparer la hauteur de la courbe et celle de la corde à une même abscisse comprise entre les deux points.

#### Solution

**a.** On a $g(1)=2$ et $g(\alpha)=0$. Les points sont donc $A(1\,;2)$ et $B(\alpha\,;0)$. Comme $\alpha>1$, leurs abscisses sont distinctes. Le coefficient directeur $m$ de la droite vaut

$$
m=\frac{0-2}{\alpha-1}
$$

Pour utiliser le passage par $A$, on peut écrire

$$
y=2-\frac{2}{\alpha-1}(x-1)
$$

Le terme constant après développement est $2+\frac{2}{\alpha-1}$, soit $\frac{2\alpha}{\alpha-1}$. On obtient l’équation réduite

$$
\boxed{y=-\frac{2}{\alpha-1}x+\frac{2\alpha}{\alpha-1}}
$$

**b.** Par concavité, la courbe est au-dessus de la corde $[AB]$ et les deux se rejoignent aux extrémités. Pour tout $x\in[1\,;\alpha]$, la comparaison des ordonnées donne

$$
\boxed{g(x)\ge -\frac{2}{\alpha-1}x+\frac{2\alpha}{\alpha-1}}
$$

> [!METHODE]
> L’équation de la corde fournit une expression affine à comparer à la fonction entre les deux abscisses. Le sens de l’inégalité vient ici de la concavité.

## Exercice 4 — Géométrie dans l’espace

**Rappel de cours.** Dans un repère orthonormé, le produit scalaire est la somme des produits des coordonnées correspondantes. Le volume d’un tétraèdre est le tiers du produit de l’aire d’une face par la distance du sommet opposé au plan de cette face.

### Q1

> [!INDICATION]
> Pour a, partir d’un sommet connu et suivre des arêtes qui ont même direction et même longueur que celles issues de $A$. Pour b, utiliser un des deux sommets et le vecteur qui les relie.

#### Solution

**a.** Les arêtes correspondantes donnent $\overrightarrow{DH}=\overrightarrow{AE}$. On augmente la cote de $D$ de $2$ pour obtenir **$H(0\,;3\,;2)$**. Puis $\overrightarrow{HG}=\overrightarrow{AB}$ fait augmenter l’abscisse de $5$. On obtient **$G(5\,;3\,;2)$**.

**b.** On prend $H$ comme point de passage. Le vecteur directeur $\overrightarrow{HG}$ a pour coordonnées $(5\,;0\,;0)$. À partir de $H$, seul le déplacement selon l’abscisse varie. Une représentation paramétrique de $(GH)$ est

$$
\boxed{\begin{cases}
x=5t \\
y=3 \\
z=2
\end{cases}}
$$

Le paramètre $t$ parcourt $\mathbb R$ pour décrire toute la droite. Les valeurs dans $[0\,;1]$ décrivent le segment $[GH]$.

### Q2

> [!INDICATION]
> Pour a, interpréter $k$ comme le paramètre du déplacement à partir de $H$.

> [!INDICATION]
> Pour b, déterminer d’abord $C$ dans la face $ABCD$. Soustraire les coordonnées du point de départ de chaque vecteur et appliquer la formule du produit scalaire.

> [!INDICATION]
> Pour c, traduire l’angle droit en $M$ en une équation. Le changement de variable $t=5k$ peut aider à factoriser.

#### Solution

**a.** La relation $\overrightarrow{HM}=k\overrightarrow{HG}$ signifie que l’on ajoute le vecteur de coordonnées $(5k\,;0\,;0)$ au point $H$. On trouve **$M(5k\,;3\,;2)$** pour $k\in[0\,;1]$.

**b.** Dans le rectangle $ABCD$, on a $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{AD}$. On en déduit $C(5\,;3\,;0)$. On soustrait les coordonnées de $A$ puis de $C$ à celles de $M$.

$$
\overrightarrow{AM}=\begin{pmatrix}
5k \\
3 \\
2
\end{pmatrix}
$$

$$
\overrightarrow{CM}=\begin{pmatrix}
5k-5 \\
0 \\
2
\end{pmatrix}
$$

Le produit scalaire s’obtient en multipliant les coordonnées de même rang et en additionnant.

$$
\overrightarrow{AM}\cdot\overrightarrow{CM}=5k(5k-5)+3\times 0+2\times 2
$$

$$
\boxed{\overrightarrow{AM}\cdot\overrightarrow{CM}=25k^2-25k+4}
$$

**c.** Les côtés de l’angle en $M$ sont portés par $\overrightarrow{MA}$ et $\overrightarrow{MC}$. Inverser le sens des deux vecteurs conserve le produit scalaire. L’angle est donc droit lorsque le produit calculé en b s’annule. Avec $t=5k$, le polynôme s’écrit $t^2-5t+4$. Les nombres $1$ et $4$ ont pour somme $5$. Leur produit vaut $4$. On obtient

$$
25k^2-25k+4=(5k-1)(5k-4)
$$

Les deux racines $\frac15$ et $\frac45$ appartiennent à $[0\,;1]$. Comme $M$ est de cote $2$, il est extérieur à la droite $(AC)$, de cote nulle. **L’angle en $M$ est droit pour $k=\frac15$ et pour $k=\frac45$.**

### Q3

> [!INDICATION]
> Pour a, regarder la coordonnée commune aux trois points du plan. Pour b, vérifier l’appartenance de $K$ à ce plan et examiner la direction de $\overrightarrow{MK}$.

> [!INDICATION]
> Pour c, choisir le triangle $ACD$ comme base. Repérer son angle droit et la hauteur relative à cette base.

#### Solution

On utilise désormais $M(1\,;3\,;2)$ comme demandé dans le sujet.

**a.** Les points $A(0\,;0\,;0)$, $C(5\,;3\,;0)$ et $D(0\,;3\,;0)$ ont tous une cote nulle. Ils sont non alignés car ils forment un triangle de la face rectangulaire $ABCD$. Le plan qu’ils déterminent est donc le plan de cote nulle.

$$
\boxed{(ACD)\colon z=0}
$$

**b.** Le point $K(1\,;3\,;0)$ est dans le plan $(ACD)$. Les coordonnées de $\overrightarrow{MK}$ sont $(0\,;0\,;-2)$. Ce vecteur est parallèle à l’axe des cotes, qui est perpendiculaire au plan $z=0$ dans le repère orthonormé. Ces deux conditions font de **$K$ le projeté orthogonal de $M$ sur $(ACD)$**. La distance $MK$ vaut $2$.

**c.** Les arêtes $[DA]$ et $[DC]$ sont perpendiculaires, donc l’angle en $D$ est droit. On a $AD=3$ et $DC=5$. Ainsi,

$$
\operatorname{Aire}(ACD)=\frac{AD\times DC}{2}
$$

$$
\operatorname{Aire}(ACD)=\frac{15}{2}
$$

La hauteur correspondant à cette base est $MK$. Le volume vaut donc

$$
V_{MACD}=\frac13\times\operatorname{Aire}(ACD)\times MK
$$

$$
V_{MACD}=\frac13\times\frac{15}{2}\times 2
$$

**Le volume du tétraèdre vaut $5$ unités de volume.**

### Q4

> [!INDICATION]
> Identifier la face du tétraèdre pour laquelle $DP$ est la hauteur relative. Le volume obtenu en Q3 peut servir à calculer cette hauteur.

> [!INDICATION]
> Pour l’aire de cette face, utiliser l’angle droit en $M$. Calculer les longueurs des côtés de l’angle droit à partir des coordonnées.

#### Solution

Avec $AMC$ comme base, la hauteur est $DP$ et le volume vaut toujours $5$. La base est un triangle rectangle en $M$. On calcule les longueurs des côtés de l’angle droit à partir des coordonnées de $M(1\,;3\,;2)$ et de $C(5\,;3\,;0)$.

$$
AM^2=1^2+3^2+2^2
$$

$$
CM^2=(-4)^2+0^2+2^2
$$

On en déduit $AM=\sqrt{14}$ et $CM=\sqrt{20}$. L’aire de la base vaut alors

$$
\operatorname{Aire}(AMC)=\frac{AM\times CM}{2}
$$

$$
\operatorname{Aire}(AMC)=\frac{\sqrt{14}\sqrt{20}}{2}
$$

$$
\operatorname{Aire}(AMC)=\sqrt{70}
$$

Avec cette base, la formule du volume donne

$$
5=\frac13\sqrt{70}\,DP
$$

On isole la hauteur.

$$
\boxed{DP=\frac{15}{\sqrt{70}}}
$$

La valeur approchée est $1{,}79284$. Ainsi, $DP$ mesure **$1{,}8$ unité de longueur au dixième près**.

> [!METHODE]
> Quand le volume d’un tétraèdre est connu, on peut calculer la distance d’un sommet au plan de la face opposée en divisant trois fois le volume par l’aire de cette face.

## Bilan

- **Probabilités.** Savoir passer de l’arbre à une probabilité conditionnelle et reconnaître l’indépendance des épreuves. Pour un seuil portant sur « au moins un », écrire l’événement contraire, passer au logarithme et vérifier les entiers de part et d’autre du seuil.
- **Suites.** Relier l’encadrement par récurrence, le signe de la différence et le théorème de convergence. Dans une récurrence multiplicative, les identités du logarithme peuvent mener à une relation affine, puis à une suite géométrique.
- **Fonctions.** Utiliser le signe de la première dérivée pour les variations, le théorème des valeurs intermédiaires pour l’existence d’une racine et la stricte monotonie pour son unicité. Pour une inégalité avec une droite joignant deux points de la courbe, exploiter la concavité.
- **Géométrie.** Choisir la face qui donne la hauteur recherchée. Une projection orthogonale se justifie en vérifiant à la fois l’appartenance du projeté au plan et la direction de la droite de projection.
