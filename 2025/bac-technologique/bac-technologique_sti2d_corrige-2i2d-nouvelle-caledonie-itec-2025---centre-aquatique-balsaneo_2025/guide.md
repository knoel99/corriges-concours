# Bac technologique STI2D — Corrigé — 2I2D Nouvelle-Calédonie ITEC 2025 - Centre Aquatique Balsan’éo 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f8b65bebbc9aacb03c38c6bb03d63c3c291c9642#diff-80f851e02e15f56a605bb741d389911f84440d11651cd19a3320431d54e91205) |

## Présentation du sujet

À Balsan’éo, dans l’Indre, il faut chauffer une halle vitrée, évacuer une pluie exceptionnelle et rendre le bassin de compétition accessible. L’étude s’appuie sur les documents techniques et leurs critères chiffrés.

L’épreuve dure **4 h**. Les deux parties sont indépendantes et se rédigent sur des copies séparées. Les calculatrices en mode examen et les calculatrices sans mémoire de type collège sont autorisées. Les documents réponses sont à rendre.

| Travail | Durée indicative | Notions à mobiliser |
|---|---:|---|
| Partie commune, 17 questions, 12 points | 2 h 30 | Cibles HQE, bilans thermiques, stockage de l’eau, débits d’air, consommation par baigneur |
| Partie spécifique ITEC, 10 questions, 8 points | 1 h 30 | Choix d’un équipement, liaisons, pression, équilibre sous trois forces, résistance des matériaux |

Le principal défi est de passer d’une grandeur à une autre, par exemple d’une longueur sur un dessin à un effort dans une tige. Les questions 1.2, 3.1, 4.1, A.4 et C.1 restent accessibles si un calcul précédent manque. Réserver quelques minutes pour vérifier les unités et les documents réponses.

Le DT2 du bâtiment et le DTS1 du siège utilisent chacun leur propre numérotation des exigences. Les écarts de données entre le corrigé et l’énoncé sont expliqués en Q2.5, Q2.6 et QA.1.

## Partie commune (12 points, 2 h 30)

## Partie 1 — Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

**Rappel de cours.** Les cibles HQE précisent les domaines à traiter. Les indicateurs mesurent les résultats. Le DT1 présente le profil atteint par Balsan’éo et le DT2 fixe le minimum demandé.

### Q1.1
> [!INDICATION]
> Relever dans le DT1 ce qui concerne le milieu naturel, les utilisateurs et le coût de l’ouvrage sur toute sa durée de vie.

> [!INDICATION]
> Prendre une décision de conception du centre et en préciser les effets pour chacun des acteurs concernés.

#### Solution

La démarche HQE s’applique à tout le cycle de vie du bâtiment, de la construction à la fin de vie en passant par l’exploitation.

- **Pilier environnemental.** La rétention des eaux pluviales limite les rejets immédiats. Les apports solaires réduisent les besoins de chauffage.
- **Pilier sociétal.** Le traitement de l’air et de l’eau contribue à la santé des usagers. La maîtrise de la température, de l’humidité et du bruit améliore leur confort.
- **Pilier économique.** Les quatorze cibles orientent les choix d’investissement. L’isolation limite la facture de chauffage et la maintenance préserve la performance dans le temps.

> [!METHODE]
> Un même choix peut servir deux piliers. Pour les apports solaires, préciser la ressource économisée dans l’argument environnemental et la dépense évitée dans l’argument économique.

### Q1.2
> [!INDICATION]
> Dans le graphique du DT1, suivre chaque barre jusqu’à son extrémité droite. Classer chaque cible une seule fois.

> [!INDICATION]
> Pour calculer une proportion, choisir comme dénominateur l’effectif de toutes les cibles du profil. Relire ensuite le seuil de l’exigence 1.1.

#### Solution

Pour éviter de compter deux fois les barres les plus longues, on relève le niveau atteint à leur extrémité.

| Niveau atteint | Cibles | Nombre |
|---|---|---:|
| Performant | 7. Maintenance et pérennité des performances environnementales, 9. Confort acoustique, 12. Qualité sanitaire des espaces, 13. Qualité sanitaire de l’air | 4 |
| Très performant | 4. Gestion de l’énergie, 5. Gestion de l’eau, 8. Confort hygrothermique, 14. Qualité sanitaire de l’eau | 4 |

Le minimum de 50 % correspond à 7 cibles sur 14. Les deux groupes en comptent 8 au total.

$$f=\frac{n_{\mathrm{P}}+n_{\mathrm{TP}}}{n_{\mathrm{total}}}$$

$$f=\frac{8}{14}$$

$$\boxed{f\simeq 57{,}1\,\%}$$

**L’exigence 1.1 est vérifiée**, avec une cible de plus que le minimum demandé.

## Partie 2 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

**Rappel de cours.** La résistance thermique surfacique $R_t$ mesure l’opposition au transfert de chaleur. Plus elle est élevée, plus le coefficient de transmission $U$ est faible. Pour suivre les unités, on peut lire le bilan de gauche à droite.

| Grandeur | Opération | Unité du résultat |
|---|---|---|
| Transmission surfacique $U$ | Inverser $R_t$ | W/(m²·K) |
| Déperdition $D$ d’une paroi par kelvin | Multiplier $U$ par la surface | W/K |
| Puissance perdue $P$ | Multiplier la déperdition par l’écart de température | W |

### Q2.1
> [!INDICATION]
> Identifier la colonne incomplète de chaque ligne du DR1. Une case de la colonne $U$ peut être remplie sans connaître la surface.

