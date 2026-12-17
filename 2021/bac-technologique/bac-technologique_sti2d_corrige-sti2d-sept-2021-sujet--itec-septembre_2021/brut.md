# Bac technologique STI2D — Corrigé — STI2D sept-2021-sujet -ITEC (septembre) 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0e738e192ee326a5ff96fb8794394254e76c639d#diff-0f44d86cb1575dfa12f9be153cee0253d577c8b008b71ca0cc67f1e6a5c829c4) |

## Présentation du sujet

Une habitation chauffée au fioul va être équipée d’une **chaudière à granulés de bois**. L’étude porte sur les émissions évitées, la réserve nécessaire pour une saison, le réglage de la combustion et le transport du combustible jusqu’au foyer.

L’épreuve dure **4 h**. La partie commune vaut **12 points**. Dans la partie spécifique ITEC, sur **8 points**, le candidat choisit **A ou B**, puis traite **C et D**. Les deux choix sont corrigés ici, soit 26 questions communes et 21 questions spécifiques.

## Partie commune — Chaudière à granulés

## Partie 1 — Le chauffage au bois permet-il de réduire les émissions de gaz à effet de serre ?

### Q1.1
#### Solution

Pour un même mégawattheure de chaleur utile, **le fioul** présente le facteur d’émission le plus élevé du DT1, avec **466 kg équivalent CO₂ par MWh utile**.

### Q1.2
#### Solution

**L’électricité** arrive en tête avec **35,1 %** des foyers, devant le gaz qui en représente 28,6 %.

### Q1.3
#### Solution

Le calcul du tableau suppose que chaque foyer a le même besoin de chaleur utile. La contribution d’une énergie est alors le produit de sa part $p_i$ dans le chauffage des foyers, exprimée en fraction, par son facteur d’émission $f_i$.

$$
e_i=p_i f_i
$$

| Grandeur | Gaz | Électricité | Fioul | Bois |
|---|---:|---:|---:|---:|
| Part des foyers | 28,6 % | 35,1 % | 15,4 % | 17,3 % |
| Calcul | $0{,}286\times 222$ | $0{,}351\times 180$ | $0{,}154\times 466$ | $0{,}173\times 37$ |
| Contribution en kg éq. CO₂ par MWh utile | 63,5 | 63,2 | **71,8** | 6,4 |

Malgré sa part de 15,4 %, **le fioul contribue le plus aux émissions** des quatre énergies étudiées.

### Q1.4
#### Solution

Le document de correction prend pour référence la somme des quatre contributions arrondies, en kg éq. CO₂ par MWh utile. C’est un bilan partiel, qui couvre 96,4 % des foyers.

$$
\begin{aligned}
E_0&=63{,}5+63{,}2+71{,}8+6{,}4\\
E_0&=204{,}9
\end{aligned}
$$

Le bois est le choix le moins émetteur pour remplacer le fioul parmi les quatre énergies comparées. Si tous les foyers l’utilisaient, le facteur moyen serait celui de la filière bois, soit 37 dans la même unité.

$$
\begin{aligned}
G&=E_0-E_{\mathrm{bois}}\\
G&=204{,}9-37\\
G&=167{,}9\ \text{kg éq. CO}_2/\text{MWh utile}\\
g&=\frac{G}{E_0}\\
g&\approx 0{,}8194\\
g&\approx 81{,}9\,\%
\end{aligned}
$$

**Le gain estimé avec ce bilan est d’environ 82 %.** Pour calculer la baisse à l’échelle de tous les foyers, il faudrait aussi connaître les facteurs d’émission des modes de chauffage des 3,6 % restants.

## Partie 2 — Quel est l’impact du chauffage au bois sur les émissions de particules fines ?

### Q2.1
#### Solution

Les PM10, de diamètre inférieur à 10 µm, pénètrent dans les voies respiratoires et peuvent transporter des métaux lourds et des hydrocarbures cancérigènes. Le DT1 signale des risques accrus **d’accidents cardiaques, d’accidents vasculaires cérébraux et de cancers du poumon ou des sinus de la face**.

### Q2.2
#### Solution

En Île-de-France en 2010, le secteur résidentiel produit 29 % des PM10. Le chauffage au bois représente 80 % de cette fraction.

