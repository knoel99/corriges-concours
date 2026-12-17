# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - ITEC - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f2383b2d6a9c8e6d57c920f622d5b841d8b71870#diff-7a3167055efa58890d33ceae2db2a70ddfb4a5a60cec9dd6dab139f4bf47d478) |

## Présentation du sujet

El Hierro dispose d’un réseau électrique isolé. Une station de transfert d’énergie par pompage (STEP) remonte l’eau lorsque les éoliennes produisent un surplus. La centrale hydroélectrique turbine ensuite cette eau lorsque la production éolienne est insuffisante.

- **Partie commune, 14 points, durée indicative de 2 h 30.** Les parties 1 et 2 relient capacité des réservoirs, énergie stockée et puissance livrée. La partie 3 exploite les données de production et d’intensité carbone. La partie 4 traite la traction d’un véhicule puis l’énergie restituable au réseau par le V2G. La partie 5 mobilise le masque IPv4 et la lecture d’une mesure codée en binaire.
- **Partie spécifique ITEC, 6 points, durée indicative d’une heure.** La partie A utilise le schéma cinématique et la loi entrée-sortie d’un vérin. La partie B dimensionne l’entraînement de la nacelle par un bilan de puissance. La partie C modélise les charges du mât puis exploite une simulation statique.

L’épreuve de 3 h 30 comporte 30 questions. Les deux parties sont traitées sur des copies séparées et tous les documents réponses sont à rendre. La calculatrice est autorisée en mode examen actif ou sans mémoire. Commencer par les relevés et réserver du temps à la vérification des unités et des documents réponses.

## Partie 1 — Pourquoi la station hydro-éolienne s’inscrit-elle dans une démarche de développement durable ?

Le diagramme des exigences donne le besoin, le diagramme de blocs donne les caractéristiques prévues et le relevé cartographique renseigne les dimensions du bassin construit. **Rappel de cours.** Pour un bassin modélisé par une base rectangulaire à profondeur constante, l’aire de la base multipliée par la profondeur donne le volume.

### Q1.1

> [!INDICATION]
> Lire le texte des exigences 1.1 à 1.5. Pour chaque pilier, chercher une conséquence qui concerne l’environnement, les besoins de la population ou les coûts.

#### Solution

| Pilier | Exigence du DT1 et justification |
| --- | --- |
| Environnemental | **1.1**. La réduction des émissions de CO₂ limite l’impact climatique de la production électrique. |
| Sociétal | **1.2**. Les ressources en eau douce disponibles en altitude répondent aux besoins d’irrigation de l’agriculture locale. |
| Économique | **1.4**. La réduction de la dépendance au diesel diminue les coûts de transport du combustible vers l’île. |

### Q1.2

> [!INDICATION]
> Dans le DT2, ouvrir le bloc détaillé du réservoir haut. Comparer sa capacité au besoin chiffré de la branche « Autonomie en eau douce » du DT1.

#### Solution

Le DT2 indique un **volume prévu de 556 000 m³** pour le réservoir supérieur. Le DT1 estime les besoins annuels en eau douce de l’agriculture à **350 000 m³**. Le volume prévu dépasse ce besoin de **206 000 m³**.

### Q1.3

> [!INDICATION]
> Associer chacune des distances du DT3 à une dimension du rectangle. Utiliser la profondeur pour passer de l’aire au volume.

#### Solution

Les dimensions lues sur le DT3 sont de 264,19 m et 113,78 m. En assimilant le réservoir à un parallélépipède rectangle de profondeur $d$ de 12 m, son volume vaut

$$
V_{\mathrm{Sup}}=L\ell d
$$

$$
\boxed{V_{\mathrm{Sup}}\simeq 3{,}61\times10^5\,\mathrm{m^3}}
$$

**La capacité estimée dépasse les 350 000 m³ requis pour l’agriculture.**

L’écart est d’environ 10 700 m³ avec l’exigence. La conclusion porte sur la capacité de stockage obtenue avec la géométrie rectangulaire et la profondeur fixée par le sujet.

## Partie 2 — La centrale hydroélectrique de la station répond-t-elle aux appels de puissance électrique de l’île ?

Suivre les transformations de l’énergie de l’eau jusqu’au réseau, puis vérifier séparément la quantité d’énergie stockée et la puissance disponible. **Rappel de cours.** L’énergie potentielle de pesanteur varie avec la masse déplacée et le dénivelé. À puissance constante, l’énergie produite est le produit de la puissance par la durée.

### Q2.1

> [!INDICATION]
> Partir de la turbine, déjà placée sur le DR1. Suivre l’eau en amont puis l’énergie en aval. Repérer les organes sur ce trajet.

#### Solution

