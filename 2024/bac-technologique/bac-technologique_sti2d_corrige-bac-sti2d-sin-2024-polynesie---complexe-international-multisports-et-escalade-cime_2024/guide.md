# Bac technologique STI2D — Corrigé — Bac STI2D SIN 2024 Polynésie - Complexe International Multisports et Escalade CIME 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4698b20c6aff2d73865b599c12e1a7946d843606#diff-42e5073a28aa667486815049da309d71bf55edb6d18d767f5d25c008f5cb3395) |

## Présentation du sujet

Comment accueillir jusqu’à 3 000 spectateurs dans le Complexe international multisports et escalade (CIME) tout en assurant le confort des sportifs ? La fréquentation de la salle détermine le débit d’air à renouveler. La centrale de traitement de l’air (CTA) doit ensuite filtrer les poussières et maintenir la température de consigne.

Les **39 questions** se répartissent entre deux parties indépendantes. La durée totale est de **4 heures**. La calculatrice en mode examen ou une calculatrice sans mémoire de type collège est autorisée.

- **Partie commune, 2 h 30 et 12 points** (Q1.1 à Q5.5). Comparer les transports, choisir les matériaux, dimensionner la ventilation et le marquage, puis étudier les sous-réseaux.
- **Partie spécifique SIN, 1 h 30 et 8 points** (QA.1 à QB.6). Suivre la mesure jusqu’à la commande du chauffage puis le signal d’alerte jusqu’au terminal GSM.

**Organisation possible.** Consacrer environ 30 minutes à chacune des cinq études communes, puis 45 minutes à chacune des deux études spécifiques, relecture incluse. Garder les documents réponses près des tableaux de caractéristiques. Les questions 1.1, 2.1, 4.1, A.1 et B.1 permettent de reprendre l’épreuve après un calcul bloquant.

La difficulté principale tient aux changements d’échelle. Un débit peut concerner la salle entière ou un seul caisson. Un signal peut être décrit par sa tension, son code numérique ou l’ordre de ses bits sur une liaison. Avant chaque calcul, identifier l’objet étudié, la grandeur et l’unité.

## Partie commune (12 points)

Les documents techniques DT1 à DT13 apportent les données. Les documents réponses DR1 à DR6 regroupent les calculs, les décisions et les algorigrammes.

## Partie 1 — Comment le complexe sportif « CIME » s’inscrit-il dans une démarche de développement durable ?

Sur les 186 km entre Troyes et Le Bourget, la délégation de 91 personnes peut se déplacer en cars ou en vans électriques. L’étude porte sur un seul aller.

**Rappel de cours.** L’énergie finale est celle que le véhicule reçoit sous forme de carburant ou d’électricité. L’énergie primaire comprend les ressources mobilisées en amont des transformations. Leur rapport dépend du rendement. La facture et les émissions en circulation sont encore deux indicateurs distincts.

### Q1.1

> [!INDICATION]
> Chercher dans la mise en situation un effet sur les ressources, un sur les usagers et un sur les activités du territoire.

#### Solution

- **Pilier environnemental.** Les circuits courts d’approvisionnement réduisent les distances parcourues par les matériaux et les émissions de CO₂ dues à leur transport.
- **Pilier sociétal.** L’aire multisports adaptée au handisport et les places accessibles en tribune ouvrent le complexe aux sportifs et aux spectateurs en situation de handicap.
- **Pilier économique.** L’accueil d’équipes en stage et de spectateurs lors des compétitions apporte des clients aux hôtels et restaurants locaux.

### Q1.2

> [!INDICATION]
> Le tableau fournit une consommation pour 100 km. Déterminer combien de fois cette distance est parcourue lors d’un aller.

#### Solution

Le facteur de distance $186/100$ est légèrement inférieur à 2. Les deux consommations doivent donc rester un peu en dessous du double des valeurs du tableau.

Pour une distance $d$ en kilomètres et une consommation $c_{100}$ donnée pour 100 km, la quantité consommée par véhicule est proportionnelle à la distance.

$$
\begin{aligned}
C &= c_{100}\frac{d}{100}\\
C_{\text{car}} &= 30{,}5\times\frac{186}{100}\ \mathrm{L}\\
C_{\text{van}} &= 20{,}8\times\frac{186}{100}\ \mathrm{kWh}
\end{aligned}
$$

Pour un aller, **un car consomme 56,73 L de gazole et un van 38,688 kWh**, soit environ **38,69 kWh**.

> [!PIEGE]
> La consommation électrique s’exprime en kWh. Le kW mesure une puissance. Conserver les trois décimales de la consommation du van jusqu’au calcul du coût total.

### Q1.3

> [!INDICATION]
> Examiner séparément les places disponibles dans chaque type de véhicule. Que devient le groupe qui excède la capacité d’un véhicule plein ?

> [!INDICATION]
> Pour le prix, partir de la quantité consommée par un véhicule et distinguer le nombre de voyageurs du nombre de véhicules qui roulent.

#### Solution

Une fois un car de 61 places rempli, il reste encore 30 personnes à transporter.

Pour $P$ personnes et $p$ places par véhicule, il faut arrondir le quotient à l’entier supérieur. Avec un prix unitaire $u$, le nombre de véhicules $n$ et le coût $K$ de l’aller s’écrivent

$$
\begin{aligned}
n &= \left\lceil\frac{P}{p}\right\rceil\\
K &= n\,C\,u.
\end{aligned}
$$

- **Cars.** Le quotient $91/61$ vaut environ 1,49. Il faut **2 cars**. Le gazole à 1,90 €/L coûte $2\times56{,}73\times1{,}90$, soit **215,57 €**.
- **Vans électriques.** Le quotient $91/7$ donne exactement **13 vans**. L’électricité à 0,2062 €/kWh coûte $13\times38{,}688\times0{,}2062$, soit **103,71 €**.

Les coûts sont arrondis au centime après calcul sur l’ensemble des véhicules.

Pour contrôler les coûts, on peut appliquer les tarifs aux quantités totales achetées pour le trajet, soit 113,46 L de gazole ou 502,944 kWh d’électricité.

### Q1.4

> [!INDICATION]
> Repartir de la consommation de gazole pour 100 km. Passer d’abord des litres aux kilowattheures contenus dans le carburant.

> [!INDICATION]
> Sur un schéma de la raffinerie, placer l’énergie primaire en entrée et l’énergie du carburant en sortie. Où intervient le rendement ?

#### Solution

Le rendement est le quotient de l’énergie obtenue après transformation par l’énergie prélevée. Pour fournir une énergie donnée en sortie, il faut donc prélever davantage en entrée.

Un litre de gazole contient $h=9{,}82\ \mathrm{kWh}$ d’énergie finale. Avec un rendement de raffinage $\eta=0{,}94$, la consommation d’énergie primaire du car par kilomètre vaut

$$
\begin{aligned}
e_{\text{car}} &= \frac{c_{100}\,h}{100\,\eta}\\
&= \frac{30{,}5\times9{,}82}{100\times0{,}94}\\
&\approx 3{,}186\ \mathrm{kWh_{ep}\,km^{-1}}.
\end{aligned}
$$

À pleine occupation, on divise la consommation kilométrique du véhicule par sa capacité $p$.

$$
\begin{aligned}
e_{\text{passager}} &= \frac{e}{p}\\
e_{\text{passager, car}} &= \frac{e_{\text{car}}}{61}\\
&\approx 0{,}0522\ \mathrm{kWh_{ep}\,km^{-1}\,passager^{-1}}\\
e_{\text{passager, van}} &= \frac{0{,}71}{7}\ \mathrm{kWh_{ep}\,km^{-1}\,passager^{-1}}\\
&\approx 0{,}1014\ \mathrm{kWh_{ep}\,km^{-1}\,passager^{-1}}.
\end{aligned}
$$

Les deux cars offrent 122 places aux **91 voyageurs de la délégation**. Il reste donc 31 places vides. La consommation moyenne des cars par voyageur et par kilomètre est donc $2e_{\text{car}}/91$, soit **0,0700 kWh d’énergie primaire**. Les treize vans sont pleins.

Pour parcourir un kilomètre, le car consomme 0,305 L de gazole, soit 2,9951 kWh d’énergie finale. Le résultat en énergie primaire est bien supérieur. Pour le van, le tableau indique directement 0,71 kWh d’énergie primaire par kilomètre.

### Q1.5

> [!INDICATION]
> Recenser la distance parcourue par tous les véhicules d’un même type. Choisir la consommation kilométrique qui correspond à cette distance.

