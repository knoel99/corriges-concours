# HEC Option générale — Mathématiques I 1994 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le point de départ est la somme $\ln(n!)=\sum_{k=1}^n\ln k$. Son approximation par l’intégrale de $\ln$ fournit les termes $n\ln n-n$, mais ne suffit pas à donner une erreur tendant vers zéro. Le sujet étudie donc **l’erreur commise sur chaque intervalle** $[k-1,k]$, puis somme ces erreurs.

- **Partie I, Q1–Q2 :** deux outils à conserver pour la suite, une formule finie pour le logarithme et une majoration de queue de série.
- **Partie II, Q3–Q8 :** deux intégrations par parties isolent une série convergente. Sa somme est admise ; sa queue est le reste à étudier.
- **Partie III, Q9–Q20 :** plutôt que de développer directement cette queue, on développe la différence de deux restes consécutifs. Les cas $p=1$ et $p=2$ expliquent le système linéaire du cas général.
- **Partie IV, Q21–Q24 :** la structure triangulaire du système conduit à un calcul des coefficients sans inversion de matrice.

**Organisation du travail.** Les premières questions d’intégration et la résolution triangulaire sont abordables indépendamment des calculs d’indices les plus longs. Il est utile de garder du temps pour III.5 (a) et (b) : c’est là qu’il faut choisir l’ordre de Taylor et regrouper les bonnes puissances. En cas de blocage, la partie IV peut se traiter à partir des seules définitions de $A$ et de $B$.

## Partie I

On cherche des inégalités valables dès $k=2$, et non de simples équivalents à l’infini. Les constantes obtenues ici serviront à chiffrer les erreurs des parties suivantes.

### Q1
> [!INDICATION]
> Reconnaître une somme géométrique finie. Pour vérifier l’identité, commencer par supprimer son dénominateur.

> [!INDICATION]
> Intégrer ensuite sur le segment dont l’extrémité est $1/k$. Sur ce segment, chercher un majorant de $1/(1-t)$ qui ne dépende pas de $k$.

#### Solution

**I.1.** Le produit de $1-t$ par $1+t+\cdots+t^{p+1}$ vaut $1-t^{p+2}$. Pour $t\ne1$, on en tire l’identité exacte
$$\frac{1}{1-t}=\sum_{i=0}^{p+1}t^i+\frac{t^{p+2}}{1-t}.$$

Soit $k\ge2$. Sur $[0,1/k]$, la primitive de $1/(1-t)$ qui s’annule en $0$ est $-\ln(1-t)$. En intégrant terme à terme la **somme finie**, on obtient
$$-\ln(1-1/k)=\sum_{i=1}^{p+2}\frac{1}{ik^i}+R_k,$$
où
$$R_k=\int_0^{1/k}\frac{t^{p+2}}{1-t}\,dt.$$
Le dénominateur est au moins $1/2$, donc
$$0\le R_k\le 2\int_0^{1/k}t^{p+2}\,dt=\frac{2}{(p+3)k^{p+3}}.$$
Il suffit de poser $a(k)=k^{p+3}R_k$. Ainsi
$$\boxed{-\ln(1-1/k)=\sum_{i=1}^{p+2}\frac{1}{ik^i}+\frac{a(k)}{k^{p+3}}},\qquad 0\le a(k)\le\frac{2}{p+3}.$$

> [!PIEGE]
> Le membre de droite est positif. C’est bien **l’opposé** de $\ln(1-1/k)$ que l’on vient de développer.

### Q2
> [!INDICATION]
> Distinguer deux objectifs : prouver la convergence, puis contrôler ce qui reste après le rang $n$. Pour le second, comparer un terme à l’aire sous une fonction décroissante sur un intervalle de longueur $1$.

#### Solution

**I.2.** Comme $p$ est un entier naturel, la série de Riemann de terme général $1/k^{p+2}$ converge. L’hypothèse sur $|z_k|$ entraîne la convergence de $\sum |z_k|$, donc celle de $\sum z_k$.

Pour obtenir une borne sur la queue, fixons $m\ge n+1$ et $n\ge1$. Sur $[i-1,i]$, la plus petite valeur de $t^{-(p+2)}$ est celle prise en $i$. Le rectangle de hauteur $i^{-(p+2)}$ a donc une aire inférieure à l’intégrale sur cet intervalle. En sommant les aires :
$$\sum_{i=n+1}^m\frac{1}{i^{p+2}}\le\int_n^m\frac{dt}{t^{p+2}}.$$
Le calcul de l’intégrale donne
$$\int_n^m\frac{dt}{t^{p+2}}=\frac{1}{p+1}\left(\frac1{n^{p+1}}-\frac1{m^{p+1}}\right).$$
On obtient le majorant demandé en supprimant le terme soustrait. Puis on fait tendre $m$ vers l’infini et on utilise l’inégalité triangulaire :
$$\boxed{\left|\sum_{k=n+1}^\infty z_k\right|\le\sum_{k=n+1}^\infty |z_k|\le\frac{M}{(p+1)n^{p+1}}}.$$

