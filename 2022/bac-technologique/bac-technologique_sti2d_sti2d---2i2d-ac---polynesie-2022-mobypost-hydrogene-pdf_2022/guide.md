# Bac technologique STI2D — 2I2D AC, Polynésie 2022 — MobyPost et l’hydrogène · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3724d01834814c1157ca434f2b8637369f0fabee#diff-06ae165c34c79388212f6909d5052dfabfd7c9e6da31675725a9a3ae1a3eb549) |

## Présentation du sujet

Cette épreuve de 4 h de la session Polynésie 2022 comprend une partie commune de 12 points (2 h 30 indicatives) et une partie Architecture et Construction de 8 points (1 h 30 indicative). Le dossier technique et les documents réponses sont fournis. Tous les documents réponses demandés sont à rendre. La calculatrice en mode examen ou sans mémoire est autorisée.

La partie commune suit l’hydrogène de sa production à ses usages. Les parties 1 et 2 décrivent la filière et la station MAHYTEC, puis la partie 4 applique un bilan énergétique au véhicule MobyPost. Le candidat traite ces trois parties et choisit entre la partie 3 sur le rendement de la chaîne et la partie 5 sur l’autonomie du refuge. Les deux choix sont résolus pour permettre de travailler l’un ou l’autre.

La partie spécifique étudie les ombres de l’ombrière photovoltaïque du centre de dialyse de Kamsar, puis les charges qu’elle transmet au sol. Les notions mobilisées sont la lecture d’un graphique, la trigonométrie dans le triangle rectangle, le poids surfacique ou linéique et la pression. L’enjeu est d’associer les bonnes données au bon plan, à la bonne coupe ou à la bonne fiche technique.

Dans les 2 h 30 de la partie commune, les relevés des parties 1 et 2 et les conversions de Q4.1 et Q4.4 sont des points de départ rapides. Pour la partie spécifique, on peut compter environ 40 min pour les ombres, 45 min pour les charges et 5 min pour vérifier les reports. Lire un document graphique avec son unité, son échelle et sa légende avant d’en extraire un résultat.

## Partie commune — L’hydrogène, vecteur énergétique d’avenir ?

**Partie 1 — Pourquoi utiliser la technologie à hydrogène dans une démarche de développement durable ?**

**Rappel de cours.** Le dihydrogène est un vecteur d’énergie. Il transporte ou stocke une énergie mobilisée lors de sa fabrication. Pour analyser une filière, situer la source primaire, le procédé de production, le stockage et l’usage final.

### Q1.1

> [!INDICATION]
> Relever dans le DT1.1 la valeur associée à l’échéance 2050. La mise en situation donne aussi un objectif propre à La Poste.

> [!INDICATION]
> Suivre le trajet de l’hydrogène en deux étapes, depuis sa fabrication jusqu’à la réaction dans la pile.

#### Solution

Le DT1.1 indique une **réduction mondiale de 60 % des émissions de CO₂ à l’horizon 2050**. La Poste peut réduire ses émissions en remplaçant des véhicules thermiques par des véhicules électriques à pile à combustible. En fonctionnement, la pile produit de l’électricité à partir d’hydrogène et de dioxygène et rejette de l’eau. La production locale d’hydrogène par électrolyse alimentée par des panneaux photovoltaïques limite également les émissions liées à sa fabrication.

> [!METHODE]
> Pour comparer des émissions, annoncer le périmètre. À bord, on examine les rejets de la pile. En amont, on regarde l’origine de l’électricité qui alimente l’électrolyse. L’objectif de 20 % d’ici 2025 cité dans la mise en situation concerne La Poste.

### Q1.2

> [!INDICATION]
> Se placer sur la colonne 2050 et identifier le segment « Mobilité » grâce à la légende.

> [!INDICATION]
> Construire le dénominateur à partir de tous les segments de cette même colonne.

#### Solution

Le DT1.2 prévoit **165 millions de tonnes d’hydrogène pur par an pour la mobilité en 2050**. En additionnant les six applications, la demande totale $D_{\text{tot}}$ vaut, en millions de tonnes par an,

$$
D_{\text{tot}} = 75 + 68 + 165 + 83 + 120 + 68
$$

soit 579 millions de tonnes par an. La part de la mobilité est le rapport de la demande de ce secteur à la demande totale.

$$
p_{\text{mobilité}} = \frac{165}{579}
$$

$$
\boxed{p_{\text{mobilité}} \simeq 28{,}5\,\%}
$$

> [!METHODE]
> Dans le DT1.2, chacun des six nombres inscrits dans la colonne de 2050 donne la demande d’un secteur. Pour les années précédentes, le nombre au-dessus de chaque colonne indique le total annuel. Pour calculer la part d’un secteur, diviser sa demande par la somme des demandes de l’année. Le résultat est un nombre sans unité, que l’on écrit en pourcentage.

### Q1.3

> [!INDICATION]
> Suivre les branches du DT1.3 en partant des sources d’énergie situées en haut du schéma.

> [!INDICATION]
> Situer les rejets de CO₂ dans la chaîne qui va de la ressource à l’hydrogène distribué.

#### Solution

Le DT1.3 présente les **énergies fossiles** (gaz naturel, charbon, pétrole), **l’énergie nucléaire** et les **énergies renouvelables** (hydraulique, éolien, solaire, géothermie et biomasse). Le schéma indique également des voies de production biologique.

L’utilisation d’une ressource fossile peut entraîner des **émissions de CO₂ lors de la fabrication de l’hydrogène**, par exemple lors du vaporeformage du gaz naturel. Le bilan carbone dépend ainsi de la filière de production.

> [!METHODE]
> Dans le schéma, la source et le procédé occupent des étages différents. Le gaz naturel est une ressource et le vaporeformage est un procédé. Pour l’électrolyse, l’impact dépend en particulier de la façon dont l’électricité a été produite.

**Partie 2 — Quels sont les éléments à prendre en compte pour satisfaire le déploiement de la technologie hydrogène de l’entreprise La Poste ?**

**Rappel de cours.** Le diagramme d’exigences relie chaque fonction à l’équipement capable de la réaliser. Les données de volume et de pression se lisent dans les blocs de stockage. La fonction de production se repère sur une autre branche du diagramme.

### Q2.1

> [!INDICATION]
> Repérer dans la rubrique « Produits » du DT1.4 la forme sous laquelle l’hydrogène est conservé et la gamme de pression de chaque solution.

#### Solution

D’après le DT1.4, MAHYTEC propose le **stockage d’hydrogène gazeux comprimé à haute pression** en réservoir composite et le **stockage à basse pression sous forme d’hydrures métalliques**, dit stockage solide.

> [!METHODE]
> Dans un hydrure métallique, l’hydrogène est absorbé par un matériau solide. La formulation « stockage solide » décrit donc le support de stockage.

