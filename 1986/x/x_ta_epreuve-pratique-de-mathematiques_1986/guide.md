# X TA — Épreuve pratique de mathématiques 1986 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/011072148a8fd5af680a59ec098021844db422aa#diff-77b06da7f000b58f1276407efb469a99808afd0c6308cea7ac2941357abab8e6) |

## Présentation du sujet

Cette épreuve de deux heures étudie la fonction $f$ définie par $f(x)=1/x-1/\sin x$ pour $x\notin\pi\mathbb Z$, et prolongée par $f(0)=0$. La Q1 examine ce prolongement au voisinage de zéro. Elle compare ensuite, sur un intervalle fixé, l'intégrale de $f$ à celle de son polynôme de Taylor. Les Q2 et Q3 donnent les variations et la courbure de l'arc central. Les Q4 et Q5 étudient puis dessinent l'arc entre les deux premières asymptotes d'abscisses positives.

Les premières dérivations et les limites donnent rapidement des éléments de tracé. La Q3c demande davantage de temps, car il faut à la fois construire un polynôme à partir d'un signe et exploiter sa factorisation. Une fois $f'$ obtenue, la recherche numérique de Q4b peut se préparer indépendamment du calcul de ce polynôme.

**Rappels de cours.** Un développement limité s'inverse par identification des coefficients lorsque le terme constant est non nul. Le signe de la dérivée donne les variations d'une fonction dérivable, et le signe de la dérivée seconde renseigne sur sa convexité. Pour un polynôme, l'annulation de la valeur et de la dérivée en un point garantit que le facteur linéaire correspondant apparaît au moins deux fois. En dichotomie, on garde à chaque étape un intervalle dont les extrémités encadrent un zéro par des signes opposés.

### Q1

> [!INDICATION]
> a) Factoriser $x$ dans le développement de $\sin x$. Jusqu'à quel ordre faut-il développer le quotient obtenu avant de diviser par $x$ ?

> [!INDICATION]
> b) Employer les formules d'angle moitié pour reconnaître dans $1/\sin x$ une dérivée logarithmique. Traiter la borne zéro par un passage à la limite.

> [!INDICATION]
> Pour interpréter « par défaut », encadrer chaque module entre deux décimaux multiples de $10^{-4}$.

#### Solution

**a)** Le développement du sinus donne

$$\frac{\sin x}{x}=1-\frac{x^2}{6}+\frac{x^4}{120}+O(x^6).$$

On inverse au voisinage de zéro, puis on soustrait les inverses dans la définition de $f$. Pour justifier les coefficients, le produit de $1+\alpha x^2+\beta x^4$ par le développement de $\sin x/x$ doit valoir $1$ à un reste $O(x^6)$ près. Le coefficient de $x^2$ impose $\alpha=1/6$. Le coefficient de $x^4$ impose

$$\beta=\frac{1}{36}-\frac{1}{120}.$$

On obtient ainsi

$$\frac{x}{\sin x}=1+\frac{x^2}{6}+\frac{7x^4}{360}+O(x^6).$$

Comme $f(x)=\frac1x\left(1-\frac{x}{\sin x}\right)$, la division par $x$ fait passer le reste de $O(x^6)$ à $O(x^5)$ :

$$f(x)=-\frac{x}{6}-\frac{7x^3}{360}+O(x^5).$$

Le reste est $o(x^4)$. Les coefficients cherchés sont

$$\boxed{A=0}$$

$$\boxed{B=-\frac16}$$

$$\boxed{C=0}$$

$$\boxed{D=-\frac7{360}}$$

**b)** Posons $t=\pi/2$. Les intégrales demandées sont

$$I=\int_0^t f(x)\,dx.$$

$$J=\int_0^t P(x)\,dx.$$

Sur $]0,t]$, une primitive de $f$ est

$$F(x)=\ln\!\left(\frac{x}{\tan(x/2)}\right).$$

En dérivant $\ln\tan(x/2)$, on obtient

