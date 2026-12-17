# Centrale-Supélec PC — Chimie 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve de quatre heures, calculatrice autorisée, comporte 40 questions. Elle relie quatre formes de catalyse à leurs manifestations expérimentales : hydrogénation par un complexe de rhodium, synthèse organique en présence de proline, sélectivité et cinétique enzymatiques, isomérisation sur résine acide. La numérotation retenue est celle des **Q1 à Q40** des pages du sujet, et non celle du texte qui s'y superpose dans l'extraction.

## Partie I — Catalyse asymétrique par les métaux de transition

### Q1
#### Solution

Une hydrogénation de double liaison éthylénique consomme une molécule de dihydrogène par liaison réduite. Pour analyser chaque exemple, il faut comparer les fonctions du substrat à celles du produit, puis distinguer :

- la **chimiosélectivité** : une fonction est réduite, une autre est conservée ;
- la **diastéréosélectivité** : des produits diastéréoisomères sont accessibles, l'un est privilégié ;
- l'**énantiosélectivité** : les deux faces d'un substrat prochiral ne réagissent pas à la même vitesse dans un environnement chiral.

La nature du catalyseur, la pression de dihydrogène et la température sont à mettre en regard des liaisons effectivement réduites. L'intérêt en synthèse est de pouvoir conserver une fonction pour une étape ultérieure, éviter une protection ou installer directement la stéréochimie voulue. **Les réactions de la figure 1 ne sont pas visibles : on ne peut leur attribuer individuellement ni conditions, ni produits, ni sélectivités.**

**I.A — Orbitales moléculaires d'un complexe de géométrie plan-carré**

### Q2
#### Solution

Le rhodium a pour numéro atomique 45. L'atome a pour configuration fondamentale $[\mathrm{Kr}]\,4d^8 5s^1$ ; l'ionisation enlève l'électron $5s$. L'hydrure possède deux électrons.

$$\boxed{\mathrm{Rh^+}:[\mathrm{Kr}]\,4d^8}$$

$$\boxed{\mathrm{H^-}:1s^2}$$

### Q3
#### Solution

Le recouvrement avec les orbitales $1s$ des hydrures doit avoir la même symétrie que la combinaison de fragment. En prenant $z$ normal au carré :

| Combinaison des quatre $1s$ | Orbitales du rhodium compatibles |
|---|---|
| $\phi_1$, quatre coefficients de même signe | $5s$ et $4d_{z^2}$, dont la partie équatoriale a le même signe sur les quatre sites |
| $\phi_2,\phi_3$, couple dégénéré | $5p_x,5p_y$ ; la combinaison impaire selon $x$ correspond à $5p_x$, celle impaire selon $y$ à $5p_y$ |
| $\phi_4$, alternance des signes en parcourant le carré | Orbitale $4d$ dont les quatre lobes pointent vers les hydrures : $4d_{x^2-y^2}$ pour des liaisons sur les axes $x,y$ ; $4d_{xy}$ pour des liaisons sur leurs bissectrices |

Il s'agit des interactions **permises par symétrie** ; le mélange avec $4d_{z^2}$ peut être faible ou négligé dans le diagramme simplifié. La disparition des lobes et des positions des hydrures dans l'extrait empêche de départager les conventions graphiques, notamment les indices 2 et 3.

### Q4
#### Solution

- **Liante** : la combinaison de $\phi_1$ et de $5s$ qui donne un recouvrement constructif entre métal et hydrures.
- **Non liante** : $4d_{xz}$, nulle dans le plan des quatre liaisons, ne se couple à aucune combinaison des $1s$ dans ce modèle $\sigma$.
- **Antiliante** : la combinaison en opposition de phase de $\phi_4$ et de l'orbitale $4d$ pointant vers les ligands. Elle présente des nœuds entre métal et ligands et constitue le niveau fortement déstabilisé du bloc $d$.

### Q5
#### Solution

Les quatre liaisons $\sigma$ mobilisent huit électrons. Dans un complexe plan-carré à 16 électrons, huit autres électrons occupent les quatre niveaux inférieurs du bloc $d$ ; le niveau fortement antiliant suivant est vide. **Passer à 18 électrons impose de placer deux électrons sur ce niveau antiliant**, ce qui défavorise la géométrie plan-carré.

**I.A.1 — Extension au complexe de Wilkinson**

### Q6
#### Solution

