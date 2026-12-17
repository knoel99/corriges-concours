# Bac général Terminale — Mathématiques (spécialité) — Métropole Antilles-Guyane sujet 2 (2) 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d8bad7c976f1558e75c371329cb9d7eefa7f25e9#diff-1e928b2a8c27712dd791864cb7adf32609ebdae5fce105743d352116f73bef77) |

## Présentation du sujet

Le 12 mai 2022, les candidats disposaient de **4 heures** pour traiter **trois exercices au choix parmi quatre**. Chaque exercice valait 7 points, le total étant ramené sur 20. La calculatrice avec mode examen actif ou sans mémoire était autorisée.

Les quatre exercices du sujet 22-MATJ2ME1 sont corrigés ici. Ils portent sur un test de dépistage, un QCM de fonctions et de suites, la géométrie du cube et deux modèles de trajectoire. Les repères Q1 à Q40 distinguent les sous-questions. Chaque solution reprend la numérotation de l’énoncé. Le rectificatif de l’exercice 3, question 9, est appliqué en Q25.

## Exercice 1 — Probabilités (7 points)

On note $M$ l’événement « le coyote est malade » et $T$ l’événement « le test est positif ».

## Partie A

### Q1
#### Solution

**1.** À chaque embranchement, les probabilités des deux branches se complètent à 1. L’arbre pondéré est le suivant.

```text
Départ
├── 0,70  Malade (M)
│   ├── 0,97  Test positif
│   └── 0,03  Test négatif
└── 0,30  Non malade
    ├── 0,05  Test positif
    └── 0,95  Test négatif
```

### Q2
#### Solution

**2.** Le chemin passant par $M$ puis $T$ donne

$$
\begin{aligned}
P(M\cap T)&=P(M)P_M(T)\\
&=0{,}70\times 0{,}97\\
&=\boxed{0{,}679}.
\end{aligned}
$$

### Q3
#### Solution

**3.** Les événements $M$ et $\overline M$ forment une partition. D’après la formule des probabilités totales,

$$
\begin{aligned}
P(T)&=P(M\cap T)+P(\overline M\cap T)\\
&=0{,}679+0{,}30\times 0{,}05\\
&=\boxed{0{,}694}.
\end{aligned}
$$

### Q4
#### Solution

**4.** La valeur prédictive positive est la probabilité d’être malade sachant que le test est positif.

$$
\begin{aligned}
P_T(M)&=\frac{P(M\cap T)}{P(T)}\\
&=\frac{0{,}679}{0{,}694}\\
&\approx\boxed{0{,}978}.
\end{aligned}
$$

### Q5
#### Solution

**5. a.** La **valeur prédictive négative** est la probabilité que le coyote ne soit pas malade sachant que son test est négatif. On a $P(\overline T)=1-0{,}694$, soit $0{,}306$.

$$
\begin{aligned}
P_{\overline T}(\overline M)&=\frac{P(\overline M\cap\overline T)}{P(\overline T)}\\
&=\frac{0{,}30\times 0{,}95}{0{,}306}\\
&\approx\boxed{0{,}931}.
\end{aligned}
$$

### Q6
#### Solution

**5. b.** **La valeur prédictive positive est supérieure à la valeur prédictive négative.** Dans cette population, environ 97,8 % des coyotes testés positifs sont malades, tandis que 93,1 % des coyotes testés négatifs sont indemnes. Un résultat positif renseigne donc avec plus de certitude sur la présence de la maladie qu’un résultat négatif sur son absence.

## Partie B

### Q7
#### Solution

**1. a.** Le tirage avec remise permet de modéliser les cinq captures par cinq épreuves de Bernoulli indépendantes de même probabilité de succès $p=0{,}694$, le succès étant un test positif. Le nombre $X$ de succès suit la loi

$$\boxed{X\sim\mathcal B(5\,;0{,}694)}.$$

### Q8
#### Solution

**1. b.** Notons $p_k$ la probabilité d’obtenir exactement $k$ tests positifs parmi les cinq. Pour un seul test positif, la loi binomiale donne

