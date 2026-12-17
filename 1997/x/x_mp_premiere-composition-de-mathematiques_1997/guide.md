# X MP — Première composition de mathématiques 1997 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures et se compose sans calculatrice. Elle construit deux intégrales en valeur principale sur des fonctions höldériennes. Dans les deux cas, le noyau est singulier au point où l'on voudrait intégrer. L'idée commune consiste à soustraire la valeur de la fonction en ce point, puis à traiter séparément la contribution du terme constant.

- La première partie (Q1–Q4) établit les propriétés de l'espace $E_\alpha$. Elle mobilise les accroissements finis, la comparaison de puissances et la complétude pour la convergence uniforme.
- La deuxième partie (Q5–Q6) construit l'opérateur périodique $T$ et étudie sa continuité, ses dérivées et sa moyenne. Le point délicat est le passage d'une période à l'autre dans l'estimation höldérienne.
- La troisième partie (Q7–Q8) étudie les intégrales de $\sin t/t$ sur des demi-périodes, puis les coefficients de Fourier de $T(f)$. L'orthogonalité et la convergence normale permettent de retrouver des propriétés de la fonction à partir de ces coefficients.
- La quatrième partie (Q9–Q12) reprend la construction sur un intervalle quelconque. Les bornes du domaine d'intégration font apparaître un logarithme dont on doit vérifier l'intégrabilité.

Q1 à Q3, Q6 et Q9 sont de bons points d'entrée. Dans Q5 et Q11, conserver la première majoration obtenue pour la partie tronquée évite de refaire la preuve de convergence à chaque étape. Garder du temps pour Q8d–e, où il faut justifier la reconstruction de la fonction avant de dériver ses séries.

## Première partie

**Rappel de cours.** Une fonction $\alpha$-höldérienne est une fonction dont les accroissements en module sont bornés par une constante fois $|x-y|^\alpha$. Une borne sur les accroissements entraîne la continuité. Pour comparer deux exposants sur un intervalle borné, on peut utiliser le diamètre $b-a$. Pour prouver qu'un espace normé est complet, on part d'une suite de Cauchy et on vérifie que sa limite appartient bien à l'espace, puis que la convergence a lieu pour la norme considérée.

### Q1

> [!INDICATION]
> Partager le segment entre deux points fixés en morceaux égaux et sommer les majorations des accroissements. Regarder la puissance du nombre de morceaux.

#### Solution

Soient $x,y\in I$ avec $x<y$. On partage $[x,y]$ en $N$ segments de même longueur. En sommant les accroissements de $f\in E_\alpha$, on obtient

$$|f(y)-f(x)|\leq K_\alpha(f)(y-x)^\alpha N^{1-\alpha}.$$

Si $\alpha>1$, le majorant tend vers zéro. Réciproquement, une fonction constante satisfait l'inégalité de Hölder avec la constante nulle. **Pour $\alpha>1$, l'espace $E_\alpha$ est celui des fonctions constantes.**

> [!METHODE]
> Lorsque l'estimation d'un accroissement contient une puissance supérieure à un, découper le segment réduit le coût de chaque morceau plus vite que le nombre de morceaux n'augmente. La même preuve fonctionne pour une fonction à valeurs dans un espace normé.

### Q2

> [!INDICATION]
> **a)** Intégrer la dérivée le long d'un segment et comparer une distance à une puissance de cette distance sur un intervalle borné. Pour la seconde inclusion, revenir directement à la définition de la continuité.

> [!INDICATION]
> **b)** Chercher une puissance d'une distance à un point intérieur où la dérivée pourrait diverger. Pour l'estimation de Hölder, comparer des accroissements de même longueur à des positions différentes.

#### Solution

**a)** Posons $L=b-a$. Soit $f\in C^1(I)$. L'intégration de $f'$ entre $x$ et $y$ donne

$$|f(y)-f(x)|\leq \|f'\|_\infty L^{1-\alpha}|y-x|^\alpha.$$

