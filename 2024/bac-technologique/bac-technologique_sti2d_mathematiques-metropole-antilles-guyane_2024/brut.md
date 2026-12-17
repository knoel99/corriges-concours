# Bac technologique STI2D — Mathématiques — Métropole — Antilles-Guyane 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1ca9eb0a213d304123c5660c9344fab2971f499c#diff-45c4fcbf11e986eb67a72948110aeb3a2d33f6122e792cb70e26259066b98642) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques du 19 juin 2024 dure trois heures. Elle comprend 28 questions réparties entre quatre exercices. « Concert musical » mêle acoustique et logarithmes. « Utilisation du Cobalt 60 en médecine » porte sur la radioactivité. L’exercice de mathématiques étudie la vitesse d’un parachutiste. « Limitation de vitesse et climat » relie travail des forces, consommation d’essence et émissions de dioxyde de carbone.

## Exercice 1 — Concert musical (4 points)

### Sonorisation du concert

### Q1

#### Solution

Sur la figure 1, six périodes séparent les maxima situés vers $0{,}3\,\mathrm{ms}$ et $8{,}9\,\mathrm{ms}$. On lit donc

$$T\approx\frac{8{,}9-0{,}3}{6}\,\mathrm{ms}$$

Après conversion de la période en secondes, la fréquence est donnée par

$$f=\frac{1}{T}$$

$$f\approx 698\,\mathrm{Hz}$$

La fréquence tabulée la plus proche est celle du **Fa4**.

### Q2

#### Solution

Le spectre de la figure 2 présente des raies à 110, 220, 330 et 440 Hz. Un son pur possède une seule composante fréquentielle. **Le son de la note 2 est donc complexe.**

### Q3

#### Solution

La fréquence fondamentale est celle de la première raie, à $110\,\mathrm{Hz}$. Les autres fréquences présentes en sont des multiples. D’après le tableau, la note 2 est **La1**.

### Q4

#### Solution

La relation du niveau sonore donne

$$\frac{I}{I_0}=10^{L/10}$$

Pour $L=100\,\mathrm{dB}$, on obtient

$$I=1{,}0\times10^{-2}\,\mathrm{W}\cdot\mathrm{m}^{-2}$$

Cette intensité est inférieure à $I_{\max}=3{,}1\times10^{-2}\,\mathrm{W}\cdot\mathrm{m}^{-2}$. **La norme indiquée était respectée.**

### Étude expérimentale

### Q5

#### Solution

