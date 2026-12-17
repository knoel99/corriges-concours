# BTS CIM — Épreuve E4 — Gant bionique, session 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bf5eb1c0a93396ae41893724afb776a0cf386880#diff-f9f1de0fa3fa364f6430fc60f598de1bca4e590aa531fe364204736f3a40fd3b) |

## Présentation du sujet

L'épreuve E4 de **conception préliminaire d'un système microtechnique** dure **4 h** et son coefficient est **2**. Un gant d'assistance à la préhension doit devenir autonome. Pour fermer un doigt, un moteur porté dans le dos tire un tendon synthétique. Le système doit ensuite maintenir l'effort souhaité, puis relâcher le tendon. La commande doit connaître à la fois le déplacement et la force de serrage.

Le sujet comporte **36 questions**. Les repères DT désignent les fiches du dossier technique joint à la version complète de l'épreuve 2025. Les DR sont les documents réponses. Pendant les **20 min de lecture** conseillées, repérer les exigences FP1 et FC5, le schéma d'une unité sur le DT6 et les cinq DR à rendre.

- **Tendon, Q1 à Q6, 30 min.** Distinguer la variation de trajet et la déformation du fil.
- **Unité de traction, Q7 à Q21, 100 min.** Remonter du crochet au moteur, puis compléter la coupe d'ensemble.
- **Alimentation, Q22 à Q24, 20 min.** Calculer la charge consommée par intervalles et comparer les batteries.
- **Position, Q25 à Q30, 30 min.** Compter les impulsions et interpréter le déphasage des voies.
- **Interface, Q31 à Q36, 40 min.** Traduire des seuils, conditionner un signal et câbler deux entrées.

La Q21 demande de coordonner plusieurs liaisons sur une seule coupe. Lui réserver du temps dans la deuxième partie. En cas de blocage sur la mécanique, les Q22 à Q24 et la Q36 peuvent se traiter directement. Les valeurs imposées en début de sous-partie permettent aussi de reprendre les calculs indépendamment des résultats précédents.

## Problématique 1 — Associer un matériau aux tendons synthétiques et déterminer les grandeurs d'actionnement (force et course) des tendons au niveau des unités de traction

**Rappel de cours.** En traction simple, la force normale $F$ se répartit sur la section droite $S$. La contrainte $\sigma$ mesure la force par unité de surface. La déformation $\varepsilon$ mesure l'allongement par unité de longueur initiale. Dans le domaine élastique linéaire, ces deux grandeurs sont proportionnelles.

$$\sigma=E\varepsilon$$

### Q1

> [!INDICATION]
> Relever sur le DT4 à quel ensemble s'applique l'effort de FP1. Compter sur le DT6 les unités qui se partagent cet effort.

#### Solution

La fonction FP1 (DT4) impose 75 N par main, à 5 % près. On répartit cet effort uniformément sur les cinq doigts.

$$F_{\mathrm{doigt}}=\frac{F_{\mathrm{main}}}{5}$$

$$\boxed{F_{\mathrm{doigt}}=15\ \mathrm{N}}$$

La plage correspondante s'étend de **14,25 à 15,75 N** par doigt.

### Q2

> [!INDICATION]
> Dans le formulaire de traction du DT8, repérer la grandeur qui dépend du matériau lorsque la force, le diamètre et la longueur sont fixés.

> [!INDICATION]
> Examiner où cette grandeur intervient dans la fraction qui donne l'allongement. En déduire dans quel sens classer les valeurs du tableau.

#### Solution

En traction élastique, l'allongement sous une force $F$ vaut

$$\Delta l=\frac{F l}{E S}$$

À longueur et section identiques, le module de Young le plus élevé minimise cet allongement. D'après le DT8, on retient le **polyéthylène haut module (HMPE)**, de module **116 GPa**.

> [!PIEGE]
> La résistance à la traction indique la contrainte maximale supportée lors d'un essai. Le module de Young décrit la raideur du matériau aux petites déformations. Ces deux colonnes ont les mêmes dimensions physiques.

### Q3

> [!INDICATION]
> Choisir des unités compatibles avec le diamètre en millimètres. Le module de Young doit alors s'exprimer en newtons par millimètre carré.

> [!INDICATION]
> Identifier la longueur de fil réellement mise en tension entre la main et l'unité motrice. Le DR1 servira ensuite à mesurer le changement de trajet dans le doigt.

#### Solution

La section circulaire du tendon de diamètre 0,5 mm vaut

$$S=\frac{\pi d^2}{4}$$

$$S\simeq 0{,}1963\ \mathrm{mm^2}$$

Avec une longueur de 1 400 mm et un module de 116 000 N/mm², on obtient

$$\Delta l=\frac{15\times 1\,400}{116\,000\times \pi(0{,}5)^2/4}\ \mathrm{mm}$$

$$\boxed{\Delta l\simeq 0{,}92\ \mathrm{mm}}$$

La déformation relative permet de contrôler cet ordre de grandeur.

$$\varepsilon=\frac{\Delta l}{l}$$

$$\varepsilon\simeq 6{,}6\times 10^{-4}$$

Un allongement de moins d'un millimètre sur 1,4 m correspond donc à environ 0,066 % de la longueur initiale.

> [!METHODE]
> Avec une section en mm², utiliser l'équivalence entre 1 MPa et 1 N/mm². Le produit du module par la section est alors une force. Après division par ce produit, le résultat conserve l'unité de la longueur initiale.

### Q4

> [!INDICATION]
> Repérer sur chaque dessin les deux extrémités du tendon artificiel. Pour le doigt plié, suivre les virages du tracé.

> [!INDICATION]
> Poser un fil sur le dessin à taille réelle ou faire des reports successifs au compas. Une fois les deux longueurs obtenues, déterminer celle que le crochet doit retirer du gant.

#### Solution

Sur le DR1 à l'échelle 1/1, on suit l'axe du trait vert du tendon artificiel entre ses deux extrémités. En additionnant les longueurs des tronçons, on estime les trajets à **140 mm doigt déplié** et **56 mm doigt plié**. Le trajet raccourcit à la fermeture. La longueur à reprendre au gant vaut donc

$$x_{\mathrm{gant}}=L_{\text{déplié}}-L_{\text{plié}}$$

$$\boxed{x_{\mathrm{gant}}\simeq 84\ \mathrm{mm}}$$

Sur le doigt plié, en partant de la droite de la figure, le brin supérieur mesure environ 18 mm. Le retour vers le bas mesure environ 18 mm, la petite traverse 7 mm et le dernier brin remontant 13 mm. Leur somme explique la lecture de 56 mm. La largeur du trait et les arrondis limitent la précision.

> [!PIEGE]
> Mesurer directement entre les extrémités du tracé plié couperait les angles. Dans un PDF affiché avec ajustement à l'écran, étalonner la mesure sur la largeur de la feuille A4 ou imprimer à taille réelle.

### Q5

