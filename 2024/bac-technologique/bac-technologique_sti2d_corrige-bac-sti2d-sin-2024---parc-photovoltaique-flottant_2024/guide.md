# Bac technologique STI2D — Corrigé — Bac STI2D SIN 2024 - Parc photovoltaïque flottant 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/408172b4d30dac2bbf2e78942e0dcc0546e02abe#diff-fbe029374c8764a3382edbf0376e675c373b6c0558224df6217ee6c4049a22ad) |

## Présentation du sujet

Le parc de Saint-Élix-le-Château produit de l’électricité sur le lac du Vignoble. Deux questions guident l’étude. Comment produire davantage avec la surface disponible tout en préservant le lac ? Comment l’exploitant peut-il distinguer un défaut d’un simple changement des conditions météorologiques ?

L’épreuve dure **4 h**. Ses **49 questions** se répartissent en deux ensembles indépendants, à rendre sur des copies séparées avec les documents réponses.

- **Partie commune, 2 h 30 pour 12 points.** Les parties 1 et 2 comparent les impacts et les choix d’implantation. Les parties 3 et 4 vérifient la flottaison et le maintien en position. La partie 5 décrit le réseau de la centrale.
- **Partie spécifique SIN, 1 h 30 pour 8 points.** Les parties A et B suivent une mesure depuis le capteur jusqu’au superviseur. La partie C construit un diagnostic et la partie D dimensionne la vidéosurveillance.

Une première lecture des tableaux permet de traiter rapidement les questions 1.1, 2.1, 4.1, A.1 et B.3. Réserver du temps aux tracés et au remplissage des documents réponses. Pour les calculs, les principales difficultés sont les changements d’unité, le choix du bon module photovoltaïque et le passage d’un octet écrit en hexadécimal aux bits réellement transmis.

## Partie commune

Les documents techniques DT1 à DT13 apportent les données à exploiter sur les documents réponses DR1 à DR7. Les réponses chiffrées ci-dessous permettent de compléter les tableaux puis de justifier les choix.

## Partie 1 — Le parc photovoltaïque flottant permet-il de réduire l’impact environnemental ?

L’étude compare d’abord le parc au mix électrique français, puis à une centrale au sol. Dans les deux cas, on fixe la même quantité d’électricité produite sur un an.

**Rappel de cours.** Une part exprimée en pourcentage se divise par 100 avant de multiplier une grandeur. Un facteur d’émission indique la masse de gaz à effet de serre exprimée en équivalent CO₂ pour une unité d’énergie produite.

### Q1.1

> [!INDICATION]
> Dans le DT1, distinguer la part d’une filière dans la production française et la quantité de CO₂ comptabilisée par MWh.

#### Solution

On parcourt la colonne « Impact CO₂ » du DT1. Trois lignes ont un facteur strictement positif. **Le charbon, le fioul et le gaz** participent donc aux émissions comptabilisées dans cette étude. Les autres filières ont un facteur nul dans le modèle du document.

### Q1.2

> [!INDICATION]
> Prendre pour référence la quantité d’électricité que le parc fournit en un an. Que produirait chaque filière si cette quantité était fournie par le mix français ?

> [!INDICATION]
> S’aider de la ligne « Gaz » du DR1. Vérifier l’unité obtenue en multipliant des MWh par des tonnes par MWh.

#### Solution

Le DR1 note $P$ la production **annuelle**, soit 15 450 MWh. Pour la filière $i$, on calcule d’abord l’énergie $W_i$ associée à sa fraction $p_i$, puis la masse $M_i$ due à son facteur d’émission $f_i$.

$$W_i=p_iP$$

$$M_i=f_iW_i$$

Pour le charbon, la part est de 0,7 %. Les deux opérations successives donnent

$$W_{\text{charbon}}=\frac{0{,}7}{100}\times15\,450\ \mathrm{MWh}$$

$$W_{\text{charbon}}=108{,}15\ \mathrm{MWh}$$

$$M_{\text{charbon}}=0{,}986\times108{,}15\ \mathrm{t}$$

$$M_{\text{charbon}}\approx106{,}64\ \mathrm{t}$$

On complète de la même façon les autres lignes du **DR1**.

| Filière | Part | Énergie (MWh) | Facteur (t éq. CO₂/MWh) | Masse (t éq. CO₂) |
|---|---:|---:|---:|---:|
| Gaz | 6,3 % | 973,35 | 0,429 | 417,57 |
| Charbon | 0,7 % | 108,15 | 0,986 | 106,64 |
| Fioul | 0,4 % | 61,80 | 0,777 | 48,02 |

Pour éviter de cumuler les erreurs d’arrondi, on additionne les produits non arrondis.

$$M_{\mathrm{tot}}=M_{\mathrm{gaz}}+M_{\text{charbon}}+M_{\mathrm{fioul}}$$

$$M_{\mathrm{tot}}=572{,}22165\ \mathrm{t}$$

Pour le photovoltaïque, le DT1 compte zéro tonne par MWh. À production annuelle égale, la différence représente **environ 572,2 t éq. CO₂ évitées chaque année**.

> [!PIEGE]
> Les trois filières ne fournissent ensemble que 7,4 % de l’électricité du mix. Répartir les 15 450 MWh entre ces trois filières seules surestimerait les émissions évitées.

### Q1.3

> [!INDICATION]
> Repérer dans la présentation les deux surfaces qui interviennent dans l’exigence du DT3. Que comprend la surface d’un îlot ?

#### Solution

Les 6,8 ha de panneaux seuls ne représentent qu’une partie de la surface occupée. Le cahier des charges porte sur la totalité des îlots, soit 12 ha pour un lac de 27,6 ha.

$$p=\frac{S_{\text{îlots}}}{S_{\mathrm{lac}}}$$

$$p=\frac{12}{27{,}6}$$

La proportion vaut environ 0,435. On l’exprime en pourcentage en la multipliant par 100.

$$\boxed{p\approx43{,}5\,\%}$$

Le DT3 exige une occupation strictement inférieure à 50 %. **Le parc respecte cette limite.** Les 15,6 ha restants représentent environ 56,5 % du lac. Cette surface libre laisse pénétrer le rayonnement nécessaire à la photosynthèse dans l’eau.

### Q1.4

> [!INDICATION]
> Imaginer qu’on agrandisse la centrale de Cintegabelle en conservant la même production annuelle par hectare. Par quel facteur faudrait-il multiplier sa production ?

> [!INDICATION]
> Dans la dernière ligne du DR2, identifier précisément la nature du sol dont on doit compter les hectares.

#### Solution

Le DT2 donne 7,19 ha pour le parc de Cintegabelle, dont 2,4 ha de panneaux. Toute l’emprise du parc au sol mobilise du terrain. À productivité constante, la surface et l’énergie annuelle varient dans le même rapport.

$$S_{\mathrm{sol}}=S_{\text{Cintegabelle}}\frac{E_{\text{Saint-Élix}}}{E_{\text{Cintegabelle}}}$$

$$S_{\mathrm{sol}}=7{,}19\times\frac{15\,450}{6\,700}\ \mathrm{ha}$$

$$S_{\mathrm{sol}}\approx16{,}58\ \mathrm{ha}$$

**DR2 — Comparaison des surfaces**

