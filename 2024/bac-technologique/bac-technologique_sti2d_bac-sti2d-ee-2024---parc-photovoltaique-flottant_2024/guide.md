# Bac technologique STI2D — Bac STI2D EE 2024 - Parc photovoltaïque flottant 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8b9b33767155c33bb97bb51e7da4c6ff15a89e15#diff-dbd1ade0af5d3f2008645914e09f6013cbbbaa5a7214db34519f6697f32d6fce) |

## Présentation du sujet

L’épreuve du 12 septembre 2024 dure quatre heures. La partie commune compte pour 12 points, avec 2 h 30 indicatives, et la spécialité Énergies et environnement pour 8 points, avec 1 h 30 indicatives. Les deux parties sont indépendantes, se traitent sur des copies séparées et comportent des documents réponses à rendre. La calculatrice autorisée par l’énoncé facilite les conversions et les calculs de rapports.

- La **partie commune** compare les impacts du parc flottant et du parc au sol, puis étudie le compromis entre l’inclinaison et l’espacement des rangées. Elle fait aussi intervenir la poussée d’Archimède, la projection d’une force et l’adressage IPv4.
- La **partie spécifique** estime le gain du refroidissement, dimensionne les groupes de panneaux et les onduleurs, calcule les pertes en ligne et interprète un écart de production.

Les relevés directs, comme Q1.1 et Q4.1, et les applications immédiates, comme Q2.1 et QA.1, permettent d’avancer rapidement. Garder du temps pour Q2.6–Q2.8, qui associent un tableau et un schéma coté, et pour QC.3–QC.5, où il faut distinguer la longueur d’un conducteur de la longueur totale parcourue. En cas de blocage, lire une indication, reprendre le calcul, puis ouvrir la solution.

## Partie commune

Les parties 1 à 5 utilisent les données de la présentation commune, notamment les 34 000 panneaux du parc.

## Partie 1 — Le parc photovoltaïque flottant permet-il de réduire l’impact environnemental ?

Le calcul de CO₂ repose sur une production annuelle de référence et des facteurs d’émission par filière. La comparaison de l’occupation du sol se fait à service rendu égal, ici à production annuelle identique.

### Q1.1

> [!INDICATION]
> Dans le DT1, examiner la colonne qui donne l’impact en tonnes de CO₂ équivalent par MWh.

#### Solution

D’après le DT1, les trois filières de production d’électricité qui émettent du CO₂ dans le modèle du sujet sont **le charbon, le fioul et le gaz**.

### Q1.2

> [!INDICATION]
> Reprendre les étapes de la ligne du gaz dans le DR1 pour chacune des autres filières concernées.

> [!INDICATION]
> Convertir d’abord la part du mix en un coefficient décimal. Vérifier que le produit de l’énergie par le facteur d’émission donne une masse annuelle.

#### Solution

Pour une part de production $f_i$ et un facteur d’émission $e_i$, on calcule l’énergie $W_i$ puis la masse $M_i$ à partir de la production annuelle $P$ de 15 450 MWh.

$$W_i=f_iP$$

$$M_i=e_iW_i$$

| Filière du DR1 | Part du mix | Énergie (MWh/an) | Facteur (t CO₂ éq./MWh) | Masse (t CO₂ éq./an) |
|---|---:|---:|---:|---:|
| Gaz | 6,3 % | 973,35 | 0,429 | 417,57 |
| Charbon | 0,7 % | 108,15 | 0,986 | 106,64 |
| Fioul | 0,4 % | 61,80 | 0,777 | 48,02 |

On additionne les masses avant arrondi.

$$M_{\mathrm{tot}}=M_{\mathrm{gaz}}+M_{\mathrm{charbon}}+M_{\mathrm{fioul}}$$

$$\boxed{M_{\mathrm{tot}}\simeq 572{,}22\,\mathrm{t/an}}$$

Si la production du parc se substitue à la même énergie produite selon le mix du DT1, la centrale permet d’**éviter environ 572 tonnes de CO₂ équivalent par an** dans ce modèle.

Par exemple, le charbon correspond à 0,007 de la production annuelle de référence. Cela donne 108,15 MWh sur l’année. Le produit par 0,986 tonne de CO₂ équivalent par MWh donne sa contribution de 106,64 tonnes sur l’année.

> [!METHODE]
> Appliquer chaque pourcentage à la production de référence entière. La somme des contributions donne les émissions associées à cette même quantité d’énergie.

### Q1.3

> [!INDICATION]
> Repérer la surface occupée par les panneaux avec leurs flotteurs, puis la rapporter à la superficie totale du lac.

> [!INDICATION]
> Lire l’exigence « Occuper une surface limitée » du DT3 et expliquer la fonction de la surface qui reste découverte.

#### Solution

On rapporte la surface des deux îlots à celle du lac.

$$p_{\mathrm{recouvrement}}=\frac{S_{\text{îlots}}}{S_{\mathrm{lac}}}\times100\,\%$$

$$\boxed{\frac{12}{27{,}6}\times100\,\%\simeq43{,}5\,\%}$$

**L’exigence du DT3 est respectée**, car le taux de recouvrement est inférieur à 50 %. Environ 56,5 % du plan d’eau reste découvert. Le rayonnement solaire peut y atteindre la surface de l’eau et contribuer à la photosynthèse.

> [!PIEGE]
> La surface occupée dans cette vérification est l’emprise des deux îlots. Elle comprend leurs flotteurs, leurs panneaux et les espaces comptés dans leur emprise.

### Q1.4

> [!INDICATION]
> Calculer la production annuelle par hectare à Cintegabelle à partir du DT2. Utiliser ce résultat pour trouver la surface nécessaire à la production de Saint-Élix.

#### Solution

À production par hectare identique à celle du parc de Cintegabelle, la surface terrestre est proportionnelle à l’énergie annuelle produite.

$$S_{\mathrm{terrestre,eq}}=S_{\mathrm{Cintegabelle}}\frac{E_{\mathrm{flottant}}}{E_{\mathrm{Cintegabelle}}}$$

$$7{,}19\times\frac{15\,450}{6\,700}\,\mathrm{ha}\simeq16{,}58\,\mathrm{ha}$$

| Donnée du DR2 | Cintegabelle, au sol | Saint-Élix, flottant |
|---|---:|---:|
| Surface occupée par le parc | 7,19 ha | 12 ha sur l’eau |
| Production annuelle | 6 700 MWh | 15 450 MWh |
| Terres cultivables utilisées pour produire 15 450 MWh/an | 16,58 ha | 0 ha pour les îlots |

