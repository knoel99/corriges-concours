# Bac technologique STI2D — Corrigé — bac STI2D 2I2D SIN 2025 - Bateau nettoyeur 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c9fcba0300273cdc3042d79640cc36d796768ccb#diff-bc52580a6fcd47c03ea618fbffedfe5e6c110aee5687dfd659e4563615627f74) |

## Présentation du sujet

Le **Manta** peut-il retirer 500 tonnes de déchets plastiques de l’océan chaque année et en valoriser une partie à bord ? L’étude suit les déchets jusqu’à l’unité de conversion énergétique, puis la mesure qui permet de piloter la turbine.

L’épreuve de 2I2D dure **4 h** et comporte **38 questions**. Les deux parties sont indépendantes. On les traite dans l’ordre de son choix, sur des copies séparées, en rendant les documents réponses.

| Travail | Temps indicatif | Compétences mobilisées |
|---|---|---|
| Partie commune, 20 questions, 12 points | 2 h 30 | Exploiter des documents techniques, quantifier une collecte, établir un bilan énergétique et économique, comparer des matériaux. |
| Partie spécifique SIN, 18 questions, 8 points | 1 h 30 | Lire un diagramme de séquence, tracer un chronogramme, dimensionner une acquisition et décoder une transaction Modbus/TCP. |

Les relevés de Q1.1, Q2.1, Q3.3 et QB.1 sont rapides. Les changements de durée et d’unité demandent davantage d’attention. En partie C, garder côte à côte la capture, le format de trame et le tableau des capteurs. Prévoir quelques minutes pour vérifier les documents réponses.

## Partie commune (12 points)

Repérer d’abord les cinq documents techniques (DT) et les trois documents réponses (DR).

## Partie 1 — Comment agir durablement sur la dépollution des océans ?

Pour évaluer l’impact du Manta, on compare sa récolte aux rejets mondiaux, puis on examine ses autres missions.

**Rappel de cours.** Une analyse de développement durable examine les effets sur l’économie, les populations et l’environnement. Un pourcentage de collecte n’a de sens que si le numérateur et le dénominateur portent sur la même durée.

### Q1.1

> [!INDICATION]
> Classer les extraits du DT1 selon leurs effets sur les activités économiques, les conditions de vie ou les milieux naturels.

> [!INDICATION]
> Retenir deux faits distincts par pilier. Distinguer les constats des prévisions.

#### Solution

On peut retenir les six arguments suivants dans le DT1.

| Pilier | Premier argument | Second argument |
|---|---|---|
| **Économique** | Le tourisme et la pêche supportent un coût estimé à **13 milliards d’euros**. | D’ici à 2040, les frais de gestion pourraient entraîner un risque financier annuel de **670 milliards de dollars** pour les entreprises et les États. |
| **Social** | Le DT1 estime à **121 000** le nombre de microparticules de plastique ingérées ou inhalées par personne et par an. | Dans les communautés peu équipées, la pollution menace l’accès à l’eau potable et complique la lutte contre les maladies. |
| **Environnemental** | La pollution plastique affecte **3 800 espèces**. | Environ **1,5 million d’animaux** meurent chaque année à cause de cette pollution. |

> [!METHODE]
> Le nombre d’espèces indique l’étendue du phénomène. La mortalité annuelle en indique la gravité.

### Q1.2

> [!INDICATION]
> Combien de minutes y a-t-il dans la période de collecte de référence ?

> [!INDICATION]
> Rapporter la masse collectée aux rejets sur la même période avant de passer en pourcentage.

#### Solution

On suppose le débit $q$ constant sur 365 jours. La durée en minutes vaut

$$\Delta t_{\mathrm{an}}=365\times24\times60\ \mathrm{min}$$

$$\Delta t_{\mathrm{an}}=525\,600\ \mathrm{min}$$

Avec 17 tonnes par minute, on obtient

$$M_{\mathrm{rejets}}=q\,\Delta t_{\mathrm{an}}$$

$$M_{\mathrm{rejets}}=17\times525\,600\ \mathrm{t}$$

$$\boxed{M_{\mathrm{rejets}}=8\,935\,200\ \mathrm{t}}$$

L’objectif de 500 t représente la part suivante des rejets annuels.

$$p=\frac{M_{\mathrm{objectif}}}{M_{\mathrm{rejets}}}$$

$$p=\frac{500}{8\,935\,200}$$

$$\boxed{p\approx0{,}0056\,\%}$$

Ce résultat équivaut à environ une tonne collectée pour 17 870 tonnes rejetées.

> [!PIEGE]
> La fraction vaut environ $5{,}60\times10^{-5}$. Pour l’exprimer en pourcentage, multiplier sa valeur numérique par 100 et écrire le symbole %. Un arrondi trop précoce donnerait zéro.

### Q1.3

> [!INDICATION]
> Suivre les branches du DT2 extérieures à la collecte et au traitement.

> [!INDICATION]
> Rapprocher les missions annoncées des espaces aménagés à bord sur le DT3.

#### Solution

L’exigence de dépollution du DT2 se décline aussi en trois fonctions.

- **Naviguer en haute mer** en consommant aussi peu d’énergie que possible pour rejoindre les zones d’intervention.
- **Limiter l’empreinte carbone** en exploitant le vent pour la propulsion et en produisant de l’électricité à bord.
- **Sensibiliser les populations** en accueillant du public à quai pour des conférences et des activités pédagogiques.

La mise en situation prévoit également d’**accueillir des scientifiques** pour localiser, caractériser et quantifier les nappes de déchets. Le DT3 montre le laboratoire associé.

### Q1.4

