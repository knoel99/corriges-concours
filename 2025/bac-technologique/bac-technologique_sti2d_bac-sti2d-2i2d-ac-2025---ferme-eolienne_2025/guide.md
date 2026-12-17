# Bac technologique STI2D — bac STI2D 2I2D AC 2025 - Ferme éolienne 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6fbb86603deecb1662022f04da2a6c00952a53c6#diff-aa4aaede3892717485331fee05ee562d201ccb581d980a2ca783d93af8725f21) |

## Présentation du sujet

Le sujet d’Architecture et Construction du 18 juin 2025 étudie la faisabilité d’un parc d’éoliennes terrestres. L’épreuve dure quatre heures. La partie commune (12 points, environ 2 h 30) aborde l’implantation, l’énergie, le financement, la résistance du mât et la surveillance. La partie spécifique (8 points, environ 1 h 30) traite des fondations et de l’acoustique.

Les deux parties sont indépendantes et se rendent sur des copies séparées. Tous les documents réponses sont à rendre, même vierges. L’épreuve se fait sans document, avec une calculatrice en mode examen ou sans mémoire. Les applications directes comme le bilan d’énergie, le décodage binaire et le calcul de l’émergence peuvent être traitées rapidement. Prévoir du temps pour les reports sur les plans, le tracé des cumuls financiers et le repérage de la chaîne de puissance. Lorsqu’une question impose une nouvelle valeur, comme en Q4.6 ou en QA.5, reprendre cette donnée pour la suite.

## Partie 1 — Comment choisir le lieu d’implantation des éoliennes ?

Le choix combine la vérification d’une distance minimale sur un plan à l’échelle et une comparaison des effets recensés dans une étude d’impact.

### Q1.1

> [!INDICATION]
> Avec le compas, comment délimiter tous les points situés à la même distance d’une éolienne ?

> [!INDICATION]
> Prendre la barre du DR1 pour étalon. Calculer le nombre de longueurs de barre qui correspond à la distance réglementaire.

#### Solution

La barre représente 200 m. La longueur à reporter est donc $500/200$ fois celle de la barre, soit **2,5 longueurs de barre**. Tracer les cercles de ce rayon autour des centres E1 à E6 sur le projet 1, puis E1 à E5 sur le projet 2.

Sur le DR1, **aucune habitation repérée n’est à l’intérieur des cercles**. Sur chacun des deux plans, la distance entre une éolienne et une habitation est d’au moins 500 m.

> [!METHODE]
> Se servir du trait d’échelle affiché sur le plan utilisé. Si le document a été redimensionné, ce trait varie dans la même proportion que les distances du plan.

### Q1.2

> [!INDICATION]
> Pour chaque critère du DT1, relever l’effet concret sur le milieu naturel, les activités humaines ou le paysage. Attribuer ensuite le signe demandé.

#### Solution

Dans le projet 1, C1.2 et C1.5 sont favorables grâce à l’absence d’implantation dans les zones à enjeu écologique et à la compatibilité avec les pratiques agricoles. Les cinq autres critères sont défavorables. Dans le projet 2, chaque effet décrit est favorable.

| Projet | Critère .1 | Critère .2 | Critère .3 | Critère .4 | Critère .5 | Critère .6 | Critère .7 | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 (C1.1 à C1.7) | −1 | +1 | −1 | −1 | +1 | −1 | −1 | **−3** |
| 2 (C2.1 à C2.7) | +1 | +1 | +1 | +1 | +1 | +1 | +1 | **+7** |

Pour vérifier le premier total, compter deux effets favorables et cinq défavorables. Le second total correspond à sept effets favorables.

### Q1.3

> [!INDICATION]
> Vérifier d’abord que chaque option satisfait la contrainte de distance. Appuyer le choix sur le score et sur des effets concrets du DT1.

#### Solution

Les deux projets respectent les 500 m. **Le projet 2 est retenu**, car son score de +7 est supérieur au score de −3 du projet 1. Avec quatre éoliennes en ligne et une cinquième décalée, il réduit l’effet barrière pour les oiseaux et l’impact visuel depuis la commune au sud-est. La suppression d’une machine et le déplacement des implantations à proximité de la Mâtre diminuent aussi l’emprise au sol et la proximité des zones humides.

## Partie 2 — L’augmentation de cette production « verte » permet-elle d’assurer l’équivalent des besoins en énergie électrique des communes environnantes ?

Sur une période, une puissance en MW multipliée par une durée en heures donne une énergie en MWh. Le facteur de charge rapporte l’énergie produite à celle qui correspondrait à un fonctionnement continu à puissance nominale pendant cette période.

### Q2.1

> [!INDICATION]
> Prendre la ligne de données du DT2 et la colonne de la filière étudiée. Calculer d’abord l’énergie qu’auraient produite les cinq machines à puissance nominale toute l’année.

#### Solution

