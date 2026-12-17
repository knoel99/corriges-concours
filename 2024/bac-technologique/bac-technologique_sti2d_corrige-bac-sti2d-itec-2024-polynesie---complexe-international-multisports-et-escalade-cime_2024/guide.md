# Bac technologique STI2D ITEC — Polynésie 2024 — Complexe international multisports et escalade (CIME) · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7607a405a6b8a6504c0a7c49b925f860835dcd16#diff-825db8e5f9f0bdfdec316155be87467f4cf7e9fed81f7c989dab052d507634b9) |

## Présentation du sujet

Le Complexe international multisports et escalade (CIME) de Troyes offre une aire adaptée au handisport et une structure d’escalade de niveau international. Au fil des **43 questions**, il faut passer d’une exigence concrète à une décision technique. Par exemple, la présence de 3 000 spectateurs change le débit d’air nécessaire, puis le nombre de caissons à installer.

L’épreuve dure **4 h**, calculatrice autorisée en mode examen ou de type collège sans mémoire. Les deux parties sont obligatoires, indépendantes et à traiter sur des copies séparées. Tous les documents réponses sont à rendre.

| Partie | Travail demandé | Temps indicatif |
|---|---|---|
| Commune, 12 points | Transport, poteau, ventilation, marquage lumineux et adressage IPv4 | 2 h 30 |
| Spécifique ITEC, 8 points | Choix d’un alliage pour le mousqueton et étude des mouvements d’une caméra | 1 h 30 |

**Organisation possible.** Dans la partie commune, consacrer environ 30 min à chaque étude, en gardant quelques minutes pour contrôler les tableaux. Dans la partie spécifique, prévoir 40 min pour le mousqueton et 50 min pour la caméra. Les questions 1.1, 2.1, 4.1 et A.1 permettent d’avancer par lecture directe. Les principaux points de vigilance sont le périmètre des consommations, la prise en compte du poids propre et les axes du schéma cinématique.

## Partie commune (12 points)

Les documents techniques (DT) fournissent les données de calcul. Les documents réponses (DR) indiquent les unités attendues.

## Partie 1 — Comment le complexe sportif « CIME » s’inscrit-il dans une démarche de développement durable ?

La comparaison porte sur **un aller de 186 km pour 91 personnes**. Il faut d’abord raisonner à l’échelle d’un véhicule, puis rapporter les chiffres au service rendu à toute la délégation.

**Rappel de cours.** L’énergie finale est celle livrée au véhicule. L’énergie primaire tient compte des ressources mobilisées en amont. Un rendement est le quotient de l’énergie obtenue par l’énergie fournie. Le coût dépend ici des quantités achetées à la pompe ou à la borne.

### Q1.1

> [!INDICATION]
> Rechercher dans la présentation une décision de construction, un bénéfice pour les usagers et une retombée pour le territoire.

#### Solution

| Pilier | Contribution du CIME |
|---|---|
| Environnemental | Les circuits courts d’approvisionnement réduisent les distances de transport des matériaux et les émissions de CO₂ associées. |
| Sociétal | L’aire adaptée au handisport et les places accessibles en tribune facilitent la participation des sportifs et des spectateurs en situation de handicap. |
| Économique | Les stages et les compétitions apportent une clientèle aux hôtels et restaurants de l’Aube. |

Les tribunes offrent notamment 50 places adaptées aux personnes à mobilité réduite.

### Q1.2

> [!INDICATION]
> Partir de la consommation d’un seul véhicule. Combien de fois le trajet représente-t-il la distance de référence du tableau ?

#### Solution

Pour une consommation $c$ aux 100 km, un véhicule consomme $c\,d/100$ sur la distance $d$ en kilomètres. Pour l’aller de 186 km, on obtient

$$
\begin{aligned}
V_{\mathrm{car}} &= 30{,}5\times\frac{186}{100} \\
&= 56{,}73\ \mathrm{L} \\
E_{\mathrm{van}} &= 20{,}8\times\frac{186}{100} \\
&= 38{,}688\ \mathrm{kWh}.
\end{aligned}
$$

Il faut **56,73 L de gazole par car** ou **38,69 kWh d’électricité par van** au centième près.

> [!METHODE]
> Garder 38,688 kWh pour la suite. La valeur 38,68 du document fourni est tronquée. À 186 km, chaque consommation doit être légèrement inférieure au double de celle annoncée pour 100 km.

### Q1.3

> [!INDICATION]
> Chercher le plus petit nombre de véhicules offrant au moins autant de places que de voyageurs.

> [!INDICATION]
> Une fois la flotte constituée, calculer la quantité totale achetée avant d’appliquer le prix unitaire.

#### Solution

Pour transporter 91 personnes, on arrondit le quotient de l’effectif par la capacité à l’entier supérieur.

$$
\begin{aligned}
n_{\mathrm{cars}} &= \left\lceil\frac{91}{61}\right\rceil \\
&= 2 \\
n_{\mathrm{vans}} &= \left\lceil\frac{91}{7}\right\rceil \\
&= 13.
\end{aligned}
$$

Pour une consommation unitaire $u$ sur le trajet et un tarif $p$, le coût vaut $C=n\,u\,p$. Le litre de gazole coûte 1,90 € et le kilowattheure électrique 0,2062 €.

$$
\begin{aligned}
C_{\mathrm{cars}} &= 2\times56{,}73\times1{,}90 \\
&\approx 215{,}57\ \text{euros} \\
C_{\mathrm{vans}} &= 13\times38{,}688\times0{,}2062 \\
&\approx 103{,}71\ \text{euros}.
\end{aligned}
$$

Le coût de l’énergie est donc de **215,57 € pour 2 cars** ou **103,71 € pour 13 vans**.

Les cars offrent 122 places, dont 31 restent vides. Les vans offrent exactement 91 places. Le corrigé officiel obtient 215,46 € en prenant 56,7 L par car. Pour les vans, il utilise 38,68 kWh par véhicule. Le montant affiché de 103,68 € correspond à la troncature du total de 103,685608 €.

> [!METHODE]
> Un nombre de véhicules se calcule par excès. Un prix total se calcule avec les valeurs non arrondies, puis s’arrondit au centime.

### Q1.4

> [!INDICATION]
> Commencer par convertir les litres de gazole consommés par kilomètre en énergie finale par kilomètre.

> [!INDICATION]
> Écrire le rendement du raffinage sous forme de fraction. Quelle énergie doit être la plus grande, celle entrant dans la raffinerie ou celle livrée au véhicule ?

#### Solution

Les 0,305 L de gazole consommés par kilomètre contiennent 2,9951 kWh. On divise par le rendement pour remonter à l’énergie primaire.

Avec un pouvoir énergétique $e$ de 9,82 kWh par litre et un rendement de raffinage $\eta$ de 94 %, la consommation primaire kilométrique d’un car vaut

$$
\begin{aligned}
q_{\mathrm{car}} &= \frac{c_{\mathrm{car}}\,e}{100\,\eta} \\
&= \frac{30{,}5\times9{,}82}{100\times0{,}94} \\
&\approx 3{,}186\ \mathrm{kWh_{ep}\,km^{-1}}.
\end{aligned}
$$

Le car demande donc **environ 3,2 kWh d’énergie primaire par kilomètre**. Le van consomme 0,71 kWh d’énergie primaire par kilomètre. À pleine occupation, on divise chaque consommation par le nombre de places.

