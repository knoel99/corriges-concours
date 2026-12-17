# ENS de Lyon Second concours — Chimie 2012 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette composition de trois heures, calculatrice autorisée, comporte 57 questions sur le brome. Elle associe structure électronique, équilibres en solution, électrolyse, cristallographie et réactivité organique. Les repères d’origine figurent au début de chaque solution. En III.A.2, la figure de la dernière page est à compléter sur le document réponse.

## I — Généralités sur le brome

## I.A — L’élément brome

### Q1

#### Solution

**I.A.1.** L’atome neutre de brome, de numéro atomique 35, possède 35 électrons. Sa configuration fondamentale est **$[\mathrm{Ar}]\,3d^{10}\,4s^2\,4p^5$**.

### Q2

#### Solution

**I.A.2.** La configuration de valence $4s^24p^5$ place le brome dans le **groupe 17 (VIIA), celui des halogènes**, et dans la quatrième période.

### Q3

#### Solution

**I.A.3.** Le brome naturel est un mélange de deux isotopes stables, $\mathrm{{}^{79}Br}$ et $\mathrm{{}^{81}Br}$, en proportions voisines. Sa masse molaire est la moyenne des masses molaires isotopiques pondérée par leurs abondances. Pour une fraction isotopique $x$ de $\mathrm{{}^{79}Br}$, on a

$$M(\mathrm{Br})=xM(\mathrm{{}^{79}Br})+(1-x)M(\mathrm{{}^{81}Br})$$

**Cette moyenne vaut environ $79{,}9\ \mathrm{g\,mol^{-1}}$.** Les nombres 79 et 81 comptent des nucléons.

### Q4

#### Solution

**I.A.4.** Dans le modèle de l’atome isolé, les trois orbitales $4p$ sont dégénérées et au-dessus de $4s$. La répartition en cases quantiques suit la règle de Hund et respecte le principe de Pauli.

```text
Énergie ↑
        │  4px [↑↓]    4py [↑↓]    4pz [↑ ]
        │
        │  4s  [↑↓]
```

L’orbitale **$4s$ est sphérique**. Chaque orbitale **$4p$ possède deux lobes de phases opposées**, alignés sur l’un des trois axes $x,y,z$. Le plan nodal angulaire est le plan passant par le noyau et perpendiculaire à cet axe.

```text
4s (coupe)     4p selon son axe
   ( ○ )         (−) • (+)
```

## I.B — Le dibrome

### Q5

#### Solution

**I.B.1.** Dans les conditions normales, **$\mathrm{Cl_2}$ est gazeux, $\mathrm{Br_2}$ liquide et $\mathrm{I_2}$ solide**. Ces molécules homonucléaires sont apolaires. Les interactions de dispersion de London augmentent avec la polarisabilité du nuage électronique, donc de $\mathrm{Cl_2}$ à $\mathrm{I_2}$. La cohésion des phases condensées et les températures de changement d’état augmentent en conséquence.

### Q6

#### Solution

**I.B.2.** Pour les halogènes usuels, l’ordre croissant de polarisabilité est **$\mathrm{F}<\mathrm{Cl}<\mathrm{Br}<\mathrm{I}$**.

En descendant la colonne, le nuage de valence est plus étendu et se déforme plus facilement sous l’action d’un champ électrique.

L’astate se place au-delà de l’iode dans cette tendance.

## I.C — Molécules bromées

### Q7

#### Solution

**I.C.1.** Dans le tableau, DL désigne un doublet libre. Le modèle VSEPR compte une liaison multiple comme un seul domaine.

| Espèce | Nombre d’oxydation de Br | Structure de Lewis | VSEPR | Géométrie |
| --- | --- | --- | --- | --- |
| $\mathrm{BrO^-}$ | **$+\mathrm{I}$** | Br–O⁻, trois DL sur chacun des deux atomes | $AX_1E_3$ si Br sert de référence | Linéaire, car diatomique |
| $\mathrm{BrF_5}$ | **$+\mathrm{V}$** | Cinq liaisons simples Br–F, un DL sur Br, trois sur chaque F | $AX_5E_1$ | Pyramide à base carrée, un F au sommet et le DL à la position opposée |
| $\mathrm{PBr_3}$ | **$-\mathrm{I}$** | Trois liaisons simples P–Br, un DL sur P, trois sur chaque Br | $AX_3E_1$ autour de P | Pyramide trigonale, les trois Br forment la base |
| $\mathrm{BrO_4^-}$ | **$+\mathrm{VII}$** | Trois liaisons Br=O et une liaison Br–O⁻, aucun DL sur Br. Deux DL sur chaque O doublement lié, trois sur O⁻. Quatre formes mésomères équivalentes | $AX_4$ | Tétraèdre, Br au centre et O aux sommets |

## II — Le brome en solution

## II.A — Diagramme E-pH

### Q8

#### Solution

**II.A.1.** Le bromate $\mathrm{BrO_3^-}$ contient du brome au degré $+\mathrm{V}$. À $298\ \mathrm K$, on note $b$ le facteur décimal de Nernst. On assimile les activités des espèces bromées dissoutes sur les frontières à $0{,}10$ et celle de l’eau à 1.

$$b=\frac{RT\ln 10}{F}$$

$$b\simeq0{,}05916\ \mathrm V$$

Pour le couple $\mathrm{Br_2/Br^-}$, la réduction s’écrit

