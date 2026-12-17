# Mines-Ponts MP — Maths 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/74a402fb70116f2da6d4f314df64b694d935b72d#diff-f21782d20abd435df256336b6addfdb0c27c599833de345fafd0a17299f9b077) |

## Présentation du sujet

La fonction de Wallis est donnée par une intégrale dans laquelle le paramètre est un **exposant** :
$$f(x)=\int_0^{\pi/2}(\sin t)^x\,dt.$$
Cette position du paramètre explique deux traits du problème : les dérivées font apparaître des puissances de logarithme et le voisinage de $t=0$ décide pour quels exposants l'intégrale existe.

- **Partie I, Q1 à Q3.** On calcule la somme des inverses des carrés à partir d'une somme trigonométrique *finie*. Ce résultat servira en Q16.
- **Partie II, Q4 à Q8.** Une intégration par parties fournit une relation de pas deux. Elle donne les deux équivalents de $f$, à condition d'utiliser aussi la décroissance.
- **Partie III, Q9 à Q12.** On cherche les coefficients de Taylor en zéro. Les deux opérations à justifier sont de nature différente : estimer un coefficient quand son indice tend vers l'infini, puis intégrer une série pour un argument fixé.
- **Partie IV, Q13 à Q16.** Une série géométrique fournit un développement trigonométrique. L'orthogonalité des cosinus permet d'intégrer un carré et, par passage à la limite, de calculer $f''(0)$.
- **Partie V, Q17 à Q22.** On passe d'une propriété de l'intégrale, la ln-convexité, à un théorème d'unicité qui ne suppose plus de représentation intégrale de la fonction inconnue.

**Organisation possible des quatre heures.** Consacrer environ 25 minutes à la première partie, 45 à la deuxième, 50 à la troisième, 55 à la quatrième et 50 à la dernière laisse un quart d'heure de relecture. Q1, Q4, Q6, Q9 et Q18 sont de bons points d'entrée. Si l'estimation de Q11 résiste, on peut traiter l'échange série-intégrale de Q12 sans l'avoir obtenue. Garder du temps pour Q19–Q20 : le point délicat y est de comprendre ce que la convexité ajoute à la récurrence.

## Partie I — Calcul de $\sigma(1)$

On veut calculer $\sum_{k\geq1}1/k^2$ sans connaître sa valeur à l'avance. L'idée est d'écrire chaque terme comme une intégrale, de sommer jusqu'à un entier $n$, puis de faire disparaître une intégrale oscillante.

### Q1
> [!INDICATION]
> Distinguer la condition nécessaire « le terme général tend vers zéro » et la recherche d'un majorant sommable indépendant de $x$. Tester les deux extrémités avec ce même majorant.

#### Solution

La série est $\sum_{k\geq1}x^k/k^2$. Si $|x|>1$, la croissance exponentielle de $|x|^k$ l'emporte sur $k^2$, donc la série diverge. En revanche,
$$\sup_{|x|\leq1}\left|\frac{x^k}{k^2}\right|=\frac1{k^2}.$$
La série des bornes supérieures converge : c'est la convergence normale sur le segment entier. Elle entraîne la convergence uniforme. Les sommes partielles étant des polynômes, leur limite uniforme est continue.

**Le domaine de $\sigma$ est $[-1,1]$, bornes comprises, et $\sigma$ y est continue.**

> [!METHODE]
> Le rayon de convergence d'une série entière ne décide pas de ce qui se passe aux extrémités. Ici le facteur $1/k^2$ donne directement un résultat uniforme qui les inclut.

### Q2
> [!INDICATION]
> Pour fabriquer le facteur $1/n^2$, intégrer deux fois par parties. Examiner les valeurs de la dérivée du polynôme aux deux bornes.

> [!INDICATION]
> Pour la somme de cosinus, chercher une différence de deux sinus qui se simplifie avec le terme suivant.

#### Solution

Écrivons $P(t)=\alpha t^2+\beta t$. Lors de la première intégration par parties, le terme de bord contient $\sin(nt)$ et s'annule. Lors de la seconde, c'est $\cos(nt)$ qui intervient aux bornes :
$$\begin{aligned}
\int_0^\pi P(t)\cos(nt)\,dt
&=-\frac1n\int_0^\pi P'(t)\sin(nt)\,dt\\
&=\frac{P'(\pi)(-1)^n-P'(0)}{n^2}
-\frac{1}{n^2}\int_0^\pi P''(t)\cos(nt)\,dt.
\end{aligned}$$
La dernière intégrale est nulle, car $P''$ est constante. Pour obtenir le même numérateur $1$ aux rangs pairs et impairs, il faut $P'(\pi)=0$ et $P'(0)=-1$. On trouve
$$\boxed{(\alpha,\beta)=\left(\frac1{2\pi},-1\right)}.$$

Pour la seconde identité, la formule de différence de deux sinus donne
$$2\sin(t/2)\cos(kt)=\sin((k+1/2)t)-\sin((k-1/2)t).$$
Dans la somme, seuls restent le premier terme soustrait et le dernier terme ajouté. Comme $t\in]0,\pi]$, on peut diviser :
$$\boxed{\sum_{k=1}^{n}\cos(kt)=\frac{\sin((2n+1)t/2)}{2\sin(t/2)}-\frac12}.$$