$$
\begin{aligned}
q_{\mathrm{car,pass}} &= \frac{q_{\mathrm{car}}}{61} \\
&\approx 0{,}0522\ \mathrm{kWh_{ep}\,km^{-1}\,passager^{-1}} \\
q_{\mathrm{van,pass}} &= \frac{0{,}71}{7} \\
&\approx 0{,}1014\ \mathrm{kWh_{ep}\,km^{-1}\,passager^{-1}}.
\end{aligned}
$$

**À plein, le car consomme par passager et par kilomètre environ la moitié de l’énergie primaire du van.**

> [!METHODE]
> L’indice « ep » désigne l’énergie primaire. Pour le van, la valeur de 0,71 du tableau intègre déjà la conversion.

### Q1.5

> [!INDICATION]
> Vérifier si tous les sièges sont occupés avant de réutiliser les résultats par passager.

> [!INDICATION]
> Compter les kilomètres parcourus par l’ensemble des véhicules d’une même flotte.

#### Solution

Pour la délégation, l’énergie primaire totale est $E_{\mathrm{p}}=n\,d\,q$, avec $q$ par véhicule. Les deux cars parcourent chacun les 186 km, même si 31 places restent libres.

$$
\begin{aligned}
E_{\mathrm{p,cars}} &= 2\times186\times\frac{30{,}5\times9{,}82}{100\times0{,}94} \\
&\approx 1\,185{,}3\ \mathrm{kWh_{ep}} \\
E_{\mathrm{p,vans}} &= 13\times186\times0{,}71 \\
&= 1\,716{,}78\ \mathrm{kWh_{ep}}.
\end{aligned}
$$

On trouve donc **environ 1 185 kWh d’énergie primaire en car et 1 717 kWh en van**. En multipliant les valeurs par place arrondies à 0,052 et 0,101 par les 186 km et par les nombres de places offertes, 122 et 91, on retrouve respectivement environ 1 180 et 1 710 kWh d’énergie primaire.

Par passager **effectivement transporté**, les deux cars donnent

$$
\begin{aligned}
q_{\text{car, réel}} &= \frac{2q_{\mathrm{car}}}{91} \\
&\approx 0{,}0700\ \mathrm{kWh_{ep}\,km^{-1}\,passager^{-1}}.
\end{aligned}
$$

Pour les vans, tous les sièges sont occupés. La valeur par voyageur reste celle de Q1.4.

> [!PIEGE]
> Multiplier la valeur par place d’un car plein par les seuls 91 voyageurs négligerait les places vides, alors que le second car effectue bien le trajet entier.

### Q1.6

> [!INDICATION]
> Relever l’unité de chaque indicateur. Les émissions données dans le tableau sont-elles rapportées au voyage, à un kilomètre ou à une personne ?

#### Solution

Les émissions directes de l’aller valent $M=n\,d\,f$, où $f$ est le facteur d’émission kilométrique d’un véhicule. Pour les deux cars, la conversion des grammes en kilogrammes donne

$$
\begin{aligned}
M_{\mathrm{cars}} &= \frac{2\times186\times1\,409}{1\,000} \\
&= 524{,}148\ \mathrm{kg}\ \text{éq.}\ \mathrm{CO_2}.
\end{aligned}
$$

| Critère pour l’aller | 2 cars | 13 vans électriques |
|---|---:|---:|
| Coût de l’énergie | 215,57 € | 103,71 € |
| Énergie primaire de la délégation | 1 185 kWh | 1 717 kWh |
| Émissions directes par véhicule et par km | 1 409 g éq. CO₂ | 0 g éq. CO₂ |
| Émissions directes de la délégation | 524 kg éq. CO₂ | 0 kg éq. CO₂ |

**Les vans électriques sont préférables pour le coût et les émissions directes en circulation. Les cars consomment moins d’énergie primaire.** Le choix environnemental dépend donc du critère privilégié. Une comparaison sur le cycle de vie intégrerait la fabrication des véhicules et des batteries ainsi que la production de l’électricité. Adapter la capacité des véhicules au groupe et éviter les retours à vide réduiraient les consommations.

À partir des valeurs avant arrondi, l’économie sur la facture atteint environ 52 % en choisissant les vans. Dans l’autre sens, les deux cars demandent environ 31 % d’énergie primaire de moins que les treize vans. Ces pourcentages ont des bases de comparaison différentes.

## Partie 2 — Dans une démarche d’éco-conception, comment optimiser le choix des matériaux afin de réduire l’impact environnemental de la construction du bâtiment « CIME » ?

Le bureau d’étude compare trois poteaux de même longueur et de sections différentes. Leur poids propre influe sur la compression. Le classement doit aussi tenir compte de la masse et du bilan carbone.

**Rappel de cours.** La masse se calcule par $m=\rho V$ et le poids par $P=mg$. En compression simple, l’effort rapporté à l’aire de la section donne la valeur absolue de la contrainte normale. Le modèle écarte ici la flexion et le flambement.

### Q2.1

> [!INDICATION]
> Dans le DT2, repérer la caractéristique qui suffit à exclure une des deux solutions avant tout calcul de résistance.

#### Solution

Le DT2 donne une longueur maximale de 7 m pour un poteau en pin massif. Le collage de planches en longueur et en épaisseur permet d’atteindre 45 m en pin lamellé-collé. **Seul le lamellé-collé permet de réaliser le poteau de 12 m parmi les deux solutions en pin.**

### Q2.2

> [!INDICATION]
> Imaginer le poteau comme un prisme de section constante. Le DR1 donne déjà l’aire utile, y compris pour le profilé HEA.

> [!INDICATION]
> Pour convertir une surface, élever au carré le facteur de conversion des longueurs.

#### Solution

Pour une section constante $S$ exprimée en mm² et une longueur $L$ de 12 m, le volume en m³ et la masse en kg sont donnés par

$$
\begin{aligned}
V &= S\times10^{-6}\times L \\
m &= \rho V.
\end{aligned}
$$

**DR1 — Volumes et masses des poteaux**

| Matériau | Section (mm²) | Masse volumique (kg/m³) | Volume (m³) | Masse (kg) |
|---|---:|---:|---:|---:|
| Bois lamellé-collé | 120 000 | 430 | 1,44 | **619,2** |
| Acier de construction HEA | 8 000 | 7 850 | 0,096 | **753,6** |
| Béton armé à ultra-haute performance | 160 000 | 2 500 | 1,92 | **4 800** |

Pour la ligne de l’acier, la section de 0,008 m² donne

$$
\begin{aligned}
V_{\mathrm{acier}} &= 0{,}008\times12 \\
&= 0{,}096\ \mathrm{m^3} \\
m_{\mathrm{acier}} &= 7\,850\times0{,}096 \\
&= 753{,}6\ \mathrm{kg}.
\end{aligned}
$$

Les masses à inscrire au kilogramme près sont 619 kg, 754 kg et 4 800 kg.

> [!PIEGE]
> La section HEA ne remplit pas tout son rectangle extérieur. Utiliser les 8 000 mm² de matière donnés par le DR1.

### Q2.3

> [!INDICATION]
> Considérer une coupe juste au-dessus du sol. Quelles charges sont situées au-dessus de cette coupe ?

> [!INDICATION]
> Conserver la section en mm² pour que le quotient de l’effort en newtons par la section se lise directement en MPa.

#### Solution

Le pied du poteau supporte les 19 600 N de la charge $F$ en tête (figure 3) et le poids propre du poteau. On prend $g\simeq10\ \mathrm{N/kg}$. En valeur absolue, la contrainte maximale en compression vaut