La puissance nominale totale est la somme des puissances nominales.

$$P_{\mathrm{nom,parc}}=5\times2{,}4\,\mathrm{MW}$$

Soit 12 MW. Une année de 365 jours comporte 8 760 h. On applique le facteur de charge de 22 % à l’énergie nominale.

$$E_{\mathrm{parc}}=f_C P_{\mathrm{nom,parc}}t$$

$$E_{\mathrm{parc}}=0{,}22\times12\times8\,760\,\mathrm{MWh}$$

$$\boxed{E_{\mathrm{parc}}=23\,126{,}4\,\mathrm{MWh}}$$

> [!PIEGE]
> Le facteur de charge s’applique à la puissance nominale multipliée par toute la durée de l’année. Les rendements des composants interviennent dans le calcul de la partie 4, à partir d’une puissance d’entrée différente.

### Q2.2

> [!INDICATION]
> Mettre la production annuelle et la consommation d’un foyer dans la même unité avant de faire le quotient.

#### Solution

Un mégawattheure vaut mille kilowattheures. La consommation annuelle unitaire de 3 200 kWh vaut donc 3,2 MWh.

$$N_{\mathrm{foyers}}=\frac{E_{\mathrm{parc}}}{E_{\mathrm{foyer}}}$$

$$N_{\mathrm{foyers}}=\frac{23\,126{,}4}{3{,}2}$$

La production correspond à la consommation annuelle moyenne de **7 227 foyers**, hors chauffage et eau chaude sanitaire.

### Q2.3

> [!INDICATION]
> Comparer la production annuelle au besoin annuel total des communes. Relier ensuite la nature de la ressource utilisée aux émissions de la production électrique.

#### Solution

Les 7 000 foyers voisins consomment ensemble, dans le périmètre de l’énoncé,

$$E_{\mathrm{besoin}}=7\,000\times3{,}2\,\mathrm{MWh}$$

Leur besoin annuel vaut **22 400 MWh**, en dessous des 23 126,4 MWh produits. Le parc fournit donc annuellement l’équivalent de ce besoin. **L’exploitation du vent produit de l’électricité sans combustion sur le site**. Elle peut remplacer une partie de la production fossile et réduire les émissions associées.

> [!PIEGE]
> La production dépend du vent au fil des heures. Le quotient de la Q2.2 mesure une équivalence annuelle. La capacité d’alimenter les foyers à chaque instant exigerait une étude de la production et de la demande dans le temps.

## Partie 3 — Ce projet est-il économiquement viable ?

Le seuil de rentabilité est le moment où les recettes cumulées rejoignent les dépenses cumulées. L’investissement fixe l’ordonnée à l’origine de la courbe des dépenses. Les montants annuels déterminent les pentes des deux droites.

### Q3.1

> [!INDICATION]
> Relever dans le DT3 la base de calcul de chaque montant. Ramener la puissance installée en kW pour utiliser le prix par kW.

#### Solution

Pour l’investissement, multiplier la puissance installée par le coût unitaire de 1 500 € par kW. Les 12 MW représentent 12 000 kW.

$$I=12\,000\times1\,500\,\text{euros}$$

La charge annuelle de maintenance vaut 3 % de l’investissement.

$$M=0{,}03I$$

Pour la recette annuelle, prendre la production moyenne donnée dans cette partie, 25 000 MWh, et la multiplier par le tarif de 100 € par MWh.

$$R=25\,000\times100\,\text{euros}$$

Le DR3 se complète en divisant les montants en euros par mille.

| Nature du montant | Valeur |
| --- | ---: |
| Dépense d’investissement au départ | **18 000 k€** |
| Dépense de maintenance par an | **540 k€** |
| Recettes par an | **2 500 k€** |

### Q3.2

> [!INDICATION]
> Déterminer ce que chaque courbe doit indiquer à l’année zéro.

> [!INDICATION]
> Écrire chaque total après $t$ années, puis choisir deux abscisses suffisamment éloignées pour tracer les droites.

#### Solution

L’investissement est engagé à l’origine. Les recettes et la maintenance s’accumulent ensuite à un rythme constant. Pour $t$ en années, les ordonnées suivantes sont exprimées en k€.

$$R_{\mathrm{cumul}}(t)=2\,500t$$

$$D_{\mathrm{cumul}}(t)=18\,000+540t$$

Prendre les points d’abscisses 0 et 15 pour chaque droite. Les points à 10 ans permettent de contrôler le tracé.

| Tracé à reporter sur le DR4 | À 0 an (k€) | À 10 ans (k€) | À 15 ans (k€) |
| --- | ---: | ---: | ---: |
| Recettes, trait plein | 0 | 25 000 | 37 500 |
| Dépenses, trait discontinu | 18 000 | 23 400 | 26 100 |

### Q3.3

