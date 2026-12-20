# Bac technologique STI2D — sti2d nc nov2017 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a4adb0ed9ce0e59ca84ad2f3a5aad1fbff5e3dcc#diff-83d43b93ad8a4ef0d6c688b44faed9fef07dd39536ae8c340b3bfa0ebd6e6aca) |

## Présentation du sujet

Comment passer d’un prélèvement d’air à une information fiable pour le public ? Cette épreuve d’enseignements technologiques transversaux, proposée en Nouvelle-Calédonie en novembre 2017, suit le fonctionnement d’une station fixe de **surveillance de la qualité de l’air extérieur**.

L’épreuve dure **4 h** et la calculatrice est autorisée. Le sujet propose de consacrer **3 h à la partie 1** et **1 h à la partie 2**, indépendante. Les six documents réponses, DR1 à DR6, sont à rendre avec la copie.

| Étape | Questions | Travail principal |
|---|---|---|
| Surveillance et information | Q1.1 à Q1.5 | Relier des seuils à des indices et à des messages horodatés. |
| Sécurité sur le toit | Q1.6 à Q1.10 | Vérifier une résistance mécanique et choisir un matériau. |
| Température du local | Q1.11 à Q1.16 | Lire un abaque et établir un bilan de puissance. |
| Analyse du dioxyde de soufre | Q1.17 à Q1.24 | Suivre un trajet de gaz puis une mesure jusqu’à l’afficheur. |
| Capture des PM10 | Q2.1 à Q2.7 | Calculer une autonomie et contrôler une avance par comptage. |

La difficulté tient surtout au passage d’un document à l’autre. La Q1.12 demande de rapprocher un plan et un abaque. La Q1.23 impose de lire le signal dans un ordre et d’écrire les bits dans l’autre. En cas de blocage, les calculs de rendement de Q1.13 ou de capacité du ruban de Q2.1 peuvent se traiter directement. Garder quelques minutes pour contrôler les unités et les cases des DR.

## Partie 1 — La surveillance de l’air extérieur

## Étude 1 — L’exigence globale de protection de la santé publique est-elle respectée ?

Une association agréée de surveillance de la qualité de l’air (AASQA) publie un indice journalier et peut déclencher des messages au cours de la journée. Les deux décisions s’appuient sur des règles différentes.

**Rappel de cours.** Un diagramme d’exigences décrit les objectifs du système et les fonctions qui y contribuent. Un diagramme d’états précise comment le système réagit à un événement, ici l’arrivée d’une nouvelle moyenne horaire.

### Q1.1
> [!INDICATION]
> Classer les effets du DT1 selon ce qui est touché en premier. Les exemples économiques se trouvent surtout dans l’extrait de presse.

> [!INDICATION]
> Pour la dernière phrase du DR1, expliquer comment une mesure peut entraîner une décision, puis relier cette décision aux trois catégories du tableau.

#### Solution

Le DR1 cite déjà les effets sur la végétation. On peut compléter ses six emplacements libres à partir du DT1.

| Catégorie | Exemple 1 | Exemple 2 |
|---|---|---|
| Environnementale | Le dioxyde de soufre contribue aux pluies acides. | L’ozone participe à l’effet de serre. |
| Économique | Les maladies dues à la pollution entraînent des dépenses de soins pour les ménages et la collectivité. | La pollution entraîne des pertes de productivité agricole. |
| Sociale | L’inhalation de particules altère la fonction respiratoire. | Le dioxyde d’azote rend les bronches des enfants plus sensibles aux infections. |

Le contrôle des polluants permet d’avertir les populations exposées et d’évaluer l’effet des actions engagées pour réduire les émissions. Limiter ces émissions protège la santé, réduit les coûts liés aux maladies et préserve les milieux pour les générations à venir. **Le contrôle de la qualité de l’air concerne donc les trois dimensions du développement durable.**

### Q1.2
> [!INDICATION]
> Partir de la case « Protéger » du DT2. Rechercher toutes les cases portant la mention d’exigence fonctionnelle, y compris sur la même ligne que l’objectif global.

#### Solution

La mission globale est de permettre à chacun de connaître la qualité de l’air qu’il respire. Le DT2 la décompose en quatre fonctions.

| Fonction | Ce que doit faire l’AASQA |
|---|---|
| **Surveiller** | Détecter les dépassements des seuils réglementaires par les polluants. |
| **Prévoir** | Déterminer les tendances d’évolution pour préparer des actions adaptées. |
| **Informer** | Communiquer l’information 24 h sur 24, 365 jours par an. |
| **Assister** | Conseiller les entreprises et les collectivités qui le demandent. |

> [!METHODE]
> Pour distinguer les niveaux d’un diagramme, prendre un exemple. « Prévoir » exprime le service attendu. « Analyser » indique ici le moyen technique de le rendre en soumettant les données à des modèles.

### Q1.3
> [!INDICATION]
> Vérifier d’abord, à partir de la population et du nombre de polluants suivis, quel indice le DT3 permet de calculer.

> [!INDICATION]
> Lire séparément les colonnes des trois polluants. Appliquer ensuite la règle du paragraphe « Publication de l’indice » aux indices obtenus.

#### Solution

