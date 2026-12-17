# BCE ECE — Mathématiques E (ESSEC-HEC) 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ad20fb6e78cf9fd28759455caae780fb5d2a3872#diff-b183433ae7050b9e9e301c66eea6bbe87b8da153c05323417bf337be7e3aef2e) |

## Présentation du sujet

Épreuve de **Mathématiques E (ESSEC-HEC)** du concours **BCE**, option économique, session **2020** (code sujet 288, mardi 28 avril 2020, 4 heures, sans calculatrice). Le sujet est un problème unique en trois parties et 16 questions, consacré à la « double dépense » de bitcoins : deux résultats préliminaires (probabilité de $[X \le Y]$ pour deux variables à densité indépendantes, inégalité de Boole), une compétition entre deux groupes dont les temps de résolution suivent des lois exponentielles, puis la probabilité de réussite de la stratégie de double dépense.

Notations : $q = 1-p$. On note de plus $D_n = 2S_n - n$ (notation ajoutée) : lorsque $n$ problèmes ont été résolus, $A$ en a résolu $S_n$ et $B$ en a résolu $n - S_n$, donc $D_n$ est l'avance de $A$ sur $B$.

## Partie I - Deux résultats généraux

### Q1
#### Solution

**a)** Soit $0 \le x \le x'$. Comme $[Y \le x] \subset [Y \le x']$, on a $[X \le Y] \cap [Y \le x] \subset [X \le Y] \cap [Y \le x']$, donc $H(x) \le H(x')$ par croissance de $\mathbb{P}$ : $H$ est croissante sur $\mathbb{R}^+$. De plus $H$ est majorée par 1, puisque c'est une probabilité. Une fonction croissante et majorée admet une limite finie en $+\infty$ : **$H$ est croissante sur $\mathbb{R}^+$ et admet une limite finie $\ell$ en $+\infty$.**

**b)** Pour $n \in \mathbb{N}$, posons $C_n = [X \le Y] \cap [Y \le n]$, de sorte que $H(n) = \mathbb{P}(C_n)$. La suite $(C_n)$ est croissante pour l'inclusion. Tout réel $Y(\omega)$ est inférieur à un entier, donc la réunion des $[Y \le n]$ est $\Omega$ et

$$\bigcup_{n \in \mathbb{N}} C_n = [X \le Y]$$

Par le théorème de la limite monotone, $\mathbb{P}(C_n)$ tend vers $\mathbb{P}([X \le Y])$. Or $H(n)$ tend aussi vers $\ell$ d'après a). Par unicité de la limite :

$$\boxed{\lim_{x \to +\infty} H(x) = \mathbb{P}([X \le Y])}$$

Comme $Y$ est à valeurs positives, $[Y \le 0] = [Y = 0]$, événement de probabilité nulle car $Y$ est à densité. Donc $0 \le H(0) \le \mathbb{P}([Y = 0]) = 0$ : **$H(0) = 0$.**

### Q2
#### Solution

**a)** Comme $u < v$, l'événement $[Y \le v]$ est la réunion des événements incompatibles $[Y \le u]$ et $[u < Y \le v]$. En coupant par $[X \le Y]$, on obtient deux événements incompatibles dont la réunion est $[X \le Y] \cap [Y \le v]$, donc $H(v) = H(u) + \mathbb{P}([X \le Y] \cap [u < Y \le v])$, soit

$$H(v) - H(u) = \mathbb{P}([X \le Y] \cap [u < Y \le v])$$

Si $X \le u$ et $u < Y \le v$, alors $X \le Y$. Si $X \le Y$ et $u < Y \le v$, alors $X \le v$. D'où les inclusions

$$[X \le u] \cap [u < Y \le v] \subset [X \le Y] \cap [u < Y \le v] \subset [X \le v] \cap [u < Y \le v]$$

Par indépendance de $X$ et $Y$, $\mathbb{P}([X \le u] \cap [u < Y \le v]) = F_X(u)\,(F_Y(v) - F_Y(u))$, et de même avec $v$ à la place de $u$ dans $F_X$. La croissance de $\mathbb{P}$ donne donc

$$F_X(u)\,(F_Y(v) - F_Y(u)) \le H(v) - H(u) \le F_X(v)\,(F_Y(v) - F_Y(u))$$

En divisant par $v - u > 0$ :

$$\boxed{F_X(u)\,\frac{F_Y(v) - F_Y(u)}{v-u} \le \frac{H(v) - H(u)}{v-u} \le F_X(v)\,\frac{F_Y(v) - F_Y(u)}{v-u}}$$

