# Bac technologique STI2D — Enseignements technologiques transversaux 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c9f64677908258c2b20128d6ca2207ad25875617#diff-de0af7d3c42ff65eaf5dbf71c43f65354a33656d44b58607fd3cd1817a523ed4) |

## Présentation du sujet

L’épreuve 16ET2D d’enseignements technologiques transversaux porte sur le théâtre du centre culturel des Quinconces au Mans. Elle dure quatre heures, compte pour le coefficient 8 et autorise la calculatrice. Les documents réponses DR1 à DR3 accompagnent l’énoncé.

- **Partie 1 · 1 h dans l’énoncé.** Le sujet relie les engagements sociaux du chantier au choix du ciment. L’essentiel est de lire les facteurs d’émission, de travailler à quantité de béton constante et de choisir la bonne référence pour un pourcentage de baisse.
- **Partie 2 · 3 h dans l’énoncé.** Trois études successives mobilisent la photométrie et la transmission numérique, la réverbération et la chaîne d’information, puis la statique et la chaîne d’énergie d’une plateforme élévatrice. La synthèse reprend les résultats concrets de ces trois études.

Les deux parties sont indépendantes. Les questions de lecture et de conversion donnent des résultats rapidement. Pour les questions de dimensionnement, dessiner au brouillon les étapes entre la plateforme et les moteurs évite de confondre les vitesses et les puissances. En cas de blocage, lire une indication, reprendre le calcul, puis consulter la solution.

Le sujet compte 32 questions. Q1.1, Q1.3, Q1.5, Q2.1.7, Q2.2.4, Q2.3.6 et Q2.3.10 sont à ne pas laisser passer : elles se résolvent en une ou deux lignes de lecture ou de calcul. La difficulté est modérée, mais la Partie 2 enchaîne les conversions d’unités (lux, lumens, daN, tr/min), où se trouvent la plupart des pièges.

## Partie 1 — Impacts environnementaux de la construction du centre culturel

Le dosage en ciment relie un volume en mètres cubes à une masse. Un facteur d’émission exprime ici des kilogrammes d’équivalent CO₂ par tonne de ciment. En multipliant par une masse en tonnes, on obtient le bilan associé à cette masse. Pour exprimer une réduction relative, on divise la différence par la valeur de référence.

### Q1.1

> [!INDICATION]
> Dans le diagramme du DT1, repérer les exigences dont la réalisation commence pendant le chantier. Pour chacune, préciser ce que fait l’entreprise.

#### Solution

Le DT1 prévoit une **formation qualifiante de 20 personnes au métier de coffreur-bancheur** et le **recours à des entreprises locales par la sous-traitance**. Ces deux mesures favorisent respectivement l’accès à l’emploi et l’activité économique locale pendant le chantier.

> [!PIEGE]
> Les aménagements pour les personnes à mobilité réduite et le rapprochement des publics relèvent ici de l’utilisation du centre. La consigne délimite la réponse à la phase de construction.

### Q1.2

> [!INDICATION]
> Dans le DT2, distinguer les émissions du combustible et celles provoquées par la transformation de la matière première.

> [!INDICATION]
> Associer le premier levier au chauffage du four et le second à la composition du ciment. Vérifier ce que désigne le pourcentage associé aux combustibles alternatifs.

#### Solution

La **décarbonatation représente 60 % des émissions** de fabrication d’après le DT2. La combustion liée à la cuisson en représente 40 %. Pour réduire les émissions de combustion, le fabricant augmente la part des combustibles alternatifs, qui atteint **30 % des combustibles utilisés**, et diminue celle des combustibles fossiles. Pour réduire les émissions de décarbonatation par tonne de ciment, il réduit la proportion de clinker et augmente celle des ajouts, tels que les laitiers ou les cendres.

> [!METHODE]
> Un bilan distingue la source du rejet et le levier qui l’atténue. Changer l’énergie du four agit sur la combustion. Employer moins de clinker par tonne de ciment agit sur la quantité de matière à décarbonater pour cette tonne.

### Q1.3

> [!INDICATION]
> Repérer les deux emplois du béton dans le DT2. Relever la référence du ciment pour chacun, puis additionner les volumes.

#### Solution

Le DT2 indique 2 800 m³ de béton pour le radier et 12 200 m³ pour les voiles et planchers.

$$
V_{\mathrm{total}}=(2\,800+12\,200)\ \mathrm{m^3}
$$

Le volume total est de **15 000 m³ de béton**, réalisé avec du ciment **CEM II/B-L 42,5 R** pour les deux ensembles.

### Q1.4

> [!INDICATION]
> Calculer d’abord la masse commune de ciment et l’exprimer dans l’unité qu’attend le facteur d’émission.

> [!INDICATION]
> Faire deux produits, puis soustraire les deux totaux dans le sens qui donne une quantité évitée.

