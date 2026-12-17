# BCE ECS — Mathématiques S (HEC) 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi le premier joueur serait-il avantagé s’il n’a droit qu’à un lancer, alors que son adversaire aura ensuite droit à trois lancers ? Le jeu de cette épreuve ne se décide pas en comparant les longueurs des deux premiers tours. Il faut tenir compte de **tous les rangs auxquels peut tomber le premier Pile**. Leur répartition conduit à une série dont le signe se détermine grâce à une identité d’analyse.

| Étape | Objectif | Outils |
|---|---|---|
| Préliminaire, Q1–Q2 | Vérifier que les intégrales utilisées existent | Comparaison, densité normale |
| Partie I, Q3–Q5 | Calculer une intégrale dépendant de $x$ | Taylor, intégration par parties, équation différentielle |
| Partie II, Q6–Q8 | Transformer une somme de cosinus en un noyau intégrable | Nombres complexes, prolongement, périodicité |
| Partie III, Q9–Q12 | Établir la formule sommatoire de Poisson dans le cas gaussien | Séries, changements de variable, intégrales oscillantes |
| Partie IV, Q13–Q16 | Simuler le jeu puis comparer exactement les chances des joueurs | Scilab, loi géométrique, somme des entiers impairs |

**Gestion des 4 heures.** Une répartition possible est de consacrer 45 minutes au préliminaire et à la partie I, 25 minutes à la partie II, 90 minutes à la partie III, une heure au jeu et 20 minutes à la relecture. Q10–Q11 demandent le plus de soin : il faut suivre les intervalles d’intégration et les facteurs $2$ et $\pi$. En cas de blocage, **Q13 à Q15 peuvent être traitées indépendamment** ; pour Q16, on peut utiliser la formule donnée en Q12.b. Les questions sur la somme géométrique et la loi du premier succès sont à la fois accessibles et utiles pour la suite.

## Préliminaire

On sépare deux tâches : prouver qu’une intégrale existe, puis en calculer la valeur. La première doit fonctionner pour tout entier $k$, alors que seuls trois calculs explicites sont demandés.

### Q1
> [!INDICATION]
> Examiner séparément le voisinage de zéro et celui de l’infini. À l’infini, chercher une puissance de $t$ intégrable à laquelle comparer le produit.

> [!INDICATION]
> Pour $A_0$, partir de la probabilité qu’une variable normale centrée réduite soit positive. Pour $A_1$ et $A_2$, repérer la dérivée de $e^{-t^2}$.

#### Solution

**a)** Sur $[0,1]$, l’intégrande $t^ke^{-t^2}$ est continu, y compris pour $k=0$. Il n’y a donc pas d’impropriété en zéro. À l’autre borne, les croissances comparées donnent
$$\lim_{t\to+\infty} t^{k+2}e^{-t^2}=0.$$
Ainsi, pour $t$ assez grand, $0\le t^ke^{-t^2}\le1/t^2$. Comme l’intégrale de ce majorant converge à l’infini, **$A_k$ existe pour tout $k\in\mathbb N$.**

**b)** Si $Z$ suit la loi normale centrée réduite, la symétrie de sa densité donne $P(Z\ge0)=1/2$. Écrivons cette probabilité, puis posons $s=\sqrt2\,t$ :
$$\begin{aligned}
P(Z\ge0)&=\frac1{\sqrt{2\pi}}\int_0^{+\infty}e^{-s^2/2}\,ds\\
&=\frac{A_0}{\sqrt\pi}.
\end{aligned}$$
On en tire $A_0=\sqrt\pi/2$.

Pour $A_1$, on intègre $te^{-t^2}$ grâce à la primitive $-\frac12e^{-t^2}$. Sa limite en $+\infty$ est zéro, sa valeur en zéro est $-1/2$, d’où $A_1=1/2$.

Pour $A_2$, on écrit $t^2e^{-t^2}=t\,(te^{-t^2})$. En dérivant le premier facteur et en intégrant le second sur $[0,R]$, on trouve
$$\int_0^R t^2e^{-t^2}\,dt=-\frac R2 e^{-R^2}+\frac12\int_0^Re^{-t^2}\,dt.$$
Le terme de bord tend vers zéro. Finalement,
$$\boxed{(A_0,A_1,A_2)=\left(\frac{\sqrt\pi}{2},\frac12,\frac{\sqrt\pi}{4}\right).}$$

> [!METHODE]
> Pour un moment gaussien d’ordre au moins deux, isoler $te^{-t^2}$ avant l’intégration par parties. Sa primitive fait disparaître un facteur $t$, et la dérivation du facteur restant en fait disparaître un second.

### Q2
> [!INDICATION]
> Chercher des majorants des valeurs absolues qui ne fassent plus intervenir $x$.

#### Solution

Fixons $x\in\mathbb R$. Pour la première intégrale, le cosinus est de valeur absolue au plus un ; il reste le majorant $e^{-t^2}$, d’intégrale $A_0$. Pour la seconde, le sinus est lui aussi borné par un en valeur absolue ; le majorant est alors $te^{-t^2}$ sur la demi-droite positive, d’intégrale $A_1$.

**La convergence est donc absolue dans les deux cas.** On notera comme dans le sujet
$$F(x)=\int_0^{+\infty}e^{-t^2}\cos(2xt)\,dt,$$
$$G(x)=\int_0^{+\infty}te^{-t^2}\sin(2xt)\,dt.$$
Cette convergence permet notamment de soustraire deux telles intégrales et d’appliquer l’inégalité triangulaire.