**b)** Comme $Y$ est à valeurs positives, $F_Y(t) = \int_0^t f_Y(s)\,ds$ pour tout $t \ge 0$. La fonction $f_Y$ étant continue sur $[0,+\infty[$, $F_Y$ est de classe $C^1$ sur $[0,+\infty[$ et $F_Y' = f_Y$ (dérivée à droite en 0). Par ailleurs $F_X$ est continue sur $\mathbb{R}$, car $X$ est à densité.

Soit $x \ge 0$ et $h > 0$. L'encadrement de a) avec $u = x$ et $v = x + h$ s'écrit

$$F_X(x)\,\frac{F_Y(x+h) - F_Y(x)}{h} \le \frac{H(x+h) - H(x)}{h} \le F_X(x+h)\,\frac{F_Y(x+h) - F_Y(x)}{h}$$

Quand $h$ tend vers $0^+$, le quotient $\frac{F_Y(x+h) - F_Y(x)}{h}$ tend vers $f_Y(x)$ et $F_X(x+h)$ tend vers $F_X(x)$ : les deux membres extrêmes tendent vers $F_X(x) f_Y(x)$. Si $x > 0$ et $0 < h \le x$, l'encadrement de a) avec $u = x - h$ et $v = x$ s'écrit

$$F_X(x-h)\,\frac{F_Y(x) - F_Y(x-h)}{h} \le \frac{H(x) - H(x-h)}{h} \le F_X(x)\,\frac{F_Y(x) - F_Y(x-h)}{h}$$

et les deux membres extrêmes tendent encore vers $F_X(x) f_Y(x)$. Par encadrement, le taux d'accroissement de $H$ en $x$ a pour limite $F_X(x) f_Y(x)$ (à droite seulement si $x = 0$) : **$H$ est dérivable en tout $x \in \mathbb{R}^+$ et $H'(x) = F_X(x) f_Y(x)$.**

**c)** La fonction $H' = F_X f_Y$ est continue sur $\mathbb{R}^+$ (produit de fonctions continues), donc $H$ est de classe $C^1$ sur $\mathbb{R}^+$ et $H(x) = H(0) + \int_0^x H'(t)\,dt$. Comme $H(0) = 0$ :

$$\boxed{H(x) = \int_0^x F_X(t) f_Y(t)\,dt}$$

### Q3
#### Solution

La fonction $t \mapsto F_X(t) f_Y(t)$ est continue sur $[0,+\infty[$ et, d'après 2c et 1b, $\int_0^x F_X(t) f_Y(t)\,dt = H(x)$ tend vers $\mathbb{P}([X \le Y])$ quand $x$ tend vers $+\infty$. L'intégrale $\int_0^{+\infty} F_X(t) f_Y(t)\,dt$ est donc convergente et

$$\boxed{\mathbb{P}([X \le Y]) = \int_0^{+\infty} F_X(t) f_Y(t)\,dt}$$

### Q4
#### Solution

L'événement $[X \le Y]$ est la réunion des événements incompatibles $[X < Y]$ et $[X = Y]$, donc $\mathbb{P}([X = Y]) = \mathbb{P}([X \le Y]) - \mathbb{P}([X < Y])$. Les deux probabilités étant égales : **$\mathbb{P}([X = Y]) = 0$.**

### Q5
#### Solution

**a)** Pour tout réel $x$, $F_X(x) = \mathbb{P}([U \le x + \theta]) = F_U(x + \theta)$. Comme $U$ suit la loi exponentielle de paramètre $\lambda$ :

$$\boxed{F_X(x) = \begin{cases} 1 - e^{-\lambda(x+\theta)} & \text{si } x \ge -\theta \\ 0 & \text{si } x < -\theta \end{cases}}$$

**b)** Les hypothèses de la question 3 sont vérifiées par $X = U - \theta$ et $Y = V$ : $X$ est à densité (transformée affine de $U$), $X$ et $V$ sont indépendantes car $U$ et $V$ le sont, $V$ est à valeurs positives et sa densité $t \mapsto \mu e^{-\mu t}$ est continue sur $[0,+\infty[$. Pour $t \ge 0$, on a $t \ge -\theta$ puisque $\theta \ge 0$, donc $F_X(t) = 1 - e^{-\lambda\theta} e^{-\lambda t}$ et

$$\mathbb{P}([U - \theta \le V]) = \int_0^{+\infty} \mu e^{-\mu t}\,dt - \mu e^{-\lambda\theta} \int_0^{+\infty} e^{-(\lambda+\mu)t}\,dt$$

Ces deux intégrales convergent : la première vaut 1 (intégrale d'une densité) et la seconde vaut $\frac{1}{\lambda+\mu}$. Ainsi

$$\boxed{\mathbb{P}([U - \theta \le V]) = 1 - \frac{\mu}{\lambda+\mu}\,e^{-\lambda\theta}}$$

### Q6
#### Solution

**a)** Pour $n = 1$, l'inégalité s'écrit $\mathbb{P}(B_1) \le \mathbb{P}(B_1)$. Soit $n \in \mathbb{N}^*$ tel que l'inégalité soit vraie au rang $n$, et posons $C_n = \bigcup_{k=1}^{n} B_k$. Alors

$$\mathbb{P}(C_n \cup B_{n+1}) = \mathbb{P}(C_n) + \mathbb{P}(B_{n+1}) - \mathbb{P}(C_n \cap B_{n+1}) \le \mathbb{P}(C_n) + \mathbb{P}(B_{n+1})$$

et l'hypothèse de récurrence donne $\mathbb{P}(C_n) \le \sum_{k=1}^{n} \mathbb{P}(B_k)$ : l'inégalité est vraie au rang $n+1$. Par récurrence, pour tout $n \in \mathbb{N}^*$ :

$$\boxed{\mathbb{P}\Bigl(\bigcup_{k=1}^{n} B_k\Bigr) \le \sum_{k=1}^{n} \mathbb{P}(B_k)}$$

**b)** La suite $(C_n)$ est croissante pour l'inclusion et sa réunion est $\bigcup_{k \ge 1} B_k$ : par le théorème de la limite monotone, $\mathbb{P}(C_n)$ tend vers $\mathbb{P}\bigl(\bigcup_{k \ge 1} B_k\bigr)$. La série $\sum \mathbb{P}(B_k)$ étant convergente à termes positifs, ses sommes partielles sont majorées par sa somme, donc d'après a)

$$\mathbb{P}(C_n) \le \sum_{k=1}^{n} \mathbb{P}(B_k) \le \sum_{k=1}^{+\infty} \mathbb{P}(B_k)$$

En passant à la limite quand $n$ tend vers $+\infty$ :

$$\boxed{\mathbb{P}\Bigl(\bigcup_{k \ge 1} B_k\Bigr) \le \sum_{k=1}^{+\infty} \mathbb{P}(B_k)}$$

## Partie II - Une compétition entre deux groupes

### Q7
#### Solution

**a)** $\sum_{k=1}^{n} X_k$ est **l'instant où le groupe $A$ achève la résolution du problème $P_n$**, c'est-à-dire le temps total mis par $A$ pour résoudre ses $n$ premiers problèmes.

**b)** Le groupe $A$ résout $P_1$, $P_2$, $P_3$, $P_4$ aux instants 5, 7, 10, 12. Le groupe $B$ résout $Q_1$, $Q_2$, $Q_3$, $Q_4$ aux instants 2, 4, 8, 10. À l'instant 10, $P_3$ et $Q_4$ sont simultanés : on place $P_3$ d'abord. Les sept premiers problèmes de la liste sont donc $(Q_1, Q_2, P_1, P_2, Q_3, P_3, Q_4)$ et

$$\boxed{(U_1, U_2, U_3, U_4, U_5, U_6, U_7) = (0, 0, 1, 1, 0, 1, 0)}$$

Le huitième problème est $P_4$ (instant 12) ou $Q_5$ (instant $10 + Y_5$) : $U_8 = 1$ si $Y_5 \ge 2$ et $U_8 = 0$ sinon. **On ne peut pas en déduire $U_8$**, car $Y_5$ n'est pas donné.

**c)** `sommeX` et `sommeY` contiennent les instants où $A$ et $B$ achèveront leur problème en cours, et `mini` l'instant du prochain problème résolu. Si `sommeX == mini`, ce problème est résolu par $A$ (y compris en cas d'égalité, conformément à la règle de simultanéité) ; sinon il l'est par $B$ et `U(k)` reste nul.