**Environ 16,6 ha de terres cultivables sont épargnés.**

> [!METHODE]
> Pour ramener une surface à une autre production de référence, multiplier la surface connue par le rapport des productions. Le nombre d’hectares obtenus reste celui du site terrestre comparé.

### Q1.5

> [!INDICATION]
> Associer un signe à chaque effet décrit dans le DR3. Réutiliser le résultat précédent pour le critère des terres cultivables.

> [!INDICATION]
> Repérer les critères qui départagent les deux installations et celui pour lequel les commentaires décrivent des effets comparables.

#### Solution

| Critère du DR3 | Parc flottant | Parc au sol | Justification |
|---|:---:|:---:|---|
| Influence de la température sur la production | + | − | L’eau aide à refroidir les panneaux flottants. L’échauffement des panneaux au sol diminue leur rendement. |
| Occupation des surfaces cultivables | + | − | À production équivalente, l’installation sur le lac préserve environ 16,6 ha de terres cultivables. |
| Faune et flore | 0 | 0 | Les nuisances sont jugées limitées dans les deux cas et donnent lieu à des mesures compensatoires. |
| Impact visuel | + | − | Les îlots sont bas et peu visibles. Les panneaux au sol sont plus visibles selon le DR3. |
| Maintenance | − | + | Les passerelles flottantes et le milieu humide compliquent l’accès. |

**Le parc flottant est le moins impactant selon cette grille.** Il est plus favorable pour les surfaces cultivables, l’impact visuel et l’effet de la température sur la production, avec une maintenance plus contraignante.

Le signe 0 pour la faune et la flore traduit ici une appréciation comparable des deux installations. Le commentaire demande de tenir compte des nuisances résiduelles et des mesures compensatoires.

### Q1.6

> [!INDICATION]
> S’appuyer sur le calcul d’émissions évitées et sur la comparaison d’emprise. Examiner aussi ce que change une installation sur le milieu aquatique.

#### Solution

La production photovoltaïque se substitue en partie à une production fossile. Avec le mix retenu, l’économie estimée à la Q1.2 dépasse les 12 tonnes de CO₂ par an visées dans le DT3. Sur le lac, les îlots préservent environ 16,6 ha de terres cultivables à production équivalente et restent visuellement discrets. Ils modifient toutefois l’éclairement de l’eau et demandent un ancrage et un entretien adaptés au milieu aquatique. **Le choix réduit les impacts étudiés sur le climat et l’usage des sols, sous les hypothèses de comparaison du sujet.**

> [!METHODE]
> Préciser à chaque fois la comparaison qui fonde l’argument. Le mix du DT1 sert à estimer le CO₂ évité. Le parc de Cintegabelle sert à chiffrer les terres cultivables préservées.

## Partie 2 — Comment optimiser la production d’énergie électrique dans l’espace disponible du plan d’eau ?

Une puissance crête décrit la capacité nominale des modules dans des conditions de référence, tandis qu’une énergie annuelle tient compte du fonctionnement sur la durée. La chaîne électrique et le tableau de simulation permettent ensuite de relier l’agencement des rangées à la production.

### Q2.1

> [!INDICATION]
> Choisir la bonne référence dans le DT5 et convertir la puissance crête totale de Wc en MWc.

#### Solution

Le DT5 donne une puissance crête nominale de 425 Wc pour un module SPR-Max3-425. On additionne les puissances nominales des 34 000 modules.

$$P_c=NP_{\mathrm{module}}$$

$$\boxed{34\,000\times425\,\mathrm{Wc}=14{,}45\,\mathrm{MWc}}$$

La puissance crête calculée à l’installation dépasse les 13 MWc annoncés.

> [!PIEGE]
> Reprendre le nombre de modules de la partie commune. Le résultat demandé est la somme des 425 Wc nominaux, à convertir avec un facteur d’un million entre Wc et MWc.

### Q2.2

> [!INDICATION]
> Repérer dans le DT4 la donnée qui s’applique directement à l’échéance de 25 ans.

> [!INDICATION]
> Appliquer le pourcentage garanti au résultat de Q2.1. Chercher dans le DT3 la puissance minimale exigée à la même échéance.

#### Solution

D’après le DT4, le constructeur garantit à 25 ans au moins 92 % de la puissance nominale.

$$P_{C25}=0{,}92P_c$$

$$\boxed{0{,}92\times14{,}45\,\mathrm{MWc}\simeq13{,}29\,\mathrm{MWc}}$$

**Le seuil de 13 MWc après 25 ans du DT3 est respecté.**

La marge sur l’exigence vaut environ 0,29 MWc. Elle s’apprécie sur la puissance minimale garantie par la fiche constructeur à l’échéance fixée.

### Q2.3

> [!INDICATION]
> Suivre le DT6 depuis le composant qui fournit l’énergie électrique le jour. Regarder ensuite de quel bloc part la dérivation d’alimentation des auxiliaires.

#### Solution

Sur le DR4, orienter les flèches de jour dans le sens suivant.

**Chaîne de panneaux → Onduleur → Transformateur → Poste de livraison → Réseau de distribution.**

Sur la branche des auxiliaires, conserver le sens **poste de livraison → auxiliaires**.

Sur la liaison entre le poste de livraison et le réseau, la flèche de jour pointe vers le réseau. La flèche de nuit donnée sur le DR4 pointe vers le poste de livraison, qui alimente alors les auxiliaires.

### Q2.4

> [!INDICATION]
> Repérer le bloc qui change la nature du courant et celui qui change le niveau de tension. Placer les identifiants aux interfaces correspondantes.

#### Solution

| Liaison du DR4 | Flux électrique |
|---|---|
| Chaîne de panneaux → onduleur | **DC BT** |
| Onduleur → transformateur | **AC BT**, côté 400 V du DR4 |
| Transformateur → poste de livraison → réseau | **AC HTA**, à 20 kV |
| Poste de livraison → auxiliaires | **AC BT**, déjà indiqué sur le DR4 |

**L’onduleur convertit le courant continu des panneaux en courant alternatif** utilisable pour l’injection après élévation de la tension par le transformateur.

> [!METHODE]
> Pour annoter une chaîne d’énergie électrique, préciser sur chaque liaison le type de courant puis le domaine de tension. Un transformateur élévateur fonctionne ici en alternatif des deux côtés.

### Q2.5

