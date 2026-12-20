# X P prime — Première composition de mathématiques 1987 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4f5186f86b6a1e399e2ec25a5eb46db2b06e5532#diff-923b1050e68755a6b29b94d3158ec41d1b6cd7e7e56c50077502146f2cbe863b) |

## Présentation du sujet

Cette composition de quatre heures établit des inégalités entre les normes uniformes d'une fonction réelle sur $\mathbb R$ et de ses dérivées. La partie I détermine un noyau d'intégration et sa série de Fourier. La partie II borne la dérivée première à l'aide de la dérivée seconde et établit l'optimalité de la borne. La partie III utilise la dérivée troisième pour borner les deux dérivées intermédiaires, puis étudie le cas d'égalité pour la dérivée première.

On note $\mathcal C_2$ l'espace des fonctions de classe $C^2$ bornées avec leurs deux premières dérivées. Dans $\mathcal C_3$, la dérivée troisième est continue et bornée. Dans $\mathcal E_3$, elle est bornée et en escalier hors d'un ensemble localement fini. La norme d'une dérivée en escalier est prise sur son domaine de définition, comme dans l'énoncé.

## Partie I

### Q1

#### Solution

**I.1.a.** On choisit $f$ égale à $t^3/6$ sur un voisinage de $[-\pi,\pi]$ et à support compact, en multipliant le polynôme par une coupure lisse. Alors $f\in\mathcal C_3$ et $f'''$ vaut $1$ sur l'intervalle. Comme $f'(0)=0$ et que les deux valeurs aux bornes sont opposées, l'identité donnée fournit

$$
\boxed{\int_{-\pi}^{\pi}A(t)\,dt=-\frac{\pi^3}{3}}.
$$

### Q2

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

### Q3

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

### Q4

#### Solution

**I.2.a.** La série dérivée terme à terme est $2\sum_{n\ge 1}\sin(nt)/n$. C'est la série de Fourier de la dérivée par morceaux de $A$. En effet, l'intégration par parties sur les deux morceaux donne un coefficient de sinus égal à $-na_n$ et des coefficients de cosinus nuls. Les termes de bord intérieurs s'annulent par continuité de $A$, et ceux aux extrémités par périodicité.

La dérivée est continue aux points où elle existe, y compris à $\pm\pi$ où les pentes latérales valent zéro. Le résultat de convergence de Q2 s'applique à cette dérivée par morceaux. **La série converge vers $A'(t)$ pour tout $t\in[-\pi,\pi]\setminus\{0\}$.** En $0$, les pentes latérales de $A$ diffèrent.

### Q5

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

### Q6

#### Solution

**I.2.c.** Pour $f\in\mathcal C_2$, on intègre par parties sur $[-\pi,0]$ et $[0,\pi]$ en utilisant les limites latérales de $B$. La pente $-1$ apporte l'intégrale de $f'$ sur le segment. Les termes en $\pm\pi$ s'annulent et ceux en $0$ donnent $-2\pi f'(0)$. D'où

$$
\boxed{\int_{-\pi}^{\pi}B(t)f''(t)\,dt=f(\pi)-f(-\pi)-2\pi f'(0)}.
$$

### Q7

#### Solution

**I.2.d.** Soit $\widetilde B$ un noyau de classe $C^1$ par morceaux donnant la même intégrale. Posons $D=\widetilde B-B$. Sur l'intérieur d'un morceau commun, si $D$ est non nul en un point, il garde un signe strict sur un petit intervalle. On choisit une fonction lisse $w$ à support dans cet intervalle, positive ou nulle et non identiquement nulle. Une double primitive de $w$, multipliée par une coupure lisse égale à $1$ au voisinage de $[-\pi,\pi]$, donne $f\in\mathcal C_2$ avec $f''=w$ sur le segment. L'intégrale de $Dw$ serait non nulle, ce qui contredit l'identité.

**Les noyaux admissibles sont exactement les fonctions de classe $C^1$ par morceaux égales à $B$ hors d'un ensemble fini de points.** Modifier ces valeurs ponctuelles laisse l'intégrale inchangée.

## Partie II

### Q8

#### Solution

**II.1.a.** La formule de Taylor à l'ordre un entre $a$ et $a+T$ donne

$$
Tf'(a)=f(a+T)-f(a)+\int_0^T(t-T)f''(a+t)\,dt.
$$

Ainsi $\boxed{H_1(t)=t-T}$ sur $[0,T]$.

### Q9

#### Solution

**II.1.b.** Dans cette partie, posons $M=\|f\|$ et $N=\|f''\|$. La différence des deux valeurs de $f$ est majorée en module par $2M$. L'intégrale de $|H_1|$ vaut $T^2/2$. En divisant par $T$ et en prenant la borne supérieure en $a$, on obtient

$$
\boxed{\|f'\|\le \frac{2M}{T}+\frac{NT}{2}}.
$$

### Q10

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

### Q11

#### Solution

**II.2.b.** La différence des valeurs aux deux extrémités est encore bornée en module par $2M$, tandis que $\int_{-T}^T |H_2(t)|\,dt=T^2$. On obtient

$$
\boxed{\|f'\|\le \frac{M}{T}+\frac{NT}{2}}.
$$

Pour un même $T$, cette majoration est inférieure à celle de Q9 de $M/T$.

### Q12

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

### Q13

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

### Q14

#### Solution

**II.3.b.** Les données normalisées de Q13, reportées dans Q12, donnent

$$
\boxed{T_0=1}
$$

et

$$
\boxed{\|g'\|\le 2}.
$$

### Q15

#### Solution

**II.4.a.** Sur tout segment, $\theta'$ est continue et affine par morceaux, puisque $\theta''$ est constante sur chacun des intervalles de l'escalier. On intègre sur les morceaux et les valeurs aux raccords se télescopent. Pour tous $x$ et $y$,

$$
\theta'(y)-\theta'(x)=\int_x^y\theta''(s)\,ds.
$$

Une seconde intégration donne la formule de Taylor à reste intégral utilisée en Q10. L'identité centrée vaut donc pour $\theta$.

### Q16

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

### Q17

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

### Q18

#### Solution

**II.4.d.** Les approximations de Q17 impliquent $\|g_\varepsilon\|\to1$ et $\|g_\varepsilon'\|\to2$ quand $\varepsilon\downarrow0$. Avec $\|g_\varepsilon''\|=2$, on en déduit

$$
\frac{\|g_\varepsilon'\|}
{\sqrt{\|g_\varepsilon\|\|g_\varepsilon''\|}}\longrightarrow\sqrt{2}.
$$

En outre, pour tout couple $M,N>0$, on peut multiplier $g_\varepsilon$ par $\mu_\varepsilon=M/\|g_\varepsilon\|$ et dilater son argument par $\lambda_\varepsilon=\sqrt{N/(2\mu_\varepsilon)}$. Les normes d'ordre zéro et deux de la fonction ainsi obtenue valent exactement $M$ et $N$. Le quotient ci-dessus est invariant par ces transformations, donc la norme de la dérivée première tend vers $\sqrt{2MN}$. **La majoration de Q12 est optimale pour chaque couple admissible de normes.**

## Partie III

### Q19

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

### Q20

#### Solution

**III.1.b.** Pour $f\in\mathcal E_3$, $f''$ est continue et affine entre les points de raccord. En intégrant sur un segment et en sommant les contributions des morceaux,

$$
f''(y)-f''(x)=\int_x^y f'''(s)\,ds.
$$