| Grandeur | Cintegabelle, au sol | Saint-Élix, sur l’eau |
|---|---:|---:|
| Surface du parc existant | 7,19 ha | 12 ha |
| Production annuelle | 6 700 MWh | 15 450 MWh |
| Terres cultivables mobilisées pour 15 450 MWh par an | 16,58 ha | 0 ha |

Dans le modèle du DR2, les deux îlots occupent 12 ha d’eau et aucune surface cultivable. La différence entre les deux valeurs de la dernière ligne donne **16,58 ha de terres cultivables épargnées**.

> [!PIEGE]
> Retrancher les 12 ha du lac reviendrait à calculer une différence d’emprises totales. Le bilan demandé porte uniquement sur les terres cultivables.

### Q1.5

> [!INDICATION]
> Lire chaque commentaire du DR3 du point de vue des deux installations. Certains effets peuvent être comparables.

#### Solution

Le signe + indique une appréciation favorable, le signe − une appréciation défavorable et 0 un effet jugé neutre. La comparaison menée en 1.4 permet de chiffrer la deuxième ligne.

| Critère | Flottant | Au sol | Justification |
|---|:---:|:---:|---|
| Température et production | + | − | L’eau rafraîchit les panneaux, ce qui favorise la production. |
| Occupation des terres cultivables | + | − | À énergie annuelle égale, les îlots occupent le lac et préservent 16,58 ha de terres. |
| Faune et flore | 0 | 0 | Les nuisances sont limitées dans les deux cas, avec des mesures compensatoires telles que haies et nichoirs. |
| Impact visuel | + | − | Les îlots dépassent l’eau de 44 cm au plus. Les panneaux au sol inclinés à 30° sont plus visibles. |
| Maintenance | − | + | Les passerelles et l’humidité rendent les interventions sur l’eau plus difficiles. |

**La grille avantage la centrale flottante.** Le refroidissement, la préservation du foncier agricole et la discrétion visuelle sont en sa faveur. Le parc au sol garde l’avantage pour l’entretien. Pour la faune et la flore, les mesures compensatoires expliquent l’appréciation neutre retenue pour les deux projets.

### Q1.6

> [!INDICATION]
> Construire un argument par comparaison. À quoi faut-il comparer le parc pour parler d’émissions ? Quel autre site permet d’évaluer l’effet sur les terres ?

#### Solution

**La centrale réduit les impacts étudiés.** Pour 15 450 MWh par an, la comparaison au mix électrique du DT1 donne 572,2 t éq. CO₂ évitées par an, au-delà des 12 t annuelles visées par le DT3. La comparaison à Cintegabelle fait apparaître une économie de 16,58 ha de terres cultivables.

Le parc a néanmoins des effets sur le milieu aquatique, notamment par l’ombre créée. Limiter son emprise à moins de la moitié du lac contribue à préserver l’éclairement. Les données du DT1 permettent cette comparaison pour la production électrique. Un bilan du cycle de vie demanderait aussi des données sur la fabrication, l’installation et la fin de vie.

> [!METHODE]
> Pour argumenter une conclusion environnementale, préciser la quantité de service rendu, la référence choisie et l’indicateur obtenu. Ici, la même énergie annuelle sert à deux comparaisons différentes.

## Partie 2 — Comment optimiser la production d’énergie électrique dans l’espace disponible du plan d’eau ?

Le raisonnement change d’échelle au cours de cette partie. On étudie d’abord toute la centrale, puis une rangée de 20 panneaux et enfin l’espace nécessaire pour répéter cette rangée.

**Rappel de cours.** La puissance crête, en Wc, caractérise le panneau dans des conditions de référence. L’énergie, en Wh ou en kWh, cumule la production au cours du temps. Une simulation annuelle tient compte des variations d’ensoleillement.

### Q2.1

> [!INDICATION]
> Repérer la colonne du DT5 correspondant à la référence exacte du module. Quelle grandeur faut-il additionner pour l’ensemble des panneaux ?

#### Solution

La référence SPR-Max3-425 correspond à une puissance crête de 425 Wc par module. Les 34 000 modules étant identiques, la puissance installée est

$$P_c=N P_{\mathrm{module}}$$

$$P_c=34\,000\times425\ \mathrm{Wc}$$

$$P_c=14\,450\,000\ \mathrm{Wc}$$

$$\boxed{P_c=14{,}45\ \mathrm{MWc}}$$

Cela représente 1,45 MWc de plus que les 13 MWc annoncés par le client.

### Q2.2

> [!INDICATION]
> Chercher dans la garantie du DT4 la fraction de puissance minimale qui subsiste à la date demandée. Vérifier sur quelle puissance initiale elle s’applique.

#### Solution

Le constructeur garantit directement 92 % de la puissance initiale après 25 ans. Ce pourcentage porte sur la puissance calculée en 2.1.

$$P_{c25}=\frac{92}{100}\,P_c$$

$$P_{c25}=0{,}92\times14{,}45\ \mathrm{MWc}$$

$$\boxed{P_{c25}=13{,}294\ \mathrm{MWc}}$$

L’exigence du DT3 est d’au moins 13 MWc à cet horizon. La puissance garantie dépasse le minimum de 0,294 MWc, soit 294 kWc. **La conformité est vérifiée.**

> [!PIEGE]
> Appliquer en plus une dégradation annuelle à la puissance déjà garantie à 25 ans compterait deux fois l’effet du vieillissement.

### Q2.3

> [!INDICATION]
> Sur le DR4, repérer qui fournit l’énergie le jour. Suivre les connexions du DT6 jusqu’au point où l’énergie est injectée.

#### Solution

Le jour, les panneaux reçoivent le rayonnement et fournissent la puissance électrique. On oriente chaque flèche du flux électrique de la sortie d’un bloc vers l’entrée du suivant.

```text
Chaîne de panneaux
        ↓
     Onduleur
        ↓
Transformateur 400 V / 20 kV
        ↓
 Poste de livraison
        ↓
Réseau de distribution 20 kV
```

Le flux de jour quitte le poste de livraison et entre dans le réseau. Sur le schéma de nuit du DR4, le réseau alimente les auxiliaires via le poste. **Le sens de l’échange entre le poste et le réseau s’inverse.**

### Q2.4

> [!INDICATION]
> Distinguer deux transformations successives. À quel endroit change la nature du courant ? À quel endroit la tension change-t-elle de domaine ?

#### Solution

DC désigne le courant continu et AC le courant alternatif. BT signifie basse tension et HTA désigne ici le domaine de la haute tension auquel appartiennent les 20 kV du réseau.

| Liaison du DR4 | Nature du flux |
|---|---|
| Panneaux vers onduleur | **DC BT** — continu basse tension |
| Onduleur vers transformateur | **AC BT** — alternatif basse tension, 400 V |
| Transformateur vers poste de livraison puis réseau | **AC HTA** — alternatif haute tension, 20 kV |

**L’onduleur convertit l’électricité continue des panneaux en alternatif compatible avec le réseau**, notamment pour la fréquence et la synchronisation. Le transformateur élève ensuite la tension alternative de 400 V à 20 kV. La dérivation vers les auxiliaires reste en AC BT, comme indiqué sur le DR4.

### Q2.5

> [!INDICATION]
> Vérifier le nombre de modules inclus dans la simulation. Rechercher leur technologie dans le DT5 puis relever séparément l’inclinaison et l’azimut.

#### Solution

Les cellules du SPR-Max3-425 sont en silicium monocristallin. Les panneaux sur flotteurs sont ventilés à l’air libre. Pour la rangée considérée, la puissance à saisir se calcule en kWc.