```scilab
p = input('p=')
n = input('n=')
q = 1-p

U = zeros(1, n)

sommeX = grand(1, 1, "exp", 1/p)
sommeY = grand(1, 1, "exp", 1/q)

mini = min(sommeX, sommeY)

for k = 1:n
    if sommeX == mini
        U(k) = 1
        sommeX = sommeX + grand(1, 1, "exp", 1/p)
    else
        sommeY = sommeY + grand(1, 1, "exp", 1/q)
    end
    mini = min(sommeX, sommeY)
end
disp(U)
```

**d)** Comme $S_n = U_1 + \dots + U_n$, il suffit d'ajouter à la fin du script :

```scilab
disp(sum(U))
```

### Q8
#### Solution

**a)** Le premier problème de la liste est $P_1$ (résolu à l'instant $X_1$) ou $Q_1$ (résolu à l'instant $Y_1$), et c'est $P_1$ si et seulement si $X_1 \le Y_1$, l'égalité étant tranchée en faveur de $A$. Donc $[U_1 = 1] = [X_1 \le Y_1]$. La question 5b avec $U = X_1$, $V = Y_1$, $\lambda = p$, $\mu = q$ et $\theta = 0$ donne, puisque $p + q = 1$ :

$$\boxed{\mathbb{P}([U_1 = 1]) = \mathbb{P}([X_1 \le Y_1]) = 1 - \frac{q}{p+q} = p}$$

**b)** **i.** Soit $x < 0$. Sur $[U_1 = 1] = [X_1 \le Y_1]$ on a $Y_1 - X_1 \ge 0 > x$, donc $[U_1 = 1] \cap [Y_1 - X_1 \le x] = \varnothing$. Comme $\mathbb{P}([U_1 = 1]) = p \ne 0$ : **$\mathbb{P}_{[U_1=1]}([Y_1 - X_1 \le x]) = 0$.**

**ii.** Soit $x \ge 0$. Par définition d'une probabilité conditionnelle, avec $[U_1 = 1] \cap [Y_1 - X_1 \le x] = [X_1 \le Y_1 \le X_1 + x]$ :

