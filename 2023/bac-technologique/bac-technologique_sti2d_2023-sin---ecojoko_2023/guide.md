# Bac technologique STI2D — 2023-SIN - Ecojoko 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3de9f809e03a3baccb2d777c541358533c714729#diff-6c529a276a9db1359d7498ef1efc2916349fb7f1bb9fc27f10859f1662c6f7c2) |

## Présentation du sujet

Cet oral de contrôle d’ingénierie, innovation et développement durable (enseignement spécifique SIN) prévoit **une heure de préparation et vingt minutes d’interrogation**, dont dix pour l’exposé initial. La calculatrice est autorisée. L’étude part de la consommation électrique inutile d’un logement et suit la façon dont Ecojoko aide ses occupants à la réduire.

Les quatre premières questions mobilisent la relation entre puissance et énergie, les changements d’unité, la lecture de diagrammes SysML et la comparaison de matériaux sur leur cycle de vie. Les cinq suivantes demandent de décoder un signal FSK puis une trame, de lire des profils de puissance et de compléter leur traitement. Le décodage bit par bit est la tâche la plus minutieuse. En préparation, on peut avancer rapidement sur le bilan énergétique et la coque, puis réserver du temps aux figures 6, 8 et 9. Pour l’exposé, les résultats du bilan, le trajet d’une mesure et un exemple d’identification d’un appareil donnent un fil conducteur.

## Partie relative aux enseignements communs

On passe de la consommation d’un équipement à celle d’un logement, puis à celle de toutes les résidences principales. Les diagrammes SysML aident ensuite à rattacher une fonction à des composants, et le tableau de cycle de vie fournit un critère de choix pour la coque.

### Q1

> [!INDICATION]
> Pour chaque ligne du DTR1, calculez l’énergie d’un appareil sur la durée journalière concernée, puis tenez compte du nombre d’exemplaires.

> [!INDICATION]
> Additionnez les énergies journalières avant de passer à l’année. Vérifiez l’unité donnée par le produit d’une puissance en watts et d’une durée en heures.

#### Solution

Pour une puissance moyenne $P$ pendant une durée $t$, l’énergie est $E=Pt$. On obtient des wattheures en utilisant une puissance en watts et une durée en heures. Les puissances et les durées du tableau s’appliquent à un exemplaire. Chaque produit $Pt$ est donc multiplié par le nombre d’appareils de la catégorie.

| Équipements | Calcul journalier | Énergie journalière (Wh) |
| --- | --- | ---: |
| Box Internet | $1\times30\times22$ | 660 |
| Horloges numériques | $3\times3\times24$ | 216 |
| Chargeurs | $3\times0{,}3\times22$ | 19,8 |
| Divers appareils en veille | $8\times2\times22$ | 352 |

$$
E_{\mathrm{jour}}=(660+216+19{,}8+352)\ \mathrm{Wh}
$$

$$
E_{\mathrm{jour}}=1\,247{,}8\ \mathrm{Wh}
$$

On suppose que la journée type se répète 365 fois. Un kilowattheure contient $1\,000\ \mathrm{Wh}$.

$$
E_{\mathrm{an}}=\frac{365\times1\,247{,}8}{1\,000}\ \mathrm{kWh}
$$

$$
\boxed{E_{\mathrm{an}}\approx455\ \mathrm{kWh}}
$$

> [!PIEGE]
> Pour les chargeurs, les deux heures de recharge expliquent les 22 heures de fonctionnement inutile retenues dans le DTR1. C’est cette dernière durée qui entre dans le calcul.

### Q2

> [!INDICATION]
> Reprenez l’hypothèse annuelle donnée dans l’énoncé de la Q2 et appliquez-la à toutes les résidences principales retenues.

> [!INDICATION]
> L’énergie du DTR2 est donnée par mois. Ramenez les deux énergies à la même durée et à la même unité avant de les comparer.

#### Solution

L’énoncé fixe $E_{\mathrm{inutile}}$ à $450\ \mathrm{kWh}$ annuels par résidence. Pour $N$ résidences, on a

$$
E_{\mathrm{total}}=N E_{\mathrm{inutile}}
$$

Il y a un million de kilowattheures dans un gigawattheure. On en déduit

$$
E_{\mathrm{total}}=\frac{29\,201\,704\times450}{10^6}\ \mathrm{GWh}
$$

$$
\boxed{E_{\mathrm{total}}\approx13\,141\ \mathrm{GWh}}
$$

L’énergie annuelle $E_{\mathrm{r}}$ d’un réacteur se déduit de sa production mensuelle moyenne $E_{\mathrm{mois}}$. Un gigawattheure contient $1\,000\ \mathrm{MWh}$.

