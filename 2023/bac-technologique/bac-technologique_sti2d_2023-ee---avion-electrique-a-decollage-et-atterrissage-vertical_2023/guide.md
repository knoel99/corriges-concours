# Bac technologique STI2D — 2023-EE - Avion électrique à décollage et atterrissage vertical 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2edf4a378ebfc9501b0bfa6315a07e1a770f3626#diff-045595b1c8d5c5d59d678f51e86f5e7aee728ac5830ed84903381b748feb977a) |

## Présentation du sujet

Cet oral de contrôle de STI2D, spécialité Énergies et environnement (2023-22-EE), porte sur l’e-hang 216, un avion électrique à décollage et atterrissage vertical (ADAV) envisagé pour une mission des sapeurs-pompiers. La préparation dure une heure. Les vingt minutes d’interrogation commencent par un exposé de dix minutes.

- **Q1 à Q5** situent le projet dans le développement durable, puis vérifient l’équilibre en vol stationnaire, la puissance des moteurs dans un scénario de panne et le débit de la liaison vidéo.
- **Q6 à Q10** font suivre la chaîne de puissance de la batterie au moteur, puis calculer l’autonomie restante lorsque le pilote ramène une personne secourue.

Les calculs des Q2, Q3 et Q8 sont directs. La difficulté tient surtout à l’usage du dossier technique. Lors de la préparation, repérer les données de chaque partie et garder les Q7 à Q9 groupées. Pour l’exposé, expliquer le critère de puissance des moteurs et celui du débit du réseau, puis quantifier l’effet de la charge sur le retour.

## Partie relative aux enseignements communs

**Rappels de cours.** Dans le modèle du sujet, la sustentation et le poids sont les deux forces verticales à considérer en vol stationnaire. Leur somme vectorielle est nulle. Le poids dépend de la masse totale embarquée. Pour comparer deux débits ou deux puissances, mettre les grandeurs dans la même unité et les rapporter au même système.

### Q1

> [!INDICATION]
> Pour chaque avantage, repérer ce qui est amélioré. Les trois piliers concernent le milieu de vie, les personnes et les coûts.

#### Solution

| Pilier | Avantages annoncés et justification |
| --- | --- |
| Environnemental | Les moteurs électriques et les petites hélices réduisent les nuisances sonores annoncées. La baisse des émissions de gaz à effet de serre répond à l’enjeu climatique. |
| Social | Les couples coaxiaux commandés indépendamment et la gestion autonome du vol contribuent à la sécurité des passagers. La diminution du bruit améliore aussi le cadre de vie des riverains. |
| Économique | L’alimentation électrique et la moindre consommation d’énergie réduisent les coûts d’exploitation annoncés. Le dossier cite aussi la réduction des coûts de production et de maintenance. |

> [!METHODE]
> Quand un avantage touche deux piliers, justifier le rattachement par son effet. Une baisse de consommation concerne l’économie par les dépenses évitées et l’environnement par les ressources mobilisées.

### Q2

> [!INDICATION]
> Utiliser le DTR1 pour donner le sens de chaque force, puis le DTR2 pour identifier les deux masses qui interviennent dans le poids.

#### Solution

Le poids $\vec P$ s’exerce vers le bas. La sustentation $\vec T$, somme des actions des hélices, s’exerce vers le haut. En stationnaire, l’avion reste à altitude constante et l’équilibre vertical s’écrit

$$\vec T + \vec P = \vec 0$$

La masse totale à charge maximale est $m = 480\,\mathrm{kg}$, obtenue en additionnant les 260 kg du véhicule et les 220 kg de charge autorisée.

$$T = mg$$

$$T = 480\times 9{,}81\,\mathrm{N}$$

$$\boxed{T \approx 4{,}71\,\mathrm{kN}}$$

> [!PIEGE]
> Le DTR2 exprime les masses en kilogrammes. Le produit par $g$ donne une force en newtons. La sustentation calculée est celle de l’ensemble des hélices.