Le DR1 se complète dans le sens de circulation de l’énergie.

| Fonction | Constituant | Énergie transmise à l’étape suivante |
| --- | --- | --- |
| Stocker / Alimenter | **Réservoir supérieur** | **Potentielle** de pesanteur |
| Distribuer | **Conduite forcée** | **Hydraulique** |
| Convertir | Turbine | Mécanique de rotation |
| Convertir | **Alternateur** | **Électrique** |
| Transmettre | **Réseau électrique** | Électrique vers les usagers |

### Q2.2

> [!INDICATION]
> La hauteur de chute est une différence d’altitudes. Le volume turbinable dépend aussi du réservoir capable de recevoir l’eau à la fin du turbinage.

> [!INDICATION]
> Calculer la masse d’eau avec la masse volumique. Après le calcul en joules, partir de la conversion d’un wattheure et appliquer le préfixe méga.

#### Solution

Les altitudes des réservoirs du DT2 sont respectivement 714 m et 54 m.

$$
h=z_{\mathrm{haut}}-z_{\mathrm{bas}}
$$

$$
\boxed{h=660\,\mathrm m}
$$

Le volume turbinable est limité par les 150 000 m³ du réservoir inférieur, soit une masse d’eau de $1{,}50\times10^8\,\mathrm{kg}$. Avec $m=\rho V_{\mathrm{bas}}$, l’énergie potentielle disponible vaut

$$
W_{\mathrm{p,max}}=\rho V_{\mathrm{bas}}gh
$$

$$
W_{\mathrm{p,max}}=9{,}7119\times10^{11}\,\mathrm J
$$

Une énergie de $1\,\mathrm{MWh}$ représente $3{,}6\times10^9\,\mathrm J$. La conversion donne

$$
\boxed{W_{\mathrm{p,max}}\simeq 270\,\mathrm{MWh}}
$$

> [!METHODE]
> Un wattheure vaut 3 600 joules. Le préfixe méga ajoute un facteur un million pour passer du MWh au Wh.

### Q2.3

> [!INDICATION]
> Écrire le rendement comme le rapport de l’énergie utile de sortie sur l’énergie reçue. Identifier la forme d’énergie de chaque côté de la turbine et de l’alternateur.

#### Solution

L’énergie électrique restituée s’obtient en appliquant le rendement de 0,85 à l’énergie potentielle.

$$
W_{\mathrm{e,max}}=\eta W_{\mathrm{p,max}}
$$

$$
\boxed{W_{\mathrm{e,max}}\simeq229{,}3\,\mathrm{MWh}}
$$

Le sujet retient **230 MWh** pour la suite.

### Q2.4

> [!INDICATION]
> Ramener la consommation annuelle à une journée moyenne et exprimer les deux énergies dans la même unité. Leur quotient indique la durée d’alimentation en jours.

#### Solution

Avec une consommation annuelle de 42 000 MWh sur 365 jours, la consommation journalière moyenne est

$$
W_{\mathrm{jour}}=\frac{W_{\mathrm{an}}}{365}
$$

$$
\boxed{W_{\mathrm{jour}}\simeq115{,}1\,\mathrm{MWh}}
$$

Le quotient $230/115{,}1$ vaut environ 2,00. La réserve de turbinage représente **environ deux jours de consommation moyenne**.

### Q2.5

> [!INDICATION]
> Relever la multiplicité du bloc « Turbine » dans le DT2 et sa puissance unitaire. Comparer la puissance de l’ensemble à la pointe annoncée.

#### Solution

Le DT2 indique quatre turbines Pelton de 2,83 MW chacune.

$$
P_{\mathrm{STEP,max}}=4P_{\mathrm{turbine}}
$$

$$
\boxed{P_{\mathrm{STEP,max}}=11{,}32\,\mathrm{MW}}
$$

**Cette puissance maximale couvre l’appel de pointe de 7,5 MW**, tant que la réserve d’eau permet le turbinage.

> [!METHODE]
> Une pointe instantanée se vérifie en MW. Pour vérifier combien de temps elle peut être couverte, diviser la réserve en MWh par cette puissance.

## Partie 3 — La station hydro-éolienne permet-elle d’atteindre les objectifs fixés par les exploitants ?

Les deux objectifs du DT1 se contrôlent à partir du même bilan de production. Un taux renouvelable s’exprime comme la fraction d’énergie d’origine renouvelable. Un bilan d’émissions additionne les produits des énergies par leurs intensités carbone respectives.

### Q3.1

> [!INDICATION]
> Délimiter chaque année, puis repérer ses deux points extrêmes. Entre les mois nommés sur l’axe du temps, compter une graduation par mois.

#### Solution

Les extrema des deux années se lisent sur le DT4.

