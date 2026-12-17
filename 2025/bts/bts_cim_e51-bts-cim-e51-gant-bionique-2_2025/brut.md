# BTS CIM — E51 — Gant bionique — 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/66f9a93a6c26de021173dbc87d1307cc0ed67759#diff-1e4e9df922921fc544876be97273344afdcc231da93e32f292fbf149dd5bd786) |

## Présentation du sujet

Le gant bionique assiste la préhension en agissant sur cinq câbles. Dans chaque unité de traction, le carter protège la transmission par poulies et courroie. Le crochet transmet à la tirette le mouvement de l’écrou.

L’épreuve E51 de conception détaillée et pré-industrialisation dure **4 h** (coefficient 2). Ses sept activités portent sur la fabrication de **5 000 carters par an**, puis sur le découpage du crochet dans une bande d’acier. Les résultats calculés sont arrondis au millième en conservant les valeurs exactes pour les calculs intermédiaires. Les croquis sont des schémas de principe repérés comme les documents réponses.

## Partie 1 — Production du carter

Le procédé de référence est le frittage de poudre. La solution étudiée utilise un moule à deux plaques et deux empreintes.

## Activité 1 — Étude économique

### Q1.1

#### Solution

Pour le frittage, le lot de $N$ carters occupe la machine pendant $t$ heures. On divise le coût de ce lot par son effectif. Pour l’injection, on divise la somme des coûts matière et machine d’un cycle par le nombre d’empreintes. En notant $c_h$ le coût horaire, $q$ la cadence en cycles par heure et $m$ le nombre d’empreintes, on obtient

$$A_{\mathrm{f}}=\frac{c_{h,\mathrm{f}}\,t}{N}$$

$$A_{\mathrm{i}}=\frac{c_{\text{moulée}}+c_{h,\mathrm{i}}/q}{m}$$

$$B_{\mathrm{i}}=C_{\mathrm{carcasse}}+m\,C_{\mathrm{empreinte}}$$

| Grandeur (DT11) | Fabrication additive par frittage | Injection plastique |
|---|---|---|
| Coût unitaire $A$ | $10\times8/120$, soit **0,667 €/carter**, matière comprise | $0{,}05/2$ pour la matière et $30/(200\times2)$ pour la machine. Les deux parts de 0,025 et 0,075 € donnent **0,100 €/carter** |
| Outillage $B$ | Machine disponible, **0 €** de nouvel outillage | $1\,200+2\times500$, soit **2 200 €** |

### Q1.2

#### Solution

Pour $n$ carters, les coûts totaux en euros sont

$$\boxed{C_{\mathrm{f}}(n)=\frac{2}{3}n}$$

$$\boxed{C_{\mathrm{i}}(n)=0{,}100\,n+2\,200}$$

### Q1.3

#### Solution

Au point d’égalité des coûts, l’économie cumulée sur les pièces couvre le supplément d’outillage.

$$n_0=\frac{B_{\mathrm{i}}-B_{\mathrm{f}}}{A_{\mathrm{f}}-A_{\mathrm{i}}}$$

$$n_0=\frac{2\,200}{2/3-0{,}100}$$

$$\boxed{n_0\simeq3\,882{,}353}$$

La pente de la droite d’injection est la plus faible. **L’injection est moins chère dès 3 883 carters** dans le modèle affine, soit 3 884 pour la première production en moulées complètes de deux pièces au-delà du seuil.

### Q1.4

#### Solution

Le gain de la première année est la différence entre les coûts totaux, moule compris.

$$G_1=C_{\mathrm{f}}(n)-C_{\mathrm{i}}(n)$$

Pour les 5 000 carters de DT11,

$$C_{\mathrm{f}}(5\,000)\simeq3\,333{,}333\ \mathrm{EUR}$$

$$C_{\mathrm{i}}(5\,000)=2\,700{,}000\ \mathrm{EUR}$$

**L’injection économise 633,333 € dès la première année.** Le moule étant réutilisable, l’économie annuelle atteint ensuite 2 833,333 € à coûts constants, hors renouvellement de l’outil. La cadence passe de 15 à 400 carters par heure. Le changement de procédé est pertinent.

