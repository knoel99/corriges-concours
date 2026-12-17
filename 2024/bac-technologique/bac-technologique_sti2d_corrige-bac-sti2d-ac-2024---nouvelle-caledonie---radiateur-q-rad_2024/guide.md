# Bac technologique STI2D — Corrigé — Bac STI2D AC 2024 - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3a195f3211738424ca36fd19e028077c207fb153#diff-899e4e7d8d1306681831f887931bd67080e4760dc2e447063755dc8723978e98) |

## Présentation du sujet

Le Q.RAD installe dans les locaux à chauffer une partie des moyens de calcul d’un centre de données. Qui paie l’électricité ? Que devient la chaleur si le logement est mieux isolé ? La partie commune relie ces deux questions à la régulation des processeurs. La partie spécifique étudie un autre problème de confort dans le logement, la création d’un terrarium tropical séparé d’un bureau par une vitre.

L’épreuve dure **4 h** et comporte **28 questions**. Les deux parties sont indépendantes et se traitent sur des copies séparées. Tous les documents-réponses sont à rendre.

| Temps indicatif | Étude | Travail à prévoir |
|---|---|---|
| 2 h 30, 12 points | Partie commune, Q1.1 à Q2.11 | Comparer les appareils, compléter la chaîne de puissance, exploiter une simulation, une trame et des données de matériaux. |
| 1 h 30, 8 points | Architecture et Construction, QA.1 à QD.1 | Proposer une coupe, contrôler le plancher, dimensionner l’éclairage et vérifier le risque de condensation. |

Les lectures directes de Q1.3, Q2.1, QA.2 et QB.2 permettent d’avancer rapidement. Les points délicats sont le tracé entre les relevés de Q2.5 et le choix du point de rosée en QC.3. Réserver quelques minutes à la fin de chaque partie pour vérifier les unités et les tableaux.

## Partie commune — Le radiateur numérique Q.RAD, une solution de chauffage innovante

## Partie 1 — Quelle est l’innovation apportée par le système Q.RAD ?

**Rappel de cours.** Une fonction décrit ce que fait le système. Une solution technique désigne le composant qui assure cette fonction. Les diagrammes du DT1.3 décrivent les services rendus, ceux du DT1.4 permettent de suivre les échanges entre composants.

### Q1.1
> [!INDICATION]
> Suivre successivement la chaleur libérée par le calcul, le service rendu à l’occupant et les paiements entre les acteurs.

#### Solution

Dans un centre de données, il faut évacuer la chaleur émise par les processeurs. Le Q.RAD déplace les calculs dans des bâtiments qui ont besoin de cette chaleur. Le DT1.1 permet de répartir les bénéfices entre les trois piliers du développement durable.

| Pilier | Conséquence positive et justification |
|---|---|
| **Environnemental** | La chaleur des calculs remplace une partie du chauffage des locaux. On limite aussi le refroidissement des serveurs et le besoin de construire de nouveaux centres de données. |
| **Sociétal** | L’occupant bénéficie d’une chaleur douce et silencieuse. Il peut régler son confort sur l’écran ou à distance. |
| **Économique** | Les clients achètent de la puissance de calcul à un tarif compétitif. L’exploitant perçoit ces recettes et rembourse chaque mois l’électricité du Q.RAD à l’occupant. |

### Q1.2
> [!INDICATION]
> Pour chaque ligne du DR1.1, se placer du point de vue de l’occupant. Un prix plus élevé et une puissance de chauffe plus élevée ont-ils le même intérêt pour lui ?

> [!INDICATION]
> Pour comparer les surfaces, prendre le milieu de chaque intervalle fourni dans les DT1.1 et DT1.2.

#### Solution

Les deux documents donnent une plage de surfaces, sans répartition des logements. On utilise donc la moyenne des deux bornes.

$$
S_{\mathrm{moy}}=\frac{S_{\min}+S_{\max}}{2}
$$

Pour le Q.RAD, les bornes sont 14 et 27 m². Pour l’appareil à inertie sèche, elles sont 15 et 19 m².

$$
S_{\mathrm{Q.RAD}}=\frac{14+27}{2}\ \mathrm{m^2}
$$

$$
S_{\mathrm{inertie}}=\frac{15+19}{2}\ \mathrm{m^2}
$$

On place « + » du côté favorable, « − » du côté défavorable et « = » dans les deux cases en cas d’équivalence.

| Critère du DR1.1 | Radiateur numérique | Basse consommation |
|---|---|---|
| Puissance maximale disponible | − (500 W) | + (1 500 W) |
| Chaleur douce | = Oui | = Oui |
| Pilotage à distance | = Oui | = Oui, le plus souvent |
| Surface moyenne annoncée | + (20,5 m²) | − (17 m²) |
| Économies pour l’occupant | + Électricité remboursée | − Électricité à sa charge |
| Prix d’achat | − (4 000 €) | + (400 à 2 000 €) |

La ligne « Économies d’énergie » du DR1.1 est formulée « Économies pour le consommateur » dans le corrigé de référence. Les signes du tableau comparent le coût d’usage. Les données ne permettent pas de départager les appareils en kilowattheures pour les mêmes conditions de chauffe.

**Le Q.RAD chauffe en moyenne 3,5 m² de plus d’après les plages annoncées.** Il coûte plus cher à l’achat, mais l’occupant récupère le montant de l’électricité consommée. Le surcoût peut donc être amorti dans le temps. Pour déterminer une durée d’amortissement, il faudrait connaître la dépense annuelle évitée.

> [!PIEGE]
> La gratuité décrit la facture de l’usager. Pour comparer les énergies consommées, il faudrait mesurer des kilowattheures pour une même pièce, sur la même durée et avec la même consigne.

### Q1.3
> [!INDICATION]
> Dans le diagramme de blocs internes, partir de la pièce chauffée et remonter jusqu’au composant qui exécute les calculs.