$$
\begin{aligned}
N_{\mathrm{pied}} &= F+mg \\
\sigma &= \frac{N_{\mathrm{pied}}}{S}.
\end{aligned}
$$

**DR1 — Contraintes de compression**

Pour les efforts en N et les sections en mm², on utilise $1\ \mathrm{N/mm^2}=1\ \mathrm{MPa}$.

| Matériau | Poids (N) | Effort au pied (N) | Contrainte (MPa) |
|---|---:|---:|---:|
| Bois | 6 192 | 25 792 | **0,21** |
| Acier | 7 536 | 27 136 | **3,39** |
| Béton armé | 48 000 | 67 600 | **0,42** |

Pour le poteau en béton, le poids propre dépasse à lui seul la charge en tête. On obtient

$$
\begin{aligned}
\sigma_{\text{béton}} &= \frac{19\,600+4\,800\times10}{160\,000}\ \mathrm{MPa} \\
&= 0{,}4225\ \mathrm{MPa}.
\end{aligned}
$$

L’acier subit la contrainte la plus élevée. Sa section ne représente qu’un vingtième de celle du béton.

> [!METHODE]
> L’approximation de 10 N/kg permet de retrouver le DR1. Avec 9,81 N/kg, la contrainte d’acier arrondie vaut 3,37 MPa. Le classement reste inchangé.

### Q2.4

> [!INDICATION]
> Utiliser la limite élastique de chaque matériau pour calculer la contrainte qu’on accepte avec la sécurité demandée.

> [!INDICATION]
> Contrôler le sens de l’inégalité en imaginant qu’on diminue l’effort appliqué.

#### Solution

Pour un coefficient de sécurité de 2, la contrainte doit rester au plus égale à la moitié de la limite élastique.

$$
\boxed{\sigma\leqslant\frac{\sigma_e}{2}}
$$

| Matériau | Contrainte (MPa) | Limite élastique (MPa) | Contrainte admissible (MPa) | Vérification |
|---|---:|---:|---:|---|
| Bois | 0,21 | 32 | 16 | Conforme |
| Acier | 3,39 | 295 | 147,5 | Conforme |
| Béton armé | 0,42 | 60 | 30 | Conforme |

**Les trois poteaux vérifient le critère de compression simple.** La masse influe aussi sur les charges transmises aux fondations. Le bilan carbone permet de départager les solutions sur le plan environnemental.

Le coefficient disponible vérifie donc

$$
\frac{\sigma_e}{\sigma}\geqslant 2
$$

Pour l’acier, ce quotient vaut environ 87. Même le plus petit des trois coefficients disponibles dépasse largement 2.

> [!PIEGE]
> Quand le chargement diminue, la marge de résistance augmente. Ce test permet de retrouver le sens de l’inégalité.

### Q2.5

> [!INDICATION]
> Pour chaque colonne du DR2, décider si une grande valeur est favorable ou défavorable.

> [!INDICATION]
> Comparer la résistance à la contrainte réellement subie. Pour le bilan carbone du poteau entier, contrôler l’unité de masse du DR1.

#### Solution

On attribue 3 points au meilleur résultat de chaque colonne, 2 au suivant et 1 au dernier. La marge mécanique $\sigma_e/\sigma$, calculée avant arrondi, vaut environ 149 pour le bois, 87 pour l’acier et 142 pour le béton. Les bilans par tonne du DR1 sont respectivement de −47,2, +2 211 et +159 kg éq. CO₂.

**DR2 — Classement des trois solutions**

| Matériau | Masse | Performances mécaniques | Bilan carbone | Total |
|---|---:|---:|---:|---:|
| Bois lamellé-collé | 3 | 3 | 3 | **9** |
| Acier de construction | 2 | 1 | 1 | **4** |
| Béton armé | 1 | 2 | 2 | **5** |

On retrouve le classement carbone en comparant les poteaux entiers. Si $b$ désigne le bilan en kg éq. CO₂ par tonne, le bilan d’un poteau de masse $m$ en kg vaut

$$
B=b\,\frac{m}{1\,000}.
$$

| Matériau | Masse en tonnes | Bilan par poteau (kg éq. CO₂) |
|---|---:|---:|
| Bois | 0,6192 | −29,2 |
| Acier | 0,7536 | +1 666,2 |
| Béton armé | 4,8 | +763,2 |

La valeur négative pour le bois se rapporte au périmètre du DR1.

> [!METHODE]
> Une grande limite élastique ne garantit pas à elle seule une grande marge. La section et le poids du poteau interviennent dans la contrainte d’étude.

### Q2.6

> [!INDICATION]
> Faire la somme des trois notes, puis revenir aux résultats physiques et environnementaux pour justifier le choix.

#### Solution

**Le choix du bois lamellé-collé est justifié avec 9 points sur 9**, devant le béton armé (5) et l’acier (4). Le poteau en bois est le plus léger, garde la plus grande marge en compression simple et présente le bilan carbone le plus favorable du DR1. Cette vérification porte sur le modèle du sujet, qui exclut le flambement et la flexion.

Le bois arrive premier sur chaque critère. Donner plus de poids à l’une des trois colonnes ne modifierait donc pas le choix.

## Partie 3 — Comment assurer efficacement le renouvellement d’air du bâtiment « CIME » ?

Les effectifs déterminent le débit à fournir. Il reste à vérifier la vitesse de l’air et la filtration de la magnésie.

**Rappel de cours.** Un débit volumique est un volume par unité de temps. Dans une section de passage $S$, un fluide de vitesse moyenne $v$ a pour débit $q_v=Sv$. Des caissons en parallèle se partagent le débit total.

### Q3.1

> [!INDICATION]
> Séparer les occupants en deux groupes selon leur activité. Quelle colonne du DT3 faut-il prendre pour chacun ?

> [!INDICATION]
> Pour chaque sport, additionner les besoins des joueurs, des remplaçants et du public. Déterminer ensuite quelles situations peuvent se produire simultanément.

#### Solution

Le DT3 donne 5 joueurs et 12 remplaçants au basket, 7 joueurs et 7 remplaçants au handball. Au tennis, le double est le cas le plus exigeant.

D’après le DT3, il faut 25 m³/h par sportif, remplaçants compris, et 18 m³/h par spectateur. Pour $n_j$ sportifs et $n_s$ spectateurs, le débit d’air neuf en m³/h vaut

$$
Q=25n_j+18n_s.
$$

**DR3 — Débits d’air neuf**

| Sport | Sportifs | Débit sportifs (m³/h) | Spectateurs | Débit public (m³/h) | Total (m³/h) |
|---|---:|---:|---:|---:|---:|
| Tennis en double | 4 | 100 | 500 | 9 000 | 9 100 |
| Basket | 17 | 425 | 500 | 9 000 | 9 425 |
| Handball | 14 | 350 | 500 | 9 000 | 9 350 |
| Escalade | 4 | 100 | 3 000 | 54 000 | 54 100 |

Le tennis en simple nécessite 9 050 m³/h. L’escalade internationale impose le débit maximal, soit **54 100 m³/h**.

Les sièges supplémentaires portent le public à 3 000 spectateurs au total. La ligne déterminante donne

$$
\begin{aligned}
Q_{\mathrm{escalade}} &= 25\times4+18\times3\,000 \\
&= 54\,100\ \mathrm{m^3/h}.
\end{aligned}
$$

> [!PIEGE]
> Les épreuves ne se déroulent pas simultanément. Additionner les quatre besoins conduirait à surdimensionner la centrale de traitement d’air.

