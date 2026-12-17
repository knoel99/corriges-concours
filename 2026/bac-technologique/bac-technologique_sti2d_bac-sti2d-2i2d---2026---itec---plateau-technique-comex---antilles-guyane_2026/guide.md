# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - ITEC - Plateau technique COMEX - Antilles Guyane 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/794439e3651e73766d65481622baa08cc5675200#diff-058759ca3fde59dde664d185b420afeaade1837ad9313ef836233021895f11d7) |

## Présentation du sujet

L’épreuve dure 3 h 30. La partie commune (14 points, 2 h 30 indicatives) étudie quatre équipements du plateau technique de la COMEX à Marseille. Elle mobilise le calcul d’énergie et d’émissions, le débit de données, la flexion du rail de levage et la pression moyenne exercée sur un radier. La partie spécifique ITEC (6 points, 1 h indicative) vérifie les hublots d’un caisson hyperbare et les rampes de son chariot brancard. Elle mobilise la lecture d’un abaque, le calcul de forces et le choix de matériau.

Les deux parties sont indépendantes et se traitent sur des copies séparées. Les volumes, les conversions de tailles de fichiers et les poids sont des points d’entrée rapides. Les comparaisons de conformité demandent davantage d’attention aux données reprises d’un document ou fixées pour la suite. Gardez du temps pour reporter les résultats sur le DR1 et le DR2, puis pour effectuer le tracé sur le DRS1. Tous les documents réponses, même vierges, doivent être rendus et numérotés.

## Partie commune — Plateau technique d’essais et d’entraînement de la Compagnie Maritime d’Expertises (COMEX)

Les quatre études partent du même site, avec leurs propres hypothèses. Le diagramme DT1 donne les exigences, tandis que les tableaux et simulations fournissent les données pour les vérifier.

## Partie 1 — Quelle est la meilleure solution pour valoriser l’eau des petits bassins ?

On compare deux solutions sur un an et pour un bassin. Pour le pompage, l’énergie en kWh est le produit de la puissance en kW par le temps de marche en heures. Le bilan de CO₂ tient compte du facteur d’émission propre à chaque mois.

### Q1.1

> [!INDICATION]
> Relevez dans le DT1 les dimensions en plan d’un petit bassin. Quelle hauteur intervient dans le volume réellement occupé par l’eau ?

#### Solution

Le DT1 donne une longueur $L$ de 8 m et une largeur $\ell$ de 4 m. La hauteur d’eau $h$ est de 3,75 m.

$$V=L\ell h$$

$$V=(8\times4\times3{,}75)\ \mathrm{m^3}$$

$$\boxed{V=120\ \mathrm{m^3}}$$

> [!PIEGE]
> Utilisez la hauteur d’eau de 3,75 m dans le produit. La profondeur de 4 m indiquée dans le DT1 décrit la cuve. Le comptage des deux bassins intervient uniquement dans un bilan qui porte sur les deux.

### Q1.2

> [!INDICATION]
> Calculez le coût dans l’unité de facturation, puis convertissez le volume dans l’unité du facteur d’émission.

> [!INDICATION]
> Passez du remplissage à l’année à l’aide du nombre d’essais indiqué pour un bassin.

#### Solution

Pour un remplissage, le coût $C$ se calcule avec le prix volumique $p_{\text{eau}}$.

$$C=Vp_{\text{eau}}$$

$$C=(120\times4{,}43)\ \text{euros}$$

Le volume de $120\ \mathrm{m^3}$ correspond à $120\,000\ \mathrm{L}$. Avec $a=0{,}13\ \mathrm{g\cdot L^{-1}}$, la masse de dioxyde de carbone émise vaut

$$m_{\mathrm{CO_2}}=aV_{\text{en litres}}$$

$$m_{\mathrm{CO_2}}=\frac{0{,}13\times120\,000}{1\,000}\ \mathrm{kg}$$

**Un remplissage coûte 531,60 € et émet 15,6 kg de CO₂.** À raison de deux remplissages par an, le coût annuel d’un bassin est de **1 063,20 €** et ses émissions sont de **31,2 kg de CO₂**.

> [!METHODE]
> La conversion des litres et des grammes donne aussi un facteur de 0,13 kg de CO₂ par m³. L’utiliser fournit un contrôle direct de l’ordre de grandeur.

### Q1.3

> [!INDICATION]
> Pour chaque mois, repérez dans le DT3 la ligne dont l’intervalle contient la température du DT2.

#### Solution

En appliquant les plages du DT3 aux températures du DT2, on complète la colonne du DR1 comme suit.

| Nombre de cycles par jour | Mois |
| ---: | --- |
| **1** | Janvier, février, mars |
| **2** | Avril, mai, juin, octobre, novembre, décembre |
| **3** | Juillet, août, septembre |

En avril, la température de 14,2 °C appartient à la plage de 14,1 à 20 °C, ce qui donne deux cycles quotidiens. En septembre, 21,6 °C appartient à la plage de 20,1 à 24 °C, ce qui donne trois cycles quotidiens.