| Année | Production éolienne maximale | Production éolienne minimale |
| --- | --- | --- |
| 2023 | **Août** | **Octobre** |
| 2024 | **Août** | **Novembre** |

Les valeurs de 2024 sont confirmées par le DT5, qui donne 5 371 MWh en août et 367 MWh en novembre.

### Q3.2

> [!INDICATION]
> Dans le DT5, prendre les colonnes « Production électrique totale » et « Production éoliennes » pour les périodes demandées.

> [!INDICATION]
> Exprimer le rapport des énergies en pourcentage. Pour l’année entière, prendre les totaux annuels de chaque colonne.

#### Solution

Dans le bilan du DT5, l’éolien représente la production renouvelable. Sa part est le rapport

$$
f_{\mathrm{EnR}}=\frac{W_{\text{éolien}}}{W_{\mathrm{total}}}
$$

| Période du DR2 | Production totale (MWh) | Production éolienne (MWh) | Part renouvelable |
| --- | ---: | ---: | ---: |
| Juillet 2024 | 6 119 | 4 911 | **80,26 %** |
| Décembre 2024 | 4 560 | 1 921 | **42,13 %** |
| Année 2024 | 63 677 | 31 845 | **50,01 %** |

Le seuil de 80 % de l’exigence 1.3.1 est atteint en juillet. Décembre et le bilan annuel restent sous le seuil. **L’exigence d’atteindre 80 % tout au long de l’année n’est pas satisfaite.**

Pour contrôler la première ligne du tableau, écrire le quotient avec les deux énergies de juillet et l’exprimer en pourcentage.

$$
f_{\mathrm{EnR,juillet}}=\frac{4\,911}{6\,119}
$$

> [!METHODE]
> Un taux annuel s’obtient en rapportant les énergies cumulées. Les différentes parts mensuelles y contribuent avec un poids proportionnel à la production totale de leur mois.

### Q3.3

> [!INDICATION]
> Associer chaque colonne de production du DT5 à l’intensité carbone correspondante dans le DT6.

> [!INDICATION]
> Exprimer les productions et les intensités avec la même unité d’énergie. Convertir ensuite le résultat en tonnes équivalent CO₂.

#### Solution

Le DT6 donne **956 g éq. CO₂/kWh pour le diesel** et **13 g éq. CO₂/kWh pour l’éolien**, soit respectivement 0,956 et 0,013 t éq. CO₂ par MWh. Avec $I$ l’intensité carbone et $W$ la production annuelle de chaque filière, on obtient

$$
M_{\mathrm{2024}}=I_{\mathrm{diesel}}W_{\mathrm{diesel}}+I_{\text{éolien}}W_{\text{éolien}}
$$

$$
M_{\mathrm{2024}}=(0{,}956\times31\,832+0{,}013\times31\,845)\,\mathrm t
$$

$$
\boxed{M_{\mathrm{2024}}\simeq30\,845\,\mathrm t}
$$

Les contributions sont d’environ 30 431 tonnes pour le diesel et 414 tonnes pour l’éolien. Les deux termes ont la même unité et peuvent être additionnés.

### Q3.4

> [!INDICATION]
> Garder exactement la même quantité d’électricité produite. Appliquer l’intensité carbone du diesel à tout le bilan, puis comparer les émissions au scénario réel.

#### Solution

Pour une production identique de 63 677 MWh assurée intégralement au diesel, les émissions en tonnes équivalent CO₂ auraient été

$$
M_{\mathrm{tout\,diesel}}=I_{\mathrm{diesel}}W_{\mathrm{total}}
$$

$$
\boxed{M_{\mathrm{tout\,diesel}}\simeq60\,875\,\mathrm t}
$$

Le gain est la différence avec le bilan réel.

$$
\Delta M=M_{\mathrm{tout\,diesel}}-M_{\mathrm{2024}}
$$

$$
\boxed{\Delta M\simeq30\,030\,\mathrm t}
$$

**Le gain dépasse les 17 500 tonnes fixées par l’exigence 1.1.1.**

On peut contrôler le gain en considérant directement les 31 845 MWh éoliens. Chaque MWh éolien remplaçant un MWh diesel évite la différence des deux intensités carbone.

$$
\Delta M=(I_{\mathrm{diesel}}-I_{\text{éolien}})W_{\text{éolien}}
$$

## Partie 4 — La technologie V2G peut-elle répondre à l’accroissement de l’autonomie énergétique de l’île ?

La technologie véhicule-réseau, ou V2G, permet de restituer au réseau une partie de l’énergie stockée dans les batteries. Le calcul part d’un véhicule en montée à vitesse constante, tient compte du trajet aller-retour et change enfin d’échelle pour raisonner à l’échelle de l’île.

### Q4.1

