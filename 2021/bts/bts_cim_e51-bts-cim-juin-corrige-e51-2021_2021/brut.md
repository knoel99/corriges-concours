# BTS CIM — e51 bts cim juin — corrige e51 2021 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/23e5cc5290430c2208f4e9f55ccf7ca3ad8661c6#diff-225bfa55594dabc0eabc99cb7dab5d3b0426d3cf57eba3adc6690b710a383804) |

## Présentation du sujet

La sous-épreuve E51 de conception détaillée et de pré-industrialisation du BTS CIM dure 4 h et a pour coefficient 2. Elle porte sur une **imprimante pour cartes en matière plastique**. Ses sept activités couvrent le freinage du ruban, le coût d’un arrêt axial, le choix du polymère des roues, le jeu du tambour de retournement, la conception du palier et de son moule, la capacité de la presse et le coût de production.

Les 19 réponses suivent les documents DR1 à DR6. Les croquis sont des schémas de principe sans échelle. Pour le jeu axial et le coût par palier, les valeurs du barème sont confrontées aux données du dossier technique.

## Activité 1 — Concevoir le dispositif de freinage du ruban

### Q1

#### Solution

**La roue tourne sur un bossage cylindrique creux du châssis. Un axe épaulé verrouillé par un quart de tour maintient les deux disques de feutrine F1 et F2 sous pression.**

```text
Coupe B-B de principe                       Tambour de ruban
                                              ↕ engrènement
Côté accessible                                      Châssis
  Tête    Ressort   Presseur   F1     Roue     F2       │
   ║      /\/\/\       ║       ▒   ┌────────┐  ▒        │
   ║                   ║       ▒   └────────┘  ▒        │
   ║                   ║           ╔══ bossage fixe ════╡┌─┐
   ╠══════════════════ axe traversant ════════════════════╡ │
   ║                   ║           ╚════════════════════╡└─┘
   ║                   ║       ▒   ┌────────┐  ▒        │ Tenons
   ║      \/\/\/       ║       ▒   └────────┘  ▒        │ en appui
```

Le ressort comprimé entre l’épaulement et le presseur pousse F1 contre une face du moyeu. La face opposée appuie sur F2, adossée au châssis. Le presseur coulisse sur les nervures de l’axe qui l’immobilisent en rotation. Le couple de frottement sur les deux faces freine la roue et, par engrènement, le tambour du ruban neuf.

```text
Axe seul, vue oblique de principe
                                   __
                          tenon → /_/|
                                 / / |__
                                / / /__/
                               / / /   ↑ second tenon
                     nervures / / /
                         ↘  /| / /
                       ___ / |/ /
                     /    \  / /
                    (  △   )__/
                     \____/     tête épaulée avec prise
```

Les deux tenons diamétralement opposés passent dans deux encoches du bossage. Depuis la face accessible, on pousse la tête, on tourne de 90° puis on relâche. Le ressort plaque les tenons derrière la paroi. On peut prévoir deux logements peu profonds, ouverts vers l’arrière, pour empêcher le retour des tenons en face des encoches sous le couple de freinage. Le démontage s’effectue en sens inverse, sans outil ni accès à l’arrière.

Toutes les pièces sont en plastique, sauf le ressort et les feutrines. Le bossage est intégré au châssis. Les parois évidées et nervurées limitent les variations d’épaisseur. Un plan de joint longitudinal passant par les deux tenons et des encoches débouchantes dans le châssis permettent le démoulage sans tiroir.

## Activité 2 — Estimer le coût de la fonction « Arrêt en translation de la roue de traction du film »

### Q2

#### Solution

Pour un tarif $P$ au millier, le prix unitaire vaut $P/1\,000$.

Pour un temps $t$ en minutes et un taux horaire $T_h$, la main-d’œuvre par roue vaut $T_h\,t/60$. Les montants variables sont affichés à quatre décimales.

| Poste | S1 · Vis et rondelle | S2 · Rivet sapin | S3 · Clip du châssis |
|---|---:|---:|---:|
| Vis par roue | 0,042 € | 0 € | 0 € |
| Rondelle par roue | 0,005 € | 0 € | 0 € |
| Rivet par roue | 0 € | 0,024 € | 0 € |
| Surcoût fixe | 660 € | 0 € | 6 000 € |
| Taux horaire | 25 €/h | 25 €/h | 25 €/h |
| Temps par roue | 0,33 min | 0,22 min | 0,11 min |
| Main-d’œuvre par roue | 0,1375 € | 0,0917 € | 0,0458 € |
| **Pièces et main-d’œuvre par roue** | **0,1845 €** | **0,1157 €** | **0,0458 €** |

