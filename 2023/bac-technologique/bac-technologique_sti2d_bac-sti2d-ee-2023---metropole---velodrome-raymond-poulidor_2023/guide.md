# Bac technologique STI2D — Bac STI2D EE 2023 - Métropole - Vélodrome Raymond Poulidor 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0fdf90de7313e766dd22ae87ad3d8d8b020cbcbc#diff-9a4f2d2a0b3b260414d515a0c9411926de7f1907d9293a8fd3596aa8247691cf) |

## Présentation du sujet

L’épreuve de spécialité Ingénierie, innovation et développement durable, enseignement spécifique Énergies et environnement, s’appuie sur le vélodrome Raymond Poulidor de Bonnac-la-Côte. Elle dure 4 h. La calculatrice est autorisée selon les modalités de l’énoncé. Les deux parties sont indépendantes et s’écrivent sur des copies séparées. Tous les documents réponses sont à rendre, même vierges.

- **Partie commune** (12 points, 2 h 30 indicatives). Les parties 1 à 3 confrontent les choix de piste et de soufflerie à des critères de géométrie, de pression et de débit. Les parties 4 et 5 utilisent des mesures réparties dans le dôme pour établir un diagnostic de condensation et examiner la commande de déshumidification.
- **Partie spécifique** (8 points, 1 h 30 indicative). La partie A suit la chaîne de puissance de la soufflerie et vérifie le secours électrique. La partie B suit l’huile d’un ascenseur hydraulique à la montée et à la descente. La partie C relie les scénarios d’allumage à la puissance électrique, à l’éclairement et à la dépense annuelle.

La difficulté vient surtout des allers-retours entre le dossier sujet, les documents techniques et les documents réponses. Les calculs sont courts, mais le choix de la donnée fait partie du raisonnement. Commencer par cadrer le système étudié et relever les unités. Les questions Q1.3, Q4.1, QA.3, QA.10, QC.2 et QC.6 permettent d’avancer rapidement. Garder du temps pour les tracés, les lectures d’annexes et les conclusions sur les seuils.

## Partie commune

Le projet initial est d’abord évalué à partir de la piste. La couverture ajoute ensuite deux contraintes liées à l’air intérieur, sa surpression et son humidité.

## Partie 1 — Le type de piste et les dimensions du vélodrome sont-ils justifiés ?

Un score pondéré associe à chaque note le poids du critère. Dans un virage circulaire, le rayon fixe la direction normale à la trajectoire. Le triangle de la coupe sert à calculer l’inclinaison de la piste.

### Q1.1

> [!INDICATION]
> Relever dans le DT1 quel procédé présente un avantage pour chacun des cinq critères. Les deux premières colonnes du DR1 donnent la convention de notation.

> [!INDICATION]
> Pour établir le classement, multiplier chaque note par le coefficient de sa colonne, puis additionner les produits par ligne.

#### Solution

Le DT1 indique que le remblai est moins coûteux, s’insère mieux dans le paysage et nécessite moins de béton. L’ossature évite la difficulté du compactage et libère des espaces pour des vestiaires ou du stockage.

| Piste en béton | Prix | Mise en œuvre | Vestiaires ou stockage | Insertion dans le paysage | Bilan carbone | Total pondéré |
|---|---:|---:|---:|---:|---:|---:|
| Coefficient | 5 | 2 | 3 | 4 | 3 | 17 |
| Sur remblai | 1 | 0 | 0 | 1 | 1 | **12** |
| Sur ossature | 0 | 1 | 1 | 0 | 0 | **5** |

Le remblai cumule les pondérations 5, 4 et 3. L’ossature cumule 2 et 3. **Le score de 12 contre 5 justifie le choix du remblai**, sous réserve d’un compactage soigné pour limiter les tassements.

> [!METHODE]
> Une note de 1 rapporte le poids de la colonne et une note de 0 n’apporte aucun point. Modifier les coefficients revient à changer les priorités du choix constructif.

### Q1.2

> [!INDICATION]
> Chercher dans le DR1 un critère sur le budget, un critère sur les émissions liées aux matériaux et un critère qui touche les personnes autour du site.

#### Solution

| Pilier | Critère du DR1 | Justification |
|---|---|---|
| Économique | **Prix** | Il pèse sur le budget de la construction. |
| Écologique | **Bilan carbone** | Il traduit l’impact des émissions de gaz à effet de serre. |
| Sociétal | **Insertion dans le paysage** | Elle contribue à la qualité du cadre de vie des riverains. |

### Q1.3

> [!INDICATION]
> Exprimer en mètres la distance parcourue pendant un demi-tour, puis chercher combien de fois cette longueur tient dans un kilomètre.

> [!INDICATION]
> La condition de la FFC porte sur le caractère entier du quotient obtenu.

#### Solution

Un demi-tour mesure 125 m, soit la moitié de la longueur $L_g$ de 250 m indiquée au DT2. Pour une distance $d$ de 1 000 m, le nombre de demi-tours vaut

$$
N = \frac{d}{L_g/2}
$$

$$
\boxed{N = 8}
$$

**Un kilomètre correspond à huit demi-tours**, ce qui satisfait la règle de la FFC.

### Q1.4

> [!INDICATION]
> Repérer le rayon au point marqué « Cycliste ». Construire la perpendiculaire à ce rayon et choisir le sens de la flèche à l’aide du sens de parcours.

> [!INDICATION]
> Diviser la vitesse de 85 km·h⁻¹ par le nombre de km·h⁻¹ que représente un centimètre.

#### Solution

Le vecteur vitesse a pour origine le point « Cycliste ». Il est tangent à la trajectoire circulaire, donc perpendiculaire au rayon qui joint ce point à $O$. Sur le DR2, le rayon est horizontal et le sens du parcours donne une **flèche verticale vers le haut**.

