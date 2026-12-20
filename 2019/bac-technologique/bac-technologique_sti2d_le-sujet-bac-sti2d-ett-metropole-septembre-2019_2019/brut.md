# Bac technologique STI2D — Le sujet Bac STI2D ETT Métropole Septembre 2019 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2019/bac-technologique/bac-technologique_sti2d_le-sujet-bac-sti2d-ett-metropole-septembre-2019_2019/brut.md) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux du 12 septembre 2019 (19ET2DMLR3, 4 h, coefficient 8) porte sur la valorisation énergétique du biogaz au centre de stockage des déchets d’Éteignières. La partie 1 étudie l’unité de méthanisation (25 questions, 3 h). La partie 2 étudie la gestion climatique des serres chauffées par le site (7 questions, 1 h). Les deux parties sont indépendantes.

## Partie 1 — Unité de méthanisation

### Intérêt de la valorisation énergétique sur le site d’Éteignières

### Q1.1
#### Solution

La figure présente quatre filières de traitement des déchets ménagers.

| Filière | Valorisation indiquée |
|---|---|
| Tri suivi du recyclage | Production de matières premières secondaires |
| Incinération | Production de vapeur ou d’électricité |
| Centre de stockage | Combustion ou valorisation énergétique du biogaz |
| Compostage | Apport de matière organique |

**L’étude concerne le stockage avec captage et valorisation du biogaz.** Le DT1 montre que le gaz produit par la fermentation des déchets enfouis est capté, nettoyé puis envoyé aux groupes de cogénération.

### Q1.2
#### Solution

| Pilier | Argument |
|---|---|
| Social | Le site emploie 12 salariés à temps plein et génère des emplois indirects dans le transport ou la maintenance. |
| Économique | La valorisation du biogaz rapporte 750 000 € par an, ce qui allège la facture des ordures ménagères et contribue à financer les procédés du site. |
| Environnemental | Le captage du biogaz évite le rejet direct de méthane dans l’atmosphère et permet d’en tirer de l’énergie. |

### Q1.3
#### Solution

**L’électricité est vendue à Enedis et injectée sur le réseau.** La chaleur alimente les serres et les équipements de traitement des lixiviats du site, dont le bassin biologique et l’évapo-concentrateur.

Le DT2 annonce une production électrique annuelle de 8,25 GWh, soit 8 250 MWh. En divisant cette production $E_{\mathrm{an}}$ par la consommation annuelle $e_{\mathrm{foyer}}$ d’un foyer, on obtient le nombre de foyers équivalents.

$$
N = \frac{E_{\mathrm{an}}}{e_{\mathrm{foyer}}}
$$

$$
\boxed{N \simeq 2\,578\ \text{foyers}}
$$

### Compresseur du groupe de circulation aéraulique

### Q1.4
#### Solution

La pression différentielle est la différence entre les pressions relatives de refoulement et d’aspiration.

$$
\Delta p = p_{\mathrm{sortie}} - p_{\mathrm{entrée}}
$$

$$
\Delta p = \bigl(80-(-70)\bigr)\ \mathrm{mbar}
$$

$$
\boxed{\Delta p = 0{,}15\ \mathrm{bar}}
$$

**Un compresseur centrifuge est adapté** d’après le DT3, car il s’agit d’un débit élevé sous une faible élévation de pression. Sur le DR3, la verticale d’abscisse 800 m³/h, lue sur l’échelle logarithmique entre 100 et 1 000 m³/h, coupe l’horizontale d’ordonnée 0,15 bar dans la zone **031**, à proximité de sa limite avec la zone 020. Cette référence peut être retenue.

### Q1.5
#### Solution

Le champ « Puissance absorbée » de la simulation du DT4 donne la puissance mécanique demandée à l’entraînement du compresseur.

$$
\boxed{P_{\mathrm{sim}} \simeq 11{,}11\ \mathrm{kW}}
$$

### Q1.6
#### Solution

Sur le DR1, tracer la verticale d’abscisse 800 m³/h jusqu’à la courbe de puissance, puis une horizontale jusqu’à l’axe des ordonnées. On relève **environ 13,8 kW**. La puissance mesurée dépasse donc la puissance simulée de 11,11 kW d’environ **2,7 kW**.

Refaire le tracé sur le second graphique, en prenant la courbe correspondant à une entrée à 25 °C. On relève une **température de sortie d’environ 60 °C**.

