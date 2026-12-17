# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord, jour 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f934a3d68d87485d20d702463ed7ab264dda9928#diff-37829d5e1a4a92991d3ad56d81b8ec84f38a01e331871fb948fae467ee2a4a73) |

## Présentation du sujet

L’épreuve 24-MATJ1AN1 dure quatre heures. Elle comprend quatre exercices sur les probabilités, la géométrie dans l’espace, l’étude d’une fonction logarithmique et les suites d’intégrales. La calculatrice avec mode examen actif ou la calculatrice sans mémoire de type collège est autorisée.

## Exercice 1 · Partie A

### Q1

#### Solution

L’arbre pondéré du tirage est le suivant.

```text
Tirage
├── Rare (0,07)
│   ├── Épée (0,80)
│   └── Bouclier (0,20)
└── Commun (0,93)
    ├── Épée (0,40)
    └── Bouclier (0,60)
```

On multiplie les poids le long du chemin qui passe par $R$ puis $E$.

$$
P(R\cap E)=0{,}07\times 0{,}80
$$

$$
\boxed{P(R\cap E)=0{,}056}
$$

### Q2

#### Solution

Les événements $R$ et $\overline R$ forment une partition. Par la formule des probabilités totales, on obtient

$$
P(E)=0{,}056+0{,}93\times 0{,}40
$$

$$
\boxed{P(E)=0{,}428}
$$

### Q3

#### Solution

Comme $P(E)$ est strictement positive, on calcule

$$
P_E(R)=\frac{P(R\cap E)}{P(E)}
$$

$$
P_E(R)=\frac{0{,}056}{0{,}428}
$$

**La probabilité qu’une épée tirée soit rare vaut environ $0{,}131$ au millième.**

## Exercice 1 · Partie B

### Q1

#### Solution

Les 30 tirages indépendants sont des épreuves de Bernoulli de même probabilité de succès $0{,}07$, le succès étant l’obtention d’un objet rare. La variable $X$ compte les succès. **Elle suit la loi binomiale $\mathcal B(30\,;0{,}07)$.** Son espérance vaut

$$
\mathbb E(X)=30\times 0{,}07
$$

$$
\boxed{\mathbb E(X)=2{,}1}
$$

### Q2

#### Solution

L’événement $X<6$ correspond aux valeurs entières de 0 à 5. On additionne leurs probabilités binomiales.

$$
P(X<6)=\sum_{j=0}^{5}\binom{30}{j}(0{,}07)^j(0{,}93)^{30-j}
$$

$$
\boxed{P(X<6)\approx 0{,}984}
$$

### Q3

#### Solution

Pour obtenir $P(X\geq 2)$, on soustrait à 1 les probabilités de 0 et 1 succès. Le calcul $1-0{,}93^{30}-30\times 0{,}07\times 0{,}93^{29}$ donne environ $0{,}631$.

On en retranche la probabilité de 2 succès, soit $\binom{30}{2}(0{,}07)^2(0{,}93)^{28}$. On obtient $P(X\geq 3)\approx 0{,}351$.

La probabilité d’atteindre un seuil est décroissante en fonction du seuil. Puisque le seuil de 2 atteint la probabilité voulue et que le seuil de 3 échoue, **la plus grande valeur de $k$ est 2**. Le joueur a **au moins une chance sur deux d’obtenir au moins deux objets rares** lors des 30 tirages.

### Q4

#### Solution

Dans le même modèle d’indépendance, la probabilité de n’obtenir aucun objet rare vaut $0{,}93^N$. La probabilité d’en obtenir au moins un vaut donc $1-0{,}93^N$. L’objectif équivaut à

$$
0{,}93^N\leq 0{,}05
$$

Par croissance stricte du logarithme, cette condition équivaut à

$$
N\ln(0{,}93)\leq \ln(0{,}05)
$$

Comme $\ln(0{,}93)$ est négatif, elle équivaut à

$$
N\geq \frac{\ln(0{,}05)}{\ln(0{,}93)}
$$

Le quotient vaut environ $41{,}28$. **Le ticket d’or doit permettre de tirer au minimum 42 objets.**

## Exercice 2

### Q1

#### Solution

La droite passe par $A(1\,;0\,;3)$ et a pour vecteur directeur $\overrightarrow{AB}=(3\,;1\,;-3)$. Elle est donc représentée par le système suivant, avec $t\in\mathbb R$. **Réponse c.**

$$
\begin{cases}
x=1+3t\\
y=t\\
z=3-3t
\end{cases}
$$

