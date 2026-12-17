# X MP — Première composition de mathématiques 1999 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, part d'un noyau explicite pour construire un prolongement harmonique à partir des valeurs d'une fonction sur l'axe réel. On note $\Pi_+$ le demi-plan ouvert $y>0$ et $\overline{\Pi}_+$ le demi-plan fermé $y\ge 0$. La notation $\overline{\Phi}_f$ désigne le prolongement continu à l'axe construit en Q8.

- **Première partie, Q1 à Q3.** La primitive de l'arctangente et les premières dérivées fournissent la normalisation et l'harmonicité du noyau. Une récurrence prépare la domination des intégrandes dérivés.
- **Deuxième partie, Q4 à Q9.** Les théorèmes sur les intégrales à paramètre donnent les propriétés dans l'ouvert. Une estimation de la masse du noyau loin de l'origine contrôle l'approche du bord.
- **Troisième partie, Q10 à Q12.** Les exponentielles ramènent l'équation de Laplace à une équation différentielle du second ordre. On en déduit une paire d'intégrales de Fourier, puis le calcul des coefficients d'une fonction périodique prolongée.
- **Quatrième partie, Q13 à Q16.** La convergence de $f$ vers zéro aux deux infinis se transmet au prolongement. Le retour au bord permet de calculer la norme sur le sous-espace correspondant.

Q1, Q2, Q4 et Q5 donnent rapidement des résultats réutilisés jusqu'à la fin. Il faut prévoir du temps pour justifier la domination locale en Q6, choisir le même seuil pour les deux coordonnées en Q8–Q9 et rédiger l'échange sur le rectangle tronqué en Q12. En cas de blocage en Q12, Q13 à Q15 restent accessibles avec les estimations de la deuxième partie.

## Première partie

On fixe d'abord la masse de $K$, puis on sépare deux informations sur ses dérivées. Le calcul du laplacien servira à Q6, tandis que le contrôle des degrés servira à justifier le passage des dérivées sous l'intégrale.

### Q1

> [!INDICATION]
> Fixer $y>0$ et ramener le dénominateur à la forme $1+u^2$ par un changement d'échelle.

#### Solution

Le noyau est positif. Avec $u=x/y$, le facteur $y$ du numérateur et le facteur $y$ de $\mathrm dx=y\,\mathrm du$ compensent le facteur $y^2$ du dénominateur.

$$\int_{\mathbb R}K(x,y)\,\mathrm dx=\frac{1}{\pi}\int_{\mathbb R}\frac{\mathrm du}{1+u^2}$$

On intègre par l'arctangente, qui tend vers $\pi/2$ en $+\infty$ et vers $-\pi/2$ en $-\infty$.

$$\boxed{\int_{\mathbb R}K(x,y)\,\mathrm dx=1}$$

> [!METHODE]
> Un noyau positif de masse unité produit une moyenne pondérée. À Q8, la même identité permettra d'insérer une constante sous l'intégrale.

### Q2

> [!INDICATION]
> Introduire une notation pour $x^2+y^2$. Dériver d'abord une fois dans chaque direction et mettre les deux dérivées secondes au même dénominateur.

#### Solution

Posons $D=x^2+y^2$. Dans la dérivation en $x$, seul le facteur $D^{-1}$ varie. Dans celle en $y$, on dérive aussi le facteur $y$.

$$\boxed{\partial_1 K(x,y)=-\frac{2xy}{\pi D^2}}$$

$$\boxed{\partial_2 K(x,y)=\frac{x^2-y^2}{\pi D^2}}$$

En dérivant la première expression en $x$ et la seconde en $y$, on obtient

$$\partial_1^2 K(x,y)=-\frac{2y}{\pi D^2}+\frac{8x^2y}{\pi D^3}$$

$$\partial_2^2 K(x,y)=-\frac{2y}{\pi D^2}-\frac{4y(x^2-y^2)}{\pi D^3}$$

En ajoutant, les termes en $D^{-3}$ ont pour numérateur commun $4y(x^2+y^2)$. Ils compensent la somme des termes en $D^{-2}$.

$$\boxed{\partial_1^2K+\partial_2^2K=0}$$

Une fonction de classe $\mathcal C^2$ dont le laplacien est nul est dite harmonique. Ici on a calculé les deux dérivées secondes pures.

### Q3

