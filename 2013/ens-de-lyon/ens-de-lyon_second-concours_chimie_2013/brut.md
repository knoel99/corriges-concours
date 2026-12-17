# ENS de Lyon Second concours — Chimie 2013 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de trois heures, intitulée « Azote, industrie et laboratoire », comporte 85 questions. La partie A traite de l’élément azote, de son diagramme de Frost et de dérivés naturels. La partie B étudie les équilibres, la cinétique et les bilans des procédés de synthèse de l’ammoniac et de l’acide nitrique. La partie C prend la strychnine comme exemple de stéréochimie, de spectroscopie et de réactivité organique. Les repères de l’énoncé figurent dans chaque solution. Les questions relatives à la préparation et à l’isolement de la strychnine, un poison très toxique, sont traitées au niveau des principes chimiques.

## A — Généralités sur l’azote

## A.1 — L’élément azote

### Q1
#### Solution

**A.1.1.** Les isotopes $^{14}\mathrm N$ et $^{15}\mathrm N$ sont stables. Le plus abondant dans l’azote naturel est **l’azote 14**, de masse atomique voisine de $14{,}003\,\mathrm u$.

### Q2
#### Solution

**A.1.2.** L’azote 14 possède sept protons et sept neutrons. Sa notation est

$$
\boxed{{}^{14}_{7}\mathrm N}
$$

### Q3
#### Solution

**A.1.3.** L’azote possède cinq électrons de valence. Avec trois doublets liants et un doublet libre, il atteint l’octet et se voit attribuer cinq électrons, un par liaison et deux pour le doublet libre. **Dans ce schéma de Lewis, il forme trois liaisons covalentes et sa charge formelle est nulle.**

## A.2 — Diagramme de Frost de l’azote

### Q4
#### Solution

**A.2.1.** Dans les espèces données, on attribue $+1$ à l’hydrogène et $-2$ à l’oxygène. Si l’espèce contient $a$ atomes d’azote, $b$ hydrogènes et $c$ oxygènes, la somme des nombres d’oxydation vaut sa charge algébrique $q$.

$$
ai+b-2c=q
$$

Pour $\mathrm{N_2H_5^+}$, on obtient par exemple $2i+5=1$. En comptant par atome d’azote, les nombres d’oxydation sont les suivants.

| Espèce | Nombre d’oxydation de N |
| --- | ---: |
| $\mathrm{NH_4^+}$ | $-3$ |
| $\mathrm{N_2H_5^+}$ | $-2$ |
| $\mathrm{NH_3OH^+}$ | $-1$ |
| $\mathrm{N_2}$ | $0$ |
| $\mathrm{H_2N_2O_2}$ | $+1$ |
| $\mathrm{NO}$ | $+2$ |
| $\mathrm{HNO_2}$ | $+3$ |
| $\mathrm{N_2O_4}$ | $+4$ |
| $\mathrm{NO_3^-}$ | $+5$ |

### Q5
#### Solution

**A.2.2.** Les conjugués neutres des cations se déduisent par perte d’un proton. Celui du nitrate se déduit par ajout d’un proton.

| Espèce neutre | Nom |
| --- | --- |
| $\mathrm{NH_3}$ | Ammoniac |
| $\mathrm{N_2H_4}$ | Hydrazine |
| $\mathrm{NH_2OH}$ | Hydroxylamine |
| $\mathrm{N_2}$ | Diazote |
| $\mathrm{H_2N_2O_2}$ | Acide hyponitreux |
| $\mathrm{NO}$ | Monoxyde d’azote |
| $\mathrm{HNO_2}$ | Acide nitreux |
| $\mathrm{N_2O_4}$ | Tétraoxyde de diazote |
| $\mathrm{HNO_3}$ | Acide nitrique |

### Q6
#### Solution

**A.2.3.** **L’ion ammonium** $\mathrm{NH_4^+}$ possède le nombre d’oxydation minimal, $-3$. On lui attribue une ordonnée nulle et on prend pour abscisse $x=i+3$ afin de le placer à l’origine. Un axe gradué directement en $i$ place ce même point en $(-3,0)$.

### Q7
#### Solution

**A.2.4.** On note $y_i$ l’ordonnée de l’espèce de nombre d’oxydation $i$. Pour une référence ammonium et une réduction de $A_i$ à $\mathrm{NH_4^+}$, le nombre d’électrons transférés par atome d’azote est $i+3$. Pour $i>-3$, on a

$$
y_i=(i+3)E^\circ(A_i/\mathrm{NH_4^+})
$$

La pente entre deux points est le potentiel standard du couple, écrit dans le sens oxydant sur réducteur. Les nombres d’oxydation successifs diffèrent d’une unité, soit un électron par atome d’azote. Pour deux points successifs, on a donc

$$
y_{i+1}=y_i+E^\circ(A_{i+1}/A_i)
$$

On cumule les potentiels de l’annexe à partir de $y_{-3}=0$.

| Espèce | $i$ | $x$ | $y_i$ en V |
| --- | ---: | ---: | ---: |
| $\mathrm{NH_4^+}$ | $-3$ | $0$ | $0$ |
| $\mathrm{N_2H_5^+}$ | $-2$ | $1$ | $1{,}27$ |
| $\mathrm{NH_3OH^+}$ | $-1$ | $2$ | $2{,}68$ |
| $\mathrm{N_2}$ | $0$ | $3$ | $0{,}81$ |
| $\mathrm{H_2N_2O_2}$ | $+1$ | $4$ | $3{,}46$ |
| $\mathrm{NO}$ | $+2$ | $5$ | $4{,}17$ |
| $\mathrm{HNO_2}$ | $+3$ | $6$ | $5{,}17$ |
| $\mathrm{N_2O_4}$ | $+4$ | $7$ | $6{,}24$ |
| $\mathrm{NO_3^-}$ | $+5$ | $8$ | $7{,}03$ |