## Partie I — Calcul d’une fonction auxiliaire

L’objectif est de relier la dérivée de $F$ à $G$, puis $G$ à $F$. La première étape est la plus délicate : il faut justifier la dérivation, et pas seulement deviner sa formule en dérivant le cosinus.

### Q3
> [!INDICATION]
> Comparer le sinus à sa valeur en zéro par une formule de Taylor. Pour la différence de cosinus, utiliser le demi-somme et le demi-écart des angles.

> [!INDICATION]
> Dans l’intégrale représentant $F(x)-F(y)$, ne majorer brutalement qu’un seul des deux sinus. L’autre doit faire apparaître la distance entre $x$ et $y$.

#### Solution

**a)** Le cas $u=0$ est immédiat. Sinon, la formule de Taylor-Lagrange à l’ordre zéro appliquée au sinus entre $0$ et $u$ donne
$$\sin u-\sin 0=u\cos\xi$$
pour un $\xi$ entre ces deux points. La borne $|\cos\xi|\le1$ suffit à conclure : **$|\sin u|\le|u|$.**

**b)** Prenons $a=(u+v)/2$ et $b=(v-u)/2$. Ainsi $u=a-b$ et $v=a+b$. Les termes $\cos a\cos b$ se compensent dans la soustraction :
$$\begin{aligned}
\cos u-\cos v
&=\cos(a-b)-\cos(a+b)\\
&=2\sin a\sin b.
\end{aligned}$$
C’est la formule demandée, avec le signe correspondant à $b=(v-u)/2$.

**c)** Prenons maintenant pour angles $2xt$ et $2yt$. Pour $t\ge0$, les deux bornes utiles sont
$$\begin{aligned}
|\cos(2xt)-\cos(2yt)|
&\le 2|\sin((y-x)t)|\\
&\le 2t|y-x|.
\end{aligned}$$
En multipliant par $e^{-t^2}$ et en intégrant, on obtient $|F(x)-F(y)|\le 2A_1|y-x|$. Comme $A_1=1/2$,
$$\boxed{|F(x)-F(y)|\le|x-y|.}$$
Cette inégalité lipschitzienne prouve la continuité sur tout $\mathbb R$.

### Q4
> [!INDICATION]
> Écrire le reste de Taylor du sinus un ordre plus loin. Il faut une borne valable pour tout argument, pas seulement un équivalent en zéro.

> [!INDICATION]
> Développer le cosinus de la somme dans $F(x+h)$. Regrouper séparément les coefficients de $\cos(2xt)$ et de $\sin(2xt)$ avant de majorer.

#### Solution

**a)** Le polynôme de Taylor d’ordre un du sinus en zéro est $u$. Sa dérivée seconde étant $-\sin$, Taylor-Lagrange donne, pour $u\ne0$,
$$\sin u=u-\frac{u^2}{2}\sin\xi$$
avec $\xi$ entre zéro et $u$. Il vient **$|u-\sin u|\le u^2/2$** ; l’inégalité est aussi vraie en zéro.

**b)** Écrivons $a=2xt$ et $b=2ht$ pour faire apparaître les compensations. Dans la différence $F(x+h)-F(x)$, le facteur trigonométrique est
$$\cos(a+b)-\cos a=(\cos b-1)\cos a-\sin b\sin a.$$
L’ajout de $2hG(x)$ ajoute $b\sin a$ sous l’intégrale, avec le même poids $e^{-t^2}$. Si $R(x,h)=F(x+h)-F(x)+2hG(x)$, on a donc
$$R(x,h)=\int_0^{+\infty}e^{-t^2}\bigl((\cos b-1)\cos a+(b-\sin b)\sin a\bigr)\,dt.$$
On prend la valeur absolue après ce regroupement. Comme $\cos b\le1$, on obtient
$$|R(x,h)|\le\int_0^{+\infty}e^{-t^2}\bigl(|(b-\sin b)\sin a|+(1-\cos b)|\cos a|\bigr)\,dt.$$

**c)** Le premier terme entre parenthèses est majoré par $b^2/2$ d’après a). Pour le second, l’identité $1-\cos b=2\sin^2(b/2)$ et Q3.a donnent le même majorant. Leur somme est au plus $b^2$, c’est-à-dire $4h^2t^2$. Par conséquent,
$$|R(x,h)|\le4h^2\int_0^{+\infty}t^2e^{-t^2}\,dt.$$
**On peut prendre $C=4A_2=\sqrt\pi$**, indépendamment de $x$ et de $h$.

> [!PIEGE]
> Même si $h$ est très petit, $2ht$ parcourt des valeurs arbitrairement grandes lorsque $t$ varie sur la demi-droite. Un développement limité en $2ht=0$ ne donne pas, à lui seul, une estimation intégrable du reste. Ici, les inégalités de Taylor sont globales.

### Q5
> [!INDICATION]
> Comparer le reste de Q4 à l’accroissement $h$. Ensuite, dans $G$, se servir du facteur $te^{-t^2}$ pour transférer une dérivation sur le sinus.

> [!INDICATION]
> Une fois l’équation différentielle obtenue, chercher un facteur dont le produit avec $F$ a une dérivée nulle.

#### Solution

**a)** Pour $x$ fixé et $h\ne0$, la majoration de Q4 donne
$$\left|\frac{F(x+h)-F(x)}h+2G(x)\right|\le C|h|.$$
Le membre de droite tend vers zéro des deux côtés. Le taux d’accroissement a donc une limite : **$F$ est dérivable et $F'(x)=-2G(x)$.**

