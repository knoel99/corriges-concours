# Bac technologique STI2D — Corrigé — bac STI2D 2I2D AC 2025 Nouvelle-Calédonie - Centre Aquatique Balsan’éo 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d8dd4aeb7587a94532a557bbcdba2b930de99822#diff-5db148b9cf1fe926c1754124aed76af4d2809863cdb2929626edfed78a1b16b6) |

## Présentation du sujet

Comment vérifier que les choix de construction du centre aquatique Balsan’éo, à Châteauroux, répondent aux exigences annoncées ? L’épreuve de 2I2D demande de retrouver une donnée sur un document technique, de l’utiliser dans un calcul puis de prendre position sur un critère précis. Les **28 questions** se répartissent entre deux parties indépendantes, à traiter sur des copies séparées en **4 h**. La calculatrice est autorisée en mode examen ou sans mémoire.

| Travail à mener | Durée indicative | Documents à rendre |
|---|---|---|
| Partie commune, Q1.1 à Q5.2. Démarche HQE, déperditions et soleil, eaux pluviales, air des halles, eau des bassins. | 2 h 30 | DR1 à DR4 |
| Architecture et construction, QA.1 à QB.7. Réverbération et isolation de la salle polyvalente, puis descente de charges jusqu’au sol. | 1 h 30 | DRS1 à DRS4 |

Les calculs sont courts. La difficulté tient surtout aux changements d’unités et au choix de la grandeur à comparer au seuil. Les Q1.2, Q3.1, Q4.1 et QA.3 se traitent directement à partir des documents. Réserver du temps pour compléter les tableaux des parois, de l’acoustique et des charges. En cas de blocage, les données de reprise fournies avant Q2.4 et QB.6 permettent de continuer.

## Partie commune (12 points)

Le DT2 rassemble les exigences. Pour chaque vérification, repérer l’identifiant, la grandeur à contrôler et le sens de la comparaison. Les valeurs du site sont celles de Châteauroux dans l’Indre, même si l’épreuve a lieu en Nouvelle-Calédonie.

## Partie 1 — Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

**Rappel de cours.** Les piliers du développement durable donnent les finalités du projet. La démarche HQE les traduit en cibles plus précises. Le maître d’ouvrage fixe les objectifs et des indicateurs permettent d’apprécier les résultats.

### Q1.1
> [!INDICATION]
> Relire la définition du DT1. Relever ce qui concerne le milieu naturel, les utilisateurs et le coût de l’ouvrage au cours de sa vie.

> [!INDICATION]
> Choisir une décision concrète du projet et examiner ses effets pour les usagers ou pour la collectivité qui exploite la piscine.

#### Solution

Balsan’éo doit pouvoir accueillir des baigneurs toute l’année. Le chauffage de la halle, par exemple, contribue à leur confort et occasionne à la fois une consommation d’énergie et une dépense pour la collectivité. Le DT1 invite à examiner ces effets ensemble.

- **Pilier environnemental.** On évalue les impacts depuis la construction jusqu’à la fin de vie. À Balsan’éo, maîtriser la consommation d’eau, utiliser les apports solaires et préserver la biodiversité limitent ces impacts.
- **Pilier sociétal.** L’ouvrage doit convenir aux activités prévues et offrir un cadre sain. Une eau de qualité, une humidité adaptée aux baigneurs et une ventilation peu bruyante répondent à des besoins précis.
- **Pilier économique.** Les quatorze cibles servent à comparer des solutions en tenant compte de l’investissement, de l’entretien et des dépenses à venir. Une isolation efficace réduit par exemple la dépense de chauffage en exploitation.

**La démarche HQE associe ainsi la maîtrise des impacts, la qualité d’usage et la maîtrise des coûts sur la durée de vie du bâtiment.**

### Q1.2
> [!INDICATION]
> Suivre chaque barre du graphique du DT1 jusqu’à son extrémité droite. Ranger le numéro de la cible dans une seule colonne.

> [!INDICATION]
> Repérer dans le DT2 la fraction minimale attendue. Quel est le nombre de cibles de référence pour calculer cette fraction ?

#### Solution

Le niveau atteint est le dernier niveau coloré de la ligne. Une barre qui traverse la colonne « performant » et se poursuit au niveau supérieur est comptée dans ce niveau supérieur.

| Niveau atteint | Cibles du DT1 |
|---|---|
| Performant | 7. Maintenance et pérennité des performances environnementales, 9. Confort acoustique, 12. Qualité sanitaire des espaces, 13. Qualité sanitaire de l’air |
| Très performant | 4. Gestion de l’énergie, 5. Gestion de l’eau, 8. Confort hygrothermique, 14. Qualité sanitaire de l’eau |

On dénombre quatre cibles dans chaque ligne. Les six cibles restantes sont au niveau de base. Le pourcentage recherché est donc

$$p=100\,\frac{n_{\mathrm{performant}}+n_{\text{très performant}}}{n_{\mathrm{total}}}$$

$$p=100\,\frac{4+4}{14}$$

$$\boxed{p\simeq 57{,}1\,\%}$$

Le DT2 demande qu’au moins la moitié des quatorze cibles atteigne l’un de ces deux niveaux. Il en faut donc sept. **Avec huit cibles, l’exigence 1.1 est satisfaite.**

## Partie 2 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

On évalue les pertes de chaleur par les parois, puis celles liées au renouvellement de l’air. Les données de janvier permettent ensuite de comparer la puissance perdue aux gains par les vitrages.

**Rappel de cours.** La résistance thermique surfacique $R_t$ mesure l’opposition au transfert de chaleur. Plus elle est grande, plus son inverse $U$ est petit. Pour une paroi entière, $D$ indique combien de watts sont perdus pour un kelvin d’écart entre ses deux faces.

### Q2.1
> [!INDICATION]
> Repérer les quatre cases vides des colonnes $U$ et $D$ du tableau 1 du DR1. Deux concernent une propriété par mètre carré, les deux autres l’ensemble d’une paroi. Le total des déperditions est à compléter au bas du tableau.

> [!INDICATION]
> Partir de la résistance pour trouver un coefficient. Pour trouver une déperdition, examiner quelle opération sur les unités fait disparaître le mètre carré du dénominateur.

#### Solution

Le coefficient de transmission thermique et la déperdition s’obtiennent successivement par

$$U=\frac{1}{R_t}$$

$$D=US$$