### Q3

> [!INDICATION]
> Suivre le trajet d’une extrémité de pale pendant un tour. Le DTR2 fournit la longueur qui permet de calculer l’aire à l’intérieur de ce trajet.

#### Solution

Pendant un tour, l’extrémité d’une pale décrit un cercle. Les pales balayent le disque de ce cercle, dont le rayon $r$ est la moitié du diamètre.

$$r = \frac{D}{2}$$

$$S = \pi r^2$$

$$S = \frac{\pi D^2}{4}$$

Avec $D = 1{,}6\,\mathrm m$, chaque hélice balaye une surface de

$$\boxed{S \approx 2{,}01\,\mathrm{m^2}}$$

> [!PIEGE]
> Le diamètre entier dans $\pi r^2$ produirait une aire quatre fois trop grande. La question demande l’aire pour une hélice.

### Q4

> [!INDICATION]
> Le DTR3 décrit la répartition des moteurs en couples coaxiaux. Compter ceux qui restent en service lorsque chaque couple en perd un.

> [!INDICATION]
> Dans la formule fournie, commencer par déterminer la poussée attribuée à un seul moteur. Employer les valeurs fixées pour ce calcul et comparer à la puissance d’un moteur dans le DTR2.

#### Solution

Il y a huit couples de moteurs coaxiaux. Avec un moteur en service par couple, on compte huit moteurs actifs. On adopte les valeurs imposées à cette question pour la sustentation et l’aire balayée.

$$\frac{T}{N} = \frac{4\,800}{8}\,\mathrm{N}$$

La poussée demandée par moteur est donc de 600 N. Elle intervient au cube dans la formule de puissance induite avant de prendre la racine carrée.

$$P = \sqrt{\frac{(T/N)^3}{2\rho S}}$$

$$P = \sqrt{\frac{600^3}{2\times1{,}225\times2}}\,\mathrm W$$

$$\boxed{P \approx 6{,}64\,\mathrm{kW}}$$

Le DTR2 annonce 19 kW par moteur. **Le moteur dispose d’une puissance supérieure à celle requise par le modèle de vol stationnaire.**

> [!METHODE]
> Dans un dimensionnement, préciser le périmètre de chaque grandeur. La sustentation $T$ concerne l’appareil entier, tandis que $S$ et $P$ concernent une hélice et son moteur. L’énoncé fournit directement les valeurs de $T$ et de $S$ à retenir pour Q4.

### Q5

> [!INDICATION]
> Dans le diagramme du DTR5, suivre la branche « Transmission vidéo » jusqu’à l’exigence de débit. Comparer sa valeur avec chacune des deux variantes de 4G du DTR4.

#### Solution

La figure 6 donne **38 Mbit/s** pour l’exigence 3.1.3 « Débit ». Il s’agit du débit du flux vidéo à envoyer vers le centre de contrôle. Les valeurs du DTR4 sont déjà dans la même unité pour les deux variantes de 4G.

| Connexion | Débit moyen (DTR4) | Conclusion pour le flux vidéo |
| --- | --- | --- |
| 4G ordinaire | 25 Mbit/s | Insuffisant pour un flux à 38 Mbit/s. |
| 4G LTE Advanced | 75 Mbit/s | Supérieur aux 38 Mbit/s requis. |

**La 4G LTE Advanced satisfait le critère sur la base du débit moyen indiqué.** C’est le type de 4G prévu par l’exigence « Connectivité » du DTR5.

> [!METHODE]
> Lire d’abord la valeur exigée, puis la valeur disponible. Ici, le dossier fournit un débit moyen. Pour une transmission continue, c’est le débit effectivement disponible pendant le vol qui doit couvrir le flux.

## Partie relative à l'enseignement spécifique

**Rappels de cours.** Un watt est une unité de puissance. Un kilowattheure est une unité d’énergie. À puissance constante, la durée est l’énergie disponible divisée par la puissance consommée. Pour calculer un rendement, prendre les puissances d’entrée et de sortie de la même chaîne, ici celle d’un moteur et de son alimentation.