Le phosphore de $\mathrm{PPh_3}$ porte **trois liaisons simples P–C et un doublet non liant**, sans charge formelle. Le type VSEPR est $\mathrm{AX_3E}$ : la géométrie des liaisons est une **pyramide trigonale**, avec des angles C–P–C de l'ordre de $100$ à $110^\circ$.

### Q7
#### Solution

La **HO** du ligand, principalement le doublet du phosphore, est donneuse par recouvrement axial :

$$n_{\mathrm P}\ (\text{occupée})\longrightarrow \mathrm{Rh}_{\sigma}\ (\text{vacante}).$$

La **BV** de symétrie appropriée reçoit de la densité électronique du métal par recouvrement latéral :

$$4d_{\pi}(\mathrm{Rh})\ (\text{occupée})\longrightarrow \mathrm{BV}(\mathrm{PPh_3})\ (\text{vacante}).$$

Cette seconde interaction est une **rétrodonation $\pi$** relativement à l'axe Rh–P ; l'orbitale acceptrice du ligand a du caractère antiliant P–C.

**I.A.2 — Étude du mécanisme de l'hydrogénation**

### Q8
#### Solution

En sommant les étapes, les espèces rhodiées s'éliminent. Le bilan est :

$$\boxed{\mathrm{R^1R^2C{=}CR^3R^4 + H_2 \longrightarrow R^1R^2CH{-}CHR^3R^4}}$$

Un substituant noté $\mathrm R^i$ peut être un hydrogène.

### Q9
#### Solution

Au sens usuel, on parle de catalyse par le complexe de Wilkinson. Au sens strict du cycle, **$\mathrm{[RhCl(PPh_3)_3]}$ est un précatalyseur** : dans l'éthanol, une phosphine est remplacée par le solvant $S$. C'est la forme $\mathrm{[RhCl(PPh_3)_2(S)]}$, complexe **1**, qui entre dans le cycle et y est régénérée.

### Q10
#### Solution

L'étape 1 est une **addition oxydante** : la liaison H–H est rompue et deux liaisons Rh–H se forment. Les hydrures étant comptés $-1$, le rhodium passe de $+\mathrm I$ à $+\mathrm{III}$. La donation de $\sigma(\mathrm{H_2})$ vers le métal et la rétrodonation de $4d_{yz}$ vers $\sigma^*(\mathrm{H_2})$, pour H–H parallèle à $y$ au-dessus du plan, affaiblissent H–H.

Dans le cycle usuel, après coordination de l'alcène, l'étape 3 est l'**insertion migratoire de l'alcène dans une liaison Rh–H** : l'hydrure et l'alcène coordonnés donnent un ligand alkyle. Une liaison C–H et une liaison Rh–C remplacent la liaison Rh–H et la coordination de la double liaison ; le degré d'oxydation ne change pas. C'est l'élimination réductrice **ultérieure** qui libère l'alcane. Le numéro de la flèche d'insertion n'est pas vérifiable sur la figure 5 extraite.

**I.B — Hydrogénation énantiosélective en présence d'un complexe à ligands chiraux**

### Q11
#### Solution

$\mathrm{HOOC{-}CH(OH){-}CH(OH){-}COOH}$ possède deux centres stéréogènes et deux extrémités identiques. Les formes $(R,R)$ et $(S,S)$ sont énantiomères ; $(R,S)$ et $(S,R)$ désignent la même forme méso, achirale. **Il existe trois stéréoisomères de configuration.**

### Q12
#### Solution

On part de l'acide tartrique de la série stéréochimique souhaitée.

1. Estérifier les deux groupes carboxyle par le méthanol en excès, sous catalyse acide et à reflux. On obtient le **tartrate de diméthyle**.
2. Traiter le diol vicinal par l'acétone en excès, avec un catalyseur acide, en éliminant l'eau ; une variante est le 2,2-diméthoxypropane en milieu anhydre sous catalyse acide.

On obtient le **diester méthylique à acétonide cyclique** : les deux oxygènes du diol sont reliés par $\mathrm{C(CH_3)_2}$ et forment un 1,3-dioxolane. L'excès de réactif et l'élimination d'un coproduit déplacent les équilibres de condensation.

### Q13
#### Solution

