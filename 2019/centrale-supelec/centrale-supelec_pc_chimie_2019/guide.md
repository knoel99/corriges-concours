# Centrale-Supélec PC — Chimie 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Ce sujet de 4 h, calculatrices autorisées, relie trois expériences : enlever l'aluminium d'un alliage sans oxyder l'or ; faire d'un courant d'électrode une mesure de masse ; utiliser un composé soufré comme source de diène dans une synthèse d'antiviral. La première partie ne demande pas de connaissances en virologie : l'espèce effectivement dosée est la vitamine C.

Les Q1 à Q17 mobilisent diagramme binaire, diagrammes potentiel-pH, équilibres acido-basiques et courbes courant-potentiel. Les Q18 à Q29 demandent de suivre des atomes et des configurations d'un intermédiaire organique au suivant. Les Q30 à Q42 comparent plusieurs niveaux de preuve : composition à temps court, équilibre, symétrie des orbitales et ordre de réaction.

**Organisation possible :** réserver environ 1 h 30 à la partie I, 1 h au parcours de synthèse et 1 h 20 à l'étude du sulfolène, avec 10 min de vérification. Q1, Q11–Q14, Q30, Q32–Q35 et Q42 sont de bons points d'entrée. Les lectures graphiques sont plus rentables après avoir écrit la relation qu'elles doivent alimenter. Dans le texte transmis, certains traits de courbes et la planche de synthèse manquent : une valeur attendue par calcul ne doit pas être présentée comme une mesure.

## Partie I — Détection électrochimique du virus de l'hépatite C

## I.A — Fabrication d'une électrode d'or nanoporeuse

On change deux fois d'échelle : des atomes aux masses à peser, puis de l'alliage macroscopique à sa surface. Pour les questions de corrosion, c'est la position *relative* des frontières de l'eau et des métaux qu'il faut expliquer.

### Q1
> [!INDICATION]
> Partir d'une quantité arbitraire d'atomes d'or. Combien faut-il d'atomes d'aluminium ? Quelle masse représente alors chaque élément ?

#### Solution

Les indices de $\mathrm{Al_{80}Au_{20}}$ sont des nombres d'atomes. Si $n$ est la quantité d'or en moles, celle d'aluminium est $4n$. La masse à fabriquer fixe l'échelle :

$$n=\frac{m}{M_{\rm Au}+4M_{\rm Al}}\simeq0{,}0328\ \mathrm{mol}.$$

Les masses $4nM_{\rm Al}$ et $nM_{\rm Au}$ sont donc **3,54 g d'aluminium et 6,46 g d'or**. L'or est minoritaire en nombre et majoritaire en masse : un atome d'or a une masse supérieure à celle de quatre atomes d'aluminium.

### Q2
> [!INDICATION]
> Sur une verticale de composition fixée, repérer la frontière où disparaît le **dernier** cristal lors du chauffage.

#### Solution

Entre solidus et liquidus, la présence d'un liquide n'exclut pas celle d'un solide. La frontière cherchée est donc **le liquidus**. On lit $T_L$ à $20\,\%$ atomiques d'or ; si l'abscisse indique un pourcentage massique d'or, on utilise $64{,}6\,\%$ d'après Q1. Une température légèrement supérieure à $T_L$ assure la fusion complète à l'équilibre. La figure 1 extraite n'a plus de graduation ni de tracé permettant cette lecture numérique.

> [!PIEGE]
> Prendre le maximum des températures de fusion des deux métaux purs ne donne pas la température minimale demandée. Le liquide en équilibre avec le dernier cristal est un mélange.

### Q3
> [!INDICATION]
> Refaire le trajet de Q2 en sens inverse. Distinguer l'apparition de la première phase solide et la disparition de la dernière goutte de liquide.

> [!INDICATION]
> Chercher à quel moment trois phases coexistent à pression imposée. Que devient alors la température pendant l'extraction de chaleur ?

#### Solution

Notons $T_L$ la température d'apparition des premiers cristaux et $T_E$ celle de l'eutectique. Pour la branche usuelle riche en Al, avec composé défini $\mathrm{Al_2Au}$ et eutectique Al–$\mathrm{Al_2Au}$, voici comment construire la courbe :

1. **Liquide seul.** Tracer une branche descendante jusqu'à $T_L$.
2. **Liquide et composé primaire.** À $T_L$ apparaît $\mathrm{Al_2Au}$. Sa cristallisation libère de la chaleur : la température baisse moins vite. Le composé formé contient un tiers d'atomes d'or, davantage que le liquide initial ; le liquide restant s'appauvrit donc en or.
3. **Palier eutectique.** À $T_E$, le liquide donne simultanément Al et $\mathrm{Al_2Au}$. À pression constante, l'équilibre entre les trois phases fixe $T$ : tracer un segment horizontal.
4. **Deux solides.** Quand le liquide a disparu, la température redescend jusqu'à 500 °C.

Les deux points à chiffrer sur un original lisible sont le liquidus à la composition de Q2 et l'horizontale eutectique. On ne dispose pas ici de leurs ordonnées. Les 10 g influent sur la chaleur à extraire, non sur les températures d'équilibre.

### Q4
> [!INDICATION]
> Dresser séparément la carte d'identité de chaque phase et le bilan des quantités de ces phases. Le mot « composition » peut renvoyer aux deux.

> [!INDICATION]
> Si un solide est de l'aluminium pur, dans quelle phase faut-il placer tous les atomes d'or ?

#### Solution

La première opération sur le diagramme consiste à tirer l'horizontale à 500 °C jusqu'aux deux limites du domaine. Pour les limites Al pur et $\mathrm{Al_2Au}$, correspondant à la description de Q3, **la composition de chaque phase** est fixée : dans l'aluminium, il y a 100 % d'Al ; dans le composé, il y a $2/3$ d'Al et $1/3$ d'Au en nombre d'atomes. En masse, le composé contient :

$$w_{\rm Au}^{\rm composé}=\frac{196{,}97}{196{,}97+2\times26{,}982}\simeq78{,}5\,\%.$$

L'aluminium représente donc $21{,}5\,\%$ de la masse de ce composé.

Pour obtenir **la proportion des phases**, on place $0{,}0328$ mol d'or dans $0{,}0328$ mol de composé, ce qui utilise $0{,}0656$ mol d'aluminium. Il reste autant d'aluminium libre. Le résultat s'écrit de trois façons, selon l'unité de comptage :

| Base de comptage | Dans Al libre | Dans $\mathrm{Al_2Au}$ |
|---|---:|---:|
| Moles de formules de phase | $2/3$ | $1/3$ |
| Moles d'atomes de l'échantillon | $40\,\%$ | $60\,\%$ |
| Masse de l'échantillon | $1{,}77$ g, soit $17{,}7\,\%$ | $8{,}23$ g, soit $82{,}3\,\%$ |

> [!METHODE]
> La règle des segments inverses donne des fractions sur la **même base que l'axe**. Sur un axe en fractions atomiques, elle donne ici la fraction des atomes appartenant à chaque phase, et non la fraction des moles de formules. Si les extrémités de l'horizontale sont différentes sur un diagramme imposé, ce sont ces extrémités qu'il faut employer ; elles ne sont pas visibles dans l'extraction.

