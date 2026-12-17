# Bac général Terminale — Mathématiques (spécialité) — Polynésie sujet 1, jour 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b015b93629f7740d3bf14e1c432e2b38dab4f66d#diff-f00b76c88c834ce1c8fc881e21575c691b4e64bf7cbe69ae17e5dfba69d45809) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat choisit trois exercices parmi les quatre proposés. Chaque exercice vaut 7 points et le total est ramené sur 20. La calculatrice en mode examen ou sans mémoire est autorisée. Le corrigé couvre les quatre exercices.

## Exercice 1 — Fonctions, suites

### Q1

#### Solution

Pour $x>0$, $x^2+x+1$ est positif. La formule de dérivation du logarithme d’une fonction donne

$$g'(x)=\frac{2x+1}{x^2+x+1}.$$

**Réponse d.**

### Q2

#### Solution

Soit $F$ définie par $F(x)=x\ln(x)-x$ pour $x>0$. En dérivant le produit, on obtient

$$F'(x)=\ln(x)+x\frac{1}{x}-1.$$

Ainsi $F'(x)=\ln(x)$ sur $]0\,;\,+\infty[$. **Réponse c.**

### Q3

#### Solution

En factorisant par $3^n$ au numérateur et par $2^n$ au dénominateur, on obtient

$$a_n=\left(\frac32\right)^n\frac{3^{-n}-1}{2^{-n}+1}.$$

Le quotient tend vers $-1$ et la puissance de raison $\frac32$ tend vers $+\infty$. Ainsi $\lim_{n\to+\infty}a_n=-\infty$. **Réponse a.**

### Q4

#### Solution

Le tableau de la page 3 du sujet PDF donne $f'$ décroissante sur $[-2\,;\,0]$. Une fonction dérivable est concave sur un intervalle si sa dérivée y est décroissante. Ainsi $f$ est concave sur $[-2\,;\,0]$. **Réponse d.**

### Q5

#### Solution

Sur le graphique de la page 3 du sujet PDF, on lit $f'(1)=0$. La dérivée est strictement positive sur $[0\,;\,1[$ et strictement négative sur $]1\,;\,2]$.

Ainsi $f$ croît sur $[0\,;\,1]$, puis décroît sur $[1\,;\,2]$. Elle atteint son maximum sur $[0\,;\,2]$ en $1$. **Réponse c.**

### Q6

#### Solution

Après $m$ mois, la valeur en euros est donnée par

$$v_m=57\times(1{,}03)^m.$$

La proposition a incrémente $m$ et multiplie la valeur par $1{,}03$ tant qu’elle est inférieure à 200 euros. On obtient $v_{42}\approx197{,}26$ euros et $v_{43}\approx203{,}18$ euros. La valeur est croissante, donc elle dépasse strictement 200 euros pour la première fois au bout de **43 mois**. **Réponse a.**

## Exercice 2 — Probabilités

### Q1

#### Solution

Pour une personne malade, la probabilité d’un test positif est $1-0{,}20$, soit $0{,}80$. D’après la formule des probabilités conditionnelles,

$$P(M\cap T)=0{,}07\times0{,}80.$$

$$\boxed{P(M\cap T)=0{,}056}$$

### Q2

#### Solution

Les événements $M$ et $\overline M$ forment une partition. La formule des probabilités totales donne

$$P(T)=P(M)P_M(T)+P(\overline M)P_{\overline M}(T).$$

$$P(T)=0{,}056+0{,}93\times0{,}01.$$

$$\boxed{P(T)=0{,}0653}$$

### Q3

#### Solution

Pour interpréter un résultat positif lors du dépistage, il est plus pertinent de connaître **$P_T(M)$**, la probabilité que la personne soit malade sachant que le test est positif. La probabilité $P_M(T)$ mesure la capacité du test à détecter la maladie chez une personne malade.

### Q4

#### Solution

Comme $P(T)>0$, on peut calculer

$$P_T(M)=\frac{P(M\cap T)}{P(T)}.$$

$$P_T(M)=\frac{0{,}056}{0{,}0653}.$$

$$\boxed{P_T(M)\approx0{,}86}$$

### Q5.a

#### Solution

Les dix tests constituent, dans le modèle des tirages avec remise, dix épreuves de Bernoulli indépendantes. Le succès est l’obtention d’un test positif, avec la même probabilité $p=0{,}0653$ à chaque tirage. Ainsi

$$\boxed{X\sim\mathcal B(10\,;\,0{,}0653)}.$$