1. Réduire les deux esters en $\mathrm{-CH_2OH}$ par $\mathrm{LiAlH_4}$ en éther ou THF anhydre, puis hydrolyser prudemment sans traitement acide prolongé. L'acétonide est conservé.
2. Transformer les deux alcools primaires en tosylates par TsCl en présence de pyridine.
3. Faire agir deux équivalents de $\mathrm{KPPh_2}$ en milieu anhydre. L'anion $\mathrm{PPh_2^-}$ substitue $\mathrm{OTs}$ sur chacun des deux carbones primaires par $\mathrm{S_N2}$.

Les deux bras sont désormais **$\mathrm{-CH_2PPh_2}$** : c'est la DIOP.

### Q14
#### Solution

Voici une projection de Fischer ; **les deux oxygènes notés Oa et Ob sont reliés au même carbone $\mathrm{C(CH_3)_2}$**, ce qui ferme le cycle.

```text
       CH2PPh2
          |
    H — C* — Oa
          |
   Ob — C* — H
          |
       CH2PPh2
```

Dans l'acide tartrique, l'ordre de priorité à chaque centre est O, carbone carboxylique, carbone asymétrique voisin, H : la liste $(\mathrm O,\mathrm O,\mathrm O)$ prime sur $(\mathrm O,\mathrm C,\mathrm H)$. Dans la DIOP, le carbone de $\mathrm{CH_2PPh_2}$ présente la liste $(\mathrm P,\mathrm H,\mathrm H)$ et prime lui aussi sur le centre voisin. À positions conservées, les descripteurs finaux sont donc **$(R,R)$**. Le signe $(-)$ est expérimental.

### Q15
#### Solution

Les fractions molaires vérifient $x_{\rm maj}+x_{\rm min}=1$ et $x_{\rm maj}-x_{\rm min}=0{,}95$. Ainsi :

$$\boxed{x_{\rm maj}=97{,}5\,\% \qquad x_{\rm min}=2{,}5\,\%}$$

Le produit majoritaire de la synthèse visée conduit à la L-Dopa, de série $S$. La valeur absolue de l'excès, prise isolément, ne désigne pas l'énantiomère majoritaire.

## Partie II — Catalyse asymétrique par des acides α-aminés ou organocatalyse asymétrique

**II.A — À propos de la (S)-proline**

### Q16
#### Solution

La loi de Biot est $\alpha=[\alpha]^T_\lambda\,\ell c_m$. Les crochets désignent le **pouvoir rotatoire spécifique**, ici à $25\,^\circ\mathrm C$ et à la raie D du sodium, vers $589\,\mathrm{nm}$. Avec $\ell$ en dm et la concentration massique $c_m$ en $\mathrm{g\,mL^{-1}}$, l'angle est en degrés. Le signe négatif caractérise une substance **lévogyre** ; il n'est pas déductible du descripteur $S$.

### Q17
#### Solution

À pH 7, situé entre les deux $\mathrm pK_a$ (2,0 et 10,6), la fonction carboxylique est déprotonée et l'amine secondaire est protonée. La forme prédominante est le **zwitterion** de cycle $\mathrm{[-NH_2^+-CH(COO^-)-(CH_2)_3-]}$, le dernier $\mathrm{CH_2}$ étant relié à N. Le centre reste de configuration $S$.

**II.B — Étude préliminaire sur le groupe alcool**

### Q18
#### Solution

Le système azo est conjugué aux carbonyles. Une forme mésomère s'écrit :

$$\mathrm{EtO{-}C(=O){-}N{=}N{-}CO_2Et}
\ \longleftrightarrow\
\mathrm{EtO{-}C(O^-){=}N{-}N^+{-}CO_2Et}.$$

Elle fait apparaître un azote déficitaire en électrons ; par symétrie, les deux azotes sont équivalents avant l'attaque. Le doublet de $\mathrm{PPh_3}$ attaque un azote et le doublet $\pi$ de N=N se reporte sur l'autre. Le **zwitterion** obtenu est :

$$\boxed{\mathrm{EtO_2C{-}N(P^+Ph_3){-}N^-{-}CO_2Et}}$$

### Q19
#### Solution

Le zwitterion déprotone l'acide carboxylique, donnant le nucléophile $\mathrm{RCO_2^-}$. L'attaque de l'alcool sur le phosphore électrophile, avec transferts de protons et rupture P–N, conduit à l'**alkoxyphosphonium** $\mathrm{[R^*{-}O{-}PPh_3]^+}$ et au dérivé hydraziné du DEAD.

