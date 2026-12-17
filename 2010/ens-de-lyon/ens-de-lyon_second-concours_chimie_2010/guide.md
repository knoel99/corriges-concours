# ENS de Lyon Second concours — Chimie 2010 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve « Une synthèse totale » dure trois heures, sans calculatrice. Les deux parties sont largement indépendantes. Les repères d’origine sont rappelés dans les solutions. Consulter les schémas de synthèse aux pages 3 et 4 avant de traiter les questions A et B. Les annexes des pages 9 à 11 rassemblent les données sur le THF, les pictogrammes de danger et les références spectroscopiques.

- **Synthèse organique (Q1 à Q39).** Identifier la structure et la stéréochimie de l’ONO-4819, puis expliquer les transformations qui construisent son squelette et protègent ses fonctions. Une préparation d’éther permet de retrouver les opérations de laboratoire et d’exploiter l’IR, la RMN et la masse. Les dernières questions de la partie portent sur un gradient de HPLC en phase inverse.
- **Autour de la synthèse (Q40 à Q56).** Relier le diagramme liquide-vapeur du THF et de l’eau au problème du séchage, puis étudier le contrôle de la teneur en eau par un dosage coulométrique.

Le sujet est long et les demandes de définition ou de bilan sont souvent courtes. On peut commencer par les fonctions de la cible, les identifications des réactifs, le montage à reflux, le principe de la chromatographie et les demi-équations électrochimiques. Réserver davantage de temps aux deux schémas de synthèse, au classement CIP et au croisement des données spectrales. Lire d’abord chaque question avec la figure correspondante, consulter une indication en cas de blocage, puis refaire le calcul ou le mécanisme avant d’ouvrir la solution.

## Première partie — Synthèse organique

**A — Généralités**

**Rappel de cours.** Dans une formule topologique, un sommet sans symbole est un carbone dont on complète la valence avec des hydrogènes. Les hydrogènes portés par un hétéroatome sont indiqués. Pour un centre tétraédrique, les règles de Cahn–Ingold–Prelog classent les atomes liés par numéro atomique, puis les branches rang par rang. Les liaisons multiples sont traitées par duplication des atomes concernés.

### Q1

> [!INDICATION]
> Découper le squelette dessiné en un cycle central et deux chaînes. Compter séparément les carbones implicites, les groupes méthyle et les hétéroatomes.

> [!INDICATION]
> Contrôler le total d’hydrogènes par l’indice d’insaturation. Un cycle et une double liaison comptent chacun pour une unité.

#### Solution

**A.1** — Le cycle de la cyclopentanone compte 5 carbones, la chaîne soufrée avec son ester méthylique en compte 7 et la chaîne alcénylique avec son noyau aromatique et le substituant méthoxyméthyle en compte 12. La structure porte 34 hydrogènes, 6 oxygènes et 1 soufre. L’indice d’insaturation vaut 8, ce qui correspond aux deux cycles, à la double liaison de la chaîne, aux trois doubles liaisons aromatiques et aux deux carbonyles.

$$
\boxed{\mathrm{C_{24}H_{34}O_6S}}
$$

$$
M=24M(\mathrm C)+34M(\mathrm H)+6M(\mathrm O)+M(\mathrm S)
$$

$$
\boxed{M\simeq 450\ \mathrm{g\,mol^{-1}}}
$$

> [!METHODE]
> On peut vérifier les hydrogènes par fragments. Le cycle porte cinq H liés au carbone et un H alcoolique. La chaîne soufrée apporte les H de cinq méthylènes et d’un méthyle. L’autre chaîne apporte les H des deux CH vinyliques, de CH(OH), de OH, des deux méthylènes, du méthyle et des quatre positions aromatiques libres.

### Q2

> [!INDICATION]
> Repérer d’abord les oxygènes portant un hydrogène, puis les oxygènes des carbonyles et ceux qui relient deux carbones. Examiner aussi le voisinage du soufre.

#### Solution

**A.2** — La cible comporte une **cétone cyclique**, deux **alcools secondaires**, un **ester carboxylique méthylique**, un **éther** benzylique de type aryle–CH₂–O–Me et un **thioéther**. Elle contient aussi un **alcène** et un **noyau benzénique** méta-disubstitué.

### Q3

> [!INDICATION]
> Définir une numérotation sur le dessin. Repérer les carbones tétraédriques à quatre substituants distincts.

> [!INDICATION]
> Pour départager des parcours dans le cycle, comparer les listes d’atomes rang par rang. Dupliquer les atomes liés par une double liaison avant de lire le sens des coins.

#### Solution

**A.3** — On numérote le cycle à partir du carbonyle C1, vers C2, qui porte la chaîne soufrée. C3 porte la chaîne alcénylique et C4 porte l’hydroxyle. On appelle C3′ le carbone hydroxylé de la chaîne alcénylique, en commençant à l’alcène du côté du cycle. Les quatre centres ont les priorités CIP suivantes.

| Centre | Substituants par priorité décroissante, selon leur premier atome ou groupe |
| --- | --- |
| C2 | C1 carbonylé, C3, premier CH₂ de la chaîne soufrée, H |
| C3 | C4 hydroxylé, C2, premier carbone vinylique, H |
| C4 | OH, C3, C5, H |
| C3′ | OH, côté alcène, côté CH₂–aryle, H |

En C3, les chemins par C2 et par le carbone vinylique donnent d’abord chacun la liste $(\mathrm C,\mathrm C,\mathrm H)$. Au rang suivant, le chemin par C2 atteint le carbone du carbonyle, dont la liste $(\mathrm O,\mathrm O,\mathrm C)$ est prioritaire. Sur le dessin, l’hydrogène est vers l’observateur en C2, C4 et C3′, et vers l’arrière en C3. Les trajets de 1 à 3 apparaissent antihoraires en C2 et C4, et horaires en C3 et C3′.

**Configurations absolues** — C2 $R$, C3 $R$, C4 $R$ et C3′ $S$.

L’ordre CIP suit les numéros atomiques. En C2, la liste du carbone carbonylé commence par deux O, celle de C3 par deux C, et celle du méthylène par un seul C. En C4, la comparaison se résout par les listes $(\mathrm C,\mathrm C,\mathrm H)$ du côté de C3 et $(\mathrm C,\mathrm H,\mathrm H)$ du côté de C5. En C3′, la duplication du voisin de la double liaison donne au chemin alcénique deux C au premier rang de comparaison.

> [!METHODE]
> On peut relever l’ordre 1 → 2 → 3 directement dans le plan du dessin, puis conserver ce sens si H fuit ou inverser la conclusion si H pointe vers l’observateur. Au sein d’un cycle, parcourir les deux branches indépendamment et s’arrêter au premier rang qui les départage.

### Q4

> [!INDICATION]
> Écrire la somme et la différence des fractions du majoritaire et du minoritaire.

> [!INDICATION]
> Éliminer la fraction minoritaire et conserver le sens strict de l’inégalité donnée.

#### Solution

**A.4.a** — Pour deux diastéréoisomères dont le désiré est majoritaire, l’excès diastéréoisomérique est la différence entre leurs fractions molaires, exprimée en pourcentage. Pour leurs quantités de matière $n_{\text{dés}}$ et $n_{\mathrm{min}}$, on écrit

$$
de=100\,\frac{n_{\text{dés}}-n_{\mathrm{min}}}{n_{\text{dés}}+n_{\mathrm{min}}}.
$$

**A.4.b** — La somme des deux fractions vaut un. La fraction molaire $x_{\text{dés}}$ vérifie donc

$$
x_{\text{dés}}=\frac{1+de/100}{2}.
$$

La proportion du diastéréoisomère souhaité est **strictement supérieure à $99{,}995\,\%$**.

La différence vaut le double de la fraction majoritaire diminué d’une unité. Un écart très faible au maximum de 100 % laisse une fraction minoritaire deux fois plus petite que cet écart exprimé en fraction. La valeur de $de$ renseigne sur les quantités relatives de diastéréoisomères dans le mélange considéré. Pour la relier à la teneur du produit dans un mélange brut, il faut aussi connaître la part des autres constituants.

