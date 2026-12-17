# Bac technologique STI2D — Bac STI2D 2I2D ITEC 2025 - Station de traitement des eaux usées 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c70aa8cb7058173dbdcf7ce93f93e37845bfe7d7#diff-11097b9121993cae82bf4b532a618d44c2c03ae759061a8f0367d8751df8c28f) |

## Présentation du sujet

Cette épreuve d’ingénierie, innovation et développement durable du 10 septembre 2025 (25-2D2IDITECME3) dure 4 h. Elle étudie la station de traitement des eaux usées de la Feyssine, du dégrillage à l’entrée jusqu’à la valorisation des boues par méthanisation.

- **Partie commune, 19 questions, 12 points, 2 h 30 indicatives.** Les cinq études abordent l’implantation, le bilan carbone, l’adressage des équipements de surveillance, la centrifugation et la capacité portante du sol.
- **Partie ITEC, 15 questions, 8 points, 1 h 30 indicative.** L’étude du dégrilleur mobilise l’analyse du cycle de vie, la résistance des matériaux, la chaîne de puissance, la cinématique et la statique.

Les deux parties sont indépendantes et se traitent sur des copies séparées. Tous les documents-réponses sont à rendre. Les questions Q1.3, Q2.2, Q3.1, Q4.2 et QB.1 permettent d’avancer avec des calculs directs. Il faut aussi prévoir du temps pour le tracé du DRS2 et la comparaison des résultats aux exigences du DTS8. Pour travailler avec le guidé, essayez chaque question, consultez l’indication si nécessaire, puis reprenez le raisonnement avant de lire la solution.

## Partie commune — Analyse des performances de la station de traitement des eaux usées de la Feyssine avec unité de méthanisation

## Partie 1 — Comment la station de la Feyssine permet de répondre aux besoins de la métropole ?

La demande biochimique en oxygène sur cinq jours (DBO₅) indique l’importance de la pollution organique biodégradable. La charge nominale est la charge que la station est dimensionnée pour traiter. Les équivalents-habitants expriment une capacité de traitement qui sert ici à estimer la surface et le coût.

### Q1.1

> [!INDICATION]
> Comparez les barres de DBO₅ entrante à la droite de charge nominale du DT1. Situez ensuite 2011 dans l’évolution du graphique.

#### Solution

Pour chacune des années 2006 à 2010, la barre de DBO₅ entrante est au-dessus du seuil nominal. **Saint-Fons était donc en surcharge avant 2011**, avec une charge qu’elle ne pouvait pas intégralement traiter dans ses conditions de dimensionnement. Le passage de 1 070 000 habitants en 2011 à 1 170 000 en 2021 confirme que la métropole avait besoin de capacité supplémentaire. La Feyssine prend en charge une partie des effluents. Sur le graphique, la DBO₅ entrante de Saint-Fons repasse sous la charge nominale dès 2011.

### Q1.2

> [!INDICATION]
> Pour chacune des exigences du DT2, cherchez sur le plan DT3 un élément de voirie, d’hydrographie, de réseau ou d’occupation des sols qui permet de la vérifier.

#### Solution

| Exigence du DT2 | Observation sur le DT3 et justification |
|---|---|
| Facilité d’accès | Le boulevard périphérique à deux fois deux voies est proche. Il permet l’accès des semi-remorques. |
| Milieu récepteur | Le terrain est en bordure du Rhône, où les effluents une fois traités peuvent être rejetés. |
| Collecte des effluents | Le tracé de l’égout passe à proximité de la station, ce qui permet son raccordement au collecteur. |
| Environnement direct | Les zones d’habitation repérées sur le plan sont à l’écart de la station, ce qui limite l’exposition des riverains aux nuisances. |

**Les quatre caractéristiques requises pour l’implantation sont présentes.**

### Q1.3

> [!INDICATION]
> Regardez le dénominateur de chaque unité du DT4. Il indique s’il faut multiplier par la capacité en équivalents-habitants ou par la masse de pollution éliminée.

#### Solution

On note $N$ la capacité de 300 000 équivalents-habitants et $m_{\mathrm{DBO_5}}$ la masse de 17 100 kg de DBO₅ éliminée. La surface unitaire $s$, l’énergie par kilogramme $e$ et le coût unitaire $c$ proviennent du DT4.

| Case à compléter sur le DR1 | Calcul | Résultat |
|---|---|---:|
| Surface du filtre planté de roseaux | $S=sN$, avec 10 m² par équivalent-habitant | **3 000 000 m²** |
| Énergie des boues activées à aération prolongée | $E=e\,m_{\mathrm{DBO_5}}$, avec 3,2 kWh par kilogramme de DBO₅ | **54 720 kWh** |
| Investissement du biofiltre | $C=cN$, avec 2 142 € par équivalent-habitant | **642,6 M€** |

La multiplication par 2 142 donne le coût en euros, 642 600 000 €. On divise ce nombre par un million pour remplir la case en M€.

### Q1.4

> [!INDICATION]
> Commencez par éliminer les traitements qui dépassent la surface disponible. Comparez ensuite les solutions qui restent au moyen des deux autres lignes du DR1.

#### Solution