Le carboxylate attaque **par l'arrière le carbone** de $\mathrm{R^*{-}O{-}PPh_3^+}$ ; simultanément, la liaison C–O initiale se rompt. Cette $\mathrm{S_N2}$ donne l'ester avec **inversion de Walden** et libère $\mathrm{Ph_3P{=}O}$. L'oxygène initial de l'alcool se retrouve dans l'oxyde de phosphine.

**II.C — Synthèse du caryophyllène avec étape énantiosélective en présence de (S)-proline**

### Q20
#### Solution

Notons $A$ le carbone entre les deux carbonyles de **1**. La base en arrache le proton acide ; l'énolate est stabilisé par délocalisation sur les deux carbonyles. Son carbone $A$ attaque le carbone terminal $\beta$ de $\mathrm{CH_2{=}CH{-}CO{-}CH_3}$. Déplacement des électrons $\pi$ jusqu'à l'oxygène, puis protonation et retour à la forme cétonique donnent **2**, avec le bras :

$$\mathrm{A{-}CH_2{-}CH_2{-}C(=O){-}CH_3}.$$

C'est une **addition de Michael**, conjuguée, compatible avec le caractère accepteur de la BV de l'énone en $\beta$.

L'amine secondaire de la proline se condense avec la cétone du bras : carbinolamine, iminium, puis déprotonation du côté méthyle et formation de l'énamine terminale. Le carbone terminal nucléophile attaque l'un des carbonyles du cycle initial. La nouvelle liaison C–C **ferme un cycle à six**. Protonation de l'alcoolate et hydrolyse de l'iminium donnent **3**, une **aldolisation intramoléculaire** : le carbonyle attaqué porte maintenant OH, la cétone du bras est rétablie et l'autre carbonyle initial est conservé. La proline est régénérée.

### Q21
#### Solution

La proline est une petite molécule organique, sans métal, qui accélère la cyclisation par la voie de l'énamine et se retrouve à la fin : c'est un **organocatalyseur**. Sa chiralité rend diastéréoisomères les états de transition conduisant aux deux produits énantiomères ; leurs énergies d'activation peuvent différer. La formation préférentielle d'un énantiomère justifie **« asymétrique »**.

### Q22
#### Solution

- **Séquence 2.** $\mathrm{NaBH_4}$ réduit sélectivement un des deux carbonyles de **3** en alcool secondaire. DEAD/$\mathrm{PPh_3}$ permet d'activer cet alcool en bon groupe partant ; l'élimination correspond à une déshydratation. Le bilan est l'aménagement de ce site en insaturation, en conservant le carbonyle encore visible dans **4** et le OH de jonction. La position précise de la double liaison n'est pas lisible.
- **Séquence 3.** TMSOTf et imidazole protègent le OH libre de **4** en $\mathrm{O{-}SiMe_3}$. Le borane complexé à $\mathrm{SMe_2}$, associé à l'inducteur chiral, réduit le carbonyle restant en alcool avec sélection de face. Le traitement par HF en présence de $\mathrm{NEt_3}$ clive O–Si par attaque du fluorure sur Si. **5 est le diol de stéréochimie adaptée à la fragmentation**.

### Q23
#### Solution

Le monotosylate de **5** a **OTs à la place du H de la liaison O–H de l'alcool secondaire**, autrement dit le groupe $\mathrm{-O{-}SO_2{-}C_6H_4{-}CH_3}$ à la place de son OH ; le OH tertiaire de jonction, plus encombré, reste libre. La tosylation sur l'oxygène conserve la configuration du carbone.

Notons la chaîne réactive $\mathrm{HO{-}C_a{-}C_b{-}C_c{-}OTs}$, avec $C_a$ à la jonction hydroxylée. NaH donne l'alcoolate en dégageant $\mathrm{H_2}$. Dans la **fragmentation de Grob** :

1. un doublet de $\mathrm{O^-}$ forme $\mathrm{C_a{=}O}$ ;
2. le doublet de $\mathrm{C_a{-}C_b}$ forme $\mathrm{C_b{=}C_c}$ ;
3. la liaison $\mathrm{C_c{-}O}$ se rompt vers O et $\mathrm{TsO^-}$ part.

Ces déplacements concertés, permis par l'alignement des orbitales et la disposition anti des liaisons qui se rompent, **ouvrent la jonction et donnent la cétone à cycle à neuf carbones**.

