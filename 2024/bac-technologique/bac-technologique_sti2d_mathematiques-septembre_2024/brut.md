# Bac technologique STI2D — Mathématiques (septembre) 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/dae2f94e4497beb999a6e34dffc5d85c7944b1d1#diff-d5ec117edc37495b5f1bea76fec0535f985b8b93d89fa33601e26c13188d6250) |

## Présentation du sujet

L’épreuve commune de physique-chimie et mathématiques du 11 septembre 2024 (24-2DPCMAME3) dure trois heures. Une calculatrice en mode examen ou une calculatrice sans mémoire est autorisée. Les quatre exercices portent sur l’isolation phonique (4 points), l’altération et le nettoyage du calcaire (7 points), des calculs de mathématiques indépendants (4 points) et le décollage puis la télécommande d’un drone (5 points).

## Exercice 1 — Isolation phonique et réverbération

### Q1

#### Solution

Pour isoler l’intensité dans la formule du niveau sonore, on divise par 10 et on applique la puissance de base 10.

$$
I_1=I_0\,10^{L_1/10}
$$

$$
I_1=10^{-12}\times 10^{85/10}\,\mathrm{W\cdot m^{-2}}
$$

$$
\boxed{I_1\approx 3{,}2\times 10^{-4}\,\mathrm{W\cdot m^{-2}}}
$$

### Q2

#### Solution

Les solutions de l’équation différentielle $y'=-0{,}262y$ sur $[0\,;+\infty[$ sont les fonctions

$$
\boxed{y(x)=C\,\mathrm{e}^{-0{,}262x}}
$$

où $C$ parcourt les réels.

### Q3

#### Solution

Pour chacune des solutions de Q2, $y(0)=C$ puisque $\mathrm{e}^0=1$. La condition initiale impose donc $C=3{,}2\times 10^{-4}$. L’unique solution qui la vérifie est

$$
\boxed{f(x)=3{,}2\times 10^{-4}\,\mathrm{e}^{-0{,}262x}}
$$

### Q4

#### Solution

En prenant le logarithme népérien des deux membres, l’équation devient

$$
-0{,}262x=\ln(0{,}5)
$$

$$
\boxed{x=\frac{\ln 2}{0{,}262}}
$$

Cette solution est positive. Dans le modèle, $f(x)/f(0)$ vaut $\mathrm{e}^{-0{,}262x}$. La distance $d$ qui divise l’intensité par deux correspond donc à cette valeur de $x$.

$$
\boxed{d\approx 2{,}65\,\mathrm{cm}}
$$

### Q5

#### Solution

On relève la hauteur d’une crête par rapport à la ligne de tension nulle. La figure 2.a du PDF donne $U_a\approx 1{,}2\,\mathrm V$ et la figure 2.b donne $U_b\approx 0{,}9\,\mathrm V$.

$$
\frac{U_b}{U_a}\approx\frac{0{,}9}{1{,}2}
$$

$$
\boxed{\frac{U_b}{U_a}\approx 0{,}75}
$$

### Q6

#### Solution

D’après la relation entre intensités et amplitudes, le coefficient d’absorption s’écrit

$$
\alpha=1-\left(\frac{U_b}{U_a}\right)^2
$$

$$
\alpha\approx 1-0{,}75^2
$$

$$
\boxed{\alpha\approx 0{,}44}
$$

Cette valeur appartient à l’intervalle $]0{,}30\,;0{,}60]$ du document 1. **La plaque est de classe D.**

## Exercice 2 — Impact de la pollution atmosphérique sur les bâtiments historiques

### Q1

#### Solution

Le dioxyde de soufre dissous entraîne la formation d’acide sulfurique. Sa dissociation libère des ions oxonium $\mathrm{H_3O^+}$, ce qui abaisse le pH. Le pH inférieur à 5 indiqué dans le sujet est inférieur à 7. **Les eaux de pluie décrites sont acides.**

### Q2

#### Solution

L’ion oxonium cède un proton à l’ion carbonate. On obtient de l’eau et un ion hydrogénocarbonate.