### Q5.b

#### Solution

La loi binomiale de paramètres $10$ et $p=0{,}0653$ donne

$$P(X=2)=\binom{10}{2}p^2(1-p)^8.$$

$$P(X=2)=45\times0{,}0653^2\times0{,}9347^8.$$

$$\boxed{P(X=2)\approx0{,}11}$$

### Q6

#### Solution

Dans le même modèle de tirages avec remise, la probabilité que les $n$ tests soient tous négatifs est $0{,}9347^n$. La probabilité d’avoir au moins un test positif est donc $1-0{,}9347^n$. Pour qu’elle soit strictement supérieure à $0{,}99$, il faut et il suffit que

$$0{,}9347^n<0{,}01.$$

Comme $\ln$ est croissante, on obtient

$$n\ln(0{,}9347)<\ln(0{,}01).$$

On divise par $\ln(0{,}9347)$, qui est négatif, d’où

$$n>\frac{\ln(0{,}01)}{\ln(0{,}9347)}.$$

Le quotient vaut environ $68{,}195$. Le plus petit entier convenable est $69$. **Il faut tester au minimum 69 personnes.**

## Exercice 3 — Suites

### Q1.a

#### Solution

À partir de $u_0=1$, la relation de récurrence donne $u_1=\frac{1}{1+1}$. Ainsi

$$\boxed{u_1=\frac12}.$$

Puis $u_2$ s’obtient en divisant $\frac12$ par $\frac32$. Pour $u_3$, on divise $\frac13$ par $\frac43$. Les fractions irréductibles sont

$$\boxed{u_2=\frac13}.$$

$$\boxed{u_3=\frac14}.$$

### Q1.b

#### Solution

On initialise `u` à `1` et on lui applique la relation de récurrence après chaque ajout à la liste.

```python
def liste(k):
    L = []
    u = 1
    for i in range(0, k + 1):
        L.append(u)
        u = u / (1 + u)
    return L
```

### Q2

#### Solution

Pour tout entier naturel $n$,

$$u_{n+1}-u_n=-\frac{u_n^2}{1+u_n}.$$

Par positivité stricte de $u_n$, cette différence est négative. **La suite $(u_n)$ est strictement décroissante.**

### Q3

#### Solution

La suite $(u_n)$ est décroissante et minorée par $0$. D’après le théorème de convergence des suites monotones, **elle converge**.

### Q4

#### Solution

Notons $\ell$ la limite de $(u_n)$. Puisque $u_n>0$ pour tout $n$, on a $\ell\geq0$.

La suite $(u_{n+1})$ tend aussi vers $\ell$. Le dénominateur tend vers $1+\ell$, qui est strictement positif. Par passage à la limite dans la relation de récurrence,

$$\ell=\frac{\ell}{1+\ell}.$$

En multipliant par $1+\ell$, on obtient $\ell(1+\ell)=\ell$, puis $\ell^2=0$. Ainsi

$$\boxed{\lim_{n\to+\infty}u_n=0}.$$

### Q5.a

#### Solution

Les quatre premiers termes ont pour numérateur $1$. Leurs dénominateurs sont les entiers consécutifs de $1$ à $4$. On conjecture que, pour tout entier naturel $n$,

$$\boxed{u_n=\frac{1}{n+1}}.$$

### Q5.b

#### Solution

Pour $n=0$, le terme initial $u_0=1$ est bien égal à $\frac{1}{0+1}$.

Supposons que $u_n=\frac{1}{n+1}$ pour un entier naturel $n$. La relation de récurrence donne

$$u_{n+1}=\frac{\frac1{n+1}}{1+\frac1{n+1}}.$$

En multipliant le numérateur et le dénominateur par $n+1$, on obtient

$$u_{n+1}=\frac{1}{n+2}.$$

La propriété est héréditaire. **Par récurrence, $u_n=\frac{1}{n+1}$ pour tout entier naturel $n$.**

## Exercice 4 — Géométrie dans le plan et dans l’espace

### Q1.a

#### Solution

On a $\overrightarrow{AB}=(-1\,;\,1\,;\,-3)$ et $\overrightarrow{AC}=(4\,;\,7\,;\,1)$. Dans le repère orthonormé,

$$\overrightarrow{AB}\cdot\overrightarrow{AC}=-4+7-3.$$

Le produit scalaire est nul et les deux vecteurs sont non nuls. **Le triangle $ABC$ est rectangle en $A$.**

