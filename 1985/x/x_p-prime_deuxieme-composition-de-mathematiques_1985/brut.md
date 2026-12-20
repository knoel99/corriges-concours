# X P prime — Deuxième composition de mathématiques 1985 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/69d29eb828915748ef8cfd816781a44788be4541#diff-f6fdfb4b4bae8fc604071cbe63ec7f3333cf8725e36a9ee329c086ea8382e023) |

## Présentation du sujet

Cette épreuve de quatre heures étudie la convergence d'une intégrale impropre à paramètre et le comportement de sa valeur à la borne inférieure du domaine. La partie I traite le cas d'une fonction positive ou nulle et se termine par un résultat analogue pour les séries. La partie II autorise les changements de signe. Elle établit un résultat de continuité à droite, étudie trois exemples oscillants et montre sous quelles hypothèses la convergence amortie entraîne la convergence en zéro.

Pour $T\ge 0$, on pose

$$
F_T(x)=\int_0^T f(t)e^{-x\lambda(t)}\,dt.
$$

Pour tout $x$, l'intégrale tronquée existe. En effet, sur un segment, $e^{-x\lambda}$ est bornée et monotone, donc le produit avec $f$ est intégrable.

Le domaine $E$ regroupe les paramètres pour lesquels $F_T(x)$ admet une limite finie quand $T$ tend vers l'infini. Cette limite est notée $\varphi(x)$. La croissance de $\lambda$ et le fait qu'elle soit non bornée entraînent $\lambda(t)\to+\infty$.

## Partie I

### Q1

#### Solution

Fixons $x\in E$ et $y\ge x$. La positivité de $\lambda$ et de $f$ donne

$$
f(t)e^{-y\lambda(t)}\le f(t)e^{-x\lambda(t)}.
$$

Ainsi $y\in E$ par comparaison. Si $E$ est non vide et non minoré, il contient des points arbitrairement petits. Par conséquent, **$E=\mathbb R$.**

Si $E$ est non vide et minoré, posons $a=\inf E$. Tout réel strictement supérieur à $a$ appartient à $E$, et tout réel strictement inférieur à la borne en est exclu.

**On obtient $[a,+\infty[$ si $a\in E$ et $]a,+\infty[$ sinon.**

### Q2

#### Solution

**a)** On prend $f(t)=e^{\lambda(t)^2}$. Pour tout $x$ réel, $\lambda(t)$ finit par dépasser $\max(0,x)$. Dès lors, $f(t)e^{-x\lambda(t)}\ge 1$. **On obtient $E=\varnothing$.**

**b)** On prend $f(t)=e^{-t-\lambda(t)^2}$. Pour tout réel $x$, le carré $(\lambda(t)+x/2)^2$ est positif ou nul, d'où

$$
f(t)e^{-x\lambda(t)}\le e^{x^2/4}e^{-t}.
$$

**On obtient $E=\mathbb R$.** Les fonctions choisies en **a)** et **b)** sont intégrables sur tout segment, car les facteurs qui dépendent de $\lambda$ y sont bornés et monotones.

**c)** Comme $\lambda$ est dérivable, elle est continue. Fixons un entier $N>\max(0,\lambda(0))$. Pour chaque entier $n\ge N$, choisissons $t_n$ tel que $\lambda(t_n)=n$.

La croissance de $\lambda$ donne $t_{n+1}>t_n$. De plus $t_n\to+\infty$, puisque $\lambda$ est bornée sur tout segment.