$$
\begin{aligned}
p_1&=\binom51 p(1-p)^4\\
&=5\times 0{,}694\times 0{,}306^4\\
&\approx 0{,}030424.
\end{aligned}
$$

La probabilité demandée est donc **0,03 au centième**.

### Q9
#### Solution

**1. c.** Au moins quatre tests positifs correspondent à quatre ou cinq succès. Ces cas sont incompatibles.

$$
\begin{aligned}
p_4+p_5&=\binom54 p^4(1-p)+p^5\\
&=5\times 0{,}694^4\times 0{,}306+0{,}694^5\\
&\approx 0{,}51591.
\end{aligned}
$$

Cette probabilité dépasse $0{,}5$. **L’affirmation est vraie.**

### Q10
#### Solution

**2.** Pour $n$ captures indépendantes, la probabilité de n’obtenir que des tests négatifs est $0{,}306^n$. La probabilité d’au moins un test positif est donc $1-0{,}306^n$. Elle dépasse strictement $0{,}99$ lorsque

$$0{,}306^n<0{,}01.$$

Comme $0{,}306$ est compris strictement entre 0 et 1, ses puissances décroissent. Or

$$
\begin{aligned}
0{,}306^3&=0{,}028652616\\
0{,}306^4&=0{,}008767700496.
\end{aligned}
$$

Il faut donc capturer **au minimum quatre coyotes**.

## Exercice 2 — Fonctions numériques et suites (7 points)

Pour ce QCM, seuls le numéro et la lettre étaient demandés. La courbe fournie pour les trois premières questions est celle de $f'$.

### Q11
#### Solution

**1. Réponse b.** En $-\frac12$, $f'$ passe du signe positif au signe négatif. La fonction $f$ y admet un maximum.

### Q12
#### Solution

**2. Réponse a.** La courbe montre que $f'$ est croissante sur $]\!-\infty\,;-\frac32[$. La fonction $f$ est donc convexe sur cet intervalle.

### Q13
#### Solution

**3. Réponse c.** La fonction $f'$ est dérivable et admet un maximum en $-\frac32$. Sa dérivée s’y annule.

$$\boxed{f''\left(-\frac32\right)=0}$$

### Q14
#### Solution

**4. Réponse b.** Si $(u_n)$ est croissante, alors $u_n\ge u_0$ pour tout entier naturel $n$. Comme $v_n\ge u_n$, la suite $(v_n)$ est minorée par $u_0$.

### Q15
#### Solution

**5. Réponse b.** À partir du rang 1, la suite est croissante et majorée par 1. En effet, $u_{n+1}\le 1/n$ pour tout $n\ge 1$ et $u_1\le u_2$. La suite converge d’après le théorème de convergence monotone appliqué à partir du rang 1.

### Q16
#### Solution

**6. Réponse b.** L’encadrement au rang $n$ donne $u_n<n+1$. Au rang suivant, il donne $n+1<u_{n+1}$. Ainsi $u_n<u_{n+1}$ pour tout entier naturel $n$. La suite est strictement croissante.

## Exercice 3 — Géométrie dans l’espace (7 points)

On prend l’arête du cube pour unité de longueur. Le repère $(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE})$ est alors orthonormé.

### Q17
#### Solution

**1.** Les sommets $E$, $F$ et $G$ se déduisent respectivement des trois premiers sommets de la base par translation verticale d’une unité. On a donc **$E(0\,;0\,;1)$, $F(1\,;0\,;1)$ et $G(1\,;1\,;1)$**.

Les extrémités de $[BC]$ sont $B(1\,;0\,;0)$ et $C(1\,;1\,;0)$. En faisant la moyenne de chaque paire de coordonnées, on obtient **$K(1\,;\frac12\,;0)$**.

### Q18
#### Solution

**2.** Les vecteurs $\overrightarrow{EG}(1\,;1\,;0)$ et $\overrightarrow{EK}(1\,;\frac12\,;-1)$ ne sont pas colinéaires. Avec $\vec n(2\,;-2\,;1)$, on obtient