$$\frac{d}{dx}\ln\tan(x/2)=\frac{1}{2\sin(x/2)\cos(x/2)}.$$

La formule de duplication donne $1/\sin x$. Le regroupement des deux logarithmes dans $F(x)$ permet de prendre une limite finie en zéro. Comme $\tan(x/2)\sim x/2$, la limite de $F$ en zéro vaut $\ln 2$. Par continuité de $f$ en zéro et en utilisant $\tan(t/2)=1$, on obtient

$$I=\ln\!\left(\frac{\pi}{4}\right).$$

En intégrant le polynôme $P$ terme à terme, on trouve

$$J=-\frac{\pi^2}{48}-\frac{7\pi^4}{23040}.$$

Les modules valent environ $0{,}2415644753$ et $0{,}2352115343$, respectivement. Leurs valeurs approchées par défaut à $10^{-4}$ sont

$$\boxed{|I|_{\text{défaut}}=0{,}2415}$$

$$\boxed{|J|_{\text{défaut}}=0{,}2352}$$

> [!METHODE]
> Ici, $f(x)$ se calcule en divisant $1-x/\sin x$ par $x$. Il faut donc maîtriser le reste du quotient avant cette division. L'imparité de $f$ permet aussi de contrôler les coefficients des puissances paires.

> [!PIEGE]
> Une valeur par défaut à $10^{-4}$ pour un module $z$ est le décimal $d$ tel que $z$ appartienne à $[d,d+10^{-4}[$. Arrondir $|I|$ au plus proche donnerait ici $0{,}2416$, au-dessus de sa valeur. Par ailleurs, l'intégrale de $P$ se calcule exactement, même si $P$ sert d'approximation à $f$ au voisinage de zéro.

### Q2

> [!INDICATION]
> Mettre $f'$ au même dénominateur. Sur la zone où le cosinus est positif, reconnaître une différence de carrés. Ailleurs, lire le signe directement dans la dérivée.

> [!INDICATION]
> Réécrire la dérivée de $\phi$ à l'aide de $r$, puis partir de $\phi(0)$. Pour la moitié gauche de l'arc, exploiter la parité de la fonction avant de calculer d'autres valeurs.

#### Solution

Pour $x\notin\pi\mathbb Z$, on obtient

$$\boxed{f'(x)=\frac{\cos x}{\sin^2 x}-\frac1{x^2}}$$

Lorsque $\cos x>0$, le numérateur sur le dénominateur commun $x^2\sin^2 x$ est une différence de carrés. Avec les fonctions de l'énoncé,

$$\phi(x)=x-\frac{\sin x}{\sqrt{\cos x}},$$

$$\psi(x)=x+\frac{\sin x}{\sqrt{\cos x}},$$

Comme $\sin^2 x=\cos x\left(\frac{\sin x}{\sqrt{\cos x}}\right)^2$, le numérateur $x^2\cos x-\sin^2 x$ vaut $\cos x\left(x^2-\left(\frac{\sin x}{\sqrt{\cos x}}\right)^2\right)=\cos x\,\phi(x)\psi(x)$, d'où

$$f'(x)=\frac{\cos x}{x^2\sin^2 x}\,\phi(x)\psi(x).$$

Le facteur devant $\phi(x)\psi(x)$ est strictement positif. Pour $\cos x\leq 0$, la formule de $f'$ donne directement $f'(x)<0$.

Sur $]-\pi/2,\pi/2[$, posons $r=\sqrt{\cos x}$. La règle du produit donne

$$\left(\frac{\sin x}{\sqrt{\cos x}}\right)'=\sqrt{\cos x}+\frac{\sin^2 x}{2(\cos x)^{3/2}}.$$

En remplaçant $\sin^2 x$ par $1-r^4$ et en réduisant au même dénominateur, on obtient

$$\left(\frac{\sin x}{\sqrt{\cos x}}\right)'=\frac{1+r^4}{2r^3}.$$

On soustrait ce terme de $1$. Le numérateur résultant s'annule en $r=1$, ce qui donne la factorisation

$$\phi'(x)=\frac{(r-1)(1+r+r^2-r^3)}{2r^3}.$$

Pour $0<r<1$, le second facteur du numérateur est strictement positif, puisque $r^2-r^3\geq 0$. Avec $\phi(0)=0$, il vient $\phi(x)<0$ sur $]0,\pi/2[$, tandis que $\psi(x)>0$ sur ce même intervalle. La fonction $f$ est impaire, donc $f'$ est paire là où elle existe. Le développement de Q1 donne $f'(0)=-1/6$. Ainsi **$f$ est strictement décroissante sur $]-\pi,\pi[$**.

La tangente en l'origine a pour équation

$$y=-\frac{x}{6}.$$

Les deux asymptotes verticales de l'arc sont $x=-\pi$ et $x=\pi$. La limite à droite de $-\pi$ vaut $+\infty$, et celle à gauche de $\pi$ vaut $-\infty$. La Q3 établit la convexité stricte à gauche de l'origine et la concavité stricte à droite. Pour vérifier le sens des limites, du côté intérieur de l'arc, $\sin x$ est négatif près de $-\pi$ et positif près de $\pi$. Le terme $1/x$ reste borné aux deux bords. L'origine est un point d'inflexion, et le tableau ci-dessous donne les points du tracé sur le demi-arc à droite.

| $x$ | $0$ | $\pi/6$ | $\pi/3$ | $\pi/2$ | $2\pi/3$ | $5\pi/6$ | $11\pi/12$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $f(x)$ approché | $0$ | $-0{,}090$ | $-0{,}200$ | $-0{,}363$ | $-0{,}677$ | $-1{,}618$ | $-3{,}516$ |

Placer les points à raison de deux centimètres par unité sur chaque axe et compléter par symétrie centrale. Les pointillés verticaux repèrent $-\pi$ et $\pi$ dans le schéma.

```text
  4  ┆●             │              ┆
     ┆●             │              ┆
     ┆●             │              ┆
     ┆●●            │              ┆
     ┆ ●            │              ┆
     ┆ ●●           │              ┆
     ┆  ●           │              ┆
     ┆  ●●●         │              ┆
     ┆    ●●●●●●    │              ┆
  0  ┆─────────●●●●●●●●●●●─────────┆
     ┆              │    ●●●●●●    ┆
     ┆              │         ●●●  ┆
     ┆              │           ●  ┆
     ┆              │           ●● ┆
     ┆              │            ● ┆
     ┆              │            ●●┆
     ┆              │             ●┆
     ┆              │             ●┆
 -4  ┆              │             ●┆
```

> [!PIEGE]
> Les facteurs $\phi$ et $\psi$ utilisent une racine carrée au dénominateur et supposent $\cos x>0$. Aux abscisses $\pm\pi/2$, la formule de $f'$ reste valable. En zéro, la pente se lit dans le quotient différentiel issu de Q1.

### Q3

> [!INDICATION]
> a) Sur $]0,\pi[$, les deux termes de $f''$ font intervenir des cubes de quantités positives. Comparer ces quantités. Pour b), remplacer séparément le sinus et le facteur à la puissance $-1/3$ par des bornes simples.

> [!INDICATION]
> c) Après dérivation, ramener $s'$ à une quantité positive ou nulle diminuée de $1$. Quelle opération élimine la puissance fractionnaire en conservant le sens de la comparaison ?

