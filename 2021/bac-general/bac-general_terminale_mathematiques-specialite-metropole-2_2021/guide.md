# Bac général Terminale — Mathématiques (spécialité) — Métropole (2) 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6d9afb62b205b97ee67277870935bb5dac8c19d9#diff-fb3e6a54536758a8abc759ded66ed478840843245411a8c3d169715d7990c90a) |

## Présentation du sujet

L’épreuve du 8 juin 2021 dure quatre heures. Elle comporte trois exercices communs et un exercice au choix entre A et B. Une calculatrice en mode examen ou une calculatrice sans mémoire de type collège est autorisée. Le corrigé couvre les deux options.

L’exercice 1 vérifie les notions de direction, d’appartenance et d’orthogonalité dans l’espace. L’exercice 2 part d’un arbre pondéré, puis mobilise la loi binomiale et une boucle de recherche de seuil. L’exercice 3 demande une preuve par récurrence et un changement de suite. L’option A étudie les zéros d’une fonction logarithmique pour comparer deux courbes. L’option B part du tracé d’une dérivée et démontre ensuite les conjectures par le calcul.

Le QCM et la construction de l’arbre sont des points d’entrée courts. Garder du temps pour vérifier les tableaux de variations et les intervalles où l’on conclut à l’unicité. Pour travailler avec ce corrigé, chercher d’abord sans aide, puis reprendre la question après chaque indication.

## Exercice 1, commun à tous les candidats (4 points)

Ce QCM demande une seule lettre par question et aucune justification sur la copie. Les solutions expliquent comment choisir cette lettre. **Rappel de cours.** Une représentation paramétrique donne un point de la droite lorsque le paramètre vaut zéro. Les coefficients du paramètre donnent un vecteur directeur. Dans un repère orthonormé, les coefficients de $x$, $y$ et $z$ dans l’équation d’un plan sont les coordonnées d’un vecteur normal.

### Q1

> [!INDICATION]
> Pour un point proposé, utilise l’abscisse pour fixer le paramètre. Vérifie ensuite les deux autres coordonnées avec la même valeur.

#### Solution

On fixe le paramètre à l’aide de l’abscisse de $M_2$. L’équation $-4+3t=11$ donne $t=5$. On calcule alors les deux autres coordonnées.

$$
\begin{aligned}
6-3\times5&=-9\\
8-6\times5&=-22
\end{aligned}
$$

Les trois coordonnées coïncident avec celles de $M_2$. **Réponse b.**

### Q2

> [!INDICATION]
> Regarde comment varient les trois coordonnées du point de la droite lorsque $t$ augmente d’une unité.

#### Solution

Lorsque le paramètre passe de $t$ à $t+1$, le vecteur déplacement obtenu donne la direction de $\mathcal D'$.

$$
\boxed{\vec u_3=\begin{pmatrix}3\\-3\\-6\end{pmatrix}}
$$

**Réponse c.**

> [!PIEGE]
> Les termes constants donnent les coordonnées du point obtenu pour $t=0$. Pour identifier la direction, il faut relever les coefficients de $t$.

### Q3

> [!INDICATION]
> Calcule $\overrightarrow{AB}$, puis compare-le au vecteur directeur repéré à la Q2.

> [!INDICATION]
> Si les deux droites ont la même direction, teste l’appartenance de $A$ à $\mathcal D'$ avec la méthode de la Q1.

#### Solution

Les coordonnées de $\overrightarrow{AB}$ s’obtiennent en soustrayant les coordonnées de $A$ à celles de $B$.

$$
\overrightarrow{AB}=\begin{pmatrix}-2\\2\\4\end{pmatrix}
$$

$$
\overrightarrow{AB}=-\frac23\vec u_3
$$

Les vecteurs directeurs sont colinéaires. Pour l’abscisse 1 de $A$ sur $\mathcal D'$, on prend $t=\frac53$. L’ordonnée vaut alors $6-5=1$ et la cote vaut $8-10=-2$.

Les droites ont la même direction et le point $A$ en commun. **Réponse d. Les droites sont confondues.**

### Q4

