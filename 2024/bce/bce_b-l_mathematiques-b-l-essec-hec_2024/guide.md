# BCE B/L — Mathématiques B/L (ESSEC-HEC) 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/76e0ac237953e899b3845f542af2fab9033a31fa#diff-fba89a6bd1df9e0c113557aabc52af5a8a8a85ef6817088752f6c534e7517528) |

## Présentation du sujet

Épreuve de Mathématiques B/L (ESSEC-HEC) du concours BCE, filière littéraire B/L (programme ENS B/L), session 2024. Les quatre exercices portent sur les variables aléatoires à densité, la somme d’une série d’intégrales, l’ordre stochastique et les matrices antidiagonales.

Le sujet comporte **69 questions et sous-questions** en quatre heures, sans calculatrice. Les premières questions de chaque exercice donnent des résultats utiles pour la suite. Dans l’exercice 2, le plus long, conserver les deux expressions de l’intégrale $I_n$ à portée de main. Dans l’exercice 4, garder du temps pour construire la base demandée en fin de sujet.

Deux points demandent une attention particulière. Dans l’exercice 1, déterminer le sens de variation de la transformation avant de traduire l’événement étudié. Dans l’exercice 3, écrire les sommes jusqu’à un rang fini pour conserver les termes de bord.

## Exercice 1 — Partie A

La symétrie de la densité permet de ramener les calculs à des intégrales sur la demi-droite positive.

### Q1

> [!INDICATION]
> Écrire les deux expressions de $f$ à l’aide de la valeur absolue et de l’exponentielle.

> [!INDICATION]
> Relier l’intégrale d’une fonction paire sur la droite à celle sur la demi-droite positive.

#### Solution

Posons $c=\ln 5>0$. Pour $x>0$, on a $5^{-x}=e^{-cx}$. Pour $x\le 0$, on a $5^x=e^{cx}$.

On obtient donc $f(x)=a e^{-c|x|}$ sur toute la droite. La fonction est paire et son intégrale vaut $1$. Ainsi

$$
\begin{aligned}
1&=2a\int_0^{+\infty}e^{-cx}\,dx\\
 &=2a\left[-\frac{e^{-cx}}{c}\right]_0^{+\infty}\\
 &=\frac{2a}{c}.
\end{aligned}
$$

On en déduit la valeur positive de $a$.

$$
\boxed{a=\frac{\ln 5}{2}}.
$$

### Q2

> [!INDICATION]
> Pour chaque signe de $x$, choisir entre $\mathbb{P}(X\le x)$ et $\mathbb{P}(X>x)$ de façon à intégrer une seule expression de $f$.

#### Solution

Pour $x\le 0$, tout l’intervalle d’intégration est à gauche de zéro. On trouve

$$
\begin{aligned}
F_X(x)&=\int_{-\infty}^x \frac c2 e^{ct}\,dt\\
&=\frac{e^{cx}}{2}.
\end{aligned}
$$

Pour $x>0$, on passe à l’événement complémentaire.

$$
\begin{aligned}
1-F_X(x)&=\int_x^{+\infty} \frac c2 e^{-ct}\,dt\\
&=\frac{e^{-cx}}2.
\end{aligned}
$$

On revient à la base $5$ pour écrire

$$
\boxed{F_X(x)=
\begin{cases}
\dfrac{5^x}{2} & \text{si } x\le 0,\\[4pt]
1-\dfrac{5^{-x}}{2} & \text{si } x>0.
\end{cases}}
$$

Les deux expressions se raccordent en $0$ à la valeur $1/2$, comme le prévoit la symétrie.

### Q3

> [!INDICATION]
> La formule du moment d’ordre deux permet de travailler directement avec la densité de $X$.

> [!INDICATION]
> Sur un segment $[0,T]$, intégrer deux fois par parties en dérivant chaque fois le facteur polynomial.

#### Solution

L’existence de l’espérance demandée se ramène à la convergence de l’intégrale de $x^2f(x)$ sur $\mathbb{R}$. Cet intégrande est pair et positif ou nul. Pour $T>0$, on obtient

$$
\begin{aligned}
\int_{-T}^T x^2f(x)\,dx
&=c\int_0^T x^2 e^{-cx}\,dx\\
&=-T^2 e^{-cT}+2\int_0^T xe^{-cx}\,dx\\
&=-T^2e^{-cT}-\frac{2T}{c}e^{-cT}
  +\frac{2}{c^2}(1-e^{-cT}).
\end{aligned}
$$

Puisque $c>0$, chaque produit de l’exponentielle $e^{-cT}$ par une puissance de $T$ tend vers zéro. Chacune des deux demi-droites apporte donc une intégrale finie. La formule du moment d’ordre deux donne

$$
\boxed{\mathbb{E}(X^2)=\frac{2}{(\ln 5)^2}}.
$$

> [!METHODE]
> Pour une intégrale impropre, effectuer les intégrations par parties sur un segment permet de vérifier séparément la limite de chaque terme de bord.

## Exercice 1 — Partie B

Après avoir déterminé la loi de $Z$, on étudie comment la transformation $z\mapsto z+1/z$ agit sur les événements qui définissent une fonction de répartition.

### Q1

> [!INDICATION]
> Sur l’intervalle où $g$ peut être non nulle, reconnaître la dérivée d’une fonction inverse.

#### Solution

L’intégrale sur $\mathbb{R}$ se réduit à celle sur $[0,1]$. La valeur en $0$ ne change pas l’intégrale. On a donc

$$
\begin{aligned}
1&=\lambda\int_0^1\frac{dt}{(2+t)^2}\\
 &=\lambda\left[-\frac{1}{2+t}\right]_0^1\\
 &=\lambda\left(\frac12-\frac13\right).
\end{aligned}
$$

Il vient $\boxed{\lambda=6}$.

### Q2

> [!INDICATION]
> Faire varier la borne supérieure dans le calcul précédent, puis examiner ce qui se passe de part et d’autre de l’intervalle $]0,1]$.

#### Solution

Pour $0<x\le 1$, on a

$$
\begin{aligned}
F_Z(x)&=\int_0^x\frac{6}{(2+t)^2}\,dt\\
&=3-\frac{6}{2+x}\\
&=\frac{3x}{2+x}.
\end{aligned}
$$

La densité s’annule à gauche de $0$ et à droite de $1$. La fonction de répartition est donc constante sur chacun de ces intervalles. On obtient la formule suivante.

$$
\boxed{F_Z(x)=
\begin{cases}
0 & \text{si } x\le 0,\\
\dfrac{3x}{2+x} & \text{si } 0<x\le 1,\\
1 & \text{si } x>1.
\end{cases}}
$$

### Q3

> [!INDICATION]
> Étudier les variations de $\varphi(z)=z+1/z$ sur l’ensemble exact des valeurs de $Z$. Distinguer les bornes atteintes de celles qui ne le sont pas.

#### Solution

Posons $\varphi(z)=z+1/z$ sur $]0,1]$. L’hypothèse sur $Z(\Omega)$ donne $Y(\Omega)=\varphi(]0,1])$. Sur $]0,1[$, la dérivée

$$
\varphi'(z)=1-\frac{1}{z^2}
$$

est strictement négative. La fonction $\varphi$ est continue et strictement décroissante sur $]0,1]$. Elle tend vers $+\infty$ en $0$ à droite et atteint son minimum en $1$, où elle vaut $2$. Le théorème des valeurs intermédiaires donne

$$
\boxed{Y(\Omega)=[2,+\infty[}.
$$

> [!PIEGE]
> Une densité seule ne précise pas toutes les valeurs effectivement prises par une variable. Ici, l’hypothèse de la question 3 garantit que $Z$ atteint $1$, bien que $\mathbb{P}(Z=1)=0$.

### Q4

> [!INDICATION]
> Pour $y$ dans l’image de $\varphi$, résoudre $\varphi(z)=y$ en conservant la racine qui appartient à $]0,1]$.

