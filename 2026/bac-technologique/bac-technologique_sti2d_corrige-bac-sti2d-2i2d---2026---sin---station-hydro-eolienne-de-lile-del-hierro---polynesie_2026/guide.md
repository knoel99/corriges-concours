# Bac technologique STI2D — Corrigé Bac STI2D-2I2D - 2026 - SIN - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/625c5fc22267dd6a3f4d0a5f910437c118f6286c#diff-bcdbd6c13a26fcb988c7d645eb074fd0103de398c9fa043948b88ce37e9a54f8) |

## Présentation du sujet

L’île d’El Hierro est isolée du réseau électrique des autres îles. Quand le vent souffle assez fort, les éoliennes alimentent les usagers et l’excédent sert à remonter de l’eau. Lorsque la production éolienne devient insuffisante, la descente de cette eau entraîne les turbines. Le sujet demande jusqu’où ce stockage permet de se passer du diesel et comment surveiller le parc.

L’épreuve dure **3 h 30**. Les deux parties sont indépendantes. Les candidats les traitent sur des copies séparées et rendent les sept documents réponses.

| Partie | Temps indicatif | Travail demandé |
|---|---|---|
| Commune, 14 points | 2 h 30 | Les 20 questions des parties 1 à 5 portent sur l’irrigation, la STEP, les émissions de CO₂, le stockage dans les voitures et la supervision. Compléter DR1 et DR2. |
| Spécifique SIN, 6 points | 1 h | Les 12 questions des parties A et B relient les mesures ultrasonores au programme d’affichage, puis aux communications de l’éolienne. Compléter DRS1 à DRS5. |

Les lectures de documents en Q1.1, Q3.1, Q5.1, QB.1 et QB.4 sont rapides. Réserver du temps aux conversions de Q3.3, au masque de Q5.2 et au tracé de QA.3. Les données imposées à partir de Q4.2 permettent de poursuivre même si le calcul de la force en Q4.1 a posé problème.

## Partie commune (14 points) — Station hydro-éolienne de l’île d’El Hierro

## Partie 1 — Pourquoi la station hydro-éolienne s’inscrit-elle dans une démarche de développement durable ?

Le premier enjeu est l’accès à l’eau douce. Le réservoir haut reçoit de l’eau dessalée qui sert aussi à irriguer les terres agricoles. Il faut comparer deux capacités successives au même besoin.

**Rappel de cours.** Dans un diagramme d’exigences, l’identifiant permet de retrouver l’objectif étudié. Le lien `refine` relie ici un objectif général à une exigence plus précise, souvent chiffrée.

### Q1.1
> [!INDICATION]
> Parcourir les cinq exigences directement rattachées à l’autonomie de l’île. Chercher successivement un effet sur le milieu, un service aux habitants et une dépense évitée.

#### Solution

Le DT1 permet de justifier les trois piliers en associant à chaque identifiant une conséquence concrète de l’installation.

| Pilier | Exigence du DT1 | Justification |
|---|---|---|
| Environnemental | **1.1**, diminuer les émissions de CO₂ | Produire de l’électricité à partir du vent évite de brûler une partie du diesel. |
| Sociétal | **1.2**, assurer l’autonomie en eau douce | Les agriculteurs peuvent irriguer les cultures grâce à l’eau stockée en altitude. |
| Économique | **1.4**, réduire la dépendance énergétique | Réduire les importations de diesel diminue les frais de transport vers l’île. |

L’exigence **1.3**, qui vise à développer la production d’énergie renouvelable, convient aussi pour le pilier environnemental.

### Q1.2
> [!INDICATION]
> Dans le DT2, lire le bloc détaillé du réservoir relié à l’irrigation. Dans le DT1, chercher la valeur chiffrée qui précise l’objectif agricole.

#### Solution

Le bloc « Réservoir Haut » du DT2 donne une capacité prévue de **556 000 m³**. L’exigence 1.2.1 du DT1 évalue les besoins annuels de l’agriculture à **350 000 m³**. La marge prévue est la différence entre capacité et besoin.

$$\Delta V_{\text{prévu}}=V_{\text{prévu}}-V_{\text{besoin}}$$

$$556\,000-350\,000=\boxed{206\,000\ \mathrm{m^3}}$$

La capacité prévue permet donc de stocker l’équivalent de plus d’une année d’irrigation.

### Q1.3
> [!INDICATION]
> Les deux vues du DT3 montrent le même bassin. Relever la distance mesurée sur chacune pour former les deux côtés de la base du modèle.

> [!INDICATION]
> Calculer le volume d’un pavé droit. Distinguer l’écart par rapport au projet initial de la marge par rapport aux besoins agricoles.

#### Solution

Les segments du DT3 mesurent 264,19 m et 113,78 m. En assimilant la surface à un rectangle et en prenant une profondeur uniforme $p$ de 12 m, on obtient

$$V_{\mathrm{sup}}=L\ell p$$

$$264{,}19\times113{,}78\times12\simeq\boxed{360\,714\ \mathrm{m^3}}$$

Le terrassement a réduit la capacité. La marge par rapport au besoin annuel reste toutefois positive.

$$360\,714-350\,000=10\,714\ \mathrm{m^3}$$

**L’exigence 1.2.1 reste satisfaite dans le modèle demandé.** La marge représente environ 3,1 % du besoin agricole.

> [!METHODE]
> Pour conclure sur une exigence, citer son seuil et donner la marge avec son unité. La forme irrégulière visible sur la photographie explique pourquoi ce calcul reste une estimation.

## Partie 2 — La centrale hydroélectrique de la station répond-elle aux appels de puissance électrique de l’île ?

La station de transfert d’énergie par pompage (STEP) utilise le dénivelé entre deux réservoirs. On étudie d’abord l’énergie qu’une vidange peut fournir, puis la puissance que les turbines peuvent délivrer ensemble.

**Rappel de cours.** À puissance constante, l’énergie transférée est $E=P\Delta t$. Une puissance en watts multipliée par une durée en secondes donne des joules. Une puissance en mégawatts multipliée par une durée en heures donne des mégawattheures.

