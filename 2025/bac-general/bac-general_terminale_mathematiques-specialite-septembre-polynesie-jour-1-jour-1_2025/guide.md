# Bac général Terminale — Mathématiques (spécialité) — Polynésie, septembre 2025, jour 1 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/204da465f361be35eece1c0c00e5457f9374c456#diff-becc3fc924b1bc2d79981b895a058fe4c270e5520d5f47e99807eb8371540862) |

## Présentation du sujet

L’épreuve dure quatre heures et comprend quatre exercices indépendants de cinq points. La calculatrice en mode examen ou de type collège sans mémoire est autorisée. Prévoir cinquante minutes par exercice laisse du temps pour reprendre les raisonnements longs et relire.

- L’exercice 1 part d’un arbre pondéré, puis combine la loi binomiale, les moments d’une somme et l’inégalité de Bienaymé–Tchebychev.
- L’exercice 2 compare une équation différentielle affine et un modèle logistique. La dérivée première donne la vitesse d’évolution de la population, dont la variation dépend de la dérivée seconde.
- L’exercice 3 commence par une simulation Python. La preuve de convergence s’appuie sur une récurrence, puis une équation permet de déterminer la limite.
- L’exercice 4 demande de justifier cinq affirmations à l’aide d’une intégration par parties, des coefficients binomiaux et de calculs dans l’espace.

L’arbre, les applications numériques et le test d’appartenance à une droite sont des points d’entrée rapides. Soignez la récurrence et la traduction de l’événement auquel appliquer Bienaymé–Tchebychev. En cas de blocage, lisez l’indication et reprenez la recherche avant de consulter la solution.

## Exercice 1 · Partie A

**Rappel de cours.** Dans un arbre pondéré, les probabilités des branches issues d’un même nœud ont pour somme $1$. Le produit des probabilités le long d’un chemin donne la probabilité de l’intersection correspondante. Si plusieurs chemins disjoints réalisent un événement, on additionne leurs probabilités.

### Q1

> [!INDICATION]
> Séparez d’abord les jeunes selon la formation choisie, puis selon l’issue de la première tentative. Complétez chaque paire de branches avec la probabilité de l’événement contraire.

#### Solution

La probabilité de choisir la formation classique est $1-0{,}16$, soit $0{,}84$. Pour chaque formation, on calcule de même la probabilité d’un échec par complément. La notation « non » indique l’événement contraire.

```text
Départ
├── 0,16 → A
│   ├── 0,747 → R
│   └── 0,253 → non R
└── 0,84 → non A
    ├── 0,568 → R
    └── 0,432 → non R
```

### Q2

> [!INDICATION]
> Pour a), repérez tous les chemins qui se terminent par $R$. Appliquez la formule des probabilités totales en prenant le choix de la formation comme partition.

> [!INDICATION]
> Pour b), convertissez la probabilité arrondie en pourcentage et précisez la population à laquelle ce taux s’applique.

#### Solution

**a.** Les événements $A\cap R$ et $\overline A\cap R$ sont disjoints et leur réunion est $R$. On obtient

$$P(R)=P(A)P_A(R)+P(\overline A)P_{\overline A}(R)$$

$$P(R)=0{,}16\times0{,}747+0{,}84\times0{,}568$$

$$\boxed{P(R)=0{,}59664}$$

**b.** Le résultat exact correspond à $59{,}664\,\%$. Avec la probabilité arrondie à $0{,}597$, **environ 59,7 % des jeunes considérés obtiennent leur permis dès la première tentative**, toutes formations confondues.

### Q3

> [!INDICATION]
> Identifiez le groupe dans lequel le jeune est choisi. Cherchez ensuite, dans l’arbre, le chemin qui représente à la fois la formation demandée et l’appartenance à ce groupe.

#### Solution

Le jeune est choisi parmi ceux qui ont réussi à la première tentative, donc on cherche $P_R(A)$. Le chemin passant par $A$ puis $R$ donne

$$P(A\cap R)=P(A)P_A(R)$$

$$P_R(A)=\frac{P(A\cap R)}{P(R)}$$

Avec $P(R)$ arrondie comme demandé,

$$P_R(A)\approx\frac{0{,}16\times0{,}747}{0{,}597}$$

$$\boxed{P_R(A)\approx0{,}200}$$

