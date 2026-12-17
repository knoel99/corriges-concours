# Bac général Terminale — Mathématiques (spécialité) (septembre) — Amérique du Sud sujet 2, jour 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5e17e85f794619ed304080dbdf6d63ab02d9e555#diff-234ca61c29733ff82726fa96cec18429f5ca4d066880606a88aefa666c1b34b9) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat choisit trois exercices sur quatre. Chacun vaut 7 points et le total est ramené sur 20. La calculatrice en mode examen ou sans mémoire est autorisée. Les traces de recherche sont prises en compte. Les quatre exercices sont corrigés ici.

- **Exercice 1 — Probabilités.** La répartition de la production et les taux de défaut donnent un arbre pondéré. Celui-ci sert à calculer une probabilité totale et une probabilité conditionnelle. La loi binomiale permet ensuite de fixer une taille maximale de lot, puis la moyenne pondérée donne le coût par composant.
- **Exercice 2 — Fonction logarithme.** On étudie d’abord les variations de $g$ et l’existence de ses zéros. Son signe donne ensuite les variations de $f$, dont la dérivée seconde permet d’étudier la convexité.
- **Exercice 3 — Suites.** On construit la relation de récurrence qui modélise la population, on trouve une formule explicite, puis on détermine un rang de franchissement par le calcul et par une boucle Python.
- **Exercice 4 — Géométrie dans l’espace.** Les coordonnées permettent de construire une équation de plan et un paramétrage de droite, puis de calculer une aire, un angle et une distance par projection.

L’arbre de probabilités, les premiers termes de la suite et les calculs de vecteurs sont des points de départ directs. La recherche des zéros de $g$ et la récurrence demandent davantage de rédaction. Avec environ 70 minutes par exercice, il reste une demi-heure pour le choix et la relecture. Essayez chaque question, puis ouvrez une indication en cas de blocage avant de reprendre la recherche.

## Exercice 1 — Partie A

Le premier étage de l’arbre répartit les composants selon leur chaîne. Chaque branche qui suit donne une probabilité **conditionnelle**, calculée sur la production de la chaîne déjà choisie.

**Rappel de cours.** Si $P(A)>0$, la probabilité de $B$ sachant $A$ se note $P_A(B)$. En multipliant les poids d’un chemin, on obtient la probabilité de l’intersection des événements qui le composent. On peut additionner les probabilités des chemins incompatibles qui aboutissent au même événement.

### Q1

> [!INDICATION]
> Repérez les deux informations successives dont on dispose sur un composant.

> [!INDICATION]
> Complétez d’abord la répartition entre les chaînes. À chaque nœud $C_i$, les poids des deux branches qui en partent doivent avoir pour somme 1.

#### Solution

La proportion de composants issus de la chaîne 3 vaut $1-0{,}5-0{,}3$, soit $0{,}2$. Sur chaque chaîne, la probabilité d’obtenir un composant sans défaut est le complément à 1 de la probabilité de défaut. On obtient l’arbre suivant, où « non D » désigne $\overline D$.

```text
Composant prélevé
├─ 0,5 : C₁
│  ├─ 0,01  : D
│  └─ 0,99  : non D
├─ 0,3 : C₂
│  ├─ 0,005 : D
│  └─ 0,995 : non D
└─ 0,2 : C₃
   ├─ 0,04  : D
   └─ 0,96  : non D
```

### Q2

> [!INDICATION]
> Repérez le chemin sur lequel la provenance et le défaut sont réalisés ensemble. Utilisez la règle de calcul du poids d’un chemin.

#### Solution

On multiplie les poids sur le chemin allant de la racine à $D$ en passant par $C_3$.

$$
\begin{aligned}
P(C_3\cap D) &= P(C_3)P_{C_3}(D) \\
            &= 0{,}2\times 0{,}04
\end{aligned}
$$

$$
\boxed{P(C_3\cap D)=0{,}008}
$$

Cette probabilité est calculée sur l’ensemble des composants prélevables.

### Q3

> [!INDICATION]
> Suivez tous les chemins qui se terminent par un défaut. Utilisez le fait qu’un composant possède une seule chaîne de provenance.

#### Solution

Les événements $C_1$, $C_2$ et $C_3$ forment une partition. Les trois intersections $C_i\cap D$ sont incompatibles et leur réunion est $D$. On additionne leurs probabilités avec la formule des probabilités totales.

$$
\begin{aligned}
P(D) &= \sum_{i=1}^3 P(C_i)P_{C_i}(D) \\
     &= 0{,}5\times 0{,}01+0{,}3\times 0{,}005+0{,}2\times 0{,}04 \\
     &= 0{,}005+0{,}0015+0{,}008.