**b)** Sur $[0,R]$, intégrons $te^{-t^2}$ et dérivons $\sin(2xt)$, en gardant $x$ fixé :
$$\int_0^Rte^{-t^2}\sin(2xt)\,dt
=-\frac12e^{-R^2}\sin(2xR)+x\int_0^Re^{-t^2}\cos(2xt)\,dt.$$
Le terme de bord en zéro s’est annulé parce que $\sin 0=0$. Celui en $R$ tend vers zéro parce que le sinus est borné. On obtient $G(x)=xF(x)$, d’où
$$\boxed{F'(x)=-2xF(x).}$$

**c)** Multiplions par $e^{x^2}$. La règle de dérivation d’un produit donne
$$\frac{d}{dx}\bigl(e^{x^2}F(x)\bigr)=e^{x^2}\bigl(2xF(x)+F'(x)\bigr)=0.$$
Le produit est constant sur l’intervalle $\mathbb R$. En zéro, le cosinus dans l’intégrale définissant $F$ vaut un, donc cette constante est $A_0$. Finalement,
$$\boxed{F(x)=\frac{\sqrt\pi}{2}e^{-x^2}.}$$

> [!METHODE]
> Le facteur intégrant évite de diviser par $F$. C’est important ici : la définition de $F$ est une intégrale avec un cosinus qui change de signe, et sa stricte positivité n’était pas connue avant le calcul.

## Partie II — Fonction de Dirichlet

On veut disposer de deux expressions de $\varphi_n$ : un quotient de sinus, qui porte les oscillations, et une somme finie de cosinus, facile à intégrer. Il faut commencer par donner un sens au quotient là où son dénominateur s’annule.

### Q6
> [!INDICATION]
> Utiliser l’équivalent du sinus en zéro. Pour les autres points exclus, regarder ce qui change dans chacun des deux sinus après une translation de $2\pi$.

#### Solution

**a)** Sur $\mathcal D=\mathbb R\setminus2\pi\mathbb Z$, les deux fonctions du quotient sont continues et $2\sin(u/2)$ ne s’annule pas. Pour $u\to0$, le numérateur est équivalent à $(n+\tfrac12)u$, et le dénominateur à $u$. Ainsi **la valeur du prolongement en zéro est $n+\tfrac12$.**

**b)** Dans le numérateur, la translation de $u$ par $2\pi$ ajoute à l’angle le multiple impair $(2n+1)\pi$. Dans le dénominateur, elle lui ajoute $\pi$. Les deux sinus sont donc multipliés par $-1$, et le quotient reste inchangé. Pour approcher $2k\pi$, il suffit alors de poser $w=u-2k\pi$ : sur le domaine initial, $\varphi_n(u)=\varphi_n(w)$. La limite en zéro donne toutes les valeurs manquantes :
$$\boxed{\varphi_n(2k\pi)=n+\frac12\qquad(k\in\mathbb Z).}$$
Le prolongement est continu et $2\pi$-périodique.

**c)** Changer $u$ en $-u$ multiplie également les deux sinus par $-1$. Le quotient est pair sur $\mathcal D$, et les valeurs ajoutées en $2k\pi$ et $-2k\pi$ coïncident : **la fonction prolongée est paire.**

### Q7
> [!INDICATION]
> Identifier la raison de la suite géométrique complexe. Traiter à part le cas où cette raison vaut un.

> [!INDICATION]
> Factoriser chaque différence d’exponentielles par l’exponentielle de l’angle moitié avant de prendre la partie réelle.

#### Solution

**a)** La raison est $e^{iu}$. Si $u\in2\pi\mathbb Z$, chacun des $n$ termes vaut un et la somme vaut $n$. Dans le cas contraire, le premier terme est $e^{iu}$, et non $1$. La formule géométrique puis l’identité $e^{iv}-1=2ie^{iv/2}\sin(v/2)$ donnent
$$\begin{aligned}
\sum_{k=1}^ne^{iku}
&=e^{iu}\frac{e^{inu}-1}{e^{iu}-1}\\
&=e^{i(n+1)u/2}\frac{\sin(nu/2)}{\sin(u/2)}.
\end{aligned}$$
Ces résultats incluent la somme vide pour $n=0$.

**b)** La partie réelle de la dernière expression vaut
$$\frac{\sin(nu/2)\cos((n+1)u/2)}{\sin(u/2)}.$$
La formule $2\sin A\cos B=\sin(A+B)+\sin(A-B)$ s’applique ici avec $A-B=-u/2$. On en déduit, sur $\mathcal D$,
$$\sum_{k=1}^n\cos(ku)=\frac{\sin((n+\tfrac12)u)-\sin(u/2)}{2\sin(u/2)}.$$
Le membre de droite est $\varphi_n(u)-1/2$. Aux multiples de $2\pi$, la somme vaut $n$, ce qui redonne la même identité avec la valeur prolongée de $\varphi_n$. Ainsi, sur tout $\mathbb R$,
$$\boxed{\varphi_n(u)=\frac12+\sum_{k=1}^n\cos(ku).}$$

**c)** On peut intégrer terme à terme parce que la somme est finie. Pour chaque entier $k\ge1$, la primitive $\sin(ku)/k$ prend la même valeur aux deux bornes $0$ et $2\pi$. Seule la constante $1/2$ contribue :
$$\boxed{\int_0^{2\pi}\varphi_n(u)\,du=\pi.}$$

