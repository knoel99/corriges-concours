# Bac technologique STI2D — Corrigé — STI2D sept-2021-sujet -ITEC (septembre) 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0e738e192ee326a5ff96fb8794394254e76c639d#diff-2cb3dcb8160181eb36def015004694a26b3b2b9d07d60b3a60a4034558159458) |

## Présentation du sujet

Une famille envisage de remplacer le fioul par des granulés, avec une alimentation automatique du foyer. **Une baisse des émissions de gaz à effet de serre suffit-elle à justifier le changement de chauffage ?**

Les **4 h** de l’épreuve se répartissent entre deux copies indépendantes. Les temps indiqués dans le sujet sont de **2 h 30 pour la partie commune** (12 points) et **1 h 30 pour l’ITEC** (8 points).

- **Parties 1 et 2.** Il faut combiner des pourcentages, comparer les filières pour un même service rendu et distinguer les effets sur le climat des effets sur la qualité de l’air.
- **Parties 3 et 4.** Le calcul de la réserve annuelle mobilise le pouvoir calorifique et le rendement. Le réglage du matin fait intervenir la capacité thermique, la puissance, les débits et un algorithme de régulation.
- **Partie spécifique.** Le candidat traite **A ou B au choix**, puis **C et D**. A porte sur la résistance du support. B étudie les mouvements et les débits de l’écluse. C demande un tracé coté et un calcul de longueur. D réunit les décisions techniques.

Le guide traite les 47 questions des deux parcours. Les lectures directes des DT1 à DT3 permettent d’avancer vite. Pour la partie commune, on peut réserver 30 min aux émissions, 35 min au bilan annuel, 75 min au fonctionnement et 10 min à la vérification des documents réponses. En ITEC, garder une trentaine de minutes pour le tracé de C et la synthèse de D.

La difficulté principale est le changement d’échelle. D’une question à l’autre, on raisonne sur une saison, sur dix minutes ou sur un seul tour de vis. Repérer la durée et l’unité de chaque donnée avant de calculer.

## Partie commune — Chaudière à granulés

## Partie 1 — Le chauffage au bois permet-il de réduire les émissions de gaz à effet de serre ?

**Rappel de cours.** Le facteur d’émission rapporte une masse de gaz à effet de serre à une quantité de chaleur reçue par l’usager. Le kilogramme équivalent CO₂ permet de comparer plusieurs gaz sur une même échelle. Le DT1 tient compte du cycle de vie, notamment du conditionnement et du transport du bois.

### Q1.1
> [!INDICATION]
> Sur le premier graphique du DT1, repérer l’unité de l’axe horizontal. Comparer les longueurs des barres pour une même chaleur utile.

#### Solution

Pour un même mégawattheure de chaleur utile, **le fioul** présente le facteur d’émission le plus élevé du DT1, avec **466 kg équivalent CO₂ par MWh utile**.

### Q1.2
> [!INDICATION]
> Chercher dans le DT1 le tableau qui dénombre les foyers selon leur énergie de chauffage.

#### Solution

**L’électricité** arrive en tête avec **35,1 %** des foyers, devant le gaz qui en représente 28,6 %.

> [!PIEGE]
> Le graphique et le tableau du DT1 ne classent pas les énergies selon le même critère. Avant de retenir la valeur la plus élevée, lire le titre et l’unité.

### Q1.3
> [!INDICATION]
> Prendre comme modèle la colonne du gaz et identifier les deux informations qui y sont combinées.

> [!INDICATION]
> Pour le bois, utiliser la valeur moyenne de la filière. Convertir chaque pourcentage en fraction de l’ensemble des foyers.

#### Solution

Le calcul du tableau revient à attribuer le même besoin de chaleur à chaque foyer. Pour le gaz, 286 foyers sur 1 000 conduisent à pondérer le facteur 222 par 0,286.

La contribution d’une énergie est le produit de sa part $p_i$ dans le chauffage des foyers, exprimée en fraction, par son facteur d’émission $f_i$.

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
> [!INDICATION]
> Comparer les émissions pour un MWh utile avant et après le changement. Quel bilan doit servir de référence pour chiffrer la baisse en pourcentage ?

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

En gardant les produits non arrondis de Q1.3, on trouve 204,837 pour le bilan de référence et 167,837 pour le gain, en kg éq. CO₂ par MWh utile. Les deux façons d’arrondir conduisent à la même baisse de 81,9 % au dixième de point.

## Partie 2 — Quel est l’impact du chauffage au bois sur les émissions de particules fines ?

On change de polluant et de territoire. Les chiffres de cette partie sont ceux des PM10 en Île-de-France en 2010. **Rappel de cours.** Une proportion à l’intérieur d’un sous-ensemble doit être multipliée par la part de ce sous-ensemble pour être exprimée par rapport au total.

### Q2.1
> [!INDICATION]
> Relier la taille des particules à leur trajet dans l’organisme. Classer ensuite les atteintes citées dans le DT1 par type de risque.

#### Solution

Les PM10, de diamètre inférieur à 10 µm, pénètrent dans les voies respiratoires et peuvent transporter des métaux lourds et des hydrocarbures cancérigènes. Le DT1 signale des risques accrus **d’accidents cardiaques, d’accidents vasculaires cérébraux et de cancers du poumon ou des sinus de la face**.

