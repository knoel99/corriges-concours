# Mines-Ponts PC — Maths 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

En trois heures, sans calculatrice, on passe de l'équation locale $\Delta f=0$ à deux conclusions globales : une fonction harmonique bornée sur le plan est constante, et un polynôme complexe non constant a une racine. L'outil qui relie ces énoncés est la restriction de $f$ à un cercle : on peut en prendre la moyenne ou, plus généralement, en calculer chaque coefficient de Fourier.

- **I — Noyau de Dirichlet (Q1 à Q7).** Établir la formule de Fourier nécessaire à la suite, par des sommes géométriques, des changements de variable et des intégrations par parties.
- **II — Coordonnées polaires (Q8 à Q10).** Transformer le laplacien et en déduire une formule de moyenne. La difficulté est de ne pas perdre le point $r=0$.
- **III — Problème de Dirichlet (Q11 à Q13).** Exploiter le signe d'une fonction réelle à un point de maximum, puis distinguer construction et unicité d'une solution sur un carré.
- **IV — Développement en série (Q14 à Q18).** Obtenir une équation différentielle pour chaque coefficient de Fourier et sélectionner les solutions régulières au centre.
- **V — Théorème de D'Alembert-Gauss (Q19 à Q22).** Vérifier les hypothèses de la partie IV sur une fonction construite à partir d'un polynôme.

**Gestion du temps.** Une répartition possible est de consacrer 45 minutes à I, 25 à II, 30 à III, 40 à IV et 25 à V, avec 15 minutes pour relire. Q1 à Q3, Q15 et Q19 reposent sur des calculs courts. Si Q8 résiste, l'énoncé autorise à en admettre la relation : il reste possible de traiter la moyenne et les équations de la partie IV.

## Partie I — Noyau de Dirichlet

Le noyau $D_n$ rassemble les exponentielles d'indices $-n$ à $n$ dans une seule fonction. Il servira à écrire l'écart entre $g$ et sa somme de Fourier partielle comme une intégrale oscillante.

### Q1
> [!INDICATION]
> Intégrer la somme terme à terme. Quel indice doit être isolé avant de prendre une primitive de l'exponentielle ?

#### Solution

La somme définissant $D_n$ est finie. Pour $k\ne0$, on a
$$\int_{-\pi}^{\pi}e^{ikt}\,dt=\frac{e^{ik\pi}-e^{-ik\pi}}{ik}.$$
Les deux exponentielles au numérateur valent $(-1)^k$, donc cette contribution est nulle. Pour $k=0$, on intègre la constante $1$ sur un intervalle de longueur $2\pi$. Cet indice apparaît exactement une fois, même si $n=0$. Ainsi
$$\boxed{\int_{-\pi}^{\pi}D_n(t)\,dt=2\pi.}$$

> [!METHODE]
> La moyenne d'une somme trigonométrique sur une période en extrait le coefficient d'indice zéro. Ici, il vaut $1$ : c'est l'intégrale, et non la moyenne, qui vaut $2\pi$.

### Q2
> [!INDICATION]
> Factoriser la somme par le terme de plus petit indice. Combien de termes reste-t-il à sommer ?

> [!INDICATION]
> Dans une différence d'exponentielles, extraire l'exponentielle de l'angle moyen pour faire apparaître un sinus.

#### Solution

Il y a $2n+1$ termes. Comme $q=e^{it}$ n'est pas égal à $1$, la formule géométrique s'applique :
$$\begin{aligned}
D_n(t)&=e^{-int}\sum_{j=0}^{2n}q^j\\
&=e^{-int}\frac{1-e^{i(2n+1)t}}{1-e^{it}}.
\end{aligned}$$
On utilise $1-e^{ia}=-2i e^{ia/2}\sin(a/2)$ dans les deux différences. L'angle du facteur exponentiel restant est $-nt+(2n+1)t/2-t/2$, donc nul. D'où
$$\boxed{D_n(t)=\frac{\sin\bigl((n+\tfrac12)t\bigr)}{\sin(t/2)}.}$$

> [!PIEGE]
> Le quotient n'est pas défini si $t\in2\pi\mathbb Z$, mais $D_n$ l'est : sa définition comme somme donne alors $2n+1$.

### Q3
> [!INDICATION]
> Choisir, dans une intégration par parties, de prendre une primitive du facteur oscillant. Examiner aussi le terme aux bornes : $h$ n'est pas supposée périodique.

#### Solution

