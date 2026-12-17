# Bac général Terminale — Mathématiques (spécialité) — Métropole, Antilles-Guyane jour 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7aa371962c8cd0af9e21185b5aed8b0ee6e9732f#diff-482b2fa0e18c058e132703fe0cd885b42499cddd9a1fa5f788159fea3c17302c) |

## Présentation du sujet

L’épreuve du 19 juin 2024 dure quatre heures. Les quatre exercices sont obligatoires. La calculatrice en mode examen et la calculatrice sans mémoire de type collège sont autorisées. Le barème se répartit ainsi.

- **Exercice 1 (4 points)** — Quatre affirmations sur l’exponentielle, une équation différentielle et des suites.
- **Exercice 2 (5 points)** — Probabilités conditionnelles, loi binomiale et concentration d’un délai de livraison.
- **Exercice 3 (5 points)** — Projection orthogonale dans l’espace, aires et volume d’un tétraèdre.
- **Exercice 4 (6 points)** — Étude de fonctions logarithmiques, intégration par parties et calcul d’aire.

## Exercice 1

### Q1 — Affirmation 1

#### Solution

Par croissances comparées, $\mathrm e^x/x$ tend vers $+\infty$ quand $x$ tend vers $+\infty$. Comme $f(x)=5/(\mathrm e^x/x)$ pour $x>0$, on a

$$\lim_{x\to+\infty} f(x)=0$$

**Affirmation 1 vraie.** L’axe des abscisses, d’équation $y=0$, est une asymptote horizontale en $+\infty$.

### Q1 — Affirmation 2

#### Solution

Pour tout réel $x$, la dérivation du produit donne

$$f'(x)=5\mathrm e^{-x}-5x\mathrm e^{-x}$$

En ajoutant $f(x)$, on obtient

$$f'(x)+f(x)=5\mathrm e^{-x}$$

**Affirmation 2 vraie.** La fonction $f$ vérifie l’équation différentielle sur $\mathbb R$.

### Q2 — Affirmation 3

#### Solution

On choisit les suites constantes $u_n=-1$ et $w_n=1$, qui ont les limites prescrites. Elles encadrent la suite de terme général $v_n=(-1)^n$.

Or $v_{2n}=1$ et $v_{2n+1}=-1$. Les termes de rang pair et ceux de rang impair ont des limites distinctes, donc $(v_n)$ ne converge pas.

**Affirmation 3 fausse.**

### Q2 — Affirmation 4

#### Solution

La croissance de $(u_n)$ donne $u_0\le u_n$, donc $u_0\le v_n$. La décroissance de $(w_n)$ donne $w_n\le w_0$, donc $v_n\le w_0$.

**Affirmation 4 vraie.** Pour tout entier naturel $n$, $v_n$ appartient à $[u_0\,;w_0]$.

## Exercice 2

### Q1

#### Solution

Les probabilités du premier niveau sont les parts des trois canaux de vente. À chaque nœud, les probabilités de satisfaction et d’insatisfaction sont complémentaires. Dans l’arbre, « non S » désigne $\overline S$.

~~~text
Client choisi
├─ 0,60 → I
│  ├─ 0,75 → S
│  └─ 0,25 → non S
├─ 0,30 → M
│  ├─ 0,90 → S
│  └─ 0,10 → non S
└─ 0,10 → G
   ├─ 0,80 → S
   └─ 0,20 → non S
~~~

### Q2

#### Solution

La probabilité cherchée est le produit des probabilités du chemin qui passe par $I$ puis par $S$.

$$P(I\cap S)=P(I)\,P(S\mid I)$$

$$\boxed{P(I\cap S)=0{,}45}$$

### Q3

#### Solution

Les événements $I$, $M$ et $G$ forment une partition. Par la formule des probabilités totales,

$$P(S)=P(I)\,P(S\mid I)+P(M)\,P(S\mid M)+P(G)\,P(S\mid G)$$

$$P(S)=0{,}60\times0{,}75+0{,}30\times0{,}90+0{,}10\times0{,}80$$

$$\boxed{P(S)=0{,}8}$$

### Q4

#### Solution