> [!INDICATION]
> Pour traduire l’inégalité $\varphi(Z)\le y$, tenir compte du sens de variation de $\varphi$.

#### Solution

Si $y<2$, l’événement $\{Y\le y\}$ est impossible. Pour $y\ge 2$, l’équation cherchée équivaut à $z^2-yz+1=0$. Son discriminant est $y^2-4$.

Les deux racines sont positives et leur produit vaut $1$. La plus petite appartient donc à $]0,1]$, et les deux coïncident lorsque $y=2$. Notons

$$
r(y)=\frac{y-\sqrt{y^2-4}}{2}.
$$

La stricte décroissance de $\varphi$ donne $\{Y\le y\}=\{Z\ge r(y)\}$. Comme $Z$ est à densité, l’égalité $Z=r(y)$ a une probabilité nulle. Ainsi

$$
\begin{aligned}
F_Y(y)&=1-F_Z(r(y))\\
&=1-\frac{3r(y)}{2+r(y)}.
\end{aligned}
$$

En réduisant au même dénominateur, on obtient

$$
\boxed{F_Y(y)=
\begin{cases}
0 & \text{si } y<2,\\
\dfrac{2(1-r(y))}{2+r(y)} & \text{si } y\ge 2.
\end{cases}}
$$

### Q5

> [!INDICATION]
> Vérifier la continuité de $F_Y$ au raccord, puis dériver sur chacun des deux intervalles ouverts.

> [!INDICATION]
> Pour $y>2$, conserver la forme composée $1-F_Z(r(y))$. Pour vérifier l’intégrale de la dérivée, partir d’une borne strictement supérieure à $2$.

#### Solution

On a $r(2)=1$, donc $F_Y(2)=0$. La formule de la question 4 donne aussi une limite nulle à droite de $2$. À gauche de $2$, la fonction est identiquement nulle. Elle est donc continue sur $\mathbb{R}$.

