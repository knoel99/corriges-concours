# X PC — Deuxième composition de mathématiques 1998 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures, sans calculatrice, étudie le mouvement d'une boule ponctuelle dans le disque unité. La première partie établit la loi des chocs élastiques et le critère de périodicité. La deuxième traite des chocs inélastiques, de leur accumulation en temps fini et des moyennes temporelles après le passage au mouvement circulaire. La troisième revient aux chocs élastiques et détermine l'adhérence d'une trajectoire non périodique à partir des sous-groupes additifs de $\mathbb R$.

Commencez par les calculs de Q1 et les critères de Q2. Ils donnent des outils pour la suite, en particulier la durée d'un vol et la loi de changement des composantes de vitesse. Q3 et Q4 demandent de suivre séparément les instants, les positions et les vitesses. Q6 se traite avec la seule définition d'une borne inférieure et peut être abordée indépendamment de la deuxième partie. Les passages les plus délicats sont le prolongement en Q4 et le contrôle du signe des indices en Q7c.

Cherchez chaque sous-question avant d'ouvrir son indication. Pour Q7 et Q8, gardez les résultats intermédiaires à portée de main. La preuve finale utilise successivement la densité d'un sous-groupe, celle des impacts à indices positifs ou nuls, puis les rotations de la corde initiale.

## Première partie — Billard circulaire à réflexion élastique

**Rappel de cours.** La multiplication par une affixe de module $1$ est une rotation. En divisant une vitesse par l'affixe du point d'impact, on la ramène dans le repère où l'axe réel est radial sortant et l'axe imaginaire tangent direct. La formule $|a+b|^2=|a|^2+2\operatorname{Re}(\overline a b)+|b|^2$ sert à déterminer le temps de vol.

### Q1

> [!INDICATION]
> En a), écrivez l'affixe de la vitesse initiale à partir de celle du vecteur $\overrightarrow{M_0O}$. Utilisez l'intersection de la droite de vol avec le cercle pour comparer les composantes de vitesse aux deux extrémités de la corde.

> [!INDICATION]
> Pour calculer la durée en b), reliez la longueur de la corde au module de la vitesse. En c), la partie entière du rapport du temps écoulé à une durée de vol donne le numéro de la corde à utiliser.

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

L'intervalle imposé à $\alpha$ donne bien $\beta\in]0,2\pi[$. Si $\alpha>0$, la composante tangentielle de la vitesse est négative dans le repère direct. Le déplacement angulaire vu dans le sens horaire est alors représenté par $\beta-2\pi$, qui appartient à $]-\pi,0[$.

**b)** La vitesse a pour module $1$. Chaque corde a pour longueur $|e^{i\beta}-1|$, soit $2\sin(\beta/2)$, donc le temps de parcours d'une corde vaut

$$
\boxed{\tau=2\cos\alpha}.
$$

Le $n$-ième choc a lieu à l'instant $\boxed{n\tau}$.

**c)** Pour $t\geq 0$, posons $n=\lfloor t/\tau\rfloor$ et $\lambda=t/\tau-n$. Le mouvement est uniforme sur la corde de $M_n$ à $M_{n+1}$, donc

$$
\boxed{z(t)=z_0e^{in\beta}\bigl(1-\lambda+\lambda e^{i\beta}\bigr)}.
$$

Cette expression donne $z_n$ quand $t=n\tau$. En approchant un impact par le vol précédent, $\lambda$ tend vers $1$ et la position tend vers l'extrémité de cette corde. Au début du vol suivant, $\lambda$ revient à $0$ et la position est encore ce même point.

> [!METHODE]
> Paramétrez un vol par la fraction du temps déjà écoulée sur la corde. À vitesse constante, c'est aussi la fraction de la longueur déjà parcourue. Les coefficients $1-\lambda$ et $\lambda$ donnent directement le point de départ pour $\lambda=0$ et le point d'arrivée pour $\lambda=1$.

### Q2

> [!INDICATION]
> En a), une période doit ramener la boule au point du bord d'où elle est partie. Repérez tous les instants où la boule est sur le bord, puis traduisez le retour en congruence angulaire.

> [!INDICATION]
> En b), représentez la trajectoire parcourue sur une seule période comme un assemblage de segments. Utilisez un résultat de stabilité des parties fermées.

#### Solution

