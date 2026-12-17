# Centrale-Supélec PC — Chimie 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d6e96094d5395485bfe6b93650758d8d2e6d4a3f#diff-97bfe16866cc430fefec6987186493178dd97696788ba0331f24cbafce01b752) |

## Présentation du sujet

Le sujet comporte **54 questions en 4 heures**, calculatrice autorisée. Son fil conducteur est l’effet d’un contact orienté entre molécules : il peut allonger une liaison covalente dans un ion, organiser un cristal ou rendre deux faces d’un aldéhyde inégalement accessibles.

- **Partie I, Q1–Q27.** On passe de la couche de valence des halogènes aux liaisons halogène et hydrogène, puis à leurs conséquences sur la cohésion de la glace, les équilibres du diiode et de HF, et la dimension de réseaux cristallins. Les outils de calcul sont le dénombrement dans une maille, le cycle d’enthalpie, l’avancement et la loi d’action de masse.
- **Partie II, Q28–Q54.** On prépare d’abord le catalyseur TADDOL et le diène. La question devient ensuite : quelles extrémités, puis quelles faces, faut-il mettre en regard pour former la lactone voulue ? Enfin, une synthèse à partir du glycidol demande de suivre le devenir d’un centre asymétrique à travers plusieurs changements de fonction.

Une répartition possible est d’accorder environ 1 h 40 à la partie I, 2 h 10 à la partie II et 10 minutes au contrôle des résultats et des schémas. Les séries Q1–Q5, Q16–Q20 et Q28–Q34 sont de bons points d’entrée. Pour Q40–Q46, conserver au brouillon une numérotation du diène et une autre du cycle produit : le C4 du diène **n’est pas** le C4 de la lactone.

## Partie I — Caractéristiques et applications de la liaison halogène

On part d’une propriété locale, la forme du nuage électronique. Selon le problème, l’observable pertinente sera une distance réduite, une énergie de dissociation, une constante d’équilibre ou un nombre de voisins.

**I.A — Atomes d’halogène et ions halogénure**

### Q1
> [!INDICATION]
> Remplir les sous-couches par ordre d’énergie, puis ne conserver que la couche de plus grand nombre quantique principal.

#### Solution

Pour $Z=9$, on place deux électrons en $1s$, deux en $2s$ et les cinq restants en $2p$. La couche $1s$ est interne. La réponse demandée est donc **$2s^2\,2p^5$** : sept électrons de valence, dont un célibataire.

### Q2
> [!INDICATION]
> Comparer la couche externe trouvée pour F à celle qui termine une période.

#### Solution

Le motif externe est $ns^2np^5$. Il manque un électron pour saturer les trois orbitales $p$. Les halogènes forment la **colonne 17 du bloc $p$**, immédiatement à gauche des gaz nobles. En captant un électron, l’atome devient $\mathrm{X^-}$ ; son noyau n’a pas changé, mais le cortège électronique est celui du gaz noble suivant. C’est la justification électronique de la charge usuelle des halogénures.

### Q3
> [!INDICATION]
> Distinguer la taille du nuage et sa réponse à un champ électrique. Quel changement de couche accompagne la descente dans la colonne ?

#### Solution

De F à I, les électrons externes occupent des couches de plus en plus éloignées du noyau. L’écrantage augmente aussi : l’augmentation de la charge nucléaire ne se traduit pas par une contraction de l’ensemble du nuage. Les rayons atomiques de Van der Waals progressent bien dans l’ordre $155<180<190<198$, en pm.

La polarisabilité mesure la facilité d’induire un dipôle. Les électrons les plus externes d’un gros anion diffus sont plus faciles à déplacer par rapport au noyau. Pour les **ions**, on retrouve donc l’ordre $\mathrm{F^-<Cl^-<Br^-<I^-}$, avec les valeurs $13<46<60<89$ dans l’unité du tableau.

> [!PIEGE]
> Le sujet donne des rayons de Van der Waals d’**atomes** et des polarisabilités d’**ions**. Les tendances sont apparentées, mais ce ne sont pas deux mesures sur la même série d’espèces.

**I.B — Caractéristiques structurales de la liaison halogène**

### Q4
> [!INDICATION]
> Dans la définition de l’UIPAC, chercher la région nucléophile du partenaire du diiode.

#### Solution

Le schéma de Lewis de l’ammoniac montre trois liaisons N–H et un doublet libre sur N. C’est ce doublet qui se présente devant l’extrémité électrophile d’un iode. Le contact est **I–I···N**, et non I–I···H. En langage de Lewis, $\mathrm{NH_3}$ donne de la densité ; dans le vocabulaire du sujet, il *accepte* une liaison halogène. Les deux descriptions sont compatibles.

### Q5
> [!INDICATION]
> Compter les positions distinctes de la molécule où peut se fixer un partenaire, et non le nombre total de doublets libres.

#### Solution

Le cycle du 1,4-dioxane contient deux oxygènes éthérés. Chacun peut tourner un doublet vers un donneur de liaison halogène. Une même molécule peut donc servir de pont entre deux partenaires, l’un lié au premier oxygène, l’autre au second : **ditopique signifie « à deux sites de fixation distincts »**.

### Q6
> [!INDICATION]
> Placer d’abord la zone électrophile de X par rapport à la liaison R–X. Examiner ensuite comment l’aptitude à créer cette zone évolue dans la colonne.

#### Solution

Dans le prolongement de R–X, la densité électronique de X est appauvrie par rapport à sa ceinture latérale. B, nucléophile, approche par cette extrémité : **R–X···B est presque rectiligne**. Dans le cas du diiode, R est lui-même un iode. L’autre signature structurale est un contact X···B généralement plus court que la somme des rayons de Van der Waals. Le rapport de réduction normalise la distance par cette somme.

Dans la figure 3, le rapport de réduction passe de 1,01 pour Cl à 0,97 pour Br, puis à 0,89 pour I. Le contact chloré est à la limite du critère et le contact iodé est le plus réduit. À substituants comparables, **I est meilleur donneur que Br, lui-même meilleur que Cl**. Le nuage diffus de l’iode se polarise facilement. Le fluor, absent de la figure 3, attire fortement les électrons et son petit nuage résiste à la déformation. Une liaison C–F très polaire ne signifie donc pas que F présente un bon site donneur axial.

> [!METHODE]
> Une charge partielle est une description globale de l’atome dans la molécule. Pour prévoir une direction de contact, il faut examiner où se situent les régions riches et pauvres en électrons autour de cet atome.

**I.C — Aspects énergétiques des liaisons hydrogène et halogène**

**I.C.1 — Liaison hydrogène dans la glace**

### Q7
> [!INDICATION]
> Dans la structure diamant, choisir un sommet du réseau CFC et chercher ses plus proches voisins parmi les sites tétraédriques occupés.

> [!INDICATION]
> Un trait plein O–H et un contact pointillé H···O ne correspondent pas à la même partie du pont.

#### Solution

Soit $\mathrm{O_0}$ au centre du schéma local. Une représentation spatiale sans ambiguïté consiste à prendre les quatre vecteurs suivants, en unités de $a/4$ :

| Direction du voisin | Pont hydrogène dans cette direction |
|---|---|
| $(+1,+1,+1)$ | $\mathrm{O_0-H_a\cdots O_1}$ |
| $(+1,-1,-1)$ | $\mathrm{O_0-H_b\cdots O_2}$ |
| $(-1,+1,-1)$ | $\mathrm{O_0\cdots H_c-O_3}$ |
| $(-1,-1,+1)$ | $\mathrm{O_0\cdots H_d-O_4}$ |

Ces quatre directions de même longueur pointent vers les sommets d’un tétraèdre. Les deux premiers hydrogènes appartiennent à la molécule centrale ; les deux derniers appartiennent aux voisines. On a donc **coordinence 4, deux ponts donnés et deux ponts acceptés**. Le choix de la paire de directions qui portent les protons centraux est un exemple, non une distinction entre deux types de sites oxygénés.

### Q8
> [!INDICATION]
> La masse volumique donne le paramètre de maille si l’on connaît le nombre de molécules dans la maille conventionnelle.

> [!INDICATION]
> La distance obtenue à partir du vecteur de Q7 est une distance entre deux oxygènes. Identifier la longueur qu’il reste à retrancher.

#### Solution

Les huit sommets et les six faces du réseau CFC comptent pour $8/8+6/2=4$ oxygènes. Sur les huit sites tétraédriques, quatre sont occupés. La masse d’une maille est donc celle de **huit molécules** et son volume est $a^3$. Ainsi :

$$a=\left(\frac{8M_{\mathrm{H_2O}}}{N_A\rho}\right)^{1/3}.$$

