# Agro-Véto Licence — Chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

## Aborder le sujet

Les parties sont indépendantes. Pour les équilibres, posez le bilan de matière avant les approximations. Pour les réactions organiques, marquez le carbone de l’aldéhyde et celui du méthylène du cétoester : vous pourrez les suivre jusqu’au furane.

## Partie A — Du zinc au chlorure de zinc

### A1 — Configuration du zinc

> [!INDICATION]
> Relier la période au plus grand nombre quantique principal et la colonne au remplissage des sous-couches d et s.

#### Solution

Les 30 électrons se répartissent selon $[\mathrm{Ar}]\,3d^{10}4s^2$. Le nombre quantique principal maximal vaut 4, d’où la **quatrième période**. Le bloc $d$ présente ici dix électrons $3d$ et deux électrons $4s$, ce qui situe Zn dans le **groupe 12**. Les deux électrons externes $4s$ constituent les électrons de valence mobilisables, la sous-couche $3d$ étant complète.

### A2 — État d’oxydation

> [!INDICATION]
> Quelles orbitales perdent leurs électrons lors du passage de Zn à son ion usuel ?

#### Solution

Le départ des deux électrons $4s$ donne $\mathrm{Zn^{2+}}$ de configuration $[\mathrm{Ar}]\,3d^{10}$. Une ionisation supplémentaire entamerait cette sous-couche remplie. Cela explique l’état d’oxydation courant **+II**.

### A3 — Chlorure de zinc

> [!INDICATION]
> Compter les domaines électroniques autour de l’atome central dans la molécule isolée.

#### Solution

La structure de Lewis est $\mathrm{Cl{-}Zn{-}Cl}$, avec **trois doublets libres sur chaque chlore**. Deux liaisons et aucun doublet libre de valence sur Zn conduisent à la géométrie VSEPR $AX_2$, **linéaire**, d’angle $180°$.

### A4 — Chaleur de réaction

> [!INDICATION]
> Pour chaque enthalpie de formation, faire apparaître le coefficient stœchiométrique.

#### Solution

La loi de Hess donne $\Delta_r H^\circ=(-415{,}1+0)-(0+2\times(-92{,}3))=\mathbf{-230{,}5}\ \mathrm{kJ\,mol^{-1}}$. La réaction est **exothermique**.

### A5 — Entropie de réaction

> [!INDICATION]
> Compter les moles gazeuses de part et d’autre.

#### Solution

$\Delta_r S^\circ=(111{,}5+130{,}7)-(41{,}6+2\times186{,}9)=\mathbf{-173{,}2}\ \mathrm{J\,K^{-1}\,mol^{-1}}$. Deux moles gazeuses de HCl sont consommées pour une mole de gaz formée. La réduction des possibilités de répartition du gaz explique le signe négatif.

### A6 — Équilibre à 298 K

> [!INDICATION]
> Employer les mêmes unités d’énergie dans l’exponentielle.

#### Solution

$\Delta_r G^\circ=\Delta_r H^\circ-T\Delta_r S^\circ=-230{,}5+298\times0{,}1732=-178{,}9\ \mathrm{kJ\,mol^{-1}}$. Puis $K^\circ=\exp[-\Delta_rG^\circ/(RT)]\simeq2{,}4\times10^{31}$. À cette température, l’équilibre est très fortement favorable aux produits. Pour des réactifs initialement seuls, $Q_r<K^\circ$ et l’évolution directe est spontanée.

### A7 — Influence de la température

> [!INDICATION]
> Étudier le signe de la dérivée par rapport à la température absolue.

#### Solution

La relation de Van ’t Hoff est $\mathrm d\ln K^\circ/\mathrm dT=\Delta_rH^\circ/(RT^2)$. Le dénominateur est positif et l’enthalpie de réaction est négative. **La constante diminue lorsque la température augmente** dans le domaine où la réaction reste exothermique.

### A8 — Puissance thermique

> [!INDICATION]
> Relier le débit molaire de HCl au débit d’avancement avec le coefficient 2.

#### Solution

À 298 K, le débit molaire donné par le gaz parfait vaut $P\dot V/(RT)=10^5\times0{,}010/(8{,}31\times298)=0{,}404\ \mathrm{mol\,s^{-1}}$. La consommation totale de HCl donne $\dot\xi=0{,}202\ \mathrm{mol\,s^{-1}}$. À pression constante, en l’absence de travail autre que celui de pression et de variation thermique sensible, la puissance de réaction vaut $\dot\xi\Delta_rH^\circ=-46{,}5\ \mathrm{kW}$. La régulation doit donc **évacuer environ 46 kJ par seconde**.

