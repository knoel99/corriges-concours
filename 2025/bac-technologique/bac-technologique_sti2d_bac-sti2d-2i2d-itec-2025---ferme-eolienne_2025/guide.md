# Bac technologique STI2D — bac STI2D 2I2D ITEC 2025 - Ferme éolienne 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f74506335b541e815611c55ecd68af075390e76c#diff-c21337048a6a08ab79716f8de3dfcee5a162d2660dfe47f7d8c50c89d8b22d82) |

## Présentation du sujet

L’épreuve du 18 juin 2025 étudie l’implantation et le fonctionnement de cinq éoliennes N117 de 2,4 MW. Elle dure quatre heures. La calculatrice en mode examen ou sans mémoire est autorisée. Le sujet comporte deux parties indépendantes, à rendre sur des copies séparées avec tous les documents réponses.

- **Partie commune, 12 points et 2 h 30 à titre indicatif.** Les questions 1.1 à 3.3 portent sur le choix du site, la production annuelle et le financement. Les questions 4.1 à 6.4 suivent la conversion de l’énergie, vérifient la résistance du mât et étudient la transmission des mesures.
- **Partie spécifique ITEC, 8 points et 1 h 30 à titre indicatif.** La partie A relie la rotation du rotor à la vitesse en bout de pale. La partie B étudie le mécanisme de calage et son vérin. La partie C compare les efforts axiaux dans la liaison moyeu/pale pour les positions haute et basse.

Les changements d’unité et les tracés demandent du soin. Les tableaux du DT1, le facteur de charge en Q2.1 et la conversion binaire en Q6.3 offrent des points d’entrée rapides. Garder quelques minutes pour reporter les résultats sur les documents réponses. En cas de blocage, s’aider de l’indication et reprendre le calcul ou le tracé avant d’ouvrir la solution.

## Partie commune

## Partie 1 — Comment choisir le lieu d’implantation des éoliennes ?

Le plan permet de vérifier une exigence minimale. La grille de pondération compare ensuite les impacts sur le milieu naturel, les activités humaines et le paysage. Sur une carte, une distance se reporte en utilisant le rapport entre la longueur du repère d’échelle et la distance qu’il représente.

### Q1.1

> [!INDICATION]
> Quel tracé réunit tous les points situés à la distance minimale d’une éolienne ?

> [!INDICATION]
> Réglez le compas à partir de la barre d’échelle, puis utilisez les symboles de la légende pour vérifier la présence d’habitations.

#### Solution

Sur chacun des plans du DR1, tracer un cercle centré sur chaque éolienne, de rayon **2,5 fois le segment d’échelle de 200 m**. Il faut six cercles pour le projet 1 et cinq pour le projet 2. Le cercle d’E5 du projet 2 dépasse le bord nord du plan. Aucune habitation représentée ne se trouve à l’intérieur des disques. **Les deux implantations respectent donc la distance de 500 m pour les habitations du DR1.**

> [!METHODE]
> Utilisez l’échelle de la carte que vous avez sous les yeux. Le rapport de deux longueurs sur le document reste valable si le plan a été agrandi. Vérifiez toute la surface visible de chaque disque, y compris à proximité du bord du plan.

### Q1.2

> [!INDICATION]
> Dans le DT1, relevez ce qui augmente le risque ou la gêne et ce qui les réduit. Traitez séparément les sept critères de chaque projet.

#### Solution

Pondérations à reporter dans le DR2 d’après les effets décrits au DT1.

| Projet 1 | C1.1 | C1.2 | C1.3 | C1.4 | C1.5 | C1.6 | C1.7 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pondération | −1 | +1 | −1 | −1 | +1 | −1 | −1 | **−3** |

Les critères favorables sont l’absence d’implantation en zone à enjeu écologique et la compatibilité avec les pratiques agricoles. Les cinq autres décrivent des impacts défavorables.

| Projet 2 | C2.1 | C2.2 | C2.3 | C2.4 | C2.5 | C2.6 | C2.7 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pondération | +1 | +1 | +1 | +1 | +1 | +1 | +1 | **+7** |

Les sept critères sont favorables. Le projet réduit notamment l’emprise au sol, l’effet barrière et l’impact visuel. Il éloigne les machines de la Mâtre et des zones humides.

Pour le projet 1, les risques de collision (C1.1), l’emprise supplémentaire (C1.3), la proximité de la zone humide (C1.4), l’impact visuel (C1.6) et la proximité de la vallée (C1.7) expliquent les cinq notes négatives. Dans les deux projets, le réemploi des chemins existants favorise la compatibilité avec les usages agricoles.

### Q1.3

> [!INDICATION]
> Commencez par vérifier que chaque projet satisfait l’exigence de distance. Appuyez ensuite votre choix sur le score et sur un effet concret.

#### Solution

**Le projet 2 est le plus pertinent.** D’après le DR1, les deux projets satisfont la contrainte de distance. Le projet 2 obtient le meilleur bilan d’impact, avec un score de +7 contre −3. Sa largeur est ramenée de 1 600 à 1 100 m, ce qui réduit l’effet barrière pour les oiseaux. Il occupe moins de sol et limite l’impact visuel depuis les habitations du sud-est.

Le DT1 indique que la nouvelle E5 est située à plus de 600 m du ruisseau de la Mâtre. Son décalage au nord intervient à la fois dans le bilan écologique et dans le bilan paysager.

## Partie 2 — L’augmentation de cette production « verte » permet-elle d’assurer l’équivalent des besoins en énergie électrique des communes environnantes ?

À puissance constante, l’énergie vaut $P\,\Delta t$. Le facteur de charge ramène l’énergie théorique à la production effective sur la même durée. Une puissance exprimée en MW et une durée en heures donnent une énergie en MWh.

### Q2.1

> [!INDICATION]
> Quelle énergie les cinq éoliennes produiraient-elles si elles fonctionnaient en permanence à leur puissance nominale ?

> [!INDICATION]
> Sélectionnez le facteur de charge de la filière étudiée et appliquez-le à l’énergie théorique.

#### Solution