Avec $M_{\mathrm{H_2O}}=0{,}018\ \mathrm{kg\,mol^{-1}}$ et $\rho=0{,}92\times10^3\ \mathrm{kg\,m^{-3}}$, on trouve $a\simeq6{,}38\times10^{-10}\ \mathrm m$. Le déplacement vers le voisin a trois composantes de module $a/4$ :

$$d_{\mathrm{O\cdots O}}=\frac{\sqrt3}{4}a\simeq276\ \mathrm{pm}.$$

Dans l’approximation du pont rectiligne, les 276 pm couvrent à la fois O–H et H···O. La longueur cherchée est donc **$276-96\simeq180\ \mathrm{pm}$**, contre 96 pm pour la liaison covalente. Le contact intermoléculaire est presque deux fois plus long.

### Q9
> [!INDICATION]
> Imaginer un état final dans lequel les molécules d’eau n’interagissent plus entre elles, mais restent intactes.

> [!INDICATION]
> Faire le bilan des ponts à rompre pour une mole d’eau en veillant à ce qu’un pont ne soit compté qu’une fois.

#### Solution

La vapeur monomérique est l’état final approprié ; le liquide ne conviendrait pas car il contient encore des liaisons hydrogène. On estime l’enthalpie de sublimation en additionnant les enthalpies de fusion et d’ébullition et en négligeant l’échauffement entre les deux changements d’état.

$$\Delta_\mathrm{sub}H^\circ\simeq\Delta_\mathrm{fus}H^\circ+\Delta_\text{éb}H^\circ\simeq46\ \mathrm{kJ\,mol^{-1}}.$$

Une assemblée de $N$ molécules a $4N$ incidences de ponts sur les molécules, donc seulement $2N$ ponts. La valeur par mole de liaisons vaut **environ $46/2=23\ \mathrm{kJ\,mol^{-1}}$**.

Pour un seul pont, c’est environ $3{,}8\times10^{-20}\ \mathrm J$, soit $0{,}24\ \mathrm{eV}$. Le rapport à la dissociation de O–H est $23/459\simeq0{,}050$.

C’est une **estimation de cohésion moyenne** : on néglige les corrections de capacité thermique entre températures de changement d’état, les interactions autres que les ponts hydrogène et la différence entre énergie interne et enthalpie de dissociation.

> [!PIEGE]
> L’évaporation ne casse pas les liaisons covalentes O–H : on forme de l’eau gazeuse, pas des atomes ni des radicaux.

### Q10
> [!INDICATION]
> Comparer le coût de la fusion au coût de la suppression de tous les ponts pour la même quantité d’eau.

#### Solution

Pour une mole d’eau, rompre tous les ponts coûte, dans ce modèle, $2D_\mathrm{LH}\simeq46\ \mathrm{kJ}$. La fusion ne coûte que $6\ \mathrm{kJ}$. La fraction moyenne rompue est donc :

$$f\simeq\frac{\Delta_\mathrm{fus}H^\circ}{\Delta_\mathrm{sub}H^\circ}\simeq0{,}13.$$

**Environ 13 % des ponts** sont dissociés dans ce bilan. Le rapport $6/23$ compterait des moles de ponts rompus par mole d’eau ; ce n’est pas encore la fraction des ponts initiaux. Il ne s’agit pas non plus de supposer que certains ponts déterminés subsistent indéfiniment dans le liquide.

**I.C.2 — Énergie de la liaison halogène**

### Q11
> [!INDICATION]
> Pour un dimère formé de deux molécules identiques, les deux halogènes peuvent exercer des rôles distincts. Comparer ensuite les énergies en ne changeant qu’un substituant à la fois.

#### Solution

Un schéma possible pour le bromométhane est :

```text
CH3 — Br(donneur) ··· Br(accepteur)
                         |
                        CH3
```

La région axiale du premier Br se présente devant une région latérale riche en électrons du second. Le premier angle, en Br donneur, est proche de l’angle plat ; la seconde liaison C–Br ne prolonge pas la première.

Pour $\mathrm{CH_3X}$, le passage Cl → Br fait passer l’énergie d’interaction de 1,03 à $2{,}48\ \mathrm{kJ\,mol^{-1}}$. Pour $\mathrm{CH_2FX}$, elle passe de 2,16 à $3{,}13\ \mathrm{kJ\,mol^{-1}}$. Le classement attendu de Q6 est respecté. À X fixé, introduire F renforce également le dimère. Son **effet attracteur** retire de la densité par les liaisons et peut approfondir la zone électrophile axiale de X. Le tableau donne des intensités d’association positives, et non les variations d’énergie négatives correspondant à la formation des dimères.

**I.D — Liaison halogène à caractère covalent**

**I.D.1 — Étude structurale de l’anion triiodure**

### Q12
> [!INDICATION]
> Après avoir tracé deux liaisons, compléter les octets terminaux puis placer les électrons restants sur l’atome central.

#### Solution

Le nombre total d’électrons de valence est $3\times7+1=22$. Après formation des deux liaisons, il reste 18 électrons, soit neuf doublets libres. En placer trois sur chacun des iodes conduit au schéma **$[\mathrm{I-I-I}]^-$**. Pour le centre, la charge formelle vaut $7-6-2=-1$ ; chaque iode terminal est formellement neutre.

Pour la géométrie, partir du modèle d’association donné dans le sujet. L’iodure présente un doublet à l’extrémité électrophile du diiode. D’après Q6, il approche dans le prolongement de l’axe I–I. Les trois noyaux sont ainsi alignés, ce qui explique la **géométrie linéaire**.

### Q13
> [!INDICATION]
> Trois vérifications différentes sont nécessaires : la symétrie autour de l’axe, le signe des lobes en regard et le nombre d’électrons à placer.

> [!INDICATION]
> Ne pas confondre la BV du fragment diiode avec la BV de l’ion triiodure déjà constitué.

#### Solution

Choisissons l’axe des trois iodes comme axe $z$. Deux orbitales $p_z$ se recouvrent frontalement. Si les lobes en regard ont le même signe, la densité entre les noyaux augmente : la combinaison est liante. Des signes contraires donnent un nœud internucléaire et une combinaison antiliante. **Les deux combinaisons sont de type $\sigma$**, car une rotation autour de l’axe ne les modifie pas. Des $p$ perpendiculaires à cet axe ne représenteraient pas le même système.

Sur le diiode étiré, $\sigma$ est occupée et $\sigma^*$ vacante. Les repères sous la figure 4 placent l’iodure **au centre** du diiode étiré. Sa $p_z$ occupée a deux lobes de signes opposés, tournés vers les deux iodes terminaux. Examinons le signe des produits de lobes en regard.

- Avec $\sigma$, les deux lobes internes du diiode ont le même signe. Les recouvrements à gauche et à droite se compensent par symétrie. Le recouvrement total avec la $p_z$ centrale est nul.
- Avec $\sigma^*$, les lobes internes du diiode ont des signes opposés. Les deux contributions au recouvrement s’ajoutent. La combinaison liante avec $p_z$ accueille deux électrons et la combinaison antiliante reste vacante. Les deux électrons de $\sigma$ restent dans cette orbitale non mélangée à $p_z$.

Dans la figure 5, la **BV est antiliante sur les deux contacts**. On voit des changements de signe entre lobes voisins et une contribution centrale marquée, en accord avec le niveau vacant de la figure 4. Pour la **HO**, les lobes internes des deux iodes terminaux ont le même signe et il n’y a pas de lobe central visible. Cela correspond à $\sigma$ seule, alors que le diagramme de la figure 4 attribue à la HO un mélange avec $p_z$. L’incohérence porte donc sur la HO. L’écart entre les deux niveaux d’OrbiMol vaut $2{,}75-(-3{,}74)=6{,}49\ \mathrm{eV}$.

### Q14
> [!INDICATION]
> Suivre ce qu’il advient de la composante antiliante du *fragment* $\mathrm{I_2}$ quand l’iodure s’approche.

#### Solution

Dans le modèle d’association où l’iodure approche le diiode par une extrémité, $\sigma^*(\mathrm{I_2})$ est initialement vide. Après interaction, une partie de son caractère se retrouve dans les OM occupées de l’ion. Cette contribution antiliante affaiblit la liaison I–I du diiode initial.

Le modèle symétrique l’exprime autrement : un doublet est liant et l’autre est non liant, pour **deux** intervalles I–I. Qualitativement, une liaison nette est répartie sur les deux, soit un ordre d’environ un demi par contact au lieu de un dans $\mathrm{I_2}$. Une distance plus grande, **293 pm au lieu de 267 pm**, est attendue.

**I.D.2 — Application de la liaison halogène à l’accroissement de solubilité**

### Q15
> [!INDICATION]
> À saturation, distinguer la concentration du diiode moléculaire libre de la quantité totale de diiode qu’on a pu introduire.