La dérivée de la constante 125 est nulle et celle de $\ln(x)$ vaut $1/x$. On obtient sur $[1;+\infty[$

$$\boxed{f'(x)=-\frac{10}{x}}$$

### Q6

#### Solution

L’égalité $f_m(x)=g_m(x)$ équivaut à

$$2{,}5\ln(x)=12$$

$$\ln(x)=4{,}8$$

L’exponentielle donne l’unique solution $x=\mathrm e^{4{,}8}$, qui appartient à $[1;+\infty[$. Le public doit se trouver à la distance

$$\boxed{d_m\approx 121{,}5\,\mathrm{m}}$$

### Q7

#### Solution

Dans les deux modèles modifiés, on utilise la valeur exacte $\ln(d_m)=4{,}8$.

$$f_m(d_m)=148-10\times 4{,}8$$

$$g_m(d_m)=136-7{,}5\times 4{,}8$$

Les spectateurs reçoivent **un niveau sonore de $100\,\mathrm{dB}$ pour le La1 et de $100\,\mathrm{dB}$ pour le Fa4**.

## Exercice 2 — Utilisation du Cobalt 60 en médecine (4 points)

### Q1

#### Solution

Les rayonnements usuels sont $\alpha$ (noyaux d’hélium 4), $\beta^-$ (électrons), $\beta^+$ (positons) et $\gamma$ (photons). La transformation du cobalt 60 en nickel 60 est de type $\beta^-$. **La particule bêta émise est un électron.**

### Q2

#### Solution

Pour un photon d’énergie $E_\gamma$, la relation de Planck donne

$$\nu=\frac{E_\gamma}{h}$$

$$\boxed{\nu\approx 3{,}21\times10^{20}\,\mathrm{Hz}}$$

La longueur d’onde dans le vide est donnée par

$$\lambda=\frac{c}{\nu}$$

$$\boxed{\lambda\approx 9{,}34\times10^{-13}\,\mathrm{m}}$$

### Q3

#### Solution

L’activité d’une source radioactive est le nombre moyen de désintégrations par seconde. Elle s’exprime en becquerels. À $t=0$, le document 1 donne

$$\boxed{A_0\approx 4{,}1\times10^4\,\mathrm{kBq}}$$

Cela représente environ $4{,}1\times10^7$ désintégrations par seconde.

### Q4

#### Solution

La demi-vie est la durée au bout de laquelle l’activité atteint la moitié de sa valeur initiale.

$$\frac{A_0}{2}\approx 20\,500\,\mathrm{kBq}$$

On trace l’horizontale à cette ordonnée jusqu’à la courbe, puis on projette l’intersection sur l’axe des temps. On lit

$$\boxed{t_{1/2}\approx 5{,}3\,\text{ans}}$$

### Q5

#### Solution

Selon le critère de l’énoncé, la durée au bout de laquelle l’activité devient négligeable est

$$t_{\text{négligeable}}=10\,t_{1/2}$$

$$\boxed{t_{\text{négligeable}}\approx 53\,\text{ans}}$$

Une demi-vie de quelques années est très courte à l’échelle géologique. **Il ne subsiste donc pas de cobalt 60 primordial dans la nature.** Sans production récente, la présence de cobalt 60 dans l’environnement est négligeable. Le cobalt 60 utilisé dans ces sources médicales est produit artificiellement.

## Exercice 3 — Mathématiques (4 points)

### Q1

#### Solution

La fonction constante $g$ a une dérivée nulle sur l’intervalle étudié.

$$-5g(t)+10=-5\times 2+10$$

Le membre de droite vaut donc zéro, comme $g'(t)$. **La fonction $g$ est solution de (E).**

### Q2

#### Solution

Posons $z=y-2$. On a $z'=y'$ et $-5y+10=-5z$. L’équation (E) est donc équivalente à

$$z'=-5z$$

Les solutions de cette équation sont les fonctions $z(t)=k\mathrm e^{-5t}$, où $k$ parcourt $\mathbb R$. En revenant à $y$, on obtient exactement les solutions

$$\boxed{f(t)=k\mathrm e^{-5t}+2}$$

### Q3

#### Solution

La vitesse initiale est $v(0)=50\,\mathrm{m}\cdot\mathrm{s}^{-1}$. Dans l’écriture générale, $v(0)=k+2$ puisque $\mathrm e^0=1$. On obtient $k=48$ et, sur $[0;+\infty[$,

$$\boxed{v(t)=48\mathrm e^{-5t}+2}$$

### Q4

#### Solution

Une primitive de la vitesse est $-\frac{48}{5}\mathrm e^{-5t}+2t$. La distance parcourue est

$$D=\left[-\frac{48}{5}\mathrm e^{-5t}+2t\right]_{0}^{10}$$

$$D=20+\frac{48}{5}\bigl(1-\mathrm e^{-50}\bigr)$$

$$\boxed{D\approx 29{,}6\,\mathrm{m}}$$

## Exercice 4 — Limitation de vitesse et climat (8 points)

### Vitesse et énergies

### Q1

#### Solution

À $110\,\mathrm{km}\cdot\mathrm h^{-1}$, la vitesse en unités SI est $v=\frac{110}{3{,}6}\,\mathrm m\cdot\mathrm s^{-1}$. L’énergie cinétique est

$$E_c=\frac12 mv^2$$

$$E_c\approx 5{,}88\times10^5\,\mathrm J$$

Comme un wattheure vaut $3{,}6\times10^3\,\mathrm J$, on obtient

$$\boxed{E_c\approx 163\,\mathrm{Wh}}$$

### Q2

#### Solution

Avec les valeurs arrondies de l’énoncé et de Q1, on estime la diminution relative de l’énergie cinétique par

$$r_c\approx\frac{228-163}{228}$$

Elle est voisine de 29 %. **À conditions de choc comparables, il y a moins d’énergie à dissiper à 110 km/h et les dégâts possibles sont moindres.**

### Q3

#### Solution

La force de frottement de l’air est opposée au déplacement. Avec $\ell=100\,000\,\mathrm m$, le travail vaut

$$W=-kv^2\ell$$

$$W=-0{,}404\left(\frac{110}{3{,}6}\right)^2\times 100\,000\,\mathrm J$$

$$\boxed{W\approx -38\,\mathrm{MJ}}$$

### Q4

#### Solution

L’énergie à fournir pour compenser le frottement vaut $-W$. Elle passe donc d’environ 53 MJ à environ 38 MJ. Sa diminution relative est

$$r_E\approx\frac{53-38}{53}$$

$$\boxed{r_E\approx 28\,\%}$$

### Vitesse et émission de CO2

### Q5

#### Solution

En projetant les points de la courbe du cinquième rapport sur l’axe des ordonnées, on lit environ $6{,}0\,\mathrm L$ pour 100 km à 110 km/h et environ $7{,}2\,\mathrm L$ pour 100 km à 130 km/h.

$$\Delta V\approx (7{,}2-6{,}0)\,\mathrm L$$

**L’économie est d’environ 1,2 L pour 100 km.**

### Q6

#### Solution

La baisse de consommation d’environ 17 % est inférieure d’environ **11 points de pourcentage** à la baisse de 28 % de l’énergie nécessaire pour vaincre la résistance de l’air. La consommation dépend aussi de la résistance au roulement et du rendement du moteur. La diminution de l’énergie consacrée au frottement de l’air se répercute donc partiellement sur la consommation totale.

### Combustion de carburant et émission de CO2

### Q7

#### Solution

La masse de carburant vaut $m=\rho V$, soit $900\,\mathrm g$. Dans le modèle où le carburant est assimilé à de l’octane, sa quantité de matière est

$$n_{\mathrm{C_8H_{18}}}=\frac{\rho V}{M}$$

$$\boxed{n_{\mathrm{C_8H_{18}}}\approx 7{,}9\,\mathrm{mol}}$$

### Q8

#### Solution

Dans l’équation de combustion complète, une mole d’octane consommée donne huit moles de dioxyde de carbone. D’où

$$\boxed{n_{\mathrm{CO_2}}=8\,n_{\mathrm{C_8H_{18}}}}$$

### Q9

#### Solution

Pour $1{,}2\,\mathrm L$ de carburant, on conserve la valeur de la quantité de matière avant arrondi.

$$n_{\mathrm{CO_2}}=8\times\frac{900}{114}\,\mathrm{mol}$$

$$\boxed{n_{\mathrm{CO_2}}\approx 63{,}2\,\mathrm{mol}}$$

### Q10

#### Solution

La masse de dioxyde de carbone épargnée sur 100 km vaut

$$m_{\mathrm{CO_2}}=n_{\mathrm{CO_2}}M(\mathrm{CO_2})$$

$$m_{\mathrm{CO_2}}\approx 2{,}78\times 10^3\,\mathrm g$$

**On évite donc environ 2,8 kg de dioxyde de carbone pour 100 km parcourus.**

### Q11

#### Solution

Les $83\times10^9\,\mathrm{km}$ annuels correspondent à $8{,}3\times10^8$ parcours de 100 km. Avec les hypothèses de l’énoncé, la diminution annuelle est estimée par

$$M_{\text{an}}\approx 8{,}3\times10^8\times 2{,}8\,\mathrm{kg}$$

$$\boxed{M_{\text{an}}\approx 2{,}3\times10^6\,\mathrm t}$$

### Q12

#### Solution

En divisant cette masse annuelle par l’empreinte annuelle moyenne de $8\,\mathrm t$ d’équivalent $\mathrm{CO_2}$ par habitant, on obtient

$$N\approx \frac{2{,}3\times10^6}{8}$$

Soit environ 290 000 habitants. Cette population dépasse 200 000 habitants et correspond à **une métropole** selon le document 2.

## Bilan

Le concert conduit à identifier un Fa4 et un La1, puis à déterminer la distance à laquelle les deux niveaux sonores modélisés valent 100 dB. Le graphique du cobalt 60 donne une demi-vie d’environ 5,3 ans. L’intégrale de la vitesse donne 29,6 m parcourus par le parachutiste en dix secondes. Avec les hypothèses de l’énoncé, le changement de vitesse sur autoroute conduit à une économie annuelle de l’ordre de 2,3 millions de tonnes de dioxyde de carbone.