L’agglomération compte 79 849 habitants. En dessous de 100 000 habitants, le DT3 autorise le calcul d’un indice simplifié IQa à partir d’un à trois polluants. Les mesures portent ici sur trois polluants. Il manque le dioxyde de soufre pour former l’indice ATMO à quatre polluants.

Les valeurs et les bornes des classes du tableau sont exprimées en $\mu\mathrm{g}\cdot\mathrm{m}^{-3}$.

| Polluant | Mesure | Classe lue dans le DT3 | Indice | Qualificatif |
|---|---:|---|---:|---|
| $\mathrm{NO_2}$ | 3,5 | 0 à 29 | 1 | Très bon |
| $\mathrm{O_3}$ | 121,3 | 105 à 129 | 5 | Moyen |
| PM10 | 20 | 20 à 29 | 3 | Bon |

La valeur de 20 pour les particules est la borne inférieure de la classe d’indice 3. Le DT3 demande de retenir le plus grand indice individuel.

$$\mathrm{IQa}=\max\{1,5,3\}$$

**L’IQa publié vaut 5, soit « Moyen ».** L’ozone détermine l’indice ce jour-là.

> [!PIEGE]
> Les colonnes du DT3 ont des seuils différents. Comparer directement les concentrations pourrait désigner le mauvais polluant. Faire la moyenne des indices atténuerait l’effet du polluant le plus défavorable.

### Q1.4
> [!INDICATION]
> Tracer mentalement l’horizontale du seuil d’information sur chaque graphique du DR2. Lire les heures au pied des barres qui la dépassent.

> [!INDICATION]
> Le DT4 offre deux chemins vers l’état d’alerte. Pour tester celui qui dépend des jours précédents, conserver pour chaque jour la présence ou l’absence d’au moins un dépassement.

#### Solution

Le DT4 traite chaque nouvelle moyenne horaire. Une valeur supérieure à 200 et inférieure à $400\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$ donne lieu à une information avec recommandations, sauf si la condition d’alerte sur trois jours est remplie. Une moyenne horaire atteignant 400 dans la même unité déclencherait directement l’alerte.

Sur les trois relevés, les barres restent toutes sous 400. Le 3 avril, deux barres dépassent 200. Le 4 avril, on en compte quatre, la dernière à 20 h dépassant tout juste la ligne du seuil. Le 5 avril, un seul dépassement suffit, car les deux jours précédents comportent déjà chacun au moins un dépassement.

| Jour du DR2 | Message ? | Case à cocher | Heures à inscrire |
|---|---|---|---|
| 3 avril 2017 | Oui | Information/recommandation | **18 h et 19 h** |
| 4 avril 2017 | Oui | Information/recommandation | **17 h, 18 h, 19 h et 20 h** |
| 5 avril 2017 | Oui | Alerte | **20 h** |

> [!PIEGE]
> Le 4 avril à 17 h, on a déjà observé trois dépassements, mais sur deux jours seulement. Pour le critère de persistance du DT4, plusieurs dépassements dans une même journée ne comptent que pour un jour.

### Q1.5
> [!INDICATION]
> Reprendre la liste de Q1.2. Pour chaque fonction, préciser ce que les deux exemples viennent effectivement de vérifier et ce qu’il resterait à démontrer.

#### Solution

Le calcul de l’IQa illustre la publication d’un indice. Le traitement des trois relevés de $\mathrm{NO_2}$ montre comment détecter les dépassements et déclencher les procédures associées.

Deux fonctions restent à étudier entièrement. Il faut vérifier que les modèles exploitent les données pour **prévoir** les évolutions et que l’association sait **assister** les entreprises et les collectivités à leur demande.

Pour conclure sur l’ensemble de la mission, il faut encore étendre les essais de surveillance et de déclenchement aux autres polluants suivis et contrôler la **continuité de la publication**, y compris la nuit et tout au long de l’année.

## Étude 2 — Quelle solution constructive adopter pour protéger les intervenants sur les toits des stations fixes ?

On caractérise la charge appliquée au garde-corps, puis on vérifie si les matériaux peuvent la supporter. La comparaison environnementale permet de départager les solutions qui respectent les contraintes mécaniques et la limite de masse.

**Rappel de cours.** Une charge linéique s’exprime en newtons par mètre. Une contrainte mécanique s’exprime en pascals, soit en newtons par mètre carré. Le coefficient de sécurité réduit la contrainte admissible par rapport à la limite élastique du matériau.

### Q1.6
> [!INDICATION]
> Sur les quatre dessins, examiner l’unité de la charge, la direction des flèches et la pièce sur laquelle elles s’appliquent.

#### Solution

Le cahier des charges impose une force horizontale répartie sur toute la main courante, avec une densité de $300\ \mathrm{N}\cdot\mathrm{m}^{-1}$. Le mode 2 concentre l’effort en un point. Le mode 3 charge la lisse intermédiaire et le mode 4 charge un montant.

**Le mode 1** répartit bien l’effort sur la lisse supérieure de 3 m. La résultante d’une charge uniforme s’obtient en multipliant sa densité par la longueur chargée.

$$F=fL$$

$$\boxed{F=900\ \mathrm{N}}$$

> [!PIEGE]
> La résultante permet de vérifier l’intensité totale. Pour simuler les contraintes dans la lisse, il faut conserver la répartition de la charge sur les trois mètres.