| Traitement | Surface nécessaire | Énergie au DR1 | Investissement |
|---|---:|---:|---:|
| Filtre planté de roseaux | 3 000 000 m² | 8 550 kWh | 540 M€ |
| Boues activées à aération prolongée | 318 000 m² | 54 720 kWh | 68,4 M€ |
| Biofiltre | 75 000 m² | 76 950 kWh | 642,6 M€ |

Le filtre planté dépasse 400 000 m². Le terrain peut accueillir les deux autres solutions. **Les boues activées à aération prolongée sont les plus adaptées**. Elles tiennent sur le terrain et demandent moins d’investissement et moins d’énergie que le biofiltre dans le comparatif du DR1.

> [!METHODE]
> Vérifiez d’abord les contraintes auxquelles le projet doit satisfaire. Les autres critères servent ensuite à départager les solutions réalisables.

## Partie 2 — Comment la digestion des boues permet d’améliorer les performances d’une STEU dans une démarche de développement durable ?

La siccité est la part de matière sèche dans la masse humide. Le DT5 montre les flux de la station, tandis que le DR2 comptabilise les effets de son fonctionnement en une même unité, le kilogramme équivalent CO₂ par an.

### Q2.1

> [!INDICATION]
> Repérez le trait attribué aux flux d’énergie dans la légende du DT5. Suivez les flèches aux limites de la station, puis repérez ce qui circule à l’intérieur.

#### Solution

| Station | Flux d’énergie entrants | Flux d’énergie sortants figurés dans le DT5 |
|---|---|---|
| Type 1, sans digestion | Électricité pour les traitements de l’eau et des boues | Aucun |
| Type 2, avec digestion | Électricité pour les deux traitements et énergie chimique du gaz fourni par GRDF | Énergie chimique du biogaz réinjecté et énergie thermique perdue par la torchère en cas de surpression |

L’autre branche du biogaz dans la station de type 2 alimente le chauffage du digesteur. **C’est un flux d’énergie interne à la station.** Le DT5 représente les eaux traitées et les boues évacuées en pointillé, comme flux de matière.

### Q2.2

> [!INDICATION]
> Combinez l’énergie annuelle consommée et le facteur exprimé par kilowattheure. Vérifiez que les kWh disparaissent dans l’unité du résultat.

#### Solution

L’impact annuel $I_{\text{élec}}$ est le produit de l’énergie annuelle $E_{\text{élec}}$ par le facteur d’émission $f_{\text{élec}}$.

$$
I_{\text{élec}}=E_{\text{élec}}f_{\text{élec}}
$$

En multipliant 6 160 000 kWh/an par 0,1 kg éq. CO₂/kWh, on obtient **616 000 kg éq. CO₂/an**. Il faut reporter ce montant positif en deuxième case de la ligne (1) dans la colonne du type 1 du DR2.

### Q2.3

> [!INDICATION]
> Utilisez l’énergie injectée et le facteur spécifique au biogaz. Repérez le signe qui précède la case à remplir et expliquez sa signification dans le bilan.

#### Solution

Dans le modèle du sujet, l’injection de biogaz évite une quantité d’émissions proportionnelle à l’énergie injectée. Le poste $I_{\mathrm{bio}}$ est donc compté comme un crédit.

$$
I_{\mathrm{bio}}=-E_{\mathrm{bio}}f_{\mathrm{bio}}
$$

L’application à 5 296 000 kWh/an et 0,2 kg éq. CO₂/kWh donne **−1 059 200 kg éq. CO₂/an**. Ligne (4) du DR2, le type 1 a une production nulle et un impact nul. Pour le type 2, l’énergie injectée est de **5 296 000 kWh/an** et on inscrit **1 059 200** après le signe moins déjà imprimé.

### Q2.4

> [!INDICATION]
> Additionnez les cinq postes de chaque colonne en conservant leurs signes. Cherchez dans le tableau quels postes expliquent la plus grande part de l’écart.

#### Solution

Tous les nombres du tableau sont en kg éq. CO₂/an.

| Poste du DR2 | Type 1 | Type 2 |
|---|---:|---:|
| Électricité consommée | 616 000 | 760 000 |
| Gaz naturel consommé | 0 | 1 284 700 |
| Transport des boues | 89 005 | 9 767 |
| Production de gaz | 0 | −1 059 200 |
| Fin de vie des boues | 575 600 | −106 000 |
| **Total** | **1 280 605** | **889 267** |

En notant $I_1$ le total sans digestion et $I_2$ le total avec digestion, le gain relatif sur le bilan est

$$
f_{\mathrm{gain}}=\frac{I_1-I_2}{I_1}
$$

La réduction est de **391 338 kg éq. CO₂ par an**, soit **environ 30,6 %** du bilan du type 1. Le traitement avec digestion et séchage donne des boues d’une siccité de 89 %, contre 21,6 % dans le type 1. Leur valorisation comme combustible et la diminution du nombre d’allers-retours, de 2 665 à 91 dans le DR2, améliorent le bilan. Avec le crédit lié au biogaz réinjecté, ces gains compensent les émissions supplémentaires dues aux consommations d’énergie. La digestion réduit aussi les nuisances olfactives liées aux boues, comme le précise l’énoncé.

