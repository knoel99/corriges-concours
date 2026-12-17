# BTS CIM — E51 · Session 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a357bdd15375d346aea8ebf197f7ed7dfd4d2aeb#diff-d1e790fda4d738c0a436f100b4c6601438467789ebd2f2edae64b78cae42d946) |

## Présentation du sujet

Le **moulin à poivre électrique** transmet le mouvement du moteur au concasseur par quatre étages de réduction. À chaque étage, trois pignons satellites tournent sur des axes dont la base peut casser. Soutenir chaque axe métallique à ses deux extrémités réduit cette fragilité, mais impose de nouvelles opérations d’assemblage et un moule plus complexe. Le sujet suit ce choix depuis le calcul du coût jusqu’à la conception des outillages. La dernière activité traite une autre évolution du moulin, celle de la bride qui doit laisser passer le broyeur.

L’épreuve E51 de pré-industrialisation dure **4 h**, coefficient 2. Après les **15 minutes de lecture** conseillées, le dossier propose la répartition suivante pour les 21 questions.

```text
Activité                           Support       Temps  Points
1  Rentabilité                     Copie        30 min     6
2  Surmoulage du pignon            DR1          30 min     4
3  Choix du matériau               DR2          15 min     4
4  Bague de liaison                DR3 et DR4   50 min     6
5  Moule du porte-satellites       DR5 à DR8    50 min    12
6  Bride et presse                Copie et DR9  50 min     8
```

Les calculs de coûts et de résistance en Q1.1 à Q1.3 et Q3.1 se traitent directement. La difficulté principale consiste à passer d’une pièce en trois dimensions à plusieurs vues cohérentes. Pour l’activité 5, garder côte à côte les coupes du DT15 et les documents réponses (DR). Les croquis ci-dessous sont hors échelle. Les cotes données sont réelles, en millimètres.

## Activité 1 — Valider économiquement une amélioration

**Rappel de cours.** Un coût fixe est engagé au lancement du projet. Un coût variable se répète avec chaque unité produite. On note $I$ le coût fixe et $c$ le coût mensuel. À cadence régulière, le coût cumulé après $x$ mois s’écrit $C(x)=I+cx$. Les seules dépenses utiles à la comparaison sont celles qui changent entre les deux solutions.

### Q1.1

> [!INDICATION]
> Dans le DT5, repérer la période de production et la proportion des moulins retournés. Commencer par compter les retours.

#### Solution

Le modèle du sujet valorise chaque non-conformité au prix de vente du moulin. Si $N$ est la série annuelle, $t$ le taux de retour et $p$ ce prix, on perd chaque année

$$
C_{\mathrm{annuel}}=Ntp.
$$

La fraction correspondant à 2 % est 0,02. Sur les 15 000 moulins, cela représente 300 retours. À 80 € l’unité, ils coûtent 24 000 € par an. On répartit cette somme sur les douze mois.

$$
C_{\mathrm{NC}}=\frac{24\,000}{12}\ \text{euros/mois}
$$

$$
\boxed{C_{\mathrm{NC}}=2\,000\ \text{euros/mois}}
$$

> [!METHODE]
> Un contrôle rapide consiste à repartir du nombre moyen de retours par mois. Ici, 25 retours valorisés à 80 € redonnent le même montant.

### Q1.2

> [!INDICATION]
> Suivre les figures 5 et 7 du DT5. Compter les axes d’un étage, puis les étages d’un moulin.

> [!INDICATION]
> Identifier les moulins qui reçoivent ces axes dans la nouvelle fabrication. Lire ce que comprend le coût unitaire indiqué.

#### Solution

Chaque satellite tourne sur un axe métallique unique, supporté aux deux bouts. Il faut trois axes par étage et quatre étages par moulin. Les 12 axes coûtent ensemble $12\times0{,}02$ €, soit 0,24 € par moulin, assemblage compris.

Pour $n$ axes par moulin et un coût unitaire $c$, le coût mensuel est

$$
C_{\mathrm{ass}}=\frac{Nnc}{12}.
$$

$$
C_{\mathrm{ass}}=\frac{15\,000\times12\times0{,}02}{12}\ \text{euros/mois}
$$

On dépense donc 3 600 € par an, soit **300 € par mois**.

> [!PIEGE]
> Toute la production reçoit les nouveaux axes. Réutiliser le taux de retour de la Q1.1 reviendrait à ne les assembler que sur les moulins défectueux.

### Q1.3

> [!INDICATION]
> Dans les dépenses du DT5, isoler les achats ou transformations à financer une seule fois, avant de produire la série.

#### Solution

Le nouveau porte-satellites exige des tiroirs que l’ancien moule ne peut pas recevoir. Pour les satellites, seul le diamètre d’alésage change, ce qui permet de modifier le moule existant. Un poste assure la pose des axes métalliques.

- Le nouveau moule du porte-satellites coûte **25 000 €**.
- La modification du moule des satellites coûte **500 €**.
- Le poste d’assemblage coûte **10 000 €**.

$$
I=I_{\text{moule}}+I_{\mathrm{satellites}}+I_{\mathrm{poste}}
$$

$$
\boxed{I=35\,500\ \text{euros}}
$$

Les anciens outillages sont déjà amortis. Le coût de pose par axe est compté en Q1.2.

### Q1.4

> [!INDICATION]
> Au mois zéro, quel coût a déjà été engagé pour chaque version ? Écrire ensuite la dépense qui s’ajoute chaque mois.

> [!INDICATION]
> Chercher quand les deux dépenses cumulées deviennent égales, puis vérifier les deux échéances mensuelles qui entourent le résultat.

#### Solution

On suppose que les nouveaux axes suppriment les retours étudiés. Pendant $x$ mois, l’ancienne version accumule les pertes de non-conformité. La nouvelle supporte l’investissement initial et les frais d’assemblage. Les coûts sont en euros.

$$
C_{\mathrm{actuel}}(x)=2\,000x
$$

$$
C_{\text{amélioré}}(x)=35\,500+300x
$$

Au point d’intersection des deux droites, on a

$$
2\,000x_*=35\,500+300x_*.
$$

Le gain mensuel disponible pour récupérer la dépense initiale est de 1 700 €. On en déduit

$$
x_*=\frac{35\,500}{2\,000-300}
$$

$$
x_*\simeq20{,}88\ \text{mois}.
$$

```text
Échéance    Coût actuel    Coût après modification     Économie
20 mois        40 000 €                  41 500 €     −1 500 €
21 mois        42 000 €                  41 800 €       +200 €
```

**Le premier mois entier qui couvre l’investissement est le 21e.**

> [!METHODE]
> Pour une résolution graphique, graduer l’axe horizontal de 0 à 36 mois et l’axe vertical de 0 à 75 000 €. Placer les points à zéro et à 24 mois pour chacune des droites. La lecture de l’abscisse du croisement donne le même délai.

### Q1.5

> [!INDICATION]
> Ramener le délai maximal de la direction et le délai calculé à la même unité. Comparer aussi les deux dépenses à l’échéance limite.

#### Solution

Deux ans représentent 24 mois. Le délai de 21 mois laisse donc trois mois entiers avant l’échéance. À 24 mois, l’ancienne solution coûte 48 000 € et la nouvelle 42 700 €. La différence s’écrit

