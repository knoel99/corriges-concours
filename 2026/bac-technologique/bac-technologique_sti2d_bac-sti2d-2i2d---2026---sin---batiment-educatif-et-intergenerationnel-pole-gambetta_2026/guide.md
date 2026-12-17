# Bac technologique STI2D — 2I2D SIN 2026 — Bâtiment éducatif et intergénérationnel « pôle Gambetta » · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/511a7413377ac718c900a2b14e4f28ac14b2a176#diff-1c92232490375574ce7cb48acfc208abdc6e7670b52c68964bc4611afd0164a4) |

## Présentation du sujet

L’épreuve 26-2D2IDSINME2 dure 3 h 30. Le sujet compte 30 pages numérotées, documents techniques et documents réponses compris. La calculatrice en mode examen ou sans mémoire est autorisée. Les deux parties sont indépendantes, se rédigent sur des copies séparées et peuvent être abordées dans l’ordre choisi. Tous les documents réponses sont à rendre.

- **Partie commune, 14 points et environ 2 h 30.** Les parties 1 et 2 relient les usages du bâtiment et la récupération d’eau à la démarche de développement durable. La partie 3 compare les apports de chaleur et l’effet des protections solaires. La partie 4 traite les conditions logiques de commande et le décodage des trames. La partie 5 reprend un argument documenté pour chacun des trois piliers.
- **Partie spécifique SIN, 6 points et environ 1 h.** La partie A compare les technologies de mesure du CO₂. La partie B suit l’information du capteur jusqu’à l’alerte et à la commande. La partie C construit une commande à hystérésis pour la fenêtre de la classe.

Les relevés et calculs courts, notamment en Q1.1, Q2.2 à Q2.5 et QA.1, donnent des réponses rapidement vérifiables. La lecture des algorigrammes et des trames demande de prendre le temps de repérer les branches et de numéroter les octets. Le sujet imprime deux fois le repère 3.7, d’abord pour le calcul de l’élévation de température, puis pour l’analyse des courbes. Pour travailler avec le guidé, tenter chaque question, consulter une indication en cas de blocage, puis reprendre la recherche avant de lire la solution.

## Partie 1 — Quelle est la solution mise en œuvre pour optimiser l’usage du bâtiment ?

**Rappel de cours.** Un diagramme d’exigences associe chaque espace à des usages à satisfaire. Le développement durable examine les effets du projet sur les personnes, sur les ressources et sur les coûts.

### Q1.1

> [!INDICATION]
> Repérer dans le DT1 les usages des trois espaces encore à compléter. Pour chaque espace, chercher si l’accès est réservé à un groupe ou étendu à l’ensemble des utilisateurs.

#### Solution

D’après les usages indiqués dans le DT1, le DR1 se complète ainsi.

| Espace | Enfants et encadrants | Adultes actifs | Personnes âgées |
| --- | :---: | :---: | :---: |
| Centre de loisirs | × | | |
| Atrium | × | × | × |
| Espace de coworking | | × | |
| Club sénior | | | × |
| Groupe scolaire | × | | |
| Restauration collective | × | × | × |

Les enseignants et animateurs sont rattachés à la catégorie « Enfants et encadrants » par le rôle qu’ils exercent dans ces espaces.

### Q1.2

> [!INDICATION]
> Chercher les lieux accessibles aux trois catégories du DR1. Vérifier ensuite dans le DT1 les mentions d’accès pour les espaces extérieurs ou périscolaires.

#### Solution

Dans le DR1, **l’atrium et la restauration collective** réunissent les trois publics. Le DT1 indique aussi que **la ludothèque** est ouverte à tous dès la maternelle et que **l’agora extérieure** est accessible à la population.

### Q1.3

> [!INDICATION]
> Identifier l’effet principal du partage des locaux sur les relations entre les publics.

#### Solution

Cette organisation valorise **le pilier social** du développement durable. Le partage des espaces favorise les rencontres entre générations.

## Partie 2 — Comment valoriser les eaux de pluie ?

**Rappel de cours.** Un débit rapporte une quantité à une durée. Une capacité de nettoyage en mètres carrés par heure et un débit d’eau en litres par minute demandent chacun d’exprimer la durée dans l’unité adaptée.

### Q2.1

> [!INDICATION]
> Repérer dans le DT2 les familles de contaminants, puis les voies par lesquelles les enfants peuvent être exposés.

#### Solution

L’eau de pluie récupérée peut contenir **des agents pathogènes** (bactéries, virus, parasites) et **des polluants chimiques** (pesticides, métaux lourds). Les enfants peuvent y être exposés par ingestion accidentelle ou par inhalation de fines gouttelettes.

### Q2.2

> [!INDICATION]
> Partir du nombre de mètres carrés que le robot traite en une heure. Écrire la proportion qui donne la durée pour la surface de la centrale.

> [!INDICATION]
> Après avoir trouvé des heures décimales, convertir la durée en minutes avec la valeur avant arrondi.