## Activité 2 — Choix d’un matériau

### Q2

#### Solution

Sur DR1, on conserve les portions des domaines de DT8 qui satisfont simultanément les deux critères de chaque graphe.

| Graphe | Zone à conserver | Familles dont le domaine rencontre la zone |
|---|---|---|
| Dureté et ténacité | Au moins 10 HV et ténacité supérieure à $2\ \mathrm{MPa}\sqrt{\mathrm{m}}$ | PVC, PET, PP |
| Prix et module de Young | Moins de 2 €/kg et module entre 1 et 2 GPa | PP, PS |

**Je retiens un polypropylène (PP) injectable**, seule famille commune. Il faut spécifier un grade situé dans la partie haute du domaine de dureté du PP et vérifier les quatre critères sur sa fiche.

## Activité 3 — Étude de rhéologie

### Q3.1

#### Solution

Les fronts se rejoignent notamment après contournement des trous et à l’extrémité opposée au seuil. Sur DT10, toutes les températures de front sont comprises entre 236,950 et 239,375 °C, dans la plage de transformation de 215 à 245 °C.

$$\Delta T_{\mathrm{max}}=T_{\mathrm{max}}-T_{\mathrm{min}}$$

$$\Delta T_{\mathrm{max}}\simeq2{,}425\ ^\circ\mathrm{C}$$

Même le front le plus froid n’a perdu que 3,050 °C depuis l’injection à 240 °C. Les fronts sont encore chauds et à des températures proches. **Aucune faiblesse due à une soudure froide n’est à prévoir** d’après ce critère thermique.

### Q3.2

#### Solution

| Zone des points rouges de DT10 | Modification de la pièce ou de l’empreinte |
|---|---|
| Fond, à la jonction avec le flanc opposé au seuil | Remplacer l’angle vif intérieur par un congé, en adaptant le rayon extérieur pour conserver l’épaisseur. Ventiler le dernier point rempli par le joint d’un insert relié à l’extérieur. |
| Bossage central, aux extrémités des branches et autour du trou | Arrondir les raccordements et rapporter une broche éventée dans le noyau. Relier le jeu contrôlé de la broche et les joints d’inserts aux extrémités des branches à une décharge vers l’extérieur. |

**L’air doit pouvoir sortir** par une portée étroite qui retient le polymère, suivie d’un dégagement plus large. Le repère rouge au milieu du petit côté correspond au seuil, comme le montre DT9.

```text
Raccord du fond  → évent entre insert et noyau → extérieur
Sommet du bossage → jeu de la broche → dégagement → extérieur
```

### Q3.3

#### Solution

La zone rouge suit la traverse du bossage en T (détail E de DT7). Son raccord plein à la cheminée constitue une surépaisseur. Je creuse la traverse du côté ouvert du carter, dans le sens du démoulage, en conservant deux nervures et la portée de vis.

```text
Coupe locale dans la surépaisseur, hors du trou
       Avant                       Après
     █████████                   ██     ██
     █████████                   ██     ██
     █████████                   ██     ██
▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬           ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬
    fond du carter             fond continu
```

**L’évidement rapproche les épaisseurs de celle de la paroi courante.** Le volume qui se rétracte après solidification de la peau diminue. Les diamètres fonctionnels de 2,20 et 3,50 mm restent inchangés.

### Q3.4

#### Solution

**L’injection est validée en principe.** DT9 montre un remplissage complet en environ 0,723 s, avec un maximum de pression en fin de remplissage de 23,44 MPa. La température reste favorable aux soudures. Les congés, les évents et l’allègement du bossage répondent aux défauts localisés. Une nouvelle simulation puis des essais sur pièces permettront de vérifier la disparition des poches d’air et la réduction des retassures.

## Activité 4 — Conception du moule d’injection

### Q4.1

#### Solution

Sur DR2, la **partie mobile** $\textcolor{green}{\mathrm{PM}}$ est à gauche et la **partie fixe** $\textcolor{blue}{\mathrm{PF}}$ à droite. Le plan de joint passe par la grande face plane de la bride, côté ouverture. Le seuil latéral est au milieu du chant de 19 mm **entre les deux trous Ø2**, comme sur DT9. M désigne le demi-moule mobile et F le demi-moule fixe.