### Q2.1
> [!INDICATION]
> Suivre le trajet de l’eau pendant la descente. Repérer où l’eau met un arbre en rotation et quel composant exploite ensuite ce mouvement.

#### Solution

L’eau du bassin supérieur possède de l’énergie du fait de son altitude. Dans la conduite forcée, l’eau sous pression entraîne la turbine. La turbine fait tourner l’arbre de l’alternateur, qui alimente le réseau.

**DR1 — Chaîne d’énergie en turbinage**

| Fonction imprimée sur le DR1 | Bloc à renseigner | Nature de l’énergie sur la flèche sortante |
|---|---|---|
| Stocker / Alimenter | **Réservoir supérieur** | Potentielle de pesanteur |
| Distribuer | **Conduite forcée** | Hydraulique |
| Convertir | **Turbine** | Mécanique de rotation |
| Convertir | **Alternateur** | Électrique |
| Transmettre | **Réseau électrique** | Fin de la chaîne du DR1 |

> [!PIEGE]
> Les pompes interviennent quand on remonte l’eau grâce à un excédent d’électricité. En turbinage, la chaîne commence avec l’eau déjà stockée en altitude.

### Q2.2
> [!INDICATION]
> Une même quantité d’eau quitte le réservoir haut et entre dans le réservoir bas. Identifier le bassin qui limite le volume transférable en une fois.

> [!INDICATION]
> Transformer ce volume en masse, puis utiliser la différence d’altitude. Pour la conversion finale, décomposer un MWh en un million de watts pendant une heure.

#### Solution

Les altitudes du DT2 sont 714 m et 54 m. La perte d’altitude de l’eau est

$$h=z_{\mathrm{sup}}-z_{\mathrm{inf}}$$

$$714-54=\boxed{660\ \mathrm{m}}$$

Le bassin inférieur ne peut recevoir que 150 000 m³. Même si le bassin supérieur est plein et le bassin inférieur vide, on peut donc turbiner au plus ce volume au cours d’un transfert. La masse d’eau vaut $m=\rho V$.

$$1\,000\times150\,000=1{,}50\times10^8\ \mathrm{kg}$$

La diminution de l’énergie potentielle de pesanteur donne l’énergie disponible avant les pertes de conversion.

$$W_{p,\max}=mgh$$

$$1{,}50\times10^8\times9{,}81\times660=9{,}7119\times10^{11}\ \mathrm{J}$$

Une heure dure 3 600 s et un watt correspond à un joule par seconde. Un MWh représente donc $3{,}6\times10^9$ J.

$$\frac{9{,}7119\times10^{11}}{3{,}6\times10^9}=\boxed{269{,}775\ \mathrm{MWh}}$$

> [!METHODE]
> Garder une unité à chaque étape. La masse volumique multiplie un volume en m³ pour donner des kg. Les joules apparaissent après multiplication par la pesanteur et la hauteur de chute.

### Q2.3
> [!INDICATION]
> Placer l’énergie électrique et l’énergie potentielle dans le rapport « énergie utile sur énergie reçue ». Vérifier que les pertes vont dans le bon sens.

#### Solution

Le rendement du turbinage est la fraction d’énergie potentielle que la STEP restitue sous forme électrique.

$$\eta=\frac{W_{e,\max}}{W_{p,\max}}$$

En multipliant les deux membres par l’énergie potentielle, on obtient $W_{e,\max}=\eta W_{p,\max}$.

$$0{,}85\times269{,}775\simeq\boxed{229{,}3\ \mathrm{MWh}}$$

L’écart d’environ 40,5 MWh avec la réserve initiale correspond aux 15 % de pertes. Le rendement de pompage ne s’applique pas à cette descente.

### Q2.4
> [!INDICATION]
> Exprimer les deux énergies dans la même unité. Calculer d’abord la consommation d’une journée moyenne, puis le nombre de ces journées contenu dans la réserve.

#### Solution

Le sujet fixe l’énergie électrique disponible à **230 MWh**. Les 42 GWh consommés en une année représentent 42 000 MWh. Sur une année de 365 jours, la consommation journalière est $E_j=E_{\text{an}}/365$.

$$\frac{42\,000}{365}\simeq\boxed{115{,}1\ \mathrm{MWh\ par\ jour}}$$

Le nombre de jours couverts à ce rythme est $n=W_{e,\max}/E_j$.

$$\frac{230}{42\,000/365}\simeq\boxed{2{,}00\ \text{jours}}$$

La réserve représente **environ deux journées de consommation moyenne**. Un appel de puissance plus élevé écourterait cette durée.

### Q2.5
> [!INDICATION]
> Lire la multiplicité de la liaison vers le bloc « Turbine » du DT2. Relever ensuite la puissance unitaire et la comparer, après addition, au besoin de pointe.

#### Solution

Les quatre turbines Pelton peuvent fonctionner ensemble. Si $P_u$ est la puissance d’une turbine et $N$ leur nombre, la puissance totale maximale vaut $P_{\max}=NP_u$.

$$4\times2{,}83=\boxed{11{,}32\ \mathrm{MW}}$$

La pointe de consommation atteint 7,5 MW. La marge de puissance vaut donc **3,82 MW**. **La STEP peut répondre aux appels de puissance** lorsque l’eau est disponible.

> [!METHODE]
> Pour tester la durée d’une pointe, diviser la réserve d’énergie par la puissance appelée. Si la demande restait à 7,5 MW, les 230 MWh dureraient environ 30,7 h. Cette durée est inférieure aux deux jours calculés à la consommation moyenne.

## Partie 3 — La station hydro-éolienne permet-elle d’atteindre les objectifs fixés par les exploitants ?

Le parc poursuit deux objectifs chiffrés. Le premier concerne la part des énergies renouvelables dans la production. Le second concerne la masse de CO₂ évitée sur l’année. Ils se vérifient séparément.