$$
G_{24}=24(C_{\mathrm{NC}}-C_{\mathrm{ass}})-I.
$$

$$
\boxed{G_{24}=5\,300\ \text{euros}}
$$

**L’entreprise peut accepter le projet** sous l’hypothèse de suppression des retours étudiés.

> [!METHODE]
> L’économie à l’échéance permet de tester l’hypothèse de départ. Si des retours subsistent, leur coût cumulé sur les deux ans doit rester au plus égal à cette économie pour conserver le délai exigé.

## Activité 2 — Adapter une pièce à un procédé de fabrication

Le troisième étage garde son porte-satellites en plastique. La contrainte sur les dents du pignon planétaire impose un insert métallique. Il faut concevoir la partie de l’insert que la matière va entourer.

### Q2.1

> [!INDICATION]
> Sur le DT7, délimiter d’abord la seule zone modifiable. Imaginer ensuite qu’on essaie d’extraire le pignon suivant son axe puis de le faire tourner dans le plastique.

> [!INDICATION]
> Chercher une surface d’appui capable de s’opposer à chacun de ces mouvements. L’une se verra particulièrement bien en coupe, l’autre en regardant le pied du pignon.

#### Solution

**Rappel de cours.** Lors du surmoulage, la matière injectée épouse le relief d’un insert déjà placé dans le moule. Après solidification, un emboîtement peut reprendre les efforts par contact, même si l’adhérence des deux matériaux est faible.

Sur le DR1 à l’échelle 6, le pignon en inox 304 fritté et le porte-satellites ont le même axe. La partie dentée, de 9 dents au module 0,6, dépasse de la pièce injectée. Le trou axial reste borgne et libre. Le pied A s’inscrit dans le diamètre $7\pm0{,}2$ mm, sur une hauteur $2{,}5\pm0{,}1$ mm. La hauteur totale reste $5{,}7^{+0{,}2}_{0}$ mm.

```text
Coupe A–A du surmoulage                     Coupe A–A du pignon seul

             MMMMM    MMMMM                       MMMMM    MMMMM
             MMMMM    MMMMM                       MMMMM    MMMMM
             MMMMMMMMMMMMMM                       MMMMMMMMMMMMMM
          PPPMMMMMMMMMMMMMMPPP                    MMMMMMMMMMMMMM ← épaulement
PPPPPPPPPPPPPPPMMMMMMMMMMPPPPPPPPPPPPPPP            MMMMMMMMMM   ← gorge
PPPPPPPPPPPPPPMMMMMMMMMMMMPPPPPPPPPPPPPP           MMMMMMMMMMMM  ← talon
PPP·········PP············PP·········PPP
PPP·········PP············PP·········PPP
PPPPPPPPPPPPPP············PPPPPPPPPPPPPP

M = inox    P = plastique    · = évidement

Vue de dessous du talon

         ╭───────╮
      ╭──╯       ╰──╮
      │      +      │
      │             │
      ╰──╮       ╭──╯
         ╰───────╯
      ↑             ↑
   méplat        méplat
```

1. **Coupe du pignon seul.** Réduire localement la section du pied pour former une gorge périphérique. Conserver un talon sous la gorge et un épaulement au-dessus. Les deux flancs de la gorge s’opposent à l’arrachement et à l’enfoncement.
2. **Vue de dessous.** Tronquer le contour circulaire du talon le long de deux cordes parallèles situées de part et d’autre du centre. Ces deux segments du contour représentent les méplats opposés. Sous l’effet du couple, le plastique exerce un effort sur ces faces et empêche la rotation.
3. **Coupe d’ensemble.** Prolonger la matière du porte-satellites jusque dans la gorge et contre les méplats. Hachurer en sens différents le métal et le plastique, en conservant les évidements et les logements de satellites du DR1.

**La gorge assure la retenue axiale et les deux méplats transmettent le couple.**

> [!PIEGE]
> Une gorge de révolution seule conserve la même géométrie quand on tourne le pignon autour de son axe. Les méplats doivent donc être en contact avec le plastique une fois la pièce injectée.

## Activité 3 — Choisir un matériau pour satisfaire à l’association produit-matériau-procédé

Le corps du réducteur comporte la denture intérieure qui reçoit les efforts des satellites. Il sera injecté. Le premier diagramme du DT10 porte sur les propriétés mécaniques, le second sur le prix et l’empreinte carbone.

### Q3.1

> [!INDICATION]
> Isoler la limite élastique dans la relation du DT9. Utiliser la contrainte de calcul que le DT8 demande de retenir.

#### Solution

**Rappel de cours.** Le facteur de sécurité est le rapport entre la limite élastique du matériau et la contrainte maximale calculée dans la pièce. Ces deux contraintes s’expriment dans la même unité. Le facteur est sans dimension.

Le calcul de von Mises au pied de dent donne 64,09 MPa. Le dossier retient 64 MPa. En isolant la limite élastique, on obtient

$$
\sigma_e=s\,\sigma_{\max}.
$$

Le produit croît avec $s$ puisque la contrainte est positive. On calcule donc ses deux bornes avec les facteurs 2 et 3.

$$
\sigma_{e,\min}=2\times64\ \text{MPa}
$$

$$
\sigma_{e,\max}=3\times64\ \text{MPa}
$$

**Le DR2 doit porter un intervalle de 128 à 192 MPa, bornes comprises.**

> [!PIEGE]
> La valeur de 64 MPa caractérise la sollicitation subie par la dent. On applique le facteur de sécurité une seule fois pour obtenir la propriété recherchée dans la base de matériaux.

### Q3.2

> [!INDICATION]
> Repérer la grandeur de la Q3.1 sur l’un des axes du premier graphique. Tracer la bande de sélection avant de lire les noms et les taux de renfort.

#### Solution

La limite élastique, indiquée par *Yield strength*, se lit en abscisse. On place les deux verticales à 128 et 192 MPa. On relève les domaines qui rencontrent la bande délimitée. La grandeur portée en ordonnée servira à la question suivante.

- **TPU** avec 30 % de fibres de verre longues.
- **PA66** avec 30 à 33 % de fibres de verre.
- **PARA** avec 30 % de fibres de verre.

Les autres domaines, dont ceux du PA66 sans renfort et du PA66 ignifugé à 20–25 % de fibres de verre, restent à gauche de la borne basse.

> [!METHODE]
> Un même polymère peut apparaître plusieurs fois sur une carte de matériaux. Reporter son taux de charge et la nature des fibres permet de retrouver la bonne zone sur le second graphique.

### Q3.3

> [!INDICATION]
> Ajouter au premier diagramme la limite en fatigue du DT9. Sur le second, écarter les domaines incompatibles avec le plafond carbone puis classer les candidats selon leur prix.

> [!INDICATION]
> Si une droite de seuil traverse un domaine, déterminer quelle partie de ce domaine reste acceptable. Distinguer le choix de la famille de celui d’une nuance précise.

#### Solution

**Rappel de cours.** Une limite élastique décrit la résistance à une sollicitation statique. En fatigue, on examine la contrainte supportable pendant un nombre de cycles fixé. Ici, la dent est chargée à répétition et le DT10 donne la résistance à $10^7$ cycles.

