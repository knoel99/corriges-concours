# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c137cf35c4062644ed2dfc7ae57f221810dadae0#diff-417d1961ef5d7ae93dddcdc3965e3fe7fb7d3bf2ca7c6f0e0dbd00630f692810) |

## Présentation du sujet

L’épreuve 21-SCIPCJ2ME2 dure quatre heures. La partie de sciences de l’ingénieur (trois heures indicatives, coefficient 12) porte sur le navire Energy Observer. La partie de sciences physiques (une heure indicative, coefficient 4) s’écrit sur une copie séparée. La calculatrice en mode examen ou une calculatrice sans mémoire de type collège est autorisée.

| Séquence | Consigne du sujet | Notions mises en jeu |
| --- | --- | --- |
| Sous-parties 1 et 2 de sciences de l’ingénieur | Traiter les deux | Bilan d’énergie, association de panneaux, comparaison de courbes et validation d’un modèle |
| Sous-parties 3 et 4 de sciences de l’ingénieur | Choisir l’une des deux | Liaisons, trajectoires et moments pour le choix 1. Transmission d’une trame, fonction affine et diagramme d’états pour le choix 2 |
| Exercices A, B et C de sciences physiques | Choisir deux exercices | Gravitation et loi des aires pour A. Transferts thermiques pour B. Interférences sonores pour C |

Le guidé traite toutes les options. Les premières questions de chaque exercice sont accessibles en mobilisant directement le cours. En sciences de l’ingénieur, réservez du temps aux relevés sur les figures 5, 8 et 10. Les dates de déclenchement de la pile et les taux de charge servent plusieurs fois. Pour le choix 1, les documents-réponses montrent à quels endroits compléter le graphe des liaisons et effectuer les mesures de longueur.

## Partie 1 — Sciences de l’ingénieur

## Sous-partie 1 — Autonomie énergétique de l’Energy Observer

Le bilan porte d’abord sur un intervalle de décharge, puis sur la traversée entière. À chaque étape, les bornes de l’intervalle déterminent quels équipements fournissent de l’énergie. La dernière question étudie le raccordement électrique des panneaux.

**Rappel de cours.** Sur un intervalle de durée $\Delta t$, un équipement de puissance électrique constante $P$ échange l’énergie

$$E=P\Delta t$$

Avec les puissances en kW et les durées en heures, les énergies sont en kWh. Le taux de charge est un rapport au stock maximal. Une variation de taux de charge s’applique donc à la capacité du parc. Pour les panneaux identiques utilisés dans les mêmes conditions, une association en série augmente la tension et une association en parallèle augmente le courant.

### Q1.1

> [!INDICATION]
> Parcourez les blocs reliés aux exigences de production et de stockage. Pour chaque dispositif, identifiez l’énergie reçue, la forme sous laquelle elle peut être stockée et l’énergie que le dispositif fournit.

#### Solution

Les **panneaux photovoltaïques** alimentent électriquement le bateau à partir du rayonnement solaire. En hydrogénération, les **hélices** entraînent les moteurs réversibles, qui fonctionnent en générateurs. Les ailes Oceanwings exploitent l’énergie du vent pour propulser le bateau et permettent ainsi ce mode de production en navigation.

Le stockage à court terme est assuré par les **batteries lithium-ion** (parc principal de 400 V et parc de bord de 24 V). Le stockage à long terme est assuré par l’**hydrogène comprimé** dans des réservoirs. Le surplus électrique permet de produire cet hydrogène par électrolyse après dessalement de l’eau de mer. La **pile à combustible** convertit ensuite l’énergie chimique de l’hydrogène en électricité.

> [!METHODE]
> Suivez le trajet de l’énergie lors d’un excédent solaire, puis lors d’un manque de production. Cette lecture permet de placer l’électrolyseur, les réservoirs et la pile à combustible dans le bon ordre.

### Q1.2

> [!INDICATION]
> Sur la courbe du troisième jour, repérez l’événement qui ouvre l’intervalle de la question.

> [!INDICATION]
> Cherchez dans le diagramme de définition des blocs la capacité en kWh du parc principal, puis appliquez-lui la fraction lue.

#### Solution

À 4 h 53, la pile s’arrête et le taux de charge du parc 400 V est d’environ **80 %** (figure 5). La capacité énergétique du parc principal vaut 112 kWh (figure 3). Pour un taux de charge $s$ exprimé en fraction,

$$E_{\text{début}}=sE_{\max}$$

$$\boxed{E_{\text{début}}\simeq89{,}6\ \mathrm{kWh}}$$

> [!PIEGE]
> Le début de l’intervalle étudié est défini par un arrêt de la pile le troisième jour. Les 400 V identifient le parc de batteries dont il faut relever la capacité.

### Q1.3

> [!INDICATION]
> Faites l’inventaire des équipements qui fournissent de l’énergie pendant l’intervalle. Reliez l’énergie des moteurs à la variation du stock dans les batteries.

> [!INDICATION]
> Déterminez la durée en heures décimales avant de calculer la puissance moyenne.

#### Solution

De 4 h 53 à 11 h 50, le parc de batteries alimente seul la propulsion selon les hypothèses de la question. Le taux de charge passe d’environ 80 % à 30 %.

$$E_{\mathrm{moteurs}}=(s_{\text{début}}-s_{\text{fin}})E_{\max}$$

$$\boxed{E_{\mathrm{moteurs}}\simeq56\ \mathrm{kWh}}$$

La décharge dure 6 h 57, soit 6,95 h.

$$P_{\mathrm{moteurs}}=\frac{E_{\mathrm{moteurs}}}{\Delta t}$$

$$\boxed{P_{\mathrm{moteurs}}\simeq8{,}1\ \mathrm{kW}}$$

La puissance trouvée est une estimation sur un intervalle où le sujet attribue la décharge à la seule propulsion. À partir de Q1.4, le sujet fixe une puissance de 7,7 kW pour les bilans suivants.

### Q1.4

> [!INDICATION]
> Relevez les trois durées de fonctionnement dans la figure 5. Tenez compte du passage de minuit et de l’heure d’arrivée.

> [!INDICATION]
> Pour chaque fonctionnement, comptez à la fois la variation du stock des batteries et l’énergie absorbée par les moteurs.

