# Bac général Terminale — Mathématiques (spécialité) — Métropole jour 2 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a9ae3e9bed4a3ee3faf1f18e245f37e36163c370#diff-f8d4378a849f74c3b699f8d1cee909287737f0f4c310a42d38d2354ca5ad364b) |

## Présentation du sujet

L’épreuve dure quatre heures et comprend quatre exercices obligatoires. Elle porte sur la géométrie dans l’espace (5 points), deux modèles de pollution d’un bassin (5 points), les probabilités et le dénombrement (4 points) puis l’étude d’une fonction et le calcul du volume d’un porte-clé (6 points).

## Exercice 1

### Q1

#### Solution

$$\overrightarrow{AB}=\begin{pmatrix}1\\-3\\-1\end{pmatrix}$$

$$\overrightarrow{AC}=\begin{pmatrix}-2\\-2\\0\end{pmatrix}$$

Si les deux vecteurs étaient colinéaires, il existerait un réel $\lambda$ tel que

$$\overrightarrow{AC}=\lambda\overrightarrow{AB}$$

La troisième coordonnée imposerait alors $\lambda=0$. Comme $\overrightarrow{AC}$ est non nul, les vecteurs sont non colinéaires. **Les points $A$, $B$ et $C$ définissent donc un plan.**

### Q2.a

#### Solution

Dans le repère orthonormé, on calcule les produits scalaires avec $\vec n$.

$$\vec n\cdot\overrightarrow{AB}=1+3-4$$

$$\vec n\cdot\overrightarrow{AC}=-2+2$$

Ces deux produits sont nuls. Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ donnent deux directions non colinéaires du plan. Le vecteur $\vec n$ est non nul, donc **il est normal au plan $(ABC)$.**

### Q2.b

#### Solution

Avec le vecteur normal $\vec n$, une équation du plan est de la forme $x-y+4z+d=0$. Le point $A(2\,;\,1\,;\,1)$ appartient au plan, donc $2-1+4+d=0$. On en déduit $d=-5$.

$$\boxed{x-y+4z-5=0}$$

### Q3

#### Solution

Pour $t\in\mathbb R$, le point $M(t\,;\,-t\,;\,2+4t)$ vérifie

$$\overrightarrow{DM}=t\vec n$$

La représentation décrit donc la droite passant par $D$ et dirigée par $\vec n$. Comme ce vecteur est normal au plan $(ABC)$, **la droite décrite est bien $\Delta$**.

### Q4

#### Solution

Le projeté orthogonal de $D$ est l’intersection de $\Delta$ et de $(ABC)$. En reportant les coordonnées du point courant de $\Delta$ dans l’équation du plan, on obtient

$$t-(-t)+4(2+4t)-5=0$$

Cette équation se réduit à $18t+3=0$ et donne $t=-\frac16$. Les coordonnées correspondantes sont bien celles de **$H\left(-\frac16\,;\,\frac16\,;\,\frac43\right)$**, le projeté recherché.

### Q5.a

#### Solution

On utilise les coordonnées de $\overrightarrow{AB}$ et celles de $\overrightarrow{BC}(-3\,;\,1\,;\,1)$.

$$AB^2=1+9+1$$

$$BC^2=9+1+1$$

Les deux carrés valent $11$, donc les longueurs $BA$ et $BC$ sont égales. **Le triangle $ABC$ est isocèle en $B$.**

### Q5.b

#### Solution

Le milieu $M$ de $[AC]$ a pour coordonnées $(1\,;\,0\,;\,1)$. Comme le triangle est isocèle en $B$, la médiane $[BM]$ est aussi la hauteur relative à $[AC]$.

La norme de $\overrightarrow{AC}$ donne $AC=\sqrt{8}$. La norme de $\overrightarrow{BM}(-2\,;\,2\,;\,1)$ donne $BM=3$.

$$\mathcal A_{ABC}=\frac{AC\times BM}{2}$$

$$\boxed{\mathcal A_{ABC}=3\sqrt2}$$

### Q6.a

#### Solution

La hauteur relative à la base $ABC$ est $DH$. Le vecteur $\overrightarrow{DH}$ est égal à $-\frac16\vec n$, donc

$$DH=\frac{\sqrt{1+1+16}}{6}$$

On a ainsi $DH=\frac{\sqrt2}{2}$. En notant $V$ le volume du tétraèdre, on obtient

