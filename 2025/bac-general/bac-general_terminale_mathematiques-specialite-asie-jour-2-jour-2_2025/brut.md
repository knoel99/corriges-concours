# Bac général Terminale — Mathématiques (spécialité) — Asie 2025, jour 2 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2f09e6538ee6873e788c8de26cf8af21c7074a02#diff-7378e5dc6eb8e5e1a0e91459f3cc3283c471b0fe1700bcddbd67ec1ea6fd82b4) |

## Présentation du sujet

L’épreuve 25-MATJ2JA1 dure quatre heures. Les quatre exercices indépendants sont obligatoires et valent chacun 5 points. La calculatrice est autorisée dans les conditions de l’énoncé.

- L’exercice 1 étudie la fiabilité d’un test de dépistage par les probabilités conditionnelles, puis le nombre minimal de personnes à tirer dans un modèle binomial.
- L’exercice 2 étudie deux suites récurrentes, dont l’une se ramène à une suite géométrique. Il demande de corriger une fonction Python et de démontrer une formule par récurrence.
- L’exercice 3 propose quatre affirmations à justifier en géométrie dans l’espace.
- L’exercice 4 exploite un modèle de température par lecture graphique, dérivation, résolution d’une équation et calcul intégral.

Les titres Q1 à Q34 suivent l’ordre de l’épreuve. Le repère de l’énoncé figure au début de chaque solution.

## Exercice 1 — Partie A — Étude d’un exemple

### Q1

#### Solution

*A.1.* Les deux données du laboratoire sont les probabilités d’un test positif dans les groupes des personnes atteintes et des personnes non atteintes, respectivement.

$$
\boxed{P_M(T)=0{,}999}
$$

$$
\boxed{P_{\overline M}(T)=0{,}005}
$$

### Q2

#### Solution

*A.2.* Le choix est uniforme parmi les $750\,000$ habitants, dont $270\,000$ ont été infectés.

$$
P(M)=\frac{270\,000}{750\,000}
$$

$$
\boxed{P(M)=0{,}36}
$$

### Q3

#### Solution

*A.3.* Les deux probabilités issues de chaque nœud ont pour somme $1$. On complète ainsi l’arbre.

```text
Départ
├── 0,36 → M
│   ├── 0,999 → T
│   └── 0,001 → non T
└── 0,64 → non M
    ├── 0,005 → T
    └── 0,995 → non T
```

### Q4

#### Solution

*A.4.* On multiplie les probabilités des deux branches du chemin passant par $M$ puis $T$.

$$
P(M\cap T)=P(M)P_M(T)
$$

$$
P(M\cap T)=0{,}36\times 0{,}999
$$

$$
P(M\cap T)=0{,}35964
$$

$$
\boxed{P(M\cap T)\approx 0{,}360}
$$

### Q5

#### Solution

*A.5.* Par la formule des probabilités totales appliquée à la partition formée par $M$ et $\overline M$,

$$
P(T)=P(M)P_M(T)+P(\overline M)P_{\overline M}(T)
$$

$$
P(T)=0{,}35964+0{,}64\times 0{,}005
$$

$$
P(T)=0{,}36284
$$

$$
\boxed{P(T)\approx 0{,}363}
$$

### Q6

#### Solution

*A.6.* Par définition de la probabilité conditionnelle,

$$
P_T(M)=\frac{P(M\cap T)}{P(T)}
$$

$$
P_T(M)=\frac{0{,}35964}{0{,}36284}
$$

$$
\boxed{P_T(M)\approx 0{,}991}
$$

### Q7

#### Solution

*A.7.* La probabilité $P_T(M)$, d’environ $0{,}991$, est strictement supérieure au seuil de $0{,}95$. **Le test est donc fiable dans cette population selon le critère de l’énoncé.**

## Exercice 1 — Partie B — Dépistage sur une population cible

### Q8

#### Solution

*B.1.* Les branches du premier niveau portent les proportions de personnes atteintes et non atteintes dans la population cible.

```text
Départ
├── p     → M
│   ├── 0,999 → T
│   └── 0,001 → non T
└── 1 − p → non M
    ├── 0,005 → T
    └── 0,995 → non T
```

### Q9

#### Solution

*B.2.* La formule des probabilités totales donne

$$
P(T)=0{,}999p+0{,}005(1-p)
$$

$$
\boxed{P(T)=0{,}994p+0{,}005}
$$

Si l’un des groupes est vide, sa contribution à la somme est nulle.

### Q10

#### Solution

*B.3.* Pour $p\in[0\,;\,1]$, on a $P(T)\geq 0{,}005$. La probabilité conditionnelle est donc définie.

