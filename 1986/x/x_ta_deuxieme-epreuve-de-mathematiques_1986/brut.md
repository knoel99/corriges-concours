# X TA — Deuxième épreuve de mathématiques 1986 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3dfc3859778fb44eaf3be4cc54e5c576180d11a5#diff-d3ba5702085b24996e891b0e0605ce5fdaabc0d42c34e655f32d332469c6600b) |

## Présentation du sujet

Cette épreuve de quatre heures comporte deux parties. La première établit une formule aux deux extrémités d'un intervalle, puis en tire la formule de Taylor avec reste intégral et deux formules symétriques. La seconde étudie l'opérateur de différence sur les polynômes et l'applique aux coefficients d'un développement limité.

## Partie I

### Q1

#### Solution

**a)** En évaluant (1) aux deux bornes, on obtient

$$F(1)=\sum_{k=0}^n(-1)^k h^kP^{(n-k)}(1)f^{(k)}(x+h)$$

$$F(0)=\sum_{k=0}^n(-1)^k h^kP^{(n-k)}(0)f^{(k)}(x)$$

Pour $t\in I$, on a $x+ht\in I$. Comme $f\in\mathcal C^{n+1}(I)$, chaque terme de $F$ est de classe $\mathcal C^1$. La dérivation donne

$$F'(t)=\sum_{k=0}^n(-1)^k h^kP^{(n-k+1)}(t)f^{(k)}(x+ht)+\sum_{k=0}^n(-1)^k h^{k+1}P^{(n-k)}(t)f^{(k+1)}(x+ht)$$

Le terme d'indice $0$ de la première somme est nul puisque $P^{(n+1)}=0$. Après le décalage d'indice $j=k+1$ dans la seconde, les termes d'indices $1$ à $n$ se compensent. Il reste

$$\boxed{F'(t)=(-1)^n h^{n+1}P(t)f^{(n+1)}(x+ht)}$$

**b)** Posons

$$R_n(h)=\int_0^1 P(t)f^{(n+1)}(x+ht)\,\mathrm dt$$

Le théorème fondamental de l'analyse donne

$$F(1)-F(0)=(-1)^n h^{n+1}R_n(h)$$

Dans la différence des expressions calculées en a), les termes d'indice $0$ donnent $P^{(n)}(0)(f(x+h)-f(x))$, car $P^{(n)}$ est constante. En isolant cette contribution et en divisant par $P^{(n)}(0)$, qui est non nul, on obtient la relation (2)

$$\boxed{f(x+h)-f(x)=\sum_{k=1}^n\frac{(-1)^{k-1}h^k}{P^{(n)}(0)}\bigl(P^{(n-k)}(1)f^{(k)}(x+h)-P^{(n-k)}(0)f^{(k)}(x)\bigr)+\frac{(-1)^n h^{n+1}}{P^{(n)}(0)}R_n(h)}$$

**c)** Pour $P(t)=(t-1)^n$, on a $P^{(n)}(0)=n!$. Pour $1\le k\le n$, la dérivée $P^{(n-k)}$ vaut zéro en $1$ et vérifie

$$P^{(n-k)}(0)=\frac{n!}{k!}(-1)^k$$

En reportant dans (2), on retrouve la **formule de Taylor avec reste intégral**

$$\boxed{f(x+h)=\sum_{k=0}^n\frac{h^k}{k!}f^{(k)}(x)+\frac{h^{n+1}}{n!}\int_0^1(1-t)^n f^{(n+1)}(x+ht)\,\mathrm dt}$$

Comme $\lvert P(t)\rvert=(1-t)^n$ sur $[0,1]$, l'inégalité triangulaire donne

$$\boxed{\lvert R_n(h)\rvert\le\frac{M_{n+1}(f)}{n+1}}$$

Le terme de reste dans la formule de Taylor est donc majoré en valeur absolue par $h^{n+1}M_{n+1}(f)/(n+1)!$.

**d)** Pour $a\in\mathbb R$, écrivons le polynôme $Q(a+t)$ sous la forme $\sum_{k=0}^n b_k t^k$. En dérivant $k$ fois en $t$ et en évaluant en zéro, on obtient $k!b_k=Q^{(k)}(a)$. D'où (3), pour tous réels $a$ et $t$,

$$\boxed{Q(t+a)=Q(a)+\sum_{k=1}^n\frac{t^k}{k!}Q^{(k)}(a)}$$

### Q2

#### Solution

**a)** Ici $n=2p$ et $P(t)=t^p(1-t)^p$. Le binôme de Newton donne

$$P(t)=\sum_{j=0}^p(-1)^j\binom pj t^{p+j}$$

Par identification des coefficients dans (3) avec $a=0$, on a $P^{(k)}(0)=0$ pour $0\le k<p$. Pour $p\le k\le 2p$,

$$\boxed{P^{(k)}(0)=(-1)^{k-p}k!\binom p{k-p}}$$

En dérivant $k$ fois l'identité $P(1-t)=P(t)$ et en évaluant en zéro, on obtient, pour $0\le k\le 2p$,