> [!INDICATION]
> Une pente en pourcentage exprime le rapport entre le dénivelé et la distance horizontale. Utiliser la fonction réciproque de la tangente pour obtenir l’angle.

> [!INDICATION]
> Reprendre le bilan fourni et projeter le poids suivant la pente. Ajouter les résistances données dans le DT7 à la composante à vaincre.

#### Solution

L’inclinaison associée à une pente de 5 % se calcule par

$$
\alpha=\arctan\!\left(\frac{p}{100}\right)
$$

$$
\alpha\simeq2{,}86^\circ
$$

Le poids s’oppose à la montée avec une composante de valeur

$$
P_x=mg\sin\alpha
$$

$$
\boxed{P_x\simeq735\,\mathrm N}
$$

La vitesse est constante. La force motrice compense cette composante et les deux résistances du DT7.

$$
F_{\mathrm{motrice}}=P_x+F_{\mathrm{roulement}}+F_{\text{traînée}}
$$

$$
\boxed{F_{\mathrm{motrice}}\simeq968\,\mathrm N}
$$

Avec la convention du bilan fourni, la valeur de la composante selon la pente est positive parmi les efforts à vaincre. Les résistances à ajouter sont de 178 N pour le roulement et de 55,5 N pour la traînée.

> [!PIEGE]
> Les 5 % désignent un rapport de longueurs. L’angle correspondant s’obtient par l’arctangente. Vérifier le mode degrés de la calculatrice pour l’écrire en degrés.

### Q4.2

> [!INDICATION]
> Utiliser la force imposée au début de cette question et convertir la vitesse dans l’unité compatible avec les newtons.

> [!INDICATION]
> Pour une puissance utile connue, partir de la définition du rendement et isoler la puissance absorbée.

#### Solution

Avec les 1 000 N imposés pour cette question et $V=40/3{,}6\,\mathrm{m\,s^{-1}}$, la puissance mécanique nécessaire vaut

$$
P=F_{\mathrm{motrice}}V
$$

$$
\boxed{P\simeq11{,}1\,\mathrm{kW}}
$$

Le rendement global relie cette puissance utile à la puissance électrique fournie.

$$
P_{\mathrm e}=\frac{P}{\eta}
$$

$$
\boxed{P_{\mathrm e}\simeq13{,}9\,\mathrm{kW}}
$$

### Q4.3

> [!INDICATION]
> Exprimer la durée de l’aller en heures et utiliser la puissance moyenne mesurée. Écrire le coefficient multiplicateur correspondant à la réduction d’énergie du retour.

> [!INDICATION]
> Dans une batterie initialement pleine, déterminer d’abord la part de la capacité autorisée à la décharge, puis retirer ce qui sert aux deux trajets.

#### Solution

Pour l’aller, on utilise la puissance moyenne mesurée de 14 kW pendant $25/60$ h.

$$
W_{\mathrm{aller}}=P_{\mathrm{e,moy}}\Delta t
$$

$$
\boxed{W_{\mathrm{aller}}\simeq5{,}83\,\mathrm{kWh}}
$$

Le retour consomme 65 % de l’énergie de l’aller.

$$
W_{\mathrm{retour}}=0{,}65W_{\mathrm{aller}}
$$

$$
\boxed{W_{\mathrm{retour}}\simeq3{,}79\,\mathrm{kWh}}
$$

La part déchargeable de la batterie est de 80 %. Après déduction des deux trajets, l’énergie disponible pour le réseau est

$$
W_{\mathrm{rest}}=0{,}80W_{\mathrm{bat}}-W_{\mathrm{aller}}-W_{\mathrm{retour}}
$$

$$
\boxed{W_{\mathrm{rest}}\simeq23{,}2\,\mathrm{kWh}}
$$

Une profondeur de décharge maximale de 80 % impose de garder 8,2 kWh dans une batterie de 41 kWh. Les 32,8 kWh utilisables se partagent entre la conduite et le réseau.

### Q4.4

> [!INDICATION]
> Convertir les deux jours en heures et exprimer la puissance en kilowatts pour obtenir un besoin en kilowattheures.

> [!INDICATION]
> Calculer le nombre de véhicules à partir de l’énergie moyenne disponible par voiture. Vérifier que l’arrondi couvre entièrement le besoin.

#### Solution

Deux jours représentent 48 h. À la puissance moyenne de 5 200 kW, il faut

$$
W_{\mathrm{supp}}=P_{\mathrm{moy}}\Delta t
$$

$$
\boxed{W_{\mathrm{supp}}=249\,600\,\mathrm{kWh}}
$$

