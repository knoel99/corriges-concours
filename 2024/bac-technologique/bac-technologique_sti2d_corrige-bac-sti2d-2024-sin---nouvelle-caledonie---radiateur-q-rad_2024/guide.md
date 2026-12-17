# Bac technologique STI2D — Corrigé — Bac STI2D 2024 SIN - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ece81f38c518568cd97a11ca715e67bd0a599daf#diff-f2d0a38764c83e9dac77c5e2fd30ce7d5e1743e5a781fde0e9a4cf8ec550130e) |

## Présentation du sujet

Un centre de données doit évacuer la chaleur de ses processeurs. Le Q.RAD utilise cette chaleur pour chauffer les pièces où il exécute des calculs pour des entreprises. L’étude porte sur **240 radiateurs répartis dans quatre bâtiments** de six étages.

L’épreuve de spécialité dure **4 h**. La calculatrice en mode examen ou sans mémoire de type collège est autorisée. Les deux parties sont indépendantes. Les traiter sur des copies séparées et rendre tous les documents réponses.

| Partie | Temps indicatif | Travail à prévoir |
|---|---|---|
| Commune, 12 points | 2 h 30 | Cinq questions sur l’innovation, puis onze sur la thermique, la commande, la consommation et les matériaux |
| Spécifique SIN, 8 points | 1 h 30 | Sept questions sur les calculs et le réseau, puis six sur la mesure de la qualité de l’air et son affichage |

Parmi les **29 questions**, les lectures du DR1.2, du DT1.5 et du DTS1 sont rapides. Réserver du temps au chronogramme de Q2.5 et aux programmes de QB.4. Les principales difficultés viennent des changements d’échelle entre processeur, radiateur et parc, ainsi que du passage des bits aux octets.

## Partie commune (12 points)

*Le radiateur numérique Q.RAD, une solution de chauffage innovante*

## Partie 1 — Quelle est l’innovation apportée par le système Q.RAD ?

On identifie les bénéficiaires de chaque service, puis on suit le trajet de la puissance électrique jusqu’à la pièce.

**Rappel de cours.** Une fonction technique s’exprime par un verbe. Un composant est l’objet qui remplit cette fonction. Une flèche de la chaîne de puissance précise ce qui circule entre deux composants.

### Q1.1
> [!INDICATION]
> Imaginer le trajet de la chaleur si les mêmes calculs avaient lieu dans un centre de données. Que faudrait-il faire de cette chaleur ?

> [!INDICATION]
> Classer les bénéfices selon ce qui change pour l’environnement, pour les occupants et pour les acteurs qui paient ou vendent le service.

#### Solution

Le DT1.1 permet de distinguer les trois piliers du développement durable.

- **Pilier environnemental.** La chaleur dégagée par les calculs chauffe les bâtiments. Le calcul décentralisé réduit les besoins en nouveaux centres de données et en énergie de refroidissement.
- **Pilier sociétal.** L’occupant dispose d’une chaleur douce et silencieuse, réglable sur l’écran ou à distance. La prise en charge de la dépense de chauffage facilite l’accès au confort thermique.
- **Pilier économique.** L’exploitant vend du temps de calcul à 0,25 € l’heure dans l’étude. Cette activité finance le remboursement mensuel de l’électricité aux occupants.

### Q1.2
> [!INDICATION]
> Pour chaque critère, déterminer si l’utilisateur préfère une valeur élevée ou faible.

> [!INDICATION]
> Les deux fiches donnent des intervalles de surfaces. Comparer leurs milieux et relire les modalités de paiement de l’électricité.

#### Solution

Le signe « + » désigne la solution la plus avantageuse, « − » l’autre et « = » des prestations équivalentes.

Pour la surface, on utilise le milieu de la plage annoncée dans chaque fiche.

$$
S_{\mathrm{moy}}=\frac{S_{\min}+S_{\max}}{2}
$$

$$
\begin{aligned}
S_{\mathrm{Q.RAD}} &= \frac{14+27}{2}\ \mathrm{m^2} \\
                    &= 20{,}5\ \mathrm{m^2} \\
S_{\mathrm{inertie}} &= \frac{15+19}{2}\ \mathrm{m^2} \\
                      &= 17\ \mathrm{m^2}
\end{aligned}
$$

On obtient le DR1.1 suivant.

| Critère | Q.RAD | Radiateur basse consommation |
|---|---|---|
| Puissance de chauffe disponible | − (500 W) | + (1 500 W) |
| Chaleur douce | = | = |
| Pilotage à distance | = | = |
| Surface moyenne chauffée | + (20,5 m²) | − (17 m²) |
| Économies pour l’occupant | + (électricité remboursée) | − (électricité à sa charge) |
| Prix d’achat | − (4 000 €) | + (400 à 2 000 €) |

**Le Q.RAD couvre en moyenne 3,5 m² de plus et l’électricité est remboursée à l’occupant.** Sa plage de chauffe inclut la pièce de 24 m². Les économies d’usage peuvent compenser le surcoût d’achat.

> [!PIEGE]
> Le remboursement change la facture de l’occupant. Pour établir une économie d’énergie en kWh entre les deux appareils, il faudrait comparer leurs consommations pour une même pièce et une même consigne.

### Q1.3
> [!INDICATION]
> Sur le diagramme interne du DT1.4, partir de la pièce chauffée et remonter vers la carte mère. Où la chaleur est-elle produite et quel composant l’achemine ?

#### Solution

Le processeur s’échauffe en calculant. Le dissipateur reçoit cette chaleur et l’échange avec l’air de la pièce. On complète le DR1.2.

| Fonction | Composant |
|---|---|
| Convertir | **Processeur de la carte mère** |
| Transmettre | **Dissipateur thermique** |

Le microcontrôleur qui fixe la fréquence appartient à la chaîne d’information. Il envoie des ordres à la chaîne de puissance.