> [!INDICATION]
> Écrire un bilan sur l’iodure provenant de KI. Sa concentration libre n’est pas nécessairement 0,5 mol par litre.

#### Solution

Du solide reste en équilibre avec la solution saturée. Dans l’approximation idéale, il impose la même concentration **libre** de diiode que dans l’eau pure, soit $s=1{,}36\times10^{-3}\ \mathrm{mol\,L^{-1}}$. En revanche, la réaction avec l’iodure transfère une partie du diiode dissous vers $\mathrm{I_3^-}$, permettant la dissolution d’une nouvelle quantité de solide.

$$\mathrm{I_2(s)\rightleftharpoons I_2(aq)}$$

$$\mathrm{I_2(aq)+I^-(aq)\rightleftharpoons I_3^-(aq)}$$

Posons $x=[\mathrm{I_3^-}]$. Chaque ion triiodure consomme un iodure issu de KI, d’où $[\mathrm{I^-}]=c_0-x$. En activités idéales :

$$\frac{x}{c_0-x}=K^\circ\frac{s}{c^\circ}\simeq0{,}626.$$

On obtient $x\simeq0{,}192\ \mathrm{mol\,L^{-1}}$, et non une valeur calculée en gardant $[\mathrm{I^-}]=c_0$. La solubilité recherchée compte aussi les molécules restées libres :

$$\boxed{s_\mathrm{tot}=s+c_0\frac{K^\circ s/c^\circ}{1+K^\circ s/c^\circ}\simeq0{,}194\ \mathrm{mol\,L^{-1}}}$$

La multiplication par environ 140 concerne la **solubilité analytique**. À cette concentration saline, l’emploi des concentrations plutôt que des activités est une approximation.

**I.E — Un donneur-accepteur de liaisons hydrogène et halogène, le fluorure d’hydrogène HF**

**I.E.1 — Équilibre en phase gazeuse**

### Q16
> [!INDICATION]
> La composition approchée de l’air est donnée usuellement en fractions volumiques. Que deviennent-elles pour un mélange idéal ?

#### Solution

Pour des gaz parfaits, les fractions volumiques sont les fractions molaires. En approximant l’air sec par quatre cinquièmes de diazote et un cinquième de dioxygène :

$$M_\mathrm{air}\simeq0{,}8M_{\mathrm{N_2}}+0{,}2M_{\mathrm{O_2}}\simeq28{,}8\ \mathrm{g\,mol^{-1}}.$$

On retiendra $29\ \mathrm{g\,mol^{-1}}$. En remplaçant $n$ par $m/\overline M$ dans $PV=nRT$, il vient $\rho=P\overline M/(RT)$.

Dans le rapport à l’air pris **aux mêmes $T$ et $P$**, les facteurs communs disparaissent : **$d=\overline M/M_\mathrm{air}$**, sans unité.

### Q17
> [!INDICATION]
> Quelle mesure concerne une espèce pure, et non une moyenne entre espèces ?

#### Solution

Au départ, toutes les entités gazeuses sont des assemblages, chacun de masse molaire $nM_\mathrm{HF}$. La mesure initiale donne environ $4{,}14\times29=120\ \mathrm{g\,mol^{-1}}$. Un motif HF pèse $20{,}0\ \mathrm{g\,mol^{-1}}$. Le quotient donne l’entier **$n=6$**. Utiliser la mesure finale conduirait à confondre l’assemblage avec le mélange partiellement dissocié.

### Q18
> [!INDICATION]
> Se donner une mole d’assemblage au départ et compter les entités finales en fonction du taux de dissociation.

> [!INDICATION]
> Pour la constante, il faut des pressions partielles à l’équilibre ; les proportions rapportées à la quantité initiale ne sont pas des fractions molaires.

#### Solution

La réaction est $(\mathrm{HF})_6\rightleftharpoons6\,\mathrm{HF}$. Pour une mole initiale, les quantités finales sont $1-\alpha$ et $6\alpha$ moles, soit $1+5\alpha$ moles en tout. La masse de l’échantillon étant conservée, la masse molaire moyenne est divisée par $1+5\alpha$. Il en est de même pour la densité. D’où :

$$\alpha=\frac{d_i/d_f-1}{5}=0{,}20.$$

Il reste 0,8 mol d’hexamère pour 1,2 mol de monomère ; **20 % d’hexamère dissocié ne signifie pas 20 % de HF dans le gaz**. Les pressions partielles sont ici 0,40 et 0,60 bar. Avec $P^\circ=1\ \mathrm{bar}$ :

$$K^\circ=\frac{(p_\mathrm{HF}/P^\circ)^6}{p_6/P^\circ}\simeq0{,}117.$$

Cette constante est sans dimension. Pour une autre pression totale, on ne pourrait pas remplacer directement les activités par les fractions molaires.

### Q19
> [!INDICATION]
> À pression constante, déterminer le signe de l’enthalpie de réaction, puis comparer le quotient et la nouvelle constante juste après le changement de température.

#### Solution

Les molécules HF restent intactes ; c’est l’assemblage stabilisé par des interactions attractives qui se dissocie. Il faut lui apporter de l’énergie : $\Delta_\mathrm rH^\circ>0$. D’après Van’t Hoff, la pente de $\ln K^\circ$ en fonction de $T$ est $\Delta_\mathrm rH^\circ/(RT^2)$, positive.

À pression constante, tant que les fractions molaires n’ont pas encore changé, les pressions partielles et donc le quotient $Q_r$ ne changent pas. Après chauffage, $Q_r<K^\circ(T_\mathrm{nouveau})$. Le système réagit en formant davantage de HF : **$\alpha$ augmente**.

### Q20
> [!INDICATION]
> Faire mentalement une compression rapide d’un facteur donné. De quel facteur est alors multipliée chacune des pressions partielles ?

#### Solution

Si la pression est multipliée par $\lambda>1$ sans changement immédiat de composition, chaque pression partielle est multipliée par $\lambda$. Le monomère intervient à la puissance 6 au numérateur, l’hexamère à la puissance 1 au dénominateur. Le quotient est donc multiplié par $\lambda^5$. Cette fois, la température n’a pas changé : **$K^\circ$ reste fixe**. On a momentanément $Q_r>K^\circ$, d’où réaction en sens inverse et **diminution du taux de dissociation**.

> [!METHODE]
> Séparer l’effet immédiat de la perturbation sur $Q_r$ ou $K^\circ$ et le déplacement chimique qui rétablit leur égalité. Cela évite d’invoquer un déplacement « vers moins de gaz » dans des conditions où la pression partielle ne changerait pas.

**I.E.2 — Équilibre en solution aqueuse**

### Q21
> [!INDICATION]
> Commencer à faible concentration totale, là où l’association de deux unités fluorées est défavorisée. Utiliser ensuite la définition particulière d’une frontière donnée dans le sujet.

#### Solution

À faible pH, l’espèce monofluorée protonée HF prédomine ; à pH plus élevé c’est $\mathrm{F^-}$. Les numéros 1 et 2 correspondent donc respectivement à HF et à $\mathrm{F^-}$. Augmenter la concentration favorise l’espèce associée $\mathrm{HF_2^-}$, domaine 3.

Chacune des deux premières espèces compte un seul F. À leur frontière, l’égalité des concentrations en élément fluor est donc simplement $[\mathrm{HF}]=[\mathrm{F^-}]$. La loi d’action de masse de l’acide, dans le modèle idéal, donne :

$$\mathrm{pH}=pK_a+\log_{10}\frac{[\mathrm{F^-}]}{[\mathrm{HF}]}.$$

Le **$pK_a$ est l’abscisse de la séparation verticale des domaines 1 et 2**. Cette construction reste valable en présence de la troisième espèce. La figure 6 donne **$pK_a\simeq3{,}2$**.

### Q22
> [!INDICATION]
> Chercher un point où les trois contributions au bilan en fluor sont connues en proportion.

> [!INDICATION]
> Passer des contributions en *atomes* de fluor aux concentrations en *espèces* avant d’utiliser le quotient réactionnel.

#### Solution

Écrivons $h=10^{-\mathrm{pH}}$ et $c^\circ=1\ \mathrm{mol\,L^{-1}}$. Le bilan de l’élément est :

$$C=[\mathrm{HF}]+[\mathrm{F^-}]+2[\mathrm{HF_2^-}].$$

Au point commun des trois frontières, chaque terme vaut $C_\mathrm T/3$. Ainsi, $[\mathrm{HF}]_\mathrm T=C_\mathrm T/3$ mais **$[\mathrm{HF_2^-}]_\mathrm T=C_\mathrm T/6$**. L’application de la loi d’action de masse à la réaction écrite dans l’énoncé conduit à :

$$K=h_\mathrm T\frac{(C_\mathrm T/6)c^\circ}{(C_\mathrm T/3)^2}.$$