> [!INDICATION]
> Relever le type de cellules dans la fiche du panneau. Examiner le montage sur flotteurs et la puissance totale du système simulé.

#### Solution

Le paramétrage du DR5 concerne une rangée de 20 modules. Sa puissance crête se calcule à partir de la puissance unitaire en kWc.

$$P_{\text{rangée}}=N_{\text{rangée}}P_{\mathrm{module}}$$

$$20\times0{,}425\,\mathrm{kWc}=8{,}50\,\mathrm{kWc}$$

| Paramètre du DR5 | Choix ou valeur |
|---|---|
| Technologie | **Silicium monocristallin** |
| Position de montage | **À l’air libre** |
| Puissance crête | **8,50 kWc** |
| Inclinaison | **11°** |
| Azimut | **15° vers l’est du sud**, d’après l’énoncé et le DT8 |

Avec la convention PVGIS de l’est négatif à partir du sud, cet azimut se saisit **−15°**.

> [!PIEGE]
> Le paramètre de puissance dans PVGIS concerne la rangée entière. L’inclinaison est l’angle de la surface par rapport à l’horizontale et l’azimut indique la direction vers laquelle la rangée est tournée.

### Q2.6

> [!INDICATION]
> Dans la colonne de la production électrique moyenne mensuelle, chercher la ligne qui donne le total annuel.

#### Solution

La case « Total » de la colonne $E_m$ du DT8 donne la valeur à reporter en Q2.6 sur le DR6, à 11°.

$$\boxed{E_{\mathrm{an}}=10\,002{,}5\,\mathrm{kWh}}$$

Les douze valeurs mensuelles d’énergie affichées s’additionnent à 11 967,5 kWh. La question demande un relevé, donc on utilise la case « Total » imprimée pour compléter le DR6 et poursuivre le calcul des ratios.

### Q2.7

> [!INDICATION]
> Comparer l’énergie d’une rangée à la place qu’elle occupe dans le sens perpendiculaire aux rangées.

> [!INDICATION]
> Vérifier l’unité cotée sur la figure 4 avant de remplir la ligne en kWh par mètre.

#### Solution

Le DR6 indique « m » pour les valeurs 158, 205 et 251, alors que la figure 4 cote $D_p$ en centimètres. On retient les centimètres, cohérents avec la largeur de 1,046 m d’un panneau, puis on convertit les espacements en mètres avant la division.

$$R_A=\frac{E_{\mathrm{an}}}{D_p}$$

| Inclinaison | $D_p$ (m) | $E_{\mathrm{an}}$ (kWh) | $R_A$ (kWh/m) |
|---:|---:|---:|---:|
| 11° | 1,58 | 10 002,5 | **6 331** |
| 22° | 2,05 | 12 673 | **6 182** |
| 35° | 2,51 | 13 053 | **5 200** |

Pour la première configuration, la division s’écrit

$$\frac{10\,002{,}5\,\mathrm{kWh}}{1{,}58\,\mathrm{m}}\simeq6\,331\,\mathrm{kWh/m}$$

La même division s’applique aux deux autres colonnes.

Avec les distances prises littéralement en mètres comme l’indique le DR6, les ratios seraient de 63,31, 61,82 et 52,00 kWh/m respectivement. Le classement resterait le même.

### Q2.8

> [!INDICATION]
> Mettre côte à côte le classement obtenu par énergie d’une rangée et celui obtenu par énergie rapportée à la distance entre rangées. Lequel correspond à un espace limité ?

#### Solution

L’azimut et l’inclinaison déterminent le rayonnement reçu par les panneaux. L’espacement agit à la fois sur l’ombre portée d’une rangée sur l’autre et sur le nombre de rangées installables. À surface disponible et longueur de rangée fixées, **le couple 11° et 1,58 m donne le meilleur résultat parmi les trois configurations testées**. Son ratio est le plus élevé, même si l’énergie par rangée est la plus élevée à 35°.

> [!METHODE]
> À largeur de rangée fixée, diviser l’énergie par le pas revient à évaluer ce que chaque mètre de plan d’eau apporte à la production. Comparer ce ratio pour les configurations autorisées par l’implantation.

## Partie 3 — Comment maintenir des modules photovoltaïques en surface d’un plan d’eau en toute sécurité et en minimisant les impacts environnementaux ?

Les trois solutions soutiennent les panneaux par des chaînes d’appui différentes. Pour le flotteur, on calcule d’abord des aires en vue de dessus, puis on relie le volume d’eau déplacé à la force exercée par l’eau.

### Q3.1

> [!INDICATION]
> Sur le DT9, suivre le chemin par lequel les efforts des panneaux sont transmis jusqu’au fond de l’étang ou jusqu’aux rives.

#### Solution

- **Solution 2, centrale sur pilotis**. Sous le plancher, inscrire **Pilotis** dans le bloc intérieur puis **Fond de l’étang** dans le bloc extérieur.
- **Solution 3, centrale suspendue**. Sous les fixations, inscrire **Plancher**. Entre les câbles et les rives, inscrire **Piliers**.

Pour les pilotis, la charge descend du plancher vers le fond. Pour la centrale suspendue, le plancher est tenu par les câbles et ceux-ci prennent appui sur les piliers des rives.

### Q3.2

> [!INDICATION]
> Reconstituer la largeur du rectangle avec les deux cotes inférieures du DT10.

> [!INDICATION]
> Compter les ouvertures hachurées de chaque type, puis exprimer toutes les surfaces avec la même unité avant de soustraire.

#### Solution

Le rectangle du DT10 mesure 1,812 m de long. Sa largeur est la somme des deux cotes de 1,046 m et 0,758 m.

$$S=L_{\mathrm{rect}}(l_1+l_2)$$

$$\boxed{1{,}812(1{,}046+0{,}758)\,\mathrm{m^2}\simeq3{,}269\,\mathrm{m^2}}$$

On retranche les deux ouvertures de type $S_1$ et les quatre de type $S_2$ visibles sur le DT10.

$$S_m=S-2S_1-4S_2$$

$$\boxed{(3\,268\,848-2\times63\,248-4\times35\,140)\times10^{-6}\,\mathrm{m^2}\simeq3{,}002\,\mathrm{m^2}}$$

Pour les 34 000 panneaux, en gardant la valeur non arrondie par panneau, on obtient la surface de masque totale.

$$S_{mt}=NS_m$$

$$\boxed{S_{mt}\simeq102\,061\,\mathrm{m^2}}$$