À l’échelle $k$ de 20 km·h⁻¹ par centimètre, la longueur de la flèche vaut

$$
\ell = \frac{v}{k}
$$

Avec une vitesse de 85 km·h⁻¹, **tracer une flèche de 4,25 cm**.

> [!PIEGE]
> Le rayon de courbure repère la direction perpendiculaire à la vitesse. La longueur du rayon sur le plan relève d’une échelle de distance. Reporter les 4,25 cm avec l’échelle de vitesse.

### Q1.5

> [!INDICATION]
> Sur la coupe, identifier le côté opposé à l’angle et le côté incliné de longueur connue. Chercher le rapport trigonométrique qui utilise ces deux côtés.

> [!INDICATION]
> Régler la calculatrice en degrés pour calculer l’angle. Relever les deux bornes sur le bloc « Piste » du DT2.

#### Solution

Dans la coupe de la page 6, la hauteur de 4,5 m est le côté opposé à $\alpha_p$ et la largeur de piste de 7 m est l’hypoténuse. En notant $h$ la hauteur et $L$ la largeur,

$$
\alpha_p = \arcsin\!\left(\frac{h}{L}\right)
$$

$$
\boxed{\alpha_p \simeq 40{,}0^\circ}
$$

L’angle appartient à l’intervalle de 39,39° à 40,39° du DT2. **L’inclinaison est conforme.**

> [!METHODE]
> La position de la cote détermine le rapport trigonométrique. Les 7 m sont mesurés le long du revêtement incliné. Une cote sur la projection horizontale conduirait à employer la tangente.

### Q1.6

> [!INDICATION]
> Rassembler un argument pour le matériau, un pour le procédé constructif et un pour chacune des deux vérifications géométriques.

#### Solution

**La piste en béton sur remblai est adaptée au projet.** Le béton convient à l’usage initial en extérieur et le remblai obtient le meilleur score pondéré, notamment pour le prix et l’insertion paysagère. Le tour de 250 m satisfait la règle du kilomètre et le relevé d’environ 40° respecte les limites du DT2.

## Partie 2 — La pression intérieure est-elle suffisante pour soulever le dôme ?

Le poids dépend de la masse de toute la toile, obtenue à partir de sa surface réelle. Pour la force verticale de pression, chaque petite surface contribue par sa projection horizontale. La pression à utiliser est l’écart entre l’intérieur et l’extérieur.

### Q2.1

> [!INDICATION]
> Faire le calcul en deux temps. Passer de la masse surfacique à la masse de la toile entière, puis de la masse à la force de pesanteur.

#### Solution

Le DT2 donne une masse surfacique $\sigma$ de 2,17 kg·m⁻² et une surface de toile $S_{\mathrm{toile}}$ de 11 158 m².

$$
m = \sigma S_{\mathrm{toile}}
$$

La masse est d’environ 24,2 t. Avec $g$ égal à 9,81 m·s⁻², le poids vaut

$$
P_{\text{dôme}} = mg
$$

$$
\boxed{P_{\text{dôme}} \simeq 2{,}38\times 10^5\,\mathrm{N}}
$$

### Q2.2

> [!INDICATION]
> Dans le DT3, distinguer la surface de la toile de la surface demandée dans la formule de la résultante verticale.

> [!INDICATION]
> Comparer la force calculée au poids trouvé en Q2.1. Préciser l’hypothèse météorologique qui permet cette comparaison.

#### Solution

La résultante est verticale et dirigée vers le haut. Le DT3 donne une surface projetée horizontalement $S_{\mathrm{proj}}$ de 7 200 m².

$$
F_{\mathrm{pression}} = \Delta p\, S_{\mathrm{proj}}
$$

À la pression relative maximale de 300 Pa,

$$
\boxed{F_{\mathrm{pression}} = 2{,}16\times 10^6\,\mathrm{N}}
$$

La résultante est environ neuf fois supérieure au poids de la toile. **Les ventilateurs peuvent soulever le dôme en l’absence de perturbations extérieures.**

> [!METHODE]
> Le pascal est un newton par mètre carré. Multiplier la surpression en pascals par la surface projetée en mètres carrés donne directement la force verticale en newtons.

### Q2.3

> [!INDICATION]
> Dans la branche « Météo » du DT4, relever des phénomènes qui exercent des actions mécaniques sur la couverture.

#### Solution

Le DT4 identifie **le vent**, qui exerce des efforts sur la couverture, et **la neige**, dont l’accumulation augmente la charge à supporter.

## Partie 3 — Comment sélectionner les générateurs d’air chaud ?

Le débit volumique indique quel volume d’air passe pendant une unité de temps. Le produit d’une vitesse en m·s⁻¹ par une section en m² donne un débit en m³·s⁻¹. Pour choisir les appareils, mettre tous les débits dans l’unité du catalogue.

### Q3.1

> [!INDICATION]
> Employer la surpression entre l’intérieur et l’extérieur du dôme dans la formule de la vitesse. Exprimer la masse volumique de l’air en kg·m⁻³.

#### Solution

La relation donnée associe la vitesse d’écoulement à la surpression de 300 Pa et à la masse volumique de l’air de 1,25 kg·m⁻³.

$$
V = \sqrt{\frac{2\Delta p}{\rho_{\mathrm{air}}}}
$$

$$
\boxed{V \simeq 21{,}9\,\mathrm{m\,s^{-1}}}
$$

### Q3.2

> [!INDICATION]
> Utiliser la section équivalente à l’ensemble des fuites. Pour convertir le résultat, chercher combien de secondes contient une heure.

#### Solution