> [!INDICATION]
> Raisonner sur l'ordre total de dérivation. Étudier séparément l'effet d'une dérivation en $x$ et celui d'une dérivation en $y$ sur le degré en $x$.

#### Solution

Le dénominateur $D=x^2+y^2$ est strictement positif sur $\Pi_+$, donc $K$ y est de classe $\mathcal C^\infty$. L'ordre zéro correspond au polynôme $P_{0,0}=y/\pi$, de degré nul en $x$. Supposons la forme obtenue à l'ordre total $k$ avec un numérateur $P$ de degré en $x$ au plus $2k$. Les règles de dérivation donnent

$$\partial_1\left(\frac{P}{D^{k+1}}\right)=\frac{D\partial_1P-2(k+1)xP}{D^{k+2}}$$

$$\partial_2\left(\frac{P}{D^{k+1}}\right)=\frac{D\partial_2P-2(k+1)yP}{D^{k+2}}$$

Dans la première formule, $\partial_1$ abaisse le degré en $x$ d'une unité quand le terme subsiste. La multiplication par $D$ relève ce degré d'au plus deux unités et la multiplication par $x$ le relève d'une unité. Le degré du premier numérateur est donc au plus $2k+1$. Dans la seconde formule, $\partial_2$ dérive les coefficients du polynôme en $x$. Le produit par $D$ peut donner un terme de degré $2k+2$, tandis que le produit par $y$ préserve la borne $2k$. Les dérivées commutent, et toute dérivée d'ordre $k+1$ se déduit de l'ordre $k$ par l'une de ces deux formules. La récurrence donne

$$\boxed{\partial_1^m\partial_2^n K(x,y)=\frac{P_{m,n}(x,y)}{(x^2+y^2)^{m+n+1}}}$$

$$\boxed{\deg_x P_{m,n}\le 2(m+n)}$$

> [!METHODE]
> Un polynôme en $x$ dont les coefficients dépendent polynomialement de $y$ se majore uniformément en $y$ dès que $y$ reste dans un compact. Cette observation transforme ici la borne de degré en un contrôle de l'intégrande à l'infini.

## Deuxième partie

On pose $M=\|f\|_\infty$. Les intégrales à paramètre sont étudiées localement sur des bandes où $y$ reste strictement positif. Pour retrouver les valeurs sur l'axe réel, on utilise ensuite la concentration de la masse du noyau lorsque $y$ décroît.

### Q4

> [!INDICATION]
> Utiliser la borne uniforme de $f$ et ramener le noyau translaté au calcul de Q1.

#### Solution

La fonction intégrée est continue en $t$ pour $y>0$. Sa valeur absolue est majorée par $M K(x-t,y)$. En posant $u=x-t$, on retrouve l'intégrale de Q1, ce qui donne

$$\boxed{\int_{\mathbb R}|f(t)K(x-t,y)|\,\mathrm dt\le M}$$

**L'intégrale qui définit $\Phi_f(x,y)$ est absolument convergente.**

### Q5

> [!INDICATION]
> Pour la continuité, faire porter le décalage en $x$ sur $f$ et chercher un majorant intégrable valable lorsque $y$ varie dans un intervalle compact de $]0,+\infty[$.

> [!INDICATION]
> Pour la norme, utiliser d'abord la masse du noyau pour majorer l'image de toute fonction. Chercher ensuite laquelle donne une égalité sans calcul supplémentaire.

#### Solution

**a)** Avec $u=x-t$, on écrit

$$\Phi_f(x,y)=\int_{\mathbb R} f(x-u)K(u,y)\,\mathrm du$$

La positivité de $K$ et Q1 donnent $|\Phi_f(x,y)|\le M$. Pour la continuité, soit $[a,b]$ un intervalle avec $0<a<b$. Pour chaque $u$, la continuité de $f$ et celle de $K$ donnent la continuité de l'intégrande en $(x,y)$. Comme $y\le b$ et $u^2+y^2\ge u^2+a^2$ sur cette bande, on a

$$|f(x-u)K(u,y)|\le\frac{Mb}{\pi(u^2+a^2)}$$

Le majorant est intégrable sur $\mathbb R$ et indépendant du point $(x,y)$ de la bande. Le théorème de continuité des intégrales à paramètre s'applique localement autour de chaque point de $\Pi_+$. **La fonction $\Phi_f$ est continue et bornée sur $\Pi_+$.**

