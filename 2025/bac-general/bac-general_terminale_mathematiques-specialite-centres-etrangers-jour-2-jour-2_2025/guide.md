# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 2 (2025) · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d92a4f7acda88319afe2a025472f852adf8129cb#diff-e2ce7aed7ef756547f745ef3d5938a78889abd160c3b45fb6b440f2f177e4d15) |

## Présentation du sujet

L’épreuve dure quatre heures. Une calculatrice avec mode examen actif ou une calculatrice sans mémoire de type collège est autorisée. Les quatre exercices sont indépendants.

- **Exercice 1 (6 points).** Deux modèles décrivent une population animale. On utilise le terme général d’une suite géométrique, puis la récurrence et la convergence monotone, avant de comparer les suites avec un seuil et avec un programme Python.
- **Exercice 2 (6 points).** On retrouve les paramètres d’une fonction logistique à partir d’une tangente. L’étude de la dérivée prépare la résolution d’une équation, puis une réécriture de la fonction permet de calculer sa valeur moyenne.
- **Exercice 3 (4 points).** On dénombre des séquences de caractères, puis on calcule des probabilités avec la loi binomiale. L’espérance et la variance portent enfin sur une somme de quatre variables.
- **Exercice 4 (4 points).** On passe des coordonnées de trois points à une équation de plan, puis on décrit la droite commune à trois plans.

Les premiers termes des suites, la pente de la tangente et les premiers dénombrements se calculent directement. Prévoir davantage de temps pour rédiger l’hérédité de la récurrence, la preuve d’existence et d’unicité de l’antécédent de $0{,}97$ dans l’exercice 2 et la conclusion sur les trois plans.

## Exercice 1 (6 points) — Partie A

**Rappel de cours.** Une suite géométrique de premier terme $w_0$ et de raison $q$ vérifie $w_n=w_0q^n$. Lorsque $0<q<1$, les puissances de $q$ tendent vers zéro. Ici, un terme de la suite représente une population en milliers d’individus.

### Q1

> [!INDICATION]
> Repère le rang qui correspond au 1er janvier 2026. Applique la raison une fois au terme de départ, puis convertis le résultat en individus.

#### Solution

Le rang $0$ correspond au 1er janvier 2025 et le rang $1$ au 1er janvier 2026. La relation de récurrence géométrique donne

$$
\begin{aligned}
u_1&=6\times 0{,}93\\
   &=5{,}58
\end{aligned}
$$

Ce nombre est exprimé en milliers. **La population du milieu A au 1er janvier 2026 est donc de 5 580 individus selon le modèle.**

### Q2

> [!INDICATION]
> Entre le rang zéro et le rang $n$, combien de fois multiplies-tu le terme de départ par la raison ?

#### Solution

On part de $u_0=6$ et on multiplie $n$ fois par $0{,}93$. Pour tout entier naturel $n$,

$$
\boxed{u_n=6\times 0{,}93^n}
$$

Pour $n=0$, la puissance vaut $1$ et on retrouve bien la population initiale.

### Q3

> [!INDICATION]
> Situe la raison par rapport à $0$ et à $1$, puis utilise la limite des puissances d’un nombre dans cet intervalle.

#### Solution