> [!INDICATION]
> Pour le vitrage du repère 10, utiliser le coefficient affiché. Pour la toiture B, partir de la résistance thermique pour éviter l’arrondi intermédiaire sur $U$.

#### Solution

On utilise $U=1/R_t$ et $D=US$. Pour les lignes 11 et A, on inverse la résistance.

$$U_{11}=\frac{1}{0{,}71}\ \mathrm{W/(m^2\cdot K)}$$

$$U_{11}\simeq 1{,}41\ \mathrm{W/(m^2\cdot K)}$$

$$U_A=\frac{1}{6{,}25}\ \mathrm{W/(m^2\cdot K)}$$

$$U_A=0{,}16\ \mathrm{W/(m^2\cdot K)}$$

Pour les lignes 10 et B, on retrouve les valeurs du DR1 en utilisant le coefficient du vitrage et la résistance de la toiture.

$$D_{10}=1{,}52\times609\ \mathrm{W/K}$$

$$D_B=\frac{1\,829}{7{,}14}\ \mathrm{W/K}$$

**DR1, tableau 1 complété**

| Repère | Paroi | $S$ (m²) | $R_t$ (m²·K/W) | $U$ (W/(m²·K)) | $D$ (W/K) |
|---|---|---:|---:|---:|---:|
| 1 | Façades RDC et R+1 | 1 620 | 7,69 | 0,13 | 210,6 |
| 2 | Façades cintrées | 420 | 4,34 | 0,23 | 96,6 |
| 10 | Vitrage du hall des bassins | 609 | 0,66 | 1,52 | **925,7** |
| 11 | Vitrage du hall balnéo | 152 | 0,71 | **1,41** | 214,3 |
| 12 | Mur rideau du hall d’accueil | 178 | 0,59 | 1,69 | 300,8 |
| 14 | Menuiseries horizontales | 193 | 0,62 | 1,61 | 310,7 |
| A | Toiture des bassins et de la balnéo | 3 105 | 6,25 | **0,16** | 496,8 |
| B | Autres toitures | 1 829 | 7,14 | 0,14 | **256,2** |
| C | Plancher sur RDC | 4 375 | 3,57 | 0,28 | 1 225,0 |
| D | Plancher sur extérieur | 412 | 7,14 | 0,14 | 57,7 |

La somme des dix déperditions affichées au dixième vaut

$$\boxed{D_{\mathrm{totpar}}=4\,094{,}4\ \mathrm{W/K}}$$

> [!METHODE]
> La valeur imprimée de $U_B$ est arrondie. Son produit par 1 829 donne 256,06 W/K. Le calcul à partir de la résistance donne environ 256,16 W/K. Ce dixième explique l’écart entre les deux sous-totaux des toitures signalés en Q2.2.

### Q2.2
> [!INDICATION]
> Regrouper les repères par famille avant de chercher les deux premiers postes. Le classement des lignes individuelles peut être différent.

> [!INDICATION]
> Pour justifier le classement, examiner séparément les deux facteurs du produit $US$.

#### Solution

Le tableau 2 du DR1 donne les deux premières familles. Pour les deux autres, on additionne les déperditions par repère du tableau 1.

$$D_{\mathrm{toitures}}=(496{,}8+256{,}2)\ \mathrm{W/K}$$

$$D_{\mathrm{toitures}}=753{,}0\ \mathrm{W/K}$$

$$D_{\mathrm{planchers}}=(1\,225+57{,}7)\ \mathrm{W/K}$$

$$D_{\mathrm{planchers}}=1\,282{,}7\ \mathrm{W/K}$$

Chaque pourcentage est rapporté au total des parois, ventilation exclue.

$$f_{\mathrm{famille}}=\frac{D_{\mathrm{famille}}}{D_{\mathrm{totpar}}}$$

| Famille | Repères | Déperdition (W/K) | Part (%) |
|---|---|---:|---:|
| Façades | 1 et 2 | 307,2 | 7,50 |
| Menuiseries | 10, 11, 12 et 14 | 1 751,55 | 42,78 |
| Toitures | A et B | 753,0 | 18,39 |
| Planchers | C et D | 1 282,7 | 31,33 |

On retrouve les 752,9 W/K du corrigé fourni en calculant la déperdition de la toiture B avec le coefficient $U_B$ arrondi à 0,14 W/(m²·K). Les deux calculs donnent 18,39 % pour la part des toitures.

**Les menuiseries arrivent en tête.** Leurs 1 132 m² ont des coefficients élevés, de 1,41 à 1,69 W/(m²·K), contre 0,13 et 0,23 pour les façades opaques. **Les planchers viennent ensuite** en raison de leur surface. Le plancher C couvre à lui seul 4 375 m² et perd 1 225 W par kelvin.

> [!METHODE]
> Les pourcentages des quatre familles doivent reconstituer 100 % aux arrondis près. Les deux premières causes de pertes représentent ici 74,11 % à elles seules.

### Q2.3
> [!INDICATION]
> Repérer dans la phrase « 33 % des déperditions finales » la grandeur sur laquelle porte le pourcentage.

> [!INDICATION]
> Remplacer le terme de ventilation dans le bilan puis regrouper les termes qui contiennent l’inconnue.

#### Solution

Pour la ventilation mécanique contrôlée (VMC) à double flux, les données imposent deux relations.

$$D_{\mathrm{totfin}}=D_{\mathrm{totpar}}+D_{\mathrm{VMC}}$$