$$
\begin{aligned}
p_{\mathrm{bois}}&=p_{\text{résidentiel}}\times p_{\text{bois dans le résidentiel}}\\
p_{\mathrm{bois}}&=29\,\%\times 0{,}80\\
p_{\mathrm{bois}}&=23{,}2\,\%
\end{aligned}
$$

**Le bois des ménages représente 23,2 % du total, contre 25 % pour le trafic routier.** L’écart est de 1,8 point.

### Q2.3
#### Solution

Les foyers ouverts produisent la moitié des émissions du chauffage au bois.

$$
\begin{aligned}
p_{\mathrm{ouverts}}&=0{,}50\,p_{\mathrm{bois}}\\
p_{\mathrm{ouverts}}&=0{,}50\times 23{,}2\,\%\\
p_{\mathrm{ouverts}}&=11{,}6\,\%
\end{aligned}
$$

Ces cheminées représentent donc **11,6 % des PM10 de la région**.

### Q2.4
#### Solution

À service de chauffage identique, l’insert à granulés divise par huit les émissions d’un foyer ouvert. En prenant pour base 100 les émissions régionales initiales, on obtient

$$
\begin{aligned}
p_{\mathrm{remplacement}}&=\frac{p_{\mathrm{ouverts}}}{8}\\
p_{\mathrm{remplacement}}&=1{,}45\,\%\\
\Delta p&=11{,}6\,\%-1{,}45\,\%\\
\Delta p&=10{,}15\,\%
\end{aligned}
$$

Toutes les autres sources restant inchangées, le total passe de 100 à 89,85, soit 10,15 points de moins sur cette base. On évite ainsi les sept huitièmes des rejets des appareils remplacés. **Le remplacement réduit de 87,5 % les émissions des appareils concernés et de 10,15 % les émissions régionales de PM10.**

Après le remplacement, les inserts représentent **environ 1,61 % du nouveau total régional** ($1{,}45/89{,}85$).

## Partie 3 — Comment évaluer la consommation annuelle en granulés ?

### Q3.1
#### Solution

D’après le DT2, le pouvoir calorifique inférieur (PCI) est de **9,97 kWh par litre de fioul domestique** et de **4 600 kWh par tonne de granulés**, soit 4,60 kWh par kilogramme.

### Q3.2
#### Solution

La chaudière restitue 75 % de l’énergie libérée par les 1 380 L de fioul consommés en un an.

$$
\begin{aligned}
E_T&=\eta_f V_f\,\mathrm{PCI}_f\\
E_T&=0{,}75\times 1\,380\times 9{,}97\ \mathrm{kWh}\\
E_T&=10\,318{,}95\ \mathrm{kWh}
\end{aligned}
$$

Le besoin annuel de chaleur utile est donc d’environ **10 319 kWh**.

### Q3.3
#### Solution

Le DT3 indique un rendement à charge partielle de **91 %** pour la chaudière Euroclima 32. À chaleur utile inchangée et avec le PCI exprimé par kilogramme,

$$
\begin{aligned}
E_T&=\eta_G m_G\,\mathrm{PCI}_G\\
m_G&=\frac{E_T}{\eta_G\,\mathrm{PCI}_G}\\
m_G&=\frac{10\,318{,}95}{0{,}91\times 4{,}60}\ \mathrm{kg}\\
m_G&\approx 2\,465\ \mathrm{kg}
\end{aligned}
$$

Il faut stocker environ **2,47 tonnes de granulés** pour la saison.

### Q3.4
#### Solution

Avec la masse volumique apparente de $600\ \mathrm{kg/m^3}$ du DT4, le volume nécessaire est

$$
\begin{aligned}
V_G&=\frac{m_G}{\rho_G}\\
V_G&\approx\frac{2\,465}{600}\ \mathrm{m^3}\\
V_G&\approx 4{,}11\ \mathrm{m^3}
\end{aligned}
$$

**Le silo ECO200P convient en configuration haute.** Le DT5 annonce jusqu’à 4,6 m³ et 3,1 t, au-dessus des 4,11 m³ et 2,47 t nécessaires. Le réglage minimal de 3,2 m³ serait insuffisant.

### Q3.5
#### Solution

À la dernière graduation du DT6, pour 2019, la courbe de consommation atteint environ **1 800 000 t** et celle de production environ **1 650 000 t**.

