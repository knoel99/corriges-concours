# Mines-Ponts PC — Chimie 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures, sans calculatrice. Les questions 1 à 19 portent sur la synthèse de la fusarisétine A : différenciation de fonctions, construction d’une décaline et substitution allylique catalysée par le palladium. Les questions 20 à 42 étudient le cobalt : équilibres en solution, mécanismes de substitution et d’oxydoréduction, structure et transformation d’un oxyde, application aux batteries.

Plusieurs dessins de molécules, les deux documents de stéréochimie et certains tracés n’ont pas été conservés dans l’extraction. Une formule exprimée par modification d’un substrat signifie que **toutes les liaisons et configurations non modifiées sont conservées**.

## Partie I — Synthèse totale de la fusarisétine A

### Stratégie de synthèse

### Q1
#### Solution

Posons $U=\mathrm{CH_2{-}CH(CH_3){-}CH_2{-}CH_2}$, orienté à partir de l’aldéhyde. Le citronellal s’écrit $\mathrm{OHC}{-}U{-}\mathrm{CH{=}C(CH_3)_2}$. Une stratégie en cinq opérations, compatible avec la présence ultérieure d’un aldéhyde et d’un alcool silylé, est la suivante :

1. **Masquer l’aldéhyde en acétal cyclique**, par exemple par l’éthane-1,2-diol, en présence d’acide para-toluènesulfonique catalytique, dans le toluène à reflux avec séparateur de Dean-Stark.
2. **Couper la double liaison** par ozonolyse dans le dichlorométhane à basse température, puis traitement réducteur par le sulfure de diméthyle. Le fragment $\mathrm{{-}CH{=}C(CH_3)_2}$ donne un nouveau $\mathrm{{-}CHO}$ et de l’acétone.
3. **Réduire l’aldéhyde nouvellement formé** en $\mathrm{{-}CH_2OH}$ par $\mathrm{NaBH_4}$ dans le méthanol, puis hydrolyser. L’acétal n’est pas réduit.
4. **Hydrolyser l’acétal** en milieu aqueux faiblement acide ; neutraliser. On retrouve l’aldéhyde initial.
5. **Protéger l’alcool primaire** par TBSCl et l’imidazole dans le DMF anhydre.

Le produit de cette proposition est **$\mathrm{OHC}{-}U{-}\mathrm{CH_2OTBS}$**, avec conservation du centre asymétrique du citronellal. Le masquage doit précéder la formation puis la réduction du second aldéhyde ; placer la silylation après l’hydrolyse acide évite d’exposer le silyléther à l’acide. Le dessin de A et le contenu du cartouche « conditions 1 » manquent : l’identification exacte de cette proposition à la séquence dessinée ne peut pas être vérifiée.

### Q2
#### Solution

Pour l’acétalisation, on protone l’oxygène du carbonyle. Un OH du diol attaque le carbone électrophile ; après déprotonation, on obtient un **hémiacétal**. On protone le OH issu du carbonyle ; le départ de $\mathrm{H_2O}$ donne un oxocarbénium. L’autre OH du diol attaque intramoléculairement ce carbone. La déprotonation de l’oxonium cyclique donne l’acétal et régénère l’acide.

Le toluène est le solvant de reflux et entraîne l’eau par codistillation. Le condensat décante dans le Dean-Stark ; l’eau est retenue et la phase organique revient au ballon. **Le retrait de l’eau déplace l’équilibre vers l’acétal.**

### Synthèse stéréosélective de la décaline G

### Q3
#### Solution

Il s’agit d’une **oléfination de Horner–Wadsworth–Emmons**, apparentée à la réaction de Wittig. LiHMDS forme le carbanion du phosphonate ; l’addition à A puis l’élimination d’un phosphate remplacent $\mathrm{C{=}O}$ par $\mathrm{C{=}C}$. À configurations initiales fixées, la double liaison créée peut être $E$ ou $Z$ : **deux diastéréoisomères**, et non un couple d’énantiomères.