#### Solution

En additionnant les distances parcourues, on compte 372 km pour les deux cars et 2 418 km pour les treize vans.

Chaque véhicule parcourt 186 km, quel que soit son remplissage dans le modèle retenu. Le total pour la délégation s’obtient en multipliant la consommation kilométrique par la distance et le nombre de véhicules.

$$
\begin{aligned}
E_{\mathrm{ep}} &= n\,d\,e\\
E_{\text{cars}} &= 2\times186\times\frac{30{,}5\times9{,}82}{100\times0{,}94}\ \mathrm{kWh_{ep}}\\
E_{\text{cars}} &\approx 1\,185{,}29\ \mathrm{kWh_{ep}}\\
E_{\text{vans}} &= 13\times186\times0{,}71\ \mathrm{kWh_{ep}}\\
E_{\text{vans}} &= 1\,716{,}78\ \mathrm{kWh_{ep}}.
\end{aligned}
$$

Les **deux cars** prélèvent donc environ **531 kWh d’énergie primaire de moins** que les treize vans sur l’aller.

**Contrôle avec les coefficients arrondis.** Pour retrouver les ordres de grandeur du tableau de comparaison, on multiplie par les places offertes, ce qui annule la division par la capacité faite à la question précédente.

$$
\begin{aligned}
E_{\text{cars, arrondi}} &\approx 0{,}052\times61\times2\times186\ \mathrm{kWh_{ep}}\\
&\approx 1\,180\ \mathrm{kWh_{ep}}\\
E_{\text{vans, arrondi}} &\approx 0{,}101\times7\times13\times186\ \mathrm{kWh_{ep}}\\
&\approx 1\,710\ \mathrm{kWh_{ep}}.
\end{aligned}
$$

L’arrondi des coefficients intervient avant une multiplication par plusieurs milliers. Il explique les quelques kilowattheures d’écart avec le calcul direct.

### Q1.6

> [!INDICATION]
> Comparer les deux flottes sur le même déplacement. Distinguer ce qui est compté pendant la circulation et ce qui se passe en amont.

#### Solution

Le facteur d’émission $f$ est de 1 409 g éq. CO₂/km pour un car et de 0 pour un van électrique en phase d’utilisation. La masse émise pendant l’aller vaut $M=n\,d\,f$. Pour les cars, on obtient $2\times186\times1\,409$ grammes équivalent CO₂.

```text
Critère pour la délégation            2 cars       13 vans
Coût de l’énergie (€)                 215,57        103,71
Énergie primaire (kWh)              1 185,29      1 716,78
Émissions directes (kg éq. CO₂)       524,148         0
```

**Les vans électriques sont préférables pour le coût et les émissions directes à l’usage. Les cars consomment moins d’énergie primaire.** Le choix environnemental dépend du critère privilégié.

Pour réduire encore l’impact, on peut ajuster la capacité des véhicules à l’effectif et éviter les retours à vide. Un bilan sur le cycle de vie tiendrait aussi compte de la fabrication des véhicules et des batteries, ainsi que de la production de l’électricité de recharge.

> [!METHODE]
> Quand plusieurs critères donnent des classements différents, annoncer le critère de décision. Ici, l’absence d’émissions directes ne renseigne ni sur le mode de production de l’électricité ni sur la quantité de ressources nécessaire à cette production.

## Partie 2 — Dans une démarche d’éco-conception, comment optimiser le choix des matériaux afin de réduire l’impact environnemental de la construction du bâtiment « CIME » ?

Le bureau d’étude a choisi une ossature en pin lamellé-collé. Il faut comparer trois poteaux de même longueur, chacun ayant sa propre section. L’étude se limite à la compression simple et écarte la flexion et le flambement.

**Rappel de cours.** La masse volumique relie masse et volume. Le poids est une force en newtons. La contrainte normale moyenne mesure la force axiale rapportée à la surface qui la supporte. La résistance du matériau et la sollicitation du poteau interviennent toutes deux dans le calcul de la marge.

### Q2.1

> [!INDICATION]
> Repérer dans le DT2 la caractéristique qui peut éliminer une solution avant tout calcul d’effort.

#### Solution

D’après le DT2, le pin massif permet de réaliser un poteau de 7 m au maximum. Le pin lamellé-collé, obtenu par assemblage de planches, permet d’atteindre 45 m. **Seul le lamellé-collé convient pour les 12 m demandés** parmi ces deux solutions.

Le collage dans le sens du fil permet d’assembler une pièce plus longue que les planches de départ.

### Q2.2

> [!INDICATION]
> Prendre comme modèle un prisme de section constante. Dans quelle unité faut-il convertir la section pour employer les masses volumiques du DR1 ?

> [!INDICATION]
> Calculer d’abord le volume de matière. Pour le profilé HEA, le DR1 donne directement l’aire d’acier à retenir.

#### Solution

Un mètre contient mille millimètres. Pour convertir une aire, on élève ce facteur au carré. Ainsi, 120 000 mm² représentent 0,120 m².

Pour une section constante $S$ exprimée en mm², une longueur $L$ de 12 m et une masse volumique $\rho$ en kg/m³, le volume en m³ puis la masse en kg s’obtiennent par

$$
\begin{aligned}
V &= S\times10^{-6}\times L\\
m &= \rho V.
\end{aligned}
$$

**DR1 — Volumes et masses des poteaux**

```text
Poteau              Section     Masse volumique    Volume      Masse
                      (mm²)             (kg/m³)      (m³)       (kg)
Bois lamellé-collé  120 000                 430     1,440      619,2
Acier HEA             8 000               7 850     0,096      753,6
Béton armé          160 000               2 500     1,920    4 800,0
```

Au kilogramme près, les masses à reporter sont **619 kg pour le bois, 754 kg pour l’acier et 4 800 kg pour le béton armé à ultra-haute performance**.

**Exemple pour le bois.** Avec une section de 0,120 m² sur 12 m, on obtient 1,44 m³. La masse du poteau vaut alors $430\times1{,}44$, soit 619,2 kg. Le faible volume de l’acier explique qu’un matériau très dense puisse donner un poteau moins lourd que celui en béton.

### Q2.3

> [!INDICATION]
> Imaginer une coupe juste au-dessus de la fondation. Quelles charges verticales doit-elle reprendre ?

> [!INDICATION]
> La figure 3 donne la charge appliquée au sommet. Ajouter la contribution du matériau situé au-dessus de la coupe et employer les sections du DR1.

#### Solution

La section au pied du poteau supporte la charge de tête $F=19\,600\ \mathrm{N}$ et le poids de tout le poteau. On prend $g\simeq10\ \mathrm{N/kg}$. En valeur absolue, la contrainte de compression maximale vaut

$$
\begin{aligned}
F_{\text{pied}} &= F+mg\\
\sigma &= \frac{F_{\text{pied}}}{S}.
\end{aligned}
$$

Avec la force en newtons et la section en mm², la contrainte s’exprime directement en MPa. Les valeurs du DR1 sont arrondies au centième.

- **Bois.** Le poids de 6 192 N porte l’effort à 25 792 N. Le quotient $25\,792/120\,000$ donne **0,21 MPa**.
- **Acier.** Le poids de 7 536 N porte l’effort à 27 136 N. Le quotient $27\,136/8\,000$ donne **3,39 MPa**.
- **Béton armé.** Le poids de 48 000 N porte l’effort à 67 600 N. Le quotient $67\,600/160\,000$ donne **0,42 MPa**.

> [!METHODE]
> Un pascal vaut un newton par mètre carré. Comme un millimètre carré vaut un millionième de mètre carré, un newton par millimètre carré vaut exactement un mégapascal. On peut donc reprendre directement les sections du DR1.

### Q2.4

> [!INDICATION]
> Partir de la limite élastique. Une marge de sécurité plus grande doit-elle augmenter ou diminuer la contrainte permise ?

> [!INDICATION]
> Formuler une inégalité à tester pour chacun des trois matériaux, puis repérer ce qui reste à comparer si plusieurs solutions conviennent.

#### Solution

Avec un coefficient de sécurité de 2, la contrainte doit rester inférieure ou égale à la moitié de la limite élastique $\sigma_e$.

$$
\boxed{\sigma\leqslant\frac{\sigma_e}{2}}
$$

```text
Poteau      Limite élastique   Contrainte admissible   Contrainte au pied
                       (MPa)                   (MPa)                (MPa)
Bois                      32                    16                   0,21
Acier                    295                   147,5                 3,39
Béton armé                60                    30                   0,42
```