### Q1.4
> [!INDICATION]
> Regarder à quelle flèche aboutit le trait fin de chaque case du DR1.2. Repérer en particulier les deux côtés du bloc « convertir ».

#### Solution

L’alimentation adapte les tensions du réseau, puis la carte mère répartit la puissance électrique. Le processeur la reçoit et fournit un flux thermique au dissipateur.

| Fonction | Alimenter | Distribuer | Convertir | Transmettre |
|---|---|---|---|---|
| Nature du flux entrant | Électrique | Électrique | Électrique | Thermique |

**La conversion a lieu dans le processeur.** La chaleur transmise au local élève sa température.

> [!METHODE]
> Suivre la pointe des flèches. La sortie du bloc précédent est l’entrée du bloc suivant.

### Q1.5
> [!INDICATION]
> Comparer les deux cas d’utilisation du DT1.3. Qu’apporte le produit à une personne qui n’habite pas le logement ?

#### Solution

Une innovation incrémentale améliore une solution existante. Une innovation de rupture modifie profondément la manière de rendre un service ou de l’organiser.

L’entreprise cliente achète du calcul. Le résident demande du chauffage. L’exploitant fait coïncider les deux usages en installant les processeurs dans les pièces à chauffer.

**Je retiens l’innovation de rupture à l’échelle du service.** L’appareil intègre une unité de calcul décentralisée dont l’activité finance le chauffage. Une qualification **incrémentale** se justifie aussi à l’échelle du radiateur électrique, dont la fonction de chauffe réglable est conservée et enrichie.

## Partie 2 — Quelle est l’optimisation technico-économique de la solution Q.RAD ?

La pièce de 24 m² doit être chauffée à 19,5 °C. On relie les pertes thermiques à la commande des processeurs, puis on étudie l’isolation et le choix du dissipateur.

**Rappel de cours.** Une puissance thermique est une quantité de chaleur transférée par unité de temps. Le produit d’une puissance moyenne par une durée donne une énergie.

### Q2.1
> [!INDICATION]
> Dans le DT1.5, suivre l’agrandissement du mur 2 jusqu’aux réglages de « Conduction 1 ». Les unités permettent de distinguer la géométrie de la propriété du matériau.

#### Solution

Le DT1.5 donne deux paramètres géométriques et une propriété du béton.

| Champ du bloc | Expression du modèle | Signification et unité |
|---|---|---|
| `Area` | `long_mur*haut_mur` | **Surface du mur 2** en m² |
| `Thickness` | `larg_beton` | **Épaisseur du béton** en m |
| `Thermal conductivity` | `coef_cond_beton` | **Conductivité thermique du béton** en W/(m·K) |

Dans ce modèle, l’épaisseur se mesure dans la direction du transfert de chaleur, perpendiculairement aux faces du mur.

### Q2.2
> [!INDICATION]
> Dans le DT1.6, isoler la fenêtre 1 de la porte vitrée 2. Dans le DT1.5, compter les blocs de conduction qui représentent le double vitrage.

#### Solution

« Conduction 1 » représente une vitre rectangulaire de hauteur 1,1 m et de largeur 1,7 m.

$$
\begin{aligned}
S &= h\,l \\
  &= 1{,}1\times 1{,}7\ \mathrm{m^2} \\
  &= \boxed{1{,}87\ \mathrm{m^2}}
\end{aligned}
$$

Le DT1.6 donne directement l’épaisseur d’une vitre. Dans le DR1.3, on renseigne donc **`Area` avec 1,87 m²** et **`Thickness` avec 0,04 m**. La conductivité est déjà paramétrée par `coef_cond`.

> [!PIEGE]
> Les deux vitres ont chacune leur bloc. Doubler l’épaisseur dans chaque bloc reviendrait à modéliser deux fois trop de verre.

### Q2.3
> [!INDICATION]
> Repérer les heures où il fait le plus froid et le plus chaud dehors. Comparer les températures intérieures aux mêmes instants, puis situer la courbe intérieure par rapport à la consigne.

> [!INDICATION]
> Écrire la résistance thermique d’une vitre plane. Modifier successivement un seul paramètre, en gardant le même écart de température entre les deux faces.

#### Solution

**Lecture du DT1.7.** Vers 6 h, il fait environ 3,5 °C dehors et un peu plus de 18 °C dedans. Vers 15 h ou 16 h, on lit près de 20 °C dehors et environ 19,5 °C dedans. **La température intérieure varie peu et reste proche de la consigne tracée**, voisine de 19 °C, qu’elle dépasse légèrement l’après-midi. Le besoin annoncé dans l’énoncé est de 19,5 °C.

Pour une paroi plane d’épaisseur $e$, de surface $S$ et de conductivité $\lambda$, la résistance thermique de conduction s’écrit

$$
R_{\mathrm{th}}=\frac{e}{\lambda S}
$$

À écart de température donné entre les faces, on en déduit la puissance thermique qui traverse la vitre.

$$
\begin{aligned}
\Phi &= \frac{\lvert\Delta T\rvert}{R_{\mathrm{th}}} \\
     &= \frac{\lambda S}{e}\,\lvert\Delta T\rvert
\end{aligned}
$$

Les trois lignes du DR1.3 se justifient alors directement.

| Paramètre du DR1.3 | Évolution | Justification |
|---|:---:|---|
| Conductivité thermique $\lambda$ | **−** | Un matériau moins conducteur laisse passer moins de chaleur. |
| Épaisseur $e$ | **+** | Une plus grande épaisseur augmente la résistance thermique. |
| Surface $S$ | **−** | Une surface vitrée plus petite réduit le flux à travers le vitrage. |

> [!METHODE]
> Essayer mentalement de doubler l’épaisseur de la vitre. Dans le bloc de conduction étudié, la résistance double et la puissance qui traverse la vitre est divisée par deux.