$$
\begin{aligned}
\Delta m&=m_{\text{consommée}}-m_{\mathrm{produite}}\\
\Delta m&\approx 150\,000\ \mathrm{t}
\end{aligned}
$$

La consommation dépasse la production nationale. Les importations sont supérieures aux exportations et compensent cet écart, à variation de stocks négligée.

### Q3.6
#### Solution

Si l’ensemble de la production française était affecté au chauffage des ménages, à raison de 2,5 t par foyer et par an,

$$
\begin{aligned}
N&=\frac{m_{\mathrm{produite}}}{m_{\text{par foyer}}}\\
N&\approx\frac{1\,650\,000}{2{,}5}\\
N&\approx 660\,000
\end{aligned}
$$

La production de 2019 correspond à la consommation annuelle d’environ **660 000 foyers**.

### Q3.7
#### Solution

Les granulés valorisent les sciures et copeaux de bois. Ils permettent de remplacer le fioul, de réduire les émissions de gaz à effet de serre et, lorsqu’ils remplacent des foyers ouverts, de diminuer les rejets de PM10. **La généralisation reste limitée par les émissions résiduelles de particules et par la disponibilité du combustible.** Malgré sa progression, la production française de 2019 ne couvre déjà pas la consommation.

Avant de généraliser la solution, il faut comparer les coûts d’installation, d’entretien et de combustible. Sur le plan social, il faut évaluer la capacité des ménages à financer l’équipement et les effets sur l’emploi local. Sur le plan environnemental, il reste à vérifier le renouvellement de la ressource forestière et à chiffrer les émissions liées à la fabrication et au transport des granulés.

## Partie 4 — Comment optimiser le fonctionnement de la chaudière ?

### Q4.1
#### Solution

Sur le diagramme de blocs internes du DR1, les traits à repasser sont les suivants.

| Couleur et nature du flux | Trajet à repasser |
|---|---|
| **Bleu**, consigne | Entrée « Consigne température » → tableau de commande |
| **Bleu**, température extérieure | Sonde extérieure → carte de gestion du chauffage |
| **Bleu**, température de l’eau | Départ d’eau en sortie d’échangeur → sonde de température d’eau de départ → carte de gestion du chauffage |
| **Vert**, granulés | Entrée des granulés → réserve du silo journalier → vis de dosage → vis anti-retour de flammes → chambre de combustion |
| **Orange ou jaune**, énergie | Chambre de combustion → échangeur de chaleur, sur la liaison « Chaleur » |

## Détermination de la puissance de chauffe nécessaire

### Q4.2
#### Solution

Après 5 h, la consigne intérieure passe à 20 °C. Sur le DT7, on part de 7 °C en abscisse et on monte jusqu’à la droite de consigne 20 °C. On lit entre 42 et 43 °C en ordonnée. **On retient 43 °C en arrondissant au degré supérieur.** La lecture à 42 °C est également admise.

### Q4.3
#### Solution

La chaudière contient 90 L d’eau (DT3). Avec le volume exprimé en mètres cubes,

$$
\begin{aligned}
m_{\mathrm{eau}}&=\rho_{\mathrm{eau}}V_{\mathrm{eau}}\\
m_{\mathrm{eau}}&=1\,000\times 0{,}090\ \mathrm{kg}\\
m_{\mathrm{eau}}&=90\ \mathrm{kg}
\end{aligned}
$$

Pour porter l’eau de retour de 23 °C à 43 °C, la chaleur à fournir vaut

$$
\begin{aligned}
Q_E&=m_{\mathrm{eau}}C(\theta_{\mathrm{edc}}-\theta_{\mathrm{retour}})\\
Q_E&=90\times 4\,185\times(43-23)\ \mathrm{J}\\
Q_E&=7\,533\,000\ \mathrm{J}
\end{aligned}
$$

Il faut **7,53 MJ**. Avec une lecture à 42 °C, l’écart de température serait de 19 °C et la chaleur nécessaire de **7,16 MJ**.

### Q4.4
#### Solution

La montée en température doit durer 10 min, soit 600 s.

$$
\begin{aligned}
P_c&=\frac{Q_E}{\Delta t}\\
P_c&=\frac{7\,533\,000}{600}\ \mathrm{W}\\
P_c&=12\,555\ \mathrm{W}
\end{aligned}
$$

Il faut donc **environ 12 600 W** à 43 °C. La variante à 42 °C donne environ **11 900 W**.