### Q1.7
> [!INDICATION]
> Comparer la direction de l’effort transmis par la main courante à l’axe d’un montant. Observer ensuite la forme des montants sur le DT5.

#### Solution

Le pied du montant est encastré et sa tête subit une poussée horizontale. L’effort est perpendiculaire à l’axe vertical. Appliqué à distance de l’encastrement, il crée un moment qui courbe le montant, comme sur le DT5. La sollicitation est donc une **flexion simple**.

### Q1.8
> [!INDICATION]
> Chercher deux valeurs sur le DT5. Le maximum calculé figure en haut de l’échelle de couleurs. La propriété du matériau est indiquée à part sous cette échelle.

> [!INDICATION]
> Lire l’inégalité de la première ligne du DR3. Appliquer le coefficient de sécurité une seule fois et comparer des grandeurs dans la même unité.

#### Solution

Un mégapascal vaut un million de pascals. La lecture du DT5 donne les valeurs suivantes.

| Grandeur | Lecture en $\mathrm{N}\cdot\mathrm{m}^{-2}$ | Valeur en MPa |
|---|---:|---:|
| Limite élastique $R_e$ | 150 000 000 | **150** |
| Contrainte maximale $\sigma_{\max}$ | 67 448 000 | **67,448** |

La limite à utiliser pour le dimensionnement est la contrainte admissible.

$$\sigma_{\mathrm{adm}}=\frac{R_e}{s}$$

Avec un coefficient de sécurité de 2, elle vaut 75 MPa. On vérifie donc

$$67{,}448\ \mathrm{MPa}<75\ \mathrm{MPa}$$

La marge est de 7,552 MPa. On entoure **« Respectée »** dans la colonne de l’alliage d’aluminium du DR3.

### Q1.9
> [!INDICATION]
> Le DR3 fournit un volume pour le garde-corps et deux indicateurs par kilogramme. Quelle grandeur faut-il calculer pour passer du kilogramme à la structure entière ?

> [!INDICATION]
> Conserver les chiffres de la masse calculée jusqu’à la fin. Comparer ensuite les trois colonnes sur les lignes qui concernent le garde-corps complet.

#### Solution

Avec la masse volumique $\rho$ et le volume $V$, on calcule $m=\rho V$.

$$m=2\,700\times 5{,}69\times 10^{-3}\ \mathrm{kg}$$

La masse de calcul est de **15,363 kg**, soit environ 15,4 kg. Chaque kilogramme requiert 200 MJ d’énergie primaire et représente une empreinte de 13 kg de $\mathrm{CO_2}$.

$$E=15{,}363\times 200\ \mathrm{MJ}$$

$$m_{\mathrm{CO_2}}=15{,}363\times 13\ \mathrm{kg}$$

On arrondit seulement après avoir obtenu 3 072,6 MJ et 199,719 kg de $\mathrm{CO_2}$. On complète alors le DR3.

| Indicateur pour un garde-corps | Acier | Alliage d’aluminium | Composite |
|---|---:|---:|---:|
| Masse (kg) | 38 | **15,4** | 12,6 |
| Énergie primaire (MJ) | 1 026 | **3 073** | 2 016 |
| Empreinte (kg de $\mathrm{CO_2}$) | 72,2 | **199,7** | 126 |

L’acier est le plus lourd, mais sa production demande seulement 27 MJ par kilogramme. Même pour 38 kg, il reste le moins consommateur d’énergie. **Les deux indicateurs donnent le même classement par impact croissant**, de l’acier au composite puis à l’alliage d’aluminium.

### Q1.10
> [!INDICATION]
> Séparer les exigences qui éliminent une solution de celle qui permet de départager les solutions restantes.

#### Solution

La résistance de l’acier et du composite est validée sur le DR3. La Q1.8 valide celle de l’alliage d’aluminium. L’exigence de masse inférieure à 20 kg élimine l’acier, qui pèse 38 kg.

Le composite et l’alliage d’aluminium conviennent mécaniquement et pèsent moins de 20 kg. Pour la production du garde-corps, le composite économise environ 1 057 MJ et 74 kg de $\mathrm{CO_2}$ par rapport à l’alliage. On choisit donc **le composite fibre de verre et polyester, de masse 12,6 kg**.

> [!METHODE]
> Préciser le périmètre de la comparaison. Le DR3 documente la production primaire. Pour comparer les solutions sur tout leur cycle de vie, il faudrait aussi connaître les conditions d’entretien et de fin de vie.

## Étude 3 — La température de fonctionnement des équipements d’une station fixe est-elle garantie toute l’année ?

La pompe à chaleur (PAC) doit maintenir le local près de 21 °C. En hiver, une partie de la chaleur nécessaire provient des équipements déjà en service. Il faut en tenir compte pour dimensionner le chauffage.

**Rappel de cours.** La résistance thermique surfacique d’une couche homogène est le quotient de son épaisseur en mètres par sa conductivité thermique. Pour une même paroi, les résistances des couches successives s’ajoutent. Pour des parois différentes donnant sur l’extérieur, on additionne les flux perdus.

### Q1.11
> [!INDICATION]
> Vérifier l’unité de longueur dans la colonne des épaisseurs. Compter les couches de parement sur les deux faces du panneau.