#### Solution

La carte mère distribue l’énergie électrique. Le composant qui effectue les calculs s’échauffe. Un second composant, au contact du premier, offre une surface d’échange avec l’air de la pièce.

| Fonction à compléter sur le DR1.2 | Composant | Rôle |
|---|---|---|
| Convertir | **Processeur de la carte mère** | Transformer en chaleur l’énergie électrique qu’il consomme en calculant. |
| Transmettre | **Dissipateur** | Recevoir cette chaleur et la céder au local. |

### Q1.4
> [!INDICATION]
> Repérer les quatre flèches visées par les cases du DR1.2. À quelle frontière la puissance change-t-elle de nature ?

#### Solution

L’alimentation adapte la tension fournie par le réseau. La carte mère répartit ensuite la puissance entre les composants. Ces opérations conservent la nature électrique du flux. Le processeur cède au dissipateur l’énergie qu’il a dissipée sous forme de chaleur.

| Flèche, de gauche à droite | Nature du flux à inscrire |
|---|---|
| Réseau → alimenter | **Électrique** |
| Alimenter → distribuer | **Électrique** |
| Distribuer → convertir | **Électrique** |
| Convertir → transmettre | **Thermique** |

Du dissipateur à la pièce, le transfert est encore thermique.

> [!METHODE]
> Écrire les composants sous les blocs et les flux sur les liaisons. Une flèche issue de la chaîne d’information peut porter un ordre de commande, même lorsqu’elle aboutit à un bloc de puissance.

### Q1.5
> [!INDICATION]
> Identifier les deux utilisateurs du diagramme des cas d’utilisation. Préciser ce qui change pour chacun par rapport à un radiateur électrique classique.

#### Solution

L’occupant commande une température et l’entreprise cliente commande des calculs. Plus la pièce demande de chaleur, plus le système peut solliciter les processeurs. La vente des heures de calcul finance le remboursement du chauffage.

**On peut défendre la qualification d’innovation de rupture** en prenant pour référence le service proposé. Le même appareil fournit un calcul à distance à un client et du chauffage à un autre, avec un mode de financement commun.

La qualification **incrémentale** se justifie aussi si l’on considère l’évolution du radiateur électrique. L’utilisateur continue de régler une température et de recevoir une chaleur douce. L’appareil valorise désormais l’électricité consommée en effectuant un travail de calcul.

> [!METHODE]
> Une qualification d’innovation se défend en nommant la solution de départ, puis en décrivant précisément ce qui change pour l’utilisateur ou pour l’exploitant.

## Partie 2 — Quelle est l’optimisation technico-économique de la solution Q.RAD ?

L’utilisateur veut chauffer une pièce de 24 m² à 19,5 °C. L’exploitant veut vendre des calculs tout en limitant l’impact environnemental. On étudie d’abord les pertes thermiques et la commande, puis l’énergie mesurée et la fabrication du dissipateur.

**Rappel de cours.** Pour une paroi homogène, la résistance thermique augmente avec l’épaisseur et diminue avec la conductivité. En régulation, la consigne est la valeur visée. La commande dépend ici de l’écart entre cette consigne et la mesure.

### Q2.1
> [!INDICATION]
> Suivre dans le DT1.5 le bloc « Mur 2 », puis l’agrandissement de « Conduction 1 ». Utiliser les unités à droite des cases pour reconnaître les grandeurs.

#### Solution

Le modèle sépare la convection à la surface et la conduction dans les matériaux. Dans la première couche du mur, la chaleur traverse du béton. La première case contient un produit de deux longueurs, la deuxième mesure la distance traversée et la troisième caractérise le matériau.

| Paramètre | Variable du modèle | Unité |
|---|---|---|
| **Surface du mur** | `long_mur*haut_mur` | m² |
| **Épaisseur du béton** | `larg_beton` | m |
| **Conductivité thermique du béton** | `coef_cond_beton` | W/(m·K) |

### Q2.2
> [!INDICATION]
> Le schéma distingue la fenêtre et la porte vitrée. Ne retenir que les dimensions qui appartiennent à la branche étudiée.

#### Solution

La première case du DR1.3 demande l’aire d’une face de la fenêtre. Sur le DT1.6, la hauteur vaut 1,1 m et la largeur 1,7 m.

$$
S_{\mathrm f}=h_{\mathrm f}\,l_{\mathrm f}
$$

$$
S_{\mathrm f}=1{,}1\times1{,}7\ \mathrm{m^2}
$$

$$
\boxed{S_{\mathrm f}=1{,}87\ \mathrm{m^2}}
$$

La branche du double vitrage a deux blocs de conduction. Le premier représente une vitre, d’où **une épaisseur de 0,04 m**. La conductivité `coef_cond` est déjà renseignée.

> [!PIEGE]
> Chaque vitre est traversée sur toute sa surface. Doubler la surface ou additionner les épaisseurs dans le premier bloc reviendrait à modifier le modèle.

### Q2.3
> [!INDICATION]
> Sur le DT1.7, comparer les amplitudes des courbes sur la journée. Examiner ensuite les heures où l’air intérieur est le plus écarté de la consigne.

> [!INDICATION]
> Écrire la loi de conduction à travers une vitre plane. Faire varier un seul paramètre à la fois, pour une même différence de température.

#### Solution

**Suivi de la consigne.** Vers 6 h, la température extérieure descend aux environs de 3 à 4 °C. Entre 15 h et 17 h, elle approche 20 °C. La consigne est annoncée à 19,5 °C dans l’énoncé et représentée vers 19 °C sur le DT1.7. L’intérieur reste entre 18 et 20 °C environ. Il est un peu plus frais que la consigne tracée le matin et la dépasse légèrement l’après-midi. La régulation atténue donc fortement l’influence des variations extérieures.