### Q2.4
> [!INDICATION]
> Suivre d’abord une branche « non » du DR1.4. Quelle information donne-t-elle déjà sur l’intervalle dans lequel se trouve l’écart ?

> [!INDICATION]
> Examiner le cas où l’écart vaut exactement un seuil. Quelle branche doit-on suivre ?

#### Solution

La grandeur qui pilote les processeurs est l’écart entre la température demandée et la température mesurée.

$$
\varepsilon=\theta_c-\theta_a
$$

Un écart positif traduit un besoin de chaleur. Si le premier test échoue, l’écart vaut au plus 2 °C. Il suffit donc de tester la limite suivante.

| Test | Branche « oui » | Branche « non » |
|---|---|---|
| $\varepsilon>2\,^\circ\mathrm{C}$ | $F_u=F_{\max}$ | Test suivant |
| $\varepsilon>1\,^\circ\mathrm{C}$ | $F_u=0{,}8F_{\max}$ | Test suivant |
| $\varepsilon>0{,}5\,^\circ\mathrm{C}$ | $F_u=0{,}6F_{\max}$ | $F_u=0{,}4F_{\max}$ |

Dès qu’un test est vrai, on rejoint la fin après avoir fixé la fréquence. **Les trois multiplicateurs à ajouter sont 0,8 puis 0,6 puis 0,4.**

Ainsi, pour un écart de 2 °C exactement, la commande vaut 80 %. Pour 1 °C, elle vaut 60 %. À 0,5 °C, elle tombe à 40 % et conserve cette valeur si la pièce dépasse la température désirée.

> [!PIEGE]
> Conserver le signe de l’écart. Prendre une valeur absolue ferait accélérer les processeurs alors que la pièce est déjà trop chaude.

### Q2.5
> [!INDICATION]
> À chaque heure du tableau, lire la consigne sur le trait plein et la température ambiante sur le pointillé. En cas de saut de la consigne, retenir sa nouvelle valeur.

> [!INDICATION]
> Deux instants du tableau peuvent encadrer plusieurs changements de fréquence. Chercher sur la courbe les passages de chaque seuil du DR1.4 entre ces instants.

#### Solution

**Tableau du DR1.5.** À 6 h 45, la consigne vient de monter. L’écart de 3,2 °C conduit au maximum. À 9 h, la consigne redescend alors que l’air n’a pas encore refroidi. L’écart de −3,2 °C impose le minimum.

| Heure | Consigne (°C) | Ambiance (°C) | Écart (°C) | Fréquence en % du maximum |
|---|---:|---:|---:|---:|
| 6 h 15 | 16,5 | 16,3 | 0,2 | 40 |
| 6 h 45 | 19,5 | 16,3 | 3,2 | 100 |
| 7 h 15 | 19,5 | 17,3 | 2,2 | 100 |
| 7 h 45 | 19,5 | 18,5 | 1 | 60 |
| 8 h | 19,5 | 19 | 0,5 | 40 |
| 8 h 30 | 19,5 | 19,5 | 0 | 40 |
| 9 h | 16,5 | 19,7 | −3,2 | 40 |
| 9 h 30 | 16,5 | 19,2 | −2,7 | 40 |
| 10 h 30 | 16,5 | 17,5 | −1 | 40 |

**Chronogramme.** À 6 h 45 la commande passe de 40 % à 100 %. Sous la consigne de 19,5 °C, on repère chaque changement de palier par la température ambiante à atteindre.

$$
\theta_{a,\mathrm{seuil}}=\theta_c-\varepsilon_{\mathrm{seuil}}
$$

| Seuil d’écart atteint en descendant | Température ambiante | Heure lue sur le DR1.5 | Nouvelle fréquence |
|---|---:|---|---:|
| 2 °C | 17,5 °C | vers 7 h 20 | 80 % |
| 1 °C | 18,5 °C | vers 7 h 45 | 60 % |
| 0,5 °C | 19 °C | vers 8 h | 40 % |

À 9 h, la baisse de la consigne laisse la commande au minimum. L’air reste plus chaud que la nouvelle consigne jusqu’à la fin de la période.

```text
100 %          ┌──────┐
 80 %          │      └────┐
 60 %          │           └──┐
 40 % ─────────┘              └───────────────────────────────────
      06:00  06:45       07:45                                11:00
                   ≈07:20   08:00
```

Le Q.RAD reste au minimum environ 45 min avant la hausse de consigne et 3 h après 8 h. **La fréquence la plus utilisée est donc 40 % de la fréquence maximale**, pendant environ 3 h 45 sur 5 h.

> [!METHODE]
> Aucune ligne du tableau ne tombe pendant le palier à 80 %. Pour repérer la fréquence dominante, comparer les durées sur le graphique.

### Q2.6
> [!INDICATION]
> Distinguer la durée du film projeté de celle des calculs de rendu. Travailler sur un seul Q.RAD et choisir des unités qui donnent directement des kWh.

> [!INDICATION]
> Une fois l’énergie totale connue, chercher combien de fois la consommation d’une journée y est contenue.

#### Solution

Le film dure 1 h 38 à l’écran et demande 5 000 h de calcul par radiateur. Les 425 W, soit 0,425 kW, incluent déjà les quatre processeurs.

$$
\begin{aligned}
E &= P_{\mathrm{moy}}\,t \\
  &= 0{,}425\times5\,000\ \mathrm{kWh} \\
  &= \boxed{2\,125\ \mathrm{kWh}}
\end{aligned}
$$

On divise par la consommation moyenne $D_E$ de 10 kWh par jour pour un radiateur.

$$
\begin{aligned}
t_{\mathrm{est}} &= \frac{E}{D_E} \\
                &= \frac{2\,125\ \mathrm{kWh}}{10\ \text{kWh par jour}} \\
                &= \boxed{212{,}5\ \text{jours}}
