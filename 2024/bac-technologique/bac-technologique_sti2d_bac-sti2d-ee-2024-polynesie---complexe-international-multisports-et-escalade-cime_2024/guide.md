# Bac technologique STI2D — Bac STI2D EE 2024 Polynésie - Complexe International Multisports et Escalade CIME 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/964aea2b0dc2c3ce513dabad2fe2cd9ffd0cc813#diff-10f899dba91abb0f25486641dd52a63b46fc591c37d3d733a4b9679a968ce88f) |

## Présentation du sujet

Épreuve écrite d'enseignement de spécialité « Ingénierie, innovation et développement durable » (2I2D) du baccalauréat STI2D, spécialité Énergies et environnement (EE), session 2024, Polynésie (sujet 24-2D2IDEEPO1, 38 pages, 4 heures, calculatrice autorisée). Le support est le Complexe International Multisports et Escalade (CIME) de Troyes, construit par le département de l'Aube pour développer l'escalade et le handisport dans le sillage des Jeux de Paris 2024.

**Découpage.** Deux parties indépendantes, rédigées sur des copies séparées, avec des documents réponses à rendre :

- **Partie commune (12 points, 2 h 30 indicatives)**, 27 questions en cinq parties indépendantes :
  - Partie 1 (Q1.1 à Q1.6) : piliers du développement durable, puis comparaison d'un car et de vans électriques (coût, énergie primaire, gaz à effet de serre) ;
  - Partie 2 (Q2.1 à Q2.6) : choix du matériau d'un poteau de 12 m (bois lamellé collé, acier, béton armé), contrainte de compression, coefficient de sécurité, classement multicritère ;
  - Partie 3 (Q3.1 à Q3.5) : débit d'air neuf réglementaire, choix des caissons de filtration, vitesse de l'air, choix d'un filtre ;
  - Partie 4 (Q4.1 à Q4.5) : plancher lumineux à rubans DEL, dimensionnement des alimentations, résistance de tirage, algorigramme avec interruption ;
  - Partie 5 (Q5.1 à Q5.5) : adressage IPv4, masque, diffusion, lecture d'une trame Ethernet/IP/ICMP, communication entre sous-réseaux.
- **Partie spécifique EE (8 points, 1 h 30 indicatives)**, 15 questions sur le fauteuil de foot fauteuil électrique : chaîne de puissance et énergie de la batterie (QA.1 à QA.8), réglage du hacheur (QB.1 à QB.3), recharge en tournoi (QC.1 à QC.4).

**Notions du programme mobilisées** : énergie finale et primaire, rendement, puissance et énergie électriques ($P = UI$, $E = Pt$, $E = QU$), contrainte normale et coefficient de sécurité, débit volumique, chaîne de puissance et grandeurs d'effort et de flux, hacheur et rapport cyclique, résistance de tirage et niveaux logiques, algorigramme, adressage IP et numération hexadécimale, lecture de diagrammes SysML.

**Difficulté et gestion du temps.** Aucune question n'est difficile en soi ; le sujet est long et la difficulté tient à la lecture des documents (tableaux, figures tournées, trame hexadécimale) et à la rigueur des conversions (mm² en m², m³·h⁻¹ en m³·s⁻¹, heures en minutes). Compter environ 30 minutes par partie commune et 30 minutes par partie spécifique. **Questions à ne pas laisser passer** : Q1.2, Q1.3, Q2.2, Q3.2, Q4.2, Q5.2, Q5.3, QA.2, QA.4, QB.2, QC.1 à QC.3 (calculs directs).

**Mode d'emploi.** Chercher chaque question seul, ouvrir la première indication en cas de blocage, réessayer, puis seulement lire la solution. Les valeurs lues sur les figures (DT10, DT12, DT13, DTS2, DTS3) sont rappelées dans les solutions.

## Partie commune · 12 points

## Partie 1 — Comment le projet du complexe sportif « CIME » s'inscrit-il dans une démarche de développement durable ?

Cette partie compare deux modes de transport sur trois critères. **Rappel de cours** : l'énergie finale est celle que consomme l'utilisateur (gazole à la pompe, électricité au compteur) ; l'énergie primaire est celle prélevée dans la nature avant transformation (pétrole brut, uranium, vent…). Pour une transformation de rendement $0 < \eta < 1$, les pertes expliquent que l'énergie primaire soit supérieure à l'énergie finale : $E_{\text{primaire}} = E_{\text{finale}}/\eta$.

### Q1.1
> [!INDICATION]
> Les trois piliers sont l'environnemental, le social (ou sociétal) et l'économique. Chercher un argument pour chacun dans la mise en situation et dans le diagramme d'exigences « Mission principale » du DT1.

> [!INDICATION]
> Le bloc « problem » et la « Finalité » du DT1 décrivent le besoin social ; le texte de la mise en situation parle des matériaux, des circuits courts et de l'économie locale.

#### Solution

| Pilier | Argument tiré de la mise en situation et du DT1 |
|---|---|
| Environnemental | Construction avec des matériaux à haute performance énergétique et respectueux de l'environnement (ossature en bois lamellé collé) ; approvisionnement en circuits courts, qui réduit le dioxyde de carbone rejeté. |
| Sociétal | Répondre au manque d'équipements de haut niveau adaptés au handisport dans l'Aube (bloc « problem » du DT1) : développer et pérenniser la pratique du sport chez les Aubois après les Jeux de Paris 2024, encourager le handisport de haut niveau (aire multisports adaptée, 50 places PMR en tribune, vestiaires accessibles). |
| Économique | L'accueil de stages d'entraînement et de compétitions nationales et internationales dynamise l'économie locale (hébergement, restauration, tourisme) et l'attractivité durable du territoire. |

> [!METHODE]
> Un argument par pilier, formulé en une phrase et rattaché au document qui le justifie : c'est ce qu'on attend d'une question de positionnement. Inutile d'en aligner cinq par pilier.

### Q1.2
> [!INDICATION]
> Une consommation « pour 100 km » se ramène au trajet en multipliant par la distance divisée par 100.

#### Solution
Sur la distance $d = 186$ km :

$$\begin{aligned}
V_{\text{car}} &= \frac{30{,}5}{100}\times 186 \\
&= 56{,}73\ \text{L}
\end{aligned}$$

$$\begin{aligned}
E_{\text{van}} &= \frac{20{,}8}{100}\times 186 \\
&= 38{,}688\ \text{kWh}
\end{aligned}$$

**Un car consomme environ 56,7 L de gazole et un van électrique environ 38,7 kWh pour un trajet Troyes – Le Bourget.**

> [!PIEGE]
> Ce sont des consommations **par véhicule**. Le nombre de véhicules n'intervient qu'à la question suivante.