$$
\begin{array}{cc}
\text{Solution 1} & \text{Solution 2} \\
\textcolor{green}{\mathtt{MMMMM}}\diamond\textcolor{blue}{\mathtt{FFFFFFFFFFF}} &
\textcolor{green}{\mathtt{MMMMMMMMMMM}}\diamond\textcolor{blue}{\mathtt{FFFFF}} \\
\textcolor{green}{\mathtt{MMMMM}}\mathop{\bullet}\limits^{\downarrow}\texttt{=====}\textcolor{blue}{\mathtt{FFFFFF}} &
\textcolor{green}{\mathtt{MMMMMM}}\texttt{=====}\mathop{\bullet}\limits^{\downarrow}\textcolor{blue}{\mathtt{FFFFF}} \\
\textcolor{green}{\mathtt{MMMMMMMMMM}}\texttt{|}\textcolor{blue}{\mathtt{FFFFFF}} &
\textcolor{green}{\mathtt{MMMMMM}}\texttt{|}\textcolor{blue}{\mathtt{FFFFFFFFFF}} \\
\textcolor{green}{\mathtt{MMMMM}}\texttt{======}\textcolor{blue}{\mathtt{FFFFFF}} &
\textcolor{green}{\mathtt{MMMMMM}}\texttt{======}\textcolor{blue}{\mathtt{FFFFF}} \\
\textcolor{green}{\mathtt{MMMMMMMMMM}}\texttt{|}\textcolor{blue}{\mathtt{FFFFFF}} &
\textcolor{green}{\mathtt{MMMMMM}}\texttt{|}\textcolor{blue}{\mathtt{FFFFFFFFFF}} \\
\textcolor{green}{\mathtt{MMMMM}}\texttt{======}\textcolor{blue}{\mathtt{FFFFFF}} &
\textcolor{green}{\mathtt{MMMMMM}}\texttt{======}\textcolor{blue}{\mathtt{FFFFF}} \\
\textcolor{green}{\mathtt{MMMMM}}\diamond\textcolor{blue}{\mathtt{FFFFFFFFFFF}} &
\textcolor{green}{\mathtt{MMMMMMMMMMM}}\diamond\textcolor{blue}{\mathtt{FFFFF}} \\
\text{Joint à gauche} & \text{Joint à droite}
\end{array}
$$

Les traits noirs représentent la section du carter. Le point noir marque le seuil, sur le chant de la bride.

| Disposition | Avantage | Inconvénient |
|---|---|---|
| 1, ouverture à gauche | La pièce se resserre sur le noyau mobile. Les marques d’éjection restent côté intérieur. | Il faut répartir la poussée autour des broches et sur des parois minces. |
| 2, ouverture à droite | Le fond extérieur offre une surface d’appui aux poussoirs mobiles. | Le retrait serre le noyau fixe. La pièce risque d’y rester, hors de portée des éjecteurs. |

**Je retiens la solution 1** pour entraîner la pièce avec la moitié du moule équipée de l’éjection.

### Q4.2

#### Solution

**DR3, éjecteurs cylindriques.** Je place quatre Ø3 mm sur la bride, les deux inférieurs juste au-dessus des trous, et deux Ø6 mm au fond de la cavité, de part et d’autre du bossage. Les Ø6 traversent le noyau jusqu’au fond, les Ø3 s’arrêtent au plan de joint.

**DR4, plaque dévêtisseuse.** Une plaque guidée, reliée à la batterie d’éjection, coulisse autour du noyau. La surface à hachurer est la face plane comprise entre le rectangle extérieur et l’ouverture oblongue, hors trous.

```text
     DR3, vue intérieure        DR4, surface poussée ▒
      ┌─────────────┐             ┌─────────────┐
      │◉   ╭───╮   ◉│             │▒▒▒▒▒▒▒▒▒▒▒▒▒│
      │  ╭─╯ ● ╰─╮  │             │▒▒╭───────╮▒▒│
      │  │  ┬○┬  │  │             │▒▒│  ┬○┬  │▒▒│
      │  ╰╮  ●  ╭╯  │             │▒▒╰╮     ╭╯▒▒│
      │◉  ╰─────╯  ◉│             │▒▒▒╰─────╯▒▒▒│
      │○           ○│             │○▒▒▒▒▒▒▒▒▒▒▒○│
      └─────────────┘             └─────────────┘
     ◉ Ø3   ● Ø6   ○ trou         poussée normale à la bride
```