Le DT2 donne un facteur de charge éolien de 22 %. L’année retenue compte 8 760 h.

$$E_{\mathrm{an}}=f_c\,nP_{\mathrm n}\,\Delta t$$

$$E_{\mathrm{an}}=0{,}22\times 5\times 2{,}4\times 8\,760\ \mathrm{MWh}$$

$$\boxed{E_{\mathrm{an}}=23\,126{,}4\ \mathrm{MWh}}$$

L’énergie de référence à pleine puissance est donnée par $E_{\mathrm{nom}}=5P_{\mathrm n}\Delta t$. Elle vaut 105 120 MWh. Le facteur de charge de 22 % revient à compter 1 927,2 heures équivalentes à pleine puissance sur l’année.

> [!PIEGE]
> Le facteur de charge porte sur un rapport d’énergies. Plusieurs combinaisons de durées et de puissances variables peuvent donner le même facteur.

### Q2.2

> [!INDICATION]
> Mettez l’énergie du parc et la consommation annuelle d’un foyer dans la même unité. Quelle opération donne le nombre d’équivalents-foyers ?

#### Solution

Un foyer consomme en moyenne 3,2 MWh par an hors eau chaude sanitaire et chauffage.

$$n_{\mathrm{foyers}}=\frac{E_{\mathrm{an}}}{E_{\mathrm{foyer}}}$$

$$\frac{23\,126{,}4}{3{,}2}=7\,227$$

**La production annuelle correspond à la consommation de 7 227 foyers.**

On peut aussi convertir la production annuelle du parc en 23 126 400 kWh et diviser par 3 200 kWh par foyer. Les deux démarches conduisent au même résultat.

### Q2.3

> [!INDICATION]
> Faites apparaître un besoin annuel total, puis comparez-le à la production calculée. Précisez les usages couverts et le lien avec les enjeux climatiques.

#### Solution

Les 7 000 foyers représentent un besoin annuel de $7\,000\times 3{,}2\ \mathrm{MWh}$, soit 22 400 MWh. La ferme produit **l’équivalent de la consommation annuelle des foyers des communes environnantes**, pour les usages considérés. L’électricité produite utilise une source renouvelable et peut se substituer à une partie de la production d’origine fossile. La comparaison porte sur des énergies cumulées sur l’année. L’injection sur le réseau et les besoins des foyers varient au cours du temps.

La marge calculée vaut environ 726 MWh sur l’année. Elle peut coexister avec des heures où le besoin local excède la production, par exemple pendant une période sans vent.

## Partie 3 — Ce projet est-il économiquement viable ?

Le modèle comptable du sujet suppose des recettes et des charges d’exploitation annuelles constantes. Un montant initial donne l’ordonnée à l’origine d’un cumul. Un montant annuel constant donne sa pente. Le point d’intersection des deux cumuls indique la date à laquelle les recettes couvrent les dépenses.

### Q3.1

> [!INDICATION]
> Repérez dans le DT3 ce qui est facturé par kW installé et ce qui est payé par MWh produit.

> [!INDICATION]
> Identifiez la base du pourcentage de maintenance. Utilisez la production annoncée dans la partie 3.

#### Solution

Soit $I$ l’investissement, $M$ la maintenance annuelle et $R_{\mathrm{an}}$ la recette annuelle. La puissance installée vaut 12 000 kW et la production retenue dans cette partie vaut 25 000 MWh par an.

$$I=c_{\mathrm{inst}}P_{\mathrm{inst}}$$

$$M=0{,}03I$$

$$R_{\mathrm{an}}=c_{\mathrm{achat}}E_{\mathrm{an}}$$

Application avec 1 500 € par kW installé et 100 € par MWh acheté.

| Investissement initial | Exploitation, entretien et maintenance par an | Recettes par an |
|---:|---:|---:|
| **18 000 k€** | **540 k€** | **2 500 k€** |

L’investissement est obtenu en multipliant 12 000 kW par 1 500 € par kW. Le prix d’achat s’applique aux 25 000 MWh produits, à raison de 100 € par MWh. Dans chaque cas, on divise la somme en euros par 1 000 pour inscrire des k€ dans le tableau.

### Q3.2

> [!INDICATION]
> Au début du projet, quelle somme a déjà été engagée et quelles recettes ont été encaissées ?

> [!INDICATION]
> Choisissez une abscisse assez éloignée de zéro pour placer le deuxième point de chaque droite avec précision.

#### Solution

Pour $t$ en années, les recettes et dépenses cumulées sont exprimées en k€.

$$R(t)=2\,500t$$

$$D(t)=18\,000+540t$$

Sur le DR4, tracer les droites à partir des points suivants.

| Grandeur | Légende de tracé | Ordonnée en k€ à 0 an | Ordonnée en k€ à 15 ans |
|---|---|---:|---:|
| Recettes | Trait plein | 0 | 37 500 |
| Dépenses | Trait interrompu (tirets) | 18 000 | 26 100 |

> [!METHODE]
> Pour contrôler le tracé, calculez les deux ordonnées à une année intermédiaire. Au bout de dix ans, les recettes s’élèvent à 25 000 k€ et les dépenses à 23 400 k€. Reportez les unités sur l’axe des ordonnées.

### Q3.3

> [!INDICATION]
> Quel point du graphique traduit l’égalité des deux cumuls ?

> [!INDICATION]
> Calculez le délai en divisant la dépense initiale par ce qu’une année rapporte après paiement de la maintenance.

#### Solution

Le seuil de rentabilité correspond à l’intersection des droites.

$$R(t_{\mathrm s})=D(t_{\mathrm s})$$

$$t_{\mathrm s}=\frac{I}{R_{\mathrm{an}}-M}$$

$$\frac{18\,000}{2\,500-540}\approx9{,}18$$

**L’investissement est récupéré après environ 9,18 ans, pendant la dixième année.** Le délai est inférieur à la durée de vie de 25 ans du DT3. Le projet est donc financièrement viable selon les hypothèses de l’étude.