Pour une section de fuite équivalente $S$ de 0,315 m²,

$$
Q_{\mathrm{fuites}} = VS
$$

$$
\boxed{Q_{\mathrm{fuites}} \simeq 6{,}90\,\mathrm{m^3\,s^{-1}}}
$$

Pour obtenir le débit horaire, on multiplie le résultat en m³·s⁻¹ par 3 600.

$$
\boxed{Q_{\mathrm{fuites}} \simeq 2{,}48\times 10^4\,\mathrm{m^3\,h^{-1}}}
$$

> [!PIEGE]
> Pour un débit donné, le nombre de mètres cubes comptés pendant une heure est plus grand que celui compté pendant une seconde. La multiplication par 3 600 conserve le sens physique de la conversion.

### Q3.3

> [!INDICATION]
> Additionner les deux débits à fournir. Répartir le résultat sur les trois générateurs.

> [!INDICATION]
> Parcourir la ligne des débits du DT5 et chercher le plus petit appareil qui atteint le débit unitaire à la pression demandée.

#### Solution

Le débit de gonflage $Q_{\mathrm{gonflage}}$ de 60 000 m³·h⁻¹ s’ajoute au débit des fuites.

$$
Q_{\mathrm{total}} = Q_{\mathrm{gonflage}} + Q_{\mathrm{fuites}}
$$

Il faut environ 84 845 m³·h⁻¹ au total, soit environ 28 300 m³·h⁻¹ par générateur. Dans le DT5, le premier modèle qui atteint ce débit unitaire sous 300 Pa est le **PKE420K**, à 30 000 m³·h⁻¹. Les trois appareils fournissent ensemble 90 000 m³·h⁻¹.

> [!METHODE]
> Vérifier simultanément débit et pression. Trois PKE320K donneraient 65 400 m³·h⁻¹ à 300 Pa. Cette valeur reste sous le besoin total. Les PKE420K sont le premier modèle suffisant dans le tableau.

### Q3.4

> [!INDICATION]
> À chaque étape, vérifier si une porte est ouverte. Si oui, déterminer si elle donne sur l’extérieur ou sur le vélodrome.

> [!INDICATION]
> Quand les deux portes sont fermées, suivre l’état de l’air qui vient d’être enfermé dans le sas.

#### Solution

| Étape du DR3 | Pression à indiquer dans le sas | Explication |
|---|---|---|
| 2 | **Pression extérieure** ($+$) | La fermeture de la porte extérieure isole l’air entré à l’étape 1. |
| 3 | **Pression du dôme** ($+++$) | L’ouverture de la porte intérieure égalise les pressions du sas et du dôme. |
| 4 | **Pression du dôme** ($+++$) | Après fermeture de la porte intérieure, le sas conserve la pression qu’il vient d’atteindre. |

> [!METHODE]
> Dessiner trois volumes au brouillon, extérieur, sas et dôme. À l’ouverture d’une porte, reporter dans le sas la pression du volume avec lequel il communique. Ce modèle du DR3 suppose l’égalisation après ouverture.

### Q3.5

> [!INDICATION]
> Imaginer les échanges d’air lors d’une ouverture directe du dôme vers l’extérieur, puis lors d’un passage en deux temps. Relier l’écart de débit de fuite au choix des ventilateurs.

#### Solution

L’ouverture en différé des portes supprime la communication directe entre le dôme et l’extérieur lors d’un accès. Le volume d’air à remettre en surpression lors d’un passage se limite au volume du sas. **Les sas réduisent le débit de fuite pendant les passages et limitent le débit supplémentaire à prévoir pour dimensionner les générateurs.**

## Partie 4 — Comment évaluer le risque de condensation sur la piste ?

Le point de rosée est la température à laquelle la condensation commence lorsqu’on refroidit l’air à humidité initiale donnée. Au voisinage d’un sol plus froid que ce point, de l’eau peut se déposer. Il faut donc comparer deux températures distinctes pour chaque zone.

### Q4.1

> [!INDICATION]
> Repérer les cellules vides à la ligne « Température sol ». Dans chaque cas, entrer dans la formule la résistance relevée dans la même colonne.

#### Solution

Pour les deux cellules à compléter au DR4, on applique la relation de la Pt100, avec la résistance $R$ en ohms.

$$
\theta = \frac{R-100}{0{,}385}
$$

En zone 1, avec 102,7 Ω,

$$
\boxed{\theta_1 \simeq 7{,}01\,^\circ\mathrm{C}}
$$

En zone 2, avec 103,1 Ω,

$$
\boxed{\theta_2 \simeq 8{,}05\,^\circ\mathrm{C}}
$$

> [!METHODE]
> Dans le modèle donné, une Pt100 présente 100 Ω à 0 °C et sa résistance croît de 0,385 Ω par degré. Retirer les 100 Ω de référence avant de convertir l’augmentation de résistance en variation de température.

### Q4.2

> [!INDICATION]
> Pour chaque valeur manquante, prendre dans le DT6 le couple température de l’air et humidité relative de la zone. L’intersection de la ligne et de la colonne du DT7 donne le point de rosée.

> [!INDICATION]
> Comparer ensuite le point de rosée à la température de la piste, zone par zone. Se référer à l’exemple de la page 10 pour le sens de l’inégalité.

#### Solution

Le DT6 donne pour la zone 1 un air à 20,2 °C et 43 % d’humidité relative. La lecture du DT7 donne **7,2 °C**. Pour la zone 2, les valeurs de 21 °C et 42 % donnent **7,6 °C**.

Il y a condensation lorsque le sol est plus froid que la température de condensation de l’air de la zone. Les valeurs déjà inscrites au DR4 sont reprises ci-dessous.