En coupe, les Ø3 latéraux sont représentés en projection et les Ø6 sur l’axe C-C.

```text
DR3, poussée vers la droite         DR4, poussée vers la droite
Ø3  ──────────→│bride               tige ────→[plaque]│bride
Ø6  ──────────────────→│fond                  [noyau       ]│fond
               │bossage                               │bossage
Ø6  ──────────────────→│fond                  [noyau       ]│fond
Ø3  ──────────→│bride               tige ────→[plaque]│bride
```

Les cylindriques sont économiques, faciles à loger et à remplacer. Leurs appuis localisés peuvent marquer ou fléchir le fond et laisser les trous serrés sur les broches. La plaque répartit l’effort sur la périphérie et limite le voile, au prix d’une plaque supplémentaire, d’un ajustage de forme et d’un guidage.

**Entre ces deux solutions, je choisis la plaque dévêtisseuse** pour ménager le fond mince du carter.

### Q4.3

#### Solution

Pour la solution mixte imposée, la coupe DR5 ne traverse qu’une empreinte et le **tubulaire 1**. Le plan de joint se situe entre le porte-empreinte mobile de 40 mm et le porte-empreinte fixe de 50 mm. La pièce est ouverte à gauche. Le symbole ◇ marque le joint et le point ● sur le bord de la pièce situe le seuil.

```text
                  Demi-moule mobile          ◇    Demi-moule fixe
                                             ┆
 Batterie ─── tige arrache-carotte en Z ──┐  ├════ carotte conique ← buse
                                          └──┤
                                             │ canal au joint
                                             ↓ seuil
                         noyau mobile        ●━━━━━━━━━━━━┓
                       ┌─────────────────────┆──────────┐ ┃
 Éjection →  [tête]════╪══ tubulaire 1 ══════╡ matière  └━┫
 Semelle ●─────────────┼── broche Ø2,20 ─────┼─┤Ø3,50 ────── PF
             [tête]════╪═════════════════════╡ matière  ┌━┫
                       └─────────────────────┆──────────┘ ┃
                                             └━━━━━━━━━━━━┛
                                             ◇
```

Dans ce repérage par axe, la barre verticale indique le plan de joint et le point plein désigne le seuil.

$$
\begin{array}{rcl}
\text{Arrache-carotte en Z} & \vert & \textcolor{violet}{\text{Carotte venant de la buse}} \\
\textcolor{green}{\text{Noyau mobile}} & \bullet & \textcolor{violet}{\text{Canal d’alimentation au joint}} \\
\textcolor{orange}{\text{Paroi du tubulaire 1}} & \vert & \text{Couronne du bossage} \\
\textcolor{red}{\text{Broche mobile Ø2,20}} & \vert & \text{Contact avec la broche Ø3,50 à 1 mm du joint} \\
\textcolor{orange}{\text{Paroi du même tube}} & \vert & \text{Couronne du bossage} \\
\textcolor{green}{\text{Noyau mobile}} & \vert & \textcolor{blue}{\text{Empreinte fixe}}
\end{array}
$$

