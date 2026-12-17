# Bac général Terminale — Mathématiques (spécialité) (mars) — Centres étrangers groupe I sujet 1, jour 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7b1db9a3407af68d97efe7807d0925c8e73015e3#diff-96aca21377cf2e06feb741e00b49c6b327b2f4a802b56accf717da8ee7c6465b) |

## Présentation du sujet

L’épreuve dure quatre heures. La calculatrice est autorisée en mode examen ou sans mémoire. Le QCM (5 points) porte sur les suites, la dérivation, les primitives, la dichotomie et le schéma de Bernoulli. L’exercice 2 (6 points) mobilise les probabilités conditionnelles, les suites et la loi binomiale. L’exercice 3 (6 points) combine produit scalaire, équations de plans et de droites, distance et volume. L’exercice 4 (3 points) demande de vérifier trois affirmations par une étude de fonction.

Au premier passage, traiter les questions directes, comme la dérivée du QCM et les coordonnées des milieux. Garder du temps pour rédiger la récurrence, calculer le projeté orthogonal et justifier le nombre de passages par le seuil. Sur la copie, le numéro et la lettre suffisent pour chaque item du QCM.

## Exercice 1 — QCM

En cas de blocage, lire une indication puis reprendre le calcul avant de consulter la solution.

### Q1

> [!INDICATION]
> Au dénominateur, quel terme devient prépondérant quand $n$ grandit ? Diviser le numérateur et le dénominateur par ce terme.

#### Solution

**Réponse c).** Dans le quotient $\dfrac{1+2^n}{3+5^n}$, on divise le numérateur et le dénominateur par $5^n$.

$$u_n=\frac{(1/5)^n+(2/5)^n}{3(1/5)^n+1}$$

**Rappel de cours.** Si $|q|<1$, alors $q^n$ tend vers zéro. Les puissances de bases $1/5$ et $2/5$ tendent donc vers zéro. Le numérateur tend vers zéro et le dénominateur vers un.

$$\boxed{\lim_{n\to+\infty}u_n=0}$$

### Q2

> [!INDICATION]
> Identifier les deux facteurs de $f(x)$ et écrire la dérivée de chacun avant d’appliquer la règle du produit.

#### Solution

**Réponse b).** Si $u$ et $v$ sont dérivables, la dérivée du produit est donnée par

$$(uv)'=u'v+uv'$$

Sur $]0\,;\,+\infty[$, les dérivées de $x^2$ et de $\ln x$ sont respectivement $2x$ et $1/x$. Ainsi,

$$f'(x)=2x\ln x+x^2\frac1x$$

Le second terme se simplifie en $x$. En factorisant par $x$,

$$\boxed{f'(x)=x(2\ln x+1)}$$

### Q3

> [!INDICATION]
> Lire le signe de $h$ jusqu’à l’abscisse $1$. Quelle dérivée ce signe permet-il d’étudier ?

> [!INDICATION]
> Utiliser le sens de variation de $H$ pour comparer $H(x)$ à $H(0)$ lorsque $x\leq 0$.

#### Solution

**Réponse a).** Le tableau indique que $h$ croît jusqu’à la valeur $h(1)=0$. Ainsi, $h$ est négative ou nulle sur $]-\infty\,;\,1]$.

Comme $H'=h$, la fonction $H$ décroît sur cet intervalle. Pour $x\leq 0$, on en déduit

$$H(x)\geq H(0)$$

La primitive est choisie de façon à vérifier $H(0)=0$. **Elle est donc positive sur $]-\infty\,;\,0]$.**

> [!METHODE]
> Le signe de la dérivée donne les variations de la primitive. Une valeur connue de la primitive sert ensuite de point de comparaison pour déterminer son signe.

### Q4

> [!INDICATION]
> Pour chaque script, repérer l’endroit où le milieu est calculé et la condition de poursuite de la boucle.

> [!INDICATION]
> Si $f(m)<0$ et que $f$ est strictement croissante, où se trouve $\alpha$ par rapport au milieu $m$ ? En déduire quelle borne doit être remplacée.

#### Solution

**Réponse attendue d).** Puisque $f$ est strictement croissante, si $f(m)<0$, la racine $\alpha$ est à droite du milieu. On conserve $[m\,;\,b]$. Si $f(m)\geq 0$, on conserve $[a\,;\,m]$.