> [!INDICATION]
> Distinguer l’effet local du ramassage et ce qui peut réduire les rejets futurs à plus grande échelle.

#### Solution

Retirer 500 t peut améliorer l’état d’une zone côtière très polluée. Rapporté aux apports mondiaux, ce retrait ne représente pourtant qu’environ **0,006 % des rejets annuels**.

**La collecte locale se prolonge par la prévention et la recherche.** Sensibiliser le public peut réduire les rejets futurs. Les scientifiques peuvent mieux cibler les collectes et l’équipage peut diffuser les solutions de traitement.

> [!PIEGE]
> Le calcul de Q1.2 porte sur les apports d’une année. Évaluer la part de tout le plastique déjà présent en mer exigerait de connaître le stock accumulé.

## Partie 2 — En quoi les 4 modes de collecte permettent une récupération suffisante des déchets ?

Après l’inventaire des dispositifs, on évalue la collecte des filets seuls, puis celle des quatre moyens réunis.

**Rappel de cours.** En avançant à vitesse constante $V$ pendant une durée $\Delta t$, le navire balaie une bande de longueur $V\Delta t$. Multiplier sa largeur par sa longueur donne la surface, puis multiplier cette surface par la masse surfacique donne la masse collectée.

### Q2.1

> [!INDICATION]
> Parcourir le DT4 par zone d’intervention. Compter deux engins identiques comme un seul moyen.

#### Solution

| Moyen de collecte | Rôle au cours d’une mission |
|---|---|
| **Tapis roulants inclinés** | Ils récupèrent les déchets entre les coques, sous la plateforme du Manta. |
| **Filets de surface** | Tractés à l’arrière, ils balaient une bande de 58 m de large jusqu’à 1 m de profondeur. |
| **Grue** | Elle extrait de l’eau les gros débris. |
| **Deux bateaux Mobula** | Plus maniables, ils récupèrent des déchets dans les zones étroites ou peu profondes, difficiles d’accès pour le Manta. |

### Q2.2

> [!INDICATION]
> Convertir la vitesse avec le facteur fourni et exprimer l’envergure du DT3 en kilomètres.

> [!INDICATION]
> Imaginer la bande d’eau balayée en une heure. Quelle dimension donne la vitesse ?

#### Solution

En appliquant le facteur de conversion donné dans l’énoncé, on trouve

$$V_c=2{,}5\times1{,}857\ \mathrm{km\,h^{-1}}$$

$$V_c=4{,}6425\ \mathrm{km\,h^{-1}}$$

À **4,64 km/h** environ, les filets balayent une bande de 58 m, soit 0,058 km de largeur. La surface ratissée par heure vaut

$$S_R=L_m V_c$$

$$S_R=0{,}058\times4{,}6425\ \mathrm{km^2\,h^{-1}}$$

$$\boxed{S_R\approx0{,}269\ \mathrm{km^2\,h^{-1}}}$$

> [!METHODE]
> Des kilomètres multipliés par des kilomètres par heure donnent des kilomètres carrés par heure. La profondeur interviendrait dans un calcul de volume.

### Q2.3

> [!INDICATION]
> Quelle masse correspond à la surface balayée en une heure ?

> [!INDICATION]
> Lire la durée quotidienne de collecte sur le DT4. Conserver les décimales de la masse horaire.

#### Solution

Pour une masse surfacique $\sigma_d$ et un débit surfacique $S_R$, on a

$$M=\sigma_d S_R\Delta t$$

Avec $250\ \mathrm{kg\,km^{-2}}$ et la valeur arrondie de Q2.2, on obtient en une heure

$$M_h=250\times0{,}269\times1\ \mathrm{kg}$$

$$M_h=67{,}25\ \mathrm{kg}$$

Les filets collectent donc **environ 67,3 kg en une heure**. Pour les 20 h prévues par le DT4, on calcule

$$M_j=67{,}25\times20\ \mathrm{kg}$$

$$M_j=1\,345\ \mathrm{kg}$$

$$\boxed{M_j\approx1{,}345\ \mathrm{t}}$$

Sans arrondir en Q2.2, on trouverait 1,346 t. Les deux calculs donnent **1,35 t par jour** à trois chiffres significatifs.

> [!PIEGE]
> Les kilomètres carrés se simplifient. Il reste à convertir les kilogrammes en tonnes pour le bilan journalier.

### Q2.4

> [!INDICATION]
> Sur quel axe du DR1 lit-on la durée de fonctionnement de l’unité ?

> [!INDICATION]
> Relever la masse à traiter avec les quatre moyens réunis.

#### Solution

Sur le DR1, laisser visibles les deux traits de construction.

1. Après déduction de la maintenance, l’unité fonctionne **22 h**. Monter verticalement depuis cette abscisse jusqu’à la droite.
2. Depuis l’intersection, aller horizontalement vers l’axe de gauche. On lit **environ 1,75 t**.

```text
Déchets traités (t)
     |                         /
1,75 +----------------------o
     |                   /  :
     |                /     :
     +----------------------+--> Durée de traitement (h)
                            22
```

La masse totale récoltée par les quatre moyens vaut 1,70 t. La marge de traitement est alors

$$\Delta M=M_{\text{capacité}}-M_{\mathrm{tdr}}$$

$$\Delta M\approx(1{,}75-1{,}70)\ \mathrm{t}$$

$$\boxed{\Delta M\approx50\ \mathrm{kg}}$$

La marge est positive. **L’unité de conversion peut traiter la récolte quotidienne.**

> [!METHODE]
> Comparer les masses sur une journée complète. Les filets fonctionnent 20 h et l’unité de conversion 22 h.

### Q2.5