Pour $f\in E_\alpha$, la majoration höldérienne assure la continuité en tout point. **On a donc $C^1(I)\subset E_\alpha\subset C^0(I)$.** La seconde inclusion est stricte. En effet, $(x-a)^{\alpha/2}$ est continue. Son quotient de Hölder entre $a$ et $a+h$ vaut $h^{-\alpha/2}$ et diverge lorsque la distance tend vers zéro.

**b)** Fixons $0<\gamma<1$ et $u\geq v\geq 0$. Posons $h=u-v$.

L'intégrale de $\gamma t^{\gamma-1}$ sur $[v,v+h]$ est majorée par son intégrale sur $[0,h]$, car cet intégrande est décroissant. En échangeant $u$ et $v$ si besoin, on obtient

$$|u^\gamma-v^\gamma|\leq |u-v|^\gamma.$$

Prenons $c\in(a,b)$ et $f(x)=|x-c|^\alpha$. L'inégalité précédente et l'inégalité triangulaire inverse donnent $K_\alpha(f)\leq 1$.

Pour $h>0$ assez petit, le taux d'accroissement en $c$ vaut $h^{\alpha-1}$. Il tend vers $+\infty$ quand $h\to 0^+$. **Cette fonction est dans $E_\alpha\setminus C^1(I)$.**

### Q3

> [!INDICATION]
> Factoriser la puissance de la distance associée à l'exposant le plus grand. Pour distinguer les espaces, tester la fonction de Q2 lorsque l'un des deux points se rapproche de l'endroit où elle a un angle.

#### Solution

Pour $f\in E_\beta$, on majore $|x-y|^{\beta-\alpha}$ par $L^{\beta-\alpha}$, ce qui donne

$$K_\alpha(f)\leq L^{\beta-\alpha}K_\beta(f).$$

La fonction $f(x)=|x-c|^\alpha$ de Q2 appartient à $E_\alpha$.

Calculons le quotient höldérien d'exposant $\beta$ entre $c$ et $c+h$. Pour un incrément positif, il vaut $h^{\alpha-\beta}$ et devient arbitrairement grand. **L'inclusion $E_\beta\subset E_\alpha$ est stricte.**

> [!METHODE]
> Pour tester une condition de Hölder, un seul couple de points qui se rapproche et produit un quotient non borné suffit à réfuter l'appartenance. Pour la vérifier, la constante doit convenir à tous les couples.

### Q4

> [!INDICATION]
> Pour la partie norme, écrire la constante optimale comme un supremum de quotients. Pour la complétude, commencer par la convergence dans la norme que domine $\|\cdot\|_\alpha$.

> [!INDICATION]
> Dans l'estimation de Cauchy appliquée à deux indices, garder deux points $x,y$ fixés pendant que l'un des indices tend vers l'infini.

#### Solution

La constante optimale s'écrit

$$K_\alpha(f)=\sup_{\substack{x,y\in I\\x\ne y}}\frac{|f(x)-f(y)|}{|x-y|^\alpha}.$$

Cette expression donne l'homogénéité et la sous-additivité de $K_\alpha$. Sa somme avec la norme uniforme est donc une norme.

$$\|f\|_\alpha=\|f\|_\infty+K_\alpha(f).$$

Soit $(f_j)$ une suite de Cauchy pour $\|\cdot\|_\alpha$. Elle converge uniformément vers une fonction continue $f$. Pour tout $\eta>0$, il existe $J$ tel que, pour $j,\ell\geq J$,

$$|(f_j-f_\ell)(x)-(f_j-f_\ell)(y)|\leq \eta |x-y|^\alpha.$$

On fait tendre $\ell$ vers l'infini pour chaque couple $(x,y)$. La même majoration donne $K_\alpha(f_j-f)\leq\eta$. Cela prouve que $f_j-f$ appartient à $E_\alpha$.

Ainsi $f\in E_\alpha$, et la convergence uniforme jointe à cette majoration donne $\|f_j-f\|_\alpha\to 0$. **L'espace $E_\alpha$ est complet.**

> [!PIEGE]
> La convergence uniforme ne suffit pas pour conclure à la convergence en norme de Hölder. C'est l'estimation sur les différences $f_j-f_\ell$, avec une constante indépendante des points, qui permet de contrôler le second terme de la norme après passage à la limite.