## Détermination de la quantité optimale de granulés par cycle

### Q4.5
#### Solution

Un kilogramme contient $10^3$ grammes et un mètre cube contient $10^9$ millimètres cubes. Après conversion, la masse volumique des granulés vaut

$$
\begin{aligned}
\rho_G&=600\times\frac{10^3}{10^9}\ \mathrm{g/mm^3}\\
\rho_G&=6{,}0\times 10^{-4}\ \mathrm{g/mm^3}
\end{aligned}
$$

Le volume utile de la vis est de 125 000 mm³ par tour (DT4).

$$
\begin{aligned}
m_{\mathrm{tour}}&=\rho_G V_{\mathrm{tour}}\\
m_{\mathrm{tour}}&=6{,}0\times 10^{-4}\times 125\,000\ \mathrm{g}\\
m_{\mathrm{tour}}&=75\ \mathrm{g}
\end{aligned}
$$

La vis peut donc apporter **75 g au maximum par tour**.

### Q4.6
#### Solution

Le motoréducteur du DT8 entraîne la vis à 3 tr/min pendant 20 s par cycle.

$$
\begin{aligned}
n&=N\frac{t_{\mathrm{cycle}}}{60}\\
n&=3\times\frac{20}{60}\ \mathrm{tour}\\
n&=1\ \mathrm{tour}
\end{aligned}
$$

Un cycle d’alimentation correspond à **un tour de vis**.

### Q4.7
#### Solution

À un débit moyen de 0,7 g/s pendant 10 min, la masse demandée et le nombre théorique de cycles sont

$$
\begin{aligned}
m_{\mathrm{tot}}&=\dot m\,\Delta t\\
m_{\mathrm{tot}}&=0{,}7\times 600\ \mathrm{g}\\
m_{\mathrm{tot}}&=420\ \mathrm{g}\\
n_{\mathrm{cycles}}&=\frac{m_{\mathrm{tot}}}{m_{\mathrm{cycle}}}\\
n_{\mathrm{cycles}}&=\frac{420}{75}\\
n_{\mathrm{cycles}}&=5{,}6
\end{aligned}
$$

En supposant la vis pleine à chaque tour, **6 cycles complets** sont nécessaires pour atteindre au moins **420 g**. Ils délivrent alors 450 g, soit 30 g de plus que la cible.

## Détermination du volume optimal d’air par cycle

### Q4.8
#### Solution

À l’abscisse $\lambda_{\text{réf}}=1{,}3$, la droite du DT9 donne un rapport massique $A/G$ d’environ **7,8**. Pour les 75 g de granulés d’un cycle,

$$
\begin{aligned}
m_{\mathrm{air}}&=\frac{A}{G}\,m_{\mathrm{cycle}}\\
m_{\mathrm{air}}&=7{,}8\times 75\ \mathrm{g}\\
m_{\mathrm{air}}&=585\ \mathrm{g}\\
V_{\mathrm{air}}&=\frac{m_{\mathrm{air}}}{\rho_{\mathrm{air}}}\\
V_{\mathrm{air}}&=\frac{0{,}585}{1{,}204}\ \mathrm{m^3}\\
V_{\mathrm{air}}&\approx 0{,}486\ \mathrm{m^3}
\end{aligned}
$$

Il faut **585 g d’air, soit environ 486 L par cycle de 20 s**.

### Q4.9
#### Solution

Le débit pendant le cycle, rapporté à une heure, est

$$
\begin{aligned}
Q_{V,\mathrm{air}}&=\frac{V_{\mathrm{air}}}{t_{\mathrm{cycle}}/3\,600}\\
Q_{V,\mathrm{air}}&\approx\frac{0{,}486\times 3\,600}{20}\ \mathrm{m^3/h}\\
Q_{V,\mathrm{air}}&\approx 87{,}5\ \mathrm{m^3/h}
\end{aligned}
$$

Le maximum du DT3 est de 290 m³/h. **Le moto-ventilateur peut fournir les 87,5 m³/h nécessaires.**

### Q4.10
#### Solution

En projetant les bords de la bande grisée du DT9 sur l’axe de $\lambda$, on lit une zone idéale d’environ **1,3 à 1,5**.

