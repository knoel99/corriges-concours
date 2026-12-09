# Centrale-Supélec TSI — Sciences industrielles 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Comment faire ressentir une montée du Ventoux à un cycliste qui reste dans son salon ? Le vélo doit résoudre deux problèmes distincts. D’une part, il doit **demander le bon effort aux pédales** : l’information de pente reçue du réseau devient une consigne de freinage. D’autre part, il doit **prendre la bonne inclinaison** sans perdre sa stabilité. Un frein correctement commandé ne garantit pas que le vérin est bien dimensionné, et réciproquement.

| Partie | Questions | Travail à effectuer |
|---|---:|---|
| I — Parcours virtuel | 1–6 | Configurer le réseau, interpréter un spectre, transformer un profil d’altitude en liste de pentes |
| II — Résistance au pédalage | 7–15 | Construire et recaler une loi d’effort, intégrer un moment de freinage, composer deux lois expérimentales |
| III — Contrôle du freinage | 16–27 | Étalonner une chaîne de mesure, modéliser un hacheur, identifier le moteur et régler une boucle de position |
| IV — Inclinaison | 28–34 | Calculer le transfert de charge entre appuis, la vitesse de tige et la puissance du vérin |
| V — Synthèse | 35–36 | Rattacher chaque conclusion à une exigence et à un moyen de vérification |

**Gestion des 4 heures.** Une répartition possible est de consacrer 30 minutes à I, 55 à II, 80 à III, 45 à IV et 30 à la synthèse et à la relecture. Les calculs de traînée, de tension moyenne et de puissance sont accessibles indépendamment des questions graphiques. Le passage délicat de III est de ne pas confondre trois grandeurs : la pulsation de coupure en boucle ouverte, la pulsation propre en boucle fermée et le temps de réponse.

**Utilisation de la source.** Plusieurs courbes ne sont pas visibles dans le texte fourni. Chercher d’abord ce qui reste calculable : le modèle de Bode redonne par exemple les paramètres de l’essai moteur, alors que les graduations du spectre Wi-Fi ne permettent pas de retrouver le canal. Aucune valeur de graduation n’est utilisée comme substitut à une mesure.

## Partie I — Récupération du parcours virtuel sur Internet

La connexion à la box, la conformité de la liaison radio et la disponibilité de données d’altitude sont trois contrôles différents. Réussir le dernier ne suffit pas à démontrer que la vidéo sera fluide.

### I.A — Paramétrage et communication avec Internet

### Q1
> [!INDICATION]
> Distinguer la forme des connexions, l’étendue géographique du réseau et la technologie qui relie le vélo au réseau.

#### Solution

Le réseau étudié est celui du domicile : c’est un **LAN**. La connexion du vélo est locale et sans fil, donc de type **WLAN**, en Wi-Fi. Le vélo et les autres terminaux qui utilisent la box communiquent par cet équipement central : la topologie domestique est **en étoile**, avec fonctionnement Wi-Fi en mode infrastructure. La box assure la liaison du LAN vers Internet.

> [!PIEGE]
> « Wi-Fi » n’est pas une topologie et « Internet » n’est pas le type du réseau domestique. Ces termes répondent à deux autres questions : par quel support communiquer, et vers quel réseau sortir ?

### Q2
> [!INDICATION]
> Pour savoir quelle partie d’une adresse IPv4 peut changer, écrire un octet du masque en binaire.

> [!INDICATION]
> Parmi les numéros possibles pour une machine, éliminer les deux adresses ayant un rôle collectif, puis celles des équipements déjà présents.

#### Solution

Une adresse **MAC** identifie une interface pour l’acheminement des trames sur la liaison locale. Elle est habituellement représentée par six octets. Une adresse **IPv4** est une adresse logique de quatre octets : son préfixe dépend du réseau auquel l’interface est raccordée. On peut changer d’adresse IPv4 en changeant de réseau sans changer de carte Wi-Fi.

Dans `255.255.255.0`, les 24 premiers bits sont à 1 : les trois premiers octets de l’adresse du vélo doivent être ceux du sous-réseau de la box. En les notant `a.b.c`, le résultat est :

| Dernier octet | Utilisation |
|---|---|
| 0 | Adresse du réseau, interdite pour le vélo |
| 1 à 254 | Adresses individuelles possibles, si libres et non réservées |
| 255 | Diffusion sur le sous-réseau, interdite pour le vélo |

Il y a donc **254 adresses individuelles avant exclusion de la passerelle et des autres attributions**. Le masque fixe la taille de cette plage mais pas les valeurs de `a`, `b` et `c`. Les inscriptions de la figure 3 manquent.

### I.B — Vérification de la qualité de connexion Wi-Fi du vélo Pro-Form TDF

### Q3
> [!INDICATION]
> Un axe fréquentiel ne renseigne pas à lui seul sur la position du signal. Chercher deux points homologues sur les flancs du signal reçu.

> [!INDICATION]
> Après avoir déterminé l’abscisse médiane du lobe, utiliser la liste des fréquences centrales, non les fréquences des bords.

#### Solution

Sur la figure A, couper le lobe à une hauteur commune de ses deux flancs. Rabattre les intersections sur l’axe des fréquences ; on lit $f_L$ et $f_H$. La verticale passant par le milieu des deux abscisses donne l’estimation :

$$f_c\simeq\frac{f_H+f_L}{2}.$$

On travaille en MHz pour comparer des grandeurs homogènes. L’indice du canal est l’entier de 1 à 13 dont la fréquence $2412+5(n-1)$ MHz est la plus proche de $f_c$. Par exemple, le contrôle à effectuer sur la figure consiste à comparer **la verticale médiane** aux centres tabulés, pas à compter les lobes susceptibles de se recouvrir.

**Résultat accessible :** un centre autorisé situé sur l’axe gradué de 2430 à 2490 MHz appartiendrait aux canaux 5 à 13. **Résultat inaccessible :** sans la trace, on ne sait pas lequel est utilisé.

### Q4
> [!INDICATION]
> Reprendre les projections sur l’axe des fréquences, mais cette fois conserver leur écart. Se demander à quel niveau de puissance les bords sont définis.

#### Solution

La **fréquence centrale** est une position sur l’axe ; la **bande passante** est une largeur sur ce même axe. Pour une bande définie à mi-puissance, on repère le niveau de référence du lobe et l’on descend de $10\log_{10}2\simeq3$ dB. L’horizontale ainsi tracée coupe les flancs aux fréquences de coupure. On en déduit :

$$\boxed{B=f_H-f_L}$$

Si l’on cherche spécifiquement la bande sur laquelle le niveau reçu reste supérieur à $-70$ dBm, on trace aussi l’horizontale **absolue** à $-70$ dBm. On ne doit pas présenter les deux constructions comme équivalentes.

On compare la largeur mesurée au minimum de **8 MHz** demandé pour l’application et on vérifie que le signal tient dans la largeur maximale de canal de **22 MHz**. **Aucune largeur effective n’est lisible sur la figure A extraite.**

> [!PIEGE]
> Les 5 MHz donnés dans le sujet séparent les **centres de deux canaux voisins**. Ils ne donnent pas la bande passante de la transmission étudiée.

