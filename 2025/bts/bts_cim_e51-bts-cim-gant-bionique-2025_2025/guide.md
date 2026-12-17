# BTS CIM 2025 — Épreuve E51 — Gant bionique · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/258dfb01e9fe6d32ae6796ed19b310ffd5ad6a33#diff-8eb7d33e9b47f671bc7668f9a70f50bc00f8fabcec26086b7607194354ea1489) |

## Présentation du sujet

L’épreuve E51 de conception détaillée et pré-industrialisation du BTS CIM dure **4 h** et a pour coefficient **2**. Le gant bionique assiste la préhension. Dans chaque unité de traction, une courroie transmet la rotation du motoréducteur à une vis. Un écrou entraîne un crochet, qui agit sur la tirette du câble. Les **26 questions** portent sur deux pièces de cette chaîne.

- **Partie 1, Q1.1 à Q4.4.** Pour produire 5 000 carters par an, faut-il abandonner le frittage de poudre qui sert aujourd’hui à fabriquer la protection des poulies ? On compare les coûts, puis on exploite les cartes de propriétés et de remplissage pour concevoir le moule.
- **Partie 2, Q5.1 à Q7.5.** Le passage de l’usinage au découpage du crochet est déjà décidé. Il faut fixer les jeux, comparer les implantations sur bande, choisir la presse et construire un outil qui respecte les tolérances des deux alésages de positionnement.

**Organisation des 4 h.** Le dossier conseille 25 min de lecture, puis 30, 25, 25 et 35 min pour les activités 1 à 4. Il reste 30, 35 et 35 min pour les activités 5 à 7. Les questions de coût, de jeu et de surface permettent d’avancer rapidement. Les coupes du moule et la mise en bande demandent de suivre plusieurs pièces en mouvement. Réserver du temps pour les relire dans l’ordre des opérations.

**Lecture des documents.** Les repères DT désignent le dossier technique et DR les documents réponses. Conserver les valeurs non arrondies en mémoire et présenter les résultats numériques au millième. Les croquis ci-dessous donnent les positions relatives et les surfaces actives à reporter sur les vues imprimées.

## Partie 1 — Production du carter

## Activité 1 — Étude économique

Le coût de l’outillage se paie une fois, tandis que la consommation de matière et le temps de machine croissent avec la quantité produite.

**Rappel de cours.** Dans une loi affine de coût, la pente indique le coût variable d’une pièce supplémentaire. L’ordonnée à l’origine traduit les dépenses fixes. L’intersection de deux droites donne une quantité théorique qui peut se trouver entre deux entiers.

### Q1.1

> [!INDICATION]
> Classer les montants du DT11 selon qu’ils concernent un lot, une heure, une moulée ou l’ensemble de l’outillage.

> [!INDICATION]
> Pour chaque tarif, écrire combien de carters ont été produits pendant la durée facturée. Repérer ce que couvre déjà le tarif du frittage.

#### Solution

**Frittage.** Les 8 h de travail à 10 €/h représentent 80 € pour tout le lot. Le quotient recherché a la dimension d’un coût par pièce. **Injection.** Chaque cycle remplit les deux empreintes. La machine produit donc 400 pièces en une heure, et chacune supporte la moitié de la matière d’une moulée.

On note $h$ le coût horaire, $t$ la durée d’un lot et $N$ son effectif. En frittage, le tarif comprend la matière.

En injection, une moulée de coût matière $m$ fournit $z$ pièces à la cadence $c$ en cycles par heure. Le moule comprend une carcasse et $z$ empreintes usinées (DT11).

$$
\begin{aligned}
A_{\mathrm{add}} &= \frac{h_{\mathrm{add}}t}{N}\\
&= \frac{10\times 8}{120}\\
&= \frac{2}{3}\ \text{euro par carter}
\end{aligned}
$$

$$
\begin{aligned}
A_{\mathrm{inj}} &= \frac{m}{z}+\frac{h_{\mathrm{inj}}}{cz}\\
&= \frac{0{,}05}{2}+\frac{30}{200\times 2}\\
&= 0{,}025+0{,}075\\
&= 0{,}100\ \text{euro par carter}
\end{aligned}
$$

$$
\begin{aligned}
B_{\mathrm{inj}} &= C_{\mathrm{carcasse}}+zC_{\mathrm{empreinte}}\\
&= 1\,200+2\times 500\\
&= 2\,200\ \text{euros}
\end{aligned}
$$

La machine de frittage est déjà disponible.

| Poste | Fabrication additive | Injection plastique |
|---|---|---|
| Coût unitaire variable $A$ | **0,667 €/carter** | **0,100 €/carter** |
| Outillage $B$ | **0 €** | **2 200 €** |

> [!METHODE]
> Reconstituer une heure d’injection à partir du tableau. Les 400 pièces absorbent 30 € de temps machine et les 200 moulées consomment 10 € de matière. Le produit de la cadence en pièces par le coût unitaire doit redonner ces 40 €.

### Q1.2

> [!INDICATION]
> Quelle dépense subsiste si l’on prépare la production sans encore fabriquer de pièce ? Où figure-t-elle dans une fonction affine ?

#### Solution

Le modèle imposé est $C_t(n)=An+B$. Pour $n$ carters, les coûts totaux en euros sont

$$
\boxed{C_{t,\mathrm{add}}(n)=\frac{2}{3}n}
$$

$$
\boxed{C_{t,\mathrm{inj}}(n)=0{,}100n+2\,200}
$$

> [!PIEGE]
> Le modèle du TD1 répartit linéairement le coût d’un lot. Arrondir d’abord le nombre de lots à un entier donnerait une fonction en escalier et modifierait la question posée.

### Q1.3

> [!INDICATION]
> Comparer les deux coûts pour le même effectif. À quelle condition l’écart de prix unitaire a-t-il intégralement payé le moule ?

> [!INDICATION]
> Garder la fraction du coût de frittage pendant la résolution. Tester les deux entiers qui encadrent le point d’intersection.

#### Solution

On cherche le changement de signe du gain $G$ réalisé en choisissant l’injection. Un gain positif est favorable à ce procédé.

$$
\begin{aligned}
G(n) &= C_{t,\mathrm{add}}(n)-C_{t,\mathrm{inj}}(n)\\
&= \left(\frac{2}{3}-0{,}100\right)n-2\,200\\
&= \frac{17}{30}n-2\,200
\end{aligned}
$$

À l’équilibre, l’économie sur les coûts variables compense le surcoût d’outillage.

$$
\begin{aligned}
n_0 &= \frac{B_{\mathrm{inj}}-B_{\mathrm{add}}}{A_{\mathrm{add}}-A_{\mathrm{inj}}}\\
&= \frac{2\,200}{2/3-0{,}100}\\
&= \frac{66\,000}{17}\\
&\approx 3\,882{,}353
\end{aligned}
$$

La droite du coût d’injection a la pente la plus faible. Pour $n>n_0$, l’injection coûte donc moins cher, **dès le 3 883ᵉ carter**.

On peut contrôler le passage d’un procédé à l’autre en euros.

| Effectif | Frittage | Injection | Procédé le moins cher |
|---|---|---|---|
| 3 882 | 2 588,000 | 2 588,200 | Frittage |
| 3 883 | 2 588,667 | 2 588,300 | Injection |