> [!INDICATION]
> Imaginer d'abord le doigt fermé avec un tendon juste tendu. Quand l'effort augmente, dans quel sens le crochet doit-il encore se déplacer pour conserver cette position ?

#### Solution

L'unité doit également reprendre l'allongement du tendon en charge. Le coefficient de majoration porte sur la course totale.

$$c_{\min}=1{,}5\left(x_{\mathrm{gant}}+\Delta l\right)$$

$$c_{\min}\simeq 1{,}5(84+0{,}92)\ \mathrm{mm}$$

$$\boxed{c_{\min}\simeq 127{,}4\ \mathrm{mm}}$$

Pour cette lecture du dessin, on prévoit **128 mm** en arrondissant au millimètre supérieur. La course de 150 mm retenue ensuite convient.

Les éléments de correction donnent des estimations de 135 mm et 45 mm en Q4, soit 90 mm de déplacement. Avec cette lecture et un allongement arrondi à 1 mm, la course minimale est de 136,5 mm.

### Q6

> [!INDICATION]
> Faire le bilan des forces sur le tendon dans une gaine sans frottement. Calculer ensuite la contrainte à partir de la section de Q3.

> [!INDICATION]
> Examiner l'intitulé exact de la colonne de résistance du DT8. Quelle propriété faudrait-il connaître pour garantir le retour du fil à sa longueur initiale ?

#### Solution

En l'absence de frottement dans la gaine, la force d'actionnement nominale est **15 N**. La contrainte normale est uniforme dans le modèle de traction simple.

$$\sigma=\frac{F}{S}$$

$$\boxed{\sigma_{\mathrm{nom}}\simeq 76{,}4\ \mathrm{MPa}}$$

À la borne haute de FP1, elle atteint environ **80,2 MPa**. La résistance à la traction du HMPE indiquée au DT8 est de 3 600 MPa, soit environ 47 fois la contrainte nominale. **La tenue à la rupture est vérifiée en traction simple.** Pour vérifier l'absence de déformation permanente sur toute la plage, il faudrait aussi établir

$$R_e\geq \frac{15{,}75\ \mathrm{N}}{S}$$

**Le DT8 ne donne pas la limite élastique $R_e$.** Cette seconde vérification reste donc conditionnelle.

> [!METHODE]
> Pour rédiger une vérification de résistance, nommer la sollicitation, calculer la contrainte et préciser la propriété à laquelle on la compare. Le rapport entre résistance à la rupture et contrainte de service ne mesure pas la marge avant déformation permanente.

## Problématique 2 — Dimensionner les composants de la chaîne cinématique des unités de traction garantissant les grandeurs d'actionnement (force et course) des tendons

Le DT6 permet de suivre l'énergie du moteur à la main. Pour le dimensionnement, on parcourt cette chaîne en sens inverse. On connaît l'effort et la course en sortie, puis on détermine le couple et la vitesse à fournir sur chaque arbre.

## 2.1 — Validation et dimensionnement de la transformation de mouvement par un système vis-écrou à billes

Le TD2 fixe désormais la force à **15 N** et la course à **150 mm**. Dans le montage étudié, la vis tourne et l'écrou solidaire du crochet se déplace en translation.

### Q7

> [!INDICATION]
> Comparer les colonnes à cocher sur le DR1 et les intitulés de la colonne « Avantages » du DT8. Rechercher aussi les inconvénients qui s'opposent à chaque critère.

> [!INDICATION]
> Pour la fiabilité, repérer les mentions d'usure. Pour la réactivité, regarder si la transmission peut se déformer avant que le crochet commence à se déplacer.

#### Solution

Sur le DR1, une croix signale un avantage retenu d'après le DT8. Un tiret laisse la case vide lorsque le critère est défavorable ou que l'avantage n'est pas établi.

```text
Solution               Simplicité  Rendement  Fiabilité  Rigidité  Compacité
─────────────────────  ──────────  ─────────  ─────────  ────────  ─────────
Tambour d'enroulement           ×          —          —         —          —
Pignon-crémaillère              ×          —          —         —          —
Levier                          ×          —          —         —          —
Vis-écrou classique             ×          —          —         ×          ×
Vis-écrou à billes              ×          ×         ×*         ×          ×
Moteur linéaire                 ×          —          ×         ×          —
Pignon-courroie                 —          ×          —         —          —
```

La croix étoilée traduit une appréciation qualitative. Le roulement des billes limite l'usure par glissement qui pénalise la vis classique. Le DT8 attribue au moteur linéaire l'absence d'usure, mais relève son encombrement. **La vis à billes réunit très bon rendement, rigidité et compacité**, au prix d'un surcoût.

La longue course pénalise le levier. La flexibilité de la courroie d'entraînement pénalise sa rigidité lorsqu'elle tire directement le crochet. En Q12, une courroie courte intervient à un autre endroit de la chaîne, entre deux arbres tournants.

### Q8

> [!INDICATION]
> Sélectionner la bonne ligne du tableau du DT9 avec le diamètre imposé. Déplier ensuite la surface du cylindre sur un tour.

> [!INDICATION]
> Dans le triangle rectangle obtenu, repérer la hauteur franchie et la distance parcourue sur la circonférence. L'angle demandé est mesuré par rapport à l'horizontale du dessin.

#### Solution

Pour le diamètre nominal de 5 mm, la ligne $5\times 2$ du DT9 donne **un pas de 2 mm par tour**. En développant une spire sur le cylindre de diamètre $D$, on obtient

$$\tan\alpha=\frac{p}{\pi D}$$

$$\alpha=\arctan\left(\frac{2}{5\pi}\right)$$

$$\boxed{\alpha\simeq 7{,}26^\circ}$$

> [!PIEGE]
> Le tableau donne plusieurs diamètres. Le formulaire du DT10 retient ici le diamètre nominal de la vis. Le diamètre extérieur de l'écrou sert au montage dans le crochet.

### Q9

> [!INDICATION]
> Utiliser la famille de courbes qui correspond à la technologie retenue. Suivre la courbe du facteur de frottement fourni au TD2, à partir de l'angle calculé en Q8.

#### Solution

Sur l'abaque du DT10, la verticale d'abscisse $7{,}3^\circ$ coupe la courbe intermédiaire des vis à billes, repérée par $\mu=0{,}005$. La projection sur l'axe des rendements donne

$$\boxed{\eta_{\mathrm{vis}}\simeq 0{,}96}$$

Pour contrôler cette lecture, on peut passer du coefficient de frottement à l'angle de frottement $\varphi$ avec la légende de l'abaque.

$$\varphi=\arctan\mu$$

$$\varphi\simeq 0{,}286^\circ$$

Le rendement théorique dans le sens rotation vers translation vaut alors

$$\eta_{\mathrm{th}}=\frac{\tan\alpha}{\tan(\alpha+\varphi)}$$

$$\eta_{\mathrm{th}}\simeq 0{,}962$$

La valeur trouvée confirme la lecture graphique. Les flèches colorées déjà tracées sur l'abaque concernent l'exemple imprimé en dessous.