#### Solution

On multiplie le volume de béton par le dosage de ciment de 300 kg/m³.

$$
m_{\mathrm{ciment}}=300\times15\,000\ \mathrm{kg}
$$

La masse obtenue est de 4 500 000 kg, soit 4 500 t. Pour chaque ciment, le total des émissions est le produit de cette masse en tonnes par le facteur lu dans le DT2.

| Grandeur du DR1 | CEM I | CEM II/B-L |
|---|---:|---:|
| Masse de ciment (t) | 4 500 | 4 500 |
| Facteur d’émission (kg éq. CO₂/t de ciment) | 866 | 648 |
| Émissions totales (kg éq. CO₂) | 866 × 4 500 = 3 897 000 | 648 × 4 500 = 2 916 000 |

$$
\Delta M_{\mathrm{CO_2}}=(3\,897\,000-2\,916\,000)\ \text{kg éq. } \mathrm{CO_2}
$$

Le choix du CEM II/B-L évite **981 000 kg éq. CO₂** pour la quantité de ciment considérée.

> [!PIEGE]
> Vérifier les unités comme dans un produit de fractions. Le dosage multiplie les mètres cubes et donne des kilogrammes de ciment. Il faut diviser cette masse par 1 000 avant d’appliquer le facteur d’émission en kilogrammes d’équivalent CO₂ par tonne.

### Q1.5

> [!INDICATION]
> Chercher quel ciment représente la situation de départ. Utiliser ses émissions totales comme dénominateur avant de comparer le résultat à l’engagement du DT1.

#### Solution

On rapporte l’économie d’émissions au total obtenu avec le CEM I.

$$
R=\frac{981\,000}{3\,897\,000}\times100\,\%
$$

La réduction est de **25,17 %**, soit 3,17 points de plus que l’objectif de 22 % du DT1. **L’engagement est respecté** sur le périmètre du calcul.

> [!METHODE]
> Les deux bilans emploient la même masse de ciment. Elle se simplifierait dans le calcul du pourcentage si l’on travaillait directement avec les facteurs d’émission 866 et 648. Le résultat concerne les émissions associées au ciment dans les conditions du calcul.

### Q1.6

> [!INDICATION]
> Chercher dans le graphe un ciment dont le facteur est inférieur à celui retenu sur le chantier. Mobiliser aussi des leviers qui concernent d’autres postes du chantier.

> [!INDICATION]
> Associer chaque choix à un effet environnemental concret. Le sujet demande au moins trois solutions dans une conclusion de cinq lignes au plus.

#### Solution

Employer un CEM III/A compatible avec les exigences du chantier réduirait les émissions liées au ciment (461 kg éq. CO₂/t selon le DT2).  
Choisir des matériaux disponibles à proximité réduirait les trajets de livraison.  
Trier les déchets de chantier pour les valoriser limiterait les quantités envoyées en élimination.

> [!METHODE]
> Pour choisir dans le graphe, comparer aussi le CEM V/A à 502, le CEM III/A à 461 et le CEM III/B à 247 kg éq. CO₂/t. Le choix doit satisfaire les performances attendues du béton. Chaque autre proposition gagne à préciser le mécanisme de réduction de l’impact.

## Partie 2 — Adaptation des infrastructures en fonction de la demande

### 2.1 Étude de l’éclairage scénique

En photométrie, le lumen mesure un flux lumineux et le lux correspond à un lumen par mètre carré. Le calcul de flux de cette épreuve suppose un éclairement représentatif de toute la tache. Pour la liaison DMX, distinguer trois opérations. La tension différentielle donne les niveaux logiques, les interrupteurs sélectionnent l’adresse de départ et la valeur d’un canal donne une consigne.

### Q2.1.1

> [!INDICATION]
> Pour chaque projecteur, lire le diamètre et l’éclairement à 5 m. Pour la LED, sélectionner la lumière blanche dans le DT3.

> [!INDICATION]
> Calculer l’aire du disque, puis le flux et enfin le flux rapporté à la puissance absorbée. Suivre cet ordre dans le tableau du DR1.

#### Solution

À 5 m en lumière blanche, les diamètres lus dans le DT3 sont de 1,40 m pour le projecteur à LED et de 2,16 m pour l’halogène. On modélise la tache éclairée par un disque.

$$
S=\frac{\pi D^2}{4}
$$

$$
S_{\mathrm{LED}}=\frac{\pi\times1{,}40^2}{4}\ \mathrm{m^2}
$$

$$
S_{\mathrm{hal}}=\frac{\pi\times2{,}16^2}{4}\ \mathrm{m^2}
$$

On applique le modèle d’éclairement uniforme du DR1.

$$
F=ES
$$

$$
F_e=\frac{F}{P}
$$