$$D_{\mathrm{VMC}}=0{,}33\,D_{\mathrm{totfin}}$$

Après substitution, on retranche la part de ventilation des deux côtés.

$$(1-0{,}33)D_{\mathrm{totfin}}=D_{\mathrm{totpar}}$$

$$D_{\mathrm{totfin}}=\frac{4\,094{,}4}{0{,}67}\ \mathrm{W/K}$$

$$\boxed{D_{\mathrm{totfin}}\simeq 6\,111\ \mathrm{W/K}}$$

> [!PIEGE]
> Multiplier les pertes des parois par 1,33 attribuerait à la VMC 33 % des seules pertes par transmission. Pour contrôler le résultat, reprendre 67 % du total calculé. On doit retrouver les pertes des parois.

### Q2.4
> [!INDICATION]
> Choisir la bonne ligne du tableau des températures de janvier du DT5, puis utiliser la valeur de déperdition imposée après la question 2.3.

#### Solution

En janvier à Châteauroux, la température extérieure moyenne est de 4,1 °C pour une consigne de 28 °C. L’écart en degrés Celsius a la même valeur numérique en kelvins.

$$\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}$$

$$\Delta T=23{,}9\ \mathrm{K}$$

Le sujet fixe $D_{\mathrm{totfin}}$ à 6 110 W/K pour la suite. La puissance nécessaire pour compenser ces pertes vaut

$$P_{\mathrm{tp}}=D_{\mathrm{totfin}}\Delta T$$

$$P_{\mathrm{tp}}=6\,110\times23{,}9\ \mathrm{W}$$

$$P_{\mathrm{tp}}=146\,029\ \mathrm{W}$$

$$\boxed{P_{\mathrm{tp}}\simeq 146\ \mathrm{kW}}$$

> [!PIEGE]
> Le produit de W/K par des kelvins donne des watts. Une énergie en kWh nécessiterait en plus une durée de fonctionnement.

### Q2.5
> [!INDICATION]
> Localiser l’Indre sur la carte du DT5. Garder la même zone et le même mois pour toutes les orientations.

> [!INDICATION]
> Associer chaque ligne du tableau d’irradiation à la surface vitrée correspondante. L’ordre des orientations diffère entre le DT5 et le DR2.

#### Solution

L’Indre, département 36, appartient à la zone H2. Le DT5 exprime $I_s$ en W/m². Seule la partie vitrée de la façade ou de la toiture intervient dans la formule.

$$A_{\mathrm{sth}}=I_s S_{\text{vitrée}}$$

Le sud, l’est et le nord sont déjà chiffrés dans le DR2. En janvier, le DT5 indique 37,8 W/m² à l’ouest et 57,7 W/m² à l’horizontale.

| Orientation | Produit en W | Apport (W) |
|---|---:|---:|
| Verticale sud | $84{,}5\times292$ | 24 674 |
| Verticale est | $37\times208$ | 7 696 |
| Verticale nord | $21{,}8\times274$ | 5 973,2 |
| Verticale ouest | $37{,}8\times263$ | 9 941,4 |
| Horizontale | $57{,}7\times193$ | 11 136,1 |
| **Total** | | **59 420,7** |

En additionnant les cinq orientations, on obtient

$$\boxed{A_{\mathrm{sth,tot}}=59\,420{,}7\ \mathrm{W}}$$

Le DR2 corrigé emploie à l’ouest les 37 W/m² donnés pour l’est dans le DT5. Cela explique les 9 731 W à l’ouest et les 59 210,3 W au total dans ce document.

### Q2.6
> [!INDICATION]
> Ramener le besoin de chauffage et l’apport solaire à la même unité. Repérer la grandeur qui représenterait 100 % de couverture.

#### Solution

On rapporte la puissance reçue à la puissance perdue avant arrondi à 146 kW.

$$f_{\mathrm{sol}}=\frac{A_{\mathrm{sth,tot}}}{P_{\mathrm{tp}}}$$

$$f_{\mathrm{sol}}=\frac{59\,420{,}7}{146\,029}$$

$$\boxed{f_{\mathrm{sol}}\simeq 40{,}7\,\%}$$

L’exigence 1.2 fixe un minimum d’un tiers de la puissance de chauffage, soit environ 33,3 %. **La couverture solaire de janvier est suffisante.** Les 40,5 % obtenus avec le total indiqué dans le DR2 corrigé dépassent également le seuil.

> [!METHODE]
> On peut vérifier la conclusion sans pourcentage. Diviser 146 029 W par trois donne un seuil voisin de 48,7 kW. L’apport calculé le dépasse de plus de 10 kW.

## Partie 3 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

**Rappel de cours.** Le stockage se vérifie en comparant deux volumes. Pour la vidange, on utilise le débit, volume écoulé par unité de temps, pour vérifier le délai imposé.

### Q3.1
> [!INDICATION]
> Repartir de la définition du coefficient de ruissellement. Isoler la grandeur à dimensionner et écrire le pourcentage sous forme décimale.

#### Solution

La zone 1 recueille une fraction du volume précipité $V_p$. Le coefficient de ruissellement est défini par

$$C_r=\frac{V_a}{V_p}.$$

On multiplie les deux membres par le volume précipité.

$$V_a=C_r V_p$$

$$V_a=0{,}82\times369\ \mathrm{m^3}$$

$$\boxed{V_a=302{,}58\ \mathrm{m^3}}$$

Le volume à absorber est bien inférieur aux 369 m³ précipités puisque le coefficient est inférieur à un.