> [!INDICATION]
> Pour le signe du quotient, examiner ensemble les deux termes de plus haut degré. Puis revenir de $m$ à $x$ avant d'utiliser la valeur de $s$ en zéro.

#### Solution

**a)** La dérivation de $\cos x/\sin^2 x$ fait apparaître les termes $-1/\sin x$ et $-2\cos^2 x/\sin^3 x$. En les regroupant sur le dénominateur $\sin^3 x$, on simplifie avec l'identité $\sin^2 x+\cos^2 x=1$. La dérivée de $-1/x^2$ fournit l'autre terme. Sur $]0,\pi[$, on trouve donc

$$\boxed{f''(x)=\frac{2}{x^3}-\frac{1+\cos^2 x}{\sin^3 x}}$$

Posons

$$u(x)=\sin x\left(\frac{1+\cos^2 x}{2}\right)^{-1/3}.$$

On a $u(x)>0$ sur cet intervalle et

$$f''(x)=2\left(\frac1{x^3}-\frac1{u(x)^3}\right).$$

Comme $t\mapsto t^{-3}$ décroît strictement sur $]0,+\infty[$, le signe de $f''(x)$ est celui de $s(x)=u(x)-x$.

**b)** Pour $\pi/2\leq x<\pi$, les inégalités $\sin x\leq 1$ et $(1+\cos^2 x)/2\geq 1/2$ donnent