$$P_{\text{rangée}}=N_{\text{rangée}}P_{\mathrm{module}}$$

$$P_{\text{rangée}}=\frac{20\times425}{1\,000}\ \mathrm{kWc}$$

**DR5 — Configuration de PVGIS**

| Paramètre | Valeur à sélectionner ou à saisir |
|---|---|
| Technologie | Silicium monocristallin |
| Montage | À l’air libre |
| Puissance crête | 8,5 kWc |
| Inclinaison | 11° |
| Azimut | 15° |

L’inclinaison décrit l’angle du panneau avec l’horizontale. L’azimut repère son orientation dans le plan horizontal.

### Q2.6

> [!INDICATION]
> Lire la définition et surtout l’unité des trois colonnes du DT8. Repérer celle qui donne l’énergie électrique d’une rangée.

#### Solution

Le DT8 donne la production mensuelle en kWh dans la colonne $E_m$. La colonne $H(i)_m$ est exprimée en kWh par mètre carré et concerne l’irradiation reçue. La dernière colonne décrit la variabilité interannuelle.

Pour l’inclinaison de 11°, on relève sur la ligne « Total » de la première colonne numérique la valeur demandée pour le DR6.

$$\boxed{E_{\mathrm{an}}=10\,002{,}5\ \mathrm{kWh}}$$

La somme des douze valeurs mensuelles imprimées vaut 11 967,5 kWh. Le DT8 est donc incohérent sur ce point. La question demande de relever le total, que l’on conserve pour le DR6.

### Q2.7

> [!INDICATION]
> Lire l’unité de la cote sur la figure 4 et la comparer à celle qu’exige le ratio du DR6.

> [!INDICATION]
> Pour chaque inclinaison, combien de kWh une rangée produit-elle annuellement par mètre de profondeur occupé ?

#### Solution

La figure 4 cote le pas $D_p$ en centimètres. Les distances 158, 205 et 251 deviennent respectivement 1,58 m, 2,05 m et 2,51 m après division par 100. On rapporte l’énergie annuelle d’une rangée à ce pas.

$$R_A=\frac{E_{\mathrm{an}}}{D_p}$$

Pour la première ligne du calcul,

$$R_A(11^\circ)=\frac{10\,002{,}5}{1{,}58}\ \mathrm{kWh\,m^{-1}}$$

$$R_A(11^\circ)\approx6\,330{,}7\ \mathrm{kWh\,m^{-1}}$$

Les trois quotients donnent le **DR6** complété.

| Inclinaison | $D_p$ (m) | $E_{\mathrm{an}}$ (kWh) | $R_A$ (kWh par mètre) |
|---|---:|---:|---:|
| 11° | 1,58 | 10 002,5 | **6 330,7** |
| 22° | 2,05 | 12 673 | **6 182,0** |
| 35° | 2,51 | 13 053 | **5 200,4** |

> [!METHODE]
> Multiplier le ratio obtenu par le pas en mètres doit redonner l’énergie de la rangée, aux arrondis près. Ce contrôle permet aussi de repérer une erreur d’un facteur 100 dans les distances.

### Q2.8

> [!INDICATION]
> Comparer les classements obtenus avec l’énergie annuelle seule puis avec le ratio. Lequel traduit la contrainte de surface imposée par le lac ?

#### Solution

Augmenter l’inclinaison accroît ici la production d’une rangée. Elle passe de 10 002,5 kWh à 11° à 13 053 kWh à 35°. Mais un panneau plus redressé porte davantage d’ombre sur la rangée suivante. Le pas doit donc augmenter.

Sur une profondeur disponible $L$, on peut disposer approximativement $L/D_p$ rangées identiques, en négligeant les effets de bord. Leur production annuelle est alors

$$E_{\mathrm{tot}}\approx L\,R_A$$

À profondeur fixée, il faut donc maximiser le ratio. **Parmi les trois solutions, 11° avec 1,58 m de pas permet la meilleure utilisation de la surface**, avec environ 6 331 kWh par mètre sur un an. Cette conclusion suppose que les pertes en aval sont comparables.

## Partie 3 — Comment maintenir des modules photovoltaïques en surface d’un plan d’eau en toute sécurité et en minimisant les impacts environnementaux ?

On cherche d’abord comment les efforts sont transmis jusqu’au milieu qui supporte les panneaux. On distingue ensuite la surface qui fait écran à la lumière de celle qui intervient dans la flottaison.

**Rappel de cours.** La poussée d’Archimède est une force verticale dirigée vers le haut. Sa valeur est le poids du volume d’eau déplacé. Pour un flotteur de section constante, ce volume est le produit de la section d’appui par la hauteur immergée.

### Q3.1

> [!INDICATION]
> Sur les deux dessins du DT9, partir d’un panneau et suivre les pièces qui portent son poids. Repérer où la charge finit par être transmise au sol.

#### Solution

Sur le DR7, les liaisons mécaniques relient les pièces qui se transmettent les efforts. Dans la première solution, l’eau soutient les flotteurs. Les deux autres solutions s’appuient sur des parties différentes du site.

- **Solution 2.** Sous le plancher, les **pilotis** descendent jusqu’au **fond de l’étang**. Ce sont les deux cases à compléter de haut en bas.
- **Solution 3.** Sous les fixations, le **plancher** est suspendu aux câbles. Ceux-ci transmettent les efforts aux **piliers**, implantés sur les rives gauche et droite.

### Q3.2

> [!INDICATION]
> Reconstituer le rectangle extérieur du DT10. Compter ensuite les motifs de chacun des deux types de hachures.

> [!INDICATION]
> Les hachures indiquent les ouvertures. Quelle opération permet de passer de la surface du rectangle à celle qui arrête les rayons ?

#### Solution

Les deux largeurs de 1 046 et 758 mm sont côte à côte. Leur somme donne la largeur du rectangle, dont l’autre dimension est de 1 812 mm.

$$S=(l_1+l_2)L$$

$$S=(1\,046+758)\times1\,812\ \mathrm{mm^2}$$

$$S=3\,268\,848\ \mathrm{mm^2}$$

Un mètre carré contient un million de millimètres carrés. On obtient donc **3,268848 m²**, soit environ 3,27 m².

Les deux ouvertures centrales de surface $S_1$ et les quatre ouvertures latérales de surface $S_2$ sont à retirer.

$$S_m=S-2S_1-4S_2$$

$$S_m=(3\,268\,848-2\times63\,248-4\times35\,140)\ \mathrm{mm^2}$$

$$\boxed{S_m=3{,}001792\ \mathrm{m^2}}$$

On répète le même ensemble 34 000 fois.

$$S_{mt}=N S_m$$

$$S_{mt}=34\,000\times3{,}001792\ \mathrm{m^2}$$

$$\boxed{S_{mt}\approx102\,000\ \mathrm{m^2}}$$

> [!METHODE]
> Contrôler le sens physique du calcul. Les 10,2 ha masqués sont inférieurs aux 12 ha occupés par les îlots, car la lumière passe par les ouvertures.

### Q3.3

> [!INDICATION]
> Examiner ce qui change pour l’eau sous un module en termes de rayonnement reçu, de circulation de l’air et d’humidité.

#### Solution

**L’évaporation diminue sous la centrale** pour deux raisons complémentaires.