### Q1.3
> [!INDICATION]
> Diviser l'effectif de la délégation par le nombre de places d'un véhicule, puis arrondir à l'entier supérieur si nécessaire.

> [!INDICATION]
> Le coût d'un mode = nombre de véhicules × consommation d'un véhicule (Q1.2) × prix unitaire de l'énergie.

#### Solution
Nombre de véhicules pour 91 personnes :

$$\begin{aligned}
\frac{91}{61} &\approx 1{,}49 \\
N_{\text{car}} &= 2
\end{aligned}$$

$$\begin{aligned}
N_{\text{van}} &= \frac{91}{7} \\
&= 13
\end{aligned}$$

**Il faut 2 cars ou 13 vans électriques** (la seconde division tombe juste, les vans sont pleins).

Coût de l'énergie pour le trajet :

$$\begin{aligned}
C_{\text{cars}} &= 2 \times 56{,}73 \times 1{,}9 \\
&\approx 215{,}6\ \text{euros}
\end{aligned}$$

$$\begin{aligned}
C_{\text{vans}} &= 13 \times 38{,}688 \times 0{,}2062 \\
&\approx 103{,}7\ \text{euros}
\end{aligned}$$

**Le trajet coûte environ 215,6 euros en cars et 103,7 euros en vans électriques**, soit environ deux fois moins en vans.

> [!PIEGE]
> Garder la valeur non arrondie de la Q1.2 (38,688 kWh) pour ne pas accumuler les erreurs d'arrondi, et ne pas oublier de multiplier par le nombre de véhicules.

### Q1.4
> [!INDICATION]
> Deux conversions successives : des litres aux kWh (pouvoir énergétique du gazole), puis de l'énergie finale à l'énergie primaire (rendement de la raffinerie).

> [!INDICATION]
> Le rendement de 94 % signifie que, pour obtenir 1 kWh de gazole, il a fallu prélever plus de 1 kWh de pétrole : on divise par 0,94. Pour la valeur « par passager », diviser la consommation des véhicules mobilisés par le nombre de passagers transportés. Distinguer le cas des véhicules pleins du trajet étudié.

#### Solution
Énergie finale consommée par un car par kilomètre (30,5 L aux 100 km, soit 0,305 L/km) :

$$\begin{aligned}
e_{\text{car}} &= 0{,}305 \times 9{,}82 \\
&= 2{,}9951\ \text{kWh}\cdot\text{km}^{-1}
\end{aligned}$$

Énergie primaire, avec le rendement de raffinage $\eta = 0{,}94$ :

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

À pleine capacité, le car consomme environ deux fois moins d'énergie primaire par passager que le van électrique. Avec le remplissage réel (91 personnes dans 2 cars de 61 places), on obtient $2 \times 3{,}186/91 \approx 0{,}070$ kWhep·km⁻¹ par passager en car. **Pour la délégation, le car consomme donc environ 31 % de moins par passager que le van** (0,070 contre 0,101 kWhep·km⁻¹).

> [!PIEGE]
> Multiplier par 0,94 au lieu de diviser donnerait une énergie primaire inférieure à l'énergie finale, ce qui est impossible. Contrôle de vraisemblance : le raffinage entraîne des pertes, donc l'énergie en entrée doit dépasser celle en sortie.

### Q1.5
> [!INDICATION]
> Raisonner par véhicule : nombre de véhicules × consommation primaire d'un véhicule par kilomètre × distance.

#### Solution

$$\begin{aligned}
E_{\text{p,cars}} &\approx 2 \times 3{,}186 \times 186 \\
&\approx 1\,185\ \text{kWh}_{\text{ep}}
\end{aligned}$$

$$\begin{aligned}
E_{\text{p,vans}} &= 13 \times 0{,}71 \times 186 \\
&\approx 1\,717\ \text{kWh}_{\text{ep}}
\end{aligned}$$

**Le déplacement de la délégation consomme environ 1 185 kWhep en cars et 1 717 kWhep en vans électriques.**

> [!PIEGE]
> Multiplier la consommation par passager **à pleine capacité** par 91 puis par 186 km ne convient que pour les vans. Pour les cars, ce calcul donnerait environ 884 kWhep au lieu de 1 185 kWhep, car seules 91 des 122 places sont occupées.

### Q1.6
> [!INDICATION]
> Calculer d'abord les émissions des deux cars sur le trajet, puis dresser un tableau des trois critères et désigner, critère par critère, le mode avantagé.

> [!INDICATION]
> Comparer la dépense d'énergie primaire des deux flottes à l'aide des consommations par véhicule et du nombre de véhicules. Pour les « autres facteurs », penser au mode de transport, au remplissage des véhicules, à la conduite et à l'origine de l'énergie.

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

> [!METHODE]
> Une conclusion multicritère se présente en tableau : une ligne par critère, une colonne par solution, une colonne « solution avantagée ». La décision se justifie ensuite en une ou deux phrases qui citent les valeurs.

> [!JURY]
> Pour conclure, nommer le mode de transport retenu et appuyer ce choix sur les résultats chiffrés des questions précédentes.

## Partie 2 — Comment choisir, dans une démarche d'éco-conception, les matériaux afin de réduire l'impact environnemental de la construction du bâtiment « CIME » ?

On compare trois poteaux de même longueur et de même charge, de matériaux et de sections différents. **Rappel de cours** : un poteau comprimé par un effort normal $N$ subit dans la section considérée une contrainte uniforme $\sigma = N/S$ ; il résiste si $\sigma \le R_{pe}$, où la résistance pratique $R_{pe} = R_e/s$ est la limite élastique divisée par le coefficient de sécurité. Unités : avec l'effort en newtons et la section en mm², la contrainte est en MPa, car 1 MPa = 1 N·mm⁻².

### Q2.1
> [!INDICATION]
> Comparer la longueur du poteau (12 m) à la ligne « longueur maximale du poteau » du DT2.

> [!INDICATION]
> Compléter par les autres lignes du DT2 (limite élastique, masse volumique, prix) pour une justification complète.

#### Solution
D'après le DT2, un poteau en bois massif (pin) ne peut pas dépasser 7 m de longueur, alors qu'un poteau en bois lamellé collé peut atteindre 45 m. **Un poteau de 12 m ne peut donc pas être réalisé d'un seul tenant en bois massif : le lamellé collé s'impose.** Il présente en plus une limite élastique un peu plus élevée (32 MPa contre 30 MPa) et une masse volumique plus faible (430 kg·m⁻³ contre 550 kg·m⁻³), donc un poteau plus léger ; son prix au mètre linéaire plus élevé (40 à 90 € contre 30 à 50 €) est la contrepartie de cette faisabilité.