La recette nette annuelle $R_{\mathrm{an}}-M$ vaut 1 960 k€. À la fin de l’année 9, les dépenses dépassent encore les recettes de 360 k€. À la fin de l’année 10, les recettes les dépassent de 1 600 k€. Ces deux points encadrent la date calculée et aident à vérifier la lecture du graphique.

## Partie 4 — Les éoliennes choisies conviennent-elles au regard des objectifs de la production visée ?

Une chaîne de puissance transporte ou transforme l’énergie. Sur un bloc, le rendement rapporte la puissance utile en sortie à la puissance reçue. Le diagramme distingue aussi les liaisons d’information, qui permettent la commande et le retour de mesures.

### Q4.1

> [!INDICATION]
> Sur chaque liaison repérée, identifiez le support physique du transfert, puis repérez le bloc où interviennent la conversion du mouvement en électricité et sa sortie.

#### Solution

Dans les trois étiquettes à contour plein du DR5, inscrire les formes suivantes dans le sens de circulation de l’énergie.

| Liaison repérée | Forme de l’énergie |
|---|---|
| Sortie du rotor vers l’arbre principal | **Mécanique** |
| Sortie du multiplicateur vers la génératrice | **Mécanique** |
| Sortie de la génératrice vers le convertisseur | **Électrique** |

L’arbre principal achemine la puissance par rotation. Le multiplicateur change le couple et la vitesse de rotation tout en transmettant une puissance mécanique. La génératrice convertit cette puissance en puissance électrique, que le convertisseur puis le transformateur adaptent au réseau.

### Q4.2

> [!INDICATION]
> Repérez où le vent entre dans le système et où l’électricité en sort. À chacun de ces points, la ressource a-t-elle déjà subi une conversion ?

#### Solution

- **A — Énergie primaire.** Le vent apporte l’énergie cinétique disponible dans la nature.
- **B — Énergie secondaire.** L’électricité résulte de la conversion de l’énergie du vent et est injectée dans le réseau. L’énergie finale correspond à celle livrée à l’utilisateur après acheminement.

> [!METHODE]
> Dans cette classification, l’énergie primaire est disponible dans la nature. L’énergie secondaire est issue d’une conversion. L’énergie finale est reçue par l’utilisateur, et l’énergie utile est le résultat effectivement recherché par son appareil, par exemple la lumière émise par une lampe.

### Q4.3

> [!INDICATION]
> Suivez les connexions qui relient le vent au réseau en passant par les blocs de conversion.

> [!INDICATION]
> Pour les informations, partez des liaisons fines et repérez leur point de convergence.

#### Solution

**En rouge**, suivre le chemin du vent (A) vers le réseau (B).

Vent → rotor à pales → arbre principal → multiplicateur (train épicycloïdal puis train classique) → génératrice (rotor puis stator) → convertisseur → transformateur → réseau électrique.

**En vert**, repasser les liaisons d’information du DR5. Les deux mesures de position angulaire, celle des pales et celle de la nacelle, vont vers l’unité de contrôle-commande. Tracer aussi les quatre échanges à double sens entre cette unité et le groupe hydraulique, le système de lubrification, le convertisseur et le transformateur.

Sur le dessin, la branche du groupe hydraulique alimente notamment le calage et celle de la lubrification dessert le multiplicateur. Pour le tracé rouge, suivre la branche qui aboutit au réseau. Pour le tracé vert, les deux ports de mesure du rotor envoient une information vers l’unité de contrôle-commande. Les autres raccordements de l’unité portent des ports de commande et de retour.

### Q4.4

> [!INDICATION]
> À partir de la vitesse moyenne donnée, effectuez deux projections successives. Que mesure l’axe vertical du DR6 ?

#### Solution

Sur le DR6, partir de l’abscisse 5,5 m·s⁻¹, monter verticalement jusqu’à la courbe, marquer le point et lire son ordonnée par projection horizontale.

$$\boxed{P_v\approx1\,000\ \mathrm{kW}}$$

> [!PIEGE]
> Le DR6 donne la puissance du vent à l’entrée. Le DRS1 donne la puissance électrique générée. Les deux courbes associent des grandeurs différentes à la vitesse du vent.

### Q4.5

> [!INDICATION]
> Associez les cinq cases grisées aux organes désignés dans le DT4, en suivant le flux d’énergie.

#### Solution

Les rendements du DT4 se reportent dans les cinq cases grisées du DR5.

| Pale | Multiplicateur | Génératrice | Convertisseur | Transformateur |
|---:|---:|---:|---:|---:|
| **80 %** | **85 %** | **90 %** | **99 %** | **95 %** |

Les indices des cases sont $p$ pour la pale, $m$ pour le multiplicateur et $g$ pour la génératrice. Les deux derniers sont $c$ pour le convertisseur et $t$ pour le transformateur. L’arbre principal relie les blocs modélisés.

### Q4.6

> [!INDICATION]
> Écrivez la puissance de sortie d’un bloc en fonction de sa puissance d’entrée. Répétez sur toute la chaîne.

> [!INDICATION]
> Utilisez la puissance de vent imposée pour cette question et multipliez la puissance finale par la durée d’un an.

#### Solution

Les rendements des blocs en série se multiplient.

$$\eta=\eta_p\eta_m\eta_g\eta_c\eta_t$$

$$\eta=0{,}80\times0{,}85\times0{,}90\times0{,}99\times0{,}95$$

$$\boxed{\eta\approx57{,}6\,\%}$$

Pour une éolienne, la puissance moyenne du vent imposée est de 1 MW. L’énergie électrique annuelle est donc

$$E_1=\eta P_v\Delta t$$

$$\boxed{E_1\approx5{,}04\times10^3\ \mathrm{MWh}}$$

À la sortie de la pale, la puissance vaut $\eta_p P_v$. À la sortie du multiplicateur, elle vaut $\eta_m\eta_p P_v$. En poursuivant jusqu’au réseau, on obtient une puissance électrique moyenne de 0,575586 MW pour 1 MW de vent dans le modèle. Ce nombre est conservé dans le produit par 8 760 h pour limiter l’effet des arrondis.

### Q4.7