## Deuxième partie

**Rappel de cours.** L'intégrale d'une fonction impaire sur un domaine symétrique est nulle. La puissance $|y|^{\alpha-1}$ est intégrable au voisinage de zéro parce que $\alpha>0$. Une limite uniforme de fonctions continues est continue, et l'intégration sur un intervalle de longueur finie préserve la convergence uniforme. Ces faits permettent de travailler d'abord avec un noyau tronqué, où la singularité est exclue.

### Q5

> [!INDICATION]
> **a)–b)** Traiter le passage éventuel par un raccordement de période. Utiliser ensuite la symétrie de la troncature pour retirer au numérateur une quantité indépendante de $y$. Majorer l'intégrale sur le petit intervalle omis.

> [!INDICATION]
> **c)–d)** Pour la norme, intégrer le majorant de **a)** sur tout l'intervalle. Pour les dérivées, écrire le quotient d'accroissement sous forme intégrale à l'aide du théorème fondamental de l'analyse.

#### Solution

**a)** On prolonge $f\in F_\alpha$ par périodicité. Pour $|y|\leq\pi$, le segment entre $x-y$ et $x$ franchit au plus un raccordement.

S'il le franchit, on applique l'inégalité de Hölder aux deux longueurs $u$ et $v$. La concavité donne $u^\alpha+v^\alpha\leq 2^{1-\alpha}(u+v)^\alpha$. Les valeurs de $f$ coïncident au raccordement. Dans tous les cas, avec $H=2^{1-\alpha}K_\alpha(f)$,

$$|f(x-y)-f(x)|\leq H|y|^\alpha.$$

Pour $0<\varepsilon<\pi$, l'opérateur tronqué est

$$T_\varepsilon(f)(x)=\int_{[-\pi,-\varepsilon]\cup[\varepsilon,\pi]}\frac{f(x-y)}{y}\,dy.$$

L'intégrale de $1/y$ sur ce domaine symétrique s'annule. On peut donc y remplacer $f(x-y)$ par $\varphi_x(y)=f(x-y)-f(x)$. Le quotient est dominé en module par $H|y|^{\alpha-1}$, qui est intégrable. Ainsi

$$\boxed{T(f)(x)=\int_{-\pi}^{\pi}\frac{f(x-y)-f(x)}{y}\,dy}.$$

L'intégrale est absolument convergente. En effet, de chaque côté de zéro, l'exposant $\alpha-1$ est strictement supérieur à $-1$. Le même calcul sur l'intervalle omis donne l'estimation uniforme

$$\|T(f)-T_\varepsilon(f)\|_\infty\leq \frac{2H}{\alpha}\varepsilon^\alpha.$$

**b)** Chaque $T_\varepsilon(f)$ est continue et périodique par intégration sur les intervalles tronqués. La convergence uniforme donne **une fonction $T(f)$ continue et $2\pi$-périodique**.

**c)** La formule de **a)** est linéaire en $f$. En intégrant le majorant sur $[-\pi,\pi]$, on trouve

$$\|T(f)\|_\infty\leq \frac{2^{2-\alpha}\pi^\alpha}{\alpha}K_\alpha(f).$$

Pour $F_\alpha$ muni de $\|\cdot\|_\alpha$, on en déduit

$$\boxed{\|T\|_{F_\alpha\to C^0(I)}\leq \frac{2^{2-\alpha}\pi^\alpha}{\alpha}}.$$

**d)** Pour $f\in C^k(\mathbb R)$, l'intégrande de **a)** s'écrit, pour $y\ne 0$,

$$\frac{f(x-y)-f(x)}{y}=-\int_0^1 f'(x-ty)\,dt.$$

Cette dernière expression est définie aussi pour $y=0$. Ses dérivées en $x$ jusqu'à l'ordre $k-1$ sont continues, par dérivation sous l'intégrale sur $[0,1]$. On peut donc aussi dériver sous l'intégrale en $y$ sur $[-\pi,\pi]$.