### Q5
> [!INDICATION]
> Organiser la conclusion en trois lignes : position du canal, largeur, niveau reçu. Pour chaque ligne, distinguer ce qui est mesuré de ce qui est imposé.

> [!INDICATION]
> Pour calculer une moyenne de puissances à partir de niveaux logarithmiques, revenir d’abord à une échelle linéaire.

#### Solution

Une estimation graphique rapide prend le niveau représentatif du plateau dans la bande. Si l’on relève des niveaux $L_i$ en dBm à fréquences régulièrement espacées, chaque valeur correspond à $10^{L_i/10}$ milliwatts. On peut ainsi moyenner **les puissances** et réexprimer le résultat en dBm :

$$L_{\mathrm{moy}}=10\log_{10}\left(\frac{\sum_{i=1}^N10^{L_i/10}}{N}\right).$$

| Grandeur | Valeur à relever | Test à effectuer | Conclusion possible ici |
|---|---|---|---|
| Fréquence | $f_c$ | Canal de la liste française fournie | Indéterminée |
| Largeur | $f_H-f_L$ | Au moins 8 MHz ; au plus 22 MHz pour le canal | Indéterminée |
| Puissance moyenne | $L_{\mathrm{moy}}$ | Supérieure à $-70$ dBm, soit $10^{-10}$ W | Indéterminée |

Il manque les ordonnées du signal, pas les critères d’acceptation. **On ne peut conclure ni à la conformité ni à une défaillance du Wi-Fi.**

Deux facteurs distincts peuvent dégrader l’immersion : les **obstacles ou la distance à la box**, qui réduisent la puissance reçue, et les **transmissions concurrentes sur le canal**, qui diminuent la part du débit disponible pour la vidéo. Un signal assez puissant n’implique donc pas à lui seul une lecture fluide.

### I.C — Récupération des données d’altitude à partir de Google Maps

### Q6
> [!INDICATION]
> Avec trois altitudes, combien de portions de route peut-on caractériser ? Construire chaque valeur à partir de deux voisines.

> [!INDICATION]
> Faire un croquis du tronçon incliné. Dans la définition routière de la pente, le dénominateur est une distance horizontale ; vérifier ce que représente le paramètre `distance`.

#### Solution

Sur le tronçon d’indice $i$, le dénivelé signé est $h_i=z_{i+1}-z_i$. Une montée doit donner une pente positive, une descente une pente négative. Si le tronçon est assimilé à un segment de longueur $s$ **mesurée sur la route**, sa projection horizontale est $\sqrt{s^2-h_i^2}$. La pente routière est alors :

$$p_i=100\tan\theta_i=\frac{100h_i}{\sqrt{s^2-h_i^2}}.$$

```python
from math import sqrt

def calculerPentes(distance:float, altitude:[float]) -> [float]:
    pentes = []
    for i in range(len(altitude) - 1):
        dh = altitude[i + 1] - altitude[i]
        horizontal = sqrt(distance**2 - dh**2)
        pentes.append(100 * dh / horizontal)
    return pentes
```

Les altitudes et le pas sont exprimés dans la même unité. On suppose des tronçons non verticaux et une distance positive.

**Convention cartographique.** Si le pas de l’API correspond à la distance **projetée sur la carte**, le triangle est déjà résolu : il suffit de remplacer la ligne de calcul de `horizontal` par `horizontal = distance`. Dans cette convention, la réponse `100 * (altitude[i + 1] - altitude[i]) / distance` est exacte. Elle constitue aussi une approximation aux faibles inclinaisons si le pas est mesuré sur la route.

> [!METHODE]
> Trois contrôles suffisent à détecter la plupart des erreurs de ce programme : un profil constant renvoie des zéros ; un profil descendant renvoie des valeurs négatives ; $n+1$ altitudes renvoient exactement $n$ pentes.

## Partie II — Résistance au pédalage

On passe des données du parcours à une grandeur mécanique. Il faut conserver la distinction entre la **force** que la route virtuelle imposerait au cycliste, le **couple** que le frein doit produire et la **position** des aimants qui règle ce couple.

### II.A — Modélisation de la résistance au pédalage

### Q7
> [!INDICATION]
> Vérifier l’unité de l’abscisse avant toute conversion de pression, puis effectuer une projection verticale et une projection horizontale.

#### Solution

L’axe horizontal est déjà en kPa : on y place **950**, entre 900 et 1000. La verticale correspondante coupe la courbe $C_R(P_R)$ ; par une horizontale, on reporte le point obtenu sur l’axe de $C_R$. Le coefficient est **sans dimension**, puisque la loi $R_R=C_RMg$ doit donner une force.

Les graduations verticales sont présentes mais pas la courbe. Elles donnent une échelle, **pas une valeur de $C_R$ à 950 kPa**.

### Q8
> [!INDICATION]
> À température fixée, commencer par comparer les deux densités. Une seule exponentielle intervient dans leur rapport.

#### Solution

La donnée de température est en kelvins et celle d’altitude en kilomètres, comme l’exige la formule. À $h=0$, l’exponentielle vaut 1. À $h=2{,}25$ km, elle multiplie la masse volumique précédente par $\exp(-0{,}124\times2{,}25)\simeq0{,}757$.

$$\begin{aligned}
\rho(0)&=1{,}293\times\frac{273}{293}\simeq1{,}205\ \mathrm{kg\,m^{-3}},\\
\rho(2{,}25)&=\rho(0)\exp(-0{,}279)\simeq0{,}911\ \mathrm{kg\,m^{-3}}.
\end{aligned}$$

La résistance à considérer est la norme de la traînée, soit $R_A=\rho(A_pC_D)v^2/2$. Le même facteur multiplie donc les deux résistances :

| $h$ | Calcul de $R_A$ | Résultat |
|---|---|---:|
| 0 km | $\rho(0)\times0{,}22\times15^2/2$ | **29,8 N** |
| 2,25 km | $R_A(0)\exp(-0{,}279)$ | **22,6 N** |

**Ignorer l’altitude n’est pas neutre :** dans cet exemple, la traînée réelle en altitude est inférieure d’environ 24 % à celle du niveau de la mer. Si le vélo conserve le réglage de plaine, il fait vaincre environ 7,3 N de trop à cette vitesse. En montée lente, la pesanteur peut dominer le bilan ; cela ne rend pas la loi de traînée indépendante de l’altitude.

### Q9
> [!INDICATION]
> Projeter toutes les actions sur le même axe et annoncer si la réponse est un vecteur ou un effort longitudinal compté résistant.

#### Solution

La gravité projetée sur la route donne $Mg\sin\theta$ en valeur algébrique résistante. Le sujet adopte pour le roulement $R_R=C_RMg$. Le reste est la traînée de Q8. On obtient donc :

$$\boxed{R_T=\tfrac12\rho A_p C_Dv^2+Mg(C_R+\sin\theta)}$$

Dans le bilan vectoriel, **$\vec R_T=-R_T\vec x_1$**. Si $\theta$ devient négatif, la gravité peut aider le déplacement. Il ne faut pas remplacer son terme par $Mg|\sin\theta|$ : cela ferait artificiellement résister la gravité à la descente.