\end{aligned}
$$

Le travail se termine **pendant le 213ᵉ jour** avec cette hypothèse.

> [!METHODE]
> À 425 W en continu, 5 000 h représentent 208 jours et 8 h. La consommation vaut alors 10,2 kWh par jour. Les deux moyennes fournies expliquent l’écart de durée.

### Q2.7
> [!INDICATION]
> Séparer le plan d’adressage du parc de la lecture d’une trame d’exemple. Pour le premier, compter les bits libres et repérer les deux valeurs réservées.

> [!INDICATION]
> Pour le second, repérer la ligne « Adresse IP source ». Dans chaque octet, déterminer le poids du chiffre hexadécimal de gauche.

#### Solution

**Adressage du parc.** Les trois premiers octets sont fixés. Il reste huit bits libres. On réserve `192.168.23.0` pour le réseau et `192.168.23.255` pour la diffusion.

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^8-2 \\
                 &= \boxed{254}
\end{aligned}
$$

Les adresses utilisables vont de `192.168.23.1` à `192.168.23.254`. **Les 240 radiateurs peuvent recevoir chacun leur adresse** et il reste 14 adresses pour d’autres équipements.

**Lecture de la trame.** Un octet écrit avec deux chiffres hexadécimaux $a$ et $b$ a pour valeur décimale $16a+b$. La lettre `C` représente douze et la lettre `A` représente dix.

| Octet source du DT1.8 | `C0` | `A8` | `00` | `16` |
|---|---:|---:|---:|---:|
| Calcul en base dix | $12\times16+0$ | $10\times16+8$ | $0\times16+0$ | $1\times16+6$ |
| Valeur décimale | 192 | 168 | 0 | 22 |

L’adresse source est **`192.168.0.22`**. Son troisième octet `00` la situe hors du réseau `192.168.23.0/24` du parc.

### Q2.8
> [!INDICATION]
> Repérer la ligne du compteur d’impulsions. Distinguer l’en-tête du bloc, qui indique son type et sa longueur, des octets qui contiennent la mesure.

> [!INDICATION]
> Convertir tout le compteur comme un seul nombre. Pour le gain relatif, identifier quelle consommation sert de référence avant les travaux.

#### Solution

Dans le DT1.8, `07 04` annonce un bloc de type `07` contenant quatre octets. La ligne qui suit donne **`00 00 07 62`**, soit `0x0762` en omettant les deux octets nuls de tête.

Chaque chiffre est pondéré par une puissance de 16, en partant de la droite.

$$
\begin{aligned}
n &= 7\times16^2+6\times16+2 \\
  &= 1\,890
\end{aligned}
$$

On convertit les **1 890 impulsions** en énergie en divisant par le coefficient $k$ de 300 impulsions par kWh.

$$
\begin{aligned}
E_1 &= \frac{n}{k} \\
    &= \frac{1\,890}{300}\ \mathrm{kWh} \\
    &= \boxed{6{,}3\ \mathrm{kWh}}
\end{aligned}
$$

La consommation baisse de 3,7 kWh par jour. Le calcul du pourcentage prend pour base les 10 kWh consommés avant le changement de fenêtres.

$$
\begin{aligned}
g &= \frac{E_0-E_1}{E_0} \\
  &= \frac{10-6{,}3}{10} \\
  &= 0{,}37 \\
  &= \boxed{37\,\%}
\end{aligned}
$$

> [!PIEGE]
> En Q2.7, on convertit chaque octet séparément. Ici, le compteur forme un seul nombre. L’octet `07` juste avant `62` contribue pour sept fois 256 unités.

### Q2.9
> [!INDICATION]
> Lire le sens de variation de chacun des deux axes du diagramme d’Ashby. Tracer mentalement une droite pour chaque limite du cahier des charges.

#### Solution

Le prix se lit en abscisse et la conductivité thermique en ordonnée. Les axes sont logarithmiques.

La zone admissible se situe strictement à gauche de la verticale à 10 €/kg, sur ou au-dessus de l’horizontale à 100 W/(m·°C). L’argent et l’or sont trop chers. La fonte grise conduit trop peu la chaleur.

**Le corrigé officiel retient les alliages d’aluminium, de magnésium et de cuivre.** Le libellé « Alliages de cuivre » chevauche la limite de 10 €/kg et le diagramme ne délimite pas le domaine de cette famille. Sa présence dans la comparaison de Q2.10 s’appuie donc sur le corrigé officiel.

### Q2.10
> [!INDICATION]
> L’empreinte du DT1.10 est rapportée à un kilogramme de matière. Quelle grandeur doit être calculée pour comparer des dissipateurs de même volume ?

#### Solution

En multipliant la masse volumique en kg/dm³ par le volume de 2,5 dm³, on obtient une masse en kilogrammes.

$$
m=\rho V
$$

Le facteur $f$ représente la masse de CO₂ émise pour produire un kilogramme d’alliage. L’empreinte de la pièce entière vaut

$$
B=\rho V f
$$

Par exemple, pour l’aluminium,

$$
\begin{aligned}
m_{\mathrm{Al}} &= 2{,}7\times2{,}5\ \mathrm{kg} \\
                 &= 6{,}75\ \mathrm{kg} \\
B_{\mathrm{Al}} &= 6{,}75\times12{,}5\ \mathrm{kg\ de\ CO_2} \\
                 &\simeq 84{,}38\ \mathrm{kg\ de\ CO_2}
\end{aligned}
$$

On arrondit les résultats au centième de kilogramme de CO₂.

| Alliage | Masse volumique (kg/dm³) | Masse (kg) | Facteur (kg de CO₂/kg) | Empreinte (kg de CO₂) |
|---|---:|---:|---:|---:|
| Aluminium | 2,7 | 6,75 | 12,5 | **84,38** |
| Cuivre | 8,9 | 22,25 | 5,3 | 117,93 |
| Magnésium | 1,8 | 4,50 | 23,5 | 105,75 |