$$
E_{\mathrm{r}}=12E_{\mathrm{mois}}
$$

$$
E_{\mathrm{r}}=\frac{12\times500\,000}{1\,000}\ \mathrm{GWh}
$$

$$
E_{\mathrm{r}}=6\,000\ \mathrm{GWh}
$$

$$
N_{\mathrm{eq}}=\frac{E_{\mathrm{total}}}{E_{\mathrm{r}}}
$$

$$
\boxed{N_{\mathrm{eq}}\approx2{,}19}
$$

Le gisement annuel équivaut donc à **la production d’environ 2,2 réacteurs** de ce type. Deux réacteurs fourniraient $12\,000\ \mathrm{GWh}$ par an. Pour couvrir le total annuel avec un nombre entier de réacteurs à la production moyenne du DTR2, il en faudrait **trois**.

> [!METHODE]
> Les mégawatts électriques caractérisent une puissance. Les mégawattheures du DTR2 intègrent déjà le fonctionnement réel sur un mois moyen. Le quotient de deux énergies annuelles donne un nombre de réacteurs équivalents.

### Q3

> [!INDICATION]
> Repérez les trois identifiants dans le diagramme d’exigences. Pour chacun, relevez la grandeur concernée et ce que le système doit en faire.

> [!INDICATION]
> Dans le diagramme de blocs internes, suivez les flèches qui portent les mesures du disjoncteur et celles qui portent les grandeurs de la pièce.

#### Solution

L’exigence **1.1.1** porte sur la puissance absorbée à l’entrée du logement. Les exigences filles 1.1.1.1 et 1.1.1.2 précisent les deux mesures nécessaires, la tension et l’intensité. Dans le DTR4, le **Capteur Ecojoko** acquiert ces grandeurs au disjoncteur principal. Le **Module communicant Ecojoko** les transmet à l’**Assistant Ecojoko**, qui les envoie au serveur via la BOX et Internet. Le bloc **Intelligence Artificielle Ecojoko** reçoit ces mesures du serveur, calcule $P(t)$ et renvoie le résultat.

Les exigences **1.4.1** et **1.4.2** demandent d’acquérir et d’afficher respectivement la température et le taux d’hygrométrie de la pièce. Sur le DTR4, les flèches $T^\circ$ et $H\%$ vont de l’acteur « Intérieur maison » vers l’**Assistant Ecojoko**, puis de l’assistant vers l’utilisateur. **L’Assistant Ecojoko remplit les deux exigences de confort.**

> [!METHODE]
> Pour attribuer une fonction dans un diagramme de blocs internes, comparez les flux d’entrée et de sortie. L’apparition d’une nouvelle grandeur en sortie permet de repérer le bloc qui la produit.

### Q4

> [!INDICATION]
> Choisissez la colonne à comparer à partir du critère nommé dans la question. Relevez ses deux valeurs dans la même unité.

#### Solution

Le tableau de la page 3 compare les impacts du cycle de vie des deux coques. Dans la colonne « Énergie totale consommée », l’ABS vaut $7{,}6\ \mathrm{MJ}$, et le polypropylène vaut $5{,}9\ \mathrm{MJ}$. L’écart s’obtient par différence.

$$
\Delta E=E_{\mathrm{ABS}}-E_{\mathrm{PP}}
$$

$$
\Delta E=1{,}7\ \mathrm{MJ}
$$

**Le polypropylène (PP)** est le matériau à retenir. Le gain de $1{,}7\ \mathrm{MJ}$ porte sur le cycle de vie d’une coque.

## Partie relative à l'enseignement spécifique

On suit un même relevé à deux étapes de la chaîne d’information, d’abord par radio entre le module communicant et l’assistant, puis dans la trame adressée à la BOX. La dernière étape attribue une part de la puissance totale à chaque appareil.

### Q5

> [!INDICATION]
> Sur le DTR4, repérez le flux qui porte une mesure de courant entre les deux blocs concernés par la liaison radio.

> [!INDICATION]
> Sur la figure 6, comptez les oscillations dans chaque intervalle délimité par les pointillés. Utilisez la règle du DTR5 puis isolez les bits de données de chaque octet.

> [!INDICATION]
> Réécrivez les bits de chaque octet en commençant par son bit de poids fort. Convertissez par groupes de quatre bits et assemblez les octets selon l’ordre annoncé par l’énoncé.

#### Solution

Le flux est **$i(t)$ du Module communicant Ecojoko vers l’Assistant Ecojoko**, dans le diagramme de blocs internes du DTR4. Le DTR5 associe une fréquence à chaque bit. Sur un intervalle de la figure 6, trois oscillations correspondent à $28{,}8\ \mathrm{kHz}$, donc au bit `0`. Une oscillation correspond à $9{,}6\ \mathrm{kHz}$, donc au bit `1`.