### Q1.7
#### Solution

$$
\Delta\theta = \theta_s-\theta_e
$$

$$
\boxed{\Delta\theta \simeq 35\ ^\circ\mathrm{C}}
$$

Le DT4 utilise une température de 25 °C et suppose un débit volumique constant ainsi qu’un gaz incompressible sans variation de température. Cette différence n’a donc pas été paramétrée : l’échauffement mesuré est absent du modèle. La compression réelle modifie l’état du gaz et l’écoulement présente des frottements. Le rendement du modèle est fixé à 30 %. Ces simplifications rendent compte de l’écart entre la puissance estimée et celle mesurée.

### Tour de désulfuration

### Q1.8
#### Solution

On répartit la charge totale de 151 kN uniformément entre les $n$ points de fixation. Pour $n$ égal à 12, la force sur un point vaut

$$
F_{\mathrm{fix}} = \frac{F_{\mathrm{tot}}}{n}
$$

$$
\boxed{F_{\mathrm{fix}} \simeq 12{,}6\ \mathrm{kN}}
$$

Les 151 kN résultent du poids de la tour et de ses charges d’exploitation. La tour transmet ce chargement de pesanteur au radier par des **forces verticales dirigées vers le bas**.

### Q1.9
#### Solution

Pour convertir une vitesse exprimée en mètres par seconde en kilomètres par heure, on multiplie sa valeur numérique par 3,6.

$$
\boxed{v_{\mathrm{vent}} \simeq 151\ \mathrm{km\,h^{-1}}}
$$

**La probabilité est faible** en conditions ordinaires, car une telle vitesse correspond à un vent de tempête exceptionnel. L’énoncé permet une appréciation qualitative.

### Q1.10
#### Solution

La charge linéique uniforme $q$ agit sur toute la hauteur $H$ de 15 m du DT5.

$$
F_{\mathrm{vent}} = qH
$$

$$
\boxed{F_{\mathrm{vent}} = 37{,}5\ \mathrm{kN}}
$$

La résultante est horizontale et s’applique à mi-hauteur de la tour.

### Q1.11
#### Solution

La distance perpendiculaire de $O$ à la ligne d’action de la force horizontale vaut 7,5 m. La valeur du moment de renversement est

$$
\lvert M_O\rvert = F_{\mathrm{vent}}\frac{H}{2}
$$

$$
\boxed{\lvert M_O\rvert \simeq 281\ \mathrm{kN\,m}}
$$

### Q1.12
#### Solution

**Le vent crée un moment de renversement.** Du côté au vent, le pied de la tour tend à se soulever et tire sur les ancrages vers le haut. Du côté sous le vent, le pied tend à appuyer davantage sur le radier et transmet des efforts vers le bas.

### Q1.13
#### Solution

Le plus grand effort ascendant de la simulation vaut **25,8 kN**. En comptant positivement la traction du tirant et en superposant les contributions demandées, on ajoute l’effet du vent à la précontrainte de 30 kN et on retranche les 12,6 kN de charge verticale descendante.

$$
F_{\mathrm{res}} = F_{\text{précontrainte}} + F_{\mathrm{vent,fix}} - F_{\mathrm{fix}}
$$

$$
\boxed{F_{\mathrm{res}} = 43{,}2\ \mathrm{kN}}
$$

**Le tirant est sollicité en traction.**

### Q1.14
#### Solution

La légende du DT5 donne une **contrainte maximale de von Mises de 326,4 MPa**. Avec la limite d’élasticité $R_e$ de 640 MPa, le coefficient de sécurité est

$$
s = \frac{R_e}{\sigma_{\max}}
$$

$$
\boxed{s \simeq 1{,}96}
$$

Le seuil de 2 exige une contrainte maximale de 320 MPa au plus. **La contrainte simulée dépasse cette valeur et le tirant choisi offre une marge de sécurité légèrement insuffisante.**

### Q1.15
#### Solution

La pression maximale indiquée sur le DT5 est de 39,3 kN/m².

$$
\boxed{p_{\max} = 0{,}0393\ \mathrm{MPa}}
$$

Cette valeur est inférieure aux 0,2 MPa admissibles. **Le sol supporte la pression dans le cas simulé.** Si la pression était trop grande, on pourrait augmenter la surface d’appui du radier afin de mieux répartir les efforts sur le sol.

### Valorisation énergétique du biogaz par la cogénération

