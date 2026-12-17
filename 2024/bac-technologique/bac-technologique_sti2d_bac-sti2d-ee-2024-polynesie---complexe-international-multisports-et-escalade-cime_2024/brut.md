# Bac technologique STI2D — Bac STI2D EE 2024 Polynésie - Complexe International Multisports et Escalade CIME 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/964aea2b0dc2c3ce513dabad2fe2cd9ffd0cc813#diff-667740dade67d8c1ad351ff046a0cf458438a9df3886f2cfbdf3bff7e7ca0368) |

## Présentation du sujet

Épreuve écrite d'enseignement de spécialité « Ingénierie, innovation et développement durable » du baccalauréat STI2D, spécialité Énergies et environnement (EE), session 2024, Polynésie (sujet 24-2D2IDEEPO1, 4 heures, calculatrice autorisée). Le support est le Complexe International Multisports et Escalade (CIME), construit par le département de l'Aube sur la Technopole de l'Aube en Champagne, à Troyes, dans le sillage des Jeux olympiques et paralympiques de Paris 2024.

- **Partie commune (12 points, 2 h 30 indicatives)**, cinq parties indépendantes et 27 questions : développement durable et comparaison d'un car et de vans électriques (Q1.1 à Q1.6) ; choix du matériau d'un poteau (Q2.1 à Q2.6) ; renouvellement d'air par la centrale de traitement d'air (Q3.1 à Q3.5) ; plancher lumineux à rubans DEL (Q4.1 à Q4.5) ; réseau informatique (Q5.1 à Q5.5).
- **Partie spécifique EE (8 points, 1 h 30 indicatives)**, 15 questions sur le fauteuil roulant électrique de foot fauteuil : énergie de la batterie et choix du motoréducteur (QA.1 à QA.8), réglage du hacheur (QB.1 à QB.3), recharge pendant un tournoi (QC.1 à QC.4).

Les documents réponses (DR1 à DR6, DRS1 et DRS2) sont rendus sous forme de tableaux. Les valeurs lues sur les figures (modèle multiphysique DTS2, diagramme des exigences DTS3, schéma du réseau DT12, trame DT13, schéma structurel DT10) sont rappelées là où elles servent.

## Partie commune · 12 points

## Partie 1 — Comment le projet du complexe sportif « CIME » s'inscrit-il dans une démarche de développement durable ?

### Q1.1
#### Solution

| Pilier | Argument tiré de la mise en situation et du DT1 |
|---|---|
| Environnemental | Construction avec des matériaux à haute performance énergétique et respectueux de l'environnement (ossature en bois lamellé collé) ; approvisionnement en circuits courts, qui réduit le dioxyde de carbone rejeté. |
| Sociétal | Répondre au manque d'équipements de haut niveau adaptés au handisport dans l'Aube : développer et pérenniser la pratique du sport chez les Aubois après les Jeux de Paris 2024, encourager le handisport de haut niveau (aire multisports adaptée, 50 places PMR en tribune, vestiaires accessibles). |
| Économique | L'accueil de stages d'entraînement et de compétitions nationales et internationales dynamise l'économie locale (hébergement, restauration, tourisme) et l'attractivité durable du territoire. |

### Q1.2
#### Solution
Sur la distance $d = 186$ km, la consommation est la consommation aux 100 km multipliée par $d/100$.

$$\begin{aligned}
V_{\text{car}} &= \frac{30{,}5}{100}\times 186 \\
&= 56{,}73\ \text{L}
\end{aligned}$$

$$\begin{aligned}
E_{\text{van}} &= \frac{20{,}8}{100}\times 186 \\
&= 38{,}688\ \text{kWh}
\end{aligned}$$

**Un car consomme environ 56,7 L de gazole et un van électrique environ 38,7 kWh pour un trajet Troyes – Le Bourget.**

### Q1.3
#### Solution
Nombre de véhicules pour transporter 91 personnes, arrondi à l'unité supérieure :

$$\begin{aligned}
\frac{91}{61} &\approx 1{,}49 \\
N_{\text{car}} &= 2
\end{aligned}$$

$$\begin{aligned}
N_{\text{van}} &= \frac{91}{7} \\
&= 13
\end{aligned}$$

**Il faut 2 cars ou 13 vans électriques** (la seconde division tombe juste).

Coût de l'énergie pour le trajet :

$$\begin{aligned}
C_{\text{cars}} &= 2 \times 56{,}73 \times 1{,}9 \\
&\approx 215{,}6\ \text{euros}
\end{aligned}$$

$$\begin{aligned}
C_{\text{vans}} &= 13 \times 38{,}688 \times 0{,}2062 \\
&\approx 103{,}7\ \text{euros}
\end{aligned}$$

**Le trajet coûte environ 215,6 euros en cars et 103,7 euros en vans électriques.**

### Q1.4
#### Solution
Énergie finale consommée par un car par kilomètre (30,5 L aux 100 km, soit 0,305 L/km) :

$$\begin{aligned}
e_{\text{car}} &= 0{,}305 \times 9{,}82 \\
&= 2{,}9951\ \text{kWh}\cdot\text{km}^{-1}
\end{aligned}$$

L'énergie primaire s'obtient en divisant par le rendement de raffinage $\eta = 0{,}94$ :

$$\begin{aligned}
e_{\text{p,car}} &= \frac{e_{\text{car}}}{\eta} \\
&= \frac{2{,}9951}{0{,}94} \\
&\approx 3{,}186\ \text{kWh}_{\text{ep}}\cdot\text{km}^{-1}
\end{aligned}$$

Par passager, véhicule plein (61 places pour le car, 7 pour le van) :

$$\begin{aligned}
e_{\text{p,car/passager}} &= \frac{e_{\text{p,car}}}{61} \\
&\approx 0{,}052\ \text{kWh}_{\text{ep}}\cdot\text{km}^{-1}
\end{aligned}$$

$$\begin{aligned}
e_{\text{p,van/passager}} &= \frac{0{,}71}{7} \\
&\approx 0{,}101\ \text{kWh}_{\text{ep}}\cdot\text{km}^{-1}
\end{aligned}$$

