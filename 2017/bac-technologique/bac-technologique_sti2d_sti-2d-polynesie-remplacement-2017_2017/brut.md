# Bac technologique STI2D — sti 2d polynesie remplacement 2017 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a6203dfc2d675f1824a53c97c89f829af5a95a8d#diff-72ca4056c7ea93d084036b689331308c808f4dce3f671e526007278a42341b70) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux (17ET2DPNC2, 4 heures) étudie la performance énergétique du bâtiment tertiaire Australia. La première partie traite de la supervision, du réseau, de la commande du chauffage, de l’isolation des façades et de la résistance d’un tirant de la double peau. La seconde partie étudie la chaîne photovoltaïque, sa production mesurée en 2012 et les émissions et déchets évités.

## PARTIE 1 – Limiter les dépenses énergétiques

### Analyse des cibles BBC (Bâtiment basse consommation)

### Q1.1

#### Solution

Le DT2 donne deux actions pour atteindre la cible nette de **35 kWh d’énergie primaire par m² et par an**.

- **Limiter la consommation énergétique** du bâtiment à 45 kWh d’énergie primaire par m² et par an.
- **Produire de l’énergie électrique** avec les panneaux photovoltaïques à hauteur de 10 kWh d’énergie primaire par m² et par an.

### Problématique 1 – Optimisation de la consommation de l’énergie

### Q1.2

#### Solution

La supervision suit les consommations, le confort des occupants, les facteurs d’influence (occupation, météo) et l’efficacité des équipements. Elle exploite les mesures pour adapter le fonctionnement du bâtiment et optimiser sa consommation. Deux éléments essentiels sont **les capteurs** de température et d’humidité et **les compteurs** d’électricité, de gaz ou d’eau. La gestion technique du bâtiment transmet les relevés au système de supervision.

### Q1.3

#### Solution

L’archivage centralisé **conserve l’historique des mesures**. Il permet de suivre l’évolution des consommations, de comparer des périodes, de détecter des dérives et d’évaluer l’effet d’un changement de réglage.

### Q1.4

#### Solution

Les trois niveaux les plus élevés sur le relevé d’énergie finale de 2011 (DT3) correspondent, par ordre décroissant, au **chauffage RT**, à la **bureautique** et à l’**éclairage RT**.

### Q1.5

#### Solution

Les anneaux optiques remplacent la majeure partie du câblage en cuivre. **La quantité de cuivre à extraire et à transformer diminue**, ainsi que la masse de câbles à transporter et à traiter en fin de vie. Le DT4 indique aussi que la diminution du nombre de composants réduit la chaleur dégagée et la consommation électrique du réseau.

### Q1.6

#### Solution

| Rubrique du DR1 | Principal avantage de la solution EcoFlex’IT® |
| --- | --- |
| Poids des composants | Moins de câbles à transporter et à manutentionner. La masse totale passe de 13,22 t à 0,94 t. |
| Impact écologique | Moindre usage de matière première. La longueur de câbles en cuivre quatre paires passe de 242,67 km à 10,20 km. |
| Durée d’installation | Déploiement plus rapide, de 614 à 157 jours dans le comparatif. |
| Consommation électrique | Baisse de la puissance absorbée et de la chaleur dissipée par port commuté. La puissance passe de 14,38 W à 9,94 W par port. |
| Surface utile | Suppression des locaux techniques d’étage du comparatif, de 11 à 0, et réaffectation de leur surface. |

### Q1.7

#### Solution

Le préfixe /16 réserve les 16 premiers bits au réseau. L’adresse du réseau est obtenue par un ET logique entre l’adresse IP et le masque.

| Ligne du DR2 | Octet 1 | Octet 2 | Octet 3 | Octet 4 |
| --- | --- | --- | --- | --- |
| Adresse IP | 172 | 20 | 25 | 45 |
| Adresse IP en binaire | 10101100 | 00010100 | 00011001 | 00101101 |
| Masque en binaire | 11111111 | 11111111 | 00000000 | 00000000 |
| Adresse réseau en binaire | 10101100 | 00010100 | 00000000 | 00000000 |
| Adresse réseau | 172 | 20 | 0 | 0 |

Le réseau est **172.20.0.0/16**. L’identifiant d’hôte de l’automate auquel le capteur est relié est **25.45**, soit **6 445** si les 16 bits sont lus comme un seul entier.

### Q1.8

#### Solution

Le capteur détecte **l’état de l’ouvrant**. Il indique si la fenêtre est ouverte ou fermée.

### Q1.9

#### Solution

Un **capteur tout ou rien** convient, car les deux états de la fenêtre se codent par deux niveaux. Le DT6 associe 0 à l’état ouvert et 1 à l’état fermé.