Le DT9 impose une tenue en fatigue strictement supérieure à 70 MPa, une empreinte inférieure à 6 kg de CO₂ par kg et le prix le plus faible compatible avec ces contraintes.

- Pour le **PA66 à 30–33 % de fibres de verre**, le domaine de fatigue reste sous 70 MPa. Son prix, d’environ 3,74 à 4,07 €/kg, est inférieur à celui du TPU. Son empreinte, proche de 7 kg de CO₂ par kg, dépasse le plafond.
- Le **PARA à 30 % de fibres de verre** arrive au voisinage de 70 MPa. Le tracé ne garantit pas le franchissement du seuil. Son domaine de prix se situe entièrement à droite de celui du TPU et son empreinte chevauche le plafond.
- Pour le **TPU à 30 % de fibres de verre longues**, le haut du domaine de fatigue dépasse le seuil. Le TPU est moins cher que le PARA et même la valeur haute de son empreinte reste admissible.

On peut renseigner les quatre critères du DR2 pour le TPU.

1. **Limite élastique.** L’intervalle imposé va de 128 à 192 MPa. Le domaine du TPU se lit approximativement de 128 à 140 MPa.
2. **Résistance en fatigue à $10^7$ cycles.** Elle s’étend d’environ 58 à 76 MPa.
3. **Prix.** Il varie d’environ 4,28 à 4,58 €/kg.
4. **Empreinte carbone.** Elle varie d’environ 4,3 à 4,6 kg de CO₂ par kg de matière.

**On propose un TPU renforcé de 30 % de fibres de verre longues.** Sur le premier diagramme, la partie du domaine qui respecte les deux critères mécaniques contient par exemple le point lu à environ **135 MPa en limite élastique et 74 MPa en fatigue**. La fiche de la nuance retenue doit confirmer simultanément les deux propriétés. Aucune des trois familles ne satisfait ce dernier critère sur toute sa plage.

> [!PIEGE]
> La borne haute d’une zone indique une propriété atteignable dans cette famille. Elle ne constitue pas une valeur minimale garantie pour la matière qui sera livrée.

## Activité 4 — Concevoir une pièce de liaison

La bague injectée doit réunir le moteur et le réducteur en une liaison complète, rigide et démontable. Le DR3 fixe sa place dans le mécanisme. Le DR4 montre la pièce isolée, ce qui oblige à distinguer les trous de la bague de ceux des pièces voisines.

### Q4.1

> [!INDICATION]
> Sur les DT12 et DT13, rechercher un cylindre de centrage et une face d’appui sur chacun des deux organes à réunir. Repérer ensuite les surfaces qui tournent.

> [!INDICATION]
> Pour le jeu axial, choisir la face plane du moteur comme origine. Placer par rapport à elle l’extrémité de la saillie fixe et la face la plus proche du pignon.

#### Solution

**Rappel de cours.** La mise en position détermine la place d’une pièce dans l’assemblage. Un appui plan fixe sa position axiale et empêche deux basculements. Un centrage court fixe les deux translations dans le plan. Le serrage maintient les surfaces en contact et immobilise l’ensemble.

**Coupe d’ensemble du DR3, détail A, échelle 6.** Le croquis situe les deux portées autour du même axe et laisse les passages des vis vides.

```text
                             Arbre
                               │
       MMMMMMMMMMMMMMMMMMMMMMMM│MMMMMMMMMMMMMMMMMMMMMMMM
       ───────────────────┐mmmm│mmmm┌───────────────────
     C│BBBBBBBBBBBBBBBBBBB│mmmm│mmmm│BBBBBBB   BBBBBBBB│C
2 →  ·┆·············BBBBB│mmmm│mmmm│BBBBBBB   BBBBBBBB│C
     C│BBBBBBBBBBBBBBBBB┌─┘    │    └─┐BBBBB       BBBB│C
     C│BBBBBBBBBBBBBBBBB│   ↕J │      │BBBBB       BBBB│C
     C└─────────────────┘  PPPP│PPPP  └────────────────┘C
                           PPPP│PPPP          ↑ 5
                           PPPP│PPPP

M moteur   m bossage   B bague   C corps   P pignon
```

- **Centrage sur le moteur.** L’alésage Ø6 H10 de la bague entoure le bossage Ø6 h8 du moteur. La face supérieure de la bague porte sur le flasque moteur.
- **Fixation au moteur.** Deux passages axiaux avec logements de têtes laissent passer les vis M2,5 × 4 qui s’engagent dans les taraudages du moteur.
- **Centrage du corps du réducteur.** La portée extérieure Ø21 h10 de la bague pénètre dans l’alésage Ø21 H10 du corps. La face annulaire de la bague porte sur l’épaulement au fond du logement.
- **Fixation du corps.** Trois avant-trous radiaux sont alignés sur les trous du corps. Ils reçoivent les vis autotaraudeuses Ø1,6 × 6 à 120°.

Les axes des deux portées cylindriques de la bague coïncident. On inscrit **Ø6 H10/h8** et **Ø21 H10/h10**. Dans ces ajustements, l’alésage H est au minimum à la cote nominale et le diamètre extérieur h est au maximum à cette même cote. Le jeu diamétral ne peut donc pas être négatif, mais peut s’annuler.

**Passage radial du pignon.** Le diamètre extérieur du pignon moteur est de $7\pm0{,}02$ mm. On élargit l’ouverture du côté réducteur pour qu’elle enveloppe la denture en mouvement. En appelant $\varepsilon_{\max}$ le décentrage maximal entre les deux axes, le jeu radial minimal vaut

$$
j_{r,\min}=\frac{D_{\min}-d_{\max}}{2}-\varepsilon_{\max}.
$$

Pour un jeu strictement positif, le diamètre de dégagement doit donc satisfaire

$$
D_{\min}>7{,}02\ \text{mm}+2\varepsilon_{\max}.
$$

**Jeu axial.** On oriente l’axe du moteur vers le réducteur. Le DT14 place la face éloignée du pignon à $a=7{,}3\pm0{,}2$ mm du plan moteur. Sa longueur est $b=5\pm0{,}05$ mm. Le DT12 donne une saillie du bossage $h=1{,}8\pm0{,}2$ mm. La face proche du pignon se situe à la distance $a-b$. Il reste donc

$$
J=a-b-h.
$$

- **Jeu nominal.** Le calcul $7{,}3-5-1{,}8$ donne **0,50 mm**.
- **Jeu minimal.** La distance $a$ est minimale, les deux longueurs retranchées maximales. Le calcul $7{,}1-5{,}05-2{,}0$ donne **0,05 mm**.
- **Jeu maximal.** En prenant les limites opposées, $7{,}5-4{,}95-1{,}6$ donne **0,95 mm**.

**Le pignon reste séparé du bossage, même au jeu minimal de 0,05 mm.** La face proche du pignon peut se trouver à 2,05 mm seulement du plan moteur. L’élargissement du passage dans la bague doit commencer en amont de cette position.

> [!METHODE]
> Vérifier l’ordre d’assemblage sur la coupe. Le pignon de diamètre 7 mm ne traverse pas le centrage de diamètre 6 mm. On visse la bague sur le moteur, on monte le pignon sur l’arbre, puis on emboîte et on fixe le corps du réducteur.

