# HEC Option générale — Mathématiques I 1991 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment calculer une intégrale dont on ne connaît pas de primitive explicite ? L'épreuve fait travailler sur deux variables, mais à des moments différents. En partie I, on **fixe l'exposant $a>-1$** et l'on déplace la borne inférieure $x$ dans l'intégrale
$$f_a(x)=\int_x^{+\infty}t^a e^{-t^2/2}\,dt.$$
En partie II, on s'intéresse à **la valeur en $x=0$ lorsque $a$ varie**, notée $\varphi(a)$. Il faut alors garantir une précision donnée pour tout un intervalle de valeurs de $a$.

Le préliminaire, le cas de la loi normale et les calculs de dérivées constituent les entrées les plus directes. Deux étapes demandent davantage de soin : convertir une intégration par parties en **contrôle d'erreur** (I.5), puis convertir un reste de Taylor en **critère d'arrêt** pour un calcul de somme (II.2 et II.3). Il est utile de conserver les majorations obtenues à ces étapes plutôt que de ne noter que les limites. En fin d'épreuve, sans calculatrice, on gagnera du temps en distinguant la demande du *plus petit* entier en II.3(a) de celle d'*un* entier convenable en II.3(d).

## Préliminaire

### Q1
> [!INDICATION]
> Séparer les deux bornes impropres. La condition à imposer à la puissance de $t$ est-elle la même en $0$ et en $+\infty$ ?

> [!INDICATION]
> À l'infini, comparer l'intégrande à $1/t^2$. À l'origine, chercher un équivalent en remplaçant le facteur qui a une limite non nulle par sa limite.

#### Solution

La fonction $t\mapsto t^a e^{-t^2/2}$ est positive et continue pour $t>0$. En $+\infty$, l'exponentielle l'emporte sur toute puissance : pour tout réel $b$,
$$\lim_{t\to+\infty}t^{b+2}e^{-t^2/2}=0.$$
Au-delà d'un certain seuil, $t^b e^{-t^2/2}$ est donc majoré par $1/t^2$, qui est intégrable à l'infini. Le segment entre $x>0$ et ce seuil ne présente aucune difficulté. Cela prouve la première convergence, même sans restriction sur l'exposant.

Pour descendre jusqu'à $0$, on utilise $e^{-t^2/2}\to1$. Les fonctions positives $t^a e^{-t^2/2}$ et $t^a$ sont équivalentes en $0^+$. Le critère d'intégrabilité des puissances à l'origine donne alors
$$\boxed{\int_0^{+\infty}t^a e^{-t^2/2}\,dt\ \text{converge si et seulement si }a>-1}.$$

> [!METHODE]
> Retenir la différence entre les deux conclusions. Plus loin, on rencontrera l'exposant $a-2$, qui peut être inférieur à $-1$ : il faudra regarder si l'intégrale part de $0$ ou d'un $x$ strictement positif.

## Partie I — Étude de la fonction $f_a$

La borne $x$ est maintenant la variable. Sur l'intervalle ouvert, la dérivation d'une primitive suffit. Au bord $x=0$, il faudra au contraire revenir à l'intégrale pour déterminer la pente de la courbe.

**1. Cas particulier $a=0$**

### Q2
> [!INDICATION]
> Pour $x<0$, isoler par la relation de Chasles la partie de l'intégrale qui n'a pas encore été étudiée.

#### Solution

**I.1(a).** Avec $a=0$, l'intégrande est simplement $e^{-t^2/2}$ ; il a un sens pour tout réel, y compris négatif. Si $x<0$, on écrit
$$\int_x^{+\infty}e^{-t^2/2}\,dt=\int_x^0 e^{-t^2/2}\,dt+f_0(0).$$
La première intégrale porte sur un segment et son intégrande est continu. La seconde quantité est finie par le préliminaire. **La même formule définit donc $f_0$ sur toute la droite réelle.**

### Q3
> [!INDICATION]
> Identifier le facteur qui transforme $e^{-t^2/2}$ en densité de probabilité. Observer ensuite de quel côté de $x$ on intègre.

> [!INDICATION]
> Pour la valeur en $0$, utiliser la symétrie de la densité ; pour les limites, raisonner sur la masse de la demi-droite d'intégration.

#### Solution