$$\mathrm{Br_2}+2\mathrm e^-\rightleftharpoons 2\mathrm{Br^-}$$

$$E=1{,}08+\frac b2\log_{10}\!\left(\frac{a(\mathrm{Br_2})}{a(\mathrm{Br^-})^2}\right)$$

$$\boxed{E_{\mathrm{Br_2/Br^-}}\simeq1{,}110\ \mathrm V}$$

La demi-équation de réduction vers le dibrome est

$$2\mathrm{BrO_3^-}+12\mathrm H^++10\mathrm e^-\rightleftharpoons\mathrm{Br_2}+6\mathrm{H_2O}$$

$$E=1{,}50+\frac b{10}\log_{10}\!\left(\frac{a(\mathrm{BrO_3^-})^2a(\mathrm H^+)^{12}}{a(\mathrm{Br_2})}\right)$$

$$\boxed{E_{\mathrm{BrO_3^-/Br_2}}\simeq(1{,}494-0{,}0710\,\mathrm{pH})\ \mathrm V}$$

Les potentiels sont rapportés à l’électrode standard à hydrogène (ESH).

### Q9

#### Solution

**II.A.2.** Le domaine du dibrome exige un potentiel au-dessus de la frontière $\mathrm{Br_2/Br^-}$ et au-dessous de la frontière $\mathrm{BrO_3^-/Br_2}$. Ces droites se coupent à

$$\mathrm{pH}_*=\frac{(1{,}50-1{,}08)\,\mathrm V-3b/5}{6b/5}$$

$$\boxed{\mathrm{pH}_*\simeq5{,}42}$$

**Sous ce pH, le dibrome possède un domaine de prédominance. Au-dessus, il se dismute**, selon le bilan du système simplifié

$$3\mathrm{Br_2}+3\mathrm{H_2O}\longrightarrow\mathrm{BrO_3^-}+5\mathrm{Br^-}+6\mathrm H^+$$

### Q10

#### Solution

**II.A.3.** La réduction directe du bromate s’écrit

$$\mathrm{BrO_3^-}+6\mathrm H^++6\mathrm e^-\rightleftharpoons\mathrm{Br^-}+3\mathrm{H_2O}$$

Pour une mole de bromate, sa réduction en dibrome transfère cinq moles d’électrons, et la réduction du dibrome ainsi produit en bromure en transfère une. L’additivité des enthalpies libres standard donne

$$E^\circ_{\mathrm{BrO_3^-/Br^-}}=\frac{5E^\circ_{\mathrm{BrO_3^-/Br_2}}+E^\circ_{\mathrm{Br_2/Br^-}}}{6}$$

$$E^\circ_{\mathrm{BrO_3^-/Br^-}}=1{,}43\ \mathrm V$$

Les activités du bromate et du bromure sont égales sur la frontière. La loi de Nernst donne alors

$$\boxed{E_{\mathrm{BrO_3^-/Br^-}}\simeq(1{,}430-0{,}05916\,\mathrm{pH})\ \mathrm V}$$

Cette droite est une frontière effective pour $\mathrm{pH}>\mathrm{pH}_*$. À gauche, les deux frontières de Q8 encadrent le domaine du dibrome. À droite, le bromate prédomine au-dessus de la droite et le bromure au-dessous.

```text
E (V/ESH)
   ↑              BrO₃⁻
   │╲
   │  ╲  Br₂
   │    ╲
   │      ╲
   │        ╲
   │──────────●       E du point triple ≈ 1,110 V
   │            ╲
   │  Br⁻         ╲
   │                ╲
   └──────────┴──────────────────→ pH
   0         5,42
```

### Q11

#### Solution

**II.A.4.** En milieu basique apparaît **l’ion hypobromite $\mathrm{BrO^-}$**, où le brome est au degré $+\mathrm I$. C’est la base conjuguée de l’acide hypobromeux $\mathrm{HBrO}$.

### Q12

#### Solution

**II.A.5.** Le couple acide-base $\mathrm{HBrO/BrO^-}$ introduit une limite de spéciation du brome au degré $+\mathrm I$ à $\mathrm{pH}=pK_a$ pour des activités égales. Les frontières redox faisant intervenir ce degré changent de pente lors de la déprotonation.

En milieu acide, la frontière formelle $\mathrm{HBrO/Br_2}$ est donnée par la réduction suivante et la loi de Nernst.

$$2\mathrm{HBrO}+2\mathrm H^++2\mathrm e^-\rightleftharpoons\mathrm{Br_2}+2\mathrm{H_2O}$$

$$E_{\mathrm{HBrO/Br_2}}=1{,}60\ \mathrm V-b/2-b\,\mathrm{pH}$$

Pour $0\le\mathrm{pH}\le\mathrm{pH}_*$, cette droite est au-dessus de celle de $\mathrm{BrO_3^-/Br_2}$. Le bromate prend donc le dessus avant que $\mathrm{HBrO}$ puisse prédominer.

Pour $\mathrm{pH}_*<\mathrm{pH}<pK_a$, on compare à la frontière entre bromate et bromure. En combinant les couples $\mathrm{HBrO/Br_2}$ et $\mathrm{Br_2/Br^-}$, puis en considérant la déprotonation de $\mathrm{HBrO}$, on obtient les droites formelles

$$E_{\mathrm{HBrO/Br^-}}=1{,}34\ \mathrm V-\frac b2\,\mathrm{pH}$$

