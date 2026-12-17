# Bac technologique STI2D — 2023-SIN - Centrale thermique Albioma du Moule 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2460341275f9511cdca05790ed6a4c8639dfbe6c#diff-908c7b6acba88faabe80c6eea3d22a49ad2c70094399f74f0a1bb9e88126cb4c) |

## Présentation du sujet

Cet oral de contrôle d’ingénierie, innovation et développement durable comporte une heure de préparation et vingt minutes d’interrogation. Le candidat dispose de dix minutes pour exposer ses conclusions, puis répond aux questions de l’examinateur. La calculatrice est autorisée.

- **Q1 à Q5.** Les documents décrivent les échanges avec la sucrerie Gardel, la cogénération, le bilan énergétique et les contraintes d’approvisionnement en bagasse.
- **Q6 à Q10.** L’option SIN étudie d’abord la mesure analogique et son câblage, puis évalue une transmission numérique sur un bus RS485.

Les calculs d’énergie et de coût sont courts. Le décodage de la Q9 demande de suivre avec soin l’ordre des bits. Pendant la préparation, relever les données avec leurs unités, puis réserver quelques minutes pour organiser l’exposé autour de deux résultats justifiés, l’un sur la centrale et l’autre sur le câblage.

## Partie relative aux enseignements communs

**Rappel de cours.** Le pouvoir calorifique inférieur (PCI) donne l’énergie de combustion par unité de masse, sans compter la chaleur de condensation de l’eau des fumées. Une puissance indique un rythme de transfert d’énergie. Pour une puissance constante exprimée en mégawatts et une durée exprimée en heures, leur produit s’exprime en mégawattheures.

### Q1

> [!INDICATION]
> Suivre le devenir du résidu de la canne, puis repérer les sens des échanges dans le DTR1.

> [!INDICATION]
> À partir des vues du DTR2, examiner les effets de la distance sur le déplacement des matières et sur la distribution de chaleur.

#### Solution

La bagasse est le résidu fibreux de la canne à sucre après extraction du jus. Sa combustion **valorise un résidu local et renouvelable** de la sucrerie. Elle couvre une partie des besoins en combustible de la centrale et réduit le recours au charbon. Elle contribue ainsi à augmenter la part renouvelable du mix guadeloupéen. L’objectif annoncé de passer de 20,5 % à 35 % pour cette part s’inscrit dans le projet de conversion de la centrale à la biomasse et à la bagasse.

En période de campagne sucrière, **Gardel fournit la bagasse à Albioma**. **Albioma fournit de la vapeur et de l’électricité à Gardel**, conformément à l’exigence « Échanges » du DTR1. Des données de fonctionnement sont également transmises de la centrale vers la sucrerie. Les deux installations sont voisines sur le DTR2. La faible distance réduit le coût et la consommation énergétique du transport de la bagasse. Les conduites de vapeur plus courtes limitent les pertes de chaleur et facilitent l’approvisionnement de la sucrerie.

Cette circulation de ressources illustre l’**économie circulaire**. Un résidu de la fabrication du sucre devient un combustible dont l’énergie est en partie utilisée par l’usine qui l’a fourni.

### Q2

> [!INDICATION]
> Dans le DTR3, partir de la chaudière et suivre la vapeur vers les différents équipements. Relever les formes d’énergie utiles à la sortie.

> [!INDICATION]
> Pour chaque combustible, retrouver sa contribution dans le DTR1 puis comparer disponibilité, énergie par tonne et effets sur l’environnement.

#### Solution

Dans la chaudière, l’énergie libérée par la combustion produit de la vapeur surchauffée. La vapeur fournit un travail mécanique à la turbine, qui entraîne l’alternateur. L’installation délivre aussi de la chaleur utile par l’échangeur, notamment sous forme de vapeur pour Gardel. **Le même procédé produit de l’électricité et de la chaleur exploitable**. Il s’agit donc d’une cogénération.

