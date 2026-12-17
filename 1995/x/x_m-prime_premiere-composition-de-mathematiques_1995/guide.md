# X M prime — Première composition de mathématiques 1995 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Ce problème en dix questions étudie l'équation

$$D_1D_2u-aD_1u-bD_2u=v$$

avec la condition que $u$ s'annule sur chacun des axes. Les questions 1 à 6 construisent une norme qui contrôle toutes les dérivées et démontrent la complétude de l'espace associé. Les questions 7 et 8 résolvent le problème sur un carré centré à l'origine, d'abord dans ces espaces normés, puis parmi toutes les fonctions lisses. Les questions 9 et 10 exploitent le cas $a=1$, $b=0$ pour obtenir une récurrence sur les dérivées à l'origine et une solution explicite.

Les Q1 à Q4 et Q5 a) se traitent à partir de la définition et font gagner du temps. La preuve de complétude de Q6 et les trois estimations de Q7 a) demandent davantage de soin. La partie III est abordable en revenant directement à l'équation (3), même si la construction de la partie II a pris du temps. Pour chaque question, essayer d'abord de construire le raisonnement, puis reprendre la recherche après la lecture d'une indication.

## Partie I

Pour un multi-indice $\alpha=(p,q)\in\mathbb N^2$, la quantité $|\alpha|=p+q$ est l'ordre total de la dérivation $D^\alpha=D_1^pD_2^q$. À ordre fixé $n$, il y a $n+1$ couples à considérer. Le poids $L^nM_n$ permet de comparer des dérivées de différents ordres dans la même norme.

### Q1

> [!INDICATION]
> Diviser chaque estimation par son poids et interpréter l'ensemble des constantes admissibles. Quelle dérivée suffit pour prouver la séparation ?

#### Solution

**Rappel de cours.** Pour une norme sur un espace vectoriel complexe, l'homogénéité fait intervenir le module du scalaire. La séparation consiste à montrer que le vecteur de norme nulle est le vecteur nul.

Pour toute fonction lisse, on définit la quantité suivante, éventuellement infinie, en posant $\|D^\alpha u\|_\infty=+\infty$ pour une dérivée non bornée.

$$N(u)=\sup_{\alpha\in\mathbb N^2}\frac{\|D^\alpha u\|_\infty}{L^{|\alpha|}M_{|\alpha|}}.$$

Une constante positive est admissible si elle majore chacun des quotients. Par conséquent, $E_M^L$ est l'ensemble où $N$ est finie et $\|u\|_M^L=N(u)$ sur cet ensemble. L'identification reste valide si $N(u)=0$, car l'infimum des constantes strictement positives vaut alors $0$.

Pour $u,w\in E_M^L$, la norme uniforme vérifie l'inégalité triangulaire à chaque ordre.

$$\|D^\alpha(u+w)\|_\infty\le \|D^\alpha u\|_\infty+\|D^\alpha w\|_\infty.$$

Après division par le poids et passage au supremum, on a $N(u+w)\le N(u)+N(w)$. La linéarité de $D^\alpha$ donne de même $N(\lambda u)=|\lambda|N(u)$ pour $\lambda\in\mathbb C$. Ces deux propriétés établissent la stabilité par combinaisons linéaires. La fonction nulle appartient à l'ensemble.

Enfin, le quotient d'ordre zéro donne

$$\|u\|_\infty\le M_0 N(u).$$

Si $N(u)=0$, cette majoration impose $u=0$. **On a bien un espace vectoriel complexe normé par $\|\cdot\|_M^L$.**

### Q2

> [!INDICATION]
> Comparer les poids pour un ordre fixé, puis regarder dans quel sens varie un quotient quand son dénominateur augmente.

#### Solution

Les deux comparaisons de l'énoncé portent sur des quantités positives. À chaque ordre $n$, elles donnent