Ainsi, le coefficient du vitrage 11 vaut $1/0{,}71$, soit environ **1,41 W/(m²·K)**. Pour la toiture A, l’inverse de 6,25 vaut **0,16 W/(m²·K)**.

Le vitrage 10 a une surface de 609 m². Le produit $1{,}52\times609$ vaut 925,68 W/K. Pour la toiture B, on peut garder l’inverse de la résistance sans l’arrondir avant la multiplication.

$$D_B=\frac{S_B}{R_{t,B}}$$

$$D_B=\frac{1\,829}{7{,}14}\ \mathrm{W/K}$$

On trouve environ 256,16 W/K. Les valeurs manquantes du DR1 apparaissent en gras.

| Repère du DR1 | $S$ (m²) | $R_t$ (m²·K/W) | $U$ (W/(m²·K)) | $D$ (W/K) |
|---|---:|---:|---:|---:|
| 1. Façades RDC et R+1 | 1 620 | 7,69 | 0,13 | 210,6 |
| 2. Façades cintrées | 420 | 4,34 | 0,23 | 96,6 |
| 10. Vitrage du hall des bassins | 609 | 0,66 | 1,52 | **925,7** |
| 11. Vitrage du hall balnéo | 152 | 0,71 | **1,41** | 214,3 |
| 12. Mur-rideau de l’accueil | 178 | 0,59 | 1,69 | 300,8 |
| 14. Menuiseries horizontales | 193 | 0,62 | 1,61 | 310,7 |
| A. Toiture des bassins et de la balnéo | 3 105 | 6,25 | **0,16** | 496,8 |
| B. Autres toitures | 1 829 | 7,14 | 0,14 | **256,2** |
| C. Plancher sur RDC | 4 375 | 3,57 | 0,28 | 1 225,0 |
| D. Plancher sur extérieur | 412 | 7,14 | 0,14 | 57,7 |

Ces parois sont soumises au même écart de température dans le modèle. On additionne leurs contributions pour obtenir la perte par kelvin du bâtiment.

$$D_{\mathrm{totpar}}=\sum_i D_i$$

$$\boxed{D_{\mathrm{totpar}}=4\,094{,}4\ \mathrm{W/K}}$$

> [!METHODE]
> Le coefficient déjà arrondi à 0,14 W/(m²·K) donne 256,06 W/K pour B, soit 256,1 W/K et un total de 4 094,3 W/K. Le dixième d’écart vient de l’arrondi intermédiaire. Indiquer le calcul employé suffit à le justifier.

### Q2.2
> [!INDICATION]
> Regrouper les repères avant de classer les résultats. La valeur la plus élevée sur une seule ligne ne désigne pas forcément la première famille du tableau 2.

> [!INDICATION]
> Pour les deux familles en tête, revenir au produit qui donne la déperdition. Comparer séparément les coefficients et les surfaces.

#### Solution

On reprend les déperditions calculées ou fournies au tableau 1. Les sous-totaux de la toiture et des planchers s’écrivent, en W/K,

$$D_{\mathrm{toiture}}=496{,}8+256{,}2$$

$$D_{\mathrm{planchers}}=1\,225+57{,}7$$

Ces sommes donnent respectivement 753,0 et 1 282,7 W/K. Pour chaque famille $j$, on calcule ensuite

$$p_j=100\,\frac{D_j}{D_{\mathrm{totpar}}}$$

| Famille du DR1 | Repères | Déperdition (W/K) | Part du total |
|---|---|---:|---:|
| Façades | 1 et 2 | 307,2 | 7,50 % |
| Menuiseries | 10, 11, 12 et 14 | 1 751,55 | **42,78 %** |
| Toiture | A et B | 753,0 | 18,39 % |
| Planchers | C et D | 1 282,7 | **31,33 %** |

**Les menuiseries arrivent en tête.** Les vitrages verticaux et horizontaux totalisent 1 132 m². Chaque mètre carré transmet beaucoup de chaleur, avec des coefficients de 1,41 à 1,69 W/(m²·K), contre 0,13 à 0,23 pour les façades opaques.

**Les planchers viennent ensuite.** Le plancher C a un coefficient de seulement 0,28 W/(m²·K), mais il s’étend sur 4 375 m². À lui seul, il perd 1 225 W/K. Les deux familles cumulent **74,11 %** des pertes de l’enveloppe.

> [!METHODE]
> La somme des quatre parts doit retrouver 100 % aux arrondis près. Le classement porte ici sur les parois, avant prise en compte de la ventilation.
>
> Le DR1 corrigé obtient 752,9 W/K pour la toiture en utilisant le coefficient $U_B$ arrondi à 0,14 W/(m²·K). Ce dixième de différence laisse la part de la toiture à 18,39 %.

### Q2.3
> [!INDICATION]
> Repérer dans la phrase sur la ventilation la grandeur qui représente 100 %. Quelle fraction de cette grandeur reste attribuable aux parois ?

#### Solution

Les déperditions finales comprennent celles des parois et celles de la ventilation mécanique contrôlée (VMC).

$$D_{\mathrm{totfin}}=D_{\mathrm{totpar}}+D_{\mathrm{VMC}}$$

$$D_{\mathrm{VMC}}=0{,}33D_{\mathrm{totfin}}$$

On regroupe les termes contenant le total final. Les 4 094,4 W/K trouvés en Q2.1 représentent donc 67 % du total cherché.

$$0{,}67D_{\mathrm{totfin}}=D_{\mathrm{totpar}}$$

$$D_{\mathrm{totfin}}=\frac{4\,094{,}4}{0{,}67}\ \mathrm{W/K}$$

$$\boxed{D_{\mathrm{totfin}}\simeq 6\,111\ \mathrm{W/K}}$$

Par différence, la ventilation occasionne environ 2 017 W/K de pertes.

> [!PIEGE]
> Ajouter 33 % à la valeur des parois reviendrait à calculer les pertes de ventilation sur la seule enveloppe. L’énoncé fixe leur part dans le total final.

### Q2.4
> [!INDICATION]
> Choisir la ligne de température adaptée à une étude du mois moyen de janvier, puis chercher dans l’énoncé la valeur de déperdition prévue pour la suite.

#### Solution

La valeur imposée à partir de cette question est de 6 110 W/K. Le DT5 donne 4,1 °C en moyenne à Châteauroux en janvier. Avec une température intérieure de 28 °C, l’écart est positif.