### Q2.2
> [!INDICATION]
> Commencer par 100 unités de PM10 régionales. La proportion indiquée sous le diagramme s’applique-t-elle aux 100 unités ou au seul secteur résidentiel ?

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

> [!PIEGE]
> Les 80 % mentionnés sous le diagramme se rapportent au secteur résidentiel. Les comparer directement à la part du trafic routier attribuerait au bois des émissions d’autres secteurs.

### Q2.3
> [!INDICATION]
> Le texte sous le graphique donne la part des foyers ouverts dans les rejets du chauffage au bois. Sur quelle quantité de Q2.2 doit-elle s’appliquer ?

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
> [!INDICATION]
> À partir d’un total de 100, isoler la part qui change.

> [!INDICATION]
> Retirer l’ancienne contribution des appareils remplacés, puis ajouter celle des nouveaux.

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

| Origine des émissions | Avant | Après |
|---|---:|---:|
| Appareils remplacés | 11,60 | 1,45 |
| Autres appareils au bois | 11,60 | 11,60 |
| Toutes les autres sources | 76,80 | 76,80 |
| **Total** | **100,00** | **89,85** |

## Partie 3 — Comment évaluer la consommation annuelle en granulés ?

**Rappel de cours.** Le PCI mesure l’énergie libérée par une unité de combustible, sans récupération de la chaleur de condensation de la vapeur d’eau. Le rendement est la fraction de cette énergie effectivement transmise au circuit de chauffage.

$$
\eta=\frac{E_{\mathrm{utile}}}{E_{\mathrm{combustible}}}
$$

Le passage du fioul aux granulés conserve le besoin de chaleur de l’habitation. Il change à la fois la quantité d’énergie fournie par unité de produit et la fraction récupérée.

### Q3.1
> [!INDICATION]
> Pour chaque ligne du DT2, lire ensemble la quantité de produit et l’énergie libérée.

#### Solution

D’après le DT2, le pouvoir calorifique inférieur (PCI) est de **9,97 kWh par litre de fioul domestique** et de **4 600 kWh par tonne de granulés**, soit 4,60 kWh par kilogramme.

### Q3.2
> [!INDICATION]
> Calculer l’énergie apportée à l’entrée de la chaudière par tous les litres de fioul. Quelle fraction parvient au circuit d’eau ?

#### Solution

L’énergie libérée lors de la combustion s’exprime en kWh puisque les litres du volume et les litres au dénominateur du PCI se simplifient.

$$
\begin{aligned}
E_f&=V_f\,\mathrm{PCI}_f\\
E_f&=1\,380\times 9{,}97\ \mathrm{kWh}\\
E_f&=13\,758{,}6\ \mathrm{kWh}
\end{aligned}
$$

La chaudière restitue 75 % de l’énergie libérée par les 1 380 L de fioul consommés en un an.

$$
\begin{aligned}
E_T&=\eta_f V_f\,\mathrm{PCI}_f\\
E_T&=0{,}75\times 1\,380\times 9{,}97\ \mathrm{kWh}\\
E_T&=10\,318{,}95\ \mathrm{kWh}
\end{aligned}
$$

Le besoin annuel de chaleur utile est donc d’environ **10 319 kWh**.

> [!METHODE]
> Un rendement inférieur à 1 impose une énergie utile plus petite que l’énergie d’entrée. Les 25 % perdus représentent ici environ 3 440 kWh.

### Q3.3
> [!INDICATION]
> Dans le DT3, distinguer la charge partielle de la puissance nominale.

> [!INDICATION]
> Déterminer d’abord la chaleur utile fournie par un seul kilogramme de granulés. Combien de fois faut-il cette quantité pour couvrir le besoin annuel ?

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

À charge partielle, chaque kilogramme de granulés fournit 4,186 kWh utiles. Pour vérifier la masse trouvée, le produit de 4,186 par 2 465 doit redonner environ 10 319 kWh.

> [!PIEGE]
> La chaudière au fioul et la chaudière à granulés n’ont pas le même rendement. Utiliser les 13 758,6 kWh initiaux comme besoin utile ferait compenser à la nouvelle chaudière les pertes de l’ancienne.

### Q3.4
> [!INDICATION]
> Retrouver le volume à partir de la masse volumique, puis vérifier les deux limites indiquées par le constructeur du silo.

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

Le contrôle peut aussi se faire à partir du silo réglé au plus grand volume. Pour les granulés étudiés,

$$
\begin{aligned}
m_{\text{à volume maximal}}&=\rho_G V_{\max}\\
m_{\text{à volume maximal}}&=600\times 4{,}6\ \mathrm{kg}\\
m_{\text{à volume maximal}}&=2\,760\ \mathrm{kg}
\end{aligned}
$$

La limite de volume est donc atteinte avant le tonnage maximal annoncé.

### Q3.5
> [!INDICATION]
> Repérer l’année qui suit la dernière date écrite sur l’axe. Identifier les courbes par les flèches de légende.

> [!INDICATION]
> Comparer les deux flux avec l’étranger pour expliquer l’écart.

#### Solution

À la dernière graduation du DT6, pour 2019, la courbe de consommation atteint environ **1 800 000 t** et celle de production environ **1 650 000 t**.