#### Solution

Pendant les trois fonctionnements de la pile, celle-ci recharge les batteries et alimente les moteurs. La figure 5 donne les durées et les variations de charge suivantes.

| Fonctionnement de la pile | Durée | Taux de charge |
| --- | --- | --- |
| Jour 2, de 1 h 48 à 8 h 06 | 6 h 18 | 30 % à 80 % |
| Jour 2 à 22 h au jour 3 à 4 h 53 | 6 h 53 | 30 % à 80 % |
| Jour 3, de 11 h 50 à l’arrivée à 12 h 50 | 1 h | 30 % à environ 40 % |

La durée cumulée est de 14 h 11. Les batteries récupèrent deux fois 50 points de charge et une fois environ 10 points.

$$E_{\mathrm{recharge}}=E_{\max}\sum_i\Delta s_i$$

$$E_{\mathrm{recharge}}\simeq123{,}2\ \mathrm{kWh}$$

Avec la puissance de propulsion de 7,7 kW fixée pour ce bilan, on obtient

$$E_{\mathrm{pile}}=E_{\mathrm{recharge}}+P_{\mathrm{moteurs}}\Delta t_{\mathrm{pile}}$$

$$E_{\mathrm{pile}}\simeq\left(123{,}2+7{,}7\left(14+\frac{11}{60}\right)\right)\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{pile}}\simeq232\ \mathrm{kWh}}$$

### Q1.5

> [!INDICATION]
> Comparez les taux de charge aux deux extrémités de la figure 5, puis calculez la durée entre les dates de départ et d’arrivée.

> [!INDICATION]
> Écrivez un bilan où les stocks et apports d’un côté équilibrent les consommations et le stock restant de l’autre.

#### Solution

À 13 h le jour 1, le parc affiche environ 85 % de charge. À 12 h 50 le jour 3, il affiche environ 40 % (figure 5). On applique ces fractions à la capacité de 112 kWh.

$$\boxed{E_i\simeq95\ \mathrm{kWh}}$$

$$\boxed{E_f\simeq45\ \mathrm{kWh}}$$

Sur les 47 h 50 de traversée, la propulsion à 7,7 kW consomme environ 368 kWh. On ajoute les 60 kWh de vie à bord.

$$E_{\text{consommée}}=P_{\mathrm{moteurs}}\Delta t_{\text{traversée}}+E_{\mathrm{vie}}$$

$$E_{\text{consommée}}\simeq428\ \mathrm{kWh}$$

Les panneaux et la pile fournissent environ 377 kWh. Le reste provient de la diminution du stock dans les batteries.

$$E_{\mathrm{disponible}}=E_{\mathrm{solaire}}+E_{\mathrm{pile}}+E_i-E_f$$

$$E_{\mathrm{disponible}}\simeq427\ \mathrm{kWh}$$

Le bilan s’équilibre à la précision des lectures. **Le bateau est autonome sur cette traversée avec ses apports et ses stocks embarqués.** Il termine avec environ 40 % de charge dans le parc principal.

On peut aussi écrire la conservation sur l’ensemble de la traversée, au niveau électrique et avec les pertes négligées dans le sujet.

$$E_i+E_{\mathrm{solaire}}+E_{\mathrm{pile}}=E_f+E_{\text{consommée}}$$

> [!METHODE]
> La variation de stock se mesure entre deux instants. Pour calculer ce que les batteries ont fourni au bilan global, prenez le stock initial diminué du stock final. Les recharges intermédiaires figurent déjà dans les apports de la pile et des panneaux.

### Q1.6

> [!INDICATION]
> Suivez les connexions en partant des bornes principales. Comptez le nombre de panneaux traversés dans une branche, puis le nombre de branches branchées aux mêmes bornes.

#### Solution

En série, les tensions des panneaux s’additionnent. En parallèle, les intensités des branches s’additionnent. En suivant les connexions de la figure 6, on obtient les valeurs suivantes dans les conditions de l’énoncé.

| Montage | Association | Tension (V) | Intensité (A) |
| --- | --- | --- | --- |
| A | Deux branches en parallèle de trois panneaux en série | $3\times17{,}1=51{,}3$ | $2\times5{,}9=11{,}8$ |
| B | Six panneaux en parallèle | 17,1 | $6\times5{,}9=35{,}4$ |
| C | Six panneaux en série | $6\times17{,}1=102{,}6$ | 5,9 |

**Le montage A** dépasse simultanément 50 V et 11 A.

> [!METHODE]
> On peut dimensionner d’abord les branches, puis leur nombre. Chaque branche doit dépasser la tension minimale avec les panneaux en série. On met ensuite assez de branches en parallèle pour dépasser l’intensité requise. On vérifie les deux inégalités séparément.

## Sous-partie 2 — Propulser mieux et consommer moins

Les figures présentent d’abord une mesure et une simulation du trajet sans ailes, puis deux simulations pour comparer les versions du bateau. Repérez le statut de chaque courbe et lisez les taux de charge sur l’axe de gauche. L’axe de droite repère les phases d’ensoleillement.

**Rappel de cours.** L’écart absolu entre un résultat calculé et une mesure s’exprime dans l’unité de la grandeur. L’écart relatif rapporte cet écart absolu à la valeur de référence. On l’exprime le plus souvent en pourcentage. Un seuil de validation s’applique à l’indicateur défini pour la comparaison.

### Q1.7

> [!INDICATION]
> Utilisez la courbe d’ensoleillement pour repérer les plages à comparer. Sur chacune, suivez les deux courbes de charge.

> [!INDICATION]
> Repérez les maxima, les instants où les courbes atteignent les seuils et les pentes pendant les recharges.

#### Solution

**Avec apport solaire**, le premier jour, le taux mesuré culmine vers 95 à 96 %, quelques points au-dessus du taux simulé qui atteint environ 90 %. En milieu de deuxième journée, les deux taux sont proches, autour de 70 à 78 %. Ils s’écartent ensuite. Vers 21 h 02, on lit environ 55 % de charge mesurée et 65 % de charge simulée.

**Sans apport solaire**, les deux courbes montrent une décharge suivie d’une recharge par la pile. Les pentes de décharge sont du même ordre, particulièrement au début de la première nuit. La simulation fait remonter les batteries à 80 % plus rapidement après le déclenchement de la pile. En deuxième soirée, la courbe mesurée atteint 30 % plus tôt que la simulation.

