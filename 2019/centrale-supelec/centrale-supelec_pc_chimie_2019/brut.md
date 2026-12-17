# Centrale-Supélec PC — Chimie 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 4 h, calculatrices autorisées. Les Q1 à Q17 étudient la fabrication d'une électrode d'or nanoporeuse et son utilisation pour doser la vitamine C. Les Q18 à Q42 portent sur la synthèse du Siméprévir, puis sur l'origine de la réactivité du 3-sulfolène. Plusieurs tracés et formules topologiques ne figurent pas dans l'extraction : les résultats qui dépendent de leur lecture sont distingués des résultats calculables.

## Partie I — Détection électrochimique du virus de l'hépatite C

## I.A — Fabrication d'une électrode d'or nanoporeuse

### Q1
#### Solution

Les indices donnent des proportions **atomiques** : il faut quatre moles d'aluminium pour une mole d'or. Pour une masse totale $m$ :

$$m_{\rm Al}=m\,\frac{4M_{\rm Al}}{4M_{\rm Al}+M_{\rm Au}}.$$

Avec les masses molaires du document réponse, il faut **3,54 g d'aluminium et 6,46 g d'or**.

### Q2
#### Solution

La limite de fusion complète est **le liquidus à la composition globale de l'alliage**. Il faut atteindre cette température, et en pratique la dépasser légèrement. L'abscisse à utiliser est $x_{\rm Au}=0{,}200$ sur une échelle molaire, ou $w_{\rm Au}=0{,}646$ sur une échelle massique. L'ordonnée $T_L$ n'est pas lisible dans l'extraction de la figure 1.

### Q3
#### Solution

Pour la branche du diagramme Al–Au correspondant à une cristallisation primaire de $\mathrm{Al_2Au}$ suivie de l'eutectique $\mathrm{Al}/\mathrm{Al_2Au}$, la courbe $T(t)$ est la suivante :

| Portion de la courbe | Phases présentes |
|---|---|
| Descente jusqu'à $T_L$ | Liquide homogène |
| Rupture de pente à $T_L$, puis descente ralentie | Liquide et $\mathrm{Al_2Au(s)}$ ; le liquide s'enrichit en Al |
| Palier à $T_E$ | Liquide, $\mathrm{Al_2Au(s)}$ et $\mathrm{Al(s)}$ ; solidification du liquide eutectique |
| Reprise de la descente jusqu'à 500 °C | $\mathrm{Al_2Au(s)}$ et $\mathrm{Al(s)}$ |

Le palier correspond à un équilibre invariant à pression imposée. **$T_L$ se lit sur le liquidus et $T_E$ sur l'horizontale eutectique** ; les températures et le détail de la simplification du diagramme ne sont pas récupérables sur la figure 1 transmise.

### Q4
#### Solution

Pour la ligne de conjugaison **Al pur – composé défini $\mathrm{Al_2Au}$** à 500 °C, dans l'approximation de solides non miscibles de Q3, tout l'or est dans le composé défini. Il en résulte :

| Phase | Fraction molaire d'atomes Au dans la phase | Fraction massique d'or dans la phase | Quantité de phase | Masse de phase |
|---|---:|---:|---:|---:|
| Al | 0 | 0 | $0{,}0656$ mol | $1{,}77$ g |
| $\mathrm{Al_2Au}$ | $1/3$ | $M_{\rm Au}/(2M_{\rm Al}+M_{\rm Au})=0{,}785$ | $0{,}0328$ mol | $8{,}23$ g |

En effet, $n(\mathrm{Al_2Au})=n_{\rm Au}$ et $n(\mathrm{Al\ libre})=n_{\rm Al}-2n_{\rm Au}$. En comptant les moles de formules, les proportions Al libre/composé sont **$2/3$ et $1/3$** ; en masse, **17,7 % et 82,3 %**. Les fractions atomiques et massiques d'aluminium *dans* les phases sont les compléments à un des deux premières colonnes numériques. Ces valeurs supposent les extrémités de conjugaison indiquées ; elles ne se déduisent pas de la seule formule globale $\mathrm{Al_{80}Au_{20}}$.

### Q5
#### Solution