| Combustible à l’origine | Part de la puissance produite (DTR1) | Avantages | Inconvénients |
| --- | ---: | --- | --- |
| Charbon | **80 %** | PCI élevé, donc beaucoup d’énergie primaire par tonne. Possibilité de l’utiliser hors campagne sucrière. | Ressource fossile non renouvelable, polluante et fortement émettrice de gaz à effet de serre. |
| Bagasse | **20 %** | Résidu local renouvelable. Sa proximité favorise sa valorisation et réduit les besoins en charbon. | Disponibilité liée à la campagne sucrière. À masse égale, son énergie de combustion vaut le quart de celle du charbon. |

> [!METHODE]
> Pour reconnaître une cogénération, identifier les deux produits énergétiques utiles et expliquer comment la chaleur est récupérée et utilisée.

### Q3

> [!INDICATION]
> Le nombre de MWh par tonne est une énergie massique. Retrouver l’opération qui transforme cette valeur en énergie pour la masse totale de charbon.

> [!INDICATION]
> Appliquer le rapport des PCI à l’énergie par tonne de bagasse avant de calculer sa contribution.

#### Solution

Notons $m_{\mathrm C}$ et $m_{\mathrm b}$ les masses consommées. Les énergies massiques de combustion sont $e_{\mathrm C}$ et $e_{\mathrm b}$. Pour le charbon, l’énoncé donne $8{,}141\;\mathrm{MWh}\cdot\mathrm{t}^{-1}$.

$$E_{\mathrm{pC}} = m_{\mathrm C}\,e_{\mathrm C}$$

$$E_{\mathrm{pC}} = 150\,000 \times 8{,}141\;\mathrm{MWh}$$

$$\boxed{E_{\mathrm{pC}} = 1\,221\,150\;\mathrm{MWh}}$$

Pour la bagasse, on divise l’énergie massique par quatre. La masse est aussi de 150 000 t.

$$e_{\mathrm b} = \frac{e_{\mathrm C}}{4}$$

$$E_{\mathrm{pb}} = m_{\mathrm b}\,e_{\mathrm b}$$

$$E_{\mathrm{pb}} = 150\,000 \times \frac{8{,}141}{4}\;\mathrm{MWh}$$

$$\boxed{E_{\mathrm{pb}} = 305\,287{,}5\;\mathrm{MWh}}$$

L’énergie primaire totale est la somme des énergies libérées par les deux combustibles.

$$E_{\mathrm{ptot}} = E_{\mathrm{pC}} + E_{\mathrm{pb}}$$

$$\boxed{E_{\mathrm{ptot}} = 1\,526\,437{,}5\;\mathrm{MWh}}$$

Les masses sont égales. L’énergie issue du charbon représente donc quatre parts sur cinq dans le total primaire, ce qui retrouve numériquement les proportions du DTR1. On garde les valeurs du calcul pour la Q4.

### Q4

> [!INDICATION]
> Retenir la puissance du fonctionnement étudié en Q3 et exprimer une année en heures.

> [!INDICATION]
> Placer l’énergie utile et l’énergie consommée dans le rapport de rendement en utilisant la même unité et la même durée de référence.

#### Solution

On suppose un fonctionnement continu à 60 MW sur 365 jours et on rapporte les quantités de combustible de la Q3 à la même année. La durée vaut 8 760 h. L’énergie finale fournie est le produit de la puissance de sortie par la durée.

$$E_{\mathrm f} = P_{\mathrm f}\,\Delta t$$

$$E_{\mathrm f} = 60 \times 8\,760\;\mathrm{MWh}$$

$$\boxed{E_{\mathrm f} = 525\,600\;\mathrm{MWh}}$$

Le rendement est la fraction de l’énergie primaire consommée transformée en énergie utile. Les MWh se simplifient dans le rapport.

$$\eta = \frac{E_{\mathrm f}}{E_{\mathrm{ptot}}}$$