> [!INDICATION]
> Lire l’abscisse du croisement. Pour affiner, calculer la somme disponible chaque année après la maintenance pour rembourser l’investissement.

#### Solution

La marge annuelle de 1 960 k€ compense progressivement l’investissement. Au point de croisement, les cumuls vérifient

$$2\,500t_*=18\,000+540t_*$$

$$t_*=\frac{18\,000}{2\,500-540}\,\mathrm{ans}$$

$$t_*\approx9{,}18\,\mathrm{ans}$$

À la fin de l’année 9, les recettes atteignent 22 500 k€ et les dépenses 22 860 k€. À la fin de l’année 10, les recettes s’élèvent à 25 000 k€ et les dépenses à 23 400 k€. **La rentabilité est donc atteinte au cours de la 10e année**. Dans ce calcul, la durée de vie de 25 ans laisse au parc le temps de récupérer son investissement.

## Partie 4 — Les éoliennes choisies conviennent-elles au regard des objectifs de la production visée ?

Le diagramme des blocs internes (DR5) montre les liaisons entre les organes de l’éolienne. Une chaîne de puissance peut transmettre, adapter ou convertir l’énergie. Le rendement d’un bloc est le rapport de la puissance utile en sortie à la puissance reçue en entrée.

### Q4.1

> [!INDICATION]
> Localiser l’organe qui produit le courant. Suivre ce qui est transmis aux arbres avant cet organe et aux câbles après sa sortie.

#### Solution

Le vent met le rotor en rotation. L’arbre et les engrenages transmettent une puissance mécanique jusqu’à l’entrée de la génératrice. Celle-ci convertit cette puissance en puissance électrique. Reporter sur les trois étiquettes en traits pleins du DR5 les formes ci-dessous.

| Étiquette en sortie de | Forme d’énergie |
| --- | --- |
| Rotor et moyeu, avant l’arbre principal | **Mécanique** |
| Multiplicateur, avant la génératrice | **Mécanique** |
| Génératrice, avant le convertisseur | **Électrique** |

Le convertisseur adapte l’électricité et le transformateur adapte la tension. Tous deux conservent la forme électrique.

### Q4.2

> [!INDICATION]
> Demander à quel stade se trouvent A et B par rapport à la ressource naturelle, à la conversion et à la livraison à un consommateur.

#### Solution

**Au point A, l’énergie est primaire.** L’énergie cinétique du vent est disponible dans l’environnement et arrive à l’entrée de l’éolienne.

**Au point B, l’énergie est secondaire.** La génératrice a converti l’énergie mécanique en énergie électrique. Le point B se trouve à l’injection dans le réseau. L’énergie finale correspond à l’énergie livrée à l’utilisateur en aval du réseau, et l’énergie utile à celle fournie par l’équipement pour remplir son usage.

### Q4.3

> [!INDICATION]
> Suivre la liaison qui conduit le vent jusqu’au bloc de conversion en électricité, puis jusqu’au réseau. Repérer séparément toutes les liaisons fines qui aboutissent à l’unité de contrôle-commande.

#### Solution

- **Rouge** sur le trajet de A à B. Suivre le vent, le rotor et le moyeu, l’arbre principal, le multiplicateur (train épicycloïdal puis train classique), la génératrice (rotor puis stator), le convertisseur et le transformateur jusqu’au réseau électrique.
- **Vert** sur les deux liaisons de position angulaire (pales et nacelle) entre le rotor et l’unité de contrôle-commande. Surligner aussi les liaisons de cette unité avec le groupe hydraulique, le système de lubrification, le convertisseur et le transformateur.

Les branches qui alimentent les auxiliaires appartiennent à la chaîne de puissance. La demande de tracé rouge porte sur le trajet d’énergie principal.

### Q4.4

> [!INDICATION]
> Utiliser la vitesse de vent comme abscisse. Lire l’ordonnée du point où la verticale rencontre la courbe du DR6.

#### Solution

Placer le point à 5,5 m/s sur la courbe, puis tracer une horizontale vers l’axe gradué en kW. L’intersection se lit au voisinage du repère de 1 000 kW.

$$\boxed{P_v\approx1\,000\,\mathrm{kW}}$$

La courbe représente la puissance du vent à l’entrée de l’éolienne. Pour estimer la puissance électrique de sortie, il faut appliquer le rendement global.

### Q4.5

> [!INDICATION]
> À chaque case grise du DR5, associer l’organe de même nom dans le DT4. Relever son rendement dans la légende du synoptique.

#### Solution

| Organe | Symbole | Rendement à reporter |
| --- | --- | ---: |
| Pales | $\eta_p$ | **80 %** |
| Multiplicateur de vitesse | $\eta_m$ | **85 %** |
| Génératrice asynchrone | $\eta_g$ | **90 %** |
| Convertisseur | $\eta_c$ | **99 %** |
| Transformateur | $\eta_t$ | **95 %** |

### Q4.6

