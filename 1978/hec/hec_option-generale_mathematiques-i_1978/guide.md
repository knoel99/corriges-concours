# HEC Option générale — Mathématiques I 1978 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Le texte de travail est la transcription publiée par Major-Prépa. L’épreuve porte sur les moyennes intégrales $F_n$ et les moments d’une variable à densité. [Transcription historique du sujet](https://major-prepa.com/wp-content/uploads/2024/03/HEC_Maths_1_1978_G.pdf).

La première partie étudie une moyenne de valeurs de $f$ entre zéro et $x$. La seconde précise son effet sur les dérivées et sur une loi à densité. Deux changements de point de vue commandent le devoir. À $n$ fixé, il s’agit de suivre la borne $x$. À la dernière question, $x$ reste fixe et la masse du poids se déplace lorsque $n$ grandit. Commencez par I.1 à I.4 et I.6. Réservez du temps à II.4 et II.5, où une mauvaise orientation à gauche de zéro change le signe de la densité.

## Partie I

Ramenez d’abord toutes les intégrales à un intervalle fixe. Cette représentation évite les erreurs de signe pour $x<0$.

### Question 1

> [!INDICATION]
> Comment faire disparaître la borne variable, y compris si elle est négative ?

> [!INDICATION]
> Posez $t=ux$ et suivez à la fois la différentielle et les bornes.

#### Solution

Dans l’intégrale définissant $F_n(x)$ pour $x\ne0$, posons $t=ux$. On obtient, pour **tout** réel $x$, y compris zéro par la valeur prescrite,

$$F_n(x)=\int_0^1 n u^{n-1}f(ux)\,du.$$

Si $f(-y)=f(y)$ pour tout $y$, le remplacement de $x$ par $-x$ laisse l’intégrale inchangée. Si $f(-y)=-f(y)$, il en change le signe. **$F_n$ conserve donc la parité de $f$.**

> [!METHODE]
> Sur $[0,1]$, le poids est positif et indépendant de $x$. Conservez cette écriture pour toutes les questions de majoration.

### Question 2

> [!INDICATION]
> Commencez par un monôme. Quelle intégrale de puissance reste-t-il à calculer sur le segment unité ?

#### Solution

Pour $f(x)=|x|^\alpha$, $\alpha\ge0$, intégrons $nu^{n-1+\alpha}$ entre 0 et 1. Pour $\alpha=0$, on entend la fonction constante $1$. Ainsi

$$\boxed{F_n(x)=\frac{n}{n+\alpha}|x|^\alpha.}$$

La formule appliquée au monôme $x^p$ donne $nx^p/(n+p)$, avec le signe du monôme lorsque $x<0$. Par linéarité de l’intégrale, pour le polynôme du sujet,

$$\boxed{F_n(x)=\sum_{p=0}^m\frac{n}{n+p}\,a_p x^p.}$$

> [!METHODE]
> Pour une puissance absolue, on peut sortir $|x|^\alpha$. Pour un monôme ordinaire, c’est $x^p$ qui sort, y compris lorsque $x$ est négatif.

### Question 3

> [!INDICATION]
> Où se trouve le point $ux$ ? Que vaut la masse totale du poids ?

#### Solution

Pour $|x|\le A$ et $0\le u\le1$, le point $ux$ appartient à $[-A,A]$. Le poids $nu^{n-1}$ est positif et son intégrale sur $[0,1]$ vaut 1. D’où

$$\boxed{|F_n(x)|\le M\int_0^1nu^{n-1}\,du=M.}$$

> [!METHODE]
> Une moyenne à poids positifs est majorée par la borne de la fonction sur l’intervalle réellement parcouru.

### Question 4

> [!INDICATION]
> Traitez séparément les points où le dénominateur est non nul et l’origine.

> [!INDICATION]
> À l’origine, retranchez la moyenne de la constante $f(0)$.

#### Solution

Hors de zéro, $F_n$ est le produit de $n/x^n$ par une primitive de la fonction continue $t\mapsto t^{n-1}f(t)$. En zéro, pour tout $x$,

$$|F_n(x)-f(0)|\le\sup_{|t|\le |x|}|f(t)-f(0)|.$$

Le majorant tend vers zéro par continuité de $f$ en zéro. Puisque $F_n(0)=f(0)$, **$F_n\in E_0$.**

> [!METHODE]
> La borne maximale sur un segment qui se resserre autour de zéro exploite exactement la continuité en zéro.

### Question 5(a)