$$E_{\mathrm{BrO^-/Br^-}}=1{,}34\ \mathrm V+\frac b2pK_a-b\,\mathrm{pH}$$

Ces droites se situent au-dessus de la frontière $\mathrm{BrO_3^-/Br^-}$ dans leurs intervalles respectifs au-delà de $\mathrm{pH}_*$, car $pK_a$ de l’acide hypobromeux est voisin de 8,7. **En tenant compte du bromate, les domaines d’équilibre de Q10 subsistent. Le degré $+\mathrm I$ figure sur un tracé de frontières formelles et peut être observé transitoirement.**

Pour décrire l’évolution à court terme, on peut tracer le diagramme restreint aux degrés $-\mathrm I$, $0$ et $+\mathrm I$. À droite de la verticale de déprotonation, le domaine de l’hypobromite est au-dessus de la frontière formelle $\mathrm{BrO^-/Br^-}$.

### Q13

#### Solution

**II.A.6.** Tant que le milieu reste basique, le dibrome donne d’abord du bromure et de l’hypobromite par dismutation.

$$\boxed{\mathrm{Br_2}+2\mathrm{OH^-}\longrightarrow\mathrm{Br^-}+\mathrm{BrO^-}+\mathrm{H_2O}}$$

L’hypobromite peut ensuite se dismuter, réaction favorisée cinétiquement par le chauffage.

$$3\mathrm{BrO^-}\longrightarrow 2\mathrm{Br^-}+\mathrm{BrO_3^-}$$

Le bilan à l’équilibre en milieu basique s’obtient en additionnant les deux étapes avec leurs coefficients.

$$\boxed{3\mathrm{Br_2}+6\mathrm{OH^-}\longrightarrow 5\mathrm{Br^-}+\mathrm{BrO_3^-}+3\mathrm{H_2O}}$$

## II.B — Précipitation

### Q14

#### Solution

**II.B.1.** Les ions argent(I) et bromure précipitent dans un rapport stœchiométrique de un pour un.

$$\boxed{\mathrm{Ag^+(aq)}+\mathrm{Br^-(aq)}\longrightarrow\mathrm{AgBr(s)}}$$

### Q15

#### Solution

**II.B.2.** La quantité d’argent apportée, avec $M(\mathrm{AgNO_3})\simeq169{,}87\ \mathrm{g\,mol^{-1}}$, vaut

$$n_0(\mathrm{Ag^+})=\frac{m(\mathrm{AgNO_3})}{M(\mathrm{AgNO_3})}$$

$$n_0(\mathrm{Ag^+})\simeq0{,}400\ \mathrm{mol}$$

Le bromure est en excès. Le faible produit de solubilité de $\mathrm{AgBr}$ rend négligeable la quantité d’argent qui reste dissoute devant l’excès de bromure. Avec un volume final assimilé à $0{,}100\ \mathrm L$,

$$c(\mathrm{Br^-})\simeq\frac{n_0(\mathrm{Br^-})-n_0(\mathrm{Ag^+})}{V}$$

$$\boxed{c(\mathrm{Br^-})\simeq1{,}00\ \mathrm{mol\,L^{-1}}}$$

La teneur massique $c(\mathrm{Br^-})M(\mathrm{Br})$ est d’environ **$80\ \mathrm{g\,L^{-1}}$ de bromure**.

### Q16

#### Solution

**II.B.3.** Cette précipitation sert au **dosage argentométrique des ions bromure**, par une solution étalon d’argent(I) dont on repère l’équivalence, par exemple par potentiométrie.

### Q17

#### Solution

**II.B.4.** À $298\ \mathrm K$, $K_s(\mathrm{AgBr})$ est environ 300 fois plus petit que $K_s(\mathrm{AgCl})$. Aux concentrations initiales égales, le bromure d’argent précipite en premier. On associe au premier saut l’équivalence du bromure et au second l’équivalence cumulée des deux halogénures.

$$V_{E1}=\frac{c_{\mathrm{Br^-}}V_0}{c_{\mathrm{Ag^+}}}$$

$$\boxed{V_{E1}=0{,}0300\ \mathrm{mL}}$$

$$V_{E2}=\frac{(c_{\mathrm{Br^-}}+c_{\mathrm{Cl^-}})V_0}{c_{\mathrm{Ag^+}}}$$

$$\boxed{V_{E2}=0{,}0600\ \mathrm{mL}}$$

Les valeurs mesurées annoncées sont de l’ordre de cent fois ces volumes. Avec les concentrations initiales centimolaires du sujet, des volumes théoriques de $3{,}00$ et $6{,}00\ \mathrm{mL}$ correspondraient à un titrant à $0{,}0100\ \mathrm{mol\,L^{-1}}$.

### Q18

#### Solution

**II.B.5.** En présence d’acide chlorhydrique, le premier volume diminue de $0{,}45\ \mathrm{mL}$, soit environ **13 %**, largement au-delà de la répétabilité de 3 ‰ annoncée. Le second augmente de $0{,}02\ \mathrm{mL}$, soit environ **3,3 ‰**, un écart de l’ordre de cette répétabilité. L’acidification rapproche les volumes mesurés des valeurs $3{,}00$ et $6{,}00\ \mathrm{mL}$ de l’hypothèse centimolaire pour le titrant. Avec le titrant indiqué, l’écart d’ordre de grandeur demeure.

### Q19

#### Solution