Par conséquent, si les coordonnées lues sur les deux axes sont $(\mathrm{pH}_\mathrm T,L_\mathrm T)$, avec $L_\mathrm T=\log_{10}(C_\mathrm T/c^\circ)$ :

$$\boxed{K=\frac32\,10^{-\mathrm{pH}_\mathrm T-L_\mathrm T}}$$

Le point triple de la figure 6 se lit vers $(3{,}2\,;\,-0{,}6)$, ce qui donne $K\simeq3{,}8\times10^{-3}$.

Sur la branche 1/3 à $\mathrm{pH}=0$, on lit $\log_{10}(C/c^\circ)\simeq2{,}5$. Puisque $[\mathrm{F^-}]/[\mathrm{HF}]\simeq10^{-3{,}2}$ en ce point, le bilan se réduit à $C\simeq[\mathrm{HF}]+2[\mathrm{HF_2^-}]$.

À la frontière, ces deux contributions sont égales. On a donc $[\mathrm{HF}]\simeq C/2$ et $[\mathrm{HF_2^-}]\simeq C/4$. On retient **$K\simeq h c^\circ/C\simeq3{,}2\times10^{-3}$**. L’écart avec le calcul au point triple est à apprécier au regard de la précision des lectures et du tracé par segments.

### Q23
> [!INDICATION]
> Diviser la constante de Q22 par $K_a$. Quelle réaction d’association obtient-on ?

> [!INDICATION]
> À la frontière, garder d’abord les trois termes du bilan. N’effectuer l’approximation de deux espèces dominantes qu’à la fin.

#### Solution

Soustraire la dissociation de HF à la réaction de Q22 donne $\mathrm{HF+F^-\rightleftharpoons HF_2^-}$. Sa constante est :

$$\frac{K}{K_a}=\frac{[\mathrm{HF_2^-}]c^\circ}{[\mathrm{HF}][\mathrm{F^-}]}.$$

Dans les domaines 2 et 3, les espèces considérées portent respectivement un et deux F. **Sur leur frontière, $[\mathrm{F^-}]=2[\mathrm{HF_2^-}]$**, de sorte que la concentration de l’espèce tierce HF y prend une valeur constante : $[\mathrm{HF}]/c^\circ=K_a/(2K)$. Le bilan de la frontière devient $C=[\mathrm{HF}]+2[\mathrm{F^-}]$. Utilisons maintenant $[\mathrm{F^-}]=K_a[\mathrm{HF}]/h$. Il vient :

$$\frac{C}{c^\circ}=\frac{K_a}{2K}\left(1+2K_a\,10^{\mathrm{pH}}\right).$$

L’équation dans les axes de la figure est le logarithme décimal de cette relation. Du côté où $2K_a\,10^{\mathrm{pH}}\gg1$, elle devient :

$$\boxed{\log_{10}(C/c^\circ)\simeq\mathrm{pH}-2pK_a-\log_{10}K}$$

On explique à la fois la **pente positive unité** de la branche asymptotique et la limite de l’approximation linéaire au voisinage du point triple.

Avec les valeurs retenues aux Q21 et Q22, l’ordonnée à l’origine de cette droite est $-2pK_a-\log_{10}K\simeq-3{,}9$. On retrouve ainsi $\log_{10}(C/c^\circ)\simeq\mathrm{pH}-3{,}9$.

**I.F — Ingénierie cristalline**

**I.F.1 — Structure cristalline des halogénures d’ammonium**

### Q24
> [!INDICATION]
> Écrire deux conditions géométriques différentes : contact entre ions de signes opposés, absence de recouvrement entre deux gros ions.

#### Solution

Choisissons l’origine de la maille de façon que les gros ions, de rayon $R$, soient aux sommets. La distance du petit ion central à l’un d’eux est la moitié de la grande diagonale du cube. Dans le modèle de sphères dures en contact :

$$R+r=\frac{\sqrt3}{2}a.$$

La distance minimale entre deux ions d’un même sous-réseau vaut $a$, pour les ions aux sommets comme pour ceux aux centres de cubes voisins. On doit donc avoir $a\geq2r_+$ et $a\geq2r_-$. En injectant la valeur de $a$ donnée par le contact entre contre-ions, on trouve :

$$
\begin{aligned}
\frac{r_-}{r_+}&\geq\sqrt{3}-1,\\
\frac{r_+}{r_-}&\geq\sqrt{3}-1.
\end{aligned}
$$

La plus contraignante des deux inégalités porte sur le quotient $r/R$. Elle garantit le contact avec huit gros voisins sans recouvrement :

$$\boxed{r/R\geq\sqrt3-1\simeq0{,}732}$$

Si $r$ était plus petit, il resterait du jeu au centre même lorsque les sphères des sommets se touchent. Cela explique le **sens** de l’inégalité.

### Q25
> [!INDICATION]
> Vérifier séparément pour chacun des deux sels quel ion est le plus petit.

#### Solution

Pour le chlorure d’ammonium, le cation de rayon 148 pm est le petit ion ; le quotient est $148/181\simeq0{,}818$. Pour le fluorure, c’est l’anion de 136 pm qui est le plus petit ; le quotient devient $136/148\simeq0{,}919$. Les deux valeurs sont supérieures à 0,732 : **la coordinence cubique 8 est géométriquement possible dans les deux cas**. On ne peut pas en conclure que les deux cristaux ont effectivement cette structure.

### Q26
> [!INDICATION]
> Quelles directions particulières le modèle de sphères dures fait-il disparaître sur le cation ammonium ?

#### Solution

Les quatre liaisons N–H de l’ammonium pointent vers les sommets d’un tétraèdre. Chaque H peut établir un pont N–H···F avec un fluorure. Ce dernier, petit anion à charge concentrée, est un bon accepteur de liaisons hydrogène. Une organisation tétraédrique tire donc parti de **quatre interactions orientées par ammonium**, avec quatre partenaires autour de chaque ion dans le réseau décrit.

Le rapport des rayons testait la possibilité d’un arrangement isotrope. Il ne comparait pas les énergies de cet arrangement et d’un réseau à liaisons hydrogène : il n’y a pas de contradiction.

**I.F.2 — Matériaux polymères**

### Q27
> [!INDICATION]
> Dessiner une direction de propagation pour chaque site actif. Plusieurs sites peuvent être colinéaires, coplanaires ou tétraédriques.

#### Solution

- **PHBN, 1D.** À une extrémité, C–X donne la liaison ; à l’autre, l’azote du nitrile l’accepte. La répétition tête-à-queue prolonge la chaîne dans la même direction.
- **Pyrazine + PIFB, 1D.** La pyrazine offre deux N opposés et PIFB deux I opposés. Suivre $\mathrm{N\cdots I}$ à travers un donneur puis $\mathrm{I\cdots N}$ à travers un accepteur fait progresser dans une chaîne alternée.
- **Iodure + TIFB, 2D.** Les axes des quatre C–I ne sont plus tous colinéaires, mais ils sont dans le plan du benzène. Avec des iodures qui relient plusieurs donneurs, le motif de connexion attendu est une nappe.
- **Chlorure + $\mathrm{CBr_4}$, 3D.** Les quatre axes C–Br partent dans les directions d’un tétraèdre. Leur connexion par des chlorures permet la propagation hors de tout plan.

> [!METHODE]
> La dimension d’un réseau est le nombre de directions indépendantes dans lesquelles les connexions se poursuivent. Compter quatre sites ne suffit pas à départager une nappe et un réseau tridimensionnel ; il faut regarder leur géométrie et supposer qu’ils participent aux ponts.

## Partie II — Liaison hydrogène et organocatalyse en synthèse organique

Dans cette partie, il est utile de conserver deux dessins au brouillon : le cycle du TADDOL avec ses bras carbinols, et la chaîne numérotée C1 à C4 du diène. Ils permettent de suivre les mécanismes sans déplacer artificiellement les centres asymétriques.

**II.A — Préparation des catalyseurs TADDOL**

### Q28
> [!INDICATION]
> Comparer les extrémités de 1 et 2. Il n’est pas nécessaire de modifier le diol central à cette étape.

#### Solution

Les deux groupes carboxyle sont devenus des esters méthyliques. On réalise une **estérification de Fischer** : méthanol en large excès, catalyse acide, par exemple par une petite quantité d’acide sulfurique, chauffage à reflux. Il se forme deux molécules d’eau par molécule de diester produite. L’excès de méthanol déplace l’équilibre vers 2. Les groupes OH secondaires restent disponibles pour la formation du cycle à l’étape suivante.

### Q29
> [!INDICATION]
> Un diol vicinal réagit avec une cétone selon le mécanisme d’acétalisation. Repérer l’origine de l’oxygène qui sort sous forme d’eau.

#### Solution

