# Bac général Terminale — Mathématiques (spécialité) (septembre) — Métropole, Antilles-Guyane sujet 2, jour 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/41f3e4cd866acc2398981b23898167e1b430ad6b#diff-652ac98a186b6bbcec4e7e29a60b7ef18af345dc9ed3750ffe4d245209299a9a) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat choisit trois exercices parmi les quatre proposés. Chacun vaut sept points et le total des trois est ramené sur vingt. Une calculatrice en mode examen actif ou une calculatrice sans mémoire de type collège est autorisée. Les traces de recherche sont prises en compte.

- **Exercice 1, Q1 à Q10.** L’arbre de probabilités permet de retrouver la répartition des types de vélos, puis de calculer le prix moyen d’une location. La dernière question passe à un échantillon de trente clients et à une loi binomiale.
- **Exercice 2, Q11 à Q16.** Six choix uniques portent sur la nature d’une suite, l’exécution d’un programme Python, la convexité et la vérification d’une primitive. Le QCM demande le numéro de chaque question et la lettre choisie, sans justification. Le corrigé explicite les calculs.
- **Exercice 3, Q17 à Q26.** L’étude d’une fonction logarithmique sert à prouver qu’une suite converge et à déterminer sa limite. La partie C étudie le maximum d’une fonction dépendant d’un paramètre.
- **Exercice 4, Q27 à Q39.** Des produits scalaires et des équations de droites et de plan donnent les points $M$ et $M'$ où la perpendiculaire commune coupe les deux droites. Le volume du tétraèdre se ramène ensuite à l’aire d’un triangle rectangle et à une distance à un plan.

L’arbre, les premiers termes du QCM et les représentations paramétriques offrent des points d’entrée directs. La récurrence de l’exercice 3 et la construction de la perpendiculaire commune demandent des justifications plus longues. Dix minutes pour parcourir le sujet, puis environ une heure et dix minutes par exercice choisi, laissent vingt minutes pour relire les réponses et contrôler les arrondis. Les titres Q1 à Q39 suivent l’ordre du sujet, avec le repère d’origine indiqué sous chaque titre.

## Exercice 1 — Probabilités

**Rappel de cours.** Dans un arbre, on multiplie les probabilités des branches d’un chemin et on additionne les probabilités de chemins incompatibles. Si $p(A)>0$, la probabilité conditionnelle de $B$ sachant $A$ est

$$
p_A(B)=\frac{p(A\cap B)}{p(A)}
$$

### Q1

*Question 1 — Arbre de probabilités*

> [!INDICATION]
> Les données sur les versions électriques se lisent au second niveau. À chaque nœud, utilisez la somme des probabilités de ses deux branches sortantes.

#### Solution

La première bifurcation correspond au choix du type de vélo. La branche $R$ porte la probabilité $\alpha$. La branche $\overline R$ porte son complément $1-\alpha$. Dans la branche $R$, les versions électrique et non électrique ont ensemble une probabilité conditionnelle de 1. Il en va de même dans la branche $\overline R$.

$$
p_R(\overline E)=1-0{,}4
$$

$$
p_{\overline R}(\overline E)=1-0{,}7
$$

L’arbre complété est le suivant.

```text
Départ
├── R (α)
│   ├── E (0,4)
│   └── non E (0,6)
└── non R (1 − α)
    ├── E (0,7)
    └── non E (0,3)
```

### Q2

*Question 2.a — Probabilité totale*

> [!INDICATION]
> Repérez tous les chemins qui se terminent par une location électrique.

> [!INDICATION]
> Calculez le poids de chaque chemin en multipliant ses deux branches, puis réunissez les cas.

#### Solution

Une location électrique correspond soit à $R\cap E$, soit à $\overline R\cap E$. Ces deux cas sont disjoints. La formule des probabilités totales donne

$$
p(E)=p(R)p_R(E)+p(\overline R)p_{\overline R}(E)
$$

Le premier produit utilise la branche des vélos de route et le second celle des vélos tout terrain. On remplace les poids par leurs valeurs dans l’arbre.

$$
p(E)=0{,}4\alpha+0{,}7(1-\alpha)
$$

Après développement et réduction,

$$
\boxed{p(E)=0{,}7-0{,}3\alpha}
$$

### Q3

*Question 2.b — Valeur de $\alpha$*

> [!INDICATION]
> Pour obtenir une équation en $\alpha$, comparez l’expression trouvée avec la probabilité globale donnée dans l’énoncé.

#### Solution

L’énoncé fournit $p(E)=0{,}58$. En réutilisant le résultat de la question 2.a, on obtient

$$
0{,}7-0{,}3\alpha=0{,}58
$$

En isolant le terme qui contient $\alpha$,

$$
0{,}3\alpha=0{,}7-0{,}58
$$

$$
\alpha=\frac{0{,}12}{0{,}3}
$$

$$
\boxed{\alpha=0{,}4}
$$

Cette valeur appartient bien à l’intervalle $[0\,;1]$. L’autre type de vélo a donc une probabilité de location égale à $0{,}6$.

### Q4

*Question 3 — Probabilité conditionnelle*

> [!INDICATION]
> Traduisez « on sait que le client a loué un vélo électrique » par l’événement qui conditionne le calcul.