À pleine capacité, le car consomme environ deux fois moins d'énergie primaire par passager que le van électrique. Avec le remplissage réel (91 personnes dans 2 cars), on obtient $2 \times 3{,}186/91 \approx 0{,}070$ kWhep·km⁻¹ par passager en car. **Pour la délégation, le car consomme donc environ 31 % de moins par passager que le van** (0,070 contre 0,101 kWhep·km⁻¹).

### Q1.5
#### Solution
Énergie primaire = nombre de véhicules × consommation primaire par véhicule et par kilomètre × distance.

$$\begin{aligned}
E_{\text{p,cars}} &\approx 2 \times 3{,}186 \times 186 \\
&\approx 1\,185\ \text{kWh}_{\text{ep}}
\end{aligned}$$

$$\begin{aligned}
E_{\text{p,vans}} &= 13 \times 0{,}71 \times 186 \\
&\approx 1\,717\ \text{kWh}_{\text{ep}}
\end{aligned}$$

**Le déplacement de la délégation consomme environ 1 185 kWhep en cars et 1 717 kWhep en vans électriques.**

### Q1.6
#### Solution
Émissions de gaz à effet de serre des deux cars en phase d'utilisation :

$$\begin{aligned}
m_{\text{GES,cars}} &= 2 \times 1\,409 \times 186 \\
&\approx 524\,000\ \text{g} \\
&\approx 524\ \text{kg eq CO}_2
\end{aligned}$$

| Critère (déplacement de la délégation) | 2 cars | 13 vans électriques | Mode avantagé |
|---|---|---|---|
| Coût de l'énergie | 215,6 € | 103,7 € | van (environ deux fois moins cher) |
| Énergie primaire | 1 185 kWhep | 1 717 kWhep | car (environ 31 % de moins) |
| GES en phase d'utilisation | 524 kg eq CO₂ | 0 | van |

**On retient les vans électriques en privilégiant le coût de l'énergie et les émissions de GES en phase d'utilisation.** Leur coût énergétique est environ deux fois plus faible et le tableau du sujet leur attribue des émissions directes nulles. Les deux cars consomment toutefois moins d'énergie primaire que les treize vans. Pour chaque van, le tableau compte 0,71 kWhep par kilomètre pour 0,208 kWh consommé, soit environ 3,4 kWhep par kWh électrique.

Autres facteurs de réduction des impacts du transport :

- le train ou des cars électriques alimentés en électricité peu carbonée à la place des cars au gazole ;
- un meilleur taux de remplissage des véhicules et la mutualisation des trajets entre délégations ;
- l'écoconduite et l'entretien des véhicules (vitesse modérée, pression des pneumatiques) ;
- une électricité de recharge d'origine renouvelable (photovoltaïque sur le site, par exemple) ;
- moins d'allers-retours (hébergement près du site de compétition) ;
- la prise en compte du cycle de vie complet (fabrication des véhicules et des batteries), que la comparaison en phase d'utilisation ignore.

## Partie 2 — Comment choisir, dans une démarche d'éco-conception, les matériaux afin de réduire l'impact environnemental de la construction du bâtiment « CIME » ?

### Q2.1
#### Solution
D'après le DT2, un poteau en bois massif (pin) ne peut pas dépasser 7 m de longueur, alors qu'un poteau en bois lamellé collé peut atteindre 45 m. **Un poteau de 12 m ne peut donc pas être réalisé d'un seul tenant en bois massif : le lamellé collé s'impose.** Il présente en plus une limite élastique un peu plus élevée (32 MPa contre 30 MPa) et une masse volumique plus faible (430 kg·m⁻³ contre 550 kg·m⁻³), donc un poteau plus léger ; son prix au mètre linéaire plus élevé (40 à 90 € contre 30 à 50 €) est la contrepartie de cette faisabilité.

### Q2.2
#### Solution
Pour chaque matériau, $V = S \times L$ avec $L = 12$ m, puis $m = \rho \times V$. La section est convertie en m² (1 mm² = 10⁻⁶ m²). Pour le bois :

$$\begin{aligned}
V_{\text{bois}} &= 0{,}12 \times 12 \\
&= 1{,}44\ \text{m}^3
\end{aligned}$$

$$\begin{aligned}
m_{\text{bois}} &= 430 \times 1{,}44 \\
&= 619{,}2\ \text{kg}
\end{aligned}$$

De même pour l'acier ($S = 0{,}008$ m²) et le béton armé ($S = 0{,}16$ m²) :

$$\begin{aligned}
V_{\text{acier}} &= 0{,}008 \times 12 \\
&= 0{,}096\ \text{m}^3
\end{aligned}$$

$$\begin{aligned}
m_{\text{acier}} &= 7\,850 \times 0{,}096 \\
&= 753{,}6\ \text{kg}
\end{aligned}$$

$$\begin{aligned}
V_{\text{béton}} &= 0{,}16 \times 12 \\
&= 1{,}92\ \text{m}^3
\end{aligned}$$

$$\begin{aligned}
m_{\text{béton}} &= 2\,500 \times 1{,}92 \\
&= 4\,800\ \text{kg}
\end{aligned}$$

DR1 complété (colonne « Contrainte » calculée à la Q2.3) :

| Poteau | Masse volumique (kg·m⁻³) | Section (mm²) | Volume (m³) | Masse (kg) | Contrainte de l'étude (MPa) | Limite élastique (MPa) | Bilan carbone (kg eq CO₂ par tonne) |
|---|---|---|---|---|---|---|---|
| Bois lamellé collé (section rectangulaire) | 430 | 120 000 | 1,44 | 619,2 | 0,214 | 32 | −47,2 |
| Acier de construction (section HEA) | 7 850 | 8 000 | 0,096 | 753,6 | 3,37 | 295 | +2 211 |
| Béton armé ultra haute performance (section rectangulaire) | 2 500 | 160 000 | 1,92 | 4 800 | 0,417 | 60 | +159 |

### Q2.3
#### Solution
La section la plus chargée est la section de pied : elle supporte la charge $F = 19\,600$ N (figure 3) et le poids propre du poteau $P = m\,g$, avec $g = 9{,}81$ m·s⁻². Avec $F$ en N et $S$ en mm², la contrainte est en MPa ($1\ \text{MPa} = 1\ \text{N}\cdot\text{mm}^{-2}$).