La station peut également tirer une recette de la vente du biogaz filtré. Le DR2 chiffre les émissions et ne permet donc pas de déterminer le bénéfice financier net.

## Partie 3 — Comment la maîtrise de l’information permet de garantir la sécurité des personnes ?

Une adresse IPv4 comporte 32 bits. Le masque identifie la partie réseau et la partie hôte. Le schéma DT6 donne en plus les plages d’adresses réservées à certaines familles d’équipements.

### Q3.1

> [!INDICATION]
> Convertissez le masque en binaire. Comptez les bits qui peuvent varier et retirez les adresses de réseau et de diffusion.

> [!INDICATION]
> Pour convertir un octet, écrivez les poids de 128 à 1 et additionnez ceux des positions occupées par un bit à 1.

#### Solution

Dans le masque 255.255.0.0, les deux premiers octets valent 255 et ont tous leurs bits à 1. Le préfixe est donc de 16 bits, et les deux derniers octets fournissent 16 bits d’hôte. L’adresse 172.16.0.0 identifie le réseau et 172.16.255.255 est l’adresse de diffusion. Pour $h$ bits d’hôte, la capacité est

$$
N_{\text{hôtes}}=2^h-2
$$

Pour $h=16$, il reste **65 534 adresses d’hôtes**. On convertit les quatre octets fournis par le DT6.

| Octet binaire | Somme des poids actifs | Octet décimal |
|---|---|---:|
| 10101100 | $128+32+8+4$ | 172 |
| 00010000 | $16$ | 16 |
| 00110010 | $32+16+2$ | 50 |
| 11001000 | $128+64+8$ | 200 |

**La borne Wi-Fi n°1 a l’adresse 172.16.50.200.** Les octets 50 et 200 portent l’identifiant de l’hôte pour ce masque.

### Q3.2

> [!INDICATION]
> Relevez les deux bornes de la plage réservée aux points d’accès dans le DT6. Choisissez une adresse dans l’intervalle en tenant compte de l’adresse déjà attribuée.

#### Solution

Le DT6 réserve aux bornes Wi-Fi les adresses de 172.16.50.0 à 172.16.50.255. **172.16.50.201** convient pour la borne n°2. Elle commence par 172.16, elle appartient à la plage Wi-Fi et elle est différente de 172.16.50.200. Cette adresse doit être réservée à un seul hôte, ici la borne n°2.

> [!METHODE]
> Avec ce masque /16, l’adresse de diffusion se lit avec les deux octets d’hôte à 255. La plage Wi-Fi est une réservation à l’intérieur du réseau et comprend 256 adresses d’hôtes.

### Q3.3

> [!INDICATION]
> Reliez trois éléments de l’énoncé et du DT6. Comptez les adresses disponibles pour les bornes, vérifiez la couverture annoncée et décrivez ce que la supervision peut faire d’un signal de détection.

#### Solution

Les 150 bornes ont assez d’adresses dans la plage réservée et sont réparties de manière à couvrir les installations. Le réseau Wi-Fi relie les détecteurs multigaz portés par les agents au réseau Ethernet et à sa supervision. En cas de gaz nocif détecté, l’information peut être remontée en temps réel pour permettre une intervention rapide. **La chaîne d’information répond au besoin de surveillance du risque d’intoxication dans les conditions décrites.**

## Partie 4 — Comment justifier l’utilisation d’un séparateur de boues biologiques ?

On suit d’abord la puissance du réseau électrique jusqu’aux organes en rotation. On relie ensuite la rotation à l’effet centrifuge, qui augmente avec la masse de matière entraînée, le rayon et le carré de la vitesse angulaire.

### Q4.1

> [!INDICATION]
> Repérez le bloc qui change la nature de l’énergie. Suivez les liaisons situées en amont et en aval de ce bloc sur le DR3.

#### Solution

| Liaison | Nature du flux du DR3 |
|---|---|
| Alimentation → variateur de vitesse | Énergie électrique, déjà indiquée |
| Variateur de vitesse → moteur | **Énergie électrique** |
| Moteur → multiplicateur à arbres parallèles | **Énergie mécanique de rotation** |
| Multiplicateur → bol et vis conique | **Énergie mécanique de rotation** |

Le variateur module l’alimentation du moteur. C’est au moteur que l’énergie électrique est convertie en énergie mécanique. Le multiplicateur transmet cette dernière aux organes de la centrifugeuse.

### Q4.2

> [!INDICATION]
> Remplacez le tour par son équivalent en radians et la minute par sa durée en secondes.

#### Solution

À chaque tour, le bol parcourt un angle de $2\pi$ radians. Pour $n$ tours en une minute, la vitesse angulaire est

$$
\Omega_{\mathrm{bol}}=\frac{2\pi n}{60}
$$

$$
\Omega_{\mathrm{bol}}=\frac{2\pi\times 2\,600}{60}\ \mathrm{rad\cdot s^{-1}}
$$

On obtient **environ 272 rad·s⁻¹**.

### Q4.3

> [!INDICATION]
> Dans le DT7, regroupez masse volumique et volume pour identifier la masse de boues du modèle. Prenez la valeur de vitesse angulaire imposée pour la suite du sujet.