> [!INDICATION]
> Quelle partie de l’intervalle correspond aux arguments où la limite de $f$ ne fournit encore aucune borne petite ?

> [!INDICATION]
> Après le changement de variable, repérez la borne $R/x$.

#### Solution

Supposons $f(t)\to0$ quand $t\to+\infty$. Pour $\varepsilon>0$, choisissons $R>0$ tel que $|f(t)|\le\varepsilon$ pour $t\ge R$. Posons $M_R=\max_{[0,R]}|f|$. Pour $x>R$, les masses du poids $nu^{n-1}$ sur $[0,R/x]$ puis $[R/x,1]$ donnent

$$|F_n(x)|\le M_R(R/x)^n+\varepsilon\bigl(1-(R/x)^n\bigr).$$

La limite supérieure de $|F_n(x)|$ est inférieure ou égale à tout $\varepsilon>0$. **Elle vaut donc zéro.** Pour la limite en $-\infty$, appliquons la preuve à $g(t)=f(-t)$ en $+\infty$. La formule de la question 1 donne $T_n(g)(x)=F_n(-x)$, où $T_n(g)$ désigne ici la moyenne de $g$.

> [!METHODE]
> Le maximum sur le segment initial peut être grand. C’est la masse de ce segment après normalisation qui rend sa contribution petite.

### Question 5(b)

> [!INDICATION]
> Quelle fonction a pour limite zéro et pour moyenne la différence entre les deux termes à comparer ?

#### Solution

Pour toute constante $\lambda$, la moyenne de la fonction $f-\lambda$ est $F_n-\lambda$, puisque le poids a pour masse 1. À chacune des deux extrémités, la question 5(a) entraîne donc

$$\boxed{f(x)\to\lambda\quad\Longrightarrow\quad F_n(x)\to\lambda.}$$

> [!METHODE]
> La conservation des constantes est indispensable au passage d’une limite nulle à une limite quelconque.

### Question 5(c)

> [!INDICATION]
> Fixez un seuil arbitraire. Sur quel morceau faut-il minorer la fonction par un seuil un peu plus élevé ?

#### Solution

Si $f(t)\to+\infty$ en $+\infty$, fixons un seuil $K$ réel et prenons $R>0$ tel que $f(t)\ge K+1$ pour $t\ge R$. Avec $m_R=\min_{[0,R]}f$, pour $x>R$,

$$F_n(x)\ge m_R(R/x)^n+(K+1)\bigl(1-(R/x)^n\bigr).$$

Le minorant tend vers $K+1$, donc $F_n(x)>K$ dès que $x$ est assez grand. **$F_n(x)\to+\infty$.** Le remplacement de $f(t)$ par $f(-t)$ prouve la même transmission lorsque $x\to-\infty$.

> [!METHODE]
> La marge d’une unité permet de conclure à une inégalité stricte à partir d’une borne qui converge.

### Question 6

> [!INDICATION]
> Multipliez la relation de définition par une puissance de $x$ avant de dériver.

#### Solution

Pour $x\ne0$, dérivons $x^nF_n(x)=n\int_0^x t^{n-1}f(t)\,dt$. Le théorème fondamental de l’analyse s’applique car l’intégrande est continu. Ainsi

$$\begin{aligned}n x^{n-1}F_n(x)+x^nF_n'(x)&=n x^{n-1}f(x),\\ F_n'(x)&=\frac n x\bigl(f(x)-F_n(x)\bigr).\end{aligned}$$

> [!METHODE]
> Cette identité ne s’évalue pas par substitution en zéro. C’est la question suivante qui permet de lever la singularité.

## Partie II

La régularité supplémentaire de $f$ permet d’étudier la moyenne à l’origine. À partir de la question 4, $f$ est la fonction de répartition de $X$.

### Question 1

> [!INDICATION]
> Écrivez le développement de $f$ au premier ordre à l’origine.

> [!INDICATION]
> Quelle estimation contrôle son reste simultanément pour $0\le u\le1$ ?

#### Solution

Comme $f\in E_1$, écrivons $f(t)=f(0)+t f'(0)+t r(t)$ où $r(t)\to0$ en zéro et $r(0)=0$. Pour $x\ne0$,

$$\frac{F_n(x)-F_n(0)}x=\frac{n}{n+1}f'(0)+\int_0^1 n u^n r(ux)\,du.$$

