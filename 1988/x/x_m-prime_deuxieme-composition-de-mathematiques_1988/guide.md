# X M prime — Deuxième composition de mathématiques 1988 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d3e02752e41c5a1340fd805d6f299f8144001fd6#diff-bc5fdbe21b3ab28bd41c4896172e9351771a810801f26593e65d6248ef617c3d) |

## Présentation du sujet

L’épreuve dure quatre heures. Les deux premières parties suivent le comportement de fonctions soumises à des conditions d’intégrabilité près de zéro. On commence par les estimations de dérivées pondérées et les exemples critiques, puis on retrouve ces mêmes estimations dans le terme de bord d’une identité d’orthogonalité. La troisième partie peut se traiter indépendamment, une fois connus les espaces de la partie II. Elle étudie les solutions d’une équation différentielle, des séries de sinus et la résolution par série d’une équation avec second membre.

Les premières majorations de la partie I et le calcul des modes propres en III.1 permettent d’avancer rapidement. Prévoir davantage de temps pour la preuve de convergence en III.2 et les questions de régularité en III.4 et III.5. Dans le guidé, chercher d’abord la question, puis ouvrir les indications successivement.

Les questions Q1 à Q27 suivent l’ordre du sujet. Le repère imprimé figure au début de chaque solution. On note $\mathcal D=C^1(]0,a],\mathbb R)$.

## Partie I

**Rappel de cours.** L’intégrale impropre de $t^p$ sur $]0,a]$ converge exactement lorsque $p>-1$. Pour utiliser Cauchy–Schwarz dans un problème pondéré, répartir la puissance de $t$ entre les deux facteurs avant de prendre leurs carrés. Enfin, pour toute fonction positive intégrable sur $]0,a]$, son intégrale sur $]0,t_0]$ tend vers zéro avec $t_0$. Ces trois faits donnent les estimations et les exemples au seuil.

### Q1

> [!INDICATION]
> Exprimer $f(t)$ à l’aide de $f(a)$ et d’une intégrale sur $[t,a]$. Quel théorème sur les fonctions continues s’applique après avoir traité la limite ?

#### Solution

**I.1.a.** Si $\gamma=0$, l’intégrale de $f'$ sur $]0,a]$ converge absolument. Pour $t>0$, le théorème fondamental de l’analyse donne

$$
f(t)=f(a)-\int_t^a f'(u)\,\mathrm du.
$$

En faisant tendre $t$ vers zéro, on obtient

$$
\boxed{\lim_{t\to0^+} f(t)=f(a)-\int_0^a f'(u)\,\mathrm du.}
$$

Le prolongement continu sur $[0,a]$ est borné, donc **$f$ est bornée sur $]0,a]$**.

### Q2

> [!INDICATION]
> Repartir de la formule intégrale de Q1. Après multiplication par $t^\gamma$, comparer le poids placé devant l’intégrale à celui qui varie avec le point d’intégration.

#### Solution

**I.1.b.** Pour $0<t\le a$, partons de la même identité et utilisons $t^\gamma\le u^\gamma$ sur $[t,a]$.

$$
t^\gamma |f(t)|\le a^\gamma |f(a)|+\int_0^a u^\gamma |f'(u)|\,\mathrm du.
$$

Le majorant est indépendant de $t$. **La fonction $t\mapsto t^\gamma f(t)$ est bornée.**

### Q3

> [!INDICATION]
> Utiliser un point d’ancrage $t_0$ proche de zéro au lieu de $a$.

> [!INDICATION]
> À $t_0$ fixé, distinguer le terme qui s’annule avec $t$ et l’intégrale dont la taille dépend seulement de $t_0$.

#### Solution

**I.1.c.** Pour $0<t<t_0\le a$, on a de même

$$
t^\gamma |f(t)|\le t^\gamma |f(t_0)|+\int_0^{t_0} u^\gamma |f'(u)|\,\mathrm du.
$$

Pour $t_0$ fixé, le premier terme tend vers zéro quand $t\to0^+$ puisque $\gamma>0$. Le second tend vers zéro quand $t_0\to0^+$ par convergence de l’intégrale. On en déduit

$$
\boxed{\lim_{t\to0^+} t^\gamma f(t)=0.}
$$

> [!METHODE]
> Pour transformer une estimation bornée en limite nulle, choisir d’abord $t_0$ afin que l’intégrale résiduelle soit petite, puis choisir $t$ pour contrôler le terme restant. Les deux choix jouent des rôles distincts.

### Q4

> [!INDICATION]
> Chercher une puissance $f(t)=t^{-p}$ avec $p>0$. Écrire séparément la condition d’intégrabilité du poids appliqué à la dérivée et la condition de divergence du produit demandé.

#### Solution