**b)** La linéarité vient de l'intégrale et la majoration précédente donne

$$\|\Phi_f\|_\infty\le\|f\|_\infty$$

Cette estimation donne la continuité de l'application linéaire et une norme au plus $1$. La fonction $f\equiv 1$, de norme $1$, a pour image $\Phi_f\equiv 1$ d'après Q1. **La norme de $f\mapsto\Phi_f$ de $E$ dans $F$ vaut $1$.**

> [!PIEGE]
> La majoration fournit seulement la borne supérieure de la norme de l'opérateur. Pour établir sa valeur exacte, il faut aussi obtenir la borne inférieure, ici par un choix de donnée.

### Q6

> [!INDICATION]
> Reprendre la représentation avec $f(t)$ et le décalage dans le noyau. La dérivation en $x$ porte alors sur une fonction déjà étudiée.

> [!INDICATION]
> Sur un rectangle compact du demi-plan ouvert, comparer le degré du numérateur et la croissance du dénominateur quand $|t|$ est grand. Traiter ensuite les $t$ restants par compacité.

#### Solution

Pour dériver une intégrale à paramètre, on vérifie la régularité de l'intégrande en ce paramètre et on domine la dérivée, dans un voisinage du point considéré, par une fonction intégrable de la variable d'intégration. On applique ce résultat successivement en $x$ et en $y$ à la représentation

$$\Phi_f(x,y)=\int_{\mathbb R}f(t)K(x-t,y)\,\mathrm dt$$

Fixons $m,n$ et posons $k=m+n$. On considère un rectangle $|x|\le R$ et $a\le y\le b$, avec $0<a<b$. Les coefficients de $P_{m,n}$, vu comme un polynôme en sa première variable, sont des polynômes en $y$ bornés sur $[a,b]$. Pour $|t|\ge 2(R+1)$, les inégalités

$$|x-t|\le \frac{3|t|}{2}$$

$$|x-t|\ge \frac{|t|}{2}$$

donnent un numérateur de taille au plus $C_1|t|^{2k}$ et un dénominateur au moins $(|t|/2)^{2k+2}$. On obtient une décroissance en $|t|^{-2}$, quel que soit l'ordre de dérivation. Pour $|t|\le 2(R+1)$, la dérivée est continue sur un ensemble compact, avec un dénominateur qui reste strictement positif. Comme $f$ est bornée, on dispose d'un majorant $C/(1+t^2)$ intégrable et uniforme sur le rectangle. Ce contrôle vaut à chaque ordre, avec une constante qui peut changer.

Le théorème de dérivation sous l'intégrale s'applique donc à chaque étape, et les dérivées obtenues sont continues par domination. On en déduit que $\Phi_f$ est de classe $\mathcal C^\infty$ sur $\Pi_+$, avec

$$\partial_1^m\partial_2^n\Phi_f(x,y)=\int_{\mathbb R} f(t)\partial_1^m\partial_2^n K(x-t,y)\,\mathrm dt$$

Pour le laplacien, on somme les deux intégrales des dérivées secondes. L'intégrande contient le laplacien de $K$, qui s'annule d'après Q2.

$$\boxed{\partial_1^2\Phi_f+\partial_2^2\Phi_f=0}$$

### Q7

> [!INDICATION]
> Partir des dérivées premières explicites de $K$. Chercher à les comparer à un multiple de $K$, dont la masse est connue, puis exploiter la géométrie du demi-plan.

#### Solution

Les numérateurs dans les deux formules de Q2 vérifient

$$2|uy|\le u^2+y^2$$

$$|u^2-y^2|\le u^2+y^2$$

Pour $j\in\{1,2\}$, il vient

$$|\partial_j K(u,y)|\le\frac{K(u,y)}{y}$$

En intégrant avec Q6 et Q1, on obtient $|\partial_j\Phi_f(x,y)|\le M/y$. En particulier, les deux dérivées partielles sont bornées par $M/a$ sur $y\ge a$. Pour relier $(x,y)$ à $(x',y')$, on paramètre le segment par $s\mapsto(x+s(x'-x),y+s(y'-y))$ pour $s\in[0,1]$. Il reste dans $y\ge a$. Le théorème fondamental de l'analyse appliqué à $\Phi_f$ le long de ce segment, puis l'inégalité triangulaire dans l'intégrale, donnent