**a)** Si $P>0$ est une période, $z(P)=z_0$ appartient au bord. À l'intérieur de chaque corde, le module de $z(t)$ est strictement inférieur à $1$, car ses extrémités sont distinctes. Il existe donc un entier $q\geq 1$ tel que $P=q\tau$. Il faut alors $e^{iq\beta}=1$. Réciproquement, cette égalité suffit pour que $q\tau$ soit une période, d'après Q1c.

Comme $\beta/(2\pi)=1/2+\alpha/\pi$, le mouvement est **périodique exactement lorsque $\alpha/\pi\in\mathbb Q$**. Si $\beta/(2\pi)=p/q$ avec $p,q$ premiers entre eux et $q>0$, le plus petit entier positif qui convient est $q$. La période minimale est

$$
\boxed{P_{\min}=2q\cos\alpha}.
$$

**b)** En cas de périodicité, la trajectoire est la réunion des $q$ segments $[M_j,M_{j+1}]$ pour $0\leq j<q$. Chaque segment est fermé et leur réunion est finie. **La trajectoire est fermée.**

> [!PIEGE]
> Réduisez la fraction $\beta/(2\pi)$ avant de lire la période. Une fraction non réduite donne un instant de retour qui peut correspondre à plusieurs périodes. Le cas $\alpha=0$ fournit un contrôle simple. La boule revient à son point de départ après avoir parcouru deux diamètres successifs.

## Deuxième partie — Billard circulaire à réflexion inélastique

**Rappel de cours.** Pour montrer la convergence absolue d'une série, on peut comparer les valeurs absolues de ses termes à une suite géométrique de raison dans $]0,1[$. Pour établir une limite de trajectoire à partir des points de choc, il faut aussi contrôler tout ce qui se passe entre deux chocs. Ici, la longueur de la corde donne un contrôle uniforme de la position pendant le vol.

### Q3

> [!INDICATION]
> En a), reprenez les composantes radiale et tangentielle du calcul de Q1a. Repérez celle qui change à chaque choc, puis exprimez le complémentaire de $\alpha_n$ à l'aide d'un rapport de composantes.

> [!INDICATION]
> En b), multipliez les rotations successives et regardez la somme de leurs angles. Pour choisir les représentants, partez des termes de la série étudiée en a).

> [!INDICATION]
> En c), faites deux estimations. Majorez d'abord chaque durée de vol, puis bornez la distance entre la boule et le dernier point d'impact pendant le vol.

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

On obtient la majoration de l'arctangente en intégrant sa dérivée $1/(1+x^2)$, majorée par $1$ sur $\mathbb R_+$. La série géométrique de raison $f$ converge. **La série de terme général $2\alpha_n-\pi$ converge absolument.**

**b)** La direction du vol issu de $M_n$ est celle de $-z_ne^{i\alpha_n}$. Le quotient des affixes aux extrémités de la corde se calcule comme en Q1a, puisque changer le module de la vitesse laisse la corde inchangée. En prenant l'incrément angulaire dans $]-\pi,0[$, on obtient

$$
\frac{z_{n+1}}{z_n}=e^{i(2\alpha_n-\pi)}.
$$

En multipliant ces relations et en utilisant Q3a, on obtient la convergence de $(z_n)$ vers

$$
\boxed{Z=z_0\exp\left(i\sum_{j=0}^{\infty}(2\alpha_j-\pi)\right)}.
$$

En particulier, $|Z|=1$. Pour appliquer la continuité de l'exponentielle, on utilise la convergence de la somme réelle des incréments choisis. Ici, ajouter un tour complet à chacun de ces incréments laisserait les rotations intactes, mais ferait diverger la série des angles.

**c)** D'après la formule du temps de parcours en Q1a,

$$
T_{n+1}-T_n=\frac{2r_n}{r_n^2+s^2}.
$$

Ce terme est strictement positif et majoré par $2f^n\cos\alpha/s^2$. La suite $(T_n)$ croît donc vers le temps fini

$$
\boxed{T=\sum_{n=0}^{\infty}\frac{2r_n}{r_n^2+s^2}}.
$$

Pour $t\in[T_n,T_{n+1}]$, la distance $|z(t)-z_n|$ est majorée par la longueur de la corde, qui vaut $2r_n/\sqrt{r_n^2+s^2}$. Cette borne tend vers zéro. Avec $z_n\to Z$, on a $z(t)\to Z$ quand $t\to T^-$, d'où **$z(T)=Z$ par continuité**.

> [!METHODE]
> La convergence des positions aux chocs et celle des instants se prouvent par deux séries distinctes. Même après les avoir établies, contrôlez la trajectoire sur chaque intervalle entier. La majoration par la longueur de la corde conclut pour les temps quelconques qui tendent vers $T$.