> [!INDICATION]
> L’estimation porte sur le parc complet. Ramenez les deux valeurs au même périmètre et évaluez l’écart en proportion de l’estimation.

#### Solution

$$E_{\mathrm{parc}}=5E_1$$

$$E_{\mathrm{parc}}\approx25\,210\ \mathrm{MWh}$$

L’écart par rapport à 25 000 MWh est d’environ 210 MWh, soit 0,8 %. **L’estimation du bureau d’études est cohérente avec le modèle de rendement utilisé.**

L’écart relatif est la différence d’énergie divisée par l’estimation de référence.

$$\frac{\lvert25\,210{,}7-25\,000\rvert}{25\,000}\approx0{,}0084$$

Un écart inférieur à 1 % est faible au regard des valeurs arrondies et des hypothèses de vent et de rendement du sujet.

## Partie 5 — Le mât des éoliennes peut-il résister aux actions mécaniques qu’il subit tout en limitant son impact environnemental ?

Un mât encastré soumis au vent se modélise par une poutre chargée transversalement. Le coefficient de sécurité compare la contrainte maximale du calcul à la limite élastique du matériau. Plus le rapport $R_e/\sigma_{\max}$ est grand, plus la marge par rapport à l’apparition d’une déformation permanente est grande dans ce modèle.

### Q5.1

> [!INDICATION]
> Imaginez une poutre verticale bloquée à la base. Quelle déformation provoque une force horizontale appliquée au-dessus de l’encastrement ?

#### Solution

Le vent exerce des actions horizontales sur le mât vertical et sur le rotor. Ces actions transversales courbent le mât encastré à sa base. La sollicitation étudiée est la **flexion**.

Les efforts aérodynamiques agissent à distance du pied et créent un moment fléchissant. Une face du mât se trouve en traction et l’autre en compression. C’est ce couple de contraintes dans la section qui caractérise la flexion.

### Q5.2

> [!INDICATION]
> Sur le DR7, cherchez la section où les efforts aérodynamiques ont le plus grand effet de levier. Faites le lien avec la simulation.

#### Solution

Entourer **la zone 1**, au pied du mât sur le DR7. Le moment fléchissant dû aux efforts horizontaux est maximal au voisinage de l’encastrement.

> [!PIEGE]
> La flèche de la poutre peut être plus grande au sommet. Le moment fléchissant est maximal au pied. Pour localiser la contrainte maximale, il faut aussi tenir compte de la section du mât, qui varie avec la hauteur sur un mât conique.

### Q5.3

> [!INDICATION]
> Appliquez le quotient demandé en exprimant les deux contraintes dans la même unité.

#### Solution

$$s=\frac{R_e}{\sigma_{\max}}$$

$$\boxed{\frac{6{,}204\times10^8}{7{,}056\times10^7}\approx8{,}79}$$

On peut aussi calculer le rapport en MPa. Les données valent 620,4 MPa pour $R_e$ et 70,56 MPa pour $\sigma_{\max}$. L’unité se simplifie dans le quotient.

### Q5.4

> [!INDICATION]
> Comparez votre rapport à la valeur suffisante annoncée. Que représente l’écart entre les deux pour le cas de charge étudié ?

#### Solution

Le coefficient obtenu, 8,79, dépasse le minimum de 3. **Le mât résiste à la sollicitation étudiée avec une marge importante.**

La vérification équivalente consiste à comparer la contrainte simulée à la contrainte admissible $R_e/3$. Cette dernière vaut 206,8 MPa et la simulation donne 70,56 MPa. Il reste ainsi une marge pour optimiser la quantité de matière dans ce modèle.

### Q5.5

> [!INDICATION]
> Quels paramètres d’un tube d’acier peut-on faire varier pour réduire sa quantité de matière ? Appuyez-vous sur la variation du moment fléchissant avec la hauteur.

#### Solution

- Réduire l’épaisseur de la paroi dans les zones les moins sollicitées.
- Adopter un diamètre extérieur décroissant vers le sommet, en conservant une section plus large au pied, où le moment fléchissant est plus élevé.

Pour chaque géométrie modifiée, vérifier que la nouvelle contrainte maximale reste inférieure ou égale à $R_e/3$.

On peut modifier le diamètre et l’épaisseur indépendamment. Un recalcul ou une simulation, avec les mêmes efforts de vent, permet de s’assurer que l’économie de matière laisse encore le coefficient de sécurité minimal sur toute la hauteur.

### Q5.6

> [!INDICATION]
> Prenez comme référence la géométrie que l’on cherche à remplacer. À quelles économies de ressources et de dépenses conduit le gain de matière ?

#### Solution

$$g_V=\frac{V_{\mathrm{cylindrique}}-V_{\mathrm{conique}}}{V_{\mathrm{cylindrique}}}$$

$$\boxed{\frac{34{,}7-27{,}78}{34{,}7}\approx19{,}9\,\%}$$

Les piliers **environnemental** et **économique** sont directement concernés. La solution conique nécessite moins d’acier, ce qui réduit la quantité de matière première et l’énergie nécessaire à sa production. Elle réduit aussi le coût de la matière.

Le gain de volume vaut 6,92 m³ par mât. Les deux solutions étant en acier, la masse diminue dans la même proportion si l’on prend la même masse volumique. Le gain ainsi calculé porte directement sur la matière utilisée.

## Partie 6 — Comment surveiller à distance et de façon fiable le fonctionnement des éoliennes ?

Le masque de sous-réseau sépare la partie commune des adresses IPv4 et la partie qui identifie les hôtes. Sur le réseau, la donnée de vitesse est un entier binaire. Il faut donc étudier à la fois la capacité d’adressage et l’échelle de codage de la mesure.

### Q6.1

> [!INDICATION]
> Repérez quels octets sont fixés par le masque et relevez les équipements qui ont déjà une adresse sur le LAN.

#### Solution

Le masque 255.255.255.0 du DR8 définit le réseau 210.119.73.0/24. Le routeur côté LAN et le serveur utilisent déjà 210.119.73.1 et 210.119.73.5. Une attribution possible est la suivante.