À raison de 23 kWh par voiture, le quotient $W_{\mathrm{supp}}/W_{\mathrm{voiture}}$ vaut environ 10 852,17. L’arrondi à l’entier supérieur donne **10 853 voitures**. Cela représente près d’une voiture mobilisable par habitant pour une population de 11 000 habitants. **Le stockage V2G pourrait fournir cette énergie à condition de mobiliser un parc de cette taille, ce qui rend l’objectif très difficile à atteindre.**

Avec 10 852 véhicules, la réserve atteindrait 249 596 kWh. Il faut donc une voiture de plus. Ce calcul établit le nombre requis sur le plan énergétique. La puissance injectable dépendrait aussi des véhicules raccordés et de leurs interfaces.

> [!METHODE]
> Pour un effectif minimal, valider l’arrondi avec le produit de l’effectif entier et de la contribution unitaire.

## Partie 5 — Comment le système d’information permet-il la supervision du parc éolien ?

Chaque interface associe une adresse IPv4 à un réseau identifié par son préfixe. Un préfixe indique combien de bits du masque valent 1 en partant de la gauche. La mesure de température demande ensuite de passer du codage de l’octet à une grandeur physique par la courbe du capteur.

### Q5.1

> [!INDICATION]
> Suivre dans le DT8 le trait correspondant au réseau exploitant jusqu’à l’éolienne. Repérer l’adresse écrite sous la forme de quatre octets décimaux.

#### Solution

L’interface de l’éolienne 5 reliée au réseau exploitant du DT8 porte l’adresse **`172.16.32.25`**, avec le préfixe `/20`.

Dans le DT8, l’autre interface appartient au réseau installateur. La suite hexadécimale sous chaque IPv4 est l’adresse MAC de l’interface.

### Q5.2

> [!INDICATION]
> Chercher le plus petit nombre de bits d’hôte dont les combinaisons permettent d’adresser le parc demandé, une fois les deux adresses réservées retirées.

> [!INDICATION]
> Conserver les bits du préfixe réseau et repérer les bits d’hôte dans l’adresse IPv4. Pour la diffusion, mettre tous les bits d’hôte à 1.

#### Solution

Le réseau doit pouvoir accueillir 2 500 machines. Avec 11 bits d’hôte, seules 2 046 adresses sont utilisables. Avec 12 bits, il y en a 4 094. Le plus petit bloc suffisant réserve donc 12 bits aux hôtes. Sur les 32 bits de l’adresse IPv4, il en reste 20 pour le réseau, ce qui correspond au préfixe `/20` du DT8. Le masque binaire est `11111111.11111111.11110000.00000000`. Les deux premiers octets valent 255, le troisième vaut 240 et le quatrième vaut 0. Le masque est **`255.255.240.0`**.

Le DT8 donne le réseau `172.16.32.0/20`. Les quatre bits d’hôte du troisième octet font varier cet octet de 32 à 47.

| Adresse demandée | IPv4 |
| --- | --- |
| Première machine | **`172.16.32.1`** |
| Dernière machine | **`172.16.47.254`** |
| Diffusion (broadcast) | **`172.16.47.255`** |

> [!METHODE]
> Déterminer les bornes du bloc avec tous les bits d’hôte à 0, puis tous à 1. Retenir les deux adresses immédiatement à l’intérieur de ces bornes pour les hôtes extrêmes.

### Q5.3

> [!INDICATION]
> Compter les combinaisons possibles des bits d’hôte situés après le préfixe réseau. Les deux combinaisons extrêmes ont déjà des fonctions particulières.

#### Solution

Parmi les adresses obtenues avec les 12 bits d’hôte, on écarte l’adresse du réseau et l’adresse de diffusion.

$$
N_{\text{hôtes}}=2^{12}-2
$$

$$
\boxed{N_{\text{hôtes}}=4\,094}
$$

**Le sous-réseau peut accueillir les 2 500 machines prévues par le DT1.**

### Q5.4

> [!INDICATION]
> Attribuer à chaque bit son poids en puissance de deux en partant des unités à droite.

> [!INDICATION]
> Reporter le nombre décimal obtenu en abscisse du DT9 et lire la température en ordonnée. Comparer ensuite au seuil de maintenance.

#### Solution

L’octet se convertit en additionnant les poids des bits à 1.

$$
(01100111)_2=2^6+2^5+2^2+2^1+2^0
$$

$$
\boxed{n=103}
$$

La droite du DT9 passe par l’origine et atteint 100 °C pour la valeur décimale 200. Sa pente est de 0,5 °C par unité.

$$
\boxed{T\simeq51{,}5\,^\circ\mathrm C}
$$

**La température est inférieure à 80 °C. Aucune alerte d’échauffement ne se déclenche à cet instant.**

En notant $n$ la valeur décimale, la relation de conversion lue sur la droite donne la température en degrés Celsius.