> [!METHODE]
> « Justifier à l'aide du document » : citer la valeur du document, la comparer au besoin, conclure. Le critère éliminatoire (la longueur) passe en premier.

### Q2.2
> [!INDICATION]
> Volume d'un prisme droit : section × longueur. Convertir d'abord la section en m².

> [!INDICATION]
> $1\ \text{mm}^2 = 10^{-6}\ \text{m}^2$ : 120 000 mm² valent 0,12 m². Puis $m = \rho V$.

#### Solution
Pour chaque matériau, $V = S \times L$ avec $L = 12$ m, puis $m = \rho \times V$. Bois lamellé collé ($S = 0{,}12$ m²) :

$$\begin{aligned}
V_{\text{bois}} &= 0{,}12 \times 12 \\
&= 1{,}44\ \text{m}^3
\end{aligned}$$

$$\begin{aligned}
m_{\text{bois}} &= 430 \times 1{,}44 \\
&= 619{,}2\ \text{kg}
\end{aligned}$$

Acier ($S = 0{,}008$ m²) :

$$\begin{aligned}
V_{\text{acier}} &= 0{,}008 \times 12 \\
&= 0{,}096\ \text{m}^3
\end{aligned}$$

$$\begin{aligned}
m_{\text{acier}} &= 7\,850 \times 0{,}096 \\
&= 753{,}6\ \text{kg}
\end{aligned}$$

Béton armé ultra haute performance ($S = 0{,}16$ m²) :

$$\begin{aligned}
V_{\text{béton}} &= 0{,}16 \times 12 \\
&= 1{,}92\ \text{m}^3
\end{aligned}$$

$$\begin{aligned}
m_{\text{béton}} &= 2\,500 \times 1{,}92 \\
&= 4\,800\ \text{kg}
\end{aligned}$$

DR1 complété (la contrainte est calculée à la Q2.3) :

| Poteau | Masse volumique (kg·m⁻³) | Section (mm²) | Volume (m³) | Masse (kg) | Contrainte de l'étude (MPa) | Limite élastique (MPa) | Bilan carbone (kg eq CO₂ par tonne) |
|---|---|---|---|---|---|---|---|
| Bois lamellé collé (section rectangulaire) | 430 | 120 000 | 1,44 | 619,2 | 0,214 | 32 | −47,2 |
| Acier de construction (section HEA) | 7 850 | 8 000 | 0,096 | 753,6 | 3,37 | 295 | +2 211 |
| Béton armé ultra haute performance (section rectangulaire) | 2 500 | 160 000 | 1,92 | 4 800 | 0,417 | 60 | +159 |

> [!PIEGE]
> Oublier la conversion donne un volume un million de fois trop grand (1 440 000 m³ pour un poteau !). Un ordre de grandeur suffit à détecter l'erreur : un poteau de bois de 12 m pèse quelques centaines de kilogrammes.

### Q2.3
> [!INDICATION]
> La section la plus sollicitée est en pied de poteau : elle porte la charge F de la figure 3 et tout le poids du poteau.

> [!INDICATION]
> Poids propre $P = mg$ avec la masse de la Q2.2 ; garder F en N et S en mm² pour obtenir directement des MPa.

#### Solution
La section de pied supporte la charge $F = 19\,600$ N (figure 3) et le poids propre $P = m\,g$, avec $g = 9{,}81$ m·s⁻² :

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

**Contraintes de compression : 0,214 MPa (bois), 3,37 MPa (acier), 0,417 MPa (béton armé).** Le poids propre n'est pas négligeable : il ajoute environ 31 % à la charge pour le bois, 38 % pour l'acier et 240 % pour le béton armé, dont le poids (47 088 N) dépasse largement la charge portée.

> [!PIEGE]
> Confondre masse et poids : on ajoute $mg$ en newtons à F, jamais la masse en kilogrammes. Avec $g = 9{,}8$ m·s⁻² les résultats ne changent qu'au quatrième chiffre.

### Q2.4
> [!INDICATION]
> Calculer la contrainte admissible $R_e/2$ de chaque matériau et la comparer à la contrainte de la Q2.3.

> [!INDICATION]
> Si tous les matériaux conviennent, la résistance ne peut pas départager : énumérer les autres critères d'une démarche d'éco-conception et de construction.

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

> [!METHODE]
> Le coefficient de sécurité réel d'une pièce est $R_e/\sigma$ ; il doit être supérieur ou égal au coefficient imposé. Des rapports de 87 à 150 pour un coefficient imposé de 2 montrent que la compression simple n'est pas le cas de charge qui dimensionne ces sections.

### Q2.5
> [!INDICATION]
> Pour chaque critère, ordonner les trois matériaux à partir des valeurs du DR1 : 3 points au meilleur, 1 point au moins bon.

> [!INDICATION]
> Attention au sens : pour la masse et le bilan carbone, la plus petite valeur est la meilleure ; pour la performance mécanique, c'est la plus grande limite élastique.

#### Solution
Classement de chaque critère :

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

> [!PIEGE]
> Un bilan carbone négatif est le meilleur possible : le bois a stocké du CO₂ en poussant. Le classer dernier parce que « −47,2 est le plus petit nombre » serait un contresens.

### Q2.6
> [!INDICATION]
> Partir du total du DR2, puis montrer que la faiblesse du bois (limite élastique) ne compromet pas la tenue du poteau.

> [!INDICATION]
> Le bilan carbone du DR1 est donné par tonne : le rapporter à la masse de chaque poteau rend la comparaison plus parlante.

#### Solution
Le bois lamellé collé obtient le meilleur total (7 points sur 9) :

- il est le plus léger (619 kg, près de huit fois moins que le béton armé) ;
- sa limite élastique est la plus faible, mais sa contrainte (0,214 MPa) reste très inférieure à sa contrainte admissible (16 MPa) ;
- c'est le seul matériau à bilan carbone négatif dans le DR1. Le stockage de carbone dans le bois dépasse les émissions comptabilisées.

Bilan carbone de chaque poteau (bilan par tonne × masse en tonnes) :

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

> [!METHODE]
> « Meilleur compromis » ne veut pas dire « meilleur partout » : on montre que la solution gagne sur la somme des critères et que son point faible reste acceptable vis-à-vis de l'exigence (ici la résistance, vérifiée avec une grande marge).

## Partie 3 — Comment assurer efficacement le renouvellement d'air dans le bâtiment « CIME » ?