> [!PIEGE]
> La carcasse seule coûte 1 200 €. Les deux usinages des empreintes font aussi partie de l’investissement. Les oublier réduit artificiellement le seuil.

### Q1.4

> [!INDICATION]
> Relever l’effectif annuel demandé, puis évaluer le gain sur la première série, investissement inclus.

#### Solution

En appliquant les deux lois de coût à la série annuelle, outillage compris, on obtient

$$
\begin{aligned}
C_{t,\mathrm{add}}(5\,000) &= \frac{2}{3}\times 5\,000\\
&\approx 3\,333{,}333\ \text{euros}\\
C_{t,\mathrm{inj}}(5\,000) &= 0{,}100\times 5\,000+2\,200\\
&= 2\,700\ \text{euros}
\end{aligned}
$$

Le gain sur la première série s’écrit

$$
\begin{aligned}
G(5\,000) &= C_{t,\mathrm{add}}(5\,000)-C_{t,\mathrm{inj}}(5\,000)\\
&\approx 633{,}333\ \text{euros}
\end{aligned}
$$

**L’injection est économiquement justifiée dès la première année**, avec une économie de **633,33 €** au centime près.

**Vérification par le coût moyen.** La part du moule dans chaque carter de la première série est obtenue en divisant son coût par l’effectif annuel. On peut ensuite y ajouter la part variable.

$$
\begin{aligned}
\overline C_{\mathrm{inj}} &= A_{\mathrm{inj}}+\frac{B_{\mathrm{inj}}}{n}\\
&=0{,}100+\frac{2\,200}{5\,000}\\
&=0{,}540\ \text{euro par carter}
\end{aligned}
$$

Ce montant reste inférieur aux deux tiers d’euro du frittage. Si le même moule sert pour d’autres séries, sa part par pièce diminue encore.

## Activité 2 — Choix d’un matériau

**Rappel de cours.** Le module de Young caractérise la raideur du matériau en traction élastique. La dureté Vickers mesure sa résistance à la pénétration et la ténacité traduit sa résistance à la propagation d’une fissure. Chacune de ces propriétés impose une contrainte distincte sur le choix.

### Q2

> [!INDICATION]
> Lire les axes des deux graphes avant de tracer une verticale ou une horizontale pour chaque limite.

> [!INDICATION]
> Une famille occupe une plage de propriétés. Repérer les familles qui empiètent sur la zone admissible de chaque graphique, puis comparer les deux listes.

#### Solution

Sur chaque graphe du DT8, on conserve les domaines de matériaux qui rencontrent simultanément les deux plages imposées.

| Graphe | Zone admissible à reporter sur DR1 | Familles candidates |
|---|---|---|
| Prix et module de Young | Prix inférieur à 2 €/kg et module entre 1 et 2 GPa | PP, PS |
| Dureté et ténacité | Dureté d’au moins 10 HV et ténacité supérieure à $2\ \mathrm{MPa}\sqrt{\mathrm m}$ | PVC, PET, PP |

**On retient le polypropylène (PP)**, seule famille commune aux deux sélections. La nuance d’injection devra notamment atteindre 10 HV, car seule la partie haute du domaine de dureté du PP convient.

Le PE manque de rigidité et sa dureté est trop faible. Le PS franchit le filtre du prix et du module, mais sa ténacité reste inférieure au minimum demandé. Le PET et le PVC se trouvent au-delà de la limite haute du module. Cette élimination permet de justifier chaque ligne de la sélection.

> [!METHODE]
> Pour sélectionner une famille, rechercher une intersection avec la fenêtre admissible. Pour valider une nuance industrielle, vérifier ensuite les quatre valeurs sur la fiche d’une même nuance. Les deux graphes ne disent pas quelles propriétés vont ensemble à l’intérieur d’une famille.

## Activité 3 — Étude de rhéologie

On cherche à distinguer un défaut créé pendant le remplissage d’un défaut qui apparaît au refroidissement. Les cartes du DT9 permettent de suivre l’avancée de la matière. Celles du DT10 situent les jonctions des fronts, les poches d’air et les retassures.

**Rappel de cours.** Un front de matière est la limite de la zone que le polymère fondu a déjà remplie. Quand il contourne une broche, il peut se diviser puis se ressouder en aval. La température et l’air présent à la jonction influent sur la qualité de la soudure.

### Q3.1

> [!INDICATION]
> Sur DT10, suivre les traits noirs jusqu’aux obstacles qui divisent le front. Lire l’échelle de température associée.

> [!INDICATION]
> Même si les couleurs se ressemblent, quel écart maximal est possible entre deux points quelconques de cette carte ?

#### Solution

Les fronts se séparent au passage des obstacles puis se rejoignent, notamment derrière les trous et sur le bossage central. La carte du DT10 permet de majorer l’écart de température à toute jonction par l’étendue de l’échelle.

$$
\begin{aligned}
\Delta T_{\mathrm{carte}} &= T_{\max}-T_{\min}\\
&= 239{,}3751-236{,}9503\\
&\approx 2{,}425\ ^\circ\mathrm C
\end{aligned}
$$

Les fronts sont dans la plage de transformation de 215 à 245 °C et leur écart est inférieur à 5 °C. Ces conditions favorisent leur ressoudage. **La carte ne laisse pas prévoir de fragilisation mécanique due à une jonction trop froide.**

> [!PIEGE]
> Les 240 °C indiqués à l’injection décrivent le réglage de départ. La question concerne la température des fronts quand ils se retrouvent. La borne calculée ne constitue ni une mesure locale à chaque jonction ni un essai mécanique.

### Q3.2

> [!INDICATION]
> Reporter les points rouges sur la coupe du carter. Chercher, pour chacun, le chemin que pourrait encore suivre l’air lorsque la matière arrive.

> [!INDICATION]
> Distinguer les zones où l’on peut guider le front par la forme de la pièce et celles où une pièce rapportée du moule donne accès à l’extérieur.

#### Solution

| Zone d’air piégé du DT10 | Modification proposée |
|---|---|
| Fond du carter, à la jonction avec la paroi en fin de remplissage | Raccorder le fond au flanc par un **congé** pour faciliter la progression du front. Prévoir un évent au dernier point rempli, par un insert si ce point est éloigné du joint. |
| Forme centrale, autour du trou et aux extrémités des branches | Arrondir les raccordements et rapporter une **broche éventée**. Un jeu local maîtrisé le long de la broche débouche sur une décharge vers l’extérieur. |

Le passage d’air doit rester assez fin au contact de la matière pour éviter une bavure. Une nouvelle simulation vérifiera l’évacuation de l’air dans les deux zones.

Le trajet proposé autour de la broche peut se lire ainsi.

```text
air au fond du logement → passage fin le long de la broche
                                          ↓
                                dégagement plus large
                                          ↓
                               sortie hors de l’empreinte
```

> [!METHODE]
> Un congé peut déplacer la dernière zone remplie. Vérifier que l’évent communique toujours avec cette zone une fois le profil modifié. Un passage qui finit dans une poche fermée piège encore de l’air.

### Q3.3

> [!INDICATION]
> Repérer sur la carte des retassures la zone où le risque est le plus élevé, puis la rapprocher du détail E du DT7.

> [!INDICATION]
> Comparer en coupe l’épaisseur courante du fond et celle du raccordement. Repérer la matière qui peut être retirée sans toucher au passage de la vis.