> [!METHODE]
> Retenir le changement d’exposant : sommer de $n+1$ à l’infini une erreur majorée par $M/k^{p+2}$ donne une erreur majorée à l’ordre $1/n^{p+1}$. La constante provient de la primitive, pas du premier terme de la somme.

## Partie II — Une première approximation de $\ln(n!)$

Le terme $v_k$ compare la hauteur $\ln k$ à la valeur moyenne du logarithme sur $[k-1,k]$. En retirant de $v_k$ une différence qui se sommera exactement, on fera apparaître le terme plus petit $w_k$.

### Q3
> [!INDICATION]
> Sommer les définitions de $v_k$ avant de calculer une primitive. Quels intervalles sont juxtaposés ?

#### Solution

**II.1 (a).** En sommant de $2$ à $n$, on a d’une part la somme des $\ln k$, qui vaut $\ln(n!)$ puisque $\ln 1=0$, et d’autre part la somme des intégrales sur les segments consécutifs $[k-1,k]$. Par la relation de Chasles,
$$\sum_{k=2}^n v_k=\ln(n!)-\int_1^n\ln t\,dt.$$
C’est l’égalité demandée :
$$\boxed{\ln(n!)=\sum_{k=2}^n v_k+\int_1^n\ln t\,dt}.$$
Pour le terme intégral, la dérivée de $t\ln t-t$ est $\ln t$. L’évaluation aux deux bornes donne
$$\boxed{\int_1^n\ln t\,dt=n\ln n-n+1}.$$

### Q4
> [!INDICATION]
> Ramener tous les intervalles $[k-1,k]$ à $[0,1]$ en prenant comme nouvelle variable la distance à l’extrémité droite.

> [!INDICATION]
> Pour intégrer par parties contre $du$, on peut choisir la constante de la primitive de $1$. Chercher celle qui centre cette primitive sur $[0,1]$.

#### Solution

**II.1 (b).** Avec $u=k-t$, les bornes deviennent $1$ et $0$, et le signe de $dt=-du$ rétablit l’ordre croissant. Comme $\ln k$ est aussi l’intégrale de la constante $\ln k$ sur $[0,1]$, on trouve
$$v_k=\int_0^1 f(u)\,du,\qquad f(u)=\ln k-\ln(k-u).$$

Pour faire apparaître la différence des logarithmes aux bornes, on choisit la primitive $u-\tfrac12$ de $1$. Ainsi
$$\int_0^1 f(u)\,du=\left[(u-\tfrac12)f(u)\right]_0^1-\int_0^1(u-\tfrac12)f'(u)\,du.$$
Au bord gauche, $f(0)=0$ ; au bord droit, $f(1)=\ln k-\ln(k-1)$. Enfin $f'(u)=1/(k-u)$. On obtient donc
$$\boxed{v_k=\tfrac12\bigl(\ln k-\ln(k-1)\bigr)-w_k},$$
où $w_k=\int_0^1(u-\tfrac12)/(k-u)\,du$.

### Q5
> [!INDICATION]
> Dans l’expression de $v_k$, sommer séparément la différence de logarithmes et le terme intégral restant.

#### Solution

**II.1 (c).** Chaque $\ln k$ intérieur à la somme des différences s’annule avec le logarithme de même argument au rang suivant. Les termes de bord donnent $\ln n-\ln1=\ln n$. Donc
$$\sum_{k=2}^n v_k=\tfrac12\ln n-\sum_{k=2}^n w_k.$$
En ajoutant l’intégrale calculée en II.1 (a), on trouve
$$\boxed{\ln(n!)=n\ln n-n+\tfrac12\ln n+1-\sum_{k=2}^n w_k}.$$

### Q6
> [!INDICATION]
> Le numérateur de l’intégrande définissant $w_k$ change de signe. Plutôt que de le majorer en valeur absolue, chercher une primitive qui s’annule aux deux extrémités.

> [!INDICATION]
> Après intégration par parties, minorer le dénominateur avant d’intégrer le polynôme du numérateur.

#### Solution

**II.2.** Posons $H(u)=(u^2-u)/2$. On a $H'(u)=u-\tfrac12$ et $H(0)=H(1)=0$. La dérivée de $1/(k-u)$ par rapport à $u$ est **positive**, égale à $1/(k-u)^2$. L’intégration par parties donne alors
$$\begin{aligned}
w_k&=-\int_0^1\frac{H(u)}{(k-u)^2}\,du\\
&=\frac12\int_0^1\frac{u(1-u)}{(k-u)^2}\,du.
\end{aligned}$$
Cette fois, la positivité est visible sur tout le segment. Le dénominateur est au moins $(k-1)^2$, et
$$\int_0^1 u(1-u)\,du=\frac16.$$
Il en résulte
$$\boxed{0\le w_k\le\frac{1}{12(k-1)^2}}.$$
La série des $w_k$ converge par comparaison avec une série de Riemann. En particulier, sa queue $\varepsilon_n$ tend vers zéro.