Soit **environ 10,21 ha**.

> [!METHODE]
> Une cote en millimètres se convertit en mètres en divisant par mille. Pour une aire déjà calculée en millimètres carrés, il faut appliquer ce facteur à chacune des deux dimensions.
>
> $$1\,\mathrm{mm^2}=10^{-6}\,\mathrm{m^2}$$

### Q3.3

> [!INDICATION]
> Sélectionner, dans la liste de l’énoncé, les facteurs d’évaporation modifiés par l’ombre des panneaux et la présence des flotteurs.

#### Solution

**Les panneaux et les flotteurs mettent une partie de l’eau à l’ombre.** La surface directement exposée au Soleil diminue, ce qui réduit l’apport de chaleur à l’eau sur la zone masquée. La couverture peut aussi réduire localement l’action du vent sur l’eau. Ces effets limitent l’évaporation.

Le parc agit à la fois sur la surface d’échange exposée à l’air et sur l’énergie solaire reçue par l’eau. Un bilan quantitatif demanderait des mesures de température, de vent et d’humidité.

### Q3.4

> [!INDICATION]
> Décomposer le trou central en figures usuelles avant de retirer son aire à celle du rectangle extérieur.

#### Solution

La surface d’appui est celle du rectangle extérieur diminuée du trou oblong. Celui-ci comprend un rectangle de dimensions $a$ et $d$ et deux demi-disques de diamètre $d$.

$$S_a=L\,l-ad-\frac{\pi d^2}{4}$$

$$\boxed{\left(1{,}890\times0{,}980-0{,}631\times0{,}315-\frac{\pi(0{,}315)^2}{4}\right)\mathrm{m^2}\simeq1{,}58\,\mathrm{m^2}}$$

> [!PIEGE]
> La cote longitudinale $a$ s’arrête au début des arcs. Les deux demi-disques, mis ensemble, ont l’aire d’un disque de rayon $d/2$.

### Q3.5

> [!INDICATION]
> Pour l’ensemble en équilibre, écrire le poids et la poussée d’Archimède avec le volume immergé.

> [!INDICATION]
> Dans le modèle du sujet, le volume immergé est le produit de l’aire d’appui par la hauteur immergée. Utiliser l’aire donnée dans la question.

#### Solution

La poussée d’Archimède équilibre le poids de l’ensemble.

$$\rho gS_a h_i=mg$$

Avec l’aire imposée de $1{,}60\,\mathrm{m^2}$, on obtient après simplification par $g$ la hauteur immergée.

$$h_i=\frac{m}{\rho S_a}$$

$$\boxed{\frac{34{,}4}{1\,000\times1{,}60}\,\mathrm m=21{,}5\,\mathrm{mm}}$$

La simplification par $g$ traduit l’égalité entre la masse de l’ensemble et la masse d’eau déplacée. Avec les unités SI, la hauteur issue du calcul est en mètres. On la convertit pour compléter le résultat en millimètres.

### Q3.6

> [!INDICATION]
> Comparer l’immersion calculée à l’épaisseur totale du flotteur. Quel écart reste au-dessus de la ligne d’eau ?

#### Solution

**La structure flotte en surface.** Les 21,5 mm immergés sont inférieurs aux 150 mm d’épaisseur du flotteur. Il reste 128,5 mm de flotteur au-dessus de l’eau dans le modèle d’équilibre.

> [!METHODE]
> Dans un modèle à section constante, la différence entre la hauteur totale du flotteur et l’immersion donne la hauteur émergée.

## Partie 4 — Comment stabiliser la position de la centrale sur le lac ?

Le dimensionnement suit quatre étapes. Relever la vitesse du vent, lire l’effort correspondant, relever la résistance en tension d’un pieu et projeter cette résistance dans la direction de l’effort.

### Q4.1

> [!INDICATION]
> Dans le DT11, choisir la ligne qui donne un record et la colonne qui synthétise l’année.

#### Solution

Sur le DT11, à la ligne « La rafale maximale de vent » et dans la colonne « Année », le record de Palaminy est de **33,7 m/s**, soit environ 121 km/h. La fiche situe ce record en décembre 2011.

### Q4.2

> [!INDICATION]
> Utiliser la vitesse de Q4.1 comme abscisse. Lire l’ordonnée de la courbe à cette abscisse en respectant les unités des axes.

#### Solution

On place 33,7 m/s sur l’axe des vitesses du DT12, on rejoint la courbe de l’îlot Sud puis on lit l’ordonnée. On obtient l’effort horizontal pour le vent de direction nord-ouest.

$$\boxed{F_v\simeq210\,\mathrm{kN}}$$

Le point est entre 30 et 35 m/s. L’ordonnée se lit un peu au-dessus de la graduation 200 kN. La précision du tracé justifie un résultat arrondi.

### Q4.3

> [!INDICATION]
> Encadrer le couple d’essai par deux lignes du DT13. Laquelle fournit une capacité qui reste prudente ?

#### Solution

Les valeurs tabulées qui encadrent le couple mesuré de 6 700 N·m sont 6 404 et 7 294 N·m. On retient **6 404 N·m**, le palier immédiatement inférieur, pour éviter de surestimer la capacité d’arrachement du pieu.

> [!METHODE]
> Dans la zone du tableau considérée, la capacité en tension croît avec le couple d’installation. Choisir la ligne inférieure assure une estimation prudente à la précision du tableau.

### Q4.4

> [!INDICATION]
> Identifier si la chaîne de retenue tire ou pousse sur le pieu. Sélectionner ensuite dans le DT13 la valeur dans l’unité d’une force.

#### Solution

À la ligne 6 404 N·m du DT13, la colonne « Capacité en tension » donne la résistance à l’arrachement en service.

$$\boxed{T_{A,\mathrm{L5K}}=47{,}3\,\mathrm{kN}}$$

La chaîne de retenue tire sur le pieu. L’arrachement se vérifie donc dans la colonne de tension. On conserve les kN pour la comparaison avec l’effort du vent.

### Q4.5

> [!INDICATION]
> Dessiner un triangle rectangle avec la résistance axiale pour hypoténuse et l’angle du pieu avec l’horizontale.

> [!INDICATION]
> Comparer l’effort de vent à la capacité horizontale cumulée. Examiner les deux nombres entiers de pieux qui encadrent le quotient.

#### Solution

La capacité horizontale est la projection de la résistance à l’arrachement sur l’horizontale.

