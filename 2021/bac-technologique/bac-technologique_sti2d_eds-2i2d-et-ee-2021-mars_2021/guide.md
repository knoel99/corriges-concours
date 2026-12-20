# Bac technologique STI2D — EDS 2I2D et EE 2021 (mars) 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a6994997d4a1bc59f89abb9b7a7e06dabbad20bd#diff-30cecd15f5745304d9577f595688ec3bc1f6f3353e63e4ee214510283486e940) |

## Présentation du sujet

Le sujet étudie l’Arche des petites bêtes, un bâtiment conçu pour conserver des espèces menacées et sensibiliser les visiteurs. L’épreuve dure 4 heures, calculatrice autorisée selon les modalités indiquées sur le sujet. La partie commune compte pour 12 points, avec 2 h 30 conseillées. La partie Énergies et environnement compte pour 8 points, avec 1 h 30 conseillée. Les copies des deux parties sont séparées et les documents-réponses sont à rendre.

La partie commune va du choix des matériaux au bilan thermique, puis au dimensionnement photovoltaïque et à l’adressage des tablettes. Les calculs s’enchaînent surtout en parties 2 et 3. Consignez les résultats intermédiaires avec leurs unités et gardez quelques chiffres de réserve pour les questions suivantes. Les relevés directs de DT1 et DT5 ainsi que le calcul de la surface et la somme des irradiations mensuelles donnent des points d’entrée si un calcul précédent bloque.

La partie spécifique traite la circulation d’eau dans l’aquarium des méduses. **Traitez B et un seul des choix A ou C le jour de l’épreuve.** Le choix A demande des conversions de débit, de pression et de puissance. Le choix C demande de lire un schéma de régulation et une courbe de réponse. Les deux choix figurent dans ce corrigé. Appuyez les relevés sur les figures des documents techniques et écrivez les comparaisons au cahier des charges avec leurs valeurs.

## Partie commune — L’Arche des petites bêtes du zoo de Thoiry

Le diagramme DT1 associe les exigences du projet aux choix du maître d’ouvrage. Pour chaque pilier du développement durable, identifiez un choix et justifiez le bénéfice auquel il contribue.

### Q1.1

> [!INDICATION]
> Repérez dans DT1 des exigences concernant l’impact du bâtiment, l’accès du public et les dépenses d’exploitation. Associez à chacune un effet concret tiré de la présentation.

#### Solution

- **Pilier environnemental** — Le toit végétalisé restitue une surface d’accueil à la faune et à la flore locales (mise en situation et exigence 1.3.1.1 du DT1).
- **Pilier sociétal** — L’accès intégral aux personnes à mobilité réduite rend les activités de sensibilisation à la biodiversité accessibles à davantage de visiteurs (exigence 1.6).
- **Pilier économique** — L’isolation performante diminue les besoins de chauffage et donc les dépenses énergétiques d’exploitation (exigence 1.3).

## Partie 1 — Comment inscrire les matériaux choisis dans une démarche de développement durable ?

Le sujet compare deux poteaux remplissant la même fonction, puis évalue le béton de chanvre utilisé pour les murs. **Rappel de cours** — Une analyse de cycle de vie additionne les contributions des étapes à un indicateur donné, pour un même service et une même durée. Le mégajoule mesure l’énergie. Le kilogramme équivalent CO₂ exprime l’impact des gaz à effet de serre sur une échelle commune.

### Q1.2

> [!INDICATION]
> Distinguez les deux indicateurs représentés au DT3 pour chacun des matériaux.

> [!INDICATION]
> Pour estimer le total d’un graphique, lisez la hauteur de chaque barre sur la graduation correspondante et additionnez les contributions visibles.

#### Solution

Sur le DT3, on additionne les contributions des étapes du cycle de vie de 50 ans. Pour le bois, les matériaux dominent le bilan, avec une petite contribution de la fin de vie. Pour l’acier, les matériaux et le transport constituent l’essentiel du bilan.

| Poteau | Énergie totale estimée | Émissions totales estimées |
| --- | ---: | ---: |
| Bois lamellé-collé | **2 600 MJ** | **107 kg éq. CO₂** |
| Acier | **42 000 MJ** | **2 950 kg éq. CO₂** |

> [!METHODE]
> Les axes du bois et de l’acier ont des échelles différentes. Pour l’énergie des matériaux, la barre du bois est proche de 2 500 MJ, celle de l’acier dépasse 33 000 MJ. Une estimation à partir de la hauteur sur la page doit commencer par l’identification de la graduation.

### Q1.3

> [!INDICATION]
> Cherchez la barre « Transport » des deux graphiques du poteau en acier. Chaque numérateur et son total doivent avoir la même unité.

> [!INDICATION]
> Après le calcul, comparez les distances des deux scénarios pour expliquer l’intérêt de la provenance locale.

#### Solution

On lit environ $8\,600\,\mathrm{MJ}$ et $620\,\mathrm{kg}$ éq. CO₂ pour le transport du poteau en acier. Chaque part s’obtient en rapportant le transport au total de l’indicateur considéré.

$$f_E=\frac{E_{\mathrm{transport}}}{E_{\mathrm{total}}}$$

$$\boxed{f_E\simeq 20\,\%}$$

$$f_{\mathrm{CO_2}}=\frac{m_{\mathrm{transport}}}{m_{\mathrm{total}}}$$

$$\boxed{f_{\mathrm{CO_2}}\simeq 21\,\%}$$

Le bois est acheminé sur 50 km, contre 1 500 km pour l’acier. La faible distance du scénario local réduit l’énergie dépensée et les émissions liées au transport. La masse transportée intervient aussi dans la comparaison.

### Q1.4

