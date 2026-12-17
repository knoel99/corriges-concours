# Bac technologique STI2D — 2I2D ITEC, Mayotte 2022 — Centrale photovoltaïque de Porette de Nérone · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9abd7d240991a5c047e7d4b30b3eeaea5ee0f10a#diff-c123b5076618d7a2bac56ddcc0a2c3188dcf061ef5f9c46dccf926e9c4c50a76) |

## Présentation du sujet

La centrale de Porette de Nérone, en Corse, sert de fil conducteur à cette épreuve de quatre heures. La partie commune vaut 12 points et sa durée indicative est de 2 h 30. Elle associe bilan énergétique et économique (partie 1), ombrage des rangées (partie 2), implantation au sol (partie 3) et raccordement électrique (partie 6). Le candidat traite **une seule** des deux options, l’ancrage sous le vent (partie 4) ou la mesure du vent et le réseau local (partie 5). Ce corrigé traite les deux.

Les 8 points de la partie spécifique ITEC se répartissent entre la chaîne de puissance du tracker (A), le contrôle du poteau sous charge (B) et le choix du matériau (C). Compter 1 h 30 pour cette partie. Tous les documents réponses sont à joindre à la copie, comme le précise la page de garde.

Les premiers dénombrements et les lectures directes de caractéristiques donnent des points d’appui. Prévoir du temps pour les tracés des DR2 à DR4 et pour les deux vérifications distinctes de la motorisation. Les valeurs de couple et de puissance imposées par l’énoncé permettent de continuer la partie A après une difficulté dans les lectures du DTS1. Pour s’entraîner, chercher chaque question avec son document, ouvrir une indication en cas de blocage et reprendre le raisonnement avant de consulter la solution.

## Partie 1 — Pourquoi implanter la centrale à Porette de Nérone ?

La puissance s’exprime en W et l’énergie en W·h. Pour une puissance constante, l’énergie est le produit de la puissance par la durée. Ici la production annuelle est déjà une énergie. Il suffit de mettre les grandeurs dans des unités compatibles avant une comparaison ou un calcul de recette.

### Q1.1

> [!INDICATION]
> Les cartes et le texte du DT1 donnent des indices sur le rayonnement, le relief et le raccordement. Prélever un critère pour chacun.

#### Solution

Trois critères du DT1 favorisent l’implantation.

- **Un ensoleillement élevé** dans le climat méditerranéen de la Corse. La carte situe l’île dans la classe de production de 1 200 à 1 400 kWh par kWc et par an.
- **Un terrain de plaine peu pentu**, le critère de sélection étant une pente inférieure à 6°.
- **Un poste source à moins de 5 km**, ce qui réduit la longueur du raccordement électrique.

Le terrain a aussi un intérêt d’usage dans le dossier. Les espaces libres entre et sous les panneaux restent accessibles au pâturage, ce qui limite la concurrence avec cette activité.

### Q1.2

> [!INDICATION]
> Chercher combien de fois l’énergie représentée par une tep est contenue dans la production annuelle, avec les deux énergies en MWh.

#### Solution

La tonne équivalent pétrole (tep) est une unité d’énergie. Elle permet de comparer la production de la centrale à l’énergie qu’aurait fournie une quantité de pétrole et de mettre sur la même base des productions de sources différentes. Si $e_{\mathrm{tep}}$ vaut 11,63 MWh par tep, le nombre annuel de tep est donné par

$$N_{\mathrm{tep}}=\frac{E_{\mathrm{ann}}}{e_{\mathrm{tep}}}$$

Pour une production d’environ 5 700 MWh par an, on obtient

$$\boxed{N_{\mathrm{tep}}\approx 490\ \mathrm{tep/an}}$$

> [!METHODE]
> Les MWh se simplifient en divisant des MWh par an par des MWh par tep. Le résultat porte ainsi sur une quantité de tep par an.

### Q1.3

> [!INDICATION]
> Choisir la productivité de la génération indiquée et regarder comment faire disparaître les hectares dans le calcul.

#### Solution

On multiplie la productivité maximale $p_2$ des biocarburants de deuxième génération par la surface $S$ du terrain.

$$E_2=S\,p_2$$

$$E_2=7{,}8\times 7{,}5\ \mathrm{tep/an}$$

$$\boxed{E_2=58{,}5\ \mathrm{tep/an}\ \text{au maximum}}$$

La productivité de 7,5 tep par hectare et par an est une borne haute. L’énergie obtenue est donc celle d’un scénario où toute la surface est cultivée à cette productivité.

### Q1.4

> [!INDICATION]
> Mettre l’énergie produite dans la même unité que la consommation d’un habitant. Former ensuite le quotient qui a pour unité l’habitant.

#### Solution

Le nombre d’habitants équivalents est le rapport de l’énergie produite à la consommation annuelle moyenne $e_{\mathrm{hab}}$ d’un habitant. La production de 5 700 MWh correspond à 5 700 000 kWh par an.

$$N_{\mathrm{hab}}=\frac{E_{\mathrm{ann}}}{e_{\mathrm{hab}}}$$

$$N_{\mathrm{hab}}\approx\frac{5\,700\,000}{2\,300}$$

**La centrale couvre l’équivalent de la consommation annuelle d’environ 2 480 habitants**, soit environ 520 de plus que les 1 957 habitants d’Aléria.

Avec la moyenne plus précise de 5 680 MWh par an fournie ensuite pour l’étude économique, on obtiendrait environ 2 470 habitants équivalents. La comparaison porte dans les deux cas sur l’énergie cumulée sur une année.

### Q1.5

> [!INDICATION]
> Distinguer dans le DR1 les dépenses au moment de la construction et les flux qui reviennent chaque année.

> [!INDICATION]
> Appliquer le tarif de rachat à la production exprimée dans l’unité de facturation. Reporter les charges récurrentes sur la durée de l’accord.

#### Solution

Le prix de rachat $p$ s’applique à l’énergie moyenne annuelle de 5 680 000 kWh.

$$R_{\mathrm{an}}=p\,E_{\mathrm{ann}}$$

$$R_{\mathrm{an}}=0{,}15\times 5\,680\,000\ \text{euros}$$

Chaque dépense récurrente et chaque recette annuelle est multipliée par vingt pour remplir les colonnes correspondantes du DR1.