> [!METHODE]
> On peut contrôler le signe géométriquement. D’après II.1 (b), $w_k$ est l’intégrale de $\ln t$ sur $[k-1,k]$ moins la moyenne des valeurs aux bornes. Le logarithme est concave : sa courbe est au-dessus de la corde, ce qui confirme le signe positif.

### Q7
> [!INDICATION]
> Écrire la somme finie des $w_k$ comme la différence entre la somme totale, admise, et la queue de série. Suivre le signe devant cette somme finie.

#### Solution

**II.3.** Notons $S$ la somme de la série à partir de $k=2$. La définition de $\varepsilon_n$ donne
$$\sum_{k=2}^n w_k=S-\varepsilon_n.$$
Dans II.1 (c), l’expression $1-\sum_{k=2}^n w_k$ devient donc $1-S+\varepsilon_n$. La valeur admise de $S$ est $1-\tfrac12\ln(2\pi)$. On trouve
$$\boxed{\ln(n!)=\left(n+\tfrac12\right)\ln n-n+\tfrac12\ln(2\pi)+\varepsilon_n}.\tag{1}$$
Pour $n=1$, la somme finie est vide et $\varepsilon_1=S$ : l’égalité reste vraie. On notera $L_n=(n+\tfrac12)\ln n-n+\tfrac12\ln(2\pi)$ la partie explicite de (1).

### Q8
> [!INDICATION]
> Changer d’indice avant d’appliquer I.2 : le carré au dénominateur est celui de $k-1$, et non de $k$.

#### Solution

**II.4.** La positivité de $w_k$ entraîne celle de $\varepsilon_n$. Pour la borne supérieure, posons $j=k-1$ :
$$\varepsilon_n\le\frac1{12}\sum_{j=n}^{\infty}\frac1{j^2}.$$
La somme commence en $n$ ; l’intégrale de comparaison commence donc en $n-1$. C’est exactement I.2 avec $p=0$ et le rang $n-1$, admissible pour $n\ge2$. On obtient
$$\boxed{0\le\varepsilon_n\le\frac1{12(n-1)}}.$$

> [!PIEGE]
> Cette borne n’est pas définie en $n=1$, mais l’identité (1) l’est. Il ne faut pas restreindre le domaine de l’identité à cause du domaine d’un majorant.

## Partie III — Une approximation générale de $\ln(n!)$

On cherche maintenant une somme de puissances de $1/n$ qui approche $\varepsilon_n$. L’idée est de régler ses coefficients pour que sa **différence entre deux rangs** approche très précisément celle de $\varepsilon_n$. La partie I permettra ensuite de revenir des différences au reste lui-même.

### Q9
> [!INDICATION]
> Soustraire les identités (1) aux rangs $k$ et $k-1$. Utiliser la relation entre les deux factorielles avant de développer le logarithme.

> [!INDICATION]
> Poser $x=1/k$. Dans le produit par $x^{-1}-\tfrac12$, un même degré reçoit des contributions de deux degrés consécutifs du logarithme.

#### Solution

**III.1.** Adoptons la notation $\Delta u_k=u_{k-1}-u_k$. Comme $\ln(k!)-\ln((k-1)!)=\ln k$, la soustraction des identités (1) donne
$$\begin{aligned}
\Delta\varepsilon_k
&=L_k-L_{k-1}-\ln k\\
&=\left(k-\tfrac12\right)\bigl(\ln k-\ln(k-1)\bigr)-1\\
&=-\left(k-\tfrac12\right)\ln(1-1/k)-1 .
\end{aligned}$$

Écrivons $x=1/k$. D’après I.1, le calcul à faire est
$$\Delta\varepsilon_k=
\left(x^{-1}-\tfrac12\right)\left(\sum_{j=1}^{p+2}\frac{x^j}{j}+a(k)x^{p+3}\right)-1.$$
Le produit de $x^{-1}$ par $x$ annule le $-1$ final. Au degré $1$, les contributions $x/2$ et $-x/2$ s’annulent aussi. Au degré $i+1$, pour $1\le i\le p$, les deux contributions donnent
$$b_i=\frac1{i+2}-\frac1{2(i+1)}=\frac{i}{2(i+1)(i+2)}.$$
Il faut encore prendre en compte le dernier terme de la somme polynomiale multiplié par $-\tfrac12$, ainsi que le reste qui contient $a(k)$. On obtient
$$\boxed{\Delta\varepsilon_k=\sum_{i=1}^p\frac{b_i}{k^{i+1}}+\frac{d(k)}{k^{p+2}}},\tag{2}$$
avec
$$d(k)=\left(1-\frac1{2k}\right)a(k)-\frac1{2(p+2)}.$$
Le premier terme de $d(k)$ est entre $0$ et $2/(p+3)$. Ainsi $d(k)$ est compris entre $-1/(2(p+2))$ et $2/(p+3)$, ce qui assure $|d(k)|\le1$, même pour $p=0$.

