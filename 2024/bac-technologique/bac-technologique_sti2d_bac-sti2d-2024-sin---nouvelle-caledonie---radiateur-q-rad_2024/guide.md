# Bac technologique STI2D — Bac STI2D 2024 SIN - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/36d9fb9c3b6e65d4a3d2f187bb94b058e4e3739b#diff-728e4836589e5f8f3b03625d46afe74dcd0099e2f29f78a0a3935331029761f9) |

## Présentation du sujet

L’épreuve d’ingénierie, innovation et développement durable, spécialité systèmes d’information et numérique, porte sur le Q.RAD, un radiateur qui utilise la chaleur de processeurs effectuant des calculs pour des clients. Il s’agit de vérifier que les deux services, chauffer et calculer, peuvent fonctionner ensemble.

- **Partie commune (12 points, 2 h 30 indicatives).** La première étude compare les deux radiateurs et analyse la chaîne de puissance du Q.RAD. La seconde mobilise la conduction thermique, une commande à seuils, les bilans d’énergie, la lecture d’une trame IP et le choix de matériau sur un diagramme d’Ashby.
- **Partie spécifique SIN (8 points, 1 h 30 indicative).** La partie A compare capacité de calcul et capacité de transmission. La partie B étudie les capteurs, le câblage I²C et UART, le classement des mesures par seuils et le décodage d’un octet.

Les deux parties sont indépendantes et se traitent sur des copies séparées. En travaillant en temps limité, on peut renseigner d’emblée les dimensions du vitrage, les conversions d’énergie et les branchements documentés. Le chronogramme et le programme demandent un contrôle des valeurs aux seuils. Le PDF du sujet donne les graphiques et les schémas nécessaires pour compléter les documents réponses.

Pour chaque question, chercher d’abord avec le document nommé dans l’énoncé. Les indications orientent la recherche et la solution permet de vérifier le raisonnement.

## Partie 1 — Quelle est l’innovation apportée par le système Q.RAD ?

**Rappel de cours.** Les trois piliers du développement durable portent sur l’environnement, l’économie et les conséquences pour les personnes. Pour une chaîne de puissance, on suit l’énergie à travers les fonctions alimenter, distribuer, convertir, transmettre et agir. Une conversion change la forme de l’énergie. Une transmission l’achemine jusqu’au lieu où elle est utile.

### Q1.1

> [!INDICATION]
> Pour chaque pilier, prélever un élément du DT1.1 et préciser qui en bénéficie ou quelle ressource est économisée.

#### Solution

- **Pilier environnemental.** La chaleur des processeurs est valorisée pour chauffer les pièces. Le système réduit ainsi le besoin de chauffage séparé et le besoin de refroidir les serveurs pour les calculs déportés.
- **Pilier économique.** La vente du temps de calcul finance le remboursement de l’électricité utilisée par le Q.RAD. Les entreprises clientes accèdent à une puissance de calcul à moindre coût, au tarif de 0,25 € par heure cité par le DT1.1.
- **Pilier social.** Les occupants bénéficient d’un chauffage silencieux, à chaleur douce, avec réglage local ou à distance et remboursement de la consommation du radiateur.

> [!METHODE]
> Associer chaque avantage à son effet concret. Un même dispositif peut éviter une dépense de refroidissement, réduire la facture de l’usager et améliorer son confort. Chacun de ces effets se rattache à un pilier différent.

### Q1.2

> [!INDICATION]
> Pour chaque ligne, préciser ce qui constitue un avantage pour l’utilisateur. Calculer le milieu de chaque plage de surfaces et comparer les prix d’achat indiqués.

#### Solution

Le DR1.1 compare la puissance maximale de chauffe, le confort et les coûts.

| Critère | Radiateur numérique Q.RAD | Radiateur basse consommation |
| --- | --- | --- |
| Puissance maximale de chauffe | −, 500 W | +, 1 500 W |
| Chaleur douce | = | = |
| Pilotage à distance | =, par application dédiée | =, le plus souvent disponible |
| Surface de chauffage moyenne | +, 20,5 m² pour la plage 14 à 27 m² | −, 17 m² pour la plage 15 à 19 m² |
| Économies d’énergie | +, chaleur des calculs valorisée | −, chaleur produite spécifiquement pour le chauffage |
| Prix d’achat | −, 4 000 € | +, 400 à 2 000 € |

Le Q.RAD chauffe une surface moyenne supérieure dans les conditions annoncées. La chaleur sert de coproduit des calculs et l’électricité mesurée est remboursée à l’occupant. **Les avantages d’usage sont la récupération de chaleur et le faible coût de chauffage pour l’occupant**, avec un investissement initial plus élevé.

> [!METHODE]
> La surface moyenne indiquée dans la réponse est le milieu de la plage annoncée. On calcule par exemple la demi-somme de 14 et 27 pour le Q.RAD.

> [!PIEGE]
> La rubrique « Puissance » est ici lue comme la capacité maximale de chauffe du radiateur. L’appel de puissance plus faible du Q.RAD peut être un avantage si l’objectif est de limiter la puissance électrique appelée. La consommation d’énergie sur une durée dépend aussi de la régulation, de l’isolation et des conditions d’usage. Le remboursement agit sur la dépense de l’occupant.

### Q1.3

> [!INDICATION]
> Dans le DT1.4, suivre la liaison qui part de la carte mère vers le local. Repérer la source de chaleur et le composant traversé ensuite.

#### Solution