À chaque tour, d) recalcule le milieu, conserve la racine dans l’intervalle et divise sa largeur par deux. Lorsque la boucle a fait au moins un tour, le milieu renvoyé est une extrémité de l’intervalle final. L’erreur est donc inférieure à $0{,}001$, puisque la largeur finale l’est.

Dans a), la mise à jour conserve la mauvaise moitié lorsque $f(m)$ est non nul. Dans b), le milieu reste fixe, ce qui peut bloquer la boucle au deuxième tour. Dans c), une largeur supérieure à $0{,}001$ empêche le premier tour.

Si la largeur initiale est inférieure à $0{,}001$, d) atteint `return m` avant d’avoir défini `m`. Voici une version qui renvoie le milieu des bornes finales et utilise la fonction `f` de l’énoncé.

```python
def racine(a, b):
    while b - a >= 0.001:
        milieu = (a + b) / 2
        if f(milieu) < 0:
            a = milieu
        else:
            b = milieu
    return (a + b) / 2
```

> [!METHODE]
> La preuve de la dichotomie établit que chaque intervalle contient encore la racine. La réduction de largeur assure l’arrêt et donne la précision.

### Q5

> [!INDICATION]
> Choisir le vert comme succès. Pour obtenir deux succès, compter les façons de placer l’unique boule bleue parmi les trois tirages.

#### Solution

**Réponse d).** La remise assure l’indépendance des tirages et conserve la même probabilité de tirer une boule verte, égale à $3/10$. Un ordre qui comporte deux vertes et une bleue a pour probabilité

$$\left(\frac{3}{10}\right)^2\frac{7}{10}$$

On additionne les probabilités des trois ordres, un pour chaque placement de la bleue.

$$p=\binom{3}{2}\left(\frac{3}{10}\right)^2\frac{7}{10}$$

$$\boxed{p=0{,}189}$$

## Exercice 2 — Partie A

On suit la même trottinette pendant plusieurs semaines. Dans l’arbre, les poids du second niveau donnent les probabilités de l’état futur sachant l’état actuel.

### Q1

> [!INDICATION]
> Dans quel état la trottinette est-elle à sa mise en service ? Pour calculer $p_2$, considérer les deux états possibles après une semaine.

#### Solution

À la mise en service, $B_0$ est certain. D’après la transition depuis le bon état,

$$\boxed{p_1=0{,}9}$$

Au bout de la première semaine, la trottinette peut être en bon état ou en mauvais état, de probabilités respectives $0{,}9$ et $0{,}1$. On utilise les probabilités totales pour additionner les chemins qui arrivent en bon état la deuxième semaine.

$$p_2=0{,}9\times 0{,}9+0{,}1\times 0{,}4$$

$$p_2=0{,}81+0{,}04$$

$$\boxed{p_2=0{,}85}$$

### Q2

> [!INDICATION]
> Placer d’abord les probabilités de transition données par l’énoncé. Les deux branches qui partent d’un même nœud ont des poids dont la somme vaut un.

#### Solution

Au premier niveau, $B_n$ a pour probabilité $p_n$ et son complémentaire a pour probabilité $1-p_n$. Au second niveau, on soustrait de un le poids de chacune des transitions vers le bon état pour obtenir celui de la transition vers le mauvais état. L’arbre complété se lit ainsi.

```text
Départ
├── p_n → B_n
│   ├── 0,9 → B_{n+1}
│   └── 0,1 → non B_{n+1}
└── 1 − p_n → non B_n
    ├── 0,4 → B_{n+1}
    └── 0,6 → non B_{n+1}
```

### Q3

> [!INDICATION]
> Suivre seulement les chemins qui se terminent par $B_{n+1}$. Calculer la probabilité de chacun à partir des poids de ses branches.

#### Solution

**Rappel de cours.** On multiplie les poids des branches d’un chemin pour obtenir sa probabilité. On additionne ensuite les probabilités de chemins incompatibles qui réalisent le même événement.

En additionnant les probabilités des deux chemins vers $B_{n+1}$, on obtient

$$p_{n+1}=p_n\times 0{,}9+(1-p_n)\times 0{,}4$$

$$p_{n+1}=(0{,}9-0{,}4)p_n+0{,}4$$

$$\boxed{p_{n+1}=0{,}5p_n+0{,}4}$$

Au rang $0$, le deuxième chemin a une probabilité nulle. On retrouve $p_1=0{,}9$.

### Q4.a

> [!INDICATION]
> Vérifier le seuil au rang initial. Dans l’étape d’hérédité, utiliser la relation liant $p_{n+1}$ à $p_n$ pour transmettre la borne.