### Q4

> [!INDICATION]
> En a), repérez les intervalles où les conditions fixent $W$, puis examinez ce qui se passe près de l'instant d'accumulation. Appliquez les limites de Q3 à la vitesse exprimée dans le repère du bord.

> [!INDICATION]
> En b), comparez le module du moment cinétique au produit de la distance au centre et de la vitesse. Étudiez l'effet d'une réaction radiale du bord sur le moment cinétique et sur l'énergie.

> [!INDICATION]
> En c), traduisez par multiplication complexe le lien entre la vitesse tangentielle et l'affixe de la position. Résolvez l'équation différentielle obtenue.

#### Solution

**a)** La troisième condition imprimée porte sur $n\in\mathbb N^*$. Elle laisse donc libres les valeurs sur $]0,T_1[$. Modifier la valeur de $W$ en un point de cet intervalle préserve les conditions imprimées. L'unicité annoncée exige de fixer aussi la vitesse sur le premier vol, ce que fait l'ajout de $n=0$ dans la troisième condition avec $T_0=0$.

Avec cette précision, l'affixe $w(t)$ de $W(t)$ vaut $v_n$ pour $T_n\leq t<T_{n+1}$. D'après Q3, $v_n=z_n(-r_n-is)$, avec $r_n\to0$ et $z_n\to Z$. On obtient le prolongement continu en $T$ en posant

$$
\boxed{w(T)=-isZ}.
$$

Ce prolongement est unique, et la valeur en $T$ est imposée même avec la condition imprimée. Pour voir la continuité au temps d'accumulation, fixons un rang $N$. Pour $T_N\leq t<T$, l'affixe $w(t)$ est l'un des $v_n$ de rang $n\geq N$. La convergence de $(v_n)$ suffit donc à contrôler $w(t)$ partout près de $T$, y compris aux instants de choc.

**b)** À l'instant $T$, la vitesse est tangente au cercle, de module $s$. Dans le modèle usuel de contact sans frottement, l'action du bord est radiale. Ainsi le moment cinétique par unité de masse $L=\operatorname{Im}(\overline z v)$ est conservé. En vol, $v$ est constant. Au choc, seule la composante radiale change. En contact continu, une force radiale a un moment nul. La norme de la vitesse est constante en vol, décroît ou reste constante au choc et reste constante en contact, où la réaction est perpendiculaire à la vitesse.

À partir de $T$, on a donc $L=-s$ et $|v|\leq s$. Comme $|z|\leq 1$ et $|\operatorname{Im}(\overline z v)|\leq |z||v|$, les deux bornes sont saturées. Ainsi $|z|=1$ et $v=-isz$. **La boule parcourt le bord dans le sens horaire, à la vitesse constante $\sin\alpha$.**

Une trajectoire libre issue de $Z$ avec la vitesse $-isZ$ aurait pour affixe $Z(1-isu)$ après une durée $u>0$. Son module au carré serait $1+s^2u^2$, supérieur à $1$. Le contact continu avec réaction normale rend possible le mouvement dans le disque. Dans l'argument par les inégalités, la saturation de $|L|\leq |z||v|$ force la direction tangentielle et le signe $L<0$ impose le sens de parcours.

**c)** L'équation $z'(t)=-isz(t)$, avec la valeur initiale $z(T)$, donne pour $t\geq T$

$$
\boxed{z(t)=z(T)\exp\bigl(-i\sin\alpha\,(t-T)\bigr)}.
$$

L'accélération de ce mouvement est $-s^2z(t)$, dirigée vers le centre comme la réaction du bord.

### Q5

> [!INDICATION]
> En a), coupez l'intégrale au temps $T$. Il reste à estimer la contribution du premier intervalle et l'effet du changement de dénominateur sur le second.

> [!INDICATION]
> En b), exploitez la vitesse angulaire constante pour identifier une période temporelle de l'intégrande après le passage au mouvement circulaire. Décomposez la durée d'observation en tours complets et en un reste.

#### Solution

**a)** L'énoncé fournit un argument continu $\theta$. Avant $T$, la droite qui porte la corde issue de $M_n$ est à distance $\sin\alpha_n$ du centre, car elle fait l'angle aigu $\alpha_n$ avec le rayon entrant en son point de départ. Cette distance est au moins $s>0$. Le moment cinétique par unité de masse sur la corde vaut $-s$, donc l'argument y décroît. Sa variation totale sur la corde vaut $2\alpha_n-\pi$. La convergence absolue de la série de ces variations permet de prolonger l'argument en $T$. Le mouvement reste ensuite sur le cercle.