**Réduction des déperditions.** La puissance thermique perdue par conduction, en watts, dépend de l’écart de température entre les faces.

$$
\Phi=\frac{\lambda S}{e}\,\lvert\Delta T\rvert
$$

| Paramètre du DR1.3 | Sens demandé | Effet sur le flux traversant la vitre |
|---|---|---|
| Conductivité thermique $\lambda$ | **−** | À dimensions identiques, une conductivité plus faible réduit le transfert. |
| Épaisseur $e$ | **+** | Le trajet dans le matériau est plus long, ce qui augmente la résistance. |
| Surface $S$ | **−** | Moins de surface participe à l’échange. |

> [!METHODE]
> Pour vérifier les signes, imaginer que l’épaisseur double. À températures de faces fixées, le flux est divisé par deux. Si la surface double, il est multiplié par deux.

### Q2.4
> [!INDICATION]
> Commencer par le losange déjà rempli. Sur sa branche « non », quelle plage d’écarts reste-t-il à examiner ?

> [!INDICATION]
> Parcourir les seuils du plus élevé au plus faible. Tester aussi une valeur exactement égale à chaque seuil.

#### Solution

Après lecture de la température ambiante $\theta_a$ et de la consigne $\theta_c$, l’algorigramme du DR1.4 calcule

$$
\varepsilon=\theta_c-\theta_a.
$$

Le test suivant n’est atteint que si la réponse au test précédent est « non ». Il suffit donc d’écrire une borne par losange.

| Test effectué dans l’ordre | Branche « oui » | Branche « non » |
|---|---|---|
| $\varepsilon>2\,^\circ\mathrm C$ | $F_u=F_{\max}$ | Passer au deuxième test |
| $\varepsilon>1\,^\circ\mathrm C$ | $F_u=0{,}8F_{\max}$ | Passer au troisième test |
| $\varepsilon>0{,}5\,^\circ\mathrm C$ | $F_u=0{,}6F_{\max}$ | $F_u=0{,}4F_{\max}$ |

Chaque branche qui fixe la fréquence rejoint la fin du cycle. Le coefficient 1 est déjà fourni sur le DR1.4. Il reste à inscrire **0,8, 0,6 et 0,4** de gauche à droite.

À exactement 2 °C d’écart, le premier test échoue et le deuxième réussit. On obtient 80 %. À 1 °C, on obtient 60 %. À 0,5 °C, les trois tests échouent et on obtient 40 %.

> [!PIEGE]
> Conserver le signe de l’écart. Une pièce plus chaude que la consigne conduit au dernier palier, même si l’écart est grand en valeur absolue.

### Q2.5
> [!INDICATION]
> Dans le DR1.5, distinguer les sauts de la consigne et l’évolution progressive de l’ambiance. Reporter les neuf couples de températures avant de calculer les écarts.

> [!INDICATION]
> Pour tracer le chronogramme, chercher à quelles températures ambiantes les seuils sont franchis sous consigne constante. Deux colonnes successives peuvent encadrer plusieurs changements.

#### Solution

À 6 h 45, la consigne passe à 19,5 °C alors que la pièce est encore à 16,3 °C. L’écart positif de 3,2 °C impose le maximum. À 9 h, le retour à 16,5 °C de consigne donne un écart de −3,2 °C et le palier minimal.

| Heure | Consigne (°C) | Ambiance (°C) | Écart (°C) | Fréquence en % du maximum |
|---|---:|---:|---:|---:|
| 6 h 15 | 16,5 | 16,3 | 0,2 | 40 |
| 6 h 45 | 19,5 | 16,3 | 3,2 | 100 |
| 7 h 15 | 19,5 | 17,3 | 2,2 | 100 |
| 7 h 45 | 19,5 | 18,5 | 1,0 | 60 |
| 8 h | 19,5 | 19,0 | 0,5 | 40 |
| 8 h 30 | 19,5 | 19,5 | 0,0 | 40 |
| 9 h | 16,5 | 19,7 | −3,2 | 40 |
| 9 h 30 | 16,5 | 19,2 | −2,7 | 40 |
| 10 h 30 | 16,5 | 17,5 | −1,0 | 40 |

Pour trouver l’heure d’une transition, on transforme la définition de l’écart.

$$
\theta_{a,\mathrm{seuil}}=\theta_c-\varepsilon_{\mathrm{seuil}}
$$

Sous la consigne de 19,5 °C, le premier changement à la baisse intervient quand l’ambiance atteint 17,5 °C. La courbe franchit cette valeur peu après 7 h 15, vers 7 h 20. Le passage par 18,5 °C vers 7 h 45 fait descendre la fréquence à 60 %. À 19 °C, vers 8 h, elle revient à 40 %.

```text
100 %          ┌──────┐
 80 %          │      └────┐
 60 %          │           └──┐
 40 % ─────────┘              └────────────────────────────────────
      6 h   6 h 45    │    │  8 h                              11 h
                   7 h 20  │
                        7 h 45
```

Le tracé indique les horaires approximatifs des changements de palier. **Le niveau de 40 % domine**, avec environ 45 minutes en début de matinée et 3 h de 8 h à 11 h.

> [!METHODE]
> Le tableau donne des valeurs à des instants choisis. Pour comparer les durées, mesurer la largeur des paliers sur l’axe du temps. Ici, aucun des neuf relevés ne tombe dans le palier à 80 %.

### Q2.6
> [!INDICATION]
> Distinguer la durée de projection du film et le temps de calcul demandé à un radiateur. Choisir l’unité de puissance qui donnera directement des kilowattheures.

> [!INDICATION]
> Chercher combien de consommations journalières représentent les besoins du calcul complet.

#### Solution

**Énergie pour un radiateur.** Les 5 000 h concernent déjà le radiateur entier, équipé de quatre processeurs. Les 1 h 38 du film concernent le spectateur. On convertit 425 W en 0,425 kW.