- La surface directement exposée au soleil diminue d’environ 10,2 ha. Les flotteurs blancs réfléchissent aussi une partie du rayonnement. L’eau reçoit moins de chaleur pour se vaporiser.
- La couverture freine le vent au contact de l’eau. L’air humide est moins vite remplacé par de l’air sec. Or l’évaporation ralentit quand l’humidité de l’air augmente.

### Q3.4

> [!INDICATION]
> Décomposer l’ouverture blanche de la figure 5 en une partie rectiligne et deux extrémités arrondies. Quelle figure forment ces extrémités réunies ?

#### Solution

L’aire du rectangle extérieur est $L\ell$. L’ouverture centrale comprend un rectangle de longueur $a$ et de largeur $d$, ainsi que deux demi-disques. Réunis, ceux-ci forment un disque de rayon $d/2$.

$$S_a=L\ell-ad-\frac{\pi d^2}{4}$$

Avec toutes les longueurs en millimètres,

$$S_a=\left(1\,890\times980-631\times315-\frac{\pi\times315^2}{4}\right)\mathrm{mm^2}$$

$$S_a\approx1\,575\,504\ \mathrm{mm^2}$$

$$\boxed{S_a\approx1{,}576\ \mathrm{m^2}}$$

> [!PIEGE]
> La cote 315 mm traverse toute l’ouverture. L’utiliser comme rayon multiplierait par quatre la surface retirée pour les extrémités arrondies.

### Q3.5

> [!INDICATION]
> Écrire l’équilibre vertical entre le poids de l’ensemble et la poussée de l’eau. Employer la valeur de la surface imposée pour cette question.

#### Solution

La masse de 34,4 kg inclut le panneau, le flotteur et la structure d’accrochage. Le poids vaut $mg$. La masse d’eau déplacée est $\rho S_a h_i$, d’où l’équilibre

$$mg=\rho S_a h_i g$$

On simplifie par $g$ et on isole la hauteur.

$$h_i=\frac{m}{\rho S_a}$$

La question fixe la surface à 1,60 m². Avec une masse volumique de 1 000 kg/m³,

$$h_i=\frac{34{,}4}{1\,000\times1{,}60}\ \mathrm{m}$$

$$h_i=0{,}0215\ \mathrm{m}$$

$$\boxed{h_i=21{,}5\ \mathrm{mm}}$$

> [!METHODE]
> Le volume immergé doit déplacer 34,4 kg d’eau, soit 34,4 litres. Le produit de 1,60 m² par 0,0215 m redonne bien ce volume.

### Q3.6

> [!INDICATION]
> Sur la figure 6, comparer la hauteur immergée à l’épaisseur totale du flotteur. Le bord supérieur est-il encore hors de l’eau ?

#### Solution

La hauteur restant hors de l’eau vaut

$$h_{\text{libre}}=h_{\text{flotteur}}-h_i$$

$$h_{\text{libre}}=(150-21{,}5)\ \mathrm{mm}$$

$$\boxed{h_{\text{libre}}=128{,}5\ \mathrm{mm}}$$

**La structure reste en surface** à l’équilibre étudié. Le poids est compensé alors que le flotteur n’est que partiellement immergé.

## Partie 4 — Comment stabiliser la position de la centrale sur le lac, éviter sa dérive ?

Le calcul porte sur l’îlot Sud soumis au vent de nord-ouest. On part du record de vent, on lit la force correspondante puis on vérifie combien d’ancrages peuvent la reprendre.

**Rappel de cours.** Pour une force faisant un angle avec l’horizontale, sa composante horizontale est le produit de son intensité par le cosinus de cet angle.

### Q4.1

> [!INDICATION]
> Identifier la ligne de la fiche de Palaminy qui décrit un événement extrême, puis consulter la colonne annuelle.

#### Solution

Dans le DT11, la ligne « La rafale maximale de vent » donne le record observé en décembre 2011.

$$\boxed{V_{\max}=33{,}7\ \mathrm{m\,s^{-1}}}$$

La vitesse moyenne sur dix minutes ne caractérise pas l’effort maximal recherché.

### Q4.2

> [!INDICATION]
> Sur le DT12, localiser la rafale en abscisse. Projeter le point de la courbe sur l’axe qui porte les unités de force.

#### Solution

À 33,7 m/s, un peu avant la graduation 35 m/s, on monte verticalement jusqu’à la courbe de l’îlot Sud. On se déplace ensuite horizontalement vers l’axe des forces. L’ordonnée se situe entre 200 et 225 kN. On retient pour la suite la lecture approchée

$$\boxed{F_v\approx214\ \mathrm{kN}}$$

### Q4.3

> [!INDICATION]
> Encadrer le couple mesuré entre deux lignes du DT13. Laquelle permet d’éviter d’attribuer au pieu une résistance trop élevée ?

#### Solution

Dans la colonne du couple en N·m, les deux valeurs entourant la mesure de 6 700 N·m sont 6 404 et 7 294 N·m. Les capacités augmentent avec le couple. Retenir 7 294 N·m reviendrait à attribuer au pieu une résistance correspondant à un couple que l’essai n’a pas atteint.

**On retient la ligne à 6 404 N·m**, valeur tabulée immédiatement inférieure à la mesure.

### Q4.4

> [!INDICATION]
> Un filin tendu tire sur son ancrage. Choisir dans le DT13 le groupe de colonnes correspondant à cette sollicitation et repérer l’unité demandée.

#### Solution

Sur la ligne de 6 404 N·m, le DT13 donne une capacité en compression de 94,5 kN. La sollicitation qui tend à extraire le pieu se lit sous « Capacité en tension », dans la colonne des kN.

$$\boxed{T_{A,\mathrm{L5K}}=47{,}3\ \mathrm{kN}}$$

### Q4.5

> [!INDICATION]
> Dessiner le triangle formé par l’effort axial et ses deux composantes. Laquelle s’oppose à la dérive horizontale ?

> [!INDICATION]
> Après la division, tester les deux entiers voisins. Le total mobilisable doit suffire à équilibrer le vent.

#### Solution

L’angle entre le pieu et l’horizontale vaut 12°. La composante utile d’un pieu est le côté adjacent à cet angle.

$$T_H=T_{A,\mathrm{L5K}}\cos(12^\circ)$$

$$T_H=47{,}3\cos(12^\circ)\ \mathrm{kN}$$

$$\boxed{T_H\approx46{,}3\ \mathrm{kN}}$$

Pour $n$ pieux partageant l’effort dans la direction étudiée, la condition s’écrit

$$nT_H\geq F_v$$

$$\frac{F_v}{T_H}=\frac{214}{47{,}3\cos(12^\circ)}$$

$$\frac{F_v}{T_H}\approx4{,}63$$

Quatre pieux reprennent environ 185 kN et cinq environ 231 kN. Il faut donc **cinq pieux au minimum**. Le choix reste valable même pour une lecture de 225 kN sur la courbe.

> [!PIEGE]
> L’arrondi à l’entier supérieur découle de la condition de résistance. Un arrondi à l’entier le plus proche ne garantit pas que l’effort soit repris.

## Partie 5 — Comment structurer le réseau de communication ?

Les mesures et les images doivent être accessibles sur place et à distance. La figure 8 représente une partie des équipements reliés au réseau Ethernet du parc.

