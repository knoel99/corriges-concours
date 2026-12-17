# BTS CIM E51 — Gant bionique 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/00cc6f7f7a0a31e55fb78ec5cb9ee37ee3c50d2b#diff-5e53c5c5526bdba65dae6514ed7a6e52d0c269c2db2a23d2fae43df1f2847f90) |

## Présentation du sujet

Le gant BIOHAND assiste la préhension grâce à cinq câbles commandés séparément. Dans chaque unité de traction, la courroie entraîne une vis. L’écrou déplace le **crochet** qui tire sur la tirette du câble. Le **carter** protège les poulies et la courroie.

L’épreuve E51 de BTS CIM, coefficient 2, dure **4 h**. Le dossier technique DT1 à DT19 se lit avec les six pages de travail demandé et les huit documents réponses. Les 26 questions se répartissent en sept activités. Les temps conseillés donnent la répartition suivante.

- **Lecture, 25 min.** Repérer les deux pièces sur DT4 à DT7 et DT14 à DT16, puis associer à chaque question son document réponse.
- **Partie 1, 115 min.** Consacrer 30 min aux coûts, 25 min au choix du polymère sur DR1, 25 min à la simulation et 35 min au moule sur DR2 à DR5.
- **Partie 2, 100 min.** Prévoir 30 min pour coter le poste de poinçonnage, 35 min pour choisir la presse et 35 min pour définir la bande et l’outil sur DR6 à DR8.

La difficulté se concentre sur les coupes du moule et le passage de la mise en bande aux opérations réelles. Les coûts, le choix de matériau et les efforts de presse se traitent indépendamment de ces dessins. Les résultats sont arrondis au millième et les croquis cotés en millimètres.

## Partie 1 — Production du carter

L’entreprise veut produire 5 000 carters par an. Avant d’engager la fabrication du moule, il faut établir l’intérêt économique du changement et vérifier que le carter pourra être rempli et démoulé.

## Activité 1 — Étude économique

**Rappel de cours.** Dans un modèle de coût affine, le terme fixe représente l’investissement initial et la pente le coût d’une pièce supplémentaire.

### Q1.1

> [!INDICATION]
> Distinguer ce qui est payé une fois, ce qui est payé à l’heure et ce qui est payé à chaque moulée.

> [!INDICATION]
> Relever dans DT11 combien de pièces sortent d’un lot de frittage et combien sortent d’un cycle de presse. Vérifier pour quel procédé la matière est déjà comprise.

#### Solution

**Frittage.** La machine existe déjà. Le prix d’une heure comprend la poudre. Pour un lot de $q$ pièces fabriquées en $t$ heures au tarif $h_{\mathrm f}$, le coût unitaire vaut

$$A_{\mathrm f}=\frac{h_{\mathrm f}t}{q}$$

$$A_{\mathrm f}=\frac{10\times8}{120}\ \mathrm{EUR/carter}$$

Le lot coûte 80 € et la valeur exacte par pièce est $2/3$ d’euro. Aucun outillage spécifique n’est à ajouter.

**Injection.** Soient $m$ le nombre d’empreintes, $c$ la cadence en cycles par heure et $p$ le coût matière d’une moulée. La production horaire est de $cm$ carters, soit 400. On divise le coût matière par le nombre de pièces dans une moulée et le tarif horaire $h_{\mathrm i}$ par la production horaire.

$$A_{\mathrm i}=\frac{p}{m}+\frac{h_{\mathrm i}}{cm}$$

$$A_{\mathrm i}=\left(\frac{0{,}05}{2}+\frac{30}{200\times2}\right)\ \mathrm{EUR/carter}$$

Les deux contributions sont respectivement de 0,025 et 0,075 €/carter. Le moule comprend une carcasse et l’usinage de chacune des deux empreintes.

$$B_{\mathrm i}=B_{\mathrm{carcasse}}+mB_{\mathrm{empreinte}}$$

$$B_{\mathrm i}=(1\,200+2\times500)\ \mathrm{EUR}$$

```text
Poste                    Frittage          Injection
──────────────────────────────────────────────────────
A, en €/carter              0,667              0,100
B, en €                         0              2 200
```

> [!PIEGE]
> Le prix de 0,05 € porte sur toute la moulée. Compter cette somme par carter doublerait le poste matière de l’injection.

### Q1.2

> [!INDICATION]
> Quelle dépense subsiste pour chaque procédé quand aucune pièce n’a encore été fabriquée mais que l’outillage est prêt ?

#### Solution

Dans le modèle $C_t(n)=An+B$, les coûts en euros pour $n$ carters sont

$$\boxed{C_{\mathrm{frit}}(n)=\frac{2}{3}n}$$

$$\boxed{C_{\mathrm{inj}}(n)=0{,}100n+2\,200}$$

Le premier coût part de zéro. La seconde droite part du prix du moule et croît moins vite. Le modèle de TD1 répartit les dépenses de chaque lot ou cycle sur les carters produits.

### Q1.3

> [!INDICATION]
> Repérer d’abord le volume pour lequel les deux procédés reviennent au même prix.

> [!INDICATION]
> Isoler le nombre de pièces en gardant la fraction exacte issue du lot de frittage. Examiner ensuite les deux entiers voisins.

#### Solution

En posant les coûts totaux égaux, on obtient

$$(A_{\mathrm{frit}}-A_{\mathrm{inj}})n_0=B_{\mathrm{inj}}-B_{\mathrm{frit}}$$

À l’intersection des deux droites, l’économie variable cumulée compense le surcoût fixe.

$$n_0=\frac{B_{\mathrm{inj}}-B_{\mathrm{frit}}}{A_{\mathrm{frit}}-A_{\mathrm{inj}}}$$

$$n_0=\frac{2\,200}{2/3-0{,}100}$$

$$n_0\simeq3\,882{,}353$$

La pente de la droite d’injection est la plus faible. **L’injection est donc moins coûteuse à partir de 3 883 carters** dans le modèle imposé.

On peut contrôler le sens du choix en calculant le gain $G(n)$ procuré par l’injection.

$$G(n)=C_{\mathrm{frit}}(n)-C_{\mathrm{inj}}(n)$$

$$G(3\,882)=-0{,}200\ \mathrm{EUR}$$

$$G(3\,883)\simeq0{,}367\ \mathrm{EUR}$$

> [!METHODE]
> Conserver la valeur non arrondie de la pente dans la calculatrice. Sur plusieurs milliers de pièces, quelques dix-millièmes d’euro par pièce suffisent à déplacer le seuil.

### Q1.4