### Q4.2

> [!INDICATION]
> Suivre le trajet de chaque vis du DR4 depuis sa tête jusqu’à la pièce où elle prend son filet. Sur quelles faces de la bague les trous débouchent-ils ?

> [!INDICATION]
> Pour la coupe brisée, suivre d’abord le demi-plan qui passe par 2, puis celui qui passe par 5. Sur les deux vues circulaires, reporter les perçages avant de dessiner les évidements.

#### Solution

**Coupe B-B à l’échelle 4, sans cotation.** On retire le moteur, l’arbre, le pignon et le corps. Le profil creux au centre correspond au passage étagé. À gauche le trou 2 s’arrête avant d’atteindre le moyeu. À droite le trou 5 traverse la bague et s’élargit au débouché inférieur.

```text
                    Face moteur                Axe 5
    ┌──────────────────┐   ┆   ┌──────────┐    ┆    ┌──────┐
    │//////////////////│   ┆   │//////////│    ┆    │//////│
    ├───────────┐//////│   ┆   │//////////│    ┆    │//////│
2 →             │////┌─┘   ┆   └─┐/////┌──┘    ┆    └──┐///│
    ├───────────┘////│     ┆     │/////│       ┆       │///│
    └────────────────┘     ┆     └─────┘       ┆       └───┘
                  Face réducteur             Lamage
```

On rabat le second demi-plan de coupe autour de l’axe central. Le trou 5 apparaît ainsi en vraie grandeur dans la coupe. Seule la matière traversée par les deux plans est hachurée.

**Vues circulaires.** Sur la feuille du DR4, la vue de dessous est placée au-dessus de la coupe. Les repères horaires situent les éléments à reporter sur chaque face.

```text
Dessous (face réducteur)
                      ───────────────
                 ╱╱────             ────╲╲ 1
              ╱╱╱╱        ·······        ╲··╲
           ╱╱╱╱     ······       ··      ·· ╲╲╲╲
         ╱╱╱    ····             ·      ··     ╲╲╲
        ╱╱       ··              ·     ·         ╲╲
      ╱╱          ··            ·    ··     ···    ╲╲
     ╱╱  ╱╱╱────╲╲ ··  ··········   ··    ··· ··    ╲╲
    ╱╱  │╱ ╱╱──╲╲╲╲  ···           ··   ···     ··   ╲╲
   ││   │  │ 4  │  │     ╱──────── ·   ··        ··   ╲│
   │    ╲  ╲╲  ╱│ ││  ╱╱╱╱╱──────╲╲╲╲   ··        ·    │
  ││    ╲╲╲ ──╱╱ ╱╱  ╱╱╱╱╱╱     ╲╲╲╲╲╲   ··       ··   ││
  │       ╲────╱╱╱  │╱╱╱           ╲╲╲╲   ··       ·    │
  │                 │ │             │ │    ·       ·    │
2 ················  ││       +       ││    ·····   ·    │
  │                 │ │             │ │         ····    │
  │           ···   ╲╲╲╲           ╱╱╱│  ╱╱╱────╲       │
  ││    ······· ··   ╲╲╲╲╲╲     ╱╱╱╱╱╱  ╱╱ ╱╱── ╲╲╲    ││
   │    ·        ··   ╲╲╲╲──────╱╱╱╱╱  ││ │╱  ╲╲  ╲    │
   │╲   ··        ···    ────────╱ ·   │  ╲  5 │  │   ││
    ╲╲   ··         ····           ··   ╲╲╲╲──╱╱ ╱│  ╱╱
     ╲╲    ··          ··········   ··   ╲╲────╱╱╱  ╱╱
      ╲╲    ···                 ·    ··            ╱╱
        ╲╲    ···               ··     ·         ╱╱
         ╲╲╲    ····             ·      ··     ╱╱╱
           ╲╲╲╲     ······       ·       ·· ╱╱╱╱
              ╲╲╲╲        ·······        ╱··╱
                 ╲╲────             ────╱╱ 3
                      ───────────────

Dessus (face moteur)
                      ───────────────
                 ╱╱────             ────╲╲ 3
              ╱╱╱╱        ───────        ╲··╲
           ╱╱╱╱     ╱─────       │       ·· ╲╲╲╲
         ╱╱╱    ╱╱╱╱             │      ··     ╲╲╲
        ╱╱    ╱╱╱               ││     ·         ╲╲
      ╱╱    ╱╱╱                 │    ··            ╲╲
     ╱╱    ╱╱          ╱╱───────│   ··              ╲╲
    ╱╱   ╱╱         ╱╱╱╱           ··     ╱╱╱──╲     ╲╲
   ││   ╱╱        ╱╱╱              ·      │  5 │      ╲│
   │    ─        ╱╱       ╱──────         ╲╲  ╱│       │
  ││    ─────── │╱     ╱╱╱╱     ╲╲╲╲       ╲──╱        ││
  │           ───     ╱╱           ╲╲                   │
  │                   │             │           ────    │
2 ················   │       +       │     ─────   │    │
  │                   │             │      │       │    │
  │                   ╲╲           ╱╱     ││       │    │
  ││        ╱──╲       ╲╲╲╲     ╱╱╱╱     ╱│       ││   ││
   │       │╱  ╲╲         ──────╱       ╱╱        │    │
   │╲      ╲ 4  │                  ·   ╲╲        ╱╱   ││
    ╲╲     ╲──╱╱╱    ╱╲╲           ··   ╲╲╲     ╱╱   ╱╱
     ╲╲            ╱╱  ╲────────│   ··    ╲╲╲ ╱╱    ╱╱
      ╲╲          ╱╱            │    ··     ╲╲╱    ╱╱
        ╲╲       ╱╱              │     ·         ╱╱
         ╲╲╲    ╱╱╲╲             │      ··     ╱╱╱
           ╲╲╲╲     ╲─────       ││      ·· ╱╱╱╱
              ╲╲╲╲        ───────        ╱··╱
                 ╲╲────             ────╱╱ 1
                      ───────────────
```

| À reporter sur le contour circulaire | Dessous, face réducteur | Dessus, face moteur |
| --- | --- | --- |
| Directions des avant-trous 1, 2 et 3 | 1 h, 9 h, 5 h | 5 h, 9 h, 1 h |
| Centres des passages 4 et 5 | 10 h et 4 h. Deux cercles par passage pour le trou et le lamage. | 8 h et 2 h. Un cercle par passage. |
| Alésage étagé | Deux cercles concentriques | Un cercle visible |
| Poches en secteurs de couronne | En haut, à droite et en bas à gauche. Contours en traits interrompus. | En haut à gauche, à droite et en bas. Contours en traits continus. |

- **Repères 1 à 3.** Les trois avant-trous rayonnent à 120° dans l’épaisseur de la bague. Leur entrée est sur le chant. Ils reçoivent les vis Ø1,6 × 6 qui traversent d’abord les passages du corps. Les contours cachés des avant-trous sont en traits interrompus.
- **Repères 4 et 5.** Les deux axes sont diamétralement opposés à l’entraxe de 14 mm du moteur. Les vis M2,5 × 4 passent librement à travers la bague. Le lamage côté réducteur contient toute la tête. Une fraisure conviendrait avec une tête conique adaptée.
- **Évidements.** Tracer sur la face moteur trois poches en secteurs de couronne entre les zones de fixation. Elles laissent subsister une paroi de fond, le moyeu de centrage, la couronne extérieure et les renforts autour des trous. Sur l’autre face, leurs bords sont cachés.

