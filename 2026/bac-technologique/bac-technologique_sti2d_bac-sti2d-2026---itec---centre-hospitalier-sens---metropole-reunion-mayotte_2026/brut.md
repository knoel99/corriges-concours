# Bac technologique STI2D — Bac STI2D 2026 - ITEC - Centre Hospitalier Sens - Métropole Réunion Mayotte 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/52f931dac68c4983fbff819102cc39ef3d77a67d#diff-9dcd1afbd8f29b6ae71cf6bfc23f4007679a7bbd5081fa4bde11767f87d747c8) |

## Présentation du sujet

L’épreuve de 3 h 30 porte sur l’hélistation aménagée sur le toit de l’extension du centre hospitalier de Sens. La partie commune (2 h 30, 14 points) traite du bruit, du balisage, de l’identification radio et de l’autonomie du dispositif Hélilock. La partie spécifique ITEC (1 h, 6 points) étudie les liaisons du mécanisme de serrage, le choix du moteur et la résistance de la vis. Les deux parties sont indépendantes et se composent sur des copies séparées.

## Partie commune

## Partie 1 — Quelle trajectoire doit suivre l’hélicoptère pour limiter les nuisances sonores causées aux riverains ?

### Q1.1

#### Solution

- **Pilier environnemental.** Le tri des déchets de chantier facilite leur valorisation et la réduction des consommations d’eau et d’énergie préserve les ressources.
- **Pilier social.** La charte exige la sécurité des ouvriers et l’accessibilité des installations pour les usagers.
- **Pilier économique.** L’optimisation des ressources et le choix de matériaux durables réduisent les besoins d’entretien et de renouvellement à long terme.

### Q1.2

#### Solution

Le besoin fondamental est **d’assurer le service médical d’urgence en permettant aux hélicoptères médicalisés d’atterrir et de décoller à l’hôpital pour transférer rapidement les patients, en sécurité**.

| Emplacement sur le DR1 | Élément à inscrire |
| --- | --- |
| Ovale central, avec le point d’extension | **N° 1 — Assurer le service médical d’urgence** |
| Ovale supérieur gauche, relié au patient | **N° 2 — Accueillir les patients** |
| Ovale inférieur, au-dessus des deux cas de sécurisation | **N° 3 — Assurer la sécurité** |

### Q1.3

#### Solution

La nuisance principale est **le bruit produit par les rotors et la motorisation** lors du survol, de l’approche, de l’atterrissage et du décollage. Les rotations peuvent également gêner les riverains la nuit.

### Q1.4

#### Solution

| Trajectoire | Niveau du DT1 | Bilan |
| --- | --- | --- |
| A | 81 dB | L’approche est dégagée et évite la zone résidentielle. Elle survole l’école et la maison de retraite, soit environ 330 personnes sensibles. |
| B | 79 dB | Le trajet est direct et court. Il survole une zone dense d’environ 500 habitations, avec une gêne possible en soirée et la nuit. |
| C | 75 dB | Le survol concerne surtout la zone commerciale. Le trajet évite le survol des zones sensibles et suit le vent dominant. Il est un peu plus long et passe relativement près de l’école. |

**La trajectoire C est à retenir.** Elle donne le niveau sonore le plus faible et expose principalement une zone d’activités.

### Q1.5

#### Solution

Le niveau mesuré de **65 dB** se situe dans la zone **« fatigue »** du DT2, sous le seuil de haut risque de 85 dB indiqué par l’échelle. Les passages répétés peuvent gêner le repos et fatiguer les riverains, en particulier lorsque les rotations ont lieu la nuit.

## Partie 2 — Comment la sécurité des usagers de la plateforme de l’héliport est assurée tout en réduisant son impact énergétique ?

### Q2.1

#### Solution

- Les **projecteurs à LED** éclairent l’aire de prise de contact et d’envol. Le pilote peut apprécier l’état de la surface et repérer un obstacle, de la neige ou du sable, sans être ébloui.
- Les **balises vertes, fixes et omnidirectionnelles** matérialisent le pourtour de cette aire et repèrent la zone d’atterrissage et de décollage.