#### Solution

**Initialisation.** On a $p_0=1$. La borne est donc vérifiée au rang $0$.

**Hérédité.** Supposons $p_n\geq 0{,}8$ pour un entier naturel $n$. La relation de récurrence donne

$$p_{n+1}-0{,}8=0{,}5(p_n-0{,}8)$$

Le membre de droite est positif ou nul par hypothèse. La borne est donc vérifiée au rang suivant.

Par récurrence, **pour tout entier naturel $n$, $p_n\geq 0{,}8$.**

### Q4.b

> [!INDICATION]
> Reformuler l’inégalité en pourcentage et expliciter ce que représente le rang $n$ dans ce contexte.

#### Solution

Une communication fidèle au modèle serait **« À chaque contrôle du lundi, une trottinette a au moins 80 % de chances d’être en bon état, quel que soit le nombre de semaines depuis sa mise en service. »**

Le pourcentage annoncé est une probabilité du modèle. La proportion observée peut varier d’un contrôle à l’autre.

### Q5.a

> [!INDICATION]
> Remplacer $u_{n+1}$ par sa définition, puis utiliser la relation entre $p_{n+1}$ et $p_n$. Chercher à retrouver $u_n$ sous forme factorisée.

#### Solution

La question 4.a a établi la relation entre les écarts successifs à $0{,}8$.

$$u_{n+1}=p_{n+1}-0{,}8$$

$$u_{n+1}=0{,}5(p_n-0{,}8)$$

$$u_{n+1}=0{,}5u_n$$

Le terme initial vaut

$$u_0=1-0{,}8$$

**La suite $(u_n)$ est géométrique de premier terme $0{,}2$ et de raison $0{,}5$.**

> [!METHODE]
> Si $p_{n+1}=ap_n+b$ avec $a\ne 1$, résoudre l’équation $\ell=a\ell+b$. Soustraire $\ell$ fait disparaître le terme constant de la relation entre les écarts successifs.

### Q5.b

> [!INDICATION]
> Écrire le terme général d’une suite géométrique qui commence au rang zéro, puis revenir à la définition de $u_n$.

#### Solution

**Rappel de cours.** Pour une suite géométrique de raison $q$ qui commence à $u_0$, on a

$$u_n=u_0q^n$$

$$\boxed{u_n=0{,}2(0{,}5)^n}$$

On ajoute $0{,}8$ à $u_n$ pour retrouver $p_n$.

$$\boxed{p_n=0{,}8+0{,}2(0{,}5)^n}$$

### Q5.c

> [!INDICATION]
> Dans l’expression de $p_n$, déterminer la limite de la puissance en comparant sa base à un.

#### Solution

La raison $0{,}5$ est strictement comprise entre zéro et un. La puissance $(0{,}5)^n$ tend donc vers zéro et l’écart à $0{,}8$ disparaît à la limite.

$$\boxed{\lim_{n\to+\infty} p_n=0{,}8}$$

Dans le modèle, la probabilité de bon état se rapproche de 80 % par valeurs supérieures.

## Exercice 2 — Partie B

On considère un lot de trottinettes à un instant donné. Le modèle pose une probabilité de bon état de $0{,}8$ pour chacune et l’indépendance de leurs états.

### Q1

> [!INDICATION]
> Pour chaque tirage, préciser ce qui constitue un succès, puis relever le nombre de tirages, la probabilité commune de succès et l’hypothèse d’indépendance.

#### Solution

Les 15 tirages assimilés à des tirages avec remise sont des épreuves de Bernoulli indépendantes. Le succès « une trottinette en bon état » a la même probabilité $0{,}8$ à chaque tirage. Puisque $X$ compte les succès,

$$\boxed{X\sim\mathcal B(15\,;\,0{,}8)}$$

### Q2

> [!INDICATION]
> Décrire la suite des résultats nécessaire pour que les 15 trottinettes soient en bon état. L’indépendance permet de calculer la probabilité de cette suite.

#### Solution

Les 15 tirages doivent réussir. L’indépendance donne le produit des 15 probabilités de succès.

$$P(X=15)=(0{,}8)^{15}$$

$$\boxed{P(X=15)\approx 0{,}03518}$$

Cela représente environ $3{,}52\,\%$.

### Q3

> [!INDICATION]
> Traduire « au moins 10 » en une liste de valeurs de $X$. La calculatrice peut aussi donner la probabilité de l’événement complémentaire.