**Rappel de cours.** Une adresse IPv4 contient 32 bits. Le nombre après la barre oblique indique combien de bits forment le préfixe du réseau. Les autres permettent de distinguer les hôtes de ce réseau.

### Q5.1

> [!INDICATION]
> Dans le DT7, lire l’intitulé de l’échange qui concerne le logiciel SCADA. Quelle information lui parvient après l’acquisition ?

#### Solution

Le logiciel SCADA récupère les données de production numérisées et les affiche à l’exploitant. Il reçoit donc **un flux d’informations numériques**. Il s’agit par exemple de valeurs de mesure codées en bits.

### Q5.2

> [!INDICATION]
> Prendre pour modèle l’adresse de la station météo. Quels bits doivent rester identiques pour appartenir au même sous-réseau ?

> [!INDICATION]
> Écarter les adresses réservées au réseau et à la diffusion, puis celles des équipements déjà renseignés sur la figure 8.

#### Solution

La station météo porte l’adresse `172.16.64.6/27`. Le préfixe commun occupe 27 bits, ce qui laisse cinq bits pour les hôtes. Le dernier octet du masque est `11100000` en binaire, soit 224. Le masque complet est `255.255.255.224`.

Il y a $2^5$ combinaisons, soit 32 adresses dans le bloc. La figure permet de les répartir ainsi.

| Usage | Adresse ou intervalle |
|---|---|
| Réseau | `172.16.64.0` |
| Hôtes | `172.16.64.1` à `172.16.64.30` |
| Diffusion | `172.16.64.31` |
| DNS, station météo, routeur | Terminaisons 2, 6 et 30 |

**On peut proposer `172.16.64.5/27` pour la caméra 2** si cette adresse est disponible. Le schéma étant partiel, l’adresse choisie doit aussi être distincte de celle de la caméra 1.

### Q5.3

> [!INDICATION]
> Compter les clients désignés dans le texte de la figure 8. Distinguer ensuite les équipements qui rendent un service ou relient des réseaux.

#### Solution

Les deux caméras et la station météo constituent les **trois clients** indiqués. Si l’on recense tous les équipements terminaux dessinés, le serveur DNS porte ce nombre à quatre. Le routeur a pour fonction de faire communiquer les réseaux.

- Le **LAN** est le réseau local Ethernet. Il permet aux équipements du parc d’échanger leurs données sur le site.
- Le **WAN** est le réseau étendu, relié ici à Internet. Il permet à un exploitant situé à l’extérieur du parc de consulter les données via le routeur.

## Partie spécifique — Systèmes d’information et numérique

Cette partie se traite sur une nouvelle copie. Les documents DRS1 à DRS6 accueillent les tracés, le câblage, les champs des trames et l’algorithme.

## Partie A — Le choix du capteur d’irradiance est-il judicieux ?

Le pyranomètre mesure l’irradiance reçue dans le plan des panneaux. On veut retrouver cette grandeur à partir de la tension lue par un voltmètre.

**Rappel de cours.** Une caractéristique affine s’écrit $y=ax+b$. Le coefficient $a$ est le quotient des variations de sortie et d’entrée. Le terme $b$ est la valeur de sortie quand l’entrée est nulle.

### QA.1

> [!INDICATION]
> Séparer les deux rubriques de sortie du DTS1. Rechercher ensuite la plage dont l’unité est celle d’une puissance reçue par unité de surface.

#### Solution

Le SR20-D2 propose deux façons de transmettre l’information.

- Sa sortie **analogique** fournit un courant de **4 à 20 mA** pour une irradiance comprise entre **0 et 1 600 W/m²**.
- Sa sortie **numérique** communique par Modbus RTU sur une liaison RS-485 à deux fils. Elle transmet l’irradiance et la température du corps de l’instrument.

La plage en volts qui figure aussi sur la fiche concerne l’alimentation du dispositif.

### QA.2

> [!INDICATION]
> Placer sur le DRS1 les valeurs de courant correspondant aux deux extrémités de la plage de mesure. Le premier point est-il à l’origine du repère ?

> [!INDICATION]
> Pour calculer la pente, diviser la variation du courant par la variation de l’irradiance.

#### Solution

À irradiance nulle, le courant analogique vaut déjà 4 mA. À l’autre extrémité, il vaut 20 mA pour 1 600 W/m². Avec $I_c$ en mA et $E$ en W/m², la pente numérique est

$$a=\frac{I_{\max}-I_{\min}}{E_{\max}-E_{\min}}$$

$$a=\frac{20-4}{1\,600-0}$$

$$a=0{,}010$$

On obtient donc la caractéristique affine

$$\boxed{I_c=4+0{,}010\,E}$$

Sur le **DRS1**, porter l’irradiance en abscisse et le courant en ordonnée. Tracer le segment entre les deux points extrêmes. Le point du milieu permet de contrôler le tracé.

| Irradiance $E$ (W/m²) | 0 | 800 | 1 600 |
|---|---:|---:|---:|
| Courant $I_c$ (mA) | 4 | 12 | 20 |

```text
     Ic (mA)
20   │                               ●
     │                           ╱
16   │                       ●
     │                   ╱
12   │               ●
     │           ╱
 8   │       ●
     │   ╱
 4   ●
     │
 0   └───────┬───────┬───────┬───────┬──→ E (W/m²)
     0      400     800    1 200   1 600
```

> [!PIEGE]
> Le repère du DRS1 comporte une graduation à 5 mA et s’étend jusqu’à 2 000 W/m². Les limites de mesure se lisent sur la fiche du capteur. On arrête le tracé à 1 600 W/m².

### QA.3

> [!INDICATION]
> Utiliser la relation précédente pour calculer le courant au point demandé. Sur le schéma du DTS1, repérer le composant aux bornes duquel est branché le voltmètre.

> [!INDICATION]
> Distinguer la tension pour l’irradiance donnée de la tension de pleine échelle. Dans les deux cas, convertir le courant en ampères.

#### Solution

À 825 W/m², le calcul du courant donne

$$I_c=(4+0{,}010\times825)\ \mathrm{mA}$$

$$I_c=12{,}25\ \mathrm{mA}$$

Le voltmètre est branché en parallèle sur la résistance de mesure. On utilise les 120 Ω imposés dans la question A.3 et la loi d’Ohm.

$$U_e=RI_c$$

$$U_e=120\times12{,}25\times10^{-3}\ \mathrm{V}$$

$$\boxed{U_e=1{,}47\ \mathrm{V}}$$

La tension aux bornes de cette résistance croît avec le courant. Son maximum est atteint à 20 mA.

$$U_{e,\max}=R I_{\max}$$

$$U_{e,\max}=120\times20\times10^{-3}\ \mathrm{V}$$

$$\boxed{U_{e,\max}=2{,}40\ \mathrm{V}}$$

> [!METHODE]
> À 800 W/m², le courant est au milieu de son échelle et la tension vaut 1,44 V. Pour 825 W/m², la tension doit être légèrement supérieure à cette valeur et rester sous 2,40 V.

### QA.4

> [!INDICATION]
> Se demander si une même tension pourrait représenter deux irradiances différentes. Vérifier également l’étendue des tensions à mesurer.

#### Solution

À 4 mA, la résistance de 120 Ω donne 0,48 V. Le maximum est de 2,40 V. En combinant la caractéristique du capteur et la loi d’Ohm, on obtient, avec la tension en volts et l’irradiance en W/m²,

$$U_e=0{,}48+0{,}0012\,E$$

