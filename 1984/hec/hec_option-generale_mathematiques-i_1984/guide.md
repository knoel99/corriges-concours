# HEC Option générale — Mathématiques I 1984 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/48f132ff3db0fc0f062fbd4836bbc03f1e560021#diff-15eec70694d0b204bf408f17212b73c2c970f906182b8b2ba96511b5bd2371ef) |

## Présentation du sujet

Problème d'analyse en deux parties (concours HEC, option générale, session 1984 ; épreuve sans document ni calculatrice, où la rédaction et la rigueur des raisonnements comptent autant que le résultat).

**Découpage et notions mobilisées.**

- **Partie I — Convergence de $I_n(x)$ vers $\Gamma(x)$ (Q1 à Q4)** : pour $n\in\mathbb{N}^*$, on définit sur $[0,n]$ les fonctions $f_n(t)=(1-\frac tn)^n$, $g_n(t)=e^{-t}-(1-\frac tn)^n$ et $h_n(t)=e^t g_n'(t)$. On étudie d'abord les variations de $h_n$ puis de $g_n$ (Q1), on majore le maximum $g_n(x_n)$ par $\frac{1}{ne}$ (Q2), puis pour $x>0$ on étudie la convergence des intégrales $I_n(x)=\int_0^n f_n(t)t^{x-1}dt$ et $\Gamma(x)=\int_0^{+\infty}e^{-t}t^{x-1}dt$ (Q3.a), on encadre $\Gamma(x)-I_n(x)$ (Q3.b), et l'on en déduit $I_n(x)\to\Gamma(x)$ (Q4). Notions : étude de fonctions, inégalité $1-u\le e^{-u}$, intégrales impropres, majoration uniforme, argument en $\frac{\varepsilon}{2}$. C'est la formule intégrale de la fonction Gamma d'Euler, retrouvée via la limite $(1-\frac tn)^n\to e^{-t}$.
- **Partie II — Équivalents de produits et formules classiques (Q1 à Q5)** : la formule de Stirling $n!\sim(\frac ne)^n\sqrt{2\pi n}$ étant admise, on introduit pour $\alpha>0$ les produits $P_n(\alpha)=(\alpha+1)(2\alpha+1)\cdots((n-1)\alpha+1)$ et les intégrales $J_n(\alpha)=\int_0^1(1-t^\alpha)^n dt$. Une récurrence par intégration par parties (Q1) donne $J_n(\alpha)$ explicitement en fonction de $P_n(\alpha)$ (Q2) ; un changement de variable relie $J_n$ à $I_n$ (Q3), d'où un équivalent de $P_n(\alpha)$. Les produits $Q_n(p,x)=x(x+p)\cdots(x+(n-1)p)$ s'expriment à l'aide de $P_n$ (Q4), et l'identité $Q_n(2,x)Q_n(2,x+1)=Q_{2n}(1,x)$ (Q5.a) mène, par passage à la limite, à la **formule de duplication de Legendre** (Q5.b), à $\Gamma(\frac12)=\sqrt\pi$ et à l'**intégrale de Gauss** $\int_0^{+\infty}e^{-t^2}dt=\frac{\sqrt\pi}{2}$ (Q5.c). Notions : intégration par parties, changements de variable, équivalents de suites, Stirling, passage à la limite dans un produit.