**Les trois poteaux satisfont au critère de compression simple.** Leur masse modifie la charge transmise aux fondations et leur fabrication présente des bilans carbone différents. Ces deux critères départagent les solutions admissibles.

> [!PIEGE]
> Si l’on divise la limite élastique par la contrainte, le quotient doit être **au moins égal** au coefficient exigé. Une contrainte très faible donne un grand quotient et une grande marge.

### Q2.5

> [!INDICATION]
> Pour chaque critère du DR2, déterminer si l’on cherche à maximiser ou à minimiser la grandeur correspondante.

> [!INDICATION]
> Pour la colonne mécanique, comparer les limites élastiques aux contraintes réellement subies par les poteaux de sections différentes.

#### Solution

Pour les performances mécaniques, on peut éviter les erreurs d’arrondi en réutilisant directement les forces et les sections.

$$
\begin{aligned}
r &= \frac{\sigma_e S}{F_{\text{pied}}}\\
r_{\text{bois}} &= \frac{32\times120\,000}{25\,792}\\
&\approx 148{,}9.
\end{aligned}
$$

Le meilleur matériau reçoit 3 points par critère, le deuxième 2 et le troisième 1. On privilégie une masse faible, un rapport $\sigma_e/\sigma$ élevé et un bilan carbone faible.

Les deux premières colonnes numériques donnent la marge mécanique et le bilan en kg éq. CO₂ par tonne. Les quatre dernières correspondent aux points du DR2.

```text
Poteau       Marge    Bilan     Masse   Mécanique   Carbone   Total
Bois         148,9    −47,2       3         3          3        9
Acier         87,0   +2 211       2         1          1        4
Béton armé   142,0     +159       1         2          2        5
```

Les marges sont calculées avec les contraintes avant arrondi. Le classement global est **bois, béton armé, acier**.

**Contrôle du DR2.** Chaque colonne de notes contient une fois 1, 2 et 3. La somme des notes des trois matériaux doit donc valoir 18. Le résultat pour l’acier s’explique par la petite section du profilé étudié, qui conduit à la plus grande contrainte malgré sa limite élastique élevée.

### Q2.6

> [!INDICATION]
> Additionner les points sans pondération puis vérifier si le classement carbone change lorsqu’on passe d’une tonne de matériau à un poteau entier.

#### Solution

Le facteur carbone $b$ du DR1 est exprimé en kilogrammes équivalent CO₂ par tonne. Si la masse du poteau est fournie en kilogrammes, sa contribution pour le périmètre du DR1 vaut

$$
B_{\text{poteau}}=b\,\frac{m}{1\,000}.
$$

Le **bois lamellé-collé** obtient **9 points sur 9**, contre 5 pour le béton et 4 pour l’acier. Le poteau de 619,2 kg est le plus léger et présente la plus grande marge en compression. Son bilan carbone est le plus favorable, y compris à l’échelle du poteau. On trouve environ −29 kg éq. CO₂ pour le bois, +763 pour le béton et +1 666 pour l’acier. **Le choix du bureau d’étude est justifié** dans le modèle étudié.

## Partie 3 — Comment assurer efficacement le renouvellement d’air du bâtiment « CIME » ?

Le débit nécessaire dépend de la fréquentation. Le choix des caissons dépend ensuite du débit à fournir, de la vitesse d’air admissible et de la résistance des filtres au passage de l’air.

**Rappel de cours.** Un volume s’exprime en m³, un débit volumique en m³/h ou en m³/s. Lorsque plusieurs conduits fonctionnent en parallèle, le débit total est la somme de leurs débits. Dans un conduit, le débit est le produit de la section de passage par la vitesse moyenne du fluide.

### Q3.1

> [!INDICATION]
> Pour chaque configuration du DR3, former deux groupes d’occupants. Chercher dans le DT3 le débit individuel associé à chacun.

> [!INDICATION]
> Pour le tennis, retenir le cas le plus exigeant. Vérifier aussi ce qui change dans l’accueil du public lors d’une compétition internationale d’escalade.

#### Solution

On part des effectifs du DR3. Avec les 500 places en tribune, le public représente à lui seul $500\times18$, soit 9 000 m³/h. Pour une compétition internationale d’escalade, le nombre de spectateurs est multiplié par six.

Le DT3 prescrit 25 m³/h par sportif, remplaçants compris, et 18 m³/h par spectateur. Pour $n_j$ sportifs et $n_s$ spectateurs, le débit nécessaire en m³/h est

$$
Q=25n_j+18n_s.
$$

**DR3 — Débits d’air neuf en m³/h**

```text
Discipline     Sportifs   Débit joueurs   Public   Débit public    Total
Tennis double      4            100          500        9 000      9 100
Basket            17            425          500        9 000      9 425
Handball          14            350          500        9 000      9 350
Escalade           4            100        3 000       54 000     54 100
```

Les effectifs du DT3 comprennent 5 joueurs et 12 remplaçants au basket, 7 joueurs et 7 remplaçants au handball.

En simple, le tennis demanderait 9 050 m³/h. L’escalade avec les tribunes étendues impose le débit maximal. **Le débit d’air neuf retenu est de 54 100 m³/h.**

> [!PIEGE]
> Les quatre compétitions ont lieu à des moments différents dans le modèle du DR3. Additionner les lignes reviendrait à supposer qu’elles ont lieu simultanément, avec tous leurs publics réunis.

### Q3.2

> [!INDICATION]
> Distinguer le besoin lié aux personnes du débit que l’installation doit pouvoir assurer. Examiner la dernière ligne du catalogue DT4 pour établir une borne sur le nombre de modules.

#### Solution

Même avec deux exemplaires du plus grand modèle du catalogue, le débit serait limité à 40 000 m³/h.

Pour tenir compte des pertes de charge, le débit de dimensionnement est porté à 60 000 m³/h. Le plus grand modèle du DT4, le SIE20, fournit 20 000 m³/h.

$$
\begin{aligned}
n_{\min} &= \left\lceil\frac{Q_{\text{dimensionnement}}}{Q_{\text{max par caisson}}}\right\rceil\\
&= \left\lceil\frac{60\,000}{20\,000}\right\rceil\\
&= 3.
\end{aligned}
$$

Il faut donc **trois caissons SIE20 en parallèle**, de dimensions extérieures 2 556 × 940 × 605 mm chacun.

### Q3.3

> [!INDICATION]
> Tracer la face d’entrée d’un caisson. Repérer dans l’énoncé les deux dimensions de la section libre et le débit qui la traverse.

> [!INDICATION]
> Rendre compatibles les unités de temps du débit et de la vitesse avant de comparer le résultat à la colonne « Salle de sport » du DT5.

#### Solution

Le débit est réparti entre trois branches identiques. Le calcul pour une seule branche porte sur 20 000 m³/h, soit environ 5,56 m³/s. La profondeur du caisson suit la direction de l’air et n’entre donc pas dans le calcul de la section.

Dans un caisson, l’air traverse la section intérieure de largeur $l$ et de hauteur $h$. Le débit $Q_c$ en m³/h est divisé par 3 600 pour obtenir des m³/s.

$$
\begin{aligned}
S &= l h\\
&= 2{,}550\times0{,}935\ \mathrm{m^2}\\
&= 2{,}38425\ \mathrm{m^2}\\
v &= \frac{Q_c}{3\,600\,S}\\
&= \frac{20\,000}{3\,600\times2{,}38425}\ \mathrm{m/s}\\
&\approx 2{,}33\ \mathrm{m/s}.
\end{aligned}
$$

**La vitesse de 2,33 m/s est inférieure à la limite de 4 m/s** fixée par le DT5 pour une salle de sport. Aucune gêne sonore liée à une vitesse excessive de l’air n’est donc attendue pendant les rencontres.

> [!METHODE]
> La vitesse peut aussi se calculer pour l’installation entière. Il faut alors diviser le débit total par la somme des trois sections. Les deux méthodes donnent la même valeur.

### Q3.4

> [!INDICATION]
> Éliminer les références qui ne conviennent pas à la section ou au débit. Comparer ensuite la perte de charge des modèles restants.

> [!INDICATION]
> Parmi les choix encore possibles, utiliser le diamètre des poussières de magnésie pour départager les classes de filtration.

#### Solution

Les références de 1 250 mm de large ne traitent que 11 000 m³/h chacune. Il reste trois références de 2 550 mm compatibles avec le débit d’un caisson.