Dans le DR1.2, **convertir** correspond aux **processeurs**, qui dissipent sous forme de chaleur la puissance électrique qu’ils reçoivent. **Transmettre** correspond au **dissipateur thermique**, qui transfère la chaleur des processeurs vers la pièce.

> [!METHODE]
> La conversion se localise au changement de forme du flux. Le transfert thermique vers la pièce se poursuit à partir du composant qui reçoit la chaleur déjà produite.

### Q1.4

> [!INDICATION]
> Repérer le point où l’énergie change de forme. Puis lire chaque case du DR1.2 à l’emplacement exact de sa flèche.

#### Solution

Dans l’ordre des quatre cases du DR1.2, les flux sont **électrique, électrique, électrique, thermique**.

| Liaison de la chaîne de puissance | Nature du flux |
| --- | --- |
| Réseau électrique → alimentation | Électrique |
| Alimentation → carte mère | Électrique |
| Carte mère → processeurs | Électrique |
| Processeurs → dissipateur | Thermique |

Du dissipateur au local à chauffer, le flux est également thermique.

> [!PIEGE]
> L’alimentation adapte l’électricité du réseau aux composants. Le flux à sa sortie reste électrique, même si sa tension et sa forme changent. Les données informatiques et les ordres de régulation circulent dans la chaîne d’information.

### Q1.5

> [!INDICATION]
> Comparer les services rendus et l’origine de la chaleur. Examiner si cette différence touche le principe de fonctionnement ou seulement les performances d’un service donné.

#### Solution

Le radiateur assure simultanément deux services. Il exécute des calculs vendus à des entreprises et valorise sur place la chaleur dégagée pour chauffer l’usager. L’implantation des processeurs dans les logements transforme à la fois la production de chaleur et la répartition des ressources de calcul. C’est une **innovation de rupture** pour la fonction de chauffage étudiée.

> [!METHODE]
> Une innovation incrémentale améliore un produit en conservant son principe de fonctionnement. Ici, la comparaison porte sur ce qui génère la chaleur et sur le service de calcul proposé en parallèle. L’argument s’appuie donc sur la transformation du système et de son usage.

## Partie 2 — Quelle est l’optimisation technico-économique de la solution Q.RAD ?

**Rappels de cours.** La conduction transfère de la chaleur à travers un matériau soumis à un écart de température. Pour les calculs électriques, le watt mesure une puissance et le kilowattheure une énergie. Dans un bilan d’énergie, une puissance exprimée en kilowatts multipliée par une durée exprimée en heures donne une énergie en kilowattheures.

### Q2.1

> [!INDICATION]
> Suivre la flèche du bloc « Mur 2 » dans le DT1.5. Relever le nom, la variable du champ et l’unité sur les trois lignes du premier bloc de conduction.

#### Solution

Le bloc « Conduction 1 » du mur 2 comporte les trois paramètres suivants dans le DT1.5.

| Paramètre | Nom dans le modèle | Unité |
| --- | --- | --- |
| Surface de la paroi | `long_mur*haut_mur` | m² |
| Épaisseur de béton | `larg_beton` | m |
| Conductivité thermique du béton | `coef_cond_beton` | W·m⁻¹·K⁻¹ |

> [!PIEGE]
> Le modèle répète le nom « Conduction 1 » dans plusieurs sous-ensembles. Commencer par identifier la paroi dont on veut relever les paramètres. Le DT1.5 présente aussi un bloc de conduction de la fenêtre, repris à la question suivante.

### Q2.2

> [!INDICATION]
> Dans le DT1.6, repérer les mesures de la fenêtre 1. Identifier l’aire traversée par la chaleur et l’épaisseur d’un élément du vitrage.

#### Solution

On utilise la hauteur $h$ et la largeur $l$ de la fenêtre 1.

$$S=h\,l$$

$$S=(1{,}1\times 1{,}7)\ \mathrm{m^2}$$

$$\boxed{S=1{,}87\ \mathrm{m^2}}$$

L’épaisseur à inscrire dans le bloc du DR1.3 est celle d’une vitre, **0,04 m**. La conductivité est déjà renseignée par le paramètre `coef_cond`.

> [!METHODE]
> L’aire est celle de la face du vitrage. Le bloc représente une vitre du modèle à double vitrage. Les deux épaisseurs se saisissent dans leurs blocs de conduction respectifs.

### Q2.3

> [!INDICATION]
> Lire les trois courbes du DT1.7 sur la même échelle. Repérer l’amplitude des variations et les passages de l’ambiante au voisinage de la consigne.

> [!INDICATION]
> À écart de température fixé, regarder quels paramètres multiplient le flux et lesquels le divisent dans la loi de conduction.

#### Solution

Sur le DT1.7, l’extérieur varie d’environ 3,5 à 19,5 °C et atteint son maximum l’après-midi. L’intérieur varie plus faiblement, d’environ 18 à 20 °C. Il reste généralement sous la ligne de consigne du graphe, située vers 19 °C, puis la rejoint ou la dépasse légèrement au moment le plus chaud. Le besoin de chauffe formulé en introduction est de 19,5 °C.

Pour une paroi d’épaisseur $e$, de surface $S$ et de conductivité $\lambda$, la puissance thermique transmise par conduction sous un écart de température $\Delta T$ entre les faces s’écrit

$$\Phi=\frac{\lambda\,S\,\Delta T}{e}$$

À écart de température fixé, on complète le DR1.3 ainsi.

| Paramètre | Sens | Justification |
| --- | :---: | --- |
| Conductivité thermique | − | Un matériau moins conducteur transmet moins de chaleur. |
| Épaisseur | + | Une vitre plus épaisse augmente la résistance thermique. |
| Surface | − | Une surface plus petite réduit la puissance thermique qui traverse la fenêtre. |

