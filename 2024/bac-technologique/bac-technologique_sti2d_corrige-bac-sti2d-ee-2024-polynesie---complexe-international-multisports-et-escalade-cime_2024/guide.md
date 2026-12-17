# Bac technologique STI2D EE, Polynésie 2024 — Complexe international multisports et escalade (CIME) · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1dad8ce21c561bc26b8f82989b2c5022d86cf2c9#diff-9fdd1f51b8d5e0b3e707564a1c41bb999fa468509cce72290b89a902a5eb65fa) |

## Présentation du sujet

Le Complexe International Multisports et Escalade (CIME) accueille dans l’Aube des sportifs de haut niveau et des pratiquants de handisport. Au fil des **42 questions** de cette épreuve de 4 h, il faut justifier les choix des concepteurs à partir de mesures, de simulations et d’exigences chiffrées.

- **Partie commune (12 points, 2 h 30).** Comparer deux transports, choisir un matériau, dimensionner la ventilation et les rubans lumineux, vérifier les communications.
- **Énergies et environnement (8 points, 1 h 30).** Vérifier l’autonomie d’un fauteuil de foot, choisir ses motoréducteurs, régler le hacheur et évaluer la durée de recharge.

**Organisation de la copie.** Les deux volets sont indépendants et se traitent sur des copies séparées. On peut commencer par l’un ou par l’autre. Prévoir dans chaque volet quelques minutes pour vérifier les documents réponses (DR1 à DR6 puis DRS1 et DRS2). Les lectures de tableaux en 2.1, 3.2 et B.1 ainsi que le calcul de capacité en C.1 permettent d’avancer même si une étude précédente est restée inachevée.

**Difficulté principale.** Le périmètre des calculs change souvent. On passe d’un véhicule à toute une délégation, d’un caisson à toute une centrale, puis d’un moteur aux deux roues motrices. Pour chaque valeur, noter sur le brouillon l’objet concerné, l’unité et, pour une énergie, la durée ou la distance retenue. Conserver les valeurs non arrondies jusqu’à la dernière opération.

## Partie commune (12 points)

## Partie 1 — Comment le complexe sportif « CIME » s’inscrit-il dans une démarche de développement durable ?

On cherche à transporter les 91 membres d’une délégation de Troyes au Bourget, sur 186 km. Une comparaison équitable exige que la totalité du groupe arrive à destination dans chaque scénario.

**Rappel de cours.** L’énergie finale est celle que reçoit l’utilisateur. L’énergie primaire est prélevée avant les transformations. Si la transformation a un rendement inférieur à 1, il faut fournir davantage d’énergie en amont pour obtenir la quantité voulue en aval.

### Q1.1
> [!INDICATION]
> Relier trois éléments de la mise en situation à leurs effets sur les ressources, les personnes et l’activité du territoire.

#### Solution
- **Environnement.** Les circuits courts d’approvisionnement en matériaux limitent les distances de transport et les émissions de CO₂ du chantier.
- **Société.** L’aire multisports adaptée au handisport et les 50 places accessibles en tribune facilitent l’accueil des sportifs et des spectateurs à mobilité réduite.
- **Économie.** Les stages et les compétitions amènent des équipes et du public qui font travailler les hôtels et les restaurants de l’Aube.

> [!METHODE]
> Pour chaque pilier, associer une décision concrète du projet à une conséquence observable. Le nombre de places adaptées vient de la présentation du bâtiment et le DT1 précise à quels publics le projet s’adresse.

### Q1.2
> [!INDICATION]
> Les deux consommations sont données pour 100 km. Calculer d’abord combien de fois cette distance est parcourue.

#### Solution
Pour une consommation $c_{100}$ aux 100 km, la quantité utilisée sur la distance $d$ en kilomètres vaut

$$Q=c_{100}\frac{d}{100}.$$

Pour **un car**, le volume de gazole est

$$V_{\mathrm{car}}=30{,}5\times\frac{186}{100}\ \mathrm{L}.$$

$$\boxed{V_{\mathrm{car}}=56{,}73\ \mathrm{L}}$$

Pour **un van**, l’énergie électrique consommée est

$$E_{\mathrm{van}}=20{,}8\times\frac{186}{100}\ \mathrm{kWh}.$$

$$\boxed{E_{\mathrm{van}}=38{,}688\ \mathrm{kWh}}$$

Le coefficient de proportionnalité est 1,86 dans les deux cas. Le résultat du van s’arrondit à **38,69 kWh** au centième. La troisième décimale est utile pour calculer la facture de plusieurs véhicules.

### Q1.3
> [!INDICATION]
> Chercher le nombre entier de véhicules qui permet de transporter tout le groupe.

> [!INDICATION]
> Multiplier la consommation d’un véhicule par le prix de son unité d’énergie et par l’effectif de la flotte.

#### Solution
Pour $N$ personnes et $p$ places par véhicule, le nombre minimal de véhicules est

$$n=\left\lceil\frac{N}{p}\right\rceil.$$

- Le quotient $91/61$ vaut environ 1,49. Il faut **2 cars** de 61 places.
- Le quotient $91/7$ vaut exactement 13. Il faut **13 vans** de 7 places.

On multiplie la consommation d’un véhicule par le nombre de véhicules, puis par le tarif applicable (1,90 €/L ou 0,2062 €/kWh).

$$C_{\mathrm{cars}}=2\times56{,}73\times1{,}90\ \text{euros}.$$

$$\boxed{C_{\mathrm{cars}}\approx215{,}57\ \text{euros}}$$

$$C_{\mathrm{vans}}=13\times38{,}688\times0{,}2062\ \text{euros}.$$

$$\boxed{C_{\mathrm{vans}}\approx103{,}71\ \text{euros}}$$

> [!PIEGE]
> L’arrondi à l’entier supérieur concerne les véhicules. Pour l’argent, arrondir au centime le montant total. Un car à moitié occupé effectue lui aussi les 186 km.

### Q1.4
> [!INDICATION]
> Suivre la transformation depuis l’énergie primaire jusqu’au gazole dans le réservoir.

> [!INDICATION]
> Écrire le rendement de raffinage comme un quotient. Repérer ensuite le nombre de places auquel rapporter l’énergie d’un véhicule plein.

#### Solution
Le gazole consommé sur 1 km contient $0{,}305\times9{,}82$ kWh, soit 2,9951 kWh d’énergie finale. Le rendement de la raffinerie vérifie

$$\eta=\frac{E_{\mathrm{finale}}}{E_{\mathrm{primaire}}}.$$

Pour remonter à l’énergie primaire, on divise donc par le rendement.

On note $H$ l’énergie d’un litre de gazole et $\eta$ le rendement du raffinage. L’unité kWhep désigne un kilowattheure d’énergie primaire. Avec 9,82 kWh par litre et un rendement de 94 %, la consommation primaire d’un car par kilomètre est

$$e_{\mathrm{car}}=\frac{c_{100}H}{100\,\eta}.$$

$$e_{\mathrm{car}}=\frac{30{,}5\times9{,}82}{100\times0{,}94}\ \mathrm{kWh_{ep}\,km^{-1}}.$$

$$\boxed{e_{\mathrm{car}}\approx3{,}186\ \mathrm{kWh_{ep}\,km^{-1}}}$$

À pleine occupation, on divise l’énergie par kilomètre par le nombre de places. Le tableau donne directement la consommation primaire du van, soit 0,71 kWhep par kilomètre.

- **Car complet.** Le quotient $e_{\mathrm{car}}/61$ donne **0,0522 kWhep par km et par passager**.
- **Van complet.** Le quotient $0{,}71/7$ donne **0,1014 kWhep par km et par passager**.