**I.1.d.** Fixons $\delta\in]0,\gamma[$ et prenons $f(t)=t^{-\gamma+\delta/2}$. Cette fonction est dans $\mathcal D$ et

$$
t^\gamma |f'(t)|=(\gamma-\delta/2)t^{-1+\delta/2}.
$$

L’exposant $-1+\delta/2$ est strictement supérieur à $-1$, ce qui assure l’intégrabilité. Le produit $t^{\gamma-\delta}f(t)$ vaut $t^{-\delta/2}$, donc

$$
\boxed{t^{\gamma-\delta}f(t)\xrightarrow[t\to0^+]{}+\infty.}
$$

> [!METHODE]
> Avec $f(t)=t^{-p}$, la dérivée apporte une puissance supplémentaire de $1/t$. Le test d’intégrabilité impose $p<\gamma$, tandis que l’explosion du produit impose $p>\gamma-\delta$. Prendre le milieu de cet intervalle donne un exemple pour chaque $\delta$.

### Q5

> [!INDICATION]
> Glisser les facteurs $u^\alpha$ et $u^{-\alpha}$ dans l’intégrale de $f'$.

> [!INDICATION]
> Après Cauchy–Schwarz, chercher un majorant qui tend vers zéro quand $s$ et $t$ s’approchent de zéro. Essayer aussi d’ajouter une constante à $f$.

#### Solution

**I.2.a.** Notons $M$ la racine carrée de $\int_0^a u^{2\alpha} f'(u)^2\,\mathrm du$. Pour $0<s<t\le a$, Cauchy–Schwarz appliquée à $u^\alpha f'(u)$ et $u^{-\alpha}$ donne

$$
\left|\int_s^t f'(u)\,\mathrm du\right| \le M\left(\frac{t^{1-2\alpha}-s^{1-2\alpha}}{1-2\alpha}\right)^{1/2}.
$$

L’expression de droite est majorée par $M t^{1/2-\alpha}/\sqrt{1-2\alpha}$ et tend vers zéro avec $t$. Le critère de Cauchy donne **une limite finie de $f$ en $0^+$**. Toutes les constantes satisfont l’hypothèse, donc **toute valeur réelle est possible** pour cette limite.

> [!METHODE]
> Le critère de Cauchy près d’un bord compare deux valeurs arbitraires $f(s)$ et $f(t)$. Un majorant qui ne dépend plus de $s$ simplifie la preuve. L’hypothèse sur la seule dérivée laisse libre la constante d’intégration.

### Q6

> [!INDICATION]
> Reprendre Cauchy–Schwarz en bornant l’intégrale d’énergie sur $]0,t_0]$.

> [!INDICATION]
> Mettre en évidence dans l’autre facteur une puissance de $t$ que l’on pourra compenser. Pour l’exemple, chercher une puissance dont l’exposant se situe strictement entre les deux seuils.

#### Solution

**I.2.b.** Posons $\beta=\alpha-1/2>0$. Pour $0<t<t_0\le a$, Cauchy–Schwarz donne

$$
|f(t)-f(t_0)| \le \left(\int_0^{t_0} u^{2\alpha} f'(u)^2\,\mathrm du\right)^{1/2} \left(\int_t^{t_0}u^{-2\alpha}\,\mathrm du\right)^{1/2}.
$$

L’intégrale du second facteur est au plus $t^{-2\beta}/(2\beta)$. Ainsi

$$
t^\beta |f(t)|\le t^\beta |f(t_0)|+\frac{1}{\sqrt{2\beta}}\left(\int_0^{t_0} u^{2\alpha} f'(u)^2\,\mathrm du\right)^{1/2}.
$$

On fait tendre $t$ vers zéro, puis $t_0$ vers zéro.

$$
\boxed{\lim_{t\to0^+}t^{\alpha-1/2}f(t)=0.}
$$

Pour $\delta\in]0,\beta[$, prenons $f(t)=t^{-\beta+\delta/2}$. L’intégrande $t^{2\alpha}f'(t)^2$ est $(\beta-\delta/2)^2t^{-1+\delta}$, donc intégrable. Comme $t^{\beta-\delta}f(t)=t^{-\delta/2}$, on a

$$
\boxed{t^{\beta-\delta}f(t)\xrightarrow[t\to0^+]{}+\infty.}
$$

> [!PIEGE]
> La borne obtenue avec l’énergie sur $]0,a]$ est indépendante de $t$. Elle donne une estimation en $O(t^{-\beta})$. Pour aboutir au petit $o$ demandé, il faut conserver la dépendance en $t_0$ du premier facteur de Cauchy–Schwarz.

### Q7

> [!INDICATION]
> Dériver la fonction logarithmique du sujet, puis changer de variable en prenant pour nouvelle variable l’argument du logarithme extérieur. Examiner les conditions séparément pour la fonction constante.

#### Solution

**I.2.c.** Pour $f_1(t)=\ln(1+\ln(a/t))$, le changement de variable $v=1+\ln(a/t)$ donne, lorsque $\alpha=1/2$,

$$
\int_0^a t f_1'(t)^2\,\mathrm dt=\int_1^{+\infty}\frac{\mathrm dv}{v^2}.
$$

Cette intégrale vaut $1$, alors que $f_1(t)$ tend vers $+\infty$. Pour $f_2=1$, l’intégrale vaut zéro et la limite est $1$. **Au seuil $\alpha=1/2$, l’hypothèse ne garantit ni l’existence d’une limite finie ni une limite nulle.**

> [!METHODE]
> Au seuil $\alpha=1/2$, le carré du facteur réciproque de Cauchy–Schwarz est $1/t$. Le changement $v=1+\ln(a/t)$ transforme ce poids en $\mathrm dv$ après inversion des bornes, ce qui rend visibles les seuils logarithmiques.

### Q8

> [!INDICATION]
> Dans l’intégrande, isoler le facteur dont le carré figure déjà dans l’hypothèse.

> [!INDICATION]
> Au seuil $\delta=0$, chercher un facteur logarithmique dont le carré suffit pour intégrer la dérivée pondérée au carré. Pour retrouver Q5, choisir $\delta$ de façon à supprimer le poids.

#### Solution

**I.2.d.** Pour $\delta>0$, factorisons l’intégrande en $t^\alpha f'(t)$ et $t^{-1/2+\delta}$. Cauchy–Schwarz donne

