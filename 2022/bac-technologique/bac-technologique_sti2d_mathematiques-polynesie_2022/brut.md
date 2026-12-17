# Bac technologique STI2D — Mathématiques — Polynésie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3312d0d1e4ed32c4e0f5c41e7318f2d8703e41ff#diff-d65da74b172a6daa66bb5016300087144a0c85fee98a7b3be6decb60828204c6) |

## Présentation du sujet

L’épreuve de spécialité de physique-chimie et mathématiques dure trois heures. Les exercices 1 et 2 étudient le refroidissement d’une boisson et le son d’un violon. Dans l’exercice 3, quatre questions de mathématiques parmi les six sont à traiter. Dans l’exercice 4, le candidat indique son choix entre la pile au méthanol (A) et la combustion du kérosène (B). Le corrigé donne les solutions de toutes les options.

## Exercice 1 — Évolution de la température d’une boisson (4 points)

### Q1
#### Solution

Il y a **conduction** au contact de la boisson et de la tasse, puis **convection** entre la paroi extérieure de la tasse et l’air ambiant qui se réchauffe à son contact.

### Q2
#### Solution

À la première seconde, $\theta_1$ vaut $89{,}86\,^\circ\mathrm{C}$. On applique la récurrence successivement en conservant les valeurs avant arrondi.

$$
\theta_2=89{,}86-0{,}002(89{,}86-20)
$$

On obtient $\theta_2=89{,}72028$. Pour la troisième seconde, on calcule

$$
\theta_3=89{,}72028-0{,}002(89{,}72028-20)
$$

La valeur est $89{,}58083944$. Le document réponse complété, à trois chiffres significatifs, est le suivant.

| Temps (s) | Température (°C) |
| --- | --- |
| 0 | 90,0 |
| 1 | 89,9 |
| 2 | **89,7** |
| 3 | **89,6** |

### Q3
#### Solution

Sur la première seconde, le tableau donne

$$
\Delta\theta=(89{,}9-90{,}0)\,^\circ\mathrm{C}
$$

Le flux calculé à partir du tableau s’écrit

$$
\phi=\frac{mC_{\mathrm{th}}\Delta\theta}{\Delta t}
$$

Avec $\Delta t=1\,\mathrm{s}$, le calcul $0{,}400\times 4180\times(-0{,}1)$ donne **$-167{,}2\,\mathrm{W}$ à partir des températures arrondies**.

### Q4
#### Solution

La boisson se refroidit, donc $\Delta\theta<0$. Le flux négatif représente une perte d’énergie thermique pour la boisson. **Le transfert se fait de la boisson chaude vers l’air plus froid, via la tasse.**

### Q5
#### Solution

```python
def temps():
    n = 0
    theta = 90
    while theta > 50:
        n = n + 1
        theta = -0.002 * (theta - 20) + theta
    return n
```

Le compteur renvoyé correspond à la première seconde pour laquelle la température est inférieure ou égale à $50\,^\circ\mathrm{C}$.

### Q6
#### Solution

Dix minutes correspondent à $600\,\mathrm{s}$, ce qui dépasse les $424\,\mathrm{s}$ nécessaires. **Après dix minutes, la boisson peut être consommée sans risque de brûlure selon le seuil du sujet.**

## Exercice 2 — Étude du son d’un violon (6 points)

### Q1
#### Solution

Sur le chronogramme du document 1, on repère sept périodes entre les grands creux situés vers $0{,}55\,\mathrm{ms}$ et $18{,}8\,\mathrm{ms}$. En notant $\Delta t$ la durée entre ces creux, on a

$$
T=\frac{\Delta t}{7}
$$

Cette durée est d’environ $18{,}25\,\mathrm{ms}$, d’où **$T\simeq 2{,}6\,\mathrm{ms}$**.

### Q2
#### Solution

$$
f=\frac{1}{T}
$$

Pour $T\simeq 2{,}6\times10^{-3}\,\mathrm{s}$, on obtient environ $385\,\mathrm{Hz}$. **Cette fréquence est voisine de $390\,\mathrm{Hz}$.**