| Éolienne | E1 | E2 | E3 | E4 | E5 |
|---|---|---|---|---|---|
| Adresse IPv4 | 210.119.73.6 | 210.119.73.7 | 210.119.73.8 | 210.119.73.9 | 210.119.73.10 |

Les 24 premiers bits donnent le préfixe 210.119.73. Le dernier octet est choisi dans la plage des hôtes, avec une valeur différente pour chacun, en réservant celles déjà utilisées. L’interface côté WAN relève de l’autre réseau.

### Q6.2

> [!INDICATION]
> Combien de combinaisons la partie hôte offre-t-elle ? Retirez d’abord les adresses réservées, puis comptez les adresses occupées sur le DR8.

#### Solution

Les 8 bits hôtes donnent 256 adresses. On réserve 210.119.73.0 au réseau et 210.119.73.255 à la diffusion. Sept adresses d’hôtes sont prises par les cinq éoliennes, le serveur et le routeur côté LAN. Le DR8 n’attribue pas d’adresse au commutateur.

$$n_{\mathrm{disponibles}}=2^8-2-7$$

**Il reste 247 adresses disponibles.**

> [!METHODE]
> Comptez des interfaces IP effectivement adressées sur le LAN. Le commutateur relie les équipements du dessin. Il ne prendrait une adresse dans ce calcul que si une adresse de gestion lui était attribuée.

### Q6.3

> [!INDICATION]
> Écrivez les puissances de deux de droite à gauche, en commençant par l’unité. Une fois l’entier obtenu, utilisez le facteur d’échelle donné.

#### Solution

Les bits à 1 ont pour poids $2^6$, $2^5$, $2^3$ et $2^0$.

$$N=64+32+8+1$$

$$\boxed{N=105}$$

L’octet représente dix fois la fréquence réelle.

$$\frac{105}{10}=10{,}5$$

**Les pales tournent à 10,5 tr·min⁻¹.**

En notation positionnelle, on multiplie chaque bit par son poids. Au rang 0, le poids d’un bit est une unité de code et correspond donc à 0,1 tr·min⁻¹.

### Q6.4

> [!INDICATION]
> Comptez les éoliennes à surveiller et identifiez le chemin de remontée des données d’un site.

> [!INDICATION]
> Sur la vitesse, vérifiez à la fois le plus grand code nécessaire et la variation de vitesse correspondant à un incrément.

#### Solution

Les 100 éoliennes sont réparties sur 20 réseaux locaux. Chaque site dispose de suffisamment d’adresses LAN et son routeur permet de transmettre les mesures par le WAN. La supervision peut identifier les données par site, puis par éolienne.

Un octet non signé code les entiers de 0 à 255. Avec le codage retenu, la valeur maximale représentable est 25,5 tr·min⁻¹ et le pas est 0,1 tr·min⁻¹. La vitesse maximale réelle de 13,2 tr·min⁻¹ correspond au code 132. **L’architecture permet la supervision des vingt sites et le codage couvre la plage demandée au pas requis.** La précision de la mesure dépend aussi du capteur, dont l’énoncé ne donne pas l’erreur.

Le passage de 13,1 à 13,2 tr·min⁻¹ fait passer le code de 131 à 132. Cela vérifie la résolution demandée au codage. L’architecture du DR8 permet à chaque serveur local de centraliser les mesures de son site avant leur remontée vers l’exploitant.

## Partie spécifique — Innovation technologique et éco-conception

## Partie A — La vitesse de rotation du rotor est-elle conforme aux données du bureau d’études ?

En rotation autour d’un axe fixe, chaque point hors de l’axe décrit un cercle. Sa vitesse est tangente au cercle et sa norme vaut $R\omega$. On passe de la fréquence en tr·min⁻¹ à la vitesse angulaire en rad·s⁻¹. Avec le rayon en mètres, on obtient la vitesse tangentielle en m·s⁻¹, à convertir ensuite en km·h⁻¹.

### QA.1

> [!INDICATION]
> Comment les efforts de rotation sur la pale évoluent-ils avec la vitesse ? Pensez aussi au mouvement de l’air relatif aux extrémités.

#### Solution

Sur le plan mécanique, les efforts centrifuges sur les pales et leur liaison au moyeu croissent avec le carré de la fréquence de rotation. Une vitesse excessive augmente les contraintes et les risques de dégradation de la structure. Sur le plan acoustique, l’écoulement de l’air autour des pales, notamment à leurs extrémités, génère davantage de bruit lorsque leur vitesse augmente.

À rayon constant, une hausse de 10 % de la vitesse tangentielle multiplie l’effort centrifuge par $1{,}1^2$, soit 1,21. Cette croissance explique pourquoi la vitesse de bout de pale est suivie avec attention en même temps que le bruit aérodynamique.

### QA.2

> [!INDICATION]
> Lisez dans le DTS1 la vitesse nominale du vent et placez-la sur le DRS1.

> [!INDICATION]
> À partir des tours par minute, convertissez un tour en radians et une minute en secondes.

#### Solution

Le DTS1 indique une vitesse nominale du vent de **11 m·s⁻¹**. À cette abscisse, le DRS1 atteint le palier de **2 400 kW**, puissance électrique maximale de l’éolienne.

$$\omega_{\max}=\frac{2\pi N_{\max}}{60}$$

$$\omega_{\max}=\frac{2\pi\times13{,}2}{60}\ \mathrm{rad}\cdot\mathrm{s}^{-1}$$

$$\boxed{\omega_{\max}\approx1{,}38\ \mathrm{rad}\cdot\mathrm{s}^{-1}}$$

Le coefficient $1/60$ change la base de temps. Le coefficient $2\pi$ donne l’angle parcouru en un tour. Les 13,2 tours par minute correspondent à 0,22 tour par seconde, valeur que l’on multiplie par $2\pi$.

### QA.3

> [!INDICATION]
> Regardez le rotor dans le repère de la nacelle. Quel point est immobile au centre du mouvement représenté ?

> [!INDICATION]
> Le DTS1 donne le diamètre balayé par les pales. Utilisez cette dimension pour le point M.