### Q1.4

> [!INDICATION]
> Relevez la puissance au bon endroit dans le DT1. Déterminez ensuite le temps total de fonctionnement de la pompe sur un mois.

#### Solution

La puissance de la pompe indiquée dans le DT1 est **1,5 kW**. Avec $n_m$ cycles par jour au mois $m$, la pompe fonctionne pendant $n_m\,t_{\text{cycle}}\,N_{\text{jours}}$ sur le mois.

$$E_m=P\,n_m\,t_{\text{cycle}}\,N_{\text{jours}}$$

$$E_m=1{,}5\times n_m\times4\times30\ \mathrm{kW\cdot h}$$

| Énergie mensuelle (kWh) | Mois |
| ---: | --- |
| **180** | Janvier, février, mars |
| **360** | Avril, mai, juin, octobre, novembre, décembre |
| **540** | Juillet, août, septembre |

Par exemple, un mois à deux cycles journaliers représente 8 h de marche par jour, soit 240 h de marche sur 30 jours. La consommation est de 360 kWh, comme le confirme la case préremplie de juin.

### Q1.5

> [!INDICATION]
> Faites la liste des mois qui restent après avoir barré les six mois déjà comptés dans la valeur donnée par l’énoncé.

#### Solution

L’énoncé donne 2 160 kWh pour six mois. Les mois à ajouter sont mars, mai, juin, août, octobre et décembre.

$$E_{\text{autres mois}}=(180+360+360+540+360+360)\ \mathrm{kW\cdot h}$$

$$E_{\text{an}}=E_{\text{mois donnés}}+E_{\text{autres mois}}$$

$$\boxed{E_{\text{an}}=4\,320\ \mathrm{kW\cdot h}}$$

> [!METHODE]
> On peut vérifier ce total en additionnant les douze nombres de cycles journaliers. Leur somme vaut 24 et chaque unité de cette somme correspond à 180 kWh sur un mois.

### Q1.6

> [!INDICATION]
> Relevez la consommation annuelle retenue dans le texte qui précède la question. Quels postes de dépense faut-il additionner ?

#### Solution

Avec les $4\,500\ \mathrm{kW\cdot h}$ imposés pour le calcul du coût et un tarif de 0,20 € par kWh, le coût d’électricité est

$$C_{\text{pompe}}=E_{\text{annuelle retenue}}\,p_{\mathrm{kWh}}$$

$$\boxed{C_{\text{pompe}}=900\ \text{euros}}$$

En ajoutant les produits de traitement à 750 € par an, on obtient

$$C_{\text{traitement}}=C_{\text{pompe}}+C_{\text{produits}}$$

$$\boxed{C_{\text{traitement}}=1\,650\ \text{euros par an et par bassin}}$$

> [!PIEGE]
> L’énoncé fixe ici 4 500 kWh pour chiffrer la facture. Le total de 4 320 kWh obtenu à partir du tableau sert au bilan fondé sur les consommations mensuelles.

### Q1.7

> [!INDICATION]
> Associez à chaque ligne du DR1 l’énergie du mois et le facteur correspondant du DT4. Convertissez en kilogrammes après avoir additionné les émissions.

#### Solution

Pour chaque mois du DR1, la masse $m_m$ émise en grammes est le produit de son énergie consommée $E_m$ par le facteur d’émission $a_m$ du DT4.

$$m_m=E_m a_m$$

| Mois | Cycles par jour | Énergie (kWh) | Facteur (g de CO₂/kWh) | Émissions (g de CO₂) |
| --- | ---: | ---: | ---: | ---: |
| Janvier | 1 | 180 | 14 | 2 520 |
| Février | 1 | 180 | 12 | 2 160 |
| Mars | 1 | 180 | 11 | 1 980 |
| Avril | 2 | 360 | 9 | 3 240 |
| Mai | 2 | 360 | 7 | 2 520 |
| Juin | 2 | 360 | 11 | **3 960** |
| Juillet | 3 | 540 | 13 | 7 020 |
| Août | 3 | 540 | 16 | 8 640 |
| Septembre | 3 | 540 | 12 | 6 480 |
| Octobre | 2 | 360 | 12 | **4 320** |
| Novembre | 2 | 360 | 16 | 5 760 |
| Décembre | 2 | 360 | 13 | 4 680 |

La somme des valeurs mensuelles est de 53 280 g de CO₂, soit **53,28 kg de CO₂ par an et par bassin**.

Les deux cases d’émissions à compléter correspondent à juin et à octobre. Leurs énergies mensuelles sont identiques et leurs facteurs d’émission diffèrent.

$$m_{\text{juin}}=(360\times11)\ \mathrm g$$

$$m_{\text{octobre}}=(360\times12)\ \mathrm g$$

> [!METHODE]
> Les émissions se calculent mois par mois. Un total annuel multiplié par un seul facteur donnerait le même résultat avec une moyenne pondérée par la consommation.

### Q1.8

