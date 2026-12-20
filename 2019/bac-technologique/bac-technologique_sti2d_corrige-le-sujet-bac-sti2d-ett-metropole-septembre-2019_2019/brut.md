# Bac technologique STI2D — Corrigé — Le sujet Bac STI2D ETT Métropole Septembre 2019 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2019/bac-technologique/bac-technologique_sti2d_corrige-le-sujet-bac-sti2d-ett-metropole-septembre-2019_2019/brut.md) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux du 12 septembre 2019 (4 h, coefficient 8, calculatrice autorisée) porte sur la **valorisation énergétique par méthanisation** à Éteignières, dans les Ardennes. Le biogaz capté dans les casiers de stockage fournit de l’électricité au réseau public et de la chaleur au site et aux serres.

Les deux parties sont indépendantes. La première (Q1.1 à Q1.25, 3 h) étudie le compresseur, la tour de désulfuration, la cogénération et le réseau d’eau chaude. La seconde (Q2.1 à Q2.7, 1 h) vérifie la mesure de température, la commande des aérothermes et le stockage des alarmes. Les réponses attendues sur les documents réponse DR1 à DR5 tiennent à des points de lecture, à des flèches ou à des intervalles de fonctionnement.

## Partie 1 — Unité de méthanisation

**Intérêt de la valorisation énergétique sur le site d’Éteignières**

### Q1.1

#### Solution

La figure distingue le **tri suivi du recyclage**, l’**incinération**, le **stockage** et le **compostage**. À Éteignières, les déchets ultimes sont enfouis dans des casiers. Le biogaz dégagé par la fermentation de leur fraction organique est capté et utilisé pour produire de l’électricité et de la chaleur. Il s’agit du **stockage avec valorisation énergétique du biogaz**.

### Q1.2

#### Solution

| Pilier | Justification sur le site |
|---|---|
| Social | L’exploitation emploie 12 salariés à temps plein et crée des emplois indirects dans le transport, la maintenance et le contrôle. |
| Économique | La valorisation rapporte 750 000 € par an. Ces recettes contribuent à réduire la facture des ménages et à financer l’amélioration des procédés. |
| Environnemental | Le captage limite le rejet direct de méthane dans l’atmosphère et fournit une source d’énergie renouvelable. |

### Q1.3

#### Solution

D’après les DT1 et DT2, l’**électricité** est vendue à Enedis et injectée sur le réseau public. La **chaleur** alimente l’évapo-concentrateur et le bassin biologique de traitement des lixiviats, ainsi que les serres maraîchères.

La production annuelle de 8,25 GWh représente 8 250 MWh. Avec une consommation de 3,2 MWh par foyer et par an, on obtient

$$
\begin{aligned}
N &= \frac{E_{\mathrm{annuelle}}}{E_{\mathrm{foyer}}} \\
&= \frac{8\,250}{3{,}2} \\
&\approx 2\,578.
\end{aligned}
$$

La production couvre l’équivalent de la consommation annuelle de **2 578 foyers**.

## Dimensionnement du compresseur

### Q1.4

#### Solution

Les pressions relatives au refoulement et à l’aspiration ont des signes opposés.

$$
\begin{aligned}
\Delta p &= p_{\mathrm{s}}-p_{\mathrm{e}} \\
&= [80-(-70)]\,\mathrm{mbar} \\
&= 150\,\mathrm{mbar} \\
&= 0{,}150\,\mathrm{bar}.
\end{aligned}
$$

Le débit élevé de 800 m³/h associé à cette faible élévation de pression conduit à retenir un **compresseur centrifuge** (DT3).

Sur le DR3, la verticale issue de 800 m³/h coupe l’horizontale de 0,150 bar au point de fonctionnement recherché. La **référence 020** est la mieux adaptée. Les références 008 et 031, voire 051, se situent en limite de plage de débit pour ce point.

### Q1.5

#### Solution