## Partie B — Équilibre en solution

### B1 — Tableau d’avancement

> [!INDICATION]
> La solution acide apporte déjà des ions chlorure.

#### Solution

Une dissociation consomme une unité de complexe et produit un ion zinc et deux chlorures. Dans l’ordre $\mathrm{ZnCl_2(aq),Zn^{2+},Cl^-}$, la ligne initiale est $(c,0,c_{\rm HCl})$ et la ligne finale est **$(c-x_{\rm eq},x_{\rm eq},c_{\rm HCl}+2x_{\rm eq})$**. Les trois grandeurs sont des concentrations.

### B2 — Équation d’équilibre

> [!INDICATION]
> La donnée $\beta_2$ correspond à la formation du complexe.

#### Solution

Pour $\mathrm{Zn^{2+}+2Cl^-\rightleftharpoons ZnCl_2(aq)}$, les activités assimilées aux concentrations rapportées à $c^\circ=1\ \mathrm{mol\,L^{-1}}$ donnent
$$\beta_2=\frac{(c-x_{\rm eq})(c^\circ)^2}{x_{\rm eq}(c_{\rm HCl}+2x_{\rm eq})^2}.$$

### B3 — Composition de A

> [!INDICATION]
> Lire $x$ sur le palier puis employer $\beta_2$ pour estimer la faible quantité de complexe.

#### Solution

La concentration apportée est $c=1{,}36/(136{,}4\times0{,}100)\simeq0{,}10\ \mathrm{mol\,L^{-1}}$. À $\log c_{\rm HCl}=-1$, la figure donne $\log x\simeq-1$. Ainsi $[\mathrm{Zn^{2+}}]\simeq0{,}10$ et $[\mathrm{Cl^-}]\simeq0{,}30$ en mol par litre. La relation de formation donne alors $[\mathrm{ZnCl_2}]\simeq10^{-0{,}6}\times0{,}10\times0{,}30^2\simeq2{,}3\times10^{-3}\ \mathrm{mol\,L^{-1}}$. Le bilan affiné donne environ **0,098**, **0,30** et **0,0022** $\mathrm{mol\,L^{-1}}$, respectivement.

### B4 — Concentration de l’acide commercial

> [!INDICATION]
> Partir d’un litre de solution et convertir sa masse en masse de soluté.

#### Solution

Un litre de solution pèse $1{,}19\times1000=1190\ \mathrm g$ et contient $0{,}37\times1190=440\ \mathrm g$ de HCl. Sa concentration est donc $440/36{,}5\simeq\mathbf{12}\ \mathrm{mol\,L^{-1}}$.

### B5 — Composition de B

> [!INDICATION]
> Chercher l’ordonnée de la courbe au voisinage de l’abscisse 1,08.

#### Solution

À $\log c_{\rm HCl}\simeq1{,}08$, on lit $\log x\simeq-2{,}6$, soit $[\mathrm{Zn^{2+}}]\simeq2{,}5\times10^{-3}\ \mathrm{mol\,L^{-1}}$ (environ $2{,}7\times10^{-3}$ avec B2). Le bilan donne $[\mathrm{ZnCl_2}]\simeq0{,}097$ et $[\mathrm{Cl^-}]=c_{\rm HCl}+2x\simeq12\ \mathrm{mol\,L^{-1}}$.

### B6 — Forme prédominante

> [!INDICATION]
> Comparer les concentrations des deux espèces qui portent Zn.

#### Solution

Dans A, **l’ion libre** $\mathrm{Zn^{2+}}$ représente environ 98 % du zinc. Dans B, **le complexe** $\mathrm{ZnCl_2(aq)}$ en représente environ 97 %. La concentration en chlorure intervient au carré dans le rapport complexe/ion libre.

## Partie C — Titrage du zinc par l’EDTA

### C1 — Choix de la verrerie

> [!INDICATION]
> Identifier le seul volume dont dépend le calcul de la masse dosée.

#### Solution

Prélever les 5 mL de $S_0$ avec la **pipette jaugée C** de 5 mL, car l’aliquote détermine directement le résultat. Pour le tampon et l’éthanol, une **éprouvette graduée F** convient à la mesure approximative des 5 mL. La **pipette Pasteur B** permet de déposer les quelques gouttes d’indicateur.

### C2 — Effet tampon

> [!INDICATION]
> Examiner séparément une dilution modérée et de petits ajouts d’acide ou de base.

#### Solution