### Q10

> [!INDICATION]
> Identifier la grandeur fournie par le moteur et la grandeur utile pour le tendon. Cela permet de choisir le bon sens de transmission sur le DT10.

> [!INDICATION]
> Faire le bilan des travaux pendant un seul tour de vis. Contrôler si la perte de rendement augmente ou diminue le couple à fournir.

#### Solution

La vis entraîne l'écrou en translation. Pour un tour, le travail utile est $Fp$ et le travail reçu est $2\pi C_{\mathrm{vis}}$. Le cas 1 du DT10 donne, pour un pas en mètres,

$$C_{\mathrm{vis}}=\frac{Fp}{2\pi\eta_{\mathrm{vis}}}$$

$$C_{\mathrm{vis}}=\frac{15\times 0{,}002}{2\pi\times 0{,}96}\ \mathrm{N\,m}$$

$$\boxed{C_{\mathrm{vis}}\simeq 4{,}97\ \mathrm{mN\,m}}$$

Sans pertes, le couple nécessaire serait d'environ 4,77 mN·m. L'écart avec 4,97 mN·m s'explique par le rendement inférieur à l'unité.

> [!METHODE]
> Le DT10 écrit $2\,000\pi$ au dénominateur pour un pas en millimètres. Ce facteur combine les $2\pi$ radians d'un tour et la conversion en mètres. Avec le pas déjà en mètres, il reste $2\pi$ à multiplier par le rendement.

### Q11

> [!INDICATION]
> Dans le cahier des charges, chercher la durée du serrage complet. Quelle vitesse moyenne permet de parcourir la course retenue en utilisant tout le temps disponible ?

> [!INDICATION]
> Diviser la distance parcourue en une seconde par l'avance obtenue en un tour. Vérifier l'unité avant de passer aux tours par minute.

#### Solution

FP1 fixe à 1,5 s la durée maximale de serrage (DT4). Pour la course imposée de 150 mm, la vitesse moyenne minimale du crochet vaut

$$v_{\min}=\frac{c}{t_{\max}}$$

$$\boxed{v_{\min}=100\ \mathrm{mm\,s^{-1}}}$$

L'écrou parcourt 2 mm par tour. La vis doit donc effectuer 50 tours par seconde en moyenne.

$$N_{\mathrm{vis}}=\frac{60v_{\min}}{p}$$

$$\boxed{N_{\mathrm{vis}}=3\,000\ \mathrm{tr/min}}$$

On peut aussi raisonner sur la course entière.

$$n_{\mathrm{vis}}=\frac{c}{p}$$

$$n_{\mathrm{vis}}=75\ \text{tours}$$

Ces 75 tours doivent être accomplis en 1,5 s. Si des phases d'accélération et de décélération occupent une partie de la course, la vitesse de pointe devra dépasser la vitesse moyenne calculée.

## 2.2 — Détermination des grandeurs d'entraînement du moteur à partir de la transmission de puissance par poulies-courroie

**Rappel de cours.** Une courroie crantée impose la même vitesse linéaire au niveau des deux cercles primitifs. Un tour d'une poulie à $Z$ dents fait avancer la courroie de $Z$ pas. Pour un arbre tournant, la puissance mécanique transmise est le produit du couple par la vitesse angulaire.

$$P=C\omega$$

### Q12

> [!INDICATION]
> Écrire le nombre de dents entraînées en une minute par chaque poulie. Identifier l'arbre d'entrée et celui de sortie avant de former le quotient.

#### Solution

Chaque minute, le même nombre de crans de la courroie passe sur les deux poulies. La poulie motrice a 21 dents et celle de la vis en a 40. Pour le rapport sortie sur entrée, en valeur absolue,

$$r=\frac{N_{\mathrm{vis}}}{N_m}$$

$$r=\frac{Z_m}{Z_v}$$

$$r=\frac{21}{40}$$

$$\boxed{r=0{,}525}$$

La transmission réduit la vitesse dans un rapport d'environ **1,90**.

En effet, l'égalité du nombre de dents entraînées s'écrit

$$Z_m N_m=Z_v N_{\mathrm{vis}}$$

Le résultat est inférieur à un, ce qui convient à une petite poulie menant une plus grande.

### Q13

> [!INDICATION]
> Isoler la fréquence du moteur dans la définition du rapport. Prévoir avant le calcul quel arbre tourne le plus vite.

#### Solution

Pour la fréquence imposée de 3 000 tr/min à la vis,

$$N_m=\frac{N_{\mathrm{vis}}}{r}$$

$$\boxed{N_m\simeq 5\,714\ \mathrm{tr/min}}$$

### Q14

> [!INDICATION]
> Écrire la puissance reçue par la vis en fonction de celle fournie par le moteur. Former ensuite le rapport des deux vitesses angulaires.

> [!INDICATION]
> Au début du TD3, le couple sur la vis est déjà fixé. Délimiter les composants situés entre l'arbre moteur et la vis pour savoir quel rendement utiliser.

#### Solution

Le rendement de la transmission par courroie est de 0,95. La puissance disponible sur la vis vérifie

$$C_{\mathrm{vis}}\omega_{\mathrm{vis}}=\eta_{\mathrm{courroie}}C_m\omega_m$$

Avec le couple de **5 mN·m** imposé sur la vis,

$$C_m=\frac{r C_{\mathrm{vis}}}{\eta_{\mathrm{courroie}}}$$

$$C_m=\frac{0{,}525\times 5}{0{,}95}\ \mathrm{mN\,m}$$

$$\boxed{C_m\simeq 2{,}76\ \mathrm{mN\,m}}$$

Un contrôle en watts se fait avec la fréquence $N$ en tr/min et le couple en N·m.

$$\omega=\frac{2\pi N}{60}$$

$$P_{\mathrm{vis}}\simeq 1{,}57\ \mathrm{W}$$

$$P_m\simeq 1{,}65\ \mathrm{W}$$

Le moteur développe un couple plus faible car il tourne plus vite. La puissance qu'il fournit reste supérieure à celle reçue par la vis.

> [!PIEGE]
> Le rendement de la vis a déjà servi pour passer de l'effort axial au couple sur la vis. Le compter une deuxième fois dans le calcul du couple moteur surestimerait les pertes.

## 2.3 — Choix de la motorisation et de sa commande

Le bureau d'études impose ici de nouvelles valeurs de sélection. Le moteur doit atteindre au moins 6 200 tr/min pour un couple de 3 mN·m. La vitesse à vide et le couple de démarrage correspondent aux deux extrémités de la caractéristique du moteur.

### Q15

> [!INDICATION]
> Préparer le tableau du DR2 en ajoutant au brouillon deux colonnes pour les demi-valeurs conseillées par le constructeur.

> [!INDICATION]
> Comparer le point demandé aux limites de chaque modèle, puis vérifier la vitesse sous charge des modèles encore en lice. Utiliser l'encombrement pour les départager.

#### Solution