$$\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}$$

$$\Delta T=23{,}9\ \mathrm K$$

On multiplie la déperdition exprimée en W/K par cet écart.

$$P_{\mathrm{tp}}=D_{\mathrm{totfin}}\Delta T$$

$$P_{\mathrm{tp}}=6\,110\times23{,}9\ \mathrm W$$

$$\boxed{P_{\mathrm{tp}}=146\,029\ \mathrm W}$$

En divisant par 1 000, on retrouve **environ 146 kW**.

> [!METHODE]
> Une différence de température a la même valeur numérique en kelvins et en degrés Celsius. Le produit de W/K par des K donne des W. Une consommation d’énergie en kWh nécessiterait en plus une durée en heures.

### Q2.5
> [!INDICATION]
> Sur la carte du DT5, repérer le département de l’Indre, puis la colonne du mois étudié. Associer à chaque orientation le vitrage qui reçoit le rayonnement.

> [!INDICATION]
> Pour l’ouest, vérifier la surface vitrée en retranchant la partie opaque de la surface brute. Distinguer les lignes est et ouest du tableau solaire.

#### Solution

L’Indre, département 36, est en zone H2. Pour une orientation donnée, le flux solaire par mètre carré de vitrage est $I_s$. La puissance reçue vaut

$$A_{\mathrm{sth}}=I_s S_{\text{vitrée}}$$

La surface ouest est de 263 m², obtenue en retranchant 959 m² opaques aux 1 222 m² de façade. Pour la toiture, la différence entre 3 105 et 2 912 m² donne 193 m². En janvier, le DT5 indique 37,8 W/m² à l’ouest et 57,7 W/m² à l’horizontale.

Avec les valeurs du DT5, on complète le tableau 3 du DR2.

| Orientation | Calcul avec le DT5 | Apport (W) |
|---|---:|---:|
| Verticale sud | $84{,}5\times292$ | 24 674 |
| Verticale est | $37\times208$ | 7 696 |
| Verticale nord | $21{,}8\times274$ | 5 973,2 |
| Verticale ouest | $37{,}8\times263$ | **9 941,4** |
| Horizontale | $57{,}7\times193$ | **11 136,1** |
| **Total** | | **59 420,7** |

Le DR2 corrigé utilise 37 W/m² pour l’ouest, valeur figurant sur la ligne est du DT5. Cette lecture donne 9 731 W à l’ouest et 59 210,3 W au total.

### Q2.6
> [!INDICATION]
> Pour former le pourcentage, identifier la puissance qui représente la totalité du besoin. Exprimer les deux puissances dans la même unité avant la division.

#### Solution

Le besoin retenu est la puissance perdue en Q2.4. La proportion couverte par le soleil est

$$p_{\mathrm{sol}}=100\,\frac{A_{\mathrm{sth,tot}}}{P_{\mathrm{tp}}}$$

Avec les apports calculés en Q2.5 à partir du DT5,

$$p_{\mathrm{sol}}=100\,\frac{59\,420{,}7}{146\,029}$$

On trouve **40,7 %** à un chiffre après la virgule. Le tiers de 146 029 W vaut environ 48,7 kW. L’apport de 59,4 kW dépasse cette puissance. **L’exigence 1.2 est donc satisfaite en janvier.**

Avec le total du DR2 corrigé, on obtient 40,5 % et la même conclusion.

## Partie 3 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

**Rappel de cours.** Un bassin de rétention remplit deux fonctions. Sa capacité, en m³, limite le volume qu’il peut accueillir. Son débit de fuite, en L/s ou en m³/h, détermine le temps nécessaire pour évacuer cette eau. Le DT2 impose une vérification pour chacune.

### Q3.1
> [!INDICATION]
> Identifier dans la définition du coefficient de ruissellement le volume qui concerne toute la pluie et celui qui parvient aux ouvrages de rétention.

#### Solution

En cas de crue centennale, le volume précipité $V_p$ atteint 369 m³. Le coefficient $C_r$ donne la fraction dirigée vers la rétention.

$$C_r=\frac{V_a}{V_p}$$

En multipliant par $V_p$ et en écrivant 82 % sous forme décimale, on obtient

$$V_a=0{,}82\times369\ \mathrm{m^3}$$

$$\boxed{V_a=302{,}58\ \mathrm{m^3}}$$

Le résultat est inférieur au volume de pluie, ce qui est cohérent avec un coefficient de ruissellement inférieur à un.

### Q3.2
> [!INDICATION]
> Exprimer le volume à évacuer et le débit dans des unités compatibles. Dans quelle unité de temps le résultat sort-il si le débit reste en litres par seconde ?

#### Solution

Le débit $D_f$ est le volume écoulé par unité de temps. Pour un débit constant, la durée cherchée vaut

$$t_v=\frac{V_a}{D_f}$$

Chaque mètre cube contient 1 000 L. On doit évacuer 302 580 L à raison de 4 L par seconde, ce qui demande 75 645 s. Pour passer en heures,

$$t_v=\frac{302\,580}{4\times3\,600}\ \mathrm h$$

$$\boxed{t_v=21{,}0125\ \mathrm h}$$

La partie décimale représente 45 s. Le temps de vidange est donc **d’environ 21 h**.

> [!METHODE]
> On peut aussi convertir le débit en m³/h. En une heure, 4 L/s permettent d’évacuer 14 400 L, soit 14,4 m³. La division de 302,58 par 14,4 donne directement la durée en heures.

### Q3.3
> [!INDICATION]
> Relever sur le DT7 les trois dimensions utiles de chaque rectangle grisé. La profondeur d’enfouissement de la zone a-t-elle un rôle dans le volume intérieur ?

> [!INDICATION]
> Distinguer la capacité disponible du volume effectivement apporté par la crue. Vérifier séparément les deux conditions du DT2.

#### Solution

Pour chaque bassin, la capacité utile est le produit de la longueur, de la largeur et de la hauteur utile. Les deux bassins de même emprise ont des hauteurs différentes.

$$V_{b1}=\sum_i L_i\,l_i\,h_i$$

| Bassin du DT7 | Produit des dimensions en mètres | Volume utile (m³) |
|---|---:|---:|
| Haut du plan | $76\times3\times0{,}75$ | 171,00 |
| Milieu du plan | $100\times1\times0{,}72$ | 72,00 |
| Bas du plan | $76\times3\times0{,}69$ | 157,32 |
| **Zone 1** | | **400,32** |