### Q1.16
#### Solution

**La cogénération fournit de l’électricité et de la chaleur utile à partir du même combustible.** Les échangeurs valorisent une partie de la chaleur du refroidissement et des gaz d’échappement, ce qui augmente le rendement utile global.

| Flèche du DR2 | Flux à inscrire |
|---|---|
| Combustible vers le moteur | Biogaz, porteur de l’énergie chimique |
| Autre entrée du moteur, indiquée « Carburant » | Air, dont le dioxygène est le comburant |
| Moteur vers alternateur | Énergie mécanique de rotation |
| Sortie de l’alternateur | Énergie électrique utile |
| Moteur vers échangeurs | Énergie thermique du circuit de refroidissement et des gaz d’échappement |
| Sortie utile des échangeurs | Chaleur fournie à l’eau du réseau |
| Sortie des gaz d’échappement | Gaz brûlés, dont du CO₂ et de la vapeur d’eau |

### Q1.17
#### Solution

Le pouvoir calorifique volumique du biogaz vaut **6,5 kWh/m³** d’après le DT8. Le groupe 1 consomme **377,5 m³ en une heure** d’après le DT7, soit un débit $Q_v$ de 377,5 m³/h. La puissance du combustible est

$$
P_{\mathrm{biogaz}} = \mathrm{PCV}\,Q_v
$$

$$
\boxed{P_{\mathrm{biogaz}} \simeq 2\,454\ \mathrm{kW}}
$$

### Q1.18
#### Solution

Dans le DR3, reporter **2 454 kW** à l’entrée et conserver la puissance mécanique de **970 kW**. Avec le rendement de l’alternateur de 97,3 % donné au DT7, on obtient

$$
P_{\text{élec}} = \eta_{\mathrm{alt}} P_{\text{méc}}
$$

$$
\boxed{P_{\text{élec}} \simeq 944\ \mathrm{kW}}
$$

La puissance thermique utile est la somme des 656 kW du refroidissement et des 539 kW des gaz d’échappement.

$$
P_{\mathrm{th}} = P_{\mathrm{refroidissement}} + P_{\text{échappement}}
$$

$$
\boxed{P_{\mathrm{th}} = 1\,195\ \mathrm{kW}}
$$

$$
\eta_{\mathrm{global}} = \frac{P_{\text{élec}}+P_{\mathrm{th}}}{P_{\mathrm{biogaz}}}
$$

$$
\boxed{\eta_{\mathrm{global}} \simeq 87{,}2\ \%}
$$

### Q1.19
#### Solution

Le DT9 donne 1 300 kW fournis par le biogaz et 537 kW électriques utiles. Sans récupération thermique, seule cette sortie électrique entre au numérateur.

$$
\eta_{\mathrm{sans}} = \frac{P_{\text{élec}}}{P_{\mathrm{biogaz}}}
$$

$$
\boxed{\eta_{\mathrm{sans}} \simeq 41{,}3\ \%}
$$

Avec récupération, les échangeurs fournissent en plus 456 kW thermiques, soit 993 kW utiles au total.

$$
\eta_{\mathrm{avec}} = \frac{P_{\text{élec}}+P_{\mathrm{th}}}{P_{\mathrm{biogaz}}}
$$

$$
\boxed{\eta_{\mathrm{avec}} \simeq 76{,}4\ \%}
$$

**La récupération valorise la chaleur à consommation de combustible identique**, ce qui augmente le rendement de 35,1 points de pourcentage.

### Q1.20
#### Solution

Dans le DT9, les deux modes utilisent une puissance de combustible de 1 300 kW. En une heure, chacun reçoit donc 1 300 kWh de combustible. Si $f$ est le facteur d’émission du DT8, la masse de dioxyde de carbone se calcule par

$$
m_{\mathrm{CO_2}} = f P_{\mathrm{combustible}}\,t
$$

| Mode | Facteur du DT8 (kg de CO₂ par kWh de combustible) | Masse en une heure |
|---|---:|---:|
| Gaz naturel | 0,206 | **267,8 kg** |
| Biogaz | 0,270 | **351 kg** |

Les rejets directs de CO₂ sont plus élevés en mode biogaz dans cette comparaison. Le biogaz contient déjà du CO₂, rejeté avec celui issu de la combustion du méthane. **Valoriser le biogaz permet de produire de l’électricité et de la chaleur avec une ressource issue des déchets et d’éviter le rejet direct du méthane capté.** Selon l’énoncé, le potentiel de réchauffement global du méthane est 25 fois celui du CO₂ ; ce rapport s’entend à masse égale.