> [!INDICATION]
> Placez les deux solutions sur la même période et le même périmètre. Appuyez votre choix sur les critères chiffrés et sur la destination de l’eau prévue au DT1.

#### Solution

| Solution | Coût annuel par bassin | Émissions annuelles par bassin |
| --- | ---: | ---: |
| Renouvellement et réemploi de l’eau | 1 063,20 € | 31,2 kg de CO₂ |
| Recirculation et traitement | 1 650 € | 53,28 kg de CO₂ |

**Le renouvellement après chaque essai est plus économique et émet moins de CO₂ dans le bilan demandé.** Il mobilise 240 m³ d’eau du robinet par an et par bassin. Le DT1 prévoit le réemploi de l’eau vidangée dans une citerne destinée à la lutte contre les incendies.

L’écart en faveur du renouvellement atteint 586,80 € et 22,08 kg de CO₂ sur l’année pour un bassin. Le jugement environnemental porte sur les émissions chiffrées et sur le réemploi prévu. La quantité d’eau du robinet renouvelée reste un indicateur distinct.

## Partie 2 — La caméra mise à disposition est-elle adaptée pour réaliser des séquences vidéo à haute vitesse ?

Un débit compte la quantité de données produites par seconde. Il augmente avec le nombre de pixels par image, la profondeur de couleur et la cadence. Le stockage dépend aussi de la durée pendant laquelle ce flux est enregistré.

### Q2.1

> [!INDICATION]
> Multipliez les dimensions de l’image puis trouvez le nombre de bits nécessaire pour coder un pixel dans les trois couleurs.

> [!INDICATION]
> Pour chaque ligne du DR2, calculez la quantité de données d’une image et multipliez-la par la cadence de cette ligne.

#### Solution

Pour les trois couleurs, chaque pixel est codé sur $b=3\times12$ bits, soit 36 bits. Pour une image de $H$ pixels par $V$ pixels et une cadence de $f$ images par seconde, on obtient

$$D=H\,V\,b\,f$$

Le DR2 complété est le suivant.

| Résolution | Pixels par image | Images par seconde | Bits par pixel | Débit (bit/s) |
| --- | ---: | ---: | ---: | ---: |
| $2560\times1600$ | 4 096 000 | 800 | 36 | **117 964 800 000** |
| $1920\times1080$ | 2 073 600 | 1 540 | 36 | 114 960 384 000 |
| $1280\times720$ | 921 600 | 3 270 | 36 | **108 490 752 000** |
| $640\times480$ | 307 200 | 8 430 | 36 | 93 229 056 000 |

Pour vérifier la première ligne, on peut écrire directement le produit des dimensions, du codage et de la cadence.

$$D_{2\,560\times1\,600}=(2\,560\times1\,600\times36\times800)\ \mathrm{bit\cdot s^{-1}}$$

### Q2.2

> [!INDICATION]
> Comparez les débits calculés dans les quatre modes. Quel facteur relie le bit au gigabit ?

#### Solution

Le maximum correspond au mode **2 560 × 1 600 à 800 images par seconde**. En divisant le débit en bit/s par $10^9$, on obtient

$$\boxed{D_{\max}\simeq118\ \mathrm{Gbit\cdot s^{-1}}}$$

> [!PIEGE]
> Le mode à 8 430 images par seconde a le moins de pixels par image. Seul le produit de la cadence par les données de chaque image permet de classer les débits.

### Q2.3

> [!INDICATION]
> Reliez le débit et la durée à une quantité totale de données. Pensez à la définition d’un octet pour la seconde unité.

#### Solution

La taille brute $T_{\text{brut}}$ s’obtient en multipliant le débit retenu $D$ par la durée $\Delta t$.

$$T_{\text{brut}}=D\Delta t$$

$$\boxed{T_{\text{brut}}=885\ \mathrm{Gbit}}$$

Un octet contenant 8 bits, la division par 8 donne

$$\boxed{T_{\text{brut}}=110{,}625\ \mathrm{Go}}$$

> [!METHODE]
> Le préfixe giga signifie $10^9$ pour les bits comme pour les octets dans ce calcul. Le changement d’unité revient à diviser par 8.

### Q2.4

> [!INDICATION]
> Prenez la capacité du DT5 comme taille limite du fichier comprimé.

> [!INDICATION]
> Pour exprimer une diminution relative, rapportez la taille qu’il faut retirer à la taille de départ.

#### Solution

Le DT5 indique une capacité maximale de 72 Go. En notant $r_{\min}$ la diminution relative de taille exigée et $T_{\text{RAM}}$ la capacité de la mémoire,

$$r_{\min}=\frac{T_{\text{brut}}-T_{\text{RAM}}}{T_{\text{brut}}}$$

$$\boxed{r_{\min}\simeq34{,}9\,\%}$$

La fraction maximale de la taille brute que l’on peut conserver vaut $72/110{,}625$, soit environ **65,1 %**. Le facteur minimal de compression (taille brute divisée par la taille comprimée) vaut $110{,}625/72$, soit environ **1,54**.