On vérifie les critères du constructeur au point demandé, soit 3 mN·m et 6 200 tr/min. La tension nominale doit être au plus égale à 15 V, le couple strictement inférieur à $C_d/2$ et la vitesse strictement supérieure à $N_0/2$. Le DT13 permet de compléter le DR2.

```text
Faulhaber        Tension  Cd/2 (mN·m)  Couple  N0/2 (tr/min)  Vitesse
─────────────  ─────────  ───────────  ──────  ─────────────  ───────
SR 1016 012    Oui, 12 V         1,16     Non          7 050      Non
CXR 1741       Oui, 12 V        13,95     Oui          3 800      Oui
CR 2657 012    Oui, 12 V          139     Oui          3 150      Oui
S/G 1624 012S  Oui, 12 V        2,115     Non          6 500      Non
```

Pour les deux candidats restants, la droite couple-vitesse à tension nominale donne l'estimation

$$N(C_m)\simeq N_0\left(1-\frac{C_m}{C_d}\right)$$

À 3 mN·m, on obtient environ 6 780 tr/min pour le CXR et 6 230 tr/min pour le CR. Le **Faulhaber 1741U012CXR** offre plus de marge en vitesse et occupe moins de place, avec un diamètre de 17 mm et une longueur de 41 mm contre 26 et 57 mm pour le CR.

**Construction de la droite.** Au couple nul, le moteur atteint $N_0$. Quand l'arbre est bloqué, le couple atteint $C_d$ et la vitesse est nulle. Le modèle linéaire utilisé pour la présélection relie ces deux points. Pour le modèle CXR, cela donne, en tr/min,

$$N(3)\simeq 7\,600\left(1-\frac{3}{27{,}9}\right)$$

Le CR 2657 a un couple de démarrage élevé, mais sa vitesse à vide de 6 300 tr/min laisse seulement 100 tr/min avant d'atteindre le seuil minimal. La vérification sous charge est donc particulièrement importante pour ce candidat.

> [!METHODE]
> Traiter d'abord les conditions qui éliminent un modèle. Réserver la comparaison des dimensions aux moteurs qui passent tous les tests. Le SR 1016 illustre ce tri. Son couple de démarrage est déjà inférieur au couple demandé.

### Q16

> [!INDICATION]
> Repérer l'unité de l'axe horizontal et identifier dans la légende celle des quatre courbes dont l'ordonnée se lit en tours par minute.

#### Solution

Sur le DR2, on trace la verticale passant par la troisième petite graduation après zéro, à **3 mN·m**. On marque le point de fonctionnement **P à l'intersection avec la droite noire décroissante** $N(C_m)$.

### Q17

> [!INDICATION]
> À partir du point de fonctionnement, suivre une horizontale vers l'échelle associée à la courbe de vitesse. Observer l'écart entre deux grandes graduations.

#### Solution

L'horizontale issue de P coupe l'échelle noire des vitesses un peu au-dessous de 7 000 tr/min. La lecture graphique donne

$$\boxed{N\simeq 6\,850\ \mathrm{tr/min}}$$

Selon l'épaisseur du tracé, on lit environ **6 800 à 6 900 tr/min**. Le calcul de présélection de Q15 donne une valeur proche. La question demande la lecture du graphe, dont les extrémités sont légèrement décalées par rapport aux chiffres arrondis du DT13.

### Q18

> [!INDICATION]
> Recenser séparément le seuil de vitesse exigé par le bureau d'études et celui que le fabricant recommande pour la durée de vie.

#### Solution

La vitesse lue dépasse **6 200 tr/min** sous 3 mN·m. Elle dépasse aussi la moitié de la vitesse à vide, soit **3 800 tr/min**. **Les deux conditions de vitesse sont remplies.**

### Q19

> [!INDICATION]
> Au blocage, quelle grandeur mécanique devient nulle ? Utiliser cette condition pour trouver le couple, puis passer à la courbe du courant à la même abscisse.

#### Solution

Au blocage, la vitesse est nulle. On se place à l'extrémité droite de la caractéristique de vitesse, vers 28 mN·m. À cette abscisse, on reporte le point de la droite rouge en pointillés sur l'échelle du courant, à gauche.

$$\boxed{I_{\max}\simeq 2{,}0\ \mathrm{A}}$$

> [!PIEGE]
> L'origine de l'axe horizontal correspond à un couple nul, donc au régime à vide. Un moteur bloqué peut exercer un couple important alors que sa puissance mécanique est nulle.

### Q20

> [!INDICATION]
> Relever au DT16 la tension admissible et la limite de courant en crête. Identifier, parmi les régimes du moteur, celui qui sollicite le plus le pont de puissance.

#### Solution

Le moteur fonctionne sous 12 V et son courant de blocage est voisin de 2 A. Le DRV8800 admet **36 V au maximum et 2,8 A en crête** (DT16). Le calcul à rotor arrêté, avec la résistance d'induit de 5,8 Ω du DT14, confirme l'ordre de grandeur.

$$I_{\mathrm{bloc}}=\frac{U_m}{R_{\mathrm{induit}}}$$

$$I_{\mathrm{bloc}}\simeq 2{,}07\ \mathrm{A}$$

Le courant estimé reste inférieur à 2,8 A. **Le DRV8800 convient en tension et en courant de pointe** pour ce moteur. La valeur de crête ne justifie pas de maintenir le moteur alimenté en butée.

**Rappel de cours.** Pour un moteur à courant continu en régime établi, la tension d'induit compense la chute ohmique et la force contre-électromotrice $e$.

$$U_m=R_{\mathrm{induit}} I_m+e$$

La force contre-électromotrice est proportionnelle à la vitesse. Elle disparaît lorsque le rotor s'immobilise. Cela explique l'augmentation du courant et justifie le contrôle de courant envisagé pour la prise d'origine.

## 2.4 — Représentation des solutions constructives d'une unité de traction

**Rappel de cours.** Les surfaces de mise en position (MIP) définissent la géométrie de l'assemblage. Les éléments de maintien en position (MAP) conservent les contacts en service. Les jeux laissent subsister les mouvements voulus, même après le serrage des fixations.

### Q21

> [!INDICATION]
> Sur la coupe C-C, distinguer au crayon le bâti, les pièces en rotation et l'ensemble en translation. Suivre ensuite l'effort depuis le crochet jusqu'au tube.

> [!INDICATION]
> Traiter séparément chaque bague de roulement. Chercher où reprendre l'effort axial de traction et où conserver une possibilité de déplacement axial pour absorber les écarts de montage.

> [!INDICATION]
> Utiliser la vue de bout pour les fixations qui ne passent pas dans le plan C-C. Examiner aussi comment le crochet peut empêcher la rotation de l'écrou sans gêner sa translation.

#### Solution

**Proposition pour le DR3.** Reporter les détails sur la coupe C-C à l'échelle 2/1, avec le support avant à droite, côté poulies. Les croquis de principe ci-dessous sont sans échelle.