### Q4
#### Solution

Les critères d’attribution sont les suivants :

| Motif | Signature attendue en RMN du proton |
|---|---|
| $\mathrm{Si(CH_3)_2}$ du TBS | 6 H au total, très blindés, près de 0 ppm |
| $\mathrm{SiC(CH_3)_3}$ | Singulet, 9 H |
| $\mathrm{CH(CH_3)}$ de la chaîne | Méthyle de 3 H, doublet par couplage au CH |
| $\mathrm{CH_2{-}O}$ | 2 H déblindés par l’oxygène ; multiplicité dépendant des voisins |
| $\mathrm{HC{=}CH}$ | H vinyliques ; à travers la double liaison, $^3J_{\rm trans}$ généralement supérieur à $^3J_{\rm cis}$ |

Il faut croiser intégration, déplacement, multiplicité et constantes de couplage. **Les lignes de la table 1 étant absentes, il n’est pas possible de faire correspondre ces critères aux numéros 1, 5, 6, 7 et 8.**

### Q5
#### Solution

La disparition de la bande à $1720\ \mathrm{cm^{-1}}$ traduit la perte du carbonyle de l’ester ; la nouvelle bande à $3356\ \mathrm{cm^{-1}}$ est celle d’un OH. Les 2,2 équivalents de DIBAL-H permettent la réduction jusqu’à **l’alcool primaire**, libéré à l’hydrolyse.