#### Solution

Si $C$ est la capacité de nettoyage du robot et $S$ la surface des panneaux, la durée est donnée par

$$
t=\frac{S}{C}
$$

$$
t=\frac{450}{1120}\,\mathrm{h}
$$

$$
t\simeq 0{,}402\,\mathrm{h}
$$

$$
t=\frac{450}{1120}\times 60\,\mathrm{min}
$$

$$
\boxed{t\simeq 24{,}1\,\mathrm{min}}
$$

Le robot pouvant nettoyer plus de deux fois la surface de la centrale en une heure, une durée inférieure à une demi-heure est cohérente.

### Q2.3

> [!INDICATION]
> Faire correspondre l’unité du débit d’eau du DT3 à celle de la durée de lavage, puis chercher le produit qui donne des litres.

#### Solution

Avec le débit d’eau $d$ du DT3 et la durée en minutes, le volume consommé vaut

$$
V=d\,t
$$

$$
V=12\times \frac{450}{1120}\times 60\,\mathrm{L}
$$

$$
\boxed{V\simeq 289\,\mathrm{L}}
$$

### Q2.4

> [!INDICATION]
> Relever la donnée d’entretien écrite juste avant la question et la fréquence indiquée. Le volume demandé est la somme des consommations sur douze mois.

#### Solution

Avec $N$ nettoyages par an et la consommation moyenne $V_{\mathrm{entretien}}$ de l’énoncé, le volume annuel nécessaire est

$$
V_{\mathrm{annuel}}=N\,V_{\mathrm{entretien}}
$$

$$
V_{\mathrm{annuel}}=2\times 300\,\mathrm{L}
$$

$$
\boxed{V_{\mathrm{annuel}}=600\,\mathrm{L}}
$$

### Q2.5

> [!INDICATION]
> Calculer le volume de pluie qui tombe sur la surface de collecte, puis appliquer l’efficacité du dispositif.

> [!INDICATION]
> Exprimer la capacité de la cuve dans la même unité que le volume récupérable. Vérifier quelle quantité devrait être disponible avant chacun des deux lavages.

#### Solution

Pour une pluviométrie annuelle minimale $p$, une surface de collecte $S_{\mathrm{collecte}}$ et une efficacité $\eta$, la quantité d’eau récupérable sur un an est

$$
V_{\text{réc}}=p\,S_{\mathrm{collecte}}\,\eta
$$

$$
V_{\text{réc}}=480\times 3{,}8\times 0{,}60\,\mathrm{L}
$$

$$
\boxed{V_{\text{réc}}=1\,094{,}4\,\mathrm{L}}
$$

La cuve de $1\,\mathrm{m^3}$ peut contenir **1 000 L à la fois**, soit moins que le volume récupérable sur l’année. **Une cuve pleine suffit pour les deux nettoyages**, qui demandent 600 L au total. La pluviométrie annuelle fournit un bilan de volume. Le stock à chaque date dépend du remplissage effectif de la cuve.

> [!METHODE]
> Suivre le niveau de la cuve entre les soutirages. Pleine avant le premier lavage puis sans nouvelle pluie, elle contient 700 L après le premier nettoyage et 400 L après le deuxième.

## Partie 3 — Comment concevoir le bâti pour un meilleur confort d’été des occupants ?

**Rappel de cours.** Le watt est un joule par seconde. Le transfert thermique par une fenêtre dépend de son coefficient de transmission et de l’écart de température. Le facteur solaire indique la fraction de la puissance solaire incidente qui entre dans la salle à travers le vitrage. Pour relier un apport d’énergie en joules à une variation de température, il faut connaître la masse d’air et sa capacité thermique massique.

### Q3.1

> [!INDICATION]
> Calculer la surface totale des ouvrants. Dans le DT4, choisir le coefficient associé à la fenêtre entière et appliquer l’écart $\theta_e-\theta_i$.

#### Solution

La surface totale des deux fenêtres vaut

$$
S=2\times 0{,}80\times 2{,}15\,\mathrm{m^2}
$$

$$
S=3{,}44\,\mathrm{m^2}
$$

Le DT4 donne le coefficient de transmission de la fenêtre entière $U_w$. La puissance thermique par transmission est

$$
Q=S\,U_w\,(\theta_e-\theta_i)
$$

$$
Q=3{,}44\times 1{,}40\times(34-24)\,\mathrm{W}
$$

$$
\boxed{Q\simeq 48{,}2\,\mathrm{W}}
$$

Avec l’extérieur à $34\,^\circ\mathrm{C}$, cette puissance est **un apport de chaleur à la salle**.

> [!PIEGE]
> Le DT4 fournit deux coefficients. $U_g$ s’applique à la surface du vitrage et $U_w$ à la surface de la fenêtre, cadre compris. Le signe de l’écart de température fixe le sens du transfert.

### Q3.2

> [!INDICATION]
> Reprendre la surface utilisée à la question précédente. Chercher quelle fraction de la puissance reçue entre dans le local.