| Zone | Température du sol (°C) | Température de condensation (°C) | Condensation |
|---|---:|---:|---|
| 1 | 7,01 | 7,2 | **OUI** |
| 2 | 8,05 | 7,6 | **NON** |
| 3 | 7,01 | 7,4 | **OUI** |
| 4 | 6,75 | 7,0 | **OUI** |
| 5 | 7,01 | 7,4 | **OUI** |
| 6 | 6,75 | 7,2 | **OUI** |

> [!PIEGE]
> La température de rosée se lit à partir des mesures de l’air. Le DR4 fournit déjà la valeur de 7,0 °C pour la zone 4, dont la température de l’air de 20,3 °C est entre deux lignes du DT7.

### Q4.3

> [!INDICATION]
> Examiner si toutes les colonnes de la ligne « Condensation » donnent le même résultat. Imaginer la conclusion d’un opérateur qui disposerait d’une seule zone de mesure.

#### Solution

Les températures de piste et les conditions de l’air varient selon l’emplacement. Une mesure dans la seule zone 2 laisserait passer le risque dans les cinq autres. **Plusieurs zones de mesure sont nécessaires pour repérer les portions de piste exposées à la condensation.**

## Partie 5 — Comment éliminer le risque de condensation sur la piste ?

Le matériau hygroscopique de la roue capte de l’eau dans une veine d’air. Une seconde veine chauffée récupère cette eau et l’évacue pendant la rotation de la roue. Le DR6 commande la mise en service avec une marge destinée à anticiper la condensation.

### Q5.1

> [!INDICATION]
> Suivre les étapes 1 à 4 du DT8. Repérer, sur le DR5, une veine qui finit dans le dôme et une veine qui finit à l’extérieur.

> [!INDICATION]
> Pour choisir la couleur d’un trait, se placer avant ou après le passage dans la roue et identifier ce que ce passage a fait à l’humidité de l’air.

#### Solution

Sur le DR5, la **veine de traitement** relie l’entrée d’air extérieur au filtre puis à la roue. Colorier en orange cette arrivée d’air humide, et en bleu la sortie d’air sec **roue → Ventilateur2 → dôme**.

La **veine de régénération** se trace en orange de l’entrée d’air extérieur au réchauffeur, puis de celui-ci à la roue et enfin **roue → Ventilateur1 → extérieur**. Cet air emporte l’eau retirée à la roue.

> [!METHODE]
> Suivre les ports d’entrée et de sortie des deux veines, même là où des traits se croisent. Les variateurs et la transmission entraînent les organes. Les traits à colorier sont ceux où de l’air circule.

### Q5.2

> [!INDICATION]
> Lire le test du losange à la lettre et identifier la branche « vrai ». Préparer le membre de droite avec la marge avant de comparer les valeurs.

> [!INDICATION]
> Vérifier le traitement de l’égalité en tenant compte du signe strict du test.

#### Solution

Dans le DR6, la roue se désactive si la température minimale du sol dépasse strictement la température minimale de condensation augmentée de 5 °C. Elle est donc active lorsque

$$
T_{\mathrm{sol,min}} \le T_{\mathrm{cond,min}} + 5\,^\circ\mathrm{C}
$$

| Cas | Minimum du sol (°C) | Minimum de condensation majoré (°C) | Activation |
|---|---:|---:|---|
| 1 | 14 | 20 | **OUI** |
| 2 | 14 | 13 | **NON** |
| 3 | 10 | 13 | **OUI** |

> [!PIEGE]
> Suivre les branches à partir de la question exacte posée par le losange. À l’égalité, le test strict est faux et mène à l’activation.

### Q5.3

> [!INDICATION]
> Mettre en regard la durée de renouvellement de l’air et le temps nécessaire pour agir face à un refroidissement du sol ou à une humidification de l’air.

#### Solution

**La marge de 5 °C permet une mise en route anticipée.** Le renouvellement de l’air prend environ 4 h. Pendant ce délai, la piste peut refroidir ou le point de rosée augmenter. Démarrer alors que le sol est encore au-dessus du seuil de condensation laisse du temps pour abaisser l’humidité de l’air.

> [!METHODE]
> Pour vérifier que la protection couvre toutes les zones, on peut comparer, dans chacune, la température du sol à son point de rosée. Les deux minima du DR6 peuvent provenir de zones différentes. La marge anticipe le délai de renouvellement, et son efficacité dépend aussi des écarts entre zones.

## Partie spécifique — Énergies et environnement

La soufflerie, l’ascenseur et l’éclairage mobilisent des chaînes de puissance différentes. Examiner l’entrée et la sortie de chaque équipement aide à isoler les calculs à faire.

## Partie A — Comment maintenir gonflé le dôme du vélodrome tous les jours de l’année ?

Une chaîne de puissance permet de suivre les conversions de l’énergie jusqu’à l’effet recherché. Le rendement d’un bloc se calcule par le rapport de sa puissance utile à sa puissance absorbée. Sur une durée connue, l’énergie consommée permet aussi de reconstituer une puissance moyenne.

### QA.1

> [!INDICATION]
> Relever deux avantages dans le tableau des ventilateurs centrifuges du DTS1. Relier leurs caractéristiques à l’installation et au besoin de surpression.

#### Solution

Le DTS1 indique que les ventilateurs centrifuges sont **peu encombrants** et **relativement silencieux**. Leur capacité à générer une pression élevée convient au maintien de la surpression dans le dôme.

### QA.2

> [!INDICATION]
> Suivre la chaîne de puissance depuis le réseau. Pour chaque cadre du DRS1, identifier le support du transfert, câble, arbre d’entraînement ou conduit d’air.

#### Solution