### Q3.2
> [!INDICATION]
> Choisir un couple cohérent pour le volume et le débit, puis déterminer dans quelle unité le quotient donnera la durée.

#### Solution

À débit de fuite constant $D_f$, la durée nécessaire pour évacuer le volume de ruissellement vaut

$$t_v=\frac{V_a}{D_f}.$$

Le débit est de 4 L/s. Les 302,58 m³ correspondent à 302 580 L. Le quotient donne des secondes, à convertir en heures.

$$t_v=\frac{302\,580}{4}\ \mathrm{s}$$

$$t_v=75\,645\ \mathrm{s}$$

$$t_v=\frac{75\,645}{3\,600}\ \mathrm{h}$$

$$\boxed{t_v=21{,}0125\ \mathrm{h}}$$

Cela représente **21 h et 45 s**. La fraction de 0,0125 h correspond à $0{,}0125\times3\,600$ secondes.

> [!METHODE]
> Pour contrôler, convertir le débit en 14,4 m³/h. Après 21 h, il s’est écoulé 302,4 m³. Les 180 L restants demandent encore 45 s.

### Q3.3
> [!INDICATION]
> Sur le plan du DT7, relever les dimensions utiles de chaque rectangle grisé. Distinguer la hauteur de stockage de la profondeur d’enfouissement.

> [!INDICATION]
> Traduire les deux conditions du DT2 en deux comparaisons, l’une entre des volumes et l’autre entre des durées.

#### Solution

Chaque bassin est assimilé à un pavé droit de longueur $L$, de largeur $l$ et de hauteur utile $h$. Son volume utile vaut $Llh$.

| Bassin du DT7 | Dimensions en mètres | Volume utile (m³) |
|---|---:|---:|
| En haut du plan | $76\times3\times0{,}75$ | 171 |
| Au milieu | $100\times1\times0{,}72$ | 72 |
| En bas du plan | $76\times3\times0{,}69$ | 157,32 |

$$V_{b1}=171+72+157{,}32$$

$$\boxed{V_{b1}=400{,}32\ \mathrm{m^3}}$$

**Stockage.** Les 400,32 m³ utiles excèdent les 302,58 m³ à recueillir. Il reste 97,74 m³ disponibles.

**Évacuation.** La durée calculée en Q3.2 est inférieure à 24 h. **La zone 1 respecte les deux conditions de l’exigence 1.3.**

> [!PIEGE]
> La crue étudiée ne remplit pas les bassins à ras bord. Utiliser les 400,32 m³ comme volume à vidanger reviendrait à étudier un autre épisode.

## Partie 4 — Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

**Rappel de cours.** La centrale de traitement de l’air (CTA) agit sur la température, l’humidité et le renouvellement de l’air. À débit donné, augmenter la section de passage réduit la vitesse moyenne et contribue à limiter le bruit.

### Q4.1
> [!INDICATION]
> Construire un point à partir des deux réglages du DT8. Examiner à quels usagers correspond la plage du diagramme où il se trouve.

#### Solution

Sur le DT8, on part de 26 °C en abscisse et on monte jusqu’à l’horizontale des 70 % d’humidité relative. Le point appartient à la **zone de confort commune aux baigneurs secs et mouillés**.

Un air trop sec favoriserait l’évaporation de l’eau sur la peau et le refroidissement du baigneur sortant du bassin. Le réglage retenu convient aussi à une personne sèche sur la plage.

> [!PIEGE]
> La consigne de chauffage de la partie 2 et la température résultante sèche indiquée pour le diagramme de confort ont des rôles différents. Reprendre pour chaque étude les données qui lui sont associées.

### Q4.2
> [!INDICATION]
> Suivre les flèches du DR3 depuis les halles jusqu’à l’échangeur, puis depuis l’échangeur jusqu’aux halles. Repérer les points de jonction.

> [!INDICATION]
> Faire un bilan de débit pour chaque conduite principale, sans additionner les deux circuits.

#### Solution

Les flèches montantes de reprise rejoignent la conduite du haut. Celle du bas se divise pour insuffler l’air au RDC bas et au niveau R+2.

En régime établi, la somme des débits entrants à une jonction est égale à la somme des débits sortants. Les valeurs à reporter sont donc les suivantes.

| Conduite côté intérieur | Somme des débits (m³/h) | Débit (m³/h) |
|---|---:|---:|
| En haut, reprise vers l’échangeur | $14\,000+30\,000+36\,000$ | **80 000** |
| En bas, insufflation vers les halles | $32\,000+48\,000$ | **80 000** |

Le débit d’air neuf compense le débit d’air vicié évacué.

### Q4.3
> [!INDICATION]
> Lire l’unité des deux bornes fixées par l’exigence 1.6.2. Convertir séparément le volume et la durée du débit de la CTA.

#### Solution

Le renouvellement correspond au débit d’un circuit. Pour passer des m³/h aux L/s, on multiplie par 1 000 pour les litres et on divise par 3 600 pour les secondes.

$$Q_{\mathrm{air}}=\frac{80\,000\times1\,000}{3\,600}\ \mathrm{L/s}$$

$$\boxed{Q_{\mathrm{air}}\simeq 22\,222\ \mathrm{L/s}}$$

Le DT2 demande un débit compris entre 20 000 et 25 000 L/s. **La CTA satisfait l’exigence 1.6.2.**

> [!METHODE]
> Convertir l’intervalle dans l’unité du schéma permet un second contrôle. Ses bornes sont 72 000 et 90 000 m³/h. Le débit du DR3 se situe bien entre les deux.