$$\boxed{|\Phi_f(x,y)-\Phi_f(x',y')|\le\frac{M}{a}\bigl(|x-x'|+|y-y'|\bigr)}$$

**Cette estimation lipschitzienne donne l'uniforme continuité sur $y\ge a$.**

### Q8

> [!INDICATION]
> Utiliser la masse unité pour écrire la différence avec $f(x_0)$ comme une seule intégrale. Prendre la variable d'intégration centrée sur $x$.

> [!INDICATION]
> Séparer les points où l'argument de $f$ est voisin de $x_0$ des points éloignés. Pour ces derniers, majorer le noyau par une fonction proportionnelle à $y$ dont l'intégrale se calcule.

#### Solution

La continuité de $f$ en $x_0$ donne un $r>0$ tel que $|f(s)-f(x_0)|\le\varepsilon/2$ pour $|s-x_0|\le 2r$. Après changement de variable et utilisation de Q1,

$$\Phi_f(x,y)-f(x_0)=\int_{\mathbb R}\bigl(f(x-u)-f(x_0)\bigr)K(u,y)\,\mathrm du$$

Si $|x-x_0|\le r$ et $|u|\le r$, l'argument $x-u$ est à distance au plus $2r$ de $x_0$. La contribution de $|u|\le r$ est donc de module au plus $\varepsilon/2$, car la masse de $K$ sur cet intervalle est au plus $1$. Dans la zone $|u|>r$, la différence des valeurs de $f$ est bornée en module par $2M$. La masse correspondante vérifie

$$\int_{|u|>r}K(u,y)\,\mathrm du\le\frac{y}{\pi}\int_{|u|>r}\frac{\mathrm du}{u^2}$$

$$\frac{y}{\pi}\int_{|u|>r}\frac{\mathrm du}{u^2}=\frac{2y}{\pi r}$$

On a donc, pour $|x-x_0|\le r$,

$$|\Phi_f(x,y)-f(x_0)|\le \frac{\varepsilon}{2}+\frac{4My}{\pi r}$$

Le choix suivant assure à la fois $|x-x_0|\le r$ et un reste de taille au plus $\varepsilon/2$ pour $y\le\eta$.

$$\boxed{\eta=\min\left(r,\frac{\pi r\varepsilon}{8(M+1)}\right)}$$

Chaque point de l'ouvert qui tend vers $(x_0,0)$ finit dans ce voisinage, et sur l'axe la continuité est celle de $f$. On obtient ainsi **le prolongement continu $\overline{\Phi}_f$ sur $\overline{\Pi}_+$ de valeur $f(x)$ en $(x,0)$**.

> [!METHODE]
> Pour retrouver une valeur au bord, combiner la continuité locale de la donnée avec la décroissance de la masse hors de tout voisinage fixé de l'origine. Le même rayon doit contrôler le déplacement en $x$ et la largeur du voisinage d'intégration.

### Q9

> [!INDICATION]
> Reprendre la preuve de Q8 et identifier le seul choix qui dépend de $x_0$.

> [!INDICATION]
> Pour comparer deux points voisins, examiner leur hauteur minimale. Près de l'axe, les comparer à la valeur de $f$ en une même abscisse. Plus haut, utiliser Q7.

#### Solution

**a)** Pour la précision $\varepsilon/2$, l'uniforme continuité donne un $r>0$ tel que $|f(s)-f(x_0)|\le\varepsilon/2$ dès que $|s-x_0|\le 2r$, simultanément pour toutes les abscisses $x_0$. Le reste du calcul de Q8 ne dépend que de $r$, de $M$ et de $y$. Ainsi

$$\boxed{\eta=\min\left(r,\frac{\pi r\varepsilon}{8(M+1)}\right)}$$

**convient indépendamment de $x_0$.** En particulier, en prenant $x_0=x$, on a convergence uniforme de $\Phi_f(\cdot,y)$ vers $f$ lorsque $y$ décroît vers zéro.

**b)** Pour une précision finale $\varepsilon>0$, utilisons a) avec la précision $\varepsilon/2$ et notons $\eta$ le seuil obtenu. Son estimation est aussi valable pour $\overline{\Phi}_f$ en $y=0$, par continuité. Écrivons $d=|x-x'|+|y-y'|$ et supposons $d\le\eta/2$.

