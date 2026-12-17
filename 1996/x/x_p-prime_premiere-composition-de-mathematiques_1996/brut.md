# X P prime — Première composition de mathématiques 1996 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Le problème porte sur l’équation de Korteweg–de Vries, écrite dans l’énoncé sous la forme

$$\partial_t u=\partial_x^3u+6u\,\partial_xu.$$

Les trois parties sont indépendantes. Les questions 1 à 3 construisent des constantes du mouvement pour les solutions périodiques en espace. La question 4 détermine un profil d’onde progressive. Les questions 5 à 10 étudient la composition d’opérateurs de dérivation, de primitive et de multiplication, jusqu’au calcul d’un commutateur.

## Première partie

### Q1

#### Solution

**a)** La fonction $u^{k+1}/(k+1)$ est une primitive périodique de $u^k u'$. L’intégrale demandée est donc nulle.

**b)** La fonction $(u^{(n)})^2/2$ est une primitive périodique de $u^{(n)}u^{(n+1)}$. L’intégrale demandée est donc nulle.

**c)** Posons $I_{m,n}(u)=\int_0^{2\pi}u^{(m)}(x)u^{(n)}(x)\,dx$. Par symétrie, on peut supposer $m\ge n$. En posant $g=u^{(n)}$ et $r=m-n$, puis en intégrant par parties $r$ fois, on obtient

$$I_{m,n}(u)=(-1)^r\int_0^{2\pi}g(x)g^{(r)}(x)\,dx.$$

Les termes aux bornes s’annulent par périodicité, et l’intégrale de droite est $I_{m,n}(u)$. Pour $r$ impair, on a donc $I_{m,n}(u)=0$ pour tout $u\in F$.

Pour $r=2s$ pair, prenons $u(x)=\cos x$. Alors $u^{(m)}=(-1)^s u^{(n)}$. La dérivée $u^{(n)}$ est un sinus ou un cosinus au signe près, d’où

$$I_{m,n}(u)=(-1)^s\pi.$$

**L’intégrale s’annule pour tout $u\in F$ exactement lorsque $m-n$ est impair.**

### Q2

#### Solution

Pour $u_p(x)=e^{ix}+e^{-ipx}$, on a

$$u_p^{(3)}(x)=-i e^{ix}+ip^3 e^{-ipx}.$$

Le binôme de Newton donne

$$u_p(x)^n=\sum_{k=0}^n\binom nk e^{i(n-(p+1)k)x}.$$

L’intégration sur $[0,2\pi]$ ne conserve que la fréquence zéro. Dans le produit avec $-ie^{ix}$, elle exige $(p+1)k=n+1$. Puisque $1\le n\le p$, cela impose $n=p$ et $k=1$. Dans le produit avec $ip^3 e^{-ipx}$, elle exige $(p+1)k=n-p$. Cela impose $n=p$ et $k=0$.

**Pour $n<p$, l’intégrale est nulle.** Pour $n=p$, les coefficients des deux contributions constantes sont $-ip$ et $ip^3$. On obtient

$$\boxed{\int_0^{2\pi}u_p(x)^p u_p^{(3)}(x)\,dx=2\pi i(p^3-p).}$$

### Q3

#### Solution

**a)** On a $\varphi(u)=\int_0^{2\pi}P(u(x))\,dx$. La dérivée en temps de l’intégrande est continue sur tout rectangle compact en $(t,x)$, ce qui autorise la dérivation sous l’intégrale. La règle de la chaîne et l’équation $(E)$ donnent

$$\frac{d}{dt}\varphi(u_t)=\int_0^{2\pi}P'(u_t(x))\bigl(u_t^{(3)}(x)+6u_t(x)u_t'(x)\bigr)\,dx.$$

**b)** Pour tout polynôme $Q$, le terme contenant $6uQ(u)u'$ s’intègre à zéro par Q1 a). Il reste à déterminer quand $\int_0^{2\pi}Q(u(x))u^{(3)}(x)\,dx$ s’annule pour tout $u\in F$. Les polynômes constants conviennent puisque $u^{(3)}$ est la dérivée d’une fonction périodique. Le monôme $X$ convient d’après Q1 c).

Supposons maintenant que $Q$ ait un degré $d\ge2$ et un coefficient dominant $q_d$. Prenons $u=u_d$ de Q2. Le terme constant de $Q$ et tous les monômes de degrés $1$ à $d-1$ ont une contribution nulle. Il reste