| Cadre à compléter sur le DRS1 | Nature de l’énergie |
|---|---|
| Disjoncteur-sectionneur → contacteur | **Électrique** |
| Contacteur → variateur de fréquence | **Électrique** |
| Variateur → moteur asynchrone (repère 1) | **Électrique** |
| Moteur → poulies-courroie (repère 2) | **Mécanique** |
| Poulies-courroie → ventilateur | **Mécanique** |
| Ventilateur → groupe échangeur (repère 3) | **Fluidique** |

### QA.3

> [!INDICATION]
> Dans le DTS2, prendre le débit et le gain de pression d’un générateur. Convertir le débit en m³·s⁻¹ pour utiliser la formule de la puissance du flux d’air.

#### Solution

Le DTS2 donne un gain de pression $\Delta P_t$ de 300 Pa. Le débit maximal de 30 000 m³·h⁻¹ correspond à $30\,000/3\,600$ m³·s⁻¹.

$$
P_v = q_v\Delta P_t
$$

$$
\boxed{P_v = 2\,500\,\mathrm{W}}
$$

> [!METHODE]
> Le produit d’un débit en m³·s⁻¹ par une pression en N·m⁻² donne des N·m·s⁻¹, donc des watts. La valeur au repère 3 du DRS1 permet de contrôler le résultat.

### QA.4

> [!INDICATION]
> Situer les repères 1 et 2 de part et d’autre du moteur sur le DRS1. Associer chacun à la bonne donnée de puissance du DTS2.

#### Solution

| Repère du DRS1 | Grandeur du DTS2 | Puissance |
|---|---|---:|
| 1 | Puissance électrique absorbée à l’entrée du moteur | **12 410 W** |
| 2 | Puissance mécanique utile en sortie du moteur | **11 000 W** |

> [!PIEGE]
> Employer la fiche désignée pour chaque question. Le DT5 sert au choix d’un modèle dans la partie commune. Le DTS2 donne les caractéristiques demandées pour les repères du DRS1.

### QA.5

> [!INDICATION]
> Le repère 2 donne la puissance reçue par la transmission. Appliquer son rendement pour trouver la puissance fournie à l’organe suivant.

#### Solution

Le rendement de la transmission poulies-courroie vaut 0,93 sur le DRS1. Elle reçoit la puissance $P_2$ au repère 2.

$$
P_{\mathrm{arbre}} = \eta_{\mathrm{transmission}}P_2
$$

$$
\boxed{P_{\mathrm{arbre}} = 10\,230\,\mathrm{W}}
$$

> [!METHODE]
> Une transmission de rendement inférieur à 1 fournit une puissance mécanique inférieure à celle qu’elle reçoit. Ici, la différence de puissance représente les pertes dans la transmission.

### QA.6

> [!INDICATION]
> Isoler le ventilateur dans le DRS1. Prendre pour numérateur la puissance qu’il fournit à l’air et pour dénominateur celle que lui fournit l’arbre.

#### Solution

Le ventilateur reçoit la puissance mécanique $P_{\mathrm{arbre}}$ de 10 230 W et délivre la puissance fluidique $P_v$ de 2 500 W.

$$
\eta_v = \frac{P_v}{P_{\mathrm{arbre}}}
$$

$$
\boxed{\eta_v \simeq 24{,}4\,\%}
$$

> [!PIEGE]
> Le résultat dépend des frontières du système. Placer le dénominateur à l’entrée du ventilateur en aval des poulies. L’entrée électrique du moteur appartient à un autre périmètre de calcul.

### QA.7

> [!INDICATION]
> Lire la référence colonne par colonne dans le DTS3. Identifier le type de plage, le groupe d’étendues et le préréglage à l’intérieur de ce groupe.

> [!INDICATION]
> Les deux derniers caractères précisent la loi du signal et sa nature électrique. Repérer les unités correspondantes dans le tableau.

#### Solution

Le tableau du DTS3 permet de lire `B 1 3 2 1 4` caractère par caractère.

| Code | Information |
|---|---|
| `B` | Préréglage médian. |
| `1` | Plage de 0 à 100 % de l’étendue. |
| `3` | Fins d’échelle de 100, 300 ou 500 Pa. |
| `2` | Unité Pa. |
| `1` | Réponse linéaire sans filtre. |
| `4` | Sortie 4–20 mA en technique trois fils. |

Le préréglage médian donne **0 à 300 Pa**, la gamme adaptée pour mesurer la surpression entre l’intérieur et l’extérieur du dôme.

La sortie est un **courant analogique linéaire de 4 à 20 mA**. Le courant est de 4 mA à pression relative nulle et de 20 mA à 300 Pa.

### QA.8

> [!INDICATION]
> Lire la consommation totale sur la période du DTS4. Transformer une année de marche continue en heures pour remonter à la puissance moyenne.

#### Solution

Le DTS4 indique une énergie annuelle de 51 542 kW·h. La soufflerie fonctionne 365 jours, soit 8 760 h.

$$
P_{\mathrm{moy}} = \frac{E}{t}
$$

$$
\boxed{P_{\mathrm{moy}} \simeq 5{,}88\,\mathrm{kW}}
$$

> [!METHODE]
> La puissance calculée est une moyenne sur une période où la vitesse de la soufflerie peut varier. Elle s’obtient avec le total du relevé et la durée, même si les barres mensuelles ont des hauteurs différentes.

### QA.9

> [!INDICATION]
> À partir de l’énergie annuelle, calculer l’énergie consommée en moyenne en une journée. Lui appliquer le tarif de l’énoncé.

#### Solution

Au prix unitaire $c$ de 0,173 € par kW·h, la dépense journalière se déduit de l’énergie quotidienne moyenne.