#### Solution

Avec le facteur solaire $S_g$ et la puissance solaire incidente par unité de surface $I_r$, la puissance solaire transmise à travers les deux ouvrants est

$$
P_s=S\,S_g\,I_r
$$

$$
P_s=3{,}44\times 0{,}65\times 500\,\mathrm{W}
$$

$$
\boxed{P_s=1\,118\,\mathrm{W}}
$$

La puissance solaire reçue par les deux baies vaut $3{,}44\times 500\,\mathrm{W}$, soit 1 720 W. La puissance transmise est une fraction de cette valeur.

### Q3.3

> [!INDICATION]
> Comparer les deux puissances précédentes pour choisir le transfert à réduire en priorité. Dessiner séparément le trajet du soleil direct et celui de la lumière qui éclaire la pièce.

#### Solution

L’apport solaire vaut environ **23 fois** l’apport par transmission. On place **un brise-soleil orientable extérieur** devant les baies ouest, comme l’indique le repère BSO sur le plan. Les lames interceptent le soleil direct avant le vitrage et leur orientation laisse entrer la lumière diffuse pour conserver un éclairage naturel.

```text
Extérieur              Devant la baie       Fenêtre     Salle
Soleil direct       →  Lames orientées ×
Lumière diffuse     →  Entre les lames   →  Vitrage  →  Éclairage naturel
```

Le soleil de l’après-midi est plus bas sur une façade ouest. Des lames que l’on peut orienter permettent d’adapter la protection à l’angle des rayons et de dégager le vitrage lorsque l’ensoleillement faiblit.

### Q3.4

> [!INDICATION]
> Lire l’usage de la salle sur le plan du DT4, puis trouver la catégorie correspondante dans le DT5. Le tableau donne un débit par occupant.

#### Solution

Le DT4 prévoit des activités de danse et de gymnastique. Le DT5 donne pour un local sportif hors piscine **25 m³ d’air neuf par heure et par occupant**. Pour $N$ occupants et un débit unitaire $q_{\mathrm{pers}}$, le débit volumique vaut

$$
q_v=N\,q_{\mathrm{pers}}
$$

$$
q_v=20\times 25\,\mathrm{m^3\,h^{-1}}
$$

$$
\boxed{q_v=500\,\mathrm{m^3\,h^{-1}}}
$$

### Q3.5

> [!INDICATION]
> Passer d’un volume d’air à sa masse à l’aide de la masse volumique, puis d’une heure à une seconde.

#### Solution

On obtient le débit massique en multipliant la masse volumique par le débit volumique exprimé en mètres cubes par seconde.

$$
q_m=\rho_{\mathrm{air}}\,q_v
$$

$$
q_v=\frac{500}{3600}\,\mathrm{m^3\,s^{-1}}
$$

$$
q_m=\frac{1{,}2\times 500}{3600}\,\mathrm{kg\,s^{-1}}
$$

$$
\boxed{q_m\simeq 0{,}167\,\mathrm{kg\,s^{-1}}}
$$

> [!METHODE]
> Vérifier les unités en deux temps. Les mètres cubes se simplifient dans le produit de $\mathrm{kg\,m^{-3}}$ et de $\mathrm{m^3\,h^{-1}}$. Il reste une masse par heure à convertir.

### Q3.6

> [!INDICATION]
> Reprendre le débit massique avec sa valeur avant arrondi. Un écart de température a la même valeur numérique en degrés Celsius et en kelvins.

#### Solution

Avec la valeur de $q_m$ avant arrondi et un écart de température de $10\,\mathrm{K}$, on obtient

$$
D_{\mathrm{Th}}=q_m\,C_{\mathrm{air}}\,\Delta\theta
$$

$$
D_{\mathrm{Th}}=\frac{1{,}2\times 500}{3600}\times 1004\times 10\,\mathrm{W}
$$

$$
\boxed{D_{\mathrm{Th}}\simeq 1{,}67\,\mathrm{kW}}
$$

L’air neuf extérieur, plus chaud que la salle, lui apporte de la chaleur.

Si l’air extérieur est plus frais, l’écart change de signe et la ventilation retire de la chaleur à la salle. C’est le principe exploité par le free-cooling dans la partie suivante.

### Q3.7

> [!INDICATION]
> Relever sur le dessin du DT4 les deux données nécessaires au volume de la salle.

> [!INDICATION]
> Identifier le produit de la masse volumique par le volume. La capacité thermique de cette masse d’air donne l’énergie nécessaire pour l’échauffer d’un degré.

#### Solution

Le plan du DT4 donne une surface au sol de $66\,\mathrm{m^2}$ et une hauteur sous plafond de $2{,}80\,\mathrm{m}$. Le volume utilisé dans le modèle est

$$
V_{\mathrm{air}}=66\times 2{,}80\,\mathrm{m^3}
$$

$$
V_{\mathrm{air}}=184{,}8\,\mathrm{m^3}
$$