$$\eta = \frac{525\,600}{1\,526\,437{,}5}$$

$$\boxed{\eta \approx 34{,}4\;\%}$$

> [!PIEGE]
> Les 102 MW du dossier donnent la puissance installée. Le bilan demandé est celui de l’hypothèse à 60 MW. Pour évaluer le rendement global d’une cogénération à partir d’une puissance électrique seule, il faut aussi connaître l’énergie thermique valorisée.

### Q5

> [!INDICATION]
> Comparer le calendrier de production de la bagasse avec la durée de fonctionnement de la centrale. Utiliser ensuite le rapport des PCI pour évaluer la masse à mobiliser.

> [!INDICATION]
> Chercher dans l’exigence « Biomasse » du DTR1 des ressources qui peuvent couvrir le manque de bagasse.

#### Solution

Un usage exclusif rendrait la production dépendante de la campagne sucrière et de la quantité de canne récoltée. Le PCI de la bagasse vaut le quart de celui du charbon. À énergie primaire égale, il faudrait donc brûler quatre tonnes de bagasse pour remplacer une tonne de charbon, ce qui augmente la quantité de combustible à stocker et à manutentionner.

On peut prolonger l’utilisation de la bagasse en stockant une partie de la production de la campagne dans des conditions adaptées. Pour couvrir le manque sur le reste de l’année, le DTR1 prévoit **un complément par d’autres biomasses**, comme le bois et les résidus forestiers. À l’échelle guadeloupéenne, la diversification des sources renouvelables permet de réduire le risque lié à la disponibilité d’un seul combustible.

## Partie relative à l'enseignement spécifique

**Rappel de cours.** Une boucle analogique code une grandeur par la valeur d’un courant. Pour une caractéristique affine, on interpole entre les deux extrémités de la plage. Une liaison numérique série transmet des bits au cours du temps. Son débit en bits par seconde permet de calculer la durée d’émission d’une trame lorsque son nombre de bits est connu.

### Q6

> [!INDICATION]
> Comparer la distance jusqu’à la sucrerie avec la ligne « Distance » du DTR4.

> [!INDICATION]
> Pour l’interpolation, ramener le courant à une fraction de l’intervalle après avoir retranché la valeur du début de plage. Repérer ensuite les axes sur le DTR6.

#### Solution

La salle de contrôle de la sucrerie est à plus de 400 m. La distance indiquée pour le RS232C est de 15 m et celle d’une boucle de courant est de 1 à 2 km (DTR4). **La boucle 4–20 mA répond à la contrainte de distance** de la liaison étudiée. Son fonctionnement multipoint permet aussi de partager la mesure avec plusieurs récepteurs.

Les extrémités du DTR6 associent 4 mA à 0 °C et 20 mA à 300 °C. Sur une droite, le rapport entre l’écart à la borne basse et l’étendue de la plage est le même pour le courant et la température. On en déduit l’expression suivante.

$$T = T_{\min} + \frac{I_s-I_{\min}}{I_{\max}-I_{\min}}\,(T_{\max}-T_{\min})$$

$$T = \frac{12-4}{20-4}\times 300\;{}^\circ\mathrm{C}$$

$$\boxed{T = 150\;{}^\circ\mathrm{C}}$$

Pour la vérification graphique, le courant est en ordonnée. Depuis 12 mA, on rejoint la droite horizontalement, puis on descend verticalement vers l’axe des températures. L’abscisse est **150 °C**. Le point est au milieu du segment de calibration, puisque 12 mA est à mi-chemin entre 4 et 20 mA.

> [!PIEGE]
> Le zéro de l’échelle de température correspond à 4 mA. Le calcul de la fraction d’échelle commence à ce courant.

### Q7

> [!INDICATION]
> Dans quel montage chaque entrée reçoit-elle l’intégralité du courant fourni par la sortie active ?

> [!INDICATION]
> Pour une boucle, compter séparément le conducteur aller et le conducteur retour. Appliquer ensuite le coût au métrage de fil.