### Q10
> [!INDICATION]
> Quelle variable figure réellement en abscisse ? Identifier ce qui joue le rôle de pente et ce qui joue le rôle d’ordonnée à l’origine.

> [!INDICATION]
> L’ordonnée à l’origine n’est pas nulle. Prendre une différence entre deux points de la droite des essais.

#### Solution

Sur la piste horizontale, $\sin\theta=0$. Posons $X=v^2$. La loi de Q9 devient :

$$R_T=\underbrace{\frac{\rho(0)A_p C_D}{2}}_{a}X+\underbrace{C_RMg}_{b}.$$

La forme attendue est **une droite ne passant pas nécessairement par l’origine**. On trace la droite moyenne du nuage d’essais et on retient deux points suffisamment éloignés de cette droite, pour limiter l’effet des incertitudes de lecture. Sa pente permet le recalage :

$$\boxed{A_pC_D=\frac{2}{\rho(0)}\frac{R_{T,2}-R_{T,1}}{X_2-X_1}}$$

Le numérateur du quotient est une force en N, son dénominateur une vitesse au carré en $\mathrm{m^2\,s^{-2}}$ ; après division par la masse volumique, on retrouve bien une surface. Les coordonnées expérimentales manquent dans l’extraction, donc **le recalage numérique reste à faire sur la figure 9 originale**.

> [!PIEGE]
> Diviser une seule ordonnée $R_T$ par une seule abscisse $v^2$ incorpore le roulement dans l’estimation de la traînée. Utiliser le coefficient directeur, non le rapport depuis l’origine du repère.

### Q11
> [!INDICATION]
> Le dimensionnement utilise le haut de l’enveloppe des cas de fonctionnement, pas une valeur moyenne sur le parcours.

#### Solution

Pour une pente fixée, la résistance augmente avec le carré de la vitesse. Pour une vitesse fixée, sur une montée, elle augmente avec la composante du poids opposée au mouvement. Il faut parcourir **l’ensemble des courbes de la figure 10** et relever leur **ordonnée maximale**, ou le niveau du plafond si le tracé comporte une limitation commune. C’est la valeur $R_{T,\max}$ à présenter à l’utilisateur.

Il s’agit d’un maximum sur le **domaine de fonctionnement représenté**, et non d’un maximum mathématique de la loi en $v^2$ pour toute vitesse. L’extrait conserve notamment la graduation 60 N ; il ne montre pas qu’une courbe atteint cette graduation. **On ne peut pas la prendre comme valeur mesurée du maximum.**

### II.B — Dispositif de freinage

### Q12
> [!INDICATION]
> Appliquer le produit vectoriel au point courant du disque avant d’intégrer. Quelle est la direction commune à tous les moments élémentaires ?

> [!INDICATION]
> Compter séparément les facteurs $r$ issus du bras de levier, de la force volumique et de l’élément de volume.

#### Solution

En $P$, le bras de levier est $r\vec x_2$. La force sur l’élément de volume est $\vec f_L\,\mathrm dV$, non $\vec f_L$ seule. En prenant le moment autour de $O$ :

$$\mathrm d\vec M_O=(r\vec x_2)\wedge(-\gamma r\omega B^2\vec y_2)\,e r\,\mathrm dr\,\mathrm d\theta.$$

Les trois facteurs radiaux donnent $r^3$ ; l’orientation de la base donne $\vec x_2\wedge\vec y_2=\vec z_1$. La somme sur le secteur actif d’ouverture $\alpha$ vaut :

$$\boxed{\vec M_{O,f_L}=-\frac{\gamma e\alpha B^2}{4}(R_d^4-R_1^4)\omega\vec z_1}$$

La norme est donc :

$$\boxed{M_f=\frac{\gamma e\alpha B^2}{4}(R_d^4-R_1^4)|\omega|}$$

Contrôles : si $R_1=R_d$, la zone active disparaît et le moment est nul. Si la rotation change de sens, le moment change de sens et s’y oppose encore. Le secteur et le champ donnés constituent déjà la modélisation de l’ensemble des aimants ; il n’y a pas de facteur supplémentaire égal au nombre d’aimants.

À géométrie fixée, la loi est celle d’un **frottement visqueux**. En roue libre dans ce seul modèle, $J\dot\omega=-k\omega$ donne une décroissance exponentielle. La roue tend vers l’arrêt mais **n’est pas arrêtée en temps fini par ce seul couple** ; à l’arrêt il ne reste aucun couple de maintien.

### Q13
> [!INDICATION]
> Avant d’utiliser la courbe des aimants, transformer l’effort de route en couple. Deux rayons de roue figurent dans le texte : lequel intervient dans cette conversion ?

#### Solution

La résistance $R_{T,\max}$ est celle d’un **vélo réel**. Son équivalent en couple utilise donc le rayon $R=35$ cm, et non le rayon du disque conducteur :

$$M^\star=0{,}35\,R_{T,\max}\quad\text{en N m si }R_{T,\max}\text{ est en N}.$$

Sur la figure 13, déjà établie à 25 km/h, on place $M^\star$ sur l’axe vertical. L’horizontale doit rencontrer la caractéristique ; la verticale issue de l’intersection donne **le déplacement $\Delta y$ en mètres**. Si l’intersection n’existe pas sur la course utilisable, le frein est insuffisant à cette vitesse.

La loi en $R_d^4-R_1^4$ pourrait fournir le rayon intérieur actif associé au couple. Elle ne donne pas, à elle seule, la correspondance entre ce rayon et le déplacement de commande. Il manque ici la lecture de $R_{T,\max}$ et celle de la caractéristique $M_f(\Delta y)$ : **pas de déplacement numérique justifié**.

### II.C — Pilotage du dispositif de freinage

### Q14
> [!INDICATION]
> Repérer les deux extrémités de la biellette reliant le bras moteur et le bras mené. Leurs positions changent, mais pas leur distance.

> [!INDICATION]
> Écrire le vecteur qui joint ces extrémités dans une base fixe. Prendre son carré scalaire pour éliminer l’orientation de la biellette.

#### Solution

Adoptons des notations indépendantes des étiquettes illisibles. Dans une base fixe, les centres de rotation des deux bras sont $O_3$ et $O_5$. Le bras 3 porte l’attache $B$, le bras 5 l’attache $C$. Notons $(d_x,d_y)$ les composantes de $\overrightarrow{O_3O_5}$, $l_3$ et $l_5$ les distances de chaque attache à son centre, et $L$ la longueur $BC$.

La fermeture le long de $B,O_3,O_5,C$ est :

$$\overrightarrow{BC}=-\overrightarrow{O_3B}+\overrightarrow{O_3O_5}+\overrightarrow{O_5C}.$$

Soit $\phi_i$ l’orientation absolue du bras $i$ dans cette base. Elle s’obtient à partir de $\theta_i$ en tenant compte de l’origine et du sens angulaires du schéma. Les deux composantes du vecteur de fermeture sont :