> [!PIEGE]
> C’est la normalisation du sujet qui fixe cette intégrale. Employer à la place le noyau $1+2\sum_{k=1}^n\cos(ku)$ doublerait sa valeur et fausserait la constante de Q11.d.

### Q8
> [!INDICATION]
> Considérer l’intégrale comme une fonction de sa borne gauche. Une primitive permet de dériver en tenant compte des deux bornes mobiles.

#### Solution

La continuité de $\psi$ assure l’existence d’une primitive $P$ sur $\mathbb R$. Écrivons
$$J(x)=\int_x^{x+T}\psi(u)\,du=P(x+T)-P(x).$$
La dérivée de $J$ est $\psi(x+T)-\psi(x)$, donc s’annule par périodicité. La fonction $J$ est constante ; sa valeur en zéro donne bien
$$\boxed{\int_x^{x+T}\psi(u)\,du=\int_0^T\psi(u)\,du.}$$

Ce résultat autorise à déplacer l’intervalle d’intégration **d’une quantité quelconque**, pourvu que sa longueur reste une période. C’est précisément ce qui sera nécessaire en Q11.b, où le déplacement dépend de $x$.

## Partie III — Formule sommatoire de Poisson

On additionne les translatées de $f(x)=e^{-\theta x^2}$ espacées de $2\pi$, pour un réel fixé $\theta>0$. La fonction $H$ ainsi obtenue sera étudiée de deux façons : par la somme de translatées qui la définit et par ses intégrales contre les cosinus.

### Q9
> [!INDICATION]
> Fixer $x$ avant de faire tendre $k$ vers l’infini : à partir de quel rang $2k\pi-|x|$ est-il au moins égal à $k\pi$ ?

> [!INDICATION]
> Dans la somme complète sur les entiers relatifs, examiner les effets d’une réflexion et d’une translation d’un cran des indices.

#### Solution

**a)** L’inégalité triangulaire donne $|x\pm2k\pi|\ge 2k\pi-|x|$. Dès que $k\pi\ge|x|$, ce dernier minorant vaut au moins $k\pi$. Par conséquent, pour ces indices,
$$0<f(x\pm2k\pi)\le e^{-\theta\pi^2k^2}.$$
Pour $k\ge1$, ce majorant est au plus $(e^{-\theta\pi^2})^k$. La raison est strictement inférieure à un ; les deux séries sont donc convergentes après ajout des premiers termes, en nombre fini.

**b)** Réunissons les deux séries dans l’écriture
$$H(x)=\sum_{k\in\mathbb Z}f(x+2k\pi).$$
Leurs termes sont positifs et la somme est finie, de sorte que les changements d’indice ci-dessous sont licites. Pour passer de $H(-x)$ à $H(x)$, on utilise d’abord la parité de $f$, puis on remplace $k$ par $-k$. Ainsi $H$ est paire. Sa dérivabilité est admise ; la dérivation de $H(-x)=H(x)$ donne $-H'(-x)=H'(x)$. **La dérivée $H'$ est impaire.**

Enfin, pour passer de $H(x+2\pi)$ à $H(x)$, il suffit de renommer $k+1$ en $k$ dans la somme sur tous les entiers : **$H$ est $2\pi$-périodique.** Ce dernier fait servira en Q11.

> [!METHODE]
> Une symétrie de la somme peut se démontrer sans dériver la série terme à terme. Ici, on démontre d’abord la parité de $H$, puis on dérive une identité entre deux fonctions dont la dérivabilité est déjà acquise.

### Q10
> [!INDICATION]
> Commencer par la somme finie. Dessiner mentalement l’intervalle parcouru par $u=x+2k\pi$ pour deux indices $k$ consécutifs.

> [!INDICATION]
> Pour vérifier la borne de c), tester l’extrémité droite du segment $[0,2\pi]$ : les termes des deux queues correspondent-ils encore aux mêmes indices qu’en zéro ?

> [!INDICATION]
> Pour d), identifier la plus petite distance possible entre $x\in[0,2\pi]$ et $2k\pi$. Une estimation uniforme sur ce seul segment suffit pour contrôler l’intégrale.

#### Solution

**a)** Le terme d’indice $k$ est l’intégrale de $f(x+2k\pi)\cos(nx)$ entre zéro et $2\pi$. Avec $u=x+2k\pi$, le cosinus devient $\cos(nu-2kn\pi)$, donc $\cos(nu)$ puisque $n$ est entier. L’intervalle devient $[2k\pi,2(k+1)\pi]$. En additionnant pour $-N\le k\le N$, on recolle ces intervalles d’après la relation de Chasles :
$$\int_0^{2\pi}H_N(x)\cos(nx)\,dx=\int_{-2N\pi}^{2(N+1)\pi}e^{-\theta u^2}\cos(nu)\,du.$$

**b)** Comme $|f(u)\cos(nu)|\le e^{-\theta u^2}$ et que cette gaussienne est intégrable, on peut envoyer séparément la borne de gauche vers $-\infty$ et celle de droite vers $+\infty$. L’intégrande est pair. La limite cherchée est donc
$$2\int_0^{+\infty}e^{-\theta u^2}\cos(nu)\,du.$$

