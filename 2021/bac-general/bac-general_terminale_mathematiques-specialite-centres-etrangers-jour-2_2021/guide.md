# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d68b42de054f68e73b05619241964b929fdea0e9#diff-7d48774daa6d6b83b9479ede054ea65101161ff73864e83e9eefe3200f3699c7) |

## Présentation du sujet

L’épreuve dure quatre heures. Les exercices 1, 2 et 3 sont communs. Le candidat traite aussi une seule des deux options, A ou B, qu’il indique sur sa copie. Chacun des quatre exercices traités vaut cinq points. La calculatrice avec mode examen actif ou la calculatrice sans mémoire de type collège est autorisée.

- **Exercice 1.** Cinq questions de cours et de calcul rapide font intervenir la tangente, les limites, la loi binomiale et le dénombrement. La copie porte les réponses choisies. Les calculs figurent dans le guidé pour permettre de vérifier les choix.
- **Exercice 2.** Le niveau d’équilibre du nombre de panneaux solaires intervient dans une récurrence, une suite géométrique et un modèle continu. Les premières questions sur les deux modèles sont directes. Le calcul du seuil demande d’être attentif au mot « strictement ».
- **Exercice 3.** Les coordonnées et une représentation paramétrique donnent les sommets d’un quadrilatère dans un cube. Les deux parties suivent le même raisonnement, d’abord avec une valeur de $a$, puis avec un paramètre.
- **Options.** L’option A relie une espérance au signe d’une fonction logarithmique. L’option B enchaîne lecture de tangente, équation différentielle et étude du signe d’une dérivée.

On peut consacrer 30 minutes au QCM, une heure à chacun des trois autres exercices et 30 minutes à la reprise et à la relecture. Les variations et limites de l’exercice 2 ainsi que les premiers calculs de coordonnées de l’exercice 3 sont abordables séparément.

## Exercice 1 — Commun à tous les candidats

Une seule réponse est exacte par question. Elle rapporte un point.

### Q1

> [!INDICATION]
> Repérez les deux quantités à calculer pour écrire une tangente au point d’abscisse $1$. Réécrivez le dernier terme de $g$ avec la puissance $x^{-1}$ pour le dériver.

#### Solution

Le point de tangence a pour ordonnée $g(1)=0$. Pour $x>0$, la dérivée de $-3x^{-1}$ vaut $3x^{-2}$. On obtient

$$g'(x)=2x+2+\frac3{x^2}$$

En $1$, on trouve $g'(1)=7$. La tangente au point d’abscisse $1$ passe par $(1\,;\,0)$ et a pour pente $7$. **Réponse a.**

$$\boxed{y=7(x-1)}$$

> [!METHODE]
> Au point d’abscisse $a$, la tangente a pour équation $y=g(a)+g'(a)(x-a)$. On utilise $g(a)$ pour placer le point de tangence et $g'(a)$ pour donner la pente à la droite.

### Q2

> [!INDICATION]
> Pour $n>0$, divisez le numérateur et le dénominateur par $n$ afin de faire apparaître un terme de limite connue.

#### Solution

Pour tout entier $n>0$,

$$v_n=\frac{3}{1+\frac2n}$$

Le terme $\frac2n$ tend vers $0$. Le dénominateur tend vers $1$, qui est non nul. Le passage à la limite dans le quotient donne **la réponse b**.

$$\boxed{\lim_{n\to+\infty}v_n=3}$$

### Q3

> [!INDICATION]
> Prenez comme succès le tirage d’une boule noire. Quel est l’effet de la remise sur la probabilité de succès d’un tirage à l’autre ?

> [!INDICATION]
> Comptez le nombre de façons de placer les quatre succès parmi les dix tirages. Utilisez la probabilité d’une suite de couleurs fixée.

#### Solution

Avec remise, les dix tirages sont indépendants et la probabilité de tirer une boule noire reste $\frac6{10}$. Le nombre $X$ de boules noires suit la loi binomiale de paramètres $10$ et $0{,}6$.

Chaque suite de couleurs comportant quatre noires et six rouges a pour probabilité $0{,}6^4\times0{,}4^6$. Il y a $\binom{10}{4}$ façons de choisir les positions des boules noires. La probabilité cherchée est donc le produit $\binom{10}{4}0{,}6^4\times0{,}4^6$. Il vaut $0{,}111476736$, soit **$0{,}1115$ à $10^{-4}$ près, réponse c**.

### Q4

> [!INDICATION]
> Factorisez par $\mathrm{e}^x$ et utilisez la croissance comparée de $x$ et de l’exponentielle.

#### Solution

On écrit

$$f(x)=\mathrm{e}^x\left(3-\frac{x}{\mathrm{e}^x}\right)$$

En $+\infty$, le quotient $\frac{x}{\mathrm{e}^x}$ tend vers $0$. La parenthèse tend donc vers un réel strictement positif, $3$, tandis que $\mathrm{e}^x$ tend vers $+\infty$. Le produit tend vers $+\infty$. **Réponse b.**

### Q5

> [!INDICATION]
> Appliquez le principe multiplicatif aux huit positions. Dans quel cas le logiciel doit-il tester tous les codes ?