### Q1.10

#### Solution

La température varie de façon continue et doit être mesurée pour être comparée à la consigne. Le capteur analogique du DT5 fournit **une tension de 0 à 5 V proportionnelle à la température**.

### Q1.11

#### Solution

Le convertisseur analogique-numérique **transforme la tension en un nombre codé en binaire**. L’automate peut ainsi traiter la mesure, la comparer à la consigne et la communiquer au superviseur.

### Q1.12

#### Solution

De 0 à 50 °C inclus, il faut pouvoir distinguer 51 valeurs espacées de 1 °C. Un code sur $n$ bits offre $2^n$ valeurs. Cinq bits donnent 32 codes et six bits en donnent 64. **Le minimum est de 6 bits.**

### Q1.13

#### Solution

Sur le DR3, inscrire **`power = 1 ?`** dans le premier losange et **`T_int < T_des ?`** dans le second. Le rectangle de gauche reçoit **`heat input ← 1`**. Les deux branches « non » aboutissent au rectangle de droite, **`heat input ← 0`**.

La branche « non » du second test arrête le chauffage à l’égalité dans le DR3. Dans le diagramme d’états du DT6, les deux gardes de température sont strictes. À l’égalité, fenêtre fermée, l’état courant est conservé.

### Q1.14

#### Solution

La température intérieure cesse d’osciller près de 19 °C et chute **vers 15 min**. Le chauffage est alors arrêté. Dans le chronogramme du DR4, inscrire **fenêtre fermée** sur l’intervalle précédant la chute (niveau 1), puis **fenêtre ouverte** de ce basculement à la fin du relevé (niveau 0).

### Q1.15

#### Solution

Le capteur signale l’ouverture de la fenêtre et **interdit alors le chauffage de la pièce**. Il évite de chauffer pendant le renouvellement d’air par l’ouvrant et permet de reprendre la régulation selon la consigne après fermeture.

### Problématique 2 – Optimisation thermique des façades

### Q1.16

#### Solution

Pour la paroi verticale constituée du béton et de l’isolant, les résistances des deux couches et les résistances superficielles s’additionnent.

$$
R_t=R_{si}+R_{se}+\frac{e_{\text{béton}}}{\lambda_{\text{béton}}}+\frac{e_{\mathrm{isolant}}}{\lambda_{\mathrm{isolant}}}
$$

$$
R_t=\left(0{,}17+\frac{0{,}180}{1{,}750}+\frac{0{,}160}{0{,}032}\right)\,\mathrm{m^2{\cdot}K/W}
$$

$$
\boxed{R_t\approx 5{,}27\,\mathrm{m^2{\cdot}K/W}}
$$

À matériaux et épaisseurs identiques, **les deux positions de l’isolant donnent la même résistance thermique de la paroi courante**. L’ordre des deux couches laisse la somme inchangée. La couche d’acier de 5 mm du tableau DT7 n’entre pas dans ce calcul : son terme $e/\lambda$ vaut $0{,}0001\,\mathrm{m^2{\cdot}K/W}$, négligeable, et la question ne vise que le mur et l’isolant.

### Q1.17

#### Solution

Avec la valeur de $R_t$ imposée pour la suite, le flux surfacique vaut

$$
\varphi=\frac{T_i-T_e}{R_t}
$$

$$
\varphi=\frac{19-(-5)}{5{,}3}\,\mathrm{W/m^2}
$$

$$
\boxed{\varphi\approx 4{,}5\,\mathrm{W/m^2}}
$$

Le flux est dirigé **de l’intérieur vers l’extérieur**. Sur $1\,\mathrm{m^2}$, la puissance thermique perdue $\Phi$ vaut $S\varphi$, soit environ **4,5 W** pour chacune des deux dispositions.

### Q1.18

#### Solution

En isolation intérieure, les bandes claires du DT8 signalent des ponts thermiques **aux jonctions entre les planchers et les murs de façade**. Les baies et leurs pourtours présentent aussi des zones chaudes. Sur Australia, les bandes continues aux étages sont beaucoup moins marquées. Les zones claires se concentrent surtout autour des baies.

**L’isolation extérieure recouvre les nez de dalle** et maintient la continuité de l’isolant devant les jonctions plancher-façade. Elle réduit ainsi les pertes à ces jonctions. La comparaison porte sur la répartition des zones chaudes en tenant compte de l’échelle de chaque vue.

### Q1.19

#### Solution

Les trois modes de transmission sont **la conduction, la convection et le rayonnement**. La double peau perforée intercepte une partie du **rayonnement solaire** et limite ainsi l’échauffement de la façade et des locaux, tout en laissant passer de la lumière naturelle. Elle équipe les façades ensoleillées, où les apports solaires directs justifient cette protection.