> [!METHODE]
> La résistance thermique d’une paroi plane s’exprime par $R_{\mathrm{th}}=e/(\lambda S)$ en kelvins par watt. Une hausse de cette résistance abaisse la puissance perdue pour le même écart de température. La simulation décrit une pièce avec plusieurs parois, alors que le DR1.3 demande de modifier trois paramètres sur la fenêtre.

> [!PIEGE]
> Pour commenter une courbe, relever sa ligne de référence sur le graphique. Le texte fixe la température souhaitée dans l’étude et le DT1.7 montre le résultat de la simulation avec sa ligne de consigne propre.

### Q2.4

> [!INDICATION]
> Partir du seuil déjà renseigné. À chaque branche « non », déterminer l’intervalle qui reste à examiner avant d’inscrire le prochain test.

#### Solution

Lire la température ambiante $\theta_a$ et la consigne $\theta_c$, puis calculer l’écart.

$$\varepsilon=\theta_c-\theta_a$$

Dans le DR1.4, compléter les deux losanges en testant successivement **$\varepsilon>1\,^\circ\mathrm{C}$**, puis **$\varepsilon>0{,}5\,^\circ\mathrm{C}$**. Chaque nouveau test suit la branche « non » du précédent.

| Branche de l’algorigramme | Fréquence à affecter |
| --- | --- |
| Oui au premier test, $\varepsilon>2\,^\circ\mathrm{C}$ | $F_u=F_{\max}$ |
| Oui au deuxième test | $F_u=0{,}80\,F_{\max}$ |
| Oui au troisième test | $F_u=0{,}60\,F_{\max}$ |
| Non au troisième test | $F_u=0{,}40\,F_{\max}$ |

Si l’on exigeait en plus que la température ambiante dépasse la consigne, comme le suggère la dernière ligne du tableau, les écarts de 0 à 0,5 °C resteraient sans fréquence attribuée. On suit donc le dernier « non » du DR1.4, qui couvre tout écart $\varepsilon\leq 0{,}5\,^\circ\mathrm{C}$, y compris lorsque la température ambiante excède la consigne.

> [!METHODE]
> Dans un algorigramme à seuils décroissants, un « non » au test précédent fournit déjà la borne supérieure de l’intervalle. Pour vérifier le résultat, essayer les trois valeurs limites. Un écart de 2 °C donne 80 %, de 1 °C donne 60 % et de 0,5 °C donne 40 %.

### Q2.5

> [!INDICATION]
> Lire la consigne par paliers et la température ambiante sur les pointillés. À l’heure d’un saut, prendre la nouvelle consigne, comme dans les colonnes d’exemple.

> [!INDICATION]
> Pour tracer tous les paliers, repérer les instants où l’écart atteint un seuil de Q2.4, y compris entre deux colonnes du tableau.

#### Solution

La consigne passe de 16,5 à 19,5 °C à 6 h 45 et revient à 16,5 °C à 9 h. Les températures ambiantes ci-dessous sont des lectures approchées du DR1.5.

| Heure | Consigne (°C) | Ambiante (°C) | Écart $\varepsilon$ (°C) | Part de $F_{\max}$ |
| --- | ---: | ---: | ---: | ---: |
| 6 h 15 | 16,5 | 16,3 | 0,2 | 40 % |
| 6 h 45 | 19,5 | 16,3 | 3,2 | 100 % |
| 7 h 15 | 19,5 | 17,2 | 2,3 | 100 % |
| 7 h 45 | 19,5 | 18,6 | 0,9 | 60 % |
| 8 h | 19,5 | 19,0 | 0,5 | 40 % au seuil |
| 8 h 30 | 19,5 | 19,5 | 0,0 | 40 % |
| 9 h | 16,5 | 19,7 | −3,2 | 40 % |
| 9 h 30 | 16,5 | 19,3 | −2,8 | 40 % |
| 10 h 30 | 16,5 | 17,5 | −1,0 | 40 % |

Pendant le palier haut de la consigne, les passages de l’ambiante par 17,5 °C, 18,5 °C puis 19,0 °C correspondent aux trois abaissements de fréquence. Le basculement à 40 % se situe à la précision du graphe autour de 8 h. Une lecture de l’ambiante juste sous 19 °C à 8 h donne encore 60 % jusqu’au franchissement.

```text
100 %          ┌──────┐
 80 %          │      └────┐
 60 %          │           └──┐
 40 % ─────────┘              └────────────────────────────────────
      |        |      |    |  |                                   |
      t0       t1     t2   t3 t4                                  t5
```

| Repère | t0 | t1 | t2 | t3 | t4 | t5 |
| --- | --- | --- | --- | --- | --- | --- |
| Heure | 6 h | 6 h 45 | vers 7 h 20 | vers 7 h 43 | vers 8 h | 11 h |

La part de fréquence la plus utilisée est **40 %**, durant environ 3 h 45 sur les cinq heures.

> [!METHODE]
> Pour trouver un instant de basculement, fixer l’écart au seuil $\varepsilon_s$ et chercher sur la courbe l’instant où la température ambiante atteint $\theta_c-\varepsilon_s$. La consigne est constante entre 6 h 45 et 9 h. Cette méthode retrouve le palier à 80 % entre 7 h 15 et 7 h 45, même si aucune des deux colonnes du tableau n’affiche 80 %.