### Q2.2

> [!INDICATION]
> Dans le DT1.5, isoler les deux blocs associés à l’exigence « Stocker de l’hydrogène ».

> [!INDICATION]
> Lire le nombre de réservoirs et distinguer les grandeurs données pour une unité et pour l’ensemble.

#### Solution

Le diagramme DT1.5 donne les caractéristiques suivantes.

| Technologie | Nombre de réservoirs | Volume unitaire | Volume total | Pression par réservoir |
| --- | ---: | ---: | ---: | ---: |
| Hydrogène gazeux comprimé | 1 | 850 L | **850 L** | **28 bar** |
| Hydrures métalliques | 2 | 5 L | **10 L** | **3 bar** |

> [!PIEGE]
> Des réservoirs individuels de même technologie réunis dans une station offrent des volumes qui s’additionnent. La pression demandée est celle de chaque réservoir. Veiller à lire les données de la station dans le DT1.5.

### Q2.3

> [!INDICATION]
> Suivre dans le DT1.5 le lien vers le bloc qui satisfait l’exigence « Produire de l’hydrogène ».

#### Solution

La station produit l’hydrogène avec un **électrolyseur d’eau à membrane échangeuse de protons (PEM), HyProvide P1**. Il utilise de l’électricité pour décomposer l’eau en dihydrogène et dioxygène.

> [!METHODE]
> Comparer les entrées et les sorties des deux convertisseurs. Dans l’électrolyseur, l’électricité permet de fabriquer le dihydrogène. Dans la pile à combustible, le dihydrogène déjà fabriqué permet de produire de l’électricité.

**Partie 3 (choix 1) — Quel est le rendement de la chaîne d’hydrogène « Power-to-H2-to-Power » ?**

**Rappel de cours.** Le Sankey décrit le chemin de l’énergie pour 1 kg d’hydrogène. La largeur du flux principal diminue aux conversions à mesure que des branches de pertes en sortent. Le rendement d’un constituant est le rapport de son énergie utile de sortie à son énergie d’entrée.

### Q3.1

> [!INDICATION]
> Extraire du DT1.6 la puissance électrique et le débit massique de production.

> [!INDICATION]
> Raisonner sur une heure. Quelle énergie a été consommée et quelle masse a été produite au bout de cette durée ?

#### Solution

Le DT1.6 indique un débit massique $\dot m_{\mathrm{H_2}}$ de **0,08988 kg d’hydrogène par heure** et une puissance électrique $P$ de **5,5 kW**. Pour une durée $t$ d’une heure, l’énergie consommée vaut

$$
E_{\text{1 h}} = Pt
$$

$$
\boxed{E_{\text{1 h}} = 5{,}5\,\mathrm{kWh}}
$$

La masse produite sur cette durée est de 0,08988 kg. En divisant l’énergie consommée par la masse produite, on obtient

$$
E_{\text{électrolyseur}} = \frac{P}{\dot m_{\mathrm{H_2}}}
$$

$$
\boxed{E_{\text{électrolyseur}} \simeq 61{,}2\,\mathrm{kWh/kg_{H_2}}}
$$

> [!METHODE]
> Une puissance en kW indique le nombre de kWh consommés par heure à puissance constante. Le temps se simplifie dans le rapport entre énergie et masse. Le quotient d’une puissance en kW par un débit en kg/h livre directement une énergie massique en kWh/kg.

### Q3.2

> [!INDICATION]
> Suivre la grande flèche du Sankey pour trouver l’entrée de la chaîne. Repérer ensuite la branche de perte placée entre la sortie de l’électrolyseur et le flux qui alimente la pile.

#### Solution

Sur le DR1.1, inscrire **61,2 kWh** dans le cadre « Électricité initiale » et **0,7 kWh** sur la branche « Détente ». Le diagramme est établi pour **1 kg d’hydrogène**.

> [!METHODE]
> Le sujet exprime les valeurs par kilogramme. Le diagramme est construit pour un kilogramme précis. Les nombres sont donc conservés et les cases se lisent en kWh. Vérifier que l’énergie restante après la détente a bien diminué de la valeur portée sur la branche.

### Q3.3

> [!INDICATION]
> Dans le DT1.7, choisir la colonne de l’AIRCELL 1000 ACS et chercher la consommation par unité d’énergie.

> [!INDICATION]
> Passer des grammes aux kilogrammes. Repérer l’opération qui transforme la grandeur en kg/kWh en une grandeur en kWh/kg.

#### Solution

Le DT1.7 donne la consommation massique $C_{\mathrm{PAC}}$ de l’AIRCELL 1000 ACS.

$$
\boxed{C_{\mathrm{PAC}} = 65\,\mathrm{g_{H_2}/kWh}}
$$

$$
C_{\mathrm{PAC}} = 0{,}065\,\mathrm{kg_{H_2}/kWh}
$$

L’énergie électrique produite par kilogramme est l’inverse de cette consommation spécifique.

$$
E_{\mathrm{PAC}} = \frac{1}{C_{\mathrm{PAC}}}
$$

$$
\boxed{E_{\mathrm{PAC}} \simeq 15{,}4\,\mathrm{kWh/kg_{H_2}}}
$$

Reporter **15,4 kWh** dans le cadre « Électricité PàC » du DR1.1.

> [!METHODE]
> Si 0,065 kg fournit 1 kWh, on demande combien de fois cette masse est contenue dans 1 kg. L’inversion du rapport change à la fois la valeur et l’unité.

### Q3.4

> [!INDICATION]
> Lire l’ordonnée du DT1.8 à l’abscisse 100 % et relever l’énergie qui arrive à la pile dans le DR1.1.

> [!INDICATION]
> Écrire le bilan de la pile seule. Comment relier l’énergie perdue à l’énergie entrante et à la fraction convertie ?

#### Solution

À 100 % de la puissance nominale, le DT1.8 donne un rendement $\eta_{\mathrm{PAC}}$ d’environ **52 %**. Le diagramme donne une énergie entrante de 29,6 kWh pour 1 kg d’hydrogène.

$$
E_{\text{pertes}} = (1-\eta_{\mathrm{PAC}})E_{\text{entrante}}
$$

$$
E_{\text{pertes}} = 0{,}48 \times 29{,}6\,\mathrm{kWh}
$$

$$
\boxed{E_{\text{pertes}} \simeq 14{,}2\,\mathrm{kWh}}
$$

Inscrire **14,2 kWh** sur la branche « Pertes PàC ».

> [!PIEGE]
> Les 100 % de l’axe horizontal désignent la puissance nominale de la pile. Son rendement se lit sur l’axe vertical. Pour calculer les pertes de la pile, prendre comme référence le flux entrant dans celle-ci, après la détente.

### Q3.5