## B — Synthèses · B.1 — Première synthèse

Les réactifs sont écrits au-dessus ou au-dessous des flèches de la page 3. Pour chaque étape étudiée, suivre le même atome dans le substrat et le produit.

**Rappel de cours.** Un carbonyle présente un carbone électrophile. Une attaque sur un aldéhyde ou une cétone donne d’abord un alcoolate. Un dérivé d’acide muni d’un groupe partant peut subir une addition puis une élimination qui rétablit le carbonyle. Une substitution au carbone saturé primaire peut suivre un mécanisme concerté de type SN2.

### Q5

> [!INDICATION]
> Suivre le même carbone terminal dans 1 et 2, en comptant ses liaisons avec H et O.

#### Solution

**B.1.1 (première étape)** — C’est une **oxydation ménagée d’un alcool primaire en aldéhyde**. Le groupe terminal $\mathrm{-CH_2OH}$ de 1 devient $\mathrm{-CHO}$ dans 2. Le nombre d’oxydation du carbone fonctionnel passe de $-\mathrm I$ à $+\mathrm I$.

> [!METHODE]
> Au carbone suivi, une liaison C–O simple donne $+1$ et une liaison C–H donne $-1$. Une liaison C=O compte pour deux liaisons C–O. Cette méthode permet de repérer une oxydation même avec un nombre d’atomes d’oxygène constant.

### Q6

> [!INDICATION]
> Développer le nom « diméthylsulfoxyde » en structure de Lewis. Repérer dans le schéma le réactif qui active le sulfoxyde.

> [!INDICATION]
> Pour justifier le rôle chimique du DMSO, suivre le devenir de son groupe S–O pendant la transformation de l’alcool.

#### Solution

**B.1.2** — Le diméthylsulfoxyde s’écrit $\mathrm{CH_3-S(=O)-CH_3}$. La forme polarisée $\mathrm{(CH_3)_2S^+-O^-}$ rend compte de la polarisation de la liaison S–O. Dans l’oxydation de Parikh–Doering, le complexe $\mathrm{SO_3}$–pyridine active le DMSO. Un intermédiaire alcoxysulfonium se forme avec l’alcool, puis donne l’aldéhyde en milieu basique. Le **DMSO joue le rôle d’oxydant** et se réduit en sulfure de diméthyle. Il fait aussi partie du mélange de solvants.

Dans la représentation à liaison S–O simple, la charge positive est portée par S et la charge négative par O. Le fragment activé fournit un site électrophile au soufre sur lequel l’oxygène de l’alcool s’engage. La triéthylamine intervient dans les transferts de protons qui permettent de terminer l’oxydation.

### Q7

> [!INDICATION]
> Chercher un oxydant ménagé d’alcool primaire et un milieu qui limite l’hydratation de l’aldéhyde. Préciser le solvant et la température.

#### Solution

**B.1.3** — On peut employer le **périodinane de Dess–Martin dans le dichlorométhane anhydre**, à température ambiante. Cette oxydation douce transforme l’alcool primaire en aldéhyde. Les conditions anhydres limitent la formation de l’hydrate de l’aldéhyde et donc sa suroxydation en acide.

> [!METHODE]
> Pour choisir les conditions, vérifier séparément la transformation souhaitée et la stabilité des autres fonctions. Dans 1, le groupe THP est sensible à un milieu fortement acide et la lactone peut être hydrolysée.

### Q8

> [!INDICATION]
> Entourer le groupe phosphonate dans 3. Suivre le carbone de l’aldéhyde jusque dans la nouvelle double liaison.

#### Solution

**B.1.4 (seconde étape)** — Il s’agit d’une **oléfination de Horner–Wadsworth–Emmons**, variante de la réaction de Wittig. Le carbanion stabilisé issu du phosphonate 3 réagit avec l’aldéhyde 2. L’élimination du dérivé phosphaté donne la cétone $\alpha,\beta$-insaturée 4 dont la double liaison est $E$ sur le schéma.

Le rôle de la fonction phosphonate se lit sur le bilan atomique. Le carbone qui devient nucléophile dans 3 et le carbone de l’aldéhyde deviennent les deux carbones de la double liaison. Le carbonyle de 3 se retrouve dans la cétone conjuguée de 4.

### Q9

> [!INDICATION]
> Chercher le proton dont l’arrachement produit un anion délocalisé. Écrire la réaction acido-basique de l’ion hydrure.

#### Solution

**B.1.5** — NaH est l’**hydrure de sodium**. Il agit ici comme base forte. Il arrache un proton du méthylène situé entre le phosphonate et le carbonyle de 3, ce qui produit le nucléophile carboné avec dégagement de dihydrogène.

$$
\mathrm{H^-}+R{-}\mathrm{CH_2}{-}R'\longrightarrow\mathrm{H_2}+R{-}\overset{-}{\mathrm{CH}}{-}R'
$$

Dans cette écriture, les groupes $R$ et $R'$ représentent respectivement les fragments phosphonate et acyle.

### Q10

> [!INDICATION]
> Le descripteur $(S)$ porte sur le ligand. Relier cette information aux deux faces du carbonyle de 4.

#### Solution

**B.1.6 (troisième étape)** — Le $(S)$-BINOL est le **ligand chiral** du réducteur. Sa chiralité axiale est transmise à l’environnement de l’aluminium lors de la formation d’un hydrure d’aluminium modifié en présence d’éthanol. Le transfert d’hydrure est ainsi favorisé sur l’une des faces du carbonyle de la cétone 4.

Le BINOL, ou 1,1′-bi-2-naphtol, présente deux systèmes naphtyle dont la rotation relative est gênée. Dans l’hydrure d’aluminium modifié, l’environnement asymétrique détermine des énergies d’approche différentes pour les deux trajectoires d’attaque. Le substrat portant déjà des centres stéréogènes, ces approches conduisent à des alcools diastéréoisomères.

### Q11

> [!INDICATION]
> Séparer la formule en ses deux ions. Placer les hydrogènes autour du centre de l’anion, puis identifier la polarité de la liaison qui se rompt lors d’une réduction.

#### Solution

**B.1.7** — L’**hydrure de lithium et d’aluminium** est constitué de $\mathrm{Li^+}$ et de l’anion $\mathrm{[AlH_4]^-}$. Les quatre hydrogènes occupent les sommets d’un tétraèdre centré sur Al.

```text
              H
              |
Li⁺     [ H──Al╍╍╍H ]⁻
              ▲
              H
```

Le coin plein indique une liaison vers l’avant et la liaison hachurée une liaison vers l’arrière. Les liaisons Al–H polarisées permettent un transfert d’hydrure vers un carbone électrophile, par exemple celui d’un carbonyle. Après protonation de l’alcoolate formé, on obtient l’alcool. Le réactif réagit également avec l’eau en libérant du dihydrogène.

> [!METHODE]
> Sur un carbonyle, la flèche part de la liaison Al–H vers le carbone du groupe C=O pendant que les électrons de la liaison π se déplacent vers l’oxygène. Une protonation intervient ensuite lors du traitement. Ce mécanisme explique l’apparition d’une liaison C–H dans le produit.

### Q12

> [!INDICATION]
> Comparer les liaisons multiples de 4 et 5. Suivre en particulier le carbone qui devient stéréogène.

#### Solution

**B.1.8** — C’est une **réduction asymétrique et diastéréosélective** de la cétone 4 en alcool allylique secondaire 5. Le transfert d’hydrure est une addition 1,2 sur la cétone. La double liaison et la lactone sont conservées et un nouveau centre stéréogène se forme.

> [!METHODE]
> Une étude de sélectivité demande de préciser la fonction qui réagit, la position de l’addition et la stéréochimie du produit. Le dessin renseigne sur les trois points en montrant les fonctions conservées et l’orientation du nouvel OH.

### Q13

