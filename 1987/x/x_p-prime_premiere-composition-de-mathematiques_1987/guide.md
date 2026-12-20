# X P prime — Première composition de mathématiques 1987 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4f5186f86b6a1e399e2ec25a5eb46db2b06e5532#diff-d2b851413dd20951d88b42ca65974d901bb3bcc99f49751f3b1fdc264d3ca740) |

## Présentation du sujet

Cette composition de quatre heures établit des inégalités entre les normes uniformes d'une fonction réelle sur $\mathbb R$ et de ses dérivées. La partie I détermine un noyau d'intégration et sa série de Fourier. La partie II borne la dérivée première à l'aide de la dérivée seconde et établit l'optimalité de la borne. La partie III utilise la dérivée troisième pour borner les deux dérivées intermédiaires, puis étudie le cas d'égalité pour la dérivée première.

On note $\mathcal C_2$ l'espace des fonctions de classe $C^2$ bornées avec leurs deux premières dérivées. Dans $\mathcal C_3$, la dérivée troisième est continue et bornée. Dans $\mathcal E_3$, elle est bornée et en escalier hors d'un ensemble localement fini. La norme d'une dérivée en escalier est prise sur son domaine de définition, comme dans l'énoncé.

Les premiers calculs de Fourier et les identités de Taylor peuvent être traités assez vite. Il vaut la peine de réserver du temps pour les constructions périodiques et pour III.3.c, où il faut raisonner sur une suite de points proches du maximum. Pour travailler avec le guidé, cherchez chaque sous-question avec son repère imprimé avant d'ouvrir l'indication.

## Partie I

On commence par déterminer $A$ à partir d'une identité valable pour toute fonction test. Cette idée revient pour les questions d'unicité. La fin de la partie compare la dérivation formelle de la série à la dérivée du noyau.

Pour une fonction $2\pi$-périodique, le coefficient constant de la série réelle est la moyenne sur une période. Pour les autres coefficients, l'orthogonalité des sinus et des cosinus explique le facteur $1/\pi$ des intégrales. À un raccord, les valeurs latérales interviennent dans la somme de Fourier. Une modification de la valeur au seul point de raccord laisse tous les coefficients inchangés.

### Q1

> [!INDICATION]
> Cherchez une fonction test dont la dérivée troisième soit constante sur le segment d'intégration.

> [!INDICATION]
> Un produit par une coupure permet de garder un polynôme sur ce segment tout en respectant les hypothèses de bornitude.

#### Solution

**I.1.a.** On choisit $f$ égale à $t^3/6$ sur un voisinage de $[-\pi,\pi]$ et à support compact, en multipliant le polynôme par une coupure lisse. Alors $f\in\mathcal C_3$ et $f'''$ vaut $1$ sur l'intervalle. Comme $f'(0)=0$ et que les deux valeurs aux bornes sont opposées, l'identité donnée fournit

$$
\boxed{\int_{-\pi}^{\pi}A(t)\,dt=-\frac{\pi^3}{3}}.
$$

> [!METHODE]
> Pour réaliser une dérivée prescrite sur un segment, prenez la primitive d'ordre voulu puis multipliez-la par une coupure égale à un sur un voisinage du segment. Sur $[0,1]$, intégrez $s^3(1-s)^3$ de $0$ à l'abscisse courante, puis normalisez la valeur finale à $1$. Ce raccord polynomial passe de $0$ à $1$ avec les trois premières dérivées nulles aux deux extrémités.

### Q2

> [!INDICATION]
> Pour faire apparaître un coefficient de Fourier, choisissez $f$ de sorte que $f'''$ soit proportionnelle à un sinus ou à un cosinus.

#### Solution

**I.1.b.** Pour $n\ge 1$, on teste l'identité avec $f(t)=\sin(nt)$, puis avec $f(t)=\cos(nt)$. Le premier test donne

$$
-n^3\int_{-\pi}^{\pi}A(t)\cos(nt)\,dt=2\pi n.
$$

Le second donne

$$
n^3\int_{-\pi}^{\pi}A(t)\sin(nt)\,dt=0.
$$

Avec la convention $a_n=\pi^{-1}\int_{-\pi}^{\pi}A(t)\cos(nt)\,dt$, on obtient la série réelle

$$
\boxed{-\frac{\pi^2}{6}-2\sum_{n=1}^{\infty}\frac{\cos(nt)}{n^2}}.
$$

Elle converge absolument et uniformément. En tout $t$, sa somme vaut la moyenne des deux limites latérales de $A$. En effet, pour une fonction $2\pi$-périodique $F$ de classe $C^1$ par morceaux, la formule de la somme partielle $S_N(F)$ s'obtient en sommant les cosinus. Si $m_t$ désigne la moyenne des limites latérales de $F$ en $t$, elle donne

$$
S_N(F)(t)-m_t
=\frac{1}{\pi}\int_0^\pi
\frac{F(t+u)+F(t-u)-2m_t}{2\sin(u/2)}
\sin\bigl((N+\tfrac12)u\bigr)\,du.
$$

Le quotient est borné et continu par morceaux, y compris au voisinage de $u=0$ grâce à la régularité latérale. On peut l'approcher dans l'intégrale à une précision arbitraire par une fonction en escalier. Sur chaque marche, l'intégrale du sinus tend vers zéro par calcul d'une primitive. Cela prouve la convergence annoncée. La somme coïncide donc avec $A$ en tout point où $A$ est continue. Comme $A$ et sa somme ont les mêmes coefficients de Fourier, elles sont égales presque partout ; la somme étant continue, les deux limites latérales de $A$ valent alors la valeur de la somme en tout point. Les éventuels écarts portent sur les valeurs aux points de découpe. **Si $A$ est continue sur $\mathbb R$, elle est unique.**