Le document de correction 21-2D2IDITECME3C donne pour cette question et pour le DR2 des seuils de **1,2 et 1,4**, décalés d’environ 0,1 par rapport à la lecture du graphique.

### Q4.11
#### Solution

L’extraction des fumées commande l’entrée d’air frais. Un excès d’air appelle une diminution de la vitesse du ventilateur et un manque d’air son augmentation. Le premier losange teste **$\lambda>\lambda_{\max}$** et le second **$\lambda<\lambda_{\min}$**. Dans le DR2 corrigé, ces tests sont **$\lambda>1{,}4$** puis **$\lambda<1{,}2$**. Avec les seuils lus sur le DT9, on teste **$\lambda>1{,}5$** puis **$\lambda<1{,}3$**.

```text
Début
    Cv ← 512
    Attendre 10 s
    Tant que la chaudière est en marche
        Lire λ
        Si λ > λ_max alors
            Cv ← Cv − 10
        Sinon si λ < λ_min alors
            Cv ← Cv + 10
        Fin si
        Attendre 10 s
    Fin tant que
Fin
```

Entre les deux seuils et aux seuils eux-mêmes, **la consigne reste inchangée**.

## Partie spécifique — Innovation technologique et éco-conception

## Partie A — Comment adapter le stockage des granulés ?

### QA.1
#### Solution

La partie A fixe une nouvelle hypothèse de dimensionnement. La réserve annuelle est de 5 000 L, soit 5,0 m³ pour 3 000 kg. Le **silo de type 5.5** du DTS2 offre 5,5 m³ pour une emprise carrée de 2,20 m de côté, compatible avec le cadre prévu.

$$
\begin{aligned}
S_{\mathrm{sol}}&=L^2\\
S_{\mathrm{sol}}&=2{,}20^2\ \mathrm{m^2}\\
S_{\mathrm{sol}}&=4{,}84\ \mathrm{m^2}
\end{aligned}
$$

Il faut réserver **2,20 m sur 2,20 m au sol** et une **hauteur libre supérieure à 2,50 m** pour loger le silo complet.

### QA.2
#### Solution

La poche textile transmet le poids des granulés le long des quatre barres horizontales du cadre. Par symétrie, chaque barre reprend un quart du poids. On modélise ensuite cette action par une charge verticale uniforme, dirigée vers le bas sur toute la longueur de chaque barre. La longueur chargée totale est $4L$.

$$
\begin{aligned}
4Lq&=Mg\\
q&=\frac{Mg}{4L}\\
q&=\frac{3\,000\times 9{,}81}{4\times 2{,}20}\ \mathrm{N/m}\\
q&\approx 3\,344\ \mathrm{N/m}
\end{aligned}
$$

Chaque barre porte **environ 3,34 kN par mètre**.

### QA.3
#### Solution

Dans le modèle 1, on suppose que chacun des quatre pieds reprend le quart du poids des granulés.

$$
\begin{aligned}
F&=\frac{Mg}{4}\\
F&=\frac{3\,000\times 9{,}81}{4}\ \mathrm{N}\\
F&=7\,357{,}5\ \mathrm{N}
\end{aligned}
$$

Le cadre exerce cet effort vers le bas en tête du pied. Le sol exerce un effort égal vers le haut à sa base. Ces deux forces axiales tendent à raccourcir le pied, sollicité en **compression de 7,36 kN**.

### QA.4
#### Solution

Le profilé carré creux mesure 80 mm de côté pour 4 mm d’épaisseur. Le vide intérieur mesure donc 72 mm de côté. La section résistante vaut

$$
\begin{aligned}
S&=a^2-(a-2e)^2\\
S&=(80^2-72^2)\ \mathrm{mm^2}\\
S&=1\,216\ \mathrm{mm^2}
\end{aligned}
$$

En comptant la traction positivement, la contrainte normale moyenne s’écrit

$$
\begin{aligned}
\sigma&=-\frac{F}{S}\\
\sigma&=-\frac{7\,357{,}5}{1\,216}\ \mathrm{N/mm^2}\\
\sigma&\approx-6{,}05\ \mathrm{MPa}
\end{aligned}
$$

La contrainte de compression a pour valeur absolue **6,05 MPa**.

### QA.5
#### Solution

Sous le poids réparti, les traverses du cadre fléchissent. Leurs sections d’extrémité tendent à tourner. L’encastrement conserve l’angle entre une traverse et le pied et transmet un moment au pied. **Celui-ci fléchit donc en plus de se comprimer**, comme l’indique le DTS4.