#### Solution

La sortie « Débit » est active et fournit le courant de la boucle. Les trois entrées sont raccordées **en série**, comme l’indique le DTR5. On part de la borne positive de la sortie active, on traverse successivement les entrées de la centrale, de l’enregistreur et de Gardel, puis on revient à la borne négative de la sortie. Toutes les entrées sont traversées par le même courant et reçoivent ainsi la même mesure. Dans un montage parallèle, le courant total se répartirait entre les branches.

Le bilan de la question compte une boucle à deux fils par capteur. Pour 100 capteurs, cela fait **200 conducteurs de 500 m**. La longueur cumulée des conducteurs est donc la suivante.

$$L_{\mathrm{boucle}} = N\,n_{\mathrm{fils}}\,d$$

$$L_{\mathrm{boucle}} = 100 \times 2 \times 500\;\mathrm{m}$$

$$\boxed{L_{\mathrm{boucle}} = 100\,000\;\mathrm{m}}$$

La longueur de câble à deux conducteurs sur les 100 trajets est de 50 000 m. L’énoncé ne précise pas le nombre de conducteurs du câble tarifé. On suppose que le tarif s’applique au mètre de **fil** de cuivre de section 0,5 mm². On multiplie donc la longueur cumulée des fils par ce prix unitaire.

$$C_{\mathrm{boucle}} = p\,L_{\mathrm{boucle}}$$

À 0,25 € par mètre de fil, le coût total est de **25 000 €**. Si le prix de 0,25 € couvre les deux conducteurs, on facture 50 000 m de câble, soit 12 500 €.

> [!METHODE]
> Pour une boucle série réelle, vérifier que la tension disponible à la sortie active couvre la somme des chutes de tension dans les entrées et dans les deux conducteurs. Ce contrôle permet de vérifier que la sortie peut toujours imposer 20 mA.

### Q8

> [!INDICATION]
> Sur le schéma du DTR7, suivre les conducteurs partagés et repérer l’équipement qui prend l’initiative d’un échange.

> [!INDICATION]
> Comparer le métrage de conducteurs du tronc commun avec celui des liaisons individuelles de la Q7. Vérifier ensuite le nombre d’équipements indiqué dans le DTR4.

#### Solution

Sur une liaison RS485, les récepteurs interprètent la **différence de tension** entre les fils A et B. En mode semi-duplex, **deux fils** transportent les données dans les deux sens, à tour de rôle. Avec le protocole décrit dans le DTR7, le maître envoie une requête comportant l’adresse du capteur. Le capteur correspondant émet alors sa réponse sur la même paire. Les équipements partagent ainsi la liaison et un seul émetteur la pilote à un instant donné.

Pour chiffrer l’économie, le modèle de l’exercice retient une paire commune sur le trajet de 500 m. Le métrage de fil se calcule sur le tronc partagé.

$$L_{\mathrm{bus}} = 2d$$

$$L_{\mathrm{bus}} = 1\,000\;\mathrm{m}$$

Au tarif de 0,25 € par mètre de fil, le cuivre du tronc coûte **250 €**.

$$\Delta C = C_{\mathrm{boucle}} - C_{\mathrm{bus}}$$

L’économie sur les conducteurs de transmission est donc de **24 750 €**. Le DTR4 indique 32 émetteurs et 32 récepteurs dans la configuration de référence. Avec ces interfaces, 100 capteurs requièrent au moins quatre segments. Des répéteurs permettent de régénérer le signal et de séparer les charges électriques des segments. Le chiffrage compare le seul cuivre des liaisons de transmission. Le coût de l’installation dépend aussi du matériel et des longueurs des éventuelles dérivations.

Si les 0,25 € s’appliquent au mètre de câble à deux conducteurs, les 500 m de câble du bus coûtent 125 €. L’économie sur les 12 500 € de la Q7 est alors de 12 375 €.