Pour retrouver la formule de convergence, on peut écrire la somme partielle comme l'intégrale de $F(t-u)D_N(u)/(2\pi)$ sur $[-\pi,\pi]$, avec

$$
D_N(u)=1+2\sum_{k=1}^N\cos(ku).
$$

Le noyau est pair et sa moyenne vaut $1$ par intégration des cosinus. Après avoir soustrait la constante $m_t$, on regroupe les contributions de $u$ et $-u$. La somme finie des cosinus s'écrit

$$
D_N(u)=\frac{\sin((N+\tfrac12)u)}{\sin(u/2)}.
$$

L'argument par fonctions en escalier s'applique alors au quotient qui multiplie le sinus. Si l'erreur d'approximation du quotient dans l'intégrale du module est au plus $\eta$, l'erreur après multiplication par le sinus reste au plus $\eta$, quel que soit $N$.

### Q3

> [!INDICATION]
> Développez les deux différences en $0$ à l'ordre deux, avec restes intégraux. Repérez le terme polynomial qui disparaît par soustraction.

> [!INDICATION]
> Remettez les bornes du reste associé à $-\pi$ dans l'ordre croissant avant de réunir les deux intégrales.

#### Solution

**I.1.c.** Les formules de Taylor avec reste intégral en $0$, aux deux extrémités, sont

$$
f(\pi)-f(0)=\pi f'(0)+\frac{\pi^2}{2}f''(0)
+\frac12\int_0^\pi(\pi-t)^2f'''(t)\,dt
$$

et

$$
f(-\pi)-f(0)=-\pi f'(0)+\frac{\pi^2}{2}f''(0)
-\frac12\int_{-\pi}^0(\pi+t)^2f'''(t)\,dt.
$$

En les soustrayant, on voit que le prolongement $2\pi$-périodique de la fonction suivante satisfait l'identité. Il est continu et de classe $C^1$ par morceaux, donc Q2 l'identifie à $A$.

$$
\boxed{A(t)=-\frac12(\pi-|t|)^2}\qquad\text{sur }[-\pi,\pi].
$$

Le tracé se compose de deux arcs paraboliques concaves, à tangente horizontale aux extrémités. Leurs pentes latérales à l'origine sont $-\pi$ à gauche et $\pi$ à droite.

```text
         (−π, 0) ●──╮             ╭──● (π, 0)
                     ╲           ╱
                       ╲       ╱
                         ╲   ╱
                           ●
                       (0, −π²/2)
```

> [!METHODE]
> La soustraction garde le terme impair de degré un et élimine le terme pair de degré deux. Le polynôme dans le noyau se lit dans les deux restes. Aux bornes opposées, la valeur zéro et les tangentes horizontales rendent le raccord périodique dérivable.

### Q4

> [!INDICATION]
> Calculez les coefficients de la dérivée par morceaux de $A$ par intégration par parties. Examinez les raccords du prolongement périodique.

#### Solution

**I.2.a.** La série dérivée terme à terme est $2\sum_{n\ge 1}\sin(nt)/n$. C'est la série de Fourier de la dérivée par morceaux de $A$. En effet, l'intégration par parties sur les deux morceaux donne un coefficient de sinus égal à $-na_n$ et des coefficients de cosinus nuls. Les termes de bord intérieurs s'annulent par continuité de $A$, et ceux aux extrémités par périodicité.

La dérivée est continue aux points où elle existe, y compris à $\pm\pi$ où les pentes latérales valent zéro. Le résultat de convergence de Q2 s'applique à cette dérivée par morceaux. **La série converge vers $A'(t)$ pour tout $t\in[-\pi,\pi]\setminus\{0\}$.** En $0$, les pentes latérales de $A$ diffèrent.

Le coefficient de sinus de $A'$ se calcule plus précisément par

$$
\frac1\pi\int_{-\pi}^{\pi}A'(t)\sin(nt)\,dt
=-\frac n\pi\int_{-\pi}^{\pi}A(t)\cos(nt)\,dt.
$$

Sa moyenne est nulle car l'intégrale de la dérivée par morceaux vaut la variation de $A$ sur une période. Pour le coefficient de cosinus, l'intégration par parties donne $n$ fois le coefficient de sinus de $A$, qui vaut zéro.

> [!PIEGE]
> La convergence uniforme de la série de $A$ ne suffit pas pour dériver sa somme. Ici, on identifie d'abord la série dérivée à une autre série de Fourier, puis on applique le résultat de convergence aux points pertinents.

### Q5

> [!INDICATION]
> À l'origine, évaluez les termes de la série dérivée. Sur les deux ouverts adjacents, utilisez son lien avec les pentes de $A$.

#### Solution

**I.2.b.** Chaque terme de la série dérivée s'annule en $0$. Ailleurs, on différencie l'expression de Q3. On obtient

$$
\boxed{B(t)=
\begin{cases}
-\pi-t & \text{sur }[-\pi,0[,\\
0 & \text{en }0,\\
\pi-t & \text{sur }]0,\pi].
\end{cases}}
$$

Le graphe comporte deux segments de pente $-1$. Les extrémités ouvertes sont $(0,-\pi)$ et $(0,\pi)$. Le point $(0,0)$ appartient au graphe.

```text
                           ○ (0, π)
                               ╲
                                   ╲
         (−π, 0) ●         ●           ● (π, 0)
                     ╲     0
                         ╲
                           ○ (0, −π)
```

> [!METHODE]
> Pour placer les trois points de même abscisse sur le croquis, distinguez la limite venant de la gauche, la limite venant de la droite et la valeur de la somme en zéro. Les deux ronds ouverts matérialisent les limites. Le point plein représente la valeur en zéro.

### Q6

