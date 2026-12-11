# BEL BL — Mathématiques (oral, tronc commun) — 18 juin, planche 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve orale de mathématiques du concours 2024 d'entrée à l'ENS Paris, voie B/L (banque d'épreuves littéraires), planche 1 du mardi 18 juin 2024. Le candidat traite **les deux exercices** et les présente tous deux, dans l'ordre de son choix : 90 minutes de préparation, puis une interrogation d'environ 30 minutes — présentation des résultats sans intervention du jury (interrompue au bout de 15 minutes), puis questions du jury, au besoin avec des indications.

**Découpage et notions mobilisées** :

- **Exercice 1 (analyse), Q1–Q5** : théorème fondamental de l'analyse et monotonie ; comparaison $f(t) \le 1/t^2$ pour $t \ge 1$ et limite d'une fonction croissante majorée ; changement de variable $t = 1/u$ dans une intégrale impropre ; sommes de Riemann de la fonction décroissante $f$ sur $[0,1]$ (sommes de Darboux, télescopage).
- **Exercice 2 (algèbre linéaire et probabilités), Q6–Q10** : linéarité de l'espérance, $E[X^2] = \operatorname{Var}(X) + E[X]^2$, indépendance ; matrice d'une projection orthogonale dans une base orthonormée (symétrie, idempotence, trace = dimension) ; norme euclidienne d'une matrice colonne $\|X\|^2 = {}^tX X$ ; théorème de Pythagore.

**Difficulté et gestion du temps** : à l'oral, 30 minutes pour deux exercices — présenter d'abord celui où l'on est le plus à l'aise, en insistant sur les points clés du raisonnement plutôt que sur le détail des calculs. **Questions abordables à ne pas laisser passer** : Q1 (dérivée = f), Q2 (majoration par $1/t^2$), Q6 et Q7 (linéarité de l'espérance), Q8 (trace = k), Q10 (Pythagore). **Questions qui demandent le plus de soin** : Q3 (changement de variable dans l'intégrale impropre) et Q9 (double somme, indépendance, apparition de la trace).

**Limite de la source** : dans l'extraction texte du sujet, la matrice colonne $X$, la norme $\|X\|$, la transposée ${}^tP$ et le symbole de la limite $\ell$ sont partiellement illisibles ; la méthode et les réponses sont déductibles du texte, rien n'est inventé (voir la revue).

## Exercice 1 — Fonction $F$ et sommes de Riemann

