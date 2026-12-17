# BEL BL — Mathématiques (oral, tronc commun) — 18 juin, planche 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0823bf191dc9aaf3357d0f2c7cf7a77221464166#diff-8811355a0028de83f69e1aa477b615d404028df1259b56229d3070f48c2dc429) |

## Présentation du sujet

Épreuve orale de mathématiques du concours 2024 d'entrée à l'ENS Paris, voie B/L, planche 1 du mardi 18 juin 2024. Le candidat traite **les deux exercices** et les présente tous deux, dans l'ordre de son choix : 90 minutes de préparation, puis une interrogation d'environ 30 minutes — présentation des résultats sans intervention du jury (interrompue au bout de 15 minutes), puis questions du jury, au besoin avec des indications.

**Découpage et notions mobilisées** :

- **Exercice 1 (analyse), Q1–Q5** : théorème fondamental de l'analyse et monotonie ; comparaison $f(t) \le 1/t^2$ pour $t \ge 1$ et limite d'une fonction croissante majorée ; changement de variable $t = 1/u$ sur un segment puis passage à la limite ; sommes de Riemann de la fonction décroissante $f$ sur $[0,1]$ (sommes de Darboux, télescopage).
- **Exercice 2 (algèbre linéaire et probabilités), Q6–Q10** : linéarité de l'espérance, $E[X_i^2] = \operatorname{Var}(X_i) + E[X_i]^2$, indépendance ; matrice d'une projection orthogonale dans une base orthonormée (symétrie, idempotence, trace = dimension) ; carré de la norme euclidienne d'une matrice colonne $\|X\|^2 = {}^tX X$ ; théorème de Pythagore.