$$
P_T(M)=\frac{P(M\cap T)}{P(T)}
$$

$$
P_T(M)=\frac{0{,}999p}{0{,}994p+0{,}005}
$$

En multipliant le numérateur et le dénominateur par $1\,000$, on obtient

$$
\boxed{P_T(M)=\frac{999p}{994p+5}}
$$

### Q11

#### Solution

*B.4.* Le critère de fiabilité s’écrit

$$
\frac{999p}{994p+5}>\frac{19}{20}
$$

Comme $994p+5>0$ sur $[0\,;\,1]$, on peut multiplier par $20(994p+5)$. L’inéquation équivaut à

$$
19\,980p>18\,886p+95
$$

$$
1\,094p>95
$$

**Le test est fiable exactement pour**

$$
\boxed{p\in\left]\frac{95}{1\,094}\,;\,1\right]}
$$

## Exercice 1 — Partie C — Étude sur un échantillon

### Q12

#### Solution

*Question unique de la partie C.* Le nombre $X$ d’individus atteints suit la loi binomiale de paramètres $n$ et $0{,}36$.

On note $E$ l’événement « au moins un individu atteint ». Son contraire est l’événement « aucun individu atteint », de probabilité $0{,}64^n$.

$$
P(E)=1-P(\overline E)
$$

$$
P(E)=1-0{,}64^n
$$

On cherche les entiers $n$ tels que

$$
0{,}64^n<0{,}01
$$

Le logarithme népérien est strictement croissant sur $]0\,;\,+\infty[$, donc

$$
n\ln(0{,}64)<\ln(0{,}01)
$$

Comme $\ln(0{,}64)<0$, on obtient

$$
n>\frac{\ln(0{,}01)}{\ln(0{,}64)}
$$

Le quotient vaut environ $10{,}319$. **La probabilité dépasse $0{,}99$ dès que l’échantillon compte au moins 11 individus.**

## Exercice 2 — Partie A

### Q13

#### Solution

*A.1.* La relation de récurrence donne successivement

$$
u_1=\frac{30}{2}+10
$$

$$
\boxed{u_1=25}
$$

$$
u_2=\frac{25}{2}+10
$$

$$
\boxed{u_2=\frac{45}{2}}
$$

### Q14

#### Solution

*A.2.* Pour tout entier naturel $n$,

$$
v_{n+1}=u_{n+1}-20
$$

$$
v_{n+1}=\frac12u_n+10-20
$$

$$
v_{n+1}=\frac12(u_n-20)
$$

Comme $u_n-20=v_n$, **la suite $(v_n)$ est géométrique de raison $\frac12$.**

### Q15

#### Solution

*A.3.* Le premier terme est $v_0=30-20$, soit $10$. Le terme général est donc

$$
\boxed{v_n=10\left(\frac12\right)^n}
$$

### Q16

#### Solution

*A.4.* En remplaçant $v_n$ dans $u_n=v_n+20$, on obtient pour tout entier naturel $n$

$$
\boxed{u_n=20+10\left(\frac12\right)^n}
$$

### Q17

#### Solution

*A.5.* Comme $0<\frac12<1$, la suite de terme général $\left(\frac12\right)^n$ converge vers $0$. Par somme et multiplication par une constante,

$$
\boxed{\lim_{n\to+\infty}u_n=20}
$$

## Exercice 2 — Partie B

### Q18

#### Solution

*B.1.* Avec $w_0=45$ et $u_0=30$, la relation de récurrence donne

$$
w_1=\frac{45}{2}+\frac{30}{2}+7
$$

$$
\boxed{w_1=44{,}5}
$$

### Q19

#### Solution

*B.2.* **Il faut intervertir les deux instructions à l’intérieur de la boucle.** Le calcul de $w_{n+1}$ utilise la valeur $u_n$.

```python
def suite(n):
    U = 30
    W = 45
    for i in range(1, n + 1):
        W = W / 2 + U / 2 + 7
        U = U / 2 + 10
    return W
```

Au début de l’itération d’indice $i$, les variables contiennent $u_{i-1}$ et $w_{i-1}$. Elles contiennent $u_i$ et $w_i$ à la fin de l’itération.

Après $n$ itérations, la fonction renvoie donc $w_n$. Pour $n=0$, elle renvoie directement $w_0$.

### Q20

#### Solution

*B.3(a).* Posons $q=\frac12$. On démontre par récurrence que $w_n=34+(10n+11)q^n$.

**Initialisation.** Pour $n=0$, l’expression proposée vaut $34+11$, soit $45$, la valeur de $w_0$.

**Hérédité.** Supposons la formule vraie à un rang $n$. D’après la définition de $(w_n)$ et le résultat de la partie A,

$$
w_{n+1}=\frac12\bigl(34+(10n+11)q^n\bigr)+\frac12\bigl(20+10q^n\bigr)+7
$$

$$
w_{n+1}=34+(10n+21)q^{n+1}
$$

Or $10n+21=10(n+1)+11$, donc la formule est vraie au rang $n+1$. Par récurrence, pour tout entier naturel $n$,

$$
\boxed{w_n=10n\left(\frac12\right)^n+11\left(\frac12\right)^n+34}
$$

### Q21

#### Solution

*B.3(b).* Le terme $10n\left(\frac12\right)^n$ est positif ou nul. Pour $n\geq 4$, il est majoré par $\frac{10}{n}$, qui tend vers $0$. Le théorème des gendarmes donne

$$
\lim_{n\to+\infty}10n\left(\frac12\right)^n=0
$$

Le terme $11\left(\frac12\right)^n$ tend également vers $0$. Par somme, **la suite $(w_n)$ converge** et

$$
\boxed{\lim_{n\to+\infty}w_n=34}
$$

## Exercice 3 — Géométrie dans l’espace

### Q22

#### Solution

*Affirmation 1.* Un vecteur normal à $P$ est $\vec n=(2\,;\,3\,;\,6)$. Un vecteur directeur de $(d)$ est

$$
\vec u=\begin{pmatrix}1/3\\1/2\\1\end{pmatrix}
$$

Comme $\vec u=\frac16\vec n$, la droite $(d)$ est orthogonale au plan $P$.

Pour $t=6$, la représentation paramétrique donne le point $(-6\,;\,2\,;\,2)$, c’est-à-dire $H$. De plus,

$$
2(-6)+3\times 2+6\times 2-6=0
$$

Ainsi $H\in P$. **L’affirmation est vraie.**

### Q23

#### Solution

*Affirmation 2.* Les vecteurs issus de $C$ sont $\overrightarrow{CD}=(-3\,;\,2\,;\,0)$ et $\overrightarrow{CH}=(-9\,;\,2\,;\,2)$.

Leur produit scalaire vaut $31$ et leurs normes valent respectivement $\sqrt{13}$ et $\sqrt{89}$. Dans le repère orthonormé,

$$
\cos\widehat{DCH}=\frac{31}{\sqrt{13}\sqrt{89}}
$$

$$
\boxed{\widehat{DCH}\approx 24{,}3^\circ}
$$

**L’affirmation est fausse.**

### Q24

#### Solution

*Affirmation 3.* En soustrayant deux fois l’équation de $P'$ à celle de $P$, on trouve $7y=0$. Avec $y=0$, les deux équations se ramènent à $x+3z=3$.

En posant $t=z$ avec $t\in\mathbb R$, l’ensemble des points communs est donc la droite d’équation paramétrique

$$
\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}3\\0\\0\end{pmatrix}+t\begin{pmatrix}-3\\0\\1\end{pmatrix}
$$