> [!PIEGE]
> L’écart est signé. À 9 h, la pièce est plus chaude que la nouvelle consigne, d’où un écart négatif et le palier de fréquence minimal. Les heures de basculement entre deux graduations restent des estimations.

### Q2.6

> [!INDICATION]
> Convertir la puissance moyenne en kilowatts, puis la multiplier par la durée de calcul. Utiliser ensuite l’énergie consommée quotidiennement pour convertir le besoin total en jours.

#### Solution

Pour un radiateur de puissance moyenne $P$ pendant une durée de calcul $t$, on a

$$E=P\,t$$

$$E=(0{,}425\times 5\,000)\ \mathrm{kWh}$$

$$\boxed{E=2\,125\ \mathrm{kWh}}$$

Si $E_j$ désigne la consommation quotidienne, le nombre de jours est

$$n=\frac{E}{E_j}$$

$$n=\frac{2\,125}{10}$$

$$\boxed{n=212{,}5\ \text{jours}}$$

Il faut donc **213 jours** si l’on compte en journées entières.

> [!METHODE]
> Un watt est un joule par seconde. Dans cette question, la conversion W vers kW permet de garder les heures données et d’obtenir directement des kWh. Le second calcul répartit l’énergie totale sur des journées de 10 kWh chacune. Il utilise la moyenne quotidienne donnée dans l’énoncé.

### Q2.7

> [!INDICATION]
> Compter les combinaisons d’un octet et repérer les valeurs extrêmes réservées dans la partie hôte.

> [!INDICATION]
> Pour chaque octet hexadécimal de la source, utiliser le premier chiffre pour les groupes de seize et le second pour les unités.

#### Solution

Le dernier octet identifie la machine. Le masque est **255.255.255.0** et le sous-réseau est `192.168.23.0/24`. L’adresse `192.168.23.0` désigne le réseau et `192.168.23.255` est l’adresse de diffusion. Le nombre d’adresses hôtes disponibles vaut

$$N=2^8-2$$

$$\boxed{N=254}$$

**Les 240 radiateurs peuvent être adressés.**

Dans la trame du DT1.8, le champ d’adresse IP source se convertit octet par octet.

| Octet hexadécimal | Calcul décimal | Valeur |
| --- | --- | ---: |
| `C0` | $12\times 16+0$ | 192 |
| `A8` | $10\times 16+8$ | 168 |
| `00` | $0\times 16+0$ | 0 |
| `16` | $1\times 16+6$ | 22 |

L’adresse source de cette trame d’exemple est **`192.168.0.22`**.

> [!METHODE]
> Avec un masque /24, les 24 premiers bits forment le préfixe du sous-réseau. Les 8 bits d’hôte tout à zéro identifient ce sous-réseau et ceux tout à un identifient la diffusion. Le comptage se fait sur les combinaisons des 8 bits d’hôte valides.

> [!PIEGE]
> La première réponse utilise le préfixe fourni pour le parc. La conversion d’adresse source utilise les quatre octets réellement présents dans la trame du DT1.8. Le troisième octet de cet exemple se lit directement dans la trame.

### Q2.8

> [!INDICATION]
> Repérer le champ de données du wattmètre à partir des libellés du DT1.8. Développer sa valeur en puissances de seize, puis ramener les impulsions en énergie et comparer à la consommation initiale.

#### Solution

Le champ de comptage du wattmètre qui suit l’en-tête `07 04` est **`00 00 07 62`**, soit `0x00000762`. Le nombre d’impulsions et l’énergie quotidienne associée sont

$$N=7\times 16^2+6\times 16+2$$

$$N=1\,890\ \mathrm{impulsions}$$

$$E_j=\frac{1\,890}{300}\ \mathrm{kWh}$$

$$\boxed{E_j=6{,}3\ \text{kWh par jour}}$$

Par rapport aux 10 kWh par jour initiaux, le gain relatif vaut

$$g=\frac{E_{j,\mathrm{initiale}}-E_j}{E_{j,\mathrm{initiale}}}$$

$$g=\frac{10-6{,}3}{10}$$

$$\boxed{g=37\,\%}$$

> [!METHODE]
> Les octets de tête à zéro laissent intacte la valeur du compteur. Pour convertir, on peut partir de la droite, avec des poids successifs de 1, 16 et 256. Le gain relatif rapporte l’écart entre les consommations à la consommation initiale.

### Q2.9

> [!INDICATION]
> Sur le diagramme d’Ashby, tracer mentalement une verticale au prix maximal et une horizontale à la conductivité minimale. Déterminer le côté admissible de chaque limite.

#### Solution

Sur le DT1.9, la zone de sélection est au-dessus du seuil de conductivité de 100 W·m⁻¹·°C⁻¹, seuil inclus, et à gauche de la limite de 10 €/kg. Les trois familles visées sont les **alliages d’aluminium, de magnésium et de cuivre**. Le cartouche des alliages de cuivre chevauche la limite de 10 €/kg. Il faut donc vérifier que le prix de l’alliage retenu est strictement inférieur à cette limite.

> [!METHODE]
> Les deux axes sont logarithmiques. On place les seuils sur leurs graduations et on applique les deux contraintes ensemble. L’argent et l’or ont une conductivité élevée, avec un prix au-delà de la limite. Les fontes figurent sous le seuil de conductivité.

### Q2.10

> [!INDICATION]
> Calculer la masse de chaque dissipateur avec le volume commun. Appliquer à cette masse le facteur d’empreinte fourni par le DT1.10.

#### Solution