Au point de fonctionnement retenu, le champ « Puissance absorbée » du DT4 donne une **puissance mécanique simulée de 11,1 kW**. Cette lecture est cohérente avec la puissance utile de 3,33 kW et le rendement de 30 % affichés par le logiciel.

$$
\begin{aligned}
P_{\mathrm{abs}} &= \frac{P_{\mathrm{utile}}}{\eta} \\
&\approx \frac{3{,}33}{0{,}30}\,\mathrm{kW} \\
&\approx 11{,}1\,\mathrm{kW}.
\end{aligned}
$$

### Q1.6

#### Solution

Sur le premier graphique du DR1, la verticale à 800 m³/h rencontre la courbe à **13,7 kW** environ. L’écart avec la simulation vaut

$$
\begin{aligned}
\Delta P &= P_{\mathrm{mes}}-P_{\mathrm{sim}} \\
&\approx (13{,}7-11{,}1)\,\mathrm{kW} \\
&\approx 2{,}6\,\mathrm{kW}.
\end{aligned}
$$

**La simulation sous-estime la puissance nécessaire de 2,6 kW.** Sur le second graphique, à la même abscisse, l’intersection avec la courbe d’entrée à 25 °C donne une **température de sortie voisine de 60 °C**.

### Q1.7

#### Solution

$$
\begin{aligned}
\Delta\theta &= \theta_{\mathrm{s}}-\theta_{\mathrm{e}} \\
&\approx (60-25)\,{}^\circ\mathrm{C} \\
&\approx 35\,{}^\circ\mathrm{C}.
\end{aligned}
$$

**L’échauffement de 35 °C n’est pas pris en compte dans le DT4.** Le modèle suppose une température et une masse volumique constantes et néglige les frottements. Or le biogaz est compressible, sa masse volumique varie avec la pression et la température, et l’écoulement réel dissipe de l’énergie. Ces écarts aux hypothèses expliquent que la puissance absorbée mesurée soit supérieure à la prévision.

## Étude de la tour de désulfuration

### Q1.8

#### Solution

La charge permanente et d’exploitation, centrée, se répartit également entre les douze fixations.

$$
\begin{aligned}
F_{\mathrm{g}} &= \frac{F_{\mathrm{total}}}{n} \\
&= \frac{151}{12}\,\mathrm{kN} \\
&\approx 12{,}6\,\mathrm{kN}.
\end{aligned}
$$

Cette action de la tour sur chaque point de fixation résulte de la pesanteur. Elle est **verticale, dirigée vers le bas**.

### Q1.9

#### Solution

$$
\begin{aligned}
v_{\mathrm{km/h}} &= v_{\mathrm{m/s}}\frac{3\,600}{1\,000} \\
&= 41{,}9\times 3{,}6 \\
&= 150{,}84.
\end{aligned}
$$

La vitesse du vent est donc d’environ **150,8 km/h**. La probabilité d’atteindre ou de dépasser cette valeur sur ce site des Ardennes est **très faible**. Une telle vitesse n’est atteinte que dans les rafales des grandes tempêtes, surtout près des côtes ; Éteignières, dans les Ardennes, est un site intérieur.

### Q1.10

#### Solution

Le vent exerce une charge uniforme d’intensité linéique $q$ sur la hauteur $H$ de la tour.

$$
\begin{aligned}
F_{\mathrm{v}} &= qH \\
&= 2{,}5\times 15\,\mathrm{kN} \\
&= \boxed{37{,}5\,\mathrm{kN}}.
\end{aligned}
$$

La résultante est horizontale, dans le sens du vent, et s’applique à mi-hauteur.

### Q1.11

#### Solution

La distance perpendiculaire entre le point $O$ et la ligne d’action de la résultante est la demi-hauteur de la tour, soit 7,5 m. Le moment de renversement a pour valeur absolue

$$
\begin{aligned}
\lvert M_O\rvert &= F_{\mathrm{v}}\frac{H}{2} \\
&= 37{,}5\times 7{,}5\,\mathrm{kN}\cdot\mathrm{m} \\
&= \boxed{281{,}25\,\mathrm{kN}\cdot\mathrm{m}}.
\end{aligned}
$$