$$\begin{aligned}
X&=d_x+l_5\cos\phi_5-l_3\cos\phi_3,\\
Y&=d_y+l_5\sin\phi_5-l_3\sin\phi_3.
\end{aligned}$$

Comme $\|\overrightarrow{BC}\|=L$, la relation entrée-sortie est :

$$\boxed{f(\theta_3,\theta_5)=X^2+Y^2-L^2=0}$$

Aucune orientation de la biellette intermédiaire n’apparaît dans cette équation. Pour la transcrire dans le paramétrage original, il faudrait les axes et cotes lisibles de la figure 14.

> [!METHODE]
> Prendre la norme d’une fermeture est utile lorsque le membre isolé est un vecteur de **longueur connue et de direction inconnue**. On élimine ainsi une inconnue sans résoudre les deux équations projetées séparément.

### Q15
> [!INDICATION]
> Annoter les unités des deux graphes. La sortie de l’un doit être exactement l’entrée de l’autre.

> [!INDICATION]
> Choisir deux angles dans la plage utile ; suivre chacun d’eux jusqu’au couple final avant de calculer une pente.

#### Solution

La figure 15 représente $F:\theta_3\mapsto\Delta y$, la figure 13 représente $G_{25}:\Delta y\mapsto M_f$. On cherche **$G_{25}\circ F$**, à vitesse fixée. Sur l’intervalle utile :

1. choisir $\theta_a$ et $\theta_b$ en degrés ;
2. lire $\Delta y_a$ et $\Delta y_b$ sur la figure 15 ;
3. lire les couples $M_a$ et $M_b$ correspondants sur la figure 13 ;
4. ajuster le modèle par la droite passant par les deux points.

$$k=\frac{M_b-M_a}{\theta_b-\theta_a}.$$

$$\boxed{M_f\simeq M_a+k(\theta_3-\theta_a)}$$

Si les deux lois passent par l’origine et sont assimilées à des lois proportionnelles, le modèle devient $M_f\simeq k\theta_3$. En linéarisation locale, $k$ est le produit de la pente en $\mathrm{N\,m/m}$ de la figure 13 et de la pente en m/degré de la figure 15, prises à des points qui se correspondent. Le résultat est en **$\mathrm{N\,m}$ par degré**.

Il ne faut pas extrapoler sur toute la course de la figure 15 si la caractéristique de couple n’en couvre qu’une partie. Sans les traces, le gain n’est pas chiffrable.

## Partie III — Contrôle du freinage – Modélisation et réglage de la boucle de position

La grandeur mesurée est $\theta_3$, **en sortie du réducteur**. Pour construire la boucle ouverte, partir du comparateur et revenir au même comparateur par le capteur. Pour construire le transfert demandé en boucle fermée, repartir cette fois de la consigne $\theta_c$ et s’arrêter à $\theta_3$.

### Q16
> [!INDICATION]
> Suivre les unités dans la chaîne de retour : radians, volts, puis incréments. Que doit fournir l’adaptateur de consigne au comparateur ?

#### Solution

Le potentiomètre fournit 2,2 V pour un déplacement angulaire de $160^\circ$, soit $160\pi/180$ rad. Son gain est donc :

$$K_{\mathrm{pot}}=\frac{2{,}2}{160\pi/180}\simeq0{,}788\ \mathrm{V/rad}.$$

Le CAN dispose de $2^{10}$ niveaux. Dans le modèle à quantum constant, un incrément correspond à $q=2{,}2/1024$ V. Le gain du convertisseur est **l’inverse** de ce quantum :

$$K_{\mathrm{CAN}}=\frac{1024}{2{,}2}\simeq465{,}5\ \mathrm{incréments/V}.$$

Lorsque la position suit exactement sa consigne, le comparateur doit recevoir la même valeur de ses deux entrées. On impose donc :

$$\boxed{K_a=K_{\mathrm{pot}}K_{\mathrm{CAN}}\simeq367\ \mathrm{rad^{-1}}}$$

Une autre convention de modélisation relie exactement 0 V au code 0 et 2,2 V au code 1023. Elle donne $465{,}0$ incréments/V et $366{,}3\ \mathrm{rad^{-1}}$ pour l’adaptateur. L’important est de ne pas changer de convention au milieu du calcul.

> [!PIEGE]
> La valeur de 10 kΩ n’intervient pas dans le rapport tension/angle d’un potentiomètre linéaire idéal non chargé. En revanche, utiliser 160 degrés sans convertir en radians fausserait toute la boucle.

### Q17
> [!INDICATION]
> Pour modifier la résistance, les aimants doivent pouvoir revenir sur un déplacement déjà effectué. Examiner les signes possibles de la tension et du courant dans un pont en H.

#### Solution

Le dispositif doit déplacer le mécanisme dans **les deux sens** : augmenter le recouvrement magnétique, puis le réduire lorsque l’effort demandé diminue. Le pont en H peut inverser la polarité aux bornes du moteur ; ses interrupteurs et leurs diodes permettent également la circulation du courant dans les deux sens. Il est ainsi adapté à la **marche motrice et au freinage pour les deux sens de rotation**.

La commande par découpage permet en outre d’ajuster la valeur moyenne de la tension sans modifier la tension d’alimentation. Le moteur commandé ici est celui **du positionnement des aimants** ; ce n’est pas lui qui exerce le couple de Laplace sur la roue.

### Q18
> [!INDICATION]
> Déterminer successivement le potentiel de chacune des deux bornes du moteur dans les deux états de commutation. Calculer ensuite l’aire d’une période du chronogramme.

#### Solution

Dans le premier état, le moteur est raccordé entre les deux rails d’alimentation : $u_m=+U_0$ pour le sens choisi. Dans le second, ses deux bornes sont reliées au même rail : $u_m=0$. Le courant peut alors continuer à circuler ; tension nulle ne signifie pas nécessairement courant nul.

Sur une période, l’aire sous la tension est le produit de $U_0$ par la durée active $(\alpha/255)T_d$. En divisant par la période :

$$\boxed{\langle u_m\rangle=U_0\frac{\alpha}{255}}$$

Pour le tracé, placer l’abscisse en incréments et l’ordonnée en volts. Relier **$(0,0)$ à $(255,12)$** par une droite ; matériellement, seuls les points d’abscisse entière sont programmables.

> [!PIEGE]
> La seconde phase est une phase à **0 V**, pas une phase à $-U_0$. La formule de modulation entre deux polarités opposées ne s’applique pas à ce chronogramme.

### Q19
> [!INDICATION]
> Le modèle en Laplace utilise la tension moyenne, et non la tension instantanée découpée. Chercher le coefficient de proportionnalité du tracé précédent.

#### Solution

À sens de rotation fixé, la relation de Q18 est linéaire et sans dynamique dans le modèle moyen. En notant $U_m(p)$ la transformée de la tension moyenne :

$$U_m(p)=\frac{U_0}{255}\alpha(p).$$

$$\boxed{K_v=\frac{12}{255}\simeq0{,}0471\ \mathrm{V/incrément}}$$

Le gain serait exprimé différemment si le rapport cyclique était une fraction entre 0 et 1. Ici, son codage en incréments fait partie des données du modèle.