Les investissements propres à S1 et S3 correspondent respectivement à la visseuse et à la modification du moule.

### Q3

#### Solution

Pour $n$ roues, le coût global en euros s’écrit $C_i(n)=F_i+c_i n$, où $F_i$ désigne le surcoût fixe et $c_i$ le prix variable unitaire. Avec les temps du DR1, sans arrondi intermédiaire, on obtient

$$
\begin{aligned}
C_1(n)&=660+0{,}1845\,n \\
C_2(n)&=\frac{347}{3\,000}\,n \\
C_3(n)&=6\,000+\frac{11}{240}\,n
\end{aligned}
$$

Les arrondis de Q2 donnent les deux dernières équations sous la forme

$$
\begin{aligned}
C_2(n)&\simeq 0{,}1157\,n \\
C_3(n)&\simeq 6\,000+0{,}0458\,n
\end{aligned}
$$

### Q4

#### Solution

Les droites passent par les points suivants, calculés avant arrondi des coûts unitaires. Les ordonnées sont en euros.

| Roues assemblées | S1 | S2 | S3 |
|---:|---:|---:|---:|
| 0 | 660 | 0 | 6 000 |
| 50 000 | 9 885 | 5 783,33 | 8 291,67 |
| 100 000 | 19 110 | 11 566,67 | 10 583,33 |
| 150 000 | 28 335 | 17 350 | 12 875 |

```text
Coût global (€)                S1               S2           S3
12 500 │                   ┊    ⡰⠁             ┊ ⡠⠊⠁        ⢀⣀⠤⠔⠊⠉ ┊
       │                   ┊  ⢀⠎               ⡠⠊      ⣀⡠⠤⠒⠉⠁      ┊
       │                   ┊ ⡠⠃              ⡠⠊┊ ⢀⣀⠤⠔⠒⠉            ┊
       │                   ┊⡔⠁            ⢀⠔⣊⡠⠤⠒⠊⠁                 ┊
10 000 │··················⢀⠎···········⣀⢤B⠓⠉···┊···················┊
       │                 ⡠⠃┊     ⢀⡠⠤⠒⠊⢉⠔⠁      ┊                   ┊
       │                ⡔⠁ ┊⣀⠤⠔⠒⠉⠁  ⡠⠒⠁        ┊                   ┊
       │              A⣎⠤⠒⠊⠉      ⡠⠊           ┊                   ┊
 7 500 │·········⣀⡠⠔⠒⡹⠁····┊····⡠⠊·············┊···················┊
       │   ⢀⣀⠤⠒⠊⠉  ⢀⠜      ┊ ⢀⠤⠊               ┊                   ┊
       ⡠⠤⠒⠉⠁      ⢠⠊       ⢀⠔⠁                 ┊                   ┊
       │         ⡰⠁      ⢀⠔⠁                   ┊                   ┊
 5 000 │·······⢀⠜······⡠⠔⠁·┊···················┊···················┊
       │      ⢠⠊     ⡠⠊    ┊                   ┊                   ┊
       │     ⡰⠁    ⡠⠊      ┊                   ┊                   ┊
       │   ⢀⠜   ⢀⠤⠊        ┊                   ┊                   ┊
 2 500 │··⡠⠃··⢀⠔⠁··········┊···················┊···················┊
       │ ⡔⠁ ⢀⠔⠁            ┊                   ┊                   ┊
       ⢀⠎ ⣀⠔⠁              ┊                   ┊                   ┊
       ⠃⡠⠊                 ┊                   ┊                   ┊
     0 ⠊────────────────────────────────────────────────────────────
       0                50 000              100 000             150 000
                         Nombre de roues assemblées
```

**A** marque le croisement de S3 avec S1 et **B** celui de S3 avec S2. S1 reste au-dessus de S2 pour tout effectif positif ou nul.

### Q5

#### Solution

À l’intersection de S3 avec la solution $i$, le gain variable cumulé compense le surcoût fixe.

$$
n_{3/i}=\frac{F_3-F_i}{c_i-c_3}
$$

Les coefficients non arrondis de Q3 donnent

