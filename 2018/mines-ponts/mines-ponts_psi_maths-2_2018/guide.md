# Mines-Ponts PSI — Maths 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts 2018, filière PSI (durée 3 h, calculatrice et tout dispositif électronique interdits). Le sujet, intitulé « Transformation d'Ornstein-Uhlenbeck », comporte **21 questions** en quatre parties. Il propose une preuve complète de la **vitesse de convergence en $O(1/\sqrt n)$ dans le théorème central limite**, en couplant le semi-groupe d'Ornstein-Uhlenbeck (parties II–III) et la méthode de Stein (partie IV) :

- **Partie I — Préliminaires (Q1–Q4)** : la formule de Taylor sous forme de changement de variables $\theta$, l'intégrabilité des $x^n e^{-\lambda x^2}$, un calcul d'intégrale explicite, et la structure d'algèbre de $C_l(\mathbb R)$, espace des fonctions continues à croissance lente ;
- **Partie II — Transformation d'Ornstein-Uhlenbeck (Q5–Q10)** : le semi-groupe $P_t$ à noyau gaussien est bien défini sur $C_l$, continu en $t$, $C^1$ en $x$, et laisse $C_l$ stable ; le lemme de dérivation à l'ordre $k$ (formule (1)) est admis ;
- **Partie III — Générateur infinitésimal (Q11–Q13)** : en dérivant $t\mapsto P_tf(x)$ et en prolongeant en $t=0$, on fait apparaître l'opérateur $Lf=f''-xf'$ ;
- **Partie IV — Théorème central limite (Q14–Q21)** : représentation de Stein admise (théorème 1), identités d'indépendance « leave-one-out » (Q15–Q17), double Taylor (Q18), borne sur $\mathbb E[Lg(S)]$ (Q19), régularisation par $P_t$ (Q20), puis intégration en $t$ grâce à Q3 : la distance entre la loi de $S_n$ et $\mathcal N(0,1)$ est $O(1/\sqrt n)$ (Q21).

**Difficulté et gestion du temps** : 3 h pour 21 questions, dont beaucoup sont courtes (Q1, Q2, Q10, Q14, Q15 sont immédiates une fois le cours su). Les questions charnières à ne pas manquer sont Q9 (dérivée de $P_tf$), Q13 (prolongement en $0$), Q17–Q18 (identités de Stein) et Q21 (conclusion). Les questions d'analyse (Q5–Q9, Q11) demandent toutes le même réflexe : **domination polynôme × gaussienne + convergence dominée**.

**Limite de la source** : l'énoncé a été extrait en texte brut et les radicaux ont disparu de l'extraction ($\sigma_t=\sqrt{1-e^{-2t}}$, $S_n=\frac{1}{\sqrt n}\sum X_i$, racine de Q3). Les lectures retenues sont celles qu'impose la cohérence mathématique ; elles sont signalées dans la revue. Aucune valeur numérique n'est inventée ; il n'y a pas de figure dans l'énoncé.

Notations : $\varphi(y)=\frac{1}{\sqrt{2\pi}}e^{-y^2/2}$ et $\sigma_t=\sqrt{1-e^{-2t}}$ pour $t\ge0$.

## Partie I — Préliminaires

Cette partie rassemble les outils analytiques utilisés ensuite : Taylor « probabiliste », intégrabilité des gaussiennes polynomiales, calcul d'intégrale, et stabilité algébrique de $C_l$. **Rappel de cours** : croissance comparée (l'exponentielle l'emporte sur toute puissance), formule de Taylor avec reste intégral, et pour $u,v\ge0$ et $m\ge1$, $(u+v)^m\le 2^{m-1}(u^m+v^m)$ par convexité.

### Q1
> [!INDICATION]
> Partir de la formule de Taylor avec reste intégral admise, et ne toucher qu'au reste intégral.

> [!INDICATION]
> Dans $\int_a^b (b-t)^k f^{(k+1)}(t)\,dt$, poser $t=a+\theta(b-a)$ ; exprimer $dt$ et $b-t$ en fonction de $\theta$.

#### Solution
La formule de Taylor avec reste intégral s'écrit
$$f(b)=\sum_{j=0}^{k}\frac{f^{(j)}(a)}{j!}(b-a)^j+\frac{1}{k!}\int_a^b (b-t)^k f^{(k+1)}(t)\,dt.$$
Dans le reste intégral, on pose $t=a+\theta(b-a)$, donc $dt=(b-a)\,d\theta$, $b-t=(1-\theta)(b-a)$, et $\theta$ décrit $[0,1]$ quand $t$ décrit $[a,b]$ :
$$\frac{1}{k!}\int_a^b (b-t)^k f^{(k+1)}(t)\,dt=\frac{(b-a)^{k+1}}{k!}\int_0^1 (1-\theta)^k f^{(k+1)}(a+\theta(b-a))\,d\theta.$$
D'où
$$\boxed{f(b)=\sum_{j=0}^{k}\frac{f^{(j)}(a)}{j!}(b-a)^j+\frac{(b-a)^{k+1}}{k!}\int_0^1 (1-\theta)^k f^{(k+1)}(a+\theta(b-a))\,d\theta.}$$

> [!METHODE]
> La forme « $\theta\in[0,1]$ » du reste de Taylor est celle qu'on utilisera en Q18 : elle fait apparaître directement des intégrales sur $[0,1]$, faciles à borner.

### Q2
> [!INDICATION]
> Montrer que $x^{n+2}e^{-\lambda x^2}\to0$ quand $|x|\to+\infty$ : penser croissance comparée.

> [!INDICATION]
> Pour l'intégrabilité : la limite précédente montre que $|g_{n,\lambda}(x)|$ est dominée par $1/x^2$ au voisinage de $\pm\infty$ ; conclure sur les deux bouts de $\mathbb R$.

#### Solution
On a $x^2 g_{n,\lambda}(x)=x^{n+2}e^{-\lambda x^2}$. Par croissance comparée (poser $u=\lambda x^2$, de sorte que $x^{n+2}e^{-\lambda x^2}=\lambda^{-(n+2)/2}u^{(n+2)/2}e^{-u}$ avec $u\to+\infty$ quand $|x|\to+\infty$),
$$\lim_{|x|\to+\infty}x^2 g_{n,\lambda}(x)=0.$$
Il existe donc $A>0$ tel que $|x^2 g_{n,\lambda}(x)|\le 1$ pour $|x|\ge A$, c'est-à-dire $|g_{n,\lambda}(x)|\le \frac{1}{x^2}$, intégrable sur $\{|x|\ge A\}$. Sur $[-A,A]$, $g_{n,\lambda}$ est continue donc intégrable. Ainsi $g_{n,\lambda}$ est intégrable sur $\mathbb R$.

> [!PIEGE]
> Ne pas oublier la continuité sur le segment borné : l'intégrabilité sur $\mathbb R$ vient des deux bouts (domination par $1/x^2$) et du segment central (continuité).

