# BTS CIM E51 — Gant bionique 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/00cc6f7f7a0a31e55fb78ec5cb9ee37ee3c50d2b#diff-e06444f1b579bf18b6496808aee049a38bd0a1e71ae9da03a81a04a697dc86a2) |

## Présentation du sujet

Le gant BIOHAND assiste la préhension. Pour chaque doigt, un motoréducteur entraîne une vis par poulies et courroie. Le crochet solidaire de l’écrou déplace la tirette du câble. Le carter protège la transmission et se fixe à la platine par trois vis.

L’épreuve E51 de conception détaillée et pré-industrialisation dure **4 h** et a pour coefficient **2**. Les sept activités portent sur le passage du frittage à l’injection pour le carter, puis de l’usinage au découpage pour le crochet. Les 26 questions suivent le dossier « Travail demandé » associé aux feuillets DT1 à DT19. Les croquis sont des schémas de principe, cotés en millimètres.

## Partie 1 — Production du carter

## Activité 1 — Étude économique

### Q1.1

#### Solution

Pour chaque procédé, $h$ désigne le coût horaire. Le frittage produit $q$ carters en une durée $t$, matière comprise. En injection, $m$ est le nombre d’empreintes, $c$ la cadence en cycles par heure et $p$ le prix matière d’une moulée (DT11).

Pour l’injection, on répartit le coût matière sur les pièces d’une moulée et le coût horaire de presse sur les pièces produites en une heure.

$$A_{\mathrm{frit}}=\frac{ht}{q}$$

$$A_{\mathrm{frit}}=\frac{10\times8}{120}\ \mathrm{EUR/carter}$$

$$A_{\mathrm{inj}}=\frac{p}{m}+\frac{h}{cm}$$

$$A_{\mathrm{inj}}=\left(\frac{0{,}05}{2}+\frac{30}{200\times2}\right)\ \mathrm{EUR/carter}$$

La matière coûte 0,025 €/carter et la presse 0,075 €/carter. La machine de frittage est disponible sans investissement. Pour le moule, il faut ajouter à la carcasse l’usinage des deux empreintes.

$$B_{\mathrm{inj}}=B_{\mathrm{carcasse}}+mB_{\mathrm{empreinte}}$$

$$B_{\mathrm{inj}}=(1\,200+2\times500)\ \mathrm{EUR}$$

```text
Poste                    Frittage          Injection
──────────────────────────────────────────────────────
A, en €/carter              0,667              0,100
B, en €                         0              2 200
```

Le coût exact de frittage est de **deux tiers d’euro par carter**.

### Q1.2

#### Solution

Dans le modèle $C_t(n)=An+B$, les coûts en euros pour $n$ carters sont

$$\boxed{C_{\mathrm{frit}}(n)=\frac{2}{3}n}$$

$$\boxed{C_{\mathrm{inj}}(n)=0{,}100n+2\,200}$$

### Q1.3

#### Solution

À l’intersection des deux droites, l’économie variable cumulée compense le surcoût fixe.

$$n_0=\frac{B_{\mathrm{inj}}-B_{\mathrm{frit}}}{A_{\mathrm{frit}}-A_{\mathrm{inj}}}$$

$$n_0=\frac{2\,200}{2/3-0{,}100}$$

$$n_0\simeq3\,882{,}353$$

La pente de la droite d’injection est la plus faible. **L’injection est donc moins coûteuse à partir de 3 883 carters** dans le modèle imposé.

### Q1.4

#### Solution

Pour 5 000 carters, outillage compris, on obtient

$$C_{\mathrm{frit}}(5\,000)\simeq3\,333{,}333\ \mathrm{EUR}$$

$$C_{\mathrm{inj}}(5\,000)=2\,700{,}000\ \mathrm{EUR}$$

L’économie atteint **633,333 € dès la première année**. Le frittage fournit $120/8$ carters par heure, soit 15. La presse en fournit $200\times2$, soit 400. **On retient l’injection** pour cette série annuelle reconduite, le moule étant amorti avant la fin de la première série.

## Activité 2 — Choix d’un matériau

### Q2

#### Solution

Sur DR1, on conserve les portions des domaines de DT8 qui satisfont les quatre conditions.

- **Prix et module de Young.** Au-dessous de 2 €/kg et entre 1 et 2 GPa, on rencontre le PP et le PS.
- **Dureté et ténacité.** À partir de 10 HV et au-delà de $2\ \mathrm{MPa}\sqrt{\mathrm m}$, on rencontre le PP, le PVC et le PET.

**Le polypropylène (PP) est la seule famille commune.** Il faut sélectionner un grade injectable de la partie haute du domaine de dureté du PP et vérifier sur sa fiche les quatre caractéristiques simultanément.