> [!INDICATION]
> Repère un vecteur normal au plan et traduis l’orthogonalité avec le vecteur directeur de $\mathcal D$ par un produit scalaire.

#### Solution

Le vecteur $\vec n$ de coordonnées $(1\,;\,m\,;\,-2)$ est normal à $\mathcal P$. Pour que la direction de $\mathcal D$ soit parallèle au plan, il faut et il suffit que $\overrightarrow{AB}$ soit orthogonal à $\vec n$.

$$
\begin{aligned}
\overrightarrow{AB}\cdot\vec n&=(-2)\times1+2\times m+4\times(-2)\\
&=2m-10
\end{aligned}
$$

On obtient **la réponse c**, $m=5$, en annulant ce produit scalaire. Pour cette valeur, en remplaçant les coordonnées de $A$ dans le membre gauche de l’équation du plan, on obtient $1+5+4+8$, soit $18$. Le point $A$ est extérieur au plan, donc le parallélisme est strict.

## Exercice 2, commun à tous les candidats (6 points)

On calcule d’abord des probabilités pour un chat, puis on les utilise dans des tirages répétés. **Rappel de cours.** On multiplie les probabilités des branches d’un même chemin. On additionne les probabilités des chemins disjoints qui réalisent le même événement. Après remise, la probabilité d’un résultat reste la même à chaque tirage et les tirages sont indépendants.

### Q1.a

> [!INDICATION]
> Fais d’abord apparaître le portage de la maladie, puis le résultat du test. La somme des probabilités sur les branches issues d’un même nœud doit valoir $1$.

#### Solution

Le premier niveau sépare les chats porteurs des chats non porteurs. Le deuxième niveau donne les probabilités du résultat du test dans chacun de ces deux groupes. L’énoncé donne la probabilité d’un test négatif chez les non-porteurs. En prenant son complément à $1$, on obtient la probabilité d’un test positif dans ce groupe.

```text
Départ
├─ 0,40 → M
│  ├─ 0,90 → T
│  └─ 0,10 → non-T
└─ 0,60 → non-M
   ├─ 0,15 → T
   └─ 0,85 → non-T
```

Les libellés « non-M » et « non-T » représentent $\overline M$ et $\overline T$.

### Q1.b

> [!INDICATION]
> Repère le chemin de l’arbre qui réalise simultanément les deux événements demandés.

#### Solution

On emprunte d’abord la branche $M$, puis la branche $T$ issue de $M$. Le produit des poids de ces deux branches donne la probabilité de l’intersection.

$$
\begin{aligned}
P(M\cap T)&=P(M)\,P(T\mid M)\\
&=0{,}40\times0{,}90\\
&=\boxed{0{,}36}
\end{aligned}
$$

### Q1.c

> [!INDICATION]
> Identifie toutes les feuilles qui correspondent à un test positif. Regroupe les chemins qui y conduisent.

#### Solution

Les chats testés positifs se répartissent en deux groupes disjoints, les porteurs et les non-porteurs. On utilise donc la formule des probabilités totales avec la partition formée par $M$ et $\overline M$.

$$
\begin{aligned}
P(T)&=P(M\cap T)+P(\overline M\cap T)\\
&=0{,}36+0{,}60\times0{,}15\\
&=\boxed{0{,}45}
\end{aligned}
$$

### Q1.d

> [!INDICATION]
> Dans la phrase « parmi ceux dont le test est positif », repère l’événement qui fixe la population de référence.

#### Solution

On cherche la proportion de porteurs parmi les chats testés positifs. Comme $P(T)>0$, on applique la définition de la probabilité conditionnelle.

$$
\begin{aligned}
P(M\mid T)&=\frac{P(M\cap T)}{P(T)}\\
&=\frac{0{,}36}{0{,}45}\\
&=\boxed{0{,}8}
\end{aligned}
$$

> [!PIEGE]
> $P(T\mid M)$ se calcule parmi les chats porteurs. Ici la population de référence est celle des chats testés positifs, d’où $P(T)$ au dénominateur.

### Q2.a

> [!INDICATION]
> Définis le succès en regardant ce que compte $X$. Explique l’effet de la remise sur les épreuves successives.

#### Solution

