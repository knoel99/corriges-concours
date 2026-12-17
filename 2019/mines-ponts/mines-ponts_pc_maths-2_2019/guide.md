# Mines-Ponts PC — Maths 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème porte sur $R(x)=\sum_{n\ge 1}\sin(n^2x)/n^2$. La convergence de $\sum 1/n^2$ permet de définir la fonction, mais ne résout pas la question de sa dérivabilité : quand on dérive un terme, le facteur $n^2$ provenant du sinus compense exactement le dénominateur. Le sujet propose donc d'étudier **les accroissements de la somme**, sans dériver terme à terme.

- **Partie I (Q1 à Q3).** Trois résultats de convergence : continuité d'une somme, existence d'une intégrale et continuité de la transformée de Fourier.
- **Partie II (Q4 à Q8).** Une somme de rectangles de pas $h$ approche une intégrale sur une demi-droite. Le choix de la maille est la clé de l'application à $R$.
- **Partie III (Q9 à Q12).** On périodise une fonction, puis on identifie ses coefficients de Fourier. Une dilatation donne la formule de Poisson au pas voulu.
- **Partie IV (Q13 à Q19).** On contrôle une intégrale oscillante pour pouvoir appliquer cette formule. Un développement en $0$ sert ensuite à calculer une dérivée en un autre point.

**Gestion des 3 heures.** Une répartition possible est de consacrer 20 minutes aux préliminaires, 35 minutes à la partie II, 40 minutes à la partie III, 70 minutes à la partie IV et 15 minutes à la relecture. Q1 à Q6, Q10 et Q13 demandent surtout de bien énoncer les justifications. Q16 et Q17 sont plus techniques ; même si l'on doit admettre provisoirement leur conclusion, la séparation des indices pairs et impairs de Q18 reste abordable.

## Partie I — Préliminaires

Deux passages à la limite vont servir plusieurs fois. Pour une série de fonctions continues, on cherchera la convergence uniforme ; pour une intégrale dépendant d'un paramètre, on cherchera une domination intégrable indépendante du paramètre.

### Q1
> [!INDICATION]
> Chercher un majorant du module du terme général qui fonctionne simultanément pour tous les réels $x$.

#### Solution

Pour chaque $n\ge 1$, la fonction $x\mapsto\sin(n^2x)/n^2$ est continue et vérifie
$$\sup_{x\in\mathbb R}\left|\frac{\sin(n^2x)}{n^2}\right|\le\frac{1}{n^2}.$$
La série de Riemann d'exposant $2$ converge. On obtient ainsi la convergence normale sur toute la droite, donc la convergence absolue en chaque point et la convergence uniforme des sommes partielles. La première assure l'existence de $R(x)$ ; la seconde transmet la continuité des sommes partielles à leur limite. **$R$ est continue sur $\mathbb R$.**

> [!PIEGE]
> La convergence simple de fonctions continues ne suffirait pas à conclure. C'est le fait de pouvoir sommer des majorants indépendants de $x$ qui règle ici la question.

### Q2
> [!INDICATION]
> Traiter séparément les deux bornes : près de $0$, tenir compte du numérateur ; à l'infini, chercher une comparaison en module.

#### Solution

En posant $u=t^2$, on reconnaît près de $0$ le quotient $\sin u/u$, de limite $1$. La singularité en $0$ est donc apparente : une fois prolongé, l'intégrande est continu sur $[0,1]$.