On dimensionne la ventilation : débit réglementaire, nombre de caissons, vitesse de l'air, filtre. **Rappel de cours** : le débit volumique est $q_v = S \times v$, en m³·s⁻¹ si la section est en m² et la vitesse en m·s⁻¹. Un débit en m³·h⁻¹ se divise par 3 600 pour passer en m³·s⁻¹. Un filtre est caractérisé par la taille des particules qu'il retient (classes ISO 16890 PM10, PM2,5, PM1) et par sa perte de charge, chute de pression que le ventilateur doit compenser.

### Q3.1
> [!INDICATION]
> Le DT3 donne le débit d'air neuf par sportif (local sportif hors piscine) et par spectateur, et les effectifs des équipes. La ligne « Tennis » du DR3, déjà remplie, montre la démarche.

> [!INDICATION]
> Un match oppose deux équipes : compter joueurs et remplaçants des deux. Le volume retenu est celui du cas le plus défavorable.

#### Solution
D'après le DT3 : 25 m³·h⁻¹ par sportif (local sportif autre qu'une piscine) et 18 m³·h⁻¹ par spectateur. Un match oppose deux équipes : on compte les joueurs et les remplaçants des deux équipes. Les effectifs handisport (hand fauteuil 5 + 9, basket fauteuil 5 + 12) donnent les mêmes nombres que le handball (7 + 7) et le basket (5 + 12).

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

> [!METHODE]
> Dimensionner une installation, c'est la calculer pour le cas d'utilisation le plus défavorable. Ici les spectateurs pèsent bien plus que les sportifs : 54 000 m³·h⁻¹ sur 54 100.

> [!PIEGE]
> Appliquer 25 m³·h⁻¹ aux spectateurs : ce débit est réservé aux sportifs, plus essoufflés ; un spectateur compte pour 18 m³·h⁻¹.

### Q3.2
> [!INDICATION]
> Pour minimiser le nombre de caissons, prendre le caisson de plus grand débit du DT4 et diviser le débit à assurer (60 000 m³·h⁻¹, marge pour les pertes de charge comprise) par son débit.

#### Solution
Le modèle de plus grand débit est le SIE20 (20 000 m³·h⁻¹) :

$$\begin{aligned}
N &= \frac{60\,000}{20\,000} \\
&= 3
\end{aligned}$$

**On installe 3 caissons de filtration SIE20** (2 556 × 940 × 605 mm, 800 W chacun). Le modèle SIE16 en demanderait 4 ($60\,000/16\,000 = 3{,}75$). Le SIE20 correspond aux conduits de 2 550 × 935 mm de section intérieure. Les 60 000 m³·h⁻¹ installés dépassent d'environ 11 % les 54 100 m³·h⁻¹ nécessaires : c'est la marge prévue pour les pertes de charge.

### Q3.3
> [!INDICATION]
> Débit d'un caisson et section intérieure du caisson, puis $v = q_v/S$. Les unités du DT5 imposent des m³·s⁻¹ et des m².

> [!INDICATION]
> Comparer à la vitesse maximale de la colonne « Salle de sport » du DT5.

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

Le DT5 limite la vitesse de l'air à 4 m·s⁻¹ dans une salle de sport (et à 6 m·s⁻¹ dans les conduits horizontaux, 5 m·s⁻¹ dans les conduits verticaux). **Avec 2,33 m·s⁻¹ < 4 m·s⁻¹, le bruit lié à la vitesse de l'air est peu susceptible de perturber les rencontres sportives**, y compris pour les sportifs déficients visuels, qui se repèrent au son.

> [!PIEGE]
> Deux conversions à ne pas oublier : les m³·h⁻¹ en m³·s⁻¹ (diviser par 3 600) et les millimètres en mètres. Sans la première, on trouverait une vitesse d'environ 8 400 m·s⁻¹, absurde.

### Q3.4
> [!INDICATION]
> Trois contraintes à vérifier dans l'ordre : la taille des particules à retenir, la perte de charge maximale (100 Pa), les dimensions et le débit du caisson.

> [!INDICATION]
> Le seuil indiqué pour la classe PM10 dans le DT6 permet-il de garantir la filtration des particules de magnésie décrites dans le sujet ?

#### Solution
- Les particules de magnésie étudiées mesurent moins de 10 µm. Le DT6 ne garantit la filtration par un filtre PM10 qu'au-dessus de 10 µm. On cherche donc un filtre PM2,5 ou PM1 pour retenir des particules plus fines.
- La perte de charge ne doit pas dépasser 100 Pa : les filtres PM1 (UF7, UG7 : 120 Pa) sont exclus ; les filtres PM2,5 (A7, B7 : 85 Pa) conviennent.
- Le filtre doit occuper la section du caisson, 2 550 × 935 mm, et laisser passer 20 000 m³·h⁻¹ : le A7 (2 550 × 935 × 600 mm, 22 500 m³·h⁻¹) convient ; le B7 (1 250 mm de large, 11 000 m³·h⁻¹) ne couvre que la moitié de la section.

**Référence retenue : filtre A7 (classe ISO 16890 PM2,5, perte de charge initiale 85 Pa), un par caisson, soit 3 filtres.**

> [!METHODE]
> Choisir dans un catalogue : appliquer les critères éliminatoires un à un et rayer les références exclues, puis vérifier que la référence restante satisfait aussi les contraintes géométriques et de débit.

### Q3.5
> [!INDICATION]
> Reprendre les trois résultats de la partie (débit, vitesse, filtre) et les comparer chacun à son exigence ; signaler une limite de la solution.

#### Solution
**La centrale de traitement d'air retenue est adaptée au bâtiment « CIME »** :