Cette géométrie réunit **trois avant-trous radiaux et deux passages axiaux à tête noyée** en conservant des épaisseurs de matière régulières.

> [!METHODE]
> En injection, une accumulation de matière refroidit plus lentement et peut créer une retassure. Pour placer une poche, suivre d’abord les parois à conserver autour des trous et des centrages, puis évider le volume restant avec des raccordements arrondis et des dépouilles.

## Activité 5 — Proposer une solution constructive d’un moule d’injection

Le DT15 donne le dessin du porte-satellites avec pignon moulé en nylon 6/6. Pour cette activité, la denture fait partie de la pièce injectée. Le pignon rapporté de la Q2.1 correspond à l’adaptation particulière du troisième étage.

**Rappel de cours.** À l’ouverture d’un moule à deux empreintes, les parties fixe et mobile se séparent suivant une direction principale. Si de l’acier reste prisonnier derrière une paroi de la pièce, cette paroi est en contre-dépouille pour la direction considérée. Un tiroir donne à l’acier concerné une direction de retrait supplémentaire.

### Q5.1

> [!INDICATION]
> Orienter la pièce comme sur la coupe A-A du DR5. Imaginer que tout l’acier entre les deux flasques soit solidaire de la moitié supérieure du moule. Repérer ce qui s’oppose à son départ.

> [!INDICATION]
> Sur la coupe B-B, suivre le contour d’un logement et regarder quelle petite cavité voisine peut se dégager par le même mouvement.

#### Solution

Les deux flasques sont perpendiculaires à l’axe du pignon. L’acier situé entre eux buterait contre l’un ou l’autre lors d’un retrait axial. La coupe B-B montre comment le retirer latéralement en trois mouvements, décalés de 120°. Un tiroir possède deux parties actives séparées par le passage d’un pont de matière.

**Repérage du coloriage.** Lire la coupe B-B comme le cadran d’une horloge. Le grand évidement de chaque groupe se repère au trou d’axe visible sur le flasque.

```text
Tiroir   Logement de satellite en B-B   Encoche associée
Jaune    À gauche, vers 9 h             En haut à gauche, 11 h
Orange   En haut à droite, vers 1 h     À droite, 3 h
Rouge    En bas à droite, vers 5 h      En bas à gauche, 7 h
```

Il faut colorier les faces en regard des flasques dans ces zones, les flancs des ponts et les fonds des petites encoches. En A-A, le logement de gauche est jaune. La petite paroi visible au milieu de la fenêtre et l’encoche de droite sont orange. Sur la vue de face du DR5, les trois ouvertures visibles sont, de gauche à droite, rouge, orange et orange. Les deux dernières relèvent donc du même tiroir.

**Trois couleurs suffisent** pour les six évidements latéraux. Les sections hachurées des ponts, les faces externes, la denture et les alésages d’axes restent en dehors du coloriage.

> [!PIEGE]
> Deux ouvertures voisines peuvent être obtenues par un seul bloc d’acier usiné en fourche. Compter les ouvertures conduit ici à surévaluer le nombre de mouvements nécessaires.

### Q5.2

> [!INDICATION]
> Choisir le groupe de gauche et dessiner le volume d’acier complémentaire de la pièce en A-A et B-B. Garder le même profil pour la seconde position.

> [!INDICATION]
> Déplacer ce volume jusqu’à ce que le bord extérieur du flasque puisse passer axialement. Repérer les directions de mesure avant de tenir compte de l’échelle.

#### Solution

On prend le tiroir du groupe jaune. Les flasques et le noyau occupent les mêmes positions en A-A et B-B quand on passe du moule fermé au moule ouvert. La hauteur et la largeur concernent l’enveloppe de la partie à usiner. La course concerne le déplacement de cette partie.

```text
A–A fermé
                      PP│PP
                      PP│PP
         TTTTTTTFFFFFFFFNFFFFFFFFFFF
         TTTTTTTTTTTTTTTN
         TTTTTTTFFFFFFFFNFFFFFFFFFFF

A–A ouvert
                      PP│PP
                      PP│PP
 TTTTTTT        FFFFFFFFNFFFFFFFFFFF    ↑
 TTTTTTTTTTTTTTT        N               H
 TTTTTTT        FFFFFFFFNFFFFFFFFFFF    ↓

B–B fermé
         TTTTTTTTTTTTTTT──────╮
         TTTTTTTTTTTTTTT      ╰─╮
         TTTTTTTTTT     ╭────╮   ╲
         TTTTTTTTTTTTTT╭╯ N  ╰╮  │
         TTTTTTTTTTTTTT│  N   │  │
         TTTTTTTTTTTTTT╰╮ N  ╭╯  │
         TTTTTTTTTTTTTTT╰────╯   ╱
         TTTTTTTTTTTTT        ╭─╯
                   ╰──────────╯

B–B ouvert
 TTTTTTTTTTTTTTT   ╭──────────╮         ↑
 TTTTTTTTTTTTTTT ╭─╯          ╰─╮
 TTTTTTTTTT     ╱       ╭────╮   ╲
 TTTTTTTTTTTTTT │      ╭╯ N  ╰╮  │
 TTTTTTTTTTTTTT │      │  N   │  │      L
 TTTTTTTTTTTTTT │      ╰╮ N  ╭╯  │
 TTTTTTTTTTTTTTT╲       ╰────╯   ╱
 TTTTTTTTTTTTT   ╰─╮          ╭─╯       ↓
                   ╰──────────╯
              ╎       ╎
              ←── C ──→

T tiroir   F flasque   P pignon   N noyau
B–B montre le contour projeté des flasques.
Les pointillés repèrent les deux positions du nez.
```

1. **Position fermée.** En A-A, le corps du tiroir couvre la hauteur des deux flasques et son nez aminci passe dans l’espace qui les sépare. En B-B, son grand lobe épouse le logement du satellite et se termine par un arc concave contre le noyau. Une seconde saillie forme l’encoche voisine. Le décrochement entre les deux libère le pont de plastique.
2. **Position ouverte.** Recopier le profil par translation vers la gauche dans les deux vues. À la limite du dégagement, toute la partie active se trouve hors du volume balayé par la pièce lors de l’éjection.
3. **Mesures.** À l’échelle 2 du DR6, la longueur réelle est la moitié de la longueur du tracé. Si le document a été redimensionné, la cote témoin de 10,35 mm permet de retrouver le rapport entre longueur réelle et longueur mesurée.

On porte les cotes en position ouverte.

- **Largeur $L$ de 12,65 mm** en B-B, sur l’ensemble des deux saillies, perpendiculairement au retrait.
- **Hauteur $H$ de 5,6 mm** en A-A, sur toute la hauteur du tiroir parallèlement à l’axe du pignon.
- **Course minimale $C_{\min}$ de 5 mm** en B-B, entre les deux positions d’un même point du nez.

> [!METHODE]
> Dans le vocabulaire du DT17, le tiroir est « sorti » de son unité quand le moule est fermé. Il rentre dans l’unité au moment où il sort de la pièce. Une flèche de retrait sur le DR6 rend les deux positions explicites.