**Rappel de cours.** Une part se calcule en divisant la valeur d’une catégorie par le total de la même période. Une intensité carbone indique la masse de gaz à effet de serre, exprimée en équivalent CO₂, associée à une unité d’énergie produite.

### Q3.1
> [!INDICATION]
> Repérer le point le plus haut et le point le plus bas de la courbe du DT4. L’axe ne porte qu’un nom de mois sur trois, mais chaque point correspond à un mois.

#### Solution

Sur les vingt-quatre mois, le sommet se trouve juste après juillet 2024 et le creux juste après octobre 2024. Les lignes correspondantes du DT5 permettent de préciser les productions de 2024.

| Période étudiée | Production éolienne la plus forte | Production éolienne la plus faible |
|---|---|---|
| 2023 | Août | Octobre |
| 2024 | Août, 5 371 MWh | Novembre, 367 MWh |
| Ensemble 2023–2024 | **Août 2024** | **Novembre 2024** |

### Q3.2
> [!INDICATION]
> Le DT5 distingue deux sources de production. Repérer celle qui est renouvelable, puis choisir le dénominateur qui correspond à la période de chaque ligne du DR2.

> [!INDICATION]
> Relire les mots « tout au long de l’année » dans le DT1. Un mois favorable suffit-il à valider cette exigence ?

#### Solution

Le DT5 comptabilise l’électricité d’origine éolienne et celle produite par le diesel. La STEP stocke de l’énergie prélevée sur la production éolienne. Compter une seconde fois l’énergie turbinée conduirait à un double comptage.

La part renouvelable en pourcentage est

$$r=100\,\frac{E_{\text{éolien}}}{E_{\text{totale}}}$$

Pour juillet, par exemple, on divise la production éolienne du mois par la production totale du mois.

$$100\times\frac{4\,911}{6\,119}\simeq80{,}26$$

**DR2 — Part des énergies renouvelables dans la production électrique**

| Période | Production totale (MWh) | Production éolienne (MWh) | Part renouvelable |
|---|---:|---:|---:|
| Juillet 2024 | 6 119 | 4 911 | **80,3 %** |
| Décembre 2024 | 4 560 | 1 921 | **42,1 %** |
| Année 2024 | 63 677 | 31 845 | **50,0 %** |

Juillet atteint le seuil de 80 %. Décembre suffit à montrer que ce seuil n’est pas maintenu tout au long de l’année. La part annuelle est elle aussi inférieure à 80 %. **L’exigence 1.3.1 n’est pas satisfaite.**

> [!PIEGE]
> Les mois n’ont pas tous le même poids. Une moyenne simple des pourcentages mensuels donnerait autant de poids à décembre qu’à juillet, alors que les productions totales sont différentes. Utiliser directement les énergies annuelles.

### Q3.3
> [!INDICATION]
> Associer chaque colonne annuelle du DT5 à son propre facteur d’émission du DT6. Vérifier l’unité d’énergie au dénominateur de ce facteur.

> [!INDICATION]
> Une tonne contient un million de grammes. Écrire séparément le passage des MWh aux kWh et celui des grammes aux tonnes.

#### Solution

Le DT6 donne **956 g de CO₂e/kWh** pour le diesel et **13 g de CO₂e/kWh** pour l’éolien. Pour une production de $E$ MWh, on multiplie par $10^3$ afin d’obtenir des kWh, puis par l’intensité carbone $I$ pour obtenir des grammes de CO₂e. La masse en tonnes vaut donc

$$m=\frac{E\times10^3\times I}{10^6}$$

Il revient au même de prendre les intensités en tonnes de CO₂e par MWh, soit 0,956 pour le diesel et 0,013 pour l’éolien.

| Filière | Énergie annuelle (MWh) | Produit à effectuer | Masse (t de CO₂e) |
|---|---:|---:|---:|
| Diesel | 31 832 | $31\,832\times0{,}956$ | 30 431,392 |
| Éolien | 31 845 | $31\,845\times0{,}013$ | 413,985 |

La masse totale émise est $m_{2024}=m_{\text{diesel}}+m_{\text{éolien}}$.

$$30\,431{,}392+413{,}985=30\,845{,}377\ \mathrm{t\ de\ CO_2e}$$

Le bilan de l’île pour 2024 s’élève à **environ 30 845 t de CO₂e**.

> [!METHODE]
> Les deux filières produisent presque autant d’électricité. Le diesel émet environ 74 fois plus de CO₂e par kWh. On doit donc retrouver à peu près ce facteur entre les deux masses annuelles.

### Q3.4
> [!INDICATION]
> Imaginer que la centrale diesel livre exactement la même quantité totale d’électricité que les deux filières réunies en 2024. Identifier ensuite la différence à comparer au seuil du DT1.

#### Solution

La production à assurer reste de 63 677 MWh. Avec le seul diesel, la masse émise en tonnes de CO₂e vaut $m_{\text{tout diesel}}=E_{\text{totale}}I_{\text{diesel}}$ lorsque l’intensité est exprimée en tonnes par MWh.

$$63\,677\times0{,}956=60\,875{,}212\ \mathrm{t\ de\ CO_2e}$$

La réduction est la différence entre les émissions de référence et les émissions constatées.

$$G=m_{\text{tout diesel}}-m_{2024}$$

$$60\,875{,}212-30\,845{,}377=30\,029{,}835\ \mathrm{t\ de\ CO_2e}$$

Les **30 030 t de CO₂e évitées** dépassent les 17 500 t demandées. **L’exigence 1.1.1 est respectée**, même avec une part renouvelable limitée à la moitié de la production.

> [!METHODE]
> On peut contrôler le résultat en isolant l’électricité qui change de source. Chaque MWh éolien évite la différence entre les intensités du diesel et de l’éolien, soit 0,943 t de CO₂e. Le produit de 31 845 par 0,943 redonne le gain annuel.

## Partie 4 — La technologie V2G peut-elle répondre à l’accroissement de l’autonomie énergétique de l’île ?