$$
\begin{aligned}
n_{3/1}&=\frac{6\,000-660}{0{,}1845-11/240} \\
&\simeq 38\,509{,}62 \\
n_{3/2}&=\frac{6\,000}{347/3\,000-11/240} \\
&\simeq 85\,918{,}85
\end{aligned}
$$

S3 devient strictement moins chère que S1 à **38 510 roues**, puis que S2 à **85 919 roues**. Avec les pentes du graphique du barème (0,184, 0,116 et 0,046 €/roue), les abscisses d’égalité à l’unité près sont respectivement **38 696** et **85 714**.

Pour 500 000 imprimantes à une roue de traction par imprimante, S1 coûte 92 910 €, S2 environ 57 833 € et S3 environ 28 917 €. **Sur toute la série, S3 minimise le coût.**

### Q6

#### Solution

L’économie annuelle de S3 par rapport au rivet vaut, en euros,

$$
\begin{aligned}
G&=50\,000(c_2-c_3) \\
&\simeq 3\,491{,}67
\end{aligned}
$$

Le délai de récupération des 6 000 € est donc

$$
\begin{aligned}
D&=\frac{F_3-F_2}{G} \\
&\simeq 1{,}72\ \mathrm{an}
\end{aligned}
$$

**L’entreprise retient S2, le rivet sapin.** Il évite l’investissement initial et coûte moins cher que S1 dès la première roue. Le clip de S3, dont la fragilité constitue un risque supplémentaire, ne s’amortit pas en moins d’un an.

## Activité 3 — Définir l’association Produit – Matériau – Procédé pour la fonction « Clipsage des roues dentées »

### Q7

#### Solution

Au montage, la contrainte maximale de von Mises doit rester dans le domaine élastique de la nuance choisie. Sur le premier graphe, on conserve la zone à droite de la limite de 2 GPa pour le module d’Young.

| Matière | Limite élastique (MPa) | Contrainte maximale (MPa) | Décision mécanique |
|---|---:|---:|---|
| POM | 44 à 68 | 60 | Conserver les nuances résistant à 60 MPa |
| ABS | 27 à 51 | 48 | Conserver les nuances assez rigides et résistant à 48 MPa |
| PA | 138 à 140 | 64 | Admissible |
| PC | 64 à 76 | 59 | Admissible |
| PET | 50 à 55 | 74 | Limite élastique dépassée dans toute la famille |
| PP | 19 à 22 | 21 | Module insuffisant |

Sur le deuxième graphe, les plafonds sont 0,5 % d’eau absorbée en 24 h et 6 €/kg. Le PA dépasse les deux plafonds, le PC dépasse celui du prix. Restent le POM et une partie des ABS.

Sur le troisième graphe, le POM demande moins d’énergie de moulage et présente une empreinte carbone de production plus faible au centre des plages représentées. **On retient le polyoxyméthylène (POM), dans une nuance satisfaisant la résistance requise au clipsage.**

## Activité 4 — Vérifier la validité du guidage en rotation du tambour du poste de retournement (Flip) avec le procédé retenu

### Q8

#### Solution

Sur la coupe A-A du DR4, le tambour est en butée à droite. Le jeu $J$ apparaît à gauche. La distance entre les deux appuis du châssis se décompose comme suit.

```text
Châssis G                                      Châssis D
    │─────────────────── J0 ──────────────────────►│
    │       │     │                        │       │
    │◄─J2a──│──J─►│◄───────── J1 ──────────│◄─J2b──│
    │ palier│ jeu │         tambour        │palier │
```

En orientant le jeu vers la droite, on parcourt successivement le palier gauche vers la gauche, le châssis vers la droite, puis le palier droit et le tambour vers la gauche.

$$
\boxed{J=J_0-J_{2a}-J_{2b}-J_1}
$$

Les paliers ont chacun une cote fonctionnelle nominale de 5,55 mm (DT7). Le jeu nominal vaut donc

$$
\begin{aligned}
J_{\mathrm{nom}}&=104{,}7-2\times5{,}55-93{,}2 \\
&=0{,}40\ \mathrm{mm}
\end{aligned}
$$

### Q9

#### Solution

Dans la colonne « réduite » de la table NF T 58 000 du DT6, les écarts sont de ±0,41 mm pour $J_0$ et $J_1$ et de ±0,10 mm pour chaque palier.