#### Solution

Les 40 mm de polystyrène extrudé représentent 0,040 m. Sa conductivité thermique est de $0{,}035\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$. On applique $R=e/\lambda$.

$$R=\frac{0{,}040}{0{,}035}\ \mathrm{m^2\cdot K\cdot W^{-1}}$$

$$\boxed{R\approx 1{,}14\ \mathrm{m^2\cdot K\cdot W^{-1}}}$$

La chaleur traverse successivement un parement, le polystyrène, le contreplaqué et l’autre parement. Les résistances superficielles sont négligées par hypothèse.

$$R_{\mathrm{mp}}=2R_{\mathrm{parement}}+R+R_{\text{contreplaqué}}$$

$$R_{\mathrm{mp}}=\left(2\times 0{,}0065+\frac{0{,}040}{0{,}035}+0{,}0277\right)\mathrm{m^2\cdot K\cdot W^{-1}}$$

$$\boxed{R_{\mathrm{mp}}\approx 1{,}18\ \mathrm{m^2\cdot K\cdot W^{-1}}}$$

Le polystyrène assure à lui seul l’essentiel de la résistance du panneau. La valeur de 1,2 imposée pour la suite est cohérente avec cet arrondi.

### Q1.12
> [!INDICATION]
> La coupe A-A du DT6 donne les deux dimensions horizontales du local. Relever la hauteur sur la vue en élévation, en laissant de côté le garde-corps.

> [!INDICATION]
> Sur le DR4, suivre le parcours fléché de l’exemple en remplaçant ses données par celles du local. La partie basse de l’abaque est commune aux deux surfaces.

#### Solution

**Surfaces à inscrire sur le DR4.** Les cotes extérieures sont 3 000 mm, 2 000 mm et 2 400 mm, soit une longueur de 3 m, une largeur de 2 m et une hauteur de 2,40 m. La porte isole comme le reste du mur. On conserve toute sa surface.

$$S_{\mathrm{mur}}=2(L+\ell)h$$

Le périmètre est de 10 m. En le multipliant par la hauteur, on obtient

$$\boxed{S_{\mathrm{mur}}=24\ \mathrm{m^2}}$$

Le plafond est un rectangle de côtés 3 m et 2 m.

$$\boxed{S_{\mathrm{plafond}}=6\ \mathrm{m^2}}$$

**Écart de température.** On retire la température extérieure à la température intérieure. Un écart de 1 °C correspond à un écart de 1 K.

$$\Delta T=\bigl(21-(-10)\bigr)\ \mathrm{K}$$

$$\boxed{\Delta T=31\ \mathrm{K}}$$

**Lecture de l’abaque.**

1. Sur la graduation verticale du bas, partir de 31 K et aller vers la droite jusqu’à la droite de résistance $1{,}2\ \mathrm{m^2\cdot K\cdot W^{-1}}$.
2. Remonter verticalement. Repérer l’intersection avec la droite de 6 m², puis celle correspondant à 24 m² en interpolant entre 20 et 25 m².
3. Revenir horizontalement à gauche depuis chaque point pour lire les flux en watts.

On retrouve ces lectures par la relation $\phi=S\Delta T/R_{\mathrm{mp}}$.

| Ligne du DR4 | Calcul de contrôle | Flux à reporter |
|---|---|---:|
| Plancher | Valeur fournie | 90 W |
| Plafond | $6\times 31/1{,}2$ | **155 W** |
| Murs | $24\times 31/1{,}2$ | **620 W** |
| Local | $90+155+620$ | **865 W** |

> [!METHODE]
> Le plafond et les murs ont la même composition et subissent le même écart de température. Les murs ont une surface quatre fois plus grande. Ils doivent donc laisser passer quatre fois plus de chaleur.

### Q1.13
> [!INDICATION]
> Écrire le rendement comme le rapport de la puissance utile à la puissance absorbée. Retrouver ensuite les pertes en faisant le bilan des puissances des pompes.

#### Solution

Le rendement de 0,8 signifie que les pompes transmettent 80 % des 1 525 W absorbés sous forme de puissance utile.

$$P_u=\eta P_a$$

$$\boxed{P_u=1\,220\ \mathrm{W}}$$

La fraction restante est dissipée. On la calcule par différence.

$$P_{\mathrm{perdue}}=P_a-P_u$$

$$\boxed{P_{\mathrm{perdue}}=305\ \mathrm{W}}$$

On peut vérifier que 305 W représentent bien 20 % de la puissance absorbée.

### Q1.14
> [!INDICATION]
> Se placer du point de vue de l’air du local. Quelle part de la puissance des pompes le schéma du sujet compte-t-il parmi les apports de chaleur ?

#### Solution

Dans le bilan proposé, les pompes dissipent 305 W sous forme de chaleur. Les autres appareils électriques en dissipent 385 W.

$$\phi_{\text{élec}}=P_{\mathrm{perdue}}+\phi_{\mathrm{autres}}$$

$$\boxed{\phi_{\text{élec}}=690\ \mathrm{W}}$$

> [!PIEGE]
> Les 1 220 W utiles servent au pompage. Ajouter la totalité des 1 525 W absorbés aux autres apports conduirait à compter aussi cette puissance utile comme une perte thermique.

