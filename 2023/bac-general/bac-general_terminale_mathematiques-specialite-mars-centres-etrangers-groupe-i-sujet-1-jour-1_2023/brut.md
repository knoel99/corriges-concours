# Bac général Terminale — Mathématiques (spécialité) (mars) — Centres étrangers groupe I sujet 1, jour 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7b1db9a3407af68d97efe7807d0925c8e73015e3#diff-3b97c6e5a4e33f4462991d408e4cac9bc500eae417f720d4cac8257ff0784110) |

## Présentation du sujet

Cette épreuve de quatre heures comprend un QCM (5 points), un exercice de probabilités sur l’état de trottinettes (6 points), un exercice de géométrie dans l’espace (6 points) et une étude de fonction exponentielle (3 points).

## Exercice 1 — QCM

### Q1

#### Solution

**Réponse c).** Dans le quotient $\dfrac{1+2^n}{3+5^n}$, on divise le numérateur et le dénominateur par $5^n$.

$$u_n=\frac{(1/5)^n+(2/5)^n}{3(1/5)^n+1}$$

Les deux puissances tendent vers zéro. Le numérateur tend donc vers zéro et le dénominateur vers un.

$$\boxed{\lim_{n\to+\infty}u_n=0}$$

### Q2

#### Solution

**Réponse b).** Pour $x>0$, la dérivée du produit $x^2\ln x$ est

$$f'(x)=2x\ln x+x^2\frac{1}{x}$$

On obtient donc

$$\boxed{f'(x)=x(2\ln x+1)}$$

### Q3

#### Solution

**Réponse a).** Le tableau donne $h(x)\leq 0$ pour $x\leq 1$. Comme $H'=h$, la fonction $H$ est décroissante sur $]-\infty\,;\,1]$.

Pour $x\leq 0$, on en déduit $H(x)\geq H(0)$. Or $H(0)=0$. **Ainsi, $H$ est positive sur $]-\infty\,;\,0]$.**

### Q4

#### Solution

**Réponse attendue d).** À chaque passage, le milieu $m$ est recalculé. Si $f(m)<0$, la stricte croissance donne $m<\alpha$. On conserve donc la moitié $[m\,;\,b]$. Sinon, $\alpha\leq m$ et on conserve $[a\,;\,m]$.

L’intervalle garde ainsi $\alpha$ et sa largeur est divisée par deux. Si la boucle s’exécute, le dernier milieu est une extrémité de l’intervalle final, de largeur inférieure à $0{,}001$. Il approche donc $\alpha$ à la précision demandée.

Si l’intervalle initial a déjà une largeur inférieure à $0{,}001$, le code de d) atteint `return m` avant d’avoir défini `m`. Renvoyer le milieu de l’intervalle final avec `return (a + b) / 2` couvre aussi ce cas.

### Q5

#### Solution

**Réponse d).** Les tirages sont indépendants. À chaque tirage, la probabilité d’obtenir une boule verte est $3/10$. Parmi les trois positions, on en choisit deux pour les boules vertes. La probabilité d’une boule bleue à la position restante est $7/10$. La probabilité cherchée est

$$p=\binom{3}{2}\left(\frac{3}{10}\right)^2\frac{7}{10}$$

$$\boxed{p=0{,}189}$$

## Exercice 2 — Partie A

### Q1

#### Solution

La trottinette est en bon état lors de sa mise en service. D’après la probabilité de rester en bon état d’un lundi au suivant,

$$\boxed{p_1=0{,}9}$$

Par la formule des probabilités totales, selon l’état après la première semaine,

$$p_2=p_1\times 0{,}9+(1-p_1)\times 0{,}4$$

$$\boxed{p_2=0{,}85}$$

### Q2

#### Solution

L’arbre pondéré complété est le suivant.

```text
Départ
├── p_n → B_n
│   ├── 0,9 → B_{n+1}
│   └── 0,1 → non B_{n+1}
└── 1 − p_n → non B_n
    ├── 0,4 → B_{n+1}
    └── 0,6 → non B_{n+1}
```

### Q3

#### Solution

Les deux chemins qui aboutissent à $B_{n+1}$ passent par $B_n$ ou par $\overline{B_n}$. En additionnant leurs probabilités, on obtient

$$p_{n+1}=0{,}9p_n+0{,}4(1-p_n)$$

$$\boxed{p_{n+1}=0{,}5p_n+0{,}4}$$

Pour $n=0$, le second chemin a une probabilité nulle et on retrouve $p_1=0{,}9$.

### Q4.a

#### Solution

On a $p_0=1$, donc $p_0\geq 0{,}8$. Supposons $p_n\geq 0{,}8$ pour un entier naturel $n$. La relation de récurrence donne