$$\sigma = \frac{F + m\,g}{S}$$

$$\begin{aligned}
\sigma_{\text{bois}} &= \frac{19\,600 + 619{,}2 \times 9{,}81}{120\,000} \\
&= \frac{25\,674{,}352}{120\,000} \\
&\approx 0{,}214\ \text{MPa}
\end{aligned}$$

$$\begin{aligned}
\sigma_{\text{acier}} &= \frac{19\,600 + 753{,}6 \times 9{,}81}{8\,000} \\
&= \frac{26\,992{,}816}{8\,000} \\
&\approx 3{,}37\ \text{MPa}
\end{aligned}$$

$$\begin{aligned}
\sigma_{\text{béton}} &= \frac{19\,600 + 4\,800 \times 9{,}81}{160\,000} \\
&= \frac{66\,688}{160\,000} \\
&\approx 0{,}417\ \text{MPa}
\end{aligned}$$

**Contraintes de compression : 0,214 MPa (bois), 3,37 MPa (acier), 0,417 MPa (béton armé).**

### Q2.4
#### Solution
Avec un coefficient de sécurité $s = 2$, la condition de résistance s'écrit :

$$\sigma \le \frac{R_e}{s}$$

| Matériau | Contrainte σ (MPa) | Contrainte admissible $R_e/2$ (MPa) | Condition | Rapport $R_e/\sigma$ |
|---|---|---|---|---|
| Bois lamellé collé | 0,214 | 16 | vérifiée | ≈ 150 |
| Acier de construction | 3,37 | 147,5 | vérifiée | ≈ 87 |
| Béton armé UHP | 0,417 | 30 | vérifiée | ≈ 144 |

**Les trois matériaux résistent largement à la compression étudiée** : chaque contrainte est très inférieure à la contrainte admissible.

La résistance mécanique ne suffit donc pas à départager les matériaux. Le choix d'un poteau dépend aussi :

- de sa masse (charges sur les fondations, transport, manutention et mise en œuvre) ;
- de son impact environnemental (bilan carbone, ressource renouvelable, fin de vie et recyclage) ;
- de son coût et de sa disponibilité (approvisionnement en circuits courts) ;
- de sa tenue au feu, de sa durabilité et de son entretien (corrosion de l'acier, traitement du bois) ;
- de son comportement thermique et de son aspect architectural ;
- du flambement, non étudié ici, qui peut devenir dimensionnant pour un poteau élancé de 12 m.

### Q2.5
#### Solution
Classement de chaque critère (3 points pour le plus performant, 1 pour le moins performant) :

- masse : bois 619,2 kg < acier 753,6 kg < béton 4 800 kg ;
- performances mécaniques (limite élastique) : acier 295 MPa > béton 60 MPa > bois 32 MPa ;
- bilan carbone : bois −47,2 < béton +159 < acier +2 211 kg eq CO₂ par tonne.

DR2 complété :

| Matériau | Masse | Performances mécaniques | Bilan carbone | Total |
|---|---|---|---|---|
| Bois lamellé collé (section rectangulaire) | 3 | 1 | 3 | **7** |
| Acier de construction (section HEA) | 2 | 3 | 1 | 6 |
| Béton armé ultra haute performance (section rectangulaire) | 1 | 2 | 2 | 5 |

Si l'on classe les performances mécaniques par la réserve de résistance dans le cas étudié ($R_e/\sigma$ : bois ≈ 150, béton ≈ 144, acier ≈ 87), le bois obtient 9 points, le béton 5 et l'acier 4 : le bois reste en tête.

### Q2.6
#### Solution
Le bois lamellé collé obtient le meilleur total (7 points sur 9) :

- il est le plus léger (619 kg, près de huit fois moins que le béton armé) ;
- sa limite élastique est la plus faible, mais sa contrainte (0,214 MPa) reste très inférieure à sa contrainte admissible (16 MPa) ;
- c'est le seul matériau à bilan carbone négatif dans le DR1. Le stockage de carbone dans le bois dépasse les émissions comptabilisées.

Rapporté à la masse de chaque poteau, le bilan carbone vaut :

$$\begin{aligned}
B_{\text{bois}} &= -47{,}2 \times 0{,}6192 \\
&\approx -29\ \text{kg eq CO}_2
\end{aligned}$$

$$\begin{aligned}
B_{\text{acier}} &= 2\,211 \times 0{,}7536 \\
&\approx 1\,666\ \text{kg eq CO}_2
\end{aligned}$$

$$\begin{aligned}
B_{\text{béton}} &= 159 \times 4{,}8 \\
&\approx 763\ \text{kg eq CO}_2
\end{aligned}$$

**Le bois lamellé collé est le meilleur compromis masse, performances mécaniques et bilan carbone : le choix du bureau d'étude est justifié**, et il est cohérent avec la démarche environnementale du projet (matériau renouvelable, circuits courts).

## Partie 3 — Comment assurer efficacement le renouvellement d'air dans le bâtiment « CIME » ?

### Q3.1
#### Solution
D'après le DT3 : 25 m³·h⁻¹ par sportif (local sportif autre qu'une piscine) et 18 m³·h⁻¹ par spectateur. Un match oppose deux équipes : on compte les joueurs et les remplaçants des deux équipes (les effectifs handisport, hand fauteuil 5 + 9 et basket fauteuil 5 + 12, donnent les mêmes nombres que le handball 7 + 7 et le basket 5 + 12).

DR3 complété (débits en m³·h⁻¹) :

| Type de sport | Joueurs et remplaçants | Air par joueur | Air pour les joueurs | Spectateurs | Air par spectateur | Air pour les spectateurs | Total |
|---|---|---|---|---|---|---|---|
| Tennis | 2 ou 4 | 25 | 100 | 500 | 18 | 9 000 | 9 100 |
| Basket | 2 × (5 + 12) = 34 | 25 | 850 | 500 | 18 | 9 000 | 9 850 |
| Handball | 2 × (7 + 7) = 28 | 25 | 700 | 500 | 18 | 9 000 | 9 700 |
| Escalade | 4 | 25 | 100 | 3 000 | 18 | 54 000 | 54 100 |

