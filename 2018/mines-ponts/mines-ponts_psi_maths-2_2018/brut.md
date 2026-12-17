# Mines-Ponts PSI — Maths 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts 2018, filière PSI (durée 3 h, calculatrice et tout dispositif électronique interdits). Le sujet, intitulé « Transformation d'Ornstein-Uhlenbeck », comporte **21 questions** en quatre parties et aboutit à une preuve de la vitesse de convergence en $O(1/\sqrt n)$ dans le théorème central limite, par le semi-groupe d'Ornstein-Uhlenbeck et la méthode de Stein :

- **Partie I — Préliminaires** (Q1–Q4) : changement de variables dans la formule de Taylor à reste intégral, intégrabilité des $x^n e^{-\lambda x^2}$, calcul explicite d'une intégrale, structure d'algèbre de l'espace $C_l(\mathbb R)$ des fonctions continues à croissance lente ;
- **Partie II — Transformation d'Ornstein-Uhlenbeck** (Q5–Q10) : définition de $P_t$ par noyau gaussien, intégrabilité du noyau, continuité de $t\mapsto P_tf(x)$ et limite en $+\infty$, changement de variables (Q7), dérivabilité en $x$ et formule de la dérivée (Q9), stabilité de $C_l$ (Q10) ; le lemme 1 (dérivées d'ordre $k$ de $P_tf$, formule (1)) est admis ;
- **Partie III — Générateur infinitésimal** (Q11–Q13) : dérivation en $t$ de $P_tf(x)$ sur $]0,+\infty[$, intégration par parties gaussienne, prolongement en $t=0$ faisant apparaître $Lf=f''-xf'$ ;
- **Partie IV — Théorème central limite** (Q14–Q21) : moments de $X_1$, indépendance mutuelle et indépendance « leave-one-out », identité de Stein (Q17), double développement de Taylor (Q18), borne sur $\mathbb E[Lg(S)]$ (Q19), régularisation par $P_t$ (Q20), conclusion en $O(1/\sqrt n)$ (Q21).

**Limite de la source** : l'énoncé a été extrait en texte brut et les radicaux ont disparu de l'extraction (ainsi $\sigma_t=\sqrt{1-e^{-2t}}$ se lit « $\sigma_t=1-e^{-2t}$ », et $S_n=\frac{1}{\sqrt n}\sum X_i$ perd sa racine). Les lectures retenues ici sont celles qu'impose la cohérence mathématique du sujet (elles sont redérivées dans le corrigé et signalées dans la revue) ; aucune valeur numérique n'est inventée. Il n'y a pas de figure dans l'énoncé.

Notations : on pose $\varphi(y)=\frac{1}{\sqrt{2\pi}}e^{-y^2/2}$ et $\sigma_t=\sqrt{1-e^{-2t}}$ pour $t\ge0$.

## Partie I — Préliminaires

### Q1
#### Solution

La formule de Taylor avec reste intégral s'écrit
$$f(b)=\sum_{j=0}^{k}\frac{f^{(j)}(a)}{j!}(b-a)^j+\frac{1}{k!}\int_a^b (b-t)^k f^{(k+1)}(t)\,dt.$$
Dans le reste intégral, on pose le changement de variables $t=a+\theta(b-a)$, donc $dt=(b-a)\,d\theta$, $b-t=(1-\theta)(b-a)$, et $\theta$ décrit $[0,1]$ quand $t$ décrit $[a,b]$ :
$$\frac{1}{k!}\int_a^b (b-t)^k f^{(k+1)}(t)\,dt=\frac{(b-a)^{k+1}}{k!}\int_0^1 (1-\theta)^k f^{(k+1)}(a+\theta(b-a))\,d\theta.$$
D'où
$$\boxed{f(b)=\sum_{j=0}^{k}\frac{f^{(j)}(a)}{j!}(b-a)^j+\frac{(b-a)^{k+1}}{k!}\int_0^1 (1-\theta)^k f^{(k+1)}(a+\theta(b-a))\,d\theta.}$$

### Q2
#### Solution

On a $x^2 g_{n,\lambda}(x)=x^{n+2}e^{-\lambda x^2}$. Par croissance comparée (poser $u=\lambda x^2$, de sorte que $x^{n+2}e^{-\lambda x^2}=\lambda^{-(n+2)/2}u^{(n+2)/2}e^{-u}$ avec $u\to+\infty$ quand $|x|\to+\infty$),
$$\lim_{|x|\to+\infty}x^2 g_{n,\lambda}(x)=0.$$
Il existe donc $A>0$ tel que $|x^2 g_{n,\lambda}(x)|\le 1$ pour $|x|\ge A$, c'est-à-dire $|g_{n,\lambda}(x)|\le \frac{1}{x^2}$, fonction intégrable sur $\{|x|\ge A\}$. Sur le segment $[-A,A]$, $g_{n,\lambda}$ est continue donc intégrable. Ainsi $g_{n,\lambda}$ est intégrable sur $\mathbb R$.

### Q3
#### Solution

On calcule
$$I=\int_0^{+\infty}\frac{e^{-3t}}{\sqrt{1-e^{-2t}}}\,dt.$$
Posons $\theta=\arcsin(e^{-t})$, c'est-à-dire $e^{-t}=\sin\theta$. Alors $dt=-\frac{\cos\theta}{\sin\theta}\,d\theta$, $\sqrt{1-e^{-2t}}=\cos\theta$ (pour $\theta\in[0,\pi/2]$), $e^{-3t}=\sin^3\theta$, et les bornes deviennent $\theta=\frac{\pi}{2}$ en $t=0$ et $\theta=0$ quand $t\to+\infty$. Par conséquent
$$\frac{e^{-3t}}{\sqrt{1-e^{-2t}}}\,dt=-\sin^2\theta\,d\theta$$
et
$$I=\int_0^{\pi/2}\sin^2\theta\,d\theta=\frac{\pi}{4}.$$
$$\boxed{I=\frac{\pi}{4}}$$

### Q4
#### Solution

Soit $u=|x|\ge0$. Si $u\le1$, alors $1+u^m\le2$ et $1+u^n\le2$, donc
$$\frac{(1+u^m)(1+u^n)}{1+u^{m+n}}\le 4.$$
Si $u\ge1$, alors $1+u^m\le 2u^m$ et $1+u^n\le 2u^n$, donc
$$\frac{(1+u^m)(1+u^n)}{1+u^{m+n}}\le\frac{4u^{m+n}}{u^{m+n}}=4.$$
La fonction $x\mapsto\frac{(1+|x|^m)(1+|x|^n)}{1+|x|^{m+n}}$ est donc bornée sur $\mathbb R$ (par 4).

Si $f,g\in C_l(\mathbb R)$, avec $|f(x)|\le A(1+|x|^m)$ et $|g(x)|\le B(1+|x|^n)$, alors
$$|f(x)+g(x)|\le (A+B)\bigl(1+|x|^{\max(m,n)}\bigr)$$
et
$$|\lambda f(x)|\le |\lambda|A(1+|x|^m),$$
de sorte que $C_l(\mathbb R)$ est un sous-espace vectoriel de l'espace des fonctions continues sur $\mathbb R$. Pour le produit, on écrit
$$|f(x)g(x)|\le AB(1+|x|^m)(1+|x|^n)=AB\bigl(1+|x|^{m+n}\bigr)\frac{(1+|x|^m)(1+|x|^n)}{1+|x|^{m+n}}\le 4AB\bigl(1+|x|^{m+n}\bigr),$$
donc $fg\in C_l(\mathbb R)$ : $C_l(\mathbb R)$ est stable par produit. Enfin, si $P(x)=\sum_{j=0}^{d}a_jx^j$ est un polynôme,
$$|P(x)|\le \sum_{j=0}^{d}|a_j|\,|x|^j\le\Bigl(\sum_{j=0}^{d}|a_j|\Bigr)(1+|x|^d),$$
donc $P\in C_l(\mathbb R)$.

## Partie II — Transformation d'Ornstein-Uhlenbeck

### Q5
#### Solution

Pour $t=0$, on a $\sigma_0=0$ et la fonction étudiée est $y\mapsto f(x)\varphi(y)$, intégrable. Soit maintenant $t>0$. Comme $e^{-t}\le1$ et $\sigma_t\le1$,
$$|e^{-t}x+\sigma_t y|\le e^{-t}|x|+\sigma_t|y|\le |x|+|y|.$$
Soit $|f(u)|\le A(1+|u|^m)$. Pour $m\ge1$, par convexité de $u\mapsto u^m$ sur $\mathbb R_+$, $(|x|+|y|)^m\le 2^{m-1}(|x|^m+|y|^m)$ (le cas $m=0$ est immédiat), donc
$$|f(e^{-t}x+\sigma_t y)|\le A\bigl(1+2^{m-1}(|x|^m+|y|^m)\bigr).$$
Ainsi
$$\Bigl|\frac{1}{\sqrt{2\pi}}f(e^{-t}x+\sigma_t y)e^{-y^2/2}\Bigr|\le \frac{A}{\sqrt{2\pi}}\bigl(1+2^{m-1}|x|^m+2^{m-1}|y|^m\bigr)e^{-y^2/2}.$$
Le membre de droite est intégrable sur $\mathbb R$ : $e^{-y^2/2}$ est intégrable (formule admise) et $|y|^m e^{-y^2/2}=g_{m,1/2}(y)$ est intégrable d'après Q2. Par comparaison, la fonction $y\mapsto\frac{1}{\sqrt{2\pi}}f(e^{-t}x+\sigma_t y)e^{-y^2/2}$ est intégrable sur $\mathbb R$.

### Q6
#### Solution

**Inégalité auxiliaire.** Pour tout $t\ge0$, $e^{-t}\le1$ et $\sigma_t=\sqrt{1-e^{-2t}}\le1$, donc
$$\bigl|e^{-t}x+\sigma_t y\bigr|\le |x|+|y|.$$
Soit $|f(u)|\le A(1+|u|^m)$. Alors pour tout $t\ge0$,
$$|f(e^{-t}x+\sigma_t y)|\le A\bigl(1+(|x|+|y|)^m\bigr)\le A_m(1+|y|^m)$$
pour une constante $A_m$ ne dépendant que de $A$, $m$ et $|x|$. La fonction dominante $A_m(1+|y|^m)\varphi(y)$ est intégrable d'après Q2.

**Continuité en $t_0>0$.** Quand $t\to t_0$, $e^{-t}x+\sigma_t y\to e^{-t_0}x+\sigma_{t_0}y$ pour tout $y$, donc par continuité de $f$ l'intégrande de $P_tf(x)$ converge simplement ; le théorème de convergence dominée donne $P_tf(x)\to P_{t_0}f(x)$.

**Continuité en $0$.** Comme $\int_{\mathbb R}\varphi(y)\,dy=1$,
$$P_tf(x)-f(x)=\int_{\mathbb R}\bigl[f(e^{-t}x+\sigma_t y)-f(x)\bigr]\varphi(y)\,dy.$$
L'intégrande tend simplement vers $0$ quand $t\to0^+$ (car $e^{-t}x+\sigma_t y\to x$ et $f$ est continue) et il est dominé par $\bigl(A_m(1+|y|^m)+|f(x)|\bigr)\varphi(y)$, intégrable. Donc $P_tf(x)\to f(x)=P_0f(x)$ : $h_x$ est continue en $0$.

**Limite en $+\infty$.** Quand $t\to+\infty$, $e^{-t}x\to0$ et $\sigma_t\to1$, donc $e^{-t}x+\sigma_t y\to y$ pour tout $y$ ; le même argument de convergence dominée donne
$$\lim_{t\to+\infty}P_tf(x)=\int_{\mathbb R}f(y)\varphi(y)\,dy=\int_{\mathbb R}\frac{1}{\sqrt{2\pi}}f(y)e^{-y^2/2}\,dy.$$

Ainsi $h_x$ est continue sur $\mathbb R_+$ et la limite annoncée est établie.

### Q7
#### Solution

Par définition,
$$P_tf(x+h)=\int_{\mathbb R}f(e^{-t}x+e^{-t}h+\sigma_t y)e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}.$$
On pose $y'=y+\frac{e^{-t}h}{\sigma_t}$, c'est-à-dire $y=y'-\frac{e^{-t}h}{\sigma_t}$, de sorte que $dy=dy'$ et
$$e^{-t}x+e^{-t}h+\sigma_t y=e^{-t}x+\sigma_t y'.$$
De plus
$$-\frac{y^2}{2}=-\frac12\Bigl(y'-\frac{e^{-t}h}{\sigma_t}\Bigr)^2.$$
En renommant $y'$ en $y$, on obtient
$$\boxed{P_tf(x+h)=\int_{\mathbb R}f(e^{-t}x+\sigma_t y)\exp\Bigl(-\frac12\bigl(y-\tfrac{e^{-t}h}{\sigma_t}\bigr)^2\Bigr)\frac{dy}{\sqrt{2\pi}}.}$$

### Q8
#### Solution

On dérive : $\hat g_y(h)=\exp\bigl(-\frac12(y-\lambda h)^2\bigr)$, donc
$$\hat g_y'(h)=\lambda(y-\lambda h)\exp\Bigl(-\frac12(y-\lambda h)^2\Bigr).$$
Posons $v=y-\lambda h$. Pour $h\in[-1/\lambda,1/\lambda]$, on a $|v|\le |y|+\lambda|h|\le |y|+1$.

Si $|y|\le1$ : comme $e^{-v^2/2}\le1$,
$$|\hat g_y'(h)|=\lambda|v|e^{-v^2/2}\le\lambda|v|\le\lambda(|y|+1).$$

Si $|y|>1$ : on a $|v|\ge |y|-1>0$ et $|v|\le |y|+1$, donc $\frac{|v|}{|y|+1}\le1$ et $e^{-v^2/2}\le e^{-(|y|-1)^2/2}$, d'où
$$|v|e^{-v^2/2}=\frac{|v|}{|y|+1}\cdot(|y|+1)e^{-v^2/2}\le(|y|+1)e^{-(|y|-1)^2/2},$$
et par conséquent
$$|\hat g_y'(h)|\le\lambda(|y|+1)\exp\Bigl(-\frac12(|y|-1)^2\Bigr).$$
En résumé, pour tout $h\in[-1/\lambda,1/\lambda]$ :

si $|y|\le1$,
$$|\hat g_y'(h)|\le\lambda(|y|+1),$$

si $|y|>1$,
$$|\hat g_y'(h)|\le\lambda(|y|+1)\exp\Bigl(-\frac12(|y|-1)^2\Bigr).$$

### Q9
#### Solution

D'après Q7, en posant $\lambda=\frac{e^{-t}}{\sigma_t}$ (licite car $t>0$ est fixé, donc $\sigma_t>0$),
$$P_tf(x+h)=\int_{\mathbb R}f(e^{-t}x+\sigma_t y)\,\hat g_y(h)\,\frac{dy}{\sqrt{2\pi}}.$$
Donc
$$\frac{P_tf(x+h)-P_tf(x)}{h}=\int_{\mathbb R}f(e^{-t}x+\sigma_t y)\,\frac{\hat g_y(h)-\hat g_y(0)}{h}\,\frac{dy}{\sqrt{2\pi}}.$$
Par l'inégalité des accroissements finis, pour $|h|\le1/\lambda$,
$$\Bigl|\frac{\hat g_y(h)-\hat g_y(0)}{h}\Bigr|\le\sup_{|h'|\le1/\lambda}|\hat g_y'(h')|\le C_y,$$
où $C_y=\lambda(|y|+1)$ si $|y|\le1$ et $C_y=\lambda(|y|+1)e^{-(|y|-1)^2/2}$ si $|y|>1$ (Q8). Comme $|f(e^{-t}x+\sigma_t y)|\le A_m(1+|y|^m)$ et que $(1+|y|^m)(|y|+1)e^{-(|y|-1)^2/2}$ est intégrable sur $\mathbb R$ (décroissance gaussienne, Q2), le théorème de convergence dominée s'applique quand $h\to0$. Or
$$\frac{\hat g_y(h)-\hat g_y(0)}{h}\to\hat g_y'(0)=\lambda y e^{-y^2/2}.$$
On en déduit
$$\lim_{h\to0}\frac{P_tf(x+h)-P_tf(x)}{h}=\frac{e^{-t}}{\sigma_t}\int_{\mathbb R}f(e^{-t}x+\sigma_t y)\,y\,e^{-y^2/2}\frac{dy}{\sqrt{2\pi}},$$
soit
$$\boxed{(P_tf)'(x)=\frac{e^{-t}}{\sigma_t}\int_{\mathbb R}f(e^{-t}x+\sigma_t y)\,y\,e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}.}$$
La continuité de $(P_tf)'$ sur $\mathbb R$ se prouve par le même argument de convergence dominée en faisant varier $x$ dans un segment : l'intégrande est continu en $x$ et dominé par $A_m(1+|y|^m)|y|e^{-y^2/2}$. Donc $P_tf$ est de classe $C^1$ sur $\mathbb R$.

### Q10
#### Solution

Pour $m=0$, l'inégalité est immédiate ($1\le2$). Pour $m\ge1$, comme $|a+b|\le2\max(|a|,|b|)$,
$$|a+b|^m\le 2^m\max(|a|^m,|b|^m)\le 2^m(|a|^m+|b|^m).$$
Soit $f\in C_l(\mathbb R)$, avec $|f(u)|\le A(1+|u|^m)$. Alors
$$|P_tf(x)|\le\int_{\mathbb R}|f(e^{-t}x+\sigma_t y)|\varphi(y)\,dy\le A\int_{\mathbb R}\bigl(1+|e^{-t}x+\sigma_t y|^m\bigr)\varphi(y)\,dy.$$
D'après l'inégalité précédente,
$$|e^{-t}x+\sigma_t y|^m\le 2^m\bigl(e^{-tm}|x|^m+\sigma_t^m|y|^m\bigr).$$
Avec $M_m=\int_{\mathbb R}|y|^m\varphi(y)\,dy<+\infty$ (Q2), on obtient, puisque $e^{-tm}\le1$,
$$|P_tf(x)|\le A\bigl(1+2^me^{-tm}|x|^m+2^m\sigma_t^mM_m\bigr)\le A'(1+|x|^m)$$
où $A'=A(1+2^m\sigma_t^mM_m)$. La fonction $x\mapsto P_tf(x)$ est donc à croissance lente ; étant continue, elle appartient à $C_l(\mathbb R)$.

## Partie III — Générateur infinitésimal

Dans toute cette partie, $f\in C_l^2(\mathbb R)$ et $x\in\mathbb R$ sont fixés.

### Q11
#### Solution

Pour $t>0$, on dérive sous l'intégrale définissant $P_tf(x)$. On a $\sigma_t'=\frac{e^{-2t}}{\sigma_t}$, donc
$$\frac{\partial}{\partial t}\Bigl[f(e^{-t}x+\sigma_t y)\Bigr]=f'(e^{-t}x+\sigma_t y)\Bigl(-e^{-t}x+\frac{e^{-2t}}{\sigma_t}y\Bigr).$$
Pour $t$ parcourant un segment $[a,b]\subset]0,+\infty[$, comme $f'\in C_l(\mathbb R)$ (dire $|f'(u)|\le B(1+|u|^m)$),
$$\Bigl|f'(e^{-t}x+\sigma_t y)\Bigl(-e^{-t}x+\frac{e^{-2t}}{\sigma_t}y\Bigr)\Bigr|\le B_m(1+|y|^m)\bigl(|x|+\tfrac{e^{-2a}}{\sigma_a}|y|\bigr),$$
fonction intégrable contre $\varphi(y)\,dy$ (Q2). La dérivation sous le signe somme est donc licite sur $]0,+\infty[$ et
$$h_x'(t)=\int_{\mathbb R}f'(e^{-t}x+\sigma_t y)\Bigl(-e^{-t}x+\frac{e^{-2t}}{\sigma_t}y\Bigr)\varphi(y)\,dy.$$
En séparant les deux termes et en reconnaissant $P_tf'$ dans le premier, il vient, pour tout $t_0>0$,
$$\boxed{h_x'(t_0)=-e^{-t_0}x\,(P_{t_0}f')(x)+\frac{e^{-2t_0}}{\sigma_{t_0}}\int_{\mathbb R}f'(e^{-t_0}x+\sigma_{t_0}y)\,y\,e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}.}$$
La continuité de $h_x'$ sur $]0,+\infty[$ résulte du même argument de domination. Ainsi $h_x$ est de classe $C^1$ sur $]0,+\infty[$.

### Q12
#### Solution

Comme $\frac{d}{dy}e^{-y^2/2}=-y\,e^{-y^2/2}$, une intégration par parties donne
$$\int_{\mathbb R}g(\sigma_{t_0}y)\,y\,e^{-y^2/2}\,dy=-\int_{\mathbb R}g(\sigma_{t_0}y)\frac{d}{dy}\Bigl(e^{-y^2/2}\Bigr)dy=\sigma_{t_0}\int_{\mathbb R}g'(\sigma_{t_0}y)e^{-y^2/2}\,dy,$$
les termes de bord étant nuls car $|g(\sigma_{t_0}y)e^{-y^2/2}|\le B(1+(\sigma_{t_0}|y|)^m)e^{-y^2/2}\to0$ quand $|y|\to\infty$. D'où
$$\boxed{\int_{\mathbb R}g(\sigma_{t_0}y)\,y\,e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}=\sigma_{t_0}\int_{\mathbb R}g'(\sigma_{t_0}y)\,e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}.}$$

### Q13
#### Solution

Appliquons Q12 à $g(u)=f'(e^{-t_0}x+u)$, qui appartient à $C_l^1(\mathbb R)$ car $f\in C_l^2$. Alors $g'(u)=f''(e^{-t_0}x+u)$ et
$$\int_{\mathbb R}f'(e^{-t_0}x+\sigma_{t_0}y)\,y\,\varphi(y)\,dy=\sigma_{t_0}\int_{\mathbb R}f''(e^{-t_0}x+\sigma_{t_0}y)\varphi(y)\,dy=\sigma_{t_0}(P_{t_0}f'')(x).$$
La formule de Q11 devient donc
$$h_x'(t_0)=-e^{-t_0}x\,(P_{t_0}f')(x)+e^{-2t_0}(P_{t_0}f'')(x).$$
Quand $t_0\to0^+$, on a $e^{-t_0}\to1$ et $e^{-2t_0}\to1$ ; d'autre part, par la continuité en $0$ établie en Q6 appliquée à $f'$ et à $f''$ (qui sont dans $C_l(\mathbb R)$), $P_{t_0}f'(x)\to f'(x)$ et $P_{t_0}f''(x)\to f''(x)$. Donc
$$\lim_{t_0\to0^+}h_x'(t_0)=f''(x)-xf'(x).$$
Par le théorème de prolongement (si une fonction est continue sur $\mathbb R_+$, de classe $C^1$ sur $]0,+\infty[$, et si sa dérivée admet une limite finie $\ell$ en $0^+$, alors elle est dérivable en $0$ avec pour dérivée $\ell$ — penser aux accroissements finis — et sa dérivée est continue en $0$), $h_x$ est de classe $C^1$ sur $\mathbb R_+$ tout entière et
$$\boxed{h_x'(0)=f''(x)-xf'(x)=(Lf)(x).}$$

## Partie IV — Théorème central limite

### Q14
#### Solution

On découpe l'espace probabilisé selon la position de $|X_1|$ par rapport à 1. D'une part,
$$\mathbb E[|X_1|]=\mathbb E\bigl[|X_1|\mathbf 1_{\{|X_1|\le1\}}\bigr]+\mathbb E\bigl[|X_1|\mathbf 1_{\{|X_1|>1\}}\bigr]\le 1+\mathbb E\bigl[|X_1|^3\mathbf 1_{\{|X_1|>1\}}\bigr]\le 1+\mathbb E[|X_1|^3]<+\infty,$$
car $|X_1|\le|X_1|^3$ sur l'événement $\{|X_1|>1\}$. D'autre part,
$$\mathbb E[X_1^2]=\mathbb E\bigl[X_1^2\mathbf 1_{\{|X_1|\le1\}}\bigr]+\mathbb E\bigl[X_1^2\mathbf 1_{\{|X_1|>1\}}\bigr]\le 1+\mathbb E[|X_1|^3]<+\infty.$$
Les variables $X_1$ et $X_1^2$ ont donc une espérance finie.

### Q15
#### Solution

**Définition.** Les variables aléatoires $X_1,\dots,X_n$ sont mutuellement indépendantes si, pour tous boréliens $B_1,\dots,B_n$ de $\mathbb R$,
$$\mathbb P(X_1\in B_1,\dots,X_n\in B_n)=\prod_{i=1}^n\mathbb P(X_i\in B_i).$$

**Conséquence.** Soit $B_1$ un borélien de $\mathbb R$. Pour un rectangle $B_2\times\cdots\times B_n$ de $\mathbb R^{n-1}$,
$$\mathbb P\bigl(X_1\in B_1,(X_2,\dots,X_n)\in B_2\times\cdots\times B_n\bigr)=\prod_{i=1}^n\mathbb P(X_i\in B_i)=\mathbb P(X_1\in B_1)\,\mathbb P\bigl((X_2,\dots,X_n)\in B_2\times\cdots\times B_n\bigr).$$
Les rectangles boréliens engendrent la tribu borélienne de $\mathbb R^{n-1}$ ; par le théorème des classes monotones (deux mesures bornées égales sur une classe stable par intersections et engendrant la tribu sont égales), l'égalité s'étend à tout borélien $B$ de $\mathbb R^{n-1}$. Donc $X_1$ et $(X_2,\dots,X_n)$ sont indépendantes.

### Q16
#### Solution

La variable $S^{(i)}=\frac{1}{\sqrt n}\sum_{j\ne i}X_j$ est une fonction mesurable de $(X_j)_{j\ne i}$, donc est indépendante de $X_i$ d'après Q15. Si $U$ et $V$ sont des variables aléatoires indépendantes et si $\phi,\psi$ sont des fonctions mesurables bornées (ou positives), alors $\mathbb E[\phi(U)\psi(V)]=\mathbb E[\phi(U)]\,\mathbb E[\psi(V)]$. Appliqué à $U=X_i$, $V=S^{(i)}$, $\phi(x)=x^m$ et $\psi=g$ (avec $g$ bornée), cela donne, pour $m\in\{1,2,3\}$ et tout $i\in\{1,\dots,n\}$,
$$\boxed{\mathbb E\bigl[X_i^m g(S^{(i)})\bigr]=\mathbb E[X_i^m]\,\mathbb E\bigl[g(S^{(i)})\bigr].}\qquad(2)$$

### Q17
#### Solution

D'après (2) appliquée avec $m=1$ à la fonction $g'$ et comme $\mathbb E[X_1]=0$,
$$\mathbb E\bigl[X_i g'(S^{(i)})\bigr]=\mathbb E[X_i]\,\mathbb E\bigl[g'(S^{(i)})\bigr]=0,$$
donc
$$\mathbb E\bigl[X_i g'(S)\bigr]=\mathbb E\bigl[X_i\bigl(g'(S)-g'(S^{(i)})\bigr)\bigr].$$
En sommant sur $i$ et en divisant par $\sqrt n$, comme $S=\frac{1}{\sqrt n}\sum_{i=1}^n X_i$,
$$\mathbb E\bigl[S g'(S)\bigr]=\frac{1}{\sqrt n}\sum_{i=1}^n\mathbb E\Bigl[X_i\bigl(g'(S)-g'(S^{(i)})\bigr)\Bigr].$$
D'autre part, $\mathbb E[g''(S)]=\frac1n\sum_{i=1}^n\mathbb E[g''(S)]$, et (2) appliquée avec $m=2$ à $g''$ (avec $\mathbb E[X_1^2]=1$) donne
$$\frac1n\sum_{i=1}^n\mathbb E\bigl[g''(S^{(i)})\bigr]=\frac1n\sum_{i=1}^n\mathbb E\bigl[X_i^2 g''(S^{(i)})\bigr]=\frac{1}{\sqrt n}\sum_{i=1}^n\mathbb E\Bigl[\frac{X_i^2}{\sqrt n}g''(S^{(i)})\Bigr].$$
En combinant les trois égalités, on obtient l'identité
$$\boxed{\mathbb E\bigl[g''(S)-Sg'(S)\bigr]=\frac1n\sum_{i=1}^n\mathbb E\bigl[g''(S)-g''(S^{(i)})\bigr]-\frac{1}{\sqrt n}\sum_{i=1}^n\mathbb E\Bigl[X_i\bigl(g'(S)-g'(S^{(i)})\bigr)-\frac{X_i^2}{\sqrt n}g''(S^{(i)})\Bigr].}\qquad(3)$$

### Q18
#### Solution

Appliquons la formule de Taylor de Q1 à $g''$ (qui est $C^2$ car $g\in C_b^3$), à l'ordre $k=0$, entre $S^{(i)}$ et $S=S^{(i)}+\frac{X_i}{\sqrt n}$ :
$$g''(S)-g''(S^{(i)})=\frac{X_i}{\sqrt n}\int_0^1 g'''\Bigl(S^{(i)}+\theta\frac{X_i}{\sqrt n}\Bigr)d\theta.$$
Appliquons-la ensuite à $g'$, à l'ordre $k=1$ :
$$g'(S)-g'(S^{(i)})=\frac{X_i}{\sqrt n}g''(S^{(i)})+\frac{X_i^2}{n}\int_0^1(1-\theta)g'''\Bigl(S^{(i)}+\theta\frac{X_i}{\sqrt n}\Bigr)d\theta,$$
d'où
$$X_i\bigl(g'(S)-g'(S^{(i)})\bigr)-\frac{X_i^2}{\sqrt n}g''(S^{(i)})=\frac{X_i^3}{n}\int_0^1(1-\theta)g'''\Bigl(S^{(i)}+\theta\frac{X_i}{\sqrt n}\Bigr)d\theta.$$
En injectant ces deux développements dans l'identité (3) de Q17, il vient
$$\boxed{\mathbb E[Lg(S)]=\frac{1}{n^{3/2}}\sum_{i=1}^n\mathbb E\Bigl[X_i\int_0^1 g'''\bigl(S^{(i)}+\theta\tfrac{X_i}{\sqrt n}\bigr)d\theta\Bigr]-\frac{1}{n^{3/2}}\sum_{i=1}^n\mathbb E\Bigl[X_i^3\int_0^1(1-\theta)g'''\bigl(S^{(i)}+\theta\tfrac{X_i}{\sqrt n}\bigr)d\theta\Bigr].}$$

### Q19
#### Solution

Comme $|g'''|\le\|g'''\|_\infty$ et $\int_0^1(1-\theta)d\theta=\frac12$, l'identité de Q18 donne
$$\bigl|\mathbb E[Lg(S)]\bigr|\le\frac{1}{n^{3/2}}\sum_{i=1}^n\mathbb E|X_i|\,\|g'''\|_\infty+\frac{1}{n^{3/2}}\sum_{i=1}^n\mathbb E|X_i|^3\,\frac{\|g'''\|_\infty}{2}.$$
Les $X_i$ ayant même loi que $X_1$, on en déduit
$$\boxed{\bigl|\mathbb E[Lg(S)]\bigr|\le\frac{\|g'''\|_\infty}{\sqrt n}\Bigl(\mathbb E|X_1|+\tfrac12\mathbb E|X_1|^3\Bigr)\le\frac{\|g'''\|_\infty}{\sqrt n}\,\mathbb E\bigl[|X_1|+|X_1|^3\bigr].}$$

### Q20
#### Solution

D'après Q9,
$$(P_tf)'(x)=\frac{e^{-t}}{\sigma_t}\int_{\mathbb R}f(e^{-t}x+\sigma_t y)\,y\,\varphi(y)\,dy.$$
On dérive deux fois par rapport à $x$ sous l'intégrale, ce qui est licite par convergence dominée puisque $f\in C_b^2$ (donc $f'$ et $f''$ sont bornées) :
$$(P_tf)''(x)=\frac{e^{-2t}}{\sigma_t}\int_{\mathbb R}f'(e^{-t}x+\sigma_t y)\,y\,\varphi(y)\,dy$$
et
$$\boxed{(P_tf)^{(3)}(x)=\frac{e^{-3t}}{\sigma_t}\int_{\mathbb R}f''(e^{-t}x+\sigma_t y)\,y\,e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}.}$$
(Ceci est cohérent avec la formule (1) : en dérivant (1) pour $k=2$ et en intégrant par parties comme en Q12.) De plus $\int_{\mathbb R}|y|e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}=\sqrt{\frac{2}{\pi}}$, donc
$$\|(P_tf)^{(3)}\|_\infty\le\frac{e^{-3t}}{\sigma_t}\|f''\|_\infty\sqrt{\frac2\pi}\le\frac{2e^{-3t}}{\sqrt\pi\,\sigma_t}\|f\|_{2,\infty}.$$
$$\boxed{\|(P_tf)^{(3)}\|_\infty\le\frac{2e^{-3t}}{\sqrt\pi\,\sigma_t}\,\|f\|_{2,\infty}.}$$

### Q21
#### Solution

Soit $N\sim\mathcal N(0,1)$. Le théorème 1 appliqué au point $y=S$ (avec $f\in C_b^2\subset C_l^2$) donne, après prise d'espérance :
$$\mathbb E[f(N)]-\mathbb E[f(S)]=\int_0^{+\infty}\mathbb E\bigl[L(P_tf)(S)\bigr]dt,$$
l'échange espérance/intégrale étant justifié par Fubini grâce à la borne ci-dessous. Pour $t>0$, Q20 montre que $g=P_tf$ appartient à $C_b^3$ avec
$$\|g'''\|_\infty\le\frac{2e^{-3t}}{\sqrt\pi\,\sigma_t}\|f\|_{2,\infty}.$$
La question Q19 appliquée à ce $g$ donne alors
$$\bigl|\mathbb E[L(P_tf)(S)]\bigr|\le\frac{1}{\sqrt n}\cdot\frac{2e^{-3t}}{\sqrt\pi\,\sigma_t}\|f\|_{2,\infty}\,\mathbb E\bigl[|X_1|+|X_1|^3\bigr].$$
Cette quantité est intégrable en $t$ sur $]0,+\infty[$ : au voisinage de $0$, $\frac{e^{-3t}}{\sigma_t}\sim\frac{1}{\sqrt{2t}}$ est intégrable, et sur $[0,+\infty[$, Q3 donne exactement
$$\int_0^{+\infty}\frac{e^{-3t}}{\sigma_t}\,dt=\int_0^{+\infty}\frac{e^{-3t}}{\sqrt{1-e^{-2t}}}\,dt=\frac{\pi}{4}.$$
On en déduit
$$\bigl|\mathbb E[f(S)]-\mathbb E[f(N)]\bigr|\le\frac{2}{\sqrt\pi}\cdot\frac{\pi}{4}\cdot\frac{\|f\|_{2,\infty}\,\mathbb E[|X_1|+|X_1|^3]}{\sqrt n}=\frac{\sqrt\pi}{2\sqrt n}\,\|f\|_{2,\infty}\,\mathbb E\bigl[|X_1|+|X_1|^3\bigr].$$
Finalement,
$$\boxed{\sup_{\substack{f\in C_b^2\\ \|f\|_{2,\infty}\le1}}\Bigl|\mathbb E[f(S)]-\int_{\mathbb R}f(y)e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}\Bigr|\le\frac{\sqrt\pi}{2\sqrt n}\,\mathbb E\bigl[|X_1|+|X_1|^3\bigr].}$$
La vitesse de convergence dans le théorème central limite est donc bien de l'ordre de $1/\sqrt n$.

## Bilan

- **Partie I** : changement de variables $t=a+\theta(b-a)$ dans le reste intégral de Taylor (Q1) ; intégrabilité de $x^ne^{-\lambda x^2}$ par domination par $1/x^2$ à l'infini (Q2) ; calcul de $\int_0^{+\infty}\frac{e^{-3t}}{\sqrt{1-e^{-2t}}}dt=\frac{\pi}{4}$ via $\theta=\arcsin(e^{-t})$ (Q3) ; $C_l(\mathbb R)$ est une algèbre de fonctions continues, le quotient de croissance étant borné par 4 (Q4).
- **Partie II** : le semi-groupe d'Ornstein-Uhlenbeck $P_tf(x)=\int_{\mathbb R}f(e^{-t}x+\sigma_t y)\varphi(y)dy$ est bien défini sur $C_l(\mathbb R)$ (Q5), continu en $t$ sur $\mathbb R_+$ avec $\lim_{t\to+\infty}P_tf(x)=\int f\varphi$ (Q6), et $C^1$ en $x$ avec $(P_tf)'(x)=\frac{e^{-t}}{\sigma_t}\int f(e^{-t}x+\sigma_t y)y\varphi(y)dy$ (Q9) ; $C_l(\mathbb R)$ est stable par $P_t$ (Q10).
- **Partie III** : le générateur infinitésimal de $P_t$ est $L:f\mapsto f''-xf'$ ; on a $h_x'(0)=(Lf)(x)$ (Q13), obtenu par dérivation sous l'intégrale en $t$ (Q11), intégration par parties gaussienne (Q12) et théorème de prolongement.
- **Partie IV** : méthode de Stein — identité « leave-one-out » (3) déduite de l'indépendance (Q17), double développement de Taylor (Q18), borne $|\mathbb E[Lg(S)]|\le\frac{\|g'''\|_\infty}{\sqrt n}\mathbb E[|X_1|+|X_1|^3]$ (Q19), régularisation $C_b^3$ par $P_t$ (Q20), puis intégration en $t$ grâce au calcul de Q3, et conclusion en $O(1/\sqrt n)$ (Q21).
- **Méthodes à retenir** : convergence dominée systématique avec domination « polynôme × gaussienne » ; Taylor avec reste intégral sous la forme $\theta\in[0,1]$ ; intégration par parties gaussienne $\int g(\sigma y)y\varphi(y)dy=\sigma\int g'(\sigma y)\varphi(y)dy$ ; théorème de prolongement d'une dérivée en un point ; indépendance leave-one-out $\mathbb E[X_i^m g(S^{(i)})]=\mathbb E[X_i^m]\mathbb E[g(S^{(i)})]$.
- **Pré-requis à revoir** : croissance comparée, formule de Taylor, intégration par parties et changements de variables, théorème de convergence dominée, indépendance mutuelle et théorème des classes monotones, semi-groupes et générateur infinitésimal.