> [!INDICATION]
> Comparer les dépenses sur la première série en incluant tout l’investissement. Vérifier aussi la cadence, qui motive le changement de procédé.

#### Solution

Pour 5 000 carters, outillage compris, on obtient

$$C_{\mathrm{frit}}(5\,000)\simeq3\,333{,}333\ \mathrm{EUR}$$

$$C_{\mathrm{inj}}(5\,000)=2\,700{,}000\ \mathrm{EUR}$$

Le gain de première année est donc de **633,333 €**. La production horaire par frittage vaut $q/t$, soit 15 carters par heure. Pour la presse, les deux empreintes donnent 400 carters par heure. Pour un volume annuel donné, le temps machine se déduit de la cadence $c_{\text{pièces}}$.

$$t_{\mathrm{machine}}=\frac{n}{c_{\text{pièces}}}$$

Le modèle donne environ 333,333 h de frittage contre 12,500 h d’injection. **Le changement est justifié dès la première année**, tant pour le coût que pour la disponibilité des machines. Le moule est ensuite réutilisable.

## Activité 2 — Choix d’un matériau

**Rappel de cours.** Le module de Young caractérise la rigidité élastique, la dureté la résistance locale à l’indentation et la ténacité la résistance à la propagation d’une fissure. Un domaine sur le graphe regroupe plusieurs grades d’une même famille de polymères.

### Q2

> [!INDICATION]
> Regarder les axes de chaque diagramme. L’ordre des deux graphes change entre DT8 et DR1.

> [!INDICATION]
> Tracer les limites du cahier des charges sur chaque graphe et conserver les domaines qui ont une portion dans la zone admise. Croiser ensuite les deux listes.

#### Solution

Sur le graphe **prix en fonction du module**, tracer les verticales à 1 et 2 GPa. Entre les deux, garder les points sous 2 €/kg. Le PE est trop souple, le PVC et le PET sont trop rigides.

Sur le graphe **dureté en fonction de la ténacité**, garder la région au-dessus ou sur l’horizontale 10 HV, strictement à droite de la verticale $2\ \mathrm{MPa}\sqrt{\mathrm m}$. Le PS manque de ténacité. Le PE n’atteint pas la dureté requise.

```text
Famille      Prix et module     Dureté et ténacité
───────────────────────────────────────────────────────
PE                 Non          Non
PS                 Oui          Non
PVC et PET         Non          Oui
PP                 Oui          Oui, pour les grades durs
```

Le choix pour DR1 est donc **un polypropylène injectable dont la dureté atteint au moins 10 HV**. Les deux diagrammes permettent de présélectionner une famille. La fiche du grade retenu doit confirmer que les quatre conditions sont réunies pour la même référence.

> [!PIEGE]
> Le centre de l’ellipse du PP est sous 10 HV. Écarter toute la famille sur ce seul point ferait perdre les grades les plus durs.

## Activité 3 — Étude de rhéologie

**Rappel de cours.** Une ligne de soudure se forme à la rencontre de deux fronts de matière. Une inclusion d’air apparaît si les fronts isolent une poche de gaz. Une retassure est un affaissement local de surface dû au retrait de la matière lors du refroidissement. DT10 donne trois cartes pour distinguer ces phénomènes.

### Q3.1

> [!INDICATION]
> Repérer les lignes noires sur la carte des températures, puis comparer l’échelle de la carte à la fenêtre de transformation du polymère.

> [!INDICATION]
> À défaut de deux températures ponctuelles de part et d’autre d’une ligne, quelle borne supérieure de leur différence peut-on donner ?

#### Solution

Le flux se sépare en passant autour des formes qui créent les trous de fixation. Sur DT10, il se ressoude notamment derrière ces obstacles, sur le bossage et au bout du carter opposé à l’injection.

Même entre le point le plus froid et le point le plus chaud, l’écart ne dépasse pas l’étendue de la carte.

$$\Delta T_{\mathrm{carte}}=T_{\max}-T_{\min}$$

$$\Delta T_{\mathrm{carte}}=(239{,}3751-236{,}9503)\,{}^\circ\mathrm C$$

$$\boxed{\Delta T_{\mathrm{carte}}\simeq2{,}425\ {}^\circ\mathrm C}$$

Les fronts restent proches des 240 °C d’injection et dans la plage de transformation de 215 à 245 °C. **La simulation n’indique pas de faiblesse thermique marquée aux soudures.** La résistance effective dépend aussi de l’évacuation des gaz.

Même dans le bleu de cette carte, la matière reste assez chaude pour favoriser la liaison des fronts.

> [!METHODE]
> Pour interpréter une carte, lire la grandeur, l’unité et les extrêmes avant les couleurs. La même teinte sur deux cartes de DT9 et DT10 peut représenter des phénomènes différents.

### Q3.2

> [!INDICATION]
> Reporter les points rouges de la vue en perspective sur la coupe A-A et le détail E de DT7.

> [!INDICATION]
> Pour chaque poche, chercher soit une forme qui évite d’emprisonner le gaz, soit un chemin continu du gaz jusqu’à l’extérieur du moule.

#### Solution

**Au fond du carter.** À l’extrémité éloignée du seuil, l’air risque de rester dans l’angle entre le fond et le flanc. Un congé intérieur facilite le balayage de cet angle. On adapte le rayon extérieur pour ne pas créer de surépaisseur. Si la poche persiste, on utilise le joint d’un insert ventilé au point de fin de remplissage.

**Sur la forme centrale.** Le détail E montre deux ailes et une portée percée. Arrondir les bouts de la forme et réaliser le trou avec une broche rapportée. La portée ajustée de la broche laisse un très faible passage pour l’air. Un dégagement en arrière de cette portée communique avec l’extérieur.

```text
Angle du fond                Évent autour de la broche
  │        │                 poche d’air
  │        │                      ↓
  └───     ╰───              jeu court et calibré
  vif      congé                  ↓
                             dégagement → extérieur
```

Les deux corrections visent à **chasser l’air avant la fermeture du front de matière**. Le passage au contact du polymère doit rester assez fin pour éviter les bavures.

> [!PIEGE]
> Un dégagement borgne autour d’une broche comprime encore le gaz. Il faut représenter la sortie de l’évent.

### Q3.3

> [!INDICATION]
> Observer la forme exacte de la tache rouge au bas de DT10. Superposer mentalement cette zone au détail E et repérer où plusieurs parois se rejoignent.

#### Solution

Le fond et la traverse du bossage ne refroidissent pas à la même vitesse. Dans la jonction massive, le cœur reste chaud après solidification de la peau. Son retrait tardif attire la surface vers l’intérieur et marque la pièce.