### Q4.4
> [!INDICATION]
> Isoler une gaine et calculer la part de débit qu’elle transporte. Convertir son diamètre en mètres avant de calculer sa section.

> [!INDICATION]
> Dans la formule $Q=SV$, le débit et la section doivent être ceux du même ensemble de conduites.

#### Solution

La répartition est supposée uniforme dans les huit gaines. Pour une seule gaine, on obtient

$$Q_g=\frac{Q_{\mathrm{air}}}{8}$$

$$Q_g=10\,000\ \mathrm{m^3/h}$$

$$Q_g\simeq 2{,}78\ \mathrm{m^3/s}.$$

Le diamètre de 800 mm donne un rayon de 0,400 m. La section de passage d’une gaine est

$$S=\frac{\pi d^2}{4}$$

$$S\simeq 0{,}503\ \mathrm{m^2}.$$

En divisant le débit par la section et en conservant les valeurs non arrondies, on calcule la vitesse moyenne.

$$V=\frac{Q_g}{S}$$

$$V=\frac{4\times(10\,000/3\,600)}{\pi\times0{,}800^2}\ \mathrm{m/s}$$

$$\boxed{V\simeq 5{,}53\ \mathrm{m/s}}$$

La vitesse reste sous la limite de 6 m/s. **L’exigence 1.6.1 relative au confort acoustique est respectée.** Ce calcul contrôle le critère de vitesse retenu par le DT2. Il ne mesure pas un niveau sonore en décibels.

> [!PIEGE]
> Avec le débit total, il faut prendre la section totale des huit gaines. Avec le débit déjà divisé par huit, il suffit de la section d’une seule gaine. Compter les huit gaines deux fois sous-estimerait la vitesse d’un facteur huit.

## Partie 5 — Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

**Rappel de cours.** Les grandeurs d’un ratio doivent se rapporter à la même période. Ici on étudie d’abord une année de fréquentation du centre, puis une journée de traitement du bassin sportif.

### Q5.1
> [!INDICATION]
> Repérer les deux cases de consommation à compléter dans le DR4. Essayer la méthode sur la vidange, déjà renseignée.

> [!INDICATION]
> Après avoir totalisé les postes avec les arrondis du tableau, effectuer deux lectures distinctes, celle de l’étiquette du DR4 puis celle de l’exigence du DT2.

#### Solution

Un poste qui consomme $V_i$ mètres cubes par an représente $1\,000V_i$ litres par an. Avec $N$ baigneurs par an, son ratio en litres par baigneur est

$$r_i=\frac{1\,000V_i}{N}.$$

La vidange donne $3\,190\,000/245\,000$, soit environ 13,02 L par baigneur. On retrouve les 13 L du DR4. Pour les deux postes manquants, on obtient

$$r_{\mathrm{bassin}}=\frac{8\,082\,000}{245\,000}$$

$$r_{\mathrm{bassin}}\simeq 32{,}99\ \text{L par baigneur}$$

$$r_{\mathrm{douches}}=\frac{4\,893\,000}{245\,000}$$

$$r_{\mathrm{douches}}\simeq 19{,}97\ \text{L par baigneur}$$

| Poste du DR4 | Volume annuel du DT9 (m³) | Litres par baigneur |
|---|---:|---:|
| Nettoyage, lavabos et sanitaires | 2 936 | 12 |
| Évaporation | 3 221 | 13,15 |
| Vidange | 3 190 | 13 |
| Renouvellement des bassins | 8 082 | **33** |
| Douches | 4 893 | **20** |
| Arrosage | 1 | Négligeable |
| **Total** | **22 323** | **91,15** |

L’arrosage représente environ 0,004 L par baigneur. En le négligeant, la somme des postes arrondis du DR4 donne

$$r_{\mathrm{DR4}}=12+13{,}15+13+33+20$$

$$\boxed{r_{\mathrm{DR4}}=91{,}15\ \text{L par baigneur}}$$

On entoure la **lettre C**, qui correspond à la tranche de 80 à 100 L par baigneur. La consommation reste en dessous de 100 L par baigneur. **L’exigence 1.5.3 est satisfaite.**

> [!METHODE]
> Pour vérifier l’ordre de grandeur, diviser directement les 22 323 000 L du DT9 par 245 000. On trouve environ 91,11 L par baigneur. L’écart avec 91,15 vient des arrondis effectués poste par poste dans le document réponse.

### Q5.2
> [!INDICATION]
> Déterminer d’abord le volume d’eau passé dans le circuit du bassin sportif pendant les heures d’ouverture. Quelle durée faut-il associer au débit horaire ?

> [!INDICATION]
> Écrire la masse en milligrammes et le volume en litres avant de former leur quotient.

#### Solution

De 7 h à 19 h, le circuit traite 526 m³ par heure pendant 12 h. Le volume traité vaut

$$V=Qt$$

$$V=526\times12\ \mathrm{m^3}$$

$$V=6\,312\ \mathrm{m^3}.$$

Les 6 312 m³ représentent 6 312 000 L. La consommation de 1,5 kg équivaut à 1 500 000 mg. La masse utilisée par litre traité vaut

$$Q_c=\frac{m_{\mathrm{chlore}}}{V}$$

$$Q_c=\frac{1\,500\,000}{6\,312\,000}\ \mathrm{mg/L}$$

$$\boxed{Q_c\simeq 0{,}238\ \mathrm{mg/L}}$$