> [!METHODE]
> La multiplication par $k$ fait perdre une puissance de $1/k$ dans l’estimation du reste. C’est pourquoi I.1 développait le logarithme jusqu’au terme de degré $p+2$.

### Q10
> [!INDICATION]
> Utiliser la même identité géométrique que dans I.1, mais s’arrêter après le terme linéaire et conserver le quotient restant.

#### Solution

**III.2 (a).** Soit $x=1/k$. Partant de $1/(1-x)=1+x/(1-x)$, on sépare encore une puissance de $x$ :
$$\frac1{1-x}=1+x+\frac{x^2}{1-x}.$$
Le coefficient du reste est donc $g(k)=(1-1/k)^{-1}$. Puisque $0<x\le1/2$, il est positif et au plus égal à $2$. Finalement,
$$\boxed{(1-1/k)^{-1}=1+\frac1k+\frac{g(k)}{k^2}},\qquad 0\le g(k)\le2.$$

### Q11
> [!INDICATION]
> Mettre $1/k$ en facteur dans $1/(k-1)-1/k$ afin d’utiliser III.2 (a).

> [!INDICATION]
> Dans la différence des restes corrigés, examiner d’abord la puissance la plus basse de $1/k$. Une fois son coefficient fixé, majorer les termes encore présents.

#### Solution

**III.2 (b).** La différence de la correction proposée se calcule exactement :
$$\begin{aligned}
\frac1{k-1}-\frac1k
&=\frac1k\left((1-1/k)^{-1}-1\right)\\
&=\frac1{k^2}+\frac{g(k)}{k^3}.
\end{aligned}$$
Pour $p=1$, la formule de $b_i$ donne $b_1=1/12$. En retranchant $c_1$ fois la différence précédente à (2), on trouve
$$\Delta r_k=\frac{1/12-c_1}{k^2}+\frac{d(k)-c_1g(k)}{k^3}.$$
La borne exigée impose que $k^2\Delta r_k$ tende vers zéro. Or le second terme, une fois multiplié par $k^2$, tend vers zéro car son numérateur est borné. Il faut donc $\boxed{c_1=1/12}$.

Ce choix suffit : en utilisant les deux bornes $|d(k)|\le1$ et $g(k)\le2$, on obtient
$$|\Delta r_k|\le\frac{1+2/12}{k^3}=\frac7{6k^3}.$$
La question I.2 s’applique avec $M=7/6$ et $p=1$. Elle assure la convergence absolue et donne
$$\boxed{\left|\sum_{k=n+1}^\infty\Delta r_k\right|\le\frac7{12n^2}}\qquad(n\ge1).$$

### Q12
> [!INDICATION]
> Commencer par une somme finie jusqu’au rang $m$. Pour passer à une somme infinie, quelle limite faut-il établir pour le dernier terme ?

#### Solution

**III.2 (c).** Pour $m>n$, les termes intermédiaires s’annulent deux à deux :
$$\sum_{k=n+1}^m(r_{k-1}-r_k)=r_n-r_m.$$
La suite $\varepsilon_m$ tend vers zéro comme queue de série convergente, et $1/(12m)$ tend aussi vers zéro. Ainsi $r_m\to0$, d’où
$$r_n=\sum_{k=n+1}^{\infty}(r_{k-1}-r_k).$$
Il suit de III.2 (b) que $|r_n|\le7/(12n^2)$. Or $\varepsilon_n=1/(12n)+r_n$. En écrivant $\theta_1(n)=n^2r_n$, la formule (1) devient
$$\boxed{\ln(n!)=L_n+\frac{1}{12n}+\frac{\theta_1(n)}{n^2}},\qquad |\theta_1(n)|\le\frac7{12}.$$

> [!PIEGE]
> Le télescopage seul ne donne pas $r_n$ : il donne d’abord $r_n-r_m$. Une constante ajoutée à tous les $r_k$ ne changerait aucune différence. C’est la limite nulle qui détermine cette constante.

### Q13
> [!INDICATION]
> Pour la première égalité, pousser la somme géométrique d’un degré. Pour la seconde, conserver la notation $h=(1-1/k)^{-1}$ et utiliser la relation entre $h-1$ et $h$.

#### Solution

**III.3 (a).** Posons $x=1/k$, de sorte que $h=(1-x)^{-1}$ vérifie $h=1+xh$. La somme géométrique arrêtée au degré deux s’écrit
$$h=1+x+x^2+x^3h.$$
C’est la première formule avec $g_1(k)=h$, qui vérifie $0\le g_1(k)\le2$.