### Q3.2

> [!INDICATION]
> Distinguer le besoin lié aux occupants du débit de dimensionnement précisé avant la question. Pour minimiser le nombre de caissons, chercher le débit unitaire le plus élevé du DT4.

#### Solution

Le débit de dimensionnement est porté à 60 000 m³/h pour tenir compte des pertes de charge. Le SIE20 offre le plus fort débit du DT4, soit 20 000 m³/h. Le nombre minimal de caissons en parallèle vaut

$$
\begin{aligned}
n_{\min} &= \left\lceil\frac{Q_{\text{demandé}}}{Q_{\mathrm{SIE20}}}\right\rceil \\
&= \left\lceil\frac{60\,000}{20\,000}\right\rceil \\
&= 3.
\end{aligned}
$$

Il faut **trois caissons SIE20** de dimensions extérieures 2 556 × 940 × 605 mm.

Deux SIE20 ne fourniraient que 40 000 m³/h. Même deux SIE20 et un SIE16 plafonneraient à 56 000 m³/h.

### Q3.3

> [!INDICATION]
> Faire correspondre le débit utilisé et la surface que traverse l’air. Les dimensions utiles sont celles du passage intérieur.

> [!INDICATION]
> Ramener le débit à la seconde et les dimensions au mètre, puis lire la colonne « Salle de sport » du DT5.

#### Solution

La section intérieure vaut 2,38425 m² et le débit par branche environ 5,56 m³/s.

Dans chaque caisson, le débit $q_v$ traverse la section intérieure de largeur $l$ et de hauteur $h$.

$$
\begin{aligned}
v &= \frac{q_v}{lh} \\
&= \frac{20\,000/3\,600}{2{,}550\times0{,}935} \\
&\approx 2{,}33\ \mathrm{m\,s^{-1}}.
\end{aligned}
$$

**La vitesse est inférieure à la limite de 4 m/s fixée pour une salle de sport** par le DT5. Aucune gêne sonore liée à une vitesse excessive de l’air n’est donc attendue.

Les sportifs déficients visuels ont notamment besoin de distinguer les repères sonores du jeu.

> [!PIEGE]
> Diviser le débit total de la CTA par la section d’un seul caisson triplerait la vitesse calculée.

### Q3.4

> [!INDICATION]
> Dans le DT6, éliminer d’abord les références dont la section ou le débit sont insuffisants. Comparer ensuite la finesse de filtration et la perte de charge.

#### Solution

Les filtres B5, B7 et UG7 ont une largeur de 1 250 mm et un débit nominal de 11 000 m³/h. Aucune de ces trois références ne convient pour équiper seule un caisson SIE20.

La magnésie comporte des particules de moins de 10 µm. Pour la section de 2 550 × 935 mm et un débit de 20 000 m³/h, le DT6 propose trois filtres de largeur adaptée.

| Filtre | Classe | Débit nominal (m³/h) | Perte de charge initiale (Pa) | Décision |
|---|---|---:|---:|---|
| A5 | PM10 | 22 500 | 50 | Seuil trop élevé pour les particules visées |
| A7 | PM2,5 | 22 500 | 85 | Retenu |
| UF7 | PM1 | 22 500 | 120 | Dépasse la limite de 100 Pa |

On choisit **le filtre A7 PM2,5**, de profondeur 600 mm. Il permet de retenir des particules plus fines que le filtre A5 tout en respectant le débit et la perte de charge imposés.

L’écart entre la limite et la perte de charge initiale vaut 15 Pa. Dans la classification simplifiée du DT6, le seuil de 2,5 µm permet de traiter notamment la fraction comprise entre 2,5 et 10 µm. Le document ne garantit pas la rétention de toute particule plus petite.

### Q3.5

> [!INDICATION]
> Présenter la solution d’ensemble en associant chaque élément retenu à la contrainte qu’il permet de respecter.

#### Solution

**La centrale de traitement d’air (CTA) comporte trois caissons SIE20 en parallèle, chacun équipé d’un filtre A7.** Leurs débits cumulés atteignent 60 000 m³/h pour un besoin maximal de 54 100 m³/h. La vitesse de 2,33 m/s et la perte de charge initiale de 85 Pa par branche respectent les limites retenues.

L’excédent du débit nominal sur le besoin d’air neuf est de 5 900 m³/h. Dans ce montage en parallèle, l’air d’une branche traverse un seul filtre. On ne triple donc pas la perte de charge initiale du filtre.

## Partie 4 — Comment matérialiser sur l’aire multisports du bâtiment « CIME » un marquage au sol adapté au handisport ?

Le tracé sélectionné détermine la longueur de ruban à alimenter. Le programme empêche ensuite la superposition de tracés.

**Rappel de cours.** Une puissance linéique s’exprime en W/m. Sa multiplication par la longueur réellement éclairée donne la puissance électrique totale. En commande logique, un bouton peut signaler un appui par un niveau haut ou bas selon son câblage.

### Q4.1

> [!INDICATION]
> Se placer successivement du point de vue d’un joueur qui suit les limites du terrain et de l’opérateur qui prépare le match suivant.

#### Solution

Les rubans de diodes électroluminescentes (DEL) encastrés dans le sol permettent **d’afficher uniquement le tracé du sport sélectionné**. Les joueurs et les spectateurs repèrent mieux les limites du terrain. L’opérateur change le tracé depuis le pupitre et le revêtement diffuse la lumière sans éblouir les sportifs.

### Q4.2

> [!INDICATION]
> Dans les DT7 et DT8, classer les caractéristiques suivant ce qu’elles décrivent, par mètre, par ruban entier ou par bloc.

> [!INDICATION]
> Calculer séparément la longueur utilisée et le nombre de rubans à acheter. Seule la première sert à déterminer la puissance consommée.

#### Solution

Pour une longueur installée $L$ en mètres, le DT7 indique 320 DEL et 8 W par mètre. Chaque ruban de 5 m est découpable. Le DT8 prévoit des blocs de 24 V et 400 W.

$$
\begin{aligned}
N_{\mathrm{DEL}} &= 320L \\
n_{\mathrm{rubans}} &= \left\lceil\frac{L}{5}\right\rceil \\
P &= 8L \\
n_{\mathrm{blocs}} &= \left\lceil\frac{P}{400}\right\rceil .
\end{aligned}
$$

**DR4 — Équipement par aire de jeu**, en comptant séparément les approvisionnements de chaque tracé.

| Sport fauteuil | Longueur (m) | DEL | Équivalents de 5 m | Rubans entiers à prévoir | Puissance (W) | Blocs |
|---|---:|---:|---:|---:|---:|---:|
| Foot | 156 | 49 920 | 31,2 | 32 | 1 248 | **4** |
| Basket | 258 | 82 560 | 51,6 | 52 | 2 064 | **6** |
| Hand | 217 | 69 440 | 43,4 | 44 | 1 736 | **5** |
| Tennis | 147 | 47 040 | 29,4 | 30 | 1 176 | **3** |

Pour le foot, 31 rubans entiers couvrent 155 m. Un mètre est prélevé sur le 32e ruban, ce que permet le pas de coupe de 5 cm. Sur l’aire de jeu, 156 m sont effectivement alimentés. On vérifie les deux dernières colonnes par

$$
\begin{aligned}
P_{\mathrm{foot}} &= 8\times156 \\
&= 1\,248\ \mathrm{W} \\
\frac{P_{\mathrm{foot}}}{400\ \mathrm{W}} &= 3{,}12.
\end{aligned}
$$