### Q1.12

#### Solution

Le vent tend à faire basculer la tour sur le radier. **Du côté d’où vient le vent**, le pied de la tour tend à se soulever et tire les ancrages vers le haut. **Du côté opposé**, la tour appuie sur le radier et exerce des forces vers le bas. Ces actions opposées traduisent le moment de renversement.

### Q1.13

#### Solution

La plus grande force d’arrachement due au vent seul est **25,8 kN**. En comptant positivement la traction, la précontrainte de serrage s’ajoute à l’arrachement tandis que le poids le réduit.

$$
\begin{aligned}
F_{\mathrm{tirant}} &= F_{\mathrm{arr}}+F_{\mathrm{serrage}}-F_{\mathrm{g}} \\
&\approx (25{,}8+30-12{,}6)\,\mathrm{kN} \\
&\approx 43{,}2\,\mathrm{kN}.
\end{aligned}
$$

Le tirant le plus sollicité travaille **en traction sous 43,2 kN**.

### Q1.14

#### Solution

Le maximum de la contrainte de von Mises sur le DT5 vaut **326,4 MPa**. Le coefficient de sécurité par rapport à la limite d’élasticité vaut

$$
\begin{aligned}
s &= \frac{R_{\mathrm{e}}}{\sigma_{\max}} \\
&= \frac{640}{326{,}4} \\
&\approx 1{,}96.
\end{aligned}
$$

Pour respecter le coefficient minimal, il faudrait limiter la contrainte à

$$
\begin{aligned}
\sigma_{\mathrm{adm}} &= \frac{R_{\mathrm{e}}}{s_{\text{exigé}}} \\
&= \frac{640}{2}\,\mathrm{MPa} \\
&= 320\,\mathrm{MPa}.
\end{aligned}
$$

**Les tirants ne satisfont pas au coefficient minimal de 2.** Il faut augmenter leur diamètre ou employer un acier de limite d’élasticité supérieure, puis vérifier de nouveau la contrainte maximale.

### Q1.15

#### Solution

La carte de pression du DT5 indique un maximum de **39,3 kN/m²**, soit 39,3 kPa. La pression admissible de 0,2 MPa vaut 200 kPa.

$$
39{,}3\,\mathrm{kPa}<200\,\mathrm{kPa}.
$$

**La portance du sol est suffisante** dans le cas de vent étudié. Si la pression était excessive, on pourrait agrandir la surface d’appui $S$ du radier. À force normale $F$ donnée, la pression moyenne $F/S$ diminuerait.

## Étude de la valorisation énergétique du biogaz par la cogénération

### Q1.16

#### Solution

La cogénération permet de **produire simultanément de l’électricité et de la chaleur utile** à partir du même combustible. La récupération de chaleur augmente la part valorisée de l’énergie du biogaz.

Le DR2 se complète avec les flux suivants.

| Liaison orientée | Nature du flux |
|---|---|
| Captage et traitement → moteur thermique | Biogaz, combustible porteur d’énergie chimique |
| Atmosphère → moteur thermique | Air, comburant |
| Moteur → alternateur | Énergie mécanique de rotation |
| Alternateur → réseau public Enedis | Énergie électrique |
| Moteur → échangeurs | Énergie thermique du circuit de refroidissement et des gaz d’échappement |
| Échangeurs → réseau de chaleur | Chaleur utile au traitement des lixiviats et au chauffage des serres |
| Moteur → extérieur | Gaz d’échappement contenant notamment du CO₂, du CO, de la vapeur d’eau, des oxydes d’azote, des hydrocarbures imbrûlés et des particules, avec de la chaleur résiduelle |

Les flèches de pertes du moteur, de l’alternateur et des échangeurs représentent l’énergie dissipée sans utilisation.

### Q1.17

#### Solution