Environ **20,0 % des jeunes ayant obtenu le permis à la première tentative** ont suivi la conduite accompagnée.

> [!METHODE]
> Dans une probabilité conditionnelle, le dénominateur est la probabilité du groupe au sein duquel on choisit. L’intersection au numérateur repère les cas favorables dans ce groupe.

### Q4

> [!INDICATION]
> Remplacez les probabilités du premier niveau de l’arbre par $p$ et $1-p$. Gardez les taux de réussite par formation.

> [!INDICATION]
> Développez l’expression du taux global et traduisez le verbe « dépasse » par une inégalité stricte.

#### Solution

Soit $p$ la proportion de jeunes qui choisissent la conduite accompagnée. Par pondération des deux taux de réussite,

$$P(R)=0{,}747p+0{,}568(1-p)$$

$$P(R)=0{,}568+0{,}179p$$

Pour dépasser $0{,}70$, il faut et il suffit que $0{,}179p>0{,}132$. Le coefficient $0{,}179$ est positif, donc la condition est

$$\boxed{p>\frac{132}{179}}$$

Le seuil exact correspond à environ **73,743 %**.

> [!PIEGE]
> Conservez le quotient exact dans l’inégalité. À l’égalité avec ce quotient, le taux global atteint précisément $70\,\%$.

## Exercice 1 · Partie B

**Rappel de cours.** Une loi binomiale modélise un nombre de succès dans une répétition indépendante d’épreuves de Bernoulli de même paramètre. Dans une somme de variables aléatoires, les espérances s’additionnent toujours. Les variances s’additionnent lorsque les variables sont indépendantes.

### Q1

> [!INDICATION]
> Définissez le succès d’une épreuve, comptez les répétitions et relevez l’hypothèse reliant les épreuves.

#### Solution

Pour chacun des dix candidats en conduite accompagnée, le succès de l’épreuve de Bernoulli est l’obtention du permis au premier passage, de probabilité $0{,}747$. Les dix épreuves sont indépendantes et $X$ compte les succès. Ainsi,

$$\boxed{X\sim\mathcal B(10\,;0{,}747)}$$

### Q2

> [!INDICATION]
> Écrivez les valeurs entières de $X$ qui correspondent à « au moins six ». Repérez ensuite l’événement qu’une fonction de probabilité cumulée peut calculer directement.

#### Solution

Soit $S$ l’événement où au moins six candidats réussissent. Le cas de six réussites est inclus dans $S$, donc son complément est $X\le5$. Avec $p=0{,}747$,

$$P(S)=1-\sum_{k=0}^{5}\binom{10}{k}p^k(1-p)^{10-k}$$

$$\boxed{P(S)\approx0{,}918}$$

Pour les dix candidats en conduite accompagnée, la probabilité qu’au moins six obtiennent leur permis du premier coup est d’environ **91,8 %**.

### Q3

> [!INDICATION]
> Utilisez les formules de l’espérance et de la variance d’une loi binomiale en reprenant ses deux paramètres.

#### Solution

Avec $n=10$ et $p=0{,}747$, la formule $E(X)=np$ donne

$$E(X)=10\times0{,}747$$

$$\boxed{E(X)=7{,}47}$$

La formule $V(X)=np(1-p)$ fait aussi intervenir la probabilité d’un échec, $1-p=0{,}253$. On trouve

$$V(X)=10\times0{,}747\times0{,}253$$

$$\boxed{V(X)=1{,}88991}$$

Au millième, $V(X)\approx1{,}890$.

Sur un grand nombre de groupes comparables de dix candidats, on attend en moyenne $7{,}47$ réussites par groupe.

### Q4

> [!INDICATION]
> Pour a), réunissez les deux groupes et utilisez les valeurs admises de $E(Y)$ et $V(Y)$. Repérez l’hypothèse qui autorise l’addition des variances.

> [!INDICATION]
> Pour b), représentez les deux seuils autour de $E(Z)$. Cherchez une distance à la moyenne qui permette de majorer la probabilité des deux queues en une seule application de l’inégalité.

#### Solution

**a.** En réunissant les deux groupes, on obtient **$Z=X+Y$**. Par linéarité de l’espérance,

$$E(Z)=7{,}47+22{,}53$$

$$\boxed{E(Z)=30}$$

L’indépendance admise de $X$ et $Y$ donne $V(Z)=V(X)+V(Y)$. Par conséquent,