### Q1.15
> [!INDICATION]
> Distinguer les flux qui chauffent le local de ceux qui le refroidissent. En régime permanent, la température reste constante. Isoler la seule puissance encore inconnue.

#### Solution

Les parois évacuent 865 W. Le renouvellement d’air ajoute une perte de 475 W, ce qui porte le total des sorties à 1 340 W. Les appareils en fournissent déjà 690 W. La PAC doit apporter le complément.

$$P_{\mathrm{chauffage}}+\phi_{\text{élec}}=\phi_{\mathrm{local}}+\phi_{\mathrm{air}}$$

$$P_{\mathrm{chauffage}}=\phi_{\mathrm{local}}+\phi_{\mathrm{air}}-\phi_{\text{élec}}$$

$$P_{\mathrm{chauffage}}=(865+475-690)\ \mathrm{W}$$

$$\boxed{P_{\mathrm{chauffage}}\approx 650\ \mathrm{W}}$$

> [!METHODE]
> Vérifier le signe des termes en envisageant une modification du local. Si les appareils dégagent davantage de chaleur, le chauffage doit fournir moins de puissance pour tenir la même température.

### Q1.16
> [!INDICATION]
> Repérer dans le DT7 la ligne correspondant à la température extérieure retenue en hiver. Pour le froid, utiliser le besoin donné après la Q1.15. Mettre toutes les puissances dans la même unité.

#### Solution

On compare les besoins du local aux puissances thermiques **restituées** par la PAC. La ligne « puissance absorbée » concerne sa consommation électrique. À −10 °C, la PAC peut restituer 2,3 kW en chauffage. En réfrigération, elle peut extraire 3,6 kW.

| Mode | Besoin | Puissance disponible | Marge |
|---|---:|---:|---:|
| Chauffage à −10 °C | 650 W | 2 300 W | 1 650 W |
| Réfrigération | 1 635 W | 3 600 W | 1 965 W |

Les deux marges sont positives. **La PAC est dimensionnée pour maintenir le local près de 21 °C toute l’année** dans les conditions étudiées.

## Étude 4 — L’appareil de mesure de la teneur en SO₂ respecte-t-il les contraintes de précision et d’affichage du résultat de la mesure ?

L’analyseur sélectionne un gaz, le fait circuler dans la chambre à fluorescence, puis convertit la concentration en une donnée numérique. La dernière vérification consiste à retrouver la mesure en lisant directement ce que reçoit l’afficheur.

**Rappel de cours.** Une vanne trois voies du DR5 relie l’une des entrées A ou B à la sortie commune AB. Un niveau de commande de 0 V correspond à l’état 0 et un niveau de 5 V à l’état 1. La position au repos laisse passer le gaz de B vers AB.

### Q1.17
> [!INDICATION]
> Suivre le trajet rouge depuis « Entrée échantillon ». À chaque vanne, repérer la lettre de l’orifice par lequel le gaz entre avant de consulter les deux dessins de fonctionnement.

#### Solution

L’air prélevé traverse d’abord V3. Il arrive par la gauche sur son entrée B et sort par AB vers le haut. Cette liaison est obtenue **au repos**, donc avec V3 à 0.

La sortie AB de V3 rejoint l’entrée A de V2. Pour faire passer l’air vers la chambre à fluorescence par AB, il faut **activer V2**. On complète alors le DR5 dans l’ordre des colonnes.

| Phase | V1 | V2 | V3 | V4 |
|---|---:|---:|---:|---:|
| Mesure d’un échantillon d’air | 0 | **1** | **0** | 0 |

> [!PIEGE]
> Les symboles des vannes sont orientés différemment sur le circuit et sur les dessins de détail. Ce sont les lettres des orifices qui identifient le passage ouvert.

### Q1.18
> [!INDICATION]
> Comparer les lignes « manuelle » et « automatique » pour un même gaz. Chercher quelle commande les distingue, puis lire son niveau entre les pointillés du chronogramme.

#### Solution

Les quatre signaux sont lus à l’intérieur de chaque phase de calibrage. On traduit un palier à 5 V par 1 et un palier à 0 V par 0.

| Phase | V1 | V2 | V3 | V4 | Commande distinctive |
|---|---:|---:|---:|---:|---|
| Air zéro | 0 | 1 | 1 | 1 | V4 sélectionne l’air zéro interne. |
| Gaz étalon | 0 | 0 | 0 | 0 | V1 sélectionne le générateur interne. |

Ces deux combinaisons correspondent aux deux lignes du **calibrage automatique**. En procédure manuelle, V4 resterait au repos pour l’air zéro et V1 serait active pour le gaz étalon.

### Q1.19
> [!INDICATION]
> Ne retenir que l’intervalle où les vannes reproduisent la configuration de Q1.17. Le débit est donné par minute et la durée indiquée sur le chronogramme est en secondes.

#### Solution

V2 est active deux fois. La première impulsion correspond au passage de l’air zéro. La seconde, après le gaz étalon, laisse passer l’air extérieur pendant **8,25 s**. Pour un débit constant $Q$, le volume vaut $V=Q\Delta t$.

$$V=2\times\frac{8{,}25}{60}\ \mathrm{L}$$