> [!INDICATION]
> Formez deux quotients, l’un pour l’énergie et l’autre pour les émissions. Utilisez l’acier au numérateur dans les deux cas.

#### Solution

$$r_E=\frac{E_{\mathrm{acier}}}{E_{\mathrm{bois}}}$$

$$\boxed{r_E\simeq 16}$$

En notant $M$ le bilan en masse équivalente de CO₂ pour un poteau, l’autre rapport s’écrit

$$r_{\mathrm{CO_2}}=\frac{M_{\mathrm{acier}}}{M_{\mathrm{bois}}}$$

$$\boxed{r_{\mathrm{CO_2}}\simeq 28}$$

Pour un poteau et sur la durée étudiée, **le bois local réduit fortement l’énergie mobilisée et les émissions de gaz à effet de serre**. Le choix est justifié pour ces deux indicateurs.

### Q1.5

> [!INDICATION]
> Repérez sur les axes du DT4 le sens favorable pour isoler et le sens favorable pour résister à la compression.

> [!INDICATION]
> Comparez la zone du composite au liant pour la conduction et au granulat pour la résistance mécanique.

#### Solution

Le DT4 situe le béton de chanvre autour de $0{,}09\,\mathrm{W\cdot m^{-1}\cdot K^{-1}}$ de conductivité et de $1{,}5\,\mathrm{MPa}$ de résistance à la compression. Il conduit moins la chaleur que le liant seul, autour de $0{,}19\,\mathrm{W\cdot m^{-1}\cdot K^{-1}}$. Sa résistance à la compression est supérieure à celle du chanvre seul, autour de $0{,}4\,\mathrm{MPa}$. **Le composite associe une faible conductivité à une meilleure tenue mécanique que le granulat seul.**

### Q1.6

> [!INDICATION]
> Lisez la barre du béton de chanvre et l’unité fonctionnelle du DT5. Reliez le signe à ce qui se passe pendant la croissance de la plante.

#### Solution

Le DT5 donne **−0,35 kg éq. CO₂ par m² de mur** en béton de chanvre sur le cycle de vie étudié. Le chanvre fixe du CO₂ en grandissant. Dans le bilan du DT5, le stockage pris en compte dépasse les émissions comptabilisées. Les trois autres parois comparées ont un bilan positif. **Le choix de l’architecte est favorable selon l’indicateur de gaz à effet de serre du DT5.**

> [!PIEGE]
> La valeur correspond à un mètre carré d’une paroi définie par le DT5. La multiplier par la surface des murs demanderait de vérifier que la composition et les hypothèses de cycle de vie correspondent au mur entier du projet.

## Partie 2 — Comment respecter la réglementation thermique en vigueur ?

On passe de l’épaisseur d’une paroi à sa résistance, puis de la puissance traversant les murs à l’énergie perdue en une saison. **Rappel de cours** — Une épaisseur $e$ en mètres divisée par une conductivité $\lambda$ en $\mathrm{W\cdot m^{-1}\cdot K^{-1}}$ donne une résistance thermique surfacique. Quand le flux traverse successivement les couches et les deux surfaces, les résistances s’additionnent. Leur inverse donne le coefficient $U_P$ en $\mathrm{W\cdot m^{-2}\cdot K^{-1}}$.

### Q2.1

> [!INDICATION]
> Cherchez les deux cotes horizontales qui encadrent l’épaisseur de béton de chanvre dans la coupe A–A, puis la cote propre à l’enduit.

> [!INDICATION]
> Le DR1 attend des valeurs en mètres. Convertissez les cotes avant de les reporter.

#### Solution

La coupe A–A du DT6 donne une épaisseur de béton de chanvre comprise entre 200 et 300 mm. Son épaisseur moyenne est la demi-somme des deux extrêmes.

$$e_{\mathrm{moy}}=\frac{e_{\max}+e_{\min}}{2}$$

On inscrit sur le DR1 **0,250 m** pour le béton de chanvre et **0,020 m** pour l’enduit de chaux d’épaisseur constante.

### Q2.2

> [!INDICATION]
> Appliquez la relation du DT7 séparément à chaque matériau. La conductivité à utiliser figure sur la même ligne que l’épaisseur dans le DR1.

#### Solution

Pour chaque couche, on divise l’épaisseur par la conductivité donnée sur le DR1.

$$R=\frac{e}{\lambda}$$

Les valeurs à reporter sur le DR1 sont

$$\boxed{R_{\mathrm{chanvre}}=2{,}50\,\mathrm{m^2\cdot K\cdot W^{-1}}}$$

$$\boxed{R_{\mathrm{chaux}}\simeq 0{,}029\,\mathrm{m^2\cdot K\cdot W^{-1}}}$$

> [!METHODE]
> Quelques millimètres correspondent à quelques millièmes de mètre. Ici, on divise $0{,}020$ par $0{,}7$ pour l’enduit et $0{,}250$ par $0{,}1$ pour le béton de chanvre. Dans les deux cas, les unités de l’épaisseur et de la conductivité donnent des m²·K·W⁻¹.

### Q2.3

> [!INDICATION]
> Choisissez dans DT8 la ligne correspondant à la direction dans laquelle la chaleur traverse le mur. Repérez ensuite le milieu au contact de la face extérieure.

> [!INDICATION]
> Sur le trajet de la chaleur, comptez les couches traversées et les deux échanges de surface.

#### Solution

Pour une paroi verticale donnant sur l’extérieur, le flux est horizontal. Le DT8 donne **0,04 m²·K·W⁻¹** pour $R_{se}$ (surface extérieure) et **0,13 m²·K·W⁻¹** pour $R_{si}$ (surface intérieure). Les quatre résistances s’additionnent sur le DR1.