**c) Vérification de l’énoncé.** Notons $b_j=\exp(-4\theta\pi^2j^2)$. Au point $x=0$, le reste de la somme vaut bien $2\sum_{k=N+1}^\infty b_k$. Mais au point $x=2\pi$, l’une des queues commence *un indice plus tôt* et l’autre *un indice plus tard*. Plus précisément,
$$\begin{aligned}
H(2\pi)-H_N(2\pi)
&=\sum_{k=N+1}^\infty(b_{k-1}+b_{k+1})\\
&=2\sum_{k=N+1}^\infty b_k+b_N-b_{N+1}.
\end{aligned}$$
Le gain $b_N$ dépasse la perte $b_{N+1}$. **Ce reste excède strictement le majorant imprimé**, même au bord du segment sur lequel on doit intégrer.

**Estimation de remplacement.** Si $0\le x\le2\pi$ et $k\ge1$, on a $|x\pm2k\pi|\ge 2(k-1)\pi$. Chacun des deux termes de rang $k$ du reste est donc au plus $b_{k-1}$. D’où, sur tout le segment,
$$\boxed{0\le H(x)-H_N(x)\le 2\sum_{j=N}^\infty b_j.}$$
Le décalage de l’indice initial et la restriction au segment sont importants. Sur tout $\mathbb R$, on ne pourrait pas obtenir de majorant indépendant de $x$ tendant vers zéro : en $x=2(N+1)\pi$, le reste contient encore $f(0)=1$.

**d)** Le contrôle corrigé permet d’écrire
$$\left|\int_0^{2\pi}(H-H_N)(x)\cos(nx)\,dx\right|\le4\pi\sum_{j=N}^\infty b_j.$$
La série des $b_j$ converge ; son reste tend vers zéro. Ainsi, la limite trouvée en b) est l’intégrale de $H(x)\cos(nx)$. Il reste à reconnaître $F$. Posons $t=\sqrt\theta\,u$ ; l’angle $nu$ vaut alors $2t\cdot n/(2\sqrt\theta)$. Par Q5.c,
$$\begin{aligned}
\int_0^{2\pi}H(x)\cos(nx)\,dx
&=2\int_0^{+\infty}e^{-\theta u^2}\cos(nu)\,du\\
&=\frac2{\sqrt\theta}F\left(\frac{n}{2\sqrt\theta}\right)\\
&=\sqrt{\frac\pi\theta}\,e^{-n^2/(4\theta)}.
\end{aligned}$$
Le calcul vaut aussi pour $n=0$, qui donnera le terme constant en Q12.

> [!METHODE]
> Pour passer à la limite dans une intégrale sur un segment, il suffit souvent de majorer directement l’erreur par la longueur du segment multipliée par une borne de l’erreur sur l’intégrande. Il n’est pas nécessaire ici de contrôler les sommes partielles sur toute la droite.

### Q11
> [!INDICATION]
> Sous l’intégrale, transformer le produit $\cos(nu)\cos(nx)$ en somme. Repérer quelles constantes accompagnent les deux sommes finies de cosinus.

> [!INDICATION]
> Après chacun des deux changements de variable, vérifier la périodicité du produit à intégrer avant de ramener ses bornes à $0$ et $2\pi$.

> [!INDICATION]
> Pour $K_x$, utiliser la parité de $H$ afin que les deux accroissements soient centrés au même point $x$. Examiner ensuite $2\pi$ par translation.

#### Solution

Fixons $x\in[0,2\pi]$. Les coefficients de la question sont $a_n=\int_0^{2\pi}H(u)\cos(nu)\,du$. Notons
$$S_N(x)=a_0+2\sum_{n=1}^Na_n\cos(nx).$$

**a)** L’identité de produit donne
$$2\cos(nu)\cos(nx)=\cos(n(u+x))+\cos(n(u-x)).$$
En introduisant les intégrales définissant les $a_n$ dans $S_N$, le facteur de $H(u)$ devient donc
$$1+\sum_{n=1}^N\cos(n(u+x))+\sum_{n=1}^N\cos(n(u-x)).$$
Attribuons la moitié du $1$ à chaque somme. Q7.b permet alors de reconnaître exactement deux noyaux :
$$S_N(x)=\int_0^{2\pi}H(u)\varphi_N(u+x)\,du+\int_0^{2\pi}H(u)\varphi_N(u-x)\,du.$$

**b)** Dans la première intégrale, $v=u+x$ conduit au produit $H(v-x)\varphi_N(v)$ sur $[x,2\pi+x]$. Dans la seconde, $v=u-x$ conduit au produit $H(v+x)\varphi_N(v)$ sur $[-x,2\pi-x]$. Chacun des produits est continu et $2\pi$-périodique, même si $x$ n’est pas un multiple de $2\pi$. Q8 permet de les intégrer tous deux sur $[0,2\pi]$. On obtient
$$\begin{aligned}
S_N(x)
&=\int_0^{2\pi}\bigl(H(v+x)+H(v-x)\bigr)\varphi_N(v)\,dv\\
&=\int_0^{2\pi}\frac{H(v+x)+H(v-x)}{2\sin(v/2)}\sin\left((N+\tfrac12)v\right)\,dv.
\end{aligned}$$
Sur la dernière ligne, c’est le **produit** qui se prolonge aux extrémités, et non nécessairement le quotient pris seul.

