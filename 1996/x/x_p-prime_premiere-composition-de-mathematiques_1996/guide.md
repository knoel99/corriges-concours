# X P prime — Première composition de mathématiques 1996 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Le problème porte sur l’équation de Korteweg–de Vries, écrite dans l’énoncé sous la forme

$$\partial_t u=\partial_x^3u+6u\,\partial_xu.$$

Les trois parties sont indépendantes. En Q1 à Q3, on exploite la périodicité et deux exponentielles complexes pour construire des quantités indépendantes du temps. La Q4 cherche une onde progressive dont le profil est imposé. La Q5 à la Q10 construisent un opérateur différentiel d’ordre trois dont le commutateur avec $D^2+M_f$ se réduit à une multiplication.

Les questions 1 a) et b), 5 et 6 demandent des identités courtes. Q2 et Q8 sont les étapes où il vaut la peine de détailler les calculs au brouillon. Si l’identification du terme constant en Q2 bloque, la Q4 reste accessible immédiatement. Dans la dernière partie, écrire les compositions dans l’ordre où elles agissent évite les erreurs de signe.

## Première partie

Sur une période, l’intégrale de la dérivée d’une fonction périodique est nulle. Une intégration par parties transfère une dérivée d’un facteur à l’autre en changeant le signe quand les termes aux bornes se compensent. Les exponentielles $e^{ijx}$, pour $j\in\mathbb Z$, s’intègrent à zéro sur $[0,2\pi]$ lorsque $j\ne0$. Dans un produit de sommes d’exponentielles, les fréquences s’additionnent.

### Q1

> [!INDICATION]
> En a) et b), cherchez une primitive à partir de la règle de la chaîne.

> [!INDICATION]
> En c), échangez les rôles des deux dérivées par intégrations par parties. Pour tester la réciproque, essayez une fonction dont les dérivées se répètent au signe près.

#### Solution

**a)** La fonction $u^{k+1}/(k+1)$ est une primitive périodique de $u^k u'$. L’intégrale demandée est donc nulle.

**b)** La fonction $(u^{(n)})^2/2$ est une primitive périodique de $u^{(n)}u^{(n+1)}$. L’intégrale demandée est donc nulle.

**c)** Posons $I_{m,n}(u)=\int_0^{2\pi}u^{(m)}(x)u^{(n)}(x)\,dx$. Par symétrie, on peut supposer $m\ge n$. En posant $g=u^{(n)}$ et $r=m-n$, puis en intégrant par parties $r$ fois, on obtient

$$I_{m,n}(u)=(-1)^r\int_0^{2\pi}g(x)g^{(r)}(x)\,dx.$$

Les termes aux bornes s’annulent par périodicité, et l’intégrale de droite est $I_{m,n}(u)$. Pour $r$ impair, on a donc $I_{m,n}(u)=0$ pour tout $u\in F$.

Pour $r=2s$ pair, prenons $u(x)=\cos x$. Alors $u^{(m)}=(-1)^s u^{(n)}$. La dérivée $u^{(n)}$ est un sinus ou un cosinus au signe près, d’où

$$I_{m,n}(u)=(-1)^s\pi.$$

**L’intégrale s’annule pour tout $u\in F$ exactement lorsque $m-n$ est impair.**
> [!PIEGE]
> Les produits de l’énoncé sont bilinéaires. Introduire une conjugaison changerait l’intégrale et le raisonnement de parité. Pour la réciproque, une seule fonction qui rend l’intégrale non nulle suffit.

### Q2

> [!INDICATION]
> Développez la puissance par le binôme de Newton et repérez quelles fréquences peuvent subsister après intégration.

> [!INDICATION]
> Faites le décompte deux fois, une fois pour chaque terme de la dérivée troisième. Dans chaque cas, résolvez la condition sur l’indice du binôme en utilisant $0\le k\le n$.

#### Solution

Pour $u_p(x)=e^{ix}+e^{-ipx}$, on a

$$u_p^{(3)}(x)=-i e^{ix}+ip^3 e^{-ipx}.$$