Pour tout $0\leq m\leq k-1$, la dérivée $f^{(m)}$ est périodique et de classe au moins $C^1$. Elle appartient donc à $F_\alpha$ sur $I$. On obtient

$$\boxed{(T(f))^{(m)}=T(f^{(m)})}.$$

En particulier, $T(f)$ est de classe $C^{k-1}$ sur $\mathbb R$.

> [!PIEGE]
> Une majoration de Hölder connue sur $[-\pi,\pi]$ doit être justifiée à nouveau lorsque les deux arguments du prolongement sont situés de part et d'autre d'un raccordement. Par exemple, on peut avoir $x=\pi-h$ et $x-y=\pi+h$ avec $h>0$ petit. Les valeurs terminales égales permettent de passer par la jonction et de garder une estimation en fonction de $2h$.

### Q6

> [!INDICATION]
> Calculer la moyenne de l'opérateur tronqué en intégrant d'abord en $x$. Se demander ce que change une translation lorsqu'on intègre une fonction périodique sur une période entière.

#### Solution

Pour $\varepsilon$ fixé, on inverse les intégrations en $x$ et $y$ sur les rectangles tronqués. L'intégrande est continu sur chacun de ces rectangles, où les sommes de Riemann dans une variable convergent uniformément par rapport à l'autre.

Par périodicité, l'intégrale de $x\mapsto f(x-y)$ sur $[-\pi,\pi]$ est indépendante de $y$. Son produit avec l'intégrale du noyau impair sur le domaine tronqué est nul. Le passage à la limite est permis par la convergence uniforme de Q5. Ainsi

$$\boxed{\int_{-\pi}^{\pi}T(f)(x)\,dx=0}.$$

> [!METHODE]
> Après intégration en $x$, chacun des deux termes de la troncature donne une intégrale sur un rectangle compact. Inverser les intégrations à ce stade permet de conclure par un passage à la limite justifié en norme uniforme.

## Troisième partie

**Rappel de cours.** Les exponentielles $e^{inx}$ sont orthogonales pour le produit scalaire intégral sur une période. Soit $g$ de classe $C^1$ et périodique sur $\mathbb R$. Une intégration par parties transforme la dérivation en multiplication du coefficient de fréquence $n$ par $in$. Pour retrouver une fonction par une série, il faut établir séparément la convergence de cette série et l'identification de sa somme.

On conserve la convention de l'énoncé pour les coefficients de Fourier, sans facteur de normalisation.

$$c_n(g)=\int_{-\pi}^{\pi}e^{-inx}g(x)\,dx.$$

Pour tout entier $n\geq 0$, on note

$$\lambda_n=\int_0^{n\pi}\frac{\sin t}{t}\,dt.$$

### Q7

> [!INDICATION]
> Découper l'intégrale en demi-périodes. Ramener les contributions en valeur absolue à des intégrales avec le même numérateur sur $[0,\pi]$. Grouper les termes consécutifs de deux façons selon la parité de l'indice.

#### Solution

Notons $u_j$ l'intégrale de $|\sin t|/t$ sur $[j\pi,(j+1)\pi]$. Par translation,

$$u_j=\int_0^\pi\frac{\sin t}{j\pi+t}\,dt.$$

Ces nombres sont strictement positifs et strictement décroissants. Les demi-périodes de $\sin t$ donnent, pour $p\geq 1$,

$$\lambda_{2p}=\sum_{j=0}^{p-1}(u_{2j}-u_{2j+1}).$$

$$\lambda_{2p+1}=u_0-\sum_{j=1}^{p}(u_{2j-1}-u_{2j}).$$

Les sommes paires sont au moins égales à $\lambda_2>0$ et les sommes impaires d'indice au moins trois sont strictement inférieures à $\lambda_1$. Chaque somme paire est strictement inférieure à la somme impaire précédente, et chaque somme impaire d'indice au moins trois est strictement supérieure à la somme paire précédente. **Ainsi, pour $n>1$, on a $0<\lambda_n<\lambda_1$.** On retient également, pour tout $n\geq 1$, la minoration par $\lambda_2$, qui est strictement positif.