Trois blocs ne fourniraient que 1 200 W. Il en faut donc quatre. Pour le basket, le hand et le tennis, les quotients de puissance valent respectivement 5,16, 4,34 et 2,94.

Il faut aussi respecter le courant maximal de 16,5 A du DT8, qui limite la puissance à 396 W par bloc sous 24 V. En répartissant également les longueurs, on alimente 39 m par bloc pour le foot, 43 m pour le basket, 43,4 m pour le hand et 49 m pour le tennis. Les quatre longueurs sont des multiples du pas de coupe de 5 cm. Le tennis impose la plus forte puissance par bloc, soit 392 W. Son courant reste inférieur à la limite.

$$
\begin{aligned}
I_{\text{bloc, tennis}} &= \frac{P_{\mathrm{tennis}}}{3U} \\
&= \frac{1\,176}{3\times24}\ \mathrm{A} \\
&\approx 16{,}33\ \mathrm{A}.
\end{aligned}
$$

> [!PIEGE]
> Ne pas compter les DEL des chutes dans la puissance installée. Les fractions de ruban du DR4 décrivent une longueur utilisée, alors que le stock se compte en rubans entiers.

### Q4.3

> [!INDICATION]
> Suivre le fil « Sortie Stop » sur le DT10. À quel potentiel est-il relié quand le contact est ouvert, puis fermé ?

#### Solution

Sur le DT10, la résistance $R_1$ de 10 kΩ relie la sortie Stop au +5 V. L’appui ferme le contact entre cette sortie et la masse.

| État du bouton Stop | $V_{\mathrm{Stop}}$ | Niveau logique $NL_{\mathrm{Stop}}$ |
|---|---:|---:|
| Relâché | 5 V | **1** |
| Appuyé | 0 V | **0** |

La commande d’arrêt est **active au niveau bas**.

Au repos, le courant absorbé par l’entrée logique est supposé négligeable. La chute de tension aux bornes de $R_1$ est donc presque nulle. Lors de l’appui, le contact fermé impose le potentiel de masse et $R_1$ limite le courant.

> [!METHODE]
> Dans une entrée avec résistance de tirage au niveau haut, le passage du repos à l’appui se traduit par un front descendant.

### Q4.4

> [!INDICATION]
> Dans le DT11, distinguer la boucle permanente, la boucle de choix et l’interruption. Relever les endroits où la variable temporaire est modifiée.

> [!INDICATION]
> Suivre une branche où un sport est choisi puis le chemin emprunté si aucun bouton n’est enfoncé. Rechercher ce qui autorise un nouveau choix.

#### Solution

**DR5 — Programme principal**

```text
Début
  Éteindre tous les rubans des aires de jeu
  X ← 0
  Autoriser les interruptions externes
  Tant que vrai
    Tant que X = 0
      Si BP Foot appuyé alors
        Allumer la DEL Foot et les rubans du foot fauteuil
        X ← 1
      Sinon si BP Basket appuyé alors
        Allumer la DEL Basket et les rubans du basket fauteuil
        X ← 1
      Sinon si BP Hand appuyé alors
        Allumer la DEL Hand et les rubans du hand fauteuil
        X ← 1
      Sinon si BP Tennis appuyé alors
        Allumer la DEL Tennis et les rubans du tennis fauteuil
        X ← 1
      Fin si
    Fin tant que
  Fin tant que
Fin
```

**DR5 — Interruption déclenchée par l’appui sur Stop**

```text
Début interruption
  Éteindre toutes les DEL témoins
  Éteindre tous les rubans des aires de jeu
  X ← 0
  Retour au programme principal
Fin interruption
```

**Un seul tracé reste allumé.** La mise à 1 de $X$ bloque toute nouvelle sélection jusqu’à l’appui sur Stop. L’interruption remet $X$ à zéro et rend le choix d’un sport de nouveau possible.

Pour chaque sport, la branche « non » mène au bouton suivant ou, après Tennis, au test sur $X$. La branche « oui » allume le témoin, puis les rubans, et affecte 1 à $X$.

| Essai de fonctionnement | Valeur de $X$ après l’événement | Résultat |
|---|---:|---|
| Démarrage | 0 | Aucun tracé |
| Appui sur Basket | 1 | Seul le basket s’affiche |
| Appui sur Hand sans arrêt préalable | 1 | Le basket reste affiché |
| Appui sur Stop | 0 | Tous les témoins et rubans s’éteignent |
| Nouvel appui sur Hand | 1 | Seul le hand s’affiche |

> [!METHODE]
> Le losange teste la valeur de $X$. Le rectangle d’affectation la modifie.

### Q4.5

> [!INDICATION]
> Reprendre le quotient qui sert à compter les blocs. Puis chercher une interface capable d’afficher l’état du système en même temps qu’elle reçoit les choix.

#### Solution

Pour réduire le nombre de blocs, on peut **augmenter la puissance disponible par bloc sous 24 V** en changeant de gamme, puisque celle du DT8 est limitée à 400 W. On peut aussi choisir des rubans consommant moins par mètre à éclairement équivalent. Un **écran tactile** permettrait de choisir le sport, de visualiser le tracé actif et de commander son extinction.

Par exemple, pour alimenter le basket avec cinq blocs au lieu de six, il faudrait que chacun puisse fournir au moins $2\,064/5$ W en moyenne, soit 412,8 W. Cette valeur dépasse les 400 W du matériel proposé.

## Partie 5 — Comment le réseau informatique contribue au fonctionnement des différents systèmes pluritechnologiques du bâtiment « CIME » ?

Le réseau local relie des équipements répartis entre trois sous-réseaux. L’étude utilise le plan d’adressage du DT12 puis la trame fournie par le DT13.

**Rappel de cours.** Une adresse IPv4 contient 32 bits. Un masque /24 réserve les 24 premiers au préfixe et laisse le dernier octet aux hôtes. Dans une trame Ethernet, les adresses MAC identifient les interfaces sur la liaison. L’en-tête IPv4 contient ses propres adresses de source et de destination.

### Q5.1

> [!INDICATION]
> Repérer la partie de l’adresse fixée par le masque et celle que l’on peut choisir pour chaque appareil.

#### Solution

Avec le masque `255.255.255.0`, les six équipements doivent partager le préfixe `172.16.3` et disposer de numéros d’hôte distincts, compris entre 1 et 254. **Un adressage possible** est le suivant.

| Équipement | Adresse IPv4 |
|---|---|
| Automate de traitement de l’air | `172.16.3.10` |
| Automate de chauffage | `172.16.3.20` |
| Automate du plancher lumineux | `172.16.3.30` |
| Automate d’éclairage | `172.16.3.40` |
| Automate de contrôle d’accès | `172.16.3.50` |
| Console de supervision des automates | `172.16.3.60` |

Le pas de dix est facultatif.

### Q5.2

> [!INDICATION]
> Compter les combinaisons du dernier octet, y compris celle où tous les bits sont nuls.

> [!INDICATION]
> Distinguer le nombre total d’adresses, le nombre d’adresses d’hôtes et le nombre d’adresses encore libres.

#### Solution

Le préfixe /24 laisse 8 bits pour l’hôte. On exclut l’adresse de réseau `172.16.3.0`, l’adresse de diffusion `172.16.3.255` et les six adresses attribuées.

$$
\begin{aligned}
N_{\mathrm{libres}} &= 2^{32-24}-2-6 \\
&= 248.
\end{aligned}
$$

**Il reste 248 adresses disponibles.**

