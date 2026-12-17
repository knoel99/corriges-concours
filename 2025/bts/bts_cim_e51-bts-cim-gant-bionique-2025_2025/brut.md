# BTS CIM 2025 — Épreuve E51 — Gant bionique · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/258dfb01e9fe6d32ae6796ed19b310ffd5ad6a33#diff-64de0639bd6ea19333a8d33238c93c815aeb7da42db0d27d9503b374e35a6025) |

## Présentation du sujet

L’épreuve E51 de conception détaillée et pré-industrialisation dure **4 h** et a pour coefficient **2**. Dans le gant bionique, une unité de traction commande le câble de chaque doigt. Deux de ses pièces font l’objet des **26 questions**.

La première partie étudie le passage du frittage à l’injection pour **5 000 carters par an**. Le carter protège les poulies et la courroie. La seconde partie prépare le découpage du **crochet d’entraînement** qui transmet le mouvement de l’écrou à la tirette. Les calculs conservent les valeurs exactes jusqu’à l’arrondi au millième. Les croquis de principe sont sans échelle.

## Partie 1 — Production du carter

## Activité 1 — Étude économique

### Q1.1

#### Solution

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

### Q1.2

#### Solution

Le modèle imposé est $C_t(n)=An+B$. Pour $n$ carters, les coûts totaux en euros sont

$$
\boxed{C_{t,\mathrm{add}}(n)=\frac{2}{3}n}
$$

$$
\boxed{C_{t,\mathrm{inj}}(n)=0{,}100n+2\,200}
$$

### Q1.3

#### Solution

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

### Q1.4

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

## Activité 2 — Choix d’un matériau

### Q2

#### Solution

Sur chaque graphe du DT8, on conserve les domaines de matériaux qui rencontrent simultanément les deux plages imposées.

| Graphe | Zone admissible à reporter sur DR1 | Familles candidates |
|---|---|---|
| Prix et module de Young | Prix inférieur à 2 €/kg et module entre 1 et 2 GPa | PP, PS |
| Dureté et ténacité | Dureté d’au moins 10 HV et ténacité supérieure à $2\ \mathrm{MPa}\sqrt{\mathrm m}$ | PVC, PET, PP |

**On retient le polypropylène (PP)**, seule famille commune aux deux sélections. La nuance d’injection devra notamment atteindre 10 HV, car seule la partie haute du domaine de dureté du PP convient.

## Activité 3 — Étude de rhéologie

### Q3.1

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

### Q3.2

#### Solution

| Zone d’air piégé du DT10 | Modification proposée |
|---|---|
| Fond du carter, à la jonction avec la paroi en fin de remplissage | Raccorder le fond au flanc par un **congé** pour faciliter la progression du front. Prévoir un évent au dernier point rempli, par un insert si ce point est éloigné du joint. |
| Forme centrale, autour du trou et aux extrémités des branches | Arrondir les raccordements et rapporter une **broche éventée**. Un jeu local maîtrisé le long de la broche débouche sur une décharge vers l’extérieur. |

Le passage d’air doit rester assez fin au contact de la matière pour éviter une bavure. Une nouvelle simulation vérifiera l’évacuation de l’air dans les deux zones.

### Q3.3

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

### Q3.4

#### Solution

**Le procédé d’injection est retenu pour la suite de l’étude.** Le remplissage simulé atteint toute l’empreinte et les températures de jonction sont favorables. Les congés et les évents limitent les inclusions d’air. L’évidement réduit l’accumulation de matière. La validation de la géométrie modifiée reste subordonnée à la nouvelle simulation et au contrôle des premières pièces.

## Activité 4 — Conception du moule d’injection

### Q4.1

#### Solution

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

### Q4.2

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

La coupe de principe montre les deux profondeurs d’appui des tiges et la poussée périphérique de la plaque.

```text
 Tiges, sortie vers la droite         Plaque, sortie vers la droite
 batterie ─── Ø3 ──► bride           liaison ──► plaque ──► bride
          ─── Ø6 ─────────► fond                  noyau      fond
          ─── Ø6 ─────────► fond                  noyau
 batterie ─── Ø3 ──► bride           liaison ──► plaque ──► bride
```

**Parmi ces deux solutions, la plaque dévêtisseuse assure le dégagement le plus régulier.**

### Q4.3

#### Solution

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

### Q4.4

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

## Partie 2 — Production du crochet d’entraînement

## Activité 5 — Détermination des jeux

### Q5.1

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

### Q5.2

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

### Q5.3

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

## Activité 6 — Choix de la presse de découpe

### Q6.1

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

### Q6.2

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

### Q6.3

#### Solution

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

### Q6.4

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

### Q6.5

#### Solution

Les presses 1 à 4 offrent respectivement 30, 60, 90 et 120 kN (DT16). La première est insuffisante. **On choisit la presse 2 de 60 kN**, la plus petite dont la capacité dépasse l’effort requis. Sa marge en effort est

$$
\begin{aligned}
M &= F_{\max,2}-F_t\\
&=60-44{,}53296\\
&\approx15{,}467\ \mathrm{kN}
\end{aligned}
$$

## Activité 7 — Définition de l’outil de découpe

### Q7.1

#### Solution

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

### Q7.2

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

### Q7.3

#### Solution

On obtient le corps par **électroérosion à fil** dans une ébauche conductrice. Le profil du DT18 est traversant et constant suivant la hauteur. Le fil suit les décrochements et petits rayons sans effort mécanique de coupe sur cette forme mince.

### Q7.4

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

### Q7.5

#### Solution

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

## Bilan

Pour **5 000 carters**, l’injection du **PP** avec deux empreintes ramène le coût de la première série à **2 700 €**. La partie mobile porte le noyau. Le moule finalement étudié combine éjecteurs cylindriques et tubulaires.

Le crochet en **S235 de 1 mm** est découpé en disposition verticale avec **42,894 % de perte**. La presse de **60 kN** couvre les **44,533 kN** requis. Un poste distinct assure la reprise des deux alésages Ø1 H8 avant la découpe des contours.