### Q2.2

#### Solution

Le périmètre $L$ de la zone circulaire de rayon $r$ vaut

$$L=2\pi r$$

$$\boxed{L\approx 61{,}6\ \mathrm{m}}$$

Avec $N$ balises autour d’un cercle, il y a $N$ intervalles. Pour limiter chaque intervalle à 3 m et respecter le minimum de 10 balises, il faut

$$N_{\min}=\max\left(10,\left\lceil\frac{L}{3\ \mathrm{m}}\right\rceil\right)$$

$$\boxed{N_{\min}=21\ \text{balises}}$$

### Q2.3

#### Solution

Pour 26 balises régulièrement espacées, la distance le long du périmètre entre deux balises vaut

$$d=\frac{L}{26}$$

$$d\approx 2{,}37\ \mathrm{m}$$

Les **26 balises** sont en nombre suffisant et, avec cette répartition, l’intervalle est inférieur à 3 m. Les **6 projecteurs** atteignent le minimum du DT3. **Les deux minima sont satisfaits.** La vérification des espacements réels nécessite de mesurer chaque intervalle sur l’implantation.

### Q2.4

#### Solution

En additionnant les puissances unitaires des balises et des projecteurs du DT4, on obtient la puissance maximale de l’éclairage.

$$P_{\max}=26P_{\text{balise}}+6P_{\text{projecteur}}$$

$$P_{\max}=26\times 10\ \mathrm{W}+6\times 45\ \mathrm{W}$$

$$P_{\max}=0{,}530\ \mathrm{kW}$$

Sur 365 nuits, la durée annuelle à pleine puissance vaut 2 920 h.

$$E_{100}=P_{\max}t_{100}$$

$$\boxed{E_{100}=1\,547{,}6\ \mathrm{kWh}}$$

### Q2.5

#### Solution

Le pilotage ramène la puissance moyenne à un quart de la puissance maximale.

$$P_{25}=0{,}25P_{\max}$$

$$P_{25}=0{,}1325\ \mathrm{kW}$$

Sur 365 nuits à 3 h par nuit, la durée annuelle vaut 1 095 h.

$$E_{25}=P_{25}t_{25}$$

$$\boxed{E_{25}\approx 145{,}1\ \mathrm{kWh}}$$

### Q2.6

#### Solution

$$\Delta E=E_{100}-E_{25}$$

$$\Delta E\approx 1\,402{,}5\ \mathrm{kWh}$$

Avec un prix unitaire $c$ de 0,20 € par kWh, l’économie annuelle est

$$\Delta C=c\,\Delta E$$

$$\boxed{\Delta C\approx 280{,}50\ \text{euros}}$$

### Q2.7

#### Solution

**Les balises délimitent l’aire et les projecteurs rendent les obstacles visibles**, ce qui sécurise les manœuvres, notamment la nuit. Le pilotage à distance permet d’ajuster l’éclairage en fonction du besoin. Le passage à **25 % de puissance moyenne pendant 3 h au lieu de 8 h à pleine puissance** réduit la consommation annuelle d’environ **90,6 %**.

## Partie 3 — Comment identifier l’hélicoptère pour lui permettre d’accéder à l’hélistation en toute sécurité ?

### Q3.1

#### Solution

D’après le DT6, dans chaque intervalle du DR2, les oscillations serrées correspondent à **0** (29 kHz) et les oscillations espacées à **1** (9 kHz). La lecture de gauche à droite donne les cases suivantes.

| Mot transmis | Start | b₀ | b₁ | b₂ | b₃ | b₄ | b₅ | b₆ | b₇ | Stop |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 |
| 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |

### Q3.2

#### Solution

On retire les bits de start et de stop, puis on écrit chaque octet du poids fort $b_7$ au poids faible $b_0$. Les deux octets gardent leur ordre d’arrivée dans le DR3.

