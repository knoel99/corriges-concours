# Centrale-Supélec PSI — Maths 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c2c60c6fdd8d1cca77e2ef51775a4f0dea659695#diff-9a881235f6e2c1ad9dcd06623913f42fd047d7e9d0f63805446ffbac44f70bf7) |

## Présentation du sujet

Comment passer d'une intégrale contenant $\min(x,t)$ à une famille de polynômes orthogonaux ? Le point de passage est la dérivation : en coupant l'intégrale en $t=x$, on découvre une équation différentielle satisfaite par toutes les images de l'opérateur. Le poids $w(t)=e^{-t}/t$ intervient deux fois : il définit le produit scalaire et permet d'écarter des solutions de l'équation différentielle.

- **I, Q1–Q8.** Tester la convergence aux deux extrémités, puis obtenir un critère d'appartenance à $E$ portant sur la dérivée.
- **II, Q9–Q14.** Construire le produit scalaire et apprendre à estimer la norme d'une fonction qui dépend d'un paramètre.
- **III, Q15–Q29.** Dériver l'intégrale, appliquer le critère de I, puis démontrer la symétrie de $U$ par intégration par parties. La difficulté est de faire disparaître le terme de bord aux **deux** extrémités.
- **IV, Q30–Q40.** Identifier les coefficients d'une série entière. Suivant la valeur du paramètre, la série s'arrête ou sa somme croît trop vite pour appartenir à $E$. Cette partie peut se traiter sans avoir achevé III.
- **V, Q41–Q46.** Exploiter les deux sens du lien entre équation différentielle et équation aux valeurs propres.

**Organisation possible des 4 heures** : 50 minutes pour I et II, 80 pour III, 70 pour IV, 25 pour V et 15 de relecture. Les questions Q1–Q5, Q9–Q11 et Q30–Q33 reposent sur des techniques classiques. En cas de blocage sur Q28 ou Q35, garder le résultat annoncé et poursuivre : les dernières questions demandent peu de calculs dès que l'on sait quels résultats rapprocher. La calculatrice est autorisée mais n'est pas nécessaire.

## Partie I — Préliminaires : étude de quelques éléments de $E$

Une fonction $f$ appartient à $E$ si elle est continue sur $]0,+\infty[$ et si l'intégrale de $f^2w$ y converge. **Rappel** : une intégrale sur cet intervalle doit converger séparément en $0$ et en $+\infty$.

**I.A — Des fonctions de $E$ utiles pour la suite**

### Q1
> [!INDICATION]
> Écrire l'intégrande avec une seule puissance de $t$. Comparer à une puissance en $0$, puis à une exponentielle décroissante à l'infini.

#### Solution
Pour $p_\alpha(t)=t^\alpha$, on doit intégrer $t^{2\alpha-1}e^{-t}$. En $0$, le facteur exponentiel tend vers $1$. Or $t^\beta$ est intégrable sur $]0,1]$ exactement lorsque $\beta>-1$ ; c'est le cas de $\beta=2\alpha-1$ puisque $\alpha>0$.

En $+\infty$, $t^{2\alpha-1}e^{-t/2}$ est borné : l'intégrande est donc $O(e^{-t/2})$, ce qui suffit à la convergence. La continuité sur l'intervalle ouvert est immédiate. Ainsi **$p_\alpha\in E$**.

### Q2
> [!INDICATION]
> À l'infini, l'exponentielle domine tout polynôme. À l'origine, chercher non pas le degré du polynôme, mais l'indice de son premier coefficient non nul.

#### Solution
Écrivons $P(t)=t^rQ(t)$, où $r\ge0$ et $Q(0)\ne0$. Alors en $0$,
$$P(t)^2w(t)\sim Q(0)^2t^{2r-1}.$$
Si $r=0$, on retrouve un multiple de $1/t$, non intégrable. Si $r\ge1$, l'exposant est au moins $1$, donc il y a convergence. La condition locale est ainsi l'annulation du terme constant.

À l'autre extrémité, si $d$ est le degré de $P$, l'intégrande est $O(t^{2d-1}e^{-t})$, donc intégrable. Comme $P$ est continue, **sa restriction appartient à $E$ si et seulement si $P(0)=0$**.

### Q3
> [!INDICATION]
> Commencer par l'infini : quel terme l'emporte si le coefficient de l'exponentielle n'est pas nul ? Revenir ensuite à l'origine.

#### Solution
Si $a\ne0$, alors $ae^t+b\sim ae^t$ en $+\infty$. Après élévation au carré et multiplication par $w(t)$, on obtient un équivalent $a^2e^t/t$ ; l'intégrande est même supérieur à $1$ à partir d'un certain rang en $t$. L'intégrale diverge.

Il reste les fonctions constantes, obtenues pour $a=0$. Une constante non nulle ne convient pas à cause du facteur $1/t$ en $0$, comme en Q2. La constante nulle convient. **Seul le couple $(0,0)$ est possible.**

> [!PIEGE]
> Le choix $b=-a$ annule la limite en $0$ mais ne corrige pas la croissance en $+\infty$. Une compensation locale ne suffit pas.

### Q4
> [!INDICATION]
> Le point $x$ est une borne finie strictement positive. Quel est le seul point où un équivalent est utile ?

#### Solution
Pour $t>0$, l'intégrande peut se réécrire
$$(e^t-1)^2w(t)=t\,e^{-t}\left(\frac{e^t-1}{t}\right)^2.$$
Le quotient entre parenthèses tend vers $1$ en $0$. L'intégrande est donc équivalent à $t$ et se prolonge même continûment par $0$. Il est continu ailleurs sur l'intervalle considéré, donc **intégrable sur $]0,x]$**.

### Q5
> [!INDICATION]
> Fixer $x$ et faire varier $t$. Séparer les abscisses pour lesquelles le minimum est $t$ de celles pour lesquelles il est $x$.

> [!INDICATION]
> Utiliser la même coupure pour l'intégrale définissant l'appartenance à $E$. L'une des deux contributions a déjà été traitée.

#### Solution
Le graphe comporte un arc croissant et convexe $t\mapsto e^t-1$ pour $0<t\le x$, puis la demi-droite horizontale d'ordonnée $e^x-1$. Le point de raccordement appartient au graphe, contrairement à l'origine.

```text
 k_x(t)
   ^
   |                 ●──────────────  e^x−1
   |                /:
   |              .' :
   |           .-'   :
   |      _..-'      :
   ○─────────────────┼─────────────> t
   0                 x
```