> [!INDICATION]
> Au numérateur de la probabilité conditionnelle, cherchez le chemin qui cumule les deux caractéristiques.

#### Solution

On se place parmi les clients qui ont choisi un vélo électrique, donc l’événement de conditionnement est $E$. On cherche la part de vélos tout terrain dans ce groupe.

$$
p_E(\overline R)=\frac{p(\overline R\cap E)}{p(E)}
$$

Dans l’ensemble des locations, le chemin « tout terrain, puis électrique » a pour probabilité

$$
p(\overline R\cap E)=0{,}6\times 0{,}7
$$

On rapporte cette probabilité à celle de toutes les locations électriques.

$$
p_E(\overline R)=\frac{0{,}42}{0{,}58}
$$

$$
p_E(\overline R)=\frac{21}{29}
$$

Au centième,

$$
\boxed{p_E(\overline R)\approx 0{,}72}
$$

> [!METHODE]
> Dans une phrase contenant « sachant que », relevez d’abord le groupe de référence. Sa probabilité fournit le dénominateur.

### Q5

*Question 4 — Location d’un vélo tout terrain électrique*

> [!INDICATION]
> Le client doit réunir deux caractéristiques. Lisez le chemin de l’arbre qui les réunit.

#### Solution

L’événement recherché est $\overline R\cap E$. On calcule son poids parmi tous les clients par le produit des deux probabilités successives.

$$
p(\overline R\cap E)=p(\overline R)p_{\overline R}(E)
$$

$$
p(\overline R\cap E)=0{,}6\times 0{,}7
$$

$$
\boxed{p(\overline R\cap E)=0{,}42}
$$

> [!PIEGE]
> La proportion $0{,}7$ concerne les clients qui ont déjà choisi un vélo tout terrain. Pour revenir à l’ensemble des clients, tenez compte du poids de cette première branche.

### Q6

*Question 5.a — Loi du prix de location*

> [!INDICATION]
> Associez un tarif à chacune des quatre feuilles de l’arbre. Le supplément électrique s’applique aux deux tarifs de base.

#### Solution

Les versions électriques coûtent $25+15$ euros pour un vélo de route et $35+15$ euros pour un vélo tout terrain. Les quatre tarifs sont distincts, donc chaque valeur de $X$ correspond à une seule feuille de l’arbre.

| Événement | $R\cap\overline E$ | $\overline R\cap\overline E$ | $R\cap E$ | $\overline R\cap E$ |
| --- | ---: | ---: | ---: | ---: |
| Prix $x$ en euros | 25 | 35 | 40 | 50 |
| Produit des poids du chemin | $0{,}4\times 0{,}6$ | $0{,}6\times 0{,}3$ | $0{,}4\times 0{,}4$ | $0{,}6\times 0{,}7$ |
| $p(X=x)$ | $0{,}24$ | $0{,}18$ | $0{,}16$ | $0{,}42$ |

La dernière ligne donne la loi de $X$. La somme des quatre probabilités vaut 1, ce qui contrôle que tous les cas ont été pris en compte.

### Q7

*Question 5.b — Espérance du prix*

> [!INDICATION]
> Dans la moyenne, donnez à chaque prix le poids de sa probabilité.

#### Solution

L’espérance du prix est la moyenne des valeurs possibles pondérées par leurs probabilités.

$$
\mathbb E(X)=\sum_x x\,p(X=x)
$$

$$
\mathbb E(X)=25\times 0{,}24+35\times 0{,}18+40\times 0{,}16+50\times 0{,}42
$$

$$
\boxed{\mathbb E(X)=39{,}70\ \text{euros}}
$$

Sur un grand nombre de locations dans les mêmes conditions, le prix moyen d’une journée de location est proche de 39,70 euros. Une moyenne pondérée peut se situer entre deux des tarifs proposés.

### Q8

*Question 6.a — Loi de $Y$*

> [!INDICATION]
> Pour un client, définissez le succès. Vérifiez ensuite ce que le tirage avec remise implique pour la répétition de cette épreuve.

#### Solution

Sélectionner un client constitue une épreuve de Bernoulli. Le succès est la location d’un vélo électrique et sa probabilité vaut $0{,}58$. Le tirage est assimilé à un tirage avec remise. On répète donc trente épreuves indépendantes avec la même probabilité de succès. Comme $Y$ compte le nombre de succès,

$$
\boxed{Y\sim\mathcal B(30\,;0{,}58)}
$$

Pour une loi binomiale, le premier paramètre compte les essais et le second est la probabilité de succès à chacun de ces essais.

### Q9

*Question 6.b — Exactement 20 locations de vélos électriques*

> [!INDICATION]
> Appliquez la formule de la loi binomiale à une valeur précise de $Y$. Comptez les succès et les échecs dans un échantillon de cette taille.

#### Solution

Un échantillon avec vingt succès contient dix échecs. Le coefficient $\binom{30}{20}$ compte les choix possibles des vingt places occupées par les succès. Chaque répartition donnée a le même poids, avec un facteur $0{,}58$ par succès et $0{,}42$ par échec.

$$
p(Y=20)=\binom{30}{20}(0{,}58)^{20}(0{,}42)^{10}
$$