La figure 5 fixe l’ordre de lecture pour chaque octet, du bit de début (*start*) au bit de fin (*stop*), en passant par les huit bits de données de $b_0$ à $b_7$. Pour écrire le nombre en binaire, on revient à l’ordre des poids décroissants, de $b_7$ à $b_0$.

| Octet | Début | Données reçues de $b_0$ à $b_7$ | Fin | Données de $b_7$ à $b_0$, par groupes de quatre | Valeur hexadécimale |
| --- | --- | --- | --- | --- | --- |
| Poids fort, reçu le premier | `0` | `10000100` | `1` | `0010 0001` | **`0x21`** |
| Poids faible, reçu le second | `0` | `00011111` | `1` | `1111 1000` | **`0xF8`** |

On lit `21` à partir des groupes `0010` et `0001`, puis `F8` à partir des groupes `1111` et `1000`. Le mot complet est `0x21F8`. Si $a$ est la valeur décimale de l’octet de poids fort et $b$ celle de l’octet de poids faible, la valeur numérique exprimée en milliampères est

$$
I_{\mathrm{mA}}=2^8a+b
$$

$$
I_{\mathrm{mA}}=256\times33+248
$$

$$
\boxed{i(t)=8\,696\ \mathrm{mA}}
$$

> [!PIEGE]
> L’ordre des bits se lit à l’intérieur de chaque octet. L’ordre des octets fixe ensuite leur poids dans la valeur sur seize bits. Le premier octet reçu fournit ici le terme pondéré par 256.

### Q6

> [!INDICATION]
> Repérez les codes et les longueurs des deux champs du DTR6, puis prélevez dans la figure 7 les octets qui suivent chaque code.

> [!INDICATION]
> Décodez chaque octet en un caractère avec la table ASCII. Lisez le nombre obtenu dans l’unité du champ avant d’appliquer la relation de puissance instantanée.

#### Solution

Un champ commence par son identifiant, suivi du nombre d’octets prévu dans le DTR6. Pour le courant, on part du code `08` en `0x0049` et on lit les cinq octets suivants. Pour la tension, le code `09` est le dernier octet de la ligne `0040` et sa valeur débute à la ligne `0050`.

| Paramètre | Code | Octets à convertir en caractères | Chaîne décodée | Grandeur mesurée |
| --- | --- | --- | --- | --- |
| Courant | `0x08` | `30 38 36 39 36` | `08696` | $8\,696\ \mathrm{mA}$ |
| Tension | `0x09` | `32 33 30` | `230` | $230\ \mathrm{V}$ |

Par exemple, `38` code le chiffre `8` et `39` code le chiffre `9`. Le DTR6 impose cinq caractères pour le courant. Le zéro initial complète donc `8696` en `08696`. La valeur obtenue retrouve la mesure radio de la Q5. Pour un relevé simultané de tension et de courant, la puissance instantanée est leur produit.

$$
p(t)=u(t)i(t)
$$

$$
i(t)=8{,}696\ \mathrm{A}
$$

$$
p(t)=230\times8{,}696\ \mathrm{W}
$$

$$
\boxed{p(t)\approx2{,}00\ \mathrm{kW}}
$$

> [!METHODE]
> La table ASCII s’applique caractère par caractère aux octets de la valeur. Une fois les chiffres assemblés, utilisez l’unité du DTR6. Le produit en watts demande la tension en volts et l’intensité en ampères.

### Q7

> [!INDICATION]
> Lisez séparément l’échelle verticale de chaque graphique. Sur celui du frigo, repérez le pic de démarrage et la valeur juste avant un arrêt.

> [!INDICATION]
> Pour un fonctionnement simultané, additionnez les puissances prises au même instant. Cherchez sur l’axe des temps si un pic du frigo tombe pendant un plateau du four.

#### Solution

| Grandeur demandée | Repère de lecture sur la figure 8 | Puissance |
| --- | --- | ---: |
| Maximum du four | Plateaux horizontaux pendant la chauffe | **$2\,000\ \mathrm{W}$** |
| Maximum du frigo | Pic au démarrage | **Environ $380\ \mathrm{W}$** |
| Minimum du frigo en fonctionnement | Fin de la phase active, juste avant la chute à zéro | **Environ $300\ \mathrm{W}$** |

Vers $7\,000\ \mathrm{s}$, le frigo démarre pendant le premier plateau du four. La somme des deux maxima est donc atteinte sur les profils donnés.

$$
P_{\mathrm{tot,max}}=P_{\mathrm{four,max}}+P_{\mathrm{frigo,max}}
$$

