# Bac technologique STI2D — Bac STI2D 2I2D SIN 2025 - Station de traitement des eaux usées 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/15820c90dc4884a615d8307ca1f654524369252a#diff-0bf615b7f6bb1d893e8ad791db49d1a6115c5a8fb0a1415ec8881bc45b125bd6) |

## Présentation du sujet

L’épreuve 2I2D du 10 septembre 2025 dure 4 heures. Le sujet numérote 35 pages et propose **35 questions** à traiter en deux parties indépendantes sur des copies séparées. La calculatrice en mode examen ou sans mémoire est autorisée.

- La **partie commune** vaut 12 points, pour 2 h 30 indicatives. Elle demande de vérifier l’implantation de la station de la Feyssine et de comparer deux traitements des boues. Elle aborde ensuite l’adressage des bornes de sécurité, la centrifugation et la résistance du sol sous la torchère.
- La **partie spécifique SIN** vaut 8 points, pour 1 h 30 indicative. Elle suit la température du digesteur de la sonde à la supervision, en passant par le conditionnement, la numérisation, le bus de terrain et les alarmes programmées en Python.

Les calculs de surface, de conversion binaire, de quantum et de stockage sont abordables dès que les unités sont identifiées. La lecture de la trame et des diagrammes demande davantage d’attention. Garder quelques minutes pour vérifier les reports sur les documents-réponses, en particulier les signes du DR2 et l’ordre des bits du DRS5. Essayer chaque question avant d’ouvrir son indication, puis reprendre le raisonnement avant de lire la solution.

## Partie commune

La station de la Feyssine, en service depuis 2011, traite les eaux usées et valorise une partie des boues dans son unité de méthanisation. Les questions conduisent du choix du site aux vérifications d’équipements.

## Partie 1 — Comment la station de la Feyssine permet de répondre aux besoins de la métropole ?

La **DBO₅**, demande biochimique en oxygène sur cinq jours, sert d’indicateur de la charge polluante. La charge nominale est la capacité de traitement prévue pour la station. Une fois cette capacité fixée, le **dimensionnement** consiste à convertir des valeurs unitaires en besoins pour la station entière.

### Q1.1

> [!INDICATION]
> Repérer sur le DT1 la limite de dimensionnement, puis lire la position des barres des années qui précèdent la mise en service.

> [!INDICATION]
> Relier l’évolution de la population et la capacité de traitement disponible.

#### Solution

Dans le DT1, les barres de DBO₅ entrante de 2006 à 2010 sont au-dessus de la charge nominale. **La station de Saint-Fons était saturée avant 2011.** La station de la Feyssine apporte une capacité de traitement supplémentaire et déleste Saint-Fons. Elle permet ainsi d’accompagner la croissance démographique et de respecter les exigences de traitement des eaux usées. Après sa mise en service en 2011, les barres de Saint-Fons passent sous la charge nominale sur la période présentée.

> [!METHODE]
> Sur un graphique qui comporte une série mesurée et une limite de dimensionnement, situer la série par rapport à la limite avant d’interpréter son évolution. Ici, la population croît de 100 000 habitants entre 2011 et 2021. Cette évolution explique l’intérêt d’une marge de traitement à l’échelle de la métropole.

### Q1.2

> [!INDICATION]
> Transformer chaque exigence du DT2 en un élément précis à repérer sur le plan du DT3.

#### Solution

| Exigence du DT2 | Caractéristique du terrain lue dans le DT3 |
| --- | --- |
| Accès pour les semi-remorques | Le site est proche du boulevard périphérique à deux fois deux voies. |
| Rejet des eaux traitées dans un cours d’eau | La station est en bordure du Rhône. |
| Collecte des effluents | Un collecteur d’égout passe à proximité. |
| Réduction des nuisances pour les riverains | La station est à l’écart des zones d’habitation figurées sur le plan, près des parcs naturels. |

**Le site répond aux quatre exigences d’implantation représentées.**

> [!METHODE]
> Lire la légende du plan. Le trait de l’égout renseigne sur l’arrivée des effluents. La localisation du fleuve renseigne sur l’évacuation de l’eau après traitement.

### Q1.3

> [!INDICATION]
> Repérer dans le DT4 quelle grandeur est rapportée à un équivalent-habitant et quelle grandeur est rapportée à un kilogramme de DBO₅.

> [!INDICATION]
> Vérifier dans quelle unité le DR1 attend le coût avant de reporter le produit.

#### Solution

La surface et l’investissement se calculent en multipliant la donnée unitaire du DT4 par la capacité de 300 000 équivalents-habitants. L’énergie se calcule avec la masse de DBO₅ éliminée, soit 17 100 kg.

| Case du DR1 | Calcul | Valeur à reporter |
| --- | --- | --- |
| Surface du filtre planté de roseaux | $10 \times 300\,000$ | **3 000 000 m²** |
| Énergie consommée par le traitement à boues activées | $3{,}2 \times 17\,100$ | **54 720 kW·h** |
| Investissement pour le biofiltre | $2\,142 \times 300\,000$ | **642,6 M€** |

Le dernier produit donne 642 600 000 € avant conversion en millions d’euros.