- **Aluminium** : sous la frontière Al(III)/Al se trouve $\mathrm{Al(s)}$. Au-dessus, de gauche à droite, placer $\mathrm{Al^{3+}(aq)}$, $\mathrm{Al(OH)_3(s)}$, puis $\mathrm{Al(OH)_4^-(aq)}$. Les deux séparations entre espèces Al(III) sont verticales.
- **Or** : sous la droite $E=1{,}45-0{,}06\,\mathrm{pH}$ se trouve $\mathrm{Au(s)}$ ; au-dessus, $\mathrm{Au(OH)_3(s)}$.
- **Eau**, pour des pressions gazeuses standard : $\mathrm{H_2}$ sous la droite $E=-0{,}06\,\mathrm{pH}$, $\mathrm{O_2}$ au-dessus de $E=1{,}23-0{,}06\,\mathrm{pH}$ et $\mathrm{H_2O}$ entre les deux. Les potentiels sont en volts par rapport à l'ENH.

### Q6
#### Solution

En milieu acide, la frontière $\mathrm{Al^{3+}/Al}$ est sous celle de $\mathrm{H^+/H_2}$, tandis que la frontière de l'or se situe au-dessus. L'acide dissout la couche superficielle d'hydroxyde ou d'oxyde d'aluminium, puis oxyde sélectivement l'aluminium métallique :

$$2\,\mathrm{Al}+6\,\mathrm{H^+}\longrightarrow 2\,\mathrm{Al^{3+}}+3\,\mathrm{H_2}.$$

**Le gaz est le dihydrogène ; l'or reste métallique.**

### Q7
#### Solution

La masse volumique vaut environ $1{,}22\ \mathrm{kg\,L^{-1}}$. La concentration analytique est donc :

$$c=\frac{0{,}20\,\rho}{M_{\rm NaOH}}\simeq 6{,}1\ \mathrm{mol\,L^{-1}}.$$

À 25 °C, l'approximation idéale donnerait $\mathrm{pH}=14+\log(c/c^\circ)\simeq14{,}8$. **Cette valeur n'est pas une évaluation fiable du pH thermodynamique** : à une telle concentration, on ne peut pas assimiler activité et concentration réduite. Une mesure potentiométrique est envisageable avec une électrode adaptée aux bases concentrées et un étalonnage approprié ; une électrode de verre ordinaire est notamment sujette à l'erreur alcaline en présence de sodium.

### Q8
#### Solution

La soude dissout l'hydroxyde amphotère :

$$\mathrm{Al(OH)_3}+\mathrm{OH^-}\longrightarrow\mathrm{Al(OH)_4^-}.$$

L'aluminium est ensuite oxydé en tétrahydroxoaluminate, tandis que l'eau est réduite :

$$2\,\mathrm{Al}+2\,\mathrm{OH^-}+6\,\mathrm{H_2O}\longrightarrow 2\,\mathrm{Al(OH)_4^-}+3\,\mathrm{H_2}.$$

**L'or n'est pas attaqué ; le dégagement gazeux est encore du dihydrogène.**

### Q9
#### Solution

L'élimination sélective de l'aluminium laisse un **réseau d'or poreux**. À encombrement égal, sa surface accessible à l'électrolyte et aux thiols est bien supérieure à celle de l'or massif. On dispose ainsi de davantage de sites fonctionnalisables et potentiellement d'un courant analytique plus élevé.

### Q10
#### Solution

L'acide chlorhydrique n'est pas un oxydant approprié pour l'argent : $E^\circ_{\rm Ag^+/Ag}=0{,}80\ \mathrm V$ est supérieur à $E^\circ_{\rm H^+/H_2}$. De plus, les chlorures peuvent former une couche de $\mathrm{AgCl}$ peu soluble. Dans l'acide nitrique, **le nitrate en milieu acide** est oxydant. Pour le couple fourni :

$$3\,\mathrm{Ag}+\mathrm{NO_3^-}+4\,\mathrm{H^+}\longrightarrow 3\,\mathrm{Ag^+}+\mathrm{NO}+2\,\mathrm{H_2O}.$$

La différence des potentiels standard vaut $0{,}96-0{,}80=0{,}16\ \mathrm V$ en faveur de cette réaction.

## I.B — Étude du principe de la détection électrochimique

### Q11
#### Solution

On suit la figure 2 et le tableau de données : **$\mathrm{AscH_2}$ est l'acide ascorbique**, malgré l'interversion dans la phrase de Q11. Son énediol peut céder deux protons et deux électrons pour donner le motif dicarbonylé de l'acide déshydroascorbique :