> [!INDICATION]
> Chercher dans le DT4 le nombre de jours d’activité. Quelle masse est réellement disponible chaque jour ?

#### Solution

D’après Q2.4, l’unité a une capacité suffisante pour une récolte quotidienne estimée à 1,70 t. Le DT4 prévoit $n_j=300$ jours de collecte par an.

$$M_{\mathrm{tot}}=n_j M_{\mathrm{tdr}}$$

$$M_{\mathrm{tot}}=300\times1{,}70\ \mathrm{t}$$

$$\boxed{M_{\mathrm{tot}}=510\ \mathrm{t}}$$

**L’objectif de 500 t est dépassé de 10 t.** Les filets seuls fourniraient environ $300\times1{,}345$ tonnes, soit 404 t. Les autres moyens sont donc nécessaires.

## Partie 3 — Comment quantifier et qualifier la rentabilité des équipements de production d’énergie renouvelable sur le Manta ?

On établit le bilan du DR2, puis on évalue la rentabilité avec les données économiques du transit.

**Rappel de cours.** Pour une puissance constante ou moyenne sur la durée considérée, l’énergie produite vaut

$$E=P_{\mathrm{moy}}\Delta t$$

Des kilowatts multipliés par des heures donnent des kilowattheures. Un mégawattheure vaut 1 000 kWh.

### Q3.1

> [!INDICATION]
> Sur quelle durée les panneaux fournissent-ils la puissance moyenne annoncée ?

#### Solution

Les panneaux délivrent en moyenne 110 kW pendant les 6 h d’ensoleillement quotidien.

$$E_{\mathrm{PV},j}=P_{\mathrm{moy}}t_{\mathrm{soleil}}$$

$$E_{\mathrm{PV},j}=110\times6\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{PV},j}=660\ \mathrm{kWh}}$$

> [!PIEGE]
> Les 20 h de navigation comprennent des périodes sans soleil. Utiliser cette durée ici surestimerait la production.

### Q3.2

> [!INDICATION]
> Combien de fois la journée type se répète-t-elle pendant le transit ?

#### Solution

Le transit dure 21 jours. Chaque journée apporte 660 kWh, heures de soleil déjà prises en compte.

$$E_{\mathrm{PV}}=n_j E_{\mathrm{PV},j}$$

$$E_{\mathrm{PV}}=21\times660\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{PV}}=13\,860\ \mathrm{kWh}}$$

La dernière case de la ligne photovoltaïque du DR2 peut aussi se vérifier avec 126 h de soleil à 110 kW.

### Q3.3

> [!INDICATION]
> Rechercher dans les blocs du DT3 les équipements manquants sur le DR2.

> [!INDICATION]
> Pour les équipements multiples, le diagramme fournit-il une puissance unitaire ou totale ?

#### Solution

Les deux lignes manquantes du DR2 se lisent sur le DT3.

| Équipement | Puissance maximale disponible | Taux de disponibilité |
|---|---:|---:|
| Deux éoliennes à axe vertical | **12 kW au total** | **25 %** |
| Hydro-générateurs | **160 kW** | **83 %** |

L’unité de valorisation de 57 kW est indisponible pendant le transit. Les batteries stockent l’énergie produite. Compter leur décharge comme une production supplémentaire ferait double emploi.

### Q3.4

> [!INDICATION]
> Isoler la puissance réellement disponible dans la définition du taux. Penser à convertir le pourcentage.

#### Solution

Le taux de disponibilité $d$, exprimé en pourcentage, vérifie

$$d=100\frac{P_{\mathrm{dispo}}}{P_{\max}}$$

On isole la puissance recherchée.

$$P_{\mathrm{dispo}}=P_{\max}\frac{d}{100}$$

Les éoliennes ne fournissent en moyenne qu’un quart de leur puissance maximale.

$$P_{\text{éol}}=12\times0{,}25\ \mathrm{kW}$$

$$\boxed{P_{\text{éol}}=3\ \mathrm{kW}}$$

Pour les hydro-générateurs, on obtient

$$P_{\mathrm{hydro}}=160\times0{,}83\ \mathrm{kW}$$

$$\boxed{P_{\mathrm{hydro}}=132{,}8\ \mathrm{kW}}$$

Le DR2 retient **133 kW** après arrondi et **0 kW** pour l’unité de valorisation. Les cases grisées des panneaux ne sont pas à remplir.

> [!METHODE]
> À disponibilité partielle, la puissance trouvée doit rester inférieure au maximum.

### Q3.5

> [!INDICATION]
> Calculer la durée totale de navigation. À quelles lignes du tableau cette durée s’applique-t-elle ?

> [!INDICATION]
> Vérifier que chaque énergie porte sur le transit entier avant d’additionner les lignes.

#### Solution

Le navire navigue 20 h par jour pendant 21 jours.

$$\Delta t_{\mathrm{nav}}=n_j t_{\mathrm{nav},j}$$

$$\Delta t_{\mathrm{nav}}=21\times20\ \mathrm{h}$$

$$\Delta t_{\mathrm{nav}}=420\ \mathrm{h}$$

On multiplie les puissances de Q3.4 par 420 h, en reprenant les 133 kW du DR2.

| Équipement du DR2 | Calcul en kWh | Énergie sur le transit |
|---|---:|---:|
| Panneaux photovoltaïques | $660\times21$ | 13 860 kWh |
| Éoliennes | $3\times420$ | 1 260 kWh |
| Hydro-générateurs | $133\times420$ | 55 860 kWh |
| Unité de valorisation des déchets | $0\times420$ | 0 kWh |
| **Total** | $13\,860+1\,260+55\,860$ | **70 980 kWh** |