Chaque tirage est une épreuve de Bernoulli. Le succès est l’obtention d’un test positif. Son paramètre est $p=0{,}45$, obtenu à la Q1.c. Le modèle du tirage avec remise assure que les vingt épreuves ont toutes ce même paramètre et sont indépendantes. La variable $X$ compte leurs succès, donc

$$
\boxed{X\sim\mathcal B(20\,;\,0{,}45)}
$$

### Q2.b

> [!INDICATION]
> Traduis « exactement » par un événement portant sur une seule valeur de $X$. Utilise la formule de la loi binomiale.

#### Solution

Pour obtenir cinq tests positifs, on choisit leurs cinq positions parmi vingt. Pour un choix fixé de positions, l’indépendance donne un facteur $0{,}45$ pour chacun des cinq succès et un facteur $0{,}55$ pour chacun des quinze échecs. La formule binomiale donne

$$
\begin{aligned}
P(X=5)&=\binom{20}{5}(0{,}45)^5(0{,}55)^{15}\\
&\approx\boxed{0{,}036}
\end{aligned}
$$

La calculatrice donne environ $0{,}0364709$ avant arrondi au millième.

### Q2.c

> [!INDICATION]
> Énumère les valeurs de $X$ permises par « au plus ». Pense à inclure le cas où aucun test n’est positif.

#### Solution

Les événements « obtenir $k$ tests positifs » sont deux à deux disjoints. On additionne leurs probabilités pour $k$ allant de $0$ à $8$, bornes incluses.

$$
\begin{aligned}
P(X\leq 8)&=\sum_{k=0}^{8}\binom{20}{k}(0{,}45)^k(0{,}55)^{20-k}\\
&\approx\boxed{0{,}414}
\end{aligned}
$$

La fonction binomiale cumulée de la calculatrice permet d’obtenir la somme directement, sans arrondir les termes intermédiaires.

### Q2.d

> [!INDICATION]
> Applique la formule de l’espérance d’une loi binomiale, puis interprète le résultat en imaginant de répéter l’échantillonnage.

#### Solution

L’espérance d’une variable de loi $\mathcal B(n\,;\,p)$ vaut $np$. Le paramètre $n$ est le nombre de chats dans un échantillon et $p$ la probabilité d’un test positif.

$$
\begin{aligned}
\mathbb E(X)&=20\times0{,}45\\
&=\boxed{9}
\end{aligned}
$$

**Si l’on répète un grand nombre de fois le prélèvement de vingt chats selon ce modèle, le nombre moyen de tests positifs se rapproche de neuf par échantillon.**

### Q3.a

> [!INDICATION]
> Cherche l’événement contraire d’« au moins un ». Calcule sa probabilité grâce à l’indépendance des tirages.

#### Solution

L’événement contraire est « chacun des $n$ tests est négatif ». À chaque tirage, la probabilité d’un test négatif est $1-0{,}45$, soit $0{,}55$. Les $n$ résultats sont indépendants, donc la probabilité de l’événement contraire est le produit de $n$ facteurs égaux à $0{,}55$.

$$
\boxed{p_n=1-(0{,}55)^n}
$$

### Q3.b

> [!INDICATION]
> Relie la valeur de `P` à celle de `n` avant chaque test de la boucle. Traduis ensuite la condition de sortie.

#### Solution

À l’entrée, `n` et `P` valent zéro, ce qui donne bien `P` égal à $p_0$. Au cours d’un tour de boucle, le programme ajoute une unité à `n` et recalcule $p_n$ pour ce nouveau rang.

Dès que `P` atteint ou dépasse $0{,}99$, le programme sort de la boucle. Les tailles sont examinées dans l’ordre. Le seuil finit par être atteint puisque $p_n$ tend vers $1$.

**La fonction renvoie la plus petite taille d’échantillon pour laquelle la probabilité d’obtenir au moins un test positif est supérieure ou égale à $0{,}99$.**

### Q3.c

> [!INDICATION]
> Écris l’inégalité qui fait sortir de la boucle. Isole la puissance, puis détermine à partir de quel entier l’inégalité est satisfaite.

#### Solution