| Cote en mm | Minimum | Maximum |
|---|---:|---:|
| Châssis $J_0$ | 104,29 | 105,11 |
| Tambour $J_1$ | 92,79 | 93,61 |
| Chaque palier $J_2$ | 5,45 | 5,65 |

Sans appairage des pièces, le jeu minimal associe le plus petit logement au plus grand empilement. Le jeu maximal s’obtient par la combinaison inverse.

$$
\begin{aligned}
J_{\min}&=J_{0,\min}-J_{1,\max}-2J_{2,\max} \\
&=104{,}29-93{,}61-2\times5{,}65 \\
&=\boxed{-0{,}62\ \mathrm{mm}} \\
J_{\max}&=J_{0,\max}-J_{1,\min}-2J_{2,\min} \\
&=105{,}11-92{,}79-2\times5{,}45 \\
&=\boxed{1{,}42\ \mathrm{mm}}
\end{aligned}
$$

Les valeurs **0,20 mm et 0,60 mm** du barème correspondent au cas particulier où les écarts du châssis et du tambour se compensent exactement. Alors $J_0-J_1$ reste égal à 11,50 mm et seuls les paliers font varier le jeu.

### Q10

#### Solution

La spécification de 0,5 mm ± 0,3 mm impose un jeu compris entre **0,20 et 0,80 mm**. Le jeu nominal convient. Aux extrêmes, un serrage de 0,62 mm peut empêcher la rotation et un jeu de 1,42 mm peut désaligner la carte.

**Le guidage n’est donc pas garanti pour toutes les combinaisons admises par DT6 et DT7.** La conclusion favorable du barème vaut si l’on maintient l’écart de 11,50 mm entre les deux grandes cotes. La seule classe de tolérance ne l’impose pas.

## Activité 5 — Industrialiser la production d’un palier de guidage du poste de retournement (Flip)

### Q11

#### Solution

Le seuil 2 débouche sur la portée de la bride contre le châssis. Une bavure au point d’injection crée un appui parasite. Elle perturbe la mise en position du palier et peut compromettre son maintien par la baïonnette.

```text
    Portée       Plan d’appui       Portée
───────────────┐· · · · · · · ┌───────────────
               │      /\      │
               └─────/  \─────┘
             Cuvette   ↑ résidu du seuil
```

**Une cuvette locale reçoit le point d’injection.** Après dégrappage, toute excroissance doit rester sous le plan des portées conservées de part et d’autre.

### Q12

#### Solution

**a) Défaut prévisible.** Les cartes de DT8 montrent des surépaisseurs et un refroidissement plus lent au niveau des trois ergots d’ancrage. Le retrait du cœur encore chaud risque de creuser la peau déjà figée. On prévoit des **retassures sur les trois ergots**.

**b) Modification.** On évide le dos de chaque ergot pour ramener la paroi à une épaisseur voisine de celle du corps du palier.

```text
Ergot en coupe          Avant            Après
Face d’appui           ┌───────┐       ┌───────┐
                       │███████│       │███████│
                       │███████│       │█┌───┐█│
                       │███████│       │█│   │█│
Dos de l’ergot         └───────┘       └─┘ ↑ └─┘
                                      alvéole ouverte
```

Le fond continu préserve la face de contact. Les flancs et les congés de raccordement reprennent les efforts de verrouillage. Les alvéoles sont ouvertes et dépouillées dans le sens du démoulage.

### Q13

#### Solution

**Deux oreilles opposées, de type écrou papillon, permettent la rotation manuelle.** Elles font saillie du côté accessible, à l’opposé du tourillon, et laissent libre le clip du circuit imprimé.

```text
Face extérieure                       Profil d’une oreille
      ↑ effort                          │
  ┌───┴───┐    axe    ┌───────┐         ├──────────┐
  │   ════╪─────○─────╪════   │   bride ├──────┬───┘
  └───────┘           └───┬───┘         │    /   nervure
                   effort ↓             │  /
                                        │/
```

Les efforts tangentiels opposés créent un couple autour de l’axe. Une nervure de renfort et un congé au pied de chaque oreille limitent la flexion sans créer de massif. Les parois minces et dépouillées se démoulent axialement.

### Q14

#### Solution

Sur la coupe du DR5, le plan de joint passe par la face de la bride tournée vers le tourillon. **La partie mobile (PM) est à gauche, la partie fixe (PF) à droite.** La légende suivante s’applique aux deux perspectives.