$$
E=P_{\mathrm{moy}}\,t
$$

$$
E=0{,}425\times5\,000\ \mathrm{kWh}
$$

$$
\boxed{E=2\,125\ \mathrm{kWh}}
$$

**Durée avec le budget quotidien du sujet.** Le nombre de jours s’obtient en divisant ce besoin par les 10 kWh consommés en moyenne par jour.

$$
N=\frac{E}{E_{\mathrm{jour}}}
$$

$$
N=\frac{2\,125}{10}\ \text{jours}
$$

Le calcul demande **212,5 jours**. Il reste une demi-journée après 212 jours complets, donc le film est terminé **le 213e jour**.

> [!METHODE]
> On peut contrôler l’ordre de grandeur en imaginant le radiateur actif sans interruption. Une puissance de 0,425 kW pendant 24 h représente 10,2 kWh. À ce rythme, 5 000 h durent 208 jours et 8 h. L’écart avec les 212,5 jours provient des deux moyennes journalières.

### Q2.7
> [!INDICATION]
> Compter les combinaisons possibles des bits du dernier octet. Repérer les deux combinaisons qui ont un sens particulier pour le réseau.

> [!INDICATION]
> Pour l’adresse source, prendre la première ligne du DT1.8 et convertir chaque paire de chiffres séparément.

#### Solution

**Capacité du réseau.** Les trois premiers octets sont fixes. Le dernier contient huit bits, chacun pouvant prendre deux valeurs. Sur les 256 combinaisons, deux ont une fonction réservée.

- `192.168.23.0` identifie le réseau.
- `192.168.23.255` est l’adresse de diffusion à tous les hôtes du réseau.

$$
N_{\text{hôtes}}=2^8-2
$$

Les derniers octets utilisables vont de 1 à 254. **Les 240 radiateurs peuvent tous être adressés**, avec 14 adresses disponibles pour d’autres équipements.

**Décodage de la source.** Dans l’écriture hexadécimale d’un octet, le chiffre de gauche compte les groupes de 16 et celui de droite les unités. Les lettres A et C valent respectivement 10 et 12.

| Octet source du DT1.8 | Calcul en base dix | Valeur |
|---|---|---:|
| `C0` | $12\times16+0$ | 192 |
| `A8` | $10\times16+8$ | 168 |
| `00` | $0\times16+0$ | 0 |
| `16` | $1\times16+6$ | 22 |

On lit donc **`192.168.0.22`**. La trame d’exemple ne porte pas le préfixe `192.168.23` du parc. Les deux calculs répondent à des questions distinctes.

> [!PIEGE]
> L’octet `16` est écrit en base seize. Le recopier comme le nombre décimal 16 modifierait l’adresse. De même, on doit conserver l’octet `00` entre les deuxième et quatrième octets.

### Q2.8
> [!INDICATION]
> Repérer la ligne du compteur d’impulsions du wattmètre dans le DT1.8. Séparer l’en-tête du bloc et les données qu’il annonce.

> [!INDICATION]
> Convertir le compteur comme un seul entier. Pour le pourcentage de gain, choisir comme référence la consommation avant travaux.

#### Solution

Le bloc `07 04` annonce quatre octets. L’information mesurée est **`00 00 07 62`**, que l’on peut abréger en `07 62` puisque les deux premiers octets sont nuls.

Chaque rang hexadécimal vaut seize fois le rang situé à sa droite.

$$
n=7\times16^2+6\times16+2
$$

$$
n=1\,890\ \text{impulsions}
$$

Le compteur donne 300 impulsions pour 1 kWh. En divisant le comptage journalier par ce coefficient $k$, on obtient l’énergie du jour.

$$
E_1=\frac{n}{k}
$$

$$
E_1=\frac{1\,890}{300}\ \mathrm{kWh}
$$

$$
\boxed{E_1=6{,}3\ \mathrm{kWh}}
$$

Avec une consommation initiale de 10 kWh par jour, on économise 3,7 kWh par jour. Le gain exprimé en pourcentage vaut

$$
G=\frac{E_0-E_1}{E_0}\times100
$$

$$
G=\frac{10-6{,}3}{10}\times100
$$

**Les nouvelles fenêtres réduisent la consommation du radiateur de 37 %.**

> [!METHODE]
> En Q2.7, chaque octet devient un nombre de l’adresse. Ici, les quatre octets forment la mesure d’un seul compteur. Le sens du champ indique comment regrouper les chiffres.

### Q2.9
> [!INDICATION]
> Sur le diagramme d’Ashby, repérer les unités des axes. Pour chaque exigence, déterminer de quel côté de la valeur limite chercher les matériaux.

#### Solution

La conductivité figure en ordonnée. La condition « au moins 100 W/(m·K) » conserve les matériaux situés sur l’horizontale 100 ou au-dessus. Le prix figure en abscisse. La condition « moins de 10 €/kg » conserve la zone strictement à gauche de la verticale 10.

Les domaines des familles sont peu lisibles sur le diagramme fourni. Le corrigé de référence retient des **alliages d’aluminium, de cuivre et de magnésium**. L’or et l’argent, très conducteurs, sont trop chers pour ce cahier des charges.

> [!PIEGE]
> Les axes sont logarithmiques. Une graduation principale correspond à une multiplication par dix. La position du texte d’une étiquette ne fournit pas à elle seule le prix exact d’un alliage.

### Q2.10
> [!INDICATION]
> Les dissipateurs ont le même volume. Examiner l’unité de l’empreinte fournie dans le DT1.10 pour savoir quelle grandeur intermédiaire calculer.

#### Solution

Pour un volume $V$ et une masse volumique $\rho$, la masse de métal est

$$
m=\rho V.
$$

Chaque kilogramme d’alliage a une empreinte $c$ donnée en kilogrammes de CO₂ par kilogramme d’alliage. L’empreinte du dissipateur entier vaut donc