Un acide de Brønsted tel que **l’APTS** convient. On utilise la propanone en excès et on évite un milieu riche en eau, puisque l’acétalisation est réversible.

1. L’oxygène de la propanone est protoné. Le carbone du carbonyle devient plus électrophile.
2. Le doublet d’un OH du tartrate attaque ce carbone, tandis que les électrons de $\pi(\mathrm{C=O})$ vont sur O. La déprotonation de l’oxonium donne un hémicétal.
3. Le OH dérivé de l’oxygène de la propanone est protoné. Le départ d’eau donne un intermédiaire oxocarbénium stabilisé par l’oxygène du tartrate déjà lié.
4. Le second OH attaque intramoléculairement le centre électrophile. La fermeture à cinq chaînons puis la déprotonation donnent **3**, avec régénération du catalyseur.

Les deux oxygènes du cycle proviennent donc du **tartrate**, tandis que le carbone portant les deux méthyles provient de la propanone.

### Q30
> [!INDICATION]
> Compter les électrons autour du bore, pas ceux autour des fluors.

#### Solution

Chacune des trois liaisons B–F compte pour un doublet autour de B. Le bore, tricoordonné, est donc entouré de six électrons et possède une orbitale vacante susceptible de recevoir un doublet. Le motif réactif est $\mathrm{O:\to BF_3}$, notamment à partir d’un oxygène carbonylé. **Acide de Lewis signifie accepteur de doublet**, sans transfert de proton nécessaire.

### Q31
> [!INDICATION]
> Marquer d’un astérisque les deux centres de départ. À quelle étape du mécanisme aurait-on la possibilité d’inverser l’un d’eux, ou de créer un nouveau centre ?

#### Solution

Le mécanisme fait travailler les **oxygènes** des liaisons C*–OH. Aucune liaison entre un de ces oxygènes et son carbone asymétrique n’est rompue. Les deux configurations du tartrate sont transmises au produit $(4R,5R)$. Le centre autrefois carbonylé est tétraédrique dans l’acétonide, mais il porte **deux méthyles identiques** : ce n’est pas un troisième centre asymétrique.

La formation de 3 est donc **non stéréosélective**. L’obtention d’un seul stéréoisomère s’explique par la conservation des configurations du tartrate énantiopur et l’absence de nouveau centre stéréogène.

### Q32
> [!INDICATION]
> Traiter d’abord un seul groupe ester et compter combien de groupes aryle apparaissent dans le produit issu de cet ester.

> [!INDICATION]
> Après la première addition, examiner si l’intermédiaire tétraédrique porte un groupe susceptible de partir.

#### Solution

Écrivons un ester de 3 sous la forme $\mathrm{R-C(=O)OMe}$, où R appartient au dioxolane. L’aryle de $\mathrm{ArMgBr}$, ici le 2-naphtyle, joue le rôle de nucléophile carboné.

- **Addition-élimination.** La liaison C–Mg fournit le groupe Ar qui s’additionne au carbonyle. L’intermédiaire $\mathrm{R-C(Ar)(OMe)O^-}$ reforme C=O en expulsant $\mathrm{MeO^-}$ ; il apparaît une cétone $\mathrm{R-C(=O)Ar}$.
- **Seconde addition.** Cette cétone réagit à son tour avec $\mathrm{ArMgBr}$ et forme $\mathrm{R-C(Ar)_2O^-}$ sous forme magnésienne. Il n’y a plus de méthoxyle à expulser.
- **Traitement aqueux.** L’alcoolate est protoné ; on obtient $\mathrm{R-C(Ar)_2OH}$.

Le même enchaînement a lieu sur le second ester. Le bilan exige donc **quatre additions d’aryle par molécule de 3**. Les 80 mmol théoriques de réactif magnésien pour 10 mmol de diester constituent un excès sur ce minimum de 40 mmol.

### Q33
> [!INDICATION]
> Chercher dans le produit une fonction stable vis-à-vis du réactif de Grignard mais fragile en milieu fortement acide.

#### Solution

Il faut terminer les additions en protonant les deux alcoolates et détruire le réactif magnésien excédentaire. L’eau et l’ammonium d’une solution saturée de $\mathrm{NH_4Cl}$ permettent ces protonations. Un milieu fortement chlorhydrique apporterait une acidité inutile : il pourrait catalyser l’hydrolyse du **cétal cyclique** formé en Q29. On choisit donc un arrêt modérément acide qui fournit les alcools en préservant le dioxolane.

### Q34
> [!INDICATION]
> Pour chaque opération, préciser ce qui est éliminé et surtout dans quelle fraction se trouve le produit à conserver.

#### Solution

La **décantation** fournit une phase organique contenant le TADDOL lipophile et une phase aqueuse contenant notamment les sels. Cette dernière peut encore contenir du produit : les **trois extractions à l’éther** le font repasser dans des fractions organiques successives, que l’on réunit à la première.

Le **sulfate de sodium anhydre** retient l’eau résiduelle de la phase organique. Après séparation du solide desséchant, la concentration sous vide retire les solvants à température modérée ; le résidu est le *brut*, non le produit nécessairement pur. Enfin, la **chromatographie flash** sépare les constituants selon leurs affinités pour la silice et pour le toluène. Les fractions de 4 fournissent le TADDOL blanc.

> [!PIEGE]
> Le lavage ou l’extraction à l’éther, le séchage sur un sel et l’évaporation n’éliminent pas les mêmes constituants. « Purifier le produit » ne précise pas le rôle de chacune de ces étapes.

**II.B — Réaction hétéro Diels-Alder et organocatalyse par liaison hydrogène**

**II.B.1 — Préparation du diène de Brassard 5**

### Q35
> [!INDICATION]
> Commencer par les intégrations 9H et 3H. Pour les trois H restants, distinguer un CH isolé et un $\mathrm{CH_2}$ situé à une extrémité du diène.

#### Solution

Écrivons $\mathrm{C1=C2-C3=C4}$ : C1 porte OMe et $\mathrm{OSiMe_3}$, C2 porte H, C3 porte OMe, C4 est $\mathrm{CH_2}$. Cette écriture permet l’attribution suivante :

| Signal | Protons et justification |
|---|---|
| 0,26 ppm, s, 9H | $\mathrm{Si(CH_3)_3}$ : trois méthyles équivalents, très blindés. |
| 3,56 et 3,57 ppm, s, 3H chacun | $\mathrm{OCH_3}$ sur C1 et C3 : deux environnements distincts, sans attribution individuelle imposée. |
| 4,36 ppm, s, 1H | H vinylique en C2 ; il n’a pas de voisin protoné sur C1 ou C3. |
| 3,99 et 4,03 ppm, d, 1H chacun | Les deux protons vinyliques en C4. |

La rotation autour de C3=C4 est bloquée : par rapport à OMe en C3, un H de C4 est cis, l’autre trans. Ils sont chimiquement distincts et **se couplent entre eux à travers deux liaisons**. Chacun donne un doublet par couplage avec l’autre. Un éventuel couplage lointain avec H sur C2 n’est pas résolu dans le tableau.

### Q36
> [!INDICATION]
> Dessiner la base conjuguée après arrachement d’un H de C4. Jusqu’où peut-on déplacer les électrons sans déplacer de noyau ?

#### Solution

Dans 8, la chaîne est $\mathrm{MeO-C(=O)-CH=C(OMe)-CH_3}$. Un H du méthyle est en position allylique. Après son départ comme proton, le doublet de C4 peut former C3=C4 ; l’ancienne liaison C2=C3 fournit alors un doublet à C2. Or C2 est en position $\alpha$ du carbonyle : ce doublet peut à son tour former C1=C2 en repoussant les électrons de C=O sur l’oxygène.

La charge négative n’est donc pas localisée sur le carbone du méthyle. **La délocalisation jusqu’à l’oxygène stabilise la base conjuguée** et explique que ces H soient plus acides que ceux d’un méthyle d’alcane.

### Q37
> [!INDICATION]
> Traduire le raisonnement de Q36 par des formes mésomères. Puis se demander pourquoi on utilise l’amidure encombré plutôt que le butyllithium de départ.

#### Solution

Avec $\mathrm{Li^+}$ comme contre-ion, les principaux contributeurs sont :

$$
\begin{aligned}
&\phantom{\longleftrightarrow}\ \mathrm{MeO-C(=O)-CH=C(OMe)-CH_2^-}\\
&\longleftrightarrow\ \mathrm{MeO-C(=O)-CH^--C(OMe)=CH_2}\\
&\longleftrightarrow\ \mathrm{MeO-C(O^-)=CH-C(OMe)=CH_2}.
\end{aligned}
$$