$$\mathbb{P}_{[U_1=1]}([Y_1 - X_1 \le x]) = \frac{1}{p}\,\mathbb{P}([X_1 \le Y_1 \le X_1 + x])$$

Comme $x \ge 0$, $[Y_1 > X_1 + x] \subset [X_1 \le Y_1]$, donc

$$\mathbb{P}([X_1 \le Y_1 \le X_1 + x]) = \mathbb{P}([X_1 \le Y_1]) - \mathbb{P}([Y_1 > X_1 + x])$$

La question 5b avec $U = Y_1$, $V = X_1$, $\lambda = q$, $\mu = p$ et $\theta = x$ donne $\mathbb{P}([Y_1 - x \le X_1]) = 1 - p\,e^{-qx}$, donc $\mathbb{P}([Y_1 > X_1 + x]) = p\,e^{-qx}$. Ainsi $\mathbb{P}([X_1 \le Y_1 \le X_1 + x]) = p\,(1 - e^{-qx})$ et

$$\boxed{\mathbb{P}_{[U_1=1]}([Y_1 - X_1 \le x]) = 1 - e^{-qx}}$$

**c)** La fonction obtenue en b), nulle sur $]-\infty, 0[$ et égale à $1 - e^{-qx}$ sur $[0,+\infty[$, est la fonction de répartition de la loi exponentielle de paramètre $q$ : **le paramètre est $q$**, celui de la loi de $Y_1$.

Les deux groupes jouent des rôles symétriques : en échangeant $X_1$ et $Y_1$, donc $p$ et $q$, **la loi conditionnelle de $X_1 - Y_1$ sachant $[U_1 = 0]$ est la loi exponentielle de paramètre $p$**. C'est l'absence de mémoire de la loi exponentielle : sachant que $A$ n'a pas terminé $P_1$ quand $B$ termine $Q_1$, le temps qu'il lui reste à y consacrer suit encore la loi $\mathcal{E}(p)$. (L'événement $[U_1 = 0] = [Y_1 < X_1]$ ne diffère de $[Y_1 \le X_1]$ que par $[X_1 = Y_1]$, de probabilité nulle d'après la question 4.)

**d)** Sachant $[U_1 = 1]$, le groupe $A$ place $P_1$ à l'instant $X_1$ et commence $P_2$, tandis que $B$ doit encore consacrer à $Q_1$ le temps $Y_1 - X_1$, qui suit la loi $\mathcal{E}(q)$ d'après c), comme $Y_1$. À partir de l'instant $X_1$, le jeu se poursuit donc dans les mêmes conditions qu'à l'instant 0 : les temps de $A$ sont $X_2, X_3, \dots$ de loi $\mathcal{E}(p)$, ceux de $B$ sont $Y_1 - X_1, Y_2, Y_3, \dots$ de loi $\mathcal{E}(q)$, tous indépendants. Le $(n+1)$-ième problème de la liste est le $n$-ième problème de ce jeu décalé. L'hypothèse $\mathbb{P}([U_n = 1]) = p$, appliquée au jeu décalé, donne

$$\boxed{\mathbb{P}_{[U_1=1]}([U_{n+1} = 1]) = p}$$

De même, sachant $[U_1 = 0]$, le groupe $B$ place $Q_1$ à l'instant $Y_1$ et commence $Q_2$, tandis que le temps que $A$ doit encore consacrer à $P_1$ est $X_1 - Y_1$, de loi $\mathcal{E}(p)$ d'après c). Le jeu repart encore dans les mêmes conditions, d'où

$$\boxed{\mathbb{P}_{[U_1=0]}([U_{n+1} = 1]) = p}$$

**e)** Les événements $[U_1 = 1]$ et $[U_1 = 0]$ forment un système complet d'événements, de probabilités $p$ et $q$ non nulles. Par la formule des probabilités totales et d) :

$$\mathbb{P}([U_{n+1} = 1]) = p \cdot p + q \cdot p = p\,(p+q) = p$$

La propriété est vraie au rang 1 (question a) et héréditaire. Par récurrence, **pour tout $n \ge 1$, $\mathbb{P}([U_n = 1]) = p$ : $U_n$ suit la loi de Bernoulli de paramètre $p$.**

### Q9
#### Solution

Pour $n \ge 1$, $S_n = U_1 + \dots + U_n$ est la somme de $n$ variables de Bernoulli de même paramètre $p$, mutuellement indépendantes : **$S_n$ suit la loi binomiale $\mathcal{B}(n, p)$**, c'est-à-dire que pour tout $k \in [\![0, n]\!]$ :

$$\boxed{\mathbb{P}([S_n = k]) = \binom{n}{k} p^k q^{n-k}}$$

($S_0$ est la variable certaine égale à 0.)

### Q10
#### Solution

Avec la notation $D_n = 2S_n - n$, l'événement $A_r$ s'écrit $A_r = \bigcup_{n \ge r} [D_n = r]$.