$$
\int_0^a t^{\alpha-1/2+\delta}|f'(t)|\,\mathrm dt \le \left(\int_0^a t^{2\alpha}f'(t)^2\,\mathrm dt\right)^{1/2} \left(\frac{a^{2\delta}}{2\delta}\right)^{1/2}.
$$

Au seuil $\delta=0$, choisissons la primitive sur $]0,a]$ qui s’annule en $a$ et dont la dérivée est

$$
f'(t)=\frac{t^{-\alpha-1/2}}{1+\ln(a/t)}.
$$

Avec $v=1+\ln(a/t)$, les deux intégrales se ramènent respectivement à

$$
\int_0^a t^{2\alpha}f'(t)^2\,\mathrm dt=\int_1^{+\infty}\frac{\mathrm dv}{v^2}.
$$

$$
\int_0^a t^{\alpha-1/2}f'(t)\,\mathrm dt=\int_1^{+\infty}\frac{\mathrm dv}{v}.
$$

La première converge, **la seconde diverge**. Enfin, pour $\alpha<1/2$, le choix $\delta=1/2-\alpha$ rend le poids égal à $1$. La convergence absolue de $\int_0^a f'$ rend Q1 applicable et redonne **l’existence d’une limite finie**.

> [!METHODE]
> Dans un exemple critique, le carré se comporte comme $1/v^2$, qui est intégrable, alors que l’intégrale simple se comporte comme $1/v$, qui ne l’est pas. Choisir d’abord la dérivée permet de construire ce contraste directement.

## Partie II

**Rappel de cours.** Une forme bilinéaire symétrique positive est un produit scalaire si la seule fonction de carré scalaire nul est la fonction nulle. Pour prouver qu’un sous-espace n’est pas fermé, chercher une suite d’éléments du sous-espace qui converge, dans la norme ambiante, vers un élément qui en sort. Dans l’étude différentielle, toutes les identités d’intégration s’écrivent d’abord sur $[\varepsilon,a]$.

Dans la suite, $0<\alpha<1/2$. On note $\mathcal E$ l’ensemble des $f\in\mathcal D$ pour lesquelles $\int_0^a t^{2\alpha}f(t)^2\,\mathrm dt$ converge. L’espace $\mathcal F$ est défini dans $\mathcal D$ par la convergence des deux intégrales

$$
\int_0^a t^{2\alpha-2} f(t)^2\,\mathrm dt
$$

et

$$
\int_0^a t^{2\alpha} f'(t)^2\,\mathrm dt.
$$

L’ensemble $\mathcal G$ est formé des $f\in\mathcal F$ telles que $f(a)=0$.

### Q9

> [!INDICATION]
> Comparer les deux poids devant $f^2$ à l’aide de la borne $t\le a$. Écrire ensuite la condition en $a$ comme l’annulation d’une application linéaire.

#### Solution

**II.1.a.** L’inégalité $(x+y)^2\le 2x^2+2y^2$ donne la stabilité par addition pour chacune des conditions d’intégrabilité. La stabilité par multiplication par un scalaire et la présence de la fonction nulle sont immédiates. De plus,

$$
\int_0^a t^{2\alpha} f(t)^2\,\mathrm dt \le a^2\int_0^a t^{2\alpha-2} f(t)^2\,\mathrm dt.
$$

Ainsi $\mathcal E$ est un espace vectoriel et $\mathcal F$ en est un sous-espace vectoriel. Enfin, $\mathcal G$ est le noyau de l’évaluation en $a$ sur $\mathcal F$, donc **un sous-espace vectoriel de $\mathcal E$**.

> [!METHODE]
> Pour un espace décrit par plusieurs conditions, vérifier la stabilité de chaque condition. Justifier ensuite l’inclusion en comparant les poids, puis utiliser les noyaux pour les contraintes linéaires comme une valeur imposée au bord.

### Q10

> [!INDICATION]
> Ramener l’intégrale du produit à Cauchy–Schwarz. Pour la séparation, exploiter la continuité en un point où la fonction serait non nulle.

#### Solution

**II.1.b.** Pour $f,g\in\mathcal E$, Cauchy–Schwarz assure la convergence absolue de l’intégrale qui définit

$$
(f\mid g)=\int_0^a t^{2\alpha} f(t)g(t)\,\mathrm dt.
$$

La forme est bilinéaire, symétrique et positive. Si $(f\mid f)=0$, la fonction continue et positive ou nulle $t\mapsto t^{2\alpha}f(t)^2$ est identiquement nulle sur $]0,a]$. Comme le poids y est strictement positif, $f=0$. **La forme est un produit scalaire** et la norme associée vérifie

$$
\|f\|^2=\int_0^a t^{2\alpha} f(t)^2\,\mathrm dt.
$$

### Q11

> [!INDICATION]
> Chercher la limite suggérée par la puissance $t^{1/n}$, puis calculer directement la norme de la différence.

> [!INDICATION]
> Tester les deux intégrabilités de $\mathcal F$ sur les termes de la suite. Pour la limite, repérer la puissance critique à l’origine.

#### Solution

**II.1.c.** Posons $q_n=1/2+1/n-\alpha$. Pour $f_n(t)=(a-t)t^{q_n}$, on a $f_n(a)=0$. Au voisinage de zéro, $f_n(t)=O(t^{q_n})$ et $f_n'(t)=O(t^{q_n-1})$. Les deux intégrandes de $\mathcal F$ sont donc $O(t^{-1+2/n})$ et $f_n\in\mathcal G$.

