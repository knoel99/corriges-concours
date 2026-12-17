# Bac technologique STI2D — Mathématiques (octobre) 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/79d064b2ce67394d95b5689555d1b88d22ebe129#diff-9794dbde6218bb54845ccd28bd45da1d16d05017dc15888b7c3d3e020ec8b828) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques (22-2DPCMANC1) dure trois heures. Elle étudie la chute d’un parachutiste, le rendement d’un électrolyseur et le refroidissement d’une pièce en acier. L’exercice 4 propose un choix entre les ondes radio utilisées par une carte RFID et le refroidissement de deux maisons.

Les exercices 1 et 2 sont obligatoires. À l’exercice 3, le candidat répond à quatre des six questions du QCM. À l’exercice 4, il traite une seule des deux variantes. Le document réponse de la page 13 est à rendre avec la copie. Les six questions du QCM et les deux variantes figurent ci-dessous.

## Exercice 1 — Validité des informations d’une brochure (4 points)

### Q1

#### Solution

Dans le référentiel galiléen, les forces exercées sur le parachutiste sont son poids et le frottement de l’air. Le principe fondamental de la dynamique donne

$$\boxed{m\vec a=\vec P+\vec f}$$

### Q2

#### Solution

Dans la situation 1, la flèche du poids est plus longue que celle du frottement. La résultante des forces et donc l’accélération sont dirigées vers le bas, dans le sens du mouvement. **La vitesse augmente.**

Dans la situation 2, les flèches ont la même longueur et des sens opposés. Les forces se compensent et l’accélération est nulle. **La vitesse est constante.**

### Q3

#### Solution

La vitesse constante qui annule le second membre de l’équation différentielle vaut $981/16$, puisque $0{,}16\times(981/16)=9{,}81$. Posons $w(t)=v(t)-981/16$. Alors

$$w'(t)=-0{,}16w(t)$$

Les solutions sont de la forme $w(t)=K\mathrm e^{-0{,}16t}$. Comme $v(0)=0$, on a $K=-981/16$. En revenant à $v$, on obtient pour tout $t\geq 0$

$$\boxed{v(t)=\frac{981}{16}\left(1-\mathrm e^{-0{,}16t}\right)}$$

### Q4

#### Solution

Un kilomètre vaut $1\,000$ mètres et une heure dure $3\,600$ secondes.

$$v_{200}=\frac{200\times 1\,000}{3\,600}\,\mathrm{m}\cdot\mathrm{s}^{-1}$$

La valeur exacte est $500/9\,\mathrm{m}\cdot\mathrm{s}^{-1}$, soit **environ $55{,}6\,\mathrm{m}\cdot\mathrm{s}^{-1}$**.

### Q5

#### Solution

La fonction $v$ est strictement croissante, car $v'(t)=9{,}81\mathrm e^{-0{,}16t}$ est strictement positif. La vitesse de $200\,\mathrm{km}\cdot\mathrm{h}^{-1}$ est atteinte lorsque

$$\frac{981}{16}\left(1-\mathrm e^{-0{,}16t}\right)=\frac{500}{9}$$

En isolant l’exponentielle, on obtient

$$\mathrm e^{-0{,}16t}=\frac{829}{8\,829}$$

Le logarithme donne

$$t=\frac{1}{0{,}16}\ln\left(\frac{8\,829}{829}\right)$$

**Le parachutiste atteint cette vitesse après environ $14{,}8$ secondes, donc en moins de $40$ secondes. L’indication est validée par le modèle.**

## Exercice 2 — Détermination expérimentale du rendement énergétique de l’électrolyse de l’eau (6 points)

### Q1

#### Solution

Sur le schéma 1, dans le fil de gauche, **le courant conventionnel va de la borne positive du générateur vers l’électrode A**. Dans le fil de droite, **il va de l’électrode B vers la borne négative**.