### Q8
#### Solution

**A.2.5.** À $\mathrm{pH}=0$, on place les points aux coordonnées de la Q7 et on relie les points consécutifs. Les points sont arrondis verticalement dans le croquis.

```text
y (V)
7,0 |                                                       ··●
6,5 |                                                   ····
6,0 |                                               ///●
5,5 |                                            ///
5,0 |                                         //●
4,5 |                                     ////
4,0 |                                ····●
3,5 |                             ●··
3,0 |                            /
2,5 |             //●\         //
2,0 |           //    \\      /
1,5 |        ●//        \\   /
1,0 |      //             \●/
0,5 |   ///
0,0 | ●/
    +----------------------------------------------------------> x
      0      1      2      3      4      5      6      7      8
```

### Q9
#### Solution

**A.2.6.** Pour une réaction rédox de pile transférant $n$ moles d’électrons par mole de réaction,

$$
\boxed{\Delta_{\mathrm r}G^\circ=-nF E^\circ_{\mathrm{pile}}}
$$

$F$ est la constante de Faraday. Le potentiel standard d’un couple est celui de l’électrode de ce couple rapporté à l’électrode standard à hydrogène.

### Q10
#### Solution

**A.2.7.** Soient $M$ une espèce de degré intermédiaire, $L$ une espèce de degré inférieur et $H$ une espèce de degré supérieur.

Pour une mole d’atomes d’azote initialement dans $M$, le bilan électronique fixe les fractions $\lambda$ et $1-\lambda$ dans les espèces de degrés inférieur et supérieur.

$$
\lambda=\frac{x_H-x_M}{x_H-x_L}
$$

À un facteur $F$ près, l’ordonnée mesure l’enthalpie libre standard de formation rédox par mole d’azote, avec l’ammonium comme référence. La réaction de dismutation a donc pour enthalpie libre standard, par mole d’azote,

$$
\Delta_{\mathrm{dism}}G^\circ=F\bigl(\lambda y_L+(1-\lambda)y_H-y_M\bigr)
$$

La somme pondérée est l’ordonnée du segment $LH$ à l’abscisse de $M$. **La dismutation est favorisée en conditions standard si le point de $M$ se situe au-dessus du segment.**

### Q11
#### Solution

**A.2.8.** Avec les deux voisins immédiats, le critère de la Q10 donne une dismutation pour $\mathrm{NH_3OH^+}$, $\mathrm{H_2N_2O_2}$ et $\mathrm{N_2O_4}$. Leurs ordonnées dépassent respectivement $1{,}04$, $2{,}49$ et $6{,}10\,\mathrm V$, ordonnées des cordes correspondantes.

Pour tester la stabilité contre toute dismutation vers des espèces du tableau, on prend l’enveloppe convexe inférieure. Entre $x=0$ et $x=3$, les deux points intérieurs sont au-dessus de la corde ammonium–diazote. Entre $x=3$ et $x=8$, les quatre points intérieurs sont au-dessus de la corde diazote–nitrate. Les pentes des deux cordes sont croissantes.

**Les espèces stables vis-à-vis de ce critère à $\mathrm{pH}=0$ sont $\mathrm{NH_4^+}$, $\mathrm{N_2}$ et $\mathrm{NO_3^-}$. Les six autres peuvent se dismuter thermodynamiquement vers des espèces du tableau.**

### Q12
#### Solution

**A.2.9.** Pour chaque couple, on prend la pente de la droite reliant ses deux points.

$$
E^\circ(A_h/A_b)=\frac{y_h-y_b}{x_h-x_b}
$$

$$
\boxed{E^\circ(\mathrm{N_2/NH_4^+})=0{,}27\,\mathrm V}
$$

$$
\boxed{E^\circ(\mathrm{NO_3^-/N_2})\simeq1{,}24\,\mathrm V}
$$

$$
\boxed{E^\circ(\mathrm{NO_3^-/NH_4^+})\simeq0{,}88\,\mathrm V}
$$

## A.3 — Dérivés azotés naturels

### Q13
#### Solution

**A.3.1.** Le principal réservoir accessible en surface est **le diazote atmosphérique**, qui représente environ $78\,\%$ de l’air sec en volume.

### Q14
#### Solution

**A.3.2.** Les **acides aminés** contiennent de l’azote dans leur groupe amino. Les **nucléotides** en contiennent dans leur base azotée.

### Q15
#### Solution

**A.3.3.** Les acides aminés forment des **polypeptides**, constituants des protéines. Le groupe carboxyle d’un acide aminé se lie au groupe amino d’un autre pour donner une **liaison peptidique**, de type amide, $\mathrm{-C(=O)-NH-}$. Les nucléotides forment l’ADN ou l’ARN par des liaisons phosphodiester entre leurs unités sucre et phosphate.

### Q16
#### Solution

**A.3.4.** La **caféine**, la **théobromine** et la **pipérine** sont trois autres alcaloïdes.

### Q17
#### Solution

**A.3.5.** La quinine possède un **alcool secondaire**, un **éther aryle–méthyle**, un **alcène terminal** et une **amine tertiaire** dans le motif quinuclidine. Son noyau **quinoléine** est un hétéroaromatique azoté à deux cycles fusionnés.

### Q18
#### Solution

**A.3.6.** **La quinine est chirale.** Le carbone qui porte le groupe hydroxyle est lié à quatre groupes différents, l’hydrogène, l’hydroxyle, le fragment quinoléinyle et le fragment quinuclidinyle. Ce site est unique dans la molécule. La réflexion en inverse la configuration et l’image miroir est donc non superposable.