**On choisit l’alliage d’aluminium.** La masse du dissipateur en cuivre, plus de trois fois supérieure, annule son avantage par kilogramme. Le magnésium est le plus léger mais son facteur d’émission est le plus élevé.

### Q2.11
> [!INDICATION]
> Suivre les conséquences d’une meilleure isolation sur la durée de fonctionnement à haute fréquence. Identifier ensuite ce que l’exploitant facture à ses clients.

> [!INDICATION]
> Chercher des bâtiments susceptibles d’utiliser la chaleur sur de longues périodes.

#### Solution

La consommation passe de 10 à 6,3 kWh par jour. Dans un logement mieux isolé, l’écart à la consigne reste plus souvent faible. Les processeurs fonctionnent alors à basse fréquence et réalisent moins de calculs par jour.

- Dans le **neuf bien isolé**, l’occupant a peu de besoins de chauffage. L’exploitant dispose de moins d’heures à fréquence élevée pour amortir son investissement.
- Dans l’**ancien peu isolé**, les besoins de chauffage plus importants permettent de réaliser plus de calculs utiles. L’exploitation du Q.RAD peut y être plus rentable si la puissance installée couvre les besoins.
- Une **piscine couverte** a des besoins de chaleur prolongés. Des **établissements scolaires** pendant les périodes d’occupation et des **ateliers industriels** demandant régulièrement de la chaleur peuvent aussi convenir.

**L’installation est intéressante quand les besoins de chaleur coïncident avec les calculs à effectuer.**

## Partie spécifique (8 points) — Systèmes d’information et numérique

## Partie A — Étude de l’efficience de l’installation

Pour établir l’efficience du parc, on compare les volumes traités et renvoyés en 24 h à l’objectif de 55 To.

**Rappel de cours.** Le volume traité est le produit du débit par la durée. Le dossier compte 1 000 Go par To et un milliard d’octets par Go. Un octet contient huit bits.

### QA.1
> [!INDICATION]
> Dans le DTS1, suivre les deux liens successifs entre le Q.RAD, la carte mère et le processeur. Distinguer la fréquence nominale de la fréquence maximale.

> [!INDICATION]
> Compter les traitements de dix minutes réalisables par un processeur en une heure, puis tenir compte des traitements en parallèle.

#### Solution

Le DTS1 donne quatre cartes mères par appareil et un processeur par carte. Chacun des **quatre processeurs** a une fréquence nominale de 3,5 GHz et une **fréquence maximale de 3,9 GHz**.

À pleine fréquence, un processeur traite six lots de 1 Go en une heure, à raison de 10 min par lot. Les quatre travaillent en parallèle.

$$
\begin{aligned}
V_{\max} &= N_{\mathrm{proc}}\,V_{\mathrm{lot}}\frac{t}{t_{\mathrm{lot}}} \\
         &= 4\times1\times\frac{60}{10}\ \mathrm{Go} \\
         &= \boxed{24\ \mathrm{Go}}
\end{aligned}
$$

Dans le modèle du DRS1, la fréquence et le volume traité en une heure sont proportionnels à la fraction d’utilisation $p$.

$$
F_u=pF_{\max}
$$

$$
V_{\mathrm{1h}}=pV_{\max}
$$

| Fraction de la fréquence maximale | 100 % | 80 % | 60 % | 40 % |
|---|---:|---:|---:|---:|
| Fréquence par processeur (GHz) | 3,9 | 3,12 | 2,34 | 1,56 |
| Volume traité par un Q.RAD en 1 h (Go) | **24** | **19,2** | **14,4** | **9,6** |

> [!PIEGE]
> La performance est donnée par processeur complet. Ses quatre cœurs sont déjà pris en compte.

### QA.2
> [!INDICATION]
> Pendant les trois heures où la fréquence peut varier, quelle valeur faut-il choisir pour garantir une borne inférieure ? Calculer ensuite la durée restante sur la journée.

#### Solution

Pour les 3 h à 60 % ou plus, le minimum s’obtient à 60 %. Sur les 21 h restantes, la fréquence est fixée à 40 %.

| Durée | Débit de traitement | Volume traité |
|---|---:|---:|
| 3 h | 14,4 Go/h | 43,2 Go |
| 21 h | 9,6 Go/h | 201,6 Go |
| 24 h | | **244,8 Go** |

On additionne les volumes des 240 radiateurs.

$$
\begin{aligned}
V_{\min} &= N\left(t_{60}D_{60}+t_{40}D_{40}\right) \\
         &= 240\left(3\times14{,}4+21\times9{,}6\right)\ \mathrm{Go} \\
         &= 58\,752\ \mathrm{Go} \\
         &= \boxed{58{,}752\ \mathrm{To}}
\end{aligned}
$$

**Le parc peut traiter au minimum 58,752 To en 24 h**, soit environ 58,75 To. La marge sur l’objectif de 55 To atteint 3,752 To. Il reste à vérifier que les données peuvent circuler assez vite.

### QA.3
> [!INDICATION]
> Traduire le débit annoncé en nombre de bits transmis en une seconde. Quelle fraction de cette seconde occupe un seul bit ?

#### Solution

Le réseau transmet 100 millions de bits par seconde. L’inverse du débit donne la durée d’un bit.

$$
\begin{aligned}
t_b &= \frac{1}{D} \\
    &= \frac{1}{100\times10^6}\ \mathrm{s} \\
    &= \boxed{10\ \mathrm{ns}}
\end{aligned}
$$

Cette durée vaut aussi **0,01 µs**. On peut la conserver en secondes sous la forme $10^{-8}\ \mathrm{s}$ pour le calcul suivant.