Avec 132,8 kW, l’énergie hydraulique vaut 55 776 kWh et le total **70 896 kWh**. Les 0,2 kW d’arrondi sur 420 h expliquent les 84 kWh d’écart. Le bilan reste voisin de **71 MWh**.

> [!PIEGE]
> La disponibilité est déjà intégrée aux puissances de Q3.4. L’appliquer aussi à la durée réduirait deux fois la production.

### Q3.6

> [!INDICATION]
> Quelle énergie les groupes diesel doivent-ils fournir en l’absence de production renouvelable ?

> [!INDICATION]
> Calculer la masse de fioul puis l’exprimer dans l’unité utilisée par le fournisseur.

#### Solution

Les groupes diesel fourniraient 110 MWh, soit **110 000 kWh**. Leur consommation $c_m$ vaut 215 g de fioul par kWh. Une tonne valant un million de grammes, la masse de fioul en tonnes est

$$m_f=\frac{E_{\mathrm{gl}}c_m}{10^6}$$

$$m_f=\frac{110\,000\times215}{10^6}\ \mathrm{t}$$

$$m_f=23{,}65\ \mathrm{t}$$

Au prix $C_f$ de 1 000 € par tonne, la dépense vaut

$$C_0=m_f C_f$$

$$C_0=23{,}65\times1\,000\ \text{euros}$$

$$\boxed{C_0=23\,650\ \text{euros}}$$

> [!METHODE]
> On peut aussi raisonner par kilowattheure. À 0,001 € le gramme, les 215 g nécessaires à sa production coûtent 0,215 €.

### Q3.7

> [!INDICATION]
> Repérer la donnée introduite juste avant la question. Quelle énergie représente la totalité du besoin ?

#### Solution

Pour la suite, l’énoncé fixe $E_{\mathrm{emb}}$ à **72 MWh**, valeur distincte du bilan du DR2. On la rapporte aux 110 MWh requis.

$$p_{\mathrm{emb}}=\frac{E_{\mathrm{emb}}}{E_{\mathrm{gl}}}$$

$$p_{\mathrm{emb}}=\frac{72}{110}$$

$$\boxed{p_{\mathrm{emb}}\approx65{,}5\,\%}$$

Le Manta couvre ainsi près des deux tiers de ses besoins. **La fourchette annoncée de 40 à 75 % est respectée.**

### Q3.8

> [!INDICATION]
> Déterminer quelle quantité d’électricité les groupes diesel n’ont plus à produire.

#### Solution

Les équipements renouvelables évitent la production de 72 000 kWh par les groupes diesel. On en déduit la masse de fioul économisée.

$$m_{\text{évitée}}=\frac{E_{\mathrm{emb}}c_m}{10^6}$$

$$m_{\text{évitée}}=\frac{72\,000\times215}{10^6}\ \mathrm{t}$$

$$m_{\text{évitée}}=15{,}48\ \mathrm{t}$$

L’économie de fioul par transit vaut alors

$$\Delta C=m_{\text{évitée}} C_f$$

$$\Delta C=15{,}48\times1\,000\ \text{euros}$$

$$\boxed{\Delta C=15\,480\ \text{euros}}$$

> [!METHODE]
> Les groupes fournissent encore 38 000 kWh, soit 8 170 € de fioul. En y ajoutant l’économie, on retrouve les 23 650 € de Q3.6.

### Q3.9

> [!INDICATION]
> Quelle unité obtient-on en divisant l’investissement par l’économie réalisée à chaque transit ?

> [!INDICATION]
> Convertir le quotient non arrondi en années avant d’appliquer la grille des investisseurs.

#### Solution

Les économies cumulées doivent couvrir l’investissement de 690 k€, soit 690 000 €. À économie constante, le nombre de transits équivalents est

$$n=\frac{I}{\Delta C}$$

$$n=\frac{690\,000}{15\,480}$$

$$n\approx44{,}57$$

À 21 jours par transit, cela donne **environ 936 jours**. En supposant les transits enchaînés sans interruption, le temps de retour simple en années est

$$t_{\mathrm{retour}}=\frac{21n}{365}$$

$$\boxed{t_{\mathrm{retour}}\approx2{,}56\ \mathrm{ans}}$$

Le délai se situe entre deux et trois ans. Les investisseurs classent donc le projet comme **« discutable »**. Des périodes à quai sans économie de fioul allongeraient ce délai.

> [!PIEGE]
> Le seuil est atteint pendant le 45e transit. Compter 45 transits entiers donnerait 945 jours.

## Partie 4 — Comment choisir les matériaux les plus adéquats pour la construction de la coque ?

On traduit les caractéristiques du DT5 en notes sur le DR3.

**Rappel de cours.** À poids égaux, on additionne les notes. Une valeur élevée peut être favorable pour un critère et défavorable pour un autre.

### Q4.1

> [!INDICATION]
> Utiliser la ligne du bois comme référence. Pour chaque critère, recherche-t-on une valeur forte ou faible ?

> [!INDICATION]
> Pour l’acier, lire séparément les phrases sur les impacts et sur la corrosion.

#### Solution

Chaque avantage vaut $+1$ et chaque inconvénient $-1$. Une coque doit résister aux chocs et supporter les charges, être légère, facile à entretenir et à recycler.

| Matériau | Résistance aux chocs | Entretien | Capacité de charge | Recyclabilité | Masse | Total |
|---|---:|---:|---:|---:|---:|---:|
| Bois | −1 | −1 | −1 | +1 | +1 | **−1** |
| Fibre de verre | −1 | −1 | −1 | −1 | +1 | **−3** |
| Aluminium | −1 | −1 | −1 | +1 | +1 | **−1** |
| Acier | +1 | −1 | +1 | +1 | −1 | **+1** |