**II.B.6.** L’acide chlorhydrique apporte du chlorure. Pour un même volume de prise, cet apport augmente le besoin total en argent(I) et laisse inchangée la quantité de bromure à titrer. Lorsque les deux précipités coexistent, leurs produits de solubilité imposent

$$\frac{a(\mathrm{Br^-})}{a(\mathrm{Cl^-})}=\frac{K_s(\mathrm{AgBr})}{K_s(\mathrm{AgCl})}$$

Davantage de chlorure permet donc à $\mathrm{AgCl}$ d’apparaître alors qu’il reste davantage de bromure en solution. Ce recouvrement peut déplacer le premier saut repéré par potentiométrie. **Une modification du repérage du premier saut est compatible avec la quasi-constance du second volume.** La quantité d’acide et les courbes de titrage seraient nécessaires pour chiffrer l’effet.

### Q20

#### Solution

**II.B.7.** La quantité de bromure apportée est conservée lors de la dilution. Le volume de solution testé est la somme des volumes de la prise d’essai et de l’eau ajoutée. Avec $c_0$ la concentration initiale et $V_0$ le volume de la prise d’essai, la concentration massique au seuil retenu est

$$\gamma_{\min}=\frac{c_0 V_0 M(\mathrm{Br})}{V_0+V_{\mathrm{eau}}}$$

$$\boxed{\gamma_{\min}\simeq1{,}2\times10^{-2}\ \mathrm{g\,L^{-1}}}$$

### Q21

#### Solution

**II.B.8.** On mesure la différence de potentiel entre **une électrode indicatrice d’argent et une électrode de référence à potentiel constant**, par exemple Ag/AgCl à double jonction et pont externe de nitrate de potassium. Le potentiel indicateur dépend de l’activité de l’argent(I) libre selon

$$E_{\mathrm{Ag}}=E^\circ_{\mathrm{Ag^+/Ag}}+b\log_{10}a(\mathrm{Ag^+})$$

Cette activité varie fortement au voisinage des équivalences. Le pont externe au nitrate évite l’apport d’ions chlorure par la référence.

## III — Le brome à l’état condensé

## III.A — Corps pur

### Q22

#### Solution

**III.A.1.** À l’anode, les ions chlorure de la saumure sont oxydés.

$$\boxed{2\mathrm{Cl^-}\longrightarrow\mathrm{Cl_2(g)}+2\mathrm e^-}$$

À la cathode, l’eau est réduite.

$$\boxed{2\mathrm{H_2O}+2\mathrm e^-\longrightarrow\mathrm{H_2(g)}+2\mathrm{OH^-}}$$

### Q23

#### Solution

**III.A.2.** Les produits gazeux sont indiqués au-dessus de leur électrode. Les sorties liquides s’identifient en suivant les flèches depuis chaque alimentation.

| Case de la figure 1 | À inscrire |
| --- | --- |
| Gaz au-dessus de l’anode, à gauche | **Dichlore $\mathrm{Cl_2}$** |
| Gaz au-dessus de la cathode, à droite | **Dihydrogène $\mathrm{H_2}$** |
| Sortie liquide en bas à gauche, côté anode | **Saumure appauvrie en chlorure de sodium** |
| Sortie liquide à droite, vers le haut, côté cathode | **Solution d’hydroxyde de sodium plus concentrée** |

### Q24

#### Solution

**III.A.3.** Les ions **$\mathrm{Na^+}$ migrent du compartiment anodique vers le compartiment cathodique** à travers la membrane. Cette migration compense la consommation de $\mathrm{Cl^-}$ à l’anode et la production de $\mathrm{OH^-}$ à la cathode, tout en assurant le courant ionique. La membrane retient les anions dans leurs compartiments. Elle limite ainsi le contact du dichlore avec les hydroxydes et la formation d’hypochlorite.

### Q25

#### Solution

**III.A.4.** Le dichlore est l’oxydant et le bromure le réducteur. Le potentiel standard du couple $\mathrm{Cl_2/Cl^-}$, voisin de $1{,}36\ \mathrm V$, est supérieur à celui du couple $\mathrm{Br_2/Br^-}$.

$$\boxed{\mathrm{Cl_2}+2\mathrm{Br^-}\longrightarrow2\mathrm{Cl^-}+\mathrm{Br_2}}$$

### Q26

#### Solution

**III.A.5.** Pour une pression partielle de dioxygène de $1\ \mathrm{bar}$, le potentiel du couple $\mathrm{O_2/H_2O}$ à $298\ \mathrm K$ varie avec le pH selon

$$E_{\mathrm{O_2/H_2O}}\simeq(1{,}23-0{,}05916\,\mathrm{pH})\ \mathrm V$$

Dans une saumure voisine de la neutralité, il vaut environ $0{,}82\ \mathrm V$ à pH 7, contre $1{,}11\ \mathrm V$ pour le couple $\mathrm{Br_2/Br^-}$ de Q8. **Le dioxygène est alors trop peu oxydant pour produire du dibrome en quantité appréciable.** À la convention de tracé de Q8, il faudrait un pH inférieur à environ 2 sous $1\ \mathrm{bar}$ de dioxygène pour inverser cette comparaison. La lenteur de la réduction du dioxygène en l’absence de catalyse constitue aussi un obstacle cinétique.

Le potentiel du couple $\mathrm{Cl_2/Cl^-}$ étant encore plus élevé dans les conditions usuelles, cette comparaison est aussi défavorable à la production de dichlore par le dioxygène dans la saumure.