$$V(Z)=1{,}88991+9{,}81$$

$$\boxed{V(Z)=11{,}69991}$$

Au millième, $V(Z)\approx11{,}700$.

**b.** Les seuils $20$ et $40$ sont chacun à une distance de $10$ de l’espérance. L’événement demandé correspond à $\lvert Z-30\rvert>10$, donc il est inclus dans $D=\{\lvert Z-30\rvert\ge10\}$. L’inégalité de Bienaymé–Tchebychev majore la probabilité de $D$ par la variance divisée par le carré du seuil.

$$P(D)\le\frac{V(Z)}{10^2}$$

Comme ce majorant vaut $0{,}1169991$, **la probabilité demandée est inférieure à $0{,}12$.**

> [!METHODE]
> Les effectifs concernés vont jusqu’à 19 et reprennent à 41. L’écart à 30 est donc d’au moins 11, ce qui donne aussi le majorant $\frac{11{,}69991}{121}$, environ $0{,}097$.

## Exercice 2 · Partie A — Modèle 1

**Rappel de cours.** Pour $y'=ay+b$ avec $a\ne0$, la solution constante vaut $-b/a$. On s’y ramène en retranchant cette constante à $y$, puis on résout l’équation homogène et on applique la condition initiale.

### Q1

> [!INDICATION]
> Cherchez une valeur constante dont la dérivée est nulle et qui annule le second membre.

> [!INDICATION]
> Écrivez l’équation satisfaite par la différence entre $y$ et cette solution constante. Déterminez la constante de l’exponentielle avec la valeur initiale.

#### Solution

Une solution constante $c$ doit vérifier

$$0{,}05c-0{,}5=0$$

On obtient $c=10$. La fonction $w=y-10$ satisfait alors $w'=0{,}05w$, donc

$$w(x)=Ce^{0{,}05x}$$

La condition $y(0)=50$ impose $w(0)=40$, donc $C=40$. La solution cherchée est

$$\boxed{y(x)=10+40e^{0{,}05x}}$$

### Q2

> [!INDICATION]
> Convertissez chaque date en nombre d’années écoulées depuis 2000. Évaluez le modèle avec ces nombres et comparez à chaque effectif recensé.

#### Solution

L’année 2005 correspond à $x=5$, d’où

$$y(5)=10+40e^{0{,}25}$$

$$
\begin{array}{c|r|r|r}
\text{Année} & x\ \text{(ans)} & \text{Effectif recensé} & \text{Effectif modélisé au centième}\\
\hline
2000 & 0 & 50 & 50{,}00\\
2005 & 5 & 64 & 61{,}36\\
2010 & 10 & 80 & 75{,}95\\
2015 & 15 & 100 & 94{,}68
\end{array}
$$

La valeur de 2000 coïncide avec le recensement, comme l’impose la condition initiale. **Le modèle sous-estime les trois effectifs suivants.** En 2015, l’écart est d’environ $5{,}32$ individus.

## Exercice 2 · Partie B — Modèle 2

Le modèle logistique est donné par une formule explicite. **Rappel de cours.** Le signe de $f'$ donne le sens de variation de $f$. Le signe de $f''$ donne celui de $f'$ et permet aussi d’étudier la convexité de $f$.

### Q1

> [!INDICATION]
> Évaluez la formule en $0$. Pour vérifier l’équation, simplifiez d’abord le facteur $1-0{,}00125f(x)$ en réduisant au même dénominateur.

> [!INDICATION]
> Comparez le produit obtenu avec l’expression de la dérivée donnée en ligne 2.

#### Solution

En $0$, l’exponentielle vaut 1, d’où $f(0)=800/(1+15)$ et **$f(0)=50$**.

Le dénominateur $1+15e^{-0{,}05x}$ est positif sur $\mathbb R$, où la même expression définit un prolongement de $f$.

Comme $0{,}00125\times800=1$, la réduction au même dénominateur donne

$$1-0{,}00125f(x)=\frac{15e^{-0{,}05x}}{1+15e^{-0{,}05x}}$$

On multiplie par $0{,}05 f(x)$. Au numérateur, le produit $0{,}05\times800\times15$ vaut $600$.

$$0{,}05f(x)\bigl(1-0{,}00125f(x)\bigr)=\frac{600e^{-0{,}05x}}{(1+15e^{-0{,}05x})^2}$$