\end{aligned}
$$

$$
\boxed{P(D)=0{,}0145}
$$

### Q4

> [!INDICATION]
> Quels composants forment le groupe de référence dans la formulation « un composant défectueux » ?

> [!INDICATION]
> Placez la probabilité du groupe de référence au dénominateur. Au numérateur, utilisez l’événement qui impose à la fois le défaut et la provenance.

#### Solution

Le composant prélevé étant défectueux, la probabilité demandée est $P_D(C_3)$.

$$
\begin{aligned}
P_D(C_3) &= \frac{P(C_3\cap D)}{P(D)} \\
         &= \frac{0{,}008}{0{,}0145}
\end{aligned}
$$

$$
\boxed{P_D(C_3)\approx 0{,}5517}
$$

Environ 55,17 % des composants défectueux proviennent donc de la chaîne 3.

> [!PIEGE]
> L’événement placé après « sachant » fixe la population de référence. Inverser les événements change le dénominateur et le sens de la probabilité.

## Exercice 1 — Partie B

Le modèle donne une loi binomiale pour le nombre de composants défectueux dans un lot. On calcule des probabilités dans un lot de taille fixée, puis on fait varier sa taille.

**Rappel de cours.** Les paramètres de la loi binomiale sont le nombre d’essais $n$ et la probabilité de succès $p$. Une configuration avec $k$ succès a pour probabilité $p^k(1-p)^{n-k}$.

Le coefficient $\binom{n}{k}$ compte les façons de placer les $k$ succès dans les $n$ essais. Ici, le succès désigne l’observation d’un défaut.

### Q1.a

> [!INDICATION]
> Déterminez le nombre de positions occupées par des pièces défectueuses et le nombre de positions occupées par des pièces sans défaut. Appliquez la formule binomiale.

#### Solution

La variable $X$ suit la loi binomiale de paramètres $20$ et $p=0{,}0145$. La probabilité d’avoir exactement trois composants défectueux vaut

$$
\begin{aligned}
P(X=3) &= \binom{20}{3}p^3(1-p)^{17} \\
       &= 1140\times 0{,}0145^3\times 0{,}9855^{17}.
\end{aligned}
$$

$$
\boxed{P(X=3)\approx 0{,}0027}
$$

Le facteur $1140$ compte les choix des trois positions défectueuses parmi les vingt.

### Q1.b

> [!INDICATION]
> Écrivez la probabilité du cas où toutes les pièces sont sans défaut.

> [!INDICATION]
> Utilisez l’événement contraire pour calculer la probabilité d’en observer au moins une qui soit défectueuse.

#### Solution

Obtenir zéro composant défectueux a pour probabilité $(1-p)^{20}$.

$$
P(X=0)=0{,}9855^{20}
$$

$$
\boxed{P(X=0)\approx 0{,}7467}
$$

L’événement « au moins un composant défectueux » est le complémentaire de « aucun composant défectueux ».

$$
P(X\geq 1)=1-0{,}9855^{20}
$$

$$
\boxed{P(X\geq 1)\approx 0{,}2533}
$$

> [!METHODE]
> Gardez l’expression exacte lorsque vous calculez la probabilité d’un événement à partir de celle de son contraire. Arrondissez le résultat final.

### Q2

> [!INDICATION]
> Écrivez la probabilité d’un lot sans défaut en fonction de sa taille. Étudiez l’effet d’une pièce supplémentaire sur cette probabilité.

> [!INDICATION]
> Testez la taille proposée et la taille immédiatement supérieure. Le sens de variation permet ensuite de conclure pour toutes les autres tailles.

#### Solution

La probabilité d’obtenir un lot de $n$ composants sans défaut est

$$
q_n=0{,}9855^n.
$$

La suite $(q_n)$ est strictement décroissante puisque ses termes sont strictement positifs et que sa raison est comprise strictement entre 0 et 1. On calcule

$$
q_{11}\approx 0{,}8516
$$

$$
q_{12}\approx 0{,}8392.
$$

Pour toute taille $n\leq 11$, on a $q_n\geq q_{11}$. La probabilité dépasse alors strictement $0{,}85$. Pour toute taille $n\geq 12$, on a $q_n\leq q_{12}$, qui est inférieur à $0{,}85$. **Le directeur a raison. Onze composants est la taille maximale d’un lot qui respecte son exigence.**

## Exercice 1 — Partie C