**I.1(b).** Soit $Z$ de loi $\mathcal N(0,1)$ et soit $\Phi$ sa fonction de répartition. Sa densité est $t\mapsto e^{-t^2/2}/\sqrt{2\pi}$. Ainsi,
$$\frac{f_0(x)}{\sqrt{2\pi}}=\mathbb P(Z\ge x).$$
C'est la fonction de survie $1-\Phi(x)$, la probabilité du point $x$ étant nulle. La moitié de la masse se trouve à droite de $0$, donc
$$\boxed{f_0(0)=\frac{\sqrt{2\pi}}{2}=\sqrt{\frac{\pi}{2}}}.$$
Si $x$ tend vers $+\infty$, il ne reste aucune masse à la limite ; si $x$ tend vers $-\infty$, on retrouve toute la masse. Après multiplication par $\sqrt{2\pi}$ :
$$
\begin{aligned}
\lim_{x\to+\infty}f_0(x)&=0,\\
\lim_{x\to-\infty}f_0(x)&=\sqrt{2\pi}.
\end{aligned}
$$

**2. Propriétés générales de $f_a$**

### Q4
> [!INDICATION]
> Pour ne dériver qu'une intégrale à bornes finies, fixer un point de référence, par exemple $1$, et exprimer $f_a(x)-f_a(1)$.

#### Solution