Dans chacun des fils, **les électrons circulent en sens inverse**. Ils vont de la borne négative vers B et de A vers la borne positive.

### Q2

#### Solution

L’électrode reliée à la borne négative reçoit les électrons du générateur. C’est la cathode, siège de la réduction qui consomme les électrons. On choisit **la demi-équation n° 2**.

$$2\,\mathrm H^+(\mathrm{aq})+2\,\mathrm e^- \longrightarrow \mathrm{H_2}(\mathrm g)$$

### Q3

#### Solution

La demi-équation n° 1 produit du dioxygène à l’anode, reliée à la borne positive. La demi-équation n° 2 produit du dihydrogène à la cathode, reliée à la borne négative. Sur le document réponse, on coche **$\mathrm{O_2}$ à la sortie A** et **$\mathrm{H_2}$ à la sortie B**.

### Q4

#### Solution

À l’anode, la demi-équation est

$$2\,\mathrm{H_2O}(\ell)\longrightarrow \mathrm{O_2}(\mathrm g)+4\,\mathrm H^+(\mathrm{aq})+4\,\mathrm e^-$$

On double la demi-équation de la cathode.

$$4\,\mathrm H^+(\mathrm{aq})+4\,\mathrm e^-\longrightarrow 2\,\mathrm{H_2}(\mathrm g)$$

En les additionnant, les quatre ions $\mathrm H^+$ et les quatre électrons se simplifient.

$$\boxed{2\,\mathrm{H_2O}(\ell)\longrightarrow 2\,\mathrm{H_2}(\mathrm g)+\mathrm{O_2}(\mathrm g)}$$

### Q5

#### Solution

On lit deux points éloignés sur la droite d’ajustement, par exemple près de l’origine et près de $16\,\mathrm{mL}$ à $140\,\mathrm{s}$. La pente $a$ est le quotient de la variation de volume par la durée correspondante.

$$a=\frac{\Delta V}{\Delta t}$$

$$a\approx\frac{16-0}{140-0}\,\mathrm{mL}\cdot\mathrm{s}^{-1}$$

**La pente vaut environ $0{,}11\,\mathrm{mL}\cdot\mathrm{s}^{-1}$.**

### Q6

#### Solution

Sur le schéma 2, on écrit **A dans le cercle de gauche**, en série avec l’électrolyseur, et **V dans le cercle du bas**, en dérivation entre ses deux bornes.

### Q7

#### Solution

La puissance électrique fournie à l’électrolyseur est

$$P_g=UI$$

$$P_g=1{,}85\times 1{,}14\,\mathrm W$$

$$\boxed{P_g\approx 2{,}11\,\mathrm W}$$

### Q8

#### Solution

Le rendement est le rapport de la puissance fournie par l’électrolyseur à la puissance qu’il reçoit.

$$\eta=\frac{P_e}{P_g}$$

$$\eta\approx\frac{1{,}44}{2{,}109}$$

**Le rendement est d’environ $68{,}3\,\%$.**

### Q9

#### Solution

Le rendement de $68{,}3\,\%$ appartient à l’intervalle industriel de $60\,\%$ à $75\,\%$. **L’électrolyseur étudié présente un rendement comparable à celui des électrolyseurs industriels.**

## Exercice 3 — Loi de refroidissement de Newton (4 points)

### Q1

#### Solution

On développe $-0{,}1\bigl(y-20\bigr)$ dans la loi de Newton. **Réponse c.**

$$y'=-0{,}1y+2$$

### Q2

#### Solution

La dérivée est $\theta'(t)=-58\mathrm e^{-0{,}1t}$. En $t=10$, elle donne la pente demandée. **Réponse a.**

$$\theta'(10)=-\frac{58}{\mathrm e}$$

### Q3

#### Solution

La dérivée $-58\mathrm e^{-0{,}1t}$ est strictement négative pour tout $t\geq 0$. **Réponse b. La fonction est décroissante.**

### Q4

#### Solution

