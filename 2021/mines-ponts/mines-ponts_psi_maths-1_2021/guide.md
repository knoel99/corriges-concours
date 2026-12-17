# Mines-Ponts PSI — Maths 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/92a57b520bb95b4fe7755a1806cc23187dcee42d#diff-27ba28caf4e530089a9b7e04254b565bbcd6761b24c381475a0455aa4617e7c7) |

## Présentation du sujet

Dans ce problème de 3 heures sans calculatrice, on forme une moyenne empirique alors que les variables que l’on additionne n’ont pas d’espérance finie. Que peut-on encore calculer ? L’idée est de prendre l’espérance d’une **fonction bornée** de la moyenne, ici le cosinus, plutôt que celle de la moyenne elle-même.

Les 22 questions se répartissent en cinq blocs :

- **Q1–Q2 :** préciser le critère d’existence d’une espérance en probabilité discrète.
- **Q3–Q5 :** exploiter une probabilité de queue et suivre la symétrie lors d’une transformation ou d’une addition.
- **Q6–Q13 :** calculer deux sommes de séries. C’est la partie d’analyse : formule de Taylor avec reste intégral, intégrales à paramètre et calcul complexe.
- **Q14–Q18 :** relier les séries précédentes à la fonction caractéristique. Le passage des probabilités ponctuelles aux probabilités de queue, en Q16, prépare le développement en zéro.
- **Q19–Q22 :** utiliser l’indépendance pour passer à la moyenne de $n$ variables, puis distinguer convergence simple et convergence uniforme.

**Gestion du temps.** Une répartition possible est de consacrer 25 minutes à Q1–Q5, 55 minutes à Q6–Q13, 55 minutes à Q14–Q18 et 30 minutes à Q19–Q22, en gardant 15 minutes pour la lecture et la vérification. Les trois premiers blocs peuvent être abordés séparément. Un blocage sur le calcul de $F$ ne doit pas empêcher de traiter Q14–Q16, ni Q19–Q20. Les signes à vérifier en priorité sont ceux de la série des sinus en Q13 et de son coefficient en Q18.

## Questions de cours

Pour une loi discrète, il faut distinguer la somme qui définit l’espérance et le critère qui autorise à former cette somme sans choisir un ordre particulier pour ses termes.

### Q1
> [!INDICATION]
> Écrire la contribution d’une valeur $x$ de $X$ à l’espérance. Quelle condition assure que l’on peut sommer ces contributions dans n’importe quel ordre ?

> [!INDICATION]
> Pour passer à $|X|$, regrouper les valeurs de $X$ qui ont la même valeur absolue.

#### Solution

Notons $D$ l’ensemble des valeurs distinctes de $X$ et $p_x=\mathbb P(X=x)$. Dire que $X$ est d’espérance finie signifie que la famille $(xp_x)_{x\in D}$ est absolument sommable :
$$\sum_{x\in D}|x|p_x<+\infty.$$
C’est sous cette condition que l’on pose $\mathbb E(X)=\sum_{x\in D}xp_x$.

Pour $y\in |X|(\Omega)$, l’événement $|X|=y$ est la réunion disjointe des événements $X=x$ tels que $|x|=y$. Pour la variable positive $|X|$, la somme à étudier est donc
$$
\begin{aligned}
\sum_{y\in |X|(\Omega)}y\,\mathbb P(|X|=y)
&=\sum_{y\in |X|(\Omega)}\sum_{\substack{x\in D\\ |x|=y}}|x|p_x\\
&=\sum_{x\in D}|x|p_x.
\end{aligned}
$$
Ce regroupement est légitime même avant de savoir si la somme est finie, puisque les termes sont positifs ou nuls. **Les deux critères de finitude coïncident.**

### Q2
> [!INDICATION]
> Dans le critère de Q1, séparer les valeurs qui appartiennent à $[-M,M]$ et celles qui n’y appartiennent pas.

#### Solution

L’hypothèse $\mathbb P(|X|\le M)=1$ n’interdit pas formellement une valeur de $X$ hors de $[-M,M]$ sur une issue de probabilité nulle. Elle garantit cependant que toute telle valeur a une masse $p_x$ nulle. Par conséquent,
$$
\begin{aligned}
\sum_{x\in D}|x|p_x
&=\sum_{\substack{x\in D\\ |x|\le M}}|x|p_x\\
&\le M\sum_{\substack{x\in D\\ |x|\le M}}p_x\\
&=M.
\end{aligned}
$$
La somme étant finie, **$X$ est d’espérance finie**.

## Généralités sur les variables aléatoires

La condition $(D_\alpha)$ porte sur la probabilité de **dépasser ou atteindre** un seuil et non sur la probabilité de prendre une valeur précise. La symétrie, elle, est une propriété de la loi : elle a un sens même lorsqu’il n’y a pas d’espérance.

