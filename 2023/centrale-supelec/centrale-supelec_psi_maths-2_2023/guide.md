# Centrale-Supélec PSI — Maths 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/47126befede8d94c75edfafef06fdfc0c7deeb5a#diff-05585bf466af1992dabb3b71938d5931dd39f7f5763932c55e04db2d50b6c37a) |

## Présentation du sujet

**Quelques applications de la formule de Stirling.** Pourquoi une formule sur les factorielles renseigne-t-elle sur la date du dernier retour d’une marche aléatoire ? Après $2n$ pas, les chemins qui reviennent en zéro sont comptés par un coefficient binomial. Pour passer d’un dénombrement exact à une loi limite, il faut estimer ce coefficient lorsque ses indices grandissent.

- **I, Q1 à Q7.** Calcul d’une intégrale impropre sans chercher de primitive explicite de la gaussienne. On montre que la dérivée de $f+g^2$ est nulle.
- **II, Q8 à Q22.** Deux étapes distinctes : la convergence dominée donne l’équivalent de $n!$ ; une série de différences donne ensuite l’erreur relative au premier ordre.
- **III, Q23 à Q33.** Une marche peut être à l’origine après y être déjà revenue. Distinguer « retour » et « premier retour » fait apparaître un produit de séries entières.
- **IV, Q34 à Q46.** Pour la pièce équilibrée, une réflexion de chemins donne la loi exacte du dernier zéro. Les coefficients binomiaux et une somme de Riemann donnent la loi de l’arcsinus.

**Organisation possible des 4 heures** (calculatrice autorisée) : 25 minutes sur I, 75 sur II, 55 sur III et 70 sur IV, puis 15 minutes de relecture. Q8–Q9, Q17–Q20, Q23–Q26 et Q34–Q36 sont de bons points de reprise si un passage bloque. Les justifications qui demandent le plus d’attention sont le choix du majorant en Q14, le traitement du bord d’un intervalle de convergence et le contrôle d’un reste dépendant de deux indices en Q45.

## Partie I — Intégrale de Gauss

On distingue trois objets : l’intégrale impropre dont il faut établir l’existence, une intégrale sur un segment fixe dont l’intégrande dépend de $x$, et une primitive dont la borne dépend de $x$.

### Q1
> [!INDICATION]
> Séparer le segment $[0,1]$ de la demi-droite restante. Sur celle-ci, comparer les exposants d’une gaussienne et d’une exponentielle simple.

