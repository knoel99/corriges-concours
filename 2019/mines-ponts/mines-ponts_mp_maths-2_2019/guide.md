# Mines-Ponts MP — Maths 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, pose une question d'algèbre linéaire : comment majorer la plus grande valeur propre de $H_n$ sans avoir à la calculer ? Le coefficient $1/(j+k+1)$ est l'intégrale du produit de deux monômes sur $[0,1]$. C'est cette observation qui permet de passer des vecteurs aux polynômes, puis aux fonctions tests.

- **A, Q1–Q5.** Le théorème spectral caractérise les vecteurs qui maximisent la forme quadratique. La stricte positivité des coefficients de $H_n$ donne une information supplémentaire sur leurs coordonnées.
- **B, Q6–Q8.** L'évaluation d'un polynôme sur le demi-cercle unité ramène la majoration à une intégrale de cosinus. On en déduit la borne uniforme $\pi$ et la convergence des rayons spectraux.
- **C, Q9–Q11.** L'opérateur $T_n$ agit sur des fonctions, mais ses images sont des polynômes. Une comparaison avec une fonction strictement positive fournit une formule pour le rayon spectral.
- **D, Q12–Q20.** On choisit des fonctions tests pour lesquelles une équation différentielle permet d'expliciter la comparaison. Les points délicats sont les termes de bord en Q13 et Q17, puis le passage aux équivalents en Q20.

**Gestion du temps.** Une répartition possible est de consacrer 1 h 15 à A et B, 40 min à C et 1 h 45 à D, en gardant 20 min pour la lecture et les vérifications. Q1–Q5 et Q9–Q10 demandent peu de calcul. En cas de blocage dans les identités de D, Q15 reste accessible, et l'inégalité admise après Q18 permet de reprendre directement en Q19.

## A. Une propriété de Perron-Frobenius

Il faut ici établir la propriété annoncée par le titre, non l'invoquer. Deux sortes de positivité vont intervenir : celle de la forme quadratique et celle des coefficients de la matrice.

### Q1
> [!INDICATION]
> Chercher un produit scalaire de fonctions pour lequel $h_{j,k}^{(n)}$ serait le produit scalaire de $t^j$ et $t^k$.

> [!INDICATION]
> Une fois la forme quadratique écrite comme intégrale d'un carré, examiner séparément le cas où l'intégrale vaut zéro.

#### Solution

Le réel $1/(j+k+1)$ ne change pas quand on permute $j$ et $k$, donc $H_n$ est symétrique réelle. Pour $X$ de coordonnées $x_k$, développons le carré de $\widetilde X(t)=\sum_{k=0}^{n-1}x_kt^k$ :
$$
\begin{aligned}
\int_0^1\widetilde X(t)^2\,dt
&=\sum_{j,k=0}^{n-1}x_jx_k\int_0^1t^{j+k}\,dt\\
&=\sum_{j,k=0}^{n-1}\frac{x_jx_k}{j+k+1}\\
&=X^\top H_nX.
\end{aligned}
$$
L'intégrale est positive ou nulle. Si elle est nulle, la continuité du carré impose $\widetilde X(t)=0$ en tout point de $[0,1]$. Un polynôme ayant une infinité de racines est nul ; tous les $x_k$ sont donc nuls. Cela prouve que **$H_n$ est définie positive**. En particulier, toutes ses valeurs propres sont strictement positives : sa plus grande valeur propre $\rho_n$ est bien son rayon spectral.

> [!METHODE]
> Une matrice de produits scalaires est une matrice de Gram. La forme quadratique donne le carré de la norme d'une combinaison linéaire ; c'est la liberté de la famille, ici celle des monômes, qui assure le caractère défini.

### Q2
> [!INDICATION]
> Utiliser une base orthonormée de vecteurs propres. Dans cette base, comparer la forme quadratique à $\rho_n\|X\|^2$ sans diviser par $\|X\|^2$.

#### Solution

Le théorème spectral fournit une base orthonormée $(e_i)$ dans laquelle $H_ne_i=\lambda_i e_i$. Si $X=\sum_i a_i e_i$, l'orthonormalité donne $\|X\|^2=\sum_i a_i^2$ et $X^\top H_nX=\sum_i\lambda_i a_i^2$. D'où
$$
\rho_n\|X\|^2-X^\top H_nX=\sum_i(\rho_n-\lambda_i)a_i^2.
$$
Comme $\rho_n$ est la plus grande valeur propre, aucun terme n'est négatif. L'égalité à zéro impose donc $a_i=0$ dès que $\lambda_i<\rho_n$, et n'impose rien aux composantes dans $V$. Réciproquement, si $X\in V$, la somme est nulle. On a prouvé, y compris pour le vecteur nul,
$$\boxed{X^\top H_nX=\rho_n\|X\|^2\ \Longleftrightarrow\ X\in V.}$$

### Q3
> [!INDICATION]
> Comparer les produits de coordonnées avant de sommer. Pour conclure, chercher quelle borne supérieure de Q2 ne change pas lorsqu'on remplace $X_0$ par $|X_0|$.