#### Solution

Soit $A$ l’événement $X\geq 10$. Pour exactement $k$ succès, le coefficient binomial compte les choix de leurs positions. On additionne les termes pour les six nombres de succès admissibles.

$$P(A)=\sum_{k=10}^{15}\binom{15}{k}(0{,}8)^k(0{,}2)^{15-k}$$

Avec une fonction de répartition à la calculatrice, on utilise l’événement complémentaire $X\leq 9$.

$$P(A)=1-P(X\leq 9)$$

$$\boxed{P(X\geq 10)\approx 0{,}93895}$$

> [!PIEGE]
> Le cas de dix trottinettes en bon état fait partie de l’événement demandé. Le cumul à retrancher s’arrête donc à neuf.

### Q4

> [!INDICATION]
> Se placer dans une situation où l’on répète un grand nombre de fois le prélèvement d’un lot de 15.

#### Solution

L’espérance d’une loi binomiale de paramètres $n$ et $p$ est $np$, ici $15\times 0{,}8$. **Sur un grand nombre de lots de 15 trottinettes prélevés selon le modèle, on compte en moyenne environ 12 trottinettes en bon état par lot.**

## Exercice 3

Le repère orthonormé permet de calculer produits scalaires et longueurs à partir des coordonnées. Les arêtes latérales d’un prisme relient les points de la première base à leurs images par une même translation.

### Q1

> [!INDICATION]
> Lire les coordonnées de $B$ et de $E$ à partir des vecteurs du repère. Pour construire $F$, partir de $B$ et ajouter les coordonnées de $\overrightarrow{BF}$.

> [!INDICATION]
> Pour le milieu d’un segment, faire la moyenne des abscisses, puis celle des ordonnées et celle des cotes des extrémités.

#### Solution

Les longueurs portées par les axes donnent $B(4\,;\,0\,;\,0)$ et $E(0\,;\,0\,;\,8)$. Le vecteur $\overrightarrow{BF}$ vaut la moitié de $\overrightarrow{AE}$, soit $4\vec k$. Ainsi, $F(4\,;\,0\,;\,4)$.

Pour le milieu de $[EF]$, on calcule les trois moyennes des coordonnées.

$$\boxed{I(2\,;\,0\,;\,6)}$$

Pour le milieu de $[AE]$, on divise la cote de $E$ par deux.

$$\boxed{J(0\,;\,0\,;\,4)}$$

### Q2.a

> [!INDICATION]
> Retrouver le déplacement de $F$ à $G$ à l’aide des arêtes latérales du prisme.

> [!INDICATION]
> Choisir deux vecteurs non colinéaires dans le plan et calculer leur produit scalaire avec $\vec n$.

#### Solution

Le déplacement de $F$ à $G$ est $\overrightarrow{AD}$, soit $4\vec{\jmath}$. On a donc $G(4\,;\,4\,;\,4)$. En soustrayant les coordonnées du point de départ à celles du point d’arrivée, on obtient

$$\overrightarrow{IG}=\begin{pmatrix}2\\4\\-2\end{pmatrix}$$

$$\overrightarrow{IJ}=\begin{pmatrix}-2\\0\\-2\end{pmatrix}$$

La deuxième coordonnée de $\overrightarrow{IJ}$ est nulle et celle de $\overrightarrow{IG}$ est non nulle. Les deux vecteurs étant non nuls, ils sont non colinéaires. On calcule ensuite les produits scalaires avec $\vec n$.

$$\vec n\cdot\overrightarrow{IG}=-2+4-2$$

$$\vec n\cdot\overrightarrow{IJ}=2-2$$

Les deux produits scalaires valent zéro. **Le vecteur non nul $\vec n$ est normal au plan $(IGJ)$.**

> [!METHODE]
> Pour tester si un vecteur non nul est normal à un plan, vérifier son orthogonalité à deux directions non colinéaires de ce plan.

### Q2.b

> [!INDICATION]
> Dans une équation cartésienne du plan, utiliser les coordonnées du vecteur normal comme coefficients de $x$, $y$ et $z$. Quelle condition détermine le terme constant ?

#### Solution

**Rappel de cours.** Un plan de vecteur normal $(a\,;\,b\,;\,c)$ admet une équation de la forme $ax+by+cz+d=0$.

Pour $(IGJ)$, on écrit $-x+y+z+d=0$. En utilisant le point $J(0\,;\,0\,;\,4)$, on obtient

