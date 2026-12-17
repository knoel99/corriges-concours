# X PC — Deuxième composition de mathématiques 1998 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures, sans calculatrice, étudie le mouvement d'une boule ponctuelle dans le disque unité. La première partie établit la loi des chocs élastiques et le critère de périodicité. La deuxième traite des chocs inélastiques, de leur accumulation en temps fini et des moyennes temporelles après le passage au mouvement circulaire. La troisième revient aux chocs élastiques et détermine l'adhérence d'une trajectoire non périodique à partir des sous-groupes additifs de $\mathbb R$.

## Première partie — Billard circulaire à réflexion élastique

### Q1

#### Solution

**a)** On identifie les vecteurs du plan à leurs affixes. Au point d'affixe $z_n$, les vecteurs unitaires radial sortant et tangent direct ont pour affixes $z_n$ et $iz_n$. Si $v_n$ est la vitesse au départ de $M_n$, ses composantes dans cette base sont les parties réelle et imaginaire de $v_n/z_n$. L'angle $\alpha$ étant orienté de $\overrightarrow{M_0O}$ vers la vitesse initiale, on a $v_0=-z_0e^{i\alpha}$.

Au premier départ, $\operatorname{Re}(v_0/z_0)=-\cos\alpha<0$. Pour tout départ à composante radiale entrante, le vol issu de $M_n$ atteint de nouveau le cercle au temps de parcours $\Delta_n$, racine strictement positive de $|z_n+\Delta_n v_n|^2=1$. En développant le carré du module, on obtient

$$
\Delta_n=-\frac{2\operatorname{Re}(v_n/z_n)}{|v_n|^2}.
$$

À l'arrivée, $z_{n+1}=z_n+\Delta_n v_n$. Puisque $|z_{n+1}|=1$, la vitesse entrante exprimée dans la base au point $M_{n+1}$ vérifie

$$
\frac{v_n}{z_{n+1}}=\frac{v_n}{z_n}+\Delta_n |v_n|^2.
$$

La composante tangentielle garde donc sa valeur pendant le vol et la composante radiale change de signe entre les deux extrémités de la corde. La réflexion élastique inverse de nouveau cette dernière, d'où $v_{n+1}/z_{n+1}=v_n/z_n$. Par récurrence, $v_n=-z_ne^{i\alpha}$ et $\Delta_n=2\cos\alpha$. Ainsi

$$
\frac{z_{n+1}}{z_n}=1-2\cos\alpha\,e^{i\alpha}.
$$

Comme $2\cos\alpha=e^{i\alpha}+e^{-i\alpha}$, ce quotient vaut $-e^{2i\alpha}$. On obtient

$$
\boxed{\beta=\pi+2\alpha}
$$

et, par itération,

$$
\boxed{z_n=z_0e^{in\beta}}.
$$

L'intervalle imposé à $\alpha$ donne bien $\beta\in]0,2\pi[$.

**b)** La vitesse a pour module $1$. Chaque corde a pour longueur $|e^{i\beta}-1|$, soit $2\sin(\beta/2)$, donc le temps de parcours d'une corde vaut

$$
\boxed{\tau=2\cos\alpha}.
$$

Le $n$-ième choc a lieu à l'instant $\boxed{n\tau}$.

**c)** Pour $t\geq 0$, posons $n=\lfloor t/\tau\rfloor$ et $\lambda=t/\tau-n$. Le mouvement est uniforme sur la corde de $M_n$ à $M_{n+1}$, donc

$$
\boxed{z(t)=z_0e^{in\beta}\bigl(1-\lambda+\lambda e^{i\beta}\bigr)}.
$$

Cette expression donne $z_n$ quand $t=n\tau$.

### Q2

#### Solution

**a)** Si $P>0$ est une période, $z(P)=z_0$ appartient au bord. À l'intérieur de chaque corde, le module de $z(t)$ est strictement inférieur à $1$, car ses extrémités sont distinctes. Il existe donc un entier $q\geq 1$ tel que $P=q\tau$. Il faut alors $e^{iq\beta}=1$. Réciproquement, cette égalité suffit pour que $q\tau$ soit une période, d'après Q1c.

Comme $\beta/(2\pi)=1/2+\alpha/\pi$, le mouvement est **périodique exactement lorsque $\alpha/\pi\in\mathbb Q$**. Si $\beta/(2\pi)=p/q$ avec $p,q$ premiers entre eux et $q>0$, le plus petit entier positif qui convient est $q$. La période minimale est

$$
\boxed{P_{\min}=2q\cos\alpha}.
$$