#### Solution

Le rotor est en **rotation par rapport à la nacelle autour d’un axe fixe passant par O**. Dans le modèle du DRS2, le point M décrit un cercle dans le plan du rotor, de centre O. Le diamètre balayé est de 116,8 m.

$$\frac{116{,}8}{2}=58{,}4$$

**Le rayon $R$ vaut 58,4 m.**

Le mouvement du rotor décrit le déplacement du solide entier. La trajectoire est l’ensemble des positions successives d’un point, ici M. Chaque point du rotor situé à une autre distance de l’axe décrit un cercle de rayon correspondant.

### QA.4

> [!INDICATION]
> Reliez la vitesse de rotation à la distance de M à l’axe.

> [!INDICATION]
> Pour le dessin, tracez la perpendiculaire au rayon OM en M et consultez le sens de rotation et l’échelle du DRS2.

#### Solution

$$V_t=R\omega_{\max}$$

$$V_t\approx80{,}7\ \mathrm m\cdot\mathrm s^{-1}$$

$$\boxed{V_t\approx291\ \mathrm{km}\cdot\mathrm h^{-1}}$$

Sur le DRS2, reporter à partir de M un vecteur **horizontal vers la droite**, tangent au cercle et orienté dans le sens horaire. À l’échelle de 1 cm pour 20 m·s⁻¹, il mesure environ **4,04 cm**.

Le passage des m·s⁻¹ aux km·h⁻¹ multiplie la valeur par 3,6. Pour le dessin, la longueur est proportionnelle à la vitesse.

$$\ell=\frac{80{,}7}{20}\ \text{cm}$$

> [!PIEGE]
> L’origine du vecteur vitesse se place au point M. Le rayon sert à construire la tangente et à calculer la norme.

### QA.5

> [!INDICATION]
> Relevez la vitesse du vent à la coupure et harmonisez les unités avant de former le rapport.

#### Solution

La vitesse de coupure du DTS1 est de 20 m·s⁻¹, soit 72 km·h⁻¹.

$$\lambda=\frac{V_t}{V_{\mathrm{vent}}}$$

$$\boxed{\frac{290}{72}\approx4{,}03}$$

Le TSR est sans unité, puisqu’il s’agit d’un rapport entre deux vitesses. Avec la conversion inverse, on peut diviser la vitesse de bout de pale exprimée en m·s⁻¹ par les 20 m·s⁻¹ du vent.

### QA.6

> [!INDICATION]
> Relevez les deux exigences formulées au début de la partie A. Quel résultat des questions précédentes correspond à chacune ?

#### Solution

La vitesse de bout de pale calculée est inférieure à 300 km·h⁻¹ et le TSR évalué avec les valeurs imposées dépasse 3. **Le rotor est conforme aux deux exigences du bureau d’études.**

La comparaison de vitesse donne une marge d’environ 9 km·h⁻¹. La classification rapide vient du rapport calculé avec la vitesse de vent de coupure et la vitesse tangentielle imposées en A.5. La coupure déclenche ensuite le calage en drapeau pour arrêter le rotor.

## Partie B — Les composants hydrauliques du dispositif de calage sont-ils correctement dimensionnés ?

Le vérin transforme un déplacement de tige en rotation de la pale. La géométrie fixe la course nécessaire. Pour l’étude hydraulique, le distributeur relie alternativement chaque chambre à la pompe ou au réservoir, et la pression agit sur une surface différente suivant le sens de déplacement.

### QB.1

> [!INDICATION]
> Associez les deux vitesses du DTS1 aux situations de vent faible et de vent fort décrites au début de la partie B.

#### Solution

| Vitesse du vent | Valeur (DTS1) | Angle de calage |
|---|---:|---:|
| Démarrage | 3 m·s⁻¹ | **0°** |
| Coupure | 20 m·s⁻¹ | **90°**, position drapeau |

Au démarrage, le calage favorise la mise en rotation. À la coupure, la position drapeau réduit le couple aérodynamique et permet l’arrêt de la rotation.

### QB.2

> [!INDICATION]
> Repérez les solides à chaque extrémité des quatre symboles, puis lisez la direction des axes dans le repère du DTS2.

> [!INDICATION]
> Cherchez quels symboles permettent une translation le long de leur axe.

#### Solution

Renseigner les quatre branches du DRS3 d’après les symboles du DTS2.

| Solides liés | Liaison | Direction de l’axe | Point |
|---|---|---|---|
| Moyeu 16 et corps de vérin 19a | Pivot | $\vec{z}_0$ | A |
| Corps de vérin 19a et tige de vérin 19b | Pivot glissant | $\vec{x}_1$ | B |
| Moyeu 16 et pale 17 | Pivot | $\vec{z}_0$ | C |
| Tige de vérin 19b et pale 17 | Pivot | $\vec{z}_0$ | D |

Les trois liaisons avec arrêts axiaux autorisent une rotation autour de $\vec{z}_0$. Le symbole cylindrique sans arrêts en B est celui d’un pivot glissant d’axe $\vec{x}_1$. Pour le mouvement plan représenté, c’est son déplacement axial qui règle la longueur du vérin.

### QB.3

> [!INDICATION]
> Suivez séparément un point solidaire de la pale et un point solidaire du corps de vérin.

> [!INDICATION]
> Conservez la distance de chaque point à son pivot. Déterminez d’abord la nouvelle direction de l’axe du vérin.

#### Solution

Sur le DRS4, tracer l’arc de centre C et de rayon $CD$. Sur la demi-droite de calage à 90°, placer **D′**, image de D par la rotation de 90° dans le sens antihoraire indiqué. Tracer le nouvel axe du vérin, **la droite $(AD')$**. Sur le segment $[AD']$, placer **B′** à la distance $AB$ de A, puisque A et B sont des points du corps de vérin. A reste fixe dans le moyeu.