| Poste du DR1 | Investissement | Dépenses annuelles | Dépenses sur 20 ans | Recettes annuelles | Recettes sur 20 ans |
| --- | ---: | ---: | ---: | ---: | ---: |
| Construction de la centrale | 11 800 000 € | — | — | — | — |
| Compensation financière | 110 000 € | — | — | — | — |
| Enfouissement de la ligne | 390 000 € | — | — | — | — |
| Taxe locale | — | 106 500 € | 2 130 000 € | — | — |
| Maintenance | — | 83 500 € | 1 670 000 € | — | — |
| Rachat EDF | — | — | — | 852 000 € | 17 040 000 € |
| **Total** | **12 300 000 €** | **190 000 €** | **3 800 000 €** | **852 000 €** | **17 040 000 €** |

> [!PIEGE]
> Le tarif est en euros par kWh. Il faut convertir la production en kWh avant la multiplication. L’enfouissement et la compensation se reportent une seule fois dans l’investissement.

### Q1.6

> [!INDICATION]
> Faire un solde sur la durée totale de l’accord. Pour estimer le délai d’amortissement, demander combien d’années de solde d’exploitation sont nécessaires pour couvrir le coût initial.

#### Solution

Le gain est la différence entre les recettes et l’ensemble des coûts sur vingt ans.

$$G_{20}=R_{20}-D_{20}-I_0$$

$$G_{20}=(17\,040\,000-3\,800\,000-12\,300\,000)\ \text{euros}$$

$$\boxed{G_{20}=940\,000\ \text{euros}}$$

Au rythme annuel moyen de l’étude, le délai de remboursement de l’investissement est

$$t_{\mathrm{amort}}=\frac{I_0}{R_{\mathrm{an}}-D_{\mathrm{an}}}$$

$$t_{\mathrm{amort}}\approx 18{,}6\ \mathrm{ans}$$

**L’investissement est amorti avant la fin des vingt ans de rachat garanti.**

Le flux net annuel vaut 662 000 €. On peut construire le bilan à l’année $n$ en cumulant $n$ fois ce flux et en retirant le coût initial. Le calcul utilise les valeurs moyennes et le tarif constant retenus par l’énoncé.

## Partie 2 — Comment optimiser la position des panneaux photovoltaïques ?

Le tracker règle l’angle du panneau pour recevoir le rayonnement aussi directement que possible. En coupe, la zone d’ombre se construit avec les rayons limites passant par les bords du panneau situé du côté du Soleil. Le backtracking réduit l’inclinaison lorsque le suivi usuel ferait ombrage à la rangée voisine.

### Q2.1

> [!INDICATION]
> Repérer le point de la trajectoire du Soleil qui correspond à l’heure demandée. La droite du rayon doit passer par ce repère et par A.

#### Solution

Sur le DR2, **relier le repère 9 h au point A**, situé au bord haut du panneau 1. Prolonger la droite au-delà de A vers le panneau 2, dans le sens est-ouest de propagation de la lumière.

### Q2.2

> [!INDICATION]
> Repérer où le rayon limite coupe le panneau 2. Du côté du Soleil, imaginer de quel bord du panneau 2 on voit le Soleil sans traverser le panneau 1.

> [!INDICATION]
> Mesurer sur le document deux longueurs suivant l’inclinaison du panneau. Leur rapport donne le rapport des aires si la coupe est la même sur toute la largeur.

#### Solution

Le rayon issu du repère 9 h et passant par A coupe le panneau 2 en un point $I$. Le rayon passant par le bord bas du panneau 1 passe sous le panneau 2. **La zone à hachurer sur le panneau 2 s’étend de $I$ à son bord bas**, et le segment de son bord haut à $I$ reste éclairé.

La largeur des rangées étant constante, le rapport des surfaces est celui des longueurs mesurées le long du panneau.

$$\frac{S_{\mathrm{ecl}}}{S_{\mathrm{tot}}}=\frac{\ell_{\mathrm{ecl}}}{\ell_{\mathrm{tot}}}$$

Le tracé laisse **environ 38 % de la surface éclairée et 62 % dans l’ombre**. L’ombrage réduit la production des modules touchés.

> [!METHODE]
> La lecture est géométrique et sa précision dépend de l’épaisseur du trait. La fraction de surface éclairée et la puissance électrique produite sont deux grandeurs différentes. Le comportement électrique dépend du câblage des modules et des cellules touchées par l’ombre.

### Q2.3

> [!INDICATION]
> Faire monter le Soleil sur sa trajectoire en suivant la limite de l’ombre. Quelle extrémité du panneau 2 sort en dernier de cette ombre ?

#### Solution

Tracer la droite passant par A et par le bord bas du panneau 2. Quand le Soleil est dans ce prolongement, le rayon limite rase le bord bas et toute la surface du panneau 2 est éclairée. La droite coupe la trajectoire apparente du Soleil **au voisinage du repère 10 h**.

Cette construction est l’inverse de celle de Q2.1. Les deux points de la droite sont maintenant sur les panneaux. Leur alignement permet de lire l’heure visée sur la trajectoire.

### Q2.4

> [!INDICATION]
> Quand l’inclinaison varie, le bord haut du panneau 1 et le bord bas du panneau 2 changent tous les deux de position. Utiliser les deux silhouettes du même angle.

> [!INDICATION]
> Pour chaque essai, le rayon issu de 9 h et passant par le bord haut de la première silhouette doit passer juste au bord bas de la seconde ou en dessous.

#### Solution

Pour chaque inclinaison essayée sur le DR3, relier le repère 9 h au bord haut du panneau 1 dans cette position et prolonger le rayon vers le panneau 2 réglé au même angle. À **environ $-20^\circ$**, le rayon rase le bord bas du panneau 2 à la précision du dessin. C’est l’inclinaison limite lue parmi les positions repérées. La position à $-10^\circ$ laisse aussi le panneau éclairé, avec davantage de marge.

Un essai avec une inclinaison plus forte, par exemple $-30^\circ$, laisse encore une intersection du rayon avec la surface du panneau 2. Le réglage limite est le plus incliné des réglages repérés qui supprime pratiquement l’ombre au trait près.

### Q2.5

> [!INDICATION]
> Prendre pour séparation l’heure à laquelle la position de suivi cesse de projeter une ombre sur la rangée voisine. Identifier la phase qui exige de limiter volontairement l’inclinaison.