$$T_{H,\mathrm{L5K}}=T_{A,\mathrm{L5K}}\cos(12^\circ)$$

$$\boxed{47{,}3\cos(12^\circ)\,\mathrm{kN}\simeq46{,}3\,\mathrm{kN}}$$

On suppose que les pieux mobilisés dans la direction étudiée se partagent l’effort.

$$\frac{F_v}{T_{H,\mathrm{L5K}}}\simeq4{,}54$$

Quatre pieux reprendraient environ 185 kN et cinq environ 231 kN. **Il faut donc au minimum cinq pieux pour l’effort horizontal étudié sur l’îlot Sud.**

> [!METHODE]
> Dans un dimensionnement par capacité minimale, arrondir le nombre d’éléments porteurs à l’entier supérieur. Vérifier ensuite que la somme des capacités atteint bien l’effort demandé.

## Partie 5 — Comment structurer le réseau de communication ?

Le diagramme de séquence indique le sens des échanges d’information. Dans un réseau IPv4, la longueur du préfixe fixe la partie commune aux adresses des équipements du même sous-réseau.

### Q5.1

> [!INDICATION]
> Lire dans le DT7 le message dont la flèche se termine sur la ligne de vie du logiciel SCADA.

#### Solution

Le DT7 identifie un **flux d’informations numériques de production** transmis par la centrale au logiciel distant de supervision SCADA.

Ce sont les données récupérées en vue d’un affichage des informations de production pour l’exploitant.

### Q5.2

> [!INDICATION]
> Relever le préfixe du routeur côté LAN. Déterminer la plage d’hôtes associée et écarter les adresses affectées.

#### Solution

Le réseau local est 172.16.64.0/27. Dans ce sous-réseau, les adresses d’hôtes vont de 172.16.64.1 à 172.16.64.30. Les adresses finissant par .2, .6 et .30 sont déjà affectées sur le schéma. Une adresse possible pour la caméra 2 est **172.16.64.7/27**, si elle est disponible sur le LAN.

> [!METHODE]
> Un préfixe /27 laisse cinq bits d’hôte, soit 32 adresses dans le bloc. Le premier numéro correspond à l’adresse de réseau et le dernier à celle de diffusion. Les 30 autres sont utilisables pour des équipements.

### Q5.3

> [!INDICATION]
> Identifier les équipements présentés dans la figure 8 comme clients, puis suivre la liaison du routeur vers Internet pour caractériser le second réseau.

#### Solution

Le schéma partiel montre **trois clients du LAN**. Il s’agit des deux caméras et de la station météo. Le serveur DNS et le routeur sont également raccordés.

- **LAN**. Le réseau Ethernet local relie les équipements sur le site de la centrale.
- **WAN**. Le réseau étendu donne accès à Internet et aux équipements distants. Le routeur relie le LAN à ce réseau.

Le serveur fournit un service de résolution de noms et le routeur assure l’interconnexion. La figure ne recense qu’une partie des équipements de la centrale.

## Partie spécifique — Énergies et environnement

Les parties A à D prennent les effectifs de la mise en situation spécifique. Pour le branchement étudié à partir de la Q B.3, l’énoncé impose 30 592 modules.

## Partie A — Quelle quantité d’énergie peut produire la centrale photovoltaïque flottante ?

Le DRS1 exprime la production pour 1 kWc installé. On peut donc calculer les rapports à partir du tableau et passer à l’énergie du parc entier en multipliant par sa puissance crête en kWc.

### QA.1

> [!INDICATION]
> Relever l’effectif et la puissance crête unitaire dans la mise en situation spécifique, puis calculer la puissance de l’ensemble.

#### Solution

Les 30 590 modules ont une puissance crête unitaire de 425 Wc.

$$P_c=NP_{\mathrm{module}}$$

$$\boxed{30\,590\times425\,\mathrm{Wc}=13\,000{,}75\,\mathrm{kWc}}$$

La puissance installée vaut **environ 13,0 MWc**.

> [!METHODE]
> Conserver la puissance en kWc avec ses décimales pour les calculs d’énergie du DRS1. On peut arrondir le résultat en MWc pour l’interpréter.

### QA.2

> [!INDICATION]
> Utiliser la ligne « Total » de la colonne terrestre. Tenir compte du fait que ses valeurs sont ramenées à un kWc installé.

#### Solution

Le total de la colonne terrestre du DRS1 donne $e_{\mathrm{terr}}=1\,334{,}4\,\mathrm{kWh/kWc}$ pour un an. On le multiplie par la puissance installée exprimée en kWc.

$$E_{\mathrm{terr}}=P_c e_{\mathrm{terr}}$$

$$\boxed{13\,000{,}75\times1\,334{,}4\,\mathrm{kWh}\simeq17{,}35\,\mathrm{GWh}}$$

Les kWc de la puissance installée se simplifient avec le dénominateur en kWc de la production annuelle par unité de puissance. Le produit s’exprime donc directement en kWh.

### QA.3

> [!INDICATION]
> Dans le DTS2, choisir le coefficient de température qui concerne la puissance. Réfléchir au signe de la variation de température.

> [!INDICATION]
> Appliquer le facteur du DTS1 à la colonne flottante pour les seuls mois concernés. Arrondir comme les valeurs déjà fournies.

#### Solution

Le DTS1 donne la loi de correction de puissance. Le DTS2 donne le coefficient de puissance $c=-0{,}27$ en pourcentage par degré Celsius. D’avril à novembre, la variation de température est $\Delta\theta=-2{,}5\,^\circ\mathrm C$. Le facteur de correction vaut alors

$$k=1+\frac{c}{100}\Delta\theta$$

$$1+\frac{-0{,}27}{100}(-2{,}5)=1{,}00675$$

À ensoleillement inchangé, on applique ce facteur à l’énergie mensuelle de la colonne flottante pour l’intervalle concerné. Les autres mois conservent leur valeur.

| Case du DRS1 à compléter | Sans refroidissement (kWh/kWc) | Avec refroidissement (kWh/kWc) |
|---|---:|---:|
| Avril | 122,7 | **123,5** |
| Mai | 131,6 | **132,5** |
| Juin | 137,8 | **138,7** |

Pour avril, on applique le facteur au productible flottant de 122,7 kWh par kWc installé.

$$122{,}7\times1{,}00675\,\mathrm{kWh/kWc}\simeq123{,}5\,\mathrm{kWh/kWc}$$