$$
\begin{aligned}
\Delta m&=m_{\text{consommée}}-m_{\mathrm{produite}}\\
\Delta m&\approx 150\,000\ \mathrm{t}
\end{aligned}
$$

La consommation dépasse la production nationale. Les importations sont supérieures aux exportations et compensent cet écart, à variation de stocks négligée.

Le « K » de l’échelle signifie mille tonnes. En l’absence de variation du stock, le bilan annuel s’écrit

$$
m_{\text{consommée}}=m_{\text{produite}}+m_{\text{importée}}-m_{\text{exportée}}
$$

Les lectures sont approchées. Le document de correction admet 1 750 à 1 850 milliers de tonnes consommées et 1 600 à 1 700 milliers de tonnes produites.

### Q3.6
> [!INDICATION]
> Le mot « produits » fixe la courbe à exploiter. Mettre la ressource nationale et le besoin par foyer dans la même unité de masse.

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

> [!PIEGE]
> Employer la consommation nationale inclurait les granulés importés. Le résultat surestimerait le nombre de foyers que la production française peut alimenter seule.

### Q3.7
> [!INDICATION]
> Pour chaque avantage, préciser quel chauffage est remplacé. Examiner ensuite ce qui changerait à l’échelle du pays sur les plans environnemental, économique et social.

#### Solution

Les granulés valorisent les sciures et copeaux de bois. Ils permettent de remplacer le fioul, de réduire les émissions de gaz à effet de serre et, lorsqu’ils remplacent des foyers ouverts, de diminuer les rejets de PM10. **La généralisation reste limitée par les émissions résiduelles de particules et par la disponibilité du combustible.** Malgré sa progression, la production française de 2019 ne couvre déjà pas la consommation.

Avant de généraliser la solution, il faut comparer les coûts d’installation, d’entretien et de combustible. Sur le plan social, il faut évaluer la capacité des ménages à financer l’équipement et les effets sur l’emploi local. Sur le plan environnemental, il reste à vérifier le renouvellement de la ressource forestière et à chiffrer les émissions liées à la fabrication et au transport des granulés.

> [!METHODE]
> Pour juger du coût pour le ménage, il faudrait rapprocher le prix des 2,47 t annuelles du prix des 1 380 L de fioul, puis intégrer l’investissement et l’entretien.

## Partie 4 — Comment optimiser le fonctionnement de la chaudière ?

La chaudière reçoit une consigne, dose le combustible et règle l’arrivée d’air. Le DR1 permet de suivre chaque trajet. Le DR2 traduit la réaction du système lorsqu’une mesure s’écarte de la plage souhaitée.

### Q4.1
> [!INDICATION]
> Repérer les ports d’entrée du DR1. Suivre le combustible jusqu’au foyer, puis distinguer les mesures de température et le transfert thermique.

#### Solution

Sur le diagramme de blocs internes du DR1, les traits à repasser sont les suivants.

| Couleur et nature du flux | Trajet à repasser |
|---|---|
| **Bleu**, consigne | Entrée « Consigne température » → tableau de commande |
| **Bleu**, température extérieure | Sonde extérieure → carte de gestion du chauffage |
| **Bleu**, température de l’eau | Départ d’eau en sortie d’échangeur → sonde de température d’eau de départ → carte de gestion du chauffage |
| **Vert**, granulés | Entrée des granulés → réserve du silo journalier → vis de dosage → vis anti-retour de flammes → chambre de combustion |
| **Orange ou jaune**, énergie | Chambre de combustion → échangeur de chaleur, sur la liaison « Chaleur » |

> [!PIEGE]
> Une consigne de rotation des vis est une information de commande. La colorer en vert la confondrait avec le flux physique des granulés. De même, le taux d’oxygène est une mesure différente de la température.

## Détermination de la puissance de chauffe nécessaire

**Rappel de cours.** Sans changement d’état, la chaleur reçue par l’eau est proportionnelle à sa masse et à son élévation de température. La puissance moyenne mesure la quantité d’énergie transférée chaque seconde. Un watt correspond à un joule par seconde.

### Q4.2
> [!INDICATION]
> Repérer le changement de consigne à 5 h.

> [!INDICATION]
> La consigne intérieure détermine la droite du DT7. Quelle sonde permet d’en choisir l’abscisse ?

#### Solution

Après 5 h, la consigne intérieure passe à 20 °C. Sur le DT7, on part de 7 °C en abscisse et on monte jusqu’à la droite de consigne 20 °C. On lit entre 42 et 43 °C en ordonnée. **On retient 43 °C en arrondissant au degré supérieur.** La lecture à 42 °C est également admise.

Les 36 °C du schéma correspondent à l’eau de départ avant le changement de consigne. À température extérieure inchangée, il faut changer de droite.

### Q4.3
> [!INDICATION]
> Lire la contenance en eau dans le DT3 et convertir le volume en masse. Entre quelles températures l’eau circule-t-elle dans la chaudière ?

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

La capacité thermique de l’ensemble de l’eau vaut $90\times 4\,185$ J/°C, soit 376 650 J/°C. Un seul degré d’écart de lecture sur le DT7 explique donc la différence entre les deux valeurs de chaleur.

| Température de départ | Échauffement de l’eau | Chaleur fournie |
|---|---:|---:|
| 43 °C | 20 °C | 7 533 000 J |
| 42 °C | 19 °C | 7 156 350 J |