La zone rouge suit la traverse du bossage central. **Évider la partie massive entre les deux ailes** dans le sens de démoulage et conserver deux nervures minces raccordées au fût de vis. Le trou et son lamage restent inchangés.

```text
Vue du bossage côté ouverture, matière en # et trou en O

        Avant                    Après
  #####     #####          ###         ###
    ###########              ###     ###
     #########                 #######
       ##O##                    ##O##
        ###                      ###
```

L’évidement s’ouvre du côté du noyau pour permettre un démoulage direct. La portée Ø2,2 et le lamage Ø3,5 conservent leur fonction de fixation.

### Q3.4

> [!INDICATION]
> Séparer ce que montre la simulation initiale, les défauts que la conception permet de corriger et les vérifications à faire après modification.

#### Solution

La carte des temps de DT9 montre que le front atteint l’extrémité opposée au point d’entrée. Le temps maximal est de 0,7228 s, soit **0,723 s** au millième. La carte de pression en fin de remplissage atteint 23,44 MPa à proximité de l’entrée.

- Le remplissage complet et les fronts encore chauds permettent de conserver le principe d’alimentation.
- Les poches de gaz au fond et sur la forme centrale demandent des raccordements arrondis et une mise à l’air.
- Le retrait local du bossage impose d’évider la jonction pour retrouver des épaisseurs régulières.

**Le procédé est retenu pour la suite de l’étude.** On relancera la simulation avec le bossage modifié et les évents, puis on contrôlera sur les premières pièces le remplissage, l’état de surface et la tenue des lignes de soudure.

## Activité 4 — Conception du moule d’injection

Le moule à deux plaques de DT9 comporte une partie fixe côté injection et une partie mobile portant la batterie d’éjection. **Rappel de cours.** Au refroidissement, une pièce creuse se contracte sur le noyau qui forme sa face intérieure. Cette contraction détermine le côté où la pièce aura tendance à rester lors de l’ouverture.

### Q4.1

> [!INDICATION]
> Sur les deux coupes de DR2, distinguer le côté ouvert de la coque et le fond fermé. Attribuer le volume intérieur au demi-moule qui peut s’en retirer sans obstacle.

> [!INDICATION]
> Sur DT9, retrouver le même bord grâce aux deux petits trous voisins du point d’injection. Sur quelle moitié la batterie d’éjection peut-elle agir ?

#### Solution

L’épaisseur totale de 8,5 mm est portée dans le sens d’ouverture. La bride constitue la plus grande section projetée. En plaçant le joint sur sa face plane côté ouverture, on dégage l’extérieur de la coque dans une moitié et l’intérieur dans l’autre.

Le **plan de joint** passe par la face plane du rebord rectangulaire de 19 × 38, perpendiculairement à la direction d’ouverture. Pour les deux dispositions de DR2, le **seuil latéral** est au milieu du petit côté entre les deux trous Ø2, sur la tranche de la bride (DT9). Le décrochement de la bride repère ce côté sur les coupes. Il se trouve **en haut dans la solution 1** et **en bas dans la solution 2**, où la pièce est tournée de 180°.

```text
Coupe DR2        Solution 1               Solution 2
                   ◇                              ◇
                   ↓                              ┆
           V V V V ●───────┐ B B        V V ┌────── B B B B
           V V V V   V V V │ B B        V V │ B B   B B B B
           V V V V   V V V │ B B        V V │ B B   B B B B
           V V V V ────────┘ B B        V V └─────● B B B B
                   ┆                              ↑
                   ◇                              ◇
```

Les losanges repèrent le plan de joint et le point fléché le seuil. Le vert $\textcolor{green}{\blacksquare}$ (V) désigne le mobile à gauche, le bleu $\textcolor{blue}{\blacksquare}$ (B) le fixe à droite. Le noyau intérieur prend la couleur du demi-moule qui le porte.

- **Solution 1, noyau mobile à gauche.** Le retrait serre la pièce sur le noyau côté éjection. Les marques restent sur la face intérieure. Il faut prévoir le décollement autour des broches.
- **Solution 2, noyau fixe à droite.** Le fond extérieur est accessible côté mobile. Le retrait retient toutefois le carter côté fixe, hors de portée de la batterie d’éjection.

**Choix de la solution 1** pour que le carter suive la partie mobile à l’ouverture.

Sur DR2, prolonger le repère du joint en trait mixte terminé par les losanges de DT9.

> [!METHODE]
> Simuler l’ouverture en deux temps. D’abord, éloigner le demi-moule mobile avec la pièce serrée sur son noyau. Ensuite, vérifier qu’un organe porté par cette moitié peut faire glisser la pièce hors du noyau.

### Q4.2

> [!INDICATION]
> Sur la vue de face, répartir des points de poussée autour du bossage et des trous. Avec une plaque, chercher au contraire toute la surface plane accessible.

> [!INDICATION]
> En coupe, suivre la transmission de l’effort depuis la batterie jusqu’au plastique. Repérer les zones minces sollicitées dans chaque solution.

#### Solution

La bride affleure le plan de joint et le fond se trouve au bout du noyau.

Une implantation possible sur DR3 comporte **quatre éjecteurs Ø3** sur la bride, les deux du bas près des trous Ø2, et **deux Ø6** au fond, de part et d’autre du bossage. Leurs extrémités épousent les deux niveaux d’appui. Sur DR4, la plaque dévêtisseuse entoure le noyau et pousse la face plane du rebord.

```text
 DR3, appuis ponctuels       DR4, surface d’appui en #
 ┌─────────────────┐         ┌─────────────────┐
 │ •      ◯      • │         │#################│
 │                 │         │###╭─────────╮###│
 │        Y        │         │###│    Y    │###│
 │        ◯        │         │###│         │###│
 │ •             • │         │###╰─────────╯###│
 │ o             o │         │#o#############o#│
 └─────────────────┘         └─────────────────┘
 • Ø3    ◯ Ø6    o trou Ø2    Y bossage central
```

**À reporter en coupe.** Les tiges prennent appui sur la batterie et coulissent parallèlement à l’ouverture. Les Ø3 s’arrêtent à la bride. Ils sont situés hors de C–C et reportés sur le croquis pour montrer leur appui. Les Ø6 apparaissent en C–C et traversent le noyau jusqu’au fond. Pour DR4, des tiges entraînent une plaque profilée qui glisse autour du noyau. Hachurer toute la couronne d’appui en excluant les deux trous.

