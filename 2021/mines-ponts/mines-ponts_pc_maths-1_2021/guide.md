# Mines-Ponts PC — Maths 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/63938170cc985217a7596d463538ec9df03cc5b6#diff-d688328733c4f4b34e90da4a5034d40060f7f4f0c885a96848105248259b0089) |

## Présentation du sujet

**Variables aléatoires entières symétriques à forte dispersion.** Que peut-on dire d’une moyenne empirique lorsque les grandes valeurs sont assez fréquentes pour que l’espérance n’existe pas ? Le sujet propose de suivre, pour chaque réel $t$, l’espérance du cosinus de $t$ fois cette moyenne.

Les variables $X_k$ sont entières, mutuellement indépendantes, symétriques et de même loi. On note $S_n=X_1+\cdots+X_n$ et $M_n=S_n/n$.

Notons $R_n=\mathbb P(|X_k|\ge n)$. Cette probabilité est la même pour tout $k$. La condition de dispersion $(\mathcal D_\alpha)$ s’écrit, avec $\alpha>0$,

$$
R_n=\frac{\alpha}{n}+O\left(\frac{1}{n^2}\right).
$$

Les **22 questions** se répartissent en cinq parties. Les trois premières sont indépendantes.

- **Q1 à Q2.** La définition de l’espérance finie donne un critère pour les variables bornées.
- **Q3 à Q5.** On étudie les moments et la conservation de la symétrie par certaines opérations.
- **Q6 à Q13.** Une formule de Taylor et une intégrale à paramètre permettent de sommer deux séries trigonométriques.
- **Q14 à Q18.** On relie la fonction caractéristique aux probabilités de dépassement. La difficulté principale consiste à isoler la part de la série qui gouverne le comportement en zéro.
- **Q19 à Q22.** On utilise l’indépendance pour passer des variables individuelles à leur moyenne, puis on distingue convergence simple et convergence uniforme.

**Gestion des trois heures, sans calculatrice.** On peut réserver 25 minutes aux Q1 à Q5, une heure aux Q6 à Q13, 55 minutes aux Q14 à Q18 et 30 minutes aux Q19 à Q22. Il reste dix minutes pour contrôler les signes et les indices. Les Q14 et Q15 sont accessibles même si le calcul de Q13 a résisté. En cas de blocage sur Q17, les Q19 et Q20 se traitent avec les seules propriétés de symétrie et d’indépendance.

## Questions de cours

**Rappel de cours.** Pour une variable discrète $X$, on note $p_X(x)=\mathbb P(X=x)$. Les masses sont positives ou nulles et leur somme vaut $1$. Une famille de réels est sommable lorsque la somme de leurs valeurs absolues est finie. Cette condition permet de sommer dans n’importe quel ordre.

### Q1

> [!INDICATION]
> Écrire le critère de sommabilité en utilisant les masses de $X$. Repérer ensuite quelles valeurs de $X$ donnent la même valeur de $|X|$.

#### Solution

Dire que $X$ est d’espérance finie signifie que la famille des $x\,p_X(x)$, indexée par les valeurs de $X$, est sommable. Comme les masses sont positives ou nulles, le critère est

$$
\sum_{x\in X(\Omega)} |x|\,p_X(x)<+\infty.
$$

Dans ce cas, l’espérance est donnée par

$$
\mathbb E(X)=\sum_{x\in X(\Omega)}x\,p_X(x).
$$

Pour $y>0$, les événements $\{X=y\}$ et $\{X=-y\}$ sont disjoints. Leur réunion est l’événement $\{|X|=y\}$, d’où

$$
p_{|X|}(y)=p_X(y)+p_X(-y).
$$

En zéro, la masse reste $p_X(0)$. En regroupant les termes de même valeur absolue dans une somme à termes positifs ou nuls, on obtient

$$
\sum_{x\in X(\Omega)} |x|\,p_X(x)
=\sum_{y\in |X|(\Omega)} y\,p_{|X|}(y).
$$

Ce regroupement vaut aussi si les sommes sont infinies. Le membre de droite donne précisément le critère de sommabilité pour $|X|$. Donc **$X$ est d’espérance finie si et seulement si $|X|$ l’est**.

> [!PIEGE]
> Pour une loi symétrique, les contributions de $x$ et $-x$ peuvent se compenser dans chaque somme partielle symétrique. Cela ne prouve pas la sommabilité de la famille. La Q3 en donnera une illustration.

### Q2

> [!INDICATION]
> Que vaut la probabilité d’une valeur située en dehors de l’intervalle $[-M,M]$ ? Chercher ensuite un majorant sommable dans le critère de Q1.

#### Solution

Pour $|x|>M$, l’événement $\{X=x\}$ est inclus dans $\{|X|>M\}$, de probabilité nulle par hypothèse. Ainsi $p_X(x)=0$ pour chacune de ces valeurs.

Pour les autres valeurs, on majore $|x|$ par $M$. On obtient donc

$$
\begin{aligned}
\sum_{x\in X(\Omega)} |x|\,p_X(x)
&\le M\sum_{x\in X(\Omega)}p_X(x)\\
&=M.
\end{aligned}
$$

Cette borne finie assure que **$X$ est d’espérance finie**. La condition de l’énoncé, qui est une borne presque sûre, suffit.

## Généralités sur les variables aléatoires

La condition de dispersion porte sur des événements de la forme $\{|X|\ge k\}$. La Q3 les fait apparaître dans une espérance. Les Q4 et Q5 étudient comment la symétrie d’une loi se transmet à l’image d’une variable ou à une somme.