> [!PIEGE]
> La masse à chauffer est celle de l’eau contenue dans la chaudière. Les 515 kg du DT3 désignent la masse de l’appareil.

### Q4.4
> [!INDICATION]
> Le temps est donné en minutes tandis que la chaleur est en joules. Revenir à la définition du watt.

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

Pour la seconde lecture, on vérifie le calcul sans arrondi intermédiaire.

$$
\begin{aligned}
P_c&=\frac{7\,156\,350}{600}\ \mathrm{W}\\
P_c&\approx 11\,927\ \mathrm{W}
\end{aligned}
$$

Ces deux puissances sont comprises entre les 9 kW à charge partielle et les 32 kW à puissance nominale indiqués par le DT3.

## Détermination de la quantité optimale de granulés par cycle

Le moteur fonctionne par intermittence. Pour comprendre le dosage, déterminer d’abord la quantité transportée par tour, puis le nombre de tours par cycle, enfin le nombre de cycles sur les dix minutes.

### Q4.5
> [!INDICATION]
> Convertir séparément la masse et le volume. Quel facteur de conversion des longueurs faut-il élever au cube ?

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

Une vérification rapide est possible en centimètres cubes. La masse volumique vaut $0{,}60\ \mathrm{g/cm^3}$ et le volume par tour vaut 125 cm³. Leur produit donne aussi 75 g.

> [!PIEGE]
> Dans la masse volumique, le volume figure au dénominateur. En passant des m³ aux mm³, le facteur de conversion du volume intervient donc en division.

### Q4.6
> [!INDICATION]
> Lire la vitesse de sortie sur la fiche du motoréducteur. Exprimer le temps de fonctionnement comme une fraction de minute.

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
> [!INDICATION]
> Utiliser le débit moyen pendant toute la durée de chauffe. Pour passer aux cycles, associer la masse par tour de Q4.5 au nombre de tours de Q4.6.

> [!INDICATION]
> Chercher les deux nombres entiers de cycles qui encadrent la masse demandée. Lequel permet de la fournir entièrement ?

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

Cinq cycles à pleine charge ne fourniraient que 375 g. Les six cycles retenus représentent 120 s de marche réparties sur les 600 s de chauffe. Pour obtenir exactement la moyenne demandée sur cinq intervalles de dix minutes, on pourrait répartir 28 cycles, avec trois intervalles à six cycles et deux à cinq cycles.

> [!PIEGE]
> Le débit moyen sur dix minutes tient compte des arrêts de la vis. Pendant ses 20 secondes de marche, la vis pleine apporte 75 g, soit 3,75 g/s.

## Détermination du volume optimal d’air par cycle

**Rappel de cours.** Le coefficient d’excès d’air $\lambda$ compare la quantité d’air apportée à la quantité théoriquement nécessaire pour brûler le combustible. Le rapport massique $A/G$ indique combien de kilogrammes d’air accompagnent un kilogramme de granulés. La droite du DT9 relie ces deux grandeurs.

### Q4.8
> [!INDICATION]
> Lire l’ordonnée sur la droite du DT9 au point de référence.

> [!INDICATION]
> Relier les deux masses par leur rapport. Dans quelle unité faut-il exprimer la masse d’air pour en déduire son volume ?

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

> [!METHODE]
> Prévoir un ordre de grandeur avant la division. Un mètre cube d’air pèse environ 1,2 kg. Un peu moins de 0,6 kg d’air doit donc occuper un peu moins d’un demi-mètre cube.

### Q4.9
> [!INDICATION]
> Rechercher quel volume passerait en une heure si le débit du cycle se maintenait. Comparer le résultat à la limite donnée en fin de tableau du DT3.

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

> [!PIEGE]
> Répartir le volume d’un cycle sur les dix minutes de chauffe conduirait à sous-estimer le débit nécessaire pendant l’alimentation.

### Q4.10
> [!INDICATION]
> Projeter les bords de la zone idéale sur l’axe horizontal. Comparer la lecture aux deux tests du DR2 corrigé.

#### Solution

En projetant les bords de la bande grisée du DT9 sur l’axe de $\lambda$, on lit une zone idéale d’environ **1,3 à 1,5**.

Le document de correction 21-2D2IDITECME3C donne pour cette question et pour le DR2 des seuils de **1,2 et 1,4**, décalés d’environ 0,1 par rapport à la lecture du graphique.

### Q4.11
> [!INDICATION]
> D’après le DR2, que devient la vitesse du ventilateur quand la consigne augmente ? En déduire l’effet sur l’arrivée d’air frais.

> [!INDICATION]
> Pour chaque losange, partir de l’action déjà écrite à droite. Dans quelle situation cette action réduit-elle l’écart ?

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

La sonde mesure l’oxygène résiduel des fumées. Lorsque l’air est excédentaire, augmenter l’extraction aggraverait l’écart. La temporisation laisse le système réagir avant la mesure suivante.

Voici quatre essais indépendants avec les seuils du DR2 corrigé et une consigne initiale de 512.

| Valeur lue de $\lambda$ | Décision | Nouvelle consigne |
|---:|---|---:|
| 1,1 | Augmenter | 522 |
| 1,2 | Conserver | 512 |
| 1,4 | Conserver | 512 |
| 1,5 | Diminuer | 502 |