Contrôlez le tracé au compas. D et D′ sont sur un même cercle autour de C. B et B′ sont sur un même cercle autour de A. Le second cercle coupe la demi-droite $[AD')$ à la position de B′, entre A et D′. La droite du vérin pivote autour de A en même temps que la tige coulisse.

### QB.4

> [!INDICATION]
> Choisissez une distance qui représente la longueur axiale entre un point du corps de vérin et un point de la tige, dans chaque position.

> [!INDICATION]
> La barre correspond à 200 mm réels. Convertissez les mesures du papier à l’aide de cette barre.

#### Solution

La course correspond à la diminution de la distance entre le point B du corps et l’extrémité D de la tige. Mesurer les deux longueurs et convertir à l’aide du segment d’échelle de 20 cm. On lit environ 1 460 mm pour $BD$ et 540 mm pour $B'D'$.

$$c_{\min}=BD-B'D'$$

$$\boxed{c_{\min}\approx920\ \mathrm{mm}}$$

On peut aussi mesurer les distances depuis A, puisque AB garde la même longueur quand le vérin pivote.

$$BD-B'D'=AD-AD'$$

Le segment entre D et D′ est une corde de la trajectoire circulaire de D. Pour obtenir la course, comparer les deux longueurs axiales du vérin.

### QB.5

> [!INDICATION]
> Repérez dans le DTS3 quel champ désigne la course. Comparez-le à la valeur de dimensionnement donnée dans la question.

#### Solution

Le dernier champ de la référence CD H2 MT4/100/70/950 donne la course de 950 mm. Elle dépasse de **30 mm** la course minimale imposée de 920 mm. **Le vérin couvre la plage de réglage de 90°.**

Le code MT4 décrit une fixation par tourillon et les deux valeurs qui suivent décrivent les diamètres. La comparaison de course porte uniquement sur le dernier champ.

### QB.6

> [!INDICATION]
> Partez de la conduite alimentée par la pompe et suivez les flèches de la case active du distributeur.

> [!INDICATION]
> Identifiez la chambre dont le volume augmente quand l’huile arrive, puis déduisez le mouvement de la tige.

#### Solution

Dans les deux positions, la conduite 1 amène l’huile de la pompe au distributeur et la conduite 4 la ramène du distributeur au réservoir.

| Position du distributeur | Conduite 2, côté plein du piston | Conduite 3, côté tige | Case à cocher |
|---|---|---|---|
| **1** | Distributeur → vérin | Vérin → distributeur | **La tige sort** |
| **2** | Vérin → distributeur | Distributeur → vérin | **La tige rentre** |

En position 1, le distributeur relie 1 à 2 et 3 à 4. Le remplissage côté plein repousse le piston vers la tige. En position 2, les raccordements croisés relient 1 à 3 et 2 à 4. La chambre côté tige se remplit et le piston se déplace vers le fond du vérin.

### QB.7

> [!INDICATION]
> Décodez les deux champs de diamètre dans la référence.

> [!INDICATION]
> Dessinez la face du piston vue depuis chacune des chambres. Sur quelle face la tige occupe-t-elle une partie de la section ?

#### Solution

La référence indique un diamètre de piston $D$ de **100 mm** et un diamètre de tige $d$ de **70 mm**. En sortie, l’huile pousse sur la section entière du piston.

$$S_1=\frac{\pi D^2}{4}$$

$$\boxed{S_1\approx7\,854\ \mathrm{mm}^2}$$

En rentrée, la section utile est celle de la couronne autour de la tige.

$$S_2=\frac{\pi(D^2-d^2)}{4}$$

$$\boxed{S_2\approx4\,006\ \mathrm{mm}^2}$$

L’aire d’un disque de diamètre $D$ est $\pi(D/2)^2$. Du côté de la tige, retrancher l’aire du disque de diamètre $d$ laisse la couronne pressurisée. Comme les diamètres sont en millimètres, les aires obtenues sont directement en mm².

### QB.8

> [!INDICATION]
> Utilisez le rappel sur les bars pour travailler en N·mm⁻². Quelle surface est sous pression à la rentrée ?

> [!INDICATION]
> À pression identique, l’ordre des deux efforts se déduit de l’ordre des surfaces utiles.

#### Solution

À 250 bars, la pression d’alimentation vaut 25 N·mm⁻². Le modèle du sujet donne, avec un retour à pression négligeable,

$$F_2=pS_2$$

$$\boxed{F_2\approx100\ \mathrm{kN}}$$

À pression égale, $S_2<S_1$ implique $F_2<F_1$. **La rentrée limite donc la capacité du vérin à fournir un effort dans les deux sens.** Si le calage peut demander jusqu’à 110 kN, les 100 kN en rentrée sont insuffisants et le calcul de $F_1$ est inutile pour ce constat. Si les 110 kN sont lus comme le plafond annoncé par le texte, la rentrée respecte ce plafond. Dans ce cas, l’énoncé ne précise pas l’effort nécessaire au calage. On ne peut donc pas affirmer que 100 kN suffisent.

Numériquement, multiplier 25 N·mm⁻² par environ 4 006 mm² donne environ 100 000 N. La surface la plus petite fixe le cas défavorable lorsque l’on cherche à garantir une capacité de poussée et de traction. Si l’on vérifie un effort maximal admissible dans les deux sens, la surface la plus grande est déterminante à pression égale.

### QB.9

> [!INDICATION]
> Faites un contrôle de course et un contrôle d’effort. Dans la phrase qui donne 110 kN, repérez si la valeur est formulée comme un maximum ou comme un effort demandé.

#### Solution

**La course convient. La validation en effort dépend du sens des 110 kN.** Pour un effort à garantir jusqu’à 110 kN, le vérin échoue en rentrée. Pour un plafond de 110 kN à respecter dans les deux sens, à pleine pression la surface pressurisée devrait rester au plus égale à

$$S_{\mathrm{lim}}=\frac{F_{\mathrm{lim}}}{p}$$

$$\frac{110\,000}{25}=4\,400$$

La surface $S_1$ vaut environ 7 854 mm², soit plus que les 4 400 mm² admissibles. En sortie, une alimentation directe à 250 bars pourrait donc excéder le plafond. **Le choix ne peut être validé en effort dans les conditions données.**

Le dimensionnement géométrique est établi indépendamment de la pression. Pour l’effort, un maximum admissible est une borne supérieure. Un effort que l’actionneur doit pouvoir fournir se compare à la capacité dans le sens concerné. Si le plafond s’applique aux deux sens, il faudrait limiter la pression côté plein pour le respecter.

## Partie C — La liaison moyeu/pale résiste-t-elle à l’effort axial ?

Dans le modèle fourni, la somme vectorielle du poids, de la force centrifuge et de l’action du moyeu est nulle. En positions basse et haute, les actions étudiées sont alignées sur l’axe de la pale. Le choix du sens positif permet alors de comparer les deux efforts axiaux.

### QC.1

> [!INDICATION]
> Convertissez la masse du DTS1 en kilogrammes. La pesanteur conserve sa direction dans le repère terrestre lorsque la pale tourne.

#### Solution

La masse d’une pale vaut 8 300 kg (DTS1).

$$P=mg$$

$$P=8\,300\times9{,}81\ \mathrm N$$

$$\boxed{P=81\,423\ \mathrm N}$$

Pour les deux positions du DRS6, tracer $\vec P_{\mathrm{pale}}$ en vert depuis G, vertical vers le bas, sur **2,04 cm** à l’échelle de 40 000 N par centimètre.

Les deux vecteurs verts ont la même longueur. Sur le DRS6, la longueur se lit en divisant la norme en newtons par 40 000 N par centimètre. L’échelle des vitesses du DRS2 est propre à la partie A.

### QC.2

> [!INDICATION]
> La force est modélisée au centre de gravité. Quelle distance sépare ce point de l’axe ?

> [!INDICATION]
> Tracez le vecteur dans le sens positif de l’axe lié à la pale, sur chacune des deux vues.

#### Solution

Pour la force centrifuge, le rayon à utiliser est le rayon $OG$ de 15,4 m.

$$F_{\mathrm{cent}}=m\,OG\,\omega_{\max}^2$$

$$\boxed{F_{\mathrm{cent}}\approx244\ \mathrm{kN}}$$

Tracer en rouge à partir de G un vecteur **de 6,11 cm**, dirigé le long de la pale vers l’extérieur. Il pointe vers le bas en position basse et vers le haut en position haute.

La force centrifuge croît comme le carré de la vitesse angulaire. Conserver $\omega_{\max}=2\pi\times13{,}2/60\ \mathrm{rad}\cdot\mathrm{s}^{-1}$ jusqu’au calcul final donne environ 244 233 N. En partie A, le rayon de 58,4 m suivait la trajectoire de M. Ici on suit celle de G.

### QC.3

> [!INDICATION]
> Projetez la relation vectorielle du sujet sur l’axe de la pale. Choisissez le sens positif vers l’extrémité de la pale.

> [!INDICATION]
> Cherchez la position pour laquelle le poids et la force centrifuge s’ajoutent en projection, puis placez l’effort de réaction au point de liaison.

#### Solution

En position haute, le poids et la force centrifuge sont de sens opposés. La norme de l’effort axial du moyeu vaut alors environ 163 kN. En **position basse**, le poids et la force centrifuge sont de même sens. Leur somme donne le cas le plus contraignant.

$$E_{\max}=P+F_{\mathrm{cent}}$$

$$\boxed{E_{\max}\approx326\ \mathrm{kN}}$$

La force du moyeu sur la pale équilibre cette somme. Sur la pale basse du DRS6, tracer en bleu depuis E un vecteur **vertical vers le haut**, de **8,14 cm** à l’échelle.

En notant $E_x$ la projection de l’action du moyeu sur l’axe orienté vers l’extérieur, les équilibres sont les suivants.

Pour la pale basse,

$$E_x+P+F_{\mathrm{cent}}=0$$

Pour la pale haute,

$$E_x-P+F_{\mathrm{cent}}=0$$

Le poids change de signe en projection parce que l’axe de la pale change de sens. En position basse, $E_x$ est négatif. Le vecteur de l’action du moyeu pointe donc vers le haut.

### QC.4

> [!INDICATION]
> Comparez à la limite l’effort de la position la plus défavorable. Formez ensuite le rapport limite sur effort calculé.

#### Solution

L’effort axial maximal de 326 kN est inférieur à la limite de 1 000 kN fixée par le bureau d’études.

$$s=\frac{F_{\mathrm{lim}}}{E_{\max}}$$

$$\boxed{s\approx3{,}07}$$

**La liaison résiste à l’effort axial dans les deux positions étudiées.**

Calculer le rapport avec les deux valeurs en kN fait disparaître l’unité.

## Bilan

- **Étude d’un parc et ordres de grandeur.** Dans une autre implantation, convertir l’échelle du plan puis appliquer la grille d’impacts. Pour comparer production et demande, mettre les énergies dans la même unité et sur la même période. Refaire Q1.1, Q2.1 et Q2.2 sans aide.
- **Bilan de puissance et bilan économique.** Réviser le produit des rendements de blocs en série et le calcul du temps de retour par recette nette annuelle. Q3.2 et Q4.6 sont deux exercices transposables, à partir d’une droite cumulée ou d’une chaîne de conversion.
- **Mécanique et hydraulique.** Revoir la direction du vecteur vitesse d’un point en rotation, les bras de levier en flexion, la construction d’une position par rotation et l’effet de la surface utile sur la force du vérin. Refaire les tracés de QA.4, QB.3 et QC.3 en indiquant origine, direction et sens.
- **Mesure et réseau.** Réviser les puissances de deux et l’adressage d’un réseau à masque 255.255.255.0. En Q6.4, tester séparément la plus grande valeur codée et le pas d’un chiffre du code.

Le site à cinq éoliennes obtient le meilleur score d’impact et le parc couvre l’équivalent des besoins annuels pris en compte. Le modèle économique donne un retour pendant la dixième année. Les vérifications de vitesse, de résistance et de course satisfont leurs seuils. Pour l’effort du vérin, relire QB.8 et QB.9 en précisant ce que représente la valeur de 110 kN.