### Q3
> [!INDICATION]
> Pour un entier positif $m$, compter, parmi les $K$ premiers seuils entiers, ceux que l’on atteint avec la valeur $m$. Comparer ce nombre à $m$.

> [!INDICATION]
> Comparer les sommes partielles des probabilités de queue à celles d’une série de référence. Pour le carré, chercher une comparaison valable sur les entiers.

#### Solution

Posons $N=|X|$ et $p_m=\mathbb P(N=m)$. Fixons un entier $K\ge1$. Une observation égale à $m$ est comptée à chacun des seuils de $1$ à $\min(m,K)$. Comme la somme sur les seuils est finie, on peut écrire
$$
\begin{aligned}
\sum_{k=1}^{K}\mathbb P(N\ge k)
&=\sum_{k=1}^{K}\sum_{m=k}^{\infty}p_m\\
&=\sum_{m=0}^{\infty}\min(m,K)\,p_m.
\end{aligned}
$$
D’après $(D_\alpha)$, la probabilité au seuil $k$ est équivalente à $\alpha/k$, avec $\alpha>0$. La somme des $K$ premières probabilités de queue tend donc vers $+\infty$. Si la série $\sum_{m\ge0}mp_m$ convergait, sa somme majorerait ces sommes partielles pour tout $K$ puisque $\min(m,K)\le m$. Cette série diverge donc. Par Q1, **$X$ n’est pas d’espérance finie**.

Enfin, pour tout entier naturel $m$, on a $m^2\ge m$, y compris pour $m=0$. La série $\sum_{m\ge0}m^2p_m$ diverge par comparaison, donc **$X^2$ n’est pas d’espérance finie**.

> [!PIEGE]
> La série qui définit l’espérance de $|X|$ diverge vers $+\infty$. Une compensation entre termes de signes opposés ne suffit pas à satisfaire le critère de convergence absolue pour $X$.

### Q4
> [!INDICATION]
> Appliquer la même fonction aux variables $X$ et $-X$, puis utiliser l’imparité. À quel moment l’hypothèse d’espérance finie devient-elle nécessaire ?

#### Solution

La symétrie signifie que $X$ et $-X$ ont la même loi. Le transfert de l’égalité en loi donne la même propriété pour $f(X)$ et $f(-X)$. Or l’imparité donne l’égalité de variables $f(-X)=-f(X)$. Ainsi $f(X)$ et son opposée ont même loi : **$f(X)$ est symétrique**.

Si $f(X)$ est d’espérance finie, l’espérance ne dépend que de sa loi. On en déduit
$$
\begin{aligned}
\mathbb E(f(X))
&=\mathbb E(-f(X))\\
&=-\mathbb E(f(X)).
\end{aligned}
$$
Le nombre réel $\mathbb E(f(X))$ est donc **nul**. La première partie du raisonnement, contrairement à la seconde, ne requiert aucun moment.

### Q5
> [!INDICATION]
> La loi d’un couple discret est déterminée par ses probabilités ponctuelles. Quelle hypothèse permet de calculer chacune d’elles à partir des lois marginales ?

> [!INDICATION]
> Après avoir comparé les lois des couples, choisir une application des couples vers les réels.

#### Solution

Fixons deux réels $x,y$. La probabilité que le couple $(-X,-Y)$ soit égal à $(x,y)$ se calcule en revenant à $(X,Y)$ :
$$
\begin{aligned}
\mathbb P(-X=x,-Y=y)
&=\mathbb P(X=-x,Y=-y)\\
&=\mathbb P(X=-x)\mathbb P(Y=-y)\\
&=\mathbb P(X=x)\mathbb P(Y=y)\\
&=\mathbb P(X=x,Y=y).
\end{aligned}
$$
On a utilisé l’indépendance pour factoriser, la symétrie pour changer les signes, puis l’indépendance à nouveau pour reconnaître la loi jointe. Les couples ont donc même loi. En leur appliquant l’addition, on voit que $-X-Y$ a même loi que $X+Y$ : **la somme est symétrique**.

> [!METHODE]
> Pour transporter une propriété de loi à une expression de plusieurs variables, comparer d’abord les **lois jointes**. La seule connaissance des lois marginales ne détermine pas en général celle de la somme.

## Deux sommes de séries

Le paramètre $z$ est fixé, de module inférieur ou égal à $1$ et distinct de $1$. On travaille avec des fonctions complexes d’une **variable réelle**. Cette approche permet d’atteindre le cercle $|z|=1$ sans supposer qu’un développement en série valable dans le disque ouvert reste valable au bord.