En notant B sous la forme $\mathrm{TBSO}{-}S{-}\mathrm{C(=O)OR'}$, où $S$ contient tout le squelette intermédiaire, on obtient :

$$\boxed{\mathrm C:\quad \mathrm{TBSO}{-}S{-}\mathrm{CH_2OH}}$$

### Q6
#### Solution

**D est l’acétate de C** :

$$\boxed{\mathrm D:\quad \mathrm{TBSO}{-}S{-}\mathrm{CH_2O{-}C(=O)CH_3}}$$

L’oxygène de l’alcool attaque un carbonyle de l’anhydride éthanoïque. L’intermédiaire tétraédrique se referme avec départ d’un ion éthanoate. La déprotonation de l’ester protoné donne D ; la triéthylamine capte l’acide produit. Il s’agit d’une substitution nucléophile d’acyle.

### Q7
#### Solution

Le fluorure attaque le silicium ; la coupure de la liaison Si–O puis la protonation de l’alcoolate démasquent le second alcool. L’acétate est conservé :

$$\boxed{\mathrm E:\quad \mathrm{HO}{-}S{-}\mathrm{CH_2O{-}C(=O)CH_3}}$$

Les signaux disparus correspondent à $\mathrm{C(CH_3)_3}$ (9 H) et $\mathrm{Si(CH_3)_2}$ (6 H) ; celui à 2,30 ppm correspond au OH. **Le TBS différencie les deux fonctions alcool** : seule celle formée en Q5 est acétylée ; l’autre est rendue disponible après cette acétylation.

### Q8
#### Solution

La formation de la décaline relève d’une **réaction de Diels–Alder intramoléculaire**, suprafaciale sur les deux partenaires. Les substituants cis du diénophile restent cis dans G, et ceux qui étaient trans restent trans. Sur le diène dessiné en conformation s-cis, deux substituants terminaux tous deux extérieurs, ou tous deux intérieurs, aboutissent sur la même face ; un intérieur et un extérieur aboutissent sur des faces opposées.

Il faut ensuite choisir la face de cyclisation qui donne **$R$ à chacun des deux centres étoilés**, par classement CIP. Le centre préexistant garde sa disposition. Les étoiles isolées du texte ne localisent aucun atome : sans F et le squelette orienté de G, on ne peut pas placer honnêtement les quatre liaisons en coins pleins ou hachurés.

### Q9
#### Solution

$\mathrm{BF_3}$ est un **acide de Lewis**. Sa coordination au doublet de l’oxygène d’un carbonyle conjugué au diénophile abaisse l’énergie de l’orbitale vacante de ce dernier. L’interaction entre l’OM occupée du diène et l’OM vacante du diénophile est facilitée, ce qui accélère la cycloaddition.

### Étude de l’étape clé de la synthèse : formation d’un complexe $\eta^3$-allyle du palladium

### Q10
#### Solution

Il s’agit de **tautomères céto-énoliques**. Le motif majoritaire du β-cétoester est $\mathrm{R{-}C(=O){-}CH_2{-}CO_2R'}$. Le motif minoritaire est :

$$\boxed{\mathrm{R{-}C(OH){=}CH{-}C(=O)OR'}}$$

La géométrie rapprochant OH et l’oxygène du carbonyle ester permet une liaison hydrogène intramoléculaire à pseudo-cycle de six atomes. **12,3 ppm** correspond au OH énolique ainsi déblindé ; **5,12 ppm** correspond à l’unique H vinylique du motif, sans H sur l’autre carbone de sa double liaison.

### Q11
#### Solution

Le chlorure de méthanesulfonyle transforme un alcool en **mésylate**, ester sulfonique. Dans $\mathrm{I_1}$, le OH alcoolique de H est remplacé par $\mathrm{O{-}S(=O)_2CH_3}$ ; le squelette du β-cétoester est inchangé. La réaction a lieu sur le soufre, sans inversion au carbone de l’alcool. L’ion méthanesulfonate est un bien meilleur groupe partant que $\mathrm{HO^-}$.

### Q12
#### Solution

Le β-cétoester peut fournir, par déprotonation, un énolate dont une forme mésomère est $\mathrm{R{-}C(O^-){=}CH{-}CO_2R'}$. Une **O-alkylation intramoléculaire** permet de former l’éther d’énol tricyclique I : l’oxygène nucléophile établit la liaison O–C allylique et le mésylate part. Une attaque au carbone porteur de OMs se flèche comme une substitution directe ; une attaque à l’autre extrémité allylique exige en plus le déplacement de la liaison $\pi$. Le choix entre ces fléchages se fait en repérant dans I le carbone lié à O, illisible sur la figure 3. Cette fermeture ne forme pas encore la liaison C–C de J.

### Q13
#### Solution

| Étape | Transformation du cycle de Tsuji–Trost |
|---|---|
| 1 | **Coordination** de la double liaison allylique à $\mathrm{Pd^0L_2}$, donnant un complexe $\eta^2$ sans changement de degré d’oxydation. |
| 2 | **Addition oxydante** avec ionisation de la liaison entre allyle et groupe partant : formation du complexe $\eta^3$-allylpalladium(II). |
| 4 | **Décoordination** de l’alcène produit et régénération du complexe de Pd(0). |

En comptage ionique, $L$ est neutre et l’allyle est compté $-1$ : le palladium de $X^+$ est bien au degré $+2$.

### Q14
#### Solution

L’allylure apporte **quatre électrons $\pi$ dans trois OM** : $\pi_1$ liante et $\pi_2$ non liante sont doublement occupées ; $\pi_3^*$ est vide. Une OM pleine de l’allylure peut donner dans une OM vacante du fragment métallique de symétrie convenable. Les combinaisons en phase et en opposition de phase des orbitales terminales n’ont pas le même partenaire métallique. En sens inverse, une OM $d$ pleine du Pd peut rétrodonner vers $\pi_3^*$ si le recouvrement est permis. Ce sont les **interactions occupée–vacante à recouvrement non nul**, avec occupation de la combinaison liante, qui stabilisent l’assemblage. Les numéros des OM particulières ne sont pas lisibles.

### Q15
#### Solution

Le complexe possède une **OM vacante accessible présentant des coefficients sur l’allyle**, notamment sur ses carbones terminaux. Le doublet du nucléophile peut donc l’occuper en formant une liaison C–Nu ; le système allylique devient un alcène coordonné au Pd(0). La charge formelle $-1$ attribuée à l’allyle dans le comptage ionique n’implique pas que l’allyle complexé soit nucléophile.

### Q16
#### Solution

L’attaque est favorisée **sur un carbone terminal de l’allyle plutôt qu’au centre**. L’OM non liante de l’allylure, qui intervient dans les OM frontières du complexe, porte ses coefficients sur C1 et C3 avec un nœud en C2. Les extrémités du modèle $\mathrm{C_3H_5}$ sont équivalentes : ce modèle seul ne peut en privilégier une. Dans un substrat dissymétrique interviennent aussi la substitution, l’encombrement et, pour I, la possibilité de fermer le cycle à cinq carbones.

### Q17
#### Solution

Dans le schéma usuel d’ionisation allylique, **le palladium se place anti au groupe partant** : coordination sur la face opposée, puis coupure C–groupe partant et formation de l’$\eta^3$-allyle. C’est une inversion de face, non l’attribution d’un descripteur $R/S$ au carbone devenu trigonal. Pour l’établir expérimentalement, il faut repérer les faces par rapport à un substituant inchangé des cycles du document 1, avant et après ionisation. Un retournement de chaise change axial en équatorial, pas haut en bas. Les isomères et les résultats du document 1 ne sont pas visibles dans l’extrait.

### Q18
#### Solution

Pour une attaque externe d’un nucléophile carboné stabilisé, **l’attaque attendue est anti au Pd** : la liaison C–Nu apparaît sur l’autre face que le métal. Le dppe coordonne le palladium par ses deux phosphores ; il n’est pas le nucléophile incorporé. Le test consiste à comparer le côté du Pd dans le complexe au côté du nouveau substituant dans le produit. Sans le document 2, l’identification des isomères observés et le degré de sélectivité ne sont pas vérifiables.

### Q19
#### Solution

En prenant comme référence la face de la liaison C–O allylique de I :

1. $\mathrm{Pd^0L_2}$ coordonne l’alcène sur la face opposée à cette liaison.
2. L’ionisation ouvre le cycle oxygéné : on obtient un **$\eta^3$-allyl-Pd(II)** portant le métal sur cette face opposée, et un **énolate** sur la chaîne restée attachée au squelette.
3. Le **carbone** de l’énolate attaque l’extrémité allylique permettant de fermer un cycle à cinq carbones, **anti au Pd**. Le carbonyle est reformé et l’alcène de J est coordonné au Pd(0).
4. J se décoordonne. Les centres non engagés ont gardé leur configuration.

Les deux changements de face donnent une **rétention nette si le carbone attaqué est celui qui portait le groupe partant**. En cas de transposition allylique, on reporte cette relation de faces à l’autre extrémité ; on ne parle pas de rétention de descripteur à un même atome. La projection absolue sur I et J nécessite la figure 3.

## Partie II — Le cobalt aux degrés d’oxydation +2 et +3

### Q20
#### Solution

L’atome de cobalt est $[\mathrm{Ar}]\,3d^7 4s^2$. L’ionisation enlève d’abord les électrons $4s$ :

$$\boxed{\mathrm{Co^{2+}}:\ [\mathrm{Ar}]\,3d^7}$$

$$\boxed{\mathrm{Co^{3+}}:\ [\mathrm{Ar}]\,3d^6}$$

### Q21
#### Solution

Le métal est du côté des bas potentiels ; à potentiel croissant apparaissent les formes plus oxydées. À degré fixé, l’ion aqueux est du côté acide, l’hydroxyde solide du côté basique : notamment $\mathrm{Co^{2+}/Co(OH)_2}$ et $\mathrm{Co^{3+}/Co(OH)_3}$. Un domaine de $\mathrm{Co_3O_4}$, oxyde mixte, se situe en degré moyen entre Co(II) et Co(III).

Les pointillés sont les **limites thermodynamiques de l’eau** : en bas, (a) $\mathrm{H^+/H_2}$ ; en haut, (b) $\mathrm{O_2/H_2O}$. À pression standard des gaz, leurs potentiels à 298 K sont respectivement $-0{,}06\,\mathrm{pH}$ et $1{,}23-0{,}06\,\mathrm{pH}$, en volts.

Pour une demi-réaction de réduction consommant $m$ protons et $n$ électrons, Nernst donne :

$$\boxed{\frac{\mathrm dE}{\mathrm d pH}=-0{,}06\,\frac{m}{n}\ \mathrm{V\ par\ unité\ de\ pH}}$$

Par exemple, $\mathrm{Co_3O_4+8H^++2e^-\rightleftharpoons 3Co^{2+}+4H_2O}$ donne $-0{,}24$ ; $\mathrm{Co(OH)_3+3H^++e^-\rightleftharpoons Co^{2+}+3H_2O}$ donne $-0{,}18$ ; la frontière entre les deux hydroxydes donne $-0{,}06$. **La position des lettres et de (15) manque** : on ne peut sélectionner la demi-équation de (15) d’après son numéro seul.

### Q22
#### Solution

À pH 9,5, $[\mathrm{HO^-}]=10^{-4{,}5}\ \mathrm{mol\,L^{-1}}$. À saturation en $\mathrm{Co(OH)_2}$ :

$$\boxed{[\mathrm{Co^{2+}}]_{\max}=\frac{10^{-15}}{(10^{-4{,}5})^2}=10^{-6}\ \mathrm{mol\,L^{-1}}}$$

C’est la frontière de précipitation indicée $-6$ à ce pH. En milieu ammoniacal, en exprimant les concentrations en $\mathrm{mol\,L^{-1}}$ :

$$c=[\mathrm{Co^{2+}}]\bigl(1+10^5[\mathrm{NH_3}]^6\bigr).$$

Pour $c=0{,}01$, il suffit que le facteur entre parenthèses dépasse $10^4$, soit $[\mathrm{NH_3}]_{\rm libre}\gtrsim0{,}68\ \mathrm{mol\,L^{-1}}$. Par exemple, pour $1\ \mathrm{mol\,L^{-1}}$ de $\mathrm{NH_3}$ libre, il reste environ $10^{-7}\ \mathrm{mol\,L^{-1}}$ de $\mathrm{Co^{2+}}$. Le pH est réglé par le couple $\mathrm{NH_4^+/NH_3}$ avec $[\mathrm{NH_3}]/[\mathrm{NH_4^+}]\simeq2$. **Le cobalt total peut donc rester dissous.**

### Q23
#### Solution

On substitue les activités des ions libres, tirées des deux équilibres de dissociation, dans l’équation de Nernst du couple aqueux. Les puissances six de l’activité de $\mathrm{NH_3}$ se simplifient :

$$E^\circ_{\rm amm}=E^\circ_{\rm aq}+0{,}06\log\frac{K_{\mathrm D,3}}{K_{\mathrm D,2}}.$$

$$\boxed{E^\circ_{\rm amm}=1{,}77+0{,}06(-35+5)=-0{,}03\ \mathrm V}$$

La complexation stabilise préférentiellement Co(III), devenu **beaucoup moins oxydant** qu’en milieu aqueux non complexant.

### Q24
#### Solution

La substitution acide est la somme de la dissociation du sixième ligand et de la protonation de $\mathrm{NH_3}$. Sa constante est $1/(K_6 K_a)=10^{4{,}8}$. À activités égales de $\mathrm{H^+}$ et de $\mathrm{NH_4^+}$, c’est le rapport pentaammineaquo/hexaammine. Pour cette première substitution seule, la fraction d’hexaammine restante est :

$$\frac{1}{1+10^{4{,}8}}\simeq1{,}6\times10^{-5}.$$

Soit **$0{,}0016\,\%$**, et non exactement $0{,}01\,\%$ avec les constantes de l’annexe ; la conversion est bien quasi totale.

Pour la précipitation basique, la constante est $K_{\mathrm D,3}/K_{s,3}=10^7$. À activités unitaires de $\mathrm{NH_3}$ et de $\mathrm{HO^-}$, on retrouve **$[\mathrm{Co(NH_3)_6^{3+}}]=10^{-7}\ \mathrm{mol\,L^{-1}}$** dans l’approximation des concentrations. Ces complexes de Co(III) peuvent être **cinétiquement inertes malgré une forte force motrice thermodynamique**.

### Q25
#### Solution

Pour une substitution bimoléculaire élémentaire, en notant $M$ le chlorocomplexe :

$$\boxed{v=k_0[M][\mathrm{HO^-}]}$$

En excès d’hydroxyde, $k_{\rm obs}=k_0[\mathrm{HO^-}]$.

### Q26
#### Solution

La loi précédente exige que le tracé de $k_{\rm obs}$ en fonction de $[\mathrm{HO^-}]$ soit une **droite passant par l’origine**. C’est cette proportionnalité que remet en cause le résultat expérimental annoncé ; une croissance qui s’atténue à forte concentration ne convient pas au modèle bimoléculaire simple.

### Q27
#### Solution

Il reste $a-x$ de complexe libre. En utilisant une constante d’association en concentrations :

$$K=\frac{x}{(a-x)[\mathrm{HO^-}]}.$$

$$\boxed{x=\frac{aK[\mathrm{HO^-}]}{1+K[\mathrm{HO^-}]}}$$

### Q28
#### Solution

L’étape lente consomme la paire d’ions à la vitesse $kx$. La vitesse initiale rapportée au complexe analytique total est $k_{\rm obs}a$. D’où $kx=k_{\rm obs}a$ et :

$$\boxed{k_{\rm obs}=\frac{kK[\mathrm{HO^-}]}{1+K[\mathrm{HO^-}]}}$$

### Q29
#### Solution

L’inversion de l’expression donne :

$$\boxed{\frac{1}{k_{\rm obs}}=\frac1k+\frac{1}{kK}\,\frac{1}{[\mathrm{HO^-}]}}$$

**Une droite à ordonnée à l’origine positive est en accord avec le modèle**, sans le prouver. Si $b$ est cette ordonnée et $m$ la pente, $k=1/b$ et $K=b/m$. Aucun point chiffré de la figure 8 n’est nécessaire à cette détermination de principe.

### Q30
#### Solution

Dans le mécanisme SN1 CB, c’est la base conjuguée amido qui est en prééquilibre. Sa concentration initiale vaut $aK'[\mathrm{HO^-}]/(1+K'[\mathrm{HO^-}])$. Le départ lent du chlorure donne alors :

$$\boxed{k_{\rm obs}=\frac{k'K'[\mathrm{HO^-}]}{1+K'[\mathrm{HO^-}]}}$$

**La même forme de loi** est obtenue : la cinétique ne distingue pas paire d’ions et complexe déprotoné.

### Q31
#### Solution

Notons $R_i$ le rapport isotopique $^{16}\mathrm O/{}^{18}\mathrm O$ dans le réservoir $i$. La réaction d’échange donnée impose $R_{\mathrm{HO^-}}/R_{\rm eau}=1{,}040$. Sans autre effet isotopique, SN2 IP, qui incorpore l’oxygène de $\mathrm{HO^-}$, prévoit donc $f=1{,}040$ ; SN1 CB, qui incorpore celui de l’eau après départ de $\mathrm{Cl^-}$, prévoit $f=1$.

**$f=1{,}005$ favorise SN1 CB.** Un faible fractionnement propre à la fixation de l’eau ou à la formation du produit peut expliquer l’écart résiduel à 1 ; une contribution minoritaire de l’autre voie n’est pas exclue.

### Q32
#### Solution

Le chrome passe de $+2$ à $+3$ ; le cobalt passe de $+3$ à $+2$. Le produit chloré est le monochlorocomplexe $\mathrm{[CrCl(H_2O)_5]^{2+}}$. En incluant l’aquation du cobalt(II) et la protonation des ammines en milieu acide, le bilan est :

$$\mathrm{[CoCl(NH_3)_5]^{2+}+[Cr(H_2O)_6]^{2+}+5H_3O^+
\longrightarrow [Co(H_2O)_6]^{2+}+[CrCl(H_2O)_5]^{2+}+5NH_4^+}.$$

**Transfert d’électron par sphère interne** : le Cr(II) labile perd une eau et se lie au chlorure encore lié au Co(III), formant un pont Co–Cl–Cr. L’électron passe de Cr(II) à Co(III). La rupture du pont du côté de Co(II) laisse le chlorure initial sur Cr(III). Cela explique à la fois le transfert intégral, l’absence de chlorure libre précipitable par $\mathrm{Ag^+}$ et la non-incorporation du $^{36}\mathrm{Cl^-}$ de la solution.

### Q33
#### Solution

Pour $N$ ions oxyde en empilement CFC, il existe $2N$ sites tétraédriques et $N$ sites octaédriques. La formule impose $N/4$ ions Co(II) et $N/2$ ions Co(III). Les fractions occupées sont donc :

$$\boxed{f_{\rm tétra}=1/8}$$

$$\boxed{f_{\rm octa}=1/2}$$

### Q34
#### Solution

La maille conventionnelle du spinelle contient huit sous-mailles anioniques CFC, soit 32 oxygènes et **huit motifs $\mathrm{Co_3O_4}$**. La masse molaire du motif est $241\ \mathrm{g\,mol^{-1}}$.

$$\rho=\frac{8M(\mathrm{Co_3O_4})}{N_A a^3}.$$

Avec $a=8{,}084\times10^{-8}\ \mathrm{cm}$, on trouve **$\rho\simeq6{,}1\ \mathrm{g\,cm^{-3}}$**, comme dans l’annexe.

### Q35
#### Solution

Dans une sous-maille de côté $a/2$, le centre du site tétraédrique est à un quart de la diagonale du cube d’un sommet oxygéné. Le rayon disponible, pour le réseau régulier et le rayon anionique donné, est :

$$\boxed{r_{\rm site}=\frac{\sqrt3\,a}{8}-r_{\mathrm{O^{2-}}}\simeq175-126=49\ \mathrm{pm}}$$

Il est légèrement inférieur à $56\ \mathrm{pm}$ pour Co(II). La géométrie anionique peut se déformer et les rayons ioniques ne sont pas des rayons de sphères rigides. Si l’on imposait plutôt le contact strict entre anions de 126 pm, on trouverait $0{,}225\,r_{\mathrm{O^{2-}}}\simeq28\ \mathrm{pm}$, mais cet empilement n’aurait pas le paramètre expérimental donné.

### Q36
#### Solution

Pour $\mathrm{Co_3O_4(s)\rightleftharpoons 3CoO(s)+\tfrac12 O_2(g)}$, les données donnent $\Delta_r H^\circ=196\ \mathrm{kJ\,mol^{-1}}$ et $\Delta_r S^\circ=146{,}5\ \mathrm{J\,K^{-1}\,mol^{-1}}$. Faute de capacités thermiques, on néglige leurs variations avec $T$. Pour des solides purs et un gaz parfait, l’équilibre vérifie :

$$\boxed{T_{\rm eq}=\frac{\Delta_r H^\circ}{\Delta_r S^\circ-\tfrac12R\ln(p_{\mathrm O_2}/p^\circ)}}$$

Sous air à pression atmosphérique, $p_{\mathrm O_2}/p^\circ\simeq0{,}21$. On trouve **$T_{\rm eq}\simeq1{,}28\times10^3\ \mathrm K$, soit environ $1010\,^\circ\mathrm C$**. Au-dessus, la décomposition est thermodynamiquement favorisée.

### Q37
#### Solution

À densité du cœur constante, $1-\alpha=(r/r_0)^3$. Comme $r_0-r=kt$ :

$$\boxed{f_1(\alpha)=r_0\bigl[1-(1-\alpha)^{1/3}\bigr]=kt}$$

### Q38
#### Solution

En diffusion plane quasi stationnaire à $D$ constant, le flux surfacique compté vers l’extérieur est :

$$\boxed{j_{\rm sort}=D\frac{C_i-C_0}{x}}$$

Pour une aire $S$, le flux molaire est $Sj_{\rm sort}$. Former une couche de CoO compacte de volume $S\,\mathrm dx$ libère $S\,\mathrm dx/(6V_m(\mathrm{CoO}))$ moles de dioxygène, puisqu’une mole de $\mathrm O_2$ correspond à six moles de CoO. En égalant cette quantité à $Sj_{\rm sort}\,\mathrm dt$, on obtient $x\,\mathrm dx\propto\mathrm dt$. Avec $x(0)=0$ :

$$\boxed{x^2=k't}$$

### Q39
#### Solution

Sous les hypothèses de l’énoncé, $x=r_0-r$. On en déduit :

$$\boxed{f_2(\alpha)=r_0^2\bigl[1-(1-\alpha)^{1/3}\bigr]^2=k't}$$

Si l’on trace seulement le crochet au carré, sans dimension, la pente vaut $k'/r_0^2$.

### Q40
#### Solution

Le critère est **une droite passant par l’origine** dans les coordonnées de la figure 12. Les graduations, sans les points expérimentaux, ne permettent pas de conclure sur la qualité effective de l’accord. Des écarts sont possibles : géométrie sphérique et non plane, dispersion en tailles, diffusion non limitante au démarrage, fissures ou porosité du CoO. En outre, $3V_m(\mathrm{CoO})/V_m(\mathrm{Co_3O_4})\simeq0{,}89$, et non 1.

### Q41
#### Solution

Huit moles d’électrons sont échangées par mole d’oxyde ; $1\ \mathrm{Ah}=3600\ \mathrm C$.

$$\boxed{q_m=\frac{8F}{3600\,M(\mathrm{Co_3O_4})}\simeq0{,}89\ \mathrm{Ah\,g^{-1}}}$$

Soit **$890\ \mathrm{mAh\,g^{-1}}$**, environ **2,2 fois** la valeur de comparaison du graphite.

### Q42
#### Solution

Par mole initiale de $\mathrm{Co_3O_4}$, le volume de matière active déchargée est $V_{\rm d}=241/6{,}1\simeq39{,}5\ \mathrm{cm^3}$. L’électrode négative chargée est réduite et lithiée. En additionnant les volumes des phases denses :

$$V_{\rm c}=4\frac{30}{2{,}0}+3\frac{59}{8{,}9}\simeq79{,}9\ \mathrm{cm^3}.$$

**À la charge, le volume augmente d’environ $102\,\%$ par rapport à l’état déchargé ; à la décharge il diminue d’environ $51\,\%$ par rapport à l’état chargé.** Cette variation cyclique peut fissurer la matière active, rompre les contacts conducteurs et dégrader la capacité réversible.

## Bilan

La synthèse repose sur trois distinctions : conserver une fonction pendant qu’on en transforme une autre, transférer la géométrie des doubles liaisons au cours de la cycloaddition, et séparer les rôles de l’oxygène et du carbone d’un énolate. Pour le cobalt, la concentration libre gouverne la précipitation, une loi de vitesse ne suffit pas à identifier un mécanisme et la forte capacité massique de l’oxyde a pour contrepartie une variation de volume proche d’un facteur deux.