### Q3
> [!INDICATION]
> Avec $\theta=\arcsin(e^{-t})$, exprimer $e^{-t}$, $dt$, $\sqrt{1-e^{-2t}}$ et $e^{-3t}$ en fonction de $\theta$, et changer les bornes.

> [!INDICATION]
> Vérifier que le changement de variables est décroissant ($t=0$ donne $\theta=\pi/2$) et que le résultat se ramène à une intégrale de $\sin^2$ sur $[0,\pi/2]$.

#### Solution
On calcule
$$I=\int_0^{+\infty}\frac{e^{-3t}}{\sqrt{1-e^{-2t}}}\,dt.$$
Posons $\theta=\arcsin(e^{-t})$, c'est-à-dire $e^{-t}=\sin\theta$. Alors $dt=-\frac{\cos\theta}{\sin\theta}\,d\theta$, $\sqrt{1-e^{-2t}}=\cos\theta$ (pour $\theta\in[0,\pi/2]$), $e^{-3t}=\sin^3\theta$, et les bornes deviennent $\theta=\frac{\pi}{2}$ en $t=0$ et $\theta=0$ quand $t\to+\infty$. Par conséquent
$$\frac{e^{-3t}}{\sqrt{1-e^{-2t}}}\,dt=-\sin^2\theta\,d\theta$$
et
$$I=\int_0^{\pi/2}\sin^2\theta\,d\theta=\frac{\pi}{4}.$$
$$\boxed{I=\frac{\pi}{4}}$$

> [!METHODE]
> Cette intégrale réapparaît en Q21 sous la forme $\int_0^{+\infty}\frac{e^{-3t}}{\sigma_t}dt$ : c'est le « coût » d'intégration en $t$ de la régularisation ; retenir que $\int_0^{+\infty}\frac{e^{-3t}}{\sqrt{1-e^{-2t}}}dt=\frac{\pi}{4}$.

### Q4
> [!INDICATION]
> Distinguer $|x|\le1$ et $|x|\ge1$ ; dans le second cas, majorer $1+u^m$ par $2u^m$ (car $u^m\ge1$).

> [!INDICATION]
> Pour le produit de deux fonctions de $C_l$, écrire $(1+|x|^m)(1+|x|^n)=(1+|x|^{m+n})\times$ le quotient borné de la première question.

#### Solution
Soit $u=|x|\ge0$. Si $u\le1$, alors $1+u^m\le2$ et $1+u^n\le2$, donc
$$\frac{(1+u^m)(1+u^n)}{1+u^{m+n}}\le 4.$$
Si $u\ge1$, alors $1+u^m\le 2u^m$ et $1+u^n\le 2u^n$, donc
$$\frac{(1+u^m)(1+u^n)}{1+u^{m+n}}\le\frac{4u^{m+n}}{u^{m+n}}=4.$$
La fonction est donc bornée sur $\mathbb R$ (par 4).

Si $f,g\in C_l(\mathbb R)$, avec $|f(x)|\le A(1+|x|^m)$ et $|g(x)|\le B(1+|x|^n)$, alors
$$|f(x)+g(x)|\le (A+B)\bigl(1+|x|^{\max(m,n)}\bigr)$$
et
$$|\lambda f(x)|\le |\lambda|A(1+|x|^m),$$
de sorte que $C_l(\mathbb R)$ est un sous-espace vectoriel de l'espace des fonctions continues. Pour le produit :
$$|f(x)g(x)|\le AB(1+|x|^m)(1+|x|^n)=AB\bigl(1+|x|^{m+n}\bigr)\frac{(1+|x|^m)(1+|x|^n)}{1+|x|^{m+n}}\le 4AB\bigl(1+|x|^{m+n}\bigr),$$
donc $fg\in C_l(\mathbb R)$ : $C_l(\mathbb R)$ est stable par produit. Enfin, si $P(x)=\sum_{j=0}^{d}a_jx^j$,
$$|P(x)|\le \sum_{j=0}^{d}|a_j|\,|x|^j\le\Bigl(\sum_{j=0}^{d}|a_j|\Bigr)(1+|x|^d),$$
donc $P\in C_l(\mathbb R)$.

> [!METHODE]
> Pour montrer qu'un produit reste à croissance lente, toujours passer par le quotient $\frac{(1+|x|^m)(1+|x|^n)}{1+|x|^{m+n}}$, borné : c'est exactement le rôle de la première question.

#### Compléments de cours — Partie I

**Croissance comparée.** Pour tout entier $p$ et tout $\lambda>0$, $x^p e^{-\lambda x^2}\to0$ quand $|x|\to+\infty$ ; conséquence : il existe $A$ tel que $|x|^p e^{-\lambda x^2}\le 1/x^2$ pour $|x|\ge A$, d'où l'intégrabilité de toute fonction « polynôme × gaussienne » (Q2, utilisée constamment en Q5–Q11).

**Taylor à reste intégral, forme $\theta$.** Pour $f\in C^{k+1}([a,b])$ :
$$f(b)=\sum_{j=0}^{k}\frac{f^{(j)}(a)}{j!}(b-a)^j+\frac{(b-a)^{k+1}}{k!}\int_0^1(1-\theta)^k f^{(k+1)}(a+\theta(b-a))\,d\theta,$$
forme obtenue par $t=a+\theta(b-a)$ (Q1). Aux ordres $k=0$ et $k=1$, elle donne les deux ingrédients de Q18.

**Fonctions à croissance lente.** $C_l(\mathbb R)$ est l'algèbre des fonctions continues $f$ telles que $|f(x)|\le A(1+|x|^m)$ : stable par combinaisons linéaires, par produit (Q4), et contenant les polynômes. Toute $f\in C_b^k$ (bornée ainsi que ses dérivées) est dans $C_l^k$.

## Partie II — Transformation d'Ornstein-Uhlenbeck

Cette partie définit le semi-groupe $P_t$ et établit ses premières propriétés de régularité. **Rappel de cours** : théorème de convergence dominée (DCT) ; pour $t\mapsto P_tf(x)$, la domination uniforme en $t$ vient de l'inégalité $|e^{-t}x+\sigma_t y|\le|x|+|y|$ (à prouver, Q6). Pour la dérivabilité en $x$ (Q9), on dérive le noyau gaussien déplacé de Q7 et on utilise l'inégalité des accroissements finis majorée en Q8.

### Q5
> [!INDICATION]
> Majorer $|f(e^{-t}x+\sigma_t y)|$ à l'aide de la croissance lente de $f$ et de $|e^{-t}x+\sigma_t y|\le|x|+|y|$ (justifier cette inégalité : $e^{-t}\le1$, $\sigma_t\le1$).

> [!INDICATION]
> Conclure par comparaison avec $(1+|y|^m)e^{-y^2/2}$, intégrable d'après Q2.