Si la plus petite des deux hauteurs est au plus $\eta/2$, l'autre est au plus $\eta$. De plus, $|x-x'|\le\eta$. Les deux points satisfont donc les conditions de a) avec l'abscisse de référence $x_0=x$. Chacune des valeurs de $\overline{\Phi}_f$ est à distance au plus $\varepsilon/2$ de $f(x)$, d'où

$$|\overline{\Phi}_f(x,y)-\overline{\Phi}_f(x',y')|\le\varepsilon$$

Si les deux hauteurs dépassent $\eta/2$, Q7 appliquée avec $a=\eta/2$ donne

$$|\overline{\Phi}_f(x,y)-\overline{\Phi}_f(x',y')|\le\frac{2M}{\eta}d$$

Dans les deux cas, on obtient la précision demandée en imposant $d\le\delta$, où

$$\delta=\min\left(\frac{\eta}{2},\frac{\varepsilon\eta}{2(M+1)}\right)$$

**Le prolongement $\overline{\Phi}_f$ est uniformément continu sur $\overline{\Pi}_+$.** La distance utilisée est équivalente à la distance euclidienne.

> [!PIEGE]
> Deux points voisins peuvent être de part et d'autre de la hauteur $\eta/2$. Le découpage par leur hauteur minimale permet de les traiter, car l'estimation de a) s'étend jusqu'à la hauteur $\eta$.

## Troisième partie

La translation dans l'intégrande fait apparaître les exponentielles complexes comme des fonctions sur lesquelles on peut calculer l'action du noyau. Pour les coefficients de Fourier, on utilisera le même calcul sous une intégrale sur une période.

### Q10

> [!INDICATION]
> Écrire $f(x-u)$ en utilisant la loi d'addition des exponentielles et isoler la dépendance en $x$.

> [!INDICATION]
> Insérer la forme obtenue dans l'équation harmonique. Pour fixer les constantes de l'équation différentielle en $y$, exploiter séparément le bornage et la valeur limite au bord.

#### Solution

**a)** Avec $u=x-t$, on a $e^{i\alpha(x-u)}=e^{i\alpha x}e^{-i\alpha u}$. Le facteur qui dépend de $x$ sort de l'intégrale.

$$\boxed{\Phi_f(x,y)=e^{i\alpha x}g(y)}$$

$$g(y)=\int_{\mathbb R}e^{-i\alpha u}K(u,y)\,\mathrm du$$

En particulier, $g(y)=\Phi_f(0,y)$, donc $g$ est de classe $\mathcal C^\infty$ pour $y>0$ d'après Q6.

**b)** En dérivant deux fois selon $x$, le facteur exponentiel se multiplie par $-\alpha^2$. En dérivant deux fois selon $y$, on obtient $e^{i\alpha x}g''(y)$. Comme le laplacien est nul et $e^{i\alpha x}$ est non nul,

$$\boxed{g''-\alpha^2g=0}$$

Les racines distinctes du polynôme caractéristique sont $\alpha$ et $-\alpha$. Ainsi $g(y)=A e^{\alpha y}+B e^{-\alpha y}$, avec $A,B$ complexes. La borne de Q5 s'applique à $g$. En multipliant par $e^{-\alpha y}$ et en faisant tendre $y$ vers $+\infty$, on obtient $A=0$. Puis Q8 en $x_0=0$ impose $\lim_{y\downarrow0}g(y)=f(0)$, donc $B=1$. Finalement,

$$\boxed{\Phi_f(x,y)=e^{i\alpha x-\alpha y}}$$

### Q11

> [!INDICATION]
> Comparer le dénominateur de $\psi$ à celui du noyau à hauteur $a$. Rapprocher cette intégrale de Q10 et examiner l'effet du signe de $p$.

> [!INDICATION]
> Dans la seconde intégrale, séparer les valeurs positives et négatives de $p$ pour retrouver sur chaque demi-droite une exponentielle dont le module décroît vers zéro.

#### Solution

La première intégrale est absolument convergente puisque le module de l'intégrande est $1/(x^2+a^2)$. La substitution $x\mapsto-x$ montre que $\psi$ est paire. Pour $p\ne0$, prenons $f(x)=e^{i|p|x}$ et calculons $\Phi_f(0,a)$ à l'aide de Q10. En raison du signe de l'exponentielle dans cette intégrale et de la parité de $\psi$, on a

$$\Phi_f(0,a)=\frac{a}{\pi}\psi(p)$$