> [!METHODE]
> Pour choisir un multiplicateur, lire le dénominateur de l’unité. Une donnée en m² par équivalent-habitant, multipliée par la capacité en équivalents-habitants, donne une surface en m². Le même raisonnement avec les kilogrammes de DBO₅ donne l’énergie en kW·h.

### Q1.4

> [!INDICATION]
> Éliminer les procédés incompatibles avec l’emprise disponible, puis chercher dans le DR1 les deux critères qui départagent les procédés restants.

#### Solution

Le filtre planté de roseaux exige 3 000 000 m², ce qui excède les 400 000 m² disponibles. Le traitement à boues activées et le biofiltre tiennent sur le terrain avec respectivement 318 000 m² et 75 000 m². Parmi les procédés qui tiennent sur le terrain, **les boues activées à aération prolongée** demandent le plus faible investissement (68,4 M€ contre 642,6 M€) et la plus faible consommation d’énergie (54 720 kW·h contre 76 950 kW·h).

La solution retenue laisse une marge de surface de **82 000 m²**. Cette marge est la différence entre l’emprise disponible et la surface estimée pour les boues activées.

> [!PIEGE]
> La plus faible emprise renseigne sur la compacité. Pour décider ici, il faut aussi comparer les coûts et les consommations des procédés implantables.

## Partie 2 — Comment la digestion des boues permet d’améliorer les performances d’une STEU dans une démarche de développement durable ?

Un diagramme de blocs internes, ou **ibd**, décrit les échanges entre composants et avec leur environnement. Le bilan d’émissions utilise des facteurs en kilogrammes équivalent CO₂ par unité d’énergie. La **siccité** désigne la proportion de matière sèche dans la boue. Elle augmente lorsque le traitement retire de l’eau.

### Q2.1

> [!INDICATION]
> Dans la légende du DT5, identifier le tracé des flux d’énergie. Suivre chacun de ces traits jusqu’à la frontière du bloc représentant la station.

#### Solution

On suit les traits pleins du DT5 qui traversent la limite de chaque station.

| Type de STEU | Flux d’énergie entrants | Flux d’énergie sortants |
| --- | --- | --- |
| Type 1, sans digestion | **Énergie électrique** | **Aucun flux d’énergie sortant figuré** |
| Type 2, avec digestion | **Énergie électrique et gaz naturel du réseau GRDF** | **Énergie du biogaz réinjecté sur le réseau GRDF et énergie thermique perdue à la torchère en cas de surpression** |

Le biogaz utilisé pour chauffer le digesteur constitue un flux interne. Les boues évacuées sont représentées par un flux de matière.

> [!METHODE]
> Fixer d’abord le périmètre du bilan. Une flèche qui relie deux blocs à l’intérieur de la station décrit un transfert interne. Un même vecteur énergétique peut ainsi avoir une part consommée sur place et une part exportée.

### Q2.2

> [!INDICATION]
> Chercher l’opération qui fait disparaître les kW·h quand on combine la consommation annuelle et le facteur exprimé par kW·h.

#### Solution

L’émission annuelle est le produit de l’énergie électrique consommée par le facteur d’émission.

$$I_{\mathrm{elec,1}} = 6\,160\,000 \times 0{,}1$$

On reporte **616 000 kg éq. CO₂/an** dans la colonne du type 1 à la ligne (1) du DR2.

### Q2.3

> [!INDICATION]
> Faire le même raisonnement d’unités que pour l’électricité, puis déterminer le signe du poste en lisant l’intitulé et la présentation de la ligne (4).

#### Solution

Le crédit d’émissions est le produit de l’énergie annuelle du biogaz réinjecté par le facteur donné. Il se retranche du bilan du type 2.

$$I_{\mathrm{biogaz,2}} = -5\,296\,000 \times 0{,}2$$

L’impact à la ligne (4) vaut **−1 059 200 kg éq. CO₂/an**. Dans le DR2, le signe moins est déjà imprimé, il faut donc inscrire **1 059 200** dans la case du type 2. L’énergie indiquée est de 5 296 000 kW·h/an et l’impact est nul pour le type 1.

> [!PIEGE]
> Distinguer la valeur signée du poste et le nombre à inscrire sur le document-réponse. Dans une case dont le signe figure déjà devant les pointillés, on inscrit la valeur absolue du poste.

### Q2.4

> [!INDICATION]
> Dans chaque colonne, relever les cinq postes avec leurs signes.

> [!INDICATION]
> Rapporter l’écart au total de la configuration de référence. Chercher aussi dans l’énoncé les effets de la digestion sur les recettes de la station et sur la vie des riverains.

#### Solution

L’impact total est la somme algébrique des postes (1) à (5).

| Type de STEU | Somme des cinq postes | Total en kg éq. CO₂/an |
| --- | --- | ---: |
| Type 1 | $616\,000 + 0 + 89\,005 + 0 + 575\,600$ | **1 280 605** |
| Type 2 | $760\,000 + 1\,284\,700 + 9\,767 - 1\,059\,200 - 106\,000$ | **889 267** |

La digestion avec valorisation réduit le bilan du DR2 de **391 338 kg éq. CO₂/an**, soit environ **31 %** du total du type 1. La réinjection du biogaz et la valorisation des boues en combustible compensent une partie des émissions. Le transport des boues diminue également, avec 91 allers-retours contre 2 665.

La vente du biogaz après filtration peut procurer une recette à la station. Pour les riverains, la digestion réduit les nuisances olfactives.