Une solution contenant un acide faible et sa base conjuguée en concentrations voisines maintient un pH presque constant à la dilution modérée et lors de petits ajouts d’acide ou de base forte. Sa capacité est limitée par les quantités disponibles des deux espèces.

### C3 — pH du tampon

> [!INDICATION]
> Calculer séparément les moles de sel pesé et d’acide introduit.

#### Solution

On apporte $n(\mathrm{CH_3COOH})=0{,}0100\times1{,}0=0{,}0100\ \mathrm{mol}$ et $n(\mathrm{CH_3COO^-})=1{,}30/82{,}0=0{,}0159\ \mathrm{mol}$. Les deux espèces occupent le même volume final. Ainsi $\mathrm{pH}=4{,}8+\log(0{,}0159/0{,}0100)\simeq\mathbf{5{,}0}$.

### C4 — Limite de précipitation

> [!INDICATION]
> Au premier cristal, le produit ionique atteint $K_s$.

#### Solution

La saturation vérifie $[\mathrm{Zn^{2+}}][\mathrm{OH^-}]^2=10^{-15{,}7}$ pour des concentrations en mol par litre. Avec $[\mathrm{Zn^{2+}}]=10^{-2}$, $[\mathrm{OH^-}]=10^{-6{,}85}$ et le **pH seuil vaut 7,15**. Au pH 5,0 du tampon, l’hydroxyde reste en dessous de la saturation et le zinc demeure disponible pour le titrage.

### C5 — Prédominance de l’EDTA

> [!INDICATION]
> Chaque frontière entre deux formes consécutives se situe au pH égal à leur $pK_a$.

#### Solution

La lecture de gauche à droite suit l’augmentation du pH.
$$\mathrm{H_4Y}\quad\big|_{2{,}0}\quad\mathrm{H_3Y^-}\quad\big|_{2{,}7}\quad\mathrm{H_2Y^{2-}}\quad\big|_{6{,}2}\quad\mathrm{HY^{3-}}\quad\big|_{10{,}3}\quad\mathrm{Y^{4-}}$$
À chaque frontière les deux espèces voisines ont même concentration. À pH 5, la forme libre prédominante est $\mathrm{H_2Y^{2-}}$.

### C6 — Bilan du titrage

> [!INDICATION]
> Partir de la forme de l’EDTA apportée par le sel.

#### Solution

La coordination de l’EDTA déprotoné à un ion zinc libère les deux protons du ligand initial. Le bilan en solution est $\mathrm{Zn^{2+}+H_2Y^{2-}\rightleftharpoons [ZnY]^{2-}+2H^+}$.

### C7 — Rôle de l’éthanoate

> [!INDICATION]
> Où vont les protons produits à mesure que le titrant est ajouté ?

#### Solution

Sans tampon, les protons produits font **diminuer le pH**. L’éthanoate les consomme suivant $\mathrm{CH_3COO^-+H^+\rightleftharpoons CH_3COOH}$, ce qui limite l’acidification.

### C8 — Réaction globale et constante

> [!INDICATION]
> Additionner les deux dernières dissociations de l’EDTA, la complexation de Zn et deux protonations de l’éthanoate.

#### Solution

En notant $\mathrm{Ac^-}$ l’éthanoate, le bilan est
$$\mathrm{Zn^{2+}+H_2Y^{2-}+2Ac^-\rightleftharpoons[ZnY]^{2-}+2HAc}.$$
Les constantes se multiplient, soit $K^\circ=\beta K_{a3}K_{a4}/K_a(\mathrm{HAc})^2=10^{16{,}7-6{,}2-10{,}3+9{,}6}=10^{9{,}8}$. La réaction est suffisamment déplacée vers les produits pour servir de support au titrage.

### C9 — Virage de la dithizone

> [!INDICATION]
> Comparer la couleur de l’indicateur libre à celle de son complexe avec Zn.

#### Solution

En présence de zinc en excès, la dithizone est complexée sous forme $\mathrm{ZnDz_2}$ **rouge**. À l’équivalence, l’EDTA capte aussi le zinc de l’indicateur pour former le complexe incolore $\mathrm{[ZnY]^{2-}}$, plus stable. L’indicateur libéré sous forme HDz rend la solution **verte**.

### C10 — Masse prélevée

> [!INDICATION]
> Remonter de la quantité à l’équivalence à la totalité de la fiole.

#### Solution

Le rapport stœchiométrique est 1 pour 1. Les 5 mL prélevés contiennent $0{,}010\times0{,}0129=1{,}29\times10^{-4}\ \mathrm{mol}$ de zinc. La fiole de 100 mL en contient vingt fois plus. La masse de sel introduite est $m=20\times1{,}29\times10^{-4}\times136{,}4\simeq\mathbf{0{,}35}\ \mathrm g$.