```text
Coupe C-C schématique, côté poulies à droite

                      crochet guidé dans la fente
                              ┌─┴─┐
                              │○ ○│  axes crochet/chape
                              └─┬─┘
           support AR           │ chape           support AV
             ┌┤┌───── tube ─────┴────────── tube ─────┐├┐
    vis ───[palier libre]═════[écrou]═══════════[palier fixe]─(40 d.)
             └┤└──────────────────────────────────────┘├┘        ║
                                                       │         ║
                       codeur──moteur──bride──platine──┤─────(21 d.)
                                                courroie dans le plan
                                                des deux dentures
```

- **Guidage de la vis.** Conserver les deux roulements et les portées serrées de diamètre 5 mm, ajustement H7/p6 indiqué pour les bagues intérieures. À l'avant, retenir la bague intérieure entre l'anneau d'arrêt côté filets et une entretoise appuyée par le moyeu de la poulie. Retenir la bague extérieure entre un épaulement du support et un couvercle vissé. À l'arrière, immobiliser la bague intérieure par le serrage sur la portée et prévoir un ajustement glissant pour la bague extérieure, avec du jeu axial en bout de logement. Les arrêts de chaque bague dégagent l'autre bague.
- **Supports sur le corps.** Mettre chaque support en appui plan sur le bout du tube et le centrer par un emboîtement court épousant le profil intérieur. Placer quatre vis autotaraudeuses par support dans les quatre alvéoles d'angle du DR3. Prévoir des trous de passage avec jeu et des logements de tête. Les filets prennent dans le profilé (DT12). Pour un profilé en métal tendre, choisir un bout plat de type F.
- **Moteur.** Sur la partie basse du support avant, rapporter une platine réglable. Positionner le moteur sur cette platine par appui plan de la bride et centrage court du bossage de diamètre 6 mm. Fixer la bride par trois vis M1,6 à 120°, en utilisant un taraudage sur deux sur le cercle de diamètre 10 mm du DT14. Limiter la longueur engagée à 3,5 mm et loger les têtes dans la platine pour dégager la poulie.
- **Transmission.** Sur l'arbre moteur de 2 mm, placer la poulie de 21 dents à alésage 2 mm. Sur le bout de vis réduit à environ 3 mm d'après le DR3, placer celle de 40 dents à alésage 3 mm. Immobiliser la poulie menée par emmanchement serré H7/p6 sur le diamètre 3 mm. Centrer la poulie motrice sur le diamètre 2 mm et l'immobiliser par une vis de pression radiale prenant sur la partie cylindrique effectivement engagée dans son moyeu. Aligner les dentures, dégager les faces des supports et monter entre les flasques la courroie non croisée de **72 dents, pas 1 mm, largeur 3 mm** (DT11). Régler l'entraxe en déplaçant la platine porte-moteur, puis la bloquer sur le support par deux vis traversant des lumières parallèles à la ligne des centres.
- **Écrou et crochet.** Loger l'écrou cylindrique de la vis $5\times 2$ (diamètre 10 g6, longueur 14 mm, DT9) dans une douille de chape alésée à 10 H7. Le retenir entre épaulement et anneau d'arrêt et empêcher sa rotation par une languette dans sa rainure de largeur 2 mm. Prolonger la chape par deux joues qui encadrent le crochet. Engager deux axes transversaux dans ses perçages et les retenir axialement dans les joues. Dégager le pied du crochet pour laisser passer la vis et l'écrou. Les flancs du coulisseau guidés avec jeu dans la fente du tube interdisent sa rotation tout en laissant libres les **150 mm de course**.

```text
Coupes locales des paliers, en haut de la vis
La bague extérieure est notée BE, la bague intérieure BI.

Arrière, de l'extérieur du tube vers les filets
  fond du support │ jeu axial │ BE coulissante │ jeu axial │
                                 ○
                     portée Ø5 ─ BI serrée ──────────── filets
  L'alésage guide radialement la BE sur toute sa largeur.

Avant, des filets vers la poulie
     épaulement du support │ BE fixe  │ couvercle vissé
                               ○
  anneau d'arrêt sur la vis │ BI serrée│ entretoise │ moyeu
            filets ────────── portée Ø5 ───────────── bout Ø3
  L'entretoise et le couvercle portent sur des bagues distinctes.

Fixation des supports, coupe passant par une des quatre alvéoles
  extérieur → [tête]─[passage avec jeu dans le support]─[filet dans le tube]
  Sur la vue de bout, les quatre alvéoles se placent aux coins du profilé.

Liaison écrou/crochet, vue suivant l'axe de la vis
                │ crochet │
     ┌── tube ─┐│         │┌── tube ─┐  jeu dans la fente
     │         └┤ joue  joue├┘         │
     │          ├── axe ──┤          │  deux axes alignés dans la longueur
     │          │   ◉ ├───┤          │  écrou ◉ et languette dans sa rainure
     └──────────┴─────────┴──────────┘
  Dans l'axe de la vis, l'épaulement et l'anneau d'arrêt
  de la douille encadrent l'écrou.
```

Pour disposer les poulies sur le dessin, viser environ **20,5 mm d'entraxe** avec la courroie de 72 mm. La platine doit pouvoir rapprocher les axes jusqu'à la position de montage, puis les écarter pour tendre la courroie.

**Vues complémentaires.** La coupe C-C passe entre les vis de fixation du profilé. Ajouter une coupe locale par une alvéole pour montrer la prise du filet. Sur la coupe du chariot, dégager le passage de la vis sous la chape.

Le DT9 donne une longueur utile de rainure de 8 mm et une profondeur de 1 mm. La languette doit tenir dans ce volume et laisser l'écrou porter sur ses appuis. Le diamètre des vis de fixation des supports dépend de celui des alvéoles du profilé.

**Contrôle de la transmission.** La référence de la poulie moteur se termine par 021DF3002 et celle de la poulie menée par 040DF3003. Une poulie de 40 dents à alésage 4 mm figure aussi au DT11. On départage les deux alésages en comparant le bout réduit de la vis à la portée voisine de diamètre 5 mm sur le DR3. Le rapport des diamètres dessinés est voisin de trois cinquièmes.

> [!METHODE]
> Vérifier la coupe en imaginant le serrage de chaque vis. Tourner ensuite mentalement la poulie motrice d'un tour. La courroie doit entraîner la vis sans toucher les supports. Le crochet doit avancer de 1,05 mm dans la fente, et le palier arrière doit conserver son jeu axial.

## Problématique 3 — Choisir la batterie en rapport avec l'autonomie indiquée dans le cahier des charges tout en minimisant l'encombrement

**Rappel de cours.** La charge électrique correspond à l'aire sous la courbe du courant en fonction du temps. En multipliant des ampères par des secondes, on obtient des coulombs. Avec des heures, on obtient des ampères-heures, l'unité de capacité du DT13.

### Q22

> [!INDICATION]
> Relever la durée de chacun des quatre paliers en soustrayant les dates de début et de fin. Les largeurs dessinées sur le chronogramme sont schématiques.