$$4+d=0$$

Une équation cartésienne du plan est donc

$$\boxed{-x+y+z-4=0}$$

### Q3

> [!INDICATION]
> À partir des coordonnées de $E$, utiliser la translation du prisme pour trouver celles de $H$. Chercher ensuite une direction perpendiculaire au plan.

#### Solution

Comme $\overrightarrow{EH}=\overrightarrow{AD}$, on ajoute $4$ à l’ordonnée de $E$ pour obtenir $H(0\,;\,4\,;\,8)$.

Le vecteur $\vec n$ dirige la droite $d$. Tout point $M$ de cette droite vérifie

$$\overrightarrow{HM}=s\vec n$$

On traduit cette relation coordonnée par coordonnée.

$$
\boxed{
\begin{cases}
x=-s\\
y=4+s\\
z=8+s
\end{cases}
}
$$

Le paramètre $s$ parcourt $\mathbb R$.

### Q4

> [!INDICATION]
> Le projeté $L$ appartient à deux ensembles déjà décrits par des équations. Écrire un point de $d$ à l’aide du paramètre, puis imposer son appartenance au plan.

#### Solution

La droite $d$ est la perpendiculaire au plan menée par $H$. Son intersection avec le plan est $L$. On reporte les coordonnées paramétrées de la droite dans l’équation du plan.

$$-(-s)+(4+s)+(8+s)-4=0$$

$$3s+8=0$$

$$s=-\frac83$$

Pour cette valeur de $s$, l’abscisse vaut $8/3$, l’ordonnée vaut $4-8/3$ et la cote vaut $8-8/3$. On retrouve **$L\left(\dfrac83\,;\,\dfrac43\,;\,\dfrac{16}3\right)$**.

### Q5

> [!INDICATION]
> Identifier le segment qui mesure la distance au plan. Sa longueur s’obtient en calculant une norme dans le repère orthonormé.

#### Solution

La distance de $H$ au plan est la longueur $HL$. La représentation paramétrique donne

$$\overrightarrow{HL}=-\frac83\vec n$$

Le repère est orthonormé, donc $\|\vec n\|=\sqrt3$. On multiplie cette norme par la valeur absolue du paramètre de $L$.

$$\boxed{HL=\frac{8\sqrt3}{3}}$$

La distance est exprimée en unités de longueur.

### Q6

> [!INDICATION]
> Quels sont les deux côtés qui forment l’angle de sommet $I$ ? Réutiliser les coordonnées des vecteurs déjà calculées.

#### Solution

Dans le repère orthonormé, le produit scalaire des deux vecteurs issus de $I$ est la somme des produits des coordonnées de même rang.

$$\overrightarrow{IG}\cdot\overrightarrow{IJ}=2(-2)+4\cdot 0+(-2)(-2)$$

Le produit scalaire est nul. Les deux vecteurs non nuls sont donc orthogonaux. **Le triangle $IGJ$ est rectangle en $I$.**

### Q7

> [!INDICATION]
> Choisir $IGJ$ comme base du tétraèdre. Quels côtés de ce triangle permettent de calculer son aire ? Quelle longueur donne la hauteur issue de $H$ ?

#### Solution

On calcule les longueurs des côtés de l’angle droit en prenant les normes des vecteurs issus de $I$.

$$IG=\sqrt{2^2+4^2+(-2)^2}$$

$$IG=2\sqrt6$$

$$IJ=\sqrt{(-2)^2+0^2+(-2)^2}$$

$$IJ=2\sqrt2$$

L’aire de la base est donc

$$\mathcal A_{IGJ}=\frac{(2\sqrt6)(2\sqrt2)}2$$

$$\mathcal A_{IGJ}=4\sqrt3$$

La hauteur associée à cette base est $HL$, calculée à la question 5.

$$V=\frac13\mathcal A_{IGJ}\,HL$$

$$V=\frac13(4\sqrt3)\frac{8\sqrt3}{3}$$

$$\boxed{V=\frac{32}{3}\ \text{unités de volume}}$$

## Exercice 4

L’effectif est donné en milliers de bactéries et le temps en heures. Les variations de la fonction donnent à la fois les phases d’évolution et le nombre de passages par un effectif donné.

### Q1

> [!INDICATION]
> Isoler le polynôme situé en exposant et utiliser la règle de dérivation d’une exponentielle composée.

> [!INDICATION]
> Dans la dérivée, le facteur exponentiel a un signe connu. Étudier le signe du facteur restant sur le domaine du temps.