### Q19
#### Solution

**A.3.7.** L’émission bleue sous excitation ultraviolette est une **fluorescence** de la quinine.

### Q20
#### Solution

**A.3.8.** La quinine absorbe un photon ultraviolet et atteint un état électronique excité. Après relaxation vibrationnelle, elle revient à l’état fondamental en émettant un photon visible. L’énergie perdue avant l’émission explique la plus grande longueur d’onde du photon émis. Les électrons du système conjugué et les hétéroatomes déterminent les niveaux électroniques accessibles.

### Q21
#### Solution

**A.3.9.** En **spectrofluorimétrie**, l’intensité émise permet de doser une espèce fluorescente. En **microscopie de fluorescence**, un marqueur fluorescent permet de localiser une structure dans une cellule.


## B — Synthèse industrielle des composés azotés principaux

## B.1 — Ammoniac

## B.1.1 — Étude thermodynamique

### Q22
#### Solution

**B.1.1.** Pour la réaction gazeuse (1), l’approximation d’Ellingham revient à négliger la variation de $\Delta_{\mathrm r}H^\circ$ et de $\Delta_{\mathrm r}S^\circ$ avec la température, sur un intervalle sans changement de phase. Elle correspond à négliger $\Delta_{\mathrm r}C_p^\circ$ dans les relations de Kirchhoff.

$$
\boxed{\Delta_{\mathrm r}G^\circ(T)\simeq\Delta_{\mathrm r}H^\circ(T_0)-T\Delta_{\mathrm r}S^\circ(T_0)}
$$

### Q23
#### Solution

**B.1.2.** Les valeurs standard de formation et les entropies molaires de l’annexe donnent, pour la réaction écrite avec deux moles d’ammoniac formées,

$$
\Delta_{\mathrm r}H^\circ=2\Delta_{\mathrm f}H^\circ(\mathrm{NH_3})
$$

$$
\Delta_{\mathrm r}H^\circ=-92{,}6\,\mathrm{kJ\,mol^{-1}}
$$

$$
\Delta_{\mathrm r}S^\circ=2S^\circ(\mathrm{NH_3})-S^\circ(\mathrm{N_2})-3S^\circ(\mathrm{H_2})
$$

$$
\Delta_{\mathrm r}S^\circ=-198{,}7\,\mathrm{J\,K^{-1}\,mol^{-1}}
$$

Avec $T$ en kelvins, l’expression numérique est

$$
\boxed{\frac{\Delta_{\mathrm r}G^\circ(T)}{\mathrm{kJ\,mol^{-1}}}\simeq -92{,}6+0{,}1987\,\frac{T}{\mathrm K}}
$$

Pour un mélange quelconque, le quotient réactionnel $Q_{\mathrm r}$ apporte le terme de composition.

$$
\Delta_{\mathrm r}G(T)=\Delta_{\mathrm r}G^\circ(T)+RT\ln Q_{\mathrm r}
$$

### Q24
#### Solution

**B.1.3.** Trois espèces engagées dans une réaction indépendante donnent deux constituants indépendants. Il y a une phase gazeuse.

$$
v=(3-1)+2-1
$$

**La variance vaut 3.** On peut fixer trois paramètres intensifs, par exemple la température, la pression totale et le rapport molaire du dihydrogène au diazote. L’alimentation stœchiométrique sans ammoniac initial fixe ce rapport à 3, que la réaction conserve.

### Q25
#### Solution

**B.1.4.** La réaction (1) est exothermique. D’après la relation de Van ’t Hoff,

$$
\frac{\mathrm d\ln K^\circ}{\mathrm dT}=\frac{\Delta_{\mathrm r}H^\circ}{RT^2}
$$

La dérivée étant négative, **une baisse de température favorise la formation d’ammoniac à l’équilibre**. La température de fonctionnement tient aussi compte de la vitesse de réaction.

### Q26
#### Solution

**B.1.5.** Pour des gaz parfaits, l’activité de chaque espèce vaut sa pression partielle rapportée à la pression standard. On note $z_i$ sa fraction molaire.

$$
Q_{\mathrm r}=\left(\frac{P}{p^\circ}\right)^{-2}\frac{z_{\mathrm{NH_3}}^2}{z_{\mathrm{N_2}}z_{\mathrm{H_2}}^3}
$$

Une compression isotherme appliquée à un mélange à l’équilibre abaisse d’abord $Q_{\mathrm r}$. Il y a ensuite évolution dans le sens direct jusqu’à rétablir $Q_{\mathrm r}=K^\circ$. **Une pression élevée favorise la formation d’ammoniac.**

### Q27
#### Solution

**B.1.6.** À température et volume fixés, chaque pression partielle réactive vaut $n_iRT/V$. L’ajout d’un gaz inerte laisse ces pressions et le quotient réactionnel inchangés. **L’équilibre est conservé.**

À température et pression totale fixées, l’ajout dilue les réactifs et les produits. Si $n_{\mathrm{tot}}$ est la quantité totale avant l’ajout et $n_{\mathrm I}$ la quantité d’inerte introduite, les pressions partielles réactives sont multipliées par

$$
\alpha=\frac{n_{\mathrm{tot}}}{n_{\mathrm{tot}}+n_{\mathrm I}}
$$

Le mélange étant initialement à l’équilibre, le quotient juste après l’ajout vaut

$$
Q'_{\mathrm r}=\alpha^{-2}K^\circ
$$

Comme $\alpha<1$, le quotient dépasse $K^\circ$. **Sous pression totale fixée, l’équilibre se déplace vers le diazote et le dihydrogène.**

## B.1.2 — Étude cinétique

### Q28
#### Solution