#### Solution

Le maximum de retassure se situe sur la traverse courbe du bossage central. La surépaisseur refroidit à cœur après la peau et son retrait creuse la surface. On **évide localement la traverse** en conservant la portée de vis, l’alésage et les deux branches.

```text
Coupe locale de la traverse, matière en #, évidement ouvert en haut

       Avant                         Après
     ##########                    ##      ##
     ##########                    ##      ##
     ##########                    ##      ##
####################          ####################
        fond                          fond
```

On rapproche ainsi les épaisseurs de celle de la paroi courante. La carte des retassures est à recalculer avec cette géométrie.

**Rappel de cours.** Pendant le maintien, de la matière entre encore pour compenser la contraction. Après le gel du seuil, une zone massive qui refroidit plus tard ne peut plus être alimentée. Si la peau se déforme vers l’intérieur, on observe une retassure.

> [!PIEGE]
> La légende de cette carte classe le risque de retassure. On ne peut en tirer ni une température ni une profondeur en millimètres.

### Q3.4

> [!INDICATION]
> Reprendre séparément les trois observations de DT10. Pour chacune, distinguer ce qui est déjà vérifié et ce qui dépend des modifications proposées.

#### Solution

**Le procédé d’injection est retenu pour la suite de l’étude.** Le remplissage simulé atteint toute l’empreinte et les températures de jonction sont favorables. Les congés et les évents limitent les inclusions d’air. L’évidement réduit l’accumulation de matière. La validation de la géométrie modifiée reste subordonnée à la nouvelle simulation et au contrôle des premières pièces.

> [!METHODE]
> Pour motiver une décision de pré-industrialisation, rattacher chaque réserve à un contrôle précis. Ici, on peut contrôler le remplissage des extrémités, la surface du fond et l’état du bossage après refroidissement.

## Activité 4 — Conception du moule d’injection

**Rappel de cours.** Le plan de joint est la surface de séparation des deux parties du moule. Le noyau forme le creux de la pièce. La batterie d’éjection regroupe les plaques qui entraînent les éjecteurs. Pour lire les coupes, distinguer le recul de toute la partie mobile à l’ouverture et l’avance des éjecteurs par rapport à cette partie une fois le moule ouvert.

### Q4.1

> [!INDICATION]
> Sur chacune des coupes de DR2, tracer d’abord le volume qui remplit le creux du carter. De quel côté se trouve ce volume ?

> [!INDICATION]
> Imaginer que le carter refroidit en se contractant autour de ce volume. Comparer le côté qui l’entraîne à l’ouverture et celui où s’exerce la poussée d’éjection.

#### Solution

Pour placer l’arrivée de matière, partir de la carte des **temps de remplissage** du DT9. La région atteinte en premier est au bord de la pièce, du côté des deux petites fixations. La carte de pression confirme ce repérage. La flèche du seuil vise la tranche de la bride à cet endroit. Quand on retourne le carter, le seuil suit la bride.

Sur DR2, colorier en vert la partie mobile repérée $\textcolor{green}{\mathrm{M}}$ et en bleu la partie fixe repérée $\textcolor{blue}{\mathrm{F}}$. Les losanges et le trait discontinu repèrent le **plan de joint**, au droit de la face plane de la bride, du côté ouvert du carter. Le point fléché figure le **seuil**, au milieu du petit côté de la bride entre les deux trous de Ø2 mm, conformément au DT9.

```text
   Disposition 1                  Disposition 2
     M   ◇   F                            M   ◇   F
     M   ┆   F                            M   ┆   F
     M   ↓   F                            M   ↓   F
     M   ●──────┐   F              M   ┌──────●   F
     M     M    │   F              M   │    F     F
     M   ┌──────┘   F              M   └──────┐   F
     M   ┆   F      F              M      M   ┆   F
     M   └──────┐   F              M   ┌──────┘   F
     M     M    │   F              M   │    F     F
     M   ───────┘   F              M   └───────   F
     M   ┆   F                            M   ┆   F
     M   ◇   F                            M   ◇   F
```

| Disposition | Forme intérieure | Conséquence du retrait à l’ouverture |
|---|---|---|
| 1 | Noyau mobile | Le carter serre le noyau et suit la partie mobile. Les éjecteurs agissent du côté intérieur. |
| 2 | Noyau fixe | Le carter risque de rester sur la partie fixe, hors de portée de la batterie d’éjection. |

**On retient la disposition 1.** Le maintien du carter du côté de l’éjection est déterminant. Les marques sur les faces cachées ont peu d’importance pour ce carter intérieur.

> [!METHODE]
> Dans la coupe 1, prolonger la couleur de la partie mobile à l’intérieur du carter. Dans la coupe 2, remplir ce même creux de la couleur de la partie fixe. L’empreinte qui enveloppe le dos reçoit la couleur opposée. Les deux vues se comparent alors sans ambiguïté.

### Q4.2

> [!INDICATION]
> Dans la vue de face, réserver les volumes occupés par les broches. Chercher quelles surfaces peuvent recevoir l’effort de poussée.

> [!INDICATION]
> Passer de la vue de face à la coupe C-C. À quelle profondeur chaque appui rencontre-t-il la matière du carter ?

#### Solution

Les deux croquis montrent le carter vu du côté ouvert. Les symboles `o` repèrent les trous périphériques et `O` le trou central. Les zones `#` sont les appuis de la plaque.

```text
      DR3, cylindriques          DR4, plaque dévêtisseuse
        ┌───────────┐               ┌───────────┐
        │ •       • │               │####   ####│
        │     ●     │               │##       ##│
        │           │               │#         #│
        │     O     │               │#    O    #│
        │           │               │##       ##│
        │     ●     │               │##       ##│
        │ •       • │               │###     ###│
        │ o       o │               │#o#######o#│
        └───────────┘               └───────────┘
```

- **Cylindriques.** Quatre éjecteurs Ø3 mm (`•`) portent sur la bride, les deux du bas au voisinage des broches. Deux Ø6 mm (`●`) traversent le noyau et portent sur le fond, de part et d’autre du bossage. Les six tiges, parallèles à l’ouverture, sont solidaires de la batterie. Le montage est simple et peu coûteux. Ces appuis localisés risquent de marquer ou de fléchir le fond mince. Les trous peuvent rester serrés sur les broches.
- **Plaque dévêtisseuse.** La plaque reliée à la batterie coulisse autour du noyau et pousse la bride sur toute la surface disponible entre le contour extérieur et l’ouverture, trous exclus. L’effort est réparti et le fond reste libre. La plaque supplémentaire et son guidage augmentent le coût et la complexité.

**Parmi ces deux solutions, la plaque dévêtisseuse assure le dégagement le plus régulier.**

**Lecture en coupe.** Les diamètres désignent les surfaces d’appui. Leur position axiale dépend de la profondeur de la pièce.

```text
 Tiges, sortie vers la droite         Plaque, sortie vers la droite
 batterie ─── Ø3 ──► bride           liaison ──► plaque ──► bride
          ─── Ø6 ─────────► fond                  noyau      fond
          ─── Ø6 ─────────► fond                  noyau
 batterie ─── Ø3 ──► bride           liaison ──► plaque ──► bride
```