| Projecteur | $P$ (W) | $S$ (m²) | $E$ (lx) | $F$ (lm) | $F_e$ (lm/W) |
|---|---:|---:|---:|---:|---:|
| LED PAR64 | 21 | 1,54 | 150 | 150 × 1,54 = 231 | 231 / 21 = 11 |
| Halogène PAR64 500 W MFL | 500 | 3,66 | 947 | 947 × 3,66 ≈ 3 466 | 3 466 / 500 ≈ 6,93 |

Les flux sont évalués avec les surfaces arrondies à deux décimales comme dans le DR1. **Le projecteur à LED délivre davantage de lumens par watt.**

> [!PIEGE]
> La grandeur fournie à 5 m est un diamètre. Utiliser comme rayon sa moitié. Le flux demandé dans le DR1 se calcule avec l’éclairement et la surface. En gardant la surface exacte jusqu’à la fin, l’halogène donne environ 3 470 lm et 6,94 lm/W.

### Q2.1.2

> [!INDICATION]
> S’appuyer sur les lumens par watt et calculer le rapport entre les deux durées de vie. Relier ces deux critères à la consommation et aux remplacements dans une conclusion de cinq lignes au plus.

#### Solution

**Le projecteur à LED est le choix le plus favorable au regard des critères de durabilité étudiés.** Il délivre environ 11 lm/W contre 6,93 lm/W pour l’halogène. Sa durée de vie annoncée de 20 000 h, contre 1 000 h, divise par vingt la fréquence de remplacement à durée d’utilisation égale.

> [!METHODE]
> Pour une même durée d’allumage, l’énergie électrique consommée est proportionnelle à la puissance. Pour comparer l’usage scénique des deux appareils, tenir compte aussi de l’éclairement et de la couverture nécessaires, dont les valeurs diffèrent à 5 m. La conclusion porte sur les critères de durabilité demandés.

### Q2.1.3

> [!INDICATION]
> Tracer mentalement des verticales aux changements de niveau des deux voies, puis calculer la différence des ordonnées sur chaque intervalle.

> [!INDICATION]
> Faire le calcul aussi sur les courts intervalles des perturbations. Comparer la différence avant, pendant et après chaque parasite.

#### Solution

À chaque intervalle du DR1, on soustrait la tension de Data− à celle de Data+.

$$
U_{\mathrm{diff}}=U_+-U_-
$$

Le chronogramme donne **sept plateaux**, dans l’ordre suivant.

| Plateau | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $U_{\mathrm{diff}}$ (V) | +5 | −5 | +5 | −5 | +5 | −5 | +5 |

Pendant le parasite du deuxième plateau, les tensions sont −1 V sur Data+ et 4 V sur Data−. La différence reste −5 V. Pendant le parasite du cinquième, les tensions sont 6 V et 1 V. La différence reste +5 V. Les fronts sont donc ceux des basculements logiques du DR1.

> [!PIEGE]
> Les traits qui bornent un parasite commun facilitent la lecture des tensions mais ne créent aucun front différentiel. Le DR1 donne des positions relatives de fronts. La durée de 4 µs appartient à l’oscillogramme traité ensuite.

### Q2.1.4

> [!INDICATION]
> Modéliser un parasite par un terme ajouté à chaque tension et effectuer la soustraction. Préciser la condition qui permet de faire disparaître ce terme.

#### Solution

Un parasite commun $p$ s’ajoute de la même façon aux deux tensions.

$$
(U_++p)-(U_-+p)=U_+-U_-
$$

**La lecture différentielle élimine une perturbation identique sur les deux fils.** Les niveaux logiques sont ainsi préservés sur le chronogramme du DR1.

### Q2.1.5

> [!INDICATION]
> Décomposer l’adresse en puissances de deux. Associer la puissance de rang zéro au DIP 1.

> [!INDICATION]
> Traiter ensuite le dernier interrupteur avec la règle de sélection de mode du DT5.

#### Solution

Les DIP 1 à 9 codent l’adresse avec des poids successifs de 1 à 256.

$$
13=8+4+1
$$

On place les **DIP 1, 3 et 4 sur ON**, les DIP 2 et 5 à 9 sur OFF. Le **DIP 10 est sur OFF** pour le mode Black-Out, qui éteint le projecteur en l’absence de signal DMX.

> [!METHODE]
> L’adresse DMX indique le premier canal utilisé. Un projecteur à quatre canaux configuré à l’adresse 13 occupe donc les canaux 13 à 16. Les quatre consignes sont distinctes des interrupteurs qui configurent son adresse.

### Q2.1.6

> [!INDICATION]
> Traduire séparément les trois consignes de couleur sur leur échelle à huit bits. Repérer celles qui doivent être nulles.

> [!INDICATION]
> Lire dans le DT5 la plage du quatrième canal réservée à la variation et identifier la valeur donnant la pleine luminosité.