> [!PIEGE]
> Le nombre 254 désigne la capacité initiale en hôtes du sous-réseau. Il faut encore retirer les adresses déjà attribuées.

### Q5.3

> [!INDICATION]
> Choisir un appareil du sous-réseau sécurité sur le DT12. Appliquer le masque bit à bit, puis ne modifier que les bits réservés à l’hôte.

#### Solution

La caméra de l’accueil a pour adresse `172.16.2.1/24` et pour masque `255.255.255.0`. L’opération ET bit à bit entre l’adresse et le masque conserve les trois premiers octets et annule le dernier. Pour la diffusion, les huit bits d’hôte sont mis à 1.

- **Adresse du sous-réseau sécurité** — `172.16.2.0`.
- **Adresse de diffusion** — `172.16.2.255`.

Le détail binaire du dernier octet suffit à justifier les deux opérations.

| Opération | Dernier octet en binaire | Valeur décimale |
|---|---|---:|
| Adresse de la caméra | `00000001` | 1 |
| Masque /24 | `00000000` | 0 |
| Résultat du ET bit à bit | `00000000` | 0 |
| Tous les bits d’hôte à 1 | `11111111` | 255 |

### Q5.4

> [!INDICATION]
> Identifier l’émetteur de la requête. Repérer dans le synoptique du DT13 les deux champs qui lui correspondent.

> [!INDICATION]
> Les nombres à gauche du relevé repèrent le début des lignes en hexadécimal. Ajouter le numéro de colonne pour situer chaque octet.

#### Solution

Le portable du technicien émet la requête ICMP du DT13. Les six octets source de l’en-tête Ethernet, aux positions hexadécimales `0006` à `000B`, donnent l’**adresse MAC `54-BF-64-87-72-97`**.

Les quatre octets source IPv4, aux positions `001A` à `001D`, donnent **`AC-10-01-0A`**. L’adresse **IPv4 en décimal** est **`172.16.1.10`**.

| Octet hexadécimal | Décomposition en base 16 | Valeur décimale |
|---|---|---:|
| `AC` | $10\times16+12$ | 172 |
| `10` | $1\times16+0$ | 16 |
| `01` | $0\times16+1$ | 1 |
| `0A` | $0\times16+10$ | 10 |

La destination `AC 10 01 C8` est l’imprimante, à l’adresse `172.16.1.200`.

> [!PIEGE]
> Dans l’en-tête Ethernet, la première adresse MAC rencontrée est celle de destination. Dans l’en-tête IPv4, l’adresse source vient en premier.

### Q5.5

> [!INDICATION]
> Comparer le préfixe de chaque poste en colonne avec celui de chaque appareil en ligne. Quelle condition du rapport d’expertise empêche de passer d’un préfixe à l’autre ?

#### Solution

L’accueil et l’imprimante appartiennent à `172.16.1.0/24`. La console vidéo et le serveur de stockage appartiennent à `172.16.2.0/24`. L’automate d’éclairage et sa console appartiennent à `172.16.3.0/24`.

Les trois sous-réseaux /24 partagent le même segment Ethernet. En l’absence de routage entre eux, **seuls les équipements du même sous-réseau IP communiquent directement**.

**DR6 — Matrice de communication**

| Équipement | Ordinateur de l’accueil | Console vidéo | Console des automates |
|---|:---:|:---:|:---:|
| Imprimante | OUI | NON | NON |
| Serveur de stockage vidéo | NON | OUI | NON |
| Automate d’éclairage | NON | NON | OUI |

Le texte extrait comporte une ligne supplémentaire « Passerelle Internet » avec les réponses OUI, OUI, OUI. Elle ne figure pas sur le DR6 à compléter. L’adresse `172.16.0.254/16` du DT12 est extérieure aux trois /24 vus par les postes. Leur accès à cette passerelle ne peut être déduit du seul schéma.

> [!PIEGE]
> Un commutateur transporte des trames sur le réseau local. La présence d’un même commutateur sur le trajet ne garantit pas un routage entre deux sous-réseaux IP.

## Partie spécifique — Innovation technologique et éco-conception (8 points)

Les documents techniques spécifiques (DTS) et les documents réponses spécifiques (DRS) ont leur propre numérotation.

## Partie A — Comment peut-on assurer la sécurité d’un grimpeur ?

On passe du modèle de la poutre à celui du mousqueton complet pour choisir une nuance d’aluminium.

**Rappel de cours.** En traction simple, la contrainte normale moyenne est le quotient de l’effort normal par l’aire de la section droite. Un modèle par éléments finis découpe la pièce en petits éléments et fournit une carte des contraintes. La valeur maximale sur cette carte peut être bien supérieure à la contrainte moyenne de la poutre.

### QA.1

> [!INDICATION]
> Lire les pictogrammes du DTS1 en tenant compte à la fois de l’état du doigt et de la direction des flèches. Observer ensuite si les extrémités de la poutre se rapprochent ou s’écartent.

#### Solution

Le pictogramme « doigt ouvert » du DTS1 indique 7 kN. L’effort normal retenu pour l’étude est donc **7 000 N**. Les deux forces axiales opposées du DTS2 tendent à allonger la poutre. Il faut entourer **traction** sur le DRS1.

Les 23 kN correspondent au doigt fermé et les 8 kN au chargement sur le petit axe. La cote de 23 mm est une longueur d’ouverture.

> [!PIEGE]
> Lorsqu’on coupe fictivement la poutre en deux, une seule force extérieure agit sur chaque moitié. Les deux forces d’extrémité ne s’additionnent donc pas pour calculer l’effort normal.

### QA.2

> [!INDICATION]
> Sur la coupe A–A, isoler les surfaces hachurées par des traits verticaux passant aux changements de hauteur.

> [!INDICATION]
> Calculer la largeur manquante à partir de la largeur totale. Pour la hauteur centrale, exploiter la symétrie par rapport au trait d’axe.

#### Solution

La cote de retrait de 1,5 mm est donnée par rapport au bord de hauteur 9 mm. La symétrie de la coupe donne le même retrait en haut et en bas. Pour la partie centrale, on obtient

$$
\begin{aligned}
b_{\text{âme}} &= 12-5-3 \\
&= 4\ \mathrm{mm} \\
h_{\text{âme}} &= 9-2\times1{,}5 \\
&= 6\ \mathrm{mm}.
\end{aligned}
$$

| Rectangle | Largeur (mm) | Hauteur (mm) | Aire (mm²) |
|---|---:|---:|---:|
| Gauche | 5 | 10 | 50 |
| Âme centrale | 4 | 6 | 24 |
| Droit | 3 | 9 | 27 |

$$
\boxed{S=101\ \mathrm{mm^2}}
$$

> [!METHODE]
> Le rectangle extérieur de 12 mm sur 10 mm a une aire de 120 mm². L’aire de matière doit lui être inférieure car la section présente deux évidements et un côté moins haut.

### QA.3

> [!INDICATION]
> Associer l’effort à l’aire de la section qui le transmet. Choisir des unités permettant une lecture directe en MPa.

#### Solution

Dans le modèle de traction simple, la contrainte normale moyenne vaut

$$
\begin{aligned}
\sigma &= \frac{N}{S} \\
&= \frac{7\,000}{101}\ \mathrm{N/mm^2} \\
&\approx 69{,}3\ \mathrm{MPa}.
\end{aligned}
$$

**La contrainte nominale est de 69,3 MPa.** Pour vérifier l’unité, 1 mm² représente un millionième de m². Une force de 1 N répartie sur 1 mm² correspond donc à un million de pascals, soit 1 MPa.