- **Stockage.** Après réception de 302,58 m³, il reste $400{,}32-302{,}58$ m³, soit une réserve de 97,74 m³.
- **Évacuation.** La vidange des eaux de la crue prend 21 h et 45 s, soit moins d’une journée. On peut aussi vérifier qu’en 24 h le débit de fuite permet d’évacuer $14{,}4\times24$ m³, soit 345,6 m³.

**La zone 1 satisfait à l’exigence 1.3 pour la crue étudiée.** La durée calculée porte sur le volume recueilli lors de cet événement. Une vidange de toute la capacité de stockage demanderait davantage de temps.

## Partie 4 — Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

La centrale de traitement de l’air (CTA) doit assurer le confort des usagers tout en renouvelant l’air sans bruit excessif. **Rappel de cours.** Dans un réseau de ventilation en régime établi, à masse volumique supposée constante, la somme des débits qui entrent dans une jonction est égale à la somme des débits qui en sortent. Pour une section donnée, la vitesse moyenne augmente avec le débit.

### Q4.1
> [!INDICATION]
> Placer le point de fonctionnement sur le diagramme du DT8. Lire la légende de la région qui le contient et identifier les usagers concernés.

#### Solution

L’axe horizontal donne la température résultante sèche et l’axe vertical l’humidité relative. À partir de 26 °C, on monte jusqu’à l’horizontale correspondant à 70 %. L’intersection se trouve dans la **zone de confort commune aux baigneurs secs et mouillés**.

L’évaporation de l’eau sur la peau refroidit les personnes qui sortent du bassin. Un air trop sec accentuerait ce refroidissement. Le couple retenu convient aussi aux personnes déjà sèches qui restent dans la halle. **Ce réglage assure donc le confort des deux groupes sur le diagramme.**

> [!PIEGE]
> Le DT8 porte sur une température résultante sèche de 26 °C. La consigne de 28 °C de la partie 2 intervient dans le calcul des pertes de chauffage.

### Q4.2
> [!INDICATION]
> Sur le DR3, partir des locaux et suivre les flèches jusqu’à l’échangeur. Identifier le conduit qui collecte l’air et celui qui le distribue.

> [!INDICATION]
> Pour chaque case, ne retenir que les branches reliées au même conduit. À l’intérieur de l’échangeur, les deux tracés se croisent sans mélanger les flux.

#### Solution

Côté intérieur, la flèche du haut pointe vers la gauche. Elle correspond à la **reprise** de l’air des locaux. Les trois branches de 14 000, 30 000 et 36 000 m³/h rejoignent ce collecteur.

La flèche du bas pointe vers la droite. Elle correspond à l’**insufflation** d’air neuf vers le rez-de-chaussée bas et le niveau R+2. Le débit se partage entre ces deux branches. Dans les deux cas, on utilise la conservation du débit à la jonction.

$$Q_{\mathrm{principal}}=\sum_i Q_i$$

| Case du DR3 côté intérieur | Débits des branches (m³/h) | Débit à inscrire (m³/h) |
|---|---:|---:|
| En haut, reprise vers l’échangeur | $14\,000+30\,000+36\,000$ | **80 000** |
| En bas, insufflation vers les locaux | $32\,000+48\,000$ | **80 000** |

**Les deux cases reçoivent 80 000 m³/h.** L’égalité des débits repris et insufflés montre que le réseau est équilibré dans ce modèle.

### Q4.3
> [!INDICATION]
> Comparer les unités du DR3 à celles de l’exigence 1.6.2. Que devient le débit d’un circuit lorsqu’il est exprimé par seconde ?

#### Solution

La CTA renouvelle chaque heure 80 000 m³ d’air. On multiplie les mètres cubes par 1 000 pour obtenir des litres et on répartit ce volume sur les 3 600 secondes de l’heure. On note $q_h$ la valeur numérique en m³/h et $q_s$ celle en L/s.

$$q_s=q_h\frac{1\,000}{3\,600}$$

$$q_s=\frac{80\,000\times1\,000}{3\,600}$$

On obtient **22 222 L/s** environ. Le DT2 impose un débit compris entre 20 000 et 25 000 L/s. **L’exigence 1.6.2 est satisfaite.**

> [!PIEGE]
> Additionner la reprise et l’insufflation compterait deux fois le renouvellement de l’air. On peut faire le contrôle sur l’un ou l’autre circuit puisqu’ils sont équilibrés.

### Q4.4
> [!INDICATION]
> Choisir de travailler sur une seule gaine. Partager le débit du circuit avant de calculer la vitesse.

> [!INDICATION]
> Convertir le diamètre en mètres et le débit en mètres cubes par seconde. Écrire l’aire d’un disque à partir du rayon, puis remplacer le rayon par la moitié du diamètre.

#### Solution

Les huit gaines reçoivent la même part du débit. Pour une gaine,

$$Q_g=\frac{Q_{\mathrm{CTA}}}{8}$$

$$Q_g=10\,000\ \mathrm{m^3/h}$$

Le débit à utiliser dans la formule de la vitesse vaut donc $10\,000/3\,600$ m³/s, soit environ 2,778 m³/s.

Le diamètre de 800 mm correspond à 0,800 m. La section de passage d’une gaine circulaire est

$$S_g=\frac{\pi d^2}{4}$$

$$S_g\simeq 0{,}5027\ \mathrm{m^2}$$

Un débit est le produit de la vitesse moyenne par la section traversée. En isolant la vitesse, on obtient

$$V=\frac{Q_g}{S_g}$$

$$V=\frac{4\times(10\,000/3\,600)}{\pi\times0{,}800^2}\ \mathrm{m/s}$$

$$\boxed{V\simeq 5{,}53\ \mathrm{m/s}}$$

Cette vitesse est inférieure à la limite de 6 m/s retenue pour réduire le bruit d’écoulement. **Le critère de l’exigence 1.6.1 est respecté.**

> [!METHODE]
> Le calcul sur l’ensemble du réseau donne la même vitesse en divisant le débit total par la section totale des huit gaines. Dès que l’on a partagé le débit par huit, il faut utiliser la section d’une seule gaine.

## Partie 5 — Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

**Rappel de cours.** Un ratio rapporte deux quantités mesurées sur une même période. En Q5.1 on répartit la consommation annuelle entre les visites. En Q5.2 on répartit une masse journalière sur le volume d’eau traité pendant la journée.