### Q20
> [!INDICATION]
> Que devient une demande du correcteur qui dépasserait la plus grande valeur programmable ?

#### Solution

Le bloc de gain seul prédirait une tension moyenne arbitrairement grande. Il faut en réalité **saturer** l’action : pour le sens étudié, une demande supérieure à 255 reste à 255, et une demande négative n’est pas un rapport cyclique admissible. La tension moyenne disponible est donc limitée à l’intervalle $[0,12]$ V ; le choix du sens est géré séparément.

Le passage d’une demande continue à un **nombre entier d’incréments** est une seconde non-linéarité possible. Le schéma-bloc linéaire utilisé ensuite néglige ces effets.

### Q21
> [!INDICATION]
> Identifier sur une réponse indicielle deux informations indépendantes : l’amplitude finale de la variation et la durée caractéristique de la montée.

> [!INDICATION]
> La génératrice mesure une vitesse sous la forme d’une tension. Pour remonter de la mesure à la vitesse, faut-il multiplier ou diviser par son gain ?

#### Solution

On travaille sur des **variations**, car le texte ne dit pas que le moteur part du repos. Soit $U_i$ la tension avant la variation de commande et $U_f$ le plateau final. Pour un premier ordre sans retard propre :

$$\frac{U_v(p)}{\alpha(p)}=\frac{K_u}{1+\tau p}.$$

On construit sur la figure B :

- les deux horizontales $U_i$ et $U_f$, qui donnent $K_u=(U_f-U_i)/50$ ;
- l’horizontale $U_i+0{,}632(U_f-U_i)$ et la verticale issue de son intersection avec la montée. Sa date est $0{,}5+\tau$ en secondes.

Une construction équivalente consiste à tracer la tangente au début de la réponse. Elle rencontre l’asymptote finale à la même date. La vitesse moteur étant convertie en tension par $K_g=0{,}12\ \mathrm{V\,s/rad}$, le transfert $H_v$ a **la même constante de temps**, et son gain est $K_u/K_g$.

**Reconstitution numérique sans la courbe B.** Le modèle de boucle ouverte donné pour la suite est celui de la chaîne identifiée, munie du réducteur, de l’intégrateur et du capteur. Pour $K_c=1$ :

$$\frac{K_{\mathrm{red}}K_a}{p}H_v(p)=\frac{0{,}76}{p(1+p/10)}.$$

Il suffit d’enlever les blocs connus. Le gain statique recherché vaut $0{,}76\times220/K_a$, d’où :

$$\boxed{H_v(p)\simeq\frac{0{,}456}{1+0{,}10p}}$$

$$\boxed{\frac{U_v(p)}{\alpha(p)}\simeq\frac{0{,}0547}{1+0{,}10p}}$$

En sens inverse, ce résultat prédit un écart de plateau de **2,74 V** pour 50 incréments et une durée caractéristique de **0,10 s**. Le point à 63,2 % se placerait donc à **0,60 s sur l’axe du document**, sans que ces valeurs aient été lues sur une trace absente.

> [!PIEGE]
> L’instant de déclenchement $0{,}5$ s est une propriété de **l’entrée d’essai**, pas un retard pur du moteur.

### Q22
> [!INDICATION]
> Faire un tour complet de la boucle à partir de l’écart. Quels blocs du dessin ne sont jamais traversés ?

> [!INDICATION]
> Pour un échelon, regarder le gain de boucle à pulsation nulle, après s’être assuré que la boucle fermée est stable.

#### Solution

À partir de l’écart, on traverse $K_c$, la chaîne hacheur-moteur $H_v$, le réducteur, l’intégrateur, puis le potentiomètre et le CAN. L’adaptateur $K_a$ n’est pas parcouru, et le bloc $K_b$ est en aval de la mesure. Le gain de boucle, avec retour négatif au comparateur, est donc :

$$\boxed{H_{\mathrm{BO}}(p)=\frac{K_c H_v(p)K_{\mathrm{red}}K_{\mathrm{pot}}K_{\mathrm{CAN}}}{p}=\frac{0{,}76K_c}{p(1+p/10)}}$$

L’intégrateur fait diverger le gain de boucle lorsque $p$ tend vers zéro. Pour une consigne en échelon d’amplitude $A$, l’écart au comparateur a pour transformée :

$$\varepsilon(p)=\frac{K_a A}{p(1+H_{\mathrm{BO}}(p))}.$$

Le dénominateur caractéristique de la boucle fermée est du second degré, à coefficients strictement positifs pour $K_c>0$ ; la boucle est stable. Le théorème de la valeur finale donne alors $\varepsilon(\infty)=0$. Comme $K_a$ est ajusté au gain du retour, on a bien **$\theta_3(\infty)=\theta_c(\infty)$**. C’est une précision du modèle linéaire ; la quantification réelle n’en devient pas infiniment fine.

### Q23
> [!INDICATION]
> Un correcteur proportionnel positif translate le diagramme de module en dB. Il ne translate pas le diagramme de phase.

> [!INDICATION]
> Chercher d’abord la pulsation où la phase ne laisse plus que la marge demandée ; évaluer ensuite le gain à cette même pulsation.

#### Solution

La phase de l’intégrateur est $-90^\circ$. Celle du premier ordre est $-\arctan(\omega/10)$. Pour que la marge à la coupure soit de $45^\circ$, la phase à la coupure devrait être $-135^\circ$. Cela se produit à $\omega=10\ \mathrm{rad\,s^{-1}}$.

**Construction sur C :** tracer l’horizontale de phase $-135^\circ$ puis la verticale commune aux deux diagrammes. L’ordonnée de module pour $K_c=1$ se calcule exactement :

$$G_1(10)=20\log_{10}\left(\frac{0{,}76}{10\sqrt{2}}\right)\simeq-25{,}4\ \mathrm{dB}.$$

Une translation vers le haut de $25{,}4$ dB placerait précisément la coupure à cette pulsation. Avec une translation plus petite, la coupure se produit plus tôt et la marge est plus grande. La borne à reporter est donc :

$$\boxed{0<K_c<\frac{10\sqrt{2}}{0{,}76}\simeq18{,}6}$$

> [!METHODE]
> Pour une exigence de marge de phase, commencer par le diagramme de **phase** et finir par le **module**. Pour une exigence de pulsation de coupure, on peut partir directement de la verticale à la pulsation imposée.

### Q24
> [!INDICATION]
> Écrire l’équation du comparateur ou utiliser le fait que l’adaptateur a le même gain que le retour. Identifier ensuite les coefficients du dénominateur normalisé.

#### Solution

Notons $F(p)=K_cH_v(p)K_{\mathrm{red}}/p$ la chaîne directe jusqu’à $\theta_3$. En posant $K_s=K_{\mathrm{CAN}}K_{\mathrm{pot}}$, la relation de boucle est :

$$\theta_3=F(p)(K_a\theta_c-K_s\theta_3).$$

Le transfert vaut donc $F K_a/(1+F K_s)$. Comme $K_a=K_s$, son numérateur est exactement le gain de boucle. En multipliant numérateur et dénominateur par le facteur approprié pour obtenir un coefficient de $p^2$ égal à 1 :