**Rappel de cours.** Pour un effort normal $F$ réparti sur une surface $S$, la pression moyenne vaut $F/S$. Sur une paroi mince, éloigner l’appui de la zone de serrage favorise en outre la flexion. La proximité des broches et l’étendue de l’appui sont donc deux critères complémentaires.

### Q4.3

> [!INDICATION]
> Reprendre le DR5 dans le sens de l’ouverture. Identifier la semelle, les deux plaques de la batterie, le noyau et le joint. Suivre ensuite le trajet du polymère depuis la buse.

> [!INDICATION]
> Sur la coupe C-C du DT11, repérer les deux pièces coaxiales. Déterminer laquelle doit bouger par rapport au noyau pour repousser le bossage.

> [!INDICATION]
> Vérifier la coupe dans trois positions successives. À la fermeture, les portées doivent être jointives. À l’ouverture, la carotte doit suivre la pièce. Pendant l’éjection, les éléments mobiles doivent avoir une course libre.

#### Solution

La question introduit un choix nouveau de l’entreprise. Le détail demandé porte seulement sur l’axe central. Les éjecteurs cylindriques et les autres tubulaires existent dans le moule complet, en dehors de cette coupe.

Pour la solution mixte imposée, la coupe DR5 ne traverse qu’**une empreinte et le tubulaire 1**. La partie mobile porte le noyau intérieur. La partie fixe porte la cavité extérieure et la contre-broche du lamage Ø3,5 mm.

```text
  Partie mobile                                        Joint    Partie fixe
                                                          ◇
  Batterie ── tête ── J ── A ── crochet arrache-carotte───┬════ carotte ← buse
                                                          ║ canal
                                                          ●→ seuil sur la bride
                                             noyau mobile ┆    carter
                                      ┌───────────────────┆───────┐
  Batterie ── tête ═══ J ══════ A ext. du tube ═══════════► appui │
  Semelle ─── tête ─── J ────── A int. du tube ── broche ─┆─×── A ── tête fixe
                     ═══ J ════ A ext. du tube ═══════════► appui │
                                      └───────────────────┆───────┘
                                                          ◇
```

Les deux parois du tube en coupe représentent une seule douille. A désigne une portée ajustée, J un passage dégagé et × le contact entre la broche Ø2,2 mm et la contre-broche Ø3,5 mm. Les deux flèches du tube repèrent la couronne sur laquelle il pousse.

| Repère de couleur | Mise en position et fonctionnement |
|---|---|
| $\textcolor{magenta}{\mathrm{Alimentation}}$ | La carotte conique s’élargit vers le joint. Un canal usiné au plan de joint alimente la bride par un seuil réduit. Face à la buse, le crochet de l’arrache-carotte retient la carotte à l’ouverture. La batterie la dégage ensuite du moule avec le canal. |
| $\textcolor{orange}{\mathrm{Noyau}}$ et $\textcolor{blue}{\mathrm{contre\!-\!broche}}$ | Centrer le noyau par sa portée dans la plaque porte-empreinte mobile et bloquer son épaulement par la contre-plaque. Centrer la contre-broche dans la plaque fixe et retenir sa tête par la semelle fixe. |
| $\textcolor{red}{\mathrm{Broche}}$ | Immobiliser la tête de la broche Ø2,2 dans la semelle mobile. La broche traverse librement la batterie et vient au contact de la contre-broche, moule fermé, pour obtenir le trou débouchant. |
| $\textcolor{green}{\mathrm{Tubulaire\ 1}}$ | Emprisonner sa tête entre plaque et contre-plaque d’éjection. Le tube affleure le bossage au repos. À l’éjection, il coulisse sur la broche qui reste liée à la semelle et pousse la couronne autour du trou. |

**Ajustements et jeux.** Au nez du tube, l’alésage Ø2,2 H5 du DT13 coulisse sur la broche Ø2,2 g6 proposée. En arrière de cette portée, le diamètre intérieur passe à Ø2,5 mm et laisse la broche libre. Le diamètre extérieur Ø4 g6 du tube coulisse dans une portée Ø4 H7 du noyau. Dégager la traversée de la contre-plaque derrière le noyau. Guider l’arrache-carotte dans la plaque porte-empreinte mobile et ménager du jeu dans les plaques qu’il traverse en arrière. Les portées du noyau et de la contre-broche peuvent être centrées par un ajustement démontable H7/h6. Dégager radialement les têtes et les épaulements tout en les retenant axialement. Au contact ×, les deux extrémités restent jointives en fermeture.

**Contrôle du fonctionnement de la coupe.**

| Instant | Ce qui se déplace | Point à contrôler |
|---|---|---|
| Moule fermé | Le polymère va de la buse à l’empreinte | Les deux broches en vis-à-vis interdisent un voile de plastique dans le trou. |
| Ouverture | Le noyau entraîne le carter et l’arrache-carotte tire la carotte | La contre-broche se retire du lamage côté fixe. |
| Éjection | La batterie avance par rapport à la semelle mobile | Le tube pousse autour du trou tandis que la broche centrale reste en retrait relatif. |
| Retour | La batterie recule | Les extrémités des éjecteurs retrouvent leur position de moulage avant la fermeture. |

> [!PIEGE]
> Une broche liée à la semelle mobile se déplace avec cette semelle à l’ouverture. Elle reste immobile par rapport à elle pendant l’éjection. Si on fixe aussi cette broche à la batterie, le tube ne peut plus dévêtir le trou.

### Q4.4

> [!INDICATION]
> Sur la vue de face du DT11, compter les appuis pleins et les anneaux. Pour chaque anneau, distinguer la douille de la pièce qui la traverse.

> [!INDICATION]
> Pour chaque famille de pièces, partir de la face d’appui de la tête et aller jusqu’à la face moulante. Identifier dans DR5 les cotes qui couvrent déjà plusieurs plaques.

#### Solution

Par empreinte, le DT11 montre deux éjecteurs cylindriques Ø3 mm. Une broche centrale Ø2,2 mm et deux broches périphériques Ø2 mm reçoivent chacune leur tubulaire. **Les quantités sont doublées pour le moule.**

On note $s$ l’espace libre de 52 mm devant la batterie. L’empilage du DR5 donne la longueur entre le dos de la tête d’éjecteur et le plan de joint.

$$
\begin{aligned}
L_{\text{éj}} &= e_{\text{plaque d’éjection}}+s+e_{\text{contre-plaque}}+e_{\text{porte-empreinte}}\\
&=20+52+50+40\\
&=162\ \mathrm{mm}
\end{aligned}
$$

Pour des têtes de broches affleurant au dos de la semelle mobile, la distance au joint est

$$
\begin{aligned}
L_0 &= e_{\text{semelle}}+e_{\text{tasseau}}+e_{\text{contre-plaque}}+e_{\text{porte-empreinte}}\\
&=40+105+50+40\\
&=235\ \mathrm{mm}
\end{aligned}
$$

À la distance $L_0$, on ajoute la longueur moulante $h_i$ lue sur DT7, soit 1 mm jusqu’au lamage central et 1,5 mm à travers la bride.

$$
\begin{aligned}
L_{\mathrm{broche},i} &= L_0+h_i\\
L_{\mathrm{broche},1} &= 235+1\\
&=236\ \mathrm{mm}\\
L_{\mathrm{broche},2} &= 235+1{,}5\\
&=236{,}5\ \mathrm{mm}
\end{aligned}
$$