### Q1.b

#### Solution

On a $\overrightarrow{BA}=(1\,;\,-1\,;\,3)$ et $\overrightarrow{BC}=(5\,;\,6\,;\,4)$. On obtient

$$\overrightarrow{BA}\cdot\overrightarrow{BC}=5-6+12.$$

$$\boxed{\overrightarrow{BA}\cdot\overrightarrow{BC}=11}.$$

Pour les longueurs,

$$BA^2=1^2+(-1)^2+3^2.$$

$$\boxed{BA=\sqrt{11}}.$$

$$BC^2=5^2+6^2+4^2.$$

$$\boxed{BC=\sqrt{77}}.$$

### Q1.c

#### Solution

D’après la formule du produit scalaire,

$$\cos(\widehat{ABC})=\frac{\overrightarrow{BA}\cdot\overrightarrow{BC}}{BA\times BC}.$$

$$\cos(\widehat{ABC})=\frac{11}{\sqrt{11}\sqrt{77}}.$$

La calculatrice donne environ $67{,}79^\circ$. **L’angle $\widehat{ABC}$ mesure $68^\circ$ au degré près.**

### Q2.a

#### Solution

Le vecteur $\vec n=(2\,;\,-1\,;\,-1)$ est normal à $\mathcal P$. Il vérifie

$$\vec n\cdot\overrightarrow{AB}=-2-1+3.$$

$$\vec n\cdot\overrightarrow{AC}=8-7-1.$$

Les deux produits scalaires sont nuls et les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont non colinéaires. Ainsi $\vec n$ est aussi normal à $(ABC)$.

Le membre de gauche de l’équation de $\mathcal P$ vaut $9$ en $A$. **Les deux plans sont donc parallèles et distincts.**

### Q2.b

#### Solution

Comme $\vec n$ est normal à $(ABC)$, une équation de ce plan est de la forme $2x-y-z+d=0$. Le point $A(2\,;\,-1\,;\,0)$ appartient au plan, d’où $5+d=0$. On obtient

$$\boxed{2x-y-z-5=0}.$$

### Q2.c

#### Solution

La droite $\mathcal D$ passe par $E(1\,;\,2\,;\,4)$ et est dirigée par $\vec n$. Une représentation paramétrique, avec $t\in\mathbb R$, est

$$
\boxed{\begin{cases}
x=1+2t\\
y=2-t\\
z=4-t
\end{cases}}
$$

### Q2.d

#### Solution

Le point $H$ est l’intersection de $\mathcal D$ avec $(ABC)$. On substitue les coordonnées du point courant de $\mathcal D$ dans l’équation de $(ABC)$, ce qui donne

$$2(1+2t)-(2-t)-(4-t)-5=0.$$

Cette équation se réduit à $6t-9=0$, d’où $t=\frac32$. En reportant cette valeur dans la représentation paramétrique, on trouve **$H\left(4\,;\,\frac12\,;\,\frac52\right)$**.

### Q3

#### Solution

La longueur $AC$ vaut $\sqrt{4^2+7^2+1^2}$, soit $\sqrt{66}$. Comme le triangle est rectangle en $A$, son aire est

$$\mathcal A_{ABC}=\frac{AB\times AC}{2}.$$

$$\mathcal A_{ABC}=\frac{\sqrt{11}\sqrt{66}}{2}.$$

$$\boxed{\mathcal A_{ABC}=\frac{11\sqrt6}{2}\ \text{unités d’aire}}.$$

La hauteur associée à cette base est $EH$. Puisque $\overrightarrow{EH}=\frac32\vec n$ et que $\lVert\vec n\rVert=\sqrt6$,

$$EH=\frac{3\sqrt6}{2}.$$

On calcule le volume de la pyramide par

$$\mathcal V=\frac13\mathcal A_{ABC}\times EH.$$

$$\mathcal V=\frac13\times\frac{11\sqrt6}{2}\times\frac{3\sqrt6}{2}.$$

$$\boxed{\mathcal V=16{,}5\ \text{unités de volume}}.$$

## Bilan

Le QCM distingue les variations d’une fonction de sa convexité. En probabilités, le complémentaire ramène la recherche d’au moins un test positif au calcul d’une puissance. La suite récurrente converge par décroissance et minoration avant même d’être exprimée en fonction de son rang. En géométrie, le même vecteur normal sert à établir le parallélisme des plans, à construire le projeté et à déterminer la hauteur de la pyramide.