**b)** En cas de périodicité, la trajectoire est la réunion des $q$ segments $[M_j,M_{j+1}]$ pour $0\leq j<q$. Chaque segment est fermé et leur réunion est finie. **La trajectoire est fermée.**

## Deuxième partie — Billard circulaire à réflexion inélastique

### Q3

#### Solution

**a)** On pose $T_0=0$ et $s=\sin\alpha>0$. Écrivons $v_n/z_n=-r_n-is_n$, où $r_n>0$ désigne la valeur absolue de la composante radiale au départ. Initialement, $r_0=\cos\alpha$ et $s_0=s$. La relation obtenue en Q1a pour le vol donne $v_n/z_{n+1}=r_n-is_n$. Avec le coefficient de restitution $f$, le départ suivant vérifie $r_{n+1}=fr_n$ et $s_{n+1}=s_n$. On en déduit

$$
r_n=f^n\cos\alpha.
$$

On a donc $v_n/z_n=-r_n-is$ et, par lecture de l'angle par rapport à la direction radiale entrante,

$$
\frac{\pi}{2}-\alpha_n=\arctan\left(\frac{r_n}{s}\right).
$$

Comme $\arctan x\leq x$ pour $x\geq 0$, il vient

$$
|2\alpha_n-\pi|\leq 2 f^n\cot\alpha.
$$

La série géométrique de raison $f$ converge. **La série de terme général $2\alpha_n-\pi$ converge absolument.**

**b)** La direction du vol issu de $M_n$ est celle de $-z_ne^{i\alpha_n}$. Le quotient des affixes aux extrémités de la corde se calcule comme en Q1a, puisque changer le module de la vitesse laisse la corde inchangée. En prenant l'incrément angulaire dans $]-\pi,0[$, on obtient

$$
\frac{z_{n+1}}{z_n}=e^{i(2\alpha_n-\pi)}.
$$

En multipliant ces relations et en utilisant Q3a, on obtient la convergence de $(z_n)$ vers

$$
\boxed{Z=z_0\exp\left(i\sum_{j=0}^{\infty}(2\alpha_j-\pi)\right)}.
$$

En particulier, $|Z|=1$.

**c)** D'après la formule du temps de parcours en Q1a,

$$
T_{n+1}-T_n=\frac{2r_n}{r_n^2+s^2}.
$$

Ce terme est strictement positif et majoré par $2f^n\cos\alpha/s^2$. La suite $(T_n)$ croît donc vers le temps fini

$$
\boxed{T=\sum_{n=0}^{\infty}\frac{2r_n}{r_n^2+s^2}}.
$$

Pour $t\in[T_n,T_{n+1}]$, la distance $|z(t)-z_n|$ est majorée par la longueur de la corde, qui vaut $2r_n/\sqrt{r_n^2+s^2}$. Cette borne tend vers zéro. Avec $z_n\to Z$, on a $z(t)\to Z$ quand $t\to T^-$, d'où **$z(T)=Z$ par continuité**.

### Q4

#### Solution

**a)** La troisième condition imprimée porte sur $n\in\mathbb N^*$. Elle laisse donc libres les valeurs sur $]0,T_1[$. Modifier la valeur de $W$ en un point de cet intervalle préserve les conditions imprimées. L'unicité annoncée exige de fixer aussi la vitesse sur le premier vol, ce que fait l'ajout de $n=0$ dans la troisième condition avec $T_0=0$.

Avec cette précision, l'affixe $w(t)$ de $W(t)$ vaut $v_n$ pour $T_n\leq t<T_{n+1}$. D'après Q3, $v_n=z_n(-r_n-is)$, avec $r_n\to0$ et $z_n\to Z$. On obtient le prolongement continu en $T$ en posant

$$
\boxed{w(T)=-isZ}.
$$

Ce prolongement est unique, et la valeur en $T$ est imposée même avec la condition imprimée.

**b)** À l'instant $T$, la vitesse est tangente au cercle, de module $s$. Dans le modèle usuel de contact sans frottement, l'action du bord est radiale. Ainsi le moment cinétique par unité de masse $L=\operatorname{Im}(\overline z v)$ est conservé. En vol, $v$ est constant. Au choc, seule la composante radiale change. En contact continu, une force radiale a un moment nul. La norme de la vitesse est constante en vol, décroît ou reste constante au choc et reste constante en contact, où la réaction est perpendiculaire à la vitesse.