#### Solution

Le rouge et le bleu sont à zéro. La consigne verte de 50 % correspond idéalement à la valeur suivante sur l’échelle de 0 à 255.

$$
V_{\mathrm{vert,idéal}}=0{,}50\times255
$$

Le résultat de 127,5 est codé par **127** dans le DR2. Pour la luminosité globale, le mode de variation occupe l’intervalle 0 à 189 d’après le DT5. Sa borne supérieure, **189**, correspond à 100 %.

| Canal du projecteur | 1 · Rouge | 2 · Vert | 3 · Bleu | 4 · Luminosité |
|---|---:|---:|---:|---:|
| Valeur à envoyer | **0** | **127** | **0** | **189** |

> [!PIEGE]
> Pour la couleur, 127 et 128 encadrent 127,5 à la même distance. Le DR2 retient 127. Le canal global emploie sa propre plage de variation. Envoyer 255 sur ce quatrième canal sélectionnerait le mode statique.

### Q2.1.7

> [!INDICATION]
> Convertir la durée d’un bit en secondes. Se demander combien de durées de bit tiennent dans une seconde.

#### Solution

Le débit binaire $D_b$ est l’inverse du temps $T_b$ nécessaire à l’envoi d’un bit.

$$
D_b=\frac{1}{T_b}
$$

$$
D_b=\frac{1}{4\times10^{-6}}\ \mathrm{bit/s}
$$

On obtient **250 000 bit/s**, le débit prescrit par le DT4 pour le DMX 512 : la vitesse de transmission est **conforme au protocole**.

### Q2.1.8

> [!INDICATION]
> Sur le DT4, repérer le début de chaque canal puis délimiter les cases des bits de données.

> [!INDICATION]
> Numéroter les bits à partir de $D_0$. Replacer le poids fort à gauche pour l’écriture en base deux et additionner les poids des bits hauts pour le décimal.

#### Solution

On lit les huit bits de données entre le bit de départ et les deux bits d’arrêt. Le DT4 les transmet du poids faible $D_0$ au poids fort $D_7$. Pour écrire l’octet en binaire usuel, on les place dans l’ordre inverse.

| Canal | Bits lus de $D_0$ à $D_7$ | Binaire usuel | Décimal |
|---|---|---|---:|
| 13 | 11001100 | **00110011** | **51** |
| 14 | 10011011 | **11011001** | **217** |

$$
V_{13}=2^0+2^1+2^4+2^5
$$

$$
V_{14}=2^0+2^3+2^4+2^6+2^7
$$

> [!METHODE]
> Le bit de départ et les deux bits d’arrêt servent au cadrage. Pour décoder, relever les seuls bits de données qui valent 1 et additionner leurs poids. Le canal 14 est un bon contrôle de l’ordre des bits car sa valeur change si on confond lecture temporelle et écriture usuelle.

### Q2.1.9

> [!INDICATION]
> Partir de l’adresse de départ du projecteur, puis identifier le rang et la couleur associés à chacun des deux canaux lus.

> [!INDICATION]
> Diviser la valeur reçue par le maximum du canal de couleur. Comparer la consigne obtenue à ce qui était demandé au technicien.

#### Solution

À l’adresse 13, le premier canal reçu règle le rouge et le deuxième, le vert. Chaque composante varie sur l’échelle 0 à 255.

$$
I_{\mathrm{rouge}}=\frac{51}{255}\times100\,\%
$$

$$
I_{\mathrm{vert}}=\frac{217}{255}\times100\,\%
$$

Les consignes reçues sont **20 % pour le rouge** et **environ 85 % pour le vert**. La communication est conforme aux consignes vérifiées sur ces deux canaux.

> [!METHODE]
> Le relevé DT4 indique aussi 128 au canal 15 et 100 au canal 16. Les échelles du DT5 donnent alors environ 50 % de bleu et 53 % de luminosité globale, cette dernière étant codée sur l’intervalle de variation 0 à 189.

### 2.2 Étude de la sonorisation de la salle

La réverbération prolonge le son par réflexion. Le temps de réverbération se lit sur la décroissance après l’arrêt de la source. Dans une cellule active, le microphone et le haut-parleur font le lien avec le milieu acoustique, tandis que les convertisseurs relient les signaux électriques analogiques et le traitement numérique.

### Q2.2.1

> [!INDICATION]
> Comparer ce qu’entend un spectateur quand le son s’éteint très vite et quand les syllabes successives se recouvrent. Relier ces situations aux usages de la salle.

#### Solution

Avec un temps de réverbération trop court, le son s’éteint vite et la salle paraît sourde. Avec un temps trop long, les réflexions prolongent le son et superposent les syllabes, ce qui dégrade l’intelligibilité. **Le réglage doit être adapté à l’usage**, la parole et la musique n’appelant pas la même réverbération.