$$
T(n)=0{,}5n
$$

> [!METHODE]
> Lorsque la courbe d’étalonnage est une droite passant par l’origine, choisir un autre point de la droite sur la grille. Diviser son ordonnée par son abscisse pour obtenir le coefficient de conversion.

## Partie A — Comment dimensionner les vérins hydrauliques dédiés au réglage du pas des pales des éoliennes ?

Le réglage du pas transforme une translation du vérin en rotation de l’embase. On identifie les liaisons, puis on vérifie deux caractéristiques du vérin, la course à parcourir et le diamètre de piston nécessaire pour fournir l’effort.

### QA.1

> [!INDICATION]
> Observer le mouvement relatif de la tige et du corps dans le plan du DRS1. Identifier l’articulation en bout de tige sur le DTS2.

#### Solution

La tige se translate par rapport au corps suivant l’axe du vérin. Le modèle spatial usuel d’un guidage cylindrique libre en rotation axiale est le **pivot glissant** de même axe. Le DTS2 identifie une **rotule** en bout de tige.

| Cadre du DRS1 | Tracé des deux liaisons |
| --- | --- |
| À gauche, corps–tige | Relier au corps vert le rectangle du **pivot glissant**. Aligner son grand axe sur les deux segments rouges de la tige. |
| À droite, tige–embase | Centrer la **rotule** à la rencontre des prolongements de la tige rouge et du bras bleu. Relier le cercle au bras bleu et l’arc concentrique à l’œil de la tige rouge. |

Si l’on ne retient que les mouvements dans le plan du DRS1, le pivot glissant se réduit à une **glissière** suivant la tige et la rotule à un **pivot** d’axe perpendiculaire au dessin, comme en O et en B.

> [!METHODE]
> Pour choisir un symbole de liaison, nommer les deux pièces, identifier le mouvement relatif et orienter le symbole selon son axe ou son centre.

### QA.2

> [!INDICATION]
> Comparer les positions particulières A, B et C du DTS3. Les deux positions extrêmes fixent l’intervalle que l’embase doit parcourir.

#### Solution

Le DTS3 donne **$\alpha_1=2^\circ$** pour la position normale en charge partielle et **$\alpha_2=92^\circ$** pour la mise en drapeau. Le débattement vaut

$$
\Delta\alpha=\alpha_2-\alpha_1
$$

$$
\boxed{\Delta\alpha=90^\circ}
$$

La position B du DTS3 correspond au fonctionnement à vide entre ces deux extrêmes.

### QA.3

> [!INDICATION]
> Lire dans le DRS1 les trois dimensions du mécanisme et les exprimer dans une unité commune.

> [!INDICATION]
> Évaluer la loi entrée-sortie aux deux angles repérés dans le DTS3. Convertir les longueurs dans l’unité demandée sur le document réponse.

#### Solution

Sur le DRS1, on lit $a=1{,}2\,\mathrm m$, $b=0{,}30\,\mathrm m$ et $R=0{,}80\,\mathrm m$. La longueur du vérin est donnée par

$$
x(\alpha)=\sqrt{a^2+b^2+R^2+2aR\sin\alpha-2bR\cos\alpha}
$$

En évaluant cette loi à $2^\circ$ puis à $92^\circ$, on obtient les longueurs à reporter.

$$
\boxed{x_1\simeq1\,325{,}6\,\mathrm{mm}}
$$

$$
\boxed{x_2\simeq2\,026{,}2\,\mathrm{mm}}
$$

$$
c=x_2-x_1
$$

$$
\boxed{c\simeq700{,}6\,\mathrm{mm}}
$$

On peut retrouver la loi en remarquant que les composantes entre les deux extrémités du vérin sont $a+R\sin\alpha$ à l’horizontale et $b-R\cos\alpha$ à la verticale. Le théorème de Pythagore donne

$$
x(\alpha)^2=(a+R\sin\alpha)^2+(b-R\cos\alpha)^2
$$

> [!PIEGE]
> La course est un écart entre deux longueurs. Garder les valeurs calculées avant arrondi et convertir l’écart dans l’unité du DRS1.

### QA.4

> [!INDICATION]
> Sur la courbe de force du DTS4, lire le pic en tenant compte du facteur indiqué sur l’échelle verticale.

> [!INDICATION]
> Relier la pression à la force et à l’aire du piston. Identifier ensuite les deux grandeurs à comparer aux limites de la gamme du DTS2.

#### Solution

Le DTS4 indique une force maximale d’environ $8{,}0\times10^4\,\mathrm N$. Pour un effort exercé sur la pleine section du piston, la relation entre la force et la pression est

$$
F_{\mathrm{max}}=p\frac{\pi D^2}{4}
$$