Pour $y>2$, la racine $r(y)$ appartient à $]0,1[$ et

$$
\begin{aligned}
r'(y)&=\frac12\left(1-\frac{y}{\sqrt{y^2-4}}\right)\\
&=-\frac{r(y)}{\sqrt{y^2-4}}.
\end{aligned}
$$

La dérivée de $F_Y$ vaut alors $-g(r(y))r'(y)$. On pose

$$
\boxed{f_Y(y)=
\begin{cases}
\dfrac{6r(y)}{(2+r(y))^2\sqrt{y^2-4}} & \text{si } y>2,\\[4pt]
0 & \text{si } y\le 2.
\end{cases}}
$$

Cette fonction est positive ou nulle. Pour $2<b<y$, elle est continue sur $[b,y]$, d’où

$$
\int_b^y f_Y(t)\,dt=F_Y(y)-F_Y(b).
$$

Quand $b$ tend vers $2$ par valeurs supérieures, $F_Y(b)$ tend vers zéro. L’intégrale impropre converge donc et vaut $F_Y(y)$.

Lorsque $y$ tend vers $+\infty$, cette quantité tend vers $1$. Ainsi **$Y$ admet $f_Y$ pour densité**.

> [!PIEGE]
> La densité tend vers $+\infty$ à droite de $2$. Cette singularité est intégrable et la valeur choisie au point $2$ ne change aucune probabilité.

## Exercice 2 — Partie A

Pour calculer $u_n$, on cherche à remplacer le produit trigonométrique par une somme de sinus. Les intégrales $I_n$ permettront ensuite de simplifier la somme des coefficients.

### Q1 (a)

> [!INDICATION]
> Appliquer les formules d’addition à deux angles égaux.

#### Solution

Les formules d’addition du cosinus et du sinus, appliquées à $x+x$, donnent

$$
\boxed{\begin{aligned}
\cos(2x)&=\cos^2 x-\sin^2 x,\\
\sin(2x)&=2\sin x\cos x.
\end{aligned}}
$$

### Q1 (b)

> [!INDICATION]
> Remplacer le produit trigonométrique par un seul sinus, puis intégrer par parties en dérivant le facteur $x$.

#### Solution

On utilise 1 (a), puis une intégration par parties pour obtenir

$$
\begin{aligned}
u_1&=\frac12\int_0^{\pi/2}x\sin(2x)\,dx\\
&=\left[-\frac{x\cos(2x)}4+\frac{\sin(2x)}8\right]_0^{\pi/2}.
\end{aligned}
$$

Comme $\cos\pi=-1$ et $\sin\pi=0$, on obtient

$$
\boxed{u_1=\frac{\pi}{8}}.
$$

### Q2 (a)

> [!INDICATION]
> Développer le numérateur pour $t\ne0$. Vérifier séparément le point de la courbe situé sur l’axe des ordonnées.

#### Solution

Pour $t\ne0$, on simplifie $(2t-t^2)/t$. La valeur imposée $f_2(0)=2$ vérifie la même formule. Dans un repère orthonormé, le graphe est **la droite passant par $(0,2)$ et $(2,0)$**.

$$
\boxed{y=2-t}
$$

```text
                 y
\              ↑
   \           │
     ●       3 ┼
        \      │
          \    │
             \ │
             2 ●
               │  \
               │    \
               │       \
             1 ┼         ●
               │            \
               │              \
               │                 \
─────┼─────────┼─────────┼─────────●─────────┼──────→ t
    -1        0│         1         2  \      3
               │                        \
               │                           \
            -1 ┼                             ●
               │                                \
               │                                  \
```

### Q2 (b)

> [!INDICATION]
> Écrire le trinôme sous forme canonique pour placer le sommet. Choisir ensuite deux couples de points symétriques.

#### Solution

Après développement et simplification pour $t\ne0$, on trouve $t^2-3t+3$, qui vaut bien $3$ en zéro. Ainsi

$$
\boxed{y=\left(t-\frac32\right)^2+\frac34}.
$$

Dans le même repère orthonormé, c’est **la parabole de sommet $(3/2,3/4)$ et d’axe $t=3/2$**, ouverte vers le haut. Elle passe par $(0,3)$ et $(3,3)$, ainsi que par les points $(1,1)$ et $(2,1)$.

```text
                 y
           \   ↑                                 /
           \   │                                 /
            \  ┼ 4                              /
             \ │                               /
             \ │                               /
              \│                              /
               ● 3                           ●
               │\                           /
               │ \                         /
               │  \                       /
             2 ┼   \                     /
               │    \                   /
               │     \                 /
               │       \             /
             1 ┼         ●         ●
               │          -───●───-
               │
               │
─────┼─────────┼─────────┼─────────┼─────────┼──────→ t
    -1        0│         1         2         3
               │
```

> [!PIEGE]
> Dans les deux tracés, le point d’abscisse nulle appartient à la courbe. L’omettre fausserait l’étude de la continuité en zéro.

### Q2 (c)

> [!INDICATION]
> Identifier une somme géométrique en écrivant $t=1-(1-t)$ au dénominateur.

#### Solution

Si $t\ne0$, la somme géométrique de raison $1-t$ donne

$$
f_n(t)=\sum_{j=0}^{n-1}(1-t)^j.
$$

Pour $t=0$, les $n$ termes valent tous $1$, donc la formule reste vraie. Ainsi **$f_n$ est un polynôme, continu sur $\mathbb{R}$**.

### Q2 (d)

> [!INDICATION]
> Dériver la somme finie de 2 (c) en isolant le terme constant.

#### Solution

Le polynôme $f_n$ est dérivable en zéro. Chaque terme d’indice $j\ge1$ de 2 (c) y a pour dérivée $-j$. On additionne donc les opposés des entiers de $1$ à $n-1$. La formule de la somme des premiers entiers donne

$$
\boxed{f'_n(0)=-\frac{n(n-1)}2}.
$$

Pour $n=1$, la somme vide vaut bien zéro.

### Q2 (e)

> [!INDICATION]
> Appliquer le binôme de Newton à $(1-t)^n$. Repérer le terme qui disparaît avant de diviser.

#### Solution

Dans $1-(1-t)^n$, le terme constant du binôme se simplifie. Après division par $t\ne0$, on obtient

$$
\boxed{f_n(t)=\sum_{k=1}^n(-1)^{k+1}\binom nk t^{k-1}}.
$$

En zéro, le polynôme de droite vaut $\binom n1=n$ grâce à son terme constant. L’identité vaut donc sur $\mathbb{R}$.

### Q3 (a)

> [!INDICATION]
> Intégrer les trois premiers polynômes sur $[0,1]$.

#### Solution

On a $f_1=1$. Les polynômes de 2 (a) et 2 (b) donnent les deux autres intégrales. On trouve

$$
\begin{aligned}
I_1&=\int_0^1 1\,dt\\
&=\boxed{1},\\
I_2&=\left[2t-\frac{t^2}{2}\right]_0^1\\
&=\boxed{\frac32},\\
I_3&=\left[\frac{t^3}{3}-\frac{3t^2}{2}+3t\right]_0^1\\
&=\boxed{\frac{11}{6}}.
\end{aligned}
$$

### Q3 (b)

> [!INDICATION]
> Utiliser le développement de 2 (e) sous le signe intégral.

#### Solution

La somme de 2 (e) est finie et $\int_0^1 t^{k-1}\,dt=1/k$ pour $k\ge1$. Par linéarité et puisque $(-1)^{k+1}=(-1)^{k-1}$,

$$
\boxed{I_n=\sum_{k=1}^n\binom nk\frac{(-1)^{k-1}}{k}}.
$$

### Q3 (c)

> [!INDICATION]
> Tenir compte de la dérivée de $t\mapsto 1-t$ dans la primitive.

#### Solution

Pour tout entier $k\ge1$,

$$
\begin{aligned}
\int_0^1(1-t)^{k-1}\,dt
&=\left[-\frac{(1-t)^k}{k}\right]_0^1\\
&=\boxed{\frac1k}.
\end{aligned}
$$

### Q3 (d)

> [!INDICATION]
> Revenir à 2 (c) et décaler l’indice pour reconnaître les intégrales de 3 (c).

#### Solution

On intègre la somme de 2 (c) en posant $k=j+1$. Par 3 (c),

$$
\begin{aligned}
I_n&=\sum_{k=1}^n\int_0^1(1-t)^{k-1}\,dt\\
&=\boxed{\displaystyle\sum_{k=1}^n\frac1k}.
\end{aligned}
$$

> [!METHODE]
> Les deux expressions de $I_n$ ont des usages différents. La somme alternée de 3 (b) apparaîtra en intégrant des sinus. La somme positive de 3 (d) se prête aux majorations et au calcul de $I_n-I_{n-1}$.

### Q3 (e)

> [!INDICATION]
> Identifier la série dont $I_n$ est une somme partielle.

#### Solution

D’après 3 (d), les $I_n$ sont les sommes partielles de la série harmonique, divergente à termes positifs.

Pour le vérifier, regroupons les termes d’indices $2^j+1$ à $2^{j+1}$ pour chaque entier $j\ge0$. Chacun des $2^j$ termes vaut au moins $1/2^{j+1}$. Chaque groupe ajoute donc au moins $1/2$, d’où

$$
\boxed{\lim_{n\to+\infty}I_n=+\infty}.
$$

### Q4 (a)

> [!INDICATION]
> Reprendre l’intégration par parties de 1 (b) en conservant le facteur $2p$ dans la primitive.

#### Solution

Pour tout entier $p\ge1$, une intégration par parties donne

$$
\begin{aligned}
\int_0^{\pi/2}x\sin(2px)\,dx
&=\left[-\frac{x\cos(2px)}{2p}+\frac{\sin(2px)}{4p^2}\right]_0^{\pi/2}\\
&=-\frac{\pi\cos(p\pi)}{4p}\\
&=\boxed{\frac{\pi(-1)^{p+1}}{4p}}.
\end{aligned}
$$

### Q4 (b)

> [!INDICATION]
> Transformer la somme de sinus en partie imaginaire d’une somme d’exponentielles complexes.

> [!INDICATION]
> Appliquer le binôme puis factoriser $e^{ix}$ dans $1+e^{2ix}$.

#### Solution

Le binôme de Newton et la formule d’Euler donnent

$$
\begin{aligned}
\sum_{p=0}^n\binom np e^{2ipx}
&=(1+e^{2ix})^n\\
&=\bigl(e^{ix}(e^{-ix}+e^{ix})\bigr)^n\\
&=2^n e^{inx}(\cos x)^n.
\end{aligned}
$$

En prenant les parties imaginaires, il vient

$$
\boxed{\sum_{p=0}^n\binom np \sin(2px)=2^n\sin(nx)(\cos x)^n}.
$$

### Q4 (c)

> [!INDICATION]
> Multiplier l’identité de 4 (b) par $x$ et intégrer. Comparer les coefficients obtenus avec ceux de 3 (b).

#### Solution

Le terme d’indice $p=0$ est nul. En multipliant l’identité de 4 (b) par $x$ puis en intégrant la somme finie sur $[0,\pi/2]$, on obtient par 4 (a)

$$
\begin{aligned}
2^n u_n&=\sum_{p=1}^n\binom np\int_0^{\pi/2}x\sin(2px)\,dx\\
&=\frac{\pi}{4}\sum_{p=1}^n\binom np\frac{(-1)^{p+1}}p\\
&=\frac{\pi}{4}I_n
\end{aligned}
$$

d’après 3 (b). Ainsi

$$
\boxed{u_n=\frac{\pi}{2^{n+2}}I_n}.
$$

> [!PIEGE]
> L’intégrale de 4 (a) contient un facteur $1/p$. Il faut retirer le sinus nul avant d’utiliser cette formule. Pour $n=1$, on retrouve bien 1 (b).

## Exercice 2 — Partie B

Pour sommer les $u_k$, on commence par calculer la somme des $I_kx^k$ à partir des accroissements de $I_k$. On vérifiera que les termes de reste tendent vers zéro avant de passer à la limite.

### Q5 (a)

> [!INDICATION]
> Écrire $\varphi_x$ comme la somme d’une constante et d’un quotient de numérateur constant. Étudier séparément les deux côtés de $1$.

#### Solution

Fixons $x\in[0,1[$. Pour $t\ne1$,

$$
\begin{aligned}
\varphi_x(t)&=1+\frac{x-1}{1-t},\\
\varphi'_x(t)&=\frac{x-1}{(1-t)^2}<0.
\end{aligned}
$$

Le quotient ajouté à $1$ tend vers zéro aux deux infinis. Son numérateur est négatif et son dénominateur change de signe en $1$. D’où le tableau de variations

$$
\begin{array}{c|ccc||ccc}
t&-\infty&&1^-&1^+&&+\infty\\ \hline
\varphi'_x(t)&&-&&&-&\\ \hline
\varphi_x(t)&1&\searrow&-\infty&+\infty&\searrow&1
\end{array}
$$

### Q5 (b)

> [!INDICATION]
> Calculer les images des deux bornes de $[0,x]$.

#### Solution

Sur $[0,x]\subset[0,1[$, la fonction $\varphi_x$ décroît de $\varphi_x(0)=x$ à $\varphi_x(x)=0$. Ainsi, y compris pour $x=0$,

$$
\boxed{0\le\varphi_x(t)\le x}.
$$

### Q5 (c)

> [!INDICATION]
> Diviser la décomposition de 5 (a) par le dénominateur demandé.

#### Solution

En divisant l’expression de 5 (a) par $1-t$, on obtient

$$
\frac{\varphi_x(t)}{1-t}=\frac{x-1}{(1-t)^2}+\frac{1}{1-t}.
$$

Le réel cherché est donc $\boxed{a=1}$.

### Q6 (a)

> [!INDICATION]
> Étudier le signe de la dérivée et la limite du logarithme lorsque son argument tend vers zéro.

#### Solution

Sur $[0,1[$, on a $h'(x)=1/(1-x)>0$. Comme $h(0)=0$ et que $\ln(1-x)$ tend vers $-\infty$ en $1$ à gauche, on obtient

$$
\begin{array}{c|ccc}
x&0&&1^-\\ \hline
h'(x)&&+&\\ \hline
h(x)&0&\nearrow&+\infty
\end{array}
$$

### Q6 (b)

> [!INDICATION]
> Prolonger la définition du reste à l’indice zéro. Comparer ensuite deux restes consécutifs.

> [!INDICATION]
> Grâce à 5 (c), reconnaître la dérivée d’une puissance de $\varphi_x$ dans la différence des intégrandes.

#### Solution

Pour $x\in[0,1[$, posons

$$
R_k(x)=\int_0^x\frac{\varphi_x(t)^k}{1-t}\,dt
$$

pour $k\ge1$, et $R_0(x)=\int_0^x dt/(1-t)=h(x)$. Les fonctions intégrées sont continues sur $[0,x]$. D’après 5 (a) et 5 (c),

$$
\frac{\varphi_x(t)}{1-t}=\varphi'_x(t)+\frac1{1-t}.
$$

Multiplions cette égalité par $\varphi_x(t)^{k-1}$, où $k\ge1$. Les deux quotients obtenus sont les intégrandes de $R_k$ et de $R_{k-1}$. On peut donc écrire

$$
\begin{aligned}
R_{k-1}(x)-R_k(x)
&=-\int_0^x\varphi_x(t)^{k-1}\varphi'_x(t)\,dt\\
&=-\left[\frac{\varphi_x(t)^k}{k}\right]_0^x\\
&=\frac{x^k}{k}.
\end{aligned}
$$

La somme de ces différences pour $k$ de $1$ à $n$ vaut $R_0(x)-R_n(x)$. Ainsi

$$
\boxed{h(x)=\sum_{k=1}^n\frac{x^k}{k}+R_n(x)}.
$$

> [!METHODE]
> Lorsqu’une somme et son reste sont tous deux donnés, écrire la formule à deux rangs consécutifs indique quelle relation prouver. Il reste à établir cette relation directement, puis à vérifier le premier rang.

### Q6 (c)

> [!INDICATION]
> Élever l’encadrement de 5 (b) à la puissance $n$ avant d’intégrer.

#### Solution

Sur $[0,x]$, on a $0\le\varphi_x(t)^n\le x^n$ et $1-t>0$. En intégrant après division par $1-t$, on trouve

$$
0\le R_n(x)\le x^n\int_0^x\frac{dt}{1-t}.
$$

Par conséquent,

$$
\boxed{0\le R_n(x)\le -x^n\ln(1-x)}.
$$

### Q6 (d)

> [!INDICATION]
> Fixer $x$ avant de faire tendre $n$ vers l’infini dans 6 (b) et 6 (c).

#### Solution

Pour $0\le x<1$, la suite $(x^n)$ tend vers zéro et $h(x)$ est fini. Par 6 (c), $R_n(x)$ tend vers zéro. Les sommes partielles de 6 (b) convergent donc et

$$
\boxed{\sum_{k=1}^{+\infty}\frac{x^k}{k}=-\ln(1-x)}.
$$

### Q7 (a)

> [!INDICATION]
> Distribuer le facteur $1-x$ et décaler les indices de la seconde somme.

> [!INDICATION]
> Utiliser 3 (d) pour simplifier les coefficients de même degré. Garder à part le terme de degré $n+1$.

#### Solution

Notons $S_n(x)=\sum_{k=1}^n I_kx^k$ et posons $I_0=0$. D’après 3 (d), $I_k-I_{k-1}=1/k$ pour $k\ge1$.

Dans $xS_n(x)$, le coefficient de $x^k$ est $I_{k-1}$ pour $2\le k\le n+1$. La dernière puissance n’apparaît que dans la somme que l’on soustrait, d’où

$$
\begin{aligned}
(1-x)S_n(x)
&=\sum_{k=1}^n(I_k-I_{k-1})x^k-I_nx^{n+1}\\
&=\sum_{k=1}^n\frac{x^k}{k}-I_nx^{n+1}.
\end{aligned}
$$

La question 6 (b) donne alors

$$
\boxed{(1-x)S_n(x)=h(x)-R_n(x)-I_nx^{n+1}}.
$$

### Q7 (b)

> [!INDICATION]
> Chercher une majoration très simple de $I_n$ à partir de 3 (d). La décroissance géométrique de $x^n$ suffit ensuite.

#### Solution

Chaque terme de la somme de 3 (d) est au plus égal à $1$. Donc $I_n\le n$. Pour $0\le x<1$, on a

$$
0\le I_nx^{n+1}\le nx^{n+1}.
$$

Le majorant tend vers zéro par croissances comparées si $0<x<1$, et il est nul si $x=0$. Par 6 (d), $R_n(x)$ tend aussi vers zéro. En divisant 7 (a) par $1-x>0$, on obtient la convergence et

$$
\boxed{\sum_{k=1}^{+\infty}I_kx^k=\frac{-\ln(1-x)}{1-x}}.
$$

> [!PIEGE]
> La limite de $I_n$ trouvée en 3 (e) empêche de conclure directement pour le produit $I_nx^{n+1}$. Une majoration par $n$ suffit, sans équivalent de la somme harmonique.

### Q7 (c)

> [!INDICATION]
> Comparer les puissances de $2$ dans 4 (c) avec les puissances de $x$ dans 7 (b).

#### Solution

D’après 4 (c), $u_k=(\pi/4)I_k(1/2)^k$. La série cherchée converge donc par 7 (b) appliquée à $x=1/2$. Sa somme vaut

$$
\begin{aligned}
\sum_{k=1}^{+\infty}u_k
&=\frac{\pi}{4}\frac{-\ln(1-1/2)}{1-1/2}\\
&=\boxed{\frac{\pi}{2}\ln 2}.
\end{aligned}
$$

## Exercice 3 — Partie I

Pour toute variable $U$ à valeurs dans $\mathbb{N}$, notons $p_U(k)=\mathbb{P}(U=k)$ la probabilité de chaque valeur entière. Pour tout réel $t$, posons $T_U(t)=\mathbb{P}(U\ge t)$.

Nous allons exprimer l’espérance de $h(U)$ à l’aide de ces probabilités pour comparer les espérances associées à $X$ et $Y$.

### Q1

> [!INDICATION]
> Considérer la suite des valeurs de $h$. Quel théorème relie les variations d’une suite et l’existence d’une limite ?

#### Solution

La suite $(h(n))_{n\ge 0}$ est croissante. Comme $h$ est bornée, elle est aussi majorée par un réel $M$. Le théorème de la limite monotone garantit **l’existence d’une limite finie** $\ell$.

### Q2

> [!INDICATION]
> Dans la formule de transfert, chercher une majoration qui fasse apparaître la somme des probabilités de la loi.

#### Solution

Prenons $U=X$ ou $U=Y$. Pour justifier le transfert, étudions la convergence absolue de la série qui donne l’espérance. Pour tout $k\in\mathbb{N}$,

$$
0\le h(k)p_U(k)\le Mp_U(k).
$$

Les masses de la loi de $U$ ont pour somme $1$. La série de droite a donc pour somme $M$. Par comparaison, **les deux espérances existent** et le théorème de transfert donne

$$
\mathbb{E}(h(U))=\sum_{k=0}^{+\infty}h(k)p_U(k).
$$

### Q3

> [!INDICATION]
> Écrire les trois premiers termes de la somme partielle et repérer les termes qui se compensent.

#### Solution

Posons $d_n=h(n)-h(n-1)$ pour $n\ge 1$. Dans la somme jusqu’à $N$, chaque $h(k)$ pour $1\le k<N$ apparaît une fois avec chaque signe. Il reste

$$
\sum_{n=1}^N d_n=h(N)-h(0).
$$

Par la Q1, le membre de droite admet une limite finie. Ainsi **la série converge**, avec

$$
\boxed{\sum_{n=1}^{+\infty}d_n=\ell-h(0).}
$$

### Q4

> [!INDICATION]
> Quel est le signe des accroissements de $h$ ? Par quel nombre peut-on toujours majorer une probabilité ?

#### Solution

La croissance de $h$ implique $d_n\ge 0$. On peut donc multiplier l’encadrement de $T_X(n)$ entre $0$ et $1$ par $d_n$ sans changer le sens des inégalités. Il vient

$$
0\le d_nT_X(n)\le d_n.
$$

La série de terme général $d_n$ converge par la Q3. Le critère de comparaison des séries à termes positifs donne **la convergence de la série demandée**.

### Q5

> [!INDICATION]
> Exprimer l’événement contraire à l’aide des premières valeurs possibles de $X$.

#### Solution

Puisque $X$ est à valeurs entières positives ou nulles, le contraire de $\{X\ge N+1\}$ est la réunion disjointe des $\{X=k\}$ pour $0\le k\le N$. Ainsi

$$
T_X(N+1)=1-\sum_{k=0}^N p_X(k).
$$

Quand $N$ tend vers l’infini, la somme partielle tend vers la masse totale de la loi, qui vaut $1$. On en déduit

$$
\boxed{\lim_{N\to+\infty}\mathbb{P}(X\ge N+1)=0.}
$$

### Q6

> [!INDICATION]
> La Q2 fait intervenir la probabilité d’une valeur exacte. L’écrire comme la différence de deux probabilités de dépassement.

> [!INDICATION]
> Travailler jusqu’à un rang $N$ fixé. Après décalage des indices, isoler les termes extrêmes avant de passer à la limite.

#### Solution

Les valeurs de $X$ étant entières, on a

$$
\mathbb{P}(X=k)=T_X(k)-T_X(k+1).
$$

Notons $S_N$ la somme partielle de la Q2 pour $U=X$. On sépare les termes, puis on change l’indice $k+1$ en $n$ dans la seconde somme.

$$
\begin{aligned}
S_N&=\sum_{k=0}^N h(k)T_X(k)-\sum_{k=0}^N h(k)T_X(k+1)\\
&=\sum_{n=0}^N h(n)T_X(n)-\sum_{n=1}^{N+1}h(n-1)T_X(n).
\end{aligned}
$$

Pour $1\le n\le N$, le coefficient de $T_X(n)$ est $d_n$. Il reste à tenir compte de $T_X(0)=1$ dans la première somme et du terme d’indice $N+1$ dans la seconde. Ainsi

$$
S_N=h(0)+\sum_{n=1}^N d_n T_X(n)-h(N)T_X(N+1).
$$

Le produit $h(N)T_X(N+1)$ est compris entre $0$ et $M T_X(N+1)$, qui tend vers $0$ par la Q5. Le membre de gauche tend vers l’espérance par la Q2, et la série de droite converge par la Q4. On obtient

$$
\boxed{\begin{aligned}
\mathbb{E}(h(X))&=h(0)+\sum_{n=1}^{+\infty}d_n T_X(n)\\
&=h(0)+\sum_{n=1}^{+\infty}(h(n)-h(n-1))\mathbb{P}(X\ge n).
\end{aligned}}
$$

> [!PIEGE]
> Séparer directement la série infinie en deux séries demanderait de justifier leur convergence respective. Les sommes finies évitent cette difficulté.

### Q7

> [!INDICATION]
> Écrire la relation précédente pour les deux variables et examiner les facteurs qui multiplient les probabilités.

#### Solution

Dans la Q6, on peut remplacer $X$ par $Y$, puisque les deux variables sont à valeurs dans $\mathbb{N}$. Le terme initial $h(0)$ et les coefficients $d_n$ sont communs aux deux formules.

Or $X\le_{\mathrm{st}}Y$ signifie que $T_X(t)\le T_Y(t)$ pour tout réel $t$. En particulier, comme $d_n\ge 0$, on a

$$
d_n T_X(n)\le d_n T_Y(n).
$$

En sommant jusqu’à $N$, puis en passant à la limite, on conclut que

$$
\boxed{\mathbb{E}(h(X))\le\mathbb{E}(h(Y)).}
$$

## Exercice 3 — Partie II

Pour établir la réciproque, on cherche, parmi les fonctions croissantes et bornées, celles qui permettent d’isoler un seul seuil.

### Q1

> [!INDICATION]
> Comparer les valeurs prises par $h_n$ avant et après le seuil, puis examiner le cas $n=0$.

#### Solution

Pour $n\ge 1$, la fonction $h_n$ passe de zéro à un au seuil $n$, puis reste constante. Pour $n=0$, elle vaut toujours un. Dans les deux cas, elle est **croissante au sens large et bornée** entre $0$ et $1$.

### Q2

> [!INDICATION]
> Identifier l’événement sur lequel $h_n(X)$ vaut $1$ et utiliser l’espérance d’une indicatrice.

#### Solution

L’hypothèse de la partie II s’applique à $h_n$ par la Q1. Pour $U=X$ ou $U=Y$, la variable $h_n(U)$ est l’indicatrice de $\{U\ge n\}$. Son espérance vaut donc $\mathbb{P}(U\ge n)$. L’inégalité des espérances devient

$$
\boxed{\forall n\in\mathbb{N},\quad T_X(n)\le T_Y(n).}
$$

### Q3

> [!INDICATION]
> Pour un seuil réel strictement positif, chercher le premier entier qui franchit ce seuil ou l’atteint.

#### Solution

Si $t\le 0$, les deux variables sont toujours supérieures ou égales à $t$, donc les deux probabilités valent $1$.

Si $t>0$, prenons $n$ égal au plus petit entier supérieur ou égal à $t$. Aucun entier ne se trouve dans $[t,n[$.

Pour $U=X$ ou $U=Y$, on a donc $\{U\ge t\}=\{U\ge n\}$. L’inégalité de la Q2 s’étend à tout réel $t$, ce qui prouve **$X\le_{\mathrm{st}}Y$**.

### Q4

> [!INDICATION]
> Rapprocher I.7 et II.3 en précisant quelles fonctions interviennent et comment elles sont quantifiées.

#### Solution

Les deux implications établies en I.7 et II.3 donnent le théorème suivant.

Pour deux variables $X$ et $Y$ à valeurs dans $\mathbb{N}$, **$X\le_{\mathrm{st}}Y$ si et seulement si**, pour toute fonction croissante et bornée $h$ à valeurs dans $\mathbb{R}_+$ définie sur les entiers naturels,

$$
\mathbb{E}(h(X))\le\mathbb{E}(h(Y)).
$$

> [!METHODE]
> Le sens direct vaut pour toute la classe des fonctions considérées. Pour retrouver l’ordre stochastique, il suffit de tester les indicatrices des intervalles d’entiers allant de $n$ à l’infini.

## Exercice 3 — Partie III

Dans cette partie, $X$ et $Y$ sont indépendantes et vérifient $X\le_{\mathrm{st}}Y$. Pour les comparer, on introduit une variable $Z$ indépendante de $X$ et de même loi que $X$.

### Q1

> [!INDICATION]
> Fixer la valeur de $X$ pour que le seuil à comparer à $Y$ devienne un entier déterminé.

#### Solution

Sur $\{X=k\}$, la condition $X\le Y$ équivaut à $Y\ge k$. Posons donc $A_k=\{X=k\}\cap\{Y\ge k\}$.

Les événements $A_k$ sont deux à deux disjoints et leur réunion est $\{X\le Y\}$. Ainsi

$$
\begin{aligned}
\mathbb{P}(X\le Y)
&=\mathbb{P}\left(\bigcup_{k=0}^{+\infty} A_k\right)\\
&=\sum_{k=0}^{+\infty}\mathbb{P}(A_k).
\end{aligned}
$$

Comme $X$ et $Y$ sont indépendantes, les probabilités des intersections se factorisent et

$$
\boxed{\begin{aligned}
\mathbb{P}(X\le Y)
&=\sum_{k=0}^{+\infty}p_X(k)T_Y(k)\\
&=\sum_{k=0}^{+\infty}\mathbb{P}(X=k)\mathbb{P}(Y\ge k).
\end{aligned}}
$$

### Q2

> [!INDICATION]
> Comparer les probabilités de dépassement au même seuil, d’abord pour $X$ et $Y$, puis pour $X$ et $Z$.

#### Solution

Pour tout entier $k$, l’ordre stochastique donne $T_X(k)\le T_Y(k)$. L’identité des lois de $X$ et $Z$ donne $T_Z(k)=T_X(k)$.

On peut multiplier l’inégalité $T_Z(k)\le T_Y(k)$ par $\mathbb{P}(X=k)$, qui est positive ou nulle.

En sommant et en utilisant la Q1, on obtient

$$
\boxed{\begin{aligned}
\mathbb{P}(X\le Y)
&\ge\sum_{k=0}^{+\infty}p_X(k)T_Z(k)\\
&=\sum_{k=0}^{+\infty}\mathbb{P}(X=k)\mathbb{P}(Z\ge k).
\end{aligned}}
$$

### Q3

> [!INDICATION]
> Repérer quelle hypothèse sur le couple de variables a été utilisée pour factoriser chaque terme en Q1.

#### Solution

L’indépendance de $X$ et $Z$ permet de reprendre la Q1 en remplaçant $Y$ par $Z$. Comme $\{Z\ge X\}=\{X\le Z\}$, on obtient

$$
\boxed{\begin{aligned}
\mathbb{P}(Z\ge X)
&=\sum_{k=0}^{+\infty}\mathbb{P}(\{X=k\}\cap\{Z\ge k\})\\
&=\sum_{k=0}^{+\infty}\mathbb{P}(X=k)\mathbb{P}(Z\ge k).
\end{aligned}}
$$

### Q4

> [!INDICATION]
> Chercher une seule valeur commune que les deux variables peuvent prendre simultanément avec une probabilité strictement positive.

#### Solution

Les probabilités $\mathbb{P}(X=k)$ ont pour somme $1$. L’une au moins est donc strictement positive. Fixons un tel $k$. La probabilité que $Z$ prenne cette valeur est la même, et les deux variables sont indépendantes. Il vient

$$
\begin{aligned}
\mathbb{P}(Z=X)&\ge\mathbb{P}(\{X=k\}\cap\{Z=k\})\\
&=\mathbb{P}(X=k)^2>0.
\end{aligned}
$$

**La probabilité que les deux variables soient égales est donc strictement positive.**

### Q5

> [!INDICATION]
> Comparer les probabilités des deux événements obtenus en échangeant $X$ et $Z$.

> [!INDICATION]
> Identifier la réunion et l’intersection de $\{Z\ge X\}$ et $\{X\ge Z\}$.

#### Solution

L’indépendance et l’identité des lois donnent, pour tous $i,j\in\mathbb{N}$,

$$
\begin{aligned}
\mathbb{P}(X=i,Z=j)&=p_X(i)p_X(j)\\
&=\mathbb{P}(X=j,Z=i).
\end{aligned}
$$

Ce produit est inchangé quand on échange $i$ et $j$. En regroupant les couples avec $i\le j$, on obtient donc $\mathbb{P}(Z\ge X)=\mathbb{P}(X\ge Z)$.

La réunion des deux événements est $\Omega$ et leur intersection est $\{Z=X\}$. La formule des probabilités d’une réunion donne

$$
\begin{aligned}
2\mathbb{P}(Z\ge X)
&=\mathbb{P}(Z\ge X)+\mathbb{P}(X\ge Z)\\
&=1+\mathbb{P}(Z=X).
\end{aligned}
$$

D’après la Q4,

$$
\boxed{\begin{aligned}
\mathbb{P}(Z\ge X)&=\frac{1+\mathbb{P}(Z=X)}{2}\\
&>\frac12.
\end{aligned}}
$$

> [!PIEGE]
> Les deux comparaisons larges comptent chacune les cas d’égalité. Ce double comptage explique le caractère strict de l’inégalité.

### Q6

> [!INDICATION]
> Reconnaître dans la Q2 la somme identifiée en Q3.

#### Solution

Les Q2 et Q3 donnent $\mathbb{P}(X\le Y)\ge\mathbb{P}(Z\ge X)$. Ce minorant est strictement supérieur à $1/2$ par la Q5. Ainsi

$$
\boxed{\mathbb{P}(X\le Y)>\frac12.}
$$

## Exercice 4

L’étude des matrices antidiagonales d’ordre deux sert à traiter les cas aléatoires, puis le cas général en regroupant les vecteurs de la base canonique par paires.

### Q1

> [!INDICATION]
> Repérer la seule case de chaque colonne qui peut être non nulle.

> [!INDICATION]
> Décomposer la matrice en une somme de matrices ne comportant chacune qu’un seul coefficient non nul.

#### Solution

Posons $\sigma(j)=n+1-j$. On note $E_{i,j}$ la matrice dont le seul coefficient non nul vaut $1$ en position $(i,j)$. Par définition,

$$
A(\lambda)=\sum_{j=1}^n\lambda_j E_{\sigma(j),j}.
$$

Comme les $\lambda_j$ sont arbitraires, $\mathcal E_n$ est l’espace engendré par ces matrices, donc un **sous-espace vectoriel** de $\mathcal M_n(\mathbb R)$. La décomposition est unique par lecture de chaque case $(\sigma(j),j)$. Une base est donc

$$
\boxed{\big(E_{\sigma(j),j}\big)_{1\le j\le n}}.
$$

> [!METHODE]
> Dans une décomposition selon une famille donnée, l’existence des coefficients prouve que la famille est génératrice. Leur unicité prouve qu’elle est libre.

### Q2 (a)

> [!INDICATION]
> Chercher des vecteurs que l’échange des deux coordonnées conserve ou transforme en leur opposé.

#### Solution

La matrice $A(1,1)$ échange les deux coordonnées. Les vecteurs $(1,1)$ et $(1,-1)$ sont donc propres pour les valeurs $1$ et $-1$ respectivement. Ils forment une base de $\mathbb R^2$, car ils ne sont pas colinéaires. Ainsi,

$$
\boxed{\operatorname{Sp}_{\mathbb R} A(1,1)=\{-1,1\}}.
$$

### Q2 (b)

> [!INDICATION]
> Calculer l’effet de deux applications successives de la matrice sur un vecteur propre éventuel.

#### Solution

La matrice $A(1,-1)$ envoie $(x,y)$ sur $(-y,x)$. Son carré vaut donc $-I_2$.

Pour un vecteur propre non nul $v$ de valeur propre réelle $r$, on aurait $r^2v=-v$, ce qui imposerait $r^2=-1$. Ainsi,

$$
\boxed{\operatorname{Sp}_{\mathbb R} A(1,-1)=\varnothing}.
$$

### Q2 (c)

> [!INDICATION]
> Une colonne nulle permet de trouver un vecteur non nul du noyau.

#### Solution

**Non.** La matrice $A(0,1)$ appartient à $\mathcal E_2$ et annule le vecteur $(1,0)$. Elle n’est donc pas inversible.

### Q2 (d)

> [!INDICATION]
> Reprendre l’un des deux spectres calculés aux questions (a) et (b).

#### Solution

**Non.** D’après la question 2 (b), $A(1,-1)$ ne possède aucun vecteur propre réel. Il est donc impossible de former une base de $\mathbb R^2$ constituée de ses vecteurs propres.

### Q2 (e)

> [!INDICATION]
> Reprendre le calcul du carré de la question 2 (b) avec des coefficients quelconques.

> [!INDICATION]
> Vérifier que chaque candidat est bien une valeur propre. Quand le produit est nul, observer les colonnes.

#### Solution

Posons $B=A(\lambda_1,\lambda_2)$ et $p=\lambda_1\lambda_2$. On a

$$
\begin{aligned}
B&=\begin{pmatrix}0&\lambda_2\\ \lambda_1&0\end{pmatrix},\\
B^2&=pI_2.
\end{aligned}
$$

Pour tout vecteur propre $v$ de valeur propre $r$, le calcul du carré donne

$$
\begin{aligned}
B^2v&=B(rv)\\
&=r^2v.
\end{aligned}
$$

Comme $B^2v=pv$ et $v\ne 0$, on en déduit $r^2=p$. Si $p>0$, pour chaque racine $r$ le vecteur $(\lambda_2,r)$ est non nul et

$$
\begin{aligned}
B\begin{pmatrix}\lambda_2\\r\end{pmatrix}
&=\begin{pmatrix}r\lambda_2\\p\end{pmatrix}\\
&=r\begin{pmatrix}\lambda_2\\r\end{pmatrix}.
\end{aligned}
$$

Si $p=0$, au moins une colonne est nulle, donc $0$ est valeur propre. Si $p<0$, l’équation n’a aucune solution réelle. On obtient

$$
\boxed{\operatorname{Sp}_{\mathbb R} B=
\begin{cases}
\{-\sqrt p,\sqrt p\}&\text{si }p>0,\\
\{0\}&\text{si }p=0,\\
\varnothing&\text{si }p<0.
\end{cases}}
$$

Le nombre de valeurs propres réelles distinctes est donc respectivement **2, 1 ou 0**.

> [!PIEGE]
> La relation sur le carré donne une condition nécessaire. Par exemple, $I_2$ a pour carré $I_2$ et pourtant $-1$ n’est pas l’une de ses valeurs propres.

### Q2 (f)

> [!INDICATION]
> Quelle forme aurait une matrice diagonale dont l’unique valeur propre est nulle ?

#### Solution

D’après la question 2 (e), $0$ est l’unique valeur propre de $A(0,\lambda)$. Si cette matrice est diagonalisable, elle est semblable à la matrice nulle, donc elle est nulle. Réciproquement, la matrice nulle est diagonale. La condition cherchée est

$$
\boxed{\lambda=0}.
$$

### Q2 (g)

> [!INDICATION]
> Préciser l’ensemble des valeurs de la loi géométrique avant d’appliquer la question 2 (e).

#### Solution

La loi géométrique de paramètre $p$ est portée par $\mathbb N^*$. Ainsi $XY>0$ presque sûrement. D’après la question 2 (e), $A(Y,X)$ possède alors deux valeurs propres réelles distinctes et est donc diagonalisable en dimension deux. Ainsi,

$$
\boxed{\mathbb P(A\text{ est diagonalisable sur }\mathbb R)=1}.
$$

> [!METHODE]
> Deux vecteurs propres associés à deux valeurs propres distinctes sont linéairement indépendants. Ici ils suffisent à former une base. L’indépendance des variables aléatoires n’intervient pas dans ce raisonnement.

### Q2 (h)

> [!INDICATION]
> Séparer les cas selon le nombre de coefficients nuls parmi $X$ et $Y$.

> [!INDICATION]
> Utiliser l’indépendance pour calculer la probabilité de chaque cas favorable.

#### Solution

Si $X$ et $Y$ sont strictement positifs, la question 2 (e) donne deux valeurs propres distinctes. Si les deux sont nuls, la matrice est nulle. Si un seul est nul, la matrice est non nulle et a pour unique valeur propre $0$. Le raisonnement de la question 2 (f) exclut alors la diagonalisabilité.

Les deux cas favorables sont disjoints. Chaque variable vaut $0$ avec probabilité $e^{-\alpha}$. L’indépendance donne alors

$$
\begin{aligned}
\mathbb P(X>0,Y>0)&=(1-e^{-\alpha})^2,\\
\mathbb P(X=0,Y=0)&=(e^{-\alpha})^2.
\end{aligned}
$$

Il vient par addition

$$
\boxed{\mathbb P(A\text{ est diagonalisable sur }\mathbb R)
=(1-e^{-\alpha})^2+e^{-2\alpha}}.
$$

> [!PIEGE]
> La matrice nulle est diagonalisable. Son occurrence apporte un terme de probabilité strictement positif dans le cas de la loi de Poisson.

### Q3 (a)

> [!INDICATION]
> Suivre le déplacement des trois coordonnées quand on applique la matrice deux fois.

#### Solution

Notons $J=A(1,1,1)$. Cette matrice envoie $(x,y,z)$ sur $(z,y,x)$, d’où $J^2=I_3$. **Elle est inversible** et

$$
\boxed{J^{-1}=J}.
$$

### Q3 (b)

> [!INDICATION]
> Rechercher un vecteur symétrique et un vecteur antisymétrique par rapport à l’échange des coordonnées extrêmes.

#### Solution

Avec $e_1,e_2,e_3$ les colonnes de $I_3$, on a

$$
\begin{aligned}
J(e_1+e_3)&=e_1+e_3,\\
J(e_1-e_3)&=-(e_1-e_3).
\end{aligned}
$$

Ces deux vecteurs étant non nuls, **$1$ et $-1$ sont valeurs propres de $J$**.

### Q3 (c)

> [!INDICATION]
> Utiliser la question 3 (a) pour vérifier si d’autres valeurs propres sont possibles.

#### Solution

Pour tout vecteur propre $v$ associé à $r$, la question 3 (a) donne $r^2v=v$. Ainsi $r^2=1$, et la question 3 (b) prouve que les deux possibilités sont réalisées. Donc

$$
\boxed{\operatorname{Sp}_{\mathbb R}J=\{-1,1\}}.
$$

### Q3 (d)

> [!INDICATION]
> Compléter les deux vecteurs de la question 3 (b) par le vecteur canonique que $J$ laisse fixe.

> [!INDICATION]
> Vérifier les produits scalaires et les normes avant de conclure.

#### Solution

On a $Je_2=e_2$. Les deux vecteurs de la question 3 (b) sont orthogonaux à $e_2$ et leur produit scalaire mutuel vaut $1-1=0$. Ils sont tous deux de norme $\sqrt 2$. Après normalisation, on obtient

$$
\boxed{\left(
\frac{e_1+e_3}{\sqrt 2},\ e_2,\ \frac{e_1-e_3}{\sqrt 2}
\right)}.
$$

Cette famille orthonormée de trois colonnes propres est une base de $\mathcal M_{3,1}(\mathbb R)$, de dimension trois.

### Q3 (e)

> [!INDICATION]
> Pour le second exemple, chercher une matrice non nulle dont le carré est nul.

#### Solution

La question 3 (d) donne une base de vecteurs propres de $J$. Ainsi **$A(1,1,1)$ est diagonalisable sur $\mathbb R$**.

En revanche, $C=A(1,0,0)$ envoie $e_1$ sur $e_3$ et annule $e_2$ et $e_3$.

Donc $C^2=0$ et toute valeur propre de $C$ est nulle. Comme $C$ n’est pas nulle, **$A(1,0,0)$ n’est pas diagonalisable**, par le même argument qu’en 2 (f).

### Q4 (a)

> [!INDICATION]
> Calculer l’image du $j$-ième vecteur canonique par le facteur de droite, puis par le facteur de gauche.

#### Solution

Revenons au cas général. La colonne $j$ de $A(\lambda)$ est $\lambda_j e_{\sigma(j)}$, où $\sigma(j)=n+1-j$. Comme $\sigma(\sigma(j))=j$, on obtient

$$
\begin{aligned}
A(\lambda)A(\mu)e_j
&=\mu_j A(\lambda)e_{\sigma(j)}\\
&=\mu_j\lambda_{\sigma(j)}e_j.
\end{aligned}
$$

Ainsi,

$$
\boxed{A(\lambda)A(\mu)
=\operatorname{diag}(\lambda_n\mu_1,\lambda_{n-1}\mu_2,\ldots,\lambda_1\mu_n)}.
$$

> [!PIEGE]
> Le premier coefficient diagonal fait intervenir la première colonne du facteur de droite. Intervertir les deux matrices donne en général un résultat différent.

### Q4 (b)

> [!INDICATION]
> Examiner d’abord ce qui arrive lorsqu’un coefficient est nul. Dans les autres cas, chercher l’inverse parmi les matrices de $\mathcal E_n$.

#### Solution

Si $\lambda_j=0$, la colonne $j$ est nulle et la matrice n’est pas inversible. Si tous les $\lambda_j$ sont non nuls, posons $\mu_j=1/\lambda_{\sigma(j)}$. Le coefficient diagonal de rang $j$ du produit de la question 4 (a) vaut alors

$$
\begin{aligned}
\mu_j\lambda_{\sigma(j)}&=\frac{\lambda_{\sigma(j)}}{\lambda_{\sigma(j)}}\\
&=1.
\end{aligned}
$$

Dans l’autre ordre, $\lambda_j\mu_{\sigma(j)}=1$ puisque $\sigma(\sigma(j))=j$. Les deux produits valent donc $I_n$. Par conséquent,

$$
\boxed{A(\lambda)\text{ est inversible}
\iff \forall j\in\{1,\ldots,n\},\ \lambda_j\ne 0}.
$$

Dans ce cas,

$$
\boxed{A(\lambda)^{-1}=A\left(\frac1{\lambda_n},\ldots,\frac1{\lambda_1}\right)}.
$$

### Q5 (a)

> [!INDICATION]
> Calculer les images des générateurs de $F_k$. Examiner le cas où les deux indices coïncident.

#### Solution

Comme espace engendré, $F_k$ est un sous-espace vectoriel de $\mathbb R^n$. La lecture des colonnes donne

$$
\begin{aligned}
f_\lambda(e_k)&=\lambda_k e_{\sigma(k)},\\
f_\lambda(e_{\sigma(k)})&=\lambda_{\sigma(k)}e_k.
\end{aligned}
$$

Les images des générateurs appartiennent à $F_k$. Par linéarité, **$F_k$ est stable par $f_\lambda$**. Deux vecteurs distincts de la base canonique sont libres et $k=\sigma(k)$ équivaut à $2k=n+1$. D’où

$$
\boxed{\dim F_k=
\begin{cases}
1&\text{si }2k=n+1,\\
2&\text{sinon}.
\end{cases}}
$$

### Q5 (b)

> [!INDICATION]
> Deux indices symétriques donnent le même sous-espace. Conserver un seul représentant de chaque paire.

> [!INDICATION]
> Placer côte à côte les deux vecteurs de chaque paire, dans l’ordre imposé par les colonnes du bloc demandé.

#### Solution

Posons $m=\lfloor n/2\rfloor$. Prenons successivement les couples $(e_k,e_{n+1-k})$ pour $k$ allant de $1$ à $m$.

Si $n$ est impair, ajoutons $e_{m+1}$ à la fin. On obtient **une base de $\mathbb R^n$** car chaque vecteur canonique apparaît exactement une fois.

D’après la question 5 (a), la matrice sur chaque paire ordonnée est

$$
\begin{aligned}
B_k&=\begin{pmatrix}0&\lambda_{n+1-k}\\\lambda_k&0\end{pmatrix}\\
&=A(\lambda_k,\lambda_{n+1-k}).
\end{aligned}
$$

Pour $n=2m+1$, on a aussi $f_\lambda(e_{m+1})=\lambda_{m+1}e_{m+1}$. Par stabilité, la matrice dans la base construite est donc diagonale par blocs et vaut

$$
\boxed{
\begin{cases}
\operatorname{diag}(B_1,\ldots,B_m)&\text{si }n=2m,\\
\operatorname{diag}(B_1,\ldots,B_m,\lambda_{m+1})&\text{si }n=2m+1.
\end{cases}}
$$

> [!METHODE]
> Pour $n=5$, l’ordre des indices est $(1,5,2,4,3)$. Le vecteur central fournit à lui seul le dernier bloc.

### Q5 (c)

> [!INDICATION]
> Étudier chaque bloc de la question 5 (b) à l’aide de la question 2 (e).

> [!INDICATION]
> Réunir les bases de vecteurs propres obtenues dans les différents sous-espaces. En dimension impaire, tenir compte de la droite centrale.

#### Solution

Ici $\lambda_j=j$. Pour $1\le k\le m$, le produit $k(n+1-k)$ est strictement positif. D’après la question 2 (e), chaque bloc $B_k$ a deux valeurs propres réelles distinctes et admet donc une base de vecteurs propres dans $F_k$.

Pour $n=2m+1$, le vecteur central $e_{m+1}$ est propre pour la valeur $m+1$.

On peut même lire les vecteurs propres dans le calcul de la question 2 (e). Pour $r=\pm\sqrt{k(n+1-k)}$, le vecteur correspondant dans $F_k$ est

$$
v_{k,r}=(n+1-k)e_k+r e_{n+1-k}.
$$

Remplacer chaque paire de la base de la question 5 (b) par une base propre du même plan fournit une base propre de $\mathbb R^n$. Ainsi **$A(1,2,\ldots,n)$ est diagonalisable sur $\mathbb R$**. En posant

$$
S=\big\{\pm\sqrt{k(n+1-k)}\mid k\in\{1,\ldots,m\}\big\},
$$

on obtient l’ensemble des valeurs propres

$$
\boxed{\operatorname{Sp}_{\mathbb R} A(1,2,\ldots,n)=
\begin{cases}
S&\text{si }n=2m,\\
S\cup\{m+1\}&\text{si }n=2m+1.
\end{cases}}
$$

> [!METHODE]
> Pour conclure à la diagonalisabilité, il suffit de construire une base propre. Il est donc inutile de comparer les valeurs propres de deux blocs différents.

## Bilan

- **Loi d’une variable transformée.** Déterminer l’image de l’intervalle de départ, puis traduire l’événement $\{Y\le y\}$. Le sens de l’inégalité dépend de la monotonie de la transformation. Au raccord, contrôler directement l’intégrale de la densité obtenue.
- **Sommes partielles.** Dans l’exercice 2, la multiplication par $1-x$ fait apparaître les différences $I_k-I_{k-1}$. Dans l’exercice 3, le même décalage d’indice fait apparaître $h(k)-h(k-1)$. Dans les deux calculs, il reste un terme de bord dont il faut justifier la limite.
- **Comparaison de lois.** Les indicatrices de seuil transforment une inégalité entre espérances en une comparaison de probabilités. Pour comprendre l’inégalité stricte de III.5, repérer les cas d’égalité comptés deux fois.
- **Réduction d’une matrice.** Lire les colonnes comme les images des vecteurs canoniques permet de repérer les plans stables. Le calcul en dimension deux s’applique alors à chaque paire, en réservant une place au vecteur central en dimension impaire.