On retient les longueurs commerciales disponibles dans DT12 et DT13 qui permettent l’ajustage.

| Élément | Ø utile (mm) | Quantité | Longueur mini du montage (mm) | Référence |
|---|---|---|---|---|
| Éjecteur cylindrique | 3 | 4 | 162 | `644-3-200` |
| Broche du tubulaire 1 | 2,2 | 2 | 236 | `641-2.2-250` |
| Broche du tubulaire 2 | 2 | 4 | 236,5 | `644-2-250` |
| Tubulaire 1 | 2,2 intérieur | 2 | 162 | `626-2.2-175` |
| Tubulaire 2 | 2 intérieur | 4 | 162 | `626-2-175` |

Le tableau des éléments de correction (p. 10) indique **241,5 mm pour la broche 1 et 241 mm pour la broche 2**. Ces valeurs ne se déduisent pas de cet empilage avec les têtes affleurantes. **Le choix de bruts de 250 mm reste valable dans les deux cas.** La mise à longueur dépend de l’appui réel des têtes. Pour les broches Ø2, la série nitrurée `641-2-250` est également proposée au DT12 et associée au tube par le DT13.

**Lecture des références.** Dans la série 626, le premier nombre après la famille désigne le diamètre intérieur de la douille. Il doit correspondre au diamètre de la broche. Le dernier nombre est la longueur brute. Une douille de 150 mm serait trop courte pour atteindre les 162 mm demandés. La longueur suivante de 175 mm permet l’ajustage. De même, pour le cylindrique Ø3 mm, la longueur de 160 mm manque de 2 mm.

> [!METHODE]
> Vérifier séparément l’inventaire et la chaîne de cotes. Les six douilles du moule doivent trouver six broches de diamètres correspondants. Pour les broches partant de la semelle, la cote de 105 mm du tasseau couvre déjà le logement de la batterie. Ajouter ses plaques une seconde fois allongerait artificiellement la broche.

## Partie 2 — Production du crochet d’entraînement

## Activité 5 — Détermination des jeux

**Rappel de cours.** En poinçonnage, on conserve la bande percée ou la pièce percée. En découpage d’un flan, on conserve la partie détachée. Cette différence détermine quelle arête fixe la cote utile. Dans les deux cas, les arêtes du poinçon et de la matrice sont décalées pour permettre la rupture de la tôle.

### Q5.1

> [!INDICATION]
> Commencer par la ligne du DT14 qui correspond à l’exigence de DT16. Reporter le numéro du cas dans le second tableau.

> [!INDICATION]
> Vérifier si le pourcentage de jeu lu est rapporté à un diamètre, à un rayon ou à l’épaisseur de tôle. Distinguer ensuite jeu total et jeu par côté.

#### Solution

Le crochet est en acier doux S235 d’épaisseur $e=1\ \mathrm{mm}$ (DT16). Le **cas 3** du DT14 minimise la bavure, de 3 à 6 % de l’épaisseur. Pour ce cas, la ligne « acier doux » du DT15 donne un **jeu diamétral** de 8 à 10 % de l’épaisseur.

$$
\begin{aligned}
J_{\min} &= 0{,}08e\\
&= 0{,}080\ \mathrm{mm}\\
J_{\max} &= 0{,}10e\\
&= 0{,}100\ \mathrm{mm}\\
IT_J &= J_{\max}-J_{\min}\\
&= 0{,}020\ \mathrm{mm}
\end{aligned}
$$

Le jeu diamétral admissible est donc de **0,080 à 0,100 mm**, sur un intervalle de **0,020 mm**.

La hauteur de bavure prévue pour ce cas est comprise entre 0,030 et 0,060 mm. Le jeu entre les outils se lit dans un tableau distinct.

> [!PIEGE]
> La colonne du plus petit jeu ne donne pas automatiquement la bavure minimale. Suivre l’exigence d’aspect jusqu’au numéro de cas avant de rechercher le jeu adapté à l’acier.

### Q5.2

> [!INDICATION]
> Après la descente du poinçon, repérer ce qui restera dans le crochet et ce qui tombera dans la matrice. Quelle arête a formé la paroi du trou utile ?

#### Solution

Au poste 2, le disque détaché est une chute. Le poinçon calibre le trou dans le crochet et la matrice reçoit le jeu. On note $d$ le diamètre du poinçon et $D$ celui de la matrice.

$$
\boxed{d=2{,}200\ \mathrm{mm}}
$$

$$
\begin{aligned}
D_{\min} &= d+J_{\min}\\
&= 2{,}280\ \mathrm{mm}\\
D_{\max} &= d+J_{\max}\\
&= 2{,}300\ \mathrm{mm}
\end{aligned}
$$

La cote de la matrice est donc **Ø2,290 ± 0,010 mm** pour ce poinçon nominal.

On peut aussi coter l’ouverture de matrice par rapport au diamètre de base de la pièce. L’écart supérieur se place au-dessus de l’écart inférieur.

$$
D=2{,}200^{+0{,}100}_{+0{,}080}\ \mathrm{mm}
$$

> [!METHODE]
> Pour un flan extérieur que l’on conserve, c’est l’ouverture de matrice qui détermine le contour. On retranche alors le jeu à cette dimension pour trouver la dimension du poinçon. La relation entre jeu et diamètres reste la même.

### Q5.3

> [!INDICATION]
> Tracer d’abord la face supérieure de la matrice et poser la bande sur cette face. Descendre le poinçon au-delà du plan d’appui de la valeur demandée.

> [!INDICATION]
> Répartir la différence de diamètres de façon symétrique. Sous la face du poinçon, prévoir le volume de la chute avant la dépouille.

#### Solution

Le poinçon est centré dans l’ouverture de la matrice. Le jeu de chaque côté et la pénétration $p$ sous le plan d’appui de la bande valent

$$
\begin{aligned}
j &= \frac{D-d}{2}\\
j_{\min} &= 0{,}040\ \mathrm{mm}\\
j_{\max} &= 0{,}050\ \mathrm{mm}\\
p &= e\\
&= 1{,}000\ \mathrm{mm}
\end{aligned}
$$

```text
                      ←─ Ø2,200 ───→
                      ┌────────────┐
                      │   poinçon  │
      ┌───────────────┤            ├───────────────┐ bande, e = 1 mm
      │///////////////│            │///////////////│
      ├─────────────┐ │            │ ┌─────────────┤ plan d’appui
      │/////////////│j│            │j│/////////////│
      │/////////////│ ├────────────┤ │/////////////│ face du poinçon, p = 1 mm
      │/////////////│ │    chute   │ │/////////////│
      │/////////////│ └────────────┘ │/////////////│ début de la dépouille
      └───────────╱                    ╲───────────┘ matrice
                    ← Ø2,290 ± 0,010 →
```

**Le jeu radial $j$ de 0,040 à 0,050 mm** est agrandi sur le croquis. La partie cylindrique de la matrice constitue la réserve d’affûtage. Elle reçoit une seule chute sous le poinçon en position basse. La dépouille facilite ensuite l’évacuation.

**Cotation du croquis.** Placer deux lignes de rappel sur les flancs du poinçon et deux autres sur les parois droites de l’ouverture de matrice. La flèche horizontale de jeu va d’un flanc du poinçon à la paroi voisine. La pénétration est une cote verticale comptée à partir du dessus de la matrice.