> [!METHODE]
> Justifier la portée du bus en examinant ensemble le débit choisi, la longueur de chaque segment et son adaptation aux extrémités. Le DTR7 signale la dépendance entre vitesse et longueur.

### Q9

> [!INDICATION]
> Relever les niveaux hauts dans les champs PF et pf. Utiliser les indices D0 à D7 pour attribuer aux bits leur poids dans chaque octet.

> [!INDICATION]
> Compter les champs de la trame entière, qui occupent chacun un octet, puis utiliser le nombre de bits transmis par octet donné au DTR7.

#### Solution

Le chronogramme du DTR8 se lit de gauche à droite. Chaque case D0 à D7 code un bit de données. D0 est transmis en premier dans l’octet et a un poids de 1. Avec un niveau haut lu comme un 1, on obtient le relevé suivant.

| Octet | D0 | D1 | D2 | D3 | D4 | D5 | D6 | D7 | Valeur décimale |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Nombre d’octets de mesure | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| Poids fort PF | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Poids faible pf | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 7 |

Les bits actifs de l’octet faible ont pour poids 1, 2 et 4. Pour reconstituer la valeur numérique $n$ sur 16 bits, le poids de l’octet fort dans le nombre entier est $2^8$.

$$n = 2^8\,\mathrm{PF} + \mathrm{pf}$$

$$n = 256\times 1+7$$

$$\boxed{T = 263\;{}^\circ\mathrm{C}}$$

La trame réponse contient trois octets avant la mesure (adresse, code de fonction et nombre d’octets de mesure), les deux octets de la mesure, puis deux octets de CRC. Chacun comporte huit bits de données, un bit de début et un bit d’arrêt sur le bus.

$$N_{\mathrm{bits}} = 7 \times (8+1+1)$$

$$\boxed{N_{\mathrm{bits}} = 70\;\mathrm{bits}}$$

Le débit imposé pour ce calcul est $10^6$ bits par seconde. Chaque bit occupe 1 µs. Pour la réponse, on calcule le temps d’émission cumulé de ses bits.

$$t = \frac{N_{\mathrm{bits}}}{D}$$

$$t = \frac{70}{10^6}\;\mathrm{s}$$

$$\boxed{t = 70\;\mu\mathrm{s}}$$

> [!PIEGE]
> Le premier bit de données rencontré dans chaque octet a le poids le plus faible. Pour le temps d’émission, compter également les bits d’encadrement, y compris ceux des octets de contrôle.

### Q10

> [!INDICATION]
> Appuyer la conclusion sur un résultat de câblage et sur une propriété de la transmission numérique. Préciser ce qu’il faut valider pour l’installation réelle.

#### Solution

Le **RS485 est pertinent pour moderniser l’acquisition**. Les capteurs adressés utilisent une liaison commune et la supervision peut identifier la provenance de chaque valeur. La transmission différentielle aide à limiter l’effet des perturbations reçues en commun sur les deux fils. Le CRC prévu dans le protocole permet de détecter des erreurs dans une réponse. Les données recueillies aident à suivre les débits, températures et pressions et à repérer une dérive du procédé.

Dans le bilan simplifié des Q7 et Q8, le métrage de conducteur passe de 100 000 m à 1 000 m. La baisse des besoins en cuivre et du coût de câblage constitue l’intérêt environnemental et économique du remplacement. Pour une installation sur 500 m, la conclusion suppose de vérifier **la compatibilité des équipements, la segmentation, l’adaptation des lignes et le débit utilisable** sur le trajet.

## Bilan

Pour un bilan énergétique, partir des masses et des PCI, puis comparer l’énergie utile et l’énergie consommée sur la même période. Pour expliquer l’intérêt de la bagasse, relier sa valorisation locale à la saisonnalité de l’approvisionnement. En transmission, les calculs reposent sur trois lectures distinctes des documents, l’étendue de la caractéristique du capteur, le métrage des fils et l’encadrement des octets de la trame.