#### Solution

Sur le créneau matinal représenté, le **backtracking** réduit l’inclinaison pour supprimer l’ombre portée **de 9 h à environ 10 h**. À cette heure, l’ombre disparaît même à $-45^\circ$ (Q2.3). Le **tracking** peut donc reprendre **vers 10 h** pour le reste de la matinée et se poursuivre jusqu’au dernier repère du DR3, **14 h**. Le système oriente les panneaux aussi perpendiculairement que possible aux rayons, dans la limite de $\pm45^\circ$.

Sur le schéma, 9 h est la première heure matinale repérée. Avant la disparition de l’ombre, un angle plus proche de l’horizontale libère la rangée voisine. Le suivi reprend ensuite en cherchant à orienter au mieux les panneaux face au rayonnement.

## Partie 3 — Comment répartir les panneaux photovoltaïques sur le terrain ?

Le rapport des surfaces donne d’abord une capacité théorique. Le plan impose ensuite des rectangles d’orientation fixe et des dégagements. L’implantation se vérifie par bande, sur la longueur disponible pour un bloc entier de 50 m de large.

### Q3.1

> [!INDICATION]
> Compter d’abord les panneaux d’une ligne, puis le nombre de lignes identiques dans un bloc.

#### Solution

Le nombre de panneaux par bloc est le produit du nombre de lignes et du nombre de panneaux par ligne.

$$n_{\mathrm{p/bloc}}=n_{\mathrm{lignes}}\,n_{\mathrm{p/ligne}}$$

$$\boxed{n_{\mathrm{p/bloc}}=117}$$

Chaque bloc comporte neuf lignes de treize panneaux.

### Q3.2

> [!INDICATION]
> Utiliser les deux dimensions de l’emprise au sol. Comparer ensuite cette aire à celle du terrain disponible.

#### Solution

La surface d’un bloc est donnée par

$$S_{\mathrm{bloc}}=L_{\mathrm{bloc}}\,l_{\mathrm{bloc}}$$

Avec 50 m et 15 m pour dimensions, on obtient

$$\boxed{S_{\mathrm{bloc}}=750\ \mathrm{m^2}}$$

Le quotient des surfaces donne le nombre théorique de blocs.

$$n_{\mathrm{th}}=\frac{S_{\mathrm{terrain}}}{S_{\mathrm{bloc}}}$$

$$n_{\mathrm{th}}=\frac{78\,000}{750}$$

**La limite théorique est de 104 blocs.**

> [!METHODE]
> Le rapport des aires est une borne de capacité. L’étape du plan est nécessaire pour vérifier les contraintes de forme et de circulation.

### Q3.3

> [!INDICATION]
> Utiliser les cotes et la circulation périphérique pour délimiter la partie implantable de chaque bande. Sur un bord oblique, considérer l’extrémité où la bande offre le moins de longueur.

> [!INDICATION]
> Lire sur le bloc 001 la dimension dans le sens du décompte et compter les rectangles qui entrent en entier.

#### Solution

Sur le DR4, la bande 1 offre une longueur utile de 510 m après retrait des deux passages latéraux de 10 m de la longueur cotée de 530 m. Le bord oblique retranche ensuite 55 m par bande, en prenant la limite la plus contraignante sur ses 50 m de largeur. La bande 4 perd en plus 180 m du côté droit d’après la cote du plan.

Les blocs sont orientés comme le bloc 001. Leur dimension le long de chaque bande est de 15 m. On place dans chaque bande la partie entière de la longueur utile divisée par 15 m.

| Bande | Longueur utile | Blocs entiers |
| --- | ---: | ---: |
| 1 | 510 m | 34 |
| 2 | 455 m | 30 |
| 3 | 400 m | 26 |
| 4 | 165 m | 11 |
| **Total** | | **101** |

Dans la bande 2, 30 blocs occupent 450 m et laissent 5 m. Dans la bande 3, 26 blocs en occupent 390 et laissent 10 m. Les restes sont attachés à leurs bandes respectives. Pour reproduire le placement, aligner les blocs le long du côté droit de chaque bande utile, à partir du côté du bloc 001 dans la bande 1.

### Q3.4

> [!INDICATION]
> Reprendre le nombre de blocs effectivement implantés et le contenu d’un bloc. Lire la multiplicité associée au bloc « Module solaire » sur le DT2.

#### Solution

Le nombre total de panneaux est le produit du nombre de blocs implantés et du nombre de panneaux par bloc.

$$n_{\mathrm{p,tot}}=n_{\mathrm{blocs}}\,n_{\mathrm{p/bloc}}$$

$$\boxed{n_{\mathrm{p,tot}}=11\,817}$$

On retrouve ainsi, avec 101 blocs de 117 panneaux, **les 11 817 modules du DT2**.

Le résultat est cohérent avec l’ordre de grandeur de la puissance totale du DT2. À raison de 320 W par module, il correspond à une puissance nominale installée d’environ 3,78 MW.

## Partie 4 — Comment assurer l’ancrage des portiques en cas de vent extrême ?

Dans cette option, une force oblique se décompose en actions verticale et horizontale. Une intensité est positive. Une projection et un moment algébriques portent un signe qui dépend du repère et du sens retenu pour la rotation.

### Q4.1

> [!INDICATION]
> Suivre les actions sur les panneaux d’un seul portique. Elles ont la même orientation et sont toutes reprises par ce support.

#### Solution

Les treize actions aérodynamiques de même direction et de même sens s’additionnent.

$$F_p=n_{\mathrm{p/ligne}}F_a$$

$$\boxed{F_p=13\ \mathrm{kN}}$$

### Q4.2

> [!INDICATION]
> Déterminer d’abord ce qui arrive au poteau central. Dans le triangle des composantes, repérer le côté adjacent à l’angle donné avec l’horizontale.

#### Solution

Le poteau intermédiaire reprend la moitié de la charge du portique.

$$F_{\mathrm{am}}=\frac{F_p}{2}$$

$$\boxed{F_{\mathrm{am}}=6{,}5\ \mathrm{kN}}$$

Avec l’inclinaison de 45°, les intensités des composantes sont

$$F_t=F_{\mathrm{am}}\cos 45^\circ$$

$$F_v=F_{\mathrm{am}}\sin 45^\circ$$