Pour un matériau de masse volumique $\rho$ et d’empreinte par kilogramme $f_{\mathrm{CO_2}}$, la masse du dissipateur et son impact carbone sont donnés par

$$m=\rho V$$

$$M_{\mathrm{CO_2}}=m\,f_{\mathrm{CO_2}}$$

Avec un volume de 2,5 dm³, on obtient les valeurs suivantes.

| Alliage | Masse (kg) | Empreinte par kg (kg de CO₂/kg) | Impact du dissipateur (kg de CO₂, environ) |
| --- | ---: | ---: | ---: |
| Aluminium | 6,75 | 12,5 | 84,4 |
| Magnésium | 4,50 | 23,5 | 105,8 |
| Cuivre | 22,25 | 5,3 | 117,9 |

À volume égal, **l’alliage d’aluminium minimise l’impact carbone** parmi les trois familles retenues.

> [!METHODE]
> Avec un volume imposé, le produit $\rho f_{\mathrm{CO_2}}$ mesure l’empreinte par unité de volume. Pour l’aluminium, 2,5 dm³ à 2,7 kg/dm³ donnent 6,75 kg. Ces kilogrammes de matériau, multipliés par 12,5 kg de CO₂ par kg, donnent environ 84,4 kg de CO₂.

> [!PIEGE]
> À volume fixé, la densité modifie le classement. L’alliage de cuivre est le plus favorable par kilogramme parmi les trois, mais le dissipateur en cuivre est aussi le plus lourd.

### Q2.11

> [!INDICATION]
> Comparer les besoins de chauffage d’une pièce très isolée et d’une pièce déperditive. Relier le choix du radiateur à sa puissance de chauffe et à la capacité de calcul recherchée.

#### Solution

Dans un **logement neuf bien isolé**, la faible déperdition facilite l’atteinte de la consigne avec un radiateur de 500 W. Le besoin de chaleur plus faible réduit le temps de fonctionnement des processeurs à haute fréquence, ce qui peut limiter la capacité de calcul vendue.

Dans un **logement ancien**, les besoins de chauffe plus élevés favorisent la valorisation de la chaleur des calculs. Les déperditions peuvent dépasser les 500 W disponibles par radiateur. Le dimensionnement dépend alors de l’isolation, du nombre de radiateurs et du besoin éventuel d’un chauffage d’appoint.

Des **bureaux, établissements scolaires ou médiathèques** peuvent aussi accueillir ce système si leur besoin de chauffage et leur raccordement au réseau informatique le permettent.

> [!METHODE]
> Un dimensionnement vérifie que la puissance de chauffage couvre les pertes par temps froid, puis que le profil d’usage permet assez de calcul pour le service vendu. Selon le local, le critère limitant peut être le besoin de chauffage en pointe ou la faible durée de fonctionnement à haute fréquence.

## Partie A — Étude de l’efficience de l’installation

**Rappels de cours.** Une fréquence en GHz indique un nombre de cycles d’horloge par seconde. Ici, on suppose que le débit de traitement suit la fréquence pour une tâche donnée. Un octet contient 8 bits. Le débit de transmission compte les bits échangés par seconde et le débit utile compte la fraction qui transporte les données utiles. Les préfixes de l’épreuve sont décimaux.

### QA.1

> [!INDICATION]
> Lire les multiplicités du DTS1 entre le Q.RAD, les cartes mères et les processeurs. Convertir ensuite le volume traité en 10 min en volume traité en 1 h et tenir compte de la fréquence choisie.

#### Solution

Le DTS1 indique **quatre cartes mères équipées chacune d’un processeur**. Un processeur a une fréquence maximale de **3,9 GHz**. À 100 %, chacun traite 1 Go toutes les 10 min.

$$V_{100}=\left(4\times\frac{60}{10}\right)\ \mathrm{Go}$$

$$\boxed{V_{100}=24\ \mathrm{Go}}$$

En supposant le volume traité en une heure proportionnel à la fréquence, le DRS1 se complète ainsi.

| Part de la fréquence maximale | 100 % | 80 % | 60 % | 40 % |
| --- | ---: | ---: | ---: | ---: |
| Fréquence (GHz) | 3,90 | 3,12 | 2,34 | 1,56 |
| Volume traité en 1 h (Go) | 24 | 19,2 | 14,4 | 9,6 |

> [!PIEGE]
> Le diagramme donne aussi le nombre de cœurs d’un processeur et sa fréquence nominale. Le débit de 1 Go en 10 min est déjà donné par processeur entier, à sa fréquence maximale.

> [!METHODE]
> Pour une colonne du tableau, employer le même coefficient de proportionnalité sur la fréquence et sur les données traitées en une heure. Par exemple, trois cinquièmes de la fréquence maximale donnent trois cinquièmes du volume de la première colonne.

### QA.2

> [!INDICATION]
> Calculer séparément le volume traité pendant le palier le plus rapide et celui traité pendant le reste de la journée. Additionner ces volumes pour un radiateur puis étendre le calcul au parc.

#### Solution

On prend le minimum de 60 % pendant 3 h et le palier de 40 % pendant les 21 h restantes. Pour un radiateur,

$$V_{\mathrm{rad}}=(3\times 14{,}4+21\times 9{,}6)\ \mathrm{Go}$$

$$V_{\mathrm{rad}}=244{,}8\ \mathrm{Go}$$

Pour les 240 radiateurs, avec 1 To pour 1 000 Go,

$$V_{\mathrm{parc}}=240\times V_{\mathrm{rad}}$$