$$
\boxed{\mathrm{H_3O^+(aq)}+\mathrm{CO_3^{2-}(aq)}\longrightarrow\mathrm{H_2O(l)}+\mathrm{HCO_3^-(aq)}}
$$

## Étude expérimentale

### Q3

#### Solution

La concentration initiale en ions oxonium se déduit du pH par la relation

$$
[\mathrm{H_3O^+}]_0=10^{-\mathrm{pH}}\,\mathrm{mol\cdot L^{-1}}
$$

Avec $\mathrm{pH}=4{,}5$, on obtient

$$
\boxed{[\mathrm{H_3O^+}]_0\approx 3{,}2\times 10^{-5}\,\mathrm{mol\cdot L^{-1}}}
$$

### Q4

#### Solution

La durée de $4{,}5\,\mathrm h$ correspond à $270\,\mathrm{min}$. Le document 2 donne une masse initiale de $4{,}622\,\mathrm g$ et une masse à cet instant de $4{,}610\,\mathrm g$. La perte de masse est

$$
\Delta m=(4{,}622-4{,}610)\,\mathrm g
$$

$$
\boxed{\Delta m=12\,\mathrm{mg}}
$$

### Q5

#### Solution

La diminution de volume est le quotient de la perte de masse, exprimée en grammes, par la masse volumique.

$$
\Delta V=\frac{\Delta m}{\rho}
$$

$$
\Delta V=\frac{0{,}012}{2{,}500\times 10^{6}}\,\mathrm{m^3}
$$

$$
\boxed{\Delta V=4{,}8\times 10^{-9}\,\mathrm{m^3}}
$$

### Q6

#### Solution

La perte d’épaisseur sur la surface exposée $S$ vaut

$$
\Delta e=\frac{\Delta V}{S}
$$

$$
\Delta e=\frac{4{,}8\times 10^{-9}}{6{,}7\times 10^{-4}}\,\mathrm m
$$

$$
\boxed{\Delta e\approx 7{,}2\,\mathrm{\mu m}}
$$

À vitesse d’attaque constante, le temps est proportionnel à l’épaisseur enlevée. Pour une épaisseur cible $e_{\mathrm{cible}}$ et une durée de mesure $\Delta t$, on a

$$
t=\Delta t\,\frac{e_{\mathrm{cible}}}{\Delta e}
$$

L’épaisseur cible de $1\,\mathrm{mm}$ vaut $1\,000\,\mathrm{\mu m}$.

$$
t\approx 4{,}5\times\frac{1\,000}{7{,}2}\,\mathrm h
$$

**Il faut environ 26 jours**, soit environ $6{,}3\times 10^2\,\mathrm h$.

## La formation de gypse

### Q7

#### Solution

**Le dépôt de gypse recouvre le calcaire et limite son contact avec les eaux de pluie.** Les ions oxonium atteignent moins facilement le calcaire ainsi recouvert, ce qui réduit son attaque.

### Q8

#### Solution

Pour une longueur d’onde $\lambda$, l’énergie du photon s’écrit

$$
E_{\mathrm{photon}}=\frac{hc}{\lambda}
$$

Avec $h$ en $\mathrm{J\cdot s}$ et $\lambda$ exprimée en mètres, on obtient

$$
E_{\mathrm{photon}}=\frac{6{,}63\times 10^{-34}\times 3{,}00\times 10^8}{1064\times 10^{-9}}\,\mathrm J
$$

$$
\boxed{E_{\mathrm{photon}}\approx 1{,}87\times 10^{-19}\,\mathrm J}
$$

### Q9

#### Solution

L’énergie d’une impulsion est la somme des énergies des $N_{\mathrm{ph}}$ photons qui la composent.

$$
E_{\mathrm{imp}}=N_{\mathrm{ph}}E_{\mathrm{photon}}
$$

$$
E_{\mathrm{imp}}\approx 4{,}0\times 10^{14}\times 1{,}87\times 10^{-19}\,\mathrm J
$$

$$
\boxed{E_{\mathrm{imp}}\approx 7{,}5\times 10^{-5}\,\mathrm J}
$$

### Q10

#### Solution

En une durée $\Delta t$, le laser émet $n_{\mathrm{imp}}\Delta t$ impulsions. On divise l’énergie totale émise par cette durée pour obtenir la puissance moyenne.