### Q2

#### Solution

Pour $t=-3/2$, les trois coordonnées données par la représentation paramétrique de $(d)$ sont celles de $R(-3\,;-9\,;7)$. **Réponse d.**

### Q3

#### Solution

Les vecteurs directeurs $(4\,;6\,;-2)$ et $(3\,;-2\,;1)$ sont non colinéaires.

En cas d’intersection, l’égalité des coordonnées $z$ imposerait $k=3-2t$. L’égalité des ordonnées donnerait alors $t=-7/2$ et $k=10$. Or les abscisses correspondantes sont $-11$ et $28$.

Les droites ont des directions distinctes et aucun point commun. Elles sont **non coplanaires. Réponse b.**

### Q4

#### Solution

Le vecteur $(2\,;3\,;-1)$, colinéaire à un vecteur directeur de $(d)$, est normal au plan. Le point $I(2\,;1\,;0)$ impose un terme constant égal à $-7$. **Réponse a.** Une équation de $(P)$ est

$$
2x+3y-z-7=0
$$

## Exercice 3 · Partie A — Lectures graphiques

### Q1

#### Solution

La pente de $(T)$ se calcule à partir de $A(1\,;-1)$ et $B(0\,;-4)$. C’est le nombre dérivé en 1.

$$
f'(1)=\frac{-1-(-4)}{1-0}
$$