Posons $f_*(t)=(a-t)t^{1/2-\alpha}$. Cette fonction appartient à $\mathcal E$ puisque $t^{2\alpha}f_*(t)^2=(a-t)^2t$. On a

$$
\|f_n-f_*\|^2=\int_0^a (a-t)^2t\bigl(t^{1/n}-1\bigr)^2\,\mathrm dt.
$$

L’intégrande tend vers zéro et est dominé par un multiple de $(a-t)^2t$ puisque $t^{1/n}\le\max(1,a)$. Par convergence dominée, **$f_n$ converge vers $f_*$ en norme**. Or

$$
t^{2\alpha-2} f_*(t)^2=\frac{(a-t)^2}{t}.
$$

L’intégrale diverge à l’origine. Ainsi $f_*\notin\mathcal F$ et **ni $\mathcal F$ ni $\mathcal G$ ne sont fermés dans $\mathcal E$**.

> [!METHODE]
> La fermeture dépend de la norme ambiante. Ici le passage à la limite conserve l’intégrabilité avec le poids $t^{2\alpha}$, mais le poids $t^{2\alpha-2}$ est plus singulier. La suite atteint à la limite le seuil de divergence de ce second poids.

### Q12

> [!INDICATION]
> Multiplier l’équation par la racine carrée du poids demandé. Identifier dans le membre de droite les deux facteurs familiers de la définition de $\mathcal F$.

#### Solution

**II.2.a.** Fixons $\rho\in\mathbb R$ et $\lambda\ge0$, avec $\psi_\lambda\in\mathcal F$ solution de $E_\lambda$. L’équation donne

$$
t^{\alpha+1}\psi_\lambda'' =-2\alpha t^\alpha\psi_\lambda' -\lambda t^{\alpha+1}\psi_\lambda +\rho t^{\alpha-1}\psi_\lambda.
$$

Les carrés de $t^\alpha\psi_\lambda'$ et $t^{\alpha-1}\psi_\lambda$ sont intégrables puisque $\psi_\lambda\in\mathcal F$. Le carré de $t^{\alpha+1}\psi_\lambda$ l’est aussi, car ce terme est $t^2(t^{\alpha-1}\psi_\lambda)$ et $t$ est borné. Le carré du membre de gauche est donc intégrable. **L’intégrale $\int_0^a t^{2\alpha+2}\psi_\lambda''(t)^2\,\mathrm dt$ converge.**

### Q13

> [!INDICATION]
> Développer la dérivée de $\chi$ et répartir les puissances de $t$ entre les facteurs pour pouvoir appliquer Cauchy–Schwarz à chaque produit.

> [!INDICATION]
> Repérer ensuite parmi les résultats de la partie I celui qui transforme la convergence d’une intégrale de dérivée en une limite pondérée.

#### Solution

**II.2.b.** Pour $f\in\mathcal F$, posons $\chi=\psi_\lambda'f$. La dérivation donne

$$
t^{2\alpha}\chi' =(t^{\alpha+1}\psi_\lambda'')(t^{\alpha-1}f) +(t^\alpha\psi_\lambda')(t^\alpha f').
$$

Chaque facteur est de carré intégrable par Q12 ou par la définition de $\mathcal F$. Les deux produits sont intégrables en valeur absolue par Cauchy–Schwarz. Ensuite $\chi\in\mathcal D$ : $\psi_\lambda''$, donnée par $E_\lambda$, est continue sur $]0,a]$, donc $\chi'$ aussi. On applique Q3 à $\chi$ avec $\gamma=2\alpha>0$.

