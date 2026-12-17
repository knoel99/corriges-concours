# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord mai, jour 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/49a076924b67a001b510c7fedc12773de45f7356#diff-41dc46ad010a3106e5a38b285940e6d3940d27a3f883d445d3e8a0b438b3f23d) |

## Présentation du sujet

L’épreuve dure quatre heures. Les exercices 1, 2 et 3 sont obligatoires. Le candidat traite également l’un des exercices A ou B et indique son choix sur sa copie. Chaque exercice traité vaut 5 points. Sont autorisées les calculatrices en mode examen actif et les calculatrices sans mémoire de type collège.

L’exercice 1 porte sur les probabilités conditionnelles et la loi binomiale, l’exercice 2 sur les suites et l’exercice 3 sur la géométrie dans l’espace. L’exercice A mobilise l’exponentielle et la convexité. L’exercice B étudie une fonction qui fait intervenir le logarithme népérien. Les deux options sont corrigées et le repère du sujet figure sous chaque titre numéroté.

## Exercice 1 commun à tous les candidats (5 points)

Les probabilités demandées sont données à $10^{-3}$ près.

## Partie A

### Q1

#### Solution

**Question 1**

Dans l’arbre, « non D » et « non T » représentent les événements contraires de $D$ et de $T$. Les deux poids issus d’un même nœud ont pour somme $1$.

```text
Départ
├── 0,080 → D
│   ├── 0,980 → T
│   └── 0,020 → non T
└── 0,920 → non D
    ├── 0,005 → T
    └── 0,995 → non T
```

### Q2

#### Solution

**Question 2**

On applique la formule des probabilités totales à la partition formée par $D$ et $\overline D$.

$$
P(T)=0{,}08\times 0{,}98+0{,}92\times 0{,}005
$$

$$
\boxed{P(T)=0{,}083}
$$

### Q3

#### Solution

**Question 3.a**

La probabilité cherchée est celle de $D$ sachant $T$. L’intersection $D\cap T$ correspond au chemin qui passe par $D$ puis par $T$.

$$
P(D\mid T)=\frac{0{,}08\times 0{,}98}{0{,}083}
$$

$$
\boxed{P(D\mid T)\approx 0{,}945}
$$

### Q4

#### Solution

**Question 3.b**

La valeur exacte de $P(D\mid T)$ est inférieure à $0{,}95$, car $0{,}0784<0{,}95\times 0{,}083$. **Le laboratoire ne commercialisera donc pas le test selon son critère.**

## Partie B

### Q5

#### Solution

**Question 1.a**

On modélise les cinq contrôles par des épreuves de Bernoulli indépendantes. Un succès est un test positif, de probabilité $0{,}103$. La variable $X$ compte les succès.

$$
\boxed{X\sim \mathcal{B}(5\,;0{,}103)}
$$

### Q6

#### Solution

**Question 1.b**

L’espérance d’une variable de loi binomiale de paramètres $n$ et $p$ vaut $np$.

$$
E(X)=5\times 0{,}103
$$

$$
\boxed{E(X)=0{,}515}
$$

Sur un grand nombre de groupes de cinq contrôles, cela représente en moyenne $0{,}515$ test positif par groupe.

### Q7

#### Solution

**Question 1.c**

L’événement contraire est celui où les cinq contrôles sont négatifs. Par indépendance, sa probabilité vaut $(1-0{,}103)^5$.

$$
P(X\ge 1)=1-0{,}897^5
$$

$$
\boxed{P(X\ge 1)\approx 0{,}419}
$$

### Q8

#### Solution

**Question 2**

Pour $n$ contrôles indépendants, la probabilité d’obtenir au moins un test positif vaut $1-0{,}897^n$. Elle atteint au moins $0{,}75$ exactement lorsque

$$
0{,}897^n\le 0{,}25
$$

Le logarithme est croissant et $\ln(0{,}897)<0$. Après passage au logarithme et division par $\ln(0{,}897)$, la condition devient

$$
n\ge \frac{\ln(0{,}25)}{\ln(0{,}897)}
$$

Le membre de droite vaut environ $12{,}753$. **Il faut donc contrôler au minimum 13 athlètes.**

## Exercice 2 commun à tous les candidats (5 points)

### Q9

#### Solution

**Question 1**

En partant de $u_0=0{,}6$, la relation de récurrence donne les effectifs suivants, en milliers.