### Q5
> [!INDICATION]
> Faire d'abord le classement vertical par nombre d'oxydation, puis le classement horizontal selon l'effet d'une addition de base.

#### Solution

Dans un diagramme $E$-pH, l'espèce la plus oxydée d'un couple se place en haut. Pour **l'aluminium**, inscrire Al métallique en dessous de la frontière inférieure. Au-dessus, le nombre d'oxydation est toujours $+\mathrm{III}$ : en allant de gauche à droite, l'ion $\mathrm{Al^{3+}}$ précipite en $\mathrm{Al(OH)_3}$, puis le précipité amphotère se redissout sous forme de $\mathrm{Al(OH)_4^-}$. Placer ces trois légendes dans cet ordre. La portion horizontale en milieu acide se reconnaît au fait que la demi-équation $\mathrm{Al^{3+}}+3e^-\rightleftharpoons\mathrm{Al}$ ne contient pas de proton.

Pour **l'or**, la demi-équation est :

$$\mathrm{Au(OH)_3}+3\,\mathrm{H^+}+3e^-\rightleftharpoons\mathrm{Au}+3\,\mathrm{H_2O}.$$

D'où une pente de $-0{,}06\ \mathrm V$ par unité de pH. Sous cette droite issue de $1{,}45$ V, écrire **Au** ; au-dessus, **$\mathrm{Au(OH)_3}$**. Enfin les deux droites de l'eau, de même pente, sont issues de 0 V et de $1{,}23$ V : **$\mathrm{H_2}$ en bas, $\mathrm{H_2O}$ entre les droites, $\mathrm{O_2}$ en haut**. Une même région de la feuille porte des indications relatives à plusieurs éléments, puisqu'il s'agit d'une superposition.

### Q6
> [!INDICATION]
> Prendre une verticale en milieu acide et comparer les domaines des deux métaux à celui du donneur de protons.

#### Solution

Au pH de traitement, Al métallique et $\mathrm{H^+}$ n'ont pas de domaine de stabilité commun : le potentiel permettant la réduction des protons est assez élevé pour oxyder Al en $\mathrm{Al^{3+}}$. Au contraire, le domaine de l'or métallique englobe des potentiels auxquels les protons sont stables. L'acide enlève aussi la couche passivante, par exemple selon $\mathrm{Al(OH)_3}+3\,\mathrm{H^+}\to\mathrm{Al^{3+}}+3\,\mathrm{H_2O}$.

Pour le bilan sur le métal, un Al libère trois électrons et une molécule de dihydrogène en consomme deux :

$$2\,\mathrm{Al}+6\,\mathrm{H^+}\longrightarrow2\,\mathrm{Al^{3+}}+3\,\mathrm{H_2}.$$

**L'aluminium passe en solution ; le gaz est $\mathrm{H_2}$, et l'or reste dans le ruban.** Le diagramme à 298 K explique la sélectivité thermodynamique, non les 30 min du traitement à chaud.

### Q7
> [!INDICATION]
> Choisir un litre de solution, et non un litre d'eau. Après le calcul de concentration, vérifier l'hypothèse permettant de remplacer une activité par une concentration.

#### Solution

À 20 % en masse, la table donne une densité voisine de 1,22. Un litre de solution pèse donc environ 1 220 g et contient 244 g de $\mathrm{NaOH}$. Avec $M_{\rm NaOH}\simeq40{,}0\ \mathrm{g\,mol^{-1}}$, la concentration est **$6{,}1\ \mathrm{mol\,L^{-1}}$**.

Si l'on ignorait les écarts à l'idéalité, on obtiendrait, à 25 °C :

$$\mathrm{pH}_{\rm idéal}=14+\log(6{,}1)\simeq14{,}8.$$

Ce calcul est utile pour répondre à la question, mais pas pour donner un pH précis : il révèle lui-même que l'on est très loin des solutions diluées. Le pH fait intervenir l'activité de l'ion hydrogène ; la table de densité ne donne aucun coefficient d'activité.

**Mesure :** un pH-mètre donne une estimation opérationnelle si son électrode, sa référence et son étalonnage conviennent à un milieu aussi alcalin. Une mesure ordinaire n'est pas fiable sans précautions, notamment parce que le verre répond aussi aux ions sodium à très faible activité en protons.

> [!PIEGE]
> Ce n'est pas le dépassement de 14 qui invalide le calcul : 14 n'est pas une borne absolue. Diluer avant mesure donne le pH de la solution diluée, pas directement celui de la solution initiale.

### Q8
> [!INDICATION]
> Distinguer la dissolution de la couche d'hydroxyde, qui ne change pas le degré d'oxydation, et l'attaque du métal, qui libère des électrons.

#### Solution

En milieu fortement basique, $\mathrm{Al(OH)_3}+\mathrm{OH^-}\to\mathrm{Al(OH)_4^-}$. La couche protectrice peut donc disparaître. Écrivons ensuite les demi-équations en milieu basique :

$$\mathrm{Al}+4\,\mathrm{OH^-}\longrightarrow\mathrm{Al(OH)_4^-}+3e^-.$$

$$2\,\mathrm{H_2O}+2e^-\longrightarrow\mathrm{H_2}+2\,\mathrm{OH^-}.$$

Après multiplication par 2 et par 3, puis simplification :

$$\boxed{2\,\mathrm{Al}+2\,\mathrm{OH^-}+6\,\mathrm{H_2O}\longrightarrow2\,\mathrm{Al(OH)_4^-}+3\,\mathrm{H_2}}$$

L'or reste dans son domaine métallique. Le bilan explique à la fois la **dissolution sélective** et le **dégagement de dihydrogène** sans faire de la soude l'espèce réduite : c'est l'eau qui capte les électrons.

### Q9
> [!INDICATION]
> Comparer deux électrodes de même surface géométrique apparente, dont une seule présente des pores accessibles à la solution.

#### Solution

Les atomes d'aluminium quittent l'alliage, tandis que l'or restant constitue des parois accessibles à l'intérieur du ruban. **La surface réelle d'interface or–solution augmente fortement.** Cela permet de fixer davantage de thiols et de solliciter une plus grande surface électrochimique pour une même emprise de l'électrode. La porosité favorise le signal ; la spécificité de reconnaissance vient quant à elle de la fonctionnalisation.

### Q10
> [!INDICATION]
> En passant de HCl à l'acide nitrique, quel réactif autre que le proton devient disponible pour capter les électrons de l'argent ?

#### Solution

La réaction de l'argent avec les seuls protons n'est pas favorisée dans les conditions usuelles : la différence standard $E^\circ_{\rm H^+/H_2}-E^\circ_{\rm Ag^+/Ag}$ est négative. En outre, le chlorure d'argent peu soluble peut recouvrir le métal.

Dans l'acide nitrique, le nitrate en milieu acide peut être réduit en NO. Le potentiel standard de $0{,}96$ V dépasse celui de l'argent, $0{,}80$ V. Le bilan utilisant le couple du sujet est :

$$\mathrm{NO_3^-}+4\,\mathrm{H^+}+3\,\mathrm{Ag}\longrightarrow\mathrm{NO}+2\,\mathrm{H_2O}+3\,\mathrm{Ag^+}.$$