> [!INDICATION]
> La puissance sortante d’un bloc est sa puissance entrante multipliée par son rendement. Répéter l’opération sur les cinq blocs de la chaîne.

> [!INDICATION]
> Utiliser la puissance moyenne du vent donnée dans la question et la durée totale d’une année pour passer de la puissance de sortie à l’énergie.

#### Solution

La sortie de chaque bloc alimente le suivant. Le rendement global est donc le produit des rendements sur le trajet principal.

$$\eta=\eta_p\eta_m\eta_g\eta_c\eta_t$$

$$\eta=0{,}80\times0{,}85\times0{,}90\times0{,}99\times0{,}95$$

$$\eta=0{,}575586$$

Avec $\overline{P_v}=1\,\mathrm{MW}$, la puissance électrique moyenne est d’environ **0,576 MW**. En utilisant le rendement avant arrondi pour l’énergie sur une année,

$$E_1=\eta\overline{P_v}t$$

$$E_1=0{,}575586\times1\times8\,760\,\mathrm{MWh}$$

$$\boxed{E_1\approx5\,042\,\mathrm{MWh}}$$

### Q4.7

> [!INDICATION]
> Calculer l’énergie des cinq éoliennes. Ramener l’écart à l’estimation du bureau d’études pour juger son importance.

#### Solution

En multipliant la production unitaire par cinq,

$$E_5=5E_1$$

$$E_5\approx25\,211\,\mathrm{MWh}$$

L’écart est d’environ 211 MWh. Rapporté aux 25 000 MWh estimés, il vaut environ 0,84 %. **L’estimation du bureau d’études est donc cohérente** avec ce modèle.

> [!METHODE]
> Ici, la puissance moyenne d’entrée est fixée par Q4.6. Pour une estimation à partir de relevés de vent, on appliquerait la courbe aux vitesses observées avant de faire la moyenne des puissances, car la courbe du DR6 est non linéaire.

## Partie 5 — Le mât des éoliennes peut-il résister aux actions mécaniques qu’il subit tout en limitant son impact environnemental ?

Dans ce modèle, le mât est assimilé à une structure verticale encastrée au pied et chargée transversalement par le vent. Le coefficient de sécurité compare la limite mécanique du matériau à la contrainte maximale obtenue sous la charge de calcul.

### Q5.1

> [!INDICATION]
> Comparer la direction des forces de vent à l’axe du mât. Imaginer la déformation que permet l’encastrement au sol.

#### Solution

Les efforts horizontaux agissent perpendiculairement à l’axe vertical. Leur bras de levier par rapport au pied produit un moment de flexion. Le mât se courbe, avec une face tendue et une face comprimée. **La sollicitation principale est la flexion.**

### Q5.2

> [!INDICATION]
> Repérer la liaison avec le sol sur la simulation. Examiner à quelle hauteur le bras de levier des charges transversales est le plus grand.

#### Solution

**Entourer la zone 1** sur la vue de gauche du DR7. Elle est au pied du mât, au voisinage de l’encastrement. Dans le chargement présenté, le moment de flexion y est maximal puisque les forces s’exerçant à des hauteurs supérieures ont le bras de levier le plus grand par rapport à cette section.

### Q5.3

> [!INDICATION]
> Former le rapport de la limite élastique à la contrainte maximale. Vérifier que les deux grandeurs sont exprimées dans la même unité.

#### Solution

Le numérateur et le dénominateur sont tous deux en $\mathrm{N\,m^{-2}}$, c’est-à-dire en pascals.

$$s=\frac{R_e}{\sigma_{\max}}$$

$$s=\frac{6{,}204\times10^8}{7{,}056\times10^7}$$

$$\boxed{s\approx8{,}79}$$

Le coefficient est sans unité.

### Q5.4

> [!INDICATION]
> Comparer le coefficient calculé à la valeur minimale qui suffit pour la sollicitation étudiée.

#### Solution

La valeur de 8,79 dépasse 3. **Le mât est correctement dimensionné au regard de la résistance au vent étudiée.** On peut vérifier le même résultat en divisant la limite élastique par le coefficient minimal. La contrainte maximale tolérée avec ce coefficient serait de 206,8 MPa, au-dessus des 70,56 MPa calculés dans le mât.

### Q5.5

> [!INDICATION]
> Chercher un levier sur la géométrie dans les zones peu chargées et un levier sur le choix de l’acier. Formuler la condition à vérifier après chaque modification.

#### Solution

1. **Moduler le diamètre ou l’épaisseur du mât le long de sa hauteur.** Conserver une section importante au pied et réduire la quantité de matière dans les zones où le moment de flexion est plus faible.
2. **Choisir une nuance d’acier moins coûteuse si elle satisfait le dimensionnement.** À géométrie et contrainte inchangées, la limite élastique doit valoir au moins trois fois la contrainte maximale, soit environ 212 MPa avec les données de l’énoncé.