Le coefficient de $E$ est positif. On peut donc calculer une valeur unique d’irradiance pour toute tension de la plage.

$$E=\frac{U_e-0{,}48}{0{,}0012}$$

**Le choix du pyranomètre est adapté** pour mesurer de 0 à 1 600 W/m² dans le plan du panneau, à condition que l’entrée de mesure couvre 0,48 à 2,40 V. Cette mesure permet ensuite d’estimer la puissance que le module devrait produire.

## Partie B — Comment transmettre l’information de température dans la zone photovoltaïque ?

On utilise cette fois la sortie numérique du pyranomètre n° 2 pour obtenir la température de son boîtier. Il faut suivre la liaison physique, les échanges du protocole et enfin le codage de la valeur transmise.

**Rappel de cours.** RS-485 définit la liaison électrique entre les appareils. Modbus RTU organise les échanges en trames. Sur une liaison série, les bits d’un caractère se succèdent dans le temps. Un chiffre hexadécimal représente quatre bits.

### QB.1

> [!INDICATION]
> Sur le DRS2, séparer les bornes d’alimentation des bornes de données. Relever sur le DTS2a comment un deuxième appareil vient se raccorder au bus.

#### Solution

Les deux appareils reçoivent chacun les 10 V de la source externe. Le pôle positif est commun aux deux bornes d’alimentation positives. Il en va de même pour le retour au 0 V. Les données empruntent la même paire équilibrée pour les deux appareils.

**DRS2 — Fils à relier sur une même ligne du tableau**

| Liaison | SR20-D2 n° 1 | SR20-D2 n° 2 |
|---|---|---|
| Alimentation externe +10 V | Alimentation + | Alimentation + |
| Retour 0 V | Alimentation − | Alimentation − |
| RS-485 B/B′ du maître | Donnée + | Donnée + |
| RS-485 A/A′ du maître | Donnée − | Donnée − |
| Blindage de la paire | Écran | Écran |

Les bornes « Donnée + » sont reliées à B/B′ et les bornes « Donnée − » à A/A′, selon le repérage du document. Le commun rejoint le 0 V de l’alimentation. La mise à la terre du commun s’effectue en un seul point, au maître. Les bornes d’écran se raccordent au blindage de la paire.

> [!PIEGE]
> La borne « Donnée − » appartient à la paire différentielle. La relier au retour d’alimentation supprimerait la distinction entre l’un des fils de données et le commun.

### QB.2

> [!INDICATION]
> D’après le DTS2b, distinguer le nombre de sens possibles et la possibilité d’émettre simultanément dans les deux sens.

#### Solution

Le maître émet une requête et le capteur répond. Les informations peuvent donc circuler dans les deux sens. Les émetteurs utilisent la même paire et prennent la parole successivement. **Le mode est semi-duplex, ou half-duplex.**

### QB.3

> [!INDICATION]
> Repérer le numéro du capteur interrogé, puis distinguer le nombre de registres demandés et la longueur en octets du contenu renvoyé.

#### Solution

Le capteur n° 1 porte l’adresse hexadécimale `39` et le n° 2 l’adresse `40`. Le maître vise le second. L’adresse du capteur figure en tête de la demande et de sa réponse.

La requête de fonction `03` porte sur le registre `00 06`. Le champ `00 01` demande un seul registre. Celui-ci contient 16 bits, donc deux octets de données, `08` puis `C2`.

| Case du DRS3 | Valeur hexadécimale |
|---|:---:|
| Adresse dans la requête | **`40`** |
| Adresse dans la réponse | **`40`** |
| Nombre d’octets de données renvoyés | **`02`** |

> [!METHODE]
> Dans la réponse, le champ « nombre d’octets » ne compte que les données du registre. L’adresse, le code fonction, le compteur lui-même et les deux octets de contrôle s’ajoutent à ces données pour former la trame complète.

### QB.4

> [!INDICATION]
> Convertir séparément les deux chiffres hexadécimaux en groupes de quatre bits. Repérer le bit de poids faible avant de construire le chronogramme.

> [!INDICATION]
> Compter les bits à 1 des seules données pour déterminer la parité. Ajouter ensuite le départ et l’arrêt.

#### Solution

Le chiffre hexadécimal `C` vaut 12, soit `1100` en binaire. Le chiffre `2` s’écrit `0010`. La représentation habituelle de `C2` est donc `1100 0010`, poids fort en premier.

La transmission commence par le bit de poids faible, à droite. Les huit bits de données arrivent dans l’ordre **`0 1 0 0 0 0 1 1`**. Il y a trois bits à 1. Pour obtenir un total pair de quatre, le bit de parité vaut 1.

**DRS4 — Lecture de gauche à droite, un intervalle de temps par case**

| Départ | b₀ | b₁ | b₂ | b₃ | b₄ | b₅ | b₆ | b₇ | Parité | Arrêt |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |

Le tracé utilise D pour le départ, P pour la parité et A pour l’arrêt.

```text
      D  b0  b1  b2  b3  b4  b5  b6  b7   P   A
1 ──┐       ┌───┐               ┌───────────────
    │       │   │               │
0   └───────┘   └───────────────┘                → temps
```

La ligne est à 1 au repos. Pour le tracé, elle descend à 0 pendant deux intervalles, monte à 1 pendant un intervalle, redescend pendant quatre intervalles et finit à 1 pendant quatre intervalles, arrêt compris.

### QB.5

> [!INDICATION]
> Compter les cases du DRS4 pour un caractère complet. Exprimer ensuite la durée d’un nombre de bits à partir du débit en bits par seconde.

> [!INDICATION]
> Compter tous les octets de la ligne de réponse du DRS3, en incluant les champs qui entourent la mesure.

#### Solution

Un caractère comprend un bit de départ, huit bits de données, un bit de parité et un bit d’arrêt.

$$N=1+8+1+1$$

$$\boxed{N=11\ \mathrm{bits}}$$

Le débit $D$ indique le nombre de bits transmis en une seconde. La durée d’un caractère est donc

$$T=\frac{N}{D}$$

$$T=\frac{11}{19\,200}\ \mathrm{s}$$

$$\boxed{T\approx572{,}9\ \mathrm{\mu s}}$$

La réponse comprend un octet d’adresse, un de fonction, un de comptage, deux de données et deux de contrôle CRC. Ces sept caractères occupent 77 intervalles de bit.

$$D_R=7T$$

$$D_R=\frac{77}{19\,200}\ \mathrm{s}$$

$$\boxed{D_R\approx4{,}01\ \mathrm{ms}}$$

On a calculé le temps de transmission de la réponse seule. La requête et les temps d’attente entre trames ne font pas partie de cette durée.

### QB.6

> [!INDICATION]
> Reconstituer un mot de 16 bits avec les deux octets. Par quelle puissance de deux faut-il multiplier l’octet de poids fort ?

#### Solution

Le mot est `08C2` en hexadécimal. L’octet de poids fort `08` vaut 8. La valeur décimale de l’octet de poids faible est

$$n_{\mathrm{faible}}=12\times16+2$$

$$n_{\mathrm{faible}}=194$$

Le poids fort est décalé de huit bits, ce qui correspond à un facteur de 256.

$$n=8\times256+194$$

$$n=2\,242$$

Chaque unité représente un centième de degré Celsius.

$$T_B=n\times0{,}01\ ^\circ\mathrm{C}$$