On élimine ainsi **l'argent sans dissoudre l'or**. L'avantage de l'acide nitrique ne tient pas à une plus grande concentration en protons mais à la présence d'un autre oxydant.

## I.B — Étude du principe de la détection électrochimique

### Q11
> [!INDICATION]
> Comparer les deux carbones de l'énediol à leurs homologues dans la molécule de droite de la figure 2. Équilibrer les charges après les atomes.

#### Solution

Deux groupes C–OH de l'énediol sont transformés en deux groupes carbonyle. Les oxygènes restent dans la molécule ; celle-ci perd deux hydrogènes et s'oxyde. La demi-équation écrite dans le sens de la réduction est :

$$\boxed{\mathrm{Asc}+2\,\mathrm{H^+}+2e^-\rightleftharpoons\mathrm{AscH_2}}$$

Il s'agit donc bien de deux partenaires rédox. **La forme réduite est l'acide ascorbique** $\mathrm{AscH_2}$ ; **la forme oxydée est l'acide déshydroascorbique** $\mathrm{Asc}$. Cette convention est confirmée par la figure 2 et les données, contrairement à la première phrase de Q11.

### Q12
> [!INDICATION]
> Se demander qui doit perdre des électrons si un autre constituant de l'aliment doit en être préservé.

#### Solution

Un oxydant qui réagit avec l'acide ascorbique reçoit ses électrons et ne les prélève pas sur un constituant sensible. L'acide ascorbique joue donc le rôle de **réducteur consommable** : c'est précisément parce qu'il peut être oxydé en acide déshydroascorbique qu'il a un effet antioxydant.

## I.B.1 — Tracé de la courbe courant-potentiel complète

### Q13
> [!INDICATION]
> Dessiner deux circuits fonctionnels : celui de la mesure de tension et celui par lequel passe le courant d'électrolyse.

#### Solution

```text
                           POTENTIOSTAT
           mesure et impose U          mesure le courant I
                 entre                       entre
         référence et travail         travail et auxiliaire

Cellule :  AgCl/Ag, KCl saturé     Au fonctionnalisé     acier inox
                 référence              travail          auxiliaire
                  |                        |                 |
                  +-------- même électrolyte désaéré --------+
```

La borne de travail est reliée au fil d'or nanoporeux fonctionnalisé à la cystéamine. Le potentiostat fait varier $E_{\rm travail}-E_{\rm ref}$ ; il fait passer pour cela un courant entre l'or et l'électrode auxiliaire en acier. Le potentiel de la référence vaut $0{,}20$ V par rapport à l'ENH. On la relie à une entrée de mesure de très forte impédance, afin qu'elle ne débite pratiquement pas. L'électrolyte contient l'espèce à oxyder ; le bullage de diazote commence avant la mesure et se poursuit pendant celle-ci.

> [!PIEGE]
> Mesurer $U$ entre travail et contre-électrode inclurait la polarisation de la contre-électrode. Ce n'est pas l'abscisse de la figure 3.

### Q14
> [!INDICATION]
> Faire un tableau de quantités en millimoles avant d'utiliser un $\mathrm pK_A$. Ne pas oublier les ions provenant de chacun des deux sels de sodium.

> [!INDICATION]
> Une fois le pH trouvé, le placer sur l'échelle des **deux** acidités de l'acide ascorbique.

#### Solution

HCl apporte $0{,}0500\times0{,}050=2{,}50\times10^{-3}$ mol de protons. La base qui les capte est $\mathrm{HPO_4^{2-}}$ :

$$\mathrm{HPO_4^{2-}}+\mathrm{H_3O^+}\longrightarrow\mathrm{H_2PO_4^-}+\mathrm{H_2O}.$$

La constante de ce transfert est de l'ordre de $10^{7{,}2}$. Après réaction, sur les 5,0 mmol de base introduites, 2,50 mmol restent inchangées et 2,50 mmol sont devenues $\mathrm{H_2PO_4^-}$. Pour les ions spectateurs, on compte 15,0 mmol de $\mathrm{Na^+}$ et 7,50 mmol de $\mathrm{Cl^-}$. Dans 50,0 mL :

| Ion | Concentration principale ($\mathrm{mol\,L^{-1}}$) |
|---|---:|
| $\mathrm{HPO_4^{2-}}$ | 0,050 |
| $\mathrm{H_2PO_4^-}$ | 0,050 |
| $\mathrm{Na^+}$ | 0,30 |
| $\mathrm{Cl^-}$ | 0,15 |

À l'approximation des concentrations, le rapport base/acide du tampon vaut un. **Le pH est donc 7,2** ; les concentrations de $\mathrm{H_3PO_4}$ et de $\mathrm{PO_4^{3-}}$ sont chacune de l'ordre de $4\times10^{-7}\ \mathrm{mol\,L^{-1}}$.

Pour la vitamine C, le premier proton est très majoritairement perdu, car $7{,}2-4{,}1=3{,}1$, et le deuxième très majoritairement conservé, car $7{,}2-11{,}8=-4{,}6$. L'espèce réduite présente après un petit ajout est donc **l'ion monoascorbate $\mathrm{AscH^-}$**. Une perte de proton seule n'a pas oxydé la vitamine.

### Q15
> [!INDICATION]
> Examiner successivement le signe du courant, les espèces présentes en quantité finie et le solvant. Quelle réaction peut continuer à accélérer après le palier de l'analyte ?

#### Solution

Du côté des potentiels décroissants, la courbe entre en **(a)** dans la branche cathodique. La solution a été débarrassée du dioxygène. La réduction attendue à potentiel très négatif est le dégagement de dihydrogène, qu'on peut écrire $2\,\mathrm{H_2O}+2e^-\to\mathrm{H_2}+2\,\mathrm{OH^-}$.

Vers les potentiels croissants, **(b)** correspond à l'oxydation de l'espèce de Q14 :

$$\mathrm{AscH^-}\longrightarrow\mathrm{Asc}+\mathrm{H^+}+2e^-.$$

En **(c)**, accélérer le transfert électronique ne suffit plus à accroître notablement le courant : l'ascorbate est consommé à la surface plus vite que le transport ne peut le renouveler. C'est ce courant limité par l'apport de matière qui est particulièrement utile pour doser l'ascorbate.

Enfin, **(d)** correspond au mur anodique de l'eau. La réaction $2\,\mathrm{H_2O}\to\mathrm{O_2}+4\,\mathrm{H^+}+4e^-$ fournit un courant supplémentaire. L'eau étant le solvant, on n'observe pas le même type de limitation par sa concentration que pour la vitamine.

### Q16
> [!INDICATION]
> Calculer deux potentiels réversibles avec la loi de Nernst. Avant toute soustraction, les exprimer dans le référentiel de l'axe horizontal.

#### Solution

Pour des pressions de gaz prises à la pression standard, les deux droites de l'eau ont la pente $-0{,}06\ \mathrm V$ par unité de pH à 298 K. Au pH de Q14 :