Le DT8 donne un pouvoir calorifique volumique de **6,5 kWh/m³**. À pleine charge, le module n° 1 consomme **377,5 m³/h** de biogaz (DT7), soit 377,5 m³ en une heure.

$$
\begin{aligned}
P_{\mathrm{gaz},1} &= \mathrm{PCV}\,Q_{\mathrm{gaz},1} \\
&= 6{,}5\times377{,}5\,\mathrm{kW} \\
&= 2\,453{,}75\,\mathrm{kW} \\
&\approx \boxed{2\,454\,\mathrm{kW}}.
\end{aligned}
$$

### Q1.18

#### Solution

Dans la chaîne du DR3, le moteur reçoit environ **2 454 kW** du biogaz et fournit **970 kW mécaniques** à l’alternateur. Avec le rendement de l’alternateur du DT7, la sortie électrique vaut

$$
\begin{aligned}
P_{\text{él},1} &= \eta_{\mathrm{alt}}P_{\text{méc},1} \\
&= 0{,}973\times970\,\mathrm{kW} \\
&= 943{,}81\,\mathrm{kW} \\
&\approx \boxed{944\,\mathrm{kW}}.
\end{aligned}
$$

Les échangeurs récupèrent deux contributions thermiques.

$$
\begin{aligned}
P_{\mathrm{th},1} &= P_{\mathrm{refroidissement}}+P_{\text{échappement}} \\
&= (656+539)\,\mathrm{kW} \\
&= \boxed{1\,195\,\mathrm{kW}}.
\end{aligned}
$$

Le rendement global ne compte que les deux sorties utiles du module. Les 970 kW mécaniques constituent un transfert interne.

$$
\begin{aligned}
\eta_1 &= \frac{P_{\text{él},1}+P_{\mathrm{th},1}}{P_{\mathrm{gaz},1}} \\
&= \frac{943{,}81+1\,195}{2\,453{,}75} \\
&\approx \boxed{87{,}2\,\%}.
\end{aligned}
$$

### Q1.19

#### Solution

Le combustible fournit 1 300 kW au module n° 2 (DT9). Il fournit 537 kW électriques et permet de récupérer 456 kW thermiques.

$$
\begin{aligned}
\eta_{\mathrm{avec}} &= \frac{P_{\text{él},2}+P_{\mathrm{th},2}}{P_{\mathrm{gaz},2}} \\
&= \frac{537+456}{1\,300} \\
&\approx 76{,}4\,\%.
\end{aligned}
$$

$$
\begin{aligned}
\eta_{\mathrm{sans}} &= \frac{P_{\text{él},2}}{P_{\mathrm{gaz},2}} \\
&= \frac{537}{1\,300} \\
&\approx 41{,}3\,\%.
\end{aligned}
$$

À consommation de biogaz identique, la puissance utile passe de 537 à 993 kW. **La cogénération augmente le rendement global d’environ 35,1 points** lorsque la chaleur récupérée est utilisée.

### Q1.20

#### Solution

En une heure, chaque combustible fournit la même énergie au module n° 2.

$$
\begin{aligned}
E_{\mathrm{comb}} &= P_{\mathrm{comb}}\,t \\
&= 1\,300\,\mathrm{kWh}.
\end{aligned}
$$

Pour un facteur d’émission $f$ du DT8, la masse de CO₂ rejetée est $m=fE_{\mathrm{comb}}$.

$$
\begin{aligned}
m_{\mathrm{CO_2}}(\text{gaz naturel}) &= 0{,}206\times1\,300\,\mathrm{kg} \\
&= 267{,}8\,\mathrm{kg}.
\end{aligned}
$$

$$
\begin{aligned}
m_{\mathrm{CO_2}}(\text{biogaz}) &= 0{,}270\times1\,300\,\mathrm{kg} \\
&= 351\,\mathrm{kg}.
\end{aligned}
$$

**Le biogaz rejette directement 351 kg de CO₂ contre environ 268 kg pour le gaz naturel.** Mais le méthane des déchets serait, dans le scénario sans captage, libéré dans l’atmosphère. À masse égale, son potentiel de réchauffement est 25 fois celui du CO₂ selon l’énoncé. Sa valorisation limite ce rejet et remplace du gaz fossile pour produire de l’électricité et de la chaleur.