> [!INDICATION]
> Suivre l’électricité qui sort de la pile en multipliant les rendements des équipements qu’elle traverse.

> [!INDICATION]
> Comparer le résultat au flux final du Sankey. Examiner ensuite les branches qui détournent le plus d’énergie du flux principal.

#### Solution

L’énergie électrique finale tient compte des rendements du convertisseur DC/DC et de l’ensemble onduleur-transformateur.

$$
E_{\text{finale}} = E_{\mathrm{PAC}}\,\eta_{\mathrm{DC/DC}}\,\eta_{\mathrm{DC/AC}}
$$

$$
E_{\text{finale}} \simeq 15{,}38 \times 0{,}98 \times 0{,}95\,\mathrm{kWh/kg_{H_2}}
$$

On obtient environ 14,3 kWh par kilogramme d’hydrogène. Le rendement de la chaîne est donc

$$
\eta = \frac{E_{\text{finale}}}{E_{\text{électrolyseur}}}
$$

$$
\eta \simeq \frac{14{,}3}{61{,}2}
$$

$$
\boxed{\eta \simeq 23{,}4\,\%}
$$

Ce résultat concorde avec le DR1.1. Les deux pertes principales sont celles de **l’électrolyseur (30,9 kWh)** et de **la pile à combustible (14,2 kWh)** pour 1 kg d’hydrogène. La chaîne restitue ainsi moins du quart de l’énergie électrique initiale.

Le bilan du DR1.1 se contrôle en additionnant les pertes d’électrolyse, de détente, de pile et de conversion finale. Pour 1 kg d’hydrogène, leur somme atteignant 46,9 kWh, il reste bien 14,3 kWh sur les 61,2 kWh d’entrée. Le rendement d’environ 70 % mentionné dans l’énoncé pour le stockage par batterie donne un ordre de grandeur pour la comparaison. L’intérêt de stocker sous forme d’hydrogène dépend aussi du service rendu, en particulier de la durée de stockage et de la possibilité de conserver un excédent de production.

> [!METHODE]
> Pour une chaîne en série, le rendement total est le produit des rendements des étages, car l’énergie de sortie d’un étage devient l’entrée du suivant. Ici, la production électrique par kilogramme obtenue en Q3.3 intègre déjà la conversion de la pile.

**Partie 4 — Quelle est l’autonomie d’un véhicule à hydrogène MobyPost et quels sont ses avantages ?**

**Rappel de cours.** Pour relier énergie et autonomie, ramener la consommation à une distance de référence, puis considérer l’énergie disponible au même endroit de la chaîne. Dans cette partie, les énergies utiles et la consommation de référence sont rapportées aux roues.

### Q4.1

> [!INDICATION]
> Chercher dans le DT1.10 la relation qui donne déjà l’énergie sur 100 km. Relever les trois données véhicule dans le DT1.11.

> [!INDICATION]
> Retrouver le nombre de joules correspondant à un kilowattheure à partir des watts et du nombre de secondes dans une heure.

#### Solution

Les deux véhicules ont les mêmes paramètres pour le calcul WLTP. Le DT1.10 donne, avec les unités du DT1.11,

$$
E_u = 19{,}2\,SC_x + 0{,}82\,C_rm + 0{,}011\,m
$$

$$
E_u = (19{,}2 \times 0{,}65 + 0{,}82 \times 0{,}012 \times 685 + 0{,}011 \times 685)\,\mathrm{MJ}
$$

On obtient 26,7554 MJ, soit environ **26,8 MJ pour 100 km**. Comme 1 kWh vaut 3,6 MJ, on divise la valeur non arrondie par 3,6.

$$
\boxed{E_u \simeq 7{,}43\,\mathrm{kWh}\ \text{pour }100\,\mathrm{km}}
$$

Dans la formule du cycle, le premier terme est aérodynamique. Le deuxième correspond à la résistance au roulement et le dernier à l’accélération. Pour la conversion finale, 1 kWh correspond à une puissance de 1 000 W pendant 3 600 s. Cela fait 3 600 000 J, soit 3,6 MJ.

### Q4.2

> [!INDICATION]
> Relever les masses du DT1.12 et associer chaque bloc à la bonne ligne du DR1.2.

> [!INDICATION]
> Former le bilan des masses qui entrent dans le total de 130 kg. Isoler la masse encore disponible.

#### Solution

Le DT1.12 donne 65 kg de batteries, 5,2 kg pour la pile, 5,1 kg pour son système de refroidissement et 1,8 kg pour le convertisseur DC/DC. Les équipements DC/AC sont identiques sur les deux véhicules. Le DR1.2 fixe à 130 kg le total des masses à comparer.

$$
m_{\text{réservoirs}} = m_{\text{total}} - m_{\text{batteries}} - m_{\text{pile et refroidissement}} - m_{\mathrm{DC/DC}}
$$

$$
m_{\text{réservoirs}} = (130-65-10{,}3-1{,}8)\,\mathrm{kg}
$$

$$
\boxed{m_{\text{réservoirs}} = 52{,}9\,\mathrm{kg}}
$$

| Équipement du DR1.2 | Véhicule à batteries | Véhicule à pile à combustible |
| --- | ---: | ---: |
| Batteries | 130 kg | 65 kg |
| Réservoirs à hydrures | Non équipé | **52,9 kg** |
| Pile et système de refroidissement | Non équipé | 10,3 kg |
| Convertisseurs DC/AC | Équipements identiques | Équipements identiques |
| Convertisseur DC/DC | Non équipé | 1,8 kg |
| Total des masses comparées | 130 kg | 130 kg |

### Q4.3

> [!INDICATION]
> Utiliser la capacité en grammes de dihydrogène par kilogramme d’hydrure et la masse disponible en Q4.2.

> [!INDICATION]
> Pour passer à l’énergie, remettre la masse de dihydrogène dans l’unité du pouvoir énergétique. Appliquer ensuite le rendement au bon endroit.

#### Solution

La masse des réservoirs vides étant négligée, on assimile les 52,9 kg à la masse d’hydrure. Avec la capacité massique de stockage $c_{\text{stock}}$, la masse de dihydrogène vaut

$$
m_{\mathrm{H_2}} = c_{\text{stock}}\,m_{\text{hydrures}}
$$

$$
m_{\mathrm{H_2}} = 9 \times 52{,}9\,\mathrm{g}
$$

$$
\boxed{m_{\mathrm{H_2}} = 476{,}1\,\mathrm{g}}
$$

La masse utilisable est de 0,4761 kg. Si $e_{\mathrm{H_2}}$ désigne le pouvoir énergétique massique du dihydrogène, alors

$$
E_{\text{stockée}} = m_{\mathrm{H_2}}\,e_{\mathrm{H_2}}
$$

$$
E_{\text{stockée}} = 0{,}4761\times 33\,\mathrm{kWh}
$$