### Q5.1
> [!INDICATION]
> Repérer les lignes à compléter dans le DR4. Pour chacune, chercher le volume du même poste dans le DT9 et lire l’unité portée sur l’étiquette.

> [!INDICATION]
> Tester le calcul sur la ligne déjà renseignée de la vidange. Pour choisir la lettre, utiliser ensuite la somme des lignes du tableau.

#### Solution

Pour un poste de volume annuel $V_i$ en m³ et une fréquentation annuelle de $N$ baigneurs, le nombre de litres par baigneur est

$$r_i=\frac{1\,000 V_i}{N}$$

À titre de contrôle, les 3 190 m³ de vidange donnent $3\,190\,000/245\,000$, soit environ 13,02 L par baigneur. Le DR4 retient 13 L pour cette ligne. Pour les deux postes manquants, on calcule de même, en litres par baigneur,

$$r_{\mathrm{renouvellement}}=\frac{8\,082\,000}{245\,000}$$

$$r_{\mathrm{douches}}=\frac{4\,893\,000}{245\,000}$$

Les quotients valent respectivement 32,99 et 19,97 à deux décimales. En arrondissant ces deux lignes au litre et en conservant les valeurs déjà inscrites, on obtient le tableau 4.

| Poste | Volume annuel du DT9 (m³) | Ratio du DR4 (L/baigneur) |
|---|---:|---:|
| Nettoyage, lavabos et sanitaires | 2 936 | 12 |
| Évaporation | 3 221 | 13,15 |
| Vidange | 3 190 | 13 |
| Renouvellement des bassins | 8 082 | **33** |
| Douches | 4 893 | **20** |
| Arrosage | 1 | Négligeable |
| **Total** | **22 323** | **91,15** |

L’arrosage représente environ 0,004 L par baigneur. À la précision du tableau, la somme $12+13{,}15+13+33+20$ vaut **91,15 L par baigneur**. La tranche de 80 à 100 correspond à la **lettre C à entourer**. La valeur reste strictement inférieure à 100 L par baigneur. **L’exigence 1.5.3 est satisfaite.**

> [!METHODE]
> Pour contrôler le résultat, additionner les volumes avant toute division. Les 22 323 m³ du DT9 donnent directement 91,11 L par baigneur au centième. L’écart de 0,04 L avec le DR4 provient des arrondis poste par poste et laisse le classement inchangé.

### Q5.2
> [!INDICATION]
> Déterminer la durée d’ouverture, puis le volume qui passe dans le circuit pendant cette durée. Convertir séparément la masse et le volume dans les unités du DT2.

#### Solution

La durée d’ouverture est la différence entre 19 h et 7 h, soit 12 h. Avec le débit horaire $q$ du bassin sportif, le volume journalier pris en compte est

$$V_{\mathrm{jour}}=q\,\Delta t$$

$$V_{\mathrm{jour}}=526\times12\ \mathrm{m^3}$$

On obtient 6 312 m³, soit 6 312 000 L. D’autre part, un kilogramme contient un million de milligrammes. Les 1,5 kg journaliers représentent donc 1 500 000 mg.

$$Q_c=\frac{m_{\mathrm{chlore}}}{V_{\mathrm{jour}}}$$

$$Q_c=\frac{1\,500\,000}{6\,312\,000}\ \mathrm{mg/L}$$

$$\boxed{Q_c\simeq 0{,}238\ \mathrm{mg/L}}$$

À deux décimales, cela donne **0,24 mg/L**. Cette valeur dépasse 0,2 mg/L, ce qui vérifie **l’exigence 1.5.2 dans le calcul demandé**. Ce rapport moyen entre masse consommée et volume traité ne fournit pas une mesure instantanée de la teneur résiduelle dans le bassin.

## Partie spécifique — Architecture et construction (8 points)

Les données changent avec l’ouvrage étudié. Pour l’acoustique, partir du plan de la salle polyvalente et des fiches DTS1 à DTS3. Pour les fondations, utiliser les dimensions du modèle de bassin du DTS4 et les charges du DRS4.

## Partie A — Le confort acoustique de la salle polyvalente est-il conforme au cahier des charges ?

**Rappel de cours.** Le temps de réverbération caractérise la persistance du son dans la salle après l’arrêt de la source. Une surface absorbante réduit les réflexions. L’indice d’affaiblissement caractérise la capacité d’une paroi à limiter le passage du bruit d’un local à l’autre. Le premier résultat s’exprime en secondes, le second en décibels.

### QA.1
> [!INDICATION]
> Repérer le dessin simplifié du DTS1 sous le plan de la salle. Convertir toutes les cotes en mètres et distinguer l’aire au sol de l’aire de la baie.

> [!INDICATION]
> Dans le DRS1, calculer la contribution de chaque matériau en utilisant la colonne 500 Hz du DTS2 pour le verre. Identifier ensuite la somme qui intervient au dénominateur de la formule de Sabine.

#### Solution

**Géométrie.** Les cotes horizontales de 2 065 et 1 198 cm donnent une longueur de 20,65 m et une largeur de 11,98 m. La hauteur sous plafond de 320 cm donne 3,20 m. En notant $S$ l’aire au sol,

$$S=L\,l$$

$$S=247{,}387\ \mathrm{m^2}$$

$$V_1=S h_1$$

$$V_1=247{,}387\times3{,}20\ \mathrm{m^3}$$

$$\boxed{V_1\simeq 791{,}6\ \mathrm{m^3}}$$

Le sol et le plafond ont chacun une surface de 247,4 m² à un chiffre après la virgule. La vitre mesure 12 m sur 2,50 m et couvre donc 30 m². Le reste des quatre murs est en plâtre peint. On retrouve la valeur du DRS1 en retirant la baie de l’aire totale des murs.

$$A_{\text{plâtre}}=2(L+l)h_1-A_{\mathrm{verre}}$$

$$A_{\text{plâtre}}\simeq 178{,}8\ \mathrm{m^2}$$

**Absorption.** À 500 Hz, le verre ordinaire a un coefficient de 0,18. Sa contribution est $0{,}18\times30$, soit 5,4 m² d’absorption équivalente. On conserve les coefficients déjà inscrits sur le DRS1 pour les autres surfaces.