Pour les **91 voyageurs effectifs**, la moyenne des deux cars est de $2e_{\mathrm{car}}/91$, soit **0,0700 kWhep par km et par passager**. Les vans sont pleins.

> [!PIEGE]
> Les deux cars offrent 122 places. Diviser par 122 mesure le coût énergétique par place offerte. Diviser par 91 donne celui d’un voyageur réellement transporté. Le classement des deux transports est ici le même dans les deux cas.

### Q1.5
> [!INDICATION]
> Repartir des consommations kilométriques par véhicule. Compter combien de kilomètres tous les véhicules parcourent ensemble.

#### Solution
Pour une flotte de $n$ véhicules consommant chacun $e$ par kilomètre sur une distance $d$, l’énergie primaire totale s’écrit

$$E_{\mathrm{ep}}=n\,d\,e.$$

En conservant les valeurs avant arrondi, on obtient pour le trajet de la délégation

$$E_{\mathrm{cars}}=2\times186\times\frac{30{,}5\times9{,}82}{100\times0{,}94}\ \mathrm{kWh_{ep}}.$$

$$\boxed{E_{\mathrm{cars}}\approx1\,185{,}3\ \mathrm{kWh_{ep}}}$$

$$E_{\mathrm{vans}}=13\times186\times0{,}71\ \mathrm{kWh_{ep}}.$$

$$\boxed{E_{\mathrm{vans}}=1\,716{,}78\ \mathrm{kWh_{ep}}}$$

Les deux cars parcourent au total 372 km, les treize vans 2 418 km. C’est ce nombre de kilomètres cumulés qui explique qu’un véhicule moins gourmand au kilomètre puisse conduire à une consommation totale plus élevée.

> [!METHODE]
> On retrouve environ 1 180 et 1 710 kWhep en utilisant les valeurs intermédiaires arrondies à 0,052 et 0,101, multipliées respectivement par 122 et 91 places puis par 186 km. Garder les décimales permet d’éviter ce décalage.

### Q1.6
> [!INDICATION]
> Mettre tous les résultats sur le même trajet et pour le même groupe.

> [!INDICATION]
> Distinguer les émissions pendant le déplacement des impacts liés à la production d’énergie et à la fabrication des véhicules.

#### Solution
Les émissions du trajet s’obtiennent en multipliant le facteur d’émission kilométrique par la distance et le nombre de véhicules. Chaque car émet 1 409 g éq. CO₂ par kilomètre, soit pour les deux cars

$$M_{\mathrm{cars}}=\frac{2\times186\times1\,409}{1\,000}\ \text{kg éq. CO}_2.$$

```text
Trajet des 91 personnes           2 cars   13 vans
Coût de l’énergie (euros)         215,57    103,71
Énergie primaire (kWhep)         1 185,3  1 716,78
Émissions directes (kg éq. CO₂)   524,15         0
```

**Les vans sont préférables pour le coût de l’énergie et les émissions directes.** Ils réduisent la dépense d’environ 52 %. **Les cars consomment environ 531 kWhep de moins** sur le trajet.

Pour réduire encore les impacts, on peut mutualiser les places libres et limiter les retours à vide. Une comparaison sur le cycle de vie intégrerait la fabrication des véhicules et des batteries ainsi que la production d’électricité.

> [!METHODE]
> Pour annoncer une économie en pourcentage, prendre comme référence la solution de départ. Ici la différence des deux dépenses est divisée par celle des cars. La donnée de 0 g éq. CO₂ par kilomètre s’applique uniquement à la phase d’utilisation délimitée par le tableau.

## Partie 2 — Dans une démarche d’écoconception, comment optimiser le choix des matériaux afin de réduire l’impact environnemental de la construction du bâtiment « CIME » ?

On compare trois poteaux de même longueur dont les sections sont différentes. Le modèle de la figure 3 se limite à la compression axiale. Il exclut la flexion et le flambement.

**Rappel de cours.** Un matériau peu dense peut donner un poteau lourd si la section est grande. La masse dépend du volume réel de matière. La contrainte mesure l’effort rapporté à la section et s’exprime en mégapascals lorsque l’on divise des newtons par des millimètres carrés.

### Q2.1
> [!INDICATION]
> Dans le DT2, comparer la longueur demandée à la longueur maximale de chaque produit en pin.

#### Solution
Le poteau mesure **12 m**. Le DT2 limite le pin massif à 7 m et autorise jusqu’à 45 m en pin lamellé-collé. L’assemblage de planches en longueur et en épaisseur permet donc de **réaliser le poteau en lamellé-collé**.

La longueur est ici un critère éliminatoire. Ce critère suffit à écarter le pin massif, indépendamment du prix au mètre et de la limite élastique.

### Q2.2
> [!INDICATION]
> Partir de la section et de la longueur pour retrouver le volume de matière.

> [!INDICATION]
> Pour utiliser la masse volumique en kilogrammes par mètre cube, convertir l’aire avant de la multiplier par la longueur.

#### Solution
Pour un poteau de section constante $S$ et de longueur $L$, on utilise

$$V=S\,L.$$

$$m=\rho V.$$

Avec $L=12\ \mathrm{m}$, on complète le **DR1** pour le bois lamellé-collé, l’acier de construction HEA et le béton armé à ultra-hautes performances.

```text
Poteau              Section   Masse volumique  Volume  Masse
                       (m²)           (kg/m³)    (m³)   (kg)
Bois lamellé-collé    0,120               430    1,44  619,2
Acier HEA             0,008             7 850   0,096  753,6
Béton armé            0,160             2 500    1,92  4 800
```

Pour le profilé en acier, l’aire de matière donnée par le DR1 est de 8 000 mm². Le calcul détaillé donne

$$V_{\mathrm{acier}}=8\,000\times10^{-6}\times12\ \mathrm{m^3}.$$

$$m_{\mathrm{acier}}=7\,850\times0{,}096\ \mathrm{kg}.$$

> [!PIEGE]
> Un mètre contient mille millimètres. Pour passer des mm² aux m², le facteur de conversion est donc le carré de $10^{-3}$.

### Q2.3
> [!INDICATION]
> Imaginer une coupe juste au-dessus du pied du poteau. Recenser les actions verticales qui s’exercent sur la partie au-dessus de cette coupe.

> [!INDICATION]
> Distinguer la charge appliquée au sommet du poids propre. Pour obtenir directement des MPa, choisir l’unité de section adaptée.

#### Solution
La figure 3 indique une charge de 19 600 N en tête du poteau. La compression est maximale au pied, où s’ajoute le poids de tout le poteau. On prend $g\simeq10\ \mathrm{N\,kg^{-1}}$.

$$F_{\mathrm{pied}}=F_{\text{tête}}+mg.$$

$$\sigma=\frac{F_{\mathrm{pied}}}{S}.$$

```text
Poteau       Poids  Effort au pied  Section  Contrainte
               (N)             (N)    (mm²)       (MPa)
Bois         6 192          25 792  120 000     0,21493
Acier        7 536          27 136    8 000       3,392
Béton armé  48 000          67 600  160 000      0,4225
```

Au centième, en partant des quotients non arrondis, on inscrit **0,21 MPa, 3,39 MPa et 0,42 MPa**.

Pour le bois, le quotient $25\,792/120\,000$ vaut environ 0,214933. Si l’on repart de la valeur déjà arrondie à 0,215, on risque de trouver 0,22 au lieu de 0,21 MPa.

> [!METHODE]
> Le poids du béton dépasse la charge appliquée en tête. L’oublier ferait passer la contrainte calculée pour ce poteau d’environ 0,42 à 0,12 MPa. Vérifier ce que supporte la section la plus chargée.

### Q2.4
> [!INDICATION]
> Traduire le coefficient de sécurité en une contrainte admissible.

> [!INDICATION]
> Vérifier le sens de l’inégalité en imaginant une charge très faible.