| Octet | Bits reçus dans l’ordre $b_0$ à $b_7$ | Bits à inscrire dans le DR3 |
| --- | --- | --- |
| 1 | `00010010` | **`01001000`** |
| 2 | `10000010` | **`01000001`** |

### Q3.3

#### Solution

On convertit chaque groupe de quatre bits en un chiffre hexadécimal, puis on lit le caractère correspondant dans le DT7.

| Octet regroupé | Hexadécimal | Caractère ASCII |
| --- | --- | --- |
| `0100 1000` | `48` | **H** |
| `0100 0001` | `41` | **A** |

Dans le DR4, on inscrit **`4 8 4 1`** dans les cases hexadécimales et **F-HAGE** dans les cases de l’immatriculation.

### Q3.4

#### Solution

**L’hélicoptère est admissible selon le critère de catégorie du sujet.** Le préfixe **F-H** de F-HAGE désigne un aéronef civil certifié selon le DT5. Ce document réserve toutefois l’héliport aux hélicoptères de la sécurité civile et de la gendarmerie. **L’immatriculation seule ne permet donc pas de confirmer l’autorisation d’atterrir.** Il reste à authentifier l’appareil et à vérifier son appartenance à l’un de ces deux services.

## Partie 4 — La batterie du système Hélilock est-elle suffisamment dimensionnée ?

### Q4.1

#### Solution

Dans le DR5, de l’entrée vers les mors, les blocs sont **Alimenter / Stocker → Distribuer → Convertir → Transmettre**. Le dernier bloc est déjà indiqué sur le document.

### Q4.2

#### Solution

| Fonction | Solution technique du DR5 |
| --- | --- |
| Alimenter / Stocker | **Batterie 24 V** |
| Distribuer | **Carte de commande** |
| Convertir | **Moteur électrique** |
| Transmettre | **Système vis–écrous qui déplace les mors** |

### Q4.3

#### Solution

- De la **batterie à la carte de commande**, puis de la **carte au moteur** ($P_1$), le flux est **électrique**.
- Du **moteur à la vis** ($P_2$), le flux est **mécanique de rotation**, caractérisé par le couple $C_2$ et la vitesse angulaire $\omega_2$.
- Vers les **mors** ($P_3$), le flux est **mécanique de translation**, caractérisé par une force et une vitesse linéaire pour chaque mors.

### Q4.4

#### Solution

La relation entre vitesse de translation et vitesse de rotation donnée par le sujet conduit à

$$\omega_2=\frac{2\pi v}{p}$$

$$\omega_2=\frac{2\pi\times 0{,}01}{0{,}004}\ \mathrm{rad\cdot s^{-1}}$$

$$\boxed{\omega_2\approx 15{,}7\ \mathrm{rad\cdot s^{-1}}}$$

### Q4.5

#### Solution

La puissance mécanique de rotation en sortie du moteur vaut

$$P_2=C_2\omega_2$$

$$P_2\approx 7{,}3\times 15{,}708\ \mathrm{W}$$

$$\boxed{P_2\approx 115\ \mathrm{W}}$$

### Q4.6

#### Solution

Le rendement de la transmission est le rapport de la puissance de translation des mors à la puissance de rotation de la vis.

$$\eta_3=\frac{P_3}{P_2}$$

$$\eta_3\approx\frac{40}{114{,}67}$$

$$\boxed{\eta_3\approx 0{,}35}$$

### Q4.7

#### Solution

Les trois étages de la chaîne de puissance ont des rendements qui se multiplient.

$$\eta=\eta_1\eta_2\eta_3$$

$$\eta=0{,}95\times 0{,}90\times 0{,}35$$

$$\boxed{\eta\approx 0{,}30}$$

### Q4.8

#### Solution

On prend les 60 Wh par cycle comme énergie utile au mécanisme pour appliquer le rendement fourni dans l’étude. Pour 20 cycles, avec $e$ l’énergie utile par cycle, on obtient