### Q1.20

#### Solution

Sur le DR5, placer en **C** une flèche **verticale vers le bas** de norme **2 400 N**. À l’échelle des efforts (1 cm pour 500 N), cette force est représentée par une flèche de 4,8 cm.

Tracer la droite passant par les centres des articulations A et B. Le tirant isolé, de poids négligé, est soumis à deux forces aux articulations. À l’équilibre, elles sont colinéaires. **La droite support de l’action en B est $(AB)$.**

### Q1.21

#### Solution

L’attache inférieure est en équilibre sous trois forces coplanaires de supports non parallèles. Ces supports concourent en $I$, intersection de $(AB)$ et de la verticale passant par C. L’action du bâtiment en D est donc portée par $(DI)$, pratiquement horizontale sur le DR5.

$$
\vec F_C+\vec F_B+\vec F_D=\vec 0
$$

Du bout de la flèche du poids, tracer une parallèle à $(AB)$. Par l’origine de la flèche, tracer une parallèle à $(DI)$. Leur intersection donne le sommet restant du triangle.

Le côté parallèle à $(AB)$ représente l’action en B **dans le sens de B vers A**. Le côté parallèle à $(DI)$ revient vers l’origine de la flèche du poids. Il représente l’action en D, dirigée vers la gauche et de norme voisine de 750 N.

Le côté représentant l’action en B mesure environ 5,0 cm à l’échelle du DR5.

$$
\lVert\vec F_B\rVert\approx 2\,500\,\mathrm{N}
$$

Les deux tirants identiques se partagent cet effort par symétrie.

$$
F_{\mathrm{tirant}}=\frac{\lVert\vec F_B\rVert}{2}
$$

$$
\boxed{F_{\mathrm{tirant}}\approx 1\,250\,\mathrm{N}}
$$

### Q1.22

#### Solution

Avec l’effort majoré de 1 600 N et la section de $3\,200\,\mathrm{mm^2}$, la contrainte normale de traction vaut

$$
\sigma=\frac{F_{\mathrm{tirant}}}{S}
$$

$$
\sigma=0{,}50\,\mathrm{N/mm^2}
$$

$$
\boxed{\sigma=0{,}50\,\mathrm{MPa}}
$$

La contrainte est inférieure à la limite élastique de **275 MPa** donnée par le DT9. **L’acier S-275-JR convient en traction pour l’effort étudié.**

### Q1.23

#### Solution

L’isolation extérieure réduit les déperditions en hiver, y compris aux jonctions, et donc les besoins de chauffage. La double peau limite les apports solaires en été et réduit les besoins de rafraîchissement. Ces deux actions contribuent à limiter la consommation à 45 kWh d’énergie primaire par m² et par an. Avec les 10 kWh d’énergie primaire par m² et par an apportés par le photovoltaïque dans le bilan du DT2, la cible nette est de **35 kWh d’énergie primaire par m² et par an**.

## PARTIE 2 – Produire de l’énergie

### Problématique 1 – Comment s’effectue la conversion d’énergie solaire-électrique ?

### Q2.1

#### Solution

Le DT11 donne une production électrique réelle de 7 200 kWh en août 2012. Le rendement global de la conversion est le produit des trois rendements.

$$
\eta_{\mathrm{glob}}=\eta_1\eta_2\eta_3
$$

$$
\eta_{\mathrm{glob}}=0{,}1296
$$

En remontant à l’énergie solaire reçue par les panneaux, puis en divisant par les 31 jours du mois, on obtient la moyenne quotidienne suivante.

$$
E_{\mathrm{solaire,j}}=\frac{E_{\text{élec, août}}}{31\,\eta_{\mathrm{glob}}}
$$

$$
E_{\mathrm{solaire,j}}=\frac{7\,200}{31\times0{,}1296}\,\mathrm{kWh}
$$

$$
\boxed{E_{\mathrm{solaire,j}}\approx 1{,}79\times10^3\,\mathrm{kWh/j}}
$$

### Q2.2

#### Solution

La puissance crête de la centrale est la somme des puissances crêtes des 216 panneaux.

$$
P_{\mathrm{c,tot}}=N P_{\mathrm{c,panneau}}
$$

$$
P_{\mathrm{c,tot}}=216\times240\,\mathrm{Wc}
$$

$$
\boxed{P_{\mathrm{c,tot}}=51{,}84\,\mathrm{kWc}}
$$

### Q2.3

#### Solution

La surface d’un panneau est celle du rectangle de longueur 1,640 m et de largeur 0,990 m (DT12).

$$
S_{\mathrm{panneau}}=L\,l
$$