### Q3
> [!INDICATION]
> Prendre une primitive du facteur oscillant : quel facteur dépendant de $x$ gagne-t-on ?

> [!INDICATION]
> Appliquer Q2 à une somme partielle. Avant d'utiliser le résultat sur les intégrales oscillantes, vérifier la régularité du quotient qui multiplie le sinus en $t=0$.

#### Solution

Pour $\varphi\in C^1([0,\pi])$ et $x>0$,
$$\int_0^\pi\varphi(t)\sin(xt)\,dt
=\left[-\frac{\varphi(t)\cos(xt)}{x}\right]_0^\pi
+\frac1x\int_0^\pi\varphi'(t)\cos(xt)\,dt.$$
La valeur absolue est majorée par $(2\|\varphi\|_\infty+\pi\|\varphi'\|_\infty)/x$, donc l'intégrale tend vers zéro. Il n'est pas nécessaire que $x$ soit entier.

Avec le polynôme de Q2, on a
$$\begin{aligned}
\sum_{k=1}^n\frac1{k^2}
&=\int_0^\pi P(t)\sum_{k=1}^n\cos(kt)\,dt\\
&=\int_0^\pi\frac{P(t)}{2\sin(t/2)}\sin((n+1/2)t)\,dt
-\frac12\int_0^\pi P(t)\,dt.
\end{aligned}$$
Le quotient de la première intégrale s'écrit
$$\frac{P(t)}{2\sin(t/2)}
=\frac{t/(2\pi)-1}{\sin(t/2)/(t/2)}.$$
D'après la série entière du sinus, le dénominateur se prolonge en une fonction lisse, non nulle sur le segment, de valeur $1$ en zéro. Le quotient prolongé satisfait donc bien l'hypothèse $C^1$. Le premier terme tend vers zéro avec la fréquence $n+1/2$. Il reste à intégrer le polynôme :
$$\int_0^\pi P(t)\,dt=\left[\frac{t^3}{6\pi}-\frac{t^2}{2}\right]_0^\pi=-\frac{\pi^2}{3}.$$
Finalement,
$$\boxed{\sigma(1)=\frac{\pi^2}{6}}.$$

> [!PIEGE]
> Un équivalent du quotient en zéro prouverait seulement qu'il admet une limite. Pour utiliser le résultat que l'on vient de démontrer, il faut aussi justifier le prolongement de classe $C^1$.

## Partie II — Équivalents

La même relation de récurrence sert deux fois : près de $-1$ elle ramène à un point ordinaire, et à l'infini elle relie des valeurs voisines de la fonction.

### Q4
> [!INDICATION]
> Étudier l'intégrande à la seule borne où le sinus s'annule. Pour la récurrence, partir de l'intégrale dont l'exposant est le plus grand.

> [!INDICATION]
> Isoler un facteur $\sin t$ à intégrer par parties. Vérifier le terme de bord avant de remplacer $\cos^2t$.

#### Solution

Pour $x$ fixé, l'intégrande est continue et strictement positive sur $]0,\pi/2]$. Comme $(\sin t/t)^x\to1$ quand $t\to0^+$, la convergence de l'intégrale est celle de $t^x$ en zéro. On en déduit
$$\boxed{D_f=]-1,+\infty[=I}.$$

Fixons $x\in I$. Dans $f(x+2)$, intégrons $(\sin t)^{x+1}\sin t$ par parties d'abord sur $[\varepsilon,\pi/2]$.

Le produit $-(\sin t)^{x+1}\cos t$ est nul à droite et tend vers zéro à gauche lorsque $\varepsilon\to0^+$, car $x+1>0$. L'intégrale restante converge puisque son intégrande est en module au plus $(x+1)(\sin t)^x$. Ainsi
$$\begin{aligned}
f(x+2)&=(x+1)\int_0^{\pi/2}(\sin t)^x\cos^2t\,dt\\
&=(x+1)\int_0^{\pi/2}\bigl((\sin t)^x-(\sin t)^{x+2}\bigr)\,dt.
\end{aligned}$$
En regroupant les termes,
$$\boxed{(x+1)f(x)=(x+2)f(x+2)}.$$

### Q5
> [!INDICATION]
> Dériver formellement l'intégrande pour identifier les facteurs à dominer. Sur un segment de paramètres, quelle extrémité donne la plus grande puissance de $\sin t$ en valeur ?

> [!INDICATION]
> Utiliser le fait qu'une puissance de $|\ln t|$ en zéro est négligeable devant toute puissance strictement négative de $t$.

#### Solution

Pour $t>0$, l'intégrande est l'exponentielle de $x\ln(\sin t)$. Sa dérivée d'ordre $j$ par rapport à $x$ est
$$(\sin t)^x(\ln(\sin t))^j.$$
Sur un segment $[a,b]\subset I$, on a $(\sin t)^x\leq(\sin t)^a$ car la base appartient à $]0,1]$. Pour chacun des ordres $j=0,1,2$, on dispose donc du majorant indépendant de $x$
$$M_j(t)=(\sin t)^a|\ln(\sin t)|^j.$$
Près de zéro, il est équivalent à $t^a|\ln t|^j$. Choisissons $\eta>0$ tel que $a-\eta>-1$ : la comparaison avec $t^{a-\eta}$ assure l'intégrabilité. Il n'y a pas de difficulté à l'autre borne.