### Q6
> [!INDICATION]
> Distinguer $u<1$ de $u=1$ pour vérifier que la définition intégrale a un sens. Calculer ensuite les premières dérivées par rapport à la borne supérieure.

#### Solution

Si $0\le u<1$, le module de $uz$ est strictement inférieur à $1$. Si $u=1$, l’hypothèse $z\ne1$ intervient. Dans les deux cas, $1-uz$ est non nul. La fonction $u\mapsto z/(1-uz)$ est donc de classe $C^\infty$ sur le segment.

Par le théorème fondamental de l’analyse, $L$ est bien définie, sa dérivée est l’intégrande évalué en $t$, et elle est elle-même de classe $C^\infty$. Pour passer à l’ordre suivant, on utilise
$$\frac{d}{dt}(1-tz)^{-n}=nz(1-tz)^{-n-1}.$$
Partant de $L'(t)=z/(1-tz)$, on obtient par récurrence
$$\boxed{L^{(n)}(t)=(n-1)!\,\frac{z^n}{(1-tz)^n}\qquad(n\ge1).}$$

### Q7
> [!INDICATION]
> Comparer le module d’un complexe à sa partie réelle. Quel point du disque unité fermé a une partie réelle égale à $1$ ?

#### Solution

Dans le disque $|z|\le1$, le seul point de partie réelle $1$ est $z=1$. Ce point est exclu, donc $\operatorname{Re}z<1$. Pour $0<t\le1$, on en déduit
$$
\begin{aligned}
|1-tz|
&\ge \operatorname{Re}(1-tz)\\
&=1-t\operatorname{Re}z\\
&>1-t.
\end{aligned}
$$
On a ainsi directement **l’inégalité stricte**, y compris à l’extrémité $t=1$. En revanche, à $t=0$ les deux membres vaudraient $1$.

### Q8
> [!INDICATION]
> Localiser le point où le quotient des deux modules peut valoir $1$. Sa présence empêche-t-elle de passer à la limite sous l’intégrale ?

> [!INDICATION]
> Dans la seconde intégrale, isoler la puissance déjà étudiée. Pour le facteur restant, revenir à la non-annulation établie en Q6.

#### Solution

Introduisons la fonction continue $\rho(t)=(1-t)/|1-tz|$. La question précédente assure $\rho(t)<1$ sur $]0,1]$, tandis que $\rho(0)=1$. La limite simple de $\rho^n$ vaut donc $1$ en $0$ et $0$ sur $]0,1]$. Elle est continue par morceaux et son intégrale est nulle. Comme $0\le\rho^n\le1$ et que la constante $1$ est intégrable sur $[0,1]$, le théorème de convergence dominée donne
$$\int_0^1\left|\frac{1-t}{1-tz}\right|^n\,dt\longrightarrow0.$$
Cette majoration contrôle aussi l’intégrale de la puissance complexe sans module.

Pour traiter le dénominateur à la puissance $n+1$, posons $m_z=\min_{0\le t\le1}|1-tz|$. La fonction $t\mapsto|1-tz|$ est continue sur le segment $[0,1]$ et elle est strictement positive d’après Q6, donc son minimum est atteint et strictement positif. On a
$$
\begin{aligned}
\left|\frac{z^{n+1}(1-t)^n}{(1-tz)^{n+1}}\right|
&=\frac{|z|^{n+1}}{|1-tz|}\,\rho(t)^n\\
&\le m_z^{-1}\rho(t)^n .
\end{aligned}
$$
En intégrant cette majoration, on obtient
$$\boxed{\int_0^1\frac{z^{n+1}(1-t)^n}{(1-tz)^{n+1}}\,dt\longrightarrow0.}$$