> [!PIEGE]
> Si la réserve d’affûtage est trop haute, les chutes s’y empilent. Le frottement et l’effort nécessaire pour les chasser augmentent.

## Activité 6 — Choix de la presse de découpe

La quantité de tôle consommée dépend de la façon de ranger les crochets sur la bande. L’effort de coupe dépend de la longueur d’arête qui cisaille la tôle à chaque coup de presse.

**Rappel de cours.** Le pas est la longueur d’avance de la bande entre deux coups. Sur un outil à suivre en régime établi, plusieurs postes travaillent simultanément sur des crochets différents. Un crochet terminé sort ici à chaque pas.

### Q6.1

> [!INDICATION]
> Sur chaque proposition de DT17, entourer la portion de bande consommée entre deux positions successives d’un même détail de pièce.

> [!INDICATION]
> Pour la disposition de biais, relever les cotes dans les directions de la bande. Comparer une surface par pièce dans les trois cas.

#### Solution

La bande avance d’un pas $p_b$ pour chaque crochet produit. Avec la largeur $b$ cotée sur DT17, la surface brute consommée par crochet vaut

$$
S_b=p_b\times b
$$

| Disposition | Pas (mm) | Largeur (mm) | Surface consommée (mm²) |
|---|---|---|---|
| Horizontale | 31,50 | 16,37 | 515,655 |
| Verticale | 12,14 | 32,96 | **400,134** |
| De biais | 26,57 | 18,22 | 484,105 |

La surface utile reste de 228,5 mm². **La disposition verticale consomme le moins de matière par crochet.**

Par exemple, pour la disposition verticale, le rectangle de matière consommée est plus large que pour les deux autres orientations. Le faible pas compense largement cette largeur.

$$
\begin{aligned}
S_{\mathrm{vert}} &= 12{,}14\times32{,}96\\
&=400{,}1344\ \mathrm{mm}^2
\end{aligned}
$$

> [!PIEGE]
> Les cotes d’encombrement de la bande du DT17 incluent les espaces entre pièces et les passages des pilotes. Les ajouter une seconde fois surestime la consommation. Utiliser ici le pas coté du DT17, distinct du pas simplifié du schéma de succession des postes du DT18.

### Q6.2

> [!INDICATION]
> Décomposer la surface d’un pas en deux parts, la matière du crochet et celle qui finit en chute. Choisir la surface qui représente 100 % de l’achat.

#### Solution

Pour la disposition verticale, on rapporte la chute à la surface totale consommée. Avec $S_u$ la surface utile, les taux en pourcentage sont

$$
\begin{aligned}
u &= 100\,\%\times\frac{S_u}{S_b}\\
&=100\,\%\times\frac{228{,}5}{12{,}14\times32{,}96}\\
&\approx 57{,}106\ \%\\
t_{\mathrm{perte}} &= 100\ \%-u\\
&\approx 42{,}894\ \%
\end{aligned}
$$

**La perte de 42,894 % est inférieure au maximum de 50 %.** L’entreprise peut retenir la disposition verticale.

La surface perdue par crochet est voisine de 171,634 mm². Pour une vérification rapide, la moitié de la surface achetée est voisine de 200 mm². La pièce en utilise plus de la moitié, ce qui confirme la conclusion.

> [!METHODE]
> À épaisseur et masse volumique constantes, le rapport des masses est égal au rapport des surfaces. Le calcul indique aussi la proportion de la masse achetée qui finit en chute, hors pertes de début et de fin de bande.

### Q6.3

> [!INDICATION]
> Imaginer que l’on déroule la surface créée sur le chant du crochet et sur les parois des trous. Quelles sont les deux dimensions de cette surface ?

> [!INDICATION]
> Lire l’unité de la résistance au cisaillement dans DT15. Identifier la base à laquelle appliquer chacun des deux pourcentages du TD5.

#### Solution

**Rappel de cours.** Une contrainte moyenne est une force divisée par une aire. Ici, le chant déroulé a la longueur totale de coupe et la hauteur de la tôle. Le périmètre de 102,80 mm comprend déjà le poinçonnage et le contour extérieur.

La section cisaillée est le produit du périmètre total $P$ par l’épaisseur $e$, tous deux en millimètres. Pour le S235, le DT15 donne une résistance au cisaillement de 400 MPa, soit 400 N/mm². Les trois efforts sont en newtons.

$$
\begin{aligned}
F_{\text{déc}} &= R_cPe\\
&=400\times102{,}80\times1\\
&=41\,120\ \mathrm{N}
\end{aligned}
$$

Les taux de 1,30 % pour l’éjection et de 7 % pour l’extraction portent chacun sur l’effort de découpage.

$$
\begin{aligned}
F_{\text{éj}} &= 0{,}013F_{\text{déc}}\\
&=534{,}560\ \mathrm{N}\\
F_{\mathrm{ext}} &= 0{,}07F_{\text{déc}}\\
&=2\,878{,}400\ \mathrm{N}
\end{aligned}
$$

On obtient **41 120 N à la coupe, 534,56 N à l’éjection et 2 878,4 N au dévêtissage**.

> [!PIEGE]
> Les 228,5 mm² de la pièce sont une aire en vue de dessus. La section cisaillée vaut ici 102,80 mm². On peut aussi distinguer les deux actions annexes par leur objet. L’éjection chasse la chute dans la matrice, le dévêtissage dégage la tôle du poinçon au retour.

### Q6.4

> [!INDICATION]
> Regrouper les efforts demandés pour le dimensionnement de la presse. Vérifier l’ordre de grandeur du supplément à la coupe à l’aide des deux pourcentages.

#### Solution

Le dimensionnement demandé cumule les trois efforts.

$$
\begin{aligned}
F_t &= F_{\text{déc}}+F_{\text{éj}}+F_{\mathrm{ext}}\\
&=41\,120+534{,}56+2\,878{,}4\\
&=44\,532{,}960\ \mathrm{N}
\end{aligned}
$$

$$
\boxed{F_t\approx44{,}533\ \mathrm{kN}}
$$

Le calcul direct suivant sert de contrôle, puisque les deux efforts annexes ont la même base.

$$
\begin{aligned}
F_t &= (1+0{,}013+0{,}070)F_{\text{déc}}\\
&=1{,}083\times41\,120\ \mathrm{N}
\end{aligned}
$$

Ce total sert au dimensionnement de la presse. Dans cet outil à dévêtisseur élastique, la presse comprime les ressorts à la descente. Leur détente dégage la tôle du poinçon à la remontée.

### Q6.5

> [!INDICATION]
> Exprimer le besoin et les capacités du DT16 dans la même unité. Parcourir les presses par ordre de capacité croissante.

#### Solution

Les presses 1 à 4 offrent respectivement 30, 60, 90 et 120 kN (DT16). La première est insuffisante. **On choisit la presse 2 de 60 kN**, la plus petite dont la capacité dépasse l’effort requis. Sa marge en effort est

$$
\begin{aligned}
M &= F_{\max,2}-F_t\\
&=60-44{,}53296\\
&\approx15{,}467\ \mathrm{kN}
\end{aligned}
$$

> [!METHODE]
> Citer la première presse qui convient et expliquer pourquoi celle qui la précède est insuffisante. Ce choix est fondé sur le critère disponible, l’effort maximal. Les capacités supérieures conviennent aussi sur ce seul critère.