On pose $h(\tau)=g(\theta(\tau))$ et $B=\max_{[0,2\pi]}|g|$. Par périodicité, $|h|\leq B$. Pour $t>T$, on sépare l'intégrale au temps $T$ et on obtient

$$
\frac{1}{t}\int_0^t h(\tau)\,d\tau-\frac{1}{t-T}\int_T^t h(\tau)\,d\tau=\frac{1}{t}\int_0^T h(\tau)\,d\tau-\frac{T}{t(t-T)}\int_T^t h(\tau)\,d\tau.
$$

La valeur absolue du membre de droite est au plus $2BT/t$. **La différence des deux moyennes tend vers zéro.**

La première contribution vient d'un intervalle de durée fixe $T$. La seconde vient uniquement de l'écart entre les dénominateurs. En la majorant, la longueur $t-T$ de l'intervalle d'intégration se simplifie avec le facteur $t-T$ au dénominateur.

**b)** D'après Q4c, $\theta(t)-\theta(T)+s(t-T)$ est un multiple entier de $2\pi$. Cette expression est continue et vaut zéro en $T$. Elle reste donc nulle, ce qui donne $\theta(t)=\theta(T)-s(t-T)$ pour $t\geq T$. La fonction $h$ est donc périodique sur cet intervalle de période $P=2\pi/s$. Sa moyenne sur un tour vaut

$$
\frac{1}{P}\int_T^{T+P}h(\tau)\,d\tau=\frac{1}{2\pi}\int_{\theta(T)-2\pi}^{\theta(T)}g(u)\,du.
$$

Par périodicité de $g$, cette moyenne est $\mu=\frac{1}{2\pi}\int_0^{2\pi}g(u)\,du$. Écrivons $t-T=mP+r$ avec $0\leq r<P$. Les $m$ tours complets donnent une intégrale $mP\mu$. Le morceau restant a une intégrale majorée en valeur absolue par $PB$. Comme $mP/(t-T)\to1$, la moyenne sur $[T,t]$ tend vers $\mu$. Q5a donne finalement

$$
\boxed{\lim_{t\to+\infty}\frac{1}{t}\int_0^t g(\theta(\tau))\,d\tau=\frac{1}{2\pi}\int_0^{2\pi}g(u)\,du}.
$$

## Troisième partie — Réflexion élastique, points adhérents aux trajectoires non périodiques

**Rappel de cours.** Un sous-groupe additif contient les opposés et les différences de ses éléments, donc aussi tous leurs multiples entiers. Si un ensemble non vide a pour borne inférieure $a$, il possède, pour tout $\varepsilon>0$, un élément situé dans $[a,a+\varepsilon[$. La partie entière permet ensuite d'approcher un réel par un multiple d'un petit pas avec une erreur inférieure à ce pas.

### Q6

> [!INDICATION]
> En a), partez d'un élément non nul de $G$ et utilisez son opposé pour obtenir un élément positif.

> [!INDICATION]
> En b), cherchez un élément positif strictement inférieur à $2a$. S'il dépasse la borne inférieure, comparez-le à une valeur plus petite et utilisez la stabilité par différence.

> [!INDICATION]
> En c), choisissez de petits éléments positifs et utilisez leurs multiples entiers pour encadrer un réel fixé. Pensez à une construction qui fonctionne aussi pour un réel négatif.

#### Solution

**a)** Puisque $G\ne\{0\}$, il contient un élément non nul et son opposé. L'un d'eux est dans $G^+$. Comme $G^+$ est minoré par $0$, sa borne inférieure $a$ existe. On dispose à ce stade d'une borne inférieure réelle. Le cas $a>0$ demande d'établir qu'elle appartient elle-même au groupe.

**b)** Supposons $a>0$. Il existe $u\in G^+$ tel que $a\leq u<2a$. Si $u>a$, la définition de la borne inférieure fournit $v\in G^+$ tel que $a\leq v<u$. Alors $u-v$ est dans $G^+$ et strictement inférieur à $a$, ce qui est impossible. Ainsi $a=u\in G$ et $a\mathbb Z\subset G$.