Les deux expressions coïncident en $x$, d'où la continuité. Pour la convergence, on écrit
$$\int_0^\infty k_x(t)^2w(t)\,dt
=\int_0^x(e^t-1)^2w(t)\,dt+(e^x-1)^2\int_x^\infty w(t)\,dt.$$
La première intégrale est finie par Q4. Dans la seconde, $1/t\le1/x$ permet de comparer à une exponentielle décroissante. Ainsi **$k_x\in E$**. Le raccordement présente toutefois un angle : la pente gauche vaut $e^x$, la pente droite est nulle.

**I.B — Une condition suffisante d'appartenance à $E$**

On suppose ici $f$ de classe $\mathcal C^1$, de limite nulle en $0$, avec $|f'(x)|\le C e^{x/2}/\sqrt x$. Il faut passer d'un contrôle de la dérivée à un contrôle de la fonction qui reste exploitable après multiplication par le poids.

### Q6
> [!INDICATION]
> Vérifier l'intégrabilité en $0$ avant de dériver l'intégrale à borne variable.

> [!INDICATION]
> Dans la dérivée de $\Phi$, mettre $e^{x/2}/\sqrt x$ en facteur et réduire la parenthèse au dénominateur $(1+x)^2$.

#### Solution
La fonction $v(t)=e^{t/2}/\sqrt t$ est équivalente à $1/\sqrt t$ en $0$ ; elle y est donc intégrable. Sa continuité pour $t>0$ assure que $x\mapsto\int_0^x v(t)\,dt$ est de classe $\mathcal C^1$ sur $]0,+\infty[$, de dérivée $v$. En outre, l'intégrale est majorée par $2e^{x/2}\sqrt x$, donc tend vers $0$ en $0$. Le terme $H(x)=4\sqrt x\,e^{x/2}/(1+x)$ tend lui aussi vers $0$.

Ainsi $\Phi(x)=H(x)-\int_0^x v(t)\,dt$ définit une fonction de classe $\mathcal C^1$ sur l'intervalle ouvert, de limite nulle en $0$. En dérivant le quotient,
$$H'(x)=\frac{e^{x/2}}{\sqrt x}\frac{2(1+x^2)}{(1+x)^2}.$$
Après soustraction de $v(x)$, le numérateur restant est $2(1+x^2)-(1+x)^2=(x-1)^2$. Par conséquent
$$\Phi'(x)=\frac{e^{x/2}}{\sqrt x}\left(\frac{x-1}{x+1}\right)^2.$$
La dérivée est positive ou nulle partout. La croissance de $\Phi$ et sa limite en $0$ donnent **$\Phi(x)\ge0$**.

### Q7
> [!INDICATION]
> Le théorème fondamental s'applique d'abord sur $[\varepsilon,x]$. Quelle hypothèse fournit la constante d'intégration lorsque $\varepsilon$ tend vers $0$ ?

#### Solution
Pour $0<\varepsilon<x$,
$$|f(x)-f(\varepsilon)|\le C\int_\varepsilon^x\frac{e^{t/2}}{\sqrt t}\,dt.$$
Le membre de droite admet une limite finie en vertu de Q6. Le membre de gauche tend vers $|f(x)|$ par l'hypothèse sur $f$. On obtient donc le majorant $C\int_0^x e^{t/2}/\sqrt t\,dt$. L'inégalité $\Phi(x)\ge0$ signifie précisément que l'intégrale est majorée par $H(x)$. Finalement,
$$\boxed{|f(x)|\le4C\frac{\sqrt x\,e^{x/2}}{1+x}.}$$

> [!METHODE]
> Lorsque la fonction n'est pas définie à une borne, intégrer sur un segment intérieur puis passer à la limite évite de supposer une régularité à la borne que l'on ne possède pas.

### Q8
> [!INDICATION]
> Ne pas intégrer directement le majorant de $|f|$. Former d'abord l'intégrande exact qui définit $E$.

#### Solution
Le carré du majorant de Q7 contient le facteur $xe^x$. Le produit de ce facteur par le poids $e^{-x}/x$ vaut $1$. Il reste
$$0\le f(x)^2w(x)\le\frac{16C^2}{(1+x)^2}.$$
Or une primitive de $(1+x)^{-2}$ est $-(1+x)^{-1}$ ; l'intégrale du majorant sur $]0,+\infty[$ vaut donc $16C^2$. Avec la continuité de $f$, cela établit **$f\in E$**.

## Partie II — Structure préhilbertienne de $E$

L'ordre des questions importe : il faut établir que l'intégrale du produit existe **avant** de la déclarer produit scalaire. Ensuite seulement sa norme et l'inégalité de Cauchy-Schwarz de cet espace seront disponibles.

### Q9
> [!INDICATION]
> Chercher une inégalité entre $|f(t)g(t)|$ et les deux carrés dont on connaît déjà l'intégrabilité.

#### Solution
La positivité de $(|f(t)|-|g(t)|)^2$ donne
$$|f(t)g(t)|w(t)\le \tfrac12 f(t)^2w(t)+\tfrac12 g(t)^2w(t).$$
La somme de droite est intégrable aux deux extrémités puisque $f,g\in E$. Par comparaison, $\int_0^\infty |f(t)g(t)|w(t)\,dt$ est finie : c'est **la convergence absolue demandée**.

### Q10
> [!INDICATION]
> Tester une combinaison linéaire de deux éléments de $E$. Où intervient Q9 quand on élève cette combinaison au carré ?

#### Solution
La fonction nulle est continue et d'intégrale quadratique nulle. Si $f,g\in E$ et $a,b\in\mathbb R$, la combinaison $af+bg$ est encore continue. Pour l'intégrabilité, on développe :
$$(af+bg)^2w=a^2f^2w+2abfgw+b^2g^2w.$$
Les premier et dernier termes sont intégrables par définition ; celui du milieu l'est absolument par Q9. L'intégrale de gauche est donc finie. Cela prouve la stabilité par combinaison linéaire, donc **$E$ est un sous-espace vectoriel**.

### Q11
> [!INDICATION]
> Pour le caractère défini positif, examiner ce qui se passerait si $f$ était non nulle en un seul point de l'intervalle.

#### Solution
L'application est définie sur $E\times E$ par Q9. Elle est linéaire en chaque variable et symétrique, puisque l'intégrale est linéaire et que $fg=gf$. Enfin $\langle f\mid f\rangle$ est l'intégrale d'une fonction positive ou nulle.

Supposons $f(t_0)\ne0$. Comme $f^2w$ est continue et strictement positive en $t_0$, elle est minorée par une constante strictement positive sur un petit segment de longueur non nulle autour de $t_0$. Son intégrale sur tout l'intervalle est alors strictement positive. Ainsi $\langle f\mid f\rangle=0$ implique $f=0$. **Toutes les propriétés du produit scalaire sont vérifiées.**

### Q12
> [!INDICATION]
> La convergence pour $t$ fixé ne suffit pas à la convergence en norme. Pour $x\le1$, chercher une fonction de la famille qui domine tous les $k_x$.

#### Solution
À $t>0$ fixé, lorsque $x$ est suffisamment petit, $\min(x,t)=x$ ; ainsi $k_x(t)\to0$. De plus, pour $0<x\le1$, la croissance de l'exponentielle et du minimum en $x$ implique $0\le k_x(t)\le k_1(t)$. D'où
$$0\le k_x(t)^2 w(t)\le k_1(t)^2w(t).$$
Le membre de droite est indépendant de $x$ et intégrable par Q5. Pour toute suite $(x_n)$ de $]0,1]$ qui tend vers $0$, le théorème de convergence dominée donne $\|k_{x_n}\|^2\to0$.