La condition $p_n\geq0{,}99$ équivaut à $(0{,}55)^n\leq0{,}01$. La fonction logarithme est croissante sur $]0\,;\,+\infty[$, d’où l’inégalité équivalente

$$
n\ln(0{,}55)\leq\ln(0{,}01)
$$

On divise par $\ln(0{,}55)$, qui est strictement négatif. L’inégalité change de sens.

$$
n\geq\frac{\ln(0{,}01)}{\ln(0{,}55)}
$$

Le quotient vaut environ $7{,}703$. **Le plus petit entier qui convient est $8$. C’est la valeur renvoyée.**

## Exercice 3, commun à tous les candidats (5 points)

Le tableur suggère une formule pour les quotients. Les questions suivantes en établissent la validité sur tous les rangs.

**Rappel de cours.** Une preuve par récurrence vérifie le premier rang, puis transmet la propriété du rang $n$ au rang $n+1$. Dans une suite arithmétique, on obtient le terme de rang $n$ en ajoutant $n$ fois la raison au premier terme.

### Q1

> [!INDICATION]
> Dans le tableau, compare les valeurs du quotient sur deux lignes successives. Tu peux recalculer les premiers termes à partir de $u_0$.

#### Solution

On lit les quotients dans la dernière colonne du tableau. Pour retrouver cette lecture à partir du texte, on applique la récurrence à partir de $u_0=1$ et on forme les quotients avec les termes exacts.

| Rang $n$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | :---: | :---: | :---: | :---: | :---: |
| Terme exact $u_n$ | $1$ | $\frac45$ | $\frac23$ | $\frac47$ | $\frac12$ |
| Quotient $\frac4{u_n}$ | $4$ | $5$ | $6$ | $7$ | $8$ |

Le quotient commence à $4$ et augmente de $1$ sur les lignes affichées. On conjecture

$$
\boxed{\frac4{u_n}=n+4}
$$

> [!PIEGE]
> Les termes $u_n$ sont affichés arrondis à deux décimales. Recalculer $\frac{4}{0{,}57}$ à partir de la valeur affichée donne $7{,}02$, et non $7$ : lire la conjecture sur la colonne des quotients, puis la démontrer avec les termes exacts.

### Q2

> [!INDICATION]
> Une fois le rang initial vérifié, suppose $u_n>0$. Examine séparément les signes du numérateur et du dénominateur de $u_{n+1}$.

#### Solution

Au rang $0$, on a $u_0=1$, donc la propriété est vraie.

Pour l’hérédité, on suppose $u_n>0$ à un rang $n$ fixé. Le numérateur $4u_n$ est alors strictement positif. Le dénominateur $u_n+4$ l’est aussi, donc le quotient est bien défini et strictement positif.

$$
u_{n+1}=\frac{4u_n}{u_n+4}
$$

**Par récurrence, $u_n>0$ pour tout entier naturel $n$.**

### Q3

> [!INDICATION]
> Mets $u_{n+1}-u_n$ au même dénominateur, puis utilise le résultat de la Q2.

#### Solution

En remplaçant $u_{n+1}$ par la relation de récurrence, on obtient

$$
\begin{aligned}
u_{n+1}-u_n&=\frac{4u_n-u_n(u_n+4)}{u_n+4}\\
&=-\frac{u_n^2}{u_n+4}
\end{aligned}
$$

Le carré $u_n^2$ est strictement positif puisque $u_n>0$. Le dénominateur est lui aussi strictement positif. La différence est donc négative à chaque rang et **la suite $(u_n)$ est strictement décroissante.**

### Q4

> [!INDICATION]
> Relie le sens de variation trouvé à la Q3 et la borne inférieure donnée par la Q2 à un théorème de convergence.

#### Solution

D’après la Q2, tous les termes sont supérieurs à $0$, qui est donc un minorant. D’après la Q3, la suite est décroissante. Le théorème de convergence monotone assure que **$(u_n)$ converge vers un réel $\ell\geq0$.**

> [!METHODE]
> Le théorème de convergence monotone donne l’existence d’une limite finie. Pour déterminer sa valeur, on peut chercher une expression du terme général, comme aux deux questions suivantes.

### Q5

> [!INDICATION]
> Remplace $u_{n+1}$ dans $\frac4{u_{n+1}}$. Pour reconnaître une suite arithmétique, cherche une différence constante entre deux termes consécutifs.

#### Solution

La positivité démontrée à la Q2 autorise le passage aux inverses. On obtient

$$
\begin{aligned}
v_{n+1}&=\frac{4}{u_{n+1}}\\
&=\frac{u_n+4}{u_n}\\
&=1+\frac{4}{u_n}\\
&=1+v_n
\end{aligned}
$$

La différence $v_{n+1}-v_n$ vaut toujours $1$, ce qui donne la raison de cette suite arithmétique. Son premier terme est $v_0=4$.

En ajoutant $n$ fois la raison au premier terme, on obtient, pour tout entier naturel $n$,

$$
\boxed{v_n=4+n}
$$

### Q6

> [!INDICATION]
> Isole $u_n$ dans la relation entre $v_n$ et $u_n$. Étudie la limite de l’expression obtenue.

#### Solution

L’égalité $v_n=\frac4{u_n}$ et la formule de la Q5 donnent, pour tout entier naturel $n$,

$$
\boxed{u_n=\frac4{n+4}}
$$

Le numérateur reste constant et le dénominateur croît sans borne.

$$
\boxed{\lim_{n\to+\infty}u_n=0}
$$

## Exercice A — Partie I

On étudie $h$ pour pouvoir repérer son unique zéro et le signe de la fonction. **Rappel de cours.** Le signe de la dérivée détermine les variations. Le théorème des valeurs intermédiaires garantit qu’une fonction continue prend les valeurs comprises entre ses valeurs aux bornes. La stricte monotonie sur un intervalle garantit qu’elle prend chacune de ses valeurs au plus une fois sur cet intervalle.

### Q1

> [!INDICATION]
> Près de zéro, traite le terme avec le logarithme comme un produit. En $+\infty$, fais apparaître le quotient de croissance comparée $\frac{\ln(x)}{x}$.

#### Solution

Le domaine impose de s’approcher de $0$ par la droite. Le logarithme tend vers $-\infty$ et le facteur $\frac1{x^2}$ vers $+\infty$. Le produit tend vers $-\infty$, et l’ajout de $1$ conserve cette limite.

$$
\boxed{\lim_{x\to0^+}h(x)=-\infty}
$$

En $+\infty$, on réécrit le terme variable sous la forme

$$
\frac{\ln(x)}{x^2}=\frac{\ln(x)}x\cdot\frac1x
$$

Le premier facteur tend vers $0$ par croissance comparée et le second tend aussi vers $0$. Il reste donc le terme constant dans la limite.

$$
\boxed{\lim_{x\to+\infty}h(x)=1}
$$

### Q2

> [!INDICATION]
> Écris le terme variable sous la forme d’un produit de $\ln(x)$ par une puissance de $x$. Dérive chaque facteur.

#### Solution

La dérivée de $\ln(x)$ est $\frac1x$. Celle de $x^{-2}$ est $-2x^{-3}$. En appliquant la formule de dérivation d’un produit, puis en factorisant par $x^{-3}$, on obtient

$$
\begin{aligned}
h'(x)&=\frac1x x^{-2}-2x^{-3}\ln(x)\\
&=\boxed{\frac{1-2\ln(x)}{x^3}}
\end{aligned}
$$

### Q3

> [!INDICATION]
> Sur le domaine, identifie le facteur qui décide du signe de $h'(x)$. Utilise la croissance du logarithme pour repérer le changement de signe.

#### Solution

Sur $]0\,;\,+\infty[$, le dénominateur $x^3$ est positif. Le signe de $h'(x)$ est donc celui de $1-2\ln(x)$. Le numérateur s’annule quand $\ln(x)=\frac12$, soit pour $x=\sqrt e$. Il est positif à gauche de ce point et négatif à droite.

**La fonction $h$ est strictement croissante sur $]0\,;\,\sqrt e]$ et strictement décroissante sur $[\sqrt e\,;\,+\infty[$.** Sa valeur maximale est

$$
h(\sqrt e)=1+\frac{1}{2e}
$$

### Q4

> [!INDICATION]
> Pour montrer l’existence d’un zéro dans l’intervalle demandé, calcule les signes aux deux bornes et pense à la continuité.

> [!INDICATION]
> Pour l’unicité sur tout le domaine, étudie la portion $]0\,;\,1]$ avec les variations. Sur le reste du domaine, regarde directement le signe du logarithme.