$$p_{n+1}-0{,}8=0{,}5(p_n-0{,}8)$$

Le membre de droite est positif ou nul. Ainsi $p_{n+1}\geq 0{,}8$. Par récurrence, **$p_n\geq 0{,}8$ pour tout entier naturel $n$.**

### Q4.b

#### Solution

**Selon le modèle, à chaque contrôle du lundi, une trottinette du parc a au moins 80 % de chances d’être en bon état, quel que soit le nombre de semaines écoulées depuis sa mise en service.**

### Q5.a

#### Solution

Pour tout entier naturel $n$, la relation de la question 4.a donne

$$u_{n+1}=0{,}5(p_n-0{,}8)$$

$$u_{n+1}=0{,}5u_n$$

On a aussi $u_0=1-0{,}8$. **La suite $(u_n)$ est géométrique de premier terme $0{,}2$ et de raison $0{,}5$.**

### Q5.b

#### Solution

L’expression du terme général de la suite géométrique donne

$$\boxed{u_n=0{,}2(0{,}5)^n}$$

Comme $p_n=u_n+0{,}8$, on obtient

$$\boxed{p_n=0{,}8+0{,}2(0{,}5)^n}$$

### Q5.c

#### Solution

La puissance $(0{,}5)^n$ tend vers zéro quand $n$ tend vers l’infini, puisque la raison $0{,}5$ est comprise strictement entre zéro et un.

$$\boxed{\lim_{n\to+\infty}p_n=0{,}8}$$

## Exercice 2 — Partie B

### Q1

#### Solution

Le prélèvement, assimilé à un tirage avec remise, correspond à 15 épreuves de Bernoulli indépendantes. Dans chacune, le succès « la trottinette est en bon état » a pour probabilité $0{,}8$. Comme $X$ compte les succès, **$X$ suit la loi binomiale de paramètres $15$ et $0{,}8$.**

### Q2

#### Solution

Il faut obtenir 15 succès sur les 15 tirages indépendants.

$$P(X=15)=(0{,}8)^{15}$$

$$\boxed{P(X=15)\approx 0{,}03518}$$

### Q3

#### Solution

Soit $A$ l’événement « au moins 10 trottinettes sont en bon état ». On additionne les probabilités correspondant aux valeurs de $X$ de 10 à 15.

$$P(A)=\sum_{k=10}^{15}\binom{15}{k}(0{,}8)^k(0{,}2)^{15-k}$$

$$\boxed{P(X\geq 10)\approx 0{,}93895}$$

### Q4

#### Solution

**Si l’on répète le prélèvement d’un lot de 15 trottinettes dans les conditions du modèle, on obtient en moyenne 12 trottinettes en bon état par lot.**

## Exercice 3

### Q1

#### Solution

Le repère donne $B(4\,;\,0\,;\,0)$ et $E(0\,;\,0\,;\,8)$. La relation $\overrightarrow{BF}=\tfrac12\overrightarrow{AE}$ donne $F(4\,;\,0\,;\,4)$.

En faisant les moyennes des coordonnées des extrémités de chaque segment, on obtient **$I(2\,;\,0\,;\,6)$** pour $[EF]$ et **$J(0\,;\,0\,;\,4)$** pour $[AE]$.

### Q2.a

#### Solution

Dans le prisme, $\overrightarrow{FG}=\overrightarrow{AD}$. Comme $\overrightarrow{AD}=4\vec{\jmath}$, on a $G(4\,;\,4\,;\,4)$. On calcule

$$\overrightarrow{IG}=\begin{pmatrix}2\\4\\-2\end{pmatrix}$$

$$\overrightarrow{IJ}=\begin{pmatrix}-2\\0\\-2\end{pmatrix}$$

Ces vecteurs sont non colinéaires, car seul $\overrightarrow{IJ}$ a une deuxième coordonnée nulle et il est non nul. Avec le vecteur $\vec n$ de l’énoncé, on trouve

$$\vec n\cdot\overrightarrow{IG}=-2+4-2$$

$$\vec n\cdot\overrightarrow{IJ}=2-2$$

Ces deux produits scalaires sont nuls. **Le vecteur non nul $\vec n$ est normal au plan $(IGJ)$.**

### Q2.b

#### Solution

Une équation cartésienne du plan s’écrit $-x+y+z+c=0$ puisque $\vec n$ est un vecteur normal. En y substituant les coordonnées de $J$, on obtient $4+c=0$. Une équation de $(IGJ)$ est donc

$$\boxed{-x+y+z-4=0}$$

### Q3

#### Solution

La relation $\overrightarrow{EH}=\overrightarrow{AD}$ donne $H(0\,;\,4\,;\,8)$. La droite $d$ qui passe par $H$ a pour vecteur directeur $\vec n$. Une représentation paramétrique de $d$ est