$$\boxed{P^{(k)}(1)=(-1)^kP^{(k)}(0)}$$

**b)** Posons $w(t)=t(1-t)$, de sorte que $I_p=\int_0^1w(t)^p\,\mathrm dt$. Pour $p\ge1$, la fonction $(2t-1)w(t)^p$ s'annule aux deux bornes. Sa dérivée vaut $2w(t)^p-p(2t-1)^2w(t)^{p-1}$, dont l'intégrale est nulle, d'où

$$2I_p=p\int_0^1(2t-1)^2w(t)^{p-1}\,\mathrm dt$$

En remplaçant $(2t-1)^2$ par $1-4w(t)$, il vient

$$2I_p=p\,(I_{p-1}-4I_p)$$

d'où, en isolant $I_p$,

$$I_p=\frac{p}{2(2p+1)}I_{p-1}$$

Avec $I_0=1$, une récurrence donne

$$\boxed{I_p=\frac{(p!)^2}{(2p+1)!}}$$

**c)** Comme $P$ est positif ou nul sur $I$, on déduit de b) que

$$\boxed{\lvert R_{2p}(h)\rvert\le\frac{(p!)^2}{(2p+1)!}M_{2p+1}(f)}$$

Pour $n=2$, le polynôme $P(t)=t(1-t)$ est nul aux bornes. Sa dérivée y vaut respectivement $1$ et $-1$, et sa dérivée seconde vaut $-2$. La relation (2) devient

$$\boxed{f(x+h)-f(x)=\frac h2\bigl(f'(x)+f'(x+h)\bigr)-\frac{h^3}{2}R_2(h)}$$

Pour $n=4$, le polynôme $t^2(1-t)^2$ et sa dérivée s'annulent aux bornes. La dérivée seconde vaut $2$ aux deux bornes et la dérivée troisième y vaut respectivement $-12$ et $12$. La dérivée quatrième vaut $24$. On obtient

$$\boxed{f(x+h)-f(x)=\frac h2\bigl(f'(x)+f'(x+h)\bigr)-\frac{h^2}{12}\bigl(f''(x+h)-f''(x)\bigr)+\frac{h^5}{24}R_4(h)}$$

Les termes de reste des deux formules sont majorés en valeur absolue par $h^3 M_3(f)/12$ et $h^5 M_5(f)/720$, respectivement. La première formule applique la règle des trapèzes à l'intégrale de $f'$. La seconde ajoute une correction qui utilise $f''$ aux bornes. L'exactitude s'étend ainsi des polynômes $f$ de degré au plus $2$ à ceux de degré au plus $4$. Plus généralement, les zéros d'ordre $p$ de $P$ aux bornes limitent la somme de (2) aux dérivées d'ordre un à $p$.

## Partie II

### Q1

#### Solution

Posons $\Delta P(t)=P(t+1)-P(t)$. En appliquant (3) avec $a=1$ et $a=0$, on obtient

$$\Delta P(t)=\sum_{k=0}^n\frac{t^k}{k!}\bigl(P^{(k)}(1)-P^{(k)}(0)\bigr)$$

Les hypothèses annulent tous les coefficients, donc $\Delta P=0$. Supposons que le terme dominant de $P$ soit $bt^d$, avec $d\ge1$. Le binôme montre que la différence de ce monôme a pour terme dominant $bd\,t^{d-1}$. Les autres monômes donnent des différences de degré au plus $d-2$ ou nulles. **Ainsi $P$ est constant. En particulier, aucun polynôme de degré exactement $n\ge1$ ne satisfait ces égalités.**

### Q2

#### Solution

Dans le développement de $\Delta P$ obtenu en Q1, les termes d'indices $0$ à $n-2$ s'annulent par hypothèse. Celui d'indice $n$ est nul parce que $P^{(n)}$ est constante. Il reste la relation (4)

$$\boxed{P(t+1)-P(t)=Ct^{n-1}}$$

avec

$$\boxed{C=\frac{P^{(n-1)}(1)-P^{(n-1)}(0)}{(n-1)!}}$$

Pour $n=1$, la liste d'égalités imposées est vide et cette formule donne la différence constante $P(1)-P(0)$.

### Q3

#### Solution

L'espace $E=\mathbb R_n[X]$ a pour dimension $n+1$, et $u$ est linéaire par linéarité de la substitution. Dans la base $\mathcal B=(1,X,\ldots,X^n)$, la colonne d'indice $0$ est nulle et, pour $1\le j\le n$,

$$u(X^j)=\sum_{i=0}^{j-1}\binom ji X^i$$

La matrice est donc

$$\boxed{\operatorname{Mat}_{\mathcal B}(u)=\bigl(A_{ij}\bigr)_{0\le i,j\le n},\qquad A_{ij}=\binom ji\ \text{si}\ i<j,\qquad A_{ij}=0\ \text{sinon}}$$