## Activité 3 — Étude de rhéologie

### Q3.1

#### Solution

Les fronts contournent les broches et le bossage, puis se rejoignent. Sur DT10, l’écart de température entre deux fronts est borné par l’étendue de l’échelle.

$$\Delta T_{\mathrm{carte}}=T_{\max}-T_{\min}$$

$$\Delta T_{\mathrm{carte}}=(239{,}3751-236{,}9503)\,{}^\circ\mathrm C$$

$$\boxed{\Delta T_{\mathrm{carte}}\simeq2{,}425\ {}^\circ\mathrm C}$$

Les fronts restent proches des 240 °C d’injection et dans la plage de transformation de 215 à 245 °C. **La simulation n’indique pas de faiblesse thermique marquée aux soudures.** La résistance effective dépend aussi de l’évacuation des gaz.

### Q3.2

#### Solution

- **Au fond du carter, à l’extrémité opposée au seuil**, raccorder le fond au flanc par un congé pour éviter une poche dans l’angle vif. Si nécessaire, ménager un évent au dernier point rempli par le jeu d’un insert relié à l’extérieur.
- **Sur la forme centrale**, rapporter une broche au droit du trou. Son faible jeu périphérique débouche sur un dégagement de mise à l’air. Arrondir les extrémités des deux ailes.

**L’air doit pouvoir sortir sans laisser passer une bavure de polymère.** Le trajet de l’air va de la poche au jeu calibré, puis au dégagement et à l’extérieur.

```text
Angle du fond                Évent autour de la broche
  │        │                 poche d’air
  │        │                      ↓
  └───     ╰───              jeu court et calibré
  vif      congé                  ↓
                             dégagement → extérieur
```

### Q3.3

#### Solution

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

La réduction de l’épaisseur locale limite le retrait différentiel du cœur au refroidissement.

### Q3.4

#### Solution

DT9 montre un remplissage complet en environ 0,723 s avec un maximum de pression de 23,44 MPa en fin de remplissage. Les fronts restent chauds aux soudures. Des congés, une mise à l’air et un évidement répondent aux deux défauts localisés. **L’injection est retenue en pré-industrialisation**, sous réserve de vérifier sur la géométrie modifiée la disparition des poches d’air et la réduction des retassures.

## Activité 4 — Conception du moule d’injection

### Q4.1

#### Solution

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

### Q4.2

#### Solution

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

Le plan de la bride reçoit les Ø3, situés hors du plan C–C et reportés sur le croquis pour montrer leur appui. Les deux Ø6 apparaissent en C–C et traversent le noyau jusqu’au fond. Dans le second montage, les tiges de la batterie avancent la plaque autour du noyau.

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

### Q4.3

#### Solution

**Coupe de principe de DR5**, pour une empreinte et le seul tubulaire 1. Les flèches dans l’alimentation indiquent l’écoulement. La batterie d’éjection avance vers la droite après ouverture.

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

- **Alimentation en violet.** La carotte s’élargit vers le plan de joint. En face, un arrache-carotte en Z solidaire de la batterie retient la grappe à l’ouverture, puis l’éjecte.
- **Noyau en orange, broche fixe en bleu.** Centrer le noyau par sa portée dans le porte-empreinte mobile et emprisonner sa collerette contre la contre-plaque. Côté fixe, loger la tête de la broche Ø3,5 sous la semelle. Son extrémité vient au contact de la broche Ø2,2, à 1 mm du joint côté fixe (DT7), pour former le trou étagé sans voile.
- **Broche en rouge et tube en vert foncé.** Retenir la tête de la broche Ø2,2 dans la semelle mobile. Capturer la tête du tube entre plaque et contre-plaque d’éjection. Au repos, son bout affleure le plan de joint au droit du bossage. Il coulisse autour de la broche immobile par rapport au noyau.
- **Ajustements.** Au bout du tube, près de la matière, sa portée intérieure glisse sur la broche en Ø2,2 H5/g6. Son extérieur Ø4 g6 coulisse dans un alésage H7 du noyau, à réaliser coaxial à la broche. Guider également l’arrache au voisinage du joint. Prévoir du jeu dans les traversées non guidantes et autour des têtes, avec appui axial des épaulements. Réserver les 52 mm libres devant la plaque d’éjection.

### Q4.4

#### Solution

DT11 montre par empreinte deux éjecteurs cylindriques, un tubulaire central et deux tubulaires sur la bride. Chaque tube reçoit sa propre broche. Les quantités portent sur **deux empreintes**.

Les éjecteurs affleurent le joint. Leur longueur se mesure depuis le dos de la plaque d’éjection, en traversant cette plaque, l’espace libre, la contre-plaque et le porte-empreinte mobile.