### Q3

> [!INDICATION]
> Pour une valeur entière positive ou nulle, compter combien de seuils parmi $1,\ldots,N$ elle atteint ou dépasse.

> [!INDICATION]
> Traduire ce décompte avec des indicatrices, prendre l’espérance, puis examiner si les sommes obtenues peuvent rester bornées quand $N$ augmente.

#### Solution

Posons $Y=|X|$. Pour chaque entier $k\ge 1$, notons $A_k=\{Y\ge k\}$ et $R_k=\mathbb P(A_k)$.

Si, par exemple, $Y$ vaut $3$, les trois premiers seuils sont atteints. En arrêtant le décompte au seuil $N$, on compte exactement $\min(Y,N)$ seuils. D’où l’égalité de variables aléatoires

$$
\min(Y,N)=\sum_{k=1}^{N}\mathbf 1_{A_k}.
$$

**Rappel de cours.** L’espérance de l’indicatrice d’un événement est sa probabilité. La linéarité de l’espérance pour une somme finie de variables bornées ne demande aucune indépendance.

Il vient donc

$$
\mathbb E\bigl(\min(Y,N)\bigr)=\sum_{k=1}^{N}R_k.
$$

Par $(\mathcal D_\alpha)$, la suite $kR_k$ tend vers $\alpha>0$. À partir d’un certain rang, on a donc $R_k\ge \alpha/(2k)$. La série harmonique diverge, si bien que les espérances des variables tronquées tendent vers $+\infty$.

Si $Y$ était d’espérance finie, la croissance de l’espérance les majorerait toutes par $\mathbb E(Y)$. Cette contradiction et Q1 montrent que **$X$ n’est pas d’espérance finie**.

Enfin, tout entier naturel $m$ vérifie $m^2\ge m$. On a ainsi $X^2\ge |X|$, et **$X^2$ n’est pas non plus d’espérance finie**.

> [!METHODE]
> Pour prouver qu’une espérance absolue est infinie, on peut chercher des variables bornées, majorées par $|X|$, dont les espérances sont arbitrairement grandes. Toutes les opérations de calcul portent alors sur des espérances finies.

### Q4

> [!INDICATION]
> Appliquer à $X$ et à $-X$ la même fonction. Repérer à quel moment du raisonnement l’hypothèse d’espérance finie devient nécessaire.

#### Solution

La symétrie signifie que $X$ et $-X$ ont même loi. D’après le principe de transfert admis dans l’énoncé, leurs images $f(X)$ et $f(-X)$ ont même loi. Comme $f$ est impaire,

$$
f(-X)=-f(X).
$$

Ainsi **$f(X)$ est symétrique**, sans aucune hypothèse de sommabilité.

Supposons maintenant $f(X)$ d’espérance finie. Deux variables de même loi ont alors la même espérance, et la linéarité donne

$$
\begin{aligned}
\mathbb E(f(X))&=\mathbb E(-f(X))\\
&=-\mathbb E(f(X)).
\end{aligned}
$$

Le seul réel égal à son opposé est zéro, donc

$$
\boxed{\mathbb E(f(X))=0}.
$$

### Q5

> [!INDICATION]
> Écrire la probabilité de chaque valeur du couple $(-X,-Y)$. Utiliser l’indépendance avant d’exploiter les deux symétries.

> [!INDICATION]
> Une fois les lois des couples comparées, choisir une application de deux variables à laquelle appliquer le principe de transfert.

#### Solution

Notons $p_{U,V}(x,y)=\mathbb P(U=x,V=y)$. Changer les deux signes dans le couple revient à changer les deux signes dans la valeur cherchée. Pour tous réels $x,y$, on a donc

$$
\begin{aligned}
p_{-X,-Y}(x,y)&=p_{X,Y}(-x,-y)\\
&=p_X(-x)\,p_Y(-y)\\
&=p_X(x)\,p_Y(y)\\
&=p_{X,Y}(x,y).
\end{aligned}
$$

L’indépendance permet de factoriser les masses du couple, puis de les reconstituer à la dernière ligne. La symétrie de chaque loi permet de changer les signes entre ces deux étapes.

Les deux couples discrets ont ainsi même loi. L’application $(x,y)\mapsto x+y$ leur associe respectivement $-(X+Y)$ et $X+Y$. Ces deux variables ont même loi, donc **$X+Y$ est symétrique**.

## Deux sommes de séries

Les Q6 à Q9 construisent une série complexe dont on contrôle le reste jusqu’au bord du disque unité. Les Q10 à Q13 en calculent la somme sur ce bord grâce à une intégrale dépendant d’un paramètre réel.

On fixe $z\in\mathbb C$ tel que $|z|\le 1$ et $z\ne 1$. On note $L_z$ la fonction $L$ du sujet pour garder la trace du paramètre.

### Q6

> [!INDICATION]
> Examiner d’abord les conséquences de l’annulation du dénominateur sur le module de $uz$. Écrire ensuite les deux premières dérivées de la primitive.

#### Solution

Supposons que $uz=1$ pour un réel $u\in[0,1]$. Alors $u|z|=1$. Les deux facteurs sont compris entre zéro et un, donc chacun vaut un. En reportant $u=1$ dans l’égalité initiale, on obtient $z=1$, ce qui est exclu.

La fonction $u\mapsto z/(1-uz)$ est donc de classe $\mathcal C^\infty$ sur $[0,1]$. Sa primitive nulle en zéro