```text
DR3, C–C et report des Ø3      DR4, plaque autour du noyau
        Ø3 ─────→╞═══════╗      tige ────→██╞═══════╗
        Ø6 ─────────────→║                   noyau  ║
                  bossage╢                   bossage╢
        Ø6 ─────────────→║                   noyau  ║
        Ø3 ─────→╞═══════╝      tige ────→██╞═══════╝
```

- **Éjecteurs cylindriques.** Les composants standard et les perçages simples limitent le coût. La pression locale peut marquer ou fléchir le fond mince. La poussée reste décalée par rapport aux broches.
- **Plaque dévêtisseuse.** La poussée répartie sur le pourtour préserve le fond et équilibre l’éjection. Le profilage, le guidage et l’entraînement d’une plaque supplémentaire augmentent le coût.

**Entre ces deux solutions, on retient la plaque dévêtisseuse** pour limiter la déformation du carter.

À effort égal, augmenter la surface d’appui diminue la pression moyenne sur le plastique encore chaud.

> [!PIEGE]
> La comparaison porte ici sur deux solutions. La question suivante introduit un choix différent de l’entreprise. Il faut alors reprendre le dessin de DT11.

### Q4.3

> [!INDICATION]
> Commencer par le trajet de la matière, de la carotte à la pièce. Repérer ensuite sur l’axe central les deux diamètres du trou étagé de DT7.

> [!INDICATION]
> Sur DT11, distinguer l’organe qui moule le trou de celui qui pousse sa couronne. Déterminer quelle tête doit suivre la batterie lors de l’éjection.

#### Solution

Le plan de joint PJ sépare le porte-empreinte mobile de 40 mm du porte-empreinte fixe de 50 mm. DR5 donne déjà la carotte du côté droit et la silhouette de la pièce. Une seule empreinte est à compléter.

```text
          Partie mobile (vert)                      PJ  Partie fixe (bleu)
                                                     │
       [tête Z dans la batterie]══ arrache en Z ═══╗ │
                                                   ╚═╪══════← carotte conique
                                                     ↓ canal
                                                     ● seuil ─→ bride

   Semelle mobile       Batterie      Noyau mobile   │  Cavité     Semelle fixe
                    tête du tube 1                   │
                          ╔══════ tube 1 ════════════╡ PP  ┌────────────┐
   [tête Ø2,2]════════════╬══════ broche Ø2,2 ═══════╪═════╡ Ø3,5     [tête]
                          ╚══════ tube 1 ════════════╡ PP  └────────────┘
                                                     │←1mm→│
```

**Circuit matière et arrachement.** En violet, prolonger la carotte conique jusqu’au plan de joint. La grosse extrémité débouche sur le canal qui rejoint la pièce par un seuil de section réduite, sur la tranche de la bride. Aligner sur la carotte un arrache en Z. Le décrochement accroche la matière solidifiée et retire la carotte de la buse à l’ouverture. L’arrache, guidé côté mobile et entraîné par la batterie, avance ensuite avec la grappe.

**Noyau et broches.** En orange, positionner le noyau de la coque par une portée ajustée et un épaulement, avec sa collerette retenue par la contre-plaque mobile. Côté fixe, la tête de la broche bleue Ø3,5 est logée dans le porte-empreinte et bloquée par la semelle. Elle forme le lamage.

Côté mobile, la broche rouge Ø2,2 part de la semelle, traverse la batterie et dépasse de 1 mm le joint. Les deux broches sont coaxiales et leurs bouts se touchent moule fermé. Ce contact empêche qu’une membrane de plastique obture le passage de la vis.

**Éjection et ajustements.** Le tube 1 en vert foncé est pris par la tête entre les deux plaques d’éjection. Son extrémité affleure le joint au repos. Il pousse sur l’anneau de matière qui entoure le Ø2,2.

- **Tube et broche.** L’ajustement Ø2,2 H5/g6 de la portée active guide le tube en translation sur la broche.
- **Tube et noyau.** Pour le diamètre extérieur Ø4 g6 de DT13, un alésage H7 assure un guidage glissant près de la matière. Cet alésage est coaxial à la broche pour que le tube coulisse librement.
- **Noyau et broche fixe.** Les portées de centrage ajustées dans les logements assurent la position. Les épaulements en appui empêchent le recul.
- **Arrache et porte-empreinte.** Guider l’arrache près du canal par une portée glissante.
- **Traversées et têtes.** Dans les passages sans guidage et autour des têtes, laisser un dégagement radial pour éviter le coincement des longues tiges. Retenir les têtes axialement.

La batterie dispose de 52 mm d’espace libre devant elle. À l’éjection, **le tube et l’arrache avancent vers la droite, la broche Ø2,2 reste solidaire de la semelle mobile**. Les autres éjecteurs de DT11 sont hors de cette coupe.

> [!METHODE]
> Suivre une pièce depuis sa tête jusqu’à son extrémité active. Les deux têtes du tube et de sa broche doivent être liées à des plaques différentes pour qu’un déplacement relatif soit possible.

### Q4.4

> [!INDICATION]
> Compter d’abord les positions de DT11 pour une seule empreinte. Associer à chaque couronne d’éjection la broche qui la traverse.

> [!INDICATION]
> Prendre comme origine le dos de la tête de l’élément étudié. Sur DR5, choisir les cotes qui se suivent sans recouvrement. Sur DT13, distinguer le diamètre de commande du diamètre extérieur.

#### Solution

**1. Compter les éléments.** DT11 montre par empreinte deux éjecteurs cylindriques en haut, un tube 1 au centre et deux tubes 2 en bas. À chaque tube correspond une broche. Le moule comporte deux empreintes.

**2. Calculer les longueurs minimales.** Un élément entraîné par la batterie part du dos de la plaque d’éjection. Pour atteindre le joint, il parcourt les épaisseurs de cette plaque, de l’espace libre, de la contre-plaque et du porte-empreinte mobile.

$$L_{\text{éj}}=e_{\mathrm{plaque}}+e_{\mathrm{libre}}+e_{\mathrm{contreplaque}}+e_{\mathrm{porte}}$$

$$L_{\text{éj}}=(20+52+50+40)\ \mathrm{mm}$$

$$\boxed{L_{\text{éj}}=162\ \mathrm{mm}}$$

Pour les broches, on choisit une tête encastrée dont le dos affleure l’arrière de la semelle mobile. La distance $L_0$ de cette origine au joint passe par la semelle, le tasseau, la contre-plaque et le porte-empreinte.

$$L_0=e_{\mathrm{semelle}}+e_{\mathrm{tasseau}}+e_{\mathrm{contreplaque}}+e_{\mathrm{porte}}$$

$$L_0=(40+105+50+40)\ \mathrm{mm}$$