$$(L')^nM'_n\le (L'')^nM''_n.$$

Prenons $u\in E_{M'}^{L'}$. Ses quotients pour les poids $(L'',M'')$ sont au plus ceux pour $(L',M')$. Leur supremum est donc fini et majoré par $\|u\|_{M'}^{L'}$. On obtient

$$\boxed{E_{M'}^{L'}\subseteq E_{M''}^{L''}}.$$

Sur le premier espace, la comparaison est

$$\boxed{\|u\|_{M''}^{L''}\le \|u\|_{M'}^{L'}}.$$

### Q3

> [!INDICATION]
> Pour construire un poids $M_n$, regarder simultanément toutes les dérivées d'ordre total $n$. Combien y en a-t-il ?

#### Solution

Si $u$ appartient à l'un des espaces, la borne qui définit cet espace rend $\|D^\alpha u\|_\infty$ finie pour chaque $\alpha$, y compris pour $\alpha=(0,0)$.

Supposons maintenant que toutes les dérivées d'une fonction lisse $u$ sont bornées. On choisit le poids

$$M_n=1+L^{-n}\max_{|\alpha|=n}\|D^\alpha u\|_\infty.$$

L'ensemble des indices de ce maximum est fini. Le terme $1$ assure la stricte positivité même si toutes les dérivées d'un ordre donné s'annulent. À cet ordre, $L^nM_n$ majore tous les $\|D^\alpha u\|_\infty$. Ainsi $u\in E_M^L$ et $\|u\|_M^L\le 1$. **La réunion demandée est l'ensemble des fonctions lisses dont toutes les dérivées, fonction comprise, sont bornées sur $\Omega$.**

### Q4

> [!INDICATION]
> Exprimer $D^\alpha(D^\beta u)$ en une seule dérivée de $u$. Comparer le poids associé à son ordre et le poids de l'espace d'arrivée.

#### Solution

Comme $u$ est lisse, les dérivées partielles commutent. On a $D^\alpha D^\beta u=D^{\alpha+\beta}u$, d'ordre $|\alpha|+|\beta|$. Pour $u\in E_M^L$, la définition de la norme donne

$$\|D^\alpha D^\beta u\|_\infty\le \|u\|_M^L L^{|\alpha|+|\beta|}M_{|\alpha|+|\beta|}.$$

Le poids de l'espace d'arrivée est $L^{|\alpha|}M'_{|\alpha|}$, où $M'_n=M_{n+|\beta|}$. La division absorbe le décalage de $M$ et fait apparaître le facteur $L^{|\beta|}$, indépendant de $\alpha$. Ainsi $D^\beta$ envoie $E_M^L$ dans $E_{M'}^L$ et

$$\boxed{\|D^\beta\|_{E_M^L\to E_{M'}^L}\le L^{|\beta|}}.$$

**Rappel de cours.** Pour une application linéaire, une estimation de la norme de l'image par une constante fois la norme de l'antécédent donne la continuité et la même majoration pour la norme d'opérateur.

### Q5

> [!INDICATION]
> Calculer le module de l'exponentielle complexe puis celui des facteurs apportés par chaque dérivation.

> [!INDICATION]
> Pour b), isoler la contrainte d'ordre zéro. Pour les autres ordres, prendre les racines $n$-ièmes afin de comparer les taux de variation exponentiels.

#### Solution

**a)** La partie imaginaire de l'exposant dans $u_h=e^{h(x_1+i x_2)}$ donne un facteur de module $1$. Ainsi $|u_h(x)|=e^{hx_1}$ et le supremum sur la bande $|x_1|<r$ vaut $e^{hr}$, par passage à la limite lorsque $x_1\to r^-$.

Pour $\alpha=(p,q)$, on obtient

$$D^{(p,q)}u_h=h^p(ih)^q u_h.$$

En prenant le module, puis le supremum, il vient

$$\|D^{(p,q)}u_h\|_\infty=h^{p+q}e^{hr}.$$

Le quotient de Q1 ne dépend donc que de l'ordre total. L'appartenance à $E_M^L$ avec norme au plus $1$ équivaut à la condition suivante à tout ordre $n\ge 0$.

$$\boxed{M_n\ge e^{hr}\left(\frac hL\right)^n}.$$

**b)** Supposons qu'un $h>0$ convienne. L'inégalité pour $n=0$ donne $M_0\ge e^{hr}>1$. Pour $n\ge 1$, elle donne

$$M_n^{1/n}\ge e^{hr/n}\frac hL.$$

Le membre de droite est au moins $h/L$. Il faut donc que $\rho=\inf_{n\ge 1}M_n^{1/n}$ soit strictement positif.

Réciproquement, si $M_0>1$ et $\rho>0$, on peut choisir $h>0$ assez petit pour avoir $e^{hr}\le M_0$ et $(h/L)e^{hr}\le \rho$. La première inégalité est possible puisque $e^{hr}$ tend vers $1$ quand $h\to0^+$. La seconde est possible puisque $(h/L)e^{hr}$ tend vers $0$. Pour $n\ge 1$, on a

$$e^{hr}\left(\frac hL\right)^n\le \left(e^{hr}\frac hL\right)^n.$$

Le membre de droite est au plus $\rho^n$, lui-même au plus $M_n$. La condition d'ordre zéro est assurée par le choix de $h$. Les deux conditions caractérisant les suites $M$ sont donc

$$\boxed{M_0>1}.$$

$$\boxed{\inf_{n\ge 1}M_n^{1/n}>0}.$$

> [!METHODE]
> On peut remplacer l'infimum sur tous les indices positifs par la limite inférieure à l'infini. Si cette dernière est positive, les racines sont minorées à partir d'un certain rang et le minimum des premières racines est également positif.

### Q6

> [!INDICATION]
> Partir d'une suite de Cauchy et considérer la convergence uniforme de chaque dérivée à ordre fixé.

> [!INDICATION]
> Relier deux limites d'ordres successifs par une intégrale le long d'un segment parallèle à un axe. Pour retrouver la norme pondérée, utiliser ensuite l'inégalité de Cauchy où toutes les dérivées sont contrôlées par le même $\varepsilon$.

#### Solution

Soit $(u_k)$ une suite de Cauchy dans $E_M^L$. Pour tout $\alpha$ fixé,

$$\|D^\alpha u_k-D^\alpha u_\ell\|_\infty\le L^{|\alpha|}M_{|\alpha|}\|u_k-u_\ell\|_M^L.$$

Les fonctions $D^\alpha u_k$ forment donc une suite uniformément de Cauchy. La complétude de $\mathbb C$ donne des limites ponctuelles et le critère de Cauchy uniforme donne la convergence uniforme vers ces limites. On note $g_\alpha$ la limite correspondante. Elle est continue par convergence uniforme et bornée comme limite uniforme de fonctions bornées.

Soit $e_i$ le $i$-ième vecteur de la base canonique. Pour chaque $x\in\Omega$, l'ouverture de $\Omega$ garantit que le segment joignant $x$ et $x+te_i$ y est contenu pour $|t|$ assez petit. On applique le théorème fondamental de l'analyse à la restriction de $D^\alpha u_k$ à ce segment.

$$D^\alpha u_k(x+te_i)-D^\alpha u_k(x)=\int_0^t D^{\alpha+e_i}u_k(x+se_i)\,\mathrm ds.$$

Les deux suites de fonctions qui figurent dans l'identité convergent uniformément. On passe donc à la limite.

$$g_\alpha(x+te_i)-g_\alpha(x)=\int_0^t g_{\alpha+e_i}(x+se_i)\,\mathrm ds.$$

En divisant par $t$ et en utilisant la continuité de $g_{\alpha+e_i}$, on obtient $D_i g_\alpha=g_{\alpha+e_i}$. Cela vaut pour chaque $\alpha$ et chaque $i$. Par récurrence, $u=g_{(0,0)}$ est lisse et toutes ses dérivées sont les $g_\alpha$.

Il reste à passer de la convergence uniforme à chaque ordre à la convergence dans $E_M^L$. Pour $\varepsilon>0$, choisissons $N$ tel que $\|u_k-u_\ell\|_M^L\le\varepsilon$ pour tous $k,\ell\ge N$. Ce même $N$ donne, pour tout $\alpha$,

$$\|D^\alpha(u_k-u_\ell)\|_\infty\le\varepsilon L^{|\alpha|}M_{|\alpha|}.$$

On fixe $k\ge N$ et $\alpha$, puis on fait tendre $\ell$ vers l'infini. À la limite,

$$\|D^\alpha(u_k-u)\|_\infty\le\varepsilon L^{|\alpha|}M_{|\alpha|}.$$

Le même $\varepsilon$ convient à tous les quotients. Donc $u_k-u$ appartient à $E_M^L$ avec norme au plus $\varepsilon$, ce qui prouve aussi l'appartenance de $u$ et la convergence en norme. **L'espace $E_M^L$ est un espace de Banach.**

> [!PIEGE]
> Une convergence uniforme séparée pour chaque dérivée donne a priori un rang qui dépend de l'ordre. L'inégalité de Cauchy dans la norme pondérée fournit le rang commun dont on a besoin au moment de prendre le supremum.

## Partie II

Le domaine est $\Omega_r=(-r,r)^2$ et le décalage est $M'_n=M_{n+1}$. Dans Q7, on utilise séparément les deux bornes sur $L$. La borne $rL\le 1$ sert à estimer les intégrations qui subsistent et $L>|a|+|b|$ permet de sommer les itérations.

### Q7

> [!INDICATION]
> Pour a), intégrer l'équation suivant les deux variables à partir des axes. Pour la norme, distinguer les dérivées qui font disparaître deux, une ou aucune des intégrations.

> [!INDICATION]
> Pour b), utiliser Q4 avant d'appliquer la double primitive. En c), transformer le système en une équation affine dans l'espace complet, puis itérer sa partie linéaire.