## Partie spécifique — Innovation technologique et éco-conception

## Partie A — Comment adapter le stockage des granulés ?

Ce premier choix porte sur un silo textile suspendu à un cadre. On commence avec un calcul de compression simple, puis on examine ce que la simulation révèle sur les déformations de l’ensemble.

**Rappel de cours.** La masse s’exprime en kilogrammes, le poids en newtons et la charge répartie le long d’une barre en newtons par mètre. La contrainte rapporte un effort à la surface de matière qui le transmet. Une contrainte de 1 N/mm² vaut 1 MPa.

### QA.1
> [!INDICATION]
> Convertir la réserve en mètres cubes. Chercher dans le DTS2 le silo adapté au côté du cadre et lire la hauteur de l’ensemble.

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

Le type 4.4 ne peut contenir que 4,4 m³. Le type 5.6 atteint la capacité requise mais mesure 2,23 m de côté. Le type 5.5 correspond au cadre de 2,20 m et offre une réserve de volume de 0,50 m³.

> [!PIEGE]
> Les 2 m mentionnés dans la description concernent la structure métallique seule. Pour vérifier le local, il faut tenir compte de la poche qui dépasse du cadre.

### QA.2
> [!INDICATION]
> Sur quelle longueur la poche transmet-elle le poids ?

> [!INDICATION]
> La somme des résultantes des charges sur les quatre barres doit équilibrer le poids des granulés.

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

> [!METHODE]
> Une charge linéique uniforme se représente par des flèches parallèles et de même longueur tout le long de chaque barre. Le produit de la charge linéique par la longueur chargée donne une force.

### QA.3
> [!INDICATION]
> Isoler un pied. Placer l’action du cadre à une extrémité et la réaction du sol à l’autre. Examiner l’effet de ces efforts sur la longueur du pied.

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

> [!PIEGE]
> On ne double pas l’effort dans le pied en ajoutant les valeurs absolues des forces à ses deux extrémités. Une coupe transversale du pied doit équilibrer les actions situées d’un seul côté de la coupe.

### QA.4
> [!INDICATION]
> Combien de parois traverse-t-on d’une face du pied à la face opposée ?

> [!INDICATION]
> Soustraire du carré extérieur la zone dépourvue de métal. Quelle unité de surface donne directement des MPa avec un effort en newtons ?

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

Le carré extérieur mesure 6 400 mm² et le vide 5 184 mm². Seuls 1 216 mm² d’acier transmettent l’effort. Utiliser toute la section extérieure aurait conduit à environ 1,15 MPa et aurait fortement sous-estimé la contrainte.

### QA.5
> [!INDICATION]
> Lorsque l’extrémité d’une traverse s’incline, l’angle entre le pied et cette traverse peut-il varier ? Faire un croquis du nœud déformé.

#### Solution

Sous le poids réparti, les traverses du cadre fléchissent. Leurs sections d’extrémité tendent à tourner. L’encastrement conserve l’angle entre une traverse et le pied et transmet un moment au pied. **Celui-ci fléchit donc en plus de se comprimer**, comme l’indique le DTS4.

Pour le croquis, dessiner l’angle droit entre la traverse et le pied. Incliner cet angle en gardant la base du pied au sol fait apparaître la courbure.

### QA.6
> [!INDICATION]
> Imaginer que le cadre supérieur se déplace latéralement. Qu’arrive-t-il alors à la longueur des deux diagonales d’une face ?

#### Solution

Une poussée horizontale en haut du modèle 1 peut décaler le cadre par rapport aux appuis, accentuer la flexion des pieds et aller jusqu’au repliement du portique et à son effondrement.

Dans le modèle 2, les **barres disposées en croix de Saint-André** triangulent les faces. Elles reprennent la poussée par des efforts axiaux, limitent le déplacement latéral du cadre et stabilisent la structure.

Lorsqu’une face tend à se déformer en parallélogramme, une diagonale tend à s’allonger et l’autre à se raccourcir. Les barres de contreventement s’opposent à ces variations de longueur. Elles soulagent ainsi les montants d’une partie des efforts de flexion.

### QA.7
> [!INDICATION]
> Quelle carte du DTS5 est graduée en MPa ? En relever la valeur la plus défavorable.

> [!INDICATION]
> Comparer ce maximum à la limite d’élasticité. Comment former un quotient supérieur à l’unité si le matériau reste élastique ?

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

Si l’on imposait un coefficient minimal $s_{\mathrm{requis}}$, la condition de résistance s’écrirait

$$
\sigma_{\max}\leq\frac{R_e}{s_{\mathrm{requis}}}
$$

Toutes les valeurs étant positives, il faudrait donc vérifier

$$
s_{\mathrm{requis}}\leq\frac{R_e}{\sigma_{\max}}
$$

Ici le rapport calculé mesure la marge disponible. Le sujet n’impose pas de coefficient minimal supplémentaire.

> [!PIEGE]
> La valeur 6,05 MPa concerne la compression moyenne d’un pied du modèle 1. Elle ne représente pas la contrainte équivalente maximale dans l’ensemble du modèle 2.

### QA.8
> [!INDICATION]
> Mettre côte à côte les échelles de déplacement des deux simulations et rappeler le résultat de la vérification de résistance.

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