Q10 donne $\Phi_f(0,a)=e^{-|p|a}$. Pour $p=0$, Q1 donne $\psi(0)=\pi/a$. Il vient, pour tout $p\in\mathbb R$,

$$\boxed{\psi(p)=\frac{\pi}{a}e^{-a|p|}}$$

Le second intégrande a donc un module intégrable. Après le changement $p\mapsto-p$ sur la demi-droite négative,

$$\int_{\mathbb R}e^{-ipy}\psi(p)\,\mathrm dp=\frac{\pi}{a}\left(\int_0^\infty e^{-(a+iy)p}\,\mathrm dp+\int_0^\infty e^{-(a-iy)p}\,\mathrm dp\right)$$

Dans les deux primitives, l'exponentielle tend vers zéro à l'infini, car $a>0$. On obtient ainsi

$$\int_{\mathbb R}e^{-ipy}\psi(p)\,\mathrm dp=\frac{\pi}{a}\left(\frac{1}{a+iy}+\frac{1}{a-iy}\right)$$

La somme des deux fractions a pour numérateur $2a$ et pour dénominateur $a^2+y^2$, d'où

$$\boxed{\int_{\mathbb R}e^{-ipy}\psi(p)\,\mathrm dp=\frac{2\pi}{a^2+y^2}}$$

> [!PIEGE]
> Garder les facteurs de normalisation du sujet. La première intégrale ne comporte aucun préfacteur et la seconde ne comporte aucun facteur $1/(2\pi)$.

### Q12

> [!INDICATION]
> Utiliser la représentation où $x$ apparaît dans $f(x-t)$. Après troncature en $t$, contrôler le reste par une borne indépendante de $x$.

> [!INDICATION]
> Une fois mises dans l'autre ordre, les intégrales font intervenir une translation de l'intervalle d'intégration en $x$. Repérer la fonction dont on intègre une période entière.

#### Solution

**a)** D'après Q5,

$$h(x)=\int_{\mathbb R} f(x-t)K(t,y_0)\,\mathrm dt$$

Dans cette représentation, remplacer $x$ par $x+2\pi$ laisse $f(x-t)$ inchangée pour tout $t$. **La fonction $h$ est $2\pi$-périodique.**

**b)** Pour $A>0$, posons

$$h_A(x)=\int_{-A}^A f(x-t)K(t,y_0)\,\mathrm dt$$

Dans la différence $h-h_A$, seuls interviennent les $t$ avec $|t|>A$. La borne $M=\|f\|_\infty$ est valable pour toutes les abscisses et $K(t,y_0)$ est au plus $y_0/(\pi t^2)$ sur cette queue. En intégrant, on obtient

$$\|h-h_A\|_\infty\le\frac{2M y_0}{\pi A}$$

Rappelons que le coefficient d'indice $n\in\mathbb Z$ est l'intégrale sur une période du produit par $e^{-inx}$, divisée par $2\pi$. Ce facteur exponentiel a pour module $1$, donc les coefficients de $h_A$ convergent vers ceux de $h$. Cela donne la formule intermédiaire demandée.

$$\widehat h(n)=\lim_{A\to+\infty}\frac{1}{2\pi}\int_0^{2\pi} e^{-inx}\left(\int_{-A}^A f(x-t)K(t,y_0)\,\mathrm dt\right)\mathrm dx$$

À $A$ fixé, la fonction des deux variables sous l'intégrale est continue sur le rectangle compact, donc uniformément continue. Approchons l'intégrale en $t$ par des sommes de Riemann sur $[-A,A]$. L'erreur tend vers zéro uniformément en $x$, grâce à cette uniforme continuité. En intégrant une telle somme en $x$, on obtient une somme de Riemann de la fonction continue

$$t\longmapsto K(t,y_0)\int_0^{2\pi}e^{-inx}f(x-t)\,\mathrm dx$$

Cette continuité résulte aussi de la continuité uniforme sur le rectangle. Le passage à la limite justifie l'échange des deux intégrations.

Pour calculer l'intégrale en $x$, posons $s=x-t$. Le facteur $e^{-inx}$ devient $e^{-int}e^{-ins}$ et la nouvelle intégrale va de $-t$ à $2\pi-t$. Le produit $e^{-ins}f(s)$ a pour période $2\pi$ car $n$ est entier. Son intégrale sur n'importe quel intervalle de longueur $2\pi$ est celle sur $[0,2\pi]$. Ainsi,