#### Solution

Il y a $36$ choix à chacune des huit positions. Le nombre de codes possibles vaut

$$N=36^8$$

Dans le pire cas, le bon code est testé en dernier. Au rythme donné de $10^8$ essais par seconde, la durée maximale estimée en secondes est

$$T=\frac{36^8}{10^8}$$

Cela représente environ $28\,211$ secondes. Pour convertir en heures, on divise par $3\,600$.

$$\frac{T}{3\,600}\approx7{,}84$$

La durée maximale est **d’environ huit heures, réponse b**.

## Exercice 2 — Partie A — Modélisation à l’aide d’une suite

Une récurrence décrit le passage d’une année à la suivante. Pour une relation affine, un niveau d’équilibre est une valeur qui se reproduit d’une année sur l’autre. L’écart à ce niveau permet souvent de retrouver une suite géométrique.

### Q1.a

> [!INDICATION]
> Écrivez le nombre de panneaux qui subsistent après les retraits de l’année. Intégrez ensuite l’apport des nouvelles installations.

#### Solution

Le rang $0$ correspond au 1er janvier 2020, donc $u_0=10\,560$. La centrale conserve $98\,\%$ des $u_n$ panneaux en place et en installe $250$ de plus. Le terme $0{,}98u_n$ représente les panneaux conservés.

$$\boxed{u_{n+1}=0{,}98u_n+250}$$

### Q1.b

> [!INDICATION]
> Faites calculer les termes successifs à la calculatrice. Relevez l’indice du premier terme qui vérifie l’inégalité demandée et contrôlez le terme précédent.

#### Solution

On entre le terme initial et la récurrence en mode suite, puis on lit les termes successifs jusqu’au premier dépassement. Les valeurs de part et d’autre du seuil sont arrondies au centième.

| Rang $n$ | $67$ | $68$ |
| :--- | :---: | :---: |
| Valeur approchée de $u_n$ | $11\,998{,}87$ | $12\,008{,}89$ |

Comme $u_n$ représente l’effectif au 1er janvier de l’année $2020+n$, le dépassement intervient **au bout de 68 ans, le 1er janvier 2088**.

### Q1.c

> [!INDICATION]
> La condition du `while` décrit les valeurs pour lesquelles on veut continuer. Demandez-vous ce que le programme doit faire si `u` vaut exactement `12000`.

#### Solution

```python
u = 10560
n = 0
while u <= 12000:
    u = 0.98 * u + 250
    n = n + 1
```

Au départ, `u` contient $u_0$ et `n` vaut zéro. Chaque passage calcule le terme suivant et augmente son rang d’une unité. À chaque test, `u` contient donc le terme d’indice `n`. La boucle s’arrête au premier dépassement, avec **`n = 68`**.

> [!PIEGE]
> Le seuil se teste sur la valeur de `u` calculée par le modèle. Les arrondis servent à afficher les résultats sur la copie.

### Q2

> [!INDICATION]
> Vérifiez la majoration au rang $0$. Pour l’hérédité, comparez le terme suivant avec l’image de $12\,500$ par la même transformation.

#### Solution

**Initialisation.** Comme $u_0=10\,560$, la majoration par $12\,500$ est vraie au rang $0$.

**Hérédité.** Supposons que $u_n\leqslant12\,500$ pour un entier naturel $n$. Le coefficient $0{,}98$ étant positif, la multiplication conserve le sens de l’inégalité. Après ajout de $250$, il vient

$$u_{n+1}\leqslant0{,}98\times12\,500+250$$

Le membre de droite vaut précisément $12\,500$. La majoration est donc vraie au rang $n+1$.

**Conclusion.** Le principe de récurrence donne

$$\boxed{u_n\leqslant12\,500}$$

pour tout entier naturel $n$.

### Q3

> [!INDICATION]
> Calculez $u_{n+1}-u_n$ et faites apparaître l’écart entre $u_n$ et le majorant de Q2.

#### Solution

La récurrence donne

$$u_{n+1}-u_n=250-0{,}02u_n$$

Comme $250=0{,}02\times12\,500$, cette différence s’écrit

$$u_{n+1}-u_n=0{,}02(12\,500-u_n)$$

D’après Q2, le facteur entre parenthèses est positif ou nul. Ainsi $u_{n+1}\geqslant u_n$ pour tout $n$ et **la suite $(u_n)$ est croissante**.

### Q4

> [!INDICATION]
> Cherchez le théorème qui combine la variation établie en Q3 et la borne établie en Q2.

#### Solution

Toute suite croissante et majorée converge vers une limite réelle. Ici, $(u_n)$ est croissante d’après Q3 et majorée par $12\,500$ d’après Q2. Les deux hypothèses sont vérifiées, donc **$(u_n)$ converge**.

### Q5.a

> [!INDICATION]
> Écrivez $v_{n+1}$ à partir de $u_{n+1}$. Réutilisez le calcul fait sur le majorant au rang suivant pour simplifier la constante.

#### Solution

Le nombre $12\,500$ vérifie

$$12\,500=0{,}98\times12\,500+250$$

On soustrait cette égalité à la relation de récurrence. Les termes $250$ se compensent.