**B.1.7.** Un **catalyseur** accélère une réaction en ouvrant un chemin réactionnel de barrière plus basse. Il intervient dans des étapes élémentaires et est régénéré au cours du cycle. La constante thermodynamique d’équilibre reste la même.

### Q29
#### Solution

**B.1.8.** En catalyse hétérogène, le catalyseur et les réactifs appartiennent à des phases distinctes. Ici, le catalyseur est solide et les réactifs gazeux. La séparation et la réutilisation du solide sont facilitées. La surface active est finie, le transport de matière peut limiter la vitesse et la surface peut se désactiver, notamment par empoisonnement ou frittage.

### Q30
#### Solution

**B.1.9.** On utilise les pressions réduites $a_i=p_i/p^\circ$, numériquement égales aux pressions exprimées en bar. On pose

$$
X=\frac{a_{\mathrm{H_2}}^3}{a_{\mathrm{NH_3}}^2}
$$

La loi imprimée se réécrit

$$
v=k_2 X^n\left(K a_{\mathrm{N_2}}-\frac{k_2}{X}\right)
$$

À l’équilibre, la parenthèse s’annule. Ainsi, avec le deuxième facteur $k_2$ tel qu’il est imprimé,

$$
\boxed{\frac{K}{k_2}=K^\circ}
$$

$K$ est le coefficient de la contribution directe dans la parenthèse. Si le terme inverse dans cette parenthèse a pour coefficient $1$, on retrouve l’identification usuelle $K=K^\circ$.

### Q31
#### Solution

**B.1.10.** À composition et coefficients fixés, la loi s’écrit $v=A X^n$, avec $A>0$ en régime de synthèse nette. On a

$$
\frac{\partial v}{\partial n}=v\ln X
$$

**Pour $X>1$, la vitesse augmente avec $n$. Pour $0<X<1$, elle diminue avec $n$.** Si $X=1$, la vitesse est indépendante de $n$.

Sur l’intervalle $[0,1]$, les maxima des deux premiers cas sont respectivement en $1$ et en $0$. La valeur empirique $0{,}5$ ne suffit donc pas à établir un optimum universel.

## B.1.3 — Réalisation industrielle

### Q32
#### Solution

**B.1.11.** Le soufre du sulfure d’hydrogène est fixé dans le solide et les deux hydrogènes forment de l’eau.

$$
\boxed{\mathrm{ZnO(s)+H_2S(g)\longrightarrow ZnS(s)+H_2O(g)}}
$$

### Q33
#### Solution

**B.1.12.** Pour un reformage à la vapeur, la loi de Hess donne

$$
\Delta_{\mathrm r}H_2^\circ=\Delta_{\mathrm f}H^\circ(\mathrm{CO,g})-\Delta_{\mathrm f}H^\circ(\mathrm{CH_4,g})-\Delta_{\mathrm f}H^\circ(\mathrm{H_2O,g})
$$

L’annexe ne fournit pas ces trois données. En utilisant les valeurs usuelles à $298\,\mathrm K$, respectivement $-110{,}5$, $-74{,}8$ et $-241{,}8\,\mathrm{kJ\,mol^{-1}}$, on obtient

$$
\boxed{\Delta_{\mathrm r}H_2^\circ\simeq +206\,\mathrm{kJ\,mol^{-1}}}
$$

La réaction est endothermique. **Une température élevée augmente la constante d’équilibre du reformage.**

### Q34
#### Solution

**B.1.13.** La conversion du monoxyde de carbone **produit une mole supplémentaire de dihydrogène par mole de CO convertie**. Elle **élimine le CO**, qui s’adsorbe sur le catalyseur de synthèse de l’ammoniac, en donnant un dioxyde de carbone plus facile à extraire.

### Q35
#### Solution

**B.1.14.** Un lavage par une solution aqueuse basique **absorbe le dioxyde de carbone** sous forme d’ions hydrogénocarbonate ou carbonate. En excès d’ions hydroxyde, le bilan est

$$
\boxed{\mathrm{CO_2+2\,OH^-\longrightarrow CO_3^{2-}+H_2O}}
$$

### Q36
#### Solution

**B.1.15.** À $T=723{,}15\,\mathrm K$, soit $450\,^\circ\mathrm C$, on modélise le mélange par des gaz parfaits. On pose $n_0=0{,}100\,\mathrm{mol}$, $c=RT/(Vp^\circ)$ et $u=\xi/n_0$ pour l’avancement réduit.

| Espèce | Quantité à l’avancement $\xi$ |
| --- | --- |
| $\mathrm{N_2}$ | $n_0-\xi$ |
| $\mathrm{H_2}$ | $3(n_0-\xi)$ |
| $\mathrm{NH_3}$ | $2\xi$ |

L’activité de chaque gaz vaut $c n_i$. En substituant les quantités dans le quotient, l’équation d’équilibre devient

$$
K^\circ=\frac{4u^2}{27(cn_0)^2(1-u)^4}
$$

Dans le domaine physique $0<u<1$, on prend la racine positive. En posant $\beta=\sqrt{27K^\circ}\,cn_0/2$, il vient

$$
u=\beta(1-u)^2
$$

La racine dans l’intervalle physique est

$$
u=\frac{2\beta}{1+2\beta+\sqrt{1+4\beta}}
$$

Avec $V=0{,}100\,\mathrm L$ et $p^\circ=1\,\mathrm{bar}$, on obtient $\beta\simeq 1{,}126$ et

$$
\xi_{\text{éq}}\simeq 0{,}04024\,\mathrm{mol}
$$

On calcule ensuite les pressions partielles par $p_i=n_iRT/V$.