$$
\boxed{
\begin{cases}
x=-s\\
y=4+s\\
z=8+s
\end{cases}
}
$$

Le paramètre $s$ parcourt $\mathbb R$.

### Q4

#### Solution

Le projeté $L$ est l’intersection de $d$ et du plan $(IGJ)$. En substituant les coordonnées d’un point de $d$ dans l’équation du plan,

$$-(-s)+(4+s)+(8+s)-4=0$$

$$3s+8=0$$

$$s=-\frac83$$

On obtient **$L\left(\dfrac83\,;\,\dfrac43\,;\,\dfrac{16}3\right)$** en remplaçant $s$ dans les trois coordonnées.

### Q5

#### Solution

La distance cherchée est $HL$. D’après le paramètre obtenu pour $L$, le vecteur $\overrightarrow{HL}$ vaut $-\tfrac83\vec n$. Sa norme, dans le repère orthonormé, est

$$HL=\frac83\sqrt{(-1)^2+1^2+1^2}$$

$$\boxed{HL=\frac{8\sqrt3}{3}}$$

La distance est exprimée en unités de longueur.

### Q6

#### Solution

Les vecteurs $\overrightarrow{IG}$ et $\overrightarrow{IJ}$ sont non nuls et leur produit scalaire vaut

$$\overrightarrow{IG}\cdot\overrightarrow{IJ}=2(-2)+4\cdot 0+(-2)(-2)$$

Ce produit scalaire est nul. **Le triangle $IGJ$ est rectangle en $I$.**

### Q7

#### Solution

Les côtés de l’angle droit ont pour longueurs

$$IG=\sqrt{2^2+4^2+(-2)^2}$$

$$IJ=\sqrt{(-2)^2+0^2+(-2)^2}$$

On trouve $IG=2\sqrt6$ et $IJ=2\sqrt2$. L’aire de la base $IGJ$ est donc

$$\mathcal A_{IGJ}=\frac{(2\sqrt6)(2\sqrt2)}{2}$$

$$\mathcal A_{IGJ}=4\sqrt3$$

La hauteur issue de $H$ est $HL$. Le volume vaut

$$V=\frac13(4\sqrt3)\frac{8\sqrt3}{3}$$

$$\boxed{V=\frac{32}{3}\ \text{unités de volume}}$$

## Exercice 4

### Q1

#### Solution

**Affirmation 1 fausse.** On pose $g(t)=-0{,}5t^2+t+2$. Comme $g'(t)=1-t$, la dérivée de $f(t)=\mathrm{e}^3-\mathrm{e}^{g(t)}$ est

$$f'(t)=(t-1)\mathrm{e}^{g(t)}$$

Le facteur exponentiel est strictement positif. La population **décroît strictement pendant la première heure**, puis croît strictement pour $t\geq 1$.

### Q2

#### Solution

**Affirmation 2 fausse.** Le polynôme $g(t)=-0{,}5t^2+t+2$ tend vers $-\infty$ quand $t$ tend vers $+\infty$. Ainsi, $\mathrm{e}^{g(t)}$ tend vers zéro et

$$\lim_{t\to+\infty} f(t)=\mathrm{e}^{3}$$

En outre, $f(t)<\mathrm{e}^{3}$ à tout instant. Comme $\mathrm{e}^{3}\approx 20{,}086$ en milliers, **la population reste inférieure à $21\,000$ bactéries.**

### Q3

#### Solution

**Affirmation 3 vraie.** On cherche les solutions de $f(t)=10$ puisque $f$ est exprimée en milliers. On calcule

$$f(0)=\mathrm{e}^{3}-\mathrm{e}^{2}$$

$$f(1)=\mathrm{e}^{3}-\mathrm{e}^{5/2}$$

$$f(2)=\mathrm{e}^{3}-\mathrm{e}^{2}$$

Les valeurs $f(0)$ et $f(2)$ sont proches de $12{,}70$. La valeur $f(1)$ est proche de $7{,}90$.

Comme $f$ est continue, le théorème des valeurs intermédiaires donne une solution dans $]0\,;\,1[$ et une dans $]1\,;\,2[$.

La stricte décroissance sur $[0\,;\,1]$ assure l’unicité sur cet intervalle. La stricte croissance sur tout $[1\,;\,+\infty[$ assure l’unicité sur le reste du domaine. **L’effectif vaut donc $10\,000$ à exactement deux reprises.**

## Bilan

L’arbre de transition conduit à une suite dont l’écart à $0{,}8$ est géométrique. Le lot de 15 relève d’un modèle binomial indépendant de cette étude. Dans le prisme, le projeté orthogonal fournit la hauteur du tétraèdre. Dans le dernier exercice, les deux branches de variations permettent de compter exactement les passages par un seuil.
