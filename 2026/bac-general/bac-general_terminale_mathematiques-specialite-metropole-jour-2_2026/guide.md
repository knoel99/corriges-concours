# Bac général Terminale — Mathématiques (spécialité) — Métropole jour 2 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a9ae3e9bed4a3ee3faf1f18e245f37e36163c370#diff-8ee277c759b2fcb617d35ddcfcd298b7fb2570d263a8a6eb7998a6be011d07d6) |

## Présentation du sujet

L’épreuve du 17 juin 2026 dure quatre heures et comporte quatre exercices obligatoires. La calculatrice avec mode examen actif ou la calculatrice sans mémoire de type collège est autorisée. L’énoncé invite à consigner les traces de recherche, même incomplètes.

- **Exercice 1 (5 points).** Plan, projeté orthogonal, aires des faces et volume d’un tétraèdre.
- **Exercice 2 (5 points).** Une suite récurrente et une boucle Python pour le modèle discret. Une équation différentielle et deux seuils de pollution pour le modèle continu. Les parties sont indépendantes.
- **Exercice 3 (4 points).** Quatre affirmations sur le conditionnement, la loi binomiale, l’inégalité de Bienaymé-Tchebychev et le dénombrement.
- **Exercice 4 (6 points).** Lecture graphique de tangentes et de primitives, étude d’une fonction et calcul du volume d’un porte-clé.

La lecture graphique et les premiers calculs se traitent rapidement. La récurrence, l’étude du seuil pour le logo et l’intégration par parties demandent davantage de rédaction.

## Exercice 1

Dans un repère orthonormé, le produit scalaire est la somme des produits des coordonnées de même rang. Un vecteur non nul orthogonal à deux directions non colinéaires du plan est normal à ce plan.

### Q1

> [!INDICATION]
> Construire deux vecteurs issus du même sommet, puis tester leur colinéarité.

> [!INDICATION]
> Comparer leurs troisièmes coordonnées et se servir d’une autre coordonnée pour contrôler le facteur de proportionnalité.

#### Solution

$$\overrightarrow{AB}=\begin{pmatrix}1\\-3\\-1\end{pmatrix}$$

$$\overrightarrow{AC}=\begin{pmatrix}-2\\-2\\0\end{pmatrix}$$

Si les deux vecteurs étaient colinéaires, il existerait un réel $\lambda$ tel que

$$\overrightarrow{AC}=\lambda\overrightarrow{AB}$$

La troisième coordonnée imposerait alors $\lambda=0$. Comme $\overrightarrow{AC}$ est non nul, les vecteurs sont non colinéaires. **Les points $A$, $B$ et $C$ définissent donc un plan.**

### Q2.a

> [!INDICATION]
> Calculer le produit scalaire de $\vec n$ avec chacun des deux vecteurs calculés en Q1.

#### Solution

Dans le repère orthonormé, on calcule les produits scalaires avec $\vec n$.

$$\vec n\cdot\overrightarrow{AB}=1+3-4$$

$$\vec n\cdot\overrightarrow{AC}=-2+2$$

Ces deux produits sont nuls. Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ donnent deux directions non colinéaires du plan. Le vecteur $\vec n$ est non nul, donc **il est normal au plan $(ABC)$.**

### Q2.b

> [!INDICATION]
> Utiliser les coordonnées du vecteur normal comme coefficients de $x$, $y$ et $z$. Déterminer le terme constant en imposant le passage par $A$.

#### Solution

Avec le vecteur normal $\vec n$, une équation du plan est de la forme $x-y+4z+d=0$. Le point $A(2\,;\,1\,;\,1)$ appartient au plan, donc $2-1+4+d=0$. On en déduit $d=-5$.

$$\boxed{x-y+4z-5=0}$$

### Q3

> [!INDICATION]
> Dans la représentation paramétrique, repérer le point correspondant à $t=0$ puis le vecteur formé par les coefficients de $t$.

#### Solution

Pour $t\in\mathbb R$, le point $M(t\,;\,-t\,;\,2+4t)$ vérifie