Cette fraction coïncide avec $f'(x)$ donné à la ligne 2. **La formule vérifie l’équation $(E_2)$ et la condition initiale.**

### Q2

> [!INDICATION]
> Écrivez l’année demandée comme une durée après 2000. Calculez l’effectif avec cette durée et arrondissez le résultat final.

#### Solution

De 2000 à 2050, il s’écoule 50 ans. On remplace donc $x$ par $50$.

$$f(50)=\frac{800}{1+15e^{-2{,}5}}$$

$$f(50)\approx358{,}54$$

Le modèle estime l’effectif à **359 individus en 2050** après arrondi à l’unité.

### Q3

> [!INDICATION]
> Étudiez d’abord le terme exponentiel du dénominateur. Interprétez ensuite la limite finie comme une propriété de la courbe et comme une prévision à long terme.

#### Solution

L’exposant $-0{,}05x$ tend vers $-\infty$, donc

$$\lim_{x\to+\infty}e^{-0{,}05x}=0$$

Le dénominateur tend vers $1$, d’où

$$\boxed{\lim_{x\to+\infty} f(x)=800}$$

La droite **$y=800$ est une asymptote horizontale** à la courbe $C$ en $+\infty$. À long terme, le modèle prévoit que **l’effectif se rapproche de 800 individus**. À toute date finie, le dénominateur est supérieur à $1$ et l’effectif modélisé reste inférieur à $800$.

### Q4

> [!INDICATION]
> Examinez le signe des facteurs du numérateur et du dénominateur dans la formule de $f'$.

#### Solution

$$f'(x)=\frac{600e^{-0{,}05x}}{(1+15e^{-0{,}05x})^2}$$

Le numérateur est strictement positif et le dénominateur est le carré d’un nombre non nul. On a donc $f'(x)>0$ sur l’intervalle d’étude, ce qui établit la **stricte croissance de $f$ sur $[0\,;+\infty[$**.

### Q5

> [!INDICATION]
> Isolez l’exponentielle. Utilisez la croissance du logarithme, puis vérifiez le signe du coefficient par lequel vous divisez.

#### Solution

La condition de départ est $15e^{-0{,}05x}-1\ge0$. En ajoutant $1$ puis en divisant par $15$, on obtient la condition équivalente

$$e^{-0{,}05x}\ge\frac1{15}$$

Le logarithme est strictement croissant sur $]0\,;+\infty[$. La condition équivaut donc à

$$-0{,}05x\ge\ln\left(\frac1{15}\right)$$

Le terme de droite vaut $-\ln(15)$. En divisant par le nombre négatif $-0{,}05$, on inverse le sens de l’inégalité, d’où

$$\boxed{x\le20\ln(15)}$$

### Q6

> [!INDICATION]
> Pour a), repérez dans $f''$ le seul facteur dont le signe peut changer. Évaluez ensuite $f$ à l’abscisse où ce facteur s’annule.

> [!INDICATION]
> Pour b), étudiez les variations de la fonction qui représente la vitesse. Convertissez l’abscisse du changement de variation en durée depuis 2000.

#### Solution

**a.** Posons $a=20\ln(15)$. La dérivée seconde s’écrit

$$f''(x)=\frac{30e^{-0{,}05x}}{(1+15e^{-0{,}05x})^3}\bigl(15e^{-0{,}05x}-1\bigr)$$

Le premier facteur est strictement positif. Le signe de $f''$ et la convexité suivent donc de la question 5.