Quand $t$ tend vers $+\infty$, $\mathrm e^{-0{,}1t}$ tend vers zéro. **Réponse a. La limite est $20$.**

### Q5

#### Solution

**Réponse b.** Le balayage se poursuit tant que la température dépasse $40\,^\circ\mathrm C$. La ligne 6 est

```python
while Temperature > 40:
```

La température décroît et passe d’environ $41{,}4\,^\circ\mathrm C$ à la minute 33 à $39{,}4\,^\circ\mathrm C$ à la minute 34. La boucle renvoie **34 minutes**, le premier entier qui donne une température strictement inférieure à $40\,^\circ\mathrm C$.

### Q6

#### Solution

En isolant l’exponentielle dans $\theta(t)\leq 40$, on obtient

$$\mathrm e^{-0{,}1t}\leq\frac{1}{29}$$

Le logarithme est croissant sur les réels strictement positifs.

$$-0{,}1t\leq\ln\left(\frac{1}{29}\right)$$

La division par $-0{,}1$ inverse le sens de l’inégalité. Le seuil obtenu est positif. **Réponse b.**

$$\boxed{S=\left[-10\ln\left(\frac{1}{29}\right)\,;\,+\infty\right[}$$

## Exercice 4 – A — Carte RFID (6 points)

### Q1

#### Solution

On place les fréquences du document 1 dans les bandes définies par le document 2.

| Fréquence | Intervalle du document 2 | Domaine |
|---|---|---|
| $135\,\mathrm{kHz}$ | De $30$ à $300\,\mathrm{kHz}$ | **BF**, basses fréquences |
| $13{,}56\,\mathrm{MHz}$ | De $3$ à $30\,\mathrm{MHz}$ | **HF**, hautes fréquences |
| $433\,\mathrm{MHz}$ | De $300\,\mathrm{MHz}$ à $3\,\mathrm{GHz}$ | **UHF**, ultra hautes fréquences |

### Q2

#### Solution

- **La portée dépend de la fréquence.** Le document 1 indique une portée de $0{,}5\,\mathrm m$ à $135\,\mathrm{kHz}$ et de $3$ à $6\,\mathrm m$ à $433\,\mathrm{MHz}$.
- **Le milieu d’utilisation influe sur le choix.** En milieu métallique ou liquide, les performances se dégradent peu à $135\,\mathrm{kHz}$. Le document indique une dégradation des performances à $433\,\mathrm{MHz}$ dans un milieu métallique ou aqueux.

### Q3

#### Solution

Pour une onde de célérité $c$ et de fréquence $f$, la longueur d’onde est

$$\lambda=\frac{c}{f}$$

On convertit la fréquence en hertz.

$$\lambda=\frac{3\times 10^8}{135\times 10^3}\,\mathrm m$$

$$\boxed{\lambda\approx 2{,}22\times 10^3\,\mathrm m}$$

### Q4

#### Solution

Pour un rectangle de longueur $a$ et de largeur $b$, le périmètre est $p=2(a+b)$.

$$p=2(6{,}5+4{,}5)\,\mathrm{cm}$$

**Le périmètre vaut $22\,\mathrm{cm}$, soit $0{,}22\,\mathrm m$.**

### Q5

#### Solution

D’après le document 3, la longueur de fil est $L=\lambda/2$. En assimilant la longueur d’un tour à $p$, le nombre de tours est

$$N=\frac{\lambda}{2p}$$

$$N=\frac{3\times 10^8}{2\times 135\times 10^3\times 0{,}22}$$

Il faut **environ $5\,050$ tours**. Le quotient vaut environ $5\,050{,}5$, donc **$5\,051$ tours complets** permettent d’atteindre au moins la longueur calculée.

### Q6

#### Solution

À célérité fixée, la longueur d’onde diminue quand la fréquence augmente. À $13{,}56\,\mathrm{MHz}$, la longueur de fil d’une antenne demi-onde vaut $22/2\,\mathrm m$, soit $11\,\mathrm m$. **Une fréquence plus élevée permet d’utiliser un fil plus court et donc moins de tours pour le même rectangle.**

## Exercice 4 – B — Rénovation énergétique (6 points)

### Q1

#### Solution

L’intérieur est plus chaud que l’air extérieur à $0\,^\circ\mathrm C$. Après la coupure, **la chaleur se transfère de l’intérieur vers l’extérieur**. La maison perd de l’énergie et sa température baisse.

### Q2

#### Solution

Sur la courbe pleine de la page 11, la température de la maison non rénovée passe d’environ $19\,^\circ\mathrm C$ à environ $0{,}8\,^\circ\mathrm C$ en deux jours. Avec la convention de l’énergie reçue par la maison, on a

$$Q=C(T_f-T_i)$$

Une différence de température a la même valeur numérique en degrés Celsius et en kelvins.

$$Q\approx 60\times(0{,}8-19)\,\mathrm{MJ}$$

$$\boxed{Q\approx -1{,}1\times 10^3\,\mathrm{MJ}}$$

### Q3

#### Solution

Avec la maison comme système, **le signe négatif signifie que la maison cède de l’énergie thermique à l’extérieur**.

### Q4

#### Solution

Dans le produit $C\Delta T$, l’unité $\mathrm{J}\cdot\mathrm{K}^{-1}$ est multipliée par le kelvin. En divisant par la durée en secondes, on obtient

$$[\phi]=\frac{(\mathrm J\cdot\mathrm K^{-1})\,\mathrm K}{\mathrm s}$$

**Le flux s’exprime en joules par seconde, c’est-à-dire en watts.**

### Q5

#### Solution

La courbe pleine indique environ $19\,^\circ\mathrm C$ au départ et $4\,^\circ\mathrm C$ à un jour. La variation est donc d’environ $-15\,\mathrm K$ sur $86\,400\,\mathrm s$.

$$\phi=\frac{C\Delta T}{\Delta t}$$

$$\phi\approx\frac{60\times 10^6\times(-15)}{86\,400}\,\mathrm W$$

$$\boxed{\phi\approx -10{,}4\,\mathrm{kW}}$$

### Q6

#### Solution

L’air extérieur reste à $0\,^\circ\mathrm C$ tandis que l’intérieur refroidit. L’écart de température entre l’intérieur et l’extérieur se réduit. **La puissance thermique perdue diminue** et le flux signé, négatif, se rapproche de zéro.

### Q7

#### Solution

Les températures se rapprochent de celle de l’air extérieur à $0\,^\circ\mathrm C$. Si l’on prolonge les courbes par un refroidissement exponentiel vers cette température, les lectures $T_0$ et $T_2$ en degrés Celsius aux jours 0 et 2 donnent l’estimation

$$T_{15}\approx T_0\left(\frac{T_2}{T_0}\right)^{15/2}$$

Le graphique donne environ $19\,^\circ\mathrm C$ au départ pour les deux maisons. Au jour 2, on lit environ $0{,}8\,^\circ\mathrm C$ pour la maison non rénovée et $11{,}5\,^\circ\mathrm C$ pour la maison rénovée. Après quinze jours, **la première est pratiquement à $0\,^\circ\mathrm C$ et la seconde est de l’ordre d’un demi-degré au-dessus de $0\,^\circ\mathrm C$**.

## Bilan

Les deux études d’évolution utilisent une exponentielle. Le seuil annoncé pour la chute est atteint vers $14{,}8\,\mathrm{s}$ et la pièce d’acier passe sous $40\,^\circ\mathrm C$ à la minute entière 34. L’électrolyseur a un rendement d’environ $68{,}3\,\%$. Dans les variantes de l’exercice 4, augmenter la fréquence raccourcit le fil demi-onde et la baisse de l’écart entre une maison et l’extérieur réduit ses pertes thermiques.