Exemple pour l'escalade :

$$\begin{aligned}
q_{\text{escalade}} &= 4 \times 25 + 3\,000 \times 18 \\
&= 54\,100\ \text{m}^3\cdot\text{h}^{-1}
\end{aligned}$$

**Le volume d'air renouvelé retenu est de 54 100 m³·h⁻¹**, celui du cas le plus défavorable (compétition internationale d'escalade avec 3 000 spectateurs). En ne comptant qu'une équipe pour les sports collectifs, on trouverait 9 425 m³·h⁻¹ (basket) et 9 350 m³·h⁻¹ (handball), sans effet sur la valeur retenue.

### Q3.2
#### Solution
Pour minimiser le nombre de caissons, on choisit le modèle de plus grand débit, le SIE20 (20 000 m³·h⁻¹) :

$$\begin{aligned}
N &= \frac{60\,000}{20\,000} \\
&= 3
\end{aligned}$$

**On installe 3 caissons de filtration SIE20** (2 556 × 940 × 605 mm, 800 W chacun). Le modèle SIE16 en demanderait 4 ($60\,000/16\,000 = 3{,}75$). Le SIE20 correspond aux conduits de 2 550 × 935 mm de section intérieure.

### Q3.3
#### Solution
Chaque caisson est traversé par 20 000 m³·h⁻¹, à travers une section intérieure de 2 550 × 935 mm :

$$\begin{aligned}
q_v &= \frac{20\,000}{3\,600} \\
&\approx 5{,}556\ \text{m}^3\cdot\text{s}^{-1}
\end{aligned}$$

$$\begin{aligned}
S &= 2{,}550 \times 0{,}935 \\
&\approx 2{,}384\ \text{m}^2
\end{aligned}$$

D'après le DT5, $q_v = S \times v$, donc :

$$v = \frac{q_v}{S}$$

$$\begin{aligned}
v &\approx \frac{5{,}556}{2{,}384} \\
&\approx 2{,}33\ \text{m}\cdot\text{s}^{-1}
\end{aligned}$$

Le DT5 limite la vitesse de l'air à 4 m·s⁻¹ dans une salle de sport (et à 6 m·s⁻¹ dans les conduits horizontaux, 5 m·s⁻¹ dans les conduits verticaux). **Avec 2,33 m·s⁻¹ < 4 m·s⁻¹, le bruit lié à la vitesse de l'air est peu susceptible de perturber les rencontres sportives**, y compris pour les sportifs déficients visuels.

### Q3.4
#### Solution
- Les particules de magnésie étudiées mesurent moins de 10 µm. Le DT6 ne garantit la filtration par un filtre PM10 qu'au-dessus de 10 µm. On cherche donc un filtre PM2,5 ou PM1 pour retenir des particules plus fines.
- La perte de charge ne doit pas dépasser 100 Pa : les filtres PM1 (UF7, UG7 : 120 Pa) sont exclus ; les filtres PM2,5 (A7, B7 : 85 Pa) conviennent.
- Le filtre doit occuper la section du caisson, 2 550 × 935 mm, et laisser passer 20 000 m³·h⁻¹ : le A7 (2 550 × 935 × 600 mm, 22 500 m³·h⁻¹) convient ; le B7 (1 250 mm de large, 11 000 m³·h⁻¹) ne couvre que la moitié de la section.

**Référence retenue : filtre A7 (classe ISO 16890 PM2,5, perte de charge initiale 85 Pa), un par caisson, soit 3 filtres.**

### Q3.5
#### Solution
**La centrale de traitement d'air retenue est adaptée au bâtiment « CIME »** :