$$R_{\mathrm{tot}}=R_{se}+R_{\mathrm{chaux}}+R_{\mathrm{chanvre}}+R_{si}$$

$$\boxed{R_{\mathrm{tot}}\simeq 2{,}699\,\mathrm{m^2\cdot K\cdot W^{-1}}}$$

### Q2.4

> [!INDICATION]
> Prenez l’inverse de la résistance totale du DR1, puis repérez au DT7 la limite qui s’applique au mur extérieur.

#### Solution

$$U_P=\frac{1}{R_{\mathrm{tot}}}$$

$$\boxed{U_P\simeq 0{,}371\,\mathrm{W\cdot m^{-2}\cdot K^{-1}}}$$

Cette valeur à inscrire sur le DR1 est inférieure à $U_{\max}$, égal à $0{,}45\,\mathrm{W\cdot m^{-2}\cdot K^{-1}}$ pour ce mur selon le DT7. **L’exigence de transmission thermique de la paroi est respectée.**

> [!METHODE]
> Plus la résistance thermique totale est grande, plus le coefficient de transmission est petit. Vérifiez le sens de l’inégalité avec la limite choisie et nommez la paroi concernée dans la conclusion.

### Q2.5

> [!INDICATION]
> Repérez la grande cote verticale de la coupe A–A et convertissez-la en mètres. Déroulez les murs en une surface de longueur totale connue.

#### Solution

Le DT6 cote la hauteur du mur à **5 982 mm**, soit **5,982 m**. En négligeant les ouvertures, on multiplie la longueur totale par cette hauteur.

$$S_{\mathrm{murs}}=Lh$$

$$\boxed{S_{\mathrm{murs}}\simeq 531\,\mathrm{m^2}}$$

### Q2.6

> [!INDICATION]
> Relevez la ligne des températures moyennes sur les sept mois de chauffe. Pour une moyenne sur 212 jours, attribuez à chaque mois le poids de sa durée.

> [!INDICATION]
> Soustrayez la température extérieure moyenne de la consigne intérieure et multipliez cet écart par la surface et le coefficient de transmission imposé pour la saison.

#### Solution

Pour la moyenne sur les 212 jours, chaque température moyenne mensuelle $T_m$ du DT9 est pondérée par la durée $n_m$ du mois.

$$T_{\mathrm{ext,moy}}=\frac{\sum_m n_m T_m}{\sum_m n_m}$$

$$T_{\mathrm{ext,moy}}=\frac{31(10{,}7+3{,}6+2{,}7+6{,}7)+30(6{,}4+9{,}6)+28(3{,}5)}{212}\,{}^\circ\mathrm{C}$$

$$\boxed{T_{\mathrm{ext,moy}}\simeq 6{,}19\,{}^\circ\mathrm{C}}$$

$$\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext,moy}}$$

$$\boxed{\Delta T\simeq 12{,}81\,\mathrm{K}}$$

On emploie la valeur moyenne de $U_P$ imposée par l’énoncé pour l’ensemble des murs, soit $0{,}4\,\mathrm{W\cdot m^{-2}\cdot K^{-1}}$.

$$\Phi=U_P S_{\mathrm{murs}}\Delta T$$

$$\boxed{\Phi\simeq 2{,}72\,\mathrm{kW}}$$

> [!METHODE]
> Octobre apporte $31\times10{,}7$ au numérateur de la moyenne. Février apporte $28\times3{,}5$. Le calcul pondéré permet de donner à chaque jour de la période le même poids. Pour une différence de température, le nombre obtenu en degrés Celsius a la même valeur en kelvins. Le produit final est calculé en watts, puis divisé par 1 000 pour obtenir des kilowatts.

### Q2.7

> [!INDICATION]
> Faites correspondre la puissance en kW à une durée en heures. Insérez le résultat dans le tableau DR2 avant de sommer les quatre lignes.

#### Solution

La durée de chauffe est de 5 088 h sur 212 jours. On conserve la valeur de $\Phi$ avant l’arrondi de la Q2.6.

$$E_{\mathrm{murs}}=\Phi\,t_{\mathrm{chauffe}}$$

$$\boxed{E_{\mathrm{murs}}\simeq 13\,842\,\mathrm{kWh}}$$

Le DR2 se complète en ajoutant les pertes par les murs aux trois valeurs fournies.

| Paroi | Pertes sur la période de chauffe (kWh) |
| --- | ---: |
| Plancher bas | 10 260 |
| Mur extérieur | 13 842 |
| Toiture terrasse végétalisée | 11 215 |
| Plancher sous comble | 1 370 |
| **Total** | **36 687** |

> [!PIEGE]
> Une puissance moyenne en kW doit être multipliée par 212 × 24 heures. Conservez des décimales jusqu’au calcul de l’énergie. Les valeurs de kWh arrondies au DR2 donnent la précision de lecture du tableau.

### Q2.8

> [!INDICATION]
> Dans le Sankey, cherchez la flèche qui porte les déperditions. Examinez ensuite ce que recouvrent les quatre lignes du DR2.

> [!INDICATION]
> Pensez aux parties traversées par le flux qui ont été simplifiées, et à la chaleur que l’air sortant peut emporter.

#### Solution

Le DT10 donne **41 025 kWh** de déperditions simulées, contre **36 687 kWh** au DR2, soit environ 37 000 kWh. L’écart est d’environ **4 300 kWh**. Les échanges par les portes et fenêtres, dont les surfaces ont été négligées en Q2.5, ainsi que les pertes par renouvellement de l’air (ventilation et infiltrations) peuvent contribuer à cet écart.