## Activité 7 — Définition de l’outil de découpe

L’activité porte sur la précision des trous, la retenue du poinçon, son usinage et les ressorts du dévêtisseur. Repérer d’abord les surfaces fonctionnelles sur DT14, DT18 et DT19.

**Rappel de cours.** Un pilote s’engage dans un trou déjà réalisé et recale la bande avant le travail des poinçons. Le squelette est la matière qui reste autour des découpes. Il doit encore entraîner les pièces d’un poste au suivant jusqu’à leur libération.

### Q7.1

> [!INDICATION]
> Relever sur DT14 le rôle des deux petits alésages. Sur la bande du DT18, repérer à quel moment ils peuvent être travaillés sans avoir encore fragilisé les contours.

> [!INDICATION]
> Si une seule coupe ne tient pas la tolérance, réfléchir à la quantité de matière à laisser pour une reprise sur les mêmes axes.

> [!INDICATION]
> Suivre un crochet d’une colonne de DR6 à la suivante. Le squelette doit le transporter jusqu’au dernier poste et garder de quoi le positionner.

#### Solution

**Rappel de cours.** La lettre H situe le bas de la zone de tolérance de l’alésage à la cote nominale. Le chiffre 8 désigne une qualité de tolérance. L’opération de finition doit reprendre les deux trous de façon régulière sur toute leur circonférence.

Les deux alésages Ø1 H8 positionnent le crochet sur la tirette. On les **ébauche à Ø0,9 mm au poste 2 puis on les reprend au poste 3**. La surépaisseur nominale à enlever sur chaque rayon est

$$
\begin{aligned}
a &= \frac{d_{\mathrm{fini}}-d_{\text{ébauche}}}{2}\\
&= \frac{1-0{,}9}{2}\\
&=0{,}050\ \mathrm{mm}
\end{aligned}
$$

Le schéma du DT18 indique une avance vers la droite et un pas de 12 mm. Pour la consommation de matière, on conserve le pas de 12,14 mm coté sur DT17. Sur DR6, placer les trous de pilotage à l’intérieur des deux rives, de part et d’autre des silhouettes du crochet. Les poinçons sont repérés en noir et les pilotes par un $\textcolor{green}{\mathrm{V}}$ vert. Les symboles `o` représentent les trous déjà faits.

```text
Poste       1       2       3       4       5       6       7    →
bord  ─────────────────────────────────────────────┬───────╋───
            ●       V       o       V       o      │V      ┃
                    •       ●      ┏ o     ┌ o ┓   ├ o ┐    o
                    ●       o      ┃ o     │ o ┃   │ o │    o
                    ●       o      ┃ o     │ o ┃   │ o │    o
                    ●       o      ┃ o     │ o ┃   │ o │    o
                    •       ●      ┗ o     └ o ┛   ├ o ┘    o
            ●       V       o       V       o      │V      ┃
bord  ─────────────────────────────────────────────┴───────╋───
```

Les traits épais représentent les coupes du poste en cours. Sur la silhouette du DR6, reporter le profil gauche avec ses décrochements au poste 4, puis le profil droit avec sa pente au poste 5. Les chutes de ces postes se trouvent à l’extérieur de la silhouette. Les traits fins figurent les rives du squelette et les contours déjà découpés. Conserver un pont de matière à chaque extrémité du crochet, vers la rive correspondante, jusqu’à leur sectionnement au poste 7.

| Poste | Poinçons noirs en action | Pilotage en vert |
|---|---|---|
| 1 | Deux trous Ø3 mm dans les rives | Aucun |
| 2 | Un trou Ø2,2 mm, deux Ø1,5 mm et deux ébauches Ø0,9 mm | $\textcolor{green}{\bullet\ \bullet}$ Deux pilotes Ø3 mm |
| 3 | Deux reprises de finition Ø1 H8 sur les axes des ébauches | — |
| 4 | Découpe du contour gauche | $\textcolor{green}{\bullet\ \bullet}$ Deux pilotes Ø3 mm |
| 5 | Découpe du contour droit | — |
| 6 | Poste à vide | $\textcolor{green}{\bullet\ \bullet}$ Deux pilotes Ø3 mm |
| 7 | Sectionnement des deux ponts et libération du crochet | — |

Les postes 8 à 10 restent disponibles. Le pilotage de la bande assure le recalage entre ébauche et finition. La tenue de H8 est à vérifier sur les pièces d’essai.

> [!METHODE]
> Lire d’abord la bande de gauche à droite pour suivre un crochet. La relire ensuite comme une photographie d’un coup de presse. Les pilotes des postes 2, 4 et 6 positionnent le même squelette. Les petits cercles déjà ouverts ailleurs restent blancs. Le poste 6 conserve ses pilotes même si aucun poinçon n’y coupe la tôle.

### Q7.2

> [!INDICATION]
> Tracer sur DR7 la direction de l’action de coupe puis celle de l’extraction. Quelle pièce ferme déjà le logement par le haut ?

> [!INDICATION]
> Chercher une forme en saillie de part et d’autre de la tête du poinçon. Prévoir son insertion avant la fermeture du logement.

#### Solution

On retient une **goupille transversale prisonnière sous la tôle de choc**. On utilise le profil représenté sur DR7 et DT18, que ces dessins légendent « contour droit ». Le corps du poinçon s’engage dans un logement ajusté à son profil. Un logement cylindrique transversal en tête du poinçon retient la goupille. Ses deux extrémités dépassent dans une rainure du porte-poinçons.

```text
Coupe suivant la goupille                Vue de dessus, tôle retirée
════════════════════════ tôle de choc          ┌───┐
████┌──────────────┐████                       │   │
████│   goupille   │████                  ┌────┼───┼────┐
████└────┐    ┌────┘████                  └────┼───┼────┘
█████████│    │█████████ porte-poinçons        │   │
         │    │                                └───┘
         poinçon                              poinçon
```

Sur la vue en plan de DR7, tracer la goupille suivant l’axe A–A au travers du profil donné, avec un bout en saillie de chaque côté. Dans la coupe A–A, montrer les deux extrémités au fond de la rainure, sous la tôle de choc. Dans la coupe B–B, la goupille se projette par un cercle au milieu de la largeur du poinçon, près de la tôle de choc. Pendant la découpe, la tête s’appuie sur la tôle de choc. Au retour, les deux parties saillantes de la goupille prennent appui dans la rainure et empêchent l’arrachement. **Le maintien ne nécessite aucune vis sur le poinçon.**

**Ordre de montage.** Usiner le logement de la goupille dans le haut du poinçon, par fraisage ou électroérosion à fil, et la rainure correspondante sur la face supérieure du porte-poinçons. Installer la goupille dans le poinçon, introduire l’ensemble par le haut, puis fermer par la tôle de choc. Le dessin doit laisser voir les deux appuis de la goupille.

> [!PIEGE]
> L’ajustement du profil assure la mise en position transversale. Il faut encore retenir le poinçon dans la direction de sa course lorsque la bande s’oppose à son retrait.

### Q7.3

> [!INDICATION]
> Observer la section droite et la hauteur du corps sur DT18. Quel procédé permet de parcourir un profil traversant comprenant des angles rentrants de faible rayon ?

#### Solution

On obtient le corps par **électroérosion à fil** dans une ébauche conductrice. Le profil du DT18 est traversant et constant suivant la hauteur. Le fil suit les décrochements et petits rayons sans effort mécanique de coupe sur cette forme mince.