Les écarts peuvent provenir de la modélisation de l’électricité effectivement produite pour un éclairement donné, de la puissance de propulsion supposée constante, des usages à bord et des rendements des transferts d’énergie.

> [!METHODE]
> Appuyez chaque constat sur un intervalle précis. Un maximum trop bas pendant le jour peut venir du modèle de production solaire. Une remontée trop rapide la nuit conduit à examiner la puissance nette disponible pour les batteries quand la pile fonctionne.

### Q1.8

> [!INDICATION]
> Identifiez la référence du calcul relatif. Rapportez l’écart en valeur absolue à cette référence, puis comparez au seuil de l’énoncé.

#### Solution

L’écart de 28 kWh est rapporté aux 210 kWh mesurés.

$$\varepsilon=\frac{|E_{\text{simulée}}-E_{\text{mesurée}}|}{E_{\text{mesurée}}}$$

$$\boxed{\varepsilon\simeq13{,}3\,\%}$$

**Le modèle est validé selon le critère de cette question**, puisque l’écart est inférieur à 15 %.

### Q1.9

> [!INDICATION]
> Repérez les paramètres communs aux deux simulations. Quel effet cherche-t-on ainsi à isoler ?

> [!INDICATION]
> Identifiez le paramètre introduit pour représenter l’action des ailes. De quelles conditions de navigation dépend-il en pratique ?

#### Solution

Garder le même parcours, la même durée et les mêmes seuils de charge permet de comparer les deux versions pour un même service rendu. La réduction de consommation de près d’un tiers est une **hypothèse** sur le fonctionnement conjoint des ailes et des moteurs. L’économie réelle dépend du vent apparent, du cap, de l’état de la mer et de la part du trajet pendant laquelle les ailes peuvent contribuer. Une durée imposée permet d’évaluer l’économie à temps de trajet égal. Un gain de vitesse ou un bilan intégrant l’hydrogénération nécessiterait de modéliser ces conditions de fonctionnement.

### Q1.10

> [!INDICATION]
> Identifiez le bateau représenté par chaque courbe avec les vignettes de la figure 10. Cherchez les mises en marche de la pile avec le seuil de charge.

> [!INDICATION]
> Relevez la charge de chaque bateau au même instant, à la fin de la simulation, puis convertissez l’écart en énergie.

#### Solution

Sur la figure 10, le bateau sans ailes atteint deux fois le seuil de 30 % et effectue deux recharges par la pile. Avec les ailes, le creux de la première nuit reste au-dessus du seuil et la pile intervient une seule fois. À l’arrivée, la charge est d’environ **68 % avec les ailes**, contre **32 % sans les ailes**.

$$\Delta E_f=(s_{f,\mathrm{avec}}-s_{f,\mathrm{sans}})E_{\max}$$

$$\boxed{\Delta E_f\simeq40\ \mathrm{kWh}}$$

Dans cette simulation, **l’assistance vélique réduit le recours à la pile tout en laissant une réserve électrique plus élevée à l’arrivée**.

> [!PIEGE]
> L’écart de stock final quantifie l’énergie électrique supplémentaire disponible dans les batteries à l’arrivée. Pour calculer l’économie totale de consommation, il faut aussi prendre en compte les énergies fournies par la pile dans les deux simulations.

### Q1.11

> [!INDICATION]
> Retrouvez pour chaque année les parts du solaire et de l’hydrogène, puis identifiez les deux apports ajoutés dans la légende de 2019.

#### Solution

| Apport | 2018 | 2019 |
| --- | --- | --- |
| Solaire | 44 % | 35 % |
| Hydrogène | 56 % | 19 % |
| Hydrogénération | 0 % | 2 % |
| Oceanwings | 0 % | 44 % |

La propulsion vélique, évaluée par son effet sur la consommation des moteurs, constitue **le premier apport en 2019**. L’hydrogénération compte pour 2 % supplémentaires. La part de l’hydrogène diminue de **37 points de pourcentage**. Ces valeurs comparent des parts du mix énergétique de chaque année.

> [!METHODE]
> Exprimez l’écart entre deux parts en points de pourcentage. Comparer des énergies absolues entre les deux années demanderait de connaître l’apport total de chacune.

## Sous-partie 3 — Piloter les ailes

Le vérin règle le volet secondaire par une chaîne de transmission comportant plusieurs mouvements. Cette partie vérifie successivement la géométrie du débattement et l’effort nécessaire pour maintenir le volet dans une position extrême.

**Rappel de cours.** En mécanique de translation, la puissance s’écrit comme le produit de la composante de la force suivant le mouvement et de la vitesse. En mécanique de rotation, on utilise le moment autour de l’axe et la vitesse angulaire. Une liaison se caractérise par les mouvements relatifs qu’elle autorise. Le moment d’une force autour d’un axe dépend de sa direction et de la position de sa droite d’action par rapport à cet axe.

### Q1.12

> [!INDICATION]
> Pour chacun des trois repères, regardez comment bouge la pièce qui reçoit l’énergie. Associez à ce mouvement les deux grandeurs dont le produit donne une puissance.

#### Solution

| Repère de la figure 15 | Énergie | Grandeur d’effort | Grandeur de flux |
| --- | --- | --- | --- |
| A, moteur vers système vis-écrou | Mécanique de rotation | Couple $C$ (N·m) | Vitesse angulaire $\omega$ (rad·s⁻¹) |
| B, système vis-écrou vers structure cinématique | Mécanique de translation | Force axiale $F$ (N) | Vitesse linéaire $v$ (m·s⁻¹) |
| C, structure cinématique vers volet | Mécanique de rotation | Couple $C_{\mathrm{VS}}$ (N·m) | Vitesse angulaire $\omega_{\mathrm{VS}}$ (rad·s⁻¹) |

### Q1.13

> [!INDICATION]
> Sur la figure 17, identifiez les deux solides qui se rencontrent à chaque symbole, puis reportez les quatre paires sur le DR1.

> [!INDICATION]
> Pour caractériser chaque liaison, repérez le centre de l’articulation ou la direction de déplacement de la tige.

