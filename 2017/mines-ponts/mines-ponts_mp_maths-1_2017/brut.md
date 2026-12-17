# Mines-Ponts MP — Maths 1 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Sur le segment $I=[-a,a]$, avec $a>0$, on étudie les opérateurs définis sur $E=C^\infty(I,\mathbb C)$ par
$$\begin{aligned}
u(f)(x)&=\frac{2}{\pi}\int_0^{\pi/2}f(x\sin t)\,dt,\\
v(f)(x)&=f(0)+x\int_0^{\pi/2}f'(x\sin t)\,dt.
\end{aligned}$$
Les intégrales $W_n=\int_0^{\pi/2}\sin^n t\,dt$ donnent l’action de ces opérateurs sur les monômes. Une approximation polynomiale permet ensuite d’étudier les compositions sur $E$ tout entier. La dernière partie détermine les éléments propres.

## Partie A — Préliminaires

### Q1
#### Solution

Le polynôme nul appartient à $P$, et toute combinaison linéaire de restrictions de polynômes à $I$ est encore une restriction de polynôme.

La fonction nulle appartient aussi à $D$. Si $f,g\in D$, leurs développements en série entière sont tous deux valables sur un même intervalle $]-r,r[$ avec $r>0$, quitte à diminuer les rayons initiaux. Toute combinaison linéaire de $f$ et $g$ y est représentée par la même combinaison de leurs séries. Ainsi **$P$ et $D$ sont des sous-espaces vectoriels de $E$**.

### Q2
#### Solution

Pour $x\in I$ et $t\in[0,\pi/2]$, on a $|x\sin t|\le a$. Les deux intégrandes sont donc bien définis et continus. Pour tout entier $k\ge0$,
$$\frac{\partial^k}{\partial x^k}f(x\sin t)=(\sin t)^k f^{(k)}(x\sin t).$$
Cette dérivée est continue et bornée sur le rectangle compact $I\times[0,\pi/2]$. Le théorème de dérivation sous le signe intégral s’applique à tout ordre, les dérivées se prolongeant continûment aux bornes de $I$. En particulier,
$$(u(f))^{(k)}(x)=\frac{2}{\pi}\int_0^{\pi/2}(\sin t)^k f^{(k)}(x\sin t)\,dt.$$
Le même raisonnement avec $f'$ à la place de $f$ traite l’intégrale définissant $v(f)$ ; la multiplication par $x$ et l’ajout de $f(0)$ préservent la régularité. Enfin l’intégration, la dérivation et l’évaluation en $0$ sont linéaires. Ainsi **$u$ et $v$ sont des endomorphismes de $E$**.

### Q3
#### Solution

Notons $e_n:x\mapsto x^n$ et $\alpha_n=2W_n/\pi$. Par intégration, $u(e_n)=\alpha_n e_n$. La constante $e_0$ est fixée par $v$ et, pour $n\ge1$,
$$v(e_n)(x)=x\int_0^{\pi/2}n(x\sin t)^{n-1}\,dt=nW_{n-1}x^n.$$
Ainsi $v(e_n)=\beta_n e_n$, où $\beta_0=1$ et $\beta_n=nW_{n-1}$ pour $n\ge1$. Les monômes engendrant $P$, **$P$ est stable par $u$ et par $v$**.

### Q4
#### Solution

En intégrant par parties $\sin^{n+1}t\sin t$, le terme de bord $[-\sin^{n+1}t\cos t]_0^{\pi/2}$ est nul. Il vient
$$\begin{aligned}
W_{n+2}&=(n+1)\int_0^{\pi/2}\sin^n t\cos^2t\,dt\\
&=(n+1)(W_n-W_{n+2}).
\end{aligned}$$
Ainsi
$$\boxed{W_{n+2}=\frac{n+1}{n+2}W_n}.$$
La suite de terme général $(n+1)W_nW_{n+1}$ est donc constante. Comme $W_0=\pi/2$ et $W_1=1$, on obtient
$$\boxed{W_nW_{n+1}=\frac{\pi}{2(n+1)}}.$$

### Q5
#### Solution

Sur $]0,\pi/2[$, on a $0<\sin t<1$, donc $\sin^{n+1}t<\sin^nt$. Par intégration, $(W_n)$ est **strictement décroissante** et positive. Sa limite $\ell\ge0$ vérifie $\ell^2=0$ d’après le produit de Q4. Ainsi **$W_n\to0$**.

La récurrence et la décroissance donnent
$$\frac{n+1}{n+2}\le\frac{W_{n+1}}{W_n}\le1.$$
Par encadrement, $W_{n+1}\sim W_n$. Le produit de Q4 est donc équivalent à $W_n^2$, d’où, par positivité,
$$\boxed{W_n\sim\sqrt{\frac{\pi}{2n}}}.$$

## Partie B — Étude de la continuité de $u$ et $v$

### Q6
#### Solution

La fonction $|f|$ est continue sur le compact $I$, donc son maximum $M(f)$ existe et est fini. La séparation, l’homogénéité et l’inégalité triangulaire pour $M$ résultent des propriétés du module. Pour tout $x\in I$,
$$|u(f)(x)|\le\frac{2}{\pi}\int_0^{\pi/2}M(f)\,dt=M(f).$$
Ainsi **$M(u(f))\le M(f)$**, ce qui prouve la continuité de $u$ pour $M$. La constante $1$ est atteinte pour $f=e_0$.

### Q7
#### Solution

Pour $n\ge1$, posons $p_n(x)=(x/a)^n$. On a $M(p_n)=1$. D’après Q3 et Q4,
$$\begin{aligned}
M(v(p_n))&=nW_{n-1}\\
&=\frac{\pi}{2W_n}.
\end{aligned}$$
Cette quantité tend vers $+\infty$. L’image de la sphère unité n’étant pas bornée, **$v$ n’est pas continue de $(E,M)$ dans $(E,M)$**.

### Q8
#### Solution

$N$ est positive, homogène et sous-additive par les propriétés de $M$ et la linéarité de la dérivation. Si $N(f)=0$, alors $M(f)=0$, donc $f=0$. Ainsi **$N$ est une norme**. Par définition de $v$,
$$\begin{aligned}
M(v(f))&\le M(f)+\frac{\pi a}{2}M(f')\\
&\le \max\left(1,\frac{\pi a}{2}\right)N(f).
\end{aligned}$$
Ainsi **$v$ est continue de $(E,N)$ dans $(E,M)$**. Si $M$ et $N$ étaient équivalentes, on aurait $N\le C M$ pour une constante $C$ et la majoration précédente contredirait Q7. **Les normes ne sont pas équivalentes.**

### Q9
#### Solution

Par le théorème de Weierstrass appliqué aux parties réelle et imaginaire de $f'$, il existe un polynôme complexe $q$ tel que $M(f'-q)\le\varepsilon$. Posons
$$p(x)=f(0)+\int_0^x q(t)\,dt.$$
Alors $p\in P$, $p(0)=f(0)$ et $M(f'-p')\le\varepsilon$. De plus,
$$|f(x)-p(x)|=\left|\int_0^x(f'-q)(t)\,dt\right|\le |x|\varepsilon.$$
Il en résulte $N(f-p)\le(a+1)\varepsilon$. Comme $\varepsilon$ est arbitraire, **$P$ est dense dans $(E,N)$**.

## Partie C — Étude de l’inversibilité de $u$ et $v$

### Q10
#### Solution

Pour $n\ge1$, la formule du produit de Q4 à l’indice $n-1$ donne $\alpha_n\beta_n=1$. Pour $n=0$, les deux multiplicateurs valent $1$. Chaque composition fixe donc chaque monôme et, par linéarité, tout polynôme :
$$\boxed{(u\circ v)_{\mid P}=(v\circ u)_{\mid P}=\mathrm{Id}_P}.$$

### Q11
#### Solution

D’après Q6 et Q8, $u\circ v$ est continue de $(E,N)$ dans $(E,M)$. L’identité entre ces deux espaces est également continue puisque $M\le N$. Ces deux applications coïncident sur $P$ d’après Q10, donc sur son adhérence pour $N$, qui est $E$ d’après Q9. Ainsi
$$\boxed{(u\circ v)(f)=f\qquad(f\in E)}.$$
Si $v(f)=0$, cette identité donne $f=0$. Donc **$0$ n’est pas valeur propre de $v$**.

### Q12
#### Solution

La formule de dérivation de Q2 donne
$$M\big((u(f))'\big)\le\frac{2W_1}{\pi}M(f')\le M(f').$$
Avec Q6, il vient $N(u(f))\le N(f)$. Ainsi $u$ est continue pour $N$ et la composée $v\circ u$ est continue de $(E,N)$ dans $(E,M)$. Comme en Q11, son égalité avec l’identité sur $P$ s’étend à $E$ :
$$\boxed{(v\circ u)(f)=f\qquad(f\in E)}.$$
**Les endomorphismes $u$ et $v$ sont des automorphismes de $E$, inverses l’un de l’autre.**

## Applications

### Q13
#### Solution

La comparaison des définitions donne
$$\boxed{v(f)(x)=f(0)+\frac{\pi}{2}x\,u(f')(x)}.$$
Comme $\arctan'(y)=1/(1+y^2)$, le changement de variable $z=\tan t$ conduit à
$$\begin{aligned}
u(\arctan')(x)
&=\frac{2}{\pi}\int_0^{\pi/2}\frac{dt}{1+x^2\sin^2t}\\
&=\frac{2}{\pi}\int_0^\infty\frac{dz}{1+(1+x^2)z^2}\\
&=\frac{1}{\sqrt{1+x^2}}.
\end{aligned}$$
Ainsi **$u(\arctan')=\operatorname{argsh}'$**. Posons $h=\operatorname{argsh}'$. Par Q12, $v(h)=\arctan'$. Or $h(0)=1$, donc
$$1+\frac{\pi}{2}x\,u(h')(x)=\frac{1}{1+x^2}.$$
En simplifiant pour $x\ne0$, puis en prolongeant par continuité en $0$, on obtient sur tout $I$
$$\boxed{u(\operatorname{argsh}'')(x)=-\frac{2x}{\pi(1+x^2)}}.$$

### Q14
#### Solution

Soit $S$ la réflexion définie par $(Sf)(x)=f(-x)$. Dans l’intégrale définissant $u$, remplacer $f$ par $Sf$ revient à remplacer $x$ par $-x$. Donc $uS=Su$ et, en passant à l’inverse, $vS=Sv$.

Si $T$ désigne $u$ ou $v$, pour $\varepsilon\in\{1,-1\}$ la condition $S(Tf)=\varepsilon Tf$ équivaut à $T(Sf-\varepsilon f)=0$, puis à $Sf=\varepsilon f$ par injectivité. Ainsi **$f$ est paire si et seulement si $T(f)$ est paire, et impaire si et seulement si $T(f)$ est impaire**, pour les deux opérateurs.

## Partie D — Étude des valeurs et vecteurs propres de $u$ et $v$

### Q15
#### Solution

Les deux opérateurs étant inversibles, $0$ n’est valeur propre d’aucun des deux. Pour $\lambda\ne0$ et $f\ne0$, l’égalité $v(f)=\lambda f$ entraîne $f=\lambda u(f)$ en appliquant $u$. Réciproquement, si $u(f)=\lambda^{-1}f$, l’application de $v$ donne $v(f)=\lambda f$. Ainsi **les valeurs propres se correspondent par inversion et les vecteurs propres associés sont les mêmes** :
$$\boxed{\ker(v-\lambda\mathrm{Id}_E)=\ker(u-\lambda^{-1}\mathrm{Id}_E)}.$$

### Q16
#### Solution

Soit $f\in D$, représentée par $\sum_{n\ge0}c_nx^n$ pour $|x|<R$, avec $0<R\le a$. Pour $0<r<R$, cette série et sa série dérivée convergent normalement sur $[-r,r]$. Pour $|x|\le r$, l’argument $x\sin t$ y reste ; on peut donc intégrer terme à terme dans les deux définitions :
$$\begin{aligned}
u(f)(x)&=\sum_{n=0}^\infty \alpha_n c_nx^n,\\
v(f)(x)&=c_0+\sum_{n=1}^\infty nW_{n-1}c_nx^n.
\end{aligned}$$
Ce sont des développements au voisinage de $0$. **$D$ est stable par $u$ et par $v$.**

### Q17
#### Solution

Pour chaque $n$, la fonction $|f^{(n)}|$ est continue sur $I$ compact, donc admet un maximum fini $m_n$. En dérivant $u(f)=\lambda f$ à l’ordre $n$ selon Q2, puis en majorant le module de l’intégrale, on trouve pour tout $x\in I$
$$\boxed{|\lambda|\,|f^{(n)}(x)|\le\frac{2m_nW_n}{\pi}}.$$
Ainsi $|\lambda|m_n\le\alpha_n m_n$. Or $\lambda\ne0$ et $\alpha_n\to0$. Choisissons $n\ge1$ tel que $\alpha_n<|\lambda|$. Il faut alors que $m_n=0$. La dérivée $f^{(n)}$ est identiquement nulle sur $I$ ; par intégrations successives, **$f$ est polynomiale de degré au plus $n-1$**.

### Q18
#### Solution

Soit $f=\sum_{k=0}^d c_ke_k$ un vecteur propre de $u$, nécessairement polynomial d’après Q17, avec $c_d\ne0$. Par indépendance des monômes, l’équation propre impose $(\alpha_k-\lambda)c_k=0$ pour chaque $k$. Ainsi $\lambda=\alpha_d$ ; les $\alpha_k$ étant distincts par Q5, tous les autres coefficients sont nuls. Réciproquement, chaque $e_n$ est propre d’après Q3.

- Pour **$u$**, les valeurs propres sont exactement les **$\alpha_n=2W_n/\pi$**, pour $n\ge0$.
- Pour **$v$**, ce sont exactement les **$\beta_n=\pi/(2W_n)$**, pour $n\ge0$, par Q15.

Dans les deux cas, **l’espace propre d’indice $n$ est $\mathbb C e_n$** et ses vecteurs propres sont les multiples non nuls de $e_n$.

### Q19
#### Solution

Les vecteurs propres de chacun des opérateurs engendrent $P$ et non $E$ : par exemple, $x\mapsto e^x$ appartient à $E$ et aucune de ses dérivées n’est identiquement nulle sur $I$. **$E$ n’admet donc de base de vecteurs propres ni de $u$ ni de $v$.**

Comme $\alpha_n\to0$ et que $0$ n’est pas valeur propre de $u$, **l’ensemble des valeurs propres de $u$ n’est pas fermé**. En revanche, $\beta_n\to+\infty$. Toute suite convergente de valeurs propres de $v$, étant bornée, prend ses valeurs dans un ensemble fini de $\beta_n$. Sa limite en fait partie. **L’ensemble des valeurs propres de $v$ est fermé dans $\mathbb C$.**

## Bilan

La norme $N$ permet de passer des identités polynomiales à l’inversion de $u$ et $v$ sur $E$, malgré la discontinuité de $v$ pour la norme uniforme. Les monômes constituent une base propre commune de $P$. La majoration des dérivées d’un vecteur propre montre qu’il n’existe aucune autre direction propre dans $E$.
