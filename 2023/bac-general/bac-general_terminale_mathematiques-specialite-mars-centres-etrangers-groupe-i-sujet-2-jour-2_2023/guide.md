# Bac général Terminale — Mathématiques (spécialité) (mars) — Centres étrangers groupe I sujet 2, jour 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/367b8ed545243b50d05fed48ffcd64cda125c991#diff-9ae011cb0740e01761a4531c33c4acd63fd545f3386c9a1c78cda0ecc6274c50) |

## Présentation du sujet

L’épreuve dure 4 heures. Sont autorisées les calculatrices avec mode examen actif et les calculatrices sans mémoire de type collège. Les quatre exercices sont indépendants.

- Le **QCM** vérifie cinq méthodes courtes en analyse, probabilités et Python. La lecture de la courbe demande de distinguer variation et convexité.
- L’**exercice 2** utilise le logarithme et le théorème des valeurs intermédiaires pour trouver un point fixe, puis une récurrence pour démontrer la convergence de la suite.
- L’**exercice 3** fait passer d’une figure à des coordonnées. Il mobilise les équations de droite et de plan, le produit scalaire et le calcul d’un angle.
- L’**exercice 4** demande d’examiner deux critères, une fréquence minimale et une durée moyenne maximale.

La vérification d’une primitive, les coordonnées et les calculs de distances sont des points d’entrée rapides. Prévoyez du temps pour rédiger l’hérédité de la récurrence et vérifier que chacune des deux conditions du jeu a bien été examinée.

## Exercice 1 — QCM (5 points)

Chaque question admet une seule réponse exacte. Une réponse correcte rapporte un point. Pour vérifier un choix, cherchez le calcul ou la lecture graphique qui le départage des autres.

### Q1

> [!INDICATION]
> Pour reconnaître une primitive de $f$, dérivez les expressions proposées et comparez les résultats à $f$.

> [!INDICATION]
> Pour les produits, utilisez $(uv)'=u'v+uv'$ et le fait que l’exponentielle est sa propre dérivée.

#### Solution

Pour $F(x)=(x-1)\mathrm e^x$, la règle de dérivation d’un produit donne

$$
\begin{aligned}
F'(x)&=\mathrm e^x+(x-1)\mathrm e^x\\
&=x\mathrm e^x
\end{aligned}
$$

On retrouve $f(x)$ sur $\mathbb R$. **Réponse B.**

### Q2

> [!INDICATION]
> Lisez l’ordonnée pour le signe de $f$, la pente de la tangente pour celui de $f'$ et la convexité pour celui de $f''$.

> [!INDICATION]
> Une proposition portant sur tout un intervalle est écartée dès que vous trouvez une portion de cet intervalle sur laquelle les signes annoncés diffèrent.

#### Solution

Sur la courbe du sujet, en $x=4$ puis en $x=6$, l’ordonnée est positive et la pente est négative. Cela écarte A et B respectivement. Avant le maximum, la courbe présente une portion croissante et concave autour de $x=2$. Les signes de $f'$ et de $f''$ s’y opposent, ce qui écarte C.

À droite de $P$, la portion représentée est au-dessus de l’axe des abscisses et convexe. Il reste une seule proposition. **Réponse D.**

> [!PIEGE]
> Une courbe peut descendre tout en étant convexe. À droite du point d’inflexion, ses tangentes ont ici des pentes négatives qui se rapprochent de zéro. C’est l’évolution des pentes qui renseigne sur le signe de $f''$.

### Q3

> [!INDICATION]
> Isolez $a$ dans l’expression de $g(t)$. Exploitez cette égalité à l’origine, puis lorsque $t$ tend vers l’infini.

#### Solution

La définition de $g$ donne

$$a=g(t)(b+\mathrm e^{-t})$$

Avec $g(0)=2$, on obtient

$$a=2(b+1)$$

Lorsque $t$ tend vers $+\infty$, les facteurs tendent respectivement vers $3$ et $b$. Le passage à la limite donne

$$a=3b$$

En identifiant les deux expressions de $a$, on trouve $b=2$, puis $a=6$. Pour ces valeurs, le dénominateur reste strictement positif et les données sont vérifiées. **Réponse D.**