> [!METHODE]
> Dans une somme alternée de termes positifs décroissants, les sommes partielles paires croissent et les sommes partielles impaires décroissent, en comptant le nombre de termes. La première somme paire donne ici une borne uniforme utile quand on divise par un multiplicateur.

### Q8

> [!INDICATION]
> **a)** Dans le coefficient de l'opérateur tronqué, isoler l'intégrale en $x$ puis translater la variable. Utiliser la parité des parties réelle et imaginaire du noyau obtenu.

> [!INDICATION]
> **b)–c)** Regarder quelles fréquences peuvent subsister si $T(f)=0$. Relier les coefficients à la fonction au moyen d'une approximation trigonométrique. Pour la norme, appliquer Pythagore aux projections sur un nombre fini de fréquences.

> [!INDICATION]
> **d)–e)** Intégrer par parties jusqu'à l'ordre $k$. Cauchy–Schwarz avec la suite $(1/|n|)_{n\ne0}$ permet d'étudier une série dont le poids correspond à l'ordre $k-1$. Chercher une borne uniforme sur le multiplicateur, puis sur son inverse pour les fréquences non nulles.

#### Solution

**a)** Pour $n\in\mathbb Z$, le changement de variable $u=x-y$ et la périodicité donnent

$$\int_{-\pi}^{\pi}e^{-inx}f(x-y)\,dx=e^{-iny}c_n(f).$$

On applique cette identité au calcul de $c_n(T_\varepsilon(f))$ par inversion des intégrales tronquées. La contribution de $\cos(ny)/y$ s'annule par imparité. Celle de $-i\sin(ny)/y$, paire, vaut

$$c_n(T_\varepsilon(f))=-2i\,c_n(f)\int_\varepsilon^\pi\frac{\sin(ny)}{y}\,dy.$$

En passant à la limite et en changeant de variable $t=|n|y$ pour $n\ne0$, on obtient

$$\boxed{c_n(T(f))=-2i\,\operatorname{sgn}(n)\lambda_{|n|}c_n(f)}.$$

Cette formule s'applique à $n=0$ avec $\operatorname{sgn}(0)=0$.

**b)** Établissons d'abord la densité en norme uniforme des polynômes trigonométriques parmi les fonctions continues $2\pi$-périodiques. Pour $N\geq 1$, posons

$$K_N(t)=\frac1N\left|\sum_{j=0}^{N-1}e^{ijt}\right|^2.$$

C'est un polynôme trigonométrique positif ou nul, d'intégrale $2\pi$ sur $[-\pi,\pi]$ par orthogonalité des exponentielles. Pour $0<\delta<\pi$ et $\delta\leq |t|\leq\pi$, la formule de la somme géométrique donne

$$K_N(t)\leq\frac{1}{N\sin^2(\delta/2)}.$$

Pour une fonction continue périodique $g$, définissons

$$p_N(x)=\frac{1}{2\pi}\int_{-\pi}^{\pi}K_N(t)g(x-t)\,dt.$$

Le développement de $K_N$ fait intervenir les fréquences $j-\ell$ pour $0\leq j,\ell<N$. Pour un terme $e^{int}$ du noyau, posons $u=x-t$ dans l'intégrale. La périodicité permet de ramener cette intégrale sur $[-\pi,\pi]$.

Ce terme fournit alors $e^{inx}c_n(g)$ à un facteur constant près. Ainsi $p_N$ est un polynôme trigonométrique de degré au plus $N-1$.

Pour majorer $|p_N(x)-g(x)|$, on intègre $K_N(t)|g(x-t)-g(x)|/(2\pi)$.

Sur $|t|<\delta$, on majore l'accroissement $|g(x-t)-g(x)|$ par le module de continuité uniforme à la distance $\delta$. L'intégrale de $K_N/(2\pi)$ vaut $1$, ce qui rend la contribution de cette zone arbitrairement petite dès le choix de $\delta$.

Sur le complément, la contribution tend uniformément vers zéro par la borne sur $K_N$. Ainsi $p_N\to g$ uniformément. En particulier, une fonction continue périodique dont tous les coefficients sont nuls est identiquement nulle.