#### Solution

**a)** Pour $v\in C^\infty(\Omega_r)$, on définit la double primitive

$$\boxed{T(v)(x_1,x_2)=\int_0^{x_1}\int_0^{x_2}v(s,t)\,\mathrm dt\,\mathrm ds}.$$

Le théorème fondamental de l'analyse appliqué successivement dans les deux variables donne, pour toute fonction lisse $u$,

$$T(D_1D_2u)(x_1,x_2)=u(x_1,x_2)-u(x_1,0)-u(0,x_2)+u(0,0).$$

Si les deux traces de $u$ sont nulles, cette identité impose $u=T(v)$. Réciproquement, la double primitive s'annule sur chaque axe, et en dérivant par rapport à chacune des deux bornes on obtient $D_1D_2T(v)=v$. Elle est lisse. En effet, autour de tout point de $\Omega_r$, les intégrations et leurs dérivations successives mettent en jeu des fonctions lisses sur des rectangles compacts contenus dans $\Omega_r$. On a ainsi existence et unicité pour tout $v\in C^\infty(\Omega_r)$.

Prenons ensuite $v\in E_{M'}^L$ et notons $C=\|v\|_{M'}^L$. Le contrôle de tout terme dérivé d'ordre $j$ est

$$\|D^\gamma v\|_\infty\le C L^j M_{j+1}$$