#### Solution
Pour $t=0$, $\sigma_0=0$ et la fonction est $y\mapsto f(x)\varphi(y)$, intégrable. Soit $t>0$. Comme $e^{-t}\le1$ et $\sigma_t\le1$,
$$|e^{-t}x+\sigma_t y|\le e^{-t}|x|+\sigma_t|y|\le |x|+|y|.$$
Soit $|f(u)|\le A(1+|u|^m)$. Pour $m\ge1$, par convexité, $(|x|+|y|)^m\le 2^{m-1}(|x|^m+|y|^m)$ (le cas $m=0$ est immédiat), donc
$$|f(e^{-t}x+\sigma_t y)|\le A\bigl(1+2^{m-1}(|x|^m+|y|^m)\bigr).$$
Ainsi
$$\Bigl|\frac{1}{\sqrt{2\pi}}f(e^{-t}x+\sigma_t y)e^{-y^2/2}\Bigr|\le \frac{A}{\sqrt{2\pi}}\bigl(1+2^{m-1}|x|^m+2^{m-1}|y|^m\bigr)e^{-y^2/2},$$
membre de droite intégrable d'après Q2 ($e^{-y^2/2}$ intégrable, et $|y|^m e^{-y^2/2}=g_{m,1/2}(y)$ intégrable). Par comparaison, $y\mapsto\frac{1}{\sqrt{2\pi}}f(e^{-t}x+\sigma_t y)e^{-y^2/2}$ est intégrable sur $\mathbb R$.

### Q6
> [!INDICATION]
> Prouver d'abord l'inégalité $|e^{-t}x+\sigma_t y|\le|x|+|y|$, qui fournit une domination uniforme en $t$ : $|f(e^{-t}x+\sigma_t y)|\le A_m(1+|y|^m)$.

> [!INDICATION]
> Continuité en $t_0>0$ et limite en $+\infty$ : convergence dominée. Continuité en $0$ : écrire $P_tf(x)-f(x)=\int[f(e^{-t}x+\sigma_t y)-f(x)]\varphi(y)dy$ (penser à $\int\varphi=1$) et conclure par DCT.

#### Solution
**Inégalité auxiliaire.** Pour tout $t\ge0$, $e^{-t}\le1$ et $\sigma_t=\sqrt{1-e^{-2t}}\le1$, donc
$$\bigl|e^{-t}x+\sigma_t y\bigr|\le |x|+|y|.$$
Soit $|f(u)|\le A(1+|u|^m)$. Alors pour tout $t\ge0$,
$$|f(e^{-t}x+\sigma_t y)|\le A\bigl(1+(|x|+|y|)^m\bigr)\le A_m(1+|y|^m),$$
et $A_m(1+|y|^m)\varphi(y)$ est intégrable d'après Q2.

**Continuité en $t_0>0$.** Quand $t\to t_0$, $e^{-t}x+\sigma_t y\to e^{-t_0}x+\sigma_{t_0}y$ pour tout $y$ ; par continuité de $f$ et DCT, $P_tf(x)\to P_{t_0}f(x)$.

**Continuité en $0$.** Comme $\int_{\mathbb R}\varphi=1$,
$$P_tf(x)-f(x)=\int_{\mathbb R}\bigl[f(e^{-t}x+\sigma_t y)-f(x)\bigr]\varphi(y)\,dy.$$
L'intégrande tend simplement vers $0$ (continuité de $f$ en $x$) et est dominé par $(A_m(1+|y|^m)+|f(x)|)\varphi(y)$ ; DCT donne $P_tf(x)\to f(x)=P_0f(x)$.

**Limite en $+\infty$.** $e^{-t}x\to0$, $\sigma_t\to1$, donc $e^{-t}x+\sigma_t y\to y$ ; DCT donne
$$\lim_{t\to+\infty}P_tf(x)=\int_{\mathbb R}f(y)\varphi(y)\,dy=\int_{\mathbb R}\frac{1}{\sqrt{2\pi}}f(y)e^{-y^2/2}\,dy.$$

> [!METHODE]
> Dès qu'on a une famille d'intégrales dépendant d'un paramètre, poser la domination uniforme en ce paramètre AVANT d'appliquer le DCT : ici c'est l'inégalité $|e^{-t}x+\sigma_t y|\le|x|+|y|$ qui joue ce rôle.

### Q7
> [!INDICATION]
> Partir de la définition de $P_tf(x+h)$ et choisir le changement de variables en $y$ qui fait disparaître le terme en $h$ dans l'argument de $f$.

> [!INDICATION]
> Le nouveau centre du noyau gaussien est $\frac{e^{-t}h}{\sigma_t}$ : poser $y'=y+\frac{e^{-t}h}{\sigma_t}$.