Les trois matériaux légers supportent mal les chocs et les charges prévues. La fibre de verre est aussi difficile à recycler. L’acier résiste aux impacts mais exige un entretien contre la corrosion. Avec trois avantages et deux inconvénients, il totalise **+1**.

> [!METHODE]
> Avec cinq notes valant chacune $+1$ ou $-1$, un total pair signale une erreur.

### Q4.2

> [!INDICATION]
> Justifier le meilleur classement par deux contraintes d’exploitation du navire.

#### Solution

**L’acier obtient le meilleur score (+1).** Malgré sa masse et les traitements anticorrosion nécessaires, il résiste aux chocs en zone côtière et supporte les deux Mobula et le filet chargé. Il se recycle facilement.

## Partie spécifique — Systèmes d’information et numérique (8 points)

Le WECU valorise les déchets plastiques. La chaleur des gaz de combustion est transmise à l’air qui entraîne les turbines. On mesure la température des gaz pour piloter le ventilateur au démarrage.

## Partie A — Comment contrôler de façon optimale la turbine à air chaud ?

On passe du diagramme de séquence DTS1 à l’algorigramme DRS1, puis au chronogramme DRS2.

**Rappel de cours.** Un diagramme de séquence se lit de haut en bas, en suivant les messages entre acteurs. L’algorigramme distingue les actions (rectangles) des tests (losanges). Le chronogramme synchronise les signaux sur un même axe du temps.

### QA.1

> [!INDICATION]
> Suivre les messages du contrôleur principal sur le DTS1. Se repérer grâce à l’action déjà placée sur le DRS1.

> [!INDICATION]
> Associer chaque branche de droite à la commande envoyée au ventilateur quand le test devient vrai.

#### Solution

Sur le DTS1, après l’ordre `Start` de l’interface homme-machine (IHM), on repère l’autotest (`POST`), le remplissage (`Fill`) puis le préchauffage (`Start warm-up`).

| Position dans l’algorigramme | Action |
|---|---|
| Premier rectangle sous « Début » | **Mise en marche par l’opérateur** |
| Deuxième rectangle | **Démarrage et autotest** |
| Rectangle déjà rempli | Alimentation de l’incinérateur en déchets plastiques |
| Rectangle qui précède les tests | **Préchauffage de la turbine à air chaud et allumage de l’incinérateur** |
| Branche de droite du premier test | **Réglage du ventilateur à 50 %** |
| Branche de droite du second test | **Réglage du ventilateur à 100 %** |

Si le test est vrai, on effectue le réglage avant de rejoindre la branche principale. Sinon, on poursuit verticalement.

Le DTS1 indique 200 °C pour le premier seuil. On retient **250 °C** comme sur le premier losange du DRS1 et le tracé corrigé du DRS2. Le second seuil est **600 °C** dans les deux documents.

### QA.2

> [!INDICATION]
> Où la courbe de température coupe-t-elle les horizontales des seuils retenus ?

> [!INDICATION]
> Reporter ces abscisses sur le graphe inférieur. Que fait la consigne entre deux événements ?

#### Solution

La courbe de température est croissante. En partant de l’origine, elle franchit 250 °C vers la troisième division, puis 600 °C vers la sixième. On abaisse une verticale depuis chacun de ces points sur le graphe des vitesses.

| Température des gaz pendant la montée | Vitesse commandée | Tracé sur le DRS2 |
|---|---:|---|
| Jusqu’à 250 °C inclus | **0 %** | Palier sur l’axe, de l’origine au premier franchissement |
| Au-dessus de 250 °C et jusqu’à 600 °C inclus | **50 %** | Premier front montant, puis palier à mi-hauteur |
| Au-dessus de 600 °C | **100 %** | Second front montant, puis palier à la vitesse maximale |

```text
Vitesse du ventilateur (%)
100 |                        +--------
    |                        |
 50 |            +-----------+
    |            |
  0 +------------+
    0            3           6        divisions
```

Le réglage change au dépassement strict du seuil. Avec les 200 °C du DTS1, seul le premier front avancerait, entre les divisions 2 et 3.

> [!PIEGE]
> Les graduations de l’axe « Temps (min) » ne sont pas chiffrées. La durée d’une division est inconnue.

## Partie B — Comment valider la chaîne d’acquisition de la température des gaz de combustion afin de contrôler la turbine à air chaud ?

On vérifie chaque étape entre la mesure physique et le stockage dans le contrôleur.

**Rappel de cours.** Le capteur fournit une tension que l’amplificateur adapte au convertisseur analogique-numérique (CAN). Le CAN associe un code entier à la tension reçue. Le pas de codage renseigne sur la résolution.

### QB.1

> [!INDICATION]
> Suivre le trajet des gaz sur le DTS2 depuis l’incinérateur jusqu’à l’entrée de l’échangeur.

#### Solution

Entre la chambre de mélange et l’échangeur, le DTS2 affiche **800 °C** à pleine charge sous le repère **TT W2003**, écrit **TT-W2003** dans le DTS3.

> [!PIEGE]
> Les 1 098 °C du TT-W2001 sont relevés à la sortie de l’incinérateur et les 284,3 °C du TT-W2005 à la sortie de l’échangeur.

### QB.2

> [!INDICATION]
> Retrouver le capteur dans le DTS3 et confronter les plages des deux technologies à la température de service.

#### Solution

Le TT-W2003 est un **thermocouple de type K**. Par effet Seebeck, deux métaux différents produisent une tension liée à l’écart de température entre les jonctions. Le DTS3 indique une plage qui dépasse 1 000 °C et couvre donc 800 °C.