$$V=\frac13\mathcal A_{ABC}\times DH$$

$$\boxed{V=1}$$

### Q6.b

#### Solution

On prend pour base la face $BCD$. La hauteur correspondante est la distance de $A$ au plan $(BCD)$, égale à $\sqrt2$. On en déduit

$$\mathcal A_{BCD}=\frac{3V}{\sqrt2}$$

$$\boxed{\mathcal A_{BCD}=\frac{3\sqrt2}{2}}$$

### Q7.a

#### Solution

Les quatre points sont coplanaires exactement lorsque $D_k$ appartient à $(ABC)$. Ses coordonnées $(0\,;\,0\,;\,k)$ donnent $4k-5=0$ dans l’équation du plan.

$$\boxed{k=\frac54}$$

Pour cette valeur, le point est déjà dans le plan. **Son projeté orthogonal est $D_{5/4}\left(0\,;\,0\,;\,\frac54\right)$.**

### Q7.b

#### Solution

La perpendiculaire à $(ABC)$ qui passe par $A$ est dirigée par $\vec n$. Pour que $A$ soit le projeté de $D_k$, il faut que $D_k$ appartienne à cette droite.

Un point de cette droite a pour coordonnées $(2+t\,;\,1-t\,;\,1+4t)$. La nullité de la première coordonnée impose $t=-2$. La nullité de la deuxième impose $t=1$. Ces conditions sont incompatibles. **Aucune valeur de $k$ ne convient.**

## Exercice 2 — Partie A — Modèle discret

### Q1

#### Solution

$$V_1=0{,}995V_0+6$$

$$\boxed{V_1=6\ \mathrm L}$$

$$V_2=0{,}995V_1+6$$

$$\boxed{V_2=11{,}97\ \mathrm L}$$

### Q2

#### Solution

On initialise `v` à $V_0$ et chaque passage dans la boucle applique la relation de récurrence. Après $n$ passages, `v` contient $V_n$.

```python
def volume(n):
    v = 0
    for k in range(n):
        v = 0.995 * v + 6
    return v
```

### Q3

#### Solution

**Initialisation.** Les valeurs $V_0=0$ et $V_1=6$ vérifient les deux inégalités au rang $0$.

**Hérédité.** Pour un entier naturel $n$, supposons $V_n\le V_{n+1}$ et $V_{n+1}\le 1\,200$. La fonction $g$ définie par $g(u)=0{,}995u+6$ est croissante.

En appliquant $g$ à l’inégalité $V_n\le V_{n+1}$, on obtient

$$V_{n+1}\le V_{n+2}$$

L’inégalité $V_{n+1}\le 1\,200$ donne $V_{n+2}\le g(1\,200)$. Or $g(1\,200)=1\,200$, donc

$$V_{n+2}\le 1\,200$$

**Conclusion.** Par récurrence, pour tout entier naturel $n$, on a **$V_n\le V_{n+1}$ et $V_{n+1}\le 1\,200$**.

### Q4

#### Solution

La suite $(V_n)$ est croissante et majorée par $1\,200$, donc elle converge vers une limite finie $\ell$. La suite décalée $(V_{n+1})$ tend aussi vers $\ell$. En passant à la limite dans la relation de récurrence, on trouve

$$\ell=0{,}995\ell+6$$

$$\boxed{\ell=1\,200\ \mathrm L}$$

## Exercice 2 — Partie B — Modèle continu

### Q1.a

#### Solution

La fonction constante égale à $1\,200$ est solution de $(E)$ puisque $-0{,}005\times 1\,200+6=0$.

Posons $w=y-1\,200$. Pour toute fonction dérivable $y$, l’équation $(E)$ équivaut alors à $w'=-0{,}005w$. Cette équation homogène a pour solutions les fonctions $t\mapsto C\mathrm e^{-0{,}005t}$, avec $C\in\mathbb R$.