$$\int_0^{2\pi}Q(u_d(x))u_d^{(3)}(x)\,dx=2\pi i q_d(d^3-d).$$

Ce terme est non nul. **Les polynômes cherchés sont exactement ceux de la forme $Q(X)=a+bX$, où $a,b\in\mathbb C$.**

**c)** Pour $j\in\{0,1,2\}$, posons

$$\Phi_j(u)=\int_0^{2\pi}u(x)^j\,dx.$$

Par convention, $\Phi_0$ est la fonction constante $2\pi$. Les polynômes $P(X)=1$, $P(X)=X$ et $P(X)=X^2$ ont tous une dérivée convenable d’après b). Leurs fonctionnelles sont donc des constantes du mouvement d’après a).

Si $\lambda_0\Phi_0+\lambda_1\Phi_1+\lambda_2\Phi_2$ est identiquement nulle sur $F$, son évaluation sur les profils constants $u(x)=z$ donne $2\pi(\lambda_0+\lambda_1z+\lambda_2z^2)=0$ pour tout $z\in\mathbb C$. Les trois coefficients sont nuls. **L’espace $\operatorname{Vect}_{\mathbb C}(\Phi_0,\Phi_1,\Phi_2)$ répond à la question.**

## Deuxième partie

### Q4

#### Solution

Pour le paramètre $v>0$ de l’énoncé, posons $y=\beta(x+vt)$ et $q(y)=1-\tanh^2 y$. Le profil $u(t,x)=\alpha q(y)$ est non constant exactement lorsque $\alpha\beta\ne0$.

Comme $(\tanh)'=q$, on obtient successivement

$$q'(y)=-2q(y)\tanh y,$$

$$q''(y)=4q(y)-6q(y)^2,$$