$$
\Delta T=\frac{A_{\mathrm{th}}}{\rho_{\mathrm{air}}\,C_{\mathrm{air}}\,V_{\mathrm{air}}}
$$

$$
\Delta T=\frac{1\,080\,000}{1{,}2\times 1004\times 184{,}8}\,^\circ\mathrm{C}
$$

$$
\boxed{\Delta T\simeq 4{,}85\,^\circ\mathrm{C}}
$$

Ce modèle attribue tout l’apport à l’air de la salle. Les températures mesurées dépendent aussi des échanges avec les parois et du renouvellement de l’air.

### Q3.7

> [!INDICATION]
> Identifier les deux courbes par leur légende. À une même heure, comparer leurs ordonnées.

> [!INDICATION]
> Rechercher l’heure où l’écart est le plus marqué et comparer également la température avec protection à la borne supérieure de confort annoncée par le sujet.

#### Solution

On lit les deux températures à la même heure et on retranche la valeur avec protection de la valeur sans protection. **Le matin, le gain est presque nul**, les courbes se superposant jusqu’aux environs de 11 h. **L’après-midi, le gain augmente jusqu’à environ 1,5 °C vers 17 h**, où l’on lit environ 32 °C sans protection et 30,5 °C avec protection.

Les protections extérieures sur les fenêtres exposées, en particulier à l’ouest, réduisent le pic de température. Avec protection, la salle dépasse encore 28 °C. Des ouvrants permettant de ventiler quand l’air extérieur est plus frais complètent cette disposition.

Vers 14 h, on lit environ 30,5 °C sans protection et 29,5 °C avec protection. Cet écart d’environ 1 °C est déjà visible avant le maximum de fin d’après-midi.

## Partie 4 — Comment gérer les équipements pour un meilleur confort d’été ?

**Rappel de cours.** Dans un algorigramme, un « ET » rassemble des conditions toutes nécessaires, alors qu’un « OU » se vérifie dès qu’une condition est vraie. Un système peut conserver son état d’un tour de boucle au suivant. Dans la trame Modbus du dossier, deux chiffres hexadécimaux représentent un octet.

### Q4.1

> [!INDICATION]
> Relever pour chaque sonde les seuils de démarrage et d’arrêt du DT6. Suivre les branches du DR2 pour les placer dans les losanges correspondants.

> [!INDICATION]
> Tester le parcours après une activation quand l’air extérieur devient plus chaud que l’air extrait. Refaire le parcours lorsque seule une autre condition d’arrêt est satisfaite.

#### Solution

Sur le DR2, inscrire **$T_1<T_2$** dans le premier losange. Les tests à droite sont **$T_1>10\,^\circ\mathrm{C}$** puis **$T_2>22\,^\circ\mathrm{C}$**. Les tests à gauche sont **$T_1<9\,^\circ\mathrm{C}$** et **$T_2<20\,^\circ\mathrm{C}$**.

Le DR2 renvoie directement à une nouvelle mesure quand le premier test est faux. Pour appliquer la règle d’arrêt du DT6, le cas $T_1>T_2$ doit conduire à la désactivation. Les deux autres critères d’arrêt doivent également être vérifiés quelle que soit la branche parcourue. La commande conforme au DT6 est donc la suivante.

```text
Si T1 > T2 OU T1 < 9 °C OU T2 < 20 °C
    Désactiver le free-cooling
Sinon, si T1 < T2 ET T1 > 10 °C ET T2 > 22 °C
    Activer le free-cooling
Sinon
    Conserver l’état du free-cooling
Reprendre les mesures
```

> [!METHODE]
> Tracer mentalement deux parcours avec les mêmes mesures, en partant une fois du mode arrêté et une fois du mode actif. Avec $T_1=9{,}5\,^\circ\mathrm{C}$ et $T_2=23\,^\circ\mathrm{C}$, les règles du DT6 maintiennent l’état précédent.

### Q4.2

> [!INDICATION]
> Traiter une colonne du tableau à la fois. Choisir d’abord le seuil ambiant d’après l’occupation, puis vérifier les trois conditions du DT7.

#### Solution

Le DT7 exige une hygrométrie ambiante au plus égale à 75 % et une température extérieure d’au moins 22 °C. La température ambiante doit dépasser 24 °C en occupation ou 28 °C en inoccupation.

| Occupation | Hygrométrie conforme | Extérieur | Ambiance | Rafraîchisseur | Justification |
| --- | --- | ---: | ---: | --- | --- |
| Oui | Oui | 20 °C | 25 °C | **Non** | Extérieur sous le seuil. |
| Oui | Oui | 24 °C | 23,5 °C | **Non** | Ambiance sous le seuil en occupation. |
| Oui | Oui | 28 °C | 26 °C | **Oui** | Les trois conditions sont satisfaites. |
| Non | Oui | 29 °C | 29 °C | **Oui** | Les trois conditions sont satisfaites en inoccupation. |