La PT100, sonde résistive en platine, couvre ici de −200 °C à +600 °C. Il lui manque 200 °C en haut de plage. **Le choix du thermocouple K est justifié.**

### QB.3

> [!INDICATION]
> Sur le DRS3, à quel endroit la tension est-elle représentée pour la première fois par un nombre ?

#### Solution

L’amplificateur multiplie la tension par un gain $K$ sans changer sa nature. Le CAN la transforme ensuite en un entier.

| Liaison | Information | Nature |
|---|---|---|
| Thermocouple vers amplificateur | Tension $V_{\mathrm{th}}$ | **Analogique** |
| Amplificateur vers convertisseur | Tension $V_e$ | **Analogique** |
| Convertisseur vers registre | Mot $N$ de 14 bits | **Numérique** |

> [!METHODE]
> Chaque bit a deux états logiques. Le mot de 14 bits, lui, représente une valeur numérique à plusieurs niveaux.

### QB.4

> [!INDICATION]
> Combien de combinaisons donnent $n$ bits ? Déduire le dernier code en comptant à partir de zéro.

> [!INDICATION]
> Utiliser l’exemple de 203,6 °C codés par 2 036 pour retrouver la température à partir du code.

#### Solution

Avec $n$ bits, le CAN fournit $2^n$ codes distincts à partir de zéro. En codage non signé, le dernier vaut

$$N_{\max}=2^n-1$$

Avec les 14 bits du CAN, on obtient

$$N_{\max}=2^{14}-1$$

$$\boxed{N_{\max}=16\,383}$$

Le contrôleur stocke les températures en dixièmes de degré Celsius. Le code maximal représente ainsi

$$T_{\max}=\frac{N_{\max}}{10}\,{}^\circ\mathrm{C}$$

$$T_{\max}=\frac{16\,383}{10}\,{}^\circ\mathrm{C}$$

$$\boxed{T_{\max}=1\,638{,}3\,{}^\circ\mathrm{C}}$$

> [!PIEGE]
> Le maximum calculé est une limite de codage. La plage utilisable du capteur se vérifie séparément.

### QB.5

> [!INDICATION]
> Exprimer la température maximale des gaz en unités du registre avant de comparer les codes.

#### Solution

Pour passer des degrés aux dixièmes de degré, on multiplie par dix.

$$N_{\mathrm{service}}=10\times800$$

$$N_{\mathrm{service}}=8\,000$$

La plage de 0 à 800 °C inclus exige 8 001 codes. Le convertisseur en offre 16 384. **La résolution de 14 bits est donc suffisante** pour représenter toute la plage demandée au dixième de degré.

### QB.6

> [!INDICATION]
> Reporter sur le DRS4 la température de pleine échelle précisée après QB.5.

> [!INDICATION]
> Exprimer dans la même unité la tension lue et la tension maximale d’entrée du CAN.

#### Solution

Le sujet fixe ici $T_{\max}$ à **1 638 °C**. Laisser deux traits visibles sur le DRS4.

1. Monter verticalement depuis 1 638 °C, un peu à droite de la graduation 1 600 °C, jusqu’au prolongement en pointillés de la caractéristique du thermocouple K.
2. Tracer une horizontale jusqu’à l’axe des ordonnées. L’intersection est voisine du milieu de l’intervalle entre 60 et 70 mV.

```text
Vth (mV)
     |                         ..
  65 +----------------------o
     |                   .  :
     |                /     :
     +----------------------+--> Température (°C)
                          1 638
```

On lit donc **environ 65 mV**, soit 0,065 V. L’amplificateur vérifie

$$V_e=K V_{\mathrm{th}}$$

Pour utiliser les 10 V de pleine échelle du convertisseur, il faut choisir

$$K=\frac{V_{e,\max}}{V_{\mathrm{th}}(T_{\max})}$$

$$K\approx\frac{10}{0{,}065}$$

$$K\approx153{,}8$$

On retient **un gain voisin de 154**, sans unité, compte tenu de la précision de la lecture graphique.

Dans le modèle linéaire du DRS4, les 1 638 °C de pleine échelle correspondent alors aux codes de 0 à 16 383. En divisant cette plage de température par les 16 383 intervalles entre codes, on retrouve un pas d’environ **0,1 °C**.

> [!PIEGE]
> Régler le gain pour atteindre 10 V dès 800 °C changerait la correspondance entre les codes et les dixièmes de degré.

### QB.7

> [!INDICATION]
> Suivre le trajet du signal. À chaque liaison, comparer ce que délivre un composant à ce que le suivant accepte.

#### Solution

| Constituant | Vérification |
|---|---|
| Thermocouple K | La température de service de 800 °C est dans sa plage de mesure. |
| Amplificateur | Avec un gain voisin de 154, les 65 mV lus en pleine échelle correspondent à environ 10 V en entrée du CAN. |
| CAN de 14 bits | Le pas demandé est de 0,1 °C. Le code 8 000 correspondant à 800 °C est représentable. |
| Registre de deux octets | Il offre 16 bits et peut donc contenir sans perte les 14 bits du résultat. |

**La chaîne permet le codage au dixième de degré.** Pour garantir la justesse de la mesure, il faudrait aussi connaître les erreurs du thermocouple, de l’amplificateur et du CAN.

> [!METHODE]
> Un registre plus grand évite de perdre des bits. Il n’ajoute aucune information à la mesure.

## Partie C — Comment faire communiquer tous les éléments de contrôle et de pilotage du WECU ?