| Surface du DRS1 | $\alpha_i$ à 500 Hz | $A_i$ (m²) | $\alpha_i A_i$ (m²) |
|---|---:|---:|---:|
| Verre | 0,18 | 30,0 | 5,4 |
| Plâtre peint | 0,02 | 178,8 | 3,6 |
| Plancher bois | 0,07 | 247,4 | 17,3 |
| Plafond béton | 0,02 | 247,4 | 4,9 |
| **Total** | | | **31,2** |

**Réverbération.** On additionne les aires pondérées et on applique la formule de Sabine, avec le volume en m³ et l’aire équivalente en m².

$$A_{\mathrm{eq},1}=\sum_i\alpha_i A_i$$

$$T_{r,1}=0{,}161\,\frac{V_1}{A_{\mathrm{eq},1}}$$

$$T_{r,1}\simeq 0{,}161\,\frac{791{,}6}{31{,}2}\ \mathrm s$$

$$\boxed{T_{r,1}\simeq 4{,}08\ \mathrm s}$$

La salle nue dépasse largement l’objectif de 1 s. Ses grandes surfaces peu absorbantes réfléchissent une part importante du son.

> [!PIEGE]
> Les coefficients d’absorption sont sans unité. Les additionner directement donnerait la même importance à une petite fenêtre et à un plafond de près de 250 m². Il faut d’abord multiplier chacun par la surface correspondante.

### QA.2
> [!INDICATION]
> Séparer les effets des travaux sur le volume de la pièce et sur les matériaux visibles depuis l’intérieur. Quelle surface reste identique au sol ?

> [!INDICATION]
> Repérer les surfaces qui se substituent au verre et au béton. Lire dans le DTS3 la longueur de tissu à compter pour le rideau plissé. Utiliser les aires de plâtre et de pin déjà renseignées dans le DRS2.

#### Solution

**Nouveau volume.** Le faux plafond abaisse la hauteur de 3,20 à 2,80 m. Comme l’épaisseur des panneaux de pin est négligée, on conserve l’aire au sol calculée en QA.1.

$$V_2=S h_2$$

$$V_2=247{,}387\times2{,}80\ \mathrm{m^3}$$

$$\boxed{V_2\simeq 692{,}7\ \mathrm{m^3}}$$

**Nouvelles surfaces.** Le rideau de velours tiré masque les 30 m² de vitrage. Le DTS3 précise que les plis demandent environ deux fois la longueur de la baie. Le rideau a donc environ 24 m de longueur développée sur 2,50 m de hauteur, soit 60 m². On lui associe le coefficient de 0,50 lu à 500 Hz. Le faux plafond remplace le plafond en béton et les panneaux de pin couvrent 85,7 m² des murs.

| Surface du DRS2 | $\alpha_i$ à 500 Hz | $A_i$ (m²) | $\alpha_i A_i$ (m²) |
|---|---:|---:|---:|
| Rideaux devant la baie | 0,50 | 60,0 | 30,0 |
| Plâtre peint | 0,02 | 67,1 | 1,3 |
| Panneaux en pin maritime | 0,60 | 85,7 | 51,4 |
| Plancher bois | 0,07 | 247,4 | 17,3 |
| Faux plafond acoustique | 0,30 | 247,4 | 74,2 |
| **Total calculé avant arrondi des contributions** | | | **174,3** |

Le plafond apporte désormais 74,2 m² d’absorption équivalente, contre 4,9 m² initialement. Les panneaux en apportent 51,4 m². Ces deux aménagements expliquent l’essentiel du gain.

**Temps final.** Avec l’aire d’absorption équivalente obtenue en additionnant les produits avant leur arrondi,

$$T_{r,2}=0{,}161\,\frac{V_2}{A_{\mathrm{eq},2}}$$

$$T_{r,2}\simeq 0{,}161\,\frac{692{,}7}{174{,}3}\ \mathrm s$$

$$\boxed{T_{r,2}\simeq 0{,}64\ \mathrm s}$$

**La durée maximale de 1 s imposée par le DTS3 est respectée à 500 Hz**, avec une marge d’environ 0,36 s.

> [!METHODE]
> Le DRS2 corrigé utilise la surface projetée de 30 m². Elle donne 15 m² d’absorption pour le rideau, environ 159,3 m² au total avant arrondi des contributions et 0,70 s de réverbération. Pour vérifier le sens de variation, observer que les travaux diminuent le numérateur de la formule de Sabine et augmentent son dénominateur.

### QA.3
> [!INDICATION]
> Isoler un carré de mur de 1 m de côté. Dans quelle unité faut-il convertir l’épaisseur pour utiliser la masse volumique du béton ?

#### Solution

L’épaisseur de 32 cm correspond à 0,32 m. La tranche de béton étudiée est un parallélépipède d’aire de base 1 m².

$$V_{\text{béton}}=Se$$

$$V_{\text{béton}}=0{,}32\ \mathrm{m^3}$$

La masse volumique donne la masse d’un mètre cube. Il faut donc la multiplier par le volume de cette tranche.

$$m=\rho V_{\text{béton}}$$

$$m=2\,500\times0{,}32\ \mathrm{kg}$$

$$\boxed{m=800\ \mathrm{kg}}$$

Rapportée à la surface de 1 m², cette masse donne une **masse surfacique de 800 kg/m²**. C’est cette dernière grandeur qui intervient dans la loi de masse.

### QA.4
> [!INDICATION]
> Partir de la masse surfacique de référence du DTS2. Compter les doublements successifs pour rejoindre celle de la paroi.

> [!INDICATION]
> Le DTS3 cite deux grandeurs en décibels. Relever la ligne qui porte le même symbole que l’indice obtenu par la loi de masse.

#### Solution

La référence est 45 dB pour 100 kg/m². À chaque doublement de masse surfacique, la loi approchée du DTS2 ajoute 6 dB.

| Masse surfacique (kg/m²) | Nombre de doublements | Affaiblissement estimé (dB) |
|---:|---:|---:|
| 100 | 0 | 45 |
| 200 | 1 | 51 |
| 400 | 2 | 57 |
| 800 | 3 | 63 |

Pour $n$ doublements, l’indice augmente de $6n$ décibels. On trouve donc

$$R_w=45\ \mathrm{dB}+3\times6\ \mathrm{dB}$$

$$\boxed{R_w=63\ \mathrm{dB}}$$

Le DTS3 exige au moins 60 dB pour les cloisons séparatives. **La paroi satisfait au critère d’affaiblissement avec 3 dB de marge.**