> [!INDICATION]
> Développer l’écriture topologique. Faire partir la numérotation du carbone de la fonction prioritaire.

#### Solution

**B.1.9 (huitième étape)** — Le composé 10 est $\mathrm{I{-}CH_2{-}CH_2{-}CH_2{-}C(=O){-}OCH_3}$. En comptant le carbone du carbonyle en position 1, c’est le **4-iodobutanoate de méthyle**.

### Q14

> [!INDICATION]
> Repérer la liaison entre le soufre et le groupe Ac de 9, puis le carbone lié à l’iode dans 10.

> [!INDICATION]
> Chercher dans le méthanol basique l’espèce capable de libérer un nucléophile soufré. Écrire un bilan par transformation.

#### Solution

**B.1.10** — En notant $R$ le squelette organique relié au soufre, la première réaction est une **méthanolyse du thioester**. Le bilan avec le méthanolate fait apparaître le thiolate et l’acétate de méthyle.

$$
R{-}\mathrm{SCOCH_3}+\mathrm{MeO^-}\longrightarrow R{-}\mathrm{S^-}+\mathrm{CH_3CO_2Me}
$$

Le thiolate subit ensuite une **$S_\mathrm{N}2$**, ou S-alkylation, avec 10.

$$
R{-}\mathrm{S^-}+\mathrm{I(CH_2)_3CO_2Me}\longrightarrow R{-}\mathrm{S}{-}\mathrm{(CH_2)_3CO_2Me}+\mathrm{I^-}
$$

Le schéma de 11 montre aussi la perte du groupe O–TMS de 9 et la régénération de l’alcool du cycle.

Le bilan de l’échange entre le thioester et le méthanol, écrit avant prise en compte de l’équilibre acido-basique du thiol, peut aussi se présenter sous la forme suivante.

$$
R{-}\mathrm{SCOCH_3}+\mathrm{CH_3OH}\longrightarrow R{-}\mathrm{SH}+\mathrm{CH_3CO_2Me}
$$

Dans le milieu basique, la forme thiolate est celle qui se comporte comme nucléophile lors de l’alkylation.

### Q15

> [!INDICATION]
> Pour la première réaction, partir du carbonyle et dessiner un intermédiaire tétraédrique.

> [!INDICATION]
> Dans la suivante, faire partir les flèches du nucléophile soufré vers un carbone porteur d’un bon groupe partant.

#### Solution

**B.1.11** — En milieu méthanolique basique, le méthanolate attaque le carbonyle du thioester. Les électrons de la liaison $\pi$ vont sur l’oxygène. L’intermédiaire tétraédrique $R{-}\mathrm{S}{-}\mathrm{C(O^-)(OMe)CH_3}$ reforme le carbonyle en expulsant $R{-}\mathrm{S^-}$. Le thiolate attaque alors par l’arrière le méthylène lié à I dans 10. La liaison C–S se forme pendant la rupture de C–I, ce qui donne **le thioéther**.

La déprotection concomitante de l’alcool s’explique par une attaque nucléophile au silicium du groupe TMS, suivie d’une rupture O–Si et d’une protonation de l’alcoolate.

> [!METHODE]
> Dessiner un intermédiaire tétraédrique si l’attaque se fait au carbone d’un dérivé d’acide carboxylique. Pour l’halogénure primaire, représenter la formation de C–S et la rupture de C–I sur une seule étape concertée. Le carbone qui reçoit S est un CH₂.

### Q16

> [!INDICATION]
> Comparer les groupes OTHP de 12 aux OH de la cible. Reconnaître la famille de protection sensible au traitement acide.

#### Solution

**B.1.12 (dixième étape)** — En milieu acide, les **deux éthers de tétrahydropyranyle sont clivés**. Ces acétals sont activés par protonation. La rupture de la liaison entre le carbone acétalique et l’oxygène de l’alcool protégé redonne les deux groupes OH de l’ONO-4819. La cétone et l’ester méthylique sont conservés.

Le carbone de l’acétal peut donner un intermédiaire oxocarbenium après protonation et départ de l’alcool. L’eau ou le méthanol présents peuvent le piéger. Le groupe THP est ainsi retiré sans modifier la configuration du carbone du substrat qui porte le OH.

## B.2 — Une synthèse récente

**Rappel de cours.** Protéger un alcool consiste à masquer temporairement sa réactivité sous une forme réversible. Il faut vérifier que la protection résiste aux étapes intermédiaires et que sa dépose conserve les autres fonctions. Pour une suite d’opérations, chaque étape commence avec la quantité obtenue à la précédente.

### Q17

> [!INDICATION]
> Construire un cycle saturé à six sommets avec un oxygène. Placer le groupe éthoxy de façon à former un motif acétal.

#### Solution

**B.2.1** — EtOTHP est le **2-éthoxyoxane**. Son cycle saturé comprend un oxygène, quatre méthylènes et un méthine adjacent à l’oxygène du cycle et porteur du groupe éthoxy.

```text
       O────CH(OCH₂CH₃)
      ╱       ╲
    CH₂       CH₂
      ╲       ╱
       CH₂──CH₂
```

> [!METHODE]
> Dans un éther THP, le même carbone est lié à l’oxygène du cycle et à celui du substituant exocyclique. Vérifier la position de ce motif pour passer de la structure acétalique générale au dessin demandé.

### Q18

> [!INDICATION]
> Lister les quatre substituants du carbone commun aux deux liaisons C–O du THP.

> [!INDICATION]
> Comparer les deux configurations de ce centre en gardant tous les centres du substrat fixes.

#### Solution

**B.2.2** — Le carbone acétalique de chaque groupe THP est lié à quatre substituants différents. Il porte H, l’oxygène endocyclique, l’oxygène de l’alcool protégé et un méthylène du cycle. **Il constitue un centre stéréogène supplémentaire.** Les deux configurations possibles à ce carbone donnent des diastéréoisomères lorsque la configuration du reste de la molécule est fixée et que celui-ci est déjà chiral. Deux THP peuvent ainsi donner jusqu’à quatre diastéréoisomères pour un même squelette stéréochimique.

> [!METHODE]
> Pour compter les isomères dus à la protection, fixer d’abord les configurations du substrat. Chaque nouveau centre indépendant peut doubler le nombre de possibilités. Des intermédiaires diastéréoisomères peuvent donner plusieurs séries de signaux de RMN et compliquer une purification.

### Q19

> [!INDICATION]
> Repérer BzO puis OTBS sur la figure. Développer ces abréviations et examiner la géométrie des atomes introduits.

#### Solution

**B.2.3** — Le **benzoyle** (Bz) protège l’alcool du cycle sous forme d’ester benzoïque dans 13 à 16. Après débenzoylation, les deux alcools de 17 sont protégés par des groupes **tert-butyldiméthylsilyle** (TBS) dans 18. Le carbone carbonylé du benzoyle est plan et le silicium du TBS porte deux méthyles identiques. Ces protections ne créent aucun centre stéréogène.

Le repérage des liaisons formées suffit pour justifier le résultat. La protection par benzoyle crée un motif O–CO–Ph. La protection par TBS crée un motif O–SiMe₂–tert-butyle. Dans les deux cas, la liaison C–O de l’alcool est conservée.

### Q20

> [!INDICATION]
> Identifier la liaison qui disparaît lorsque 21 perd ses protections. Mettre cette liaison en relation avec la nature fluorée du réactif.

#### Solution

**B.2.4** — L’**acide hexafluorosilicique aqueux** permet de cliver les éthers silylés dans 21. La forte affinité du silicium pour le fluor favorise la rupture des liaisons O–Si. La protonation de chaque groupe alcoxy restitue l’alcool correspondant. Le traitement restitue les deux OH en conservant l’ester méthylique.

### Q21

> [!INDICATION]
> Relier la quantité de matière récupérée après une étape à la quantité qui y entre.

> [!INDICATION]
> Repérer dans chaque schéma les rendements déjà groupés sur une même flèche.

#### Solution