## III.B — Cristal de bromure d’argent

### Q27

#### Solution

**III.B.1.** Dans la maille cubique conventionnelle de type NaCl, les **ions bromure occupent les sommets et les centres des faces** du cube. Les **ions argent(I) occupent les centres des arêtes et le centre du cube**, soit les sites octaédriques du réseau cubique à faces centrées des bromures. Les deux coupes ci-dessous représentent la maille. Dans chaque coupe, les trois positions dans chaque direction sont espacées de $a/2$.

```text
Faces du bas et du haut        Plan à mi-hauteur
Br⁻   Ag⁺   Br⁻                Ag⁺   Br⁻   Ag⁺
Ag⁺   Br⁻   Ag⁺                Br⁻   Ag⁺   Br⁻
Br⁻   Ag⁺   Br⁻                Ag⁺   Br⁻   Ag⁺
```

### Q28

#### Solution

**III.B.2.** Autour d’un ion, les plus proches voisins de charge opposée se trouvent à la distance $a/2$, dans les deux sens de chacun des trois axes du cube. **La coordinence est $6:6$.** Pour la population, un sommet appartient à huit mailles, une face à deux et une arête à quatre.

$$N_{\mathrm{Br^-}}=8\times\frac18+6\times\frac12$$

$$N_{\mathrm{Ag^+}}=12\times\frac14+1$$

**La maille contient quatre ions de chaque type, soit quatre motifs $\mathrm{AgBr}$.**

### Q29

#### Solution

**III.B.3.** La masse d’une maille est $4M(\mathrm{AgBr})/N_A$ et son volume vaut $a^3$. Le paramètre de maille se déduit de la masse volumique.

$$a=\left(\frac{4M(\mathrm{AgBr})}{N_A\rho(\mathrm{AgBr})}\right)^{1/3}$$

Avec $M(\mathrm{AgBr})\simeq187{,}77\ \mathrm{g\,mol^{-1}}$, $N_A\simeq6{,}022\times10^{23}\ \mathrm{mol^{-1}}$ et $\rho=6{,}473\ \mathrm{g\,cm^{-3}}$, on trouve

$$\boxed{a\simeq5{,}78\times10^{-8}\ \mathrm{cm}}$$

**Le paramètre de maille vaut donc environ $5{,}78\ \text{Å}$.**

### Q30

#### Solution

**III.B.4.** Dans le modèle des sphères dures, on prend $r_+\le r_-$ et le contact entre ions voisins de signes opposés impose

$$a/2=r_++r_-$$

La distance minimale entre deux anions est $a/\sqrt{2}$. L’absence de recouvrement impose

$$a/\sqrt{2}\geq 2r_-$$

$$\boxed{\frac{r_+}{r_-}\geq\sqrt{2}-1}$$

Le seuil géométrique est donc d’environ $0{,}414$. La règle empirique des rapports de rayons associe à la coordinence octaédrique l’intervalle de $0{,}414$ à $0{,}732$. La borne supérieure $\sqrt{3}-1$ correspond au seuil géométrique de la coordinence huit dans un site cubique.

### Q31

#### Solution

**III.B.5.** Avec les rayons de l’annexe,

$$\frac{r_+}{r_-}=\frac{1{,}55}{1{,}95}$$

$$\boxed{\frac{r_+}{r_-}\simeq0{,}795}$$

Ce rapport satisfait la borne minimale d’insertion octaédrique et dépasse la borne empirique usuelle de coordinence six. De plus, le contact supposé entre les deux ions donnerait $a=2(r_++r_-)$, soit $7{,}00\ \text{Å}$, contre $5{,}78\ \text{Å}$ obtenu par la masse volumique. **Le paramètre de maille mesuré montre la limite du modèle des sphères dures appliqué aux rayons tabulés.**

### Q32

#### Solution

**III.B.6.** Il s’agit d’un **défaut de Frenkel cationique**. Un ion argent quitte un site octaédrique du réseau, y laisse une lacune et devient interstitiel dans un site tétraédrique. Par exemple, dans la maille de Q27, le déplacement en coordonnées fractionnaires est

$$\underbrace{\left(\tfrac12,\tfrac12,\tfrac12\right)}_{\text{site octaédrique}}\xrightarrow{\ \mathrm{Ag^+}\ }\underbrace{\left(\tfrac14,\tfrac14,\tfrac14\right)}_{\text{site tétraédrique}}$$

Un ion argent reste présent pour chaque ion bromure. La paire conserve donc la stœchiométrie et la neutralité du cristal.

### Q33

#### Solution

**III.B.7.** **L’enthalpie de formation du défaut est positive.** Sa formation absorbe de la chaleur à pression constante.

### Q34

#### Solution

**III.B.8.** À température $T$, la relation de formation est

$$\boxed{\Delta_fG^\circ=\Delta_fH^\circ-T\Delta_fS^\circ}$$

Pour $n_D$ paires, on note $h=\Delta_fH^\circ$ l’enthalpie de formation **par paire**. L’enthalpie libre du cristal dépend de l’entropie de configuration totale $S_{\mathrm{conf}}(n_D)$ donnée dans le sujet.

$$G(n_D)-G(0)=n_D h-T S_{\mathrm{conf}}(n_D)$$

### Q35

#### Solution

**III.B.9.** Le rapport des poids de Boltzmann d’un état avec une paire et d’un état de référence sans paire, à configurations spécifiées, est $\exp[-h/(kT)]$. Si l’on modélise provisoirement $N$ positions indépendantes, avec un état intact et un état défectueux chacune, on obtient