> [!INDICATION]
> Chercher le courant constant qui fournirait la même charge pendant toute la durée du cycle.

#### Solution

Le calcul des aires donne la charge apportée pendant chaque phase.

```text
Phase     Dates (s)  Durée (s)  Courant (A)  Charge (C)
────────  ─────────  ─────────  ───────────  ──────────
Attente      0 à 10         10         0,10         1,0
Serrage     10 à 11          1         2,60         2,6
Maintien    11 à 16          5         0,50         2,5
Retour      16 à 18          2         0,20         0,4
Total        0 à 18         18            —         6,5
```

La moyenne temporelle est donc

$$\langle I\rangle=\frac{\sum_k I_k\,\Delta t_k}{\sum_k\Delta t_k}$$

$$\langle I\rangle=\frac{6{,}5}{18}\ \mathrm{A}$$

$$\boxed{\langle I\rangle\simeq 0{,}361\ \mathrm{A}}$$

Le maintien consomme presque autant de charge que le serrage, car il dure cinq fois plus longtemps. Une moyenne simple des quatre intensités donnerait un poids excessif au pic de 2,6 A.

### Q23

> [!INDICATION]
> Repérer la borne supérieure de l'autonomie sur le DT5. Identifier le courant que les techniciens demandent de retenir pour l'utilisation courante.

#### Solution

La fonction FC5 (DT5) prévoit une autonomie de 6 à 8 h. Pour **8 h** avec le courant moyen de **0,40 A** retenu après essais,

$$Q_{\min}=\langle I\rangle_{\mathrm{usuel}}\,t_{\max}$$

$$\boxed{Q_{\min}=3{,}20\ \mathrm{Ah}}$$

Cette charge représente **11 520 C**.

La conversion en coulombs utilise le nombre de secondes dans une heure.

$$Q_{\min}=0{,}40\times 8\times 3\,600\ \mathrm{C}$$

> [!PIEGE]
> Le courant mesuré est celui fourni par la batterie pour l'ensemble du gant. Une multiplication supplémentaire par le nombre de doigts compterait plusieurs fois la même consommation.

### Q24

> [!INDICATION]
> Vérifier d'abord la technologie, la tension nominale et la capacité utile au regard de FC5. S'il reste plusieurs modèles, chercher le critère qui les départage dans le titre de la problématique.

#### Solution

Les trois batteries lithium-ion du DT13 présentent une tension nominale de 14,4 V, inférieure au plafond de 15 V, et une capacité supérieure à 3,20 Ah. En notant $L$, $b$ et $h$ les trois dimensions de chaque batterie, on compare les volumes des boîtes qui les enveloppent.

$$V_{\mathrm{env}}=L b h$$

```text
Modèle     Capacité (Ah)  Dimensions (mm)  Volume (cm³)
─────────  ─────────────  ───────────────  ────────────
RRC2024             6,60   167 × 107 × 21           375
RRC2054-2           6,90    150 × 77 × 22           254
RRC2054             3,45     85 × 77 × 22           144
```

On choisit **la RRC2054**, la plus compacte. Avec sa capacité nominale, l'autonomie théorique est

$$t=\frac{Q_{\mathrm{bat}}}{\langle I\rangle_{\mathrm{usuel}}}$$

$$\boxed{t\simeq 8{,}63\ \mathrm{h}}$$

Pour le modèle retenu, le volume se calcule en passant des mm³ aux cm³.

$$V_{\mathrm{env}}=\frac{85\times 77\times 22}{1\,000}\ \mathrm{cm^3}$$

La capacité excédentaire de 0,25 Ah représente environ 38 min à 0,40 A, dans l'hypothèse où toute la capacité nominale est utilisable. Cette estimation reste liée au courant moyen proposé dans le sujet.

## Problématique 4 — Valider le choix des composants de la chaîne d'information pour capter la position des tendons

## 4.1 — Validation du choix du capteur de position

**Rappel de cours.** Un codeur incrémental possède ici deux voies périodiques déphasées d'environ un quart de période. Le comptage sur une voie donne le déplacement angulaire en nombre de pas. L'ordre des transitions sur les deux voies permet d'attribuer un signe à ce déplacement.

### Q25

> [!INDICATION]
> Diviser un tour en intervalles angulaires égaux. Combien en faut-il au minimum pour que chacun représente au plus l'angle demandé ?

> [!INDICATION]
> Lire ensuite les nombres d'impulsions disponibles au DT14. Chercher la première valeur de catalogue qui respecte la contrainte sur une seule voie.

#### Solution

Avec $n$ impulsions par tour sur une voie, le pas angulaire vaut

$$\Delta\theta=\frac{360^\circ}{n}$$

Une résolution de 1° ou plus fine demande **au moins 360 impulsions par tour**. D'après le DT14, le premier codeur convenable est l'**IE2-512**, à **512 impulsions par tour et par voie**.

$$\boxed{\Delta\theta\simeq 0{,}703^\circ}$$

La comparaison des pas angulaires fait apparaître les deux modèles possibles.

```text
Impulsions/tour  Pas angulaire  Conforme
───────────────  ─────────────  ────────
   64                   5,625°       Non
  128                   2,813°       Non
  256                   1,406°       Non
  512                   0,703°       Oui
1 024                   0,352°       Oui
```

L'IE2-1024 conviendrait également. Le choix de 512 limite la fréquence des impulsions à traiter tout en assurant la résolution requise.

### Q26

> [!INDICATION]
> Le codeur est fixé sur l'un des deux arbres. Repérer dans la question le nombre de tours associé à cet arbre et utiliser le nombre d'impulsions par tour d'une seule voie.

#### Solution

Le TD6 impose **155 tours moteur** pour la course complète. Pour $k_m$ tours moteur et $n$ impulsions par tour, le nombre d'impulsions sur chacune des voies A et B vaut

$$n_{\mathrm{course}}=n\,k_m$$

$$n_{\mathrm{course}}=512\times 155$$

$$\boxed{n_{\mathrm{course}}=79\,360\ \text{impulsions par voie}}$$

Les 155 tours de l'énoncé diffèrent du résultat de Q12. Avec les poulies de 21 et 40 dents, 75 tours de vis correspondraient à environ 142,86 tours moteur.

**Contrôle de cohérence mécanique.** Le rapport des nombres de tours est le même que le rapport des vitesses. En reprenant les données de la transmission,

$$k_m=\frac{n_{\mathrm{vis}}}{r}$$

$$k_m=\frac{75\times 40}{21}$$

On compterait alors environ 73 143 impulsions par voie. Cette différence est trop grande pour provenir de l'arrondi à un nombre entier de tours. Avant de fixer le seuil de fin de course dans un programme réel, il faudrait vérifier la transmission montée.

> [!PIEGE]
> Compter les périodes de la voie A, compter tous ses fronts et compter tous les fronts des deux voies sont trois conventions différentes. La question porte sur les impulsions générées par A ou par B.

## 4.2 — Prise d'origine du système