On peut contrôler la somme du type 2 en regroupant les termes. Les trois postes émetteurs totalisent 2 054 467 kg éq. CO₂/an. Les deux crédits représentent 1 165 200 kg éq. CO₂/an à déduire.

Le transport et la valorisation sont liés au devenir des boues. La siccité passe de 21,6 % à 89 % après digestion et séchage d’après le sujet. Une boue plus sèche contient moins d’eau par kilogramme de produit et le sujet prévoit de l’employer comme combustible.

## Partie 3 — Comment la maîtrise de l’information permet de garantir la sécurité des personnes ?

Une adresse **IPv4** contient 32 bits répartis en quatre octets. Le masque délimite le préfixe du réseau et les bits qui servent à identifier un hôte. Il faut ensuite tenir compte des plages affectées à chaque usage par l’administrateur.

### Q3.1

> [!INDICATION]
> Écrire le masque en binaire ou compter les octets entièrement à 255. Repérer les positions réservées à l’hôte.

> [!INDICATION]
> Pour chaque octet de l’adresse, attribuer à chaque bit son poids de droite à gauche, puis additionner les poids utiles.

#### Solution

Le masque 255.255.0.0 est un masque **/16**. Les 16 bits restants identifient l’hôte. En retranchant l’adresse du réseau et celle de diffusion, on obtient

$$\boxed{N_{\mathrm{h}} = 2^{16} - 2}$$

Le réseau peut donc contenir **65 534 hôtes**. On convertit séparément les quatre octets du DT6.

| Octet binaire | Somme des poids des bits à 1 | Valeur décimale |
| --- | --- | ---: |
| 10101100 | $128 + 32 + 8 + 4$ | 172 |
| 00010000 | $16$ | 16 |
| 00110010 | $32 + 16 + 2$ | 50 |
| 11001000 | $128 + 64 + 8$ | 200 |

L’adresse de la borne n°1 est **172.16.50.200**.

Les deux adresses retranchées sont `172.16.0.0` pour le réseau et `172.16.255.255` pour la diffusion. Elles correspondent respectivement aux seize bits d’hôte tous à 0 et tous à 1.

> [!PIEGE]
> Une adresse IPv4 s’écrit en décimal pointé. Chaque octet prend une valeur comprise entre 0 et 255. Le découpage en quatre octets doit être conservé depuis le binaire.

### Q3.2

> [!INDICATION]
> Comparer l’adresse que l’on propose à la plage Wi-Fi du DT6, au préfixe du réseau et à l’adresse de la première borne.

#### Solution

**172.16.50.201** est une adresse possible pour la borne n°2, sous réserve qu’elle soit libre. Elle appartient au réseau 172.16.0.0/16 et se trouve dans la plage réservée aux bornes selon le DT6, de **172.16.50.0 à 172.16.50.255**. Elle est distincte de l’adresse de la borne n°1.

> [!METHODE]
> Le masque fixe la partie réseau de l’adresse. Une plage d’affectation peut imposer des valeurs supplémentaires dans la partie hôte. Dans ce cas, le DT6 impose aussi le troisième octet pour réserver le groupe Wi-Fi.

### Q3.3

> [!INDICATION]
> Relier le nombre de bornes aux possibilités d’adressage. Puis indiquer ce que la couverture radio apporte au porteur du détecteur en cas d’exposition.

#### Solution

La plage réservée offre **256 adresses** dans le réseau /16, ce qui permet d’adresser les **150 bornes** de l’installation. Les bornes sont déployées pour couvrir le site et transmettre en temps réel les données des détecteurs multigaz au réseau de supervision. **Le dispositif permet de détecter une exposition à des gaz nocifs et de donner l’alerte pour intervenir rapidement.**

## Partie 4 — Comment justifier l’utilisation d’un séparateur de boues biologiques ?

Dans la **chaîne de puissance**, chaque bloc module, convertit, transmet ou utilise l’énergie. En centrifugation, l’accélération associée à la rotation dépend du rayon et du carré de la vitesse angulaire. La force du modèle s’obtient en multipliant cette accélération par la masse.

### Q4.1

> [!INDICATION]
> Repérer le bloc qui convertit l’énergie. Suivre la chaîne en amont et en aval de ce bloc jusqu’aux deux organes en rotation.

#### Solution

| Emplacement sur le DR3 | Nature du flux |
| --- | --- |
| Sortie du variateur vers le moteur | **Énergie électrique** |
| Sortie du moteur vers le multiplicateur à arbres parallèles | **Énergie mécanique de rotation** |
| Sortie du multiplicateur vers le bol et la vis conique, au niveau de la branche repérée vers la vis | **Énergie mécanique de rotation** |

Le variateur module l’alimentation électrique. Le moteur la convertit en énergie mécanique, que le multiplicateur transmet.

> [!METHODE]
> La fonction « moduler » fait varier les caractéristiques de l’énergie fournie. La fonction « transmettre » achemine l’énergie de la source mécanique aux organes qui agissent, avec éventuellement un changement de vitesse ou de couple.

### Q4.2

> [!INDICATION]
> Remplacer les tours par une mesure d’angle et la minute par une durée en secondes.

#### Solution

Un tour correspond à $2\pi$ radians et une minute à 60 secondes. Pour une fréquence $n$ en tours par minute,