| Couple | $E_{\rm éq}$ par rapport à l'ENH | $U_{\rm éq}=E_{\rm éq}-E_{\rm ref}$ |
|---|---:|---:|
| $\mathrm{H^+/H_2}$ | $-0{,}06\times7{,}2\simeq-0{,}43$ V | $-0{,}63$ V |
| $\mathrm{O_2/H_2O}$ | $1{,}23-0{,}06\times7{,}2\simeq+0{,}80$ V | $+0{,}60$ V |

Sur le tracé expérimental, relever l'abscisse $U_c$ où la branche cathodique se détache du courant de fond ; relever $U_a$ où la branche anodique de l'eau se détache du courant déjà dû à l'ascorbate. Par définition, $\eta=U_{\rm seuil}-U_{\rm éq}$. On doit donc calculer **$U_c+0{,}63$ V et $U_a-0{,}60$ V**, en exprimant les abscisses en volts. La première surtension est négative, la seconde positive. Sans le trait de la figure 3, les deux mesures de seuil manquent.

> [!PIEGE]
> L'abscisse de la lettre « (d) » n'est pas celle d'un point d'apparition de courant. Même sur une figure lisible, il faut annoncer quel départ de branche on a pris comme seuil.

## I.B.2 — Détermination de la masse d'acide ascorbique contenue dans un comprimé

### Q17
> [!INDICATION]
> Construire une échelle de **concentrations** à partir des six ajouts. Chaque ajout change le numérateur et le dénominateur de $n/V$.

> [!INDICATION]
> Avant même de lire les courants, faire le calcul inverse : si l'étiquette dit vrai, quelle concentration devrait-on trouver dans la cellule de l'étape 2 ?

#### Solution

**Étalonnage.** Après $i$ ajouts, on a introduit $20i$ micromoles, sans consommation sensible lors du balayage. Elles occupent $(50+i)$ mL. Les six abscisses d'étalonnage sont donc :

| $i$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| $C_i$ ($\mathrm{mmol\,L^{-1}}$) | 0,392 | 0,769 | 1,132 | 1,481 | 1,818 | 2,143 |

Sur la figure 4 complète, choisir un potentiel commun où le signal d'oxydation de l'ascorbate est bien mesurable sans contribution appréciable de l'oxydation de l'eau ; utiliser le palier s'il est bien défini. Relever les six courants et ajuster $I=I_0+sC$. Une ordonnée à l'origine non nulle représente un courant de fond ; il ne faut pas la retrancher deux fois.

**Échantillon.** À partir du courant lu au même potentiel sur la figure 5, calculer $C_x=(I_x-I_0)/s$. La masse dans la prise d'essai est $MC_xV$, avec $V=0{,}050$ L. Le rapport de la masse du comprimé à celle de la prise d'essai vaut $1{,}825/0{,}040=45{,}625$. Sous l'hypothèse d'un prélèvement représentatif, la masse de vitamine C du comprimé est donc :

$$m_{\rm vitamine}=401{,}5\ \mathrm{mg}\times\frac{C_x}{1\ \mathrm{mmol\,L^{-1}}}.$$

**Test de l'étiquette.** Une masse de 500 mg dans le comprimé représente $500\times40/1825\simeq11{,}0$ mg dans le prélèvement. Cela correspond à **$1{,}25\ \mathrm{mmol\,L^{-1}}$ dans la cellule**, soit un courant entre ceux des étalons 3 et 4, plus proche du troisième. L'accord doit être jugé à la précision de l'interpolation. Les courants ne sont pas conservés dans la transcription des figures 4 et 5 : ce calcul fournit le **critère d'accord**, pas un résultat de dosage effectivement lu.

> [!METHODE]
> Pour contrôler une chaîne de dosage, remonter de l'étiquette jusqu'à l'observable. On vérifie ainsi l'ordre de grandeur, l'emplacement dans la gamme d'étalonnage et le sens des facteurs de dilution.

## Partie II — Synthèse d'un antiviral utilisé dans le traitement de l'hépatite C

## II.A — Synthèse du Siméprévir à partir du synthon 4

Dans une planche de synthèse, la comparaison de deux structures voisines est plus informative que le nom d'un réactif isolé. Ici, la figure B n'a conservé que son titre : il faut séparer la logique des réactions, accessible, de la lecture des substituants et des liaisons orientées, qui ne l'est pas toujours.

### Q18
> [!INDICATION]
> Sur l'original, numéroter les ligands, pas les atomes du cycle. Pour comparer deux chemins dans un cycle, avancer simultanément d'une liaison sur chacun jusqu'à la première différence.

#### Solution

On repère les carbones tétraédriques qui portent quatre ligands différents. Les priorités CIP sont données d'abord par les numéros atomiques des atomes directement liés, puis, à égalité, par les listes décroissantes des atomes du rang suivant. Par exemple, le carbone d'un carboxyle est associé à la liste O, O, O, la liaison double comptant deux fois.

On place le ligand le moins prioritaire à l'arrière : le parcours des trois autres du premier au troisième est horaire pour $R$, antihoraire pour $S$. Si le ligand 4 pointe vers l'avant, on inverse la lecture. Pour la chiralité de la **molécule entière**, on vérifie ensuite si son image dans un miroir lui est superposable.

Le texte ne montre ni les ligands ni les liaisons en coin de 4. **Une attribution absolue n'est donc pas possible**. Même si l'on connaît la relation trans dans le précurseur 3, elle ne choisit pas l'énantiomère utilisé ensuite. Inversement, la mention « un seul stéréoisomère » n'est pas un critère de chiralité : un composé méso constituerait aussi un stéréoisomère unique dans un échantillon pur.

### Q19
> [!INDICATION]
> Superposer les squelettes carbonés de 4 et de 5. Marquer d'une couleur les changements de fonction et d'une autre les changements de géométrie.

> [!INDICATION]
> Pour compter les produits, dessiner les deux attaques possibles avant de décider si elles donnent réellement deux structures différentes.

#### Solution

La séquence demandée doit expliquer **toutes** les différences entre 4 et 5, en épargnant les fonctions qui doivent subsister. Par exemple, si l'origine d'un nouvel alcool est une cétone, on envisagera une réduction par $\mathrm{NaBH_4}$ suivie d'un traitement aqueux ; si un ester doit devenir un acide, une saponification doit être suivie d'une acidification. Ce sont les formules comparées qui permettent de retenir ou d'écarter ces opérations, non le numéro des intermédiaires.

Pour le dénombrement, on part du **seul stéréoisomère de 4**. On garde fixes les centres non touchés, on énumère les attaques de face autorisées par la séquence choisie et on élimine les produits superposables. Deux faces reliées par une rotation propre de la molécule conduisent au même produit ; deux faces diastéréotopiques peuvent conduire à deux diastéréoisomères. Le simple calcul $2^n$ à partir de tous les carbones asymétriques de 5 ne convient pas.

**Sans les structures 4 et 5, la transformation à réaliser et le dénombrement précis ne sont pas spécifiés.**

### Q20
> [!INDICATION]
> Faire une coupure rétrosynthétique de l'amide qui n'existait pas dans 6. De quel côté de la liaison rompue se trouve l'amine recherchée ?

#### Solution