$$\mathrm{Asc}+2\,\mathrm{H^+}+2\,e^-\rightleftharpoons\mathrm{AscH_2}.$$

Le couple est **$\mathrm{Asc}/\mathrm{AscH_2}$**, oxydant/réducteur.

### Q12
#### Solution

L'acide ascorbique réduit des espèces oxydantes en s'oxydant lui-même en acide déshydroascorbique. **Il protège ainsi de l'oxydation d'autres constituants de l'aliment.**

## I.B.1 — Tracé de la courbe courant-potentiel complète

### Q13
#### Solution

```text
Potentiostat                        Cellule contenant l'électrolyte
borne travail      ──────────────── Au nanoporeux fonctionnalisé
borne référence    ──────────────── AgCl/Ag, KCl saturé
borne auxiliaire   ──────────────── acier inoxydable
```

Le potentiostat impose $U=E_{\rm travail}-E_{\rm ref}$ et mesure le courant circulant entre **travail et auxiliaire**. Le courant de référence est négligeable. Les trois électrodes sont en contact ionique avec le même électrolyte contenant l'acide ascorbique ; le bullage de $\mathrm{N_2}$ élimine le dioxygène dissous.

### Q14
#### Solution

Les $2{,}50$ mmol de protons apportés par HCl réagissent quantitativement avec $2{,}50$ des $5{,}0$ mmol de $\mathrm{HPO_4^{2-}}$ :

$$\mathrm{HPO_4^{2-}}+\mathrm{H_3O^+}\longrightarrow\mathrm{H_2PO_4^-}+\mathrm{H_2O}.$$

Dans 50,0 mL, les concentrations principales sont :

| Espèce | $\mathrm{H_2PO_4^-}$ | $\mathrm{HPO_4^{2-}}$ | $\mathrm{Na^+}$ | $\mathrm{Cl^-}$ |
|---|---:|---:|---:|---:|
| Concentration ($\mathrm{mol\,L^{-1}}$) | 0,050 | 0,050 | 0,30 | 0,15 |

Les formes phosphoriques extrêmes sont négligeables. Le tampon est équimolaire, donc **$\mathrm{pH}\simeq\mathrm pK_{A2}=7{,}2$** dans le modèle du sujet. Comme $4{,}1<7{,}2<11{,}8$, l'acide ascorbique ajouté en petite quantité est essentiellement **$\mathrm{AscH^-}$**.

### Q15
#### Solution

| Repère | Processus dominant sur l'électrode de travail |
|---|---|
| (a) | Courant cathodique : dégagement de $\mathrm{H_2}$, formellement $2\,\mathrm{H^+}+2e^-\to\mathrm{H_2}$. La solution est désaérée. |
| (b) | Montée du courant anodique d'oxydation de l'ascorbate : $\mathrm{AscH^-}\to\mathrm{Asc}+\mathrm{H^+}+2e^-$. |
| (c) | Courant limite de cette oxydation : l'apport de l'ascorbate à l'électrode limite la vitesse. |
| (d) | Nouvelle montée anodique, par oxydation de l'eau : $2\,\mathrm{H_2O}\to\mathrm{O_2}+4\,\mathrm{H^+}+4e^-$. Ce courant s'ajoute à celui de l'ascorbate. |

### Q16
#### Solution

À pH 7,2, sous la convention des pressions standard, les potentiels d'équilibre valent $-0{,}43$ V pour $\mathrm{H^+/H_2}$ et $+0{,}80$ V pour $\mathrm{O_2/H_2O}$ par rapport à l'ENH. Sur l'axe de la figure 3, on **retranche 0,20 V** : les valeurs d'équilibre sont $-0{,}63$ V et $+0{,}60$ V. Pour les surtensions signées :

$$\boxed{\eta_c=U_{\rm seuil,c}+0{,}63\ \mathrm V}$$

$$\boxed{\eta_a=U_{\rm seuil,a}-0{,}60\ \mathrm V}$$

Le premier seuil se lit au départ du mur cathodique, le second au décollage du courant au-dessus du palier d'ascorbate. On attend $\eta_c<0$ et $\eta_a>0$ ; **les abscisses des seuils ne sont pas fournies par les seules lettres de la figure extraite**.

## I.B.2 — Détermination de la masse d'acide ascorbique contenue dans un comprimé

### Q17
#### Solution

Après $i$ ajouts, la concentration analytique, dilution comprise, est :