### Q5.3

> [!INDICATION]
> Construire la course à exiger de l’unité en ajoutant la réserve imposée. Comparer ensuite chaque ligne du DT17 aux trois dimensions du DR6.

#### Solution

Le nez doit pouvoir être usiné dans la section disponible. Il faut donc une largeur au moins égale à 12,65 mm et une hauteur au moins égale à 5,6 mm. À la course géométrique s’ajoute une marge $m$ de 0,5 mm.

$$
C_{\mathrm{requise}}=C_{\min}+m
$$

$$
\boxed{C_{\mathrm{requise}}=5{,}5\ \text{mm}}
$$

```text
Unité du DT17       Section (mm)   Course    Marge sur 5 mm
E3310/12/8x6            8 × 6      4,2 mm       −0,8 mm
E3310/12/12x10         12 × 10     4,2 mm       −0,8 mm
E3310/15/15x12         15 × 12     5,2 mm       +0,2 mm
E3310/18/18x14         18 × 14     6,2 mm       +1,2 mm
```

Les deux premières unités sont trop étroites et leur course est insuffisante. La troisième accepte l’usinage du nez, mais ne laisse que 0,2 mm de marge. **Seule la référence E3310/18/18x14 convient.**

Chaque tiroir retenu offre 1,2 mm au-delà du dégagement géométrique, soit encore 0,7 mm après prise en compte de la marge exigée.

### Q5.4

> [!INDICATION]
> La première colonne du DR7 montre une broche qui traverse le tiroir. Simuler le début de l’ouverture en supposant que le tiroir doit pouvoir reculer tout de suite.

> [!INDICATION]
> Chercher comment former chacun des deux trous en s’arrêtant sur une face du tiroir. Comparer deux façons de fabriquer les éléments de faible diamètre, notamment en cas de casse.

#### Solution

Les deux trous qui portent un même axe doivent être coaxiaux. Entre les flasques, le futur emplacement du satellite est occupé par le tiroir pendant l’injection. Sur le schéma, F et M sont les empreintes fixe et mobile, P le plastique, T le tiroir. Un trait vertical représente une broche rapportée.

```text
        1                     2                     3
   traversante           plots usinés         broches rapportées

    FFFF│FFFF             FFFFFFFFF             FFF─┬─FFF
    PPPP│PPPP             PPPPFPPPP             PPPP│PPPP
    TTTT│TTTT             TTTTTTTTT             TTTTTTTTT  ← retrait
    PPPP│PPPP             PPPPMPPPP             PPPP│PPPP
    MMMM│MMMM             MMMMMMMMM             MMM─┴─MMM
```

**Cas fourni, solution 1.** Une longue broche passant par les deux flasques et le tiroir les solidarise comme une goupille. Le déplacement radial serait bloqué au début de l’ouverture. Il faudrait d’abord extraire la broche et retarder le tiroir. Cette séquence ne convient pas à l’unité standard choisie.

**Première proposition, solution 2 du DR7.** Usiner deux petits plots dans la masse, l’un dans l’empreinte fixe et l’autre dans la mobile. Leurs extrémités affleurent les deux faces opposées du tiroir. Le retrait latéral est possible. En revanche, il est difficile d’usiner et de finir ces reliefs fins au fond des empreintes. Leur usure ou leur rupture obligerait à intervenir sur les empreintes elles-mêmes. **Solution réalisable, écartée pour la fabrication en série.**

**Seconde proposition, solution 3 du DR7.** Loger dans les empreintes deux broches rapportées et retenues par leur tête. Les positionner sur le même axe. Chaque extrémité vient en appui sur le tiroir, sans pénétrer dans celui-ci. On obtient les deux portées du satellite et le tiroir reste libre de glisser. Une broche abîmée peut être remplacée individuellement. **On retient les broches rapportées, à raison d’une paire par satellite.**

> [!METHODE]
> Pour départager deux solutions compatibles avec le mouvement, suivre le remplacement de la pièce la plus fragile. Ici, le choix d’une broche démontable évite de refaire un élément qui porte aussi l’empreinte de la pièce.

### Q5.5

> [!INDICATION]
> Partir de la silhouette du porte-satellites déjà présente sur le DR8. Déterminer, pour chaque évidement de la pièce, quel élément du moule en occupe le volume.

> [!INDICATION]
> Suivre d’abord le trajet du plastique depuis la buse, puis la sortie de la pièce. Vérifier qu’à chaque étape les parties mobiles disposent d’un passage libre.

#### Solution

**Rappel de cours.** L’empreinte délimite les surfaces de la pièce, le noyau réserve une cavité intérieure et une broche forme un trou. Le plan de joint est la surface de séparation des deux parties du moule. Le canal d’alimentation se termine par une section réduite, le seuil, où la pièce peut se séparer de la grappe.

Dans la coupe C-C du DR8, la partie fixe est en haut et la partie mobile en bas. Le trait oblique représente l’attaque en tunnel. L’éjecteur de grappe est représenté à côté de l’arrache-carotte.

```text
     Demi-moule fixe                                              Buse
     Came fixe            f           P│P                          │
             ╲            f          PP│PP                         │ carotte
Joint ─────────╲────────PPfPPPPPPPPPPPP│PPPPP      ╭───── canal ───┤
       ← retrait ╲                  NNN│NNPPP     ╱        G       A
Tiroir ━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓NNN│NNPPP   ╱          │       A
       ━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛NNN│NNPPP◄╱   seuil    │
                       PPPmPPPPPPPPPNNN│NNPPP              │
                          m         NNN│NNE                ⋮ course morte
                          m         NNN│NNE                │
     Demi-moule mobile                    E                │
     Plaque d’éjection  ══════════════════╧════════════════╧══

f et m broches coaxiales    P pièce    N noyau étagé
E éjecteur de pièce    G éjecteur de grappe    A arrache-carotte
```

- **Broches des satellites.** De part et d’autre du nez du tiroir, chacune s’arrête à la face interne du flasque qu’elle traverse. Les trois paires réalisent les portées Ø1,45 H10 à 120° sur le cercle Ø12,6.
- **Noyau.** Porté par l’empreinte mobile et centré sur l’axe du pignon, il forme le creux du porte-satellites. Son extrémité étagée se poursuit dans la denture par la broche du trou central. L’empreinte fixe forme l’extérieur du pignon.
- **Tiroir.** Prolonger le bloc standard de gauche par le nez de la Q5.2. Il ferme le logement latéral jusqu’au noyau et reste libre de coulisser entre les extrémités des broches. Les deux autres tiroirs se répartissent à 120°.
- **Éjection.** Un ou plusieurs éjecteurs coulissent dans la partie mobile. Leur tête est retenue dans le bloc d’éjection. Au repos, leur extrémité affleure sous une zone pleine du flasque inférieur, à l’écart des broches. Un éjecteur distinct agit sur la grappe avec une course morte au départ.
- **Alimentation.** De la buse, à droite, la carotte rejoint le canal au plan de joint. Une attaque oblique en tunnel traverse l’acier mobile et débouche sur le flanc de la pièce sous le plan de joint. L’arrache-carotte est en regard de la buse.