On cherche un coût par composant pour l’ensemble de la production. Les coûts de fabrication s’appliquent à des proportions différentes de pièces.

### Q1

> [!INDICATION]
> Associez chaque coût à la proportion de composants pour laquelle il s’applique, puis calculez la moyenne pondérée.

#### Solution

Soit $Y$ le coût en euros d’un composant prélevé au hasard. Les poids de la moyenne sont les proportions de production des trois chaînes.

$$
\mathbb E(Y)=15P(C_1)+12P(C_2)+9P(C_3)
$$

$$
\mathbb E(Y)=15\times 0{,}5+12\times 0{,}3+9\times 0{,}2
$$

**Le coût moyen de fabrication est de 12,90 € par composant.**

On retrouverait la même valeur en calculant le coût de 100 composants répartis en 50, 30 et 20 pièces entre les trois chaînes, puis en divisant par 100.

## Exercice 2 — Partie A · Étude d’une fonction auxiliaire g

On étudie les variations de $g$ pour repérer ses zéros et connaître son signe sur tout le domaine. La partie B réutilise ce signe.

**Rappel de cours.** Sur $]0;+\infty[$, le logarithme est dérivable et sa dérivée vaut $1/x$. Une dérivée strictement positive sur l’intérieur d’un intervalle donne une fonction strictement croissante sur cet intervalle, lorsque la fonction est continue sur l’intervalle. Une dérivée strictement négative donne une fonction strictement décroissante.

### Q1

> [!INDICATION]
> Remplacez l’argument de la fonction par 1, puis par $e$. Utilisez les valeurs usuelles du logarithme en ces deux points.

#### Solution

Comme $\ln(1)=0$ et $\ln(e)=1$, on obtient

$$
\boxed{g(1)=0}
$$

$$
\begin{aligned}
g(e) &= 2(e-1)-e \\
     &= e-2.
\end{aligned}
$$

En particulier, **$g(e)=e-2>0$**.

### Q2

> [!INDICATION]
> Isolez le produit qui fait intervenir le logarithme. Sa limite se traite par croissance comparée.

> [!INDICATION]
> Posez $t=1/x$ pour vous ramener à la limite de $\ln(t)/t$ en $+\infty$.

#### Solution

Pour $x>0$, posons $t=1/x$. Quand $x$ tend vers $0^+$, $t$ tend vers $+\infty$. On peut écrire

$$
x\ln(x)=-\frac{\ln(t)}{t}.
$$

La croissance comparée donne $\lim_{t\to+\infty}\frac{\ln(t)}{t}=0$, donc $x\ln(x)$ tend vers 0. Comme $2(x-1)$ tend vers $-2$, on obtient

$$
\boxed{\lim_{x\to 0^+}g(x)=-2}
$$

### Q3

> [!INDICATION]
> Appliquez la formule de dérivation d’un produit à $x\ln(x)$.

> [!INDICATION]
> Comparez $\ln(x)$ à 1 en utilisant la croissance du logarithme.

#### Solution

Pour $x>0$, la dérivation du produit $x\ln(x)$ donne

$$
g'(x)=2-\left(\ln(x)+x\frac{1}{x}\right).
$$

$$
\boxed{g'(x)=1-\ln(x)}
$$

Le logarithme est strictement croissant et vaut 1 en $e$. Ainsi, $g'$ est positive sur $]0;e[$, nulle en $e$ et négative sur $]e;+\infty[$. Avec la limite admise en $+\infty$, le tableau est le suivant.

$$
\begin{array}{c|ccccc}
x & 0^+ & & e & & +\infty \\
\hline
g'(x) & & + & 0 & - & \\
g(x) & -2 & \nearrow & e-2 & \searrow & -\infty
\end{array}
$$

### Q4

> [!INDICATION]
> Séparez l’étude sur les deux intervalles de monotonie. L’un d’eux contient déjà un zéro calculé.

> [!INDICATION]
> Sur la branche décroissante, cherchez deux abscisses où les valeurs sont de signes opposés. Utilisez la continuité pour l’existence et la stricte monotonie pour l’unicité.

#### Solution

Sur $]0;e]$, la fonction $g$ est strictement croissante. Comme $g(1)=0$, le nombre 1 est l’unique solution sur cet intervalle.