$$
B=m\,c.
$$

Par exemple, pour l’aluminium, on obtient d’abord la masse en utilisant directement les décimètres cubes du tableau.

$$
m_{\mathrm{Al}}=2{,}7\times2{,}5\ \mathrm{kg}
$$

La pièce de 6,75 kg donne alors

$$
B_{\mathrm{Al}}=6{,}75\times12{,}5\ \mathrm{kg\ de\ CO_2}.
$$

La même opération pour les trois matériaux donne les résultats suivants, arrondis au centième de kilogramme de CO₂.

| Alliage | Volume (dm³) | Masse volumique (kg/dm³) | Masse (kg) | Empreinte (kg de CO₂/kg) | Bilan (kg de CO₂) |
|---|---:|---:|---:|---:|---:|
| Aluminium | 2,5 | 2,7 | 6,75 | 12,5 | **84,38** |
| Cuivre | 2,5 | 8,9 | 22,25 | 5,3 | 117,93 |
| Magnésium | 2,5 | 1,8 | 4,50 | 23,5 | 105,75 |

**L’alliage d’aluminium est le meilleur choix pour le dissipateur de 2,5 dm³.** Le cuivre émet moins par kilogramme, mais sa masse de 22,25 kg pénalise le bilan de la pièce. Le magnésium est le plus léger, mais son empreinte par kilogramme est élevée.

### Q2.11
> [!INDICATION]
> Comment l’isolation modifie-t-elle la commande des processeurs ? Que facture l’exploitant à ses clients ?

#### Solution

Le relevé précédent montre que la consommation quotidienne baisse lorsque l’isolation s’améliore. La pièce perd moins de chaleur, l’écart à la consigne reste plus souvent faible et le système sollicite moins les processeurs.

- **Logement neuf bien isolé.** La faible demande de chaleur limite le volume de calcul vendable. L’investissement initial est plus difficile à amortir pour l’exploitant.
- **Logement ancien moins isolé.** Les besoins de chauffage plus fréquents permettent de valoriser davantage de calculs, à condition que la puissance installée suffise pour assurer le confort.
- **Autres bâtiments.** Les piscines couvertes et les ateliers demandant régulièrement de la chaleur offrent des débouchés pour l’énergie dégagée. Des bâtiments scolaires peuvent aussi en bénéficier pendant la période de chauffe.

**L’intérêt économique augmente lorsque les heures de calcul coïncident avec un besoin de chaleur.** Pour l’occupant et le bâtiment, l’isolation conserve son intérêt puisqu’elle réduit la dépense énergétique.

## Partie spécifique — Architecture et Construction · Confort de l’habitat

Le terrarium occupe une partie du plancher d’un logement. La coupe sert à définir la charge ajoutée et la hauteur disponible pour les lampes. La température et l’humidité de l’air permettent ensuite de vérifier le comportement de la cloison en verre.

## Partie A — Comment mettre en œuvre et étudier la structure du terrarium ?

**Rappel de cours.** La masse d’une couche peut être indiquée par mètre carré ou par mètre cube. Le poids est une force. Pour le plancher, deux vérifications distinctes s’imposent, celle de la déformation, mesurée par la flèche, et celle de la contrainte de flexion.

### QA.1
> [!INDICATION]
> Chercher dans le DTS2.2 la végétation décrite dans la mise en situation. Repérer ensuite l’épaisseur de substrat utilisée pour le calcul des charges.

> [!INDICATION]
> En partant du plancher, situer l’étanchéité par rapport au drainage. Calculer la hauteur qui reste disponible sous le sommet du muret.

#### Solution

La coupe A-A du DTS2.1 montre un muret de 50 cm. Pour les vivaces sauvages, le DTS2.2 autorise 12 à 18 cm de substrat. On choisit **18 cm**, valeur du DRS2.2, et on conserve l’isolant de 10 cm prévu dans la question.

Les billes d’argile occupent 5 cm et l’épaisseur de la membrane est négligeable. En remplissant jusqu’en haut du muret, la couche végétale mesure donc

$$
e_{\text{vég}}=H-e_{\mathrm{isolant}}-e_{\mathrm{billes}}-e_{\mathrm{substrat}}
$$

$$
e_{\text{vég}}=(50-10-5-18)\ \mathrm{cm}
$$

$$
\boxed{e_{\text{vég}}=17\ \mathrm{cm}}
$$

La coupe suivante donne l’ordre à reporter sur le DRS2.1.

```text
Sommet du muret                         50 cm
│ Couche végétale                       17 cm │
│ Substrat pour vivaces sauvages        18 cm │
│ Billes d’argile pour le drainage       5 cm │
└── Membrane d’étanchéité, épaisseur négligée ┘
  Isolant thermique                     10 cm
──────────────── Plancher existant ────────────
```

La membrane passe sous le drainage et remonte contre les bords pour protéger l’isolant et le plancher. Les billes drainent l’eau sous le substrat.

> [!METHODE]
> Vérifier le cumul des épaisseurs. Avec les 10 cm d’isolant et les 5 cm de drainage, il reste 35 cm à répartir entre substrat et couche végétale. Les extrêmes de 12 et 18 cm de substrat laissent respectivement 23 et 17 cm de couche végétale si l’on remplit jusqu’au muret.

### QA.2
> [!INDICATION]
> Sur le plan du DTS2.1, suivre les lignes de cote jusqu’aux faces intérieures. Comparer les deux cotes verticales de 2,80 m et 2,73 m.

#### Solution

Le plan cote directement les deux dimensions du sol à l’intérieur du terrarium, **2,30 m et 2,73 m**. La cote voisine de 2,80 m s’étend au-delà de la face intérieure.

$$
S=L\,l
$$

$$
S=2{,}30\times2{,}73\ \mathrm{m^2}
$$

$$
\boxed{S=6{,}279\ \mathrm{m^2}}
$$