Si $T(f)=0$, Q7 et **a)** donnent $c_n(f)=0$ pour $n\ne 0$. On applique l'unicité à $f-c_0(f)/(2\pi)$. Réciproquement, les constantes annulent le numérateur de la formule de Q5. **Le noyau de $T$ est l'espace des fonctions constantes.**

**c)** Dans la norme $\|\cdot\|_2$ de l'énoncé, les exponentielles $e^{inx}/\sqrt{2\pi}$ forment une famille orthonormée.

La projection sur les fréquences $|n|\leq N$ minimise l'erreur sur ce sous-espace pour la norme $\|\cdot\|_2$. Les polynômes $p_N$ de **b)**, de degré au plus $N$, approchent uniformément la fonction $g$. La projection converge donc vers $g$ en norme quadratique. Le théorème de Pythagore donne alors

$$\|g\|_2^2=\frac{1}{2\pi}\sum_{n\in\mathbb Z}|c_n(g)|^2.$$

D'après **a)** et Q7, $|c_n(T(f))|\leq 2\lambda_1|c_n(f)|$ pour tout $n$. En appliquant l'identité à $T(f)$ et à $f$, on trouve

$$\boxed{\|T(f)\|_2\leq 2\lambda_1\|f\|_2}.$$

L'égalité est atteinte pour $f(x)=e^{ix}$.

**d)** Soient $g$ et $h$ continues et périodiques. On suppose $g$ de classe $C^k$ pour $k\geq 1$.

Supposons qu'il existe $M>0$ tel que $|c_n(h)|\leq M|c_n(g)|$ pour $n\ne 0$. Les intégrations par parties sans terme de bord donnent

$$c_n(g^{(k)})=(in)^k c_n(g).$$

L'identité de **c)** appliquée à $g^{(k)}$ et Cauchy–Schwarz donnent

$$\sum_{n\ne 0}|n|^{k-1}|c_n(h)|\leq M\left(\sum_{n\ne 0}|c_n(g^{(k)})|^2\right)^{1/2}\left(\sum_{n\ne 0}\frac{1}{n^2}\right)^{1/2}.$$

Le premier facteur est fini car $g^{(k)}$ est continue et périodique. Le second l'est par le critère des séries de Riemann. Le terme $1/|n|$ provient de la différence entre l'ordre $k$ des intégrations par parties et l'ordre $k-1$ de la dérivée recherchée.

La série de terme général $c_n(h)e^{inx}/(2\pi)$, ainsi que les séries dérivées jusqu'à l'ordre $k-1$, convergent normalement.

En effet, pour une fréquence non nulle et un ordre $m$ au plus égal à $k-1$, le terme dérivé est majoré en module par $|n|^{k-1}|c_n(h)|/(2\pi)$. La fréquence nulle apporte une constante. La somme de la série est donc de classe $C^{k-1}$. Par intégration terme à terme et orthogonalité, ses coefficients sont ceux de $h$. L'unicité de **b)** assure qu'elle égale $h$.

Avec $g=f$ et $h=T(f)$, on peut prendre $M=2\lambda_1$ par **a)**. Cela prouve la régularité demandée. Pour $0\leq m\leq k-1$, les coefficients de $(T(f))^{(m)}$ et de $T(f^{(m)})$ coïncident par intégration par parties et par **a)**. L'unicité redonne

$$\boxed{(T(f))^{(m)}=T(f^{(m)})}.$$

**e)** Supposons que $T(f)$ soit de classe $C^k$. On prend cette fois $g=T(f)$ et $h=f$. La minoration de Q7 permet, pour $n\ne 0$, d'écrire

$$|c_n(f)|\leq \frac{1}{2\lambda_2}|c_n(T(f))|.$$

L'argument de **d)** s'applique et **$f$ est de classe $C^{k-1}$ sur $\mathbb R$**.

> [!PIEGE]
> Le coefficient $c_n$ est une intégrale brute. Le facteur $1/(2\pi)$ intervient donc dans la série qui représente la fonction, et dans l'identité donnant le carré de la norme. La fréquence zéro doit être écartée lorsqu'on divise par le multiplicateur.