> [!METHODE]
> La limite d’un produit de deux fonctions ayant des limites finies est le produit de ces limites. Écrire d’abord l’égalité sous forme de produit permet ici de traiter aussi le cas où le dénominateur aurait une limite nulle.

### Q4

> [!INDICATION]
> Repérez l’information déjà connue. Elle doit figurer après la barre dans la probabilité conditionnelle.

> [!INDICATION]
> Dans un arbre à deux niveaux, repérez les deux chemins qui mènent à une boule verte. Parmi eux, lequel commence par le choix de l’urne B ?

#### Solution

On note $A$ et $B$ les choix des urnes correspondantes et $V$ l’obtention d’une boule verte. La formule des probabilités totales donne

$$
\begin{aligned}
\mathbb P(V)&=\frac12\times\frac24+\frac12\times\frac34\\
&=\frac58
\end{aligned}
$$

Le chemin passant par $B$ puis par $V$ a pour probabilité

$$\mathbb P(B\cap V)=\frac12\times\frac34$$

On en déduit

$$
\begin{aligned}
\mathbb P(B\mid V)&=\frac{\mathbb P(B\cap V)}{\mathbb P(V)}\\
&=\frac{3/8}{5/8}\\
&=\frac35
\end{aligned}
$$

**Réponse C.**

> [!PIEGE]
> La probabilité $3/8$ correspond au chemin complet « choisir B puis tirer une verte ». La question porte sur le choix de l’urne parmi les tirages qui donnent une verte. Le dénominateur est donc la probabilité totale d’obtenir une verte.

### Q5

> [!INDICATION]
> Vérifiez que la somme est initialisée avant le premier tour puis augmentée de la valeur du terme courant.

> [!INDICATION]
> Relevez les valeurs extrêmes parcourues par `range(100)` et vérifiez à quels dénominateurs elles correspondent.

#### Solution

**Réponse b.** Le script correspondant est

```python
def somme_b():
    S = 0
    for k in range(100):
        S = S + 1 / (k + 1)
    return S
```

La boucle parcourt les entiers de $0$ à $99$. Elle ajoute donc à l’accumulateur, initialement nul, les termes de dénominateurs $1$ à $100$.

> [!METHODE]
> Au début du tour d’indice $k$, $S$ contient la somme des $k$ premiers termes. L’instruction d’accumulation conserve ces termes et ajoute le suivant. Dans a, une affectation remplace la somme à chaque tour. Dans c et d, le programme lit $S$ avant de lui avoir donné une valeur.

## Exercice 2 (6 points) — Partie A · Étude d’une fonction auxiliaire

La différence $g(x)=f(x)-x$ mesure l’écart entre un nombre et son image. Chercher un zéro de $g$ revient à chercher un point fixe de $f$, c’est-à-dire un nombre qui reste identique lorsqu’on lui applique $f$.

### Q1

> [!INDICATION]
> Lorsque $x$ se rapproche de la borne gauche du domaine, vers quelle valeur tend l’argument du logarithme et de quel côté ?

#### Solution

Quand $x$ tend par valeurs supérieures vers $-\frac32$, l’argument $2x+3$ reste positif et tend vers zéro. Son logarithme tend vers $-\infty$. Comme $-1-x$ tend vers $\frac12$, on obtient

$$\boxed{\lim_{x\to(-3/2)^+}g(x)=-\infty}$$

> [!METHODE]
> Pour la limite d’un logarithme composé, commencez par la limite de son argument. La limite $\lim_{u\to0^+}\ln(u)=-\infty$ est une limite à droite, conformément au domaine du logarithme.

### Q2

> [!INDICATION]
> Appliquez la formule $(\ln u)'=u'/u$ là où $u$ est strictement positif. Mettez ensuite la dérivée de $g$ sur un seul dénominateur.

#### Solution