$$
\boxed{\lim_{t\to0^+} t^{2\alpha}\psi_\lambda'(t)f(t)=0.}
$$

> [!METHODE]
> Si un terme de bord est un produit, étudier la dérivée du produit complet. La nouvelle estimation sur $\psi_\lambda''$ trouve ici exactement le poids complémentaire fourni par $f\in\mathcal F$.

### Q14

> [!INDICATION]
> Introduire la dérivée du produit $t^{2\alpha}y'$ dans chacune des deux équations. Multiplier chacune par la solution de l’autre équation, puis soustraire.

#### Solution

**II.3.a.** Posons

$$
W(t)=t^{2\alpha}\bigl(\psi_\lambda(t)\psi_\mu'(t)-\psi_\mu(t)\psi_\lambda'(t)\bigr).
$$

L’équation $E_\lambda$ donne $(t^{2\alpha}\psi_\lambda')'=t^{2\alpha}(\rho/t^2-\lambda)\psi_\lambda$, et l’équation $E_\mu$ donne la formule correspondante. En dérivant $W$, les termes en $\psi_\lambda'\psi_\mu'$ se compensent. Le terme en $\rho/t^2$ disparaît par différence. Puisque $\lambda\ne\mu$, on obtient

$$
\boxed{t^{2\alpha}\psi_\lambda(t)\psi_\mu(t)=\frac{W'(t)}{\lambda-\mu}.}
$$

> [!METHODE]
> La forme $(t^{2\alpha}y')'$ regroupe la dérivée seconde et la dérivée première. Dans la soustraction, garder l’ordre des deux solutions fixé dès la définition de $W$ permet de retrouver le signe de $\lambda-\mu$.

### Q15

> [!INDICATION]
> Intégrer l’identité précédente en restant d’abord à distance de zéro. Examiner séparément le bord régulier en $a$ et le bord singulier en zéro.

#### Solution

**II.3.b.** L’appartenance à $\mathcal G$ annule $\psi_\lambda(a)$ et $\psi_\mu(a)$, donc $W(a)=0$. Les deux termes de $W(t)$ tendent vers zéro à l’origine par Q13. On intègre Q14 sur $[\varepsilon,a]$ puis on fait tendre $\varepsilon$ vers zéro. L’intégrale converge par Q10. Il vient

$$
\boxed{(\psi_\lambda\mid\psi_\mu)=0.}
$$

> [!PIEGE]
> Au bord singulier, la quantité à faire tendre vers zéro est le produit pondéré de Q13. Aucune limite de la dérivée seule n’est nécessaire. Le passage à la limite de l’intégrale s’appuie, lui, sur l’existence du produit scalaire.

## Partie III

**Rappel de cours.** Pour une famille orthonormale $(\varphi_n)$, le carré de la norme d’une combinaison finie est la somme des carrés de ses coefficients. Pour une série de fonctions, un majorant indépendant de la variable dont la série converge donne la convergence normale. Pour dériver une somme sur un segment, on peut utiliser la convergence uniforme de la série des dérivées et la convergence de la série initiale en un point. Le même raisonnement s’applique à une deuxième dérivation.

On prend désormais $a=\pi$ et $\rho=\alpha-\alpha^2$.

### Q16

> [!INDICATION]
> Développer les dérivées de $\theta z$ et commencer par imposer la constance du coefficient de $z'$.

> [!INDICATION]
> Une fois l’équation pour $\theta$ résolue, vérifier le coefficient de $z$ en exploitant la valeur particulière de $\rho$.

#### Solution

**III.1.a.** Pour que le changement d’inconnue $y=\theta z$ soit inversible, le multiplicateur $\theta$ doit être partout non nul. L’application de l’opérateur du second ordre à $\theta z$, en particulier à $\theta$ elle-même pour $z=1$, exige que $\theta$ soit deux fois dérivable sur l’intervalle où se fait le changement. Le coefficient de $z'$ après division par $\theta$ est $2\theta'/\theta+2\alpha/t$. S’il est constant, égal à $b$, l’équation du premier ordre sur $\theta$ impose

$$
\boxed{\theta(t)=C t^{-\alpha}\mathrm e^{bt/2}.}
$$

Ici $C\in\mathbb R\setminus\{0\}$ et $b\in\mathbb R$. Ces fonctions sont de classe $C^2$. Pour vérifier le coefficient de $z$, on observe que l’opérateur différentiel sans le terme $\lambda y$ vérifie

$$
y''+\frac{2\alpha}{t}y'-\frac{\alpha-\alpha^2}{t^2}y =t^{-\alpha}(t^\alpha y)''.
$$

En substituant $\theta$, on obtient bien une équation à coefficients constants.

$$
z''+bz'+(\lambda+b^2/4)z=0.
$$

**Le terme en $z'$ disparaît exactement lorsque $b=0$.**

La famille ci-dessus convient sur $]0,+\infty[$, comme le demande l’énoncé. La suite n’utilise que sa restriction à $]0,\pi]$.

> [!METHODE]
> Le coefficient de $z'$ fournit une équation du premier ordre sur $\theta$. La constance du coefficient de $z$ doit ensuite être vérifiée. La relation entre $\rho$ et $\alpha$ est ce qui la rend possible ici.

### Q17

> [!INDICATION]
> Utiliser le choix de multiplicateur qui supprime la dérivée première. Traiter séparément $\lambda=0$ et $\lambda>0$.

> [!INDICATION]
> Réécrire le premier poids de $\mathcal F$ avec la nouvelle inconnue, puis appliquer la condition en $\pi$ pour déterminer les fréquences admissibles.

#### Solution

**III.1.b.** Avec $z=t^\alpha y$ (et $\lambda\ge0$, convention de II.2), l’équation devient

$$
z''+\lambda z=0.
$$

Pour $\lambda=0$, toutes ses solutions sont $z(t)=A+Bt$. Pour $\lambda>0$, ce sont $z(t)=A\cos(\sqrt\lambda\,t)+B\sin(\sqrt\lambda\,t)$. Les solutions de $E_\lambda$ s’obtiennent en multipliant ces expressions par $t^{-\alpha}$.

Pour ces solutions, $\mathcal F$ exige que $z(t)^2/t^2$ soit intégrable à l’origine, ce qui force $z(0)=0$. Réciproquement, si $z(0)=0$, alors $z(t)=O(t)$ et $z'$ est bornée. Les deux intégrandes de $\mathcal F$ sont $z^2/t^2$ et $(z'-\alpha z/t)^2$, toutes deux bornées. **Les solutions dans $\mathcal F$ sont donc celles avec $A=0$.**

Il reste à imposer $z(\pi)=0$. Pour $\lambda=0$, la seule solution dans $\mathcal G$ est nulle. Pour $\lambda>0$, une solution non nulle existe exactement quand $\sin(\sqrt\lambda\,\pi)=0$. Les valeurs sont donc

$$
\boxed{\lambda_n=n^2}
$$

pour $n\ge1$. À chacun de ces paramètres correspond la droite engendrée par $t^{-\alpha}\sin(nt)$. Les fonctions suivantes sont orthonormales par les intégrales usuelles des produits de sinus sur $[0,\pi]$.

$$
\boxed{\varphi_n(t)=\sqrt{\frac{2}{\pi}}\,t^{-\alpha}\sin(nt).}
$$

> [!METHODE]
> Les deux conditions demandées à la fonction transformée ont des origines différentes. Au bord gauche, on déduit la valeur nulle d’une intégrabilité. Au bord droit, on impose la valeur nulle prescrite dans $\mathcal G$. Le cas de la fréquence nulle mérite un calcul séparé.

### Q18

> [!INDICATION]
> Écrire le produit scalaire pondéré avant de calculer une primitive. Regarder la parité de $n$ dans les valeurs prises par cette primitive aux extrémités.

#### Solution

**III.2.a.** Pour $f(t)=t^{-\alpha}$, le poids compense les deux facteurs $t^{-\alpha}$ dans le produit scalaire. En intégrant $\sin(nt)$, on obtient

$$
\widehat f_n=\sqrt{\frac{2}{\pi}}\int_0^\pi \sin(nt)\,\mathrm dt.
$$

$$
\boxed{\widehat f_n=\sqrt{\frac{2}{\pi}}\,\frac{1-(-1)^n}{n}.}
$$

### Q19

> [!INDICATION]
> Commencer par évaluer les termes au bord droit. À l’intérieur, exploiter la parité mise en évidence en Q18.

> [!INDICATION]
> Dériver les sommes partielles impaires et sommer les cosinus en multipliant par $2\sin t$. Chercher un point de référence où les sinus alternent de signe.

> [!INDICATION]
> Comparer ensuite le comportement de chaque somme partielle et de la fonction cible lorsque $t$ s’approche de zéro.

#### Solution

**III.2.b.** Notons $P_N$ la somme partielle jusqu’à l’indice $N$ et $M$ le nombre d’indices impairs inférieurs ou égaux à $N$. Posons

$$
S_M(t)=\sum_{j=0}^{M-1}\frac{\sin((2j+1)t)}{2j+1}.
$$

Le calcul de Q18 donne

$$
P_N(t)=\frac{4}{\pi}t^{-\alpha}S_M(t).
$$

À $t=\pi/2$, $S_M(\pi/2)$ est la somme des $M$ premiers termes de $\sum_{j\ge0}(-1)^j/(2j+1)$. En intégrant la somme géométrique $\sum_{j=0}^{M-1}(-x^2)^j$ sur $[0,1]$, on obtient la limite $\int_0^1(1+x^2)^{-1}\,\mathrm dx=\pi/4$. L’erreur en valeur absolue est au plus $1/(2M+1)$.

Sur $]0,\pi[$, le télescopage de $2\sin t\cos((2j+1)t)$ donne

$$
S_M'(t)=\frac{\sin(2Mt)}{2\sin t}.
$$

L’intégration par parties de cette expression entre $\pi/2$ et $t$ donne $S_M(t)-S_M(\pi/2)=O(1/M)$ uniformément sur tout segment de $]0,\pi[$, puisque $(2\sin t)^{-1}$ et sa dérivée sont bornées sur le segment agrandi jusqu’à $\pi/2$. Ainsi **$P_N$ converge vers $f$ sur $]0,\pi[$, uniformément sur chacun de ses segments**.

L’énoncé inclut $\pi$, mais la somme y vaut $0$, alors que $f(\pi)=\pi^{-\alpha}>0$. La convergence simple vers $f$ sur $]0,\pi]$ est donc fausse. Sur $]0,\pi[$, **la convergence vers $f$ est non uniforme**. Pour chaque $N$, on a $P_N(t)=O(t^{1-\alpha})$ quand $t\to0^+$, alors que $f(t)$ tend vers $+\infty$ : $P_N-f$ n’est pas bornée sur $]0,\pi[$, donc la convergence n’y est pas uniforme. Chaque $P_N$ est bornée sur $]0,\pi]$ (continue, nulle en $\pi$, tendant vers $0$ en $0^+$) ; une limite uniforme serait donc bornée, alors que la somme vaut $f$ sur $]0,\pi[$, non bornée. La convergence uniforme vers la somme sur $]0,\pi]$ échoue donc aussi.

