# HEC Option générale — Mathématiques I 1984 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/48f132ff3db0fc0f062fbd4836bbc03f1e560021#diff-5c9bcfc19e6462a72e83745fd082572a24e0aaeaced896adcd0e87a82804410e) |

## Présentation du sujet

Problème d'analyse en deux parties (concours HEC, option générale, session 1984 ; aucun document, aucune calculatrice).

- **Partie I.** Pour $n \in \mathbb{N}^*$, on définit sur $[0,n]$ les fonctions :

$$f_n(t) = \left(1-\frac{t}{n}\right)^n$$

$$g_n(t) = e^{-t} - \left(1-\frac{t}{n}\right)^n$$

$$h_n(t) = e^{t}\, g_n'(t)$$

L'étude des variations de $h_n$ (Q1) donne celles de $g_n$ et un maximum unique $x_n$, majoré par $\frac{1}{ne}$ (Q2). Pour $x>0$, avec $I_n(x)=\int_0^n f_n(t)\,t^{x-1}\,dt$ et $\Gamma(x)=\int_0^{+\infty} e^{-t}t^{x-1}\,dt$ (fonction Gamma d'Euler), on encadre $\Gamma(x)-I_n(x)$ (Q3), puis on conclut que $I_n(x)\to\Gamma(x)$ (Q4) : la limite classique $(1-\frac{t}{n})^n\to e^{-t}$ redonne ainsi la formule intégrale de la fonction Gamma.

- **Partie II.** La formule de Stirling $n!\sim\left(\frac{n}{e}\right)^n\sqrt{2\pi n}$ étant admise, on pose, pour $\alpha>0$ : $P_1(\alpha)=1$ et $P_n(\alpha)=(\alpha+1)(2\alpha+1)\cdots((n-1)\alpha+1)$ pour $n\ge 2$ ; $J_0(\alpha)=1$ et $J_n(\alpha)=\int_0^1 (1-t^\alpha)^n\,dt$ pour $n\ge 1$. Une récurrence par intégration par parties (Q1) donne $J_n(\alpha)$ explicitement (Q2) ; un changement de variable relie $J_n$ à $I_n$ (Q3), d'où un équivalent de $P_n(\alpha)$. Les produits $Q_n(p,x)=x(x+p)(x+2p)\cdots(x+(n-1)p)$ (Q4) et l'identité $Q_n(2,x)\,Q_n(2,x+1)=Q_{2n}(1,x)$ (Q5.a) mènent à la formule de duplication de Legendre (Q5.b), puis à $\Gamma(\frac12)=\sqrt{\pi}$ et à l'intégrale de Gauss $\int_0^{+\infty}e^{-t^2}dt=\frac{\sqrt{\pi}}{2}$ (Q5.c).

Notions mobilisées : étude de fonctions et tableaux de variation, inégalité $1-u\le e^{-u}$, intégration par parties et changements de variable, convergence des intégrales impropres, équivalents de suites, formule de Stirling, passage à la limite.

**Limite de la source** : l'extraction du sujet est dégradée (symboles perdus : le signe $\Gamma$, le paramètre $\alpha$, plusieurs signes $\le$ et $-$). Les définitions retenues sont celles qu'impose la cohérence interne des questions, et le PDF officiel les confirme. Le sujet ne comporte aucune figure.

## Partie I

### Q1
#### Solution

On a $g_n(t)=e^{-t}-f_n(t)$, donc $g_n'(t)=-e^{-t}+\left(1-\frac{t}{n}\right)^{n-1}$, d'où :

$$h_n(t)=e^{t}\left(1-\frac{t}{n}\right)^{n-1}-1$$

Pour $n\ge 2$ et $t\in[0,n[$ :

$$h_n'(t)=\frac{e^{t}}{n}\left(1-\frac{t}{n}\right)^{n-2}(1-t)$$

Le signe de $h_n'(t)$ est celui de $1-t$. Valeurs remarquables : $h_n(0)=0$ ; $h_n(1)=e\left(1-\frac1n\right)^{n-1}-1>0$, car $\left(1-\frac1n\right)^{n-1}=\frac{1}{\left(1+\frac{1}{n-1}\right)^{n-1}}>e^{-1}$ puisque $\left(1+\frac1m\right)^m<e$ ; et $h_n(n)=-1$. Tableau de variation (pour $n\ge 2$) :

| $t$ | $0$ | | $1$ | | $x_n$ | | $n$ |
|---|---|---|---|---|---|---|---|
| $h_n'(t)$ | | $+$ | $0$ | $-$ | | $-$ | |
| $h_n(t)$ | $0$ | croissante | $h_n(1)>0$ | décroissante | $0$ | décroissante | $-1$ |

Comme $h_n$ est strictement décroissante sur $[1,n]$ de $h_n(1)>0$ à $h_n(n)=-1$, il existe un unique $x_n\in\,]1,n[$ tel que $h_n(x_n)=0$, avec $h_n>0$ sur $]0,x_n[$ et $h_n<0$ sur $]x_n,n[$. Pour $n=1$, $h_1(t)=e^t-1>0$ sur $]0,1]$ et l'on pose $x_1=1$.