$$\boxed{V_{\mathrm{parc}}=58{,}752\ \mathrm{To}\ \text{en 24 h}}$$

**La capacité minimale de traitement dépasse les 55 To requis en 24 h.**

> [!METHODE]
> Pour la borne minimale, travailler au débit le plus faible autorisé sur chacun des intervalles. Le parc traite 58 752 Go dans ce scénario. La conversion en téraoctets divise ici par 1 000, ce qui permet la comparaison avec l’exigence.

### QA.3

> [!INDICATION]
> Écrire le débit de la ligne en bits par seconde, puis en déduire la durée allouée à un bit.

#### Solution

Le temps de transmission d’un bit est l’inverse du débit binaire $D$.

$$t_{\mathrm{bit}}=\frac{1}{D}$$

$$t_{\mathrm{bit}}=\frac{1}{100\times 10^6}\ \mathrm{s}$$

$$\boxed{t_{\mathrm{bit}}=10\ \mathrm{ns}}$$

> [!METHODE]
> L’inverse d’un débit exprimé en bits par seconde s’exprime en secondes par bit. Pour une même ligne, la durée d’un octet est huit fois celle d’un bit.

### QA.4

> [!INDICATION]
> Dans le DTS2, suivre l’agrandissement de la case « Données encapsulées ». Additionner les champs d’en-tête en bits avant de passer en octets.

> [!INDICATION]
> Revenir au schéma extérieur et ajouter les autres champs, y compris la durée équivalente de l’intervalle entre trames.

#### Solution

Le DTS2 représente six lignes de 32 bits d’en-tête IP, options comprises, avant les 1 500 octets utiles. Cet en-tête représente 24 octets. Les 12 octets d’intervalle représentent un temps équivalent à celui nécessaire pour transmettre 12 octets.

$$L=(8+6+6+2+24+1\,500+4+12)\ \text{octets}$$

$$\boxed{L=1\,562\ \text{octets, intervalle inclus}}$$

Avec $L$ exprimée en octets, le temps d’occupation correspondant au débit $D$ est

$$t_{\mathrm{trame}}=\frac{8L}{D}$$

$$\boxed{t_{\mathrm{trame}}=1{,}2496\times 10^{-4}\ \mathrm{s}}$$

> [!METHODE]
> Les trois premières lignes de l’en-tête IP regroupent chacune 32 bits. Les adresses source et destination et les options apportent chacune 32 bits supplémentaires. Pour le temps d’occupation, écrire la longueur totale en bits et multiplier par le temps d’un bit obtenu en A.3.

### QA.5

> [!INDICATION]
> Repérer la longueur du bloc « données utiles ». Rapporter ces seuls bits utiles à la durée totale trouvée à la question précédente.

#### Solution

Les 1 500 octets utiles du DTS2 correspondent à **12 000 bits utiles**. On rapporte ce nombre $N_u$ au temps d’occupation calculé en A.4.

$$D_u=\frac{N_u}{t_{\mathrm{trame}}}$$

$$D_u=\frac{12\,000}{1{,}2496\times 10^{-4}}\ \mathrm{bit\cdot s^{-1}}$$

$$\boxed{D_u\approx 96{,}03\ \mathrm{Mbit\cdot s^{-1}}}$$

> [!METHODE]
> On peut vérifier le calcul en multipliant le débit nominal par la fraction utile de la trame, $\dfrac{1\,500}{1\,562}$. L’unité se simplifie dans la fraction puisque les deux longueurs sont exprimées en octets.

### QA.6

> [!INDICATION]
> Utiliser le débit de 96 Mbit/s fourni pour la suite. Convertir une heure en secondes et le volume transmis en octets.

> [!INDICATION]
> Pour un radiateur, déterminer le volume des résultats à partir du volume entrant et du coefficient annoncé. Comparer le total des deux sens à la capacité calculée.

#### Solution

Pour $D_u=96\ \mathrm{Mbit\cdot s^{-1}}$ et une durée $t$ d’une heure, le volume disponible en octets vaut

$$V_{\mathrm{liaison}}=\frac{D_u\,t}{8}$$

$$V_{\mathrm{liaison}}=\frac{96\times 10^6\times 3\,600}{8}\ \text{octets}$$

$$\boxed{V_{\mathrm{liaison}}=43\,200\,000\,000\ \text{octets}}$$

Ce volume équivaut à 43,2 Go. Le radiateur à 100 % reçoit 24 Go à traiter en une heure. Il doit retourner 70 % de ce volume, soit 16,8 Go.

$$V_{\text{échanges}}=(24+16{,}8)\ \mathrm{Go}$$

$$\boxed{V_{\text{échanges}}=40{,}8\ \mathrm{Go}}$$

**La liaison suffit pour les deux transferts en une heure**, avec une marge de 2,4 Go sur leur somme.

> [!METHODE]
> Le débit utile de 96 Mbit/s correspond à 12 Mo/s. La question compare l’enveloppe de transfert sur une heure au trafic cumulé. À volume maximal, réception et retour occupent ensemble environ 57 min dans ce budget. Un calcul plus lent produit un volume d’échange inférieur dans le modèle de l’épreuve.

### QA.7

> [!INDICATION]
> Reprendre séparément le résultat du parc et celui de la liaison d’un radiateur. Préciser le volume auquel s’applique le seuil de 55 To et le rôle du réseau partagé.

#### Solution

Le parc traite au moins **58,752 To en 24 h**, pour 55 To demandés. Une liaison étudiée en A.6 transporte en une heure les entrées et les résultats d’un radiateur à pleine fréquence. **Les critères étudiés sont satisfaits si les 55 To désignent le volume à traiter dont les résultats doivent être renvoyés**, avec un réseau et un serveur capables d’absorber le trafic cumulé du parc.