$$C_i=20\,\frac{i}{50+i}\ \mathrm{mmol\,L^{-1}}.$$

Pour $i$ de 1 à 6, on obtient respectivement **0,392 ; 0,769 ; 1,132 ; 1,481 ; 1,818 ; 2,143** en $\mathrm{mmol\,L^{-1}}$. À un même potentiel de la vague analytique, avant l'oxydation de l'eau, on étalonne le courant de la figure 4 : $I=I_0+sC$. La figure 5 donne alors $C_x=(I_x-I_0)/s$. Pour un prélèvement représentatif de 40 mg :

$$m_{\rm comprimé}=M C_x V\,\frac{m_{\rm comprimé,total}}{m_{\rm prélèvement}}.$$

Avec $V=50$ mL, cela donne **$401{,}5$ mg de vitamine C par comprimé pour chaque $\mathrm{mmol\,L^{-1}}$ de $C_x$**. L'étiquette de 500 mg correspond donc à **$C_x\simeq1{,}25\ \mathrm{mmol\,L^{-1}}$**, entre les étalons 3 et 4. C'est la valeur à comparer à l'interpolation expérimentale. Les tracés de courant manquant dans l'extraction, **l'accord expérimental ne peut pas être vérifié numériquement**.

## Partie II — Synthèse d'un antiviral utilisé dans le traitement de l'hépatite C

## II.A — Synthèse du Siméprévir à partir du synthon 4

### Q18
#### Solution

À chaque centre stéréogène, on classe les quatre ligands selon Cahn–Ingold–Prelog (CIP). Ligand 4 vers l'arrière, le parcours $1\to2\to3$ donne $R$ dans le sens horaire et $S$ dans le sens antihoraire. Il faut ensuite comparer la molécule à son image spéculaire, en tenant compte des symétries. **La formule orientée de 4 manque** : « obtenu sous forme d'un seul stéréoisomère » ne fixe ni ses descripteurs ni, à lui seul, sa chiralité. Un composé méso peut aussi être isolé pur.

### Q19
#### Solution

Il faut comparer les fonctions de 4 et de 5, proposer les réactifs pour chacune des modifications et conserver l'information stéréochimique de 4 aux centres non transformés. Pour toute attaque sur une face ou l'autre, on ne compte deux produits que si les structures obtenues sont distinctes après prise en compte des symétries. **Les deux structures ne sont pas reproduites dans le texte : ni la séquence précise ni le nombre de stéréoisomères de 5 ne sont déterminés.**

### Q20
#### Solution

On coupe la **liaison acyle–azote nouvellement formée** dans 7. Si la partie absente de 6 est portée par l'azote de $-\mathrm{C(O)NR^1R^2}$, l'amine est $\mathrm{HNR^1R^2}$, avec les mêmes substituants et la même stéréochimie que dans 7. Ainsi, pour l'amide du bras alcénylique N-méthylé du Siméprévir, cette coupure redonne $\mathrm{CH_2{=}CH(CH_2)_4NHCH_3}$. **L'identification du bras effectivement introduit à l'étape $6\to7$ exige la formule de 7**, et non la seule indication « EEDQ ».

### Q21
#### Solution

Un mécanisme possible est le suivant :

1. L'acide $\mathrm{RCO_2H}$ protone l'oxygène de l'éthoxy porté par le carbone 2 de l'EEDQ. Le départ de $\mathrm{EtOH}$, assisté par le doublet de l'azote, rétablit l'aromaticité et forme un ion **N-éthoxycarbonylquinolinium**, accompagné de $\mathrm{RCO_2^-}$.
2. Le carboxylate attaque le carbone du carbonyle $\mathrm{N{-}C(O)OEt}$. L'intermédiaire tétraédrique reforme le carbonyle en libérant la quinoléine neutre.

On obtient **$\mathrm{R{-}C(O){-}O{-}C(O){-}OEt}$**. L'EEDQ est un **réactif d'activation de l'acide** : l'amine peut attaquer le carbonyle de $\mathrm{RCO}$ en déplaçant un carbonate, au lieu de devoir déplacer l'hydroxyde d'un acide non activé.

### Q22
#### Solution