#### Solution

On écrit $f(t)=\mathrm{e}^3-\mathrm{e}^{g(t)}$ avec $g(t)=-0{,}5t^2+t+2$. Le polynôme $g$ est dérivable et

$$g'(t)=1-t$$

La dérivée de $\mathrm{e}^{g(t)}$ vaut $g'(t)\mathrm{e}^{g(t)}$. Dans $f$, cette exponentielle est soustraite à une constante. On obtient

$$f'(t)=(t-1)\mathrm{e}^{g(t)}$$

Comme l’exponentielle est toujours strictement positive, $f'(t)$ a le signe de $t-1$. La fonction $f$ est strictement décroissante sur $[0\,;\,1]$ puis strictement croissante sur $[1\,;\,+\infty[$. **L’affirmation 1 est fausse. La population diminue pendant la première heure.**

### Q2

> [!INDICATION]
> Étudier la limite du polynôme dans l’exposant à l’aide de son terme de degré deux. Comparer ensuite la limite de $f$ au seuil exprimé en milliers.

#### Solution

Pour $t>0$, on peut factoriser $t^2$.

$$g(t)=t^2\left(-0{,}5+\frac1t+\frac2{t^2}\right)$$

La parenthèse tend vers $-0{,}5$ tandis que $t^2$ tend vers $+\infty$. Ainsi, $g(t)$ tend vers $-\infty$ et son exponentielle tend vers zéro.

$$\lim_{t\to+\infty}f(t)=\mathrm{e}^3$$

La quantité soustraite à $\mathrm{e}^3$ dans $f(t)$ est strictement positive, d’où

$$f(t)<\mathrm{e}^3$$

Cette borne correspond à environ $20\,086$ bactéries. Elle est inférieure à $21\,000$. **L’affirmation 2 est fausse. Le seuil de $21\,000$ bactéries est hors d’atteinte dans le modèle.**

### Q3

> [!INDICATION]
> Convertir $10\,000$ bactéries dans l’unité utilisée par la fonction. Repérer l’instant où $f$ change de sens de variation.

> [!INDICATION]
> Calculer les images de $0$, $1$ et $2$. Comparer chaque valeur au seuil, puis appliquer le théorème des valeurs intermédiaires sur chacun des deux intervalles.

#### Solution

Le nombre de bactéries vaut $10\,000$ exactement lorsque $f(t)=10$. La fonction est continue sur $[0\,;\,+\infty[$ et ses valeurs aux trois instants retenus sont

$$f(0)=\mathrm{e}^3-\mathrm{e}^2$$

$$f(1)=\mathrm{e}^3-\mathrm{e}^{5/2}$$

$$f(2)=\mathrm{e}^3-\mathrm{e}^2$$

À la calculatrice, les deux valeurs aux extrémités sont proches de $12{,}70$. Le minimum est proche de $7{,}90$. Le seuil de $10$ est entre ces valeurs.

Sur $[0\,;\,1]$, le théorème des valeurs intermédiaires garantit une solution dans $]0\,;\,1[$. La stricte décroissance sur cet intervalle assure son unicité.

Sur $[1\,;\,2]$, le même théorème donne une solution dans $]1\,;\,2[$. La stricte croissance sur $[1\,;\,+\infty[$ assure qu’elle est unique sur cette seconde branche. **L’affirmation 3 est vraie. La population atteint exactement deux fois l’effectif de $10\,000$.**

> [!METHODE]
> Pour compter les solutions d’une équation de seuil, découper le domaine en intervalles de stricte monotonie. Sur chacun, la continuité assure l’existence quand le seuil est compris entre les deux valeurs considérées, et la stricte monotonie assure l’unicité.

## Bilan

- Dans un arbre pondéré, multiplier le long d’un chemin et additionner les chemins incompatibles qui mènent à l’événement recherché. L’expression obtenue peut conduire à une suite géométrique après soustraction de la valeur d’équilibre.
- Avec une loi binomiale, préciser l’épreuve, le succès et l’indépendance. Traduire les mots « au moins » par une inégalité avant d’utiliser un cumul.
- Pour obtenir la hauteur d’un tétraèdre, tracer la perpendiculaire au plan de la base passant par le sommet opposé. Son intersection avec ce plan est le pied de la hauteur.
- Dans une étude de fonction, vérifier l’unité du seuil, déterminer les variations et séparer les arguments qui justifient l’existence et l’unicité d’une solution.