### QA.4

> [!INDICATION]
> Traduire la sécurité exigée en résistance minimale du matériau.

> [!INDICATION]
> Dans le diagramme prix-résistance, repérer le côté favorable de chaque seuil et conserver leur intersection.

#### Solution

Avec un coefficient de sécurité $C_s$ de 2, la résistance minimale recherchée pour la présélection est

$$
\begin{aligned}
\sigma_{\max} &= C_s\,\sigma \\
&= 2\times\frac{7\,000}{101}\ \mathrm{MPa} \\
&\approx 138{,}6\ \mathrm{MPa}.
\end{aligned}
$$

Sur le DTS4, on retient les résistances au moins égales au seuil calculé, soit environ 138,6 MPa, et les prix inférieurs à 4 €/kg. Cette zone recoupe la famille **métaux et alliages**, à entourer sur le DRS2.

Le seuil de résistance est situé entre les graduations 100 et 1 000 MPa, près de 100. Le seuil de prix est entre 1 et 10 €/kg. Le diagramme sert à sélectionner une famille qui comporte des solutions possibles. La nuance précise est à rechercher ensuite.

> [!METHODE]
> En Q2.4, la résistance du matériau était connue et l’on cherchait la contrainte admissible. Ici, on connaît la contrainte et on cherche la résistance requise. Les deux démarches partent du même critère de sécurité.

### QA.5

> [!INDICATION]
> Lire le repère du maximum sur la carte du DTS5. Comparer cette valeur aux bornes hautes des trois intervalles du DTS6.

#### Solution

Le modèle par éléments finis du DTS5 indique un maximum local de **568 MPa** au raccordement intérieur du coude supérieur. Dans le DTS6, les alliages de fonderie atteignent 386 MPa et les alliages pour forgeage et laminage sans traitement thermique 360 MPa. Seuls les **alliages d’aluminium pour forgeage et laminage avec traitement thermique** présentent une plage incluant 568 MPa, de 180 à 620 MPa.

La géométrie du coude concentre les contraintes. Le maximum local dépasse donc la moyenne calculée sur la partie droite.

> [!PIEGE]
> Les 138,6 MPa de la présélection représentent une exigence issue du modèle de poutre. Le DTS5 apporte une nouvelle donnée pour la conception détaillée. La consigne demande de comparer directement ce maximum aux résistances du DRS3.

### QA.6

> [!INDICATION]
> Pour chaque nuance, calculer la différence entre la résistance annoncée et la valeur maximale relevée en A.5. Quel signe doit avoir cette différence ?

#### Solution

| Nuance | Résistance en traction (MPa) | Écart au maximum de 568 MPa |
|---|---:|---:|
| 2024-T6 | 470 | −98 MPa |
| 1060 | 69 | −499 MPa |
| 7075-T6 | 570 | +2 MPa |
| 3003 | 110 | −458 MPa |

Seule la ligne **7075-T6** offre un écart positif. C’est la nuance à entourer sur le DRS3. Cette comparaison répond au critère de l’exercice. Elle ne constitue pas à elle seule une validation d’un équipement d’escalade en service.

### QA.7

> [!INDICATION]
> Suivre les changements visibles d’une vignette du DRS4 à la suivante. Distinguer l’obtention du profil, la séparation des morceaux et les modifications de forme.

#### Solution

**DRS4 — De gauche à droite**

| Étape | Opération | Résultat visible |
|---|---|---|
| 1 | **Laminage** | Barre droite de section régulière |
| 2 | **Sciage** | Tronçons à la longueur voulue |
| 3 | **Cintrage** | Ébauche courbée en anneau ouvert |
| 4 | **Forgeage** | Corps mis en forme avec ses reliefs |

Le cintrage suffit pour la courbure générale. Les reliefs de la dernière vignette s’obtiennent par déformation de la matière dans l’outillage de forge.

## Partie B — Comment est assurée la sécurité du site du « CIME » ?

On identifie les organes qui orientent la caméra, puis on compare les angles de visée aux courses disponibles.

**Rappel de cours.** Une liaison pivot autorise une seule rotation relative. Pour deux roues dentées en prise, la roue qui possède le plus de dents effectue le moins de tours. L’orientation de la caméra se mesure à partir de la direction initiale de son capteur.

### QB.1

> [!INDICATION]
> Suivre le trajet de l’énergie depuis la prise du DTS8. À quel endroit apparaît le premier mouvement de rotation ?

#### Solution

**DRS5 — Chaîne de puissance de la caméra**

| Énergie à l’entrée du bloc | Fonction | Composant | Énergie en sortie |
|---|---|---|---|
| Électrique | Alimenter | Prise USB | Électrique |
| Électrique | Distribuer | Carte de commande | Électrique |
| Électrique | Convertir | Moteur électrique | Mécanique de rotation |
| Mécanique de rotation | Transmettre | Réducteur | Mécanique de rotation |

Le réducteur transmet à la coque une rotation plus lente que celle du moteur.

Sur le DRS5, chaque bulle indique l’énergie en entrée du bloc. La première flèche d’énergie mécanique se trouve donc juste après le moteur.

### QB.2

> [!INDICATION]
> Immobiliser mentalement le socle, puis suivre la pièce solidaire de la roue de sortie. Repérer l’axe sur le DRS6.

#### Solution

La coque 6 tourne par rapport au socle 1 autour de l’axe $Y$, sans translation. La liaison 1–6 est une **liaison pivot d’axe $Y$**. Sur le DRS6, on place le symbole du pivot sur l’axe vertical du dessin, à la traversée du bâti 1 par l’arbre qui relie la roue 5 à la coque 6.

Le pivot se dessine ici vu de côté, comme celui qui guide l’arbre intermédiaire à gauche du DRS6.

> [!PIEGE]
> Sur le schéma cinématique, lire les lettres des axes. La verticale de la feuille n’est pas nécessairement la verticale du site réel.

### QB.3

> [!INDICATION]
> Dans le DTS7, pondérer les critères par les besoins d’un mécanisme d’orientation lent. Quelle solution évite des pièces intermédiaires ?

#### Solution

On retient **un guidage par contact direct entre le socle 1 et la coque 6**. D’après le DTS7, cette solution est favorable pour le coût et la reprise des efforts. Pour le pivotement lent et les faibles efforts envisagés, elle évite l’ajout de bagues ou de roulements.

Des éléments roulants permettraient des vitesses plus élevées et une meilleure précision, au prix d’un assemblage plus coûteux.

### QB.4

> [!INDICATION]
> Considérer à présent la coque comme fixe. Repérer la seconde mobilité du capteur et la façon dont son axe se projette sur le DRS6.

#### Solution

La caméra 7 tourne par rapport à la coque 6 autour de l’axe $Z$, sans translation. La liaison 6–7 est une **liaison pivot d’axe $Z$**. Sur le DRS6, cet axe est perpendiculaire au plan de la feuille. On trace le pivot vu en bout par un cercle au centre de la coque, entre le trait horizontal de 6 et le symbole du capteur 7.

**DRS6 — Position des pivots**

```text
Bâti 1 ── pivot d’axe Y ── coque 6 ── pivot d’axe Z ── capteur 7
             vu de côté                  vu en bout
```

### QB.5

> [!INDICATION]
> Compter les rotations indépendantes et les translations possibles entre 1 et 7. Comparer ces mobilités à celles d’une liaison sphérique ordinaire.

#### Solution