Par caractérisation séquentielle de la limite, $\|k_x\|^2\to0$ lorsque $x\to0^+$. Par continuité de la racine carrée, **$\|k_x\|\to0$**.

> [!PIEGE]
> Remplacer $k_1$ par une constante non nulle dans cette domination ne conviendrait pas : le poids $w$ seul n'est pas intégrable en $0$.

### Q13
> [!INDICATION]
> Initialiser avec $k=0$. Pour un indice supérieur, choisir l'intégration par parties qui fait décroître la puissance de $t$.

#### Solution
Notons $I_k$ l'intégrale de $t^ke^{-t}$ sur $]0,+\infty[$. Elle existe car l'intégrande se prolonge en $0$ et est dominé en $+\infty$ par un multiple de $e^{-t/2}$. On a $I_0=1$.

Pour $k\ge1$ et $R>0$,
$$\int_0^R t^ke^{-t}\,dt=[-t^ke^{-t}]_0^R+k\int_0^R t^{k-1}e^{-t}\,dt.$$
Le crochet tend vers $0$ lorsque $R\to+\infty$. On obtient $I_k=kI_{k-1}$ ; l'itération donne **$I_k=k!$**, y compris pour $k=0$.

### Q14
> [!INDICATION]
> Calculer le produit scalaire de deux monômes. Bien prendre en compte le facteur $1/t$ dans le poids.

#### Solution
Les monômes envisagés appartiennent à $E$ par Q1. Le produit de ceux d'indices $m$ et $n$, multiplié par le poids, est $t^{m+n-1}e^{-t}$. Ainsi Q13 donne
$$\langle p_m\mid p_n\rangle=(m+n-1)!.$$
Pour $m=1$ et $n=2$, par exemple, ce produit vaut $2$ et non $0$. **La famille n'est pas orthogonale.** En fait, tous ses produits scalaires sont strictement positifs.

## Partie III — Un opérateur sur $E$

On pose $u_f=U(f)$. Au départ, $u_f(x)$ est seulement un nombre bien défini pour chaque $x$ ; sa régularité puis son appartenance à $E$ sont à démontrer. La sous-partie B exploitera la formule pour $u_f'$ obtenue en A.

**III.A**

### Q15
> [!INDICATION]
> Dans $\langle k_x\mid f\rangle$, lequel des deux vecteurs dépend de $x$ ? Utiliser le résultat de convergence de la partie II.

#### Solution
Les deux vecteurs sont dans $E$ et on peut appliquer l'inégalité de Cauchy-Schwarz :
$$|u_f(x)|=|\langle k_x\mid f\rangle|\le\|k_x\|\,\|f\|.$$
Ici $\|f\|$ est fixé et $\|k_x\|\to0$ d'après Q12. Il s'ensuit que **$u_f(x)\to0$ en $0^+$**. On n'a pas eu besoin de connaître la limite de $f$ à cette borne.

### Q16
> [!INDICATION]
> Reprendre les deux branches du graphe de Q5. Sur laquelle peut-on sortir le facteur exponentiel moins un de l'intégrale ?

#### Solution
Par Q9, l'intégrale du produit $k_xfw$ est absolument convergente. De $0$ à $x$, le noyau est $e^t-1$. Son produit avec le poids vaut $(1-e^{-t})/t$. De $x$ à l'infini, le noyau est la constante $e^x-1$, que l'on place devant l'intégrale. On obtient
$$\boxed{u_f(x)=\int_0^x(1-e^{-t})\frac{f(t)}{t}\,dt+(e^x-1)\int_x^\infty f(t)w(t)\,dt.}$$
En particulier, les deux intégrales existent séparément : le facteur extrait devant la seconde est non nul pour $x>0$.

### Q17
> [!INDICATION]
> Nommer séparément l'intégrale de $0$ à $x$ et celle de $x$ à l'infini. Le signe de la dérivée dépend de la position de la borne variable.

> [!INDICATION]
> Dériver l'expression de Q16 par la règle du produit, puis rapprocher les deux termes qui font intervenir $f(x)$.