$$E_{\text{utile},20}=20e$$

$$E_{\text{utile},20}=1\,200\ \mathrm{Wh}$$

L’énergie que doivent fournir les batteries est donc

$$E_{\text{batteries},20}=\frac{E_{\text{utile},20}}{\eta}$$

$$\boxed{E_{\text{batteries},20}=4\,000\ \mathrm{Wh}}$$

Si « consomme 60 Wh » désigne l’énergie déjà prélevée sur les batteries par cycle, les 20 cycles demandent **1 200 Wh aux batteries**. Diviser cette valeur par le rendement compterait deux fois les pertes.

### Q4.9

#### Solution

Pour 60 Wh utiles par cycle, on retient le besoin de 4 000 Wh aux batteries. Si $E_{\text{bat}}$ désigne l’énergie disponible d’une batterie, le nombre minimal est le plus petit entier supérieur ou égal au rapport des énergies.

$$N_{\min}=\left\lceil\frac{E_{\text{batteries},20}}{E_{\text{bat}}}\right\rceil$$

$$N_{\min}=\left\lceil\frac{4\,000}{960}\right\rceil$$

$$\boxed{N_{\min}=5\ \text{batteries}}$$

Les **6 batteries** fournissent ensemble **5 760 Wh**, soit 1 760 Wh de plus que le besoin calculé. **Le parc est suffisamment dimensionné pour 20 cycles selon le bilan énergétique.**

Si les 60 Wh sont mesurés à la batterie, le rapport $1\,200/960=1{,}25$ donne un minimum de **2 batteries**. Les six batteries suffisent donc dans les deux cas.

## Partie spécifique — Innovation technologique et éco-conception

## Partie A — Comment modéliser le système Hélilock afin de représenter les mouvements et les liaisons entre ses composants, et vérifier la transformation du mouvement de rotation du moteur en mouvement de translation symétrique des mors ?

### QA.1

#### Solution

| Classe | Éléments associés à reporter sur le DRS1 | Rôle fonctionnel |
| --- | --- | --- |
| **E0** | Châssis (11), support moteur (12), corps du moteur (1), corps des paliers (10) et éléments de guidage (8 et 9, pris fixes selon le DTS1). | Constituer le bâti, tenir la vis et porter les guidages. |
| **E1** | Arbre tournant du moteur (1), accouplement (2) et vis trapézoïdale (3). | Entraîner la vis en rotation. |
| **E2** | Noix gauche (4) solidaire du mors gauche (6). | Traduire la rotation de la vis en déplacement du mors gauche. |
| **E3** | Noix droite (5) solidaire du mors droit (7). | Traduire la rotation de la vis en déplacement du mors droit. |
| **E4** | Patin d’hélicoptère. | Constituer l’élément extérieur à immobiliser. |

### QA.2

#### Solution

| Liaison entre classes | Nature des surfaces de contact à reporter sur le DRS2 |
| --- | --- |
| **E0–E1** | Portées cylindriques dans les paliers BK12/BF12 avec maintien axial de la vis. |
| **E1–E2** | Flancs du filetage trapézoïdal gauche (LH). |
| **E1–E3** | Flancs du filetage trapézoïdal droit (RH). |
| **E0–E2** | Guidage du chariot gauche sur les surfaces cylindriques des deux rails parallèles à $x$. |
| **E0–E3** | Guidage du chariot droit sur les surfaces cylindriques des deux rails parallèles à $x$. |
| **E2–E4** | Contact linéaire entre le V du mors gauche et le cylindre du patin. |
| **E3–E4** | Contact linéaire entre le V du mors droit et le cylindre du patin. |

### QA.3

#### Solution