### Analyse des flux d’énergie sur le réseau de chaleur pour différentes configurations

### Q1.21
#### Solution

Les piquages chauds sont en haut de la bouteille et les piquages de retour en bas. Sur le DR4, dessiner les flèches selon le tableau.

| Branche | Couleur | Sens de circulation |
|---|---|---|
| Aller primaire du moteur 1 | Rouge | Échangeur du moteur 1 → $Q_{\mathrm{M1}}$ et $\theta_{\mathrm{A\_M1}}$ → haut de la bouteille |
| Retour primaire du moteur 1 | Bleu | Bas de la bouteille → $\theta_{\mathrm{R\_M1}}$ et pompe $P_{\mathrm{M1}}$ → échangeur du moteur 1 |
| Aller secondaire du bassin biologique | Rouge | Haut de la bouteille → pompe $P_{\mathrm{Bb}}$ et $\theta_{\mathrm{D\_Bb}}$ → échangeur du bassin biologique |
| Retour secondaire du bassin biologique | Bleu | Échangeur du bassin biologique → $\theta_{\mathrm{R\_Bb}}$ → bas de la bouteille |

### Q1.22
#### Solution

| Récepteur | Avant l’arrêt | Après l’arrêt |
|---|---:|---:|
| Bassin biologique | 260 kW | 131 kW |
| Évapo-concentrateur | 490 kW | 245 kW |
| Serres | 127 kW | 64 kW |
| Total | 877 kW | 440 kW |

**Les puissances sont environ divisées par deux.** Le technicien agit sur le débit d’eau des circuits secondaires en commandant les circulateurs. Les écarts de température entre départ et retour varient peu.

Le moteur 2 fournit seul 387 kW. Les récepteurs absorbent 440 kW. La bouteille fournit la différence de 53 kW en puisant dans sa réserve d’énergie, comme le montre le DT11. **L’eau de départ refroidit et finirait par passer sous le seuil de 50 °C.**

### Q1.23
#### Solution

Le paramètre de construction est le **volume d’eau de la bouteille, 1,5 m³**. Il détermine la quantité de chaleur stockée pour une variation de température donnée.

- Le modèle reçoit 387 kW des générateurs, soit la puissance du moteur 2 seul dans le tableau 2.
- Il débite 440 kW vers les récepteurs, somme des 131 kW, 245 kW et 64 kW du tableau 2.
- La température de départ initiale de 79,1 °C est celle prise pour la simulation. Elle correspond au départ vers les serres du tableau 2.

Sur la courbe du DT11, on trace l’horizontale à 50 °C, puis on projette le point d’intersection sur l’axe du temps. On lit environ 2 500 s, soit **environ 42 min après l’arrêt du moteur 1**. La chaudière doit être mise en service avant de franchir le seuil.

### Q1.24
#### Solution

Sur le DT12, on projette l’intersection de la courbe avec l’horizontale à 85 °C sur l’axe du temps. On trouve **environ 1 130 s**, soit **environ 19 min** depuis la mise en service de la Biochaude.

À 85 °C, le technicien doit adapter la puissance de la chaudière aux besoins pour stabiliser la température. Si les récepteurs restent à 440 kW et le moteur 2 à 387 kW, **un appoint de 53 kW suffit dans le bilan sans pertes**. Il peut aussi relever progressivement les débits des récepteurs si leurs besoins le justifient, puis ajuster l’appoint au nouveau bilan.

### Q1.25
#### Solution

**Les deux groupes de cogénération valorisent le biogaz en électricité et en chaleur. La Biochaude assure un appoint thermique et prend le relais d’une partie de la production en cas d’arrêt d’un moteur.** La bouteille de découplage fournit un tampon pendant la transition. Le technicien traduit les besoins en consignes de débit, surveille la température de départ et décide du démarrage puis de la modulation de la chaudière. Ces réglages permettent de continuer à valoriser le biogaz tout en alimentant les équipements du site et les serres.

## Partie 2 — Gestion climatique des serres

### Acquisition et transmission de la température ambiante

### Q2.1
#### Solution