$$
C_{\mathrm{jour}} = \frac{E_{\mathrm{annuelle}}}{365}\,c
$$

**Le coût journalier moyen est d’environ 24,43 €.**

> [!METHODE]
> On peut aussi multiplier la puissance moyenne non arrondie par 24 h pour retrouver l’énergie journalière, puis appliquer le prix du kW·h.

### QA.10

> [!INDICATION]
> Le DTS5 donne la puissance nominale en kVA. Identifier la grandeur à laquelle correspond cette unité et utiliser le facteur de puissance.

#### Solution

Le DTS5 indique une puissance apparente nominale $S_n$ de 100 kVA. Avec un facteur de puissance de 0,85,

$$
P_n = S_n\cos\varphi
$$

$$
\boxed{P_n = 85\,\mathrm{kW}}
$$

### QA.11

> [!INDICATION]
> Former le quotient de la puissance active demandée par la puissance active nominale. Exprimer les deux puissances dans la même unité avant de calculer.

#### Solution

Portes fermées, la puissance active demandée $P_{\mathrm{dem}}$ vaut 5,10 kW.

$$
\tau = \frac{P_{\mathrm{dem}}}{P_n}
$$

$$
\boxed{\tau = 6\,\%}
$$

### QA.12

> [!INDICATION]
> Reporter le taux de charge de QA.11 en abscisse sur la courbe de consommation du DTS5. Lire l’ordonnée sur l’axe gradué en litres par heure.

> [!INDICATION]
> Diviser le volume disponible par la consommation horaire. Convertir aussi les cinq jours exigés dans l’unité obtenue.

#### Solution

À 6 % de charge, la courbe du DTS5 donne une consommation $q_{\mathrm{carb}}$ d’environ 7,5 L·h⁻¹. Pour le réservoir plein de 1 100 L,

$$
t_{\mathrm{autonomie}} = \frac{V_{\text{réservoir}}}{q_{\mathrm{carb}}}
$$

$$
\boxed{t_{\mathrm{autonomie}} \simeq 147\,\mathrm{h}}
$$

**Les cinq jours exigés, soit 120 h, sont couverts dans les conditions portes fermées.**

> [!METHODE]
> Une lecture graphique donne une estimation. Pour contrôler la conclusion en sens inverse, diviser la capacité du réservoir par les 120 h exigées. La consommation compatible avec cinq jours atteint environ 9,17 L·h⁻¹, au-dessus de l’ordonnée lue.

## Partie B — Comment permettre aux personnes à mobilité réduite d’accéder aux tribunes ?

Dans un vérin simple effet, l’huile sous pression produit l’effort de sortie de tige. La rentrée nécessite un effort extérieur, ici le poids supporté par la tige, et un chemin de retour de l’huile vers le réservoir.

### QB.1

> [!INDICATION]
> Comparer la hauteur à franchir et les conditions d’installation aux usages donnés dans le DTS6. Penser aux deux niveaux et au confort de déplacement.

#### Solution

La tribune se trouve à environ 3 m du niveau bas. L’ascenseur hydraulique est adapté à **une faible élévation, deux niveaux et un espace d’installation restreint**. La vitesse modérée et les déplacements en douceur conviennent au trajet court de l’élévateur pour personnes à mobilité réduite.

### QB.2

> [!INDICATION]
> Lire la course du vérin dans le DTS7 et la convertir dans l’unité du dénivelé annoncé. Identifier la grandeur de déplacement qu’autorise cette course.

#### Solution

Le DTS7 donne une course de 3 240 mm, soit **3,24 m**, pour le vérin télescopique qui déplace la cabine. Cette course permet de franchir le dénivelé annoncé d’environ 3 m entre les deux niveaux.

### QB.3

> [!INDICATION]
> Avec les symboles du DTS8, identifier l’organe raccordé au réservoir et entraîné par le moteur électrique.

#### Solution

Sur le DRS2, **entourer en rouge la pompe hydraulique de 12 L·min⁻¹**, représentée par le cercle avec le triangle plein sous le moteur. Elle aspire l’huile du réservoir et la refoule dans le circuit de montée sous pression.

### QB.4

> [!INDICATION]
> Distinguer l’organe qui limite la pression de celui qui l’affiche. Relever la valeur inscrite près de l’organe de limitation.

#### Solution

**La pression maximale indiquée est de 50 bar.** Ce réglage est inscrit à côté du régulateur de pression qui ouvre une voie de retour vers le réservoir à l’atteinte du seuil.

> [!PIEGE]
> Le manomètre donne la pression instantanée et le capteur transmet une information. Le réglage de la limite se lit sur le symbole du régulateur portant le ressort.

### QB.5

> [!INDICATION]
> Partir du réservoir et suivre le refoulement de la pompe vers la chambre du vérin. Utiliser le DTS8 pour reconnaître les clapets et le passage disponible en montée.

#### Solution

Sur le DRS2, repasser en bleu le trajet **réservoir → pompe → clapet anti-retour du bloc → limiteur de débit dans son sens libre → clapet parachute → chambre du vérin**. Le distributeur 2/2 est fermé et l’huile alimente le vérin simple effet, dont la tige sort.

> [!METHODE]
> Suivre uniquement la conduite active en fonctionnement normal. La dérivation du limiteur en sens libre permet le remplissage du vérin. Le retour par le régulateur correspond à l’atteinte du seuil de pression.

### QB.6

> [!INDICATION]
> Partir de la chambre qui se vide lorsque la tige rentre. Suivre la branche de retour ouverte jusqu’au réservoir et observer la position des clapets.

#### Solution

Sur le DRS3, repasser en bleu le trajet **chambre du vérin → clapet parachute → restriction réglable du limiteur de débit → distributeur 2/2 ouvert → réservoir**. Le poids de la cabine chasse l’huile et fait rentrer la tige. Le clapet anti-retour du bloc ferme le passage vers la pompe.