## Partie D — Absorption du zinc par les plantes

### D1 — Loi intégrée

> [!INDICATION]
> La concentration en masse est proportionnelle à la concentration molaire par un facteur constant.

#### Solution

Si $c_m=M[A]$, la loi d’ordre un $\mathrm d[A]/\mathrm dt=-k[A]$ entraîne $\mathrm dc_m/\mathrm dt=-kc_m$. Intégrer de 0 à $t$ donne $\ln(c_m/c_{m,0})=-kt$, d’où **$c_m(t)=c_{m,0}e^{-kt}$**.

### D2 — Demi-réaction

> [!INDICATION]
> Remplacer la concentration par la moitié de sa valeur initiale.

#### Solution

Pour $c_m=c_{m,0}/2$, on a $e^{-kt_{1/2}}=1/2$. Ainsi **$t_{1/2}=\ln 2/k$**.

### D3 — Trois quarts de réaction

> [!INDICATION]
> Quelle fraction du réactif reste-t-il ?

#### Solution

Après consommation des trois quarts, $c_m=c_{m,0}/4$. On obtient $e^{-kt_{3/4}}=1/4$, soit **$t_{3/4}=\ln 4/k$**.

### D4 — Rapport des temps

> [!INDICATION]
> Écrire 4 comme le carré de 2.

#### Solution

$t_{3/4}/t_{1/2}=\ln4/\ln2=\mathbf{2}$. Il faut deux demi-vies pour qu’il reste un quart du réactif.

### D5 — Confrontation aux mesures

> [!INDICATION]
> Relever les dates où il reste 3,00 puis 1,50 mg par litre.

#### Solution

À partir de $6{,}00\ \mathrm{mg\,L^{-1}}$, la moitié est atteinte à 3 jours et le quart à 6 jours. Le rapport $6/3=2$ concorde avec l’ordre un. De même, 4,76 à un jour devient 2,38 à quatre jours, puis 1,19 à sept jours. La demi-vie reste égale à trois jours.

### D6 — Constante de vitesse

> [!INDICATION]
> L’unité de $k$ se déduit de l’unité de la demi-vie.

#### Solution

$k=\ln 2/(3{,}00\ \mathrm j)=\mathbf{0{,}231}\ \mathrm{j^{-1}}$, soit $2{,}67\times10^{-6}\ \mathrm{s^{-1}}$.

## Partie E — Réaction de Garcia Gonzalez

### E1 — Anomères du glucose

> [!INDICATION]
> Repérer l’orientation relative de l’hydroxyle en C1 et du groupe hydroxyméthyle en C5.

#### Solution

Dans la projection de Haworth du D-glucose, le groupe $\mathrm{CH_2OH}$ en C5 est au-dessus du cycle. **α** a l’hydroxyle de C1 en dessous, **β** au-dessus. Tous les autres centres gardent leur configuration. Ce sont deux **diastéréoisomères**, épimères en C1, appelés anomères. En C1, l’ordre CIP est oxygène du cycle > oxygène de OH > C2 > H, car le premier oxygène est lié à un carbone, le second à un hydrogène. On retrouve les configurations indiquées dans le sujet, α (1S) et β (1R).

![Les deux anomères du D-glucopyranose ; le carbone anomérique se trouve à droite du cycle.](figures/anomeres.svg)

### E2 — Fonctions entourées

> [!INDICATION]
> Associer chaque cercle à sa position sur la forme fermée ou ouverte.

#### Solution

Dans **A**, le carbone lié à la fois au OH et à l’oxygène du cycle appartient à un **hémiacétal cyclique**. Dans **C**, le OH entouré est un **alcool secondaire** et le groupe terminal $\mathrm{-CHO}$ est un **aldéhyde**.

### E3 — Ouverture de l’hémiacétal

> [!INDICATION]
> Identifier l’oxygène qui doit devenir l’alcool en C5 et celui qui doit former le carbonyle en C1.

#### Solution

Le doublet de l’oxygène du cycle capte un proton de $\mathrm{H_3O^+}$, ce qui donne un oxonium et de l’eau. Le doublet du OH en C1 forme la liaison $\pi$ C1=O tandis que les électrons de la liaison C1–O du cycle reviennent sur l’oxygène protoné. Le cycle s’ouvre, avec un OH neutre en C5 et un aldéhyde protoné $\mathrm{-CH{=}OH^+}$ en C1. L’eau déprotone ce dernier en $\mathrm{-CHO}$ et régénère l’acide.