Le calcul donne environ $0{,}095241$. On arrondit au millième.

$$
\boxed{p(Y=20)\approx 0{,}095}
$$

### Q10

*Question 6.c — Au moins 15 locations de vélos électriques*

> [!INDICATION]
> Décrivez les valeurs entières qui satisfont « au moins 15 ». Si votre calculatrice fournit la probabilité d’être inférieur ou égal à un seuil, déterminez l’événement contraire.

#### Solution

Notons $A$ l’événement « au moins 15 locations de vélos électriques ». La borne 15 est incluse, donc on additionne les probabilités des valeurs de 15 à 30.

$$
p(A)=\sum_{k=15}^{30}\binom{30}{k}(0{,}58)^k(0{,}42)^{30-k}
$$

On peut aussi calculer la probabilité cumulée de 0 à 14 et la retrancher à 1.

$$
p(A)=1-p(Y\leq 14)
$$

Le calcul donne environ $0{,}858097$, soit au millième

$$
\boxed{p(Y\geq 15)\approx 0{,}858}
$$

> [!PIEGE]
> Pour un nombre entier de succès, le complément de « au moins 15 » est « au plus 14 ». Les deux événements couvrent toutes les valeurs, chacun de son côté du seuil.

## Exercice 2 — Suites, fonctions

**Rappel de cours.** Une suite géométrique vérifie $b_{n+1}=q b_n$ pour une raison constante $q$. Pour une fonction dérivable, la convexité sur un intervalle correspond à la croissance de sa dérivée sur cet intervalle. Une primitive $G$ de $f$ vérifie $G'=f$. L’ajout d’une constante permet de fixer la valeur de la primitive en un point.

### Q11

*Question 1 — Nature d’une suite*

> [!INDICATION]
> Écrivez $b_{n+1}$ avec le terme $a_{n+1}$, puis remplacez ce dernier à l’aide de la relation de récurrence.

#### Solution

Par définition de $(b_n)$,

$$
b_{n+1}=a_{n+1}-2
$$

$$
b_{n+1}=0{,}5a_n+1-2
$$

On met $0{,}5$ en facteur pour faire apparaître $a_n-2$.

$$
b_{n+1}=0{,}5(a_n-2)
$$

$$
b_{n+1}=0{,}5b_n
$$

**Réponse b.** La suite $(b_n)$ est géométrique de raison $0{,}5$ et de premier terme $b_0=-1$.

> [!METHODE]
> Pour une récurrence affine, cherchez d’abord une valeur constante qui vérifierait la récurrence. Ici, la valeur 2 vérifie $2=0{,}5\times 2+1$. En l’enlevant à chaque terme, on obtient une récurrence multiplicative.

### Q12

*Question 2 — Termes de deux suites*

> [!INDICATION]
> Calculez les deux termes de rang 1 à partir du même couple initial. Répétez le procédé pour le rang 2.

#### Solution

Pour passer d’un rang au suivant, les deux calculs emploient les valeurs de départ de ce rang. Avec le couple initial $(2\,;1)$, on obtient $u_1=2+3\times 1$ et $v_1=2+1$. Le couple de rang 1 est donc $(5\,;3)$.

$$
u_2=5+3\times 3
$$

$$
v_2=5+3
$$

D’où $u_2=14$ et $v_2=8$, puis

$$
\boxed{\frac{u_2}{v_2}=1{,}75}
$$

**Réponse c.** Pour contrôler la proposition b, le calcul $14^2-3\times 8^2$ donne 4, tandis que $-2^2$ vaut $-4$. La puissance s’applique à 2 avant le signe moins.

### Q13

*Question 3 — Valeurs renvoyées par le programme*

> [!INDICATION]
> Repérez le nombre de tours et l’emplacement de `return`. À quoi sert la variable `c` lors d’un tour ?

#### Solution

Le programme de l’énoncé est le suivant.

```python
def valeurs():
    u = 2
    v = 1
    for k in range(1, 11):
        c = u
        u = u + 3 * v
        v = c + v
    return (u, v)
```

Avant la boucle, `u` et `v` valent $u_0$ et $v_0$. Supposons qu’au début d’un tour elles contiennent $u_n$ et $v_n$.

La copie `c = u` conserve $u_n$. La mise à jour de `u` calcule $u_{n+1}$ grâce aux deux anciennes valeurs. La mise à jour de `v` emploie ensuite `c` et l’ancienne valeur de `v` pour calculer $v_{n+1}$.

La boucle parcourt les entiers de 1 à 10. Après exactement dix tours, `return` est exécuté une seule fois. **Réponse d.** Le programme renvoie $u_{10}$ et $v_{10}$.

> [!METHODE]
> Pour suivre un calcul de suite en Python, identifiez le rang contenu dans les variables avant et après un tour. Pensez à conserver l’ancienne valeur d’une variable quand une instruction ultérieure du même tour en a besoin.

### Q14

*Question 4 — Convexité*

> [!INDICATION]
> Le graphique représente $f'$. Cherchez les intervalles sur lesquels cette courbe monte quand on la parcourt de gauche à droite.

#### Solution