$$\Omega_{\mathrm{bol}} = \frac{2\pi n}{60}$$

Avec 2 600 tr/min, on obtient

$$\boxed{\Omega_{\mathrm{bol}} \simeq 272\ \mathrm{rad\cdot s^{-1}}}$$

On peut effectuer les conversions en deux étapes. En divisant par 60, on passe à environ 43,3 tours par seconde. En multipliant ce résultat par le nombre de radians d’un tour, on obtient la vitesse angulaire en radians par seconde.

### Q4.3

> [!INDICATION]
> Dans la fiche DT7, identifier la grandeur qui représente la masse des boues. Reprendre la vitesse indiquée par la consigne juste avant cette question.

#### Solution

Le DT7 modélise la masse des boues par le produit de leur masse volumique par le volume du bol. La force du modèle vaut

$$F_{\mathrm{cb}} = \rho_{\mathrm{boues}} V_{\mathrm{bol}} R_{\mathrm{bol}}\Omega_{\mathrm{bol}}^2$$

Avec la vitesse de 300 rad/s imposée pour cette question,

$$F_{\mathrm{cb}} = 1\,200 \times 1 \times 0{,}335 \times 300^2\ \mathrm{N}$$

$$\boxed{F_{\mathrm{cb}} = 36\,180\ \mathrm{kN}}$$

> [!PIEGE]
> La valeur de vitesse à utiliser est celle imposée pour la suite par l’énoncé. La force varie comme le carré de cette vitesse. Le produit obtenu en unités SI est en newtons, puis on le divise par 1 000 pour le convertir en kilonewtons.

### Q4.4

> [!INDICATION]
> Comparer les deux forces dans la même unité. Relier ensuite leur écart aux positions de l’eau et des boues dans le bol.

#### Solution

La force sur les boues vaut 36 180 kN, contre 30 200 kN pour l’eau. Elle est **environ 1,20 fois plus élevée**. Les boues, plus denses, se concentrent près de la paroi du bol où la vis les récupère. L’eau reste plus près de l’axe et est évacuée séparément. **La différence de masse volumique permet donc la séparation par centrifugation.**

Dans le modèle, le volume, le rayon et la vitesse sont fixés. La masse volumique suffit alors à expliquer l’écart des forces. La rotation produit une séparation radiale. La vis exploite ensuite cette séparation pour déplacer les boues vers leur sortie.

## Partie 5 — Peut-on valider l’implantation d’une torchère ?

Le volume d’un cylindre est le produit de l’aire de sa base par sa hauteur. Le poids est une force qui dépend de la masse et de l’intensité de pesanteur. Une **contrainte moyenne de compression** rapporte une force normale à la surface qu’elle charge. Un pascal correspond à un newton par mètre carré.

### Q5.1

> [!INDICATION]
> Décomposer le fût simplifié en deux cylindres de même hauteur et calculer la différence de leurs volumes.

> [!INDICATION]
> Sur une coupe selon un diamètre, compter les parois traversées en allant d’un bord extérieur à l’autre.

#### Solution

L’épaisseur de la paroi est de 0,010 m. Le diamètre intérieur vaut $D_{\mathrm{i}} = D - 2e$, soit **1,480 m**. Le volume d’inox est le produit de la hauteur par l’aire de la couronne.

$$V_{\text{fût}} = \frac{\pi H}{4}\left(D^2 - D_{\mathrm{i}}^2\right)$$

Pour une hauteur de 7 m et un diamètre extérieur de 1,500 m,

$$\boxed{V_{\text{fût}} \simeq 0{,}328\ \mathrm{m^3}}$$

> [!PIEGE]
> Le plan mélange les millimètres et les mètres. Convertir toutes les longueurs avant de mettre les diamètres au carré. Une différence d’aires multipliée par la hauteur donne bien un volume.

### Q5.2

> [!INDICATION]
> Passer du volume d’inox à la masse du fût. Recenser ensuite les éléments dont le poids est transmis aux quatre cornières.

> [!INDICATION]
> Convertir la masse portée en force avant d’appliquer l’hypothèse de répartition uniforme entre les supports.

#### Solution

La masse du fût est obtenue avec la masse volumique de l’inox 316, soit 8 000 kg/m³.

$$m_{\text{fût}} = \rho_{\mathrm{inox}} V_{\text{fût}}$$

En conservant le volume non arrondi de la Q5.1 ($0{,}327668\ldots\ \mathrm{m^3}$), on obtient une masse d’environ **2 621 kg**. En supposant le poids du fût et des 1 250 kg d’équipements réparti uniformément sur les quatre cornières, la charge par cornière vaut

$$P_{\mathrm{c}} = \frac{(m_{\text{fût}} + m_{\text{équip.}})g}{4}$$

Avec $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$ et le volume calculé à la question précédente,

$$\boxed{P_{\mathrm{c}} \simeq 9{,}49\ \mathrm{kN}}$$

Le poids total transmis aux cornières est d’environ **38,0 kN**. La division par quatre donne la charge par support. Les masses s’additionnent en kilogrammes. Le facteur $g$ convertit leur somme en poids exprimé en newtons.

### Q5.3

> [!INDICATION]
> Lire les cotes extérieures de la dalle sur la vue de dessus du DT8. Repérer dans l’énoncé le poids correspondant à l’ensemble qui repose sur le sol.