$$
\boxed{E_{\text{stockée}} \simeq 15{,}7\,\mathrm{kWh}}
$$

$$
E_{\text{roues}} = \eta E_{\text{stockée}}
$$

$$
E_{\text{roues}} \simeq 0{,}32\times 15{,}7\,\mathrm{kWh}
$$

$$
\boxed{E_{\text{roues}} \simeq 5{,}0\,\mathrm{kWh}}
$$

> [!PIEGE]
> Le rendement de 32 % couvre le trajet de l’énergie du réservoir aux roues. Le rendement de la partie 3 porte sur la chaîne électricité-hydrogène-électricité, qui commence par la fabrication du dihydrogène.

### Q4.4

> [!INDICATION]
> Déterminer le budget utile total permis par les deux réserves d’énergie.

> [!INDICATION]
> Traiter la distance par proportionnalité en reprenant la consommation imposée pour 100 km.

#### Solution

Avec les valeurs imposées, les deux sources embarquées fournissent ensemble **9,6 kWh utiles**. Pour une consommation utile de 7,5 kWh sur la distance de référence $d_{\text{réf}}$ de 100 km, l’autonomie vaut

$$
d = d_{\text{réf}}\frac{E_{\text{pile}} + E_{\text{batteries}}}{E_{100}}
$$

$$
d = 100\frac{5+4{,}6}{7{,}5}\,\mathrm{km}
$$

$$
\boxed{d = 128\,\mathrm{km}}
$$

Cette valeur est celle du modèle comparatif WLTP de la partie 4.

La mise en situation annonce 40 à 50 km pour les véhicules de l’expérimentation en tournée, avec un autre cadre d’usage que celui du modèle WLTP.

> [!PIEGE]
> La question impose ses propres valeurs de calcul pour l’énergie disponible et pour les 100 km. Repartir de ces valeurs permet de poursuivre l’épreuve quel que soit le résultat des questions précédentes.

### Q4.5

> [!INDICATION]
> Chercher dans le DT1.13 les arguments relatifs au stockage et ceux relatifs à la motorisation. Relier l’un d’eux à l’autonomie calculée.

#### Solution

L’hydrogène peut **prolonger l’autonomie**. Dans le modèle à masse totale comparable, sa réserve apporte 5 kWh utiles en plus de la réserve de la batterie embarquée. Le DT1.13 souligne aussi le **remplissage rapide**, le faible effet des conditions climatiques sur l’usage et l’adaptation à une large gamme de puissances. La propulsion électrique fournit un couple rapidement, fonctionne avec un bon rendement à bord et est silencieuse. Les émissions directes de CO₂ à l’usage sont nulles et l’hydrogène peut être produit localement, comme sur les plateformes de La Poste. Le bilan énergétique complet dépend du mode de production et des conversions.

> [!METHODE]
> Le calcul de Q4.4 permet de chiffrer la contribution de la réserve d’hydrogène. Rapporter ses 5 kWh utiles au besoin de 7,5 kWh pour 100 km donne environ 67 km dans ce modèle. Pour l’argument environnemental, préciser si l’on parle des rejets pendant le trajet ou de la fabrication du carburant.

**Partie 5 (choix 2) — Quelles perspectives énergétiques apporte l’utilisation de cette station à hydrogène sur un site isolé ?**

**Rappel de cours.** Le refuge combine une production variable et une réserve. Une irradiation en kWh/m² par jour devient une énergie journalière après multiplication par la surface. L’autonomie, en jours, s’obtient en divisant une énergie utilisable par un besoin en kWh par jour.

### Q5.1

> [!INDICATION]
> Garder les mois d’ouverture du refuge dans le tableau du DT1.14 et choisir la valeur la plus faible.

> [!INDICATION]
> Transformer l’irradiation en énergie reçue par les modules, puis suivre les deux conversions successives jusqu’aux usages.

#### Solution

De juin à septembre, les irradiations journalières moyennes du DT1.14 sont respectivement 5,62, 5,37, 4,91 et 4,03 kWh/m². La valeur minimale est celle de **septembre, 4,03 kWh/m² par jour**.

Avec la surface totale $S$ des panneaux et leur rendement $\eta_{\mathrm{PV}}$, l’énergie électrique journalière en sortie des panneaux vaut

$$
E_{\mathrm{PV}} = I_{\min} S \eta_{\mathrm{PV}}
$$

$$
E_{\mathrm{PV}} = 4{,}03\times 9{,}8\times 0{,}204\,\mathrm{kWh}
$$

$$
\boxed{E_{\mathrm{PV}} \simeq 8{,}06\,\mathrm{kWh}}
$$

À la sortie du local technique, il reste

$$
E_{\text{usages}} = \eta_{\text{local}}E_{\mathrm{PV}}
$$

$$
E_{\text{usages}} \simeq 0{,}70\times 8{,}06\,\mathrm{kWh}
$$

$$
\boxed{E_{\text{usages}} \simeq 5{,}64\,\mathrm{kWh}}
$$

Les 9,8 m² représentent déjà la surface des six panneaux. Ils reçoivent environ 39,5 kWh de rayonnement lors de la journée moyenne de septembre.

> [!PIEGE]
> Les valeurs du tableau sont des irradiations journalières moyennes propres à chaque mois. Le minimum recherché se prend dans les quatre mois d’ouverture. Une durée d’un mois interviendrait pour un bilan mensuel.

### Q5.2

> [!INDICATION]
> Mettre en regard l’énergie disponible à la sortie du local technique et les besoins de la même journée. Examiner ensuite ce que représente la valeur de septembre.

#### Solution

Avec **5,64 kWh produits pour 5,5 kWh consommés**, les besoins sont couverts pour la journée moyenne du mois le moins irradié de la période d’ouverture. La marge est de seulement 0,14 kWh par jour. Pendant plusieurs journées de faible ensoleillement, l’énergie photovoltaïque peut être insuffisante. Une **plus grande capacité de stockage** permet de reporter des excédents de production vers ces journées.

> [!METHODE]
> Une moyenne mensuelle de production permet de comparer des bilans moyens. Pour l’autonomie sur plusieurs jours, il faut suivre le niveau de la réserve. Elle se vide lorsque la consommation dépasse la production et se remplit lorsque la situation s’inverse.

### Q5.3

> [!INDICATION]
> Lire la masse d’hydrogène d’un réservoir et le nombre de réservoirs dans le DT1.15.

> [!INDICATION]
> Mettre la masse dans l’unité employée par le fabricant pour la consommation spécifique. En déduire le nombre de kilowattheures que la pile peut délivrer.

#### Solution

Le DT1.15 indique deux réservoirs de 2,3 kg, soit **4,6 kg d’hydrogène**, et une consommation de **65 g d’hydrogène par kWh** pour la pile. L’énergie électrique produite à la sortie de la pile est