$$L_{\text{éj}}=e_{\mathrm{plaque}}+e_{\mathrm{libre}}+e_{\mathrm{contreplaque}}+e_{\mathrm{porte}}$$

$$L_{\text{éj}}=(20+52+50+40)\ \mathrm{mm}$$

Pour les broches, on retient des têtes encastrées affleurant la face arrière de la semelle mobile. La distance au joint passe par le tasseau de 105 mm qui englobe la batterie.

$$L_0=e_{\mathrm{semelle}}+e_{\mathrm{tasseau}}+e_{\mathrm{contreplaque}}+e_{\mathrm{porte}}$$

$$L_0=(40+105+50+40)\ \mathrm{mm}$$

La distance semelle–joint est de 235 mm. DT7 donne 1 mm de portée Ø2,2 avant le lamage et 1,5 mm de bride aux trous Ø2.

$$L_1=L_0+1\ \mathrm{mm}$$

$$L_2=L_0+1{,}5\ \mathrm{mm}$$

```text
Élément             Ø (mm)  Qté  L mini (mm)   Référence
──────────────────────────────────────────────────────────
Cylindrique           3       4     162         644-3-200
Broche du tube 1      2,2     2     236         641-2.2-250
Broche du tube 2      2       4     236,5       644-2-250
Tubulaire 1 (Ø int.)  2,2     2     162         626-2.2-175
Tubulaire 2 (Ø int.)  2       4     162         626-2-175
```

À Ø3, la longueur de 160 mm est insuffisante. On retient le standard de 200 mm à recouper. Les deux types de tubes ont un diamètre extérieur de 4 mm. **Le diamètre intérieur de chaque tubulaire correspond au diamètre de sa broche.** La broche Ø2 peut aussi être prise en série nitrurée 641-2-250.

## Partie 2 — Production du crochet d’entraînement

## Activité 5 — Détermination des jeux

### Q5.1

#### Solution

Le **cas 3** de DT14 minimise la bavure, de 3 à 6 % de l’épaisseur. Pour le S235, acier doux de 1 mm (DT16), le jeu diamétral $J$ correspondant vaut 8 à 10 % de l’épaisseur (DT15).

$$J_{\min}=0{,}08e$$

$$\boxed{J_{\min}=0{,}080\ \mathrm{mm}}$$

$$J_{\max}=0{,}10e$$

$$\boxed{J_{\max}=0{,}100\ \mathrm{mm}}$$

$$IT_J=J_{\max}-J_{\min}$$

$$\boxed{IT_J=0{,}020\ \mathrm{mm}}$$

### Q5.2

#### Solution

La débouchure est une chute. Le poinçon donne la cote du trou. Le jeu est porté sur la matrice.

$$\boxed{d_p=2{,}200\ \mathrm{mm}}$$

$$D_m=d_p+J$$

$$\boxed{D_m=2{,}200^{+0{,}100}_{+0{,}080}\ \mathrm{mm}}$$

L’ouverture de matrice est donc comprise entre **2,280 et 2,300 mm** pour le poinçon nominal.

### Q5.3

#### Solution

$$j_r=\frac{D_m-d_p}{2}$$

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

La portée droite de matrice reçoit la chute d’une épaisseur avant la dépouille d’évacuation.

## Activité 6 — Choix de la presse de découpe

### Q6.1

#### Solution

Pour une pièce par pas, la surface consommée est le produit du pas $p$ par la largeur de bande $b$.

$$S_{\mathrm{brute}}=p\,b$$

```text
Disposition    Pas (mm)    Largeur (mm)    Aire (mm²/crochet)
─────────────────────────────────────────────────────────────
Horizontale      31,50        16,37              515,655
Verticale        12,14        32,96              400,134
De biais         26,57        18,22              484,105
```

**La disposition verticale est la plus économe** en matière par crochet.

### Q6.2

#### Solution

Avec la surface utile de 228,5 mm² de DT17, le taux de perte rapporté à la matière engagée vaut

$$t_{\mathrm{perte}}=100\left(1-\frac{S_{\mathrm{utile}}}{S_{\mathrm{brute}}}\right)$$

$$t_{\mathrm{perte}}=100\left(1-\frac{228{,}5}{12{,}14\times32{,}96}\right)$$

$$\boxed{t_{\mathrm{perte}}\simeq42{,}894\,\%}$$

**Le plafond de 50 % de perte est respecté.**

### Q6.3

#### Solution

La section cisaillée est le produit du périmètre total $P$ et de l’épaisseur $e$, en mm. Pour l’acier doux, DT15 donne une résistance au cisaillement de 400 MPa, soit 400 N/mm². L’effort est obtenu en newtons.