$$\overrightarrow{DM}=t\vec n$$

La représentation décrit donc la droite passant par $D$ et dirigée par $\vec n$. Comme ce vecteur est normal au plan $(ABC)$, **la droite décrite est bien $\Delta$**.

### Q4

> [!INDICATION]
> Le projeté cherché appartient à deux ensembles déjà déterminés. Les identifier.

> [!INDICATION]
> Remplacer les coordonnées dans l’équation du plan par leurs expressions en fonction de $t$. Reporter la valeur obtenue dans le paramétrage.

#### Solution

Le projeté orthogonal de $D$ est l’intersection de $\Delta$ et de $(ABC)$. En reportant les coordonnées du point courant de $\Delta$ dans l’équation du plan, on obtient

$$t-(-t)+4(2+4t)-5=0$$

Cette équation se réduit à $18t+3=0$ et donne $t=-\frac16$. Les coordonnées correspondantes sont bien celles de **$H\left(-\frac16\,;\,\frac16\,;\,\frac43\right)$**, le projeté recherché.

### Q5.a

> [!INDICATION]
> Comparer les carrés des longueurs des deux côtés qui se rejoignent en $B$.

#### Solution

On utilise les coordonnées de $\overrightarrow{AB}$ et celles de $\overrightarrow{BC}(-3\,;\,1\,;\,1)$.

$$AB^2=1+9+1$$

$$BC^2=9+1+1$$

Les deux carrés valent $11$, donc les longueurs $BA$ et $BC$ sont égales. **Le triangle $ABC$ est isocèle en $B$.**

### Q5.b

> [!INDICATION]
> Choisir $[AC]$ comme base et exploiter la symétrie du triangle isocèle pour placer le pied de la hauteur.

> [!INDICATION]
> Calculer les coordonnées du milieu de $[AC]$ puis sa distance à $B$.

#### Solution

Le milieu $M$ de $[AC]$ a pour coordonnées $(1\,;\,0\,;\,1)$. Comme le triangle est isocèle en $B$, la médiane $[BM]$ est aussi la hauteur relative à $[AC]$.

On obtient les deux longueurs à partir de $\overrightarrow{AC}$ et de $\overrightarrow{BM}(-2\,;\,2\,;\,1)$.

$$AC=\sqrt{(-2)^2+(-2)^2}$$

$$BM=\sqrt{(-2)^2+2^2+1^2}$$

La première longueur vaut $2\sqrt2$ et la seconde vaut $3$.

$$\mathcal A_{ABC}=\frac{AC\times BM}{2}$$

$$\boxed{\mathcal A_{ABC}=3\sqrt2}$$

> [!PIEGE]
> Une médiane joint un sommet au milieu du côté opposé. Dans un triangle isocèle, celle issue du sommet principal est perpendiculaire à la base.

### Q6.a

> [!INDICATION]
> Avec $ABC$ pour base, identifier la hauteur parmi les segments déterminés par le projeté $H$.

> [!INDICATION]
> Utiliser le paramètre obtenu en Q4 pour exprimer le vecteur de cette hauteur comme multiple de $\vec n$.

#### Solution

La hauteur relative à la base $ABC$ est $DH$. Le vecteur $\overrightarrow{DH}$ est égal à $-\frac16\vec n$, donc

$$DH=\frac{\sqrt{1+1+16}}{6}$$

On a ainsi $DH=\frac{\sqrt2}{2}$. En notant $V$ le volume du tétraèdre, on obtient

$$V=\frac13\mathcal A_{ABC}\times DH$$

$$\boxed{V=1}$$

> [!METHODE]
> Le pied de la hauteur peut se situer hors du triangle de base. La hauteur se mesure jusqu’au plan entier.

### Q6.b

> [!INDICATION]
> Garder le volume déjà calculé et appliquer la formule à la face $BCD$, en utilisant la distance donnée dans l’énoncé.

#### Solution

On prend pour base la face $BCD$. La hauteur correspondante est la distance de $A$ au plan $(BCD)$, égale à $\sqrt2$. On en déduit