$$\frac{1}{2\pi}\int_0^{2\pi}e^{-inx}f(x-t)\,\mathrm dx=e^{-int}\widehat f(n)$$

En reportant, on a $\widehat{h_A}(n)=\widehat f(n)\int_{-A}^A e^{-int}K(t,y_0)\,\mathrm dt$. L'intégrale en $t$ converge absolument quand $A$ tend vers l'infini, par Q1. Avec $a=y_0$ et $p=-n$, Q11 donne

$$\int_{\mathbb R}e^{-int}K(t,y_0)\,\mathrm dt=e^{-|n|y_0}$$

On conclut que

$$\boxed{\widehat h(n)=e^{-|n|y_0}\widehat f(n)}$$

> [!METHODE]
> L'exponentielle issue de la translation doit garder le signe de la convention du coefficient de Fourier. La valeur absolue de l'indice apparaît ensuite dans le calcul de l'intégrale du noyau. L'indice $0$ est préservé et les modes non constants décroissent avec la hauteur.

## Quatrième partie

Les valeurs de $f$ sont petites loin de l'origine. On exploite cette petitesse pour isoler une contribution issue d'un intervalle borné, puis on étudie comment le point $(x,y)$ peut s'éloigner de cet intervalle.

### Q13

> [!INDICATION]
> Chercher d'abord l'uniforme continuité de $f$ sur $\mathbb R$ en associant le théorème de Heine et la petitesse de $f$ aux deux infinis.

#### Solution

La convergence vers zéro laisse $f$ bornée hors d'un intervalle compact. Sur ce compact, $f$ est bornée par continuité, donc $f\in E$. Pour établir l'uniforme continuité, fixons $\varepsilon>0$. Il existe $R>0$ tel que $|f(s)|\le\varepsilon/2$ si $|s|\ge R$. Le théorème de Heine assure l'uniforme continuité sur $[-R-1,R+1]$. Choisissons donc $\delta\in]0,1]$ tel que, sur ce compact, une distance au plus $\delta$ entre deux points assure une distance au plus $\varepsilon$ entre leurs images.

Soient $s,t$ à distance au plus $\delta$. Si au moins un des deux points appartient à $[-R,R]$, l'autre appartient à $[-R-1,R+1]$ puisque $\delta\le1$. Si les deux points sont hors de $[-R,R]$, le module de chacune des valeurs de $f$ est au plus $\varepsilon/2$. Dans tous les cas, $|f(s)-f(t)|\le\varepsilon$. La fonction $f$ est uniformément continue, et Q9b donne **l'uniforme continuité de $\overline{\Phi}_f$ sur $\overline{\Pi}_+$**.

> [!METHODE]
> Élargir le compact d'une marge fixe permet d'utiliser le même contrôle pour deux arguments proches, même lorsque l'un franchit son bord.

### Q14

> [!INDICATION]
> Scinder l'intégrale selon que la valeur de $f(t)$ est dans une zone où elle est uniformément petite ou dans un intervalle borné.

> [!INDICATION]
> Sur l'intervalle borné, chercher deux majorants du noyau. Pour une grande hauteur, exploiter le terme $y^2$ du dénominateur. Pour une grande abscisse, comparer le dénominateur à un multiple de $y|x-t|$.

#### Solution

Fixons $\varepsilon>0$ et choisissons $R>0$ tel que $|f(t)|\le\varepsilon/2$ pour $|t|\ge R$. Posons

$$B=\int_{-R}^R |f(t)|\,\mathrm dt$$

À toute hauteur $y>0$, la contribution de $|t|>R$ est de module au plus $\varepsilon/2$, grâce à la masse unité de $K(x-t,y)$. On estime maintenant l'intégrale sur $[-R,R]$ en fonction de la position de $(x,y)$.

**Si $y$ est grand.** La borne $s^2+y^2\ge y^2$ donne

$$K(s,y)\le\frac{1}{\pi y}$$

La contribution de $[-R,R]$ a donc un module au plus $B/(\pi y)$, uniformément en $x$.

**Si $|x|$ est grand.** La positivité de $(|s|-y)^2$ donne $s^2+y^2\ge2|s|y$. Pour $s\ne0$,

$$K(s,y)\le\frac{1}{2\pi|s|}$$