#### Solution

Comme $1<\sqrt e$, la fonction $h$ est strictement croissante sur $]0\,;\,1]$. Elle est continue sur $\left[\frac12\,;\,1\right]$, et ses valeurs aux bornes sont de signes opposés.

$$
\begin{aligned}
h\left(\frac12\right)&=1-4\ln(2)\\
&\approx -1{,}773\\[3pt]
h(1)&=1
\end{aligned}
$$

Par le théorème des valeurs intermédiaires, $h$ s’annule au moins une fois entre $\frac12$ et $1$. La stricte croissance donne l’unicité sur $]0\,;\,1]$.

Pour tout $x\geq1$, le logarithme est positif ou nul, donc $h(x)\geq1$. **Il existe exactement une solution $\alpha$ sur $]0\,;\,+\infty[$, avec $\frac12<\alpha<1$.**

> [!METHODE]
> Pour une équation sur un grand domaine, on peut prouver l’existence et l’unicité sur une première portion monotone. Il reste à contrôler les valeurs de la fonction sur les autres portions.

### Q5

> [!INDICATION]
> Compare $h(x)$ à $h(\alpha)$ à l’aide des variations sur $]0\,;\,1]$. Pour $x\geq1$, relis l’expression de $h$.

#### Solution

Sur $]0\,;\,1]$, la fonction est strictement croissante et la valeur au point $\alpha$ est nulle. Elle prend donc des valeurs négatives avant $\alpha$ et positives entre cette abscisse et 1.