**B.2.5** — Les étapes s’enchaînent avec une stœchiométrie 1:1 pour le squelette suivi. Le rendement global est le **produit des rendements successifs**, pris en fractions. Un rendement couvrant plusieurs opérations n’est compté qu’une fois. Les étapes indiquées quantitatives sont prises à 1.

$$
\eta_{\mathrm{global}}=\prod_i\eta_i
$$

Pour la voie partant de 13, les rendements du schéma donnent

$$
\eta_2=0{,}96\cdot 0{,}72\cdot 0{,}80\cdot 0{,}96\cdot 0{,}91\cdot 1\cdot 0{,}78\cdot 0{,}93\cdot 0{,}89.
$$

$$
\boxed{\eta_2\simeq 31\,\%}
$$

Pour la première voie, on multiplie $0{,}80$, $0{,}87$, $0{,}73$, $0{,}94$ et $0{,}77$, ce qui donne **environ $37\,\%$**.

On peut retrouver la multiplication en comparant chaque quantité isolée $n_i$ à celle qui entre dans l’étape $i$.

$$
n_i=\eta_i\,n_{i-1}
$$

La substitution successive de ces relations élimine les quantités intermédiaires. Respecter les regroupements écrits au-dessus des flèches est particulièrement important pour le rendement de 7 à 11 dans la première voie.

> [!PIEGE]
> Un rendement est rapporté au réactif engagé dans l’opération correspondante. L’addition des rendements mélangerait des dénominateurs différents.

### Q22

> [!INDICATION]
> Décompter dans 13 les atomes du cycle commun avant de compter la lactone, le benzoyle et la chaîne hydroxyméthyle.

> [!INDICATION]
> Convertir les grammes de 13 en moles, puis revenir à une masse après application du rendement.

#### Solution

**B.2.6** — Le composé 13 comporte cinq carbones dans le cyclopentane, deux carbones supplémentaires dans la lactone accolée, un carbone dans le groupe hydroxyméthyle et sept dans le benzoyle. Sa formule est $\mathrm{C_{15}H_{16}O_5}$.

$$
M_{13}=15M(\mathrm C)+16M(\mathrm H)+5M(\mathrm O)
$$

$$
M_{13}\simeq 276\ \mathrm{g\,mol^{-1}}
$$

La quantité de cible vaut $\eta_2$ fois la quantité de 13 engagée.

$$
m_{\mathrm{ONO}}=\eta_2\,m_{13}\frac{M_{\mathrm{ONO}}}{M_{13}}
$$

Avec le rendement de $31\,\%$ indiqué en note dans l’énoncé, le calcul donne $3{,}03\ \mathrm g$ avant arrondi.

$$
\boxed{m_{\mathrm{ONO}}\simeq 3{,}0\ \mathrm g}
$$

La quantité initiale de 13 est d’environ $21{,}7\ \mathrm{mmol}$. Pour un rendement de l’ordre de 31 %, il reste environ $6{,}7\ \mathrm{mmol}$ de cible. En partant du produit des pourcentages affichés sur les flèches, la masse intermédiaire calculée vaut $3{,}05\ \mathrm g$. L’écart de quelques centièmes de gramme vient de l’arrondi du rendement global.

## B.3 — Partie expérimentale

Cette partie se rapporte à la préparation de l’éther 46. Le paragraphe anglais donne les opérations et les données de 46. Les spectres imprimés en annexe sont ceux du réactif 45.

**Rappel de cours.** Une extraction transfère un soluté entre deux phases. Un lavage enlève des impuretés de la phase conservée et un desséchant fixe l’eau résiduelle de la phase organique. En RMN du proton, l’intégration d’un signal donne le nombre relatif d’hydrogènes qui y contribuent.

### Q23

> [!INDICATION]
> Découper le texte anglais à chaque nouvelle opération. Distinguer le traitement de la réaction de l’identification du produit.

#### Solution

**B.3.1** — **Éther méthylique de l’alcool 3-bromobenzylique (46).** Sous atmosphère d’argon, on ajoute l’hydroxyde de potassium et le sulfate de diméthyle à une solution de 45 dans le tétrahydrofurane, en contrôlant la température pendant l’addition. On chauffe le milieu à reflux, puis on le laisse refroidir à température ambiante. Le solvant est éliminé sous pression réduite.

On ajoute de l’eau et de l’éther méthyl-tert-butylique (MTBE) au résidu, puis on sépare la phase aqueuse. La phase organique est lavée à l’eau, puis avec une solution aqueuse de chlorure de sodium. Elle est séchée sur sulfate de magnésium anhydre. L’évaporation du solvant fournit 46 sous forme d’huile jaune, sans purification supplémentaire.

> [!METHODE]
> « Removed under reduced pressure » indique une évaporation sous pression réduite. « The aqueous layer was separated » désigne la séparation des phases. « Dried over » introduit un agent de séchage de la phase organique. Ces trois expressions décrivent des opérations distinctes.

### Q24

> [!INDICATION]
> Suivre le groupement transféré du sulfate de diméthyle à l’alcool. Équilibrer aussi le devenir de KOH et du groupe partant.

#### Solution

**B.3.2** — Soit Ar le groupe 3-bromophényle. La potasse permet la formation de l’alcoolate benzylique. Le transfert d’un méthyle du sulfate de diméthyle par $S_\mathrm{N}2$ conduit à **l’éther méthylique**.

$$
\mathrm{ArCH_2OH}+\mathrm{(CH_3O)_2SO_2}+\mathrm{KOH}\longrightarrow\mathrm{ArCH_2OCH_3}+\mathrm{CH_3OSO_3K}+\mathrm{H_2O}
$$

Le doublet de l’alcoolate attaque un carbone méthylique du sulfate de diméthyle. La liaison entre ce carbone et l’oxygène du sulfate se rompt pour former l’ion méthylsulfate. Le motif Ar–CH₂–O du réactif reste dans le produit.

### Q25

> [!INDICATION]
> Calculer les masses molaires des deux composés organiques à partir de leurs formules.

> [!INDICATION]
> Identifier le réactif limitant avec les quantités du protocole, puis rapporter la masse isolée à la masse maximale.

#### Solution

**B.3.3** — L’alcool 45 a pour formule $\mathrm{C_7H_7BrO}$ et l’éther 46 pour formule $\mathrm{C_8H_9BrO}$.

$$
M_{45}=7M(\mathrm C)+7M(\mathrm H)+M(\mathrm{Br})+M(\mathrm O)
$$

$$
M_{45}=186{,}97\ \mathrm{g\,mol^{-1}}
$$

$$
M_{46}=8M(\mathrm C)+9M(\mathrm H)+M(\mathrm{Br})+M(\mathrm O)
$$

$$
M_{46}=200{,}99\ \mathrm{g\,mol^{-1}}
$$

L’alcool est limitant. On compare les quantités de matière, les coefficients stœchiométriques des réactifs étant tous égaux à 1.

$$
n_{45}=\frac{m_{45}}{M_{45}}
$$

On engage environ $19{,}0\ \mathrm{mol}$ d’alcool, contre $28{,}1\ \mathrm{mol}$ de sulfate de diméthyle et $57{,}1\ \mathrm{mol}$ de potasse d’après les quantités annoncées. Une mole de 45 fournit au plus une mole de 46.

$$
m_{46,\mathrm{th}}=m_{45}\frac{M_{46}}{M_{45}}
$$

$$
m_{46,\mathrm{th}}\simeq 3{,}83\ \mathrm{kg}
$$

$$
\eta=\frac{m_{46,\text{isolé}}\,M_{45}}{m_{45}\,M_{46}}
$$

En conservant les chiffres intermédiaires jusqu’au rapport final, on obtient

$$
\boxed{\eta\simeq 92{,}2\,\%}.
$$

En gardant les unités de masse identiques pour 45 et 46, on peut faire l’application numérique par deux rapports sans convertir les kilogrammes en grammes.

$$
\eta\simeq\frac{3{,}53}{3{,}56}\frac{186{,}97}{200{,}99}
$$