| Espèce | $n_{i,\text{éq}}$ en mol | $p_{i,\text{éq}}$ en bar |
| --- | ---: | ---: |
| $\mathrm{N_2}$ | **0,0598** | **35,9** |
| $\mathrm{H_2}$ | **0,179** | **108** |
| $\mathrm{NH_3}$ | **0,0805** | **48,4** |

### Q37
#### Solution

**B.1.16.** La quantité totale diminue de $2\xi$ par rapport à sa valeur initiale $4n_0$. Par la loi des gaz parfaits,

$$
P_{\text{éq}}=\frac{RT}{V}(4n_0-2\xi_{\text{éq}})
$$

$$
\boxed{P_{\text{éq}}\simeq 192\,\mathrm{bar}}
$$

## B.2 — Acide nitrique

### Q38
#### Solution

**B.2.1.** On équilibre les deux bilans pour une même consommation de quatre moles d’ammoniac. L’hydrogène se retrouve dans l’eau. Pour la réaction (4), on obtient

$$
\boxed{\mathrm{4\,NH_3+5\,O_2\longrightarrow 4\,NO+6\,H_2O}}
$$

Pour la réaction (5), on obtient

$$
\boxed{\mathrm{4\,NH_3+3\,O_2\longrightarrow 2\,N_2+6\,H_2O}}
$$

### Q39
#### Solution

**B.2.2.** Les deux bilans consomment la même quantité d’ammoniac. On compare leurs enthalpies libres standard de réaction données en fonction de $T$.

$$
\frac{\Delta_{\mathrm r}G_4^\circ-\Delta_{\mathrm r}G_5^\circ}{\mathrm{kJ\,mol^{-1}}}=361{,}2-0{,}0498\,\frac{T}{\mathrm K}
$$

Les deux expressions se croisent vers $7{,}25\times10^3\,\mathrm K$. **La réaction (5) est thermodynamiquement plus favorable en conditions standard aux températures pertinentes pour le procédé.** Pour $T$ supérieur à la température de croisement, le classement des formules extrapolées s’inverse. L’expression « à toute température » doit donc être limitée au domaine pertinent.

### Q40
#### Solution

**B.2.3.** Le procédé recherche **la réaction (4)**, car le monoxyde d’azote peut être oxydé ensuite jusqu’au nitrate. La réaction (5) consomme de l’ammoniac au profit de diazote.

### Q41
#### Solution

**B.2.4.** Les grilles métalliques fournissent une surface sur laquelle s’adsorbent les réactifs. Les étapes de transformation des espèces adsorbées puis de désorption ouvrent une voie à barrière plus faible. **Le catalyseur favorise cinétiquement la production de NO** en modifiant les vitesses relatives des voies concurrentes.

### Q42
#### Solution

**B.2.5.** Le monoxyde d’azote capte un atome d’oxygène par molécule.

$$
\boxed{\mathrm{2\,NO+O_2\longrightarrow 2\,NO_2}}
$$

### Q43
#### Solution

**B.2.6.** Dans l’eau, l’azote de $\mathrm{NO_2}$ au degré $+4$ donne autant d’azote au degré $+3$ que d’azote au degré $+5$. Le bilan (7) est une dismutation.

$$
\boxed{\mathrm{2\,NO_2+H_2O\longrightarrow HNO_2+HNO_3}}
$$

### Q44
#### Solution

**B.2.7.** Le passage de l’azote de $+3$ à $+4$ dans $\mathrm{NO_2}$ serait une oxydation. La formation d’acide nitrique au degré $+5$ serait également une oxydation. Le texte donne donc un bilan de dismutation impossible.

Le produit réduit usuel est $\mathrm{NO}$, dont l’azote est au degré $+2$. Deux azotes gagnent chacun un électron pour un azote qui en cède deux.

$$
\boxed{\mathrm{3\,HNO_2\longrightarrow 2\,NO+HNO_3+H_2O}}
$$

### Q45
#### Solution

**B.2.8.** On additionne trois fois (7) à la réaction (8) corrigée. Les trois molécules de $\mathrm{HNO_2}$ s’éliminent. Après simplification et division des coefficients par deux, on obtient

$$
\boxed{\mathrm{3\,NO_2+H_2O\longrightarrow 2\,HNO_3+NO}}
$$

### Q46
#### Solution

**B.2.9.** On note $S_{\mathrm F}$ la surface française et $f$ sa fraction cultivée. Comme $1\,\mathrm{km^2}$ vaut $100\,\mathrm{ha}$, la surface cultivée $S_{\mathrm c}=f S_{\mathrm F}$ est d’environ 18,3 millions d’hectares.

Avec un dépôt annuel surfacique $j$, la masse annuelle d’acide nitrique déposée sur la surface cultivée est

$$
m_{\mathrm a}=jS_{\mathrm c}
$$

$$
m_{\mathrm a}\simeq1{,}28\times10^8\,\mathrm{kg\,an^{-1}}
$$

Pour une économie d’engrais **à apport total d’azote égal**, une mole d’acide apporte un atome d’azote et une mole de nitrate d’ammonium en apporte deux. Les masses molaires valent respectivement $63$ et $80\,\mathrm{g\,mol^{-1}}$.

$$
m_{\text{équiv}}=m_{\mathrm a}\frac{M(\mathrm{NH_4NO_3})}{2M(\mathrm{HNO_3})}
$$

$$
\boxed{m_{\text{équiv}}\simeq8{,}1\times10^4\,\mathrm{t\,an^{-1}}}
$$

Cela représente environ **$2{,}7\,\%$** de la consommation indiquée, si tout l’azote ainsi déposé est comptabilisé. Pour une comparaison limitée aux ions nitrate, une mole d’acide équivaut à une mole de sel. La masse correspondante est deux fois plus grande, soit environ $1{,}6\times10^5\,\mathrm{t\,an^{-1}}$ ou $5{,}4\,\%$ de la consommation.