**Les deux intensités valent environ 4,60 kN.** Sur le schéma, $\vec F_t$ est dirigée suivant $+\vec x$ et $\vec F_v$ suivant $-\vec y$.

> [!METHODE]
> La longueur de chaque côté du triangle donne une intensité. Pour écrire les composantes algébriques sur le repère, lire ensuite le sens des flèches horizontale et verticale.

### Q4.3

> [!INDICATION]
> Suivre la flèche verticale sur le schéma, puis inverser le sens de l’action aérodynamique lorsque le vent attaque l’autre face.

#### Solution

Pour un vent de face, la composante verticale est dirigée **vers le bas** et comprime le poteau. Pour un vent arrière, le sens de la résultante aérodynamique s’inverse. La composante verticale est alors dirigée **vers le haut**, ce qui sollicite le poteau et son ancrage à l’arrachement.

### Q4.4

> [!INDICATION]
> Pour une force horizontale, repérer la distance perpendiculaire entre le pied et la droite d’action. Déterminer dans quel sens le poteau tendrait à tourner autour de E.

#### Solution

La droite d’action de $\vec F_t$ est horizontale et passe par O. Sa distance à E, le bras de levier, vaut donc $OE=1{,}5\ \mathrm{m}$. En poussant le sommet du poteau vers la droite, la force tend à le faire tourner autour de E dans le sens horaire, compté négativement.

$$M_{E,z}=-OE\,F_t$$

$$\boxed{M_{E,z}\approx-6{,}9\ \mathrm{kN\cdot m}}$$

Le moment a une intensité de **6,9 kN·m**. Le sol doit exercer un moment opposé sur la partie enterrée.

> [!PIEGE]
> Le bras de levier est la hauteur de O au-dessus de E. La projection du moment peut être négative alors que son intensité est positive.

### Q4.5

> [!INDICATION]
> Reprendre les effets établis aux questions précédentes, puis identifier ceux que les réactions du sol doivent équilibrer.

#### Solution

**L’enfoncement de 1,5 m** permet au sol de reprendre l’effort horizontal et de s’opposer au basculement du poteau. Il permet aussi de mobiliser une résistance à l’arrachement lorsque la composante verticale est dirigée vers le haut.

En flexion, les réactions latérales du sol se répartissent sur la hauteur d’enfoncement. L’étude explique le rôle de la partie enterrée. Un calcul de résistance de l’ancrage lui-même demanderait des caractéristiques du sol.

## Partie 5 — Comment mesurer la vitesse du vent pour piloter le tracker ?

Cette option suit l’information depuis le capteur analogique jusqu’au réseau local. La pente de sa caractéristique relie tension et vitesse. Le convertisseur impose ensuite les écarts entre deux codes voisins et le masque IPv4 délimite la partie réseau de l’adresse.

### Q5.1

> [!INDICATION]
> Lire l’unité de l’axe horizontal du DR5 avant de placer la vitesse seuil. Rejoindre la droite puis l’axe des tensions.

#### Solution

La vitesse de déclenchement doit être lue en mètres par seconde sur le DR5.

$$v=\frac{90}{3{,}6}\ \mathrm{m\cdot s^{-1}}$$

À l’abscisse de 25 m·s⁻¹, la droite du DR5 donne **une tension de 5,0 V**.

### Q5.2

> [!INDICATION]
> Repérer la valeur décimale du plus grand mot binaire. Compter les écarts successifs du premier au dernier code.

#### Solution

Les 256 codes sur huit bits vont de 0 à 255. Les deux codes extrêmes étant associés à 0 V et à 10 V, la plage contient 255 intervalles.

$$q=\frac{U_{\max}-U_{\min}}{2^8-1}$$

$$\boxed{q\approx39{,}2\ \mathrm{mV}}$$

> [!METHODE]
> Une série de codes de 0 à 255 contient 256 valeurs et 255 écarts entre valeurs voisines. L’énoncé fixe ici explicitement les deux codes extrêmes aux bornes de la plage de tension.

### Q5.3

> [!INDICATION]
> Transformer le pas de tension en déplacement horizontal sur la courbe. Comparer les vitesses après conversion dans la même unité.

#### Solution

Le DR5 associe 10 V à 50 m·s⁻¹. La sensibilité $k$ de l’anémomètre vaut donc 0,20 V par m·s⁻¹. Un pas de tension $q$ représente un pas de vitesse

$$\Delta v=\frac{q}{k}$$

$$\Delta v\approx0{,}196\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{\Delta v\approx0{,}71\ \mathrm{km\cdot h^{-1}}}$$

Même avec une erreur de conversion d’un pas entier, l’écart reste inférieur à 3 km·h⁻¹. **La résolution du convertisseur est suffisante.**

Avec un arrondi au code le plus proche, l’erreur absolue de quantification varie de zéro à un demi-pas, soit au maximum environ 0,35 km·h⁻¹. Le test avec un pas entier suffit déjà à valider le convertisseur. L’erreur globale de la chaîne dépendrait aussi du capteur.

### Q5.4

> [!INDICATION]
> Compter les bits à zéro dans le masque. Parmi les valeurs du champ hôte, identifier les deux adresses réservées.

#### Solution

Le masque 255.255.255.0 fixe 24 bits pour le réseau et laisse 8 bits pour l’hôte. On retranche l’adresse de réseau et celle de diffusion aux 256 valeurs du dernier octet.

$$n_{\mathrm{hotes}}=2^8-2$$

$$\boxed{n_{\mathrm{hotes}}=254}$$

Dans le champ hôte, la valeur entièrement nulle désigne le réseau et la valeur composée uniquement de 1 désigne la diffusion. Les adresses utilisables pour les machines vont ici de 192.168.200.1 à 192.168.200.254.

### Q5.5

> [!INDICATION]
> Appliquer le masque aux deux adresses. Comparer les préfixes réseau obtenus.

#### Solution

L’application du masque 255.255.255.0 aux deux adresses donne le même résultat.

| Équipement | Adresse IP | Adresse réseau |
| --- | --- | --- |
| Station météo 1 | 192.168.200.201 | 192.168.200.0 |
| Contrôleur principal | 192.168.200.100 | 192.168.200.0 |

**Les deux équipements sont sur le même sous-réseau et peuvent communiquer directement sur le LAN.**