- **Alimentation.** La carotte s’élargit vers le joint. Le canal aboutit au seuil réduit de la bride. Face à la carotte, un puits reçoit le bout en Z de l’arrache-carotte. Il entraîne la grappe à l’ouverture puis avance avec la batterie pour l’éjecter. Une fois sortie du puits, la grappe se dégage latéralement du nez en Z.
- **Empreintes.** Le noyau intérieur est centré dans la plaque mobile, épaulé et bloqué par la contre-plaque. La broche fixe Ø3,50 est centrée dans le porte-empreinte fixe et sa tête est immobilisée par la semelle fixe.
- **Broche et tubulaire.** La broche Ø2,20 est centrée par une portée ajustée dans la semelle mobile. Sa tête prend appui dans un lamage arrière et le plateau mobile de la presse l’immobilise axialement. La broche traverse librement la batterie. Elle dépasse le joint de 1 mm et vient au contact axial de la broche Ø3,50. Le tube, affleurant au joint, pousse sur la couronne du bossage. Les deux parois en coupe appartiennent au même tube. Sa tête est prise entre plaque et contre-plaque d’éjection.
- **Ajustements.** Portée intérieure du tube Ø2,20 H5 sur broche g6, diamètre extérieur Ø4 g6 dans un guidage H7 du noyau. L’arrache-carotte coulisse aussi sur une portée ajustée côté empreinte. Prévoir du jeu dans les traversées non guidantes et autour des têtes, un appui axial des épaulements et une fermeture sans jour au joint et entre les deux broches.

### Q4.4

#### Solution

Les longueurs se mesurent depuis la face arrière des têtes, en millimètres. La tête des éjecteurs est logée dans la plaque de 20 mm. Pour les broches, elle affleure à l’arrière de la semelle mobile. DR5 donne les distances au joint

$$L_{\text{éj}}=20+52+50+40$$

$$L_{\text{éj}}=162\ \mathrm{mm}$$

$$L_0=40+105+50+40$$

$$L_0=235\ \mathrm{mm}$$

D’après DT7, la broche 1 traverse le voile de 1 mm jusqu’au lamage Ø3,50. Les broches 2 traversent la bride de 1,50 mm.

$$L_{\mathrm{b1}}=L_0+1\ \mathrm{mm}$$

$$L_{\mathrm{b2}}=L_0+1{,}5\ \mathrm{mm}$$

Chaque empreinte reçoit deux cylindriques, un ensemble central et deux ensembles latéraux (DT11).

| Nom | Diamètre en mm | Quantité pour 2 empreintes | Longueur mini en mm | Référence DT12 ou DT13 |
|---|---|---:|---:|---|
| Éjecteur cylindrique | 3 | 4 | 162 | 644-3-200 |
| Broche de tubulaire 1 | 2,2 | 2 | 236,000 | 641-2.2-250 |
| Broche de tubulaire 2 | 2 | 4 | 236,500 | 644-2-250 |
| Tubulaire 1 | Int. 2,2 et ext. 4 | 2 | 162 | 626-2.2-175 |
| Tubulaire 2 | Int. 2 et ext. 4 | 4 | 162 | 626-2-175 |

**Il faut six tubes et six broches appariés.** Les deux références 626 sont choisies sur le diamètre intérieur. Pour affleurer au joint, ramener chaque tube à 162 mm. La reprise est de 13 mm sur une ébauche à sa longueur nominale de 175 mm. Les cylindriques de 160 mm seraient trop courts, d’où le choix de 200 mm. Les broches sont mises à longueur à partir d’ébauches de 250 mm. L’arrache-carotte commun est une pièce de forme distincte des éjecteurs de carter.

## Partie 2 — Production du crochet d’entraînement

Le crochet sera découpé dans une bande de S235 sur un outil à suivre muni d’un dévêtisseur élastique. L’épaisseur de bande est de 1 mm.

## Activité 5 — Détermination des jeux

### Q5.1

#### Solution

La ligne « bavure B » de DT14 conduit au **cas 3**, soit 3 à 6 % de l’épaisseur. Pour le S235, acier doux de 1 mm (DT16), DT15 associe à ce cas un **jeu diamétral** de 8 à 10 % de l’épaisseur $e$.

$$J_{\min}=0{,}08\,e$$

$$\boxed{J_{\min}=0{,}080\ \mathrm{mm}}$$

$$J_{\max}=0{,}10\,e$$

$$\boxed{J_{\max}=0{,}100\ \mathrm{mm}}$$

$$IT_J=J_{\max}-J_{\min}$$

$$\boxed{IT_J=0{,}020\ \mathrm{mm}}$$

### Q5.2

#### Solution

Au poste 2, le disque découpé est une chute. Le poinçon donne le diamètre du trou, la matrice reçoit le jeu.

$$\boxed{d_{\mathrm{p}}=2{,}200\ \mathrm{mm}}$$