Pour un changement de géométrie, recalculer la contrainte maximale et vérifier que le coefficient reste au moins égal à 3.

### Q5.6

> [!INDICATION]
> Calculer la matière économisée puis déterminer quel volume sert de référence. Relier le gain aux ressources consommées et au coût.

#### Solution

La forme conique économise un volume de 6,92 m³ d’acier. Le volume de référence est celui de la solution cylindrique.

$$G=\frac{V_{\mathrm{cylindrique}}-V_{\mathrm{conique}}}{V_{\mathrm{cylindrique}}}\times100\,\%$$

$$G=\frac{34{,}7-27{,}78}{34{,}7}\times100\,\%$$

$$\boxed{G\approx19{,}94\,\%}$$

Le **pilier environnemental** est concerné par la diminution de la consommation de matière et de l’énergie associée à son élaboration. Le **pilier économique** est concerné par la réduction de la quantité d’acier à acheter.

## Partie 6 — Comment surveiller à distance et de façon fiable le fonctionnement des éoliennes ?

Avec un masque 255.255.255.0, les trois premiers octets indiquent le réseau, et le dernier identifie l’hôte au sein de ce réseau. Un octet non signé comporte huit bits, dont les poids vont de $2^7$ à $2^0$.

### Q6.1

> [!INDICATION]
> Lire l’adresse côté LAN du routeur et celle du serveur sur le DR8. Reprendre le préfixe réseau et choisir cinq suffixes libres et distincts.

#### Solution

Le routeur est en 210.119.73.1 sur le LAN et le serveur en 210.119.73.5. Les équipements du LAN ont le même préfixe 210.119.73. Les adresses .0 et .255 représentent respectivement le réseau et la diffusion. Avec le masque 255.255.255.0, on peut proposer

| Éolienne | Adresse IP possible |
| --- | --- |
| 1 | **210.119.73.2** |
| 2 | **210.119.73.3** |
| 3 | **210.119.73.4** |
| 4 | **210.119.73.6** |
| 5 | **210.119.73.7** |

### Q6.2

> [!INDICATION]
> Compter les combinaisons du dernier octet, retirer les adresses réservées, puis relever les équipements déjà adressés d’après le DR8 et la Q6.1.

#### Solution

Les huit bits d’hôte donnent 256 combinaisons. Il y a **254 adresses attribuables** après exclusion des adresses réseau et de diffusion. Au total, sept adresses du LAN sont occupées par les éoliennes, le serveur et la passerelle.

$$N_{\mathrm{libres}}=2^8-2-(5+1+1)$$

$$\boxed{N_{\mathrm{libres}}=247}$$

> [!PIEGE]
> Pour compter les adresses prises, utiliser l’adresse du routeur côté LAN. Son interface WAN appartient au réseau extérieur. Le DR8 ne donne pas d’adresse IP au commutateur.

### Q6.3

> [!INDICATION]
> Numéroter les bits de droite à gauche en partant de zéro. Additionner les puissances de deux portées par les bits à 1, puis appliquer l’échelle de codage.

#### Solution

Dans 01101001, les bits de rangs 6, 5, 3 et 0 sont à 1.

$$N_{10}=2^6+2^5+2^3+2^0$$

$$N_{10}=105$$

Une unité du code représente un dixième de tour par minute.

$$n=\frac{N_{10}}{10}\,\mathrm{tr\,min^{-1}}$$

$$\boxed{n=10{,}5\,\mathrm{tr\,min^{-1}}}$$

### Q6.4

> [!INDICATION]
> Examiner d’abord la capacité d’un LAN pour les machines du site. Vérifier ensuite le code nécessaire pour la vitesse maximale et l’écart entre deux codes successifs.

#### Solution

Les vingt sites représentent **100 éoliennes**. Le LAN de chaque site a de la place pour les cinq machines et pour les équipements de collecte. Le routeur relie le site au réseau distant. **Le centre peut superviser l’ensemble si les sites sont raccordés et si chaque mesure est associée au site et à l’éolienne qui l’a émise.**

Sur un octet non signé, le plus grand code est 255. La plage représentable va de 0 à 25,5 tr/min. La vitesse maximale de 13,2 tr/min correspond au code 132, compris entre 0 et 255. Deux codes successifs représentent des vitesses qui diffèrent de 0,1 tr/min. **Le codage couvre la vitesse maximale avec la résolution demandée.**

## Partie A — La structure est-elle stable sous l’effet du poinçonnement ?

Il s’agit ici de vérifier la pression moyenne du sol sous une charge verticale centrée. On détermine d’abord la masse de la structure, puis on compare la pression déduite de la charge imposée à la contrainte admissible.

### QA.1

> [!INDICATION]
> Dans le DTS1, relever la masse des trois types d’éléments demandés. Utiliser le nombre de pales indiqué dans les caractéristiques du rotor.