- 3 caissons SIE20 assurent 60 000 m³·h⁻¹, soit plus que les 54 100 m³·h⁻¹ nécessaires dans le cas le plus défavorable (marge d'environ 11 % pour compenser les pertes de charge), avec le nombre minimal de caissons ;
- La vitesse de l'air, 2,33 m·s⁻¹, reste sous la limite de 4 m·s⁻¹ des salles de sport, ce qui réduit le risque de bruit d'écoulement.
- D'après les seuils simplifiés du DT6, les filtres A7 (PM2,5) retiennent les poussières de magnésie de diamètre supérieur à 2,5 µm et inférieur à 10 µm avec une perte de charge initiale de 85 Pa, inférieure aux 100 Pa admis.

Le DT6 ne garantit pas la rétention des particules de 2,5 µm ou moins. La perte de charge augmente avec l'encrassement des filtres, ce qui impose leur remplacement périodique.

## Partie 4 — Comment matérialiser sur l'aire multisports du bâtiment « CIME » un marquage au sol adapté au handisport ?

### Q4.1
#### Solution
Le marquage lumineux n'affiche que le tracé du sport pratiqué, au lieu de la superposition de lignes de toutes les couleurs d'une salle polyvalente :

- **lisibilité** : aucune confusion entre les tracés pour les sportifs, les arbitres et les spectateurs ; le tracé lumineux est contrasté et visible, ce qui aide les sportifs en fauteuil et les sportifs malvoyants ;
- **polyvalence** : le tracé change à la demande depuis l'interface homme-machine, sans peinture ni adhésif, ce qui permet d'enchaîner rapidement des disciplines différentes (foot, basket, hand et tennis fauteuil) ;
- **confort** : la surface du plancher diffuse la lumière des DEL sans éblouir les sportifs.

### Q4.2
#### Solution
D'après le DT7, le ruban compte 320 DEL par mètre, consomme 8 W par mètre et est vendu en rouleaux de 5 m (découpable tous les 5 cm) ; un bloc d'alimentation fournit au plus 400 W (DT8). Pour une longueur $L$ de ruban :

- nombre de DEL : $N_{\text{DEL}} = 320 \times L$ ;
- nombre de rubans de 5 m : $L/5$, arrondi à l'unité supérieure ;
- puissance : $P = 8 \times L$ ;
- nombre de blocs d'alimentation : $P/400$, arrondi à l'unité supérieure.

Exemple du foot fauteuil ($L = 156$ m) :

$$\begin{aligned}
N_{\text{DEL}} &= 320 \times 156 \\
&= 49\,920
\end{aligned}$$

$$\begin{aligned}
P_{\text{FOOT}} &= 8 \times 156 \\
&= 1\,248\ \text{W}
\end{aligned}$$

$$\begin{aligned}
\frac{1\,248}{400} &= 3{,}12 \\
N_{\text{alim}} &= 4
\end{aligned}$$

Il faut aussi 32 rubans de 5 m puisque $156/5 = 31{,}2$.

DR4 complété :

| Type de sport | Longueur (m) | Nombre de DEL | Nombre de rubans DEL de 5 m | Puissance électrique | Nombre de blocs alimentation 400 W |
|---|---|---|---|---|---|
| Foot fauteuil | 156 | 49 920 | 32 (31,2) | $P_{\text{FOOT}}$ = 1 248 W | 4 (3,12) |
| Basket fauteuil | 258 | 82 560 | 52 (51,6) | $P_{\text{BASKET}}$ = 2 064 W | 6 (5,16) |
| Hand fauteuil | 217 | 69 440 | 44 (43,4) | $P_{\text{HAND}}$ = 1 736 W | 5 (4,34) |
| Tennis fauteuil | 147 | 47 040 | 30 (29,4) | $P_{\text{TENNIS}}$ = 1 176 W | 3 (2,94) |

Le raisonnement en courant donne les mêmes nombres de blocs : par exemple $1\,248/24 = 52$ A pour le foot, soit 4 blocs limités à 16,5 A au secondaire. À 24 V, la limite de courant correspond à $24 \times 16{,}5 = 396$ W par bloc. Même pour le tennis, cas le plus proche de cette limite, trois tronçons de 49 m demandent chacun 392 W.

### Q4.3
#### Solution
D'après le DT10, la sortie « Stop » est reliée à $V_{cc} = 5$ V par la résistance de tirage $R_1 = 10$ kΩ et à la masse par le bouton poussoir « BP Stop ».

- **BP Stop relâché** : l'interrupteur est ouvert ; l'entrée du microcontrôleur n'absorbe pratiquement aucun courant, donc la tension aux bornes de $R_1$ est nulle et $V_{\text{Stop}} = V_{cc}$, soit 5 V.
- **BP Stop appuyé** : l'interrupteur relie la sortie à la masse, donc $V_{\text{Stop}} = 0$ V ; $R_1$ limite alors le courant à $5/10\,000 = 0{,}0005$ A, soit 0,5 mA.

| État du BP Stop | $V_{\text{Stop}}$ | $NL_{\text{Stop}}$ |
|---|---|---|
| Relâché | 5 V | 1 |
| Appuyé | 0 V | 0 |

**Le bouton est câblé en logique active à l'état bas : appuyé, il fournit le niveau logique 0.**

### Q4.4
#### Solution
DR5 complété, d'après l'algorithme du DT11 (losange = test, parallélogramme = action sur une sortie, rectangle = affectation).

Programme principal :

| Case du DR5 | Contenu à inscrire |
|---|---|
| 2ᵉ losange (boucle intérieure) | X = 0 ? (oui : tester les boutons ; non : retour à la boucle infinie « 1 ») |
| 3ᵉ losange | BP Foot appuyé ? |
| 4ᵉ losange | BP Basket appuyé ? |
| 5ᵉ losange | BP Hand appuyé ? |
| 6ᵉ losange | BP Tennis appuyé ? |
| Branche Foot, sous « Allumer la LED Foot » | Allumer les rubans DEL de l'aire de jeux foot fauteuil, puis X = 1 |
| Branche Basket, sous « Allumer la LED Basket » | Allumer les rubans DEL de l'aire de jeux basket fauteuil, puis X = 1 |
| Branche Hand, sous « Allumer la LED Hand » | Allumer les rubans DEL de l'aire de jeux hand fauteuil, puis X = 1 |
| Branche Tennis, sous « Allumer la LED Tennis » | Allumer les rubans DEL de l'aire de jeux tennis fauteuil, puis X = 1 |

Dans chaque branche, le parallélogramme vide reçoit l'allumage des rubans et le rectangle vide l'affectation X = 1. La sortie « non » du 6ᵉ losange rejoint directement la boucle.

Programme d'interruption :

| Case du DR5 | Contenu à inscrire |
|---|---|
| Parallélogramme sous « Éteindre toutes les DELs » | Éteindre les rubans DEL de toutes les aires de jeux handisport |
| Rectangle | X = 0 |

La variable X verrouille le choix : dès qu'un tracé est allumé, X = 1 et les boutons ne sont plus lus ; seul l'appui sur « BP Stop » (interruption) éteint tout et remet X à 0.

### Q4.5
#### Solution
- **Paramètre pour réduire le nombre de blocs d'alimentation** : la puissance linéique du ruban (8 W·m⁻¹). On peut choisir un ruban qui consomme moins par mètre tout en assurant une visibilité suffisante. Une simple baisse de luminosité peut laisser le courant de pointe inchangé. Comme un seul tracé est allumé à la fois, on peut aussi mutualiser les alimentations entre les aires par les relais statiques du DT9 : 6 blocs dimensionnés pour le basket (2 064 W) suffisent alors au lieu de 18 si l'on répartit la charge entre eux.
- **Interface homme-machine plus innovante** : un écran tactile, ou une application sur tablette ou smartphone reliée au réseau (Wi-Fi, ou la console de supervision des automates), qui affiche les tracés disponibles ; une commande vocale ou une programmation horaire selon le planning des rencontres sont d'autres possibilités.

## Partie 5 — Comment le réseau informatique contribue-t-il au fonctionnement des différents systèmes pluritechnologiques du bâtiment « CIME » ?

### Q5.1
#### Solution
Avec le masque 255.255.255.0 (/24), les trois premiers octets désignent le réseau : tous les équipements doivent avoir une adresse de la forme 172.16.3.x, avec x distinct pour chacun et compris entre 1 et 254 (0 désigne le réseau et 255 la diffusion).

| Équipement | Adresse IP proposée | Masque |
|---|---|---|
| Automate dédié au traitement de l'air | 172.16.3.1 | 255.255.255.0 |
| Automate dédié au chauffage | 172.16.3.2 | 255.255.255.0 |
| Automate dédié au plancher lumineux | 172.16.3.3 | 255.255.255.0 |
| Automate dédié à l'éclairage | 172.16.3.4 | 255.255.255.0 |
| Automate dédié au contrôle d'accès au site | 172.16.3.5 | 255.255.255.0 |
| Console de supervision des automates | 172.16.3.100 | 255.255.255.0 |

### Q5.2
#### Solution
Le masque /24 laisse 8 bits pour la partie hôte, soit $2^8 = 256$ adresses, dont deux sont réservées (172.16.3.0 pour le réseau, 172.16.3.255 pour la diffusion). Six adresses sont déjà attribuées :

$$\begin{aligned}
N_{\text{libres}} &= 2^{8} - 2 - 6 \\
&= 248
\end{aligned}$$

**Il reste 248 adresses IP disponibles dans le sous-réseau de gestion des équipements d'automatisation.**

### Q5.3
#### Solution
D'après le DT12, les équipements du sous-réseau sécurité ont pour adresses 172.16.2.1, 172.16.2.2 et 172.16.2.3 (caméras), 172.16.2.100 (console de supervision vidéo) et 172.16.2.200 (serveur de stockage vidéo), avec le masque /24. La partie réseau est 172.16.2 :

- **adresse du sous-réseau sécurité : 172.16.2.0** (bits hôte à 0) ;
- **adresse de diffusion : 172.16.2.255** (bits hôte à 1).

### Q5.4
#### Solution
L'ordinateur du technicien émet la requête « ping » (ICMP type 08, demande d'écho) : il est la **source** de la trame du DT13. Dans la trame Ethernet, l'adresse MAC de destination (octets 0 à 5) précède l'adresse MAC source (octets 6 à 11) ; l'adresse IP source occupe les octets 0x1A à 0x1D.