Pour $\alpha>0$, on choisit comme primitive de $u\mapsto\sin(\alpha u)$ la fonction $u\mapsto-\cos(\alpha u)/\alpha$. Il vient
$$I_\alpha=-\frac{[h(u)\cos(\alpha u)]_{-\pi}^{\pi}}{\alpha}
+\frac{1}{\alpha}\int_{-\pi}^{\pi}h'(u)\cos(\alpha u)\,du.$$
Le terme de bord n'est pas nécessairement nul, mais, comme l'intégrale restante, il se majore en module. En prenant les normes uniformes sur $[-\pi,\pi]$,
$$|I_\alpha|\leq\frac{2\|h\|_\infty+2\pi\|h'\|_\infty}{\alpha}.$$
Ces normes sont finies par continuité sur un segment. **L'intégrale tend donc vers zéro**, avec même une estimation en $O(1/\alpha)$.

### Q4
> [!INDICATION]
> Partir d'un seul terme $c_k(g)e^{ikt}$. Regrouper les exponentielles avant de changer de variable.

> [!INDICATION]
> Après substitution, l'intervalle d'intégration n'est plus centré en zéro. Qu'est-ce qui permet de le translater sans changer l'intégrale ?

#### Solution

Dans la définition du coefficient, le facteur $e^{ikt}$ est indépendant de $x$. Par conséquent,
$$c_k(g)e^{ikt}=\frac{1}{2\pi}\int_{-\pi}^{\pi}g(x)e^{ik(t-x)}\,dx.$$
Posons $u=t-x$. Le signe de $dx=-du$ est compensé par le renversement des bornes, d'où
$$c_k(g)e^{ikt}=\frac{1}{2\pi}\int_{t-\pi}^{t+\pi}g(t-u)e^{iku}\,du.$$
À $t$ fixé, $u\mapsto g(t-u)e^{iku}$ est $2\pi$-périodique : c'est ici qu'intervient le fait que $k$ soit entier. L'intégrale est donc la même sur $[-\pi,\pi]$. On somme ensuite en $k$ ; la somme est finie, elle peut entrer sous l'intégrale. On reconnaît $D_n(u)$ :
$$\boxed{\sum_{k=-n}^{n}c_k(g)e^{ikt}=\frac{1}{2\pi}\int_{-\pi}^{\pi}g(t-u)D_n(u)\,du.}$$

> [!METHODE]
> Pour vérifier l'invariance de l'intégrale sur une période, considérer $a\mapsto\int_a^{a+T}p(u)\,du$. Si $p$ est continue et $T$-périodique, la dérivée vaut $p(a+T)-p(a)$, donc est nulle.

### Q5
> [!INDICATION]
> Comment représenter $g(t)$ par une intégrale faisant intervenir le même $D_n$ que dans Q4 ?

> [!INDICATION]
> Après avoir utilisé Q2, examiner le point où le dénominateur s'annule. Faire apparaître un taux d'accroissement de $g$.

#### Solution

Notons $S_n(t)=\sum_{k=-n}^n c_k(g)e^{ikt}$. Q1 permet d'écrire
$$g(t)=\frac{1}{2\pi}\int_{-\pi}^{\pi}g(t)D_n(u)\,du.$$
En retranchant cette identité à Q4, on obtient sous l'intégrale le produit $\bigl(g(t-u)-g(t)\bigr)D_n(u)$. Pour $u\ne0$ dans $[-\pi,\pi]$, on remplace $D_n(u)$ par le quotient de Q2. Le facteur qui multiplie le sinus du numérateur est alors
$$h_t(u)=\frac{g(t-u)-g(t)}{\sin(u/2)}.$$
En zéro, on utilise séparément les deux limites :
$$\begin{aligned}
\lim_{u\to0}\frac{g(t-u)-g(t)}{u}&=-g'(t),\\
\lim_{u\to0}\frac{\sin(u/2)}{u}&=\frac12.
\end{aligned}$$
On pose donc **$h_t(0)=-2g'(t)$**. La fonction est continue sur tout le segment et
$$\boxed{S_n(t)-g(t)=\frac{1}{2\pi}\int_{-\pi}^{\pi}h_t(u)\sin\bigl((n+\tfrac12)u\bigr)\,du.}$$

**Complément.** L'énoncé admet la classe $C^1$ de $h_t$. Pour en voir la raison, on peut écrire, pour $u\ne0$,
$$h_t(u)=-\frac{u}{\sin(u/2)}\int_0^1 g'(t-\theta u)\,d\theta.$$
Le quotient se prolonge en une fonction lisse en zéro par le développement du sinus. L'intégrale est de classe $C^1$ car $g''$ est continue.

### Q6
> [!INDICATION]
> Pour faire décroître le coefficient avec $|k|$, intégrer l'exponentielle plutôt que la dériver. Vérifier séparément les termes aux bornes des deux intégrations par parties.

#### Solution

Fixons $k\ne0$. Pour une fonction $p$ de classe $C^1$, l'intégration par parties donne
$$\int_{-\pi}^{\pi}p(x)e^{-ikx}\,dx=
\left[\frac{p(x)e^{-ikx}}{-ik}\right]_{-\pi}^{\pi}
+\frac{1}{ik}\int_{-\pi}^{\pi}p'(x)e^{-ikx}\,dx.$$
On choisit d'abord $p=g$, puis $p=g'$. Ces deux fonctions sont périodiques : pour la seconde, il suffit de dériver l'identité de périodicité de $g$. Dans les deux cas, les valeurs du produit aux bornes sont égales. On trouve
$$c_k(g)=\frac{1}{2\pi(ik)^2}\int_{-\pi}^{\pi}g''(x)e^{-ikx}\,dx.$$
L'exponentielle ayant pour module $1$,
$$|c_k(g)|\leq\frac{\|g''\|_\infty}{k^2}.$$
En prenant successivement $k=n$ et $k=-n$, on obtient **les deux estimations en $O(n^{-2})$**.

> [!PIEGE]
> Il n'est pas nécessaire de relier $c_{-n}(g)$ au conjugué de $c_n(g)$. Une telle symétrie est assurée pour une fonction réelle, alors que $g$ peut ici être complexe.

### Q7
> [!INDICATION]
> Distinguer deux questions : vers quoi tendent les sommes symétriques ? Pourquoi peut-on séparer les indices en deux séries convergentes ?

#### Solution

Fixons $t$. Dans Q5, $h_t$ ne dépend pas de $n$ et sa régularité $C^1$ est admise. Q3 s'applique donc à cette fonction avec $\alpha=n+\tfrac12$. On en déduit que $S_n(t)-g(t)$ tend vers zéro.

Il reste à préciser le sens de la somme demandée. D'après Q6, les modules des coefficients d'indices $k$ et $-k$, pour $k\geq1$, sont majorés par un multiple de $1/k^2$. Comme les exponentielles sont de module $1$, les deux séries convergent absolument, et même normalement en $t$. On peut couper $S_n(t)$ en deux sommes et passer à la limite dans chacune :
$$\boxed{g(t)=\sum_{n=0}^{\infty}c_n(g)e^{int}+\sum_{n=1}^{\infty}c_{-n}(g)e^{-int}.}$$

> [!METHODE]
> La majoration des coefficients prouve que les séries convergent ; elle ne dit pas, à elle seule, que leur somme est $g$. C'est la formule de l'erreur en Q5 qui identifie cette somme.

## Partie II — Coordonnées polaires

Autour de $m_0$, on note $g(r,t)=f(x_0+r\cos t,y_0+r\sin t)$. L'angle intervient de façon périodique : une dérivée en $t$ intégrée sur un tour complet pourra donc disparaître.

### Q8
> [!INDICATION]
> Dériver d'abord à angle fixé, puis à rayon fixé. Dans le second calcul, les coefficients $\cos t$ et $\sin t$ sont eux-mêmes à dériver.

> [!INDICATION]
> Écrire les coefficients de $f_{xx}$, $f_{xy}$ et $f_{yy}$ dans les deux dérivées secondes avant d'effectuer la combinaison demandée.

#### Solution

Posons $c=\cos t$, $s=\sin t$ et $p=(x_0+rc,y_0+rs)$. La distance de $p$ à $m_0$ est $|r|$, y compris pour $r<0$. Ainsi $p\in U$ pour tous les arguments considérés. L'application $(r,t)\mapsto p$ est lisse ; sa composée avec $f$ est de classe $C^2$.

Dans les calculs suivants, les dérivées de $f$ sont prises en $p$. À $t$ fixé, les coordonnées de $p$ sont affines en $r$, de dérivées $c$ et $s$. On trouve
$$\begin{aligned}
g_r&=cf_x+sf_y,\\
g_{rr}&=c^2f_{xx}+2csf_{xy}+s^2f_{yy}.
\end{aligned}$$
À $r$ fixé, la vitesse de $p$ est $(-rs,rc)$, et son accélération est $(-rc,-rs)$. La vitesse donne les termes de dérivées secondes de $f$ ; l'accélération fournit un terme de dérivées premières :
$$\begin{aligned}
g_t&=-rsf_x+rcf_y,\\
g_{tt}&=r^2(s^2f_{xx}-2csf_{xy}+c^2f_{yy})-r(cf_x+sf_y).
\end{aligned}$$
Le dernier terme vaut $-rg_r$. En ajoutant $r^2g_{rr}$ et $rg_r$ à $g_{tt}$, les termes croisés s'annulent et les deux termes diagonaux ont pour coefficient $r^2$. Il reste $r^2\Delta f(p)$, qui est nul. Ainsi
$$\boxed{r^2g_{rr}+rg_r=-g_{tt}.}$$

> [!PIEGE]
> Il n'y a pas besoin d'inverser les coordonnées polaires : on dérive une composée. Le calcul est donc valable au centre. Une formule qui commencerait par diviser par $r^2$ ne traiterait pas ce point.

### Q9
> [!INDICATION]
> Pour la régularité au bord $r=0$, utiliser le fait que $g$ est aussi définie pour des rayons signés. Sur quels rectangles compacts peut-on contrôler ses dérivées ?

> [!INDICATION]
> Intégrer Q8 sur un tour complet avant de simplifier par une puissance de $r$.

#### Solution

On étend $J$ à $]-\delta,\delta[$ par la même intégrale. Pour tout $0<\rho<\delta$, $g$ et ses deux premières dérivées en $r$ sont continues sur le compact $[-\rho,\rho]\times[-\pi,\pi]$. Elles y sont donc dominées par des constantes intégrables en $t$. Le théorème de dérivation sous l'intégrale s'applique deux fois :
$$J^{(j)}(r)=\int_{-\pi}^{\pi}\partial_r^j g(r,t)\,dt\qquad(j=1,2).$$
Les dérivées obtenues sont continues, et la restriction de $J$ à $[0,\delta[$ est de classe $C^2$.

Dans l'intégrale de Q8, les facteurs en $r$ sont indépendants de $t$. D'où
$$\begin{aligned}
r^2J''(r)+rJ'(r)&=-\int_{-\pi}^{\pi}g_{tt}(r,t)\,dt\\
&=-g_t(r,\pi)+g_t(r,-\pi)\\
&=0.
\end{aligned}$$
La dernière égalité tient à la périodicité de $g_t$. Pour $r>0$, on peut diviser par $r$. La fonction $r\mapsto rJ''(r)+J'(r)$ étant continue en zéro, la relation subsiste à la limite :
$$\boxed{rJ''(r)+J'(r)=0\qquad(0\leq r<\delta).}$$

### Q10
> [!INDICATION]
> Reconnaître la dérivée d'un produit. Quelle information au centre détermine la constante d'intégration ?

#### Solution

L'équation de Q9 s'écrit $(rJ'(r))'=0$. Il existe donc une constante $C$ telle que $rJ'(r)=C$ sur $]0,\delta[$. Comme $J'$ est continue en zéro, le membre de gauche tend vers zéro lorsque $r$ tend vers zéro. Ainsi $C=0$. On en déduit $J'(r)=0$ pour $r>0$, puis la constance de $J$ jusqu'en zéro par continuité.

Pour calculer la constante, on remarque que $g(0,t)=f(m_0)$ pour tout $t$. Après division par $2\pi$, on obtient la **propriété de la moyenne** :
$$\boxed{\frac{1}{2\pi}\int_{-\pi}^{\pi}f(x_0+r\cos t,y_0+r\sin t)\,dt=f(m_0)\qquad(0\leq r<\delta).}$$

> [!METHODE]
> Sur un intervalle ne contenant pas le centre, l'équation autoriserait une dérivée $C/r$. C'est la régularité au centre, et non la seule équation pour $r>0$, qui élimine cette possibilité.

## Partie III — Problème de Dirichlet

La propriété de la moyenne impose une contrainte aux extrema d'une fonction harmonique réelle. Elle va permettre de prouver l'unicité d'une solution à partir de ses valeurs au bord, sans avoir à connaître sa formule.

### Q11
> [!INDICATION]
> Traiter un maximum. Comparer toutes les valeurs sur un cercle à celle du centre, puis prendre la moyenne de leur différence.

#### Solution

Soit $M=f(m_0)$ le maximum global. Fixons une boule $B(m_0,\delta)$ incluse dans $U$, puis un rayon $r\in]0,\delta[$. Sur le cercle de ce rayon, considérons la fonction
$$H(t)=M-f(x_0+r\cos t,y_0+r\sin t).$$
Elle est à valeurs réelles positives ou nulles. Par Q10, son intégrale sur $[-\pi,\pi]$ est nulle. Si $H$ était strictement positive en un point, sa continuité la minorerait par une constante strictement positive sur un intervalle de longueur non nulle, ce qui rendrait son intégrale positive. Donc $H$ est identiquement nulle.

Le rayon était arbitraire ; ces cercles et leur centre remplissent la boule. Ainsi **$f$ vaut $f(m_0)$ sur toute boule ouverte centrée en $m_0$ et incluse dans $U$**. Pour un minimum de $f$, il suffit de considérer le maximum de $-f$, qui est également harmonique.

### Q12
> [!INDICATION]
> Si $f$ prend une valeur strictement positive, où son maximum sur le carré fermé peut-il être atteint ?

> [!INDICATION]
> Examiner l'ensemble de tous les points de maximum. Utiliser Q11 en chacun d'eux, et pas seulement en un premier point.

#### Solution

La continuité sur le carré compact $K$ assure l'existence d'un maximum $M$. Supposons $M>0$. Comme les valeurs au bord sont nulles, l'ensemble $E$ des points où $f=M$ est non vide et inclus dans le carré ouvert $U$.

Cet ensemble est fermé relativement à $U$ par continuité de $f$. Il est aussi ouvert dans $U$ : autour de chacun de ses points, il existe une boule incluse dans $U$, et sur cette boule Q11 impose $f=M$. Or $U$ est convexe, donc connexe. Plus explicitement, le long de tout segment joignant un point de $E$ à un point quelconque de $U$, l'ensemble des paramètres correspondant à $E$ est ouvert et fermé dans $[0,1]$ et contient $0$ ; c'est donc tout l'intervalle. Ainsi $E=U$.

Par continuité jusqu'au bord, on aurait alors $f=M$ aussi sur la frontière, ce qui contredit $M>0$. Donc $f\leq0$. Le même raisonnement s'applique à $-f$, qui a les mêmes propriétés. On a finalement **$f=0$ partout sur $K$.**

> [!METHODE]
> Variante pour ce carré : si $M>0$, l'ensemble des points de maximum est un compact disjoint du bord. Choisir celui de ces points dont l'abscisse est minimale. La boule fournie par Q11 contiendrait un autre point de maximum situé plus à gauche. Cet argument évite le recours à la connexité.

### Q13
> [!INDICATION]
> Le bord $y=0$ impose le profil en $x$ du produit. Choisir une normalisation du facteur en $y$ pour retrouver ce profil.

> [!INDICATION]
> Dans l'équation différentielle obtenue, chercher une solution qui s'annule d'emblée au bord supérieur. Pour l'unicité, revenir au problème avec données nulles au bord.

#### Solution

Si $\varphi(x)\psi(0)=\sin x$ pour tout $x$, alors $\psi(0)$ n'est pas nul. On peut multiplier un facteur par une constante et diviser l'autre par la même constante : choisissons $\psi(0)=1$ et $\varphi(x)=\sin x$. Ce choix assure déjà l'annulation sur les côtés $x=0$ et $x=2\pi$.

Pour une fonction $\psi$ de classe $C^2$, le calcul donne
$$\Delta(\sin x\,\psi(y))=\sin x\,\bigl(\psi''(y)-\psi(y)\bigr).$$
On cherche donc une solution de $\psi''=\psi$ qui s'annule en $2\pi$. Dans la base de solutions $\cosh(2\pi-y)$ et $\sinh(2\pi-y)$, seule la seconde s'annule en ce point et le coefficient de la première doit être nul. La condition en zéro fixe le dernier facteur :
$$\boxed{f_0(x,y)=\sin x\,\frac{\sinh(2\pi-y)}{\sinh(2\pi)}.}$$
Le dénominateur est non nul. La formule est lisse sur le carré, son laplacien est nul et le facteur en $y$ vaut bien $1$ en bas, $0$ en haut. Les quatre conditions de bord sont donc réalisées.

Soit maintenant $f$ une solution quelconque. Par linéarité du laplacien, $f-f_0$ est harmonique sur l'intérieur ; elle est continue sur le carré fermé et s'annule sur toute sa frontière. Q12 impose $f-f_0=0$. **L'unicité porte sur toutes les solutions**, pas seulement sur les fonctions à variables séparées.

## Partie IV — Développement en série

On se place au centre $O$ et on effectue, sur chaque cercle, le calcul de la partie II avec un poids $e^{-int}$. Ce poids permet de suivre l'effet du rayon sur une fréquence angulaire à la fois.

### Q14
> [!INDICATION]
> Dans Q8, multiplier par le facteur angulaire de la définition de $v_n$. Quelles dérivations peuvent sortir de l'intégrale ?

> [!INDICATION]
> Pour l'autre dérivée seconde, transférer les dérivations sur l'exponentielle par intégrations par parties.

#### Solution

Avec $g(r,t)=f(r\cos t,r\sin t)$ et $E_n(t)=e^{-int}$, on a
$$v_n(r)=\frac{1}{2\pi}\int_{-\pi}^{\pi}g(r,t)E_n(t)\,dt.$$
Les mêmes justifications de régularité qu'en Q9 valent sur chaque rectangle compact de rayons signés $|r|\leq\rho<R$ et d'angles $|t|\leq\pi$. Le poids est indépendant de $r$. Les deux premières dérivées de $v_n$ s'obtiennent donc en dérivant $g$ sous l'intégrale.

Pour traiter la variable angulaire, on utilise $E_n'=-inE_n$. Les produits $g_t E_n$ et $gE_n$ reprennent les mêmes valeurs en $-\pi$ et $\pi$. À rayon fixé,
$$\begin{aligned}
\int_{-\pi}^{\pi}g_{tt}E_n\,dt
&=in\int_{-\pi}^{\pi}g_tE_n\,dt\\
&=(in)^2\int_{-\pi}^{\pi}gE_n\,dt\\
&=-n^2\int_{-\pi}^{\pi}gE_n\,dt.
\end{aligned}$$
Dans Q8, le terme angulaire est $-g_{tt}$ : après intégration avec le poids $E_n/(2\pi)$, il donne donc $+n^2v_n$ au membre de droite. Finalement,
$$\boxed{r^2v_n''(r)+rv_n'(r)-n^2v_n(r)=0.}$$
Aucune étape n'a nécessité de diviser par $r$ ni par $n$. L'équation vaut sur $[0,R[$ et inclut le cas $n=0$.

### Q15
> [!INDICATION]
> Dériver deux fois la composée $s\mapsto v(e^s)$. Identifier dans la dérivée seconde la combinaison présente dans l'équation.

> [!INDICATION]
> L'équation transformée est à coefficients constants. Discuter les racines de son équation caractéristique selon l'indice.

#### Solution

Pour $0<r<R$, on écrit $r=e^s$. L'intervalle de définition de $s$ est $]-\infty,\ln R[$ si $R$ est fini et $\mathbb R$ si $R=+\infty$. Pour $w(s)=v(e^s)$, la règle de la chaîne donne
$$\begin{aligned}
w'(s)&=e^s v'(e^s),\\
w''(s)&=e^s v'(e^s)+e^{2s}v''(e^s).
\end{aligned}$$
L'équation $(E_n)$ est donc équivalente à $w''-n^2w=0$.

- Si $n\ne0$, les racines caractéristiques $|n|$ et $-|n|$ sont distinctes. Les solutions sont les combinaisons de $e^{|n|s}$ et de $e^{-|n|s}$. Le retour à $r$ donne
$$\boxed{v(r)=A r^{|n|}+B r^{-|n|}.}$$
- Si $n=0$, l'équation est $w''=0$, donc $w(s)=A+Bs$. Cette fois,
$$\boxed{v(r)=A+B\ln r.}$$

Les constantes $A$ et $B$ sont complexes. À ce stade, on résout seulement sur $]0,R[$ : aucune condition en zéro ne leur a encore été imposée.

> [!PIEGE]
> Remplacer $n$ par zéro dans les deux puissances de la première formule donnerait deux fois la même solution. On manquerait le logarithme, issu de la solution $w(s)=s$.

### Q16
> [!INDICATION]
> Parmi les solutions sur l'intervalle ouvert, lesquelles peuvent avoir une limite finie au centre ? Comparer avec la définition intégrale de $v_n$.

#### Solution

Le coefficient $v_n$ n'est pas une solution quelconque de $(E_n)$ : il est continu en $r=0$ d'après Q14. Pour $n\ne0$, le terme $A r^{|n|}$ tend vers zéro. Il ne pourrait donc pas compenser un terme $B r^{-|n|}$ de module non borné. Il faut $B=0$, puis $v_n(0)=0$. Cela s'accorde avec le fait que la moyenne de $f(0,0)e^{-int}$ est nulle pour $n\ne0$.

Pour $n=0$, la seule solution $A+B\ln r$ ayant une limite finie en zéro est constante. Sa valeur se lit dans l'intégrale : $v_0(0)=f(0,0)$. En notant $a_n$ le coefficient conservé dans chaque cas, il vient
$$\boxed{v_n(r)=a_n r^{|n|}\qquad(n\in\mathbb Z,\ 0\leq r<R),}$$
où $r^0$ désigne la constante $1$. Le nombre $a_n$ est indépendant du rayon : pour le déterminer, il suffit de connaître $v_n$ en un seul rayon strictement positif.

### Q17
> [!INDICATION]
> Fixer le rayon et appliquer le résultat de la partie I à une fonction de l'angle seul. Que désignent exactement ses coefficients ?

#### Solution

Pour $r$ fixé, notons $g_r(t)=f(r\cos t,r\sin t)$ dans cette question. C'est une fonction de classe $C^2$ sur $\mathbb R$, de période $2\pi$. Par définition de l'intégrale de Fourier, $c_n(g_r)=v_n(r)$. La formule de Q7 donne donc
$$g_r(t)=\sum_{n=0}^{\infty}v_n(r)e^{int}+\sum_{n=1}^{\infty}v_{-n}(r)e^{-int}.$$
Pour $n\geq1$, les deux coefficients radiaux ont la même puissance $r^n$, mais ce sont respectivement $a_n$ et $a_{-n}$ qui la multiplient. D'où
$$\boxed{f(r\cos t,r\sin t)=\sum_{n=0}^{\infty}a_n(re^{it})^n+\sum_{n=1}^{\infty}a_{-n}(re^{-it})^n.}$$
La convergence absolue pour chaque rayon découle de la partie I. En $r=0$, seule la constante $a_0=f(0,0)$ subsiste.

> [!METHODE]
> En notation complexe, $re^{it}$ est le point $z$ et $re^{-it}$ son conjugué. Le développement comporte des puissances de $z$ **et** des puissances de $\bar z$ ; le terme constant n'est compté qu'une fois.

### Q18
> [!INDICATION]
> Partir de la définition intégrale pour borner un coefficient sans avoir à majorer toute la série.

> [!INDICATION]
> L'inégalité obtenue est valable pour chaque rayon, alors que $a_n$ est indépendant du rayon. Exploiter la taille du domaine de $f$.

#### Solution

Soit $M$ un majorant de $|f|$ sur le plan entier. Pour tout $r>0$ et tout $n\in\mathbb Z$, on a
$$\begin{aligned}
|v_n(r)|&\leq\frac{1}{2\pi}\int_{-\pi}^{\pi}|f(r\cos t,r\sin t)|\,dt\\
&\leq M.
\end{aligned}$$
Comme $v_n(r)=a_n r^{|n|}$, il vient $|a_n|\leq M/r^{|n|}$. Fixons $n\ne0$. Le plan contient des cercles de rayons arbitrairement grands et $M$ ne change pas avec le rayon. En faisant tendre $r$ vers l'infini, on obtient $a_n=0$. Q17 montre alors que **$f$ est identiquement égale à $a_0$**.

> [!METHODE]
> On a fait tendre le rayon vers l'infini dans une inégalité pour **un seul coefficient**, pas dans une somme infinie. Sur un disque fini, le même calcul au rayon $\rho<R$ borne $|a_n|$ par $M_\rho/\rho^{|n|}$, où $M_\rho$ est le maximum de $|f|$ sur le cercle. Cela donne, sur tout disque de rayon strictement inférieur à $\rho$, une majoration géométrique des termes du développement.

## Partie V — Théorème de D'Alembert-Gauss

Pour $z=x+iy$, on étudie la fonction $f(x,y)=P(z)$ par dérivation en les deux variables réelles. La preuve finale utilisera l'inverse de $f$ : il faut donc savoir où cet inverse est défini et sur quel domaine il est borné.

### Q19
> [!INDICATION]
> Dériver un monôme $(x+iy)^k$ suivant $x$, puis suivant $y$. Quel facteur revient à chaque dérivation suivant $y$ ?

#### Solution

Chaque monôme est polynomial en $x$ et $y$, de sorte que $f$ est de classe $C^\infty$. Pour $k\geq1$, la dérivée de $(x+iy)^k$ suivant $x$ est $k(x+iy)^{k-1}$ ; sa dérivée suivant $y$ est $ik(x+iy)^{k-1}$. En sommant avec les coefficients de $P$, puis en appliquant le même calcul à $P'$, on obtient
$$\begin{aligned}
\frac{\partial f}{\partial x}(x,y)&=P'(z),\\
\frac{\partial f}{\partial y}(x,y)&=iP'(z),\\
\frac{\partial^2 f}{\partial x^2}(x,y)&=P''(z),\\
\frac{\partial^2 f}{\partial y^2}(x,y)&=-P''(z).
\end{aligned}$$
Le signe moins de la dernière ligne provient de $i^2=-1$. La somme des deux dérivées secondes étant nulle, **$f$ est harmonique sur le plan.**

### Q20
> [!INDICATION]
> Calculer la dérivée seconde de $1/f$ suivant une variable à la fois. Outre $\Delta f$, quels termes de dérivées premières faudra-t-il simplifier ?

> [!INDICATION]
> Utiliser la relation particulière entre les deux dérivées premières calculées en Q19.

#### Solution

Comme $f$ ne s'annule pas sur $U$, la fonction $g=1/f$ y est de classe $C^2$ ; on peut aussi le voir en écrivant $g=\bar f/|f|^2$. Pour $j=x$ ou $j=y$, la règle du quotient donne
$$\begin{aligned}
g_j&=-\frac{f_j}{f^2},\\
g_{jj}&=-\frac{f_{jj}}{f^2}+\frac{2(f_j)^2}{f^3}.
\end{aligned}$$
On additionne les deux formules de dérivée seconde :
$$\Delta g=-\frac{\Delta f}{f^2}+\frac{2}{f^3}\bigl((f_x)^2+(f_y)^2\bigr).$$
Le premier terme est nul par Q19. Pour le second, ce sont des **carrés complexes**, non des carrés de modules. Comme $f_y=if_x$, leur somme est également nulle. Ainsi $\boxed{\Delta g=0\text{ sur }U}$.

> [!PIEGE]
> L'inverse d'une fonction harmonique qui ne s'annule pas n'est pas nécessairement harmonique. Par exemple, $f(x,y)=x$ sur $x>0$ est harmonique, mais le laplacien de $1/x$ vaut $2/x^3$. La relation $f_y=if_x$ a donc un rôle essentiel ici.

### Q21
> [!INDICATION]
> Séparer le terme dominant du reste du polynôme. Chercher une minoration qui ne dépende pas de l'argument de $z$.

#### Solution

Écrivons $P(X)=b_dX^d+\sum_{k=0}^{d-1}b_kX^k$, avec $b_d\ne0$ et $d\geq1$. Pour $z\ne0$, on compare le polynôme à $z^d$ :
$$\left|\frac{P(z)}{z^d}-b_d\right|\leq \sum_{k=0}^{d-1}\frac{|b_k|}{|z|^{d-k}}.$$
Tous les exposants du dénominateur sont strictement positifs. La somme, finie, tend vers zéro lorsque $|z|$ tend vers l'infini. Il existe donc $A_0>0$ tel que, pour $|z|\geq A_0$, le membre de droite soit au plus $|b_d|/2$. Par l'inégalité triangulaire inverse,
$$|P(z)|\geq\frac{|b_d|}{2}|z|^d\qquad(|z|\geq A_0).$$
Cette minoration tend vers l'infini. En prenant $A=\max\bigl(A_0,(2/|b_d|)^{1/d}\bigr)$, on a bien
$$\boxed{|z|\geq A\ \Longrightarrow\ |P(z)|\geq1.}$$

> [!PIEGE]
> Il faut contrôler toutes les directions complexes, pas seulement $P(x)$ pour $x$ réel positif. La majoration en fonction de $|z|$ assure cette uniformité sans utiliser de factorisation de $P$ en racines.

### Q22
> [!INDICATION]
> Supposer qu'un polynôme non constant n'ait aucune racine. Sur quel ouvert la fonction de Q20 serait-elle alors harmonique ?

> [!INDICATION]
> Pour appliquer Q18, séparer le contrôle à grande distance de celui sur un compact.

#### Solution

**Énoncé.** Tout polynôme non constant de $\mathbb C[X]$ possède au moins une racine dans $\mathbb C$. Sous sa forme factorisée, le théorème affirme qu'un polynôme de degré $d\geq1$ possède $d$ racines complexes comptées avec leurs multiplicités.

**Preuve de l'existence d'une racine.** Supposons au contraire que $P(z)\ne0$ pour tout $z\in\mathbb C$. La fonction
$$g(x,y)=\frac{1}{P(x+iy)}$$
est alors définie et harmonique sur **tout** $\mathbb R^2$ par Q20. Pour la borner, distinguons deux régions :

- Si $|x+iy|\geq A$, Q21 donne directement $|g(x,y)|\leq1$.
- Si $|x+iy|\leq A$, on est dans un disque fermé et borné, donc compact. La fonction $|g|$, continue puisque le dénominateur ne s'annule pas, y atteint un maximum fini.

On dispose donc d'un majorant sur le plan entier. Q18 impose que $g$ soit constante. Elle ne prend pas la valeur zéro, donc son inverse est également constant : $P$ serait constant, contrairement à l'hypothèse. Cela prouve l'existence d'une racine.

**Passage à la factorisation.** Une racine $z_1$ permet d'écrire $P=(X-z_1)Q$ avec $\deg Q=d-1$. Tant que le quotient est non constant, on lui applique le résultat d'existence. Il vient
$$\boxed{P(X)=b_d\prod_{j=1}^{d}(X-z_j),}$$
où $b_d$ est le coefficient dominant et où les $z_j$ ne sont pas nécessairement distincts.

## Bilan

- **Convergence et identification.** En Fourier, la décroissance des coefficients règle la convergence ; une estimation de l'erreur identifie la somme. Les deux raisonnements de Q7 sont distincts.
- **Rôle du centre.** L'équation radiale se résout plus facilement sur $r>0$, mais sa solution pertinente est choisie grâce à la régularité en $r=0$. C'est le même mécanisme en Q10 et en Q16.
- **Données au bord.** Pour construire une solution, on peut exploiter la forme du bord non nul, ici $\sin x$. Pour prouver l'unicité, on soustrait deux solutions et on étudie le problème à bord nul.
- **Rôle de l'infini.** Là où la régularité au centre éliminait les puissances négatives, la bornitude sur le plan élimine les puissances positives. Dans la preuve de d'Alembert-Gauss, l'hypothèse « sans racine » donne le domaine entier et la croissance du polynôme fournit le contrôle à l'infini : les deux hypothèses de Q18 sont ainsi réunies.