$$\boxed{H_{\mathrm{BF}}(p)=\frac{7{,}6K_c}{p^2+10p+7{,}6K_c}}$$

Comparons avec $K_{\mathrm{BF}}\omega_0^2/(p^2+2m\omega_0p+\omega_0^2)$ :

| Paramètre | Identification |
|---|---|
| Gain statique | $K_{\mathrm{BF}}=1$ |
| Pulsation propre | $\omega_0=\sqrt{7{,}6K_c}\ \mathrm{rad\,s^{-1}}$ |
| Amortissement | $m=5/\sqrt{7{,}6K_c}$ |

**Augmenter $K_c$ augmente la pulsation propre mais diminue l’amortissement.** Cette opposition explique pourquoi le réglage final sera un intervalle plutôt que « le gain le plus élevé possible ».

### Q25
> [!INDICATION]
> Distinguer les cas oscillant et non oscillant. Dans le premier cas, traduire 5 % en dépassement relatif avant d’utiliser la formule du second ordre.

#### Solution

Pour un échelon appliqué au second ordre canonique, le premier dépassement relatif, dans le régime $0<m<1$, vaut :

$$D_1=\exp\left(-\frac{\pi m}{\sqrt{1-m^2}}\right).$$

Imposer $D_1\le0{,}05$ revient à imposer un **minimum** d’amortissement. En prenant le logarithme à la limite, on trouve :

$$m_5=\frac{\ln 20}{\sqrt{\pi^2+(\ln 20)^2}}\simeq0{,}6901.$$

Le régime $m\ge1$ ne présente pas de dépassement ; il est donc déjà inclus dans la condition $m\ge m_5$. Or $m$ est une fonction décroissante de $K_c$. Il faut inscrire à la ligne « Dépassement » :

$$\boxed{0<K_c\le K_D=\frac{25}{7{,}6m_5^2}\simeq6{,}91}$$

L’égalité est autorisée puisque le cahier des charges accepte un dépassement **égal** à 5 %.

### Q26
> [!INDICATION]
> Le module est décroissant. Pour couper 0 dB après une pulsation imposée, de quel côté de 0 dB doit-il se trouver à cette pulsation ?

> [!INDICATION]
> Ne pas convertir directement une pulsation de coupure en temps de réponse. Vérifier la seconde condition de rapidité avec la réponse en boucle fermée.

#### Solution

**Réglage à partir du Bode.** Pour $K_c=1$, le module à $1{,}5\ \mathrm{rad\,s^{-1}}$ vaut :

$$A_1=\frac{0{,}76}{1{,}5\sqrt{1+(1{,}5/10)^2}}.$$

Cela représente environ $-6{,}0$ dB. Sur C, tracer la verticale à $1{,}5\ \mathrm{rad\,s^{-1}}$ ; pour reporter la coupure à droite de cette verticale, il faut relever le diagramme d’un peu plus que l’écart lu jusqu’à 0 dB. En module linéaire, la condition est $K_cA_1>1$ :

$$\boxed{K_c>K_\omega=\frac{1{,}5\sqrt{1+(1{,}5/10)^2}}{0{,}76}\simeq1{,}996}$$

**Vérification temporelle.** Le temps de réponse à 5 % est la date à partir de laquelle la sortie **reste** dans la bande de $\pm5\,\%$. À la valeur frontière $K_\omega$, le dénominateur de Q24 donne deux pôles réels $-a$ et $-b$ avec $a\simeq1{,}86$ et $b\simeq8{,}14$ en $\mathrm{s^{-1}}$. Pour un échelon unitaire, l’écart de position normalisé dans ce cas vaut :

$$e(t)=\frac{b e^{-at}-a e^{-bt}}{b-a}.$$

La réponse est monotone. La résolution de $e(t)=0{,}05$ donne **environ 1,75 s** : même à la frontière de la condition fréquentielle, le temps demandé est respecté.

On peut contrôler que ce constat vaut pour toute la plage, sans supposer lisibles les simulations de la figure D :

- Si $7{,}6K_c<25$, poser $\beta=\sqrt{25-7{,}6K_c}$. La formule précédente s’écrit $e^{-5t}\big(\cosh(\beta t)+5\sinh(\beta t)/\beta\big)$. À $t$ fixé positif, les deux termes entre parenthèses augmentent avec $\beta$. Augmenter le gain diminue donc l’écart et raccourcit la réponse dans ce domaine.
- Si $7{,}6K_c>25$, poser $\nu=\sqrt{7{,}6K_c-25}$. L’écart devient $e^{-5t}\big(\cos(\nu t)+5\sin(\nu t)/\nu\big)$. Avec $|\sin(\nu t)|\le\nu t$, son module reste inférieur ou égal à $(1+5t)e^{-5t}$. C’est aussi l’écart du cas critique. Cette borne est décroissante et ne vaut plus que $11e^{-10}<0{,}001$ à 2 s.

Ainsi **$t_{r,5\%}<2$ s n’ajoute pas de restriction** à la borne trouvée sur le Bode. On n’a pas utilisé l’approximation de temps de réponse d’un premier ordre pour ce système du second ordre.

### Q27
> [!INDICATION]
> Rassembler séparément les bornes inférieures et supérieures. Retenir la plus contraignante de chaque côté en respectant les inégalités strictes.

#### Solution

| Ligne du tableau E | Condition sur $K_c$ | Critère déterminant |
|---|---|---|
| Stabilité | $0<K_c<18{,}6$ environ | Marge de phase ; borne exacte $10\sqrt{2}/0{,}76$ exclue |
| Dépassement | $0<K_c\le K_D$ | Amortissement au moins égal à $m_5$ |
| Précision | Tout $K_c>0$ | Intégrateur et calibration de l’adaptateur |
| Rapidité | $K_c>K_\omega$ | Coupure au-delà de 1,5 rad/s ; temps à 5 % vérifié |
| **Bilan** | **$K_\omega<K_c\le K_D$** | Borne basse de rapidité, borne haute de dépassement |

Numériquement, les deux bornes sont **1,996 environ** et **6,91 environ**. Le gain 1 permet bien le suivi statique mais donne une coupure trop basse. Inversement, certains gains bien inférieurs à 18,6 donnent déjà trop de dépassement.

**Exemple de réglage intérieur :** choisir $K_c=25/7{,}6$. On a alors $m=1$ et $\omega_0=5\ \mathrm{rad\,s^{-1}}$. L’abaque de la figure 20 donne au point critique un temps réduit de 4,744 ; le temps réel est donc $4{,}744/5\simeq0{,}95$ s. Cet exemple vérifie simultanément la précision, la rapidité, la marge et le dépassement.

> [!PIEGE]
> Les bornes décimales sont arrondies. Pour programmer un gain proche d’une limite, repartir de sa valeur non arrondie, surtout si l’exigence est stricte.

## Partie IV — Étude du dispositif d’inclinaison