Le premier rapport est proche de 1. Le second, proche de 0,93, traduit la masse molaire plus grande du produit. C’est ce second facteur qui explique qu’une masse isolée proche de la masse engagée corresponde à un rendement inférieur à 100 %.

### Q26

> [!INDICATION]
> Pour chaque fiche de l’annexe, associer le danger à une voie d’exposition, une source d’inflammation ou une opération à contrôler.

#### Solution

**B.3.4** — Le sulfate de diméthyle est très toxique par inhalation, corrosif et cancérogène. Le manipuler sous enceinte ventilée avec transfert confiné, lunettes, blouse et gants choisis pour résister au produit. La potasse est corrosive et exige aussi de prévenir les projections. L’addition doit être contrôlée et le milieu maintenu sous la limite de température indiquée.

Le THF et le MTBE sont très inflammables. Utiliser une chauffe électrique régulée et écarter flammes et étincelles. Avant de chauffer ou de concentrer le THF, vérifier l’absence de peroxydes dangereux. Le réfrigérant doit être alimenté et le montage sous argon doit garder une sortie de gaz. Refroidir le milieu avant le traitement.

### Q27

> [!INDICATION]
> Choisir explicitement la base du pourcentage. Écrire la masse de solution comme somme des masses du sel et de l’eau.

#### Solution

**B.3.5** — En prenant $20\,\%$ comme un **pourcentage massique**, dissoudre $20\ \mathrm g$ de NaCl dans $80\ \mathrm g$ d’eau donne $100\ \mathrm g$ de solution. Pour préparer à la masse un volume déterminé de solution, il faut connaître sa masse volumique à la température de préparation.

Si l’on fixe un volume final $V$, une fois la masse volumique $\rho$ connue, la masse de NaCl à peser est

$$
m_{\mathrm{NaCl}}=0{,}20\,\rho V.
$$

La masse d’eau complète la masse totale $\rho V$. La masse volumique de la solution dépend de la concentration en sel.

### Q28

> [!INDICATION]
> Suivre sur un croquis le trajet des vapeurs et celui de l’eau de refroidissement.

> [!INDICATION]
> Prendre dans l’annexe la donnée qui règle la température du liquide au reflux à pression atmosphérique.

#### Solution

**B.3.6** — Le montage comporte un ballon agité, un système de chauffage et un réfrigérant vertical. Le réfrigérant renvoie les vapeurs condensées vers le ballon. L’eau de refroidissement entre en bas et ressort en haut. En tête, l’adaptateur sous argon garde une évacuation sans mise en pression.

```text
                  Argon et évacuation du gaz
                            │
Sortie d’eau  ←──┌──────────┴───────────┐
                 │ Réfrigérant vertical │
Entrée d’eau  ──→└──────────┬───────────┘
                            │   ↓ condensat
                       Ballon agité
                       Chauffe-ballon
```

Au reflux, la température du liquide est la température d’ébullition du milieu. Avec le THF comme solvant principal à pression atmosphérique, elle est **voisine de $66\,^\circ\mathrm C$**.

> [!PIEGE]
> La température prescrite lors de l’ajout est un paramètre du contrôle de l’addition. Pour la phase de reflux, c’est l’équilibre liquide-vapeur du solvant au voisinage de la pression atmosphérique qui fixe la température du ballon.

### Q29

> [!INDICATION]
> Tracer la ligne de dépôt et le front. Placer les deux références et le co-dépôt à partir des fractions de la hauteur parcourue.

#### Solution

**B.3.7** — En prenant le front à la hauteur normalisée 1, on place les taches de 45 à $0{,}20$ et celles de 46 à $0{,}80$. Le co-dépôt des références montre les deux taches.

| Hauteur | 45 seul | Co-dépôt 45 + 46 | 46 seul |
| --- | :---: | :---: | :---: |
| $1{,}00$ (front de l’éluant) | ─ | ─ | ─ |
| $0{,}80$ | | ● | ● |
| $0{,}20$ | ● | ● | |
| $0$ (ligne de dépôt) | ─ | ─ | ─ |

À conversion totale, le brut réactionnel donne, pour ces deux espèces, **seulement la tache à $R_f=0{,}80$**.

Le rapport frontal est une grandeur sans unité. Mesurer les deux distances à partir de la même ligne de dépôt.

$$
R_f=\frac{d_{\mathrm{tache}}}{d_{\mathrm{front}}}
$$

Sur une silice polaire, l’alcool de départ peut former des liaisons hydrogène avec la surface. Sa plus forte rétention est cohérente avec l’ordre des rapports frontaux donnés.

### Q30

> [!INDICATION]
> Comparer les indices de la présence d’un OH dans les spectres du réactif et dans les données de 46.

> [!INDICATION]
> Attribuer les intégrations et compter les carbones liés à O. Pour la masse, tenir compte des deux isotopes courants du brome.

#### Solution

**B.3.8** — Le produit attendu est **$\mathrm{(3{-}BrC_6H_4)CH_2OCH_3}$**. La transformation conserve le noyau bromé et méthyle l’oxygène de l’alcool.

- En IR, l’alcool de départ présente une large bande O–H vers $3300\ \mathrm{cm^{-1}}$. Elle n’est plus rapportée pour 46, dont les bandes à $1197$ et $1108\ \mathrm{cm^{-1}}$ sont compatibles avec les vibrations C–O d’un éther.
- En RMN du proton, les deux groupes de multiplets entre 7,12 et 7,55 ppm intègrent pour quatre hydrogènes aromatiques. Le singulet à 4,41 ppm correspond aux deux protons de $\mathrm{ArCH_2O}$. Celui à 3,40 ppm, d’intégration 3 H, correspond à $\mathrm{OCH_3}$. Le signal échangeable de l’alcool de départ laisse place à ce singulet du méthoxy.
- En RMN du carbone 13, six déplacements sont aromatiques. Le signal du carbone benzylique, vers 64 ppm dans 45, se trouve à 73,8 ppm dans 46. Un second carbone lié à l’oxygène apparaît à 58,3 ppm et correspond au méthoxy.
- En masse FAB positive, une molécule monobromée de cette formule donne pour $[\mathrm{M+H}]^+$ deux pics nominaux à 201 et 203, d’intensités comparables, dus aux isotopes 79 et 81 du brome. Le $m/z$ 202 annoncé est proche de la masse moyenne protonée arrondie. Une valeur isolée à 202 ne décrit pas le doublet isotopique.

> [!METHODE]
> Pour prévoir des pics de masse, calculer la masse nominale de chaque composition isotopique, puis ajouter celle du proton dans ce mode d’ionisation. Le remplacement d’un brome 79 par un brome 81 décale le signal de deux unités.

## B.4 — Analyses chromatographiques

**Rappel de cours.** En chromatographie, le temps de rétention se mesure du moment de l’injection jusqu’au passage du maximum du pic. En phase inverse, un gradient qui augmente la proportion de solvant organique facilite l’élution des composés retenus par la phase stationnaire hydrophobe.

### Q31

> [!INDICATION]
> Identifier les deux phases et expliquer comment une différence d’affinité se manifeste pendant la migration.

#### Solution

**B.4.1** — Une chromatographie sépare les constituants d’un mélange par entraînement dans une **phase mobile** au contact d’une **phase stationnaire**. Leurs affinités différentes pour les deux phases entraînent des vitesses de migration différentes. Les constituants séparés peuvent ensuite être détectés.

Le déplacement est d’autant plus lent que le composé passe une fraction importante du temps au contact de la phase stationnaire. Deux constituants qui ont des affinités proches peuvent sortir à des temps voisins et donner des pics mal résolus.

### Q32

> [!INDICATION]
> Choisir une méthode et préciser le support, la phase mobile, son mode de déplacement et la manière d’observer la séparation.

#### Solution

**B.4.2** — En **chromatographie sur couche mince** (CCM), on dépose l’échantillon sur une plaque recouverte d’une phase stationnaire, telle que la silice. L’éluant liquide monte par capillarité et entraîne les constituants à des hauteurs différentes. On révèle les taches après élution et on rapporte leurs distances de migration à celle du front de l’éluant.