#### Solution
Posons
$$\begin{aligned}
A_f(x)&=\int_0^x(1-e^{-t})\frac{f(t)}{t}\,dt,\\
B_f(x)&=\int_x^\infty f(t)w(t)\,dt.
\end{aligned}$$
Ces intégrales sont de classe $\mathcal C^1$ sur l'intervalle ouvert. En effet, leur variation entre deux bornes strictement positives s'exprime par une intégrale sur un segment d'une fonction continue. En particulier $B_f(x+h)-B_f(x)=-\int_x^{x+h}f(t)w(t)\,dt$. Ainsi
$$\begin{aligned}
A_f'(x)&=(1-e^{-x})f(x)/x,\\
B_f'(x)&=-f(x)e^{-x}/x.
\end{aligned}$$
En dérivant $u_f=A_f+(e^x-1)B_f$, on observe que $(e^x-1)B_f'=-A_f'$. Il reste la dérivée du facteur placé devant $B_f$ :
$$\boxed{u_f'(x)=e^x B_f(x).}$$
En particulier $u_f$ est de classe $\mathcal C^1$.

> [!METHODE]
> Quand le noyau change de formule sur la diagonale $t=x$, couper avant de dériver. Ici la continuité des deux branches du noyau au raccord explique la compensation des termes de bord.

### Q18
> [!INDICATION]
> Il ne reste dans la dérivée qu'un produit avec $B_f$. Dériver une seconde fois sans chercher à dériver $f$.

#### Solution
Le produit $e^x B_f(x)$ est de classe $\mathcal C^1$, donc $u_f$ est de classe $\mathcal C^2$ bien que $f$ soit seulement supposée continue. On a
$$\begin{aligned}
u_f''(x)&=e^xB_f(x)+e^xB_f'(x)\\
&=u_f'(x)-f(x)/x.
\end{aligned}$$
Ainsi **$u_f$ résout $y''-y'=-f/x$** sur $]0,+\infty[$. Le fait que le second membre contienne $f$ elle-même, et non une primitive de $f$, permettra de retrouver $f$ à partir de son image.

### Q19
> [!INDICATION]
> Dans la formule de Q17, appliquer Cauchy-Schwarz à $f\sqrt w$ et à $\sqrt w$, sur $[x,+\infty[$ seulement.

> [!INDICATION]
> Pour la seconde estimation, chercher une borne constante en $t$ du facteur $1/t$ sur cet intervalle.

#### Solution
Pour $x>0$, l'intégrale de $w$ sur $[x,+\infty[$ est finie, de même que celle de $f^2w$. Cauchy-Schwarz donne
$$|B_f(x)|\le
\left(\int_x^\infty f(t)^2w(t)\,dt\right)^{1/2}
\left(\int_x^\infty w(t)\,dt\right)^{1/2}.$$
Le premier facteur est inférieur ou égal à $\|f\|$. On en déduit l'estimation intermédiaire
$$|u_f'(x)|\le e^x\|f\|\left(\int_x^\infty w(t)\,dt\right)^{1/2}.$$
Pour $t\ge x$, on a $w(t)\le e^{-t}/x$. L'intégration donne une borne $e^{-x}/x$ pour la quantité sous la racine. D'où
$$\boxed{|u_f'(x)|\le\|f\|\frac{e^{x/2}}{\sqrt x}.}$$

> [!METHODE]
> Conserver l'estimation intermédiaire : elle est parfois plus précise près d'une borne que l'expression simplifiée. Elle resservira en Q26.

### Q20
> [!INDICATION]
> Reconnaître dans Q15 et Q19 les deux hypothèses faites sur une fonction en I.B. À quelle fonction faut-il maintenant appliquer ce critère ?

#### Solution
Pour $f\ne0$, la fonction à laquelle appliquer I.B est $u_f$ : elle est de classe $\mathcal C^1$ par Q17, tend vers $0$ en $0$ par Q15, et sa dérivée vérifie l'hypothèse avec $C=\|f\|>0$ par Q19. Q7 donne donc
$$\boxed{|u_f(x)|\le 4\|f\|\frac{\sqrt x\,e^{x/2}}{1+x}.}$$
Q8 assure ensuite que $u_f\in E$. Si $f=0$, la même conclusion et la même borne sont immédiates.

Il reste la linéarité : pour chaque $x$, l'application $f\mapsto\langle k_x\mid f\rangle$ est linéaire. L'égalité obtenue en chaque point est une égalité de fonctions. Ainsi **$U$ est linéaire de $E$ dans $E$**, donc est un endomorphisme.

### Q21
> [!INDICATION]
> Refaire la simplification de Q8, mais en gardant la constante pour obtenir une estimation de norme.

#### Solution
Le carré de la borne ponctuelle de Q20, multiplié par $e^{-x}/x$, est $16\|f\|^2/(1+x)^2$. Par intégration,
$$\begin{aligned}
\|u_f\|^2
&\le16\|f\|^2\int_0^\infty(1+x)^{-2}\,dx\\
&=16\|f\|^2.
\end{aligned}$$
En prenant les racines carrées, **$\|U(f)\|\le4\|f\|$**. Cette borne assure la continuité de l'application linéaire $U$ ; on ne demande pas que la constante $4$ soit optimale.

### Q22
> [!INDICATION]
> L'équation différentielle de Q18 relie une image et son antécédent. Lui donner comme image la fonction nulle.

#### Solution
Soit $f\in\ker U$. La fonction $u_f$ est identiquement nulle, donc ses deux premières dérivées le sont. Q18 donne $f(x)=x(u_f'(x)-u_f''(x))$, ce qui impose $f(x)=0$ pour tout $x>0$. Par conséquent $\ker U=\{0\}$ et **$U$ est injectif**.

### Q23
> [!INDICATION]
> Comparer la régularité minimale d'une fonction de $E$ à celle d'une image par $U$. Repenser au raccord dans le graphe de Q5.

#### Solution
Q18 montre que $\operatorname{Im}U$ ne contient que des fonctions de classe $\mathcal C^2$ sur $]0,+\infty[$. La fonction $k_1$ appartient à $E$ par Q5, mais à gauche de $1$ elle suit $e^t-1$ et à droite elle est constante. Sa dérivée à gauche vaut $e$ et sa dérivée à droite vaut $0$. Elle n'est donc même pas dérivable en $1$ et n'a pas d'antécédent par $U$. Ainsi **$U$ n'est pas surjectif**.

> [!PIEGE]
> L'implication « endomorphisme injectif donc surjectif » suppose la dimension finie. Le contre-exemple $k_1$ tranche ici la question directement.

**III.B**

On fixe $f,g\in E$. Pour prouver la symétrie de $U$, on cherche à transformer $\langle f\mid U(g)\rangle$ en une expression où $f$ et $g$ jouent manifestement le même rôle.

### Q24
> [!INDICATION]
> Multiplier la formule de Q17 par le facteur définissant $F$. Regarder le signe devant l'intégrale à borne inférieure variable.

#### Solution
Par définition $F(x)=-e^{-x}u_f'(x)$. Avec Q17 on retrouve $F=-B_f$, c'est-à-dire
$$F(x)=-\int_x^\infty f(t)w(t)\,dt.$$
Par Q17, $B_f$ est dérivable et $B_f'(x)=-f(x)w(x)$. Puisque $F=-B_f$, on a **$F'=fw$**. Cela fournit une primitive du facteur qui accompagne $u_g$ dans le produit scalaire.

### Q25
> [!INDICATION]
> Employer la borne de dérivée pour le facteur provenant de $f$ et la borne de fonction pour celui provenant de $g$.

#### Solution
Par Q19 et la définition de $F$, on a $|F(x)|\le \|f\| e^{-x/2}/\sqrt x$. Par Q20 appliquée à $g$,
$$|u_g(x)|\le4\|g\|\frac{\sqrt x\,e^{x/2}}{1+x}.$$
Dans le produit, les deux exponentielles se compensent, ainsi que les facteurs en $\sqrt x$. On obtient donc
$$\boxed{|F(x)u_g(x)|\le\frac{4\|f\|\,\|g\|}{1+x}.}$$
Cette estimation tend vers $0$ à l'infini, mais pas nécessairement à l'origine.

### Q26
> [!INDICATION]
> Revenir à la première inégalité de Q19. Couper l'intégrale restante en $1$ et majorer un facteur différent sur chacun des deux intervalles.

#### Solution
L'estimation intermédiaire de Q19 donne
$$|F(x)|\le\|f\|\left(\int_x^\infty\frac{e^{-t}}t\,dt\right)^{1/2}.$$
Pour $0<x\le1$, sur $[x,1]$ on utilise $e^{-t}\le1$ ; sur $[1,+\infty[$, on utilise $1/t\le1$. Ainsi
$$\begin{aligned}
\int_x^\infty\frac{e^{-t}}t\,dt
&\le\int_x^1\frac{dt}{t}+\int_1^\infty e^{-t}\,dt\\
&=-\ln x+e^{-1}.
\end{aligned}$$
En reprenant la racine carrée, **$|F(x)|\le\|f\|\sqrt{e^{-1}-\ln x}$**. Près de $0$, cette borne croît bien plus lentement que la borne en $1/\sqrt x$ utilisée en Q25.

### Q27
> [!INDICATION]
> Ne pas chercher la même estimation aux deux extrémités. En $0$, conserver le facteur $\sqrt x$ dans la majoration de $u_g$.

#### Solution
En $+\infty$, Q25 suffit : le dénominateur $1+x$ tend vers l'infini et le numérateur est constant.

En $0$, Q26 et Q20 donnent, pour $0<x\le1$,
$$|F(x)u_g(x)|\le4\|f\|\,\|g\|\frac{e^{x/2}}{1+x}\sqrt{x(e^{-1}-\ln x)}.$$
Le premier facteur dépendant de $x$ tend vers $1$, et $x\ln x\to0$. Le produit tend donc vers $0$. **Les limites en $0^+$ et en $+\infty$ sont toutes deux nulles.**

### Q28
> [!INDICATION]
> Commencer sur un segment $[a,b]$ strictement intérieur. Quel facteur du produit scalaire a pour primitive $F$ ?

> [!INDICATION]
> Après passage aux limites, regarder aussi le cas $g=f$ : il aide à contrôler la convergence absolue de l'intégrale contenant les dérivées.

#### Solution
Dans $\langle f\mid u_g\rangle$, l'intégrande est $F'u_g$ par Q24. Sur $[a,b]$, une intégration par parties donne
$$\begin{aligned}
\int_a^b f(t)u_g(t)w(t)\,dt
&=[Fu_g]_a^b-\int_a^b F(t)u_g'(t)\,dt\\
&=[Fu_g]_a^b+\int_a^b u_f'(t)u_g'(t)e^{-t}\,dt.
\end{aligned}$$
Le signe **plus** provient du signe moins dans la définition de $F$. Le produit scalaire de gauche converge absolument, car $f$ et $u_g$ appartiennent à $E$. Q27 permet de faire tendre $a$ vers $0$ et $b$ vers $+\infty$ indépendamment : chacun des deux termes du crochet tend vers $0$. Cela établit l'existence de l'intégrale de droite et l'identité
$$\boxed{\langle f\mid U(g)\rangle=\int_0^\infty u_f'(t)u_g'(t)e^{-t}\,dt.}$$

On obtient aussi la convergence absolue. En effet, le cas $g=f$ donne la finitude de $\int_0^\infty (u_f')^2e^{-t}$, et le même résultat vaut pour $g$. L'inégalité $2|u_f'u_g'|\le (u_f')^2+(u_g')^2$ conclut.

> [!METHODE]
> Pour une intégration par parties impropre, distinguer l'identité sur un segment, les limites du crochet et la convergence des intégrales. La borne de Q19 seule donnerait ici un majorant en $1/t$ pour le produit pondéré des dérivées, insuffisant à l'infini.

### Q29
> [!INDICATION]
> Échanger les noms des deux fonctions dans le membre de droite de Q28, puis utiliser la symétrie du produit scalaire réel.

#### Solution
Dans le produit $u_f'u_g'e^{-t}$, la permutation de $f$ et $g$ ne change rien. Par deux applications de Q28,
$$\begin{aligned}
\langle f\mid U(g)\rangle
&=\langle g\mid U(f)\rangle\\
&=\langle U(f)\mid g\rangle.
\end{aligned}$$
Ainsi **l'endomorphisme $U$ est symétrique**. La même identité sur la diagonale montre en outre que $\langle f\mid U(f)\rangle\ge0$, puisque l'intégrande est alors un carré multiplié par $e^{-t}$.

## Partie IV — Solutions d'une équation différentielle développables en série entière

Pour $p\ne0$, on étudie $(E_p):x(y''-y')+py=0$. Le point $0$ n'est pas un point ordinaire de l'équation divisée par $x$. Le recours aux séries entières donne directement les conditions sur les coefficients en ce point, sans y appliquer de théorème de Cauchy.

### Q30
> [!INDICATION]
> Dériver terme à terme et réindexer pour obtenir partout des puissances $x^n$. Isoler le terme constant avant de comparer.

#### Solution
Le rayon infini autorise deux dérivations terme à terme. Le terme $a_{n+1}x^{n+1}$ contribue à $xf''$ par $n(n+1)a_{n+1}x^n$ pour $n\ge1$. Le terme $a_nx^n$ contribue à $-xf'$ par $-na_nx^n$. En ajoutant $pf$,
$$x(f''-f')+pf
=pa_0+\sum_{n\ge1}\bigl(n(n+1)a_{n+1}+(p-n)a_n\bigr)x^n.$$
Si cette série est nulle pour tout $x>0$, tous ses coefficients sont nuls : un premier coefficient non nul fournirait un équivalent non nul au voisinage de $0^+$. Comme $p\ne0$, il vient $a_0=0$ et
$$n(n+1)a_{n+1}=(n-p)a_n\quad\text{pour tout entier }n\ge1.$$
Réciproquement, ces conditions annulent la série du membre de gauche, donc $f$ résout $(E_p)$. **Le coefficient $a_1$ reste libre** : il n'intervient pas dans l'équation du terme constant.

**IV.A — Recherche de solutions polynomiales**

### Q31
> [!INDICATION]
> Pour la nécessité, appliquer la récurrence au dernier coefficient non nul. Pour la réciproque, chercher à quel rang la récurrence arrête la série.

#### Solution
Soit $P$ une solution polynomiale non nulle. Son terme constant est nul par Q30 ; son degré $d$ est ainsi au moins $1$. À l'indice $d$, on a $a_d\ne0$ et $a_{d+1}=0$. La relation de Q30 impose $(d-p)a_d=0$, donc $p=d\in\mathbb N^*$.

Inversement, si $p$ est un entier strictement positif, choisissons $a_1=1$ avec $a_0=0$. Pour $1\le n<p$, le facteur $n-p$ n'est pas nul, donc tous les coefficients jusqu'à $a_p$ inclus sont non nuls. À $n=p$, la récurrence donne $a_{p+1}=0$, et ensuite tous les coefficients sont nuls. Le polynôme ainsi construit résout l'équation par Q30, même dans le cas $p=1$ où il s'arrête au terme linéaire.

**L'existence équivaut donc à $p\in\mathbb N^*$.** Toute solution polynomiale non nulle est alors de degré $p$ et appartient à $E$ par Q2, puisque $a_0=0$.

### Q32
> [!INDICATION]
> Remplacer $P$ par $e^x h$ directement dans son équation. Regrouper les termes avant de multiplier par $x$.

#### Solution
Comme $P=e^xh$, les deux dérivées de $P$ sont
$$\begin{aligned}
P'&=e^x(h+h'),\\
P''&=e^x(h+2h'+h'').
\end{aligned}$$
Le terme en $h$ se simplifie dans la différence et il reste $P''-P'=e^x(h''+h')$. En substituant dans $(E_p)$, puis en divisant par $e^x$, qui ne s'annule pas, on trouve
$$\boxed{x(h''+h')+ph=0.}$$

### Q33
> [!INDICATION]
> Partir des développements de chacun des deux facteurs de $h$, et non de la seule régularité de leur produit.

#### Solution
L'exponentielle $e^{-x}$ est somme de la série $\sum_{m\ge0}(-1)^m x^m/m!$, de rayon infini. Multiplier cette série par un monôme revient à décaler ses puissances ; multiplier par $P$ revient à faire une somme finie de tels décalages. Le produit donne donc un développement en série entière de $h$ **valable sur tout $\mathbb R$**.

> [!PIEGE]
> Être de classe $\mathcal C^\infty$ ne suffit pas à garantir qu'une fonction est la somme de sa série de Taylor. Ici, c'est la construction du développement qui conclut.

### Q34
> [!INDICATION]
> Écrire le produit des facteurs de passage de $b_j$ à $b_{j+1}$, de $j=1$ à $j=n-1$. Repérer séparément les trois produits d'entiers successifs.

#### Solution
La relation donnée s'écrit $b_{j+1}=-(p+j)b_j/(j(j+1))$. Pour passer de $b_1$ à $b_n$, on effectue $n-1$ passages, donc
$$b_n=(-1)^{n-1}b_1\prod_{j=1}^{n-1}\frac{p+j}{j(j+1)}.$$
Au numérateur, on multiplie les entiers de $p+1$ à $p+n-1$, ce qui donne $(p+n-1)!/p!$. Au dénominateur, les facteurs $j$ donnent $(n-1)!$, et les facteurs $j+1$ donnent $n!$. On en déduit
$$\boxed{b_n=(-1)^{n-1}\frac{(n+p-1)!}{p!\,n!\,(n-1)!}\,b_1.}$$
Pour $n=1$, le produit vide vaut $1$ et la formule redonne bien $b_1$ ; elle vaut également pour la solution nulle.

### Q35
> [!INDICATION]
> Développer $x^{p-1}e^{-x}$ avant de dériver. Quel terme disparaît après $p$ dérivations ?

> [!INDICATION]
> Multiplier la dérivée obtenue par $x$ pour comparer son coefficient de $x^n$ à celui de $h$ en Q34. Surveiller le signe.

#### Solution
La série
$$g_p(x)=\sum_{n\ge0}\frac{(-1)^n}{n!}x^{n+p-1}$$
a un rayon infini. Il en est de même de sa série dérivée $p$ fois, qui représente $g_p^{(p)}$. Le terme $n=0$ est de degré $p-1$ et disparaît. Pour $n\ge1$, la dérivée d'ordre $p$ de $x^{n+p-1}$ vaut $(n+p-1)!x^{n-1}/(n-1)!$. Donc
$$x g_p^{(p)}(x)=\sum_{n\ge1}(-1)^n\frac{(n+p-1)!}{n!\,(n-1)!}x^n.$$
Dans Q34, le signe est $(-1)^{n-1}$ au lieu de $(-1)^n$, et le facteur supplémentaire est $b_1/p!$. Comme $b_0=0$, tous les coefficients s'identifient dans $h=-(b_1/p!)xg_p^{(p)}$. En revenant à $P=e^xh$, on obtient sur $\mathbb R$
$$\boxed{P(x)=-\frac{b_1}{p!}\,xe^x g_p^{(p)}(x).}$$
Ainsi **$C=-b_1/p!$**. Pour vérifier le signe, on peut prendre $p=1$ : on a $g_1'=-e^{-x}$, et l'expression redonne $P(x)=b_1x$.

**IV.B — Solutions développables en séries entières non polynomiales**

On suppose désormais $p\ne0$ et $p\notin\mathbb N^*$. La récurrence de Q30 ne s'arrête plus. La question est alors de comparer la croissance de sa somme à la décroissance du poids de $E$.

### Q36
> [!INDICATION]
> Utiliser le coefficient libre de Q30 pour construire une suite non nulle. Tester ensuite le rayon de convergence, qui n'est pas garanti par la seule récurrence formelle.

#### Solution
Fixons $a_0=0$ et $a_1=1$, puis définissons pour $n\ge1$
$$a_{n+1}=\frac{n-p}{n(n+1)}a_n.$$
Aucun facteur $n-p$ n'est nul, donc $a_n\ne0$ pour tout $n\ge1$. Pour chaque $x\ne0$ fixé,
$$\left|\frac{a_{n+1}x^{n+1}}{a_nx^n}\right|
=|x|\frac{|n-p|}{n(n+1)}\longrightarrow0.$$
Le critère de d'Alembert assure la convergence absolue pour tout $x$, donc le rayon est infini. La récurrence et Q30 garantissent alors que la somme est solution de $(E_p)$. Elle n'est pas nulle puisque son coefficient linéaire est $1$. **Tout choix $a_1\ne0$ fournit une telle solution.**

### Q37
> [!INDICATION]
> Dans le facteur de passage de $a_n$ à $a_{n+1}$, isoler $1/(n+1)$. Que devient le facteur restant lorsque $n$ grandit ?

#### Solution
La récurrence donne
$$|a_{n+1}|=\frac{|1-p/n|}{n+1}|a_n|.$$
Le facteur $1-p/n$ tend vers $1$. Pour préciser le rang, choisissons un entier $q>\max(1,p,2p)$. Si $p>0$, pour $n\ge q$ on a $p/n<1/2$ ; si $p<0$, alors $1-p/n>1$. Dans tous les cas, $q>p$ et le facteur est au moins $1/2$. Cela donne
$$\boxed{|a_{n+1}|\ge\frac{|a_n|}{2(n+1)}\quad(n\ge q).}$$

### Q38
> [!INDICATION]
> Compter les passages nécessaires pour aller du rang $q$ au rang $n$. Le premier facteur entier au dénominateur correspond au passage de $q$ à $q+1$.

#### Solution
Pour $n>q$, les inégalités de Q37, appliquées successivement, donnent
$$|a_n|\ge |a_q|\prod_{j=q}^{n-1}\frac1{2(j+1)}.$$
Il y a $n-q$ facteurs $2$ ; les autres facteurs au dénominateur vont de $q+1$ à $n$, de produit $n!/q!$. Il vient donc
$$\boxed{|a_n|\ge\frac{q!\,|a_q|}{2^{n-q}n!}.}$$
Au rang $n=q$, le membre de droite vaut $|a_q|$, ce qui complète la vérification.

### Q39
> [!INDICATION]
> Sommer la minoration de Q38 après multiplication par $x^n$, avec $x>0$. Reconnaître une série usuelle privée d'un nombre fini de termes.

> [!INDICATION]
> Comparer cette somme à l'exponentielle entière pour $x$ grand, puis former le carré pondéré. Un minorant suffit pour prouver la divergence.

#### Solution
La série des valeurs absolues converge pour tout $x$ et définit une fonction continue. La constante $K=2^q q!|a_q|$ est strictement positive : une solution non nulle a $a_1\ne0$ et la récurrence de cette sous-partie ne s'annule pas. Pour $x>0$, Q38 donne terme à terme
$$\begin{aligned}
\psi(x)
&\ge K\sum_{n=q}^\infty\frac{(x/2)^n}{n!}\\
&=K\left(e^{x/2}-\sum_{n=0}^{q-1}\frac{(x/2)^n}{n!}\right).
\end{aligned}$$
Le polynôme retranché est négligeable devant $e^{x/2}$ en $+\infty$. Il existe donc $R>0$ tel que $\psi(x)\ge (K/2)e^{x/2}$ pour $x\ge R$. Sur ce même intervalle,
$$\psi(x)^2\frac{e^{-x}}x\ge\frac{K^2}{4x}.$$
Le minorant a une intégrale divergente à l'infini ; par comparaison, **$\psi\notin E$**.

> [!PIEGE]
> La comparaison des coefficients fournit un minorant, pas un équivalent de $\psi$. Le facteur $1/2$ devant $Ke^{x/2}$ permet de passer à une inégalité valable à partir d'un seuil.

### Q40
> [!INDICATION]
> Des grandes valeurs absolues ne suffisent pas s'il y a compensation. Examiner le signe des coefficients au-delà de $q$, puis isoler les termes précédents.

#### Solution
Pour $n\ge q>p$, le facteur $(n-p)/(n(n+1))$ est strictement positif. Tous les $a_n$ à partir de $a_q$ ont donc un même signe $\sigma\in\{-1,1\}$. En posant $T(x)=\sum_{n=0}^{q-1}a_nx^n$, on obtient
$$f(x)=T(x)+\sigma\psi(x).$$
Le polynôme $T$ a un terme constant nul, donc il appartient à $E$ par Q2 (c'est immédiat s'il est nul). Si $f$ était dans $E$, la différence $f-T$ y serait aussi puisque $E$ est un espace vectoriel. Il en irait de même de $\psi=\sigma(f-T)$, en contradiction avec Q39. Ainsi **aucune de ces solutions entières non nulles n'appartient à $E$**.

## Partie V — Éléments propres de $U$

On part de l'égalité $U(f)=\lambda f$ pour obtenir une condition nécessaire sur $\lambda$. Pour la réciproque, il faudra vérifier qu'une solution polynomiale de l'équation différentielle satisfait bien l'égalité intégrale : dériver une équation peut perdre des constantes.

### Q41
> [!INDICATION]
> Traduire « valeur propre nulle » en une propriété du noyau, non de l'image.

#### Solution
Le nombre $0$ serait valeur propre s'il existait $f\in E$, non nul, tel que $U(f)=0$. Or Q22 donne $\ker U=\{0\}$. Ainsi **$0$ n'est pas valeur propre**. La non-surjectivité de $U$ n'intervient pas dans cet argument.

### Q42
> [!INDICATION]
> Avant de dériver $f$, justifier sa régularité grâce à l'équation propre. Employer ensuite l'équation de Q18.

#### Solution
Puisque $\lambda\ne0$, on a $f=u_f/\lambda$. Q18 assure donc que $f$ est de classe $\mathcal C^2$ sur $]0,+\infty[$. En remplaçant $u_f$ par $\lambda f$ dans l'équation satisfaite par $u_f$, on trouve
$$\lambda(f''-f')=-f/x.$$
La multiplication par $x/\lambda$ donne
$$\boxed{x(f''-f')+(1/\lambda)f=0.}$$
Il s'agit bien de $(E_{1/\lambda})$. À ce stade, l'implication démontrée part du vecteur propre, pas d'une solution quelconque de l'équation différentielle.

### Q43
> [!INDICATION]
> Poser le paramètre de Q42 dans la classification de IV. Deux propriétés du vecteur propre doivent être utilisées : il est non nul et il appartient à $E$.

#### Solution
Posons $p=1/\lambda$, qui est non nul. Par hypothèse de l'énoncé, $f$ est somme d'une série entière de rayon infini. Elle résout $(E_p)$ par Q42. Si $p\notin\mathbb N^*$, Q40 exclut l'appartenance à $E$ de toute telle solution non nulle. C'est contradictoire puisque $f$ est un vecteur propre dans $E$. **Les seules possibilités sont donc $\lambda=1/p$, $p\in\mathbb N^*$.** Il reste à montrer que toutes sont réalisées.

**Complément sur l'hypothèse de série entière.** Elle est donnée pour cette question ; elle ne découle pas de la seule régularité $\mathcal C^2$. On peut toutefois démontrer que, pour un vecteur propre, les estimations en $0$ la rendent automatique. Pour le voir, fixons $p=1/\lambda$ et prenons la solution entière $s$ construite avec $a_1=1$ en Q31 ou Q36. Ainsi $s(x)\sim x$ en $0$ et $s'(x)\to1$. De son côté, le vecteur propre $f=u_f/\lambda$ vérifie $f(x)\to0$ et $f'(x)=O(x^{-1/2})$ par Q15 et Q19.

Pour comparer les deux solutions, posons $D=fs'-f's$. Leur équation différentielle donne
$$\begin{aligned}
D'&=fs''-f''s\\
&=f(s'-ps/x)-(f'-pf/x)s\\
&=D.
\end{aligned}$$
Ainsi $D$ est de la forme $ce^x$. Or chacun des produits $fs'$ et $f's$ tend vers $0$ en $0^+$ : pour le second, on utilise $s(x)=O(x)$. On a donc $c=0$. Près de $0$, $s$ ne s'annule pas et $(f/s)'=-D/s^2=0$. Ainsi $f$ est proportionnelle à $s$ sur un petit intervalle. En prenant un point de cet intervalle comme point initial, l'unicité pour l'équation linéaire, dont les coefficients sont continus sur $]0,+\infty[$, étend l'égalité à tout cet intervalle ouvert. Le vecteur propre est bien la restriction d'une solution entière.

### Q44
> [!INDICATION]
> Écrire séparément l'équation de $U(P)$ donnée par III et celle de $P$ donnée par IV. Comparer les seconds membres.

#### Solution
L'existence d'une solution polynomiale non nulle impose $p\in\mathbb N^*$ et $P\in E$ d'après Q31. On peut donc appliquer $U$ à $P$. Pour l'image $u_P$, on sait que $u_P''-u_P'=-P/x$. Pour le polynôme, $(E_p)$ s'écrit $P''-P'=-pP/x$. Multiplier la première équation par $p$ puis lui retrancher la seconde annule les seconds membres. La fonction $z=p u_P-P$ vérifie ainsi
$$\boxed{z''-z'=0.}$$

### Q45
> [!INDICATION]
> Résoudre l'équation homogène de Q44, puis se demander dans quel espace appartient la différence $pU(P)-P$. Quelle question du début exclut les termes indésirables ?

#### Solution
Si $z''-z'=0$, sa dérivée est solution de $v'=v$, donc $z(x)=Ae^x+B$ pour certaines constantes $A,B$. Or $z=pU(P)-P$ appartient à $E$ : cet espace contient $P$, est stable par $U$ et par combinaison linéaire. D'après Q3, la seule fonction de la forme $Ae^x+B$ qui lui appartient est la fonction nulle. Ainsi $z=0$ et
$$\boxed{U(P)=\frac1pP.}$$
Comme $P$ n'est pas nul, **$P$ est un vecteur propre associé à $1/p$**. Q31 fournissant un tel polynôme pour chaque entier $p\ge1$, toutes les valeurs proposées sont effectivement atteintes.

> [!METHODE]
> Pour remonter d'une équation différentielle à une équation intégrale, étudier leur différence. Ici l'équation homogène laisse deux constantes ; c'est l'appartenance à $E$, aux deux extrémités, qui les élimine.

### Q46
> [!INDICATION]
> Identifier la valeur propre associée à chaque polynôme. Calculer ensuite un même produit scalaire en faisant agir $U$ tantôt sur le premier facteur, tantôt sur le second.

#### Solution
Pour chaque $p\ge1$, Q31 fournit une solution polynomiale non nulle de $(E_p)$ et Q35 l'exprime sous la forme $C P_p$. Comme la solution choisie n'est pas nulle, $C\ne0$. Par conséquent $P_p$ est lui-même une solution polynomiale non nulle ; Q45 donne $U(P_p)=P_p/p$.

Pour deux entiers distincts $p$ et $r$, Q29 entraîne
$$\begin{aligned}
\frac1p\langle P_p\mid P_r\rangle
&=\langle U(P_p)\mid P_r\rangle\\
&=\langle P_p\mid U(P_r)\rangle\\
&=\frac1r\langle P_p\mid P_r\rangle.
\end{aligned}$$
La différence $1/p-1/r$ n'étant pas nulle, il vient **$\langle P_p\mid P_r\rangle=0$**.

On peut vérifier le premier cas sans l'opérateur : la formule de Q35 donne, avec la normalisation de Q46, $P_1(x)=-x$ et $P_2(x)=x^2-2x$. Leur produit scalaire vaut $-2!+2\cdot1!=0$ par Q13. L'argument de symétrie explique cette annulation pour tout couple d'indices distincts, sans développer les polynômes.

## Bilan

- **Intégrales pondérées.** Toujours écrire le carré *avec* son poids. En $0$, c'est l'ordre d'annulation qui décide pour un polynôme ; à l'infini, le seuil de croissance $e^{x/2}$ laisse, après pondération du carré, un terme en $1/x$ déjà non intégrable.
- **Opérateur intégral.** La coupure en $t=x$ rend possible la dérivation. L'égalité $f=x(u_f'-u_f'')$ explique l'injectivité ; le gain de régularité explique la non-surjectivité.
- **Symétrie.** L'intégration par parties de Q28 fonctionne grâce à deux estimations de bord différentes. Une fois la symétrie acquise, l'orthogonalité des vecteurs propres associés à des valeurs propres distinctes est un calcul de deux lignes.
- **Séries entières.** Une récurrence sur les coefficients ne résout le problème qu'après vérification du rayon de convergence. Ici elle décide aussi de l'arrêt de la série, puis du signe de sa queue : ce dernier point empêche les compensations dans la preuve de non-appartenance à $E$.
- **Portée de la conclusion.** Les monômes de Q14 ne sont pas orthogonaux ; les polynômes $P_p$ le sont parce qu'ils sont propres pour $U$, avec valeurs propres $1/p$. L'orthogonalité démontrée ne constitue pas, à elle seule, un résultat de complétude de cette famille dans $E$.