$$u_{n+1}-12\,500=0{,}98(u_n-12\,500)$$

Ainsi

$$\boxed{v_{n+1}=0{,}98v_n}$$

La suite $(v_n)$ est géométrique de raison $0{,}98$, avec $v_0=u_0-12\,500$.

$$\boxed{v_0=-1\,940}$$

> [!METHODE]
> Avec une récurrence $u_{n+1}=qu_n+b$, cherchez une valeur $L$ vérifiant $L=qL+b$. Soustraire cette dernière égalité à la récurrence fait apparaître l’écart $u_n-L$ avec le même coefficient $q$.

### Q5.b

> [!INDICATION]
> Rappelez-vous combien de fois on multiplie par la raison pour aller du rang $0$ au rang $n$.

#### Solution

Le terme général d’une suite géométrique de raison $q$ et de premier terme $v_0$ s’écrit $v_n=v_0q^n$. On remplace les deux données par les valeurs obtenues en Q5.a.

$$\boxed{v_n=-1\,940\times0{,}98^n}$$

### Q5.c

> [!INDICATION]
> Isolez $u_n$ dans la définition de $v_n$. Vérifiez le rang de départ dans l’expression obtenue.

#### Solution

La définition de $v_n$ donne $u_n=12\,500+v_n$. Avec le résultat précédent,

$$\boxed{u_n=12\,500-1\,940\times0{,}98^n}$$

Au rang $0$, la puissance vaut $1$. L’expression redonne bien $10\,560$.

### Q5.d

> [!INDICATION]
> Situez la raison de la suite géométrique par rapport à $0$ et à $1$. Examinez ensuite ce qui reste dans l’expression de $u_n$ à long terme.

#### Solution

Pour une raison strictement comprise entre $0$ et $1$, les puissances tendent vers zéro. Ici,

$$\lim_{n\to+\infty}0{,}98^n=0$$

Dans l’expression de $u_n$, l’écart au niveau d’équilibre tend donc vers zéro.

$$\boxed{\lim_{n\to+\infty}u_n=12\,500}$$

À long terme, le modèle prévoit **un nombre de panneaux qui se rapproche de $12\,500$ par valeurs inférieures**. À ce niveau, $2\,\%$ de pertes représentent $250$ panneaux, compensés par les installations de l’année.

## Exercice 2 — Partie B — Modélisation à l’aide d’une fonction

Le temps $x$ est ici une durée réelle. Le signe de la dérivée donne le sens de variation et un calcul d’inégalité permet de dater le dépassement du seuil.

### Q1

> [!INDICATION]
> Pour dériver le terme exponentiel, identifiez la fonction placée en exposant et calculez sa dérivée avant d’appliquer la formule de composition.

#### Solution

La dérivée de $\mathrm{e}^{w}$ vaut $w'\mathrm{e}^{w}$. Ici l’exposant $w(x)=-0{,}02x+1{,}4$ a pour dérivée $-0{,}02$. Le coefficient de l’exponentielle dans la dérivée est donc $(-500)\times(-0{,}02)$, soit $10$.

$$f'(x)=10\mathrm{e}^{-0{,}02x+1{,}4}$$