#### Solution
Avec le coefficient de sécurité $s=2$, la condition de résistance en compression est

$$\sigma\leq\frac{\sigma_e}{s}.$$

```text
Matériau    Limite élastique  Admissible  Calculée  Vérification
                       (MPa)       (MPa)     (MPa)
Bois                      32          16   0,21493  Conforme
Acier                    295       147,5     3,392  Conforme
Béton armé                60          30    0,4225  Conforme
```

**Les trois poteaux résistent dans le modèle étudié.** La masse intervient dans les charges supportées et la manutention. Le bilan carbone permet également de différencier les solutions.

> [!PIEGE]
> Si l’on calcule le rapport $\sigma_e/\sigma$, il doit être **au moins** égal au coefficient exigé. Une marge de résistance plus grande est favorable. Une vérification en compression seule ne traite pas la stabilité d’un poteau élancé.

### Q2.5
> [!INDICATION]
> Classer les solutions colonne par colonne avant d’additionner les points du DR2.

> [!INDICATION]
> Comparer les contraintes en tenant compte des limites des matériaux. Pour le carbone, identifier l’unité de masse à laquelle chaque facteur s’applique.

#### Solution
Le **DR2** accorde 3 points au meilleur résultat, 2 au suivant et 1 au dernier. On privilégie la faible masse, la plus grande marge mécanique $\sigma_e/\sigma$ et le plus faible bilan carbone.

Le rapport entre la limite élastique et la contrainte calculée vaut environ 149 pour le bois, 142 pour le béton et 87 pour l’acier. Pour un facteur carbone $b$ exprimé par tonne et une masse $m$ en kilogrammes, le bilan d’un poteau vaut

$$B=b\frac{m}{1\,000}.$$

```text
Matériau    Bilan par poteau  Masse  Mécanique  Carbone  Total
                (kg éq. CO₂)  (pts)      (pts)    (pts)  (pts)
Bois                   −29,2      3          3        3      9
Acier HEA           +1 666,2      2          1        1      4
Béton armé            +763,2      1          2        2      5
```

Les facteurs du DR1 sont de −47,2 pour le bois, +2 211 pour l’acier et +159 pour le béton en kg éq. CO₂ par tonne. Le poteau en acier pèse 0,7536 t. Son bilan vaut donc

$$B_{\mathrm{acier}}=2\,211\times0{,}7536\ \text{kg éq. CO}_2.$$

> [!METHODE]
> Les trois poteaux rendent le même service. Comparer le bilan d’un poteau entier permet de tenir compte des différentes quantités de matériau nécessaires. Le signe négatif du bois est celui du bilan fourni dans le DR1.

### Q2.6
> [!INDICATION]
> Vérifier d’abord si le matériau peut assurer la fonction, puis s’appuyer sur le total des trois critères.

#### Solution
Le **bois lamellé-collé** permet de réaliser les 12 m, supporte la charge avec la marge exigée et donne le poteau le plus léger. Son bilan carbone est le plus faible. Il obtient **9 points sur 9**, devant le béton armé (5) et l’acier (4). Le choix du bureau d’études est justifié.

Le bois arrive en tête de chacune des trois colonnes. Avec ces critères, augmenter le poids de l’un d’eux dans la décision ne changerait donc pas le choix.

## Partie 3 — Comment assurer efficacement le renouvellement d’air du bâtiment « CIME » ?

Pour dimensionner la centrale de traitement d’air (CTA), il faut successivement déterminer un besoin en air neuf, répartir le débit entre les caissons puis vérifier la vitesse de l’air et les caractéristiques des filtres.

**Rappel de cours.** Un volume se mesure en m³. Un débit volumique est un volume par unité de temps. Les débits des branches en parallèle s’ajoutent. Lorsque le même air traverse successivement un caisson et son filtre, les deux sont parcourus par le même débit.

### Q3.1
> [!INDICATION]
> Pour chaque configuration du DR3, distinguer sportifs et spectateurs. Inclure les remplaçants dans le groupe des sportifs.

> [!INDICATION]
> Repérer quelles activités se déroulent dans des configurations alternatives de la salle.

#### Solution
Le DT3 prescrit 25 m³/h par sportif et 18 m³/h par spectateur. Le débit horaire total en m³/h est donc

$$q_v=25N_{\mathrm{sportifs}}+18N_{\mathrm{spectateurs}}.$$

Dans le **DR3**, les effectifs incluent les remplaçants. Tous les débits du tableau sont en m³/h.

```text
Discipline     Sportifs   Débit     Débit    Public   Débit   Débit   Total
               (nombre)  indiv.  sportifs  (nombre)  indiv.  public
Tennis double         4      25       100       500      18   9 000   9 100
Basket               17      25       425       500      18   9 000   9 425
Handball             14      25       350       500      18   9 000   9 350
Escalade              4      25       100     3 000      18  54 000  54 100
```

En simple, les deux joueurs de tennis demandent 50 m³/h, soit 9 050 m³/h avec le public. La configuration la plus exigeante est l’escalade. **Le débit d’air neuf à retenir est de 54 100 m³/h.**

Les 17 basketteurs correspondent aux 5 joueurs et aux 12 remplaçants décomptés dans le DT3. Au handball, il y a 7 joueurs et 7 remplaçants. Lors d’une compétition internationale d’escalade, les sièges supplémentaires occupent l’aire multisports.

> [!PIEGE]
> Les 3 000 spectateurs représentent la capacité totale après aménagement. Ajouter une deuxième fois les 500 places des tribunes surévaluerait le besoin de 9 000 m³/h.

### Q3.2
> [!INDICATION]
> Utiliser le débit de dimensionnement demandé après le DR3 et chercher dans le DT4 la plus grande capacité unitaire.

#### Solution
Pour compenser les pertes de charge, le cahier des charges fixe le débit installé à 60 000 m³/h. Le plus grand caisson du DT4 est le SIE20 de 20 000 m³/h. Le nombre minimal de caissons est

$$n_{\min}=\left\lceil\frac{q_{\text{installé}}}{q_{\max}}\right\rceil.$$

$$n_{\min}=\left\lceil\frac{60\,000}{20\,000}\right\rceil.$$

Il faut **3 caissons SIE20 en parallèle**, de dimensions extérieures 2 556 × 940 × 605 mm chacun.

Deux caissons, même en choisissant les plus grands, ne fourniraient que 40 000 m³/h. Trois SIE20 atteignent exactement l’objectif. Ces deux vérifications établissent que le nombre de caissons est minimal.

### Q3.3
> [!INDICATION]
> Isoler un caisson. Utiliser sa section intérieure et le débit qui le traverse.

> [!INDICATION]
> Exprimer le temps en secondes, puis comparer la vitesse à la colonne « Salle de sport » du DT5.

#### Solution
La section intérieure d’un caisson vaut

$$S=L\,H.$$

$$S=2{,}550\times0{,}935\ \mathrm{m^2}.$$

La section est donc de 2,38425 m². Le débit d’un seul caisson est de 20 000 m³/h, soit environ 5,56 m³/s. La vitesse vaut

$$v=\frac{q_v}{S}.$$

$$v=\frac{20\,000}{3\,600\times2{,}550\times0{,}935}\ \mathrm{m\,s^{-1}}.$$

$$\boxed{v\approx2{,}33\ \mathrm{m\,s^{-1}}}$$

Cette vitesse reste inférieure à la limite de **4 m/s** fixée pour une salle de sport. **Le critère de vitesse du DT5 est respecté** et aucune gêne sonore liée à une vitesse excessive n’est attendue.

> [!METHODE]
> On peut aussi diviser le débit total par la somme des trois sections de passage. Les trois branches étant identiques, on trouve la même vitesse. Diviser le débit total par une seule section triplerait artificiellement le résultat.