### Q4.3

> [!INDICATION]
> Découper la partie écrite de la trame en groupes de deux chiffres hexadécimaux. Chercher dans la liste des adresses celle qui figure en tête.

#### Solution

La trame `01 04 00 1E 11 C0` comporte un octet d’adresse, un octet de fonction, deux de données et deux de contrôle. **Elle mesure 6 octets**. Les silences de début et de fin délimitent la trame. L’adresse **`01`** correspond à la **sonde de température de l’air extérieur**.

### Q4.4

> [!INDICATION]
> Isoler le champ Data, puis décomposer ses chiffres hexadécimaux en puissances de 16. Le caractère E est un chiffre de cette base.

#### Solution

Le champ de données `00 1E` vaut en décimal

$$
n=0\times 256+1\times 16+14
$$

$$
\boxed{n=30}
$$

La valeur relevée par la sonde extérieure est **30 °C** dans la lecture retenue par le sujet.

### Q4.5

> [!INDICATION]
> Décomposer le nombre décimal en puissances de deux. Inscrire les bits de l’octet dans l’ordre des poids indiqué sur le DR3.

> [!INDICATION]
> Compter les bits à 1 de la donnée. Choisir le bit de parité qui rend ce nombre pair avec la parité ajoutée.

#### Solution

L’humidité de 20 % est codée par l’octet `14` en hexadécimal.

$$
20=16+4
$$

L’octet vaut **`00010100`**, du bit de poids fort au bit de poids faible. Il contient deux bits à 1, donc le bit de parité paire vaut **0**.

| START | Donnée, MSb vers LSb | Parité | STOP |
| :---: | :---: | :---: | :---: |
| `0` | `00010100` | `0` | `1` |

> [!PIEGE]
> Les huit bits de données et le bit de parité forment l’ensemble sur lequel porte la vérification de parité. START et STOP servent au cadrage de l’octet.

### Q4.6

> [!INDICATION]
> Associer la valeur de la trame de température et celle de la trame hygrométrique aux deux entrées du tableau de fonctionnement.

#### Solution

La trame du DT8 donne 30 °C pour l’air extérieur entrant. Celle du DR3 donne une humidité relative de 20 % à l’entrée de l’Adiabox. À l’intersection de la ligne **20 %** et de la colonne **30 °C** du tableau du DR3, on lit **17,8 °C pour l’air soufflé**.

Dans ces conditions, le refroidissement de l’air dans l’Adiabox vaut

$$
\Delta T=30\,^\circ\mathrm{C}-17{,}8\,^\circ\mathrm{C}
$$

$$
\Delta T=12{,}2\,^\circ\mathrm{C}
$$

Ce résultat décrit le passage de l’air dans l’appareil. L’évolution de la salle dépend des apports thermiques et du débit de soufflage.

### Q4.7

> [!INDICATION]
> Relier chaque mode à ses conditions d’utilisation. Examiner si les trames donnent la température à comparer directement aux bornes de confort de la salle.

#### Solution

Le free-cooling utilise l’air extérieur plus frais dans les conditions du DT6. Le rafraîchisseur peut prendre le relais lorsque le free-cooling est indisponible et que les conditions du DT7 sont remplies. Le soufflage à 17,8 °C illustre son potentiel de refroidissement.

**La stratégie contribue au confort d’été**, sous réserve que la commande applique toutes les conditions de désactivation du DT6. La conformité à la plage de 22 à 28 °C en journée et au maximum de 24 °C la nuit se juge sur la température ambiante. En inoccupation, le seuil de 28 °C de l’Adiabox peut laisser la salle au-dessus de 24 °C.

Par exemple, la nuit, une salle inoccupée à 27 °C avec un air extérieur à 29 °C reste au-dessus de l’objectif de 24 °C. Dans cet état, l’air extérieur est plus chaud que l’air extrait et le seuil ambiant d’activation de l’Adiabox en inoccupation reste hors d’atteinte.

## Partie 5 — Conclusion générale

Pour construire la synthèse, relier une disposition concrète du pôle à son effet sur les usagers, la consommation de ressources ou les charges du bâtiment.

### Q5.1

> [!INDICATION]
> Retenir dans les études précédentes une disposition qui concerne la vie collective, une qui agit sur les ressources et une qui agit sur les dépenses d’exploitation.

#### Solution

- **Pilier social.** L’atrium et la restauration collective favorisent les échanges entre générations.
- **Pilier environnemental.** La récupération d’eau de pluie pour nettoyer les panneaux photovoltaïques permet d’économiser de l’eau potable.
- **Pilier économique.** Le regroupement des trois écoles et la mutualisation des locaux et des services visent à réduire les coûts de fonctionnement.

## Partie A — Pourquoi et comment assurer la surveillance du taux de concentration de CO₂ ?

**Rappel de cours.** Une concentration en ppm se lit en parties par million. Le choix d’un capteur s’appuie sur sa précision et sa durabilité dans le local étudié, ainsi que sur son coût.