$$L_0=235\ \mathrm{mm}$$

La broche 1 dépasse le joint de 1 mm pour former le Ø2,2 jusqu’au lamage. La broche 2 traverse toute la bride de 1,5 mm. Ces deux cotes se lisent sur la coupe A-A de DT7.

$$L_1=L_0+1\ \mathrm{mm}$$

$$L_2=L_0+1{,}5\ \mathrm{mm}$$

**3. Choisir les références.** Dans DT12 et DT13, on conserve la première longueur disponible au moins égale au besoin pour le diamètre considéré.

```text
Élément             Ø (mm)  Qté  L mini (mm)   Référence
──────────────────────────────────────────────────────────
Cylindrique           3       4     162         644-3-200
Broche du tube 1      2,2     2     236         641-2.2-250
Broche du tube 2      2       4     236,5       644-2-250
Tubulaire 1 (Ø int.)  2,2     2     162         626-2.2-175
Tubulaire 2 (Ø int.)  2       4     162         626-2-175
```

**Le diamètre intérieur de chaque tubulaire correspond au diamètre de sa broche.** La broche Ø2 peut aussi être prise en série nitrurée 641-2-250.

Ainsi, à Ø3, la longueur 160 mm est trop courte pour obtenir 162 mm. Pour la série 626, les deux tubes ont le même diamètre extérieur de 4 mm. C’est l’alésage $D$ qui change. Un tube d’alésage 2,2 mm sur une broche Ø2 laisserait un jeu diamétral nominal de 0,2 mm, incompatible avec le guidage prévu.

> [!PIEGE]
> Les plaques d’éjection et l’espace de 52 mm se trouvent à l’intérieur de l’intervalle couvert par le tasseau de 105 mm. Les additionner une seconde fois allongerait artificiellement les broches.

## Partie 2 — Production du crochet d’entraînement

Le crochet en acier S235 de 1 mm est découpé sur un outil à suivre avec dévêtisseur élastique. L’étude porte sur le trou central, puis sur la bande et l’outil complet.

## Activité 5 — Détermination des jeux

**Rappel de cours.** Le jeu diamétral est la différence entre l’ouverture de la matrice et le diamètre du poinçon. Lorsque les axes sont confondus, le jeu visible d’un seul côté de la coupe est le jeu radial.

### Q5.1

> [!INDICATION]
> Dans le premier tableau, rechercher la caractéristique qui traduit directement l’exigence du plan. Garder son numéro de cas pour le second tableau.

> [!INDICATION]
> Lire la matière et l’épaisseur dans le cartouche de DT16. Vérifier si les pourcentages de DT15 concernent un côté ou les deux.

#### Solution

La bavure est la petite saillie laissée côté sortie. C’est la ligne B de DT14 qui permet de comparer les cinq cas.

```text
Cas de DT14         1        2        3        4        5
Bavure (% de e)   12 à 16   6 à 10   3 à 6   7 à 10  10 à 15
```

Le **cas 3** de DT14 minimise la bavure, de 3 à 6 % de l’épaisseur. Pour le S235, acier doux de 1 mm (DT16), le jeu diamétral $J$ correspondant vaut 8 à 10 % de l’épaisseur (DT15).

$$J_{\min}=0{,}08e$$

$$\boxed{J_{\min}=0{,}080\ \mathrm{mm}}$$

$$J_{\max}=0{,}10e$$

$$\boxed{J_{\max}=0{,}100\ \mathrm{mm}}$$

$$IT_J=J_{\max}-J_{\min}$$

$$\boxed{IT_J=0{,}020\ \mathrm{mm}}$$

Pour cette tôle, la hauteur de bavure correspondant au cas retenu est de 0,030 à 0,060 mm.

> [!PIEGE]
> Le cas qui donne le jeu le plus petit ne donne pas forcément la bavure la plus faible. Changer de colonne entre les deux tableaux ferait perdre le critère du plan.

### Q5.2

> [!INDICATION]
> Identifier ce qui reste sur le crochet et ce qui tombe dans la matrice. Quel élément de l’outillage impose le diamètre de la partie conservée ?

#### Solution

On veut conserver le trou dans la bande. Le petit disque extrait tombe à travers la matrice. En poinçonnage, la dimension nominale de l’ouverture obtenue est celle du poinçon. On augmente le diamètre de la matrice pour assurer le jeu.

$$\boxed{d_p=2{,}200\ \mathrm{mm}}$$

$$D_{m,\min}=d_p+J_{\min}$$

$$D_{m,\min}=2{,}280\ \mathrm{mm}$$

$$D_{m,\max}=d_p+J_{\max}$$

$$D_{m,\max}=2{,}300\ \mathrm{mm}$$

La cotation de l’ouverture de matrice par rapport au poinçon nominal est donc

$$\boxed{D_m=2{,}200^{+0{,}100}_{+0{,}080}\ \mathrm{mm}}$$

L’écart entre ces limites retrouve les 0,020 mm de Q5.1. Cette cotation affecte tout l’intervalle disponible à la matrice pour un poinçon supposé à la cote nominale.

### Q5.3

> [!INDICATION]
> Dessiner la bande en appui sur le dessus de la matrice. Choisir ce plan comme origine de la pénétration.

> [!INDICATION]
> Placer sur le même axe le poinçon et l’ouverture de matrice. Répartir leur différence de diamètre de part et d’autre de l’axe.

#### Solution

La coupe DT17 est donnée ouverte. En position fermée, le poinçon a traversé la bande et s’est encore déplacé d’une épaisseur dans la matrice. Il descend donc de 2 mm depuis la face supérieure de la bande, dont 1 mm dans la matrice.

$$j_r=\frac{D_m-d_p}{2}$$

$$j_{r,\min}=\frac{0{,}080}{2}\ \mathrm{mm}$$

$$j_{r,\max}=\frac{0{,}100}{2}\ \mathrm{mm}$$

Le jeu radial est la moitié du jeu diamétral, soit **0,040 à 0,050 mm de chaque côté**. Le poinçon pénètre de **1,000 mm sous la face supérieure de la matrice**.

```text
Coupe fermée, jeu amplifié
                         ← Ø2,200 →
                         ┌─────────┐
                         │ poinçon │
dessus de bande ──╔══════│         │══════╗──┐
                  ║      │         │      ║  │ e = 1 mm
face de matrice ──╚════╗ │         │ ╔════╝──┼
 matrice //////////////║ │         │ ║////// │ pénétration = 1 mm
bout du poinçon ───────║ └─────────┘ ║───────┘
                       ║ ▒▒ chute ▒▒ ║
                      /               \   dépouille
                      ←───────────────→
                        Ø2,280 à 2,300

 Détail d’un côté de la portée droite
 flanc du poinçon  │← jeu radial →│  alésage de matrice
                   │ 0,040 à 0,050│
```