## C — Azote en synthèse organique au laboratoire

## C.1 — La strychnine

### Q47
#### Solution

**C.1.1.** Le signe **$(−)$ signifie lévogyre**. La rotation du plan de polarisation est négative dans les conditions de mesure de la longueur d’onde, de la température et du milieu.

### Q48
#### Solution

**C.1.2.** Le principe de la **polarimétrie** consiste à comparer l’orientation de l’analyseur pour une cuve de référence et pour une cuve contenant l’échantillon. La lumière est polarisée linéairement avant la cuve. L’angle à retrouver pour une même extinction indique la rotation $\alpha$ due à l’échantillon. Pour une solution homogène de concentration massique $c$ dans une cuve de longueur $l$,

$$
\alpha=[\alpha]^T_\lambda lc
$$

Le signe négatif de l’angle mesuré caractérise l’échantillon lévogyre.

### Q49
#### Solution

**C.1.3.** **La $(+)$-strychnine est l’image miroir de la structure numérotée 3.** Une représentation non ambiguë consiste à recopier la connectivité du dessin de l’énoncé et à échanger chaque coin plein avec un coin hachuré, y compris pour les hydrogènes explicités. Chaque configuration tétraédrique est alors inversée. La double liaison conserve sa géométrie.

### Q50
#### Solution

**C.1.4.** La molécule possède **un énantiomère**, obtenu en inversant simultanément ses six centres stéréogènes carbonés. Le décompte formel, pour six centres pris comme indépendants dans un squelette sans symétrie interne, donne $2^6$ configurations.

$$
N_{\mathrm{diast,formel}}=2^6-2
$$

Cela donne **62 diastéréoisomères formels** après retrait de la configuration étudiée et de son miroir. La rigidité du squelette polycyclique impose des contraintes géométriques. Le décompte formel constitue donc un maximum.

### Q51
#### Solution

**C.1.5.** La molécule possède un **amide tertiaire cyclique** ou lactame, une **amine tertiaire**, un **éther cyclique**, un **alcène** et un **cycle benzénique**.

### Q52
#### Solution

**C.1.6.** La bande la plus diagnostique est celle du **carbonyle du lactame**, forte, vers $1650$ à $1700\,\mathrm{cm^{-1}}$. On attend aussi les bandes suivantes.

| Liaison ou motif | Domaine indicatif en $\mathrm{cm^{-1}}$ |
| --- | --- |
| $\mathrm{C=C}$ de l’alcène | 1620–1680 |
| Vibrations du noyau aromatique | Voisinage de 1500 et 1600 |
| $\mathrm{C-O}$ de l’éther | 1000–1300 |
| $\mathrm{C-H}$ aliphatique | 2850–2960 |
| $\mathrm{C-H}$ vinylique et aromatique | Un peu au-dessus de 3000 |

Les deux azotes sont substitués et l’oxygène de l’éther est engagé dans deux liaisons avec du carbone. Une bande d’élongation $\mathrm{N-H}$ ou $\mathrm{O-H}$ serait donc inattendue.

### Q53
#### Solution

**C.1.7.** En RMN du proton, on repère **les quatre hydrogènes aromatiques** et **le proton vinylique** grâce à leur déblindage. Les hydrogènes du $\mathrm{CH}$ et du $\mathrm{CH_2}$ directement liés à l’oxygène de l’éther sont également déblindés par rapport aux hydrogènes aliphatiques usuels. Dans ce squelette chiral, les deux hydrogènes d’un même $\mathrm{CH_2}$ peuvent donner des signaux distincts.

## C.2 — Obtention du composé 2

### Q54
#### Solution

**C.2.1.** L’oxygène porte la charge formelle négative dans chaque écriture. Pour le tert-butyldiméthylsilanolate $\mathrm{TBSO^-}$, la structure est

$$
\boxed{\mathrm{(CH_3)_3C{-}Si(CH_3)_2{-}O^-}}
$$

Pour le 4-méthylbenzènesulfonate $\mathrm{TsO^-}$, on obtient

$$
\boxed{\mathrm{p{-}CH_3C_6H_4{-}S(=O)_2{-}O^-}}
$$

Dans le tosylate, la charge est délocalisée sur les oxygènes du sulfonate.

### Q55
#### Solution