Si on applique les 55 To au volume renvoyé lui-même, le scénario minimal conduit à

$$V_{\mathrm{retour}}=0{,}70\times 58{,}752\ \mathrm{To}$$

$$V_{\mathrm{retour}}\approx 41{,}13\ \mathrm{To}\ \text{en 24 h}$$

Ce volume sortant minimal reste sous le seuil de 55 To. Pour calculer le maximum, on prend 100 % pendant 3 h et 40 % pendant les 21 h restantes. En 24 h, les 240 radiateurs peuvent alors renvoyer

$$V_{\mathrm{retour,max}}=0{,}70\times 240\times(3\times 24+21\times 9{,}6)\ \mathrm{Go}$$

$$\boxed{V_{\mathrm{retour,max}}=45{,}9648\ \mathrm{To}}$$

**Si le seuil de 55 To porte sur les résultats renvoyés, le parc ne peut pas l’atteindre dans les conditions de la question A.2.**

> [!METHODE]
> Pour une conclusion sur l’ensemble d’une installation, distinguer le débit d’un radiateur de la capacité agrégée côté serveur. Si les 240 appareils partageaient un unique débit utile de 96 Mbit/s, ce débit représenterait environ 1,04 To par jour. La validation d’une liaison individuelle ne donne donc la conclusion globale qu’avec l’hypothèse de liaisons et d’un serveur correctement dimensionnés.

## Partie B — Ajout d’une fonction supplémentaire au radiateur Q.RAD

**Rappels de cours.** Un capteur acquiert une grandeur et fournit une information exploitable par la carte. Le bus I²C comporte une ligne de données SDA et une ligne d’horloge SCL. Sur une UART, les directions émission et réception sont indiquées par TX et RX. Les bits de départ et d’arrêt servent à repérer les limites d’un caractère transmis sans fil d’horloge.

### QB.1

> [!INDICATION]
> Pour chaque nouvelle fonction, identifier ce qui mesure, ce qui décide de l’état de qualité de l’air et ce qui achemine le résultat vers l’utilisateur.

#### Solution

Les compléments à porter sur le DRS2 suivent le trajet de l’information.

| Fonction ou sortie | Éléments du système modifié |
| --- | --- |
| **Acquérir** | Ajouter un capteur de CO₂ et un capteur de COV aux côtés de l’écran tactile et de la thermistance. |
| Traiter | Le microcontrôleur de la carte de commande exploite les deux mesures pour déterminer l’état de qualité de l’air. |
| **Communiquer** | Ajouter le module de communication Bluetooth, qui transmet l’information au smartphone. |
| **Affichages** | Ajouter l’affichage de la qualité de l’air dans l’application du smartphone, en complément des affichages de l’écran tactile. |

> [!METHODE]
> Un même composant peut participer à plusieurs fonctions. L’écran tactile acquiert la consigne saisie par l’usager et affiche des informations. Pour la qualité de l’air, le chemin supplémentaire part des mesures de gaz, passe par la carte de commande et se termine sur le smartphone.

### QB.2

> [!INDICATION]
> Relever la limite haute de concentration pertinente dans le DTS4. Filtrer le tableau du DTS5 sur la plage et le type de sortie, puis comparer les volumes admissibles.

#### Solution

Le seuil de danger du DTS4 est au-delà de 2 500 ppm de CO₂. La plage du capteur doit donc couvrir ce seuil et s’étendre au-dessus. Dans le DTS5, les capteurs numériques MHZ16B et SEN0220 s’arrêtent à 2 000 ppm. Le **SEN0159** est numérique et couvre **350 à 10 000 ppm**. Il est le seul capteur à satisfaire conjointement les critères de sortie et de plage.

Son volume d’encombrement est

$$V=32\times 52\times 23\ \mathrm{mm^3}$$

$$V=38\,272\ \mathrm{mm^3}$$

Il occupe environ **38,3 cm³**. Le MG811, plus compact et doté d’une plage suffisante, a une sortie analogique.

> [!METHODE]
> La place disponible départage les capteurs qui satisfont les exigences de mesure et d’interface. Une bonne résolution ne compense pas une plage de mesure qui s’arrête avant la concentration à détecter. Pour le volume d’encombrement, multiplier les trois dimensions et diviser le résultat en mm³ par 1 000 pour l’exprimer en cm³.

### QB.3

> [!INDICATION]
> Séparer les broches d’alimentation des broches de communication. Suivre les deux tableaux de connexion, avec une attention au sens émission ou réception.

#### Solution

Sur le DRS3, tracer les liaisons suivantes selon les DTS6 et DTS7. Les deux modules partagent la masse de la carte de commande.

| Module | Broche du module | Broche de la carte de commande |
| --- | --- | --- |
| SGP30 | VIN | 5 V |
| SGP30 | 1V8 | Laisser libre |
| SGP30 | GND | GND |
| SGP30 | SCL | SCL (A5) |
| SGP30 | SDA | SDA (A4) |
| HC-05 | VCC | 5 V |
| HC-05 | GND | GND |
| HC-05 | TXD | RX (0) |
| HC-05 | RXD | TX (1) |

> [!METHODE]
> Pour l’I²C, relier ensemble les broches portant le même nom. Pour l’UART, l’émetteur d’un équipement aboutit à l’entrée réceptrice de l’autre. La masse commune fournit la référence de tension des deux liaisons.