### Q3.4
> [!INDICATION]
> Comparer les filtres à la section et au débit d’un seul caisson.

> [!INDICATION]
> Éliminer les références qui ne respectent pas la limite de perte de charge, puis examiner la finesse de filtration.

#### Solution
On choisit **un filtre A7, classe PM2,5, par caisson**. D’après le DT6, ses dimensions de 2 550 × 935 × 600 mm conviennent et son débit de 22 500 m³/h couvre les 20 000 m³/h requis. Sa perte de charge initiale de **85 Pa** respecte le maximum de 100 Pa.

Le filtre A5 (PM10) est trop grossier pour les particules de magnésie de taille inférieure à 10 µm. L’UF7 (PM1) est plus fin mais atteint 120 Pa. Selon les seuils du DT6, l’A7 retient la fraction de diamètre strictement supérieur à 2,5 µm et inférieur à 10 µm.

Les références B5, B7 et UG7 sont trop étroites et limitées à 11 000 m³/h. L’A7 est le filtre le plus fin qui satisfait toutes les contraintes dans le format demandé.

> [!PIEGE]
> Connaître une borne supérieure de 10 µm ne donne aucune borne inférieure. Les indications du DT6 ne garantissent donc pas la capture de toutes les particules par le filtre choisi.

### Q3.5
> [!INDICATION]
> Rassembler dans une même conclusion la capacité installée, le confort acoustique et la filtration.

#### Solution
La **CTA équipée de trois SIE20 et de trois filtres A7** assure les 60 000 m³/h demandés pour un besoin maximal de 54 100 m³/h. La vitesse de 2,33 m/s respecte le critère acoustique et la perte de charge initiale de 85 Pa par branche reste admissible. **La solution répond aux contraintes étudiées.**

> [!METHODE]
> Les trois filtres travaillent en parallèle. Chaque filet d’air traverse un seul filtre. La perte de charge à retenir pour la filtration est donc celle d’une seule branche.

## Partie 4 — Comment matérialiser sur l’aire multisports du bâtiment « CIME » un marquage au sol adapté au handisport ?

Cette étude relie le dimensionnement des rubans de diodes électroluminescentes (DEL) à la commande des tracés. Le DT9 sépare la chaîne d’information, qui sélectionne le sport, de la chaîne de puissance, qui alimente les rubans à travers les relais statiques.

**Rappel de cours.** Une puissance linéique s’exprime en watts par mètre. Un signal logique peut être actif à l’état bas. Une interruption suspend momentanément le programme principal pour exécuter une suite d’instructions liée à un événement.

### Q4.1
> [!INDICATION]
> Se placer du point de vue d’un joueur qui doit repérer les limites de son terrain dans une salle partagée par plusieurs sports.

#### Solution
Les rubans encastrés permettent d’**afficher uniquement les lignes du sport choisi**. Les joueurs et les spectateurs identifient plus facilement les limites de jeu. Le pupitre permet de changer rapidement de discipline et le revêtement diffuse la lumière sans éblouir les sportifs.

### Q4.2
> [!INDICATION]
> Les données du DT7 se rapportent soit au mètre de tracé, soit au rouleau. Identifier l’unité de chaque caractéristique.

> [!INDICATION]
> Distinguer la longueur qui sera allumée de la longueur achetée. Pour les alimentations, chercher le nombre entier de blocs couvrant la puissance totale.

#### Solution
Le DT7 indique 320 DEL/m et 8 W/m. Les rubans de 5 m sont sécables tous les 5 cm. Pour une longueur installée $L$ en mètres, les calculs du **DR4** sont

$$N_{\mathrm{DEL}}=320L.$$

$$n_{\mathrm{rouleaux}}=\left\lceil\frac{L}{5}\right\rceil.$$

$$P=8L\ \mathrm{W}.$$

Le DT8 annonce 400 W par bloc, avec un courant secondaire limité à 16,5 A sous 24 V. Cette limite donne une puissance utilisable de 396 W par bloc.

$$P_{\mathrm{bloc,max}}=24\times16{,}5\ \mathrm{W}.$$

$$n_{\mathrm{blocs}}=\left\lceil\frac{P}{P_{\mathrm{bloc,max}}}\right\rceil.$$

```text
Terrain  Longueur       DEL  Rubans de 5 m   Rouleaux  Puissance  Blocs
              (m)  (nombre)  (équivalents)  (entiers)        (W)  400 W
Foot          156    49 920           31,2         32      1 248      4
Basket        258    82 560           51,6         52      2 064      6
Hand          217    69 440           43,4         44      1 736      5
Tennis        147    47 040           29,4         30      1 176      3
```

Le calcul est fait séparément pour chaque terrain de sport en fauteuil, avec des **blocs de 24 V et 400 W**. Seule la longueur posée intervient dans la consommation.

**Exemple du foot fauteuil.** Avec 31 rouleaux, on couvre 155 m. Il manque 1 m, que l’on coupe dans le rouleau suivant. Il reste 4 m qui ne consomment rien sur ce tracé. Trois blocs fournissent au plus 1 188 W compte tenu de la limite de courant. Il manque donc 60 W pour ce terrain.

```text
Terrain  Puissance divisée   Puissance par bloc
                 par 396 W  à répartition égale
Foot                  3,15                312 W
Basket                5,21                344 W
Hand                  4,38              347,2 W
Tennis                2,97                392 W
```

> [!METHODE]
> On peut contrôler le cas le plus chargé avec le courant maximal du DT8. Sous 24 V, un bloc débitant 392 W fournit environ 16,33 A. Cette valeur reste inférieure aux 16,5 A admis au secondaire.

### Q4.3
> [!INDICATION]
> Dans le DT10, suivre la liaison de la sortie Stop vers la source et vers la masse pour les deux positions du contact.

#### Solution
La résistance de rappel $R_1$ de 10 kΩ relie la sortie au +5 V. Si le bouton est relâché, le contact est ouvert et l’entrée du microcontrôleur absorbe un courant négligeable. Un appui ferme le contact vers la masse.

- **Bouton relâché.** La tension $V_{\mathrm{Stop}}$ vaut **5 V** et le niveau logique $NL_{\mathrm{Stop}}$ vaut **1**.
- **Bouton appuyé.** La tension $V_{\mathrm{Stop}}$ vaut **0 V** et le niveau logique $NL_{\mathrm{Stop}}$ vaut **0**.

L’entrée Stop est **active à l’état bas**.

> [!PIEGE]
> Le mot « appuyé » décrit une action mécanique. Son codage dépend du montage. Ici, la fermeture du bouton relie directement la sortie au potentiel de référence.

### Q4.4
> [!INDICATION]
> Repérer dans le DT11 l’initialisation, la boucle permanente et le test qui autorise une nouvelle sélection.

> [!INDICATION]
> Repérer l’ordre des quatre tests et rechercher quelle action rend la sélection de nouveau possible.

#### Solution
**DR5 — Programme principal.** Inscrire le test $X=0$ dans le premier losange vide, puis les tests d’appui dans l’ordre Foot, Basket, Hand, Tennis. Sous chaque voyant déjà indiqué, inscrire l’allumage des rubans du sport correspondant, puis l’affectation de 1 à $X$.

```text
Début
  Éteindre les rubans de toutes les aires
  X ← 0
  Autoriser les interruptions externes
  Tant que vrai faire
    Tant que X = 0 faire
      Si BP Foot appuyé alors
        Allumer le voyant Foot
        Allumer les rubans de foot fauteuil
        X ← 1
      Sinon si BP Basket appuyé alors
        Allumer le voyant Basket
        Allumer les rubans de basket fauteuil
        X ← 1
      Sinon si BP Hand appuyé alors
        Allumer le voyant Hand
        Allumer les rubans de hand fauteuil
        X ← 1
      Sinon si BP Tennis appuyé alors
        Allumer le voyant Tennis
        Allumer les rubans de tennis fauteuil
        X ← 1
      Fin si
    Fin tant que
  Fin tant que
Fin
```