Prenons $f$ nulle sur $[0,t_N[$. Sur $[t_n,t_{n+1}[$, donnons-lui la valeur constante $m_n/(t_{n+1}-t_n)$, où $m_n$ est une masse strictement positive. Cette fonction en escalier est intégrable sur tout segment.

Sur le $n$-ième intervalle, $\lambda$ prend ses valeurs dans $[n,n+1]$. Pour tout réel $x$, on a donc les deux estimations

$$
e^{-|x|}m_ne^{-xn}\le \int_{t_n}^{t_{n+1}} f(t)e^{-x\lambda(t)}\,dt,
$$

$$
\int_{t_n}^{t_{n+1}} f(t)e^{-x\lambda(t)}\,dt\le e^{|x|}m_ne^{-xn}.
$$

L'intégrande étant positive, l'intégrale converge exactement quand la série de terme $m_ne^{-xn}$ converge. Pour $m_n=1$, la série est géométrique et **$E=]0,+\infty[$**.

Pour $m_n=1/n^2$, elle converge pour $x\ge 0$ par comparaison à la série de terme $1/n^2$. Pour $x<0$, son terme général tend vers $+\infty$. **On obtient $E=[0,+\infty[$.**

### Q3

#### Solution

**a)** Pour tout $T$ fixé, $\lambda$ est bornée sur $[0,T]$. Quand $y\to x$, le facteur $e^{-y\lambda(t)}$ tend donc uniformément vers $e^{-x\lambda(t)}$ sur ce segment.

En intégrant la différence des deux intégrandes, on majore l'écart par la norme uniforme de la différence des poids multipliée par $\int_0^T |f(t)|\,dt$. Ainsi $F_T$ est continue.

Pour $x\in E$ et $y\ge x$, on a

$$
|\varphi(y)-F_T(y)|\le \int_T^{+\infty} f(t)e^{-x\lambda(t)}\,dt.
$$

Le membre de droite tend vers zéro quand $T\to+\infty$, indépendamment de $y\ge x$. Sur $[x,+\infty[$, $\varphi$ est donc limite uniforme de ses intégrales tronquées, en prenant par exemple des bornes entières. **Elle est continue à droite en $x$.**

**b)** Si $x$ est intérieur à $E$, il existe $b\in E$ avec $b<x$.

L'estimation précédente, avec $b$ à la place de $x$, assure la convergence uniforme sur $[b,+\infty[$. **La fonction $\varphi$ est continue en $x$.**

### Q4

#### Solution

**a)** Soit $M$ un majorant de $\varphi$ sur $E$. Pour tout $T$, la positivité de l'intégrande donne $F_T(x)\le M$ pour $x\in E$.

Quand $x$ tend vers $a$ par valeurs strictement supérieures, la continuité de $F_T$ permet de passer à la limite. Ainsi

$$
F_T(a)\le M.
$$

La fonction $T\mapsto F_T(a)$ est croissante et majorée, donc elle admet une limite finie. **On a $a\in E$.**

**b)** Par comparaison des intégrandes, $\varphi$ est décroissante sur $E$. Si $a\notin E$, le résultat précédent impose que $\varphi$ soit non bornée sur $E$, donc non majorée puisqu'elle est positive ou nulle. Par décroissance,

$$
\boxed{\lim_{x\to a^+}\varphi(x)=+\infty}.
$$

### Q5

#### Solution

On note $\alpha_n$ la suite des exposants et $S_N(x)$ la somme pondérée jusqu'au rang $N$. Pour $x>0$, on note $S(x)$ la somme de la série pondérée.

La positivité donne $S_N(x)\le S(x)$ pour tout $N$. Quand $x\to0^+$, cette inégalité donne à $N$ fixé

$$
S_N(0)\le \beta.
$$

La série de terme $u_n$ converge donc, et sa somme $S$ vérifie $S\le\beta$.

Comme $\alpha_n\ge 0$, on a $S(x)\le S$ pour tout $x>0$. En passant à la limite, on obtient $\beta\le S$. **La somme vaut donc $\beta$.**

## Partie II

### Q1

#### Solution

**a)** Pour $y>0$, le sujet pose

$$
\psi(y)=\int_0^{+\infty} yG(t)\lambda'(t)e^{-y\lambda(t)}\,dt.
$$

Soit $M$ un majorant de $|G|$. Comme $\lambda'\ge 0$, on a

$$
|yG(t)\lambda'(t)e^{-y\lambda(t)}|\le My\lambda'(t)e^{-y\lambda(t)}.
$$

Le poids est l'opposé de la dérivée de $e^{-y\lambda(t)}$. Puisque $\lambda(t)\to+\infty$,

$$
\int_0^{+\infty} y\lambda'(t)e^{-y\lambda(t)}\,dt=e^{-y\lambda(0)}.
$$

**L'intégrale $\psi(y)$ de l'énoncé converge absolument pour tout $y>0$.**

**b)** Pour $x\in E$, la fonction $G_x(t)=F_t(x)$ est continue, dérivable et bornée, car elle admet une limite finie à l'infini. Pour $y>0$, une intégration par parties donne

$$
F_T(x+y)=G_x(T)e^{-y\lambda(T)}+\int_0^T yG_x(t)\lambda'(t)e^{-y\lambda(t)}\,dt.
$$

Le terme de bord en zéro est nul puisque $G_x(0)=0$, et celui en $T$ tend vers zéro puisque $G_x$ est bornée. Le terme intégral converge d'après **a)**.

Ainsi $x+y\in E$ et $\varphi(x+y)=\psi(y)$ pour le choix $G=G_x$. Le cas $y=0$ est immédiat.

La même propriété d'intervalle qu'en I.1 s'applique. **On obtient l'ensemble vide, $\mathbb R$ ou une demi-droite, ouverte ou fermée en sa borne inférieure réelle.**

### Q2

#### Solution

**a)** On suppose que $G(t)\to\ell$. Pour $\varepsilon>0$, choisissons $A$ tel que $|G(t)-\ell|\le\varepsilon$ pour $t\ge A$.

Soit $M$ un majorant de $|G-\ell|$ sur $[0,A]$. En intégrant le poids séparément sur les deux intervalles, on obtient

$$
|\psi(y)-\ell e^{-y\lambda(0)}|\le M\bigl(e^{-y\lambda(0)}-e^{-y\lambda(A)}\bigr)+\varepsilon e^{-y\lambda(A)}.
$$

Lorsque $y\to0^+$, la première contribution tend vers zéro et la seconde tend vers $\varepsilon$. Comme $\varepsilon$ est arbitraire et $e^{-y\lambda(0)}\to1$,

$$
\boxed{\lim_{y\to0^+}\psi(y)=\ell}.
$$

**b)** Pour $x\in E$, on applique **a)** à $G_x$ de II.1.b, dont la limite à l'infini est $\varphi(x)$.