À partir de $T$, on a donc $L=-s$ et $|v|\leq s$. Comme $|z|\leq 1$ et $|\operatorname{Im}(\overline z v)|\leq |z||v|$, les deux bornes sont saturées. Ainsi $|z|=1$ et $v=-isz$. **La boule parcourt le bord dans le sens horaire, à la vitesse constante $\sin\alpha$.**

**c)** L'équation $z'(t)=-isz(t)$, avec la valeur initiale $z(T)$, donne pour $t\geq T$

$$
\boxed{z(t)=z(T)\exp\bigl(-i\sin\alpha\,(t-T)\bigr)}.
$$

L'accélération de ce mouvement est $-s^2z(t)$, dirigée vers le centre comme la réaction du bord.

### Q5

#### Solution

**a)** On pose $h(\tau)=g(\theta(\tau))$ et $B=\max_{[0,2\pi]}|g|$. Par périodicité, $|h|\leq B$. Pour $t>T$, on sépare l'intégrale au temps $T$ et on obtient

$$
\frac{1}{t}\int_0^t h(\tau)\,d\tau-\frac{1}{t-T}\int_T^t h(\tau)\,d\tau=\frac{1}{t}\int_0^T h(\tau)\,d\tau-\frac{T}{t(t-T)}\int_T^t h(\tau)\,d\tau.
$$

La valeur absolue du membre de droite est au plus $2BT/t$. **La différence des deux moyennes tend vers zéro.**

**b)** D'après Q4c et la continuité de l'argument, $\theta(t)=\theta(T)-s(t-T)$ pour $t\geq T$. La fonction $h$ est donc périodique sur cet intervalle de période $P=2\pi/s$. Sa moyenne sur un tour vaut

$$
\frac{1}{P}\int_T^{T+P}h(\tau)\,d\tau=\frac{1}{2\pi}\int_{\theta(T)-2\pi}^{\theta(T)}g(u)\,du.
$$

Par périodicité de $g$, cette moyenne est $\mu=\frac{1}{2\pi}\int_0^{2\pi}g(u)\,du$. Écrivons $t-T=mP+r$ avec $0\leq r<P$. Les $m$ tours complets donnent une intégrale $mP\mu$. Le morceau restant a une intégrale majorée en valeur absolue par $PB$. Comme $mP/(t-T)\to1$, la moyenne sur $[T,t]$ tend vers $\mu$. Q5a donne finalement

$$
\boxed{\lim_{t\to+\infty}\frac{1}{t}\int_0^t g(\theta(\tau))\,d\tau=\frac{1}{2\pi}\int_0^{2\pi}g(u)\,du}.
$$

## Troisième partie — Réflexion élastique, points adhérents aux trajectoires non périodiques

### Q6

#### Solution

**a)** Puisque $G\ne\{0\}$, il contient un élément non nul et son opposé. L'un d'eux est dans $G^+$. Comme $G^+$ est minoré par $0$, sa borne inférieure $a$ existe.

**b)** Supposons $a>0$. Il existe $u\in G^+$ tel que $a\leq u<2a$. Si $u>a$, la définition de la borne inférieure fournit $v\in G^+$ tel que $a\leq v<u$. Alors $u-v$ est dans $G^+$ et strictement inférieur à $a$, ce qui est impossible. Ainsi $a=u\in G$ et $a\mathbb Z\subset G$.

Pour $x\in G$, prenons $m=\lfloor x/a\rfloor$. Le reste $x-ma$ appartient à $G$ et à $[0,a[$, donc il est nul. On conclut

$$
\boxed{G=a\mathbb Z}.
$$

**c)** Supposons $a=0$. Pour tout $n\geq1$, il existe $u_n\in G^+$ avec $0<u_n<1/n$, donc $0$ est adhérent à $G^+$. Pour tout $x\in\mathbb R$, posons $x_n=\lfloor x/u_n\rfloor u_n$. Ce multiple entier de $u_n$ est dans $G$ et vérifie $0\leq x-x_n<u_n$. Ainsi $x_n\to x$ et **tout réel est adhérent à $G$**.

### Q7

#### Solution

**a)** $H_\beta=\beta\mathbb Z+2\pi\mathbb Z$ est un sous-groupe additif contenant $\beta$ et $2\pi$. S'il était de la forme $a\mathbb Z$ avec $a>0$, on aurait $\beta=ma$ et $2\pi=pa$ pour des entiers $m$ et $p$ avec $p\ne0$. Cela donnerait $\beta/\pi=2m/p$, contraire à l'hypothèse. D'après Q6, $H_\beta^+$ a donc pour borne inférieure $0$ et **tout réel est adhérent à $H_\beta$**.