> [!METHODE]
> Comparer sur le même schéma les deux sens possibles dans le limiteur. Vers le réservoir, l’huile passe par l’étranglement. Le clapet anti-retour interdit le retour vers le refoulement de la pompe.

### QB.7

> [!INDICATION]
> La vitesse de rentrée de la tige dépend de la quantité d’huile qui quitte la chambre par seconde. Identifier l’organe réglable qui agit sur cette grandeur.

#### Solution

Sur le DRS3, **entourer en rouge le limiteur de débit réglable situé entre le clapet parachute et le bloc simple effet**. Il règle le débit d’huile quittant le vérin et donc la vitesse de descente.

> [!METHODE]
> Sur une phase de course à section active constante, la vitesse du piston est proportionnelle au débit évacué. Le clapet parachute protège, lui, contre une variation brutale de débit en cas de rupture de conduite.

### QB.8

> [!INDICATION]
> Relire le symbole du distributeur et son indication « Secours ». Identifier l’effort qui fait rentrer la tige du vérin lorsque l’huile peut retourner au réservoir.

#### Solution

La commande manuelle de secours ouvre le distributeur 2/2 et permet le retour de l’huile au réservoir. **Le poids de la cabine assure la descente jusqu’au niveau du parking**, avec un débit réglé par le limiteur, même en l’absence d’alimentation de la pompe.

## Partie C — Comment diminuer la consommation électrique de l’éclairage ?

Le flux lumineux produit par les sources s’exprime en lumens. L’éclairement reçu sur une surface s’exprime en lux. L’efficacité lumineuse rapporte les lumens fournis aux watts absorbés. L’uniformité compare l’éclairement minimal à l’éclairement moyen sur la surface étudiée.

### QC.1

> [!INDICATION]
> Observer les deux noms de modèles et le libellé de la ligne donnant leur flux. Retrouver l’appellation française de la technologie.

#### Solution

Les modèles LaserLED L2 des DTS9 et DTS10 utilisent des **diodes électroluminescentes (DEL ou LED)**, en éclairage direct comme en éclairage indirect.

### QC.2

> [!INDICATION]
> Construire le rapport dont l’unité est le lumen par watt à partir de la fiche du modèle indirect. Situer sa valeur entre les bornes du DTS11.

#### Solution

Un luminaire indirect fournit un flux $\Phi$ de 57 600 lm pour une puissance électrique $P$ de 402 W.

$$
\varepsilon = \frac{\Phi}{P}
$$

$$
\boxed{\varepsilon \simeq 143{,}3\,\mathrm{lm\,W^{-1}}}
$$

Le résultat appartient à la plage de 135 à 160 lm·W⁻¹ du DTS11. **Le luminaire se classe en D**, qui correspond à l’ancienne classe A++ dans la grille du sujet. Le DTS10 annonce aussi une durée de vie de 100 000 h.

Le modèle direct du DTS9 fournit $21\,900/197 \simeq 111{,}2$ lm·W⁻¹. **Le modèle indirect émet donc plus de flux lumineux par watt consommé.**

> [!PIEGE]
> L’efficacité lumineuse se calcule à partir des lumens émis. Les lux de la piste se lisent sur une simulation ou se mesurent sur place, après répartition et transmission de la lumière.

### QC.3

> [!INDICATION]
> Pour chaque mode, relever les deux effectifs au DTS12. Multiplier, pour chaque type de luminaire, les valeurs unitaires des DTS9 et DTS10 par le nombre d’appareils allumés.

> [!INDICATION]
> Traiter le flux et la puissance séparément. Les unités des valeurs totales suivent celles des fiches.

#### Solution

On multiplie la puissance unitaire $P_i$ et le flux unitaire $\Phi_i$ de chaque type de luminaire par son effectif $n_i$. Les indices $\mathrm{ind}$ et $\mathrm{dir}$ désignent les types indirect et direct.

$$
P_{\mathrm{tot}} = n_{\mathrm{ind}}P_{\mathrm{ind}}+n_{\mathrm{dir}}P_{\mathrm{dir}}
$$

$$
\Phi_{\mathrm{tot}} = n_{\mathrm{ind}}\Phi_{\mathrm{ind}}+n_{\mathrm{dir}}\Phi_{\mathrm{dir}}
$$

| Mode | Luminaires indirects | Luminaires directs | Puissance totale | Flux lumineux total |
|---|---:|---:|---:|---:|
| 300 lx | 68 | 0 | **27,336 kW** | **3 916 800 lm** |
| 1 000 lx | 144 | 56 | **68,920 kW** | **9 520 800 lm** |

> [!METHODE]
> Vérifier le scénario 1 000 lx en calculant séparément 57,888 kW pour l’indirect et 11,032 kW pour le direct. L’addition porte ici sur des puissances de luminaires allumés en même temps.

### QC.4

> [!INDICATION]
> Prendre la différence de puissance entre les deux scénarios. La rapporter à la puissance du scénario utilisé avant le changement.

#### Solution

La référence est la puissance consommée en mode 1 000 lx.

$$
r = \frac{P_{1000}-P_{300}}{P_{1000}}
$$

$$
\boxed{r \simeq 60{,}3\,\%}
$$

Le passage au mode 300 lx économise environ 41,6 kW pendant l’allumage.

> [!METHODE]
> Le même pourcentage porte aussi sur l’énergie économisée si l’on compare deux durées d’allumage identiques. En QC.7, c’est la durée d’allumage qui varie.

### QC.5