$$\mathcal A_{BCD}=\frac{3V}{\sqrt2}$$

$$\boxed{\mathcal A_{BCD}=\frac{3\sqrt2}{2}}$$

### Q7.a

> [!INDICATION]
> Écrire la condition d’appartenance de $D_k$ au plan. Utiliser ensuite la position de $D_k$ pour déterminer son projeté.

#### Solution

Les quatre points sont coplanaires exactement lorsque $D_k$ appartient à $(ABC)$. Ses coordonnées $(0\,;\,0\,;\,k)$ donnent $4k-5=0$ dans l’équation du plan.

$$\boxed{k=\frac54}$$

Pour cette valeur, le point est déjà dans le plan. **Son projeté orthogonal est $D_{5/4}\left(0\,;\,0\,;\,\frac54\right)$.**

### Q7.b

> [!INDICATION]
> Construire l’ensemble des points de l’espace dont le projeté sur $(ABC)$ est $A$.

> [!INDICATION]
> Paramétrer cette droite et chercher si elle possède un point dont les deux premières coordonnées sont nulles.

#### Solution

La perpendiculaire à $(ABC)$ qui passe par $A$ est dirigée par $\vec n$. Pour que $A$ soit le projeté de $D_k$, il faut que $D_k$ appartienne à cette droite.

Un point de cette droite a pour coordonnées $(2+t\,;\,1-t\,;\,1+4t)$. La nullité de la première coordonnée impose $t=-2$. La nullité de la deuxième impose $t=1$. Ces conditions sont incompatibles. **Aucune valeur de $k$ ne convient.**

## Exercice 2 — Partie A — Modèle discret

La récurrence applique la même fonction affine à chaque heure. Une seule variable suffit dans le programme pour mémoriser le volume entre deux mises à jour.

### Q1

> [!INDICATION]
> Appliquer deux fois la relation de récurrence en partant du volume au début de la pollution.

#### Solution

$$V_1=0{,}995V_0+6$$

$$\boxed{V_1=6\ \mathrm L}$$

$$V_2=0{,}995V_1+6$$

$$\boxed{V_2=11{,}97\ \mathrm L}$$

### Q2

> [!INDICATION]
> Faire correspondre l’état initial de la variable à $V_0$, puis une itération de la boucle au passage d’un terme de la suite au suivant.

#### Solution

On initialise `v` à $V_0$ et chaque passage dans la boucle applique la relation de récurrence. Après $n$ passages, `v` contient $V_n$.

```python
def volume(n):
    v = 0
    for k in range(n):
        v = 0.995 * v + 6
    return v
```

Pour `n = 0`, la boucle est vide et la fonction renvoie le volume initial.

### Q3

> [!INDICATION]
> Vérifier les deux inégalités au rang initial, puis les supposer vraies simultanément pour un rang $n$.

> [!INDICATION]
> Appliquer la fonction de mise à jour aux deux inégalités. Calculer son image de $1\,200$ pour retrouver le même majorant au rang suivant.

#### Solution

**Initialisation.** Les valeurs $V_0=0$ et $V_1=6$ vérifient les deux inégalités au rang $0$.

**Hérédité.** Pour un entier naturel $n$, supposons $V_n\le V_{n+1}$ et $V_{n+1}\le 1\,200$. La fonction $g$ définie par $g(u)=0{,}995u+6$ est croissante.

En appliquant $g$ à l’inégalité $V_n\le V_{n+1}$, on obtient

$$V_{n+1}\le V_{n+2}$$

L’inégalité $V_{n+1}\le 1\,200$ donne $V_{n+2}\le g(1\,200)$. Or $g(1\,200)=1\,200$, donc

$$V_{n+2}\le 1\,200$$

**Conclusion.** Par récurrence, pour tout entier naturel $n$, on a **$V_n\le V_{n+1}$ et $V_{n+1}\le 1\,200$**.

### Q4

> [!INDICATION]
> Citer le théorème de convergence adapté aux deux inégalités prouvées. Que deviennent les termes $V_n$ et $V_{n+1}$ quand $n$ tend vers l’infini ?