**a)** Pour $r = 0$, l'entier $n = 0$ convient toujours : $S_0 = 0$, donc $D_0 = 0$. Ainsi $A_0 = \Omega$ et **$a_0 = 1$.**

**b)** Soit $r \ge 1$. Pour $m \in \mathbb{N}$, posons $D'_m = \sum_{j=2}^{m+1} (2U_j - 1)$ : c'est l'avance de $A$ comptée sur les $m$ problèmes qui suivent le premier. Les variables $U_2, U_3, \dots$ sont indépendantes, de loi de Bernoulli de paramètre $p$, et indépendantes de $U_1$ (questions 8 et 9) : la suite $(D'_m)$ a la même loi que la suite $(D_m)$ et les événements qu'elle définit sont indépendants de $U_1$.

Sur $[U_1 = 1]$, on a $D_n = 1 + D'_{n-1}$ pour tout $n \ge 1$, donc

$$[U_1 = 1] \cap A_r = [U_1 = 1] \cap \bigcup_{m \ge r-1} [D'_m = r-1]$$

La réunion écrite a la probabilité de $A_{r-1}$ et est indépendante de $[U_1 = 1]$, donc

$$\boxed{\mathbb{P}_{[U_1=1]}(A_r) = \mathbb{P}(A_{r-1})}$$

Sur $[U_1 = 0]$, on a $D_n = -1 + D'_{n-1}$, donc $[U_1 = 0] \cap A_r = [U_1 = 0] \cap \bigcup_{m \ge r-1} [D'_m = r+1]$. Comme $D'_m \le m$, l'événement $[D'_m = r+1]$ est impossible pour $m < r+1$ : la réunion se réduit à $\bigcup_{m \ge r+1} [D'_m = r+1]$, qui a la probabilité de $A_{r+1}$. D'où

$$\boxed{\mathbb{P}_{[U_1=0]}(A_r) = \mathbb{P}(A_{r+1})}$$

**c)** Par la formule des probabilités totales avec le système complet $([U_1 = 1], [U_1 = 0])$, pour tout $r \ge 1$ : $a_r = p\,a_{r-1} + q\,a_{r+1}$. En divisant par $q \ne 0$ :

$$\boxed{a_{r+1} = \frac{1}{q}\,a_r - \frac{p}{q}\,a_{r-1}}$$

**d)** La suite $(a_r)$ est récurrente linéaire d'ordre 2, d'équation caractéristique $q x^2 - x + p = 0$. Son discriminant est $1 - 4pq = 1 - 4p + 4p^2 = (1-2p)^2$. Ses racines sont $x_1 = \frac{1 + (1-2p)}{2q} = 1$ et

$$x_2 = \frac{1 - (1 - 2p)}{2q} = \frac{p}{q}$$

Si $p \ne \frac{1}{2}$, les racines sont distinctes : il existe deux réels $\alpha$ et $\beta$ tels que, pour tout $r \in \mathbb{N}$,

$$\boxed{a_r = \alpha + \beta \Bigl(\frac{p}{q}\Bigr)^{r}}$$

Si $p = \frac{1}{2}$, alors $\frac{p}{q} = 1$ est racine double : il existe deux réels $\alpha$ et $\beta$ tels que, pour tout $r \in \mathbb{N}$,

$$\boxed{a_r = \alpha + \beta\,r}$$

### Q11
#### Solution

Pour tout $r$, $a_r$ est une probabilité : la suite $(a_r)$ est bornée.

Si $p = \frac{1}{2}$ : $a_r = \alpha + \beta r$. Si $\beta$ était non nul, $|a_r|$ tendrait vers $+\infty$ ; donc $\beta = 0$, puis $\alpha = a_0 = 1$.

Si $p > \frac{1}{2}$ : $a_r = \alpha + \beta \bigl(\frac{p}{q}\bigr)^r$ avec $\frac{p}{q} > 1$, donc $\bigl(\frac{p}{q}\bigr)^r$ tend vers $+\infty$. La suite étant bornée, $\beta = 0$, puis $\alpha = a_0 = 1$.

**Dans les deux cas, $a_r = 1$ pour tout $r \in \mathbb{N}$.**

### Q12
#### Solution

**a)** **i.** On a $A_{2k} = \bigcup_{n \ge 2k} [2S_n - n = 2k]$. Si $2S_n - n = 2k$, alors $n = 2(S_n - k)$ est pair : pour $n$ impair, l'événement $[2S_n - n = 2k]$ est impossible. Pour $n = 2i$, la condition $n \ge 2k$ équivaut à $i \ge k$, et $2S_{2i} - 2i = 2k$ équivaut à $S_{2i} = i + k$. Donc

$$\boxed{A_{2k} = \bigcup_{i \ge k} [S_{2i} = i + k]}$$

**ii.** Soit $i \ge k$. D'après la question 9, $S_{2i}$ suit la loi $\mathcal{B}(2i, p)$ (pour $i = 0$, $S_0 = 0$ et la formule reste vraie). Comme $0 \le i + k \le 2i$ :

$$\boxed{\mathbb{P}([S_{2i} = i + k]) = \binom{2i}{i+k} p^{i+k} q^{i-k}}$$