Puisque $g_n'(t)=e^{-t}h_n(t)$ et que $e^{-t}>0$, $g_n$ est strictement croissante sur $[0,x_n]$ et strictement décroissante sur $[x_n,n]$ : pour tout $t\in[0,n]$, $g_n(t)\le g_n(x_n)$, et ce point $x_n$ est unique.

Enfin, l'inégalité $1-u\le e^{-u}$ pour $u\ge 0$ (étude de $u\mapsto e^{-u}-1+u$, de dérivée $1-e^{-u}\ge 0$), appliquée à $u=\frac{t}{n}\in[0,1]$, donne $\left(1-\frac{t}{n}\right)^n\le e^{-t}$, donc :

$$\boxed{g_n(t)=e^{-t}-\left(1-\frac{t}{n}\right)^n\ge 0 \text{ sur } [0,n]}$$

### Q2
#### Solution

Pour $n\ge 2$, $h_n(x_n)=0$ s'écrit :

$$e^{x_n}\left(1-\frac{x_n}{n}\right)^{n-1}=1$$

d'où $\left(1-\frac{x_n}{n}\right)^n=e^{-x_n}\left(1-\frac{x_n}{n}\right)$, puis :

$$g_n(x_n)=e^{-x_n}-\left(1-\frac{x_n}{n}\right)^n$$

$$g_n(x_n)=e^{-x_n}\left[1-\left(1-\frac{x_n}{n}\right)\right]$$

$$g_n(x_n)=\frac{x_n}{n}\,e^{-x_n}$$

La fonction $\varphi:u\mapsto ue^{-u}$ vérifie $\varphi'(u)=(1-u)e^{-u}$, donc $\varphi(u)\le\varphi(1)=\frac1e$ pour tout $u\ge 0$. Appliquée à $u=x_n$ :

$$\boxed{g_n(x_n)=\frac{x_n e^{-x_n}}{n}\le\frac{1}{ne}}$$