$$s(x)\leq \sqrt[3]{2}-\frac{\pi}{2}.$$

Comme $\sqrt[3]{2}<3/2$ et $3/2<\pi/2$, **$s(x)<0$ sur $[\pi/2,\pi[$**.

**c)** Posons $m=\cos x$ et $a=(1+m^2)/2$. Alors $a'(x)=-m\sin x$. La règle du produit et la dérivation de la puissance donnent

$$s'(x)=ma^{-1/3}+\frac{m\sin^2 x}{3a^{4/3}}-1.$$

On réduit au même dénominateur et on remplace $\sin^2 x$ par $1-m^2$. Il vient

$$s'(x)=\frac{m(5+m^2)}{6a^{4/3}}-1.$$

Le premier terme est positif ou nul. En comparant son cube à $1$ et en multipliant par le dénominateur positif, on obtient le signe de $s'(x)$ par celui de

$$Q(m)=2m^3(5+m^2)^3-27(1+m^2)^4.$$

Plus précisément, si $T$ désigne le premier terme dans l'expression de $s'$, on a

$$T^3-1=\frac{Q(m)}{432a^4}.$$

La comparaison est valable aussi au bord $m=0$. Le développement donne

$$
\begin{aligned}
Q(m)={}&2m^9-27m^8+30m^7-108m^6+150m^5\\
       &-162m^4+250m^3-108m^2-27.
\end{aligned}
$$

Les coefficients sont entiers et premiers entre eux dans leur ensemble, puisque les coefficients extrêmes $2$ et $-27$ sont premiers entre eux. En évaluant le polynôme et ses dérivées, on obtient

$$Q(1)=0.$$

$$Q'(1)=0.$$

$$Q''(1)=-1008.$$

La racine $1$ a donc une multiplicité exactement égale à deux. Dans la division par $(m-1)^2$, le terme $2m^9$ fournit le premier terme $2m^7$ du quotient. En retranchant $2m^7(m-1)^2$, le terme dominant restant est $-23m^8$, qui fournit $-23m^6$ au quotient. En poursuivant selon les puissances décroissantes, on obtient

$$
\begin{aligned}
R(m)={}&2m^7-23m^6-18m^5-121m^4\\
       &-74m^3-189m^2-54m-27.
\end{aligned}
$$

Pour $m\in[0,1]$, les deux premiers termes groupés valent $m^6(2m-23)$ et sont de somme négative ou nulle. Les termes restants sont tous négatifs ou nuls, avec le terme constant strictement négatif. Par conséquent, **$R(m)<0$ sur $[0,1]$**.

Comme $Q(m)=(m-1)^2 R(m)$, on a $s'(x)<0$ pour $0<x\leq\pi/2$. La fonction $s$ est strictement décroissante sur $[0,\pi/2]$. Puisque $s(0)=0$, elle est négative dès que $x>0$ sur cet intervalle. D'après a) et b), on a sur $]0,\pi[$

$$\boxed{f''(x)<0}$$

Par imparité de $f$, sa dérivée seconde est impaire hors de l'origine, ce qui donne $f''(x)>0$ sur $]-\pi,0[$.

> [!METHODE]
> Quand un signe dépend d'une puissance fractionnaire, choisir une puissance entière strictement croissante sur l'ensemble des valeurs comparées. Une fois le polynôme obtenu, les annulations en $1$ expliquent pourquoi diviser par $(m-1)^2$. Sur $[0,1[$, ce carré est strictement positif, si bien que le quotient suffit pour conclure.

### Q4

> [!INDICATION]
> Séparer l'intervalle au point où le cosinus s'annule. Dans la partie où il est positif, reprendre les facteurs de Q2 et repérer celui dont le signe peut changer.

> [!INDICATION]
> Pour la dichotomie, choisir une expression continue sur un intervalle fermé encadrant le zéro. Le numérateur de $f'$ permet d'éviter les divisions par $\sin^2 x$.

> [!INDICATION]
> Dans la dérivée seconde, étudier le signe de chaque terme en tenant compte du signe du sinus sur le nouvel intervalle.

#### Solution

**a)** Sur $]\pi,3\pi/2]$, on a $\cos x\leq 0$, donc $f'(x)<0$. Sur $]3\pi/2,2\pi[$, le cosinus est positif et le sinus est négatif. Ainsi $\phi(x)>0$ et $f'(x)$ a le signe de $\psi(x)$. Avec $r=\sqrt{\cos x}$, on trouve