pour $|\gamma|=j$. Avec $\alpha=(p,q)$ et $n=p+q$, trois situations se présentent.

- Si $p,q\ge1$, on a $D^{(p,q)}T(v)=D^{(p-1,q-1)}v$. La dérivée restante est d'ordre $n-2$. Ainsi

  $$\|D^\alpha T(v)\|_\infty\le C L^{n-2}M_{n-1}.$$

  La croissance de $M$ donne la majoration par $C L^{n-2}M_n$.
- Si $p\ge1$ et $q=0$, une intégration subsiste.

  $$D^{(p,0)}T(v)(x_1,x_2)=\int_0^{x_2}D^{(p-1,0)}v(x_1,t)\,\mathrm dt.$$

  Lorsque $q\ge1$ et $p=0$, on intègre de même de $0$ à $x_1$ la dérivée $D^{(0,q-1)}v(s,x_2)$. Dans les deux cas, la longueur absolue de l'intégration est au plus $r$ et l'ordre de la dérivée de $v$ vaut $n-1$. Donc

  $$\|D^\alpha T(v)\|_\infty\le C r L^{n-1}M_n.$$

  Ici $rL\le 1$ donne la majoration par $C L^{n-2}M_n$.
- Si $p=q=0$, l'intégrale est double et $\|v\|_\infty\le C M_1$. D'où

  $$\|T(v)\|_\infty\le C r^2 M_1.$$

  Comme $M_1=M_0$ et $r^2\le L^{-2}$, on retrouve la même majoration avec $n=0$.