## Quatrième partie

**Rappel de cours.** Pour montrer la continuité d'une intégrale à bornes variables, on peut soit comparer les domaines d'intégration, soit paramétrer chaque segment sur un intervalle fixe. Pour l'intégrabilité à une extrémité, les primitives usuelles et la limite $t\log t\to 0$ lorsque $t\to0^+$ suffisent à traiter une singularité logarithmique.

Pour $x\in(a,b)$, on travaille avec $0<\varepsilon<\min(x-a,b-x)$. À $\varepsilon$ fixé, le domaine correspondant est $D_\varepsilon=(a+\varepsilon,b-\varepsilon)$. Notons $J_\varepsilon(x)=[a,x-\varepsilon]\cup[x+\varepsilon,b]$. Les définitions de l'énoncé s'écrivent

$$S_\varepsilon(f)(x)=\int_{J_\varepsilon(x)}\frac{f(y)}{y-x}\,dy.$$

$$A_\varepsilon(x)=\int_{J_\varepsilon(x)}\frac{f(y)-f(x)}{y-x}\,dy.$$

$$B_\varepsilon(x)=S_\varepsilon(f)(x)-A_\varepsilon(x).$$

### Q9

> [!INDICATION]
> Sortir le terme constant en $y$ et écrire les valeurs de la primitive séparément sur les deux segments.

#### Solution

Dans $B_\varepsilon(x)$, le numérateur des deux intégrales se réduit à la constante $f(x)$. Une primitive de $1/(y-x)$ est $\log|y-x|$. Les contributions en $\log\varepsilon$ s'annulent, d'où

$$\boxed{B_\varepsilon(x)=f(x)\log\frac{b-x}{x-a}}.$$

### Q10

> [!INDICATION]
> Translater l'origine au point singulier. Comparer ensuite les morceaux communs et les morceaux déplacés des intervalles lorsque $x$ varie en gardant $\varepsilon$ fixe.

#### Solution

On pose $u=y-x$ dans les deux intégrales définissant $A_\varepsilon(x)$. Les intervalles deviennent $[a-x,-\varepsilon]$ et $[\varepsilon,b-x]$.

Sur les parties communes des intervalles associés à $x$ et $x'$ dans $D_\varepsilon$, l'inégalité de Hölder donne

$$\left|\frac{f(x'+u)-f(x')}{u}-\frac{f(x+u)-f(x)}{u}\right|\leq \frac{2K_\alpha(f)}{\varepsilon}|x'-x|^\alpha.$$

Sur les parties restantes de longueur totale $2|x'-x|$, l'intégrande est majoré en module par $2\|f\|_\infty/\varepsilon$. Ces deux contributions tendent vers zéro quand $x'\to x$. **Ainsi $A_\varepsilon$ est continue sur $D_\varepsilon$.**

> [!METHODE]
> Une autre preuve consiste à paramétrer affinement chaque intervalle d'intégration par $t\in[0,1]$. Les deux intégrandes ainsi obtenus, facteurs de longueur compris, sont continus en $(x,t)$ puisque le dénominateur reste à distance au moins $\varepsilon$ de zéro. La continuité de l'intégrale dépendant de $x$ suit sur cet intervalle fixe.

### Q11

> [!INDICATION]
> Utiliser l'hypothèse de Hölder pour majorer l'intégrande près de $y=x$. Pour l'erreur de troncature, isoler la dépendance en $\varepsilon$ et regarder si la borne dépend aussi de $x$.

#### Solution

Le quotient $(f(y)-f(x))/(y-x)$ est dominé en module, au voisinage de $x$, par $K_\alpha(f)|y-x|^{\alpha-1}$. On peut donc poser

$$\boxed{A(x)=\int_a^b\frac{f(y)-f(x)}{y-x}\,dy}.$$

L'intégrale est absolument convergente. Pour $x\in D_\varepsilon$, on majore l'erreur par l'intégrale de ce majorant entre $x-\varepsilon$ et $x+\varepsilon$,