Dans ce masque, les trois premiers octets sont conservés et le dernier est remplacé par zéro. Le dernier octet de l’adresse IP, qui identifie l’hôte, est différent pour chaque équipement.

## Partie 6 — Comment assembler la chaîne de production d’énergie électrique ?

Dans un montage en série, le courant est commun et les tensions s’additionnent. En dérivation, la tension est commune et les courants s’additionnent. Appliquer le bon principe à chaque niveau, de la chaîne de modules jusqu’à l’entrée de l’onduleur.

### Q6.1

> [!INDICATION]
> Lire les multiplicités sur les liaisons du DT2. Suivre ensuite le trajet de la puissance en repérant le composant qui produit le courant alternatif.

#### Solution

Le DT2 indique 11 817 modules, six onduleurs et trois postes de transformation. Les modules produisent du courant continu. Les onduleurs le convertissent en courant alternatif, dont les transformateurs élèvent ensuite la tension. Le DR6 se complète ainsi.

| Éléments | Nombre | Entrée | Sortie |
| --- | ---: | --- | --- |
| Modules photovoltaïques | 11 817 | Rayonnement solaire | DC |
| Onduleurs | 6 | DC | AC |
| Transformateurs | 3 | AC | AC |

Le DT2 indique une sortie d’onduleur triphasée à 315 V et une transformation vers 15 kV. Les deux tensions sont alternatives. Le transformateur change le niveau de tension en conservant le type de courant.

### Q6.2

> [!INDICATION]
> Repérer les deux cotes de la face du panneau dans le DT3. Pour un résultat en mètres carrés, convertir chacune de ces cotes en mètres.

#### Solution

Le module du DT3 mesure **1 559 mm × 1 046 mm**, pour une épaisseur de 46 mm. La surface exposée est le produit de ses deux dimensions de face.

$$S_{\mathrm{PV}}=L\,l$$

$$S_{\mathrm{PV}}=1{,}559\times1{,}046\ \mathrm{m^2}$$

$$\boxed{S_{\mathrm{PV}}\approx1{,}63\ \mathrm{m^2}}$$

La cote de 46 mm est visible sur la vue de côté. La surface de captation retenue dans le calcul est celle de la face du module, à partir de ses dimensions hors tout.

### Q6.3

> [!INDICATION]
> Passer des watts par mètre carré aux watts reçus par un panneau. Mettre ensuite la puissance électrique utile au numérateur du rendement.

#### Solution

On multiplie l’éclairement énergétique $G$ de 1 000 W·m⁻² par la surface du panneau.

$$P_{\mathrm{RP}}=G\,S_{\mathrm{PV}}$$

$$\boxed{P_{\mathrm{RP}}\approx1{,}63\ \mathrm{kW}}$$

Le rendement est la puissance électrique nominale de 320 W divisée par la puissance radiative reçue.

$$\eta_{\mathrm{PV}}=\frac{P_{\mathrm{nom}}}{P_{\mathrm{RP}}}$$

$$\boxed{\eta_{\mathrm{PV}}\approx19{,}6\,\%}$$

> [!PIEGE]
> Le quotient du rendement utilise deux puissances en watts, ou deux puissances en kilowatts. Avec les unités cohérentes, on retrouve la valeur annoncée sur le DT3.

### Q6.4

> [!INDICATION]
> Pour chaque figure, suivre le câblage depuis les signes + et −. Repérer s’il existe un seul chemin de courant ou deux branches reliées aux mêmes bornes.

#### Solution

- **Figure 1, association en série.** Le pôle négatif du premier panneau est relié au pôle positif du second.
- **Figure 2, association en parallèle.** Les deux pôles positifs sont reliés entre eux et les deux pôles négatifs entre eux.

### Q6.5

> [!INDICATION]
> Faire d’abord le calcul pour une chaîne de modules. Considérer ensuite les chaînes comme neuf branches identiques reliées à la jonction.

#### Solution

Les tensions des treize modules de chaque chaîne s’additionnent. Les neuf chaînes en parallèle ont la même tension, et leurs courants s’additionnent au bloc de jonctions.

$$U_{\mathrm{bloc}}=13\,U_{\mathrm{module}}$$

$$\boxed{U_{\mathrm{bloc}}=711{,}1\ \mathrm{V}}$$

$$I_{\mathrm{bloc}}=9\,I_{\mathrm{module}}$$

$$\boxed{I_{\mathrm{bloc}}=52{,}74\ \mathrm{A}}$$

### Q6.6

> [!INDICATION]
> Faire la division euclidienne du nombre de blocs par celui des onduleurs. Attribuer un bloc supplémentaire à des onduleurs distincts tant qu’il reste des blocs à placer.

#### Solution

On affecte d’abord 16 blocs à chacun des six onduleurs, puis on distribue les cinq blocs restants à cinq onduleurs distincts.

$$101=5\times 17+16$$

Dans le DR7, on peut inscrire **17 blocs sur chacune des lignes des onduleurs 1 à 5, et 16 blocs sur celle de l’onduleur 6**.

Une affectation équilibrée donne au plus un bloc d’écart entre deux onduleurs. Les positions des cinq lignes plus chargées peuvent être permutées sur le DR7.

### Q6.7

> [!INDICATION]
> Partir d’une ligne du DR7 qui reçoit le plus de blocs. Repérer la grandeur qui s’additionne sur ce départ, puis calculer la puissance en courant continu.

#### Solution

Les dix-sept blocs du départ le plus chargé sont en parallèle sur l’entrée de l’onduleur.

$$I_{\max}=17\,I_{\mathrm{bloc}}$$

$$\boxed{I_{\max}\approx897\ \mathrm{A}}$$

La tension d’entrée en charge reste d’environ 711 V, dans la plage continue de 500 à 820 V donnée dans le DT2. La puissance électrique d’entrée au point de fonctionnement étudié vaut

$$P_{\mathrm{entree}}=U_{\mathrm{bloc}}I_{\max}$$

$$\boxed{P_{\mathrm{entree}}\approx638\ \mathrm{kW}}$$

**L’onduleur doit pouvoir prendre en charge environ 640 kW côté continu** pour exploiter toute cette puissance. La puissance de sortie alternative dépend du rendement de conversion.