### Q24
#### Solution

Le groupe $\mathrm{-CO_2Me}$ de **6** fournit un bras à un carbone fonctionnel. Pour le convertir en groupe partant, il faut la **réduction complète** de l'ester par le DIBAL, avec assez d'hydrure, puis hydrolyse, et non l'arrêt à l'aldéhyde. TsCl/pyridine transforme $\mathrm{-CH_2OH}$ en $\mathrm{-CH_2OTs}$. Le tert-butanolate de potassium, base forte encombrée, favorise l'élimination si un hydrogène en $\beta$ est disponible :

$$\mathrm{>{}CH{-}CH_2OTs \longrightarrow >C{=}CH_2}.$$

Pour le passage final, il faut repérer sur **7** le carbone correspondant à l'exométhylène du caryophyllène. **Si 7 porte à cet emplacement une cétone sur le squelette déjà constitué, une méthylénation de Wittig** par $\mathrm{Ph_3P{=}CH_2}$ donne $\mathrm{>C{=}CH_2}$ sans hydrogéner la double liaison endocyclique. Il ne faudrait pas ajouter un carbone par Wittig si l'exométhylène est déjà installé. Les traits des structures **6** et **7** manquent : le site de l'élimination et l'identité de la dernière fonction oxygénée ne sont pas établis par la seule lettre O.

## Partie III — Catalyse asymétrique par des enzymes

**III.A — Suivi cinétique de l'hydrolyse d'un amide catalysée par l'acylase**

### Q25
#### Solution

Posons $\mathrm{R=CH_2CH_2SCH_3}$. À pH 7, la méthionine est zwitterionique et l'acide acétique est sous forme acétate. Pour le substrat $S$ :

$$\boxed{\mathrm{CH_3CONH{-}CH(R){-}COO^- + H_2O
\longrightarrow CH_3COO^- + {}^+H_3N{-}CH(R){-}COO^-}}$$

### Q26
#### Solution

L'énantiomère $R$ ne réagit pas : $[R]=C_0$. Pour l'autre série, $[P]+[S]=C_0$. Chaque espèce donne un proton intégré ; $A_R$ mesure **les deux** réactifs non hydrolysés, $A_P$ le produit. Ainsi :

$$\frac{A_P}{A_R+A_P}=\frac{[P]}{2C_0}.$$

En retranchant $[P]$ de $C_0$ :

$$\boxed{[S(t)]=C_0\frac{A_R-A_P}{A_R+A_P}}$$

On applique la formule à chaque spectre puis on détermine $v=-\mathrm d[S]/\mathrm dt$ par la pente locale de la courbe, par exemple par différences centrées aux points intérieurs. On utilise le $C_0$ annoncé, en négligeant la dilution d'environ 1 % par la suspension enzymatique.

### Q27
#### Solution

Avec $[S]$ en $\mathrm{mmol\,L^{-1}}$ et $v$ en $\mathrm{mmol\,L^{-1}\,min^{-1}}$, la régression des douze points sous la forme $1/v=a/[S]+b$ donne $a\simeq13{,}57\,\mathrm{min}$ et $b\simeq0{,}149\,\mathrm{L\,min\,mmol^{-1}}$. D'après le document 2 :

$$\boxed{v_{\max}=1/b\simeq6{,}7\ \mathrm{mmol\,L^{-1}\,min^{-1}}}$$

$$\boxed{K_M=a/b\simeq91\ \mathrm{mmol\,L^{-1}}}$$

La linéarisation surpondère les petites vitesses. Un ajustement direct de $v_{\max}[S]/(K_M+[S])$, à poids égaux sur les vitesses, donne environ **$7{,}8\,\mathrm{mmol\,L^{-1}\,min^{-1}}$ et $0{,}11\,\mathrm{mol\,L^{-1}}$**. Le modèle reproduit la tendance, mais le plateau n'est pas atteint et les vitesses sont issues d'une dérivation : les deux paramètres sont estimés, non mesurés avec grande précision.

**III.B — Dosage d'un exhausteur de goût mettant en œuvre deux enzymes**

### Q28
#### Solution

Le couplage consomme le NADH au fur et à mesure de sa formation et entraîne la désamination. À transformation quantitative, **une mole de L-glutamate donne une mole de formazan**. Après soustraction du signal initial et du témoin :