$$
L_z(t)=\int_0^t\frac{z}{1-uz}\,\mathrm du
$$

est **bien définie et de classe $\mathcal C^\infty$** sur ce segment. Le théorème fondamental de l’analyse puis la dérivation du quotient donnent successivement

$$
\begin{aligned}
L_z'(t)&=\frac{z}{1-tz},\\
L_z''(t)&=\frac{z^2}{(1-tz)^2}.
\end{aligned}
$$

Pour chaque entier $n\ge 1$, la règle de dérivation d’une puissance donne

$$
\frac{\mathrm d}{\mathrm dt}(1-tz)^{-n}=nz(1-tz)^{-n-1}.
$$

Le facteur $n$ fait passer de $(n-1)!$ à $n!$. Le facteur $z$ augmente d’une unité la puissance du numérateur. Par récurrence à partir de $n=1$,

$$
\boxed{L_z^{(n)}(t)=\frac{(n-1)!\,z^n}{(1-tz)^n}}.
$$

### Q7

> [!INDICATION]
> L’inégalité triangulaire donne la comparaison large. Pour obtenir l’inégalité stricte, chercher où la partie réelle de $z$ peut atteindre son maximum dans le disque unité fermé.

#### Solution

L’inégalité triangulaire appliquée à $1=(1-tz)+tz$ entraîne, pour $t\in]0,1]$,

$$
\begin{aligned}
|1-tz|&\ge 1-t|z|\\
&\ge 1-t.
\end{aligned}
$$

Dans le disque unité fermé, un point de partie réelle égale à $1$ a nécessairement une partie imaginaire nulle. Comme $z\ne 1$, on a $\operatorname{Re}z<1$. Le module d’un complexe majore sa partie réelle, d’où

$$
\begin{aligned}
|1-tz|&\ge \operatorname{Re}(1-tz)\\
&=1-t\operatorname{Re}z\\
&>1-t.
\end{aligned}
$$

On a bien **l’inégalité stricte pour tout $t\in]0,1]$**, y compris lorsque $|z|=1$.

### Q8

> [!INDICATION]
> Étudier la limite de la puissance à $t$ fixé. Le point $t=0$ mérite un examen séparé.

> [!INDICATION]
> Dans le module du second intégrande, extraire la puissance qui intervient dans la première intégrale. Chercher une borne du facteur restant qui ne dépende ni de $t$ ni de $n$.

#### Solution

Notons $q(t)=\left|(1-t)/(1-tz)\right|$. Pour tout $t\in]0,1]$, la Q7 donne $q(t)<1$, donc $q(t)^n\to 0$. En zéro, on a $q(0)=1$.

**Rappel de cours.** Le théorème de convergence dominée autorise le passage à la limite sous l’intégrale lorsqu’il y a convergence simple et qu’une même fonction intégrable majore en module tous les termes, sous les hypothèses usuelles de continuité par morceaux.

Appliquons-le sur $]0,1]$, ce qui ne change pas les intégrales. Les fonctions $q^n$ y sont continues, leur limite est nulle et la constante $1$ les domine. En notant

$$
I_n=\int_0^1\left|\frac{1-t}{1-tz}\right|^n\,\mathrm dt,
$$

on obtient donc $\boxed{I_n\longrightarrow 0}$.

Pour la seconde intégrale, le dénominateur comporte une puissance supplémentaire. D’après Q6, la fonction continue $t\mapsto |1-tz|$ est strictement positive sur le segment $[0,1]$. Elle y atteint un minimum $m_z>0$. Comme $|z|\le 1$, on obtient

$$
\begin{aligned}
\left|\frac{z^{n+1}(1-t)^n}{(1-tz)^{n+1}}\right|
&=\frac{|z|^{n+1}}{|1-tz|}\,q(t)^n\\
&\le \frac{q(t)^n}{m_z}.
\end{aligned}
$$

En notant $J_n$ la seconde intégrale, l’inégalité triangulaire donne $|J_n|\le I_n/m_z$. Finalement,

$$
\boxed{\lim_{n\to\infty}\int_0^1\frac{z^{n+1}(1-t)^n}{(1-tz)^{n+1}}\,\mathrm dt=0}.
$$

> [!PIEGE]
> L’égalité $q(0)=1$ empêche de majorer $q$ sur tout le segment par une constante strictement inférieure à $1$. La convergence dominée utilise seulement la borne $1$ et la convergence simple sur $]0,1]$.

### Q9

> [!INDICATION]
> Choisir la forme de la formule de Taylor qui fait apparaître une intégrale contenant la dérivée d’ordre $n+1$. Comparer son noyau avec celui de $J_n$.

#### Solution

Puisque $L_z$ est de classe $\mathcal C^{n+1}$ sur $[0,1]$, on peut appliquer la formule de Taylor avec reste intégral entre les deux extrémités du segment, au besoin aux parties réelle et imaginaire séparément. Comme $L_z(0)=0$, elle s’écrit

$$
L_z(1)=\sum_{k=1}^{n}\frac{L_z^{(k)}(0)}{k!}
+\int_0^1\frac{(1-t)^n}{n!}L_z^{(n+1)}(t)\,\mathrm dt.
$$

La formule de Q6 donne pour $k\ge 1$

$$
\begin{aligned}
\frac{L_z^{(k)}(0)}{k!}&=\frac{(k-1)!}{k!}z^k\\
&=\frac{z^k}{k}.
\end{aligned}
$$