$$\psi'(x)=1+\frac{1+r^4}{2r^3}.$$

Cette dérivée est strictement positive. De plus, $\psi(x)$ tend vers $-\infty$ à droite de $3\pi/2$ et vers $2\pi$ à gauche de $2\pi$. La continuité et la stricte croissance de $\psi$ assurent un unique zéro $x_0$. La fonction $f$ décroît avant $x_0$ et croît ensuite. **Son minimum sur $]\pi,2\pi[$ est unique et atteint en $x_0$.**

**b)** Pour le calcul, on utilise l'équation équivalente à $f'(x_0)=0$ sur cet intervalle.

$$x_0^2\cos x_0=\sin^2 x_0.$$

On effectue une dichotomie sur la fonction $h(x)=x^2\cos x-\sin^2 x$, de même signe que $f'$ sur $]\pi,2\pi[$. L'intervalle initial $[3\pi/2,5\pi/3]$ convient car

$$h(3\pi/2)=-1.$$

$$h(5\pi/3)=\frac{25\pi^2}{18}-\frac34.$$

Le second résultat est positif. À chaque itération, on calcule le milieu de l'intervalle et on garde le demi-intervalle où les signes aux bornes sont opposés. Si le milieu annule $h$, on s'arrête.

En radians, pour $a=4{,}7565172$ et $b=4{,}7565173$, on trouve $h(a)\simeq-9{,}98\times10^{-7}$ et $h(b)\simeq1{,}31\times10^{-6}$. L'abscisse est donc comprise entre $a$ et $b$. En évaluant $f$ au milieu de l'encadrement, on obtient les approximations

$$\boxed{x_0\simeq 4{,}756517}$$

$$\boxed{f(x_0)\simeq 1{,}211212}$$

Par le théorème des accroissements finis, l'erreur sur $f(x_0)$ est majorée par le produit du demi-écart des bornes par le maximum de $|f'|$ sur l'encadrement. La convexité de c) permet d'évaluer ce maximum aux bornes. Les modules de $f'$ aux deux bornes sont inférieurs à $6\times10^{-8}$, ce qui borne l'erreur de substitution par $3\times10^{-15}$, hors arrondi numérique dans l'évaluation de $f$.