Pour $i<j$, on a $A_{ij}=\binom ji$. Pour $i\ge j$, le coefficient est nul. Les images $u(X^j)$ pour $1\le j\le n$ sont linéairement indépendantes, car leurs degrés sont distincts. Elles engendrent l'image, qui est incluse dans $\mathbb R_{n-1}[X]$, de même dimension $n$. On en déduit

$$\boxed{\operatorname{rg}u=n}$$

$$\boxed{\operatorname{Im}u=\mathbb R_{n-1}[X]}$$

Le théorème du rang donne $\dim\ker u=1$. Les constantes appartenant au noyau, on a

$$\boxed{\ker u=\mathbb R\cdot 1}$$

Comme $CX^{n-1}$ appartient à l'image, il existe un antécédent $P_0$. Le polynôme $P_0-P_0(0)$ vérifie (4) et (5). Deux solutions différeraient d'une constante nulle en zéro. **La solution normalisée est donc unique.** Pour $C\ne0$, elle est de degré $n$ puisque $\Delta$ abaisse le degré d'une unité. Pour $C=0$, elle est nulle. Cette propriété du degré exclut aussi toute solution de degré supérieur à $n$.

### Q4

#### Solution

En sommant (4) pour les entiers $0\le j<q$ et en utilisant (5), on obtient pour tout $q\in\mathbb N$

$$\boxed{P(q)=C\sum_{j=0}^{q-1}j^{n-1}}$$

La somme vide vaut zéro pour $q=0$. Les polynômes

$$S_1(t)=\frac{t(t-1)}{2}$$

$$S_2(t)=\frac{t(t-1)(2t-1)}{6}$$

s'annulent en zéro. En calculant $S_i(t+1)-S_i(t)$ pour chacun des deux polynômes, on vérifie que $\Delta S_1(t)=t$ et $\Delta S_2(t)=t^2$. En sommant ces identités, on obtient les deux sommes de puissances pour tout entier $q\ge0$. L'égalité entre polynômes s'étend à tout réel $t$, car elle vaut en une infinité de points. Pour $n=2$, on obtient

$$\boxed{P(t)=\frac C2\,t(t-1)}$$

Pour $n=3$, on obtient

$$\boxed{P(t)=\frac C6\,t(t-1)(2t-1)}$$

### Q5

#### Solution

**a)** Pour $t\ne0$, on retranche le terme constant de la série de l'exponentielle et on divise par $t$. La série obtenue a pour valeur $1$ en zéro, conformément à la définition de $h$. Ainsi, pour tout réel $t$,

$$\boxed{h(t)=\sum_{m=0}^{\infty}\frac{t^m}{(m+1)!}}$$

Pour $t\ne0$, le rapport des valeurs absolues de deux termes consécutifs vaut $\lvert t\rvert/(m+2)$ et tend vers zéro. **Le rayon de convergence est donc $+\infty$.**

**b)** La fonction $h$ est de classe $\mathcal C^\infty$ sur $\mathbb R$. Elle est strictement positive, car $e^t-1$ a le signe de $t$ hors de zéro, et $h(0)=1$. Pour tout $t$, y compris zéro,

$$g_x(t)=\frac{e^{xt}}{h(t)}$$

Le quotient est de classe $\mathcal C^\infty$. Pour chaque entier $p\ge0$, Taylor-Young donne

$$g_x(t)=\sum_{k=0}^p a_k(x)t^k+o(t^p)$$

où $a_k(x)=g_x^{(k)}(0)/k!$, la dérivée étant prise en $t$. En particulier $a_0(x)=1$.

La définition de $g_x$ donne, pour tout $t$,

$$g_{x+1}(t)-g_x(t)=t e^{xt}$$

En identifiant le coefficient de $t^k$ dans les développements limités d'ordre $k$, on obtient pour $k\ge1$

$$\boxed{a_k(x+1)-a_k(x)=\frac{x^{k-1}}{(k-1)!}}$$

Par ailleurs, $g_x(t)=e^{xt}g_0(t)$. Le produit des développements limités des deux facteurs donne

$$a_k(x)=\sum_{j=0}^k\frac{x^j}{j!}a_{k-j}(0)$$

Le terme d'indice $j=k$ a pour coefficient $1/k!$, puisque $a_0(0)=1$. **Le polynôme $a_k$ est donc de degré exactement $k$ et de coefficient dominant $1/k!$.**

Enfin, dans l'identité $h(t)g_x(t)=e^{xt}$, on identifie le coefficient de $t^{k-1}$ par produit des développements limités à l'ordre $k-1$. Pour tout $k\ge1$, on obtient

$$\boxed{\sum_{q=0}^{k-1}\frac{a_q(x)}{(k-q)!}=\frac{x^{k-1}}{(k-1)!}}$$

## Bilan

La Partie I obtient les formules de Taylor et de trapèzes corrigés à partir d'une même identité intégrale. En Partie II, l'opérateur de différence abaisse le degré d'une unité. Pour $k\ge1$, le polynôme $a_k-a_k(0)$ est l'unique solution normalisée de (4) au rang $k$. Sa constante vaut $1/(k-1)!$.