- Le filtre **A5** entraîne une perte de charge de 50 Pa. Son seuil de 10 µm est trop élevé pour la magnésie étudiée.
- Le filtre **A7** abaisse le seuil à 2,5 µm pour une perte de 85 Pa.
- Le filtre **UF7** descend à 1 µm au prix d’une perte de 120 Pa, au-delà de la limite admise.

On choisit le **filtre A7, classe PM2,5**, de dimensions 2 550 × 935 × 600 mm. Sa face correspond au passage d’air du caisson. Il admet 22 500 m³/h pour 20 000 m³/h demandés et sa perte de charge initiale de 85 Pa reste sous le plafond de 100 Pa.

D’après les seuils du DT6, ce choix permet de retenir la fraction de magnésie comprise entre 2,5 et 10 µm. **La rétention de toutes les particules de moins de 2,5 µm n’est pas établie.**

### Q3.5

> [!INDICATION]
> Reprendre les trois contraintes chiffrées de la partie et vérifier à quelle échelle s’applique chacune d’elles.

#### Solution

La **centrale de traitement de l’air (CTA) équipée de trois SIE20 et d’un filtre A7 par caisson** offre 60 000 m³/h pour un besoin maximal de 54 100 m³/h. Elle satisfait aux critères de débit, de vitesse d’air et de perte de charge initiale tout en filtrant une partie des poussières fines de magnésie.

La réserve de débit est de 5 900 m³/h pour la CTA. L’écart à la perte de charge limite est de 15 Pa par filtre neuf. Les trois filtres se trouvent dans des branches parallèles, si bien que l’air d’une branche n’en traverse qu’un.

## Partie 4 — Comment matérialiser sur l’aire multisports du bâtiment « CIME » un marquage au sol adapté au handisport ?

Sur un même sol, quatre tracés sont disponibles. Le matériel nécessaire dépend de la longueur de chaque tracé. Le programme doit ensuite garantir qu’une seule discipline est affichée.

**Rappel de cours.** Une puissance linéique en W/m permet de calculer la puissance d’une longueur de ruban. Côté commande, un bouton donne une information binaire. Le programme peut mémoriser un choix même après le relâchement du bouton.

### Q4.1

> [!INDICATION]
> Se placer successivement du point de vue du joueur qui cherche la limite du terrain et de la personne qui prépare la rencontre suivante.

#### Solution

Les rubans de diodes électroluminescentes (DEL) encastrés dans le sol permettent de **n’afficher que les lignes du sport sélectionné**. Les joueurs et le public identifient plus facilement les limites du terrain. La commande permet de changer rapidement de discipline et le revêtement diffuse la lumière sans éblouir les sportifs.

### Q4.2

> [!INDICATION]
> Classer les données des DT7 et DT8 selon ce qu’elles décrivent. Distinguer un mètre de ruban, un rouleau complet et un bloc d’alimentation.

> [!INDICATION]
> Calculer le nombre de DEL et la puissance sur la longueur posée. Réserver l’arrondi à l’entier supérieur aux quantités de matériel à prévoir.

#### Solution

**Exemple du foot fauteuil.** Il faut 156 m. Trente et un rouleaux en fournissent 155. Le mètre manquant est découpé dans un rouleau supplémentaire. Seuls les 156 m posés consomment de l’énergie. À 8 W/m, la charge est de 1 248 W. Trois blocs de 400 W ne fourniraient que 1 200 W. Il en faut donc quatre.

Le DT7 donne 320 DEL par mètre et 8 W par mètre. Les rubans de 5 m se découpent tous les 5 cm. Le DT8 donne une puissance nominale de 400 W par bloc de 24 V. On obtient les quantités suivantes pour une longueur $L$ en mètres.

$$
\begin{aligned}
N_{\text{DEL}} &= 320L\\
n_{\text{rubans entiers à prévoir}} &= \left\lceil L/5\right\rceil\\
P &= 8L\ \mathrm{W}\\
n_{\text{blocs}} &= \left\lceil P/(400\ \mathrm{W})\right\rceil.
\end{aligned}
$$

**DR4 — Dimensionnement de chaque tracé séparément**

```text
Sport      Longueur     DEL      Rubans de 5 m      Puissance   Blocs
                (m)   posées    utilisés  entiers          (W)   24 V
Foot            156   49 920      31,2       32          1 248      4
Basket          258   82 560      51,6       52          2 064      6
Hand            217   69 440      43,4       44          1 736      5
Tennis          147   47 040      29,4       30          1 176      3
```

La colonne « utilisés » indique l’équivalent de la longueur posée en rubans de 5 m. La colonne « entiers » donne le nombre de rouleaux à prévoir avant découpe. Il faut respectivement **4, 6, 5 et 3 blocs**.

**Vérification du courant.** La fiche DT8 indique aussi 16,5 A au secondaire. À 24 V, cette valeur correspond à 396 W par bloc. Les mêmes nombres de blocs conviennent aux quatre sports si les charges sont bien réparties. Pour le tennis, on peut par exemple partager les 147 m en trois sections de 49 m. Chaque bloc fournit alors 392 W, soit environ 16,33 A.

### Q4.3

> [!INDICATION]
> Sur le DT10, partir du nœud « Sortie Stop ». Repérer le potentiel qui lui est imposé lorsque le contact est ouvert puis lorsqu’il est fermé.

#### Solution

Bouton relâché, le courant d’entrée du microcontrôleur est négligeable. La chute de tension dans la résistance de rappel de 10 kΩ du DT10 est donc pratiquement nulle et la sortie reste à +5 V. À l’appui, le contact relie la sortie à la masse.

- **Bouton relâché.** La tension $V_{\text{Stop}}$ vaut **5 V** et le niveau logique $NL_{\text{Stop}}$ vaut **1**.
- **Bouton appuyé.** La tension $V_{\text{Stop}}$ vaut **0 V** et le niveau logique $NL_{\text{Stop}}$ vaut **0**.

La commande Stop est **active au niveau bas**.

> [!PIEGE]
> Le mot « appuyé » décrit un état mécanique. Le niveau logique associé se déduit du câblage. Ici, l’appui correspond à un front descendant.

### Q4.4

> [!INDICATION]
> Donner un sens aux deux valeurs de la variable temporaire X. Repérer ensuite où reviennent les flèches après un test négatif ou après une sélection.

> [!INDICATION]
> Suivre séparément les actions du programme principal et celles déclenchées par le bouton Stop. Distinguer les voyants du pupitre des rubans du sol.

#### Solution

Dans le premier losange vide du DR5, inscrire `X = 0 ?`. Les quatre losanges suivants se parcourent de gauche à droite. Une réponse négative conduit au sport suivant et une réponse positive déclenche les actions de la branche choisie. Sous chaque case préremplie d’allumage du voyant, inscrire l’allumage des rubans du sport choisi, puis `X ← 1`. Dans l’algorigramme d’interruption, les deux cases vides reçoivent l’extinction des rubans et `X ← 0`.

Les deux algorigrammes du DR5 se complètent comme suit, dans l’ordre des tests du DT11.

```text
Programme principal
  Éteindre les rubans de toutes les aires
  X ← 0
  Autoriser les interruptions externes
  Tant que vrai
    Tant que X = 0
      Si BP Foot appuyé
        Allumer la DEL Foot
        Allumer les rubans DEL du foot fauteuil
        X ← 1
      Sinon si BP Basket appuyé
        Allumer la DEL Basket
        Allumer les rubans DEL du basket fauteuil
        X ← 1
      Sinon si BP Hand appuyé
        Allumer la DEL Hand
        Allumer les rubans DEL du hand fauteuil
        X ← 1
      Sinon si BP Tennis appuyé
        Allumer la DEL Tennis
        Allumer les rubans DEL du tennis fauteuil
        X ← 1
      Fin si
    Fin tant que
  Fin tant que
```

```text
Interruption sur appui de BP Stop
  Éteindre toutes les DEL du pupitre
  Éteindre les rubans de toutes les aires
  X ← 0
  Revenir au programme principal
```

**Une sélection verrouille le tracé jusqu’à l’appui sur Stop.** Sans appui sur un bouton de sport, le programme recommence les tests.

**Essai sur le papier.** Un appui sur Basket allume le voyant et le tracé de basket, puis X passe à 1. Un appui sur Tennis seul n’a alors aucun effet. L’interruption Stop éteint les voyants et les rubans et libère la sélection. Un nouvel appui sur Tennis est pris en compte. Si plusieurs boutons de sport sont pressés ensemble lorsque X vaut 0, le premier test positif dans l’ordre du DT11 l’emporte.