**c)** La formule de Q3a vaut aussi sur $]\pi,2\pi[$. Comme $x>0$ et $\sin x<0$, le terme $2/x^3$ et le terme $-(1+\cos^2 x)/\sin^3 x$ sont tous deux strictement positifs. On en déduit sur $]\pi,2\pi[$

$$\boxed{f''(x)>0}$$

> [!PIEGE]
> Sur $]\pi,2\pi[$, le cube du sinus est négatif. Le signe moins devant le quotient transforme ce terme de $f''$ en contribution positive. Cette convexité est stricte sur tout l'arc.

### Q5

> [!INDICATION]
> Combiner les limites latérales, les variations et la convexité. À quelles abscisses faut-il placer des repères verticaux ? Quel point peut-on placer avec sa tangente ?

> [!INDICATION]
> Calculer quelques ordonnées autour du minimum et près des deux bords. Utiliser les signes et les limites pour décider de quel côté prolonger chaque portion de courbe.

#### Solution

Sur $]\pi,2\pi[$, la courbe est au-dessus de l'axe des abscisses, puisque $1/x>0$ et $-1/\sin x>0$. De part et d'autre de son minimum, elle se rapproche des asymptotes verticales $x=\pi$ et $x=2\pi$. En effet, le sinus tend vers zéro par valeurs négatives aux deux extrémités de l'intervalle, donc $f$ tend vers $+\infty$ à chacune d'elles.

L'arc est **strictement convexe, décroissant jusqu'au minimum puis croissant**, avec une tangente horizontale au point $(x_0,f(x_0))$. Les points suivants permettent le tracé à deux centimètres par unité sur les deux axes. Placer d'abord le minimum, légèrement à droite de $3\pi/2$, puis les points de part et d'autre. En partant du minimum, chaque portion remonte vers son asymptote. Au-delà du cadre du dessin, la courbe se rapproche de plus en plus de son asymptote verticale.

| $x$ | $7\pi/6$ | $5\pi/4$ | $3\pi/2$ | $x_0$ | $5\pi/3$ | $7\pi/4$ | $11\pi/6$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $f(x)$ approché | $2{,}273$ | $1{,}669$ | $1{,}212$ | $1{,}211$ | $1{,}346$ | $1{,}596$ | $2{,}174$ |

Les pointillés verticaux repèrent $\pi$ et $2\pi$ dans le schéma.

```text
  4  ┆ ●                     ● ┆
     ┆ ●●                    ● ┆
     ┆  ●                   ●● ┆
     ┆  ●                   ●  ┆
     ┆  ●                   ●  ┆
     ┆  ●●                  ●  ┆
     ┆   ●                 ●●  ┆
     ┆   ●●                ●   ┆
     ┆    ●●              ●●   ┆
     ┆     ●●            ●●    ┆
     ┆      ●●●        ●●●     ┆
     ┆        ●●●●●●●●●●       ┆
     ┆                         ┆
     ┆                         ┆
     ┆                         ┆
     ┆                         ┆
  0  ┆─────────────────────────┆
```

## Bilan

- **Développement limité.** Factoriser la puissance qui s'annule, inverser le quotient de terme constant non nul, puis vérifier l'ordre du reste après division. La Q1 montre aussi comment exploiter une annulation de singularités dans une primitive.
- **Étude de signe.** Isoler les zones où une transformation est licite. Dans Q2, factoriser une différence de carrés lorsque le cosinus est positif. Dans Q3, comparer des cubes et chercher les facteurs imposés par les annulations d'un polynôme.
- **Calcul et tracé.** Prouver l'unicité du zéro avant de l'encadrer par dichotomie. Pour un arc, les limites indiquent les extrémités, les dérivées fixent les variations et la convexité, et les points numériques permettent de respecter l'échelle.

Pour refaire le sujet, retrouver d'abord les signes de $f'$ et de $f''$ sur chacun des intervalles, puis dessiner les arcs avant de comparer le tracé aux valeurs du tableau. Les notions à revoir en priorité sont l'inversion d'un développement limité et le lien entre dérivée seconde et convexité.