Les dérivées de l'intégrande étant continues en $x$, le théorème de dérivation des intégrales à paramètre donne $f\in C^2(I)$ et, pour $j\in\{1,2\}$,
$$f^{(j)}(x)=\int_0^{\pi/2}(\sin t)^x(\ln(\sin t))^j\,dt.$$
Le premier intégrande est strictement négatif sur $]0,\pi/2[$ et le second strictement positif. Ainsi **$f$ est strictement décroissante et strictement convexe** sur $I$.

> [!METHODE]
> Pour la régularité sur un intervalle ouvert, une domination sur chaque segment de paramètres suffit. Chercher un majorant intégrable commun à tous les $x>-1$ ferait perdre la marge d'intégrabilité près de $-1$.

### Q6
> [!INDICATION]
> Au lieu d'estimer directement l'intégrale singulière, utiliser la relation (1) pour déplacer l'argument de $f$.

#### Solution

Quand $x$ tend vers $-1$ par la droite, $x+2$ tend vers $1$, point de continuité de $f$.

La relation (1) montre que $(x+1)f(x)$ tend vers $f(1)$. Or
$$f(1)=\int_0^{\pi/2}\sin t\,dt=1.$$
La limite étant non nulle, elle fournit l'équivalent
$$\boxed{f(x)\underset{x\to-1^+}{\sim}\frac1{x+1}}.$$

### Q7
> [!INDICATION]
> Comparer les produits $f(n)f(n+1)$ et $f(n+1)f(n+2)$. Chercher ensuite à comparer les deux facteurs d'un même produit.

> [!INDICATION]
> La récurrence contrôle un quotient de pas deux, la décroissance permet d'y intercaler le pas un. Pour finir, encadrer une valeur réelle entre deux valeurs entières.

#### Solution

Écrivons $u_n=f(n)f(n+1)$. En multipliant la récurrence en $n$ par $f(n+1)$, on obtient
$$(n+2)u_{n+1}=(n+1)u_n.$$
La suite $((n+1)u_n)$ est constante. Sa valeur au rang zéro est le produit de $f(0)=\pi/2$ par $f(1)=1$. On a donc exactement
$$\boxed{f(n)f(n+1)=\frac{\pi}{2(n+1)}}.$$

Pour en tirer un équivalent de $f(n)$, il faut encore justifier que $f(n+1)\sim f(n)$. Comme $f$ est positive et décroissante,
$$\frac{f(n+2)}{f(n)}\leq\frac{f(n+1)}{f(n)}\leq1.$$
Le premier quotient vaut $(n+1)/(n+2)$ et tend vers $1$. Ainsi $f(n)^2$ est équivalent au produit calculé et la racine positive donne $f(n)\sim\sqrt{\pi/(2n)}$.

Enfin, si $n=\lfloor x\rfloor$, alors $n$ et $n+1$ sont tous deux équivalents à $x$ à l'infini. Les deux bornes de $f(n+1)\leq f(x)\leq f(n)$ ont donc le même équivalent :
$$\boxed{f(x)\underset{x\to+\infty}{\sim}\sqrt{\frac{\pi}{2x}}}.$$

> [!PIEGE]
> Connaître un produit ne suffit pas à en prendre la racine carrée pour obtenir l'équivalent de l'un de ses facteurs. C'est la comparaison des termes consécutifs qui autorise ici cette opération.

### Q8
> [!INDICATION]
> Placer d'abord le domaine, les asymptotes et quelques points fournis par l'intégrale ou par (1). Utiliser ensuite le signe de la pente et le sens de variation de cette pente.

#### Solution

L'asymptote verticale $x=-1$ ne doit avoir de branche qu'à sa droite. Q6 donne une branche qui monte vers $+\infty$ quand on s'approche de cette droite. À l'autre bout, Q7 impose l'asymptote horizontale $y=0$, approchée par valeurs positives.

Plaçons le point de l'axe des ordonnées $A=(0,\pi/2)$, puis $B=(1,1)$. En appliquant (1) en zéro, on trouve aussi $C=(2,\pi/4)$. La pente est négative, mais elle **augmente** puisque $f''>0$ : la courbe devient de moins en moins pentue. Ces contraintes donnent le tracé qualitatif suivant, sans échelle :

```text
              y
              ↑
    :*        │
    : *       │
    :  *      │
    :   *     │
    :    **   │
    :      ***A
    :         │****
    :         │    *****B
    :         │          *********C
    :         │                    *************** ...
────┼─────────┼─────────┼─────────┼────────────────────→ x
   -1         0         1         2
```

Les échelles de hauteur sont précisées par les équivalents : $1/(x+1)$ près du bord gauche et $\sqrt{\pi/(2x)}$ à droite.

## Partie III — Développement en série entière

Le développement de l'exponentielle suggère d'intégrer les puissances de $\ln(\sin t)$. Il faudra distinguer l'existence de chacune de ces intégrales et la justification de l'intégration d'une série entière de fonctions.

### Q9
> [!INDICATION]
> Comparer $\ln(\sin t)$ à $\ln t$ au voisinage de zéro. Pour la seconde intégrale, chercher une symétrie de l'intervalle.

#### Solution

Puisque $\sin t/t=1+O(t^2)$, on a $\ln(\sin t)=\ln t+O(t^2)$ près de zéro. Pour $n\geq1$ fixé, la valeur absolue de l'intégrande de $D_n$ est donc équivalente à $|\ln t|^n$. Cette fonction est intégrable, par exemple parce que $t^{1/2}|\ln t|^n\to0$.

À $\pi/2$, l'intégrande n'a pas de singularité. Enfin $D_0$ est simplement l'intégrale de $1$, de valeur $\pi/2$.

La réflexion $u=\pi/2-t$ échange sinus et cosinus et intervertit les bornes, d'où
$$\boxed{D_1=\int_0^{\pi/2}\ln(\cos u)\,du}.$$
La singularité est à présent à droite, mais la convergence a déjà été justifiée par le changement de variable.

### Q10
> [!INDICATION]
> Pour la première dérivée en zéro, additionner les deux écritures de Q9. Quelle formule trigonométrique rassemble les deux logarithmes ?

> [!INDICATION]
> En $x=1$, l'intégrande possède en plus un facteur $\sin t$. Choisir une nouvelle variable dont la différentielle absorbe ce facteur.

#### Solution

La formule de dérivation de Q5 donne $f'(0)=D_1$. En utilisant Q9 et la duplication du sinus,
$$\begin{aligned}
2D_1&=\int_0^{\pi/2}\ln(\sin t\cos t)\,dt\\
&=\int_0^{\pi/2}\ln(\sin(2t))\,dt-\frac{\pi}{2}\ln 2.
\end{aligned}$$
Dans la dernière intégrale, $u=2t$ donne la moitié de l'intégrale de $\ln(\sin u)$ sur $[0,\pi]$. Par symétrie, celle-ci est $2D_1$. On obtient donc $2D_1=D_1-(\pi/2)\ln 2$, soit
$$\boxed{f'(0)=-\frac{\pi}{2}\ln 2}.$$

Pour $f'(1)$, le changement de variable $u=\cos t$ donne
$$\begin{aligned}
f'(1)&=\int_0^{\pi/2}\sin t\ln(\sin t)\,dt\\
&=\frac12\int_0^1\ln(1-u^2)\,du.
\end{aligned}$$
Écrivons $\ln(1-u^2)=\ln(1-u)+\ln(1+u)$. Le premier terme s'intègre en $-1$, par substitution $v=1-u$ et puisque $v\ln v\to0$ en zéro.

Pour le second, on intègre $\ln v$ entre $1$ et $2$, ce qui donne $2\ln 2-1$. Ainsi
$$\boxed{f'(1)=\ln 2-1}.$$

> [!METHODE]
> Une symétrie d'intégrale peut servir à former un produit à l'intérieur d'un logarithme. Ici l'angle double redonne l'intégrale initiale, ce qui fournit une équation pour sa valeur.

### Q11
> [!INDICATION]
> Prendre pour nouvelle variable l'opposé de $\ln(\sin t)$. Suivre la borne $t=0$ dans ce changement de variable.

> [!INDICATION]
> Comparer le poids de la nouvelle intégrale à $e^{-u}$, dont les moments entiers se calculent par récurrence. Pour majorer l'écart, comparer $\sqrt{1-e^{-2u}}$ à $1-e^{-2u}$.

#### Solution

Posons $u=-\ln(\sin t)$. Quand $t$ croît de $0$ à $\pi/2$, la nouvelle variable décroît de $+\infty$ à $0$.

On a $\sin t=e^{-u}$ et $\cos t=\sqrt{1-e^{-2u}}$ à l'intérieur de l'intervalle, d'où
$$dt=-\frac{e^{-u}}{\sqrt{1-e^{-2u}}}\,du.$$
En échangeant les bornes et en tenant compte de la parité de la puissance, on obtient
$$\boxed{(-1)^nD_n=\int_0^\infty\frac{u^n}{\sqrt{e^{2u}-1}}\,du}.$$

Notons $K(u)=1/\sqrt{e^{2u}-1}$. Pour estimer le moment d'ordre $n$, écrivons $K(u)=e^{-u}(1-e^{-2u})^{-1/2}$.

Le nombre $s=1-e^{-2u}$ appartient à $]0,1[$, donc $1\leq1/\sqrt{s}\leq1/s$. En soustrayant $1$ et en multipliant par $e^{-u}$, il vient
$$0\leq K(u)-e^{-u}\leq\frac{e^{-u}}{e^{2u}-1}.$$
La convexité de l'exponentielle donne $e^{2u}-1\geq2u$. L'erreur est ainsi contrôlée par $e^{-u}/(2u)$, ce qui abaisse d'une unité l'ordre du moment à intégrer.

En effet, si $J_m=\int_0^\infty u^m e^{-u}\,du$, une intégration par parties donne $J_m=mJ_{m-1}$ pour $m\geq1$, les termes de bord étant nuls. Comme $J_0=1$, on a $J_m=m!$. Pour $n\geq1$, nos inégalités deviennent
$$n!\leq(-1)^nD_n\leq n!+\frac{(n-1)!}{2}.$$
L'erreur relative est au plus $1/(2n)$, d'où
$$\boxed{D_n\sim(-1)^n n!}.$$

> [!PIEGE]
> L'équivalent $K(u)\sim e^{-u}$ lorsque $u\to+\infty$ n'est pas, à lui seul, une justification d'équivalents entre les intégrales quand **$n$** tend vers l'infini. L'encadrement contrôle ici toute l'intégrale, y compris près de zéro.

### Q12
> [!INDICATION]
> Développer l'exponentielle pour chaque $t>0$. Pour intégrer la limite des sommes partielles, sommer d'abord les valeurs absolues et reconnaître une intégrande de la partie II.

#### Solution

Fixons $x\in]-1,1[$. Pour $t\in]0,\pi/2]$, l'exponentielle donne le développement ponctuel
$$(\sin t)^x=\sum_{n=0}^\infty\frac{x^n}{n!}(\ln(\sin t))^n.$$
Pour appliquer la convergence dominée, considérons la série des modules :
$$\begin{aligned}
\sum_{n=0}^\infty\frac{|x|^n}{n!}|\ln(\sin t)|^n
&=\exp\bigl(|x|\,|\ln(\sin t)|\bigr)\\
&=(\sin t)^{-|x|}.
\end{aligned}$$
Comme $-|x|>-1$, cette dernière fonction est intégrable ; elle majore en particulier toutes les sommes partielles en valeur absolue. On peut donc intégrer la série terme à terme :
$$\boxed{f(x)=\sum_{n=0}^\infty\frac{D_n}{n!}x^n}.$$

Q11 donne en outre $|D_n|/n!\to1$. Pour $|x|\geq1$, le terme général ne tend pas vers zéro. Cela établit que **le rayon est $1$**, bien que $f$ elle-même soit, par exemple, parfaitement définie en $1$.

## Partie IV — Convergence de suite de fonctions

Le calcul de $f''(0)$ revient à intégrer le carré d'un logarithme. On commence par un logarithme sans singularité : on dispose alors d'une série uniformément convergente et les calculs peuvent se faire sur des sommes finies avant le passage à la limite.

### Q13
> [!INDICATION]
> Exprimer $a$ et $b$ à l'aide de leur demi-somme et de $\rho$. Faire apparaître $\cos(2x)$ dans l'argument du logarithme.

> [!INDICATION]
> Pour sommer les sinus pondérés, prendre la partie imaginaire d'une série géométrique complexe.

#### Solution

L'argument du logarithme est au moins $\min(a^2,b^2)$ puisque $\cos^2x+\sin^2x=1$. Il est strictement positif et lisse ; $\Psi$ est donc de classe $C^1$, et même $C^\infty$, sur $\mathbb R$.

Posons $c=(a+b)/2$. Alors $a=c(1-\rho)$ et $b=c(1+\rho)$. Le développement des carrés donne
$$a^2\cos^2x+b^2\sin^2x=c^2(1-2\rho\cos(2x)+\rho^2).$$
En dérivant le logarithme, le facteur constant disparaît :
$$\Psi'(x)=\frac{4\rho\sin(2x)}{1-2\rho\cos(2x)+\rho^2}.$$

Pour identifier cette expression à la série proposée, remarquons que $|b-a|<a+b$. Le nombre $z=\rho e^{2ix}$ vérifie donc $|z|<1$. Sa série géométrique à partir du rang $1$ a pour somme $z/(1-z)$.

En multipliant numérateur et dénominateur par $1-\overline z$, le numérateur devient $z-|z|^2$, de même partie imaginaire que $z$. Ainsi
$$\sum_{k=1}^\infty\rho^k\sin(2kx)=\frac{\rho\sin(2x)}{|1-\rho e^{2ix}|^2}.$$
Le carré du module est précisément le dénominateur de $\Psi'$. Il vient
$$\boxed{\Psi'(x)=4\sum_{k=1}^\infty\rho^k\sin(2kx)}.$$

### Q14
> [!INDICATION]
> Intégrer la série de la dérivée entre un point de valeur connue et $x$. Pour simplifier le terme constant, penser au développement en série entière du logarithme.

#### Solution

Chaque sinus est borné par $1$ en module et $\sum_{k\geq1}|\rho|^k$ converge. Il y a donc convergence normale, puis uniforme, de la série de Q13. L'intégration terme à terme entre $0$ et $x$ est licite et donne
$$\Psi(x)-\Psi(0)=2\sum_{k=1}^\infty\frac{\rho^k}{k}(1-\cos(2kx)).$$
On a $\Psi(0)=2\ln a$. De plus, en intégrant la série géométrique entre $0$ et $\rho$, on retrouve
$$\sum_{k=1}^\infty\frac{\rho^k}{k}=-\ln(1-\rho).$$
Le terme indépendant de $x$ est donc $2\ln(a/(1-\rho))$. Comme $1-\rho=2a/(a+b)$, la formule cherchée est
$$\boxed{\Psi(x)=2\ln\!\left(\frac{a+b}{2}\right)-2\sum_{k=1}^\infty\frac{\rho^k}{k}\cos(2kx)}.$$

> [!METHODE]
> Intégrer **entre deux bornes** évite d'oublier la constante d'une primitive. Un contrôle simple est le cas $a=b$ : le paramètre $\rho$ s'annule et seule la constante doit rester.

### Q15
> [!INDICATION]
> Élever au carré une somme **finie** de cosinus avec sa constante. Après intégration, repérer les produits de fréquences qui subsistent.

#### Solution

Soit $S_N$ la somme de Q14 arrêtée à $k=N$, terme constant inclus. Posons $c=(a+b)/2$. Pour $k\geq1$, la moyenne de $\cos(2kx)$ est nulle sur $[0,\pi]$. Pour calculer les produits, on utilise
$$2\cos(2kx)\cos(2\ell x)=\cos(2(k-\ell)x)+\cos(2(k+\ell)x).$$
Si $k\ne\ell$, les deux termes ont une intégrale nulle ; si $k=\ell$, le premier est la constante $1$. Ainsi l'intégrale du carré de chaque cosinus est $\pi/2$. Il reste dans l'intégrale du carré de $S_N$ la contribution de la constante et les termes diagonaux :
$$\int_0^\pi S_N(x)^2\,dx=4\pi(\ln c)^2+2\pi\sum_{k=1}^N\frac{\rho^{2k}}{k^2}.$$

La série de Q14 converge uniformément, par majoration des modules par la série sommable de terme $2|\rho|^k/k$. Les $S_N$ sont donc uniformément bornées, et l'identité $S_N^2-\Psi^2=(S_N-\Psi)(S_N+\Psi)$ donne la convergence uniforme des carrés. On peut passer à la limite dans l'intégrale :
$$\boxed{\int_0^\pi\Psi(x)^2\,dx
=4\pi\left(\ln\frac{a+b}{2}\right)^2+2\pi\sigma(\rho^2)}.$$

### Q16
> [!INDICATION]
> Déterminer la limite de l'argument du logarithme avant d'appliquer la continuité. Tester séparément le point $\pi$ indiqué dans l'énoncé.

> [!INDICATION]
> Pour dominer les carrés de logarithmes négatifs, il faut une **minoration** de leur argument. Utiliser le coefficient de $\sin^2t$, qui reste éloigné de zéro.

#### Solution

On a $a_n\to0$ et $b_n\to1$. Pour $0<t<\pi$, l'argument du logarithme tend donc vers $\sin^2t$, strictement positif, d'où
$$\lim_{n\to\infty}\Psi_n(t)=2\ln(\sin t).$$
Mais si $t=\pi$, seul le terme en $a_n^2$ subsiste :
$$\Psi_n(\pi)=-2\ln(n+1)\longrightarrow-\infty.$$
**La convergence simple vers une fonction réelle n'a donc lieu que sur $]0,\pi[$**, et non sur $]0,\pi]$ comme demandé. Ce défaut en une borne n'empêche pas de calculer l'intégrale.

En effet, tous les arguments des logarithmes sont au plus $1$, car $a_n,b_n\leq1$. Ils sont aussi minorés par $b_n^2\sin^2t$, et $b_n\geq1/2$ pour $n\geq1$. Ainsi, pour $0<t<\pi$,
$$0\leq-\Psi_n(t)\leq 2\ln 2-2\ln(\sin t).$$
Le carré du membre de droite est intégrable sur $]0,\pi[$ : sur la première moitié, cela résulte de Q9 pour les puissances $0,1,2$ ; sur la seconde, on effectue la réflexion $t\mapsto\pi-t$. La convergence dominée s'applique donc aux carrés et donne
$$\begin{aligned}
\lim_{n\to\infty}\int_0^\pi\Psi_n(t)^2\,dt
&=4\int_0^\pi(\ln(\sin t))^2\,dt\\
&=8D_2.
\end{aligned}$$

Calculons la même limite par Q15. La demi-somme de $a_n$ et $b_n$ vaut $1/2$, et $\rho_n=(n-1)/(n+1)$ tend vers $1$.

Grâce à la continuité de $\sigma$ **à la borne** $1$, établie en Q1, et à sa valeur calculée en Q3,
$$8D_2=4\pi(\ln 2)^2+2\pi\frac{\pi^2}{6}.$$
La dérivation sous l'intégrale de Q5 identifie $D_2$ à $f''(0)$, d'où
$$\boxed{f''(0)=\frac{\pi}{2}(\ln 2)^2+\frac{\pi^3}{24}}.$$

> [!PIEGE]
> Pour la convergence simple, **chaque point** du domaine compte. Pour l'intégrale, on peut travailler sur l'intervalle ouvert ; cela ne dispense pas de contrôler l'intégrabilité près des deux bornes.

## Partie V — Convexité logarithmique

La relation de pas deux propage une valeur sur une suite d'arguments, mais ne relie pas, à elle seule, deux arguments quelconques. La convexité du logarithme va fournir cette information manquante par un encadrement de pentes.

### Q17
> [!INDICATION]
> Calculer la dérivée seconde de $\ln f$. Pour en contrôler le signe, penser à l'inégalité de Cauchy-Schwarz pour un produit scalaire intégral.

#### Solution

Une première condition est indispensable : $f$ est strictement positive, puisque son intégrande l'est sur $]0,\pi/2]$. On peut donc former son logarithme et écrire
$$(\ln f)''(x)=\frac{f(x)f''(x)-f'(x)^2}{f(x)^2}.$$
Pour un $x$ fixé dans $I$, posons $u(t)=(\sin t)^{x/2}$ et $v(t)=u(t)\ln(\sin t)$. Appliquons Cauchy-Schwarz à ces deux fonctions sur $[\varepsilon,\pi/2]$.

D'après Q5, les intégrales de $u^2$, de $uv$ et de $v^2$ convergent vers leurs intégrales sur $]0,\pi/2]$ lorsque $\varepsilon\to0^+$.

Leurs limites sont respectivement $f(x)$, $f'(x)$ et $f''(x)$. On obtient donc
$$f'(x)^2\leq f(x)f''(x).$$
La dérivée seconde du logarithme est positive ou nulle : **$f$ est ln-convexe sur $I$**.

On a même une inégalité stricte. Pour $\lambda=f'(x)/f(x)$,
$$\int_0^{\pi/2}(v(t)-\lambda u(t))^2\,dt=f''(x)-\frac{f'(x)^2}{f(x)}.$$
Cette intégrale est strictement positive puisque $v/u=\ln(\sin t)$ n'est pas constante et que l'intégrande est continu sur $]0,\pi/2]$.

> [!PIEGE]
> La seule inégalité $f''\geq0$ obtenue en Q5 n'établit pas la convexité du logarithme. Il faut aussi contrôler le terme $(f')^2$.

### Q18
> [!INDICATION]
> Appliquer (1) en $2x$, puis passer au logarithme. Additionner les accroissements de pas un.

#### Solution

Notons $F=\widetilde f$, soit $F(x)=\ln(f(2x))$ pour $x\geq0$. La relation (1) donne
$$\frac{f(2x+2)}{f(2x)}=\frac{2x+1}{2x+2}.$$
En passant au logarithme, on obtient $F(x+1)-F(x)=L(x)$, où
$$L(x)=\ln\!\left(\frac{2x+1}{2x+2}\right).$$
Sommons la relation de pas un pour les arguments successifs de $x$ à $x+p-1$. Les valeurs intermédiaires de $F$ se simplifient. Il vient
$$\boxed{F(x+p)=F(x)+\sum_{k=0}^{p-1}\ln\!\left(\frac{2x+2k+1}{2x+2k+2}\right)}.$$

### Q19
> [!INDICATION]
> Pour une fonction convexe, comparer les pentes de deux cordes successives, puis celles de deux cordes de même origine.

> [!INDICATION]
> Encadrer la pente de pas réel $x$ par des pentes de pas entiers. Garder $p$ fixé lorsque $n$ varie.

#### Solution

La convexité de $\ln f$ se conserve par composition avec l'application linéaire $x\mapsto2x$, donc $F$ est convexe.

Pour les points $n-1<n<n+x$, la pente de la corde de $n-1$ à $n$ est au plus celle de $n$ à $n+x$.

D'autre part, puisque $n+x\leq n+p$, la pente issue de $n$ ne peut que croître en déplaçant l'extrémité droite de $n+x$ à $n+p$. Cela donne exactement
$$\boxed{F(n)-F(n-1)
\leq\frac{F(n+x)-F(n)}{x}
\leq\frac{F(n+p)-F(n)}{p}}.$$

Pour passer à la limite, utilisons la fonction $L$ de Q18. La pente de gauche est $L(n-1)$, qui tend vers zéro puisque la fraction dans le logarithme tend vers $1$. La pente de droite vaut
$$\frac1p\sum_{k=0}^{p-1}L(n+k).$$
C'est une somme d'un nombre fixé de termes tendant vers zéro. Pour chaque $x>0$, il suffit de choisir une fois pour toutes un entier $p\geq x$. L'encadrement montre alors que la pente centrale tend vers zéro. En multipliant par $x$,
$$\boxed{F(n+x)-F(n)\longrightarrow0}.$$

> [!METHODE]
> Ici les pas entiers sont calculables et les pas réels ne le sont pas. Les inégalités de pentes permettent de transférer une information des premiers aux seconds, sans aucune dérivation.

### Q20
> [!INDICATION]
> Introduire le logarithme rééchelonné d'une deuxième solution. Quelles étapes de Q18 et Q19 ne dépendent que des propriétés exigées ?

> [!INDICATION]
> Comparer les deux logarithmes : leur différence est inchangée par translation de pas un. Évaluer cette différence après une grande translation entière.

#### Solution

L'existence est acquise : $f$ est ln-convexe par Q17, vérifie (1) par Q4 et $f(0)=\pi/2$. Soit maintenant $g$ une fonction satisfaisant les mêmes exigences. Sur $\mathbb R_+$ posons $G(x)=\ln(g(2x))$. On dispose des deux faits suivants :

- $G$ est convexe parce que $g$ est ln-convexe ;
- $G(x+1)-G(x)=L(x)$, avec exactement la même fonction $L$ que pour $F=\widetilde f$, parce que $g$ vérifie (1).

On peut donc sommer ces accroissements comme en Q18 et appliquer l'encadrement de Q19 à $G$. Les pentes extrêmes sont inchangées. Pour tout $x>0$ fixé, $G(n+x)-G(n)$ tend vers zéro, tout comme $F(n+x)-F(n)$.

Posons $H=G-F$. En soustrayant les relations de pas un, on trouve $H(x+1)=H(x)$. Ainsi, pour tout entier $n\geq1$,
$$\begin{aligned}
H(x)-H(0)&=H(n+x)-H(n)\\
&=\bigl(G(n+x)-G(n)\bigr)-\bigl(F(n+x)-F(n)\bigr).
\end{aligned}$$
La première ligne est indépendante de $n$ ; la seconde tend vers zéro. On a donc $H(x)=H(0)$. La normalisation en zéro donne $H(0)=0$. En revenant aux fonctions initiales, on obtient $g(t)=f(t)$ pour tout $t\geq0$.

Il reste une portion du domaine. Si $-1<t<0$, alors $t+2>0$ et
$$g(t)=\frac{t+2}{t+1}g(t+2).$$
Le membre de droite ne change pas si l'on y remplace $g$ par $f$, et vaut alors $f(t)$ par (1). **L'unicité vaut donc sur tout $I$.**

> [!PIEGE]
> La différence de deux fonctions convexes n'est pas nécessairement convexe. Il faut appliquer l'encadrement des pentes à $G$ et à $F$ **séparément**, puis soustraire leurs accroissements.

### Q21
> [!INDICATION]
> Ramener le domaine à $]-1,+\infty[$ par changement d'échelle. Identifier ensuite la seule hypothèse de Q20 qui manque encore.

#### Solution

Soit $g$ une solution sur $]-T,+\infty[$. Posons $u(x)=g(Tx)$ pour $x\in I$. Le logarithme de $u$ est convexe, car il s'obtient en composant $\ln g$ avec une application linéaire.

En substituant $t=Tx$ dans la relation donnée et en simplifiant par $T$, on obtient
$$(x+1)u(x)=(x+2)u(x+2).$$
Il ne manque que la normalisation en zéro. Comme $u(0)>0$, la fonction $v=\frac{\pi}{2u(0)}u$ est bien définie, reste ln-convexe et vérifie la même relation, qui est homogène. Cette fois $v(0)=\pi/2$, donc $v=f$ par Q20. En revenant à $t$, on obtient la famille
$$\boxed{g(t)=C f(t/T),\qquad C>0}.$$

Réciproquement, ajouter $\ln C$ à $t\mapsto\ln f(t/T)$ conserve la convexité. La relation voulue se déduit de (1) en $x=t/T$, en multipliant par $TC$. Toutes les fonctions affichées conviennent, sans restriction supplémentaire sur $C>0$.

### Q22
> [!INDICATION]
> Sur le nouveau domaine, les coefficients qui multiplient les valeurs de $h$ peuvent s'annuler. Tester ces arguments avant toute division.

#### Solution

Sur $\mathbb R$, on peut prendre $t=-T$, valeur qui était exclue en Q21. Le membre de gauche est alors nul et celui de droite vaut $Th(T)$. Puisque $T>0$, cela impose $h(T)=0$. Or la définition de la ln-convexité exige $h(t)>0$ en tout point. **La réponse est non.**

## Bilan

- **Intégrales à paramètre.** Comparer d'abord l'intégrande à une puissance au bord singulier. Pour les dérivées, garder une marge sur l'exposant afin d'absorber les logarithmes. Pour une série, chercher plutôt un majorant de toute la somme des modules.
- **Récurrence et équivalents.** La relation de pas deux donne un produit exact aux entiers ; la monotonie apporte la comparaison des facteurs, puis le passage des entiers aux réels.
- **Séries trigonométriques.** En Q3 comme en Q15, faire les opérations algébriques sur des sommes finies rend visible ce qu'il faut justifier à la limite : disparition d'une intégrale oscillante dans un cas, convergence uniforme dans l'autre.
- **Caractérisation par convexité.** La récurrence détermine les accroissements de pas entier du logarithme rééchelonné. La convexité contrôle les autres pas à l'infini ; la périodicité de la différence entre deux solutions ramène enfin cette information à tout argument.

Pour vérifier le lien entre les parties III et IV, les premières valeurs calculées donnent, au voisinage de zéro,
$$f(x)=\frac{\pi}{2}-\frac{\pi}{2}\ln(2)\,x
+\left(\frac{\pi}{4}(\ln 2)^2+\frac{\pi^3}{48}\right)x^2+O(x^3).$$
Le coefficient quadratique est bien $D_2/2!$, et non $D_2$.