**c)** Sur $]0,2\pi[$, la continuité de $K_x$ résulte de celle du quotient, puisque $\sin(v/2)>0$. Pour les bornes, notons $D_x(v)$ son numérateur. Par parité de $H$,
$$D_x(v)=H(x+v)+H(x-v)-2H(x).$$
La dérivabilité de $H$ en $x$ donne
$$\begin{aligned}
H(x+v)&=H(x)+vH'(x)+o(v),\\
H(x-v)&=H(x)-vH'(x)+o(v).
\end{aligned}$$
Les termes d’ordre un se compensent : $D_x(v)=o(v)$. Comme $2\sin(v/2)\sim v$ en zéro, le quotient tend vers zéro, valeur fixée par l’énoncé.

Pour la borne droite, posons $w=v-2\pi$. Par périodicité, $D_x(v)=D_x(w)$ ; cette fois le dénominateur est $-2\sin(w/2)$, équivalent à $-w$. On obtient encore une limite nulle. **Les deux valeurs de prolongement rendent $K_x$ continue sur le segment fermé.**

**d)** Q7.c donne
$$\int_0^{2\pi}2H(x)\varphi_N(v)\,dv=2\pi H(x).$$
Soustraire cette intégrale à la première ligne de b) remplace le facteur $H(v+x)+H(v-x)$ par $D_x(v)$. En écrivant $\varphi_N$ comme un quotient de sinus, il reste
$$\boxed{S_N(x)-2\pi H(x)=\int_0^{2\pi}K_x(v)\sin\left((N+\tfrac12)v\right)\,dv.}$$

> [!METHODE]
> La soustraction de $2H(x)$ a deux fonctions : elle isole la valeur qu’on souhaite retrouver et elle fait disparaître la singularité du quotient. La compensation des termes linéaires suffit ; il n’y a pas à supposer que $H$ a une dérivée seconde.

### Q12
> [!INDICATION]
> Pour une fonction de classe $C^1$, choisir la primitive du facteur oscillant qui fait apparaître l’inverse de la fréquence.

> [!INDICATION]
> Distinguer ce que l’on vient de démontrer pour $g$ de classe $C^1$ et ce que l’énoncé admet pour une fonction seulement continue. Quelle version s’applique à Q11.d ?

#### Solution

**a)** Pour $\lambda>0$, une primitive de $\sin(\lambda t)$ est $-\cos(\lambda t)/\lambda$. Une intégration par parties conduit à
$$\int_0^1g(t)\sin(\lambda t)\,dt
=\frac{g(0)-g(1)\cos\lambda}{\lambda}
+\frac1\lambda\int_0^1g'(t)\cos(\lambda t)\,dt.$$
Les valeurs de $g$ aux bornes sont fixées, et $g'$ est continue sur le segment. D’où
$$\left|\int_0^1g(t)\sin(\lambda t)\,dt\right|
\le\frac{|g(0)|+|g(1)|+\int_0^1|g'(t)|\,dt}{\lambda}.$$
Le numérateur ne dépend pas de $\lambda$, ce qui prouve **la convergence vers zéro**.

**b)** Nous savons seulement à ce stade que $K_x$ est continue. Il faut donc utiliser la généralisation admise sur un segment, et non intégrer par parties directement avec $K_x$. Pour $x$ fixé, la fréquence $\lambda=N+1/2$ tend vers l’infini. Le membre de droite de Q11.d tend vers zéro, de sorte que
$$2\pi H(x)=a_0+2\sum_{n=1}^\infty a_n\cos(nx).$$
Par Q10.d, $a_0=\sqrt{\pi/\theta}$ ; pour $n\ge1$, ce même facteur est multiplié par $e^{-n^2/(4\theta)}$. La série converge même absolument puisque $e^{-n^2/(4\theta)}\le e^{-n/(4\theta)}$. Après division par $2\pi$,
$$H(x)=\frac{1}{\sqrt{\pi\theta}}\left(\frac12+\sum_{n=1}^{\infty}e^{-n^2/(4\theta)}\cos(nx)\right).$$
Or $H$ est par définition la somme des translatées de $f$. On a donc, pour tout $x\in[0,2\pi]$ et tout $\theta>0$,
$$\boxed{\frac{1}{\sqrt{\pi\theta}}\left(\frac12+\sum_{n=1}^{\infty}e^{-n^2/(4\theta)}\cos(nx)\right)=\sum_{k\in\mathbb Z}e^{-\theta(x+2k\pi)^2}.}$$
Séparer à droite le terme $k=0$, les indices positifs et les indices négatifs restitue l’écriture du sujet.

> [!PIEGE]
> Le coefficient $a_0$ n’est pas doublé dans $S_N$. C’est pourquoi le terme constant dans la parenthèse est $1/2$. Cette demi-unité est précisément le seuil auquel on comparera la probabilité de victoire en Q16.

## Partie IV — Une application probabiliste de la formule sommatoire de Poisson

Notons $q=1-p$ la probabilité de Face. Le jeu comporte deux mécanismes distincts : la pièce détermine **quand** la partie s’arrête, et le découpage déterministe en blocs détermine **qui** joue au moment de l’arrêt. Dans cette partie, $H$ et $K$ désignent les événements de victoire de A et de B, conformément à l’énoncé.

### Q13
> [!INDICATION]
> Examiner les variables juste avant chaque évaluation de `rand() > p`. Distinguer le rang dans toute la partie, le rang dans le bloc courant et la longueur autorisée de ce bloc.

> [!INDICATION]
> Pour compter les lancers de A, choisir un instant précis où créditer chaque lancer. Vérifier que le décompte fonctionne si le tout premier lancer est gagnant.

#### Solution

**a)** Le test `rand() > p` représente une Face : si le test réussit, la partie doit continuer. On prépare alors le lancer suivant. Après l’incrément de `j`, la condition `j > s` signifie que le bloc précédent est épuisé. Il faut changer de joueur, ajouter deux à la longueur du bloc et placer le compteur interne au premier lancer du nouveau bloc. Le passage complété est donc :