- 3 caissons SIE20 assurent 60 000 m³·h⁻¹, soit plus que les 54 100 m³·h⁻¹ nécessaires dans le cas le plus défavorable (marge d'environ 11 % pour compenser les pertes de charge), avec le nombre minimal de caissons ;
- La vitesse de l'air, 2,33 m·s⁻¹, reste sous la limite de 4 m·s⁻¹ des salles de sport, ce qui réduit le risque de bruit d'écoulement.
- D'après les seuils simplifiés du DT6, les filtres A7 (PM2,5) retiennent les poussières de magnésie de diamètre supérieur à 2,5 µm et inférieur à 10 µm avec une perte de charge initiale de 85 Pa, inférieure aux 100 Pa admis.

Le DT6 ne garantit pas la rétention des particules de 2,5 µm ou moins. La perte de charge augmente avec l'encrassement des filtres, ce qui impose leur remplacement périodique.

## Partie 4 — Comment matérialiser sur l'aire multisports du bâtiment « CIME » un marquage au sol adapté au handisport ?

On dimensionne l'éclairage des tracés, puis on étudie la chaîne d'information (boutons, microcontrôleur). **Rappel de cours** : la puissance d'un ruban DEL est proportionnelle à sa longueur ($P = p_\ell \times L$, avec $p_\ell$ en W·m⁻¹) ; un composant vendu à l'unité se compte toujours en arrondissant à l'entier supérieur. Une résistance de tirage (*pull-up*) relie une entrée logique à $V_{cc}$ pour lui imposer le niveau 1 quand l'interrupteur est ouvert. Dans un algorigramme, le losange est un test, le parallélogramme une entrée ou une sortie, le rectangle un traitement (affectation de variable).

### Q4.1
> [!INDICATION]
> Relire la mise en situation de la partie 4 : quel inconvénient des salles polyvalentes le marquage lumineux supprime-t-il ?

#### Solution
Le marquage lumineux n'affiche que le tracé du sport pratiqué, au lieu de la superposition de lignes de toutes les couleurs d'une salle polyvalente :

- **lisibilité** : aucune confusion entre les tracés pour les sportifs, les arbitres et les spectateurs ; le tracé lumineux est contrasté et visible, ce qui aide les sportifs en fauteuil et les sportifs malvoyants ;
- **polyvalence** : le tracé change à la demande depuis l'interface homme-machine, sans peinture ni adhésif, ce qui permet d'enchaîner rapidement des disciplines différentes (foot, basket, hand et tennis fauteuil) ;
- **confort** : la surface du plancher diffuse la lumière des DEL sans éblouir les sportifs.

### Q4.2
> [!INDICATION]
> Le titre et le tableau du DT7 donnent tout : 320 DEL par mètre, 8 W par mètre, rouleaux de 5 m. Le DT8 donne la puissance d'un bloc d'alimentation.

> [!INDICATION]
> Écrire les quatre formules en fonction de la longueur L, puis remplir le tableau ; arrondir à l'entier supérieur les nombres de rubans et de blocs.

#### Solution
Pour une longueur $L$ de ruban :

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

> [!PIEGE]
> Arrondir 3,12 blocs à 3 : les trois blocs ne fourniraient que 1 188 W à 24 V compte tenu de la limite de courant, pour 1 248 W demandés. Un nombre de composants s'arrondit toujours vers le haut, même pour 3,02.

### Q4.3
> [!INDICATION]
> Sur le DT10, repérer où est prise la « Sortie Stop » : entre la résistance R1 reliée à 5 V et le bouton relié à la masse.

> [!INDICATION]
> Bouton ouvert : quel courant traverse R1, donc quelle tension à ses bornes ? Bouton fermé : à quel potentiel la sortie est-elle reliée ?

#### Solution
D'après le DT10, la sortie « Stop » est reliée à $V_{cc} = 5$ V par la résistance de tirage $R_1 = 10$ kΩ et à la masse par le bouton poussoir « BP Stop ».

- **BP Stop relâché** : l'interrupteur est ouvert ; l'entrée du microcontrôleur n'absorbe pratiquement aucun courant, donc la tension aux bornes de $R_1$ est nulle et $V_{\text{Stop}} = V_{cc}$, soit 5 V.
- **BP Stop appuyé** : l'interrupteur relie la sortie à la masse, donc $V_{\text{Stop}} = 0$ V ; $R_1$ limite alors le courant à $5/10\,000 = 0{,}0005$ A, soit 0,5 mA.

| État du BP Stop | $V_{\text{Stop}}$ | $NL_{\text{Stop}}$ |
|---|---|---|
| Relâché | 5 V | 1 |
| Appuyé | 0 V | 0 |

**Le bouton est câblé en logique active à l'état bas : appuyé, il fournit le niveau logique 0.**

> [!PIEGE]
> Croire qu'un bouton appuyé donne toujours « 1 » : tout dépend du câblage. Avec une résistance de tirage vers $V_{cc}$ et le bouton vers la masse, la logique est inversée.

> [!METHODE]
> Si on retire la résistance de tirage, l'entrée reste « en l'air » quand le bouton est relâché. Si on la remplace par un fil, l'appui sur le bouton court-circuite la source. La résistance fixe donc le niveau au repos et limite le courant lors de l'appui.

### Q4.4
> [!INDICATION]
> Le DT11 donne l'algorithme complet : chaque ligne correspond à une case du DR5. Repérer les structures (deux boucles TANT QUE imbriquées, quatre tests SI emboîtés) et leur forme graphique.

> [!INDICATION]
> Dans chaque branche, la case « Allumer la LED … » est déjà écrite : il reste l'allumage des rubans (action sur une sortie, parallélogramme) et l'affectation de X (traitement, rectangle).

#### Solution
DR5 complété, d'après l'algorithme du DT11.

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

Fonctionnement : la boucle « TANT QUE (1) » est infinie, le programme n'atteint jamais « Fin ». Tant que X = 0, le microcontrôleur scrute les quatre boutons ; dès qu'un tracé est allumé, X = 1 et les boutons ne sont plus lus, ce qui empêche d'allumer deux tracés à la fois. Seul l'appui sur « BP Stop », qui déclenche l'interruption, éteint tout et remet X à 0.

> [!METHODE]
> Traduire un algorithme en algorigramme ligne à ligne : SI … ALORS … SINON devient un losange à deux sorties ; TANT QUE devient un losange dont la sortie « oui » mène au corps de boucle, qui revient en amont du test.

### Q4.5
> [!INDICATION]
> Le nombre de blocs dépend de la puissance totale à fournir : sur quel paramètre du ruban peut-on agir ? Relire aussi la remarque de la mise en situation : un seul marquage est affiché à la fois.

> [!INDICATION]
> Pour l'interface, penser aux technologies tactiles, mobiles ou connectées au réseau du bâtiment (partie 5).

#### Solution
- **Paramètre pour réduire le nombre de blocs d'alimentation** : la puissance linéique du ruban (8 W·m⁻¹). On peut choisir un ruban qui consomme moins par mètre tout en assurant une visibilité suffisante. Une simple baisse de luminosité peut laisser le courant de pointe inchangé. Comme un seul tracé est allumé à la fois, on peut aussi mutualiser les alimentations entre les aires par les relais statiques du DT9 : 6 blocs dimensionnés pour le basket (2 064 W) suffisent alors au lieu de 18 si l'on répartit la charge entre eux.
- **Interface homme-machine plus innovante** : un écran tactile, ou une application sur tablette ou smartphone reliée au réseau (Wi-Fi, ou la console de supervision des automates), qui affiche les tracés disponibles ; une commande vocale ou une programmation horaire selon le planning des rencontres sont d'autres possibilités.

## Partie 5 — Comment le réseau informatique contribue-t-il au fonctionnement des différents systèmes pluritechnologiques du bâtiment « CIME » ?

**Rappel de cours** : une adresse IPv4 compte 32 bits, écrits en quatre octets décimaux. Le masque (ici 255.255.255.0, noté /24) indique la partie réseau : les 24 premiers bits. L'adresse du réseau a tous ses bits hôte à 0, l'adresse de diffusion (*broadcast*) tous ses bits hôte à 1 ; ces deux adresses ne sont pas attribuables, d'où $2^n - 2$ adresses d'hôtes pour $n$ bits hôte. Deux machines de sous-réseaux IP différents ne communiquent qu'à travers un routeur. Une adresse MAC compte 6 octets ; dans une trame Ethernet, l'adresse MAC de destination vient en premier.

### Q5.1
> [!INDICATION]
> Avec un masque /24, quels octets de l'adresse sont fixés par le réseau 172.16.3.0 ? Lesquels peut-on choisir ?

> [!INDICATION]
> Choisir six valeurs distinctes du dernier octet en évitant 0 et 255.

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

Toute autre proposition respectant ces règles est correcte.

### Q5.2
> [!INDICATION]
> Nombre de bits hôte avec un masque /24 ? En déduire le nombre total d'adresses, retirer les adresses réservées puis celles déjà attribuées.

#### Solution
Le masque /24 laisse 8 bits pour la partie hôte, soit $2^8 = 256$ adresses, dont deux sont réservées (172.16.3.0 pour le réseau, 172.16.3.255 pour la diffusion). Six adresses sont déjà attribuées :

$$\begin{aligned}
N_{\text{libres}} &= 2^{8} - 2 - 6 \\
&= 248
\end{aligned}$$

**Il reste 248 adresses IP disponibles dans le sous-réseau de gestion des équipements d'automatisation.**

> [!PIEGE]
> Répondre 250 (en oubliant les deux adresses réservées) ou 254 (en oubliant les équipements déjà installés).

### Q5.3
> [!INDICATION]
> Relever sur le DT12 les adresses des équipements du sous-réseau sécurité : leur partie commune est la partie réseau.

#### Solution
D'après le DT12, les équipements du sous-réseau sécurité ont pour adresses 172.16.2.1, 172.16.2.2 et 172.16.2.3 (caméras), 172.16.2.100 (console de supervision vidéo) et 172.16.2.200 (serveur de stockage vidéo), avec le masque /24. La partie réseau est 172.16.2 :

- **adresse du sous-réseau sécurité : 172.16.2.0** (bits hôte à 0) ;
- **adresse de diffusion : 172.16.2.255** (bits hôte à 1).

### Q5.4
> [!INDICATION]
> Le technicien envoie le « ping » : son ordinateur est la source de la trame. Repérer sur le synoptique du DT13 les octets de l'adresse MAC source et de l'adresse IP source.

> [!INDICATION]
> La ligne 0000 de la capture commence par l'adresse MAC de destination (6 octets), puis vient la MAC source. L'adresse IP source commence à l'octet 0x1A (ligne 0010, colonne A). Convertir chaque octet : chiffre des seizaines × 16 + chiffre des unités.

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

**Adresse IP de l'ordinateur du technicien : 172.16.1.10.** La destination AC.10.01.C8 vaut 172.16.1.200 : c'est l'imprimante, dans le même sous-réseau 172.16.1.0/24. Le reste de l'en-tête est cohérent : type 08 00 (IPv4), version 4, durée de vie 0x80 = 128, protocole 01 (ICMP).

> [!PIEGE]
> Prendre les six premiers octets de la trame pour la MAC de l'ordinateur : dans une trame Ethernet, la destination est écrite avant la source.

### Q5.5
> [!INDICATION]
> Le rapport d'expertise indique qu'aucun routeur n'est en service. Pour chaque couple d'équipements, déterminer s'ils sont dans le même sous-réseau IP.

#### Solution
Sans routeur, deux équipements ne communiquent que s'ils appartiennent au même sous-réseau IP, même s'ils partagent le même segment Ethernet. L'imprimante et l'ordinateur d'accueil sont dans 172.16.1.0/24, le serveur de stockage vidéo et la console de supervision vidéo dans 172.16.2.0/24, l'automate de l'éclairage et la console de supervision des automates dans 172.16.3.0/24.

DR6 complété :

| Matrice de communication | Ordinateur - Accueil | Console de supervision vidéo | Console de supervision des automates |
|---|---|---|---|
| Imprimante | OUI | NON | NON |
| Serveur de stockage vidéo | NON | OUI | NON |
| Automate dédié à l'éclairage | NON | NON | OUI |

> [!METHODE]
> Pour décider si deux machines sont dans le même réseau, appliquer le masque à chaque adresse (ET logique) et comparer les résultats ; avec un /24, il suffit de comparer les trois premiers octets.

## Partie spécifique · Énergies et environnement · 8 points

## Partie A — La batterie dimensionnée pour un usage classique permet-elle de jouer un match de foot fauteuil ?

On vérifie l'autonomie du fauteuil, puis on choisit un motoréducteur plus sobre. **Rappel de cours** : dans une chaîne de puissance, chaque liaison transporte une puissance égale au produit d'une grandeur d'effort par une grandeur de flux : $P = U \times I$ (électrique), $P = C \times \omega$ (rotation), $P = F \times v$ (translation). L'énergie d'une batterie vaut $E = Q \times U$ (en W·h si $Q$ est en A·h) ; en série, les tensions s'ajoutent et la capacité est celle d'un élément. Le rendement d'un convertisseur vaut $\eta = P_{\text{utile}}/P_{\text{absorbée}}$.

### QA.1
> [!INDICATION]
> Partir des batteries sur le DTS1 et suivre le trajet de l'énergie jusqu'aux roues. Quel organe reçoit l'ordre du joystick et règle la puissance envoyée aux moteurs ?

> [!INDICATION]
> À chaque liaison, identifier d'abord la forme d'énergie. Chercher ensuite les deux grandeurs dont le produit donne une puissance et les placer dans les lignes « effort » et « flux » du DRS1.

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

> [!PIEGE]
> Inverser effort et flux : la tension, le couple et la force sont des efforts ; le courant et les vitesses sont des flux. La « pression » et le « débit » de la liste concernent les fluides et ne servent pas ici.

### QA.2
> [!INDICATION]
> Association en série : que deviennent la tension et la capacité ?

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

> [!PIEGE]
> Doubler aussi la capacité (140 A·h) compterait deux fois l'énergie : c'est en parallèle que les capacités s'ajoutent, à tension constante. Dans les deux cas, l'énergie totale est celle des deux batteries, 2 × 70 × 12 = 1 680 W·h.

### QA.3
> [!INDICATION]
> Puissance moyenne = énergie / durée, avec la durée en heures pour obtenir des watts à partir de W·h.

> [!INDICATION]
> Le rendement du hacheur est affiché dans un bloc du modèle DTS2, près du hacheur.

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
> [!INDICATION]
> Relever sur le DTS2 les afficheurs « Tension » et « Courant » du motoréducteur 1, puis $P = U \times I$.

#### Solution
Le DTS2 donne pour le moteur droit, à 10 km·h⁻¹ : tension 23,8 V et courant 39,1 A (avec 15,6 rad·s⁻¹, soit 149 tr·min⁻¹, et 22,2 N·m en sortie du motoréducteur).

$$\begin{aligned}
P_{\text{a-mot}} &= U \times I \\
&= 23{,}8 \times 39{,}1 \\
&= 930{,}58\ \text{W}
\end{aligned}$$

**Un moteur absorbe environ 931 W.**

> [!METHODE]
> Le même modèle donne aussi la puissance mécanique en sortie : $22{,}2 \times 15{,}6 \approx 346$ W pour 931 W absorbés. Comparer les deux suffit à voir que la chaîne moteur-réducteur d'origine a un mauvais rendement, d'où la recherche d'une meilleure solution.

### QA.5
> [!INDICATION]
> Comparer la puissance absorbée par un moteur (QA.4) à la puissance disponible pour lui (900 W).

> [!INDICATION]
> Pour conclure sur l'énergie, calculer l'énergie demandée par les deux moteurs pendant 0,833 h, ou la durée pendant laquelle la batterie peut les alimenter.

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

> [!PIEGE]
> La valeur de 900 W est arrondie. Pour vérifier que le déficit subsiste, comparer la puissance demandée par les deux moteurs (environ 1 861 W) à celle calculée en QA.3 (environ 1 815 W).

### QA.6
> [!INDICATION]
> Le couple exigé figure dans l'exigence « Caractéristiques » (Id 2.12) du DTS3, à la vitesse de 10 km·h⁻¹.

> [!INDICATION]
> Dans chaque famille du DTS4, éliminer les motoréducteurs de couple insuffisant, puis garder le plus petit des restants : il absorbe le moins de courant.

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

> [!METHODE]
> Comparer d'abord les couples à l'exigence, puis les courants à tension identique dans chaque famille. Les CCM 50 et BL 050 atteignent aussi le couple demandé, mais absorbent chacun 40,6 A contre 38,6 A pour les références retenues.

### QA.7
> [!INDICATION]
> Reporter tension et courant du DTS4 pour les deux références retenues, puis $P_{\text{abs}} = UI$ et $E_{\text{abs}} = P_{\text{abs}} \times t$.

#### Solution

$$\begin{aligned}
P_{\text{abs,CCM40}} &= 24 \times 38{,}6 \\
&= 926{,}4\ \text{W}
\end{aligned}$$

$$\begin{aligned}
P_{\text{abs,BL040}} &= 22{,}5 \times 38{,}6 \\
&= 868{,}5\ \text{W}
\end{aligned}$$

$$\begin{aligned}
E_{\text{abs,BL040}} &= 868{,}5 \times 0{,}833 \\
&\approx 723{,}5\ \text{W}\cdot\text{h}
\end{aligned}$$

DRS2 complété :

| Référence des motoréducteurs | Tension (V) | Courant (A) | Puissance absorbée $P_{\text{abs}}$ (W) | Temps (h) | Énergie absorbée $E_{\text{abs}}$ (W·h) |
|---|---|---|---|---|---|
| CCM 40 | 24 | 38,6 | 926,4 | 0,833 | 771,7 |
| BL 040 | 22,5 | 38,6 | 868,5 | 0,833 | 723,5 |

### QA.8
> [!INDICATION]
> Calculer l'énergie disponible pour un moteur pendant un match à partir de $P_{\text{dispo}}$, puis la comparer aux deux énergies du DRS2.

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

> [!METHODE]
> Pour valider une solution énergétique, comparer deux grandeurs de même nature sur la même base : énergie demandée et énergie disponible, pour un moteur ou pour les deux, en sortie du hacheur ou côté batterie, mais pas un mélange des deux.

## Partie B — Comment paramétrer le modulateur d'énergie pour obtenir les vitesses de déplacement souhaitées ?

**Rappel de cours** : un hacheur découpe la tension continue $U$ de la batterie. Fermé pendant une durée $t_f$ à chaque période $T$, il délivre une tension moyenne $\langle V \rangle = \alpha U$. Le rapport cyclique $\alpha = t_f/T$ est compris entre 0 et 1. Pour l'étude du fauteuil, on suppose la vitesse proportionnelle à la tension moyenne. Le signe de celle-ci indique le sens de marche dans ce modèle.

### QB.1
> [!INDICATION]
> Relever tension et courant du BL 040 dans le DTS4. Le module de puissance alimente deux motoréducteurs : vérifier le courant par actionneur et le courant total.

#### Solution
Caractéristiques électriques du motoréducteur BL 040 (DTS4) : **tension 22,5 V (continue), courant 38,6 A**, soit une puissance absorbée de 868,5 W.

Le modulateur doit être alimenté en 24 V DC, fournir au moins 38,6 A à chaque motoréducteur et au moins $2 \times 38{,}6 = 77{,}2$ A au total. Dans le DTS5, les modules D50950 (22 A par actionneur), D50681 (26 A) et D50678 (32 A) sont insuffisants. **Il faut le module D51086** (24 V DC, 42 A par actionneur, 90 A au total).

> [!PIEGE]
> Le D50678 est insuffisant sur les deux critères. Ses 70 A au total sont inférieurs aux 77,2 A nécessaires et ses 32 A par actionneur sont inférieurs aux 38,6 A d'un moteur.

### QB.2
> [!INDICATION]
> Isoler $\alpha$ dans la relation du DTS5.

#### Solution
D'après le DTS5, $\langle V \rangle = \alpha \times U$, donc :

$$\begin{aligned}
\alpha &= \frac{\langle V \rangle}{U} \\
&= \frac{22{,}5}{24} \\
&\approx 0{,}94
\end{aligned}$$

**Pour rouler à 10 km·h⁻¹, le rapport cyclique vaut 0,9375, soit environ 94 %.**

### QB.3
> [!INDICATION]
> Dans le modèle du DTS5, quel signe doit prendre la tension moyenne pour commander le sens de rotation opposé ?

> [!INDICATION]
> On suppose la vitesse proportionnelle à la tension moyenne : 22,5 V correspondent à 10 km·h⁻¹. Calculer la tension pour 3,2 km·h⁻¹, puis le rapport cyclique, puis la durée de fermeture sur une période de 1 ms.

> [!INDICATION]
> Pour le tracé, convertir chaque grandeur avec l'échelle : 24 V donnent 2 cm, 1 ms donne environ 3 cm.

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

| Grandeur | Valeur | Longueur à l'échelle (1 cm pour 12 V et 1 cm pour 0,33 ms) |
|---|---|---|
| Niveau pendant la fermeture | −24 V | −2 cm |
| Durée de fermeture $\alpha T$ | 0,3 ms | ≈ 0,91 cm |
| Durée à 0 V | 0,7 ms | ≈ 2,12 cm |
| Période $T$ | 1 ms | ≈ 3,03 cm |
| Valeur moyenne | −7,2 V | −0,6 cm (en pointillés) |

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

> [!PIEGE]
> Tracer un signal positif de rapport cyclique 0,3 : il ferait avancer le fauteuil à 3,2 km·h⁻¹. La marche arrière impose des créneaux négatifs, et l'échelle doit être respectée sur les deux axes.

## Partie C — Comment assurer la recharge des fauteuils roulants électriques lors des compétitions de foot fauteuil ?

**Rappel de cours** : la charge électrique (capacité) vaut $Q = I \times t$ ; avec $Q$ en A·h et $I$ en A, le temps est en heures. La puissance d'un chargeur est $P = U \times I$ côté batterie ; son rendement relie cette puissance à celle prélevée sur le réseau.

### QC.1
> [!INDICATION]
> Une décharge de 95 % correspond à 95 % de la capacité nominale.

#### Solution

$$\begin{aligned}
Q_{\text{bat95}} &= 0{,}95 \times 70 \\
&= 66{,}5\ \text{A}\cdot\text{h}
\end{aligned}$$

**Dans les conditions de match avec prolongation, 66,5 A·h sont prélevés sur les batteries.**

### QC.2
> [!INDICATION]
> Lire la ligne KC204 du DTS6 et les caractéristiques d'entrée ; le courant de charge se déduit de la puissance et de la tension de sortie.

#### Solution
Caractéristiques électriques du chargeur KC204 (DTS6) :

- entrée : tension alternative de 90 à 264 V, fréquence de 47 à 63 Hz, facteur de puissance supérieur à 0,92, rendement de 90 % sous 230 V ;
- sortie : tension batterie de 24 V continue, puissance de sortie de 2 000 W.

$$\begin{aligned}
I_{\text{charge}} &= \frac{P}{U} \\
&= \frac{2\,000}{24} \\
&\approx 83{,}3\ \text{A}
\end{aligned}$$

**Le chargeur peut fournir un courant de charge d'environ 83,3 A.** Côté réseau, il prélève $2\,000/0{,}9 \approx 2\,222$ W.

> [!PIEGE]
> Les 2 000 W sont une puissance de sortie : le rendement de 90 % ne s'applique pas au calcul du courant de charge, seulement à la puissance prélevée sur le réseau.

### QC.3
> [!INDICATION]
> $t = Q/I$, puis convertir les heures en minutes pour comparer à la durée d'un match.

#### Solution

$$\begin{aligned}
t_{\text{charge}} &= \frac{Q_{\text{bat95}}}{I_{\text{charge}}} \\
&= \frac{66{,}5 \times 24}{2\,000} \\
&= 0{,}798\ \text{h} \\
&\approx 0{,}80\ \text{h}
\end{aligned}$$

**Le temps de charge est d'environ 0,80 h, soit 48 minutes.**

> [!PIEGE]
> Écrire « 0,80 h = 80 min » : une heure compte 60 minutes, donc 0,80 h = 0,80 × 60 = 48 min.

### QC.4
> [!INDICATION]
> Retrouver dans le règlement du foot fauteuil la durée d'un match, avec et sans prolongations, et la comparer au temps de charge.

> [!INDICATION]
> Nuancer : marge disponible, cas d'un match sans prolongation, hypothèse d'un courant de charge constant.

#### Solution
Un match dure 2 × 20 min et peut comporter deux prolongations de 5 min. **Les 40 min de jeu réglementaires ne suffisent pas.** À courant constant, le chargeur restitue alors environ 56 A·h sur les 66,5 A·h nécessaires.

**Avec les deux prolongations, les 50 min suffisent en théorie.** Les 48 min de charge laissent environ 2 min de marge. Si le courant diminue en fin de charge, cette marge peut disparaître. Le sujet ne chiffre pas le temps supplémentaire dont on pourrait disposer pendant les pauses.

> [!JURY]
> Comparer les durées dans la même unité et donner une conclusion pour chaque cas prévu par le règlement, avec et sans prolongations.

## Bilan

**Méthodes à retenir**

- Énergie primaire : diviser l'énergie finale par le rendement de chaque transformation ; un résultat inférieur à l'énergie finale signale une erreur.
- Dimensionnement : calculer pour le cas le plus défavorable (3 000 spectateurs, tracé de basket le plus long) et arrondir les nombres de composants à l'entier supérieur.
- Résistance des matériaux : $\sigma = N/S$ en N et mm² pour obtenir des MPa, sans oublier le poids propre ; la condition $\sigma \le R_e/s$ ; le rapport $R_e/\sigma$ mesure la réserve.
- Choix multicritère : tableau de notation, total, puis justification du « compromis » en montrant que le point faible reste acceptable.
- Chaîne de puissance : Alimenter, Distribuer, Convertir, Transmettre ; chaque liaison porte un couple effort/flux dont le produit est une puissance.
- Électricité : $P = UI$, $E = Pt$ et $E = QU$. Temps de charge $t = Q/I$ ; associations série et parallèle de batteries. Dans le modèle du hacheur, la tension moyenne vaut $\alpha U$ en marche avant et $-\alpha U$ en marche arrière.
- Réseaux : partie réseau et partie hôte selon le masque, $2^n - 2$ adresses d'hôtes, adresses de réseau et de diffusion, conversion hexadécimal-décimal, ordre des champs d'une trame Ethernet, rôle du routeur.

**Prérequis à revoir** : conversions d'unités (mm² en m², m³·h⁻¹ en m³·s⁻¹, h en min), lecture de diagrammes SysML (exigences, définition de blocs), symboles d'algorigramme, résistance de tirage.

**Questions classiques transposables** : comparaison de modes de transport en énergie primaire et en GES ; choix d'un matériau par contrainte admissible et bilan carbone ; débit d'air réglementaire et vitesse dans une gaine ; dimensionnement d'alimentations de rubans DEL ; adressage IP et matrice de communication ; autonomie d'une batterie et choix d'un motoréducteur ; rapport cyclique d'un hacheur ; temps de charge d'une batterie.