### QA.6
#### Solution

Une poussée horizontale en haut du modèle 1 peut décaler le cadre par rapport aux appuis, accentuer la flexion des pieds et aller jusqu’au repliement du portique et à son effondrement.

Dans le modèle 2, les **barres disposées en croix de Saint-André** triangulent les faces. Elles reprennent la poussée par des efforts axiaux, limitent le déplacement latéral du cadre et stabilisent la structure.

### QA.7
#### Solution

Sur la carte de contraintes du DTS5, le maximum de la contrainte équivalente de von Mises est de 103,1 MPa. Cette valeur reste inférieure à la limite d’élasticité de l’acier S235, égale à 235 MPa. Le coefficient de sécurité disponible est

$$
\begin{aligned}
s_{\mathrm{disponible}}&=\frac{R_e}{\sigma_{\max}}\\
s_{\mathrm{disponible}}&\approx\frac{235}{103{,}1}\\
s_{\mathrm{disponible}}&\approx 2{,}28
\end{aligned}
$$

**Le modèle 2 vérifie la condition de résistance élastique sous la charge simulée.**

### QA.8
#### Solution

Sous le même chargement, le déplacement maximal passe de 3,803 mm pour le modèle 1 (DTS4) à 1,76 mm pour le modèle 2 (DTS5).

$$
\begin{aligned}
r&=\frac{u_1-u_2}{u_1}\\
r&=\frac{3{,}803-1{,}76}{3{,}803}\\
r&\approx 53{,}7\,\%
\end{aligned}
$$

**On retient le modèle 2.** Son déplacement maximal est réduit de plus de moitié, il résiste à la charge prévue et son contreventement améliore la stabilité latérale.

## Partie B — Comment optimiser l’alimentation en granulés ?

### QB.1
#### Solution

Dans la vue côté chaîne du DRS1, **la roue (23) tourne dans le sens antihoraire**. Avec son pas à droite, la vis (3) reculerait vers la roue (23) si on la faisait tourner dans un écrou immobile. Dans le doseur, la vis est bloquée en translation et le conduit freine l’entraînement des granulés en rotation. Les filets poussent donc les granulés dans le sens opposé au recul de la vis, de la zone de chute sous le silo vers le sas rotatif.

### QB.2
#### Solution

Au point de contact, la direction de déplacement de la chaîne est tangente à la roue. Elle entraîne la roue (22) par le côté opposé à celui des deux roues de vis.

| Repère sur le DRS1 | Flèche à tracer, vue côté chaîne |
|---|---|
| Pignon moteur (20) | Antihoraire |
| Roue (21) de la vis de sécurité | Antihoraire |
| Roue (22) du sas | Horaire |
| Roue (23) de la vis de dosage | Antihoraire |

**Le brin incliné de droite monte du pignon (20) vers la roue (23)** en passant près du tendeur. La chaîne redescend par (22) puis (21). Le brin inférieur va de (21) vers (20), de gauche à droite.

### QB.3
#### Solution

L’engrènement des maillons sur les dents assure la synchronisation des deux vis et du sas. D’après le DTS7, **la chaîne transmet des couples importants, supporte les températures élevées et a une longue durée de vie**. Les courroies présentées sont prévues pour des températures moyennes. La courroie plate peut aussi glisser. Le tendeur (25) assure la tension de la chaîne, dont l’inconvénient est le bruit.

### QB.4
#### Solution

On compte positivement les rotations antihoraires du DRS1. La chaîne fait passer le même nombre de dents par minute sur chaque roue. En valeur absolue,

$$
Z_i\lvert N_i\rvert=Z_{20}\lvert N_{20}\rvert
$$

Le pignon moteur (20) de 13 dents tourne à sa vitesse maximale de 1,5 tr/min. La vis de dosage est solidaire de la roue (23) de 28 dents.

$$
\begin{aligned}
N_3&=\frac{Z_{20}}{Z_{23}}N_{20}\\
N_3&=\frac{13}{28}\times 1{,}5\ \mathrm{tr/min}\\
N_3&\approx+0{,}6964\ \mathrm{tr/min}
\end{aligned}
$$

Le sas est solidaire de la roue (22), de même nombre de dents que (23), mais entraînée en sens inverse.