Comme $P(S)>0$, la probabilité conditionnelle s’écrit

$$P(I\mid S)=\frac{P(I\cap S)}{P(S)}$$

Le quotient de $0{,}45$ par $0{,}8$ vaut $0{,}5625$.

$$\boxed{P(I\mid S)\approx 0{,}563}$$

### Q5.a

#### Solution

Le tirage avec remise assimile les 30 choix à 30 épreuves de Bernoulli indépendantes. À chaque épreuve, le succès est la satisfaction du client, de probabilité $0{,}8$. La variable $X$ compte les succès.

$$\boxed{X\sim\mathcal B(30\,;0{,}8)}$$

### Q5.b

#### Solution

Pour l’événement $A$ « au moins 25 clients sont satisfaits », la loi binomiale donne

$$P(A)=\sum_{k=25}^{30}\binom{30}{k}(0{,}8)^k(0{,}2)^{30-k}$$

Le calcul donne, au millième près,

$$\boxed{P(A)\approx 0{,}428}$$

### Q6

#### Solution

Dans le même modèle, pour un échantillon de $n$ clients, tous les clients sont satisfaits avec la probabilité $(0{,}8)^n$. La probabilité qu’au moins un client soit insatisfait vaut donc $1-(0{,}8)^n$. Elle dépasse $0{,}99$ exactement lorsque

$$(0{,}8)^n<0{,}01$$

Le logarithme étant strictement croissant, on obtient la condition équivalente

$$n\ln(0{,}8)<\ln(0{,}01)$$

On divise par $\ln(0{,}8)$, qui est négatif, en inversant le sens de l’inégalité.

$$n>\frac{\ln(0{,}01)}{\ln(0{,}8)}$$

La borne vaut environ $20{,}638$. **La taille minimale est de 21 clients.**

### Q7.a

#### Solution

Par linéarité de l’espérance, $E(T)=E(T_1)+E(T_2)$. Par indépendance, $V(T)=V(T_1)+V(T_2)$. Avec les valeurs de l’énoncé,

$$\boxed{E(T)=7\ \mathrm{j}}$$

$$\boxed{V(T)=3\ \mathrm{j}^2}$$

### Q7.b

#### Solution

Soit $A$ l’événement « le délai est de 5 à 9 jours, bornes incluses ». Puisque $T$ est entier, un délai en dehors de cet intervalle vaut au plus 4 jours ou au moins 10 jours.

L’événement contraire de $A$ est donc $|T-7|\ge 3$. Par l’inégalité de Bienaymé–Tchebychev,

$$P(\overline A)\le \frac{V(T)}{3^2}$$

Cette borne vaut $\frac13$. En prenant la probabilité complémentaire,

$$\boxed{P(A)\ge\frac23}$$

## Exercice 3

### Q1.a

#### Solution

Le vecteur $\overrightarrow{CA}$ a pour coordonnées $(5\,;5\,;-10)$. Le vecteur $\overrightarrow{CD}$ a pour coordonnées $(0\,;0\,;-\frac{25}{2})$. Le second est vertical et le premier possède une composante horizontale non nulle. Ils sont donc non colinéaires.

Leur produit scalaire avec $\vec n_1$ est nul, car dans chacun des deux vecteurs les deux premières coordonnées sont égales.

**Le vecteur non nul $\vec n_1$ est normal au plan $(CAD)$.**

### Q1.b

#### Solution

Avec $\vec n_1$ pour vecteur normal, le plan admet une équation de la forme $x-y+d=0$. Le plan contient $C(0\,;0\,;10)$, donc $d=0$.

$$\boxed{(CAD)\colon x-y=0}$$

### Q2.a

#### Solution

Pour un point de $\mathcal D$ de paramètre $t$, la condition $x=y$ du plan s’écrit

$$\frac52t=5-\frac52t$$

Elle donne $t=1$. La représentation paramétrique fournit alors **$H(\frac52\,;\frac52\,;0)$**.

### Q2.b

#### Solution

D’après les coordonnées de $B$ et de $H$,

$$\overrightarrow{BH}=\frac52\vec n_1$$