> [!METHODE]
> Pour la parole, la séparation audible des syllabes est essentielle. Pour une musique soutenue, une réverbération plus ample peut renforcer la continuité sonore. Le DT6 donne des valeurs générales et le DT7 donne les préréglages propres à cette salle.

### Q2.2.2

> [!INDICATION]
> Comparer les opérations nécessaires pour changer de configuration avec des absorbants mobiles et avec un traitement électroacoustique préréglé.

#### Solution

Le système actif CARMEN règle électroniquement les composantes acoustiques restituées dans la salle. Les préréglages permettent de passer rapidement d’un spectacle à l’autre, sans déplacer de panneaux ni modifier les parois à chaque changement. **Cette adaptation réduit le temps et le coût des reconfigurations entre spectacles.**

### Q2.2.3

> [!INDICATION]
> Suivre le parcours du son du microphone jusqu’au haut-parleur. Dans quelle partie du parcours le signal doit-il être numérique ?

> [!INDICATION]
> Placer une conversion de chaque côté du traitement et donner le sens de chacune.

#### Solution

Le microphone reçoit le son mesuré. La chaîne complétée du DR2 est la suivante.

| Fonction | Organe | Sortie |
|---|---|---|
| Capter | Microphone | Signal électrique analogique |
| Convertir | Convertisseur analogique/numérique (A/N) | Signal numérique |
| Traiter | Processeur numérique (DSP) | Signal numérique traité |
| Convertir | Convertisseur numérique/analogique (N/A) | Signal électrique analogique |
| Restituer | Haut-parleur | Son restitué simulant une réflexion |

> [!PIEGE]
> Le microphone fournit le signal électrique analogique qui entre dans le convertisseur A/N. Le convertisseur N/A intervient après le traitement afin que l’étage de restitution reçoive un signal analogique. Le son restitué par le haut-parleur joue le rôle d’une réflexion supplémentaire.

### Q2.2.4

> [!INDICATION]
> Relever le niveau à l’arrêt de la source et chercher, sur la décroissance, le moment où le niveau a chuté de 60 dB.

> [!INDICATION]
> Soustraire les abscisses correspondantes, puis chercher le préréglage dans le tableau du DT7.

#### Solution

Le temps de réverbération est la durée nécessaire à une décroissance de 60 dB après l’arrêt de la source. Sur le relevé, la source est arrêtée vers 0,25 s à 80 dB et le niveau atteint environ 20 dB vers 1,75 s.

$$
T_R\approx(1{,}75-0{,}25)\ \mathrm{s}
$$

**Le temps de réverbération est d’environ 1,5 s**, ce qui correspond au préréglage **opéra** dans le DT7.

> [!METHODE]
> La durée se lit comme un écart entre deux abscisses. La seconde est celle du passage au niveau diminué de 60 dB. Le relevé est irrégulier, si bien que les deux abscisses et la durée se lisent à la précision du graphique.

### 2.3 Étude du proscénium modulable (monte-orchestre)

Commencer par distinguer le maintien de la plateforme avec public de son déplacement sans public. En statique, la masse se convertit en poids par multiplication par l’intensité de la pesanteur, et 1 daN vaut 10 N. En mouvement uniforme, la puissance utile est le produit de l’effort et de la vitesse. Le rapport d’une transmission lie ses vitesses, tandis que son rendement lie ses puissances.

### Q2.3.1

> [!INDICATION]
> Repérer dans le DT9 la hauteur du logement situé sous la plateforme. Chercher dans le DT8 ce qui se passe pour les bandes lorsque la colonne est repliée.

#### Solution

Le DT9 indique une hauteur disponible de **770 mm** pour loger le mécanisme de levée. Les deux bandes du Spiralift s’enroulent lorsque la colonne se rétracte. **Le faible encombrement en position repliée** permet de loger le système sous la plateforme tout en disposant d’une grande course verticale.

> [!METHODE]
> D’après le DT8, la bande verticale perforée est stockée autour du mécanisme, et la bande horizontale dentelée sous celui-ci. À la montée, les bandes s’emboîtent pour former une colonne rigide. Cette configuration explique la faible hauteur nécessaire pour ranger la colonne.

### Q2.3.2

> [!INDICATION]
> Calculer le poids de l’ensemble des spectateurs en newtons, puis le convertir en décanewtons.

> [!INDICATION]
> Relire l’unité de la caractéristique de la structure dans le DT10 avant de l’ajouter à la charge due au public.

#### Solution

Les 104 spectateurs ont une masse moyenne de 90 kg chacun. Avec $g$ valant 9,81 m/s², le poids du public est calculé par le produit de sa masse totale par $g$.

$$
F_{\mathrm{public}}=104\times90\times9{,}81\ \mathrm{N}
$$