Sur $[1\,;\,+\infty[$, la positivité de $h$ suit de $h(x)\geq1$.

| $x$ | $]0\,;\,\alpha[$ | $\alpha$ | $]\alpha\,;\,+\infty[$ |
| --- | :---: | :---: | :---: |
| Signe de $h(x)$ | $-$ | $0$ | $+$ |

## Exercice A — Partie II

On réutilise une étude de signe pour comparer les ordonnées de deux courbes à abscisse commune. Lorsque la différence des ordonnées s’annule, les courbes se rencontrent.

### Q1

> [!INDICATION]
> Écris la soustraction avec des parenthèses autour de $f_2(x)$, puis regroupe les termes constants et les termes contenant $\ln(x)$.

#### Solution

Les termes $x$ s’annulent. Les constantes donnent $-1+2$. Les deux termes logarithmiques ont le même dénominateur et se regroupent.

$$
\begin{aligned}
f_1(x)-f_2(x)&=x-1-\frac{\ln(x)}{x^2}-\left(x-2-\frac{2\ln(x)}{x^2}\right)\\
&=1+\frac{\ln(x)}{x^2}\\
&=\boxed{h(x)}
\end{aligned}
$$

### Q2

> [!INDICATION]
> Reprends le tableau de signes de $h$ et traduis chaque signe en une comparaison entre les ordonnées de $\mathcal C_1$ et de $\mathcal C_2$.

> [!INDICATION]
> À l’intersection, utilise $h(\alpha)=0$ pour simplifier le terme logarithmique dans l’une des deux fonctions.

#### Solution

Sur $]0\,;\,\alpha[$, la différence des ordonnées est négative. La courbe $\mathcal C_1$ est donc au-dessous de $\mathcal C_2$. Sur $]\alpha\,;\,+\infty[$, la différence des ordonnées est positive. La courbe $\mathcal C_1$ est donc au-dessus de $\mathcal C_2$.

Il y a une seule égalité des ordonnées, à l’abscisse $\alpha$, où $h$ s’annule. Cette annulation donne

$$
\frac{\ln(\alpha)}{\alpha^2}=-1
$$

On simplifie alors l’expression de l’ordonnée commune.

$$
\begin{aligned}
f_1(\alpha)&=\alpha-1-(-1)\\
&=\alpha
\end{aligned}
$$

**Les deux courbes se rencontrent uniquement en $(\alpha\,;\,\alpha)$.**

## Exercice B — Partie I

La courbe fournie représente $f'$. **Rappel de cours.** Le signe de $f'$ indique les variations de $f$. La monotonie de $f'$ indique la convexité de $f$. Pour la première lecture, on repère la position de la courbe par rapport à l’axe des abscisses. Pour la seconde, on suit la courbe de gauche à droite.

### Q1

> [!INDICATION]
> Repère où la courbe de $f'$ traverse l’axe des abscisses, puis lis son signe de chaque côté.

#### Solution

Sur la portion tracée, la courbe de $f'$ coupe l’axe des abscisses en $x=-1$. Elle est au-dessus de l’axe à gauche de cette abscisse et au-dessous à droite.

On conjecture que $f'$ est positive sur $]-\infty\,;\,-1[$ et négative sur $]-1\,;\,+\infty[$. Le calcul de la partie II le confirme puisque $f'$ a le signe de $-x-1$.

**La lecture conduit à conjecturer que $f$ est strictement croissante sur $]-\infty\,;\,-1]$ et strictement décroissante sur $[-1\,;\,+\infty[$.**

### Q2

> [!INDICATION]
> Suis les variations de la courbe de $f'$. Quel lien y a-t-il entre les variations de la pente et la convexité de $f$ ?

#### Solution

Le tracé de $f'$ descend jusqu’à l’abscisse $0$, puis remonte. On conjecture donc que les pentes des tangentes à $\mathcal C$ décroissent jusqu’en $0$, puis croissent.

**Cela donne une fonction $f$ concave sur $]-\infty\,;\,0]$ et convexe sur $[0\,;\,+\infty[$.**

Le calcul de la partie II donne $f''(x)=xe^{-x}$. Le signe de cette expression confirme le changement de sens de variation de $f'$ à l’abscisse $0$.

## Exercice B — Partie II

L’expression de $f$ permet de démontrer les deux conjectures. **Rappel de cours.** La limite $\lim_{x\to+\infty}xe^{-x}=0$ relève des croissances comparées. Une limite finie $\ell$ en $+\infty$ donne une asymptote horizontale d’équation $y=\ell$. Pour une fonction deux fois dérivable, un changement de signe de la dérivée seconde indique un changement de convexité.

### Q1

> [!INDICATION]
> Développe le produit. Pour le terme en $xe^{-x}$, écris l’exponentielle au dénominateur et utilise les croissances comparées.

#### Solution

On distribue $e^{-x}$ sur les deux termes de $x+2$, puis on utilise $e^{-x}=\frac1{e^x}$ pour le premier terme.

$$
\begin{aligned}
f(x)&=xe^{-x}+2e^{-x}\\
&=\boxed{\frac{x}{e^x}+2e^{-x}}
\end{aligned}
$$

Le premier terme tend vers $0$ en $+\infty$ par croissance comparée. Le second tend aussi vers $0$, puisque $e^x$ tend vers $+\infty$.

$$
\boxed{\lim_{x\to+\infty}f(x)=0}
$$

**L’axe des abscisses, d’équation $y=0$, est une asymptote horizontale en $+\infty$.**

### Q2.a

> [!INDICATION]
> Dérive le produit $(x+2)e^{-x}$ en tenant compte de la dérivée de $-x$ dans l’exponentielle.

#### Solution

La dérivée de $x+2$ vaut $1$. Celle de $e^{-x}$ vaut $-e^{-x}$. La règle du produit, puis la mise en facteur de l’exponentielle, donnent

$$
\begin{aligned}
f'(x)&=e^{-x}-(x+2)e^{-x}\\
&=\boxed{(-x-1)e^{-x}}
\end{aligned}
$$

### Q2.b

> [!INDICATION]
> Repère le facteur de $f'$ qui peut changer de signe. Calcule la valeur de $f$ au point où $f'$ s’annule et reprends les limites aux deux extrémités.

#### Solution

Comme $e^{-x}>0$ sur $\mathbb R$, la dérivée a le signe de $-x-1$. Elle est strictement positive pour $x<-1$, nulle en $-1$ et strictement négative pour $x>-1$.

**La fonction $f$ croît jusqu’en $-1$, puis décroît.** Au point où le sens de variation change, on obtient

$$
f(-1)=e
$$

Le tableau combine ce maximum, la limite en $-\infty$ admise dans l’énoncé et la limite en $+\infty$ calculée à la Q1.

| $x$ | $-\infty$ | $]-\infty\,;\,-1[$ | $-1$ | $]-1\,;\,+\infty[$ | $+\infty$ |
| --- | :---: | :---: | :---: | :---: | :---: |
| Signe de $f'(x)$ | | $+$ | $0$ | $-$ | |
| Variations de $f$ | $-\infty$ | $\nearrow$ | $e$ | $\searrow$ | $0$ |

### Q2.c

> [!INDICATION]
> Calcule $f$ aux bornes de l’intervalle demandé. Explique comment la continuité et le sens de variation permettent de répondre.

> [!INDICATION]
> À la calculatrice, cherche deux abscisses proches dont les images encadrent $2$. Utilise ensuite le sens de variation pour encadrer l’abscisse cherchée.

#### Solution

La fonction $f$ est continue et strictement croissante sur $[-2\,;\,-1]$. Au bord gauche, $f(-2)=0$. Au bord droit, $f(-1)=e$, qui est supérieur à $2$. Le théorème des valeurs intermédiaires donne une solution $\alpha$ dans l’intervalle et la stricte croissance impose son unicité.

Pour approcher la solution, on évalue $f(x)$ sur l’intervalle jusqu’à obtenir deux abscisses consécutives au centième dont les images sont de part et d’autre de $2$.

$$
\begin{aligned}
f(-1{,}60)&\approx 1{,}981\\
f(-1{,}59)&\approx 2{,}011
\end{aligned}
$$

On en déduit $-1{,}60<\alpha<-1{,}59$. **Une valeur approchée au dixième de $\alpha$ est $-1{,}6$.**

> [!PIEGE]
> Précise l’intervalle où tu conclus à l’unicité. La valeur $f(0)=2$ fournit aussi une solution sur la branche décroissante, en dehors de l’intervalle demandé.

### Q3

> [!INDICATION]
> Dérive à nouveau le produit obtenu à la Q2.a. Étudie le signe du résultat à gauche et à droite de $0$.

#### Solution

On applique la règle du produit à $f'(x)=(-x-1)e^{-x}$.

$$
\begin{aligned}
f''(x)&=-e^{-x}+(x+1)e^{-x}\\
&=\boxed{xe^{-x}}
\end{aligned}
$$

Le facteur exponentiel est strictement positif. La dérivée seconde est négative avant $0$ et positive après $0$. **La fonction $f$ est donc concave sur $]-\infty\,;\,0]$ et convexe sur $[0\,;\,+\infty[$.**

Ce changement de convexité en $0$ donne un point d’inflexion. Comme $f(0)=2$, il s’agit de **$A(0\,;\,2)$**.

## Bilan

- En géométrie dans l’espace, chercher d’abord une direction et un point. Dans l’exercice 1, la Q3 les combine pour établir l’égalité de deux droites, tandis que la Q4 utilise la normale à un plan.
- En probabilités, repérer le groupe sur lequel on conditionne, puis distinguer valeur exacte, cumul et événement contraire. Les Q1.d, Q2.c et Q3.a de l’exercice 2 font travailler ces trois réflexes.
- Pour les suites, revoir l’initialisation et l’hérédité, puis les hypothèses du théorème de convergence monotone. La Q5 de l’exercice 3 montre comment une suite définie par un quotient peut rendre calculable le terme général.
- En analyse, vérifier sur quel intervalle la fonction est continue et strictement monotone avant d’affirmer l’unicité. Les Q4 de la partie I de A et Q2.c de la partie II de B donnent deux applications.
- Pour réviser la convexité, refaire les lectures graphiques de la partie I de B et les confronter aux signes de $f'$ et de $f''$ obtenus dans la partie II.