**Rappel de cours.** En électroérosion à fil, des décharges électriques enlèvent localement la matière entre un fil conducteur et la pièce. Le fil est guidé de part et d’autre de l’ébauche. Un profil traversant à section constante se prête à une trajectoire plane avec fil rectiligne.

### Q7.4

> [!INDICATION]
> Superposer mentalement le tracé de DR8 et le contour du crochet. Isoler les arêtes qui déterminent la forme de la pièce produite.

> [!INDICATION]
> Penser au défaut que peut laisser la reprise de trajectoire à la fermeture du contour. Situer la matière à garder avant de choisir le côté du décalage.

#### Solution

Sur la vue du DR8, on place le départ A au milieu du grand dos rectiligne, en dehors des arêtes qui découpent le crochet. Le tracé simplifié est vu dans l’axe du fil.

```text
                entrée et sortie dans la chute
                              ↘ ↗
        ┌──────────→───────────A──────→───────────────┐
        ↑                                             ↓
        │          ┌─╲                                │
        │          │   ╲─────←────╲                   │
        │    ┌──┐  │                ╲─┐               │
        │    │  └──┘                  │               │
        │  ┌─┘                        └─────────┐     │
        └──┘                                    └─────┘
```

Depuis la chute, le fil arrive en A par un raccord arrondi, tangent au dos et dirigé vers la droite. Il descend le flanc droit, parcourt les décrochements, les congés et la pente de droite à gauche, puis remonte le flanc gauche. De retour en A par la gauche, il quitte le dos par un raccord arrondi vers la chute. On décale le centre du fil vers la chute d’une distance égale au rayon du fil augmenté de l’entrefer d’usinage. **Une éventuelle marque de raccordement reste sur la face non coupante.**

> [!METHODE]
> Marquer le point d’entrée, une flèche de sens, la boucle entière et la sortie. Le corps du poinçon reste à l’intérieur du trajet. Avec un parcours horaire comme sur le croquis, la matière conservée reste à droite du fil dans le sens du déplacement.

### Q7.5

> [!INDICATION]
> Utiliser la consigne propre au DR8. Relever séparément la déformation déjà imposée au montage et celle qui s’ajoute pendant la course.

> [!INDICATION]
> Les ressorts subissent tous la même course. Répartir l’effort total entre eux avant d’appliquer la loi d’un ressort linéaire.

> [!INDICATION]
> Dans DT19, choisir une ligne qui convient à la fois pour la longueur et pour la raideur. Recalculer l’effort avec la valeur réellement disponible.

#### Solution

**Rappel de cours.** Pour un ressort linéaire comprimé de $x$, la force a pour valeur $Kx$. Quatre ressorts identiques comprimés ensemble fournissent quatre fois cette force. La raideur lue dans le catalogue est celle d’un seul composant.

Le DR8 impose ici un effort total de **2 050 N** réparti entre quatre ressorts. La précompression vaut 4,5 mm et l’épaisseur $e$ de la bande vaut 1 mm (DT16). On calcule la course de travail, la compression totale $x$ et la longueur à vide théorique.

$$
\begin{aligned}
C_t &= 2e+2\ \mathrm{mm}\\
&=2\times1\ \mathrm{mm}+2\ \mathrm{mm}\\
&=4{,}000\ \mathrm{mm}\\
x &= L_{pc}+C_t\\
&=8{,}500\ \mathrm{mm}\\
L_v &= 5x\\
&=42{,}500\ \mathrm{mm}
\end{aligned}
$$

Chaque ressort doit fournir 512,5 N en fin de course. Pour quatre ressorts identiques en parallèle,

$$
\begin{aligned}
K_{\min} &= \frac{F_{\text{dév}}}{4x}\\
&=\frac{2\,050}{4\times8{,}5}\\
&\approx 60{,}294\ \mathrm{N/mm}
\end{aligned}
$$

Les trois séries du DT19 ont un diamètre extérieur de 16 mm. La première longueur à vide supérieure à 42,5 mm est 44 mm. À cette longueur, les séries 356 et 357 donnent respectivement 30 et 42,8 N/mm. Seule la série 358 atteint la raideur requise.

| Série | Diamètre extérieur | Longueur à vide | Raideur | Couleur |
|---|---|---|---|---|
| 358 | 16 mm | 44 mm | 60,9 N/mm | Jaune |

$$
\begin{aligned}
F_{\mathrm{fourni}} &= 4K_{\mathrm{catalogue}}x\\
&=4\times60{,}9\times8{,}5\\
&=2\,070{,}6\ \mathrm{N}
\end{aligned}
$$

La compression de 8,5 mm reste inférieure aux 11 mm de la colonne B. **Commander quatre ressorts jaunes `358-16-44-60.9`**, en conservant 4,5 mm de précompression au montage.

**Contrôle des positions.** Avec le ressort de série, la longueur montée avant travail est de 39,5 mm. En fin de course, elle vaut 35,5 mm. La compression maximale représente

$$
\begin{aligned}
\tau &= 100\,\%\times\frac{x}{L_{\mathrm{catalogue}}}\\
&=100\,\%\times\frac{8{,}5}{44}\\
&\approx19{,}318\ \%
\end{aligned}
$$

Ce point est entre les indications A (17 %) et B (25 %) de la série jaune. Les quatre ressorts fournissent ensemble 20,6 N de plus que demandé à cette compression.

> [!PIEGE]
> La Q6.3 estime l’effort par un pourcentage pour comparer les presses. Pour dimensionner les ressorts, le DR8 impose directement l’effort à atteindre en fin de course.

## Bilan

**Deux décisions de production.** Le PP injecté devient intéressant à partir de 3 883 carters. À 5 000 carters, le gain de la première série atteint environ 633,33 €. Pour le crochet, la disposition verticale limite les pertes à 42,894 %. Le besoin de 44,533 kN conduit à la presse 2 de 60 kN.

**Pour refaire le sujet sans aide**, reprendre les quatre contrôles suivants.

| Question à se poser | Contrôle à effectuer | Questions à refaire |
|---|---|---|
| À quoi se rapporte la donnée ? | Passer de l’heure ou de la moulée à la pièce. Conserver la pente exacte jusqu’au choix de l’entier. | Q1.1 à Q1.4 |
| Que permet de conclure un graphique ? | Recouper les plages de propriétés et lire la légende propre à chaque simulation avant de proposer une modification. | Q2 et Q3.1 à Q3.4 |
| Quel élément reste solidaire de quel autre ? | Faire fonctionner le moule puis l’outil à suivre, de la fermeture au retour, et contrôler les appuis. | Q4.1 à Q4.4, Q7.1 et Q7.2 |
| Quelle grandeur dimensionne l’outil ? | Passer du jeu diamétral au jeu radial, du périmètre à la section cisaillée et de la force totale à la raideur unitaire. | Q5.1 à Q6.5 et Q7.5 |

La même démarche s’applique à une autre pièce de tôle. On identifie la partie conservée, on fixe le jeu sur l’outil complémentaire, puis on suit la matière depuis le premier poinçonnage jusqu’à la séparation du flan. Pour un poinçon de forme, le choix du procédé et le point d’entrée de l’outil se justifient à partir des faces qui produisent effectivement le contour.