**DR5 — Programme d’interruption déclenché par l’appui sur Stop.** Dans les deux cases vides, inscrire l’extinction de tous les rubans, puis l’affectation de 0 à $X$.

```text
Début de l’interruption
  Éteindre tous les voyants
  Éteindre les rubans de toutes les aires
  X ← 0
  Retour au programme principal
Fin de l’interruption
```

**Tant que $X$ vaut 1, le tracé sélectionné reste seul allumé.** Stop éteint le marquage et permet un nouveau choix.

Pour reporter le programme sur les losanges du DR5, une réponse négative au test d’un bouton conduit au bouton suivant. Après un échec au test Tennis, le programme revient au test de $X$. Si la sélection a déjà été faite, la boucle externe se poursuit sans lire de nouveau les boutons de sport.

> [!METHODE]
> Simuler trois événements successifs. Un appui sur Basket mémorise le terrain de basket. Un appui sur Hand pendant cet affichage reste sans effet. Après Stop, un nouvel appui sur Hand sélectionne le hand. Les « sinon si » déterminent aussi la priorité en cas d’appuis simultanés.

### Q4.5
> [!INDICATION]
> Reprendre les grandeurs qui déterminent le nombre de blocs. Pour le pupitre, proposer un moyen de choisir et de visualiser le sport actif.

#### Solution
À longueur fixée, on peut **réduire la puissance par mètre** en choisissant des rubans plus efficaces à visibilité égale. Si l’on change de gamme, on peut aussi **augmenter la puissance unitaire des blocs** au-delà de 400 W tout en conservant une sortie de 24 V.

Un **écran tactile** avec un bouton par sport, une indication du tracé actif et une commande d’arrêt permettrait de piloter le plancher.

Le constructeur étudié limite ses blocs à 400 W. Supposons que l’on puisse conserver la visibilité du tracé de basket avec des rubans de 7,5 W/m. Les 258 m demanderaient alors 1 935 W. En répartissant cette charge sur cinq blocs, chacun fournirait 387 W sous 24 V, soit environ 16,13 A. Les deux limites du DT8 seraient respectées.

## Partie 5 — Comment le réseau informatique contribue-t-il au fonctionnement des différents systèmes pluritechnologiques du bâtiment « CIME » ?

Les équipements partagent un même segment Ethernet, avec trois sous-réseaux IPv4 distincts. On attribue d’abord les adresses, puis on lit une trame et on détermine quels équipements peuvent communiquer selon le rapport d’expertise.

**Rappel de cours.** Une adresse IPv4 comporte quatre octets. Dans un masque /24, les 24 premiers bits identifient le réseau et les 8 derniers désignent l’hôte. Un commutateur relie des équipements sur Ethernet. La communication entre sous-réseaux IP distincts nécessite un routage.

### Q5.1
> [!INDICATION]
> Conserver les bits de réseau indiqués par le masque. Choisir un identifiant d’hôte différent pour chaque appareil.

#### Solution
Avec le masque **255.255.255.0**, les trois premiers octets sont 172.16.3. Le dernier doit être distinct pour chaque appareil et compris entre 1 et 254. Le tableau donne un exemple d’attribution.

```text
Équipement                            Adresse IPv4
Automate de traitement de l’air       172.16.3.10
Automate de chauffage                 172.16.3.20
Automate du plancher lumineux         172.16.3.30
Automate d’éclairage                  172.16.3.40
Automate de contrôle d’accès          172.16.3.50
Console de supervision des automates  172.16.3.60
```

**Les six équipements appartiennent au même sous-réseau** et peuvent communiquer directement.

L’espacement de dix en dix est une convention de classement. Il laisse les adresses intermédiaires disponibles pour de futurs équipements.

### Q5.2
> [!INDICATION]
> Compter les configurations des bits d’hôte, puis distinguer les adresses réservées des adresses déjà attribuées.

#### Solution
Le dernier octet comporte 8 bits, ce qui donne $2^8$ adresses. On retire l’adresse du réseau 172.16.3.0, l’adresse de diffusion 172.16.3.255 et les six adresses utilisées.

$$N_{\mathrm{libres}}=2^8-2-6.$$

$$\boxed{N_{\mathrm{libres}}=248}$$

> [!PIEGE]
> Le sous-réseau contient 256 adresses, dont 254 sont attribuables à des hôtes. La question porte sur les adresses encore disponibles après affectation des cinq automates et de leur console.

### Q5.3
> [!INDICATION]
> Partir de l’adresse d’une caméra du DT12. Appliquer le masque bit à bit puis faire varier tous les bits d’hôte ensemble.

#### Solution
La caméra de l’accueil possède l’adresse 172.16.2.1. On obtient l’adresse du réseau par un **ET logique** entre cette adresse et le masque. Pour la diffusion, on conserve le préfixe et on met tous les bits d’hôte à 1.

```text
Caméra      10101100.00010000.00000010.00000001
Masque      11111111.11111111.11111111.00000000
ET          10101100.00010000.00000010.00000000
Diffusion   10101100.00010000.00000010.11111111
```

Le sous-réseau sécurité est **172.16.2.0/24** et son adresse de diffusion est **172.16.2.255**.

> [!METHODE]
> Un bit de masque à 1 conserve le bit de l’adresse. Un bit de masque à 0 l’efface. La même opération sur le serveur vidéo 172.16.2.200 redonne le réseau de la caméra.

### Q5.4
> [!INDICATION]
> Déterminer qui émet la requête ICMP du DT13. Localiser ensuite les champs source dans les en-têtes Ethernet et IPv4.

> [!INDICATION]
> Les numéros de ligne et de colonne de la capture sont hexadécimaux. Les six premiers octets identifient le destinataire Ethernet.

#### Solution
L’ordinateur du technicien émet la requête ICMP. Les six octets de l’adresse MAC source se lisent aux positions hexadécimales 06 à 0B. L’adresse IPv4 source occupe les positions 1A à 1D.

- L’adresse MAC source en hexadécimal est **54-BF-64-87-72-97**.
- L’adresse IPv4 source en hexadécimal est **AC-10-01-0A**.
- L’adresse IPv4 source en décimal est **172.16.1.10**.

Dans le premier octet, A vaut 10 et C vaut 12. Le calcul $10\times16+12$ donne 172. Les octets 10, 01 et 0A en base seize donnent respectivement 16, 1 et 10 en base dix.

> [!PIEGE]
> Pour trouver la position 1A, prendre la ligne 0010 et la colonne A. L’adresse de destination AC-10-01-C8 commence en colonne E de cette ligne, à la position 1E, et se termine en colonne 1 de la ligne 0020. C’est celle de l’imprimante.

### Q5.5
> [!INDICATION]
> Rapprocher chaque ligne du DR6 de la colonne qui porte le même préfixe. Pour les autres cases, tenir compte du rapport d’expertise sur le routage.

#### Solution
Le rapport d’expertise indique qu’aucun équipement n’assure le routage entre les trois sous-réseaux. **Seuls les équipements du même /24 communiquent directement.** On obtient pour le **DR6** la matrice suivante.

```text
Équipement                 Ordinateur  Console  Console des
                            d’accueil    vidéo    automates
Imprimante                        OUI      NON          NON
Serveur de stockage vidéo         NON      OUI          NON
Automate d’éclairage              NON      NON          OUI
```

Le poste d’accueil et l’imprimante appartiennent à 172.16.1.0/24. La console et le serveur de stockage vidéo relèvent de 172.16.2.0/24. L’automate d’éclairage et sa console relèvent de 172.16.3.0/24.