Après division par le poids $L^nM_n$, la borne commune est $CL^{-2}$. La double primitive définit donc une application linéaire continue avec

$$\boxed{\|T\|_{E_{M'}^L\to E_M^L}\le L^{-2}}.$$

**b)** La Q4 appliquée aux deux multi-indices d'ordre $1$ donne

$$\|aD_1u+bD_2u\|_{M'}^L\le L(|a|+|b|)\|u\|_M^L.$$

En appliquant a), on en déduit que $A(u)=T(aD_1u+bD_2u)$ est linéaire et continu de $E_M^L$ dans lui-même, avec

$$\boxed{\|A\|_{E_M^L\to E_M^L}\le\frac{|a|+|b|}{L}}.$$

**c)** L'équation du système (1) s'écrit $D_1D_2u=v+aD_1u+bD_2u$. Avec les deux conditions sur les axes, la question a) la rend équivalente à

$$u=T(v)+A(u).$$

Posons $k=(|a|+|b|)/L$. Comme $k<1$, on peut construire la solution en posant $u_0=0$ et $u_{j+1}=T(v)+A(u_j)$. En développant l'itération, $u_{j+1}-u_j=A^jT(v)$. D'après b),

$$\|u_{j+1}-u_j\|_M^L\le k^j\|T(v)\|_M^L.$$

Les sommes des bornes géométriques sur les queues tendent vers zéro. Ainsi $(u_j)$ est de Cauchy et converge dans $E_M^L$ par Q6. On obtient

$$\boxed{u=\sum_{j=0}^{\infty}A^j T(v)}.$$

La continuité de $A$ permet de passer à la limite dans la relation d'itération. On a donc bien une solution du système. Pour l'unicité, la différence $w$ de deux points fixes vérifie $w=A(w)$. L'estimation $\|w\|_M^L\le k\|w\|_M^L$ force $w=0$. **La solution est unique dans $E_M^L$.**

> [!METHODE]
> Pour un point fixe affine $u=f+A(u)$, les différences entre deux itérés successifs se propagent par $A$ seul. Une borne stricte sur la norme de $A$ donne des écarts sommables. La complétude assure alors que la limite appartient à l'espace où l'on a fait les estimations.

### Q8

> [!INDICATION]
> Examiner un carré dont l'adhérence est contenue dans le domaine. Appliquer Q3 en renforçant la construction des poids pour obtenir la croissance et l'égalité des deux premiers termes.

> [!INDICATION]
> Pour comparer deux solutions lisses sur un même carré, les restreindre à un carré strictement intérieur et chercher des poids qui conviennent aux deux à la fois. Utiliser ensuite l'unicité sur les recouvrements.

#### Solution

Fixons $L\in ]|a|+|b|,1/r]$. Pour chaque rayon $s\le r$, on a encore $L\le1/s$. Pour $0<t<s$ et pour une fonction $f$ lisse sur $\Omega_s$, l'adhérence $\overline{\Omega_t}$ est un compact de son domaine. Chaque dérivée de $f$ y est donc bornée. Pour une famille finie $\mathcal F$ de telles fonctions, posons

$$B_j=\max_{f\in\mathcal F}\ \max_{|\alpha|=j}L^{-j}\sup_{\overline{\Omega_t}}|D^\alpha f|.$$

On remplace ces bornes par leurs maxima successifs, en regroupant les ordres $0$ et $1$ dès le premier poids,

$$M_n=1+\max_{0\le j\le\max(n,1)} B_j.$$