> [!INDICATION]
> Relever au DTS13 les données qui permettent de juger séparément le niveau moyen et l’uniformité. Comparer les deux valeurs aux seuils de la catégorie 2.

#### Solution

Le DTS13 indique un **éclairement moyen de 994 lx**. L’éclairement minimal est de 705 lx.

$$
U_0 = \frac{E_{\min}}{E_{\mathrm{moy}}}
$$

L’uniformité de 0,71 satisfait le seuil de 0,70. Il manque **6 lx en moyenne** pour atteindre l’exigence d’éclairement de 1 000 lx de la catégorie 2.

> [!METHODE]
> Le nom du scénario correspond à une consigne. Pour évaluer le classement à partir de la simulation, utiliser ses résultats chiffrés et vérifier les deux exigences indépendamment.

### QC.6

> [!INDICATION]
> Choisir la borne basse de la plage extérieure donnée pour un jour ensoleillé, puis appliquer le pourcentage transmis par la membrane.

#### Solution

Le plus faible éclairement extérieur annoncé par temps ensoleillé est de 35 000 lx. La membrane transmet une fraction $a$ de 3 %.

$$
E_{\mathrm{int,min}} = a E_{\mathrm{ext,min}}
$$

$$
\boxed{E_{\mathrm{int,min}} = 1\,050\,\mathrm{lx}}
$$

> [!METHODE]
> Appliquer le même calcul au cas nuageux donnerait 90 à 150 lx à l’intérieur avec les données du sujet. L’écart avec le cas ensoleillé justifie une commande sensible à la lumière disponible.

### QC.7

> [!INDICATION]
> Utiliser la consommation et la facture annuelles du sujet pour estimer une dépense horaire moyenne. Identifier la durée de fonctionnement supposée évitable.

> [!INDICATION]
> Le résultat peut aussi se lire comme la fraction de l’année d’utilisation supprimée par la coupure. Préciser l’hypothèse sur le recouvrement des heures.

#### Solution

Dans l’hypothèse où les 1 958 heures ensoleillées coïncident avec des heures d’utilisation, on retranche la part correspondante des 3 000 h annuelles. On prend la consommation horaire moyenne comme référence et on suppose la facture proportionnelle à l’énergie.

$$
f = \frac{t_{\mathrm{soleil}}}{t_{\mathrm{usage}}}
$$

La fraction d’usage retranchée est d’environ 65,3 %. Avec une consommation annuelle de 89 542 kW·h et une facture de 14 865 €,

$$
\Delta E = f E_{\mathrm{annuelle}}
$$

$$
\boxed{\Delta E \simeq 58\,441\,\mathrm{kW\,h}\ \text{par an}}
$$

$$
\Delta C = f C_{\mathrm{annuel}}
$$

**L’économie estimée sur la facture est de 9 701,89 € par an.**

> [!PIEGE]
> Conserver la base de 89 542 kW·h donnée pour le bilan annuel. La puissance du mode 1 000 lx correspond à un scénario d’allumage. Le bilan annuel fournit directement l’énergie consommée.

### QC.8

> [!INDICATION]
> Partir des deux gains étudiés, le mode d’éclairage réduit et l’apport naturel. Chercher la grandeur à mesurer pour choisir automatiquement un mode.

> [!INDICATION]
> La consigne dépend de l’usage. Prévoir ce que doit faire la commande si le niveau naturel baisse pendant une séance.

#### Solution

Le passage au mode 300 lx économise environ 60 % de puissance et, par fort ensoleillement, l’apport naturel calculé peut couvrir les besoins. **Installer des capteurs d’éclairement et piloter l’allumage des groupes de luminaires en fonction de la lumière mesurée et de l’usage** permet de n’ajouter que l’éclairage nécessaire. La commande vise au moins 300 lx à l’entraînement et les exigences de niveau et d’uniformité de la catégorie 2 en compétition.

> [!METHODE]
> Mesurer sur des zones représentatives de la piste permet de surveiller aussi les secteurs moins éclairés. Des paliers de commande avec un délai ou une hystérésis évitent des commutations répétées au passage de nuages.

## Bilan

- **Géométrie et pression.** Identifier le triangle effectivement coté avant de choisir une relation trigonométrique. Pour vérifier une force de soulèvement, distinguer la surface réelle utilisée dans le calcul de la masse et la projection utilisée dans le calcul de la force verticale.
- **Débit et condensation.** Mettre les débits à la même unité avant d’additionner le gonflage et les fuites. Lire le point de rosée à partir des propriétés de l’air. Comparer cette température au sol de la même zone, puis relier la marge de commande au temps qu’il faut pour renouveler l’air.
- **Énergie et secours.** Dans une chaîne, repérer où la puissance est électrique, mécanique ou fluidique. Un rendement prend pour référence l’entrée de l’organe étudié. Pour une autonomie, déterminer la charge effective, lire la consommation horaire et comparer le temps calculé au besoin.
- **Hydraulique.** Suivre d’abord les conduites du trajet actif. Repérer les organes qui imposent un sens, limitent un débit ou limitent une pression, puis vérifier quel effort entraîne la tige dans chaque sens.
- **Éclairage.** Calculer séparément flux, puissance instantanée et énergie annuelle. Vérifier l’éclairement moyen et l’uniformité avec les résultats de la simulation. Pour chiffrer une économie liée à la lumière naturelle, préciser quelles heures d’allumage pourront effectivement être retranchées.

Pour refaire les méthodes sur un autre dossier, reprendre en priorité Q2.2 pour la pression, Q4.2 pour un diagnostic par zone, QA.5 et QA.6 pour une chaîne de puissance, QB.5 et QB.6 pour un vérin simple effet à retour par gravité, et QC.3 à QC.5 pour la comparaison de scénarios d’éclairage.