$$q'''(y)=\bigl(4-12q(y)\bigr)q'(y).$$

Par la règle de la chaîne, l’équation $(E)$ devient

$$\alpha\beta v q'(y)=\alpha\beta^3\bigl(4-12q(y)\bigr)q'(y)+6\alpha^2\beta q(y)q'(y).$$

Tout $y>0$ est accessible et $q'(y)$ y est non nul. La simplification par $\alpha\beta q'(y)$ donne

$$v-4\beta^2=(6\alpha-12\beta^2)q(y).$$

Comme $q$ varie sur $]0,+\infty[$, les coefficients constant et linéaire s’annulent. Ainsi

$$\boxed{\alpha=\frac v2.}$$

$$\boxed{\beta\in\left\{-\frac{\sqrt v}{2},\frac{\sqrt v}{2}\right\}.}$$

Réciproquement, ces valeurs vérifient l’équation avant simplification pour tout $y$, et elles donnent un profil non constant. Les deux signes de $\beta$ produisent le même profil puisque $q$ est paire.

## Troisième partie

Dans cette partie, $I$ désigne l’identité de $E$. On écrit $D^k$ pour $M_1D^k$ et $M_g$ pour $M_gD^0$.

### Q5

#### Solution

Pour $u\in E$, la formule de Leibniz donne $(fu)'-fu'=f'u$. Ainsi

$$\boxed{DM_f-M_fD=M_{f'}.}$$

### Q6

#### Solution

Pour $u\in E$, choisissons $a$ tel que $u$ soit nulle sur $]-\infty,a]$. La dérivation de $\int_a^x u(y)\,dy$ donne $u(x)$, et l’intégration de $u'$ sur le même intervalle donne $u(x)-u(a)$, soit $u(x)$. On a donc

$$\boxed{DS=I.}$$

$$\boxed{SD=I.}$$

### Q7

#### Solution

Composons l’égalité par $D$ à gauche. Les questions 5 et 6 donnent

$$DM_fS=M_f+M_{f'}S.$$

Dans chaque $P_i$, regroupons les facteurs de multiplication qui précèdent le premier $S$. On obtient $P_i=M_gSB$, où $g=1$ si le produit commence par $S$ et où $B$ contient encore au moins un $S$. Par les mêmes identités,

$$DP_i=M_{g'}SB+M_gB.$$

Les deux termes sont intégraux. L’égalité initiale montre alors que $M_f=\sum_i DP_i-M_{f'}S$ est intégral. Comme $M_f$ est différentiel, il est nul d’après l’énoncé. L’unicité de son coefficient d’ordre zéro donne **$f=0$**.

### Q8

#### Solution

Posons $a=f_0$, $b=f_1$ et $c=f_2$. Notons $\mathcal I_2$ l’espace des sommes finies de produits composés de multiplications et d’au moins deux facteurs $S$. La notation $\equiv$ désigne l’égalité modulo $\mathcal I_2$.

En composant $M_aD=DM_a-M_{a'}$ à gauche et à droite par $S$, puis en utilisant Q6, on obtient

$$SM_a=M_aS-SM_{a'}S.$$

Écrivons $A=D+M_a+K$, où $K=M_bS+M_cS^2$. La règle de Q5 donne

$$DM_a+M_aD=2M_aD+M_{a'}.$$

En appliquant Q5 et Q6 aux termes contenant $K$, on obtient

$$DK+KD=2M_b+M_{b'+2c}S+M_{c'}S^2.$$

Par l’identité de commutation précédente,

$$M_aK+KM_a\equiv 2M_{ab}S.$$

En outre, $K^2\in\mathcal I_2$ et $M_a^2=M_{a^2}$. Le développement du carré donne

$$A^2-(D^2+M_f)\equiv 2M_aD+M_{a'+a^2+2b-f}+M_{b'+2c+2ab}S.$$

Pour que ce reste appartienne à $\mathcal I_2$, sa partie différentielle doit être intégrale, donc nulle d’après l’énoncé. L’unicité des coefficients différentiels impose $a=0$, puis $2b=f$. Q7 impose ensuite $b'+2c=0$. Réciproquement, ces égalités annulent tout le membre de droite. Le triplet recherché est donc unique et vaut

$$\boxed{(f_0,f_1,f_2)=\left(0,\frac f2,-\frac{f'}4\right).}$$

### Q9

#### Solution

Reprenons $a=f_0$, $b=f_1$ et $c=f_2$. Pour toute fonction lisse $g$, deux applications de Q5 donnent

$$D^2M_g=M_gD^2+2M_{g'}D+M_{g''}.$$

Par Q6, les termes contenant $S$ à droite se simplifient comme suit.

$$D^2M_bS=M_bD+2M_{b'}+M_{b''}S.$$

$$D^2M_cS^2=M_c+2M_{c'}S+M_{c''}S^2.$$

Dans le produit $(D^2+M_f)(D+M_a+M_bS+M_cS^2)$, les termes $M_{fb}S$ et $M_{fc}S^2$ sont intégraux. Le regroupement des termes différentiels donne, avant d’utiliser Q8,

$$T=D^3+M_aD^2+M_{2a'+b+f}D+M_{a''+2b'+c+fa}.$$

Le reste est intégral. Deux opérateurs différentiels convenables auraient une différence à la fois différentielle et intégrale. Elle serait donc nulle par le résultat admis. **Pour le triplet de Q8, l’unique opérateur cherché est**

$$\boxed{T=D^3+\frac32M_fD+\frac34M_{f'}.}$$

### Q10

#### Solution

Notons $L=D^2+M_f$ et $[A,B]=AB-BA$. Avec le triplet de Q8, les contributions non nulles au commutateur s’obtiennent par la formule de Leibniz.

$$[D^3,M_f]=3M_{f'}D^2+3M_{f''}D+M_{f'''}.$$

$$[M_fD,D^2]=-2M_{f'}D^2-M_{f''}D.$$

$$[M_fD,M_f]=M_{ff'}.$$

$$[M_{f'},D^2]=-2M_{f''}D-M_{f'''}.$$

Les commutateurs $[D^3,D^2]$ et $[M_{f'},M_f]$ sont nuls. Dans $[T,L]$, le coefficient de $D^2$ s’annule par $3-\frac32\cdot2=0$. Celui de $D$ s’annule par $3-\frac32-\frac34\cdot2=0$. Il reste l’opérateur de multiplication

$$\boxed{TL-LT=M_{\frac14 f'''+\frac32ff'}.}$$

## Bilan

Les intégrations par parties périodiques et l’extraction de la fréquence zéro permettent de déterminer les constantes du mouvement issues des polynômes de degré au plus deux. Le calcul de l’onde progressive se ramène à une identité affine en la valeur du profil. Dans la dernière partie, la mise sous forme différentielle avec toutes les dérivations à droite fait apparaître les annulations du commutateur.