> [!METHODE]
> Une autre façon de traiter le point $0$ est de couper en $b\in]0,1[$. Sur $[0,b]$, la première intégrale est majorée par $b$ ; sur $[b,1]$, elle est majorée par $(1-b)(\max_{[b,1]}\rho)^n$. On fait tendre d’abord $n$ vers l’infini, puis $b$ vers zéro. Il n’est pas nécessaire que $\rho^n$ tende uniformément vers zéro sur tout le segment.

### Q9
> [!INDICATION]
> Reconnaître, dans la seconde intégrale de Q8, le produit d’une dérivée de $L$ et d’une puissance de la distance à l’extrémité $1$.

#### Solution

On développe la fonction de variable réelle $L$ entre $0$ et $1$. La formule de Taylor à l’ordre $n$ avec reste intégral, valable pour ses parties réelle et imaginaire, donne
$$L(1)=\sum_{k=0}^{n}\frac{L^{(k)}(0)}{k!}+\int_0^1\frac{(1-t)^n}{n!}\,L^{(n+1)}(t)\,dt.$$
Le terme d’ordre zéro est nul. À l’ordre $k\ge1$, le coefficient est $z^k/k$, grâce au facteur $(k-1)!$ de Q6. Le reste est exactement la seconde intégrale de Q8. Il tend vers zéro, ce qui prouve à la fois la convergence et la valeur de la somme :
$$\boxed{\sum_{k=1}^{\infty}\frac{z^k}{k}=L(1).}$$

> [!PIEGE]
> Lorsque $|z|=1$, la série des modules est la série harmonique. La preuve par le reste intégral établit la convergence de la série complexe elle-même, pas sa convergence absolue.

### Q10
> [!INDICATION]
> Sur quel ensemble cherche-t-on un minorant uniforme ? Examiner d’abord si la fonction peut s’y annuler, puis utiliser la nature de cet ensemble.

#### Solution

L’exponentielle $t\mapsto e^{it}$, le produit, l’addition et le module sont continus. Ainsi $\gamma$ est continue sur $\mathbb R^2$.

Fixons $a\in]0,\pi[$ et posons $K_a=[-a,a]\times[0,1]$. Si $1+ue^{it}=0$ sur ce rectangle, le passage aux modules donne $u=1$, puis l’équation devient $e^{it}=-1$. Les solutions en $t$ sont des multiples impairs de $\pi$, dont aucun n’appartient à $[-a,a]$. La fonction $\gamma$ est donc strictement positive sur $K_a$.

Ce rectangle est borné puisque ses coordonnées le sont. Il est fermé car, dans toute suite convergente de points du rectangle, chaque coordonnée a sa limite dans le segment fermé correspondant. Par le théorème des bornes atteintes, $\gamma$ atteint son minimum sur $K_a$, donc
$$\boxed{m_a:=\min_{(t,u)\in K_a}|1+ue^{it}|>0.}$$
C’est bien un minorant valable simultanément pour tous les points du rectangle.

### Q11
> [!INDICATION]
> Dans la dérivation, $t$ est le paramètre et $u$ la variable intégrée. Calculer la dérivée partielle correspondante avant de permuter dérivation et intégration.

> [!INDICATION]
> Vérifier les hypothèses du théorème sur chaque rectangle de Q10. Il n’est pas nécessaire de disposer d’un même minorant lorsque $a$ tend vers $\pi$.

#### Solution

Écrivons $h(t,u)=e^{it}/(1+ue^{it})$. Le dénominateur est non nul pour $|t|<\pi$ et $0\le u\le1$. La dérivation du quotient donne
$$
\begin{aligned}
\partial_t h(t,u)
&=\frac{i e^{it}(1+ue^{it})-e^{it}u i e^{it}}{(1+ue^{it})^2}\\
&=\frac{i e^{it}}{(1+ue^{it})^2}.
\end{aligned}
$$
Sur $K_a$, $h$ et $\partial_t h$ sont continues. La première est majorée en module par $1/m_a$, la seconde par $1/m_a^2$, indépendamment de $u$ et de $t$ dans ce rectangle. Ces majorants constants sont intégrables sur l’intervalle d’intégration $[0,1]$.

Le théorème de dérivation des intégrales à paramètre assure alors que $F$ est de classe $C^1$ sur $]-a,a[$. Tout point de $]-\pi,\pi[$ appartenant à un tel intervalle, on obtient sur tout le domaine
$$\boxed{F'(t)=\int_0^1\frac{i e^{it}}{(1+ue^{it})^2}\,du.}$$

### Q12
> [!INDICATION]
> Calculer l’intégrale de Q11 en cherchant une primitive par rapport à $u$. Dans cette opération, $e^{it}$ est constant.

> [!INDICATION]
> Factoriser le dénominateur obtenu à l’aide du demi-angle. Pour remonter de $F'$ à $F$, choisir une valeur simple du paramètre.

#### Solution

La dérivée en $u$ de $(1+ue^{it})^{-1}$ fait apparaître le dénominateur au carré voulu. Ainsi
$$
\begin{aligned}
F'(t)
&=\left[-\frac{i}{1+ue^{it}}\right]_{0}^{1}\\
&=i-\frac{i}{1+e^{it}}\\
&=\frac{i e^{it}}{1+e^{it}}\\
&=\frac{i e^{it/2}}{2\cos(t/2)}.
\end{aligned}
$$
En développant $e^{it/2}$ en cosinus et sinus, on lit
$$\boxed{F'(t)=-\frac12\tan(t/2)+\frac i2.}$$

Sur l’intervalle considéré, le cosinus du demi-angle est strictement positif. On peut donc prendre son logarithme réel : la dérivée de $\ln(\cos(t/2))$ est précisément $-\tfrac12\tan(t/2)$. La partie imaginaire de $F'$ est constante. Pour déterminer la constante d’intégration, calculons
$$
\begin{aligned}
F(0)&=\int_0^1\frac{du}{1+u}\\
&=\ln 2.
\end{aligned}
$$
Il en résulte
$$\boxed{F(t)=\ln\bigl(2\cos(t/2)\bigr)+\frac{it}{2}\qquad(-\pi<t<\pi).}$$

### Q13
> [!INDICATION]
> Dans Q9, choisir $z$ pour réunir les deux séries demandées en une seule. Faire ensuite coïncider le dénominateur de $L$ avec celui de $F$ en respectant l’intervalle de définition de $F$.

> [!INDICATION]
> Après le changement d’angle, vérifier aussi le signe du numérateur, avant de prendre les parties réelle et imaginaire.

#### Solution

Fixons $\theta\in]0,2\pi[$. Le choix $z=e^{i\theta}$ est autorisé dans Q9 car $z\ne1$. Pour écrire $1-uz$ sous la forme $1+ue^{it}$, prenons $t=\theta-\pi$. Alors $e^{it}=-z$ et, surtout, $t$ appartient bien à $]-\pi,\pi[$. Le numérateur de $L$ vaut $-e^{it}$, d’où
$$
\begin{aligned}
\sum_{n=1}^{\infty}\frac{e^{in\theta}}n
&=L(1)\\
&=-F(\theta-\pi)\\
&=-\ln\bigl(2\sin(\theta/2)\bigr)+i\,\frac{\pi-\theta}{2}.
\end{aligned}
$$
Le sinus du demi-angle est positif pour les $\theta$ considérés. Les parties réelle et imaginaire des sommes partielles passent à la limite et donnent
$$\boxed{\sum_{n=1}^{\infty}\frac{\cos(n\theta)}n=-\ln\bigl(2\sin(\theta/2)\bigr),}$$
$$\boxed{\sum_{n=1}^{\infty}\frac{\sin(n\theta)}n=\frac{\pi-\theta}{2}.}$$

> [!METHODE]
> Pour contrôler le changement d’angle, essayer $\theta=\pi$ : il correspond à $t=0$. La série complexe devient réelle et vaut $-F(0)=-\ln 2$, en accord avec le premier terme négatif de la série harmonique alternée ainsi obtenue.

## Fonction caractéristique d’une variable aléatoire symétrique

On revient à $\Phi_X(t)=\mathbb E(\cos(tX))$. Les deux premières questions ne nécessitent pas la condition de dispersion. Celle-ci entre en jeu lorsqu’on cherche non plus la seule continuité, mais **l’ordre de grandeur de $\Phi_X(t)-1$**.

### Q14
> [!INDICATION]
> Identifier la variable dont on prend réellement l’espérance. Examiner ensuite ce que change le remplacement de $t$ par $-t$.

#### Solution

Pour tout réel $t$, on a $|\cos(tX)|\le1$, même si $X$ n’est pas bornée. C’est donc à $\cos(tX)$ que l’on applique Q2 : son espérance existe et est finie. La parité du cosinus donne $\cos(-tX)=\cos(tX)$ pour chaque issue, donc **$\Phi_X$ est paire**. Enfin,
$$
\begin{aligned}
|\Phi_X(t)|
&\le \mathbb E(|\cos(tX)|)\\
&\le 1.
\end{aligned}
$$
Au point $t=0$, la variable intégrée est la constante $1$, donc $\Phi_X(0)=1$.

### Q15
> [!INDICATION]
> Le théorème du transfert pour l’espérance fournit une série de fonctions de $t$. Chercher un majorant de chaque terme qui ne dépende pas de $t$.

#### Solution

Pour $x\in D=X(\Omega)$, notons $p_x=\mathbb P(X=x)$. La formule de transfert donne
$$\Phi_X(t)=\sum_{x\in D}p_x\cos(tx).$$
Chaque terme est une fonction continue de $t$. Il ne suffit pas, pour conclure, que la série converge en chaque point ; ici on dispose de la majoration uniforme
$$\sup_{t\in\mathbb R}|p_x\cos(tx)|\le p_x.$$
Or la somme des $p_x$ vaut $1$. La série de fonctions converge donc normalement sur $\mathbb R$. Elle y converge en particulier uniformément, et le théorème de continuité d’une limite uniforme donne **la continuité de $\Phi_X$ sur $\mathbb R$**.

> [!PIEGE]
> La même majoration ne justifierait pas une dérivation terme à terme : dériver $\cos(tx)$ introduit un facteur $x$. La somme des $|x|p_x$ n’est justement pas finie sous $(D_\alpha)$.

### Q16
> [!INDICATION]
> Le cosinus permet de travailler avec $|X|$. Comment exprimer la masse d’une valeur entière à l’aide de deux probabilités de queue consécutives ?

> [!INDICATION]
> Pour déplacer la différence d’indices des probabilités sur les cosinus, commencer par une somme finie et conserver les termes de bord.

#### Solution

On a $\cos(tX)=\cos(t|X|)$. De plus, puisque $|X|$ ne prend que des valeurs entières, l’événement $|X|\ge n$ est la réunion disjointe de $|X|=n$ et de $|X|\ge n+1$. La masse au point $n$ vaut donc $R_n-R_{n+1}$. Le transfert donne
$$\boxed{\Phi_X(t)=\sum_{n=0}^{\infty}(R_n-R_{n+1})\cos(nt).}$$
La somme des différences $R_n-R_{n+1}$ vaut $1$ : cette première série converge absolument.

Posons $c_n=\cos(nt)$. Pour $N\ge1$, décalons uniquement l’indice du second terme de la différence :
$$
\begin{aligned}
\sum_{n=0}^{N}(R_n-R_{n+1})c_n
&=\sum_{n=0}^{N}R_nc_n-\sum_{n=1}^{N+1}R_nc_{n-1}\\
&=R_0c_0+\sum_{n=1}^{N}R_n(c_n-c_{n-1})-R_{N+1}c_N .
\end{aligned}
$$
Le premier terme vaut $1$ et le dernier tend vers zéro puisque $|c_N|\le1$ et $R_{N+1}\to0$. La convergence du membre de gauche assure donc celle de la nouvelle série, et
$$\boxed{\Phi_X(t)=1+\sum_{n=1}^{\infty}R_n\bigl[\cos(nt)-\cos((n-1)t)\bigr].}$$

> [!METHODE]
> Cette sommation par parties discrète évite de soustraire d’emblée deux séries infinies dont on n’a pas encore justifié la convergence. Le terme constant provient du bord inférieur $n=0$.

### Q17
> [!INDICATION]
> Dans $R_n$, isoler le terme dont on connaît les séries trigonométriques par Q13. Quel type de convergence obtient-on pour la série du reste ?

> [!INDICATION]
> Examiner la valeur en zéro de cette dernière série complexe : a-t-elle une partie imaginaire ? Distinguer ensuite son effet sur chacune des deux sommes demandées.

#### Solution

Écrivons $R_n=\alpha/n+d_n$ pour $n\ge1$. L’hypothèse de dispersion dit précisément que $d_n=O(n^{-2})$, donc $\sum_{n\ge1}|d_n|$ converge. Puisque $|e^{int}|=1$, la série
$$H(t)=\sum_{n=1}^{\infty}d_ne^{int}$$
converge normalement sur $\mathbb R$. Les termes étant continus, sa somme est continue, notamment en $t=0$. Posons $C=\sum_{n=1}^{\infty}d_n$. On obtient
$$\boxed{\lim_{t\to0^+}H(t)=C.}$$
Le caractère réel de $C$ vient du fait que tous les $d_n$ sont réels.

À présent, prenons $0<t<2\pi$. La partie $\alpha/n$ donne deux séries convergentes par Q13 ; la partie $d_n$ donne deux séries absolument convergentes. La décomposition est donc licite et donne
$$
\begin{aligned}
A(t):=\sum_{n=1}^{\infty}R_n\cos(nt)
&=-\alpha\ln\bigl(2\sin(t/2)\bigr)+\operatorname{Re}H(t),\\
B(t):=\sum_{n=1}^{\infty}R_n\sin(nt)
&=\alpha\,\frac{\pi-t}{2}+\operatorname{Im}H(t).
\end{aligned}
$$
En $0^+$, le quotient $2\sin(t/2)/t$ tend vers $1$. Son logarithme tend vers zéro, donc le premier logarithme ci-dessus vaut $\ln t+o(1)$. Par ailleurs $\operatorname{Re}H(t)\to C$ et $\operatorname{Im}H(t)\to0$. On a même
$$A(t)=-\alpha\ln t+C+o(1),$$
d’où les deux estimations utiles :
$$\boxed{A(t)=O(|\ln t|),}$$
$$\boxed{B(t)=\frac{\pi\alpha}{2}+o(1).}$$

> [!PIEGE]
> C’est dans la série de coefficients $d_n$ que l’on peut passer à la limite terme à terme en zéro. Dans la série de coefficients $1/n$, remplacer directement $t$ par zéro ferait croire, à tort, que la somme des sinus tend vers zéro.

### Q18
> [!INDICATION]
> Développer $\cos((n-1)t)$ avec une formule d’addition. Identifier le coefficient de chacune des séries de Q17.

> [!INDICATION]
> Comparer les deux produits obtenus à $t$. Pour étudier la dérivabilité, distinguer la pente à droite de celle à gauche.

#### Solution

L’identité trigonométrique à utiliser est
$$\cos((n-1)t)=\cos(nt)\cos t+\sin(nt)\sin t.$$
Ainsi, dans la différence de Q16, le terme en sinus intervient avec le signe **moins**. Puisque les séries $A$ et $B$ convergent pour $0<t<2\pi$, on peut écrire
$$\Phi_X(t)-1=(1-\cos t)A(t)-\sin t\,B(t).$$
Examinons chaque terme en $0^+$. Le facteur $1-\cos t$ est $O(t^2)$. Même multiplié par une quantité en $O(|\ln t|)$, il donne $o(t)$ car $t|\ln t|\to0$. Dans le second produit, $\sin t/t$ tend vers $1$ et $B(t)$ tend vers $\pi\alpha/2$. C’est donc ce produit qui fixe la pente :
$$\boxed{\Phi_X(t)=1-\frac{\pi\alpha}{2}\,t+o(t)\qquad(t\to0^+).}$$

Comme $\Phi_X(0)=1$, le taux d’accroissement à droite tend vers $-\pi\alpha/2$. Pour un accroissement négatif, la parité conserve le numérateur et change le signe du dénominateur. La pente à gauche est donc $+\pi\alpha/2$. Elles ne coïncident pas : **$\Phi_X$ n’est pas dérivable en zéro**. Pour la suite, la version bilatérale du résultat est
$$\Phi_X(t)=1-\frac{\pi\alpha}{2}|t|+o(|t|)\qquad(t\to0).$$

## Convergence simple de la suite des fonctions caractéristiques des variables $M_n$

L’analyse locale est achevée. Il reste à traduire deux opérations sur les variables : prendre une somme de variables indépendantes, puis changer l’échelle de cette somme. Ces deux opérations ont des effets différents sur la fonction caractéristique.

### Q19
> [!INDICATION]
> Développer le cosinus d’une somme. Identifier séparément le rôle de l’indépendance et celui de la symétrie dans les espérances obtenues.

#### Solution

Par Q5, $X+Y$ est symétrique et sa fonction $\Phi_{X+Y}$ est bien définie. La formule d’addition du cosinus donne
$$
\Phi_{X+Y}(t)=\mathbb E\bigl(\cos(tX)\cos(tY)\bigr)
-\mathbb E\bigl(\sin(tX)\sin(tY)\bigr).
$$
Toutes les variables trigonométriques en jeu sont bornées. Comme $X$ et $Y$ sont indépendantes, chaque espérance de produit est le produit des espérances. Le premier produit est donc $\Phi_X(t)\Phi_Y(t)$. Dans le second, la fonction $x\mapsto\sin(tx)$ est impaire : Q4 montre que chaque facteur est nul. Finalement,
$$\boxed{\Phi_{X+Y}(t)=\Phi_X(t)\Phi_Y(t)\qquad(t\in\mathbb R).}$$

### Q20
> [!INDICATION]
> Commencer par la somme non normalisée afin d’utiliser Q19 par récurrence. Où l’hypothèse de même loi intervient-elle ?

> [!INDICATION]
> Une fois la somme traitée, revenir à la définition de $\Phi$ pour effectuer le changement d’échelle.

#### Solution

Notons $S_n=\sum_{k=1}^n X_k$. Au rang $1$, $S_1=X_1$ est symétrique. Si $S_n$ est symétrique, elle est, d’après l’indépendance admise dans l’énoncé, indépendante de la variable symétrique $X_{n+1}$. Par Q5, leur somme $S_{n+1}$ est encore symétrique. Par Q19, pour tout réel $s$,
$$\Phi_{S_{n+1}}(s)=\Phi_{S_n}(s)\Phi_{X_{n+1}}(s).$$
Les $X_k$ ont même loi, donc chaque nouveau facteur est $\Phi_{X_1}(s)$. La récurrence donne la symétrie de $S_n$ et l’identité
$$\Phi_{S_n}(s)=\bigl(\Phi_{X_1}(s)\bigr)^n.$$

L’application $x\mapsto x/n$ est impaire. D’après Q4, $M_n=S_n/n$ est donc symétrique. La définition permet alors de déplacer la division par $n$ dans l’argument :
$$
\begin{aligned}
\Phi_{M_n}(t)
&=\mathbb E\bigl(\cos((t/n)S_n)\bigr)\\
&=\Phi_{S_n}(t/n)\\
&=\bigl(\Phi_{X_1}(t/n)\bigr)^n.
\end{aligned}
$$

> [!METHODE]
> La somme indépendante produit la **puissance** ; la division de la variable par $n$ produit le **changement d’argument**. On ne divise pas la valeur de la fonction caractéristique par $n$.

### Q21
> [!INDICATION]
> Fixer $t$ avant de faire tendre $n$ vers l’infini. Comment utiliser le développement de Q18 lorsque $t$ est négatif ?

> [!INDICATION]
> Pour étudier une puissance de base proche de $1$, penser au logarithme et vérifier qu’il est défini pour les rangs considérés.

#### Solution

Posons $c=\pi\alpha/2$. Si $t=0$, toutes les fonctions valent $1$, ce qui donne la limite demandée. Pour $t\ne0$ fixé, l’argument $t/n$ tend vers zéro. La version bilatérale de Q18 donne
$$\Phi_{X_1}(t/n)=1-\frac{c|t|}{n}+o(1/n).$$
Ici, le reste est bien $o(1/n)$ car $|t|$ est une constante. La base tend vers $1$ et est donc strictement positive pour $n$ assez grand. Si l’on note $u_n=\Phi_{X_1}(t/n)-1$, on a $u_n=O(1/n)$. La formule $\ln(1+u_n)=u_n+O(u_n^2)$ donne alors
$$n\ln\bigl(\Phi_{X_1}(t/n)\bigr)=-c|t|+o(1).$$
Par continuité de l’exponentielle et par Q20,
$$\boxed{\lim_{n\to\infty}\Phi_{M_n}(t)=\exp\left(-\frac{\pi\alpha |t|}{2}\right).}$$
Le raisonnement s’applique à chaque $t$ fixé : c’est exactement la **convergence simple**.

### Q22
> [!INDICATION]
> Pour tester l’uniformité sur toute la droite, est-on obligé d’évaluer les deux fonctions au même point d’un rang au suivant ?

> [!INDICATION]
> Chercher un argument éloigné de zéro pour lequel le cosinus de cet argument multiplié par $M_n$ soit déterminé par le seul fait que $nM_n$ est entier.

#### Solution

Notons $G(t)=e^{-c|t|}$. Si la convergence était uniforme, alors pour **tout** choix de points $t_n$ l’écart $|\Phi_{M_n}(t_n)-G(t_n)|$ tendrait vers zéro, puisqu’il est majoré par le supremum de l’écart sur $\mathbb R$.

Prenons $t_n=2\pi n$. La variable $t_nM_n$ est $2\pi S_n$, multiple entier de $2\pi$ pour chaque issue. La valeur de la fonction caractéristique est donc exactement $1$ en ce point. En revanche, $G(t_n)=e^{-\pi^2\alpha n}$ tend vers zéro. Ainsi
$$|\Phi_{M_n}(t_n)-G(t_n)|\longrightarrow 1.$$
Cela exclut **la convergence uniforme sur $\mathbb R$**, sans contredire Q21 : les points choisis ne sont pas fixes.

**Complément : que se passe-t-il sur un segment ?** Près de zéro, Q18 et le développement du logarithme donnent
$$\ln\Phi_{X_1}(s)=-c|s|+|s|\varepsilon(s),$$
où $\varepsilon(s)\to0$ et où l’on peut poser $\varepsilon(0)=0$. Pour $T>0$ fixé et $n$ assez grand, il en résulte
$$\sup_{|t|\le T}\left|n\ln\Phi_{X_1}(t/n)+c|t|\right|\le T\sup_{|s|\le T/n}|\varepsilon(s)|.$$
Le majorant tend vers zéro. Les exposants restant dans un intervalle borné, l’exponentiation conserve ici la convergence uniforme. On obtient donc l’uniformité sur **chaque segment fixé** : c’est bien la possibilité de laisser $t_n$ s’éloigner à l’infini qui est décisive dans le contre-exemple.

## Bilan

- **Choisir la représentation adaptée aux données.** Pour étudier l’espérance de $|X|$, compter les seuils franchis évite de calculer chaque probabilité ponctuelle. Pour étudier $\Phi_X$, la sommation par parties de Q16 fait réapparaître ces mêmes queues.
- **Justifier les limites au bord.** En Q9, c’est le contrôle du reste intégral qui autorise le passage à $|z|=1$. En Q17, seule la série des écarts $R_n-\alpha/n$ est normalement convergente jusqu’en $t=0$ ; le terme en $\alpha/n$ doit être traité à part.
- **Identifier le terme qui survit.** Dans Q18, le logarithme est multiplié par $1-\cos t$ et ne contribue pas à l’ordre un. C’est la limite de la série des sinus qui fixe le coefficient $\pi\alpha/2$.
- **Séparer les quantificateurs.** Le développement en zéro s’applique à $t/n$ pour chaque $t$ fixé. Pour réfuter l’uniformité, le choix $t_n=2\pi n$ exploite au contraire l’arithmétique de $S_n$.

L’interprétation en termes de convergence en loi vers une loi de Cauchy est annoncée par l’énoncé. La démonstration demandée s’arrête à la convergence des fonctions caractéristiques.