Il faut retirer au minimum 38,625 Go au fichier initial. Une réduction de 35 % donne un fichier d’environ 71,91 Go, qui tient dans les 72 Go disponibles. La diminution de taille, la part de taille restante et le quotient taille brute sur taille comprimée expriment la même contrainte avec des conventions différentes.

### Q2.5

> [!INDICATION]
> Vérifiez d’abord les caractéristiques de la prise de vue dans les deux documents. Comparez ensuite la diminution de taille nécessaire à celle qu’autorise le DT1.

#### Solution

Le DT5 confirme le mode couleur 2 560 × 1 600 à 800 images par seconde, avec 12 bits par couleur. Pour 7,5 s, la diminution de taille nécessaire est d’environ 35 %, sous le plafond de 60 % donné par le DT1 avec cette convention. Le DT5 annonce cette durée à la résolution maximale avec la RAM maximale. **La Phantom VEO-E 340L est adaptée à l’enregistrement demandé avec une compression suffisante.**

> [!METHODE]
> Le débit de 118 Gbit/s correspond aux images brutes, avant la compression nécessaire au stockage en RAM. Le DT5 indique un débit Ethernet pour le contrôle et le téléchargement des fichiers enregistrés.

## Partie 3 — Le pont roulant respecte-t-il la norme NF EN 15011 ?

L’étude suit les charges jusqu’au rail, puis vérifie sa déformation entre les appuis. La masse s’exprime en kilogrammes, le poids en newtons et la flèche en millimètres. Les masses d’essai fixées par l’énoncé servent aux questions qui suivent leur introduction.

### Q3.1

> [!INDICATION]
> Repérez dans le DT1 le bloc qui correspond au pont roulant. Relevez les besoins de levage et les exigences qui encadrent la mise en conformité.

#### Solution

Le DT1 demande au pont roulant d’avoir une **capacité nominale de 5 tonnes** et de **permettre le levage et le déplacement de l’équipement spécifique de 4 800 kg**. La mise en conformité doit prendre en compte les prescriptions de résistance et de stabilité de la norme citée dans le sujet.

### Q3.2

> [!INDICATION]
> Mettez la capacité nominale et les masses suspendues retenues dans la même unité. Identifiez le périmètre précis du calcul demandé.

#### Solution

La capacité nominale de 5 tonnes vaut 5 000 kg. En comptant la charge utile et les élingues, la masse suspendue est

$$m_{\text{suspendue}}=m_{\text{charge utile}}+m_{\text{élingues}}$$

$$m_{\text{suspendue}}=4\,820\ \mathrm{kg}$$

**La masse est compatible avec la capacité nominale**, avec une marge de 180 kg avant prise en compte du crochet et du câble.

> [!PIEGE]
> Gardez le même périmètre lors de l’addition. Ici, la vérification est limitée à la charge utile et aux élingues. Le chariot intervient ensuite dans la masse totale sur le rail.

### Q3.3

> [!INDICATION]
> La masse linéique indique une masse pour un mètre. Comment l’utiliser pour le câble entier ?

#### Solution

La masse du câble est le produit de sa masse linéique $\lambda$ par sa longueur $L_c$.

$$m_{\text{câble}}=\lambda L_c$$

$$\boxed{m_{\text{câble}}=16\ \mathrm{kg}}$$

Cette valeur correspond à $0{,}8\ \mathrm{kg\cdot m^{-1}}$ sur 20 m.

### Q3.4

> [!INDICATION]
> Dans le DT6, comparez les charges maximales d’utilisation à la charge à lever. Lisez la désignation et la masse sur la même ligne.

#### Solution

Dans le DT6, la première charge maximale d’utilisation au moins égale à 4 800 kg vaut 5 300 kg. Le crochet compatible de plus petite CMU porte la **désignation 13-8**. Sa masse est **4,8 kg**.

Le modèle de 3 150 kg est insuffisant. Le modèle de 8 000 kg passe aussi le seuil de charge, et le 13-8 est le plus petit modèle compatible dans le tableau.

### Q3.5

> [!INDICATION]
> Repérez la grandeur à laquelle s’applique le coefficient d’épreuve. Ajoutez ensuite les masses des deux accessoires visés par la question.

#### Solution

La condition sur la masse d’essai est

$$C_{\mathrm{ES}}>1{,}25m_{\mathrm N}+m_{\text{crochet}}+m_{\text{câble}}$$

Le seuil correspondant est

$$m_{\text{seuil}}=(1{,}25\times5\,000+4{,}8+16)\ \mathrm{kg}$$

$$\boxed{C_{\mathrm{ES}}>6\,270{,}8\ \mathrm{kg}}$$

La masse d’essai de **6 300 kg** fixée pour la suite satisfait cette condition.

Le terme majoré représente 6 250 kg. Le câble et le crochet ajoutent 20,8 kg au seuil de l’essai.

### Q3.6

> [!INDICATION]
> Additionnez les masses supportées par le rail, puis transformez la masse totale en force à l’aide de $g$.

#### Solution