> [!METHODE]
> Pour décider si une destination est locale, chaque poste applique son masque à l’adresse de destination et compare le préfixe obtenu à celui de son propre sous-réseau.

## Partie spécifique — Énergies et environnement (8 points)

## Partie A — La batterie dimensionnée pour un usage classique d’un fauteuil électrique permet-elle de jouer un match de foot fauteuil ?

Le modèle simule le fauteuil équipé pour le match à 10 km/h, sans phase d’accélération ni de décélération. Deux périodes de 20 min et deux prolongations de 5 min donnent une durée de 50 min.

**Rappel de cours.** Une puissance est un débit d’énergie. À puissance constante, l’énergie en wattheures est le produit de la puissance en watts par la durée en heures. Un rendement relie la puissance utile en sortie à la puissance absorbée en entrée. Il s’applique aussi aux énergies sur la même durée.

### QA.1
> [!INDICATION]
> Suivre une seule branche de puissance, depuis le stockage jusqu’au déplacement du fauteuil.

> [!INDICATION]
> Pour chaque liaison du DRS1, chercher deux grandeurs dont le produit est une puissance. Observer à quel endroit la rotation devient une translation.

#### Solution
La chaîne de puissance du **DRS1** se lit des batteries aux roues. Pour chaque module, on indique les grandeurs sur la liaison de sortie.

1. **Alimenter.** Les deux batteries en série fournissent au hacheur de l’énergie électrique. L’effort est la tension $U$ et le flux est le courant $I$.
2. **Distribuer.** Le hacheur délivre aux motoréducteurs de l’énergie électrique. L’effort est la tension de sortie $U$ et le flux est le courant $I$.
3. **Convertir.** Chaque motoréducteur fournit à sa roue une énergie mécanique de rotation. L’effort est le couple $C$ et le flux est la vitesse angulaire $\Omega$.
4. **Transmettre.** Les roues motrices transmettent au fauteuil une énergie mécanique de translation. L’effort est la force de traction $F$ et le flux est la vitesse linéaire $v$.

**L’action finale est le déplacement de la personne et du fauteuil du point A au point B.**

**Contrôle par les unités.** Dans chaque domaine, le produit de l’effort par le flux donne une puissance en watts.

$$P_{\text{élec}}=U I.$$

$$P_{\mathrm{rotation}}=C\Omega.$$

$$P_{\mathrm{translation}}=Fv.$$

> [!PIEGE]
> Les batteries stockent l’énergie sous forme chimique. La première flèche à compléter représente ce qui circule entre les bornes des batteries et le hacheur. La forme d’énergie à inscrire sur cette liaison est donc électrique.

### QA.2
> [!INDICATION]
> Repérer la grandeur commune aux deux batteries en série et celle qui s’additionne. Vérifier l’unité du produit de la tension par la capacité.

#### Solution
Deux batteries de 12 V et 70 Ah sont montées en série. Leurs tensions s’additionnent et la capacité du groupe reste de 70 Ah.

$$U_{\mathrm{bats}}=U_1+U_2.$$

$$\boxed{U_{\mathrm{bats}}=24\ \mathrm{V}}$$

$$E_{\mathrm{bats}}=Q\,U_{\mathrm{bats}}.$$

$$E_{\mathrm{bats}}=70\times24\ \mathrm{Wh}.$$

$$\boxed{E_{\mathrm{bats}}=1\,680\ \mathrm{Wh}}$$

> [!METHODE]
> Le même courant traverse les deux batteries pendant la même durée. On peut contrôler le résultat en calculant l’énergie d’une seule batterie, soit 840 Wh, puis en additionnant les deux énergies.

### QA.3
> [!INDICATION]
> Convertir les 50 minutes en heures en conservant la fraction exacte. Chercher la puissance constante qui épuiserait l’énergie stockée sur cette durée.

> [!INDICATION]
> Relever dans le DTS2 le rendement du hacheur. Identifier le côté du hacheur auquel appartiennent les moteurs.

#### Solution
Pour 50 min de jeu, on utilise $t=5/6\ \mathrm{h}$. La puissance moyenne que peuvent fournir les batteries sur cette durée vaut

$$P_{\mathrm{bat}}=\frac{E_{\mathrm{bats}}}{t}.$$

$$P_{\mathrm{bat}}=\frac{1\,680}{5/6}\ \mathrm{W}.$$

$$\boxed{P_{\mathrm{bat}}=2\,016\ \mathrm{W}}$$

Le DTS2 indique un **rendement du hacheur de 90 %**.

$$P_{\mathrm{u,hach}}=\eta_{\mathrm{hach}}P_{\mathrm{bat}}.$$

$$P_{\mathrm{u,hach}}=0{,}90\times2\,016\ \mathrm{W}.$$

$$\boxed{P_{\mathrm{u,hach}}=1\,814{,}4\ \mathrm{W}}$$

La répartition à parts égales donne 907,2 W par moteur. L’énoncé retient **900 W par moteur** pour la suite.

La différence de 201,6 W correspond aux pertes du hacheur à cette puissance d’entrée. En raisonnant directement sur le stock d’énergie, les moteurs disposent ensemble de

$$E_{\mathrm{u,hach}}=\eta_{\mathrm{hach}}E_{\mathrm{bats}}.$$

$$E_{\mathrm{u,hach}}=1\,512\ \mathrm{Wh}.$$

> [!PIEGE]
> Le rendement se lit en pourcentage et s’utilise sous forme décimale. Appliqué dans le sens batteries vers moteurs, il doit réduire la puissance disponible.

### QA.4
> [!INDICATION]
> Repérer sur le modèle DTS2 les deux appareils qui mesurent les grandeurs électriques du motoréducteur 1.

#### Solution
Le DTS2 donne 23,8 V et 39,1 A pour un moteur. Sa puissance électrique absorbée vaut

$$P_{\mathrm{a,mot}}=U_{\mathrm{mot}} I_{\mathrm{mot}}.$$

$$P_{\mathrm{a,mot}}=23{,}8\times39{,}1\ \mathrm{W}.$$

$$\boxed{P_{\mathrm{a,mot}}=930{,}58\ \mathrm{W}}$$

> [!PIEGE]
> Le couple et la vitesse angulaire figurent aussi sur la simulation. Leur produit donnerait la puissance mécanique en sortie du réducteur. La question demande la puissance électrique à l’entrée d’un seul moteur.

### QA.5
> [!INDICATION]
> Comparer besoin et disponibilité au même endroit de la chaîne. Choisir d’abord le périmètre d’un seul moteur.

> [!INDICATION]
> Vérifier ensuite le bilan des deux moteurs sur toute la durée, en tenant compte des pertes du hacheur.

#### Solution
Chaque moteur demande 930,58 W pour 900 W disponibles selon l’hypothèse de l’énoncé. Sur un match, l’énergie disponible par moteur vaut

$$E_{\mathrm{dispo,1}}=900\times\frac{5}{6}\ \mathrm{Wh}.$$

$$E_{\mathrm{dispo,1}}=750\ \mathrm{Wh}.$$

Le besoin par moteur est

$$E_{\mathrm{besoin,1}}=P_{\mathrm{a,mot}}\,t.$$

$$E_{\mathrm{besoin,1}}\approx775{,}48\ \mathrm{Wh}.$$

Les deux moteurs exigent donc environ **1 551 Wh**. Même en retenant toute l’énergie disponible en sortie du hacheur, on ne dispose que de $0{,}90\times1\,680$ Wh, soit **1 512 Wh**. **Le fauteuil initial ne peut pas tenir 50 min à la vitesse simulée.**

Avec le rendement du modèle, on peut retrouver l’autonomie maximale à cette vitesse.