## Analyse des flux d’énergie sur le réseau de chaleur pour différentes configurations

### Q1.21

#### Solution

Sur le DR4, les flèches suivent les quatre trajets ci-dessous. Les repères de température et de débit jalonnent les canalisations.

| Circuit | Couleur | Sens de circulation de l’eau |
|---|---|---|
| Primaire du moteur 1 | Rouge | Sortie de E_M1 → Q_M1 → θA_M1 → piquage haut gauche de la bouteille |
| Primaire du moteur 1 | Bleu | Piquage bas gauche de la bouteille → θR_M1 → pompe P_M1 → entrée de E_M1 |
| Secondaire du bassin | Rouge | Piquage haut droit de la bouteille → pompe P_Bb → Q_Bb → θD_Bb → entrée de E_Bb |
| Secondaire du bassin | Bleu | Sortie de E_Bb → θR_Bb → piquage bas droit de la bouteille |

**L’eau chaude entre en haut de la bouteille côté moteur et en sort en haut côté bassin.** L’eau refroidie revient en bas côté bassin et repart vers le moteur par le bas.

### Q1.22

#### Solution

Les deux tableaux d’exploitation donnent les valeurs suivantes.

| Récepteur | Puissance avant → après (kW) | Débit avant → après (m³/h) |
|---|---|---|
| Bassin biologique | 260 → 131 | 28,7 → 14,4 |
| Évapo-concentrateur | 490 → 245 | 64,8 → 32,9 |
| Serres | 127 → 64 | 9,5 → 4,7 |
| **Total des récepteurs** | **877 → 440** | **103,0 → 52,0** |

La puissance cédée par l’eau de débit massique $\dot m$ et de capacité thermique massique $c_p$ vaut

$$
P_{\mathrm{th}}=\dot m\,c_p(\theta_{\mathrm{D}}-\theta_{\mathrm{R}}).
$$

Les écarts de température entre départ et retour varient peu. Celui du bassin reste de 7,8 °C. En pilotant les circulateurs, le technicien **diminue presque de moitié le débit de chaque récepteur**, ce qui réduit sa puissance dans la même proportion.

Les moteurs fournissaient ensemble 927 kW, dont 540 kW pour le moteur 1. Après son arrêt, seul le moteur 2 fournit 387 kW. Le bilan de puissance de la bouteille est alors

$$
\begin{aligned}
P_{\mathrm{bilan}} &= P_{\text{générateurs}}-P_{\text{récepteurs}} \\
&= (387-440)\,\mathrm{kW} \\
&= -53\,\mathrm{kW}.
\end{aligned}
$$

**La bouteille fournit les 53 kW manquants en se refroidissant.** L’inertie thermique des récepteurs permet de supporter provisoirement la baisse de puissance. Le DT11 montre pourtant une baisse continue du départ, parti de 79,1 °C, qui finira par passer sous 50 °C sans appoint.

### Q1.23

#### Solution

Le paramètre interne du DT11 est le **volume d’eau de la bouteille, 1,5 m³**. Il détermine la quantité d’énergie stockable pour une variation de température donnée.

Les deux puissances imposées au modèle concordent avec le tableau n° 2. Le moteur 2 assure seul les **387 kW fournis**. Les puissances du bassin, de l’évapo-concentrateur et des serres, respectivement 131, 245 et 64 kW, donnent **440 kW absorbés**.

Sur le DT11, l’horizontale à 50 °C coupe la courbe décroissante à environ 2 470 s depuis l’arrêt du moteur 1. En minutes, ce délai vaut

$$
\begin{aligned}
t_{\mathrm{lim}} &\approx \frac{2\,470}{60}\,\mathrm{min} \\
&\approx 41{,}2\,\mathrm{min}.
\end{aligned}
$$