La dernière intégrale est bornée en valeur absolue par $\frac{n}{n+1}\sup_{|t|\le|x|}|r(t)|$, qui tend vers zéro. Avec I.6, cela établit la dérivabilité en tout point et donne

$$\boxed{F_n'(0)=\frac{n}{n+1}f'(0).}$$

> [!METHODE]
> Une erreur qui tend vers zéro pour chaque $u$ doit encore être maîtrisée après intégration. Le maximum du reste sur le petit intervalle apporte ce contrôle.

### Question 2

> [!INDICATION]
> Hors de zéro, quel quotient donne déjà la continuité de la dérivée ?

> [!INDICATION]
> En zéro, comparez les développements de $f$ et $F_n$ au même ordre.

#### Solution

La relation I.6 montre que $F_n'$ est continue hors de zéro. Au voisinage de zéro, la dérivabilité de $f$ et de $F_n$ établie en II.1 donne

$$f(x)-F_n(x)=\frac{x}{n+1}f'(0)+o(x).$$

Par I.6, $F_n'(x)\to nf'(0)/(n+1)=F_n'(0)$. **$T_n$ envoie donc $E_1$ dans $E_1$.** L’intégrale de I.1 est linéaire en $f$, y compris en zéro. **$T_n$ est un endomorphisme de $E_1$.**

> [!METHODE]
> Pour un endomorphisme, il y a deux vérifications distinctes, la stabilité de l’espace et la linéarité de l’application.

### Question 3

> [!INDICATION]
> Pour le noyau, reprenez l’équation différentielle.

> [!INDICATION]
> Pour l’image, quelle régularité supplémentaire obtient-on près du point 1 ?

#### Solution

Si $F_n=0$, I.6 impose $f(x)=0$ pour $x\ne0$ et $f(0)=F_n(0)=0$. Ainsi **$T_n$ est injectif.**

Pour $x\ne0$, le membre droit de I.6 est lui-même de classe $C^1$ puisque $f$ et $F_n$ le sont. Toute fonction de l’image est donc deux fois dérivable hors de zéro. La fonction $g(x)=(x-1)|x-1|$ appartient à $E_1$, avec $g'(x)=2|x-1|$. Cette dérivée n’est pas dérivable en $1$. Par conséquent **$T_n$ n’est pas surjectif.**

> [!METHODE]
> Le défaut de régularité du contre-exemple doit se trouver hors de zéro, là où l’équation impose une dérivée supplémentaire.

### Question 4

> [!INDICATION]
> Intégrez par parties dans la définition de $F_n$.

> [!INDICATION]
> Pour $x<0$, distinguez la parité de $n$, puis celle de $n+1$.

#### Solution

Ici $f'=\varphi\ge0$. Par intégration par parties, pour tout $x\ne0$,

$$f(x)-F_n(x)=\frac{1}{x^n}\int_0^x t^n\varphi(t)\,dt.$$

Posons $h(x)=\int_0^x t^n\varphi(t)\,dt$. Alors $F_n'(x)=nh(x)/x^{n+1}$ pour $x\ne0$ et $h'(x)=x^n\varphi(x)$. Si $n$ est pair, $h$ est croissante sur la droite, avec $h\le0$ à gauche de zéro et $h\ge0$ à droite. Si $n$ est impair, $h$ décroît sur $(-\infty,0]$, croît sur $[0,+\infty)$ et $h\ge0$ partout. Ces variations sont au sens large. Dans les deux cas, **$F_n'(x)\ge0$** hors de zéro, et en zéro par II.1.

Puisque $f$ est une fonction de répartition, I.5(b) donne $F_n(-\infty)=0$ et $F_n(+\infty)=1$, en notation de limites. $F_n$ est croissante et de classe $C^1$. C’est donc la fonction de répartition d’une variable $X_n$ à densité continue

$$\boxed{\Phi_n(x)=\begin{cases}\displaystyle\frac{n}{x^{n+1}}\int_0^x t^n\varphi(t)\,dt,&x\ne0,\\[4pt]\displaystyle\frac{n}{n+1}\varphi(0),&x=0.\end{cases}}$$

> [!METHODE]
> Une dérivée positive assure la monotonie. Les deux limites à l’infini sont encore nécessaires pour normaliser la densité.

### Question 5

> [!INDICATION]
> Remplacez $\Phi_n$ par l’expression qui fait intervenir $h$.

> [!INDICATION]
> Avant toute intégration par parties, estimez $h(t)$ près de zéro.

#### Solution