$$
D=\sqrt{\frac{4F_{\mathrm{max}}}{\pi p}}
$$

Avec $p=20\,\mathrm{MPa}$, on obtient

$$
\boxed{D\simeq71{,}4\,\mathrm{mm}}
$$

**La gamme ISO 6022 du DTS2 convient pour ce dimensionnement**. Ses diamètres de piston vont de 40 à 220 mm et sa course maximale de 2 700 mm dépasse la course requise.

Pour calculer le diamètre directement en millimètres, utiliser $1\,\mathrm{MPa}=1\,\mathrm{N\,mm^{-2}}$. Une force exprimée en newtons divisée par une pression exprimée en newtons par millimètre carré donne une aire en millimètres carrés.

> [!METHODE]
> Pour un vérin différentiel, choisir la surface pressurisée. Sur la pleine section, l’aire est celle du piston. Côté tige, l’aire utile est celle du piston diminuée de celle de la tige.

## Partie B — Comment valider la solution électromécanique dédiée au positionnement de la nacelle ?

La nacelle pivote pour orienter le rotor face au vent. **Rappel de cours.** La puissance mécanique d’un arbre en rotation est le produit du couple par la vitesse angulaire. Le rendement de la transmission relie les puissances d’entrée et de sortie.

### QB.1

> [!INDICATION]
> Repérer la ligne NX860VAF dans le DTS6 et la colonne de couple qui correspond au régime demandé. Additionner les contributions des moteurs identiques.

#### Solution

Pour le NX860VAF, la colonne « Rotation lente » du DTS6 donne **$C_{\mathrm{serv}}=64\,\mathrm{N\,m}$**. Les couples des quatre servomoteurs s’ajoutent à l’entrée de la transmission.

$$
C_{\mathrm{4serv}}=4C_{\mathrm{serv}}
$$

$$
\boxed{C_{\mathrm{4serv}}=256\,\mathrm{N\,m}}
$$

### QB.2

> [!INDICATION]
> Comparer les deux couples avant transmission. À partir de la relation puissance-couple-vitesse, déterminer l’effet recherché en abaissant la vitesse de rotation.

#### Solution

Le couple cumulé de 256 N·m est très inférieur aux $2\times10^6\,\mathrm{N\,m}$ requis au démarrage de la nacelle. **Le réducteur diminue la vitesse angulaire et multiplie le couple disponible en sortie.**

Le pignon et la couronne du DTS5 font partie de la transmission par engrenages. Le couple requis correspond à la couronne solidaire de la nacelle, à l’extrémité de cette transmission.

### QB.3

> [!INDICATION]
> Exprimer le rapport de vitesse comme la vitesse de la nacelle divisée par celle des moteurs. Écrire le rendement comme un rapport de puissances.

> [!INDICATION]
> Remplacer chaque puissance par un produit couple-vitesse et utiliser le couple cumulé des quatre moteurs.

#### Solution

Avec le rendement de 0,98 et le rapport de vitesse $r=4/36\,000$, le bilan de puissance donne

$$
C_{\mathrm{nacelle}}=\eta\frac{C_{\mathrm{4serv}}}{r}
$$

$$
\boxed{C_{\mathrm{nacelle}}\simeq2{,}26\times10^6\,\mathrm{N\,m}}
$$

Ce couple est supérieur à celui exigé au démarrage. **Les quatre servomoteurs associés à cette transmission conviennent pour l’orientation à vitesse lente.**

Les deux relations du bilan qui permettent de retrouver la formule sont

$$
P_{\mathrm{nacelle}}=\eta P_{\mathrm{serv}}
$$

$$
\Omega_{\mathrm{nacelle}}=r\Omega_{\mathrm{serv}}
$$

En remplaçant les puissances par les produits des couples et des vitesses angulaires, la vitesse des servomoteurs se simplifie. Le résultat dépasse le couple requis d’environ $2{,}58\times10^5\,\mathrm{N\,m}$.

> [!PIEGE]
> Le couple cumulé intègre déjà les quatre moteurs. Appliquer ensuite le rendement et le rapport de vitesse fournis pour l’ensemble de la transmission.

## Partie C — Comment vérifier que le mât de l’éolienne résiste aux efforts mécaniques sur l’île d’El Hierro ?

Le mât est assimilé à une poutre encastrée à sa base. On identifie les actions extérieures, leur direction et leur point d’application, puis on relie ces actions aux sollicitations et aux résultats de la simulation.

### QC.1

> [!INDICATION]
> Déterminer l’aire balayée à partir du rayon de pale. Dans le calcul de l’effort aérodynamique, utiliser la vitesse relative définie avec la formule.