$$
P_{\mathrm{moy}}=\frac{n_{\mathrm{imp}}\Delta t\,E_{\mathrm{imp}}}{\Delta t}
$$

$$
\boxed{P_{\mathrm{moy}}=n_{\mathrm{imp}}E_{\mathrm{imp}}}
$$

$$
n_{\mathrm{imp}}=\frac{P_{\mathrm{moy}}}{E_{\mathrm{imp}}}
$$

$$
n_{\mathrm{imp}}\approx \frac{300}{7{,}5\times 10^{-5}}\,\mathrm{s^{-1}}
$$

$$
\boxed{n_{\mathrm{imp}}\approx 4{,}0\times 10^6\,\mathrm{s^{-1}}}
$$

### Q11

#### Solution

L’énergie par impulsion, environ $7{,}5\times 10^{-5}\,\mathrm J$, dépasse le plafond de R2, qui vaut $2\times 10^{-5}\,\mathrm J$. Elle est inférieure au plafond de R3, qui vaut $2\times 10^{-4}\,\mathrm J$. **D’après le document 5, R3 est le premier échelon qui convient pour l’énergie par impulsion.**

### Q12

#### Solution

La section du faisceau est notée $S_{\mathrm{f}}$. L’irradiance moyenne est la puissance moyenne reçue par unité de surface.

$$
I_{\mathrm{moy}}=\frac{P_{\mathrm{moy}}}{S_{\mathrm{f}}}
$$

$$
I_{\mathrm{moy}}=\frac{300}{1{,}4\times 10^{-2}}\,\mathrm{W\cdot m^{-2}}
$$

$$
\boxed{I_{\mathrm{moy}}\approx 2{,}1\times 10^4\,\mathrm{W\cdot m^{-2}}}
$$

Cette irradiance dépasse le plafond de R3, qui vaut $10^4\,\mathrm{W\cdot m^{-2}}$. Elle est inférieure au plafond de R4, qui vaut $10^5\,\mathrm{W\cdot m^{-2}}$. R4 accepte aussi l’énergie par impulsion calculée en Q9, inférieure à $2\times 10^{-3}\,\mathrm J$. **L’échelon minimal est R4 d’après le document 5.**

## Exercice 3 — Mathématiques

### Q1

#### Solution

**Réponse B.**

### Q2

#### Solution

**Réponse A.**

### Q3

#### Solution

On utilise la forme trigonométrique de $z_A$.

$$
z_A=2\left(\cos\frac{\pi}{3}+\mathrm{i}\sin\frac{\pi}{3}\right)
$$

$$
\boxed{z_A=1+\mathrm{i}\sqrt{3}}
$$

Pour $z_B$, le module vaut

$$
|z_B|=\sqrt{(-\sqrt{3})^2+1^2}
$$

Il vaut donc 2. Le cosinus de l’argument vaut $-\sqrt{3}/2$ et son sinus vaut $1/2$. Un argument de $z_B$ est donc $5\pi/6$.

$$
\boxed{z_B=2\,\mathrm{e}^{\mathrm{i}\frac{5\pi}{6}}}
$$

### Q4

#### Solution

La fonction $x\mapsto \frac12\sin(2x)$ est une primitive de $x\mapsto \cos(2x)$. En notant $J$ l’intégrale demandée, on obtient

$$
J=\left[\frac12\sin(2x)\right]_{0}^{\pi/2}
$$

$$
J=\frac12\bigl(\sin(\pi)-\sin(0)\bigr)
$$

$$
\boxed{J=0}
$$

## Exercice 4 — Mouvement d’un drone

**Étude du mouvement du drone pendant le décollage**

### Q1

#### Solution

La trajectoire est verticale et l’altitude du drone augmente (document 1). L’accélération verticale est constante et positive (document 3), ce qui concorde avec les points de vitesse alignés sur une droite croissante (document 2). **Le mouvement est rectiligne uniformément accéléré vers le haut.**

### Q2

#### Solution

Sur le document 1 du PDF, on lit une altitude initiale d’environ $1{,}5\,\mathrm m$ et une altitude d’environ $7{,}0\,\mathrm m$ à $3\,\mathrm s$. Le mouvement étant vertical ascendant, la distance parcourue est l’écart d’altitude.