Pour contrôler l’ordre de grandeur, les 17 blocs comprennent 1 989 modules de 320 W, soit environ 636,5 kW nominaux à partir de cette donnée. Le calcul à partir de la tension et du courant donne 637,6 kW. Le produit des valeurs arrondies du DT3 pour un module explique le faible écart.

## Partie A — La chaîne de puissance permet-elle de manœuvrer l’ensemble des panneaux par grand vent ?

L’étude porte sur le retour à l’horizontale des neuf lignes entraînées par le même motoréducteur.

## Sous-partie A1 — Quels efforts exerce un vent de 90 km/h sur les panneaux photovoltaïques ?

La traînée et la portance sont les deux composantes orthogonales de la force de l’air. La résultante est appliquée au centre de poussée P. Un couple nécessaire à la rotation de la ligne se détermine autour de l’axe de la liaison pivot.

### QA.1.1

> [!INDICATION]
> Dans le premier graphique du DTS1, chercher le minimum de la courbe de résultante et lire les incidences correspondantes.

#### Solution

La courbe de la résultante aérodynamique du DTS1 est au plus bas **pour un panneau presque horizontal**, aux incidences proches de 0°. Au premier point, situé à 0,1°, la résultante est de l’ordre de 360 N. La position horizontale minimise donc la sollicitation globale des panneaux dans la configuration de vent étudiée.

Un panneau proche de l’horizontale présente une traînée faible dans cette configuration. La portance demeure présente. Le compromis se juge sur la norme de l’action complète du vent.

### QA.1.2

> [!INDICATION]
> Lire à la même abscisse les trois courbes du premier graphique. Utiliser le schéma de l’énoncé pour passer des intensités lues aux composantes signées.

> [!INDICATION]
> La force est ramenée en P, le point d’application du modèle. Penser à la distance entre ce point et la droite d’action pour renseigner la colonne des moments.

#### Solution

Pour une incidence de 45°, les lectures sur le DTS1 donnent les intensités suivantes.

| Action | Intensité lue |
| --- | ---: |
| Traînée $F_{\mathrm{tr}}$ | environ 750 N |
| Portance $F_{\mathrm{po}}$ | environ 750 N |
| Résultante aérodynamique $F_a$ | environ 1 060 N |

La traînée est dirigée vers $+\vec x$ et la portance vers $-\vec y$. Dans le modèle de la force appliquée au centre de poussée P, le moment en P est nul. Les deux colonnes du torseur sont respectivement en N et en N·m.

$$
\boxed{\{\mathcal{T}_{\mathrm{vent}\to\mathrm{panneau}}\}_{P}
\simeq
\begin{pmatrix}
750 & 0\\
-750 & 0\\
0 & 0
\end{pmatrix}}
$$

> [!METHODE]
> Pour vérifier les lectures de traînée et de portance, prendre la racine de la somme de leurs carrés. Deux composantes de l’ordre de 750 N donnent bien une résultante de l’ordre de 1,06 kN. Un transport du torseur en O ferait intervenir le bras de levier entre O et P.

### QA.1.3

> [!INDICATION]
> Reporter le quart de la corde de A vers B sur le dessin. Reporter ensuite les deux composantes à l’échelle des forces et construire la somme vectorielle.

#### Solution

Placer P sur $[AB]$, au quart du segment mesuré depuis A vers B.

$$AP=\frac{AB}{4}$$

$$\boxed{AP=389{,}75\ \mathrm{mm}}$$

Au point P, tracer les trois vecteurs en divisant leur intensité en newtons par 200 pour obtenir la longueur en centimètres sur le DRS1.

| Vecteur | Direction sur le DRS1 | Longueur à tracer |
| --- | --- | ---: |
| $\vec F_{\mathrm{tr}}$ | Horizontale, vers la droite | environ 3,75 cm |
| $\vec F_{\mathrm{po}}$ | Verticale, vers le bas | environ 3,75 cm |
| $\vec F_a$ | Diagonale de leur parallélogramme, vers le bas et la droite | environ 5,3 cm |

> [!PIEGE]
> Le placement de P obéit à la géométrie du dessin. L’indication « 1 cm pour 200 N » sert uniquement à tracer les flèches des forces.

### QA.1.4

> [!INDICATION]
> Dans le DTS1, passer au graphique dont l’ordonnée est un couple. Se placer sur la graduation correspondant à l’incidence demandée.

#### Solution

À l’abscisse 45°, la courbe inférieure du DTS1 donne **un couple résistant $C_r$ d’environ 410 N·m par panneau**.

Les graduations de l’axe des angles sont explicites. Leur espacement sur le papier ne représente pas toujours le même écart en degrés. Lire la graduation 45° elle-même.

### QA.1.5

> [!INDICATION]
> Identifier à combien de panneaux s’applique la lecture précédente, puis considérer les couples qui s’exercent sur une ligne entière.

#### Solution

Les treize couples résistants s’ajoutent sur la ligne de production.

$$C_u=n_{\mathrm{p/ligne}}C_r$$

$$\boxed{C_u\approx5\,330\ \mathrm{N\cdot m}}$$

## Sous-partie A2 — Quelle est la puissance nécessaire pour déplacer les panneaux photovoltaïques par grand vent ?

En rotation, la puissance mécanique est le produit du couple par la vitesse angulaire en rad·s⁻¹. Le rapport de réduction agit sur la vitesse. Le rendement lie la puissance utile à la puissance d’entrée. Les deux données servent à contrôler séparément le temps de retour et la puissance disponible.

### QA.2.1

> [!INDICATION]
> Exprimer la rotation comme une fraction de tour. Rapporter cette fraction au temps exprimé en minutes, puis utiliser le nombre de radians dans un tour.

#### Solution

Un déplacement de 45° représente un huitième de tour. Il doit s’effectuer en 30 s, soit 0,50 min. La vitesse moyenne minimale en tours par minute vaut

$$N_u=\frac{\Delta\theta/360^\circ}{\Delta t_{\mathrm{min}}}$$

$$\boxed{N_u=0{,}25\ \mathrm{tr\cdot min^{-1}}}$$

On convertit ensuite cette vitesse en radians par seconde.

$$\omega_u=\frac{2\pi N_u}{60}$$

$$\boxed{\omega_u\approx0{,}0262\ \mathrm{rad\cdot s^{-1}}}$$