$$
E_{\text{pile}} = \frac{m_{\mathrm{H_2}}}{C_{\mathrm{PAC}}}
$$

$$
E_{\text{pile}} = \frac{4\,600}{65}\,\mathrm{kWh}
$$

$$
\boxed{E_{\text{pile}} \simeq 70{,}8\,\mathrm{kWh}}
$$

### Q5.4

> [!INDICATION]
> Sur le schéma d’après 2015, repérer les équipements inclus dans les 72 % et localiser le départ et l’arrivée de cette portion de chaîne.

> [!INDICATION]
> Comparer l’énergie disponible à ce que consomment ensemble les deux sorties en une journée.

#### Solution

Le rendement de 72 % s’applique de la sortie de la pile jusqu’aux usages. Avec les réservoirs pleins et pour une autonomie assurée par le stock seul,

$$
E_{\text{disponible}} = \eta_{\text{global}} E_{\text{pile}}
$$

$$
E_{\text{disponible}} \simeq 0{,}72\times 70{,}8\,\mathrm{kWh}
$$

$$
\boxed{E_{\text{disponible}} \simeq 51{,}0\,\mathrm{kWh}}
$$

En appelant $E_j$ le besoin journalier, l’autonomie du stock vaut

$$
N = \frac{E_{\text{disponible}}}{E_j}
$$

$$
N \simeq \frac{51{,}0}{5{,}5}
$$

$$
\boxed{N \simeq 9{,}3\,\text{jours}}
$$

**Cette autonomie est inférieure à l’objectif de 11 à 12 jours.**

Chaque sortie emprunte le convertisseur DC/DC, la batterie puis le convertisseur adapté aux usages. Le produit des trois rendements de 95 %, 80 % et 95 % est 72,2 %, arrondi à 72 % dans l’énoncé. Les 11 à 12 jours correspondent à un besoin de 60,5 à 66 kWh.

> [!PIEGE]
> Les 72 % concernent le trajet électrique de la sortie de la pile jusqu’aux appareils. Le fonctionnement de la pile est déjà pris en compte par la consommation spécifique utilisée en Q5.3.

### Q5.5

> [!INDICATION]
> Choisir une grandeur modifiable dans le rapport énergie disponible sur besoin journalier.

> [!INDICATION]
> Si le choix porte sur le stockage, remonter du besoin cumulé à l’électricité que la pile devra produire puis à la masse d’hydrogène.

#### Solution

Une solution consiste à **augmenter la masse d’hydrogène stockée**. Pour $N$ jours, en conservant la consommation spécifique de la pile et le rendement de la chaîne aval, la masse requise vaut

$$
m_{\mathrm{H_2,req}} = \frac{N E_j C_{\mathrm{PAC}}}{\eta_{\text{global}}}
$$

Il faut environ **5,46 kg pour 11 jours** et **5,96 kg pour 12 jours**, soit une capacité totale d’environ **6,0 kg** pour couvrir 12 jours. Il faut pouvoir remplir cette réserve pendant la fermeture du refuge.

Une action sur la consommation est également possible. Avec les réservoirs existants, l’énergie utile de 51 kWh couvrirait 12 jours si le besoin descendait à environ 4,25 kWh par jour.

## Partie spécifique — Architecture et Construction — Centre de dialyse de Guinée

**Partie A — Validation du choix de l’ombrière et de ses caractéristiques**

**Rappel de cours.** L’élévation du Soleil est mesurée par rapport à l’horizontale. Dans une coupe, le rayon passant par un bord de toiture et sa projection verticale au sol délimitent un triangle rectangle. La hauteur et l’élévation suffisent ainsi à calculer un recul horizontal.

### QA.1

> [!INDICATION]
> Associer chaque flèche du DR2.1 à la forme qu’elle désigne. S’appuyer sur la description de la mise en situation pour identifier les volumes techniques.

#### Solution

Sur le DR2.1, compléter les cadres comme suit.

| Cadre | Élément à inscrire |
| --- | --- |
| En haut à droite, flèche vers la couverture quadrillée | **Panneaux photovoltaïques** |
| En dessous, flèche vers le poteau en rive | **Ombrière** |
| À gauche, flèche vers le conteneur abrité | **Salle de dialyse** |
| Premier cadre près du module de droite, flèche vers les cylindres | **Réservoirs d’hydrogène** |
| Dernier cadre, flèche vers le module sous les réservoirs | **Production d’énergie** |

### QA.2

> [!INDICATION]
> Suivre le repère de Kamsar sur le DT2.1 jusqu’à la légende cartographique.

> [!INDICATION]
> Décomposer le code en deux lettres, puis vérifier les critères par les températures et les pluies du DT2.2.

#### Solution

La carte du DT2.1 associe Kamsar au code **Am**, soit un **climat tropical de mousson**. Selon ce document, le climat tropical (A) se caractérise par des températures mensuelles moyennes supérieures à 18 °C, l’absence de saison hivernale et des précipitations annuelles supérieures à l’évaporation annuelle. Pour le régime de mousson (m), les précipitations annuelles dépassent 1 500 mm et le mois le plus sec reçoit moins de 60 mm. Le DT2.2 confirme ces deux seuils avec 2 049 mm par an et des mois secs à 0 mm.

La somme des douze précipitations mensuelles donne le cumul auquel s’applique le seuil de 1 500 mm. Le cumul et la forte concentration des pluies, au-delà de 400 mm par mois de juillet à septembre, sont cohérents avec le régime de mousson.

### QA.3

> [!INDICATION]
> Imaginer deux dispositifs qui interceptent le rayonnement avant qu’il atteigne les parois. Examiner la toiture et les façades.

#### Solution

On peut **installer une ombrière au-dessus des conteneurs** pour intercepter le rayonnement direct sur la toiture et **poser des brise-soleil extérieurs sur les façades exposées** pour protéger les parois et les ouvertures.

La hauteur du Soleil varie selon l’heure et la saison. Un débord horizontal est efficace contre un Soleil haut, tandis que les protections extérieures en façade peuvent intercepter des rayons plus bas. Ces dispositifs limitent l’échauffement avant que le rayonnement n’atteigne les parois ou les vitrages.

### QA.4

> [!INDICATION]
> Regarder l’ensemble des douze colonnes du DT2.2. Comparer en particulier le mois le plus frais de la saison des pluies aux mois les plus chauds.

#### Solution

Le DT2.2 donne des températures mensuelles moyennes de **25,3 à 27,4 °C** et des moyennes des maximales de **27,3 à 31,7 °C**. La chaleur persiste pendant la saison sèche et la saison des pluies. **L’ombrière doit donc protéger le bâtiment toute l’année** pour limiter les apports solaires et les besoins de climatisation.

En août, mois le plus frais d’après la température moyenne, la moyenne des maximales reste à 27,3 °C.