Sur $]-\frac32\,;\,+\infty[$, on a

$$
\begin{aligned}
g'(x)&=\frac{2}{2x+3}-1\\
&=\frac{-2x-1}{2x+3}
\end{aligned}
$$

Le dénominateur est strictement positif. Le numérateur s’annule en $-\frac12$, est positif à gauche et négatif à droite. Ainsi, $g$ est **strictement croissante sur $]-\frac32\,;\,-\frac12]$ et strictement décroissante sur $[-\frac12\,;\,+\infty[$**. Sa valeur maximale est $\ln 2-\frac12$.

En reportant aussi les limites, on obtient le tableau de variations.

| $x$ | $-\frac32$ | | $-\frac12$ | | $+\infty$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $g'$ | | $+$ | $0$ | $-$ | |
| Variations de $g$ | $-\infty$ | $\nearrow$ | $\ln 2-\frac12$ | $\searrow$ | $-\infty$ |

### Q3

> [!INDICATION]
> **a.** Sur la branche décroissante, comparez le signe de $g$ au début de la branche et pour $x$ très grand. Utilisez la continuité pour l’existence et la monotonie pour l’unicité.

> [!INDICATION]
> **b.** Cherchez à la calculatrice deux centièmes consécutifs où $g$ change de signe.

#### Solution

**a.** La fonction $g$ est continue sur $[-\frac12\,;\,+\infty[$ comme somme de fonctions continues. Sa valeur en $-\frac12$ est $\ln 2-\frac12$, strictement positive (environ $0{,}1931$).

Sa limite admise en $+\infty$ est $-\infty$. On peut donc choisir un réel $b>-\frac12$ tel que $g(b)<0$. Le théorème des valeurs intermédiaires appliqué sur $[-\frac12\,;\,b]$ donne au moins un zéro dans $]-\frac12\,;\,b[$. La stricte décroissance sur toute la branche implique l’unicité.

**L’équation $g(x)=0$ admet une unique solution $\alpha$ dans $]-\frac12\,;\,+\infty[$.**

**b.** À la calculatrice, on obtient

$$
\begin{aligned}
g(0{,}25)&=\ln(3{,}5)-1{,}25\\
&\approx 0{,}00276
\end{aligned}
$$

$$
\begin{aligned}
g(0{,}26)&=\ln(3{,}52)-1{,}26\\
&\approx -0{,}00154
\end{aligned}
$$

Ces valeurs sont de signes opposés et les deux abscisses diffèrent de $0{,}01$. Par continuité et unicité du zéro, on obtient l’encadrement demandé.

$$\boxed{\alpha\in]0{,}25\,;\,0{,}26[}$$

> [!METHODE]
> Sur un intervalle, la continuité garantit que toutes les valeurs intermédiaires sont prises. La stricte monotonie garantit que chacune est prise au plus une fois. Pour encadrer une solution, vérifiez les signes aux bornes de l’encadrement et calculez la différence entre ces bornes.

## Exercice 2 (suite) — Partie B · Étude de la suite $(u_n)$

La suite se construit en appliquant plusieurs fois la même fonction. Un intervalle dont l’image reste dans cet intervalle permet d’encadrer tous les termes à partir du terme initial.

### Q1

> [!INDICATION]
> Utilisez la croissance de $f$ pour encadrer $f(x)$ par les images des deux bornes. Que dit $g(\alpha)=0$ sur l’image de $\alpha$ ?

#### Solution

À la borne inférieure, on a $f(-1)=\ln(1)-1$, soit $-1$. À la borne supérieure, $g(\alpha)=0$ donne $f(\alpha)=\alpha$.

Soit $x\in[-1\,;\,\alpha]$. La croissance de $f$ place $f(x)$ entre les images des deux bornes. Il en résulte

$$\boxed{f(x)\in[-1\,;\,\alpha]}$$

> [!METHODE]
> On dit que l’intervalle est stable par $f$. Une fois cette propriété démontrée pour tout $x$ de l’intervalle, elle s’applique en particulier à chacun des termes de la suite qui y appartient.

### Q2

> [!INDICATION]
> **a.** Calculez $u_1$ et utilisez la question B.1 pour l’encadrer. Dans l’hérédité, appliquez $f$ à l’inégalité entre les deux termes successifs et utilisez de nouveau B.1.

> [!INDICATION]
> **b.** Quel théorème relie le sens de variation et l’existence d’une borne à la convergence d’une suite ?

#### Solution

**a. Initialisation.** La question A.3.b donne $\alpha>0$, donc $u_0=0$ appartient à $[-1\,;\,\alpha]$. La question B.1 y place aussi $u_1$.

On calcule $u_1=\ln 3-1$, soit environ $0{,}0986$. On a donc $u_0\le u_1$.

**Hérédité.** On suppose la propriété vraie à un rang $n$. En appliquant la fonction croissante $f$ à l’inégalité $u_n\le u_{n+1}$, on obtient

$$u_{n+1}\le u_{n+2}$$

Comme $u_{n+1}\in[-1\,;\,\alpha]$, la question B.1 donne $u_{n+2}\in[-1\,;\,\alpha]$. La propriété est ainsi transmise au rang $n+1$.

**Conclusion.** Pour tout entier naturel $n$,

$$
\boxed{
\begin{aligned}
-1 &\le u_n\\
u_n &\le u_{n+1}\\
u_{n+1} &\le \alpha
\end{aligned}
}
$$

**b.** La suite $(u_n)$ est croissante et majorée par $\alpha$. Le théorème de convergence des suites monotones donne qu’**elle converge vers une limite réelle**.

> [!METHODE]
> L’inégalité entre deux termes successifs lance la croissance. La stabilité de l’intervalle fournit la borne supérieure à chaque rang. Dans la preuve par récurrence, ces deux faits se transmettent ensemble.

On peut aussi identifier la limite. En notant $\ell$ cette limite, la croissance à partir de $u_0=0$ et le majorant donnent $\ell\in[0\,;\,\alpha]$. La continuité de $f$ permet de passer à la limite dans la relation de récurrence.

$$\ell=f(\ell)$$

Ainsi $\ell$ est un zéro de $g$ dans l’intervalle où $\alpha$ est unique, d’où $\boxed{\ell=\alpha}$.

## Exercice 3 (6 points)

Le repère est orthonormé et l’arête de la maison représente deux unités. Repérez les déplacements parallèles à $\overrightarrow{AB}$, $\overrightarrow{AD}$ et $\overrightarrow{AE}$ sur la maquette. Le passage aux coordonnées permet ensuite de calculer les intersections et l’angle du toit.

### Q1

> [!INDICATION]
> **a.** Partez de $A$ pour repérer $H$, et des milieux $K$ et $L$ pour retrouver l’arête du garage. Suivez ensuite les arêtes du carré supérieur.

> [!INDICATION]
> **b.** Une droite se paramètre avec un point connu et un vecteur directeur. Faites la différence des coordonnées des deux points.

#### Solution

**a.** Le sommet $H$ est à deux unités au-dessus de $D(0\,;\,2\,;\,0)$. Le garage a une arête d’une unité puisque $L$ est le milieu de $[BF]$.

Sur la figure, on part de $L(2\,;\,0\,;\,1)$. On avance d’une unité suivant $\vec i$ pour atteindre $M$, puis d’une unité suivant $\vec j$ pour atteindre $N$. On lit donc

$$\boxed{H(0\,;\,2\,;\,2)}$$

$$\boxed{M(3\,;\,0\,;\,1)}$$

$$\boxed{N(3\,;\,1\,;\,1)}$$

**b.** Le vecteur $\overrightarrow{HM}$ a pour coordonnées $(3\,;\,-2\,;\,-1)$. En partant de $H$, on obtient, avec $t\in\mathbb R$,

$$
\boxed{
\begin{cases}
x=3t\\
y=2-2t\\
z=2-t
\end{cases}
}
$$

> [!METHODE]
> Dans cette représentation, $t=0$ ramène à $H$ et $t=1$ ramène à $M$. Cette substitution vérifie les trois signes du vecteur directeur et le point choisi comme origine du paramétrage.

### Q2

> [!INDICATION]
> Relevez la coordonnée commune à $B$, $C$ et $F$. Imposez cette coordonnée à un point de la droite $(HM)$.

#### Solution

Les points $B(2\,;\,0\,;\,0)$, $C(2\,;\,2\,;\,0)$ et $F(2\,;\,0\,;\,2)$ sont non alignés. Ils appartiennent au plan d’équation $x=2$, qui est donc le plan $(BCF)$.

Dans le paramétrage de $(HM)$, la condition d’appartenance au plan devient $3t=2$. Il y a une unique valeur de $t$, à savoir $\frac23$. La substitution dans les trois coordonnées donne

$$\boxed{P\left(2\,;\,\frac23\,;\,\frac43\right)}$$

> [!METHODE]
> Pour déterminer l’intersection d’une droite paramétrée et d’un plan, substituez les expressions des coordonnées dans l’équation du plan. Il reste une équation portant sur le paramètre de la droite.

### Q3

> [!INDICATION]
> **a.** Les deux vecteurs partent du sommet de l’angle. Soustrayez les coordonnées de $P$ à celles de chacun des deux autres points.

> [!INDICATION]
> **b.** Dans un repère orthonormé, additionnez les carrés des coordonnées du vecteur, puis prenez la racine carrée de la somme pour obtenir sa norme.

> [!INDICATION]
> **c.** Reliez le produit scalaire au cosinus de l’angle, puis utilisez une calculatrice réglée en degrés.

#### Solution

**a.** À partir des points $P$, $M$ et $N$, on obtient

$$
\overrightarrow{PM}=\begin{pmatrix}1\\-\frac23\\-\frac13\end{pmatrix}
$$

$$
\overrightarrow{PN}=\begin{pmatrix}1\\\frac13\\-\frac13\end{pmatrix}
$$

Le repère est orthonormé. Le produit scalaire vaut donc

$$
\begin{aligned}
\overrightarrow{PM}\cdot\overrightarrow{PN}&=1-\frac29+\frac19\\
&=\boxed{\frac89}
\end{aligned}
$$

**b.** La norme de $\overrightarrow{PM}$ donne

$$
\begin{aligned}
PM&=\sqrt{1+\frac49+\frac19}\\
&=\boxed{\frac{\sqrt{14}}{3}}
\end{aligned}
$$

**c.** Avec $PN=\frac{\sqrt{11}}3$, la relation entre le produit scalaire et l’angle donne

$$
\begin{aligned}
\cos(\widehat{MPN})&=\frac{\overrightarrow{PM}\cdot\overrightarrow{PN}}{PM\times PN}\\
&=\frac{8}{\sqrt{154}}
\end{aligned}
$$

D’où, en degrés,

$$\widehat{MPN}\approx 49{,}86^\circ$$

L’angle est inférieur à $55^\circ$. **Le toit respecte la contrainte et peut être construit.**

> [!PIEGE]
> L’angle demandé a pour sommet $P$. Utilisez deux vecteurs ayant tous deux $P$ pour origine. Inverser un seul des deux change le signe du cosinus et conduit à l’angle supplémentaire.

### Q4

> [!INDICATION]
> Paramétrez $(EN)$ à partir de $E$ avec son propre paramètre. Pour un point commun, les trois coordonnées obtenues sur les deux droites doivent coïncider.

> [!INDICATION]
> Commencez par l’égalité des abscisses. Utilisez les ordonnées pour déterminer les paramètres et pensez à vérifier les cotes.

#### Solution

On a $E(0\,;\,0\,;\,2)$. La droite $(EN)$ est donc formée des points de coordonnées $(3s\,;\,s\,;\,2-s)$, avec $s\in\mathbb R$.

Pour un point commun avec $(HM)$, l’égalité des abscisses donne $s=t$. L’égalité des ordonnées impose alors

$$2-2t=t$$

Les deux paramètres valent donc $\frac23$. Pour cette valeur, les cotes $2-t$ et $2-s$ sont égales. Il y a ainsi un unique point commun.

**Les droites $(HM)$ et $(EN)$ sont sécantes en $P\left(2\,;\,\frac23\,;\,\frac43\right)$.**

> [!METHODE]
> Une intersection de droites dans l’espace exige un même point sur chaque droite. Résoudre deux des équations de coordonnées donne des paramètres candidats. La troisième équation décide si le point trouvé appartient bien aux deux droites.

## Exercice 4 (3 points)

La variable « nombre de qualifiés » détermine à la fois le déclenchement et la durée de la deuxième phase. Rappelez-vous qu’une loi binomiale compte les succès d’essais indépendants de même probabilité.

### Q1

> [!INDICATION]
> Introduisez le nombre de candidats qualifiés. Identifiez la loi que permettrait d’utiliser une hypothèse d’indépendance des qualifications.

> [!INDICATION]
> Pour calculer la probabilité que la deuxième phase ait lieu, commencez par les cas où elle n’a pas lieu.

> [!INDICATION]
> Pour l’espérance de la durée, pondérez chaque durée du tableau par sa probabilité. Gardez les parties dont la durée de deuxième phase est nulle.

#### Solution

On note $X$ le nombre de candidats qualifiés et $D$ la durée en minutes de la deuxième phase. Dans le modèle où les quatre qualifications sont indépendantes, $X$ suit la loi binomiale $\mathcal B(4\,;\,0{,}6)$.

Pour $k$ allant de 0 à 4, on note $p_k$ la probabilité d’obtenir exactement $k$ qualifiés. La loi binomiale donne

$$p_k=\binom{4}{k}(0{,}6)^k(0{,}4)^{4-k}$$

La deuxième phase a lieu à partir de deux qualifiés. Sa probabilité vaut donc

$$
\begin{aligned}
1-p_0-p_1&=1-(0{,}4)^4-4\times 0{,}6\times(0{,}4)^3\\
&=\boxed{0{,}8208}
\end{aligned}
$$

Elle a lieu dans $82{,}08\,\%$ des cas, ce qui satisfait la première condition.

D’après le tableau des durées, l’espérance est

$$
\begin{aligned}
\mathbb E(D)&=5p_2+9p_3+11p_4\\
&=5\times 0{,}3456+9\times 0{,}3456+11\times 0{,}1296\\
&=\boxed{6{,}264\ \text{min}}
\end{aligned}
$$

Cette durée dépasse six minutes. **Dans le modèle indépendant, le jeu est refusé.**

Pour les qualifications, l’énoncé fixe les probabilités individuelles. On peut tirer d’abord le nombre de qualifiés parmi $1$, $2$ et $4$. Ces valeurs ont pour probabilités respectives $0{,}2$, $0{,}5$ et $0{,}3$. On choisit ensuite uniformément un groupe de cette taille parmi les quatre candidats. La probabilité individuelle de qualification est

$$0{,}2\times\frac14+0{,}5\times\frac24+0{,}3\times\frac44=0{,}6$$

La deuxième phase a alors lieu avec une probabilité de $0{,}5+0{,}3$, soit $0{,}8$, et sa durée moyenne est

$$5\times 0{,}5+11\times 0{,}3=5{,}8\ \text{min}$$

Les deux conditions sont satisfaites dans ce scénario. **Avec les seules probabilités individuelles, la décision reste indéterminée.**

> [!PIEGE]
> L’espérance demandée est calculée sur l’ensemble des parties. Le tableau fixe la durée à zéro quand il y a zéro ou un qualifié. En divisant l’espérance par la probabilité que la phase ait lieu, on changerait la population sur laquelle porte la moyenne.

Dans le second scénario, si le groupe a une taille $k$, chacun des quatre candidats a une probabilité $k/4$ d’en faire partie. La formule des probabilités totales permet donc de conserver la même probabilité individuelle tout en modifiant la loi du nombre de qualifiés.

## Bilan

- Pour une suite de la forme $u_{n+1}=f(u_n)$, cherchez un intervalle stable et comparez les deux premiers termes. Si $f$ est croissante et $u_0\le u_1$, la suite est croissante. Un majorant suffit alors pour conclure à sa convergence.
- Pour une intersection dans l’espace, vérifiez le résultat en le substituant dans les équations des deux objets. Pour un angle entre deux segments, prenez le sommet comme origine des deux vecteurs avant de calculer le produit scalaire.
- En probabilités, écrivez d’abord l’événement ou la variable dont parle la question. Relisez les conditions d’application de la loi choisie et vérifiez l’ensemble des valeurs sur lesquelles porte l’espérance.
- Pour travailler le sujet à nouveau, refaites A.3 de l’exercice 2 en distinguant existence, unicité et encadrement. Reprenez ensuite l’exercice 3 en justifiant le lien entre chaque valeur de paramètre et la position du point correspondant.