- **Adresse MAC de l'ordinateur : 54:BF:64:87:72:97** (la destination 34:64:A9:2A:36:BE est l'imprimante).
- **Adresse IP en hexadécimal : AC.10.01.0A**, convertie octet par octet :

| Octet hexadécimal | Calcul | Valeur décimale |
|---|---|---|
| AC | 10 × 16 + 12 | 172 |
| 10 | 1 × 16 + 0 | 16 |
| 01 | 0 × 16 + 1 | 1 |
| 0A | 0 × 16 + 10 | 10 |

**Adresse IP de l'ordinateur du technicien : 172.16.1.10.** La destination AC.10.01.C8 vaut 172.16.1.200 : c'est l'imprimante, dans le même sous-réseau 172.16.1.0/24.

### Q5.5
#### Solution
Sans routeur, deux équipements ne communiquent que s'ils appartiennent au même sous-réseau IP, même s'ils partagent le même segment Ethernet. L'imprimante et l'ordinateur d'accueil sont dans 172.16.1.0/24, le serveur de stockage vidéo et la console de supervision vidéo dans 172.16.2.0/24, l'automate de l'éclairage et la console de supervision des automates dans 172.16.3.0/24.

DR6 complété :

| Matrice de communication | Ordinateur - Accueil | Console de supervision vidéo | Console de supervision des automates |
|---|---|---|---|
| Imprimante | OUI | NON | NON |
| Serveur de stockage vidéo | NON | OUI | NON |
| Automate dédié à l'éclairage | NON | NON | OUI |

## Partie spécifique · Énergies et environnement · 8 points

## Partie A — La batterie dimensionnée pour un usage classique permet-elle de jouer un match de foot fauteuil ?

### QA.1
#### Solution
DRS1 complété, d'après le diagramme de définition de blocs DTS1 :

| Fonction | Alimenter | Distribuer | Convertir | Transmettre |
|---|---|---|---|---|
| Composant | 2 batteries T70 (12 V, 70 A·h) montées en série | Modulateur d'énergie (hacheur, module de puissance) commandé par le boîtier de commande à joystick | Moteurs électriques FD350-240 (24 V), un par roue motrice | Réducteurs MT050 (rapport 1/29) et roues motrices |

Grandeurs entre les modules (l'énergie stockée dans les batteries est chimique) :

| Liaison | Alimenter → Distribuer | Distribuer → Convertir | Convertir → Transmettre | Transmettre → déplacement du fauteuil |
|---|---|---|---|---|
| Type d'énergie | électrique | électrique (modulée) | mécanique de rotation | mécanique de translation |
| Grandeur d'effort | tension | tension | couple | force |
| Grandeur de flux | courant | courant | vitesse angulaire | vitesse linéaire |

La sortie du réducteur seul est encore une rotation (couple et vitesse angulaire réduite) : ce sont les roues qui la transforment en translation du fauteuil.

### QA.2
#### Solution
En série, les tensions s'ajoutent et la capacité reste celle d'une batterie (70 A·h) :

$$\begin{aligned}
U_{\text{bats}} &= 2 \times 12 \\
&= 24\ \text{V}
\end{aligned}$$

$$\begin{aligned}
E_{\text{bats}} &= Q \times U_{\text{bats}} \\
&= 70 \times 24 \\
&= 1\,680\ \text{W}\cdot\text{h}
\end{aligned}$$

**Les deux batteries en série délivrent 24 V et stockent 1 680 W·h.**

### QA.3
#### Solution
Si les batteries cèdent toute l'énergie stockée pendant les 0,833 h du match, la puissance moyenne disponible vaut

$$\begin{aligned}
P_{\text{bat}} &= \frac{E_{\text{bats}}}{t} \\
&= \frac{1\,680}{0{,}833} \\
&\approx 2\,017\ \text{W}
\end{aligned}$$

Le modèle multiphysique DTS2 indique un rendement du hacheur $\eta_{\text{hach}} = 90$ %. D'où :

$$\begin{aligned}
P_{\text{u-hach}} &= \eta_{\text{hach}} \times P_{\text{bat}} \\
&\approx 0{,}90 \times 2\,017 \\
&\approx 1\,815\ \text{W}
\end{aligned}$$

**La puissance utile en sortie du hacheur est d'environ 1 815 W**, soit environ 908 W par moteur, d'où la valeur $P_{\text{dispo}} = 900$ W retenue ensuite.

### QA.4
#### Solution
Le DTS2 donne pour le moteur droit, à 10 km·h⁻¹ : tension 23,8 V et courant 39,1 A (avec 15,6 rad·s⁻¹, soit 149 tr·min⁻¹, et 22,2 N·m en sortie du motoréducteur).

$$\begin{aligned}
P_{\text{a-mot}} &= U \times I \\
&= 23{,}8 \times 39{,}1 \\
&= 930{,}58\ \text{W}
\end{aligned}$$

**Un moteur absorbe environ 931 W.**

### QA.5
#### Solution
Un moteur absorbe 931 W alors que 900 W seulement sont disponibles : il manque environ 31 W par moteur (3,4 %). Sur un match de 50 min, les deux moteurs demandent en sortie du hacheur :

$$\begin{aligned}
E_{\text{moteurs}} &= 2 \times 930{,}58 \times 0{,}833 \\
&\approx 1\,550{,}35\ \text{W}\cdot\text{h}
\end{aligned}$$

soit $1\,550{,}35/0{,}9 \approx 1\,723$ W·h prélevés sur les batteries, plus que les 1 680 W·h stockés. À vitesse constante, l'autonomie théorique vaut

$$\begin{aligned}
t_{\text{max}} &= \frac{0{,}9 \times 1\,680}{2 \times 930{,}58} \\
&\approx 0{,}81\ \text{h}
\end{aligned}$$

soit environ 49 min. **L'énergie stockée ne permet pas d'alimenter les deux moteurs pendant la totalité d'un match de 50 minutes** (et décharger complètement une batterie n'est de toute façon pas souhaitable) : il faut améliorer l'efficacité énergétique de la chaîne de puissance.