On peut afficher **6,28 m²** dans la cinquième colonne du DRS2.2, en conservant 6,279 m² pour le calcul des masses.

### QA.3
> [!INDICATION]
> Relever les unités des deux colonnes de masses du DRS2.2. Quel produit donnera des kilogrammes dans chaque cas ?

> [!INDICATION]
> Calculer d’abord la masse de chaque couche sur un mètre carré, puis sur toute la surface. Convertir les poids en kilonewtons en fin de calcul.

#### Solution

Les 250 kg/m² de la couche végétale incluent déjà toute son épaisseur. On multiplie cette masse surfacique par l’aire.

$$
m_{\text{vég}}=\mu S
$$

Pour une couche dont la masse volumique est indiquée en kg/m³, le volume est le produit de l’épaisseur en mètres par la surface. On obtient ainsi

$$
m=\rho eS.
$$

Le substrat apporte 252 kg/m², les billes 15 kg/m² et l’isolant 2 kg/m². La masse totale sur un mètre carré est donc de 519 kg. La membrane est négligée.

On prend $g=10\ \mathrm{N/kg}$, valeur arrondie utilisée pour les poids du dossier. Le produit de la masse en kilogrammes par $g$ donne des newtons. On le divise par 1 000 pour remplir la dernière colonne.

$$
P_{\mathrm{(kN)}}=\frac{m_{\mathrm{(kg)}}\,g}{1\,000}
$$

| Élément du DRS2.2 | Calcul de la masse (kg) | Masse (kg) | Poids (kN) |
|---|---|---:|---:|
| Couche végétale | $250\times6{,}279$ | 1 569,750 | 15,698 |
| Substrat | $1\,400\times0{,}18\times6{,}279$ | 1 582,308 | 15,823 |
| Billes d’argile | $300\times0{,}05\times6{,}279$ | 94,185 | 0,942 |
| Membrane | Masse négligée | — | — |
| Isolant | $20\times0{,}10\times6{,}279$ | 12,558 | 0,126 |
| **Total avant arrondi des poids** | | **3 258,801** | **32,588** |

**Le sol du terrarium pèse environ 32,6 kN.** On retrouve la masse totale en multipliant directement les 519 kg/m² par 6,279 m².

> [!PIEGE]
> Multiplier la masse surfacique de la couche végétale par une épaisseur donnerait une unité erronée. Pour éviter de cumuler les arrondis, calculer le poids total à partir de la masse totale non arrondie.

### QA.4
> [!INDICATION]
> Sur chaque déformée du DTS2.3, relever l’ordonnée du point le plus bas et son unité. Distinguer ce déplacement de l’abscisse du point.

> [!INDICATION]
> Pour appliquer la limite de flèche, utiliser la portée entière du plancher dans la direction étudiée.

#### Solution

Le plancher porte sur ses quatre côtés. Le DTS2.3 indique que la grande portée $l_y$ est la plus sollicitée. Elle mesure 6 m. La petite portée $l_x$ mesure 4 m. Pour obtenir les flèches admissibles en millimètres, on utilise les longueurs en millimètres.

$$
f_{\mathrm{adm}}=\frac{L}{200}
$$

$$
f_{\mathrm{adm},x}=\frac{4\,000}{200}\ \mathrm{mm}
$$

$$
f_{\mathrm{adm},y}=\frac{6\,000}{200}\ \mathrm{mm}
$$

Sur la grande portée, le déplacement vertical minimal passe de $-8{,}601\times10^{-3}\ \mathrm m$ à $-1{,}394\times10^{-2}\ \mathrm m$ avec le terrarium. Le signe indique une déformation vers le bas. Le DRS2.3 demande l’amplitude en millimètres et fournit déjà les flèches de la petite portée.

| Portée du DRS2.3 | Flèche sans terrarium (mm) | Flèche avec terrarium (mm) | Flèche admissible (mm) |
|---|---:|---:|---:|
| Petite $l_x$ | 0,550 | 1,097 | 20 |
| Grande $l_y$ | 8,601 | 13,940 | 30 |

Sur la grande portée, la flèche maximale atteint **13,94 mm**, à environ 3,08 m de l’appui gauche. Elle reste inférieure à la limite de 30 mm. La petite portée reste aussi sous sa limite de 20 mm. **Le critère de déformation est vérifié.**

> [!PIEGE]
> La seconde simulation inclut déjà le chargement du terrarium et de la cloison. La valeur à comparer à la limite est la flèche totale sous charge. La différence entre les deux simulations indique seulement le supplément de flèche.

### QA.5
> [!INDICATION]
> Lire les deux extrémités de la légende de chaque carte de contraintes. Conserver la plus grande valeur absolue.

#### Solution

La flexion comprime une face et tend l’autre. Les signes des contraintes sont donc opposés. Sur les cartes du DTS2.3, les extrêmes de la grande portée vont de −8,14 à +8,14 MPa sans terrarium et de −14,03 à +14,03 MPa avec terrarium. Les contraintes maximales de la petite portée sont déjà données dans le DRS2.3.

| Portée du DRS2.3 | Sans terrarium (MPa) | Avec terrarium (MPa) | Limite (MPa) |
|---|---:|---:|---:|
| Petite $l_x$ | 1,20 | 2,40 | 15 |
| Grande $l_y$ | 8,14 | 14,03 | 15 |

La marge la plus faible se trouve sur la grande portée avec terrarium.

$$
\Delta\sigma=\sigma_{\mathrm{adm}}-\lvert\sigma\rvert_{\max}
$$

$$
\Delta\sigma=(15-14{,}03)\ \mathrm{MPa}
$$

**La contrainte maximale de 14,03 MPa laisse une marge de 0,97 MPa.** Les deux portées vérifient le critère de résistance du sujet.

## Partie B — Comment calculer la consommation d’énergie en fonction des lampes utilisées dans le logement ?