$$t_{\max}=\frac{E_{\mathrm{u,hach}}}{2P_{\mathrm{a,mot}}}.$$

$$t_{\max}\approx48{,}74\ \mathrm{min}.$$

> [!METHODE]
> Le seuil de 900 W imposé par l’énoncé laisse une petite marge. Refaire le bilan avec les 907,2 W calculés en A.3 montre que la conclusion résiste à cet arrondi.

### QA.6
> [!INDICATION]
> Lire l’exigence « Caractéristiques » du DTS3 pour la vitesse maximale.

> [!INDICATION]
> Dans chacune des deux familles du DTS4, chercher le premier modèle qui atteint le couple requis à la vitesse de sortie demandée.

#### Solution
L’exigence 2.12 du DTS3 fixe le couple nécessaire à 10 km/h.

$$\boxed{C_{\mathrm{mot}}=22{,}4\ \mathrm{N\,m}}$$

À 150 tr/min, les modèles CCM 30 et BL 030 ne fournissent que 20 N·m. Dans chaque famille, on retient le premier modèle qui atteint le couple demandé.

- **Réducteur conique — CCM 40**, noté CCM 040 sur le DRS2. Il délivre **22,5 N·m** pour 38,6 A.
- **Moteur sans balais — BL 040.** Il délivre **25 N·m** pour 38,6 A.

Les CCM 50 et BL 050 fournissent respectivement 24,5 et 30 N·m. Ils demandent 40,6 A à la même vitesse, sans que ce supplément de couple soit nécessaire.

> [!METHODE]
> Le DTS2 décrit une simulation du fauteuil initial. Le DTS3 définit le besoin et le DTS4 permet de comparer les nouvelles solutions. Les 22,2 N·m de la simulation initiale et les 22,4 N·m exigés ont donc des rôles différents.

### QA.7
> [!INDICATION]
> Exploiter les colonnes d’entrée du DTS4 pour remplir le DRS2. Chaque ligne correspond à un seul motoréducteur.

> [!INDICATION]
> Pour comparer les énergies, appliquer la même durée aux deux puissances. Distinguer la durée imprimée à trois décimales et les 50 minutes exactes.

#### Solution
Pour chaque motoréducteur du **DRS2**, la puissance et l’énergie absorbées sont

$$P_{\mathrm{abs}}=UI.$$

$$E_{\mathrm{abs}}=P_{\mathrm{abs}}\,t.$$

```text
Référence  Tension  Courant  Puissance     Temps       Énergie      Énergie
               (V)      (A)        (W)  DRS2 (h)  0,833 h (Wh)  50 min (Wh)
CCM 040         24     38,6      926,4     0,833        771,69          772
BL 040        22,5     38,6      868,5     0,833        723,46       723,75
```

Les 50 min exactes correspondent à $5/6$ h. Avec cette durée, **deux CCM 040 absorbent 1 544 Wh** et **deux BL 040 absorbent 1 447,5 Wh**.

Les deux courants sont identiques. La différence de puissance par moteur provient donc de l’écart de tension.

$$\Delta P=(24-22{,}5)\times38{,}6\ \mathrm{W}.$$

$$\Delta P=57{,}9\ \mathrm{W}.$$

Sur 50 min, l’économie pour deux moteurs atteint **96,5 Wh**. La petite différence entre les deux colonnes d’énergie du tableau vient des 1,2 s perdues en écrivant 0,833 h pour 50 min.

### QA.8
> [!INDICATION]
> Une fois les deux références présélectionnées en couple, comparer la demande de chacune au budget par moteur.

> [!INDICATION]
> Refaire la comparaison pour les deux moteurs avec l’énergie disponible après le hacheur.

#### Solution
**On choisit le BL 040.** Il atteint le couple demandé et n’absorbe que 868,5 W sur les 900 W disponibles par moteur. Le CCM 040 réclame 926,4 W et dépasse cette limite.

Le bilan sur 50 min confirme le choix. Les deux BL 040 utilisent 1 447,5 Wh sur les 1 512 Wh disponibles après le hacheur, soit **64,5 Wh de marge**. Les deux CCM 040 exigent 1 544 Wh, soit **32 Wh de trop**. Seul le BL 040 satisfait à la fois les critères mécanique et énergétique du modèle.

> [!PIEGE]
> La comparaison directe des deux dépenses avec les 1 680 Wh stockés rendrait les deux solutions apparemment possibles. Pour comparer côté batteries, il faut diviser la demande des moteurs par 0,90. On trouve environ 1 608 Wh pour les deux BL et 1 716 Wh pour les deux CCM. On retrouve le même choix qu’en comparant les énergies côté moteurs.

## Partie B — Comment paramétrer le modulateur d’énergie pour obtenir les vitesses de déplacement souhaitées ?

Les deux motoréducteurs sont des BL 040. On choisit d’abord un module capable de fournir le courant demandé. On règle ensuite sa tension moyenne de sortie pour obtenir la vitesse souhaitée.

**Rappel de cours.** En modulation de largeur d’impulsion, le rapport cyclique est la fraction d’une période pendant laquelle la tension est appliquée. Pour un signal qui prend les valeurs 0 et $U$, sa valeur moyenne est l’aire du créneau divisée par la période.

### QB.1
> [!INDICATION]
> Distinguer dans le DTS5 le courant maximal d’une voie et le courant total fourni par le module.

> [!INDICATION]
> Vérifier ces deux limites pour l’alimentation simultanée des motoréducteurs.

#### Solution
Un BL 040 demande **22,5 V et 38,6 A** au point de fonctionnement du DTS4. Les deux motoréducteurs absorbent ensemble

$$I_{\mathrm{total}}=2I_{\mathrm{mot}}.$$

$$\boxed{I_{\mathrm{total}}=77{,}2\ \mathrm{A}}$$

On choisit le **D51086** alimenté en 24 V continu. Il accepte **90 A au total et 42 A par moteur**, au-delà des 77,2 A et 38,6 A requis. Les autres modules du DTS5 fournissent au plus 70 A au total.

> [!METHODE]
> Le courant total laisse une marge de 12,8 A, tandis que chaque voie laisse 3,4 A. Il faut valider les deux limites. La colonne « courant de recharge admissible » sera utile pour la partie C.

### QB.2
> [!INDICATION]
> Exprimer la tension moyenne en fonction de la tension d’alimentation et du temps relatif de fermeture du hacheur.

#### Solution
En marche avant, le DTS5 donne

$$\langle V\rangle=\alpha U.$$

Pour 10 km/h, la valeur moyenne demandée est 22,5 V sous une alimentation de 24 V.

$$\alpha=\frac{\langle V\rangle}{U}.$$

$$\alpha=\frac{22{,}5}{24}.$$

$$\boxed{\alpha=0{,}9375}$$

Le rapport cyclique est donc **93,75 %**, soit environ 0,94.

Un contrôle rapide consiste à comparer 22,5 V à 24 V. Le rapport doit être proche de 1 et lui rester inférieur. Sur une période de 1 ms, cette commande appliquerait la tension pendant 0,9375 ms.

### QB.3
> [!INDICATION]
> Distinguer le sens du mouvement de la valeur de la vitesse. Le rapport cyclique reste une fraction positive de la période.

> [!INDICATION]
> Utiliser la proportionnalité entre la vitesse et la valeur absolue de la tension moyenne. Reporter la durée d’application et la durée restante à l’échelle demandée.

#### Solution
Dans le modèle du sujet, le hacheur **inverse le signe de la tension de sortie** pour commander la marche arrière. La tension moyenne est alors négative et sa valeur absolue est proportionnelle à la vitesse.

$$\langle V\rangle_{\mathrm{ar}}=-22{,}5\times\frac{3{,}2}{10}\ \mathrm{V}.$$