La valeur arrondie à 0,24 mg/L dépasse les 0,2 mg/L exigés. **Le critère 1.5.2 du DT2 est vérifié pour le calcul demandé.**

> [!PIEGE]
> Le quotient donne la masse de chlore utilisée par litre d’eau traité. Une concentration résiduelle mesurée dans le bassin serait une autre grandeur.

## Partie spécifique — Innovation technologique et éco-conception (8 points, 1 h 30)

Le bassin de compétition ne comporte pas de rampe. Le siège doit permettre à une personne à mobilité réduite (PMR) d’entrer dans l’eau et d’en sortir seule.

## Partie A — Comment valider le système de mise à l’eau ?

**Rappel de cours.** Une liaison limite les mouvements relatifs de deux pièces. Ici, le guidage détermine la trajectoire du siège tandis que la pression de l’eau sur le piston produit l’effort de levage.

### QA.1
> [!INDICATION]
> Partir des exigences 1.1 à 1.4 du DTS1. Écarter les solutions incompatibles avec l’usage prévu avant de comparer les prix.

> [!INDICATION]
> Lire séparément les lignes « Fixation » et « Manœuvre ». Un dispositif facile à déplacer peut-il toujours être utilisé seul ?

#### Solution

On compare les six modèles du DTS1 selon l’autonomie, l’absence de batterie à recharger, la possibilité de déplacer l’appareil et le coût.

| Modèle | Élément décisif |
|---|---|
| Fauteuil mobile électrique | L’usage autonome est possible. Son prix de 9 935 € est supérieur à celui du siège hydraulique, qui fonctionne sans batterie. |
| Élévateur à vérin motorisé | Il exige une manœuvre assistée et comporte un socle chargeur. |
| Siège à treuil manuel | La manœuvre est assistée. |
| Plateforme hydraulique | Elle est autonome et déplaçable. Son prix atteint 15 149 €. |
| Fauteuil mobile mécanique | C’est le moins cher à 5 159 €, mais il faut un assistant. |
| Siège ascenseur hydraulique | Il est autonome, amovible, alimenté par le réseau d’eau et proposé à 5 399 € TTC dans le DTS1. |

La personne commande seule le **siège ascenseur hydraulique** en manœuvrant une vanne. Sa capacité de 120 kg et sa rotation de 180° conviennent au bassin enterré. Les socles restent scellés quand on déplace le siège.

Le prix de 5 339 € du corrigé diffère des 5 399 € du DTS1. Les deux prix restent très inférieurs à celui de la plateforme hydraulique.

### QA.2
> [!INDICATION]
> Observer le rail à l’endroit où il traverse le flasque dans chacune des deux vues du DRS1. Décrire les mouvements possibles de la tige par rapport au corps du vérin.

> [!INDICATION]
> Si la tige tourne pendant qu’elle se déplace, vérifier si l’angle et la hauteur peuvent être choisis indépendamment.

#### Solution

Le DTS2 repère la verticale par $(O,\vec z)$. Le DRS1 présente d’abord la phase immergée. Sur le tronçon droit, la tige garde son orientation. Sur l’hélice, chaque hauteur impose un angle.

| Zone d’étude | Liaison | Mouvement autorisé |
|---|---|---|
| Dans l’eau, exigence 1.5.2 | **Glissière** de direction $\vec z$ | Translation verticale seule |
| Hors de l’eau, exigence 1.5.1 | **Hélicoïdale** d’axe $(O,\vec z)$ | Translation verticale et rotation autour du même axe, liées entre elles |

La tige est verticale. On dessine un guide prismatique pour la glissière et un cylindre portant un trait hélicoïdal pour la liaison hélicoïdale. Le trait latéral représente le raccordement au corps fixe.

```text
   Glissière              Hélicoïdale
       ↑ z                     ↑ z
       │                       │
     ┌─┴──┐                  ╭─┴─╮
    ╱    ╱│                  ╰───╯
   ┌────┐ │                  │  ╱│
───┤    │ │               ───┤ ╱ │
   │    │╱                   │╱  │
   └───┬┘                    ╰─┬─╯
       │                       │
```

> [!PIEGE]
> Une liaison pivot glissant autorise deux mouvements indépendants. Ici, hors de l’eau, la translation impose la rotation. La liaison n’a qu’un degré de liberté.

### QA.3
> [!INDICATION]
> Partir de la position de chargement sur la plage. Suivre dans l’ordre les parties du rail qui passent dans la rainure fixe au cours de la descente.

#### Solution

La pesanteur entraîne la descente. Le rail solidaire de la tige doit rester engagé dans la rainure du flasque fixe.

1. **Hors de l’eau**, la partie basse en hélice impose une rotation de 180° pendant la descente. Le siège passe de la plage à l’aplomb du bassin.
2. **Dans l’eau**, la partie droite s’engage dans la rainure. Elle bloque la rotation et impose une translation verticale jusqu’à immersion complète du siège.

La personne peut s’installer sur la plage et quitter le siège dans la zone de nage. **Les deux phases réalisent le déplacement exigé en 1.5.**

> [!METHODE]
> Pour la remontée, lire le DRS1 de haut en bas. La même géométrie impose d’abord une translation verticale puis le retour vers la plage.

### QA.4
> [!INDICATION]
> Délimiter les éléments dont l’altitude augmente. Comparer la masse indiquée sur la fiche du système à celle donnée dans le paragraphe sur la sortie de l’eau.

#### Solution

L’équipement a une masse de 55 kg. Le piston et le siège forment la partie mobile de 35 kg. À la charge maximale de 120 kg, on obtient