> [!METHODE]
> Le point $\pi/2$ fixe la valeur de la somme. Sur un segment intérieur, le terme oscillant après dérivation a une primitive de taille $O(1/M)$, et l’intégration par parties transmet cette borne à la différence des sommes. Le dénominateur $\sin t$ explique pourquoi cet argument est local.

### Q20

> [!INDICATION]
> Utiliser l’orthonormalité pour évaluer la norme de la différence de deux sommes partielles.

> [!INDICATION]
> Pour identifier la limite en norme, passer d’abord à la limite sur un segment où la convergence vers $f$ est uniforme.

#### Solution

**III.2.c.** Fixons $N$ et $\varepsilon\in]0,\pi/2[$. D’après Q19, $P_M$ converge uniformément vers $f$ sur $[\varepsilon,\pi-\varepsilon]$. Pour $M>N$, l’orthonormalité donne

$$
\int_\varepsilon^{\pi-\varepsilon} t^{2\alpha}|P_M(t)-P_N(t)|^2\,\mathrm dt \le\sum_{n=N+1}^{M}\widehat f_n^2.
$$

On fait tendre $M$ vers l’infini, puis $\varepsilon$ vers zéro. Les carrés des coefficients sont sommables par Q18, et $f-P_N$ appartient à $\mathcal E$. Il vient

$$
\|f-P_N\|^2\le\sum_{n>N}\widehat f_n^2.
$$

Le majorant tend vers zéro. **La série converge donc vers $f$ en norme.**

> [!METHODE]
> La convergence uniforme sur les segments identifie la limite avant que l’on estime les bords. L’orthonormalité contrôle une différence de sommes partielles par une queue numérique. Élargir ensuite les segments transmet cette borne à la différence avec $f$.

### Q21

> [!INDICATION]
> Faire un changement d’échelle pour que le sinus dans l’intégrande ne dépende plus de $n$.

> [!INDICATION]
> Découper l’intégrale en demi-périodes. Étudier le signe et la taille des contributions avant de conclure sur la constante de l’équivalent.

#### Solution

**III.3.a.** Pour $g(t)=t^{-2\alpha}$, l’intégrande de $\|g\|^2$ est $t^{-2\alpha}$, intégrable car $2\alpha<1$. Le changement de variable $u=nt$ donne

$$
\widehat g_n=\sqrt{\frac{2}{\pi}}\,n^{\alpha-1}\int_0^{n\pi} u^{-\alpha}\sin u\,\mathrm du.
$$

Pour $j\ge0$, posons

$$
b_j=\int_0^\pi (j\pi+v)^{-\alpha}\sin v\,\mathrm dv.
$$

L’intégrale $b_0$ est finie. Les $b_j$ sont strictement positifs, strictement décroissants et tendent vers zéro. L’intégrale jusqu’à $n\pi$ est la somme alternée des $n$ premiers $b_j$. Les $b_j$ décroissent vers zéro : le critère des séries alternées donne une limite, et toutes les sommes partielles d’indice $n\ge2$ sont comprises entre $b_0-b_1$ et $b_0$. Cette limite est donc comprise entre $b_0-b_1>0$ et $b_0$. En notant $A$ cette limite multipliée par $\sqrt{2/\pi}$, on trouve

$$
\boxed{\widehat g_n\sim A n^{\alpha-1}.}
$$

On a **$\beta=\alpha-1$ et $A>0$**.

> [!METHODE]
> La taille du coefficient dépend à la fois de la puissance sortie par le changement de variable et de la limite de l’intégrale oscillante. Encadrer cette limite strictement au-dessus de zéro est nécessaire pour justifier un équivalent.

### Q22

> [!INDICATION]
> Appliquer le critère des séries de Riemann à chacun des deux exposants issus de Q21. Vérifier quel signe possède le terme général à partir d’un certain rang.

#### Solution

**III.3.b.** Puisque $\alpha-1>-1$, l’équivalent positif de Q21 donne **la divergence vers $+\infty$ de $\sum_{n\ge1}\widehat g_n$**. Comme $2\alpha-2<-1$, il donne aussi **la convergence de $\sum_{n\ge1}\widehat g_n^2$**.

### Q23

> [!INDICATION]
> Sur chaque intervalle éloigné de zéro, borner la partie de $\varphi_n$ indépendante de $n$.

> [!INDICATION]
> Pour tester l’uniformité globale, essayer des points dépendant de $n$ où le sinus est maximal, ainsi que des coefficients non nuls sur une sous-suite d’indices.

#### Solution

**III.4.a.** Posons $c=\sqrt{2/\pi}$. Pour tout $\varepsilon\in]0,\pi[$, tout $t\in[\varepsilon,\pi]$ et tout $n$, on a

$$
|\gamma_n\varphi_n(t)|\le c\varepsilon^{-\alpha}|\gamma_n|.
$$

La série converge normalement sur $[\varepsilon,\pi]$. Elle converge donc **simplement sur $]0,\pi]$ et uniformément sur toute partie à distance positive de zéro**.