### E4 — Produit d’addition D

> [!INDICATION]
> Conserver les deux carbonyles du cétoester et convertir le carbonyle du glucose en alcool.

#### Solution

Le carbone central du cétoester se lie au carbone de l’aldéhyde. D a pour enchaînement $\mathrm{CH_3CO{-}CH(CO_2Et){-}CH(OH){-}[CH(OH)]_4{-}CH_2OH}$. Le OH immédiatement après $\mathrm{CH(CO_2Et)}$ provient de l’ancien aldéhyde.

![Formule topologique du produit D, sans indication stéréochimique.](figures/produit-d.svg)

### E5 — Proton le plus acide de B

> [!INDICATION]
> Comparer la délocalisation de la charge des bases conjuguées possibles.

#### Solution

Les deux H du $\mathrm{-CH_2-}$ **entre la cétone et l’ester** sont les plus acides. Leur départ laisse un énolate dont la charge peut se répartir entre le carbone central et l’oxygène de chacun des deux carbonyles.

### E6 — Formation de la liaison carbone–carbone

> [!INDICATION]
> Suivre le doublet issu de la liaison C–H du méthylène actif.

#### Solution

Une base $\mathrm{B^-}$ arrache un H du méthylène central. Les électrons de C–H fournissent l’énolate $\mathrm{CH_3CO{-}CH^-{-}CO_2Et}$, en résonance avec les deux formes oxyanioniques. Le doublet du carbone central attaque le carbone de $\mathrm{R{-}CHO}$, avec $\mathrm{R=[CH(OH)]_4CH_2OH}$. Les électrons de C=O vont sur O. L’alcoolate $\mathrm{CH_3CO{-}CH(CO_2Et){-}CH(O^-){-}R}$ prélève un proton à $\mathrm{BH}$ et donne D en régénérant la base.

### E7 — Formation de l’alcène E

> [!INDICATION]
> Identifier les deux groupes qui disparaissent entre D et E.

#### Solution

La perte du OH porté par l’ancien carbone aldéhydique et d’un H du carbone voisin donne un alcène conjugué aux carbonyles. Cette **crotonisation** est la déshydratation du produit de cétolisation.

### E8 — Activation par le zinc

> [!INDICATION]
> Identifier le donneur et l’accepteur de doublet.

#### Solution

L’oxygène du carbonyle donne un doublet au zinc, acide de Lewis. Cette coordination accentue la polarisation C=O et augmente **le caractère électrophile du carbone**. Un nucléophile l’attaque alors plus facilement.

### E9 — Cyclisation et aromatisation

> [!INDICATION]
> Numéroter les quatre carbones successifs de la cétone à l’alcool le plus proche de l’alcène.

#### Solution

Écrivons le segment de E sous la forme $\mathrm{CH_3{-}C_a(=O){-}C_b(CO_2Et){=}C_cH{-}C_dH(OH){-}R}$. Après protonation de la cétone, le doublet de l’alcool en $C_d$ attaque $C_a$ et les électrons $\pi$ du carbonyle vont sur son oxygène. La déprotonation donne un hémicétal à cinq chaînons, $\mathrm{O{-}C_a{-}C_b{=}C_c{-}C_d}$, avec un OH sur $C_a$. Ce OH protoné part sous forme d’eau. Le cation en $C_a$ est allylique : le déplacement de $\pi(C_b{=}C_c)$ vers $C_a{-}C_b$ place la charge sur $C_c$. L’eau arrache H en $C_d$, dont la liaison C–H fournit $C_c{=}C_d$. Les deux doubles liaisons $C_a{=}C_b$ et $C_c{=}C_d$ et un doublet de l’oxygène constituent le sextet aromatique du **furane F**. Le catalyseur acide est régénéré.

### E10 — Épimérisation

> [!INDICATION]
> Quel alcool peut perdre de l’eau en formant un carbocation conjugué au furane ?

#### Solution

Après activation du OH en C1 (formalisée par sa protonation), l’eau part. Le **carbocation en C1 est plan** et sa charge est délocalisée dans le système $\pi$ adjacent du furane. L’eau peut revenir sur chacune des deux faces. Une déprotonation donne Fa ou Fb, épimères en C1. Les autres centres alcooliques ne jouxtent pas le cycle. Leur ionisation ne bénéficie pas de cette stabilisation par conjugaison.

## Sources

[Sujet officiel de chimie Licence 2023](https://concours-agro-veto.fr/sites/default/files/media/2025-10/b_sp_c23_chimie.pdf) · [Rapport du jury](https://concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_chimie_2023_pub.pdf)