#### Solution

Le graphe du DR1 est une boucle fermée suivant les quatre arêtes ci-dessous. VS désigne le volet secondaire et son levier.

| Solides reliés | Liaison |
| --- | --- |
| Bôme et corps du vérin | Rotule de centre B |
| Corps et tige du vérin | Glissière d’axe longitudinal du vérin, dirigé suivant AB |
| Tige du vérin et VS | Rotule de centre A |
| VS et bôme | Pivot d’axe $(O,\vec z)$ |

Dans le modèle plan, les rotules en A et B autorisent une rotation autour de l’axe passant par leur centre et normal au plan.

> [!METHODE]
> Dans le graphe, chaque solide est un sommet et chaque liaison est une arête. L’arête entre le corps et la tige correspond au guidage représenté en C. Le retour du volet à la bôme ferme la boucle.

### Q1.14

> [!INDICATION]
> Pour chaque mouvement, immobilisez mentalement le solide écrit après la barre. Demandez-vous si la liaison fait tourner le solide mobile autour d’un centre ou le fait coulisser suivant une direction.

#### Solution

| Solide mobile / solide de référence | Mouvement |
| --- | --- |
| VS / bôme | Rotation autour de $(O,\vec z)$ |
| Tige / corps du vérin | Translation rectiligne suivant l’axe du vérin |
| Corps du vérin / bôme | Rotation autour de $(B,\vec z)$ dans le plan du mécanisme |

**Pour VS par rapport à la bôme**, A décrit un arc de cercle de centre O et de rayon OA. **Pour la tige par rapport au corps du vérin**, A décrit un segment de droite dirigé suivant l’axe du vérin.

> [!PIEGE]
> Au centre A de la rotule, le point de la tige et celui du volet restent confondus. En suivant A depuis la bôme, on applique le mouvement du volet. En suivant A depuis le corps du vérin, on applique le mouvement de la tige.

### Q1.15

> [!INDICATION]
> Le point A est solidaire de la tige et B repère la fixation du corps. Mesurez l’entraxe correspondant sur les deux dessins du DR2.

> [!INDICATION]
> L’échelle vaut 1/10. Faites passer la différence des mesures du dessin aux dimensions réelles.

#### Solution

Sur le DR2, repérer les centres A et B dans chaque position extrême. Tracer les segments [AB] et mesurer chacun entre les deux centres.

```text
Vérin rentré  B +--------------------+ A
Vérin sorti   B +-----------------------------+ A
```

On lit environ **55 mm** entre les centres en position rentrée et **79 mm** en position sortie sur le dessin. À l’échelle 1/10, la différence des longueurs réelles est dix fois la différence mesurée.

$$c_{\text{vérin}}=10\left(AB_{\text{sorti,dessin}}-AB_{\text{rentré,dessin}}\right)$$

$$\boxed{c_{\text{vérin}}\simeq240\ \mathrm{mm}}$$

> [!METHODE]
> Placez le zéro de la règle au centre d’articulation à chaque mesure. Sur le plan, les écarts se mesurent suivant l’axe du vérin, ici matérialisé par les segments tracés. Utilisez l’échelle d’impression prévue ou étalonnez l’image à partir des dimensions de la page.

### Q1.16

> [!INDICATION]
> Isolez le volet avec son levier. Repérez les forces du vent, de la tige et de la bôme, ainsi que leurs points d’application.

> [!INDICATION]
> Projetez le moment de chaque action autour de l’axe du pivot. Pour la force horizontale, identifiez la coordonnée perpendiculaire à sa droite d’action.

#### Solution

On isole le volet secondaire avec son levier dans la position extrême étudiée. Le théorème du moment dynamique projeté sur $\vec z$ donne une somme des moments nulle puisque le volet est maintenu immobile. Le pivot parfait en O a un moment nul selon cet axe. Pour une force appliquée en un point de coordonnées $(x,y,0)$, son moment algébrique en O est $xF_y-yF_x$.

Avec $F$ la composante suivant $+\vec x$ de l’action de la tige, les moments, calculés en N·mm, sont

$$M_{O,z}(\mathrm{tige})=215F$$

$$M_{O,z}(\mathrm{vent})=318(-2506)-124(912)$$

On en déduit la force.

$$215F+318(-2506)-124(912)=0$$

$$F=\frac{318\times2506+124\times912}{215}\ \mathrm N$$

$$\boxed{F\simeq4{,}23\ \mathrm{kN}}$$

La tige exerce en A une force horizontale suivant **$+\vec x$**.

Le moment du vent vaut environ $-910\ \mathrm{N\,m}$. Le bras de levier de la tige est de $0{,}215\ \mathrm m$ dans cette configuration. Le signe positif de la force recherchée donne un moment qui compense celui du vent.

> [!PIEGE]
> La force de la tige est parallèle à $\vec x$. Dans le terme $xF_y-yF_x$, c’est donc la coordonnée verticale de A qui intervient. Le calcul peut se faire en N·mm ou en N·m, à condition d’utiliser la même unité pour tous les moments.

### Q1.17

> [!INDICATION]
> Comparez séparément la longueur de déplacement et l’effort des questions précédentes avec les deux limites fournies dans les caractéristiques du vérin.

#### Solution

La course requise est d’environ 240 mm pour 600 mm disponibles. L’effort requis dans la configuration extrême est d’environ 4 230 N pour une capacité de 6 500 N en poussée ou en traction. **Le vérin satisfait les deux critères de dimensionnement étudiés.**

Les marges sont d’environ 360 mm sur la course et 2,27 kN sur l’effort.

## Sous-partie 4 — Gérer les stratégies de consommation et de production

La première partie de ce choix compare un délai de communication à la vitesse de décharge de la batterie. La dernière question traduit des seuils et un manque d’apport solaire en conditions de transition entre états.

**Rappel de cours.** Un débit en bits par seconde indique combien de bits transitent pendant une seconde. La durée d’une trame se calcule avec sa longueur en bits. Dans une fonction affine du temps, l’ordonnée à l’origine indique la valeur initiale et le coefficient directeur indique la variation par unité de temps.

### Q1.18

> [!INDICATION]
> Le cas défavorable est celui qui prend le plus de temps pour transmettre une trame. Choisissez le débit correspondant et prenez la longueur maximale donnée.