> [!INDICATION]
> Calculer l’effort rapporté à la surface, puis réunir les deux données de contrainte dans la même unité.

#### Solution

Sur le plan du DT8, la dalle mesure 4,00 m sur 2,50 m. En multipliant sa longueur par sa largeur, on trouve une aire $S$ de **10,0 m²**. Pour la dalle équipée de poids $P_{\mathrm{dalle}} = 200\,000\ \mathrm{N}$, la contrainte moyenne de compression du sol vaut

$$\sigma_{\mathrm{sol}} = \frac{P_{\mathrm{dalle}}}{S}$$

$$\sigma_{\mathrm{sol}} = 20\,000\ \mathrm{Pa}$$

La contrainte de **0,020 MPa** est inférieure à la valeur admissible de 0,10 MPa. **Le sol peut supporter la dalle équipée dans ce modèle.**

La limite de 0,1 MPa représente 100 000 Pa. Le calcul donne une contrainte qui atteint **20 % de cette limite**.

> [!PIEGE]
> Choisir l’aire du contact étudié. Sous la dalle, la charge de 200 000 N se répartit sur son emprise. La charge d’une cornière correspond à un autre contact.

### Q5.4

> [!INDICATION]
> Reprendre les deux façons d’évacuer l’excédent de gaz données dans l’énoncé. Pour la faisabilité, réutiliser le critère de compression vérifié à la question précédente.

#### Solution

La torchère permet de traiter les excédents de méthane en les brûlant. La combustion le transforme en dioxyde de carbone et en eau. Le dioxyde de carbone ayant un pouvoir de réchauffement plus faible que le méthane, cela limite l’impact climatique par rapport à son rejet direct. **La torchère est utile et son implantation est compatible avec la résistance du sol sous la dalle existante.**

Il reste à vérifier que la dalle elle-même peut supporter les **9,49 kN par cornière** calculés en Q5.2. Le sujet donne la contrainte admissible du sol, mais aucune charge admissible pour la dalle au droit des appuis.

Le stockage tampon et la réinjection sont le mode normal de valorisation du biogaz décrit dans le sujet. La torchère intervient en cas d’excédent.

## Partie enseignement spécifique — Systèmes d’information et numérique

La stabilité thermique du digesteur contribue à une production régulière de biogaz. La mesure doit être assez fine, parvenir jusqu’à la supervision et alimenter des règles d’alarme.

## Partie A — Comment maîtriser la température au sein du digesteur pour garantir son bon fonctionnement ?

Une grandeur analogique varie continûment. Un **convertisseur analogique-numérique (CAN)** associe une plage de tension à des codes discrets. Le **quantum** est l’écart de tension entre deux niveaux successifs. La résolution de la chaîne exprime ce pas dans l’unité de la grandeur d’origine. Un filtre peut atténuer certaines fréquences tout en laissant passer les autres.

### QA.1

> [!INDICATION]
> Suivre le chemin de la température du digesteur jusqu’à l’affichage et à la supervision. Donner à chaque groupe de composants un verbe qui décrit son rôle.

> [!INDICATION]
> Croiser la position des flèches du DRS1 avec les unités du DRS2 pour identifier les quatre flux.

#### Solution

Dans le DRS1, les trois blocs fonctionnels se lisent de gauche à droite.

| Bloc | Fonction à inscrire |
| --- | --- |
| Sonde PT100 | **Acquérir** la température avec une sonde dont la résistance varie |
| Pont de Wheatstone, amplificateur, filtre et CAN | **Traiter** le signal issu de la sonde en le conditionnant et en le numérisant |
| Traitement, liaison PROFIBUS-PA et afficheur | **Communiquer** la mesure à la supervision et à l’opérateur |

| Repère | Nature de l’information |
| --- | --- |
| F1 | **Grandeur physique** de température du digesteur |
| F2 | **Résistance électrique variable**, grandeur analogique en sortie de sonde |
| F3 | **Tension analogique** conditionnée à l’entrée du CAN |
| F4 | **Information numérique** en sortie du CAN |

> [!METHODE]
> L’unité est un indice sur le type d’information. Avant la sonde, on décrit la grandeur à mesurer. À la sortie de la sonde, on décrit la grandeur électrique qui en est l’image. Observer ensuite de quel côté du convertisseur se trouve le flux demandé.

### QA.2

> [!INDICATION]
> Lire les bornes de température et de tension, puis utiliser la caractéristique de la sonde pour remonter des températures extrêmes aux résistances correspondantes.

> [!INDICATION]
> Pour la sortie du CAN, compter les combinaisons possibles et repérer à quelle valeur commence la numérotation des codes.

#### Solution

Les bornes de F2 se lisent sur la caractéristique de la PT100 aux températures extrêmes. Le CAN donne $2^{15}$ codes distincts, dont le premier est zéro.

| Flux | Minimum | Maximum | Unité |
| --- | ---: | ---: | --- |
| F1 | −50 | 400 | °C |
| F2 | ≈ 80 | ≈ 255 | Ω |
| F3 | 0 | 5 | V |
| F4 | 0 | 32 767 | Sans unité |