Ce sont trois écritures d’un **même diénolate**. Le LDA est assez basique pour arracher le proton ; ses deux groupes isopropyle le rendent encombré et moins enclin à une addition nucléophile sur le carbonyle. Le THF anhydre évite la protonation immédiate de l’amidure ou du diénolate. Lors du piégeage, le doublet de l’oxygène attaque Si dans $\mathrm{Me_3SiCl}$, avec départ de chlorure : on comprend pourquoi le produit 5 porte un **O-silyle** et conserve deux doubles liaisons C=C.

### Q38
> [!INDICATION]
> Le LDA n’est pas introduit sous forme isolée. Vérifier sa quantité maximale avant de désigner le limitant de la préparation du diène.

#### Solution

La formation du LDA consomme un équivalent de $n$-BuLi par équivalent de diisopropylamine. Les 70 mL à $1{,}6\ \mathrm{mol\,L^{-1}}$ apportent 112 mmol de $n$-BuLi, pour 118 mmol d’amine. On dispose théoriquement de **112 mmol de LDA**. Le protocole annonce 100 mmol d’ester 8 et 156 mmol de chlorosilane : 8 est limitant, avec un maximum de 100 mmol de diène.

$$\boxed{\eta=\frac{78\ \mathrm{mmol}}{100\ \mathrm{mmol}}=78\,\%}$$

Il faut préciser la base du calcul. Par exemple, le diène dessiné, $\mathrm{C_9H_{18}O_3Si}$, a une masse molaire d’environ $202\ \mathrm{g\,mol^{-1}}$ : les mentions « 13,6 g » et « 78 mmol » ne sont pas équivalentes. Le résultat ci-dessus utilise uniformément les **mmol annoncées**, plutôt que de combiner deux jeux de données incompatibles.

### Q39
> [!INDICATION]
> Sur la double liaison non terminale, comparer les deux groupes qui commencent par O en examinant l’atome lié à cet O.

#### Solution

C3=C4 ne donne pas d’isomérie géométrique car C4 porte deux H. Sur C1=C2, chacun des carbones porte deux groupes différents. En C1, au premier rang on compare O à O ; au rang suivant, Si précède C. Le groupe $\mathrm{OSiMe_3}$ est donc prioritaire sur OMe. Sur C2, le fragment commençant par C3 est prioritaire sur H.

Le produit **$E$** place ces deux groupes prioritaires de côtés opposés de C1=C2. Cela éloigne le groupe silyloxy, volumineux, du reste de la chaîne conjuguée. Une moindre gêne au cours de la formation du diénolate de géométrie appropriée et de son piégeage est une interprétation raisonnable. Le taux élevé d’un isomère n’établit pas que les deux diènes finaux ont été mis à l’équilibre : la géométrie peut être fixée au stade anionique.

**II.B.2 — Réaction hétéro Diels-Alder avec le diène de Brassard**

### Q40
> [!INDICATION]
> Faire deux comparaisons distinctes : l’écart énergétique entre orbitales partenaires, puis l’appariement des atomes porteurs de leurs lobes.

> [!INDICATION]
> Partir du cycle 6 pour remonter aux deux nouvelles liaisons. Le carbone portant les deux substituants oxygénés du diène n’a pas perdu son identité.

#### Solution

Les deux écarts possibles, calculés avec les orbitales des partenaires isolés, sont :

| Interaction | Écart BV − HO |
|---|---:|
| HO(5bis) → BV(benzaldéhyde) | $5{,}68-(-5{,}69)=11{,}37\ \mathrm{eV}$ |
| HO(benzaldéhyde) → BV(5bis) | $7{,}32-(-7{,}67)=14{,}99\ \mathrm{eV}$ |

On retient **le diène comme donneur électronique** et le carbonyle comme accepteur. Mais retourner le carbonyle devant le diène ne change aucune des quatre énergies du tableau. Pour expliquer la régiosélectivité, il faut donc un argument supplémentaire.

Dans 6, C1 du diène est lié à l’oxygène provenant du benzaldéhyde ; C4 est lié au carbone qui porte Ph. Avec le diène s-cis, les lobes qui se font face peuvent se raccorder suivant le schéma de phase :

```text
extrémités de la HO        C1 (+), petit    C4 (−), grand
                           :                :
extrémités de la BV        O  (+), petit    C  (−), grand
```

Les liaisons $\sigma$ nouvelles sont les deux colonnes de ce schéma, et C2=C3 est la double liaison résiduelle. Dans la HO de 5bis de la figure 13, le lobe terminal en C4 est plus développé qu’en C1. Dans la BV du benzaldéhyde, le lobe du côté du carbone carbonylé est plus étendu que celui du côté de O. L’appariement des deux lobes de grande amplitude maximise le recouvrement principal C4···C. Associé au recouvrement C1···O, il explique qualitativement **l’obtention majoritaire de 6**.

**Portée de 5bis.** Le modèle conserve quatre carbones conjugués et des substituants à oxygène donneurs par mésomérie. En revanche, les OH peuvent former des liaisons hydrogène différentes ; l’encombrement du silyle disparaît et C1 porte deux OH identiques. Dans la conformation optimisée de la figure 13, les carbones C1 et C4 sont de part et d’autre de C2–C3 : le diène calculé est s-trans. Il faut le faire tourner autour de C2–C3 pour obtenir le conformère s-cis réactif. De plus, le calcul représente des partenaires isolés. Ces limites rendent la comparaison des amplitudes qualitative.

### Q41
> [!INDICATION]
> Quel doublet se lie à l’aluminium, et laquelle des deux orbitales de l’interaction principale faut-il stabiliser pour rapprocher leurs niveaux ?

#### Solution

L’aldéhyde se coordonne par son oxygène à l’aluminium déficient en électrons : $\mathrm{PhCH=O:\to AlEt_2Cl}$. Cette interaction polarise davantage le carbonyle et stabilise son orbitale acceptrice $\pi^*$. **La BV du diénophile descend en énergie.** Son écart avec la HO du diène diminue ; la stabilisation apportée par leur interaction au cours de la formation des liaisons augmente. C’est une interprétation de l’abaissement de la barrière d’activation. Elle ne suppose pas que le catalyseur change la constante d’équilibre de la réaction globale.

**II.B.3 — Étude d’une voie énantiosélective de la réaction hétéro Diels-Alder**

### Q42
> [!INDICATION]
> Lire l’ordre R/S des colonnes. Pour construire ensuite un dessin, départager le carbone ipso de Ph et le méthylène du cycle par les règles CIP.

#### Solution

Dans chacune des expériences 1 à 4, le deuxième terme du rapport R/S est le plus grand. Le produit majoritaire a donc la configuration **$S$ au carbone 6** de la lactone. Pour la représenter, suivre le cycle depuis son oxygène : O1–C2(=O)–C3H=C4(OMe)–C5H₂–C6H(Ph)–O1.

Les quatre ligands de C6 sont O1, Ph, C5 et H. Pour les deux premiers atomes carbonés concurrents, le carbone de Ph présente la liste $(\mathrm C,\mathrm C,\mathrm C)$ en tenant compte de la double liaison aromatique, alors que C5 présente $(\mathrm C,\mathrm H,\mathrm H)$. L’ordre final est donc **O1 > Ph > C5 > H**. Une projection de Fischer locale est :

```text
         H
         |
  Ph —  C6  — O1
         |
        C5
```

Les deux liaisons verticales s’éloignent de l’observateur. H est donc en arrière ; le parcours O1 → Ph → C5 est antihoraire, comme exigé.

### Q43
> [!INDICATION]
> Construire des paires d’expériences où un seul paramètre change. Pour la comparaison restante, noter quels paramètres changent ensemble.

> [!INDICATION]
> Rendement et excès énantiomérique ne mesurent pas la même chose. Un catalyseur peut modifier l’un sans changement observable de l’autre.

#### Solution

**Choix des aryles.** À $25\,^\circ\mathrm C$, même durée et même charge, 4a donne 30 % de produit à peine enrichi (46/53), 4b en donne 40 % avec un rapport 25/75. À $-30\,^\circ\mathrm C$ et 0,1 équivalent, le 1-naphtyle (4) donne 50 % de produit avec un rapport voisin de 15/86. Le 2-naphtyle (5) donne 40 % d’un mélange 50/50. La position d’attache du naphtyle modifie la région de l’espace masquée autour du carbonyle.

**Température et durée.** Entre 2 et 3, l’enrichissement en $S$ augmente et le rendement passe de 40 à 70 %. Si deux approches du carbonyle lié ont des barrières différentes, le refroidissement peut accroître leur discrimination ; l’association par liaison hydrogène peut également être favorisée. Mais la durée est passée de 12 à 24 h : le tableau ne démontre pas qu’une baisse de température, à elle seule, augmente le rendement.

**Charge catalytique.** Les expériences 3 et 4 isolent mieux ce facteur. Doubler la charge, de 0,1 à 0,2 équivalent, augmente le rendement de 50 à 70 % en 24 h, sans variation détectable du rapport des énantiomères. C’est compatible avec plus de substrat transformé par la même voie sélective.