> [!PIEGE]
> Le coefficient de température de la fiche s’exprime en pourcentage par degré. Les deux signes négatifs donnent une variation relative positive de la production.

### QA.4

> [!INDICATION]
> Additionner les énergies des douze mois de la dernière colonne. Examiner ensuite comment passer de la référence de 1 kWc à la puissance de la centrale.

#### Solution

On additionne les douze valeurs de la colonne avec refroidissement, arrondies au dixième comme dans le DRS1.

$$e_{\mathrm{ref}}=\sum_{\mathrm{mois}}e_{\mathrm{mois,ref}}$$

$$\boxed{e_{\mathrm{ref}}=1\,213{,}7\,\mathrm{kWh/kWc}}$$

La production annuelle correspondante pour la centrale entière s’obtient en multipliant par la puissance crête installée.

$$E_{\mathrm{ref}}=P_c e_{\mathrm{ref}}$$

$$\boxed{13\,000{,}75\times1\,213{,}7\,\mathrm{kWh}\simeq15{,}78\,\mathrm{GWh}}$$

Les quatre mois sans refroidissement totalisent 278,9 kWh par kWc installé. Les huit mois avec refroidissement totalisent 934,8 kWh par kWc installé. Leur somme donne la valeur à inscrire dans la dernière case du DRS1.

### QA.5

> [!INDICATION]
> Identifier la même référence pour les deux quotients. Simplifier le facteur de puissance installée avant d’exprimer les rapports en pourcentage.

#### Solution

La puissance crête étant la même dans les trois cas, les rapports se calculent directement avec les productions annuelles par kWc installé.

$$r=\frac{e_{\mathrm{flottant}}}{e_{\mathrm{terr}}}\times100\,\%$$

Pour le parc flottant sans refroidissement, on obtient

$$\boxed{\frac{1\,207{,}5}{1\,334{,}4}\times100\,\%\simeq90{,}49\,\%}$$

Avec le refroidissement, on obtient

$$\boxed{\frac{1\,213{,}7}{1\,334{,}4}\times100\,\%\simeq90{,}95\,\%}$$

> [!METHODE]
> Quand deux scénarios ont la même puissance installée, leurs énergies annuelles sont proportionnelles à leurs productions annuelles par kWc. Les rapports se calculent donc à partir des valeurs du DRS1.

### QA.6

> [!INDICATION]
> Isoler l’énergie gagnée grâce au refroidissement. Diviser ce supplément annuel par la consommation annuelle moyenne d’un foyer.

#### Solution

On compare les deux productions flottantes, à puissance identique.

$$\Delta E=P_c(e_{\mathrm{ref}}-e_{\mathrm{sans}})$$

$$13\,000{,}75(1\,213{,}7-1\,207{,}5)\,\mathrm{kWh}\simeq80\,605\,\mathrm{kWh}$$

$$N_{\mathrm{foyers}}=\frac{\Delta E}{E_{\mathrm{foyer}}}$$

$$\frac{80\,605}{4\,679}\simeq17{,}2$$

Le supplément d’énergie représente **la consommation annuelle moyenne de 17 foyers entiers**.

> [!METHODE]
> Pour passer d’une énergie à un nombre de foyers, harmoniser les unités au numérateur et au dénominateur. Le quotient exprime un équivalent de consommations annuelles.

### QA.7

> [!INDICATION]
> Comparer d’abord les deux cas flottants pour isoler l’effet de la température. Comparer ensuite le cas flottant refroidi au cas terrestre.

#### Solution

L’installation flottante valorise un plan d’eau et préserve des surfaces cultivables. Le refroidissement améliore la production de la centrale flottante d’environ 81 MWh par an dans le modèle. **Avec l’inclinaison de 11° étudiée, la centrale flottante refroidie produit environ 91 % de l’énergie de la centrale au sol inclinée à 38°**, à puissance installée égale. Le refroidissement compense donc seulement une partie de l’écart entre les deux configurations.

La comparaison des deux cas flottants garde l’inclinaison constante. Le rapport avec la centrale terrestre compare des configurations qui diffèrent aussi par leur angle. Il permet de juger la production dans les cas du DRS1.

## Partie B — Quel type d’onduleur et quelle association choisir pour raccorder la centrale au réseau de distribution ?

En série, les tensions s’additionnent et chaque composant est traversé par le même courant. Ces règles fixent le nombre de panneaux d’une chaîne. Le choix de l’onduleur se vérifie ensuite avec la tension des chaînes et les puissances d’entrée et de sortie admissibles.

### QB.1

> [!INDICATION]
> Mettre la puissance cible et celle d’un module dans la même unité. Choisir un nombre entier qui atteint au moins l’objectif.

#### Solution

Le nombre de modules doit permettre d’atteindre au moins la puissance crête voulue.

$$N_{\min}=\left\lceil\frac{P_{c,\mathrm{cible}}}{P_{\mathrm{module}}}\right\rceil$$

$$\boxed{\left\lceil\frac{13\,000\,000}{425}\right\rceil=30\,589\ \text{panneaux}}$$

> [!METHODE]
> Le quotient donne un effectif théorique. Pour une puissance minimale à atteindre, le contrôle consiste à multiplier le nombre choisi par la puissance unitaire.

### QB.2

> [!INDICATION]
> Dans la fiche du module, choisir la tension au point de puissance maximale. Appliquer la loi des tensions pour les modules d’une chaîne.

#### Solution

La tension d’un module au point de puissance maximale est de 70,0 V selon le DTS2. Dans une ligne, les modules sont en série et leurs tensions s’additionnent.

$$n_{\text{série}}=\frac{U_{\mathrm{ligne}}}{U_{\mathrm{mpp,module}}}$$

$$\boxed{\frac{560}{70{,}0}=8\ \text{panneaux}}$$

> [!PIEGE]
> La référence ici est la tension d’une chaîne en production. Dans le DTS2, elle se déduit de la tension $V_{\mathrm{mpp}}$ du module.

### QB.3

> [!INDICATION]
> Utiliser le nouvel effectif fixé par l’énoncé. Former des lignes ayant chacune le nombre de modules trouvé en QB.2.

#### Solution

On utilise l’effectif de 30 592 panneaux imposé pour la suite du dimensionnement.

$$N_{\mathrm{lignes}}=\frac{N_{\mathrm{panneaux}}}{n_{\text{série}}}$$

$$\boxed{\frac{30\,592}{8}=3\,824\ \text{lignes}}$$