**C.2.2.** Sur un éther silylé de type $\mathrm{R{-}O{-}SiR'_3}$, l’acide facilite la coupure de la liaison entre l’oxygène et le silicium par hydrolyse. **La fonction alcool est libérée.**

### Q56
#### Solution

**C.2.3.** Le tribromure de phosphore transforme un alcool adapté en **dérivé bromé**. L’alcool se lie au phosphore et le groupe lié à l’oxygène devient un meilleur groupe partant. Deux autres principes d’activation sont **la protonation de l’alcool**, qui permet le départ d’eau, et **la conversion en ester sulfonique**, dont le groupe partant est stabilisé.

### Q57
#### Solution

**C.2.4.** Le principe de cours est une **substitution nucléophile bimoléculaire** sur un carbone saturé accessible. Le doublet du nucléophile attaque du côté opposé au groupe partant. La liaison avec le nucléophile se forme tandis que la liaison avec le groupe partant se rompt. Pour un centre stéréogène, l’attaque arrière entraîne une inversion de géométrie locale. Ce mécanisme est décrit ici sur le plan général.

### Q58
#### Solution

**C.2.5.** Le dessin montre la formation d’un cycle par **création d’une liaison carbone–carbone intramoléculaire**. La famille de réactions illustrée est le couplage de Heck intramoléculaire. Son principe est l’association, sous catalyse palladiée, d’un site porteur d’un groupe partant et d’un alcène sur la même molécule.

### Q59
#### Solution

**C.2.6.** Une écriture de Lewis à octets du DMSO est

$$
\boxed{\mathrm{(CH_3)_2S^+{-}O^-}}
$$

Dans cette écriture, le soufre porte un doublet libre et l’oxygène en porte trois. On utilise aussi l’écriture $\mathrm{(CH_3)_2S{=}O}$. Le DMSO est un **solvant polaire aprotique**. Il solvate bien les cations et laisse relativement disponibles les nucléophiles anioniques, propriété favorable aux substitutions bimoléculaires.

## C.3 — Liaison double C=C et fonction carbonyle...

### Q60
#### Solution

**C.3.1.** La première addition est une **hydroboration**. Sur un alcène modèle, la liaison $\mathrm{B{-}H}$ s’ajoute de façon syn à la liaison double et donne un alkylborane. Pour un alcène terminal générique $\mathrm{R{-}CH{=}CH_2}$, le motif obtenu porte le bore à l’extrémité de la chaîne.

$$
\mathrm{R{-}CH_2{-}CH_2{-}BR'_2}
$$

Pour accéder au carbonyle figuré en 11, l’espèce soumise à l’oxydation de Swern est un **alcool**. Il faut donc distinguer l’alkylborane initial de l’alcool obtenu après conversion de la liaison $\mathrm{C{-}B}$ en $\mathrm{C{-}O}$, conversion laissée implicite par le schéma.

### Q61
#### Solution

**C.3.2.** Le bore du borane encombré se fixe préférentiellement au **carbone le moins encombré** de la double liaison. L’hydrogène est transféré sur l’autre carbone. Le carbone lié au bore est celui qui porte ensuite l’oxygène lors de la conversion en alcool.

### Q62
#### Solution

**C.3.3.** La réaction de Swern est une **oxydation d’alcool en composé carbonylé**. Un alcool primaire donne un aldéhyde, conforme au carbonyle terminal figuré en 11. Un alcool secondaire donne une cétone.

### Q63
#### Solution

**C.3.4.** Le DMSO est ici le précurseur d’un **réactif oxydant**, après activation du sulfoxyde. Son oxygène, riche en électrons, peut se lier à un électrophile lors de cette activation. Le soufre de l’espèce activée devient électrophile et peut fixer l’oxygène d’un alcool. Dans le bilan, l’alcool est oxydé et le DMSO est réduit en sulfure de diméthyle.

### Q64
#### Solution

**C.3.5.** La triéthylamine $\mathrm{N(CH_2CH_3)_3}$ est une **base de Brønsted**. Le doublet de son azote capte un proton. Dans le principe de l’oxydation de Swern, l’étape basique permet l’élimination qui conduit au composé carbonylé.

### Q65
#### Solution

**C.3.6.** Le dichlorométhane est le **solvant**. Sa formule est $\mathrm{CH_2Cl_2}$ et son carbone tétraédrique est lié à deux hydrogènes et deux chlores. C’est un solvant aprotique qui reste liquide à la température indiquée.

### Q66
#### Solution

**C.3.7.** À pression atmosphérique, le dioxyde de carbone solide se sublime vers $-78{,}5\,^\circ\mathrm C$. Cette transition fixe la température caractéristique d’un **bain frigorifique à la carboglace**, classiquement associé à l’acétone comme fluide de bain.

## C.4 — Fin de la synthèse

### Q67
#### Solution

**C.4.1.** Les deux dessins portent des groupements Boc et Ts. Le composé 12 présente explicitement un cycle fusionné au noyau benzénique du côté de l’azote sulfonylé. La double liaison du cycle non aromatique est dessinée plus bas dans 12 que dans 10 pour l’orientation retenue. Le schéma de C.3 numérote son produit 11 et celui de C.4 démarre à 12. La comparaison porte donc sur les motifs visibles dans les deux dessins.

### Q68
#### Solution

**C.4.2.** La formule brute $\mathrm{C_8H_{10}}$ laisse plusieurs structures possibles. Pour un dérivé benzénique, elle est compatible avec l’**éthylbenzène**, $\mathrm{C_6H_5{-}CH_2CH_3}$, et avec chacun des trois **xylènes**, $\mathrm{C_6H_4(CH_3)_2}$. L’identité et la fonction d’un composé ne peuvent être fixées par la formule brute seule. En général, un aromatique conjugué capable d’accepter un électron peut jouer le rôle de **médiateur dans un transfert électronique**.

### Q69
#### Solution

**C.4.3.** $\mathrm{Na}$ désigne le **sodium métallique**. C’est un réducteur qui cède un électron.

$$
\boxed{\mathrm{Na\longrightarrow Na^{+}+e^{-}}}
$$

### Q70
#### Solution

**C.4.4.** Avant une acylation sur l’azote, le motif à reconnaître est une **amine déprotégée**. Pour un exemple générique, le remplacement du substituant sulfonyle d’un sulfonamide $\mathrm{R_2N{-}S(=O)_2Ar}$ par un hydrogène donne le motif $\mathrm{R_2NH}$. La première transformation libère ainsi le site nucléophile destiné à réagir ensuite.

### Q71
#### Solution

**C.4.5.** L’**acylation** transfère à un substrat un groupe acyle $\mathrm{R{-}C(=O){-}}$. Sur un azote d’amine, elle crée une liaison entre l’azote et le carbone du carbonyle et donne une **fonction amide**.

### Q72
#### Solution

**C.4.6.** Sur une amine modèle, il faut un **donneur d’acyle activé**, dont le carbonyle est électrophile et porte un groupe partant. La forme libre de l’amine fournit le doublet nucléophile. Une base peut capter l’acide libéré lors de la substitution d’acyle. L’analyse s’arrête aux critères de choix du réactif et du milieu.

### Q73
#### Solution

**C.4.7.** Pour un bromure d’aryle, le carbone porteur est **$\mathrm{sp^2}$**. La géométrie du site interdit l’attaque arrière d’une $\mathrm{S_N2}$ ordinaire et la $\mathrm{S_N1}$ supposerait un cation aryle très défavorable. Une substitution aromatique nucléophile relève d’un mécanisme distinct qui demande une activation adaptée du cycle.

Sur le dessin du **composé 13**, le brome termine la chaîne du fragment acyle et est porté par un **carbone saturé**. Si la question vise ce brome, **une substitution bimoléculaire est possible en principe**. L’affirmation absolue de l’énoncé demande donc de préciser le site envisagé.

### Q74
#### Solution

**C.4.8.** Un **couplage palladié** fait former une liaison entre deux sites sous l’action d’un catalyseur au palladium. Une étape usuelle est l’addition oxydante d’une liaison carbone–halogène au palladium, suivie d’une étape de formation de liaison et de la régénération du catalyseur. Le dessin de 13 à 14 fait apparaître la disparition du brome du fragment acyle et l’apparition d’une insaturation sur ce fragment. Ces changements seuls indiquent une perte formelle de HBr. L’identification d’un couplage au sens strict demanderait d’établir quelle nouvelle liaison unit les deux partenaires.

### Q75
#### Solution

**C.4.9.** L’acidolyse d’un Boc libère un acide carbamique transitoire qui se décarboxyle. Le gaz caractéristique est **le dioxyde de carbone**. Le fragment tert-butyle donne **du tert-butanol** s’il est capté par l’eau. L’élimination peut aussi donner du **2-méthylpropène**, selon le milieu.

### Q76
#### Solution

**C.4.10.** L’amine libérée par déprotection reçoit une chaîne carbonée. Pour remonter à un donneur de chaîne, on repère dans le produit la nouvelle liaison entre azote et carbone. Le précurseur électrophile porte un groupe partant sur ce carbone. Le seul bilan de connectivité laisse la nature de ce groupe partant indéterminée.

### Q77
#### Solution

**C.4.11.** La formation d’une liaison de l’azote avec le carbone saturé d’une chaîne correspond à une **N-alkylation par substitution nucléophile**.

### Q78
#### Solution

**C.4.12.** Pour une amine secondaire modèle et un carbone saturé primaire, le doublet de l’azote attaque ce carbone tandis que le groupe partant $X$ se détache. L’étape bimoléculaire donne un ammonium.

$$
\mathrm{R_2NH+R'X\longrightarrow [R_2N(H)R']^{+}+X^{-}}
$$

Une espèce basique retire ensuite le proton de l’ammonium et forme l’amine tertiaire.

### Q79
#### Solution

**C.4.13.** La lecture des motifs conservés et de la nouvelle liaison du squelette indique une **fermeture de cycle par formation d’une liaison carbone–carbone**. La proximité des deux sites dans le même précurseur explique le caractère intramoléculaire. L’énoncé ne fournit pas les conditions de cette étape. La transformation est identifiée ici par son bilan de connectivité.

### Q80
#### Solution

**C.4.14.** La dernière transformation forme une liaison carbone–oxygène à l’intérieur du squelette. La fonction nouvellement constituée est **un éther cyclique**.

### Q81
#### Solution

**C.4.15.** L’alcool du précurseur est masqué sous forme d’**éther silylé**. Le principe de la déprotection est la coupure sélective de la liaison oxygène–silicium et la restitution de $\mathrm{O{-}H}$. L’analyse de sélectivité tient compte des autres groupes fonctionnels du squelette.

### Q82
#### Solution

**C.4.16.** Sur un squelette déjà chiral, des produits de même connectivité issus d’une fermeture qui diffère par la configuration d’un nouveau centre sont des **diastéréoisomères**. Ils sont **épimères** si un seul centre diffère. L’énoncé représente uniquement le produit recherché. La nature de tous les autres isomères dépend de leurs connectivités et configurations, qui restent à établir.

### Q83
#### Solution

**C.4.17.** Le principe d’une **chromatographie liquide analytique** est de distinguer les constituants par leurs signaux de rétention. Un détecteur de masse peut préciser la composition des pics. Des données de **RMN** aident à attribuer les isomères de même masse et, si des signaux diagnostiques sont résolus, à estimer leurs proportions.

### Q84
#### Solution

**C.4.18.** Pour un mélange modèle de diastéréoisomères, leur différence de propriétés physiques permet d’envisager une séparation dans un milieu achiral. La résolution analytique des espèces et l’attribution de leurs signaux servent à évaluer si cette séparation est possible. L’isolement de ce poison est abordé ici au niveau de ce principe.

### Q85
#### Solution

**C.4.19.** Une **masse exacte** permet de contrôler la formule brute. La **RMN du proton et du carbone**, avec leurs corrélations, permet de tester la connectivité et la stéréochimie relative. L’**IR** confirme notamment le lactame. La comparaison du **pouvoir rotatoire spécifique** avec une référence authentifiée, dans les mêmes conditions, vérifie le signe et la valeur attendus. C’est la concordance de ces données qui permet l’attribution.

## Bilan

Le diagramme de Frost relie potentiel, enthalpie libre et dismutation. Pour les procédés industriels, la comparaison de $Q_{\mathrm r}$ et de $K^\circ$ prédit le déplacement d’équilibre, tandis que la catalyse agit sur la vitesse et la sélectivité. En chimie organique, la connectivité, la configuration et les données spectroscopiques fournissent des critères complémentaires pour interpréter une transformation ou attribuer une structure.
