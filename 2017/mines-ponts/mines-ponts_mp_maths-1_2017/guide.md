# Mines-Ponts MP — Maths 1 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

On travaille sur $E=C^\infty([-a,a],\mathbb C)$, avec $a>0$. L’opérateur $u$ prend une moyenne des valeurs $f(x\sin t)$ ; l’opérateur $v$ fait intervenir les valeurs de la **dérivée** au même argument :
$$\begin{aligned}
u(f)(x)&=\frac{2}{\pi}\int_0^{\pi/2}f(x\sin t)\,dt,\\
v(f)(x)&=f(0)+x\int_0^{\pi/2}f'(x\sin t)\,dt.
\end{aligned}$$
Le fil du problème est la distinction entre ce qu’on peut calculer sur les monômes et ce qu’on peut en déduire sur **toutes** les fonctions de $E$.

- **Partie A, Q1 à Q5.** La dérivation des intégrales à paramètre donne la régularité. Le calcul sur les monômes introduit les intégrales de Wallis $W_n$.
- **Partie B, Q6 à Q9.** Deux normes mesurent des informations différentes sur une fonction. L’approximation de Weierstrass doit être utilisée de façon à contrôler aussi la dérivée.
- **Partie C et applications, Q10 à Q14.** On transporte deux identités du sous-espace des polynômes à $E$, avant d’en tirer un calcul d’intégrale et une propriété de parité.
- **Partie D, Q15 à Q19.** Après les séries entières vient la difficulté principale : comment exclure l’existence de vecteurs propres non polynomiaux, sans les supposer analytiques ?

**Organisation possible des 3 heures, sans calculatrice.** Compter environ 30 minutes pour A, 35 pour B, 55 pour C et ses applications, et 45 pour D ; il reste un quart d’heure pour la lecture initiale et la vérification. Les calculs sur les monômes (Q3, Q7, Q10) se réutilisent : mieux vaut en conserver les notations. Les deux passages par densité (Q11 et Q12) demandent davantage d’attention qu’un calcul formel de composition.

## Partie A — Préliminaires

On note $I=[-a,a]$. La même substitution $x\sin t$ intervient dans toutes les questions : elle reste dans le segment $I$ et elle se comporte particulièrement simplement avec les puissances de $x$.

### Q1
> [!INDICATION]
> Pour combiner deux développements en série entière, faut-il que leurs intervalles de validité initiaux soient identiques ?

#### Solution

Une combinaison linéaire de fonctions polynomiales est polynomiale et la fonction nulle est polynomiale. Ainsi $P$ est un sous-espace de $E$.