L'intérêt synthétique d'une **lactonisation temporaire d'un hydroxy-diacide** est de différencier ses deux carboxyles. L'alcool cyclise avec le carboxyle géométriquement accessible, du même côté du cycle ; ce carboxyle et l'alcool sont engagés dans la lactone bicyclique. Seul le carboxyle resté libre peut être activé par l'EEDQ et amidifié dans $6\to7$. L'ouverture ultérieure de la lactone restitue les fonctions masquées tout en conservant l'amide installé. **On évite une amidification au mauvais site ou aux deux sites.** La localisation de ces groupes sur les atomes numérotés dépend de la figure B manquante.

### Q23
#### Solution

Les quatre opérations du schéma usuel de Mitsunobu sont :

- **a** : addition nucléophile de la phosphine sur l'azodicarboxylate, donnant une bétaïne ;
- **b** : transfert de proton du phénol à la base formée, donnant le phénolate ;
- **c** : attaque de l'alcool au phosphore, substitution avec transfert de proton et formation d'un alkoxyphosphonium ;
- **d** : substitution nucléophile bimoléculaire au carbone de l'alcool activé par le phénolate.

Les opérations sont identifiées par leurs réactifs ; l'ordre des lettres des étapes intermédiaires est celui du schéma usuel, non vérifiable sur la figure 7 extraite.

### Q24
#### Solution

En notant $Z=\mathrm{CO_2R}$ le substituant ester du réactif azoïque, le bilan est :

$$\boxed{\mathbf 9+\mathbf{10}+\mathrm{PPh_3}+Z{-}\mathrm{N{=}N}{-}Z\longrightarrow\mathbf{11}+\mathrm{OPPh_3}+Z{-}\mathrm{NH{-}NH}{-}Z}$$

L'oxygène de l'éther provient du partenaire phénolique, celui de l'alcool se retrouve dans l'oxyde de triphénylphosphine.

### Q25
#### Solution

Le phénolate attaque par l'arrière le carbone portant le groupe oxyphosphonium. La substitution $\mathrm{S_N2}$ produit **une inversion de Walden** à ce centre, sans modification des autres centres. La stéréochimie de 9 impose donc celle de 11.

### Q26
#### Solution

Transformer l'alcool de 9 en **tosylate** par $\mathrm{TsCl}$/pyridine : la liaison carbone–oxygène est conservée. Former le phénolate de 10 avec une base, par exemple $\mathrm{K_2CO_3}$, puis le faire réagir avec le tosylate en solvant aprotique polaire. La **synthèse de Williamson par $\mathrm{S_N2}$** donne l'éther avec une seule inversion au carbone concerné.

### Q27
#### Solution

Il s'agit d'une **métathèse cyclisante d'alcènes**, par exemple catalysée par un carbène de ruthénium. Les deux alcènes terminaux donnent la double liaison du macrocycle et un sous-produit gazeux : **l'éthène $\mathrm{CH_2{=}CH_2}$**.

### Q28
#### Solution

Pour le passage **ester du macrocycle $\to$ acide carboxylique** préalable à l'activation finale, on peut utiliser $\mathrm{LiOH}$ ou $\mathrm{NaOH}$ aqueux dans un mélange eau–THF, à température modérée, puis acidifier. Le mécanisme de saponification est :