On trouve 0,275 L. Comme un litre contient 1 000 mL, le volume prélevé est

$$\boxed{V=275\ \mathrm{mL}}$$

### Q1.20
> [!INDICATION]
> Dans le DT8, repérer la ligne d’alerte propre au dioxyde de soufre. Vérifier que le seuil et la borne supérieure de l’analyseur sont exprimés dans la même unité.

#### Solution

D’après le DT8, le seuil d’information pour le $\mathrm{SO_2}$ est de 300 et le seuil d’alerte de $500\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$. La gamme de l’appareil va de 0 à $524\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$.

La borne supérieure dépasse le seuil d’alerte de $24\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$. **Le réglage permet de détecter une concentration atteignant ce seuil.** Pour déclencher le message d’alerte du DT8, il faut encore que la condition sur les moyennes horaires soit remplie pendant trois heures consécutives.

### Q1.21
> [!INDICATION]
> Un bit possède deux états. Compter les combinaisons de douze bits, puis déterminer le dernier code en commençant à zéro.

> [!INDICATION]
> Associer les codes extrêmes aux deux concentrations extrêmes. Combien d’intervalles séparent le premier code du dernier ?

#### Solution

**Rappel de cours.** Un convertisseur analogique-numérique (CAN) associe un code entier à une grandeur continue. Sur $n$ bits, il dispose de $2^n$ codes. La résolution exprime la variation de la grandeur associée à un pas de code.

Ici, le nombre de codes possibles est $2^{12}$.

$$\boxed{N=4\,096\ \text{valeurs}}$$

Les codes vont de 0 à 4 095. Pour une correspondance linéaire entre les extrémités, on associe 0 au code 0 et $524\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$ au code 4 095. Ces deux codes sont séparés par 4 095 pas.

$$q=\frac{C_{\max}-C_{\min}}{N-1}$$

$$q=\frac{524}{4\,095}\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$$

$$\boxed{q\approx 0{,}128\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}}$$

> [!METHODE]
> Une autre convention décrit la pleine échelle comme 4 096 plages de quantification de même largeur. Elle donne $524/4\,096$ par plage, soit également $0{,}128\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$ au millième. Conserver la même convention pour convertir le code suivant.

### Q1.22
> [!INDICATION]
> Le code reçu représente une fraction de la pleine échelle. Appliquer cette même fraction à chacune des deux échelles de concentration données en tête de la page 10.

#### Solution

Le code 271 représente la fraction $271/4\,095$ de l’échelle. Puisque le zéro de la mesure correspond au code 0, on peut multiplier directement cette fraction par la valeur maximale.

Pour l’échelle en microgrammes par mètre cube, on trouve

$$C=\frac{271\times 524}{4\,095}\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$$

$$\boxed{C\approx 34{,}68\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}}$$

La même pleine échelle correspond à 200 parties par milliard, notées ppb.

$$C_{\mathrm{ppb}}=\frac{271\times 200}{4\,095}\ \mathrm{ppb}$$

$$\boxed{C_{\mathrm{ppb}}\approx 13{,}24\ \mathrm{ppb}}$$

À une décimale, on s’attend à lire **13,2 ppb**. On va vérifier ce résultat indépendamment à partir des tensions transmises.

### Q1.23
> [!INDICATION]
> Sur le relevé de la page 11, repérer le premier bit de départ après le bit d’arrêt de l’octet précédent. Compter huit cases de données, puis écarter le bit d’arrêt.

> [!INDICATION]
> Comparer l’ordre des bits sous le premier octet du chronogramme avec les colonnes du DR6. Une fois les bits placés, regrouper les colonnes par quatre pour lire l’hexadécimal.

#### Solution

Le DT9 décrit une transmission sans parité. Le départ à 0 et l’arrêt à 1 encadrent huit bits utiles. On lit le niveau au milieu de chaque case. Le bit B0 arrive le premier.

Pour l’octet 4, on relève `10001100` dans l’ordre d’arrivée. Les bits à 1 sont B0, B4 et B5. Leurs poids permettent de vérifier le décodage.

$$2^0+2^4+2^5=49$$

Le DT10 associe au nombre décimal 49 le caractère `1`. Sur le DR6, B7 est à gauche. Le premier octet s’y écrit donc `0011 0001`, soit `31` en hexadécimal. Le même travail sur les trois octets suivants complète le tableau.

| Lecture et transcription | Octet 4 | Octet 3 | Octet 2 | Octet 1 |
|---|---|---|---|---|
| Ordre d’arrivée B0 à B7 | `10001100` | `11001100` | `01110100` | `01001100` |
| Ligne binaire B7 à B0 | `0011 0001` | `0011 0011` | `0010 1110` | `0011 0010` |
| Ligne hexadécimale | `31` | `33` | `2E` | `32` |
| Ligne ASCII | `1` | `3` | `.` | `2` |

Le caractère `.` sépare les unités des dixièmes. Les quatre octets forment `13.2`. La valeur à reporter est **13,2 ppb**, ce qui confirme l’arrondi de Q1.22.

> [!PIEGE]
> On inverse l’ordre des bits à l’intérieur de chaque octet pour remplir le DR6. On conserve l’ordre des octets de gauche à droite, de l’octet 4 à l’octet 1.