$$n_D^{\mathrm{ind}}=\frac{N}{1+\exp[h/(kT)]}$$

$$\boxed{n_D^{\mathrm{ind}}\simeq N\exp[-h/(kT)]}$$

Cette dernière approximation vaut pour des défauts rares dans ce modèle à deux états. Le dénombrement des lacunes et des interstitiels séparément conduit à la loi de Q37.

### Q36

#### Solution

**III.B.10.** À température et pression fixées, **l’équilibre minimise $G$** par rapport au nombre de défauts. Dans l’approximation continue, pour un minimum intérieur,

$$\boxed{\left(\frac{\partial G}{\partial n_D}\right)_{T,P}=0}$$

La dérivée seconde est positive au minimum obtenu avec l’expression de l’entropie du sujet.

### Q37

#### Solution

**III.B.11.** La dérivée de l’entropie de configuration fournie vaut

$$\frac{\mathrm dS_{\mathrm{conf}}}{\mathrm dn_D}=2k\ln\!\left(\frac{N-n_D}{n_D}\right)$$

En annulant la dérivée de $G(n_D)$, on trouve

$$h=2kT\ln\!\left(\frac{N-n_D}{n_D}\right)$$

$$\frac{n_D}{N-n_D}=\exp\!\left(-\frac{h}{2kT}\right)$$

Si $n_D\ll N$, on en déduit

$$\boxed{n_D\simeq N\exp\!\left(-\frac{\Delta_fH^\circ}{2kT}\right)}$$

### Q38

#### Solution

**III.B.12.** L’exposant correct de la constante de Boltzmann en unités SI est $-23$. Pour exploiter l’enthalpie donnée en électronvolts par paire, on prend $k\simeq8{,}617\times10^{-5}\ \mathrm{eV\,K^{-1}}$ et $T=298{,}15\ \mathrm K$.

$$\frac{n_D}{N}\simeq\exp\!\left(-\frac{h}{2kT}\right)$$

$$\boxed{\frac{n_D}{N}\simeq7{,}2\times10^{-11}}$$

Cela représente environ **une paire pour $1{,}4\times10^{10}$ sites cationiques** selon le modèle statistique du sujet.

### Q39

#### Solution

**III.B.13.** C’est le principe de la **photographie argentique**. La lumière crée des porteurs de charge. Des électrons réduisent des ions argent(I) et forment des agrégats d’argent métallique.

$$\mathrm{Ag^+}+\mathrm e^-\longrightarrow\mathrm{Ag^0}$$

Ces germes constituent l’image latente du grain. Le développement amplifie la réduction en argent métallique dans les grains exposés.

## IV — En chimie organique

## IV.A — Réactions de bromation

## Bromation des alcanes

### Q40

#### Solution

**IV.A.1.** La monobromation photochimique du 2-méthylpropane remplace un hydrogène par un brome et libère du bromure d’hydrogène.

$$\mathrm{(CH_3)_3CH}+\mathrm{Br_2}\xrightarrow{h\nu}\mathrm{(CH_3)_3CBr}+\mathrm{HBr}$$

$$\mathrm{(CH_3)_3CH}+\mathrm{Br_2}\xrightarrow{h\nu}\mathrm{(CH_3)_2CH{-}CH_2Br}+\mathrm{HBr}$$

Les produits monobromés possibles sont le **2-bromo-2-méthylpropane** et le **1-bromo-2-méthylpropane**, respectivement.

### Q41

#### Solution

**IV.A.2.** L’amorçage est l’homolyse de la liaison Br–Br.

$$\mathrm{Br_2}\xrightarrow{h\nu}2\mathrm{Br}^{\bullet}$$

En propagation, le radical brome arrache un atome d’hydrogène. Selon la liaison C–H rompue, le radical formé est $\mathrm{(CH_3)_3C}^{\bullet}$ ou $\mathrm{(CH_3)_2CH{-}CH_2}^{\bullet}$.

$$\mathrm{R{-}H}+\mathrm{Br}^{\bullet}\longrightarrow\mathrm R^{\bullet}+\mathrm{HBr}$$

$$\mathrm R^{\bullet}+\mathrm{Br_2}\longrightarrow\mathrm{R{-}Br}+\mathrm{Br}^{\bullet}$$

L’arrachement d’hydrogène forme la liaison H–Br avec un électron du radical et un de la liaison C–H. L’autre électron de cette liaison reste sur le carbone. L’attaque du dibrome par le radical carboné régénère le radical brome. La chaîne se termine par recombinaison de deux radicaux.

$$2\mathrm{Br}^{\bullet}\longrightarrow\mathrm{Br_2}$$

$$\mathrm R^{\bullet}+\mathrm{Br}^{\bullet}\longrightarrow\mathrm{R{-}Br}$$

$$2\mathrm R^{\bullet}\longrightarrow\mathrm{R{-}R}$$

### Q42

#### Solution

**IV.A.3.** La lumière amorce la chaîne par photodissociation du dibrome. Si $D_{\mathrm m}$ désigne l’énergie molaire de dissociation de la liaison Br–Br et $c$ la vitesse de la lumière, un photon absorbé doit satisfaire

$$\frac{hc}{\lambda}\geq\frac{D_{\mathrm m}}{N_A}$$

$$\boxed{\lambda\leq\frac{N_Ahc}{D_{\mathrm m}}}$$