Pour le carré, le même $h$ que dans III.2 (a) permet de conserver un reste exact :
$$\begin{aligned}
h^2&=(1+xh)^2\\
&=1+2xh+x^2h^2\\
&=1+2x+x^2(2h+h^2).
\end{aligned}$$
La dernière ligne utilise $h-1=xh$ dans le terme linéaire. En prenant $g_2(k)=2h+h^2$, on trouve
$$\boxed{(1-1/k)^{-2}=1+\frac2k+\frac{g_2(k)}{k^2}},\qquad 0\le g_2(k)\le8,$$
car $h\le2$.

### Q14
> [!INDICATION]
> Écrire l’une sous l’autre les différences de $\varepsilon_k$, de $1/(12k)$ et de $c_2/k^2$, puis comparer les coefficients d’une même puissance de $1/k$.

#### Solution

**III.3 (b).** À l’ordre $p=2$, les coefficients $b_1$ et $b_2$ valent tous deux $1/12$. La différence à approcher est donc
$$\Delta\varepsilon_k=\frac1{12k^2}+\frac1{12k^3}+\frac{d(k)}{k^4}.$$
En multipliant les développements de III.3 (a), privés de leur terme constant, respectivement par $1/k$ et $1/k^2$, on obtient
$$\frac1{k-1}-\frac1k=\frac1{k^2}+\frac1{k^3}+\frac{g_1(k)}{k^4},$$
$$\frac1{(k-1)^2}-\frac1{k^2}=\frac2{k^3}+\frac{g_2(k)}{k^4}.$$

La correction $1/(12k)$ compense donc **déjà** les termes en $1/k^2$ et en $1/k^3$ de $\Delta\varepsilon_k$. En retranchant aussi la différence de $c_2/k^2$, il reste
$$\boxed{\Delta r_k=-\frac{2c_2}{k^3}+\frac{d(k)-g_1(k)/12-c_2g_2(k)}{k^4}}.$$
Comme le dernier numérateur est borné, $k^3\Delta r_k$ tend vers $-2c_2$. Pour que la différence soit majorée à l’ordre $1/k^4$, le seul choix est $\boxed{c_2=0}$. On a alors
$$|\Delta r_k|\le\frac{1+2/12}{k^4}=\frac7{6k^4}.$$

### Q15
> [!INDICATION]
> Reprendre la sommation de III.2 (c) en actualisant l’exposant dans la comparaison série-intégrale.

#### Solution

**III.3 (c).** Le reste corrigé $r_n$ est encore $\varepsilon_n-1/(12n)$ et tend vers zéro. Mais la borne sur sa différence est maintenant meilleure. Par télescopage et par I.2 avec $p=2$,
$$\begin{aligned}
|r_n|&\le\sum_{k=n+1}^\infty\frac7{6k^4}\\
&\le\frac7{18n^3}.
\end{aligned}$$
En notant $\theta_2(n)=n^3r_n$, on a pour tout $n\ge1$
$$\boxed{\ln(n!)=L_n+\frac1{12n}+\frac{\theta_2(n)}{n^3}},\qquad |\theta_2(n)|\le\frac7{18}.$$

La formule d’approximation n’a pas changé depuis III.2 ; c’est son **erreur garantie** qui est passée de l’ordre $1/n^2$ à l’ordre $1/n^3$.

### Q16
> [!INDICATION]
> Calculer l’entrée de colonne $i$ sur la ligne $i$. Une fois les premières inconnues obtenues, que reste-t-il à résoudre sur la ligne suivante ?

#### Solution

**III.4.** On suppose à présent $p\ge1$. Pour $j\le i$, le coefficient est $a_{i,j}=\binom{i}{j-1}$ ; pour $j>i$, il est nul. Attention au décalage de colonne : par exemple, pour $p=3$ la matrice est
$$A=\begin{pmatrix}1&0&0\\1&2&0\\1&3&3\end{pmatrix}.$$
Dans le cas général, on a $\boxed{a_{i,i}=i}$, car $\binom{i}{i-1}=i$. La première équation détermine $c_1$. Si les $i-1$ premières inconnues sont connues, la ligne $i$ donne
$$\boxed{c_i=\frac{b_i-\sum_{j=1}^{i-1}a_{i,j}c_j}{i}}.$$
La division est toujours possible. Toutes les lignes sont ainsi satisfaites, et aucune ne laisse de liberté : la solution existe et est unique.

### Q17
> [!INDICATION]
> Dans la question suivante, le développement de $(1-1/k)^{-q}$ sera multiplié par $1/k^q$. Déterminer jusqu’à quel degré le développer pour conserver, après multiplication, tous les termes jusqu’en $1/k^{p+1}$.

> [!INDICATION]
> Dans le reste intégral de Taylor, majorer le facteur qui contient $1-t$ et intégrer exactement le facteur qui s’annule à la borne supérieure.