### Q3
#### Solution

**Le pic A est le fondamental.** Son abscisse, voisine de $390\,\mathrm{Hz}$, correspond à la fréquence du son déterminée à partir de sa période.

### Q4
#### Solution

Les abscisses des pics B et C dans le document 2 donnent

$$
\boxed{f_B\simeq 780\,\mathrm{Hz}}
$$

$$
\boxed{f_C\simeq 1\,170\,\mathrm{Hz}}
$$

### Q5
#### Solution

Avec $f_1\simeq 390\,\mathrm{Hz}$, les rapports obtenus à la précision de la lecture graphique sont

$$
\frac{f_B}{f_1}\simeq\frac{780}{390}
$$

$$
\frac{f_C}{f_1}\simeq\frac{1\,170}{390}
$$

Les quotients valent environ $2$ et $3$. **Les fréquences de B et C sont donc des multiples entiers de la fréquence du fondamental.**

### Q6
#### Solution

**B est l’harmonique de rang 2 et C celui de rang 3.**

### Q7
#### Solution

Le spectre du son produit par le microcontrôleur présente un pic fondamental vers $390\,\mathrm{Hz}$, comme celui du violon. **Les deux sons ont la même hauteur à la précision de la lecture.**

### Q8
#### Solution

Les deux spectres présentent des pics marqués au voisinage du fondamental et dans les zones de ses premiers multiples, vers $0{,}8\,\mathrm{kHz}$ et $1{,}2\,\mathrm{kHz}$. Dans les deux cas, le pic du fondamental et celui proche de $0{,}8\,\mathrm{kHz}$ dominent. **Cette répartition des amplitudes explique la ressemblance des timbres**, même si les hauteurs relatives des pics diffèrent.

## Exercice 3 — Questions indépendantes (4 points)

### Q1
#### Solution

La fonction proposée est dérivable et sa dérivée vaut

$$
\theta'(t)=-8\mathrm{e}^{-0{,}1t}
$$

En substituant $\theta(t)$ dans le membre de droite de l’équation, les termes constants $-0{,}1\times70$ et $7$ se compensent.

$$
-0{,}1\theta(t)+7=-8\mathrm{e}^{-0{,}1t}
$$

À l’instant initial, l’exponentielle vaut $1$, donc

$$
\theta(0)=80+70
$$

**La fonction $\theta$ vérifie l’équation différentielle et la condition initiale $\theta(0)=150$.**

### Q2
#### Solution

**a.** Le module de $z$ vaut $\sqrt{(-1)^2+1^2}$, soit $\sqrt 2$.

Les parties réelle et imaginaire de $z/\sqrt 2$ valent respectivement $-\sqrt 2/2$ et $\sqrt 2/2$. Ce sont le cosinus et le sinus de $3\pi/4$. Ainsi

$$
\boxed{z=\sqrt 2\,\mathrm{e}^{\mathrm{i}3\pi/4}}
$$

**b.** En élevant la forme exponentielle à la quatrième puissance, on trouve

$$
z^4=4\mathrm{e}^{\mathrm{i}3\pi}
$$

Comme $\mathrm{e}^{\mathrm{i}3\pi}=-1$, on obtient $z^4=-4$. **Sa partie imaginaire est nulle.**

### Q3
#### Solution

La moitié de la capacité de stockage vaut $9\,\mathrm{kWh}$. L’équation $E(t_0)=9$ donne

$$
\mathrm{e}^{-0{,}45t_0}=\frac12
$$

En appliquant le logarithme, on obtient

$$
t_0=\frac{\ln 2}{0{,}45}
$$

Ce résultat, exprimé en heures, correspond à environ $92{,}4$ minutes. La dérivée $E'(t)=8{,}1\mathrm{e}^{-0{,}45t}$ est strictement positive, donc l’énergie atteint la moitié de la capacité à cet instant et reste ensuite au-dessus de ce seuil. **Le temps demandé, arrondi à la minute, est de 1 h 32 min.**