> [!PIEGE]
> Les unités de départ sont déjà des Mbit/s. Le facteur huit intervient quand on passe d’un nombre d’octets à un nombre de bits.

### QA.4
> [!INDICATION]
> Lire les deux niveaux du DTS2. Que contient la zone de la trame agrandie sous le premier dessin ?

> [!INDICATION]
> Compter les lignes de l’en-tête IP en bits, options comprises. Convertir le total en octets avant d’ajouter les autres éléments et l’intervalle imposé.

#### Solution

Les quatre champs de la première ligne occupent 4, 4, 8 et 16 bits, soit 32 bits. L’en-tête IP comporte six lignes de cette largeur, options comprises. Cela fait 192 bits, soit **24 octets**.

| Élément pris en compte selon le DTS2 | Nombre d’octets ou durée équivalente |
|---|---:|
| Préambule et délimiteur de début (SFD) | 8 |
| Adresse MAC de destination et adresse MAC source | 12 |
| Type de données | 2 |
| En-tête IP, options comprises | 24 |
| Données utiles | 1 500 |
| Contrôle de trame (FCS) | 4 |
| Intervalle entre deux trames | 12 |

On inclut l’intervalle entre trames dans la durée en comptant l’équivalent de 12 octets.

$$
\begin{aligned}
L &= 8+6+6+2+24+1\,500+4+12 \\
  &= \boxed{1\,562\ \text{octets}}
\end{aligned}
$$

Les 1 562 octets équivalents représentent 12 496 durées de bit.

$$
\begin{aligned}
T &= 8L\,t_b \\
  &= 12\,496\times10^{-8}\ \mathrm{s} \\
  &= \boxed{0{,}00012496\ \mathrm{s}}
\end{aligned}
$$

On retiendra **124,96 µs par trame, intervalle compris**.

> [!METHODE]
> La zone « données encapsulées » du dessin supérieur est détaillée dans le dessin inférieur. On la remplace par ses constituants pour éviter de la compter deux fois.

### QA.5
> [!INDICATION]
> Identifier la seule zone du DTS2 dont le contenu sert au calcul demandé par l’entreprise. Pendant combien de temps la liaison est-elle occupée pour livrer ce contenu ?

#### Solution

On retient les 1 500 octets identifiés comme données utiles dans le DTS2. On exclut donc les en-têtes et le contrôle de trame du numérateur.

$$
\begin{aligned}
N_{\mathrm{utile}} &= 8L_{\mathrm{utile}} \\
                    &= 8\times1\,500 \\
                    &= \boxed{12\,000\ \mathrm{bits}}
\end{aligned}
$$

On divise ce nombre par la durée totale de QA.4, qui inclut tous les éléments nécessaires à la transmission.

$$
\begin{aligned}
D_u &= \frac{8L_{\mathrm{utile}}}{T} \\
    &= \frac{12\,000}{124{,}96\times10^{-6}}\ \mathrm{bit/s} \\
    &\simeq \boxed{96{,}03\ \mathrm{Mbit/s}}
\end{aligned}
$$

> [!METHODE]
> On peut vérifier le résultat par une proportion. Sur 1 562 octets équivalents, 1 500 sont utiles. Cette fraction du débit brut donne bien environ 96 % de 100 Mbit/s.

### QA.6
> [!INDICATION]
> Partir de la valeur arrondie du débit imposée pour la suite. Exprimer une heure en secondes, puis convertir les bits obtenus en octets.

> [!INDICATION]
> Bien identifier ce qui arrive au radiateur et ce qui repart. Le pourcentage donné s’applique au volume reçu.

#### Solution

**Capacité de la liaison.** À 96 Mbit/s pendant 3 600 s, on peut transmettre 345,6 milliards de bits. On divise par huit pour exprimer cette capacité en octets.

$$
\begin{aligned}
V_{\mathrm{liaison}} &= \frac{D_u\,t}{8} \\
                      &= \frac{96\times10^6\times3\,600}{8}\ \text{octets} \\
                      &= \boxed{43\,200\,000\,000\ \text{octets}}
\end{aligned}
$$

La liaison permet donc de transmettre **43,2 Go en une heure**.

**Besoin du radiateur.** À 100 %, un Q.RAD reçoit 24 Go dans l’heure. Le volume de résultats vaut 70 % du volume reçu.

$$
\begin{aligned}
V_{\mathrm{retour}} &= 0{,}70\,V_{\text{reçu}} \\
                     &= 0{,}70\times24\ \mathrm{Go} \\
                     &= 16{,}8\ \mathrm{Go}
\end{aligned}
$$

On compte les deux sens dans le même budget horaire.

$$
\begin{aligned}
V_{\mathrm{total}} &= V_{\text{reçu}}+V_{\mathrm{retour}} \\
                    &= 24\ \mathrm{Go}+16{,}8\ \mathrm{Go} \\
                    &= \boxed{40{,}8\ \mathrm{Go}}
\end{aligned}
$$

**La liaison convient même à pleine charge.** La marge est de 2,4 Go en une heure.

### QA.7
> [!INDICATION]
> Pour chaque critère, placer côte à côte la valeur exigée et la valeur calculée. Vérifier qu’elles concernent le même nombre d’appareils et la même durée.

#### Solution

| Vérification | Besoin | Capacité calculée |
|---|---:|---:|
| Calcul sur l’ensemble du parc en 24 h | 55 To | Au moins 58,752 To |
| Échanges d’un Q.RAD à pleine charge en 1 h | 40,8 Go | 43,2 Go |

**Selon la lecture du corrigé officiel, le parc est efficient dans les conditions de l’étude.** Le seuil de 55 To porte sur les données reçues puis traitées. Le volume d’entrée minimal dépasse l’objectif de 3,752 To et le réseau peut acheminer les résultats, à condition que chaque radiateur dispose du débit étudié.