1. Addition de $\mathrm{OH^-}$ au carbonyle : formation de $\mathrm{R{-}C(OH)(O^-){-}OR'}$.
2. Reformation du carbonyle avec départ de $\mathrm{R'O^-}$.
3. Déprotonation de l'acide en $\mathrm{RCO_2^-}$ ; l'acidification finale restitue $\mathrm{RCO_2H}$.

Les **amides** seraient également hydrolysables en conditions plus dures. La donation du doublet de l'azote diminue l'électrophilie de leur carbonyle ; le groupe azoté est aussi un moins bon groupe partant qu'un alcoolate. D'où la sélectivité en faveur de l'ester. La figure B serait nécessaire pour identifier son groupe $\mathrm{R'}$ et vérifier l'inventaire structural sur 12.

### Q29
#### Solution

On note 14 $\mathrm{RCO{-}L}$, où $\mathrm L$ est le groupe partant de l'acide activé, et $\mathrm{cPr}$ le cyclopropyle. Le DBU prélève un proton du cyclopropanesulfonamide 15, $\mathrm{cPrSO_2NH_2}$. L'anion $\mathrm{cPrSO_2NH^-}$ attaque le carbone acyle de 14 par l'azote. L'intermédiaire $\mathrm{R{-}C(O^-)(L){-}NH{-}SO_2cPr}$ se referme avec élimination de $\mathrm{L^-}$. Après ajustement de l'état de protonation, le motif final est **$\mathrm{R{-}C(O){-}NH{-}SO_2cPr}$**, un N-acylsulfonamide.

## II.B — Étude de la synthèse du 3-sulfolène, composé 2

### Q30
#### Solution

À $-75$ °C, après 8 h, C représente 96 % des deux produits : **C, la sultine, est le produit cinétique**. En réchauffant, C disparaît au profit de B : **B, le sulfolène, est le produit thermodynamique**. Le premier se forme plus vite, le second est plus stable dans les conditions d'équilibration.

### Q31
#### Solution

**A** correspond à la courbe du réactif initialement présent, qui est consommé. **C** correspond au produit transitoire, qui s'accumule d'abord puis régresse. **B** correspond au produit qui s'accumule et prédomine aux temps longs. Les traits associés aux numéros 1, 2 et 3 ne sont pas visibles sur la figure 10 extraite : la permutation numérique ne peut pas être lue.

## II.B.1 — Étude orbitalaire

### Q32
#### Solution

Le soufre porte deux directions de liaison S–O et un doublet non liant. Le type VSEPR est **$\mathrm{AX_2E}$** : répartition électronique trigonale plane et **molécule coudée**, d'angle O–S–O voisin de $120^\circ$.

### Q33
#### Solution

Chaque O fournit une orbitale $2s$ et trois orbitales $2p$, et S une $3s$ et trois $3p$. **Douze orbitales atomiques donnent douze OM.** Les 18 électrons de valence occupent par paires les OM 1 à 9.

### Q34
#### Solution

L'écart HO(butadiène)–BV($\mathrm{SO_2}$) vaut $-1{,}03-(-9{,}22)=8{,}19$ eV, inférieur à l'écart inverse $0{,}67-(-10{,}10)=10{,}77$ eV. L'interaction privilégiée met en jeu **la BV du dioxyde de soufre, OM 10** :

$$\psi_{10}=0{,}75580\,3p_y(\mathrm S)-0{,}46302\,2p_y(\mathrm O_1)-0{,}46302\,2p_y(\mathrm O_2).$$

Pour la représenter, tracer trois orbitales $p$ perpendiculaires au plan $Oxz$. Sur la face $y>0$, les signes sont **O(−), S(+), O(−)** ; ils sont inversés sur l'autre face. Le coefficient de plus grand module est sur S.

### Q35
#### Solution

Les orbitales de fragments sont **$3p_y(\mathrm S)$** et la **combinaison en phase** des $2p_y$ des deux O, de type $\pi$ liant dans le fragment $\mathrm{O_2}$ allongé. Elles se combinent en opposition de phase entre S et les oxygènes. L'OM 10 est donc **$\pi$ antiliante vis-à-vis des liaisons S–O**, soit $\pi^*$.

### Q36
#### Solution

Sur une même face du diène, les extrémités de sa HO ont des signes opposés. Pour avoir deux recouvrements constructifs, elles doivent rencontrer **deux lobes de signes opposés sur S**. L'axe du $3p_y$ du soufre s'oriente donc suivant la direction joignant les extrémités du diène. Cet axe étant normal au plan de $\mathrm{SO_2}$, **le plan de $\mathrm{SO_2}$ est perpendiculaire au plan du butadiène**. Avec des plans parallèles, les deux contributions se compenseraient par symétrie.

### Q37
#### Solution

L'approche est suprafaciale sur le diène : les deux liaisons C–S se forment sur la même face, sans rotation préalable qui effacerait l'information stéréochimique. Selon la disposition des substituants, les deux attaques de face donnent le même produit, ou deux énantiomères en quantités égales dans un milieu achiral. Cela rend compte du produit unique et du couple 50:50 indiqués figure 12. **L'hypothèse concertée est compatible avec ces résultats, mais ils ne prouvent pas l'unicité de l'étape.**

## II.B.2 — Étude cinétique

### Q38
#### Solution

Le dioxyde de soufre étant en grand excès, $k_{\rm obs}=k_{\rm chel}[\mathrm{SO_2}]_0^\beta$. La pente de la régression de $\ln k_{\rm obs}$ en fonction de $\ln[\mathrm{SO_2}]_0$, avec les valeurs numériques dans les unités du tableau, est **1,87**, soit un ordre expérimental proche de **2**. Pour cet ordre, les quatre quotients $k_{\rm obs}/[\mathrm{SO_2}]_0^2$ valent respectivement $8{,}46$ ; $7{,}77$ ; $6{,}93$ ; $7{,}61$, en $10^{-4}\ \mathrm{L^2\,mol^{-2}\,min^{-1}}$.

$$\boxed{k_{\rm chel}\simeq7{,}7\times10^{-4}\ \mathrm{L^2\,mol^{-2}\,min^{-1}}\quad(261\ \mathrm K)}$$

### Q39
#### Solution

Une étape élémentaire $\mathrm A+\mathrm{SO_2}\to\mathrm B$ imposerait une vitesse proportionnelle à $[\mathrm A][\mathrm{SO_2}]$. L'ordre voisin de 2 en $\mathrm{SO_2}$ **écarte le modèle élémentaire bimoléculaire proposé**. Il n'interdit pas que la formation des deux liaisons soit concertée au sein d'un mécanisme assisté par une autre molécule de $\mathrm{SO_2}$.

### Q40
#### Solution

À 261 K, $k_{\rm cyclo}/k_{\rm chel}\simeq8{,}3$. Pour les mêmes facteurs de concentration dans les deux lois, **la formation initiale de C est plus rapide**. Pour la stabilité, on applique $\Delta_r G^\circ=\Delta_r H^\circ-T\Delta_r S^\circ$, en supposant les données peu variables dans l'intervalle considéré :

| $T$ (K) | $\Delta_r G^\circ_{\rm B}$ ($\mathrm{kJ\,mol^{-1}}$) | $\Delta_r G^\circ_{\rm C}$ ($\mathrm{kJ\,mol^{-1}}$) |
|---:|---:|---:|
| 198 | $-22{,}2$ | $-3{,}6$ |
| 233 | $-15{,}7$ | $+1{,}7$ |
| 261 | $-10{,}6$ | $+5{,}9$ |

**B est thermodynamiquement préféré aux trois températures.** À 261 K, le rapport $K_{\rm B}/K_{\rm C}$ est voisin de $2\times10^3$. L'accumulation transitoire de C, puis sa disparition au profit de B lorsque le temps ou le réchauffement permet l'équilibration, sont cohérentes avec les deux expériences.

## II.B.3 — Le 3-sulfolène, « donneur » de butadiène

### Q41
#### Solution

La formation chélotropique est exothermique et s'accompagne d'une diminution d'entropie ; chauffer favorise la dissociation. Pour l'analogue B du tableau 2, à $T=378{,}15$ K :

$$\Delta_rG^\circ_{\rm formation}\simeq -58{,}6+378{,}15\times0{,}184=+11{,}0\ \mathrm{kJ\,mol^{-1}}.$$

La réaction inverse est donc favorisée dans les conditions standard pour cet analogue. **Par rétroaddition chélotropique, le 3-sulfolène libère du butadiène et $\mathrm{SO_2}$**. Le piégeage du diène par le fumarate entretient sa libération. La valeur de $11{,}0\ \mathrm{kJ\,mol^{-1}}$ n'est pas une mesure sur le 3-sulfolène non substitué.

### Q42
#### Solution

La Diels–Alder forme un cycle à six carbones, en conservant la disposition relative des substituants du diénophile. Le fumarate étant $E$, le produit est le **trans-cyclohex-4-ène-1,2-dicarboxylate de diméthyle**. Pour un même hexagone numéroté avec $\mathrm{C4{=}C5}$, les deux formules orientées sont :

| Stéréoisomère | $\mathrm{CO_2Me}$ en C1 | $\mathrm{CO_2Me}$ en C2 |
|---|---|---|
| Premier | Vers l'avant | Vers l'arrière |
| Second | Vers l'arrière | Vers l'avant |

Ce sont **deux énantiomères**, obtenus en mélange racémique en l'absence de source de chiralité.

## Bilan

La sélectivité de la dissolution de l'aluminium permet de créer la surface active ; le courant d'oxydation de l'ascorbate en fournit une application quantitative, à condition d'étalonner en concentration réelle. En synthèse, le contrôle du site d'amidification et l'inversion de Mitsunobu sont distincts du contrôle de la cyclisation. Enfin, la stéréochimie est compatible avec une addition chélotropique concertée, tandis que la cinétique exclut l'étape bimoléculaire simple.