#### Solution

Dans le modèle du DT7, la masse de boues vaut $\rho_{\mathrm{boues}}V_{\mathrm{bol}}$. L’accélération associée au mouvement circulaire vaut $R_{\mathrm{bol}}\Omega_{\mathrm{bol}}^2$. Le produit donne

$$
F_{\mathrm{cb}}=\rho_{\mathrm{boues}} V_{\mathrm{bol}} R_{\mathrm{bol}} \Omega_{\mathrm{bol}}^2
$$

$$
F_{\mathrm{cb}}=1\,200\times 1\times 0{,}335\times 300^2\ \mathrm{N}
$$

On trouve 36 180 000 N, puis on divise par 1 000 pour obtenir **36 180 kN**.

> [!METHODE]
> Quand une valeur est imposée pour la suite d’un problème, employez-la dès la question suivante. Les applications numériques peuvent ainsi être vérifiées indépendamment des réponses précédentes.

### Q4.4

> [!INDICATION]
> Calculez l’écart entre les forces ou leur rapport. Reliez cette différence au déplacement des constituants dans le bol et au rôle de la vis.

#### Solution

La force sur les boues dépasse celle sur l’eau de **5 980 kN**. Leur rapport est d’environ **1,20**. La différence de masses volumiques explique la séparation. Les boues plus denses s’accumulent vers la paroi du bol. La vis conique, qui tourne plus vite que le bol, les racle et les convoie vers la sortie, tandis que l’eau est évacuée à l’autre extrémité. **La centrifugeuse épaissit donc les boues en augmentant leur siccité.**

## Partie 5 — Peut-on valider l’implantation d’une torchère ?

Le volume de matière détermine la masse du fût. Le poids s’en déduit par $P=mg$. Sous une charge de compression, la contrainte moyenne de contact est l’effort normal divisé par la surface chargée.

### Q5.1

> [!INDICATION]
> Imaginez la section droite du fût. Exprimez le diamètre du vide à partir du diamètre extérieur et de l’épaisseur.

> [!INDICATION]
> Calculez l’aire de la couronne délimitée par les deux diamètres, puis utilisez la hauteur.

#### Solution

L’épaisseur $e$ est traversée deux fois sur un diamètre. Après conversion des dimensions en mètres,

$$
D_{\mathrm{int}}=D-2e
$$

$$
D_{\mathrm{int}}=(1{,}500-2\times 0{,}010)\ \mathrm{m}
$$

Le diamètre intérieur est de 1,480 m. Pour le cylindre creux de hauteur $H$, le volume solide correspond à la différence entre le volume extérieur et le volume du vide.

$$
V=\frac{\pi H}{4}\bigl(D^2-D_{\mathrm{int}}^2\bigr)
$$

$$
V=\frac{\pi\times 7}{4}\bigl(1{,}500^2-1{,}480^2\bigr)\ \mathrm{m^3}
$$

Le fût contient **environ 0,328 m³ d’inox**.

### Q5.2

> [!INDICATION]
> Appuyez-vous sur l’unité de la masse volumique pour retrouver le lien entre masse et volume. Faites le bilan des masses supportées par les quatre cornières, puis passez à un poids par appui.

#### Solution

En multipliant la masse volumique de l’inox 316 par le volume de matière, on obtient la masse du fût.

$$
m_{\text{fût}}=\rho_{\mathrm{inox}}V
$$

On trouve **environ 2 621 kg**, en conservant le volume avant arrondi. Avec les équipements de masse 1 250 kg, cela représente une masse supportée d’environ 3 871 kg. Le poids correspondant vaut environ 38,0 kN. Si les quatre appuis se partagent la charge uniformément,

$$
P_c=\frac{(m_{\text{fût}}+m_{\text{équip}})g}{4}
$$

**La charge par cornière est d’environ 9,49 kN.**

### Q5.3

> [!INDICATION]
> Lisez les dimensions extérieures de la dalle sur le plan du DT8. Utilisez le poids de la dalle équipée donné par l’énoncé et comparez les contraintes dans la même unité.

#### Solution

La dalle rectangulaire mesure 4,00 m sur 2,50 m. Avec $S=Ll$, sa surface au sol vaut **10,0 m²**. Le poids à répartir est celui de l’ensemble dalle et équipements, soit 200 000 N.

$$
\sigma_{\mathrm{sol}}=\frac{P_{\text{dalle équipée}}}{S}
$$

$$
\sigma_{\mathrm{sol}}=\frac{200\,000}{10{,}0}\ \mathrm{Pa}
$$

La contrainte vaut **20 kPa**, soit **0,020 MPa**. Elle représente un cinquième de la contrainte admissible de 0,1 MPa. **Le sol peut porter la dalle équipée dans le modèle de l’énoncé.**

### Q5.4

> [!INDICATION]
> Comparez l’effet du rejet direct de méthane et celui des produits de sa combustion. Réutilisez ensuite la vérification de la portance du sol.

#### Solution

Pour le surplus qui ne peut être stocké puis injecté, la combustion transforme le méthane en dioxyde de carbone et en eau.