$$|A(x)-A_\varepsilon(x)|\leq \frac{2K_\alpha(f)}{\alpha}\varepsilon^\alpha.$$

Tout compact de $(a,b)$ est contenu dans $D_\varepsilon$ pour $\varepsilon$ assez petit. **La convergence y est uniforme, et $A$ est continue sur $(a,b)$.**

> [!PIEGE]
> L'erreur est uniforme sur l'ensemble où la troncature est définie, mais cet ensemble dépend de $\varepsilon$. Pour appliquer le théorème de continuité de la limite uniforme, on fixe d'abord un compact de $(a,b)$, puis on prend toutes les troncatures assez petites pour y être définies.

### Q12

> [!INDICATION]
> Réunir les résultats de Q9 et Q11. Pour l'intégrabilité, distinguer le comportement du quotient höldérien de celui du logarithme aux deux extrémités.

> [!INDICATION]
> Ramener le logarithme de rapport à l'intervalle $(0,1)$. Exploiter la symétrie de sa valeur absolue, puis associer les deux contributions à $\|f\|_\infty$ et à $K_\alpha(f)$.

#### Solution

D'après Q9 et Q11, la limite est

$$\boxed{S(f)(x)=A(x)+f(x)\log\frac{b-x}{x-a}}.$$

La différence $S_\varepsilon(f)-S(f)$ coïncide avec $A_\varepsilon-A$ sur $D_\varepsilon$, avec la majoration uniforme de Q11. En particulier, la convergence est localement uniforme sur $(a,b)$.

Posons $L=b-a$. En intégrant le majorant de Q11 sur tout $[a,b]$ de part et d'autre de $x$, on trouve

$$|A(x)|\leq \frac{K_\alpha(f)}{\alpha}\big((x-a)^\alpha+(b-x)^\alpha\big).$$

Ainsi

$$\int_a^b |A(x)|\,dx\leq \frac{2L^{\alpha+1}}{\alpha(\alpha+1)}K_\alpha(f).$$

Pour le terme logarithmique, on pose $t=(x-a)/L$ et on utilise la symétrie autour de $t=1/2$. La fonction $-(1-t)\log(1-t)-t\log t$ a pour dérivée $\log((1-t)/t)$ et pour limite zéro en $0$. On en déduit

$$\int_a^b\left|\log\frac{b-x}{x-a}\right|\,dx=2L\log 2.$$

La fonction $f$ est bornée jusqu'aux extrémités. Même si les valeurs de $f$ aux extrémités sont non nulles, les deux calculs donnent un majorant intégrable de $|S(f)(x)|$ sur tout $(a,b)$. Ainsi $S(f)$ est absolument intégrable sur $(a,b)$. Par l'inégalité triangulaire, on obtient

$$\left|\int_a^b S(f)(x)\,dx\right|\leq C\|f\|_\alpha$$

avec

$$\boxed{C=\max\left\{\frac{2L^{\alpha+1}}{\alpha(\alpha+1)},\,2L\log 2\right\}}.$$

## Bilan

- **Contrôler une singularité.** Repérer le terme qui s'annule au point singulier et quantifier son ordre d'annulation. Ici, l'accroissement de la fonction compense la singularité et ramène le problème à l'intégration d'une puissance. Q5 et Q11 utilisent ce même calcul pour estimer l'erreur de troncature.
- **Exploiter une invariance par translation.** Sur un domaine périodique, translater une fonction ne change pas sa moyenne et multiplie chaque coefficient de Fourier par une phase. Q6 et Q8a sont deux applications du même changement de variable.
- **Déduire une régularité à partir des coefficients.** Revoir les intégrations par parties, l'orthogonalité et le théorème de dérivation des séries de fonctions. Dans Q8d–e, l'estimation quadratique des coefficients est combinée à Cauchy–Schwarz pour obtenir une série absolument sommable.
- **Contrôler les extrémités d'un intervalle.** Une convergence uniforme sur les compacts intérieurs ne suffit pas pour établir l'existence de l'intégrale globale. Q12 vérifie séparément l'intégrabilité du terme logarithmique et donne une borne indépendante de la troncature.