#### Solution

Notons $x_j$ les coordonnées de $X_0$. Pour chaque couple $(j,k)$, le produit $x_jx_k$ est inférieur ou égal à $|x_j||x_k|$. La multiplication par $h_{j,k}^{(n)}>0$ conserve l'inégalité. Après sommation,
$$
X_0^\top H_nX_0\le |X_0|^\top H_n|X_0|.
$$
Le premier membre vaut $\rho_n\|X_0\|^2$, car $X_0\in V$. Quant au second membre, Q2 le majore par $\rho_n\big\|\,|X_0|\,\big\|^2$, qui est exactement le même nombre. Il y a donc égalité. Par la caractérisation précédente, **$|X_0|$ appartient lui aussi à $V$**.

### Q4
> [!INDICATION]
> Fixer une ligne de $H_n$. Parmi les termes du produit de cette ligne par $|X_0|$, que garantit l'hypothèse $X_0\ne0$ ?

#### Solution

Il existe un indice $k_0$ tel que $|x_{k_0}|>0$. Quel que soit $j$, on a alors
$$
(H_n|X_0|)_j=\sum_{k=0}^{n-1}h_{j,k}^{(n)}|x_k|\ \ge\ h_{j,k_0}^{(n)}|x_{k_0}|>0.
$$
La même coordonnée vaut $\rho_n|x_j|$ par Q3. Comme $\rho_n>0$, on obtient $|x_j|>0$ pour tout $j$. Ainsi **le produit $H_n|X_0|$ a toutes ses coordonnées strictement positives et $X_0$ n'a aucune coordonnée nulle**.

### Q5
> [!INDICATION]
> Restreindre à $V$ la forme linéaire qui donne la première coordonnée. Quel est son noyau ?

#### Solution

Le raisonnement de Q4 s'applique à **tout** vecteur non nul de $V$. La seule possibilité, pour un vecteur de $V$ dont la première coordonnée vaut zéro, est donc d'être le vecteur nul. L'application linéaire $V\to\mathbb R$ qui donne cette coordonnée est injective, d'où $\dim V\le1$. Comme $\rho_n$ est valeur propre, $V$ contient un vecteur non nul. Ainsi
$$\boxed{\dim V=1.}$$
On peut prendre comme générateur $|X_0|$, dont toutes les coordonnées sont strictement positives.

> [!PIEGE]
> L'existence d'un vecteur strictement positif dans un espace ne suffit pas à prouver que cet espace est une droite. C'est l'impossibilité d'annuler une coordonnée d'un vecteur **non nul** de $V$ qui donne l'injectivité.

## B. Inégalité de Hilbert

On va faire apparaître la norme euclidienne des coefficients en intégrant le module au carré du polynôme sur un demi-cercle. Aucune formule d'intégration complexe n'est nécessaire : la dérivation d'une fonction composée d'une variable réelle suffit.

### Q6
> [!INDICATION]
> Prendre une primitive polynomiale de $P$ et la composer avec $\theta\mapsto e^{i\theta}$. Repérer les valeurs aux deux extrémités du demi-cercle.

> [!INDICATION]
> Pour l'application à $H_n$, chercher un polynôme $P$ dont l'intégrale sur $[0,1]$ est connue par Q1 et qui reste positif ou nul sur $[-1,0]$.

#### Solution

Soit $F$ un polynôme tel que $F'=P$. La règle de dérivation appliquée à chaque monôme donne
$$
\frac{d}{d\theta}F(e^{i\theta})=i e^{i\theta}P(e^{i\theta}).
$$
Lorsque $\theta$ parcourt $[0,\pi]$, les extrémités sont $1$ puis $-1$. Il en résulte
$$
i\int_0^\pi e^{i\theta}P(e^{i\theta})\,d\theta=F(-1)-F(1)=-\int_{-1}^1P(t)\,dt.
$$
Passons au module. Le facteur $i$ et le facteur $e^{i\theta}$ sont de module $1$ ; l'inégalité triangulaire fournit
$$\boxed{\left|\int_{-1}^1P(t)\,dt\right|\le\int_0^\pi|P(e^{i\theta})|\,d\theta.}$$

Prenons maintenant le polynôme $P=(\widetilde X)^2$. Sur l'axe réel, il est positif ou nul, donc on peut agrandir l'intervalle d'intégration :
$$
\begin{aligned}
X^\top H_nX
&=\int_0^1\widetilde X(t)^2\,dt\\
&\le\int_{-1}^1\widetilde X(t)^2\,dt\\
&\le\int_0^\pi|\widetilde X(e^{i\theta})|^2\,d\theta.
\end{aligned}
$$
Dans la dernière étape, on utilise que le module du carré d'un nombre complexe est le carré de son module.

### Q7
> [!INDICATION]
> Multiplier $\widetilde X(e^{i\theta})$ par son conjugué. Regrouper les termes d'indices $(j,k)$ et $(k,j)$ avant de les intégrer.