$$
\mathrm{CH_4}+2\,\mathrm{O_2}\longrightarrow\mathrm{CO_2}+2\,\mathrm{H_2O}
$$

La combustion complète produit une molécule de CO₂ par molécule de méthane consommée. Sur cent ans, une molécule de méthane contribue bien plus au réchauffement qu’une molécule de CO₂. La combustion limite donc l’impact climatique du rejet. **La torchère est pertinente pour traiter le surplus et la portance du sol est suffisante pour l’implantation étudiée.**

## Partie enseignement spécifique — Innovation technologique et éco-conception

Les barreaux retiennent les refus grossiers supérieurs à 5 cm. La poche de raclage se positionne en bas du canal puis remonte les déchets accumulés. L’étude porte sur sa fabrication, sa montée et sa descente, puis son basculement.

## Partie A — Comment minimiser l’impact écologique du matériau choisi ?

Une analyse du cycle de vie quantifie ici les contributions en CO₂ des différentes étapes. Le cahier des charges filtre d’abord les matériaux selon des critères de fabrication, de résistance mécanique et de tenue à la corrosion. L’analyse environnementale départage ensuite les trois matériaux retenus par le logiciel.

### QA.1

> [!INDICATION]
> Regroupez les contributions par matériau dans le DTS3. Le recyclage est indiqué comme un crédit de fin de vie.

> [!INDICATION]
> Calculez séparément le total hors recyclage et le gain relatif, en utilisant l’impact hors recyclage comme référence.

#### Solution

Le transport et l’élimination sont indiqués négligeables. Le total hors recyclage est donc la somme des valeurs chiffrées pour le matériau, la fabrication et l’utilisation. En ajoutant le crédit de fin de vie à ce total, on obtient le bilan avec recyclage.

| Matériau | Matériau (kg de CO₂) | Fabrication (kg de CO₂) | Utilisation (kg de CO₂) | Total sans recyclage (kg de CO₂) | Crédit (kg de CO₂) | Total avec recyclage (kg de CO₂) |
|---|---:|---:|---:|---:|---:|---:|
| Acier inoxydable | 580 | 112 | 753 | **1 445** | −393 | **1 052** |
| Alliage nickel-chrome | 1 480 | 67 | 753 | 2 300 | −1 060 | 1 240 |
| Superalliage à base de nickel | 1 400 | 83 | 753 | 2 236 | −975 | 1 261 |

**L’acier inoxydable a l’empreinte CO₂ la plus faible.** On rapporte le montant de son crédit, pris en valeur positive, à son empreinte hors recyclage.

$$
f_{\mathrm{rec}}=\frac{I_{\text{sans recyclage}}-I_{\text{avec recyclage}}}{I_{\text{sans recyclage}}}
$$

Le recyclage permet d’éviter 393 kg de CO₂ sur un total sans recyclage de 1 445 kg de CO₂. **Le gain relatif est d’environ 27,2 %.**

### QA.2

> [!INDICATION]
> Calculez une contrainte admissible à partir de la limite élastique et du coefficient de sécurité.

> [!INDICATION]
> Lisez le maximum de Von Mises sur chaque échelle du DTS5. Parmi les épaisseurs compatibles avec la contrainte admissible, cherchez celle qui économise le plus de matière.

#### Solution

La contrainte de Von Mises du modèle permet de comparer l’état de sollicitation de la pièce à une limite admissible. Pour intégrer le coefficient de sécurité $C_s$, on fixe ce seuil à

$$
\sigma_{\mathrm{adm}}=\frac{R_e}{C_s}
$$

Le DTS4 donne une limite élastique de 170 MPa et un coefficient de sécurité de 2. La contrainte admissible est donc **85 MPa**. On la compare aux maxima lus sur les cartes du DTS5 pour le chargement simulé.

| Épaisseur | Contrainte maximale de Von Mises | Position par rapport à 85 MPa |
|---|---:|---|
| 5 mm | 227 MPa | Au-dessus |
| 7 mm | 117 MPa | Au-dessus |
| 9 mm | 74,9 MPa | En dessous |
| 12 mm | 50,2 MPa | En dessous |

**L’épaisseur de 9 mm est la plus faible des épaisseurs admissibles.** Elle permet de réduire la quantité de matière tout en respectant la marge de sécurité demandée.

> [!PIEGE]
> Les quatre cartes utilisent des échelles de couleurs différentes. Lisez les valeurs des légendes avant de comparer les contraintes.

### QA.3

> [!INDICATION]
> Rapportez d’abord la masse économisée à la masse initiale. Repérez ensuite dans le DTS3 les valeurs chiffrées qui évoluent avec la quantité de matière.

#### Solution

La poche passe de 150 kg à 120 kg. Le gain relatif de masse s’écrit

$$
f_m=\frac{\Delta m}{m_{\mathrm{initiale}}}
$$

Pour 30 kg économisés sur 150 kg, il vaut **20 %**. Cette proportion s’applique au matériau et à la fabrication. Les contributions du transport et de l’élimination sont négligeables dans le DTS3. L’utilisation, chiffrée à 753 kg de CO₂, est indépendante de la masse dans le modèle de l’énoncé.