$$
\begin{aligned}
\vec n\cdot\overrightarrow{EG}&=2-2\\
&=0,\\
\vec n\cdot\overrightarrow{EK}&=2-2\times\tfrac12-1\\
&=0.
\end{aligned}
$$

Ainsi **$\vec n$ est orthogonal au plan $(EGK)$**.

### Q19
#### Solution

**3.** Pour $X(x\,;y\,;z)$, le vecteur $\overrightarrow{EX}$ a pour coordonnées $(x\,;y\,;z-1)$. Le point $X$ appartient au plan si et seulement si $\vec n\cdot\overrightarrow{EX}=0$. On obtient donc l’équation

$$\boxed{2x-2y+z-1=0}.$$

### Q20
#### Solution

**4.** La droite $(d)$ passe par $F(1\,;0\,;1)$ et a pour vecteur directeur $\vec n$. Une représentation paramétrique, pour $t\in\mathbb R$, est

$$
\boxed{
\begin{cases}
x=1+2t\\
y=-2t\\
z=1+t.
\end{cases}
}
$$

### Q21
#### Solution

**5.** Le projeté $L$ est le point d’intersection de $(d)$ et du plan $(EGK)$. En substituant les coordonnées paramétriques dans l’équation du plan, on obtient

$$
\begin{aligned}
2(1+2t)-2(-2t)+(1+t)-1&=0\\
9t+2&=0\\
t&=-\frac29.
\end{aligned}
$$

Le report dans les trois coordonnées donne

$$\boxed{L\left(\frac59\,;\frac49\,;\frac79\right)}.$$

### Q22
#### Solution

**6.** Comme $\overrightarrow{FL}=-\frac29\vec n$ et $\|\vec n\|=\sqrt{4+4+1}$, on a

$$
\begin{aligned}
LF&=\frac29\times 3\\
&=\boxed{\frac23}.
\end{aligned}
$$

### Q23
#### Solution

**7.** Le triangle $EFG$ est rectangle en $F$ et ses deux côtés perpendiculaires ont pour longueur 1. Son aire est donc

$$
\begin{aligned}
\mathcal A(EFG)&=\frac{EF\times FG}{2}\\
&=\boxed{\frac12}.
\end{aligned}
$$

Le point $K$ appartient à la face inférieure, parallèle au plan $(EFG)$ et distante de celui-ci d’une unité. La hauteur relative à cette base vaut donc 1.

$$
\begin{aligned}
V(EFGK)&=\frac13\times\frac12\times 1\\
&=\boxed{\frac16}.
\end{aligned}
$$

### Q24
#### Solution

**8.** En prenant $EGK$ pour base du même tétraèdre, la hauteur associée est $LF$. Il vient

$$
\begin{aligned}
\mathcal A(EGK)&=\frac{3V(EFGK)}{LF}\\
&=\frac{3\times\frac16}{\frac23}\\
&=\boxed{\frac34}.
\end{aligned}
$$

### Q25
#### Solution

**9.** Selon le rectificatif, $P$ est le milieu de $[EG]$. Le milieu de $[EK]$ est $M$. Celui de $[GK]$ est $N$.

D’après le théorème des milieux, les côtés du triangle $PMN$ mesurent la moitié des côtés correspondants de $EGK$. L’aire de $PMN$ vaut donc le quart de celle de $EGK$, soit $\frac{3}{16}$.

Les deux bases sont dans le même plan et le sommet $F$ est commun. La hauteur vaut donc encore $LF$.

$$
\begin{aligned}
V(FPMN)&=\frac13\times\frac{3}{16}\times\frac23\\
&=\boxed{\frac1{24}}.
\end{aligned}
$$

## Exercice 4 — Fonctions numériques, fonction exponentielle (7 points)