#### Solution

Puisque les coefficients sont réels, le conjugué de $\widetilde X(e^{i\theta})$ est $\sum_kx_ke^{-ik\theta}$. Dans le produit, les termes diagonaux sont les $x_j^2$. Deux termes symétriques hors diagonale ont pour somme $2x_jx_k\cos((j-k)\theta)$. On obtient donc
$$
|\widetilde X(e^{i\theta})|^2
=\sum_j x_j^2+2\sum_{0\le k<j<n} x_jx_k\cos((j-k)\theta).
$$
Pour tout entier $m\ge1$, une primitive de $\cos(m\theta)$ est $\sin(m\theta)/m$, nulle aux deux bornes. Il ne reste après intégration que $\pi\sum_jx_j^2$. Q6 devient
$$\boxed{X^\top H_nX\le\pi\|X\|^2.}$$

> [!PIEGE]
> Sur $[0,\pi]$, l'intégrale de $e^{im\theta}$ n'est pas nulle pour tout entier $m\ne0$. Ce sont les **cosinus** obtenus en regroupant les termes conjugués qui ont ici une intégrale nulle.

### Q8
> [!INDICATION]
> Comparer les maximums de Q2 en plongeant la sphère unité de $\mathbb R^n$ dans celle de $\mathbb R^{n+1}$. Examiner ce que signifierait le cas d'égalité pour le vecteur plongé.

#### Solution

Pour tout vecteur unitaire, Q2 donne $X^\top H_nX\le\rho_n$ et la borne est atteinte pour un vecteur propre unitaire $X\in V$. Posons
$$
Y=\begin{pmatrix}X\\0\end{pmatrix}.
$$
Il est unitaire. Les seuls coefficients de $H_{n+1}$ qui contribuent à $Y^\top H_{n+1}Y$ sont ceux d'indices $j,k<n$, identiques à ceux de $H_n$. Par conséquent,
$$
Y^\top H_{n+1}Y=\rho_n\le\rho_{n+1}.
$$
En fait l'inégalité est stricte : si $Y$ atteignait $\rho_{n+1}$, Q2 appliquée en dimension $n+1$ en ferait un vecteur propre maximal. Sa dernière coordonnée nulle contredirait Q4. Enfin Q7 appliquée à $X$ donne $\rho_n\le\pi$. **La suite est croissante et majorée, donc convergente.**

> [!METHODE]
> Pour comparer les plus grandes valeurs propres de deux matrices symétriques dont l'une est un bloc principal de l'autre, on peut comparer directement les formes quadratiques sur des vecteurs unitaires, sans calculer de polynôme caractéristique.

## C. Un opérateur intégral

Le noyau $K_n(tx)$ est une somme **finie** de produits de monômes en $t$ et en $x$. Le premier rôle de cette écriture est de déterminer l'image de $T_n$ ; son second rôle est de rendre visible la positivité de l'opérateur.

### Q9
> [!INDICATION]
> Développer le noyau avant d'intégrer. Pour trouver un élément non nul du noyau de l'application linéaire, comparer les dimensions sur un sous-espace polynomial bien choisi.

#### Solution