**Rappel de cours.** Le lumen mesure un flux lumineux. Le lux mesure l’éclairement reçu sur une surface, à raison d’un lumen par mètre carré. Le watt indique la puissance électrique absorbée par une lampe.

### QB.1
> [!INDICATION]
> Partir de la température du point froid donnée dans la mise en situation. Retrouver la ligne correspondante du DTS2.4 et lire les deux autres colonnes.

> [!INDICATION]
> Estimer le flux nécessaire sur toute la surface. Comparer ce flux à celui d’une lampe, puis choisir un nombre entier qui assure le minimum requis.

#### Solution

Le point froid doit être à 27 °C. Sur la ligne correspondante du DTS2.4, on lit **1 600 lx à 135 cm de la lampe**.

Dans le modèle simplifié, tout le flux lumineux atteint la surface utile et s’y répartit uniformément. L’éclairement moyen est le quotient du flux reçu par la surface. Le flux à fournir est donc

$$
\Phi_{\text{nécessaire}}=E_{\mathrm{lum}}S
$$

$$
\Phi_{\text{nécessaire}}=1\,600\times6{,}279\ \mathrm{lm}
$$

$$
\Phi_{\text{nécessaire}}=10\,046{,}4\ \mathrm{lm}.
$$

La fiche annonce 4 327 lm par lampe. On évalue le nombre théorique de lampes par

$$
n=\frac{\Phi_{\text{nécessaire}}}{\Phi_{\mathrm{lampe}}}
$$

$$
n=\frac{10\,046{,}4}{4\,327}
$$

Le quotient est voisin de 2,32. Deux lampes ne donnent que 8 654 lm. Trois lampes fournissent 12 981 lm. **Le minimum calculé est donc de trois lampes.**

> [!METHODE]
> Quand une quantité doit couvrir un besoin minimal, prendre l’entier supérieur. Le contrôle par les deux entiers voisins permet de justifier le choix.

### QB.2
> [!INDICATION]
> Décomposer la hauteur sous plafond en trois distances verticales, en plaçant le point froid au niveau du sol aménagé.

#### Solution

La coupe A-A indique une hauteur intérieure de 2,50 m. Le sol du terrarium occupe les 0,50 m du bas. Il reste donc 2,00 m entre ce sol et le plafond. La lampe doit se trouver à 1,35 m au-dessus du point froid.

$$
d=H_{\text{pièce}}-h_{\mathrm{sol}}-d_{\text{lampe-animal}}
$$

$$
d=(2{,}50-0{,}50-1{,}35)\ \mathrm m
$$

$$
\boxed{d=0{,}65\ \mathrm m}
$$

**La lampe est à suspendre à 65 cm sous le plafond.** Elle se trouve ainsi à 1,85 m au-dessus du plancher du logement.

### QB.3
> [!INDICATION]
> Relire le nombre d’appareils choisi par le propriétaire. Dans la fiche technique, distinguer la puissance électrique du flux lumineux et de l’efficacité lumineuse.

> [!INDICATION]
> Compter les heures de fonctionnement sur 365 jours. Vérifier l’unité du tarif avant de calculer le coût.

#### Solution

Le propriétaire retient **cinq lampes**. La ligne « Power Consumption » donne 38,4 W par lampe. La puissance totale est

$$
P_{\mathrm{tot}}=N\,P_{\mathrm{lampe}}
$$

$$
P_{\mathrm{tot}}=5\times38{,}4\ \mathrm W
$$

L’installation absorbe 192 W. À raison de 24 h par jour pendant 365 jours, la durée annuelle est de 8 760 h.

$$
E_{\mathrm{an}}=P_{\mathrm{tot}}\,t_{\mathrm{an}}
$$

$$
E_{\mathrm{an}}=192\times8\,760\ \mathrm{Wh}
$$

On obtient **1 681 920 Wh par an**. La division par 1 000 donne **1 681,92 kWh par an**. On applique le prix de 0,1765 € par kilowattheure à cette dernière valeur.

$$
C_{\mathrm{an}}=E_{\mathrm{an}}\,p_{\mathrm{kWh}}
$$

$$
C_{\mathrm{an}}=1\,681{,}92\times0{,}1765\ \text{euros}
$$

$$
\boxed{C_{\mathrm{an}}\approx 296{,}86\ \text{euros}}
$$

> [!PIEGE]
> Le propriétaire a choisi plus de lampes que le minimum calculé en QB.1. Garder les décimales des kilowattheures jusqu’à l’arrondi du coût au centime.

## Partie C — Comment déterminer s’il y a de la condensation sur les parois du logement ?

**Rappel de cours.** Le point de rosée est la température à laquelle un air refroidi à teneur en vapeur constante atteint la saturation. Pour vérifier une paroi séparant deux locaux, chaque face doit être étudiée avec l’air qui la touche.

### QC.1
> [!INDICATION]
> Reprendre la température moyenne du terrarium et son humidité relative. Observer la direction suivie dans l’exemple de lecture du DRS2.4.

#### Solution

On utilise l’air du terrarium à **30 °C et 80 % d’humidité relative**. Les températures locales du point chaud et du point froid servaient au dimensionnement des lampes.

1. Suivre sur le diagramme l’isotherme de 30 °C jusqu’à la courbe de 80 % d’humidité relative.
2. À partir de cette intersection, descendre verticalement jusqu’à la courbe de 100 %. L’abscisse reste constante, car l’air conserve sa teneur en vapeur jusqu’à saturation.
3. Suivre l’isotherme passant par ce dernier point jusqu’à l’échelle des températures à gauche.

La lecture graphique donne

$$
\boxed{T_{\text{rosée, terrarium}}\approx 26\,^\circ\mathrm C}.
$$

### QC.2
> [!INDICATION]
> Sur le schéma du DRS2.5, suivre le trajet de la chaleur d’un air ambiant à l’autre et compter les résistances successives.