$$m_{\mathrm{tm}}=m_{\mathrm{mobile}}+m_{\mathrm{personne}}$$

$$m_{\mathrm{tm}}=(35+120)\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{tm}}=155\ \mathrm{kg}}$$

L’accélération de la pesanteur imposée est de 10 m/s². Pour passer de la masse au poids, on calcule

$$P_{\mathrm{tm}}=m_{\mathrm{tm}}g$$

$$P_{\mathrm{tm}}=155\times10\ \mathrm{N}$$

$$\boxed{P_{\mathrm{tm}}=1\,550\ \mathrm{N}}$$

Ce poids vertical dirigé vers le bas sert à tracer la première force sur le DRS2.

### QA.5
> [!INDICATION]
> À la limite du soulèvement, comparer l’effort exercé par l’eau sur le piston au poids trouvé en QA.4.

> [!INDICATION]
> Le diamètre du piston est donné en centimètres. Choisir l’unité de force qui permet d’obtenir directement des bars, puis comparer à la borne basse de la pression disponible.

#### Solution

**Rappel de cours.** Une pression uniforme $p$ exercée sur la surface plane $S$ du piston donne une force normale d’intensité $pS$. Hors de l’eau, dans le modèle sans frottement, l’équilibre limite impose

$$p_{\min}S=P_{\mathrm{tm}}.$$

Le piston a un diamètre de 10 cm et un rayon de 5 cm. Sa section est donc

$$S=\pi\left(\frac{d}{2}\right)^2$$

$$S\simeq 78{,}54\ \mathrm{cm^2}.$$

On exprime le poids en décanewtons, soit 155 daN, car 1 daN/cm² vaut 1 bar.

$$p_{\min}=\frac{4P_{\mathrm{tm}}}{\pi d^2}$$

$$p_{\min}=\frac{4\times155}{\pi\times10^2}\ \mathrm{bar}$$

$$\boxed{p_{\min}\simeq 1{,}974\ \mathrm{bar}}$$

Le réseau fournit de 2 à 3 bars. **Le vérin peut soulever une personne de 120 kg dans ce modèle.** À 2 bars, la marge est d’environ 0,026 bar.

> [!METHODE]
> À 2 bars, la poussée sur 78,54 cm² vaut environ 157,1 daN, soit 1 571 N. On retrouve la faible marge par rapport au poids.

## Partie B — Comment valider l’ancrage La Maison de la Piscine (LMP) ?

**Rappel de cours.** Pour un solide en équilibre soumis à trois forces coplanaires non parallèles, les droites d’action passent par un même point. La somme vectorielle des forces est nulle, ce qui permet de tracer un triangle fermé.

### QB.1
> [!INDICATION]
> Dans la configuration du DRS2, repérer les contacts qui transmettent effectivement un effort. Prolonger la direction donnée en B et la verticale passant par le centre de gravité.

> [!INDICATION]
> Reporter les forces bout à bout à partir de la croix de départ du dynamique. Les parallèles aux droites d’action doivent refermer le triangle.

#### Solution

**Sur le dessin du siège.** Sans contact en C, il reste le poids en G et les actions des appuis A et B. La verticale de G coupe la droite d’action en B au point I. L’action en A est donc portée par $(AI)$.

**Sur le dynamique des forces.** L’équilibre s’écrit

$$\vec P+\vec A_{0\to S}+\vec B_{0\to S}=\vec 0.$$

L’échelle donne la force représentée par un millimètre.

$$k=\frac{500\ \mathrm{N}}{20\ \mathrm{mm}}$$

$$k=25\ \mathrm{N/mm}$$

Depuis la croix, on trace le poids verticalement vers le bas sur 62 mm, longueur obtenue en divisant 1 550 par 25. La parallèle à $(AI)$ par sa pointe et la parallèle à $(BI)$ par son origine se coupent au troisième sommet du triangle. On y arrive par l’action en A, puis on revient au départ par celle en B.

On convertit chaque longueur $l$ en intensité par $F=kl$.

| Action sur $S$ | Point | Droite | Sens | Longueur | Intensité (N) |
|---|---|---|---|---:|---:|
| $\vec P$ | G | $(GI)$ | Verticalement vers le bas | 62 mm | $62\times25=1\,550$ |
| $\vec B_{0\to S}$ | B | $(BI)$ | Vers le haut et la droite (sens B vers I) | 106 mm | $106\times25=2\,650$ |
| $\vec A_{0\to S}$ | A | $(AI)$ | Vers le bas et la gauche (sens I vers A) | 45 mm | $45\times25=1\,125$ |

On obtient **environ 1 125 N en A et 2 650 N en B**. La réaction en B dépasse le poids car elle équilibre aussi la composante descendante en A.

> [!METHODE]
> Si le dessin a changé d’échelle, multiplier 1 550 N par le rapport de la longueur du vecteur recherché à celle du poids. Le facteur d’agrandissement disparaît dans le quotient.

### QB.2
> [!INDICATION]
> Sur le dynamique, tracer deux horizontales passant par les deux extrémités du vecteur en A. Quelle distance représente la composante selon $z$ ?

> [!INDICATION]
> Lire le repère de la tige dans le détail de fixation du plan DTS4. Distinguer l’action sur le siège de celle sur l’ancrage.

#### Solution

Sur le DRS2, on note M l’origine du vecteur de l’action en A et N sa pointe. La projection de N sur la verticale de M donne H. Le schéma de principe est sans échelle.

