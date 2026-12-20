# Centrale-Supélec MP — Maths 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/319f00525756791dc8fd5f18b2f827d1f0cd42bd#diff-e9a40fbaff4ee9f9e2be4ed464f600e5f23a2678baed2f5439d53743bf241ff1) |

## Présentation du sujet

L'épreuve, d'une durée de 4 heures, comporte 34 questions réparties en deux parties indépendantes. La première majore la dérivée d'un polynôme en fonction de son degré, au moyen d'une formule d'interpolation trigonométrique. La seconde majore la dérivée d'une fonction en fonction de l'intervalle sur lequel sa transformée de Fourier peut être non nulle.

On note $J=[-1,1]$, $\|h\|_J=\sup_{x\in J}|h(x)|$ et $\|h\|_\infty=\sup_{x\in\mathbb R}|h(x)|$ lorsque ces quantités sont finies.

## Partie I — Inégalité polynomiale de Bernstein et applications

### I.A – Polynômes de Tchebychev

### Q1
#### Solution

Les degrés de $T_0$ et $T_1$ valent respectivement $0$ et $1$. Si $T_n$ et $T_{n+1}$ ont pour degrés $n$ et $n+1$, le terme de degré $n+2$ de $2XT_{n+1}$ ne peut être compensé par $-T_n$. Ainsi, par récurrence,

$$\boxed{\deg T_n=n.}$$

La famille $(T_0,\ldots,T_n)$ est libre car ses polynômes sont de degrés distincts. Elle compte $n+1$ éléments, dimension de $\mathbb C_n[X]$ : **c'est une base de cet espace.**

### Q2
#### Solution

Pour $\theta$ fixé, la formule d'addition donne
$$\cos((n+2)\theta)=2\cos\theta\cos((n+1)\theta)-\cos(n\theta).$$
Les suites $(T_n(\cos\theta))$ et $(\cos(n\theta))$ vérifient donc la même récurrence et ont les mêmes termes initiaux $1$ et $\cos\theta$. Ainsi
$$\boxed{T_n(\cos\theta)=\cos(n\theta).}$$

### Q3
#### Solution

D'après Q1, tout $P\in\mathbb C_n[X]$ s'écrit $P=\sum_{k=0}^n a_kT_k$. Par Q2,
$$P(\cos\theta)=\sum_{k=0}^n a_k\cos(k\theta).$$
C'est **un élément de $\mathcal S_n$** pour $n\geq 1$. Pour $n=0$, la fonction est constante ; la conclusion s'étend à ce cas si l'on note $\mathcal S_0$ l'espace des constantes.

### Q4
#### Solution

Comme $\cos$ prend toutes les valeurs de $J$, Q2 donne $|T_n(x)|\leq 1$ sur $J$. L'égalité est atteinte en $1$, puisque $T_n(1)=\cos(0)$. Donc
$$\boxed{\|T_n\|_J=1.}$$

### Q5
#### Solution