$$\boxed{T_B=22{,}42\ ^\circ\mathrm{C}}$$

> [!PIEGE]
> L’envoi du bit de poids faible en premier règle le chronogramme d’un octet. Pour interpréter la température, on conserve les poids respectifs des deux octets indiqués en B.6.

### QB.7

> [!INDICATION]
> Résumer qui interroge qui, sur quel support, à quel débit et avec quels contrôles. S’appuyer sur la durée calculée en B.5.

#### Solution

**Le maître échange avec les pyranomètres par Modbus RTU sur un bus RS-485 à deux fils, en semi-duplex à 19 200 bit/s.** Chaque appareil possède une adresse distincte. Seul l’appareil interrogé répond, ce qui permet de partager la même paire.

Le format série comporte huit bits de données, une parité paire et un bit d’arrêt, précédés du départ. La parité contrôle le caractère et le CRC contrôle la trame. Ces dispositifs servent à détecter des erreurs de transmission. En environ **4 ms** de réponse, le capteur n° 2 transmet les données permettant de lire la température de son boîtier.

## Partie C — Comment identifier un problème de production électrique sur un module photovoltaïque ?

La puissance d’un panneau change avec la météo, même quand il fonctionne correctement. Il faut construire une référence qui varie avec les conditions de mesure. Le DTS3 de cette partie concerne un **module de 395 Wc**, différent de celui de la partie commune.

**Rappel de cours.** En courant continu, la puissance électrique en watts est le produit de la tension en volts par l’intensité en ampères. Sur une courbe de puissance en fonction de la tension, le sommet donne la puissance maximale disponible pour les conditions indiquées.

### QC.1

> [!INDICATION]
> Dans le DTS3, choisir entre les courbes courant-tension et puissance-tension. Pour chaque irradiance, relever la plus grande valeur de la grandeur recherchée.

> [!INDICATION]
> Reporter chaque maximum sur le DRS5 en changeant d’axe horizontal. Examiner la position des points par rapport à une droite passant par l’origine.

#### Solution

Le graphique inférieur du DTS3 donne la puissance en fonction de la tension à cinq irradiances. On relève le sommet de chaque courbe et on reporte sa puissance en fonction de l’irradiance. Les points lus, indiqués dans le tableau, sont proches d’une droite passant par l’origine. La puissance maximale est **approximativement proportionnelle à l’irradiance** à température donnée.

On choisit comme point de référence la puissance nominale du module à 1 000 W/m².

$$k=\frac{P_{\text{réf}}}{E_{\text{réf}}}$$

$$k=\frac{395}{1\,000}\ \mathrm{m^2}$$

Avec $E$ en W/m² et $P_a$ en W, le modèle est

$$\boxed{P_a\approx0{,}395\,E}$$

**DRS5 — Maxima lus sur le DTS3 et valeurs du modèle**

| $E$ (W/m²) | 0 | 200 | 400 | 600 | 800 | 1 000 | 1 200 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Maximum lu (W) | — | ≈ 70 | ≈ 160 | ≈ 230 | ≈ 325 | ≈ 395 | — |
| $P_a$ du modèle (W) | 0 | 79 | 158 | 237 | 316 | 395 | 474 |

Tracer la droite depuis l’origine jusqu’au point de 395 W. Le DTS3 s’arrête à 1 000 W/m². On prolonge donc en pointillés jusqu’à 474 W pour 1 200 W/m², valeur extrapolée.

```text
     Pa (W)
474  │                                   ○
     │                                ·
395  │                             ●
     │                          ╱
316  │                       ●
     │                    ╱
237  │                 ●
     │              ╱
158  │           ●
     │        ╱
 79  │     ●
     │  ╱
  0  ●─────┬─────┬─────┬─────┬─────┬─────┬──→ E (W/m²)
     0    200   400   600   800  1 000 1 200
```

### QC.2

> [!INDICATION]
> Suivre le diagramme de séquence DTS4 depuis la mise en service. Quelle mesure doit arriver entre celle de l’irradiance et celle de la tension ?

> [!INDICATION]
> Distinguer la puissance que l’irradiance permet de prévoir de celle que les capteurs électriques permettent de calculer. Vérifier le sens du test qui commande l’affichage.

#### Solution

Tant que l’interrupteur `Int` n’est pas à 1, l’algorithme attend la mise en service. Il lit ensuite l’irradiance, l’intensité et la tension. Le coefficient $k$ de C.1 sert à estimer la puissance attendue. Les grandeurs électriques réellement mesurées donnent $P_p=U_p I_p$.

**DRS6 — Algorithme pour un cycle de comparaison**

```text
Début
    Répéter
        Lire Int
    Jusqu’à Int = 1
    Mesurer E
    Mesurer Ip
    Mesurer Up
    Pa ← E × k
    Pp ← Up × Ip
    Si Pp < 0,90 × Pa alors
        Afficher « Production trop faible »
    Fin si
Fin
```

Les trois cases à compléter sont donc **la mesure de `Ip`**, **le produit `Up × Ip`** et **le test `Pp < 0,90 × Pa`**. La branche vraie conduit au message. La branche fausse rejoint directement la fin.

> [!METHODE]
> Tester une valeur exactement au seuil. Si la puissance mesurée atteint 90 % de la puissance attendue, la condition stricte est fausse et le message ne s’affiche pas.

### QC.3

> [!INDICATION]
> Transformer le coefficient en variation relative par degré. L’appliquer à l’écart de température depuis la référence.

> [!INDICATION]
> Calculer d’abord la puissance maximale à la nouvelle température. Appliquer ensuite le pourcentage qui commande l’alarme.

#### Solution

À irradiance inchangée de 1 000 W/m², la température passe de 25 à 35 °C. Le coefficient de −0,36 % par degré donne une diminution relative de 3,6 % pour ces 10 °C supplémentaires.

$$\Delta P=\gamma\,P_{a25}\,\Delta T$$

$$\Delta P=\frac{-0{,}36}{100}\times395\times10\ \mathrm{W}$$

$$\Delta P=-14{,}22\ \mathrm{W}$$

La variation est négative. On a donc **perdu 14,22 W**. La nouvelle puissance de référence vaut

$$P_{a35}=P_{a25}+\Delta P$$

$$P_{a35}=(395-14{,}22)\ \mathrm{W}$$

$$\boxed{P_{a35}=380{,}78\ \mathrm{W}}$$

On recalcule enfin le seuil.

$$P_{\mathrm{seuil}}=0{,}90\,P_{a35}$$

$$P_{\mathrm{seuil}}=0{,}90\times380{,}78\ \mathrm{W}$$

$$\boxed{P_{\mathrm{seuil}}\approx342{,}7\ \mathrm{W}}$$

### QC.4

> [!INDICATION]
> Chercher une puissance mesurée qui se trouverait entre les seuils à 25 et à 35 °C. Le diagnostic serait-il le même aux deux températures ?

#### Solution

À 1 000 W/m², le seuil à 25 °C est de 90 % de 395 W, soit 355,5 W. À 35 °C, il descend à 342,7 W. **Une mesure de 350 W**, par exemple, déclencherait donc une alerte à 25 °C alors qu’elle serait acceptable à 35 °C.

Une baisse d’irradiance réduit également la puissance disponible. **La puissance mesurée seule ne permet pas de conclure à un défaut.** Il faut la comparer à une référence calculée avec l’irradiance et la température des cellules mesurées au même instant.