L'identité $\varphi(x+y)=\psi(y)$ donne alors **la continuité à droite de $\varphi$ en $x$.**

### Q3

#### Solution

**a)** Pour $x>0$, l'intégrande est majorée en valeur absolue par $e^{-xt}$, ce qui assure la convergence.

Pour $x\le0$, considérons $J_n=[2n\pi,2n\pi+\pi/3]$. Sur cet intervalle, on a $\cos t\ge 1/2$ et $e^{-xt}\ge1$. Par suite

$$
\int_{J_n}\cos t\,e^{-xt}\,dt\ge \frac{\pi}{6}.
$$

Les extrémités de $J_n$ tendent vers l'infini. Si l'intégrale convergeait, cette différence de deux intégrales tronquées tendrait vers zéro. **Ainsi $E=]0,+\infty[$, qui n'est pas fermé dans $\mathbb R$.**

**b)** Une primitive de $\cos t\,e^{-xt}$ est

$$
t\longmapsto \frac{e^{-xt}}{1+x^2}(-x\cos t+\sin t).
$$

Pour $x>0$, elle tend vers zéro à l'infini. Son évaluation en zéro donne

$$
\boxed{\varphi(x)=\frac{x}{1+x^2}}.
$$

**La limite à la borne inférieure est $0$.** Par ailleurs, $1+x^2\ge 2x$, si bien que $\varphi$ est bornée sur $E$. L'implication de I.4.a échoue ici, avec $a=0\notin E$.

**c)** La majoration de **a)** établit **la convergence absolue pour tout $x\in E$.**

### Q4

#### Solution

**a)** Pour $\lambda(t)=\sqrt t$ et $x>0$, le changement de variable $u=\sqrt t$ donne