### Q33

> [!INDICATION]
> Développer le sigle anglais, puis traduire l’expression entière en français.

#### Solution

**B.4.3** — HPLC signifie **High-Performance Liquid Chromatography**, soit **chromatographie liquide à haute performance**. Une pompe fait circuler l’éluant sous pression dans une colonne contenant une phase stationnaire finement divisée.

### Q34

> [!INDICATION]
> Partir des deux réservoirs de solvants. Placer ensuite l’entrée de l’échantillon, l’organe qui sépare et l’organe de mesure.

> [!INDICATION]
> Tracer aussi le parcours du signal après la détection.

#### Solution

**B.4.4** — Pour l’analyse en gradient, deux voies amènent les solvants à un mélangeur. L’injecteur introduit l’échantillon dans le flux sous pression. La colonne sépare les espèces et le détecteur fournit le signal enregistré.

```text
Solvant A → Pompe A ─┐
                     ├→ Mélangeur → Injecteur → Colonne C18 → Détecteur UV → Effluent
Solvant B → Pompe B ─┘

Détecteur UV ── signal ──→ Acquisition → Chromatogramme
```

> [!METHODE]
> Tracer d’abord le circuit du liquide, puis suivre la grandeur mesurée. Le chromatogramme donne le signal du détecteur au cours du temps à partir de l’injection. Le gradient est produit en amont pour que l’éluant qui traverse la colonne ait la composition programmée.

### Q35

> [!INDICATION]
> La valeur en nanomètres désigne la longueur d’onde d’une mesure optique. Situer cette valeur dans le spectre.

#### Solution

**B.4.5** — C’est une **détection spectrophotométrique par absorbance UV** à $210\ \mathrm{nm}$.

### Q36

> [!INDICATION]
> Utiliser la loi qui relie l’absorbance à la concentration. Repérer un chromophore de l’ONO-4819.

#### Solution

**B.4.6** — L’éluat traverse une cellule optique et le détecteur compare l’intensité à celle du fond dû à l’éluant. À longueur d’onde fixée, dans le domaine de validité de Beer–Lambert, l’absorbance du soluté vaut

$$
A(\lambda)=\varepsilon(\lambda)\,\ell\,c.
$$

Le signal augmente au passage d’un composé absorbant et forme un pic en fonction du temps. À **$210\ \mathrm{nm}$**, le noyau aromatique de l’ONO-4819 absorbe dans l’UV, ce qui permet de suivre son passage à 31 min dans les conditions données.

La cellule contenant l’éluat transmet une intensité $I$ que l’appareil compare à une référence $I_0$. On définit l’absorbance correspondante par

$$
A=\log_{10}\!\left(\frac{I_0}{I}\right).
$$

Une mesure à longueur d’onde fixe est utilisable quand la molécule absorbe suffisamment et que le fond de l’éluant permet de suivre la variation à l’arrivée du soluté.

### Q37

> [!INDICATION]
> Calculer les fractions d’eau et de méthanol présentes dans l’éluant à partir de la part du mélange A.

#### Solution

**B.4.7** — La phase A est composée à $90\,\%$ d’eau et à $10\,\%$ de méthanol. La proportion de B, l’acétonitrile, augmente au cours du gradient.

| Temps | Eau | Méthanol | Acétonitrile |
| --- | ---: | ---: | ---: |
| 0 min | 72 % | 8 % | 20 % |
| 80 min | 49,5 % | 5,5 % | 45 % |

L’éluant **devient moins polaire**, car la fraction aqueuse diminue au profit de l’acétonitrile.

> [!METHODE]
> Le pourcentage d’eau dans A reste fixé. Pour connaître la part d’eau dans l’éluant total, multiplier cette fraction par la part de A à chaque instant. Appliquer le même raisonnement au méthanol.

### Q38

> [!INDICATION]
> Développer la signification de C18. Comparer l’affinité d’un soluté hydrophobe et d’un soluté ionique pour un environnement riche en chaînes alkyles.

#### Solution

**B.4.8** — La phase stationnaire de type C18 est constituée de chaînes octadécyles greffées sur un support de silice. Elle est **hydrophobe**. En phase inverse, les solutés les plus hydrophobes interagissent davantage avec les chaînes alkyles et restent plus longtemps dans la colonne. Les solutés plus polaires, notamment ionisés, sont en général davantage solvatés par la phase mobile et sortent plus tôt.

> [!METHODE]
> En phase inverse, retenir que la surface greffée fournit un environnement moins polaire que l’éluant initial. Pour prévoir l’ordre d’élution, examiner les fonctions polaires et l’état de protonation des solutés avec leur squelette hydrophobe.

### Q39

> [!INDICATION]
> Distinguer ce qui modifie les équilibres de partage de ce qui modifie la vitesse de passage.

> [!INDICATION]
> Pour chaque réglage, réfléchir à la fois à l’espacement des pics et à leur largeur.

#### Solution

**B.4.9** — Trois réglages permettent de modifier la séparation avec la même colonne.

- **Composition et pente du gradient.** Augmenter la fraction organique accroît généralement la force éluante sur C18, diminue les temps de rétention et peut rapprocher certains pics. Modifier la pente change leur espacement et peut améliorer leur résolution.
- **Débit de l’éluant.** Un débit plus élevé diminue généralement les temps mesurés. L’efficacité de la colonne et donc la largeur des pics dépendent du débit, avec un optimum entre diffusion longitudinale et transfert de matière.
- **Température de la colonne.** Elle modifie la viscosité, les transferts et les équilibres de partage. La rétention diminue souvent quand la température augmente. La sélectivité peut évoluer différemment selon les paires de solutés.

Soient deux pics dont les temps de rétention sont $t_{R,1}$ et $t_{R,2}$. On note $w_1$ et $w_2$ leurs largeurs à la base. Leur résolution s’exprime par

$$
R_s=\frac{2(t_{R,2}-t_{R,1})}{w_1+w_2}.
$$

Un réglage peut améliorer la résolution en éloignant les centres ou en réduisant les largeurs. L’examen des seuls temps de rétention ne suffit donc pas à prévoir l’amélioration.

## Seconde partie — Autour de la synthèse

**C — Distillation des solvants**

**C.1 — Élimination de l’eau par distillation du THF**

**Rappel de cours.** À pression constante, la courbe d’ébullition indique le début de vaporisation d’un liquide de composition donnée. La courbe de rosée indique le début de condensation d’une vapeur. Une horizontale de la zone diphasée associe les compositions de deux phases qui coexistent à la même température.

### Q40

> [!INDICATION]
> Partir du nom du furane. Interpréter le préfixe tétrahydro en comptant les hydrogènes ajoutés.

#### Solution

**C.1.1** — THF signifie **tétrahydrofurane**. C’est un éther cyclique à cinq chaînons, l’oxolane, de formule $\mathrm{C_4H_8O}$.

### Q41

> [!INDICATION]
> Chercher la condition sur les compositions des deux phases qui empêche le liquide de changer de composition pendant la vaporisation.

#### Solution

**C.1.2** — À pression donnée, un azéotrope est un mélange dont **le liquide et la vapeur à l’équilibre ont la même composition**. Il bout à température constante à cette pression sans modifier la composition du liquide restant.

### Q42

> [!INDICATION]
> Placer les deux corps purs et le point où les compositions des phases coïncident. Choisir une abscisse cohérente avec le pourcentage de l’énoncé.

> [!INDICATION]
> Faire passer les deux courbes par les trois points particuliers. Identifier les domaines à partir de la phase stable à basse température.

#### Solution

**C.1.3** — On place en abscisse la fraction massique d’eau et en ordonnée la température à pression constante. Les courbes d’ébullition et de rosée se rejoignent aux points purs et au **minimum azéotropique à $64\,^\circ\mathrm C$**, pour une fraction massique d’eau de $0{,}067$. Les points purs sont le THF à $66\,^\circ\mathrm C$ et l’eau à $100\,^\circ\mathrm C$, à pression atmosphérique.