La lecture du graphique de résistance repose sur les projections aux deux extrémités de la droite du DTS2. Les deux nombres sont donc approchés. Pour le CAN, 15 bits permettent exactement 32 768 codes, de 0 à 32 767.

### QA.3

> [!INDICATION]
> Comparer les échelles verticales des trois relevés pour repérer l’effet de l’amplification.

> [!INDICATION]
> Entre l’entrée et la sortie du filtre, observer séparément la tendance lente et les fluctuations rapides.

#### Solution

**Amplification, entrée n°3 et sortie n°1.** Le relevé n°3 est de l’ordre de quelques millivolts. Le relevé n°1 atteint quelques volts et présente la même évolution avec des fluctuations rapides encore visibles.

**Filtre passe-bas.** Entre le relevé n°1 et le n°2, la variation lente de tension est conservée et les fluctuations rapides sont atténuées.

> [!METHODE]
> Sur deux relevés ayant des échelles verticales différentes, commencer par lire une valeur en volts sur chaque axe. Une variation peut occuper la même hauteur sur deux graphes avec des amplitudes physiques très différentes.

### QA.4

> [!INDICATION]
> Dans la formule du DTS2, le dénominateur compte les intervalles entre les codes extrêmes. Prendre la différence entre les tensions extrêmes et convertir le quantum dans l’unité demandée.

#### Solution

Le DTS2 répartit l’étendue de 5 V entre le code zéro et le code $2^{15}-1$. Pour un CAN de $N$ bits, le quantum en tension s’écrit

$$q = \frac{\mathrm{EM}_{\mathrm{CAN}}}{2^N - 1}$$

Avec 5 000 mV d’étendue et 15 bits,

$$\boxed{q \simeq 0{,}153\ \mathrm{mV}}$$

> [!METHODE]
> Chaque code représente un niveau. Le nombre d’intervalles est inférieur d’une unité au nombre de niveaux quand les deux bornes sont associées aux codes extrêmes. Cette convention explique le dénominateur utilisé par le DTS2.

### QA.5

> [!INDICATION]
> Lire dans le DTS2 combien de degrés sont représentés par la plage complète du CAN. Ramener cet écart au petit pas de tension indiqué pour cette question.

#### Solution

Le conditionnement associe à l’étendue de température $\Delta T$ de 450 °C une étendue en tension de 5 V. La résolution en température vaut

$$R = q \frac{\Delta T}{\mathrm{EM}_{\mathrm{CAN}}}$$

Avec le quantum imposé de 0,16 mV, soit 0,00016 V,

$$R = 0{,}00016 \times \frac{450}{5}\ {}^\circ\mathrm{C}$$

$$\boxed{R = 0{,}0144\ {}^\circ\mathrm{C}}$$

Une autre lecture consiste à calculer la sensibilité de la caractéristique, soit environ 11,1 mV/°C. En divisant le quantum de 0,16 mV par cette sensibilité, on obtient le même pas en degrés Celsius.

> [!PIEGE]
> L’étendue de la sonde est la différence entre la température haute et la température basse. Ici, le passage par une température basse négative augmente l’étendue.

### QA.6

> [!INDICATION]
> Repérer dans le DTS4 les deux exigences associées à la mesure. Comparer chacune à la donnée correspondante du calcul ou de la fiche de la sonde.

#### Solution

Le DTS4 demande une résolution de 0,02 °C et un temps de réponse à 90 % inférieur à 30 s. La résolution calculée est de **0,0144 °C**, plus fine que celle exigée. Le temps de réponse donné par le DTS1 est de **21 s**, ce qui respecte également le seuil. La gamme de −50 °C à 400 °C couvre la plage de fonctionnement de 35 °C à 37 °C. **La chaîne de mesure satisfait les exigences étudiées.**

Le temps de réponse à 90 % indique combien de temps la mesure met à atteindre 90 % d’une variation brusque. La résolution indique la plus petite variation distinguée par la chaîne. Ces deux paramètres évaluent respectivement la rapidité et la finesse de la mesure.

## Partie B — Comment garantir la transmission des informations et la sécurité du site ?

Le choix d’un **bus de terrain** dépend des conditions d’installation, de la distance et du débit requis. Pour calculer une durée de transmission, on compte tous les bits envoyés, y compris ceux qui encadrent les données. On lit ensuite la signification des octets à l’aide de la structure de trame donnée.

### QB.1

> [!INDICATION]
> Lire l’exigence de transmission sur le diagramme du DTS4 et relever dans le texte la longueur de liaison nécessaire.

> [!INDICATION]
> Filtrer les solutions du DTS5 par leur compatibilité avec la zone demandée, puis vérifier le débit et la portée.

#### Solution

L’exigence 5.3.3 du DTS4 fixe un débit **strictement supérieur à 10 kbit/s**. Le PROFIBUS-PA est compatible **ATEX zone 0 (II 1G)**. Selon le DTS5, ses **31,2 kbit/s** dépassent le seuil et ses **1 900 m** de portée maximale couvrent les 200 m requis. HART est également compatible avec la zone 0 dans le tableau, mais son débit de 3,6 kbit/s est insuffisant. **Le choix du PROFIBUS-PA satisfait les trois critères.**

Dans le comparatif, Ethernet et PROFIBUS-DP sont donnés pour la zone 1 et MODBUS pour la zone 2. Ils sont donc écartés dès le test ATEX. Parmi les deux solutions de zone 0, la portée convient dans les deux cas et le débit départage les candidats.