> [!PIEGE]
> Le minimum de 55 dB concerne l’isolement $D_{nT}$ entre locaux. Le son peut aussi se transmettre par les planchers, les jonctions ou les parois latérales. Le seul indice $R_w$ de la paroi ne suffit donc pas à établir la valeur de $D_{nT}$.

## Partie B — Comment valider le bon dimensionnement des semelles de fondation ?

Le poids de l’eau, du bassin et de la dalle est transmis aux voiles enterrés. Chaque voile s’appuie sur une semelle qui répartit son effort sur le sol.

**Rappel de cours.** Une charge permanente $G$ subsiste dans la situation étudiée. Une charge d’exploitation $Q$ dépend de l’usage du bâtiment. Les données $G_k$ et $Q_k$ du DRS4 sont des charges par unité de surface. On les multiplie par l’aire reprise par un voile avant d’appliquer les coefficients de la combinaison aux états limites ultimes (ELU).

### QB.1
> [!INDICATION]
> Lire les dimensions de la coupe du bassin extérieur du DTS4. Dans le modèle de calcul, prendre la même emprise horizontale pour l’eau, le fond en acier et la dalle.

> [!INDICATION]
> Distinguer la profondeur d’eau des épaisseurs d’acier et de béton. Une fois les volumes en mètres cubes, utiliser la colonne des masses volumiques.

#### Solution

L’aire de base est commune à l’eau, au fond du bassin et à la dalle.

$$S=L\,l$$

$$S=50\times12{,}5\ \mathrm{m^2}$$

On obtient **625 m²**. Pour une couche de hauteur ou d’épaisseur $e_i$, on calcule d’abord son volume, puis sa masse.

$$V_i=S e_i$$

$$m_i=\rho_i V_i$$

- **Eau.** La profondeur moyenne est de 1,80 m. Le produit $625\times1{,}80$ donne 1 125 m³. Chaque mètre cube a une masse de 1 000 kg.
- **Acier.** Le DRS3 corrigé retient la tôle du fond horizontal. Son épaisseur de 1 cm correspond à 0,010 m. Le volume est donc de 6,25 m³.
- **Béton armé.** La dalle a une épaisseur de 0,35 m. On obtient 218,75 m³ de béton.

| Élément du DRS3 | $\rho$ (kg/m³) | Hauteur ou épaisseur (m) | $V$ (m³) | $m$ (kg) |
|---|---:|---:|---:|---:|
| Eau | 1 000 | 1,80 | 1 125 | 1 125 000 |
| Fond en acier inoxydable | 7 800 | 0,010 | 6,25 | 48 750 |
| Dalle en béton armé | 2 500 | 0,35 | 218,75 | 546 875 |
| **Total** | | | | **1 720 625** |

La masse totale est la somme des trois masses. Le poids propre du voile sera ajouté lors du calcul de la charge sur la semelle.

> [!PIEGE]
> Le DT9 décrit plusieurs bassins pour l’étude de l’eau. La partie B repose sur la géométrie simplifiée du DTS4, qui précise les dimensions utilisées pour le calcul de structure.

### QB.2
> [!INDICATION]
> Passer de la masse totale à une force grâce à l’intensité de la pesanteur donnée. Identifier ensuite la surface sur laquelle cette force se répartit à ce stade de l’étude.

#### Solution

L’énoncé impose $g=10\ \mathrm{m/s^2}$. Le poids de l’ensemble étudié en QB.1 constitue la charge permanente du bassin plein.

$$G=m_{\mathrm{tot}}g$$

$$G=1\,720\,625\times10\ \mathrm N$$

Il vaut 17 206 250 N. Un kilonewton représente 1 000 N, d’où

$$\boxed{G=17\,206{,}25\ \mathrm{kN}}$$

Cette charge est répartie uniformément sur les 625 m² de la dalle. La charge permanente par mètre carré vaut donc

$$G_k=\frac{G}{S}$$

$$G_k=\frac{17\,206{,}25}{625}\ \mathrm{kN/m^2}$$

$$\boxed{G_k=27{,}53\ \mathrm{kN/m^2}}$$

Le tableau DRS4 utilise cette valeur arrondie au dixième, soit 27,5 kN/m².

### QB.3
> [!INDICATION]
> Considérer uniquement la surface de référence indiquée pour l’affluence maximale. Calculer le poids des usagers qui l’occupent et le ramener à un mètre carré.

#### Solution

Pour un groupe de $n$ usagers de masse individuelle moyenne $m$ sur une aire $S_0$, on a

$$Q_k=\frac{nmg}{S_0}$$

Avec les trois personnes de 70 kg pour 2 m² retenues dans le sujet, la masse du groupe atteint 210 kg et son poids 2 100 N. La charge surfacique vaut alors

$$Q_k=\frac{3\times70\times10}{2}\ \mathrm{N/m^2}$$

On obtient 1 050 N/m², soit la valeur à inscrire dans la colonne des charges d’exploitation surfaciques du DRS4.

$$\boxed{Q_k=1{,}05\ \mathrm{kN/m^2}}$$

### QB.4
> [!INDICATION]
> Sur la coupe longitudinale du DTS4, choisir un voile situé entre deux travées. Marquer le milieu de l’espace libre à gauche et à droite de ce voile.

> [!INDICATION]
> La bande délimitée par ces deux milieux inclut l’épaisseur du voile. Dans la direction perpendiculaire à la coupe, chercher la longueur sur laquelle s’étend cette bande.

#### Solution

Entre deux voiles, les 4,80 m cotés sur la coupe représentent l’espace libre. Pour un voile intérieur, on compte la moitié de cet espace de chaque côté, ainsi que les 0,20 m du voile lui-même.

$$b=\frac{e_{\mathrm{libre}}}{2}+e_{\mathrm{voile}}+\frac{e_{\mathrm{libre}}}{2}$$

$$b=(2{,}40+0{,}20+2{,}40)\ \mathrm m$$

La largeur de la bande est donc de 5 m. Le voile traverse le bassin sur 12,50 m. La surface de dalle dont il reprend les charges est

$$S_v=bL_v$$

$$\boxed{S_v=62{,}5\ \mathrm{m^2}}$$

> [!METHODE]
> Cette surface représente un dixième des 625 m² du bassin. Pour une répartition uniforme, le poids d’eau, d’acier et de dalle porté par ce voile doit donc être proche du dixième de celui calculé en QB.2.