**iii.** Par la formule du binôme, $\sum_{j=0}^{2i} \binom{2i}{j} = (1+1)^{2i} = 4^i$. Tous les termes de cette somme sont positifs et $\binom{2i}{i+k}$ est l'un d'eux, puisque $0 \le i + k \le 2i$. Donc

$$\boxed{\binom{2i}{i+k} \le 4^i}$$

**iv.** Pour tout $i \ge k$, d'après ii et iii :

$$0 \le \mathbb{P}([S_{2i} = k + i]) \le 4^i p^{i+k} q^{i-k} = \Bigl(\frac{p}{q}\Bigr)^{k} (4pq)^i$$

Comme $p < \frac{1}{2}$, on a $0 < 1 - 2p < 1$, donc $4pq = 1 - (1-2p)^2 \in \,]0,1[$ : la série géométrique $\sum (4pq)^i$ converge. Par comparaison de séries à termes positifs, la série $\sum_{i \ge k} \mathbb{P}([S_{2i} = k+i])$ converge et

$$\sum_{i=k}^{+\infty} \mathbb{P}([S_{2i} = k + i]) \le \Bigl(\frac{p}{q}\Bigr)^{k} \sum_{i=k}^{+\infty} (4pq)^i$$

La somme de droite vaut $\frac{(4pq)^k}{1 - 4pq}$, d'où

$$\boxed{\sum_{i=k}^{+\infty} \mathbb{P}([S_{2i} = k + i]) \le \Bigl(\frac{p}{q}\Bigr)^{k} \frac{(4pq)^k}{1 - 4pq}}$$

**b)** D'après a) i, l'inégalité de Boole (question 6b, la série étant convergente d'après a) iv) puis a) iv donnent

$$0 \le a_{2k} \le \sum_{i=k}^{+\infty} \mathbb{P}([S_{2i} = i + k]) \le \Bigl(\frac{p}{q}\Bigr)^{k} \frac{(4pq)^k}{1 - 4pq}$$

Comme $p < \frac{1}{2}$, on a $0 < \frac{p}{q} < 1$ et $0 < 4pq < 1$ : le majorant tend vers 0 quand $k$ tend vers $+\infty$. Par encadrement :

$$\boxed{\lim_{k \to +\infty} a_{2k} = 0}$$

**c)** Ici $p \ne \frac{1}{2}$, donc $a_r = \alpha + \beta \bigl(\frac{p}{q}\bigr)^r$ avec $0 < \frac{p}{q} < 1$ (question 10d). Alors $a_{2k}$ tend vers $\alpha$ quand $k$ tend vers $+\infty$, donc $\alpha = 0$ d'après b). Enfin $a_0 = 1$ donne $\beta = 1$. Pour tout entier naturel $r$ :

$$\boxed{a_r = \Bigl(\frac{p}{q}\Bigr)^{r}}$$

## Partie III - La blockchain et la stratégie de la double dépense

### Q13
#### Solution

**a)** Soit $k \in \mathbb{N}$. Si $T_n = k$, alors au moment où l'on place $Q_n$ la liste contient $n$ problèmes résolus par $B$ et $k$ par $A$, soit $n + k$ problèmes, et le dernier placé est $Q_n$ : $U_{n+k} = 0$, et les $n+k-1$ problèmes précédents comptent $k$ problèmes de $A$, soit $S_{n+k-1} = k$. Réciproquement, si $S_{n+k-1} = k$ et $U_{n+k} = 0$, les $n+k-1$ premiers problèmes comptent $k$ problèmes de $A$ et $n-1$ de $B$, et le suivant est résolu par $B$ : c'est $Q_n$, placé alors que $A$ a résolu $k$ problèmes, donc $T_n = k$. Ainsi

$$\boxed{[T_n = k] = [S_{n+k-1} = k] \cap [U_{n+k} = 0]}$$

**b)** $S_{n+k-1}$ ne dépend que de $U_1, \dots, U_{n+k-1}$ : elle est indépendante de $U_{n+k}$ (question 9 et lemme des coalitions). Comme $S_{n+k-1}$ suit la loi $\mathcal{B}(n+k-1, p)$ et $\mathbb{P}([U_{n+k} = 0]) = q$ :

$$\mathbb{P}([T_n = k]) = \binom{n+k-1}{k} p^k q^{n-1} \times q$$

$$\boxed{\mathbb{P}([T_n = k]) = \binom{n+k-1}{k} p^k q^n}$$

### Q14
#### Solution

**a)** Les événements $[T_n = k]$, $k \in \mathbb{N}$, forment un système complet d'événements. À l'instant $t$, $A$ a résolu $T_n$ problèmes et $B$ en a résolu $n$.

Si $k \ge n+1$ : sur $[T_n = k]$, $A$ devance déjà strictement $B$ à l'instant $t$, donc $G_n$ est réalisé et $\mathbb{P}([T_n = k] \cap G_n) = \mathbb{P}([T_n = k])$.