**Difficulté et gestion du temps** : à l'oral, 30 minutes pour deux exercices — présenter d'abord celui où l'on est le plus à l'aise, en insistant sur les points clés du raisonnement plutôt que sur le détail des calculs. **Questions abordables à ne pas laisser passer** : Q1 (dérivation d'une intégrale), Q2 (majoration par $1/t^2$), Q6 et Q7 (linéarité de l'espérance), Q8 (trace d'une projection), Q10 (Pythagore). **Questions qui demandent le plus de soin** : Q3 (changement de variable et passage à la limite) et Q9 (double somme, indépendance, apparition de la trace).

## Exercice 1 — Fonction $F$ et sommes de Riemann

Cet exercice enchaîne l'étude qualitative de $F(x) = \int_0^x f(t)\,dt$ (Q1–Q3) et l'encadrement de $F(1)$ par des sommes de Riemann (Q4–Q5).

**Rappel de cours** : si $f$ est continue sur un intervalle $I$ et $a \in I$, alors $x \mapsto \int_a^x f(t)\,dt$ est dérivable sur $I$ et sa dérivée vaut $f(x)$ (théorème fondamental de l'analyse).

Une fonction croissante et majorée sur $[0,+\infty[$ admet une limite finie en $+\infty$. Pour une fonction monotone sur $[a,b]$, les sommes de Riemann à gauche et à droite encadrent l'intégrale. La somme à gauche la majore si la fonction décroît et la minore si elle croît.

### Q1 — Exercice 1.(1) : dérivabilité et monotonie de $F$

> [!INDICATION]
> Ne pas chercher à calculer $F$ : $F$ est une intégrale à borne variable, donc dérivable dès que l'intégrande est continue.

> [!INDICATION]
> Le signe de $F'$ se lit directement sur $f$ ; conclure sur la monotonie de $F$.

#### Solution

Posons $f(t) = \frac{1}{\sqrt{1+t^4}}$. La fonction $f$ est continue et strictement positive sur $[0,+\infty[$. D'après le théorème fondamental de l'analyse, $F$ est de classe $C^1$ sur $[0,+\infty[$. En zéro, la dérivée s'entend à droite. On a

$$F'(x) = f(x) = \frac{1}{\sqrt{1+x^4}}$$

Comme $F'(x) > 0$ pour tout $x \ge 0$ :

$$\boxed{F \text{ est dérivable sur } [0,+\infty[ \text{ et strictement croissante}}$$

> [!METHODE]
> Pour étudier une intégrale à borne variable sans la calculer : dériver (théorème fondamental), puis lire le signe de la dérivée.

### Q2 — Exercice 1.(2) : majoration par $F(1)+1$, limite en $+\infty$

> [!INDICATION]
> Pour majorer $F(x)$ au-delà de 1, il suffit de majorer $f$ sur $[1,+\infty[$ par une fonction intégrable en $+\infty$ ; minorer $1+t^4$ par $t^4$.

> [!INDICATION]
> Couper l'intégrale en 1 : $F(x) = F(1) + \int_1^x f(t)\,dt$. Calculer $\int_1^x \frac{dt}{t^2}$.

> [!INDICATION]
> Ne pas oublier le cas $0 \le x \le 1$, traité par la monotonie de $F$ (Q1) ; conclure par le théorème de la limite monotone.

#### Solution

Pour $t \ge 1$, on a $1+t^4 \ge t^4$, donc :

$$f(t) \le \frac{1}{t^2}$$

Soit $x \ge 1$. En coupant l'intégrale en 1 :

$$F(x) = F(1) + \int_1^x f(t)\,dt \le F(1) + \int_1^x \frac{dt}{t^2}$$

Or :

$$\begin{aligned}
\int_1^x \frac{dt}{t^2} &= \left[-\frac{1}{t}\right]_1^x \\
&= 1 - \frac{1}{x} \le 1.
\end{aligned}$$

Donc $F(x) \le F(1)+1$ pour tout $x \ge 1$. Pour $0 \le x \le 1$, la croissance de $F$ (Q1) donne $F(x) \le F(1) \le F(1)+1$.

Ainsi $F$ est majorée par $F(1)+1$ sur $[0,+\infty[$. Étant croissante et majorée, elle admet une limite finie en $+\infty$ :

$$\boxed{\ell = \lim_{x\to+\infty} F(x) \in \mathbb{R}}$$

avec $\ell \le F(1)+1$.

> [!PIEGE]
> La majoration $f(t) \le 1/t^2$ vaut en fait pour tout $t > 0$, mais $1/t^2$ n'est pas intégrable au voisinage de 0 : c'est pourquoi on coupe l'intégrale en 1, où $F$ vaut déjà $F(1)$.

> [!METHODE]
> Croissante + majorée ⇒ limite finie en $+\infty$ (théorème de la limite monotone) ; pour la valeur de cette limite, voir Q3.

### Q3 — Exercice 1.(3) : $\ell = 2F(1)$

> [!INDICATION]
> Pour $x>1$, isoler la partie de l'intégrale qui donne $F(1)$. Comment transformer l'intégrale restante pour se ramener à des valeurs entre 0 et 1 ?

> [!INDICATION]
> Dans $\int_1^x f(t)\,dt$, poser $t=1/u$. Exprimer $\sqrt{1+t^4}$ et $dt$ en fonction de $u$.

> [!INDICATION]
> Suivre l'ordre des bornes, puis utiliser la continuité de $F$ en zéro quand $x$ tend vers $+\infty$.

#### Solution

Pour $x>1$, écrivons

$$F(x)-F(1)=\int_1^x f(t)\,dt.$$

Sur ce segment, posons $t = \frac{1}{u}$, donc $dt = -\frac{du}{u^2}$. Pour $u > 0$,

$$\sqrt{1+t^4} = \sqrt{1+\frac{1}{u^4}} = \frac{\sqrt{1+u^4}}{u^2}$$

d'où :

$$\frac{dt}{\sqrt{1+t^4}} = -\frac{du}{\sqrt{1+u^4}}$$

Quand $t$ va de $1$ à $x$, $u$ décroît de $1$ à $1/x$. Le signe moins permet d'inverser les bornes.

$$\begin{aligned}
F(x)-F(1) &= \int_{1/x}^1 \frac{du}{\sqrt{1+u^4}} \\
           &= F(1)-F(1/x).
\end{aligned}$$

Quand $x\to+\infty$, la continuité de $F$ en zéro donne $F(1/x)\to F(0)=0$. On obtient donc $\ell-F(1)=F(1)$.

$$\boxed{\ell = F(1) + F(1) = 2F(1)}$$

> [!METHODE]
> L'inversion $t\mapsto 1/t$ échange $]0,1]$ et $[1,+\infty[$. Elle n'est pas définie en zéro. Ici le facteur $1/u^2$ issu de la dérivée de $1/u$ se simplifie avec celui du dénominateur.

### Q4 — Exercice 1.(4a) : encadrement $s_n \le F(1) \le S_n$

> [!INDICATION]
> Montrer d'abord que $f$ est décroissante (signe de $f'$).

> [!INDICATION]
> Sur chaque intervalle $\left[\frac{k-1}{n},\frac{k}{n}\right]$, encadrer $f(t)$ par ses valeurs aux deux bornes, puis intégrer membre à membre.

> [!INDICATION]
> Sommer pour $k = 1,\dots,n$ : le terme central donne $F(1)$ ; identifier les deux autres sommes à $s_n$ et $S_n$.

#### Solution

$f$ est dérivable sur $]0,+\infty[$ et :

$$f'(t) = -\frac{2t^3}{(1+t^4)^{3/2}} < 0 \quad (t > 0)$$

La fonction $f$ est donc strictement décroissante sur $[0,+\infty[$. Pour $k \in \{1,\dots,n\}$ et $t \in \left[\frac{k-1}{n},\frac{k}{n}\right]$ :

$$f\left(\frac{k}{n}\right) \le f(t) \le f\left(\frac{k-1}{n}\right)$$

En intégrant sur cet intervalle, de longueur $\frac{1}{n}$ :

$$\frac{1}{n}\,f\left(\frac{k}{n}\right) \le \int_{(k-1)/n}^{k/n} f(t)\,dt \le \frac{1}{n}\,f\left(\frac{k-1}{n}\right)$$

En sommant pour $k = 1,\dots,n$ : le terme central vaut $\int_0^1 f(t)\,dt = F(1)$, la somme de gauche vaut $s_n = \frac{1}{n}\sum_{k=1}^n f(k/n)$ et celle de droite $S_n = \frac{1}{n}\sum_{k=0}^{n-1} f(k/n)$. D'où :

$$\boxed{s_n \le F(1) \le S_n}$$

> [!PIEGE]
> $f$ décroissante ⇒ sur chaque intervalle, le **maximum** est à gauche et le **minimum** à droite : c'est $s_n$ (indices $k = 1..n$, points de droite) qui minore et $S_n$ (indices $k = 0..n-1$, points de gauche) qui majore.

### Q5 — Exercice 1.(4b) : amplitude $S_n - s_n$

> [!INDICATION]
> $S_n$ et $s_n$ ne diffèrent que par leurs termes extrêmes : faire télescoper la différence des deux sommes, puis évaluer $f(0)$ et $f(1)$.

#### Solution

$$\begin{aligned}
S_n-s_n &= \frac{1}{n}\left(\sum_{k=0}^{n-1} f\left(\frac{k}{n}\right) - \sum_{k=1}^{n} f\left(\frac{k}{n}\right)\right) \\
        &= \frac{f(0)-f(1)}{n}.
\end{aligned}$$

Comme $f(0) = 1$ et $f(1) = \frac{1}{\sqrt{2}}$ :

$$\boxed{S_n - s_n = \frac{1}{n}\left(1 - \frac{1}{\sqrt{2}}\right)}$$

> [!METHODE]
> Pour une fonction monotone $f$ sur $[a,b]$, les sommes à gauche et à droite sur $n$ intervalles de même longueur ont les mêmes termes intérieurs. L'amplitude de l'encadrement vaut donc $\frac{b-a}{n}\,|f(b)-f(a)|$.
>
> Ici, les écarts $F(1)-s_n$ et $S_n-F(1)$ sont compris entre zéro et cette amplitude d'après Q4. Comme celle-ci tend vers zéro, les deux sommes convergent vers $F(1)$.

### Rappels de cours — Exercice 1

**Théorème fondamental de l'analyse.** Si $f$ est continue sur $[a,b]$, alors $G(x) = \int_a^x f(t)\,dt$ est dérivable sur $[a,b]$ et $G' = f$ (Q1).

**Limite monotone.** Toute fonction croissante et majorée sur $[0,+\infty[$ admet une limite finie en $+\infty$ (Q2).

**Comparaison et changement de variable.** Pour $t\ge1$, la comparaison à $1/t^2$ donne la majoration de Q2. En Q3, la substitution $t=1/u$ donne $F(x)-F(1)=F(1)-F(1/x)$ pour $x>1$. Le passage à la limite donne $\ell=2F(1)$.

**Sommes de Darboux d'une fonction monotone.** Si $f$ est décroissante sur $[0,1]$, alors sur $\left[\frac{k-1}{n},\frac{k}{n}\right]$ : $f(k/n) \le f(t) \le f((k-1)/n)$ ; en intégrant et en sommant (Q4) : $s_n \le F(1) \le S_n$, avec $S_n - s_n = \frac{f(0)-f(1)}{n}$ (Q5).

## Exercice 2 — Projection orthogonale et espérances

$X$ désigne la matrice colonne des $X_i$, et $P$ la matrice, dans la base canonique de $\mathbb{R}^n$, de la projection orthogonale sur le sous-espace $H$ de dimension $k$.

**Rappel de cours.** L'espérance est linéaire. Les $X_i$ ont un second moment fini et vérifient $E[X_i^2] = \operatorname{Var}(X_i) + E[X_i]^2$. Pour $i\ne j$, l'indépendance donne $E[X_iX_j]=E[X_i]E[X_j]$.

Le carré de la norme euclidienne de la colonne $X$ vaut $\|X\|^2 = {}^tX X$. Dans une base orthonormée, la matrice d'une projection orthogonale est symétrique et idempotente, et sa trace vaut la dimension de l'image.

### Q6 — Exercice 2.(1) : $E[(PX)_i]$

> [!INDICATION]
> Écrire la $i$-ème composante du produit matriciel $PX$, puis appliquer la linéarité de l'espérance.

#### Solution

Pour $i \in \{1,\dots,n\}$ :

$$(PX)_i = \sum_{j=1}^n P_{ij} X_j$$

Par linéarité de l'espérance, et comme $E[X_j] = 0$ pour tout $j$ :

$$E[(PX)_i] = \sum_{j=1}^n P_{ij}\,E[X_j]$$

$$\boxed{E[(PX)_i] = 0}$$

### Q7 — Exercice 2.(2) : $E[\|X\|^2]$

> [!INDICATION]
> $\|X\|^2 = \sum X_i^2$ ; exprimer $E[X_i^2]$ à l'aide de la variance et de l'espérance de $X_i$.

#### Solution

On a $\|X\|^2 = \sum_{i=1}^n X_i^2$, et pour tout $i$ :

$$E[X_i^2] = \operatorname{Var}(X_i) + E[X_i]^2 = \sigma^2$$

Par linéarité de l'espérance :

$$\boxed{\begin{aligned}
E[\|X\|^2] &= \sum_{i=1}^n E[X_i^2] \\
           &= n\sigma^2.
\end{aligned}}$$

### Q8 — Exercice 2.(3a) : ${}^tP = P = P^2$, trace de $P$

> [!INDICATION]
> Écrire la projection d'un vecteur dans une base orthonormée de $H$. Comment regrouper les vecteurs de cette base dans une matrice $U$ ?

> [!INDICATION]
> Calculer ${}^tU U$, puis comparer la trace de ce produit à celle du produit dans l'autre ordre.

#### Solution

Soit $(u_1,\dots,u_k)$ une base orthonormée de $H$. Notons $U$ la matrice dont les colonnes sont ces vecteurs. Leur orthonormalité donne ${}^tU U=I_k$.

Pour tout $x\in\mathbb R^n$, la formule de projection orthogonale donne

$$\begin{aligned}
Px &= \sum_{j=1}^k \langle u_j,x\rangle u_j \\
   &= U\,{}^tU x.
\end{aligned}$$

Ainsi $P=U\,{}^tU$, d'où

$$\begin{aligned}
{}^tP &= U\,{}^tU = P,\\
P^2 &= U({}^tU U){}^tU = P.
\end{aligned}$$

La trace d'un produit est inchangée quand on permute les deux facteurs. On obtient donc $\operatorname{tr}(P)=\operatorname{tr}({}^tU U)=\operatorname{tr}(I_k)$, y compris lorsque $k=n$.

$$\boxed{\operatorname{tr}(P) = k}$$

> [!METHODE]
> Trace d'une projection = rang = dimension de l'image : pour une matrice idempotente, $\operatorname{tr}(P) = \operatorname{rang}(P)$.

### Q9 — Exercice 2.(3b) : $\|PX\|^2 = {}^tX P X$ et $E[\|PX\|^2]$

> [!INDICATION]
> Écrire $\|PX\|^2 = {}^t(PX)(PX)$ et simplifier ${}^tP\,P$ grâce à Q8.

> [!INDICATION]
> Développer ${}^tX P X$ en double somme $\sum_{i,j} P_{ij} X_i X_j$ ; appliquer la linéarité de l'espérance, puis discuter $E[X_iX_j]$ selon que $i = j$ ou $i \ne j$ (indépendance, espérance nulle).

> [!INDICATION]
> Quels coefficients $P_{ij}$ subsistent à la fin ? Que reconnaît-on ?

#### Solution

Par définition de la norme euclidienne d'une matrice colonne :

$$\|PX\|^2 = {}^t(PX)\,(PX) = {}^tX\,{}^tP\,P\,X$$

Avec ${}^tP = P$ et $P^2 = P$ (Q8) :

$$\boxed{\|PX\|^2 = {}^tX P X}$$

On développe le produit matriciel, puis on applique la linéarité de l'espérance.

$$\begin{aligned}
{}^tX P X &= \sum_{i=1}^n \sum_{j=1}^n P_{ij} X_i X_j, \\
E[\|PX\|^2] &= \sum_{i=1}^n \sum_{j=1}^n P_{ij}\,E[X_i X_j].
\end{aligned}$$

Pour $i \ne j$, l'indépendance donne $E[X_iX_j] = E[X_i]E[X_j] = 0$ ; pour $i = j$, $E[X_i^2] = \sigma^2$ (Q7). Il reste :

$$\begin{aligned}
E[\|PX\|^2] &= \sigma^2 \sum_{i=1}^n P_{ii} \\
            &= \sigma^2 \operatorname{tr}(P).
\end{aligned}$$

$$\boxed{E[\|PX\|^2] = k\sigma^2}$$

> [!PIEGE]
> Pour $i\ne j$, l'indépendance et le centrage donnent $E[X_iX_j]=0$. Sur la diagonale, $E[X_i^2]=\sigma^2$ et chaque terme contribue pour $P_{ii}\sigma^2$ à la somme. C'est ainsi qu'apparaît la trace.

### Q10 — Exercice 2.(3c) : $E[\|(I-P)X\|^2]$

> [!INDICATION]
> Écrire $X = PX + (I-P)X$ ; montrer que $PX$ et $(I-P)X$ sont orthogonaux à l'aide de ${}^tP=P$ et de $P^2=P$, puis appliquer le théorème de Pythagore.

> [!INDICATION]
> Conclure par linéarité de l'espérance avec Q7 et Q9.

#### Solution

On écrit $X = PX + (I-P)X$, avec $PX \in H$ et $(I-P)X \in H^\perp$, car :

$${}^tP(I-P) = P - P^2 = 0$$

Les deux vecteurs $PX$ et $(I-P)X$ sont donc orthogonaux, et le théorème de Pythagore donne :

$$\|X\|^2 = \|PX\|^2 + \|(I-P)X\|^2$$

Par linéarité de l'espérance, avec Q7 et Q9 :

$$E[\|(I-P)X\|^2] = E[\|X\|^2] - E[\|PX\|^2] = n\sigma^2 - k\sigma^2$$

$$\boxed{E[\|(I-P)X\|^2] = (n-k)\sigma^2}$$

> [!METHODE]
> Pour une projection orthogonale, Pythagore se transporte aux espérances : $E[\|X\|^2] = E[\|PX\|^2] + E[\|(I-P)X\|^2]$, soit $n\sigma^2 = k\sigma^2 + (n-k)\sigma^2$ — l'espérance totale $n\sigma^2$ se répartit au prorata des dimensions.

### Rappels de cours — Exercice 2

**Espérance et variance.** L'espérance est linéaire. Toute variable aléatoire réelle $Y$ de carré intégrable vérifie $E[Y^2] = \operatorname{Var}(Y) + E[Y]^2$ (Q7).

Si $Y$ et $Z$ sont intégrables et indépendantes, alors $E[YZ] = E[Y]E[Z]$ (Q9, termes $i \ne j$).

**Matrice d'une projection orthogonale.** Dans une base orthonormée, la matrice $P$ de la projection orthogonale sur $H$ est symétrique (${}^tP = P$) et idempotente ($P^2 = P$).

Dans une base adaptée à $H\oplus H^\perp$, la projection fixe les $k$ premiers vecteurs et annule les $n-k$ autres. Sa trace vaut donc $k$ (Q8).

Si $k=n$, on a $P=I$ et la seule valeur propre est $1$.

**Norme d'une matrice colonne et Pythagore.** $\|X\|^2 = {}^tX X$ ; si $u$ et $v$ sont orthogonaux, $\|u+v\|^2 = \|u\|^2 + \|v\|^2$. Ici $PX \perp (I-P)X$ car ${}^tP(I-P) = P - P^2 = 0$ (Q10).

## Bilan

**Méthodes à retenir** :

- **Intégrale à borne variable** : dériver (théorème fondamental, $F' = f$), lire le signe pour la monotonie (Q1) ; majorer l'intégrande par une fonction intégrable en $+\infty$ pour majorer $F$, dont la croissance a été établie en Q1, et en déduire une limite finie (Q2) ; changement de variable $t = 1/u$ pour évaluer la limite $\ell = 2F(1)$ (Q3).
- **Sommes de Riemann d'une fonction décroissante** : sur chaque intervalle, min et max aux bornes ; intégration et sommation donnent $s_n \le F(1) \le S_n$ ; amplitude $\frac{f(0)-f(1)}{n}$ par télescopage (Q4–Q5).
- **Projection orthogonale et espérance** : ${}^tP = P = P^2$, $\operatorname{tr}(P) = k$ ; $\|PX\|^2 = {}^tX P X$ et $E[\|PX\|^2] = \sigma^2\operatorname{tr}(P) = k\sigma^2$ (double somme + indépendance) ; Pythagore ⇒ $E[\|(I-P)X\|^2] = (n-k)\sigma^2$ (Q6–Q10).

**Pré-requis à revoir** : théorème fondamental de l'analyse, limite monotone, comparaison et changement de variable en intégration, sommes de Darboux ; linéarité de l'espérance, variance, indépendance, matrices de projections, trace, Pythagore.

**Questions classiques transposables à d'autres sujets** : Q3 (changement de variable $t \mapsto 1/t$ sur $[1,+\infty[$), Q4–Q5 (sommes de Riemann d'une fonction monotone, amplitude en $1/n$), Q9 (espérance d'une forme quadratique ${}^tX P X$ avec matrice de projection), Q10 (Pythagore matriciel + espérance).