À la charge minimale, les résultats représentent 70 % de 58,752 To, soit environ 41,13 To à renvoyer. Si le seuil de 55 To s’applique aussi aux résultats renvoyés, la conclusion change. Avec 21 h à 40 % et même en portant les 3 h restantes à 100 %, le volume renvoyé reste inférieur à 55 To.

$$
\begin{aligned}
V_{\mathrm{retour,max}} &= 0{,}70\times240\times(21\times9{,}6+3\times24)\ \mathrm{Go} \\
                        &= 45{,}9648\ \mathrm{To}
\end{aligned}
$$

## Partie B — Ajout d’une fonction supplémentaire au radiateur Q.RAD

Il faut informer l’occupant de la qualité de l’air à partir des concentrations de dioxyde de carbone (CO₂) et de composés organiques volatils (COV). On suit une mesure depuis le capteur jusqu’au voyant coloré du téléphone.

**Rappel de cours.** Sur un bus I²C, la ligne SCL fournit l’horloge et SDA porte les données. Sur une liaison série asynchrone UART, chaque émetteur TX envoie ses bits vers un récepteur RX. Les bits de début et de fin délimitent la transmission d’un mot.

### QB.1
> [!INDICATION]
> Dans le DRS2, repérer les éléments déjà présents pour le chauffage. Pour la nouvelle fonction, identifier ce qui mesure, ce qui décide, ce qui transporte le résultat et ce que voit l’utilisateur.

#### Solution

La chaîne conserve la consigne et la mesure de température. On ajoute les deux mesures de gaz et un moyen de transmettre le résultat au téléphone.

| Étape | Éléments du radiateur modifié |
|---|---|
| Acquérir | Écran tactile et thermistance, auxquels s’ajoutent **un capteur de CO₂ et un capteur de COV** |
| Traiter | Carte de commande à microcontrôleur qui détermine le niveau de qualité de l’air |
| Communiquer | Écran tactile et **module Bluetooth** |
| Restituer à l’usager | Affichage sur l’écran tactile et **affichage dans l’application du smartphone** |

La carte conserve sa sortie d’ordres vers le chauffage.

### QB.2
> [!INDICATION]
> Garder les modèles dont la sortie est compatible avec la demande. Comparer leur limite supérieure de mesure au seuil le plus élevé du DTS4.

> [!INDICATION]
> Pour comparer l’encombrement, utiliser les trois dimensions de chaque boîtier. Vérifier que le modèle le plus compact satisfait bien tous les critères obligatoires.

#### Solution

Le DTS5 classe trois références comme numériques. Pour comparer les volumes d’encombrement, on calcule le produit des trois dimensions extérieures.

$$
V=L\,l\,h
$$

| Capteur numérique | Plage du DTS5 (ppm) | Dimensions (mm) | Volume (mm³) |
|---|---|---|---:|
| SEN0159 | 350 à 10 000 | 32 × 52 × 23 | 38 272 |
| MHZ16B | 0 à 2 000 | 92 × 20 × 17 | 31 280 |
| SEN0220 | 0 à 2 000 | 110 × 20 × 17 | 37 400 |

Le DTS4 distingue notamment les concentrations au-delà de 2 500 ppm. Le MHZ16B et le SEN0220 atteignent leur limite avant cette valeur. **Le SEN0159 est le seul capteur numérique du tableau dont la plage permet de franchir les seuils demandés.** Sa plage de 350 à 10 000 ppm justifie le choix.

> [!METHODE]
> Appliquer les critères obligatoires avant de classer les solutions restantes. Le MHZ16B occupe le moins de place, mais il échoue au critère d’étendue de mesure.

### QB.3
> [!INDICATION]
> La suite de l’énoncé fixe le matériel du montage. Distinguer, dans les tableaux des DTS6 et DTS7, les bornes d’alimentation des broches de communication.

> [!INDICATION]
> Sur le DRS3, repérer les doubles noms de certaines broches. Pour chaque sortie de données, identifier l’entrée qui doit la recevoir.

#### Solution

Le montage final associe un **SGP30** pour les deux mesures à un **HC-05** pour le Bluetooth. Voici le câblage du DRS3.

| Module | Broche du module | Raccordement sur la carte de commande |
|---|---|---|
| SGP30 | VIN | 5 V |
| SGP30 | 1V8 | Laisser libre |
| SGP30 | GND | GND |
| SGP30 | SCL | SCL (A5) |
| SGP30 | SDA | SDA (A4) |
| HC-05 | VCC | 5 V |
| HC-05 | GND | GND |
| HC-05 | TXD | RX (0) |
| HC-05 | RXD | TX (1) |

Les deux modules partagent le 5 V et la masse. Le DTS6 précise que **1V8 reste non connectée**.

Sur le bus I²C, SCL et SDA correspondent respectivement à A5 et A4. Pour l’UART, on relie la sortie de chaque appareil à l’entrée de l’autre.

> [!PIEGE]
> La communication radio commence au HC-05. Sa connexion à la carte de commande est filaire.

### QB.4
> [!INDICATION]
> Lire d’abord le DTS8 séparément pour chaque gaz. Dans le programme de la carte, vers quelle case descend-on lorsque les deux tests successifs sont vrais ?

> [!INDICATION]
> Imaginer un cas où les deux mesures conduisent à des couleurs différentes. Quel code unique faut-il transmettre pour respecter la priorité des couleurs ?

> [!INDICATION]
> Dans le programme en blocs, examiner la propriété `Visible` de chacun des quatre indicateurs, y compris celui qui signale une erreur de connexion.

#### Solution

**1. Attribuer un code à chaque mesure.** Le DTS8 exprime les COV en parties par milliard (ppb) et le CO₂ en parties par million (ppm). Les seuils numériques sont différents, mais les codes ont le même sens.