Sur le graphique de la page 4, $f'$ est croissante de l’abscisse $-4$ jusqu’à l’abscisse 0. Le critère de convexité donne donc **$f$ convexe sur $[-4\,;0]$**. **Réponse b.**

On peut contrôler les autres choix en regardant les deux portions de part et d’autre de 0. Sur $[-2\,;0]$, $f'$ est strictement croissante, ce qui exclut la concavité sur $[-2\,;1]$.

Sur $[0\,;1]$, $f'$ est strictement décroissante. Cela exclut la convexité sur $[-2\,;1]$ et sur $[0\,;2]$.

> [!METHODE]
> Le signe de $f'$ donne le sens de variation de $f$. Le sens de variation de $f'$ renseigne sur la convexité de $f$.

### Q15

*Question 5 — Dérivée seconde au point d’abscisse 1*

> [!INDICATION]
> Pour la fonction représentée par $\mathcal C'$, identifiez la dérivée que mesure la pente de la tangente. Utilisez ensuite les coordonnées de $B$ et $C$.

#### Solution

La courbe $\mathcal C'$ représente $f'$. Le coefficient directeur de la tangente à cette courbe en $B$ est donc la dérivée de $f'$ en 1. Comme cette tangente est la droite $(BC)$, on calcule ce coefficient à l’aide des différences d’ordonnées et d’abscisses.

$$
f''(1)=\frac{y_B-y_C}{x_B-x_C}
$$

$$
f''(1)=\frac{0-5}{1-0}
$$

$$
\boxed{f''(1)=-5}
$$

**Réponse d.**

> [!PIEGE]
> L’ordonnée de $B$ donne $f'(1)$, donc 0. La pente de $(BC)$ donne $f''(1)$.

### Q16

*Question 6 — Primitive vérifiant une condition initiale*

> [!INDICATION]
> La candidate doit passer deux tests. Vérifiez sa valeur en 0 et dérivez le produit avec l’exponentielle.

#### Solution

Soit $G(x)=(x^2-2x+3)\mathrm e^x$. Pour dériver un produit de la forme $P(x)\mathrm e^x$, on dérive chacun des facteurs à son tour. Il vient

$$
G'(x)=(2x-2+x^2-2x+3)\mathrm e^x
$$

Les termes en $x$ se compensent, et il reste

$$
G'(x)=(x^2+1)\mathrm e^x
$$

Le terme constant ajouté à $G$ laisse la dérivée égale à $f$. Comme $G(0)=3$, on doit ajouter $-2$ pour obtenir $F(0)=1$.

$$
\boxed{F(x)=(x^2-2x+3)\mathrm e^x-2}
$$

**Réponse b.**

## Exercice 3 — Fonction logarithme, suites · Partie A