> [!METHODE]
> Pour justifier « toute l’année », partir de la valeur la plus basse observée sur les douze mois. Si elle reste élevée, l’argument vaut pour l’ensemble de la période.

### QA.5

> [!INDICATION]
> Dans chaque graphique du DT2.3, identifier la courbe de la date indiquée et repérer l’axe des élévations. Où se trouve l’horizon sur cet axe ?

> [!INDICATION]
> Encadrer les croisements à l’aide des heures voisines. Pour l’élévation, partir du repère 13 h et projeter le point sur l’axe vertical.

#### Solution

Sur le DT2.3, on repère les intersections de chaque trajectoire avec l’horizontale d’élévation nulle. Les heures sont estimées à partir des repères horaires voisins. L’élévation se lit au point de 13 h et celle de juin est confirmée par la coupe du DR2.2.

| Ligne du DR2.2 | 21 juin | 21 décembre |
| --- | --- | --- |
| Lever du Soleil | **Vers 6 h 40** | **Vers 7 h 15** |
| Coucher du Soleil | **Vers 19 h 20** | **Vers 18 h 40** |
| Élévation à 13 h | **77°, Soleil au nord** | **55°, Soleil au sud** |

En juin, les points de 7 h et de 19 h se trouvent encore au-dessus de l’horizon. La courbe coupe donc l’horizon avant 7 h le matin et après 19 h le soir. En décembre, le point de 7 h est sous l’horizon et celui de 8 h au-dessus. Le soir, les deux repères qui encadrent l’intersection sont 18 h et 19 h. Le graphique permet une interpolation approximative entre ces repères.

> [!PIEGE]
> L’azimut donne la direction sur l’horizontale, tandis que l’élévation donne l’angle au-dessus de celle-ci. L’angle à communiquer se lit sur l’axe vertical. Le zénith géométrique correspond à une élévation de 90° et les valeurs à 13 h sont ici des élévations proches de la culmination.

### QA.6

> [!INDICATION]
> Sur le DR2.2, repérer le bord de toiture qui reçoit le Soleil venant du sud en décembre.

> [!INDICATION]
> Prolonger le rayon limite jusqu’au sol. La cote à relever est horizontale et part du pied de la verticale du bord de toiture.

#### Solution

Sur le DR2.2, placer l’origine du tracé au bord sud de l’ombrière, du côté bas à 3 m du sol. Tracer le rayon à **55° par rapport à l’horizontale**, du bord de toiture vers le sol en direction du nord. La limite d’ombre est l’intersection de ce rayon avec le sol.

Le schéma place le bord de toiture en B, le pied de sa verticale en V et la limite d’ombre sur le sol en T.

```text
Nord (salle)                         Sud
                         B *
                          /|
                        /  | 3 m
                      /    |
Sol -----------------T-----V--------------
```

Mesurer la distance horizontale de ce point au pied de la verticale du bord sud. Environ **2,1 cm à l’échelle 1/100** correspondent à un **surplomb minimal d’environ 2,1 m au sud**, pour le cas étudié à 13 h.

Pour porter l’angle au rapporteur, on peut tracer d’abord la demi-droite dirigée vers le Soleil, au-dessus de l’horizontale du côté sud. Son prolongement en sens inverse est le rayon qui atteint le sol. Placer la façade sud au nord du point d’intersection la met dans l’ombre portée à cette date et à cette heure.

> [!METHODE]
> Sur l’original à l’échelle 1/100, 1 cm représente 1 m. Si le dessin a été redimensionné, utiliser la cote de 3 m comme étalon et multiplier ces 3 m par le rapport entre la longueur horizontale mesurée et la hauteur mesurée sur l’image.

### QA.7

> [!INDICATION]
> Dessiner le triangle formé par le bord de toiture, sa projection verticale et l’intersection avec le sol.

> [!INDICATION]
> Choisir la relation de trigonométrie faisant intervenir les deux côtés de l’angle droit.

#### Solution

Dans le triangle rectangle de la coupe, la hauteur $h$ de 3 m est le côté opposé à l’angle $\alpha$ et le surplomb $L_s$ est le côté adjacent.

$$
\tan\alpha = \frac{h}{L_s}
$$

$$
L_s = \frac{h}{\tan\alpha}
$$

$$
L_s = \frac{3}{\tan(55^\circ)}\,\mathrm{m}
$$

$$
\boxed{L_s \simeq 2{,}10\,\mathrm{m}}
$$

> [!PIEGE]
> Saisir l’angle en degrés dans la calculatrice. La comparaison avec la mesure à l’échelle de QA.6 permet de vérifier l’ordre de grandeur.

### QA.8

> [!INDICATION]
> Repérer sur chaque vue de simulation de quel côté l’ombre s’écarte le plus de la verticale des bords de l’ombrière.

> [!INDICATION]
> Utiliser le côté d’où vient le Soleil et comparer les angles des deux dates où il est du même côté.

#### Solution

| Date de la simulation à 13 h | Numéro sur le DR2.3 | Sens de projection de l’ombre |
| --- | ---: | --- |
| 21 mars et 21 septembre | **2** | Léger décalage vers le nord, Soleil à 80° au sud |
| 21 juin | **3** | Décalage vers le sud, Soleil à 77° au nord |
| 21 décembre | **1** | Décalage vers le nord plus marqué, Soleil à 55° au sud |

La salle doit être en retrait sous l’ombrière. Côté sud, le cas dimensionnant est le 21 décembre, avec un débord minimal de **2,10 m**. Pour le côté nord, le cas de juin à 13 h se calcule avec la hauteur de 4,76 m de la rive haute.

$$
L_{\text{nord}} = \frac{4{,}76}{\tan(77^\circ)}\,\mathrm{m}
$$

$$
\boxed{L_{\text{nord}} \simeq 1{,}10\,\mathrm{m}}
$$

Sur la coupe du DR2.2 au 1/100, on mesure environ 2,4 cm au sud et 1,5 cm au nord. Les débords correspondants de **2,4 m au sud et 1,5 m au nord** dépassent les deux minima. La position représentée protège donc les deux façades à 13 h aux quatre dates étudiées, comme le montrent les simulations.

La protection des façades est et ouest se vérifie avec les rayons plus bas du matin et de l’après-midi.

> [!METHODE]
> Sur le DR2.3, la rive basse correspond au côté sud. Les pieds des poteaux servent de repères de projection pour lire le déplacement de l’ombre. Avec une même hauteur et une même orientation, une élévation plus basse allonge le débord nécessaire. Au sud, l’élévation de 80° aux équinoxes conduit à un recul d’environ 0,53 m.

**Partie B — Détermination de la descente de charges de l’ombrière dans le but de dimensionner les fondations**