Le meilleur essai présenté est donc **3 : $(R,R)$-4b, 0,2 équivalent, $-30\,^\circ\mathrm C$, 24 h**. Son excès énantiomérique en faveur de $S$ vaut environ $(86-15)/(86+15)\simeq70\,\%$ ; le rendement est également 70 %, mais cette égalité numérique est fortuite.

### Q44
> [!INDICATION]
> Dans un motif de deux alcools liés entre eux, identifier quel OH est donneur du pont interne et quel OH peut encore diriger son proton vers un substrat.

#### Solution

Le 1,3-dioxolane $(4R,5R)$ porte sur chacun de ses CH un bras $\mathrm{C(Ar)_2OH}$, où Ar est le 2-naphtyle. Le dessin simplifié conserve la position gauche ou droite des deux OH de la figure 15.

```text
              C(Me)2
             /      \
            O        O
            |        |
           CH ————— CH
            |        |
          CAr2      CAr2
            |        |
            Oa–Ha···Ob–Hb···O=CHPh
```

Le premier alcool, à gauche, donne le pont interne $\mathrm{O_a-H_a\cdots O_b}$. L’oxygène du OH de droite accepte ce pont par un doublet. Si la conformation est conservée en solution, son proton **$H_b$, dirigé vers l’extérieur**, peut établir le pont avec l’oxygène du benzaldéhyde.

### Q45
> [!INDICATION]
> Fixer d’abord C1 en face de O et C4 en face du carbone aldéhydique. Il reste à choisir la face du carbonyle et la position endo de Ph.

> [!INDICATION]
> Nommer la face en regardant l’aldéhyde depuis le réactif qui approche. Vérifier la configuration avec les priorités du *produit*.

#### Solution

Voici deux plans superposés, vus depuis le diène vers l’aldéhyde. Les colonnes de C1 et C4 se projettent respectivement sur O et sur le carbone du carbonyle :

```text
Plan de l’aldéhyde :              H
                                 /
                     O ======== C
                                 \
                                  Ph

Plan du diène, plus proche :
                     C1         C4
                       \\     //
                         C2–C3
```

Le diène est en conformation **s-cis** autour de C2–C3 et conserve la géométrie $E$ de C1=C2 : $\mathrm{OSiMe_3}$ est opposé à la suite de la chaîne ; C3 porte OMe. Ph est orienté du côté de la partie intérieure conjuguée C2–C3. Cette approche **endo** autorise le troisième recouvrement indiqué ci-dessous, entre les systèmes $\pi$.

| Lobe de la HO du diène | Lobe en regard de la BV du benzaldéhyde | Interaction |
|---|---|---|
| C1 (+) | O (+) | Principale |
| C4 (−) | C aldéhydique (−) | Principale |
| C3 (−) | C ipso de Ph (−) | Secondaire |

Une approche sur l’autre face avec le même appariement conserverait la régiochimie mais inverserait le centre issu de l’aldéhyde.

Sur le carbonyle plan, l’ordre des trois groupes est O, Ph, H. Vu depuis le diène sur le dessin, leur parcours est antihoraire : **c’est la face Si**. Dans la lactone, la nouvelle liaison vers le diène arrive au rang 3, après O et Ph mais avant H. Avec cet ordre on obtient bien **$(6S)$-7**, en accord avec Q42. Le changement ultérieur au carbone acétalique de 6 ne rompt aucune liaison au centre portant Ph.

### Q46
> [!INDICATION]
> Couper mentalement les deux liaisons formées par la HDA. Quel substituant doit porter l’aldéhyde pour retrouver la chaîne latérale de la cible ?

> [!INDICATION]
> « Même face de l’aldéhyde » n’implique pas toujours « même lettre R ou S ». Refaire le classement CIP avec la nouvelle chaîne latérale.

#### Solution

Dans la cible, Ph n’est pas directement lié à C6 : deux méthylènes le séparent du cycle. Le partenaire carbonylé recherché est donc $\mathrm{PhCH_2CH_2CHO}$. Une préparation possible à partir de $\mathrm{PhCHO}$ est la suivante :

1. Former le produit d’**aldolisation croisée** par addition de l’énolate d’éthanal au benzaldéhyde : $\mathrm{PhCH(OH)CH_2CHO}$. Une addition contrôlée de l’éthanal limite son autoaldolisation. Par déshydratation, obtenir l’aldéhyde conjugué $\mathrm{PhCH=CHCHO}$.
2. Protéger le carbonyle par l’éthane-1,2-diol en catalyse acide avec élimination d’eau. Hydrogéner C=C sous $\mathrm{H_2}$ en présence de Pd, sans conditions de réduction du noyau aromatique. Hydrolyser ensuite l’acétal par l’eau en catalyse acide. On dispose ainsi du **3-phénylpropanal** ; il faut un carbonyle libre pour la HDA.
3. Ajouter le diène de Brassard sous catalyse **$(S,S)$-4b**, dans des conditions favorisant la discrimination des faces, puis transformer l’adduit fragile en lactone par traitement légèrement acide.

Pour justifier le choix du catalyseur, comparer les listes CIP en C6. Dans 7, Ph précédait C5. Dans la cible, le premier $\mathrm{CH_2}$ de la chaîne latérale et C5 présentent tous deux $(\mathrm C,\mathrm H,\mathrm H)$. Au rang suivant, C4 du cycle est lié notamment à l’oxygène méthoxy, alors que le deuxième $\mathrm{CH_2}$ de la chaîne ne présente que C et H. **C5 passe devant la chaîne latérale.** La même disposition spatiale que dans $(6S)$-7 serait donc désignée $R$. L’énantiomère du catalyseur inverse la préférence de face et rend **la $(S)$-dihydrokawaïne** majoritaire.

> [!PIEGE]
> Utiliser directement le catalyseur $(R,R)$ parce qu’il donnait « du $S$ » au tableau 3 négligerait cette permutation de priorités. Un catalyseur reconnaît un environnement spatial, pas une lettre CIP.

**II.C — Synthèse de la (−)-pestalotine et d’un de ses analogues non naturels**

**II.C.1 — Synthèse de l’aldéhyde 9 intervenant dans la réaction hétéro Diels-Alder**

### Q47
> [!INDICATION]
> En cas d’égalité entre les deux ligands commençant par $\mathrm{CH_2}$, poursuivre la comparaison au-delà des oxygènes, en tenant compte de la fermeture du cycle.

#### Solution

Le glycidol possède un seul centre stéréogène, le carbone substitué de l’oxirane. L’oxygène directement lié à ce carbone est premier et H est dernier. Les deux ligands carbonés présentent tous deux $(\mathrm O,\mathrm H,\mathrm H)$ au rang suivant. En poursuivant le long de l’oxygène, la branche du cycle mène à un carbone, celle de $\mathrm{CH_2OH}$ à un hydrogène. Le classement est donc :

$$\mathrm{O_{cycle}>CH_{2,cycle}>CH_2OH>H}.$$

Dans la figure 18, la liaison du centre vers l’oxygène du cycle est en coin plein et H, implicite, est à l’arrière. Le parcours des trois premières priorités va du bas gauche vers le haut gauche, puis vers la droite. Il est horaire. Le composé de départ est donc **$(R)$-(+)-glycidol**.

### Q48
> [!INDICATION]
> Une substitution arrière sur un carbone portant trois phényles serait très encombrée. Examiner l’autre possibilité de rupture de la liaison C–Cl.

#### Solution

Posons $\mathrm{Tr=CPh_3}$. La liaison Tr–Cl peut s’ioniser en une paire $\mathrm{Tr^+,Cl^-}$, car la charge positive du cation trityle est délocalisable sur les trois noyaux phényles. Dans ce mécanisme de type $\mathrm{S_N1}$ :

1. le doublet de la liaison C–Cl part avec Cl ;
2. un doublet de l’oxygène **alcoolique** du glycidol se lie au carbone de $\mathrm{Tr^+}$, ce qui forme un oxonium $\mathrm{R-O(H)^+-Tr}$ ;
3. $\mathrm{Et_3N}$ enlève le proton de cet oxonium ; on obtient 10 et du chlorure de triéthylammonium.

On a protégé l’alcool sous forme $\mathrm{CH_2OTr}$ **sans ouvrir l’époxyde** ni substituer au carbone stéréogène. La base sert à capter le proton ; elle n’a pas à transformer quantitativement l’alcool en alcoolate avant la réaction.

### Q49
> [!INDICATION]
> Étiqueter séparément les deux carbones de l’époxyde et son oxygène. Lors de l’ouverture, sur lequel des deux carbones l’oxygène reste-t-il fixé ?