Le V2G (*Vehicle-to-Grid*) permet à une voiture raccordée de restituer de l’électricité au réseau. On évalue ce qu’une batterie peut encore livrer après un aller-retour, puis on passe à l’échelle de l’île.

**Rappel de cours.** À vitesse constante en ligne droite, les forces se compensent. Pour une force motrice parallèle au déplacement, la puissance mécanique vaut $P=Fv$. L’énergie consommée durant un trajet est le produit de la puissance moyenne par la durée.

### Q4.1
> [!INDICATION]
> Une pente en pourcentage rapporte un dénivelé à une distance horizontale. Quelle fonction trigonométrique représente ce rapport dans un triangle rectangle ?

> [!INDICATION]
> Conserver l’angle en mémoire dans la calculatrice. Sur le schéma du DT7, repérer toutes les forces qui s’opposent à la montée.

#### Solution

Une pente de 5 % correspond à une élévation de 5 m pour 100 m horizontaux. À partir de $p=100\tan\alpha$, on obtient

$$\alpha=\arctan\left(\frac{5}{100}\right)$$

L’angle vaut environ **2,862°**. La composante du poids le long de la route est dirigée vers le bas. Le sujet note $P_x$ son intensité positive.

$$P_x=mg\sin\alpha$$

$$1\,500\times9{,}81\times\sin(\arctan(0{,}05))\simeq\boxed{734{,}8\ \mathrm{N}}$$

Pour conserver sa vitesse, la voiture doit compenser cette force, la traînée de l’air et la résistance totale au roulement donnée par le DT7.

$$F_{\text{motrice}}=F_{\text{traînée}}+F_{\text{roulement}}+P_x$$

$$55{,}5+178+734{,}8=\boxed{968{,}3\ \mathrm{N}}$$

> [!PIEGE]
> Arrondir d’abord l’angle à 3° ferait monter la composante du poids à environ 770 N. On évite cette erreur en composant directement le sinus et l’arctangente.

### Q4.2
> [!INDICATION]
> Relever la force imposée dans le paragraphe qui précède la question. Convertir la vitesse pour obtenir une puissance en watts.

> [!INDICATION]
> Repérer l’entrée et la sortie de l’ensemble batterie–roues. Laquelle doit recevoir la puissance la plus grande pour compenser les pertes ?

#### Solution

On repart de **1 000 N**, valeur fixée pour cette question. Une heure contient 3 600 secondes et un kilomètre 1 000 mètres. La vitesse de 40 km/h vaut donc environ 11,11 m/s.

La puissance délivrée aux roues est $P=F_{\text{motrice}}v$.

$$1\,000\times\frac{40}{3{,}6}\simeq\boxed{11\,111\ \mathrm{W}}$$

Le rendement global s’écrit $\eta=P/P_e$. La puissance électrique nécessaire est donc $P_e=P/\eta$.

$$\frac{1\,000\times40}{3{,}6\times0{,}80}\simeq\boxed{13\,889\ \mathrm{W}}$$

Les roues reçoivent environ **11,1 kW** pour **13,9 kW** fournis électriquement. L’écart représente les pertes.

### Q4.3
> [!INDICATION]
> Utiliser la puissance électrique moyenne mesurée pour le trajet aller. Choisir ses unités et celles du temps pour obtenir directement des kWh.

> [!INDICATION]
> Distinguer la fraction économisée au retour, la fraction consommée au retour et la fraction de la batterie qui doit rester chargée.

#### Solution

La mesure à l’aller donne 14 000 W, soit 14 kW, pendant $25/60$ d’heure. L’énergie nécessaire à l’aller est $W_{\text{aller}}=P_{\text{moy}}\Delta t$.

$$14\times\frac{25}{60}\simeq\boxed{5{,}83\ \mathrm{kWh}}$$

Le trajet retour économise 35 % de l’énergie de l’aller. Il en consomme donc 65 %.

$$W_{\text{retour}}=(1-0{,}35)W_{\text{aller}}$$

$$0{,}65\times14\times\frac{25}{60}\simeq\boxed{3{,}79\ \mathrm{kWh}}$$

Les deux trajets consomment ensemble $1{,}65\,W_{\text{aller}}$, soit **9,625 kWh** en gardant les valeurs non arrondies. Pour une batterie pleine au départ, 20 % de la capacité doivent rester en réserve.

| Poste du bilan | Énergie (kWh) |
|---|---:|
| Batterie pleine | 41 |
| Réserve minimale à conserver | 8,2 |
| Énergie mobilisable avant déplacement | 32,8 |
| Énergie utilisée en circulation | 9,625 |

L’énergie qui peut encore être restituée au réseau vaut

$$W_{\text{rest}}=0{,}80\,E_{\text{batterie}}-W_{\text{aller}}-W_{\text{retour}}$$

$$32{,}8-9{,}625=\boxed{23{,}175\ \mathrm{kWh}}$$

La voiture peut donc fournir **environ 23,2 kWh** au réseau dans ces conditions.

> [!PIEGE]
> Après le retour, la batterie contient encore 31,375 kWh. En restituer la totalité ferait passer la charge sous la réserve de 8,2 kWh. La limite de décharge et le rendement de Q4.2 sont deux données distinctes, même si toutes deux valent 80 %.

### Q4.4
> [!INDICATION]
> Travailler sur la durée supplémentaire visée. Convertir la puissance moyenne en kW pour pouvoir diviser l’énergie calculée par celle d’une voiture.

> [!INDICATION]
> Quand on demande un nombre minimal d’équipements, tester la capacité totale obtenue avec l’entier juste en dessous du quotient.

#### Solution

Deux jours supplémentaires représentent 48 h. Pour cette étude, la puissance moyenne est de 5,2 MW, soit 5 200 kW. Le supplément d’énergie est $W_{\text{supp}}=P_{\text{moy}}\Delta t$.

$$5\,200\times48=\boxed{249\,600\ \mathrm{kWh}}$$