$$
\int_0^{+\infty}e^{-x\sqrt t}\,dt=2\int_0^{+\infty}ue^{-xu}\,du.
$$

Le membre de droite est fini, d'où la convergence absolue. Pour $x\le0$, le poids vaut au moins $1$ sur les intervalles $J_n$ de II.3.a, et la même minoration par $\pi/6$ exclut la convergence. **On a $E=]0,+\infty[$.**

**b)** Ici $\lambda'(t)=1/(2\sqrt t)$ n'a pas de limite finie en $0$ : l'hypothèse de continuité de $\lambda'$ de la partie II n'est pas vérifiée à cet endroit. Pour $x>0$, on intègre donc par parties sur $[\delta,R]$ avec $0<\delta<R$, puis on fait tendre $\delta$ vers $0$. Le terme $\sin t\,e^{-x\sqrt t}$ tend vers zéro aux deux extrémités impropres, et la dérivée du poids est intégrable près de zéro en valeur absolue, étant majorée par $x/(2\sqrt t)$. On obtient

$$
\varphi(x)=x\int_0^{+\infty}\sin t\,\frac{e^{-x\sqrt t}}{2\sqrt t}\,dt.
$$

Pour estimer les queues, si $w$ est un poids positif, décroissant et de classe $C^1$ sur $[A,B]$, et si $g$ est $\sin$ ou $\cos$, on a

$$
\left|\int_A^B g(t)w(t)\,dt\right|\le 2w(A).
$$

En effet, avec une primitive de $g$ de module au plus $1$, l'intégration par parties donne le majorant $w(A)+w(B)+\int_A^B(-w'(t))\,dt$, qui vaut $2w(A)$.

Dans l'intégrale qui figure après le facteur $x$, la contribution de $[0,1]$ est bornée en valeur absolue par $\int_0^1(2\sqrt t)^{-1}\,dt$, qui vaut $1$.

Sur $[1,+\infty[$, le poids $w(t)=e^{-x\sqrt t}/(2\sqrt t)$ décroît vers zéro. L'estimation de queue assure la convergence par le critère de Cauchy et donne la borne $2w(1)\le1$. Ainsi $|\varphi(x)|\le2x$, d'où

$$
\boxed{\lim_{x\to0^+}\varphi(x)=0}.
$$

**c)** On étudie

$$
I(x)=\int_0^{+\infty}\frac{t\cos t}{1+t}e^{-x\sqrt t}\,dt.
$$

Pour $x>0$, cette intégrale est absolument convergente par **a)**. Comme $t/(1+t)=1-1/(1+t)$, on a

$$
I(x)=\varphi(x)-\int_0^{+\infty}\cos t\,\frac{e^{-x\sqrt t}}{1+t}\,dt.
$$

Pour tout $x\ge0$, le poids de la seconde intégrale décroît vers zéro. L'estimation de **b)** majore la queue à partir de $A>0$ par $2/(1+A)$, uniformément en $x$.

Sur tout segment, le poids converge uniformément vers $1/(1+t)$ quand $x\to0^+$. La seconde intégrale converge donc vers sa valeur pour $x=0$. D'après **b)**,

$$
\boxed{\lim_{x\to0^+}I(x)=-\int_0^{+\infty}\frac{\cos t}{1+t}\,dt}.
$$

### Q5

#### Solution

**a)** Avec $\lambda(t)=\ln(1+t)$, le poids est $(1+t)^{-x}$. Pour $x>0$, ce poids décroît vers zéro et l'estimation de II.4.b vérifie le critère de Cauchy.

Pour $x\le0$, le poids vaut au moins $1$ sur les intervalles $J_n$ de II.3.a, ce qui exclut la convergence. **On a $E=]0,+\infty[$.**

**b)** Pour $x>1$, la comparaison à $(1+t)^{-x}$ donne la convergence absolue. Pour $0<x\le1$, sur $J_n$ on a

$$
\int_{J_n} \frac{|\cos t|}{(1+t)^x}\,dt\ge \frac{\pi}{6}(1+2n\pi+\pi/3)^{-x}.
$$