### Q1.24
> [!INDICATION]
> Reprendre les quatre lignes du cahier des charges de la page 8 et associer à chacune un résultat numérique. Vérifier dans quel sens se fait chaque comparaison.

#### Solution

| Critère | Exigence | Preuve apportée |
|---|---|---|
| Finesse de la mesure | Distinguer un écart de $0{,}15\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$ | Le pas du CAN vaut environ $0{,}128\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$. |
| Volume | Au moins 250 mL | Le prélèvement de 275 mL dépasse le minimum de 25 mL. |
| Étendue | Atteindre le seuil d’alerte | Le maximum de 524 dépasse le seuil de $500\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$. |
| Affichage | En ppb avec une décimale | La liaison transmet 13,2 ppb pour le code 271. |

**Les quatre critères sont vérifiés dans le cadre de l’étude.** La précision est ici évaluée à partir de la résolution numérique. Pour évaluer l’exactitude de l’analyseur complet, il faudrait aussi connaître les erreurs du capteur et du calibrage.

## Partie 2 — La capture des particules PM10

Le MP101M recueille les particules sur un ruban. À chaque fin de cycle, le système doit présenter une zone de filtre vierge. Il faut vérifier la longueur disponible, puis étudier comment maintenir un pas régulier pendant tout l’enroulement.

**Rappel de cours.** Un point situé à une distance $r$ d’un axe parcourt $2\pi r$ par tour. Pour calculer une vitesse, on multiplie cette longueur par un nombre de tours par seconde. Pour calculer un déplacement, on la multiplie par le nombre de tours réellement effectués.

### Q2.1
> [!INDICATION]
> Convertir toutes les longueurs en millimètres et retrancher la partie neutralisée. Sur la vue de dessus du DT11, distinguer le diamètre d’un dépôt de l’espacement entre deux centres.

> [!INDICATION]
> Dessiner trois dépôts. Compter les intervalles entre leurs centres, puis ajouter les deux demi-diamètres aux extrémités du dessin.

#### Solution

Sur les 30 m de ruban, la mise en place immobilise 60 cm. Il reste donc $30\,000-600$, soit **29 400 mm utiles**.

Le premier dépôt occupe 10 mm. Chaque dépôt supplémentaire allonge la zone utilisée de 22 mm. Pour $n$ mesures, la longueur occupée en millimètres est

$$L(n)=10+22(n-1)$$

On peut placer 1 335 intervalles complets après le premier dépôt. Pour vérifier la dernière position, on calcule les longueurs nécessaires aux deux nombres de mesures consécutifs.

$$L(1\,336)=29\,380\ \mathrm{mm}$$

$$L(1\,337)=29\,402\ \mathrm{mm}$$

Le dernier dépôt dépasserait de 2 mm dans le second cas. La capacité est donc de **1 336 mesures**. À raison d’un cycle de 24 h, le ruban dure 1 336 jours.

$$D=\frac{1\,336}{365}\ \mathrm{ans}$$

$$\boxed{D\approx 3{,}66\ \mathrm{ans}}$$

### Q2.2
> [!INDICATION]
> Repérer la poulie motrice sur le DT14. Les deux poulies parcourent à leur périphérie la même longueur de courroie par minute. Relier cette longueur à leur diamètre.

#### Solution

La poulie 1 est sur l’arbre du motoréducteur. La poulie 2 et la bobine réceptrice 3 tournent ensemble. En un tour, une poulie de diamètre $d$ entraîne une longueur de courroie $\pi d$. L’égalité des longueurs parcourues par minute impose donc

$$\pi d_1 N_{1/0}=\pi d_2 N_{3/0}$$

$$N_{3/0}=N_{1/0}\frac{d_1}{d_2}$$

Le DT12 donne 20 mm pour la poulie motrice et 40 mm pour la poulie réceptrice.

$$N_{3/0}=1{,}8\times\frac{20}{40}\ \mathrm{tr/min}$$

$$\boxed{N_{3/0}=0{,}9\ \mathrm{tr/min}}$$

> [!METHODE]
> La poulie menée est deux fois plus grande. Pour une même longueur de courroie, elle doit effectuer deux fois moins de tours. Ce contrôle permet de repérer un rapport inversé.

### Q2.3
> [!INDICATION]
> Identifier le rayon qui augmente pendant l’enroulement sur le DT13. Convertir la vitesse de rotation en tours par seconde ou employer directement la formule du document.

#### Solution

Le nombre de tours par seconde de la bobine vaut $N_{3/0}/60$. La longueur de ruban enroulée par tour vaut $2\pi r$. Avec $N_{3/0}$ en tours par minute et $r$ en mètres, on retrouve la relation du DT13.

$$V=\frac{\pi}{30}N_{3/0}r$$

La bobine tourne à vitesse constante. Le minimum est atteint sur le cylindre de rayon 40 mm et le maximum en fin d’enroulement au rayon de 65 mm.

| État de la bobine | Calcul en $\mathrm{m/s}$ | Vitesse en $\mathrm{m/s}$ | Vitesse en $\mathrm{mm/s}$ |
|---|---|---:|---:|
| Début | $\pi\times 0{,}9\times 0{,}040/30$ | 0,00377 | **3,77** |
| Fin | $\pi\times 0{,}9\times 0{,}065/30$ | 0,00613 | **6,13** |