$$
d=z(3)-z(0)
$$

$$
d\approx (7{,}0-1{,}5)\,\mathrm m
$$

$$
\boxed{d\approx 5{,}5\,\mathrm m}
$$

### Q3

#### Solution

L’accélération est le coefficient directeur de la droite qui représente $V_z$ en fonction du temps. Sur le document 2 du PDF, on lit environ $1{,}3\,\mathrm{m\cdot s^{-1}}$ à $1\,\mathrm s$ et $3{,}5\,\mathrm{m\cdot s^{-1}}$ à $3\,\mathrm s$.

$$
a_z=\frac{V_z(t_2)-V_z(t_1)}{t_2-t_1}
$$

$$
a_z\approx\frac{3{,}5-1{,}3}{3-1}\,\mathrm{m\cdot s^{-2}}
$$

$$
\boxed{a_z\approx 1{,}1\,\mathrm{m\cdot s^{-2}}}
$$

Le document 3 donne une accélération constante à cette valeur, à la précision de lecture près.

### Q4

#### Solution

D’après le principe fondamental de la dynamique, la résultante des forces est $\vec F_{\mathrm{totale}}=m\vec a$. L’accélération est verticale et positive suivant l’axe ascendant. Avec la masse exprimée en kilogrammes, on obtient

$$
F_{\mathrm{totale}}=m|a_z|
$$

$$
F_{\mathrm{totale}}\approx 0{,}895\times 1{,}1\,\mathrm N
$$

$$
\boxed{F_{\mathrm{totale}}\approx 9{,}8\times 10^{-1}\,\mathrm N}
$$

### Q5

#### Solution

Le poids s’applique au centre de gravité du drone. Sa direction est verticale et son sens est vers le bas, en direction du centre de la Terre.

$$
P=mg
$$

$$
P=0{,}895\times 9{,}81\,\mathrm N
$$

$$
\boxed{P\approx 8{,}78\,\mathrm N}
$$

### Q6

#### Solution

La résultante et le poids sont verticaux, donc la force de l’air est verticale elle aussi. On oriente l’axe vertical vers le haut.

```text
        ↑  Force de l’air
        │
        ●  Drone
        │
        ↓  Poids
```

La projection de la somme des forces sur l’axe vertical donne

$$
F_{\mathrm{air},z}-mg=ma_z
$$

$$
F_{\mathrm{air},z}=m(g+a_z)
$$

Cette composante est positive, donc **la force de l’air est dirigée vers le haut**.

$$
F_{\mathrm{air}}\approx 0{,}895(9{,}81+1{,}1)\,\mathrm N
$$

$$
\boxed{F_{\mathrm{air}}\approx 9{,}76\,\mathrm N}
$$

## Caractéristiques de la télécommande du drone

### Q7

#### Solution

À la fréquence $f=2{,}400\times 10^9\,\mathrm{Hz}$, la longueur d’onde vaut

$$
\lambda=\frac{c}{f}
$$

$$
\lambda=\frac{3{,}00\times 10^8}{2{,}400\times 10^9}\,\mathrm m
$$

$$
\boxed{\lambda\approx 0{,}125\,\mathrm m}
$$

### Q8

#### Solution

La longueur d’onde vaut environ $12{,}5\,\mathrm{cm}$. Les longueurs correspondant aux deux types d’antennes sont

$$
\frac{\lambda}{4}\approx 3{,}125\,\mathrm{cm}
$$

$$
\frac{\lambda}{2}\approx 6{,}25\,\mathrm{cm}
$$

La première longueur vaut $3{,}13\,\mathrm{cm}$ au centième près. **La télécommande est équipée d’antennes quart d’onde.**

## Bilan

Le logarithme permet de retrouver une distance à partir d’un rapport d’intensités. Les conversions d’unités relient les mesures aux grandeurs recherchées, de la masse à l’épaisseur et de la fréquence à la longueur d’onde. Pour exploiter un graphe de mouvement, on utilise un écart d’ordonnées sur la courbe de position et une pente sur celle de vitesse.