En général, la convergence uniforme sur $]0,\pi]$ échoue. Prenons $\gamma_{2^j}=2^{-j\alpha}$ pour $j\ge2$ et les autres coefficients nuls. La série des modules converge. Au point $t_j=\pi/(2\cdot2^j)$, le terme d’indice $2^j$ a pour module $c(2/\pi)^\alpha$, indépendant de $j$. Le terme général ne tend donc pas uniformément vers zéro.

> [!METHODE]
> La convergence normale sur un ensemble vient d’un majorant sommable qui y est indépendant de $t$. Pour contester la convergence uniforme d’une série, il suffit parfois d’exhiber une suite de points où les termes restent de taille positive.

### Q24

> [!INDICATION]
> Étudier d’abord la somme après multiplication par $t^\alpha$. Relire ensuite toutes les conditions de la définition de $\mathcal E$.

> [!INDICATION]
> Pour tester la dérivabilité au voisinage de $\pi/2$, reprendre des fréquences qui sont des puissances de deux et choisir un pas qui annule exactement les fréquences les plus élevées.

#### Solution

**III.4.b.** Soit $k$ la somme. Le produit $K(t)=t^\alpha k(t)$ se prolonge sur $[0,\pi]$ par la série

$$
K(t)=c\sum_{n\ge1}\gamma_n\sin(nt).
$$

La convergence normale sur $[0,\pi]$ rend $K$ continue et bornée. On a donc

$$
\int_0^\pi t^{2\alpha}k(t)^2\,\mathrm dt=\int_0^\pi K(t)^2\,\mathrm dt.
$$

Cette intégrale est finie. Cependant, la définition de $\mathcal E$ exige aussi que $k$ soit de classe $C^1$. Reprenons les coefficients de Q23. Pour $t_*=\pi/2$, on a $K(t_*)=0$. Prenons $h_m=\pi/2^m$ avec $m\ge3$. À $t_*+h_m$, les sinus d’indice $2^j$ valent $\sin(\pi 2^{j-m})$. Ils sont nuls pour $j\ge m$, positifs pour $2\le j<m$, et le sinus d’indice $2^{m-1}$ vaut $1$. Par conséquent,