L’étude change de plan. Le cycliste en danseuse sollicite **latéralement** les appuis au sol. Le vérin, lui, réalise l’inclinaison **avant-arrière** du vélo. Les résultats sur les réactions normales et sur la vitesse de tige ne vérifient pas la même propriété.

### IV.A — Problème de non basculement du vélo Pro-Form TDF

### Q28
> [!INDICATION]
> Respecter le regroupement imposé par le sujet. Une action entre deux éléments du même sommet ne figure pas dans le bilan extérieur.

#### Solution

On prend comme sommets le sol $\{0\}$ et le système $\{1+c\}$ réunissant vélo et cycliste. Le graphe peut se lire sous la forme suivante :

```text
{0} — contact avec frottement en D — {1+c}
{0} — contact avec frottement en E — {1+c}
{0, Terre} — pesanteur en G1 sur le vélo — {1+c}
{0, Terre} — pesanteur en G sur le cycliste — {1+c}
```

La Terre est ici associée au sommet 0, et non ajoutée comme troisième ensemble mécanique à isoler. En $D$, la force est $N_D\vec y+T_D\vec z$, et en $E$ elle est $N_E\vec y+T_E\vec z$. Aucun couple de contact n’est transmis au point d’application dans le modèle. Les poids restent deux forces distinctes, appliquées en $G_1$ et $G$ : cela permettra de calculer leurs moments sans chercher un centre de masse global mobile.

### Q29
> [!INDICATION]
> Pour calculer l’effort normal en un appui, prendre le moment en l’autre appui. Regarder aussi le bras de levier de la force tangentielle restante.

> [!INDICATION]
> Le vélo ne bouge pas, mais le système isolé n’est pas à l’équilibre statique : il faut transporter en $D$ le moment dynamique du cycliste en translation.

#### Solution

On isole le système entier $\{1+c\}$. Les actions entre le cycliste et le vélo disparaissent. On applique le théorème du moment dynamique en **$D$ fixe dans le référentiel galiléen**, sur l’axe $\vec x=\vec y\wedge\vec z$. L’intérêt de ce choix est de ne conserver **qu’une seule inconnue d’appui**.

| Action extérieure | Moment en $D$ projeté sur $\vec x$ |
|---|---:|
| Réaction en $D$ | $0$ |
| Réaction en $E$ | $2dN_E$ ; le terme en $T_E$ est colinéaire à $\overrightarrow{DE}$ |
| Poids du vélo | $-dm_1g$ |
| Poids du cycliste | $(c-d)mg$ |

Pour le membre dynamique, seul le cycliste contribue. Son mouvement étant une translation, son moment dynamique propre en $G$ est nul, mais le moment en $D$ de $m\gamma\vec z$ ne l’est pas. Le bras de levier de cette résultante horizontale vaut $b+e$. Par conséquent :

$$2dN_E-dm_1g+(c-d)mg=m(b+e)\gamma.$$

$$\boxed{N_E=\frac{(m_1+m)gd-mgc+m(b+e)\gamma}{2d}}$$

Deux contrôles de signe : au repos avec $c=0$, chaque appui porte la moitié du poids total ; pour $c>0$ ou pour $\gamma<0$, l’appui $E$ se décharge. La hauteur $h$ du centre du vélo n’intervient pas, car son poids est vertical et ce vélo est immobile.

### Q30
> [!INDICATION]
> Un appui unilatéral peut pousser mais pas tirer. Quelle valeur de sa réaction marque la frontière du domaine de contact ?

#### Solution

À la limite du décollement en $E$, on pose $N_E=0$. On isole d’abord l’accélération dans la formule littérale :

$$\gamma_{\mathrm{crit}}=-\frac{g\big((m_1+m)d-mc\big)}{m(b+e)}.$$

Ici $(m_1+m)d-mc=20{,}25\ \mathrm{kg\,m}$ et $m(b+e)=143{,}75\ \mathrm{kg\,m}$. Il vient :

$$\boxed{\gamma_{\mathrm{crit}}\simeq-1{,}38\ \mathrm{m\,s^{-2}}}$$

Le signe indique la décélération déchargeant $E$. Le seuil en module dépasse **0,5 m/s²**. Pour cette décélération de service, $N_E$ reste positif, voisin de **254 N**. Le modèle valide donc **la stabilité vis-à-vis du basculement transversal** dans le cas demandé, pas l’ensemble des fonctions d’inclinaison.

> [!PIEGE]
> Chercher le seuil de glissement avec un coefficient d’adhérence répondrait à une autre question. Le basculement commence quand une réaction **normale** s’annule.

### IV.B — Dimensionnement du vérin

### Q31
> [!INDICATION]
> Écrire la position de $B$ une fois en passant par $A$, une fois en partant de $O$ suivant l’axe du vérin. Dériver les deux positions dans le même référentiel.

#### Solution

Du côté du vélo, $\overrightarrow{OB}=\overrightarrow{OA}+R\vec y_1$. Le premier vecteur est fixe dans 0. La base 1 tourne à la vitesse angulaire $\dot\theta_1$ et la dérivée de $\vec y_1$ dans 0 vaut $-\dot\theta_1\vec x_1$. On obtient :

$$\boxed{\vec V_{B\in1/0}=-R\dot\theta_1\vec x_1}$$

Du côté du vérin, $\overrightarrow{OB}=\lambda(t)\vec x_2$. Il faut dériver **la longueur et la direction**. Comme la dérivée de $\vec x_2$ vaut $\dot\theta_2\vec y_2$ :

$$\boxed{\vec V_{B\in2/0}=\dot\lambda\vec x_2+\lambda\dot\theta_2\vec y_2}$$

Le premier terme est la composante axiale recherchée pour le dimensionnement de la tige ; le second apparaît parce que le vérin lui-même pivote.

### Q32
> [!INDICATION]
> L’articulation en $B$ impose une condition vectorielle. Projeter sur l’axe qui élimine la vitesse de rotation du vérin.

#### Solution

Le point d’articulation a une même vitesse géométrique vue depuis chacun des deux chemins cinématiques. On égalise donc les résultats de Q31 :

$$-R\dot\theta_1\vec x_1=\dot\lambda\vec x_2+\lambda\dot\theta_2\vec y_2.$$

Le produit scalaire par $\vec x_2$ annule la contribution en $\vec y_2$. L’angle entre les deux vecteurs $\vec x_1$ et $\vec x_2$ est la différence des angles absolus :

$$\boxed{\dot\lambda=-R\dot\theta_1\cos(\theta_2-\theta_1)}$$

Le signe a un sens : pour un cosinus positif, une rotation dans le sens $\dot\theta_1>0$ correspond à un **raccourcissement** du vérin avec le paramétrage donné.

### Q33
> [!INDICATION]
> Le produit du rayon par la vitesse angulaire est une vitesse de point. La vitesse de tige n’en est qu’une projection, variable au cours du mouvement.

#### Solution

En dimensionnement on compare des modules. Il faut donc rechercher sur toute la plage angulaire le maximum de $|\cos(\theta_2-\theta_1)|$ :

$$v_{\mathrm{tige,max}}=R|\dot\theta_1|\max|\cos(\theta_2-\theta_1)|.$$