#### Solution

La suite $(V_n)$ est croissante et majorée par $1\,200$, donc elle converge vers une limite finie $\ell$. La suite décalée $(V_{n+1})$ tend aussi vers $\ell$. En passant à la limite dans la relation de récurrence, on trouve

$$\ell=0{,}995\ell+6$$

$$\boxed{\ell=1\,200\ \mathrm L}$$

> [!PIEGE]
> Pour identifier la limite par l’équation du point fixe, établir d’abord la convergence. La continuité de la fonction affine justifie ensuite le passage à la limite.

## Exercice 2 — Partie B — Modèle continu

L’équation $y'=ay+b$, avec $a\ne0$, admet la solution constante $-b/a$. L’écart à cette valeur vérifie l’équation homogène, dont les solutions sont des multiples de $t\mapsto\mathrm e^{at}$.

### Q1.a

> [!INDICATION]
> Chercher une solution constante. Quelle valeur doit prendre sa dérivée ?

> [!INDICATION]
> Soustraire cette constante à $y$ et reconnaître une équation de la forme $w'=aw$.

#### Solution

La fonction constante égale à $1\,200$ est solution de $(E)$ puisque $-0{,}005\times 1\,200+6=0$.

Posons $w=y-1\,200$. Pour toute fonction dérivable $y$, l’équation $(E)$ équivaut alors à $w'=-0{,}005w$. Cette équation homogène a pour solutions les fonctions $t\mapsto C\mathrm e^{-0{,}005t}$, avec $C\in\mathbb R$.