$$
\Delta I=f_m\bigl(I_{\text{matériau}}+I_{\text{fabrication}}\bigr)
$$

$$
\Delta I=0{,}20\times (580+112)\ \mathrm{kg}\ \text{de}\ \mathrm{CO_2}
$$

On économise **138,4 kg de CO₂**. Pour le pourcentage demandé, le sujet donne comme référence $I_{\text{réf}}$ un total de 1 400 kg de CO₂.

$$
f_I=\frac{\Delta I}{I_{\text{réf}}}
$$

Le gain sur l’impact est donc **d’environ 9,9 %**. Le calcul du gain en kilogrammes s’appuie sur les postes détaillés du DTS3, et le pourcentage sur le total de référence fourni dans la question.

### QA.4

> [!INDICATION]
> Reliez le classement des matériaux et le critère mécanique, puis rappelez les deux leviers environnementaux chiffrés dans la partie A.

#### Solution

**On retient l’acier inoxydable en 9 mm.** Il satisfait les critères de choix du matériau et présente la plus faible empreinte carbone des trois solutions étudiées. L’épaisseur de 9 mm limite la masse tout en respectant la contrainte admissible dans la simulation. Les gains possibles proviennent de la diminution de matière, qui agit sur les postes proportionnels à la masse, et du recyclage en fin de vie.

## Partie B — Comment valider l’efficacité du dégrilleur ?

Le rendement d’un composant est le rapport entre la puissance utile qu’il fournit et la puissance qu’il reçoit. Sur un arbre, la puissance mécanique est le produit du couple par la vitesse angulaire. Pour une force dans la direction du mouvement, elle est le produit de la force par la vitesse linéaire.

### QB.1

> [!INDICATION]
> Suivez le DRS1 de gauche à droite. À chaque bloc, multipliez la puissance d’entrée de ce bloc par son rendement écrit sous forme décimale.

#### Solution

On reporte sur le DRS1 les rendements donnés par le DTS6 et la puissance électrique absorbée.

| Donnée à reporter | Valeur |
|---|---:|
| Puissance électrique $P_e$ | 2,2 kW |
| Rendement du moteur $\eta_m$ | 72 % |
| Rendement du réducteur $\eta_r$ | 96 % |
| Rendement du treuil $\eta_{\mathrm{treuil}}$ | 100 % |

Les rapports de puissances des composants se multiplient, car la puissance de sortie de chaque bloc est la puissance d’entrée du suivant.

$$
\eta_t=\eta_m\eta_r\eta_{\mathrm{treuil}}
$$

Le produit de 0,72 par 0,96 et par 1 donne un **rendement global de 69,12 %**.

| Puissance à reporter | Calcul littéral | Résultat |
|---|---|---:|
| Sortie moteur | $P_m=\eta_m P_e$ | **1,584 kW** |
| Sortie réducteur | $P_r=\eta_r P_m$ | **1,521 kW** |
| Sortie treuil | $P_t=\eta_{\mathrm{treuil}}P_r$ | **1,521 kW** |

Le treuil est modélisé avec un rendement unitaire. La valeur commune à sa sortie et à celle du réducteur est 1,52064 kW avant arrondi.

### QB.2

> [!INDICATION]
> Utilisez le couple et la puissance disponibles sur l’arbre de sortie du moteur. Appliquez ensuite le rapport de réduction à la vitesse trouvée.

#### Solution

Avec $C_m$ le couple moteur, la relation de puissance sur l’arbre donne

$$
\omega_m=\frac{P_m}{C_m}
$$

Avec 1 584 W et 10 N·m, **$\omega_m=158{,}4\ \mathrm{rad\cdot s^{-1}}$**. Le rapport de transmission du réducteur est défini pour la vitesse de sortie rapportée à celle d’entrée.

$$
\omega_r=\frac{\omega_m}{75}
$$

On obtient **$\omega_r\simeq 2{,}11\ \mathrm{rad\cdot s^{-1}}$**. Le sujet fixe cette valeur à 2 rad·s⁻¹ pour le calcul suivant.

### QB.3

> [!INDICATION]
> Placez mentalement un câble en coupe au contact du tambour. Mesurez du centre du tambour au centre de cette section, puis appliquez la relation entre vitesse angulaire et vitesse tangentielle.

#### Solution

Une couche de câble place le centre de sa section à un rayon de câble au-delà de la surface du tambour. Le rayon effectif d’enroulement est

$$
R_{\mathrm{enr}}=\frac{D_{\mathrm{treuil}}}{2}+\frac{d_{\text{câble}}}{2}
$$

Avec un tambour de 220 mm et un câble de 8 mm de diamètre, **le rayon d’enroulement est de 114 mm**, soit 0,114 m. Le câble est entraîné par le treuil solidaire de la sortie du réducteur. Le boggie attaché au câble se déplace à sa vitesse de défilement.

$$
V_{5/1}=R_{\mathrm{enr}}\omega_r
$$

Pour $\omega_r=2\ \mathrm{rad\cdot s^{-1}}$, on trouve **$V_{5/1}=0{,}228\ \mathrm{m\cdot s^{-1}}$**.

### QB.4