> [!INDICATION]
> Dessiner aussi le produit de l’attaque concurrente en respectant l’inversion au carbone effectivement attaqué.

#### Solution

Avec un réactif de Grignard, l’ouverture se décrit par l’attaque arrière d’un carbone de l’époxyde, avec rupture simultanée de sa liaison à O. Le $\mathrm{CH_2}$ du cycle est plus accessible que le CH portant $\mathrm{CH_2OTr}$. Le groupe $n$-propyle s’ajoute sur ce $\mathrm{CH_2}$ ; à partir du centre stéréogène, le fragment qui en résulte est donc **$n$-butyle**, et non propyle. L’oxygène resté sur le centre substitué est un alcoolate, ensuite protoné par le traitement aqueux.

Le composé **11** est ainsi $\mathrm{TrOCH_2-CH(OH)-CH_2CH_2CH_2CH_3}$. L’attaque concurrente au centre substitué laisserait l’oxygène sur le $\mathrm{CH_2}$ terminal et conduirait à $\mathrm{TrOCH_2-CH(}n\mathrm{Pr)-CH_2OH}$. Projections de Fischer, verticales en arrière :

```text
        produit 11                 produit concurrent
          CH2OTr                         CH2OTr
             |                              |
       HO — C* — H                    H — C* — n-Pr
             |                              |
           n-Bu                           CH2OH
```

Le deuxième composé est un **régioisomère**, pas l’énantiomère de 11. Il exigerait une substitution au carbone le plus encombré et une inversion en ce centre. Pour 11, la géométrie du centre de départ est conservée, mais $\mathrm{CH_2OTr}$ précède maintenant $n$-Bu dans l’ordre CIP : le descripteur est $S$.

### Q50
> [!INDICATION]
> La nouvelle liaison à former est O–$\mathrm{CH_2Ph}$. Choisir de quel côté la former par substitution pour ne pas toucher au centre asymétrique.

#### Solution

Le seul OH libre est celui du carbone secondaire. On prépare son alcoolate par $\mathrm{NaH}$ en milieu anhydre, par exemple dans le THF ; la formation de $\mathrm{H_2}$ accompagne la déprotonation. On ajoute ensuite un électrophile benzylique tel que **$\mathrm{PhCH_2Br}$**. L’alcoolate attaque son carbone $\mathrm{CH_2}$ par substitution nucléophile avec départ de bromure.

Le produit est **12 : $\mathrm{TrOCH_2-CH(OCH_2Ph)-}n\mathrm{Bu}$**. L’éther tritylique supporte ces conditions basiques. Comme la substitution a lieu sur le benzyle et non en C*, la configuration spatiale du centre est conservée.

### Q51
> [!INDICATION]
> Après protonation de l’éther, deux liaisons C–O pourraient en principe se rompre. Comparer les cations que produiraient ces ruptures.

#### Solution

Écrivons 12 sous la forme $\mathrm{R-O-CPh_3}$, la chaîne R portant toujours l’éther benzylique secondaire. L’APTS protone l’oxygène tritylique. Si les électrons de la liaison O–$\mathrm{CPh_3}$ reviennent sur O, on forme un alcool neutre $\mathrm{R-OH}$ et le cation trityle stabilisé. La coupure dans l’autre sens qui produirait un carbocation primaire sur la chaîne est défavorable.

L’alcool libéré est **$\mathrm{HOCH_2-CH(OCH_2Ph)-}n\mathrm{Bu}$ (13)**. En milieu hydraté, l’eau peut capter $\mathrm{Ph_3C^+}$, puis l’oxonium perd un proton. Le bilan de détritylation est :

$$\mathrm{R-O-CPh_3+H_2O\longrightarrow R-OH+Ph_3COH}.$$

On rend ainsi compte de la formation d’**une mole de triphénylméthanol par mole de 13**, sans consommation stœchiométrique d’acide. L’éther benzylique, moins labile dans ces conditions, reste sur le centre secondaire.

### Q52
> [!INDICATION]
> Envisager deux difficultés en l’absence de protection : l’une pendant la réaction magnésienne, l’autre après l’ouverture de l’époxyde.

#### Solution

Un alcool libre protonerait $\mathrm{C_3H_7MgBr}$ ; une partie du réactif serait convertie en propane au lieu d’ouvrir l’époxyde. La protection en $\mathrm{OTr}$ évite cette consommation. Elle prépare aussi la **différenciation de deux alcools** : après l’ouverture, seul le secondaire est libre et peut être benzylé par la réaction de Q50.

On peut ensuite enlever Tr en conservant Bn, puis oxyder sélectivement le $\mathrm{CH_2OH}$ libéré en CHO. À la fin, Bn sera enlevé à son tour. Le choix du groupe trityle répond donc à deux exigences : résister au milieu organomagnésien et pouvoir être clivé dans des conditions compatibles avec l’autre protection.

**II.C.2 — Synthèse de la (−)-pestalotine et de la (+)-épipestalotine**

### Q53
> [!INDICATION]
> Remonter d’une étape depuis les deux produits finaux : quel groupe de l’aldéhyde 9 doit encore figurer sur chacun des produits 14 ?

> [!INDICATION]
> Distinguer le centre qui existait déjà dans 9 du carbone initialement plan qui devient asymétrique lors de la HDA.

#### Solution

L’aldéhyde 9 porte la chaîne $\mathrm{CHO-CH(OCH_2Ph)-}n\mathrm{Bu}$. Le carbone du CHO devient C6 de la lactone. Son voisin latéral C1′ reste lié au groupe OBn, avec $\mathrm{Bn=CH_2Ph}$. Après transformation du cycloadduit en lactone, les deux produits ont le cycle O1–C2(=O)–C3H=C4(OMe)–C5H₂–C6H(R)–O1, avec R égal au groupe $\mathrm{CH(OBn)}$–$n$-Bu lié à C6 par C1′.

Les orientations se lisent sur les produits de la figure 19, en remplaçant le OH latéral par OBn sur la même liaison orientée. Les projections de Fischer locales ont les liaisons horizontales vers l’observateur.

```text
   14a en C6        14b en C6       C1′ commun
       O1               O1              C6
       |                |               |
 C5 — C6 — H      H — C6 — C5    OBn — C1′ — H
       |                |               |
      C1′              C1′             n-Bu
```

En C1′, O est prioritaire et C6, lié à O, précède la chaîne $n$-butyle. Au C6, O1 vient en premier, puis C1′, dont les atomes suivants sont $(\mathrm O,\mathrm C,\mathrm H)$. C5 présente $(\mathrm C,\mathrm H,\mathrm H)$ et vient avant H. On obtient **14a $(6S,1'S)$ et 14b $(6R,1'S)$**. Les produits diffèrent au seul centre C6. Ce sont des **épimères en C6** et la proportion 12/88 est donc un rapport de diastéréoisomères.

### Q54
> [!INDICATION]
> Identifier la liaison du groupe protecteur qu’il faut couper. Repérer ensuite une autre fonction de la lactone qui pourrait réagir dans les conditions usuelles de débenzylation.

#### Solution

L’éther à cliver est $\mathrm{C1'-O-CH_2Ph}$. Pour enlever le benzyle en conservant la liaison C1′–O, on effectue une **hydrogénolyse benzylique**.

$$\mathrm{R-O-CH_2Ph+H_2\longrightarrow R-OH+PhCH_3}.$$

Dans la synthèse citée par le sujet, l’hydrogénolyse se fait sous $\mathrm{H_2}$ avec $\mathrm{Pd(OH)_2}$ sur charbon dans l’acétate d’éthyle, à température ambiante. Ces conditions ménagées permettent de conserver la double liaison C3=C4.

Sur les deux fractions séparées, la déprotection laisse les centres asymétriques inchangés : **14a → (−)-pestalotine ; 14b → (+)-épipestalotine**.

## Bilan

- **Pour les structures**, marquer le site donneur et le site accepteur avant de tracer le pont. Pour passer d’une géométrie locale à une énergie molaire, compter ensuite combien de partenaires partagent la même liaison.
- **Pour les équilibres**, écrire séparément la loi d’action de masse et le bilan de conservation. En Q15, le solide fixe le diiode *libre* ; en Q22–Q23, la frontière compare les quantités de *fluor*, pas simplement les concentrations des espèces.
- **Pour les mécanismes**, suivre les atomes dont les liaisons se rompent : l’oxygène de la propanone sort dans l’eau, celui de l’époxyde devient un alcool, et celui de l’alcool secondaire reste sur la molécule lors de la débenzylation.
- **Pour la stéréochimie**, séparer trois dessins : les extrémités qui se lient, la face par laquelle elles se rejoignent, puis les priorités dans le produit. La synthèse de la dihydrokawaïne illustre particulièrement bien pourquoi conserver une disposition spatiale ne conserve pas nécessairement un descripteur.