L’énoncé retient une moyenne de **23 kWh par véhicule**. Le nombre minimal $N$ doit vérifier $23N\geq249\,600$.

$$\frac{249\,600}{23}\simeq10\,852{,}17$$

Avec 10 852 voitures, on ne disposerait que de 249 596 kWh. Il manquerait encore 4 kWh. Il faut donc **10 853 voitures**, qui fourniraient 249 619 kWh.

Ce nombre représente près de 99 voitures raccordées pour 100 habitants, sur une population de 11 000 habitants. Même sans pertes supplémentaires, cela supposerait que presque chaque habitant dispose d’une voiture électrique pouvant restituer sa réserve. **Le V2G seul paraît irréaliste pour assurer ces deux jours supplémentaires.**

## Partie 5 — Comment le système d’information permet-il la supervision du parc éolien ?

Le centre de contrôle doit pouvoir identifier chaque éolienne et interpréter ses mesures. Le DT8 fournit le plan d’adressage. Le DT9 décrit la conversion d’une donnée numérique en température.

**Rappel de cours.** Une adresse IPv4 compte 32 bits répartis en quatre octets. Le nombre qui suit la barre oblique dans la notation CIDR indique combien de bits, à partir de la gauche, appartiennent au préfixe réseau.

### Q5.1
> [!INDICATION]
> L’éolienne 5 possède deux interfaces. Suivre sur le DT8 le trait qui la relie au même réseau que le serveur exploitant, puis lire l’adresse située près de l’éolienne.

#### Solution

Le réseau exploitant relie les éoliennes au centre de contrôle. Le DT8 l’identifie par `172.16.32.0/20`. L’interface de l’éolienne 5 raccordée à ce réseau porte l’adresse **`172.16.32.25/20`**.

L’adresse `172.16.16.42/20` correspond à l’autre interface, côté installateur. L’adresse `172.16.32.1/20` appartient au serveur exploitant.

### Q5.2
> [!INDICATION]
> Répartir les bits du préfixe entre les quatre octets du masque. Dans quel octet se trouve la frontière entre le réseau et les machines ?

> [!INDICATION]
> Conserver les bits réseau de l’adresse de base. Placer tous les bits d’hôte à zéro, puis tous à un. Les adresses des machines se situent entre ces deux bornes.

#### Solution

Le préfixe `/20` remplit deux octets et les quatre premiers bits du troisième. Le masque contient donc vingt bits à 1 suivis de douze bits à 0.

```text
Masque binaire    11111111.11111111.11110000.00000000
Masque décimal    255.255.240.0
```

La valeur du troisième octet du masque s’obtient en additionnant les poids des quatre bits de gauche.

$$128+64+32+16=240$$

Le masque est **`255.255.240.0`**. Le troisième octet de l’adresse réseau est 32, soit `00100000` en binaire. Les quatre premiers bits `0010` sont fixes. En faisant varier les quatre suivants, on passe de `00100000` à `00101111`, soit de 32 à 47. Tout le dernier octet est libre.

| Rôle | Troisième octet | Quatrième octet | Adresse |
|---|---|---|---|
| Réseau | `00100000` | `00000000` | `172.16.32.0` |
| Première machine | `00100000` | `00000001` | **`172.16.32.1`** |
| Dernière machine | `00101111` | `11111110` | **`172.16.47.254`** |
| Diffusion | `00101111` | `11111111` | **`172.16.47.255`** |

> [!METHODE]
> Le pas des sous-réseaux dans le troisième octet vaut $256-240$, soit 16. Le réseau suivant commence donc à `172.16.48.0`, ce qui correspond au réseau de gestion du DT8. L’adresse qui précède immédiatement ce début est l’adresse de diffusion recherchée.

### Q5.3
> [!INDICATION]
> Compter tous les bits libres du masque de Q5.2, y compris ceux du troisième octet. Retirer les combinaisons qui ont un rôle particulier dans le sous-réseau.

#### Solution

Il reste 12 bits d’hôte. Ces bits codent $2^{12}$ adresses, soit 4 096 possibilités. Dans ce sous-réseau, deux adresses sont réservées, l’une pour désigner le réseau et l’autre pour la diffusion.

$$N_{\max}=2^{32-20}-2$$

$$4\,096-2=\boxed{4\,094\ \text{machines}}$$

Le DT1 demande de pouvoir connecter jusqu’à 2 500 machines par réseau. Le plan d’adressage offre 1 594 adresses de plus que ce besoin. **L’exigence 1.5.1 est respectée.**

### Q5.4
> [!INDICATION]
> Écrire les puissances de deux sous les huit bits reçus. Une fois l’entier calculé, le reporter sur l’axe horizontal du DT9.

> [!INDICATION]
> La caractéristique est une droite qui passe par l’origine. Utiliser un deuxième point bien lisible pour retrouver la température par proportionnalité.

#### Solution

Chaque chiffre à 1 apporte son poids dans la valeur décimale.

| Poids | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bit reçu | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 1 |

$$64+32+4+2+1=\boxed{103}$$

Le DT9 associe 0 °C au code 0 et 100 °C au code 200. Chaque unité du code représente donc 0,5 °C. La température en degrés Celsius pour le code $n$ s’écrit $T=0{,}5n$.

$$0{,}5\times103=\boxed{51{,}5\ ^\circ\mathrm{C}}$$

On lit ainsi **environ 52 °C**, en dessous du seuil d’alerte de 80 °C. **Aucun échauffement anormal du réducteur n’est détecté à cet instant.**

> [!PIEGE]
> Comparer directement 103 à 80 conduirait à déclencher une fausse alerte. Une comparaison valable porte sur deux températures, ou sur deux codes obtenus avec la même loi de conversion.

## Partie spécifique (6 points) — Systèmes d’information et numérique

**Système d’information du parc éolien**

## Partie A — Comment acquérir et traiter la vitesse et la direction du vent ?

L’anémomètre exploite la différence entre les durées de propagation d’une onde sonore dans deux sens opposés. L’étude suit la mesure depuis les transducteurs jusqu’à l’affichage sur le moniteur série.