$$
\boxed{S_{\mathrm{panneau}}=1{,}6236\,\mathrm{m^2}}
$$

$$
S_{\mathrm{tot}}=N S_{\mathrm{panneau}}
$$

$$
\boxed{S_{\mathrm{tot}}\approx 351\,\mathrm{m^2}}
$$

### Q2.4

#### Solution

La crête positive en régime permanent est repérée sur le premier tracé du DT13.

$$
\boxed{U_{\max}\approx 325\,\mathrm{V}}
$$

Pour une tension sinusoïdale de 230 V efficaces, le calcul $U_{\max}=\sqrt{2}\,U_{\mathrm{eff}}$ donne aussi 325 V à l’unité près. Le repère de 325 V du DT13 confirme cette valeur, à la précision d’une lecture graphique, la tension simulée étant à commutations.

### Q2.5

#### Solution

Une fois le régime permanent établi, les tensions en entrée et en sortie du modulateur DC-DC se stabilisent respectivement autour de **280 V** et **325 V**. La sortie est supérieure à l’entrée. Le modulateur est donc **élévateur**. La tension d’entrée garde la même polarité malgré une légère ondulation. Les panneaux délivrent **une tension continue**.

### Problématique 2 – La production photovoltaïque du bâtiment permet-elle de rentrer dans la cible de production de 10 kWh ep/m²/an ?

### Q2.6

#### Solution

On somme les douze valeurs de la ligne « Production réelle » du DT11.

$$
E_{\text{élec, 2012}}=\sum_{m}E_{\text{élec},m}
$$

$$
E_{\text{élec, 2012}}=(1\,000+2\,100+4\,800+5\,000+7\,700+2\,000+6\,300+7\,200+4\,300+2\,600+1\,400+800)\,\mathrm{kWh}
$$

$$
\boxed{E_{\text{élec, 2012}}=45\,200\,\mathrm{kWh}}
$$

### Q2.7

#### Solution

Avec le coefficient d’équivalence donné,

$$
E_{\mathrm{ep}}=2{,}58\,E_{\text{élec, 2012}}
$$

$$
\boxed{E_{\mathrm{ep}}=116\,616\,\mathrm{kWh_{ep}}}
$$

Pour l’année 2012, on rapporte cette énergie aux $10\,000\,\mathrm{m^2}$ de surface du bâtiment.

$$
e_{\mathrm{ep}}=\frac{E_{\mathrm{ep}}}{S_{\text{bâtiment}}}
$$

$$
\boxed{e_{\mathrm{ep}}\approx 11{,}7\,\mathrm{kWh_{ep}/(m^2{\cdot}an)}}
$$

**La production de 2012 dépasse l’objectif de 10 kWh d’énergie primaire par m² et par an.**

### Problématique 3 – Comment l’impact environnemental de la production réelle photovoltaïque est-il minimisé ?

### Q2.8

#### Solution

On applique le facteur d’émission évitée à la production électrique réelle du mois d’août.

$$
m_{\mathrm{CO_2}}=k_{\mathrm{CO_2}}E_{\text{élec, août}}
$$

$$
m_{\mathrm{CO_2}}=0{,}089\times7\,200\,\mathrm{kg}
$$

Le produit vaut 640,8 kg, soit environ **$6{,}4\times10^2\,\mathrm{kg}$ de CO₂ évités**.

### Q2.9

#### Solution

On applique à la même production le facteur de matières radioactives évitées.

$$
m_{\mathrm{rad}}=k_{\mathrm{rad}}E_{\text{élec, août}}
$$

$$
m_{\mathrm{rad}}=0{,}0034\times7\,200\,\mathrm{g}
$$

Le produit vaut 24,48 g, soit environ **24 g de matières hautement radioactives à longue durée de vie évitées**.

### Q2.10

#### Solution

L’électricité photovoltaïque produite sur place se substitue à une partie de l’électricité du réseau. Avec les facteurs du sujet, cette production **évite des émissions de CO₂ et la production de matières hautement radioactives à longue durée de vie**. En août 2012, ces gains correspondent à environ 640 kg de CO₂ et 24 g de matières radioactives.

## Bilan

La supervision et la protection des façades réduisent les besoins énergétiques d’Australia. Dans le modèle de la paroi plane, sa résistance vaut environ $5{,}3\,\mathrm{m^2{\cdot}K/W}$. L’isolation extérieure améliore aussi la continuité aux jonctions. L’effort majoré retenu pour un tirant donne une contrainte très inférieure à la limite élastique de l’acier proposé. La production photovoltaïque réelle de 2012 atteint **45,2 MWh électriques**, soit **11,7 kWh d’énergie primaire par m² et par an** dans le bilan du sujet.