**L’affirmation est vraie.**

### Q25

#### Solution

*Affirmation 4.* Le calcul des coordonnées donne

$$
\overrightarrow{CJ}=\begin{pmatrix}-93/13\\62/13\\0\end{pmatrix}
$$

$$
\overrightarrow{CJ}=\frac{31}{13}\overrightarrow{CD}
$$

Ainsi $J$ appartient à $(CD)$. Comme $\overrightarrow{HJ}=\overrightarrow{CJ}-\overrightarrow{CH}$, le produit scalaire calculé dans l’affirmation 2 donne

$$
\overrightarrow{HJ}\cdot\overrightarrow{CD}=\frac{31}{13}\lVert\overrightarrow{CD}\rVert^2-\overrightarrow{CH}\cdot\overrightarrow{CD}
$$

$$
\overrightarrow{HJ}\cdot\overrightarrow{CD}=31-31
$$

Le produit scalaire est nul. Comme $J$ appartient à $(CD)$, il est le projeté orthogonal de $H$ sur cette droite. **L’affirmation est vraie.**

## Exercice 4 — Partie A

### Q26

#### Solution

*A.1.* On suit l’horizontale d’ordonnée $40$ qui passe par $A$ jusqu’à son intersection avec la portion décroissante de la courbe. L’abscisse de ce point est voisine de $3{,}8$. **La température redescend à sa valeur initiale après environ $3{,}8$ minutes.**

### Q27

#### Solution

*A.2.* En évaluant $f(t)=(at+b)\mathrm e^{-t/2}$ en $t=0$, on trouve $f(0)=b$. L’énoncé donne $f(0)=40$, donc

$$
\boxed{b=40}
$$