Un codeur incrémental indique une variation de position depuis la mise en service du compteur. La prise d'origine fixe la référence du déplacement, avec les tendons relâchés.

### Q27

> [!INDICATION]
> Choisir deux fronts descendants voisins de A et B dans chaque zone de marche. Lequel survient en premier ? Comparer avec le dessin du DT14 en conservant son sens d'observation.

#### Solution

On compare les fronts de même nature du DR4 à ceux du DT14.

- **Cas 1, retour à l'origine.** La tension moteur est négative. Les fronts de B précèdent ceux de A. Le sens est **antihoraire**.
- **Cas 3, déplacement vers le serrage.** La tension moteur est positive. Les fronts de A précèdent ceux de B. Le sens est **horaire**.

On peut confirmer la lecture en observant le niveau de B au front montant de A. Dans le cas 1, B est déjà haut. Dans le cas 3, B est encore bas. L'ordre des transitions s'est bien inversé.

### Q28

> [!INDICATION]
> Chercher dans la table du DT16 les deux lignes qui imposent le signe de la tension aux bornes du moteur.

> [!INDICATION]
> Pour l'intervalle central, distinguer la mise en haute impédance du freinage demandé. Lire les quatre colonnes d'entrée sur la ligne correspondant à ce freinage.

#### Solution

En utilisant la ligne « Freinage lent ou arrêt » du DT16 pour le deuxième intervalle, on obtient le tableau suivant. X désigne un état indifférent pour la ligne utilisée.

```text
Entrée    1. Retour     2. Freinage lent     3. Serrage
──────    ─────────     ────────────────     ──────────
PHASE         0                 1                 1
ENABLE        1                 0                 1
MODE          X                 1                 X
nSLEEP        1                 1                 1
```

En phase 2, la ligne de freinage lent indique X sur PHASE. **On choisit 1** car la dernière ligne du DT16 associe aussi la valeur 0 au freinage rapide dans cette configuration. Les bornes du moteur sont alors mises en court-circuit, avec une tension nulle. On peut laisser MODE à 1 pendant les trois intervalles.

Pendant la marche, ENABLE autorise l'alimentation et PHASE sélectionne le signe de la tension. Lors du freinage lent, le pont offre un chemin au courant résiduel dans l'induit. Avec nSLEEP à 0, les sorties seraient en haute impédance et le mode demandé ne serait pas obtenu.

### Q29

> [!INDICATION]
> Comparer ce qui se passe sur les deux voies juste avant et juste après la mise en butée. Chercher une propriété qui reste vraie si l'arbre s'arrête un quart de période plus tôt.

#### Solution

Tant que la commande de retour reste active, **l'absence de fronts sur A et B** pendant une durée supérieure au délai maximal normal entre transitions indique l'arrêt du moteur. Le microcontrôleur peut relancer une temporisation à chaque front et déclencher le freinage lent à son expiration. Les deux voies sont figées à 1 sur le DR4, mais leurs niveaux dépendent de la position d'arrêt.

### Q30

> [!INDICATION]
> Sur le schéma du pont en H, suivre le trajet du courant de retour jusqu'à la masse. Quel composant permet de transformer ce courant en une tension mesurable ?

> [!INDICATION]
> Reprendre la caractéristique de courant du DR2. Comparer le courant en régime de marche à celui d'un moteur alimenté dont l'arbre est immobilisé.

#### Solution

Le DRV8800 donne accès à la tension aux bornes de la résistance de mesure placée entre SENSE et la masse (DT16).

$$U_{\mathrm{SENSE}}=R_{\mathrm{SENSE}}\,I_m$$

Lorsque l'arbre s'immobilise, la force contre-électromotrice s'annule et l'intensité tend vers le courant de blocage. Le microcontrôleur peut **détecter un dépassement persistant d'un seuil de courant**, après le transitoire de démarrage, puis commander le freinage lent.

On peut lire la tension de mesure avec un convertisseur analogique-numérique. Le seuil doit séparer les courants normaux en retour et le courant en butée. La résistance de mesure et la dispersion des courants normaux ne sont pas chiffrées dans le DT16, ce qui ne permet pas de fixer une tension de seuil unique.

## Problématique 5 — Proposer une interface homme-machine pour visualiser le niveau de charge de la batterie et acquérir le niveau de force de serrage à atteindre conformément à FC2

La télécommande affiche un niveau de batterie et permet de régler une consigne. Le capteur de force fournit une autre information, la valeur effectivement atteinte sur le doigt. C'est elle qui permet au programme de décider quand passer du serrage au maintien.

## 5.1 — Visualisation du niveau de batterie

### Q31

> [!INDICATION]
> Associer chaque seuil en pourcentage à son code de conversion, puis repérer sur le DR4 le sens de sortie des branches « oui » et « non ».

> [!INDICATION]
> Suivre un code de conversion qui échoue au premier test. Quel est le seuil immédiatement inférieur à essayer ? Poursuivre jusqu'à la branche où aucun test n'a réussi.

#### Solution

Le DR4 impose des tests stricts, par seuils décroissants. Les trois losanges à compléter reçoivent, de gauche à droite, **796, 767 et 735**. Le code entier 736 correspond à 20 % et doit allumer une LED blanche. Ainsi, le test `NCAN > 735` réserve la branche rouge aux codes inférieurs à 736.

Les valeurs de PORTB ci-dessous sont décimales. Elles mettent à 1 jusqu'à quatre bits de poids faible pour les LED blanches, ou le cinquième bit seul pour la LED rouge. Les libellés `$15` et `$16` du sujet donnent donc les masques hexadécimaux `0x0F` et `0x10`.

```text
Lire NCAN
Si NCAN > 828 alors
    PORTB ← 15
Sinon si NCAN > 796 alors
    PORTB ← 7
Sinon si NCAN > 767 alors
    PORTB ← 3
Sinon si NCAN > 735 alors
    PORTB ← 1
Sinon
    PORTB ← 16
Fin si
```

Les codes 828, 796 et 767 restent dans la plage immédiatement inférieure, conformément à la convention du premier test prérempli sur le DR4.

Pour vérifier le cheminement, on peut prendre une valeur intérieure à chacune des cinq plages et relever les sorties rencontrées.

```text
Code CAN  Premier seuil dépassé    Affichage
────────  ─────────────────────  ───────────
859                         828   4 blanches
810                         796   3 blanches
780                         767   2 blanches
750                         735    1 blanche
720                       Aucun  Rouge seule
```

> [!METHODE]
> Tester aussi les valeurs autour d'une frontière. Le code 828 passe au deuxième test et 829 valide le premier. Au dernier test, 735 allume la LED rouge et 736 allume une LED blanche.

## 5.2 — Acquisition de la force de serrage

**Rappel de cours.** Le capteur FSR est une résistance qui varie avec la force. Le montage du DT15 transforme cette variation en tension. L'amplificateur est un suiveur, avec sa sortie reliée à son entrée inverseuse. Dans le modèle idéal en régime linéaire, il reproduit la tension de l'entrée non-inverseuse sans prélever de courant sur le pont diviseur.