Un nombre de panneaux multiple de huit permet d’équiper toutes les chaînes de manière identique, avec la même tension nominale au point de puissance maximale.

### QB.4

> [!INDICATION]
> Relever le nombre de postes en page 27. Répartir la puissance totale en supposant des postes chargés aussi également que possible.

#### Solution

La mise en situation indique **sept postes de transformation**. Pour une répartition équilibrée, la puissance crête théorique par poste vaut

$$P_{c,\mathrm{poste}}=\frac{N_{\mathrm{panneaux}}P_{\mathrm{module}}}{N_{\mathrm{postes}}}$$

$$\boxed{\frac{30\,592\times425}{7}\,\mathrm{Wc}\simeq1{,}86\,\mathrm{MWc}}$$

En lignes entières, on répartit les 3 824 lignes en **cinq postes de 546 lignes et deux postes de 547 lignes**.

Une ligne de huit modules totalise 3,40 kWc. Les postes de 546 lignes atteignent 1 856,4 kWc et ceux de 547 lignes atteignent 1 859,8 kWc. Ces deux valeurs encadrent la moyenne calculée.

### QB.5

> [!INDICATION]
> Identifier la plus petite configuration du DTS3 dont la puissance crête admissible couvre la puissance demandée à un poste.

#### Solution

Dans le DTS3, le conteneur de 1 760 kWc est en dessous des quelque 1 857 kWc par poste. La configuration adaptée est le **SUNSYS Shelter SHELT 021 A FR de 2 200 kWc, équipé de 20 onduleurs**.

### QB.6

> [!INDICATION]
> Déterminer la puissance des panneaux à prendre en charge par onduleur. Lire les deux limites d’entrée du DTS4.

> [!INDICATION]
> Vérifier ensuite la tension de fonctionnement au point de puissance maximale et repérer les caractéristiques alternatives de sortie.

#### Solution

On répartit la puissance crête des panneaux d’un poste sur ses 20 onduleurs.

$$P_{c,\mathrm{par\ onduleur}}=\frac{P_{c,\mathrm{poste}}}{20}$$

La charge moyenne est d’environ 92,9 kWc par onduleur. Le DTS4 donne une puissance PV maximale d’entrée de 120 kW pour le **SUNSYS P100TL**, contre 80 kW pour le P66TL. Les **560 V** d’une ligne sont au-dessus du seuil de démarrage de 520 V et dans la plage de suivi du point de puissance maximale (MPPT) de **450 à 850 V**. Le P100TL délivre en sortie un courant alternatif triphasé à 50 Hz, avec une puissance nominale de 100 kW et une puissance maximale de 110 kW. Vingt appareils offrent ainsi une puissance AC maximale cumulée de 2,20 MW.

Une répartition équilibrée des 546 ou 547 lignes d’un poste entre ses 20 onduleurs donne 27 ou 28 lignes par appareil. L’onduleur le plus chargé reçoit donc une puissance crête de $28\times8\times425\,\mathrm{Wc}=95{,}2\,\mathrm{kWc}$, inférieure aux 120 kW admissibles en entrée du P100TL.

> [!METHODE]
> Pour vérifier le fonctionnement au point de puissance maximale, utiliser la fenêtre MPPT. La plage générale de fonctionnement et la tension de démarrage sont deux caractéristiques distinctes à lire sur la même fiche.

## Partie C — Quelle est l’influence des câbles sur le bon fonctionnement des onduleurs ?

Les courants des chaînes en parallèle s’additionnent dans la boîte de jonction. Le courant admissible fixe d’abord une section minimale, puis la loi d’Ohm et l’effet Joule permettent d’étudier cette section.

### QC.1

> [!INDICATION]
> Identifier le courant d’une chaîne de huit panneaux. Repérer ensuite le type d’association des seize chaînes au niveau de la boîte de jonction.

#### Solution

Le DTS2 donne un courant au point de puissance maximale de 6,07 A par module, donc aussi de 6,07 A par ligne puisque ses modules sont en série. Les 16 lignes rejoignent la boîte de jonction en parallèle.

$$I=16I_{\mathrm{mpp,ligne}}$$

$$\boxed{16\times6{,}07\,\mathrm A=97{,}12\,\mathrm A}$$

> [!METHODE]
> Dans une chaîne série, chaque panneau est parcouru par le courant de la chaîne. Dans le câble commun aux chaînes en parallèle, additionner leurs courants.

### QC.2

> [!INDICATION]
> Dans le DTS5, choisir la colonne de l’intensité admissible pour les conditions de pose indiquées. Retenir la plus petite section qui accepte le courant calculé.

#### Solution

Dans la colonne « À l’air libre » du DTS5 à 70 °C ambiants, le câble de 10 mm² admet 89 A et celui de 16 mm² admet 120 A. Pour 97,12 A, **la première section admissible est de 16 mm²**.

Le tableau des intensités admissibles est établi pour une température ambiante de 70 °C. Le facteur donné à cette température vaut 1,00.

### QC.3

> [!INDICATION]
> Repérer la résistance linéique de la section prescrite à la température du conducteur indiquée.

> [!INDICATION]
> Passer de la résistance par kilomètre à la résistance sur 50 m, puis appliquer la loi d’Ohm.

#### Solution

À 90 °C, un conducteur de 16 mm² a une résistance linéique de 1,587 Ω/km selon le DTS5. Pour un câble de longueur $L=0{,}050\,\mathrm{km}$, on obtient

$$R_{\text{câble}}=r_{90}L$$

$$1{,}587\times0{,}050\,\Omega=0{,}07935\,\Omega$$

La chute de tension d’un seul câble suit la loi d’Ohm.

$$\Delta U_{\text{câble}}=R_{\text{câble}}I$$

$$\boxed{\Delta U_{\text{câble}}\simeq7{,}71\,\mathrm V}$$

> [!PIEGE]
> Les 70 °C de QC.2 qualifient l’air ambiant pour l’intensité admissible. Les 90 °C de QC.3 sélectionnent la colonne de résistance linéique du conducteur.

### QC.4

> [!INDICATION]
> Suivre le trajet du courant entre la boîte et l’onduleur par ses deux conducteurs.

> [!INDICATION]
> Pour exprimer le résultat en pourcentage, prendre pour référence la tension continue fournie par les chaînes.

#### Solution

Le courant traverse les deux câbles de 50 m. Leurs chutes s’additionnent.

$$\Delta U_{\mathrm{ligne}}=2\Delta U_{\text{câble}}$$

