# ENS-PSL PC — Physique C 2011 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de six heures, avec calculatrice, comporte 87 questions sur la propagation de la lumière dans des milieux inhomogènes. La première partie relie l’indice de l’air à la réponse des électrons liés. La deuxième détermine la trajectoire des rayons et les conditions d’apparition d’un mirage routier. La troisième déduit les lois de l’optique géométrique des équations de Maxwell et les rapproche de la mécanique du point. La dernière applique l’invariance sphérique à la réfraction astronomique et à un dispositif d’invisibilité.

## 1 — Indice optique d’un milieu dilué

### Q1

#### Solution

Dans le visible, l’air à pression ordinaire a un indice d’environ **1,0003**, un verre courant d’environ **1,5** et l’eau d’environ **1,33**. L’air est un milieu dilué. Le verre et l’eau sont des milieux condensés.

### 1.1 — Polarisabilité d’un atome

### Q2

#### Solution

Dans l’équation du mouvement, $\omega_0^2\vec s$ et $\gamma\dot{\vec s}$ sont des accélérations. **$\omega_0$ et $\gamma$ ont donc la dimension de l’inverse d’un temps** et s’expriment en $\mathrm{s}^{-1}$.

### Q3

#### Solution

Le terme en $\vec s$ représente le **rappel électrostatique** qui lie le nuage électronique au noyau, modélisé par une force harmonique. Le terme en $\dot{\vec s}$ modélise l’**amortissement dû au rayonnement** de la charge accélérée. L’atome est isolé, ce qui exclut ici un amortissement par collisions.

### Q4

#### Solution

Dans le référentiel du noyau immobile, le principe fondamental de la dynamique, avec la force de Lorentz sur l’électron, donne

$$
\boxed{m\ddot{\vec s}=-m\omega_0^2\vec s-m\gamma\dot{\vec s}-e\big[\vec E(\vec r_0+\vec s,t)+\dot{\vec s}\times\vec B(\vec r_0+\vec s,t)\big]}.
$$

### Q5

#### Solution

L’échelle spatiale de variation de phase est de l’ordre de $1/k$, soit environ $10^{-7}\,\mathrm m$ dans le visible. L’excursion de l’électron lié dans le régime linéaire est au plus de l’ordre de la taille atomique, $10^{-10}\,\mathrm m$. **On peut évaluer le champ électrique au noyau** puisque $k\|\vec s\|\ll1$.

### Q6

#### Solution

Dans l’onde optique, $B$ est de l’ordre de $E/c$. Le rapport des ordres de grandeur des forces magnétique et électrique est donc

$$
\frac{F_{\mathrm{magn}}}{F_{\text{élec}}}\sim\frac{\omega\|\vec s_0\|}{c}.
$$

Il est de l’ordre de $10^{-3}$ ou moins aux excursions considérées. **L’action magnétique est négligeable.**

### Q7

#### Solution

En régime forcé avec la convention $e^{-i\omega t}$, la dérivation temporelle multiplie une amplitude par $-i\omega$. Avec le champ électrique évalué au noyau, on obtient

$$
\boxed{\vec s_0=-\frac{e}{m}\frac{\vec E_0}{\omega_0^2-\omega^2-i\gamma\omega}}.
$$

### Q8

#### Solution

La séparation entre les charges $+e$ et $-e$ donne $\vec p_0=-e\vec s_0$. Il en résulte

$$
\boxed{\vec p_0=\frac{e^2}{m}\frac{\vec E_0}{\omega_0^2-\omega^2-i\gamma\omega}}.
$$

### 1.2 — Indice optique de l’air

### Q9

#### Solution

La **susceptibilité électrique** $\chi$ est sans dimension puisque $\vec P$ et $\varepsilon_0\vec E$ ont la même unité. En additionnant les moments dipolaires par unité de volume, $\vec P=n_{\mathrm{at}}\vec p_0$, on obtient

$$
\boxed{\chi(\omega)=\frac{n_{\mathrm{at}}e^2}{m\varepsilon_0(\omega_0^2-\omega^2-i\gamma\omega)}}.
$$

### Q10

#### Solution

Avec la convention temporelle de l’énoncé, les équations de Maxwell pour les amplitudes s’écrivent

$$
\nabla\cdot\vec E=\frac{\rho}{\varepsilon_0}
$$

$$
\nabla\cdot\vec B=0
$$

$$
\nabla\times\vec E=i\omega\vec B
$$

$$
\nabla\times\vec B=\mu_0\vec j-\frac{i\omega}{c^2}\vec E.
$$

### Q11

#### Solution

Dans le milieu homogène, les charges de polarisation conduisent à $(1+\chi)\nabla\cdot\vec E=0$. En supposant $1+\chi\ne0$, le champ est de divergence nulle. Le courant de polarisation vaut $\vec j=-i\omega\varepsilon_0\chi\vec E$. Le rotationnel de Maxwell–Faraday, puis Maxwell–Ampère, donnent

$$
\nabla\times(\nabla\times\vec E)=\frac{\omega^2}{c^2}(1+\chi)\vec E.
$$

Le double rotationnel se réduit à $-\Delta\vec E$. Il vient

$$
\boxed{\Delta\vec E+\frac{\omega^2}{c^2}(1+\chi)\vec E=\vec 0}.
$$

### Q12

#### Solution

Pour une amplitude $\vec E(\vec r)=\vec E_{\mathrm p}e^{i\vec k\cdot\vec r}$, le laplacien agit par multiplication par $-\vec k\cdot\vec k$. L’équation est satisfaite si

$$
\boxed{\vec k\cdot\vec k=\frac{\omega^2}{c^2}(1+\chi)}.
$$

La condition $\nabla\cdot\vec E=0$ impose $\vec k\cdot\vec E_{\mathrm p}=0$. Le vecteur d’onde peut être complexe lorsque $\chi$ l’est.

### Q13

#### Solution

La rationalisation de la réponse donne