### QA.6
#### Solution
Le diagramme des exigences DTS3 (exigence « Caractéristiques », Id 2.12) impose un couple à 10 km·h⁻¹ de :

$$\boxed{C_{\text{mot}} = 22{,}4\ \text{N}\cdot\text{m}}$$

On compare les couples de sortie des motoréducteurs du DTS4 au seuil de 22,4 N·m.

| Référence | Couple de sortie (N·m) | Couple ≥ 22,4 N·m | Courant absorbé (A) |
|---|---|---|---|
| CCM 30 | 20 | non | 36,6 |
| CCM 40 | 22,5 | oui | 38,6 |
| CCM 50 | 24,5 | oui | 40,6 |
| BL 030 | 20 | non | 36,6 |
| BL 040 | 25 | oui | 38,6 |
| BL 050 | 30 | oui | 40,6 |

**On retient le plus petit motoréducteur suffisant de chaque solution, qui absorbe le moins de courant : CCM 40 (réducteur conique) et BL 040 (moteur brushless).** Tous tournent à 150 tr·min⁻¹ (15,71 rad·s⁻¹) ; avec les roues motrices de 355 mm de diamètre (DTS3), la vitesse du fauteuil est bien celle demandée :

$$\begin{aligned}
v &= \omega \times \frac{D}{2} \\
&= 15{,}71 \times 0{,}1775 \\
&\approx 2{,}79\ \text{m}\cdot\text{s}^{-1}
\end{aligned}$$

soit environ 10 km·h⁻¹.

### QA.7
#### Solution
$P_{\text{abs}} = U \times I$ et $E_{\text{abs}} = P_{\text{abs}} \times t$ avec $t = 0{,}833$ h :

$$\begin{aligned}
P_{\text{abs,CCM40}} &= 24 \times 38{,}6 \\
&= 926{,}4\ \text{W}
\end{aligned}$$

$$\begin{aligned}
P_{\text{abs,BL040}} &= 22{,}5 \times 38{,}6 \\
&= 868{,}5\ \text{W}
\end{aligned}$$

DRS2 complété :

| Référence des motoréducteurs | Tension (V) | Courant (A) | Puissance absorbée $P_{\text{abs}}$ (W) | Temps (h) | Énergie absorbée $E_{\text{abs}}$ (W·h) |
|---|---|---|---|---|---|
| CCM 40 | 24 | 38,6 | 926,4 | 0,833 | 771,7 |
| BL 040 | 22,5 | 38,6 | 868,5 | 0,833 | 723,5 |

### QA.8
#### Solution
Énergie disponible pour un moteur pendant un match :

$$\begin{aligned}
E_{\text{dispo}} &= P_{\text{dispo}} \times t \\
&= 900 \times 0{,}833 \\
&\approx 749{,}7\ \text{W}\cdot\text{h}
\end{aligned}$$