Cela donne 91 821,6 N, soit **9 182,16 daN**. La structure a une masse de 13 350 kg d’après le DT10. On ajoute son poids pour obtenir la charge totale en statique.

$$
F_{\mathrm{stat}}=(13\,350+104\times90)\times9{,}81\ \mathrm{N}
$$

La plateforme et son public exercent un poids total de **22 278,51 daN**.

> [!PIEGE]
> Le DT10 exprime la masse de la structure en kilogrammes. Son poids en daN est obtenu en multipliant d’abord par 9,81 puis en divisant par 10. Les 13 350 kg correspondent ainsi à 13 096,35 daN. Les éléments de correction officiels écrivent 13 350 et l’additionnent directement à 9 182,16 daN pour obtenir 22 532,16 daN : cette somme mélange une masse et un poids. Traitée comme en Q2.3.8, la masse de 13 350 kg donne 22 278,51 daN.

### Q2.3.3

> [!INDICATION]
> Exprimer la capacité totale avec un nombre inconnu de colonnes. Comparer cette capacité au poids trouvé à la question précédente.

> [!INDICATION]
> Choisir le premier entier admissible. Un écart faible entre le quotient et un entier mérite un calcul sans arrondi intermédiaire.

#### Solution

Dans le modèle de répartition de charge de la question, le nombre entier $n$ de colonnes doit vérifier la condition suivante.

$$
n\geq\frac{22\,278{,}51}{4\,450}
$$

Le quotient vaut environ 5,0064. Cinq colonnes ne peuvent reprendre que 22 250 daN, tandis que six peuvent reprendre 26 700 daN. **Six Spiralift sont nécessaires.**

> [!PIEGE]
> Arrondir le rapport à deux décimales pendant le calcul masquerait presque la marge. Multiplier la capacité d’une colonne par cinq permet de voir qu’il manque encore 28,51 daN.

### Q2.3.4

> [!INDICATION]
> Observer sur le DR3 le mouvement de sortie au niveau de la colonne. Identifier le mouvement de celle-ci dans le repère du schéma.

#### Solution

La colonne formée par les deux bandes d’acier se déploie ou se rétracte en **translation verticale**, selon l’axe $y$ du DR3.

### Q2.3.5

> [!INDICATION]
> Chercher la liaison qui couple une rotation et une translation le long d’un même axe. Utiliser le repère du DR3 pour préciser l’orientation.

#### Solution

Le DR3 modélise la conversion de la rotation d’entraînement en translation de la colonne par une **liaison hélicoïdale d’axe vertical $y$**.

> [!METHODE]
> Une liaison hélicoïdale impose une avance donnée par tour. Le pas de cette avance réapparaît dans le calcul de Q2.3.10. L’orientation se lit sur celle du mouvement de la colonne dans le DR3.

### Q2.3.6

> [!INDICATION]
> Suivre dans le DT9 les cotes entre les deux niveaux extrêmes. Délimiter la course du plateau avant de faire la somme.

> [!INDICATION]
> Mettre la distance et la vitesse dans des unités compatibles. Comparer la durée calculée à la limite, exprimée dans la même unité.

#### Solution

Les cotes du DT9 entre le niveau de rangement RP2 et le niveau scène donnent la course verticale.

$$
d=(2\,570+300+2\,330+300+330+120)\ \mathrm{mm}
$$

La course est de **5 950 mm**, soit 5,950 m. À la vitesse constante de 0,05 m/s, la durée de levée vaut le quotient de la course par la vitesse.

$$
t=\frac{5{,}950}{0{,}05}\ \mathrm{s}
$$

**La montée dure 119 s**, soit 1 min 59 s. Le maximum de 3 min du DT10 est respecté.

> [!PIEGE]
> Les 770 mm correspondent à l’emplacement du système de levée, sous le niveau RP2 : ils ne font pas partie de la course. Pour la course de la plateforme, on additionne uniquement les cotes comprises entre le niveau scène et le niveau RP2.

### Q2.3.7

> [!INDICATION]
> Suivre la transmission depuis le moteur triphasé jusqu’à la roue d’entraînement du Spiralift. Faire correspondre les symboles du DR3 aux organes indiqués dans le DT11.

#### Solution

Les organes à identifier sur le DR3, dans l’ordre de la transmission pour une branche, sont les suivants.

- **Motoréducteur** constitué du moteur triphasé et de son réducteur.
- **Accouplement élastique** en sortie du motoréducteur.
- **Renvoi d’angle** de rapport 1.
- **Transmission par roues dentées et chaîne**, de la roue menante de 21 dents à la roue menée de 54 dents.
- **Spiralift**, qui transmet l’effort à la colonne d’élévation puis à la plateforme.

La chaîne globale comporte **deux motoréducteurs synchronisés et six Spiralift**.