La droite $(BH)$ est donc perpendiculaire à $(CAD)$. Comme $H$ appartient à ce plan, **$H$ est le projeté orthogonal de $B$ sur $(CAD)$.**

### Q3.a

#### Solution

La droite $(AH)$ est contenue dans le plan $(CAD)$ et la droite $(BH)$ est perpendiculaire à ce plan. Les deux droites se coupent en $H$ et sont perpendiculaires.

**Le triangle $ABH$ est rectangle en $H$.**

### Q3.b

#### Solution

D’après les coordonnées, les deux côtés de l’angle droit $AH$ et $BH$ mesurent chacun $\sqrt{(5/2)^2+(5/2)^2}$. On en déduit l’aire du triangle.

$$\mathcal A_{ABH}=\frac{AH\cdot BH}{2}$$

$$\boxed{\mathcal A_{ABH}=\frac{25}{4}}$$

### Q4.a

#### Solution

Les points $A$, $B$ et $H$ sont non alignés et ont tous une cote nulle. Ainsi, $(ABH)$ est le plan d’équation $z=0$.

La droite $(CO)$ passe par $C$ et a pour vecteur directeur $\vec k$, normal à ce plan.

**La droite $(CO)$ est la hauteur du tétraèdre $ABCH$ issue de $C$.**

### Q4.b

#### Solution

La base $ABH$ a une aire de $\frac{25}{4}$ et la hauteur relative à cette base a pour longueur $CO$, soit $10$.

$$V=\frac13\mathcal A_{ABH}\cdot CO$$

$$\boxed{V=\frac{125}{6}}$$

Le résultat est exprimé en unités de volume.

### Q5

#### Solution

Le triangle $ABC$ est rectangle en $B$. Ses côtés de l’angle droit ont pour longueurs $AB=5$ et $BC=\sqrt{5^2+10^2}$, soit $5\sqrt5$. Son aire vaut

$$\mathcal A_{ABC}=\frac{25\sqrt5}{2}$$

En prenant $ABC$ comme base, la hauteur est la distance $d$ de $H$ au plan $(ABC)$. Avec le volume trouvé à la question précédente,

$$d=\frac{3V}{\mathcal A_{ABC}}$$

$$d=\frac{125/2}{25\sqrt5/2}$$

$$\boxed{d=\sqrt5}$$

## Exercice 4 — Partie A — Étude de la fonction $f$

### Q1.a

#### Solution

À l’approche de zéro par valeurs positives, le terme affine tend vers $-2$ et la moitié du logarithme tend vers $-\infty$.

$$\boxed{\lim_{x\to0^+}f(x)=-\infty}$$

À l’autre borne du domaine, ces deux termes tendent vers $+\infty$.

$$\boxed{\lim_{x\to+\infty}f(x)=+\infty}$$

### Q1.b

#### Solution

Pour tout $x>0$, la dérivée de $\ln$ en $x$ vaut $1/x$. On obtient

$$f'(x)=1+\frac{1}{2x}$$

$$\boxed{f'(x)=\frac{2x+1}{2x}}$$

### Q1.c

#### Solution

Pour $x>0$, le numérateur $2x+1$ et le dénominateur $2x$ sont positifs. La dérivée est donc strictement positive. **La fonction $f$ est strictement croissante sur $]0\,;+\infty[$.**

### Q1.d

#### Solution

En dérivant $1+\frac{1}{2x}$, on trouve

$$f''(x)=-\frac{1}{2x^2}$$

Cette dérivée seconde est strictement négative pour tout $x>0$. **La fonction $f$ est strictement concave sur $]0\,;+\infty[$.**

### Q2.a

#### Solution

On a $f(1)=-1$ et $f(2)=\frac12\ln 2$, qui est positif. La fonction est continue sur $[1\,;2]$. Le théorème des valeurs intermédiaires donne une solution $\alpha$ dans $]1\,;2[$.

La stricte croissance de $f$ sur $]0\,;+\infty[$ assure l’unicité sur cet intervalle.

**L’équation $f(x)=0$ admet une unique solution $\alpha$ sur $]0\,;+\infty[$, avec $\alpha\in]1\,;2[$.**

### Q2.b

#### Solution

La fonction $f$ étant strictement croissante et s’annulant en $\alpha$, on obtient

$$
\begin{array}{c|ccc}
x & ]0\,;\alpha[ & \alpha & ]\alpha\,;+\infty[ \\
\hline
\text{Signe de } f(x) & - & 0 & +
\end{array}
$$

### Q2.c

#### Solution

L’égalité $f(\alpha)=0$ s’écrit

$$\alpha-2+\frac12\ln\alpha=0$$

En isolant le logarithme,

$$\boxed{\ln\alpha=2(2-\alpha)}$$

## Exercice 4 — Partie B — Étude de la fonction $g$

### Q1

#### Solution

Pour $x\in]0\,;1]$, on dérive le produit $x^2\ln x$.