### Q32

> [!INDICATION]
> Repérer l'intervalle entre deux puissances de dix qui contient la force demandée. Sur cette échelle logarithmique, la première graduation secondaire après 10 correspond au double de 10.

#### Solution

Sur le graphique logarithmique du DT15, le point d'abscisse 20 N se situe entre 0,7 et 0,8 kΩ en ordonnée. On retient la lecture approchée

$$\boxed{R(20\ \mathrm{N})\simeq 0{,}75\ \mathrm{k\Omega}}$$

L'ordonnée se lit en kilohms pour une force appliquée sur 1 cm². La valeur retenue représente environ 750 Ω. Dans la suite, les valeurs de résistance peuvent rester en kilohms si l'on conserve la même unité dans tout le rapport.

### Q33

> [!INDICATION]
> Repérer les deux composants traversés par le courant issu de l'alimentation et le composant situé entre le point de mesure et la masse.

#### Solution

Le courant d'entrée de l'amplificateur est nul. Le même courant traverse le capteur $R$ et la résistance $R_1$ reliée à la masse.

$$I=\frac{V_{dd}}{R+R_1}$$

La tension $V_+$ est celle aux bornes de $R_1$.

$$\boxed{V_+=V_{dd}\frac{R_1}{R+R_1}}$$

Pour vérifier la position du numérateur, imaginer que le capteur est presque un circuit ouvert. Le courant s'annule alors pratiquement et la résistance reliée à la masse ramène $V_+$ vers zéro. La formule obtenue présente bien cette limite lorsque $R$ devient très grande.

### Q34

> [!INDICATION]
> Multiplier l'expression de la tension par le dénominateur. Regrouper du même côté tous les termes qui contiennent la résistance inconnue avant de remplacer les tensions par leurs valeurs.

#### Solution

L'amplificateur est monté en suiveur. En régime linéaire, la relation du DT15 donne

$$V_{\mathrm{OUT}}(R+R_1)=V_{dd}R_1$$

$$R_1=\frac{V_{\mathrm{OUT}}}{V_{dd}-V_{\mathrm{OUT}}}\,R$$

Pour une alimentation de 5 V et une sortie de 4 V à 20 N,

$$R_1\simeq\frac{4}{5-4}\times 0{,}75\ \mathrm{k\Omega}$$

$$\boxed{R_1\simeq 3{,}0\ \mathrm{k\Omega}}$$

Une seconde vérification repose sur la répartition des tensions. Lorsque la sortie est à 4 V, la résistance fixe supporte 4 V et le capteur supporte 1 V. À courant identique, la résistance fixe doit donc valoir quatre fois celle du capteur.

### Q35

> [!INDICATION]
> Encadrer le résultat de Q34 par deux valeurs successives de la série E12. Étudier dans quel sens varie la sortie quand la résistance fixe augmente.

> [!INDICATION]
> Calculer la tension obtenue avec chaque valeur voisine au point de charge maximale. Écarter celle qui enfreint la contrainte sur la tension.

#### Solution

À force fixée, la tension de sortie augmente avec $R_1$. On prend la plus grande valeur E12 inférieure ou égale à la valeur calculée.

$$\boxed{R_1=2{,}7\ \mathrm{k\Omega}}$$

Pour cette valeur, à 20 N,

$$V_{\mathrm{OUT}}\simeq 5\,\frac{2{,}7}{0{,}75+2{,}7}\ \mathrm{V}$$

$$\boxed{V_{\mathrm{OUT}}\simeq 3{,}91\ \mathrm{V}}$$

La valeur suivante, 3,3 kΩ, donnerait environ 4,07 V et dépasserait le plafond. Le capteur voit sa résistance décroître avec la force. La sortie atteint donc son maximum à 20 N sur la plage étudiée.

La lecture du graphique ne justifie pas une valeur à l'ohm près. Même si l'on lit entre 0,70 et 0,80 kΩ, la limite théorique pour $R_1$ reste comprise entre 2,8 et 3,2 kΩ. Les deux mêmes valeurs de la série E12 l'encadrent. Ce contrôle porte sur les valeurs nominales.

> [!PIEGE]
> L'arrondi au plus proche ne suffit pas lorsqu'il existe une borne à respecter. La grandeur à contrôler après choix d'une valeur normalisée est la tension de sortie.

## 5.3 — Acquisition de la force souhaitée par l'opérateur

### Q36

> [!INDICATION]
> Dessiner d'abord un seul bouton au repos. L'entrée du microcontrôleur doit rester reliée à un potentiel défini lorsque le contact est ouvert.

> [!INDICATION]
> Fermer mentalement le contact et vérifier que l'autre état logique est atteint sans créer de liaison directe entre les deux rails d'alimentation. Refaire le contrôle pour l'autre bouton.

#### Solution

Sur le DR5, placer les deux boutons normalement ouverts côté +5 V et les résistances de rappel de 56 kΩ côté masse. Chaque entrée a son propre point de raccordement.

```text
+5 V ── bouton « + » ──●──── PA0
                       │
                   R2 (56 kΩ)
                       │
                      0 V

+5 V ── bouton « − » ──●──── PA1
                       │
                   R1 (56 kΩ)
                       │
                      0 V
```

**Au repos**, chaque résistance ramène son entrée à 0 V, état logique 0. **À l'appui**, le contact porte l'entrée correspondante à +5 V, état logique 1.

Le DR5 place le bouton « − » à gauche. Il faut donc le relier à PA1 même si PA0 est dessiné plus haut. Pour vérifier l'indépendance des deux branches, on peut examiner les quatre combinaisons possibles.

```text
Action                  PA0  PA1
──────────────────────  ───  ───
Aucune                    0    0
« + » seul                1    0
« − » seul                0    1
Deux appuis simultanés    1    1
```

## Bilan

- **Passer d'un effort à une course.** Refaire les Q3 à Q6 en séparant ce qui provient de la géométrie du doigt, ce qui relève du matériau et ce qui constitue une marge de conception.
- **Remonter une chaîne de puissance.** Sur les Q10 à Q14, indiquer le sens du transfert. Le pas et les dentures déterminent les vitesses. Les rendements interviennent ensuite pour calculer les couples.
- **Lire une fiche technique.** Pour les Q15 à Q21, situer chaque exigence à son point de fonctionnement et distinguer les dimensions de centrage, de passage et de fixation. Pour la Q24, comparer les encombrements après avoir vérifié l'autonomie.
- **Passer de la mesure à la décision.** Pour les Q25 à Q31, préciser ce que compte le logiciel et vérifier les cas limites, notamment l'arrêt de l'axe et l'égalité à un seuil.
- **Vérifier un câblage.** Sur les Q32 à Q36, suivre le potentiel des entrées pour les valeurs extrêmes du capteur et pour les deux états de chaque contact. Le même raisonnement s'applique à d'autres capteurs résistifs et à des entrées logiques commandées par interrupteur.