> [!METHODE]
> La largeur d’une flèche donne une indication visuelle de son importance. La valeur chiffrée identifie le flux auquel on peut comparer le total du DR2. Les besoins thermiques nets correspondent à ce qu’il faut fournir après prise en compte des gains utiles.

## Partie 3 — Comment couvrir de manière renouvelable une partie des besoins énergétiques de l’arche ?

Les documents chiffrent successivement ce que le Soleil fournit au site, ce qu’un panneau capte et ce qu’il convertit en électricité. **Rappel de cours** — L’irradiation sur une durée est une énergie par unité de surface. Le rendement est la fraction de l’énergie reçue convertie en énergie utile. Le watt-crête désigne une puissance nominale mesurée dans des conditions de référence.

### Q3.1

> [!INDICATION]
> Suivez la branche « Production d’énergie propre » dans le DT1. Appliquez le taux demandé au besoin annuel retenu dans le texte de la partie 3.

#### Solution

L’exigence 1.4.1 du DT1 fixe à **15 %** la part des besoins électriques à couvrir par la production solaire. On l’applique à l’estimation annuelle de 30 000 kWh retenue dans l’énoncé.

$$E_{\mathrm{cible}}=0{,}15\,E_{\mathrm{besoins}}$$

$$\boxed{E_{\mathrm{cible}}=4\,500\,\mathrm{kWh/an}}$$

### Q3.2

> [!INDICATION]
> Lisez la dernière ligne du tableau DT11 pour comparer les trois orientations sur le même critère. Une comparaison sur un seul mois porte sur une autre période.

#### Solution

Les irradiations journalières moyennes du DT11 sont de 3,0525, 3,235 et $2{,}2425\,\mathrm{kWh\cdot m^{-2}}$ pour les inclinaisons respectives de 0°, 45° et 90°. **Le plan à 45° reçoit la plus forte irradiation moyenne des trois plans comparés.**

### Q3.3

> [!INDICATION]
> Regardez l’intitulé de la colonne du DT12. Chaque nombre correspond déjà à l’énergie reçue en un mois par unité de surface.

#### Solution

Les valeurs du DT12 sont déjà cumulées sur chaque mois du plan à 45°. On additionne les douze valeurs.

$$H_{\mathrm{ann}}=\sum_m H_m$$

$$\boxed{H_{\mathrm{ann}}=1\,117\,\mathrm{kWh\cdot m^{-2}}}$$

> [!PIEGE]
> Le DT11 donne des valeurs journalières moyennes et le DT12 des cumuls mensuels. Pour sommer des moyennes journalières mensuelles en un bilan annuel, il faudrait d’abord multiplier chacune par le nombre de jours du mois. Les valeurs du DT12 sont directement sommables.

### Q3.4

> [!INDICATION]
> Calculez l’aire d’une cellule carrée après conversion de son côté en mètres, puis utilisez le nombre de cellules du module.

#### Solution

Le DT13 indique **156 mm × 156 mm** par cellule et **60 cellules**. Avec $a$ le côté d’une cellule en mètres, la surface active est $S_{\mathrm{cellules}}=60a^2$.

$$\boxed{S_{\mathrm{cellules}}\simeq 1{,}460\,\mathrm{m^2}}$$

> [!METHODE]
> Le passage de mm² à m² consiste à diviser par $10^6$. Convertir le côté avant de le mettre au carré donne le même résultat et réduit le risque d’erreur. Les dimensions avec cadre du DT13 désignent la surface hors tout du module.

### Q3.5

> [!INDICATION]
> Déterminez quelle opération entre l’énergie par mètre carré et la surface active donne une énergie en kWh sur un an.

#### Solution

L’énergie solaire incidente sur la surface active est le produit de l’irradiation annuelle par cette surface.

$$E_{\mathrm{sol}}=H_{\mathrm{ann}}S_{\mathrm{cellules}}$$

$$\boxed{E_{\mathrm{sol}}\simeq 1\,631\,\mathrm{kWh/an}}$$

### Q3.6

> [!INDICATION]
> Le rendement relie l’énergie électrique produite à l’énergie solaire reçue. Exprimez le pourcentage sous forme décimale.

#### Solution

Le DT13 indique un rendement de **18,6 %**. En l’appliquant à l’énergie incidente calculée à la Q3.5, on obtient la production électrique annuelle estimée d’un panneau.

$$E_{\mathrm{el}}=\eta E_{\mathrm{sol}}$$

$$\boxed{E_{\mathrm{el}}\simeq 303{,}4\,\mathrm{kWh/an}}$$

> [!PIEGE]
> L’enchaînement des Q3.4 à Q3.6 utilise la surface des cellules. La fiche indique un rendement surfacique du module. Pour un calcul fondé sur un rendement rapporté à la surface hors tout, il faut multiplier l’irradiation par cette même surface.

### Q3.7

> [!INDICATION]
> Multipliez la production annuelle d’un panneau par le nombre prévu. Comparez le résultat, avec ses unités, à l’objectif de la Q3.1.

#### Solution

$$E_{15}=15E_{\mathrm{el}}$$

$$\boxed{E_{15}\simeq 4\,550\,\mathrm{kWh/an}}$$

Cette production couvre environ **15,2 %** des besoins de 30 000 kWh. **Les 15 panneaux atteignent les 4 500 kWh/an dans le calcul demandé**, avec une marge d’environ 50 kWh/an.

> [!METHODE]
> La marge se lit comme la différence entre la production calculée et la cible. Ici elle représente environ 1,1 % de la production estimée. Pour transposer le calcul à une installation réelle, on a besoin des pertes de conversion et des conditions d’ensoleillement propres à l’installation.