La portée droite de matrice reçoit la chute d’une épaisseur avant la dépouille d’évacuation. Le jeu radial se cote entre un flanc du poinçon et le bord de la partie droite de la matrice.

## Activité 6 — Choix de la presse de découpe

**Rappel de cours.** Dans un outil à suivre en régime établi, chaque avance d’un pas apporte de la matière à l’entrée et permet de libérer un crochet en sortie. La surface consommée se mesure dans le plan de la bande. Pour calculer un effort de coupe, il faut ensuite considérer la surface cisaillée dans l’épaisseur.

### Q6.1

> [!INDICATION]
> Sur les trois dessins de DT17, isoler le rectangle que l’on peut répéter dans le sens de l’avance.

> [!INDICATION]
> Les cotes de pas et de largeur portées sur les dessins incluent les intervalles nécessaires. Comparer les aires, même lorsqu’une pièce chevauche la limite du rectangle.

#### Solution

Les portions de pièces qui chevauchent deux rectangles se compensent. En disposition verticale, le pas inclut déjà l’espacement de 1,50 mm ajouté à l’encombrement de 10,64 mm.

Pour une pièce par pas, la surface consommée est le produit du pas $p$ par la largeur de bande $b$.

$$S_{\mathrm{brute}}=p\,b$$

```text
Disposition    Pas (mm)    Largeur (mm)    Aire (mm²/crochet)
─────────────────────────────────────────────────────────────
Horizontale      31,50        16,37              515,655
Verticale        12,14        32,96              400,134
De biais         26,57        18,22              484,105
```

**La disposition verticale est la plus économe** en matière par crochet. La largeur de 32,96 mm est la plus grande, mais la diminution du pas compense largement cette largeur. Le gain de surface par rapport à la disposition de biais atteint 83,971 mm² par pièce.

> [!PIEGE]
> Pour le bilan matière, utiliser les trois rectangles cotés de DT17. Le dessin des opérations de DT18 indique un pas de 12 mm pour la mise en bande proposée ensuite.

### Q6.2

> [!INDICATION]
> Sur un pas de bande, quelle surface finit dans le crochet et quelle surface reste dans les chutes et le squelette ? Rapporter la seconde à la surface initiale.

#### Solution

Le sujet fixe l’aire utile d’un crochet. On adopte donc 228,5 mm², sans lui retrancher une nouvelle fois les trous. En gardant le produit non arrondi du pas par la largeur, la chute représente

$$S_{\mathrm{chute}}=S_{\mathrm{brute}}-S_{\mathrm{utile}}$$

$$S_{\mathrm{chute}}\simeq171{,}634\ \mathrm{mm^2}$$

Le taux de perte rapporté à la matière engagée vaut

$$t_{\mathrm{perte}}=100\left(1-\frac{S_{\mathrm{utile}}}{S_{\mathrm{brute}}}\right)$$

$$t_{\mathrm{perte}}=100\left(1-\frac{228{,}5}{12{,}14\times32{,}96}\right)$$

$$\boxed{t_{\mathrm{perte}}\simeq42{,}894\,\%}$$

**Le plafond de 50 % de perte est respecté.**

Le complément à 100 % donne **57,106 % de matière utile**.

### Q6.3

> [!INDICATION]
> Imaginer que l’on déroule la tranche cisaillée le long de tous les contours. Quelles sont les dimensions du rectangle obtenu ?

> [!INDICATION]
> Relever la résistance au cisaillement dans la ligne du matériau de DT15. Les deux pourcentages de TD5 ont la même base de calcul.

#### Solution

En régime établi, plusieurs postes découpent simultanément. Le périmètre total donné de 102,80 mm regroupe déjà les longueurs de poinçonnage et de détourage à utiliser.

La section cisaillée est le produit du périmètre total $P$ et de l’épaisseur $e$, en mm. Pour l’acier doux, DT15 donne une résistance au cisaillement de 400 MPa, soit 400 N/mm². L’effort est obtenu en newtons.

$$F_{\text{déc}}=R_cPe$$

$$F_{\text{déc}}=400\times102{,}80\times1\ \mathrm N$$

$$\boxed{F_{\text{déc}}=41\,120\ \mathrm N}$$

L’éjection et le dévêtissage se calculent tous deux à partir de l’effort de découpage.

$$F_{\text{éj}}=0{,}013F_{\text{déc}}$$

$$\boxed{F_{\text{éj}}=534{,}560\ \mathrm N}$$

$$F_{\text{dév}}=0{,}07F_{\text{déc}}$$

$$\boxed{F_{\text{dév}}=2\,878{,}400\ \mathrm N}$$

L’éjection chasse la débouchure ou la pièce de la matrice. Le dévêtissage sépare la bande du poinçon lors de sa remontée.

> [!METHODE]
> Le nombre 235 de la désignation de l’acier ne donne pas sa résistance à la rupture par cisaillement. Lire celle-ci dans DT15.

### Q6.4

> [!INDICATION]
> Additionner les composantes de l’effort demandées dans le modèle de dimensionnement. Une vérification rapide consiste à les exprimer en fonction d’une seule d’entre elles.

#### Solution

Le bilan des trois efforts donne

$$F_t=F_{\text{déc}}+F_{\text{éj}}+F_{\text{dév}}$$

$$F_t=(41\,120+534{,}560+2\,878{,}400)\ \mathrm N$$

$$\boxed{F_t=44\,532{,}960\ \mathrm N}$$

En factorisant, on retrouve la même valeur.

$$F_t=(1+0{,}013+0{,}07)F_{\text{déc}}$$

Le supplément représente 8,3 % de l’effort de coupe, soit 3 412,960 N.

### Q6.5

> [!INDICATION]
> Convertir l’effort dans l’unité utilisée en tête de DT16 et classer les quatre capacités par ordre croissant.

#### Solution

DT16 donne les capacités 30, 60, 90 et 120 kN. Diviser le total en newtons par mille pour comparer.

L’effort requis vaut environ 44,533 kN. La presse 1 de 30 kN est insuffisante. **La presse 2 de 60 kN** est la plus petite presse disponible convenant à l’effort calculé. Elle laisse 15,467 kN de marge.

## Activité 7 — Définition de l’outil de découpe

**Rappel de cours.** Le squelette est la partie de la bande qui subsiste après découpe. Il assure le transport des ébauches. Les pilotes entrent dans des trous déjà réalisés pour corriger la position de la bande avant que les poinçons travaillent.