> [!INDICATION]
> Le trajet vertical est compris entre l’écrêtement et le radier. Utilisez les altitudes du DTS7 et la vitesse imposée à la suite de QB.3.

> [!INDICATION]
> Écrivez la durée du cycle comme la somme des quatre étapes. Le DTS8 donne la durée limite à comparer.

#### Solution

La course $h$ du boggie est la différence des altitudes de l’écrêtement et du radier.

$$
h=(176{,}22-165{,}82)\ \mathrm{m}
$$

La course vaut **10,40 m**. Avec la vitesse $V_{5/1}$ de 0,25 m·s⁻¹, la durée de la descente est

$$
t_2=\frac{h}{V_{5/1}}
$$

On trouve **41,6 s**. La remontée prend la même durée, et chacun des deux basculements de la poche prend 5 s.

$$
T_{\mathrm{cycle}}=t_1+t_2+t_3+t_4
$$

$$
T_{\mathrm{cycle}}=(5+41{,}6+5+41{,}6)\ \mathrm{s}
$$

**La durée totale est de 93,2 s.** Le DTS8 fixe un maximum de 2 min, soit 120 s. Il reste 26,8 s par rapport à cette limite.

### QB.5

> [!INDICATION]
> Exploitez la puissance utile du treuil et la vitesse de remontée en unités SI pour obtenir l’effort de levage.

> [!INDICATION]
> La force disponible soulève tout ce qui est suspendu. Identifiez d’abord la masse totale puis la part attribuable aux déchets.

#### Solution

Pour la remontée à vitesse constante, la puissance utile $P_t$ produit l’effort $F_t$ dans la direction du déplacement.

$$
F_t=\frac{P_t}{V_{5/1}}
$$

On prend 1 500 W pour la puissance du treuil et 0,25 m·s⁻¹ pour la vitesse. L’effort disponible vaut **6 000 N**. En divisant par $g$, on obtient une masse totale suspendue maximale d’environ 611,6 kg.

$$
m_{\text{déchets max}}=\frac{F_t}{g}-m_{\mathrm{poche}}-m_{\mathrm{suspendus}}
$$

Après avoir retranché 150 kg pour la poche et 50 kg pour les autres éléments, il reste **environ 412 kg pour les déchets**. **La remontée des 300 kg de déchets prévus en fonctionnement normal par le DTS8 est possible.**

## Partie C — Comment valider le fonctionnement de la poche de raclage ?

Le vérin agit sur le palonnier qui dévie le câble central, ce qui fait pivoter la poche. On vérifie successivement le temps associé à la course, l’amplitude du basculement et la pression lors du raclage.

### QC.1

> [!INDICATION]
> Identifiez le centre de la liaison entre le palonnier et le bâti. Quelle distance liée au point $B$ est conservée pendant le mouvement ?

> [!INDICATION]
> Utilisez l’orientation commune du vérin aux deux positions pour placer la seconde position de $B$. Convertissez ensuite la mesure avec l’échelle du DRS2.

#### Solution

La liaison pivot du palonnier (9) avec le bâti (1) fixe le point $C$. La distance du point $B$ à $C$ reste constante. **La trajectoire est donc un arc de cercle de centre $C$ et de rayon $CB$.**

Sur le DRS2, piquez le compas en $C$, ouvrez-le jusqu’à $B$ et tracez l’arc du côté de la sortie de tige. Prolongez la demi-droite issue de $A$ et passant par $B$ jusqu’à recouper le cercle. Ce second point d’intersection, plus loin de $A$, est $B'$.

Pour préciser le tracé, on peut construire le pied de la perpendiculaire issue de $C$ sur la droite $(AB)$. Il est le milieu de la corde $BB'$.

Le segment $BB'$ sur le dessin mesure **environ 44,6 mm** pour une page reproduite à sa taille réelle. L’échelle 1:3 signifie que 1 mm sur le dessin représente 3 mm sur le mécanisme.

$$
c=3\ell_{\mathrm{dessin}}
$$

**La course réelle est d’environ 134 mm.**

### QC.2

> [!INDICATION]
> Utilisez la course à l’échelle réelle et la vitesse de sortie de la tige. Lisez le temps maximal dans la rubrique « Ouvrir ou fermer la poche de raclage » du DTS8.

#### Solution

On cherche le temps d’une seule ouverture. Pour une course $c$ à vitesse constante $V$,

$$
t=\frac{c}{V}
$$

Avec une course de 134 mm et une vitesse de 30 mm·s⁻¹, il faut **environ 4,5 s**. La durée maximale est de 5 s par mouvement. **L’ouverture respecte l’exigence.** Si la rentrée de la tige s’effectue à la même vitesse, la fermeture dure également environ 4,5 s. Pour respecter le seuil au retour sur cette course, il faut une vitesse moyenne d’au moins 26,8 mm·s⁻¹.

### QC.3

> [!INDICATION]
> Comparez d’abord les positions du rouleau et de la poche de 1 à 2, puis de 2 à 3. Associez les signes des différences aux longueurs requises par les cheminements simulés.

#### Solution