Alors $M$ est positive, croissante et vérifie $M_0=M_1$. La définition assure $f|_{\Omega_t}\in E_M^L(\Omega_t)$ pour tout $f\in\mathcal F$. Par la croissance de $M$, on a $M'_n\ge M_n$ et Q2 donne également $f|_{\Omega_t}\in E_{M'}^L(\Omega_t)$.

**Unicité sur $\Omega_s$.** Supposons que $u_1$ et $u_2$ soient deux solutions lisses sur $\Omega_s$ pour un même second membre $v$. Pour chaque $0<t<s$, appliquons la construction avec $\mathcal F=\{u_1,u_2,v\}$. Sur $\Omega_t$, les deux inconnues sont maintenant dans le même espace $E_M^L$ et leur second membre est dans $E_{M'}^L$. La Q7 c) appliquée à ce carré donne $u_1=u_2$ sur $\Omega_t$. Comme ces carrés recouvrent $\Omega_s$, l'unicité vaut dans $C^\infty(\Omega_s)$.

**Existence sur $\Omega_r$.** Pour chaque $s\in ]0,r[$, prenons le carré intérieur $\Omega_s$ et appliquons la construction des poids à la famille réduite à $v$, lisse sur $\Omega_r$. La Q7 c) fournit une solution $u_s$ sur $\Omega_s$. Si $0<s<s'<r$, la restriction de $u_{s'}$ et $u_s$ sont deux solutions lisses sur $\Omega_s$. Elles coïncident donc d'après l'unicité qui précède, même si leurs poids d'origine diffèrent.

Pour chaque $x\in\Omega_r$, la valeur $u_s(x)$ est alors indépendante du carré $\Omega_s$ qui le contient. Elle définit une fonction qui, au voisinage de chaque point, coïncide avec une solution lisse. Les deux conditions sur les axes sont également satisfaites sur chaque carré et donc sur leur réunion. **Le système (1) admet une unique solution lisse sur $\Omega_r$.**

> [!PIEGE]
> La régularité sur un carré ouvert autorise une dérivée à devenir non bornée près du bord. Le recours à un carré strictement intérieur est ce qui permet d'obtenir les poids par compacité.

## Partie III

Avec $a=1$ et $b=0$, l'équation devient $D_1D_2u-D_1u=v$. La dérivation suivant $x_1$ se factorise. On peut exploiter cette structure soit sur les dérivées à l'origine, soit directement sur les fonctions.

### Q9

> [!INDICATION]
> Déduire des traces les coefficients dont un indice est nul. Dériver ensuite l'équation en choisissant les indices pour obtenir une différence de deux coefficients consécutifs.

#### Solution

Pour $p,q\in\mathbb N$, notons $a_{p,q}=(D_1^pD_2^q u)(0)$ et $b_{p,q}=(D_1^pD_2^q v)(0)$. La fonction $x_1\mapsto u(x_1,0)$ étant nulle, toutes ses dérivées à l'origine sont nulles. De même pour $x_2\mapsto u(0,x_2)$. On a donc $a_{p,0}=0$ et $a_{0,q}=0$.

Pour $p\ge1$ et $q\ge0$, appliquons $D_1^{p-1}D_2^q$ à l'équation. Le terme $D_1D_2u$ apporte un indice supplémentaire suivant $x_2$ par rapport au terme $D_1u$. À l'origine, cela donne

$$a_{p,q+1}-a_{p,q}=b_{p-1,q}.$$

Pour $q\ge1$, la somme de cette relation avec le second indice parcourant $0$ à $q-1$ télescope. Il reste $a_{p,q}-a_{p,0}$, soit $a_{p,q}$. Ainsi, pour $p,q\ge1$,

$$\boxed{a_{p,q}=\sum_{j=0}^{q-1}b_{p-1,j}}.$$

**Lorsque l'un des indices est nul, $a_{p,q}=0$.**

> [!PIEGE]
> Le calcul fournit toutes les dérivées en un point. Pour une fonction seulement lisse, reconstruire la fonction en sommant une série de Taylor demanderait une justification supplémentaire. La Q10 peut être résolue directement par intégration.