La formule d'addition du sinus donne
$$|\sin((n+1)\theta)|\leq |\sin(n\theta)|+|\sin\theta|.$$
Par récurrence à partir de $n=0$, on obtient $|\sin(n\theta)|\leq n|\sin\theta|$. Pour $n\geq 1$ et $0<\theta<\pi$, la dérivation de Q2 donne
$$T_n'(\cos\theta)=n\frac{\sin(n\theta)}{\sin\theta}.$$
Il en résulte que $|T_n'|\leq n^2$ sur $]-1,1[$, puis sur $J$ par continuité. En faisant tendre $\theta$ vers $0$, le quotient des sinus tend vers $n$, donc $T_n'(1)=n^2$. Le cas $n=0$ résulte de $T_0'=0$. Ainsi
$$\boxed{\|T_n'\|_J=n^2.}$$

### I.B – Inégalité de Bernstein

Dans cette sous-partie, $n\geq 1$.

### Q6
#### Solution

Écrivons $A=(X-\alpha_k)D_k$. Par dérivation, $D_k(\alpha_k)=A'(\alpha_k)\neq 0$, la racine étant simple. Le polynôme $L_k=D_k/A'(\alpha_k)$ est de degré $2n-1$, vaut $1$ en $\alpha_k$ et $0$ aux autres racines. La différence $B-\sum_{k=1}^{2n}B(\alpha_k)L_k$ est de degré au plus $2n-1$ et s'annule aux $2n$ racines distinctes de $A$. Elle est donc nulle :
$$\boxed{B(X)=\sum_{k=1}^{2n} B(\alpha_k)\frac{A(X)}{(X-\alpha_k)A'(\alpha_k)}.}$$

### Q7
#### Solution

Comme $P_\lambda(1)=P(\lambda)-P(\lambda)=0$, **$X-1$ divise $P_\lambda$**, y compris si $P_\lambda$ est nul.

### Q8
#### Solution

En dérivant $P(\lambda X)-P(\lambda)=(X-1)Q_\lambda(X)$, on trouve
$$\lambda P'(\lambda X)=Q_\lambda(X)+(X-1)Q_\lambda'(X).$$
L'évaluation en $1$ donne
$$\boxed{Q_\lambda(1)=\lambda P'(\lambda).}$$

### Q9
#### Solution

Pour $1\leq k\leq 2n$, on a $2n\varphi_k=\pi+2k\pi$, donc $\omega_k^{2n}=-1$. De plus, $\omega_j=\omega_k$ imposerait que $j-k$ soit multiple de $2n$, ce qui impose $j=k$ dans l'intervalle d'indices considéré. Le polynôme $R$ est unitaire de degré $2n$ ; ainsi
$$\boxed{R(X)=\prod_{k=1}^{2n}(X-\omega_k).}$$

### Q10
#### Solution

On a $R'(\omega_k)=2n\omega_k^{2n-1}=-2n/\omega_k$. Aucune racine ne vaut $1$. En appliquant (I.1) à $A=R$ et $B=Q_\lambda$, de degré au plus $2n-1$, on obtient
$$\boxed{Q_\lambda(X)=-\frac{1}{2n}\sum_{k=1}^{2n}\frac{P(\lambda\omega_k)-P(\lambda)}{\omega_k-1}\frac{X^{2n}+1}{X-\omega_k}\,\omega_k.}$$

En $X=1$, le numérateur $X^{2n}+1$ vaut $2$, et les facteurs $\omega_k-1$ et $1-\omega_k$ sont opposés. En posant $c_k=2\omega_k/(1-\omega_k)^2$, Q8 donne donc (I.2) :
$$\boxed{\lambda P'(\lambda)=\frac{1}{2n}\sum_{k=1}^{2n}P(\lambda\omega_k)c_k-\frac{P(\lambda)}{2n}\sum_{k=1}^{2n}c_k.}$$

### Q11
#### Solution

Posons $m=(2n)^{-1}\sum_{k=1}^{2n}c_k$. Appliquons (I.2) au monôme $X^{2n}$ avec $\lambda=1$. Sa valeur en chaque $\omega_k$ est $-1$ et sa dérivée en $1$ vaut $2n$. Il vient $2n=-m-m$, soit $m=-n$. Pour tout $P\in\mathbb C_{2n}[X]$, (I.2) devient
$$\boxed{\lambda P'(\lambda)=\frac{1}{2n}\sum_{k=1}^{2n}P(\lambda\omega_k)\frac{2\omega_k}{(1-\omega_k)^2}+nP(\lambda).}$$

### Q12
#### Solution

Les formules d'Euler permettent d'écrire $f(\theta)=\sum_{j=-n}^n d_je^{ij\theta}$. Posons $U(X)=\sum_{j=-n}^n d_jX^{j+n}$. Ses exposants sont compris entre $0$ et $2n$, et
$$\boxed{f(\theta)=e^{-in\theta}U(e^{i\theta}).}$$

### Q13
#### Solution

L'identité $1-e^{i\varphi}=-2i e^{i\varphi/2}\sin(\varphi/2)$ donne
$$\boxed{c_k=-\frac{1}{2\sin^2(\varphi_k/2)}.}$$

Posons $\lambda=e^{i\theta}$. Comme $\lambda\omega_k=e^{i(\theta+\varphi_k)}$, Q12 en $\theta+\varphi_k$ donne $e^{-in\theta}U(\lambda\omega_k)=e^{in\varphi_k}f(\theta+\varphi_k)$. En dérivant Q12 puis en appliquant Q11 à $U$, on obtient
$$\begin{aligned}
f'(\theta)
&=i e^{-in\theta}\bigl(\lambda U'(\lambda)-nU(\lambda)\bigr)\\
&=\frac{i}{2n}\sum_{k=1}^{2n}c_k e^{in\varphi_k}f(\theta+\varphi_k).
\end{aligned}$$
Comme $e^{in\varphi_k}=i(-1)^k$, on a $i\,e^{in\varphi_k}c_k=-(-1)^kc_k$, d'où la formule (I.3) :
$$\boxed{f'(\theta)=\frac{1}{2n}\sum_{k=1}^{2n} f(\theta+\varphi_k)\frac{(-1)^k}{2\sin^2(\varphi_k/2)}.}$$

### Q14
#### Solution

Les $c_k$ sont réels négatifs d'après Q13. D'après Q11, leur moyenne vaut $-n$, donc la moyenne de leurs modules vaut $n$. L'inégalité triangulaire dans (I.3) donne (I.4) :
$$\boxed{|f'(\theta)|\leq n\|f\|_\infty.}$$

### I.C – Quelques conséquences de l'inégalité (I.4)

### Q15
#### Solution

Pour $P\in\mathbb C_n[X]$, soit $f(\theta)=P(\cos\theta)$. Par Q3, on peut lui appliquer (I.4). Or $\|f\|_\infty=\|P\|_J$ et $f'(\theta)=-\sin\theta\,P'(\cos\theta)$. Pour $x\in J$, choisissons $\theta=\arccos x$ ; alors $\sin\theta=\sqrt{1-x^2}$. Ainsi
$$\boxed{|P'(x)|\sqrt{1-x^2}\leq n\|P\|_J.}$$

### Q16
#### Solution

Soit $f(\theta)=Q(\cos\theta)\sin\theta$. Le premier facteur est une somme de cosinus de fréquences au plus $n-1$ ; la multiplication par $\sin\theta$, exprimée à l'aide des exponentielles, ne produit que des fréquences comprises entre $-n$ et $n$. Donc $f\in\mathcal S_n$. La règle du produit donne $f'(0)=Q(1)$. Par ailleurs,
$$\|f\|_\infty=\sup_{x\in J}|Q(x)|\sqrt{1-x^2}.$$
En appliquant Q14 en $0$, on obtient
$$\boxed{|Q(1)|\leq n\sup_{x\in J}|Q(x)|\sqrt{1-x^2}.}$$

### Q17
#### Solution

Le polynôme $S_t(X)=R(tX)$ est de degré au plus $n-1$. Pour $x,t\in J$, on a $tx\in J$ et $\sqrt{1-x^2}\leq\sqrt{1-(tx)^2}$. Q16 appliquée à $S_t$ donne
$$\begin{aligned}
|R(t)|&\leq n\sup_{x\in J}|R(tx)|\sqrt{1-x^2}\\
&\leq n\sup_{y\in J}|R(y)|\sqrt{1-y^2}.
\end{aligned}$$
**La borne est indépendante de $t$.**

### Q18
#### Solution

Pour $P\in\mathbb C_n[X]$, le polynôme $P'$ est de degré au plus $n-1$. Par Q17 appliquée à $P'$ puis par Q15,
$$\begin{aligned}
\|P'\|_J&\leq n\sup_{x\in J}|P'(x)|\sqrt{1-x^2}\\
&\leq n^2\|P\|_J.
\end{aligned}$$
C'est **l'inégalité de Markov sur $[-1,1]$.**

### Q19
#### Solution

**Oui.** Pour $P=T_n$, Q4 donne $\|P\|_J=1$ et Q5 donne $\|P'\|_J=n^2$. Le facteur $n^2$ ne peut donc pas être diminué.

## Partie II — Inégalités de Bernstein et transformée de Fourier

### II.A – Transformée de Fourier d'une fonction

### Q20
#### Solution

Pour tout $\xi\in\mathbb R$, le module de $f(x)e^{-ix\xi}$ est $|f(x)|$, intégrable. L'intégrale définissant $\widehat f(\xi)$ converge absolument. Si $\xi_j\to\xi$, les intégrandes convergent simplement vers $f(x)e^{-ix\xi}$ et sont dominés par $|f(x)|$. Par convergence dominée, $\widehat f(\xi_j)\to\widehat f(\xi)$. Ainsi **$\widehat f$ est définie et continue sur $\mathbb R$.**

### Q21
#### Solution

La linéarité résulte de celle de l'intégrale. Par l'inégalité triangulaire, $|\widehat f(\xi)|\leq\int_{\mathbb R}|f(x)|\,dx$ pour tout $\xi$. Compte tenu de Q20, $\widehat f\in L^\infty(\mathbb R)$ et
$$\boxed{\|\widehat f\|_\infty\leq\|f\|_1.}$$
Cette majoration prouve la continuité de l'application linéaire.

### Q22
#### Solution

La fonction $g$ est continue. Le changement de variable $u=\lambda x$, avec $\lambda>0$, donne $\|g\|_1=\lambda^{-1}\|f\|_1$, donc $g\in L^1(\mathbb R)$. Le même changement de variable donne
$$\boxed{\widehat g(\xi)=\frac{1}{\lambda}\widehat f\left(\frac{\xi}{\lambda}\right).}$$

### II.B – Produit de convolution

### Q23
#### Solution

Pour tout $x$, la fonction $t\mapsto f(t)g(x-t)$ est continue et son module est majoré par $\|g\|_\infty |f(t)|$, intégrable. Le produit de convolution est donc défini. Par le changement de variable $u=x-t$ dans cette intégrale absolument convergente,
$$\begin{aligned}
(f*g)(x)&=\int_{\mathbb R}f(x-u)g(u)\,du\\
&=(g*f)(x).
\end{aligned}$$
Ainsi **les deux convolutions existent et sont égales.**

### Q24
#### Solution

La majoration de Q23, intégrée en $t$, est uniforme en $x$. La continuité de $g$ et la même domination permettent aussi, par convergence dominée, de conclure à la continuité de $f*g$. Ainsi $f*g\in L^\infty(\mathbb R)$ et
$$\boxed{\|f*g\|_\infty\leq\|f\|_1\|g\|_\infty.}$$

### Q25
#### Solution

Pour $0\leq j\leq k$, la dérivée d'ordre $j$ en $x$ de $f(t)g(x-t)$ est $f(t)g^{(j)}(x-t)$. Elle est continue en $x$ et dominée en module par $|f(t)|\,\|g^{(j)}\|_\infty$, intégrable en $t$. Par dérivations successives sous le signe intégral et continuité par domination, **$f*g$ est de classe $\mathcal C^k$** et
$$\boxed{(f*g)^{(k)}=f*g^{(k)}.}$$

### Q26
#### Solution

En utilisant l'échange d'intégrales admis puis le changement de variable $u=x-t$ dans l'intégrale intérieure, on trouve
$$\begin{aligned}
\widehat{f*g}(\xi)
&=\int_{\mathbb R}f(t)\left(\int_{\mathbb R}e^{-ix\xi}g(x-t)\,dx\right)dt\\
&=\int_{\mathbb R} f(t)e^{-it\xi}\widehat g(\xi)\,dt\\
&=\widehat f(\xi)\widehat g(\xi).
\end{aligned}$$
Ainsi **la transformée de la convolution est le produit des transformées.**

### II.C – Introduction d'une fonction plateau

### Q27
#### Solution

Sur $]0,+\infty[$, posons $u=1/t$. Une récurrence par dérivation donne $\varphi^{(k)}(t)=P_k(u)e^{-u}$, avec $P_0=1$ et
$$P_{k+1}(X)=X^2\bigl(P_k(X)-P_k'(X)\bigr).$$
Chaque expression se prolonge continûment par $0$ sur $]-\infty,0]$, car $P_k(u)e^{-u}\to 0$ lorsque $u\to+\infty$. Le taux d'accroissement à droite en $0$ de ce prolongement vaut $uP_k(u)e^{-u}$, qui tend également vers $0$. Sa dérivée en $0$ est donc nulle, comme à gauche. Par récurrence, ces prolongements sont bien les dérivées successives de $\varphi$. Ainsi **$\varphi$ est $\mathcal C^\infty$ sur $\mathbb R$.**

### Q28
#### Solution

Sur tout $\mathbb R$, on a
$$\boxed{\psi(t)=\varphi(1-t^2).}$$
En effet, l'argument est positif exactement pour $|t|<1$, où $-1/(1-t^2)=1/(t^2-1)$. Par composition, **$\psi$ est $\mathcal C^\infty$.**

### Q29
#### Solution

La primitive est $\theta(t)=\int_0^t\psi(u)\,du$. Comme $\theta'=\psi$ est $\mathcal C^\infty$, il en est de même de $\theta$. La dérivée étant nulle sur $]-\infty,-1]$ et sur $[1,+\infty[$, la primitive y est constante, de valeurs respectives $A=\theta(-1)$ et $B=\theta(1)$. Puisque $\psi$ est strictement positive sur $]-1,1[$,
$$\boxed{B-A=\int_{-1}^1\psi(u)\,du>0.}$$

### Q30
#### Solution

Posons $H=(\theta-A)/(B-A)$. Cette fonction $\mathcal C^\infty$ est croissante au sens large, nulle sur $]-\infty,-1]$ et égale à $1$ sur $[1,+\infty[$. En particulier, elle est à valeurs dans $[0,1]$. Posons
$$\boxed{\rho(t)=H(2t+3)H(3-2t).}$$
Pour $|t|\leq 1$, les deux arguments sont au moins égaux à $1$. Pour $t\leq-2$, le premier est au plus $-1$ ; pour $t\geq 2$, le second est au plus $-1$. Le produit est donc une fonction réelle positive ou nulle, $\mathcal C^\infty$, valant $1$ sur $J$ et nulle hors de $[-2,2]$.

### II.D – Inégalités de Bernstein

### Q31
#### Solution

Comme $\rho$ est à support compact, $\xi\mapsto |\xi\rho(\xi)|$ est intégrable. Elle domine le module de la dérivée en $x$ de $e^{ix\xi}\rho(\xi)$. Par dérivation sous le signe intégral, $r$ est de classe $\mathcal C^1$ et
$$\boxed{r'(x)=\frac{1}{2\pi}\int_{\mathbb R}i\xi e^{ix\xi}\rho(\xi)\,d\xi.}$$

### Q32
#### Solution

Deux intégrations par parties en $\xi$, sans termes de bord puisque $\rho$ et $\rho'$ sont à support compact, donnent
$$x^2r(x)=-\frac{1}{2\pi}\int_{\mathbb R}e^{ix\xi}\rho''(\xi)\,d\xi.$$
Ainsi $|x^2r(x)|\leq\|\rho''\|_1/(2\pi)$. De plus, la définition de $r$ donne $|r(x)|\leq\|\rho\|_1/(2\pi)$. La fonction est donc bornée, intégrable sur $J$ et dominée en dehors de $J$ par un multiple de $x^{-2}$. Avec sa continuité, on obtient
$$\boxed{r\in L^1(\mathbb R)\cap L^\infty(\mathbb R).}$$

### Q33
#### Solution

Comme $\rho$ et $r$ sont intégrables, la seconde formule d'inversion donne $\widehat r=\rho$. D'après Q22,
$$\widehat{r_\lambda}(\xi)=\frac{1}{\lambda}\rho(\xi/\lambda).$$
La fonction $r_\lambda$ est intégrable et bornée, et $f*r_\lambda$ est intégrable par hypothèse. Pour $h=\lambda(f*r_\lambda)$, Q26 donne
$$\widehat h(\xi)=\widehat f(\xi)\rho(\xi/\lambda).$$
Si $|\xi|\leq\lambda$, le second facteur vaut $1$ ; sinon $\widehat f(\xi)=0$. Ainsi $\widehat h=\widehat f$. Les fonctions $f$ et $h$ sont continues et intégrables, et leur transformée commune est intégrable. La première formule d'inversion donne alors
$$\boxed{f=\lambda(f*r_\lambda).}$$

### Q34
#### Solution

La fonction $r_\lambda$ est de classe $\mathcal C^1$, bornée et de dérivée bornée. En dérivant Q33 par Q25, on obtient $f'=\lambda(f*r_\lambda')$. Or $r_\lambda'(t)=\lambda r'(\lambda t)$, d'où $\|r_\lambda'\|_1=\|r'\|_1$. Par commutativité puis par Q24, avec $f$ comme facteur borné,
$$\boxed{\|f'\|_\infty\leq\lambda\|r'\|_1\|f\|_\infty.}$$
On peut prendre $C=\|r'\|_1$. Cette constante est finie par le résultat admis et strictement positive : $r(0)>0$ car $\rho\geq 0$ vaut $1$ sur $J$, tandis que $r(x)\to 0$ à l'infini par Q32. Ainsi $r'$ n'est pas identiquement nulle et est continue. **$C$ ne dépend que du plateau fixé, ni de $f$ ni de $\lambda$.**

## Bilan

La formule d'interpolation (I.3) donne le facteur $n$ pour la dérivation sur $\mathcal S_n$. Sur $[-1,1]$, l'inégalité pondérée de Bernstein conduit au facteur $n^2$ de l'inégalité de Markov, atteint par $T_n$. Dans le cadre de Fourier, l'identité de convolution de Q33 donne une borne proportionnelle à la fréquence maximale $\lambda$, sans recherche de la meilleure constante.