| Position de l’étiquette sur le DR4 | Support | Nature |
|---|---|---|
| Sortie du conditionneur | Courant de 4 à 20 mA | Analogique |
| Sortie du convertisseur courant-tension | Tension aux bornes de la résistance | Analogique |
| Sortie du convertisseur analogique-numérique | Nombre image de la température | Numérique |

### Q2.2
#### Solution

La température passe de 77,9 °C à 1,7 °C lors de l’essai.

$$
\Delta S = \lvert\theta_f-\theta_i\rvert
$$

$$
\boxed{\Delta S = 76{,}2\ ^\circ\mathrm{C}}
$$

La courbe étant décroissante, le seuil à tracer est la limite supérieure de la bande à 5 %.

$$
\theta_{5\%} = \theta_f+0{,}05\,\Delta S
$$

$$
\boxed{\theta_{5\%} \simeq 5{,}5\ ^\circ\mathrm{C}}
$$

L’horizontale à 5,5 °C coupe la courbe du DR5 vers **22 s**. La température ambiante du second chronogramme évolue sur plusieurs minutes. **Le temps de réponse du capteur est suffisamment court à cette échelle.**

### Q2.3
#### Solution

On lit la trame d’identifiant `0B6h`. Le DT15 affecte les octets 2 et 3 du champ Data à la température ambiante de la zone 1, octet fort en premier. Les octets `19` et `14` donnent **`1914h`**.

$$
N = 1\times 16^3 + 9\times 16^2 + 1\times 16 + 4
$$

$$
\boxed{N = 6\,420}
$$

$$
T_{\mathrm{amb}} = 0{,}01N-50
$$

$$
\boxed{T_{\mathrm{amb}} = 14{,}20\ ^\circ\mathrm{C}}
$$

### Commande de chauffage par aérothermes

### Q2.4
#### Solution

Sur le DR5, relever les trois franchissements utiles et tracer les signaux en créneaux. Les temps sont des lectures graphiques.

| Instant | Événement | CIRCU après | VENTIL après |
|---|---|---:|---:|
| Début | État de repos | 0 | 0 |
| Vers 90 s | La température ambiante descend sous 14 °C. | 1 | 0 |
| Vers 200 s | L’eau de retour dépasse 60 °C. | 1 | 1 |
| Vers 400 s | La température ambiante remonte au-dessus de 16 °C. | 0 | 0 |

Le seuil utilisé pour l’eau par la machine d’états est 60 °C. Chaque état actif représenté dure moins de 15 min, de sorte que l’alarme temporisée reste inactive.

### Q2.5
#### Solution

La circulation d’eau réchauffe d’abord la batterie d’échange de l’aérotherme. La sonde sur le retour confirme que l’eau chaude a parcouru le circuit. **Attendre que l’eau de retour dépasse 60 °C évite de souffler de l’air froid ou trop peu chauffé dans la serre.**

### Stockage des messages d’alarme

### Q2.6
#### Solution

Pour $n$ messages mono, de durée $t$ chacun, échantillonnés à la fréquence $f_e$ avec $b$ octets par échantillon, le volume de données vaut

$$
N_{\mathrm{octets}} = nf_etb
$$

Pour 4 messages de 10 s à 8 000 Hz sur un octet par échantillon, on obtient

$$
\boxed{N_{\mathrm{octets}} = 320\,000\ \text{octets}}
$$

**Les 512 ko de mémoire suffisent** pour ces 320 ko de données audio.

### Q2.7
#### Solution

L’exigence de 15 °C à 1 °C près correspond à l’intervalle de 14 à 16 °C. La pompe démarre lorsque la température descend sous 14 °C et l’eau doit encore chauffer avant que la ventilation puisse démarrer. À la remontée, la ventilation s’arrête au-dessus de 16 °C et l’inertie thermique peut prolonger la hausse. **Les seuils choisis permettent de sortir de la plage exigée, comme le montre le DR5.** Un réglage avec des seuils à l’intérieur de la plage, ajustés en fonction des délais constatés et séparés par un différentiel suffisant, permet d’anticiper ces écarts.

## Bilan

La cogénération relie la valorisation des déchets au maintien d’un réseau de chaleur pour le site et les serres. La validation repose successivement sur la comparaison d’un modèle aéraulique avec des mesures, le contrôle des marges mécaniques et l’équilibre des puissances thermiques. Dans les serres, le décodage de la mesure et les délais entre les étapes de commande déterminent la qualité de la régulation.