### QA.1

> [!INDICATION]
> Consulter les premières lignes du DTS1 pour les effets sur les occupants, puis repérer le seuil concernant une salle occupée en situation ordinaire.

#### Solution

Maintenir un air de qualité préserve **la santé**, améliore **le confort** et favorise **la concentration et la réussite scolaire** des élèves. Selon le DTS1, le seuil acceptable dans la classe est **800 ppm de CO₂**.

Le DTS1 donne aussi 600 ppm dans un contexte particulier lié au COVID. Le seuil de 1 300 ppm du DT5 accompagne le tableau des débits de la partie commune. Chaque valeur répond à un contexte indiqué par le document qui la fournit.

### QA.2

> [!INDICATION]
> Comparer les coûts décrits dans le DTS2. Pour la précision, comparer les écarts annoncés en usage réel dans un local ouvert au public.

> [!INDICATION]
> Conserver les cotations préremplies. Pour les autres cases, faire correspondre les indications de coût, de dérive et de durée de vie à l’échelle du tableau.

#### Solution

Une cotation qualitative cohérente avec le DTS2 et les cases déjà remplies du DRS1 est la suivante.

| Technologie | Type | Coût | Précision en usage | Stabilité ou durabilité |
| --- | --- | :---: | --- | --- |
| Semi-conducteur | Détection de COV, estimation du CO₂ | ++ | −− (jusqu’à ±25 %) | −− (dérive et recalibrage) |
| Spectrométrie infrarouge | Photoacoustique (PAS) | −− | − (jusqu’à ±20 % dans un local ouvert au public) | + (cote du DRS1) |
| Spectrométrie infrarouge | NDIR | ++ | ++ (±3 %) | ++ (environ dix ans pour certains modèles) |

> [!METHODE]
> L’échelle du DRS1 est qualitative. Appuyer les signes choisis sur les écarts chiffrés et sur les conditions d’utilisation, en particulier pour le capteur photoacoustique dont la précision dépend du milieu.

### QA.3

> [!INDICATION]
> Comparer la capacité de chaque technologie à suivre une concentration proche du seuil de la classe au fil du temps. Utiliser ensuite le coût pour étayer le choix.

#### Solution

Le **capteur infrarouge non dispersif (NDIR)** est le mieux adapté selon le DTS2. L’absorption à $4{,}26\,\mathrm{\mu m}$ permet de mesurer directement le CO₂. La précision annoncée de ±3 %, la stabilité et le faible coût de certains modules conviennent à l’usage en classe.

## Partie B — Comment réaliser la gestion de la qualité de l’air dans la salle de classe ?

**Rappel de cours.** Une chaîne d’information acquiert une grandeur, traite la mesure, puis diffuse une information ou transmet une commande. Un octet contient huit bits. Dans un registre codé sur deux octets, l’octet de poids fort indique combien de groupes de 256 sont présents.

### QB.1

> [!INDICATION]
> Suivre les liaisons du DTS3. Relever les blocs qui fournissent des mesures, le bloc qui les exploite et les blocs par lesquels l’alerte est perceptible.

#### Solution

| Fonction du DRS2 | Composants identifiés dans le DTS3 |
| --- | --- |
| Acquérir | Capteur de CO₂ MH-Z16. Le système possède aussi un DHT22 pour la température et l’humidité et un capteur de bruit. |
| Traiter | Carte de commande et de traitement. |
| Communiquer | LED et buzzer pour l’alerte locale, liaison de la carte vers le contrôle centralisé. |

Le servomoteur reçoit la commande d’ouverture et déplace la fenêtre. Il intervient dans l’action sur le local. Les avertisseurs transmettent l’information aux usagers.

### QB.2

> [!INDICATION]
> Suivre les quatre flèches du DRS2 de gauche à droite. Repérer ce qui existe dans le local, ce qui transporte l’octet et ce que reçoit l’usager.

#### Solution

Le MH-Z16 mesure **la concentration de CO₂ dans l’air**, de **0 à 2 000 ppm**. Il transmet un **signal numérique UART**, codé par des niveaux de 0 V et 5 V.

| Position sur le DRS2 | Nature |
| --- | --- |
| Entrée d’Acquérir | Grandeur physique, concentration de CO₂ dans l’air. |
| D’Acquérir vers Traiter | Signal numérique UART. |
| De Traiter vers Communiquer | Signal logique de commande pour les avertisseurs tout ou rien. |
| Sortie de Communiquer | Information d’alerte visuelle ou sonore. |

> [!PIEGE]
> Les deux niveaux de tension de la liaison UART codent une suite de bits qui représente la concentration. La commande de l’avertisseur se décrit par deux états, actif ou inactif.

### QB.3

> [!INDICATION]
> Repérer le code de lecture dans le tableau des commandes du DTS4. Numéroter les octets de la réponse à partir de zéro comme dans le tableau de la réponse UART.