```text
           M
          ╱│
         ╱ │
  45 mm ╱  │ 43 mm
       ↙   │
      N────H
```

Le segment MH mesure 43 mm sur le document. La force est dirigée vers le bas et l’axe $z$ vers le haut.

$$A_z=-k\,l_z$$

$$A_z=-25\times43\ \mathrm{N}$$

$$\boxed{A_z\simeq -1\,075\ \mathrm{N}}$$

Le siège exerce sur l’ancrage une action opposée. La tige subit donc une **traction de 1,075 kN vers le haut**. Le détail de fixation du plan d’ensemble DTS4 porte la désignation **M10**.

> [!PIEGE]
> Les 45 mm de la flèche complète comprennent aussi l’effet de la composante horizontale. La projection doit être plus courte que la flèche oblique, ce que vérifient les 43 mm du dessin.

### QB.3
> [!INDICATION]
> Dans le DTS3, choisir la ligne du filetage et identifier le type de sollicitation. Distinguer la colonne de service de la colonne ultime.

> [!INDICATION]
> Former un rapport sans unité qui indique combien de fois la charge appliquée est couverte par la résistance admissible.

#### Solution

Pour la douille inox M10 en béton non fissuré, le DTS3 donne **9,6 kN en traction de service** et 13,4 kN en traction ultime. On compare la première valeur à l’effort d’arrachement, lui aussi exprimé en kilonewtons.

$$C_s=\frac{N_{\mathrm{rec}}}{\lvert A_z\rvert}$$

$$C_s=\frac{9{,}6}{1{,}075}$$

$$\boxed{C_s\simeq 8{,}93}$$

Le coefficient dépasse un. **L’ancrage M10 résiste à la traction de service dans le cas étudié.**

## Partie C — Comment valider le choix du matériau du châssis du siège de mise à l’eau ?

**Rappel de cours.** Le milieu de service oriente le choix de l’inox. La tenue mécanique se vérifie ensuite pour la géométrie et le chargement étudiés.

### QC.1
> [!INDICATION]
> Associer les trois choix demandés à trois informations du DTS5. Examiner le milieu d’utilisation, le procédé d’assemblage et l’état de surface.

#### Solution

Le piston est réalisé en tube soudé et travaille à proximité de l’eau du bassin. Chaque caractéristique conduit à un choix.

| Caractéristique | Choix retenu | Justification tirée du DTS5 |
|---|---|---|
| Milieu humide et agressif | 316 | Cet inox marin contient 2 % de molybdène, ce qui améliore sa résistance à l’oxydation. Le 304 est surtout destiné à l’intérieur courant. |
| Tube soudé | Variante L | Avec 0,02 % de carbone au lieu de 0,05 %, elle convient mieux au soudage à chaud. |
| Surface exposée en bord de bassin | Poli miroir | Le document recommande cet état de surface pour les abords de piscine et le milieu marin. |

Le choix complet est donc un **acier inoxydable 316L poli miroir**.

### QC.2
> [!INDICATION]
> Dans le DTS5, distinguer le repère de limite d’élasticité de l’extrémité supérieure de l’échelle colorée. Vérifier l’unité indiquée dans la légende.

> [!INDICATION]
> Exprimer les deux contraintes en mégapascals et examiner le signe de la différence entre la limite du matériau et la valeur calculée.

#### Solution

La limite d’élasticité caractérise le matériau. La contrainte de von Mises provient de la simulation. Son maximum se situe au raccordement supérieur des tubes.

Le pascal est un newton par mètre carré. Pour obtenir des mégapascals, on divise les valeurs de la légende par un million.

| Grandeur | Lecture du DTS5 (Pa) | Conversion (MPa) |
|---|---:|---:|
| Limite d’élasticité $R_e$ | $1{,}700\times10^8$ | **170** |
| Contrainte maximale $\sigma_{\mathrm{max}}$ | $1{,}515\times10^8$ | **151,5** |

La marge par rapport à la limite d’élasticité vaut

$$\Delta\sigma=R_e-\sigma_{\mathrm{max}}$$

$$\Delta\sigma=(170-151{,}5)\ \mathrm{MPa}$$

$$\boxed{\Delta\sigma=18{,}5\ \mathrm{MPa}}$$

La marge est positive. Même dans la zone la plus sollicitée, la contrainte reste inférieure à la limite élastique. **Le 316L convient pour le chargement simulé.**

> [!PIEGE]
> Le rouge de la légende indique la contrainte la plus élevée du calcul. La couleur seule ne permet pas de conclure à une déformation permanente.

## Bilan

Trois réflexes sont utiles pour étudier d’autres équipements.

- **Identifier la référence d’un pourcentage.** En Q2.3, les 33 % portent sur les pertes finales. En Q2.6, la puissance perdue sert de référence à la couverture solaire.
- **Délimiter ce qu’on étudie.** La crue apporte 302,58 m³ dans une capacité de 400,32 m³. Une gaine reçoit le huitième du débit. Le piston ne soulève que la partie mobile et la personne.
- **Comparer des grandeurs de même nature.** La pression minimale se compare à la pression basse du réseau, la traction à la résistance en service et la contrainte maximale à la limite élastique.

Pour s’entraîner, refaire sans indication le bilan de ventilation en Q2.3, le calcul de vitesse en Q4.4 et la projection en QB.2. Les prérequis utiles sont les pourcentages, les conversions de débit, l’aire du disque et la décomposition d’une force selon deux directions perpendiculaires.