Le rouge indique le maximum de chaque carte. L’écart entre les deux maxima se lit sur les échelles et vaut environ 2,04 mm.

## Partie B — Comment optimiser l’alimentation en granulés ?

Le second choix étudie une variante de l’entraînement. Un moteur unique actionne la vis de dosage (3), le sas (13) et la vis de sécurité (4). Le pignon moteur (20) tourne ici à 1,5 tr/min au maximum. Il faut donc distinguer le DTS6 du DT8 de la partie commune.

**Rappel de cours.** Le long d’une chaîne sans glissement, le même nombre de maillons défile par minute devant chaque roue. Le nombre de dents détermine la valeur de la vitesse de rotation. Le côté de la roue sur lequel passe la chaîne en détermine le sens.

### QB.1
> [!INDICATION]
> Suivre les granulés depuis la chute par gravité vers le sas. Vérifier de quel côté de l’arbre on observe la roue sur le DRS1.

#### Solution

Dans la vue côté chaîne du DRS1, **la roue (23) tourne dans le sens antihoraire**. Avec son pas à droite, la vis (3) reculerait vers la roue (23) si on la faisait tourner dans un écrou immobile. Dans le doseur, la vis est bloquée en translation et le conduit freine l’entraînement des granulés en rotation. Les filets poussent donc les granulés dans le sens opposé au recul de la vis, de la zone de chute sous le silo vers le sas rotatif.

Sur la roue supérieure du DRS1, la flèche part du haut vers la gauche puis descend le long du bord gauche.

### QB.2
> [!INDICATION]
> Partir du brin oblique de droite, tangent à la roue supérieure. Suivre un maillon autour de la boucle.

> [!INDICATION]
> Observer sur quel côté de la roue centrale passe la chaîne. Sa vitesse au contact doit être celle d’une dent.

#### Solution

Au point de contact, la direction de déplacement de la chaîne est tangente à la roue. Elle entraîne la roue (22) par le côté opposé à celui des deux roues de vis.

| Repère sur le DRS1 | Flèche à tracer, vue côté chaîne |
|---|---|
| Pignon moteur (20) | Antihoraire |
| Roue (21) de la vis de sécurité | Antihoraire |
| Roue (22) du sas | Horaire |
| Roue (23) de la vis de dosage | Antihoraire |

**Le brin incliné de droite monte du pignon (20) vers la roue (23)** en passant près du tendeur. La chaîne redescend par (22) puis (21). Le brin inférieur va de (21) vers (20), de gauche à droite.

Au bord droit de la roue (22), la chaîne descend. Une dent en contact doit donc descendre, ce qui impose le sens horaire.

### QB.3
> [!INDICATION]
> Dans le DTS7, examiner successivement le maintien du rapport de transmission, la température admissible et la durée de vie. Vérifier sur le DRS1 comment est satisfaite la contrainte de tension.

#### Solution

L’engrènement des maillons sur les dents assure la synchronisation des deux vis et du sas. D’après le DTS7, **la chaîne transmet des couples importants, supporte les températures élevées et a une longue durée de vie**. Les courroies présentées sont prévues pour des températures moyennes. La courroie plate peut aussi glisser. Le tendeur (25) assure la tension de la chaîne, dont l’inconvénient est le bruit.

> [!PIEGE]
> Une courroie dentée peut elle aussi assurer une transmission synchrone. La comparaison avec cette courroie doit s’appuyer sur les autres critères du DTS7, notamment la température.

### QB.4
> [!INDICATION]
> Associer chaque organe à une roue et relever les nombres de dents.

> [!INDICATION]
> Calculer combien de dents passent en une minute au niveau du moteur. Affecter ensuite les signes à partir du DRS1.

#### Solution

Le montage donne les correspondances suivantes.

| Organe | Roue entraînée | Nombre de dents |
|---|---|---:|
| Vis de dosage (3) | (23) | 28 |
| Sas (13) | (22) | 28 |
| Vis de sécurité (4) | (21) | 20 |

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

Le pignon moteur entraîne 19,5 pas de chaîne par minute. Avec moins de dents que les roues (22) et (23), la roue (21) tourne donc plus vite.

### QB.5
> [!INDICATION]
> Comment faire disparaître les tours de l’unité du DTS6 pour obtenir des mm³/min ?

> [!INDICATION]
> Vérifier à quoi se rapporte le volume du sas. Comparer la capacité de chaque organe à celle de son voisin en amont.

#### Solution

**Contrôle par les unités.** Un volume par tour multiplié par une fréquence de rotation a la dimension d’un débit.

$$
\frac{\mathrm{mm^3}}{\mathrm{tr}}\times\frac{\mathrm{tr}}{\mathrm{min}}=\frac{\mathrm{mm^3}}{\mathrm{min}}
$$

On garde les rapports de dents exacts de QB.4 et on utilise la valeur absolue des vitesses avec les volumes par tour du DTS6.

$$
Q_{i,\max}=V_{i,\mathrm{tour}}\lvert N_i\rvert
$$