On peut aussi convertir d’abord l’angle en radians. Un angle de 45° vaut $\pi/4$ rad. Diviser cet angle par les 30 s redonne directement la vitesse en rad·s⁻¹.

### QA.2.2

> [!INDICATION]
> Utiliser le couple imposé par l’énoncé et la vitesse en radians par seconde dans le produit couple-vitesse.

#### Solution

La puissance mécanique utile d’une ligne est le produit du couple imposé de 5 330 N·m par la vitesse angulaire.

$$P_u=C_u\,\omega_u$$

$$\boxed{P_u\approx140\ \mathrm{W}}$$

> [!METHODE]
> Pour obtenir des watts, utiliser un couple en N·m et la vitesse en rad·s⁻¹. Le même produit avec une vitesse en tr·min⁻¹ demanderait le facteur de conversion $2\pi/60$.

### QA.2.3

> [!INDICATION]
> Lire la colonne qui correspond au nombre de filets retenu. Identifier le nombre de dents à utiliser dans le rapport lorsqu’on ne dispose que d’un secteur denté.

#### Solution

D’après le DTS2, avec une vis à deux filets, le rapport de réduction est le quotient du nombre de filets par le nombre de dents qu’aurait la roue complète. Cette roue aurait 500 dents.

$$R=\frac{2}{Z_{\mathrm{roue}}}$$

$$\boxed{R=0{,}004}$$

**Le rendement vaut 0,64 (64 %) et le mécanisme est irréversible selon le DTS2.**

Une rotation de la vis à deux filets fait avancer le secteur de deux dents. Un tour complet fictif de la roue demanderait ainsi 250 tours de vis. Les 125 dents correspondent à un quart de tour de la roue complète.

### QA.2.4

> [!INDICATION]
> Suivre la transmission en partant du panneau soumis au vent. Se demander si l’organe habituellement entraîné pourrait à son tour devenir moteur.

#### Solution

Un système réversible permettrait au couple exercé par le vent sur les panneaux d’entraîner le secteur denté, puis la vis et l’arbre de commande. **Les panneaux pourraient ainsi quitter leur position commandée** sous une rafale, en sollicitant la transmission et le motoréducteur.

L’irréversibilité indiquée dans le DTS2 contribue au maintien de la position atteinte lorsque la vis n’entraîne plus le secteur. Chaque ligne possède son propre réducteur irréversible.

### QA.2.5

> [!INDICATION]
> Placer les 140 W à la sortie du réducteur. Écrire le rendement comme le quotient de la puissance utile par la puissance qui entre dans ce réducteur.

#### Solution

La puissance amont $P_m$ doit compenser les pertes du réducteur à roue et vis sans fin. Avec $P_u$ fixé à 140 W et le rendement de 0,64, on obtient

$$P_m=\frac{P_u}{\eta}$$

$$\boxed{P_m\approx219\ \mathrm{W}\ \text{par ligne}}$$

La puissance amont est supérieure à la demande utile car le rendement est inférieur à un. Ici, la perte par ligne est d’environ 79 W pour la manœuvre étudiée.

### QA.2.6

> [!INDICATION]
> Comparer la puissance disponible à la somme des puissances demandées par les lignes. Chercher le plus grand nombre entier admissible.

#### Solution

La puissance à répartir entre les lignes est de 3 000 W à la sortie du motoréducteur. Le nombre de lignes entières est donné par

$$n_{\max}=\left\lfloor\frac{P_N}{P_m}\right\rfloor$$

Le quotient par 218,75 W vaut environ 13,71. **Le motoréducteur peut donc manœuvrer au plus 13 lignes selon le bilan de puissance.**

Treize lignes demanderaient environ 2,84 kW à ce point de calcul. Quatorze en demanderaient environ 3,06 kW, au-delà des 3 kW disponibles.

### QA.2.7

> [!INDICATION]
> Calculer la vitesse à la sortie du réducteur. Avec une vitesse en tours par minute, exprimer le déplacement de retour en tours pour déterminer un temps en minutes.

#### Solution

Le réducteur à roue et vis sans fin applique le rapport $R$ à la vitesse de sortie du motoréducteur, soit 65 tr·min⁻¹.

$$N_{\mathrm{structure}}=R\,N_N$$

$$\boxed{N_{\mathrm{structure}}=0{,}26\ \mathrm{tr\cdot min^{-1}}}$$

Pour parcourir un huitième de tour à cette vitesse, le temps en secondes est

$$t_{\mathrm{retour}}=60\,\frac{1/8}{N_{\mathrm{structure}}}$$

$$\boxed{t_{\mathrm{retour}}\approx28{,}8\ \mathrm{s}}$$

Le contrôleur dispose d’environ 1,2 s de marge par rapport à l’exigence dans le calcul à vitesse nominale constante. C’est la vitesse de la structure qui gouverne cette comparaison.

### QA.2.8

> [!INDICATION]
> Formuler deux comparaisons, l’une sur la puissance pour neuf lignes et l’autre sur la durée maximale de manœuvre.

#### Solution

Avec les 140 W utiles par ligne retenus par l’énoncé, les neuf lignes demandent ensemble une puissance à l’amont des réducteurs donnée par

$$P_9=9\,P_m$$

$$P_9\approx1{,}97\ \mathrm{kW}$$

**Les 3 kW permettent de manœuvrer simultanément les neuf lignes.** Le retour de 45° à l’horizontale prend environ 29 s à vitesse nominale, **dans la limite imposée de 30 s**.

Le bilan de puissance porte sur neuf demandes simultanées. Comme les neuf lignes partagent l’arbre de commande, elles parcourent leur rotation en même temps et la durée de retour est celle calculée pour une ligne.

On peut vérifier ensemble la puissance et la vitesse nominale. En reprenant le couple de 5 330 N·m et la vitesse de 0,26 tr·min⁻¹, la demande des neuf lignes à l’arbre du motoréducteur est donnée par

$$P_{9,\mathrm{nom}}=\frac{9\,C_u\,2\pi N_{\mathrm{structure}}}{60\,\eta}$$

On obtient environ 2,04 kW, ce qui est également inférieur aux 3 kW disponibles.

## Partie B — La structure porteuse peut-elle résister aux conditions météorologiques extrêmes ?