- CCM 40 : 771,7 W·h > 749,7 W·h, solution incompatible avec l'énergie disponible ;
- BL 040 : 723,5 W·h < 749,7 W·h, solution compatible (marge d'environ 26 W·h, soit 3,5 %).

**La meilleure solution est le motoréducteur brushless BL 040** : il absorbe moins de puissance (868,5 W < 900 W disponibles), fournit un couple de 25 N·m supérieur aux 22,4 N·m exigés par le DTS3 et permet de jouer un match complet. Les deux moteurs consomment $2 \times 723{,}5/0{,}9 \approx 1\,608$ W·h prélevés sur les batteries, moins que les 1 680 W·h stockés.

## Partie B — Comment paramétrer le modulateur d'énergie pour obtenir les vitesses de déplacement souhaitées ?

### QB.1
#### Solution
Caractéristiques électriques du motoréducteur BL 040 (DTS4) : **tension 22,5 V (continue), courant 38,6 A**, soit une puissance absorbée de 868,5 W.

Le modulateur doit être alimenté en 24 V DC, fournir au moins 38,6 A à chaque motoréducteur et au moins $2 \times 38{,}6 = 77{,}2$ A au total. Dans le DTS5, les modules D50950 (22 A par actionneur), D50681 (26 A) et D50678 (32 A) sont insuffisants. **Il faut le module D51086** (24 V DC, 42 A par actionneur, 90 A au total).

### QB.2
#### Solution
D'après le DTS5, $\langle V \rangle = \alpha \times U$, donc :

$$\begin{aligned}
\alpha &= \frac{\langle V \rangle}{U} \\
&= \frac{22{,}5}{24} \\
&\approx 0{,}94
\end{aligned}$$

**Pour rouler à 10 km·h⁻¹, le rapport cyclique vaut 0,9375, soit environ 94 %.**

### QB.3
#### Solution
**Pour reculer, le modulateur doit inverser le sens de rotation des deux moteurs.** Dans le modèle simplifié du DTS5, on représente cette inversion par une tension de sortie de polarité opposée, donc de valeur moyenne négative. Pour un moteur sans balais comme le BL 040, c'est l'électronique de commande qui inverse l'ordre d'alimentation des phases. La polarité des batteries reste inchangée.

On suppose la vitesse proportionnelle à la tension moyenne (22,5 V pour 10 km·h⁻¹). À 3,2 km·h⁻¹ en marche arrière, on obtient

$$\begin{aligned}
\lvert\langle V \rangle\rvert &= 22{,}5 \times \frac{3{,}2}{10} \\
&= 7{,}2\ \text{V}
\end{aligned}$$

$$\begin{aligned}
\alpha &= \frac{7{,}2}{24} \\
&= 0{,}3
\end{aligned}$$

**Le rapport cyclique vaut 0,3** : avec une période $T = 1$ ms, la tension vaut −24 V pendant $\alpha T = 0{,}3$ ms, puis 0 V pendant 0,7 ms, d'où une valeur moyenne de −7,2 V.

À l'échelle demandée (1 cm pour 12 V et 1 cm pour 0,33 ms), placer −24 V à 2 cm sous le zéro et la moyenne −7,2 V à 0,6 cm sous le zéro. Pour chaque période de 3,03 cm environ, tracer 0,91 cm à −24 V puis 2,12 cm à 0 V.

```text
 V (V)
    0  +        +--------------------+        +--------------------+
       |        |                    |        |                    |
       |        |                    |        |                    |
 -7,2  |........|....................|........|....................|
       |        |                    |        |                    |
       |        |                    |        |                    |
       |        |                    |        |                    |
       |        |                    |        |                    |
       |        |                    |        |                    |
       |        |                    |        |                    |
  -24  +--------+                    +--------+                    +
       0       0,3                  1,0      1,3                  2,0  t (ms)
```

## Partie C — Comment assurer la recharge des fauteuils roulants électriques lors des compétitions de foot fauteuil ?

### QC.1
#### Solution

$$\begin{aligned}
Q_{\text{bat95}} &= 0{,}95 \times 70 \\
&= 66{,}5\ \text{A}\cdot\text{h}
\end{aligned}$$

**Dans les conditions de match avec prolongation, 66,5 A·h sont prélevés sur les batteries.**

### QC.2
#### Solution
Caractéristiques électriques du chargeur KC204 (DTS6) :

- entrée : tension alternative de 90 à 264 V, fréquence de 47 à 63 Hz, facteur de puissance supérieur à 0,92, rendement de 90 % sous 230 V ;
- sortie : tension batterie de 24 V continue, puissance de sortie de 2 000 W.

$$\begin{aligned}
I_{\text{charge}} &= \frac{P}{U} \\
&= \frac{2\,000}{24} \\
&\approx 83{,}3\ \text{A}
\end{aligned}$$

**Le chargeur peut fournir un courant de charge d'environ 83,3 A.**

### QC.3
#### Solution

$$\begin{aligned}
t_{\text{charge}} &= \frac{Q_{\text{bat95}}}{I_{\text{charge}}} \\
&= \frac{66{,}5 \times 24}{2\,000} \\
&= 0{,}798\ \text{h} \\
&\approx 0{,}80\ \text{h}
\end{aligned}$$

**Le temps de charge est d'environ 0,80 h, soit 48 minutes.**

### QC.4
#### Solution
Un match dure 2 × 20 min et peut comporter deux prolongations de 5 min. **Les 40 min de jeu réglementaires ne suffisent pas.** À courant constant, le chargeur restitue alors environ 56 A·h sur les 66,5 A·h nécessaires.

**Avec les deux prolongations, les 50 min suffisent en théorie.** Les 48 min de charge laissent environ 2 min de marge. Si le courant diminue en fin de charge, cette marge peut disparaître. Le sujet ne chiffre pas le temps supplémentaire dont on pourrait disposer pendant les pauses.

## Bilan

- **Développement durable** : le van électrique coûte environ deux fois moins cher en énergie (103,7 € contre 215,6 €) et n'émet pas de GES en roulant (contre 524 kg eq CO₂ pour les cars), mais consomme plus d'énergie primaire (1 717 contre 1 185 kWhep).
- **Poteau** : les trois matériaux résistent largement ($\sigma$ de 0,214 à 3,37 MPa) ; le bois lamellé collé, le plus léger (619 kg) et le seul à bilan carbone négatif, est le meilleur compromis (7 points).
- **Air** : 54 100 m³·h⁻¹ nécessaires, 3 caissons SIE20 (60 000 m³·h⁻¹), vitesse 2,33 m·s⁻¹ < 4 m·s⁻¹, filtres A7 PM2,5 (85 Pa).
- **Plancher lumineux** : 4, 6, 5 et 3 blocs de 400 W pour le foot, le basket, le hand et le tennis fauteuil ; bouton Stop actif à l'état bas ; algorithme verrouillé par la variable X.
- **Réseau** : 248 adresses libres en 172.16.3.0/24 ; sous-réseau sécurité 172.16.2.0, diffusion 172.16.2.255 ; ordinateur du technicien 54:BF:64:87:72:97 et 172.16.1.10 ; sans routeur, communication seulement au sein d'un même sous-réseau.
- **Fauteuil** : 1 680 W·h stockés, insuffisants avec les moteurs d'origine (931 W absorbés pour 900 W disponibles) ; le BL 040 (723,5 W·h par match) est compatible, avec le hacheur D51086 ; $\alpha = 0{,}9375$ à 10 km·h⁻¹, $\alpha = 0{,}3$ en marche arrière à 3,2 km·h⁻¹ ; recharge de 66,5 A·h en environ 48 min, soit plus que les 40 min réglementaires, mais moins que les 50 min avec prolongations, à courant constant.