$$
\begin{aligned}
N_{13}&=-N_3\\
N_{13}&\approx-0{,}6964\ \mathrm{tr/min}
\end{aligned}
$$

La vis de sécurité est solidaire de la roue (21) de 20 dents.

$$
\begin{aligned}
N_4&=\frac{Z_{20}}{Z_{21}}N_{20}\\
N_4&=\frac{13}{20}\times 1{,}5\ \mathrm{tr/min}\\
N_4&=+0{,}975\ \mathrm{tr/min}
\end{aligned}
$$

**La vis de dosage et le sas tournent à environ 0,70 tr/min en sens opposés.** La vis de sécurité tourne plus vite, dans le sens de la vis de dosage.

### QB.5
#### Solution

Le DTS6 donne le volume maximal déplacé **par tour**. Le débit volumique maximal est donc le produit de ce volume par le nombre de tours effectués en une minute.

$$
Q_{i,\max}=V_{i,\mathrm{tour}}\lvert N_i\rvert
$$

| Organe dans l’ordre du transport | Volume en mm³/tr | Calcul du débit | Capacité en mm³/min |
|---|---:|---:|---:|
| Vis de dosage (3) | 125 000 | $125\,000\times 1{,}5\times 13/28$ | **87 054** |
| Sas (13) | 150 000 | $150\,000\times 1{,}5\times 13/28$ | **104 464** |
| Vis de sécurité (4) | 250 000 | $250\,000\times 0{,}975$ | **243 750** |

Les 150 000 mm³ par tour du sas comprennent déjà le volume de ses huit logements. **La capacité de transport augmente vers le foyer.** Le sas peut absorber tout ce que dose la première vis, puis la vis de sécurité peut évacuer tout ce que livre le sas. Cela limite les accumulations et les bourrages. En régime établi sans accumulation, le débit réel reste celui imposé par le dosage.

### QB.6
#### Solution

Les alvéoles du sas se remplissent côté vis de dosage, tournent puis se vident côté vis de sécurité. Les cloisons du rotor séparent les deux ouvertures. **Le sas interrompt le passage direct entre le foyer et le silo journalier** et limite ainsi le risque de propagation d’une flamme vers la réserve.

### QB.7
#### Solution

L’hélice doit être soudée sur l’axe et l’extrémité de la vis peut atteindre 600 °C. D’après le DTS8, **un acier inoxydable soudable dont la température maximale d’utilisation dépasse 600 °C** satisfait ces deux exigences. Un superalliage à base de nickel situé dans la même zone de sélection conviendrait aussi.

### QB.8
#### Solution

**L’alimentation répond aux contraintes de dosage, de fiabilité et de sécurité étudiées.** La chaîne synchronise les trois organes et résiste à la chaleur. La première vis fixe la quantité délivrée. Les deux organes en aval disposent d’une capacité supérieure qui réduit le risque de bourrage. Le sas coupe le passage direct vers le stock et le matériau retenu pour la vis de sécurité supporte la température au voisinage du foyer.

## Partie C — Comment assurer l’alimentation en granulés de façon autonome ?

### QC.1
#### Solution

Sur le DRS2, on cote les deux hauteurs à partir du niveau du sol.

| Cote | Position sur le dessin | Valeur |
|---|---|---:|
| $H$ | Du sol à l’arrivée A au-dessus de la chaudière | **2,20 m** |
| $h$ | Du sol au départ D sous l’axe du silo | **0,30 m** |
| $L$ | Distance horizontale entre la verticale de A et l’axe du silo passant par D | **4,00 m** |

La largeur de 2,20 m déjà portée au-dessus du silo est une cote distincte.

### QC.2
#### Solution

Pour les granulés de l’étude, on retient une masse volumique apparente de 600 kg/m³, comme au DT4 et dans les données de la partie A (3 000 kg pour 5,0 m³). On la rapporte à celle de l’eau.

$$
\begin{aligned}
d&=\frac{\rho_G}{\rho_{\mathrm{eau}}}\\
d&=\frac{600}{1\,000}\\
d&=0{,}60
\end{aligned}
$$

La densité maximale admise par le convoyeur MA40 est de 0,70 (DTS9). **Les granulés étudiés sont compatibles avec le convoyeur.** La masse volumique minimale de 600 kg/m³ indiquée par le DTS1 ne suffit pas à garantir cette compatibilité pour tout lot. La limite du convoyeur correspond à 700 kg/m³.