| Vue du DR5 | Orange · PM | Bleu · PF |
|---|---|---|
| Côté creux, avec le clip | Face arrière et chant de la bride, évidement et nervures, dos des ergots accessibles par les encoches, extérieur du crochet et dessous de la languette | Dessus de la languette sous le crochet, accessible par la fenêtre, parties visibles du corps côté tourillon |
| Côté tourillon | Intérieur de l’alésage de 4 mm, chant de la bride, retours visibles dans les encoches | Extérieur du tourillon de 7 mm et sa face d’extrémité, épaulement, face d’appui de la bride, faces des ergots tournées vers le tourillon |

La broche qui traverse le tourillon appartient à la PM. La lame qui forme le dessous du bec du crochet vient de la PF par l’ouverture rectangulaire.

### Q15

#### Solution

**Moule à deux parties avec seuil capillaire au plan de joint.** La coupe représente une empreinte. La PM porte l’éjection, la PF reçoit la buse.

```text
Coupe A-A de principe         joint
PM                              │            PF
            insert d’ergot ────►│  empreinte extérieure
Éjecteur ── à travers le noyau ►│  ┌── tourillon ─────┐
            broche axiale ──────┼──┼──── Ø 4 ────────►│
            noyau du creux      │  └──────────────────┘
        dessus de la languette ◄┼── insert par la fenêtre
Éjecteur →               bride  │
                              ▲ │
              seuil capillaire  │
                              ↑ │
                          canal │
Arrache-carotte ──────────────► ● ◄── carotte ◄── buse
                                │
```

```text
Vue de face, côté PM         Plan de la grappe
            I
      E     e     E             (1)       (2)
         e  B  e                   \     /
     I            I                 \   /
            E                         ●
            ↑                       /   \
          seuil                    /     \
            │                   (3)       (4)
            ●
```

Sur la vue de face, **B** désigne la broche centrale qui forme le trou traversant et **I** les trois inserts passant par les encoches pour former les retours des ergots. Une lame venant de la PF par la fenêtre libère le dessous du bec du crochet au démoulage. Les trois éjecteurs **E** portent sur la bride, les trois **e** sur le fond du corps. Ils évitent la languette flexible et l’alésage. Le point noir repère l’axe commun de l’injection et de l’arrache-carotte.

Depuis la buse, la carotte alimente quatre canaux de même longueur. Chaque canal rejoint la bride par un seuil capillaire. À l’ouverture, l’arrache-carotte retient le réseau côté mobile. Le palier reste sur le noyau et la broche. Les éjecteurs le dégagent axialement et l’éjection centrale libère la carotte.

## Activité 6 — Valider le choix du moyen de production

### Q16

#### Solution

Une fermeture donne quatre paliers de volume unitaire $V_p$ égal à 1,73 cm³. La projection de chacun est assimilée à une couronne de diamètres extérieur $D$ de 27 mm et intérieur $d$ de 4 mm.

| Poste | Expression | Valeur |
|---|---|---:|
| Quatre paliers | $V=4V_p$ | 6,92 cm³ |
| Alimentation | $V_a=0{,}25V$ | 1,73 cm³ |
| **Volume total** | $V_{\mathrm{tm}}=V+V_a$ | **8,65 cm³** |
| Surface projetée des quatre paliers | $S=4\pi(D^2-d^2)/4$ | 2 240 mm² |
| Surface projetée de l’alimentation | $S_a=0{,}20S$ | 448 mm² |
| **Surface totale** | $S_t=S+S_a$ | **2 688 mm²** |
| **Force minimale de fermeture** | $F_{\mathrm{fm}}=S_t P_{\mathrm{inj}}$ | **228 480 N** |

Les surfaces sont arrondies au millimètre carré. La pression de 85 MPa vaut 85 N/mm².

$$
\begin{aligned}
S&=\pi(27^2-4^2)\ \mathrm{mm^2} \\
&\simeq 2\,240\ \mathrm{mm^2} \\
F_{\mathrm{fm}}&\simeq 2\,688\times85\ \mathrm{N} \\
&\simeq\boxed{228{,}48\ \mathrm{kN}}
\end{aligned}
$$

### Q17

#### Solution

Les 1 250 bar de pression maximale de la presse correspondent à 125 MPa.