| Code | COV, `sgp.TCOV` (ppb) | CO₂, `sgp.eCO2` (ppm) | Couleur associée |
|---|---|---|---|
| 1 | Moins de 50 | Moins de 500 | Vert |
| 2 | De 50 à 750 inclus | De 500 à 1 000 inclus | Jaune |
| 3 | Plus de 750 | Plus de 1 000 | Rouge |

Dans chaque série de trois appels à `Serial.write`, le premier correspond au dépassement du seuil haut, le deuxième au niveau intermédiaire et le dernier au niveau bas. De haut en bas, on inscrit **3, 2, 1 puis 3, 2, 1**.

**2. Respecter les frontières du DTS8.** Pour que 50 ppb de COV et 500 ppm de CO₂ donnent le code 2, les comparaisons extérieures du gabarit deviennent `sgp.TCOV >= 50` et `sgp.eCO2 >= 500`. Les tests de dépassement de 750 ppb et 1 000 ppm restent stricts.

**3. Envoyer le niveau global et afficher la couleur.** Le gabarit de la carte envoie deux codes successifs, alors que le programme en blocs utilise la valeur déjà traitée `valeur_recue`. Pour respecter la priorité des couleurs, la carte choisit le plus grand des deux codes du relevé et transmet ce seul code. Voici le programme Python pour une liaison série déjà initialisée.

```python
def niveau(mesure, seuil_bas, seuil_haut):
    if mesure > seuil_haut:
        return 3
    if mesure >= seuil_bas:
        return 2
    return 1

def transmettre(sgp, liaison):
    code_cov = niveau(sgp.TCOV, 50, 750)
    code_co2 = niveau(sgp.eCO2, 500, 1000)
    code = max(code_cov, code_co2)
    liaison.write(bytes([code]))
```

Ainsi, si les COV conduisent à 3 et le CO₂ à 1, la couleur finale est rouge. Si les codes sont 1 et 2, elle est jaune. Le vert exige deux codes égaux à 1.

L’octet reçu fournit `valeur_recue`. On renseigne les blocs de visibilité dans l’ordre rouge, jaune, vert, puis problème de connexion.

| `valeur_recue` | `emoji_rouge` | `emoji_jaune` | `emoji_vert` | `prob_de_connexion` |
|---|---|---|---|---|
| 1 | Faux | Faux | Vrai | Faux |
| 2 | Faux | Vrai | Faux | Faux |
| 3 | Vrai | Faux | Faux | Faux |
| Autre | Faux | Faux | Faux | Vrai |

> [!PIEGE]
> Le niveau 2 se transmet sur un octet sous la forme `00000010`. Le caractère `'2'` aurait pour code ASCII `00110010`. La construction `bytes([2])` envoie le premier de ces deux octets.

### QB.5
> [!INDICATION]
> Suivre le sens du transfert lors de l’envoi d’une mesure vers le téléphone. Repérer le tronçon sur lequel on peut relever une tension par rapport à la masse.

#### Solution

La carte de commande vient de calculer un niveau et doit l’envoyer au HC-05. Sur le DRS3, le fil qui porte cette information part de la **sortie TX, broche 1 de la carte de commande**, et rejoint **l’entrée RXD du module HC-05**.

On observe donc une **liaison série asynchrone UART**. Le signal électrique du DTS9 se situe avant la transmission radio Bluetooth du module vers le téléphone.

### QB.6
> [!INDICATION]
> Sur le DTS9, délimiter les huit cases situées entre le bit de départ et celui de parité. Échantillonner au milieu de chaque case, même si la tension ne change pas d’une case à la suivante.

> [!INDICATION]
> Le repère « lsb » indique le poids du premier bit reçu. Pour écrire l’octet dans l’ordre habituel, repérer quel bit doit être placé à droite.

#### Solution

Le signal au repos est à 5 V. Le premier passage à 0 V annonce le départ. Les huit cases suivantes sont les données. Une tension de 5 V représente un 1 et une tension de 0 V un 0.

| Bit reçu dans l’ordre | b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Valeur lue | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Poids | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 |

Les deux intervalles hauts qui suivent les données correspondent à la parité et à l’arrêt. En écrivant le bit de poids fort à gauche, on obtient **`00000011`**.

$$
\begin{aligned}
N &= 1\times2^0+1\times2^1 \\
  &= \boxed{3}
\end{aligned}
$$

Le code 3 indique qu’au moins une des deux mesures dépasse son seuil haut. **L’application affiche l’émoji rouge.** La seule trame observée ne permet pas de désigner le gaz qui a provoqué ce résultat.

> [!METHODE]
> Contrôler le sens de lecture avec les codes possibles. Lire directement les bits reçus comme `11000000` donnerait 192, une valeur absente du DTS8.

## Bilan

**Relier les résultats à la fonction étudiée.** L’isolation réduit les besoins de chauffage et la durée de calcul à haute fréquence. Pour vérifier l’efficience, on contrôle d’abord le volume traité par le parc en 24 h, puis la capacité d’échange d’un seul radiateur en une heure.

**Trois vérifications à réutiliser sur un autre système connecté**

- Pour une commande à seuils, essayer une valeur juste en dessous, une valeur exactement au seuil et une valeur juste au-dessus. C’est ce qui fixe les paliers de Q2.5 et les couleurs de QB.4.
- Pour une transmission, distinguer les bits utiles des bits nécessaires au transport. Ici, 12 000 bits utiles occupent 124,96 µs sur la liaison Ethernet. En UART, le départ, la parité et l’arrêt encadrent les huit bits à décoder.
- Pour un choix technique, écarter les solutions qui ne remplissent pas les exigences avant de comparer coût, empreinte ou encombrement. Cette démarche conduit à l’aluminium pour le dissipateur et au SEN0159 dans la comparaison des capteurs.