**Rappel de cours.** Deux composantes orthogonales définissent un vecteur. Les composantes portent l’information de sens. La norme donne la vitesse, et un angle mesuré à partir d’un axe de référence précise la direction.

### QA.1
> [!INDICATION]
> Dans le DTS1, distinguer ce que le capteur mesure, ce qu’il élabore à partir de plusieurs mesures et ce qu’il transmet à l’extérieur.

#### Solution

D’après le DTS1, le capteur ultrasonore mesure la vitesse et la direction du vent **deux fois par seconde**. Son traitement intégré calcule notamment les moyennes sur deux et dix minutes ainsi que les vitesses maximales et les directions associées. Il prend en charge le protocole **CIBus** et transmet les valeurs à un afficheur.

**Le capteur assure l’acquisition, le calcul et la communication.** Le calculateur de l’éolienne peut utiliser directement des informations élaborées à partir des mesures.

### QA.2
> [!INDICATION]
> Sur un axe donné, comparer les vitesses de propagation dans les deux sens. En quoi le passage de l’onde dans le sens du vent diffère-t-il du trajet inverse ?

> [!INDICATION]
> Le DTS1 donne la formule pour une distance en mètres. Mettre les durées dans l’unité compatible avec un résultat en mètres par seconde avant de prendre leurs inverses.

#### Solution

Sur chaque axe, les vitesses apparentes de l’onde sont $L/T_1$ et $L/T_2$. Le vent augmente l’une et diminue l’autre de la même quantité dans le modèle du sujet. Leur différence élimine la vitesse du son et vaut deux fois la composante recherchée. On retrouve la relation du DTS1.

$$V=\frac{L}{2}\left(\frac{1}{T_1}-\frac{1}{T_2}\right)$$

La distance de 200 mm vaut 0,20 m. Une durée de 576,53 µs s’écrit $576{,}53\times10^{-6}\ \mathrm{s}$. Sur l’axe nord-sud, on obtient en m/s

$$V_{NS}=\frac{0{,}20}{2}\left(\frac{1}{576{,}53\times10^{-6}}-\frac{1}{600{,}42\times10^{-6}}\right)$$

Sur l’axe est-ouest, on peut mettre en facteur le million qui apparaît dans les inverses des durées.

$$V_{EW}=0{,}10\times10^6\left(\frac{1}{568{,}26}-\frac{1}{609{,}66}\right)$$

**DRS1 — Vitesse des composantes du vent**

| Axe | $T_1$ (µs) | $T_2$ (µs) | Vitesse (m/s) |
|---|---:|---:|---:|
| N–S | 576,53 | 600,42 | **6,90** |
| E–W | 568,26 | 609,66 | **11,95** |

> [!METHODE]
> Sans vent, un son se propageant à 340 m/s parcourt 0,20 m en environ 588 µs. Sur chaque axe, la durée la plus courte et la durée la plus longue encadrent bien cette valeur.

### QA.3
> [!INDICATION]
> Pour choisir le sens des flèches, suivre sur la figure de l’anémomètre le trajet dont la durée est la plus courte. Répéter le raisonnement sur l’autre axe.

> [!INDICATION]
> Utiliser l’arrondi à l’entier supérieur uniquement pour le dessin. Les deux vecteurs ont la même origine. La règle du parallélogramme permet de les additionner.

#### Solution

Sur l’axe nord-sud, le son va plus vite de N vers S. Sur l’axe est-ouest, le trajet le plus rapide va de E vers W. L’air se déplace donc **vers le sud et vers l’ouest**. Les graduations du DRS1 correspondent chacune à 1 m/s.

1. Du centre $O$, tracer $\vec V_{NS}$ sur **7 graduations vers le sud**, jusqu’au point $A$.
2. Du même centre, tracer $\vec V_{EW}$ sur **12 graduations vers l’ouest**, jusqu’au point $B$.
3. Tracer l’horizontale passant par $A$ et la verticale passant par $B$. Noter $R$ leur intersection et tracer la flèche de $O$ vers $R$.

```text
                                 N
                                 │
Ouest    B ◀─────────────────────O    Est
           ·                  ╱  │
           ·               ╱     │
           ·            ╱        │
           ·         ╱           │
           ·      ╱              │
           ·   ╱                 │
         R ↙·····················▼ A
                                 S
```

La résultante $\vec V_r=\vec V_{NS}+\vec V_{EW}$ pointe **vers le sud-ouest**. Son extrémité est à 12 graduations à gauche et 7 en dessous de $O$.

### QA.4
> [!INDICATION]
> Pour la norme, reprendre les composantes calculées avant l’arrondi du dessin et appliquer le théorème de Pythagore.

> [!INDICATION]
> La rose des vents indique d’où vient le vent. Prolonger la droite support de la résultante du côté opposé à sa pointe. Pour un angle mesuré à partir du nord, quel côté du triangle est adjacent ?

#### Solution

Dans le triangle rectangle, le carré de la longueur de la diagonale est la somme des carrés des longueurs des deux côtés.

$$V_r=\sqrt{V_{NS}^2+V_{EW}^2}$$

$$\sqrt{6{,}90^2+11{,}95^2}\simeq\boxed{13{,}8\ \mathrm{m\,s^{-1}}}$$

Un mètre par seconde représente 3,6 kilomètres par heure.

$$13{,}8\times3{,}6\simeq\boxed{49{,}7\ \mathrm{km\,h^{-1}}}$$

Le vent souffle donc à environ **50 km/h**. Sa provenance est dans le quadrant nord-est. Depuis l’axe nord, le côté adjacent a pour longueur $V_{NS}$ et le côté opposé a pour longueur $V_{EW}$.

$$\tan\theta=\frac{V_{EW}}{V_{NS}}$$

$$\arctan\left(\frac{11{,}95}{6{,}90}\right)\simeq\boxed{60^\circ}$$