Pour $x\in G$, prenons $m=\lfloor x/a\rfloor$. Le reste $x-ma$ appartient à $G$ et à $[0,a[$, donc il est nul. On conclut

$$
\boxed{G=a\mathbb Z}.
$$

**c)** Supposons $a=0$. Pour tout $n\geq1$, il existe $u_n\in G^+$ avec $0<u_n<1/n$, donc $0$ est adhérent à $G^+$. Pour tout $x\in\mathbb R$, posons $x_n=\lfloor x/u_n\rfloor u_n$. Ce multiple entier de $u_n$ est dans $G$ et vérifie $0\leq x-x_n<u_n$. Ainsi $x_n\to x$ et **tout réel est adhérent à $G$**.

> [!METHODE]
> Pour approcher une cible $x$ avec des éléments du groupe, prenez un pas $u_n$ aussi petit que souhaité. Le multiple d'indice $\lfloor x/u_n\rfloor$ est toujours à gauche de la cible ou égal à celle-ci. Cette propriété de la partie entière s'applique même si $x/u_n$ est négatif.

### Q7

> [!INDICATION]
> En a), appliquez la classification de Q6. Que devrait vérifier le quotient des deux générateurs si chacun était un multiple entier d'un même pas ? En b), classez les éléments selon le signe du coefficient de $\beta$.

> [!INDICATION]
> En c), demandez-vous ce qu'une borne sur $k_n$ imposerait à $\ell_n$. Pour fabriquer un coefficient de $\beta$ du signe souhaité tout en gardant un réel positif, comparez deux termes dont les indices et les valeurs varient en sens opposés.

> [!INDICATION]
> En d), reprenez l'approximation par des multiples entiers de Q6c en surveillant cette fois le signe du multiplicateur.

#### Solution

**a)** $H_\beta=\beta\mathbb Z+2\pi\mathbb Z$ est un sous-groupe additif contenant $\beta$ et $2\pi$. S'il était de la forme $a\mathbb Z$ avec $a>0$, on aurait $\beta=ma$ et $2\pi=pa$ pour des entiers $m$ et $p$ avec $p\ne0$. Cela donnerait $\beta/\pi=2m/p$, contraire à l'hypothèse. D'après Q6, $H_\beta^+$ a donc pour borne inférieure $0$ et **tout réel est adhérent à $H_\beta$**.

**b)** On a $H_\beta^+=S_\beta\cup S'_\beta$, en distinguant le signe du coefficient entier de $\beta$. Une suite de $H_\beta^+$ tend vers $0$ d'après Q6c. L'un des deux ensembles contient une infinité de ses termes. Une extraction dans cet ensemble conserve la limite $0$. **Le point $0$ est adhérent à $S_\beta$ ou à $S'_\beta$.**

**c)** Soit $u_n=-k_n\beta+2\ell_n\pi\in S'_\beta$ avec $u_n\to0$. Si les $k_n$ étaient bornés, les $\ell_n$ le seraient aussi par l'égalité $2\ell_n\pi=u_n+k_n\beta$. Les $u_n$ appartiendraient alors à un ensemble fini de réels strictement positifs, ce qui contredit leur convergence vers $0$.

Toute queue de $(k_n)$ est donc non bornée. On peut extraire des indices croissants $(n_j)$ tels que $k_{n_{j+1}}>k_{n_j}$ et $u_{n_{j+1}}<u_{n_j}$. En effet, comme $u_{n_j}>0$, tout indice assez grand vérifie $u_n<u_{n_j}$. Sur cette même queue de la suite, les $k_n$ restent non bornés, ce qui permet de choisir un indice satisfaisant les deux contraintes. Alors

$$
u_{n_j}-u_{n_{j+1}}=(k_{n_{j+1}}-k_{n_j})\beta+2(\ell_{n_j}-\ell_{n_{j+1}})\pi.
$$

Cette différence est strictement positive, son coefficient de $\beta$ est un entier positif et elle tend vers $0$. **On a construit une suite de $S_\beta$ qui tend vers $0$.**

**d)** Les deux questions précédentes donnent dans tous les cas une suite $(s_n)$ de $S_\beta$ convergeant vers $0$. Pour $x>0$, posons $m_n=\lfloor x/s_n\rfloor+1$. Le produit $m_ns_n$ appartient à $S_\beta$, car un multiple entier strictement positif d'un élément de $S_\beta$ vérifie encore ses conditions de définition. On a $0<m_ns_n-x\leq s_n$, d'où $m_ns_n\to x$. **Tout réel positif ou nul est adhérent à $S_\beta$.**

> [!PIEGE]
> L'orbite du billard avance avec des indices naturels. La densité de $H_\beta$ autorise dès le départ des coefficients entiers signés. Les étapes b) à d) sont ce qui permet de contrôler le signe du coefficient avant d'exponentier.