### Q7.1

> [!INDICATION]
> D’après DT14, quels trous servent à mettre la tirette en position ? Repérer les deux alésages concernés sur les silhouettes de DR6.

> [!INDICATION]
> Chercher où reprendre les alésages tant que la pièce est bien tenue par la bande. Garder les rives pour le pilotage et les attaches jusqu’au dernier poste.

#### Solution

Les deux trous extérieurs positionnent la tirette. Les deux Ø1,5 et le Ø2,2 assurent des passages de vis.

**Dissocier l’ébauche et la finition des deux alésages Ø1 H8.** On ajoute un poste de finition après le poinçonnage des trous et avant le détourage. La bande avance vers la droite au pas de 12 mm indiqué sur DT18.

$$
\begin{array}{lccccccc}
\text{Poste}&1&2&3&4&5&6&7\quad\rightarrow\\
\hline
\text{Rive haute}&\colorbox{white}{$\textcolor{black}{\bullet}$}&\textcolor{green}{\bullet}&\circ&\textcolor{green}{\bullet}&\circ&\textcolor{green}{\bullet}&\circ\\
\text{Attache haute}&&&&\vert&\vert&\vert&\colorbox{white}{$\textcolor{black}{\blacksquare}$}\\
\text{Trou du haut}&&\colorbox{white}{$\textcolor{black}{\bullet}$}&\colorbox{white}{$\textcolor{black}{\bullet}$}&\circ&\circ&\circ&\circ\\
\text{Trou suivant}&&\colorbox{white}{$\textcolor{black}{\bullet}$}&\circ&\circ&\circ&\circ&\circ\\
\text{Contour gauche}&&&&\colorbox{white}{$\textcolor{black}{\blacksquare}$}&\cdots&\cdots&\cdots\\
\text{Trou central}&&\colorbox{white}{$\textcolor{black}{\bullet}$}&\circ&\circ&\circ&\circ&\circ\\
\text{Contour droit}&&&&&\colorbox{white}{$\textcolor{black}{\blacksquare}$}&\cdots&\cdots\\
\text{Trou suivant}&&\colorbox{white}{$\textcolor{black}{\bullet}$}&\circ&\circ&\circ&\circ&\circ\\
\text{Trou du bas}&&\colorbox{white}{$\textcolor{black}{\bullet}$}&\colorbox{white}{$\textcolor{black}{\bullet}$}&\circ&\circ&\circ&\circ\\
\text{Attache basse}&&&&\vert&\vert&\vert&\colorbox{white}{$\textcolor{black}{\blacksquare}$}\\
\text{Rive basse}&\colorbox{white}{$\textcolor{black}{\bullet}$}&\textcolor{green}{\bullet}&\circ&\textcolor{green}{\bullet}&\circ&\textcolor{green}{\bullet}&\circ\\
\hline
\end{array}
$$

Sur DR6, conserver les deux rives du squelette entre les traits horizontaux extérieurs et les silhouettes. Les points noirs représentent les poinçons de trous, les carrés noirs les poinçons de détourage et de séparation, les points verts les pilotes Ø3, et les cercles vides les trous déjà faits. Reporter les pointillés sur les contours dégagés. Les deux attaches verticales relient chaque crochet aux rives jusqu’au poste 7.

- **Poste 1.** Poinçonner les deux trous Ø3 de pilotage dans les rives.
- **Poste 2.** Engager deux pilotes Ø3. Poinçonner un Ø2,2, deux Ø1,5 et deux avant-trous Ø0,9 aux extrémités.
- **Poste 3.** Finir par rasage les deux Ø1 H8 sur les axes des avant-trous.
- **Poste 4.** Piloter par deux Ø3 et découper le contour gauche avec ses deux encoches.
- **Poste 5.** Découper le contour droit incliné et ses décrochements.
- **Poste 6.** Poste à vide avec deux pilotes Ø3.
- **Poste 7.** Couper les deux attaches, haute et basse, et libérer le crochet.

Les postes 8 à 10 restent libres. Pour l’ébauche proposée, on calcule la reprise radiale à partir du diamètre fini nominal $d_f$ et du diamètre d’ébauche $d_e$.

$$a=\frac{d_f-d_e}{2}$$

$$a=\frac{1{,}000-0{,}900}{2}\ \mathrm{mm}$$

Le rasage enlève **0,050 mm par côté** sur une pièce encore maintenue par la bande. Pour le Ø1 H8, les limites de la pièce sont 1,000 et 1,014 mm. On les contrôle au tampon lisse à deux limites. Le côté « entre » doit passer et le côté « n’entre pas » doit être arrêté.

> [!PIEGE]
> Un poste à vide peut garder une fonction de pilotage. Pour lire le croquis, suivre un seul crochet d’un pas au suivant. Un trou déjà percé y reste visible sans qu’un autre poinçon le découpe.

### Q7.2

> [!INDICATION]
> Distinguer la mise en position latérale du poinçon et son maintien axial. À la remontée, quel effort pourrait le sortir de son logement ?

> [!INDICATION]
> Chercher une pièce transversale qui prenne appui de chaque côté du poinçon et puisse être emprisonnée au montage de la plaque de choc.

#### Solution

Le texte de TD6 et de DR7 mentionne le côté gauche. DT18 et la perspective de DR7 identifient le poinçon dessiné comme celui du contour droit. On complète les vues de ce dernier.

**Retenir le poinçon par une goupille transversale captive sous la plaque de choc.** Sur le profil de DR7, le logement ajusté du porte-poinçons assure le positionnement latéral et l’orientation.

```text
 Coupe A–A, suivant la goupille     Vue depuis la plaque de choc
 ─────── plaque de choc ──────       ┌────────────────────┐
 ┌─────────┬──────┬──────────┐       │         ║          │
 │   ╞═════╪══════╪═════╡    │       │  ┌──────╫───────┐  │
 │         │      │          │       │  └──────╫───────┘  │
 └─────────┤      ├──────────┘       │         ║          │
           │corps │                  └────────────────────┘
```

Percer la tête du poinçon de part en part. Les deux extrémités de la goupille reposent dans une rainure du porte-poinçons ouverte côté plaque de choc. La plaque ferme la rainure et reprend la poussée de coupe. À la remontée, la goupille s’oppose à l’arrachement.

Sur DR7, montrer la goupille en longueur en A–A et sa section circulaire en B–B, sous le plan d’appui de la plaque de choc.

**Montage sans vis de fixation du poinçon.** Introduire le poinçon muni de la goupille par la face supérieure du porte-poinçons. Engager les deux extrémités dans leurs portées et refermer par la plaque de choc. L’effort de coupe passe directement de la tête à la plaque.