> [!INDICATION]
> Intégrez séparément de chaque côté de zéro. À la borne commune, utilisez la trace de $B$ venant de l'intérieur de chaque morceau.

#### Solution

**I.2.c.** Pour $f\in\mathcal C_2$, on intègre par parties sur $[-\pi,0]$ et $[0,\pi]$ en utilisant les limites latérales de $B$. La pente $-1$ apporte l'intégrale de $f'$ sur le segment. Les termes en $\pm\pi$ s'annulent et ceux en $0$ donnent $-2\pi f'(0)$. D'où

$$
\boxed{\int_{-\pi}^{\pi}B(t)f''(t)\,dt=f(\pi)-f(-\pi)-2\pi f'(0)}.
$$

La contribution du morceau de gauche s'écrit

$$
\int_{-\pi}^{0}B(t)f''(t)\,dt=-\pi f'(0)+f(0)-f(-\pi).
$$

Celle du morceau de droite vaut

$$
\int_{0}^{\pi}B(t)f''(t)\,dt=-\pi f'(0)+f(\pi)-f(0).
$$

Les termes en $f(0)$ se compensent. Les termes en $f'(0)$ ont le même signe parce que $0$ sert de borne supérieure pour le premier morceau et de borne inférieure pour le second.

### Q7

> [!INDICATION]
> Soustrayez les identités des deux noyaux. Si leur différence est non nulle sur un petit intervalle, testez-la contre une dérivée seconde lisse, de signe fixe et concentrée dans cet intervalle.

#### Solution

**I.2.d.** Soit $\widetilde B$ un noyau de classe $C^1$ par morceaux donnant la même intégrale. Posons $D=\widetilde B-B$. Sur l'intérieur d'un morceau commun, si $D$ est non nul en un point, il garde un signe strict sur un petit intervalle. On choisit une fonction lisse $w$ à support dans cet intervalle, positive ou nulle et non identiquement nulle. Une double primitive de $w$, multipliée par une coupure lisse égale à $1$ au voisinage de $[-\pi,\pi]$, donne $f\in\mathcal C_2$ avec $f''=w$ sur le segment. L'intégrale de $Dw$ serait non nulle, ce qui contredit l'identité.

**Les noyaux admissibles sont exactement les fonctions de classe $C^1$ par morceaux égales à $B$ hors d'un ensemble fini de points.** Modifier ces valeurs ponctuelles laisse l'intégrale inchangée.

> [!METHODE]
> Si la différence des noyaux est continue et non nulle en un point intérieur, elle reste de signe constant et de module minoré sur un voisinage plus petit. Le test concentré dans ce voisinage détecte donc la différence. Le caractère arbitraire de $f''$ sur le segment vient du prolongement par coupure, qui garantit la bornitude globale.

## Partie II

On choisit un pas $T$ pour estimer $f'(a)$ à partir de valeurs proches de $a$. La différence centrée améliore la différence à droite. Les dernières questions montrent que l'optimisation en $T$ donne une borne que des fonctions admissibles peuvent approcher.

Si $f$ est $C^2$, la formule de Taylor avec reste intégral s'écrit, pour un déplacement réel $v$,

$$
f(a+v)=f(a)+vf'(a)+\int_0^v(v-t)f''(a+t)\,dt.
$$

Pour $v<0$, les bornes de l'intégrale sont orientées. Le changement de sens apporte un signe supplémentaire. Cette convention évite de deviner la parité du noyau.

### Q8

> [!INDICATION]
> Appliquez Taylor avec reste intégral de $a$ à $a+T$, puis isolez le terme en $f'(a)$.

#### Solution

**II.1.a.** La formule de Taylor à l'ordre un entre $a$ et $a+T$ donne

$$
Tf'(a)=f(a+T)-f(a)+\int_0^T(t-T)f''(a+t)\,dt.
$$

Ainsi $\boxed{H_1(t)=t-T}$ sur $[0,T]$.

On peut aussi intégrer deux fois le théorème fondamental. On écrit $f(a+T)-f(a)$ comme l'intégrale de $f'(a+s)$, puis on développe $f'(a+s)$ autour de $a$. L'intégrale sur le triangle délimité par $0\le t\le s\le T$ pondère $f''(a+t)$ par la longueur $T-t$. Quand on isole $Tf'(a)$, ce coefficient change de signe.

### Q9

> [!INDICATION]
> Prenez la valeur absolue de l'identité et calculez l'aire sous $|H_1|$. Le majorant obtenu est indépendant de $a$.

#### Solution

**II.1.b.** Dans cette partie, posons $M=\|f\|$ et $N=\|f''\|$. La différence des deux valeurs de $f$ est majorée en module par $2M$. L'intégrale de $|H_1|$ vaut $T^2/2$. En divisant par $T$ et en prenant la borne supérieure en $a$, on obtient

$$
\boxed{\|f'\|\le \frac{2M}{T}+\frac{NT}{2}}.
$$

> [!METHODE]
> Pour transformer une identité en majoration uniforme, bornez d'abord séparément le terme de bord et le reste. Le reste est contrôlé par la norme uniforme de la dérivée multipliée par l'intégrale du module du noyau.

### Q10

> [!INDICATION]
> Introduisez aussi le déplacement $-T$. La différence des deux développements fait apparaître deux intégrales sur des demi-segments.

> [!INDICATION]
> Pour l'unicité, reprenez le test localisé de la fin de la partie I.

#### Solution

**II.2.a.** On retranche à la formule de Taylor en $a+T$ celle en $a-T$. L'identité demandée s'écrit

$$
2Tf'(a)=f(a+T)-f(a-T)+\int_{-T}^T H_2(t)f''(a+t)\,dt
$$

avec, par exemple,

$$
\boxed{H_2(t)=
\begin{cases}
T+t & \text{sur }[-T,0[,\\
0 & \text{en }0,\\
t-T & \text{sur }]0,T].
\end{cases}}
$$

Le test de Q7 s'applique sur $[a-T,a+T]$ avec une double primitive. Le noyau est **unique à des valeurs ponctuelles près**, sous la condition de régularité par morceaux.

Pour vérifier le signe sur le demi-segment négatif, le développement orienté donne

$$
f(a-T)=f(a)-Tf'(a)+\int_{-T}^0(T+t)f''(a+t)\,dt.
$$

Ce reste est soustrait dans la différence des deux développements. Il revient donc avec un signe positif dans la formule pour $2Tf'(a)$. Le noyau possède un saut à l'origine et sa valeur au point de saut est libre.

### Q11

> [!INDICATION]
> Comparez l'amplitude maximale de la différence des valeurs de $f$ et la masse du nouveau noyau avec celles de Q9. Tenez compte du coefficient de $f'(a)$.

#### Solution

**II.2.b.** La différence des valeurs aux deux extrémités est encore bornée en module par $2M$, tandis que $\int_{-T}^T |H_2(t)|\,dt=T^2$. On obtient

$$
\boxed{\|f'\|\le \frac{M}{T}+\frac{NT}{2}}.
$$

Pour un même $T$, cette majoration est inférieure à celle de Q9 de $M/T$.

Les graphes de $|H_2|$ sur les deux demi-segments délimitent deux triangles d'aire $T^2/2$ chacun. Le centrage double la masse du noyau et double le coefficient de $f'(a)$. En revanche, le terme de bord reste une différence de deux valeurs bornées par $M$. C'est ce terme qui bénéficie du centrage.

### Q12

> [!INDICATION]
> Optimisez le membre de droite comme une fonction de $T>0$. Examinez séparément le cas où la norme de la dérivée seconde s'annule.

#### Solution

**II.2.c.** Pour une fonction non constante, $M$ et $N$ sont strictement positifs. La dérivée du majorant en $T$ vaut $-M/T^2+N/2$ et passe du signe négatif au signe positif en

$$
\boxed{T_0=\sqrt{\frac{2M}{N}}}.
$$

La valeur minimale est

$$
\boxed{\|f'\|\le\sqrt{2MN}}.
$$

Si $N=0$, $f$ est affine et sa bornitude la rend constante. Pour $M>0$, le majorant $M/T$ a pour infimum zéro quand $T$ tend vers l'infini. Si $M=0$, tout $T>0$ convient. La borne encadrée vaut également dans ces cas.

On peut retrouver le minimum par l'inégalité arithmético-géométrique. Les deux termes positifs du majorant ont un produit indépendant de $T$,

$$
\frac MT\cdot\frac{NT}{2}=\frac{MN}{2}.
$$

Le minimum de leur somme est obtenu quand les deux termes sont égaux. C'est la même condition que celle donnée par la dérivée.

### Q13

> [!INDICATION]
> Déterminez l'effet de la multiplication sur $\|f\|$, puis l'effet de la dilatation sur la dérivée seconde. Commencez par repérer les cas où les normes initiales peuvent s'annuler.

#### Solution

**II.3.a.** Pour $f$ non constante, on pose

$$
\mu=\frac1M
$$

et

$$
\lambda=\sqrt{\frac{2M}{N}}.
$$

La dilatation $t\mapsto\lambda t$ parcourt $\mathbb R$. La règle de dérivation donne $\|g''\|=\mu\lambda^2N$ pour $g(t)=\mu f(\lambda t)$. Ainsi $\|g\|=1$ et $\|g''\|=2$, et $g\in\mathcal C_2$. **Pour $f$ constante, la normalisation demandée est impossible**, puisque toute fonction obtenue par cette transformation est constante.

> [!METHODE]
> Dans une dilatation avec $\lambda,\mu>0$, la norme d'ordre $j$ est multipliée par $\mu\lambda^j$. L'amplitude règle donc à elle seule l'ordre zéro. L'échelle horizontale règle ensuite l'ordre deux. Cet argument sert aussi à déplacer une suite d'exemples d'un couple de normes vers un autre.

### Q14

> [!INDICATION]
> Appliquez le choix optimal du pas aux normes de la fonction dilatée.

#### Solution

**II.3.b.** Les données normalisées de Q13, reportées dans Q12, donnent

$$
\boxed{T_0=1}
$$

et

$$
\boxed{\|g'\|\le 2}.
$$

Au pas $1$, les deux contributions au majorant de Q11 valent chacune $1$. Pour étudier l'optimalité, on cherchera donc une fonction proche de ce régime dont la pente approche $2$.

### Q15

> [!INDICATION]
> Écrivez la variation de $\theta'$ sur chaque intervalle où $\theta''$ est constante. La continuité de $\theta'$ contrôle les termes aux raccords.

#### Solution

**II.4.a.** Sur tout segment, $\theta'$ est continue et affine par morceaux, puisque $\theta''$ est constante sur chacun des intervalles de l'escalier. On intègre sur les morceaux et les valeurs aux raccords se télescopent. Pour tous $x$ et $y$,

$$
\theta'(y)-\theta'(x)=\int_x^y\theta''(s)\,ds.
$$

Une seconde intégration donne la formule de Taylor à reste intégral utilisée en Q10. L'identité centrée vaut donc pour $\theta$.

> [!PIEGE]
> L'identité intégrale repose sur la continuité de $\theta'$. Des sauts de $\theta'$ ajouteraient des termes que l'intégrale des pentes entre les raccords ne compte pas.

### Q16

> [!INDICATION]
> Partez de l'origine avec la pente exigée. Sur le premier intervalle de longueur un, choisissez une courbure constante qui ramène cette pente à zéro.

> [!INDICATION]
> L'imparité détermine l'arc à gauche de l'origine. Une symétrie au sommet donne un deuxième arc à droite avant de répéter le motif.

#### Solution

**II.4.b.** On pose

$$
\boxed{\theta(t)=2t-t|t|}\qquad\text{sur }[-1,1]
$$

et on prolonge par $\theta(t+2)=-\theta(t)$. Aux extrémités du segment, les valeurs sont opposées et les deux dérivées premières valent zéro. Le prolongement est donc $C^1$. La formule initiale est impaire, propriété conservée par le prolongement, qui est de période $4$.

Sur $[-1,1]$, $\theta'(t)=2-2|t|$, d'où $\boxed{\theta'(0)=2}$. La fonction y croît de $-1$ à $1$, donc $\boxed{\|\theta\|=1}$ par la symétrie du prolongement. La dérivée seconde vaut $2$ sur $]-1,0[$ et $-2$ sur $]0,1[$, puis se prolonge en escalier, d'où $\boxed{\|\theta''\|=2}$.

Sur $[-1,1]$, le tracé monte de $(-1,-1)$ à $(1,1)$ via $(0,0)$. Sur $[1,3]$, on translate ce tracé de deux unités vers la droite, puis on le réfléchit par rapport à l'axe des abscisses. Les tangentes sont horizontales aux extrema et le point $(2,0)$ a une tangente de pente $-2$. Les arcs sur $[0,2]$ et $[2,3]$ sont donnés par $2t-t^2$ et $-2(t-2)+(t-2)^2$, respectivement.

```text
                          ╭─●─╮ (1, 1)
                       ╭──╯   ╰──╮
       θ = 0      (0, 0) ●         ● (2, 0)
                   ╭──╯             ╰──╮
       (−1, −1) ●──╯                   ╰──● (3, −1)
```

La construction se lit à partir des données en zéro. L'imparité fixe $\theta(0)=0$ et la pente initiale vaut $2$. En prenant une dérivée seconde égale à $-2$ à droite, on obtient à distance $1$ une pente nulle et une hauteur $1$. On peut prolonger ce même arc jusqu'à $2$, où la valeur redevient nulle. L'extension proposée exploite ces données pour raccorder les arcs symétriques avec la bonne pente.

### Q17

> [!INDICATION]
> Essayez une moyenne de translatées de $\theta$ sur un segment centré en zéro. Dérivez-la en traitant les extrémités du segment comme des bornes mobiles.

> [!INDICATION]
> Pour atteindre exactement la norme demandée, placez tout le segment de moyennage dans une zone où $\theta'$ est affine.

#### Solution

**II.4.c.** Pour $0<\varepsilon<1$, on prend la moyenne mobile

$$
\boxed{g_\varepsilon(t)=\frac1{2\varepsilon}
\int_{-\varepsilon}^{\varepsilon}\theta(t+s)\,ds}.
$$

Elle conserve l'imparité et la période $4$. En dérivant l'intégrale écrite avec les bornes $t-\varepsilon$ et $t+\varepsilon$, on trouve

$$
g_\varepsilon'(t)=\frac{\theta(t+\varepsilon)-\theta(t-\varepsilon)}{2\varepsilon}
$$

et

$$
g_\varepsilon''(t)=\frac{\theta'(t+\varepsilon)-\theta'(t-\varepsilon)}{2\varepsilon}.
$$

Ces dérivées sont continues et bornées, donc $g_\varepsilon\in\mathcal C_2$. Les fonctions $\theta$ et $\theta'$ sont $2$-lipschitziennes, la seconde par l'identité de Q15. Appliquée à $\theta$ puis à $\theta'$, la moyenne mobile s'écarte de la fonction initiale d'au plus $(2\varepsilon)^{-1}\int_{-\varepsilon}^{\varepsilon}2|s|\,ds$, soit $\varepsilon$. Ceci donne les deux approximations demandées.

La formule de $g_\varepsilon''$ et le caractère lipschitzien donnent $\|g_\varepsilon''\|\le 2$. Sur $]0,2[$, $\theta'(t)=2-2t$. Comme $1\pm\varepsilon$ sont dans cet intervalle, $g_\varepsilon''(1)=-2$. Ainsi $\boxed{\|g_\varepsilon''\|=2}$.

Comme $\theta$ est $C^1$, on peut aussi écrire $g_\varepsilon'$ directement sous la forme

$$
g_\varepsilon'(t)=\frac{1}{2\varepsilon}\int_{-\varepsilon}^{\varepsilon}\theta'(t+s)\,ds.
$$

Les deux estimations d'erreur reviennent ainsi au même calcul. Le fait que le noyau de moyenne soit pair préserve l'imparité par le changement de variable $s\mapsto -s$.

> [!METHODE]
> Un moyennage sur un petit intervalle fait gagner ici un degré de régularité. La norme de la dérivée seconde est contrôlée par les pentes de $\theta'$ et son maximum est atteint lorsque l'intervalle de moyennage reste dans un seul morceau affine.

### Q18

> [!INDICATION]
> Faites tendre le paramètre de lissage vers zéro et comparez les trois normes. Pour tester la borne à normes fixées, réutilisez la dilatation de Q13.

#### Solution

**II.4.d.** Les approximations de Q17 impliquent $\|g_\varepsilon\|\to1$ et $\|g_\varepsilon'\|\to2$ quand $\varepsilon\downarrow0$. Avec $\|g_\varepsilon''\|=2$, on en déduit

$$
\frac{\|g_\varepsilon'\|}
{\sqrt{\|g_\varepsilon\|\|g_\varepsilon''\|}}\longrightarrow\sqrt{2}.
$$

En outre, pour tout couple $M,N>0$, on peut multiplier $g_\varepsilon$ par $\mu_\varepsilon=M/\|g_\varepsilon\|$ et dilater son argument par $\lambda_\varepsilon=\sqrt{N/(2\mu_\varepsilon)}$. Les normes d'ordre zéro et deux de la fonction ainsi obtenue valent exactement $M$ et $N$. Le quotient ci-dessus est invariant par ces transformations, donc la norme de la dérivée première tend vers $\sqrt{2MN}$. **La majoration de Q12 est optimale pour chaque couple admissible de normes.**

> [!PIEGE]
> La fonction $\theta$ a une dérivée seconde en escalier et ne fournit pas directement un exemple de $\mathcal C_2$. L'optimalité sur cette classe vient de l'approximation simultanée de $\theta$ et de $\theta'$, avec contrôle exact de la norme d'ordre deux.

## Partie III

On dispose à présent d'un contrôle sur $f'''$. Le développement à l'ordre deux fournit les deux noyaux à partir du même calcul. L'addition ou la soustraction des développements permet de choisir le terme en dérivée que l'on isole.

Pour tout déplacement réel $v$ et toute fonction $C^3$, la formule avec reste intégral est

$$
f(a+v)=f(a)+vf'(a)+\frac{v^2}{2}f''(a)+\frac12\int_0^v(v-t)^2f'''(a+t)\,dt.
$$

Sur un segment, une fonction continue et affine par morceaux vérifie le théorème fondamental de l'analyse en sommant sur les intervalles de linéarité. C'est cette observation appliquée à $f''$ qui permet de réutiliser le développement pour la classe $\mathcal E_3$.

### Q19

> [!INDICATION]
> Soustrayez les développements en $a+T$ et $a-T$ à l'ordre deux. Pour l'unicité du noyau, adaptez le nombre de primitives dans le test de Q7.

#### Solution

**III.1.a.** Pour $f\in\mathcal C_3$, le reste d'ordre deux dans $f(a+T)$ est $\frac12\int_0^T(T-t)^2f'''(a+t)\,dt$. Dans $f(a-T)$, il vaut $-\frac12\int_{-T}^0(T+t)^2f'''(a+t)\,dt$. En soustrayant les deux développements, le terme en $f''(a)$ disparaît. On obtient

$$
2Tf'(a)=f(a+T)-f(a-T)+\int_{-T}^T K_1(t)f'''(a+t)\,dt
$$

avec

$$
\boxed{K_1(t)=-\frac12(T-|t|)^2}\qquad\text{sur }[-T,T].
$$

Le test de Q7 avec une triple primitive, puis une coupure égale à $1$ au voisinage de $[a-T,a+T]$, prouve l'unicité à des valeurs ponctuelles près. **Le représentant continu est unique.**

Les deux restes sont précédés de signes opposés dans les développements. Dans leur différence, les deux intégrales viennent donc avec un signe plus. Ce signe devient négatif quand on isole $2Tf'(a)$. La formule redonne le noyau de Q3 quand le centre est $0$ et le pas $\pi$.

Avec trois primitives, une fonction lisse test peut être réalisée comme $f'''$ sur le segment. La coupure garantit que $f$ et toutes les dérivées requises restent bornées sur la droite entière.

### Q20

> [!INDICATION]
> Appliquez le raisonnement de Q15 à $f''$, puis intégrez pour retrouver le reste d'ordre deux.

#### Solution

**III.1.b.** Pour $f\in\mathcal E_3$, $f''$ est continue et affine entre les points de raccord. En intégrant sur un segment et en sommant les contributions des morceaux,

$$
f''(y)-f''(x)=\int_x^y f'''(s)\,ds.
$$

En intégrant encore deux fois, on retrouve Taylor avec reste intégral à l'ordre deux. La soustraction de Q19 s'applique donc à cette classe.

Sur un compact, il suffit d'intercaler le nombre fini de raccords entre $x$ et $y$. La continuité de $f''$ assure la compensation des termes de bord intérieurs. Même si une borne est un point où $f'''$ est indéfinie, l'intégrale représente bien la variation de $f''$ jusqu'à cette borne.

### Q21

> [!INDICATION]
> Calculez l'intégrale du module de $K_1$. En divisant l'identité par $2T$, repérez les deux puissances de $T$ à mettre en balance.

#### Solution

**III.1.c.** Dans la partie III, posons $M=\|f\|$ et $L=\|f'''\|$. Comme l'intégrale de $|K_1|$ vaut $T^3/3$, Q19 et Q20 donnent

$$
\|f'\|\le \frac MT+\frac{LT^2}{6}.
$$

Si $M,L>0$, la dérivée du majorant vaut $-M/T^2+LT/3$ et s'annule avec changement de signe en

$$
T_0=\left(\frac{3M}{L}\right)^{1/3}.
$$

On en déduit

$$
\boxed{\|f'\|\le\frac{3^{2/3}}{2}M^{2/3}L^{1/3}}.
$$

Si $M=0$, $f$ est nulle. Si $L=0$, $f''$ est constante, par Q20 dans la classe en escalier et par intégration directe dans $\mathcal C_3$. Alors $f$ est un polynôme de degré au plus deux, constant par bornitude. La borne reste valable.

Pour $M=1$ et $L=24$, le choix optimal est $T_0=1/2$ et la majoration vaut $\boxed{3}$.

L'égalité qui détermine le pas d'optimisation s'écrit

$$
\frac{M}{T_0}=\frac{LT_0^2}{3}.
$$

Au minimum, le terme issu des valeurs de $f$ est donc le double du terme intégral. Dans le cas numérique, les deux contributions valent $2$ et $1$. Cette répartition suggère de rechercher une fonction qui atteint les valeurs extrêmes aux deux bornes du segment et dont la dérivée troisième sature la norme sur tout le segment.

### Q22

> [!INDICATION]
> Au pas optimal de Q21 pour les normes données, cherchez une fonction avec une dérivée troisième constante sur le segment centré en zéro. Imposez la pente en zéro et des pentes nulles aux deux extrémités.

> [!INDICATION]
> Pour prolonger la cubique par alternance de signe, vérifiez aussi le raccord de la dérivée seconde.

#### Solution

**III.1.d.** On pose

$$
\boxed{h(t)=3t-4t^3}\qquad\text{sur }[-1/2,1/2]
$$

et on prolonge par $h(t+1)=-h(t)$. Aux extrémités du segment, les valeurs de $h$ sont $-1$ et $1$. Les dérivées premières valent zéro et les dérivées secondes valent $12$ et $-12$, respectivement. Ces données se raccordent à l'ordre deux sous le prolongement prescrit.

Sur le segment, $h'(t)=3-12t^2$ est positive ou nulle, donc $\|h\|=1$ par monotonie et périodicité. La dérivée troisième vaut alternativement $-24$ et $24$ entre les raccords, donc $\|h'''\|=24$. Le prolongement est dans $\mathcal E_3$ et $h'(0)=3$.

Pour retrouver la cubique, imposez d'abord une dérivée troisième égale à $-24$ sur le segment. Les conditions d'imparité et de pente $3$ en zéro suppriment les constantes d'intégration des ordres zéro et deux et fixent le terme linéaire. Le pas $1/2$ donne alors les valeurs extrêmes de $h$. L'opposition des dérivées secondes aux deux extrémités est le contrôle de raccord supplémentaire par rapport à la construction quadratique de Q16.

### Q23

> [!INDICATION]
> Additionnez les développements de Taylor déjà calculés en Q19. Sur chaque demi-segment, conservez le signe du reste avant de passer celui-ci de l'autre côté de l'identité.

#### Solution

**III.2.a.** On additionne les développements de Q19, valables aussi dans $\mathcal E_3$ par Q20. Les termes en $f'(a)$ s'annulent et les termes en $f''(a)$ s'ajoutent. Avec

$$
\boxed{K_2(t)=-\frac12\operatorname{sgn}(t)(T-|t|)^2}
$$

où $\operatorname{sgn}(0)=0$, on a bien

$$
T^2 f''(a)=f(a+T)+f(a-T)-2f(a)+\int_{-T}^T K_2(t)f'''(a+t)\,dt.
$$

> [!METHODE]
> Avec un développement centré, la somme conserve les puissances paires du pas et la différence conserve les puissances impaires. Cette règle explique la présence de $T^2f''(a)$ dans l'identité. Le signe du reste change d'un côté à l'autre, ce qui donne ici un noyau impair.

### Q24

> [!INDICATION]
> Majorez les trois termes en valeurs de $f$ en tenant compte de leurs coefficients. Calculez la masse du module de $K_2$, puis minimisez en $T$.

#### Solution

**III.2.b.** La combinaison des valeurs de $f$ est majorée en module par $4M$ et l'intégrale de $|K_2|$ vaut $T^3/3$. On obtient

$$
\|f''\|\le \frac{4M}{T^2}+\frac{LT}{3}.
$$

Pour $M,L>0$, la dérivée du majorant vaut $-8M/T^3+L/3$. Le minimum est atteint pour

$$
T_0=\left(\frac{24M}{L}\right)^{1/3}.
$$

Il donne

$$
\boxed{\|f''\|\le 3^{1/3}M^{1/3}L^{2/3}}.
$$

Les cas $M=0$ ou $L=0$ correspondent à des fonctions constantes, comme en Q21. Pour $M=1$ et $L=24$, le choix optimal est $T_0=1$ et la majoration vaut $\boxed{12}$.

Au minimum, le terme en $LT$ est le double de celui en $M/T^2$. Dans le cas numérique, les parts respectives sont $8$ et $4$. La fonction construite en Q22 vérifie $\|h''\|=12$, puisque $h''$ est affine entre les deux valeurs extrêmes $12$ et $-12$. Elle atteint ainsi également la borne sur la dérivée seconde.

### Q25

> [!INDICATION]
> Appliquez la borne optimisée de Q21 et étudiez sa dépendance en chacune des deux normes positives.

#### Solution

**III.3.a.** La condition $\|f'\|=3$ exclut les fonctions constantes et impose $M,L>0$. Le majorant de Q21 est strictement croissant en chacune de ces variables positives et vaut $3$ pour le couple $(1,24)$. Une inégalité stricte sur $M$ ou sur $L$ donnerait une borne strictement inférieure à $3$. Donc

$$
\boxed{\|f\|=1}
$$

et

$$
\boxed{\|f'''\|=24}.
$$

L'inégalité obtenue en Q21 peut s'écrire sous la forme

$$
\frac{\|f'\|}{3}\le M^{2/3}\left(\frac{L}{24}\right)^{1/3}.
$$

Chacun des deux facteurs du membre de droite est au plus $1$. Leur produit doit atteindre $1$, ce qui impose la saturation des deux contraintes simultanément.

### Q26

> [!INDICATION]
> Revenez à l'identité centrée au pas optimal. Écrivez l'écart à la borne comme une somme de deux quantités positives ou nulles.

> [!INDICATION]
> Si le terme intégral s'annule, exploitez la positivité du noyau à l'intérieur et intégrez la dérivée troisième sur le segment.

#### Solution

**III.3.b.** Supposons d'abord $f'(a)=3$. Pour tout $x$, on note $\Delta_x=f(x+1/2)-f(x-1/2)$ et on pose $w(t)=\frac12(1/2-|t|)^2$ sur $[-1/2,1/2]$. L'identité de Q19 avec $T=1/2$ et $\int_{-1/2}^{1/2}24w(t)\,dt=1$ donne

$$
3-f'(x)=2-\Delta_x+\int_{-1/2}^{1/2}w(t)\,[24+f'''(x+t)]\,dt.
$$

Les deux termes du membre de droite sont positifs ou nuls. Pour $x=a$, l'intégrale est donc nulle. Le poids est strictement positif à l'intérieur du segment. Par continuité ou constance sur les morceaux, $f'''$ vaut $-24$ à l'intérieur partout où elle est définie. Aux bornes, la pente intérieure de $f''$ impose la même valeur chaque fois que la dérivée y existe. On a

$$
f''(a+1/2)-f''(a-1/2)=-24.
$$

Il s'ensuit que $\|f''\|\ge 12$. La borne de Q24 donne l'égalité. Si $f'(a)=-3$, on applique le raisonnement à $-f$ et $f'''$ vaut $24$ sur le segment, aux points où elle est définie. Dans les deux cas, $\boxed{\|f''\|=12}$.

L'annulation du premier terme du déficit impose aussi $f(a+1/2)=1$ et $f(a-1/2)=-1$ quand $f'(a)=3$. L'annulation du second impose ensuite la pente de $f''$ sur ce segment. La variation de $f''$ sur le segment vaut $-24$, et Q24 borne $|f''|$ par $12$ : on a donc $f''(a+1/2)=-12$ et $f''(a-1/2)=12$.

> [!PIEGE]
> Le poids est nul aux deux bornes du segment. Pour déterminer la dérivée troisième à une borne où elle existe, utilisez la pente intérieure de $f''$.

### Q27

> [!INDICATION]
> Prenez une suite de points où $f'$ approche sa borne supérieure en valeur absolue. Utilisez l'identité de déficit sur cette suite.

> [!INDICATION]
> Écartez une bande de largeur $\alpha$ à chaque bord pour minorer le poids par une constante strictement positive. Faites tendre $\alpha$ vers zéro après le passage à la limite en $n$.

#### Solution

**III.3.c.** Après un changement global de signe si nécessaire, on choisit une suite $(a_n)$ telle que $f'(a_n)\to3$. Fixons $0<\alpha<1/2$ et posons $b=1/2-\alpha$. Sur $[-b,b]$, le poids de Q26 est au moins $\alpha^2/2$. La même identité de déficit donne

$$
0\le\int_{-b}^{b}[24+f'''(a_n+t)]\,dt
$$

et

$$
\int_{-b}^{b}[24+f'''(a_n+t)]\,dt\le
\frac{2}{\alpha^2}\bigl(3-f'(a_n)\bigr).
$$

Pour cette majoration : $\frac{\alpha^2}{2}\le w$ sur $[-b,b]$ et $24+f'''\ge0$, donc l'intégrale sur $[-b,b]$ est majorée par $\frac{2}{\alpha^2}\int_{-1/2}^{1/2}w(t)\,[24+f'''(a_n+t)]\,dt$ ; cette dernière intégrale est au plus $3-f'(a_n)$, car le terme $2-\Delta_{a_n}$ de l'identité de Q26 est positif. L'intégrale tend donc vers zéro. Par intégration de $f'''$, avec Q20 si nécessaire,

$$
f''(a_n+b)-f''(a_n-b)\longrightarrow -24(1-2\alpha).
$$

Le membre de gauche a un module borné par $2\|f''\|$. On en déduit $\|f''\|\ge12(1-2\alpha)$ pour tout $\alpha$ fixé, puis $\|f''\|\ge12$ en faisant tendre $\alpha$ vers zéro. Avec Q24, on obtient $\boxed{\|f''\|=12}$.

> [!METHODE]
> Quand un supremum n'est pas atteint, une suite de points presque extrémaux permet de faire tendre un déficit intégral vers zéro. Sur le segment entier, le poids du déficit est arbitrairement petit près des bords. La troncature à distance $\alpha$ transforme d'abord le contrôle pondéré en contrôle de la variation de $f''$. Faire ensuite tendre $\alpha$ vers zéro récupère la largeur du segment d'origine.

## Bilan

Les restes intégraux centrés donnent des majorants optimisés par le choix du pas $T$. Pour la borne faisant intervenir $f''$, une approximation de l'extrémale par des fonctions $C^2$ prouve l'optimalité. Pour les bornes faisant intervenir $f'''$, une extrémale cubique par morceaux réalise les valeurs normalisées. La saturation de la borne sur $f'$ impose $\|f''\|=12$ même quand la norme de $f'$ est seulement approchée.

**Méthodes à retenir**

- Identifier un noyau en laissant varier une dérivée de la fonction test. Pour établir l'unicité, il suffit de pouvoir prescrire cette dérivée sur un petit intervalle.
- Centrer les développements de Taylor et choisir leur somme ou leur différence suivant l'ordre de dérivée recherché. Calculer la masse du module du noyau avant d'optimiser le pas.
- Construire une extrémale à partir des conditions d'égalité. Une courbure constante ou une dérivée troisième constante entraîne des arcs polynomiaux, dont il faut vérifier les raccords.
- Décomposer un écart à la borne en termes positifs ou nuls. Quand la borne est seulement approchée, minorer le poids sur un segment intérieur, puis élargir ce segment après le passage à la limite.

**Prérequis à revoir**

Les notions les plus sollicitées sont les coefficients de Fourier, l'intégration par parties, Taylor avec reste intégral, la continuité aux raccords et l'optimisation d'une fonction d'une variable. Les preuves de Q10 et Q19 entraînent à reconnaître le même argument d'unicité malgré le changement d'ordre de dérivation. Q17 est un exemple de régularisation par moyenne mobile. Q26 et Q27 montrent comment exploiter la même identité selon que le maximum est atteint ou approché.
