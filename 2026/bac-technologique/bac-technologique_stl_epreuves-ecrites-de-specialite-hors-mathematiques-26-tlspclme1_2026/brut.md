# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques — 26-TLSPCLME1 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ba0d74eafcea8d083a16c58cf6cec22e53701620#diff-d7b43bf5c0b97e9306f64b5c82fa6ff7b0ce309e7d779de4be17bc6929e2130b) |

## Présentation du sujet

L’épreuve de sciences physiques et chimiques en laboratoire du 17 juin 2026 dure trois heures. Intitulée « Le lait de vache : de la traite au stockage », elle comporte 25 questions en quatre parties. Le barème indicatif attribue 4 points au dosage des chlorures, 5 au pré-refroidissement, 6 au contrôle de la fraîcheur et 5 à l’échographie. Les pages 9 et 10 portent les documents-réponses à rendre.

## Partie A — Contrôle qualité du lait par titrage conductimétrique

### Q1

#### Solution

Sur le document-réponse, compléter les quatre cases vides.

- À gauche, flèche vers le tube gradué — **burette graduée**.
- À gauche, flèche vers l’appareil qui affiche la conductivité — **conductimètre**.
- À droite, flèche vers l’élément plongé dans le bécher — **cellule conductimétrique** ou **sonde de conductivité**.
- À droite, flèche vers le socle sous le bécher — **agitateur magnétique**.

### Q2

#### Solution

Les ions argent et chlorure s’associent en proportions 1:1 pour former le précipité de chlorure d’argent. L’équation du titrage est

$$
\boxed{\mathrm{Ag}^{+}(\mathrm{aq})+\mathrm{Cl}^{-}(\mathrm{aq})\longrightarrow\mathrm{AgCl}(\mathrm{s})}
$$

### Q3

#### Solution

Tracer une droite sur la partie décroissante du nuage de points, de $0$ à environ $5{,}5\ \mathrm{mL}$, puis une seconde sur la partie croissante, entre $6$ et $12\ \mathrm{mL}$. Les prolonger jusqu’à leur intersection et projeter celle-ci verticalement sur l’axe des volumes $V_2$. On lit

$$
\boxed{V_E\simeq 5{,}7\ \mathrm{mL}}
$$

### Q4

#### Solution

À l’équivalence, la quantité d’ions argent versée est égale à la quantité d’ions chlorure initialement présente dans les $20{,}0\ \mathrm{mL}$ de lait. Le volume d’eau ajouté laisse cette quantité inchangée. La concentration massique du lait est donc

$$
C_{\mathrm{m,Cl^-}}=\frac{C_2 V_E M(\mathrm{Cl}^{-})}{V_1}
$$

Avec $C_2=1{,}0\times10^{-1}\ \mathrm{mol\,L^{-1}}$ et les deux volumes exprimés en millilitres, le calcul donne

$$
C_{\mathrm{m,Cl^-}}\simeq \frac{(1{,}0\times10^{-1})\times5{,}7\times35{,}5}{20{,}0}\ \mathrm{g\,L^{-1}}
$$

Le calcul donne environ $1{,}01\ \mathrm{g\,L^{-1}}$, soit **$1{,}0\ \mathrm{g\,L^{-1}}$ à deux chiffres significatifs**.

### Q5

#### Solution

L’incertitude-type sur la moyenne des huit mesures vaut

$$
u(C_{\mathrm{m,Cl^-}})=\frac{\sigma_{\mathrm{exp}}}{\sqrt{N}}
$$

Avec $\sigma_{\mathrm{exp}}=0{,}09\ \mathrm{g\,L^{-1}}$ et $N=8$, on obtient

$$
u(C_{\mathrm{m,Cl^-}})\simeq 0{,}032\ \mathrm{g\,L^{-1}}
$$

Avec une moyenne de $1{,}02\ \mathrm{g\,L^{-1}}$, la borne haute à une incertitude-type vaut environ $1{,}05\ \mathrm{g\,L^{-1}}$. Elle reste inférieure au seuil de $1{,}4\ \mathrm{g\,L^{-1}}$. **Le lait satisfait, dans le cadre du sujet, au critère de consommation fondé sur les chlorures.**

## Partie B — Pré-refroidissement du lait

**Pré-refroidissement du lait issu de la traite**

### Q6

#### Solution

Dans le document 2, le lait entre par le haut du serpentin et sort par le bas. L’eau de refroidissement entre par le bas et sort par le haut. Les deux fluides circulent en sens opposés. **Le pré-refroidisseur fonctionne à contre-courant.**

### Q7

#### Solution

L’énergie reçue par le lait s’exprime par

$$
Q_{\mathrm{lait}}=\rho_{\mathrm{lait}} V_{\mathrm{lait}} c_{\mathrm{lait}}(\theta_{\text{sortie}}-\theta_{\text{entrée}})
$$