| Liaison | Translations à cocher | Rotations à cocher | Type de liaison |
| --- | --- | --- | --- |
| E0–E1 | Aucune | $R_x$ | **Pivot d’axe $x$** |
| E1–E2 | $T_x$ | $R_x$ | **Hélicoïdale d’axe $x$, LH** |
| E1–E3 | $T_x$ | $R_x$ | **Hélicoïdale d’axe $x$, RH** |
| E0–E2 | $T_x$ | Aucune | **Glissière d’axe $x$** |
| E0–E3 | $T_x$ | Aucune | **Glissière d’axe $x$** |
| E2–E4 | 0 (non permanent) | 0 (non permanent) | **Appui linéaire de serrage** |
| E3–E4 | 0 (non permanent) | 0 (non permanent) | **Appui linéaire de serrage** |

Dans chaque liaison hélicoïdale, $T_x$ et $R_x$ sont liées par le pas du filetage. Le DRS2 indique « 0 (non permanent) » pour les appuis mors–patin, qui correspondent à l’état serré du modèle.

### QA.4

#### Solution

Graphe des liaisons, toutes les liaisons de guidage et d’entraînement étant d’axe $x$.

```text
                                  E4
        ┌─────────────────────────┴─────────────────────────┐
  appui linéaire                                      appui linéaire
        │                                                   │
        E2 ─── hélicoïdale LH ─── E1 ─── hélicoïdale RH ─── E3
        │                         │                         │
    glissière                   pivot                   glissière
        │                         │                         │
        └──────────────────────── E0 ───────────────────────┘
```

Les deux arêtes vers E4 représentent les contacts temporaires lors du serrage.

### QA.5

#### Solution

Sur le DRS3, la **ligne horizontale du milieu** représente la **vis E1** et la **ligne du bas** représente le **bâti E0**. Placer les symboles du DTS3 aux emplacements suivants.

| Emplacement sur le DRS3 | Symbole à placer |
| --- | --- |
| Sur la vis, sous le mors gauche E2 | Hélicoïdale $x$ (filetage LH, entre E1 et E2) |
| Sur la vis, sous le mors droit E3 | Hélicoïdale $x$ (filetage RH, entre E1 et E3) |
| Sur la vis, près du moteur, vers le bâti | Pivot $x$ (entre E1 et E0) |
| Sur le bâti, sous E2 et sous E3 | Une glissière $x$ pour chaque mors (entre E0 et E2, puis entre E0 et E3) |

```text
                  E4
          ┌──────⟨○⟩──────┐
          │ E2         E3 │
       ┌──┴──┐         ┌──┴──┐           ┌─────┐
E1 ────┤~~~~~├─────────┤~~~~~├─────────┼─┼─────┼─┼── Moteur
       └──┬──┘         └──┬──┘           └──┬──┘
          │               │                 │
       ┌──┴──┐         ┌──┴──┐              │
E0 ────┤     ├─────────┤     ├──────────────┘
       └─────┘         └─────┘
```

L’arbre du **moteur** entraîne la **vis E1** par l’accouplement. La vis entraîne chaque **noix**, solidaire de son **mors** E2 ou E3. Les deux V s’appuient sur le **patin E4** lorsque les mors se referment.

### QA.6

#### Solution

La vis tourne d’un seul bloc et les guidages empêchent les noix de tourner avec elle. Les filetages LH et RH ont des pas de même valeur, $p=4\ \mathrm{mm}$, et de sens opposés. Pour $n$ tours comptés dans le sens du serrage et un axe $x$ orienté de gauche à droite,

$$\Delta x_{E2}=pn$$

$$\Delta x_{E3}=-pn$$

**Chaque tour fait avancer chaque mors de 4 mm vers le centre et réduit l’écartement de 8 mm.** En inversant la rotation, les mors s’écartent de façon symétrique.

### QA.7

#### Solution

**Oui, le système réalise un serrage symétrique.** Une même rotation de la vis impose aux deux mors des translations simultanées, opposées et de même amplitude. Le milieu entre les mors reste fixe, ce qui maintient le serrage centré sur le patin lorsque les mors sont positionnés symétriquement au départ.