> [!METHODE]
> Sur une coupe d’assemblage, tracer mentalement le chemin de l’effort pendant la descente, puis pendant la remontée. Les deux sens peuvent solliciter des surfaces d’appui différentes.

### Q7.3

> [!INDICATION]
> Examiner le profil de bout de DT18 et vérifier s’il varie sur la hauteur. Rechercher un procédé compatible avec un acier d’outillage dur et des angles rentrants de petit rayon.

#### Solution

**Usiner le corps du poinçon par électroérosion à fil** dans un brut conducteur traité. Le profil est constant suivant la hauteur du poinçon. Le fil peut ainsi reproduire les décrochements et les petits rayons du profil sur toute la hauteur.

L’axe du fil reste parallèle aux génératrices du poinçon pendant le parcours du profil de DR8. Une passe d’ébauche suivie de passes de finition permet d’ajuster la forme des arêtes actives.

### Q7.4

> [!INDICATION]
> Superposer la section du poinçon de DR8 au contour qu’il découpe dans la bande. Distinguer les parties qui reproduisent la forme du crochet.

> [!INDICATION]
> Le raccord entre l’entrée et la sortie du fil peut laisser une marque. Choisir un endroit où elle ne sera pas transmise au crochet.

#### Solution

Sur DR8, **amorcer le fil dans la chute au-dessus du dos rectiligne**. Rejoindre le point A sur le dos, suivre tout le contour fléché, puis ressortir dans la chute par la même branche.

```text
                        amorce
                          │ aller ↓  ↑ retour
      ┌────────→──────────A────────────→──────────┐
      ↑                                           ↓
      │          ╭──╲___                          │
      │    ╭─╮   │      ╲______                   │
      │  ╭─╯ ╰───╯             ╲_____←______      │
      └──╯                                  ╰─╮ ╭─┘
                                              ╰─╯
```

La trajectoire du centre du fil est décalée côté chute du rayon du fil augmenté du jeu d’étincelage. La trace de raccordement reste sur le dos non coupant, à l’écart de la pente et des formes qui donnent le profil du crochet.

Dans le sens fléché, le fil longe le dos, descend le flanc droit, contourne les ressauts, remonte la pente, parcourt le raccord arrondi et les marches, puis rejoint A par le flanc gauche.

### Q7.5

> [!INDICATION]
> Relire sur DR8 la valeur de la force à prendre pour cette question. Distinguer la compression présente au montage de la course supplémentaire pendant le travail.

> [!INDICATION]
> Les quatre ressorts subissent la même déformation. Chercher une ligne de DT19 satisfaisant à la fois la longueur libre et la raideur individuelle, puis recalculer l’effort avec la référence choisie.

#### Solution

**Course et longueur à vide.** La tôle a une épaisseur $e$ de 1 mm. La longueur de précontrainte $L_{\mathrm{pc}}$ de 4,5 mm est le raccourcissement déjà imposé au repos. DR8 ajoute la course de travail $C_t$ pour obtenir la flèche totale $f$. Toutes les longueurs de la démarche sont en millimètres.

$$C_t=2e+2$$

$$C_t=4{,}000\ \mathrm{mm}$$

$$f=L_{\mathrm{pc}}+C_t$$

$$f=(4{,}5+4)\ \mathrm{mm}$$

$$f=8{,}500\ \mathrm{mm}$$

$$L=5f$$

$$\boxed{L=42{,}500\ \mathrm{mm}}$$

**Raideur individuelle.** La relation force–flèche d’un ressort linéaire s’écrit $F=Kf$. Le montage en parallèle partage les 2 050 N imposés par TD6 et DR8 entre les quatre ressorts, soit 512,500 N par ressort.

$$K=\frac{F_{\text{dév}}}{4f}$$

$$K=\frac{2\,050}{4\times8{,}5}\ \mathrm{N/mm}$$

$$\boxed{K\simeq60{,}294\ \mathrm{N/mm}}$$

**Choix de catalogue.** La première longueur de DT19 au moins égale à 42,5 mm est 44 mm. Les extraits proposent le même diamètre extérieur de 16 mm et un diamètre intérieur de 8 mm. Les trois familles se départagent par la raideur à cette longueur.

$$F_{\mathrm{disponible}}=4K_{\mathrm{catalogue}}f$$

```text
L = 44 mm   Couleur   K (N/mm)   Effort total à 8,5 mm (N)
───────────────────────────────────────────────────────────
Série 356   Bleu        30                1 020,000
Série 357   Rouge       42,8              1 455,200
Série 358   Jaune       60,9              2 070,600
```

La référence à commander est **358-16-44-60.9**, en quatre exemplaires. On vérifie le montage en conservant la précompression de 4,5 mm. Pour la longueur standard $L_s$ de 44 mm, la longueur montée au repos est de 39,5 mm. En fin de course, on obtient

$$L_c=L_s-f$$

$$L_c=35{,}500\ \mathrm{mm}$$

La compression représente environ 19,318 % de la longueur libre. Elle se situe entre les colonnes A (17 %, 7,5 mm) et B (25 %, 11 mm) de la ligne retenue. La force disponible dépasse de 20,600 N la valeur de calcul.

> [!PIEGE]
> La valeur de Q6.3 est une estimation par pourcentage pour le bilan de presse. Q7.5 fixe sa propre hypothèse de charge. La référence choisie pour cette hypothèse serait insuffisante si l’effort estimé en Q6.3 était exigé des ressorts.

## Bilan

- **Comparer des quantités de même nature.** Convertir les heures, cycles et moulées en coût par carter. Le moule complet est amorti à partir de 3 883 pièces. Sur la bande, comparer les aires par crochet conduit à la disposition verticale, avec 42,894 % de pertes.
- **Associer une surface à sa fonction.** La contraction sur le noyau explique la position du carter à l’ouverture. L’appui annulaire des tubes permet de le dégager autour des broches. Pour un trou poinçonné, la cote est portée par le poinçon et le jeu diamétral se répartit sur les deux flancs.
- **Vérifier le choix dans les conditions de la question.** La presse de 60 kN couvre l’effort de 44,533 kN. Les ressorts jaunes de 44 mm couvrent la force particulière de 2 050 N pour la flèche totale de 8,5 mm.

Pour s’entraîner, refaire la coupe DR5 en traçant séparément les éléments immobiles et mobiles pendant l’éjection, puis suivre sur DR6 les deux futurs Ø1 H8 depuis la bande pleine jusqu’au contrôle de finition.