(Pour $n=1$ : $x_1=1$ et $g_1(1)=e^{-1}=\frac{1}{ne}$, l'inégalité est encore vraie, avec égalité.)

### Q3
#### Solution

**(a)** L'intégrale $I_n(x)=\int_0^n f_n(t)\,t^{x-1}\,dt$ a un intégrande continu sur $]0,n]$, équivalent à $t^{x-1}$ au voisinage de $0$ puisque $f_n(0)=1$ ; elle est donc convergente en $0$ si et seulement si $x>0$. **L'intégrale $I_n(x)$ converge pour tout $x>0$.**

L'intégrale $\Gamma(x)=\int_0^{+\infty}e^{-t}t^{x-1}\,dt$ converge aussi pour tout $x>0$ : au voisinage de $0$, $e^{-t}t^{x-1}\sim t^{x-1}$ est intégrable car $x>0$ ; au voisinage de $+\infty$, $e^{-t}t^{x-1}=o(e^{-t/2})$ et $e^{-t/2}$ est intégrable. **L'intégrale $\Gamma(x)$ converge pour tout $x>0$.**

**(b)** Soit $c>0$ et $n>c$ (ce qui assure $[0,c]\subset[0,n]$). On a $f_n(t)\le e^{-t}$ sur $[0,n]$, donc $g_n=e^{-t}-f_n\ge 0$, et :

$$\Gamma(x)-I_n(x)=\int_0^n g_n(t)\,t^{x-1}\,dt+\int_n^{+\infty}e^{-t}t^{x-1}\,dt\ge 0$$

D'autre part $g_n(t)=e^{-t}-f_n(t)\le e^{-t}$, donc :

$$\int_0^n g_n(t)t^{x-1}\,dt=\int_0^c g_n(t)t^{x-1}\,dt+\int_c^n g_n(t)t^{x-1}\,dt$$

$$\int_0^n g_n(t)t^{x-1}\,dt\le\int_0^c g_n(t)t^{x-1}\,dt+\int_c^n e^{-t}t^{x-1}\,dt$$

Comme $\int_c^n e^{-t}t^{x-1}dt+\int_n^{+\infty}e^{-t}t^{x-1}dt=\int_c^{+\infty}e^{-t}t^{x-1}dt$, on obtient :

$$\boxed{0\le\Gamma(x)-I_n(x)\le\int_0^c g_n(t)\,t^{x-1}\,dt+\int_c^{+\infty}e^{-t}\,t^{x-1}\,dt}$$

### Q4
#### Solution

Fixons $x>0$ et $\varepsilon>0$. L'intégrale $\int_0^{+\infty}e^{-t}t^{x-1}dt$ converge, donc il existe $c>0$ tel que :

$$\int_c^{+\infty}e^{-t}t^{x-1}\,dt<\frac{\varepsilon}{2}$$

D'après Q1 et Q2, pour $n>c$ et tout $t\in[0,c]$ : $0\le g_n(t)\le g_n(x_n)\le\frac{1}{ne}$, donc :

$$\int_0^c g_n(t)t^{x-1}\,dt\le\frac{c^{x}}{nex}$$

Soit $N>c$ un entier tel que $\frac{c^x}{Nex}<\frac{\varepsilon}{2}$. Pour $n\ge N$, d'après Q3(b) :

$$0\le\Gamma(x)-I_n(x)<\varepsilon$$

$$
\boxed{\lim_{n\to+\infty}I_n(x)=\Gamma(x)}$$

## Partie II

On admet la formule de Stirling : $n!\sim\left(\frac{n}{e}\right)^n\sqrt{2\pi n}$. Pour $\alpha>0$ : $P_1(\alpha)=1$, $P_n(\alpha)=(\alpha+1)(2\alpha+1)\cdots((n-1)\alpha+1)$ pour $n\ge 2$ ; $J_0(\alpha)=1$, $J_n(\alpha)=\int_0^1(1-t^\alpha)^n\,dt$ pour $n\ge 1$.

### Q1
#### Solution

Intégrons par parties, avec $u=(1-t^\alpha)^n$ et $dv=dt$ (donc $v=t$ et $du=-n\alpha\,t^{\alpha-1}(1-t^\alpha)^{n-1}dt$) :

$$J_n(\alpha)=\Big[t(1-t^\alpha)^n\Big]_0^1+n\alpha\int_0^1 t^\alpha(1-t^\alpha)^{n-1}\,dt$$

Le crochet est nul, et $t^\alpha=1-(1-t^\alpha)$, donc :

$$J_n(\alpha)=n\alpha\int_0^1\big[1-(1-t^\alpha)\big](1-t^\alpha)^{n-1}\,dt$$

$$J_n(\alpha)=n\alpha\big(J_{n-1}(\alpha)-J_n(\alpha)\big)$$

$$\boxed{(1+n\alpha)\,J_n(\alpha)=n\alpha\,J_{n-1}(\alpha)}$$

### Q2
#### Solution

D'après Q1, pour $n\ge 1$ : $J_n(\alpha)=\frac{n\alpha}{1+n\alpha}J_{n-1}(\alpha)$. Par récurrence, avec $J_0(\alpha)=1$ :

$$J_n(\alpha)=\prod_{k=1}^{n}\frac{k\alpha}{1+k\alpha}$$

$$J_n(\alpha)=\frac{\alpha^n\,n!}{(\alpha+1)(2\alpha+1)\cdots(n\alpha+1)}$$

Or $P_n(\alpha)=(\alpha+1)(2\alpha+1)\cdots((n-1)\alpha+1)$, donc $(\alpha+1)(2\alpha+1)\cdots(n\alpha+1)=(n\alpha+1)P_n(\alpha)$, et :

$$\boxed{J_n(\alpha)=\frac{\alpha^n\,n!}{(1+n\alpha)\,P_n(\alpha)}}$$

### Q3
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

### Q4
#### Solution

$Q_n(p,x)=x(x+p)(x+2p)\cdots(x+(n-1)p)=p^n\prod_{k=0}^{n-1}\left(\frac{x}{p}+k\right)$. Avec $\alpha=\frac px$ :

$$\prod_{k=1}^{n-1}\left(k+\frac{x}{p}\right)=\left(\frac{x}{p}\right)^{n-1}\prod_{k=1}^{n-1}\left(\frac{pk}{x}+1\right)$$

$$\prod_{k=1}^{n-1}\left(k+\frac{x}{p}\right)=\left(\frac{x}{p}\right)^{n-1}P_n\!\left(\frac px\right)$$

d'où :

$$Q_n(p,x)=p^n\cdot\frac{x}{p}\cdot\left(\frac{x}{p}\right)^{n-1}P_n\!\left(\frac px\right)$$

$$\boxed{Q_n(p,x)=x^{n}\,P_n\!\left(\frac px\right)}$$

D'après Q3, $\alpha=\frac px$ étant fixé, $P_n\!\left(\frac px\right)\sim\frac{\sqrt{2\pi}(p/x)^{n-1}}{\Gamma(1+\frac{x}{p})}\frac{n^{n+\frac{x}{p}-\frac12}}{e^n}$, donc :

$$\boxed{Q_n(p,x)\sim\frac{\sqrt{2\pi}\,x\,p^{n-1}}{\Gamma\!\left(1+\frac{x}{p}\right)}\;\frac{n^{\,n+\frac{x}{p}-\frac12}}{e^{n}}}$$

### Q5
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

## Bilan

- **Partie I** : l'étude du signe par la fonction auxiliaire $h_n=e^t g_n'$ (qui fait disparaître le facteur $e^{-t}$) donne les variations de $g_n=e^{-t}-(1-\frac tn)^n$ et un maximum unique $x_n\in\,]1,n[$, avec la majoration clé $g_n(x_n)=\frac{x_n e^{-x_n}}{n}\le\frac{1}{ne}$ (maximum de $ue^{-u}$ en $u=1$). L'inégalité $1-u\le e^{-u}$ fournit $0\le e^{-t}-f_n(t)\le e^{-t}$, d'où l'encadrement de $\Gamma(x)-I_n(x)$ ; la majoration uniforme $g_n\le\frac{1}{ne}$ sur $[0,c]$ et la convergence de la queue $\int_c^{+\infty}e^{-t}t^{x-1}dt$ donnent $I_n(x)\to\Gamma(x)$ par un argument en $\frac{\varepsilon}{2}$.
- **Partie II** : l'intégration par parties donne la récurrence $(1+n\alpha)J_n=n\alpha J_{n-1}$ et $J_n(\alpha)=\frac{\alpha^n n!}{(1+n\alpha)P_n(\alpha)}$ ; les changements de variable $t=nu$ puis $s=u^{1/\alpha}$ relient $I_n$ et $J_n$ ($I_n(x)=\frac{n^x}{x}J_n(\frac1x)$) ; avec Stirling, $P_n(\alpha)\sim\frac{\sqrt{2\pi}\alpha^{n-1}}{\Gamma(1+1/\alpha)}\frac{n^{n+1/\alpha-1/2}}{e^n}$ et $Q_n(p,x)=x^n P_n(\frac px)$. L'identité $Q_n(2,x)Q_n(2,x+1)=Q_{2n}(1,x)$, passée à la limite avec Stirling, redonne la formule de duplication de Legendre $\Gamma(x)=\frac{2^{x-1}}{\sqrt\pi}\Gamma(\frac x2)\Gamma(\frac{x+1}{2})$, d'où $\Gamma(\frac12)=\sqrt\pi$ et l'intégrale de Gauss $\frac{\sqrt\pi}{2}$.
- **Pré-requis à revoir** : étude de fonctions et tableaux de variation, inégalité de convexité $1-u\le e^{-u}$, intégration par parties et changements de variable, convergence des intégrales impropres (comparaison, équivalents en 0 et en $+\infty$), équivalents de suites et formule de Stirling, passage à la limite dans des produits.
- **Questions classiques transposables** : limite de $(1-\frac tn)^n$, encadrement d'une différence d'intégrales par une queue convergente et une majoration uniforme, récurrence par intégration par parties, changement de variable dans une intégrale dépendant d'un paramètre, identité de produits et passage à la limite (Legendre).
- **Limites** : extraction texte du sujet dégradée (symboles $\Gamma$, $\alpha$, signes $\le$ et $-$ perdus) ; définitions reconstruites, contrôlées par cohérence interne et confirmées sur le PDF officiel. Aucune figure dans le sujet ; rien n'a été inventé au-delà de cette reconstruction forcée.