Si $k \le n$ : sur $[T_n = k]$, l'avance de $A$ vaut $k - n \le 0$ à l'instant $t$. Elle varie ensuite de $\pm 1$ à chaque problème placé : elle devient strictement positive si et seulement si elle atteint 1, c'est-à-dire si, parmi les problèmes placés après $Q_n$, il arrive que $A$ en ait résolu $n+1-k$ de plus que $B$. Cet événement ne dépend que de $U_{n+k+1}, U_{n+k+2}, \dots$ : il est indépendant de $[T_n = k]$, qui ne dépend que de $U_1, \dots, U_{n+k}$, et il a pour probabilité $a_{n+1-k}$, comme en 10b. Donc $\mathbb{P}([T_n = k] \cap G_n) = \mathbb{P}([T_n = k])\,a_{n+1-k}$.

La formule des probabilités totales donne alors

$$\boxed{\mathbb{P}(G_n) = \mathbb{P}([T_n \ge n+1]) + \sum_{k=0}^{n} \mathbb{P}([T_n = k])\,a_{n+1-k}}$$

**b)** Si $p \ge \frac{1}{2}$, tous les $a_r$ valent 1 (question 11), donc

$$\mathbb{P}(G_n) = \mathbb{P}([T_n \ge n+1]) + \mathbb{P}([T_n \le n])$$

soit **$\mathbb{P}(G_n) = 1$.**

**c)** Si $p < \frac{1}{2}$, alors $a_{n+1-k} = \bigl(\frac{p}{q}\bigr)^{n+1-k}$ (question 12c) et $\mathbb{P}([T_n \ge n+1]) = 1 - \sum_{k=0}^{n} \mathbb{P}([T_n = k])$. Donc

$$\mathbb{P}(G_n) = 1 - \sum_{k=0}^{n} \mathbb{P}([T_n = k]) \Bigl(1 - \Bigl(\frac{p}{q}\Bigr)^{n+1-k}\Bigr)$$

Or, d'après 13b, $p^k q^n \bigl(\frac{p}{q}\bigr)^{n+1-k} = p^{n+1} q^{k-1}$. D'où

$$\boxed{\mathbb{P}(G_n) = 1 - \sum_{k=0}^{n} \binom{n+k-1}{k} \bigl(p^k q^n - p^{n+1} q^{k-1}\bigr)}$$

### Q15
#### Solution

**a)** Comme $1 - p = q$ et $1 - q = p$ :

$$u_n(p) = \sum_{k=0}^{n} \binom{n+k-1}{k} p^k q^n$$

$$\frac{p}{q}\,u_n(q) = \sum_{k=0}^{n} \binom{n+k-1}{k} p^{n+1} q^{k-1}$$

La formule de 14c s'écrit donc

$$\boxed{\mathbb{P}(G_n) = 1 - u_n(p) + \frac{p}{q}\,u_n(q)}$$

**b)** Posons $\sigma_n(x) = \sum_{k=0}^{n} \binom{n+k-1}{k} x^k$, de sorte que $u_n(x) = (1-x)^n \sigma_n(x)$. Pour $k \ge 1$, la formule de Pascal donne $\binom{n+k}{k} = \binom{n+k-1}{k} + \binom{n+k-1}{k-1}$, et pour $k = 0$ on a $\binom{n}{0} = \binom{n-1}{0} = 1$. Donc

$$\sigma_{n+1}(x) = \sum_{k=0}^{n+1} \binom{n+k-1}{k} x^k + \sum_{k=1}^{n+1} \binom{n+k-1}{k-1} x^k$$

La première somme vaut $\sigma_n(x) + \binom{2n}{n+1} x^{n+1}$. Le changement d'indice $j = k-1$ transforme la seconde en

$$x \sum_{j=0}^{n} \binom{n+j}{j} x^j = x \Bigl(\sigma_{n+1}(x) - \binom{2n+1}{n+1} x^{n+1}\Bigr)$$

On en déduit

$$(1-x)\,\sigma_{n+1}(x) = \sigma_n(x) + x^{n+1} \Bigl(\binom{2n}{n+1} - \binom{2n+1}{n+1} x\Bigr)$$

En multipliant par $(1-x)^n$ :

$$\boxed{u_{n+1}(x) = u_n(x) + (1-x)^n x^{n+1} \Bigl(\binom{2n}{n+1} - \binom{2n+1}{n+1} x\Bigr)}$$

**c)** La relation de b) en $x = p$, puis en $x = q$ multipliée par $\frac{p}{q}$, donne

$$u_{n+1}(p) = u_n(p) + p^{n+1} q^n \Bigl(\binom{2n}{n+1} - \binom{2n+1}{n+1} p\Bigr)$$

$$\frac{p}{q}\,u_{n+1}(q) = \frac{p}{q}\,u_n(q) + p^{n+1} q^n \Bigl(\binom{2n}{n+1} - \binom{2n+1}{n+1} q\Bigr)$$

Par différence, d'après a) aux rangs $n$ et $n+1$ :

$$\mathbb{P}(G_{n+1}) = \mathbb{P}(G_n) - p^{n+1} q^n (q - p) \binom{2n+1}{n+1}$$