> [!INDICATION]
> Pour trouver les deux températures de surface, partir une fois de l’air chaud et une fois de l’air froid. Vérifier le signe de chaque variation.

#### Solution

**Résistances.** La ligne « Résistance (R) » du DTS2.5 donne directement la valeur du verre. On ajoute une résistance d’échange superficiel sur chacune des deux faces.

| Élément traversé | Résistance en m²·K/W |
|---|---:|
| Surface côté terrarium | 0,13 |
| Verre | 0,0455 |
| Surface côté bureau | 0,13 |
| **Total** | **0,3055** |

**Densité de flux de chaleur.** En régime permanent, la même puissance par unité de surface traverse les trois résistances en série. On oriente le transfert du terrarium vers le bureau. La différence de 11 °C correspond à un écart de 11 K.

$$
R_{\mathrm{tot}}=R_{\mathrm{si}}+R_{\mathrm{verre}}+R_{\mathrm{se}}
$$

$$
\varphi=\frac{T_{\mathrm{terrarium}}-T_{\mathrm{bureau}}}{R_{\mathrm{tot}}}
$$

$$
\varphi=\frac{30-19}{0{,}3055}\ \mathrm{W/m^2}
$$

$$
\boxed{\varphi\approx 36{,}01\ \mathrm{W/m^2}}
$$

**Températures de surface.** La chute de température à travers une résistance est le produit de cette résistance par la densité de flux. Depuis le terrarium, on suit le sens du transfert. La température diminue.

$$
T_1=T_{\mathrm{terrarium}}-R_{\mathrm{si}}\varphi
$$

$$
T_1\approx (30-0{,}13\times36{,}01)\,^\circ\mathrm C
$$

Depuis le bureau, on remonte le flux vers le verre. La température augmente.

$$
T_2=T_{\mathrm{bureau}}+R_{\mathrm{se}}\varphi
$$

$$
T_2\approx (19+0{,}13\times36{,}01)\,^\circ\mathrm C
$$

Les quatre températures du DRS2.5 se rangent alors dans le sens du transfert.

| Position sur le DRS2.5 | Température |
|---|---:|
| Air du terrarium | 30 °C |
| Verre côté terrarium | **25,3 °C** |
| Verre côté bureau | **23,7 °C** |
| Air du bureau | 19 °C |

> [!METHODE]
> Vérifier la chute de température dans le verre en multipliant 0,0455 par 36,01. On trouve environ 1,64 K, cohérent avec la différence entre les températures de surface avant arrondi.

### QC.3
> [!INDICATION]
> À quel local appartient l’air étudié en QC.1 ? Pour chaque face, chercher si l’air au contact du verre peut se refroidir jusqu’à sa température de saturation.

#### Solution

**Face côté terrarium.** Le verre à 25,3 °C est environ 0,7 °C sous le point de rosée de l’air tropical. En se refroidissant au contact du verre, cet air atteint la saturation. Une partie de sa vapeur d’eau peut se liquéfier. **Il y a donc un risque de condensation sur cette face.**

**Face côté bureau.** On ignore l’humidité relative du bureau, mais le point de rosée d’un air non sursaturé ne peut pas dépasser sa température. Il vaut donc au plus 19 °C. La surface du verre à 23,7 °C réchauffe cet air à son contact. **Il n’y a pas de risque de condensation côté bureau dans ce modèle.**

> [!PIEGE]
> Le seuil de 26 °C appartient à l’air du terrarium. L’employer sur les deux faces reviendrait à attribuer au bureau la même teneur en vapeur. La face la plus froide du vitrage n’est donc pas nécessairement celle où apparaît la buée.

## Partie D — Conclusion

### QD.1
> [!INDICATION]
> Distinguer les résultats de la vérification mécanique, le choix d’éclairage, sa dépense annuelle et la condition de confort liée au vitrage. Quel résultat détermine la réserve à émettre ?

#### Solution

**La structure satisfait aux critères du sujet.** Sous la charge étudiée, la grande portée présente une flèche de 13,94 mm pour 30 mm admissibles et une contrainte de 14,03 MPa pour 15 MPa admissibles. La petite portée satisfait aussi aux deux critères.

**L’éclairage peut couvrir le besoin calculé.** Le minimum est de trois lampes suspendues à 65 cm du plafond. Pour les cinq lampes que le propriétaire a retenues, le fonctionnement continu coûte **296,86 € par an**, soit environ 300 €.

**Le projet reste conditionné au traitement du risque de condensation.** La face du verre côté terrarium descend à 25,3 °C, en dessous du point de rosée voisin de 26 °C. Une cloison plus isolante réduirait le flux de chaleur et donc la chute de température entre l’air tropical et la surface. Il faudrait vérifier avec le nouveau vitrage que cette face reste au-dessus du point de rosée. La dépense annuelle chiffrée concerne uniquement l’électricité des lampes.

## Bilan

| Pour vérifier… | Réflexe à retenir |
|---|---|
| Une régulation par paliers | Calculer un écart signé, essayer les valeurs aux seuils et repérer les changements entre deux relevés. |
| Une consommation | Associer une puissance à sa durée. Comparer le gain à la consommation initiale. |
| Un choix de matériau | Sélectionner les familles compatibles puis comparer les pièces au volume imposé. |
| Un plancher chargé | Distinguer masse, poids, déplacement et contrainte. Comparer chacun des deux maxima à sa propre limite. |
| Un éclairage | Passer des lux aux lumens pour le nombre de lampes, puis des watts aux kilowattheures pour le coût. |
| Une paroi vitrée | Calculer les deux températures de surface et associer chaque face au point de rosée du local correspondant. |

Le dernier contrôle est décisif ici. Même si le plancher et l’éclairage conviennent, **l’air humide peut condenser sur la face du vitrage côté terrarium**.