Un élément $f$ de $E$ est continu et intégrable sur $[0,1[$. Pour $k\ge0$, le nombre
$$
m_k(f)=\int_0^1t^kf(t)\,dt
$$
existe car $|t^kf(t)|\le|f(t)|$. La linéarité de l'intégrale et la somme finie définissant $K_n$ donnent
$$
T_n(f)(x)=\sum_{k=0}^{n-1}m_k(f)x^k.
$$
Le membre de droite est la restriction d'un polynôme, donc il est continu et borné sur $[0,1[$, en particulier intégrable. Cela vérifie que $T_n$ est à valeurs dans $E$. C'est une application linéaire puisque tous les moments sont linéaires en $f$.

Notons $\mathcal P_d$ l'espace des restrictions à $[0,1[$ des polynômes de degré au plus $d$. La restriction de $T_n$ à $\mathcal P_n$ prend ses valeurs dans $\mathcal P_{n-1}$. Le premier espace est de dimension $n+1$, le second de dimension $n$ ; le théorème du rang fournit donc $f\ne0$ tel que $T_n(f)=0$. **L'endomorphisme $T_n$ admet $0$ pour valeur propre.**

### Q10
> [!INDICATION]
> Quel est le $j$-ième moment du polynôme de coefficients $x_k$ ? Pour la réciproque, chercher d'abord à quel espace appartient nécessairement une fonction propre de valeur propre non nulle.

#### Solution

En intégrant terme à terme, on a, pour $0\le j<n$,
$$
\begin{aligned}
m_j(\widetilde X)
&=\sum_{k=0}^{n-1}x_k\int_0^1t^{j+k}\,dt\\
&=(H_nX)_j.
\end{aligned}
$$
Ainsi le polynôme de coefficients $H_nX$ est précisément l'image du polynôme de coefficients $X$ :
$$\boxed{T_n(\widetilde X)=\widetilde{H_nX}.}$$

Si $H_nX=\lambda X$ avec $X\ne0$, le polynôme $\widetilde X$ n'est pas identiquement nul sur $[0,1[$ et vérifie $T_n(\widetilde X)=\lambda\widetilde X$. Réciproquement, si $T_n(f)=\lambda f$ avec $f\ne0$ et $\lambda\ne0$, alors $f$ appartient à $\mathcal P_{n-1}$ puisqu'il est égal à $T_n(f)/\lambda$. Écrivons $f=\widetilde X$. Deux polynômes égaux sur un intervalle ont les mêmes coefficients : l'équation propre se lit $H_nX=\lambda X$. **Les valeurs propres non nulles de $T_n$ et de $H_n$ sont donc les mêmes.**

> [!PIEGE]
> La restriction à $\mathcal P_{n-1}$ décrit bien toutes les fonctions propres de valeur propre **non nulle**. Pour $\lambda=0$, la division n'est plus possible ; de fait, $T_n$ a un noyau non trivial alors que $H_n$ est inversible.

### Q11
> [!INDICATION]
> Comparer le module d'un polynôme propre $p$ à un multiple de la fonction test $\varphi$. Quelle hypothèse sur le réciproque de $\varphi$ assure l'existence d'un tel multiple ?

> [!INDICATION]
> Utiliser la positivité du noyau pour transporter cette comparaison dans l'intégrale. Pour l'égalité, chercher parmi les polynômes propres une fonction test qui ne s'annule pas, même aux bornes.

#### Solution

Fixons $\varphi\in A$ et un vecteur propre non nul $X$ associé à $\rho_n$. Par Q10, $p=\widetilde X$ vérifie $T_n(p)=\rho_n p$. La fonction $|p|/\varphi$ se prolonge continûment sur le segment $[0,1]$ par l'hypothèse sur $1/\varphi$. Son supremum $M$ sur $]0,1[$ est donc fini. Il est non nul car $p$ n'est pas le polynôme nul.

Pour $0<x<1$, le noyau $K_n(tx)$ est positif pour $0<t<1$. On peut donc utiliser $|p(t)|\le M\varphi(t)$ dans l'intégrale :
$$
\begin{aligned}
\rho_n|p(x)|
&=|T_n(p)(x)|\\
&\le \int_0^1K_n(tx)|p(t)|\,dt\\
&\le M T_n(\varphi)(x).
\end{aligned}
$$
Divisons par $\varphi(x)>0$. En prenant le supremum en $x$, le membre de gauche devient $\rho_n M$. La simplification par $M>0$ donne la minoration du supremum par $\rho_n$, puis la même minoration de l'infimum sur $\varphi\in A$.

Pour obtenir l'autre sens, Q3 et Q4 fournissent un vecteur propre $U$ associé à $\rho_n$ dont tous les coefficients $u_j$ sont strictement positifs. Le polynôme $q=\widetilde U$ vérifie $q(t)\ge u_0$ sur $[0,1]$. Il appartient donc à $A$, notamment parce que $1/q$ est continu jusqu'en $1$. Pour cette fonction test, le quotient $T_n(q)/q$ vaut $\rho_n$ en tout point de $]0,1[$. L'infimum est ainsi atteint et
$$\boxed{\rho_n=\inf_{\varphi\in A}\ \sup_{0<x<1}\frac{T_n(\varphi)(x)}{\varphi(x)}.}$$

> [!METHODE]
> Le choix de la plus petite constante de comparaison, ici $M=\sup |p|/\varphi$, permet de la simplifier à la fin. Il n'est pas nécessaire de supposer que le supremum est atteint en un point de l'intervalle ouvert.

## D. Une majoration explicite des rayons spectraux

Q11 donne un majorant dès qu'on choisit une fonction test. Pour calculer le quotient $r_n=T_n(\varphi)/\varphi$, on introduit $J_n(x)=\int_0^1t^n\varphi(t)/(1-tx)\,dt$ et $\Phi_n(x)=x^nJ_n(x)/\varphi(x)$. Il faudra conserver l'indice $n=0$ pour ces deux dernières quantités, même si la matrice de Hilbert est d'ordre $n\ge1$.

### Q12
> [!INDICATION]
> Pour dériver en $x$, se placer sur un segment intérieur à $]0,1[$. Après la dérivation, faire apparaître $1-tx$ au numérateur de l'expression à simplifier.

#### Solution

Fixons $0<a<b<1$. Pour $x\in[a,b]$ et $0\le t<1$, on a $1-tx\ge1-b>0$. L'intégrande de $J_n$ est continu en $t$ et dérivable en $x$. Il est dominé en module par $|\varphi(t)|/(1-b)$ et sa dérivée par $|\varphi(t)|/(1-b)^2$. Ces deux majorants sont intégrables, indépendants de $x$. La dérivation sous l'intégrale est donc justifiée sur tout segment intérieur, puis sur $]0,1[$ :
$$
J_n'(x)=\int_0^1\frac{t^{n+1}\varphi(t)}{(1-tx)^2}\,dt.
$$
Multiplier par $x$ fait apparaître $tx$ au numérateur. En le remplaçant par $1-(1-tx)$, on obtient
$$\boxed{xJ_n'(x)=\int_0^1\frac{t^n\varphi(t)}{(1-tx)^2}\,dt-J_n(x).}$$

> [!METHODE]
> La dérivabilité est une propriété locale. Un majorant qui dépend de $b<1$ est suffisant ; chercher une domination valable jusqu'à $x=1$ introduirait une difficulté inutile.

### Q13
> [!INDICATION]
> Le terme en $\varphi'$ suggère de dériver un produit. Y placer à la fois $t^n\varphi(t)$ et le quotient $(1-t)/(1-tx)$.

> [!INDICATION]
> Intégrer d'abord jusqu'à $b<1$. Traiter le terme de bord en $0$ avant d'unifier les cas $n=0$ et $n\ge1$.

#### Solution

Fixons $x\in]0,1[$ et posons $g(t)=(1-t)/(1-tx)$. Le calcul de la dérivée du quotient donne
$$
g'(t)=\frac{x-1}{(1-tx)^2}.
$$
Par la règle du produit,
$$
\frac{d}{dt}\big(t^n\varphi(t)g(t)\big)
=n t^{n-1}\varphi(t)g(t)+t^n\varphi(t)g'(t)+t^n\varphi'(t)g(t),
$$
avec premier terme absent pour $n=0$. Intégrons sur $[0,b]$. À la borne supérieure, $b^n\varphi(b)g(b)\to0$ : le numérateur contient $(1-b)\varphi(b)\to0$, et le dénominateur tend vers $1-x>0$. À la borne inférieure, le produit vaut $0$ pour $n\ge1$ et $\varphi(0)$ pour $n=0$. Notons $c$ cette valeur à la borne inférieure ; la variation totale tend donc vers $-c$.

Les deux premiers termes de la dérivée ont des intégrales absolument convergentes jusqu'en $1$, car les facteurs multipliant $\varphi$ sont bornés lorsqu'ils interviennent. L'identité sur $[0,b]$ montre alors que l'intégrale du dernier terme a elle aussi une limite. Notons
$$
I_n(x)=\int_0^1\frac{t^n\varphi(t)}{(1-tx)^2}\,dt
$$
et
$$
D_n(x)=\int_0^1\frac{t^n(1-t)\varphi'(t)}{1-tx}\,dt.
$$
Pour $n\ge1$, le premier terme intégré donne $n(J_{n-1}-J_n)$ en développant le facteur $1-t$. On obtient
$$
-c=n(J_{n-1}-J_n)+(x-1)I_n+D_n,
$$
où le terme entre indices successifs est omis pour $n=0$. La relation demandée est donc
$$\boxed{nJ_n=c+nJ_{n-1}+(x-1)I_n+D_n,}$$
avec **$c=0$ pour $n\ge1$ et $c=\varphi(0)$ pour $n=0$**. Dans ce dernier cas on ne fait pas intervenir de fonction $J_{-1}$.

> [!PIEGE]
> L'hypothèse $\varphi\in C^1([0,1[)$ ne donne pas l'intégrabilité de $\varphi'$ jusqu'en $1$. L'intégration sur un segment tronqué, suivie du passage à la limite, justifie ici la convergence impropre de $D_n$.

### Q14
> [!INDICATION]
> Éliminer $I_n$ entre Q12 et Q13. Pour supprimer $J_{n-1}$ ensuite, chercher quelle combinaison de deux intégrandes consécutifs fait disparaître le dénominateur $1-tx$.

#### Solution

Par Q12, $I_n=xJ_n'+J_n$. Portons cette expression dans Q13 et isolons le terme en $J_n'$ :
$$
x(1-x)J_n'=c+nJ_{n-1}+(x-1-n)J_n+D_n.
$$
Pour $n\ge1$, on calcule séparément
$$
\begin{aligned}
J_{n-1}(x)-xJ_n(x)
&=\int_0^1\frac{t^{n-1}(1-tx)\varphi(t)}{1-tx}\,dt\\
&=\int_0^1t^{n-1}\varphi(t)\,dt.
\end{aligned}
$$
Notons $M_n=n\int_0^1t^{n-1}\varphi(t)\,dt$ pour $n\ge1$, et posons $M_0=0$. Ainsi, au lieu de $nJ_{n-1}$, on écrit $nxJ_n+M_n$. Le coefficient de $J_n$ devient $nx+x-1-n=(n+1)(x-1)$. Finalement,
$$\boxed{x(1-x)J_n'(x)=c+(n+1)(x-1)J_n(x)+M_n+D_n(x).}$$
Pour $n=0$, la première identité de cette solution donne directement la dernière. La convention $M_0=0$ signifie que le terme est absent, non qu'on multiplie par zéro une intégrale en $t^{-1}$.

### Q15
> [!INDICATION]
> Résoudre d'abord l'équation sur $[0,1[$. Tester ensuite séparément la positivité, l'intégrabilité, la limite de $(1-t)y(t)$ et celle de $1/y(t)$.

#### Solution

Sur l'intervalle considéré, $1-t$ ne s'annule pas. En multipliant par un facteur intégrant, l'équation $(1-t)y'=-\gamma y$ devient
$$
\frac{d}{dt}\big((1-t)^{-\gamma}y(t)\big)=0.
$$
Les solutions sont $y(t)=C(1-t)^\gamma$, où $C=y(0)$ est réel, et elles sont de classe $C^1$ sur $[0,1[$. Vérifions les autres conditions :

- La stricte positivité sur $]0,1[$ équivaut à $C>0$.
- Pour $C>0$, l'intégrale de $y$ converge en $1$ exactement si $\gamma>-1$, d'après le critère d'intégrabilité des puissances. C'est aussi exactement la condition pour que $C(1-t)^{1+\gamma}$ tende vers zéro.
- L'inverse vaut $C^{-1}(1-t)^{-\gamma}$. Il se prolonge en $1$ par une valeur finie si et seulement si $-\gamma\ge0$. Il n'y a pas de difficulté en $0$.

Ainsi **les solutions admissibles correspondent à $C>0$ et $-1<\gamma\le0$**. Avec la normalisation ultérieure, on a
$$\boxed{\varphi(t)=(1-t)^\gamma.}$$

> [!PIEGE]
> Le prolongement de $1/\varphi$ a le droit de s'annuler en $1$. Il a aussi le droit d'être non nul : le cas $\gamma=0$, celui d'une fonction constante strictement positive, est admissible.

### Q16
> [!INDICATION]
> Dans $D_n$, exploiter l'équation différentielle satisfaite par $\varphi$. Puis dériver $\Phi_n$ en gardant sous forme factorisée le terme qui multiplie $J_n'$.

> [!INDICATION]
> Le moment $M_n$ de Q14 est indépendant de $x$. Pour $n\ge1$, l'identifier à une intégrale bêta ; pour $n=0$, revenir au terme de bord.

#### Solution

Comme $(1-t)\varphi'(t)=-\gamma\varphi(t)$, la dernière intégrale de Q14 est $D_n=-\gamma J_n$. Avec $c_n=c+M_n$, Q14 donne
$$
x(1-x)J_n'=c_n+\big((n+1)(x-1)-\gamma\big)J_n.
$$

D'autre part, $\Phi_n=x^n(1-x)^{-\gamma}J_n$ est un produit de fonctions dérivables sur $]0,1[$. La dérivée du facteur $x^n(1-x)^{-\gamma}$ est ce facteur multiplié par $n/x+\gamma/(1-x)$. En multipliant l'expression de $\Phi_n'$ par $x(1-x)$ et en remplaçant $x(1-x)J_n'$, on trouve
$$
x(1-x)\Phi_n'
=\big(n(1-x)+\gamma x+(n+1)(x-1)-\gamma\big)\Phi_n+c_n x^n(1-x)^{-\gamma}.
$$
Le coefficient entre parenthèses se réduit à $-(1+\gamma)(1-x)$. Après division,
$$\boxed{\Phi_n'(x)=-(1+\gamma)\frac{\Phi_n(x)}{x}+c_n\frac{x^{n-1}}{(1-x)^{1+\gamma}}.}$$

Il reste à calculer $c_n$. Pour $n=0$, $M_0=0$ et $c=\varphi(0)=1$. Pour $n\ge1$, $c=0$, et la formule bêta de l'énoncé s'applique avec paramètres $n>0$ et $1+\gamma>0$ :
$$
\begin{aligned}
c_n
&=n\int_0^1 t^{n-1}(1-t)^\gamma\,dt\\
&=n\,\frac{\Gamma(n)\Gamma(1+\gamma)}{\Gamma(n+1+\gamma)}.
\end{aligned}
$$
Comme $n\Gamma(n)=n!$, la formule unifiée est
$$\boxed{c_n=\frac{n!\,\Gamma(1+\gamma)}{\Gamma(n+1+\gamma)}.}$$
Elle redonne bien $c_0=1$.

### Q17
> [!INDICATION]
> Ramener l'équation de Q16 à la dérivée d'un produit par une puissance de $x$. Pour fixer la constante d'intégration, étudier ce produit, et non seulement $\Phi_n$, lorsque $x\to0^+$.

#### Solution

Le facteur intégrant de l'équation $\Phi_n'+(1+\gamma)\Phi_n/x=c_n x^{n-1}/(1-x)^{1+\gamma}$ est $x^{1+\gamma}$. En effet,
$$
\big(x^{1+\gamma}\Phi_n(x)\big)'=c_n\frac{x^{n+\gamma}}{(1-x)^{1+\gamma}}.
$$
Pour intégrer depuis zéro, il faut vérifier deux points.

D'abord, la puissance $x^{n+\gamma}$ est intégrable au voisinage de $0$, puisque $n+\gamma>-1$. Ensuite, pour $0<x\le1/2$, le dénominateur $1-tx$ est minoré par $1/2$. Par conséquent,
$$
|J_n(x)|\le 2\int_0^1|\varphi(t)|\,dt.
$$
Comme $\varphi(x)\to1$, le produit $x^{1+\gamma}\Phi_n(x)$ est donc un $O(x^{n+1+\gamma})$, qui tend vers zéro. On peut intégrer entre une borne $a>0$ et $x$, puis faire tendre $a$ vers zéro. Cela donne
$$\boxed{\Phi_n(x)=\frac{c_n}{x^{1+\gamma}}\int_0^x\frac{t^{n+\gamma}}{(1-t)^{1+\gamma}}\,dt.}$$

> [!PIEGE]
> Pour $n=0$, $\Phi_0(x)$ ne tend pas vers zéro : $J_0(x)$ tend vers $\int_0^1\varphi(t)\,dt>0$ par convergence dominée. C'est le **produit par le facteur intégrant** qui fournit la condition de bord nulle.

### Q18
> [!INDICATION]
> Écrire la somme géométrique $K_n(tx)$ sous forme de quotient et séparer les deux termes de son numérateur dans l'intégrale définissant $r_n$.

> [!INDICATION]
> Choisir le paramètre de puissance de manière à obtenir $t^{-\alpha}$ sous l'intégrale de Q17. Bien distinguer l'infimum sur toutes les fonctions tests de celui sur la seule famille ainsi construite.

#### Solution

Pour $n\ge1$ et $0<x<1$, le produit $tx$ reste strictement inférieur à $1$. On a
$$
K_n(tx)=\frac{1-(tx)^n}{1-tx}.
$$
Le premier terme du numérateur donne $J_0(x)$ après intégration contre $\varphi(t)\,dt$, le second donne $-x^nJ_n(x)$. Une fois divisé par $\varphi(x)$, on obtient donc $r_n(x)=\Phi_0(x)-\Phi_n(x)$.

Prenons $\gamma=-\alpha$ pour $0<\alpha<1$. Les fonctions tests sont admissibles, et la récurrence de Gamma donne
$$
\Gamma(n+1-\alpha)=\Gamma(1-\alpha)\prod_{k=1}^n(k-\alpha).
$$
La constante $c_n$ de Q16 vaut alors $\theta_n=n!/\prod_{k=1}^n(k-\alpha)$, et $c_0=1$. Dans la différence des deux expressions de Q17, les dénominateurs sont identiques et le second numérateur contient un facteur $t^n$ supplémentaire. On obtient
$$
r_n(x)=\frac{1}{x^{1-\alpha}}\int_0^x\frac{1-\theta_n t^n}{t^\alpha(1-t)^{1-\alpha}}\,dt.
$$
Pour **chaque** $\alpha$, Q11 implique $\rho_n\le\sup_{0<x<1}r_n(x)$. On peut donc prendre l'infimum de ces majorants :
$$\boxed{\rho_n\le\inf_{0<\alpha<1}\ \sup_{0<x<1}\frac{1}{x^{1-\alpha}}\int_0^x\frac{1-\theta_n t^n}{t^\alpha(1-t)^{1-\alpha}}\,dt.}$$

> [!METHODE]
> Q11 est une égalité parce qu'une fonction propre positive réalise l'infimum sur $A$. Restreindre les tests à une famille explicite peut augmenter cet infimum : c'est précisément pour cela qu'on conserve une **borne supérieure** de $\rho_n$.

### Q19
> [!INDICATION]
> Dans l'inégalité admise, chercher un choix de $\alpha$ qui donne les mêmes exposants à $t$ et $1-t$. Pour les produits, séparer les facteurs pairs et impairs ; pour l'intégrale, penser à un carré de sinus.

#### Solution

L'étape admise après Q18 donne
$$
\rho_n\le\inf_{0<\alpha<1}\theta_n^{(1-\alpha)/n}
\int_0^{\theta_n^{-1/n}}\frac{dt}{t^\alpha(1-t)^{1-\alpha}}.
$$
Il suffit d'évaluer ce majorant pour $\alpha=1/2$ ; on n'a pas à prouver que ce choix minimise l'expression. Pour cette valeur,
$$
\begin{aligned}
\theta_n
&=\frac{2^n n!}{1\cdot3\cdots(2n-1)}\\
&=\frac{4^n(n!)^2}{(2n)!}.
\end{aligned}
$$
En effet, le produit des entiers pairs jusqu'à $2n$ vaut $2^n n!$. Il en résulte
$$
\omega_n=\theta_n^{1/(2n)}=2\left(\frac{(n!)^2}{(2n)!}\right)^{1/(2n)}.
$$
Le facteur devant l'intégrale vaut $\omega_n$ et la borne supérieure d'intégration vaut $\omega_n^{-2}$. Elle appartient à $]0,1[$ car chaque facteur $k/(k-1/2)$ de $\theta_n$ est supérieur à $1$.

Posons $t=\sin^2 u$ sur $[0,\pi/2]$. Le produit $\sqrt{t(1-t)}$ vaut alors $\sin u\cos u$, et $dt=2\sin u\cos u\,du$. Par le changement de variable dans l'intégrale impropre en $0$,
$$
\int_0^{1/\omega_n^2}\frac{dt}{\sqrt{t(1-t)}}=2\arcsin(1/\omega_n).
$$
La majoration annoncée est donc
$$\boxed{\rho_n\le 2\omega_n\arcsin(1/\omega_n).}$$

**Comparaison avec Q7.** Ce nouveau majorant est strictement inférieur à $\pi$. En effet, pour $u=\arcsin(1/\omega_n)\in]0,\pi/2[$, la stricte concavité du sinus donne $\sin u>2u/\pi$. Or le majorant vaut $2u/\sin u$.

### Q20
> [!INDICATION]
> Appliquer Stirling avant d'extraire la racine d'ordre $2n$. Passer au logarithme pour conserver le premier terme qui fait différer $\omega_n$ de $1$.

> [!INDICATION]
> Pour le second équivalent, introduire l'angle complémentaire de l'arcsinus. Le développement du cosinus au voisinage de zéro permet de relier cet angle à $\omega_n-1$.

#### Solution

La formule de Stirling $n!\sim\sqrt{2\pi n}(n/e)^n$ s'applique aux deux factorielles :
$$
\begin{aligned}
\omega_n^{2n}
&=4^n\frac{(n!)^2}{(2n)!}\\
&\sim 4^n\frac{2\pi n\,(n/e)^{2n}}{\sqrt{4\pi n}\,(2n/e)^{2n}}\\
&=\sqrt{\pi n}.
\end{aligned}
$$
Autrement dit, $\omega_n^{2n}/\sqrt{\pi n}\to1$. Le logarithme de ce rapport est un $o(1)$, d'où
$$
\ln\omega_n=\frac{\ln(\pi n)}{4n}+o(1/n).
$$
Ce logarithme tend vers zéro. L'équivalent $e^v-1\sim v$ en zéro et la relation $\ln(\pi n)\sim\ln n$ donnent
$$\boxed{\omega_n-1\sim\frac{\ln n}{4n}.}$$

Posons $\varepsilon_n=\omega_n-1>0$. Comme $\omega_n\to1$, l'angle $u_n=\arccos(1/\omega_n)$ tend vers zéro par valeurs positives. D'une part,
$$
1-\cos u_n=1-\frac1{\omega_n}=\frac{\varepsilon_n}{\omega_n}.
$$
D'autre part, $1-\cos u_n\sim u_n^2/2$. Par conséquent $u_n\sim\sqrt{2\varepsilon_n}$. Écrivons maintenant l'écart demandé sans soustraire directement deux équivalents :
$$
\begin{aligned}
\pi-2\omega_n\arcsin(1/\omega_n)
&=\pi-2\omega_n(\pi/2-u_n)\\
&=2\omega_n u_n-\pi\varepsilon_n.
\end{aligned}
$$
Le premier terme est de l'ordre de $\sqrt{\varepsilon_n}$, le second de l'ordre de $\varepsilon_n$. C'est donc le premier qui donne l'équivalent, soit $2\sqrt{2\varepsilon_n}$. En utilisant la première partie de la question,
$$\boxed{\pi-2\omega_n\arcsin(1/\omega_n)\sim\sqrt{\frac{2\ln n}{n}}.}$$

> [!PIEGE]
> Remplacer seulement $\arcsin(1/\omega_n)$ par son équivalent $\pi/2$ perd l'information recherchée. Le terme décisif vient de l'angle complémentaire, d'ordre $\sqrt{\omega_n-1}$ et non d'ordre $\omega_n-1$.

## Bilan

Trois méthodes se réutilisent indépendamment de la matrice de Hilbert :

- **Reconnaître une matrice de Gram**, puis lire le cas d'égalité d'une inégalité quadratique dans une base orthonormée de vecteurs propres.
- **Comparer un vecteur propre à une fonction test positive.** La représentation intégrale n'est utile pour la majoration que parce que la positivité du noyau conserve cette comparaison.
- **Fixer les bornes avant le calcul formel.** En Q13, l'intégration sur un segment tronqué détermine à la fois la convergence et la constante de bord ; en Q17, l'étude en zéro détermine la constante de la solution de l'équation différentielle.

Le résultat final précise de combien le **majorant explicite** est inférieur à $\pi$ lorsque $n$ est grand. Il ne faut pas convertir cette information unilatérale en un équivalent de $\pi-\rho_n$, ni déduire la valeur de la limite de $\rho_n$ du seul fait que le majorant tend vers $\pi$.