**I.2(a).** La relation de Chasles donne, quel que soit $x>0$,
$$f_a(x)=f_a(1)-\int_1^x t^a e^{-t^2/2}\,dt.$$
Sur $]0,+\infty[$, le produit $x^a e^{-x^2/2}$ est de classe $C^\infty$. La formule précédente fait de $f_a$ une constante moins une primitive de ce produit. Elle est donc elle-même de classe $C^\infty$ sur cet intervalle, et
$$\boxed{f'_a(x)=-x^a e^{-x^2/2}}.$$
Pour la dérivée seconde, on dérive les deux facteurs :
$$
\begin{aligned}
f''_a(x)&=-a x^{a-1}e^{-x^2/2}+x^{a+1}e^{-x^2/2}\\
&=x^{a-1}e^{-x^2/2}(x^2-a).
\end{aligned}
$$
La seconde écriture isole le seul facteur susceptible de changer de signe.

### Q5
> [!INDICATION]
> Comparer les aires qui définissent $f_a(x)$ et $f_a(y)$ lorsque $x<y$, ou lire le signe de la dérivée première.

#### Solution

**I.2(b).** Si $0<x<y$, on retire une aire strictement positive en passant de $f_a(x)$ à $f_a(y)$ :
$$f_a(x)-f_a(y)=\int_x^y t^a e^{-t^2/2}\,dt>0.$$
Ainsi **$f_a$ est strictement décroissante sur $]0,+\infty[$**. On retrouve le signe strictement négatif de $f'_a$.

### Q6
> [!INDICATION]
> Revenir à la définition d'une intégrale convergente sur $[1,+\infty[$ et exprimer ce qu'il reste après la coupure en $x$.

#### Solution

**I.2(c).** Pour $x\ge1$, l'intégrale de $1$ à $x$ tend vers $f_a(1)$ lorsque $x\to+\infty$, par définition de $f_a(1)$. En retranchant cette intégrale de sa limite, il reste précisément $f_a(x)$. D'où
$$\boxed{\lim_{x\to+\infty}f_a(x)=0}.$$

> [!PIEGE]
> Ce n'est pas le seul fait que l'intégrande tende vers zéro qui justifie la conclusion. C'est la **convergence de l'intégrale** qui assure que son reste tend vers zéro.

**3. Étude du cas $a>0$**

### Q7
> [!INDICATION]
> Chercher un prolongement continu de l'intégrande en $0$. Utiliser ensuite une primitive partant de $0$, et non de $1$.

#### Solution

**I.3(a).** Lorsque $a>0$, le produit $t^a e^{-t^2/2}$ tend vers $0$ à droite en $0$. Notons $h_a$ son prolongement continu par $h_a(0)=0$. Pour $x\ge0$, on a
$$f_a(x)=f_a(0)-\int_0^x h_a(t)\,dt.$$
L'intégrale d'une fonction continue admet cette fonction pour dérivée, avec dérivée à droite à l'extrémité gauche du domaine. Ainsi $f'_a=-h_a$ sur tout $[0,+\infty[$. Cela donne simultanément la dérivabilité et la continuité de la dérivée :
$$\boxed{f_a\in C^1([0,+\infty[)},\qquad \boxed{f'_a(0)=0}.$$

### Q8
> [!INDICATION]
> C'est la variation de la **pente** qui est demandée. Étudier le signe de la dérivée seconde et calculer la pente à l'abscisse où ce signe change.

#### Solution

**I.3(b).** Pour $x>0$, le facteur $x^{a-1}e^{-x^2/2}$ de $f''_a(x)$ est positif. Il reste à comparer $x^2$ et $a$.

- Sur $]0,\sqrt a[$, $f''_a<0$. La pente $f'_a$ décroît strictement à partir de $f'_a(0)=0$.
- Sur $]\sqrt a,+\infty[$, $f''_a>0$. La pente croît strictement et sa limite est $0$, car $x^a e^{-x^2/2}\to0$.

Le minimum de $f'_a$ est donc atteint en $\sqrt a$ et vaut
$$\boxed{-a^{a/2}e^{-a/2}}.$$

### Q9
> [!INDICATION]
> Placer le point de départ et sa tangente, puis l'abscisse où la pente est minimale. Regarder de quel côté de l'asymptote doit se terminer le tracé.

#### Solution

**I.3(c).** On part du point $A=(0,f_a(0))$, situé au-dessus de l'axe horizontal. La demi-tangente en $A$ est la droite horizontale $y=f_a(0)$. Pour la suite du tracé :

| Intervalle | Mouvement de la courbe | Courbure |
|---|---|---|
| $]0,\sqrt a[$ | Elle descend avec une pente de plus en plus négative. | Concave |
| $]\sqrt a,+\infty[$ | Elle descend avec une pente qui se rapproche de zéro. | Convexe |

La courbe a donc un **point d'inflexion** en $(\sqrt a,f_a(\sqrt a))$, mais pas d'extremum en ce point. Comme l'intégrale est strictement positive pour toute borne finie, la courbe rejoint asymptotiquement la droite $y=0$ **par au-dessus**, sans la couper.

**4. Étude du cas $-1<a<0$**

### Q10
> [!INDICATION]
> Écrire la perte $f_a(0)-f_a(x)$ sous forme d'intégrale sur $]0,x]$. Sur cet intervalle, encadrer l'exponentielle par deux constantes dépendant au plus de $x$.

> [!INDICATION]
> Utiliser l'encadrement deux fois : d'abord pour la continuité, puis après division par $x$ pour la dérivabilité à droite.

#### Solution

**I.4(a).** Contrairement au cas précédent, l'intégrande n'a pas de limite finie en $0$. Son intégrale existe néanmoins. Comme $e^{-x^2/2}\le e^{-t^2/2}\le1$ pour $0<t\le x$, l'intégration contre $t^a\,dt$ donne
$$e^{-x^2/2}\frac{x^{a+1}}{a+1}\le f_a(0)-f_a(x)\le\frac{x^{a+1}}{a+1}.$$
L'exposant $a+1$ est positif, donc la perte tend vers $0$ : $f_a$ est continue en $0$, et elle l'était déjà sur l'intervalle ouvert.

Les deux bornes de l'encadrement sont équivalentes en $0^+$. En changeant le signe et en divisant par $x$, on obtient
$$\frac{f_a(x)-f_a(0)}{x}\sim-\frac{x^a}{a+1}.$$
Ici, c'est l'exposant $a$, négatif, qui intervient : le taux d'accroissement tend vers $-\infty$. **Il n'y a pas de dérivée finie en $0$.**

### Q11
> [!INDICATION]
> Examiner le facteur $x^2-a$ lorsque $a$ est négatif. Pour inclure le point $0$, utiliser une propriété de la fonction déjà prouvée, sans chercher à y calculer $f''_a$.

#### Solution

**I.4(b).** Sur $]0,+\infty[$, on a $x^2-a>0$. La formule de I.2(a) donne donc $f''_a(x)>0$. Le critère de la dérivée seconde montre que $f_a$ est strictement convexe sur cet intervalle.

Pour une corde dont l'extrémité gauche aurait pour abscisse $0$, on peut d'abord prendre cette abscisse égale à $\varepsilon>0$, appliquer l'inégalité de convexité, puis faire tendre $\varepsilon$ vers $0$. La continuité établie en I.4(a) permet ce passage à la limite. Ainsi **$f_a$ est convexe sur $[0,+\infty[$**.

### Q12
> [!INDICATION]
> Traduire géométriquement la limite du taux d'accroissement en $0$. Pour le reste du tracé, réunir décroissance, convexité et limite à l'infini.

#### Solution

**I.4(c).** Le point de départ est toujours $A=(0,f_a(0))$. La pente des sécantes issues de $A$ tend cette fois vers $-\infty$ : **la demi-tangente en $A$ est verticale**, d'équation $x=0$.

À partir de $A$, la courbe descend. La pente $-x^a e^{-x^2/2}$ augmente continûment de $-\infty$ à $0$ sur $]0,+\infty[$ ; la courbe est donc convexe tout au long du tracé, sans point d'inflexion. Elle s'aplatit au-dessus de l'asymptote horizontale $y=0$.

**5. Étude de $f_a$ au voisinage de $+\infty$ pour $a>-1$**

### Q13
> [!INDICATION]
> Quel facteur faut-il associer à $e^{-t^2/2}$ pour disposer immédiatement d'une primitive ? Découper $t^a$ en conséquence.

> [!INDICATION]
> Effectuer d'abord l'intégration par parties avec une borne supérieure finie. Contrôler séparément le terme de bord et l'intégrale restante.

#### Solution

**I.5(a).** Écrivons $t^a=t^{a-1}t$. Sur $[x,R]$, on dérive $t^{a-1}$ et l'on prend $-e^{-t^2/2}$ comme primitive de $t e^{-t^2/2}$. D'où
$$\int_x^R t^a e^{-t^2/2}\,dt
=x^{a-1}e^{-x^2/2}-R^{a-1}e^{-R^2/2}+(a-1)\int_x^R t^{a-2}e^{-t^2/2}\,dt.$$
Le terme en $R$ tend vers zéro par croissances comparées. Quant à la dernière intégrale, sa borne inférieure est $x>0$ ; le résultat du préliminaire **à l'infini** s'applique à toute puissance, donc à $a-2$. Il vient
$$\boxed{f_a(x)=x^{a-1}e^{-x^2/2}+(a-1)\int_x^{+\infty}t^{a-2}e^{-t^2/2}\,dt}.$$

### Q14
> [!INDICATION]
> Soustraire le terme de bord obtenu en I.5(a). Parmi les facteurs du terme restant, lequel commande le signe ?

#### Solution

**I.5(b).** Pour abréger, posons $L_a(x)=x^{a-1}e^{-x^2/2}$. La différence $f_a(x)-L_a(x)$ est le produit de $a-1$ par une intégrale strictement positive. On sait donc de quel côté de la valeur exacte se trouve le terme de bord :

| Valeur du paramètre | Comparaison pour tout $x>0$ |
|---|---|
| $-1<a<1$ | $f_a(x)<L_a(x)$ |
| $a=1$ | $f_1(x)=L_1(x)$ |
| $a>1$ | $f_a(x)>L_a(x)$ |

### Q15
> [!INDICATION]
> Faire réapparaître l'intégrande de $f_a$ dans l'intégrale du reste. Majorer le facteur supplémentaire sur toute la demi-droite $[x,+\infty[$.

#### Solution

**I.5(c).** On écrit $t^{a-2}=t^a/t^2$. Une fois la valeur absolue prise, tous les facteurs sont positifs ou nuls :
$$|f_a(x)-L_a(x)|=|a-1|\int_x^{+\infty}\frac{1}{t^2}t^a e^{-t^2/2}\,dt.$$
Comme $t\ge x>0$, on peut remplacer $1/t^2$ par le majorant constant $1/x^2$ et sortir ce dernier de l'intégrale. On reconnaît alors exactement $f_a(x)$ :
$$\boxed{|f_a(x)-L_a(x)|\le\frac{|a-1|}{x^2}f_a(x)}.$$
Le raisonnement vaut des deux côtés de $a=1$.

### Q16
> [!INDICATION]
> Pour un équivalent de fonctions positives, viser une limite de quotient. Choisir le diviseur qui simplifie le membre de droite de I.5(c).

> [!INDICATION]
> Pour l'application, vérifier l'intégrabilité aux deux bornes, puis intégrer $1\cdot f_a(x)$ par parties sur un segment intérieur au domaine.

#### Solution

**I.5(d).** Divisons par $f_a(x)$, qui est strictement positif. Il vient
$$\left|1-\frac{L_a(x)}{f_a(x)}\right|\le\frac{|a-1|}{x^2}.$$
Pour $a$ fixé, le majorant tend vers zéro en $+\infty$. Le quotient tend donc vers $1$, ce qui s'écrit
$$\boxed{f_a(x)\sim x^{a-1}e^{-x^2/2}\quad(x\to+\infty)}.$$

**Application.** À l'origine, il suffit de noter que $0<f_a(x)\le f_a(0)<+\infty$. À l'infini, la fonction positive $f_a$ est équivalente à une fonction intégrable d'après le préliminaire. Ces deux arguments prouvent la convergence de $\int_0^{+\infty}f_a(x)\,dx$.

Pour en trouver la valeur, on choisit $0<\varepsilon<R$ et on primitive le facteur $1$ :
$$
\begin{aligned}
\int_\varepsilon^R f_a(x)\,dx
&=\left[xf_a(x)\right]_\varepsilon^R-\int_\varepsilon^R x f'_a(x)\,dx\\
&=\left[xf_a(x)\right]_\varepsilon^R+\int_\varepsilon^R x^{a+1}e^{-x^2/2}\,dx.
\end{aligned}
$$
En $0$, le produit $\varepsilon f_a(\varepsilon)$ tend vers zéro puisque $f_a$ est bornée. En $+\infty$, l'équivalent établi donne $Rf_a(R)\sim R^a e^{-R^2/2}$, qui tend également vers zéro. Il reste donc
$$\boxed{\int_0^{+\infty}f_a(x)\,dx=f_{a+1}(0)}.$$

> [!PIEGE]
> L'équivalent obtenu en $+\infty$ ne dit rien sur l'intégrabilité près de $0$. De même, faire l'intégration par parties sur $[\varepsilon,R]$ évite de supposer $f_a$ dérivable en $0$ lorsque $a<0$.

### Q17
> [!INDICATION]
> La borne de I.5(c) contient encore la fonction inconnue $f_a$. Utiliser I.5(b) pour la remplacer dans le bon sens, puis majorer le coefficient indépendamment de $a$.

#### Solution

**I.5(e).** Sur $]-1,1]$, on a $f_a(x)\le L_a(x)$. De plus, $|a-1|=1-a<2$. En reportant ces informations dans la majoration de I.5(c),
$$
\begin{aligned}
|f_a(x)-L_a(x)|
&\le\frac{1-a}{x^2}f_a(x)\\
&\le\frac{2}{x^2}L_a(x).
\end{aligned}
$$
En remplaçant $L_a(x)$ par son expression, on obtient la borne utilisable numériquement :
$$\boxed{|f_a(x)-x^{a-1}e^{-x^2/2}|\le2x^{a-3}e^{-x^2/2}}.\tag{1}$$

## Partie II — Calcul approché de $\varphi(a)$

On coupe l'intégrale en $x>0$. La partie sur $[0,x]$, notée $g_a(x)$, sera calculée par une série ; la partie sur $[x,+\infty[$ est $f_a(x)$, déjà estimée. Avant de choisir $x$, on cherche à réduire l'intervalle des exposants à étudier.

**1. Relation fonctionnelle vérifiée par $\varphi$**

### Q18
> [!INDICATION]
> Reprendre I.5(a) avec un exposant décalé de façon à retrouver $t^a$ sous l'intégrale du reste. Examiner le terme de bord lorsque $x$ descend vers $0$.

#### Solution

**II.1(a).** En remplaçant $a$ par $a+2$ dans I.5(a), on trouve
$$f_{a+2}(x)=x^{a+1}e^{-x^2/2}+(a+1)f_a(x).$$
À droite, le premier terme tend vers zéro en $0$ car $a+1>0$, et le deuxième tend vers $(a+1)f_a(0)$. À gauche, la limite est $f_{a+2}(0)$. Avec la notation $\varphi(a)=f_a(0)$, cela donne
$$\boxed{\varphi(a+2)=(a+1)\varphi(a)}.\tag{2}$$

> [!METHODE]
> Un pas de récurrence de longueur $2$ fait de $]-1,1]$ un intervalle de départ suffisant : tout $a>-1$ s'écrit $b+2n$ avec $-1<b\le1$ et $n$ entier naturel.

### Q19
> [!INDICATION]
> Écrire deux itérations de la relation fonctionnelle avant de former le produit général. Pour les entiers, distinguer les deux valeurs initiales nécessaires.

#### Solution

**II.1(b).** Le passage de l'exposant $a+2j$ à $a+2j+2$ multiplie la valeur de $\varphi$ par $a+2j+1$. En effectuant les $n$ passages, on obtient
$$\boxed{\varphi(a+2n)=\varphi(a)\prod_{j=0}^{n-1}(a+2j+1)}.$$
Pour $n=0$, il n'y a aucun passage et le produit vaut bien $1$.

La valeur $\varphi(0)=\sqrt{\pi/2}$ est celle de la demi-intégrale gaussienne calculée en I.1(b). L'autre valeur initiale se calcule directement :
$$\varphi(1)=\left[-e^{-t^2/2}\right]_0^{+\infty}=1.$$
Pour aller de $0$ à $2m$, on multiplie par les entiers impairs de $1$ à $2m-1$. Leur produit s'obtient en divisant $(2m)!$ par le produit des entiers pairs jusqu'à $2m$. Pour aller de $1$ à $2m+1$, c'est précisément par ces entiers pairs que l'on multiplie. Finalement,
$$\boxed{\varphi(2m)=\frac{(2m)!}{2^m m!}\sqrt{\frac{\pi}{2}}},$$
$$\boxed{\varphi(2m+1)=2^m m!}.$$

**2. Développement en série de $g_a(x)$**

### Q20
> [!INDICATION]
> Appliquer Taylor à la variable $z=t^2/2$ avant d'introduire le poids $t^a$. Dans le reste intégral, distinguer le signe de la dérivée de celui du noyau.

#### Solution

**II.2(a).** Pour $F(u)=e^{-u}$, on a $F^{(k)}(u)=(-1)^k e^{-u}$. La formule de Taylor au point $0$, évaluée en $z=t^2/2$, est donc
$$e^{-z}=\sum_{k=0}^n\frac{(-1)^k z^k}{k!}
+\frac{(-1)^{n+1}}{n!}\int_0^z(z-u)^n e^{-u}\,du.$$
Pour $t>0$, on a $z>0$ ; l'intégrale du reste est strictement positive. Multiplions l'égalité par $t^a>0$. La somme finie devient
$$S_n(t)=\sum_{k=0}^n\frac{(-1)^k t^{2k+a}}{2^k k!},$$
et la différence entre l'intégrande exact et $S_n(t)$ a le signe de $(-1)^{n+1}$. Une somme d'ordre impair sous-estime donc l'intégrande, une somme d'ordre pair le surestime. Cela vaut quels que soient les deux ordres choisis :
$$\boxed{S_{2p+1}(t)\le t^a e^{-t^2/2}\le S_{2q}(t)}.$$

> [!PIEGE]
> Si $a<0$, on n'évalue pas $t^a$ en $t=0$. Les comparaisons sont faites pour $t>0$ ; leur intégration jusqu'à $0$ se fera au sens impropre.

### Q21
> [!INDICATION]
> Parmi les sommes de parité opposée à celle de $S_n$, en choisir une dont la différence avec $S_n$ ne contient qu'un terme.

#### Solution

**II.2(b).** Prenons $n\ge1$. Les sommes $S_{n-1}$ et $S_n$ sont de parités opposées. Plus précisément :

- si $n$ est pair, $S_{n-1}(t)\le t^a e^{-t^2/2}\le S_n(t)$ ;
- si $n$ est impair, $S_n(t)\le t^a e^{-t^2/2}\le S_{n-1}(t)$.

La distance de la valeur exacte à l'extrémité $S_n(t)$ est, dans les deux cas, inférieure ou égale à la longueur de l'intervalle. Or la différence des deux sommes consécutives est leur dernier terme, signe compris. En valeur absolue,
$$\boxed{|t^a e^{-t^2/2}-S_n(t)|\le\frac{t^{2n+a}}{2^n n!}}.$$

> [!METHODE]
> Le signe du reste intégral dispense de vérifier une décroissance des termes dès le premier rang. Pour un grand $t$, les premiers termes en valeur absolue peuvent effectivement croître.

### Q22
> [!INDICATION]
> Intégrer d'abord la somme **finie** et le majorant d'erreur. Traiter le rang $0$ à part si l'argument précédent exigeait deux sommes consécutives.

> [!INDICATION]
> Pour justifier la somme infinie, fixer $x$ et faire tendre l'ordre vers l'infini dans l'estimation obtenue.

#### Solution

**II.2(c).** Pour $k\ge0$, on a $2k+a>-1$. Chaque terme de $S_n$ est donc intégrable entre $0$ et $x$. En intégrant la somme finie, on trouve
$$s_n(x)=\sum_{k=0}^n\frac{(-1)^k x^{2k+a+1}}{2^k k!(2k+a+1)}.$$
Par l'inégalité triangulaire pour une intégrale, l'erreur sur $s_n(x)$ est majorée par l'intégrale de l'erreur absolue sur $S_n(t)$. Pour $n\ge1$, II.2(b) donne donc
$$\boxed{|g_a(x)-s_n(x)|\le\frac{x^{2n+a+1}}{2^n n!(2n+a+1)}}.\tag{3}$$
Pour $n=0$, le raisonnement fonctionne encore en partant de $t^a|e^{-t^2/2}-1|\le t^a$.

Notons $B_n$ le membre de droite de (3). À $a$ et $x$ fixés,
$$\frac{B_{n+1}}{B_n}=\frac{x^2/2}{n+1}\,\frac{2n+a+1}{2n+a+3}.$$
Ce quotient tend vers $0$ ; à partir d'un certain rang, il est par exemple inférieur à $1/2$. Ainsi $B_n\to0$, ce qui entraîne $s_n(x)\to g_a(x)$. C'est bien une **série infinie** qui représente $g_a$ :
$$\boxed{g_a(x)=\sum_{k=0}^{+\infty}\frac{(-1)^k x^{2k+a+1}}{2^k k!(2k+a+1)}}.\tag{4}$$
L'estimation du reste a justifié le passage à la limite ; on n'a pas eu à supposer d'emblée qu'une série et une intégrale pouvaient être interverties.

**3. Méthode d'approximation de $\varphi(a)$ pour $-1<a\le1$**

### Q23
> [!INDICATION]
> Il faut un même $p$ pour tous les $a$. Pour $p$ fixé, commencer par la valeur la plus défavorable de l'exposant.

> [!INDICATION]
> Étudier la monotonie du majorant ainsi obtenu en $p$. Deux tests sur des entiers consécutifs pourront alors établir la minimalité.

#### Solution

**II.3(a).** L'exposant $a-3$ étant négatif, on ne peut pas prendre $p=0$. Pour $p\ge1$, l'expression $p^{a-3}$ est maximale lorsque $a=1$ (pour $p=1$, elle est constante). La condition uniforme est donc exactement
$$H(p)\le10^{-5},\qquad H(p)=\frac{2e^{-p^2/2}}{p^2}.$$
Les deux facteurs $p^{-2}$ et $e^{-p^2/2}$ sont positifs et strictement décroissants pour $p>0$. Il suffit de situer le franchissement du seuil.

- **En $4$**, on a $H(4)=1/(8e^8)$. Comme $e<3$, son dénominateur est inférieur à $8\cdot3^8=52\,488<10^5$. La valeur de $H(4)$ est donc trop grande.
- **En $5$**, on a $H(5)=(2/25)e^{-25/2}$. Les termes de degrés $0$ à $4$ de la série de $e^2$ ont pour somme $1+2+2+4/3+2/3=7$. Ainsi $e^{25/2}>e^{12}>7^6>10^5$, ce qui suffit pour $H(5)<10^{-5}$.

La décroissance exclut d'un coup tous les entiers positifs inférieurs à $4$ :
$$\boxed{p_{\min}=5}.$$

### Q24
> [!INDICATION]
> Distinguer l'erreur sur l'approximation de la queue et la queue elle-même. Laquelle des deux quantités est directement majorée par (1) ?

#### Solution

**II.3(b).** Pour $x=5$, l'inégalité (1) fournit
$$|f_a(5)-5^{a-1}e^{-25/2}|\le2\cdot5^{a-3}e^{-25/2}.$$
Le membre de droite est au plus $H(5)$ sur $]-1,1]$. C'est précisément ce qui a été vérifié en II.3(a). Ainsi **l'erreur commise en remplaçant $f_a(5)$ par $5^{a-1}e^{-25/2}$ ne dépasse pas $10^{-5}$**, indépendamment de $a$.

### Q25
> [!INDICATION]
> Former le quotient $u_{k+1}/u_k$ avant tout calcul de puissance ou de factorielle. Pour la boucle, vérifier ce qui doit se passer lorsque $n=0$.

#### Solution

**II.3(c).** Dans le quotient, la puissance de $5$ fournit un facteur $25$, celle de $2$ fournit $1/2$, et le quotient des factorielles fournit $1/(k+1)$. Il reste le quotient des facteurs dépendant de $a$. D'où
$$\boxed{u_{k+1}=\frac{25}{2(k+1)}\frac{2k+a+1}{2k+a+3}\,u_k}.$$
Le terme initial est $u_0=1/(a+1)$, bien défini puisque $a>-1$. On mémorise un seul terme et on le met à jour $n$ fois :

```python
def terme_u(n, a):
    u = 1 / (a + 1)
    for k in range(n):
        facteur = 25 * (2*k + a + 1) / (2 * (k + 1) * (2*k + a + 3))
        u = facteur * u
    return u
```

Au début de l'itération d'indice `k`, la variable `u` représente $u_k$. À l'issue de cette itération, elle représente $u_{k+1}$. Si $n=0$, la boucle est vide et renvoie bien le terme initial. Pour calculer la somme plutôt que le seul $u_n$, on peut accumuler les termes $(-1)^k u_k$ au fur et à mesure, puis multiplier par $5^{a+1}$.

### Q26
> [!INDICATION]
> Dans (3), séparer les facteurs qui dépendent de $a$ de la puissance et de la factorielle qui dépendent de $n$. Chercher un majorant valable sur tout l'intervalle.

> [!INDICATION]
> Il n'est pas demandé de minimiser $n$. Pour éviter une grosse factorielle, comparer un terme de la série de l'exponentielle à la somme de cette série.

#### Solution

**II.3(d).** En $x=5$, la borne (3) prend la forme
$$B_n(a)=\frac{5^{a+1}}{2n+a+1}\frac{(25/2)^n}{n!}.$$
Comme $0<a+1\le2$, le numérateur du premier facteur ne dépasse pas $25$, et son dénominateur est supérieur à $2n$. On dispose, pour $n\ge1$, du majorant uniforme
$$B_n(a)\le\frac{25}{2n}\frac{(25/2)^n}{n!}.$$

Choisissons $n=50$, de façon que $25/2$ soit exactement $n/4$. Dans la série de $e^{50}$, tous les termes sont positifs ; le terme $50^{50}/50!$ est donc inférieur à la somme. Il en résulte
$$\frac{(25/2)^{50}}{50!}<\left(\frac{e}{4}\right)^{50}.$$
Cette dernière puissance s'estime à la main. En effet, $e<3$ et $3^5=243<256=4^4$, donc $(3/4)^5<1/4$. En élevant à la puissance $10$, on trouve $(e/4)^{50}<4^{-10}<10^{-5}$. Le facteur $25/(2n)$ ne peut qu'améliorer la borne pour $n=50$. Finalement,
$$\boxed{|g_a(5)-s_{50}(5)|\le10^{-5}\quad\text{pour tout }a\in]-1,1]}.$$

> [!METHODE]
> Une convergence pour chaque $a$ fixé ne donne pas directement un rang commun à tous les $a$. Ici, c'est la majoration de $5^{a+1}/(2n+a+1)$ **avant** le choix de $n$ qui garantit l'uniformité.

### Q27
> [!INDICATION]
> Écrire la valeur exacte et la valeur approchée comme sommes de deux contributions. Attribuer à chacune son erreur propre avant de conclure sur la précision totale.

#### Solution

**II.3(e).** La quantité exacte est $g_a(5)+f_a(5)$. Pour la première contribution, on dispose de $s_{50}(5)$ ; pour la seconde, du terme de bord $5^{a-1}e^{-25/2}$. Posons donc
$$A(a)=s_{50}(5)+5^{a-1}e^{-25/2}.$$
Il n'est pas nécessaire de supposer que les erreurs se compensent. On a
$$
\begin{aligned}
|\varphi(a)-A(a)|
&\le |g_a(5)-s_{50}(5)|+|f_a(5)-5^{a-1}e^{-25/2}|\\
&\le 2\cdot10^{-5}.
\end{aligned}
$$
**Oui, la précision demandée est assurée sur tout $]-1,1]$.**