**Contrôle de la cinématique.** À la séparation des empreintes, la commande inclinée des unités provoque le recul radial des tiroirs. La pièce reste sur le noyau mobile et l’arrache-carotte entraîne la grappe. Après dégagement complet des tiroirs, la plaque avance et les éjecteurs dégagent la pièce du noyau et des broches mobiles. La grappe est encore maintenue par l’arrache-carotte pendant ce premier déplacement. Le mouvement relatif cisaille le seuil mince et assure le **dégrappage automatique**. L’éjecteur de grappe prend ensuite appui et libère la grappe. Les éjecteurs reviennent avant la fermeture suivante.

> [!PIEGE]
> Un canal qui rejoint directement la pièce sur toute sa section laisse une grappe solidaire. Sur la coupe, montrer le passage sous le plan de joint et la petite section de rupture au débouché.

## Activité 6 — Adapter une solution de découpe / emboutissage

La nouvelle bride passe au-dessus du broyeur. Sa longueur développée fixe la largeur de bande. Le changement de contour modifie l’effort de coupe et les quatre plis ajoutent un effort de cambrage. Le dernier poste du plan de fabrication ne forme qu’une partie de ces plis.

### Q6.1

> [!INDICATION]
> Sur le DT21, partir du plan de symétrie et aller jusqu’au bout d’une patte. Séparer les portions rectilignes des portions circulaires en marquant les points de tangence.

> [!INDICATION]
> Pour chaque rayon coté, déterminer si la flèche atteint l’intérieur ou l’extérieur du pli. Se déplacer ensuite de la moitié de l’épaisseur pour atteindre la fibre neutre.

#### Solution

**Rappel de cours.** Lors du pliage, la face intérieure raccourcit et la face extérieure s’allonge. On développe la fibre qui conserve sa longueur. Le sujet la place à mi-épaisseur et demande de négliger la mise à plat de l’emboutissage central. On utilise les cotes nominales.

La tôle a une épaisseur $e$ de 0,8 mm. La fibre neutre est donc à 0,4 mm de chaque face. Le grand pli porte un rayon intérieur de 3 mm et le petit pli un rayon extérieur de 1,3 mm.

$$
R_{n,\mathrm{haut}}=R_{i,\mathrm{haut}}+\frac{e}{2}
$$

$$
R_{n,\mathrm{haut}}=3{,}4\ \text{mm}
$$

$$
R_{n,\mathrm{bas}}=R_{\mathrm{ext,bas}}-\frac{e}{2}
$$

$$
R_{n,\mathrm{bas}}=0{,}9\ \text{mm}
$$

La longueur d’un arc d’angle $\theta$ en radians est $R_n\theta$. Chaque pli tourne de 90°, soit un quart de tour. Il apporte donc $\pi R_n/2$ au développé. Le parcours d’une demi-bride donne les cinq termes suivants.

1. Le **demi-plateau** mesure $(27/2-3)\ \text{mm}$ jusqu’à la première tangence, soit **10,50 mm**.
2. Le **grand pli** développe $\pi\times3{,}4/2$ mm, soit **5,34 mm**.
3. Le **montant droit** mesure $(15-3-1{,}3)\ \text{mm}$ entre les deux arrondis, soit **10,70 mm**.
4. Le **petit pli** développe $\pi\times0{,}9/2$ mm, soit **1,41 mm**.
5. La partie plane de la **patte** mesure $(41/2-27/2-1{,}3)\ \text{mm}$ jusqu’au bord, soit **5,70 mm**.

Les longueurs droites sont mesurées entre les points de tangence. Les arcs ne sont donc comptés qu’une fois. On double la somme pour retrouver les deux moitiés.

$$
L_d=2\left(\ell_{\mathrm{plateau}}+\ell_{\mathrm{montant}}+\ell_{\mathrm{patte}}+\frac{\pi}{2}(R_{n,\mathrm{haut}}+R_{n,\mathrm{bas}})\right)
$$

$$
L_d=2(10{,}50+5{,}34+10{,}70+1{,}41+5{,}70)\ \text{mm}
$$

$$
\boxed{L_d\simeq67{,}3\ \text{mm}}
$$

> [!PIEGE]
> Sur le grand pli, les cotes 3 et 3,8 décrivent les deux faces du même arrondi. On peut contrôler le calcul en prenant leur moyenne. Sur le petit pli, ajouter 0,4 mm au rayon extérieur placerait la fibre neutre hors de la tôle.

### Q6.2

> [!INDICATION]
> Comparer la largeur de la bande initiale et la longueur de la pièce qu’on y découpait. Identifier la dimension à conserver lors du changement de pièce.

#### Solution

Sur le DT20, la bride s’étend transversalement à la bande. La largeur comprend la longueur du flan et la réserve des deux bords réunis. Pour la bride plate, cette réserve $r$ vaut

$$
r=B_{\mathrm{plate}}-L_{\mathrm{plate}}.
$$

$$
r=(44-37{,}5)\ \text{mm}
$$

Il reste donc 6,5 mm en tout. On garde cette réserve pour la pièce en U.

$$
B_U=L_d+r
$$

$$
B_U=(67{,}3+6{,}5)\ \text{mm}
$$

La largeur théorique de 73,8 mm conduit à **une bande de 74 mm** au millimètre près. Le pas de 14 mm, mesuré dans le sens d’avance, reste inchangé.

> [!PIEGE]
> La différence entre la largeur de bande et la longueur du flan contient déjà les deux rives. La doubler ajouterait deux fois la même réserve.

### Q6.3

> [!INDICATION]
> Comparer les mises en bande DT20 et DT22. Compter les bords qui s’allongent et, séparément, les lignes sur lesquelles la tôle est pliée.

> [!INDICATION]
> Pour le cambrage, construire l’effort d’une coupe fictive qui suivrait les lignes de pli. Appliquer ensuite le coefficient demandé à cet effort.

#### Solution

**Rappel de cours.** Lors du découpage, la section cisaillée est le produit de la longueur de coupe $P$ par l’épaisseur $e$. En multipliant cette aire par la résistance au cisaillement $R_g$, on obtient une force. Avec les longueurs en millimètres et les résistances en MPa, le résultat est en newtons, car un MPa vaut un N/mm².

Le DT23 donne pour la nouvelle bande d’inox 304L la même épaisseur de 0,8 mm et la même résistance à la rupture de 550 MPa que pour l’ancienne. La règle du sujet donne

$$
R_g=0{,}8R_m
$$

$$
R_g=440\ \text{N/mm}^2.
$$

**Découpe.** On néglige les échancrures et le changement de forme des trous. Les deux grands bords s’allongent chacun de 29,8 mm, alors que la largeur reste de 9,5 mm.

$$
\Delta P=2(L_d-L_{\mathrm{plate}})
$$

$$
\Delta P=2(67{,}3-37{,}5)\ \text{mm}
$$

La longueur supplémentaire de coupe est donc de 59,6 mm.

$$
\Delta F_d=\Delta P\,e\,R_g
$$

$$
\Delta F_d=59{,}6\times0{,}8\times440\ \text{N}
$$

$$
\Delta F_d=20\,979{,}2\ \text{N}
$$

On ajoute ces **21 kN supplémentaires** aux 43 kN de découpe de la version plate.