## Partie 4 — Comment améliorer la communication envers les publics scolaires ?

Le plan du réseau indique les interfaces déjà adressées. **Rappel de cours** — En IPv4, un préfixe /24 réserve les 24 premiers bits à l’identifiant du réseau. Sur ce sous-réseau, l’adresse dont les bits d’hôte sont tous à zéro désigne le réseau et celle dont ces bits sont tous à un sert à la diffusion.

### Q4.1

> [!INDICATION]
> Cherchez la sous-exigence sur l’attractivité pour le jeune public. Identifiez le support prêté et le moyen d’accéder aux contenus.

#### Solution

Selon l’exigence 1.5.1 du DT1, les enfants scannent des **QR codes avec des tablettes prêtées et connectées en Wi-Fi**. Ils accèdent ainsi à des informations ludiques pendant la visite.

### Q4.2

> [!INDICATION]
> Comptez les postes représentés sur le réseau interne. Une des deux interfaces du routeur appartient aussi à ce sous-réseau.

#### Solution

Le DT14 montre cinq postes de laboratoire, adressés de 172.20.0.10 à 172.20.0.14, et une interface interne du routeur à 172.20.0.1. **Six adresses sont déjà utilisées sur le réseau interne, routeur compris.**

### Q4.3

> [!INDICATION]
> Transformez le préfixe en masque en écrivant des bits à un pour la partie réseau. Pour l’adresse du réseau, mettez à zéro la partie hôte d’une adresse du DT14.

#### Solution

Le préfixe /24 indique que les 24 premiers bits appartiennent au réseau. La partie hôte occupe le dernier octet, mis à zéro pour obtenir l’adresse du réseau.

| Paramètre | Valeur décimale |
| --- | --- |
| Adresse du réseau | **172.20.0.0** |
| Masque de sous-réseau | **255.255.255.0** |

> [!METHODE]
> Chaque octet de masque entièrement à un se convertit en 255. Pour calculer l’adresse du réseau, appliquez le masque à l’adresse d’un poste ou à l’adresse du routeur du côté de l’Arche.

### Q4.4

> [!INDICATION]
> Sur le dernier octet, rayez les deux bornes réservées et les numéros déjà attribués. Relevez les intervalles consécutifs qui subsistent.

#### Solution

172.20.0.0 désigne le réseau et 172.20.0.255 la diffusion. En écartant ces adresses et celles déjà attribuées, il reste deux plages inclusives.

- **172.20.0.2 à 172.20.0.9**
- **172.20.0.15 à 172.20.0.254**

### Q4.5

> [!INDICATION]
> Comptez les valeurs de chaque intervalle, bornes comprises. Vous pouvez contrôler le total par soustraction à partir du nombre d’adresses d’hôtes.

#### Solution

La première plage contient 8 adresses, la seconde 240. Le nombre d’adresses de chaque plage est la différence de ses bornes augmentée d’une unité.

$$\boxed{N_{\mathrm{disponibles}}=248}$$

> [!METHODE]
> On peut vérifier le dénombrement en partant des $2^8$ combinaisons du dernier octet. Retirez les deux adresses réservées, puis les six déjà prises. Cette vérification utilise les mêmes hypothèses que le découpage en plages.

### Q4.6

> [!INDICATION]
> Calculez l’effectif maximal présent en même temps, puis comparez ce besoin au nombre de nouvelles adresses attribuables.

#### Solution

Deux groupes de 30 enfants nécessitent jusqu’à **60 tablettes**, conformément à l’exigence 1.5.1.1 du DT1. Les **248 adresses libres** permettent d’attribuer une adresse à chaque tablette. **Le plan d’adressage suffit pour les deux groupes.** La connexion simultanée suppose également une couverture Wi-Fi et un débit suffisants.

## Conclusion générale

Reliez chaque choix au bénéfice qui lui correspond et gardez la portée des résultats en tête. La conclusion peut prendre la forme d’un tableau pour vérifier que chaque étude et chaque pilier sont traités.

### Q4.7

> [!INDICATION]
> Pour chacune des quatre études, écrivez le choix retenu, puis cherchez un effet sur l’environnement, les personnes et les ressources économiques.

> [!INDICATION]
> Appuyez chaque effet sur un élément précis du dossier. Le tableau peut faire apparaître la différence entre un effet calculé et un effet attendu.

#### Solution

| Étude | Pilier environnemental | Pilier sociétal | Pilier économique |
| --- | --- | --- | --- |
| 1. Matériaux | Le bois local diminue l’énergie et les émissions associées aux poteaux. Le béton de chanvre présente le bilan de CO₂ le plus bas des parois comparées. | La structure et des parois isolantes contribuent aux conditions d’accueil des visiteurs et des animaux. | La provenance locale soutient l’activité des fournisseurs proches et réduit les distances de transport. |
| 2. Thermique | L’isolation des murs réduit les déperditions et la demande de chauffage. | Le chauffage à 19 °C vise le confort des visiteurs pendant la saison froide. | La réduction des pertes par les murs limite la dépense de chauffage. |
| 3. Photovoltaïque | La production renouvelable couvre environ 15 % des besoins selon le modèle du sujet. | Le recours au solaire illustre concrètement la démarche de développement durable présentée au public. | La part autoconsommée réduit les achats d’électricité. Les panneaux sont fabriqués en France. |
| 4. Visite scolaire | Le contenu pédagogique explique l’intérêt de préserver les espèces menacées. | La visite interactive facilite l’accès des enfants à ces connaissances. | Les plages d’adresses libres permettent de réutiliser le plan d’adressage existant. |

## Partie spécifique — Protection des méduses, la zone Océan