Sur $[e;+\infty[$, la fonction est continue et strictement décroissante. Elle part de $g(e)>0$ et tend vers $-\infty$. On peut donc choisir un réel $b>e$ tel que $g(b)<0$.

Le théorème des valeurs intermédiaires sur $[e;b]$ donne un zéro $\alpha$. La stricte décroissance assure son unicité sur $[e;+\infty[$.

La calculatrice donne

$$
g(4{,}92)\approx 0{,}000922
$$

$$
g(4{,}93)\approx -0{,}005021.
$$

**Les deux solutions sont $1$ et $\alpha$**, avec l’encadrement d’amplitude $0{,}01$ suivant.

$$
\boxed{\alpha\in\left]4{,}92\,;4{,}93\right[}
$$

> [!METHODE]
> Pour obtenir un encadrement au centième, testez deux centièmes consécutifs. Des signes opposés encadrent un zéro par continuité. La preuve d’unicité identifie ce zéro à la solution cherchée.

### Q5

> [!INDICATION]
> Placez les deux zéros dans l’ordre. Utilisez le sens de variation de chaque branche pour savoir de quel côté la fonction est positive.

#### Solution

Sur la branche croissante, les valeurs sont négatives avant $1$ et positives après $1$ jusqu’en $e$. Sur la branche décroissante, elles restent positives jusqu’à $\alpha$, puis deviennent négatives. Les deux portions positives se rejoignent en $e$, où $g(e)>0$.

$$
\begin{array}{c|ccccc}
x & ]0;1[ & 1 & ]1;\alpha[ & \alpha & ]\alpha;+\infty[ \\
\hline
\text{Signe de } g(x) & - & 0 & + & 0 & -
\end{array}
$$

## Exercice 2 — Partie B · Étude de la fonction f

La dérivée de $f$ relie cette partie à l’étude de $g$. Le calcul suffit pour établir les variations et la convexité.

**Rappel de cours.** Le signe de $f'$ commande les variations de $f$. Une dérivée seconde positive sur un intervalle donne la convexité de $f$ sur cet intervalle. Une dérivée seconde négative donne la concavité. Un changement de convexité détermine un point d’inflexion sur la courbe.

### Q1

> [!INDICATION]
> Factorisez les deux termes qui contiennent un facteur $x$. Étudiez ensuite la limite du produit obtenu, puis celle du terme restant.

#### Solution

On factorise les deux premiers termes.

$$
f(x)=x(3-\ln(x))-2\ln(x).
$$

En $+\infty$, le facteur $3-\ln(x)$ tend vers $-\infty$. Le produit avec $x$ tend donc vers $-\infty$, de même que $-2\ln(x)$. Ainsi,

$$
\boxed{\lim_{x\to+\infty} f(x)=-\infty}
$$

> [!METHODE]
> Si les termes d’une somme divergent en sens opposés, cherchez un facteur commun. Étudiez ensuite le signe et la limite de chacun des facteurs obtenus.

### Q2.a

> [!INDICATION]
> Dérivez le produit du terme du milieu. Mettez ensuite les termes de la dérivée au même dénominateur pour reconnaître la fonction auxiliaire.

#### Solution

Pour tout $x>0$, on dérive puis on met au même dénominateur.

$$
\begin{aligned}
f'(x) &= 3-(\ln(x)+1)-\frac{2}{x} \\
      &= \frac{2x-x\ln(x)-2}{x} \\
      &= \frac{2(x-1)-x\ln(x)}{x}.
\end{aligned}
$$

$$
\boxed{f'(x)=\frac{g(x)}{x}}
$$

### Q2.b

> [!INDICATION]
> Étudiez le signe du dénominateur dans l’expression de la dérivée. Quel tableau pouvez-vous réutiliser ?

> [!INDICATION]
> Calculez la valeur de la fonction aux abscisses où la dérivée s’annule, puis placez les limites aux bornes du domaine.

#### Solution

Le dénominateur $x$ est strictement positif. La dérivée $f'$ a donc le signe de $g$ étudié dans la partie A. On utilise la limite admise en $0^+$ et celle calculée en $+\infty$.

On a $f(1)=3$. L’égalité $g(\alpha)=0$ donne $\alpha\ln(\alpha)=2(\alpha-1)$. En remplaçant dans $f$, on obtient $f(\alpha)=\alpha+2-2\ln(\alpha)$.

$$
\begin{array}{c|ccccccc}
x & 0^+ & & 1 & & \alpha & & +\infty \\
\hline
f'(x) & & - & 0 & + & 0 & - & \\
f(x) & +\infty & \searrow & 3 & \nearrow & f(\alpha) & \searrow & -\infty
\end{array}
$$

Lorsque la dérivée passe d’un signe négatif à un signe positif, on obtient un minimum local, ici en 1. Le changement inverse donne un maximum local en $\alpha$.

### Q3

> [!INDICATION]
> Étudiez le signe du numérateur de la dérivée seconde. Repérez un éventuel changement de convexité et calculez l’ordonnée correspondante.

#### Solution

Puisque $x^2$ est strictement positif, $f''(x)$ a le signe de $2-x$.

La fonction est **convexe sur $]0;2]$ et concave sur $[2;+\infty[$**. La dérivée seconde change de signe en 2, où la courbe possède donc un point d’inflexion. Comme $f(2)=6-4\ln(2)$, ses coordonnées sont

$$
\boxed{\left(2\,;6-4\ln(2)\right)}
$$

> [!PIEGE]
> Pour établir un point d’inflexion, vérifiez le changement de convexité de part et d’autre de l’abscisse. L’ordonnée se calcule avec $f$ elle-même.

## Exercice 3 — Suites

Le rang $0$ désigne le début de 2020. Passer au rang suivant revient à modéliser une année complète, baisse et réintroduction comprises.

**Rappel de cours.** Une valeur d’équilibre $L$ d’une relation $u_{n+1}=a u_n+b$ vérifie $L=aL+b$. L’étude de l’écart $u_n-L$ fait disparaître le terme constant.

Une suite géométrique de raison $q$ et de premier terme $v_0$ a pour terme général $v_0q^n$.

### Q1

> [!INDICATION]
> Transformez la baisse annuelle en coefficient multiplicateur. Suivez ensuite l’ordre chronologique de la baisse et de la réintroduction.

#### Solution

En début d’année $2020+n$, la population compte $u_n$ individus selon le modèle. La baisse annuelle de 10 % multiplie l’effectif par $0{,}9$. La réintroduction de 100 individus a lieu ensuite, d’où

$$
\boxed{u_{n+1}=0{,}9u_n+100}
$$

### Q2

> [!INDICATION]
> Appliquez la relation de récurrence à l’effectif de départ. Réutilisez la valeur obtenue pour calculer l’effectif un an plus tard.

#### Solution

À partir de $u_0=2\,000$, on obtient

$$
\begin{aligned}
u_1 &= 0{,}9\times 2\,000+100 \\
    &= \boxed{1\,900}.
\end{aligned}
$$

$$
\begin{aligned}
u_2 &= 0{,}9\times 1\,900+100 \\
    &= \boxed{1\,810}.
\end{aligned}
$$

Ces deux valeurs modélisent l’effectif au début de 2021 et de 2022, dans cet ordre.

### Q3

> [!INDICATION]
> Écrivez la propriété avec les deux indices qui se suivent. Vérifiez-la au rang de départ avec les valeurs déjà calculées.

> [!INDICATION]
> Appliquez la transformation $x\mapsto 0{,}9x+100$ à chacun des trois membres de l’encadrement. Vérifiez son effet sur le sens des inégalités et sur la borne inférieure.

#### Solution

Posons $\mathcal P(n)$ la propriété $1\,000<u_{n+1}\leq u_n$.

**Initialisation.** Les valeurs $u_1=1\,900$ et $u_0=2\,000$ vérifient $\mathcal P(0)$.

**Hérédité.** Supposons la propriété vraie au rang $n$. Multiplier par $0{,}9$, puis ajouter 100, conserve l’ordre. Cette transformation fixe 1 000, puisque $0{,}9\times 1\,000+100=1\,000$.

En l’appliquant aux trois membres de l’encadrement, on obtient $1\,000<u_{n+2}\leq u_{n+1}$. C’est la propriété $\mathcal P(n+1)$.

**Par récurrence, pour tout entier naturel $n$, on a** $1\,000<u_{n+1}\leq u_n$.

> [!METHODE]
> Pour conserver un encadrement par récurrence, repérez une transformation strictement croissante qui permet de passer au rang suivant. Une borne fixe par cette transformation se retrouve à la même place dans l’encadrement.

### Q4

> [!INDICATION]
> Déduisez de la question précédente un sens de variation et une borne valable pour tous les rangs.

#### Solution

La question 3 donne $u_{n+1}\leq u_n$ et $u_{n+1}>1\,000$ pour tout $n$. Comme $u_0=2\,000$, la suite est décroissante et minorée par $1\,000$ dès son premier terme. **Elle converge d’après le théorème de convergence des suites monotones.**

### Q5.a

> [!INDICATION]
> Écrivez $v_{n+1}$ à partir de sa définition et remplacez $u_{n+1}$ par la relation de récurrence.

> [!INDICATION]
> Factorisez le coefficient de $u_n$ pour retrouver un multiple de $u_n-1\,000$.

#### Solution

Pour tout entier naturel $n$,

$$
\begin{aligned}
v_{n+1} &= u_{n+1}-1\,000 \\
        &= 0{,}9u_n+100-1\,000 \\
        &= 0{,}9(u_n-1\,000) \\
        &= 0{,}9v_n.
\end{aligned}
$$

**La suite $(v_n)$ est géométrique de raison $0{,}9$** et son premier terme vaut $1\,000$.

La borne $1\,000$ est aussi une valeur d’équilibre de la relation. D’une année à l’autre, l’écart à cet effectif est multiplié par le même facteur.

### Q5.b

> [!INDICATION]
> Exprimez le terme de rang $n$ de la suite géométrique à partir de son terme de rang 0. Revenez ensuite à l’effectif $u_n$.

#### Solution

Le terme général de la suite géométrique est $v_n=1\,000\times 0{,}9^n$. Comme $u_n=v_n+1\,000$, on obtient

$$
\boxed{u_n=1\,000(1+0{,}9^n)}
$$

### Q5.c

> [!INDICATION]
> Utilisez la limite d’une puissance lorsque sa base est strictement comprise entre 0 et 1. Traduisez le résultat dans le contexte de la réserve.

#### Solution

Comme $0{,}9$ est strictement compris entre 0 et 1, $0{,}9^n$ tend vers 0.

$$
\boxed{\lim_{n\to+\infty}u_n=1\,000}
$$

**Selon le modèle, l’effectif de la population se rapproche de 1 000 individus à long terme**, en restant au-dessus de cet effectif.

### Q6.a

> [!INDICATION]
> Isolez la puissance qui dépend de $n$ dans l’inégalité à résoudre.

> [!INDICATION]
> Prenez le logarithme, puis isolez l’exposant en tenant compte du signe du coefficient par lequel vous divisez.

#### Solution

D’après la formule explicite de $u_n$, la condition $u_n\leq 1\,020$ équivaut à

$$
0{,}9^n\leq \frac{1\,020-1\,000}{1\,000}.
$$

Le quotient vaut $0{,}02$. Le logarithme étant strictement croissant, il vient $n\ln(0{,}9)\leq\ln(0{,}02)$. Or $\ln(0{,}9)<0$, donc la condition équivaut à

$$
n\geq \frac{\ln(0{,}02)}{\ln(0{,}9)}.
$$

Le quotient vaut environ $37{,}1299$. **Le plus petit entier qui convient est 38**, ce qui correspond au début de l’année 2058.

On peut contrôler le franchissement avec les deux rangs successifs. L’effectif modélisé vaut environ $1\,020{,}28$ au rang 37 et $1\,018{,}25$ au rang 38.

### Q6.b

> [!INDICATION]
> À chaque test de la boucle, associez le nombre d’années écoulées à l’effectif du même rang. Organisez les deux mises à jour pour passer ensemble à l’année suivante.

> [!INDICATION]
> Écrivez la condition de continuation à partir de la condition d’arrêt. Examinez le cas où l’effectif atteint exactement le seuil.

#### Solution

Pour obtenir un effectif strictement inférieur à $S$, la boucle continue tant que l’effectif courant est supérieur ou égal à $S$. Le coefficient $0{,}9$ est représenté par la fraction exacte $9/10$.

```python
from fractions import Fraction

def population(S):
    n = 0
    u = 2000
    while u >= S:
        u = Fraction(9, 10) * u + 100
        n = n + 1
    return n
```

Au départ, `u` contient $u_0$. Comme chaque tour applique la récurrence et augmente `n` d’une unité, avant chaque test `u` contient $u_n$.

Puisque la suite converge vers $1\,000$ et que $S>1\,000$, un rang vérifie $u_n<S$. La boucle s’arrête au premier de ces rangs, éventuellement 0 si l’effectif initial est déjà strictement sous le seuil. Avec le seuil de 1 020, la fonction retourne 38.

Pour la convention $u_n\leq S$ employée en Q6.a, le test de boucle devient `while u > S:`.

> [!PIEGE]
> Le signe choisi dans le test détermine si un effectif exactement égal au seuil déclenche l’arrêt. Écrivez la condition d’arrêt en toutes lettres avant de traduire sa négation dans la boucle.

## Exercice 4 — Géométrie dans l’espace

Les coordonnées servent à établir les directions des droites, une normale au plan et les mesures du triangle. Les mêmes vecteurs interviennent à plusieurs questions.

**Rappel de cours.** Dans un repère orthonormé, le produit scalaire est la somme des produits des coordonnées de même rang. Un vecteur non nul orthogonal à deux directions non colinéaires d’un plan est normal à ce plan. Un projeté orthogonal sur un plan est l’intersection de ce plan avec la droite perpendiculaire menée depuis le point à projeter.

### Q1.a

> [!INDICATION]
> Calculez deux vecteurs partant du même sommet. Testez la proportionnalité de toutes leurs coordonnées.

#### Solution

On calcule les coordonnées des deux vecteurs.

$$
\overrightarrow{AB}=\begin{pmatrix}6\\-4\\-2\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}2\\-4\\-6\end{pmatrix}
$$

Les deuxièmes coordonnées, égales et non nulles, imposeraient un coefficient de proportionnalité égal à 1. Les premières coordonnées diffèrent. Les vecteurs sont donc non colinéaires et **les points $A$, $B$ et $C$ ne sont pas alignés**.

### Q1.b

> [!INDICATION]
> Traduisez par deux produits scalaires l’orthogonalité avec les directions trouvées à la question précédente.

#### Solution

Le repère étant orthonormé, les produits scalaires avec $\vec n$ se calculent ainsi.

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AB} &= 6-8+2 \\
                               &= 0
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AC} &= 2-8+6 \\
                               &= 0.
\end{aligned}
$$

Le vecteur $\vec n$ est non nul et orthogonal à deux vecteurs non colinéaires du plan. **Il est donc normal au plan $(ABC)$.**

### Q1.c

> [!INDICATION]
> Utilisez les coordonnées du vecteur normal comme coefficients de $x$, $y$ et $z$. Le passage par un point connu donne le terme constant.

#### Solution

Le vecteur normal donne une équation de la forme $x+2y-z+d=0$. Le point $A$ appartient au plan, donc $0+2\times 8-6+d=0$. On en déduit $d=-10$.

$$
\boxed{(ABC)\colon x+2y-z-10=0}
$$

### Q2.a

> [!INDICATION]
> Prenez un point connu de la droite comme point de départ et faites varier un multiple d’un vecteur directeur.

#### Solution

Le vecteur directeur $\overrightarrow{DE}$ a pour coordonnées $(6;6;-6)$. On peut prendre le vecteur de coordonnées $(1;1;-1)$ comme directeur et partir de $D(0;0;6)$. On obtient la représentation paramétrique suivante, avec $t\in\mathbb R$.

$$
\boxed{
\begin{cases}
x=t \\
y=t \\
z=6-t
\end{cases}
}
$$

### Q2.b

> [!INDICATION]
> Calculez les trois coordonnées du milieu. Déterminez le paramètre à l’aide d’une de ces coordonnées et vérifiez les deux autres avec la même valeur.

#### Solution

Les moyennes des coordonnées de $B$ et de $C$ donnent $I(4;4;2)$. La première coordonnée impose le paramètre $t=4$. Avec cette valeur, l’ordonnée vaut bien 4 et la cote vaut 2. **Donc le milieu appartient à $(DE)$.**

### Q3.a

> [!INDICATION]
> Comparez les carrés des longueurs des trois côtés. Leurs expressions se calculent directement à partir des coordonnées.

#### Solution

Dans le repère orthonormé, on obtient

$$
\begin{aligned}
AB^2 &= 6^2+(-4)^2+(-2)^2 \\
     &= 56
\end{aligned}
$$

$$
\begin{aligned}
AC^2 &= 2^2+(-4)^2+(-6)^2 \\
     &= 56
\end{aligned}
$$

$$
\begin{aligned}
BC^2 &= (-4)^2+0^2+(-4)^2 \\
     &= 32.
\end{aligned}
$$

Les deux côtés de même longueur sont $[AB]$ et $[AC]$. **Le triangle $ABC$ est isocèle en $A$.**

### Q3.b

> [!INDICATION]
> Prenez $[BC]$ comme base et cherchez quelle propriété du triangle permet d’identifier la hauteur correspondante.

> [!INDICATION]
> Utilisez le milieu $I$ pour obtenir un triangle rectangle dans lequel calculer la longueur de cette hauteur.

#### Solution

Le triangle est isocèle en $A$ et $I$ est le milieu de la base $[BC]$. La médiane $[AI]$ fournit donc la hauteur. Le théorème de Pythagore dans le triangle $AIB$, rectangle en $I$, donne

$$
\begin{aligned}
AI^2 &= AB^2-\frac{BC^2}{4} \\
     &= 56-\frac{32}{4} \\
     &= 48.
\end{aligned}
$$

La base mesure $BC=4\sqrt 2$ et la hauteur $AI=4\sqrt 3$.

$$
\begin{aligned}
\mathcal A(ABC) &= \frac{BC\times AI}{2} \\
                &= \frac{4\sqrt 2\times 4\sqrt 3}{2}.
\end{aligned}
$$

**L’aire du triangle vaut $8\sqrt 6$ unités d’aire.**

> [!METHODE]
> Dans un triangle isocèle, le segment qui relie le sommet principal au milieu de la base fournit la hauteur. En géométrie analytique, on peut aussi chercher cette hauteur en vérifiant l’orthogonalité par un produit scalaire.

### Q3.c

> [!INDICATION]
> Appliquez la formule en coordonnées du produit scalaire aux deux vecteurs issus de $A$.

#### Solution

$$
\begin{aligned}
\overrightarrow{AB}\cdot\overrightarrow{AC} &= 6\times 2+(-4)\times(-4)+(-2)\times(-6) \\
&= \boxed{40}.
\end{aligned}
$$

### Q3.d

> [!INDICATION]
> Exprimez le même produit scalaire avec les deux longueurs et le cosinus de l’angle formé en $A$. Réglez la calculatrice en degrés pour l’application numérique.

#### Solution

Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ forment l’angle en $A$. En utilisant leur produit scalaire et leurs normes, on obtient

$$
\begin{aligned}
\cos(\widehat{CAB}) &= \frac{\overrightarrow{AB}\cdot\overrightarrow{AC}}{AB\times AC} \\
                    &= \frac{40}{56} \\
                    &= \frac{5}{7}.
\end{aligned}
$$

Le calcul de l’arccosinus en degrés donne

$$
\boxed{\widehat{CAB}\approx 44{,}4^\circ}
$$

L’angle géométrique en $A$ est compris entre $0^\circ$ et $180^\circ$. Sur cet intervalle, le cosinus détermine une seule mesure.

### Q4

> [!INDICATION]
> Établissez que $H$ se trouve dans le plan, puis montrez que la droite qui le relie à $O$ est perpendiculaire au plan.

> [!INDICATION]
> Pour l’orthogonalité, comparez $\overrightarrow{OH}$ à la normale connue. La distance cherchée se déduit alors d’une norme.

#### Solution

Les coordonnées de $H$ vérifient l’équation du plan, puisque

$$
\frac{5}{3}+2\times\frac{10}{3}-\left(-\frac{5}{3}\right)=10.
$$

Ainsi $H\in(ABC)$. De plus, $\overrightarrow{OH}=\frac{5}{3}\vec n$. La droite $(OH)$ est donc perpendiculaire au plan. **Le point $H$ est le projeté orthogonal de $O$ sur $(ABC)$.**

La distance de $O$ au plan est la longueur $OH$.

$$
OH=\frac{5}{3}\sqrt{1^2+2^2+(-1)^2}
$$

**La distance vaut $\dfrac{5\sqrt 6}{3}$ unités de longueur.**

Pour tout autre point $M$ du plan, le triangle $OHM$ est rectangle en $H$. Le théorème de Pythagore donne alors $OM^2=OH^2+HM^2$. La plus courte distance est donc réalisée en $H$.

## Bilan

- **Probabilités.** Repérer la population de référence, multiplier le long d’un chemin, puis additionner les chemins compatibles avec l’événement recherché. Pour la binomiale, savoir calculer une probabilité ponctuelle et utiliser l’événement contraire. La comparaison de deux tailles consécutives dans l’exercice 1, partie B, est un modèle de question de seuil.
- **Fonctions.** Revoir la dérivation d’un produit, les limites liées au logarithme et le théorème des valeurs intermédiaires. Dans l’exercice 2, partie A, la fonction $g$ a deux zéros. Sur $[e;+\infty[$, elle est continue et prend des valeurs de signes opposés. Elle y admet donc un zéro, unique sur cet intervalle car elle y est strictement décroissante. Le signe du quotient obtenu en partie B se ramène ensuite au signe de son numérateur.
- **Suites.** Savoir rédiger l’initialisation et l’hérédité, décaler une suite par sa valeur d’équilibre et résoudre une inégalité faisant intervenir une puissance. Pour relier la question 6.a à la boucle de la question 6.b, vérifiez au brouillon ce que représentent le compteur et l’effectif avant chaque test.
- **Géométrie.** Revoir les coordonnées d’un vecteur et d’un milieu, le produit scalaire, les paramètres d’une droite et l’équation d’un plan. Les deux vérifications de la question 4 de l’exercice 4 se retrouvent dans toute recherche de projeté orthogonal sur un plan.