Les intervalles sont disjoints et la série des minorants diverge, car le minorant est équivalent à $(\pi/6)(2\pi)^{-x}n^{-x}$ lorsque $n\to+\infty$. **Le domaine de convergence absolue est $]1,+\infty[$.**

**c)** Pour $x>0$, une intégration par parties donne, puisque $\sin t\,(1+t)^{-x}$ tend vers zéro à l'infini et s'annule en zéro,

$$
\varphi(x)=x\int_0^{+\infty}\frac{\sin t}{(1+t)^{1+x}}\,dt.
$$

Par l'estimation de II.4.b, l'intégrale du membre de droite est de valeur absolue au plus $2$ puisque le poids vaut $1$ en zéro. **Comme $a=0$, la limite cherchée est $0$.**

### Q6

#### Solution

**a)** Pour $x>0$, on note

$$
D(x)=\int_0^{1/x}\bigl(1-e^{-x\lambda(t)}\bigr)f(t)\,dt.
$$

Comme $0\le 1-e^{-u}\le u$ pour $u\ge0$, on a

$$
|D(x)|\le x\int_0^{1/x}|\lambda(t)f(t)|\,dt.
$$

Pour $\varepsilon>0$, choisissons $A$ tel que $|\lambda(t)f(t)|\le\varepsilon$ pour $t\ge A$. Dès que $1/x\ge A$, on a

$$
|D(x)|\le x\int_0^A|\lambda(t)f(t)|\,dt+\varepsilon.
$$

Le premier terme tend vers zéro pour $x\to0^+$, et $\varepsilon$ est arbitraire. **La limite demandée vaut $0$.**

**b)** Posons $\eta(x)=\sup_{t\ge 1/x}|\lambda(t)f(t)|$. Cette quantité tend vers zéro quand $x\to0^+$. Pour $x$ assez petit, l'hypothèse H donne $\lambda(t)\ge Kt$ pour tout $t\ge 1/x$. Elle fournit le majorant suivant, après le changement de variable $s=xt$,

$$
\left|\int_{1/x}^{+\infty} f(t)e^{-x\lambda(t)}\,dt\right|\le \frac{\eta(x)}{K}\int_1^{+\infty}\frac{e^{-Ks}}{s}\,ds.
$$

En effet, sur cet intervalle, $|f(t)|\le\eta(x)/(Kt)$ et $e^{-x\lambda(t)}\le e^{-Kxt}$. L'intégrale majorante est finie et indépendante de $x$. La queue amortie tend donc vers zéro. Or

$$
F_{1/x}(0)=\varphi(x)+D(x)-\int_{1/x}^{+\infty} f(t)e^{-x\lambda(t)}\,dt.
$$

Ce membre de droite tend vers $\ell$. Puisque $1/x$ parcourt tous les réels positifs et tend vers $+\infty$ quand $x\to0^+$, on conclut que **$0\in E$ et $\varphi(0)=\ell$.**

**c)** Sous H', pour $t$ assez grand, on a $\lambda(t)\ge Kt^\alpha$ avec $\alpha>1$. Puisque $\lambda f$ tend vers zéro, on peut prendre $|\lambda(t)f(t)|\le1$ pour $t$ assez grand, d'où

$$
|f(t)|\le\frac{1}{Kt^\alpha}.
$$

L'intégrabilité de $t^{-\alpha}$ au voisinage de l'infini et la continuité locale de $f$ donnent directement **la convergence absolue en $x=0$.**

## Bilan

Pour $f\ge0$, la comparaison donne le domaine, la continuité à droite et la divergence vers $+\infty$ à une borne inférieure exclue. Pour $f$ de signe quelconque, l'intégration par parties reporte l'amortissement sur une primitive bornée. Les exemples oscillants ont une limite finie en zéro alors que zéro reste hors du domaine. La dernière question retrouve la convergence en zéro à partir de la convergence de $\lambda f$ vers zéro et du contrôle de la queue amortie.