$$
\boxed{f'(1)=3}
$$

L’ordonnée à l’origine est celle de $B$. Ainsi, l’équation réduite de $(T)$ est

$$
\boxed{y=3x-4}
$$

### Q2

#### Solution

Sur la portion représentée, la pente de la courbe semble décroître jusqu’à $A$ puis croître après ce point. La courbe y traverse sa tangente.

On conjecture que **$f$ est concave sur $]0\,;1]$ et convexe sur $[1\,;+\infty[$**. Le point **$A$ semble être un point d’inflexion**.

## Exercice 3 · Partie B — Étude analytique

### Q1

#### Solution

Sur $]0\,;+\infty[$, on peut écrire

$$
f(x)=2x\ln x-\frac1x
$$

En $+\infty$, le produit $2x\ln x$ tend vers $+\infty$ et $1/x$ tend vers 0. Par somme,

$$
\boxed{\lim_{x\to+\infty} f(x)=+\infty}
$$

En $0^+$, $x\ln x$ tend vers 0 par croissance comparée. Le terme $-1/x$ tend vers $-\infty$, donc

$$
\boxed{\lim_{x\to0^+} f(x)=-\infty}
$$

### Q2

#### Solution

**a.** On dérive le produit $2x\ln x$ et le terme $-1/x$. Pour tout $x>0$,

$$
\boxed{f'(x)=2\ln x+2+\frac1{x^2}}
$$

**b.** Une seconde dérivation donne

$$
f''(x)=\frac2x-\frac2{x^3}
$$

En réduisant au même dénominateur et en factorisant $x^2-1$, on trouve

$$
\boxed{f''(x)=\frac{2(x+1)(x-1)}{x^3}}
$$

### Q3

#### Solution

**a.** Pour $x>0$, le facteur $2(x+1)/x^3$ est strictement positif. Ainsi, $f''$ est négative sur $]0\,;1[$, nulle en 1 et positive sur $]1\,;+\infty[$.

**La fonction $f$ est concave sur $]0\,;1]$ et convexe sur $[1\,;+\infty[$.** Le changement de signe de $f''$ confirme que $A$ est un point d’inflexion.

**b.** Le même signe de $f''$ montre que $f'$ décroît strictement sur $]0\,;1]$ puis croît strictement sur $[1\,;+\infty[$. Son minimum est atteint en 1 et vaut

$$
f'(1)=3
$$

La dérivée $f'$ est donc strictement positive sur le domaine. **La fonction $f$ est strictement croissante sur $]0\,;+\infty[$.**

### Q4

#### Solution

**a.** La fonction $f$ est continue. Les limites trouvées en Q1 donnent des valeurs de signes opposés sur son domaine. Le théorème des valeurs intermédiaires assure l’existence d’un zéro. La stricte croissance de $f$ assure son unicité. **L’équation $f(x)=0$ admet une unique solution $\alpha$ sur $]0\,;+\infty[$.**

**b.** À la calculatrice, $f(1{,}325)$ est négative et $f(1{,}335)$ est positive. Par stricte croissance, $\alpha$ est compris entre ces deux bornes. **Son arrondi au centième est $1{,}33$.**

La relation $f(\alpha)=0$ donne

$$
\alpha\ln(\alpha^2)=\frac1\alpha
$$

En divisant par $\alpha$, qui est strictement positif, on obtient

$$
\ln(\alpha^2)=\frac1{\alpha^2}
$$

En appliquant l’exponentielle,

$$
\boxed{\alpha^2=\exp\!\left(\frac1{\alpha^2}\right)}
$$

## Exercice 4

### Q1

#### Solution

Pour $n=0$, l’intégrande est $\sin x$. Une primitive est $-\cos x$, donc

$$
I_0=[-\cos x]_0^\pi
$$

$$
\boxed{I_0=2}
$$

### Q2

#### Solution

**a.** Pour tout $n$ naturel, $e^{-nx}$ est positif et $\sin x$ est positif ou nul sur $[0\,;\pi]$. Par positivité de l’intégrale, **$I_n\geq 0$**.

**b.** Par linéarité,

$$
I_{n+1}-I_n=\int_0^\pi e^{-nx}(e^{-x}-1)\sin x\,\mathrm dx
$$

Sur $[0\,;\pi]$, le facteur $e^{-x}-1$ est négatif ou nul. Les autres facteurs sont positifs ou nuls, donc **$I_{n+1}-I_n\leq 0$**.

**c.** La suite $(I_n)$ est décroissante et minorée par 0. **Elle converge.**

### Q3

#### Solution

**a.** Sur $[0\,;\pi]$, $\sin x$ est majoré par 1. Après multiplication par $e^{-nx}$ et intégration, on obtient pour tout $n$ naturel

$$
\boxed{I_n\leq \int_0^\pi e^{-nx}\,\mathrm dx}
$$

**b.** Pour $n\geq 1$, une primitive de $e^{-nx}$ est $-e^{-nx}/n$. Ainsi,

$$
\int_0^\pi e^{-nx}\,\mathrm dx=\left[-\frac{e^{-nx}}{n}\right]_0^\pi
$$

$$
\boxed{\int_0^\pi e^{-nx}\,\mathrm dx=\frac{1-e^{-n\pi}}{n}}
$$

**c.** Pour $n\geq 1$, la majoration obtenue en a et b donne $I_n\leq 1/n$, car $1-e^{-n\pi}$ est inférieur à 1. Comme $I_n\geq 0$ par Q2 et que $1/n$ tend vers 0, le théorème des gendarmes donne

$$
\boxed{\lim_{n\to+\infty} I_n=0}
$$

### Q4

#### Solution

**a.** Soit $n\geq 1$. On intègre d’abord $\sin x$ et on dérive $e^{-nx}$. L’intégration par parties donne

$$
I_n=\bigl[-e^{-nx}\cos x\bigr]_0^\pi-nJ_n
$$

Le terme entre crochets vaut $1+e^{-n\pi}$. On obtient

$$
\boxed{I_n=1+e^{-n\pi}-nJ_n}
$$

On intègre ensuite $e^{-nx}$ et on dérive $\sin x$. Il vient

$$
I_n=\left[-\frac{e^{-nx}\sin x}{n}\right]_0^\pi+\frac{J_n}{n}
$$

Comme $\sin 0$ et $\sin\pi$ sont nuls, on obtient

$$
\boxed{I_n=\frac1n J_n}
$$

**b.** La seconde relation donne $J_n=nI_n$. En substituant dans la première, puis en regroupant les termes en $I_n$, on obtient

$$
(1+n^2)I_n=1+e^{-n\pi}
$$

Comme $1+n^2$ est non nul, il vient pour $n\geq 1$

$$
\boxed{I_n=\frac{1+e^{-n\pi}}{n^2+1}}
$$

### Q5

#### Solution

La boucle se poursuit tant que la valeur courante de $I_n$ est supérieure ou égale à $0{,}1$. La cinquième ligne est

```python
    while I >= 0.1:
```

La suite décroît et tend vers 0. Le script renvoie le premier rang où le seuil est franchi. On a $I_3=(1+e^{-3\pi})/10$, strictement supérieur à $0{,}1$, puis $I_4\approx 0{,}058824$. **Le premier rang est 4.**

## Bilan

Les exercices 1 et 4 utilisent la monotonie pour justifier un seuil entier. Dans l’exercice 3, le signe de la dérivée seconde sert à la fois à confirmer la conjecture graphique et à trouver le minimum de la dérivée première.