### Q4.5

> [!INDICATION]
> Reprendre le quotient qui donne le nombre de blocs et examiner sur quelles grandeurs le concepteur peut agir. Chercher aussi une interface qui permette de voir le tracé avant de le sélectionner.

#### Solution

Pour diminuer le nombre de blocs, on peut **augmenter la puissance disponible par bloc à 24 V**, ce qui suppose de changer de gamme puisque le constructeur du DT8 s’arrête à 400 W. À gamme inchangée, on peut diminuer la puissance linéique des rubans à éclairement suffisant.

Un **écran tactile** affichant un aperçu du terrain, le sport sélectionné et une commande d’extinction permettrait de piloter le plancher.

Pour le basket, cinq blocs de 400 W laissent un déficit nominal de 64 W. Avec cinq blocs à 24 V limités chacun à 16,5 A, la puissance réellement disponible serait de 1 980 W. Il faudrait alors économiser au moins 84 W sur les 2 064 W du tracé.

## Partie 5 — Comment le réseau informatique contribue au fonctionnement des différents systèmes pluritechnologiques du bâtiment « CIME » ?

Les postes de travail, les équipements de vidéosurveillance et les automates partagent le réseau Ethernet du CIME. Leurs adresses et leurs masques permettent de prévoir quelles machines communiquent directement.

**Rappel de cours.** Une adresse IPv4 comporte 32 bits. Dans la notation `/24`, les 24 premiers bits identifient le réseau. Les bits restants distinguent les interfaces. L’adresse MAC identifie une interface dans la trame Ethernet et occupe six octets.

### Q5.1

> [!INDICATION]
> Écrire le masque en binaire ou repérer ses octets à 255. Déterminer quels octets doivent être communs et lesquels doivent varier.

#### Solution

Le sous-réseau `172.16.3.0/24` a pour masque `255.255.255.0`. On conserve les trois premiers octets et on attribue un dernier octet distinct compris entre 1 et 254 à chacun des six équipements.

```text
Équipement                                Adresse IPv4 proposée
Automate de traitement de l’air           172.16.3.10
Automate de chauffage                     172.16.3.20
Automate du plancher lumineux             172.16.3.30
Automate d’éclairage                      172.16.3.40
Automate de contrôle d’accès              172.16.3.50
Console de supervision des automates      172.16.3.60
```

> [!METHODE]
> Un plan d’adressage espacé, par exemple de dix en dix, facilite l’ajout d’équipements. Les adresses laissées entre deux appareils restent utilisables.

### Q5.2

> [!INDICATION]
> Compter d’abord toutes les configurations du champ hôte. Écarter les deux valeurs réservées avant de compter le matériel déjà adressé.

#### Solution

Le masque laisse un octet aux hôtes. Chaque bit de cet octet admet deux valeurs indépendamment des autres.

Les 8 bits de la partie hôte donnent 256 combinaisons. On retire l’adresse du réseau `172.16.3.0`, celle de diffusion `172.16.3.255` et les six adresses affectées.

$$
\begin{aligned}
N_{\text{libres}} &= 2^{32-24}-2-N_{\text{affectées}}\\
&= 256-2-6\\
&= 248.
\end{aligned}
$$

Il reste **248 adresses IPv4 disponibles**.

### Q5.3

> [!INDICATION]
> Relever dans le DT12 l’adresse d’une caméra. Utiliser les bits du masque pour conserver le préfixe, puis former les deux valeurs extrêmes de la partie hôte.

#### Solution

Un ET logique avec 1 conserve le bit considéré. Un ET avec 0 donne 0. Les bits à 1 du masque sélectionnent donc la partie réseau.

La caméra de l’accueil a l’adresse `172.16.2.1`. Un ET logique bit à bit avec le masque donne l’adresse du réseau de sécurité.

```text
Adresse    10101100.00010000.00000010.00000001
Masque     11111111.11111111.11111111.00000000
ET         10101100.00010000.00000010.00000000
```

Le réseau est **`172.16.2.0/24`**. En mettant les huit bits de la partie hôte à 1, on obtient l’adresse de diffusion **`172.16.2.255`**.

Un contrôle est possible avec le serveur vidéo `172.16.2.200`. Son dernier octet est différent de celui de la caméra. Appliquer le même masque efface cette différence et ramène au même réseau.

### Q5.4

> [!INDICATION]
> Commencer par identifier le sens de la requête. Reporter ensuite les positions des champs source du synoptique DT13 sur la capture hexadécimale.

> [!INDICATION]
> Une ligne complète de la capture contient seize octets. Pour la conversion en décimal, traiter séparément chaque paire de chiffres hexadécimaux.

#### Solution

Dans une ligne du relevé, la première valeur à gauche indique la position du premier octet. Les colonnes sont numérotées de 0 à F. Ainsi, l’octet de la ligne `0010` et de la colonne A occupe la position `001A`.

Le technicien émet la requête ICMP. On relève donc les adresses **source** de la trame du DT13.

- Les six octets de `0006` à `000B` donnent l’adresse MAC **`54-BF-64-87-72-97`**.
- Les quatre octets de `001A` à `001D` donnent l’adresse IPv4 hexadécimale **`AC-10-01-0A`**.

En base 16, `AC` représente $10\times16+12$, soit 172. Les trois octets suivants valent respectivement 16, 1 et 10. L’ordinateur du technicien a donc pour adresse IPv4 **`172.16.1.10`**.

> [!PIEGE]
> Les six premiers octets Ethernet donnent la destination. Les prendre pour l’adresse du technicien reviendrait à lire l’adresse de l’imprimante. Pour l’IPv4, le champ source apparaît au contraire avant la destination.

### Q5.5

> [!INDICATION]
> Associer un préfixe à chaque ligne et à chaque colonne du DR6. Chercher dans le rapport d’expertise si un équipement assure le passage d’un réseau IP à l’autre.

#### Solution

L’imprimante et le poste d’accueil relèvent du réseau `172.16.1.0/24`. Le serveur de stockage et la console vidéo appartiennent à `172.16.2.0/24`. L’automate d’éclairage et sa console relèvent de `172.16.3.0/24`. Ces couples donnent les trois cases de la diagonale.

Les trois sous-réseaux en `/24` partagent un segment Ethernet. En l’absence de routage entre eux, seules les machines d’un même sous-réseau communiquent directement en IPv4.

**DR6 — Matrice de communication locale**

```text
Équipement                Ordinateur     Console     Console des
                          de l’accueil   vidéo       automates
Imprimante                    OUI          NON           NON
Serveur de stockage vidéo     NON          OUI           NON
Automate d’éclairage          NON          NON           OUI
```

La ligne supplémentaire « Passerelle Internet » du DR6 corrigé indique **OUI / OUI / OUI**. Cette ligne suppose un accès configuré pour les trois sous-réseaux. L’adresse `172.16.0.254/16` figurant sur le DT12 est extérieure aux trois préfixes `/24` des postes. Son seul masque ne suffit donc pas à établir cette accessibilité.

> [!METHODE]
> Pour chaque poste émetteur, appliquer **son propre masque** aux deux adresses. Si les préfixes diffèrent, rechercher une route. Un commutateur qui relie les câbles assure la circulation des trames Ethernet et ne réalise pas, à lui seul, le routage IP.

## Partie spécifique — Systèmes d’information et numérique (8 points)

Les documents techniques de spécialité (DTS) décrivent la chaîne d’information. Les documents réponses de spécialité (DRS) fournissent les supports à compléter.

## Partie A — Comment élaborer une loi de commande permettant d’optimiser le confort thermique ?

Le régulateur exploite la température mesurée pour piloter le chauffage. Il enregistre la mesure et la consigne sur une carte microSD.

**Rappel de cours.** La sensibilité d’un capteur est la variation du signal de sortie par unité de variation de la grandeur mesurée. La résolution de la conversion est le plus petit pas du code. La précision de mesure dépend aussi des erreurs de tous les composants de la chaîne.

### QA.1

> [!INDICATION]
> Repérer le premier composant de la fonction « Acquérir » sur le DTS2. Dans sa fiche, distinguer la plage de fonctionnement, la précision et la pente de la caractéristique.

> [!INDICATION]
> Convertir la sensibilité en volts par degré avant de l’appliquer aux températures extrêmes.

#### Solution

Le capteur de la chaîne d’acquisition est le **LM35**. Les documents DTS1 et DTS2 précisent sa plage de mesure, sa précision et sa sensibilité.