### Q2.4
> [!INDICATION]
> Imaginer que le moteur reste en marche pendant la même durée à chaque cycle. Comparer ce qui se passerait au début et à la fin du ruban.

> [!INDICATION]
> Chercher, sur le DT13, quelle pièce parcourt toujours la même longueur de ruban en un tour.

#### Solution

Pour avancer de 22 mm à 3,77 mm/s, il faut environ 5,84 s. À 6,13 mm/s, il suffit d’environ 3,59 s. Une temporisation fixe ne permet donc pas de conserver le même pas.

Le **codeur incrémental** délivre sur la voie A une impulsion par fenêtre. Compter les impulsions permet de mesurer une fraction de tour. Ce fonctionnement convient pour mesurer le déplacement depuis le dépôt précédent.

Le **galet de rayon fixe de 10 mm** effectue un tour chaque fois qu’une même longueur de ruban défile sans glisser. Une impulsion représente donc toujours la même avance. On peut remettre le compteur à zéro à chaque départ et arrêter l’entraînement au nombre d’impulsions voulu. Sur la bobine, la longueur correspondant à un tour varierait avec le remplissage.

### Q2.5
> [!INDICATION]
> Rapporter le nombre d’impulsions comptées au nombre de fenêtres par tour. Multiplier cette fraction par la circonférence de la pièce qui porte le codeur.

#### Solution

D’après le DT15, les 180 fenêtres produisent 180 impulsions par tour. Les 63 impulsions observées correspondent à la fraction de tour suivante.

$$\theta=\frac{63}{180}\ \mathrm{tr}$$

Le galet effectue donc 0,35 tour. Sans glissement, le déplacement du ruban est la longueur d’arc parcourue sur le galet de rayon $R$.

$$d_{\mathrm{th}}=2\pi R\theta$$

$$d_{\mathrm{th}}=2\pi\times 10\times 0{,}35\ \mathrm{mm}$$

On obtient exactement $7\pi\ \mathrm{mm}$, soit

$$\boxed{d_{\mathrm{th}}\approx 21{,}99\ \mathrm{mm}}$$

> [!PIEGE]
> L’angle est ici donné en tours. Pour un tour, on doit retrouver la circonférence entière. La formule $d=R\theta$ s’emploie lorsque l’angle est exprimé en radians.

### Q2.6
> [!INDICATION]
> Calculer d’abord l’écart en millimètres. Diviser par la valeur théorique conservée sans arrondi, puis convertir en pourcentage.

#### Solution

La mesure de 22,5 mm dépasse la valeur théorique d’environ 0,509 mm. On rapporte cet écart à la longueur théorique.

$$\varepsilon=\frac{\lvert d_{\mathrm{mes}}-d_{\mathrm{th}}\rvert}{d_{\mathrm{th}}}\times 100\,\%$$

$$\varepsilon=\frac{22{,}5-7\pi}{7\pi}\times 100\,\%$$

$$\boxed{\varepsilon\approx 2{,}31\,\%}$$

> [!METHODE]
> Deux comparaisons sont utiles. Pour évaluer le modèle, la référence est $7\pi\ \mathrm{mm}$. Pour juger la conformité du pas, le cahier des charges fixe la référence à 22 mm. Dans ce second cas, l’écart de 0,5 mm représente environ 2,27 %.

### Q2.7
> [!INDICATION]
> Préparer une phrase pour la capacité et la durée de vie, puis une pour la régularité de l’avance. Transformer la tolérance en deux longueurs limites pour comparer directement le résultat de l’essai.

#### Solution

Le ruban permet **1 336 mesures** au pas nominal, soit **3,66 ans** à une mesure par jour. Il dépasse les minima de 1 200 mesures et de trois ans. Le comptage sur le galet permet de régler le pas malgré la variation de vitesse. La tolérance de 5 % sur 22 mm autorise un écart de 1,1 mm. Le pas mesuré de **22,5 mm** est compris entre **20,9 et 23,1 mm**. **Le système permet une campagne conforme au cahier des charges.**

> [!METHODE]
> Vérifier aussi la capacité dans le cas le plus défavorable. Même en réservant 23,1 mm par mesure, 1 200 mesures consomment 27,72 m. Les 29,4 m disponibles suffisent encore.

## Bilan

- **Lire un seuil dans son contexte.** L’indice journalier retient le polluant le plus défavorable. L’alerte du 5 avril à 20 h tient à la répétition des dépassements sur trois jours.
- **Choisir une solution sous contraintes.** Vérifier la résistance et la masse avant de comparer les impacts de production. Cet ordre conduit au garde-corps en composite.
- **Établir un bilan thermique.** Les pertes des pompes sont un apport pour le local. Les retrancher des besoins permet de retrouver les 650 W de chauffage.
- **Contrôler une conversion.** Le code 271 et la trame ASCII conduisent indépendamment à 13,2 ppb à l’affichage.
- **Relier une rotation à une longueur.** Sur un enrouleur, distinguer le rayon qui impose la vitesse de celui qui sert à mesurer le déplacement. Ici, le galet permet d’associer 63 impulsions à une avance très proche de 22 mm.