On peut même décider de négliger entièrement la queue. Pour le justifier, la seule estimation de II.3(b) ne suffit pas à elle seule : elle porte sur une *différence*. Mais I.5(b) donne $f_a(5)\le5^{a-1}e^{-25/2}$. Puisque $a\le1$, ce dernier terme est au plus $e^{-25/2}<10^{-5}$. La valeur $s_{50}(5)$ seule approche donc également $\varphi(a)$ à $2\cdot10^{-5}$ près. Dans les deux cas, la démonstration contrôle la troncature mathématique et non les éventuelles erreurs d'arrondi dans l'évaluation des termes.

## Bilan

- **Pour une intégrale à borne variable**, fixer une borne de référence pour dériver sur l'intervalle ouvert ; au bord, étudier l'aire sur $[0,x]$ et, si nécessaire, la diviser par $x$ pour connaître la tangente.
- **Pour transformer une intégration par parties en équivalent**, ne pas abandonner le reste après avoir trouvé le terme principal. Ici, en extraire le facteur majorant $1/x^2$ donne directement un contrôle relatif.
- **Pour certifier une valeur approchée**, distinguer l'erreur sur la queue et l'erreur sur la somme finie. Le signe du reste de Taylor contrôle la seconde, le signe du reste d'intégration par parties contrôle la première. C'est leur majoration uniforme, et non une simple convergence, qui valide le choix commun $x=5$, $n=50$.