Pour $t\ge 1$, on a
$$\left|\frac{\sin(t^2)}{t^2}\right|\le \frac1{t^2}.$$
Le majorant a une intégrale finie sur $[1,+\infty[$. **L'intégrale demandée converge même absolument.** Sa valeur $\sqrt{\pi/2}$ est admise dans la suite ; il n'est pas nécessaire de la calculer.

### Q3
> [!INDICATION]
> Quel est l'effet du facteur exponentiel sur le module de l'intégrande ?

> [!INDICATION]
> Pour la continuité en $x$, considérer une suite $x_k\to x$. Distinguer la convergence à $t$ fixé et la domination sur la droite entière.

#### Solution

Pour chaque $x$ réel, $|e^{-ixt}|=1$. L'intégrabilité de $f$ assure l'existence absolue de l'intégrale et donne au passage la borne
$$|\widehat f(x)|\le\int_{\mathbb R}|f(t)|\,dt.$$
Si $x_k\to x$, la continuité de l'exponentielle entraîne, pour chaque $t$, la convergence de $f(t)e^{-ix_kt}$ vers $f(t)e^{-ixt}$. Toutes ces fonctions sont continues par morceaux en $t$ et leur module est majoré par $|f(t)|$, indépendamment de $k$. Le théorème de convergence dominée donne alors
$$\lim_{k\to\infty}\widehat f(x_k)=\widehat f(x).$$
Le critère séquentiel établit **la continuité de $\widehat f$ sur $\mathbb R$.**

## Partie II — Étude de la dérivabilité de $R$ en $0$

Sur un segment, on reconnaîtrait dans $h\sum f(nh)$ une somme de rectangles. Sur la demi-droite, il faut de plus contrôler les rectangles éloignés de l'origine : c'est le rôle de l'hypothèse $|f(t)|\le C/(1+t^2)$.

### Q4
> [!INDICATION]
> Le pas $h$ est fixé. Isoler le terme d'indice nul avant de comparer les autres à une série de Riemann.

#### Solution

Le premier terme est $hf(0)$. Pour les suivants, $1+n^2h^2$ est au moins égal à $n^2h^2$, d'où
$$h|f(nh)|\le\frac{C}{h}\frac1{n^2}\qquad(n\ge 1).$$
À $h>0$ fixé, le facteur $C/h$ est une constante. La comparaison montre que $\sum_{n\ge 0}h f(nh)$ converge absolument : **$S(h)$ existe pour chaque $h>0$.** Ce majorant n'est toutefois pas uniforme lorsque $h$ tend vers $0$.

### Q5
> [!INDICATION]
> Sur quel intervalle la partie entière de $t/h$ vaut-elle $n$ ? Calculer l'intégrale sur une seule maille avant de les réunir.

#### Solution

Sur l'intervalle $[nh,(n+1)h[$, on a $\lfloor t/h\rfloor=n$. La fonction $\psi_h(t)=f(h\lfloor t/h\rfloor)$ est donc constante sur cet intervalle, de valeur $f(nh)$. L'intégrale jusqu'à un point du maillage est exactement
$$\int_0^{Nh}\psi_h(t)\,dt=h\sum_{n=0}^{N-1} f(nh).$$
La même égalité avec les modules donne, en faisant tendre $N$ vers l'infini, l'intégrabilité de $\psi_h$, puisque la série de Q4 converge absolument. On peut alors passer à la limite dans l'égalité précédente :
$$\boxed{S(h)=\int_0^{+\infty}\psi_h(t)\,dt}$$

### Q6
> [!INDICATION]
> Encadrer le point du maillage situé juste à gauche de $t$. Pour majorer une fraction, dans quel sens faut-il estimer son dénominateur ?

#### Solution

Notons $s_h(t)=h\lfloor t/h\rfloor$. La caractérisation de la partie entière donne
$$0\le t-s_h(t)<h.$$
Le point $s_h(t)$ n'est donc pas plus d'une unité à gauche de $t$ lorsque $h\le 1$. Si de plus $t\ge 1$, on obtient $s_h(t)\ge t-1\ge 0$. On peut élever cette minoration au carré sans changer son sens. La borne donnée pour $f$ entraîne
$$\boxed{|\psi_h(t)|\le\frac{C}{1+(t-1)^2}}$$

> [!PIEGE]
> L'inégalité $s_h(t)\le t$ ne donne pas la majoration voulue : le passage à l'inverse renverse le sens de l'inégalité. C'est la borne inférieure sur $s_h(t)$ qui est utile.

### Q7
> [!INDICATION]
> À $t$ fixé, étudier d'abord la position de $s_h(t)$ lorsque le pas tend vers $0$.

> [!INDICATION]
> Compléter la majoration de Q6 sur le petit intervalle où elle n'est pas établie. Vérifier que le majorant obtenu ne dépend plus de la maille.

#### Solution

D'après l'encadrement de Q6, $s_h(t)\to t$ pour chaque $t\ge 0$. Comme $f$ est continue, $\psi_h(t)\to f(t)$. Il reste à justifier que l'on peut intégrer cette limite.

Pour $0<h\le 1$, toutes les fonctions $|\psi_h|$ sont majorées par la fonction
$$D(t)=\begin{cases}
C,&0\le t<1,\\
\dfrac{C}{1+(t-1)^2},&t\ge 1.
\end{cases}$$
La première branche vient de la borne globale $|f|\le C$, la seconde de Q6. La fonction $D$ est intégrable : elle est bornée sur $[0,1]$ et décroît en $O(t^{-2})$ à l'infini. La convergence dominée s'applique pour toute suite de pas positifs tendant vers $0$. Compte tenu de Q5, cela prouve
$$\boxed{S(h)\longrightarrow\int_0^{+\infty} f(t)\,dt\qquad(h\to 0^+)}$$

> [!METHODE]
> Quand le nombre de points d'une somme dépend d'un pas, la transformer en intégrale d'une fonction constante par morceaux permet de travailler sur un domaine fixe. Le contrôle des extrémités se fait alors par une domination intégrable.

### Q8
> [!INDICATION]
> Choisir la maille de sorte que l'argument $n^2x$ soit le carré d'un point du maillage.

> [!INDICATION]
> Faire apparaître la fonction de Q2. Comparer avec soin l'indice de départ de la série de $R$ et celui de la somme $S$.

#### Solution

Pour $x>0$, la maille adaptée est $h=\sqrt{x}$. Introduisons $g(t)=\sin(t^2)/t^2$ pour $t\ne 0$ et $g(0)=1$. Le prolongement est continu d'après Q2. Pour $|t|\le 1$, le module de $g$ est au plus $1$ ; pour $|t|\ge 1$, il est au plus $1/t^2$. Ces deux estimations donnent sur la droite entière
$$|g(t)|\le\frac{2}{1+t^2}.$$
Q7 est donc applicable. Or, pour $n\ge 1$, le terme $\sin(n^2x)/n^2$ vaut $h^2g(nh)$. Ainsi, en notant $S_g$ la somme de Q4 formée avec $g$,
$$\begin{aligned}
\frac{R(x)}{\sqrt{x}}
&=h\sum_{n=1}^{\infty}g(nh)\\
&=S_g(h)-h g(0).
\end{aligned}$$
La correction $h g(0)$ tend vers $0$. Par Q7, la limite est l'intégrale de $g$ sur la demi-droite positive, dont la valeur admise est non nulle. On a donc bien un équivalent :
$$\boxed{R(x)\underset{x\to 0^+}{\sim}\sqrt{\frac{\pi}{2}}\,\sqrt{x}}$$
Pour étudier la dérivabilité, il faut encore diviser par $x$, et non par $\sqrt{x}$. Comme $R(0)=0$, le taux d'accroissement est équivalent à $\sqrt{\pi/2}/\sqrt{x}$ et tend vers $+\infty$ à droite. **Il n'y a pas de dérivée finie en $0$.**

## Partie III — Formule sommatoire de Poisson

On fabrique deux fonctions périodiques : $F$ par addition de translatées de $f$, et $G$ par addition d'exponentielles de fréquences entières. L'unicité des coefficients de Fourier, admise sous la forme donnée dans le sujet, permettra de les relier sans invoquer de théorème de convergence des séries de Fourier.

### Q9
> [!INDICATION]
> Pour prouver la continuité au voisinage d'un point, est-il nécessaire de majorer les translatées uniformément sur toute la droite ?

> [!INDICATION]
> Fixer $|x|\le M$ et minorer $|x+2\pi n|$ pour les grands $|n|$. Pour la périodicité, examiner ensuite l'effet de $x\mapsto x+2\pi$ sur l'indice.

#### Solution

Sur $[-M,M]$, l'inégalité triangulaire inverse donne
$$|x+2\pi n|\ge 2\pi|n|-M.$$
Pour $|n|>M/\pi$, le membre de droite est supérieur à $\pi|n|$. La queue de la série est donc contrôlée, sur ce segment, par les termes $C_1/(1+\pi^2 n^2)$ d'une série convergente sur $\mathbb Z$. Les quelques termes restants sont continus et bornés sur le segment. La convergence est normale sur chaque segment : la somme existe pour tout $x$ et elle est continue.

Pour la périodicité, la convergence absolue justifie la réindexation de la série bilatérale :
$$\begin{aligned}
F(x+2\pi)&=\sum_{n\in\mathbb Z}f(x+2\pi(n+1))\\
&=F(x).
\end{aligned}$$
**La fonction $F$ appartient ainsi à $C_{2\pi}$.**

> [!PIEGE]
> Sur $\mathbb R$ entier, toutes les translatées de $f$ ont la même norme uniforme. Si $f$ n'est pas nulle, on ne peut donc pas annoncer la convergence normale sur $\mathbb R$. La convergence normale sur tout segment suffit.

### Q10
> [!INDICATION]
> Contrairement aux termes de Q9, ceux de $G$ ont un module particulièrement simple en fonction de $x$.

#### Solution

Le terme d'indice $n$ a pour module $|\widehat f(n)|$, indépendant de $x$. Il est au plus égal à $C_2/(1+n^2)$, et la série de ces bornes converge aussi bien pour les indices positifs que pour les indices négatifs.

Cette fois, la convergence normale a lieu sur **toute la droite**. On en déduit l'existence de la somme et sa continuité. Chaque exponentielle $x\mapsto e^{inx}$ est $2\pi$-périodique puisque $n$ est entier ; l'égalité entre les valeurs en $x$ et en $x+2\pi$ passe à la somme. **$G$ appartient à $C_{2\pi}$.**

### Q11
> [!INDICATION]
> Utiliser le critère d'identité fourni par l'énoncé : travailler à une fréquence entière $p$ fixée.

> [!INDICATION]
> Du côté de $F$, translater la variable dans chaque intégrale. Du côté de $G$, examiner la moyenne sur une période d'une exponentielle de fréquence $n-p$.

#### Solution

Pour $F$, la convergence uniforme de Q9 sur le segment $[0,2\pi]$ permet de permuter la série et l'intégrale. On trouve
$$2\pi c_p(F)=\sum_{n\in\mathbb Z}\int_0^{2\pi}f(t+2\pi n)e^{-ipt}\,dt.$$
Dans l'intégrale d'indice $n$, posons $u=t+2\pi n$. Le facteur $e^{2\pi ipn}$ introduit par la translation vaut $1$. Surtout, les intervalles obtenus recouvrent toute la droite, sans recouvrement de leurs intérieurs. Puisque $|f|$ est intégrable,
$$\begin{aligned}
2\pi c_p(F)
&=\sum_{n\in\mathbb Z}\int_{2\pi n}^{2\pi(n+1)}f(u)e^{-ipu}\,du\\
&=\widehat f(p).
\end{aligned}$$

Pour $G$, la permutation série-intégrale est justifiée par Q10. L'intégrale à calculer pour le terme d'indice $n$ comporte le facteur
$$\frac{1}{2\pi}\int_0^{2\pi}e^{i(n-p)t}\,dt
=\begin{cases}1,&n=p,\\0,&n\ne p.\end{cases}$$
Seul le terme d'indice $p$ subsiste : $c_p(G)=\widehat f(p)$. Ainsi $c_p(G)=c_p(2\pi F)$ pour tout entier $p$. Les deux fonctions comparées étant dans $C_{2\pi}$, l'unicité admise donne
$$\boxed{G=2\pi F}$$

> [!METHODE]
> Pour vérifier le facteur de normalisation, regarder la fréquence zéro : l'intégrale de $F$ sur une période vaut l'intégrale de $f$ sur la droite, mais $c_0(F)$ est une **moyenne** sur la période.

### Q12
> [!INDICATION]
> L'évaluation en $0$ de Q11 échantillonne une fonction aux points $2\pi n$. À quelle fonction dilatée faut-il l'appliquer pour atteindre les points $an$ de $f$ ?

> [!INDICATION]
> Repartir de la définition intégrale de la transformée de Fourier pour suivre à la fois le changement de fréquence et le facteur multiplicatif.

#### Solution

Posons $\lambda=a/(2\pi)$, puis $g(t)=f(\lambda t)$. On a bien $g(2\pi n)=f(an)$. Le changement de variable $u=\lambda t$, avec $\lambda>0$, donne
$$\begin{aligned}
\widehat g(x)
&=\frac{1}{\lambda}\int_{\mathbb R} f(u)e^{-i(x/\lambda)u}\,du\\
&=\frac{1}{\lambda}\widehat f(x/\lambda).
\end{aligned}$$
Les hypothèses nécessaires à Q11 sont préservées : $g$ est continue, et dilater l'argument par un facteur positif fixe conserve une borne de la forme $K/(1+t^2)$. Cela résulte de l'inégalité $1+\lambda^2t^2\ge\min(1,\lambda^2)(1+t^2)$, qui s'utilise aussi avec le facteur $1/\lambda$ pour $\widehat g$.

En évaluant l'identité de Q11 en $0$ pour cette nouvelle fonction, on obtient
$$2\pi\sum_{n\in\mathbb Z} f(an)=\frac{1}{\lambda}\sum_{n\in\mathbb Z}\widehat f(n/\lambda).$$
Puisque $2\pi\lambda=a$, la formule cherchée est
$$\boxed{\sum_{n\in\mathbb Z} f(na)=\frac1a\sum_{n\in\mathbb Z}\widehat f\!\left(\frac{2\pi n}{a}\right)}$$
On peut contrôler les facteurs en prenant $a=2\pi$ : on retrouve l'égalité qui suivait Q11.

## Partie IV — Étude de la dérivabilité de $R$ en $\pi$

La fonction auxiliaire $f(t)=(e^{it^2}-1)/t^2$, prolongée en $0$, contient une différence d'exponentielles. Ses valeurs sur un maillage vont donc permettre d'exprimer un **accroissement** de la série complexe. La difficulté préalable est de vérifier la décroissance de $\widehat f$ exigée par la formule de Poisson.

### Q13
> [!INDICATION]
> Développer l'exponentielle avant de diviser par $t^2$. Identifier ensuite la valeur de la série obtenue au point où le quotient n'était pas défini.

#### Solution

La série entière de l'exponentielle converge pour tout argument. Dans celle de $e^{it^2}$, la soustraction de $1$ enlève le terme constant ; le premier terme qui reste est $it^2$. Ainsi, pour $t\ne 0$,
$$\begin{aligned}
f(t)&=\sum_{j=1}^{\infty}\frac{i^j}{j!}\,t^{2j-2}\\
&=\sum_{k=0}^{\infty}\frac{i^{k+1}}{(k+1)!}\,t^{2k}.
\end{aligned}$$
Cette dernière série entière a un rayon de convergence infini et vaut $i$ en $0$. Elle y prend donc exactement la valeur prescrite pour $f$. Or la somme d'une série entière est indéfiniment dérivable à l'intérieur de son intervalle de convergence. **La fonction $f$ est de classe $C^\infty$ sur $\mathbb R$.**

> [!PIEGE]
> Un simple équivalent du numérateur en $0$ justifierait la continuité du prolongement, pas sa régularité à tous les ordres. Ici on dispose d'une égalité avec une série entière.

### Q14
> [!INDICATION]
> Dans chaque dérivation, distinguer le terme où l'on dérive l'exponentielle de celui où l'on dérive la puissance de $t$. Lequel peut perdre sa décroissance ?

#### Solution

Écrivons $E(t)=e^{it^2}$, de sorte que $E'(t)=2itE(t)$. Pour $t\ne 0$, la dérivation du produit $(E(t)-1)t^{-2}$ donne
$$f'(t)=\frac{2iE(t)}{t}-\frac{2(E(t)-1)}{t^3}.$$
Comme $|E(t)-1|\le 2$, le premier terme est $O(1/|t|)$ et le second $O(1/|t|^3)$. **$f'(t)$ tend vers $0$ aux deux infinis.**

Dans la dérivée de $2iE(t)/t$, la dérivation de $E$ fait apparaître le terme $-4E(t)$. En réunissant les autres termes, on trouve
$$f''(t)=-4E(t)-\frac{6iE(t)}{t^2}+\frac{6(E(t)-1)}{t^4}.$$
Les deux dernières fractions sont respectivement $O(t^{-2})$ et $O(t^{-4})$, donc
$$\boxed{f''(t)=-4e^{it^2}+O(t^{-2})\qquad(|t|\to\infty)}$$
Le terme qui ne décroît pas est maintenant identifié explicitement ; on pourra le traiter séparément.

### Q15
> [!INDICATION]
> Le module de l'intégrande ne décroît pas. Travailler loin de $0$ et exploiter la dérivée de la phase plutôt qu'une majoration directe.

> [!INDICATION]
> Effectuer une intégration par parties entre deux bornes positives finies, puis chercher une estimation du reste en fonction de la plus petite borne.

#### Solution

Prenons $1\le A<B$. Comme la dérivée de $e^{it^2}$ est $2it e^{it^2}$, on intègre cette dérivée et l'on dérive le facteur $1/(2it)$ :
$$\int_A^B e^{it^2}\,dt
=\left[\frac{e^{it^2}}{2it}\right]_A^B+\frac{1}{2i}\int_A^B\frac{e^{it^2}}{t^2}\,dt.$$
Le module du terme de bord est au plus $1/(2A)+1/(2B)$. Le module de l'intégrale restante, avec son facteur, est au plus $(1/A-1/B)/2$. Il en résulte l'estimation
$$\left|\int_A^B e^{it^2}\,dt\right|\le\frac1A.$$
Par le critère de Cauchy, l'intégrale converge à $+\infty$. L'intégrande étant pair, elle converge aussi à $-\infty$ ; sur $[-1,1]$, il est continu. Ainsi **$I$ existe au sens des intégrales impropres**, sans convergence absolue.

> [!METHODE]
> Dans une intégrale oscillante, faire apparaître la dérivée de la phase peut produire de la décroissance après intégration par parties. Ici le facteur $1/t$ obtenu explique pourquoi on commence sur $[1,B]$, et non en $0$.

### Q16
> [!INDICATION]
> Deux intégrations par parties sur un segment relieraient $\widehat f$ à une intégrale contenant $f''$. Examiner cette dernière avant de passer aux bornes infinies.

> [!INDICATION]
> Utiliser Q14 pour séparer un reste absolument intégrable et un terme oscillant explicite.

> [!INDICATION]
> Dans la phase $t^2-xt$, compléter le carré. Que change une translation de la variable dans l'intégrale convergente de Q15 ?

#### Solution

La fonction $f$ est intégrable : elle est continue en $0$ et son module est au plus $2/t^2$ pour $|t|\ge 1$. En revanche, Q14 ne donne pas l'intégrabilité de $f''$. Introduisons le reste
$$r(t)=f''(t)+4e^{it^2}.$$
Il est continu sur $\mathbb R$ et $O(t^{-2})$ aux deux infinis. Son intégrale en module est donc finie et, comme en Q3, elle majore $|\widehat r(x)|$ pour tout $x$.

Pour le terme oscillant, écrivons $t^2-xt=(t-x/2)^2-x^2/4$. Pour chaque $x$ fixé, la substitution $u=t-x/2$ donne
$$\int_{\mathbb R} e^{it^2}e^{-ixt}\,dt=e^{-ix^2/4}I.$$
En effet, après translation, les bornes vont encore l'une vers $-\infty$ et l'autre vers $+\infty$, où la convergence a été prouvée séparément. On sait donc que l'intégrale impropre de $f''(t)e^{-ixt}$ existe. Surtout, **sa borne est indépendante de $x$** :
$$\left|\int_{\mathbb R} f''(t)e^{-ixt}\,dt\right|
\le 4|I|+\int_{\mathbb R}|r(t)|\,dt.$$

Il reste à faire apparaître le facteur $x^2$. Deux intégrations par parties sur $[A,B]$ donnent
$$\int_A^B f''(t)e^{-ixt}\,dt
=\left[(f'(t)+ixf(t))e^{-ixt}\right]_A^B-x^2\int_A^B f(t)e^{-ixt}\,dt.$$
Pour $x$ fixé, le crochet tend vers $0$ aux bornes infinies : $f$ tend vers $0$ par sa définition, et $f'$ par Q14. Le membre de gauche a la limite étudiée ci-dessus. Par conséquent $x^2|\widehat f(x)|$ est borné, ce qui prouve
$$\boxed{\widehat f(x)=O(x^{-2})\qquad(|x|\to\infty)}$$

> [!PIEGE]
> Majorer directement l'intégrale de $f''(t)e^{-ixt}$ par celle de $|f''|$ ne donne rien : Q14 montre même que $|f''(t)|\to 4$. Il faut exploiter l'oscillation du terme principal **avant** de prendre le module.

### Q17
> [!INDICATION]
> Avec la maille de Q8, reconnaître des valeurs de $f$ dans la différence $F(x)-F(0)$.

> [!INDICATION]
> La formule de Poisson porte sur tous les entiers. Utiliser la parité, en gardant la trace du terme d'indice nul. Après application de la formule, isoler la fréquence zéro.

> [!INDICATION]
> Pour les fréquences non nulles, utiliser une majoration sommable en l'indice. Pour la fréquence zéro, chercher une relation entre $f$, l'intégrande de $I$ et la dérivée de $t f(t)$.

#### Solution

Dans cette question, $F$ désigne la série $\sum_{n\ge 1}e^{in^2x}/n^2$, et non la somme de translatées de la partie III. Elle converge absolument. Vérifions que l'on peut appliquer Q12 à la fonction $f$ de la partie IV : $f$ est continue et $O(t^{-2})$ aux deux infinis ; $\widehat f$ est continue par Q3 et vérifie la décroissance de Q16. En bornant chaque fonction sur un segment autour de $0$, on obtient bien les deux majorations globales exigées.

**Passage à la somme sur $\mathbb Z$.** Pour $h=\sqrt{x}>0$, le terme d'indice $n\ge 1$ de $F(x)-F(0)$ vaut $h^2 f(nh)$. Comme $f$ est paire, les entiers strictement négatifs apporteraient la même somme que les entiers strictement positifs. On a donc
$$F(x)-F(0)=\frac{h^2}{2}\left(\sum_{n\in\mathbb Z}f(nh)-f(0)\right).$$
La soustraction de $f(0)$ est nécessaire : le terme nul n'appartient à aucune des deux demi-sommes.

**Application de Poisson et ordre du reste.** En appliquant Q12 au pas $h$, puis en isolant la fréquence zéro, on obtient
$$F(x)-F(0)=\frac{h}{2}\widehat f(0)-\frac{h^2}{2} f(0)
+\frac{h}{2}\sum_{k\ne 0}\widehat f\!\left(\frac{2\pi k}{h}\right).$$
Pour $k\ne 0$, la borne de la partie III donne
$$\left|\widehat f\!\left(\frac{2\pi k}{h}\right)\right|
\le \frac{C_2 h^2}{4\pi^2 k^2}.$$
La constante est commune à tous les indices. En sommant les $1/k^2$, on voit que la somme des fréquences non nulles est $O(h^2)$ ; avec le facteur $h/2$ devant elle, le reste est $O(h^3)$.

**Calcul du coefficient intégral.** Par définition, $\widehat f(0)$ est l'intégrale de $f$ sur la droite. Pour $t\ne 0$, dérivons $tf(t)=(e^{it^2}-1)/t$ :
$$(tf(t))'=2i e^{it^2}-f(t).$$
Les deux membres sont continus en $0$, donc l'identité y est encore vraie. En intégrant sur un segment puis en faisant tendre les bornes vers les deux infinis, le terme de bord $tf(t)$ disparaît puisqu'il est $O(1/|t|)$. Il vient $\widehat f(0)=2iI$.

En remplaçant $f(0)$ par $i$ et $h$ par $\sqrt{x}$, on obtient pour $x\to 0^+$
$$\boxed{F(x)=F(0)+iI\sqrt{x}-\frac{i}{2}x+O(x^{3/2})}$$
Ainsi **$a=iI$ et $b=-i/2$.**

> [!METHODE]
> Les deux coefficients ont des origines distinctes. Celui de $\sqrt{x}$ provient de la fréquence zéro de la transformée, donc d'une intégrale. Celui de $x$ provient du retrait du point $n=0$ dans la somme initiale. Oublier ce point ferait précisément perdre le terme nécessaire à Q19.

### Q18
> [!INDICATION]
> Examiner le facteur $e^{i\pi n^2}$ selon la parité de $n$, puis réécrire la sous-série des indices pairs avec $n=2m$.

#### Solution

Les entiers $n$ et $n^2$ ont la même parité, donc le facteur $e^{i\pi n^2}$ vaut $1$ sur les indices pairs et $-1$ sur les indices impairs. Si $P(x)$ désigne la sous-série paire de $F(x)$, la sous-série impaire vaut $F(x)-P(x)$ ; ces séparations sont légitimes par convergence absolue. Il vient
$$F(\pi+x)=2P(x)-F(x).$$
Dans $P(x)$, le changement d'indice fait apparaître un facteur $4$ à la fois dans la phase et au dénominateur :
$$\begin{aligned}
P(x)&=\sum_{m=1}^{\infty}\frac{e^{4im^2x}}{4m^2}\\
&=\frac14F(4x).
\end{aligned}$$
Ainsi, pour tout réel $x$,
$$\boxed{F(\pi+x)=\frac12F(4x)-F(x)}$$

### Q19
> [!INDICATION]
> Soustraire à l'identité de Q18 sa valeur en $x=0$. Suivre séparément les termes en $\sqrt{x}$ et ceux en $x$ lors du changement d'échelle.

> [!INDICATION]
> Le développement de Q17 est unilatéral. Examiner la symétrie de chaque sinus autour de $\pi$ pour traiter l'autre côté.

#### Solution

Calculons d'abord l'accroissement pour $x>0$. Par Q18 puis Q17, lorsque $x\to 0^+$,
$$\begin{aligned}
F(\pi+x)-F(\pi)
&=\frac12\bigl(F(4x)-F(0)\bigr)-\bigl(F(x)-F(0)\bigr)\\
&=\frac12\bigl(2a\sqrt{x}+4bx\bigr)-a\sqrt{x}-bx+O(x^{3/2})\\
&=bx+O(x^{3/2}).
\end{aligned}$$
La raison de la dérivabilité apparaît dans la deuxième ligne : la combinaison de Q18 annule le terme en racine carrée, mais pas le terme linéaire. L'erreur garde le même ordre car $(4x)^{3/2}=8x^{3/2}$.

La série étant absolument convergente, sa partie imaginaire est la somme des parties imaginaires : $R=\operatorname{Im}F$. Puisque $b=-i/2$, on obtient
$$\frac{R(\pi+x)-R(\pi)}{x}=-\frac12+O(\sqrt{x})\qquad(x\to 0^+).$$
Enfin $R(\pi)=0$, et pour chaque entier $n$ les deux sinus aux points $\pi+x$ et $\pi-x$ sont opposés : leurs valeurs sont respectivement $(-1)^n\sin(n^2x)$ et son opposé. Ainsi $R(\pi-x)=-R(\pi+x)$. Les quotients pour les pas $-x$ et $x$ sont donc égaux, ce qui établit la dérivabilité bilatérale et donne
$$\boxed{R'(\pi)=-\frac12}$$

> [!PIEGE]
> La série des dérivées des termes, évaluées en $\pi$, serait $\sum_{n\ge 1}(-1)^n$, qui diverge. La valeur $-1/2$ n'est pas obtenue en attribuant une somme à cette série : c'est la limite du taux d'accroissement de $R$.

## Bilan

- **Choisir l'échelle avant de passer à la limite.** Dans $\sin(n^2x)$, le bon point de maillage est $n\sqrt{x}$. C'est ce choix qui fait apparaître l'intégrale de Q2 et explique l'ordre $\sqrt{x}$ près de $0$.
- **Adapter la convergence à l'opération voulue.** Pour la continuité d'une somme, la convergence uniforme locale suffit ; pour une intégrale sur un intervalle infini, le majorant doit être intégrable ; pour une intégrale seulement convergente comme $I$, il faut préserver les oscillations.
- **Distinguer approximation et développement.** La somme de Riemann fournit le premier terme près de $0$. La formule de Poisson livre aussi le terme linéaire avec un reste plus petit que $x$. Cette précision supplémentaire devient décisive quand le premier terme s'annule.
- **Vérifier les deux côtés d'une dérivée.** À droite de $\pi$, la pente résulte de la séparation des indices pairs et impairs. À gauche, c'est la symétrie qui conclut, et non une substitution de $x<0$ dans un développement établi pour $x>0$.