Le binôme de Newton donne

$$u_p(x)^n=\sum_{k=0}^n\binom nk e^{i(n-(p+1)k)x}.$$

L’intégration sur $[0,2\pi]$ ne conserve que la fréquence zéro. Dans le produit avec $-ie^{ix}$, elle exige $(p+1)k=n+1$. Puisque $1\le n\le p$, cela impose $n=p$ et $k=1$. Dans le produit avec $ip^3 e^{-ipx}$, elle exige $(p+1)k=n-p$. Cela impose $n=p$ et $k=0$.

**Pour $n<p$, l’intégrale est nulle.** Pour $n=p$, les coefficients des deux contributions constantes sont $-ip$ et $ip^3$. On obtient

$$\boxed{\int_0^{2\pi}u_p(x)^p u_p^{(3)}(x)\,dx=2\pi i(p^3-p).}$$
> [!METHODE]
> Intégrer une somme finie d’exponentielles revient à multiplier son coefficient de fréquence zéro par la longueur de la période. On peut déterminer ce coefficient avant de développer le produit entier. Ici, les deux contributions de fréquence zéro doivent être additionnées, y compris quand $p=1$.

### Q3

> [!INDICATION]
> En a), justifiez la dérivation sous l’intégrale sur un rectangle qui contient le temps d’étude et tout l’intervalle en espace.

> [!INDICATION]
> En b), traitez le terme contenant $u'$ par Q1 a). Pour le terme contenant $u^{(3)}$, testez un polynôme de degré $d$ sur le profil de Q2 dont le paramètre vaut $d$.

> [!INDICATION]
> En c), choisissez des primitives de polynômes admissibles et testez l’indépendance des fonctionnelles sur des fonctions constantes.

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
> [!PIEGE]
> En b), l’annulation est demandée sur tous les profils de $F$. Le profil de test doit être lisse et périodique. Son appartenance à $F$ suffit pour le calcul. En c), être une constante du mouvement signifie que la valeur de la fonctionnelle est constante le long d’une solution. Elle peut prendre des valeurs différentes sur des profils différents.

## Deuxième partie

Une onde progressive dépend d’une seule variable de la forme $x+vt$. Pour une fonction de la variable $y=\beta(x+vt)$, chaque dérivation en espace introduit un facteur $\beta$ et la dérivation en temps introduit un facteur $\beta v$. L’objectif est d’exprimer les dérivées du profil à l’aide du profil lui-même.

### Q4

> [!INDICATION]
> Calculez les dérivées du profil par rapport à son argument. Lorsque le carré de la tangente hyperbolique apparaît, réexprimez-le à l’aide du profil.

> [!INDICATION]
> Après substitution, cherchez un facteur commun que vous pouvez simplifier sur une demi-droite. Utilisez ensuite le fait que le profil y prend plusieurs valeurs.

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
> [!METHODE]
> Pour vérifier le calcul intermédiaire, dérivez $q'=-2q\tanh y$ et utilisez $(\tanh)'=q$. Vous obtenez $q''=4q\tanh^2 y-2q^2$. Remplacez ensuite $\tanh^2 y$ par $1-q$. Pour identifier les paramètres, la division par $q'$ est justifiée sur $]0,+\infty[$. La réciproque se contrôle dans l’équation avant division, ce qui couvre aussi le sommet de l’onde.

## Troisième partie

Une composition $AB$ applique d’abord $B$. Pour calculer un produit comportant des dérivations et des multiplications, on déplace les dérivations vers la droite au moyen de la formule du produit. L’espace $E$ est stable par dérivation, multiplication par une fonction lisse et prise de la primitive qui s’annule assez loin à gauche. Cette dernière propriété fixe la constante d’intégration.

Dans cette partie, $I$ désigne l’identité de $E$. On écrit $D^k$ pour $M_1D^k$ et $M_g$ pour $M_gD^0$.

### Q5

> [!INDICATION]
> Appliquez chacun des deux produits à une fonction arbitraire de $E$. Développez la dérivée du produit $fu$.