| Critère | Besoin pour la grappe | Capacité de la presse | Écart disponible |
|---|---:|---:|---:|
| Volume injectable | 8,65 cm³ | 54 cm³ | 45,35 cm³ |
| Force de fermeture | 228,48 kN | 250 kN | 21,52 kN |
| Pression d’injection | 85 MPa | 125 MPa | 40 MPa |

**L’Arburg 220S peut produire la grappe de quatre paliers selon les trois critères demandés.** La force de fermeture est la capacité la plus sollicitée.

## Activité 7 — Estimer les coûts de production

### Q18

#### Solution

Il faut deux paliers pour chacune des 500 000 imprimantes, soit 1 000 000 de pièces. On produit quatre paliers par fermeture et 40 000 pièces par lancement.

$$
\begin{aligned}
N&=\frac{2\times500\,000}{4} \\
&=250\,000 \\
N_l&=\frac{40\,000}{4} \\
&=10\,000
\end{aligned}
$$

La série comprend donc 25 lancements. Le cycle de 14 s de DT11 représente 3,5 s par palier, soit environ 0,000972 h.

La masse volumique $\rho$ vaut 1,420 g/cm³. Le prix de 6 000 €/t donne un prix $p_{\mathrm{kg}}$ de 6 €/kg. On inclut le réseau d’alimentation dans la masse de la grappe.

$$
\begin{aligned}
m_g&=\rho V_{\mathrm{tm}} \\
&=1{,}420\times8{,}65\ \mathrm{g} \\
&=12{,}283\ \mathrm{g} \\
&=0{,}012283\ \mathrm{kg} \\
C_m&=\frac{m_g p_{\mathrm{kg}}}{4} \\
&=\frac{0{,}012283\times6}{4}\ \mathrm{EUR} \\
&=0{,}0184245\ \mathrm{EUR}
\end{aligned}
$$

| Donnée du DR6 | Valeur |
|---|---:|
| Investissement d’outillage $I_0$ | 14 300 € |
| Entretien $E$ | 1 500 € |
| Nombre total de fermetures $N$ | 250 000 |
| Frais par lancement $F_{\mathrm{la}}$ | 150 € |
| Fermetures par lancement $N_l$ | 10 000 |
| Temps machine imputé à un palier $t$ | 3,5 s |
| Taux horaire $T_H$ | 30 €/h |
| Masse injectée par grappe | 0,012283 kg |
| Prix de la matière | 6 €/kg |
| Coût matière par palier $C_m$ | 0,0184245 € |

### Q19

#### Solution

**Application de la formule de DT10.** On divise le temps $t$ donné en secondes par 3 600 pour obtenir des heures. Le coût calculé vaut

$$
\begin{aligned}
C_{\mathrm{DT}}&=\frac{I_0+E}{N}+\frac{F_{\mathrm{la}}}{N_l}+\frac{t}{3\,600}T_H+C_m \\
&=\frac{15\,800}{250\,000}+\frac{150}{10\,000}+\frac{3{,}5}{3\,600}\times30+0{,}0184245 \\
&\simeq\boxed{0{,}1258\ \mathrm{EUR}}
\end{aligned}
$$

**Contrôle du coût par palier.** Les deux premières fractions donnent des frais par fermeture. Elles concernent quatre paliers, alors que le temps et la matière sont déjà ramenés à une pièce. La répartition sur les pièces produites donne

$$
\begin{aligned}
C_{\mathrm{palier}}&=\frac{I_0+E}{4N}+\frac{F_{\mathrm{la}}}{4N_l}+\frac{t}{3\,600}T_H+C_m \\
&=\frac{15\,800}{1\,000\,000}+\frac{150}{40\,000}+\frac{3{,}5}{3\,600}\times30+0{,}0184245 \\
&\simeq\boxed{0{,}06714\ \mathrm{EUR}}
\end{aligned}
$$

**Le plafond de 0,20 € par palier est respecté dans les deux calculs.**

## Bilan

Le verrouillage au quart de tour assure le montage du frein par une seule face. Pour la roue de traction, le clip intégré serait le moins cher sur dix ans, mais le délai imposé conduit au rivet sapin. Le POM convient aux roues sous réserve du choix de la nuance.

Le jeu axial nominal de 0,40 mm convient. La dispersion cumulée nécessite en revanche une maîtrise supplémentaire des cotes. Le palier à ergots évidés peut être injecté par quatre sur la presse étudiée pour un coût inférieur au plafond fixé.