#### Solution

Les masses données sont **8,3 t pour une pale**, **72 t pour la nacelle** et **210 t pour le mât**. Le rotor comporte trois pales identiques. La somme des masses demandées est

$$m_{\text{éol}}=3m_{\mathrm{pale}}+m_{\mathrm{nacelle}}+m_{\text{mât}}$$

$$m_{\text{éol}}=(3\times8{,}3+72+210)\,\mathrm{t}$$

$$\boxed{m_{\text{éol}}=306{,}9\,\mathrm{t}}$$

### QA.2

> [!INDICATION]
> Sur le DTS2, décomposer la fondation en un cylindre supérieur, un tronc de cône et un cylindre inférieur. Associer à chaque pièce sa hauteur propre.

> [!INDICATION]
> Pour le tronc de cône, convertir les diamètres indiqués en rayons avant de les reporter dans la formule.

#### Solution

Les hauteurs des deux cylindres sont de 1,20 m. Le tronc de cône les relie sur une hauteur de 0,80 m, entre les diamètres 4,50 m et 18,50 m. Pour un cylindre de diamètre $D$ et de hauteur $h$, on utilise

$$V_{\mathrm{cyl}}=\frac{\pi D^2h}{4}$$

Le volume du tronc de cône est

$$V_{\mathrm{tronc}}=\frac{\pi h}{3}(R_1^2+R_2^2+R_1R_2)$$

| Élément | Dimensions utiles (m) | Volume (m³) |
| --- | --- | ---: |
| $V_1$, cylindre supérieur | Diamètre 4,50 et hauteur 1,20 | **19,09** |
| $V_2$, tronc de cône | Rayons 2,25 et 9,25, hauteur 0,80 | **93,36** |
| $V_3$, cylindre inférieur | Diamètre 18,50 et hauteur 1,20 | **322,56** |

$$V_{\mathrm{fond}}=V_1+V_2+V_3$$

$$V_{\mathrm{fond}}\approx435{,}01\,\mathrm{m^3}$$

La masse volumique du béton armé est donnée en kg/m³. Le produit par le volume donne donc la masse en kilogrammes.

$$m_{\mathrm{fond}}=\rho V_{\mathrm{fond}}$$

En effectuant la multiplication avec le volume avant arrondi, on trouve **environ 1,175 million de kg**. La division par mille donne **environ 1 175 t**.

### QA.3

> [!INDICATION]
> Additionner les deux masses de la structure dans une même unité. Déduire le poids avec $g$ et convertir les newtons en kilonewtons.

#### Solution

La force verticale due à la pesanteur est dirigée vers le bas. Sa norme est

$$P_V=(m_{\text{éol}}+m_{\mathrm{fond}})g$$

La masse totale est voisine de 1,481 million de kg. Avec $g=9{,}81\,\mathrm{m\,s^{-2}}$ et les masses avant arrondi, on obtient

$$\boxed{P_V\approx14\,533\,\mathrm{kN}}$$

> [!METHODE]
> Une masse en kilogrammes multipliée par $g$ donne un poids en newtons. Avec une masse exprimée en tonnes, la même multiplication donne directement une valeur numérique en kilonewtons.

### QA.4

> [!INDICATION]
> Chercher une charge verticale qui varie avec la météo et une charge verticale liée à une intervention sur l’ouvrage.

#### Solution

On peut citer **la neige accumulée sur la nacelle** et **les charges d’exploitation temporaires**, comme le poids des agents et du matériel présents lors de la maintenance. Ces actions variables sont prises en compte dans les combinaisons de charges pertinentes pour le calcul aux états limites.

### QA.5

> [!INDICATION]
> Repérer sur le DTS2 la partie en contact direct avec le sol. Employer la valeur de la charge verticale imposée dans cette question.

#### Solution

Le sol est au contact de la face inférieure du cylindre de diamètre 18,50 m. Cette face est un disque.

$$S=\frac{\pi D_3^2}{4}$$

$$S\approx268{,}8\,\mathrm{m^2}$$

Pour le calcul demandé, on prend $P_V=15\,000\,\mathrm{kN}$, soit 15 MN. Un mégapascal vaut un méganewton par mètre carré.

$$\sigma=\frac{P_V}{S}$$

$$\sigma\approx\frac{15}{268{,}8}\,\mathrm{MPa}$$

$$\boxed{\sigma\approx0{,}0558\,\mathrm{MPa}}$$

### QA.6

> [!INDICATION]
> Calculer combien de fois la contrainte admissible est plus grande que la pression calculée. Comparer au coefficient minimal imposé.

#### Solution

En utilisant la même unité pour les deux contraintes,

$$s=\frac{\sigma_{\mathrm{adm}}}{\sigma}$$

$$s\approx\frac{0{,}3}{0{,}0558}$$