Dans le reste, le facteur $n!$ de la dérivée d’ordre $n+1$ se simplifie aussi. On retrouve exactement la seconde intégrale de Q8, donc

$$
L_z(1)=\sum_{k=1}^{n}\frac{z^k}{k}+J_n.
$$

Comme $J_n\to 0$, les sommes partielles ont une limite et

$$
\boxed{L_z(1)=\sum_{n=1}^{+\infty}\frac{z^n}{n}}.
$$

> [!METHODE]
> La formule de Taylor à ordre fini fournit ici une estimation de l’erreur jusque sur le cercle $|z|=1$, pour $z\ne 1$. Sur ce cercle, la série des modules est la série harmonique. Le contrôle du reste justifie la convergence dont on aura besoin en Q13.

### Q10

> [!INDICATION]
> Chercher d’abord les zéros éventuels de $\gamma$ sur le rectangle. Quel théorème permet de passer d’une positivité en chaque point à un minorant strictement positif commun ?

#### Solution

En écrivant $e^{it}=\cos t+i\sin t$, on obtient

$$
\gamma(t,u)=\sqrt{(1+u\cos t)^2+u^2\sin^2 t}.
$$

Les opérations sous la racine sont continues et la racine carrée est continue sur $[0,+\infty[$. Ainsi **$\gamma$ est continue sur $\mathbb R^2$**.

Fixons $a\in]0,\pi[$ et considérons le rectangle $K_a=[-a,a]\times[0,1]$.

Si $\gamma$ s’y annulait, on aurait $ue^{it}=-1$. En prenant les modules, on obtiendrait $u=1$. Il faudrait alors que $t$ soit un multiple impair de $\pi$, ce qui est impossible dans $[-a,a]$.

**Rappel de cours.** Une fonction réelle continue sur une partie non vide, fermée et bornée de $\mathbb R^2$ y atteint ses bornes. Ici, $\gamma$ prend donc sa valeur minimale $m_a$ en un point de $K_a$. Ce minimum est strictement positif et, sur $K_a$,

$$
\boxed{|1+ue^{it}|\ge m_a}.
$$

### Q11

> [!INDICATION]
> Pour dériver sous le signe intégral, calculer la dérivée partielle en gardant $u$ fixe. Utiliser Q10 pour la majorer sur un intervalle de paramètres suffisamment petit autour du point étudié.

#### Solution

Posons $g(t,u)=e^{it}/(1+ue^{it})$. Sur $K_a$, le dénominateur ne s’annule pas. La fonction $g$ y est continue, de même que sa dérivée partielle

$$
\begin{aligned}
\partial_t g(t,u)
&=\frac{i e^{it}(1+ue^{it})-iue^{2it}}{(1+ue^{it})^2}\\
&=\frac{i e^{it}}{(1+ue^{it})^2}.
\end{aligned}
$$

Par Q10 et puisque l’exponentielle est de module $1$,

$$
\begin{aligned}
|g(t,u)|&\le \frac{1}{m_a},\\
|\partial_t g(t,u)|&\le \frac{1}{m_a^2}.
\end{aligned}
$$

Ces majorants sont constants sur $K_a$, donc intégrables en $u$ et indépendants de $t$. Le théorème de dérivation des intégrales à paramètre s’applique à

$$
F(t)=\int_0^1g(t,u)\,\mathrm du.
$$

Ainsi $F$ est de classe $\mathcal C^1$ sur $]-a,a[$ et

$$
\boxed{F'(t)=\int_0^1\frac{i e^{it}}{(1+ue^{it})^2}\,\mathrm du}.
$$

Chaque point de $]-\pi,\pi[$ appartient à un tel intervalle. Ainsi **$F$ est de classe $\mathcal C^1$ sur $]-\pi,\pi[$** et la formule y est valable partout.

> [!METHODE]
> Pour établir la régularité sur un intervalle ouvert, il suffit de travailler au voisinage de chaque point. En prenant $u=1$ et en faisant tendre $t$ vers $\pi$, on voit pourquoi il serait vain de chercher un même minorant strictement positif sur tout l’intervalle.

### Q12

> [!INDICATION]
> Dans l’intégrale de Q11, reconnaître une dérivée par rapport à $u$. Une fois les bornes évaluées, factoriser le dénominateur par une exponentielle d’angle moitié.

> [!INDICATION]
> Pour retrouver $F$, examiner le signe du cosinus de l’angle moitié et calculer la valeur de l’intégrale initiale en zéro.

#### Solution

À $t$ fixé, une primitive en $u$ de l’intégrande de Q11 est $-i/(1+ue^{it})$. Ainsi

$$
\begin{aligned}
F'(t)&=\left[\frac{-i}{1+ue^{it}}\right]_0^1\\
&=i-\frac{i}{1+e^{it}}\\
&=\frac{i e^{it}}{1+e^{it}}\\
&=\frac{i e^{it/2}}{e^{-it/2}+e^{it/2}}\\
&=\frac{i\cos(t/2)-\sin(t/2)}{2\cos(t/2)}.
\end{aligned}
$$

On en déduit

$$
\boxed{F'(t)=-\frac12\tan(t/2)+\frac i2}.
$$

Pour $|t|<\pi$, le cosinus de $t/2$ est strictement positif. La dérivée de $\ln(\cos(t/2))$ vaut $-\tfrac12\tan(t/2)$. En intégrant entre zéro et $t$, on trouve

$$
F(t)-F(0)=\ln(\cos(t/2))+\frac{it}{2}.
$$

L’intégrale initiale donne

$$
\begin{aligned}
F(0)&=\int_0^1\frac{\mathrm du}{1+u}\\
&=\ln 2.
\end{aligned}
$$

Sur tout l’intervalle $]-\pi,\pi[$, on a donc

$$
\boxed{F(t)=\ln\bigl(2\cos(t/2)\bigr)+\frac{it}{2}}.
$$

### Q13

> [!INDICATION]
> Réunir les deux séries en une seule série complexe et identifier la valeur de $z$ à choisir dans Q9.

> [!INDICATION]
> Les dénominateurs dans $L_z(1)$ et $F(t)$ ont des signes différents. Décaler l’angle d’un demi-tour en veillant à rester dans le domaine de $F$.

#### Solution

Pour $\theta\in]0,2\pi[$, le complexe $z=e^{i\theta}$ est de module un et diffère de $1$. La Q9 donne donc la convergence de la série complexe et

$$
\sum_{n=1}^{+\infty}\frac{e^{in\theta}}{n}
=\int_0^1\frac{e^{i\theta}}{1-ue^{i\theta}}\,\mathrm du.
$$

Prenons $t=\theta-\pi$. Alors $t\in]-\pi,\pi[$ et $e^{i\theta}=-e^{it}$. Le changement de signe au numérateur donne un facteur global $-1$. D’après Q12,

$$
\begin{aligned}
L_z(1)&=-F(t)\\
&=-\ln\bigl(2\cos(t/2)\bigr)-\frac{it}{2}\\
&=-\ln\bigl(2\sin(\theta/2)\bigr)+i\frac{\pi-\theta}{2}.
\end{aligned}
$$

En prenant les parties réelle et imaginaire des sommes partielles puis en passant à la limite, on obtient

$$
\boxed{\sum_{n=1}^{+\infty}\frac{\cos(n\theta)}{n}=-\ln\bigl(2\sin(\theta/2)\bigr)}
$$

et

$$
\boxed{\sum_{n=1}^{+\infty}\frac{\sin(n\theta)}{n}=\frac{\pi-\theta}{2}}.
$$

> [!PIEGE]
> Le domaine de validité de la seconde formule sera crucial en Q17. En $\theta=0$, tous les sinus sont nuls, tandis que la limite à droite de la somme vaut $\pi/2$. On ne peut donc pas passer à la limite terme à terme en zéro.

## Fonction caractéristique d’une variable aléatoire symétrique

On étudie $\Phi_X(t)=\mathbb E(\cos(tX))$. Les deux premières questions valent pour toute variable symétrique du sujet. Les hypothèses d’intégralité et de dispersion interviennent à partir de Q16.

### Q14

> [!INDICATION]
> Fixer $t$ et chercher une borne presque sûre indépendante des valeurs de $X$. Pour la parité, examiner l’effet du remplacement de $t$ par $-t$ dans le cosinus.

#### Solution

La variable $\cos(tX)$ est comprise entre $-1$ et $1$. La Q2 assure l’existence de son espérance pour tout réel $t$. Ainsi **$\Phi_X$ est bien définie**, même si $X$ n’a pas d’espérance finie.

L’égalité $\cos(-tX)=\cos(tX)$ donne $\Phi_X(-t)=\Phi_X(t)$. La fonction est donc **paire**. Enfin,

$$
\begin{aligned}
|\Phi_X(t)|&\le \mathbb E\bigl(|\cos(tX)|\bigr)\\
&\le 1.
\end{aligned}
$$

On retiendra aussi $\Phi_X(0)=1$, car le cosinus vaut alors constamment $1$.

### Q15

> [!INDICATION]
> Écrire l’espérance sous forme d’une somme grâce au transfert. Chercher une majoration de chaque terme qui ne dépende pas du paramètre $t$.

#### Solution

**Rappel de cours.** Le théorème du transfert permet de calculer l’espérance d’une fonction de $X$ directement avec les masses de $X$. Ici, l’existence de cette espérance a été établie en Q14, donc

$$
\Phi_X(t)=\sum_{x\in X(\Omega)}p_X(x)\cos(tx).
$$

Chaque terme est continu en $t$. De plus, pour chaque valeur $x$,

$$
\sup_{t\in\mathbb R}|p_X(x)\cos(tx)|\le p_X(x).
$$

La somme des majorants vaut $1$. Si l’ensemble des valeurs est infini, on l’énumère et la série obtenue converge normalement, donc uniformément sur $\mathbb R$. Sa somme est continue. Si l’ensemble est fini, c’est directement une somme finie de fonctions continues. Dans les deux cas, **$\Phi_X$ est continue sur $\mathbb R$**.

> [!PIEGE]
> Dériver les termes de cette série ferait apparaître le facteur $x$. Le majorant naturel deviendrait $|x|p_X(x)$, dont la somme diverge pour les variables de Q3. Le comportement en zéro demande une étude distincte.

### Q16

> [!INDICATION]
> Le cosinus permet de travailler avec $|X|$. Comment exprimer la probabilité d’une valeur entière exacte à l’aide de deux probabilités de dépassement ?

> [!INDICATION]
> Arrêter la première somme à l’indice $N$. Décaler l’indice dans les termes en $R_{n+1}$ et isoler les deux termes qui ne se regroupent pas.

#### Solution

On suppose $X$ entière et vérifiant $(\mathcal D_\alpha)$. On fixe $t\in]0,2\pi[$ et l’on pose $R_n=\mathbb P(|X|\ge n)$.

**Passage aux masses de $|X|$.** Les seules valeurs possibles sont des entiers naturels. L’événement $\{|X|\ge n\}$ est donc la réunion disjointe de $\{|X|=n\}$ et de $\{|X|\ge n+1\}$. Il vient

$$
p_{|X|}(n)=R_n-R_{n+1}.
$$

Or $\cos(tX)=\cos(t|X|)$. Le transfert appliqué à $|X|$ donne donc

$$
\boxed{\Phi_X(t)=\sum_{n=0}^{+\infty}(R_n-R_{n+1})\cos(nt)}.
$$

Cette série converge absolument puisque le module du terme général est majoré par $p_{|X|}(n)$.

**Décalage d’indice.** Écrivons $c_n=\cos(nt)$ et notons $T_N$ la somme partielle jusqu’au rang $N$. Dans la seconde somme, le nouvel indice vaut l’ancien augmenté de $1$. Ainsi

$$
\begin{aligned}
T_N&=\sum_{n=0}^N R_n c_n-\sum_{n=1}^{N+1}R_n c_{n-1}\\
&=R_0c_0+\sum_{n=1}^{N}R_n(c_n-c_{n-1})-R_{N+1}c_N.
\end{aligned}
$$

Le terme initial vaut $1$ car $|X|$ est positive ou nulle et $c_0=1$. Le terme final tend vers zéro puisque $|c_N|\le 1$ et $R_{N+1}\to 0$. Comme $T_N\to\Phi_X(t)$, on a prouvé à la fois la convergence de la nouvelle série et la formule

$$
\boxed{\Phi_X(t)=1+\sum_{n=1}^{+\infty}R_n\bigl[\cos(nt)-\cos((n-1)t)\bigr]}.
$$

**Convergence des séries séparées.** Pour $n\ge 1$, posons $r_n=R_n-\alpha/n$. La série $\sum r_ne^{int}$ converge absolument, car $r_n=O(1/n^2)$.

Par Q13, la série $\sum e^{int}/n$ converge pour le $t$ fixé. On en déduit la convergence de $\sum R_ne^{int}$, donc celle de ses parties réelle et imaginaire.

> [!METHODE]
> Dans un décalage d’indice, garder les deux bornes jusqu’à la dernière ligne. Ici le terme initial explique la constante de la formule, tandis que le terme final demande une estimation.

### Q17

> [!INDICATION]
> Reprendre la décomposition de $R_n$ utilisée à la fin de Q16. Pour la série formée avec le reste, chercher un majorant sommable valable jusque sur un voisinage de zéro.

> [!INDICATION]
> Examiner la nature réelle ou complexe de la somme de cette série en zéro. Puis traiter séparément les deux formules de Q13, en comparant $2\sin(t/2)$ à $t$.

#### Solution

**Continuité de la somme des restes.** Pour $r_n=R_n-\alpha/n$, la dispersion donne $r_n=O(1/n^2)$. Sur toute la droite réelle, on a $|r_ne^{int}|=|r_n|$. Comme $\sum |r_n|$ converge, la série de fonctions continues

$$
H(t)=\sum_{n=1}^{+\infty}r_ne^{int}
$$

converge normalement sur $\mathbb R$. Sa somme est donc continue, en particulier en zéro. Posons

$$
C=\sum_{n=1}^{+\infty}\left(R_n-\frac{\alpha}{n}\right).
$$

Chaque $r_n$ est réel et $e^{in\cdot 0}=1$. Ainsi $C$ est réel et coïncide avec $H(0)$, d’où

$$
\boxed{\sum_{n=1}^{+\infty}\left(R_n-\frac{\alpha}{n}\right)e^{int}
\xrightarrow[t\to0^+]{}C}.
$$

**Contribution des deux séries de Q13.** Pour $t\in]0,2\pi[$, posons

$$
\begin{aligned}
A(t)&=\sum_{n=1}^{+\infty}R_n\cos(nt),\\
B(t)&=\sum_{n=1}^{+\infty}R_n\sin(nt).
\end{aligned}
$$

En séparant la contribution de $\alpha/n$ de celle de $r_n$, il vient

$$
\begin{aligned}
A(t)&=-\alpha\ln\bigl(2\sin(t/2)\bigr)+\operatorname{Re}H(t),\\
B(t)&=\alpha\,\frac{\pi-t}{2}+\operatorname{Im}H(t).
\end{aligned}
$$

Pour préciser l’effet du logarithme, écrivons

$$
\ln\bigl(2\sin(t/2)\bigr)-\ln t
=\ln\left(\frac{\sin(t/2)}{t/2}\right).
$$

Lorsque $t\to 0^+$, le quotient tend vers $1$, donc la différence tend vers zéro. Comme $\operatorname{Re}H(t)\to C$, on obtient

$$
A(t)=-\alpha\ln t+C+o(1).
$$

En particulier, puisque $|\ln t|\to+\infty$,

$$
\boxed{\sum_{n=1}^{+\infty}R_n\cos(nt)=O(\ln t)}.
$$

Pour les sinus, le fait que $C$ soit réel donne $\operatorname{Im}H(t)\to 0$. Il vient donc

$$
\boxed{\sum_{n=1}^{+\infty}R_n\sin(nt)=\frac{\pi\alpha}{2}+o(1)}.
$$

> [!PIEGE]
> Dans la série de terme $R_n\sin(nt)$, chaque terme tend vers zéro. Pourtant la somme a une limite à droite strictement positive. La majoration sommable concerne les $r_n$, et la contribution des $\alpha/n$ est calculée à $t$ strictement positif avant de passer à la limite.

### Q18

> [!INDICATION]
> Développer $\cos(nt-t)$, puis regrouper les facteurs qui ne dépendent pas de $n$. Comparer l’ordre de chacun des deux termes obtenus à celui de $t$.

> [!INDICATION]
> Pour traiter la dérivabilité, comparer les taux d’accroissement en deux points opposés à l’aide de la parité.

#### Solution

La formule du cosinus d’une différence donne

$$
\cos(nt)-\cos((n-1)t)
=(1-\cos t)\cos(nt)-\sin t\sin(nt).
$$

Les deux séries de Q17 convergent séparément pour $0<t<2\pi$. On peut donc écrire la formule de Q16 sous la forme

$$
\Phi_X(t)-1=(1-\cos t)A(t)-\sin(t)B(t).
$$

Quand $t\to 0^+$, le facteur $1-\cos t$ est équivalent à $t^2/2$. La croissance comparée $t|\ln t|\to 0$ entraîne

$$
\begin{aligned}
(1-\cos t)A(t)&=O(t^2|\ln t|)\\
&=o(t).
\end{aligned}
$$

La somme $B(t)$ a une limite finie et $\sin t\sim t$. Ainsi

$$
\sin(t)B(t)=\frac{\pi\alpha}{2}\,t+o(t).
$$

En tenant compte du signe devant $B(t)$, on obtient le développement à droite

$$
\boxed{\Phi_X(t)=1-\frac{\pi\alpha}{2}\,t+o(t)}.
$$

Puisque $\Phi_X(0)=1$, la dérivée à droite vaut $-\pi\alpha/2$. Pour $h>0$, la parité donne

$$
\frac{\Phi_X(-h)-\Phi_X(0)}{-h}
=-\frac{\Phi_X(h)-\Phi_X(0)}{h}.
$$

La dérivée à gauche vaut donc $\pi\alpha/2$. Les deux valeurs sont distinctes car $\alpha>0$. **La fonction $\Phi_X$ n’est pas dérivable en zéro.**

> [!METHODE]
> La somme des cosinus pondérés tend vers $+\infty$ lorsque $t$ tend vers zéro à droite. Son facteur s’annule à l’ordre deux. Pour déterminer la pente, il faut comparer les produits complets.

## Convergence simple de la suite des fonctions caractéristiques des variables $M_n$

On revient aux variables $X_k$ de l’énoncé. L’objectif est de relier une moyenne de $n$ variables à la fonction caractéristique d’une seule, évaluée en un point proche de zéro.

### Q19

> [!INDICATION]
> Développer le cosinus de la somme. Pour chaque produit, distinguer ce que permet l’indépendance et ce qu’apporte la symétrie.

#### Solution

D’après Q5, $X+Y$ est symétrique. On calcule pour tout réel $t$

$$
\Phi_{X+Y}(t)
=\mathbb E\bigl(\cos(tX)\cos(tY)-\sin(tX)\sin(tY)\bigr).
$$

**Rappel de cours.** Deux fonctions de variables indépendantes, chacune appliquée à une seule de ces variables, sont indépendantes. Pour deux variables indépendantes d’espérance finie, l’espérance du produit existe et vaut le produit des espérances.

Les sinus et les cosinus sont bornés, donc les conditions d’intégrabilité sont remplies, quelle que soit la loi de $X$ ou de $Y$. En appliquant le rappel à chacun des deux produits, on obtient

$$
\Phi_{X+Y}(t)
=\Phi_X(t)\Phi_Y(t)-\mathbb E(\sin(tX))\,\mathbb E(\sin(tY)).
$$

La fonction $x\mapsto\sin(tx)$ est impaire. Comme $X$ et $Y$ sont symétriques, Q4 annule les deux espérances de sinus. Il reste

$$
\boxed{\Phi_{X+Y}(t)=\Phi_X(t)\Phi_Y(t)}.
$$

### Q20

> [!INDICATION]
> Commencer par la somme $S_n$. Construire une récurrence qui conserve à la fois une propriété de sa loi et une formule pour sa fonction caractéristique.

> [!INDICATION]
> Revenir à la moyenne en écrivant l’argument du cosinus de deux façons. Quelle fonction impaire permet de passer de la somme à la moyenne ?

#### Solution

Vérifions simultanément que $S_n$ est symétrique et que, pour tout réel $t$,

$$
\Phi_{S_n}(t)=\bigl(\Phi_{X_1}(t)\bigr)^n.
$$

La propriété est vraie au rang $1$, car $S_1=X_1$. Supposons-la vraie au rang $n$. La variable $S_n$ est alors symétrique, de même que $X_{n+1}$. L’énoncé admet l’indépendance de ces deux variables.

D’après Q5, $S_{n+1}=S_n+X_{n+1}$ est symétrique. D’après Q19, l’hypothèse de récurrence et l’égalité des lois des $X_k$,

$$
\begin{aligned}
\Phi_{S_{n+1}}(t)&=\Phi_{S_n}(t)\Phi_{X_{n+1}}(t)\\
&=\bigl(\Phi_{X_1}(t)\bigr)^n\Phi_{X_1}(t)\\
&=\bigl(\Phi_{X_1}(t)\bigr)^{n+1}.
\end{aligned}
$$

Cela achève la récurrence. La fonction $x\mapsto x/n$ est impaire. Par Q4, **$M_n=S_n/n$ est symétrique**. La définition de la fonction caractéristique donne alors

$$
\begin{aligned}
\Phi_{M_n}(t)&=\mathbb E\bigl(\cos(tS_n/n)\bigr)\\
&=\Phi_{S_n}(t/n).
\end{aligned}
$$

En appliquant la formule établie pour $S_n$ au point $t/n$, on conclut que

$$
\boxed{\Phi_{M_n}(t)=\bigl(\Phi_{X_1}(t/n)\bigr)^n}.
$$

### Q21

> [!INDICATION]
> Fixer $t$ avant de faire tendre $n$ vers l’infini. Utiliser la parité pour adapter le développement à droite de Q18 aux deux signes de $t$.

> [!INDICATION]
> Pour étudier la puissance, vérifier que sa base est strictement positive à partir d’un certain rang. Passer alors au logarithme et surveiller l’effet de la multiplication par $n$ sur le reste.

#### Solution

Pour $t=0$, on a $\Phi_{M_n}(0)=1$ pour tout $n$. Fixons maintenant $t\ne 0$ et posons $c=\pi\alpha/2$.

La parité donne $\Phi_{X_1}(u)=\Phi_{X_1}(|u|)$. Le développement à droite de Q18 fournit donc un développement des deux côtés de zéro,

$$
\Phi_{X_1}(u)=1-c|u|+o(|u|).
$$

Comme $t$ est fixé, un reste en $o(|t|/n)$ est en $o(1/n)$. Ainsi

$$
\Phi_{X_1}(t/n)=1-\frac{c|t|}{n}+o\left(\frac1n\right).
$$

La base tend vers $1$. Pour $n$ assez grand, elle est strictement positive et l’on peut écrire son logarithme réel. Posons $v_n=\Phi_{X_1}(t/n)-1$. On sait que $v_n=O(1/n)$. Le développement $\ln(1+v)=v+O(v^2)$ en zéro donne

$$
\begin{aligned}
n\ln\bigl(\Phi_{X_1}(t/n)\bigr)
&=nv_n+O(nv_n^2)\\
&=-c|t|+o(1).
\end{aligned}
$$

En effet, $nv_n^2=O(1/n)$. Par continuité de l’exponentielle et par Q20, on obtient, en incluant le cas $t=0$,

$$
\boxed{\lim_{n\to\infty}\Phi_{M_n}(t)=\exp\left(-\frac{\pi\alpha}{2}|t|\right)}.
$$

### Q22

> [!INDICATION]
> Pour tester la convergence uniforme, on peut choisir un point d’évaluation différent à chaque rang. Exploiter le fait que $nM_n$ est entière et la périodicité du cosinus.

#### Solution

Notons $G(t)=\exp(-\pi\alpha|t|/2)$ la limite simple.

**Rappel de cours.** Si la convergence était uniforme sur $\mathbb R$, alors, pour toute suite réelle $(t_n)$, on aurait

$$
|\Phi_{M_n}(t_n)-G(t_n)|
\le \sup_{t\in\mathbb R}|\Phi_{M_n}(t)-G(t)|,
$$

et le majorant tendrait vers zéro.

Prenons $t_n=2\pi n$. Pour chaque issue, $S_n$ prend une valeur entière, donc le cosinus de $2\pi S_n$ vaut $1$. On obtient

$$
\begin{aligned}
\Phi_{M_n}(t_n)&=\mathbb E\bigl(\cos(2\pi S_n)\bigr)\\
&=1.
\end{aligned}
$$

En revanche, $G(t_n)=e^{-\pi^2\alpha n}$ tend vers zéro puisque $\alpha>0$. Ainsi

$$
\lim_{n\to\infty}|\Phi_{M_n}(t_n)-G(t_n)|=1.
$$

**La convergence n’est donc pas uniforme sur $\mathbb R$.**

> [!METHODE]
> Pour choisir les points de test, repérer des valeurs que les fonctions de la suite reprennent périodiquement. Ici, les points $2\pi n$ s’éloignent de zéro tout en ramenant le cosinus à sa valeur initiale. Cela reste compatible avec la convergence en chaque point fixé.

## Bilan

Le terme $\alpha/n$ de la probabilité de dépassement intervient deux fois. En Q3, sa somme diverge et exclut une espérance finie. En Q17, sa contribution à la série des sinus donne la constante $\pi\alpha/2$. Son opposé est la pente à droite en Q18 et le coefficient de $|t|$ dans l’exposant en Q21.

Trois méthodes se réutilisent dans d’autres problèmes.

- **Tronquer avant de calculer** en Q3 et Q16. Une somme finie d’indicatrices permet de comparer des espérances. Un décalage d’indice à rang fini fait apparaître les termes aux bornes.
- **Choisir le théorème de passage à la limite** en Q8, Q11 et Q17. Sous une intégrale, chercher un majorant intégrable de la famille étudiée ou de sa dérivée. Pour une série de fonctions, isoler la partie dont les normes sont sommables.
- **Surveiller le point d’évaluation** en Q21 et Q22. Le développement en zéro s’applique à $t/n$ pour $t$ fixé. Le choix $t_n=2\pi n$ laisse le quotient égal à $2\pi$, loin du point où le développement est valable.

Pour reprendre le sujet, les calculs les plus utiles à refaire sont celui du reste intégral en Q9, le passage des masses aux probabilités de dépassement en Q16 et la comparaison des ordres de grandeur en Q18.