#### Solution

Le débit le plus défavorable de la plage imposée est le plus faible, soit 125 kbit·s⁻¹. Pour une trame de longueur maximale,

$$t_{\mathrm{trame}}=\frac{N_{\mathrm{bits}}}{D}$$

$$\boxed{t_{\mathrm{trame}}=1{,}024\ \mathrm{ms}}$$

> [!METHODE]
> Le préfixe kilo vaut 1 000 dans l’unité de débit. Divisez un nombre de bits par un nombre de bits par seconde pour obtenir des secondes, puis passez aux millisecondes.

### Q1.19

> [!INDICATION]
> Avec la diffusion, combien de requêtes l’EMS doit-il émettre ? Ajoutez ensuite les trames des réponses successives.

#### Solution

L’EMS diffuse une requête commune. Les 30 stations répondent successivement, soit 31 trames au total. En prenant la durée maximale calculée pour chacune,

$$\Delta t=(1+30)t_{\mathrm{trame}}$$

$$\boxed{\Delta t=31{,}744\ \mathrm{ms}}$$

L’estimation couvre le temps d’émission des trames. Une mesure complète de la latence inclurait les temps de traitement et d’attente.

### Q1.20

> [!INDICATION]
> Lisez deux points de la droite en pointillés et calculez son coefficient directeur dans l’unité de temps de l’axe.

> [!INDICATION]
> À partir du seuil déjà atteint à $t_{\mathrm{lim}}$, ajoutez la variation due au seul délai de transmission.

#### Solution

La droite en pointillés de la figure 21 passe par 80 % à l’origine et par 30 % à $t_{\mathrm{lim}}=7\ \mathrm{h}$. Si $t$ est en millisecondes et $s(t)$ désigne la valeur numérique du pourcentage de charge, alors

$$t_{\mathrm{lim}}=25\,200\,000\ \mathrm{ms}$$

$$\boxed{s(t)=80-\frac{50}{25\,200\,000}t}$$

Le délai de 31,744 ms ajoute une très faible décharge après l’instant auquel le taux atteint 30 %.

$$s(t_{\mathrm{lim}}+\Delta t)=30-\frac{50}{25\,200\,000}\times31{,}744$$

**Le taux de charge réel est d’environ 29,99994 %**, soit un écart d’environ $6{,}3\times10^{-5}$ point de pourcentage sous le seuil.

> [!METHODE]
> Pour calculer la variation après le franchissement, multipliez le coefficient directeur par le délai. Cela évite de faire la soustraction de deux grandes valeurs proches et donne directement l’écart au seuil. Ici, le coefficient directeur vaut environ $-1{,}98\times10^{-6}$ point de pourcentage par milliseconde.

> [!PIEGE]
> Convertissez les sept heures dans la même unité que $\Delta t$. Repérez aussi la convention du taux de charge. Avec $s(0)=80$, le coefficient s’exprime en points de pourcentage par unité de temps.

### Q1.21

> [!INDICATION]
> Exprimez l’écart sous le seuil en points de pourcentage. Comparez la durée de communication au temps sur lequel varie notablement le taux de charge.

#### Solution

Au retour de l’information, le taux de charge reste pratiquement égal à 30 %. **La latence calculée occasionne une décharge négligeable pour la batterie.** Même au débit minimal de l’étude, le temps de communication est très court devant les sept heures de décharge modélisée. **Le bus CAN est suffisamment rapide pour cette décision de l’EMS.**

### Q1.22

> [!INDICATION]
> Suivez le sens des flèches entre les régimes. Pour chacune, cherchez l’événement qui justifie de quitter l’état de départ et d’entrer dans l’état d’arrivée.

#### Solution

| Transition de la figure 22 | Condition |
| --- | --- |
| 1, du régime 1 au régime 2 | L’apport solaire devient inférieur au besoin de la propulsion. |
| 2, du régime 2 au régime 3 | La charge de la batterie passe sous 30 %. |
| 3, du régime 3 au régime 1 | La charge de la batterie dépasse 80 %. |

> [!METHODE]
> Le seuil bas déclenche la recharge après une période où la batterie fournit de l’énergie. Le seuil haut commande l’arrêt de la pile à combustible. Un excédent solaire peut encore recharger la batterie en régime 1. L’écart entre les deux seuils évite des basculements répétés au voisinage d’une seule valeur.

## Partie 2 — Sciences physiques

Dans les trois exercices, écrivez d’abord la relation littérale, puis choisissez des unités cohérentes pour l’application numérique. Pour les questions de lecture graphique, identifiez la grandeur en abscisse et celle en ordonnée avant de relever une valeur.

## Exercice A — Étude de la deuxième loi de Kepler

La première moitié de l’exercice compare des aires sur des trajectoires elliptiques. La suite exploite un modèle circulaire et la force de gravitation.

**Rappel de cours.** Dans le repère de Frenet d’une trajectoire circulaire, la tangente $\vec t$ est orientée dans le sens du mouvement et la normale $\vec n$ pointe vers le centre. L’accélération vaut

$$\vec a=\frac{dv}{dt}\vec t+\frac{v^2}{R}\vec n$$

Même quand la valeur de la vitesse est constante, la direction du vecteur vitesse évolue. La composante normale traduit ce changement de direction.

### Q1

> [!INDICATION]
> Comparez les durées et les surfaces balayées au voisinage du périhélie et de l’aphélie. Quel arc faut-il parcourir pour balayer la même aire avec un rayon plus court ?

#### Solution

**Le schéma a est correct.** Les aires balayées près du périhélie P et de l’aphélie A pendant la même durée $\Delta t$ doivent être égales. Comme le rayon Soleil-planète est plus court au périhélie, l’arc parcouru y est plus long. La vitesse y est donc plus grande, ce que représente la flèche de vitesse plus longue en P sur le schéma a.

Pour départager les dessins, vérifiez les zones grisées puis les vecteurs vitesse. Sur b, les deux surfaces représentées diffèrent nettement. Sur c, les flèches donnent une vitesse supérieure à l’aphélie.

### Q2

> [!INDICATION]
> Sur le petit triangle tracé, identifiez les deux côtés perpendiculaires. Exprimez la longueur parcourue durant le court intervalle.