Le rapport vaut **environ 5,38**. Il dépasse la valeur minimale de 2. **La fondation respecte le critère de poinçonnement dans le modèle de répartition uniforme de la pression.**

## Partie B — La structure est-elle stable sous l’effet du glissement ?

La résistance au glissement vient du frottement de la fondation sur le sol. Dans le modèle proposé, sa valeur augmente avec la charge verticale et dépend de l’angle de frottement à l’interface.

### QB.1

> [!INDICATION]
> Dans le cercle du DTS3, repérer la plus grande vitesse. Convertir l’unité du document en celle de l’axe horizontal du DTS4.

> [!INDICATION]
> Lire l’effort à l’abscisse convertie. Si elle se situe entre deux points, interpoler sur le segment qui les relie.

#### Solution

Dans la zone du projet entourée sur le DTS3, la plus grande vitesse indiquée est **140 km/h**.

$$V_{\max}=\frac{140}{3{,}6}\,\mathrm{m\,s^{-1}}$$

$$V_{\max}\approx38{,}9\,\mathrm{m\,s^{-1}}$$

Sur le DTS4, les ordonnées à 35 et 40 m/s sont d’environ 472 et 617 kN. L’abscisse de 38,9 m/s se situe un peu avant le second point. La lecture par interpolation donne

$$\boxed{H\approx585\,\mathrm{kN}}$$

### QB.2

> [!INDICATION]
> Pour commencer, comparer l’effort du vent à la résistance par frottement avec un coefficient égal à 1.

> [!INDICATION]
> Isoler le coefficient dans l’inégalité stricte. Prendre l’entier inférieur à partir du quotient avant arrondi.

#### Solution

Avec la charge minimale de 15 000 kN et l’angle de frottement de 25°,

$$R_{\mathrm{frott}}=P_{V\min}\tan \delta$$

$$R_{\mathrm{frott}}=15\,000\tan(25^\circ)\,\mathrm{kN}$$

$$R_{\mathrm{frott}}\approx6\,995\,\mathrm{kN}$$

Avec environ 585 kN en B.1, **l’effort de vent est inférieur à la résistance au glissement**. En introduisant le coefficient de sécurité, la condition devient

$$\gamma<\frac{R_{\mathrm{frott}}}{H}$$

Le quotient vaut environ 11,96 pour la lecture de 585 kN. **Le coefficient arrondi à l’entier inférieur est 11 avec cette lecture.** La valeur exacte lue sur le graphique importe pour cet arrondi. Pour retenir 12, l’effort devrait être strictement inférieur à environ 582,9 kN.

### QB.3

> [!INDICATION]
> Envisager comment un changement de volume de béton modifierait le poids. Si le diamètre change lui aussi, reprendre l’effet combiné du poids et de la surface sur la pression.

#### Solution

La marge sur les deux critères permet **d’étudier une diminution du volume de béton**, par exemple en réduisant une épaisseur tout en gardant la même surface d’appui. Cela diminue la charge au sol et aussi la résistance disponible par frottement.

Si l’on réduit le diamètre, la pression peut augmenter sous l’effet de la réduction de surface. À charge maintenue à 15 000 kN, le poinçonnement requiert une contrainte d’au plus 0,15 MPa, soit une surface d’appui minimale de 100 m². Ce calcul est un repère à charge fixée. Pour valider une variante, recalculer la masse et la surface, vérifier $s\ge 2$ et vérifier la condition de non-glissement avec le coefficient de dimensionnement retenu.

## Partie C — Le bruit généré par les éoliennes respecte-t-il la réglementation ?

Le champ libre permet d’estimer le bruit dû aux éoliennes à une distance donnée. L’émergence est calculée ensuite à partir des mesures locales, en retranchant le bruit résiduel au niveau ambiant. Les deux valeurs à comparer aux seuils proviennent donc de calculs différents.

### QC.1

> [!INDICATION]
> Repérer le triangle du DRS1 et la position de la source. Utiliser la hauteur du mât et la distance horizontale jusqu’au point de réception.

#### Solution

La source est à 89 m au-dessus du pied du mât. Le point de réception est à 500 m horizontalement du pied. La distance de propagation est l’hypoténuse du triangle rectangle.

$$D=\sqrt{500^2+89^2}\,\mathrm{m}$$

$$\boxed{D\approx508\,\mathrm{m}}$$

### QC.2

> [!INDICATION]
> Identifier le facteur de directivité dans le cas omnidirectionnel en espace libre. Utiliser la distance demandée et garder les décimales jusqu’à l’arrondi final.

#### Solution

Comme la source est éloignée du sol et que l’onde se propage dans toutes les directions en champ libre, on prend $Q=1$. On applique

$$L_P=L_W+10\log_{10}\left(\frac{Q}{4\pi d^2}\right)$$

$$L_P(4\,\mathrm{m})=102+10\log_{10}\left(\frac{1}{4\pi\times4^2}\right)$$