$$\Delta A=(0{,}216-0{,}102)-(0{,}105-0{,}100)=0{,}109.$$

Avec $\epsilon=1{,}99\times10^4\,\mathrm{L\,mol^{-1}\,cm^{-1}}$, $\ell=1{,}0\,\mathrm{cm}$, le volume final $V_f=3{,}10\,\mathrm{mL}$ et la prise $V_p=0{,}10\,\mathrm{mL}$ :

$$C_{\rm potage}=\frac{\Delta A}{\epsilon\ell}\frac{V_f}{V_p}
\simeq1{,}70\times10^{-4}\ \mathrm{mol\,L^{-1}}.$$

Le litre contient $1{,}00\,\mathrm g$ de poudre. En équivalent glutamate monosodique anhydre, de masse molaire $169{,}1\,\mathrm{g\,mol^{-1}}$, on trouve **$28{,}7\,\mathrm{mg}$ par gramme de poudre**.

Pour une masse corporelle $M$ en kg et une masse de poudre $m_s$ en g par sachet, la DJA **donnée par le sujet** conduit, hors tout autre apport, à :

$$\boxed{N_{\max}=\left\lfloor\frac{120\,M}{28{,}7\,m_s}\right\rfloor}$$

À titre d'estimation, pour un adulte de $70\,\mathrm{kg}$, la limite correspond à **environ $293\,\mathrm g$ de poudre par jour**, à diviser par la masse d'un sachet. Cette dernière n'est pas lisible sur la figure 14. Il s'agit d'un calcul de dose, non d'une recommandation alimentaire.

## Partie IV — Catalyse asymétrique acido-basique

**IV.A — Synthèse de la résine « Amberlyst 15 dry »**

### Q29
#### Solution

La résine est un **catalyseur acide solide**, séparable du milieu réactionnel par filtration et potentiellement réutilisable. On évite la neutralisation d'une charge d'acide sulfurique dissous en fin de réaction.

### Q30
#### Solution

La base conjuguée $\mathrm{C_6H_5SO_3^-}$ est particulièrement stabilisée : la charge négative est **délocalisée sur trois oxygènes** par mésomérie. L'effet inductif attracteur du groupe sulfonyle favorise aussi la dissociation de O–H. Cela rend compte de la forte acidité de $\mathrm{C_6H_5SO_3H}$ dans l'eau.

### Q31
#### Solution

Le monomère est le **styrène** $\mathrm{C_6H_5{-}CH{=}CH_2}$. Le divinylbenzène porte deux groupes vinyle polymérisables sur un même noyau : leur incorporation dans deux chaînes établit un pont covalent. C'est un **agent de réticulation**, à l'origine d'un réseau solide insoluble.

### Q32
#### Solution

Un site $\mathrm{ArSO_3H}$ consomme un ion $\mathrm{HO^-}$. En supposant un groupe titrable par cycle sulfoné, avec le volume $10{,}4\,\mathrm{mL}$ de la version Q29–Q33 :

$$\boxed{q=\frac{C_{\rm NaOH}V_E}{m_{\rm résine}}
=\frac{0{,}100\times0{,}0104}{0{,}200}
=5{,}20\times10^{-3}\ \mathrm{mol\,g^{-1}}}$$

### Q33
#### Solution

La sulfonation substitue $\mathrm{SO_3H}$ à H, soit un gain de $80\,\mathrm{g\,mol^{-1}}$ de cycles transformés. Un gramme de résine finale correspond donc à $1-80q=0{,}584\,\mathrm g$ de copolymère initial. Chaque monomère apporte un cycle benzénique. Pour une monosulfonation théorique de tous les noyaux :

$$\boxed{\eta=\frac{q}{(1-80q)(0{,}96/104+0{,}04/130)}\simeq93{,}4\,\%}$$

Si l'on adopte la convention de ne compter comme sites disponibles **que les noyaux du styrène** et d'attribuer tous les sites dosés à ces noyaux, le dénominateur exclut $0{,}04/130$ et le rendement vaut **$96{,}5\,\%$**.

**IV.B — Suivi cinétique de l'isomérisation de la (−)-menthone en (+)-isomenthone**

### Q34
#### Solution

Préparer une solution de concentration massique connue $c_m$ du composé pur dans l'éthanol. Thermostater à $25\,^\circ\mathrm C$, travailler à la raie D, régler le zéro avec le solvant puis mesurer l'angle signé $\alpha$ dans une cuve de longueur $\ell$ connue, sans bulles.