- L’étendue de mesure va de **−50 °C à +150 °C**.
- La précision annoncée à 25 °C est **±0,5 °C**.
- La sensibilité vaut **10 mV/°C**, soit 0,010 V/°C.

La tension $V_{s1}$ en volts dépend de la température ambiante $T_{\mathrm{amb}}$ en degrés Celsius selon la loi

$$
\boxed{V_{s1}=0{,}010\,T_{\mathrm{amb}}}
$$

Aux deux extrémités de la plage, le capteur fournit respectivement **−0,500 V et +1,500 V**.

À 25 °C, la relation fournit 250 mV, conformément au point de contrôle indiqué dans la fiche du capteur.

### QA.2

> [!INDICATION]
> Sur le DRS1, commencer par les deux extrémités de l’axe des températures. Repérer dans les DTS2 et DTS3 le gain et le décalage appliqués à la première tension.

> [!INDICATION]
> Pour vérifier le tracé, rechercher les deux ordonnées à température nulle.

#### Solution

Deux points suffisent par droite. Le capteur couvre une plage de 2 V et le convertisseur une plage de 5 V. Le gain vaut donc $5/2$. À −50 °C, le décalage doit compenser la tension négative amplifiée.

On retrouve la relation des DTS2 et DTS3 pour les tensions en volts.

$$
\begin{aligned}
V_{s2} &= 2{,}5\,V_{s1}+1{,}25\\
&= 0{,}025\,T_{\mathrm{amb}}+1{,}25.
\end{aligned}
$$

**DRS1 — Points des deux droites à tracer**

```text
Température (°C)     −50       0      50     100     150
Vs1 (V)            −0,50    0,00    0,50    1,00    1,50
Vs2 (V)             0,00    1,25    2,50    3,75    5,00
```

On place la température en abscisse et les tensions en ordonnée. On relie les points pleins pour la sortie du capteur et les points creux pour la sortie de l’adaptateur.

```text
    V            ↑
  5,0            ┤                             ○  Vs2
                 │                           ○
  4,5            ┤                         ○
                 │                       ○
  4,0            ┤                     ○
                 │                   ○
  3,5            ┤                 ○
                 │               ○
  3,0            ┤             ○
                 │           ○
  2,5            ┤         ○
                 │       ○
  2,0            ┤     ○
                 │   ○
  1,5            ┤ ○                           ●  Vs1
                 ○                        ●
  1,0          ○ ┤                   ●
             ○   │              ●
  0,5      ○     ┤         ●
         ○       │    ●
  0,0  ○─────────●─────────┼─────────┼─────────┼──→ T (°C)
            ●    │
 -0,5  ●         ┤
      -50        0        50        100       150
```

**La droite du capteur passe par l’origine et celle de l’adaptateur couvre toute l’entrée de 0 à 5 V du convertisseur.**

**Contrôle du graphique.** Le milieu de la plage de températures est 50 °C. À cette abscisse, la deuxième droite doit passer par 2,50 V, au milieu de l’échelle du convertisseur.

### QA.3

> [!INDICATION]
> Lire la formule du quantum donnée dans l’énoncé. Repérer le nombre d’intervalles entre le premier et le dernier code et identifier la tension appliquée au CAN.

> [!INDICATION]
> Remplir d’abord les colonnes de tensions. Garder la partie entière du quotient avant de changer de base.

> [!INDICATION]
> Pour retrouver le pas en degrés, utiliser soit la plage de températures, soit la variation de la tension adaptée par degré.

#### Solution

Le convertisseur analogique-numérique (CAN) reçoit la tension de sortie de l’adaptateur. Sa référence vaut 5 V et ses codes sur 10 bits vont de 0 à 1 023. Avec la convention du sujet, son quantum vaut

$$
\begin{aligned}
q &= \frac{V_{\mathrm{ref}}}{2^n-1}\\
&= \frac{5\,000}{1\,023}\ \mathrm{mV}\\
&\approx 4{,}89\ \mathrm{mV}.
\end{aligned}
$$

On utilise le quantum non arrondi et la partie entière du quotient.

$$
N=\left\lfloor\frac{1\,023\,V_{s2}}{5}\right\rfloor
$$

**DRS2 — Conversion de la température**

```text
Tamb (°C)   Vs1 (V)   Vs2 (V)   N décimal   b9 … b0      N hexadécimal
     8        0,080     1,450      296      0100101000        128
    18        0,180     1,700      347      0101011011        15B
    23        0,230     1,825      373      0101110101        175
```

La plage de 200 °C est répartie sur 1 023 intervalles.

$$
\begin{aligned}
q_T &= \frac{T_{\max}-T_{\min}}{2^n-1}\\
&= \frac{150-(-50)}{1\,023}\ {}^\circ\mathrm{C}\\
&\approx 0{,}196\ {}^\circ\mathrm{C}.
\end{aligned}
$$

**Un pas de conversion vaut environ 0,2 °C. La résolution du CAN est suffisante pour le critère de ±0,5 °C.** La vérification de la précision globale demanderait aussi de tenir compte des erreurs du capteur et de l’adaptateur.

**Calcul détaillé à 18 °C.** On obtient successivement

$$
\begin{aligned}
V_{s1} &= 0{,}010\times18\ \mathrm{V}\\
&= 0{,}180\ \mathrm{V}\\
V_{s2} &= (2{,}5\times0{,}180+1{,}25)\ \mathrm{V}\\
&= 1{,}700\ \mathrm{V}\\
\frac{V_{s2}}{q} &= 347{,}82\\
N &= 347.
\end{aligned}
$$

On décompose 347 en puissances de deux.

$$
347=256+64+16+8+2+1
$$

Les bits de rang 8, 6, 4, 3, 1 et 0 valent donc 1. Pour lire l’hexadécimal, on complète à gauche jusqu’à un nombre entier de groupes de quatre bits. Le mot `0001 0101 1011` donne `1 5 B`. Seuls les dix bits attendus sont inscrits dans la colonne binaire.

> [!PIEGE]
> La partie entière de 347,82 vaut 347. Un arrondi au plus proche modifierait le code binaire et le code hexadécimal. À 23 °C, vérifier aussi que la tension du capteur dépasse celle obtenue à 18 °C.

### QA.4

> [!INDICATION]
> Localiser chaque température sur les courbes du DTS4. Distinguer le plateau de pleine puissance et le segment oblique.

> [!INDICATION]
> Sur le segment oblique, exprimer l’écart à la consigne comme une fraction de la largeur de bande. Lire ensuite l’échelle de sortie du convertisseur.

#### Solution

Le rapport cyclique est la fraction d’une période pendant laquelle la commande est au niveau haut.

La consigne est de 18 °C et la bande proportionnelle de 3 °C. Le chauffage est à pleine commande jusqu’à 15 °C. Entre 15 et 18 °C, le rapport cyclique du signal de modulation de largeur d’impulsion (MLI) décroît linéairement. Il est nul à partir de 18 °C. Dans la bande, les relations du DTS4 s’écrivent avec $\alpha$ exprimé entre 0 et 1.

$$
\begin{aligned}
\alpha &= \frac{T_{\mathrm{cons}}-T_{\mathrm{amb}}}{\mathrm{BP}}\\
V_{s6} &= 10\,\alpha\ \mathrm{V}.
\end{aligned}
$$

**DRS3 — Conversion MLI / tension**

```text
Température (°C)   Rapport cyclique de s3   Tension de s6 (V)
       14                100 %                   10
       16                 66,67 %                 6,67
       18                  0 %                    0
```

À 16 °C, la commande vaut exactement les deux tiers de sa valeur maximale.

À 1 000 Hz, la période dure 1 ms. À 16 °C, la durée à l’état haut est donc d’environ 0,667 ms par période.

> [!PIEGE]
> Le signal logique $s_3$ alterne entre 0 et 5 V. Le convertisseur produit sur $s_6$ une tension de commande continue pouvant atteindre 10 V. Utiliser la pleine échelle de la bonne sortie.

### QA.5

> [!INDICATION]
> Compter les quarts d’heure d’une journée puis d’une année. Sur le DTS5, identifier séparément la ligne des titres et une ligne de mesures.

> [!INDICATION]
> Déterminer quelle capacité s’applique à un fichier unique. Une fraction d’année ne peut pas compter comme une année complète.

#### Solution

Le DTS5 compte 43 caractères pour les titres et 26 pour un relevé, à raison d’un octet par caractère. Chaque ligne se termine par deux octets supplémentaires, un retour chariot et un saut de ligne.