#### Solution

Au périhélie et à l’aphélie, la vitesse est perpendiculaire au segment Soleil-planète. Pour une durée suffisamment courte, l’aire balayée est celle du triangle rectangle de base $R$ et de hauteur $v\Delta t$ à l’approximation de l’énoncé.

$$\boxed{\mathcal A\simeq\frac{Rv\Delta t}{2}}$$

### Q3

> [!INDICATION]
> Associez un rayon et une vitesse à chaque position de la Terre. Utilisez la même durée pour les deux applications numériques.

#### Solution

On associe le rayon minimal du périhélie à la vitesse maximale et le rayon maximal de l’aphélie à la vitesse minimale. Pour $\Delta t=1\ \mathrm{s}$, les valeurs sont

$$\mathcal A_{\mathrm{T,P}}\simeq\frac{147\times10^6\times30{,}3}{2}\ \mathrm{km^2}$$

$$\mathcal A_{\mathrm{T,A}}\simeq\frac{152\times10^6\times29{,}3}{2}\ \mathrm{km^2}$$

**Les deux aires valent environ $2{,}23\times10^9\ \mathrm{km^2}$ à la précision des données.** Le tableau est compatible avec la deuxième loi de Kepler.

> [!PIEGE]
> Des distances en kilomètres et des vitesses en kilomètres par seconde donnent ici une aire en kilomètres carrés.

### Q4

> [!INDICATION]
> Refaites le calcul d’aire pour une des positions extrêmes de Mars. Comparez ce résultat à celui obtenu pour la Terre pendant la même durée.

#### Solution

Pour Mars, en utilisant les données du périhélie et la même durée d’une seconde,

$$\mathcal A_{\mathrm{M,P}}\simeq\frac{207\times10^6\times26{,}5}{2}\ \mathrm{km^2}$$

On obtient environ $2{,}74\times10^9\ \mathrm{km^2}$ au périhélie comme à l’aphélie, avec $249\times10^6\ \mathrm{km}$ et $22{,}0\ \mathrm{km\,s^{-1}}$ pour ce dernier calcul. **Mars balaie en une seconde une aire supérieure à celle de la Terre.** La loi des aires s’applique à chaque orbite.

Le modèle circulaire fondé sur les rayons et les vitesses moyens donne aussi une aire d’environ $2{,}75\times10^9\ \mathrm{km^2}$ pour Mars en une seconde.

### Q5

> [!INDICATION]
> Isolez la planète et identifiez la force exercée par le Soleil. Explicitez la direction de cette force.

> [!INDICATION]
> Dans le repère de Frenet, choisissez la composante de l’accélération qui permet d’obtenir la valeur de la vitesse.

#### Solution

Dans le référentiel héliocentrique supposé galiléen, la force gravitationnelle exercée par le Soleil est centripète. L’accélération tangentielle est nulle et la composante normale de l’accélération vaut $v^2/R$. Pour une planète de masse $m$, la deuxième loi de Newton projetée vers le centre donne

$$m\frac{v^2}{R}=\frac{GM_Sm}{R^2}$$

$$\boxed{v=\sqrt{\frac{GM_S}{R}}}$$

> [!METHODE]
> La masse de la planète se simplifie car elle intervient dans la force gravitationnelle et dans le produit de la masse par l’accélération.

### Q6

> [!INDICATION]
> Reliez l’angle balayé à la longueur d’arc parcourue. Utilisez la formule du secteur circulaire, puis remplacez la vitesse.

#### Solution

Sur un cercle, l’aire balayée est celle d’un secteur angulaire, avec un angle $\Delta\theta$ exprimé en radians.

$$\mathcal A=\frac12 R^2\Delta\theta$$

$$\Delta\theta=\frac{v\Delta t}{R}$$

En remplaçant $v$ par l’expression trouvée en Q5,

$$\boxed{\mathcal A=\frac{\Delta t}{2}\sqrt{GM_SR}}$$

L’aire du secteur est la fraction de l’aire totale du disque correspondant à la fraction de tour effectuée. Dans le modèle circulaire, cette construction donne exactement l’aire balayée. Elle conduit à la même expression $Rv\Delta t/2$ que celle obtenue à partir du petit triangle en Q2.

### Q7

> [!INDICATION]
> Repérez quelle grandeur est portée en abscisse. Réécrivez le résultat de Q6 en choisissant cette grandeur comme variable.

#### Solution

À durée fixée, l’aire est proportionnelle à $\sqrt R$, avec pour coefficient positif $\Delta t\sqrt{GM_S}/2$. **C’est le graphique a**, une droite croissante passant par l’origine.

## Exercice B — Autonomie et confort d’une voiture électrique

La première question évalue la part du stock électrique utilisée pour chauffer. Le reste de l’exercice affine la description thermique de l’habitacle, puis étudie son refroidissement.

**Rappel de cours.** Pour un corps de masse $m$ et de capacité thermique massique $c$, une variation uniforme de température $\Delta T$ est associée à une variation d’énergie interne $mc\Delta T$ dans le modèle utilisé ici. Une variation de température a la même valeur numérique en kelvins et en degrés Celsius.

### Q1

> [!INDICATION]
> Calculez d’abord l’énergie de propulsion par kilomètre à l’aide du trajet sans chauffage. Combien la propulsion consomme-t-elle pendant le trajet effectué avec chauffage ?

#### Solution

À la vitesse fixée, les 40 kWh permettent de parcourir 242 km sans chauffage. L’énergie de propulsion est proportionnelle à la distance. Pour les 200 km parcourus avec chauffage, on retranche au stock initial la part consacrée à la propulsion.

$$E_{\mathrm{chauffage}}=E_{\max}\left(1-\frac{d_{\mathrm{avec}}}{d_{\mathrm{sans}}}\right)$$

$$\boxed{E_{\mathrm{chauffage}}\simeq6{,}9\ \mathrm{kWh}}$$

L’énergie de propulsion par kilomètre est d’environ $0{,}165\ \mathrm{kWh\,km^{-1}}$. Elle représente environ 33,1 kWh sur 200 km, ce qui laisse le reste des 40 kWh au chauffage.

### Q2

> [!INDICATION]
> À partir du volume et de la masse volumique, déterminez la masse d’air. Choisissez une unité de capacité thermique massique compatible avec celle de l’énergie.