Il faut donc démarrer la Biochaude **au plus tard au bout d’environ 41 min**.

### Q1.24

#### Solution

Dans le DT12, le temps est compté à partir du démarrage de la Biochaude, avec un départ secondaire à 51 °C. L’horizontale à 85 °C coupe la courbe montante vers **1 135 s**.

$$
\begin{aligned}
t_{85} &\approx \frac{1\,135}{60}\,\mathrm{min} \\
&\approx 18{,}9\,\mathrm{min}.
\end{aligned}
$$

Après **environ 19 min**, les générateurs fournissent encore 664 kW contre 440 kW absorbés, soit un excédent de 224 kW. Pour stabiliser la température, le technicien peut **réduire la puissance de la chaudière** ou augmenter progressivement les débits des récepteurs jusqu’à équilibrer les puissances.

## Synthèse de la partie 1

### Q1.25

#### Solution

**La priorité revient aux deux moteurs de cogénération** qui valorisent le biogaz en électricité et en chaleur. La puissance disponible varie avec le débit de biogaz et sa teneur en méthane. La Biochaude fournit un appoint thermique modulable lorsqu’un moteur s’arrête ou que les besoins augmentent.

Le technicien ajuste les débits vers les trois récepteurs. La réserve d’eau chaude de la bouteille et l’inertie thermique des installations lui donnent le temps d’adapter la demande et d’engager l’appoint avant le seuil de 50 °C. À 85 °C, il rééquilibre les puissances pour éviter une surchauffe.

## Partie 2 — Gestion climatique des serres

**Acquisition et transmission de la température ambiante**

### Q2.1

#### Solution

La résistance de la sonde Pt100 varie avec la température. Le conditionneur traduit cette variation en courant. Une résistance convertit ce courant en tension, puis le convertisseur analogique-numérique code la tension.

| Liaison du DR4, de gauche à droite | Support de l’information | Nature |
|---|---|---|
| Conditionneur → convertisseur courant-tension | Courant de 4 à 20 mA | Analogique |
| Convertisseur courant-tension → convertisseur analogique-numérique | Tension | Analogique |
| Convertisseur analogique-numérique → interface du bus CAN | Nombre | Numérique |

### Q2.2

#### Solution

L’amplitude de l’échelon de température du DR5 vaut

$$
\begin{aligned}
\Delta S &= \lvert\theta_{\mathrm{f}}-\theta_{\mathrm{i}}\rvert \\
&= \lvert1{,}7-77{,}9\rvert\,{}^\circ\mathrm{C} \\
&= 76{,}2\,{}^\circ\mathrm{C}.
\end{aligned}
$$

La température décroît vers sa valeur finale. La limite supérieure de la bande à 5 % est

$$
\begin{aligned}
\theta_{5\,\%} &= \theta_{\mathrm{f}}+0{,}05\,\Delta S \\
&= (1{,}7+0{,}05\times76{,}2)\,{}^\circ\mathrm{C} \\
&= 5{,}51\,{}^\circ\mathrm{C}.
\end{aligned}
$$

L’horizontale à 5,5 °C rencontre la courbe vers **24 s**, temps de réponse à 5 %. Sur le chronogramme du DR5, le cycle de chauffage dure environ 300 s, de 100 s à 400 s : **ce délai de 24 s est peu pénalisant** à cette échelle.

### Q2.3

#### Solution

La trame de la zone 1 a pour identificateur **0B6h**. Son champ de données est 30 **19 14** 2B 66 00 00 00 en hexadécimal. Le DT15 attribue les octets 2 et 3 à la température ambiante, poids fort en premier. Le mot recherché est donc $(1914)_{16}$.

$$
\begin{aligned}
N &= 1\times16^3+9\times16^2+1\times16+4 \\
&= 6\,420.
\end{aligned}
$$

La loi de conversion du DT15, en degrés Celsius, donne