> [!INDICATION]
> Convertir les deux octets de mesure séparément, puis affecter le coefficient 256 à celui qui porte le poids fort.

#### Solution

La commande **`0x86`** demande la lecture de la concentration en CO₂. Selon le DTS4, les octets d’indices 2 et 3, comptés à partir de zéro, donnent le poids fort **`0x01`** et le poids faible **`0xD6`**.

$$
\mathrm{FAIBLE}=13\times16+6
$$

$$
\mathrm{FAIBLE}=214
$$

$$
c_{\mathrm{CO_2}}=(256\,\mathrm{FORT}+\mathrm{FAIBLE})\,\mathrm{ppm}
$$

$$
c_{\mathrm{CO_2}}=(256\times 1+214)\,\mathrm{ppm}
$$

$$
\boxed{c_{\mathrm{CO_2}}=470\,\mathrm{ppm}}
$$

Cette valeur décode le champ de mesure. Le premier octet imprimé est `0x00`, alors que le DTS4 et le programme du DRS5 attendent `0xFF` en tête de trame. Le programme rejetterait donc la trame telle qu’elle est imprimée.

La formule donnée à la fin du DTS4 suffit pour décoder la mesure. Avant d’utiliser cette mesure pour commander la fenêtre, le DRS5 examine également les premiers octets de la réponse.

### QB.4

> [!INDICATION]
> Lire les losanges de gauche à droite en suivant les branches « Non ». Associer les actions les plus fortes à la branche qui contient le plus de cases à compléter.

> [!INDICATION]
> Suivre une mesure qui échoue au premier test. Vérifier si le test central préimprimé peut devenir vrai avec la même mesure. En cas de doublon, chercher dans le graphique du DTS1 le repère associé au renouvellement de l’air.

#### Solution

**La liste du DRS3 ne permet pas à elle seule d’obtenir trois niveaux d’alerte.** Le test « CO₂ > 800 ppm ? » est déjà imprimé dans le losange central. Si l’on place ce même test dans le premier losange et « CO₂ > 600 ppm ? » dans le dernier, le « Non » du premier test rend le « Oui » du deuxième inaccessible.

Le graphique du DTS1 associe **1 200 ppm** à la consigne « Renouveler l’air de la pièce ». On peut donc compléter le premier losange avec ce seuil absent de la liste. Avant d’introduire l’hystérésis de la partie C, on obtient les trois niveaux suivants.

| Losange, de gauche à droite | Actions sur la branche « Oui » |
| --- | --- |
| CO₂ > 1 200 ppm ? | Allumer la LED, activer le buzzer, ouvrir la fenêtre. |
| CO₂ > 800 ppm ? | Allumer la LED, activer le buzzer. |
| CO₂ > 600 ppm ? | Allumer la LED. |

Si tous les tests sont faux, le DRS3 prévoit d’éteindre la LED, de désactiver le buzzer et de fermer la fenêtre. Chaque branche retourne à la lecture de la concentration.

Avec les trois seuils distincts proposés, une mesure qui monte à 850 ppm commande la LED et le buzzer. À 1 250 ppm, la commande d’ouverture s’ajoute aux deux alertes. À la baisse, le DRS3 ne commande explicitement la fermeture qu’à 600 ppm ou moins. La partie C modifie la commande de la fenêtre.

### QB.5

> [!INDICATION]
> Vérifier que la plage de mesure contient les seuils utiles, puis suivre le trajet de la mesure jusqu’à l’action sur la fenêtre.

#### Solution

Le capteur NDIR peut mesurer de part et d’autre des seuils utiles. La carte exploite cette mesure pour prévenir les occupants par la LED et le buzzer et pour commander l’ouverture de la fenêtre, qui permet le renouvellement de l’air. **Le système peut donc gérer l’aération en fonction du CO₂**, avec une trame valide et des seuils distincts pour les alertes. Comme l’alerte sonore précède l’ouverture automatique, le système ne garantit pas à lui seul que la concentration reste inférieure ou égale à 800 ppm. L’efficacité de l’aération se vérifie ensuite sur la diminution mesurée de la concentration.

La concentration de CO₂ sert ici d’indicateur de renouvellement de l’air. Le DTS1 cite plusieurs autres polluants intérieurs, dont la mesure relève d’une instrumentation adaptée.

## Partie C — Comment garantir la ventilation en cas de dépassement du seuil limite ?

**Rappel de cours.** Une commande à hystérésis utilise un seuil à la montée et un autre à la descente. Entre les seuils, la position dépend de l’état précédent. La lecture du graphe se fait en suivant les flèches selon le sens de variation de l’entrée.

### QC.1

> [!INDICATION]
> Retrouver dans le graphique du DTS1 la concentration associée à l’action sur la fenêtre en B.4. Placer un seuil à la même distance de chaque côté.

> [!INDICATION]
> Sur le DRS4, suivre la flèche sur la branche basse quand la concentration augmente. Repérer de la même façon la bascule pendant la descente sur la branche haute.

