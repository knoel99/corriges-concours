# Bac général Terminale — Physique-chimie (spécialité) — jour 2 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e6894b275152f8eb09d7cf19035f7d10aa8bd4dc#diff-4be7216459b88f59a4c44f6b905c212ffde4c14ee80002c3751e4fb099a676a1) |

## Présentation du sujet

L’épreuve du 18 juin 2025 dure 3 h 30 et comporte trois exercices indépendants. Le premier compare trois mesures de l’épaisseur d’un film alimentaire (11 points). Le deuxième dose les ions chlorure d’une eau de Quinton par conductimétrie (4 points). Le troisième étudie la synthèse de l’éthanoate de géranyle et la teneur en géraniol d’un parfum (5 points). L’annexe à rendre contient la courbe conductimétrique et les étapes du mécanisme à compléter.

## Exercice 1 — Mesure de l’épaisseur d’un film alimentaire (11 points)

### 1. Mesure de l’épaisseur d’un film alimentaire par capacimétrie

### Q1

#### Solution

On oriente le courant dans le sens de la charge du condensateur et on adopte la convention récepteur pour le conducteur ohmique et le condensateur. La loi des mailles donne

$$
u_R+u_C=E
$$

Les lois des deux dipôles s’écrivent

$$
u_R=Ri
$$

$$
i=C\frac{\mathrm du_C}{\mathrm dt}
$$

En remplaçant $u_R$ et $i$ puis en divisant par $RC$, on obtient

$$
\boxed{\frac{\mathrm du_C}{\mathrm dt}+\frac{u_C}{\tau}=\frac{E}{\tau}}
$$

avec

$$
\boxed{\tau=RC}
$$

### Q2

#### Solution

En régime permanent, le courant s’annule. La tension aux bornes de $R$ devient nulle et $u_C$ tend vers $E$. Dans l’expression proposée, l’exponentielle tend vers zéro et $u_C$ tend vers $A$. On en déduit

$$
\boxed{A=E}
$$

### Q3

#### Solution

À la date $t=\tau$, l’argument de l’exponentielle vaut $-1$. Il vient

$$
\boxed{u_C(\tau)=E\bigl(1-\exp(-1)\bigr)}
$$

Cette tension vaut environ 63,2 % de $E$.

### Q4

#### Solution

Avec $E=4{,}9\ \mathrm V$, le niveau à repérer est $u_C(\tau)\simeq3{,}1\ \mathrm V$. Sur la figure 3, on trace l’horizontale à cette ordonnée jusqu’à la courbe de charge, puis on projette l’intersection sur l’axe des temps. On lit

$$
\boxed{\tau\simeq70\ \mu\mathrm s}
$$

### Q5

#### Solution

La capacité se déduit de $\tau=RC$.

$$
C=\frac{\tau}{R}
$$

En utilisant $70\times10^{-6}\ \mathrm s$ et $1{,}00\times10^3\ \Omega$, on trouve

$$
\boxed{C\simeq70\ \mathrm{nF}}
$$

### Q6

#### Solution

La surface commune aux deux armatures est $S=0{,}0588\ \mathrm{m^2}$, produit de $0{,}21\ \mathrm m$ par $0{,}28\ \mathrm m$. Dans le modèle où seul le film sépare les armatures,

$$
e_{\mathrm{film}}=\frac{\varepsilon_0\varepsilon_{\mathrm{r,film}}S}{C}
$$

L’application numérique avec la capacité moyenne de $69{,}8\ \mathrm{nF}$ donne

$$
\boxed{e_{\mathrm{film}}\simeq17\ \mu\mathrm m}
$$

### Q7

#### Solution

On compare la mesure à $e_{\mathrm{film,ref}}=7{,}6\ \mu\mathrm m$ avec $u(e_{\mathrm{film}})=1{,}0\ \mu\mathrm m$.

$$
z=\frac{\lvert e_{\mathrm{film}}-e_{\mathrm{film,ref}}\rvert}{u(e_{\mathrm{film}})}
$$

En conservant les chiffres intermédiaires de Q6, on obtient $z\simeq9{,}5$. Cet écart dépasse deux incertitudes-types. **La mesure est incompatible avec la valeur de référence selon ce critère.**

### Q8

#### Solution

Sans couche d’air, on pose $e_{\mathrm{air}}=0$. L’expression donnée devient