$$g'(x)=-\frac74x+1-\frac14(2x\ln x+x)$$

$$g'(x)=1-2x-\frac12x\ln x$$

Par ailleurs,

$$x f(1/x)=x\left(\frac1x-2+\frac12\ln(1/x)\right)$$

En utilisant $\ln(1/x)=-\ln x$, on retrouve l’expression de $g'(x)$.

$$\boxed{g'(x)=x f(1/x)}$$

### Q2.a

#### Solution

Si $x\in]0\,;1/\alpha[$, alors $1/x>\alpha$ par décroissance de la fonction inverse sur les réels strictement positifs. Le signe de $f$ établi en partie A donne

$$\boxed{f(1/x)>0}$$

### Q2.b

#### Solution

Comme $x>0$ sur le domaine de $g$, la dérivée $g'(x)$ a le signe de $f(1/x)$. Le tableau de signes fourni donne le tableau de variations suivant.

$$
\begin{array}{c|ccccc}
x & 0\ \text{(exclu)} & & 1/\alpha & & 1 \\
\hline
\text{Signe de } g'(x) & & + & 0 & - & \\
\hline
\text{Variations de } g & & \nearrow & & \searrow &
\end{array}
$$

## Exercice 4 — Partie C — Un calcul d’aire

### Q1.a

#### Solution

Notons $p(x)=-\frac78x^2+x$ l’ordonnée du point de $\mathcal P$ d’abscisse $x$. La différence des ordonnées vaut

$$g(x)-p(x)=-\frac14x^2\ln x$$

Le logarithme est strictement négatif sur $]0\,;1[$ et nul en $1$. **La courbe $C_g$ est strictement au-dessus de $\mathcal P$ sur $]0\,;1[$ et les deux courbes se rejoignent à l’abscisse $1$.**

### Q1.b

#### Solution

Notons $J$ l’intégrale demandée. On intègre par parties en dérivant $\ln x$ et en utilisant la primitive $x^3/3$ du facteur $x^2$.

$$J=\left[\frac{x^3}{3}\ln x\right]_{1/\alpha}^{1}-\frac13\int_{1/\alpha}^{1}x^2\,\mathrm dx$$

Comme $\ln 1=0$ et $\ln(1/\alpha)=-\ln\alpha$, l’évaluation aux bornes donne

$$J=\frac{-\alpha^3+3\ln\alpha+1}{9\alpha^3}$$

En remplaçant $\ln\alpha$ par $2(2-\alpha)$, on obtient

$$\boxed{J=\frac{-\alpha^3-6\alpha+13}{9\alpha^3}}$$

### Q2

#### Solution

Sur $[1/\alpha\,;1]$, l’aire s’obtient en intégrant la différence entre l’ordonnée de $C_g$ et celle de $\mathcal P$.

$$\mathcal A=\int_{1/\alpha}^{1}\bigl(g(x)-p(x)\bigr)\,\mathrm dx$$

$$\mathcal A=-\frac14 J$$

D’où, en unités d’aire,

$$\boxed{\mathcal A=\frac{\alpha^3+6\alpha-13}{36\alpha^3}}$$

## Bilan

Le complément d’un événement permet de ramener deux questions de probabilités à une puissance ou à une majoration. En géométrie, exprimer le même volume avec deux bases permet d’obtenir la distance à un plan. En analyse, le signe d’une différence de fonctions fixe l’ordre des termes dans l’intégrale d’aire.