**Rappel de cours.** La fonction $\ln$ est strictement croissante sur $]0\,;+\infty[$. Sa dérivée vaut $1/x$ et $\ln 1=0$. La croissance comparée donne $\lim_{x\to 0^+}x\ln x=0$. Pour construire le tableau de variations, on rassemble les limites aux bornes du domaine et le signe de la dérivée.

### Q17

*Question 1 — Limite en zéro*

> [!INDICATION]
> Identifiez le produit qui demande une croissance comparée. On peut aussi poser $t=1/x$.

#### Solution

La fonction est définie pour $x>0$, donc on calcule la limite à droite de zéro. Posons $t=1/x$. Quand $x$ tend vers 0 par valeurs positives, $t$ tend vers $+\infty$, et

$$
x\ln x=-\frac{\ln t}{t}
$$

Or $\ln t/t$ tend vers 0 quand $t$ tend vers $+\infty$. Ainsi $x\ln x$ tend vers 0. Comme $x$ tend aussi vers 0,

$$
\boxed{\lim_{x\to 0^+}f(x)=0}
$$

### Q18

*Question 2 — Limite en $+\infty$*

> [!INDICATION]
> Mettez $x$ en facteur et étudiez séparément la limite de chacun des facteurs.

#### Solution

La factorisation donne

$$
f(x)=x(1-\ln x)
$$

Le facteur $1-\ln x$ tend vers $-\infty$ puisque le logarithme tend vers $+\infty$.

Pour $x\geq \mathrm e^2$, ce facteur est inférieur ou égal à $-1$. Comme $x$ est positif, on a alors $f(x)\leq -x$. Il en résulte

$$
\boxed{\lim_{x\to+\infty}f(x)=-\infty}
$$

> [!METHODE]
> Quand une différence de deux termes tendant vers $+\infty$ apparaît, cherchez un facteur commun pour comparer leur taille.

### Q19

*Question 3.a — Dérivée de $f$*

> [!INDICATION]
> Pour dériver $x\ln x$, appliquez la règle du produit aux facteurs $x$ et $\ln x$.

#### Solution

Pour $x>0$, la règle du produit donne

$$
(x\ln x)'=\ln x+x\frac{1}{x}
$$

Le produit $x(1/x)$ vaut 1. En dérivant aussi le premier terme $x$ de $f$, on obtient

$$
f'(x)=1-(\ln x+1)
$$

$$
\boxed{f'(x)=-\ln x}
$$

### Q20

*Question 3.b — Variations de $f$*

> [!INDICATION]
> Étudiez le signe de $-\ln x$ de part et d’autre de l’unique zéro du logarithme.

> [!INDICATION]
> Pour remplir la ligne de $f$, ajoutez la valeur au changement de sens de variation et les deux limites calculées précédemment.

#### Solution

À gauche de 1, $\ln x<0$, donc $f'(x)>0$. En 1, $f'(1)=0$. À droite de 1, $\ln x>0$, donc $f'(x)<0$.

La fonction est strictement croissante sur $]0\,;1]$ puis strictement décroissante sur $[1\,;+\infty[$. Le maximum vaut $f(1)=1$.

| $x$ | $0$ (exclu) | | $1$ | | $+\infty$ |
| --- | ---: | :---: | :---: | :---: | ---: |
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ (limite) | $\nearrow$ | $1$ | $\searrow$ | $-\infty$ |

> [!PIEGE]
> Le zéro dans la colonne de gauche est une limite à droite. Le domaine commence par une borne ouverte.

### Q21

*Question 4 — Équation $f(x)=x$*

> [!INDICATION]
> Remplacez $f(x)$ par son expression et simplifiez. Vérifiez quelles divisions sont permises sur le domaine.

#### Solution

En remplaçant $f(x)$ puis en retranchant $x$ aux deux membres, on obtient l’équation équivalente

$$
-x\ln x=0
$$

Tout $x$ du domaine est strictement positif. On peut donc diviser par $-x$, ce qui donne $\ln x=0$. L’exponentielle donne alors $x=\mathrm e^0$, soit 1. Cette valeur vérifie bien $f(1)=1$.

**L’unique solution est $x=1$.**

## Exercice 3 — Partie B

**Rappel de cours.** Une suite croissante et majorée converge. Une fois la convergence d’une suite $u_{n+1}=f(u_n)$ établie, vérifiez la continuité de $f$ à la limite. Cette continuité permet d’obtenir $l=f(l)$.

### Q22

*Question 1 — Encadrement par récurrence*

> [!INDICATION]
> À l’initialisation, comparez $u_1$ à $u_0$ avec le signe du logarithme. Comparez ensuite le premier terme calculé à 1 grâce à la croissance de $f$.

> [!INDICATION]
> Pour l’hérédité, appliquez $f$ aux termes de l’encadrement qui appartiennent à $[0{,}5\,;1]$. Identifiez les termes du rang suivant obtenus.

#### Solution

On note $P_n$ la propriété $0{,}5\leq u_n\leq u_{n+1}\leq 1$.

**Initialisation.** On a $u_0=0{,}5$. Le calcul de $u_1$ donne

$$
u_1=0{,}5-0{,}5\ln(0{,}5)
$$

Le logarithme de $0{,}5$ est négatif, donc $u_1\geq u_0$. La croissance de $f$ sur $[0{,}5\,;1]$ donne $f(0{,}5)\leq f(1)$.

Comme $u_1=f(0{,}5)$ et $f(1)=1$, on obtient $u_1\leq 1$. Cela établit $P_0$.

**Hérédité.** Supposons que $P_n$ est vraie pour un entier naturel $n$. Les deux termes $u_n$ et $u_{n+1}$ sont dans l’intervalle où $f$ est croissante. On applique cette propriété aux deux termes et à la borne supérieure 1.

$$
f(u_n)\leq f(u_{n+1})
$$

$$
f(u_{n+1})\leq f(1)
$$

La récurrence donne alors $u_{n+1}\leq u_{n+2}$ et la seconde inégalité donne $u_{n+2}\leq 1$. L’hypothèse fournit déjà $0{,}5\leq u_{n+1}$. On a donc établi $P_{n+1}$.

Par récurrence, **$0{,}5\leq u_n\leq u_{n+1}\leq 1$ pour tout entier naturel $n$.**

> [!METHODE]
> Dans une suite définie par itération, un même encadrement peut servir à maintenir les termes dans le domaine et à comparer deux termes successifs.

### Q23

*Question 2.a — Convergence*

> [!INDICATION]
> Relevez dans l’encadrement la comparaison entre termes consécutifs et la borne valable à tous les rangs.

#### Solution

Pour tout entier naturel $n$, $u_{n+1}\geq u_n$, ce qui prouve que la suite est croissante. De plus, $u_n\leq 1$ pour tout entier naturel $n$, donc la suite est majorée. **La suite $(u_n)$ converge** par le théorème de convergence des suites monotones.

### Q24

*Question 2.b — Valeur de la limite*

> [!INDICATION]
> Passez à la limite dans la relation de récurrence. Repérez la propriété de $f$ qui permet ce passage et l’équation déjà étudiée en partie A.

#### Solution

Comme tous les termes appartiennent à $[0{,}5\,;1]$, la limite $l$ appartient à cet intervalle fermé. La fonction $f$ est continue sur $]0\,;+\infty[$, donc elle est continue en $l$.

Par continuité, $f(u_n)$ tend vers $f(l)$. Le décalage d’un rang laisse à $(u_{n+1})$ la même limite $l$. Dans la relation de récurrence, les deux membres doivent donc avoir la même limite.

$$
l=f(l)
$$

La partie A a établi que 1 est l’unique solution positive. Comme $l\geq 0{,}5$,

$$
\boxed{l=1}
$$

## Exercice 3 — Partie C

On reprend la méthode des variations avec un réel $k$ fixé. L’abscisse $x_k$ désigne le point où le maximum est atteint et $y_k$ est la valeur de la fonction à cette abscisse.

### Q25

*Question 1 — Maximum de $f_k$*

> [!INDICATION]
> Dérivez en considérant $k$ comme une constante. Résolvez l’équation qui annule la dérivée, puis étudiez son signe de part et d’autre.

#### Solution

Pour tout $x>0$,

$$
f_k'(x)=k-(\ln x+1)
$$

$$
f_k'(x)=k-1-\ln x
$$

La dérivée s’annule exactement lorsque $\ln x=k-1$. Comme le logarithme est strictement croissant et que l’exponentielle en est la réciproque, cette équation a pour unique solution positive

$$
x_k=\mathrm e^{k-1}
$$

Pour $0<x<x_k$, on a $\ln x<k-1$ et $f_k'(x)>0$. Pour $x>x_k$, on a $\ln x>k-1$ et $f_k'(x)<0$.

La fonction croît donc jusqu’à $x_k$ et décroît ensuite sur le reste du domaine. **Elle atteint son maximum $y_k$ en $x_k=\mathrm e^{k-1}$.**

### Q26

*Question 2 — Valeur du maximum*

> [!INDICATION]
> Évaluez $f_k$ au point trouvé. Dans le calcul, utilisez l’équation vérifiée par $\ln x_k$.

#### Solution

L’ordonnée du maximum est $y_k=f_k(x_k)$. Or l’annulation de la dérivée en $x_k$ donne $\ln x_k=k-1$. Par substitution,

$$
y_k=kx_k-x_k\ln x_k
$$

$$
y_k=kx_k-(k-1)x_k
$$

$$
\boxed{y_k=x_k}
$$

Ainsi l’abscisse et l’ordonnée du maximum valent toutes deux $\mathrm e^{k-1}$, pour tout réel $k$.

## Exercice 4 — Géométrie dans l’espace

**Rappel de cours.** Une droite se paramètre avec un point et un vecteur directeur. Les coefficients du paramètre sont les coordonnées du vecteur. Dans un repère orthonormé, un produit scalaire nul exprime l’orthogonalité de deux vecteurs. Le plan passant par $A$ de normale $\vec n$ est défini par la condition $\vec n\cdot\overrightarrow{AX}=0$ pour un point courant.

### Q27

*Question 1.a — Vecteur directeur de $\mathcal D'$*

> [!INDICATION]
> Comparez les coordonnées de deux points dont les paramètres diffèrent d’une unité.

#### Solution

Sur $\mathcal D'$, l’abscisse reste fixe lorsque $t$ augmente d’une unité. Les deux autres coordonnées augmentent chacune d’une unité. On lit ainsi un vecteur directeur parmi les coefficients de $t$.

$$
\boxed{\vec u'=\begin{pmatrix}0\\1\\1\end{pmatrix}}
$$

### Q28

*Question 1.b — Comparaison des directions*

> [!INDICATION]
> Comparez les troisièmes coordonnées des deux vecteurs directeurs. Que deviendraient-elles si l’un était un multiple de l’autre ?

#### Solution

Deux droites sont parallèles lorsque leurs vecteurs directeurs sont colinéaires. Or tout multiple de $\vec u$ a une troisième coordonnée nulle. Pour $\vec u'$, cette coordonnée vaut 1. Cela écarte toute colinéarité, donc **les droites $\mathcal D$ et $\mathcal D'$ sont non parallèles.**

### Q29

*Question 1.c — Représentation paramétrique de $\mathcal D$*

> [!INDICATION]
> Partez de $A$ et exprimez le déplacement jusqu’à un point quelconque de la droite comme un multiple de $\vec u$.

#### Solution

Un point $X$ de $\mathcal D$ vérifie $\overrightarrow{AX}=s\vec u$. Le paramètre $s$ parcourt l’ensemble des réels. Pour chaque coordonnée, on ajoute à la coordonnée de $A$ le multiple correspondant de celle de $\vec u$.

$$
\begin{cases}
x=2+s\\
y=4+2s\\
z=0
\end{cases}
$$

Pour $s=0$, on retrouve $A$. La troisième coordonnée est nulle sur toute la droite, ce qui servira à déterminer $M$.

### Q30

*Question 2 — Direction de la perpendiculaire commune*

> [!INDICATION]
> Un vecteur directeur de $\Delta$ est orthogonal aux vecteurs directeurs des deux droites. Écrivez ces deux conditions sous forme de produits scalaires.

> [!INDICATION]
> Prenez une direction inconnue de coordonnées $(a\,;b\,;c)$. Exprimez $a$ et $c$ en fonction de $b$.

#### Solution

Soit $\vec q$ un vecteur directeur de $\Delta$ de coordonnées $(a\,;b\,;c)$. La perpendiculaire commune est orthogonale à $\mathcal D$ et à $\mathcal D'$. En utilisant leurs vecteurs directeurs, les deux produits scalaires nuls donnent

$$
a+2b=0
$$

$$
b+c=0
$$

Ainsi $a=-2b$ et $c=-b$. Le vecteur $\vec q$ est donc un multiple de $\vec v$.

$$
\vec q=(-b)\vec v
$$

Comme $\vec q$ est non nul, **$\vec v$ est un vecteur directeur de $\Delta$.**

### Q31

*Question 3.a — Vecteur normal au plan $\mathcal P$*

> [!INDICATION]
> Identifiez les deux directions qui définissent $\mathcal P$. Pour chacune, calculez le produit scalaire avec $\vec n$.

#### Solution

Le plan $\mathcal P$ est dirigé par $\vec u$ et $\vec v$. Ces deux vecteurs sont non colinéaires, puisque le premier a une troisième coordonnée nulle et que le second a une troisième coordonnée égale à 1. On calcule

$$
\vec n\cdot\vec u=2\times 1+(-1)\times 2+(-5)\times 0
$$

$$
\vec n\cdot\vec v=2\times 2+(-1)\times(-1)+(-5)\times 1
$$

Les deux produits valent 0. Comme $\vec n$ est non nul et orthogonal aux deux directions du plan, **$\vec n$ est normal à $\mathcal P$.**

### Q32

*Question 3.b — Équation de $\mathcal P$*

> [!INDICATION]
> Utilisez le vecteur normal pour former le membre gauche de l’équation. Le passage du plan par $A$ fixe le terme constant.

#### Solution

Un point $X(x\,;y\,;z)$ est dans $\mathcal P$ si et seulement si $\vec n\cdot\overrightarrow{AX}=0$. En utilisant les coordonnées de $A$ et de $\vec n$, ce produit scalaire donne la condition

$$
2(x-2)-(y-4)-5z=0
$$

Les contributions constantes se compensent. Une équation de $\mathcal P$ est donc

$$
\boxed{2x-y-5z=0}
$$

> [!METHODE]
> À partir d’un point et d’une normale, le produit scalaire avec le vecteur qui relie ce point à un point courant du plan donne directement l’équation cartésienne.

### Q33

*Question 3.c — Intersection de $\mathcal D'$ et de $\mathcal P$*

> [!INDICATION]
> Parmi les deux droites qui définissent $M'$, retrouvez celle qui est contenue dans $\mathcal P$.

> [!INDICATION]
> Dans l’équation du plan, remplacez les coordonnées par leurs expressions en fonction du paramètre de $\mathcal D'$.

#### Solution

Par définition, $M'$ appartient à $\Delta$ et à $\mathcal D'$. La droite $\Delta$ étant contenue dans $\mathcal P$, ce point est commun au plan et à $\mathcal D'$.

Un point de $\mathcal D'$ est dans $\mathcal P$ si son paramètre $t$ vérifie

$$
2\times 3-(3+t)-5(3+t)=0
$$

En développant, on trouve

$$
-12-6t=0
$$

Cette équation a l’unique solution $t=-2$. On reporte cette valeur dans la représentation paramétrique de $\mathcal D'$. L’unique point d’intersection est **$M'(3\,;1\,;1)$.**

### Q34

*Question 4.a — Représentation paramétrique de $\Delta$*

> [!INDICATION]
> Rassemblez le point de $\Delta$ déjà calculé et le vecteur directeur identifié à la question 2.

#### Solution

La droite $\Delta$ passe par $M'$ et a pour vecteur directeur $\vec v$. Ses points $X$ vérifient $\overrightarrow{M'X}=\lambda\vec v$ pour un réel $\lambda$. En coordonnées,

$$
\begin{cases}
x=3+2\lambda\\
y=1-\lambda\\
z=1+\lambda
\end{cases}
$$

La valeur $\lambda=0$ donne bien $M'$. Augmenter le paramètre d’une unité produit le déplacement $\vec v$.

### Q35

*Question 4.b — Coordonnées de $M$*

> [!INDICATION]
> Tous les points de $\mathcal D$ ont la même troisième coordonnée. Imposez cette coordonnée à un point de $\Delta$, puis vérifiez son appartenance à $\mathcal D$.

#### Solution

Comme $M\in\mathcal D$, sa troisième coordonnée est nulle. Dans la représentation de $\Delta$, cela impose

$$
1+\lambda=0
$$

La valeur $\lambda=-1$ donne le point de coordonnées $(1\,;2\,;0)$. Ce point est aussi obtenu sur $\mathcal D$ au paramètre $s=-1$. Il est donc le point d’intersection recherché.

**Les coordonnées de $M$ sont $(1\,;2\,;0)$.**

> [!PIEGE]
> Les paramètres des deux droites sont indépendants. Pour vérifier un point commun, utilisez les coordonnées du point dans chacune des représentations.

### Q36

*Question 4.c — Distance entre les deux droites*

> [!INDICATION]
> Faites la différence des coordonnées de $M'$ et $M$, puis utilisez la formule de la norme dans un repère orthonormé.

#### Solution

On soustrait les coordonnées de $M$ à celles de $M'$. Le déplacement a pour coordonnées $(3-1\,;1-2\,;1-0)$, soit $(2\,;-1\,;1)$. Dans le repère orthonormé, sa longueur est

$$
MM'=\sqrt{2^2+(-1)^2+1^2}
$$

$$
\boxed{MM'=\sqrt{6}}
$$

Le segment $[MM']$ est porté par la perpendiculaire commune, donc cette longueur est la distance demandée entre les deux droites.

### Q37

*Question 5.a — Position de $d$ par rapport au plan $\mathcal P$*

> [!INDICATION]
> Lisez un vecteur directeur de $d$ et comparez-le au vecteur normal de $\mathcal P$ par un produit scalaire.

> [!INDICATION]
> Pour savoir si le parallélisme est strict, testez le passage dans le plan d’un point de $d$, par exemple celui de paramètre nul.

#### Solution

Les coefficients de $t$ donnent le vecteur directeur $\vec w$ de coordonnées $(5\,;5\,;1)$. Son produit scalaire avec $\vec n$ vaut

$$
\vec n\cdot\vec w=2\times 5-5-5
$$

Ce produit est nul. La direction de $d$ est donc parallèle à $\mathcal P$. Pour les coordonnées $(x\,;y\,;z)$ d’un point quelconque de $d$, on a aussi

$$
2x-y-5z=2(5t)-(2+5t)-5(1+t)
$$

$$
2x-y-5z=-7
$$

Le membre gauche de l’équation de $\mathcal P$ vaut 0 sur le plan et $-7$ sur $d$. **La droite $d$ est strictement parallèle à $\mathcal P$.**

### Q38

*Question 5.b — Volume du tétraèdre*

> [!INDICATION]
> Choisissez une face située dans $\mathcal P$ pour avoir immédiatement la hauteur. Repérez les deux côtés perpendiculaires de cette face.

#### Solution

On prend pour base le triangle $AMM'$. Le segment $[AM]$ est porté par $\mathcal D$. Le segment $[MM']$ est porté par $\Delta$.

Ces droites sont perpendiculaires en $M$, donc le triangle est rectangle en $M$. Deux longueurs suffisent pour son aire.

$$
AM=\sqrt{(2-1)^2+(4-2)^2}
$$

$$
AM=\sqrt{5}
$$

Avec $MM'=\sqrt{6}$, l’aire de la base vérifie

$$
\mathcal B=\frac{AM\times MM'}{2}
$$

$$
\mathcal B=\frac{\sqrt{30}}{2}
$$

Le plan de la base est $\mathcal P$. La hauteur issue de $N$ est donc la distance $\ell$ de $N$ à ce plan. La formule du volume d’un tétraèdre donne

$$
V=\frac13\mathcal B\,\ell
$$

$$
\boxed{V=\frac{\sqrt{30}}{6}\,\ell}
$$

### Q39

*Question 5.c — Égalité des volumes*

> [!INDICATION]
> Identifiez ce qui reste fixe dans le calcul du volume. Reliez la hauteur à la position de la droite $d$ par rapport au plan.

#### Solution

La base $AMM'$ est commune aux deux tétraèdres. Quand on translate $N_1$ en $N_2$, la translation est parallèle à $\mathcal P$. Elle laisse ce plan invariant et conserve les longueurs, donc les deux points sont à la même distance de $\mathcal P$. **Les deux tétraèdres ont ainsi le même volume.**

On peut aussi calculer cette hauteur commune. Soit $H$ le projeté orthogonal de $N$ sur $\mathcal P$. Puisque $\overrightarrow{HN}$ est colinéaire à $\vec n$,

$$
HN=\frac{\left|\vec n\cdot\overrightarrow{HN}\right|}{\|\vec n\|}
$$

En $H$, la quantité $2x-y-5z$ vaut 0. En $N$, elle vaut $-7$. En prenant la différence, on obtient

$$
\vec n\cdot\overrightarrow{HN}=-7
$$

La norme de $\vec n$ vaut $\sqrt{30}$. Ainsi, $\ell=7/\sqrt{30}$ pour tout point de $d$. En remplaçant dans la formule de la question 5.b, on trouve la valeur commune.

$$
\boxed{V=\frac{7}{6}}
$$

## Bilan

- **Arbres et lois de probabilité.** Pour vérifier une loi de prix, contrôlez que chaque tarif est associé au bon chemin et que la somme des probabilités vaut 1. Pour contrôler un calcul binomial cumulé, écrivez l’événement contraire en toutes lettres avant de choisir sa borne.
- **Suites et fonctions en QCM.** La comparaison de deux rangs et le suivi des variables après un tour de boucle permettent de contrôler les réponses aux Q12 et Q13. Pour la Q16, testez une primitive proposée à la fois par dérivation et par sa valeur au point imposé.
- **Logarithme et convergence.** Les Q17 à Q20 mobilisent la croissance comparée, la dérivation d’un produit et le signe du logarithme. Retenez l’ordre des justifications aux Q22 à Q24. Encadrez les termes, appliquez le théorème de convergence, puis identifiez la limite par continuité.
- **Géométrie dans l’espace.** La Q33 est un modèle d’intersection droite-plan par substitution. Aux Q38 et Q39, le choix d’une base commune permet de réduire tout le calcul du volume à une aire fixe et à la distance au plan.