$$
u_1=0{,}75\times 0{,}6(1-0{,}15\times 0{,}6)
$$

$$
u_1=0{,}4095
$$

$$
u_2=0{,}75\times 0{,}4095(1-0{,}15\times 0{,}4095)
$$

$$
u_2=0{,}288259846875
$$

Le modèle prévoit **environ 410 individus au début de 2021 et 288 au début de 2022**.

### Q10

#### Solution

**Question 2**

Pour $x$ dans $[0\,;1]$, on dérive $f(x)=0{,}75x(1-0{,}15x)$.

$$
f'(x)=0{,}75(1-0{,}30x)
$$

Sur cet intervalle, $1-0{,}30x\ge 0{,}70$. La dérivée est donc strictement positive. On obtient le tableau de variations suivant en calculant $f(0)$ et $f(1)$.

$$
\begin{array}{c|ccc}
x & 0 & & 1 \\ \hline
\text{Signe de } f'(x) & & + & \\ \hline
f(x) & 0 & \nearrow & 0{,}6375
\end{array}
$$

### Q11

#### Solution

**Question 3**

On ramène l’équation $f(x)=x$ à l’annulation de la différence.

$$
f(x)-x=-x(0{,}25+0{,}1125x)
$$

Le second facteur est strictement positif sur $[0\,;1]$. **La seule solution sur cet intervalle est $0$.**

### Q12

#### Solution

**Question 4.a**

On a $u_0=0{,}6$ et $u_1=0{,}4095$. Ainsi $u_1\in[0\,;u_0]$ et $u_0\in[0\,;1]$, ce qui établit la propriété au rang zéro.

Supposons que $u_{n+1}\in[0\,;u_n]$ et que $u_n\in[0\,;1]$ pour un certain rang $n$. La croissance de $f$ sur $[0\,;1]$ donne

$$
f(u_{n+1})\in[f(0)\,;f(u_n)]
$$

La borne inférieure vaut $0$ et la borne supérieure vaut $u_{n+1}$. Comme $f(u_{n+1})=u_{n+2}$, on a $u_{n+2}\in[0\,;u_{n+1}]$. De plus, $u_{n+1}\in[0\,;1]$ par l’hypothèse de récurrence. La propriété est donc vraie pour tout entier naturel $n$.

### Q13

#### Solution

**Question 4.b**

La propriété précédente montre que la suite est décroissante et minorée par $0$. Par le théorème de convergence des suites monotones, **$(u_n)$ converge**.

### Q14

#### Solution

**Question 4.c**

La limite $\ell$ appartient à $[0\,;1]$. Par continuité de $f$, le passage à la limite dans $u_{n+1}=f(u_n)$ donne

$$
\ell=f(\ell)
$$

L’équation $f(x)=x$ n’a qu’une solution sur $[0\,;1]$, donc **$\ell=0$**.

### Q15

#### Solution

**Question 5.a**

Le seuil de 20 individus correspond à $0{,}02$ millier. Puisque $(u_n)$ converge vers $0$, ses termes sont strictement inférieurs à $0{,}02$ à partir d’un certain rang. **Le modèle prévoit donc que l’espèce sera menacée d’extinction sur l’île.**

### Q16

#### Solution

**Question 5.b**

Dans le sujet, il manque les deux-points à la fin de la ligne `while u > 0.02`. Sans eux, Python signale une erreur de syntaxe. On les rétablit ci-dessous.

```python
def menace():
    u = 0.6
    n = 0
    while u > 0.02:
        u = 0.75 * u * (1 - 0.15 * u)
        n = n + 1
    return n
```

Après $n$ itérations, la variable `u` vaut $u_n$. La condition d’arrêt est $u_n\le 0{,}02$. La récurrence donne $u_{10}\approx 0{,}02488$ et $u_{11}\approx 0{,}01859$. La suite étant décroissante, le premier rang qui convient est $11$.

**La fonction renvoie 11. Le seuil est atteint pour la première fois au début de 2031.**

## Exercice 3 commun à tous les candidats (5 points)

### Q17

#### Solution

**Question 1**

Si $(AI)$ et $(KH)$ étaient parallèles, elles seraient contenues dans un même plan. Ce plan contiendrait $A$ et $K$, donc la droite $(AE)$.