Comme $p^{n+1} q^n (q-p) = \bigl(1 - \frac{p}{q}\bigr) (pq)^{n+1}$ :

$$\boxed{\mathbb{P}(G_{n+1}) = \mathbb{P}(G_n) - \Bigl(1 - \frac{p}{q}\Bigr) (pq)^{n+1} \binom{2n+1}{n+1}}$$

**d)** Initialisation : $u_1(x) = (1-x)(1+x) = 1 - x^2$, donc d'après a)

$$\mathbb{P}(G_1) = p^2 + \frac{p}{q}\,(1 - q^2) = \frac{p}{q} - p\,(q - p)$$

et la formule annoncée donne au rang 1 : $\frac{p}{q} - \bigl(1 - \frac{p}{q}\bigr) \binom{1}{1} pq = \frac{p}{q} - p\,(q-p)$. Elle est vraie pour $n = 1$.

Hérédité : si la formule est vraie au rang $n$, la question c) donne, puisque $\binom{2n+1}{n+1} = \binom{2(n+1)-1}{n+1}$,

$$\mathbb{P}(G_{n+1}) = \frac{p}{q} - \Bigl(1 - \frac{p}{q}\Bigr) \sum_{k=1}^{n} \binom{2k-1}{k} (pq)^k - \Bigl(1 - \frac{p}{q}\Bigr) \binom{2(n+1)-1}{n+1} (pq)^{n+1}$$

qui est la formule au rang $n+1$. Par récurrence, pour tout $n \in \mathbb{N}^*$ :

$$\boxed{\mathbb{P}(G_n) = \frac{p}{q} - \Bigl(1 - \frac{p}{q}\Bigr) \sum_{k=1}^{n} \binom{2k-1}{k} (pq)^k}$$

### Q16
#### Solution

**a)** Pour $k \in [\![1, n]\!]$, comme $(n-1) - (k-1) = n - k$ :

$$\binom{n}{k} = \frac{n!}{k!\,(n-k)!} = \frac{n}{k} \times \frac{(n-1)!}{(k-1)!\,(n-k)!} = \frac{n}{k} \binom{n-1}{k-1}$$

En appliquant cette formule $k$ fois, jusqu'à $\binom{n-k}{0} = 1$, on obtient $\binom{n}{k} = \prod_{j=1}^{k} \frac{n-k+j}{j}$, d'où la fonction :

```scilab
function c = binom(n, k)
    c = 1
    for j = 1:k
        c = c * (n - k + j) / j
    end
endfunction
```

Après le passage $j$ de la boucle, `c` contient $\binom{n-k+j}{j}$ ; pour $k = 0$, la boucle n'est pas exécutée et la fonction renvoie 1.

**b)** D'après 15c, la suite $(\mathbb{P}(G_n))$ est décroissante (car $p < q$) et se calcule de proche en proche à partir de $\mathbb{P}(G_1) = \frac{p}{q} - \bigl(1 - \frac{p}{q}\bigr) pq$. On augmente $n$ tant que $\mathbb{P}(G_n) > \varepsilon$ :

```scilab
p = input('p=')
epsilon = input('epsilon=')
q = 1-p
n = 1
G = p/q - (1 - p/q)*p*q
while G > epsilon
    n = n + 1
    G = G - (1 - p/q)*binom(2*n-1, n)*(p*q)^n
end
disp(n)
```

L'existence de $n_p$ pour tout $\varepsilon > 0$, c'est-à-dire l'arrêt de la boucle, est admise par l'énoncé. Contrôle à la main pour $p = 0{,}1$ et $\varepsilon = 10^{-4}$ : $\mathbb{P}(G_6) \approx 1{,}1 \times 10^{-4}$ et $\mathbb{P}(G_7) \approx 3{,}7 \times 10^{-5}$, donc $n_p = 7$, valeur lue sur le graphique de l'énoncé.

## Bilan

- Partie I : $\mathbb{P}([X \le Y]) = \int_0^{+\infty} F_X(t) f_Y(t)\,dt$, puis $\mathbb{P}([U - \theta \le V]) = 1 - \frac{\mu}{\lambda+\mu} e^{-\lambda\theta}$ pour des lois exponentielles, et l'inégalité de Boole.
- Partie II : les $U_n$ suivent la loi de Bernoulli de paramètre $p$, $S_n$ suit la loi $\mathcal{B}(n,p)$, et $a_r = \bigl(\frac{p}{q}\bigr)^r$ si $p < \frac{1}{2}$, $a_r = 1$ si $p \ge \frac{1}{2}$.
- Partie III : $\mathbb{P}([T_n = k]) = \binom{n+k-1}{k} p^k q^n$ ; $\mathbb{P}(G_n) = 1$ si $p \ge \frac{1}{2}$, et $\mathbb{P}(G_n) = \frac{p}{q} - \bigl(1 - \frac{p}{q}\bigr) \sum_{k=1}^{n} \binom{2k-1}{k} (pq)^k$ si $p < \frac{1}{2}$.