Les méduses ont besoin d’un courant continu dans le bassin. Le cahier des charges fixe le débit, le rendement de la pompe et une tolérance de débit. Les trois études vérifient des aspects complémentaires du fonctionnement.

## Partie A — Vérification des performances hydrauliques (choix 1)

Le débit visé détermine la vitesse de l’eau dans les canalisations, puis les pertes de charge que la pompe doit compenser. **Rappel de cours** — Le débit volumique est le volume écoulé par unité de temps. Pour un tube plein, c’est le produit de la vitesse moyenne et de la section intérieure. Le produit du débit en m³·s⁻¹ et de la différence de pression en pascals est une puissance en watts.

### QA.1

> [!INDICATION]
> Suivez les flux dans le DRS1. Identifiez l’organe qui change la nature de l’énergie et les grandeurs dont le produit correspond à une puissance de chaque côté.

#### Solution

Le gradateur distribue une puissance électrique à la pompe, qui la convertit en puissance hydraulique. Les cases du DRS1 se complètent par les grandeurs suivantes.

| Liaison à compléter | Nature de l’énergie | Grandeur d’effort | Grandeur de flux |
| --- | --- | --- | --- |
| Modulateur de puissance → pompe | Électrique | Tension $U$ (V) | Intensité $I$ (A) |
| Pompe → échangeur | Hydraulique | Pression $p$ (Pa) | Débit volumique $Q_v$ (m³·s⁻¹) |

> [!METHODE]
> Sur une liaison, le produit effort × flux donne une puissance. Pour la pompe, la puissance hydraulique fournie au fluide se calcule avec la hausse de pression entre l’aspiration et le refoulement, multipliée par le débit.

### QA.2

> [!INDICATION]
> Convertissez le débit en m³·s⁻¹, puis calculez la section circulaire au diamètre intérieur. Le DTS2 relie ensuite débit, vitesse et pression dynamique.

#### Solution

Le débit de $500\,\mathrm{L\cdot h^{-1}}$ vaut environ $1{,}389\times10^{-4}\,\mathrm{m^3\cdot s^{-1}}$. La canalisation de diamètre intérieur 16 mm a pour section $S=\pi d^2/4$.

$$V=\frac{Q_v}{S}$$

$$\boxed{V\simeq 0{,}691\,\mathrm{m\cdot s^{-1}}}$$

$$p_d=\frac{\rho V^2}{2}$$

Avec la masse volumique de l’eau de mer donnée au DTS2, $1\,020\,\mathrm{kg\cdot m^{-3}}$, on trouve **243 Pa** de pression dynamique.

> [!PIEGE]
> Le calcul de la section utilise le rayon intérieur de 8 mm, ou le diamètre de 16 mm avec un facteur 1/4. En utilisant le diamètre comme rayon on sous-estimerait la vitesse, puis la pression dynamique qui dépend de son carré.

### QA.3

> [!INDICATION]
> À diamètre et débit constants, la même pression dynamique sert pour toutes les singularités. Comptez chaque coude dans la somme des coefficients.

> [!INDICATION]
> Convertissez en mCE avec la correspondance donnée au DTS2, en gardant le résultat en pascals pour la suite.

#### Solution

$$\xi_{\mathrm{tot}}=60+80+4\times1{,}5$$

$$\Delta p_{\mathrm{sing}}=\xi_{\mathrm{tot}}p_d$$

$$\boxed{\Delta p_{\mathrm{sing}}\simeq 3{,}55\times10^4\,\mathrm{Pa}}$$

Une colonne d’eau de 1 m correspond à 9 810 Pa selon le DTS2. En divisant la perte de pression en pascals par 9 810, on obtient **environ 3,62 mCE**, soit 3,6 mCE à la précision demandée.

### QA.4

> [!INDICATION]
> Ajoutez à la perte singulière la perte régulière donnée à cette question. Les deux hauteurs de perte doivent être dans la même unité.

> [!INDICATION]
> Pour le calcul de la puissance, utilisez le débit en m³·s⁻¹ et la différence de pression en pascals.

#### Solution

Dans la recirculation du bassin, la pompe compense les pertes singulières et la perte régulière de 1,5 mCE donnée à cette question.

$$H_{\min}=H_{\mathrm{sing}}+H_{\mathrm{reg}}$$

$$\boxed{H_{\min}\simeq 5{,}12\,\mathrm{mCE}}$$

On multiplie la hauteur en mCE par le coefficient de 9 810 Pa/mCE.

$$\boxed{\Delta p_{\min}\simeq 5{,}02\times10^4\,\mathrm{Pa}}$$

$$P_{\mathrm{hyd}}=Q_v\Delta p_{\min}$$

$$\boxed{P_{\mathrm{hyd}}\simeq 6{,}98\,\mathrm{W}}$$

> [!METHODE]
> La cote de 1,50 m du DTS1 décrit la hauteur du bassin. Le calcul adopté concerne la recirculation vers le même bassin et les pertes de charge. Un transfert d’un réservoir à un autre à un niveau libre différent demanderait aussi un terme d’altitude.

### QA.5

> [!INDICATION]
> Retrouvez les deux indications de débit et de hauteur sur la fiche de la pompe. Comparez chacune à la valeur nécessaire au point visé.

#### Solution

Le DTS3 donne une plage de **400 à 1 000 L·h⁻¹**, qui contient le débit demandé de 500 L·h⁻¹, et une **hauteur de refoulement annoncée de 6 m**, supérieure aux 5,1 mCE calculés. Ces deux critères justifient la présélection de la pompe CompactOn 1000. La courbe hauteur-débit permettrait de vérifier les deux critères au même point de fonctionnement.

## Partie B — Vérification des performances électriques (obligatoire)