$$
\boxed{C'=\frac{\varepsilon_0\varepsilon_{\mathrm{r,film}}S}{e_{\mathrm{film}}}}
$$

Sans film, on pose $e_{\mathrm{film}}=0$. Elle devient

$$
\boxed{C'=\frac{\varepsilon_0\varepsilon_{\mathrm{r,air}}S}{e_{\mathrm{air}}}}
$$

Dans les deux cas, on retrouve la capacité d’un condensateur plan avec le seul isolant présent.

### Q9

#### Solution

On isole $e_{\mathrm{air}}$ dans la relation du modèle à deux couches.

$$
e_{\mathrm{air}}=\varepsilon_{\mathrm{r,air}}\left(\frac{\varepsilon_0S}{C'}-\frac{e_{\mathrm{film,ref}}}{\varepsilon_{\mathrm{r,film}}}\right)
$$

Avec $C'=69{,}8\ \mathrm{nF}$ et $e_{\mathrm{film,ref}}=7{,}6\ \mu\mathrm m$, on obtient

$$
\boxed{e_{\mathrm{air}}\simeq4{,}2\ \mu\mathrm m}
$$

Une couche d’air de quelques micromètres diminue la capacité. Si l’on attribue cette diminution au film seul, on surestime son épaisseur. Le modèle rend ainsi compte du sens de l’écart.

### 2. Mesure de l’épaisseur du film alimentaire par pesée

### Q10

#### Solution

Pour un film d’épaisseur uniforme, son volume vaut $\ell L e_{\mathrm{film}}$. La relation entre masse et masse volumique donne

$$
e_{\mathrm{film}}=\frac{m_{\mathrm{film}}}{\rho_{\mathrm{film}}\ell L}
$$

Avec $m_{\mathrm{film}}=0{,}07056\ \mathrm{kg}$, $\ell=0{,}29\ \mathrm m$ et $L=30\ \mathrm m$, on trouve

$$
\boxed{e_{\mathrm{film}}\simeq6{,}5\ \mu\mathrm m}
$$

### 3. Mesure de l’épaisseur du film alimentaire par interférométrie

### Q11

#### Solution

Les deux ondes, issues du même rayon incident, interfèrent constructivement si elles arrivent en phase. La différence de chemin optique correspond alors à un nombre entier de longueurs d’onde.

$$
\boxed{\delta=k\lambda}
$$

L’entier $k$ est l’ordre d’interférence $p$ dans ce cas.

### Q12

#### Solution

Si $\beta e_{\mathrm{film}}/\lambda$ est entier, le demi ajouté dans la relation 1 fait de $p$ un demi-entier. Les deux ondes arrivent en opposition de phase. On observe **des interférences destructives**, donc un minimum d’intensité à cette longueur d’onde.

### Q13

#### Solution

Pour chaque longueur d’onde de la lumière blanche, les deux ondes réfléchies peuvent interférer lors de leur superposition à l’entrée de la fibre. **Les maxima entourés correspondent aux longueurs d’onde pour lesquelles $p$ est entier.** Les deux ondes arrivent alors en phase et l’interférence est constructive.

### Q14

#### Solution

La relation 1 prévoit que $p$ est une fonction affine de $1/\lambda$, de pente positive $\beta e_{\mathrm{film}}$ et d’ordonnée à l’origine $0{,}50$. Sur la figure 7, les points suivent une droite croissante et l’ajustement donne une ordonnée à l’origine de $0{,}51$. **Les résultats sont cohérents avec la relation 1.**

### Q15

#### Solution

La pente $a$ de la droite vaut $22\,443\ \mathrm{nm}$ puisque l’inverse de la longueur d’onde est exprimé en $\mathrm{nm^{-1}}$. Par identification de cette pente à $\beta e_{\mathrm{film}}$,

$$
e_{\mathrm{film}}=\frac{a}{\beta}
$$

Avec $\beta=3{,}02$, on obtient

$$
\boxed{e_{\mathrm{film}}\simeq7{,}43\ \mu\mathrm m}
$$

L’écart avec la référence de $7{,}6\ \mu\mathrm m$ est d’environ $0{,}17\ \mu\mathrm m$. Parmi les trois résultats, celui de l’interférométrie est le plus proche de la référence.

## Exercice 2 — Eau de Quinton (4 points)

### 1. Préparation de l’eau de Quinton isotonique

### Q1

#### Solution

Pour un facteur de dilution de 5, le volume d’eau commerciale à prélever est

$$
V_{\mathrm m}=\frac{V_{\mathrm f}}{5}
$$

Avec $V_{\mathrm f}=100{,}0\ \mathrm{mL}$, on prélève **$20{,}0\ \mathrm{mL}$** d’eau de Quinton commerciale à l’aide d’une **pipette jaugée de $20{,}0\ \mathrm{mL}$** munie d’une propipette. On transfère le prélèvement dans une **fiole jaugée de $100{,}0\ \mathrm{mL}$**. On ajoute de l’eau distillée, on agite, puis on complète jusqu’au trait de jauge. On bouche et on homogénéise par retournements.

### Q2

#### Solution

En prenant comme concentration en masse de l’eau commerciale la valeur de référence de l’eau de mer bretonne, la concentration molaire en chlorure après dilution est

$$
c_{\mathrm f}=\frac{c_{\mathrm{masse,ref}}}{5M(\mathrm{Cl})}
$$

Avec $c_{\mathrm{masse,ref}}=19{,}4\ \mathrm{g\,L^{-1}}$ et $M(\mathrm{Cl})=35{,}5\ \mathrm{g\,mol^{-1}}$, on trouve

$$
\boxed{c_{\mathrm f}\simeq109\ \mathrm{mmol\,L^{-1}}}
$$

Cette concentration est comprise entre $100$ et $110\ \mathrm{mmol\,L^{-1}}$. **La solution ainsi préparée est isotonique au sens de l’énoncé.**

### 2. Analyse d’une eau de Quinton hypertonique

### Q3

#### Solution

La réaction de précipitation mise en jeu est

$$
\boxed{\mathrm{Ag^+_{(aq)}}+\mathrm{Cl^-_{(aq)}}\longrightarrow\mathrm{AgCl_{(s)}}}
$$

### Q4

#### Solution

Dans la simulation, le volume total est supposé constant. Les courbes de la figure 2 s’attribuent ainsi.

- **A (étoiles) — $\mathrm{Cl^-}$**. Présents au départ, les ions chlorure sont consommés jusqu’à l’équivalence.
- **B (disques) — $\mathrm{Ag^+}$**. Les ions argent sont consommés par précipitation avant l’équivalence et s’accumulent en solution après.
- **C (carrés) — $\mathrm{NO_3^-}$**. Les ions nitrate sont apportés dès le premier ajout de titrant et restent en solution.
- **D (croix) — $\mathrm{Na^+}$**. Les ions sodium sont présents au départ et leur quantité reste constante.

### Q5

#### Solution

À l’équivalence, une mole d’ions argent versés correspond à une mole d’ions chlorure initialement présents. Avec les notations du programme,

$$
C_2V_E=C_1V_1
$$

La ligne 15 s’écrit

```python
V_E = C_1 * V_1 / C_2
```

### Q6

#### Solution

La loi de Kohlrausch donne

$$
\sigma=\sum_i\lambda_i[i]
$$

Avant l’équivalence, chaque ion chlorure retiré de la solution par précipitation est remplacé par un ion nitrate. Comme $\lambda_{\mathrm{NO_3^-}}<\lambda_{\mathrm{Cl^-}}$, **la conductivité diminue légèrement** dans l’approximation d’un volume constant. La contribution des ions sodium reste constante.

Après l’équivalence, les ions argent et nitrate apportés restent en solution. Leurs deux contributions augmentent. **La conductivité croît, avec une pente plus forte en valeur absolue.**

### Q7

#### Solution

Sur la figure A1, on prolonge les deux portions approximativement rectilignes de la courbe de conductivité. L’abscisse de leur intersection donne $V_E\simeq18{,}3\ \mathrm{mL}$. Les $200\ \mathrm{mL}$ d’eau distillée ajoutés conservent la quantité de chlorure du prélèvement initial de volume $V_1$.

$$
C_{\mathrm{Quinton}}=\frac{M(\mathrm{Cl})C_2V_E}{V_1}
$$

Avec $V_1=10{,}0\ \mathrm{mL}$, $C_2=3{,}00\times10^{-1}\ \mathrm{mol\,L^{-1}}$ et la lecture de $V_E$, on obtient

$$
\boxed{C_{\mathrm{Quinton}}\simeq19{,}5\ \mathrm{g\,L^{-1}}}
$$

### Q8

#### Solution

Les trois incertitudes relatives s’ajoutent en quadrature comme indiqué dans l’énoncé.

$$
u(C_{\mathrm{Quinton}})=C_{\mathrm{Quinton}}\sqrt{\left(\frac{u(V_1)}{V_1}\right)^2+\left(\frac{u(V_E)}{V_E}\right)^2+\left(\frac{u(C_2)}{C_2}\right)^2}
$$

Avec les couples volume-incertitude exprimés chacun en millilitres, le calcul donne

$$
u(C_{\mathrm{Quinton}})\simeq0{,}55\ \mathrm{g\,L^{-1}}
$$

Pour la concentration de référence $C_{\mathrm{ref}}=19{,}4\ \mathrm{g\,L^{-1}}$, on calcule

$$
z=\frac{\lvert C_{\mathrm{Quinton}}-C_{\mathrm{ref}}\rvert}{u(C_{\mathrm{Quinton}})}
$$

On obtient $z\simeq0{,}2$, inférieur à 2. **La concentration mesurée est compatible avec celle de l’eau de mer bretonne selon ce critère.**

## Exercice 3 — Un parfum de rose (5 points)

### 1. Étude préliminaire

### Q1

#### Solution

Le groupe entouré sur le géraniol est le **groupe hydroxyle $\mathrm{{-}OH}$**. Il est porté par un carbone saturé. Le géraniol appartient à la famille des **alcools**. L’éthanoate de géranyle possède le groupe $\mathrm{{-}C(=O){-}O{-}}$ et appartient à la famille des **esters**.

### Q2

#### Solution

La figure 1 présente une bande d’absorption intense et fine vers $1\,750\ \mathrm{cm^{-1}}$, caractéristique de la liaison $\mathrm{C{=}O}$. La large bande $\mathrm{O{-}H}$ d’un alcool, attendue entre $3\,200$ et $3\,700\ \mathrm{cm^{-1}}$, est absente. **Le spectre est donc celui de l’éthanoate de géranyle.**

### 2. Transformation du géraniol en éthanoate de géranyle

### Q3

#### Solution

Un catalyseur accélère une transformation chimique et est régénéré au cours du mécanisme. Le proton $\mathrm{H^+}$ est capté à l’étape 1 puis libéré à l’étape 5. **L’espèce catalytique est donc $\mathrm{H^+}$, fourni par l’acide sulfurique ajouté.**

### Q4

#### Solution

Sur la figure A2, on place les flèches courbes suivantes sur les réactifs de chaque étape.

- **Étape 1** — D’un doublet non liant de l’oxygène du carbonyle de l’acide éthanoïque vers le proton $\mathrm{H^+}$.
- **Étape 2** — D’un doublet non liant de l’oxygène du géraniol vers le carbone du carbonyle protoné. Une seconde flèche part de l’un des deux traits de la double liaison $\mathrm{C{=}O}$ et pointe vers l’oxygène chargé positivement.
- **Étape 5** — De la liaison $\mathrm{O{-}H}$ de l’ester protoné vers l’oxygène qui porte ce proton.

### Q5

#### Solution

À l’étape 4, le groupe partant porte deux hydrogènes et récupère le doublet de la liaison qui le lie au carbone. **L’espèce A est l’eau, de formule $\mathrm{H_2O}$.** L’équation-bilan est

$$
\boxed{\mathrm{CH_3COOH}+\mathrm{R{-}OH}\rightleftharpoons\mathrm{CH_3COO{-}R}+\mathrm{H_2O}}
$$

### Q6

#### Solution

**Le chauffage accélère l’estérification.** À température plus élevée, une plus grande proportion des chocs entre réactifs est suffisamment énergétique pour conduire à la transformation.

### Q7

#### Solution

Le géraniol et l’éthanoate de géranyle ont des densités de $0{,}89$ et $0{,}92$, inférieures à celle de la phase aqueuse, voisine de $1{,}0$. La **phase organique supérieure** contient l’éthanoate de géranyle formé et le géraniol restant. La **phase aqueuse inférieure** contient l’eau, l’acide éthanoïque restant et les ions issus de l’acide sulfurique ajouté.

### Q8

#### Solution

Avec $V_A=50\ \mathrm{mL}$, la quantité initiale d’acide éthanoïque est

$$
n_{A,0}=C_AV_A
$$

$$
n_{A,0}=5{,}0\times10^{-2}\ \mathrm{mol}
$$

Pour le géraniol, on obtient

$$
n_{G,0}=\frac{m_G}{M_G}
$$

$$
n_{G,0}\simeq5{,}0\times10^{-2}\ \mathrm{mol}
$$

Les deux coefficients stœchiométriques valent 1. **Les réactifs sont introduits dans les proportions stœchiométriques à la précision des données.**

### Q9

#### Solution

L’équation de la réaction support du titrage est

$$
\boxed{\mathrm{CH_3COOH_{(aq)}}+\mathrm{HO^-_{(aq)}}\longrightarrow\mathrm{CH_3COO^-_{(aq)}}+\mathrm{H_2O_{(l)}}}
$$

Sur la figure 2, l’équivalence se situe au point d’inflexion du saut de pH, où la pente est maximale. Son abscisse est $V_{B,E}\simeq33\ \mathrm{mL}$. On néglige la contribution des deux gouttes d’acide sulfurique au titrage, comme le permet l’énoncé. Les coefficients stœchiométriques de l’acide éthanoïque et des ions hydroxyde étant égaux, il vient

$$
n_{A,\mathrm{restant}}=C_BV_{B,E}
$$

Avec $C_B=1{,}0\ \mathrm{mol\,L^{-1}}$, on obtient

$$
\boxed{n_{A,\mathrm{restant}}\simeq3{,}3\times10^{-2}\ \mathrm{mol}}
$$

### Q10

#### Solution

La quantité d’ester formé est égale à la quantité d’acide éthanoïque consommée.

$$
n_{\mathrm{EG},\text{formé}}=n_{A,0}-n_{A,\mathrm{restant}}
$$

$$
n_{\mathrm{EG},\text{formé}}\simeq1{,}7\times10^{-2}\ \mathrm{mol}
$$

La quantité maximale d’ester est d’environ $5{,}0\times10^{-2}\ \mathrm{mol}$ d’après le mélange stœchiométrique et la réaction écrite à Q5. Le rendement vaut

$$
\eta=\frac{n_{\mathrm{EG},\text{formé}}}{n_{\mathrm{EG,max}}}
$$

$$
\boxed{\eta\simeq34\,\%}
$$

### 3. Utilisation du géraniol en parfumerie

### Q11

#### Solution

La masse volumique du parfum est $\rho=d\rho_{\mathrm{eau}}$. Pour une pulvérisation de volume $V_{\mathrm p}$ et une fraction massique de géraniol $w$, la masse de géraniol délivrée est

$$
m_{\mathrm{G,p}}=w\,d\,\rho_{\mathrm{eau}}V_{\mathrm p}
$$

La fraction massique vaut $w=10^{-5}$. Avec $d=0{,}84$, $\rho_{\mathrm{eau}}=1{,}0\ \mathrm{g\,mL^{-1}}$ et $V_{\mathrm p}=0{,}15\ \mathrm{mL}$, on trouve

$$
m_{\mathrm{G,p}}=1{,}26\times10^{-3}\ \mathrm{mg}
$$

Pour une personne de $65\ \mathrm{kg}$, la masse seuil $m_{\mathrm{lim}}$ se calcule en multipliant sa masse par $17{,}75\ \mathrm{mg\,kg^{-1}}$.

$$
m_{\mathrm{lim}}=1\,153{,}75\ \mathrm{mg}
$$

Le nombre entier $N$ de pulvérisations doit satisfaire

$$
N<\frac{m_{\mathrm{lim}}}{m_{\mathrm{G,p}}}
$$

Le quotient vaut environ $915\,674{,}6$. Avec les valeurs de l’énoncé, on retient donc

$$
\boxed{N_{\max}=915\,674}
$$

Ce nombre est proche du million de pulvérisations, soit environ $140\ \mathrm L$ de parfum. Cette quantité dépasse de très loin un usage courant. Le calcul applique le seuil du sujet au seul géraniol.

## Bilan

L’interférométrie fournit l’épaisseur la plus proche de la référence. Le modèle à deux couches explique pourquoi la capacimétrie peut la surestimer. Le titrage conductimétrique donne une teneur en chlorure compatible avec celle de l’eau de mer bretonne. Le titrage pH-métrique de l’acide restant conduit à un rendement d’estérification voisin de 34 %.