Le rail supporte la masse d’essai et celle du chariot.

$$C_{\mathrm T}=m_{\text{chariot}}+C_{\mathrm{ES}}$$

$$\boxed{C_{\mathrm T}=6\,450\ \mathrm{kg}}$$

Son poids a pour intensité

$$P_{\mathrm T}=C_{\mathrm T}g$$

$$\boxed{P_{\mathrm T}=63\,274{,}5\ \mathrm N}$$

> [!METHODE]
> Le résultat en newtons vaut aussi environ 63,3 kN. Le DT8 utilise son propre cas de charge de 200 kN pour les simulations de flèche.

### Q3.7

> [!INDICATION]
> Comparez la direction de la charge avec l’axe du rail. Observez la forme que prend la poutre entre les appuis dans le DT8.

#### Solution

Le rail est assimilé à une poutre horizontale sur appuis (DT7). L’effort ponctuel de 200 kN est vertical, donc transversal à la poutre. La déformée du DT8 se courbe entre les appuis. **La sollicitation principale est la flexion.**

### Q3.8

> [!INDICATION]
> Repérez la simulation de la quatrième portée. Lisez l’extrémité de l’échelle qui correspond au déplacement le plus important.

#### Solution

La borne supérieure de l’échelle des déplacements de la simulation de la portée 4 (DT8) indique $5{,}966\times10^0\ \mathrm{mm}$.

$$\boxed{f_4=5{,}966\ \mathrm{mm}}$$

La légende « URES (mm) » donne l’unité de déplacement. Pour ce cas de charge, sa borne maximale est en haut de l’échelle, au niveau de la zone la plus déformée.

### Q3.9

> [!INDICATION]
> Relevez les deux longueurs du DT7. Employez pour les dénominateurs les déplacements fixés en tête de question.

> [!INDICATION]
> À longueur identique, comment le rapport $L/f$ varie-t-il lorsque la flèche diminue ?

#### Solution

Pour le rapport $I_{\mathrm s}=L/f$, on utilise les déplacements imposés de 5 mm et 6 mm. Les longueurs des portées 1 et 4 lues dans le DT7 sont respectivement de 6 496 mm et 6 275 mm.

$$I_{\mathrm{s1}}=\frac{6\,496}{5}$$

$$I_{\mathrm{s4}}=\frac{6\,275}{6}$$

On trouve **1 299,2 pour la portée 1 et 1 045,8 pour la portée 4**. Les deux indices dépassent la borne supérieure de la plage recommandée $750<I_{\mathrm s}<1\,000$. Leur faible flèche favorise le positionnement précis de la charge. Au regard du critère de l’étude, **le rail est surdimensionné sur les deux portées**.

À longueur de portée donnée, une flèche plus petite produit un indice plus élevé. À titre de vérification, pour un indice de 1 000, la portée 4 aurait une flèche de 6,275 mm. La valeur de 6 mm explique donc un indice supérieur à 1 000.

> [!PIEGE]
> Les valeurs précises simulées de Q3.8 et les valeurs arrondies imposées pour Q3.9 interviennent à des étapes différentes. L’indice de rigidité est sans unité puisque les deux longueurs sont en millimètres.

## Partie 4 — Quelle épaisseur de radier faut-il choisir pour assurer la stabilité structurelle des petits bassins ?

Le radier répartit la charge sur une surface. On calcule d’abord le poids de l’eau, puis la pression moyenne pour choisir l’épaisseur dans un tableau qui tient compte du type de sol.

### Q4.1

> [!INDICATION]
> Passez de tonnes en kilogrammes avant d’appliquer la relation du poids. Convertissez ensuite la force obtenue en kilonewtons.

#### Solution

La masse d’eau de 158 tonnes vaut 158 000 kg. Le poids de cette eau est

$$P_{\text{eau}}=m_{\text{eau}}g$$

$$P_{\text{eau}}=(158\,000\times9{,}81)\ \mathrm N$$

$$\boxed{P_{\text{eau}}\simeq1\,550\ \mathrm{kN}}$$

### Q4.2

> [!INDICATION]
> Quelle surface reçoit la charge ? Rapportez la force normale donnée par l’énoncé à cette surface.

#### Solution

La pression moyenne s’obtient en rapportant la charge normale $N$ à la surface $S$.

$$p=\frac{N}{S}$$

$$\boxed{p=38{,}75\ \mathrm{kPa}}$$

Le quotient $1\,550/40$ s’exprime en $\mathrm{kN\cdot m^{-2}}$, unité équivalente au kPa.

### Q4.3

> [!INDICATION]
> Trouvez dans le DT9 la colonne qui contient votre pression, puis croisez-la avec la ligne du type de sol.

#### Solution

La pression de $38{,}75\ \mathrm{kN\cdot m^{-2}}$ appartient à la tranche $35<p\leq60$ en $\mathrm{kN\cdot m^{-2}}$. Dans le DT9, à la ligne « Rocailleux » et dans cette colonne, l’épaisseur requise est de **45 cm de béton armé**.

### Q4.4