$$
\begin{aligned}
T_{\mathrm{amb},1} &= (0{,}01N-50)\,{}^\circ\mathrm{C} \\
&= (0{,}01\times6\,420-50)\,{}^\circ\mathrm{C} \\
&= \boxed{14{,}2\,{}^\circ\mathrm{C}}.
\end{aligned}
$$

## Commande de chauffage par aérothermes

### Q2.4

#### Solution

Le chronogramme du DR5 se complète par les paliers suivants. Les instants sont des lectures graphiques approchées.

| Intervalle | État et événement d’entrée | CIRCU | VENTIL |
|---|---|---|---|
| Du début à environ 100 s | Repos initial | 0 | 0 |
| De 100 à 200 s environ | Chauffage de l’eau dès que l’air passe sous 14 °C | 1 | 0 |
| De 200 à 400 s environ | Propulsion d’air chaud dès que l’eau de retour dépasse 60 °C | 1 | 1 |
| Après environ 400 s | Retour au repos dès que l’air dépasse 16 °C | 0 | 0 |

**Le circulateur démarre avant les ventilateurs et les deux commandes retombent ensemble.** Aucun des deux états actifs ne dure les 15 min qui déclencheraient le défaut du DT14.

### Q2.5

#### Solution

La circulation d’eau chaude réchauffe d’abord les échangeurs des aérothermes. Le dépassement du seuil de **60 °C au retour d’eau** confirme que le circuit est chaud. Attendre ce seuil évite de souffler de l’air froid sur les cultures.

Le démarrage sous 14 °C et l’arrêt au-dessus de 16 °C créent une **hystérésis de 2 °C** qui limite les mises en marche et arrêts rapprochés.

## Stockage des messages d’alarme

### Q2.6

#### Solution

Pour un canal, à la fréquence $f_{\mathrm{e}}$ pendant une durée $t$ avec $b$ octets par échantillon, la taille d’un message vaut

$$
\begin{aligned}
S_1 &= f_{\mathrm{e}}\,t\,b \\
&= 8\,000\times10\times1\,\mathrm{octets} \\
&= 80\,000\,\mathrm{octets}.
\end{aligned}
$$

$$
\begin{aligned}
S_4 &= 4S_1 \\
&= 320\,000\,\mathrm{octets} \\
&= 312{,}5\,\mathrm{Kio}.
\end{aligned}
$$

Les quatre messages occupent **320 000 octets**, soit 312,5 Kio (1 Kio = 1 024 octets), ou 320 ko en convention décimale. **Les 512 ko disponibles suffisent.**

## Synthèse de la partie 2

### Q2.7

#### Solution

Les mesures des deux zones sont transmises sous forme numérique à l’automate. En zone 1, la mesure ponctuelle de 14,2 °C est conforme. L’exigence de 15 °C à 1 °C près impose toutefois une ambiance **comprise entre 14 et 16 °C**. Sur le DR5, l’air atteint 14 °C au moment où le circulateur démarre, puis continue à se refroidir pendant que l’eau réchauffe les aérothermes : son minimum passe sous 14 °C. Au moment de la coupure, il dépasse 16 °C et continue à se réchauffer. **Les seuils choisis ne garantissent donc pas le respect de l’exigence.**

Il faut relever le seuil d’enclenchement pour anticiper le délai de chauffage et abaisser le seuil d’arrêt pour tenir compte de la chaleur résiduelle. On conservera une hystérésis et on vérifiera les températures extrêmes sur un nouveau cycle. L’alarme en cas de défaut complète cette surveillance.

## Bilan

Le captage du biogaz permet d’alimenter le réseau électrique et de chauffer trois récepteurs. Le compresseur exige environ **13,7 kW** au point étudié. Le sol convient, tandis que les tirants doivent être revus. Le module n° 1 valorise **environ 87 %** de la puissance du combustible. Après l’arrêt de ce moteur, la réserve thermique laisse **environ 41 min** pour engager l’appoint. Dans les serres, la mesure et la capacité de stockage conviennent, mais la commande doit anticiper l’inertie thermique pour respecter la plage de **14 à 16 °C**.