```text
T (°C)
↑
│                                                           ● Eau
│                                            ··············´╱
│                                ···········´             ╱
│                       ········´                     ___╱
│                 ·····´                         ____╱
│ ● THF         ·´                         _____╱
│  ╲···       ·´                   _______╱
│   ╲__···  ·´             _______╱
│      ╲___●______________╱
└─┬────────┬────────────────────────────────────────────────┬─→ w(eau)
  0      0,067                                              1
```

Le dessin est hors échelle. La courbe supérieure, en pointillés, est la **courbe de rosée**. Au-dessus, le système est vapeur. La courbe inférieure, en trait plein, est la **courbe d’ébullition**. Au-dessous, le système est liquide. Entre les courbes, les deux phases coexistent.

> [!METHODE]
> Tracer une horizontale entre la courbe d’ébullition et la courbe de rosée. À température fixée, son intersection avec la courbe d’ébullition donne la composition de la phase liquide. Celle avec la courbe de rosée donne la composition de la phase vapeur. Au minimum, les deux projections sur l’axe des compositions coïncident.

### Q43

> [!INDICATION]
> Choisir sur la branche riche en THF la composition du liquide humide. À sa température d’ébullition, lire horizontalement la composition de la vapeur.

#### Solution

**C.1.4** — Du côté riche en THF, la vapeur en équilibre est plus riche en eau que le liquide. Une horizontale dans le domaine diphasé atteint en effet la courbe de rosée plus près de l’azéotrope que la courbe d’ébullition. La vapeur entraîne donc de l’eau avec le THF. **Une simple distillation d’un THF humide ne fournit pas de THF anhydre comme distillat.** Le résidu peut s’enrichir en THF pendant l’élimination des fractions les plus volatiles.

> [!PIEGE]
> Préciser quelle fraction on cherche à récupérer. Du côté riche en THF, enlever une vapeur relativement riche en eau appauvrit le liquide restant en eau. Le liquide restant et le condensat recueilli ont alors des compositions différentes.

### Q44

> [!INDICATION]
> Écrire les demi-équations du métal et de l’eau en milieu basique. Comparer les potentiels des couples pour choisir les sens.

#### Solution

**C.1.5** — Le potentiel standard très négatif du couple $\mathrm{Na^+/Na}$ permet au sodium de réduire l’eau en dihydrogène. À titre de comparaison, le couple $\mathrm{H_2O/H_2}$ en milieu aqueux alcalin standard est à environ $-0{,}83\ \mathrm V$, au-dessus des $-2{,}71\ \mathrm V$ du couple du sodium.

$$
2\,\mathrm{Na(s)}+2\,\mathrm{H_2O}\longrightarrow 2\,\mathrm{NaOH}+\mathrm{H_2(g)}
$$

L’eau est ainsi **consommée chimiquement**. L’hydroxyde reste dans le ballon et le THF est récupéré par distillation.

Le métal fournit les électrons selon la demi-équation d’oxydation suivante.

$$
\mathrm{Na(s)}\longrightarrow\mathrm{Na^+}+\mathrm{e^-}
$$

La réduction de l’eau consomme deux électrons par molécule de dihydrogène formée.

$$
2\,\mathrm{H_2O}+2\,\mathrm{e^-}\longrightarrow\mathrm{H_2(g)}+2\,\mathrm{OH^-}
$$

On prend donc deux fois la demi-équation du sodium dans le bilan. La comparaison de potentiels aqueux guide le sens de la réaction.

### Q45

> [!INDICATION]
> S’aider du squelette tétraphénylé du produit indiqué après couplage. Retrouver les substituants portés par chacun des carbones issus du carbonyle.

#### Solution

**C.1.6** — La **benzophénone** est la diphénylméthanone. Le carbone du carbonyle est lié à deux phényles.

$$
\boxed{\mathrm{C_6H_5{-}C(=O){-}C_6H_5}}
$$

Le produit de couplage décrit dans l’énoncé compte deux carbones centraux portant chacun deux phényles. En remontant au carbonyle qui fournit chaque carbone central, on retrouve la substitution de la benzophénone. Le nom « phényléthanone » de la note désigne l’acétophénone.

### Q46

> [!INDICATION]
> Relier l’écart entre deux niveaux électroniques à l’énergie d’un photon. Interpréter la couleur à partir de la lumière qui traverse l’échantillon.

#### Solution

**C.1.7** — Le radical-anion possède des niveaux électroniques différents de ceux de la cétone neutre. Il absorbe des photons dont l’énergie correspond à une transition électronique.

$$
\Delta E=\frac{hc}{\lambda}
$$

Au moins une bande d’absorption se trouve dans le visible. La lumière transmise est appauvrie dans les longueurs d’onde absorbées et apparaît **bleu-violet**.

> [!METHODE]
> Une espèce peut absorber dans plusieurs domaines. La couleur observée en transmission renseigne sur la partie visible que l’échantillon laisse passer. Un aspect bleu-violet est compatible avec une absorption importante dans les couleurs complémentaires.

### Q47

> [!INDICATION]
> Comparer l’aspect du milieu quand le radical-anion peut persister et quand il réagit. Relier cet aspect aux impuretés oxydantes ou protiques.

#### Solution

**C.1.8** — La benzophénone sert d’**indicateur visuel**. Le radical-anion cétyle bleu-violet persiste quand le milieu reste suffisamment réducteur et que les traces d’eau et de dioxygène, susceptibles de le détruire, ont été suffisamment consommées. La persistance de cette couleur indique qualitativement l’état de séchage.

Le radical-anion résulte d’un transfert d’un électron à la cétone. Il peut être protoné par une impureté protique ou céder un électron à un oxydant. Le changement de couleur signale donc une modification de l’état chimique du milieu. Le dosage de la partie suivante fournit, lui, une masse d’eau.

### Q48

> [!INDICATION]
> Relier l’exposition à l’air à la réaction d’un éther avec le dioxygène. Identifier la famille de produits instables rappelée dans la fiche du THF.

#### Solution

**C.1.9** — En présence de dioxygène, le THF peut s’auto-oxyder en **hydroperoxydes et peroxydes organiques**, l’exposition à la lumière pouvant favoriser l’amorçage. Ces produits sont instables. Leur contact avec un réducteur aussi fort que le sodium peut entraîner une réduction et une décomposition fortement exothermiques.

## C.2 — Dosage de l’eau (méthode de Karl-Fischer)

**Rappel de cours.** Un bilan d’oxydoréduction échange autant d’électrons à l’oxydation qu’à la réduction. L’électrolyse permet de convertir une charge mesurée en quantité de matière d’électrons. Une teneur massique en ppm est la fraction massique rapportée au million.

### Q49

> [!INDICATION]
> Suivre les degrés d’oxydation du soufre et de l’iode. Équilibrer les hydrogènes et les oxygènes avec les produits acides imposés.

#### Solution

**C.2.1** — Dans le bilan formel demandé, le soufre du dioxyde de soufre passe du degré $+\mathrm{IV}$ au degré $+\mathrm{VI}$ et le diiode est réduit en iodure.

$$
\boxed{\mathrm{I_2}+\mathrm{SO_2}+2\,\mathrm{H_2O}\longrightarrow\mathrm{H_2SO_4}+2\,\mathrm{HI}}
$$

Pour retrouver les coefficients, le passage de S(IV) à S(VI) libère deux électrons. La transformation d’une molécule de diiode en deux ions iodure les consomme. Deux molécules d’eau apportent les deux oxygènes supplémentaires du sulfate et les quatre hydrogènes des produits acides.

> [!PIEGE]
> La stœchiométrie de ce bilan formel dépend des produits imposés. Dans un réactif de Karl-Fischer alcoolique usuel, le produit soufré est un alkylsulfate et la consommation usuelle est d’une mole d’eau par mole de diiode. Ici l’appareil fournit directement la masse d’eau utilisée dans le calcul.

### Q50