Un enregistrement toutes les 15 minutes donne quatre enregistrements par heure. Le DTS5 indique un en-tête de 45 octets et des lignes de 28 octets, fins de ligne incluses. Pour une année de 365 jours, on obtient

$$
\begin{aligned}
N_{\text{an}} &= \frac{60}{15}\times24\times365\\
&= 35\,040\\
S_1 &= S_{\text{en-tête}}+N_{\text{an}}S_{\text{ligne}}\\
&= 45+35\,040\times28\\
&= 981\,165\ \text{octets}.
\end{aligned}
$$

Le fichier `températures.csv` contient donc **35 040 relevés et occupe 981 165 octets** à la fin de la première année. Le sujet limite un fichier FAT32 à 4 Go, même sur une carte de 8 Go. L’en-tête n’est écrit qu’une fois.

$$
\begin{aligned}
n_{\text{ans}} &= \left\lfloor\frac{S_{\max}-S_{\text{en-tête}}}{N_{\text{an}}S_{\text{ligne}}}\right\rfloor\\
&= \left\lfloor\frac{4\times10^9-45}{35\,040\times28}\right\rfloor\\
&= 4\,076.
\end{aligned}
$$

La limite de taille autorise théoriquement **4 076 années complètes** de 365 jours.

**Contrôle de la dernière année.** Les données ajoutent 981 120 octets par an après l’écriture des titres. On vérifie que la limite se situe bien entre deux durées entières.

- Après **4 076 ans**, les 3 999 045 165 octets tiennent dans le fichier.
- Après **4 077 ans**, les 4 000 026 285 octets dépasseraient la limite.

Cette estimation décrit la capacité de stockage théorique. La durée de vie de la carte n’intervient pas dans ce calcul.

### QA.6

> [!INDICATION]
> Sur le DTS6, regarder à la fois la température et la puissance après la phase initiale de montée en température.

> [!INDICATION]
> Comparer l’amplitude des oscillations et l’écart final à la consigne. Quelle commande reste disponible pour compenser les pertes lorsque la température se stabilise ?

#### Solution

Dans chaque cas, on chauffe d’abord à pleine puissance. La différence apparaît à l’approche de la consigne. L’inertie thermique de la salle fait que la température peut encore monter après la coupure du chauffage.

D’après le DTS6, la régulation tout ou rien commute entre 0 et 100 % de puissance. La température oscille entre **17 et 19 °C** autour des 18 °C demandés.

En régulation proportionnelle, la puissance diminue progressivement dès 15 °C et se stabilise vers 10 %. L’écart statique est de 0,3 °C, soit une température stabilisée de **17,7 °C**. Cette puissance résiduelle compense les pertes thermiques du bâtiment.

**La régulation proportionnelle améliore le confort en limitant les fluctuations et les commutations.** Elle demande un réglage de la bande proportionnelle et laisse subsister un petit écart à la consigne. Une action intégrale permettrait de le résorber.

**Lien avec le DRS3.** Dans la bande de 3 °C, un écart résiduel de 0,3 °C correspond à un dixième de la pleine commande. On retrouve les 10 % lus sur la courbe de puissance du DTS6. À la consigne exacte, le régulateur proportionnel étudié ne fournirait plus de chaleur.

## Partie B — Comment mettre en œuvre un système de communication fiable pour avertir le service maintenance d’une défaillance technique ?

Une entrée du microcontrôleur signale le défaut de la CTA. La carte envoie des caractères au terminal GSM par une liaison série. Le terminal prend ensuite en charge la transmission radio du SMS.

**Rappel de cours.** Un même mot binaire peut être représenté par des tensions différentes suivant l’interface. En transmission asynchrone, chaque caractère est encadré par des bits de départ et d’arrêt. Sur la liaison radio étudiée, le niveau binaire pilote la fréquence de la porteuse.

### QB.1

> [!INDICATION]
> Séparer sur le DTS7 les caractéristiques radio de celles du connecteur de données. Repérer de quel côté du convertisseur se trouvent TX3 et RX2.

#### Solution

La classe 4 est indiquée pour EGSM900 et la classe 1 pour GSM1800. La puissance en watts figure entre parenthèses à côté de la classe.

Le DTS7 indique que le terminal Siemens TC35i est un appareil GSM bibande.

- Sur la bande **900 MHz**, la puissance de sortie est de **2 W**.
- Sur la bande **1 800 MHz**, elle est de **1 W**.

Le microcontrôleur pilote le terminal par **commandes AT**. Les signaux TX3 et RX2 du terminal utilisent une **liaison série asynchrone RS-232**.

Le terme « asynchrone » signifie ici que les deux extrémités utilisent un débit convenu et se synchronisent sur le début de chaque caractère, sans ligne d’horloge commune.

### QB.2

> [!INDICATION]
> Dans le DTS8, associer les verbes « interroger », « paramétrer » et « envoyer » aux descriptions des commandes. Distinguer le format de présentation du SMS et le codage de ses caractères.

#### Solution

- **État de la SIM et saisie du PIN.** La commande `AT+CPIN?` interroge la carte. Si elle réclame le PIN, `AT+CPIN="1234"` lui fournit le code d’exemple du DTS11.
- **Format du SMS.** La commande `AT+CMGF=1` sélectionne le mode texte.
- **Jeu de caractères.** La commande `AT+CSCS="GSM"` sélectionne l’alphabet GSM. Le DTS11 omet les guillemets autour du paramètre chaîne `"GSM"`.
- **Envoi du SMS.** La commande `AT+CMGS="+33XXXXXXXXX"` indique le destinataire. Elle est suivie du texte du message puis de la validation par Ctrl+Z.

Les `X` représentent les chiffres du numéro du destinataire.

La terminaison `?` sert à demander un état pour la commande de la carte SIM. Dans les commandes de paramétrage, le signe `=` permet d’indiquer la valeur à choisir. Le DTS11 donne les valeurs utilisées dans le programme.

### QB.3

> [!INDICATION]
> Recopier les codes ASCII des deux lettres à partir du DTS9. Sur la trame type du DTS10, vérifier lequel des bits de données sort en premier.

> [!INDICATION]
> Construire une seule ligne de bits, départ et arrêt compris. Traduire ensuite chaque case avec les deux correspondances tension-niveau du DTS7.

> [!INDICATION]
> Pour calculer le temps écoulé, compter tous les bits transmis sur le fil, y compris ceux qui encadrent chaque caractère.

#### Solution

Les bits à 1 de A occupent les rangs 0 et 6. Pour T, ce sont les rangs 2, 4 et 6. On peut donc placer ces niveaux hauts directement sous les indices correspondants de la trame UART.

En ASCII, A se code `41` en hexadécimal et T se code `54`. La liaison envoie le bit de poids faible en premier, avec un bit de départ à 0, huit bits de données, aucune parité et un bit d’arrêt à 1.

```text
Caractère   Octet de b7 à b0    Départ   Données de b0 à b7    Arrêt
    A          01000001            0         10000010            1
    T          01010100            0         00101010            1
```

**DRS4 — Chronogramme de la commande AT**

Chaque case dure un temps de bit. R désigne le repos, D le départ, 0 à 7 les indices des bits de données et F le bit d’arrêt. Les deux trames se suivent sans intervalle supplémentaire.

```text
             ┌───────────── A ─────────────┬───────────── T ─────────────┐
Champ      R  D  0  1  2  3  4  5  6  7  F  D  0  1  2  3  4  5  6  7  F  R
Bit        1  0  1  0  0  0  0  0  1  0  1  0  0  0  1  0  1  0  1  0  1  1
TX1  5 V  ───┐  ┌──┐              ┌──┐  ┌──┐        ┌──┐  ┌──┐  ┌──┐  ┌─────
     0 V     └──┘  └──────────────┘  └──┘  └────────┘  └──┘  └──┘  └──┘

TX2 +10 V    ┌──┐  ┌──────────────┐  ┌──┐  ┌────────┐  ┌──┐  ┌──┐  ┌──┐
    -10 V ───┘  └──┘              └──┘  └──┘        └──┘  └──┘  └──┘  └─────
```

Sur TX1, les valeurs logiques 0 et 1 correspondent à 0 V et 5 V. Sur TX2, elles correspondent respectivement à +10 V et −10 V. Avec le débit $D=9\,600\ \mathrm{bit/s}$, les durées sont