```scilab
if j > s then
    v = -v;
    s = s + 2;
    j = 1;
end
```

**b)** `i` est initialisé à un et augmente d’une unité pour chaque Face. Quand le test devient faux, le lancer qui vient d’être testé est le premier Pile. **`i` est son rang, égal au nombre total de lancers, et non au nombre de Faces.**

**c)** Le signe de `v` indique à qui est attribué le lancer courant : **`v = 1` pour A, `v = -1` pour B**. Au test qui fait sortir de la boucle, cette variable n’est plus modifiée. La valeur retournée identifie donc le vainqueur.

**d)** Créditons un lancer à A dès que l’on sait qu’il va l’effectuer. Le premier est certain : on initialise `nA` à un. Ensuite, chaque Face déclenche un nouveau lancer, dont le joueur n’est connu qu’**après** le test de changement de main. Voici la fonction ainsi complétée :

```scilab
function v = jeu(p)
    i = 1;
    v = 1;
    s = 1;
    j = 1;
    nA = 1;
    while rand() > p
        i = i + 1;
        j = j + 1;
        if j > s then
            v = -v;
            s = s + 2;
            j = 1;
        end
        if v == 1 then
            nA = nA + 1;
        end
    end
    if v == 1 then
        disp("A vainqueur");
    else
        disp("B vainqueur");
    end
    disp(nA);
endfunction
```

Par exemple, si le premier lancer donne Face et le deuxième Pile, le changement de main a eu lieu avant le deuxième test ; `i` vaut deux mais `nA` vaut bien un.

**e)** Sur $M\ge1$ parties indépendantes, la proportion de retours égaux à un est une fréquence de victoires de A :

```scilab
function freq = estimeA(p, M)
    gains = 0;
    for r = 1:M
        vainqueur = jeu(p);
        if vainqueur == 1 then
            gains = gains + 1;
        end
    end
    freq = gains / M;
endfunction
```

Chaque victoire de A contribue pour un, chaque victoire de B pour zéro. Par la loi des grands nombres, `freq` converge en probabilité vers $P_p(H)$ lorsque $M$ tend vers l’infini. Pour une longue simulation, on peut retirer les `disp` de `jeu` sans changer sa valeur de retour.

> [!PIEGE]
> Moyenner directement les signes `v` ne donne pas une fréquence de victoire : une défaite contribuerait pour $-1$ au lieu de zéro. Il faut moyenner l’indicatrice de `v == 1`.

### Q14
> [!INDICATION]
> Oublier provisoirement l’identité du joueur qui lance. Que signifie « la partie dure plus de $m$ lancers » ? Pour la limite en $p=1$, chercher un seul événement qui garantisse la victoire de A.

#### Solution

**a)** Le total $T=X+Y$ est le rang du premier Pile. Pour qu’il dépasse $m$, il faut et il suffit que les $m$ premiers lancers donnent Face. Par indépendance,
$$P_p(T>m)=q^m.$$
Comme $0<q<1$, cette probabilité tend vers zéro. Les événements « aucun Pile au cours des $m$ premiers lancers » décroissent vers l’événement « aucun Pile ». Par continuité décroissante des probabilités, ce dernier est de probabilité nulle. Dès qu’un Pile apparaît, il y a un et un seul vainqueur, donc **$P_p(H\cup K)=1$.**

Pour $m\ge1$, l’événement $T=m$ correspond à $m-1$ Faces suivies d’un Pile, d’où
$$\boxed{P_p(X+Y=m)=(1-p)^{m-1}p.}$$
C’est la loi géométrique de paramètre $p$, avec support commençant à **un**.

**b)** L’événement « Pile au premier lancer » est inclus dans $H$ puisque A commence. Ainsi $P_p(H)\ge p$. La borne supérieure $P_p(H)\le1$ suffit pour conclure :
$$\boxed{\lim_{p\to1}P_p(H)=1.}$$
Aucun calcul de la série donnant $P_p(H)$ n’est nécessaire pour cette limite.

### Q15
> [!INDICATION]
> Pour passer de la longueur d’un bloc au rang de son dernier lancer, cumuler les longueurs depuis le début. Repérer ensuite la parité des numéros des blocs joués par A.

> [!INDICATION]
> Pour calculer la probabilité d’un succès dans un bloc, soustraire deux probabilités de survie : celle d’arriver au bloc et celle de le dépasser entièrement.

#### Solution

**a)** Le tableau des premiers blocs distingue le numéro du bloc du rang des lancers :

| Numéro du bloc | Joueur | Longueur maximale | Rangs possibles |
|---|---|---:|---|
| 1 | A | 1 | 1 |
| 2 | B | 3 | 2 à 4 |
| 3 | A | 5 | 5 à 9 |
| 4 | B | 7 | 10 à 16 |

En général, le bloc $m$ comporte au plus $2m-1$ lancers. S’il est joué jusqu’au bout, le dernier lancer a pour rang
$$\sum_{r=1}^{m}(2r-1)=m^2.$$
Le premier est donc de rang $(m-1)^2+1$. Pour les blocs de A, on écrit $m=2n+1$ avec $n\ge0$. Le premier rang est $4n^2+1$ et le dernier $(2n+1)^2$. Cela prouve l’inclusion demandée. Réciproquement, chacun de ces rangs peut être atteint : il suffit que les lancers précédents donnent tous Face, événement de probabilité non nulle. Ainsi
$$\boxed{I=\bigcup_{n\ge0}\{4n^2+1,\ldots,4n^2+4n+1\}.}$$