Dans la transcription de l’énoncé, la première intégrale s’achève par un $t$ isolé et une parenthèse manque après $F_p(A)$. On lit la différentielle $dt$ et la différence $F_n(A)-F_p(A)$, comme le confirme le calcul.

Pour $1\le p<n$, intégrons par parties le produit $nt^{p-n-1}h(t)$ entre zéro et $A$. Près de zéro, la continuité de $\varphi$ donne $h(t)=O(|t|^{n+1})$, donc $t^{p-n}h(t)\to0$. On peut d’abord intégrer entre un point du même signe que $A$ et $A$, puis faire tendre ce point vers zéro. Il vient

$$\int_0^A t^p\Phi_n(t)\,dt=\frac{n}{n-p}\left(\int_0^A t^p\varphi(t)\,dt-A^{p-n}\int_0^A t^n\varphi(t)\,dt\right).$$

L’intégration par parties de II.4 donne, pour $k=p,n$,

$$\int_0^A t^k\varphi(t)\,dt=A^k\bigl(f(A)-F_k(A)\bigr).$$

Substituons ces deux valeurs. Pour **tout** $A\ne0$, la formule devient

$$\boxed{\int_0^A t^p\Phi_n(t)\,dt=\frac{n}{n-p}A^p\bigl(F_n(A)-F_p(A)\bigr).}$$

> [!METHODE]
> Le calcul conserve sa valeur pour une borne négative si l’on garde l’orientation des intégrales. Pour contrôler le terme de bord, utiliser $h(t)=O(|t|^{n+1})$.

### Question 6

> [!INDICATION]
> Quelle puissance de $A$ accompagne l’intégrale tronquée d’ordre $n$ ?

> [!INDICATION]
> Prenez séparément la limite aux deux bouts de la droite.

#### Solution

L’hypothèse sur tous les moments donne l’intégrabilité de $|t|^k\varphi(t)$ pour tout $k$ entier positif. En effet, on peut majorer $|t|^k$ par $1+|t|^{2k}$. Ainsi l’intégrale de $t^n\varphi(t)$ entre zéro et $A$ reste bornée aux deux infinis. Pour $p<n$, son produit par $A^{p-n}$ tend vers zéro. La première identité de II.5 donne donc, sur chaque demi-droite, l’existence de l’intégrale impropre de $t^p\Phi_n(t)$. L’intégrande y a un signe fixe, donc la convergence y est absolue. En soustrayant la limite en $-\infty$ de celle en $+\infty$, on obtient

$$\boxed{M_p(X_n)=\frac{n}{n-p}M_p(X)\qquad(1\le p<n).}$$

Le moment d’ordre zéro vaut 1. Pour $p$ fixé, $n/(n-p)\to1$. **$M_p(X_n)\to M_p(X)$.**

> [!METHODE]
> Pour un moment impair, une compensation entre les deux infinis ne prouve pas l’existence de l’espérance. La preuve travaille sur chaque demi-droite avant de les réunir.

### Question 7

> [!INDICATION]
> Quelle est la masse de $[0,a]$ pour le poids de I.1, avec $0<a<1$ fixé ?

> [!INDICATION]
> Sur le segment restant, utilisez la continuité en $x$.

#### Solution

Fixons $x$. Pour tout $\varepsilon>0$, la continuité de $f$ en $x$ fournit $a\in(0,1)$ tel que $|f(ux)-f(x)|\le\varepsilon$ pour $a\le u\le1$. Comme $0\le f\le1$, la formule I.1 donne

$$|F_n(x)-f(x)|\le a^n+\varepsilon(1-a^n).$$

À $x$ fixé, $a$ ne dépend pas de $n$. Faisons tendre $n$ vers l’infini, puis $\varepsilon$ vers zéro. **Pour tout $x\in\mathbb R$, $F_n(x)\to f(x)$.**

> [!METHODE]
> I.5 fixait $n$ et envoyait $x$ à l’infini. Ici on fixe $x$ et l’on fait varier le poids avec $n$.

## Bilan

Le même changement de variable établit la parité, conserve les bornes et fait apparaître la concentration du poids près de 1. L’équation de I.6 vérifie l’injectivité, mais son dénominateur empêche de l’employer directement en zéro. En probabilités, reconstituez d’abord $h$, puis vérifiez les deux limites d’une fonction de répartition. Enfin, la condition $p<n$ garantit la disparition du terme de bord en II.6. Pour tester vos résultats, prenez successivement une constante, la fonction identité et une densité paire.