$$\boxed{\langle V\rangle_{\mathrm{ar}}=-7{,}2\ \mathrm{V}}$$

$$\alpha_{\mathrm{ar}}=\frac{\left|\langle V\rangle_{\mathrm{ar}}\right|}{U}.$$

$$\boxed{\alpha_{\mathrm{ar}}=0{,}30}$$

Pour une période de 1 ms, la durée sous tension est $t_{\mathrm{on}}=\alpha_{\mathrm{ar}}T$. Le signal vaut **−24 V pendant 0,30 ms**, puis **0 V pendant 0,70 ms**. Le motif se répète.

```text
 V (V)
   0 ┐     ┌─────────────┐     ┌─────────────┐
     │     │             │     │             │
 −24 └─────┘             └─────┘             └──
     0    0,30          1,00  1,30          2,00   t (ms)
```

À l’échelle demandée, on descend de **2 cm**. Sur une période de **3,03 cm**, le palier à −24 V mesure **0,91 cm** et celui à 0 V **2,12 cm**.

Le tracé utilise 1 cm pour 12 V en ordonnée et 1 cm pour 0,33 ms en abscisse. La largeur du palier négatif s’obtient donc en divisant 0,30 par 0,33. Pour vérifier le dessin, calculer la moyenne des deux paliers pondérée par leurs durées.

$$\langle V\rangle=\frac{(-24)\times0{,}30+0\times0{,}70}{1{,}00}\ \mathrm{V}.$$

> [!PIEGE]
> Dans ce modèle, le signe de la tension de sortie indique le sens de déplacement. Un créneau négatif qui dure exactement un tiers de la période donnerait −8 V en moyenne. Ici la fraction calculée est de 30 %.

## Partie C — Comment assurer la recharge des fauteuils roulants électriques lors des compétitions de foot fauteuil ?

Le tournoi permet de recharger les fauteuils pendant le match suivant. Cette partie utilise une décharge mesurée de 95 % et le chargeur KC204. On vérifie si la durée disponible suffit, avec l’hypothèse de courant constant du sujet.

**Rappel de cours.** La quantité de charge s’exprime ici en ampères-heures. Un courant constant de 1 A pendant 1 h transfère 1 Ah. La puissance de sortie du chargeur permet de déterminer le courant, puis la charge à restituer permet de trouver la durée.

### QC.1
> [!INDICATION]
> Repérer si le pourcentage mesuré porte sur la charge restante ou sur la charge retirée.

#### Solution
La décharge représente 95 % de la capacité de 70 Ah du groupe en série.

$$Q_{\mathrm{bat95}}=\frac{95}{100}Q_{\mathrm{bat}}.$$

$$\boxed{Q_{\mathrm{bat95}}=66{,}5\ \mathrm{Ah}}$$

Il faut restituer **66,5 Ah** aux batteries.

Il reste 5 % de la capacité nominale, soit 3,5 Ah. En ajoutant la charge restante à celle que l’on doit restituer, on retrouve bien 70 Ah.

### QC.2
> [!INDICATION]
> Dans le DTS6, sélectionner la référence installée et identifier de quel côté du chargeur est spécifiée la puissance du tableau.

#### Solution
Le chargeur **KC204** accepte en entrée une tension alternative de 90 à 264 V à une fréquence de 47 à 63 Hz. Son facteur de puissance est supérieur à 0,92 et son rendement sous 230 V est de 90 %. Il délivre **2 000 W en sortie pour une batterie de 24 V continu**.

$$I_{\mathrm{charge}}=\frac{P_{\mathrm{sortie}}}{U_{\mathrm{bat}}}.$$

$$I_{\mathrm{charge}}=\frac{2\,000}{24}\ \mathrm{A}.$$

$$\boxed{I_{\mathrm{charge}}\approx83{,}3\ \mathrm{A}}$$

Ce courant reste inférieur aux 90 A de recharge admissibles pour le D51086.

> [!PIEGE]
> Le rendement indiqué à 230 V servirait à remonter de la puissance de sortie à la puissance absorbée sur le secteur. Les 2 000 W du tableau sont déjà disponibles du côté de la batterie.

### QC.3
> [!INDICATION]
> Isoler la durée dans la relation entre la charge transférée et l’intensité. Contrôler le résultat en divisant les unités.

#### Solution
À courant constant, la quantité de charge restituée vérifie

$$Q_{\mathrm{bat95}}=I_{\mathrm{charge}}t_{\mathrm{charge}}.$$

$$t_{\mathrm{charge}}=\frac{Q_{\mathrm{bat95}}}{I_{\mathrm{charge}}}.$$

$$t_{\mathrm{charge}}=\frac{66{,}5}{2\,000/24}\ \mathrm{h}.$$

$$\boxed{t_{\mathrm{charge}}=0{,}798\ \mathrm{h}}$$

La recharge demande donc **47,88 min**, soit environ **47 min 53 s**.

> [!METHODE]
> Des ampères-heures divisés par des ampères donnent des heures. Pour passer en minutes, multiplier 0,798 par 60. La fraction de minute qui reste, 0,88, représente à son tour 52,8 s.

### QC.4
> [!INDICATION]
> Reconstituer la durée de jeu à partir du règlement. Examiner le cas où le match qui sert de créneau de recharge se termine sans prolongation.

#### Solution
**Oui pour un match de 50 min avec prolongations.** Le temps disponible dépasse la durée de recharge de $50-47{,}88$ minutes, soit **2,12 min** de marge, environ 2 min 7 s.

**Un match de 40 min sans prolongation ne suffit pas.** Il manque 7,88 min. La conclusion suppose que le chargeur fournit le courant calculé pendant toute la recharge.

On peut préciser la condition de recharge en cherchant le courant moyen minimal à maintenir sur 50 min.

$$I_{\min}=\frac{66{,}5}{50/60}\ \mathrm{A}.$$

$$I_{\min}=79{,}8\ \mathrm{A}.$$

Un courant moyen inférieur à cette valeur ne permettrait plus de restituer 66,5 Ah dans le temps imparti. Le modèle ne décrit pas une éventuelle réduction du courant en fin de charge.

## Bilan

**Du besoin à la décision.** Pour la délégation, les vans sont les moins coûteux et les cars les plus sobres en énergie primaire. Pour le bâtiment, le bois lamellé-collé satisfait simultanément les trois critères du DR2. Pour le fauteuil, le couple permet de présélectionner deux références, puis le bilan d’énergie conduit au BL 040.

- **Délimiter le système.** Vérifier que le nombre de véhicules, de caissons ou de moteurs figure une seule fois dans le total.
- **Convertir avant de calculer.** Exprimer les sections en m² pour trouver un volume, le débit en m³/s pour calculer une vitesse et la durée en heures pour obtenir des Wh.
- **Vérifier chaque limite.** Le nombre de caissons dépend du débit de pointe. Le choix des alimentations et du hacheur demande aussi un contrôle du courant par sortie.
- **Suivre le sens de l’information.** Rechercher le potentiel imposé par le bouton Stop, l’état mémorisé par le programme et l’émetteur de la trame Ethernet.
- **Comparer les énergies au même endroit.** Entre les batteries et les deux moteurs, le rendement du hacheur intervient une seule fois.
- **Préciser les conditions du résultat.** Les 47,88 min de recharge se situent entre 40 et 50 min. La présence de prolongations change donc la réponse.

**À revoir en priorité.** Savoir passer d’une quantité par unité de longueur à un total, isoler une inconnue dans un produit, distinguer puissance, énergie et charge électrique. Pour s’entraîner, refaire le calcul du fauteuil en partant de la consommation des deux moteurs pour remonter jusqu’aux batteries, puis vérifier que le choix reste identique.