### Q4
#### Solution

Pour $x>0$, le dénominateur de $f'(x)$ est positif. La dérivée a le signe de $2-3x$, positif avant $2/3$, nul en $2/3$ et négatif après.

**La fonction $f$ est strictement croissante sur $]0\,;\frac23]$ et strictement décroissante sur $[\frac23\,;+\infty[$.**

### Q5
#### Solution

Pour $x>0$, les propriétés du logarithme ramènent l’équation à

$$
\ln\left(\frac{x^3}{x+30}\right)=\ln(25)
$$

Par injectivité du logarithme, puis multiplication par $x+30$, on obtient $x^3-25x-750=0$. Or

$$
x^3-25x-750=(x-10)(x^2+10x+75)
$$

Le second facteur est strictement positif lorsque $x>0$. **La solution est $x=10$, proposition c.**

### Q6
#### Solution

**a.** À la mise en route, l’exponentielle vaut $1$.

$$
h(0)=(-15+18)\,\mathrm{m}
$$

**La hauteur initiale est de 3 m.**

**b.** L’exponentielle $\mathrm{e}^{-0{,}2t}$ tend vers $0$ quand $t$ tend vers $+\infty$. On a

$$
\boxed{\lim_{t\to+\infty}h(t)=18\,\mathrm{m}}
$$

Dans le modèle, la hauteur s’approche de 18 m par valeurs inférieures.

## Exercice 4 – A — Pile à combustible au méthanol (6 points)

### Q1
#### Solution

L’électrode 2 libère des électrons lors de l’oxydation du méthanol. **C’est l’anode.** L’électrode 1 consomme des électrons lors de la réduction du dioxygène. **C’est la cathode.**

### Q2
#### Solution

Sur le document réponse, placer **le pôle $-$ sur l’anode à gauche et le pôle $+$ sur la cathode à droite**. Dans la charge extérieure, le courant conventionnel va **de droite à gauche, du pôle $+$ au pôle $-$**, en sens opposé à la flèche des électrons.

### Q3
#### Solution

On multiplie la réduction du dioxygène par 3 et l’oxydation du méthanol par 2. En additionnant, on simplifie les $12$ électrons, les $12$ ions $\mathrm{H^+}$ et les deux molécules d’eau communes aux deux membres.

$$
\boxed{2\,\mathrm{CH_3OH(aq)}+3\,\mathrm{O_2(g)}\longrightarrow 2\,\mathrm{CO_2(g)}+4\,\mathrm{H_2O(\ell)}}
$$

### Q4
#### Solution

$$
M(\mathrm{CH_3OH})=M(\mathrm C)+4M(\mathrm H)+M(\mathrm O)
$$

La somme $12{,}0+4\times 1{,}00+16{,}0$ donne **$32{,}0\,\mathrm{g\,mol^{-1}}$**.

### Q5
#### Solution

La masse de méthanol vaut $\rho V$. On en déduit

$$
n(\mathrm{CH_3OH})=\frac{\rho V}{M(\mathrm{CH_3OH})}
$$

Pour un litre, le quotient $792/32{,}0$ vaut $24{,}75$ en moles, soit **$24{,}8\,\mathrm{mol}$** à trois chiffres significatifs.

### Q6
#### Solution

D’après la demi-équation à l’électrode 2, une mole de méthanol libère six moles d’électrons.

$$
n(\mathrm{e^-})=6n(\mathrm{CH_3OH})
$$

On obtient $148{,}5\,\mathrm{mol}$, soit **$149\,\mathrm{mol}$** à trois chiffres significatifs.

### Q7
#### Solution

$$
Q=n(\mathrm{e^-})F
$$

Le produit $148{,}5\times 96\,500$ donne $14\,330\,250\,\mathrm{C}$, soit environ **$1{,}43\times10^7\,\mathrm{C}$**.

Un ampère-heure vaut $3\,600\,\mathrm{C}$. En divisant la charge en coulombs par $3\,600$, on obtient **$3{,}98\times10^3\,\mathrm{A\,h}$**.

### Q8
#### Solution

À la tension nominale, l’énergie utile dans le modèle du sujet est

$$
E_{\mathrm{utile}}=\eta U_{\mathrm{pile}}Q
$$

Avec $Q$ en ampères-heures, le produit $0{,}25\times12\times3\,980{,}625$ donne environ $11\,942\,\mathrm{W\,h}$, soit **$12\,\mathrm{kW\,h}$** au niveau de précision des données.

### Q9
#### Solution

L’énergie d’une recharge à la tension nominale s’écrit

$$
E_{\mathrm{batterie}}=U_{\mathrm{batterie}}Q_{\mathrm{batterie}}
$$

Le produit $12\times 100$ donne $1\,200\,\mathrm{W\,h}$, soit $1{,}2\,\mathrm{kW\,h}$. Le nombre de recharges s’obtient par le quotient

$$
N=\frac{E_{\mathrm{utile}}}{E_{\mathrm{batterie}}}
$$

L’énergie utile d’environ $11{,}94\,\mathrm{kW\,h}$ donne $N\simeq 9{,}95$. **La notice est cohérente avec l’estimation d’environ dix recharges.**

## Exercice 4 – B — Combustion du kérosène (6 points)

### Q1
#### Solution

Le pictogramme encadré représente une flamme. **Le kérosène est inflammable.** Il faut le tenir à l’écart de la chaleur, des flammes et des étincelles, et s’abstenir de fumer à proximité.

### Q2
#### Solution

Les $44$ atomes d’hydrogène des deux molécules de carburant donnent $22$ molécules d’eau. Les produits contiennent alors $40+22$ atomes d’oxygène, ce qui requiert $31$ molécules de dioxygène.

$$
\boxed{2\,\mathrm{C_{10}H_{22}(\ell)}+31\,\mathrm{O_2(g)}\longrightarrow 20\,\mathrm{CO_2(g)}+22\,\mathrm{H_2O(g)}}
$$

### Q3
#### Solution

$$
n_k=\frac{m_k}{M_k}
$$

Avec $500\,000\,\mathrm{g}$ de kérosène et une masse molaire de $142\,\mathrm{g\,mol^{-1}}$, on trouve **$n_k\simeq 3{,}52\times10^3\,\mathrm{mol}$**.

### Q4
#### Solution

Deux moles de kérosène consommées produisent vingt moles de dioxyde de carbone. Le rapport stœchiométrique donne

$$
n_{\mathrm{CO_2}}=\frac{20}{2}n_k
$$

La quantité produite en 24 h vaut **$3{,}52\times10^4\,\mathrm{mol}$**.

### Q5
#### Solution

$$
M(\mathrm{CO_2})=M(\mathrm C)+2M(\mathrm O)
$$

La masse molaire du dioxyde de carbone vaut $44{,}0\,\mathrm{g\,mol^{-1}}$. La masse rejetée s’obtient par

$$
m_{\mathrm{CO_2}}=n_{\mathrm{CO_2}}M(\mathrm{CO_2})
$$

On trouve environ $1{,}55\times10^6\,\mathrm{g}$, soit **$1{,}55\,\mathrm{t}$ en 24 h**.

### Q6
#### Solution

Avec la même consommation de kérosène par heure, la masse rejetée est proportionnelle à la durée du vol.

$$
m_{560}=\frac{560}{24}m_{24}
$$

On obtient environ $36{,}2\,\mathrm{t}$. **La masse arrondie à la tonne est de 36 t de dioxyde de carbone.**

## Bilan

Le modèle de refroidissement donne une attente de 424 s. Le violon et le son synthétisé ont une fréquence fondamentale voisine de 390 Hz. Dans l’exercice de mathématiques, le modèle de recharge de l’accumulateur donne un temps de demi-charge de 1 h 32 min. Les deux options de l’exercice 4 conduisent à environ dix recharges par litre de méthanol et à un rejet de 36 t de dioxyde de carbone pour le vol modélisé.