**b)** On a $H_\beta^+=S_\beta\cup S'_\beta$, en distinguant le signe du coefficient entier de $\beta$. Une suite de $H_\beta^+$ tend vers $0$ d'après Q6c. L'un des deux ensembles contient une infinité de ses termes. **Le point $0$ est adhérent à $S_\beta$ ou à $S'_\beta$.**

**c)** Soit $u_n=-k_n\beta+2\ell_n\pi\in S'_\beta$ avec $u_n\to0$. Si les $k_n$ étaient bornés, les $\ell_n$ le seraient aussi par l'égalité $2\ell_n\pi=u_n+k_n\beta$. Les $u_n$ appartiendraient alors à un ensemble fini de réels strictement positifs, ce qui contredit leur convergence vers $0$.

Toute queue de $(k_n)$ est donc non bornée. On peut extraire des indices croissants $(n_j)$ tels que $k_{n_{j+1}}>k_{n_j}$ et $u_{n_{j+1}}<u_{n_j}$. En effet, la seconde inégalité est vérifiée sur une queue de la suite car $u_{n_j}>0$. Alors

$$
u_{n_j}-u_{n_{j+1}}=(k_{n_{j+1}}-k_{n_j})\beta+2(\ell_{n_j}-\ell_{n_{j+1}})\pi.
$$

Cette différence est strictement positive, son coefficient de $\beta$ est un entier positif et elle tend vers $0$. **On a construit une suite de $S_\beta$ qui tend vers $0$.**

**d)** Les deux questions précédentes donnent dans tous les cas une suite $(s_n)$ de $S_\beta$ convergeant vers $0$. Pour $x>0$, posons $m_n=\lfloor x/s_n\rfloor+1$. Le produit $m_ns_n$ appartient à $S_\beta$, car un multiple entier strictement positif d'un élément de $S_\beta$ vérifie encore ses conditions de définition. On a $0<m_ns_n-x\leq s_n$, d'où $m_ns_n\to x$. **Tout réel positif ou nul est adhérent à $S_\beta$.**

### Q8

#### Solution

**a)** D'après Q2, $\beta/\pi$ est irrationnel. Pour $z\in\Gamma$, choisissons un argument $\gamma>0$ de $z/z_0$. D'après Q7d, il existe une suite $k_n\beta+2\ell_n\pi$ dans $S_\beta$ qui converge vers $\gamma$, avec $k_n\in\mathbb N$. En exponentiant et en multipliant par $z_0$, on trouve **$z_{k_n}\to z$**.

**b)** Pour $0\leq\lambda\leq1$, soit $w_\lambda=(1-\lambda)z_0+\lambda z_1$. D'après Q1a,

$$
|w_\lambda|^2=\cos^2(\beta/2)+(2\lambda-1)^2\sin^2(\beta/2).
$$

Le module le long de la première corde prend donc toutes les valeurs de $|\cos(\beta/2)|=|\sin\alpha|$ à $1$. Fixons $z\in C_\alpha$ et choisissons $\lambda$ tel que $|w_\lambda|=|z|$. Comme $\alpha=0$ donnerait un mouvement périodique, $|\sin\alpha|>0$. L'affixe $z_0z/w_\lambda$ est bien définie et appartient à $\Gamma$.

Par Q8a, il existe des entiers $k_n\geq0$ tels que $z_{k_n}\to z_0z/w_\lambda$. Posons $t_n=(k_n+\lambda)\tau$. La corde issue de $M_{k_n}$ est l'image de la première par la rotation de facteur $e^{ik_n\beta}$, avec le même temps de parcours. On a donc, même si $\lambda=1$,

$$
z(t_n)=\frac{z_{k_n}}{z_0}w_\lambda.
$$

Ainsi **$z(t_n)\to z$**.

**c)** Notons $\mathcal T$ la trajectoire issue de $M_0$. Toute corde est une rotation de la corde initiale, dont le module reste entre $|\sin\alpha|$ et $1$. La couronne fermée $C_\alpha$ de ces deux rayons contient donc l'adhérence de $\mathcal T$. Q8b donne l'inclusion inverse, d'où

$$
\boxed{\overline{\mathcal T}=C_\alpha}.
$$

## Bilan

Le pas angulaire des chocs élastiques gouverne le retour périodique et la densité des impacts non périodiques. Dans le cas inélastique, la composante tangentielle se conserve et la composante radiale s'amortit géométriquement. Les chocs s'accumulent en temps fini et le mouvement circulaire qui suit donne la moyenne angulaire demandée. Dans le cas élastique non périodique, la densité des impacts entraîne celle des cordes dans la couronne entière.