### Q10

> [!INDICATION]
> Écrire l'équation comme la dérivée en $x_1$ d'une expression en $u$ et $D_2u$. Intégrer à partir de $x_1=0$ en exploitant la trace sur cet axe.

> [!INDICATION]
> Pour calculer la primitive du second membre, poser $z=x_1x_2$ et chercher un facteur polynomial devant $e^z$. Après cette intégration, utiliser le facteur intégrant de l'équation différentielle en $x_2$.

#### Solution

Avec $z=x_1x_2$, on lit le second membre sous la forme

$$v(x_1,x_2)=\bigl(1-x_2+3z-zx_2+z^2\bigr)e^z.$$

L'équation (3) s'écrit $D_1(D_2u-u)=v$. Comme $u(0,x_2)=0$ pour tout $x_2$, on a aussi $D_2u(0,x_2)=0$. En intégrant en $x_1$, on trouve

$$D_2u(x_1,x_2)-u(x_1,x_2)=\int_0^{x_1}v(s,x_2)\,\mathrm ds.$$

Pour calculer cette primitive, on peut chercher une expression de la forme $x_1(C(x_2)+B(x_2)z)e^z$, qui s'annule lorsque $x_1=0$. En dérivant le produit en $x_1$, il vient

$$D_1\bigl(x_1(C+Bz)e^z\bigr)=\bigl(C+(C+2B)z+Bz^2\bigr)e^z.$$

Le terme constant et le terme en $z^2$ suggèrent $C=1-x_2$ et $B=1$. Le coefficient $C+2B$ redonne bien $3-x_2$. Ainsi,

$$\int_0^{x_1}v(s,x_2)\,\mathrm ds=x_1(1-x_2+x_1x_2)e^{x_1x_2}.$$

**Rappel de cours.** Pour une équation de la forme $y'-y=g$, multiplier par $e^{-t}$ transforme le membre de gauche en la dérivée de $e^{-t}y(t)$.

On applique ce procédé en $x_2$, en tenant $x_1$ fixé. Il vient

$$D_2(e^{-x_2}u)=x_1\bigl(1+(x_1-1)x_2\bigr)e^{(x_1-1)x_2}.$$

Le membre de droite est la dérivée en $x_2$ de $x_1 x_2 e^{(x_1-1)x_2}$. Cette expression et $e^{-x_2}u$ s'annulent en $x_2=0$. En intégrant depuis $0$, puis en multipliant par $e^{x_2}$, on obtient

$$\boxed{u(x_1,x_2)=x_1x_2e^{x_1x_2}}.$$

Les calculs ne demandent aucune division par $x_1$, $x_2$ ou $x_1-1$. La formule vaut donc aussi aux points où ces quantités s'annulent. Pour vérification, les deux traces sont nulles et

$$D_1u=x_2(1+z)e^z.$$

$$D_1D_2u=(1+3z+z^2)e^z.$$

En retranchant $D_1u$ de $D_1D_2u$, on retrouve le second membre. L'intégration à partir des deux axes détermine la solution de manière unique, ce qui retrouve la conclusion de Q8 sur le carré de la partie II.

## Bilan

- **Normes pondérées.** Réécrire l'infimum des constantes admissibles comme un supremum de quotients. Pour la complétude, retenir les deux étapes de Q6. Les identités intégrales identifient les dérivées de la limite, puis la propriété de Cauchy donne une borne commune sur tous les quotients.
- **Équations à traces imposées.** Une primitive prise à partir de l'axe correspondant incorpore la condition de bord. En Q7, il est utile de compter les intégrations qui subsistent après dérivation pour estimer la norme de l'opérateur.
- **Existence et unicité locales.** Une contraction sur un espace complet donne la solution pondérée. Q8 combine cette construction avec la compacité des carrés intérieurs et l'unicité sur les recouvrements.
- **Calculs explicites.** Revoir les sommes télescopiques pour les récurrences de Q9 et le facteur intégrant d'une équation linéaire du premier ordre pour Q10.