Les axes des deux pivots sont concourants sur le DRS6. La caméra possède deux degrés de liberté en rotation par rapport au socle et aucune liberté en translation. L’ensemble est équivalent à une **liaison sphérique à doigt**, aussi appelée rotule à doigt.

Une liaison sphérique ordinaire autorise trois rotations. Le doigt en supprime une.

### QB.6

> [!INDICATION]
> Construire la coupe verticale contenant la largeur de l’esplanade et la caméra. Placer l’angle au sommet où se trouve le capteur.

> [!INDICATION]
> La position neutre est dirigée vers le bas. Repérer le côté adjacent et le côté opposé à l’angle recherché.

#### Solution

L’axe optique est initialement vertical et dirigé vers le bas. Dans la coupe du DTS9, la largeur $l$ est le côté opposé à l’angle de visée et la hauteur $H$ son côté adjacent.

$$
\begin{aligned}
\tan\alpha &= \frac{l}{H} \\
\alpha &= \arctan\left(\frac{35}{22}\right) \\
&\approx 57{,}8^\circ.
\end{aligned}
$$

Il faut tourner de **57,8° autour de $Z$**.

La caméra est au-dessus d’un bord. On utilise donc les 35 m entiers. Comme la largeur est plus grande que la hauteur, l’angle attendu est supérieur à 45°, ce qui est bien le cas.

> [!PIEGE]
> La fonction tangente inverse se lit ici en degrés. Prendre le quotient dans le sens inverse donnerait l’angle avec le sol.

### QB.7

> [!INDICATION]
> Reprendre le triangle de B.6 dans le plan vertical de la longueur. Quelle dimension reste inchangée ?

#### Solution

Pour la longueur $L$ de l’esplanade, la hauteur reste de 22 m.

$$
\begin{aligned}
\tan\beta &= \frac{L}{H} \\
\beta &= \arctan\left(\frac{100}{22}\right) \\
&\approx 77{,}6^\circ.
\end{aligned}
$$

Il faut tourner de **77,6° autour de $Y$**.

La longueur à couvrir est plus grande que la largeur. À hauteur de fixation identique, la visée du bord longitudinal doit davantage s’écarter de la verticale. L’ordre des angles est donc cohérent.

### QB.8

> [!INDICATION]
> Sur le DRS6, repérer les deux couples de roues en prise et les pièces qui tournent ensemble sur le même arbre.

> [!INDICATION]
> Écrire le rapport sortie sur entrée de chaque étage, puis convertir en degrés le nombre de tours obtenu à la sortie.

#### Solution

À chaque tour du pignon 2, douze dents passent au contact de la roue 3. Cette dernière fait donc $12/28$ de tour en valeur absolue.

On note $n_i$ le nombre de tours de la roue ou du pignon $i$. Le pignon 2 entraîne la roue 3. La roue 3 et le pignon 4 sont solidaires, puis 4 entraîne 5. Les deux engrènements extérieurs inversent chacun le sens de rotation. La sortie tourne donc dans le même sens que l’entrée.

$$
\begin{aligned}
r &= \frac{n_5}{n_2} \\
&= \frac{Z_2}{Z_3}\times\frac{Z_4}{Z_5} \\
&= \frac{12}{28}\times\frac{12}{28} \\
&= \frac{9}{49} \\
&\approx 0{,}1837.
\end{aligned}
$$

La roue 5 est solidaire de la coque 6. Pour 1,3 tour en entrée, l’angle de la coque se déduit du nombre de tours de la roue 5.

$$
\begin{aligned}
n_5 &= r\,n_2 \\
&\approx 0{,}2388\ \text{tour} \\
\theta_5 &= 360^\circ\times n_5 \\
&= 360^\circ\times\frac{9}{49}\times1{,}3 \\
&\approx 85{,}96^\circ.
\end{aligned}
$$

**Le réducteur donne environ 86° de rotation autour de $Y$.**

Le rapport inférieur à 1 confirme la réduction. Les 85° indiqués dans le corrigé fourni sont une approximation par défaut.

> [!METHODE]
> Conserver le rapport exact jusqu’à la conversion finale, à raison de 360° par tour.

### QB.9

> [!INDICATION]
> Mettre en regard, pour chaque axe, la rotation demandée et celle permise par le constructeur.

> [!INDICATION]
> Sur l’axe entraîné par le réducteur, vérifier aussi la course que permet réellement le nombre de tours d’entrée.

#### Solution

| Direction | Angle nécessaire | Course annoncée par le constructeur | Vérification |
|---|---:|---:|---|
| Largeur, autour de $Z$ | 57,8° | +60° | 2,2° de marge |
| Longueur, autour de $Y$ | 77,6° | ±90° | Les 86° obtenus en QB.8 laissent 8,4° de marge sur le besoin. |

**La caméra peut balayer l’esplanade dans le modèle étudié.** Une course de 1,3 tour en entrée permet de viser le bord éloigné, tout en restant en deçà de 90°. Elle ne permet pas de vérifier toute la course annoncée de ±90°.

On peut contrôler la conclusion en calculant le nombre de tours d’entrée nécessaire pour viser l’extrémité de la longueur.

$$
\begin{aligned}
n_{2,\text{requis}} &= \frac{\beta}{360^\circ\,r} \\
&\approx \frac{77{,}6}{360}\times\frac{49}{9} \\
&\approx 1{,}17\ \text{tour}.
\end{aligned}
$$

On dispose donc d’une réserve de 0,13 tour. Pour atteindre exactement 90°, il faudrait environ 1,36 tour.

Pour un point à une distance $x$ le long de la façade, le côté adjacent du triangle de largeur devient $\sqrt{22^2+x^2}$ mètres après la rotation autour de $Y$. Il mesure au moins 22 m. Même à 35 m de la façade, la rotation autour du second axe ne dépasse donc pas 57,8°.

> [!PIEGE]
> La possibilité de parcourir la zone par orientations successives ne renseigne pas sur le champ visible à un instant donné. L’angle d’ouverture de l’objectif n’intervient pas dans le calcul des courses.

## Bilan

| Question à se poser | Méthode à retenir | Application dans le sujet |
|---|---|---|
| À quelle échelle la donnée est-elle exprimée ? | Identifier le dénominateur avant de multiplier. | Véhicule, place, passager et délégation en Q1.4–Q1.6 |
| Quelle section porte la charge ? | Isoler la matière sollicitée, puis utiliser les N et les mm². | Pied du poteau en Q2.3 et coupe A–A en QA.2 |
| Les besoins sont-ils simultanés ? | Distinguer maximum de plusieurs scénarios et somme de branches en service. | Besoin de la salle et caissons en Q3.1–Q3.2 |
| Quelle grandeur faut-il arrondir ? | Arrondir par excès les quantités indivisibles et conserver la longueur installée. | Rubans et alimentations en Q4.2 |
| Quel est l’état du système ? | Suivre les entrées et la valeur de la variable après chaque événement. | Sélection et interruption en Q4.4 |
| Qu’est-ce qui permet la communication ? | Comparer les préfixes IP et vérifier l’existence d’un routage. | Matrice du DR6 en Q5.5 |
| Quelle course est utilisable ? | Comparer besoin géométrique, limite constructeur et mouvement transmis. | Caméra en QB.6–QB.9 |

Pour s’entraîner, refaire DR1, DR3 et DR4 à partir des données techniques, puis retrouver les deux angles en dessinant les triangles de visée. Pour chaque conclusion, citer la valeur obtenue et le seuil à respecter.