> [!INDICATION]
> Après le calcul, comparez l’ordre de grandeur à la hausse de température que peut donner un chauffage d’habitacle.

#### Solution

Avec les hypothèses du modèle, toute l’énergie de chauffage augmente l’énergie interne de la masse d’air $\rho V$.

$$E_{\mathrm{chauffage}}=\rho Vc\,\Delta T$$

Avec $c=1{,}0\times10^3\ \mathrm{J\,kg^{-1}\,K^{-1}}$ et $1\ \mathrm{kWh}=3{,}6\times10^6\ \mathrm J$, on trouve

$$\Delta T=\frac{E_{\mathrm{chauffage}}}{\rho Vc}$$

$$\Delta T\simeq\frac{6{,}94\times3{,}6\times10^6}{1{,}3\times2{,}6\times1{,}0\times10^3}\ \mathrm K$$

$$\boxed{\Delta T\simeq7{,}4\times10^3\ \mathrm K}$$

Une telle augmentation est incompatible avec un habitacle chauffé. En réalité, de l’énergie s’échappe par les parois et le renouvellement d’air, et les matériaux de l’habitacle emmagasinent aussi une partie de la chaleur.

> [!METHODE]
> Le système choisi contient environ 3,38 kg d’air. Il suffit donc, dans le modèle, d’environ 3,38 kJ pour l’échauffer d’un kelvin. La dépense de chauffage calculée à la question précédente représente près de 25 MJ, ce qui explique le résultat de plusieurs milliers de kelvins lorsque toutes les pertes sont écartées.

### Q3

> [!INDICATION]
> Comparez les températures de l’air de part et d’autre de la paroi et appliquez le sens du transfert thermique spontané.

#### Solution

Le transfert thermique spontané est dirigé **de l’air de l’habitacle à 20 °C vers l’air extérieur à 5 °C**. La flèche traverse donc la paroi du milieu chaud vers le milieu froid.

### Q4

> [!INDICATION]
> Sur chaque schéma, comparez la largeur des flèches à l’arrêt et en mouvement. Quel effet le renouvellement d’air contre la carrosserie a-t-il sur le flux ?

#### Solution

**Le schéma B convient.** Quand la voiture roule, l’écoulement d’air extérieur favorise les échanges thermiques à la surface de la carrosserie par convection forcée. À températures intérieure et extérieure fixées, le flux sortant est plus grand qu’à l’arrêt.

> [!METHODE]
> À l’extérieur, l’air qui s’est réchauffé au contact de la tôle est remplacé plus rapidement lorsque la voiture avance. Le flux représenté traverse la paroi et l’écoulement d’air qui favorise l’échange se fait le long de sa surface.

### Q5

> [!INDICATION]
> Comparez les dimensions des deux membres de l’équation différentielle. Reliez ensuite la constante au temps nécessaire pour perdre une fraction donnée de l’écart initial.

#### Solution

Dans l’équation différentielle donnée, $dT_{\mathrm{hab}}/dt$ a pour dimension une température divisée par un temps, et $T_{\mathrm{ext}}-T_{\mathrm{hab}}$ a la dimension d’une température. **$\tau$ a donc la dimension d’un temps.** C’est le temps caractéristique du refroidissement. Après une durée $\tau$, l’écart à la température extérieure est divisé par $e$.

**$\tau$ diminue lorsque la vitesse du véhicule augmente**, car les échanges thermiques avec l’extérieur sont plus rapides.

Pour un même écart de température, la pente de $T_{\mathrm{hab}}(t)$, en valeur absolue, est inversement proportionnelle à $\tau$. Une convection extérieure accrue rend la descente initiale plus rapide et réduit le temps nécessaire pour atteindre une température donnée.

### Q6

> [!INDICATION]
> Évaluez l’expression proposée à l’instant de la coupure, puis quand la durée écoulée devient très grande.

#### Solution

À longue durée, le terme exponentiel tend vers zéro et l’air de l’habitacle se met à la température extérieure. À l’instant de la coupure du chauffage, l’exponentielle vaut 1.

$$\boxed{B=T_{\mathrm{ext}}}$$

$$T_i=A+B$$

$$\boxed{A=T_i-T_{\mathrm{ext}}}$$

On peut aussi établir $B$ par l’équation différentielle. À l’équilibre, la dérivée s’annule, ce qui impose la température extérieure. Dans la solution, c’est $B$ qui représente cette valeur d’équilibre.

### Q7

> [!INDICATION]
> Lisez la température au temps zéro et la valeur vers laquelle la courbe se stabilise.

> [!INDICATION]
> Repérez l’instant où l’écart restant à cette valeur vaut une fraction $1/e$ de l’écart initial.

#### Solution

La température part de **20 °C** et tend vers **5 °C**. La pente, négative, se rapproche de zéro à mesure que l’écart avec l’extérieur diminue. À $t=\tau$, la température vaut

$$T_{\mathrm{hab}}(\tau)=T_{\mathrm{ext}}+\frac{T_i-T_{\mathrm{ext}}}{e}$$

$$T_{\mathrm{hab}}(\tau)\simeq10{,}5\,^{\circ}\mathrm C$$

Cette température est atteinte au bout d’environ **14 min** sur la courbe. À ce stade, il reste environ 37 % de l’écart de température initial.

> [!METHODE]
> On peut aussi prolonger la tangente à l’origine jusqu’à la droite horizontale d’équilibre. Son abscisse d’intersection donne le temps caractéristique, car la pente initiale vaut $-(T_i-T_{\mathrm{ext}})/\tau$.

## Exercice C — Enregistrement sonore en stéréophonie

Le premier calcul envisage l’addition d’intensités, puis l’exercice introduit des ondes de même fréquence émises en phase. La géométrie de la position d’écoute commande alors l’atténuation de certaines fréquences.

**Rappel de cours.** Pour une onde sinusoïdale de longueur d’onde $\lambda$, une différence de marche de $\lambda$ correspond à un tour complet de phase. Pour deux sources en phase, la différence de phase à la réception est donc, en valeur absolue,

$$|\Delta\varphi|=\frac{2\pi\delta}{\lambda}$$