Comme il contiendrait aussi $I$, ce serait le plan de la face $ABFE$. Or $H$ appartient à la face opposée $DCGH$. **Les deux droites ne sont donc pas parallèles.**

### Q18

#### Solution

**Question 2.a**

On prend les moyennes des coordonnées de $E(0\,;0\,;1)$ et $F(1\,;0\,;1)$ pour $I$. On fait de même avec $B(1\,;0\,;0)$ et $C(1\,;1\,;0)$ pour $J$.

On obtient **$I(\tfrac12\,;0\,;1)$** et **$J(1\,;\tfrac12\,;0)$**.

### Q19

#### Solution

**Question 2.b**

Les coordonnées de $\overrightarrow{IJ}$ sont $(\tfrac12\,;\tfrac12\,;-1)$. Celles de $\overrightarrow{AC}$ sont $(1\,;1\,;0)$. Celles de $\overrightarrow{AE}$ sont $(0\,;0\,;1)$.

$$
\overrightarrow{IJ}=\tfrac12\overrightarrow{AC}-\overrightarrow{AE}
$$

Cette combinaison linéaire montre que **les trois vecteurs sont coplanaires**.

### Q20

#### Solution

**Question 3**

Les coefficients du paramètre donnent, dans l’ordre, les vecteurs directeurs $\vec u_1(1\,;-2\,;3)$ et $\vec u_2(1\,;1\,;2)$. Leurs premières coordonnées imposeraient un coefficient de proportionnalité égal à $1$, ce que leurs deuxièmes coordonnées excluent. **Les droites $d_1$ et $d_2$ ne sont pas parallèles.**

### Q21

#### Solution

**Question 4**

Le plan $P$ a pour vecteur normal $\vec n(1\,;3\,;-2)$. Le vecteur directeur $\vec u_2$ de $d_2$ lui est orthogonal, car

$$
\vec u_2\cdot\vec n=1+3-4
$$

Ce produit vaut $0$. Pour $t=0$, on obtient le point $(4\,;1\,;8)$ de $d_2$. L’évaluation du membre de gauche de l’équation du plan en ce point donne

$$
4+3-2\times 8+2=-7
$$

Comme ce point est extérieur à $P$, **$d_2$ est strictement parallèle à $P$**.

### Q22

#### Solution

**Question 5**

Le point $L(4\,;0\,;3)$ appartient à $P$, car

$$
4+3\times 0-2\times 3+2=0
$$

De plus, $\overrightarrow{LM}$ a pour coordonnées $(1\,;3\,;-2)$, celles d’un vecteur normal à $P$.

La droite $(LM)$ est donc perpendiculaire au plan et le rencontre en $L$. **Le point $L$ est le projeté orthogonal de $M$ sur $P$.**

## Exercice au choix du candidat (5 points)

Le sujet demande de traiter un seul des exercices A et B.

## Exercice A

### Q23

#### Solution

**Affirmation 1 — Fausse.** Si les deux réels sont nuls, le premier membre vaut $1$ et le second vaut $2$. L’identité de l’exponentielle donne en général

$$
(\mathrm e^{a+b})^2=\mathrm e^{2a}\mathrm e^{2b}
$$

### Q24

#### Solution

**Affirmation 2 — Vraie.** Pour $f(x)=-2+(3-x)\mathrm e^x$, la dérivation du produit donne

$$
f'(x)=(2-x)\mathrm e^x
$$

On obtient $f(0)=1$ et $f'(0)=2$. La tangente a donc pour équation

$$
\boxed{y=2x+1}
$$

### Q25

#### Solution

**Affirmation 3 — Fausse.** La différence $\mathrm e^{2x}-\mathrm e^x$ se factorise en $\mathrm e^x(\mathrm e^x-1)$. Les deux facteurs tendent vers $+\infty$ lorsque $x$ tend vers $+\infty$.

Comme $3/x$ tend vers $0$, on obtient

$$
\boxed{\lim_{x\to+\infty}\left(\mathrm e^{2x}-\mathrm e^x+\frac{3}{x}\right)=+\infty}
$$

### Q26

#### Solution

**Affirmation 4 — Vraie.** La fonction $h(x)=1-x+\mathrm e^{-x}$ est continue sur $[0\,;2]$ et sa dérivée y est strictement négative.

$$
h'(x)=-1-\mathrm e^{-x}
$$