$$
\begin{aligned}
\Delta t_{\text{bit}} &= \frac{1}{D}\\
&\approx 104{,}17\ \mathrm{\mu s}\\
\Delta t_{\text{trame A}} &= \frac{1+8+1}{D}\\
&\approx 1{,}042\ \mathrm{ms}\\
\Delta t_{\text{AT}} &= \frac{2\times10}{D}\\
&\approx 2{,}083\ \mathrm{ms}.
\end{aligned}
$$

**La transmission des deux seuls caractères A et T dure environ 2,08 ms.**

> [!METHODE]
> Contrôler le début du tracé en lisant la première transition. Au repos, TX1 est à 5 V et TX2 à −10 V. Le bit de départ du caractère A fait descendre TX1 et monter TX2. Les instants de transition restent communs aux deux courbes.

> [!PIEGE]
> Le DTS10 montre un exemple général avec parité. Retenir ici la configuration de la question. La durée étudiée s’arrête au bit d’arrêt de T, avant tout caractère de fin de ligne qu’une fonction d’affichage pourrait ajouter.

### QB.4

> [!INDICATION]
> Recopier le niveau de la séquence originale dans chaque intervalle du DRS5. Sur une seconde ligne, décaler cette suite d’une colonne vers la droite.

> [!INDICATION]
> Construire le XOR colonne par colonne. Sur le dessin de l’énoncé, comparer le nombre d’alternances de la porteuse dans deux créneaux de niveaux modifiés différents.

#### Solution

Un OU exclusif compare deux bits. Les couples 00 et 11 produisent 0, les couples 01 et 10 produisent 1. Le bit précédent doit toujours être pris dans la séquence originale.

Pour le tracé du DRS5, on note $b_i$ le bit original du créneau $i$. Le niveau initial avant le premier créneau est 0. Seuls les changements de niveau donnent 1.

$$
x_i=b_i\oplus b_{i-1}
$$

**DRS5 — Séquence et tracé de la porteuse, de gauche à droite**

```text
Créneau        1    2    3    4    5    6    7    8    9   10   11
Bit original   0    1    1    0    1    0    0    1    1    0    1
Bit précédent  0    0    1    1    0    1    0    0    1    1    0
Après XOR      0    1    0    1    1    1    0    1    0    1    1
XOR      1        ┌────┐    ┌──────────────┐    ┌────┐    ┌─────────
         0   ─────┘    └────┘              └────┘    └────┘
Arches GMSK    ∪    ∩∪   ∩    ∪∩   ∪∩   ∪∩   ∪    ∩∪   ∩    ∪∩   ∪∩
```

La séquence modifiée est **`01011101011`**. Dans le modèle graphique du sujet, `∩` représente une demi-sinusoïde positive et `∪` une demi-sinusoïde négative. Sur chaque créneau, on trace **une demi-période pour 0, une période pour 1**, à amplitude constante. Le signal part de zéro vers le minimum et les arches se raccordent sans saut de phase.

**Lecture des trois premiers créneaux.** Le premier 0 prolonge le niveau initial. On trace une arche négative. Le passage à 1 donne un créneau rapide avec une arche positive et une négative. Le maintien à 1 donne ensuite un créneau lent avec une seule arche positive. On poursuit en alternant systématiquement le signe des arches.

> [!METHODE]
> Tracer d’abord les passages par zéro sur les séparations des bits. Dans les créneaux rapides seulement, ajouter un passage par zéro au milieu. Il reste à joindre ces points par des demi-sinusoïdes de même amplitude.

### QB.5

> [!INDICATION]
> Dans le DTS11, isoler les commandes effectuées une seule fois au démarrage et celles conditionnées par la détection d’un défaut. Les reporter dans les deux fonctions du DRS6.

> [!INDICATION]
> Distinguer une chaîne C++ contenant des guillemets de l’octet unique qui termine un SMS.

#### Solution

La fonction fournie `updateTC35iSerial()` attend 100 ms avant de relayer les caractères entre le moniteur série et le terminal. On conserve les appels placés entre les commandes.

Les sept cases grisées du DRS6 sont les arguments des appels ci-dessous. Le numéro est représenté par le gabarit du DTS11.

Dans `setup()`, on complète les quatre commandes qui suivent l’initialisation des deux ports à 9 600 bit/s.

```cpp
TC35iSerial.println("AT");
updateTC35iSerial();
TC35iSerial.println("AT+CPIN=\"1234\"");
updateTC35iSerial();
delay(4000);
TC35iSerial.println("AT+CMGF=1");
updateTC35iSerial();
TC35iSerial.println("AT+CSCS=\"GSM\"");
updateTC35iSerial();
```

Dans `loop()`, lorsque la lecture de D4 indique un défaut (`stateDefaultCTA == 1`), les trois appels à compléter se placent après la remise à zéro de la variable.

```cpp
TC35iSerial.println("AT+CMGS=\"+33XXXXXXXXX\"");
updateTC35iSerial();
TC35iSerial.println("Dysfonctionnement de la centrale de traitement de l'air");
updateTC35iSerial();
TC35iSerial.write(26);
updateTC35iSerial();
```

Les guillemets échappés délimitent le PIN, le jeu de caractères et le numéro dans les commandes transmises. **L’octet de valeur décimale 26 représente Ctrl+Z et valide l’envoi du SMS.**

> [!PIEGE]
> Dans une chaîne C++, `\"` produit un guillemet à l’intérieur du texte envoyé. La fonction `write(26)` envoie un octet. L’expression `println("26")` enverrait les deux chiffres du nombre suivis d’une fin de ligne.

Un défaut maintenu sur D4 peut être lu de nouveau à l’itération suivante, car la remise à zéro ne porte que sur la variable locale. Pour ne prévenir la maintenance qu’une fois par panne, une amélioration serait de mémoriser le défaut déjà signalé jusqu’au retour à la normale.

### QB.6

> [!INDICATION]
> Imaginer qu’un bit de données change de valeur alors que le début et la fin du caractère restent corrects. Quel contrôle pourrait signaler cette erreur ?

> [!INDICATION]
> Distinguer la réception de la commande par le modem et l’arrivée de l’alerte sur le téléphone du responsable.

#### Solution

Une inversion du bit de rang 0 dans le code hexadécimal `41` du caractère A donne `40`. Le modem reçoit alors le caractère `@` et la commande change.

La liaison à 9 600 bit/s est configurée en **8N1**, sans bit de parité ni contrôle de flux. Une inversion d’un bit de données peut laisser le départ et l’arrêt corrects et modifier la commande ou le message sans être détectée.

**Une fiabilité accrue est souhaitable** pour que la maintenance soit prévenue d’une panne de CTA. Si les deux extrémités le permettent, on peut activer la même parité paire ou impaire sur chacune. Elle détecte un nombre impair d’inversions dans le mot protégé, sans corriger les erreurs. Le microcontrôleur peut aussi vérifier les réponses du terminal et prévoir une nouvelle tentative en cas d’échec signalé.

**Portée du contrôle.** En parité paire, le bit ajouté rend pair le nombre total de bits à 1. Une inversion unique rend ce nombre impair. Deux inversions peuvent passer inaperçues. Enfin, une réponse positive du modem concerne le traitement de la commande. Pour suivre l’acheminement jusqu’au téléphone, on pourrait exploiter un accusé de réception du SMS.

## Bilan

**Comparer deux solutions à service égal.** Fixer d’abord le service demandé, comme le trajet de 91 voyageurs ou la reprise d’une charge par un poteau de 12 m. Éliminer les solutions incompatibles avec une exigence puis classer les autres en précisant les critères. Les vans gagnent sur le coût et les émissions directes, les cars sur l’énergie primaire. Pour le poteau, les trois critères du DR2 placent le bois en tête.

**Dimensionner avec les bonnes unités.** L’installation de ventilation est étudiée à deux échelles, 60 000 m³/h pour la CTA et 20 000 m³/h par caisson. Le même raisonnement vaut pour les mètres de ruban réellement posés et les blocs entiers à installer. Arrondir au-dessus pour garantir une capacité et au-dessous pour compter des années complètes de stockage.

**Suivre l’information.** Un masque précise la partie réseau d’une adresse. Une caractéristique affine convertit la température en tension. Un CAN transforme cette tension en un entier. Pour les signaux série, reconstruire successivement l’octet, l’ordre de transmission, les bits d’encadrement et la tension sur chaque fil.

**Pour s’entraîner**, refaire sans le tableau les conversions à 18 °C et le chronogramme de T. Vérifier ensuite que l’on retrouve le code `15B` sur le DRS2 et dix temps de bit sur le DRS4. Les deux exercices font travailler les mêmes puissances de deux avec des ordres de lecture différents.