> [!INDICATION]
> Repérer sur le DRS2 le point d’application de l’effort sur les pales, le centre de gravité et la surface soumise au vent. Identifier le sens de chaque action.

#### Solution

L’aire balayée par les pales est celle d’un disque de rayon 35 m.

$$
A=\pi R_{\mathrm p}^2
$$

$$
A\simeq3\,848\,\mathrm{m^2}
$$

Avec la vitesse relative $V_{\mathrm r}$ de 66,8 m/s, l’effort aérodynamique vaut

$$
F_{\mathrm{pales}}=\frac{1}{2}\rho_{\mathrm{air}}AV_{\mathrm r}^{2}C
$$

$$
\boxed{F_{\mathrm{pales}}\simeq16{,}8\,\mathrm{MN}}
$$

L’ensemble nacelle et rotor a une masse de 190 000 kg.

$$
P_{\mathrm{n+r}}=M_{\mathrm{n+r}}g
$$

$$
\boxed{P_{\mathrm{n+r}}\simeq1{,}86\,\mathrm{MN}}
$$

| Emplacement sur le DRS2 | Action à tracer |
| --- | --- |
| Point A | Flèche horizontale vers la droite, dans le sens du vent, pour $F_{\mathrm{pales}}$. |
| Point G | Flèche verticale vers le bas pour $P_{\mathrm{n+r}}$. |
| Le long du mât | Flèches horizontales vers la droite pour la pression répartie du vent, de résultante $F_{\text{mât}}$ égale à 250 kN. |

### QC.2

> [!INDICATION]
> Imaginer une coupe horizontale du mât. Examiner l’effet des forces parallèles à l’axe du mât et l’effet des forces transversales sur cette section.

#### Solution

Le poids transmis en tête soumet le mât à une **compression axiale**. Les actions transversales du vent, appliquées sur les pales et réparties sur le mât, engendrent **une flexion et un effort tranchant**. Le mât est donc soumis à une flexion combinée à la compression.

Une coupe du mât fait apparaître un effort normal de compression dû au poids. La somme des forces latérales au-dessus de la coupe donne l’effort tranchant. Leurs bras de levier par rapport à la coupe engendrent un moment fléchissant.

### QC.3

> [!INDICATION]
> Lire le haut des deux échelles de couleur. Vérifier les unités de la contrainte de von Mises et du déplacement résultant.

> [!INDICATION]
> Calculer la contrainte admissible à partir de la limite élastique et du coefficient de sécurité, puis comparer en utilisant la même unité.

#### Solution

Les légendes du DTS7 donnent la contrainte maximale de von Mises, le déplacement maximal et la limite élastique du matériau.

$$
\boxed{\sigma_{\mathrm{max}}=9{,}732\,\mathrm{MPa}}
$$

$$
\boxed{u_{\mathrm{max}}=16{,}98\,\mathrm{mm}}
$$

Avec la limite élastique $R_{\mathrm e}$ de 620,4 MPa et le coefficient de sécurité $s$ de 2,5, la contrainte admissible est

$$
\sigma_{\mathrm{adm}}=\frac{R_{\mathrm e}}{s}
$$

$$
\sigma_{\mathrm{adm}}=248{,}16\,\mathrm{MPa}
$$

**La contrainte maximale reste inférieure à la contrainte admissible. Le mât satisfait le critère de résistance pour le cas simulé.**

La contrainte de 9,732 MPa provient de la lecture de 9,732 millions de pascals. Le déplacement résultant se lit déjà en millimètres sur la seconde échelle. Le maximum se situe en tête, la partie la plus éloignée de l’encastrement.

> [!METHODE]
> L’échelle de déformation du dessin agrandit la flèche pour la rendre visible. Lire la valeur physique du déplacement sur la légende URES. Pour le critère de résistance, diviser la limite élastique par le coefficient de sécurité.

## Bilan

Pour reprendre la partie commune, refaire le calcul de l’énergie de la STEP en justifiant le volume utilisé et la conversion en MWh. Comparer ensuite Q2.4 et Q4.4 pour reconnaître les deux sens d’un calcul d’autonomie. La production mesurée du DT5 sert de base commune aux pourcentages et au bilan carbone. Sur un autre réseau IPv4, le même raisonnement sur les bits d’hôte permet de retrouver les bornes et le nombre d’adresses attribuables.

En ITEC, chaque validation repose sur la comparaison de deux grandeurs de même nature. Le vérin fournit une course et un effort, la transmission fournit un couple à la vitesse voulue, le mât subit une contrainte comparée à celle qu’admet le matériau avec la marge de sécurité. Pour s’entraîner, refaire les tracés de QA.1 et QC.1 sur le document réponse, puis expliquer comment un mouvement ou une action mécanique se lit sur le schéma avant de reprendre les calculs.