L’étude de résistance combine deux critères. La contrainte calculée est comparée à la limite élastique avec le coefficient de sécurité exigé. Le déplacement de la même pièce est comparé à la flèche admissible. Les légendes du DTS5 fournissent des grandeurs dans des unités différentes.

### QB.1

> [!INDICATION]
> Calculer la force reprise par une ligne complète. Appliquer ensuite la fraction explicitement attribuée au poteau étudié.

#### Solution

Le poteau central reprend la moitié de la résultante des treize efforts de 1 057 N.

$$F_{\mathrm{central}}=\frac{13 F_a}{2}$$

$$F_{\mathrm{central}}=6\,870{,}5\ \mathrm{N}$$

**La valeur de 6 871 N du modèle est l’arrondi au newton.**

> [!PIEGE]
> Le modèle donne la part du poteau central. La présence de trois poteaux est compatible avec la moitié de la charge attribuée à celui du milieu dans le cas étudié.

### QB.2

> [!INDICATION]
> Repérer sur le modèle la section où commence la partie émergée. Identifier les déplacements que le sol est supposé empêcher à cet endroit.

#### Solution

La base de la partie émergée est modélisée par un **encastrement**. La partie enterrée du poteau et le sol qui l’entoure sont supposés bloquer les translations et la rotation de la section à la base du modèle.

Le modèle simule les 1 500 mm au-dessus du sol. L’encastrement est la condition à la limite choisie pour représenter l’action de la partie enterrée sur ce tronçon.

### QB.3

> [!INDICATION]
> Lire la borne supérieure de la légende de contrainte. Exprimer la contrainte simulée et la limite élastique dans la même unité avant le quotient.

#### Solution

Le maximum de la contrainte équivalente de von Mises lu sur le DTS5 est de $8{,}459\times10^7$ Pa.

$$\boxed{\sigma_{\max}=84{,}59\ \mathrm{MPa}}$$

On calcule le coefficient de sécurité à partir de la limite élastique de 204 MPa.

$$C_s=\frac{R_e}{\sigma_{\max}}$$

$$\boxed{C_s\approx2{,}41}$$

**Le coefficient obtenu dépasse les 2 exigés.**

> [!METHODE]
> On peut aussi comparer la contrainte maximale à la contrainte admissible. La limite élastique divisée par le coefficient exigé donne ici une contrainte admissible de 102 MPa.

### QB.4

> [!INDICATION]
> Relever la valeur maximale sur la carte des déplacements et vérifier l’unité de cette légende avant la comparaison.

#### Solution

La légende des déplacements du DTS5 donne la flèche maximale.

$$\boxed{f_{\max}=4{,}317\ \mathrm{mm}}$$

Elle reste inférieure aux 5 mm autorisés. **Le critère de flèche est respecté.**

> [!METHODE]
> Le dessin du poteau déformé sert à localiser les zones mobiles. La valeur à comparer aux 5 mm se lit sur la légende des déplacements, dont le maximum se situe vers le haut du poteau.

### QB.5

> [!INDICATION]
> Vérifier que les deux comparaisons sont favorables sous le chargement retenu, puis formuler la conclusion pour le poteau étudié.

#### Solution

**Le poteau satisfait les deux critères du cahier des charges dans la simulation.** Sous le chargement de 6 871 N incliné à 45°, le coefficient de sécurité est supérieur à 2 et le déplacement maximal reste inférieur à 5 mm.

Le coefficient de sécurité renseigne la marge à la limite élastique. Le critère de flèche contrôle la variation de position que le support impose aux panneaux. Les deux vérifications découlent de la même simulation.

## Partie C — Comment minimiser l’impact environnemental de la structure porteuse et résister aux conditions météorologiques extrêmes ?

Les diagrammes de sélection croisent des propriétés chiffrées et des critères de durabilité. Lire les intitulés des axes permet de distinguer la performance mécanique, le coût et les critères liés à l’environnement.

### QC.1

> [!INDICATION]
> Suivre le trait qui part du nom du matériau dans le diagramme du DRS2.

#### Solution

Sur le DRS2, **entourer le domaine pointé par le libellé « Acier non allié »**, dans le groupe bleu-vert vers le haut et la gauche du diagramme prix–limite élastique.

### QC.2

> [!INDICATION]
> Lire les deux axes de chacun des graphiques et en transcrire les propriétés avec leurs unités pour les critères chiffrés.

#### Solution

Les deux axes du DRS2 et les deux axes du DTS3 fournissent les quatre critères.

| Document | Critères |
| --- | --- |
| DRS2 | **Prix** en €/kg et **limite élastique** en MPa |
| DTS3 | **Empreinte carbone du recyclage** en kg de CO₂ par kg de matériau et **tenue en atmosphère marine** |

Le prix et la limite élastique situent le compromis économique et mécanique. Les deux autres critères décrivent le comportement en milieu marin et un impact associé à la fin de vie.

### QC.3

> [!INDICATION]
> Dans le DTS4, identifier l’effet du zinc au contact d’un milieu corrosif. Relier cet effet à l’un des axes du DTS3.

#### Solution

La galvanisation améliore **la résistance à la corrosion en atmosphère marine**. La couche de zinc forme une barrière et se corrode préférentiellement, ce qui protège l’acier.

Dans le DTS3, l’acier non allié est en zone d’usage limité en atmosphère marine. La galvanisation traite cette limite en surface tout en conservant l’acier comme matériau porteur.

## Bilan

- **Relier les unités à la question.** Convertir une énergie annuelle avant de la comparer ou de la facturer. Pour un investissement, prendre le solde annuel hors investissement et tenir compte de l’ensemble des coûts initiaux.
- **Construire avant de mesurer.** Pour une ombre portée, tracer d’abord le rayon limite, puis lire une longueur sur le panneau. Pour un plan d’implantation, retenir la section la plus étroite de chaque bande afin de placer des blocs de dimensions fixes.
- **Suivre une grandeur d’un composant au suivant.** Partir des modules, de la chaîne et du bloc pour trouver l’onduleur le plus chargé. Faire de même en mécanique, en distinguant couple, vitesse, puissance utile et puissance absorbée.
- **Conclure sur chaque exigence.** Donner une valeur et son unité, la comparer au seuil et préciser le cas d’étude. Par exemple, la tenue du poteau exige un coefficient de sécurité suffisant et une flèche admissible sous le même chargement.