$$
\frac{|\chi''|}{|\chi'|}=\frac{\gamma\omega}{|\omega_0^2-\omega^2|}.
$$

On demande donc $\gamma\omega\ll|\omega_0^2-\omega^2|$. Pour $\gamma\ll\omega_0$, cela revient à s’écarter de la bande de résonance étroite où $|\omega-\omega_0|$ est de l’ordre de $\gamma/2$. On peut alors prendre

$$
\boxed{\chi\simeq\frac{n_{\mathrm{at}}e^2}{m\varepsilon_0(\omega_0^2-\omega^2)}}.
$$

Dans le régime propagatif où $1+\chi'>0$, la partie imaginaire du nombre d’onde vaut à l’ordre dominant

$$
\operatorname{Im}k\simeq\frac{\omega}{c}\frac{\chi''}{2\sqrt{1+\chi'}}.
$$

L’amplitude décroît suivant $e^{-\operatorname{Im}(k)z}$ dans le sens de propagation. **Le milieu est approximativement transparent** sur les longueurs $z$ telles que $\operatorname{Im}(k)z\ll1$.

### Q14

#### Solution

Pour la branche propagative de nombre d’onde réel positif,

$$
\boxed{v_\varphi=\frac{c}{\sqrt{1+\chi}}}
$$

$$
\boxed{n=\sqrt{1+\chi}}.
$$

La susceptibilité dépend de la pulsation, donc **le milieu est dispersif**.

### Q15

#### Solution

Le passage de la réponse de l’atome isolé à $\vec P=n_{\mathrm{at}}\vec p_0$ assimile le champ local au champ macroscopique. Cela suppose de négliger les champs des dipôles voisins. Dans le régime dilué loin des résonances, $|\chi|\ll1$ et

$$
\boxed{n\simeq1+\frac{\chi}{2}}.
$$

### Q16

#### Solution

La polarisation totale est la somme des réponses des électrons liés. En associant à chaque contribution $j$ une pulsation propre $\omega_j$ et un poids sans dimension $f_j$, on peut écrire, loin des résonances,

$$
\boxed{\chi(\omega)\simeq\frac{n_{\mathrm{at}}e^2}{m\varepsilon_0}\sum_j\frac{f_j}{\omega_j^2-\omega^2}}.
$$

### Q17

#### Solution

Si les résonances qui contribuent sensiblement sont à des pulsations très supérieures à celles du visible, on développe

$$
\frac{1}{\omega_j^2-\omega^2}=\frac{1}{\omega_j^2}+\frac{\omega^2}{\omega_j^4}+O\!\left(\frac{\omega^4}{\omega_j^6}\right).
$$

On obtient $\chi=\chi_0+\chi_2\omega^2+O(\omega^4)$, où $\chi_0$ et $\chi_2$ sont déterminés par les sommes de Q16. En développant la racine carrée, puis en utilisant la longueur d’onde dans le vide $\lambda=2\pi c/\omega$, il vient

$$
\boxed{n(\lambda)=A+\frac{B}{\lambda^2}+O(\lambda^{-4})}.
$$

Ici $A=\sqrt{1+\chi_0}$ et $B=(2\pi c)^2\chi_2/(2A)$.

### Q18

#### Solution

À composition et longueur d’onde fixées, la susceptibilité est proportionnelle à la densité totale de particules. Les fractions molaires étant constantes, la loi des gaz parfaits donne une densité $P/(k_{\mathrm B}T)$. Dans le régime dilué,

$$
\boxed{n(P,T)-1=K(\lambda)\frac{P}{T}},
$$

où $T$ est la température absolue.

### Q19

#### Solution

À pression et longueur d’onde constantes,

$$
n(T)-1=(2{,}92\times10^{-4})\,\frac{273{,}15\,\mathrm K}{T}.
$$

On trouve

$$
\boxed{n(20\,^\circ\mathrm C)-1\simeq2{,}72\times10^{-4}}
$$

$$
\boxed{n(30\,^\circ\mathrm C)-1\simeq2{,}63\times10^{-4}}.
$$

Les indices sont donc environ **1,000272** à $20\,^\circ\mathrm C$ et **1,000263** à $30\,^\circ\mathrm C$.

### Q20

#### Solution

On place une cellule de longueur utile $L$ dans un bras d’un interféromètre à deux faisceaux. On compare la cellule évacuée à la cellule remplie d’air à la pression et à la température voulues. Pour une traversée et une longueur d’onde dans le vide $\lambda$, le déphasage mesuré vaut

$$
\Delta\varphi=\frac{2\pi L}{\lambda}(n-1).
$$

Le nombre $N$ de franges qui défilent, en incluant la fraction de frange finale, donne **$n=1+N\lambda/L$**. Une variation continue de la pression permet de suivre le défilement.

## 2 — Analyse d’un mirage

### Q21

#### Solution

En remontant le rayon à partir de $M$, le vecteur tangent est dirigé vers la droite et vers le bas. Ses composantes sont proportionnelles à $\sin\theta$ et $-\cos\theta$. Ainsi

$$
\boxed{\beta=\cot\theta}.
$$

### Q22

#### Solution

Dans la zone d’indice constant qui contient $M$, le rayon est rectiligne et d’équation $y=l+h-\beta x$. Pour $\beta>0$, son intersection avec $y=l$ est

$$
\boxed{A=\left(\frac{h}{\beta},\,l\right)}.
$$

### Q23

#### Solution

On découpe l’air en couches horizontales d’indice constant. La loi de Descartes conserve $n\sin i$ à chaque interface. À la limite continue, la valeur fixée dans la couche supérieure donne

$$
\boxed{n(y)\sin i(y)=n_0\sin\theta}.
$$

### Q24

#### Solution

Au point $B$, la tangente est horizontale et $\sin i=1$. Comme $\sin\theta<1$, l’indice au point $B$ est inférieur à $n_0$. Avec la monotonie imposée, **$n(y)$ croît du sol vers le haut**.

À pression constante, $n-1$ est proportionnel à $1/T$. On a donc **$T_s>T_0$**, ce qui traduit l’échauffement de l’air au contact de la chaussée ensoleillée.

### Q25

#### Solution

La tangente horizontale donne

$$
\boxed{n_m=n_0\sin\theta}.
$$

Dans le cas limite, le rebroussement a lieu à $y=0$, donc $n_m=n_s$. On en déduit

$$
\boxed{\theta_l=\arcsin\!\left(\frac{n_s}{n_0}\right)}
$$

$$
\boxed{\beta_l=\frac{\sqrt{n_0^2-n_s^2}}{n_s}}.
$$

### Q26

#### Solution

Si $\theta<\theta_l$, alors $n_0\sin\theta<n_s$. Comme $n(y)\ge n_s$, la pente du rayon ne s’annule jamais avant le sol. **En remontant le rayon issu de l’œil, on atteint la chaussée avec une incidence non rasante.**

```text
 y
 ↑ M
 |  \
 |    \
 l······A····················
 |         \
 |             \
 0 O───────────────×─────────→ x
                   impact au sol
```

### Q27

#### Solution

Le prolongement rectiligne de $MA$ coupe le sol en $x_H=(l+h)/\beta$. Une trajectoire à rebroussement exige $\beta\le\beta_l$. La distance apparente minimale correspond au cas rasant.

$$
\boxed{OH_{\min}=\frac{(l+h)n_s}{\sqrt{n_0^2-n_s^2}}}.
$$

### Q28

#### Solution

On assimile la hauteur de l’œil $l+h$ à $1{,}70\,\mathrm m$. Le sol chaud fixe $n_s=n(30\,^\circ\mathrm C)$, tandis que $n_0=n(20\,^\circ\mathrm C)$. Avec les valeurs de Q19, $\beta_l\simeq4{,}24\times10^{-3}$. Il en résulte

$$
\boxed{OH_{\min}\simeq4{,}0\times10^2\,\mathrm m}.
$$

Le rayon doit arriver à moins d’environ $0{,}24^\circ$ de l’horizontale. Il faut une couche d’air nettement plus chaude près du sol et un champ de vision dégagé sur plusieurs centaines de mètres au voisinage de la chaussée.

### Q29

#### Solution

La projection horizontale du vecteur tangent unitaire a pour norme $1/\sqrt{1+y'^2}$. La relation de Q23 devient

$$
\boxed{\frac{n(y)}{\sqrt{1+y'^2}}=n_0\sin\theta}.
$$

### Q30

#### Solution

En élevant la relation précédente au carré,

$$
(n_0\sin\theta)^2(1+y'^2)=n_s^2+ay.
$$

On dérive et on simplifie par $y'$ de part et d’autre de $B$. La courbure prend la même valeur en $B$ par continuité. Il vient

$$
\boxed{y''=\frac{a}{2n_0^2\sin^2\theta}}.
$$

Entre $A$ et $C$, **le rayon décrit un arc de parabole à concavité tournée vers le haut**.

### Q31

#### Solution

Puisque $n_m=n_0\sin\theta$,

$$
\boxed{y''=\frac{a}{2n_m^2}}.
$$

Pour l’air de Q19, $n_m-1$ est de l’ordre de $3\times10^{-4}$. L’approximation $y''\simeq a/2$ change la courbure de moins de $10^{-3}$ en valeur relative. Le gradient, contenu dans $a$, conserve la différence entre les indices.

### Q32

#### Solution

On intègre $y''=a/2$ avec $y(x_A)=l$ et $y'(x_A)=-\beta$. La tangente est continue en $A$ car l’indice y est continu. On obtient

$$
\boxed{y(x)=l+h-\beta x+\frac a4\left(x-\frac h\beta\right)^2}.
$$

### Q33

#### Solution

Le minimum est atteint lorsque $y'=0$. En reportant l’abscisse du minimum dans $y(x)$, on obtient

$$
\boxed{x_B=\frac h\beta+\frac{2\beta}{a}}
$$

$$
\boxed{y_B=l-\frac{\beta^2}{a}}.
$$

### Q34

#### Solution

La condition limite $y_B=0$ donne, dans cette approximation,

$$
\boxed{\beta_l=\sqrt{al}}.
$$

La valeur exacte de Q25 est $\sqrt{al}/n_s$, cohérente avec le remplacement de l’indice par $1$ dans le facteur de courbure.

### Q35

#### Solution

Le point $C$ est le symétrique de $A$ par rapport à la verticale de $B$.

$$
\boxed{C=\left(\frac h\beta+\frac{4\beta}{a},\,l\right)}.
$$

La pente en $C$ est $+\beta$. Au-delà de $C$, le rayon est rectiligne et l’équation $y=l+\beta(x-x_C)$ donne

$$
\boxed{y(x)=\beta x+l-h-\frac{4\beta^2}{a}}.
$$

### Q36

#### Solution

On impose que la branche incidente de Q35 passe par $F$.

$$
\boxed{\frac4a\beta^2-x_0\beta+y_0-l+h=0}.
$$

Si $y_0\ge l$ et $\beta>0$, cette équation implique $x_0=x_C+(y_0-l)/\beta$. L’objet est alors bien sur la branche $x_0\ge x_C$.

### Q37

#### Solution

Le discriminant est $\Delta=x_0^2-16(y_0-l+h)/a$. Pour $x_0\ge0$, la région $S$ est donnée par

$$
\boxed{y_0\in[l,y_P(x_0)]}
$$

$$
y_P(x)=l-h+\frac{ax^2}{16}.
$$

La frontière supérieure $P$ est cette parabole. Elle rencontre $y=l$ à l’abscisse $4\sqrt{h/a}$. Les deux racines sont

$$
\boxed{\beta_\pm=\frac a8\left(x_0\pm\sqrt{x_0^2-\frac{16}{a}(y_0-l+h)}\right)}.
$$

### Q38

#### Solution

Dans la géométrie du sujet, $\beta=\cot\theta\ge0$. Le rebroussement dans l’air ou à sa limite exige $y_B\ge0$, donc $\beta\le\beta_l$. **Les racines admissibles appartiennent à $[0,\beta_l]$.**

Pour $h>0$, le cas $\beta=0$ correspond à un rayon horizontal qui reste à la hauteur de $M$. Cette valeur ne résout pas Q36.

### Q39

#### Solution

À $x$ fixé, la hauteur sur la droite incidente s’écrit

$$
y=y_P(x)-\frac4a\left(\beta-\frac{ax}{8}\right)^2.
$$

La racine $\beta_+$ est du côté décroissant par rapport à $\beta$. Pour qu’elle soit inférieure ou égale à $\beta_l$, il faut $ax/8\le\beta_l$. Sur cette branche décroissante, la condition restante est $y\ge y_D(x)$, avec

$$
y_D(x)=\beta_l x-3l-h.
$$

Ainsi, dans $S$, l’appartenance à $S_+$ est caractérisée par les deux conditions

$$
\boxed{x_0\le x_I}
$$

$$
\boxed{y_0\ge y_D(x_0)},
$$

où $x_I=8\beta_l/a$. La droite $D$ d’équation $y=y_D(x)$ correspond à $\beta=\beta_l$. C’est le prolongement de la branche incidente du rayon limite.

### Q40

#### Solution

Si $x\le x_I$, la racine vérifie $\beta_-\le ax/8$. La valeur $ax/8$ est alors elle-même inférieure ou égale à $\beta_l$.

Si $x>x_I$, la hauteur est croissante en $\beta$ sur la branche de $\beta_-$. La condition $\beta_-\le\beta_l$ équivaut alors à $y\le y_D(x)$.

**$S_-$ contient tous les points de $S$ d’abscisse $x_0\le x_I$. À droite de $I$, seuls les points de $S$ sur ou sous $D$ appartiennent à cette zone.**

### Q41

#### Solution

On calcule la différence entre les deux hauteurs.

$$
y_P(x)-y_D(x)=\frac a{16}\left(x-\frac{8\beta_l}{a}\right)^2.
$$

L’écart et sa dérivée s’annulent au même point. **$D$ est tangente à $P$** au point $I$ tel que

$$
\boxed{x_I=8\sqrt{\frac la}}
$$

$$
\boxed{y_I=5l-h}.
$$

### Q42

#### Solution

En imposant $y_I\le l$ à l’ordonnée de $I$, on obtient

$$
\boxed{h\ge4l}.
$$

### Q43

#### Solution

La première abscisse de $S$ vaut $4\sqrt{h/a}$. Lorsque $h\ge4l$, elle est supérieure ou égale à $x_I$.

Dans ce domaine, l’admissibilité revient à se placer entre $y=l$ et $D$. Comme $D$ est en dessous de $P$, la zone autorisée est

$$
\boxed{y_0\in[l,\,\beta_l x_0-3l-h]}.
$$

Elle commence à l’abscisse $x=(4l+h)/\beta_l$, au point $C$ du rayon limite. En remontant le trajet depuis $M$, ce rayon touche le sol en $B$ puis remonte en $C$. Il suit ensuite $D$.

Il y a un seul rayon admissible, de pente paramétrée par $\beta_-$. Les racines coïncident en $I$ lorsque $h=4l$ et $F=I$.

Le schéma prend $h=5l$ et les coordonnées réduites $X=x\sqrt{a/l}$ et $Y=y/l$. Le pointillé marque la zone autorisée.

Les lettres `p` et `d` tracent $P$ et $D$. `L` marque le rayon limite. `r` représente un rayon de paramètre $\beta=\beta_l/2$ qui relie $F=(16,3)$ à l’observateur.

```text
Y
   |
12 |                                                               p
   |                                                              p
11 |                                                             p
   |                                                            p
10 |                                                           p
   |                                                          p
 9 |                                                         p
   |                                                       pp       dd
 8 |                                                      p       dd..
   |                                                     p      dd....
 7 |                                                    p     dd......
   |                                                   p    dd........
 6 Mrr                                               pp   dd..........
   | Lrrrr                                          p   dd............
 5 |   LL rrrr                                     p  dd..............
   |     LL   rrrr                               pp dd................
 4 |       LL     rrrr                          p dd..................
   |         LL       rrrr                     pdd....................
 3 |           LL         rrrr               pdd.................rrF..
   |             LL           rrrr         pdd...............rrrrr....
 2 |               LL             rrrr    dd.............rrrrr........
   |                 LL               rrrr...........rrrrr............
 1 |-------------------LL-------------LC--rrrrrrrrrrrr----------------
   |                     LLL       LLL
 0 |________________________LLLBLLLI__________________________________
                                                                    → X
```

### Q44

#### Solution

Pour un point source déplacé verticalement à $x_0$ fixé, la dérivation de Q36 donne

$$
\frac{\mathrm d\beta}{\mathrm dy_0}=\frac{1}{x_0-8\beta/a}.
$$

Cette dérivée est positive pour la racine $\beta_-$ lorsque les racines sont distinctes. Or la direction apparente, mesurée vers le haut à partir de l’horizontale, vaut $-\arctan\beta$. Le haut de l’objet est donc vu plus bas. **Le mirage est renversé** sur la branche régulière.

### Q45

#### Solution

Pour $h<4l$, le point $I$ est au-dessus de $y=l$. Les conditions de Q39 et Q40 donnent la classification suivante pour les points de $S$.

| Position de $F$ | Rayons de mirage |
| --- | --- |
| $x_0<x_I$ et $y_0<y_D(x_0)$ | Un rayon $\beta_-$ |
| $x_0<x_I$ et $y_D(x_0)\le y_0<y_P(x_0)$ | Deux rayons distincts $\beta_-$ et $\beta_+$ |
| $x_0<x_I$ et $y_0=y_P(x_0)$ | Un rayon, les deux racines coïncident |
| $x_0=x_I$ et $y_0<y_I$ | Un rayon $\beta_-$ |
| $F=I$ | Un rayon limite, les deux racines coïncident |
| $x_0>x_I$ et $y_0\le y_D(x_0)$ | Un rayon $\beta_-$ |
| $x_0>x_I$ et $y_0>y_D(x_0)$ | Aucun rayon admissible |

Sur les branches régulières, $x_0-8\beta/a$ est positif pour $\beta_-$ et négatif pour $\beta_+$. D’après Q44, **le mirage $\beta_-$ est renversé et le mirage $\beta_+$ est droit**.

Sur la frontière $P$ où les racines coïncident, le grandissement vertical diverge dans ce modèle. Pour $h=4l$, la zone admissible est celle de Q43, avec coïncidence des racines au seul point $I$.

Le premier schéma prend $h=l$ et utilise les coordonnées réduites de Q43. Les chiffres indiquent le nombre de rayons de mirage dans les zones ouvertes.

La droite $D$, tracée avec `d`, coupe $Y=1$ en $X=5$. Elle est tangente à $P$ (tracé `p`) en $I=(8,4)$. `L` représente le rayon limite.

```text
Y
 6 |                                                 d
   |                                               pd1
   |                                              dd11
   |                                             d1111
 5 |                                            d11111
   |                                           d111111
   |                                         dd1111111
   |                                        d111111111
 4 |                                       I1111111111
   |                                      d11111111111
   |                                    dd111111111111
   |                                   d11111111111111
 3 |                                 pd111111111111111
   |                                pd1111111111111111
   |                              pdd11111111111111111
   |                             pd1111111111111111111
 2 M                           ppd11111111111111111111
   |L                        pp2d111111111111111111111
   | LL                    pp2dd1111111111111111111111
   |   L                 pp22d111111111111111111111111
 1 |----L-------------ppp---C-------------------------
   |     LL        ppp    LL
   |       L    ppp      Ld
   |       pLLLp      LLL
 0 pppppppp____LLLBLLL_d______________________________
                                                    → X
```

Le second schéma représente les deux rayons pour $F=(5,21/16)$, avec $\beta_-=3\beta_l/8$ (lettre `m`) et $\beta_+=7\beta_l/8$ (lettre `p`). La branche $p$ arrive en $M$ avec la pente de plus grande valeur absolue. Le symbole `*` indique le chevauchement des tracés à la résolution du dessin.

```text
Y
2 M*
  |p*mm
  | ppmmmm
  |  pp  mmm
  |   pp    mmm
  |    pp     mmmm                        F
  |      p       mmm                    mpp
  |       pp        mmm              mmmpp
1 |--------pp---------mmmm--------mmmm-pp--
  |         pp           mmmmmmmmmm   pp
  |          pp                     pp
  |            pp                  pp
  |             ppp              pp
  |               pppp        ppp
  |                  pppppppppp
  |
0 |________________________________________
                                         → X
```

## 3 — Propagation de la lumière dans un milieu inhomogène

### 3.1 — De l’électromagnétisme à l’optique géométrique

### Q46

#### Solution

Pour une fente de largeur $L$, le premier minimum de diffraction vérifie $\sin\theta_1=\lambda/L$. L’ouverture angulaire est donc **de l’ordre de $\lambda/L$** en radians lorsque $L\gg\lambda$. L’optique géométrique exige que la longueur d’onde soit petite devant les dimensions et échelles de variation pertinentes.

### Q47

#### Solution

Avec $\vec P=\varepsilon_0\chi\vec E$, la loi de Gauss donne $\nabla\cdot[(1+\chi)\vec E]=0$. Localement, pour $1+\chi\ne0$, cela donne

$$
\nabla\cdot\vec E=-\vec E\cdot\nabla\ln(1+\chi).
$$

Maxwell–Faraday et Maxwell–Ampère donnent le double rotationnel de Q11, puisque $\vec j=-i\omega\vec P$. En le développant avec l’identité fournie et en substituant la divergence, on trouve

$$
\boxed{\Delta\vec E+\frac{\omega^2}{c^2}(1+\chi)\vec E+\nabla\big[\vec E\cdot\nabla\ln(1+\chi)\big]=\vec0}.
$$

### Q48

#### Solution

Pour un indice réel positif et régulier, loin d’un zéro de $1+\chi$, le gradient de $\ln(1+\chi)$ est d’ordre $1/L$ ou moins. Soit $\lambda$ la longueur d’onde locale.

Lorsque la dérivée extérieure agit sur $\vec E$, le terme de gradient est au plus d’ordre $E/(\lambda L)$. Si elle agit sur l’indice, il est d’ordre $E/L^2$. Ces deux contributions sont petites devant le terme d’ordre $E/\lambda^2$. À l’ordre dominant, avec $n^2=1+\chi$,

$$
\boxed{\Delta\vec E+k_0^2n^2(\vec r)\vec E\simeq\vec0}.
$$

### Q49

#### Solution

La phase $k_0 S$ est sans dimension. **$S$ est une longueur** et son gradient est sans dimension. En milieu homogène, une onde plane de direction $\vec u$ donne $S=n\vec u\cdot\vec r$. **$\|\nabla S\|$ est d’ordre $n$**, soit de l’ordre de l’unité pour un diélectrique ordinaire.

### Q50

#### Solution

La règle de la chaîne donne $\nabla e^{ik_0S}=ik_0e^{ik_0S}\nabla S$. En prenant la divergence de ce produit,

$$
\boxed{\Delta e^{ik_0 S}=\big(ik_0\Delta S-k_0^2\|\nabla S\|^2\big)e^{ik_0S}}.
$$

### Q51

#### Solution

En injectant $\vec E=\vec e_0 e^{ik_0S}$ dans Q48 et en divisant par l’exponentielle, on obtient

$$
\Delta\vec e_0+2ik_0(\nabla S\cdot\nabla)\vec e_0+ik_0(\Delta S)\vec e_0+k_0^2(n^2-\|\nabla S\|^2)\vec e_0\simeq\vec0.
$$

Les dérivées de $\vec e_0$ et de $\nabla S$ sont lentes à l’échelle de la phase. On annule donc le coefficient dominant en $k_0^2$ là où l’amplitude est non nulle. On obtient **l’équation eikonale**.

$$
\boxed{\|\nabla S\|^2=n^2(\vec r)}.
$$

### Q52

#### Solution

Dans $\nabla\cdot[(1+\chi)\vec e_0 e^{ik_0S}]=0$, la dérivée de la phase donne le terme dominant $ik_0(1+\chi)(\vec e_0\cdot\nabla S)e^{ik_0S}$. Son annulation impose

$$
\boxed{\vec e_0\cdot\nabla S=0}.
$$

### Q53

#### Solution

Maxwell–Faraday donne $\vec B=(i\omega)^{-1}\nabla\times\vec E$. À l’ordre dominant, le rotationnel dérive la phase seule. Comme $k_0=\omega/c$,

$$
\boxed{\vec B\simeq\frac{1}{c}(\nabla S\times\vec e_0)e^{ik_0S}}.
$$

### Q54

#### Solution

Le vecteur d’onde local est $k_0\nabla S$. Les deux champs sont transversaux et $\vec B$ s’obtient à partir de $\vec E$ par produit vectoriel avec $\nabla S/c$. Leur rapport de normes instantanées vaut $n/c$ là où le champ électrique est non nul. Le champ a donc **la structure locale d’une onde plane progressive transverse**, dont les fronts sont normaux à $\nabla S$.

### Q55

#### Solution

Pour des champs sinusoïdaux représentés par leurs amplitudes complexes, la moyenne temporelle vaut

$$
\langle\vec\Pi\rangle=\frac{1}{2\mu_0}\operatorname{Re}(\vec E\times\vec B^*).
$$

En utilisant Q53, la phase s’élimine. Le double produit vectoriel donne $\nabla S\,(\vec e_0\cdot\vec e_0^*)$, car $\vec e_0\cdot\nabla S=0$.

$$
\boxed{\langle\vec\Pi\rangle\simeq\frac{\|\vec e_0\|^2}{2\mu_0 c}\nabla S}.
$$

### Q56

#### Solution

Le flux d’énergie moyen est orienté suivant $\nabla S$ là où l’amplitude est non nulle. Les rayons, tangents au flux d’énergie, sont **les lignes intégrales orientées de $\nabla S$**.

### Q57

#### Solution

La tangente unitaire s’obtient en normalisant $\nabla S$. Par l’équation eikonale, sa norme est $n$ avant normalisation. Ainsi

$$
\boxed{n\vec u=\nabla S}.
$$

### Q58

#### Solution

Pour une fonction régulière $f$, on raisonne composante par composante. La composante $i$ de $(\nabla f\cdot\nabla)\nabla f$ vaut $\sum_j(\partial_j f)(\partial_j\partial_i f)$. Par commutation des dérivées secondes, c’est $\partial_i(\|\nabla f\|^2/2)$. En dérivant Q57 le long du rayon, il vient

$$
\frac{\mathrm d(n\vec u)}{\mathrm ds}=\frac1n(\nabla S\cdot\nabla)\nabla S.
$$

L’identité et $\|\nabla S\|^2=n^2$ ramènent le membre de droite à $\nabla(n^2)/(2n)$. On obtient

$$
\boxed{\frac{\mathrm d(n\vec u)}{\mathrm ds}=\nabla n}.
$$

### 3.2 — De l’optique géométrique à la mécanique du point

### Q59

#### Solution

Dans $\mathrm dt=\mathrm ds/(vn)$, l’indice est sans dimension. **$v$ a la dimension d’une vitesse**, soit $\mathrm{L}\,\mathrm{T}^{-1}$.

### Q60

#### Solution

On choisit $v>0$ pour orienter $t$ dans le sens croissant de $s$. La vitesse fictive est

$$
\frac{\mathrm d\vec r}{\mathrm dt}=vn\vec u.
$$

Comme $\mathrm ds/\mathrm dt=vn$, l’équation des rayons donne

$$
m\frac{\mathrm d^2\vec r}{\mathrm dt^2}=mv^2n\nabla n.
$$

Cette force est l’opposé du gradient de l’énergie potentielle

$$
\boxed{U(\vec r)=-\frac{mv^2}{2}n^2(\vec r)+U_0},
$$

où $U_0$ est une constante arbitraire.

### Q61

#### Solution

Dans la couche du mirage, $\nabla(n^2)=a\vec e_y$. L’accélération fictive est **constante et verticale vers le haut**, de composante $v^2a/2$. La vitesse horizontale est constante et non nulle. En éliminant $t$ entre un $x(t)$ affine et un $y(t)$ quadratique, on obtient la parabole de Q30. Hors de la couche, la force est nulle et les rayons sont rectilignes.

### Q62

#### Solution

Dans l’équation des rayons, la projection perpendiculaire à $\vec u$ élimine la variation de $n$ le long de la tangente.

$$
\boxed{n\frac{\mathrm d\vec u}{\mathrm ds}=\nabla n-(\vec u\cdot\nabla n)\vec u}.
$$

**Le rayon se courbe du côté des indices croissants**, suivant la composante normale du gradient. Pour des strates horizontales d’indice croissant vers le haut, au voisinage d’un point $K$ de tangente horizontale, on obtient le schéma suivant.

```text
                 n croît
                    ↑ ∇n
 rayon entrant   \  ↑ courbure  /   rayon sortant
                  \____K_______/
                       → tangente en K
```

### Q63

#### Solution

En mécanique à trois dimensions, il faut généralement trois composantes de position et trois de vitesse. Ici $\|\dot{\vec r}\|=vn(\vec r)$, ce qui fixe la norme de la vitesse une fois le point choisi. Il reste **cinq paramètres initiaux**, trois pour la position et deux pour la direction. Avec la constante de Q60, l’énergie mécanique correspondante est fixée à $U_0$.

### Q64

#### Solution

Dans une zone d’indice constant, le potentiel est constant et la force est nulle. La quantité de mouvement fictive se conserve. **Le rayon est une droite**, parcourue à vitesse fictive constante.

### Q65

#### Solution

On considère le dioptre comme la limite d’une couche où $n$ ne dépend que de $y$. La force fictive est normale à la couche, donc $\dot x$ se conserve.

On mesure les deux angles par rapport à la normale orientée dans le même sens. La projection de la vitesse s’écrit $vn_j\sin i_j$ dans le milieu $j$. On trouve la loi de Snell–Descartes.

$$
\boxed{n_1\sin i_1=n_2\sin i_2}.
$$

### Q66

#### Solution

La force fictive est centrale, donc le moment cinétique par rapport au centre se conserve.

$$
\vec L=mvn(r)\,\vec r\times\vec u.
$$

Si $\vec L$ est non nul, $\vec r$ reste dans le plan orthogonal à $\vec L$ passant par le centre. Si $\vec L=\vec0$, le rayon est radial. La norme de $\vec L$ donne

$$
\boxed{n(r)r\sin i=\frac{\|\vec L\|}{mv}}.
$$

En mécanique céleste, la conservation du moment cinétique équivaut à la **loi des aires de Kepler**. La vitesse aréolaire vaut $\|\vec L\|/(2m)$ dans le paramétrage fictif.

### Q67

#### Solution

La mécanique du point apparaît comme la **limite classique de la mécanique quantique**. Le régime semi-classique où la longueur d’onde de de Broglie est petite devant les échelles du mouvement est l’analogue du régime de courte longueur d’onde en optique.

## 4 — Réfraction astronomique et dispositifs d’invisibilité

### 4.1 — Réfraction astronomique

### Q68

#### Solution

En remontant le rayon à partir de l’observateur, le déplacement infinitésimal a pour composantes $dr$ dans la direction radiale et $r\,d\varphi$ dans la direction orthoradiale. L’angle $i$ avec la direction radiale donne $\tan i=r\,d\varphi/dr$, soit

$$
\boxed{\frac{dr}{r}=\frac{d\varphi}{\tan i}}.
$$

### Q69

#### Solution

La différentielle logarithmique de $nr\sin i$ donne

$$
\frac{dn}{n}+\frac{dr}{r}+\frac{\mathrm di}{\tan i}=0.
$$

On utilise Q68 et $R=\varphi+i$. On trouve

$$
\boxed{\mathrm dR=-\tan i\,\frac{dn}{n}}.
$$

### Q70

#### Solution

La constante du rayon est $b=R_Tn(R_T)\sin\delta$, évaluée en $M$. Sur le trajet vers le haut de l’atmosphère,

$$
\tan i=\frac{1}{\sqrt{\left(rn(r)/b\right)^2-1}}.
$$

En $M$, l’orientation $R$ vaut $\delta$. Hors de l’atmosphère, elle vaut $\delta+D(\delta)$. En intégrant Q69,

$$
\boxed{D(\delta)=-\int_{R_T}^{R_T+h}\frac{n'(r)}{n(r)}\frac{\mathrm dr}{\sqrt{\left(\dfrac{rn(r)}{R_Tn(R_T)\sin\delta}\right)^2-1}}}.
$$

Au zénith, le rayon est radial et $D(0)=0$. Pour un indice décroissant, $D(\delta)$ est positive.

### Q71

#### Solution

Pour $\delta$ petit, $b=R_Tn(R_T)\delta+O(\delta^3)$. Dans le facteur $\tan i$, on développe en $b/(rn)$ pour conserver le terme linéaire.

$$
\boxed{D(\delta)=-\delta R_Tn(R_T)\int_{R_T}^{R_T+h}\frac{n'(r)}{r\,n(r)^2}\,\mathrm dr+O(\delta^3)}.
$$

### Q72

#### Solution

On a $h/R_T\simeq4{,}7\times10^{-3}$. Dans l’intégrale de Q71, remplacer $R_T/r$ par $1$ introduit une petite erreur relative pour un profil monotone.

Au sol, $n(R_T)-1$ est de l’ordre de $3\times10^{-4}$. En gardant les facteurs d’indice dans l’intégrale, on reconnaît la dérivée de $1/n$. Avec $n(R_T+h)=1$,

$$
\boxed{D(\delta)\simeq\delta\big(n(R_T)-1\big)}.
$$

### Q73

#### Solution

**L’horizon correspond à $\delta=\pi/2$.** L’angle n’est plus petit et $rn(r)/b$ est proche de $1$ au voisinage de l’observateur. Le facteur $\tan i$ y devient grand. **Le développement proche du zénith ne s’applique plus.**

### Q74

#### Solution

Dans l’intégrale (3), pour un indice décroissant, l’intégrande positif augmente avec $\delta$ à chaque altitude puisque $b$ augmente. Le bord inférieur du Soleil est plus proche de l’horizon et est relevé davantage que le bord supérieur. Pour la hauteur apparente $H_{\mathrm{app}}=\pi/2-\delta$, la hauteur vraie vaut $H_{\mathrm{app}}-D(\delta)$. Sa dérivée par rapport à $H_{\mathrm{app}}$ vaut $1+D'(\delta)>1$. **Le diamètre vertical apparent est comprimé.** L’azimut est conservé par symétrie et le diamètre horizontal près de l’horizon est pratiquement inchangé.

```text
            hauteur ↑                 ↕ compression verticale
                     ___                 ___________
                   /     \             /             \
                  |       |            \_____________/
                   \ ___ /             ← axe horizontal →
                disque vrai             image aplatie
```

### Q75

#### Solution

Si $D_\odot$ est le diamètre du Soleil et $d$ sa distance, le rayon tangent au limbe donne

$$
d_{\mathrm{app}}=2\arcsin\!\left(\frac{D_\odot}{2d}\right).
$$

Avec les données, $d_{\mathrm{app}}\simeq9{,}27\times10^{-3}\,\mathrm{rad}$. Après conversion,

$$
\boxed{d_{\mathrm{app}}\simeq31{,}9'}.
$$

### Q76

#### Solution

Au début de la disparition, le bord inférieur apparent touche l’horizon. Sa hauteur vraie est $-D(\pi/2)$. Le bord supérieur vrai serait alors à la hauteur

$$
d_{\mathrm{app}}-D(\pi/2)\simeq-2{,}6'.
$$

**En l’absence d’atmosphère, le Soleil serait déjà entièrement sous l’horizon.**

### Q77

#### Solution

On prend comme bornes usuelles $0{,}40\,\mu\mathrm m$ pour le violet et $0{,}70\,\mu\mathrm m$ pour le rouge. La différence entre leurs réfractivités, rapportée à celle du rouge, vaut

$$
\frac{(n_{\mathrm V}-1)-(n_{\mathrm R}-1)}{n_{\mathrm R}-1}=\frac{B(\lambda_{\mathrm V}^{-2}-\lambda_{\mathrm R}^{-2})}{A-1+B\lambda_{\mathrm R}^{-2}}.
$$

La réfractivité vaut environ $2{,}98\times10^{-4}$ au violet et $2{,}91\times10^{-4}$ au rouge. L’augmentation relative est d’environ **$2{,}4\,\%$**. Une borne rouge de $0{,}80\,\mu\mathrm m$ donnerait $2{,}6\,\%$.

### Q78

#### Solution

Le coefficient $B>0$ donne un indice plus grand aux courtes longueurs d’onde. La déviation vers le haut est la plus faible pour le rouge. **Le rouge disparaît en premier** au coucher.

### Q79

#### Solution

Pour une même direction apparente à l’horizon, l’écart chromatique de déviation vaut, en prenant $34{,}5'$ comme valeur représentative,

$$
D_{\mathrm V}(\pi/2)-D_{\mathrm R}(\pi/2)\simeq D_{\mathrm R}(\pi/2)\,\frac{n_{\mathrm V}-n_{\mathrm R}}{n_{\mathrm R}-1}.
$$

On obtient environ $0{,}81'$. Quand le dernier point rouge se couche, cet écart donne l’échelle de l’**épaisseur verticale résiduelle, de l’ordre de la minute d’arc**. Plus précisément, la hauteur violette $H_{\mathrm V}$ vérifie $H_{\mathrm V}-D_{\mathrm V}(\pi/2-H_{\mathrm V})=-D_{\mathrm R}(\pi/2)$. La compression de Q74 réduit donc l’épaisseur apparente par rapport à l’écart calculé.

Le Soleil doit perdre environ $0{,}81'$ de hauteur vraie entre les deux couchers. Avec une vitesse verticale de l’ordre de $15'$ par minute, **la durée est de quelques secondes**, environ $3\,\mathrm s$ pour un passage quasi perpendiculaire à l’horizon. La durée exacte dépend de l’inclinaison de la trajectoire solaire.

### Q80

#### Solution

La seule réfraction chromatique prévoit un dernier bord **violet**, le plus relevé. À proximité de l’horizon, le long trajet atmosphérique atténue le bleu et le violet dans le faisceau direct, notamment par diffusion de Rayleigh. La faible sensibilité de l’œil au violet favorise aussi la perception du vert. Des gradients thermiques près de l’horizon peuvent en outre produire un mirage qui agrandit le bord coloré et le rend plus visible.

### 4.2 — Dispositifs d’invisibilité

### Q81

#### Solution

Le vecteur tangent obtenu en dérivant par rapport à $\theta$ est $r'\vec e_r+r\vec e_\theta$. La projection orthoradiale du vecteur tangent unitaire a pour norme

$$
\sin i=\frac{r}{\sqrt{r^2+r'^2}}.
$$

En reportant dans l’invariant $nr\sin i$, on obtient la conservation de

$$
\boxed{J=\frac{r(\theta)^2 n(r(\theta))}{\sqrt{r(\theta)^2+r'(\theta)^2}}}.
$$

### Q82

#### Solution

On considère la branche supérieure, $0<a<R_2$. Par symétrie, la branche inférieure se traite à partir de $|a|$. À l’entrée à droite, $R_2\sin\theta_l=a$, d’où

$$
\boxed{\theta_l=\arcsin(a/R_2)}.
$$

Posons $\Delta R=R_2-R_1$. La trajectoire prescrite vérifie $r'=-(r-R_1)\cot\theta$. Juste après l’entrée,

$$
J(\theta_l^+)=\frac{n(R_2^-)\,R_2^2}{\sqrt{R_2^2+(\Delta R)^2\cot^2\theta_l}}.
$$

À $\theta=\pi/2$, le rayon atteint le rayon minimal $r_m=R_1+\Delta R\,a/R_2$. Comme $r'=0$ à cet endroit,

$$
J(\pi/2)=r_m n(r_m).
$$

En égalant ces valeurs et en éliminant $a$, on utilise

$$
\cot^2\theta_l=\frac{(\Delta R)^2}{(r_m-R_1)^2}-1.
$$

Lorsque $a$ parcourt $(0,R_2)$, le rayon minimal balaie tout l’intervalle $(R_1,R_2)$. On retrouve l’équation (5).

$$
\boxed{n(r)=n(R_2^-)\frac{R_2^2}{r\sqrt{R_2^2+(\Delta R)^2\left(\dfrac{(\Delta R)^2}{(r-R_1)^2}-1\right)}}}.
$$

Les rayons de la famille frôlent $r=R_1$ lorsque $a\to0^+$. Le rayon strictement axial aurait un invariant nul et resterait radial tant que $n>0$. L’expression polaire prescrite dégénère pour ce rayon.

### Q83

#### Solution

On pose $n_2=n(R_2^-)$ et $K=R_2^2-(\Delta R)^2>0$. Le profil se réécrit

$$
n(r)=\frac{n_2R_2^2(r-R_1)}{r\sqrt{(\Delta R)^4+K(r-R_1)^2}}.
$$

Il s’annule au bord interne et y croît linéairement.

$$
n(r)\underset{r\to R_1^+}{\sim}\frac{n_2R_2^2}{R_1(\Delta R)^2}(r-R_1).
$$

Pour $R_1<r<R_2$, la dérivée logarithmique est

$$
\frac{n'(r)}{n(r)}=\frac{R_1(\Delta R)^4-K(r-R_1)^3}{r(r-R_1)\big((\Delta R)^4+K(r-R_1)^2\big)}.
$$

Le numérateur décroît strictement et change de signe dans l’intervalle. Au bord externe, $n'(R_2^-)=-n_2R_1/R_2^2$. Le maximum unique est donc atteint en

$$
\boxed{r_{\max}=R_1+\left(\frac{(\Delta R)^4}{2R_2-R_1}\right)^{1/3}}.
$$

```text
 n
 ↑                   maximum
 |                ___●___
 |            ___/       \___● n₂
 |         __/
 |      __/
 |   __/
 └──●─────────────────┬──────┬──→ r
    R₁               rmax    R₂
```

### Q84

#### Solution

Comme $n(r)\to0^+$ en $R_1$, **la vitesse de phase $c/n(r)$ tend formellement vers l’infini**. Une vitesse de phase supérieure à $c$ est compatible avec la causalité, qui porte sur la transmission d’un signal. En revanche, près du bord interne, la longueur d’onde locale $\lambda_0/n(r)$ devient grande alors que l’échelle relative de variation de l’indice $n/|n'|$ tend vers zéro. L’approximation de l’optique géométrique perd donc sa validité. Un indice proche de zéro est en pratique dispersif dans un matériau passif et le profil requis doit être vérifié à chaque longueur d’onde. **L’invisibilité sur une large bande est peu plausible avec ce profil.**

### Q85

#### Solution

Pour la branche supérieure, la trajectoire prescrite donne

$$
y(\theta)=R_1\sin\theta+\frac{\Delta R}{R_2}a.
$$

En $\pi/2$, $dy/d\theta=0$ et $dx/d\theta=-r_m$. On en déduit

$$
y''(0)=-\frac{R_1}{r_m^2}.
$$

La courbure est dirigée vers le centre. Sur la branche inférieure, on obtient la même direction radiale par symétrie. Comme le gradient radial est normal à la tangente sur l’axe $y$, Q62 impose $n'(r_m)<0$ pour chaque valeur de $r_m$. Or Q83 impose $n'(r_m)>0$ près de $R_1$ et $n'(r_{\max})=0$. **Le profil isotrope ne peut donc pas réaliser la famille de rayons prescrite.**

### Q86

#### Solution

La susceptibilité devient un **tenseur du second ordre**, représenté par une matrice dans une base choisie.

$$
\vec P=\varepsilon_0\boldsymbol\chi\,\vec E.
$$

Le champ et la polarisation induite peuvent avoir des directions différentes. Par exemple, une **lame quart d’onde** biréfringente introduit un déphasage de $\pi/2$ entre deux polarisations propres et permet de produire une polarisation circulaire à partir d’une polarisation rectiligne convenablement orientée.

### Q87

#### Solution

Dans la cape passive idéale décrite, les rayons extérieurs contournent entièrement la région cachée. La personne à l’intérieur ne reçoit donc aucune image optique directe de l’extérieur. De plus, dans un milieu réciproque, un chemin qui laisserait entrer la lumière pourrait être parcouru en sens inverse. **La vision directe de l’extérieur et l’invisibilité parfaite sont incompatibles dans ce modèle.**

## Bilan

- L’oscillateur lié fournit une susceptibilité complexe. Sa partie réelle détermine principalement la propagation de phase loin d’une résonance, sa partie imaginaire l’atténuation.
- Dans une atmosphère stratifiée, $n\sin i$ fixe le rebroussement. Pour $n^2$ affine, les rayons dans la couche sont paraboliques et la position de l’objet fixe le nombre et l’orientation des mirages.
- Dans la limite des courtes longueurs d’onde, l’équation eikonale et la direction du flux d’énergie donnent l’équation des rayons. La mécanique du point fournit les invariants associés aux symétries.
- L’invariant $nr\sin i$ s’applique aussi bien à la réfraction atmosphérique qu’au test d’un profil d’indice censé dévier les rayons autour d’une région cachée.