On obtient ainsi les solutions de $(E)$ sur $[0\,;\,+\infty[$ sous la forme suivante, pour tout réel $C$.

$$\boxed{y(t)=1\,200+C\mathrm e^{-0{,}005t}}$$

### Q1.b

#### Solution

La condition initiale $v(0)=0$ donne $1\,200+C=0$. Avec $C=-1\,200$, on obtient l’expression demandée.

$$\boxed{v(t)=1\,200\left(1-\mathrm e^{-0{,}005t}\right)}$$

### Q1.c

#### Solution

Quand $t$ augmente indéfiniment, l’exposant $-0{,}005t$ tend vers $-\infty$. Son exponentielle tend donc vers zéro, d’où

$$\boxed{\lim_{t\to+\infty}v(t)=1\,200\ \mathrm L}$$

### Q1.d

#### Solution

$$v'(t)=6\mathrm e^{-0{,}005t}$$

L’exponentielle est strictement positive. Ainsi $v'(t)>0$ sur l’intervalle considéré et **$v$ est strictement croissante sur $[0\,;\,+\infty[$**.

### Q2

#### Solution

Le seuil de $5\,\%$ correspond à un volume de $0{,}05\times30\,000$ litres, soit $1\,500$ litres. D’après l’expression de $v$, la quantité de polluant reste inférieure à $1\,200$ litres, donc sous ce seuil. **Selon ce modèle, le nettoyage complet ne sera pas nécessaire.**

### Q3

#### Solution

Le seuil est atteint à l’instant $t_*$ défini par $v(t_*)=50$. Cette équation équivaut à

$$\mathrm e^{-0{,}005t_*}=\frac{23}{24}$$

En prenant le logarithme népérien, on obtient

$$-0{,}005t_*=\ln\left(\frac{23}{24}\right)$$

$$\boxed{t_*=200\ln\left(\frac{24}{23}\right)\ \text{heures}}$$

Comme $v$ est strictement croissante, le volume dépasse $50$ litres exactement pour $t>t_*$. Numériquement, $t_*\approx8{,}5119$ heures, soit **8 h 31 min** à la minute près.

## Exercice 3

### Q1

#### Solution

Les données sont $P(O)=0{,}52$, $P_O(F)=0{,}32$ et $P(F)=0{,}20$. On déduit de $P_O(F)$ la probabilité de l’intersection.

$$P(O\cap F)=0{,}52\times0{,}32$$

$$P_F(O)=\frac{P(O\cap F)}{P(F)}$$

$$\boxed{P_F(O)=0{,}832}$$

**L’affirmation 1 est vraie.**

### Q2

#### Solution

Les $5\,000$ sélections sont modélisées par des épreuves de Bernoulli indépendantes de probabilité de succès $0{,}062$. Ainsi $X$ suit la loi binomiale $\mathcal B(5\,000\,;\,0{,}062)$.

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

### Q3

#### Solution

On choisit $2$ musiciens professionnels parmi les $4$. On complète l’équipe avec $3$ personnes choisies parmi les $6$ autres. Chaque choix laisse une seconde équipe qui satisfait aux mêmes conditions.

$$\binom42\binom63=6\times20$$

Il y a **$120$ équipes différentes. L’affirmation 4 est vraie.**

## Exercice 4 — Partie A

### Q1.a

#### Solution

La tangente au point $C$ d’abscisse $1$ est horizontale. Son coefficient directeur est donc nul.

$$\boxed{f'(1)=0}$$

### Q1.b

#### Solution

Sur l’intervalle $[0\,;\,3]$, la courbe $\mathcal C_f$ coupe l’axe des abscisses au seul point $A\left(\frac12\,;\,0\right)$. L’équation $f(x)=0$ a donc pour unique solution

$$\boxed{x=\frac12}$$

### Q2

#### Solution

Le nombre dérivé en $\frac12$ est le coefficient directeur de la tangente $T_A$. Celle-ci passe par $A\left(\frac12\,;\,0\right)$ et $B(1\,;\,\mathrm e^2)$.

$$f'\left(\frac12\right)=\frac{\mathrm e^2-0}{1-\frac12}$$

$$\boxed{f'\left(\frac12\right)=2\mathrm e^2}$$

### Q3

#### Solution

On lit le signe de $f$ sur la courbe $\mathcal C_f$. Sur l’intervalle représenté, il est négatif avant $\frac12$ et positif après $\frac12$. Toute primitive doit donc décroître jusqu’à $\frac12$, puis croître.

Les courbes $\mathcal C_1$ et $\mathcal C_2$ présentent ce minimum. La courbe $\mathcal C_3$ décroît encore à droite de $\frac12$. Puisque le sujet annonce deux courbes de primitives, **ce sont $\mathcal C_1$ et $\mathcal C_2$**.

## Exercice 4 — Partie B

### Q1.a

#### Solution

L’identité des exposants $-2x+3=2-(2x-1)$ permet de réécrire l’exponentielle du produit.

$$\boxed{f(x)=\mathrm e^2\frac{2x-1}{\mathrm e^{2x-1}}}$$

### Q1.b

#### Solution

Posons $X=2x-1$. La variable $X$ tend vers $+\infty$ avec $x$. Par croissance comparée, $\frac{X}{\mathrm e^X}$ tend vers zéro. En multipliant par $\mathrm e^2$, on obtient

$$\boxed{\lim_{x\to+\infty} f(x)=0}$$

### Q2.a

#### Solution

La dérivée de $x\mapsto 2x-1$ est la fonction constante égale à $2$. Celle de $x\mapsto\mathrm e^{-2x+3}$ s’obtient en multipliant l’exponentielle par $-2$. La dérivée du produit s’écrit

$$f'(x)=2\mathrm e^{-2x+3}-2(2x-1)\mathrm e^{-2x+3}$$

$$\boxed{f'(x)=(-4x+4)\mathrm e^{-2x+3}}$$

### Q2.b

#### Solution

L’exponentielle est positive, donc le signe de $f'$ est celui de $4(1-x)$. On utilise $f(0)=-\mathrm e^3$, $f(1)=\mathrm e$ et la limite trouvée en Q1.b.

$$\begin{array}{c|ccccc}x&0&&1&&+\infty\\ \hline f'(x)&&+&0&-&\\ \hline &&&\mathrm e&&\\ f(x)&&\nearrow&&\searrow&\\ &-\mathrm e^3&&&&0\end{array}$$

### Q3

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

### Q1

#### Solution

Pour intégrer $f$, on choisit $u(x)=2x-1$ et $v'(x)=\mathrm e^{-2x+3}$. Alors $u'(x)=2$ et l’on peut prendre $v(x)=-\frac12\mathrm e^{-2x+3}$. L’intégration par parties donne

$$I=\left[-\frac12(2x-1)\mathrm e^{-2x+3}\right]_{0{,}5}^{3{,}3}+\int_{0{,}5}^{3{,}3}\mathrm e^{-2x+3}\,\mathrm dx$$

En intégrant le second terme et en regroupant les termes de bord, on obtient

$$I=\left[-x\mathrm e^{-2x+3}\right]_{0{,}5}^{3{,}3}$$

$$I=\frac12\mathrm e^2-3{,}3\,\mathrm e^{-3{,}6}$$

Ainsi $I\approx3{,}6044$, donc **$I$ arrondie au dixième vaut $3{,}6$**.

### Q2

#### Solution

Sur $[0{,}5\,;\,\alpha]$, la fonction $f$ est positive ou nulle. La symétrie du logo donne une aire de $2\int_{0{,}5}^{\alpha}f(x)\,\mathrm dx$ en $\mathrm{cm}^2$. Avec l’épaisseur de $0{,}2$ cm, le volume en $\mathrm{cm}^3$ est

$$V=0{,}4\int_{0{,}5}^{\alpha} f(x)\,\mathrm dx$$

D’après la partie B, $3{,}30<\alpha$ et $\alpha<3{,}35$.

Sur $[3{,}30\,;\,\alpha]$, la fonction $f$ est strictement positive et décroissante. Elle y est majorée par $f(3{,}30)$, qui est inférieur à $0{,}16$. On obtient les deux bornes suivantes.

$$0<V-0{,}4I$$

$$V-0{,}4I<0{,}4\times0{,}05\times0{,}16$$

La valeur de $0{,}4I$ est comprise entre $1{,}4417$ et $1{,}4418$. L’ajout est inférieur à $0{,}0032$.

Ainsi $V>1{,}44$ et $V<1{,}45$. **Le volume arrondi au dixième est $1{,}4\ \mathrm{cm}^3$.**

## Bilan

Le calcul d’un projeté se ramène à une intersection entre un plan et sa normale. Les deux modèles du bassin convergent vers $1\,200$ litres. Dans l’exercice de probabilités, la loi binomiale donne un cumul et l’inégalité de Bienaymé-Tchebychev fournit une borne. Le calcul du volume du logo combine une intégration par parties, la symétrie et l’épaisseur de la plaque.