#### Solution

Pour $u\in E$, la formule de Leibniz donne $(fu)'-fu'=f'u$. Ainsi

$$\boxed{DM_f-M_fD=M_{f'}.}$$
> [!METHODE]
> Leibniz itérée permet de déplacer toute une puissance de $D$ au-delà d’une multiplication. Pour $m\in\mathbb N$ et $g$ lisse, la formule est
>
> $$D^mM_g=\sum_{k=0}^{m}\binom{m}{k}M_{g^{(k)}}D^{m-k}.$$
>
> Le coefficient binomial compte les choix des $k$ dérivations appliquées à $g$. La formule sert avec $m=2$ en Q9 et avec $m=3$ en Q10.

### Q6

> [!INDICATION]
> Pour $DS$, utilisez le théorème fondamental de l’analyse. Pour $SD$, remplacez la borne $-\infty$ par un point où $u$ et $u'$ sont déjà nulles.

#### Solution

Pour $u\in E$, choisissons $a$ tel que $u$ soit nulle sur $]-\infty,a]$. La dérivation de $\int_a^x u(y)\,dy$ donne $u(x)$, et l’intégration de $u'$ sur le même intervalle donne $u(x)-u(a)$, soit $u(x)$. On a donc

$$\boxed{DS=I.}$$

$$\boxed{SD=I.}$$
> [!PIEGE]
> Sur l’espace de toutes les fonctions lisses, une dérivation suivie d’un choix de primitive peut faire apparaître une constante. Ici, la condition à gauche impose $u(a)=0$ et fixe cette constante.

### Q7

> [!INDICATION]
> Appliquez l’opérateur $D$ à gauche de l’égalité donnée. Essayez de faire apparaître une partie différentielle.

> [!INDICATION]
> Pour chaque produit de droite, regroupez les multiplications situées avant le premier $S$. Comptez les facteurs $S$ présents dans chacun des termes après application de Q5 et Q6.

#### Solution

Composons l’égalité par $D$ à gauche. Les questions 5 et 6 donnent