#### Solution

**III.5 (a).** Fixons $q$ entre $1$ et $p$ et posons $x=1/k$. Il faut un polynôme de degré $s=p-q+1$, car $q+s=p+1$. La fonction $f(t)=(1-t)^{-q}$ est indéfiniment dérivable sur $[0,x]$, puisque $x\le1/2$. Par dérivations successives,
$$f^{(\ell)}(t)=q(q+1)\cdots(q+\ell-1)(1-t)^{-(q+\ell)}\qquad(\ell\ge1).$$
Ainsi $f^{(\ell)}(0)/\ell!=\binom{q+\ell-1}{\ell}$. Dans la dérivée d’ordre $s+1$, le dernier facteur du numérateur est $p+1$ et l’exposant au dénominateur est $p+2$. Notons $D=q(q+1)\cdots(p+1)$. La formule de Taylor avec reste intégral s’écrit
$$(1-x)^{-q}=1+\sum_{\ell=1}^s\binom{q+\ell-1}{\ell}x^\ell+\frac{D}{s!}I,$$
où
$$I=\int_0^x\frac{(x-t)^s}{(1-t)^{p+2}}\,dt.$$

L’intégrande est positif. Pour $0\le t\le x$, on a $1/(1-t)\le k/(k-1)$. Après la substitution $u=x-t$ dans l’intégrale du numérateur, il vient
$$0\le I\le\left(\frac{k}{k-1}\right)^{p+2}\int_0^x u^s\,du.$$
Le quotient $k/(k-1)$ est au plus $2$, et l’intégrale vaut $x^{s+1}/(s+1)$. Le reste $DI/s!$ est donc majoré par $2^{p+2}D x^{s+1}/(s+1)!$. Le coefficient se simplifie en
$$\frac{D}{(s+1)!}=\frac{(p+1)!}{(q-1)!(p-q+2)!}=\binom{p+1}{q-1}.$$
En écrivant le reste sous la forme $g_q(k)x^{s+1}$ et en remplaçant $x$ par $1/k$, on conclut :
$$\boxed{(1-1/k)^{-q}=1+\sum_{\ell=1}^{p-q+1}\binom{q+\ell-1}{\ell}\frac1{k^\ell}+\frac{g_q(k)}{k^{p-q+2}}},$$
avec $0\le g_q(k)\le2^{p+2}\binom{p+1}{q-1}$.

> [!METHODE]
> Choisir l’ordre de Taylor en partant du **degré final voulu**, après multiplication par les facteurs extérieurs. Le degré n’est pas le même pour chaque $q$, mais tous les restes auront finalement le même dénominateur.

### Q18
> [!INDICATION]
> Factoriser $k^{-q}$ dans chaque différence, puis ranger les termes selon leur puissance finale de $1/k$, et non selon la correction dont ils proviennent.

> [!INDICATION]
> Pour une puissance fixée $1/k^{i+1}$, écrire la relation entre $i$, le rang $q$ de la correction et le degré $\ell$ dans Taylor. Utiliser la symétrie des coefficients binomiaux.

#### Solution

**III.5 (b).** Appelons $s_k=\sum_{q=1}^p c_q/k^q$ la correction proposée. En écrivant $k-1=k(1-1/k)$, on a
$$s_{k-1}-s_k=\sum_{q=1}^p\frac{c_q}{k^q}\left((1-1/k)^{-q}-1\right).$$
Le $-1$ supprime le terme constant de chaque Taylor. Pour un $q$ fixé, un terme de degré $\ell$ devient
$$c_q\binom{q+\ell-1}{\ell}\frac1{k^{q+\ell}},\qquad 1\le\ell\le p-q+1.$$

Pour le classer au dénominateur $k^{i+1}$, il faut prendre $i=q+\ell-1$. L’indice $i$ varie donc de $q$ à $p$. Réciproquement, à $i$ fixé, toutes les contributions viennent de $1\le q\le i$, avec $\ell=i+1-q$. Leur coefficient binomial est $\binom{i}{i+1-q}=\binom{i}{q-1}$, exactement l’entrée de la ligne $i$ et de la colonne $q$ de $A$. Le coefficient total vaut donc
$$\beta_i=\sum_{q=1}^i a_{i,q}c_q.$$

Enfin, multiplier le reste de III.5 (a) par $c_q/k^q$ lui donne le dénominateur $k^{p+2}$, indépendamment de $q$. Le regroupement complet est
$$\boxed{s_{k-1}-s_k=\sum_{i=1}^p\frac{\beta_i}{k^{i+1}}+\frac{\sum_{q=1}^p c_qg_q(k)}{k^{p+2}}}.$$

**Contrôle à bas degré.** Pour $p\ge2$, la ligne $i=2$ donne $\beta_2=c_1+2c_2$. On retrouve précisément les deux contributions au degré trois calculées en III.3.