L'EEDQ active le carboxyle de 6. Le carbone et l'oxygène carbonylés de l'amide restent donc du côté de 6, et **l'azote vient de A**. Dans 7, on coupe $\mathrm{C(O){-}N}$ et on remplace, sur l'azote, la liaison vers l'acyle par une liaison N–H. Un amide $\mathrm{RCONHR'}$ renvoie à une amine primaire $\mathrm{H_2NR'}$ ; un amide $\mathrm{RCONR'R''}$ à une amine secondaire $\mathrm{HNR'R''}$.

Concrètement, appliquée au bras alcénylique N-méthylé du Siméprévir avant la métathèse, la règle donne **$\mathrm{CH_2{=}CH(CH_2)_4NHCH_3}$**. Pour attribuer un bras à A, il faut bien constater que c'est **son** amide qui apparaît dans 7 et non un autre amide du produit final. La planche extraite ne permet pas cette dernière vérification ni la lecture directe de A.

### Q21
> [!INDICATION]
> Utiliser les deux produits annoncés comme contraintes. Quel groupe doit emporter un proton pour partir en éthanol ? Comment l'hétérocycle peut-il redevenir aromatique ?

> [!INDICATION]
> Après le départ de l'éthanol, chercher un carbonyle électrophile susceptible d'être attaqué par un carboxylate.

#### Solution

Dans l'EEDQ, il faut distinguer **l'éthoxy porté par le carbone voisin de N** et **l'éthoxy du groupe éthoxycarbonyle porté par N**. Ils n'ont pas le même devenir.

1. Le premier éthoxy reçoit un proton de l'acide carboxylique. La rupture de la liaison entre le carbone du cycle et cet oxygène libère $\mathrm{EtOH}$. Le doublet de N participe à la reformation du système aromatique : on obtient un N-éthoxycarbonylquinolinium et le nucléophile $\mathrm{RCO_2^-}$.
2. Un doublet du carboxylate attaque le carbone du carbonyle éthoxycarbonyle. Les électrons $\pi$ passent sur l'oxygène ; lors de la reformation du carbonyle, les électrons de la liaison C–N retournent à l'azote. La quinoléine neutre est libérée.
3. Le produit activé est donc **$\mathrm{R{-}C(O){-}O{-}C(O){-}OEt}$**, anhydride mixte carboxylique-carbonique. Lors du couplage, l'amine attaque l'acyle $\mathrm{RCO}$ ; le groupe sortant est un carbonate, bien meilleur groupe partant que $\mathrm{OH^-}$.

Le bilan respecte les deux sous-produits imposés et explique le rôle de l'EEDQ : **permettre l'amidification**, là où le mélange direct d'une amine et d'un acide donne volontiers un sel ammonium–carboxylate.

### Q22
> [!INDICATION]
> Suivre séparément le groupe qui réagit avec A et celui qui disparaît pendant la cyclisation puis redevient disponible dans 8.

#### Solution

Le passage par une lactone bicyclique permet une **protection intramoléculaire sélective**. Dans un hydroxy-diacide cyclique, le carboxyle qui peut approcher l'alcool du même côté du cycle peut former une lactone pontée ; l'autre carboxyle ne peut pas former aussi facilement le même pont depuis la face opposée.

L'intérêt se lit en trois temps :

| Étape | Fonction disponible pour le couplage |
|---|---|
| Cyclisation $5\to6$ | L'alcool et un carboxyle sont engagés dans un ester cyclique ; l'autre carboxyle reste libre. |
| Couplage $6\to7$ | L'EEDQ active le carboxyle libre : l'amide est installé au site voulu. |
| Ouverture conduisant à 8 | Le site masqué et l'alcool sont restitués sans défaire l'amide. |

Une activation directe des deux fonctions acides de 5 ne fournirait pas cette discrimination : on risquerait un produit de mauvaise connectivité ou une double amidification. Il s'agit donc de **contrôler quel bras sera porté par quel carboxyle**, pas simplement de rigidifier la molécule. L'attribution des sites à des atomes particuliers du dessin de 5 reste conditionnée par la figure B.

### Q23
> [!INDICATION]
> Pour chaque flèche, demander si elle change une liaison à H, une liaison au phosphore ou une liaison au carbone de l'alcool.

#### Solution

Dans le schéma de Mitsunobu usuel, les opérations se reconnaissent ainsi :

| Étape usuelle | Indice sur la flèche | Nature |
|---|---|---|
| a | Le phosphore se lie à un azote de $\mathrm{N{=}N}$ | Addition nucléophile, formation d'une bétaïne |
| b | $\mathrm{PhOH}$ devient $\mathrm{PhO^-}$ | Réaction acido-basique avec le partenaire azoté basique |
| c | L'oxygène de l'alcool se lie au phosphore | Substitution au phosphore et transfert de proton ; formation de l'alkoxyphosphonium et du dérivé hydrazine |
| d | $\mathrm{PhO^-}$ se lie au carbone auparavant porteur de OH | Substitution nucléophile $\mathrm{S_N2}$, avec formation d'oxyde de phosphine |

Le critère sûr pour attribuer une lettre est **le changement de liaison dessiné**. Certains schémas groupent différemment activation de l'alcool et transferts de protons ; les flèches lettrées ne sont pas conservées dans la figure 7 fournie.

### Q24
> [!INDICATION]
> Comptabiliser l'oxygène de l'alcool et les deux hydrogènes des partenaires hydroxylés. Une simple équation de déshydratation ne décrit pas la réaction.

#### Solution

Les substrats sont l'alcool et le partenaire phénolique, notés 9 et 10. Les autres réactifs sont la triphénylphosphine et un azodicarboxylate. En posant $Z=\mathrm{CO_2R}$ pour ne pas imposer une chaîne d'ester non lisible, le bilan est :

$$\mathbf 9+\mathbf{10}+\mathrm{PPh_3}+Z{-}\mathrm{N{=}N}{-}Z
\longrightarrow\mathbf{11}+\mathrm{OPPh_3}+Z{-}\mathrm{NH{-}NH}{-}Z.$$

La phosphine acquiert l'oxygène de l'alcool et s'oxyde. Le réactif azoïque acquiert deux hydrogènes et se réduit. **Le nouvel éther conserve l'oxygène de 10** ; il n'y a pas lieu d'ajouter une molécule d'eau au bilan.

### Q25
> [!INDICATION]
> Regarder la direction d'approche du nucléophile lors de la rupture de la liaison entre le carbone et l'oxygène activé.

#### Solution

Une fois l'alcool converti en alkoxyphosphonium, l'oxygène du phénolate attaque le carbone saturé **du côté opposé** à la liaison au groupe partant. Formation de C–O(phénol) et rupture de C–O(alcool activé) ont lieu dans la même substitution $\mathrm{S_N2}$. Il y a donc **inversion géométrique** à ce seul centre. À partir de la géométrie fixée dans 9, cela sélectionne la géométrie de 11.

> [!PIEGE]
> Une inversion géométrique ne garantit pas à elle seule un changement de lettre $R\leftrightarrow S$ : les priorités doivent être recalculées après modification des substituants.

### Q26
> [!INDICATION]
> Décomposer le résultat en deux opérations : préparer un bon groupe partant sans toucher au carbone asymétrique, puis construire la liaison éther.