**b)** Considérons un bloc allant du rang $a+1$ au rang $b$ inclus. Avec $T=X+Y$, la probabilité que le premier Pile y apparaisse vaut
$$\begin{aligned}
P_p(a<T\le b)
&=P_p(T>a)-P_p(T>b)\\
&=q^a-q^b.
\end{aligned}$$
Cette soustraction tient déjà compte de toutes les positions possibles du Pile dans le bloc : il ne faut pas ajouter de facteur $p$.

Les événements de victoire dans les différents blocs sont disjoints. En les additionnant pour les blocs impairs, on trouve
$$\boxed{P_p(H)=\sum_{n=0}^\infty\left(q^{(2n)^2}-q^{(2n+1)^2}\right).}$$
Pour les blocs pairs, les bornes cumulées successives sont $(2n+1)^2$ et $(2n+2)^2$. Ainsi
$$\boxed{P_p(K)=\sum_{n=0}^\infty\left(q^{(2n+1)^2}-q^{(2n+2)^2}\right).}$$

> [!METHODE]
> On peut vérifier les indices sans refaire le calcul : le premier terme de $P_p(H)$ doit être $1-q=p$, probabilité du Pile initial. En ajoutant les contributions de A et de B, les probabilités intermédiaires de survie doivent se simplifier pour donner un total de un.

### Q16
> [!INDICATION]
> Dans la formule de Poisson, choisir $x$ pour que les cosinus successifs alternent entre deux signes. Identifier ensuite la base de l’exponentielle en $n^2$ à la probabilité de Face.

> [!INDICATION]
> Comparer attentivement le terme constant de Q12.b au terme d’indice zéro de la série demandée. De quel côté de l’identité la stricte positivité se voit-elle directement ?

#### Solution

**a)** Posons $q=1-p$. Il s’agit d’obtenir $(-1)^nq^{n^2}$ à la place du coefficient $e^{-n^2/(4\theta)}\cos(nx)$ de Q12.b. Le choix $x=\pi$ règle le signe. Pour la taille du coefficient, choisissons
$$\theta=-\frac{1}{4\ln q}.$$
Ce réel est strictement positif car $0<q<1$, et $e^{-1/(4\theta)}=q$. La formule de Poisson devient
$$\frac12+\sum_{n=1}^\infty(-1)^nq^{n^2}
=\sqrt{\pi\theta}\sum_{k\in\mathbb Z}e^{-\theta(\pi+2k\pi)^2}.$$
La série de droite est à termes strictement positifs ; le seul terme $k=0$ suffit déjà à en assurer la stricte positivité. À gauche, la série demandée commence par **un**, et non par une moitié. En ajoutant $1/2$ des deux côtés, on obtient
$$\boxed{\sum_{n=0}^\infty(-1)^n(1-p)^{n^2}>\frac12.}$$

**b)** Puisque $q^{n^2}\le q^n$ pour $n\ge1$, la série est absolument convergente. En associant chaque indice pair à l’indice impair qui le suit, on retrouve les blocs de Q15 :
$$\begin{aligned}
\sum_{n=0}^\infty(-1)^nq^{n^2}
&=\sum_{j=0}^\infty\left(q^{(2j)^2}-q^{(2j+1)^2}\right)\\
&=P_p(H).
\end{aligned}$$
L’autre joueur gagne avec la probabilité complémentaire $P_p(K)=1-P_p(H)$. **A est donc strictement avantagé : aucune valeur de $p$ dans $]0,1[$ ne rend le jeu équitable.**

**Complément : l’avantage peut être très petit.** Dans la série positive de a), les arguments $\pi+2k\pi$ sont les multiples impairs de $\pi$, deux à deux opposés. Ainsi
$$P_p(H)-\frac12=2\sqrt{\pi\theta}\sum_{j=0}^\infty e^{-\pi^2\theta(2j+1)^2}.$$
Lorsque $p$ tend vers zéro, $\theta$ tend vers l’infini. Comme $(2j+1)^2\ge1+4j$, le membre de droite est majoré par
$$\frac{2\sqrt{\pi\theta}\,e^{-\pi^2\theta}}{1-e^{-4\pi^2\theta}},$$
qui tend vers zéro. L’avantage reste strict pour chaque $p>0$, mais une simulation peut ne pas le distinguer des fluctuations d’échantillonnage.

## Bilan

- **Dériver une intégrale à paramètre :** en Q4–Q5, l’estimation du reste avant division par $h$ fournit une preuve de dérivabilité. Une dérivation formelle de l’intégrande ne la remplace pas.
- **Passer d’une somme finie à une intégrale limite :** en Q10, les translations recollent les intervalles ; une borne du reste sur le seul segment utile justifie le passage à la limite.
- **Identifier la valeur reconstruite :** en Q11, la masse du noyau fixe le facteur $2\pi$. La parité de $H$ fait ensuite disparaître les termes du premier ordre et permet d’appliquer le résultat sur les intégrales oscillantes.
- **Séparer arrêt et attribution :** en Q14–Q15, la loi géométrique donne le rang gagnant, tandis que les carrés délimitent les blocs de chaque joueur. En Q16, la formule de Poisson transforme la différence à l’équilibre en somme positive : c’est cette transformation, et non la simulation, qui prouve l’avantage de A.