> [!INDICATION]
> Dessiner la pyridine et localiser le doublet utilisable sur l’azote. Examiner le devenir des acides dans ce milieu.

#### Solution

**C.2.2** — La pyridine est une **base**. Son doublet libre sur l’azote capte les protons des acides formés en donnant des ions pyridinium. Ce piégeage favorise le sens direct du bilan et maintient le milieu à une acidité compatible avec le dosage.

$$
\mathrm{C_5H_5N}+\mathrm{H^+}\longrightarrow\mathrm{C_5H_5NH^+}
$$

> [!METHODE]
> Le doublet de l’azote appartient à une orbitale extérieure au système π aromatique. Le transfert d’un proton sur ce doublet forme l’ion pyridinium en conservant l’aromaticité.

### Q51

> [!INDICATION]
> Comparer une mesure d’un très petit volume versé à une mesure de charge. Écrire le lien entre électrons et moles de diiode pour la voie électrique.

#### Solution

**C.2.3** — Pour doser des **traces d’eau dans le THF**, la méthode **coulométrique** est préférable. Elle produit le diiode au fur et à mesure et détermine sa quantité à partir de la charge électrique passée. Pour un rendement faradique unité, la loi de Faraday donne

$$
n(\mathrm{I_2})=\frac{Q}{2F}.
$$

On évite ainsi la préparation d’un titrant iodé de concentration exactement connue et la mesure d’un très petit volume versé.

La charge $Q$ est l’intégrale du courant pendant la génération du titrant. Si le courant est constant, elle vaut

$$
Q=I\,\Delta t.
$$

Il faut ensuite utiliser la stœchiométrie du réactif de dosage pour passer de la quantité de diiode à celle de l’eau. Les mesures de très faibles teneurs sont particulièrement sensibles à l’humidité déjà présente dans la cellule.

### Q52

> [!INDICATION]
> Écrire la demi-équation des iodures. Utiliser le sens des électrons pour nommer l’électrode.

#### Solution

**C.2.4** — Le diiode se forme à **l’anode**, électrode génératrice positive où les iodures sont oxydés.

$$
\boxed{2\,\mathrm{I^-}\longrightarrow\mathrm{I_2}+2\,\mathrm{e^-}}
$$

> [!METHODE]
> L’anode est le lieu d’une oxydation. Dans une cellule d’électrolyse, elle est reliée à la borne positive du générateur qui retire les électrons.

### Q53

> [!INDICATION]
> Chercher une réduction qui transforme une espèce protonée en un gaz. Utiliser la convention aqueuse suggérée par la note de l’énoncé.

#### Solution

**C.2.5** — À la **cathode**, le dégagement est du **dihydrogène**. Il résulte de la réduction d’espèces donneuses de protons, représentées par $\mathrm{H^+}$ dans le modèle aqueux de l’énoncé.

$$
\boxed{2\,\mathrm{H^+}+2\,\mathrm{e^-}\longrightarrow\mathrm{H_2(g)}}
$$

Le même bilan peut être écrit avec un donneur de protons du milieu, par exemple un ion pyridinium en présence de pyridine.

$$
2\,\mathrm{PyH^+}+2\,\mathrm{e^-}\longrightarrow\mathrm{H_2}+2\,\mathrm{Py}
$$

### Q54

> [!INDICATION]
> Chercher un dispositif de prélèvement à faible volume ou une mesure de masse. Identifier la donnée de l’annexe permettant de passer de l’une à l’autre.

#### Solution

**C.2.6** — On peut employer une seringue étanche et étalonnée. On peut aussi **peser la seringue avant et après l’injection**. La différence des masses donne la masse injectée, que l’on convertit avec la masse volumique du THF à la température de prélèvement.

$$
V_{\mathrm{inj}}=\frac{m_{\text{seringue, avant}}-m_{\text{seringue, après}}}{\rho_{\mathrm{THF}}}
$$

> [!METHODE]
> La différence de deux pesées élimine la tare de la seringue. Une seringue étanche réduit le biais dû à l’évaporation d’un solvant volatil et limite le contact avec l’humidité de l’air.

### Q55

> [!INDICATION]
> Convertir les nanogrammes d’eau et les microlitres de THF dans des unités compatibles avec la masse volumique.

> [!INDICATION]
> Écrire le rapport massique d’abord en grammes par gramme, puis appliquer le facteur de conversion en ppm.

#### Solution

**C.2.7** — Avec la masse volumique du THF donnée en annexe, $\rho_{\mathrm{THF}}\simeq 0{,}887\ \mathrm{g\,mL^{-1}}$, la masse de cet échantillon très dilué en eau vaut

$$
m_{\text{éch}}\simeq \rho_{\mathrm{THF}}\,V_{\text{éch}}.
$$

Avec $V_{\text{éch}}=0{,}386\ \mathrm{mL}$, cette masse vaut environ $0{,}3424\ \mathrm g$ en gardant un chiffre de calcul supplémentaire. La masse d’eau indiquée vaut $1{,}71745\times 10^{-4}\ \mathrm g$. En ppm massiques, le résultat s’écrit

$$
w_{\mathrm{ppm}}=10^6\frac{m_{\mathrm{eau}}}{m_{\text{éch}}}.
$$

$$
\boxed{w_{\mathrm{ppm}}\simeq 502\ \mathrm{ppm}}
$$

On peut calculer directement en microgrammes d’eau par gramme de solution, puisque $1\ \mathrm{\mu g}$ par gramme représente 1 ppm massique. Les $171\,745\ \mathrm{ng}$ correspondent à $171{,}745\ \mathrm{\mu g}$ d’eau. Diviser ce nombre par environ $0{,}3424\ \mathrm g$ de solution donne la même valeur.

### Q56

> [!INDICATION]
> Exprimer la teneur commerciale dans la même unité que la mesure. Examiner ce que la comparaison permet de dire sur la qualité du distillat.

#### Solution

**C.2.8** — La teneur annoncée pour le THF commercial, $0{,}02\,\%$ en masse, correspond à $200\ \mathrm{ppm}$. L’échantillon distillé contient **environ 2,5 fois plus d’eau que cette valeur de référence**. Le séchage n’a donc pas donné la qualité attendue dans cet essai. La teneur initiale du lot et les conditions de prélèvement permettraient de distinguer un séchage insuffisant d’une reprise d’humidité.

> [!PIEGE]
> La conversion d’un pourcentage en ppm se fait en multipliant la valeur du pourcentage par $10^4$. Le contrôle ici porte sur la comparaison avec la teneur commerciale annoncée. L’efficacité du traitement sur ce lot serait mesurée en comparant deux dosages, avant et après traitement.

## Bilan

- **Structure et stéréochimie (Q1 à Q4, Q10 à Q12, Q17 à Q20).** Savoir dénombrer les atomes d’une formule topologique et classer les substituants CIP est essentiel. Refaire le classement en C3 jusqu’au rang où intervient le carbonyle, puis comparer ce centre à celui introduit par une protection THP.
- **Conduite d’une synthèse (Q5 à Q9, Q13 à Q16, Q21 à Q29).** Revoir les bilans d’oxydation et de réduction, la substitution d’acyle, la substitution nucléophile et le passage des rendements d’étape au rendement global. Le rendement isolé se calcule par rapport à la masse maximale issue du réactif limitant. La CCM et le traitement du milieu permettent de suivre la réaction et d’isoler le produit.
- **Identification et séparation (Q30 à Q39).** Associer chaque technique à ce qu’elle mesure. Une bande IR renseigne sur une liaison, la RMN décrit des environnements atomiques, et un motif isotopique se lit dans le spectre de masse. En HPLC inverse, la variation de la proportion d’eau règle la force éluante et la résolution dépend aussi de la largeur des pics.
- **Équilibres et dosage (Q41 à Q56).** Tracer les horizontales du diagramme isobare pour lire les compositions en équilibre. En électrolyse, partir des demi-équations pour relier chaque produit à son électrode. Dans le dosage du THF, convertir le volume en masse avant de comparer les teneurs massiques.