$$D_{\mathrm{m}}=d_{\mathrm{p}}+J$$

**La matrice doit mesurer de 2,280 à 2,300 mm**, soit Ø$(2{,}290\pm0{,}010)$ mm pour le poinçon à sa cote nominale.

### Q5.3

#### Solution

En coupe axiale, le poinçon traverse toute la bande puis pénètre de **1,000 mm** sous la face supérieure de la matrice. Le jeu d’un seul côté vaut $j=J/2$, soit **0,040 à 0,050 mm**.

```text
                  ← Ø2,200 →                 Détail du jeu radial
                  │        │
 Bande   ▤▤▤▤▤▤▤▤▤│poinçon │▤▤▤▤▤▤▤▤▤   ┬    poinçon │     │ matrice
         ▤▤▤▤▤▤▤▤▤│        │▤▤▤▤▤▤▤▤▤   ┴ 1,000      │← j →│
 Matrice ████████││        ││████████   ┬            │     │
         ████████│└────────┘│████████   ┴ 1,000   j de 0,040 à 0,050
         ████████│ ▤▤▤▤▤▤▤▤ │████████
         ████████│ ▤chute ▤ │████████
         ███████╱            ╲███████
                 ↑          ↑
             Ø2,290 ± 0,010 à l’entrée        Cotes en mm
```

Coter $j$ entre le flanc du poinçon et la portée droite de la matrice, de chaque côté. Le jeu radial moyen vaut 0,045 mm. Il est amplifié sur le croquis. La partie droite reçoit une chute avant le dégagement conique.

## Activité 6 — Choix de la presse de découpe

### Q6.1

#### Solution

La bande avance d’un pas $p$ pour un crochet. Pour une largeur de bande $b$, l’aire brute consommée, marges et pilotage compris, vaut

$$S_{\mathrm{brute}}=p\,b$$

| Disposition (DT17) | Pas en mm | Largeur en mm | Aire par crochet en mm² |
|---|---:|---:|---:|
| Horizontale | 31,50 | 16,37 | 515,655 |
| Verticale | 12,14 | 32,96 | **400,134** |
| De biais | 26,57 | 18,22 | 484,105 |

**Je retiens la disposition verticale**, la moins consommatrice de matière.

### Q6.2

#### Solution

Pour une surface utile de 228,5 mm² (DT17), l’aire perdue par pas vaut 171,634 mm².

$$t_{\mathrm{perte}}=100\,\frac{S_{\mathrm{brute}}-S_{\mathrm{utile}}}{S_{\mathrm{brute}}}$$

$$t_{\mathrm{perte}}=100\left(1-\frac{228{,}5}{12{,}14\times32{,}96}\right)$$

$$\boxed{t_{\mathrm{perte}}\simeq42{,}894\ \%}$$

**Le plafond de 50 % est respecté.** Le rendement matière est de 57,106 %.

### Q6.3

#### Solution

La surface cisaillée est le produit du périmètre total $P$ par l’épaisseur $e$, en mm². Pour l’acier doux, DT15 donne une résistance au cisaillement $R_c$ de 400 MPa, soit 400 N/mm². Les efforts sont en newtons.

$$F_{\text{déc}}=P\,e\,R_c$$

$$F_{\text{déc}}=102{,}80\times1\times400$$

$$\boxed{F_{\text{déc}}=41\,120\ \mathrm{N}}$$

$$F_{\text{éj}}=0{,}013\,F_{\text{déc}}$$

$$\boxed{F_{\text{éj}}=534{,}560\ \mathrm{N}}$$

$$F_{\text{dév}}=0{,}07\,F_{\text{déc}}$$

$$\boxed{F_{\text{dév}}=2\,878{,}400\ \mathrm{N}}$$

### Q6.4

#### Solution

En cumulant les trois contributions demandées,

$$F_{\mathrm{tot}}=F_{\text{déc}}+F_{\text{éj}}+F_{\text{dév}}$$

$$\boxed{F_{\mathrm{tot}}=44\,532{,}960\ \mathrm{N}}$$

La presse doit donc fournir environ **44,533 kN**.

### Q6.5

#### Solution