Les mesures électriques servent à estimer la puissance absorbée et à la comparer à la puissance utile fournie à l’eau. **Rappel de cours** — En monophasé, le produit des valeurs efficaces de tension et de courant donne la puissance apparente. Le facteur de puissance donne la proportion de puissance active, qui est celle à prendre en compte dans le rendement.

### QB.1

> [!INDICATION]
> Cherchez quelle commande permet de modifier l’énergie fournie au moteur à chaque alternance. Pensez aux effets sur le débit de longues coupures d’alimentation.

#### Solution

On choisit le **gradateur à angle de phase**. En faisant varier la durée de conduction à chaque alternance, il module la tension efficace appliquée au moteur de la pompe. Une commande par trains d’ondes alimente le moteur par salves espacées, ce qui peut provoquer des variations de couple et de débit.

### QB.2

> [!INDICATION]
> Filtrez d’abord les références selon le mode de commande. Comparez ensuite leurs caractéristiques d’alimentation et leurs calibres.

> [!INDICATION]
> Convertissez l’intensité mesurée en ampères. Entre deux gradateurs compatibles, comparez les prix.

#### Solution

Le gradateur doit accepter l’alimentation monophasée de 230 V à 50 Hz et fonctionner par angle de phase. Le DTS4 indique une intensité mesurée de 86 mA. Parmi les modèles à angle de phase du DTS5, le calibre 2 A couvre cette intensité et correspond au prix le plus bas. On retient **la référence 008200**, à **230 € HT**.

> [!PIEGE]
> Les 146 V correspondent à la mesure aux bornes du moteur modulé. Le tableau DTS5 indique la tension requise à l’entrée du gradateur, qui reçoit le secteur de 230 V. Les deux tensions sont données à des endroits différents de la chaîne.

### QB.3

> [!INDICATION]
> Calculez la puissance apparente à partir des valeurs efficaces. Utilisez ensuite la définition du facteur de puissance.

> [!INDICATION]
> Dans le triangle des puissances du modèle sinusoïdal, l’apparente est l’hypoténuse. Exprimez le côté réactif à partir de l’apparente et de l’active.

#### Solution

Les mesures du DTS4 donnent $U_{\mathrm{eff}}=146\,\mathrm{V}$, $I_{\mathrm{eff}}=0{,}086\,\mathrm{A}$ et un facteur de puissance de 0,74.

$$S=U_{\mathrm{eff}}I_{\mathrm{eff}}$$

$$\boxed{S\simeq 12{,}56\,\mathrm{VA}}$$

$$P=S\,\mathrm{PF}$$

$$\boxed{P\simeq 9{,}29\,\mathrm{W}}$$

Dans le modèle sinusoïdal du triangle des puissances, la valeur de la puissance réactive pour le moteur supposé inductif est positive.

$$Q=\sqrt{S^2-P^2}$$

$$\boxed{Q\simeq 8{,}45\,\mathrm{var}}$$

Avec des formes d’onde déformées par le gradateur, le dernier calcul donne la puissance non active totale. La puissance réactive proprement dite demanderait une mesure complémentaire.

> [!METHODE]
> Les unités distinguent $P$ en W, $S$ en VA et $Q$ en var dans le modèle sinusoïdal. Un gradateur à angle de phase découpe la tension. On conserve la définition du facteur de puissance comme rapport de l’active à l’apparente pour des valeurs efficaces mesurées sur la même durée.

### QB.4

> [!INDICATION]
> Repérez la puissance utile hydraulique de l’essai et la puissance électrique qui alimente réellement la conversion. Formez leur rapport dans le bon sens.

#### Solution

La pompe fournit 7 W hydrauliques au point d’essai. Le rendement rapporte cette puissance à la puissance électrique active absorbée.

$$\eta_{\mathrm{pompe}}=\frac{P_{\mathrm{hyd}}}{P}$$

$$\boxed{\eta_{\mathrm{pompe}}\simeq 75\,\%}$$

> [!PIEGE]
> Le rendement de cet essai utilise la puissance active de 9,29 W issue des mesures. Les 15 W du DTS3 sont la puissance électrique annoncée sur la fiche de la pompe. Le rendement varie avec le point de fonctionnement.

### QB.5

> [!INDICATION]
> Comparez le rendement au seuil fixé dans le cahier des charges du travail demandé. Précisez à quel fonctionnement s’applique la comparaison.

#### Solution

**Le rendement mesuré, voisin de 75 %, dépasse le minimum de 60 %.** Le critère de rendement est satisfait dans les conditions de l’essai.

## Partie C — Vérification des performances de régulation (choix 2)

L’asservissement ajuste la commande de la pompe à partir d’une mesure du débit. **Rappel de cours** — Une boucle à retour négatif soustrait la mesure adaptée à la consigne adaptée. L’erreur statique est l’écart restant entre la consigne et la sortie lorsque la réponse s’est stabilisée.

### QC.1

> [!INDICATION]
> Le gain du débitmètre fait passer d’un débit à une tension. Divisez la variation de la grandeur de sortie par celle de la grandeur d’entrée.

#### Solution

Le capteur délivre une tension de 0 à 5 V pour une plage de 0 à 750 L·h⁻¹. Son gain est le rapport de ces étendues.

$$K_d=\frac{\Delta U}{\Delta Q_v}$$

$$\boxed{K_d\simeq 6{,}67\times10^{-3}\,\mathrm{V/(L\cdot h^{-1})}}$$

> [!METHODE]
> La réponse du capteur est modélisée par $U_d=K_dQ_v$. Si le débit est exprimé en L·h⁻¹, l’unité du gain est le volt par L·h⁻¹. En choisissant une autre unité de débit, il faut recalculer la valeur numérique du gain.