#### Solution

Traiter 9 par du chlorure de tosyle en présence de pyridine, ou par du chlorure de mésyle en présence d'une base. L'oxygène de l'alcool attaque le soufre du réactif ; **la liaison C–O du substrat reste intacte**, donc la configuration géométrique au carbone ne change pas.

Former ensuite le phénolate de 10, par exemple avec $\mathrm{K_2CO_3}$ en solvant aprotique polaire. Il attaque le carbone portant le sulfonate et le déplace par $\mathrm{S_N2}$. Ce couplage de Williamson fournit **une seule inversion**, comme la Mitsunobu. Pour un centre secondaire, il faut limiter la concurrence de l'élimination, notamment éviter une base forte encombrée.

### Q27
> [!INDICATION]
> Chercher une fermeture de macrocycle qui conserve une double liaison dans l'anneau tout en éliminant un petit alcène.

#### Solution

C'est une **métathèse de fermeture de cycle**. Un catalyseur de métathèse, par exemple un complexe carbénique de ruthénium, permet l'échange des partenaires des deux doubles liaisons. Les carbones substitués des deux alcènes se retrouvent liés dans l'anneau ; les deux méthylènes terminaux donnent **$\mathrm{CH_2{=}CH_2}$, l'éthène**. Le départ de ce gaz favorise la fermeture.

### Q28
> [!INDICATION]
> Pour obtenir l'acide nécessaire au couplage final, chercher un dérivé d'acide hydrolysable. Comparer la facilité d'attaque des différents carbonyles.

> [!INDICATION]
> Écrire l'espèce réellement présente à la fin d'une hydrolyse **basique**, puis seulement le produit isolé.

#### Solution

La conversion ester–acide du parcours vers l'acylsulfonamide peut être réalisée par **saponification**, par exemple avec $\mathrm{LiOH}$ dans eau–THF, à température modérée, puis acidification. Le cosolvant facilite la mise en solution du substrat organique.