### Q8

> [!INDICATION]
> En a), écrivez le point visé sur le cercle sous la forme $z_0e^{i\gamma}$. Choisissez le représentant de l'angle de manière à pouvoir appliquer Q7d.

> [!INDICATION]
> En b), faites d'abord coïncider les modules en choisissant un point sur la première corde. Approchez ensuite la rotation qui enverrait ce point sur la cible. Quel paramètre conserver quand vous passez à une corde suivante ?

> [!INDICATION]
> En c), vérifiez les deux inclusions. Regardez d'abord où se trouvent toutes les cordes, puis demandez-vous si les limites de leurs points restent dans cet ensemble.

#### Solution

**a)** D'après Q2, $\beta/\pi$ est irrationnel. Pour $z\in\Gamma$, choisissons un argument $\gamma>0$ de $z/z_0$. D'après Q7d, il existe une suite $k_n\beta+2\ell_n\pi$ dans $S_\beta$ qui converge vers $\gamma$, avec $k_n\in\mathbb N$. En exponentiant et en multipliant par $z_0$, on trouve **$z_{k_n}\to z$**.

**b)** Pour $0\leq\lambda\leq1$, soit $w_\lambda=(1-\lambda)z_0+\lambda z_1$. D'après Q1a,

$$
|w_\lambda|^2=\cos^2(\beta/2)+(2\lambda-1)^2\sin^2(\beta/2).
$$

On obtient cette formule en développant le module au carré après avoir extrait le facteur de module $1$ donné par $z_0e^{i\beta/2}$. Dans ce repère, la corde a pour partie réelle constante $\cos(\beta/2)$ et pour partie imaginaire $(2\lambda-1)\sin(\beta/2)$. Le milieu a la plus petite distance au centre et les deux extrémités ont la plus grande. Le module le long de la première corde prend donc toutes les valeurs de $|\cos(\beta/2)|=|\sin\alpha|$ à $1$. Fixons $z\in C_\alpha$ et choisissons $\lambda$ tel que $|w_\lambda|=|z|$. Comme $\alpha=0$ donnerait un mouvement périodique, $|\sin\alpha|>0$. L'affixe $z_0z/w_\lambda$ est bien définie et appartient à $\Gamma$.

Par Q8a, il existe des entiers $k_n\geq0$ tels que $z_{k_n}\to z_0z/w_\lambda$. Posons $t_n=(k_n+\lambda)\tau$. La corde issue de $M_{k_n}$ est l'image de la première par la rotation de facteur $e^{ik_n\beta}$, avec le même temps de parcours. On a donc, même si $\lambda=1$,

$$
z(t_n)=\frac{z_{k_n}}{z_0}w_\lambda.
$$

Ainsi **$z(t_n)\to z$**.

> [!METHODE]
> Pour approcher un point du disque, on règle d'abord sa distance au centre en choisissant le paramètre $\lambda$. On conserve ce paramètre et on utilise la densité des rotations pour régler l'angle. Le produit $z_0z/w_\lambda$ est la cible sur le cercle pour le point de départ de la corde.

**c)** Notons $\mathcal T$ la trajectoire issue de $M_0$. Toute corde est une rotation de la corde initiale, dont le module reste entre $|\sin\alpha|$ et $1$. La couronne fermée $C_\alpha$ de ces deux rayons contient donc l'adhérence de $\mathcal T$. Q8b donne l'inclusion inverse, d'où

$$
\boxed{\overline{\mathcal T}=C_\alpha}.
$$

## Bilan

- **Géométrie des vols.** Le repère radial et tangentiel est utile chaque fois qu'une loi de choc agit différemment sur deux directions. En complexes, l'identité obtenue en passant d'une extrémité de la corde à l'autre explique à la fois la conservation tangentielle et le signe de la composante radiale à l'arrivée.
- **Accumulation.** Une décroissance géométrique peut produire une infinité de chocs en un temps fini. Pour atteindre le point limite, reliez les limites discrètes à celles du mouvement en contrôlant un vol entier. La moyenne temporelle se traite ensuite grâce aux tours complets et à la contribution bornée du reste.
- **Densité.** Retenez le rôle de la différence de deux éléments presque minimaux, puis celui des multiples d'un pas arbitrairement petit. Dans le retour au billard, le contrôle des coefficients naturels donne la densité de l'orbite future sur le cercle. Les rotations des cordes transforment cette densité des chocs en densité dans la couronne.