Cette expression est strictement positive pour tout $x\geqslant0$. **$f$ est strictement croissante sur $[0\,;\,+\infty[$.**

### Q2

> [!INDICATION]
> Commencez par déterminer la limite de l’exposant. Appliquez ensuite la limite correspondante de l’exponentielle.

#### Solution

Lorsque $x$ tend vers $+\infty$, l’exposant $-0{,}02x+1{,}4$ tend vers $-\infty$. L’exponentielle correspondante tend vers zéro, d’où

$$\boxed{\lim_{x\to+\infty}f(x)=12\,500}$$

La droite d’équation $y=12\,500$ est une asymptote horizontale à la courbe de ce modèle en $+\infty$.

### Q3

> [!INDICATION]
> Partez de $f(x)>12\,000$ et isolez le terme exponentiel. Écrivez le nombre auquel il est comparé sous la forme d’une exponentielle.

> [!INDICATION]
> Après la comparaison des exposants, contrôlez le sens de l’inégalité en isolant $x$. Interprétez aussi la valeur obtenue à l’égalité.

#### Solution

En retranchant $12\,500$ puis en divisant par $-500$, on voit que $f(x)>12\,000$ équivaut à

$$\mathrm{e}^{-0{,}02x+1{,}4}<1$$

Comme $1=\mathrm{e}^0$ et que l’exponentielle est strictement croissante, cette condition équivaut à

$$-0{,}02x+1{,}4<0$$

En ajoutant $0{,}02x$ des deux côtés, puis en divisant par $0{,}02$, on obtient

$$\boxed{x>70}$$

À $x=70$, le modèle donne exactement $12\,000$ panneaux. Le dépassement strict a lieu **dès que plus de 70 ans se sont écoulés**. Si l’on relève les valeurs chaque 1er janvier, le premier dépassement est au rang $71$, le 1er janvier 2091.

## Exercice 3 — Partie A — Cas où $a=\frac{2}{3}$

Le repère suit les trois arêtes issues de $A$. En prenant une arête du cube pour unité de longueur, ce repère est orthonormé. Les carrés des longueurs sont alors des sommes de carrés des coordonnées. Pour tester un angle droit, on calcule le produit scalaire des deux vecteurs issus du sommet.

### Q1

> [!INDICATION]
> Situez $F$ par rapport à $B$. Pour $I$, utilisez une diagonale de la face $ADHE$. Pour $J$, partez de $C$ et suivez la direction de $\overrightarrow{CG}$.

#### Solution

Le point $F$ est obtenu à partir de $B(1\,;\,0\,;\,0)$ par la translation de vecteur $\overrightarrow{AE}$. On a donc **$F(1\,;\,0\,;\,1)$**.

Le point $I$ est le milieu de la diagonale $[AH]$ de la face $ADHE$. Avec $A(0\,;\,0\,;\,0)$ et $H(0\,;\,1\,;\,1)$, on obtient **$I(0\,;\,\frac12\,;\,\frac12)$**.

On part de $C(1\,;\,1\,;\,0)$ et on ajoute les deux tiers du vecteur $\overrightarrow{CG}$, qui a les coordonnées $(0\,;\,0\,;\,1)$. Ainsi **$J(1\,;\,1\,;\,\frac23)$**.

### Q2

> [!INDICATION]
> Pour une représentation paramétrique, prenez un point connu de la droite puis un vecteur directeur fourni par le parallélisme avec $(FJ)$.

#### Solution

On soustrait les coordonnées de $F$ à celles de $J$.

$$\overrightarrow{FJ}=\begin{pmatrix}0\\1\\-\frac13\end{pmatrix}$$

Ce vecteur dirige $(d)$, qui passe par $I$. Un point $M$ appartient à $(d)$ exactement lorsque $\overrightarrow{IM}=t\overrightarrow{FJ}$ pour un réel $t$. En lisant les trois coordonnées, on obtient la représentation paramétrique suivante.

$$
\begin{cases}
x=0\\
y=\dfrac12+t\\
z=\dfrac12-\dfrac{t}{3}
\end{cases}
$$

### Q3.a

> [!INDICATION]
> Écrivez les deux coordonnées fixes sur $(AE)$. Imposez-les dans la représentation de $(d)$ pour trouver la valeur du paramètre.

#### Solution

Les points de $(AE)$ ont $x=0$ et $y=0$. Sur $(d)$, la première condition est automatique et la seconde donne $t=-\frac12$. La cote est alors

$$z=\frac12+\frac16$$

La cote vaut $\frac23$ et le paramètre est unique. L’intersection est **$K(0\,;\,0\,;\,\frac23)$**.

### Q3.b

> [!INDICATION]
> Reprenez le calcul d’intersection en déterminant cette fois l’ordonnée commune à tous les points de $(DH)$.

#### Solution

Les points de $(DH)$ ont $x=0$ et $y=1$. La seconde condition s’écrit $\frac12+t=1$ sur $(d)$. Elle donne uniquement $t=\frac12$. En reportant dans la dernière équation, on trouve

$$z=\frac12-\frac16$$

La cote vaut $\frac13$. L’unique point d’intersection est **$L(0\,;\,1\,;\,\frac13)$**.

### Q4.a

> [!INDICATION]
> Comparez les vecteurs portés par deux côtés opposés. Choisissez leur sens pour comparer deux déplacements orientés de la même façon.

#### Solution

En soustrayant les coordonnées de $K$ à celles de $L$, on obtient

$$\overrightarrow{KL}=\begin{pmatrix}0\\1\\-\frac13\end{pmatrix}$$

C’est le même vecteur que $\overrightarrow{FJ}$. Les premières coordonnées de $\overrightarrow{FK}$ et du vecteur non nul $\overrightarrow{FJ}$ sont respectivement $-1$ et $0$, ce qui assure leur non-colinéarité. L’égalité des vecteurs sur les côtés opposés établit que **$FJLK$ est un parallélogramme**.

### Q4.b

> [!INDICATION]
> Dans le parallélogramme, comparez les longueurs des deux côtés issus de $F$. Leurs carrés suffisent.

#### Solution

Le vecteur $\overrightarrow{FK}$ a pour coordonnées $(-1\,;\,0\,;\,-\frac13)$. Avec les coordonnées de $\overrightarrow{FJ}$ calculées en Q2, on obtient

$$FJ^2=1+\frac19$$

$$FK^2=1+\frac19$$

Ce parallélogramme a deux côtés consécutifs de même longueur, et donc quatre côtés de même longueur. **$FJLK$ est un losange.**

### Q4.c

> [!INDICATION]
> Après avoir établi que c’est un losange, vérifiez la condition supplémentaire qui en ferait un carré au sommet $F$.

#### Solution

Un losange est un carré s’il possède un angle droit. On teste l’angle au sommet $F$ avec les deux vecteurs de la question précédente. Les produits des premières coordonnées et des deuxièmes coordonnées sont nuls. Le produit des troisièmes coordonnées donne

$$\overrightarrow{FJ}\cdot\overrightarrow{FK}=\frac19$$

Les côtés issus de $F$ ne sont donc pas perpendiculaires. **$FJLK$ n’est pas un carré.**

## Exercice 3 — Partie B — Cas général

On conserve les critères de la partie A. Les coordonnées admises de $K$ et de $L$ permettent cette fois d’écrire les carrés des longueurs et le produit scalaire en fonction de $a$.

### Q1

> [!INDICATION]
> Reprenez le déplacement de $C$ à $J$ en gardant le coefficient $a$. Quelle coordonnée varie le long de $[CG]$ ?

#### Solution

Le point $C$ a pour coordonnées $(1\,;\,1\,;\,0)$. Le vecteur de déplacement de $C$ à $J$ est

$$a\overrightarrow{CG}=\begin{pmatrix}0\\0\\a\end{pmatrix}$$

Les deux premières coordonnées de $J$ sont donc celles de $C$, et la cote est $a$. Ainsi **$J(1\,;\,1\,;\,a)$**.

### Q2

> [!INDICATION]
> Reprenez l’égalité vectorielle de la partie A. Simplifiez en particulier la différence entre les cotes de $L$ et de $K$.

#### Solution

Avec $F$ et $J$, on obtient

$$\overrightarrow{FJ}=\begin{pmatrix}0\\1\\a-1\end{pmatrix}$$

Avec $K$ et $L$, on obtient

$$\overrightarrow{KL}=\begin{pmatrix}0\\1\\\frac a2-\left(1-\frac a2\right)\end{pmatrix}$$

La cote de $\overrightarrow{KL}$ se simplifie en $a-1$, d’où $\overrightarrow{KL}=\overrightarrow{FJ}$. Les abscisses de $\overrightarrow{FK}$ et du vecteur non nul $\overrightarrow{FJ}$ valent $-1$ et $0$, donc ces côtés sont non colinéaires pour toute valeur de $a$. **$FJLK$ est un parallélogramme pour tout $a\in[0\,;\,1]$.**

### Q3

> [!INDICATION]
> Écrivez les carrés des deux longueurs issues de $F$. Après simplification, utilisez le signe des expressions élevées au carré sur l’intervalle imposé.

#### Solution

Le parallélogramme est un losange exactement lorsque $FJ=FK$. Le vecteur $\overrightarrow{FJ}$ a été calculé en Q2. Les coordonnées de $\overrightarrow{FK}$ sont $(-1\,;\,0\,;\,-\frac a2)$. D’où

$$FJ^2=1+(1-a)^2$$

$$FK^2=1+\frac{a^2}{4}$$

L’égalité des longueurs équivaut à l’égalité de leurs carrés, puis à

$$(1-a)^2=\left(\frac a2\right)^2$$

Sur $[0\,;\,1]$, les deux expressions $1-a$ et $\frac a2$ sont positives ou nulles. On obtient donc $1-a=\frac a2$. Cette équation a une unique solution, qui appartient à l’intervalle imposé.

$$\boxed{a=\frac23}$$

### Q4

> [!INDICATION]
> Un carré doit déjà vérifier la condition de Q3. Examinez l’angle en $F$ à la seule valeur de $a$ qu’elle laisse possible.

#### Solution

Un carré est un losange, donc Q3 impose $a=\frac23$. Le produit scalaire des deux vecteurs issus de $F$ est donné, pour tout $a$, par

$$\overrightarrow{FJ}\cdot\overrightarrow{FK}=\frac{a(1-a)}2$$

À $a=\frac23$, il vaut $\frac19$, comme en partie A. L’angle en $F$ est non droit. **Il n’existe aucune valeur de $a$ donnant un carré.**

## Exercice A — Fonction $\ln$ — Partie A

Pour des événements indépendants, la probabilité qu’ils se réalisent tous est le produit de leurs probabilités. L’espérance d’une variable à valeurs finies est la moyenne de ses valeurs pondérées par leurs probabilités.

### Q1

> [!INDICATION]
> Comptez l’analyse commune à tous les échantillons, puis les analyses supplémentaires dans chacun des deux cas possibles pour le test du mélange.

#### Solution

On analyse d’abord le mélange des $n$ prélèvements. Si le résultat est négatif, on s’arrête à cette analyse. S’il est positif, on réalise en plus les $n$ analyses individuelles. **$X_n$ prend donc les valeurs $1$ et $n+1$.**

### Q2

> [!INDICATION]
> Traduisez « une seule analyse » en un événement portant sur l’état des $n$ personnes. Repérez l’hypothèse qui permet de multiplier les probabilités.

#### Solution

Dans le modèle, le test groupé est négatif lorsque les $n$ personnes sont toutes indemnes. Le tirage est assimilé à un tirage avec remise. On multiplie donc $n$ fois la probabilité $0{,}95$ d’obtenir une personne indemne, puisque les tirages sont indépendants. Cela donne **$P(X_n=1)=0{,}95^n$**.

L’autre résultat correspond à l’événement complémentaire. La loi est donc la suivante.

| $x_i$ | $1$ | $n+1$ |
| :--- | :---: | :---: |
| $P(X_n=x_i)$ | $0{,}95^n$ | $1-0{,}95^n$ |

### Q3

> [!INDICATION]
> Multipliez chaque nombre d’analyses possible par la probabilité correspondante et additionnez. Que mesure cette somme lorsqu’on répète l’expérience sur beaucoup d’échantillons de même taille ?

#### Solution

L’espérance représente **le nombre moyen d’analyses par échantillon** dans une longue série d’expériences du même type avec la même taille $n$. En pondérant les valeurs $1$ et $n+1$ par leurs probabilités, on trouve

$$E(X_n)=1\times0{,}95^n+(n+1)(1-0{,}95^n)$$

En développant, le coefficient de $0{,}95^n$ est $1-(n+1)$, soit $-n$. Il reste

$$\boxed{E(X_n)=n+1-n\times0{,}95^n}$$

## Exercice A — Fonction $\ln$ — Partie B

L’étude de $f$ sert ensuite à résoudre une inégalité portant sur un entier. La continuité permet de justifier l’existence d’une racine et les variations de $f$ donnent son unicité et le signe de la fonction sur chaque intervalle.

### Q1

> [!INDICATION]
> Dérivez $\ln(x)$ et le terme linéaire. Pour $x\geqslant20$, cherchez un majorant simple de la partie variable de $f'(x)$.

> [!INDICATION]
> Pour comparer exactement $\ln(0{,}95)$ et $0{,}95-1$, étudiez les variations de $t\mapsto t-1-\ln t$ entre $0{,}95$ et $1$.

#### Solution

Sur $[20\,;\,+\infty[$, la fonction est dérivable et

$$f'(x)=\frac1x+\ln(0{,}95)$$

La première fraction est au plus égale à $\frac1{20}$, soit $0{,}05$. Pour établir le signe de la somme, posons $h(t)=t-1-\ln t$ pour $t>0$. Sa dérivée est

$$h'(t)=1-\frac1t$$

Elle est strictement négative pour $0<t<1$. Ainsi $h(0{,}95)>h(1)$ et $h(1)=0$. Par définition de $h$, on en déduit

$$\ln(0{,}95)<-0{,}05$$

Par conséquent,

$$f'(x)\leqslant0{,}05+\ln(0{,}95)$$

Le membre de droite est strictement négatif. **$f$ est strictement décroissante sur $[20\,;\,+\infty[$.**

### Q2

> [!INDICATION]
> Faites apparaître $\frac{\ln x}{x}$ en mettant en facteur le terme qui croît le plus vite en valeur absolue. Regardez le signe de la limite de la parenthèse.

#### Solution

Pour $x\geqslant20$,

$$f(x)=x\left(\frac{\ln x}{x}+\ln(0{,}95)\right)$$

Le quotient $\frac{\ln x}{x}$ tend vers $0$. Le facteur entre parenthèses tend donc vers $L=\ln(0{,}95)$, qui est strictement négatif. Pour $x$ assez grand, ce facteur est inférieur à $\frac L2$ et $f(x)$ est alors majorée par $\frac L2x$. Cette dernière expression tend vers $-\infty$. Ainsi

$$\boxed{\lim_{x\to+\infty}f(x)=-\infty}$$

### Q3

> [!INDICATION]
> Évaluez $f$ au bord gauche du domaine. Utilisez la limite pour trouver un intervalle fermé où la fonction continue prend des valeurs de signes opposés.

> [!INDICATION]
> Pour l’encadrement, cherchez deux abscisses espacées de $0{,}1$ où les images par $f$ sont de signes opposés. Gardez assez de chiffres pour vérifier ces signes.

#### Solution

La fonction $f$ est continue sur $[20\,;\,+\infty[$ comme somme de fonctions continues. À la calculatrice, $f(20)\approx1{,}970$, valeur positive. La limite en $+\infty$ fournit un réel $b>20$ tel que $f(b)<0$. Le théorème des valeurs intermédiaires sur $[20\,;\,b]$ donne l’existence d’une racine, et la stricte décroissance donne son unicité sur tout le domaine.

Pour encadrer cette solution $\alpha$, on calcule

$$f(87)\approx0{,}00339$$

$$f(87{,}1)\approx-0{,}000589$$

La racine appartient donc à l’intervalle ouvert délimité par ces deux abscisses.

$$\boxed{\alpha\in]87\,;\,87{,}1[}$$

### Q4

> [!INDICATION]
> Comparez $f(x)$ à $f(\alpha)$ en utilisant le sens de variation, d’abord pour $x<\alpha$, puis pour $x>\alpha$.

#### Solution

On sait que $f(\alpha)=0$. Par stricte décroissance, à gauche de $\alpha$, les valeurs de $f$ sont strictement supérieures à $f(\alpha)$. À droite, elles sont strictement inférieures. On obtient le tableau de signes suivant.

| $x$ | $[20\,;\,\alpha[$ | $\alpha$ | $] \alpha\,;\,+\infty[$ |
| :--- | :---: | :---: | :---: |
| Signe de $f(x)$ | $+$ | $0$ | $-$ |

## Exercice A — Fonction $\ln$ — Partie C

Le dépistage individuel demande toujours $n$ analyses. Le dépistage groupé est avantageux selon le critère de l’énoncé lorsque son coût moyen en analyses est inférieur à ce nombre.

### Q1

> [!INDICATION]
> Remplacez l’espérance par l’expression de la partie A. Comment transformer le produit contenant $0{,}95^n$ en une somme qui rappelle la fonction de la partie B ?

> [!INDICATION]
> Utilisez l’encadrement de la racine de $f$ et le fait que le nombre de personnes est entier.

#### Solution

Dans $E(X_n)<n$, on remplace l’espérance par $n+1-n\times0{,}95^n$. L’inégalité se ramène à

$$n\times0{,}95^n>1$$

Les deux membres sont strictement positifs. Comme le logarithme est strictement croissant et que $\ln(1)=0$, l’inégalité équivaut à

$$\ln n+n\ln(0{,}95)>0$$

C’est la condition $f(n)>0$. Pour $n\geqslant20$, le tableau de signes la traduit par $n<\alpha$. Comme $\alpha$ est strictement entre $87$ et $87{,}1$, le plus grand entier admissible est $87$. La méthode groupée **demande moins d’analyses en moyenne pour des échantillons de 20 à 87 personnes**.

## Exercice B — Équation différentielle — Partie A — Détermination d’une fonction $f$ et résolution d’une équation différentielle

La lecture de la tangente fournit une valeur de la fonction et une valeur de sa dérivée. On s’en sert pour déterminer les deux coefficients de $f$. Pour l’équation différentielle, on utilisera une solution particulière donnée dans l’énoncé et l’équation homogène associée.

### Q1

> [!INDICATION]
> Lisez l’ordonnée de la courbe pour l’abscisse $0$. Prenez deux points de la tangente dont les coordonnées se lisent sur le quadrillage et calculez sa pente.

#### Solution

Sur le graphique de la page 8, le point de tangence sur l’axe des ordonnées est $(0\,;\,3)$. Son ordonnée est donc

$$\boxed{f(0)=3}$$

La tangente passe aussi par $(1\,;\,1)$. Quand l’abscisse augmente d’une unité sur la tangente, l’ordonnée diminue de deux unités. Sa pente donne le nombre dérivé.

$$\boxed{f'(0)=-2}$$

### Q2

> [!INDICATION]
> Remplacez $x$ par $0$ dans $\mathrm{e}^x+ax+b\mathrm{e}^{-x}$. Utilisez ensuite la valeur lue sur l’axe des ordonnées.

#### Solution

En $0$, les deux exponentielles valent $1$ et le terme $ax$ s’annule. Il reste

$$f(0)=1+b$$

En utilisant $f(0)=3$, on obtient **$b=2$**.

### Q3.a

> [!INDICATION]
> Dérivez terme à terme. Pour la dernière exponentielle, tenez compte de la dérivée de son exposant.

#### Solution

La dérivée de $\mathrm{e}^x$ est $\mathrm{e}^x$ et celle de $ax$ est $a$. D’après la règle de composition, la dérivée de $b\mathrm{e}^{-x}$ est $-b\mathrm{e}^{-x}$. Pour tout réel $x$,

$$\boxed{f'(x)=\mathrm{e}^x+a-b\mathrm{e}^{-x}}$$

### Q3.b

> [!INDICATION]
> Évaluez la dérivée obtenue en $0$ et réutilisez le coefficient trouvé à la question Q2.

#### Solution

En remplaçant $x$ par $0$, on obtient

$$f'(0)=1+a-b$$

Comme $b=2$, cette expression se réduit à

$$\boxed{f'(0)=a-1}$$

### Q3.c

> [!INDICATION]
> Identifiez la pente lue sur le graphique et la valeur de $f'(0)$ calculée en fonction de $a$.

#### Solution

La pente est $-2$ d’après Q1. La relation obtenue en Q3.b donne donc $a-1=-2$, soit **$a=-1$**. En remplaçant $a$ et $b$ par leurs valeurs dans la fonction initiale, on trouve

$$\boxed{f(x)=\mathrm{e}^x-x+2\mathrm{e}^{-x}}$$

### Q4.a

> [!INDICATION]
> Calculez $g'+g$. Quels termes se compensent lors de l’addition ?

#### Solution

On dérive $g$ sur $\mathbb R$.

$$g'(x)=\mathrm{e}^x-1-2\mathrm{e}^{-x}$$

Dans $g'(x)+g(x)$, les termes en $\mathrm{e}^{-x}$ s’annulent. Les deux termes en $\mathrm{e}^x$ s’ajoutent et les autres donnent $-x-1$. Ainsi

$$g'(x)+g(x)=2\mathrm{e}^x-x-1$$

Cette égalité vaut pour tout réel $x$. **$g$ est donc une solution particulière de $(E)$.**

### Q4.b

> [!INDICATION]
> Ramenez l’équation à la forme $y'=ky$. Pour retrouver la formule du cours, comparez aussi la dérivée de $\mathrm{e}^x y(x)$ avec le membre de gauche de l’équation.

#### Solution

L’équation est $y'=-y$. Le théorème sur $y'=ky$ donne, pour $k=-1$, les solutions

$$\boxed{y(x)=C\mathrm{e}^{-x}}$$

où $C$ est une constante réelle.

On peut retrouver la formule en dérivant le produit de $y(x)$ par $\mathrm{e}^x$.

$$\bigl(\mathrm{e}^x y(x)\bigr)'=\mathrm{e}^x\bigl(y'(x)+y(x)\bigr)$$

Si $y$ résout l’équation, le produit est de dérivée nulle sur $\mathbb R$. Il est donc constant, ce qui redonne la formule. Réciproquement, une fonction de la forme proposée rend ce produit constant, et l’exponentielle est toujours non nulle. Elle vérifie donc l’équation.

### Q4.c

> [!INDICATION]
> Soustrayez à l’équation vérifiée par une solution quelconque $y$ celle vérifiée par $g$. Reconnaissez l’équation satisfaite par leur différence.

#### Solution

Soit $y$ une fonction dérivable sur $\mathbb R$ et posons $h=y-g$. Par linéarité de la dérivation,

$$h'(x)+h(x)=\bigl(y'(x)+y(x)\bigr)-\bigl(g'(x)+g(x)\bigr)$$

Comme $g$ vérifie $(E)$, le membre de droite est nul pour tout $x$ exactement lorsque $y$ vérifie $(E)$. Résoudre $(E)$ revient donc à prendre une solution $h$ de l’équation homogène et à lui ajouter $g$. On a $h(x)=\lambda\mathrm{e}^{-x}$ avec $\lambda$ réel. Dans la somme, le coefficient $2+\lambda$ de $\mathrm{e}^{-x}$ parcourt tous les réels. Toutes les solutions sont ainsi données par

$$\boxed{y(x)=\mathrm{e}^x-x+C\mathrm{e}^{-x}}$$

où $C$ est une constante réelle.

## Exercice B — Équation différentielle — Partie B — Étude de $g$ sur $[1\,;\,+\infty[$

La dérivée comporte des exponentielles d’exposants opposés. En faisant apparaître une expression du second degré en $\mathrm{e}^x$, on obtient un produit dont les facteurs sont faciles à signer.

### Q1

> [!INDICATION]
> Développez le produit comme si $\mathrm{e}^x$ était une lettre. Simplifiez ensuite le produit des deux exponentielles.

#### Solution

La distributivité donne

$$(\mathrm{e}^{x}-2)(\mathrm{e}^{x}+1)=\mathrm{e}^x\mathrm{e}^x+\mathrm{e}^x-2\mathrm{e}^x-2$$

Le produit des exponentielles vaut $\mathrm{e}^{2x}$ et le coefficient de $\mathrm{e}^x$ est $1-2$. On obtient donc **$\mathrm{e}^{2x}-\mathrm{e}^x-2$** pour tout réel $x$.

### Q2

> [!INDICATION]
> Faites apparaître le polynôme en $\mathrm{e}^x$ de Q1 en mettant $\mathrm{e}^{-x}$ en facteur dans la dérivée trouvée à la partie A.

#### Solution

La dérivée trouvée en partie A est $g'(x)=\mathrm{e}^x-1-2\mathrm{e}^{-x}$. Le premier terme s’écrit $\mathrm{e}^{-x}\mathrm{e}^{2x}$ et l’unité s’écrit $\mathrm{e}^{-x}\mathrm{e}^{x}$. On peut donc factoriser ainsi.

$$g'(x)=\mathrm{e}^{-x}(\mathrm{e}^{2x}-\mathrm{e}^{x}-2)$$

On applique la factorisation établie en Q1, ce qui donne, pour tout réel $x$,

$$\boxed{g'(x)=\mathrm{e}^{-x}(\mathrm{e}^{x}-2)(\mathrm{e}^{x}+1)}$$

### Q3

> [!INDICATION]
> Donnez le signe de chaque facteur sur l’intervalle demandé. L’énoncé fournit le signe du facteur dont le signe dépend de l’abscisse.

#### Solution

Pour tout réel $x$, l’exponentielle $\mathrm{e}^{-x}$ est strictement positive, tout comme $\mathrm{e}^{x}+1$. Sur $[1\,;\,+\infty[$, l’énoncé donne $\mathrm{e}^{x}-2>0$. Le produit est donc strictement positif sur cet intervalle. **La fonction $g$ est strictement croissante sur $[1\,;\,+\infty[$.**

## Bilan

- **Suite affine et seuil.** Montrer par récurrence que le niveau d’équilibre majore la suite, étudier la différence de deux termes consécutifs, puis exprimer l’écart à l’équilibre. Pour un seuil, traduire le mot « strictement » dans le test de boucle ou dans l’inégalité et préciser si le temps est entier ou réel.
- **Quadrilatère dans l’espace.** Utiliser les mêmes coordonnées pour trouver les intersections, vérifier l’égalité de vecteurs sur deux côtés opposés, comparer les longueurs de deux côtés consécutifs et tester leur orthogonalité.
- **Probabilités et logarithme.** Construire la loi à partir d’événements indépendants, puis traduire une comparaison d’espérances en une inégalité. Un encadrement d’une racine réelle peut suffire pour décider quels entiers conviennent.
- **Tangente et équation différentielle.** Distinguer l’ordonnée du point de tangence et la pente de la droite. Après vérification d’une solution particulière, utiliser la différence de deux solutions pour retrouver l’équation homogène.