La longueur d’onde doit aussi permettre l’absorption par le dibrome.

### Q43

#### Solution

**IV.A.4.** Le produit majoritaire est le **2-bromo-2-méthylpropane**. Son précurseur est le radical tert-butyle, stabilisé par hyperconjugaison avec les trois groupes méthyle. L’arrachement de l’hydrogène tertiaire a une barrière plus faible que celui d’un hydrogène primaire. L’étape d’arrachement étant endothermique, son état de transition ressemble au radical qu’elle forme, d’après le postulat de Hammond.

### Q44

#### Solution

**IV.A.5.** En interprétant 1700 comme la réactivité usuelle **par hydrogène**, on compte un hydrogène tertiaire et neuf hydrogènes primaires équivalents. Les vitesses de formation des produits sont proportionnelles au produit de la multiplicité par la constante par site.

$$f_{\mathrm{tert}}=\frac{1700}{1700+9}$$

$$f_{\mathrm{prim}}=\frac{9}{1700+9}$$

**On obtient ainsi $99{,}47\,\%$ de dérivé tertiaire et $0{,}53\,\%$ de dérivé primaire.** Une lecture littérale par atome de carbone compte un carbone tertiaire et trois carbones primaires. Avec un rapport de 1700 déjà défini par carbone, les fractions seraient $1700/1703$ et $3/1703$, soit **$99{,}82\,\%$ et $0{,}18\,\%$**.

### Q45

#### Solution

**IV.A.6.** À température commune et en supposant les facteurs préexponentiels d’Arrhenius égaux pour l’arrachement d’un hydrogène, on déduit l’écart de barrières de la sélectivité par hydrogène.

$$E_{a,\mathrm{prim}}-E_{a,\mathrm{tert}}=RT\ln\!\left(\frac{k_{\mathrm{tert}}}{k_{\mathrm{prim}}}\right)$$

Avec $T=423{,}15\ \mathrm K$ et un rapport de 1700 par hydrogène,

$$\boxed{E_{a,\mathrm{prim}}-E_{a,\mathrm{tert}}\simeq26{,}2\ \mathrm{kJ\,mol^{-1}}}$$

L’état de transition d’arrachement tertiaire est le plus bas. Si le rapport de 1700 était donné par carbone, le rapport par hydrogène serait $3\times1700$ et l’écart par liaison C–H serait d’environ **$30{,}0\ \mathrm{kJ\,mol^{-1}}$**.

### Q46

#### Solution

**IV.A.7.** À $423{,}15\ \mathrm K$ et sous la même hypothèse sur les facteurs préexponentiels, l’écart de barrières entre arrachements primaire et secondaire vaut

$$E_{a,\mathrm{prim}}-E_{a,\mathrm{sec}}=RT\ln 80$$

$$\boxed{E_{a,\mathrm{prim}}-E_{a,\mathrm{sec}}\simeq15{,}4\ \mathrm{kJ\,mol^{-1}}}$$

En prenant la référence primaire comme comparable pour les deux alcanes et le rapport 1700 par hydrogène, le rapport tertiaire/secondaire est d’environ 21 et l’écart de barrières correspondant d’environ **$10{,}8\ \mathrm{kJ\,mol^{-1}}$**. Le postulat de Hammond relie l’ordre des barrières à la stabilisation des radicaux **tertiaire, puis secondaire, puis primaire**. Les données mesurent une sélectivité cinétique. Un écart d’enthalpie entre radicaux se déterminerait avec des enthalpies de dissociation C–H.

## Bromation des alcènes

### Q47

#### Solution

**IV.A.8.** Le dibrome s’additionne sur la double liaison du pent-1-ène.

$$\mathrm{CH_2{=}CH{-}CH_2{-}CH_2{-}CH_3}+\mathrm{Br_2}\longrightarrow\mathrm{BrCH_2{-}CHBr{-}CH_2{-}CH_2{-}CH_3}$$

Le produit est le **1,2-dibromopentane**, obtenu en mélange racémique en milieu achiral, puisque seul le carbone 2 est stéréogène.

### Q48

#### Solution

**IV.A.9.** Les électrons $\pi$ polarisent le dibrome et forment une liaison avec le brome électrophile pendant que la liaison Br–Br se rompt vers le bromure. Dans la même étape, un doublet du brome électrophile forme la seconde liaison C–Br du pont. On obtient un **ion bromonium cyclique** et un ion bromure. En notant Pr le groupe propyle linéaire, le pont a la structure suivante.

```text
       Br⁺
      /   \
    CH₂ ─ CH–Pr
```

Le bromure attaque par la face opposée au pont et ouvre le cycle. Le doublet du nucléophile forme la nouvelle liaison C–Br et celui de la liaison rompue revient au brome du pont. Les deux bromes s’ajoutent donc **en anti**.

### Q49

#### Solution

**IV.A.10.** Le $(Z)$-but-2-ène donne le **2,3-dibromobutane** par addition anti. En projection de Fischer, chaîne carbonée verticale, les deux bromes se retrouvent sur des côtés opposés. Une face conduit au $(2R,3R)$ et l’autre au $(2S,3S)$.

```text
    CH₃               CH₃
     |                 |
Br — C — H        H — C — Br
     |                 |
 H — C — Br      Br — C — H
     |                 |
    CH₃               CH₃
   (2R,3R)           (2S,3S)
```