> [!INDICATION]
> Comparez l’épaisseur du DT1 au seuil trouvé dans le DT9. Que permet de conclure l’identité structurelle des deux bassins ?

#### Solution

Le DT1 indique 47 cm d’épaisseur. Cette valeur dépasse les 45 cm requis. **Le radier de 47 cm assure la stabilité des deux petits bassins identiques selon le critère du DT9 et les hypothèses de charge de l’étude.**

> [!METHODE]
> Une lecture de tableau donne une épaisseur minimale pour un type de sol et un chargement. La conclusion compare cette épaisseur à celle du projet et reste valable dans ces conditions.

## Partie spécifique — Caisson thérapeutique hyperbare

L’étude du caisson concerne deux fonctions mécaniques. Les hublots permettent l’observation sous pression, tandis que les rampes assurent le passage du chariot jusqu’au support intérieur.

## Partie A — Les hublots du caisson résistent-ils à la pression lors de la phase d’essais ?

Pour un hublot en disque, le diamètre extérieur de la vitre et le diamètre libre de la fenêtre correspondent à deux dimensions distinctes. Les rapports géométriques servent à contrôler les seuils et à lire la courbe de pression critique.

### QA.1

> [!INDICATION]
> Dans le DTS1, repérez la relation contenant la pression de service et isolez la pression maximale admissible.

> [!INDICATION]
> Enchaînez avec la relation de la pression d’essai en conservant les chiffres du calcul intermédiaire.

#### Solution

Le tableau du DTS1 permet d’exprimer la pression maximale admissible en fonction de la pression de service maximale.

$$P_{\mathrm{MA}}=\frac{P_{\mathrm S}}{0{,}91}$$

$$\boxed{P_{\mathrm{MA}}\simeq6{,}59\ \mathrm{bar}}$$

La pression d’essai s’en déduit en conservant la valeur non arrondie du quotient précédent.

$$P_{\mathrm N}=1{,}43P_{\mathrm{MA}}$$

$$\boxed{P_{\mathrm N}\simeq9{,}43\ \mathrm{bar}}$$

> [!METHODE]
> Vérifiez l’ordre des pressions dans le modèle. La pression de service est inférieure à la pression maximale admissible et la pression d’essai est la plus élevée.

### QA.2

> [!INDICATION]
> Cherchez dans le DTS1 le paragraphe consacré aux hublots d’observation et repérez l’exigence qui concerne la matière de la vitre.

#### Solution

D’après le paragraphe 4.2.12 du DTS1, **le verre est interdit**. **L’acrylique (PMMA) conforme aux spécifications ASME PVHO** est un matériau approprié pour la vitre.

### QA.3

> [!INDICATION]
> Situez la corde torique sur la coupe. Quel passage de fluide son contact avec les deux pièces permet-il de bloquer ?

#### Solution

La corde torique est comprimée entre la vitre et le cerclage. Elle obture le jeu à leur interface et **assure l’étanchéité à l’air du hublot**, ce qui permet de maintenir la pression du caisson.

### QA.4

> [!INDICATION]
> Associez la forme de la vitre à la figure du DTS2. Identifiez le diamètre à placer au dénominateur du rapport d’épaisseur.

#### Solution

Pour une vitre en disque plat, le DTS2 donne un rapport minimal $t/D_0$ de **0,08**.

$$\frac{t}{D_0}=\frac{34}{250}$$

$$\boxed{\frac{t}{D_0}=0{,}136}$$

Le rapport dépasse 0,08. L’épaisseur de 34 mm dépasse aussi le minimum de 12,5 mm indiqué dans le DTS2. **La géométrie respecte les deux seuils d’épaisseur du disque plat.**

Pour cette vitre de diamètre extérieur 250 mm, le seuil sur le rapport exige au moins 20 mm. C’est le seuil le plus exigeant des deux vérifications du DTS2.

### QA.5

> [!INDICATION]
> Utilisez le diamètre extérieur de la vitre et le diamètre de la fenêtre dans l’ordre indiqué. Vérifiez si la condition d’emploi de la courbe inclut sa borne.

#### Solution

$$\frac{D_0}{D_f}=\frac{250}{200}$$

$$\boxed{\frac{D_0}{D_f}=1{,}25}$$

La condition de l’abaque du DTS3 est $D_0/D_f\geq1{,}25$. **La valeur à la borne autorise son utilisation.**

> [!PIEGE]
> Le diamètre $D_0$ correspond à toute la vitre. Le diamètre $D_f$ est celui de la fenêtre libre. Le rapport de la question A.5 contrôle la validité de la courbe, tandis que celui de la question A.6 sert d’abscisse.

### QA.6

> [!INDICATION]
> Calculez l’abscisse à l’aide de l’épaisseur et du diamètre de la fenêtre.

> [!INDICATION]
> Depuis le point de la courbe, reportez-vous à l’échelle de pression demandée. Le graphique comporte deux unités.

#### Solution

$$\frac{t}{D_f}=\frac{34}{200}$$