On étudie le réseau des sept équipements, puis la lecture d’un registre du contrôleur par l’IHM.

**Rappel de cours.** Sur les 32 bits d’une adresse IPv4, le préfixe `/p` en réserve $p$ au réseau. Ici, il faut exclure les adresses de réseau et de diffusion. En Modbus/TCP, le client envoie une requête et le serveur répond.

### QC.1

> [!INDICATION]
> Quels octets sont fixés par le masque ? Mettre à zéro les bits d’hôte pour trouver l’adresse du réseau.

> [!INDICATION]
> Déduire du nombre de combinaisons les adresses réservées et celles déjà attribuées.

#### Solution

Le masque `/24` correspond à `255.255.255.0`. Les trois premiers octets communs sont `192.168.110`. En mettant le dernier octet à zéro, on obtient le réseau **`192.168.110.0/24`**.

Il reste huit bits pour les hôtes. Le nombre d’adresses utilisables est

$$N_{\mathrm{utilisables}}=2^{32-24}-2$$

$$N_{\mathrm{utilisables}}=254$$

On a retiré l’adresse du réseau `192.168.110.0` et l’adresse de diffusion `192.168.110.255`. Sept équipements disposent déjà d’une adresse.

$$N_{\mathrm{libres}}=254-7$$

$$\boxed{N_{\mathrm{libres}}=247}$$

Le réseau peut donc accueillir **247 équipements supplémentaires**.

### QC.2

> [!INDICATION]
> Chercher le plus petit nombre de bits d’hôte suffisant. Essayer aussi avec un bit de moins.

> [!INDICATION]
> Le bloc contenant l’IHM permettrait-il de garder toutes les adresses initiales ?

#### Solution

Pour sept équipements, on recherche le plus petit entier $h$ tel que

$$2^h-2\geq7$$

| Bits d’hôte | Préfixe | Adresses utilisables | Conclusion |
|---:|---|---:|---|
| 3 | `/29` | 6 | Une adresse manque. |
| 4 | `/28` | 14 | Les sept équipements tiennent dans le sous-réseau. |

Quatre bits suffisent. On conserve donc 28 bits pour le réseau. Le dernier octet du masque vaut `11110000` en binaire, soit 240 en décimal. Le masque optimal est **`/28`, soit `255.255.255.240`**. Il reste **7 adresses utilisables libres**.

Ce résultat suppose une réattribution de certaines adresses. Par exemple, le bloc `192.168.110.128/28` s’étend de `.128` à `.143`. Les hôtes peuvent utiliser **`.129` à `.142`**. L’IHM (`.131`), le contrôleur de l’incinérateur (`.134`) et celui de la turbine (`.138`) peuvent garder leur adresse. Il faut modifier les quatre autres.

> [!PIEGE]
> La taille du sous-réseau et la conservation des adresses existantes sont deux contraintes différentes. Dans ce bloc, `.128` désigne le réseau et `.143` la diffusion. Les adresses `.210` et `.240` se situent hors du bloc. Même un `/25` ferait de `.128` une adresse de réseau. Si les sept adresses d’origine devaient toutes rester utilisables ensemble, il faudrait conserver le `/24`.

### QC.3

> [!INDICATION]
> Relever les adresses de la ligne 3 de la capture et chercher les deux appareils sur le schéma du réseau.

#### Solution

La ligne 3 se lit de la source vers la destination.

| Rôle dans la requête | Équipement | Adresse IPv4 |
|---|---|---|
| Source | **IHM d’affichage des données** | `192.168.110.131` |
| Destination | **Contrôleur de la turbine à air chaud** | `192.168.110.138` |

### QC.4

> [!INDICATION]
> Entre les lignes `Query` et `Response`, laquelle faut-il lire pour identifier le client ?

#### Solution

Sur la ligne 3 (`Query`), la source est `192.168.110.131`. **L’IHM est donc le client qui initie la requête.** La ligne 4 (`Response`) montre la réponse du serveur, le contrôleur de la turbine.

### QC.5

> [!INDICATION]
> Découper les octets surlignés selon les largeurs du DTS4. Suivre le surlignage sur les deux lignes.

> [!INDICATION]
> Distinguer le point de départ de la lecture et la quantité demandée. Quel champ faut-il chercher dans le DTS3 ?

#### Solution

Le relevé des douze octets surlignés donne `00 D2 00 00 00 06 01 03 00 0C 00 01`.

Le DTS4 donne les tailles des sept champs du tableau 1 du DRS5, successivement 2, 2, 2, 1, 1, 2 et 2 octets.

| Base | Transaction | Protocole | Longueur | Unité | Fonction | Premier registre | Quantité |
|---|---|---|---|---|---|---|---|
| Hexadécimale | `00 D2` | `00 00` | `00 06` | `01` | `03` | `00 0C` | `00 01` |
| Décimale | 210 | 0 | 6 | 1 | 3 | 12 | 1 |

Le champ `00 06` annonce six octets à sa suite. Dans `00 D2`, le chiffre `D` vaut 13. La transaction a donc pour numéro $13\times16+2$, soit 210.

La fonction `03` demande de lire un registre à l’adresse **`0x000C`** (12 en décimal). Le DTS3 y associe **TT-W2003**, le thermocouple K qui mesure la température des gaz en entrée d’échangeur.

> [!METHODE]
> L’adresse IP désigne le contrôleur. L’adresse du registre désigne la grandeur consultée dans ce contrôleur.

### QC.6

> [!INDICATION]
> Retrouver l’identifiant de transaction et appliquer le format de réponse du DTS4.

> [!INDICATION]
> Le nombre d’octets après le champ de longueur est-il cohérent avec la valeur annoncée ?