> [!PIEGE]
> La température décodée en B.6 est celle du boîtier du pyranomètre. Le coefficient de puissance du module s’applique à la température de ses cellules.

## Partie D — Comment surveiller le site 24 h sur 24 ?

Il faut vérifier séparément les portées des deux caméras et la capacité à conserver leurs images. L’étude de l’enregistrement se fait pour une caméra équipée de sa propre carte.

**Rappel de cours.** Une échelle graphique permet de convertir une longueur par proportionnalité. Un débit de données exprime une quantité par unité de temps. Dans cette partie, le sujet impose les unités décimales, soit un million d’octets par Mo et un milliard par Go.

### QD.1

> [!INDICATION]
> Mesurer la barre d’échelle et les deux rayons sur la même reproduction du plan. Se placer au centre de chaque zone pour mesurer jusqu’à son contour.

#### Solution

Une longueur $l_0$ sur le plan représente 500 m. Si la longueur mesurée pour le rayon de la caméra $i$ est $l_i$, on a

$$R_i=500\,\frac{l_i}{l_0}\ \mathrm{m}$$

Les lectures de référence sont 2,2 cm pour la barre d’échelle, 2,4 cm pour le rayon de la caméra 1 et 3,5 cm pour celui de la caméra 2.

$$R_1=500\times\frac{2{,}4}{2{,}2}\ \mathrm{m}$$

$$\boxed{R_1\approx545{,}5\ \mathrm{m}}$$

$$R_2=500\times\frac{3{,}5}{2{,}2}\ \mathrm{m}$$

$$\boxed{R_2\approx795{,}5\ \mathrm{m}}$$

Ce sont des estimations graphiques. Le second emplacement demande une portée d’environ 800 m.

> [!METHODE]
> Sur un écran ou une impression réduite, les longueurs mesurées changent. Leur quotient reste le même si le plan et la barre sont agrandis dans les mêmes proportions.

### QD.2

> [!INDICATION]
> Les deux références doivent être identiques. Quel rayon impose donc la contrainte ? Dans le DTS5, sélectionner la bonne colonne pour chaque cible.

#### Solution

Il faut satisfaire les deux critères à environ 796 m, le plus grand des deux rayons. Dans la fiche DTS5, la détection d’un humain et la reconnaissance d’un véhicule correspondent à deux colonnes différentes.

| Objectif | Détecter un humain | Reconnaître un véhicule | Conclusion |
|---|---:|---:|---|
| 25 mm | 735 m | 490 m | Deux portées insuffisantes |
| 35 mm | 1 029 m | 686 m | Reconnaissance insuffisante |
| 50 mm | 1 471 m | 980 m | Les deux portées conviennent |

La première focale du tableau qui convient aux deux emplacements est **50 mm**. En reportant cette focale dans les informations de commande, on obtient **deux caméras `DH-TPC-BF8621P/N-B50Z45`**.

### QD.3

> [!INDICATION]
> Calculer le nombre de pixels d’une image, puis utiliser le codage des trois composantes d’un pixel. Vérifier si le résultat est en bits ou en octets.

#### Solution

Le nombre de pixels d’une image est le produit de sa largeur par sa hauteur.

$$N_{\mathrm{pix}}=1\,280\times1\,024$$

$$N_{\mathrm{pix}}=1\,310\,720$$

Rouge, vert et bleu occupent chacun un octet par pixel. Avant compression, on obtient donc

$$S=3N_{\mathrm{pix}}\ \text{octets}$$

$$S=3\,932\,160\ \text{octets}$$

En divisant par un million, il vient

$$\boxed{S=3{,}93216\ \mathrm{Mo}}$$

### QD.4

> [!INDICATION]
> Partir de la taille d’une image et de la cadence exprimée en images par seconde. Vérifier que l’application du facteur de compression réduit le débit.

#### Solution

La cadence configurée est de 25 images par seconde. Une seconde de vidéo brute représente donc

$$D_{\mathrm{brut}}=S f$$

$$D_{\mathrm{brut}}=3{,}93216\times25\ \mathrm{Mo/s}$$

$$D_{\mathrm{brut}}=98{,}304\ \mathrm{Mo/s}$$

Avec le facteur de compression estimé à 110, on obtient pour une caméra

$$D_v=\frac{D_{\mathrm{brut}}}{110}$$

$$\boxed{D_v\approx0{,}8937\ \mathrm{Mo/s}}$$

> [!PIEGE]
> La mention 50 Hz ne donne pas la cadence d’enregistrement à utiliser ici. Le sujet précise explicitement 25 images par seconde.

### QD.5

> [!INDICATION]
> Exprimer la capacité et le débit en utilisant le même multiple de l’octet. Quelle unité de temps fournit alors leur quotient ?

#### Solution

Une carte de 256 Go contient 256 000 Mo avec les conventions du sujet. En divisant la capacité par le débit en Mo/s, on trouve une durée en secondes. On conserve la valeur non arrondie du débit.

$$t=\frac{C}{D_v}$$

$$t=\frac{256\,000\times110}{98{,}304}\ \mathrm{s}$$

$$t\approx286\,458\ \mathrm{s}$$

Une heure comptant 3 600 secondes, la durée d’enregistrement par caméra vaut

$$\boxed{t\approx79{,}57\ \mathrm{h}}$$

Chaque caméra écrit sur sa propre carte. Les deux flux sont donc stockés séparément.

### QD.6

> [!INDICATION]
> Vérifier à la fois la couverture des zones, la prise de vues de nuit et la quantité de données enregistrée sur une journée.

#### Solution

La focale de 50 mm satisfait les portées demandées pour les personnes et les véhicules. Le DTS5 indique que la caméra hybride associe une voie visible à une voie thermique, exploitable la nuit, et comporte une fonction de détection d’incendie avec alarme.

En une journée, une caméra enregistre, au débit estimé,

$$V_{\mathrm{jour}}=D_v\times24\times3\,600$$

$$V_{\mathrm{jour}}\approx77\,213\ \mathrm{Mo}$$

Cela représente environ 77,2 Go, pour 256 Go disponibles par caméra. **Une surveillance jour et nuit avec enregistrement pendant 24 h est donc possible.** Pour enregistrer sans interruption au-delà des 79,6 h de stockage, il faut prévoir le transfert ou l’écrasement des images les plus anciennes.

## Bilan

Pour vérifier une réponse, revenir à la grandeur qui commande la décision.

- **Implantation.** Fixer une production commune pour comparer les terres occupées. Fixer au contraire l’espace disponible pour comparer les rangées. C’est pourquoi la rangée la plus productive à elle seule ne donne pas ici la meilleure implantation.
- **Mécanique.** Identifier l’aire qui intervient dans chaque calcul, puis comparer l’immersion à l’épaisseur ou la somme des forces horizontales à l’effort du vent.
- **Acquisition et communication.** Vérifier les deux extrémités d’une caractéristique affine. Pour une trame, distinguer les octets de données, les champs du protocole et les bits d’encadrement de chaque caractère.
- **Diagnostic.** Une puissance de 350 W peut être acceptable ou déclencher une alerte selon la température. Recalculer la référence avant d’interpréter la mesure.
- **Stockage.** Passer des octets par image aux octets par seconde, puis diviser une capacité par le débit. Le calcul inverse, sur une journée, permet de contrôler le résultat.