$$\boxed{[\alpha]^{25}_D=\frac{\alpha}{\ell c_m}}$$

On peut aussi mesurer la pente de $\alpha$ en fonction de $c_m$ et la diviser par $\ell$.

### Q35
#### Solution

Les composés sont des **diastéréoisomères**, plus précisément des épimères au carbone en $\alpha$ du carbonyle portant l'isopropyle. L'énolisation acide permet l'inversion de ce centre sans inverser l'autre. Les rotations spécifiques sont de signes opposés mais de modules différents ($29{,}6$ et $91{,}7$), ce qui est compatible avec cette relation. Des énantiomères auraient des valeurs exactement opposées dans les mêmes conditions.

### Q36
#### Solution

En supposant les volumes additifs, la concentration massique totale en isomères est $c_T=0{,}895\times15/30=0{,}4475\,\mathrm{g\,mL^{-1}}$. Les masses molaires étant identiques, la fraction massique $w_I$ d'isomenthone est aussi sa fraction molaire. Avec $\ell=1\,\mathrm{dm}$ et les rotations spécifiques $a_M,a_I$ de l'annexe :

$$w_I(t)=\frac{\alpha(t)/(\ell c_T)-a_M}{a_I-a_M}.$$

| État | Menthone | Isomenthone |
|---|---:|---:|
| Initial, $\alpha=-10{,}3^\circ$ | **94,6 %** | **5,4 %** |
| Final, $\alpha=+4{,}4^\circ$ | **67,5 %** | **32,5 %** |

L'échantillon initial apparaît enrichi en menthone mais non pur dans ce modèle ; la menthone pure donnerait environ $-13{,}2^\circ$. L'équilibre reste favorable à la menthone **malgré l'angle final positif**. L'estimation suppose applicables les pouvoirs spécifiques tabulés aux prélèvements.

### Q37
#### Solution

Notons $M_0,I_0$ les concentrations molaires initiales. Pour l'avancement volumique $x$, les concentrations sont $M_0-x$ et $I_0+x$. Avec deux lois du premier ordre à quantité de résine fixée :

$$\boxed{\frac{\mathrm dx}{\mathrm dt}=k_1 M_0-k_{-1}I_0-(k_1+k_{-1})x,\qquad x(0)=0}$$

### Q38
#### Solution

À l'équilibre, $\mathrm dx/\mathrm dt=0$ : les deux vitesses unidirectionnelles sont égales.

$$k_1(M_0-x_{\rm éq})=k_{-1}(I_0+x_{\rm éq}).$$

$$\boxed{x_{\rm éq}=\frac{k_1M_0-k_{-1}I_0}{k_1+k_{-1}}}$$

### Q39
#### Solution

Les fractions molaires finales suffisent :

$$\boxed{\frac{k_1}{k_{-1}}=\frac{[I]_{\rm éq}}{[M]_{\rm éq}}\simeq\frac{0{,}325}{0{,}675}\simeq0{,}482}$$

C'est la constante d'équilibre à $65\,^\circ\mathrm C$ en assimilant le rapport d'activités au rapport des concentrations.

### Q40
#### Solution

En supposant $\Delta_{\rm r}H^\circ$ indépendant de la température sur l'intervalle, la loi de van 't Hoff intégrée donne :

$$\Delta_{\rm r}H^\circ=\frac{R\ln(K_2^\circ/K_1^\circ)}{1/T_1-1/T_2}.$$

Avec $T_1=338{,}15\,\mathrm K$, $T_2=384{,}15\,\mathrm K$, $K_1^\circ\simeq0{,}482$ et $K_2^\circ=1{,}38$ :

$$\boxed{\Delta_{\rm r}H^\circ\simeq+24{,}7\ \mathrm{kJ\,mol^{-1}}}$$

L'isomérisation dans le sens menthone vers isomenthone est **endothermique**, en accord avec l'augmentation de $K^\circ$.

## Bilan

La sélectivité du complexe et celle de la proline s'expliquent par des interactions différentes, mais dans les deux cas il faut identifier l'espèce active et suivre sa régénération. Les résultats quantitatifs reposent sur des bilans distincts : conservation du nombre de protons observés en RMN, stœchiométrie du dosage couplé, gain de masse de la résine et additivité des rotations optiques.