#### Solution
Par définition,
$$P_tf(x+h)=\int_{\mathbb R}f(e^{-t}x+e^{-t}h+\sigma_t y)e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}.$$
On pose $y'=y+\frac{e^{-t}h}{\sigma_t}$ (donc $y=y'-\frac{e^{-t}h}{\sigma_t}$, $dy=dy'$), de sorte que
$$e^{-t}x+e^{-t}h+\sigma_t y=e^{-t}x+\sigma_t y'$$
et
$$-\frac{y^2}{2}=-\frac12\Bigl(y'-\frac{e^{-t}h}{\sigma_t}\Bigr)^2.$$
En renommant $y'$ en $y$ :
$$\boxed{P_tf(x+h)=\int_{\mathbb R}f(e^{-t}x+\sigma_t y)\exp\Bigl(-\frac12\bigl(y-\tfrac{e^{-t}h}{\sigma_t}\bigr)^2\Bigr)\frac{dy}{\sqrt{2\pi}}.}$$

> [!PIEGE]
> Ne pas confondre le $h$ de la variable d'espace et le pas de dérivation : en Q9, on dérivera cette formule par rapport à $h$ en $h=0$, avec $\lambda=\frac{e^{-t}}{\sigma_t}$ fixé.

### Q8
> [!INDICATION]
> Calculer $\hat g_y'(h)$ explicitement, puis poser $v=y-\lambda h$ et majorer $|v|e^{-v^2/2}$.

> [!INDICATION]
> Distinguer $|y|\le1$ (où l'on majore simplement $e^{-v^2/2}\le1$) et $|y|>1$ (où $|v|\ge|y|-1$, et l'on écrit $|v|e^{-v^2/2}=\frac{|v|}{|y|+1}(|y|+1)e^{-v^2/2}$).

#### Solution
On a $\hat g_y(h)=\exp\bigl(-\frac12(y-\lambda h)^2\bigr)$, donc
$$\hat g_y'(h)=\lambda(y-\lambda h)\exp\Bigl(-\frac12(y-\lambda h)^2\Bigr).$$
Posons $v=y-\lambda h$. Pour $h\in[-1/\lambda,1/\lambda]$, $|v|\le |y|+\lambda|h|\le |y|+1$.

Si $|y|\le1$ : comme $e^{-v^2/2}\le1$,
$$|\hat g_y'(h)|=\lambda|v|e^{-v^2/2}\le\lambda|v|\le\lambda(|y|+1).$$

Si $|y|>1$ : on a $|v|\ge |y|-1>0$ et $|v|\le |y|+1$, donc $\frac{|v|}{|y|+1}\le1$ et $e^{-v^2/2}\le e^{-(|y|-1)^2/2}$, d'où
$$|v|e^{-v^2/2}=\frac{|v|}{|y|+1}\cdot(|y|+1)e^{-v^2/2}\le(|y|+1)e^{-(|y|-1)^2/2},$$
et
$$|\hat g_y'(h)|\le\lambda(|y|+1)\exp\Bigl(-\frac12(|y|-1)^2\Bigr).$$

> [!METHODE]
> Cette question fournit la domination uniforme en $h$ qui permet de dériver sous l'intégrale en Q9 : c'est le schéma « accroissements finis + Q8 + DCT ».

### Q9
> [!INDICATION]
> Écrire le taux d'accroissement avec la formule de Q7, identifier $\hat g_y$, et appliquer l'inégalité des accroissements finis.

> [!INDICATION]
> La domination vient de Q8 : $|\frac{\hat g_y(h)-\hat g_y(0)}{h}|\le C_y$ avec $C_y$ à décroissance gaussienne en $y$ ; passer à la limite sous l'intégrale (DCT) donne $\hat g_y'(0)=\frac{e^{-t}}{\sigma_t}ye^{-y^2/2}$.

#### Solution
D'après Q7, avec $\lambda=\frac{e^{-t}}{\sigma_t}$ (fixé car $t>0$) :
$$P_tf(x+h)=\int_{\mathbb R}f(e^{-t}x+\sigma_t y)\,\hat g_y(h)\,\frac{dy}{\sqrt{2\pi}},$$
donc
$$\frac{P_tf(x+h)-P_tf(x)}{h}=\int_{\mathbb R}f(e^{-t}x+\sigma_t y)\,\frac{\hat g_y(h)-\hat g_y(0)}{h}\,\frac{dy}{\sqrt{2\pi}}.$$
Pour $|h|\le1/\lambda$, l'inégalité des accroissements finis et Q8 donnent
$$\Bigl|\frac{\hat g_y(h)-\hat g_y(0)}{h}\Bigr|\le C_y,$$
où $C_y=\lambda(|y|+1)$ si $|y|\le1$ et $C_y=\lambda(|y|+1)e^{-(|y|-1)^2/2}$ si $|y|>1$. Comme $|f(e^{-t}x+\sigma_t y)|\le A_m(1+|y|^m)$ et que $(1+|y|^m)C_y$ est intégrable (décroissance gaussienne, Q2), le DCT s'applique quand $h\to0$. Or $\frac{\hat g_y(h)-\hat g_y(0)}{h}\to\hat g_y'(0)=\lambda y e^{-y^2/2}$, donc
$$\lim_{h\to0}\frac{P_tf(x+h)-P_tf(x)}{h}=\frac{e^{-t}}{\sigma_t}\int_{\mathbb R}f(e^{-t}x+\sigma_t y)\,y\,e^{-y^2/2}\frac{dy}{\sqrt{2\pi}},$$
soit
$$\boxed{(P_tf)'(x)=\frac{e^{-t}}{\sigma_t}\int_{\mathbb R}f(e^{-t}x+\sigma_t y)\,y\,e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}.}$$
La continuité de $(P_tf)'$ se montre par le même DCT en faisant varier $x$ dans un segment (domination par $A_m(1+|y|^m)|y|e^{-y^2/2}$). Donc $P_tf\in C^1(\mathbb R)$.

> [!METHODE]
> Pour dériver une intégrale à paramètre, la recette est : (1) exprimer le taux d'accroissement, (2) dominer la différence de noyaux par la dérivée du noyau (accroissements finis), (3) conclure par DCT. C'est exactement Q8 → Q9.

### Q10
> [!INDICATION]
> Pour l'inégalité : $|a+b|\le2\max(|a|,|b|)$ suffit (même $m=0$ marche).

> [!INDICATION]
> Pour $P_tf\in C_l$ : majorer $|P_tf(x)|$ par $\int|f(e^{-t}x+\sigma_t y)|\varphi(y)dy$, appliquer l'inégalité à $|e^{-t}x+\sigma_t y|^m$, et utiliser Q2 pour $\int|y|^m\varphi$.

#### Solution
Pour $m=0$, l'inégalité est immédiate ($1\le2$). Pour $m\ge1$, comme $|a+b|\le2\max(|a|,|b|)$,
$$|a+b|^m\le 2^m\max(|a|^m,|b|^m)\le 2^m(|a|^m+|b|^m).$$
Soit $f\in C_l(\mathbb R)$, $|f(u)|\le A(1+|u|^m)$. Alors
$$|P_tf(x)|\le A\int_{\mathbb R}\bigl(1+|e^{-t}x+\sigma_t y|^m\bigr)\varphi(y)\,dy.$$
D'après l'inégalité précédente,
$$|e^{-t}x+\sigma_t y|^m\le 2^m\bigl(e^{-tm}|x|^m+\sigma_t^m|y|^m\bigr).$$
Avec $M_m=\int_{\mathbb R}|y|^m\varphi(y)\,dy<+\infty$ (Q2) et $e^{-tm}\le1$,
$$|P_tf(x)|\le A\bigl(1+2^me^{-tm}|x|^m+2^m\sigma_t^mM_m\bigr)\le A'(1+|x|^m),$$
où $A'=A(1+2^m\sigma_t^mM_m)$. Donc $x\mapsto P_tf(x)$ est à croissance lente ; continue, elle appartient à $C_l(\mathbb R)$.

> [!PIEGE]
> Ne pas oublier que la domination doit être uniforme en $x$ sur les bornés : c'est pourquoi on majore $e^{-tm}$ par 1 (et non par sa valeur en $t$).

#### Compléments de cours — Partie II

**Semi-groupe d'Ornstein-Uhlenbeck.** Pour $t>0$, $P_tf(x)=\int_{\mathbb R}f(e^{-t}x+\sigma_t y)\varphi(y)dy$ avec $\sigma_t=\sqrt{1-e^{-2t}}$ ; c'est l'espérance de $f(e^{-t}x+\sigma_t Z)$ pour $Z\sim\mathcal N(0,1)$. Propriétés établies : $P_0f=f$ ; $t\mapsto P_tf(x)$ continue sur $\mathbb R_+$ et $\lim_{t\to+\infty}P_tf(x)=\int f\varphi$ (Q6) ; $P_tf\in C^1$ et $(P_tf)'(x)=\frac{e^{-t}}{\sigma_t}\int f(e^{-t}x+\sigma_t y)y\varphi(y)dy$ (Q9) ; $P_t$ laisse $C_l$ stable (Q10). Le lemme admis (1) généralise : pour $f\in C_l^k$, $(P_tf)^{(k)}(x)=e^{-kt}\int f^{(k)}(e^{-t}x+\sigma_t y)\varphi(y)dy$.

**Deux formules équivalentes pour la dérivée.** Q9 donne $(P_tf)'$ avec $f$ et un facteur $y$ ; le lemme (1) avec $k=1$ donne $(P_tf)'=e^{-t}\int f'(\ldots)\varphi$. Elles coïncident par l'intégration par parties de Q12.

## Partie III — Générateur infinitésimal

Ici $f\in C_l^2(\mathbb R)$ et $x$ sont fixés. **Rappel de cours** : dérivation sous le signe somme (domination locale en $t$ sur $[a,b]\subset]0,+\infty[$, où $\frac{e^{-2t}}{\sigma_t}$ est borné) ; intégration par parties ; théorème de prolongement d'une dérivée en un point par les accroissements finis.

### Q11
> [!INDICATION]
> Dériver $f(e^{-t}x+\sigma_t y)$ par rapport à $t$ sous l'intégrale ; calculer $\sigma_t'=\frac{e^{-2t}}{\sigma_t}$.

> [!INDICATION]
> Justifier la dérivation sous le signe somme sur $]0,+\infty[$ par une domination sur chaque segment $[a,b]$ ; reconnaître $P_tf'$ dans le premier terme.

#### Solution
Pour $t>0$,
$$\frac{\partial}{\partial t}\Bigl[f(e^{-t}x+\sigma_t y)\Bigr]=f'(e^{-t}x+\sigma_t y)\Bigl(-e^{-t}x+\frac{e^{-2t}}{\sigma_t}y\Bigr).$$
Pour $t\in[a,b]\subset]0,+\infty[$, comme $f'\in C_l$ (dire $|f'(u)|\le B(1+|u|^m)$),
$$\Bigl|f'(e^{-t}x+\sigma_t y)\Bigl(-e^{-t}x+\frac{e^{-2t}}{\sigma_t}y\Bigr)\Bigr|\le B_m(1+|y|^m)\bigl(|x|+\tfrac{e^{-2a}}{\sigma_a}|y|\bigr),$$
intégrable contre $\varphi(y)dy$ (Q2). La dérivation sous le signe somme est donc licite sur $]0,+\infty[$ :
$$h_x'(t)=\int_{\mathbb R}f'(e^{-t}x+\sigma_t y)\Bigl(-e^{-t}x+\frac{e^{-2t}}{\sigma_t}y\Bigr)\varphi(y)\,dy.$$
En séparant et en reconnaissant $P_tf'$, pour tout $t_0>0$ :
$$\boxed{h_x'(t_0)=-e^{-t_0}x\,(P_{t_0}f')(x)+\frac{e^{-2t_0}}{\sigma_{t_0}}\int_{\mathbb R}f'(e^{-t_0}x+\sigma_{t_0}y)\,y\,e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}.}$$
La continuité de $h_x'$ vient du même argument de domination. Donc $h_x\in C^1(]0,+\infty[)$.

> [!PIEGE]
> Attention à la dérivée de $\sigma_t=\sqrt{1-e^{-2t}}$ : $\sigma_t'=\frac{e^{-2t}}{\sigma_t}$, qui explose en $t=0$ — c'est pourquoi on ne travaille que sur $]0,+\infty[$ ici, et le prolongement en $0$ est l'objet de Q13.

### Q12
> [!INDICATION]
> Reconnaître une dérivée : $y e^{-y^2/2}=-\frac{d}{dy}e^{-y^2/2}$, puis intégrer par parties.

> [!INDICATION]
> Justifier la disparition des termes de bord par la croissance lente de $g$ contre la gaussienne.

#### Solution
Comme $\frac{d}{dy}e^{-y^2/2}=-y\,e^{-y^2/2}$, l'intégration par parties donne
$$\int_{\mathbb R}g(\sigma_{t_0}y)\,y\,e^{-y^2/2}\,dy=-\int_{\mathbb R}g(\sigma_{t_0}y)\frac{d}{dy}\Bigl(e^{-y^2/2}\Bigr)dy=\sigma_{t_0}\int_{\mathbb R}g'(\sigma_{t_0}y)e^{-y^2/2}\,dy,$$
les termes de bord étant nuls car $|g(\sigma_{t_0}y)e^{-y^2/2}|\le B(1+(\sigma_{t_0}|y|)^m)e^{-y^2/2}\to0$ quand $|y|\to\infty$. D'où
$$\boxed{\int_{\mathbb R}g(\sigma_{t_0}y)\,y\,e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}=\sigma_{t_0}\int_{\mathbb R}g'(\sigma_{t_0}y)\,e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}.}$$

> [!METHODE]
> C'est l'« intégration par parties gaussienne » : $\int g(\sigma y)y\varphi(y)dy=\sigma\int g'(\sigma y)\varphi(y)dy$. Elle sert à échanger $f$ contre $f'$ (ou $f'$ contre $f''$) sous le noyau, et elle fait le lien entre la formule de Q9 et le lemme (1).

### Q13
> [!INDICATION]
> Appliquer Q12 à $g(u)=f'(e^{-t_0}x+u)$ pour transformer le second terme de Q11 en $e^{-2t_0}(P_{t_0}f'')(x)$.

> [!INDICATION]
> Faire tendre $t_0\to0^+$ : utiliser la continuité en $0$ de Q6 pour $f'$ et $f''$, puis conclure par le théorème de prolongement.

#### Solution
Appliquons Q12 à $g(u)=f'(e^{-t_0}x+u)\in C_l^1$ : alors $g'(u)=f''(e^{-t_0}x+u)$ et
$$\int_{\mathbb R}f'(e^{-t_0}x+\sigma_{t_0}y)\,y\,\varphi(y)\,dy=\sigma_{t_0}\int_{\mathbb R}f''(e^{-t_0}x+\sigma_{t_0}y)\varphi(y)\,dy=\sigma_{t_0}(P_{t_0}f'')(x).$$
La formule de Q11 devient
$$h_x'(t_0)=-e^{-t_0}x\,(P_{t_0}f')(x)+e^{-2t_0}(P_{t_0}f'')(x).$$
Quand $t_0\to0^+$ : $e^{-t_0}\to1$, $e^{-2t_0}\to1$, et par continuité en $0$ (Q6) appliquée à $f'$ et $f''$ (qui sont dans $C_l$), $P_{t_0}f'(x)\to f'(x)$ et $P_{t_0}f''(x)\to f''(x)$. Donc
$$\lim_{t_0\to0^+}h_x'(t_0)=f''(x)-xf'(x).$$
Par le théorème de prolongement (accroissements finis : $\frac{h_x(t)-h_x(0)}{t}=h_x'(\xi_t)$ avec $\xi_t\in]0,t[$), $h_x$ est $C^1$ sur $\mathbb R_+$ et
$$\boxed{h_x'(0)=f''(x)-xf'(x)=(Lf)(x).}$$

> [!METHODE]
> Le générateur infinitésimal $L$ de $P_t$ s'obtient toujours ainsi : dériver en $t>0$, faire $t\to0^+$, prolonger. Ici $Lf=f''-xf'$, exactement l'opérateur de la méthode de Stein en partie IV.

#### Compléments de cours — Partie III

**Dérivation sous le signe somme.** Si $t\mapsto F(t,y)$ est dérivable en $t$ et si $|\partial_t F(t,y)|\le G(y)$ intégrable localement uniforme en $t$, alors $t\mapsto\int F(t,y)dy$ est dérivable et on dérive sous l'intégrale. Ici la domination sur $[a,b]\subset]0,+\infty[$ utilise $|\frac{e^{-2t}}{\sigma_t}|\le\frac{e^{-2a}}{\sigma_a}$.

**Prolongement d'une dérivée.** Si $u$ est continue sur $[0,+\infty[$, $C^1$ sur $]0,+\infty[$, et si $u'(t)\to\ell$ quand $t\to0^+$, alors $u'(0)=\ell$ et $u\in C^1([0,+\infty[)$. C'est le théorème utilisé en Q13.

## Partie IV — Théorème central limite

Cette partie prouve le TCL avec vitesse : on introduit $S=\frac{1}{\sqrt n}\sum_{i=1}^n X_i$ (avec $\mathbb E[X_1]=0$, $\mathbb E[X_1^2]=1$) et $S^{(i)}=S-\frac{X_i}{\sqrt n}$. **Rappel de cours** : indépendance mutuelle (définition par les boréliens produit), indépendance de $X_i$ et de $S^{(i)}$ (théorème des classes monotones), et pour $U,V$ indépendantes, $\mathbb E[\phi(U)\psi(V)]=\mathbb E[\phi(U)]\mathbb E[\psi(V)]$. Le théorème 1 (représentation de Stein) est admis : $\int f\varphi-f(y)=\int_0^{+\infty}L(P_tf)(y)dt$.

### Q14
> [!INDICATION]
> Découper selon $\{|X_1|\le1\}$ et $\{|X_1|>1\}$ ; sur le second, $|X_1|\le|X_1|^3$ et $X_1^2\le|X_1|^3$.

#### Solution
D'une part,
$$\mathbb E[|X_1|]=\mathbb E\bigl[|X_1|\mathbf 1_{\{|X_1|\le1\}}\bigr]+\mathbb E\bigl[|X_1|\mathbf 1_{\{|X_1|>1\}}\bigr]\le 1+\mathbb E[|X_1|^3]<+\infty.$$
D'autre part,
$$\mathbb E[X_1^2]=\mathbb E\bigl[X_1^2\mathbf 1_{\{|X_1|\le1\}}\bigr]+\mathbb E\bigl[X_1^2\mathbf 1_{\{|X_1|>1\}}\bigr]\le 1+\mathbb E[|X_1|^3]<+\infty.$$
Donc $X_1$ et $X_1^2$ ont une espérance finie.

### Q15
> [!INDICATION]
> Rappeler la définition de l'indépendance mutuelle par les probabilités sur les pavés boréliens.

> [!INDICATION]
> Pour passer de $X_1$ et $(X_2,\dots,X_n)$, commencer par les rectangles $B_2\times\cdots\times B_n$, puis étendre à tout borélien de $\mathbb R^{n-1}$ par le théorème des classes monotones.

#### Solution
**Définition.** $X_1,\dots,X_n$ sont mutuellement indépendantes si pour tous boréliens $B_1,\dots,B_n$ de $\mathbb R$,
$$\mathbb P(X_1\in B_1,\dots,X_n\in B_n)=\prod_{i=1}^n\mathbb P(X_i\in B_i).$$
Pour un rectangle $B_2\times\cdots\times B_n$,
$$\mathbb P\bigl(X_1\in B_1,(X_2,\dots,X_n)\in B_2\times\cdots\times B_n\bigr)=\prod_{i=1}^n\mathbb P(X_i\in B_i)=\mathbb P(X_1\in B_1)\,\mathbb P\bigl((X_2,\dots,X_n)\in B_2\times\cdots\times B_n\bigr).$$
Les rectangles engendrent la tribu borélienne de $\mathbb R^{n-1}$ ; par unicité des mesures (classes monotones), l'égalité vaut pour tout borélien $B$ de $\mathbb R^{n-1}$. Donc $X_1$ et $(X_2,\dots,X_n)$ sont indépendantes.

### Q16
> [!INDICATION]
> $S^{(i)}$ est fonction de $(X_j)_{j\ne i}$ uniquement, donc indépendante de $X_i$ (Q15).

> [!INDICATION]
> Utiliser la propriété caractéristique de l'indépendance : $\mathbb E[\phi(U)\psi(V)]=\mathbb E[\phi(U)]\mathbb E[\psi(V)]$ pour $U,V$ indépendantes, avec $\phi(x)=x^m$ et $\psi=g$.

#### Solution
$S^{(i)}=\frac{1}{\sqrt n}\sum_{j\ne i}X_j$ est $\sigma(X_j,j\ne i)$-mesurable, donc indépendante de $X_i$. Pour $U,V$ indépendantes et $\phi,\psi$ mesurables bornées, $\mathbb E[\phi(U)\psi(V)]=\mathbb E[\phi(U)]\mathbb E[\psi(V)]$. Avec $U=X_i$, $V=S^{(i)}$, $\phi(x)=x^m$, $\psi=g$ :
$$\boxed{\mathbb E\bigl[X_i^m g(S^{(i)})\bigr]=\mathbb E[X_i^m]\,\mathbb E\bigl[g(S^{(i)})\bigr].}\qquad(2)$$

> [!METHODE]
> (2) est l'identité « leave-one-out » : elle permet de remplacer $g(S)$ par $g(S^{(i)})$ au prix d'un facteur $X_i^m$, ce qui est le ressort de Q17.

### Q17
> [!INDICATION]
> Écrire $\mathbb E[Sg'(S)]=\frac{1}{\sqrt n}\sum_i\mathbb E[X_i g'(S)]$, puis utiliser (2) avec $m=1$ et $\mathbb E[X_1]=0$ pour remplacer $g'(S)$ par $g'(S)-g'(S^{(i)})$.

> [!INDICATION]
> Traiter $\mathbb E[g''(S)]=\frac1n\sum_i\mathbb E[g''(S)]$ en faisant apparaître $g''(S^{(i)})$ et en utilisant (2) avec $m=2$ ($\mathbb E[X_1^2]=1$) pour écrire $\mathbb E[g''(S^{(i)})]=\mathbb E[X_i^2 g''(S^{(i)})]$.

#### Solution
D'après (2) avec $m=1$ appliquée à $g'$ et $\mathbb E[X_1]=0$ : $\mathbb E[X_i g'(S^{(i)})]=0$, donc
$$\mathbb E[X_i g'(S)]=\mathbb E\bigl[X_i(g'(S)-g'(S^{(i)}))\bigr].$$
En sommant et divisant par $\sqrt n$ :
$$\mathbb E[S g'(S)]=\frac{1}{\sqrt n}\sum_{i=1}^n\mathbb E\bigl[X_i(g'(S)-g'(S^{(i)}))\bigr].$$
D'autre part $\mathbb E[g''(S)]=\frac1n\sum_i\mathbb E[g''(S)]$ et, par (2) avec $m=2$ appliquée à $g''$ et $\mathbb E[X_1^2]=1$,
$$\frac1n\sum_{i=1}^n\mathbb E[g''(S^{(i)})]=\frac1n\sum_{i=1}^n\mathbb E[X_i^2 g''(S^{(i)})]=\frac{1}{\sqrt n}\sum_{i=1}^n\mathbb E\Bigl[\frac{X_i^2}{\sqrt n}g''(S^{(i)})\Bigr].$$
En combinant :
$$\boxed{\mathbb E[g''(S)-Sg'(S)]=\frac1n\sum_{i=1}^n\mathbb E[g''(S)-g''(S^{(i)})]-\frac{1}{\sqrt n}\sum_{i=1}^n\mathbb E\Bigl[X_i(g'(S)-g'(S^{(i)}))-\frac{X_i^2}{\sqrt n}g''(S^{(i)})\Bigr].}\qquad(3)$$

> [!PIEGE]
> Le membre de gauche est $\mathbb E[Lg(S)]$ avec $Lg=g''-xg'$ : ne pas confondre $g(S)$ et $g'(S)$ dans le terme $Sg'(S)$.

### Q18
> [!INDICATION]
> Appliquer la formule de Taylor de Q1 à l'ordre $k=0$ à $g''$ entre $S^{(i)}$ et $S=S^{(i)}+\frac{X_i}{\sqrt n}$.

> [!INDICATION]
> L'appliquer à l'ordre $k=1$ à $g'$ ; le terme en $g''(S^{(i)})$ se combine alors exactement avec celui de (3), et il ne reste que des intégrales de $g'''$.

#### Solution
Taylor (Q1, $k=0$) sur $g''$ entre $S^{(i)}$ et $S$ :
$$g''(S)-g''(S^{(i)})=\frac{X_i}{\sqrt n}\int_0^1 g'''\Bigl(S^{(i)}+\theta\frac{X_i}{\sqrt n}\Bigr)d\theta.$$
Taylor (Q1, $k=1$) sur $g'$ :
$$g'(S)-g'(S^{(i)})=\frac{X_i}{\sqrt n}g''(S^{(i)})+\frac{X_i^2}{n}\int_0^1(1-\theta)g'''\Bigl(S^{(i)}+\theta\frac{X_i}{\sqrt n}\Bigr)d\theta,$$
d'où
$$X_i(g'(S)-g'(S^{(i)}))-\frac{X_i^2}{\sqrt n}g''(S^{(i)})=\frac{X_i^3}{n}\int_0^1(1-\theta)g'''\Bigl(S^{(i)}+\theta\frac{X_i}{\sqrt n}\Bigr)d\theta.$$
En injectant dans (3) :
$$\boxed{\mathbb E[Lg(S)]=\frac{1}{n^{3/2}}\sum_{i=1}^n\mathbb E\Bigl[X_i\int_0^1 g'''(S^{(i)}+\theta\tfrac{X_i}{\sqrt n})d\theta\Bigr]-\frac{1}{n^{3/2}}\sum_{i=1}^n\mathbb E\Bigl[X_i^3\int_0^1(1-\theta)g'''(S^{(i)}+\theta\tfrac{X_i}{\sqrt n})d\theta\Bigr].}$$

> [!METHODE]
> Toute l'erreur est concentrée dans des restes de Taylor d'ordre 3 : c'est le principe de la méthode de Stein avec test $C^3$. Remarquer les puissances $X_i$ et $X_i^3$, qui produiront en Q19 les moments $\mathbb E|X_1|$ et $\mathbb E|X_1|^3$.

### Q19
> [!INDICATION]
> Majorer chaque intégrale de Q18 par $\|g'''\|_\infty$ (et $\frac12\|g'''\|_\infty$ pour le second) ; sommer les $n$ termes identiques en loi.

#### Solution
Comme $|g'''|\le\|g'''\|_\infty$ et $\int_0^1(1-\theta)d\theta=\frac12$, Q18 donne
$$\bigl|\mathbb E[Lg(S)]\bigr|\le\frac{1}{n^{3/2}}\sum_{i=1}^n\mathbb E|X_i|\,\|g'''\|_\infty+\frac{1}{n^{3/2}}\sum_{i=1}^n\mathbb E|X_i|^3\,\frac{\|g'''\|_\infty}{2}.$$
Les $X_i$ ayant même loi que $X_1$ :
$$\boxed{\bigl|\mathbb E[Lg(S)]\bigr|\le\frac{\|g'''\|_\infty}{\sqrt n}\Bigl(\mathbb E|X_1|+\tfrac12\mathbb E|X_1|^3\Bigr)\le\frac{\|g'''\|_\infty}{\sqrt n}\,\mathbb E[|X_1|+|X_1|^3].}$$

### Q20
> [!INDICATION]
> Dériver deux fois en $x$ la formule de Q9 pour $(P_tf)'$ (DCT, $f\in C_b^2$) : chaque dérivation apporte un facteur $e^{-t}$ et remplace $f$ par $f'$, puis $f''$.

> [!INDICATION]
> Pour la norme : utiliser $\int_{\mathbb R}|y|e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}=\sqrt{2/\pi}$ et conclure avec $\|f\|_{2,\infty}$.

#### Solution
D'après Q9,
$$(P_tf)'(x)=\frac{e^{-t}}{\sigma_t}\int_{\mathbb R}f(e^{-t}x+\sigma_t y)\,y\,\varphi(y)\,dy.$$
On dérive deux fois en $x$ sous l'intégrale (licite par DCT car $f',f''$ sont bornées) :
$$(P_tf)''(x)=\frac{e^{-2t}}{\sigma_t}\int_{\mathbb R}f'(e^{-t}x+\sigma_t y)\,y\,\varphi(y)\,dy$$
et
$$\boxed{(P_tf)^{(3)}(x)=\frac{e^{-3t}}{\sigma_t}\int_{\mathbb R}f''(e^{-t}x+\sigma_t y)\,y\,e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}.}$$
De plus $\int_{\mathbb R}|y|e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}=\sqrt{\frac{2}{\pi}}$, donc
$$\|(P_tf)^{(3)}\|_\infty\le\frac{e^{-3t}}{\sigma_t}\|f''\|_\infty\sqrt{\frac2\pi}\le\frac{2e^{-3t}}{\sqrt\pi\,\sigma_t}\|f\|_{2,\infty},$$
soit
$$\boxed{\|(P_tf)^{(3)}\|_\infty\le\frac{2e^{-3t}}{\sqrt\pi\,\sigma_t}\,\|f\|_{2,\infty}.}$$

> [!METHODE]
> Q20 est la « régularisation » : même si $f$ n'est que $C_b^2$, $P_tf$ est $C^3$ pour $t>0$, avec une norme de $g'''$ en $\frac{e^{-3t}}{\sigma_t}$ — intégrable en $t$ grâce à Q3. C'est ce qui permet d'appliquer Q19 à $g=P_tf$ en Q21.

### Q21
> [!INDICATION]
> Appliquer le théorème 1 au point $y=S$, prendre l'espérance (Fubini), puis Q19 avec $g=P_tf$ (qui est $C_b^3$ d'après Q20).

> [!INDICATION]
> Intégrer en $t$ : le facteur $\int_0^{+\infty}\frac{e^{-3t}}{\sigma_t}dt$ a été calculé en Q3 ; conclure.

#### Solution
Soit $N\sim\mathcal N(0,1)$. Le théorème 1 au point $y=S$ (avec $f\in C_b^2\subset C_l^2$), puis la prise d'espérance, donnent
$$\mathbb E[f(N)]-\mathbb E[f(S)]=\int_0^{+\infty}\mathbb E[L(P_tf)(S)]dt,$$
l'échange étant justifié par Fubini grâce à la borne uniforme ci-dessous. Pour $t>0$, Q20 montre $g=P_tf\in C_b^3$ avec $\|g'''\|_\infty\le\frac{2e^{-3t}}{\sqrt\pi\sigma_t}\|f\|_{2,\infty}$. Q19 appliquée à ce $g$ donne
$$\bigl|\mathbb E[L(P_tf)(S)]\bigr|\le\frac{1}{\sqrt n}\cdot\frac{2e^{-3t}}{\sqrt\pi\,\sigma_t}\|f\|_{2,\infty}\,\mathbb E[|X_1|+|X_1|^3].$$
Cette quantité est intégrable en $t$ : au voisinage de $0$, $\frac{e^{-3t}}{\sigma_t}\sim\frac{1}{\sqrt{2t}}$ ; sur $[0,+\infty[$, Q3 donne
$$\int_0^{+\infty}\frac{e^{-3t}}{\sigma_t}dt=\int_0^{+\infty}\frac{e^{-3t}}{\sqrt{1-e^{-2t}}}dt=\frac{\pi}{4}.$$
D'où
$$\bigl|\mathbb E[f(S)]-\mathbb E[f(N)]\bigr|\le\frac{2}{\sqrt\pi}\cdot\frac{\pi}{4}\cdot\frac{\|f\|_{2,\infty}\,\mathbb E[|X_1|+|X_1|^3]}{\sqrt n}=\frac{\sqrt\pi}{2\sqrt n}\,\|f\|_{2,\infty}\,\mathbb E[|X_1|+|X_1|^3].$$
Finalement :
$$\boxed{\sup_{\substack{f\in C_b^2\\ \|f\|_{2,\infty}\le1}}\Bigl|\mathbb E[f(S)]-\int_{\mathbb R}f(y)e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}\Bigr|\le\frac{\sqrt\pi}{2\sqrt n}\,\mathbb E[|X_1|+|X_1|^3].}$$
La vitesse de convergence dans le TCL est bien de l'ordre de $1/\sqrt n$.

#### Compléments de cours — Partie IV

**Méthode de Stein.** Pour prouver $\mathbb E[f(S)]\approx\mathbb E[f(N)]$, on écrit (théorème 1) $\mathbb E[f(N)]-f(y)=\int_0^{+\infty}L(P_tf)(y)dt$ avec $L=g''-xg'$ le générateur de l'OU (Q13), on évalue en $y=S$, on moyenne, et on borne $\mathbb E[Lg(S)]$ pour $g=P_tf$ : l'identité (3) (Q17) + Taylor (Q18) réduisent tout à des restes d'ordre 3, d'où la borne de Q19 en $\frac{\|g'''\|_\infty}{\sqrt n}\mathbb E[|X_1|+|X_1|^3]$. La régularisation $g=P_tf$ rend $g'''$ bornée (Q20) au prix de $\frac{e^{-3t}}{\sigma_t}$, intégrable en $t$ (Q3). Bilan : erreur en $O(1/\sqrt n)$.

**Indépendance leave-one-out.** Pour des variables i.i.d. centrées réduites, $\mathbb E[X_i^m g(S^{(i)})]=\mathbb E[X_i^m]\mathbb E[g(S^{(i)})]$ (Q16) ; avec $m=1,2$, elle produit l'identité (3) et finalement l'échange de $g(S)$ contre $g(S^{(i)})$ dans tous les développements.

## Bilan

**Méthodes à retenir** :

- Convergence dominée systématique avec domination « polynôme × gaussienne » (Q2 est la brique de base : $x^ne^{-\lambda x^2}$ intégrable, et $|x^2g_{n,\lambda}(x)|\to0$ donne la domination par $1/x^2$) ;
- Taylor avec reste intégral sous la forme $\theta\in[0,1]$ (Q1), utilisée à l'ordre 0 et 1 en Q18 ;
- intégration par parties gaussienne $\int g(\sigma y)y\varphi(y)dy=\sigma\int g'(\sigma y)\varphi(y)dy$ (Q12), qui échange les dérivées sous le noyau ;
- dérivation d'intégrales à paramètre : taux d'accroissement + accroissements finis + domination du noyau (Q8–Q9, Q11) ; prolongement d'une dérivée en un point par les accroissements finis (Q13) ;
- en probabilités : indépendance mutuelle, théorème des classes monotones pour $X_1$ vs $(X_2,\dots,X_n)$ (Q15), identité leave-one-out (Q16–Q17), méthode de Stein (Q18–Q21) avec régularisation par le semi-groupe d'Ornstein-Uhlenbeck.

**Résultats-clés du sujet** : $\int_0^{+\infty}\frac{e^{-3t}}{\sqrt{1-e^{-2t}}}dt=\frac{\pi}{4}$ (Q3) ; $(P_tf)'(x)=\frac{e^{-t}}{\sigma_t}\int f(e^{-t}x+\sigma_t y)y\varphi(y)dy$ (Q9) ; $h_x'(0)=(Lf)(x)$ avec $Lf=f''-xf'$ (Q13) ; $|\mathbb E[Lg(S)]|\le\frac{\|g'''\|_\infty}{\sqrt n}\mathbb E[|X_1|+|X_1|^3]$ (Q19) ; vitesse du TCL en $O(1/\sqrt n)$ (Q21).

**Pré-requis à revoir** : croissance comparée et changements de variables, formule de Taylor, intégration par parties, théorème de convergence dominée, indépendance et espérance (propriété $\mathbb E[\phi(U)\psi(V)]=\mathbb E\phi(U)\mathbb E\psi(V)$), semi-groupes et générateur infinitésimal, méthode de Stein.

**Questions classiques transposables** : Q2 (intégrabilité polynôme × gaussienne), Q3 (substitution $\arcsin$), Q8–Q9 (dérivation sous l'intégrale), Q12 (IPP gaussienne), Q13 (prolongement), Q17–Q18 (identité de Stein et Taylor), Q19–Q21 (vitesse du TCL).

**Limites** : quelques formules de la source textuelle (racines carrées, disposition de l'identité (3) de Q17) étaient partiellement illisibles ; les lectures retenues sont celles qu'impose la cohérence mathématique (utilisation de Q3 en Q21, borne de Q19), et sont détaillées dans la revue.