| Organe dans l’ordre du transport | Volume en mm³/tr | Calcul du débit | Capacité en mm³/min |
|---|---:|---:|---:|
| Vis de dosage (3) | 125 000 | $125\,000\times 1{,}5\times 13/28$ | **87 054** |
| Sas (13) | 150 000 | $150\,000\times 1{,}5\times 13/28$ | **104 464** |
| Vis de sécurité (4) | 250 000 | $250\,000\times 0{,}975$ | **243 750** |

Les 150 000 mm³ par tour du sas comprennent déjà le volume de ses huit logements. **La capacité de transport augmente vers le foyer.** Le sas peut absorber tout ce que dose la première vis, puis la vis de sécurité peut évacuer tout ce que livre le sas. Cela limite les accumulations et les bourrages. En régime établi sans accumulation, le débit réel reste celui imposé par le dosage.

Avec 0,70 tr/min dès le départ, les deux premiers débits seraient de 87 500 et 105 000 mm³/min. Dans les deux calculs, le sas offre 20 % de capacité de plus que le doseur. Pour évacuer les granulés reçus de la vis pleine, il suffit donc au sas de remplir en moyenne ses logements aux cinq sixièmes.

> [!PIEGE]
> Diviser le volume par tour par la vitesse ferait augmenter le débit lorsque le mécanisme ralentit. La division par une durée est correcte uniquement si cette durée est celle d’un tour, exprimée ici en minutes par tour.

### QB.6
> [!INDICATION]
> Sur la coupe du DTS6, suivre un logement du rotor depuis l’entrée jusqu’à la sortie. Observer ce qui sépare deux logements successifs.

#### Solution

Les alvéoles du sas se remplissent côté vis de dosage, tournent puis se vident côté vis de sécurité. Les cloisons du rotor séparent les deux ouvertures. **Le sas interrompt le passage direct entre le foyer et le silo journalier** et limite ainsi le risque de propagation d’une flamme vers la réserve.

### QB.7
> [!INDICATION]
> Identifier la contrainte imposée par la fabrication et celle imposée par l’utilisation. Sur le DTS8, chercher une famille qui vérifie les deux simultanément.

#### Solution

L’hélice doit être soudée sur l’axe et l’extrémité de la vis peut atteindre 600 °C. D’après le DTS8, **un acier inoxydable soudable dont la température maximale d’utilisation dépasse 600 °C** satisfait ces deux exigences. Un superalliage à base de nickel situé dans la même zone de sélection conviendrait aussi.

Sur le diagramme, la plage de l’acier inoxydable se situe vers le niveau 5 d’aptitude au soudage et au-dessus de 600 °C en température de service.

### QB.8
> [!INDICATION]
> Associer à chaque risque un choix technique justifié dans les questions précédentes. Distinguer le blocage des granulés de la propagation d’une flamme.

#### Solution

**L’alimentation répond aux contraintes de dosage, de fiabilité et de sécurité étudiées.** La chaîne synchronise les trois organes et résiste à la chaleur. La première vis fixe la quantité délivrée. Les deux organes en aval disposent d’une capacité supérieure qui réduit le risque de bourrage. Le sas coupe le passage direct vers le stock et le matériau retenu pour la vis de sécurité supporte la température au voisinage du foyer.

## Partie C — Comment assurer l’alimentation en granulés de façon autonome ?

Cette partie est commune aux deux choix ITEC. On étudie le convoyeur qui va du silo saisonnier à la chaudière. Sur le DRS2, placer d’abord les extrémités de l’axe. Les droites de construction aideront ensuite à raccorder deux tronçons par un arc de cercle.

### QC.1
> [!INDICATION]
> Sur le DRS2, repérer la verticale de l’arrivée au-dessus de la chaudière et l’axe du silo. Les deux hauteurs ont le même niveau de référence.

#### Solution

Sur le DRS2, on cote les deux hauteurs à partir du niveau du sol.

| Cote | Position sur le dessin | Valeur |
|---|---|---:|
| $H$ | Du sol à l’arrivée A au-dessus de la chaudière | **2,20 m** |
| $h$ | Du sol au départ D sous l’axe du silo | **0,30 m** |
| $L$ | Distance horizontale entre la verticale de A et l’axe du silo passant par D | **4,00 m** |

La largeur de 2,20 m déjà portée au-dessus du silo est une cote distincte.

Pour préparer le calcul, choisir l’origine au sol sous A, l’axe horizontal vers le silo et l’axe vertical vers le haut. Les positions dans ce repère, en mètres, sont les suivantes.

| Point | Abscisse | Hauteur |
|---|---:|---:|
| A, arrivée | 0 | 2,20 |
| B, à la verticale de A et à hauteur de D | 0 | 0,30 |
| D, départ | 4,00 | 0,30 |

### QC.2
> [!INDICATION]
> Le DTS9 fixe une limite sans unité. Quelle grandeur de référence permet de passer d’une masse volumique en kg/m³ à une densité ?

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
> [!INDICATION]
> Tracer les deux directions rectilignes de l’axe, puis prolonger leurs supports jusqu’au point d’intersection théorique.

> [!INDICATION]
> Un rayon est perpendiculaire à la tangente au point de contact. Chercher un centre situé à la distance prescrite de chacune des deux droites.

#### Solution

Depuis D, tracer l’horizontale vers la chaudière. Elle coupe la verticale de A en B. Depuis A, tracer une demi-droite qui descend vers la droite à **45°** de l’horizontale. Elle rencontre l’horizontale de D en C.