Si $|x|>R$ et $|t|\le R$, on a $|x-t|\ge |x|-R$. Le module de la contribution de l'intervalle est alors au plus $B/(2\pi(|x|-R))$, uniformément pour $y>0$.

Il suffit donc de demander que chacune de ces bornes soit au plus $\varepsilon/2$ dans la région correspondante. Les choix suivants conviennent pour tout $B\ge0$.

$$\boxed{a=1+\frac{2B}{\pi\varepsilon}}$$

$$\boxed{u=R+1+\frac{B}{\pi\varepsilon}}$$

Pour $y=0$, seule la condition $|x|\ge u$ peut s'appliquer avec ce choix de $a$. Alors $\overline{\Phi}_f(x,0)=f(x)$ et $|f(x)|\le\varepsilon/2$ puisque $u>R$. **Le module du prolongement est au plus $\varepsilon$ si $y\ge a$ ou $|x|\ge u$, dans tout le demi-plan fermé.**

> [!PIEGE]
> La borne qui contient $|x|$ doit rester valable quelle que soit la hauteur. Le facteur $y$ s'élimine dans la majoration par $1/(2\pi|s|)$.

### Q15

> [!INDICATION]
> Repérer la région où les deux conditions de Q14 échouent et y borner $|x|+y$.

#### Solution

Pour $\varepsilon>0$, choisissons $a,u$ comme en Q14. Les deux inégalités simultanées $y<a$ et $|x|<u$ impliquent $|x|+y<u+a$. Dès que $|x|+y\ge u+a$, au moins une condition de Q14 est donc satisfaite, ce qui entraîne $|\overline{\Phi}_f(x,y)|\le\varepsilon$. On a établi, dans $\overline{\Pi}_+$,

$$\boxed{\lim_{|x|+y\to+\infty}\overline{\Phi}_f(x,y)=0}$$

Le même seuil vaut, par exemple, pour une suite où une seule coordonnée diverge ou pour une suite où les deux coordonnées contribuent à l'éloignement.

### Q16

> [!INDICATION]
> La majoration de Q5 est toujours disponible. Pour la borne inverse, regarder ce que l'on peut approcher avec des points du demi-plan ouvert très proches de l'axe.

#### Solution

Q5b donne $\|\Phi_f\|_F\le\|f\|_\infty$. Pour tout $x$ fixé, la continuité au bord établie en Q8 donne

$$\lim_{y\downarrow0}|\Phi_f(x,y)|=|f(x)|$$

Les points utilisés pour cette limite appartiennent à $\Pi_+$, donc les valeurs $|\Phi_f(x,y)|$ sont toutes au plus $\|\Phi_f\|_F$. On en déduit $|f(x)|\le\|\Phi_f\|_F$ pour chaque $x$, puis $\|f\|_\infty\le\|\Phi_f\|_F$ en prenant le supremum. Ainsi

$$\boxed{\|\Phi_f\|_F=\|f\|_\infty}$$

Cette égalité vaut pour toute $f\in E$. Comme $E_0$ contient une fonction non nulle, par exemple $x\mapsto e^{-x^2}$, le quotient des normes vaut $1$ pour toute donnée non nulle de $E_0$. **La norme de $f\mapsto\Phi_f$ de $E_0$ dans $F$ vaut $1$.**

> [!METHODE]
> Pour minorer un supremum sur l'ouvert, on peut comparer à une valeur limite au bord. Ici, le retour à la donnée par continuité récupère sa norme entière.

## Bilan

- Pour établir la régularité d'une intégrale impropre, travailler sur des compacts du domaine du paramètre. Ici, la borne de degré laisse deux puissances au dénominateur à chaque ordre, ce qui maintient l'intégrabilité.
- Pour contrôler la trace d'une convolution, exploiter la masse unité, puis scinder l'intégrale en une zone de continuité et une queue de petite masse. Le passage de la continuité à l'uniforme continuité de $f$ rend le seuil indépendant du point du bord.
- Pour analyser un mode de Fourier, factoriser l'exponentielle avec le changement de variable naturel de la convolution. L'harmonicité donne ensuite une équation différentielle, le bornage fixe le comportement en hauteur et la trace fixe la valeur initiale.
- Pour une donnée qui décroît à l'infini, isoler un intervalle contenant la partie significative de la donnée. L'estimation du noyau doit alors être uniforme dans la coordonnée que l'on laisse libre.