$$DM_fS=M_f+M_{f'}S.$$

Dans chaque $P_i$, regroupons les facteurs de multiplication qui précèdent le premier $S$. On obtient $P_i=M_gSB$, où $g=1$ si le produit commence par $S$ et où $B$ contient encore au moins un $S$. Par les mêmes identités,

$$DP_i=M_{g'}SB+M_gB.$$

Les deux termes sont intégraux. L’égalité initiale montre alors que $M_f=\sum_i DP_i-M_{f'}S$ est intégral. Comme $M_f$ est différentiel, il est nul d’après l’énoncé. L’unicité de son coefficient d’ordre zéro donne **$f=0$**.
> [!METHODE]
> On peut aussi mesurer l’effet des primitives en évaluant les deux membres sur une fonction concentrée juste avant un point $x_0$. Choisissons une fonction lisse $\chi$ à support dans $]-1,0[$ et d’intégrale $1$, puis posons $u_\varepsilon(y)=\chi((y-x_0)/\varepsilon)$. La valeur de $M_f S u_\varepsilon$ en $x_0$ vaut $\varepsilon f(x_0)$. Chaque fonction intermédiaire s’annule avant $x_0-\varepsilon$. Sur $[x_0-\varepsilon,x_0]$, chaque $S$ multiplie donc la borne uniforme par au plus $\varepsilon$. Les multiplicateurs restent bornés sur $[x_0-1,x_0]$ pour $\varepsilon\le1$. Chaque produit de droite est alors d’ordre $O(\varepsilon^2)$ au point $x_0$. Après division par $\varepsilon$, on retrouve $f(x_0)=0$.

### Q8

> [!INDICATION]
> Dans le développement du carré, commencez par les produits contenant un $D$. Les égalités de Q6 permettent parfois de supprimer un $S$.

> [!INDICATION]
> Pour placer une multiplication à gauche de $S$, composez l’identité de Q5 par $S$ des deux côtés. Regardez combien de facteurs $S$ contient le terme correctif.

> [!INDICATION]
> Isolez d’abord les termes différentiels grâce aux résultats admis. Traitez ensuite le coefficient du terme à un seul $S$ avec Q7.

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
> [!PIEGE]
> L’ordre des facteurs importe même quand les multiplications commutent entre elles. L’identité utilisée dans la preuve permet de réordonner $S M_a$ en gardant la trace du terme à deux primitives. Les équivalences modulo $\mathcal I_2$ s’emploient ici après développement, car une composition à gauche par $D$ peut faire disparaître un facteur $S$.

### Q9

> [!INDICATION]
> Déplacez les deux dérivations de $D^2$ à droite de chaque multiplication. Surveillez les termes où une dérivée tombe sur le coefficient.

> [!INDICATION]
> Simplifiez les produits de puissances de $D$ et $S$. Le résultat admis sur l’intersection des deux classes d’opérateurs permet de justifier l’unicité de $T$.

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
> [!METHODE]
> Pour un terme mis sous la forme $M_g D^jS^k$, la simplification donne une puissance de $D$ si $j\ge k$ et une puissance strictement positive de $S$ si $j<k$. Appliquez ce critère après Leibniz, terme par terme. Dans $D^2M_cS^2$, les deux dérivations doivent atteindre $S^2$ pour produire un terme différentiel.

### Q10

> [!INDICATION]
> Développez le commutateur par bilinéarité. Repérez d’abord les couples d’opérateurs qui commutent.

> [!INDICATION]
> Appliquez Leibniz et regroupez les termes selon la puissance de $D$ à droite. Suivez séparément les contributions du terme $D^3$, du terme en $M_f D$ et du terme en $M_{f'}$.

#### Solution

Notons $L=D^2+M_f$ et $[A,B]=AB-BA$. Avec le triplet de Q8, les contributions non nulles au commutateur s’obtiennent par la formule de Leibniz.

$$[D^3,M_f]=3M_{f'}D^2+3M_{f''}D+M_{f'''}.$$

$$[M_fD,D^2]=-2M_{f'}D^2-M_{f''}D.$$

$$[M_fD,M_f]=M_{ff'}.$$

$$[M_{f'},D^2]=-2M_{f''}D-M_{f'''}.$$

Les commutateurs $[D^3,D^2]$ et $[M_{f'},M_f]$ sont nuls. Dans $[T,L]$, le coefficient de $D^2$ s’annule par $3-\frac32\cdot2=0$. Celui de $D$ s’annule par $3-\frac32-\frac34\cdot2=0$. Il reste l’opérateur de multiplication

$$\boxed{TL-LT=M_{\frac14 f'''+\frac32ff'}.}$$
> [!METHODE]
> Le contrôle se fait à chaque ordre. Une fois les contributions en $D^2$ et en $D$ annulées, relisez uniquement les termes de multiplication. Un test rapide consiste à prendre $f$ constante. Les coefficients sont alors constants, les opérateurs commutent et la formule finale donne bien zéro.

## Bilan

Q1 et Q2 constituent deux réflexes pour les intégrales périodiques. Une dérivée totale s’élimine à l’aide des bornes. Dans un développement exponentiel, il suffit de repérer la fréquence zéro. Q3 montre comment choisir un profil de test qui isole le coefficient dominant d’un polynôme.

Pour une onde progressive comme en Q4, refaites les dérivations en distinguant l’argument du profil et les variables $(t,x)$. Sur une copie, l’identification des paramètres et la vérification de la réciproque répondent à deux étapes distinctes du raisonnement.

La formule de Leibniz et le théorème fondamental de l’analyse suffisent pour reconstruire les calculs d’opérateurs des Q7 à Q10. Si l’on prend $f(x)=u(t,x)$ à temps fixé pour une solution de l’équation du sujet, la combinaison $f^{(3)}+6ff'$ qui apparaît dans $4[T,L]$ est précisément $\partial_t u(t,\cdot)$. Ce lien explique la présence du même terme différentiel et du même terme quadratique aux deux extrémités du problème.