**Rappel de cours.** La charge surfacique d’une couverture se multiplie par la surface reprise par un poteau. Le poids linéique d’un profilé se multiplie par la longueur reprise. La charge totale descend jusqu’à la semelle, puis se traduit par une pression moyenne sur le sol.

### QB.1

> [!INDICATION]
> Dans le DT2.4, relever la masse et les deux dimensions qui déterminent la surface de captation d’un panneau.

> [!INDICATION]
> Convertir les cotes en mètres avant de diviser la masse par l’aire. Passer ensuite de la masse au poids avec la valeur de la pesanteur donnée.

#### Solution

Le DT2.4 indique une masse de 18,6 kg pour un panneau de 1,685 m sur 1,000 m.

$$
\mu_{\mathrm{PV}} = \frac{m_{\mathrm{PV}}}{S_{\mathrm{PV}}}
$$

$$
\mu_{\mathrm{PV}} = \frac{18{,}6}{1{,}685\times 1{,}000}\,\mathrm{kg/m^2}
$$

$$
\boxed{\mu_{\mathrm{PV}} \simeq 11{,}04\,\mathrm{kg/m^2}}
$$

Le poids surfacique vaut $g\mu_{\mathrm{PV}}$ en N/m². Avec $g$ donné à 10 m/s², on obtient

$$
\boxed{q_{\mathrm{PV}} \simeq 0{,}1104\,\mathrm{kN/m^2}}
$$

Le poids surfacique des rails est **0,12 kN/m²**, lu sur le DT2.4.

> [!METHODE]
> Avec $g=10\,\mathrm{m/s^2}$, une masse de 1 kg correspond à un poids de 10 N, soit 0,010 kN. Le même facteur de conversion s’applique aux masses en kg/m². La charge des rails figure déjà en kN/m² sur la fiche.

### QB.2

> [!INDICATION]
> Lire la ligne qui correspond au bac acier de l’épaisseur demandée.

> [!INDICATION]
> Pour l’acier de structure, relever le type de chaque profilé sur le plan avant de chercher sa masse dans le tableau du DT2.6.

#### Solution

On multiplie les masses surfaciques et linéiques par $g$ pour obtenir des poids en N/m² et N/m, puis on divise par 1 000 pour les exprimer en kN/m² et kN/m. Les profilés sont identifiés sur le DT2.7, leurs masses sur le DT2.6 et celle du bac acier sur le DT2.5.

| Élément | Masse surfacique ou linéique | Poids à reporter sur le DR2.4 |
| --- | ---: | ---: |
| Bac acier de 1 mm | 8,95 kg/m² | **0,0895 kN/m²** |
| Poteaux et traverses IPE 240 | 31,3 kg/m | **0,313 kN/m** |
| Pannes IPE 160 | 16,1 kg/m | **0,161 kN/m** |

> [!PIEGE]
> La colonne « Poids » du DT2.6 a pour unité le kg/m, qui mesure ici une masse linéique. Après multiplication par la pesanteur et conversion en kN, le poids linéique pourra être multiplié par une longueur.

### QB.3

> [!INDICATION]
> Tracer la ligne à mi-distance des deux files de poteaux. Dans l’autre direction, partager chaque travée en deux.

> [!INDICATION]
> Comparer le nombre de demi-travées attribuées à P1 et à P3. Convertir ensuite les longueurs en surfaces avec la même largeur pour les deux poteaux.

#### Solution

Sur le DR2.4, les deux surfaces s’arrêtent transversalement à mi-distance entre les deux files de poteaux, soit à 5,00 m de la file P1–P5. Longitudinalement, la surface de P1 s’étend de la rive à mi-distance entre P1 et P2. Celle de P3 s’étend du milieu de P2–P3 au milieu de P3–P4. L’entraxe longitudinal lu sur le DT2.7 est de 8,25 m.

```text
P1              P2              P3              P4              P5
+-------+-------o-------+-------o-------+-------o---------------o
|  P1   |               |      P3       |
+-------+---------------+---------------+------------------------ Axe médian
```

| Rectangle à tracer | Longueur | Largeur |
| --- | ---: | ---: |
| Autour de P1, de la rive au milieu de P1–P2 | 4,125 m | 5,00 m |
| De part et d’autre de P3, entre les deux milieux | 8,25 m | 5,00 m |

$$
S_{\mathrm{P1}} = 4{,}125\times 5{,}00\,\mathrm{m^2}
$$

$$
\boxed{S_{\mathrm{P1}} \simeq 20{,}6\,\mathrm{m^2}}
$$

$$
S_{\mathrm{P3}} = 8{,}25\times 5{,}00\,\mathrm{m^2}
$$

$$
\boxed{S_{\mathrm{P3}} \simeq 41{,}3\,\mathrm{m^2}}
$$

Les poteaux intermédiaires **P2, P3, P4, P7, P8 et P9** reprennent les plus fortes charges de toiture. Leur surface d’influence est environ deux fois celle des poteaux d’extrémité.

Vérification sur l’ensemble du plan. Les quatre zones de coin et les six zones intermédiaires totalisent 330 m² dans le modèle par entraxes, ce qui correspond aux quatre travées de 8,25 m sur une largeur de 10,00 m.

> [!METHODE]
> La surface d’influence délimite la fraction de toiture dont on attribue le chargement à l’appui étudié dans cette descente de charges. On trace d’abord les limites de partage sur le plan, puis on applique les cotes du plan à la zone bien identifiée.

### QB.4

> [!INDICATION]
> Compter sur le plan les pannes qui traversent la demi-largeur portée par P3 et mesurer leur longueur attribuée d’après QB.3.

> [!INDICATION]
> Pour la traverse, transformer la coupe en un triangle rectangle. Relever sur la perspective les hauteurs des deux files et la distance horizontale entre elles.

#### Solution

La demi-largeur reprise par P3 comporte quatre lignes de pannes IPE 160. Pour chacune, la longueur prise en compte est de 8,25 m, somme des deux demi-travées adjacentes.

$$
\ell_{\text{pannes}} = 4 \times 8{,}25\,\mathrm{m}
$$

$$
\boxed{\ell_{\text{pannes}} = 33\,\mathrm{m}}
$$

La traverse IPE 240 est inclinée. Sa moitié reprise par P3 a une projection horizontale de 5,00 m et un dénivelé de 0,88 m, obtenu à partir des hauteurs 4,760 m et 3,000 m. D’après le théorème de Pythagore,

$$
\ell_{\text{traverse}} = \sqrt{5{,}00^2 + 0{,}88^2}\,\mathrm{m}
$$

$$
\ell_{\text{traverse}} \simeq 5{,}077\,\mathrm{m}
$$

Le DR2.4 retient **5,07 m** pour la demi-traverse. P3 est dans la file haute, d’où **4,76 m** pour la longueur de poteau à prendre en compte.