**Difficulté et gestion du temps** : problème classique de longueur moyenne (deux parties dépendantes seulement par la partie I réutilisée en II.3 et II.5.b). Les questions rapides à ne pas manquer : I.2 (majoration courte), II.1 (IPP directe), II.5.a (produit terme à terme), II.5.c (valeurs connues). Les questions qui demandent du soin : I.1 (tableau de variations, unicité de $x_n$), I.3.b (découpage de l'intégrale), I.4 (argument en $\varepsilon$), II.5.b (passage à la limite avec Stirling). En cas de blocage, ne pas hésiter à passer à la question suivante : II.2 et l'expression de $Q_n$ (II.4) se traitent indépendamment de II.3 ; seul l'équivalent de II.4 s'appuie sur II.3.

**Limite de la source** : l'extraction du sujet est dégradée (symboles perdus : le signe $\Gamma$, le paramètre $\alpha$, plusieurs signes $\le$ et $-$). Les définitions retenues sont celles qu'impose la cohérence interne des questions, et le PDF officiel les confirme. Le sujet ne comporte aucune figure.

## Partie I — Des variations de $g_n$ à la limite $I_n(x)\to\Gamma(x)$

Cette partie enchaîne une étude de fonctions (Q1–Q2) et une étude d'intégrales (Q3–Q4). **Rappel de cours** : pour étudier le signe d'une dérivée compliquée, on introduit souvent une fonction auxiliaire (ici $h_n=e^t g_n'$, qui élimine le facteur $e^{-t}$) ; l'inégalité $1-u\le e^{-u}$ pour $u\ge 0$ se démontre par l'étude de $u\mapsto e^{-u}-1+u$ (convexité de l'exponentielle, tangente en 0) ; une intégrale impropre $\int_0^{+\infty}$ converge s'il y a convergence séparée en $0$ (comparaison à $t^{x-1}$) et en $+\infty$ (comparaison à une exponentielle).

### Q1
> [!INDICATION]
> Exprimer $h_n$ explicitement en fonction de $t$ et $n$, à partir de la définition $h_n=e^t g_n'$ et de $g_n=e^{-t}-f_n$.

> [!INDICATION]
> Dériver $h_n$ et factoriser pour faire apparaître un signe simple ; dresser le tableau de variation.

> [!INDICATION]
> Pour conclure à l'existence d'un unique zéro $x_n$ de $h_n$ sur $]0,n[$, comparer $h_n(1)$ à 0 (utiliser $(1+\frac1m)^m<e$) et $h_n(n)$ à 0, puis utiliser la stricte monotonie sur $[1,n]$. Ne pas oublier le cas $n=1$.

#### Solution
On a $g_n(t)=e^{-t}-f_n(t)$, donc $g_n'(t)=-e^{-t}+\left(1-\frac{t}{n}\right)^{n-1}$, d'où :

$$h_n(t)=e^{t}\left(1-\frac{t}{n}\right)^{n-1}-1$$

Pour $n\ge 2$ et $t\in[0,n[$ :

$$h_n'(t)=\frac{e^{t}}{n}\left(1-\frac{t}{n}\right)^{n-2}(1-t)$$

Le signe de $h_n'(t)$ est celui de $1-t$ (le facteur $\left(1-\frac{t}{n}\right)^{n-2}$ est strictement positif sur $[0,n[$ pour $n\ge 2$). Valeurs remarquables : $h_n(0)=0$ ; $h_n(1)=e\left(1-\frac1n\right)^{n-1}-1>0$, car $\left(1-\frac1n\right)^{n-1}=\frac{1}{\left(1+\frac{1}{n-1}\right)^{n-1}}>e^{-1}$ puisque $\left(1+\frac1m\right)^m<e$ pour tout $m\ge 1$ ; et $h_n(n)=-1$. Tableau de variation (pour $n\ge 2$) :

| $t$ | $0$ | | $1$ | | $x_n$ | | $n$ |
|---|---|---|---|---|---|---|---|
| $h_n'(t)$ | | $+$ | $0$ | $-$ | | $-$ | |
| $h_n(t)$ | $0$ | croissante | $h_n(1)>0$ | décroissante | $0$ | décroissante | $-1$ |

$h_n$ est strictement décroissante sur $[1,n]$, de $h_n(1)>0$ à $h_n(n)=-1$ : il existe un unique $x_n\in\,]1,n[$ tel que $h_n(x_n)=0$, avec $h_n>0$ sur $]0,x_n[$ et $h_n<0$ sur $]x_n,n[$. Pour $n=1$, $h_1(t)=e^t-1>0$ sur $]0,1]$ et l'on pose $x_1=1$.

Puisque $g_n'(t)=e^{-t}h_n(t)$ et que $e^{-t}>0$, $g_n$ est strictement croissante sur $[0,x_n]$ et strictement décroissante sur $[x_n,n]$ : pour tout $t\in[0,n]$, $g_n(t)\le g_n(x_n)$, et ce point $x_n$ est unique.

Enfin, l'inégalité $1-u\le e^{-u}$ pour $u\ge 0$, appliquée à $u=\frac{t}{n}\in[0,1]$, donne $\left(1-\frac{t}{n}\right)^n\le e^{-t}$, donc $g_n\ge 0$ sur $[0,n]$ :

$$\boxed{g_n(t)=e^{-t}-\left(1-\frac{t}{n}\right)^n\ge 0 \text{ sur } [0,n]}$$

> [!METHODE]
> Pour lire le signe de $g_n'$, introduire $h_n=e^t g_n'$ : multiplier une dérivée par $e^t>0$ ne change pas son signe, et fait souvent disparaître un terme gênant (ici le $-e^{-t}$ de $g_n'$).

> [!PIEGE]
> $h_n(0)=0$ : la dérivée de $g_n$ s'annule en 0, mais $g_n$ reste strictement croissante sur $[0,x_n]$ car $h_n>0$ sur $]0,x_n[$. Ne pas conclure à un extremum en 0. Ne pas oublier le cas $n=1$, où $x_1=1=n$.

### Q2
> [!INDICATION]
> Partir de $h_n(x_n)=0$ pour exprimer $\left(1-\frac{x_n}{n}\right)^n$ en fonction de $e^{-x_n}$.

> [!INDICATION]
> En déduire que $g_n(x_n)$ fait intervenir $x_n e^{-x_n}$ ; conclure en étudiant la fonction $u\mapsto ue^{-u}$ sur $[0,+\infty[$.

#### Solution
Pour $n\ge 2$, $h_n(x_n)=0$ s'écrit :

$$e^{x_n}\left(1-\frac{x_n}{n}\right)^{n-1}=1$$

d'où $\left(1-\frac{x_n}{n}\right)^n=e^{-x_n}\left(1-\frac{x_n}{n}\right)$, puis :

$$g_n(x_n)=e^{-x_n}-\left(1-\frac{x_n}{n}\right)^n$$

$$g_n(x_n)=e^{-x_n}\left[1-\left(1-\frac{x_n}{n}\right)\right]$$

$$g_n(x_n)=\frac{x_n}{n}\,e^{-x_n}$$

La fonction $\varphi:u\mapsto ue^{-u}$ vérifie $\varphi'(u)=(1-u)e^{-u}$, donc elle croît sur $[0,1]$, décroît sur $[1,+\infty[$, et $\varphi(u)\le\varphi(1)=\frac1e$ pour tout $u\ge 0$. Appliquée à $u=x_n$ :

$$\boxed{g_n(x_n)=\frac{x_n e^{-x_n}}{n}\le\frac{1}{ne}}$$

(Pour $n=1$ : $x_1=1$ et $g_1(1)=e^{-1}=\frac{1}{ne}$, l'inégalité est encore vraie, avec égalité.)

> [!METHODE]
> Majoration classique : $u e^{-u}\le \frac1e$ sur $[0,+\infty[$ (maximum atteint en $u=1$). Retomber sur cette fonction après avoir utilisé la condition d'annulation de la dérivée auxiliaire est un schéma fréquent.

### Q3
> [!INDICATION]
> (a) En 0, remplacer l'intégrande par son équivalent ; en $+\infty$, comparer $e^{-t}t^{x-1}$ à $e^{-t/2}$ (croissance comparée).

> [!INDICATION]
> (b) Écrire $\Gamma(x)-I_n(x)$ comme somme de deux intégrales sur $[0,n]$ et $[n,+\infty[$, et constater que $g_n=e^{-t}-f_n$ y figure.

> [!INDICATION]
> Découper $[0,n]$ en $[0,c]$ et $[c,n]$ ; sur $[c,n]$, majorer $g_n$ par $e^{-t}$ (car $f_n\ge 0$) pour faire apparaître la queue $\int_c^{+\infty}$.

#### Solution
**(a)** L'intégrale $I_n(x)=\int_0^n f_n(t)\,t^{x-1}\,dt$ a un intégrande continu sur $]0,n]$, équivalent à $t^{x-1}$ au voisinage de $0$ puisque $f_n(0)=1$ ; elle converge donc en $0$ si et seulement si $x>0$. **L'intégrale $I_n(x)$ converge pour tout $x>0$.**

L'intégrale $\Gamma(x)=\int_0^{+\infty}e^{-t}t^{x-1}\,dt$ converge aussi pour tout $x>0$ : au voisinage de $0$, $e^{-t}t^{x-1}\sim t^{x-1}$ est intégrable car $x>0$ ; au voisinage de $+\infty$, $e^{-t}t^{x-1}=o(e^{-t/2})$ et $e^{-t/2}$ est intégrable. **L'intégrale $\Gamma(x)$ converge pour tout $x>0$.**

**(b)** Soit $c>0$ et $n>c$ (ce qui assure $[0,c]\subset[0,n]$). On a $f_n(t)\le e^{-t}$ sur $[0,n]$ (Q1), donc $g_n=e^{-t}-f_n\ge 0$, et :

$$\Gamma(x)-I_n(x)=\int_0^n g_n(t)\,t^{x-1}\,dt+\int_n^{+\infty}e^{-t}t^{x-1}\,dt\ge 0$$

D'autre part $g_n(t)=e^{-t}-f_n(t)\le e^{-t}$, donc :

$$\int_0^n g_n(t)t^{x-1}\,dt=\int_0^c g_n(t)t^{x-1}\,dt+\int_c^n g_n(t)t^{x-1}\,dt$$

$$\int_0^n g_n(t)t^{x-1}\,dt\le\int_0^c g_n(t)t^{x-1}\,dt+\int_c^n e^{-t}t^{x-1}\,dt$$

Comme $\int_c^n e^{-t}t^{x-1}dt+\int_n^{+\infty}e^{-t}t^{x-1}dt=\int_c^{+\infty}e^{-t}t^{x-1}dt$, on obtient :

$$\boxed{0\le\Gamma(x)-I_n(x)\le\int_0^c g_n(t)\,t^{x-1}\,dt+\int_c^{+\infty}e^{-t}\,t^{x-1}\,dt}$$

> [!PIEGE]
> L'hypothèse $n>c$ sert à ce que $[0,c]$ soit inclus dans le domaine $[0,n]$ de $f_n$ et $g_n$ : c'est elle qui permet de couper l'intégrale sur $[0,n]$ en $[0,c]$ et $[c,n]$. Sans elle, l'encadrement n'a pas de sens.

### Q4
> [!INDICATION]
> Fixer $\varepsilon>0$ ; choisir $c$ assez grand pour que la queue $\int_c^{+\infty}e^{-t}t^{x-1}dt$ soit $<\frac{\varepsilon}{2}$ (convergence de $\Gamma$).

> [!INDICATION]
> Majorer uniformément $g_n$ sur $[0,c]$ grâce à Q1–Q2 ($g_n\le g_n(x_n)\le\frac{1}{ne}$), puis conclure pour $n$ assez grand.

#### Solution
Fixons $x>0$ et $\varepsilon>0$. L'intégrale $\int_0^{+\infty}e^{-t}t^{x-1}dt$ converge, donc il existe $c>0$ tel que :

$$\int_c^{+\infty}e^{-t}t^{x-1}\,dt<\frac{\varepsilon}{2}$$

D'après Q1 et Q2, pour $n>c$ et tout $t\in[0,c]$ : $0\le g_n(t)\le g_n(x_n)\le\frac{1}{ne}$, donc :

$$\int_0^c g_n(t)t^{x-1}\,dt\le\frac{c^{x}}{nex}$$

Soit $N>c$ un entier tel que $\frac{c^x}{Nex}<\frac{\varepsilon}{2}$. Pour $n\ge N$, d'après Q3(b) :

$$0\le\Gamma(x)-I_n(x)<\varepsilon$$

$$
\boxed{\lim_{n\to+\infty}I_n(x)=\Gamma(x)}$$

> [!METHODE]
> Argument en $\frac{\varepsilon}{2}$, classique pour les limites d'intégrales dépendant de $n$ : une queue convergente qu'on rend petite en choisissant $c$, et un reste qu'on rend petit uniformément en $n$ grâce à une majoration uniforme (ici $\frac{1}{ne}$, qui vient du maximum de $g_n$).

#### Compléments de cours — Partie I

**Inégalité $1-u\le e^{-u}$.** Par convexité de l'exponentielle (sa courbe est au-dessus de sa tangente en 0, d'équation $y=1-u$), ou par l'étude de $\varphi(u)=e^{-u}-1+u$ : $\varphi'(u)=1-e^{-u}\ge 0$ pour $u\ge 0$ et $\varphi(0)=0$. Conséquence clé : pour $t\in[0,n]$, $\left(1-\frac tn\right)^n\le\left(e^{-t/n}\right)^n=e^{-t}$.

**Fonction auxiliaire pour un signe de dérivée.** Si $g'$ s'écrit $e^{-t}\times(\text{quelque chose})$, poser $h=e^t g'$ donne $\operatorname{sgn}(g')=\operatorname{sgn}(h)$ ; dériver $h$ fait souvent apparaître une factorisation simple (ici le facteur $1-t$).

**Convergence des intégrales impropres.** $\int_0^{+\infty}e^{-t}t^{x-1}dt$ converge ssi $x>0$ : en $0$, l'intégrande est équivalent à $t^{x-1}$, intégrable ssi $x>0$ ; en $+\infty$, $t^{x-1}=o(e^{t/2})$ par croissance comparée, donc l'intégrande est dominé par $e^{-t/2}$ intégrable.

## Partie II — Récurrences, équivalents et formules de Legendre

Cette partie réutilise la limite $I_n(x)\to\Gamma(x)$ de la partie I (en Q3 et Q5.b). **Rappel de cours** : l'intégration par parties $\int u\,dv=[uv]-\int v\,du$ fait souvent apparaître une récurrence sur des intégrales dépendant d'un indice entier ; pour les équivalents de suites, on combine récurrence explicite, passage à la limite et Stirling ; le coefficient binomial central vérifie $\frac{(2n)!}{(n!)^2}\sim\frac{4^n}{\sqrt{\pi n}}$ (Stirling).

### Q1
> [!INDICATION]
> Intégrer $J_n(\alpha)=\int_0^1(1-t^\alpha)^n dt$ par parties, avec $u=(1-t^\alpha)^n$ et $dv=dt$ : le crochet est nul.

> [!INDICATION]
> Dans l'intégrale restante, remplacer $t^\alpha$ par $1-(1-t^\alpha)$ pour faire apparaître $J_{n-1}$ et $J_n$.

#### Solution
Intégrons par parties, avec $u=(1-t^\alpha)^n$ et $dv=dt$ (donc $v=t$ et $du=-n\alpha\,t^{\alpha-1}(1-t^\alpha)^{n-1}dt$) :

$$J_n(\alpha)=\Big[t(1-t^\alpha)^n\Big]_0^1+n\alpha\int_0^1 t^\alpha(1-t^\alpha)^{n-1}\,dt$$

Le crochet est nul (en $t=1$ à cause de $(1-t^\alpha)^n$, en $t=0$ à cause de $t$), et $t^\alpha=1-(1-t^\alpha)$, donc :

$$J_n(\alpha)=n\alpha\int_0^1\big[1-(1-t^\alpha)\big](1-t^\alpha)^{n-1}\,dt$$

$$J_n(\alpha)=n\alpha\big(J_{n-1}(\alpha)-J_n(\alpha)\big)$$

$$\boxed{(1+n\alpha)\,J_n(\alpha)=n\alpha\,J_{n-1}(\alpha)}$$

> [!METHODE]
> IPP « dans le bon sens » : dériver la puissance $(1-t^\alpha)^n$ (qui fait baisser l'exposant, d'où la récurrence) et intégrer $dt$. Le crochet doit être vérifié nul des deux côtés.

### Q2
> [!INDICATION]
> Itérer la récurrence de Q1 : $J_n$ est un produit télescopique de $\frac{k\alpha}{1+k\alpha}$.

> [!INDICATION]
> Le dénominateur fait apparaître $(\alpha+1)(2\alpha+1)\cdots(n\alpha+1)=(n\alpha+1)P_n(\alpha)$ ; conclure.

#### Solution
D'après Q1, pour $n\ge 1$ : $J_n(\alpha)=\frac{n\alpha}{1+n\alpha}J_{n-1}(\alpha)$. Par récurrence, avec $J_0(\alpha)=1$ :

$$J_n(\alpha)=\prod_{k=1}^{n}\frac{k\alpha}{1+k\alpha}$$

$$J_n(\alpha)=\frac{\alpha^n\,n!}{(\alpha+1)(2\alpha+1)\cdots(n\alpha+1)}$$

Or $P_n(\alpha)=(\alpha+1)(2\alpha+1)\cdots((n-1)\alpha+1)$, donc $(\alpha+1)(2\alpha+1)\cdots(n\alpha+1)=(n\alpha+1)P_n(\alpha)$, et :

$$\boxed{J_n(\alpha)=\frac{\alpha^n\,n!}{(1+n\alpha)\,P_n(\alpha)}}$$

> [!PIEGE]
> Attention aux indices : $P_n$ s'arrête à $((n-1)\alpha+1)$ tandis que le produit de $J_n$ va jusqu'à $(n\alpha+1)$ ; c'est pourquoi le lien fait intervenir le facteur supplémentaire $(n\alpha+1)=1+n\alpha$. Vérification rapide : $\alpha=1$, $n=1$ donne $J_1(1)=\frac{1}{2}=\int_0^1(1-t)dt$.

### Q3
> [!INDICATION]
> Dans $I_n(x)$, poser $t=nu$ pour se ramener à $[0,1]$ ; dans $J_n(\alpha)$, poser $s=u^{1/\alpha}$ ; prendre $\alpha=\frac1x$ pour faire coïncider les deux intégrales.

> [!INDICATION]
> Passer à la limite grâce à I.Q4 ($I_n\to\Gamma$), puis éliminer $J_n$ grâce à Q2 et utiliser Stirling pour conclure sur $P_n(\alpha)$.

#### Solution
Dans $I_n(x)=\int_0^n\left(1-\frac{t}{n}\right)^n t^{x-1}\,dt$, posons $t=nu$ :

$$I_n(x)=n^{x}\int_0^1(1-u)^n u^{x-1}\,du$$

Dans $J_n(\alpha)=\int_0^1(1-s^\alpha)^n\,ds$, posons $s=u^{1/\alpha}$ (soit $u=s^\alpha$, $du=\alpha s^{\alpha-1}ds$) :

$$J_n(\alpha)=\frac{1}{\alpha}\int_0^1(1-u)^n u^{\frac{1}{\alpha}-1}\,du$$

En prenant $\alpha=\frac1x$, on reconnaît l'intégrale de $I_n$ :

$$\boxed{I_n(x)=\frac{n^{x}}{x}\,J_n\!\left(\frac1x\right)}$$

autrement dit $J_n(\alpha)=\frac{1}{\alpha\,n^{1/\alpha}}\,I_n\!\left(\frac1\alpha\right)$. D'après la partie I (Q4), $I_n\!\left(\frac1\alpha\right)\to\Gamma\!\left(\frac1\alpha\right)$, donc :

$$J_n(\alpha)\sim\frac{\Gamma(\frac1\alpha)}{\alpha\,n^{1/\alpha}}$$

$$J_n(\alpha)\sim\Gamma\!\left(1+\frac1\alpha\right)n^{-1/\alpha}$$

Reportons dans Q2 : $P_n(\alpha)=\frac{\alpha^n n!}{(1+n\alpha)J_n(\alpha)}$, avec $1+n\alpha\sim n\alpha$ et Stirling $n!\sim\left(\frac ne\right)^n\sqrt{2\pi n}$ :

$$P_n(\alpha)\sim\frac{\alpha^n}{n\alpha\cdot\Gamma(1+\frac1\alpha)\,n^{-1/\alpha}}\left(\frac ne\right)^n\sqrt{2\pi n}$$

$$\boxed{P_n(\alpha)\sim\frac{\sqrt{2\pi}\,\alpha^{n-1}}{\Gamma\!\left(1+\frac1\alpha\right)}\;\frac{n^{\,n+\frac1\alpha-\frac12}}{e^{n}}}$$

> [!METHODE]
> Chaîne d'équivalents : $J_n$ (récurrence explicite) $\to$ lien avec $I_n$ (changement de variable) $\to$ limite $\Gamma$ (partie I) $\to$ équivalent de $P_n$ via Q2 et Stirling. Contrôle : pour $\alpha=1$, on doit retrouver Stirling $P_n(1)=n!\sim\sqrt{2\pi n}\,(\frac ne)^n$ — c'est le cas.

### Q4
> [!INDICATION]
> Factoriser $p^n$ dans $Q_n(p,x)$ pour faire apparaître $\frac xp$ ; poser $\alpha=\frac px$ dans la définition de $P_n$.

> [!INDICATION]
> Pour l'équivalent, réutiliser celui de $P_n(\alpha)$ de Q3 avec $\alpha=\frac px$ fixé.

#### Solution
$Q_n(p,x)=x(x+p)(x+2p)\cdots(x+(n-1)p)=p^n\prod_{k=0}^{n-1}\left(\frac{x}{p}+k\right)$. Avec $\alpha=\frac px$ :

$$\prod_{k=1}^{n-1}\left(k+\frac{x}{p}\right)=\left(\frac{x}{p}\right)^{n-1}\prod_{k=1}^{n-1}\left(\frac{pk}{x}+1\right)$$

$$\prod_{k=1}^{n-1}\left(k+\frac{x}{p}\right)=\left(\frac{x}{p}\right)^{n-1}P_n\!\left(\frac px\right)$$

d'où :

$$Q_n(p,x)=p^n\cdot\frac{x}{p}\cdot\left(\frac{x}{p}\right)^{n-1}P_n\!\left(\frac px\right)$$

$$\boxed{Q_n(p,x)=x^{n}\,P_n\!\left(\frac px\right)}$$

D'après Q3, $\alpha=\frac px$ étant fixé, $P_n\!\left(\frac px\right)\sim\frac{\sqrt{2\pi}(p/x)^{n-1}}{\Gamma(1+\frac{x}{p})}\frac{n^{n+\frac{x}{p}-\frac12}}{e^n}$, donc :

$$\boxed{Q_n(p,x)\sim\frac{\sqrt{2\pi}\,x\,p^{n-1}}{\Gamma\!\left(1+\frac{x}{p}\right)}\;\frac{n^{\,n+\frac{x}{p}-\frac12}}{e^{n}}}$$

> [!PIEGE]
> Contrôle d'indice : pour $p=x=1$, $Q_n(1,1)=1\cdot2\cdots n=n!$ et la formule redonne bien l'équivalent de Stirling. C'est le test à faire systématiquement sur ce type de formule.

### Q5
> [!INDICATION]
> (a) Écrire les deux produits terme à terme : $Q_n(2,x)$ contient les termes d'indices pairs à partir de $x$, $Q_n(2,x+1)$ les termes impairs à partir de $x+1$. Leur produit redonne tous les termes de $x$ à $x+2n-1$.

> [!INDICATION]
> (b) Exprimer chaque $Q_n(p,x)$ à l'aide de $I_n$ (combiner Q2, Q3 et Q4), écrire l'égalité de (a) avec ces expressions, simplifier, puis passer à la limite $n\to+\infty$ avec $I_n\to\Gamma$ et Stirling ($(2n)!/(n!)^2\sim 4^n/\sqrt{\pi n}$).

> [!INDICATION]
> (c) Choisir $x=1$ dans la relation de (b) (on sait $\Gamma(1)=1$) pour obtenir $\Gamma(\frac12)$ ; puis poser $u=t^2$ dans l'intégrale de Gauss pour la relier à $\Gamma(\frac12)$.

#### Solution
**(a)** On a $Q_n(2,x)=x(x+2)(x+4)\cdots(x+2n-2)$ et $Q_n(2,x+1)=(x+1)(x+3)\cdots(x+2n-1)$, donc :

$$Q_n(2,x)\,Q_n(2,x+1)=\big[x(x+2)\cdots(x+2n-2)\big]\big[(x+1)(x+3)\cdots(x+2n-1)\big]$$

$$Q_n(2,x)\,Q_n(2,x+1)=x(x+1)(x+2)\cdots(x+2n-1)$$

$$\boxed{Q_n(2,x)\,Q_n(2,x+1)=Q_{2n}(1,x)}$$

**(b)** Exprimons $Q_n(p,x)$ à l'aide de $I_n$. De Q2 et Q3 : $P_n\!\left(\frac px\right)=\frac{(p/x)^n n!}{(1+\frac{np}{x})J_n(\frac px)}$ et $J_n\!\left(\frac px\right)=\frac{x}{p\,n^{x/p}}I_n\!\left(\frac xp\right)$, donc :

$$Q_n(p,x)=x^n P_n\!\left(\frac px\right)$$

$$Q_n(p,x)=\frac{p^{n+1}\,n!\,n^{x/p}}{(x+np)\,I_n(\frac xp)}$$

Appliquons cette formule aux trois membres de (a) :

$$\frac{2^{n+1}n!\,n^{x/2}}{(x+2n)I_n(\frac x2)}\cdot\frac{2^{n+1}n!\,n^{(x+1)/2}}{(x+1+2n)I_n(\frac{x+1}{2})}=\frac{(2n)!\,(2n)^x}{(x+2n)I_{2n}(x)}$$

Après simplification par $x+2n$ :

$$\frac{I_{2n}(x)}{I_n(\frac x2)\,I_n(\frac{x+1}{2})}=\frac{(2n)!\,(2n)^x\,(x+1+2n)}{4^{n+1}(n!)^2 n^{x+\frac12}}$$

Faisons tendre $n\to+\infty$. D'après la partie I (Q4) : $I_{2n}(x)\to\Gamma(x)$, $I_n(\frac x2)\to\Gamma(\frac x2)$, $I_n(\frac{x+1}{2})\to\Gamma(\frac{x+1}{2})$ (car $\Gamma>0$ sur $]0,+\infty[$, le dénominateur a une limite non nulle et le quotient converge). Pour le second membre, Stirling donne $\frac{(2n)!}{(n!)^2}\sim\frac{4^n}{\sqrt{\pi n}}$, et l'on a $x+1+2n\sim 2n$, $(2n)^x=2^x n^x$, donc :

$$\frac{(2n)!\,(2n)^x\,(x+1+2n)}{4^{n+1}(n!)^2 n^{x+\frac12}}\sim\frac{4^n}{\sqrt{\pi n}}\cdot\frac{2^x n^x\cdot 2n}{4\cdot 4^n\,n^{x+\frac12}}$$

$$\frac{(2n)!\,(2n)^x\,(x+1+2n)}{4^{n+1}(n!)^2 n^{x+\frac12}}\to\frac{2^{x-1}}{\sqrt{\pi}}$$

On obtient la **formule de duplication de Legendre** :

$$\boxed{\Gamma(x)=\frac{2^{x-1}}{\sqrt{\pi}}\,\Gamma\!\left(\frac x2\right)\Gamma\!\left(\frac{x+1}{2}\right)}$$

**(c)** Pour $x=1$, avec $\Gamma(1)=\int_0^{+\infty}e^{-t}\,dt=1$ :

$$\Gamma(1)=\frac{2^{0}}{\sqrt{\pi}}\,\Gamma\!\left(\frac12\right)\Gamma(1)$$

$$\boxed{\Gamma\!\left(\frac12\right)=\sqrt{\pi}}$$

Dans $\int_0^{+\infty}e^{-t^2}dt$, posons $u=t^2$ (soit $t=\sqrt u$, $dt=\frac{du}{2\sqrt u}$) :

$$\int_0^{+\infty}e^{-t^2}\,dt=\frac12\int_0^{+\infty}e^{-u}u^{-\frac12}\,du$$

$$\int_0^{+\infty}e^{-t^2}\,dt=\frac12\,\Gamma\!\left(\frac12\right)$$

L'intégrale converge (par le changement de variable, $\Gamma(\frac12)$ converge d'après I, Q3.a) et :

$$\boxed{\int_0^{+\infty}e^{-t^2}\,dt=\frac{\sqrt{\pi}}{2}}$$

> [!METHODE]
> Identité de produits + passage à la limite = formule fonctionnelle : c'est le schéma qui redonne ici la duplication de Legendre. Le passage à la limite n'est légitime que parce que chaque $I_n$ converge (partie I) et que Stirling contrôle le rapport des factorielles.

> [!PIEGE]
> Dans (b), ne pas confondre $I_{2n}(x)$ (indice $2n$ de la suite $I_n$) et $I_n$ évaluée ailleurs : la limite de $I_{2n}(x)$ est aussi $\Gamma(x)$. Et dans (c), c'est $x=1$ qu'il faut choisir (pas $x=\frac12$), pour faire apparaître $\Gamma(\frac12)$ isolée.

#### Compléments de cours — Partie II

**Intégration par parties et récurrence.** Pour $J_n(\alpha)=\int_0^1(1-t^\alpha)^n dt$, on pose $u=(1-t^\alpha)^n$, $dv=dt$ : le crochet $[t(1-t^\alpha)^n]_0^1$ est nul, et l'intégrale restante se réécrit avec $t^\alpha=1-(1-t^\alpha)$, ce qui fait apparaître $J_{n-1}-J_n$. D'où $(1+n\alpha)J_n=n\alpha J_{n-1}$.

**Changements de variable en chaîne.** $I_n(x)=\int_0^n(1-\frac tn)^n t^{x-1}dt$ : avec $t=nu$, $I_n(x)=n^x\int_0^1(1-u)^n u^{x-1}du$. Et $J_n(\alpha)=\int_0^1(1-s^\alpha)^n ds$ : avec $s=u^{1/\alpha}$, $J_n(\alpha)=\frac1\alpha\int_0^1(1-u)^n u^{1/\alpha-1}du$. Pour $\alpha=1/x$, les deux intégrales coïncident : $I_n(x)=\frac{n^x}{x}J_n(\frac1x)$.

**Équivalents et Stirling.** De $J_n(\alpha)\sim\Gamma(1+\frac1\alpha)n^{-1/\alpha}$ et de $J_n=\frac{\alpha^n n!}{(1+n\alpha)P_n}$, on tire $P_n(\alpha)\sim\frac{\sqrt{2\pi}\alpha^{n-1}}{\Gamma(1+1/\alpha)}\frac{n^{n+1/\alpha-1/2}}{e^n}$. Contrôle en $\alpha=1$ : on retrouve $P_n(1)=n!\sim(\frac ne)^n\sqrt{2\pi n}$.

**Formule de duplication de Legendre.** $\Gamma(x)=\frac{2^{x-1}}{\sqrt\pi}\Gamma(\frac x2)\Gamma(\frac{x+1}{2})$, obtenue ici en passant à la limite dans $Q_n(2,x)Q_n(2,x+1)=Q_{2n}(1,x)$ avec $\frac{(2n)!}{(n!)^2}\sim\frac{4^n}{\sqrt{\pi n}}$. En $x=1$ : $\Gamma(\frac12)=\sqrt\pi$. L'intégrale de Gauss s'en déduit par $u=t^2$ : $\int_0^{+\infty}e^{-t^2}dt=\frac12\Gamma(\frac12)=\frac{\sqrt\pi}{2}$.

## Bilan

**Méthodes à retenir.**

- Fonction auxiliaire $h_n=e^t g_n'$ pour lire le signe de $g_n'$ ; inégalité $1-u\le e^{-u}$ (convexité de exp) pour comparer $(1-\frac tn)^n$ et $e^{-t}$ (I.1, I.3.b).
- Maximum de $ue^{-u}$ en $u=1$ : $g_n(x_n)=\frac{x_n}{n}e^{-x_n}\le\frac{1}{ne}$ (I.2), majoration uniforme qui sert ensuite sur $[0,c]$.
- Convergence de $\Gamma(x)=\int_0^{+\infty}e^{-t}t^{x-1}dt$ ssi $x>0$ (équivalent en 0, comparaison en $+\infty$) ; encadrement de $\Gamma(x)-I_n(x)$ par découpage $[0,c]\cup[c,n]$ ; argument en $\frac{\varepsilon}{2}$ pour conclure $I_n(x)\to\Gamma(x)$ (I.3, I.4).
- IPP « dériver la puissance » pour la récurrence $(1+n\alpha)J_n=n\alpha J_{n-1}$ et $J_n(\alpha)=\frac{\alpha^n n!}{(1+n\alpha)P_n(\alpha)}$ (II.1, II.2).
- Changements de variable $t=nu$ et $s=u^{1/\alpha}$ pour relier $I_n(x)=\frac{n^x}{x}J_n(\frac1x)$, puis équivalents + Stirling : $P_n(\alpha)\sim\frac{\sqrt{2\pi}\alpha^{n-1}}{\Gamma(1+1/\alpha)}\frac{n^{n+1/\alpha-1/2}}{e^n}$, $Q_n(p,x)=x^nP_n(\frac px)$ (II.3, II.4).
- Identité de produits $Q_n(2,x)Q_n(2,x+1)=Q_{2n}(1,x)$ passée à la limite : formule de duplication de Legendre, $\Gamma(\frac12)=\sqrt\pi$, intégrale de Gauss $\frac{\sqrt\pi}{2}$ (II.5).

**Pré-requis à revoir** : tableaux de variation et stricte monotonie (unicité d'un zéro), convexité de l'exponentielle, intégration par parties et changements de variable, intégrales impropres (convergence en 0 et en $+\infty$), équivalents de suites, formule de Stirling et coefficient binomial central $\frac{(2n)!}{(n!)^2}\sim\frac{4^n}{\sqrt{\pi n}}$, passage à la limite dans des produits.

**Questions classiques transposables** : I.1–I.2 (fonction auxiliaire, maximum unique et sa majoration), I.3–I.4 (limite d'intégrales dépendant de $n$ par majoration uniforme + queue convergente), II.1 (récurrence par IPP), II.3 (changement de variable faisant coïncider deux intégrales), II.5 (identité de produits et passage à la limite vers une formule fonctionnelle).

**Limites** : extraction texte du sujet dégradée (symboles $\Gamma$, $\alpha$, signes $\le$ et $-$ perdus) ; définitions reconstruites, contrôlées par cohérence interne et confirmées sur le PDF officiel. Aucune figure dans le sujet ; rien n'a été inventé au-delà de cette reconstruction forcée.