Soient maintenant $f,g\in D$. Il existe un rayon $r>0$ suffisamment petit pour que les deux fonctions soient représentées par leurs séries entières sur $]-r,r[$ : il suffit de prendre un rayon inférieur aux deux rayons de validité. Sur cet intervalle, si les coefficients sont respectivement $a_n$ et $b_n$, la fonction $\lambda f+\mu g$ est représentée par la série de coefficients $\lambda a_n+\mu b_n$. Elle appartient donc à $D$. La série nulle représentant la fonction nulle, **$D$ est aussi un sous-espace de $E$**. Aucun développement sur la totalité de $I$ n’est exigé.

### Q2
> [!INDICATION]
> Vérifier d’abord que l’argument de la fonction reste dans son domaine. Distinguer ensuite la variable d’intégration et la variable par rapport à laquelle on dérive.

> [!INDICATION]
> Écrire la dérivée partielle d’ordre $k$ de l’intégrande. Chercher une borne indépendante de $x$ et intégrable en $t$.

#### Solution

Comme $|\sin t|\le1$, on a $x\sin t\in I$ dès que $x\in I$. Les fonctions à intégrer sont continues sur $[0,\pi/2]$ pour chaque $x$.

Pour $g\in E$, posons $H_g(x)=\int_0^{\pi/2}g(x\sin t)\,dt$. À chaque dérivation en $x$ de l’intégrande, la règle de la chaîne fait apparaître un facteur $\sin t$ :
$$\partial_x^k\big(g(x\sin t)\big)=(\sin t)^k g^{(k)}(x\sin t).$$
Le membre de droite est continu sur le rectangle $I\times[0,\pi/2]$ et majoré en module par le maximum de $|g^{(k)}|$ sur $I$. Cette constante est intégrable en $t$. On peut donc dériver sous l’intégrale à tout ordre ; les formules obtenues sont continues jusqu’aux bornes de $I$. En particulier,
$$\boxed{(u(f))^{(k)}(x)=\frac{2}{\pi}\int_0^{\pi/2}(\sin t)^k f^{(k)}(x\sin t)\,dt}.$$
On a traité simultanément $u(f)$, multiple de $H_f$, et $v(f)$, somme de la constante $f(0)$ et du produit $xH_{f'}(x)$. Les deux images sont dans $E$. Les opérations utilisées sont linéaires en $f$, ce qui prouve que **$u$ et $v$ sont des endomorphismes**.

> [!PIEGE]
> $(u(f))'$ et $u(f')$ ne sont pas la même expression : le facteur $\sin t$ est présent lorsqu’on dérive **après** avoir appliqué $u$.

### Q3
> [!INDICATION]
> Tester un monôme. Pour l’opérateur contenant la dérivée, séparer le cas du monôme constant.

#### Solution

Écrivons $e_n(x)=x^n$. Dans $u(e_n)$, la puissance $x^n$ sort de l’intégrale et il reste l’intégrale de Wallis $W_n=\int_0^{\pi/2}\sin^n t\,dt$. Ainsi
$$u(e_n)=\alpha_n e_n,\qquad \alpha_n=\frac{2W_n}{\pi}.$$
En particulier, $u(e_0)=e_0$ grâce à la normalisation $2/\pi$. Pour $v$, la constante $e_0$ est également fixée car sa dérivée est nulle. Si $n\ge1$, c’est au contraire le terme $e_n(0)$ qui disparaît et il reste
$$v(e_n)(x)=x\int_0^{\pi/2}n x^{n-1}\sin^{n-1}t\,dt.$$
On a donc $v(e_n)=\beta_n e_n$, avec $\beta_n=nW_{n-1}$ pour $n\ge1$ et $\beta_0=1$. Chaque monôme est envoyé sur un multiple de lui-même. Par combinaison linéaire finie, **chaque opérateur envoie tout polynôme sur un polynôme**.

### Q4
> [!INDICATION]
> Dans $W_{n+2}$, mettre à part un facteur $\sin t$ et l’intégrer par parties. Que devient le carré du cosinus qui apparaît ?

> [!INDICATION]
> Pour la seconde formule, comparer deux produits de termes voisins en conservant leur facteur commun.

#### Solution

On prend pour facteur à dériver $\sin^{n+1}t$ et pour facteur à primitiver $\sin t$. Le terme intégré $-\sin^{n+1}t\cos t$ s’annule aux deux bornes : en $0$ grâce au sinus, en $\pi/2$ grâce au cosinus. On trouve
$$\begin{aligned}
W_{n+2}
&=(n+1)\int_0^{\pi/2}\sin^nt\cos^2t\,dt\\
&=(n+1)\int_0^{\pi/2}\sin^nt(1-\sin^2t)\,dt\\
&=(n+1)(W_n-W_{n+2}).
\end{aligned}$$
En regroupant les termes en $W_{n+2}$, on obtient
$$\boxed{W_{n+2}=\frac{n+1}{n+2}W_n}.$$
Multiplions la relation $(n+2)W_{n+2}=(n+1)W_n$ par $W_{n+1}$. Elle exprime exactement que le terme $A_n=(n+1)W_nW_{n+1}$ vérifie $A_{n+1}=A_n$. Il reste à calculer un seul produit : $W_0=\pi/2$ est la longueur de l’intervalle et $W_1=1$ est l’intégrale du sinus. Ainsi
$$\boxed{W_nW_{n+1}=\frac{\pi}{2(n+1)}}.$$

### Q5
> [!INDICATION]
> Comparer deux intégrandes successifs sur l’intervalle ouvert. Quel renseignement le produit de Q4 donne-t-il alors sur la limite ?

> [!INDICATION]
> Pour passer du produit à un équivalent de l’un des termes, encadrer le quotient de deux termes consécutifs à l’aide du quotient de deux termes distants de deux rangs.

#### Solution

Sur tout $]0,\pi/2[$, multiplier $\sin^nt$ par $\sin t$ le diminue strictement. Les intégrandes étant continues, l’inégalité intégrée est stricte : $0<W_{n+1}<W_n$. La suite décroît vers un réel $\ell\ge0$. Son produit avec la suite décalée tend vers $\ell^2$, mais la formule de Q4 donne pour ce produit la limite $0$. Donc $\ell=0$.

Pour l’équivalent, le fait que les deux termes tendent vers $0$ ne suffit pas. La décroissance et la récurrence fournissent le contrôle relatif suivant :
$$\frac{n+1}{n+2}\le\frac{W_{n+1}}{W_n}\le1.$$
Le quotient tend donc vers $1$. On peut à présent remplacer $W_nW_{n+1}$ par $W_n^2$ dans un équivalent, et prendre la racine carrée car $W_n>0$. On conclut que **$(W_n)$ décroît strictement vers $0$** avec
$$\boxed{W_n\sim\sqrt{\frac{\pi}{2n}}}.$$

## Partie B — Étude de la continuité de $u$ et $v$

**Rappel de cours.** Une application linéaire entre espaces normés est continue si et seulement si la norme de l’image est majorée par une constante fois la norme du vecteur de départ. Il faut donc préciser quelle norme est utilisée de chaque côté de l’inégalité.

### Q6
> [!INDICATION]
> Distinguer l’existence du maximum de la majoration de l’intégrale. À quoi sert la constante devant l’intégrale de $u$ ?

#### Solution

Pour toute $f\in E$, le module $|f|$ est continu sur le segment $I$. Le théorème des bornes atteintes justifie le maximum définissant $M$. Il est positif ou nul et ne vaut zéro que pour la fonction nulle. Le passage au maximum dans l’inégalité triangulaire ponctuelle donne celle de $M$ ; l’homogénéité découle de celle du module.

Fixons $x\in I$. Toutes les valeurs $|f(x\sin t)|$ sont majorées par $M(f)$. Par conséquent,
$$\begin{aligned}
|u(f)(x)|&\le\frac{2}{\pi}\int_0^{\pi/2}|f(x\sin t)|\,dt\\
&\le M(f).
\end{aligned}$$
Cette borne ne dépend pas de $x$. Ainsi **$M(u(f))\le M(f)$**, ce qui donne la continuité de $u$ de $(E,M)$ dans lui-même. On ne peut diminuer la constante de majoration puisque $u$ fixe la fonction constante $1$.

### Q7
> [!INDICATION]
> Reprendre une famille de fonctions pour lesquelles l’image par $v$ est déjà calculée. Comment les ramener toutes à la norme $1$, quelle que soit la valeur de $a$ ?

> [!INDICATION]
> Exprimer le multiplicateur de Q3 au moyen d’un seul terme $W_n$, en utilisant le produit de Q4.

#### Solution

Posons $p_n(x)=(x/a)^n$ pour $n\ge1$. Son module est majoré par $1$ et atteint $1$ en $a$, donc $M(p_n)=1$. Comme $p_n$ est proportionnel à $e_n$, son image est $\beta_n p_n$. Or
$$\beta_n=\frac{\pi}{2W_n},$$
car $nW_{n-1}W_n=\pi/2$. Le dénominateur tend vers $0$ par valeurs positives : les normes $M(v(p_n))=\beta_n$ ne sont pas bornées. Cela contredit la majoration nécessaire à la continuité d’une application linéaire. **$v$ n’est pas continue pour la norme $M$.**

> [!METHODE]
> Si l’on préfère tester la continuité en zéro, prendre $p_n/\beta_n$ : sa norme tend vers zéro, mais celle de son image vaut toujours $1$.

### Q8
> [!INDICATION]
> Dans l’estimation de $v(f)$, majorer séparément l’évaluation en $0$ et l’intégrale. Quelle information la nouvelle norme apporte-t-elle ?

> [!INDICATION]
> Pour l’équivalence des normes, une des deux inégalités est immédiate. Tester celle qui manque sur les puissances normalisées de Q7.

#### Solution

$N(f)=M(f)+M(f')$ est positive ou nulle. Si elle vaut zéro, son premier terme vaut zéro, ce qui suffit pour avoir $f=0$. L’homogénéité et la sous-additivité s’obtiennent en les appliquant à chacun des deux termes, puisque la dérivation est linéaire. **$N$ est une norme** ; sa définition donne aussi $M\le N$.

Pour $v$, on a $|f(0)|\le M(f)$, tandis que la longueur d’intégration est $\pi/2$ et que $|x|\le a$. En posant $C=\max(1,\pi a/2)$, on trouve
$$\begin{aligned}
M(v(f))&\le M(f)+\frac{\pi a}{2}M(f')\\
&\le C N(f).
\end{aligned}$$
Ainsi **$v:(E,N)\to(E,M)$ est continue**.

En revanche, la majoration inverse $N(f)\le K M(f)$ ne peut valoir pour tout $f$. Pour les fonctions $p_n$ de Q7, le maximum du module de la dérivée vaut $n/a$. Ainsi $N(p_n)=1+n/a$ alors que $M(p_n)=1$. **Les normes $M$ et $N$ ne sont pas équivalentes.**

### Q9
> [!INDICATION]
> Pour obtenir simultanément une bonne approximation d’une fonction et de sa dérivée, décider à laquelle des deux appliquer le théorème de Weierstrass.

> [!INDICATION]
> Une fois un polynôme approchant la dérivée construit, il reste un choix de constante. Utiliser la condition imposée en $0$.

#### Solution

La dérivée $f'$ est continue sur $I$. Par Weierstrass, on peut approcher ses parties réelle et imaginaire par deux polynômes réels à $\varepsilon/2$ près pour la norme uniforme. En les combinant, on obtient un polynôme complexe $q$ tel que $M(f'-q)\le\varepsilon$.

On primitive le polynôme et l’on choisit la valeur initiale :
$$p(x)=f(0)+\int_0^x q(t)\,dt.$$
Cette fonction est polynomiale ; elle vérifie exactement $p(0)=f(0)$ et $p'=q$. Pour l’erreur sur la fonction, le théorème fondamental de l’analyse donne
$$f(x)-p(x)=\int_0^x(f'(t)-q(t))\,dt.$$
La longueur du trajet d’intégration est $|x|$, y compris pour $x<0$. Ainsi $M(f-p)\le a\varepsilon$. En ajoutant l’erreur sur la dérivée, on trouve $N(f-p)\le(a+1)\varepsilon$. Pour toute précision demandée en norme $N$, il suffit de choisir $\varepsilon$ assez petit : **$P$ est dense dans $(E,N)$**.

> [!PIEGE]
> Appliquer Weierstrass à $f$ puis dériver les polynômes approchants ne justifierait rien sur l’erreur en dérivée. C’est l’intégration d’une erreur uniforme qui est contrôlée ici.

## Partie C — Étude de l’inversibilité de $u$ et $v$

On va d’abord calculer sur le sous-espace engendré par les monômes. Pour utiliser ensuite la densité, il faudra suivre l’ordre des opérateurs : la continuité disponible pour $v$ exige la norme $N$ **à son entrée**.

### Q10
> [!INDICATION]
> Composer les actions trouvées en Q3 sur un même monôme. Quelle formule de Wallis fait intervenir précisément les deux indices nécessaires ?

#### Solution

Pour $n\ge1$, les multiplicateurs sont $\alpha_n=2W_n/\pi$ et $\beta_n=nW_{n-1}$. Leur produit fait apparaître $W_{n-1}W_n$, qui vaut $\pi/(2n)$ d’après Q4. Le produit des multiplicateurs vaut donc $1$. Pour $n=0$, il n’y a pas besoin de formule de Wallis : les constantes sont fixées par les deux opérateurs.

Ainsi, dans les deux ordres de composition, chaque élément de la base $(e_n)_{n\ge0}$ de $P$ est fixé. Par linéarité,
$$\boxed{(u\circ v)_{\mid P}=(v\circ u)_{\mid P}=\mathrm{Id}_P}.$$
À ce stade, le calcul ne concerne que les combinaisons linéaires **finies** de monômes.

### Q11
> [!INDICATION]
> Approcher $f$ par les polynômes de Q9. Dans quelle norme leurs images par $v$ convergent-elles ? Est-ce suffisant pour appliquer ensuite $u$ ?

#### Solution

Prenons une suite de polynômes $(p_j)$ telle que $N(p_j-f)\to0$. Alors $p_j\to f$ aussi pour $M$, car $M\le N$. Les estimations de Q6 et Q8 donnent, avec la constante $C$ de Q8,
$$\begin{aligned}
M\big(u(v(p_j))-u(v(f))\big)
&\le M\big(v(p_j-f)\big)\\
&\le C N(p_j-f).
\end{aligned}$$
Ainsi $u(v(p_j))$ converge uniformément vers $u(v(f))$. Or $u(v(p_j))=p_j$ d’après Q10. L’unicité de la limite pour $M$ donne
$$\boxed{u(v(f))=f\qquad(f\in E)}.$$
En particulier, un vecteur du noyau de $v$ est nécessairement nul puisque l’application de $u$ permet de retrouver ce vecteur à partir de son image. Donc **$0$ n’est pas valeur propre de $v$**.

> [!METHODE]
> Pour étendre une égalité par densité, préciser trois choses : la norme d’approximation, la norme dans laquelle les deux membres passent à la limite, et leur égalité sur les approximants. Il n’est pas nécessaire que ces deux normes soient identiques.

### Q12
> [!INDICATION]
> Dans l’autre ordre, c’est $u$ qui doit produire une approximation assez forte pour l’opérateur suivant. Quelle estimation manque encore en plus de Q6 ?

> [!INDICATION]
> Spécialiser la formule de dérivation de Q2 au premier ordre, puis prendre un maximum en $x$.

#### Solution

Pour appliquer $v$ en dernier, il nous faut une convergence en norme $N$ après application de $u$. Calculons donc l’erreur que $u$ peut introduire sur la dérivée. Pour toute $g\in E$,
$$\begin{aligned}
|(u(g))'(x)|
&\le\frac{2}{\pi}\int_0^{\pi/2}\sin t\,|g'(x\sin t)|\,dt\\
&\le\frac{2W_1}{\pi}M(g').
\end{aligned}$$
Puisque $W_1=1$, le coefficient de la dernière ligne est inférieur à $1$. En ajoutant la majoration de Q6, on obtient **$N(u(g))\le N(g)$**.

Reprenons $p_j\to f$ pour $N$. L’estimation précédente entraîne $u(p_j)\to u(f)$ pour $N$, donc Q8 donne $v(u(p_j))\to v(u(f))$ pour $M$. D’autre part, Q10 donne $v(u(p_j))=p_j$, de limite uniforme $f$. Ainsi
$$\boxed{v(u(f))=f\qquad(f\in E)}.$$
Avec Q11, cela montre que **$u$ et $v$ sont bijectifs et que $u^{-1}=v$**.

> [!PIEGE]
> En dimension infinie, avoir un inverse d’un seul côté ne suffit pas pour conclure. Ici, les deux passages à la limite sont valides, mais leurs justifications ne sont pas interchangeables.

## Applications

L’inversion permet de retrouver une image à partir d’une autre, sans calculer une seconde intégrale. Elle permet aussi de transformer des propriétés de conservation de la parité en équivalences.

### Q13
> [!INDICATION]
> Comparer l’intégrale de $v(f)$ avec une moyenne définie par $u$, en gardant le terme initial à part.

> [!INDICATION]
> Pour le calcul demandé, exprimer $\sin^2t$ et $dt$ à l’aide de $z=\tan t$. La borne supérieure devient une limite.

> [!INDICATION]
> Une fois la première moyenne identifiée, lui appliquer l’opérateur inverse avant de revenir à la relation du début.

#### Solution

L’intégrale qui figure dans $v(f)$ est celle qui définit $u(f')$, à la normalisation près. Pour tout $x\in I$,
$$\boxed{v(f)(x)=f(0)+\frac{\pi}{2}x\,u(f')(x)}.$$

Posons $g=\arctan'$. Puisque $g(y)=1/(1+y^2)$, le dénominateur dans la moyenne est $1+x^2\sin^2t$. Avec $z=\tan t$, on a $\sin^2t=z^2/(1+z^2)$ et $dt=dz/(1+z^2)$. On effectue la substitution jusqu’à une borne strictement inférieure à $\pi/2$, puis on la fait tendre vers $\pi/2$. Il vient
$$\begin{aligned}
u(g)(x)
&=\frac{2}{\pi}\int_0^{\infty}\frac{dz}{1+(1+x^2)z^2}\\
&=\frac{2}{\pi\sqrt{1+x^2}}\left[\arctan\big(z\sqrt{1+x^2}\big)\right]_{0}^{\infty}\\
&=\frac{1}{\sqrt{1+x^2}}.
\end{aligned}$$
La fonction obtenue est la dérivée de l’argument sinus hyperbolique. Notons-la $h$ : **$u(\arctan')=h=\operatorname{argsh}'$**.

Pour faire apparaître $u(h')$, il faut à présent connaître $v(h)$. Or $h=u(g)$, donc $v(h)=g$ par Q12. La première relation appliquée à $h$, dont la valeur en $0$ est $1$, s’écrit
$$\frac{\pi}{2}x\,u(h')(x)=\frac{1}{1+x^2}-1.$$
Le membre de droite vaut $-x^2/(1+x^2)$. Pour $x\ne0$, on simplifie par $x$. Au point $0$, les deux membres de la formule simplifiée sont continus, donc l’égalité s’y prolonge :
$$\boxed{u(\operatorname{argsh}'')(x)=-\frac{2x}{\pi(1+x^2)}\qquad(x\in I)}.$$

### Q14
> [!INDICATION]
> Traduire les deux parités à l’aide d’une même application, la réflexion $S:f\mapsto(x\mapsto f(-x))$.

> [!INDICATION]
> Étudier la commutation avec $S$. Pour remonter de la parité de l’image à celle de la fonction, quelle propriété des opérateurs est utile ?

#### Solution

La parité paire est la condition $Sf=f$ ; la parité impaire est $Sf=-f$. Pour $u$, on calcule
$$\begin{aligned}
u(Sf)(x)&=\frac{2}{\pi}\int_0^{\pi/2} f(-x\sin t)\,dt\\
&=(Su(f))(x).
\end{aligned}$$
Donc $uS=Su$. En composant de chaque côté par l’inverse de $u$, on obtient aussi $Sv=vS$.

Prenons $T=u$ ou $T=v$ et $\varepsilon=1$ ou $-1$. Si $Sf=\varepsilon f$, la commutation donne $S(Tf)=\varepsilon Tf$. Réciproquement, si $S(Tf)=\varepsilon Tf$, alors $T(Sf-\varepsilon f)=0$. L’injectivité de $T$ donne la parité annoncée de $f$. **Chacune des deux parités de $f$ est donc équivalente à la même parité de $u(f)$, et aussi à la même parité de $v(f)$.**

## Partie D — Étude des valeurs et vecteurs propres de $u$ et $v$

Les monômes fournissent déjà des exemples de vecteurs propres. Pour que la liste soit exhaustive, il reste à étudier une fonction propre quelconque de $E$, et non seulement un polynôme ou une fonction développable en série entière.

### Q15
> [!INDICATION]
> Partir d’une équation de vecteur propre et appliquer l’endomorphisme inverse. Avant de diviser par la valeur propre, justifier que c’est possible.

#### Solution

L’inversibilité exclut la valeur propre $0$ pour $u$ comme pour $v$. Soit donc $\lambda\ne0$. Si $v(f)=\lambda f$ avec $f\ne0$, alors l’application de $u$ donne $f=\lambda u(f)$. On a bien $u(f)=\lambda^{-1}f$ avec le **même** vecteur non nul.

Dans l’autre sens, si $u(f)=\lambda^{-1}f$, l’application de $v$ donne $f=\lambda^{-1}v(f)$, soit $v(f)=\lambda f$. Ainsi **$\lambda$ est valeur propre de $v$ si et seulement si $1/\lambda$ est valeur propre de $u$**. On a même l’égalité des espaces propres
$$\ker(v-\lambda\mathrm{Id}_E)=\ker(u-\lambda^{-1}\mathrm{Id}_E).$$

### Q16
> [!INDICATION]
> Se placer sur un segment strictement intérieur à l’intervalle où le développement représente $f$. Où se trouve alors $x\sin t$ ?

> [!INDICATION]
> Pour intégrer terme à terme, chercher des majorants sommables valables pour tout $t$. Pour $v$, examiner la série dérivée.

#### Solution

Si $f\in D$, choisissons $R>0$, au plus égal à $a$, tel que $f(x)=\sum_{n\ge0}c_nx^n$ pour $|x|<R$. Fixons $0<r<R$. Pour $|x|\le r$, les termes après substitution de $x\sin t$ sont majorés en module par $|c_n|r^n$. Ces majorants sont sommables par convergence absolue à l’intérieur du rayon. La convergence uniforme en $t$ autorise l’intégration terme à terme :
$$u(f)(x)=\sum_{n=0}^\infty \frac{2W_n}{\pi}c_nx^n.$$

La série dérivée représente $f'$ sur le même intervalle ouvert. Pour ses termes, les majorants sont maintenant $n|c_n|r^{n-1}$, encore sommables. En intégrant puis en tenant compte du facteur extérieur $x$ et de la constante $f(0)$, on trouve
$$v(f)(x)=c_0+\sum_{n=1}^\infty nW_{n-1}c_nx^n.$$
Les formules valent pour tout $r<R$. Elles représentent donc bien les deux fonctions au voisinage de l’origine : **$u(D)\subset D$ et $v(D)\subset D$**.

> [!PIEGE]
> La stabilité de $D$ par $u$ signifierait à elle seule $u(D)\subset D$, pas $u(D)=D$. L’inversibilité sur $E$ ne dispensait donc pas de justifier la stabilité par $v$.

### Q17
> [!INDICATION]
> Dériver l’équation propre à un ordre quelconque. Quel facteur peut-on majorer par $m_n$ sans perdre le poids utile dans l’intégrale ?

> [!INDICATION]
> Prendre ensuite le maximum du membre de gauche. Comparer le coefficient obtenu pour les grands ordres à $|\lambda|$, sans diviser d’emblée par $m_n$.

#### Solution

Soit $u(f)=\lambda f$ avec $f\ne0$. Pour chaque entier $n\ge0$, la continuité de $f^{(n)}$ et la compacité de $I$ assurent l’existence du maximum fini $m_n$ du module de cette dérivée. Par Q2,
$$\lambda f^{(n)}(x)=\frac{2}{\pi}\int_0^{\pi/2}(\sin t)^n f^{(n)}(x\sin t)\,dt.$$
On majore $|f^{(n)}(x\sin t)|$ par $m_n$. En revanche, on conserve $\sin^n t$ dans l’intégrale pour faire apparaître la décroissance avec $n$. Cela donne bien
$$\boxed{|\lambda|\,|f^{(n)}(x)|\le\frac{2m_nW_n}{\pi}}.$$
Le membre de droite ne dépend pas de $x$. Au point où le maximum est atteint, on obtient
$$(|\lambda|-\alpha_n)m_n\le0.$$
La valeur propre est non nulle et $\alpha_n\to0$. Choisissons donc un ordre $n\ge1$ pour lequel la parenthèse est strictement positive. Comme $m_n\ge0$, on a nécessairement $m_n=0$ : **la dérivée d’ordre $n$ est nulle sur tout le segment**. Par la formule de Taylor avec reste intégral nul,
$$f(x)=\sum_{k=0}^{n-1}\frac{f^{(k)}(0)}{k!}x^k\qquad(x\in I).$$
Ainsi **$f\in P$**.

> [!METHODE]
> L’utilisation du maximum sur tout le segment est décisive. Une dérivée nulle partout permet de remonter par intégration ; la seule annulation de dérivées en un point ne permettrait pas, pour une fonction simplement $C^\infty$, d’en déduire une expression polynomiale.

### Q18
> [!INDICATION]
> Grâce à Q17, on peut comparer des coefficients dans un polynôme. Deux degrés différents peuvent-ils porter des coefficients non nuls dans un même vecteur propre ?

#### Solution

Écrivons le vecteur propre de $u$ sous la forme $f=\sum_{k=0}^d c_ke_k$, avec $c_d\ne0$. À l’aide de Q3, l’équation $u(f)-\lambda f=0$ s’écrit
$$\sum_{k=0}^d (\alpha_k-\lambda)c_k x^k=0\qquad(x\in I).$$
Ce polynôme est nul sur un intervalle de longueur strictement positive ; tous ses coefficients sont nuls. À l’indice $d$, on obtient $\lambda=\alpha_d$. Or les $\alpha_k$ sont strictement décroissants, donc pour chaque $k<d$ le facteur $\alpha_k-\lambda$ est non nul. Il reste $f=c_de_d$. Inversement, le calcul de Q3 garantit bien que chaque $e_d$ est propre.

On peut donc décrire les deux listes avec un même indice $n\ge0$ :

- Pour $u$, **valeur propre $\alpha_n=2W_n/\pi$**, espace propre $\mathbb C e_n$.
- Pour $v$, **valeur propre $\beta_n=\pi/(2W_n)$**, espace propre $\mathbb C e_n$, par Q15.

Dans chacune de ces droites, on exclut le vecteur nul lorsqu’on parle de **vecteur propre**. L’indice $0$ est bien inclus : les fonctions constantes non nulles sont propres pour la valeur $1$ des deux opérateurs.

### Q19
> [!INDICATION]
> Comparer l’espace engendré par les vecteurs propres à $E$. Pour la question d’une base, s’agit-il d’approcher une fonction ou de la représenter exactement ?

> [!INDICATION]
> Pour chaque ensemble de valeurs propres, examiner les limites possibles dans $\mathbb C$ d’une suite de ses éléments.

#### Solution

Les combinaisons linéaires finies de vecteurs propres sont exactement les polynômes, pour $u$ comme pour $v$. Or $P$ est strictement inclus dans $E$ : la fonction exponentielle restreinte à $I$ appartient à $E$ mais ne peut pas être un polynôme, puisque ses dérivées de tout ordre sont non nulles en $0$. **Aucun des deux endomorphismes n’admet de base de vecteurs propres sur $E$.** La densité de $P$ pour $N$ ne change pas ce résultat algébrique.

Pour $u$, les valeurs propres positives $\alpha_n$ tendent vers $0$. Comme $u$ est injectif, $0$ n’appartient pas à l’ensemble étudié. On a donc une suite de cet ensemble dont la limite n’y appartient pas : **il n’est pas fermé**.

Pour $v$, les nombres $\beta_n$ tendent vers $+\infty$. Dans tout disque borné de $\mathbb C$, il n’y en a qu’un nombre fini. Si une suite de valeurs propres converge dans $\mathbb C$, elle est bornée et reste donc dans un ensemble fini, qui contient sa limite. **L’ensemble des valeurs propres de $v$ est fermé**, bien qu’il ne soit pas borné.

## Bilan

Trois méthodes permettent de reconstruire le raisonnement du sujet :

- **Calculer sur les monômes, puis justifier le passage à un espace plus grand.** En Q10, la linéarité suffit pour passer aux polynômes. En Q11-Q12, il faut en plus la densité et des estimations dans les bonnes normes.
- **Approcher la dérivée et fixer une valeur initiale.** La construction de Q9 transforme une approximation uniforme de $f'$ en approximation simultanée de $f$ et de $f'$. C’est une manière de produire les approximants dont une composée d’opérateurs a réellement besoin.
- **Exploiter une inégalité sur une norme de dérivée.** En Q17, le poids $\sin^n t$ laissé sous l’intégrale produit un coefficient qui tend vers zéro. Comparé à une valeur propre fixe non nulle, il impose l’annulation d’une dérivée sur tout $I$ et rend alors légitime la comparaison de coefficients.

La distinction finale est celle entre **densité** et **génération algébrique** : les polynômes suffisent pour prouver l’inversion par passage à la limite, mais leurs monômes ne forment pas pour autant une base de $E$.