Cet exercice enchaîne l'étude qualitative de $F(x) = \int_0^x f(t)\,dt$ (Q1–Q3) et l'encadrement de $F(1)$ par des sommes de Riemann (Q4–Q5). **Rappel de cours** : si $f$ est continue sur un intervalle $I$ et $a \in I$, alors $x \mapsto \int_a^x f(t)\,dt$ est dérivable sur $I$ et sa dérivée vaut $f(x)$ (théorème fondamental de l'analyse) ; une fonction croissante et majorée sur $[0,+\infty[$ admet une limite finie en $+\infty$ ; si $f$ est monotone sur $[a,b]$, les sommes de Riemann « à gauche » et « à droite » encadrent $\int_a^b f$ (ce sont les sommes de Darboux supérieure et inférieure).

### Q1 — Exercice 1.(1) : dérivabilité et monotonie de $F$

> [!INDICATION]
> Ne pas chercher à calculer $F$ : $F$ est une intégrale à borne variable, donc dérivable dès que l'intégrande est continue.

> [!INDICATION]
> Le signe de $F'$ se lit directement sur $f$ ; conclure sur la monotonie de $F$.

#### Solution

Posons $f(t) = \frac{1}{\sqrt{1+t^4}}$. La fonction $f$ est continue et strictement positive sur $[0,+\infty[$. D'après le théorème fondamental de l'analyse, $F$ est de classe $C^1$ sur $[0,+\infty[$ et :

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

$$\int_1^x \frac{dt}{t^2} = \left[-\frac{1}{t}\right]_1^x = 1 - \frac{1}{x} \le 1$$

Donc $F(x) \le F(1)+1$ pour tout $x \ge 1$. Pour $0 \le x \le 1$, la croissance de $F$ (Q1) donne $F(x) \le F(1) \le F(1)+1$. Ainsi $F$ est majorée par $F(1)+1$ sur $[0,+\infty[$. Étant croissante et majorée, elle admet une limite finie en $+\infty$ :

$$\boxed{\ell = \lim_{x\to+\infty} F(x) \in \mathbb{R}}$$

avec $\ell \le F(1)+1$.

> [!PIEGE]
> La majoration $f(t) \le 1/t^2$ vaut en fait pour tout $t > 0$, mais $1/t^2$ n'est pas intégrable au voisinage de 0 : c'est pourquoi on coupe l'intégrale en 1, où $F$ vaut déjà $F(1)$.

> [!METHODE]
> Croissante + majorée ⇒ limite finie en $+\infty$ (théorème de la limite monotone) ; pour la valeur de cette limite, voir Q3.

### Q3 — Exercice 1.(3) : $\ell = 2F(1)$

> [!INDICATION]
> Écrire $\ell$ comme intégrale impropre sur $[0,+\infty[$ et la couper en 1 : il reste à calculer $\int_1^{+\infty} f$.

> [!INDICATION]
> Sur $[1,+\infty[$, poser le changement de variable $t = 1/u$ : exprimer $\sqrt{1+t^4}$ et $dt$ en fonction de $u$.

> [!INDICATION]
> Les bornes s'échangent ($1 \leftrightarrow 1$, $+\infty \leftrightarrow 0^+$) : reconnaître une intégrale déjà rencontrée.

#### Solution

Par définition de $\ell$ :

$$\ell = \int_0^{+\infty} f(t)\,dt = F(1) + \int_1^{+\infty} \frac{dt}{\sqrt{1+t^4}}$$

Posons $t = \frac{1}{u}$, donc $dt = -\frac{du}{u^2}$. Pour $u > 0$ :

$$\sqrt{1+t^4} = \sqrt{1+\frac{1}{u^4}} = \frac{\sqrt{1+u^4}}{u^2}$$

d'où :

$$\frac{dt}{\sqrt{1+t^4}} = -\frac{du}{\sqrt{1+u^4}}$$

Les bornes se lisent $t = 1 \leftrightarrow u = 1$ et $t \to +\infty \leftrightarrow u \to 0^+$, donc :

$$\int_1^{+\infty} \frac{dt}{\sqrt{1+t^4}} = \int_0^1 \frac{du}{\sqrt{1+u^4}} = F(1)$$

Finalement :

$$\boxed{\ell = F(1) + F(1) = 2F(1)}$$

> [!METHODE]
> Le changement de variable $t \mapsto 1/t$ échange $[0,1]$ et $[1,+\infty[$ dès que l'expression $1+t^4$ y est « invariante à un facteur $t^4$ près » : ici $\sqrt{1+t^4} = \frac{\sqrt{1+u^4}}{u^2}$ compense exactement le $dt = -\frac{du}{u^2}$.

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

$$S_n - s_n = \frac{1}{n}\left(\sum_{k=0}^{n-1} f\left(\frac{k}{n}\right) - \sum_{k=1}^{n} f\left(\frac{k}{n}\right)\right) = \frac{f(0)-f(1)}{n}$$

Comme $f(0) = 1$ et $f(1) = \frac{1}{\sqrt{2}}$ :

$$\boxed{S_n - s_n = \frac{1}{n}\left(1 - \frac{1}{\sqrt{2}}\right)}$$

> [!METHODE]
> Pour une fonction monotone, l'amplitude de l'encadrement de Darboux vaut $\frac{b-a}{n}\,(f(a)-f(b))$ : elle tend vers 0, ce qui redémontre l'intégrabilité de $f$ et redonne $F(1)$ comme limite des sommes de Riemann.

### Rappels de cours — Exercice 1

**Théorème fondamental de l'analyse.** Si $f$ est continue sur $[a,b]$, alors $G(x) = \int_a^x f(t)\,dt$ est dérivable sur $[a,b]$ et $G' = f$ (Q1).

**Limite monotone.** Toute fonction croissante et majorée sur $[0,+\infty[$ admet une limite finie en $+\infty$ (Q2).

**Comparaison et changement de variable.** Pour majorer une intégrale impropre, on compare l'intégrande à une fonction intégrable ($f(t) \le 1/t^2$ en $+\infty$, Q2). Pour calculer $\int_1^{+\infty} \frac{dt}{\sqrt{1+t^4}}$, le changement de variable $t = 1/u$ donne $\frac{dt}{\sqrt{1+t^4}} = -\frac{du}{\sqrt{1+u^4}}$ et échange les bornes (Q3) : $\int_1^{+\infty} = \int_0^1$, d'où $\ell = 2F(1)$.

**Sommes de Darboux d'une fonction monotone.** Si $f$ est décroissante sur $[0,1]$, alors sur $\left[\frac{k-1}{n},\frac{k}{n}\right]$ : $f(k/n) \le f(t) \le f((k-1)/n)$ ; en intégrant et en sommant (Q4) : $s_n \le F(1) \le S_n$, avec $S_n - s_n = \frac{f(0)-f(1)}{n}$ (Q5).

## Exercice 2 — Projection orthogonale et espérances

$X$ désigne la matrice colonne des $X_i$, et $P$ la matrice, dans la base canonique de $\mathbb{R}^n$, de la projection orthogonale sur le sous-espace $H$ de dimension $k$. **Rappel de cours** : l'espérance est linéaire ; $E[X^2] = \operatorname{Var}(X) + E[X]^2$ ; si $X$ et $Y$ sont indépendantes, $E[XY] = E[X]E[Y]$ ; la norme euclidienne d'une matrice colonne est $\|X\|^2 = {}^tX X$ ; dans une base orthonormée, la matrice d'une projection orthogonale est symétrique et idempotente, et sa trace vaut la dimension de l'image.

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

$$\boxed{E[\|X\|^2] = \sum_{i=1}^n E[X_i^2] = n\sigma^2}$$

### Q8 — Exercice 2.(3a) : ${}^tP = P = P^2$, trace de $P$

> [!INDICATION]
> La base canonique est orthonormée et $P$ est la matrice d'une projection orthogonale : quelles propriétés ont une telle matrice (symétrie, idempotence) ?

> [!INDICATION]
> Pour la trace : quelles sont les valeurs propres de $P$ (sur $H$, sur $H^\perp$) ? La trace est la somme des valeurs propres.

#### Solution

Notons $p$ la projection orthogonale sur $H$. Elle vérifie $p \circ p = p$ et est autoadjointe : $\langle p(x), y \rangle = \langle x, p(y) \rangle$ pour tous $x, y$. Dans la base canonique (orthonormée), sa matrice $P$ vérifie donc :

$$P^2 = P$$

$${}^tP = P$$

Les valeurs propres de $P$ sont $1$ sur $H$ (dimension $k$) et $0$ sur $H^\perp$ (dimension $n-k$) ; la trace, invariante par changement de base, vaut la somme des valeurs propres :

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

En développant le produit matriciel :

$${}^tX P X = \sum_{i=1}^n \sum_{j=1}^n P_{ij} X_i X_j$$

Par linéarité de l'espérance :

$$E[\|PX\|^2] = \sum_{i=1}^n \sum_{j=1}^n P_{ij}\,E[X_i X_j]$$

Pour $i \ne j$, l'indépendance donne $E[X_iX_j] = E[X_i]E[X_j] = 0$ ; pour $i = j$, $E[X_i^2] = \sigma^2$ (Q7). Il reste :

$$E[\|PX\|^2] = \sigma^2 \sum_{i=1}^n P_{ii} = \sigma^2 \operatorname{tr}(P)$$

$$\boxed{E[\|PX\|^2] = k\sigma^2}$$

> [!PIEGE]
> L'indépendance ne donne $E[X_iX_j] = 0$ que pour $i \ne j$ (grâce à l'espérance nulle) : les termes diagonaux $i = j$ contribuent chacun $\sigma^2$, et leur somme fait apparaître la trace.

### Q10 — Exercice 2.(3c) : $E[\|(I-P)X\|^2]$

> [!INDICATION]
> Écrire $X = PX + (I-P)X$ ; montrer que $PX$ et $(I-P)X$ sont orthogonaux grâce à $P^2 = P$, puis appliquer le théorème de Pythagore.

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
> Pour une projection orthogonale, Pythagore se transporte aux espérances : $E[\|X\|^2] = E[\|PX\|^2] + E[\|(I-P)X\|^2]$, soit $n\sigma^2 = k\sigma^2 + (n-k)\sigma^2$ — le $\sigma^2$ se répartit au prorata des dimensions.

### Rappels de cours — Exercice 2

**Espérance et variance.** L'espérance est linéaire. Pour toute variable aléatoire réelle $X$ de carré intégrable : $E[X^2] = \operatorname{Var}(X) + E[X]^2$ (Q7). Si $X$ et $Y$ sont indépendantes, $E[XY] = E[X]E[Y]$ (Q9, termes $i \ne j$).

**Matrice d'une projection orthogonale.** Dans une base orthonormée, la matrice $P$ de la projection orthogonale sur $H$ est symétrique (${}^tP = P$) et idempotente ($P^2 = P$) ; ses valeurs propres sont $1$ (multiplicité $\dim H = k$) et $0$ (multiplicité $n-k$), donc $\operatorname{tr}(P) = k$ (Q8).

**Norme d'une matrice colonne et Pythagore.** $\|X\|^2 = {}^tX X$ ; si $u$ et $v$ sont orthogonaux, $\|u+v\|^2 = \|u\|^2 + \|v\|^2$. Ici $PX \perp (I-P)X$ car ${}^tP(I-P) = P - P^2 = 0$ (Q10).

## Bilan

**Méthodes à retenir** :

- **Intégrale à borne variable** : dériver (théorème fondamental, $F' = f$), lire le signe pour la monotonie (Q1) ; majorer l'intégrande par une fonction intégrable en $+\infty$ pour obtenir croissance + majoration, donc limite finie (Q2) ; changement de variable $t = 1/u$ pour évaluer la limite $\ell = 2F(1)$ (Q3).
- **Sommes de Riemann d'une fonction monotone** : sur chaque intervalle, min et max aux bornes ; intégration et sommation donnent $s_n \le F(1) \le S_n$ ; amplitude $\frac{f(0)-f(1)}{n}$ par télescopage (Q4–Q5).
- **Projection orthogonale et espérance** : ${}^tP = P = P^2$, $\operatorname{tr}(P) = k$ ; $\|PX\|^2 = {}^tX P X$ et $E[\|PX\|^2] = \sigma^2\operatorname{tr}(P) = k\sigma^2$ (double somme + indépendance) ; Pythagore ⇒ $E[\|(I-P)X\|^2] = (n-k)\sigma^2$ (Q6–Q10).

**Pré-requis à revoir** : théorème fondamental de l'analyse, limite monotone, comparaison et changement de variable en intégration, sommes de Darboux ; linéarité de l'espérance, variance, indépendance, matrices de projections, trace, Pythagore.

**Questions classiques transposables à d'autres sujets** : Q3 (changement de variable $t \mapsto 1/t$ sur $[1,+\infty[$), Q4–Q5 (sommes de Riemann d'une fonction monotone, amplitude en $1/n$), Q9 (espérance d'une forme quadratique ${}^tX P X$ avec matrice de projection), Q10 (Pythagore matriciel + espérance).

**Limites** : aucune figure dans ce sujet ; seuls quelques symboles (matrice colonne $X$, norme, transposée, limite $\ell$) sont partiellement illisibles dans l'extraction texte, sans conséquence sur les méthodes ni les réponses — la limite est détaillée dans la revue.