### Q28

#### Solution

*A.3.* En dérivant le produit, on obtient

$$
f'(t)=\left(a-\frac{at+b}{2}\right)\mathrm e^{-t/2}
$$

$$
f'(t)+\frac12f(t)=a\mathrm e^{-t/2}
$$

Le membre de droite de l’équation différentielle vaut $60\mathrm e^{-t/2}$. Comme l’exponentielle est strictement positive, on en déduit

$$
\boxed{a=60}
$$

## Exercice 4 — Partie B — Étude de la fonction f

### Q29

#### Solution

*B.1.* En appliquant la formule de dérivation d’un produit et celle de l’exponentielle composée, on obtient

$$
f'(t)=60\mathrm e^{-t/2}-\frac12(60t+40)\mathrm e^{-t/2}
$$

$$
\boxed{f'(t)=(40-30t)\mathrm e^{-t/2}}
$$

### Q30

#### Solution

*B.2(a).* L’exponentielle est positive, donc $f'(t)$ a le signe de $40-30t$, qui s’annule en $t=\frac43$.

Ainsi $f$ est **strictement croissante** sur $\left[0\,;\,\frac43\right]$ et **strictement décroissante** sur $\left[\frac43\,;\,10\right]$.

```text
t        │ 0  │   │      4/3      │   │ 10
signe f′ │    │ + │       0       │ − │
f(t)     │ 40 │ ↗ │ 120 exp(−2/3) │ ↘ │ 640 exp(−5)
```

### Q31

#### Solution

*B.2(b).* La stricte croissance et l’égalité $f(0)=40$ donnent $f(t)>40$ sur $\left]0\,;\,\frac43\right]$.

Sur $\left[\frac43\,;\,10\right]$, la fonction $f$ est continue et strictement décroissante. À l’extrémité droite, $f(10)$ vaut environ $4{,}31$. La valeur $40$ est donc strictement comprise entre les images des deux bornes.

Le théorème des valeurs intermédiaires et la stricte décroissance donnent **une unique solution $\alpha$ dans $\left]\frac43\,;\,10\right[$, et donc dans $]0\,;\,10]$.**

### Q32

#### Solution

*B.2(c).* La calculatrice donne

$$
f(3{,}80)\approx 40{,}084
$$

$$
f(3{,}81)\approx 39{,}974
$$

La décroissance de $f$ sur cet intervalle place $\alpha$ entre $3{,}80$ et $3{,}81$. Au dixième de minute près,

$$
\boxed{\alpha\approx 3{,}8\ \mathrm{min}}
$$

**La température revient à sa valeur initiale de $40\ ^\circ\mathrm C$ environ $3{,}8$ minutes après l’instant initial.**

### Q33

#### Solution

*B.3(a).* Pour l’intégration par parties, on prend $u(t)=60t+40$ et $v'(t)=\mathrm e^{-t/2}$. On a $u'(t)=60$ et on choisit $v(t)=-2\mathrm e^{-t/2}$.

$$
\int_0^4 f(t)\,\mathrm dt=\left[-2(60t+40)\mathrm e^{-t/2}\right]_0^4+120\int_0^4 \mathrm e^{-t/2}\,\mathrm dt
$$

$$
\int_0^4 f(t)\,\mathrm dt=80-560\mathrm e^{-2}+120\left[-2\mathrm e^{-t/2}\right]_0^4
$$

$$
\int_0^4 f(t)\,\mathrm dt=80-560\mathrm e^{-2}+240-240\mathrm e^{-2}
$$

$$
\boxed{\int_0^4 f(t)\,\mathrm dt=320-\frac{800}{\mathrm e^2}}
$$

### Q34

#### Solution

*B.3(b).* La température moyenne sur les quatre premières minutes est

$$
\overline T=\frac{1}{4-0}\int_0^4 f(t)\,\mathrm dt
$$

$$
\overline T=80-\frac{200}{\mathrm e^2}
$$

Elle vaut environ $52{,}93\ ^\circ\mathrm C$, soit **$53\ ^\circ\mathrm C$ au degré près.**

## Bilan

- Le seuil de fiabilité correspond à une proportion strictement supérieure à $\frac{95}{1\,094}$. Dans le modèle de l’échantillon, le plus petit effectif est $11$.
- Les suites $(u_n)$ et $(w_n)$ ont pour limites respectives $20$ et $34$.
- Les affirmations de géométrie sont, dans l’ordre, vraie, fausse, vraie et vraie.
- La réaction retrouve sa température initiale vers $3{,}8$ minutes et sa température moyenne sur les quatre premières minutes est d’environ $53\ ^\circ\mathrm C$.