### Q19
> [!INDICATION]
> Comparer les coefficients de III.5 (b) avec les composantes du produit matrice-vecteur de III.4. Pour le reste, reconnaître une partie de la somme d’une ligne du triangle de Pascal.

#### Solution

**III.5 (c).** Par construction des $c_q$, le système impose $\beta_i=b_i$ pour tout $i$. Quand on soustrait $\Delta s_k$ à $\Delta\varepsilon_k$, toutes les puissances explicites s’annulent. Il reste exactement
$$\Delta r_k=\frac{d(k)-\sum_{q=1}^p c_qg_q(k)}{k^{p+2}}.$$

Les $c_q$ ne sont pas supposés positifs. On utilise donc $|c_q|\le m_p$ dans l’inégalité triangulaire. D’après III.5 (a),
$$\left|\sum_{q=1}^p c_qg_q(k)\right|\le m_p2^{p+2}\sum_{q=1}^p\binom{p+1}{q-1}.$$
La somme de droite est partielle, mais tous ses termes sont positifs ; elle est au plus égale à la somme sur la ligne entière, soit $(1+1)^{p+1}$. En ajoutant le majorant $1$ de $|d(k)|$, on trouve
$$\boxed{|\Delta r_k|\le\frac{M_p}{k^{p+2}}},\qquad M_p=1+2^{2p+3}m_p.$$

### Q20
> [!INDICATION]
> Pour passer de l’estimation locale à la formule finale, vérifier la limite du reste corrigé, puis appliquer successivement le télescopage et la majoration de I.2.

#### Solution

**III.5 (d).** L’entier $p$ est fixé. Chacun des $p$ termes de $s_m$ tend vers zéro, et $\varepsilon_m\to0$ d’après II.2. Donc $r_m=\varepsilon_m-s_m\to0$. Dans
$$\sum_{k=n+1}^m\Delta r_k=r_n-r_m,$$
on peut passer à la limite : le membre de gauche tend vers $r_n$. La borne de III.5 (c) et I.2 donnent alors
$$|r_n|\le\frac{M_p}{(p+1)n^{p+1}}.$$

Par définition, $\varepsilon_n=s_n+r_n$. En posant $\theta_p(n)=n^{p+1}r_n$ dans (1), on arrive au résultat valable pour tout $n\ge1$ :
$$\boxed{\ln(n!)=\left(n+\tfrac12\right)\ln n-n+\tfrac12\ln(2\pi)+\sum_{q=1}^p\frac{c_q}{n^q}+\frac{\theta_p(n)}{n^{p+1}}},$$
avec $|\theta_p(n)|\le M_p/(p+1)$.

> [!PIEGE]
> Le résultat concerne chaque ordre $p$ **fixé** lorsque $n$ grandit. La constante $M_p$ dépend de $p$ ; rien ici n’affirme la convergence d’une série infinie de corrections à $n$ fixé.

## Partie IV — Étude d’un algorithme

On change de paramètre asymptotique : c’est maintenant la taille $p$ du système qui grandit. Pour le décompte principal, on compte les opérations de calcul des valeurs, pas les affectations, l’adressage des tableaux ni la gestion des boucles.

### Q21
> [!INDICATION]
> Traduire directement la formule d’une composante de $B$. Compter les opérations dans l’expression effectivement programmée avant de tenir compte du nombre de passages.

#### Solution

**IV.1.** La composante numéro $i$ est $i/(2(i+1)(i+2))$. Chaque valeur est indépendante des précédentes ; une boucle suffit. Le paramètre `var` permet de restituer au programme appelant le tableau rempli.

```pascal
procedure SecondMembre(var B: vecteur);
var i: integer;
begin
  for i := 1 to p do
    B[i] := i / (2.0 * (i + 1) * (i + 2))
end;
```

Les deux sommes `i + 1` et `i + 2` servent au **calcul du dénominateur** : elles comptent. Il y a ensuite deux multiplications et une division. Le coût de cette écriture est exactement $\boxed{5p}$ ; c’est donc aussi son équivalent.

### Q22
> [!INDICATION]
> Comparer la ligne $i$ à la ligne $i-1$ en tenant compte du décalage $j-1$ dans le coefficient binomial. Pour le coût, distinguer les calculs intérieurs des écritures sur les bords.

#### Solution

**IV.2.** La procédure `Coefficients` construit ligne par ligne la matrice du système $S$. La première ligne est bien constituée d’un $1$ suivi de zéros. Supposons la ligne $i-1$ correcte :

- la colonne $1$ de la nouvelle ligne doit contenir $\binom{i}{0}=1$ ;
- pour $2\le j\le i-1$, les deux termes lus dans la ligne précédente sont $\binom{i-1}{j-2}$ et $\binom{i-1}{j-1}$, dont la somme vaut $\binom{i}{j-1}$ par la relation de Pascal ;
- la diagonale doit contenir $\binom{i}{i-1}=i$, et les colonnes strictement suivantes doivent être nulles.