Sur le DRS1, marquer l’arc **du nord vers l’est jusqu’à la graduation 060°**, sur le prolongement de la diagonale. Le sens de déplacement de l’air est à 180° de cette provenance, soit **240°** sur la rose.

> [!PIEGE]
> L’angle entre la résultante et l’horizontale ouest vaut environ 30°. Les deux angles aigus du triangle sont complémentaires. Pour répondre par rapport au nord, il faut prendre l’angle mesuré depuis la verticale.

### QA.5
> [!INDICATION]
> Le DTS3 décrit plusieurs champs de cinq chiffres. Repérer d’abord celui qui correspond à la durée de moyennage demandée, puis appliquer les deux échelles indiquées.

#### Solution

Après le champ de version et d’état, on repère les trois premiers groupes de cinq chiffres de la capture.

| Champ du DTS3 | Valeur lue | Grandeur décrite |
|---|---|---|
| `DDVV1` | `30113` | Vent moyen sur dix minutes |
| `DDVV2` | `22165` | Maximum instantané des dix dernières minutes |
| `DDVV3` | **`31128`** | Vent moyen sur deux minutes |

Le groupe recherché est `31128`. Les deux premiers chiffres codent des dizaines de degrés et les trois derniers des dixièmes de m/s.

$$31\times10^\circ=\boxed{310^\circ}$$

$$128\times0{,}1=\boxed{12{,}8\ \mathrm{m\,s^{-1}}}$$

La capture a été prise au hasard. Cette moyenne sur deux minutes peut donc différer du vent instantané calculé à partir des temps de QA.2.

### QA.6
> [!INDICATION]
> Repérer les quatre emplacements à compléter sur le DRS2. Choisir un type qui conserve les décimales pour la vitesse et un type adapté à une direction donnée au degré près.

> [!INDICATION]
> Reprendre les calculs de QA.4 en les écrivant avec les opérateurs du DTS4. Pour l’angle, vérifier l’ordre des deux composantes dans le quotient.

#### Solution

La variable `vitesse` est un réel de type `float`. La variable `direction` est un entier de type `integer`. On exprime le résultat de `arctan` en degrés et `arrondir` donne l’entier le plus proche. Les durées mesurées sont en microsecondes.

**DRS2 — Pseudo-code complété**

```text
FONCTION Calcul
    distance ← 0.2
    vitesse : float
    direction : integer

    T_NS_aller ← lireTempsNordSud()
    T_NS_retour ← lireTempsSudNord()
    T_EW_aller ← lireTempsEstOuest()
    T_EW_retour ← lireTempsOuestEst()

    T1 ← T_NS_aller / 1000000
    T2 ← T_NS_retour / 1000000
    T3 ← T_EW_aller / 1000000
    T4 ← T_EW_retour / 1000000

    V_NS ← (distance / T1 - distance / T2) / 2
    V_EW ← (distance / T3 - distance / T4) / 2
    vitesse ← racine(V_NS^2 + V_EW^2)
    direction ← arrondir(arctan(V_EW / V_NS))
FIN FONCTION
```

Les temps de l’axe E–W, appelés $T_1$ et $T_2$ sur la deuxième ligne du DRS1, deviennent `T3` et `T4` dans l’algorithme. Avec les quatre mesures proposées, le calcul donne **13,8 m/s et 60°**.

> [!METHODE]
> Si la fonction d’arctangente renvoie des radians, multiplier son résultat par $180/\pi$ avant l’arrondi. Le quotient du DRS2 convient aux deux composantes positives de cette mesure. Sur un tour complet, il faudrait aussi tenir compte de leurs signes et du cas où la composante nord-sud est nulle.

### QA.7
> [!INDICATION]
> Identifier la liaison vers le capteur et celle vers le moniteur série. Repérer l’ordre des broches de réception et d’émission dans le commentaire de la ligne 4.

> [!INDICATION]
> Observer les instructions qui suivent les lignes d’affichage à compléter. Elles ajoutent déjà l’unité et le retour à la ligne. Vérifier enfin dans quelle unité s’exprime la durée de l’attente.

#### Solution

**DRS3 — Programme Arduino complété.** Le capteur calcule les valeurs. Le programme fourni reçoit une ligne de texte contenant `SPD:` puis `DIR:`, avec un caractère de séparation entre la vitesse et le second marqueur. Il extrait les deux valeurs et les affiche sur le moniteur série.

```cpp
#include <SoftwareSerial.h>

SoftwareSerial capteurSerial(10, 11);  // Réception, puis émission

void setup() {
    Serial.begin(9600);
    capteurSerial.begin(9600);
    Serial.println("Demarrage du capteur de vent...");
}

void loop() {
    if (capteurSerial.available()) {
        String trame = capteurSerial.readStringUntil('\n');
        int indexSPD = trame.indexOf("SPD:");
        int indexDIR = trame.indexOf("DIR:");

        String vitesse = trame.substring(indexSPD + 4, indexDIR - 1);
        String direction = trame.substring(indexDIR + 4);

        Serial.print("Vitesse : ");
        Serial.print(vitesse);
        Serial.println(" m/s");

        Serial.print("Direction : ");
        Serial.print(direction);
        Serial.println("°");
    }
    delay(1000);
}
```

Les six compléments se placent aux lignes suivantes du DRS3 à rendre.

| Ligne | Élément ajouté | Rôle |
|---|---|---|
| 4 | `10, 11` | Broches RX puis TX de la liaison avec le capteur |
| 8 et 11 | `9600` dans chacun des deux appels | Débit commun aux deux liaisons, en bauds |
| 32 | `Serial.print(vitesse);` | Afficher la valeur avant l’unité m/s |
| 36 | `Serial.print(direction);` | Afficher la valeur avant le symbole du degré |
| 40 | `delay(1000);` | Attendre 1 000 ms, soit une seconde |

> [!PIEGE]
> Le programme suppose que la ligne reçue contient les deux marqueurs `SPD:` et `DIR:`. La trame CIBus de QA.5 utilise des champs positionnels et ne contient pas ces marqueurs. Son décodage direct demanderait un autre traitement.