### QB.2

> [!INDICATION]
> Décomposer l’adresse comme une somme de puissances de deux. Lire le sens dans lequel les poids sont disposés sur le DRS4.

#### Solution

Dans la décomposition $89 = 64 + 16 + 8 + 1$, seuls ces quatre poids sont actifs. L’adresse écrite sur sept bits, du bit de poids fort au bit de poids faible, est **1011001**.

| Poids du DIP dans le DRS4 | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Position | ON | OFF | OFF | ON | ON | OFF | ON |

On grise la moitié basse de **SW–HW** pour sélectionner **HW**, et la moitié haute de **ADDR ACTIVE** pour sélectionner **ON**.

> [!PIEGE]
> En écriture binaire usuelle, le bit de poids fort est à gauche. Sur le document-réponse, le DIP de poids faible est à gauche. Reporter les bits en associant chaque poids à son commutateur.

### QB.3

> [!INDICATION]
> Trouver le temps correspondant à un bit à partir du débit du DTS6.

> [!INDICATION]
> Compter les bits de service qui s’ajoutent au contenu de chaque octet avant de calculer la durée de la trame.

#### Solution

La durée d’un bit est l’inverse du débit $D_{\mathrm{b}}$ fixé à 31 250 bit/s dans le DTS6.

$$t_{\mathrm{bit}} = \frac{1}{D_{\mathrm{b}}}$$

$$\boxed{t_{\mathrm{bit}} = 32\ \mathrm{\mu s}}$$

Chaque octet demande **11 bits** sur le bus, avec un bit de début, huit bits de données, un bit de parité et un bit d’arrêt. La durée pour 14 octets, soit 154 bits, vaut

$$t_{\mathrm{trame}} = 14 \times 11 \times t_{\mathrm{bit}}$$

$$\boxed{t_{\mathrm{trame}} = 4{,}928\ \mathrm{ms}}$$

Avec 154 intervalles de 32 µs, la durée est de 4 928 µs. On divise par 1 000 pour passer aux millisecondes. Le calcul porte sur l’émission des bits de la trame décrite dans le sujet.

### QB.4

> [!INDICATION]
> Identifier l’équipement qui envoie la trame de réponse, puis repérer quel champ transporte son adresse.

> [!INDICATION]
> Écrire les huit bits de l’adresse. Les placer dans l’ordre du DTS6, puis ajouter le bit qui rend paire la somme des bits à 1 dans les données et la parité.

#### Solution

Le capteur émet la réponse. Le champ SA, troisième octet de la trame, porte donc **0x59**. Cet octet s’écrit **01011001** en binaire usuel. Il contient quatre bits à 1, donc le bit de parité paire vaut 0. Pour compléter le DRS5, on place les valeurs dans l’ordre temporel suivant.

| Début | D0 | D1 | D2 | D3 | D4 | D5 | D6 | D7 | Parité | Arrêt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 1 |

### QB.5

> [!INDICATION]
> Repérer où commence la charge de données dans le DTS7. Suivre la flèche du DRS5 pour lire les octets dans le bon ordre.

> [!INDICATION]
> Chercher chaque octet dans la colonne hexadécimale du DTS8 et conserver tous les caractères rencontrés, y compris le séparateur et l’unité.

#### Solution

Le DTS7 situe le PDU aux octets 5 à 12. On lit ces octets dans le sens de la flèche sur le DRS5, puis on les traduit avec le DTS8.

| Octet hexadécimal | 30 | 33 | 36 | 2C | 31 | 34 | B0 | 43 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Caractère | 0 | 3 | 6 | , | 1 | 4 | ° | C |

La chaîne est **036,14°C**. La température renvoyée vaut donc **36,14 °C**.

> [!PIEGE]
> L’ordre des octets dans la trame et l’ordre des bits à l’intérieur d’un octet sont deux niveaux de lecture. Les valeurs hexadécimales inscrites sur le DRS5 sont déjà reconstituées. On les traduit dans l’ordre de la trame.

### QB.6

> [!INDICATION]
> Rassembler les résultats sur les zones à risque, la portée et le débit. Comparer la durée de la trame à la période d’acquisition du procédé.

#### Solution

**Le PROFIBUS-PA convient pour transmettre les mesures du digesteur.** Il répond aux exigences de compatibilité ATEX zone 0, de portée et de débit. La transmission de la trame de 14 octets prend environ 4,93 ms, une durée très courte à l’échelle des relevés effectués toutes les 10 s. L’adressage identifie la source et le destinataire et le PDU restitue la mesure de température.

La durée de transmission et le temps de réponse de la sonde caractérisent deux maillons différents. Ici, la durée d’émission sur le bus se compte en millisecondes, tandis que la sonde réagit à une évolution physique à l’échelle de la seconde.

## Partie C — Comment le traitement des informations délivrées par les capteurs permet d’optimiser la surveillance ?

Dans un **diagramme de séquence**, le temps s’écoule de haut en bas. Le fragment `opt` ne s’exécute que si sa condition est vraie. En Python, l’indice d’un élément de liste correspond à son rang en commençant à zéro. Pour dimensionner un stockage, on multiplie un nombre de relevés par la taille d’un relevé.

### QC.1