### QB.4

> [!INDICATION]
> Lire les trois intervalles de chaque mesure dans le DTS8. Tester aussi les cas où une mesure coïncide avec la borne de son intervalle.

> [!INDICATION]
> Prendre un cas où un gaz déclenche la couleur la plus sévère et où l’autre est au niveau le plus bas. En déduire la règle de priorité sur la carte puis les états de visibilité côté smartphone.

#### Solution

Dans le programme de gauche du DRS4, les trois cases de COV valent **3, 2, 1** de haut en bas. Les trois cases de CO₂ valent également **3, 2, 1** de haut en bas.

Remplir les six cases ne suffit pas. Pour inclure les seuils bas dans le niveau 2 comme le demande le DTS8, il faut remplacer `> 50` et `> 500` par `>= 50` et `>= 500`. Il faut aussi remplacer les deux envois successifs du DRS4 par un seul envoi par paire de mesures, en retenant le niveau le plus défavorable. Une transcription Python de cette logique, avec `Serial` représentant le port série, est

```python
if sgp.TCOV > 750 or sgp.eCO2 > 1000:
    valeur = 3
elif sgp.TCOV >= 50 or sgp.eCO2 >= 500:
    valeur = 2
else:
    valeur = 1

Serial.write(bytes([valeur]))
```

Le programme de droite du DRS4 applique les réglages suivants aux propriétés `Visible`.

| `valeur_recue` | `emoji_rouge` | `emoji_jaune` | `emoji_vert` | `prob_de_connexion` |
| --- | :---: | :---: | :---: | :---: |
| 1 | faux | faux | vrai | faux |
| 2 | faux | vrai | faux | faux |
| 3 | vrai | faux | faux | faux |
| Autre valeur | faux | faux | faux | vrai |

> [!METHODE]
> On peut calculer séparément les niveaux de COV et de CO₂ et retenir le maximum des deux. Le programme proposé teste directement si au moins l’une des mesures relève du niveau rouge, puis du niveau jaune. Avec 500 ppm de CO₂ et 49 ppb de COV, on obtient 2. Avec 450 ppm de CO₂ et 751 ppb de COV, on obtient 3.

> [!PIEGE]
> Le cadre de gauche comporte deux écritures séparées pour une paire de mesures. Pour un classement unique côté application, la carte arbitre d’abord entre les deux niveaux et encode le résultat dans un octet. En Python, `bytes([3])` produit le seul octet `0x03`. Attention, `bytes(3)` crée trois octets nuls et le caractère `"3"` a pour code ASCII `0x33`.

### QB.5

> [!INDICATION]
> Suivre le trajet prévu de l’octet depuis la carte de commande. Dans le DTS7, associer le sens du transfert avec les broches du schéma.

#### Solution

Sur le DRS3, dans le sens d’envoi de l’information vers le smartphone, le signal du DTS9 est observé entre **la sortie TX (broche 1) de la carte de commande** et **l’entrée RXD du module HC-05**. Le DTS7 identifie cette liaison filaire comme une **liaison série asynchrone UART**. Le tracé présente un bit de départ et un bit d’arrêt.

> [!METHODE]
> L’information part de l’émetteur de la carte et arrive au récepteur du HC-05. Le module utilise ensuite sa liaison radio pour joindre le smartphone. Le signal mesuré est sur le conducteur de la liaison UART.

### QB.6

> [!INDICATION]
> Délimiter d’abord le bit Start, les huit bits de données, puis les positions Parité et Stop.

> [!INDICATION]
> Observer le repère lsb du DTS9. Attribuer à chaque bit le poids qui correspond à son rang de transmission, puis retrouver la couleur dans le DTS8.

#### Solution

Dans le DTS9, le bit de départ est à 0. Viennent ensuite huit bits utiles du poids faible vers le poids fort, dans l’ordre **1, 1, 0, 0, 0, 0, 0, 0**. Le bit de parité et le bit d’arrêt valent 1.

En écriture binaire usuelle de poids fort à poids faible, la donnée est `00000011`.

$$v=2^0+2^1$$

$$\boxed{v=3}$$

Le DTS8 associe la valeur **3** à l’**émoji rouge**.

> [!METHODE]
> La lecture temporelle des bits va du poids faible au poids fort. Les deux premiers bits utiles pèsent donc 1 et 2. Le bit de parité à 1 s’ajoute aux deux bits de données à 1, ce qui est cohérent avec une parité impaire sur le tracé. On calcule la valeur à partir des huit bits du champ de données.

## Bilan

- **Thermique et énergie.** Repérer la forme du flux avant et après la conversion, puis relier le flux de conduction à la résistance de la paroi. Refaire le passage d’une puissance et d’une durée à des kWh, puis d’une consommation initiale à un pourcentage d’économie.
- **Commande.** Tester les bornes d’un algorigramme et retrouver les instants où une courbe franchit ces bornes. Pour la qualité de l’air, vérifier les cas aux seuils ainsi que les cas où les deux mesures donnent des niveaux différents.
- **Transmission.** Refaire les conversions hexadécimales octet par octet et séparer la durée d’une trame de son nombre de bits utiles. Pour juger l’efficience du parc, distinguer les données à traiter, les résultats renvoyés et le débit nécessaire en amont du serveur.
- **Choix technique.** Filtrer d’abord sur les exigences impératives. Comparer ensuite les candidats sur le critère qui reste à optimiser, par exemple l’empreinte totale à volume fixé pour le dissipateur, ou l’encombrement pour le capteur.