Pour construire le raccord, tracer une parallèle à chaque droite à **0,80 m** de distance, du côté intérieur du coude. Leur intersection O est le centre du cercle. Les projections orthogonales de O sur la droite inclinée et sur l’horizontale donnent respectivement E et F.

**L’axe définitif suit le segment DF, l’arc de cercle FE, puis le segment EA.** Inscrire le rayon $R=0{,}80\ \mathrm{m}$ et l’angle au centre $\alpha=45^\circ$. Les deux raccordements sont tangents.

Pour contrôler le tracé, vérifier que le rayon OF est vertical et que le rayon OE est perpendiculaire au tronçon EA. Au point F, la tangente doit passer par D. Au point E, elle doit passer par A.

### QC.4
> [!INDICATION]
> Utiliser le triangle ABC pour calculer la longueur du tronçon incliné et sa projection horizontale.

> [!INDICATION]
> Commencer par le trajet passant par C. Pour affiner le calcul, quelles longueurs faut-il retirer avant d’ajouter l’arc ?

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

**Justification de la correction de longueur.** Les deux rayons du coude font un angle de 45°. L’axe de symétrie OC partage cet angle en deux. Le triangle OCF est rectangle en F, avec OF pour rayon. On obtient ainsi

$$
\begin{aligned}
CF&=R\tan(22{,}5^\circ)\\
CF&\approx 0{,}3314\ \mathrm{m}\\
CE&=CF
\end{aligned}
$$

L’arc occupe un huitième de cercle, d’où

$$
\begin{aligned}
\ell_{\mathrm{arc}}&=\frac{2\pi R}{8}\\
\ell_{\mathrm{arc}}&\approx 0{,}6283\ \mathrm{m}
\end{aligned}
$$

Le raccord remplace environ 66,27 cm de segments par 62,83 cm d’arc. Il raccourcit le trajet d’environ 3,44 cm. L’approximation par les deux segments convient donc pour estimer la longueur au décimètre.

## Partie D — Synthèse

La conclusion réunit les deux options pour la révision. Chaque choix technique est justifié par un résultat de l’étude.

### QD.1
> [!INDICATION]
> Suivre le trajet du combustible. Pour chaque fonction, citer un résultat qui valide le choix et en préciser l’intérêt pour l’habitant.

#### Solution

**Stockage.** Le silo de 5,5 m³ contient les 5 m³ prévus pour une saison dans l’étude ITEC. Il tient dans un local offrant 2,20 m sur 2,20 m au sol et plus de 2,50 m de hauteur libre. Le cadre contreventé limite les déplacements et reste dans le domaine élastique sous la charge étudiée.

**Alimentation du foyer.** La transmission par chaîne impose les rapports de vitesse. Les vis et le sas assurent un dosage régulier avec des capacités croissantes vers la combustion, ce qui réduit les risques de bourrage. Le sas compartimenté et l’acier inoxydable adapté à la chaleur contribuent à la sécurité.

**Transfert automatique.** Le convoyeur flexible MA40 accepte la densité des granulés étudiés. Le tracé d’environ 4,8 m respecte les cotes prévues pour le modèle, avec un rayon de 0,80 m et une inclinaison de 45°. Le DTS9 indique une capacité de 120 kg/h à cette inclinaison. Cette technologie déjà employée dans l’industrie réduit les manutentions. Le tube fermé limite la dispersion des poussières et le fonctionnement silencieux convient à une habitation.

**Les solutions permettent donc une alimentation autonome sur la saison étudiée**, sous réserve de disposer du local prévu et de remplir le silo en début de saison.

## Bilan

**Du bilan annuel au fonctionnement instantané.** La maison demande environ 10,3 MWh utiles par an, couverts par 2,47 t de granulés. Le matin, ce sont 90 kg d’eau qu’il faut réchauffer en dix minutes. La puissance de 12,6 kW calculée pour un départ à 43 °C concerne ce seul épisode. L’unité aide à distinguer la chaleur annuelle, la puissance de chauffe et la masse de combustible.

**Du stockage au foyer.** Pour le cas de charge ITEC de 3 t, le modèle 2 réduit le déplacement maximal à 1,76 mm et présente une marge d’environ 2,28 par rapport à la limite d’élasticité. L’entraînement par chaîne laisse au sas et à la vis de sécurité davantage de capacité que le doseur. Le convoyeur flexible franchit le dénivelé de 1,90 m sur un trajet d’environ 4,8 m.

**Trois vérifications à refaire sans la solution**

- En Q2.4, refaire le bilan sur une base de 100 unités et identifier les émissions qui restent inchangées. C’est le moyen de distinguer le gain sur les appareils du gain régional.
- En Q4.11, choisir une mesure de part et d’autre de la plage, puis une mesure exactement sur chaque seuil. Vérifier à chaque fois que le ventilateur réagit dans le sens attendu.
- En QB.5 et QC.4, retrouver d’abord le sens de variation. À volume par tour fixé, une vis plus rapide doit transporter davantage. Un raccord tangent doit raccourcir le trajet qui passe par le sommet des deux droites.

Les prérequis les plus utiles à revoir sont les pourcentages successifs, les conversions de volumes, le rendement, la compression simple, les transmissions par chaîne et la trigonométrie du triangle rectangle.