La presse 1 est limitée à 30 kN. **La presse 2 de 60 kN** est la plus petite des quatre presses de DT16 qui convienne. Sa réserve d’effort est de 15,467 kN. Les capacités de 90 et 120 kN sont supérieures au besoin.

## Activité 7 — Définition de l’outil de découpe

### Q7.1

#### Solution

Je conserve la disposition verticale de DT18, avec avance vers la droite. J’insère un poste de **finition par rasage des deux trous Ø1 H8** après le poinçonnage d’ébauche. Le crochet reste solidaire de la bande. Sur DR6, les poinçons actifs sont en noir et les pilotes en vert. Les trous déjà obtenus restent en contour fin.

```text
Avance →      P1       P2      P3      P4      P5      P6      P7
Rive haute ══●════════V═══════○═══════V═══════○═══════V═══════○════
Attache                                ┆       ┆       ┆       █
                      •       ●    █│ ○     │ ○┐██  │ ○┐    │ ○┐
                      ●       ○    █└┐○     └┐○╲██  └┐○╲    └┐○╲
                      ●       ○    █┌┘○     ┌┘○ ╲█  ┌┘○ ╲   ┌┘○ ╲
                      ●       ○    █└┐○     └┐○ ┌█  └┐○ ┌   └┐○ ┌
                      •       ●    █┌┘○     ┌┘○┌┘█  ┌┘○┌┘   ┌┘○┌┘
Attache                                ┆       ┆       ┆       █
Rive basse ══●════════V═══════○═══════V═══════○═══════V═══════○════
● • █ poinçons   V pilote   ○ trou acquis   ┆ attache intacte
```

| Poste | Travail sur le pas considéré |
|---|---|
| 1 | Poinçonner deux trous de pilotage Ø3 $\textcolor{black}{\bullet}$ dans les rives entre les silhouettes. |
| 2 | Piloter par deux Ø3 $\textcolor{green}{\bullet}$. Poinçonner un Ø2,2 et deux Ø1,5. Ébaucher les deux trous extrêmes à Ø0,9 mm. Les cinq poinçons sont en $\textcolor{black}{\text{noir}}$. |
| 3 | Reprendre les deux ébauches par rasage pour obtenir les deux alésages Ø1 H8. Les deux poinçons de rasage sont en $\textcolor{black}{\text{noir}}$. |
| 4 | Piloter par deux Ø3 $\textcolor{green}{\bullet}$ et découper le contour gauche à redans avec le poinçon en $\textcolor{black}{\text{noir}}$. |
| 5 | Découper le contour droit incliné et son encoche avec le poinçon en $\textcolor{black}{\text{noir}}$. |
| 6 | Poste à vide avec deux pilotes Ø3 $\textcolor{green}{\bullet}$. |
| 7 | Couper les deux attaches d’extrémité avec le poinçon en $\textcolor{black}{\text{noir}}$ et libérer le crochet. |
| 8 à 10 | Inutilisés. |

Les deux rives et les ponts haut et bas forment le squelette jusqu’à la séparation. L’ébauche proposée laisse **0,050 mm par côté** à reprendre au diamètre nominal. Contrôler les deux alésages à l’aide de tampons aux limites du Ø1 H8.

### Q7.2

#### Solution

**Une goupille transversale maintient le poinçon sans vis.** La découpe ajustée du porte-poinçons épouse son profil et l’empêche de tourner.

```text
Coupe suivant la goupille                Vue en bout de goupille
════════ plaque de choc ════════         ════════════════════════
█████│      │    │      │███████         ████████│      │████████
█████┌──────┴────┴──────┐███████         ████████│      │████████
█████│     goupille     │███████         ████████│  ○   │████████
█████└──────┬────┬──────┘███████         ████████│      │████████
████████████│    │██████████████         ████████│      │████████
            │    │ poinçon                       │      │
```

Sur DR7, tracer en plan une rainure traversant le profil et se prolongeant de chaque côté dans la plaque. La goupille passe dans un trou transversal en tête du poinçon et repose par ses deux extrémités dans la rainure. En coupe perpendiculaire, le cercle reste entièrement sous la face d’appui du poinçon. La plaque de choc ferme ce logement et reprend la poussée de coupe. La goupille s’oppose à l’arrachement lors de la remontée.