#### Solution

La réponse surlignée est `00 D2 00 00 00 05 01 03 02 19 3D`. L’identifiant `00 D2` permet de la rattacher à la demande de QC.5. On reporte dans le tableau 2 du DRS5 les champs suivants.

| Base | Transaction | Protocole | Longueur | Unité | Fonction | Nombre d’octets de données | Contenu |
|---|---|---|---|---|---|---|---|
| Hexadécimale | `00 D2` | `00 00` | `00 05` | `01` | `03` | `02` | `19 3D` |
| Décimale | 210 | 0 | 5 | 1 | 3 | 2 | 6 461 |

Après le champ `00 05`, il reste exactement cinq octets.

- `01` identifie l’unité.
- `03` rappelle la fonction de lecture.
- **`02`** annonce le nombre d’octets de données.
- **`19 3D`** contient les deux octets de la mesure.

La longueur totale du message Modbus/TCP est donc de **11 octets**, dont six jusqu’au champ de longueur inclus.

> [!PIEGE]
> Dans une réponse de lecture, le compteur tient sur **un seul octet**. Écrire `00 02` à cet emplacement ajouterait un octet à la trame et contredirait le champ de longueur.

### QC.7

> [!INDICATION]
> Comparer le plus grand entier non signé sur un octet au code maximal de service.

#### Solution

Un octet contient huit bits. Le plus grand entier non signé représentable est

$$N_{\max,8}=2^8-1$$

$$N_{\max,8}=255$$

Le codage est en dixièmes de degré. La température maximale sur un octet serait donc

$$T_{\max,8}=\frac{N_{\max,8}}{10}\,{}^\circ\mathrm{C}$$

$$\boxed{T_{\max,8}=25{,}5\,{}^\circ\mathrm{C}}$$

Le code 8 000 associé à 800 °C dépasse 255. **Il faut donc deux octets.** Leurs 16 bits permettent de représenter tout entier de 0 à 65 535, y compris le maximum du CAN, 16 383.

### QC.8

> [!INDICATION]
> Isoler les deux octets de données. En base seize, quel est le poids de chaque chiffre ?

> [!INDICATION]
> Reprendre la convention du début de la partie B pour passer du nombre à la grandeur physique.

#### Solution

Les octets du registre, dans leur ordre de transmission, forment **`0x193D`**. Les poids des quatre chiffres en partant de la droite sont 1, 16, 256 et 4 096. Le chiffre `D` représente 13.

$$N=1\times16^3+9\times16^2+3\times16+13$$

$$N=4\,096+2\,304+48+13$$

$$N=6\,461$$

Le nombre 6 461 est le contenu décimal du registre. Comme chaque unité correspond à 0,1 °C, on obtient

$$T=\frac{N}{10}\,{}^\circ\mathrm{C}$$

$$\boxed{T=646{,}1\,{}^\circ\mathrm{C}}$$

> [!METHODE]
> Pour vérifier le décodage par octets, convertir séparément `19` et `3D` de l’hexadécimal vers le décimal. On obtient 25 et 61. Le poids de l’octet de gauche vaut 256. Le calcul $25\times256+61$ redonne 6 461.

### QC.9

> [!INDICATION]
> Calculer l’écart à la limite admissible. À quel instant la conclusion s’applique-t-elle ?

#### Solution

La température des gaz en entrée de l’échangeur doit rester inférieure ou égale à 800 °C. La différence entre la limite et la mesure reçue vaut

$$\Delta T=T_{\mathrm{limite}}-T_{\text{mesurée}}$$

$$\Delta T=(800-646{,}1)\,{}^\circ\mathrm{C}$$

$$\boxed{\Delta T=153{,}9\,{}^\circ\mathrm{C}}$$

La marge est positive. **La contrainte est respectée à l’instant de la transaction.** Pour conclure sur tout le fonctionnement, il faudrait suivre la température au cours du temps.

## Bilan

Pour valider une exigence, comparer deux grandeurs de même nature sur le même périmètre. On confronte les 1,75 t de capacité quotidienne aux 1,70 t récoltées par tous les dispositifs. On convertit le contenu du registre en **646,1 °C** avant de le comparer aux 800 °C admissibles.

| Savoir-faire à réutiliser | Vérification à effectuer |
|---|---|
| Passer d’un débit à un bilan annuel (Q1.2 et Q2.2 à Q2.5) | Associer à chaque opération sa durée réelle, puis ramener toutes les masses à la même période. |
| Comparer des sources d’énergie (Q3.1 à Q3.5) | Distinguer les kW des kWh et appliquer la disponibilité une seule fois. |
| Estimer un temps de retour (Q3.6 à Q3.9) | Chiffrer l’achat évité par transit, puis expliciter le rythme des transits retenu pour convertir en années. |
| Choisir un matériau (Q4.1 et Q4.2) | Justifier les signes des notes par le besoin concret de la coque. |
| Tracer un chronogramme (QA.1 et QA.2) | Reporter les franchissements de seuil sur un axe du temps commun. |
| Valider une acquisition (QB.1 à QB.7) | Vérifier la plage du capteur, la pleine échelle, le nombre de codes et la taille du registre. |
| Lire un échange numérique (QC.1 à QC.9) | Identifier le client et le serveur, contrôler la longueur des champs, puis convertir le contenu du registre en unité physique. |

Pour refaire la partie SIN sans aide, reprendre le DRS5 vierge et masquer la ligne décimale. Retrouver le capteur à partir de la requête, puis la température à partir des deux octets de données de la réponse. Ce travail mobilise les puissances de deux, les conversions hexadécimales et la notion de pas de codage.