Le calcul donne 78,97 dB(A). La valeur entière arrondie est **79 dB(A)**.

### QC.3

> [!INDICATION]
> Utiliser la baisse à chaque doublement pour remplir le tableau. Employer la formule de propagation à la dernière distance imprimée.

> [!INDICATION]
> Pour les cinq éoliennes, partir de la distance minimale de C.1 pour majorer la contribution de chacune. Additionner les intensités associées aux niveaux sonores.

#### Solution

À partir de 91 dB(A) à 1 m, retrancher environ 6 dB(A) à chaque doublement de distance. En effet, l’intensité est divisée par quatre lorsque la distance double, ce qui donne

$$L_P(2d)-L_P(d)=-20\log_{10}(2)$$

| Distance (m) | Niveau acoustique (dB(A)) |
| ---: | ---: |
| 1 | 91 |
| 2 | 85 |
| 4 | 79 |
| 8 | 73 |
| 16 | 67 |
| 32 | 61 |
| 64 | 55 |
| 128 | 49 |
| 256 | 43 |
| 516 | **37** |

La dernière distance imprimée est 516 m. La formule donne environ 36,75 dB(A) à cette distance. À 508 m, distance calculée en C.1, elle donne environ 36,89 dB(A), qui s’arrondit aussi à 37 dB(A).

Pour majorer le bruit des cinq éoliennes supposées indépendantes, prendre au maximum cinq fois l’intensité d’une seule à la distance minimale $D$. Cela donne

$$L_{\mathrm{parc}}\le L_P(D)+10\log_{10}(5)$$

L’addition de cinq contributions de même niveau augmente ce niveau de 6,99 dB(A). **Le niveau dû au parc est ainsi majoré par environ 43,9 dB(A), inférieur à 45 dB(A)** dans les hypothèses retenues.

> [!PIEGE]
> Pour additionner des sources sonores, revenir aux intensités. Le décibel exprime une grandeur logarithmique.

### QC.4

> [!INDICATION]
> Pour chaque vitesse et chaque période, soustraire la mesure sans fonctionnement de la mesure avec fonctionnement.

#### Solution

L’émergence est donnée par

$$E=L_{\text{eq, ambiant}}-L_{\text{eq, résiduel}}$$

Par exemple, le jour à 5 m/s, la différence vaut $46{,}8-44{,}5$, soit 2,3 dB(A). Les autres cases manquantes se calculent de la même façon. Elles sont en gras.

| Vitesse du vent (m/s) | Émergence diurne (dB(A)) | Émergence nocturne (dB(A)) |
| ---: | ---: | ---: |
| 3 | 0,9 | **0,8** |
| 5 | **2,3** | 1,8 |
| 7 | **1,2** | **1,1** |
| 9 | 0,8 | 0,5 |

### QC.5

> [!INDICATION]
> Dans chaque colonne d’émergence, chercher la valeur maximale et appliquer le seuil de la période correspondante.

#### Solution

- **Le jour (7 h à 22 h)**, la valeur maximale de 2,3 dB(A) est inférieure à la limite de 5 dB(A).
- **La nuit (22 h à 7 h)**, la valeur maximale de 1,8 dB(A) est inférieure à la limite de 3 dB(A).

Les maxima sont observés à 5 m/s dans les deux tableaux. **Les seuils d’émergence sont respectés pour toutes les conditions mesurées dans le DRS2.**

### QC.6

> [!INDICATION]
> Choisir une action sur le fonctionnement des machines qui réduise le bruit aux périodes de dépassement. Prévoir comment contrôler son effet à l’habitation.

#### Solution

Mettre en place un **bridage acoustique ciblé**. Pour les directions et vitesses de vent ainsi que les créneaux horaires qui conduisent à un dépassement, régler les éoliennes concernées sur un mode à vitesse de rotation réduite. L’arrêt de certaines machines est possible si la réduction de régime ne suffit pas. Vérifier ensuite l’émergence par de nouvelles mesures aux habitations dans les mêmes conditions de vent et de période.

## Bilan

- **Implantation et énergie.** Reporter une distance avec l’échelle du plan, attribuer un signe à chaque critère d’impact et comparer des bilans annuels dans la même unité.
- **Rentabilité et chaîne de puissance.** Tracer les deux cumuls avec leurs ordonnées à l’origine et leurs pentes. Multiplier les rendements des blocs en série, puis utiliser l’énergie calculée sur la durée demandée.
- **Mécanique.** Identifier la sollicitation dominante et la section critique. Comparer des contraintes dans la même unité et recalculer la surface d’appui, la pression et le frottement quand on modifie la fondation.
- **Surveillance et acoustique.** Distinguer capacité d’adressage, plage codée et résolution. Pour le bruit, additionner les intensités de plusieurs sources. Pour l’émergence, soustraire les niveaux ambiant et résiduel avant d’appliquer les seuils.