On a $\rho_{\mathrm{lait}}V_{\mathrm{lait}}=422{,}3\ \mathrm{kg}$, $c_{\mathrm{lait}}=3{,}97\times10^3\ \mathrm{J\,kg^{-1}\,K^{-1}}$ et une variation de température de $-18\ \mathrm K$. Le lait cède de l’énergie et $Q_{\mathrm{lait}}$ est négatif. On obtient

$$
\boxed{|Q_{\mathrm{lait}}|\simeq 3{,}0\times10^{7}\ \mathrm{J}}
$$

### Q8

#### Solution

Les pertes étant négligées, l’eau reçoit l’énergie cédée par le lait. Son élévation de température vérifie

$$
\Delta\theta_{\mathrm{eau}}=\frac{|Q_{\mathrm{lait}}|}{\rho_{\mathrm{eau}} V_{\mathrm{eau}} c_{\mathrm{eau}}}
$$

$$
\Delta\theta_{\mathrm{eau}}\simeq\frac{3{,}0\times10^{7}}{1{,}00\times615\times4{,}18\times10^{3}}\ \mathrm K
$$

On trouve environ $11{,}7\ \mathrm K$, soit **une hausse de $12\ \mathrm K$** à la précision des données. Le document 2 indique une entrée à $12\,^{\circ}\mathrm C$ et une sortie à $24\,^{\circ}\mathrm C$, en accord avec ce résultat.

**Dimensionnement du pré-refroidisseur**

### Q9

#### Solution

L’échange entre le lait dans le tube intérieur et l’eau dans l’enveloppe se fait à travers la paroi du tube de diamètre $D=32\ \mathrm{mm}$. Pour un module de longueur $L$,

$$
S_{\mathrm{module}}=\pi D L
$$

Avec $D=0{,}032\ \mathrm m$ et $L=28\ \mathrm m$, on obtient **$S_{\mathrm{module}}\simeq 2{,}8\ \mathrm{m^2}$**.

### Q10

#### Solution

La durée de traitement est $\Delta t=1\,200\ \mathrm s$. La puissance thermique échangée est

$$
\Phi=\frac{|Q_{\mathrm{lait}}|}{\Delta t}
$$

On obtient $\Phi=2{,}5\times10^{4}\ \mathrm W$. La relation du document 4 donne, pour un écart moyen entre les deux fluides $\Delta\theta_{\mathrm{moy}}$,

$$
S=\frac{\Phi}{K\,\Delta\theta_{\mathrm{moy}}}
$$

$$
S\simeq \frac{2{,}5\times10^{4}}{400\times7{,}6}\ \mathrm{m^2}
$$

L’aire d’échange nécessaire est **$S\simeq 8{,}2\ \mathrm{m^2}$**.

### Q11

#### Solution

Pour $N$ modules, il faut

$$
N S_{\mathrm{module}}\ge S
$$

Le rapport $S/S_{\mathrm{module}}$ vaut environ $2{,}9$. Deux modules fourniraient environ $5{,}6\ \mathrm{m^2}$ et trois environ $8{,}4\ \mathrm{m^2}$. **Il faut au minimum trois modules.**

## Partie C — Contrôle de la fraîcheur du lait par titrage colorimétrique

**Étude de l’acide lactique**

### Q12

#### Solution

Sur la représentation du document-réponse, entourer le **groupe carboxyle** $\text{–}\mathrm{COOH}$, situé au-dessus du carbone central et caractéristique de la fonction acide carboxylique. Entourer aussi le **groupe hydroxyle** $\text{–}\mathrm{OH}$ lié directement à ce carbone par la liaison en coin plein. Il caractérise la fonction alcool.

### Q13

#### Solution

Les deux représentations sont images l’une de l’autre dans un miroir. Le carbone central est asymétrique, car il porte quatre substituants différents ($\mathrm H$, $\mathrm{CH_3}$, $\mathrm{OH}$ et $\mathrm{COOH}$). Les images sont non superposables. **Les deux stéréoisomères sont des énantiomères.**

**Titrage de l’acide lactique**

### Q14

#### Solution

Prélever les $50{,}0\ \mathrm{mL}$ de lait avec une **pipette jaugée de $50{,}0\ \mathrm{mL}$** munie d’une propipette.

### Q15

#### Solution

La réaction de l’acide lactique avec l’eau a pour constante $K_a$.

$$
\mathrm{HA}(\mathrm{aq})+\mathrm{H_2O}(\ell)\rightleftharpoons \mathrm{A}^{-}(\mathrm{aq})+\mathrm{H_3O}^{+}(\mathrm{aq})
$$

La réaction inverse de l’autoprotolyse de l’eau a pour constante $1/K_e$.

$$
\mathrm{H_3O}^{+}(\mathrm{aq})+\mathrm{HO}^{-}(\mathrm{aq})\rightleftharpoons 2\,\mathrm{H_2O}(\ell)
$$

L’addition des deux équations donne la réaction de titrage. On retrouve le produit des constantes en écrivant le quotient de réaction à l’équilibre, avec les concentrations exprimées en $\mathrm{mol\,L^{-1}}$.