On obtient ainsi les solutions de $(E)$ sur $[0\,;\,+\infty[$ sous la forme suivante, pour tout réel $C$.

$$\boxed{y(t)=1\,200+C\mathrm e^{-0{,}005t}}$$

### Q1.b

> [!INDICATION]
> Évaluer la solution générale en $t=0$ et imposer la condition initiale. Factoriser ensuite la formule obtenue.

#### Solution

La condition initiale $v(0)=0$ donne $1\,200+C=0$. Avec $C=-1\,200$, on obtient l’expression demandée.

$$\boxed{v(t)=1\,200\left(1-\mathrm e^{-0{,}005t}\right)}$$

### Q1.c

> [!INDICATION]
> Étudier d’abord la limite de l’exposant lorsque $t$ tend vers $+\infty$.

#### Solution

Quand $t$ augmente indéfiniment, l’exposant $-0{,}005t$ tend vers $-\infty$. Son exponentielle tend donc vers zéro, d’où

$$\boxed{\lim_{t\to+\infty}v(t)=1\,200\ \mathrm L}$$

### Q1.d

> [!INDICATION]
> Dériver l’expression de $v$. Tenir compte à la fois du signe devant l’exponentielle et du coefficient de $t$ dans l’exposant.

#### Solution

$$v'(t)=6\mathrm e^{-0{,}005t}$$

L’exponentielle est strictement positive. Ainsi $v'(t)>0$ sur l’intervalle considéré et **$v$ est strictement croissante sur $[0\,;\,+\infty[$**.

### Q2

> [!INDICATION]
> Convertir $5\,\%$ du volume du bassin en litres. Comparer ce seuil à une borne valable à tout instant pour $v(t)$.

#### Solution

Le seuil de $5\,\%$ correspond à un volume de $0{,}05\times30\,000$ litres, soit $1\,500$ litres. D’après l’expression de $v$, la quantité de polluant reste inférieure à $1\,200$ litres, donc sous ce seuil. **Selon ce modèle, le nettoyage complet ne sera pas nécessaire.**

### Q3

> [!INDICATION]
> Écrire l’équation au moment où le volume atteint $50$ litres. Isoler l’exponentielle avant d’utiliser le logarithme.

> [!INDICATION]
> Exploiter le sens de variation pour situer les instants de dépassement. Convertir la partie décimale de la durée en minutes.

#### Solution

Le seuil est atteint à l’instant $t_*$ défini par $v(t_*)=50$. Cette équation équivaut à

$$\mathrm e^{-0{,}005t_*}=\frac{23}{24}$$

En prenant le logarithme népérien, on obtient

$$-0{,}005t_*=\ln\left(\frac{23}{24}\right)$$

$$\boxed{t_*=200\ln\left(\frac{24}{23}\right)\ \text{heures}}$$

Comme $v$ est strictement croissante, le volume dépasse $50$ litres exactement pour $t>t_*$. Numériquement, $t_*\approx8{,}5119$ heures. On convertit la partie décimale de l’heure en minutes.

$$0{,}5119\times60\approx30{,}7$$

L’instant recherché est donc **8 h 31 min** à la minute près.

## Exercice 3

La loi binomiale compte les succès de $n$ épreuves indépendantes ayant la même probabilité de succès $p$. Son espérance vaut $np$ et sa variance $np(1-p)$.

### Q1

> [!INDICATION]
> Repérer l’évènement qui joue le rôle de condition dans l’affirmation, puis celui qui joue ce rôle dans la donnée de $32\,\%$.

> [!INDICATION]
> Calculer la probabilité de l’intersection à partir de la donnée conditionnelle, puis changer d’évènement de référence.

#### Solution

Les données sont $P(O)=0{,}52$, $P_O(F)=0{,}32$ et $P(F)=0{,}20$. On déduit de $P_O(F)$ la probabilité de l’intersection.

$$P(O\cap F)=0{,}52\times0{,}32$$

$$P_F(O)=\frac{P(O\cap F)}{P(F)}$$

$$\boxed{P_F(O)=0{,}832}$$

**L’affirmation 1 est vraie.**

> [!METHODE]
> Dans $P_A(B)$, le dénominateur est $P(A)$. L’intersection $A\cap B$ fournit le numérateur dans les deux sens du conditionnement.

### Q2

> [!INDICATION]
> Pour l’affirmation 2, repérer les paramètres de la loi de $X$ et chercher la probabilité cumulée qui inclut toutes les valeurs jusqu’au seuil.

> [!INDICATION]
> Pour l’affirmation 3, calculer le centre de l’intervalle demandé et le rapprocher de l’espérance. Appliquer Bienaymé-Tchebychev à l’évènement complémentaire en vérifiant où se placent ses bornes.

#### Solution

On appelle succès le fait de choisir un musicien professionnel. Les $5\,000$ sélections sont modélisées par des épreuves de Bernoulli indépendantes de probabilité de succès $0{,}062$. Ainsi $X$ suit la loi binomiale $\mathcal B(5\,000\,;\,0{,}062)$.

**Affirmation 2.** On calcule la probabilité cumulée suivante.

$$P(X\le340)=\sum_{k=0}^{340}\binom{5\,000}{k}(0{,}062)^k(0{,}938)^{5\,000-k}$$

La calculatrice donne environ $0{,}9617$, soit $1{,}0$ au dixième. **L’affirmation 2 est fausse.**

**Affirmation 3.** L’espérance et la variance valent

$$\mathrm E(X)=5\,000\times0{,}062$$

$$\operatorname{Var}(X)=5\,000\times0{,}062\times0{,}938$$

On trouve $\mathrm E(X)=310$ et $\operatorname{Var}(X)=290{,}78$. L’évènement demandé s’écrit $\lvert X-310\rvert<80$. L’inégalité de Bienaymé-Tchebychev donne

$$P(\lvert X-310\rvert\ge80)\le\frac{290{,}78}{80^2}$$

En passant à l’évènement contraire, on obtient

$$P(230<X<390)\ge 1-\frac{290{,}78}{80^2}$$

Cette borne vaut $0{,}954565625$, ce qui est strictement supérieur à $0{,}95$. **L’affirmation 3 est vraie.**

> [!PIEGE]
> Le complément d’un intervalle ouvert contient ses deux bornes. Le signe $\ge$ traduit cette inclusion dans l’évènement sur l’écart à l’espérance.

### Q3

> [!INDICATION]
> Pour former une équipe, compter séparément les choix dans chacune des deux catégories de joueurs, puis les combiner.

#### Solution

On choisit $2$ musiciens professionnels parmi les $4$. On complète l’équipe avec $3$ personnes choisies parmi les $6$ autres. Chaque choix laisse une seconde équipe qui satisfait aux mêmes conditions.

$$\binom42\binom63=6\times20$$

Il y a **$120$ équipes différentes. L’affirmation 4 est vraie.**

> [!METHODE]
> Un coefficient binomial compte des groupes sans ordre. On multiplie les deux nombres de choix, car chaque paire de musiciens professionnels peut être associée à n’importe quel trio parmi les six autres joueurs.

## Exercice 4 — Partie A

Un nombre dérivé est le coefficient directeur d’une tangente. Les variations d’une primitive de $f$ dépendent du signe de sa dérivée, donc du signe de $f$.

### Q1.a

> [!INDICATION]
> Relier $f'(1)$ au coefficient directeur de la tangente au point $C$. Se servir de l’orientation de cette tangente.

#### Solution

La tangente au point $C$ d’abscisse $1$ est horizontale. Son coefficient directeur est donc nul.

$$\boxed{f'(1)=0}$$

### Q1.b

> [!INDICATION]
> Chercher sur l’intervalle demandé les points de $\mathcal C_f$ dont l’ordonnée est nulle.

#### Solution

Sur l’intervalle $[0\,;\,3]$, la courbe $\mathcal C_f$ coupe l’axe des abscisses au seul point $A\left(\frac12\,;\,0\right)$. L’équation $f(x)=0$ a donc pour unique solution

$$\boxed{x=\frac12}$$

> [!PIEGE]
> Pour résoudre $f(x)=0$, lire les intersections de la courbe avec l’axe des abscisses. Pour résoudre $f'(x)=0$, repérer les points où la tangente est horizontale.

### Q2

> [!INDICATION]
> Calculer le coefficient directeur de $T_A$ grâce aux deux points indiqués, en divisant la différence d’ordonnées par la différence d’abscisses dans le même ordre.

#### Solution

Le nombre dérivé en $\frac12$ est le coefficient directeur de la tangente $T_A$. Celle-ci passe par $A\left(\frac12\,;\,0\right)$ et $B(1\,;\,\mathrm e^2)$.

$$f'\left(\frac12\right)=\frac{\mathrm e^2-0}{1-\frac12}$$

$$\boxed{f'\left(\frac12\right)=2\mathrm e^2}$$

### Q3

> [!INDICATION]
> Relever le signe de $f$ de chaque côté de son zéro et en déduire la succession des variations pour une primitive.

> [!INDICATION]
> Comparer l’abscisse du minimum de chaque courbe avec celle où $f$ change de signe.

#### Solution

On lit le signe de $f$ sur la courbe $\mathcal C_f$. Sur l’intervalle représenté, il est négatif avant $\frac12$ et positif après $\frac12$. Toute primitive doit donc décroître jusqu’à $\frac12$, puis croître.

Les courbes $\mathcal C_1$ et $\mathcal C_2$ présentent ce minimum. La courbe $\mathcal C_3$ décroît encore à droite de $\frac12$. Puisque le sujet annonce deux courbes de primitives, **ce sont $\mathcal C_1$ et $\mathcal C_2$**.

Le décalage vertical entre les deux courbes retenues illustre une propriété des primitives. Sur un même intervalle, deux primitives d’une fonction diffèrent d’une constante, puisque la dérivée de leur différence est nulle.

## Exercice 4 — Partie B

Sur un segment, une fonction continue prend toute valeur comprise entre les images des bornes. Sur un intervalle de stricte monotonie, chaque valeur prise a un unique antécédent.

### Q1.a

> [!INDICATION]
> Décomposer l’exposant $-2x+3$ de façon à faire apparaître $2x-1$. Utiliser $\mathrm e^{-u}=\frac{1}{\mathrm e^u}$ pour écrire le quotient.

#### Solution

L’identité des exposants $-2x+3=2-(2x-1)$ permet de réécrire l’exponentielle du produit.

$$\boxed{f(x)=\mathrm e^2\frac{2x-1}{\mathrm e^{2x-1}}}$$

### Q1.b

> [!INDICATION]
> Utiliser la variable qui figure à la fois au numérateur et à l’exposant dans le quotient. Reconnaître une limite de croissance comparée.

#### Solution

Posons $X=2x-1$. La variable $X$ tend vers $+\infty$ avec $x$. Par croissance comparée, $\frac{X}{\mathrm e^X}$ tend vers zéro. En multipliant par $\mathrm e^2$, on obtient

$$\boxed{\lim_{x\to+\infty} f(x)=0}$$

### Q2.a

> [!INDICATION]
> Dériver séparément le facteur affine et le facteur exponentiel, puis appliquer la formule de dérivation d’un produit.

> [!INDICATION]
> Pour l’exponentielle, multiplier par la dérivée de l’exposant. Mettre ensuite l’exponentielle en facteur.

#### Solution

La dérivée de $x\mapsto 2x-1$ est la fonction constante égale à $2$. Celle de $x\mapsto\mathrm e^{-2x+3}$ s’obtient en multipliant l’exponentielle par $-2$. La dérivée du produit s’écrit

$$f'(x)=2\mathrm e^{-2x+3}-2(2x-1)\mathrm e^{-2x+3}$$

$$\boxed{f'(x)=(-4x+4)\mathrm e^{-2x+3}}$$

### Q2.b

> [!INDICATION]
> Repérer le facteur qui donne le signe de $f'$. Calculer les images aux abscisses finies et reporter la limite en bout de tableau.

#### Solution

L’exponentielle est positive, donc le signe de $f'$ est celui de $4(1-x)$. On utilise $f(0)=-\mathrm e^3$, $f(1)=\mathrm e$ et la limite trouvée en Q1.b.

$$\begin{array}{c|ccccc}x&0&&1&&+\infty\\ \hline f'(x)&&+&0&-&\\ \hline &&&\mathrm e&&\\ f(x)&&\nearrow&&\searrow&\\ &-\mathrm e^3&&&&0\end{array}$$

### Q3

> [!INDICATION]
> Lire la dimension demandée comme un écart d’ordonnées, puis exprimer cet écart à l’aide de la symétrie.

> [!INDICATION]
> Travailler sur la branche d’abscisses supérieures ou égales à $1$. Justifier l’existence par un encadrement du seuil et l’unicité par les variations.

> [!INDICATION]
> Pour garantir l’arrondi, situer la solution par rapport au milieu de deux dixièmes consécutifs à l’aide de la calculatrice.

#### Solution

À l’abscisse $\alpha$, les ordonnées des bords du logo sont $f(\alpha)$ et $-f(\alpha)$ par symétrie. Comme $\alpha>1$, on a $f(\alpha)>0$.

L’unité du repère est le centimètre. La hauteur du logo à cette abscisse est donc de $2f(\alpha)$ centimètres. La contrainte de $0{,}3$ cm équivaut ainsi à

$$\boxed{f(\alpha)=0{,}15}$$

Sur $[1\,;\,+\infty[$, la fonction $f$ est continue et strictement décroissante. Elle part de $\mathrm e$, au-dessus de $0{,}15$, et tend vers $0$.

Il existe donc une borne finie $b$ pour laquelle $f(b)<0{,}15$. Le théorème des valeurs intermédiaires sur $[1\,;\,b]$ donne l’existence d’une solution, et la stricte décroissance donne son unicité.

$$f(3{,}30)\approx0{,}1530$$

$$f(3{,}35)\approx0{,}1409$$

La solution est strictement comprise entre $3{,}30$ et $3{,}35$. **Son arrondi au dixième est $3{,}3$.**

## Exercice 4 — Partie C

L’intégration par parties consiste à dériver un facteur et à prendre une primitive de l’autre. L’aire entre deux courbes s’obtient en intégrant l’écart vertical entre elles.

### Q1

> [!INDICATION]
> Dans le produit qui définit $f$, choisir comme facteur à dériver celui dont la dérivée est constante.

> [!INDICATION]
> Trouver une primitive de l’exponentielle, puis évaluer les termes entre les deux bornes après l’intégration par parties.

#### Solution

Pour intégrer $f$, on choisit $u(x)=2x-1$ et $v'(x)=\mathrm e^{-2x+3}$. Alors $u'(x)=2$ et l’on peut prendre $v(x)=-\frac12\mathrm e^{-2x+3}$. L’intégration par parties donne

$$I=\left[-\frac12(2x-1)\mathrm e^{-2x+3}\right]_{0{,}5}^{3{,}3}+\int_{0{,}5}^{3{,}3}\mathrm e^{-2x+3}\,\mathrm dx$$

L’intégrale restante s’évalue avec la même primitive $v$. Les deux termes de bord ont un facteur exponentiel commun. La somme de leurs coefficients est $-\frac12(2x-1)-\frac12$, qui se réduit à $-x$. On obtient

$$I=\left[-x\mathrm e^{-2x+3}\right]_{0{,}5}^{3{,}3}$$

$$I=\frac12\mathrm e^2-3{,}3\,\mathrm e^{-3{,}6}$$

Ainsi $I\approx3{,}6044$, donc **$I$ arrondie au dixième vaut $3{,}6$**.

> [!PIEGE]
> Une primitive de $\mathrm e^{ax+b}$ s’obtient en multipliant par $1/a$ lorsque $a\ne0$. Le signe de $a$ fixe celui de la primitive choisie.

### Q2

> [!INDICATION]
> Exprimer l’aire comme une intégrale entre les deux courbes symétriques, puis utiliser la donnée d’épaisseur.

> [!INDICATION]
> L’intégrale de Q1 s’arrête en $3{,}3$. Pour contrôler le dernier arrondi, estimer ce qu’ajoute la portion comprise entre cette abscisse et $\alpha$.

#### Solution

Sur $[0{,}5\,;\,\alpha]$, la fonction $f$ est positive ou nulle. La symétrie du logo donne une aire de $2\int_{0{,}5}^{\alpha}f(x)\,\mathrm dx$ en $\mathrm{cm}^2$. Avec l’épaisseur de $0{,}2$ cm, le volume en $\mathrm{cm}^3$ est

$$V=0{,}4\int_{0{,}5}^{\alpha} f(x)\,\mathrm dx$$

D’après la partie B, $3{,}30<\alpha$ et $\alpha<3{,}35$.

Sur $[3{,}30\,;\,\alpha]$, la fonction $f$ est strictement positive et décroissante. Elle y est majorée par $f(3{,}30)$, qui est inférieur à $0{,}16$. On obtient les deux bornes suivantes.

$$0<V-0{,}4I$$

$$V-0{,}4I<0{,}4\times0{,}05\times0{,}16$$

La valeur de $0{,}4I$ est comprise entre $1{,}4417$ et $1{,}4418$. L’ajout est inférieur à $0{,}0032$.

Ainsi $V>1{,}44$ et $V<1{,}45$. **Le volume arrondi au dixième est $1{,}4\ \mathrm{cm}^3$.**

> [!METHODE]
> L’aire de la bande restant à intégrer se majore par celle d’un rectangle. Sa largeur borne l’erreur sur l’abscisse et sa hauteur majore l’intégrande.

## Bilan

- **Géométrie dans l’espace.** Réutiliser un même vecteur normal pour écrire une équation de plan et trouver la hauteur par projection.
- **Suites et équations différentielles.** Chercher la valeur d’équilibre dans chaque modèle et justifier la convergence avec l’outil adapté, majoration et monotonie ou étude d’une exponentielle.
- **Probabilités.** Identifier la population de référence en conditionnement et contrôler les bornes d’un intervalle lors du passage à l’évènement complémentaire.
- **Fonctions et intégrales.** Relier le signe de $f$ aux variations de ses primitives. Encadrer une borne d’intégration approchée pour garantir l’arrondi d’une aire ou d’un volume.