$$F_{\text{déc}}=R_cPe$$

$$F_{\text{déc}}=400\times102{,}80\times1\ \mathrm N$$

$$\boxed{F_{\text{déc}}=41\,120\ \mathrm N}$$

L’éjection et le dévêtissage se calculent tous deux à partir de l’effort de découpage.

$$F_{\text{éj}}=0{,}013F_{\text{déc}}$$

$$\boxed{F_{\text{éj}}=534{,}560\ \mathrm N}$$

$$F_{\text{dév}}=0{,}07F_{\text{déc}}$$

$$\boxed{F_{\text{dév}}=2\,878{,}400\ \mathrm N}$$

### Q6.4

#### Solution

Le bilan des trois efforts donne

$$F_t=F_{\text{déc}}+F_{\text{éj}}+F_{\text{dév}}$$

$$F_t=(41\,120+534{,}560+2\,878{,}400)\ \mathrm N$$

$$\boxed{F_t=44\,532{,}960\ \mathrm N}$$

### Q6.5

#### Solution

L’effort requis vaut environ 44,533 kN. La presse 1 de 30 kN est insuffisante. **La presse 2 de 60 kN** est la plus petite presse disponible convenant à l’effort calculé. Elle laisse 15,467 kN de marge.

## Activité 7 — Définition de l’outil de découpe

### Q7.1

#### Solution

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

Les postes 8 à 10 restent libres. Pour un diamètre final nominal $d_f$ et un diamètre d’ébauche $d_e$, la reprise radiale vaut

$$a=\frac{d_f-d_e}{2}$$

$$a=\frac{1{,}000-0{,}900}{2}\ \mathrm{mm}$$

L’ébauche proposée laisse **0,050 mm par côté**. Contrôler les deux trous au calibre pour les limites de 1,000 et 1,014 mm.

### Q7.2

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

Percer la tête du poinçon de part en part. Les deux extrémités de la goupille reposent dans une rainure du porte-poinçons ouverte côté plaque de choc. Sur DR7, tracer la goupille en longueur en A–A, et sa section circulaire sous la plaque de choc en B–B. La plaque ferme la rainure et reprend la poussée de coupe. À la remontée, la goupille s’oppose à l’arrachement.

### Q7.3

#### Solution

**Usiner le corps du poinçon par électroérosion à fil** dans un brut conducteur traité. Le profil est constant suivant la hauteur du poinçon. Le fil peut ainsi reproduire les décrochements et les petits rayons du profil sur toute la hauteur.

### Q7.4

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

### Q7.5

#### Solution

DR8 impose quatre ressorts, une précompression de 4,5 mm et un effort total de **2 050 N**. Les longueurs sont exprimées en millimètres.

$$C_t=2e+2$$

$$C_t=4{,}000\ \mathrm{mm}$$

$$f=L_{\mathrm{pc}}+C_t$$

$$f=8{,}500\ \mathrm{mm}$$

$$L=5f$$

$$\boxed{L=42{,}500\ \mathrm{mm}}$$

$$K=\frac{F_{\text{dév}}}{4f}$$

$$K=\frac{2\,050}{4\times8{,}5}\ \mathrm{N/mm}$$

$$\boxed{K\simeq60{,}294\ \mathrm{N/mm}}$$

Dans DT19, la longueur standard immédiatement supérieure est de 44 mm. À cette longueur, les raideurs bleue et rouge de 30 et 42,8 N/mm sont insuffisantes. La série jaune fournit 60,9 N/mm.

**Commander quatre ressorts jaunes 358-16-44-60.9**, de diamètre extérieur 16 mm, de longueur libre 44 mm et de raideur 60,9 N/mm.

Pour la précompression prévue, l’effort des quatre ressorts en fin de course est

$$F_{\mathrm{disponible}}=4K_{\mathrm{catalogue}}f$$

$$F_{\mathrm{disponible}}=4\times60{,}9\times8{,}5\ \mathrm N$$

$$\boxed{F_{\mathrm{disponible}}=2\,070{,}600\ \mathrm N}$$

Cette force dépasse les 2 050 N demandés. La flèche de 8,5 mm se situe entre les repères A (7,5 mm) et B (11 mm) du catalogue.

## Bilan

Pour **5 000 carters par an**, l’injection d’un PP adapté, dans un moule à deux empreintes avec noyau mobile et éjection mixte, est économiquement justifiée. La géométrie du bossage et les évents restent à valider.

Pour le **crochet en S235**, la disposition verticale limite les pertes à **42,894 %**. La presse de **60 kN** couvre le besoin calculé. L’outil proposé comporte sept postes, dont un de finition des deux Ø1 H8. Le choix des ressorts répond à la charge particulière de Q7.5.