### Q7.3

#### Solution

**Le corps du poinçon peut être obtenu par électroérosion à fil** dans un bloc d’acier à outil traité. Sa section est constante suivant la hauteur. Le fil parallèle aux génératrices permet de reproduire la pente, les décrochements et les petits raccordements, avec des passes de finition.

### Q7.4

#### Solution

Sur DR8, le départ S est dans la chute au-dessus du long dos rectiligne. Si S est à l’intérieur du brut, un trou d’enfilage permet d’y engager le fil. Je rejoins tangentiellement ce dos au point A puis parcours tout le contour en sens horaire. Après le flanc droit, je suis les marches, la pente puis l’encoche, remonte par le flanc gauche et reviens en A.

```text
         Départ S ──→──╮   ╭──→── T Sortie
                        ╲ ╱
     ╭──────────→────────A─────────────→─────╮
     ↑                                       ↓
     │          ╭╲                           │
     │          │ ╲──────↖─────────────╮     │
     │    ╭──╮  ↓                      │     │
     │  ╭─╯  ╰──╯                      ╰─╮   │
     ╰──╯                                ╰───╯
               A : raccord au dos rectiligne
```

Le centre du fil est décalé vers la chute du rayon du fil augmenté du jeu d’étincelage. **L’entrée et la sortie se font sur le dos non coupant**, à distance des angles. Une marque de raccordement à cet endroit ne se reporte pas sur le profil du crochet.

### Q7.5

#### Solution

DR8 impose **2 050 N au total** pour cette étude. Les quatre ressorts identiques travaillent en parallèle. Avec la précompression de 4,5 mm et l’épaisseur de bande de 1 mm, la démarche donne

| Grandeur | Expression, longueurs en mm | Résultat |
|---|---|---:|
| Course $C_t$ | $2e+2$ | 4,000 mm |
| Compression totale $x$ | $L_{\mathrm{pc}}+C_t$ | 8,500 mm |
| Longueur libre théorique $L$ | $5x$ | **42,500 mm** |
| Effort de dévêtissage total | Donnée de Q7.5 | 2 050 N |
| Effort par ressort | $F_{\text{dév}}/4$ | 512,500 N |
| Raideur minimale par ressort $K$ | $F_{\text{dév}}/(4x)$ | **60,294 N/mm** |

À la longueur standard immédiatement supérieure de 44 mm, les séries bleue et rouge donnent respectivement 30 et 42,8 N/mm. Seule la série jaune atteint la raideur demandée.

| Raideur | Diamètre extérieur | Longueur libre | Couleur | Référence DT19 |
|---|---|---|---|---|
| 60,9 N/mm | 16 mm | 44 mm | Jaune | **358-16-44-60.9** |

$$F_{\mathrm{disponible}}=4K_{\mathrm{catalogue}}\,x$$

$$F_{\mathrm{disponible}}=2\,070{,}600\ \mathrm{N}$$

Pour conserver les 4,500 mm de précompression avec un ressort libre de 44 mm, il faut une longueur montée de 39,500 mm au repos et de 35,500 mm en fin de course. La compression de 8,5 mm est inférieure aux 11 mm de la colonne B à 25 %, mais dépasse les 7,5 mm de la colonne A à 17 %. **Commander quatre ressorts jaunes 358-16-44-60.9** pour le cas de charge de DR8, avec la précompression conservée et sous réserve du régime d’utilisation correspondant.

## Bilan

L’injection des 5 000 carters en PP est rentable dès la première série annuelle. Le moule à deux empreintes conserve la pièce sur le noyau mobile. Les évents et l’évidement du bossage restent à valider par essai.

Pour le crochet, la disposition verticale limite la perte à **42,894 %**. La presse de **60 kN** couvre le besoin calculé et le poste supplémentaire permet la reprise des deux Ø1 H8. Les quatre ressorts choisis satisfont les **2 050 N** de Q7.5. Si l’extraction exige réellement les **2 878,400 N** estimés en Q6.3, leur effort est insuffisant et le dimensionnement doit être repris.