## Partie B — Comment vérifier que les éléments mécaniques du système sont correctement dimensionnés pour assurer le maintien des patins de l’hélicoptère ?

### QB.1

#### Solution

La figure de la partie B montre un effort dirigé vers l’extérieur sur le mors droit. Par symétrie, l’effort sur le mors gauche est de sens opposé. Les noix transmettent ces efforts suivant l’axe $x$ et tirent de part et d’autre du tronçon de vis qui les relie. **Ce tronçon est sollicité en traction axiale.** La vis est aussi sollicitée en torsion lorsqu’elle transmet le couple d’entraînement. Le DRS4 porte sur la contrainte axiale.

### QB.2

#### Solution

Le DRS4 assimile la vis à une section circulaire de diamètre nominal $D$.

$$S=\frac{\pi D^2}{4}$$

$$\boxed{S\approx 201{,}1\ \mathrm{mm^2}}$$

L’effort axial dans le tronçon entre les noix a pour valeur $F$. L’unité $\mathrm{N/mm^2}$ correspond au MPa.

$$\sigma=\frac{F}{S}$$

$$\sigma\approx \frac{2\,000}{201{,}06}\ \mathrm{MPa}$$

$$\boxed{\sigma\approx 9{,}95\ \mathrm{MPa}}$$

### QB.3

#### Solution

Chaque mors se déplace à la vitesse de norme $v$ et fournit une force de norme $F$ suivant son mouvement. La puissance utile du système est la somme des puissances fournies par les deux mors.

$$P_{\text{utile}}=2Fv$$

$$P_{\text{utile}}=2\times 2\,000\times 0{,}01\ \mathrm{W}$$

$$\boxed{P_{\text{utile}}=40\ \mathrm{W}}$$

### QB.4

#### Solution

Le DTS4 donne le couple correspondant au serrage par un mors. Avec le pas $p$ en mètres et le rendement $\eta_{\text{vis–noix}}$ de 0,35,

$$C_{\text{un mors}}=\frac{Fp}{2\pi\eta_{\text{vis–noix}}}$$

$$\boxed{C_{\text{un mors}}\approx 3{,}64\ \mathrm{N\cdot m}}$$

Les deux mors chargent simultanément la même vis. Les deux couples résistants s’ajoutent, puisque la vis doit fournir la puissance calculée à la question B.3.

$$C_{\text{moteur}}=2C_{\text{un mors}}$$

$$\boxed{C_{\text{moteur}}\approx 7{,}28\ \mathrm{N\cdot m}}$$

### QB.5

#### Solution

Pour entraîner les deux mors, il faut un couple admissible d’au moins 7,28 N·m. **Le FY56ED420A (8,00 N·m)** est le modèle du DTS5 qui satisfait ce critère, avec une marge d’environ 0,72 N·m. Pour la seule charge d’un mors (3,64 N·m), le premier modèle suffisant serait le FY56EC350A (4,40 N·m).

### QB.6

#### Solution

Le coefficient de sécurité réel demandé sur le DRS4 est le rapport entre la limite élastique de l’acier et la contrainte axiale calculée.

$$S_{\text{réel}}=\frac{R_e}{\sigma}$$

$$S_{\text{réel}}\approx\frac{350}{9{,}95}$$

$$\boxed{S_{\text{réel}}\approx 35{,}2}$$

Ce coefficient est supérieur à 3. **La vis satisfait le critère de résistance axiale du DRS4** sur la section nominale retenue.

## Bilan

La trajectoire C limite l’exposition au bruit. Le balisage respecte les minima du DT3 et son pilotage économise environ 1 403 kWh par an. L’immatriculation décodée est **F-HAGE**. Avec 60 Wh utiles par cycle, l’Hélilock exige **5 batteries au minimum** pour 20 cycles, pour 6 installées. Les filetages opposés réalisent le serrage symétrique. Le **FY56ED420A** couvre le couple calculé pour les deux mors et la vis satisfait le contrôle axial demandé.