$$\boxed{\frac{t}{D_f}=0{,}17}$$

On projette cette abscisse sur la courbe du DTS3, puis on lit l’ordonnée sur l’échelle en MPa. La pression critique lue est **d’environ 5,9 MPa**. L’énoncé fixe 5,8 MPa pour les calculs suivants.

Sur l’abaque, 0,17 se trouve entre les repères 0,16 et 0,20. L’intersection se lit sur l’échelle en MPa à gauche du graphe réorienté, près de la graduation 6 MPa.

### QA.7

> [!INDICATION]
> Isolez $P$ dans la relation comportant le coefficient $\mathrm{CF}$. Convertissez la pression dans l’unité de la pression d’essai fixée pour cette comparaison.

#### Solution

Avec la donnée de calcul $\mathrm{STCP}=5{,}8\ \mathrm{MPa}$ et le coefficient $\mathrm{CF}=6$, la pression de dimensionnement vaut

$$P=\frac{\mathrm{STCP}}{\mathrm{CF}}$$

$$\boxed{P\simeq0{,}967\ \mathrm{MPa}}$$

Comme 1 bar correspond à 0,1 MPa, on obtient **9,67 bar**, valeur supérieure à la pression d’essai de **9,5 bar** retenue par le sujet. **Les dimensions des hublots satisfont le critère de tenue à la pression d’essai.**

Avec les données de calcul imposées, l’écart entre la pression de dimensionnement et la pression d’essai est d’environ 0,17 bar.

> [!METHODE]
> La pression critique de court terme issue de l’abaque est divisée par le coefficient $\mathrm{CF}$ pour obtenir la pression de dimensionnement comparable à la pression d’essai.

## Partie B — Les deux rampes facilitant l’entrée du chariot brancard dans le caisson résistent-elles aux sollicitations ?

Les composantes d’une force donnent son sens dans le repère et permettent de calculer son intensité par le théorème de Pythagore. La simulation de la rampe fournit ensuite une contrainte à comparer à la limite élastique du matériau.

### QB.1

> [!INDICATION]
> Repérez dans le DTS4 la masse propre du chariot. Appliquez la relation qui convertit une masse en poids.

#### Solution

La masse du chariot brancard à vide est **45 kg** (DTS4).

$$P_{\text{chariot}}=m_{\text{chariot}}g$$

$$\boxed{P_{\text{chariot}}=441{,}45\ \mathrm N}$$

### QB.2

> [!INDICATION]
> Identifiez la charge maximale transportable et calculez son poids. Dans quel sens agissent les deux poids à additionner ?

#### Solution

La capacité de chargement est **250 kg** (DTS4).

$$P_{\text{chargement}}=m_{\text{chargement}}g$$

$$\boxed{P_{\text{chargement}}=2\,452{,}5\ \mathrm N}$$

Les deux poids s’ajoutent.

$$P_{\text{total}}=(m_{\text{chariot}}+m_{\text{chargement}})g$$

$$\boxed{P_{\text{total}}=2\,893{,}95\ \mathrm N}$$

Cette valeur s’arrondit à environ 2 900 N.

> [!METHODE]
> Les poids du chariot et de son chargement ont le même sens. On peut additionner leurs intensités ou convertir directement la masse totale avec $g$.

### QB.3

> [!INDICATION]
> Pour passer des composantes à l’intensité, utilisez la norme du vecteur dans le plan.

> [!INDICATION]
> Sur le DRS1, reportez séparément les deux composantes à l’échelle et dans le sens indiqué par leur signe.

#### Solution

Dans le repère du DRS1, la réaction des deux rampes a pour composantes

$$\vec L_{\text{rampes}\to\text{chariot}}=\begin{pmatrix}-130\\225\\0\end{pmatrix}\ \mathrm N$$

$$L_{\text{rampes}\to\text{chariot}}=\sqrt{L_x^2+L_y^2}$$

$$\boxed{L_{\text{rampes}\to\text{chariot}}\simeq260\ \mathrm N}$$

À l’échelle de 50 N par cm, la flèche part de **$L$** et mesure **5,20 cm**. Son extrémité est décalée de **2,60 cm dans le sens $-x$** et de **4,50 cm dans le sens $+y$**. Sur le DRS1 en orientation portrait, elle suit la droite d’action indiquée et pointe en bas à gauche.

Les signes des composantes se vérifient par l’équilibre des forces dans chaque direction.

$$L_x+130=0$$

$$L_y+2\,675-2\,900=0$$

Pour construire la flèche, marquez l’extrémité au bout des deux déplacements à l’échelle, puis reliez le point d’application $L$ à cette extrémité d’un trait orienté.

### QB.4

> [!INDICATION]
> Utilisez le principe des actions réciproques pour changer le corps étudié. Considérez ensuite un chargement symétrique des deux rampes.

#### Solution

D’après le principe des actions réciproques,

$$\vec L_{\text{chariot}\to\text{rampes}}=-\vec L_{\text{rampes}\to\text{chariot}}$$