Sur $[0\,;+\infty[$, les fonctions étudiées sont données par

$$
\begin{aligned}
f(x)&=0{,}06(-x^2+13{,}7x)\\
g(x)&=(-0{,}15x+2{,}2)\mathrm e^{0{,}2x}-2{,}2.
\end{aligned}
$$

## Partie A — Études de deux fonctions

### Q26
#### Solution

**1. a.** Le terme de plus haut degré de $f$ est $-0{,}06x^2$. Il détermine la limite du polynôme à l’infini.

$$\boxed{\lim_{x\to+\infty}f(x)=-\infty}$$

### Q27
#### Solution

**1. b.** Par dérivation,

$$
\begin{aligned}
f'(x)&=0{,}06(-2x+13{,}7)\\
&=0{,}12(6{,}85-x).
\end{aligned}
$$

Cette dérivée est positive avant $6{,}85$, nulle en $6{,}85$ et négative après. Ainsi **$f$ croît strictement sur $[0\,;6{,}85]$ puis décroît strictement sur $[6{,}85\,;+\infty[$**.

### Q28
#### Solution

**1. c.** L’écriture $f(x)=0{,}06x(13{,}7-x)$ donne, par la règle du produit nul, les deux solutions

$$\boxed{S=\{0\,;13{,}7\}}.$$

### Q29
#### Solution

**2. a.** Quand $x$ tend vers $+\infty$, le facteur $-0{,}15x+2{,}2$ tend vers $-\infty$ et l’exponentielle vers $+\infty$. La soustraction de la constante ne change pas la limite du produit.

$$\boxed{\lim_{x\to+\infty}g(x)=-\infty}$$

### Q30
#### Solution

**2. b.** En dérivant le produit, on trouve

$$
\begin{aligned}
g'(x)&=-0{,}15\mathrm e^{0{,}2x}+0{,}2(-0{,}15x+2{,}2)\mathrm e^{0{,}2x}\\
&=\boxed{(-0{,}03x+0{,}29)\mathrm e^{0{,}2x}}.
\end{aligned}
$$

### Q31
#### Solution

**2. c.** L’exponentielle est strictement positive. La dérivée a le signe de $0{,}29-0{,}03x$, qui s’annule en $\frac{29}{3}$. De plus, $g(0)=0$.

$$
\begin{array}{c|ccccc}
x & 0 & & \frac{29}{3} & & +\infty\\
\hline
g'(x) & + & + & 0 & - & \\
\hline
g(x) & 0 & \nearrow & g\left(\frac{29}{3}\right) & \searrow & -\infty
\end{array}
$$

La fonction $g$ est strictement croissante puis strictement décroissante. Son maximum est

$$
\begin{aligned}
g\left(\frac{29}{3}\right)&=0{,}75\mathrm e^{29/15}-2{,}2\\
&\approx\boxed{2{,}98}.
\end{aligned}
$$

### Q32
#### Solution

**2. d.** Comme $g(0)=0$ et que $g$ est strictement croissante jusqu’à son maximum, elle est strictement positive sur $]0\,;\frac{29}{3}]$.

Sur $[\frac{29}{3}\,;+\infty[$, elle est continue, strictement décroissante et tend vers $-\infty$. Il existe donc un réel $b>\frac{29}{3}$ tel que $g(b)<0$.

Comme $g(\frac{29}{3})>0$, le théorème des valeurs intermédiaires appliqué sur $[\frac{29}{3}\,;b]$ assure l’existence d’une racine $\alpha$. La stricte décroissance sur $[\frac{29}{3}\,;+\infty[$ assure son unicité.

À la calculatrice,

$$
\begin{aligned}
g(13{,}724)&\approx 0{,}000396\\
g(13{,}725)&\approx -0{,}001498.
\end{aligned}
$$

La racine est strictement comprise entre $13{,}724$ et $13{,}725$. Au centième,

$$\boxed{\alpha\approx 13{,}72}.$$

## Partie B — Trajectoires d’une balle de golf

Les deux axes sont gradués en dizaines de yards. On retient l’abscisse d’atterrissage $13{,}7$ pour les deux modèles, comme le prévoit l’énoncé.

### Q33
#### Solution

**1. a. Première modélisation.** Le maximum de $f$ est atteint en $6{,}85$. La hauteur en yards vaut

$$
\begin{aligned}
H_f&=10f(6{,}85)\\
&=10\times 0{,}06\times 6{,}85^2\\
&=\boxed{28{,}1535\ \text{yards}}.
\end{aligned}
$$

### Q34
#### Solution

**1. b.** D’après la dérivée calculée en partie A,

$$
\begin{aligned}
f'(0)&=0{,}06\times 13{,}7\\
&=\boxed{0{,}822}.
\end{aligned}
$$

### Q35
#### Solution

**1. c.** La tangente de l’angle de décollage vaut $f'(0)$, soit $0{,}822$. Le tableau du sujet donne $39{,}42^\circ$, soit **$39{,}4^\circ$ au dixième**.

### Q36
#### Solution

**1. d.** La parabole $\mathcal C_f$ admet pour **axe de symétrie la droite $x=6{,}85$**. Cette symétrie échange les deux points au sol et leurs tangentes. Les angles aigus formés avec l’horizontale sont donc égaux.

$$\boxed{a_f=d_f}$$

### Q37
#### Solution

**2. a. Seconde modélisation.** L’abscisse $\frac{29}{3}$ du maximum appartient à l’intervalle de vol. La hauteur maximale en yards est

$$
\begin{aligned}
H_g&=10g\left(\frac{29}{3}\right)\\
&=10\left(0{,}75\mathrm e^{29/15}-2{,}2\right)\\
&\approx\boxed{29{,}84\ \text{yards}}.
\end{aligned}
$$

### Q38
#### Solution

**2. b.** La tangente de l’angle de décollage vaut $g'(0)$, soit $0{,}29$. Le tableau du sujet donne $16{,}17^\circ$, soit **$16{,}2^\circ$ au dixième**.

### Q39
#### Solution

**2. c.** La tangente de l’angle d’atterrissage est l’opposé de la pente à l’arrivée. Avec la dérivée de la partie A,

$$
\begin{aligned}
\tan(a_g)&=-g'(13{,}7)\\
&=0{,}121\mathrm e^{2{,}74}.
\end{aligned}
$$

Avec la touche de tangente inverse de la calculatrice en mode degrés, on trouve $a_g\approx 61{,}91^\circ$, soit **$62^\circ$ à l’unité près**.

## Partie C — Interrogation des modèles

### Q40
#### Solution

**Question unique.** Les résultats des deux modèles se comparent aux moyennes observées de la façon suivante.

$$
\begin{array}{l|r|r|r}
\text{Grandeur} & \text{Moyenne} & f & g\\
\hline
\text{Décollage} & 24^\circ & 39{,}4^\circ & 16{,}2^\circ\\
\text{Hauteur (yards)} & 32 & 28{,}15 & 29{,}84\\
\text{Atterrissage} & 52^\circ & 39{,}4^\circ & 61{,}9^\circ\\
\text{Portée (yards)} & 137 & 137 & 137
\end{array}
$$

Pour la même portée retenue, les deux angles et la hauteur maximale donnés par $g$ sont chacun plus proches des observations. De plus, comme chez les professionnels, l’angle d’atterrissage dépasse l’angle de décollage. **Le second modèle, celui de $g$, semble le plus adapté.**

## Bilan

- **Exercice 1.** Les valeurs prédictives valent environ $0{,}978$ et $0{,}931$. Quatre captures suffisent pour dépasser 99 % de chances d’obtenir au moins un test positif.
- **Exercice 2.** Dans l’ordre, les réponses sont **b, a, c, b, b, b**.
- **Exercice 3.** L’aire de $EGK$ est $\frac34$ et le volume de $FPMN$ est $\frac1{24}$ en unités du cube.
- **Exercice 4.** À la portée de 137 yards retenue, le modèle exponentiel décrit mieux la hauteur du vol et les deux angles.