> [!METHODE]
> Le DT11 montre aussi les cardans de l’installation complète. Le schéma cinématique à compléter représente une seule branche d’entraînement. Placer les quatre étiquettes du DR3 en suivant le trajet du mouvement et conserver les positions des organes déjà nommés.

### Q2.3.8

> [!INDICATION]
> Faire l’inventaire des masses déplacées dans le cas de la levée, puis calculer l’effort à vitesse constante.

> [!INDICATION]
> Le déplacement et l’effort ont la même direction. Utiliser l’effort dans cette direction et la vitesse du plateau.

#### Solution

La levée a lieu sans public. La masse à déplacer comprend la structure de 13 350 kg et la charge maximale en mouvement de 10 000 kg. Dans le modèle de levée à vitesse constante, l’effort équivaut au poids de l’ensemble.

$$
F_{\mathrm{levée}}=(13\,350+10\,000)\times9{,}81\ \mathrm{N}
$$

L’effort vaut 229 063,5 N. La puissance utile en translation est le produit de l’effort et de la vitesse.

$$
P_{\mathrm{Mont\ orche}}=229\,063{,}5\times0{,}05\ \mathrm{W}
$$

Il faut reporter **11,45 kW** à la sortie des Spiralift, côté monte-orchestre, sur le DR3.

> [!METHODE]
> Le public intervient dans le calcul du maintien en statique. En mouvement, la valeur de 10 tonnes du DT10 est la charge transportée, à laquelle on ajoute la masse de la plateforme. Les pertes de transmission interviennent ensuite, quand on remonte vers les motoréducteurs.

### Q2.3.9

> [!INDICATION]
> Relever les trois rendements présents dans la chaîne du DR3 et les combiner dans leur ordre de traversée.

> [!INDICATION]
> Remonter de la puissance utile jusqu’aux arbres des motoréducteurs, puis répartir la puissance obtenue entre les deux branches symétriques.

#### Solution

Le rendement total entre les arbres de sortie des motoréducteurs et la plateforme est le produit des rendements du renvoi d’angle, de la transmission par chaîne et du Spiralift.

$$
\eta_{\mathrm{chaîne}}=0{,}98\times0{,}96\times0{,}70
$$

Il vaut 0,65856, soit environ 0,66. On ramène la puissance utile à l’entrée de cette chaîne.

$$
P_{2\mathrm{Motred}}=\frac{P_{\mathrm{Mont\ orche}}}{\eta_{\mathrm{chaîne}}}
$$

$$
P_{2\mathrm{Motred}}=\frac{11\,453{,}175}{0{,}65856}\ \mathrm{W}
$$

Dans le modèle symétrique, la puissance se répartit également entre les deux motoréducteurs synchronisés.

$$
P_{\mathrm{Motred}}=\frac{P_{2\mathrm{Motred}}}{2}
$$

Il faut **environ 17,39 kW au total**, soit **8,70 kW par arbre de sortie**.

> [!PIEGE]
> Le produit des rendements décrit les étages successifs d’une branche. Les branches étant en parallèle, on répartit la puissance totale entre elles. Garder 0,65856 pour le calcul et arrondir la puissance à la fin.

### Q2.3.10

> [!INDICATION]
> Utiliser le déplacement par tour au pignon du Spiralift. Mettre la vitesse linéaire dans la même unité de longueur que le pas, puis convertir les tours par seconde en tours par minute.

#### Solution

Un tour du pignon d’entraînement fait avancer la colonne de 52,9 mm. En utilisant des millimètres pour la vitesse linéaire et le pas, on obtient la fréquence de rotation en tours par seconde.

$$
N_{\mathrm{Spiralift}}=\frac{v}{p}
$$

$$
N_{\mathrm{Spiralift}}=\frac{50}{52{,}9}\ \mathrm{tr/s}
$$

On obtient **0,945 tr/s**. En multipliant par 60, la vitesse à reporter sur le DR3 est d’environ **56,7 tr/min**.

> [!METHODE]
> Le pas mesure une longueur par tour. Diviser une longueur par seconde par cette longueur par tour donne des tours par seconde. Pour la valeur en tours par minute, compter les tours parcourus en soixante secondes.

### Q2.3.11

> [!INDICATION]
> Identifier la roue entraînante et la roue entraînée, ainsi que le rapport du renvoi d’angle.

> [!INDICATION]
> Vérifier que le rapport pignons-chaîne donne bien une réduction, puis remonter à la vitesse de sortie du motoréducteur.

#### Solution

Le renvoi d’angle a un rapport de 1. Pour la transmission par chaîne, le rapport de vitesse de la roue menée à la roue menante est le rapport inverse de leurs nombres de dents.

$$
r=\frac{Z_{\mathrm{menante}}}{Z_{\mathrm{menée}}}
$$