Les charges linéiques s’appliquent à la longueur mesurée sur l’axe du profilé. Les 5,00 m trouvés en QB.3 sont la projection horizontale de la demi-traverse, utilisée pour délimiter la surface sur le plan.

### QB.5

> [!INDICATION]
> Pour chaque ligne du DR2.4, décider si la donnée à multiplier par le poids est une surface ou une longueur.

> [!INDICATION]
> Former le total des charges permanentes, puis traiter la charge d’exploitation avec la surface imposée.

#### Solution

Pour une charge surfacique $q_i$, la contribution au pied de P3 est $G_i=q_i S_{\mathrm{P3}}$. Pour un élément de poids linéique $p_i$ et de longueur portée $\ell_i$, elle est $G_i=p_i\ell_i$. On utilise la surface imposée de 41 m² et les données retenues pour le DR2.4.

| Élément | Poids surfacique (kN/m²) | Surface (m²) | Poids linéique (kN/m) | Longueur (m) | Charge (kN) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Panneaux photovoltaïques | 0,1104 | 41 | — | — | 4,53 |
| Rails | 0,12 | 41 | — | — | 4,92 |
| Bac acier | 0,0895 | 41 | — | — | 3,67 |
| Pannes IPE 160 | — | — | 0,16 | 33 | 5,28 |
| Traverse IPE 240 | — | — | 0,31 | 5,07 | 1,57 |
| Poteau IPE 240 | — | — | 0,31 | 4,76 | 1,48 |

La somme des contributions avant arrondi des lignes donne les charges permanentes.

$$
\boxed{G \simeq 21{,}44\,\mathrm{kN}}
$$

$$
Q = 1{,}5\times 41\,\mathrm{kN}
$$

$$
\boxed{Q = 61{,}5\,\mathrm{kN}}
$$

> [!PIEGE]
> Les 41 m² imposés par QB.5 servent aux charges surfaciques. Chaque charge linéique utilise sa propre longueur. Présenter les permanentes et l’exploitation avec leurs totaux respectifs pour appliquer ensuite les deux coefficients de pondération.

### QB.6

> [!INDICATION]
> Appliquer la combinaison de charges ELU aux deux totaux de QB.5.

> [!INDICATION]
> Isoler la surface dans la relation entre force, pression et surface. Vérifier l’unité à donner à la force pour une pression en N/mm².

#### Solution

La charge à l’état limite ultime est

$$
F = 1{,}35\,G + 1{,}50\,Q
$$

$$
F = (1{,}35\times 21{,}44 + 1{,}50\times 61{,}5)\,\mathrm{kN}
$$

$$
\boxed{F \simeq 121{,}2\,\mathrm{kN}}
$$

Avec la pression admissible $\sigma_{\mathrm{adm}}$ de 0,1 N/mm² et la force convertie en newtons, la section minimale est

$$
S_{\min} = \frac{F}{\sigma_{\mathrm{adm}}}
$$

$$
S_{\min} \simeq \frac{121\,200}{0{,}1}\,\mathrm{mm^2}
$$

$$
\boxed{S_{\min} \simeq 1{,}212\times 10^6\,\mathrm{mm^2}}
$$

Une semelle de section supérieure à la section minimale répartit la même force sur une aire plus grande. Dans le modèle du sujet, cela abaisse la pression moyenne sur le sol. Reporter la charge pondérée en kN dans la case ELU du DR2.4.

> [!METHODE]
> Pour contrôler les unités avant le calcul, écrire la surface comme le quotient d’une force en newtons par une pression en newtons par millimètre carré. Les newtons se simplifient et il reste des millimètres carrés.

### QB.7

> [!INDICATION]
> Revenir au volume d’un plot de section constante. Préparer d’abord une aire en m² et une hauteur en m.

> [!INDICATION]
> Compter les poteaux sur le DT2.7 pour passer du volume d’une fondation à celui de l’ombrière.

#### Solution

La section vaut environ 1,212 m² et la hauteur du plot est de 0,850 m. Avec un volume $V_1$ égal au produit de la section par la hauteur, on obtient

$$
V_1 \simeq 1{,}212\times 0{,}850\,\mathrm{m^3}
$$

$$
\boxed{V_1 \simeq 1{,}03\,\mathrm{m^3}}
$$

Le plan comporte dix poteaux. Avec dix fondations identiques, il faut

$$
V_{\text{total}} = 10V_1
$$

$$
\boxed{V_{\text{total}} \simeq 10{,}3\,\mathrm{m^3}}
$$

> [!PIEGE]
> Le facteur de conversion entre un millimètre et un mètre est au carré pour une aire. On divise ainsi une aire en mm² par un million pour l’écrire en m². Une hauteur exprimée en m multiplie ensuite cette aire pour obtenir des m³.

### QB.8

> [!INDICATION]
> Repartir de l’expression de la section de semelle et retrouver les grandeurs qui la déterminent.

> [!INDICATION]
> Comparer les charges reprises par les différents poteaux, puis examiner ce qui compose les charges permanentes du tableau.

#### Solution

On peut **dimensionner les semelles selon la charge de chaque poteau**. Les poteaux d’extrémité, qui reprennent moins de charge, peuvent avoir des semelles plus petites. On peut aussi **alléger la couverture ou optimiser les profilés de la structure** après vérification de leur résistance et de leur rigidité. La baisse des charges permanentes réduit l’effort transmis au sol et donc la section de fondation nécessaire.

## Bilan

- Suivre la même base de calcul d’un bout à l’autre d’une chaîne énergétique. En partie 3, tous les flux sont rapportés à 1 kg d’hydrogène. En partie 4, on compare les 9,6 kWh utiles embarqués aux 7,5 kWh nécessaires pour parcourir 100 km. Pour le refuge, le calcul combine un stock en kWh et un besoin en kWh par jour.
- S’entraîner à retrouver les conversions par les unités. Le quotient d’une puissance par un débit massique donne des kWh/kg, l’inverse d’une consommation en kg/kWh donne des kWh/kg, et l’intégration d’une puissance dans le temps donne une énergie.
- Pour une ombrière, déterminer d’abord de quel côté arrive le Soleil, puis son élévation. La construction graphique repère la limite d’ombre, le triangle rectangle fournit la cote et la simulation vérifie sa cohérence avec l’orientation des façades étudiées.
- Pour une descente de charges, tracer la surface d’influence avant de la coter. Multiplier chaque charge par la grandeur correspondant à son unité, appliquer la combinaison de l’énoncé, puis convertir la force dans l’unité compatible avec la pression du sol.

Les mêmes démarches s’appliquent à un autre stockage énergétique, à un débord de façade ou au dimensionnement des appuis d’une toiture. Les prérequis à revoir sont la proportionnalité, les rendements en série, la tangente et les conversions d’unités d’aire et de force.