L’ouverture anti est **stéréospécifique**. Les deux énantiomères se forment en quantités égales en milieu achiral.

### Q50

#### Solution

**IV.A.11.** L’eau ouvre l’ion bromonium et la déprotonation donne la bromhydrine. Le bilan en solution aqueuse est

$$\mathrm{(CH_3)_2C{=}CH_2}+\mathrm{Br_2}+2\mathrm{H_2O}\longrightarrow\mathrm{BrCH_2{-}C(OH)(CH_3)_2}+\mathrm{H_3O^+}+\mathrm{Br^-}$$

Le produit organique est le **1-bromo-2-méthylpropan-2-ol**.

### Q51

#### Solution

**IV.A.12.** Dans le bromonium dissymétrique, le carbone 2, lié à deux méthyles, stabilise mieux le caractère carbocationique et porte davantage de charge positive partielle. L’eau attaque ce carbone par la face opposée au pont, rompant la liaison du pont avec le carbone 2. Après déprotonation de l’oxonium, **le groupe hydroxyle est en position 2 et le brome reste en position 1**.

## IV.B — Réactions des dérivés bromés

### Q52

#### Solution

**IV.B.1.** Le brome est plus électronégatif que le carbone. La liaison est polarisée $\mathrm{C}^{\delta+}{-}\mathrm{Br}^{\delta-}$ et **le carbone porteur du brome est électrophile**.

### Q53

#### Solution

**IV.B.2.** On insère du magnésium dans la liaison carbone–brome en solvant éthéré anhydre pour former un **organomagnésien mixte**, ou réactif de Grignard.

$$\mathrm{R{-}Br}+\mathrm{Mg}\longrightarrow\mathrm{R{-}MgBr}$$

La liaison est polarisée $\mathrm{C}^{\delta-}{-}\mathrm{Mg}^{\delta+}$. Le carbone devient nucléophile.

### Q54

#### Solution

**IV.B.3.** On prépare le bromure d’isopropylmagnésium à partir du 2-bromopropane. On le fait réagir avec le bromobenzène, partenaire électrophile, par **couplage de Kumada catalysé par un complexe de nickel**. En notant Ph le phényle et iPr l’isopropyle, le bilan est

$$\mathrm{Ph{-}Br}+\mathrm{iPr{-}MgBr}\xrightarrow{\text{cat. Ni}}\mathrm{Ph{-}iPr}+\mathrm{MgBr_2}$$

Le produit est le **cumène, ou isopropylbenzène**.

### Q55

#### Solution

**IV.B.4.** Le cycle formel emploie un nickel(0) à ligands neutres $L$. L’addition oxydante du bromobenzène transforme le nickel(0) en nickel(II).

$$L_n\mathrm{Ni}^{0}+\mathrm{Ph{-}Br}\longrightarrow L_n\mathrm{Ni}^{\mathrm{II}}(\mathrm{Ph})(\mathrm{Br})$$

La transmétallation transfère l’isopropyle du magnésium au nickel.

$$L_n\mathrm{Ni}^{\mathrm{II}}(\mathrm{Ph})(\mathrm{Br})+\mathrm{iPrMgBr}\longrightarrow L_n\mathrm{Ni}^{\mathrm{II}}(\mathrm{Ph})(\mathrm{iPr})+\mathrm{MgBr_2}$$

L’élimination réductrice unit les groupes phényle et isopropyle en position cis et régénère le nickel(0).

$$L_n\mathrm{Ni}^{\mathrm{II}}(\mathrm{Ph})(\mathrm{iPr})\longrightarrow L_n\mathrm{Ni}^{0}+\mathrm{Ph{-}iPr}$$

### Q56

#### Solution

**IV.B.5.** Le prix Nobel de chimie 2010 a récompensé **Richard F. Heck, Ei-ichi Negishi et Akira Suzuki** pour les couplages croisés catalysés par le palladium en synthèse organique. Dans le couplage de Suzuki–Miyaura, l’acide boronique est le partenaire qui transfère son groupe organique lors de la transmétallation.

### Q57

#### Solution

**IV.B.6.** Le **tosylate**, noté $\mathrm{OTs}$ dans un ester, part sous forme d’anion $p\text{-}\mathrm{CH_3{-}C_6H_4{-}SO_3^-}$. Le **triflate**, noté $\mathrm{OTf}$ dans un ester, part sous forme d’anion $\mathrm{CF_3{-}SO_3^-}$.

Dans les deux esters, le carbone est lié à l’oxygène du motif $\mathrm{R{-}O{-}S(=O)_2{-}R'}$, avec $R'$ égal au para-tolyle ou à $\mathrm{CF_3}$.

Ces sulfonates sont les bases faibles d’acides forts. Leur charge est délocalisée sur les trois oxygènes. Le groupe $\mathrm{CF_3}$ exerce un effet inductif attracteur qui stabilise encore davantage le triflate. **La stabilité des anions formés favorise le départ du groupe.**

## Bilan

Les couples redox expliquent la dismutation du dibrome en milieu basique, et le faible produit de solubilité du bromure d’argent fonde le dosage argentométrique. La masse volumique fixe le paramètre de la maille NaCl, tandis que l’entropie de configuration détermine la faible population de paires de Frenkel. En chimie organique, l’abstraction radicalaire gouverne la régiosélectivité des alcanes, l’ouverture du bromonium impose l’addition anti sur les alcènes et la transmétallation permet le couplage carbone–carbone.