### QB.5
> [!INDICATION]
> Repérer les deux valeurs du DRS4 à multiplier par la surface calculée en QB.4. Quelle donnée figure déjà dans une colonne en kN ?

> [!INDICATION]
> Additionner les efforts permanents avant de pondérer. Appliquer ensuite à chaque catégorie le coefficient de la formule fournie au bas du DRS4.

#### Solution

Le bassin apporte une charge permanente surfacique de 27,5 kN/m² dans le DRS4. Le poids du voile, 115 kN, s’ajoute directement à la charge reçue de la dalle. Les usagers contribuent à la seule charge d’exploitation.

$$G_{\mathrm{bassin}}=G_k S_v$$

$$G_{\mathrm{bassin}}=27{,}5\times62{,}5\ \mathrm{kN}$$

$$Q=Q_k S_v$$

$$Q=1{,}05\times62{,}5\ \mathrm{kN}$$

Le tableau donne les efforts arrondis au dixième de kilonewton.

| Élément du DRS4 | $G_k$ (kN/m²) | $G$ (kN) | $Q_k$ (kN/m²) | $Q$ (kN) |
|---|---:|---:|---:|---:|
| Usagers | — | — | 1,05 | 65,6 |
| Eau, acier et dalle | 27,5 | 1 718,8 | — | — |
| Voile | — | 115 | — | — |

Pour le calcul, conservons les valeurs avant arrondi. Le bassin apporte 1 718,75 kN. En ajoutant 115 kN, on obtient **1 833,75 kN de charges permanentes**. Les usagers apportent **65,625 kN de charge d’exploitation**.

$$P_{\mathrm{ELU}}=1{,}35G+1{,}50Q$$

$$P_{\mathrm{ELU}}=(1{,}35\times1\,833{,}75+1{,}50\times65{,}625)\ \mathrm{kN}$$

$$\boxed{P_{\mathrm{ELU}}=2\,574\ \mathrm{kN}}$$

> [!PIEGE]
> Les 115 kN correspondent déjà au poids du voile entier. Les multiplier par la surface de dalle donnerait des kN·m², unité incompatible avec une force.

### QB.6
> [!INDICATION]
> Relever la valeur de charge fixée juste avant la question. Choisir des unités de force et de longueur communes à l’effort, à la résistance du sol et aux dimensions de la semelle.

> [!INDICATION]
> Écrire la pression comme le quotient d’une force par une aire. En déduire l’aire à la limite admissible, puis utiliser la longueur connue du rectangle d’appui.

#### Solution

Pour les deux dernières questions, l’énoncé impose **2 580 kN**. Le choix du centimètre permet de conserver directement l’unité de surface de la résistance du sol.

| Grandeur | Donnée | Valeur utilisée |
|---|---:|---:|
| Charge à l’ELU | 2 580 kN | 2 580 000 N |
| Pression admissible | 3 daN/cm² | 30 N/cm² |
| Longueur de semelle | 12,50 m | 1 250 cm |

Pour une charge centrée répartie uniformément sur l’aire d’appui $S_{\mathrm{sem}}$, la pression moyenne vaut

$$\sigma=\frac{P_{\mathrm{ELU}}}{S_{\mathrm{sem}}}$$

La pression diminue quand l’aire augmente. La limite admissible est atteinte pour l’aire minimale

$$S_{\min}=\frac{P_{\mathrm{ELU}}}{\sigma_{\max}}$$

$$S_{\min}=\frac{2\,580\,000}{30}\ \mathrm{cm^2}$$

Il faut donc au moins 86 000 cm² de contact avec le sol. La semelle rectangulaire a la même longueur que le voile. On divise cette aire par 1 250 cm pour obtenir sa largeur limite.

$$l_{\min}=\frac{S_{\min}}{L_v}$$

$$\boxed{l_{\min}=68{,}8\ \mathrm{cm}}$$

> [!METHODE]
> Les 62,5 m² calculés en QB.4 représentent la portion de dalle dont le voile reçoit la charge. L’aire cherchée ici est celle du contact entre la semelle et le sol. Elle sert à répartir cette charge.

### QB.7
> [!INDICATION]
> Comparer la largeur prévue à la largeur limite. Vérifier le sens de la comparaison en recalculant la pression sous la semelle proposée.

#### Solution

Le bureau d’études propose une largeur de 70 cm. Elle dépasse de 1,2 cm la largeur limite de 68,8 cm. L’aire de contact vaut $1\,250\times70$ cm², soit 87 500 cm². Pour la même charge de calcul,

$$\sigma_{70}=\frac{P_{\mathrm{ELU}}}{L_v l_{\mathrm{sem}}}$$

$$\sigma_{70}=\frac{2\,580\,000}{87\,500}\ \mathrm{N/cm^2}$$

$$\boxed{\sigma_{70}\simeq 29{,}49\ \mathrm{N/cm^2}}$$

La pression est inférieure aux 30 N/cm² admissibles. **La largeur de 70 cm proposée est donc validée pour la portance du sol dans le modèle du sujet.**

## Bilan

Pour refaire l’épreuve, trois vérifications permettent de retrouver les principaux résultats.

- **Identifier le total de référence.** En Q2.3, les 33 % concernent toutes les pertes. En Q2.6, le besoin avant apport solaire sert de dénominateur. Une mauvaise base de calcul peut fausser la conclusion même si les unités sont correctes.
- **Suivre les unités d’une étape à l’autre.** La crue apporte 302,58 m³, la vidange demande environ 21 h. Les 80 000 m³/h de la CTA conduisent à 5,53 m/s dans une gaine. Chaque passage d’un débit à une durée ou à une vitesse fait intervenir une grandeur différente.
- **Comparer chaque grandeur à son propre seuil.** La salle traitée satisfait au critère de réverbération avec 0,64 s en comptant la surface développée du rideau. Les 63 dB concernent la paroi. Pour la semelle, les deux comparaisons équivalentes portent sur la largeur minimale ou la pression maximale.

Pour s’entraîner sans les tableaux, reprendre QA.1 et QA.2 en justifiant pourquoi chaque surface intervient une seule fois, puis QB.4 à QB.7 en suivant les efforts de la dalle jusqu’au sol. Ces deux enchaînements mobilisent la lecture de plan, les changements d’unités et la vérification d’une exigence.