Comme $0{,}93$ appartient à $]0;1[$, la suite de terme général $0{,}93^n$ converge vers zéro. La multiplication par $6$ donne

$$
\boxed{\lim_{n\to+\infty}u_n=0}
$$

**À long terme, la population du milieu A tend vers zéro selon le modèle.** Chaque terme du modèle reste positif, puisque c’est le produit de deux nombres positifs.

## Exercice 1 (6 points) — Partie B

**Rappel de cours.** Pour une suite $v_{n+1}=f(v_n)$, la croissance de $f$ sur un intervalle permet de comparer les images de termes ordonnés dans cet intervalle. Une suite décroissante et minorée converge. Si $f$ est continue en la limite, on peut passer à la limite dans la relation de récurrence.

### Q1

> [!INDICATION]
> Remplace $v_n$ par le terme initial dans la relation de récurrence. Calcule son carré avant de multiplier par le coefficient négatif.

#### Solution

$$
\begin{aligned}
v_1&=-0{,}05\times 6^2+1{,}1\times 6\\
   &=-1{,}8+6{,}6\\
   &=4{,}8
\end{aligned}
$$

**Dans le milieu B, le modèle donne 4 800 individus au 1er janvier 2026.**

### Q2

> [!INDICATION]
> Dérive le polynôme, puis factorise la dérivée pour repérer la valeur de $x$ qui l’annule.

#### Solution

Pour tout $x\ge 0$, on a

$$
\begin{aligned}
f'(x)&=-0{,}1x+1{,}1\\
     &=0{,}1(11-x)
\end{aligned}
$$

Sur $[0;11]$, le facteur $11-x$ est positif ou nul. Ainsi $f'(x)\ge 0$ sur cet intervalle et **$f$ est croissante sur $[0;11]$**.

### Q3

> [!INDICATION]
> Mets l’encadrement et la comparaison des deux termes successifs dans une même hypothèse de récurrence.

> [!INDICATION]
> Pour passer au rang suivant, vérifie que les nombres comparés appartiennent à l’intervalle de croissance de $f$. Applique $f$ à leurs inégalités et calcule l’image de la borne inférieure.

#### Solution

On note $P(n)$ la propriété $2\le v_{n+1}\le v_n\le 6$.

**Initialisation.** On dispose de $v_0=6$ et de $v_1=4{,}8$. On a donc $2\le v_1\le v_0\le 6$, ce qui prouve $P(0)$.

**Hérédité.** Supposons que $P(n)$ est vraie pour un entier naturel $n$. Les termes $v_{n+1}$ et $v_n$ appartiennent alors à $[2;6]$.

Comme $f$ est croissante sur $[0;11]$, elle conserve leur ordre et leur comparaison avec la borne inférieure. On a donc $f(2)\le f(v_{n+1})\le f(v_n)$. Or

$$
\begin{aligned}
f(2)&=-0{,}05\times 2^2+1{,}1\times 2\\
    &=2
\end{aligned}
$$

Par la relation de récurrence, on a $f(v_{n+1})=v_{n+2}$ et $f(v_n)=v_{n+1}$. La comparaison des images donne donc $2\le v_{n+2}\le v_{n+1}$. En reprenant $v_{n+1}\le 6$ dans l’hypothèse de récurrence, on obtient $P(n+1)$.

**Conclusion. Pour tout entier naturel $n$, on a $2\le v_{n+1}\le v_n\le 6$.**

### Q4

> [!INDICATION]
> Dans les inégalités de la question précédente, relève celle qui indique le sens de variation et celle qui fournit une borne dans ce sens.

#### Solution

L’inégalité $v_{n+1}\le v_n$ montre que $(v_n)$ est décroissante. L’inégalité $v_n\ge 2$ montre qu’elle est minorée. Le théorème de convergence des suites monotones assure que **$(v_n)$ converge vers une limite $\ell$**. En passant à la limite dans l’encadrement des termes, on obtient $\ell\in[2;6]$.

### Q5

> [!INDICATION]
> Pour la question a, compare les limites des deux membres de la relation $v_{n+1}=f(v_n)$. Quelle propriété de $f$ te permet de calculer la limite du membre de droite ?

> [!INDICATION]
> Factorise l’équation obtenue, puis utilise l’encadrement de la limite pour choisir la solution. Pour la question b, reviens à l’unité de population.

#### Solution

**a.** La suite décalée $(v_{n+1})$ a la même limite $\ell$ que $(v_n)$. La fonction $f$ est continue, car c’est un polynôme. Par conséquent,

$$
\lim_{n\to+\infty} f(v_n)=f(\ell)
$$

Comme $v_{n+1}=f(v_n)$, l’égalité des deux limites donne $f(\ell)=\ell$. En ramenant les termes dans le même membre, on obtient

$$
-0{,}05\ell(\ell-2)=0
$$

Les deux racines sont $0$ et $2$. La condition $\ell\ge 2$ impose $\boxed{\ell=2}$.

**b.** La limite vaut deux milliers d’individus. Ainsi, **la population du milieu B se rapproche de 2 000 individus à long terme selon le modèle**.

> [!PIEGE]
> L’équation $f(\ell)=\ell$ fournit des limites possibles. La convergence et l’encadrement obtenus avant la résolution justifient la valeur retenue.

## Exercice 1 (6 points) — Partie C

Le rang $n$ représente le 1er janvier de l’année $2025+n$. Il faut repérer le premier rang qui vérifie l’inégalité de seuil, puis vérifier qu’elle reste vraie.

### Q1

> [!INDICATION]
> Exprime le seuil dans la même unité que $u_n$. Applique le logarithme après avoir isolé la puissance.

> [!INDICATION]
> Vérifie le signe de $\ln(0{,}93)$ avant d’isoler $n$. Cherche ensuite le premier entier qui respecte l’inégalité stricte.

#### Solution

Trois mille individus correspondent à la valeur $3$ pour la suite. En utilisant $u_n=6\times 0{,}93^n$, on divise par $6$ pour obtenir la condition

$$
0{,}93^n<\tfrac12
$$

Le logarithme est strictement croissant sur $]0;+\infty[$, donc cette condition est équivalente à

$$
n\ln(0{,}93)<\ln(1/2)
$$

Le nombre $\ln(0{,}93)$ est négatif, donc la division inverse le sens de l’inégalité. On obtient

$$
n>\frac{\ln(1/2)}{\ln(0{,}93)}
$$

Le membre de droite est environ $9{,}551$. Tous les rangs entiers à partir de $10$ satisfont l’inégalité. L’année associée au rang $10$ est $2025+10$. **La population du milieu A passe sous le seuil le 1er janvier 2035.**

### Q2

> [!INDICATION]
> Fais afficher les termes successifs de $(v_n)$ à partir du rang zéro et repère les deux valeurs de part et d’autre du seuil.

#### Solution

Dans le mode suite de la calculatrice, on entre la relation $v_{n+1}=-0{,}05v_n^2+1{,}1v_n$ et le terme initial $v_0=6$. On relève les deux lignes qui encadrent le seuil.

$$
\begin{array}{c|c|c}
n & \text{Année} & v_n\ \text{en milliers (arrondi)}\\ \hline
5 & 2030 & 3{,}145\\
6 & 2031 & 2{,}965
\end{array}
$$

On a $v_5>3$ et $v_6<3$. Comme $(v_n)$ est décroissante, tous les termes précédant $v_6$ dépassent le seuil et tous les termes suivants restent sous le seuil. **La première date est le 1er janvier 2031.**

### Q3

> [!INDICATION]
> Cherche une borne inférieure strictement positive de $v_n$, puis compare-la à $u_n$ pour les grands rangs.

#### Solution

On sait que $v_n\ge 2$ à chaque rang. Comme $(u_n)$ converge vers zéro, il existe un rang $N$ à partir duquel $u_n<2$. Dès ce rang, on a donc $u_n<2\le v_n$. **La population du milieu B est strictement supérieure à celle du milieu A à partir d’une certaine année.**

### Q4

> [!INDICATION]
> Écris la négation exacte de la condition de sortie. Vérifie notamment ce que doit faire la boucle quand les deux populations sont égales.

> [!INDICATION]
> Une itération doit remplacer chaque terme par son successeur et avancer d’un rang. Pour vérifier l’affichage, observe le rang et les valeurs des deux termes au moment où la condition de boucle devient fausse.

#### Solution

**a.** La sortie doit se produire pour $v>u$. La condition de poursuite est donc $v\le u$, vraie au départ puisque les deux populations initiales sont égales. Au début de chaque tour, les variables `u` et `v` contiennent les valeurs de rang `n`. Les trois affectations les font passer ensemble à l’année suivante.

```python
n = 0
u = 6
v = 6
while v <= u:
    u = 0.93 * u
    v = -0.05 * v**2 + 1.1 * v
    n = n + 1
print(2025 + n)
```

La question 3 garantit que la boucle finit par s’arrêter au premier rang vérifiant $v>u$.

**b.** En suivant le calcul à chaque tour, on obtient les valeurs suivantes autour de la sortie, en milliers d’individus, arrondies au millième.

$$
\begin{array}{c|cc|c}
n & u_n & v_n & \text{Comparaison}\\ \hline
11 & 2{,}701 & 2{,}464 & v_n<u_n\\
12 & 2{,}512 & 2{,}406 & v_n<u_n\\
13 & 2{,}336 & 2{,}358 & u_n<v_n
\end{array}
$$

La boucle s’arrête au rang $13$. **Le programme affiche 2038.**

La suite $(v_n)$ vérifie $v_n<3$ dès le rang $6$. Pour ces rangs, son facteur de passage $1{,}1-0{,}05v_n$ est donc strictement supérieur à $0{,}95$.

Si $v_n>u_n$, alors $0{,}95v_n>0{,}93u_n$. En comparant les facteurs de passage, on obtient

$$
v_{n+1}>u_{n+1}
$$

Le dépassement observé au rang $13$ persiste donc.

> [!METHODE]
> Pour comparer deux suites dont les termes sont proches, arrondis les valeurs pour les présenter, après avoir fait les calculs avec toute la précision disponible.

## Exercice 2 (6 points) — Partie A

**Rappel de cours.** Pour une courbe représentative, l’ordonnée du point d’abscisse $x_0$ est $f(x_0)$. Le coefficient directeur de la tangente au même point est $f'(x_0)$.

### Q1

> [!INDICATION]
> Repère le point de la courbe dont l’abscisse est donnée, puis lis son ordonnée.

#### Solution

Entre les ordonnées $0{,}5$ et $1$, le quadrillage compte cinq intervalles de $0{,}1$.

À l’abscisse $10$, le point $B$ est sur la tangente. La verticale coupe la courbe $\mathcal C_f$ un peu en dessous de la ligne d’ordonnée $0{,}9$. On lit donc

$$
\boxed{f(10)\approx 0{,}88}
$$

### Q2

> [!INDICATION]
> Quelle droite représente une ordonnée constante ? Quelle constante faut-il choisir quand les ordonnées de la courbe tendent vers une limite finie ?

#### Solution

Lorsque l’abscisse croît indéfiniment, l’ordonnée de la courbe se rapproche de $1$. **La droite d’équation $y=1$ est donc une asymptote horizontale à $\mathcal C_f$ en $+\infty$.**

### Q3

> [!INDICATION]
> Exploite les coordonnées du point de tangence. Quelle valeur prend l’exponentielle quand son exposant est nul ?

#### Solution

Le point $A$ appartient à la courbe. Son abscisse est $0$ et son ordonnée est $0{,}5$, donc $f(0)=0{,}5$. L’exponentielle vaut $1$ en zéro, ce qui donne

$$
\frac{1}{a+1}=\frac{1}{2}
$$

On obtient $a+1=2$, d’où $\boxed{a=1}$.

On peut aussi exploiter la limite en $+\infty$. Comme $b$ est strictement positif, $\mathrm e^{-bx}$ tend vers zéro et la limite du quotient vaut $1/a$.

### Q4

> [!INDICATION]
> Divise la variation d’ordonnée de $A$ vers $B$ par la variation d’abscisse entre ces deux points.

#### Solution

Le coefficient directeur de la droite $(AB)$ est

$$
\begin{aligned}
m&=\frac{y_B-y_A}{x_B-x_A}\\
 &=\frac{1-0{,}5}{10-0}\\
 &=\boxed{0{,}05}
\end{aligned}
$$

### Q5

> [!INDICATION]
> Pour la question a, écris $f$ comme l’inverse d’une fonction. Applique la règle de dérivation de l’inverse et celle de l’exponentielle composée.

> [!INDICATION]
> Pour la question b, évalue cette dérivée à l’abscisse du point de tangence, puis utilise la pente calculée à la question précédente.

#### Solution

**a.** Avec $a=1$, le dénominateur est $g(x)=1+\mathrm e^{-bx}$. Il est strictement positif. Par dérivation de l’exponentielle composée, on a $g'(x)=-b\mathrm e^{-bx}$. La dérivée de $1/g$ s’obtient en appliquant la formule $-g'/g^2$.

$$
\boxed{f'(x)=\frac{b\mathrm e^{-bx}}{(1+\mathrm e^{-bx})^2}}
$$

**b.** Pour $x=0$, l’expression donne $f'(0)=b/4$. Comme $(AB)$ est la tangente en $A$, cette valeur est la pente $m$ de la droite.

$$
\frac b4=0{,}05
$$

En multipliant par $4$, on obtient $\boxed{b=0{,}2}$.

## Exercice 2 (6 points) — Partie B

**Rappel de cours.** Sur un segment, une fonction continue prend toute valeur comprise entre les images des extrémités. Si la fonction est strictement monotone sur l’intervalle étudié, l’équation correspondant à cette valeur a au plus une solution.

### Q1

> [!INDICATION]
> Examine d’abord le signe du coefficient de $x$ dans l’exposant, puis la limite de l’exponentielle.

#### Solution

En $+\infty$, l’exposant $-0{,}2x$ tend vers $-\infty$. On en déduit

$$
\lim_{x\to+\infty}\mathrm e^{-0{,}2x}=0
$$

Le dénominateur tend vers $1$. Cette limite étant non nulle, on peut passer à la limite dans le quotient.

$$
\boxed{\lim_{x\to+\infty}f(x)=1}
$$

### Q2

> [!INDICATION]
> Reprends la dérivée de la partie A avec la valeur numérique de $b$. Quel est le signe d’une exponentielle ?

#### Solution

Pour tout $x\ge 0$, on a

$$
f'(x)=\frac{0{,}2\mathrm e^{-0{,}2x}}{(1+\mathrm e^{-0{,}2x})^2}
$$

Le numérateur est strictement positif et le dénominateur est le carré d’un réel strictement positif. Ainsi $f'(x)>0$ sur l’intervalle étudié. **La fonction est strictement croissante sur $[0;+\infty[$**. Elle part de $f(0)=0{,}5$ et tend vers $1$.

### Q3

> [!INDICATION]
> Utilise la valeur en zéro et la limite pour trouver un segment d’abscisses dont les images des extrémités encadrent la valeur demandée.

> [!INDICATION]
> Applique le théorème des valeurs intermédiaires sur ce segment. Utilise ensuite les variations sur le domaine tout entier.

#### Solution

**Existence.** On a $f(0)=0{,}5<0{,}97$. La limite de $f$ en $+\infty$ vaut $1$. On peut choisir un réel $R>0$ assez grand pour avoir $f(R)>0{,}97$.

La fonction $f$ est continue sur $[0;R]$ puisqu’elle est dérivable. Le théorème des valeurs intermédiaires donne un $\alpha$ dans $]0;R[$ tel que $f(\alpha)=0{,}97$.

**Unicité.** La stricte croissance de $f$ sur $[0;+\infty[$ impose des images distinctes à des abscisses distinctes. **Il existe donc un unique réel positif $\alpha$ tel que $f(\alpha)=0{,}97$.**

### Q4

> [!INDICATION]
> Affiche une table de valeurs de pas $1$ et repère deux images consécutives qui encadrent $0{,}97$. Conserve suffisamment de décimales pour comparer les images.

#### Solution

La calculatrice donne $f(17)\approx 0{,}9677$ et $f(18)\approx 0{,}9734$. On en déduit $f(17)<0{,}97<f(18)$. Comme $f(\alpha)=0{,}97$ et que $f$ est strictement croissante,

$$
\boxed{\alpha\in]17;18[}
$$

On peut vérifier cet encadrement par le calcul. L’équation $f(\alpha)=0{,}97$ conduit à $\mathrm e^{-0{,}2\alpha}=3/97$. En prenant le logarithme, on trouve $\alpha=5\ln(97/3)$, soit environ $17{,}380$.

## Exercice 2 (6 points) — Partie C

**Rappel de cours.** Si $g$ est dérivable et strictement positive, la dérivée de $\ln(g)$ est $g'/g$. La valeur moyenne d’une fonction continue sur un segment s’obtient en divisant son intégrale par la longueur du segment.

### Q1

> [!INDICATION]
> Par quelle exponentielle non nulle peux-tu multiplier le numérateur et le dénominateur pour supprimer l’exponentielle d’exposant négatif ?

#### Solution

Le facteur $\mathrm e^{0{,}2x}$ est non nul et son produit par $\mathrm e^{-0{,}2x}$ vaut $1$. Pour tout $x\ge 0$, on obtient

$$
\begin{aligned}
f(x)&=\frac{\mathrm e^{0{,}2x}}{\mathrm e^{0{,}2x}(1+\mathrm e^{-0{,}2x})}\\
    &=\boxed{\frac{\mathrm e^{0{,}2x}}{1+\mathrm e^{0{,}2x}}}
\end{aligned}
$$

### Q2

> [!INDICATION]
> Prends le dénominateur de la nouvelle expression comme fonction $g$. Compare le numérateur à $g'$ pour faire apparaître la dérivée d’un logarithme.

#### Solution

Posons $g(x)=1+\mathrm e^{0{,}2x}$. On a $g(x)>0$ et

$$
g'(x)=0{,}2\mathrm e^{0{,}2x}
$$

Le numérateur de $f$ est donc $5g'(x)$. Puisque $g'/g$ est la dérivée de $\ln(g)$, une primitive de $f$ est

$$
\boxed{F(x)=5\ln(1+\mathrm e^{0{,}2x})}
$$

### Q3

> [!INDICATION]
> Évalue la primitive aux deux bornes et fais la différence dans le bon ordre. Quel facteur transforme l’intégrale en valeur moyenne ?

#### Solution

La longueur de l’intervalle $[0;40]$ vaut $40$. Comme $0{,}2\times40=8$, les valeurs de la primitive sont $F(40)=5\ln(1+\mathrm e^8)$ et $F(0)=5\ln 2$. On en déduit

$$
\begin{aligned}
I&=\frac{F(40)-F(0)}{40}\\
 &=\frac18\bigl(\ln(1+\mathrm e^8)-\ln 2\bigr)\\
 &=\boxed{\frac18\ln\!\left(\frac{1+\mathrm e^8}{2}\right)}
\end{aligned}
$$

La calculatrice donne environ $0{,}9133985$. **Au millième, $I\approx 0{,}913$.**

> [!METHODE]
> Pour contrôler une valeur moyenne, compare-la aux valeurs minimale et maximale de la fonction sur l’intervalle. Ici, $f$ croît à partir de $0{,}5$ et reste sous $1$. La valeur moyenne calculée est bien comprise entre ces bornes.

## Exercice 3 (4 points) — Partie A

**Rappel de cours.** Pour une suite de choix successifs, on multiplie les nombres de possibilités si, à chaque étape, le nombre de possibilités est le même quels que soient les choix précédents. Pour sélectionner $k$ positions parmi $n$ sans ordonner la sélection, on utilise le coefficient binomial $\binom nk$.

### Q1

> [!INDICATION]
> Imagine quatre cases à remplir dans l’ordre. Combien de caractères peux-tu mettre dans chaque case, en tenant compte des répétitions autorisées ?

#### Solution

Chacune des quatre positions peut recevoir l’un des $64$ caractères, y compris un caractère déjà choisi. Le principe multiplicatif donne

$$
64^4=\boxed{16\,777\,216}
$$

séquences possibles.

### Q2

> [!INDICATION]
> À chaque position, retire de l’alphabet les caractères déjà utilisés dans les positions précédentes.

#### Solution

On a $64$ choix pour le premier caractère. Pour le deuxième, un caractère est interdit, donc il reste $63$ choix. Pour les troisième et quatrième positions, il reste respectivement $62$ et $61$ choix. Comme les positions sont ordonnées, le nombre de séquences vaut

$$
64\times63\times62\times61=\boxed{15\,249\,024}
$$

### Q3

> [!INDICATION]
> Pour la question a, restreins l’alphabet. Pour la question b, identifie l’événement qui complète « au moins un A majuscule ».

> [!INDICATION]
> Pour les questions c et d, commence par choisir les positions des A majuscules. Compte ensuite les remplissages des autres positions avec l’alphabet restreint.

#### Solution

**a.** Le retrait du A majuscule laisse $63$ caractères, dont le a minuscule. Chacune des quatre positions dispose de ces $63$ choix.

$$
63^4=\boxed{15\,752\,961}
$$

**b.** Les cas « aucun A majuscule » et « au moins un A majuscule » sont complémentaires. On retranche le premier effectif à l’effectif total.

$$
64^4-63^4=\boxed{1\,024\,255}
$$

**c.** On choisit une position parmi quatre pour le seul A majuscule. Les trois autres positions sont libres de prendre l’un des $63$ autres caractères.

$$
4\times63^3=\boxed{1\,000\,188}
$$

**d.** L’ordre de sélection des deux positions de A est indifférent. On compte donc $\binom42$ choix de positions, puis $63$ choix pour chacune des deux places restantes.

$$
\binom42\times63^2=\boxed{23\,814}
$$

> [!PIEGE]
> Dans les questions c et d, les positions libres peuvent contenir plusieurs fois le même caractère. La condition de caractères deux à deux différents concernait la question 2.

## Exercice 3 (4 points) — Partie B

**Rappel de cours.** La loi binomiale $\mathcal B(n,p)$ compte les succès de $n$ épreuves de Bernoulli indépendantes de même probabilité de succès $p$. Ici, l’événement compté est une transmission incorrecte.

### Q1

> [!INDICATION]
> Identifie le nombre d’essais et la probabilité de l’issue comptée par $X$.

#### Solution

Il y a $250$ transmissions de caractères. Chacune donne lieu à une erreur avec la probabilité $0{,}01$, indépendamment des autres. Le nombre d’erreurs suit donc **la loi binomiale $\mathcal B(250;0{,}01)$**.

### Q2

> [!INDICATION]
> Avec la variable $X$, quel événement traduit une transmission correcte de la séquence entière ?

#### Solution

L’événement « tous les caractères sont bien transmis » est $X=0$. Pour chaque caractère, la probabilité d’une transmission correcte est $1-0{,}01$, soit $0{,}99$. Comme les transmissions sont indépendantes, la probabilité $p_0$ qu’elles soient toutes correctes vaut

$$
\boxed{p_0=0{,}99^{250}}
$$

La valeur est environ $0{,}0810585$, ce qui donne **$p_0\approx 0{,}081$ à $10^{-3}$ près**.

### Q3

> [!INDICATION]
> Quel est le premier entier strictement supérieur à $16$ ? Écris le dernier entier autorisé dans l’événement complémentaire.

> [!INDICATION]
> Utilise la probabilité cumulée de la loi binomiale. Garde les chiffres significatifs nécessaires pour évaluer une différence avec $1$.

#### Solution

La probabilité $p$ d’avoir plus de $16$ erreurs correspond à $X\ge 17$. L’événement complémentaire est $X\le 16$. La formule de la loi binomiale donne

$$
p=1-\sum_{k=0}^{16}\binom{250}{k}(0{,}01)^k(0{,}99)^{250-k}
$$

Pour éviter la perte de précision si la calculatrice arrondit la probabilité cumulée à $1$, on peut additionner directement les probabilités des rangs $17$ à $250$.

$$
\begin{aligned}
p&=\sum_{k=17}^{250}\binom{250}{k}(0{,}01)^k(0{,}99)^{250-k}\\
 &\approx 1{,}04\times10^{-9}
\end{aligned}
$$

**L’affirmation est justifiée dans ce modèle. On obtient environ une chance sur un milliard.**

## Exercice 3 (4 points) — Partie C

**Rappel de cours.** L’espérance d’une somme se calcule par addition des espérances. Pour additionner les variances, on utilise ici l’indépendance des variables.

### Q1

> [!INDICATION]
> Calcule d’abord l’espérance et la variance d’une variable binomiale de paramètres $n$ et $p$. Identifie ensuite l’hypothèse qui permet d’additionner les variances.

#### Solution

Les quatre variables $X_i$ ont la même loi binomiale $\mathcal B(250;0{,}01)$. Les formules de l’espérance et de la variance pour une loi binomiale sont respectivement $np$ et $np(1-p)$.

On calcule les deux valeurs pour chaque indice.

$$
\begin{aligned}
\mathbb E(X_i)&=250\times0{,}01\\
             &=2{,}5
\end{aligned}
$$

$$
\begin{aligned}
\operatorname{Var}(X_i)&=250\times0{,}01\times0{,}99\\
                      &=2{,}475
\end{aligned}
$$

Par linéarité de l’espérance,

$$
\begin{aligned}
\mathbb E(S)&=\sum_{i=1}^4\mathbb E(X_i)\\
            &=4\times2{,}5\\
            &=\boxed{10}
\end{aligned}
$$

Les quatre variables sont indépendantes, donc

$$
\begin{aligned}
\operatorname{Var}(S)&=\sum_{i=1}^4\operatorname{Var}(X_i)\\
                    &=4\times2{,}475\\
                    &=\boxed{9{,}9}
\end{aligned}
$$

## Exercice 4 (4 points)

**Rappel de cours.** Dans un repère orthonormé, les coefficients de $x$, $y$ et $z$ dans une équation cartésienne de plan donnent les coordonnées d’un vecteur normal. Un vecteur non nul est une direction du plan si son produit scalaire avec ce vecteur normal vaut zéro. Un point et un vecteur directeur non nul suffisent à déterminer une droite.

### Q1

> [!INDICATION]
> Calcule deux vecteurs issus de $A$. Compare leurs coordonnées pour tester la colinéarité, puis utilise-les pour vérifier l’orthogonalité de $\vec n$ au plan.

> [!INDICATION]
> Une fois la normale connue, écris une équation cartésienne avec un terme constant à déterminer. Utilise un point du plan pour le calculer.

#### Solution

**a.** On soustrait les coordonnées du point de départ de celles du point d’arrivée.

$$
\overrightarrow{AB}=\begin{pmatrix}-3\\1\\-1\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}-1\\3\\-1\end{pmatrix}
$$

Les troisièmes coordonnées sont égales et non nulles. Si les vecteurs étaient colinéaires, le coefficient de proportionnalité serait donc $1$. Or les premières coordonnées sont différentes. Les deux vecteurs engendrent bien un plan et **les points $A$, $B$ et $C$ sont non alignés**.

**b.** Pour vérifier que $\vec n$ est normal au plan, il suffit de tester les deux directions indépendantes $\overrightarrow{AB}$ et $\overrightarrow{AC}$. On calcule

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AB}&=(-1)(-3)+1\times1+4(-1)\\
                             &=0
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AC}&=(-1)(-1)+1\times3+4(-1)\\
                             &=0
\end{aligned}
$$

Le vecteur $\vec n$ est non nul et orthogonal à ces deux vecteurs, donc **$\vec n$ est normal au plan $(ABC)$**.

**c.** Les coordonnées de $\vec n$ donnent l’équation $-x+y+4z+c=0$, avec une constante $c$ à déterminer. Comme $A$ appartient au plan, on a

$$
-1+0+4\times3+c=0
$$

On trouve $c=-11$. L’équation est donc

$$
\boxed{(ABC)\colon -x+y+4z-11=0}
$$

### Q2

> [!INDICATION]
> Lis les normales dans les équations. Teste leur colinéarité pour l’intersection et leur produit scalaire pour la perpendicularité.

#### Solution

**a.** Les vecteurs normaux aux plans $\mathcal P$ et $\mathcal P'$ sont respectivement

$$
\vec n_1=\begin{pmatrix}3\\-3\\2\end{pmatrix}
$$

$$
\vec n_2=\begin{pmatrix}1\\-1\\-1\end{pmatrix}
$$

Un coefficient de proportionnalité de $\vec n_2$ vers $\vec n_1$ devrait valoir $3$ d’après les premières coordonnées. D’après les troisièmes coordonnées, il devrait valoir $-2$. Les vecteurs normaux sont donc non colinéaires. **Les deux plans sont sécants et leur intersection est une droite $(d)$.**

**b.** On calcule

$$
\begin{aligned}
\vec n_1\cdot\vec n_2&=3\times1+(-3)\times(-1)+2\times(-1)\\
                    &=4
\end{aligned}
$$

Le produit scalaire étant non nul, **les plans ne sont pas perpendiculaires**.

### Q3

> [!INDICATION]
> Pour qu’une direction soit celle de la droite d’intersection, elle doit convenir aux deux plans. Quels produits scalaires permettent de le vérifier ?

#### Solution

On vérifie que le vecteur $\vec u$ de coordonnées $(1;1;0)$ est orthogonal à chacune des deux normales.

$$
\begin{aligned}
\vec n_1\cdot\vec u&=3\times1+(-3)\times1+2\times0\\
                  &=0
\end{aligned}
$$

$$
\begin{aligned}
\vec n_2\cdot\vec u&=1\times1+(-1)\times1+(-1)\times0\\
                  &=0
\end{aligned}
$$

Soit $H$ un point de l’intersection. Pour tout $t\in\mathbb R$, le déplacement $t\vec u$ à partir de $H$ conserve l’appartenance aux deux plans, puisque son produit scalaire avec chaque normale vaut zéro.

Comme $\vec u$ est non nul et que l’intersection est une droite, **$\vec u$ est un vecteur directeur de $(d)$**.

### Q4

> [!INDICATION]
> Substitue les trois coordonnées de $M$ dans chacune des équations. Puis exprime un point mobile en partant de $M$ et en ajoutant un multiple quelconque de $\vec u$.

#### Solution

On teste d’abord l’appartenance de $M(2;1;3)$ à $\mathcal P$.

$$
3\times2-3\times1+2\times3-9=0
$$

On teste de même l’appartenance à $\mathcal P'$.

$$
2-1-3+2=0
$$

Le point $M$ appartient aux deux plans, donc à $(d)$. Pour obtenir les coordonnées d’un point de la droite, on ajoute à celles de $M$ les coordonnées de $t\vec u$. Avec $t\in\mathbb R$, on obtient

$$
\boxed{\begin{cases}
x=2+t\\
y=1+t\\
z=3
\end{cases}}
$$

### Q5

> [!INDICATION]
> Substitue les coordonnées paramétriques d’un point quelconque de $(d)$ dans l’équation de $(ABC)$. Examine ensuite ce qui distingue les trois plans.

#### Solution

Soit $t$ un réel quelconque. En testant le point de $(d)$ de paramètre $t$ dans l’équation de $(ABC)$, on trouve

$$
-(2+t)+(1+t)+4\times3-11=0
$$

L’égalité vaut pour tout $t$, donc toute la droite est incluse dans $(ABC)$.

Pour comparer les trois plans, on multiplie chaque normale par un réel non nul afin que sa première coordonnée vaille $1$. Les troisièmes coordonnées deviennent alors $-4$, $2/3$ et $-1$, dans l’ordre des plans de l’énoncé.

Ces trois valeurs distinctes prouvent que les normales sont deux à deux non colinéaires. **Les plans sont deux à deux sécants suivant $(d)$ et leur intersection commune est cette même droite.**

> [!METHODE]
> En substituant les coordonnées paramétriques dans une équation de plan, vérifie l’égalité pour toute valeur du paramètre. Cela établit l’inclusion de la droite entière.

## Bilan

- **Suites.** Pour une récurrence $v_{n+1}=f(v_n)$, repère un intervalle sur lequel $f$ conserve l’ordre. Établis les bornes et les variations avant de calculer la limite. Pour un seuil, convertis le premier rang obtenu en année et contrôle la persistance de l’inégalité.
- **Analyse.** Exploite séparément l’ordonnée d’un point et la pente de sa tangente. Si les images des bornes d’un segment encadrent le seuil, la continuité sur ce segment garantit l’existence d’un antécédent. La stricte croissance sur tout le domaine assure son unicité. Pour une intégrale, cherche une réécriture du quotient qui fait apparaître une dérivée connue.
- **Dénombrement et probabilités.** Revois le principe multiplicatif, les choix de positions et le complémentaire. Pense à l’indépendance quand tu passes de plusieurs variances à la variance de la somme.
- **Géométrie.** Revois le lien entre coefficients d’une équation de plan et vecteur normal. Pour vérifier qu’une droite est incluse dans un plan, teste son point générique ou associe un point commun à une direction orthogonale à la normale.