$$
\boxed{P_{\mathrm{tot,max}}\approx2\,380\ \mathrm{W}}
$$

### Q8

> [!INDICATION]
> Établissez les quatre cas possibles suivant la mise en marche du four et du frigo. Associez à chaque cas une puissance totale à partir de la figure 8.

> [!INDICATION]
> Lisez les tests de la figure 9 dans l’ordre. Pour le dernier losange, placez le seuil entre la puissance des appareils arrêtés et la plus petite puissance du frigo en fonctionnement.

#### Solution

Avec les signatures précédentes, on distingue les états suivants.

| Appareils en fonctionnement | Puissance totale | Branche de l’algorigramme |
| --- | --- | --- |
| Four et frigo | D’environ $2\,300$ à $2\,380\ \mathrm{W}$ | Premier test positif pour $P>2\,100\ \mathrm{W}$ |
| Four seul | $2\,000\ \mathrm{W}$ | Premier test négatif, deuxième test positif pour $P>1\,500\ \mathrm{W}$ |
| Frigo seul | D’environ $300$ à $380\ \mathrm{W}$ | Deux premiers tests négatifs, dernier test positif |
| Aucun | $0\ \mathrm{W}$ | Les trois tests sont négatifs |

Le rectangle en gras est atteint lorsque seul le four chauffe. Les valeurs manquantes sont **$P_{\mathrm{four}}\gets2\,000\ \mathrm{W}$** et **$P_{\mathrm{frigo}}\gets0\ \mathrm{W}$**. Pour le losange en gras on peut choisir **$P>100\ \mathrm{W}$**. Dans le modèle, tout seuil compris entre zéro inclus et la puissance minimale du frigo exclue convient à ce test strict.

Dans chaque branche, l’énergie de chaque appareil augmente du produit de la puissance qui lui est attribuée par dix secondes. Si $P_k$ est la puissance de l’appareil retenue pour le $k$-ième intervalle, le compteur passe de $E_k$ à $E_{k+1}$ selon

$$
E_{k+1}=E_k+P_k\Delta t
$$

La mise à jour donne des joules quand $P_k$ est en watts et $\Delta t$ en secondes. On estime ainsi une énergie cumulée à partir d’une suite de mesures de puissance.

### Q9

> [!INDICATION]
> Appuyez votre argumentation sur le bilan initial et sur les exigences du DTR3. Reliez chaque service rendu à une action que les occupants peuvent entreprendre.

> [!INDICATION]
> Pour évaluer le bénéfice global, considérez le cycle de vie de la solution ainsi que les économies qu’elle peut déclencher pendant son utilisation.

#### Solution

Les équipements étudiés dans le DTR1 consomment inutilement environ $455\ \mathrm{kWh}$ par an dans le logement type. Les exigences 1.1 et 1.2 du DTR3 portent sur l’information des occupants, à l’échelle du logement puis de ses équipements. Par exemple, repérer les consommations de veille peut conduire à couper un équipement inutilisé. La baisse de consommation réduit alors la demande de production électrique et la dépense du foyer.

L’exigence 1.3 prévoit d’encourager les économies par des indications financières et des pistes d’action. La température et l’hygrométrie affichées répondent à l’exigence 1.4 et donnent des repères de confort, par exemple pour ajuster le chauffage. Du côté du produit, remplacer l’ABS par le polypropylène réduit de $1{,}7\ \mathrm{MJ}$ l’énergie consommée sur le cycle de vie de la coque. Cette amélioration va dans le sens de l’exigence environnementale 1.7.

**La solution est pertinente si l’information conduit à une réduction effective des usages inutiles.** Pour établir le gain énergétique net, il faudrait mesurer les économies réellement obtenues sur la durée d’usage et les comparer à l’énergie de fabrication, de fonctionnement et de fin de vie de l’ensemble du système. Le bilan national de la Q2 donne l’ordre de grandeur du gisement sous l’hypothèse du sujet.

## Bilan

- Associez à chaque valeur son unité et sa durée. Utilisez $E=Pt$ pour passer d’une puissance à une énergie, puis comparez des énergies rapportées à la même période.
- Suivez les flèches du diagramme pour retrouver les points de mesure et le trajet des données. En FSK, identifiez les bits par leur fréquence et respectez leur poids. Dans la trame, lisez les caractères ASCII à partir du code et de la longueur du champ.
- Pour attribuer une puissance à un appareil, comparez les signatures et vérifiez la cohérence des seuils. Pour estimer une énergie, cumulez les produits de la puissance attribuée par la durée de chaque intervalle.
- Dans un bilan de développement durable, reliez le service rendu aux économies effectivement réalisables et évaluez le cycle de vie du dispositif utilisé.