On a $h(0)=2$ et $h(2)=-1+\mathrm e^{-2}$, strictement négatif. Le théorème des valeurs intermédiaires donne l’existence d’un zéro dans $]0\,;2[$ et la stricte décroissance assure son unicité.

### Q27

#### Solution

**Affirmation 5 — Vraie.** La fonction $g(x)=x^2-5x+\mathrm e^x$ est deux fois dérivable sur $\mathbb R$.

$$
g''(x)=2+\mathrm e^x
$$

Sa dérivée seconde est strictement positive sur $\mathbb R$, donc $g$ y est convexe.

## Exercice B

### Q28

#### Solution

**Question 1**

Le point $A(1\,;4)$ appartient à la courbe et la tangente en ce point est horizontale.

$$
\boxed{f(1)=4}
$$

$$
\boxed{f'(1)=0}
$$

### Q29

#### Solution

**Question 2**

Pour $x>0$, on dérive le quotient dont le numérateur est $a+b\ln x$ et le dénominateur est $x$.

$$
f'(x)=\frac{(b/x)x-(a+b\ln x)}{x^2}
$$

$$
\boxed{f'(x)=\frac{b-a-b\ln x}{x^2}}
$$

### Q30

#### Solution

**Question 3**

Le logarithme de $1$ vaut zéro. On obtient donc $a=f(1)$ en évaluant la fonction à cette abscisse. L’expression de la dérivée donne $b-a=f'(1)$.

$$
\boxed{a=4}
$$

$$
\boxed{b=4}
$$

### Q31

#### Solution

**Question 4**

En zéro à droite, le numérateur $4+4\ln x$ tend vers $-\infty$. Le facteur $1/x$ tend vers $+\infty$. Leur produit donne

$$
\boxed{\lim_{x\to 0^+}f(x)=-\infty}
$$

À l’infini, on écrit

$$
f(x)=\frac4x+4\frac{\ln x}{x}
$$

Le premier terme tend vers $0$ et le second aussi par croissance comparée.

$$
\boxed{\lim_{x\to+\infty}f(x)=0}
$$

### Q32

#### Solution

**Question 5**

En remplaçant les deux paramètres par $4$, la dérivée s’écrit

$$
f'(x)=-\frac{4\ln x}{x^2}
$$

Son signe est celui de $-\ln x$. Elle est positive sur $]0\,;1[$, nulle en $1$ et négative sur $]1\,;+\infty[$.

$$
\begin{array}{c|ccccc}
x & 0^+ & & 1 & & +\infty \\ \hline
\text{Signe de } f'(x) & & + & 0 & - & \\ \hline
f(x) & -\infty & \nearrow & 4 & \searrow & 0
\end{array}
$$

### Q33

#### Solution

**Question 6**

On dérive le produit $-4x^{-2}\ln x$ pour $x>0$.

$$
f''(x)=8x^{-3}\ln x-4x^{-3}
$$

$$
\boxed{f''(x)=\frac{-4+8\ln x}{x^3}}
$$

### Q34

#### Solution

**Question 7**

Le dénominateur de $f''$ est positif. Le numérateur s’annule seulement lorsque $\ln x=1/2$, soit pour $x=\sqrt{\mathrm e}$. Par croissance stricte du logarithme, $f''$ est négative avant cette abscisse et positive après. La courbe passe donc de la concavité à la convexité en ce seul point.

$$
f(\sqrt{\mathrm e})=\frac{4+4\times \tfrac12}{\sqrt{\mathrm e}}
$$

**L’unique point d’inflexion est $B(\sqrt{\mathrm e}\,;\tfrac{6}{\sqrt{\mathrm e}})$.**

## Bilan

- Les probabilités totales donnent $P(T)=0{,}083$. Le test ne satisfait pas le seuil de commercialisation. Dans la partie B, il faut 13 contrôles pour que la probabilité d’obtenir au moins un résultat positif atteigne le seuil de $0{,}75$.
- La suite de population tend vers $0$. Le seuil de menace est franchi au début de 2031.
- Les vecteurs directeurs et le vecteur normal permettent d’établir les positions relatives. La projection se vérifie par l’appartenance au plan et l’orthogonalité.
- Les affirmations de l’exercice A sont, dans l’ordre, fausse, vraie, fausse, vraie et vraie. Dans l’exercice B, le maximum vaut $4$ et l’unique point d’inflexion a pour abscisse $\sqrt{\mathrm e}$.