Les minima et maxima se repèrent par la phase relative des ondes reçues. Le niveau sonore est lié à l’intensité par un logarithme décimal.

### Q1

> [!INDICATION]
> Exploitez la symétrie pour comparer les intensités dues à chaque enceinte. Appliquez ensuite le logarithme à l’intensité totale.

#### Solution

Sur la médiatrice, les deux enceintes identiques apportent chacune la même intensité sonore $I_1$. En l’absence d’interférences, les intensités s’ajoutent.

$$I_{1+2}=2I_1$$

En appliquant la définition du niveau sonore $L=10\log_{10}(I/I_0)$,

$$\boxed{L_{1+2}=L_1+10\log_{10}2}$$

**Le niveau augmente d’environ 3 dB.**

Dans la définition du niveau, doubler l’intensité revient à multiplier l’argument du logarithme par deux. La propriété du logarithme d’un produit fait apparaître un terme ajouté au niveau sonore.

### Q2

> [!INDICATION]
> Comparez les deux distances parcourues. À fréquence fixée, déterminez l’effet de cette différence de marche sur la phase à la réception.

#### Solution

Sur la médiatrice, les chemins depuis les deux enceintes ont même longueur. Les ondes, émises en phase et à la même fréquence, arrivent donc en phase. **Les interférences sont constructives.**

### Q3

> [!INDICATION]
> Pour un minimum à la réception, dans quelle position relative se trouvent les crêtes et les creux des deux ondes ? Traduisez cette situation en différence de marche.

#### Solution

Deux ondes de même fréquence émises en phase interfèrent destructivement lorsqu’elles arrivent en opposition de phase. En notant $\delta=|D_1-D_2|$ la différence de marche,

$$\boxed{\delta=\left(k+\frac12\right)\lambda}$$

Avec $\delta$ pris positif ou nul, on choisit $k$ entier positif ou nul. L’atténuation est totale si les amplitudes reçues sont égales.

Des distances différentes peuvent produire des amplitudes reçues différentes. Dans ce cas, une intensité résiduelle subsiste au minimum.

### Q4

> [!INDICATION]
> Repérez les deux trajets sonores sur la figure 2 et relevez leurs longueurs dans le texte qui la précède. Pour une différence de marche fixée, examinez comment varie la longueur d’onde avec l’entier de la condition destructive.

#### Solution

La différence de marche vaut $|3{,}34-3{,}00|\ \mathrm{m}$, soit $0{,}34\ \mathrm{m}$. Pour cette différence de marche fixée, la longueur d’onde $\lambda=2\delta/(2k+1)$ est maximale pour le plus petit entier admissible, $k=0$.

$$\lambda_1=2|D_1-D_2|$$

$$\boxed{\lambda_1=0{,}68\ \mathrm m}$$

> [!PIEGE]
> Les longueurs $D_1$ et $D_2$ vont des sources à l’auditeur. C’est leur différence qui joue le rôle de $\delta$. La longueur $d$ repère l’écartement des enceintes.

### Q5

> [!INDICATION]
> Remplacez la longueur d’onde par son expression en fonction de la fréquence. Parcourez les quatre premières valeurs admissibles de l’entier.

#### Solution

Avec $c=v_{\mathrm{son}}=340\ \mathrm{m\,s^{-1}}$, on utilise la relation $f=c/\lambda$ dans la condition d’interférence destructive.

$$f_k=\frac{(2k+1)c}{2\delta}$$

Ici, $c/(2\delta)$ vaut 500 Hz. Les quatre premières fréquences atténuées sont donc **500 Hz, 1 500 Hz, 2 500 Hz et 3 500 Hz**.

### Q6

> [!INDICATION]
> Repérez l’évolution des deux trajets vers la médiatrice. Dans la formule de la fréquence des minima, gardez la même valeur de $k$ et faites varier la différence de marche.

#### Solution

En allant vers O, intersection de l’axe de déplacement et de la médiatrice, les deux distances aux enceintes se rapprochent. La différence de marche décroît. Pour une valeur fixée de $k$, la fréquence d’atténuation varie comme $1/\delta$. **Les fréquences perturbées augmentent et sortent progressivement du domaine audible.** En O, les deux chemins sont égaux et les composantes émises en phase interfèrent constructivement.

### Q7

> [!INDICATION]
> Reliez les minima d’interférence aux composantes fréquentielles d’un son enregistré. Reprenez l’effet de la position d’écoute trouvé à la question précédente.

#### Solution

Hors de la médiatrice, les composantes communes aux deux enceintes émises en phase arrivent avec un déphasage qui dépend de la fréquence. Certaines fréquences sont atténuées, d’autres renforcées. **Le spectre perçu et le timbre sont modifiés**, et l’effet change avec la position d’écoute. La restitution de la scène sonore peut donc varier quand l’auditeur se déplace.

## Bilan

Pour le bilan énergétique, fixez les bornes de temps, listez les apports et les consommations, puis inscrivez le stock de départ et le stock restant. Les questions Q1.2 à Q1.5 montrent comment combiner un taux de charge lu en pourcentage et une énergie calculée en kWh. Reprenez ensuite Q1.7 et Q1.8 pour distinguer une comparaison de profils d’un critère portant sur l’énergie totale.

Pour le choix mécanique, Q1.13 à Q1.16 font passer du schéma au graphe, puis des liaisons à la trajectoire, à une distance mesurée et à un moment algébrique. Les prérequis sont la lecture d’un schéma cinématique, l’échelle d’un plan et la projection du moment autour d’un axe. Pour le choix informatique, Q1.19 et Q1.20 illustrent la comparaison de deux échelles de temps. Une variation prévue par une pente peut être très faible sur la durée d’une communication.

En physique, les démarches se réutilisent de la façon suivante.

- **A, questions 3 à 6.** Associez des données relatives à une même position, puis projetez la deuxième loi de Newton sur la direction normale dans le modèle circulaire.
- **B, questions 2 et 7.** Vérifiez un ordre de grandeur thermique, puis lisez un temps caractéristique à partir de l’écart à la température d’équilibre.
- **C, questions 3 à 6.** Passez de la géométrie à la différence de marche, puis de la longueur d’onde à la fréquence. Suivez un même ordre d’interférence pour comparer deux positions d’écoute.