Sur un ester noté $\mathrm{RCO_2R'}$, le mécanisme comporte une addition et une élimination :

1. Un doublet de $\mathrm{OH^-}$ attaque C du carbonyle, tandis que la liaison $\pi$ se déplace vers O. On obtient $\mathrm{R{-}C(O^-)(OH){-}OR'}$.
2. Le doublet de l'oxygène chargé reforme $\mathrm{C{=}O}$ ; la liaison C–OR' se rompt et libère un alcoolate.
3. Un transfert de proton donne $\mathrm{RCO_2^-}$ et $\mathrm{R'OH}$. La formation de ce carboxylate stabilisé rend la saponification pratiquement quantitative.
4. Au traitement final acide, le carboxylate redonne **$\mathrm{RCO_2H}$**.

Les amides du squelette pourraient eux aussi être hydrolysés, mais beaucoup plus lentement : la conjugaison entre le doublet de N et le carbonyle réduit son électrophilie, et l'élimination d'un anion azoté serait défavorable. On choisit donc des conditions assez douces pour transformer l'ester sans ouvrir les amides. Cette réponse n'exige pas d'attribuer un alkyle particulier à $\mathrm{R'}$ ; la comparaison atomique exacte de 12 et de 13 n'est pas possible sur la légende seule.

### Q29
> [!INDICATION]
> Séparer les rôles : la base active le partenaire azoté, tandis que le composé 14 apporte un carbone électrophile déjà activé.

#### Solution

Le motif à former est un **N-acylsulfonamide**. Notons $\mathrm{cPr}$ le groupe cyclopropyle et ramenons 14 à $\mathrm{R{-}C(O){-}L}$. Le DBU déprotone un N–H de $\mathrm{cPrSO_2NH_2}$ ; le groupe sulfonyle stabilise la base conjuguée. L'espèce qui fournit l'azote au produit est $\mathrm{cPrSO_2NH^-}$.

L'attaque sur 14 se fait au **carbone carbonylé**, avec déplacement des électrons $\pi$ sur O. L'intermédiaire tétraédrique porte maintenant sur le même carbone O chargé négativement, L, R et $\mathrm{NH{-}SO_2cPr}$. La reformation du carbonyle expulse L sous forme de groupe partant. Après traitement du milieu, on isole **$\mathrm{RCONHSO_2cPr}$**. Le DBU n'est donc ni le nucléophile incorporé ni le groupe qui fournit l'acyle.

## II.B — Étude de la synthèse du 3-sulfolène, composé 2

À partir d'ici, les lettres A, B et C désignent le diène modèle et ses deux adduits, et non l'amine A de la synthèse précédente. Le même milieu peut contenir surtout C à temps court et surtout B à temps long.

### Q30
> [!INDICATION]
> Comparer « apparaît le plus facilement » et « subsiste quand le milieu peut se rééquilibrer ». Ces critères ne portent pas sur la même énergie.

#### Solution

À $-75$ °C et au bout de 8 h, le rapport B:C vaut 4:96. La voie conduisant à **C, la sultine**, est donc celle qui s'exprime le plus rapidement dans ces conditions : c'est le **produit cinétique**. Quand la température remonte à $-40$ °C, C est consommé et **B, le sulfolène**, reste seul détecté : c'est le **produit thermodynamique**.

Cette interprétation n'oblige pas à postuler une réaction élémentaire directe de C en B. C peut par exemple redonner des réactifs qui empruntent ensuite la voie conduisant à B.

### Q31
> [!INDICATION]
> L'identification demande trois lectures : qui est présent au départ, qui passe par un maximum, et qui est encore abondant à la fin ?

#### Solution

Initialement, des trois molécules organiques, seule **A** a été introduite. Sa courbe part donc d'une concentration non nulle, puis traduit sa consommation. Le produit **C** se forme vite, mais n'est pas le plus stable : on lui associe le signal transitoire, qui atteint un maximum puis décroît. **B** est le produit dont la concentration augmente jusqu'à devenir prépondérante aux temps longs.

Ces trois critères suffisent sur la figure originale. La transcription a conservé les chiffres 1, 2 et 3 de la légende, mais pas les styles de traits ni les courbes : **l'association des chiffres aux espèces reste illisible**.

## II.B.1 — Étude orbitalaire

### Q32
> [!INDICATION]
> En VSEPR, une double liaison compte-t-elle pour deux directions de répulsion ? Ne pas oublier le doublet porté par l'atome central.

#### Solution

Une représentation de Lewis de $\mathrm{SO_2}$ comporte deux liaisons vers des oxygènes et un doublet non liant sur S. Il y a donc trois domaines électroniques autour de S. Ils s'organisent suivant un triangle, mais deux seulement correspondent à des directions de liaison. Le type est **$\mathrm{AX_2E}$**, et la molécule est **coudée**, avec un angle proche de $120^\circ$. Ce n'est ni une molécule linéaire ni une molécule ayant trois atomes autour de S.

### Q33
> [!INDICATION]
> Ne pas confondre trois décomptes : dimension de la base d'orbitales, nombre d'électrons, nombre d'orbitales occupées.

#### Solution

Pour S, la base retenue comprend $3s,3p_x,3p_y,3p_z$. Pour chacun des deux O, elle comprend $2s,2p_x,2p_y,2p_z$. La méthode CLOA fournit autant de combinaisons indépendantes que de fonctions de base, donc **$4+2\times4=12$ OM**.

Chacun des trois atomes fournit six électrons de valence. Dans l'état fondamental, les 18 électrons occupent **neuf** OM doublement occupées. Le tableau présente aussi les trois OM vacantes : il ne doit donc pas s'arrêter à neuf colonnes.

### Q34
> [!INDICATION]
> Remplir les OM de Q33 avant de comparer les deux écarts possibles « occupée d'un réactif – vacante de l'autre ».

> [!INDICATION]
> Pour faire le dessin de l'OM choisie, ne lire que sa colonne. Les zéros sont aussi informatifs que les signes.

#### Solution

L'occupation de $\mathrm{SO_2}$ place sa HO en colonne 9, à $-10{,}10$ eV, et sa BV en colonne 10, à $-1{,}03$ eV. Les deux comparaisons sont :

| Orbitale donneuse | Orbitale acceptrice | Écart |
|---|---|---:|
| HO du diène | BV de $\mathrm{SO_2}$ | $8{,}19$ eV |
| HO de $\mathrm{SO_2}$ | BV du diène | $10{,}77$ eV |

Le premier écart est le plus faible. Dans l'approximation des orbitales frontalières, on privilégie donc le **diène donneur** et **l'OM 10 de $\mathrm{SO_2}$ acceptrice**. Elle s'écrit :

$$\psi_{10}=0{,}75580\,3p_y(\mathrm S)-0{,}46302\bigl(2p_y(\mathrm O_1)+2p_y(\mathrm O_2)\bigr).$$

Représentation par les phases des lobes, la molécule coudée étant dans $Oxz$ :

| Face du plan moléculaire | O gauche | S | O droit |
|---|---:|---:|---:|
| $y>0$ | $-$ | $+$ | $-$ |
| $y<0$ | $+$ | $-$ | $+$ |

Les lobes sont **perpendiculaires au plan moléculaire**, le poids orbital le plus important étant sur S. On pourrait inverser tous les signes du dessin sans changer l'OM physique.

### Q35
> [!INDICATION]
> Comparer d'abord les signes **entre les deux oxygènes**, puis ceux **entre leur combinaison et le soufre**.

#### Solution

Dans la colonne 10, les deux $2p_y$ des oxygènes ont des coefficients identiques. On reconnaît la combinaison de fragment proportionnelle à $2p_y(\mathrm O_1)+2p_y(\mathrm O_2)$ : dans le fragment $\mathrm{O_2}$ allongé, des orbitales transversales de même phase donnent une orbitale **$\pi$ liante**. Sur le fragment S, il s'agit de **$3p_y$**, seule orbitale du soufre à coefficient non nul dans cette colonne.

Le coefficient de S est de signe opposé à ceux des O. Sur chaque liaison S–O, il y a donc opposition de phase entre les lobes qui se recouvrent latéralement. L'OM de la molécule complète est **$\pi^*$, antiliante pour S–O**.

> [!PIEGE]
> Le caractère liant de l'orbitale du fragment O–O et le caractère antiliant de l'OM pour S–O ne se contredisent pas : il ne s'agit pas du même recouvrement.

### Q36
> [!INDICATION]
> Colorier les lobes terminaux de la HO du butadiène sur une même face du diène s-cis. Comment leur présenter simultanément les bons signes sur S ?

#### Solution

La HO du butadiène à quatre électrons $\pi$ change une fois de signe le long du système conjugué. Ses deux coefficients terminaux ont des signes opposés. Si le soufre leur présentait **un même lobe** de sa BV, l'un des recouvrements serait constructif et l'autre destructif.

Pour additionner les recouvrements, S doit présenter un lobe aux carbones d'un côté et le lobe opposé à l'autre extrémité. L'axe du $3p_y$ du soufre doit donc être orienté dans la direction qui sépare les extrémités du diène. Or cet axe est perpendiculaire au plan de $\mathrm{SO_2}$. D'où la géométrie annoncée : **plan du dioxyde de soufre perpendiculaire à celui du butadiène**, soufre en approche sur une face du système $\pi$.

### Q37
> [!INDICATION]
> Comparer les attaques par au-dessus et par en dessous sans changer la conformation s-cis. Un mécanisme compatible avec un résultat est-il le seul qui puisse le produire ?

#### Solution

Dans cette géométrie, S crée deux liaisons sur **une même face** du diène. La relation entre les substituants terminaux n'est pas perdue : si l'on retourne la face d'approche, on retourne ensemble les deux nouvelles liaisons. Dans le cas de substituants terminaux identiques, par exemple, deux substituants tous deux dirigés vers l'extérieur du diène s-cis donnent une relation cis dans l'adduit ; un seul dirigé vers l'extérieur donne la relation trans.

Suivant la symétrie du diène, les deux dessins d'attaque peuvent se superposer, donnant **un seul produit**, ou constituer des images spéculaires distinctes. Dans ce dernier cas, deux faces énantiotopiques réagissent à la même vitesse en milieu achiral : on prévoit **50 % de chaque énantiomère**. C'est compatible avec les deux types de résultats indiqués figure 12. Les dessins détaillés des substituants manquent, mais la distinction entre produit unique et paire 50:50 est conservée.

**Conclusion : on n'écarte pas l'hypothèse concertée par l'étude stéréochimique.** Montrer qu'elle rend compte des produits n'est pas démontrer qu'aucun autre mécanisme ne le pourrait.

## II.B.2 — Étude cinétique

### Q38
> [!INDICATION]
> Écrire ce qui est constant pendant **une** expérience, puis ce qui change **entre** les expériences. Prendre un logarithme pour transformer une puissance en pente.

#### Solution

Avec $\alpha=1$, on mesure à $\mathrm{SO_2}$ en excès une vitesse $v=k_{\rm obs}[\mathrm A]$. Cela ne signifie pas que la réaction soit indépendante de $\mathrm{SO_2}$ : toute sa contribution est incluse dans $k_{\rm obs}$.

$$k_{\rm obs}=k_{\rm chel}[\mathrm{SO_2}]_0^\beta.$$

En prenant les logarithmes des valeurs numériques dans un système d'unités fixé, on obtient une droite de pente $\beta$. La régression sur les quatre points donne **$\beta\simeq1{,}87$**, ce qui conduit à retenir un ordre voisin de **2**. Pour déterminer la constante correspondant à cet ordre entier, on calcule alors les quotients suivants :

| $[\mathrm{SO_2}]_0$ ($\mathrm{mol\,L^{-1}}$) | $k_{\rm obs}$ ($\mathrm{min^{-1}}$) | $10^4 k_{\rm obs}/[\mathrm{SO_2}]_0^2$ en unités L, mol, min |
|---:|---:|---:|
| 4,68 | 0,01853 | 8,46 |
| 9,55 | 0,07090 | 7,77 |
| 12,64 | 0,1107 | 6,93 |
| 15,16 | 0,1749 | 7,61 |

La moyenne conduit à **$k_{\rm chel}\simeq7{,}7\times10^{-4}\ \mathrm{L^2\,mol^{-2}\,min^{-1}}$ à 261 K**. La dispersion ne justifie pas une grande précision. L'unité correspond à un ordre global trois.

> [!PIEGE]
> Le tableau du sujet donne $10^3k_{\rm obs}$ et non $k_{\rm obs}$. De plus, si l'on arrondit la pente à deux, il faut aussi réestimer la constante **avec cet exposant** : l'ordonnée à l'origine de la régression libre correspondait à l'exposant 1,87.

### Q39
> [!INDICATION]
> Dans quel cas précis a-t-on le droit de lire les ordres partiels directement dans l'équation d'une réaction ?

#### Solution

Pour un acte élémentaire, la loi de vitesse fait intervenir chaque réactif avec une puissance égale à sa molécularité dans cet acte. L'hypothèse dessinée met en présence **un diène et un dioxyde de soufre** et prédirait $v=k[\mathrm A][\mathrm{SO_2}]$. Elle ne rend pas compte de $k_{\rm obs}$ pratiquement proportionnel au **carré** de la concentration en $\mathrm{SO_2}$.

**L'acte bimoléculaire unique, pris comme mécanisme complet, est donc écarté.** Il ne s'ensuit pas que les deux liaisons C–S doivent se former successivement. Un mécanisme comportant une assistance par du $\mathrm{SO_2}$ supplémentaire ou un prééquilibre peut modifier la loi cinétique. L'ordre mesuré ne permet pas de choisir à lui seul entre ces possibilités.

### Q40
> [!INDICATION]
> Examiner séparément le rapport des vitesses initiales et le rapport des constantes d'équilibre. Calculer les énergies libres à une même température, avec des unités homogènes.

#### Solution

**À temps court**, à 261 K, le rapport des constantes vaut $6{,}4\times10^{-3}/(7{,}7\times10^{-4})\simeq8{,}3$. Pour des lois avec les mêmes facteurs de concentration, la voie de cycloaddition, vers C, est donc la plus rapide. C'est la comparaison cinétique suggérée par le sujet ; les unités de $k_{\rm cyclo}$ établissent à elles seules l'ordre global, non la répartition exacte en ordres partiels. On ne doit pas assimiler 8,3 au rapport 96:4 mesuré à une autre température et après 8 h.

**À l'équilibre**, les deux réactions partent des mêmes réactifs. Il suffit donc de comparer leurs $\Delta_rG^\circ$. En $\mathrm{kJ\,mol^{-1}}$, avec $T$ en kelvins :

$$\Delta_rG^\circ_{\rm B}=-58{,}6+0{,}184T.$$

$$\Delta_rG^\circ_{\rm C}=-33{,}5+0{,}151T.$$

À 198 K, les valeurs sont respectivement $-22{,}2$ et $-3{,}6$ ; à 233 K, $-15{,}7$ et $+1{,}7$ ; à 261 K, $-10{,}6$ et $+5{,}9$. B est toujours plus stable. À la température de l'étude temporelle, cela donne :

$$\frac{K_{\rm B}}{K_{\rm C}}=\exp\!\left(\frac{\Delta_rG^\circ_{\rm C}-\Delta_rG^\circ_{\rm B}}{RT}\right)\simeq2{,}0\times10^3.$$

Le milieu froid peut donc être riche en C **sans être à l'équilibre**. Réchauffer facilite l'évolution du mélange vers B ; au cours du suivi temporel, on comprend également pourquoi C peut passer par un maximum avant de disparaître presque complètement. Il n'est pas nécessaire de supposer que les stabilités de B et C s'inversent entre $-75$ et $-40$ °C.

## II.B.3 — Le 3-sulfolène, « donneur » de butadiène

### Q41
> [!INDICATION]
> Chercher la réaction inverse de la formation du cycle soufré. Quel signe du terme entropique favorise-t-il cette réaction quand on chauffe ?

#### Solution

Former un sulfolène à partir de deux partenaires est exothermique, mais défavorisé entropiquement. Dans le modèle fourni pour B, les contributions enthalpique et entropique se compensent vers $58{,}6/0{,}184\simeq318$ K. Au-dessus, le terme entropique domine dans $\Delta_rG^\circ$.

À $105$ °C, soit $378{,}15$ K, l'estimation pour **la formation de l'analogue B** donne $\Delta_rG^\circ\simeq+11{,}0\ \mathrm{kJ\,mol^{-1}}$. La rétroaddition a donc un $\Delta_rG^\circ$ négatif pour cet analogue. Le même raisonnement explique l'emploi du **3-sulfolène comme réservoir de butadiène** :

$$\text{3-sulfolène}\rightleftharpoons\text{butadiène}+\mathrm{SO_2}.$$

Le butadiène libéré est consommé dans la Diels–Alder ; le départ de $\mathrm{SO_2}$, s'il peut s'échapper, favorise également la dissociation. On ne transpose pas quantitativement la température de compensation au 3-sulfolène : A et B du tableau thermodynamique sont des modèles substitués.

### Q42
> [!INDICATION]
> Numéroter les deux carbones du fumarate 1 et 2 dans le cycle final. Suivre leurs esters lors de l'approche du diène par chacune des faces.

#### Solution

Le butadiène apporte quatre carbones et le fumarate en apporte deux. La cycloaddition $[4+2]$ construit un **cyclohexène**. Les carbones centraux du butadiène sont ceux de la double liaison restante : si les deux carbones issus du fumarate sont C1 et C2, elle se situe entre C4 et C5.

La réaction est suprafaciale sur le diénophile : les deux esters qui étaient de part et d'autre de la double liaison du **fumarate** doivent se retrouver sur deux faces différentes du cycle. Le produit de constitution est le **trans-cyclohex-4-ène-1,2-dicarboxylate de diméthyle**. À partir du même hexagone, on dessine :

1. en C1, $\mathrm{CO_2Me}$ en coin plein et, en C2, $\mathrm{CO_2Me}$ en coin hachuré ;
2. en C1, $\mathrm{CO_2Me}$ en coin hachuré et, en C2, $\mathrm{CO_2Me}$ en coin plein.

Ces dessins sont images spéculaires non superposables. Les réactifs et le milieu ne privilégiant aucune face, **3 est obtenu sous forme de deux énantiomères en mélange racémique**. Le fait que 4 soit ensuite utilisé comme stéréoisomère unique ne rend pas cette première cycloaddition énantiosélective.

## Bilan

Trois contrôles sont particulièrement utiles pour refaire le sujet sans aide :

- **Identifier la base de comparaison.** Pour un alliage : atomes, formules ou masses ? Pour une électrode : potentiel ENH ou potentiel relatif à la référence ? Pour le comprimé : concentration dans la cellule ou masse dans l'échantillon entier ?
- **Suivre des atomes précis.** En amidification, suivre le carbone acyle et l'azote ; en Mitsunobu, distinguer les deux oxygènes ; en Diels–Alder, suivre les deux substituants du diénophile. Cela permet de reconstruire les produits sans mémoriser un dessin.
- **Adapter la conclusion à la preuve.** Une stéréochimie compatible n'est pas une preuve de mécanisme unique. En revanche, une puissance en concentration incompatible avec la molécularité prédite suffit à réfuter un acte élémentaire proposé comme mécanisme complet.