$$
r=\frac{21}{54}
$$

Le rapport est bien voisin de 0,39. On calcule la vitesse requise à la sortie du motoréducteur en gardant les valeurs intermédiaires non arrondies.

$$
N_{\mathrm{Motred}}=\frac{N_{\mathrm{Spiralift}}}{r}
$$

$$
N_{\mathrm{Motred}}=\frac{60\times50/52{,}9}{21/54}\ \mathrm{tr/min}
$$

La vitesse requise est d’environ **145,8 tr/min**.

> [!METHODE]
> La chaîne parcourt le même nombre de dents par unité de temps sur les deux roues. La roue de 54 dents effectue donc moins de tours que celle de 21 dents. Pour remonter de la roue menée à l’arbre moteur, on divise sa vitesse par le rapport de réduction.

### Q2.3.12

> [!INDICATION]
> Faire les deux comparaisons au même endroit de la chaîne, à la sortie du réducteur. Appliquer son rendement à la puissance moteur avant de comparer.

> [!INDICATION]
> L’alimentation est directe. Utiliser la vitesse nominale du DT10 et le rapport pignons-chaîne du DR3 pour examiner la vitesse du plateau et le temps de levée.

#### Solution

Chaque moteur fournit 11 kW au nominal. Le réducteur a un rendement de 0,90.

$$
P_{\mathrm{disponible}}=11\times0{,}90\ \mathrm{kW}
$$

La puissance nominale disponible en sortie est de **9,9 kW par motoréducteur**, au-dessus des 8,70 kW requis à la vitesse de référence. La vitesse nominale de **152 tr/min** en alimentation directe dépasse légèrement les quelque 146 tr/min requis. La vitesse de levée théorique à ce régime se déduit du rapport et du pas du DR3.

$$
v_{\mathrm{nom}}=\frac{152}{60}\times\frac{21}{54}\times0{,}0529\ \mathrm{m/s}
$$

Avec environ 0,0521 m/s, la montée prend environ 114 s à vitesse constante. La puissance par arbre, calculée en appliquant la relation de Q2.3.9 à cette vitesse, est d’environ 9,06 kW. **Les deux motoréducteurs sont dimensionnés pour lever la charge maximale en moins de 3 min.**

> [!METHODE]
> La marge de puissance s’apprécie au régime qui sert à vérifier la levée. À 152 tr/min, la vitesse linéaire calculée augmente d’environ 4 % par rapport à 0,05 m/s. La puissance utile augmente dans la même proportion à effort constant, et la puissance requise en sortie de chaque réducteur reste inférieure à la puissance disponible.

### 2.4 Synthèse partie 2

La synthèse peut s’appuyer sur un résultat précis par équipement. Associer chaque caractéristique à l’usage de la salle ou à un effet sur la consommation, l’entretien ou l’aménagement.

### Q2.4.1

> [!INDICATION]
> Pour chaque équipement étudié, retenir un fait vérifié et expliquer ce qu’il apporte à l’exploitation du théâtre. Inclure la commande des lumières dans le bilan de l’éclairage.

#### Solution

**La salle adapte ses équipements à chaque spectacle.** Les LED PAR64 fournissent plus de lumens par watt et leurs remplacements sont moins fréquents. Le DMX permet de régler à distance les effets lumineux. Les cellules actives CARMEN changent rapidement la réverbération, ce qui évite de reconfigurer matériellement la salle entre les spectacles. Enfin, le Spiralift rend le proscénium modulable malgré le faible espace disponible sous la plateforme. Son faible bruit et son entretien limité conviennent au fonctionnement régulier du théâtre.

## Bilan

- **Comparer des émissions.** Mettre les inventaires sur un même périmètre, convertir le dosage en masse et exprimer le gain relativement à la solution de référence. Les questions Q1.4 et Q1.5 se transposent à d’autres choix de matériaux.
- **Séparer rendement lumineux et résultat sur scène.** Revoir le calcul de l’aire d’un disque et les unités lux, lumen et watt. L’efficacité se lit en lumens par watt. L’éclairement reçu dépend aussi de la géométrie et de la distance.
- **Décoder un canal DMX.** Réviser la soustraction des deux voies, le découpage en bits et les puissances de deux. L’adresse sélectionne la position des canaux dans la trame et le tableau constructeur donne leur interprétation.
- **Lire une durée et décrire une chaîne d’information.** Revoir la mesure d’un écart entre deux instants et le rôle des conversions A/N et N/A. Le temps de décroissance mesuré renvoie ici au préréglage opéra.
- **Dimensionner une transmission.** Séparer poids statique et charge en mouvement, convertir les unités et conserver les valeurs intermédiaires avant de choisir le nombre d’actionneurs. Pour vérifier un moteur, comparer les grandeurs requises et disponibles au même arbre.