Les instructions réalisent exactement ces trois opérations de remplissage. Par récurrence, **la matrice produite est $A$**.

Seules les cases intérieures nécessitent une addition de coefficients. Sur la ligne $i$, la boucle de $2$ à $i-1$ fait $i-2$ passages. Le nombre total d’additions est donc
$$\sum_{i=2}^p(i-2)=\frac{(p-1)(p-2)}2.$$
Le coût de calcul des valeurs est équivalent à $\boxed{p^2/2}$.

### Q23
> [!INDICATION]
> Ne pas inverser la matrice. Choisir un sens de parcours des lignes dans lequel toutes les composantes nécessaires au calcul d’une nouvelle inconnue sont déjà disponibles.

> [!INDICATION]
> Utiliser un accumulateur initialisé avec le second membre de la ligne. À quel moment faut-il diviser par l’élément diagonal ?

#### Solution

**IV.3.** La ligne $i$ de $AC=B$ fait intervenir $c_1,\ldots,c_i$, mais aucun $c_j$ d’indice supérieur à $i$. Après avoir calculé $c_1,\ldots,c_{i-1}$, on peut donc appliquer la formule de III.4 :

```pascal
procedure Approximation(A: matrice; B: vecteur; var C: vecteur);
var i, j: integer;
    s: real;
begin
  for i := 1 to p do
  begin
    s := B[i];
    for j := 1 to i - 1 do
      s := s - A[i,j] * C[j];
    C[i] := s / A[i,i]
  end
end;
```

Au rang $1$, la boucle intérieure est vide : le programme obtient $b_1/a_{1,1}$. Ensuite, si les cases précédentes de `C` sont correctes, l’accumulateur vaut à la fin de la boucle
$$b_i-\sum_{j=1}^{i-1}a_{i,j}c_j.$$
La division donne $c_i$ et ne peut échouer puisque $a_{i,i}=i$. C’est la justification par récurrence de la procédure.

Pour le coût, chaque composante déjà connue nécessite une multiplication et une soustraction. Il y a aussi une division par ligne. D’où
$$T_C(p)=\sum_{i=1}^p\bigl(2(i-1)+1\bigr)=p^2.$$
Le coût est donc $\boxed{p^2}$.

**Vérification sur les premières lignes.** Si $p\ge3$, les deux premiers résultats sont $1/12$ et $0$. La troisième ligne doit alors donner $c_3=(3/40-1/12)/3=-1/360$. Ce test détecte notamment un décalage de colonne dans la matrice.

### Q24
> [!INDICATION]
> Additionner les trois coûts. Un ordre de grandeur ne suffit pas pour obtenir un équivalent : garder les constantes des termes dominants.

#### Solution

**IV.4.** Le calcul direct de $B$, la construction de $A$ et la résolution sont successifs. Le coût sur les valeurs est donc
$$\begin{aligned}
T(p)&=5p+\frac{(p-1)(p-2)}{2}+p^2\\
&=\frac{3p^2+7p+2}{2}.
\end{aligned}$$
Le terme linéaire de la préparation du second membre n’intervient pas dans le coefficient dominant :
$$\boxed{T(p)\sim\frac32p^2}.$$

**Précision sur le comptage.** Si l’on inclut aussi les opérations d’indice explicitement écrites, l’instruction intérieure de `Coefficients` évalue deux fois `i-1` et une fois `j-1`, en plus de l’addition des deux valeurs. Sans mutualisation et toujours hors incréments implicites des boucles, cette convention donne un coût équivalent à $2p^2$ pour `Coefficients`. Les bornes de boucles ne modifient pas les termes quadratiques ; le coût total est alors équivalent à $3p^2$. Il s’agit du même programme, avec une convention de décompte différente.

## Bilan

- **Construire le reste avant de l’estimer.** L’intégration par parties sur chaque intervalle produit un $w_k$ positif et sommable. Cela donne à la fois le sens de l’erreur dans (1) et la limite $\varepsilon_n\to0$.
- **Approximer une différence pour approcher une suite.** On choisit les $c_q$ en annulant les puissances successives de $1/k$ dans $\Delta r_k$. Le passage de la différence à la suite demande deux ingrédients distincts : $r_m\to0$ pour le télescopage, puis la comparaison avec une intégrale pour la borne.
- **Savoir interpréter un coefficient nul.** Le choix $c_2=0$ n’est pas un échec du développement : il explique pourquoi la correction $1/(12n)$ seule conduit à une erreur au plus égale à $7/(18n^3)$.
- **Exploiter la structure du calcul.** Le classement par puissances fournit un système triangulaire ; la relation de Pascal en construit les coefficients et une substitution avant le résout. Il n’est nécessaire de calculer ni factorielles pour remplir $A$, ni matrice inverse pour obtenir les $c_q$.