$$\boxed{\Delta U_{\mathrm{ligne}}\simeq15{,}41\,\mathrm V}$$

On rapporte cette chute à la tension des lignes côté boîte de jonction.

$$p_{\mathrm{chute}}=\frac{\Delta U_{\mathrm{ligne}}}{U_{\mathrm{ligne}}}\times100\,\%$$

$$\boxed{\frac{15{,}41}{560}\times100\,\%\simeq2{,}75\,\%}$$

Le même courant traverse le conducteur aller et le conducteur retour. Chacun présente la chute calculée en QC.3. Les deux résistances sont donc en série du point de vue du circuit.

### QC.5

> [!INDICATION]
> Relever les pertes en W/m sur la courbe de la section étudiée. Transformer cette valeur linéique en puissance dissipée sur la liaison complète.

#### Solution

Sur l’abaque du DTS5, à environ 97 A pour la section de 16 mm², on lit environ 15 W/m par conducteur. La longueur totale des deux conducteurs est de 100 m.

$$P_J=p_{\text{linéique}}L_{\mathrm{tot}}$$

$$\boxed{15\times100\,\mathrm W=1{,}5\,\mathrm{kW}}$$

Le calcul par effet Joule à partir de la résistance linéique donne la même estimation.

$$P_J=2R_{\text{câble}}I^2$$

Pour vérifier la lecture de l’abaque par le calcul, on utilise la résistance des deux conducteurs et le courant commun.

$$2\times0{,}07935\times(97{,}12)^2\,\mathrm W\simeq1\,497\,\mathrm W$$

> [!METHODE]
> La chute de tension à courant donné est proportionnelle à la résistance de la liaison. La puissance thermique perdue est le produit de cette chute de tension par le courant.

### QC.6

> [!INDICATION]
> Comparer la chute relative au seuil demandé. Vérifier où se situe la tension qui reste à l’entrée de l’onduleur au point étudié.

#### Solution

**La chute de 2,75 % respecte le maximum de 5 %.** La tension reçue à puissance maximale est diminuée de la chute de tension de la ligne.

$$U_{\mathrm{ond}}=U_{\mathrm{ligne}}-\Delta U_{\mathrm{ligne}}$$

L’onduleur reçoit environ 545 V, une valeur dans sa plage MPPT. La puissance dissipée par effet Joule dans la liaison réduit la puissance disponible à l’entrée de l’onduleur et donc la production injectable au réseau.

À courant fixé, la fraction de puissance dissipée est la même que la fraction de tension perdue. En exploitation, le courant varie, et la dissipation de la liaison varie comme son carré.

Cette vérification de tension ne suffit pas à valider le raccordement direct. D’après le DTS4, les 97,12 A des 16 lignes dépassent les 80 A admis par un seul suiveur MPPT. De plus, les bornes côté continu acceptent des câbles de 25 à 120 mm². Le câble de 16 mm² retenu sur le critère thermique ne peut donc pas y être raccordé directement.

## Partie D — Comment identifier un défaut de production ?

La production observée varie avec les conditions météorologiques et avec l’état de l’installation. La comparaison avec la prévision permet de repérer le moment et la durée d’une baisse pour orienter le diagnostic.

### QD.1

> [!INDICATION]
> Comparer la courbe mesurée à la prévision aux mêmes heures dans le DTS6. Relier le signe de l’écart au phénomène décrit dans l’article.

#### Solution

**Le 16 mars, la production mesurée passe sous la prévision pendant une partie importante de la journée.** Le passage des poussières sahariennes a pu atténuer le rayonnement reçu par les panneaux. Des dépôts sur leur surface ont aussi pu réduire la lumière atteignant les cellules.

> [!METHODE]
> La mise à l’échelle du tracé permet d’interpréter qualitativement les écarts de profil. S’appuyer sur l’évolution au cours de la journée pour discuter une cause possible.

### QD.2

> [!INDICATION]
> Situer le 18 mars par rapport à la période de poussières annoncée dans le texte, puis relier le rapprochement des courbes à l’éclairement des panneaux.

#### Solution

**Le 18 mars, les courbes mesurée et prévisionnelle sont proches.** La fin de l’épisode de poussières a pu rendre l’atmosphère plus transparente. Un lessivage des éventuels dépôts par la pluie ou un nettoyage des panneaux expliquerait aussi le retour de la production vers la prévision.

Le document situe l’épisode le mercredi et le jeudi. Le rapprochement observé le vendredi 18 est compatible avec une amélioration de la transmission de la lumière après son passage.

### QD.3

> [!INDICATION]
> Expliquer ce que l’exploitant peut faire lorsqu’un écart apparaît. Distinguer le suivi d’un événement météorologique et la recherche d’une anomalie persistante.

#### Solution

**Le suivi de l’écart entre production prévue et mesurée permet de repérer rapidement une baisse anormale.** En confrontant l’écart aux données météorologiques et à l’état des équipements, l’exploitant peut chercher la cause et intervenir si nécessaire pour limiter les pertes de production.

Un écart bref associé à une baisse d’irradiance peut s’expliquer par la météo. Un écart durable sous un ciel favorable oriente la recherche vers l’encrassement des modules, un défaut de chaîne ou un arrêt d’onduleur.

## Bilan

La comparaison énergétique commence par le choix d’une grandeur de référence. Il peut s’agir d’un MWh produit, d’un hectare cultivable, d’un mètre d’espacement ou d’un kWc installé. Pour chaque rapport, vérifier l’unité du résultat et préciser ce qu’on conserve identique entre les deux configurations.

- **Flottaison et ancrage.** Relier la poussée d’Archimède au volume immergé. Pour un ancrage incliné, projeter la force dans la direction demandée et vérifier la capacité totale après l’arrondi du nombre de pieux.
- **Raccordement.** Additionner les tensions en série et les courants en parallèle. Vérifier que la tension de la chaîne se situe dans la plage MPPT et que la puissance reçue par chaque onduleur respecte sa limite d’entrée.
- **Pertes et suivi de production.** Compter les deux conducteurs d’une liaison en continu, relier la chute de tension à la résistance et au courant, puis exprimer les pertes Joule. Face à un écart de production, comparer les profils mesuré et prévu et rechercher une cause compatible avec la météo et l’état de la centrale.

Les méthodes de Q1.4, Q3.5 et QC.3–QC.5 se réutilisent pour comparer deux aménagements, dimensionner une flottaison et vérifier une liaison électrique.