#### Solution
Il n’y a aucune singularité en $0$ : $t\mapsto e^{-t^2}$ est continue sur $[0,1]$. Pour $t\ge 1$, l’inégalité $t^2\ge t$ donne
$$0\le e^{-t^2}\le e^{-t}.$$
Le majorant est intégrable sur $[1,+\infty[$. Le critère de comparaison établit la convergence de l’intégrale ; comme l’intégrande est positif, **c’est aussi la convergence absolue**.

### Q2
> [!INDICATION]
> Pour l’existence, fixer d’abord $x$. Pour la parité, regarder comment $x$ intervient dans l’intégrande.

#### Solution
À $x$ fixé, le dénominateur $1+t^2$ ne s’annule pas et l’intégrande est continu sur le segment $[0,1]$. Ainsi $f(x)$ existe pour tout réel, sans condition de signe. Remplacer $x$ par $-x$ ne modifie pas $x^2$, donc ne modifie pas l’intégrale : **$f$ est paire**.

Pour $x=0$, l’exponentielle vaut $1$. D’où
$$\begin{aligned}
f(0)&=\int_0^1\frac{dt}{1+t^2}\\
&=\arctan(1)-\arctan(0)\\
&=\frac{\pi}{4}.
\end{aligned}$$

### Q3
> [!INDICATION]
> C’est la dépendance de l’intégrande en $x$ que l’on dérive. Examiner ce que devient le facteur $1+t^2$ au cours de la dérivation.

> [!INDICATION]
> Pour justifier le théorème, on peut restreindre $x$ à un segment arbitraire et chercher un majorant valable sur ce segment.

#### Solution
Écrivons $H(x,t)=e^{-(1+t^2)x^2}/(1+t^2)$. Les fonctions $H$ et $\partial H/\partial x$ sont continues sur $\mathbb R\times[0,1]$, avec
$$\frac{\partial H}{\partial x}(x,t)=-2x e^{-(1+t^2)x^2}.$$
Pour tout $M>0$ et tout $x\in[-M,M]$, la valeur absolue de la dérivée est majorée par $2M$. Ce majorant est indépendant de $x$ et intégrable en $t$ sur $[0,1]$. Le théorème de dérivation sous l’intégrale donne $f\in C^1$ localement, donc sur tout $\mathbb R$. En sortant de l’intégrale les facteurs indépendants de $t$,
$$\boxed{f'(x)=-2x e^{-x^2}\int_0^1e^{-(xt)^2}\,dt}$$

> [!METHODE]
> Pour établir une régularité sur un intervalle non borné, une domination sur chaque segment de paramètres suffit. Le majorant peut dépendre du segment choisi.

### Q4
> [!INDICATION]
> Cette fois, le paramètre est une borne. Quel théorème relie l’intégrale d’une fonction continue et ses primitives ?

#### Solution
L’intégrande $t\mapsto e^{-t^2}$ est continu sur toute la droite. Son intégrale orientée de $0$ à $x$ existe donc pour tout réel $x$, même négatif. D’après le théorème fondamental de l’analyse, **$g$ est de classe $C^1$** et
$$\boxed{g'(x)=e^{-x^2}}$$
En particulier, $g(0)=0$. Aucun théorème sur les intégrales impropres n’est nécessaire pour ce résultat à borne finie.

### Q5
> [!INDICATION]
> Partir du facteur intégral de $f'(x)$ en Q3. Quelle variable permet de faire apparaître l’intégrande de $g$ avec sa bonne borne supérieure ?

#### Solution
Si $x\ne 0$, posons $u=xt$. Lorsque $t$ parcourt le segment de $0$ à $1$, les bornes orientées pour $u$ sont $0$ et $x$, et $du=x\,dt$. Ainsi
$$x\int_0^1 e^{-(xt)^2}\,dt=\int_0^x e^{-u^2}\,du.$$
Le membre de droite est $g(x)$. La formule de Q3 comporte encore le facteur $-2e^{-x^2}$, reconnu comme $-2g'(x)$. L’égalité reste vraie en $0$ puisque $f'(0)=g(0)=0$. Finalement,
$$\boxed{f'(x)=-2g'(x)g(x)}$$

> [!PIEGE]
> Pour $x<0$, il ne faut ni remplacer $x$ par $|x|$ dans le différentiel, ni remettre les bornes dans l’ordre sans changer le signe.

### Q6
> [!INDICATION]
> Reconnaître une dérivée de fonction composée dans l’identité précédente. Une évaluation en un point permettra de fixer la constante.

#### Solution
La dérivée de $g^2$ est $2gg'$. Ainsi Q5 signifie que $(f+g^2)'=0$. Sur l’intervalle $\mathbb R$, cela implique que $f+g^2$ est constante. En $0$, la valeur est $\pi/4$ d’après Q2 et Q4. On a donc
$$\boxed{f(x)=\frac{\pi}{4}-g(x)^2\qquad(x\in\mathbb R)}$$

### Q7
> [!INDICATION]
> Des deux termes $f(x)$ et $g(x)$, lequel peut-on majorer par une quantité qui tend manifestement vers zéro ?

> [!INDICATION]
> Après avoir obtenu une limite pour le carré de $g$, vérifier le signe à utiliser.

#### Solution
L’exposant dans $f$ est inférieur ou égal à $-x^2$. L’intégration conserve donc l’encadrement
$$0\le f(x)\le e^{-x^2}\int_0^1\frac{dt}{1+t^2}.$$
Le membre de droite tend vers zéro à l’infini. Par Q6, $g(x)^2$ tend vers $\pi/4$. Comme $g(x)\ge 0$ pour $x\ge 0$, la continuité de la racine carrée donne $\lim_{x\to+\infty}g(x)=\sqrt\pi/2$. En revenant à la définition de l’intégrale impropre,
$$\boxed{\int_0^{+\infty}e^{-t^2}\,dt=\frac{\sqrt\pi}{2}}$$

## Partie II — Formule de Stirling

La première représentation intégrale contient $n!$ exactement. Le changement de variable de Q10 en extrait un facteur explicite ; c’est la limite de l’intégrale restante qui détermine la constante de Stirling.

### II.A — L’intégrale $I_n$

### Q8
> [!INDICATION]
> À l’infini, garder une partie du facteur exponentiel comme majorant intégrable et comparer le reste à la puissance $t^n$.

#### Solution
Fixons $n\in\mathbb N$. La fonction $t^n e^{-t}$ est continue sur $[0,+\infty[$, avec l’interprétation usuelle $t^0=1$ pour $n=0$. Écrivons
$$t^n e^{-t}=(t^n e^{-t/2})e^{-t/2}.$$
Par croissances comparées, le facteur entre parenthèses tend vers zéro, donc est borné sur une demi-droite. L’autre facteur est intégrable. Cela prouve que **toutes les intégrales $I_n$ existent**.

### Q9
> [!INDICATION]
> Chercher une intégration par parties qui diminue d’une unité la puissance de $t$. Travailler d’abord avec une borne supérieure finie.

#### Solution
Dans l’intégrale de $t^{n+1}e^{-t}$, on dérive $t^{n+1}$ et on primitive $e^{-t}$ en $-e^{-t}$. Entre $0$ et $M$ :
$$\int_0^M t^{n+1}e^{-t}\,dt=\left[-t^{n+1}e^{-t}\right]_0^M+(n+1)\int_0^M t^n e^{-t}\,dt.$$
Le terme à l’origine est nul car $n+1>0$. Celui en $M$ tend vers zéro par croissances comparées. En utilisant Q8 pour passer à la limite, il vient $I_{n+1}=(n+1)I_n$. L’initialisation est $I_0=\int_0^\infty e^{-t}\,dt=1$. Par récurrence,
$$\boxed{I_n=n!}$$

### II.B — Formule de Stirling classique

### Q10
> [!INDICATION]
> Chercher un changement affine qui place $t=n$ au point $y=0$ et qui envoie la borne $t=0$ sur la borne inférieure de l’énoncé.

#### Solution
Les deux conditions conduisent à $t=n+\sqrt n\,y$. Ce choix est aussi naturel parce que, pour $t>0$, la dérivée de $n\ln t-t$ s’annule en $t=n$ : on centre le calcul au maximum de l’intégrande. Les trois facteurs à transformer sont
$$\begin{aligned}
t^n&=n^n(1+y/\sqrt n)^n,\\
e^{-t}&=e^{-n}e^{-y\sqrt n},\\
dt&=\sqrt n\,dy.
\end{aligned}$$
L’intervalle d’intégration devient $[-\sqrt n,+\infty[$. En substituant dans Q9, on obtient
$$\boxed{n!=\sqrt n\left(\frac ne\right)^n\int_{-\sqrt n}^{+\infty}\left(1+\frac y{\sqrt n}\right)^n e^{-y\sqrt n}\,dy}$$

### Q11
> [!INDICATION]
> Pour une convergence simple, fixer $y$ avant de faire varier $n$. Que devient alors l’indicatrice ?

> [!INDICATION]
> Passer au logarithme : il faut un développement assez précis pour que le premier terme qui ne se compense pas apparaisse.

#### Solution
Pour tout $y$ fixé, on a $-\sqrt n<y$ à partir d’un certain rang. Alors l’indicatrice vaut $1$ et la base de la puissance est strictement positive. On peut écrire
$$\ln f_n(y)=n\left(\ln(1+y/\sqrt n)-y/\sqrt n\right).$$
Le développement $\ln(1+h)=h-h^2/2+o(h^2)$ est applicable puisque $y/\sqrt n\to 0$. Le terme linéaire est exactement éliminé. Pour $y\ne 0$, le terme quadratique multiplié par $n$ donne $-y^2/2$ et le reste tend vers zéro. En $y=0$, $f_n(0)=1$. D’où, par continuité de l’exponentielle,
$$\boxed{f_n(y)\longrightarrow e^{-y^2/2}\quad\text{pour tout }y\in\mathbb R}$$

> [!PIEGE]
> Le développement pour $y$ fixé ne contrôle pas les grandes valeurs de $|y|$ lorsque $n$ varie. Il ne suffit pas pour passer à la limite sous l’intégrale.

### Q12
> [!INDICATION]
> Le dénominateur s’annule à l’ordre deux. Développer le numérateur au même ordre.

#### Solution
Sur $]-1,+\infty[\setminus\{0\}$, le quotient est déjà continu. Au voisinage de zéro, on a
$$x-\ln(1+x)=\tfrac12 x^2+o(x^2).$$
En divisant par $x^2$, on trouve une limite finie et identique des deux côtés. Il existe donc un unique prolongement continu, donné par $\boxed{q(0)=1/2}$.

### Q13
> [!INDICATION]
> Le numérateur est nul en $0$. L’exprimer comme intégrale de sa dérivée, puis ramener l’intervalle d’intégration à $[0,1]$.

#### Solution
Sur $]-1,+\infty[$, la dérivée de $x-\ln(1+x)$ est $x/(1+x)$. Pour $x\ne 0$, cela donne
$$\begin{aligned}
q(x)&=\frac{1}{x^2}\int_0^x\frac{s}{1+s}\,ds\\
&=\int_0^1\frac{u}{1+ux}\,du,
\end{aligned}$$
en posant $s=xu$. Les deux facteurs $x$, l’un venant du numérateur et l’autre du différentiel, expliquent la disparition de $x^2$. Le calcul vaut aussi pour $-1<x<0$ avec les bornes orientées. En $x=0$, l’intégrale de $u$ sur $[0,1]$ vaut $1/2$, ce qui est bien la valeur de Q12. **La représentation intégrale vaut sur tout $]-1,+\infty[$.**

### Q14
> [!INDICATION]
> Dans l’intégrale de Q13, comparer les dénominateurs pour deux valeurs du paramètre. Une dérivation supplémentaire n’est pas nécessaire.

> [!INDICATION]
> Réécrire le logarithme de $f_n(y)$ à l’aide de $q$. Pour obtenir un majorant, chercher un minorant de $q(y/\sqrt n)$ indépendant de $n$, en distinguant les signes de $y$.

#### Solution
Pour chaque $u\in ]0,1]$, la fonction $x\mapsto u/(1+ux)$ est strictement décroissante sur $]-1,+\infty[$ : le dénominateur y est positif et croissant. Par intégration, $q$ est décroissante.

Pour $y>-\sqrt n$, l’exposant calculé en Q11 s’écrit exactement $-y^2q(y/\sqrt n)$, avec exposant nul si $y=0$. Il faut tenir compte du signe **moins** pour le majorer.

- Si $y\ge 0$, on a $y/\sqrt n\le y$. Ainsi $q(y/\sqrt n)\ge q(y)$. En revenant à la définition de $q$, le majorant obtenu est
  $$\boxed{f_n(y)\le e^{\ln(1+y)-y}=(1+y)e^{-y}}$$
- Si $-\sqrt n<y<0$, il suffit de comparer à $q(0)$ : on a $q(y/\sqrt n)\ge 1/2$. Par conséquent $f_n(y)\le e^{-y^2/2}$.
- Si $y<-\sqrt n$, l’indicatrice est nulle ; si $y=-\sqrt n$, c’est la puissance $0^n$ qui est nulle. Ainsi la borne vaut bien sur **toute** la demi-droite négative :
  $$\boxed{f_n(y)\le e^{-y^2/2}\qquad(y<0)}$$

### Q15
> [!INDICATION]
> Grâce à l’indicatrice, toutes les intégrales se prennent sur le même domaine. Rassembler les hypothèses du théorème qui permet d’y intervertir limite et intégration.

#### Solution
Chaque $f_n$ est continue, y compris au point $-\sqrt n$ où les deux morceaux se raccordent à zéro. La convergence simple a été établie en Q11. Pour la domination, définissons une seule fonction indépendante de $n$ :
$$D(y)=
\begin{cases}
e^{-y^2/2},&y<0,\\
(1+y)e^{-y},&y\ge 0.
\end{cases}$$
Elle majore $|f_n|$ par Q14. Elle est intégrable par Q1 et changement d’échelle à gauche, et par intégrabilité de $e^{-y}$ et de $ye^{-y}$ à droite. Le théorème de convergence dominée s’applique. Par parité, puis en posant $y=\sqrt 2\,t$ sur la demi-droite positive,
$$\begin{aligned}
\lim_{n\to\infty}\int_{\mathbb R} f_n(y)\,dy
&=\int_{\mathbb R}e^{-y^2/2}\,dy\\
&=2\sqrt2\int_0^\infty e^{-t^2}\,dt\\
&=\sqrt{2\pi}.
\end{aligned}$$
Cette limite non nulle est celle du quotient de $n!$ par $\sqrt n(n/e)^n$ en Q10, d’où
$$\boxed{n!\sim\sqrt{2\pi n}\left(\frac ne\right)^n}$$

### II.C — Raffinement de la formule

On connaît maintenant la limite de $u_n$. Pour mesurer à quelle distance $u_n$ se trouve de cette limite, on va sommer les petits accroissements de son logarithme **à partir du rang $n$**.

### Q16
> [!INDICATION]
> Écrire $v_n$ en séparant les logarithmes. Avant tout développement, simplifier exactement la différence $v_{n+1}-v_n$.

> [!INDICATION]
> Dans cette différence, le logarithme est multiplié par un facteur d’ordre $n$. En tenir compte pour choisir l’ordre du développement.

#### Solution
Comme $u_n=\sqrt n(n/e)^n/n!$, on a $v_n=(n+1/2)\ln n-n-\ln(n!)$. En passant de $n$ à $n+1$, le logarithme de la factorielle apporte le terme $-\ln(n+1)$. Après regroupement,
$$w_n=\left(n+\tfrac12\right)\ln(1+1/n)-1.$$
Posons $h=1/n$. En utilisant le développement du logarithme à l’ordre trois,
$$\begin{aligned}
w_n&=\left(\frac1h+\frac12\right)\left(h-\frac{h^2}{2}+\frac{h^3}{3}+O(h^4)\right)-1\\
&=\left(\frac13-\frac14\right)h^2+O(h^3).
\end{aligned}$$
Ainsi $\boxed{w_n=1/(12n^2)+o(1/n^2)}$. En particulier, $|w_n|$ est majoré, à partir d’un certain rang, par une constante fois $1/n^2$. La série est **absolument convergente**.

### II.C.1 — Équivalence des restes de séries positives

### Q17
> [!INDICATION]
> Traduire l’équivalence en limite d’un quotient, puis utiliser la définition avec $\varepsilon$.

#### Solution
La stricte positivité de $b_n$ autorise la division. L’hypothèse signifie que $a_n/b_n\to1$, donc que, pour tout $\varepsilon>0$, il existe $n_0\ge1$ tel que $|a_n/b_n-1|\le\varepsilon$ pour tout $n\ge n_0$. On encadre le quotient puis on multiplie par le nombre positif $b_n$, sans renverser les inégalités :
$$\boxed{(1-\varepsilon)b_n\le a_n\le(1+\varepsilon)b_n\qquad(n\ge n_0)}$$

### Q18
> [!INDICATION]
> Utiliser d’abord le majorant pour assurer l’existence des restes. Sommer ensuite l’encadrement à partir d’un rang où il est valable pour tous les termes.

#### Solution
Prenons par exemple $\varepsilon=1/2$. Le majorant $a_n\le 3b_n/2$ au-delà de $n_0$, la positivité et la convergence de $\sum b_n$ entraînent celle de $\sum a_n$. Les premiers termes n’influencent pas cette conclusion.

Revenons à $\varepsilon>0$ quelconque. Pour $n\ge n_0(\varepsilon)$, sommons l’encadrement de Q17 pour $n\le k\le M$ et faisons tendre $M$ vers l’infini. Après division par le reste de $\sum b_k$, qui est non nul, il vient
$$1-\varepsilon\le\frac{\sum_{k=n}^{+\infty}a_k}{\sum_{k=n}^{+\infty}b_k}\le1+\varepsilon.$$
C’est précisément **l’équivalence des deux restes lorsque $n\to\infty$**.

> [!METHODE]
> Ce raisonnement fonctionne parce que l’encadrement relatif vaut pour toute la queue de la série. Il n’autorise pas à dire que les sommes *totales* de deux séries à termes équivalents sont égales.

### II.C.2 — Le reste $R_n$

### Q19
> [!INDICATION]
> Comparer l’aire sous la courbe sur une maille $[n,n+1]$ à celles des deux rectangles construits sur cette maille.

#### Solution
La fonction $t\mapsto t^{-2}$ est décroissante sur $]0,+\infty[$. Ses valeurs extrêmes sur $[n,n+1]$ sont donc celles des deux extrémités, la plus petite étant en $n+1$. En intégrant les bornes constantes sur un intervalle de longueur $1$, on obtient
$$\boxed{\frac1{(n+1)^2}\le\int_n^{n+1}\frac{dt}{t^2}\le\frac1{n^2}}$$

### Q20
> [!INDICATION]
> Sommer Q19 maille par maille. Les deux sommes obtenues sont des restes qui ne diffèrent que d’un terme.

#### Solution
Sommons les inégalités de Q19, avec $k$ à la place de $n$, de $k=n$ à l’infini. L’intégrale centrale vaut $\int_n^\infty t^{-2}\,dt=1/n$. La borne de gauche est $R_{n+1}$, celle de droite $R_n$ :
$$R_{n+1}\le \frac1n\le R_n.$$
Pour majorer $R_n$ à son tour, on utilise $R_n=R_{n+1}+1/n^2$. Ainsi
$$1\le nR_n\le 1+\frac1n.$$
Par encadrement, $\boxed{R_n\sim 1/n}$. L’erreur due au décalage d’une maille est au plus le premier terme du reste.

### II.C.3 — Terme correctif de Stirling

### Q21
> [!INDICATION]
> Quel résultat de comparaison s’applique aux restes ? Vérifier son hypothèse de signe pour les termes d’indice assez grand.

#### Solution
D’après Q16, le rapport de $w_k$ à $1/(12k^2)$ tend vers $1$. Les $w_k$ sont donc strictement positifs pour $k$ assez grand. Pour étudier le reste quand $n$ tend vers l’infini, ces indices sont les seuls qui comptent. Q18 donne l’équivalence du reste de $\sum w_k$ avec $R_n/12$. À l’aide de Q20,
$$\boxed{\sum_{k=n}^{+\infty}w_k\sim\frac{1}{12n}}$$

### Q22
> [!INDICATION]
> Sommer $v_{k+1}-v_k$ de $k=n$ à un entier fini avant de passer à la limite. Noter attentivement le signe devant $v_n$.

> [!INDICATION]
> Comparer directement le logarithme de la factorielle normalisée à cette somme. Il reste alors à exponentier un terme qui tend vers zéro.

#### Solution
Q15 donne $u_n\to(2\pi)^{-1/2}$, d’où $v_n\to v_\infty=-\tfrac12\ln(2\pi)$. La somme de $w_k$ de $k=n$ à $M$ est $v_{M+1}-v_n$ et non son opposé. En passant à la limite dans cette égalité, Q21 devient
$$v_\infty-v_n=\frac1{12n}+o(1/n).$$
Posons $D_n=n!/\bigl(\sqrt{2\pi n}(n/e)^n\bigr)$. La définition de $u_n$ montre que $D_n=1/(\sqrt{2\pi}\,u_n)$ : son logarithme est exactement $v_\infty-v_n$. Puisque $e^z=1+z+o(z)$ en $0$, il vient
$$D_n=1+\frac1{12n}+o(1/n).$$
Pour rendre l’écriture exacte à tout rang, définissons $q_n=n(D_n-1)-1/12$. Le développement obtenu signifie que $q_n\to 0$. Avec cette définition,
$$\boxed{n!=\sqrt{2\pi n}\left(\frac ne\right)^n\left(1+\frac1{12n}+\frac{q_n}{n}\right)\qquad(n\ge1)}$$

> [!PIEGE]
> $u_n$ contient $n!$ au dénominateur. Un signe négatif dans le développement de $v_n-v_\infty$ donne donc un signe positif dans celui de la factorielle normalisée.

## Partie III — Étude de deux séries entières et application à une marche aléatoire

On revient à la pièce quelconque : $0<p<1$ et $q=1-p$. L’indice $n$ de $a_n$ ou $b_n$ compte des **paires de pas**, alors que l’exposant $2n$ dans $A(x)$ ou $B(x)$ compte les pas.

### III.A — Loi des pas et série des retours

### Q23
> [!INDICATION]
> Transformer le pas signé en indicateur d’une montée. Relier ensuite la position finale au nombre de montées.

#### Solution
La variable $Y_i=(X_i+1)/2$ vaut $1$ lorsque le pas est $+1$ et $0$ lorsqu’il est $-1$. Ainsi **$Y_1$ suit la loi de Bernoulli de paramètre $p$**. Les $Y_i$ sont indépendantes, car chacune est une fonction du seul $X_i$. Par conséquent, leur somme $H_n$ suit la loi binomiale $\mathcal B(n,p)$.

Il y a $H_n$ montées et $n-H_n$ descentes, soit $S_n=2H_n-n$. L’espérance de $H_n$ vaut $np$ et sa variance $npq$. En appliquant les règles de transformation affine,
$$\boxed{\mathbb E(S_n)=n(2p-1)=n(p-q)}$$
$$\boxed{\operatorname{Var}(S_n)=4npq}$$

### Q24
> [!INDICATION]
> Deux entiers suffisent pendant la simulation. À quel moment de l’itération faut-il tester le passage à l’origine pour exclure l’instant initial ?

#### Solution
On fixe au préalable la variable `p` du module au paramètre de la pièce. À chaque tour, un tirage uniforme inférieur à `p` code une montée. On actualise la position **avant** de tester le retour.

```python
import random

def retours(n):
    position = 0
    nombre = 0
    for _ in range(0, n):
        if random.random() < p:
            position = position + 1
        else:
            position = position - 1
        if position == 0:
            nombre = nombre + 1
    return nombre
```

Après $j$ itérations, `position` vaut $S_j$ et `nombre` compte les zéros parmi $S_1,\ldots,S_j$. Ces propriétés donnent le résultat voulu, aussi pour $n=0$ où la boucle est vide. On n’a pas besoin de stocker la trajectoire.

### Q25
> [!INDICATION]
> Traduire le retour à l’instant $2n$ en une valeur précise du nombre de montées.

#### Solution
Sur $2n$ lancers, finir à l’altitude zéro impose autant de montées que de descentes. Cela revient à $H_{2n}=n$, événement dont on connaît la probabilité par la loi binomiale :
$$\boxed{a_n=\binom{2n}{n}p^n q^n}$$
Cette probabilité comprend les chemins déjà passés en $0$ à des instants strictement compris entre $0$ et $2n$. On ne calcule donc pas encore $b_n$.

### Q26
> [!INDICATION]
> Calculer le quotient de deux termes successifs non nuls. Ne pas oublier l’écart entre deux exposants consécutifs de $x$.

#### Solution
Les factorielles se simplifient dans le quotient :
$$\frac{a_{n+1}}{a_n}=pq\frac{(2n+2)(2n+1)}{(n+1)^2}.$$
Sa limite est $4pq$. Pour la série évaluée en $x\ne 0$, il faut multiplier ce quotient par $x^2$. Le critère de d’Alembert donne donc la convergence absolue si $4pqx^2<1$ et la divergence si $4pqx^2>1$. En $0$ la convergence est immédiate. Le rayon en variable **$x$** est
$$\boxed{R=\frac{1}{2\sqrt{pq}}}$$

> [!PIEGE]
> $1/(4pq)$ serait le rayon dans la variable $z=x^2$, pas celui de la série demandée.

### Q27
> [!INDICATION]
> Comparer $4pq$ à $(p+q)^2$. Si $x=1$ est une extrémité de l’intervalle ouvert de convergence, revenir au terme général pour décider de la convergence en $1$.

#### Solution
Comme $p+q=1$, on a $4pq=1-(p-q)^2\le1$. Si la pièce est biaisée, l’inégalité est stricte et $R>1$. La série converge alors en $1$.

Reste le cas $p=q=1/2$, où $R=1$. Stirling donne l’estimation du coefficient binomial central :
$$\begin{aligned}
\binom{2n}{n}
&\sim\frac{\sqrt{4\pi n}(2n/e)^{2n}}{2\pi n(n/e)^{2n}}\\
&=\frac{4^n}{\sqrt{\pi n}}.
\end{aligned}$$
Le facteur $(pq)^n=4^{-n}$ annule exactement la croissance exponentielle. Il reste $a_n\sim 1/\sqrt{\pi n}$, terme d’une série divergente à termes positifs. **$A(1)$ existe donc si et seulement si $p\ne 1/2$.**

### Q28
> [!INDICATION]
> Dans le développement binomial donné par le cours, isoler le facteur géométrique qui accompagne le coefficient binomial central.

#### Solution
Pour $|z|<1$, on dispose du développement
$$\frac1{\sqrt{1-z}}=\sum_{n=0}^\infty \frac{\binom{2n}{n}}{4^n}z^n.$$
Pour obtenir les termes de Q25 multipliés par $x^{2n}$, il faut prendre $z=4pqx^2$. La condition sur $z$ devient exactement $|x|<R$. D’où
$$\boxed{A(x)=\frac1{\sqrt{1-4pqx^2}}\qquad(|x|<R)}$$
Pour $x=\pm R$, le terme général est le même que dans le cas divergent de Q27, soit $\binom{2n}{n}4^{-n}$. Cela vérifie directement que les bornes ne sont pas incluses.

### III.B — Série du premier retour

### Q29
> [!INDICATION]
> Découper un chemin qui termine en zéro au moment de son premier retour. Quelle contrainte reste-t-il sur le tronçon postérieur à cette coupure ?

> [!INDICATION]
> Pour justifier un produit de probabilités, formuler la seconde contrainte en termes des seuls pas situés après la coupure.

#### Solution
Soit $F_k$ l’événement « le premier retour a lieu au temps $2k$ ». Sur $\{S_{2n}=0\}$, l’un des événements $F_1,\ldots,F_n$ est réalisé, et un seul. Sur $F_k$, on a $S_{2k}=0$ ; la condition finale devient donc $S_{2n}-S_{2k}=0$.

L’événement $F_k$ dépend des $2k$ premiers pas. La différence $S_{2n}-S_{2k}$ ne dépend que des pas suivants. Elle est indépendante de $F_k$ et a la loi de $S_{2(n-k)}$ puisque les pas ont tous même loi et sont indépendants. Ainsi le cas de coupure en $2k$ a pour probabilité $b_k a_{n-k}$. Si $k=n$, aucune condition supplémentaire n’est imposée après la coupure : c’est le facteur $a_0=1$.

En sommant les probabilités des cas disjoints et en ajoutant le terme nul dû à $b_0=0$,
$$\boxed{a_n=\sum_{k=0}^n b_k a_{n-k}\qquad(n\ge1)}$$

> [!METHODE]
> Pour factoriser une probabilité de chemin, la bonne indépendance est celle des **blocs de pas**. Les positions à deux dates différentes ne sont en général pas indépendantes.

### Q30
> [!INDICATION]
> Reconnaître les coefficients d’un produit de Cauchy. Traiter à part le terme constant et justifier la convergence des deux facteurs.

#### Solution
Un premier retour à l’instant $2n$ est en particulier un retour à cet instant ; par conséquent $b_n\le a_n$. Pour $|x|<R$, la série de $B$ converge donc absolument par comparaison à celle de $A$. On peut multiplier les deux séries en regroupant les termes de même degré.

Pour $n\ge1$, le coefficient de $x^{2n}$ dans $BA$ est la somme de Q29, soit $a_n$. Le coefficient constant vaut en revanche $b_0a_0=0$, alors que celui de $A$ vaut $1$. On en déduit précisément
$$\boxed{A(x)B(x)=A(x)-1\quad\text{sur }]-R,R[}$$
C’est tout le domaine commun possible pour cette relation : $A$ diverge aux bornes par Q28 et au-delà par Q26.

### Q31
> [!INDICATION]
> Isoler $B$ après avoir vérifié que la division est permise. Pour examiner les bornes, utiliser la positivité des coefficients de $B$ plutôt que la relation de produit.

#### Solution
Sur $]-R,R[$, la somme $A(x)$ est positive : son terme constant vaut $1$ et les autres termes sont positifs ou nuls. Q30 donne $B(x)=1-1/A(x)$, et Q28 conduit à
$$B(x)=1-\sqrt{1-4pqx^2}\qquad(|x|<R).$$
Cet intervalle suffit pour la déduction par division. Vérifions que **l’identité pour $B$ seule** se prolonge aux deux bornes. Pour tout $N$ et tout $0\le r<R$,
$$\sum_{n=0}^N b_nr^{2n}\le B(r)\le 1.$$
Le membre de gauche est un polynôme : il reste inférieur ou égal à $1$ en $r=R$ par passage à la limite. Les sommes partielles en $R$ sont donc croissantes et bornées ; la série $\sum b_nR^{2n}$ converge. Pour $|x|\le R$, ses termes dominent en valeur absolue ceux de $B(x)$. La série de fonctions converge normalement, donc uniformément, sur ce segment et sa somme y est continue. On obtient
$$\boxed{B(x)=1-\sqrt{1-4pqx^2}\qquad(|x|\le R)}$$

> [!PIEGE]
> La continuité du radical seul ne prouvait pas que la série converge en $R$. Il faut un argument portant sur ses coefficients ou sur ses sommes partielles.

### Q32
> [!INDICATION]
> Distinguer deux vérifications : le signe du radicand et la convergence de la série de probabilités. Pour la seconde, que sait-on des événements de premier retour à des dates distinctes ?

#### Solution
La formule algébrique pose seulement la condition $1-4pq\ge0$. Or $1-4pq=(p-q)^2$ ; la racine est réelle, même lorsque $p=q$. L’expression est donc définie pour **tout** $p\in ]0,1[$.

Le rayon de la série de $B$ vaut au moins $R$ par Q30. S’il dépassait $R$, alors $B$ serait dérivable en $R$. Or, pour $0<r<R$, la formule de Q31 et l’identité $4pq=1/R^2$ donnent
$$\frac{B(R)-B(r)}{R-r}=\frac{\sqrt{R+r}}{R\sqrt{R-r}}.$$
Ce quotient tend vers $+\infty$ quand $r$ tend vers $R$ par valeurs inférieures. Le rayon de la série de $B$ est donc exactement $R$.

Quant à la série en $x=1$, ses sommes partielles ont une interprétation directe :
$$\sum_{k=1}^N b_k=\mathbb P(\text{un premier retour a lieu au plus tard au temps }2N).$$
Elles sont croissantes et majorées par $1$, donc convergentes quel que soit $p$. Pour identifier la somme à l’expression algébrique, on utilise Q31 : $1$ est intérieur à l’intervalle si $p\ne q$, et c’en est une borne incluse si $p=q$. Ainsi
$$\boxed{B(1)=1-|p-q|}$$

### III.C — Probabilité de ne jamais revenir

### Q33
> [!INDICATION]
> Écrire l’événement complémentaire comme une réunion disjointe, en excluant l’instant de départ.

#### Solution
Un retour à un instant strictement positif a nécessairement lieu à un temps pair. S’il existe, il y a un premier temps de retour, donc un unique $k\ge 1$ tel que $F_k$ se réalise. Par additivité sur cette famille disjointe, la probabilité de revenir au moins une fois est $\sum_{k\ge1}b_k=B(1)$. Finalement,
$$\boxed{\mathbb P(\text{aucun retour à l’origine})=|p-q|}$$
Pour une pièce équilibrée, cette probabilité est nulle : le retour est presque sûr. Ce résultat ne précise pas à quel instant il se produira.

## Partie IV — Loi de l’arcsinus

On suppose $p=q=1/2$. Chaque suite de $m$ pas a probabilité $2^{-m}$. On peut donc transformer une égalité de nombres de chemins de même longueur en égalité de probabilités.

### IV.A.1 — Dénombrement des chemins

### Q34
> [!INDICATION]
> Si l’on connaît le nombre de montées et leur place parmi les $n$ pas, reste-t-il un choix à faire pour déterminer le chemin ?

#### Solution
Soit $a$ le nombre de montées. Les $n-a$ autres mouvements sont des descentes ; l’altitude finale est donc $a-(n-a)=2a-n$. Pour arriver en $x$, il faut $a=(n+x)/2$. Deux conditions sont nécessaires : $a$ doit être entier et appartenir à $[0,n]$. Elles reviennent respectivement à $n-x$ pair et $|x|\le n$.

Ces conditions sont aussi suffisantes : tout choix de $a$ places distinctes parmi $n$ pour les montées définit un unique chemin admissible. Ainsi
$$N_{n,x}=
\begin{cases}
\displaystyle\binom{n}{(n+x)/2},& |x|\le n\ \text{et }n-x\text{ pair},\\
0,&\text{sinon}.
\end{cases}$$
Pour une longueur nulle, le chemin vide a déplacement zéro : $N_{0,0}=1$ et tous les autres $N_{0,x}$ sont nuls.

### Q35
> [!INDICATION]
> Compter les chemins qui réalisent le déplacement demandé. Tous les chemins de longueur $n$ sont équiprobables.

#### Solution
L’événement $\{S_n=x\}$ est la réunion des réalisations correspondant aux $N_{n,x}$ chemins de Q34. Ces réalisations sont incompatibles deux à deux et ont toutes la probabilité $2^{-n}$. On trouve donc
$$\boxed{\mathbb P(S_n=x)=\frac{N_{n,x}}{2^n}}$$
Cela donne $2^{-n}\binom{n}{(n+x)/2}$ pour un déplacement de bonne parité entre $-n$ et $n$, et zéro si le déplacement est impossible.

### Q36
> [!INDICATION]
> Reprendre le compteur de Q23 en choisissant le paramètre de la pièce de cette partie.

#### Solution
La variable $H_n=\sum_{i=1}^n(X_i+1)/2$ compte les montées et suit $\mathcal B(n,1/2)$. On cherche la valeur de $H_n$ qui réalise $2H_n-n=x$. Si $(n+x)/2$ est un entier $a$ entre $0$ et $n$, la formule de la loi binomiale donne
$$\mathbb P(H_n=a)=\binom na\left(\frac12\right)^a\left(\frac12\right)^{n-a}.$$
C’est bien la probabilité de Q35. Dans les autres cas, la valeur prescrite n’appartient pas au support de $H_n$ et la probabilité est nulle.

### IV.A.2 — Principe de réflexion

### Q37
> [!INDICATION]
> Pour comparer deux dénombrements, construire une bijection. Choisir un point de raccord à partir duquel le chemin ne sera plus modifié.

> [!INDICATION]
> Pour la réciproque, expliquer pourquoi le chemin de départ négatif et d’arrivée positive possède nécessairement le point de raccord choisi.

#### Solution
Considérons un chemin partant de la hauteur $x>0$, arrivant en $y>0$ et rencontrant l’axe. Soit $\tau$ la première date où il atteint la hauteur zéro. On change le signe de toutes ses hauteurs entre les dates $0$ et $\tau$, puis on conserve les hauteurs suivantes. À gauche de $\tau$, une montée devient une descente et réciproquement ; à la jonction, la hauteur zéro ne change pas. Le résultat est donc encore un chemin autorisé, cette fois de $(0,-x)$ à $(n,y)$.

Inversement, tout chemin de $-x$ à $y$ passe par zéro : ses hauteurs sont entières et ses pas ont taille $1$. On réfléchit sa partie initiale jusqu’au premier zéro. Cette date est inchangée par la réflexion, puisqu’aucune hauteur non nulle n’est transformée en zéro. Les deux constructions sont donc inverses. **Le nombre de chemins contraints du premier type égale le nombre de chemins quelconques du second type.**

### IV.A.3 — Chemins restant d’un même côté de l’axe

### Q38
> [!INDICATION]
> Compter le complémentaire de la contrainte « ne pas toucher l’axe ». Une translation permet ensuite d’utiliser la notation $N$.

#### Solution
Si $n=1$, aucun pas n’est effectué. Il y a un chemin qui évite l’axe si $x=1$, et aucun sinon. Par la convention de Q34, la différence $N_{0,x-1}-N_{0,x+1}$ donne ces mêmes valeurs, puisque $x\ge 1$.

Supposons $n\ge 2$. De $(1,1)$ à $(n,x)$, la durée est $n-1$ et le déplacement vertical $x-1$. Sans contrainte, cela fait $N_{n-1,x-1}$ chemins. Parmi eux, ceux qui touchent l’axe sont en bijection, par Q37 avec origine des temps décalée à $1$, avec les chemins quelconques de $(1,-1)$ à $(n,x)$. Cette fois, le déplacement est $x+1$, d’où $N_{n-1,x+1}$ chemins.

Le nombre de chemins qui **évitent** l’axe s’obtient par soustraction :
$$\boxed{N_{n-1,x-1}-N_{n-1,x+1}}$$

### Q39
> [!INDICATION]
> Fixer l’altitude finale $2k$. Quel est le premier pas d’un chemin strictement positif ? Appliquer Q38 à ce qui suit, mais attribuer au chemin sa probabilité complète.

#### Solution
Notons $E_{n,k}$ l’événement de la question. Le chemin part de $0$ et doit avoir $S_1>0$, donc son premier pas est une montée. Il reste à relier $(1,1)$ à $(2n,2k)$ sans rencontrer l’axe. Comme $k\ge1$, cette contrainte est équivalente à la stricte positivité des hauteurs sur ce tronçon. Q38 donne le nombre de chemins. Multiplié par la probabilité $2^{-2n}$ de chaque chemin complet, il donne
$$\mathbb P(E_{n,k})=2^{-2n}\bigl(N_{2n-1,2k-1}-N_{2n-1,2k+1}\bigr).$$
Pour convertir chaque $N$ en probabilité à la date $2n-1$, on utilise Q35. Le facteur restant est celui du premier pas :
$$\boxed{\mathbb P(E_{n,k})=\tfrac12\left(\mathbb P(S_{2n-1}=2k-1)-\mathbb P(S_{2n-1}=2k+1)\right)}$$

### Q40
> [!INDICATION]
> Sommer Q39 sur les altitudes finales positives. Examiner les annulations entre deux indices $k$ consécutifs.

> [!INDICATION]
> Pour reconnaître un retour en $2n$ pas, regarder d’où peut provenir le dernier pas. Utiliser enfin la symétrie du chemin entier.

#### Solution
À la date $2n$, l’altitude est paire. L’événement « rester strictement positif de $1$ à $2n$ » est donc la réunion disjointe des $E_{n,k}$ pour $k\ge1$. Dans la somme de Q39, la probabilité soustraite pour $k$ est celle ajoutée pour $k+1$. Comme le support de $S_{2n-1}$ est fini, seul subsiste le premier terme, soit $\tfrac12\mathbb P(S_{2n-1}=1)$.

Pour arriver en $0$ au temps $2n$, on peut venir de $1$ par une descente ou de $-1$ par une montée. Le dernier pas est indépendant des précédents et les probabilités d’être en $1$ et en $-1$ sont égales par symétrie. Ainsi
$$\mathbb P(S_{2n}=0)=\tfrac12\bigl(\mathbb P(S_{2n-1}=1)+\mathbb P(S_{2n-1}=-1)\bigr).$$
Cette quantité vaut $\mathbb P(S_{2n-1}=1)$. On obtient la première formule :
$$\boxed{\mathbb P(S_j>0\text{ pour }1\le j\le2n)=\tfrac12\mathbb P(S_{2n}=0)}$$
Enfin, un chemin qui évite $0$ après le départ garde le signe de son premier pas. Les deux possibilités sont incompatibles et équiprobables, en changeant le signe de tous les pas. Par conséquent,
$$\boxed{\mathbb P(S_j\ne0\text{ pour }1\le j\le2n)=\mathbb P(S_{2n}=0)}$$

> [!METHODE]
> Cette dernière égalité porte sur des **probabilités**, pas sur des événements identiques : finir en zéro et éviter zéro jusqu’à la fin sont même incompatibles pour $n\ge1$.

### IV.B — Loi de la dernière visite

Pour éviter un conflit d’indices dans le texte, notons $L_m$ la date du dernier zéro **jusqu’au pas $m$**. La définition initiale du sujet est $T_n=L_{2n}$. Les expressions demandées en Q41, Q42 et Q46 emploient $T_{2n}$ pour cette dernière visite jusqu’au pas $2n$ ; nous y écrivons donc $L_{2n}$. L’effet de la lecture littérale est précisé ci-dessous.

### Q41
> [!INDICATION]
> Pour que $2k$ soit une dernière visite, y a-t-il une contrainte sur les visites strictement antérieures à $2k$ ? Et sur les visites strictement postérieures ?

> [!INDICATION]
> Comme en Q29, exprimer la condition sur le futur au moyen des déplacements comptés à partir de la coupure.

#### Solution
Par définition, $L_m=\max\{0\le j\le m:S_j=0\}$. Pour réaliser $L_{2n}=2k$, il faut et il suffit d’être en zéro au temps $2k$, puis de l’éviter pendant les $2n-2k$ pas restants. Il peut y avoir eu autant de visites antérieures que l’on veut.

Sur $\{S_{2k}=0\}$, l’absence de zéro après $2k$ se teste sur les différences $S_{2k+j}-S_{2k}$. Le vecteur de ces différences, pour $1\le j\le 2n-2k$, se construit à partir des seuls pas postérieurs à $2k$. Il est indépendant de $S_{2k}$ et a même loi que le vecteur des $2n-2k$ premières positions d’une marche partie de zéro. Il en résulte
$$\boxed{\mathbb P(L_{2n}=2k)=\mathbb P(S_{2k}=0)\,\mathbb P(S_j\ne0\text{ pour }1\le j\le 2n-2k)}$$
Pour $k=0$, le premier facteur vaut $1$ ; pour $k=n$, c’est le second qui vaut $1$ (aucun pas restant). Si l’on utilisait littéralement $T_{2n}=L_{4n}$, il resterait $4n-2k$ pas, ce qui n’est pas la durée figurant dans la question.

### Q42
> [!INDICATION]
> La dernière identité de Q40 permet de remplacer le second facteur de Q41. Faire ensuite apparaître les coefficients binomiaux de Q25.

#### Solution
La probabilité de ne pas revenir pendant $2m$ pas vaut $a_m$ d’après Q40 ; elle vaut encore $a_0=1$ pour $m=0$. Ainsi la probabilité cherchée est $a_k a_{n-k}$. Pour la pièce équilibrée, $a_j=\binom{2j}{j}/4^j$. Les puissances de $4$ au dénominateur se regroupent en $4^n$, d’où
$$\boxed{\mathbb P(L_{2n}=2k)=\frac{\binom{2k}{k}\binom{2n-2k}{n-k}}{4^n}\qquad(0\le k\le n)}$$
La formule est symétrique par échange de $k$ et $n-k$. Ainsi, par exemple, ne plus revenir après le départ et avoir sa dernière visite au tout dernier instant ont la même probabilité. Pour l’horizon $4n$ de $T_{2n}$ pris littéralement, la loi serait $a_k a_{2n-k}$ pour $0\le k\le 2n$.

### IV.C — Passage à la loi limite

Les temps renormalisés sont les points $k/n$. Sur un intervalle fixe $[\alpha,\beta]$ intérieur à $]0,1[$, les deux indices $k$ et $n-k$ grandissent ensemble. Cette propriété justifie de contrôler simultanément les deux coefficients binomiaux.

### Q43
> [!INDICATION]
> Faire apparaître le pas $1/n$ d’une somme de Riemann. Que valent les termes de la somme complète pour les points de la grille situés hors de $[\alpha,\beta]$ ?

#### Solution
Notons $\ell_n=\lfloor n\alpha\rfloor$, $h_n=\lfloor n\beta\rfloor$ et $K_n=\{k\in\mathbb Z:\ell_n<k\le h_n\}$. Pour ces indices, $\alpha<k/n\le\beta$ et
$$\frac1n f(k/n)=\frac1{\sqrt{k(n-k)}}.$$
La fonction définie dans l’énoncé est continue sur $[0,1]$ : aux points $\alpha,\beta$, les constantes sont précisément les valeurs du morceau central. La somme de Riemann $\frac1n\sum_{k=1}^n f(k/n)$ tend donc vers $\int_0^1f$.

Les $\ell_n$ premiers termes de la somme non pondérée valent $f(\alpha)$, même si le dernier tombe exactement en $\alpha$. Les $n-h_n$ derniers valent $f(\beta)$. Pour isoler le bloc d’intérêt,
$$\sum_{k\in K_n}\frac1{\sqrt{k(n-k)}}=\frac1n\sum_{k=1}^n f(k/n)-\frac{\ell_n}{n}f(\alpha)-\frac{n-h_n}{n}f(\beta).$$
Comme $\ell_n/n\to\alpha$ et $h_n/n\to\beta$, les quantités retranchées tendent vers les deux intégrales des prolongements constants. Il reste
$$\boxed{\lim_{n\to\infty}\sum_{k\in K_n}\frac1{\sqrt{k(n-k)}}=\int_\alpha^\beta\frac{dt}{\sqrt{t(1-t)}}}$$

### Q44
> [!INDICATION]
> Écrire séparément les corrections de Stirling pour $(2n)!$ et pour chacun des deux facteurs $n!$. Ne développer leur quotient qu’après avoir simplifié le facteur principal.

> [!INDICATION]
> Pour passer d’un développement asymptotique à l’égalité demandée, définir la suite inconnue à partir de la différence exacte.

#### Solution
Le facteur principal de $\binom{2n}{n}$ a déjà été trouvé en Q27 : c’est $4^n/\sqrt{\pi n}$. Par Q22, le facteur de correction de $(2n)!$ est $1+1/(24n)+o(1/n)$. Pour $(n!)^2$, il est le carré de $1+1/(12n)+o(1/n)$, donc vaut $1+1/(6n)+o(1/n)$. Posons
$$d_n=\frac{\sqrt{\pi n}}{4^n}\binom{2n}{n}\qquad(n\ge 1).$$
En utilisant $1/(1+h)=1-h+o(h)$, on en déduit
$$\begin{aligned}
d_n&=\left(1+\frac1{24n}+o(1/n)\right)\left(1-\frac1{6n}+o(1/n)\right)\\
&=1-\frac1{8n}+o(1/n).
\end{aligned}$$
Définissons maintenant $\varepsilon_n=8n(1-d_n)$. Sa limite est $1$ et, **par définition**, l’égalité suivante est exacte :
$$\boxed{\binom{2n}{n}=\frac{4^n}{\sqrt{\pi n}}\left(1-\frac{\varepsilon_n}{8n}\right)\quad(n\ge 1)}$$
La suite peut être indexée par $\mathbb N$ en prenant par exemple $\varepsilon_0=1$ ; on n’évalue pas la formule en $n=0$.

### Q45
> [!INDICATION]
> Pour chaque terme de la somme, isoler le facteur principal de Q44. Le produit des deux facteurs correctifs doit être contrôlé pour tous les $k$ de la somme.

> [!INDICATION]
> Minorer séparément $k$ et $n-k$ par des multiples positifs de $n$. Peut-on alors sortir de la somme une borne sur l’erreur relative ?

#### Solution
Pour $k\in K_n$, le coefficient de Q42 peut se réécrire
$$\frac{\binom{2k}{k}\binom{2n-2k}{n-k}}{4^n}=\frac{d_kd_{n-k}}{\pi\sqrt{k(n-k)}}.$$
Comme $\varepsilon_m\to 1$, il existe $M$ tel que $|\varepsilon_m|\le M$ pour tout $m\ge 1$. La formule $d_m=1-\varepsilon_m/(8m)$ donne alors les deux bornes
$$\begin{aligned}
|d_k-1|&\le\frac{M}{8n\alpha},\\
|d_{n-k}-1|&\le\frac{M}{8n(1-\beta)}.
\end{aligned}$$
En effet, sur notre bloc, $k>n\alpha$ et $n-k\ge n(1-\beta)$. En développant le produit de $1+(d_k-1)$ par $1+(d_{n-k}-1)$, on obtient $|d_kd_{n-k}-1|\le C/n$ avec une constante $C$ indépendante de $k$ et de $n$.

La différence des deux sommes demandées est donc majorée en valeur absolue par
$$\frac{C}{\pi n}\sum_{k\in K_n}\frac1{\sqrt{k(n-k)}}.$$
La somme est bornée puisqu’elle converge par Q43. On a donc **une différence $O(1/n)$, en particulier de limite nulle**.

> [!PIEGE]
> Le nombre de termes croît avec $n$. On ne peut pas conclure en disant que chaque différence tend vers zéro : il faut une borne sur leur somme. Les conditions $\alpha>0$ et $\beta<1$ fournissent ici l’uniformité nécessaire.

### Q46
> [!INDICATION]
> Identifier d’abord exactement l’événement associé aux indices $\lfloor n\alpha\rfloor+1,\ldots,\lfloor n\beta\rfloor$. Comparer ensuite avec l’intervalle fermé demandé.

> [!INDICATION]
> Pour évaluer l’intégrale limite, poser $t$ égal au carré d’une fonction trigonométrique et préciser l’intervalle choisi pour l’angle.

#### Solution
L’égalité $L_{2n}=2k$ correspond à $L_{2n}/(2n)=k/n$. La somme des masses de Q42 sur $K_n$ est donc la probabilité d’appartenir à $]\alpha,\beta]$. D’après Q45, elle a la même limite que la somme de Q43 divisée par $\pi$.

Si $n\alpha$ n’est pas entier, fermer l’intervalle en $\alpha$ ne change rien. Si $k=n\alpha$ est entier, cela ajoute un atome de masse $d_kd_{n-k}/(\pi\sqrt{k(n-k)})$ pour $n$ assez grand. Les $d_m$ sont bornés et le dénominateur est alors $\pi n\sqrt{\alpha(1-\alpha)}$ : l’ajout tend vers zéro. Ainsi la probabilité pour l’intervalle **fermé** tend vers
$$\frac1\pi\int_\alpha^\beta \frac{dt}{\sqrt{t(1-t)}}.$$
Posons $t=\sin^2\theta$ avec $0<\theta<\pi/2$. Alors $dt=2\sin\theta\cos\theta\,d\theta$ et $\sqrt{t(1-t)}=\sin\theta\cos\theta$. L’intégrale est donc celle de la constante $2/\pi$ entre les angles correspondant aux deux bornes :
$$\boxed{\lim_{n\to\infty}\mathbb P\left(\frac{L_{2n}}{2n}\in[\alpha,\beta]\right)=\frac2\pi\left(\arcsin\sqrt\beta-\arcsin\sqrt\alpha\right)}$$
Avec la notation initiale du texte, $L_{2n}=T_n$. Si l’on prend à la lettre $T_{2n}=L_{4n}$ tout en divisant par $2n$, la variable est deux fois la fraction du temps total écoulée à la dernière visite. Sa limite sur $[\alpha,\beta]$ est alors $\frac2\pi(\arcsin\sqrt{\beta/2}-\arcsin\sqrt{\alpha/2})$, en appliquant le résultat précédent à l’horizon $4n$.

> [!METHODE]
> Un contrôle probabiliste du résultat consiste à revenir à la symétrie $k\leftrightarrow n-k$ de Q42. La probabilité d’une dernière visite au plus à mi-parcours vaut $1/2$ à la moitié de l’atome central près. Cet atome, lorsqu’il existe, est d’ordre $1/n$ : on retrouve la limite $1/2$ sans intégrer jusqu’à une borne singulière.

## Bilan

- **Intégrales à paramètre.** Repérer si la variable intervient dans l’intégrande ou dans une borne. Pour une limite sous l’intégrale, chercher séparément limite simple et domination intégrable ; les deux tâches sont distinctes.
- **Amélioration d’un équivalent.** Une fois la constante principale connue, prendre le logarithme, estimer ses différences successives puis sommer la queue. Le signe se vérifie en écrivant d’abord le télescopage fini.
- **Découpage d’une marche.** Au premier retour, la contrainte porte sur le tronçon *avant* la coupure ; à la dernière visite, elle porte sur le tronçon *après*. Cette distinction explique la convolution de Q29 et le produit simple de Q42.
- **D’une loi discrète à une intégrale.** Identifier le pas de grille, contrôler uniformément les erreurs et vérifier les bornes incluses. Ici la densité limite $1/(\pi\sqrt{t(1-t)})$ est plus grande près de $0$ et de $1$ qu’au milieu : la dernière visite n’est pas répartie uniformément sur la durée de la marche.