### Q6

> [!INDICATION]
> Pour chaque bloc de la figure 7, lire le nom et l’unité du signal qui en sort. Chercher dans l’énoncé l’expression qui calcule cette grandeur.

> [!INDICATION]
> Un tour correspond à $2\pi$ radians. La puissance mécanique en rotation s’obtient en multipliant le couple par la vitesse angulaire.

#### Solution

Le **bloc A** reçoit le diamètre et produit la surface balayée. La formule emploie le diamètre $D$ en mètres.

$$S = \frac{\pi D^2}{4}$$

Le schéma indique un diamètre en millimètres à l’entrée. Si l’entrée du bloc est $D_{\mathrm{mm}}$, la conversion fait partie du calcul.

$$S = \frac{\pi (D_{\mathrm{mm}}/1000)^2}{4}$$

Le **bloc B** reçoit la vitesse de rotation $N$ en tours par minute et fournit la vitesse angulaire en radians par seconde. Un facteur $2\pi$ convertit les tours en radians et la division par 60 convertit la cadence par minute en cadence par seconde.

$$\omega = \frac{2\pi N}{60}$$

Le **bloc C** reçoit la puissance mécanique en watts et la vitesse angulaire en radians par seconde. Son signal de sortie est le couple en newtons-mètres.

$$C = \frac{P}{\omega}$$

> [!PIEGE]
> La lettre $N$ désigne ici la vitesse de rotation. À la Q4, la même lettre désignait le nombre de moteurs actifs.

### Q7

> [!INDICATION]
> Dans la légende de la figure 8, repérer les deux courbes du cas avec la personne secourue. Lire les puissances sur l’axe vertical.

> [!INDICATION]
> Identifier la puissance utile et la puissance fournie pour un moteur, puis écrire le quotient qui donne un rendement inférieur à 1.

#### Solution

Le cas 2 ajoute une personne de 85 kg au véhicule et à son pilote. Sur la figure 8, les deux courbes de ce cas sont horizontales. On lit l’ordonnée de chaque plateau par interpolation entre les graduations de puissance.

| Case du tableau 3 | Lecture dans la figure 8 | Puissance |
| --- | --- | --- |
| **1** | Courbe bleue à ronds, « CAS 2 : Pmoteur », juste sous 7 000 W | **Environ 6 850 W** |
| **2** | Courbe rouge à losanges, « CAS 2 : Pbatterie », au-dessus de 8 000 W | **Environ 8 250 W** |

La puissance utile est celle à la sortie du moteur. La puissance fournie à cette chaîne est celle en sortie de la batterie correspondant à ce moteur. L’écart entre les deux traduit les pertes dans la chaîne.

$$\eta_2 = \frac{P_{\mathrm{moteur},2}}{P_{\mathrm{batterie},2}}$$

$$\eta_2 \approx \frac{6\,850}{8\,250}$$

$$\boxed{\eta_2 \approx 0{,}83}$$

On inscrit **0,83** en **case 3**, soit environ 83 %. La précision est celle d’une lecture graphique.

> [!PIEGE]
> Le rendement de 0,85 imprimé dans le tableau 3 appartient au cas 1. Recalculer le rendement avec les deux puissances du cas 2.

### Q8

> [!INDICATION]
> Partir de l’énergie donnée au décollage, puis écrire la part restante en soustrayant la part consommée pendant l’aller.

#### Solution

La batterie est pleine au départ. On reporte en **case 4** l’énergie initiale **14,4 kWh** donnée par l’énoncé. La fraction restante au moment du retour correspond à 80 % de cette énergie.

$$E_{80} = E_{100}\left(1 - \frac{20}{100}\right)$$

$$E_{80} = 0{,}80\times 14{,}4\,\mathrm{kWh}$$