| Configuration | Position du rouleau et de la poche | Longueur du cheminement du câble |
|---|---|---:|
| 1 | Position initiale du rouleau, poche fermée | 1 512 mm |
| 2 | Rouleau déviant le câble, poche maintenue fermée | 2 002 mm |
| 3 | Même position du rouleau qu’en 2, poche ouverte | 1 512 mm |

Le passage de 1 à 2 isole l’effet de la déviation par le rouleau. Il faudrait **490 mm de câble supplémentaires** pour prendre ce nouveau chemin avec la poche encore fermée. C’est le sens de $\Delta L_1$.

Le passage de 2 à 3 isole l’effet du pivotement de la poche. L’accroche du câble se déplace et le cheminement **raccourcit de 490 mm**. C’est le sens de $\Delta L_2$. La poche peut donc s’ouvrir en compensant le surcroît de longueur demandé par le rouleau. Les configurations 1 et 3 utilisent chacune 1 512 mm de câble.

### QC.4

> [!INDICATION]
> Dans le DTS10, identifiez le rayon du cercle décrit par le point d’accroche et la corde reliant ses deux positions. Une fois le cosinus calculé, vérifiez que la calculatrice donne l’angle en degrés.

#### Solution

Le point d’accroche passe de $E$ à $E'$ autour du pivot $D$. Les deux rayons valent 470 mm et la corde $EE'$ vaut 490 mm. La formule fournie par le sujet donne

$$
\cos\alpha=1-\frac{1}{2}\left(\frac{\Delta L}{R}\right)^2
$$

$$
\cos\alpha=1-\frac{1}{2}\left(\frac{490}{470}\right)^2
$$

**Le cosinus vaut environ 0,4565.** On isole l’angle avec l’arccosinus.

$$
\alpha\simeq\arccos(0{,}4565)
$$

**Le basculement est d’environ 62,8°**. Il respecte l’intervalle de 60° à 75° fixé par le DTS8.

> [!PIEGE]
> La longueur $EE'$ est la corde du cercle, mesurée en ligne droite entre les deux positions. La longueur d’arc serait la distance parcourue le long de la trajectoire.

### QC.5

> [!INDICATION]
> Convertissez la masse du contrepoids en force. Pour chaque force, lisez sur le schéma la distance perpendiculaire entre sa ligne d’action et le point $H$.

#### Solution

Le poids du contrepoids de masse $m$ s’applique en $G$ et est dirigé verticalement vers le bas.

$$
P=mg
$$

Pour 65 kg et 9,81 m·s⁻², il vaut **637,65 N**. Le bras de levier du poids par rapport à $H$ est horizontal et vaut $L_h=300\ \mathrm{mm}$. La force de réaction de la grille au point $K$ est horizontale. Son bras de levier par rapport à $H$ est vertical et vaut $L_v=25\ \mathrm{mm}$. Les moments s’opposent et se compensent à l’équilibre.

$$
PL_h=FL_v
$$

$$
F=P\frac{L_h}{L_v}
$$

Le rapport des bras de levier vaut 12, avec les deux distances exprimées dans la même unité. **La réaction de la grille sur la poche vaut environ 7 652 N.**

### QC.6

> [!INDICATION]
> Multipliez l’aire d’une zone par leur nombre. Répartissez la force de réaction sur cette aire totale et convertissez dans l’unité du DTS8.

#### Solution

En notant $s$ l’aire de chacune des $n$ zones, l’aire totale est

$$
S=ns
$$

Avec 36 zones de 420 mm², **$S=15\,120\ \mathrm{mm^2}$**, soit **0,015 12 m²**. La pression moyenne due à la réaction $F$ est

$$
p=\frac{F}{S}
$$

Avec la surface en mm² et la force en N, le quotient vaut environ 0,506 N/mm². Un N/mm² équivaut à un MPa, donc **$p\simeq 0{,}506\ \mathrm{MPa}$**. Cette pression appartient à l’intervalle de 0,4 à 1 MPa. **Le critère de pression de raclage est satisfait.**

## Bilan

- **Vérifier une exigence avec un document.** Associez un élément du plan à chaque exigence en Q1.2. Pour QB.4, QC.2, QC.4 et QC.6, indiquez la valeur obtenue, le seuil du DTS8 et la conclusion.
- **Conserver les unités et les références.** Dans le bilan carbone, les émissions et crédits se cumulent avec leur signe. Dans l’ACV, appliquez le gain de masse aux postes qui en dépendent. Dans la chaîne de puissance, passez en watts avant de calculer une vitesse angulaire ou un effort.
- **Passer du schéma au modèle.** En QC.1, le pivot en $C$ est fixe et le point $B$ du palonnier décrit un arc de cercle de rayon $CB$. Le moment d’une force utilise la distance perpendiculaire à sa ligne d’action. La pression moyenne s’obtient en répartissant la force sur l’aire totale de contact.

La station de type 2 présente un bilan carbone annuel inférieur à celui du type 1. Pour le dégrilleur, la poche en acier inoxydable de 9 mm permet d’économiser de la matière dans la limite des contraintes étudiées. Les résultats de levage, de durée du cycle, de basculement et de pression respectent les exigences testées, avec la même vitesse de tige dans les deux sens pour conclure sur les deux temps de manœuvre.