$$
\begin{aligned}
K&=\frac{[\mathrm{A}^-]}{[\mathrm{HA}][\mathrm{HO}^-]}\\
&=\frac{[\mathrm{A}^-][\mathrm{H_3O}^+]}{[\mathrm{HA}]}
\times\frac{1}{[\mathrm{H_3O}^+][\mathrm{HO}^-]}\\
&=\frac{K_a}{K_e}
\end{aligned}
$$

$$
\boxed{K=1{,}26\times10^{10}}
$$

### Q16

#### Solution

La constante trouvée dépasse largement $10^4$, le seuil à partir duquel le sujet assimile la transformation à une transformation totale. **La transformation de titrage peut être considérée comme totale.**

### Q17

#### Solution

Le pH d’équivalence vaut $8{,}2$. Seule la zone de virage du **rouge de crésol**, comprise entre $7{,}2$ et $8{,}8$, contient cette valeur. On choisit donc cet indicateur.

### Q18

#### Solution

À l’équivalence, les quantités d’acide lactique prélevé et d’ions hydroxyde versés sont dans les proportions 1:1 de l’équation de titrage.

$$
C_A V_A=C_B V_E
$$

$$
C_A=\frac{C_B V_E}{V_A}
$$

$$
C_A=\frac{0{,}25\times9{,}40}{50{,}0}\ \mathrm{mol\,L^{-1}}
$$

La concentration cherchée est **$C_A\simeq 4{,}7\times10^{-2}\ \mathrm{mol\,L^{-1}}$**.

### Q19

#### Solution

La concentration en masse d’acide lactique s’obtient par

$$
C_{\mathrm{m,HA}}=C_A M(\mathrm{HA})
$$

On multiplie $4{,}7\times10^{-2}\ \mathrm{mol\,L^{-1}}$ par $90\ \mathrm{g\,mol^{-1}}$.

$$
C_{\mathrm{m,HA}}\simeq 4{,}2\ \mathrm{g\,L^{-1}}
$$

Cette valeur dépasse la limite de $1{,}8\ \mathrm{g\,L^{-1}}$. **Le lait analysé est classé non frais selon le critère du sujet.**

## Partie D — Échographie d’une mamelle

**Propagation des ultrasons**

### Q20

#### Solution

La fréquence utilisée est de $3\,500\ \mathrm{kHz}$. Elle est supérieure à $20\ \mathrm{kHz}$, limite haute du domaine audible. **L’onde appartient au domaine des ultrasons.**

### Q21

#### Solution

Sur le document-réponse, tracer un trajet orienté depuis la sonde vers la **partie inférieure de l’abcès**, au croisement de l’axe central avec le pointillé inférieur. Le trajet aller franchit l’interface supérieure. À partir du point de réflexion, tracer la flèche de retour vers la sonde sur le même axe.

### Q22

#### Solution

Le temps $\Delta t_2$ correspond à l’aller-retour entre la sonde et l’interface inférieure.

$$
2d_2=v\Delta t_2
$$

$$
d_2=\frac{v\Delta t_2}{2}
$$

Avec $v=1\,540\ \mathrm{m\,s^{-1}}$ et $\Delta t_2=58\times10^{-6}\ \mathrm s$, on obtient **$d_2\simeq 4{,}5\ \mathrm{cm}$**.

### Q23

#### Solution

Le diamètre mesuré le long de l’axe du faisceau est la différence des profondeurs.

$$
D=d_2-d_1
$$

Avec $d_2\simeq 4{,}5\ \mathrm{cm}$ et $d_1=2{,}0\ \mathrm{cm}$, on obtient **$D\simeq 2{,}5\ \mathrm{cm}$**. L’abcès se situe dans la catégorie des petits abcès du document 7, entre $2$ et $5\ \mathrm{cm}$. Le tableau indique **qu’aucun drainage n’est nécessaire** dans ce cas.

### Q24

#### Solution

La longueur d’onde est

$$
\lambda=\frac{v}{f}
$$

$$
\lambda=\frac{1\,540}{3{,}5\times10^6}\ \mathrm m
$$

$$
\boxed{\lambda=4{,}4\times10^{-4}\ \mathrm m}
$$

Elle vaut **$0{,}44\ \mathrm{mm}$**.

### Q25

#### Solution

Le diamètre de l’abcès vaut environ $25\ \mathrm{mm}$, nettement plus que la résolution de $0{,}44\ \mathrm{mm}$ donnée par la longueur d’onde. **Cette longueur d’onde est adaptée à la détection de l’abcès selon le critère de résolution du sujet.**

## Bilan

Le dosage des chlorures situe le lait sous le seuil de la partie A. Le dosage de l’acide lactique révèle une teneur supérieure à la limite de fraîcheur dans la partie C. Le bilan thermique conduit à trois modules de pré-refroidissement, et le temps de retour de l’écho permet de classer l’abcès parmi les petits abcès du document 7.