En intégrant encore deux fois, on retrouve Taylor avec reste intégral à l'ordre deux. La soustraction de Q19 s'applique donc à cette classe.

### Q21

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

### Q22

#### Solution

**III.1.d.** On pose

$$
\boxed{h(t)=3t-4t^3}\qquad\text{sur }[-1/2,1/2]
$$

et on prolonge par $h(t+1)=-h(t)$. Aux extrémités du segment, les valeurs de $h$ sont $-1$ et $1$. Les dérivées premières valent zéro et les dérivées secondes valent $12$ et $-12$, respectivement. Ces données se raccordent à l'ordre deux sous le prolongement prescrit.

Sur le segment, $h'(t)=3-12t^2$ est positive ou nulle, donc $\|h\|=1$ par monotonie et périodicité. La dérivée troisième vaut alternativement $-24$ et $24$ entre les raccords, donc $\|h'''\|=24$. Le prolongement est dans $\mathcal E_3$ et $h'(0)=3$.

### Q23

#### Solution

**III.2.a.** On additionne les développements de Q19, valables aussi dans $\mathcal E_3$ par Q20. Les termes en $f'(a)$ s'annulent et les termes en $f''(a)$ s'ajoutent. Avec

$$
\boxed{K_2(t)=-\frac12\operatorname{sgn}(t)(T-|t|)^2}
$$

où $\operatorname{sgn}(0)=0$, on a bien

$$
T^2 f''(a)=f(a+T)+f(a-T)-2f(a)+\int_{-T}^T K_2(t)f'''(a+t)\,dt.
$$

### Q24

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

### Q25

#### Solution

**III.3.a.** La condition $\|f'\|=3$ exclut les fonctions constantes et impose $M,L>0$. Le majorant de Q21 est strictement croissant en chacune de ces variables positives et vaut $3$ pour le couple $(1,24)$. Une inégalité stricte sur $M$ ou sur $L$ donnerait une borne strictement inférieure à $3$. Donc

$$
\boxed{\|f\|=1}
$$

et

$$
\boxed{\|f'''\|=24}.
$$

### Q26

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

### Q27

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

## Bilan

Les restes intégraux centrés donnent des majorants optimisés par le choix du pas $T$. Pour la borne faisant intervenir $f''$, une approximation de l'extrémale par des fonctions $C^2$ prouve l'optimalité. Pour les bornes faisant intervenir $f'''$, une extrémale cubique par morceaux réalise les valeurs normalisées. La saturation de la borne sur $f'$ impose $\|f''\|=12$ même quand la norme de $f'$ est seulement approchée.