### QC.3
#### Solution

Depuis D, tracer l’horizontale vers la chaudière. Elle coupe la verticale de A en B. Depuis A, tracer une demi-droite qui descend vers la droite à **45°** de l’horizontale. Elle rencontre l’horizontale de D en C.

Pour construire le raccord, tracer une parallèle à chaque droite à **0,80 m** de distance, du côté intérieur du coude. Leur intersection O est le centre du cercle. Les projections orthogonales de O sur la droite inclinée et sur l’horizontale donnent respectivement E et F.

**L’axe définitif suit le segment DF, l’arc de cercle FE, puis le segment EA.** Inscrire le rayon $R=0{,}80\ \mathrm{m}$ et l’angle au centre $\alpha=45^\circ$. Les deux raccordements sont tangents.

### QC.4
#### Solution

On approche d’abord l’axe par la ligne brisée DCA. Le triangle ABC est rectangle isocèle en B.

$$
\begin{aligned}
AB&=H-h\\
AB&=(2{,}20-0{,}30)\ \mathrm{m}\\
AB&=1{,}90\ \mathrm{m}\\
BC&=1{,}90\ \mathrm{m}\\
AC&=\frac{AB}{\cos 45^\circ}\\
AC&\approx 2{,}69\ \mathrm{m}\\
CD&=L-BC\\
CD&=2{,}10\ \mathrm{m}
\end{aligned}
$$

La longueur approchée demandée est donc

$$
\begin{aligned}
\ell_{\text{approchée}}&=AC+CD\\
\ell_{\text{approchée}}&\approx 4{,}79\ \mathrm{m}
\end{aligned}
$$

Le coude arrondit légèrement ce trajet. Chaque portion retranchée, CE ou CF, mesure $R\tan(22{,}5^\circ)$. L’arc mesure $R\pi/4$.

$$
\begin{aligned}
\ell&=AC+CD-2R\tan(22{,}5^\circ)+R\frac{\pi}{4}\\
\ell&\approx 4{,}75\ \mathrm{m}
\end{aligned}
$$

Les deux calculs donnent **environ 4,8 m de tube** au décimètre près.

## Partie D — Synthèse

### QD.1
#### Solution

**Stockage.** Le silo de 5,5 m³ contient les 5 m³ prévus pour une saison dans l’étude ITEC. Il tient dans un local offrant 2,20 m sur 2,20 m au sol et plus de 2,50 m de hauteur libre. Le cadre contreventé limite les déplacements et reste dans le domaine élastique sous la charge étudiée.

**Alimentation du foyer.** La transmission par chaîne impose les rapports de vitesse. Les vis et le sas assurent un dosage régulier avec des capacités croissantes vers la combustion, ce qui réduit les risques de bourrage. Le sas compartimenté et l’acier inoxydable adapté à la chaleur contribuent à la sécurité.

**Transfert automatique.** Le convoyeur flexible MA40 accepte la densité des granulés étudiés. Le tracé d’environ 4,8 m respecte les cotes prévues pour le modèle, avec un rayon de 0,80 m et une inclinaison de 45°. Le DTS9 indique une capacité de 120 kg/h à cette inclinaison. Cette technologie déjà employée dans l’industrie réduit les manutentions. Le tube fermé limite la dispersion des poussières et le fonctionnement silencieux convient à une habitation.

**Les solutions permettent donc une alimentation autonome sur la saison étudiée**, sous réserve de disposer du local prévu et de remplir le silo en début de saison.

## Bilan

Dans l’habitation initialement chauffée au fioul, **2,47 t de granulés** fournissent les quelque **10,3 MWh utiles** de la saison. À la relance du matin, une puissance d’environ **12,6 kW** porte l’eau de 23 à 43 °C en 10 min. Chaque tour de vis peut doser **75 g** de granulés, auxquels correspondent **0,486 m³ d’air** au point de réglage étudié.

La réserve saisonnière, le convoyeur et le dosage remplissent trois fonctions distinctes. Le stockage assure l’autonomie, le convoyeur évite les manutentions répétées et la régulation adapte l’air à la combustion. L’intérêt climatique doit rester associé à la maîtrise des particules fines et à la disponibilité du bois.