$$
\frac{K(t_*+h_m)-K(t_*)}{h_m} \ge\frac{c}{\pi}\,2^{m-(m-1)\alpha}.
$$

Le quotient tend vers $+\infty$ le long de cette suite. $K$ n’est pas dérivable en $t_*$, donc $k$ ne l’est pas non plus. **L’appartenance de $k$ à $\mathcal E$ n’est pas garantie.**

> [!PIEGE]
> La convergence normale de la série continue de $K$ assure la continuité de sa somme. La dérivabilité demanderait un contrôle supplémentaire. Le critère intégral de $\mathcal E$ est bien satisfait, mais la régularité de $\mathcal D$ peut manquer.

### Q25

> [!INDICATION]
> Former la différence de deux solutions et reprendre le changement d’inconnue du début de la partie III. Quelles conditions restent à imposer à la solution homogène ?

#### Solution

**III.5.a.** Notons $L$ l’opérateur

$$
Ly=y''+\frac{2\alpha}{t}y'-\frac{\alpha-\alpha^2}{t^2}y.
$$

La différence $y$ de deux solutions dans $\mathcal G$ appartient à $\mathcal G$ et vérifie $Ly=0$. D’après Q16, $Z=t^\alpha y$ satisfait $Z''=0$, donc $Z(t)=A+Bt$. L’intégrabilité de $Z^2/t^2$ force $A=0$, puis $y(\pi)=0$ impose $B=0$. **Il y a au plus une solution dans $\mathcal G$.**

### Q26

> [!INDICATION]
> Chercher l’action de l’opérateur sur chaque $\varphi_n$ pour proposer des coefficients.

> [!INDICATION]
> Après multiplication par $t^\alpha$, majorer chacune des trois séries, y compris celle des dérivées secondes. Revenir à $h$ sur un segment éloigné de zéro.

#### Solution

**III.5.b.** Puisque $L\varphi_n=-n^2\varphi_n$, prenons

$$
\boxed{\beta_n=-\frac{\gamma_n}{n^2}.}
$$

Posons

$$
Z(t)=c\sum_{n\ge1}\beta_n\sin(nt).
$$

Cette série et les séries obtenues par une ou deux dérivations convergent normalement sur $[0,\pi]$. Leurs termes sont majorés en module par $c|\gamma_n|$ dans les trois cas. On a donc $Z\in C^2([0,\pi])$ et

$$
Z''(t)=c\sum_{n\ge1}\gamma_n\sin(nt).
$$

Pour $t>0$, posons $h(t)=t^{-\alpha}Z(t)$. Sur tout $[\varepsilon,\pi]$, le facteur $t^{-\alpha}$ et ses deux premières dérivées sont bornés, ce qui légitime les deux dérivations terme à terme pour la série de $h$ par la règle du produit. Enfin, Q16 identifie $Lh$ à $t^{-\alpha}Z''$. Cette dernière expression vaut $k$.

$$
\boxed{Lh=k.}
$$

> [!METHODE]
> Diviser les coefficients par $n^2$ compense les deux facteurs de fréquence introduits par la dérivation. Travailler sur $Z$ évite de dériver dès le début le facteur singulier $t^{-\alpha}$. Pour l’équation, la continuité de $k$ sur $]0,\pi]$ suffit.

### Q27

> [!INDICATION]
> Vérifier les valeurs aux deux bords de la fonction transformée. Utiliser la régularité obtenue en Q26 pour comparer cette fonction à $t$ près de zéro.

> [!INDICATION]
> Réexprimer chaque intégrande de $\mathcal F$ à l’aide de la fonction transformée et de sa dérivée.

#### Solution

**III.5.c.** Tous les sinus s’annulent aux deux extrémités, donc $Z(0)=0$ et $Z(\pi)=0$. La continuité de $Z'$ sur $[0,\pi]$ donne

$$
|Z(t)|\le t\|Z'\|_\infty.
$$

Comme $h=t^{-\alpha}Z$, ses intégrandes pondérés s’écrivent

$$
t^{2\alpha-2} h(t)^2=\left(\frac{Z(t)}{t}\right)^2.
$$

$$
t^{2\alpha}h'(t)^2=\left(Z'(t)-\alpha\frac{Z(t)}{t}\right)^2.
$$

Les deux sont bornés sur $]0,\pi]$. Ainsi $h\in\mathcal F$, puis $h(\pi)=0$ entraîne $h\in\mathcal G$. **La série de Q26 fournit l’unique solution cherchée.**

## Bilan

- **Estimations à l’origine.** Revoir le critère de Cauchy, les intégrales de puissances et les intégrales logarithmiques. Retenir le choix d’un point $t_0$ dans Q3 et Q6 pour rendre petit un reste d’intégrale et la construction des exemples critiques dans Q4 et Q8.
- **Orthogonalité et espaces pondérés.** Savoir comparer deux poids, tester la fermeture par une suite explicite et écrire l’équation sous la forme d’une dérivée. Q13 à Q15 donnent une méthode transposable quand une extrémité est singulière.
- **Séries et régularité.** Distinguer convergence simple, uniforme sur des segments, en norme et convergence des séries dérivées. Q19 à Q24 montrent comment les bords ou la régularité peuvent séparer ces propriétés. Q26 et Q27 illustrent la justification de la dérivation terme à terme puis le retour aux conditions aux bords.

Au moment de rédiger, vérifier les hypothèses propres à la conclusion visée. Pour une norme, établir l’intégrabilité avec le bon poids. Pour un espace de fonctions, vérifier en plus la régularité et les éventuelles conditions de bord.