Avec $R=250$ mm et $|\dot\theta_1|=0{,}023\ \mathrm{rad\,s^{-1}}$, la vitesse non projetée vaut **5,75 mm/s**. Ce résultat donne un majorant sûr, mais pas encore le maximum réellement atteint par la tige.

La courbe de projection de la figure 22 n’est pas visible. Néanmoins, le texte qui prépare Q34 donne le cas le plus défavorable à **5,2 mm/s**. Cela permet de retrouver la valeur de dimensionnement et de contrôler l’ordre de grandeur du facteur de projection : $5{,}2/5{,}75\simeq0{,}90$. On distingue ainsi la **valeur retenue par l’énoncé** d’une lecture de courbe qui n’a pas pu être faite.

### Q34
> [!INDICATION]
> Construire le bilan dans le sens de l’énergie : entrée électrique, pertes, sortie mécanique. De quel côté doit se trouver la plus grande des deux puissances ?

> [!INDICATION]
> En monophasé, la puissance active disponible n’est pas en général le simple produit de la tension et du courant efficaces.

#### Solution

La tige doit fournir simultanément l’effort de 1500 N et la vitesse de $5{,}2\times10^{-3}$ m/s. La puissance utile est donc :

$$P_u=Fv=7{,}8\ \mathrm W.$$

Avec un rendement $\eta=P_u/P_{\mathrm{abs}}$ de 0,3, la puissance électrique active à fournir est plus grande :

$$\boxed{P_{\mathrm{abs,nécessaire}}=\frac{7{,}8}{0{,}3}=26\ \mathrm W}$$

La puissance apparente maximale est de $120\times0{,}5=60$ VA. En tenant compte du facteur de puissance, l’alimentation peut fournir **48 W actifs**. Le même contrôle peut s’écrire en courant : $I_{\mathrm{nécessaire}}=26/(120\times0{,}8)\simeq0{,}27$ A, inférieur aux 0,5 A disponibles.

**Conclusion :** la capacité énergétique en régime permanent convient au point de fonctionnement demandé. Ce calcul ne donne ni la course géométrique disponible ni le courant de démarrage.

## Partie V — Synthèse

Le tableau final demande de qualifier une *preuve*. Une mesure radio, une identification sur essai moteur, un calcul de dynamique et une simulation de l’asservissement ne vérifient pas la même chose.

### Q35
> [!INDICATION]
> Pour chaque identifiant, recopier mentalement les sous-critères quantifiés. Associer à chacun un résultat et préciser s’il provient d’un essai, d’un modèle ou d’une simulation.

> [!INDICATION]
> Une absence de mesure n’est pas un échec à l’essai. Si un seul volet d’une exigence est établi, formuler une validation limitée à ce volet.

#### Solution

| Exigence | Verdict justifiable | Éléments de preuve |
|---|---|---|
| **1.2.1 — Permettre un parcours virtuel** | **Fonction de profil établie ; conformité radio indéterminée sur l’extraction.** | Le parcours d’exemple et l’algorithme de différences d’altitude permettent d’obtenir les pentes. La qualité de réception relève d’une **expérimentation** : centre du canal, bande d’au moins 8 MHz et niveau supérieur à $-70$ dBm sont à vérifier sur A. |
| **1.2.2 — Donner la sensation de résistance au pédalage** | **Commande de position validée sur le modèle pour $K_\omega<K_c\le K_D$ ; restitution de l’amplitude maximale à confirmer sur les caractéristiques.** | La **modélisation** des efforts est recalée sur des **essais**. Le couple requis est comparé à la caractéristique du frein à 25 km/h. La chaîne moteur est identifiée ; les critères d’asservissement sont vérifiés analytiquement et peuvent être confrontés aux **simulations** de D. |
| **1.1 — Incliner le vélo** | **Stabilité transversale et puissance à la vitesse prescrite validées dans le modèle. Validation complète de la plage $\pm20\,\%$ non établie ici.** | La **dynamique** donne un seuil en module de 1,38 m/s², supérieur à 0,5 m/s². La **cinématique** relie 0,023 rad/s au besoin de vitesse de tige. Le **bilan de puissance** donne 26 W absorbés pour 48 W disponibles. |

Pour compléter le dernier verdict, il faudrait notamment vérifier la course réalisable et l’absence de basculement aux deux configurations extrêmes. Une pente de 20 % correspond à une inclinaison de $\arctan(0{,}20)\simeq11{,}3^\circ$, et non à $20^\circ$. Le calcul de puissance ne fait pas ce contrôle.

La figure F mentionne un axe « longitudinal ». Pour l’inclinaison avant-arrière, on retient **l’axe transversal** de l’exigence 1.1 en figure 2 ; le basculement latéral étudié en Q28–Q30 est un risque distinct.

### Q36
> [!INDICATION]
> Comparer les deux vélos sur les mêmes critères. Pour chaque gain d’immersion, rechercher l’organe ou le service supplémentaire dont il dépend.

#### Solution

| Vélo | Inconvénients | Avantages |
|---|---|---|
| **Pro-Form TDF** | La vidéo de parcours dépend de la connexion et des services de données. La coordination du frein piloté, du vérin, des capteurs et de la commande augmente la complexité de réglage et d’entretien. | La route est visualisée ; l’assiette et la résistance varient avec le parcours. Le cycliste relie une sensation d’effort et une position physique au terrain qu’il voit. |
| **Traditionnel** | Pas d’inclinaison physique ni de défilement Google Maps synchronisé dans la comparaison proposée ; un réglage d’effort seul ne restitue pas toutes les sensations du relief. | Architecture plus simple et utilisation de base indépendante de la qualité du Wi-Fi ; moins de sous-systèmes à synchroniser ou à maintenir. |

Le compromis n’oppose pas un vélo « qui freine » à un vélo « qui ne freine pas » : un vélo traditionnel peut offrir une résistance réglable. La différence étudiée est **l’adaptation coordonnée au parcours** et la complexité nécessaire pour la réaliser.

## Bilan

Trois démarches sont transposables à d’autres sujets de sciences industrielles :

- **Identifier la bonne grandeur à comparer.** Pour le frein, convertir la force en couple avec le rayon du vélo réel ; pour le vérin, convertir la puissance utile en puissance électrique active avant de comparer à l’alimentation.
- **Lire une exigence d’asservissement comme une contrainte sur un paramètre.** Le gain doit être assez élevé pour la coupure, mais pas trop élevé pour l’amortissement. L’intégrateur assure la précision en échelon ; il ne garantit ni le temps de réponse ni le dépassement.
- **Choisir une projection qui élimine les inconnues inutiles.** Un moment en $D$ isole la réaction de l’autre appui ; un produit scalaire suivant l’axe du vérin isole la vitesse de tige.

Pour réviser, refaire Q23 et Q26 sur un même Bode, puis Q29 en contrôlant le signe de chaque moment. Ces exercices permettent de retrouver les deux conclusions les plus sensibles de l’épreuve : **un intervalle de réglage**, et non un gain unique ; **une stabilité vérifiée dans une configuration donnée**, et non une validation sans réserve de tout le dispositif.