$$
F_d=F_{d,\mathrm{plate}}+\Delta F_d
$$

$$
\boxed{F_d\simeq64\ \text{kN}}
$$

**Cambrage.** Il y a deux grands plis et deux plis de patte. Chacune des quatre lignes traverse la largeur de la bride. La somme de leurs longueurs est donc $P_c=4\times9{,}5\ \text{mm}$, soit 38 mm.

$$
F_c=0{,}10\,P_c\,e\,R_g
$$

$$
F_c=0{,}10\times38\times0{,}8\times440\ \text{N}
$$

On trouve 1 337,6 N, soit **1,34 kN de cambrage**. La bride initiale n’ayant aucun pli, cette charge est entièrement nouvelle.

> [!METHODE]
> Les longueurs utilisées ont des rôles différents. Le développé fixe la largeur de bande. Le supplément de périmètre fixe le supplément de découpe. La longueur des lignes de pli sert au cambrage.

### Q6.4

> [!INDICATION]
> Reconstituer la charge du nouvel outil à partir des trois opérations. Convertir ensuite la limite d’utilisation de la presse dans la même unité que les efforts calculés.

#### Solution

Les différents postes d’un outil progressif peuvent travailler au même coup de presse sur des pièces successives. Pour la vérification demandée, on additionne leurs efforts. La découpe de la Q6.3 comprend déjà l’ancienne découpe et son supplément. L’emboutissage central reste à 26 kN.

$$
F_{\mathrm{total}}=F_d+F_{\mathrm{emb}}+F_c
$$

$$
F_{\mathrm{total}}=(64+26+1{,}34)\ \text{kN}
$$

Avec les valeurs intermédiaires arrondies, on obtient **91,34 kN**, soit environ 91,3 kN. En prenant une tonne-force égale à 9,81 kN, cette charge représente environ 9,31 tonnes-force.

La règle de dimensionnement limite la charge à 80 % des 15 tonnes-force de la presse.

$$
F_{\mathrm{adm}}=0{,}80\,F_{\mathrm{nom}}
$$

$$
F_{\mathrm{adm}}=0{,}80\times15\ \text{tonnes-force}
$$

$$
F_{\mathrm{adm}}\simeq117{,}7\ \text{kN}
$$

**La presse convient.** La limite de 12 tonnes-force laisse encore environ 26,4 kN de marge sur l’effort estimé.

> [!PIEGE]
> L’addition des deux efforts initiaux du DT20 donne 69 kN. Les 64 kN du nouveau calcul correspondent à la seule découpe. Pour vérifier le total, on peut repartir de 69 kN et n’ajouter que les deux suppléments de la Q6.3.

### Q6.5

> [!INDICATION]
> Comparer les deux silhouettes de la tôle sur le DR9. Identifier les plis qui existent déjà à l’entrée du dernier poste et les portions qui restent immobiles.

> [!INDICATION]
> Commencer le dessin en position basse en suivant les deux faces de la tôle. Reporter ensuite les mêmes profils en position haute et vérifier le passage des extrémités.

#### Solution

Sur le DT22, le poste précédent a déjà relevé les deux pattes. Au dernier poste, les deux grands plis transforment le milieu du flan en U renversé. La coupe du DR9 impose la position de la tôle.

```text
PMH — avant cambrage
       ┌─────────────────────────────────┐
       │                                 │
       │           ╭─────────╮           │
       │        ╭──╯         ╰──╮        │
       │       ╭╯               ╰╮       │
       │       │                 │       │
       │       │                 │       │
       │       │                 │       │
    ║  ╰───────╯    ╔═══════╗    ╰───────╯  ║
    ╚═══════════════╝       ╚═══════════════╝
                   ╭─────────╮
                 ╭─╯         ╰─╮
                 │             │
                 │             │
                 │             │
                 └─────────────┘

PMB — après cambrage
       ┌─────────────────────────────────┐
       │                                 │
       │           ╭─────────╮           │
       │        ╭──╯         ╰──╮        │
       │       ╭╯   ╔═══════╗   ╰╮       │
       │       │  ╔═╝       ╚═╗  │       │
       │       │╔═╝╭─────────╮╚═╗│       │
       │       │║╭─╯         ╰─╮║│       │
       ╰───────╯║│             │║╰───────╯
                ║│             │║
          ══════╝│             │╚══════
                 └─────────────┘
```

La ligne double représente la tôle. Le **poinçon de cambrage** est l’outil mobile du haut, de profil femelle. Ses deux joues descendent de part et d’autre de la **matrice d’appui fixe**, de profil mâle. Cette désignation suit la fonction des outils dans le poste de cambrage du DT22.

**Construction au point mort bas.** La largeur intérieure du U est de 27 mm. On trace le bloc inférieur à cette largeur, avec deux arrondis supérieurs de rayon 3 mm. Le profil extérieur de la bride se situe à une épaisseur de tôle de ce profil intérieur. Le rayon extérieur s’en déduit.

$$
R_{\mathrm{ext}}=R_i+e
$$

$$
R_{\mathrm{ext}}=(3+0{,}8)\ \text{mm}
$$

Le creux du poinçon épouse donc les arrondis de **3,8 mm**. L’espacement nominal des flancs de ce creux vaut

$$
b_{\mathrm{creux}}=b_{\mathrm{int}}+2e.
$$

$$
b_{\mathrm{creux}}=28{,}6\ \text{mm}
$$

On réserve un dégagement au-dessus de l’embouti central. Les joues s’arrêtent au-dessus des deux petits plis déjà formés. Les pattes extérieures restent libres et horizontales.

**Retour au point mort haut.** Le bloc inférieur reste en place. La zone médiane du flan est posée dessus et les deux extrémités sont relevées. On remonte verticalement le même profil supérieur. Ses joues arrondies se placent au-dessus des parties encore à plat, à l’intérieur des deux pattes relevées. Pendant la descente, elles rabattent les montants le long du bloc inférieur.

> [!METHODE]
> Comparer les deux vues à la fin du tracé. Les profils des outils doivent être identiques d’une vue à l’autre. Seules la position de l’outil supérieur et la forme de la tôle changent.

## Bilan

Trois contrôles permettent de relire toute la copie.

- **Revenir aux données de départ.** Le gain mensuel de 1 700 € couvre les 35 500 € au 21e mois. Pour la presse, les efforts additionnés donnent environ 91,3 kN, à comparer aux 117,7 kN autorisés.
- **Vérifier chaque exigence séparément.** Une bonne limite élastique ne garantit pas la tenue en fatigue du TPU. Une section de tiroir assez grande ne garantit pas sa course. Le choix E3310/18/18x14 satisfait à la fois l’encombrement du nez et la marge de recul.
- **Faire bouger mentalement les pièces.** Essayer de tirer et de tourner l’insert, faire tourner le pignon devant la bague, retirer les tiroirs avant l’éjection puis suivre les pattes de la bride pendant la descente de l’outil. Ces vérifications repèrent les interférences qu’une coupe isolée laisse facilement passer.

Pour refaire les questions graphiques, les notions à revoir en priorité sont les ajustements alésage-arbre, les chaînes de cotes aux limites, la coupe brisée à plans sécants et le développement d’un pli sur sa fibre neutre.