#### Solution

Le texte du DTS1 fixe le seuil de qualité acceptable à **800 ppm** (A.1). Pour la commande de la fenêtre, on retient le repère de **renouvellement de l’air** du graphique du DTS1, comme en B.4.

$$
\text{seuilOuv}=1\,200\,\mathrm{ppm}
$$

Les deux seuils de commutation sont

$$
\text{seuilBas}=\text{seuilOuv}-100\,\mathrm{ppm}
$$

$$
\boxed{\text{seuilBas}=1\,100\,\mathrm{ppm}}
$$

$$
\text{seuilHaut}=\text{seuilOuv}+100\,\mathrm{ppm}
$$

$$
\boxed{\text{seuilHaut}=1\,300\,\mathrm{ppm}}
$$

Dans le DRS4, reporter **1 100 ppm à gauche**, **1 200 ppm au repère central** et **1 300 ppm à droite**. La transition vers l’état ouvert se fait à droite lorsque la concentration monte au-delà de 1 300 ppm. La transition vers l’état fermé se fait à gauche lorsqu’elle redescend sous 1 100 ppm.

Le DTS1 ne nomme pas explicitement `seuilOuv`. Si l’on prend comme référence les 800 ppm de la question A.1, on obtient 700, 800 et 900 ppm sur le DRS4. Avant l’ajout de l’hystérésis, cette hypothèse confondrait le seuil d’ouverture et celui du buzzer sur le DRS3.

### QC.2

> [!INDICATION]
> Identifier dans le DRS5 l’instruction qui ouvre la fenêtre et celle qui la ferme. Utiliser pour chacune le seuil correspondant et garder les comparaisons strictes.

#### Solution

Les trois blancs du DRS5 reçoivent **`1200`**, **`seuilOuv + 100`** et **`seuilOuv - 100`** dans cet ordre. Les lignes concernées s’insèrent ainsi dans le programme.

```cpp
const int seuilOuv = 1200; // ppm
int co2Value = 0;

void loop() {
  co2Value = lireCO2();
  Serial.print("Concentration CO2 : ");
  Serial.print(co2Value);
  Serial.println(" ppm");

  if (co2Value > seuilOuv + 100) {
    Serial.println(" Seuil dépassé : ouverture de la fenêtre...");
    fenetre.write(90); // position ouverte
  }
  if (co2Value < seuilOuv - 100) {
    Serial.println("Air sain : fermeture de la fenêtre...");
    fenetre.write(0); // position fermée
  }
  delay(5000); // mesure toutes les 5 secondes
}
```

Si l’on retenait la variante à 800 ppm de C.1, seul le premier blanc changerait et les deux tests deviendraient `> 900` et `< 700`.

> [!METHODE]
> Écrire les seuils à partir de la constante de référence permet de déplacer la bande d’hystérésis en modifiant une seule valeur. Les deux tests restent exclusifs pour une même lecture.

### QC.3

> [!INDICATION]
> Imaginer d’abord une concentration qui oscille près du seuil de référence. Puis lui faire franchir successivement les deux seuils de commutation et suivre la position à chaque mesure.

#### Solution

Sur une mesure valide, **la fenêtre s’ouvre au-dessus de 1 300 ppm et se ferme en dessous de 1 100 ppm**. De 1 100 à 1 300 ppm, bornes comprises, la commande conserve la position précédente. Cette bande évite les ouvertures et fermetures répétées quand la concentration oscille autour de 1 200 ppm en restant entre les deux seuils. En cas de trame incomplète ou d’en-tête incorrect, `lireCO2()` renvoie `-1` dans le DRS5. Cette valeur satisfait aussi le test de fermeture. À l’inverse, une trame complète avec un en-tête correct peut donner une valeur supérieure aux 2 000 ppm du capteur sans que le programme la rejette. Il faut donc vérifier la validité de la mesure avant de commander la fenêtre.

En partant fenêtre fermée, une lecture à 1 220 ppm conserve la fermeture. Une lecture à 1 320 ppm commande l’ouverture. Le retour à 1 210 ppm maintient l’ouverture, puis une lecture à 1 090 ppm commande la fermeture.

## Bilan

Dans la partie commune, retenir la différence entre débit et volume, entre volume annuel et stock instantané, puis entre puissance thermique et énergie. Pour contrôler un calcul, fixer d’abord l’unité de la réponse et vérifier le sens physique du résultat. Un débit volumique doit devenir un débit massique avant d’être multiplié par la capacité thermique massique de l’air. Pour juger l’effet d’une protection solaire, lire deux ordonnées à la même heure.

Pour les questions de commande, suivre le même jeu de mesures dans toutes les branches d’un algorigramme et vérifier le sort du système après une activation. En SIN, la lecture d’une trame commence par l’identification des champs et des poids des octets. L’hystérésis se vérifie en suivant une montée puis une baisse de la concentration, en tenant compte de la position de départ et des comparaisons aux bornes.