$$\boxed{E_{80} = 11{,}52\,\mathrm{kWh}}$$

On inscrit **11,52 kWh** en **case 5**. Les deux cases sont communes aux cas 1 et 2 dans le tableau 4. Cette énergie correspond à celle disponible avant le retour, quel que soit le chargement retenu pour ce retour.

### Q9

> [!INDICATION]
> La puissance de la case 2 correspond à l’alimentation d’un seul moteur. Utiliser le nombre de moteurs actifs indiqué au tableau 4.

> [!INDICATION]
> Diviser l’énergie en kWh par la puissance totale en kW. Convertir l’heure décimale en minutes avant de formater la réponse.

#### Solution

Les huit moteurs fonctionnent en même temps. On additionne leurs puissances d’alimentation, chacune étant estimée par la puissance de la case 2.

$$P_{\mathrm{batterie\ totale}} = N\,P_{\mathrm{batterie},2}$$

$$P_{\mathrm{batterie\ totale}} \approx 8\times 8\,250\,\mathrm W$$

$$\boxed{P_{\mathrm{batterie\ totale}} \approx 66\,\mathrm{kW}}$$

On inscrit **environ 66 000 W** en **case 6**. Comme les courbes de puissance sont constantes dans la simulation, on calcule le temps pendant lequel la batterie peut fournir cette puissance à partir de l’énergie disponible au début du retour.

$$t_{\mathrm{retour}} = \frac{E_{80}}{P_{\mathrm{batterie\ totale}}}$$

$$t_{\mathrm{retour}} \approx \frac{11{,}52}{66}\,\mathrm h$$

$$t_{\mathrm{retour}} \approx 0{,}1745\,\mathrm h$$

Une heure vaut 60 minutes. L’autonomie disponible pour le retour est donc d’environ 10,47 min, soit environ 10 min 28 s. À la minute la plus proche, on reporte **`00:10`** en **case 7**.

> [!PIEGE]
> Pour calculer l’autonomie, utiliser la puissance totale tirée de la batterie. La puissance mécanique en sortie du moteur omet les pertes et conduirait à surestimer le temps disponible.

### Q10

> [!INDICATION]
> Comparer les autonomies de retour des deux colonnes du tableau 4. Formuler une condition reliant la durée du trajet de secours au temps de vol restant.

#### Solution

En ajoutant la personne secourue, la masse embarquée augmente. Il faut davantage de puissance pour la soutenir et l’énergie disponible au départ du retour est la même dans les deux cas. Avec le pilote seul, le tableau 4 prévoit environ 15 min de retour. Avec une personne supplémentaire, le calcul donne environ 10 min et demie à la puissance simulée.

**Ce véhicule peut donc convenir à des trajets de secours courts.** Le décollage et l’atterrissage verticaux permettent d’utiliser une aire de posé proche du lieu d’intervention. Pour conserver une marge d’énergie, la durée du retour avec la personne, manœuvres comprises, doit rester inférieure à l’autonomie calculée.

## Bilan

- **Équilibre et dimensionnement (Q2 à Q4).** Raisonner d’abord à l’échelle de l’appareil entier. Répartir ensuite la poussée entre les moteurs actifs et comparer les puissances à l’échelle d’un seul moteur.
- **Lecture de documents (Q5 à Q7).** Associer une exigence à la grandeur disponible, une formule à la sortie d’un bloc et chaque plateau à la courbe identifiée par sa légende.
- **Rendement et autonomie (Q7 à Q10).** Retrouver le sens des flux dans la chaîne de puissance. Passer de la puissance d’alimentation d’un moteur à celle de l’ensemble, calculer la durée en heures avec des kWh et des kW, puis convertir en minutes avant l’arrondi.

Pour refaire un calcul du même type, revoir les conversions entre W et kW, entre tours par minute et radians par seconde, et entre heures décimales et heures-minutes. Dans une comparaison d’autonomies, identifier ce qui est identique dans les deux cas et isoler la grandeur qui change.