## Partie B — Comment assurer la communication des données dans une éolienne ?

Le PC104 Top Control Panel se trouve dans la nacelle. Deux liaisons le relient aux capteurs de la nacelle et de la tour. Une troisième le relie au PC104 Hub, le calculateur du nez de l’éolienne.

**Rappel de cours.** Le modèle OSI sépare les fonctions de communication. La couche physique concerne les signaux et le support. La liaison de données organise les échanges de trames. La couche application décrit les services utilisés par les équipements.

### QB.1
> [!INDICATION]
> Dans la colonne des protocoles du DTS2, repérer Modbus et lire sur la même ligne le nom et le numéro de la couche correspondante.

#### Solution

Le DTS2 classe **Modbus en couche 7, Application**. À ce niveau, le protocole définit par exemple la manière dont le calculateur demande la lecture d’une grandeur et dont le capteur lui répond. Le mode RTU précise la transmission de ces messages sur une liaison série.

### QB.2
> [!INDICATION]
> Compter séparément les récepteurs de chaque ligne du DRS4. Inclure tous les types de capteurs raccordés à une même ligne.

> [!INDICATION]
> Dans le DTS5, comparer chaque effectif à la limite par ligne des trois standards. Retenir toutes les possibilités qui satisfont ce critère.

#### Solution

Le DTS5 admet un seul récepteur en RS-232, dix en RS-422 et trente-deux en RS-485. Le PC104 Top Control Panel joue le rôle du pilote dans ce décompte.

**DRS4 — Liaisons série du Modbus RTU**

| Ligne | Calcul du nombre de récepteurs | Conclusion selon le DTS5 |
|---|---|---|
| Nacelle | 12 accéléromètres et 1 microphone, soit **13** | **RS-485 seule**. Les limites de 1 et de 10 sont dépassées, celle de 32 est suffisante. |
| Tour | **5** accéléromètres | **RS-422 ou RS-485**. Les limites de 10 et de 32 conviennent. |

On peut donc choisir **RS-485 sur les deux lignes** pour utiliser le même type d’interface. La RS-422 convient aussi à la tour selon le critère du nombre de récepteurs.

> [!PIEGE]
> Les deux groupes aboutissent au même calculateur, mais empruntent deux liaisons distinctes. Les additionner conduirait à écarter à tort une possibilité pour la tour.

### QB.3
> [!INDICATION]
> Dans le DTS6, comparer le format du connecteur de chaque carte avec celui du calculateur. Vérifier ensuite les interfaces citées pour les capteurs et pour le calculateur du nez.

#### Solution

La carte doit pouvoir s’enficher sur le PC104 Top Control Panel. Elle doit assurer deux lignes de capteurs et une communication CAN avec le PC104 Hub.

| Famille du DTS6 | Interface de carte indiquée | Conséquence |
|---|---|---|
| PCL-841 | ISA | Le format PC/104 demandé n’est pas indiqué. |
| PCI-1680U | PCI universel | Le format PC/104 demandé n’est pas indiqué. |
| **PCM-3680/I** | PC/104 ou PCI-104 selon la variante | L’en-tête de cette famille mentionne à la fois CAN et RS-422/485. |

**Le choix attendu est la famille PCM-3680/I.** La rubrique de commande du DTS6 distingue toutefois la PCM-3680 à quatre ports RS-422/485 et la PCM-3680I à deux ports CAN. La fiche ne garantit donc pas que les trois liaisons puissent fonctionner simultanément sur une seule carte.

### QB.4
> [!INDICATION]
> Retrouver CAN-bus dans la colonne de droite du DTS2. Suivre cette ligne jusqu’à la colonne où les couches sont numérotées.

#### Solution

Le **bus CAN relève de la couche 2, Liaison de données**, dans le DTS2. Cette couche gère les échanges locaux de trames entre le calculateur de la nacelle et celui du nez, notamment l’accès au support partagé.

### QB.5
> [!INDICATION]
> Pour chaque ligne du DRS5, se demander qui peut prendre l’initiative d’une transmission. Le fait que plusieurs équipements puissent répondre ne suffit pas à les rendre tous maîtres.

#### Solution

En Modbus RTU, le calculateur maître interroge les capteurs et les esclaves répondent aux requêtes. L’initiative appartient à un seul équipement. En CAN, le fonctionnement est multi-maître. L’un ou l’autre des calculateurs peut commencer une transmission lorsque le bus est libre.

**DRS5 — Types de communication des liaisons série**

| Équipements reliés au PC104 Top Control Panel | Protocole et organisation | Type |
|---|---|---|
| Accéléromètres et microphone de la nacelle | Modbus RTU, maître/esclave | **Hiérarchique** |
| Accéléromètres de la tour | Modbus RTU, maître/esclave | **Hiérarchique** |
| PC104 Hub | CAN, multi-maître | **Distribué** |

## Bilan

- **Énergie et puissance.** À El Hierro, la STEP peut couvrir la pointe de 7,5 MW. Pour calculer son autonomie, il faut aussi connaître la réserve en MWh et la consommation moyenne. Ces deux vérifications se retrouvent dans toute étude de stockage.
- **Émissions.** Comparer les deux scénarios à production égale. Les 50,0 % d’éolien en 2024 évitent environ 30 030 t de CO₂e. Les deux exigences conduisent donc à des conclusions différentes.
- **Dimensionnement.** Retrancher les usages et la réserve de sécurité avant de compter les batteries disponibles. Quand l’équipement est indivisible, vérifier que l’entier choisi fournit bien l’énergie requise.
- **Mesure.** Avant tout calcul, relever les unités et le sens des axes. Après le calcul, vérifier le sens de la flèche, l’origine de l’angle et les échelles de codage de la trame.
- **Communication.** Pour un sous-réseau IPv4, partir des bits fixes et faire varier tous les bits d’hôte. Pour une liaison série, examiner séparément le nombre de récepteurs, l’interface disponible et la règle qui détermine qui peut émettre.