### QC.2

> [!INDICATION]
> Suivez les noms des signaux sur le DRS2 pour placer les blocs. La mesure du débit revient au comparateur par son entrée négative.

> [!INDICATION]
> Interrogez-vous sur l’unité des deux entrées du comparateur. Déterminez le gain qui transforme la consigne dans la même échelle que la mesure.

#### Solution

Dans le DRS2, placer **Correcteur → Gradateur → Pompe → Circuit hydraulique** dans les cases de la chaîne directe, en suivant les flèches à partir de la sortie du comparateur. Placer **Débitmètre** sur le retour vers son entrée négative. Le correcteur a le gain déjà inscrit de 2.

Inscrire dans les trois cases numériques la consigne de **500 L·h⁻¹**, le gain du débitmètre de **0,00667 V/(L·h⁻¹)** et **le même gain pour l’adaptation de consigne**. Le comparateur reçoit ainsi en entrée positive la tension équivalente à la consigne.

$$U_{\mathrm{cons}}=K_dQ_{\mathrm{cons}}$$

$$\boxed{U_{\mathrm{cons}}\simeq 3{,}33\,\mathrm{V}}$$

> [!METHODE]
> Avec la même échelle pour la référence et la mesure, l’erreur électrique vérifie $e_U=K_d(Q_{\mathrm{cons}}-Q_v)$. Elle s’annule lorsque le débit réel atteint le débit de consigne. Le correcteur agit en aval du comparateur, sur cet écart.

### QC.3

> [!INDICATION]
> Lisez le plateau de la courbe de débit sur l’ordonnée du DTS7 lorsqu’elle est stabilisée.

> [!INDICATION]
> Utilisez la consigne comme référence du pourcentage d’erreur. Vous pouvez aussi construire la bande des débits admissibles.

#### Solution

Le plateau du débit simulé sur le DTS7 se situe vers **435 L·h⁻¹**. L’écart avec la consigne de 500 L·h⁻¹ se mesure en régime établi.

$$\varepsilon_{\mathrm{stat}}=Q_{\mathrm{cons}}-Q_{\infty}$$

$$\boxed{\varepsilon_{\mathrm{stat}}\simeq 65\,\mathrm{L\cdot h^{-1}}}$$

$$\varepsilon_{\mathrm{rel}}=\frac{|\varepsilon_{\mathrm{stat}}|}{Q_{\mathrm{cons}}}$$

$$\boxed{\varepsilon_{\mathrm{rel}}\simeq 13\,\%}$$

La tolérance de 10 % autorise un écart de 50 L·h⁻¹. Le débit simulé est inférieur à **450 L·h⁻¹**, borne basse admissible. **L’erreur dépasse la tolérance du cahier des charges.**

> [!PIEGE]
> Le retard au démarrage et le temps de montée décrivent le transitoire. Pour l’erreur statique, lisez uniquement l’écart vertical sur la partie stabilisée de la réponse.

### QC.4

> [!INDICATION]
> Cherchez une action du correcteur qui continue d’ajuster la commande tant qu’un petit écart de débit persiste.

#### Solution

On peut **remplacer le correcteur proportionnel par un correcteur proportionnel-intégral**. L’intégrale accumule l’erreur de débit et ajuste la commande jusqu’à la résorber en régime permanent, si la boucle est stable et que la pompe dispose d’une marge de commande. Le réglage du correcteur doit être validé sur un essai de démarrage.

> [!METHODE]
> Le terme intégral peut maintenir une commande non nulle avec une erreur devenue nulle. Après modification, on contrôle la stabilité, le comportement au démarrage et la capacité de la pompe à atteindre le débit prescrit.

### QC.5

> [!INDICATION]
> Rapprochez le résultat de rendement de la partie B et la précision de la régulation en régime établi. Justifiez le verdict pour chaque exigence mesurée ou simulée.

#### Solution

La pompe assure une circulation en régime établi et son rendement dépasse 60 % lors de l’essai. Avec le correcteur proportionnel de gain 2, la simulation donne un débit inférieur à la limite de 450 L·h⁻¹ (écart maximal de 10 %). **Le débit stabilisé est hors tolérance au réglage actuel.** Une régulation corrigée doit être vérifiée au débit demandé.

## Bilan

- Pour comparer des matériaux, indiquez la fonction étudiée, la durée et l’indicateur avant de lire les graduations. Un pourcentage rapporté à un total et un rapport entre deux variantes répondent à des questions différentes.
- Pour le chauffage, partez de la coupe et remontez de l’épaisseur à la résistance, au coefficient de transmission, puis à une puissance. Pour passer à l’énergie, utilisez le temps de chauffe dans l’unité compatible avec la puissance.
- Pour le photovoltaïque, distinguez la période et la surface auxquelles le chiffre d’irradiation se rapporte. Appliquez ensuite le rendement et comparez la production électrique à la cible annuelle. Une faible marge rend les hypothèses déterminantes.
- Pour l’adressage, repérez le réseau, la diffusion et les interfaces déjà équipées. Le comptage des adresses autorisées se contrôle de deux manières, par les plages libres ou par soustraction.
- Pour l’aquarium, gardez au brouillon les unités de passage entre circulation d’eau et consommation électrique. Comparez séparément le débit, la perte de charge, le rendement au point d’essai et la précision après stabilisation.

Les Q2.6 à Q2.8 se prêtent à un entraînement sur les changements d’unités et le bilan énergétique. Les Q A.2 à A.4 reprennent la même logique en hydraulique. Les Q C.2 et C.3 permettent de relier un schéma de boucle à la vérification d’une exigence sur la courbe de débit.