L’intensité de l’action du chariot sur les deux rampes est donc **260 N**. En supposant une répartition symétrique entre les deux rampes, une rampe supporte la moitié de cette action.

$$\boxed{L_{\text{chariot}\to\text{1 rampe}}\simeq130\ \mathrm N}$$

> [!PIEGE]
> Les deux forces réciproques s’appliquent à des corps différents. Le partage par deux intervient ensuite et suppose que les deux rampes portent la même part.

### QB.5

> [!INDICATION]
> Identifiez le mode de dégradation d’une pièce métallique exposée à l’humidité et au sel.

#### Solution

La propriété attendue est **la résistance à la corrosion en milieu marin**, en particulier au contact de l’humidité et des sels.

### QB.6

> [!INDICATION]
> Lisez les grandeurs portées par chacun des axes du DTS5. Repérez la zone qui associe une bonne tenue mécanique à un indicateur environnemental bas.

#### Solution

Le DTS5 représente **la limite élastique** en abscisse, en MPa, et **l’empreinte CO₂ associée au recyclage** en ordonnée, en kg de CO₂ par kg de matériau. La zone de l’acier inoxydable est plus basse et globalement plus à droite que celle des alliages d’aluminium. **L’acier inoxydable** offre, sur ce graphique, une empreinte plus faible pour le recyclage et des limites élastiques globalement plus élevées.

Sur le graphique à axes logarithmiques, chaque boîte de matériau couvre une plage de valeurs. L’ordonnée est ramenée à un kilogramme de matériau. Comparer l’empreinte de deux rampes entières demanderait aussi la masse de chaque solution.

### QB.7

> [!INDICATION]
> Sur l’échelle du DTS6, choisissez la valeur extrême correspondant à la plus grande contrainte. Convertissez ensuite des pascals vers l’unité demandée.

#### Solution

Le maximum de l’échelle des contraintes de von Mises du DTS6 est $5{,}723\times10^7\ \mathrm{N\cdot m^{-2}}$. Comme 1 MPa vaut $10^6\ \mathrm{Pa}$, on trouve

$$\boxed{\sigma_{\max}=57{,}23\ \mathrm{MPa}}$$

> [!METHODE]
> Une contrainte en newtons par mètre carré est exprimée en pascals. Pour passer des Pa aux MPa, divisez la valeur par $10^6$. L’exposant de 10 passe ici de 7 à 1.

### QB.8

> [!INDICATION]
> Formez un rapport qui indique combien de fois la contrainte simulée peut être multipliée avant d’atteindre la limite élastique. Exprimez les deux valeurs dans la même unité.

#### Solution

Le DTS6 indique une limite élastique de $5{,}800\times10^8\ \mathrm{N\cdot m^{-2}}$, soit **580 MPa**. Le coefficient de sécurité vaut

$$s=\frac{R_{\mathrm e}}{\sigma_{\max}}$$

$$\boxed{s\simeq10{,}1}$$

Il dépasse le minimum exigé de 2. **Le critère de résistance mécanique est satisfait pour la sollicitation simulée.**

On peut effectuer la même vérification en divisant 580 MPa par le coefficient minimal 2. La contrainte admissible pour ce coefficient est alors de 290 MPa, supérieure à la contrainte maximale simulée.

### QB.9

> [!INDICATION]
> Réunissez le résultat du calcul mécanique et la propriété qui répond à l’exposition de la rampe au milieu marin.

#### Solution

Parmi les deux familles comparées dans le DTS5, seul l’acier inoxydable présente une plage de limites élastiques qui inclut les 580 MPa du DTS6. Le coefficient de sécurité de la rampe simulée dépasse 2. **L’acier inoxydable convient aux rampes à condition de choisir une nuance résistante à la corrosion en milieu marin.**

## Bilan

- **Construire un bilan annuel.** Fixez d’abord le périmètre (un bassin, un an), puis multipliez la puissance par la durée réelle de marche. Appliquez les facteurs d’émission à l’échelle où ils sont fournis.
- **Vérifier une acquisition vidéo.** Pour chaque mode, calculez le produit pixels par image × bits par pixel × images par seconde. Passez du débit à la taille avec la durée, puis exprimez la compression avec une convention explicite.
- **Confronter un résultat à une exigence.** Enchaînez la lecture du document, le calcul avec des unités compatibles et la comparaison au seuil. Ce raisonnement sert aux indices de rigidité du rail, au choix de l’épaisseur du radier et au dimensionnement de la vitre.
- **Lire les résultats mécaniques.** Repérez le point d’application et le sens d’une action avant de tracer son vecteur. Relisez la grandeur et l’unité de chaque légende de simulation avant de former un rapport, comme le coefficient de sécurité de la rampe.

Reprenez les Q3.9, QA.4 à QA.7 et QB.3 à QB.8 pour vous entraîner aux changements de donnée et aux lectures graphiques. En QB.5, le milieu d’utilisation détermine la propriété recherchée. En QB.6, le choix du matériau repose sur la comparaison des deux familles selon les deux axes du graphique.