$$
\begin{array}{c|c|c}
\text{Intervalle} & \text{Signe de } f'' \text{ à l’intérieur} & \text{Convexité de } f\\
\hline
{[0\,;a]} & \text{Positif} & \text{Convexe}\\
{[a\,;+\infty[} & \text{Négatif} & \text{Concave}
\end{array}
$$

Le changement de signe de $f''$ en $a$ donne un unique point d’inflexion. Comme $15e^{-0{,}05a}=1$, on a $f(a)=800/2$. Le point d’inflexion est **$I\bigl(20\ln(15)\,;400\bigr)$**.

**b.** La vitesse de croissance est $f'$ et sa dérivée est $f''$. La vitesse augmente sur $[0\,;a]$ et diminue sur $[a\,;+\infty[$. Or

$$a\approx54{,}16$$

**La direction a raison.** La hausse de la vitesse dure environ $54{,}16$ ans après 2000, puis la vitesse décroît à partir de ce seuil, situé vers 2054.

> [!PIEGE]
> Séparez l’évolution de l’effectif et celle de sa vitesse de croissance. Après le point d’inflexion, $f'$ diminue en restant positive. L’effectif continue donc d’augmenter, de plus en plus lentement.

## Exercice 3 · Partie A — Exploitation de programmes Python

### Q1

> [!INDICATION]
> Comptez le nombre de passages dans la boucle, puis vérifiez que le terme initial est ajouté à la liste avant la première mise à jour.

#### Solution

On utilise le logarithme népérien `log` du module `math`.

```python
from math import log


def suite(k):
    L = []
    u = 5
    for i in range(k):
        L.append(u)
        u = 2 + log(u**2 - 3)
    return L
```

Au début du passage d’indice `i`, `u` contient $u_i$ et la liste contient les $i$ termes précédents.

Après les $k$ passages, la liste contient **les $k$ premiers termes, de $u_0$ à $u_{k-1}$**. Pour $k=0$, la fonction renvoie une liste vide.

### Q2

> [!INDICATION]
> Comparez les termes consécutifs, puis regardez leur écart à mesure que les indices augmentent.

#### Solution

Les neuf valeurs affichées augmentent, avec des écarts qui se resserrent. On conjecture que **$(u_n)$ est croissante** et **converge vers une limite proche de $5{,}164$**.

### Q3

> [!INDICATION]
> Identifiez la condition exacte qui fait passer `c` de `1` à `0`. Vérifiez en particulier le comportement lorsque deux nombres calculés sont égaux.

#### Solution

La variable `c` passe de `1` à `0` en cas de baisse stricte. L’affichage `1` signifie que chaque valeur calculée est inférieure ou égale à la suivante. **Il est compatible avec la conjecture de croissance.**

> [!PIEGE]
> En cas d’égalité, la comparaison `L[i] > L[i + 1]` vaut `False` et `c` reste inchangé. Ce test porte sur les valeurs approchées d’un préfixe fini de la suite. La preuve pour tous les rangs se fait par récurrence.

## Exercice 3 · Partie B — Étude de la convergence de la suite $(u_n)$

**Rappel de cours.** Pour une relation de la forme $u_{n+1}=g(u_n)$, une fonction $g$ croissante conserve l’ordre entre deux termes auxquels on l’applique. Une suite croissante et majorée converge.

### Q1

> [!INDICATION]
> Utilisez la formule de dérivation de $\ln(v(x))$ en vérifiant le signe de son argument sur l’intervalle étudié.

#### Solution

Sur $[2\,;+\infty[$, $x^2-3$ vaut au moins $1$. La formule de dérivation du logarithme donne

$$g'(x)=\frac{2x}{x^2-3}$$

Pour $x\ge2$, les deux termes de la fraction sont strictement positifs. **La fonction $g$ est strictement croissante sur $[2\,;+\infty[$.**

### Q2

> [!INDICATION]
> Pour a), calculez $u_1$ et vérifiez les bornes au rang $0$. Dans l’hérédité, appliquez $g$ à l’inégalité entre deux termes consécutifs, puis comparez $g(u_{n+1})$ à $g(6)$.

> [!INDICATION]
> Pour b), relisez l’encadrement du point de vue du sens de variation et de l’existence d’un majorant.

#### Solution

**a.** Soit $\mathcal P_n$ la propriété $4\le u_n\le u_{n+1}\le6$.

**Initialisation.** On a $u_0=5$ et

$$u_1=2+\ln(22)$$

Comme $e^3<22$ et $22<e^4$, la croissance de $\ln$ donne $5<u_1<6$. Ainsi $\mathcal P_0$ est vraie.

**Hérédité.** Supposons $\mathcal P_n$ vraie. En particulier, $u_{n+1}\ge4$. Les deux termes $u_n$ et $u_{n+1}$ appartiennent au domaine de $g$.

La croissance de $g$ appliquée à $u_n\le u_{n+1}$ donne

$$g(u_n)\le g(u_{n+1})$$

Cela donne $u_{n+1}\le u_{n+2}$. La même croissance, appliquée à $u_{n+1}\le6$, entraîne

$$u_{n+2}\le g(6)$$

On a $g(6)=2+\ln(33)$ et $33<e^4$, donc $g(6)<6$. Les trois inégalités de $\mathcal P_{n+1}$ sont établies. Par récurrence, **$\mathcal P_n$ est vraie pour tout $n\in\mathbb N$**.

**b.** L’inégalité $u_n\le u_{n+1}$ établit la croissance. Les termes sont tous inférieurs ou égaux à $6$. Le théorème de convergence des suites monotones permet de conclure que **$(u_n)$ converge**.

## Exercice 3 · Partie C — Étude de la valeur de la limite

**Rappel de cours.** Une fonction continue qui prend des valeurs de signes opposés aux extrémités d’un segment s’annule entre elles. Si elle y est strictement monotone, le zéro est unique sur ce segment.

### Q1

> [!INDICATION]
> Pour a), repérez dans le tableau de la page 7 les intervalles où $f$ est strictement monotone.

> [!INDICATION]
> Pour b), testez la borne gauche du domaine et recherchez à la calculatrice un changement de signe sur la branche décroissante.

#### Solution

**a.** On peut vérifier les variations données dans le tableau de la page 7 en dérivant $f$. Pour $x\ge2$,

$$f'(x)=\frac{2x}{x^2-3}-1$$

$$f'(x)=\frac{(3-x)(x+1)}{x^2-3}$$

Sur le domaine, $x+1$ et $x^2-3$ sont positifs. La dérivée a donc le signe de $3-x$. La fonction est strictement croissante sur $[2\,;3]$ et strictement décroissante sur $[3\,;+\infty[$.

On calcule $f(2)=0$, car le logarithme porte sur $1$. La croissance stricte montre que $2$ est l’unique zéro de $f$ sur $[2\,;3]$ et que $f(3)>0$. D’après le calcul de la partie B,

$$f(6)=\ln(33)-4$$

Cette valeur est négative. La continuité de $f$ sur $[3\,;6]$ donne par le théorème des valeurs intermédiaires un zéro dans $]3\,;6[$. La décroissance stricte garantit son unicité sur toute la branche $[3\,;+\infty[$. **Il y a donc exactement deux solutions**, notées $\alpha<\beta$.

**b.** La première est **$\alpha=2$**. Pour encadrer la seconde,

$$f(5{,}1641)\approx 2{,}09\times 10^{-5}$$

$$f(5{,}1642)\approx -3{,}54\times 10^{-5}$$

La solution $\beta$ se trouve entre $5{,}1641$ et $5{,}1642$, d’où son arrondi au millième.

$$\boxed{\beta\approx5{,}164}$$

### Q2

> [!INDICATION]
> Passez à la limite dans la relation de récurrence en invoquant la continuité de $g$. Utilisez ensuite l’encadrement de la partie B pour choisir parmi les racines obtenues.

#### Solution

D’après l’encadrement de la partie B, la limite $\ell$ appartient à $[4\,;6]$.

La suite décalée $(u_{n+1})$ converge vers $\ell$. Comme $g$ est continue en $\ell$, la relation $u_{n+1}=g(u_n)$ donne

$$\ell=g(\ell)$$

On a ainsi $f(\ell)=0$ puisque $f(x)=g(x)-x$. Parmi les deux solutions, seule $\beta$ appartient à $[4\,;6]$. On en déduit

$$\boxed{\ell=\beta}$$

Au millième, la limite est **$5{,}164$**.

## Exercice 4

Chaque verdict doit être justifié. En géométrie, vérifiez qu’un même paramètre produit les trois coordonnées d’un point de la droite.

### Q1

> [!INDICATION]
> Appliquez une intégration par parties. Choisissez le facteur dont la dérivée se simplifie et celui dont la primitive est un polynôme.

#### Solution

On pose $u(x)=\ln(x)$ et $v'(x)=x$. Avec $u'(x)=1/x$ et $v(x)=x^2/2$, le produit $u'v$ se simplifie en $x/2$.

L’intégration par parties donne

$$\int_1^e x\ln(x)\,\mathrm{d}x=\left[\frac{x^2}{2}\ln(x)\right]_1^e-\frac12\int_1^e x\,\mathrm{d}x$$

Après calcul de la dernière primitive,

$$\int_1^e x\ln(x)\,\mathrm{d}x=\left[\frac{x^2}{2}\ln(x)-\frac{x^2}{4}\right]_1^e$$

Le crochet prend la valeur $e^2/4$ en $e$ et la valeur $-1/4$ en $1$. On obtient

$$\boxed{\int_1^e x\ln(x)\,\mathrm{d}x=\frac{e^2+1}{4}}$$

**L’affirmation 1 est vraie.**

### Q2

> [!INDICATION]
> Développez les deux coefficients binomiaux avec des factorielles. Regardez l’effet des facteurs placés devant les coefficients.

#### Solution

La formule des coefficients binomiaux s’applique avec la convention $0!=1$. À gauche, le facteur $n$ complète $(n-1)!$ en $n!$.

$$n\binom{n-1}{k-1}=\frac{n!}{(k-1)!(n-k)!}$$

Au membre de droite, le facteur $k$ se simplifie avec celui de $k!=k(k-1)!$. Il reste

$$k\binom nk=\frac{n!}{(k-1)!(n-k)!}$$

**L’affirmation 2 est vraie.**

> [!METHODE]
> On retrouve cette identité en comptant les groupes de $k$ personnes parmi $n$ avec un responsable désigné. Choisir le responsable d’abord donne le membre de gauche. Constituer le groupe avant de désigner son responsable donne le membre de droite.

### Q3

> [!INDICATION]
> Déduisez le paramètre de l’abscisse de $A$, puis contrôlez les deux autres coordonnées avec ce même paramètre.

#### Solution

L’abscisse de $A$ impose $t+1=-1$, donc $t=-2$. Pour ce paramètre, l’ordonnée et la cote sont

$$2t+1=-3$$

$$-t=2$$

On obtient le point $A(-1\,;-3\,;2)$. **L’affirmation 3 est vraie.**

### Q4

> [!INDICATION]
> Écrivez les égalités des coordonnées d’un éventuel point commun en gardant un paramètre pour chaque droite. Résolvez les deux premières égalités et testez ensuite la troisième.

#### Solution

L’égalité des abscisses et celle des ordonnées imposent respectivement

$$t+1=2t'-1$$

$$2t+1=-t'+2$$

On remplace $t$ par $2t'-2$ dans la seconde égalité.

$$4t'-3=-t'+2$$

Les deux égalités imposent $t'=1$ et $t=0$. Pour ces paramètres, la cote sur $d$ vaut $0$ et celle sur $d'$ vaut $2$. Les cotes sont distinctes, donc **l’affirmation 4 est fausse**.

### Q5

> [!INDICATION]
> Calculez les coordonnées du milieu de $[AB]$ et vérifiez qu’il appartient à $P$. Comparez ensuite $\overrightarrow{AB}$ à un vecteur normal donné par l’équation de $P$.

#### Solution

Le milieu de $[AB]$ s’obtient en faisant la moyenne des coordonnées de $A$ et de $B$. Il s’agit de $M(-3\,;-4\,;4)$, et

$$2(-3)-4-2(4)+18=0$$

Le milieu appartient donc à $P$. Les coefficients de $x$, $y$ et $z$ dans l’équation donnent un vecteur normal.

$$\vec n=\begin{pmatrix}2\\1\\-2\end{pmatrix}$$

En soustrayant les coordonnées de $A$ à celles de $B$, on obtient

$$\overrightarrow{AB}=\begin{pmatrix}-4\\-2\\4\end{pmatrix}$$

$$\overrightarrow{AB}=-2\vec n$$

La droite $(AB)$ est donc orthogonale à $P$. Les deux conditions de la définition du plan médiateur sont vérifiées. **L’affirmation 5 est vraie.**

## Bilan

- Pour choisir une probabilité conditionnelle, identifiez d’abord le groupe de référence. Pour encadrer une probabilité à l’aide de la variance, écrivez l’événement en termes de distance à l’espérance.
- Dans un modèle d’évolution, repérez à quelle année correspond $x=0$. Lisez le sens de variation de l’effectif sur le signe de $f'$, et celui de la vitesse sur le signe de $f''$.
- Pour une suite récurrente, réutilisez la monotonie de la fonction dans la récurrence. Gardez l’encadrement obtenu pour identifier ensuite la racine qui peut être la limite.
- Dans l’espace, vérifiez les trois coordonnées pour un point commun. Pour un plan médiateur, contrôlez le passage par le milieu et la colinéarité de sa normale avec le vecteur qui dirige le segment.