> [!INDICATION]
> Suivre le scénario dans l’ordre des lignes du programme principal. Repérer à quels participants le script envoie une demande.

> [!INDICATION]
> Attribuer à chaque appel tous les messages qu’il regroupe, y compris un retour de données ou plusieurs tests successifs.

#### Solution

| Ligne du DRS6 | Instruction | Messages correspondants du DTS9 |
| --- | --- | --- |
| 12 | Initialisation de la liste des alarmes | **1** |
| 134 | `read_data_digesteur()` | **2, 3 et 4** — requête de lecture, retour des relevés, calcul des variations |
| 135 | `check_alarms()` | **5, 6, 7 et 8** — tests des seuils et mise à jour des quatre indicateurs |
| 136 | `write_data_alarmes_digesteur()` | **9** — écriture dans la table des alarmes |

### QC.2

> [!INDICATION]
> Repérer la position de l’alarme de seuil bas dans la liste du DRS7. Reprendre la structure du test de seuil haut pour traiter les deux issues du test déjà fourni.

#### Solution

`alarm_Tinf` est le deuxième élément de `alarmes`, donc son indice est 1. La première ligne est déjà fournie dans le DRS7. Dans `check_alarms()`, on complète le test ainsi.

```python
if T < T_sinf:
    alarmes[1] = 1
else:
    alarmes[1] = 0
```

Le seuil bas vaut 35,1 °C. À l’égalité avec le seuil, l’indicateur vaut 0.

On peut vérifier le code avec trois valeurs proches du seuil. À 35,0 °C, l’état est 1. À 35,1 °C ou à 35,2 °C, il est 0. Le `else` remet l’alarme à zéro après le retour à une température au moins égale au seuil.

### QC.3

> [!INDICATION]
> Exprimer les 30 jours dans la même unité que l’intervalle séparant deux relevés de la base de données.

> [!INDICATION]
> Une fois trouvé le nombre de relevés par capteur, tenir compte de la taille d’un relevé et du nombre total de capteurs.

#### Solution

En 30 jours, pour un relevé toutes les 5 minutes, le nombre de relevés par capteur vaut

$$n = \frac{30 \times 24 \times 60}{5}$$

On trouve **8 640 relevés par capteur**. Pour $N = 320$ capteurs et une taille $s = 10$ octets par relevé, le volume de données est

$$V = Nns$$

$$V = 27\,648\,000\ \text{octets}$$

Avec un mégaoctet égal à un million d’octets, il faut **27,648 Mo**, soit environ **28 Mo** pour les relevés.

Pour une capacité exprimée en mébioctets, on divise le même nombre d’octets par $2^{20}$ et on obtient environ 26,37 Mio.

> [!PIEGE]
> Le relevé de supervision, l’exécution du script d’alarme et le stockage des 320 capteurs ont trois cadences. Pour calculer l’espace de la base, on prend la cadence de stockage indiquée à la Q C.3.

### QC.4

> [!INDICATION]
> Décrire ce que l’installation mesure, ce qui déclenche une alarme et ce qui est conservé pour retrouver les événements a posteriori.

#### Solution

La supervision recueille la température, la hauteur des boues et la pression toutes les 10 s. Chaque minute, le script vérifie le seuil bas de 35,1 °C et le seuil haut de 36,9 °C. Il signale aussi les variations absolues qui dépassent 0,2 °C sur 5 min ou 0,8 °C sur 1 h. La base conserve les relevés du site sur 30 jours avant archivage externe, avec un besoin d’environ 28 Mo pour les données calculées. **L’installation assure le suivi des paramètres et le signalement des écarts prévus par le script.**

Les alarmes de variation permettent de repérer une dérive avant le franchissement éventuel d’un seuil haut ou bas. Les variations sont comparées en valeur absolue pour détecter aussi bien un réchauffement qu’un refroidissement. L’historique des relevés permet de retracer l’évolution sur la durée prévue.

## Bilan

- **Comparer des solutions techniques.** Les Q1.3–Q1.4 associent dimensionnement et choix sous contrainte. Les Q2.2–Q2.4 font intervenir les unités d’un facteur d’émission, le signe de chaque poste et une baisse relative rapportée à une référence.
- **Calculer des efforts dans le modèle.** Les Q4.2–Q4.4 font passer des tours par minute aux radians par seconde avant de comparer deux forces. Les Q5.1–Q5.3 enchaînent le volume d’un cylindre creux, le poids réparti entre supports et la pression moyenne sous la dalle.
- **Suivre la chaîne de mesure.** Les QA.1–QA.6 font le lien entre grandeur physique, tension puis code numérique. Revoir le quantum, la conversion en résolution de température et le temps de réponse.
- **Distinguer les représentations de l’information.** Aux Q3.1–Q3.2, le masque permet de lire l’adresse IPv4. Aux QB.2–QB.5, les mêmes poids binaires servent à régler des commutateurs et à écrire un octet. La lecture du DRS5 ajoute la parité, l’ordre temporel des bits et le décodage des caractères.
- **Exploiter la série de relevés.** Les QC.1–QC.4 transposent un diagramme en appels Python, identifient les cas qui activent une alarme et dimensionnent la conservation des relevés. Le cas d’égalité à un seuil et le choix de la cadence de stockage sont deux vérifications à refaire dans les exercices du même type.
