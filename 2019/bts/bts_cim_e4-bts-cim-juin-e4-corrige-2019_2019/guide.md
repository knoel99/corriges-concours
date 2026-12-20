# BTS CIM — e4 bts cim juin — e4 corrige 2019 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/181bcf6bf270d9b42117005ed78f6bde900b73b0#diff-72fbf48274c6f78e275c0b4c77a18f88ab7f9c3f0399044b401e0131d5c4bccf) |

## Présentation du sujet

L’épreuve E4 du BTS Conception et industrialisation en microtechniques porte sur la **conception préliminaire d’un accessoire de jeu pour minidrone**. Le jeu consiste à faire tomber des cibles légères. L’étude relie les exigences d’énergie et de cadence à la commande électrique du mécanisme.

L’épreuve dure **4 heures**, coefficient **2**, avec calculatrice autorisée. Le dossier technique (DT) contient les données, le travail demandé (TD) fixe les hypothèses de chaque calcul et les documents réponses (DR) accueillent les tracés. Le barème des 30 questions attribue 60 points à la mécanique et 40 à l’électronique. Le dossier conseille la répartition du temps suivante.

- **Lecture, 15 min.** Repérer les exigences de DT3 et DT4 et les quatre documents réponses.
- **Activités 1 et 2, 15 min chacune.** Lire la courbe et comparer les trois solutions sur DR1.
- **Activité 3, 30 min.** Compter les entrées-sorties et traduire le chronogramme du DT8 dans l'algorigramme du DR2.
- **Activité 4, 1 h.** Déterminer l’effort, le couple et la durée d’armement.
- **Activités 5, 6 et 7, 30 min chacune.** Distinguer sur DR3 la commande, la mesure et la signalisation.
- **Activité 8, 15 min.** Implanter les quatre composants sur DR4.

La difficulté principale tient aux unités et au sens de la transmission de Q4.6 à Q4.10. En cas de blocage, reprendre le couple fourni sur TD4. Les lectures de catalogue et la question Q6.2 restent indépendantes.

## Activité 1 — Validation de la fonction FC6 « Respecter les normes »

**Rappel de cours.** L’énergie cinétique de translation dépend du carré de la vitesse. À masse fixée, le cas le plus contraignant pour une limite d’énergie est donc celui où la vitesse initiale requise est la plus grande.

### Q1.1

> [!INDICATION]
> Repérer dans DT3 les deux longueurs qui décrivent la portée demandée. Laquelle sert à choisir le graphe et laquelle figure sur son axe vertical ?

> [!INDICATION]
> À distance fixée, comparer les abscisses des intersections avec les différentes courbes du DR1.

#### Solution

La ligne FP1 de DT3 impose une hauteur de départ $y_0=1\,\mathrm{m}$ et une distance horizontale $d=6\,\mathrm{m}$. Le graphe du DR1 est déjà établi pour cette hauteur.

L’horizontale à 6 m coupe les quatre courbes de 45°, 30°, 15° et 0°. L’intersection la plus à droite se trouve sur celle de **0°**. En projetant ce point sur l’axe des abscisses, on lit

$$
\boxed{v_{\max}\simeq13{,}2\,\mathrm{m\,s^{-1}}}
$$

On peut contrôler la lecture avec la relation du DT9. Pour un départ horizontal, le temps de chute dépend de la hauteur seule.

$$
t=\sqrt{\frac{2y_0}{g}}
$$

$$
v=d\sqrt{\frac{g}{2y_0}}
$$

Avec $g=9{,}81\,\mathrm{m\,s^{-2}}$, on trouve environ 13,29 m/s. L’écart avec 13,2 m/s est inférieur à une petite division du graphe. On conserve la lecture de DR1 pour la suite.

> [!PIEGE]
> La courbe la plus haute répond à la question de la plus grande distance à vitesse fixée. Ici, c’est la distance qui est imposée.

### Q1.2

> [!INDICATION]
> Relever la masse d’une seule bille à la ligne FC4 du DT3. La convertir dans l’unité qui permet d’obtenir une énergie en joules.

#### Solution

Un gramme vaut un millième de kilogramme. La masse utile est donc $m=0{,}12\times10^{-3}\,\mathrm{kg}$. On remplace la vitesse par celle de la question précédente.

$$
E_c=\frac{1}{2}mv_{\max}^2
$$

$$
E_c=\frac{1}{2}\times0{,}12\times10^{-3}\times13{,}2^2\,\mathrm{J}
$$

$$
\boxed{E_c\simeq0{,}01045\,\mathrm{J}}
$$

On obtient environ **10,5 mJ** pour une bille.

### Q1.3

> [!INDICATION]
> Retrouver dans DT4 la grandeur limitée par FC6 et exprimer les deux énergies dans la même unité.

#### Solution

La ligne FC6 impose une énergie strictement inférieure à 0,08 J, soit 80 mJ. Pour la situation la plus défavorable représentée sur DR1,

$$
10{,}5\,\mathrm{mJ}<80\,\mathrm{mJ}
$$

**Le critère énergétique de FC6 est satisfait dans le cas étudié.**

## Activité 2 — Choix d’une solution pour la fonction FT2 « Lancer une bille »

Il faut ici distinguer la masse transportée par le minidrone et la masse que le mécanisme met en mouvement. Les documents DT5 et DT6 permettent d’apprécier séparément ces deux critères.

### Q2.1

> [!INDICATION]
> Pour chaque solution, relever les pièces qui se déplacent et compter les actionneurs. Déterminer ensuite quand le ressort emmagasine son énergie par rapport à la commande.

> [!INDICATION]
> Donner un sens identique aux quatre notes du DR1. Une note élevée indique toujours une situation favorable, y compris pour la masse et le délai.

#### Solution

Les solutions 1 et 2 ont un seul actionneur. Elles sont légères et simples, mais la déformation du ressort prend du temps après la commande. Le canon mobile de la solution 1 accompagne la crémaillère. Cette masse en déplacement est défavorable à la précision. Dans la solution 2, le canon reste fixe.

Avec la solution 3, l’énergie est stockée avant la commande. Le délai est donc court. Le doigt escamotable exige cependant un actionneur supplémentaire et la roue nécessite une motorisation réversible. La masse embarquée et la complexité augmentent.

```text
Solution                Masse  Simplicité  Réaction  Précision  Total
1. Canon mobile           3        3          1          1        8
2. Percussion             3        3          1          2        9
3. Avec doigt motorisé    1        1          3          2        7
```

Les deux critères prioritaires, masse et simplicité, placent les solutions 1 et 2 à égalité. Leurs temps de réaction sont comparables. La précision les départage. **On choisit la solution 2, à percussion, qui obtient 9 points sur 12.**

> [!METHODE]
> Vérifier que la somme des notes conduit au même choix que la comparaison des critères par ordre de priorité.

## Activité 3 — Choix et description de la solution microprogrammée

**Rappel de cours.** Une entrée reçoit une information et une sortie impose un état au circuit commandé. Un niveau logique décrit un état à un instant donné. Un front montant désigne le passage de 0 à 1.

### Q3.1

> [!INDICATION]
> Se placer du point de vue du bloc « Gérer » du DT7. Compter toutes les flèches qui traversent sa frontière, y compris celles de visualisation, puis vérifier la plage d’alimentation de chaque candidat.

#### Solution

Les entrées sont CDE, l’impulsion de commande, et Fc, l’information de fin de cycle. Les sorties sont Fm pour le moteur, Lr pour la DEL rouge et Lv pour la DEL verte. Il faut donc **deux entrées et trois sorties**, sous 3,7 V.

- Les **PIC 10F320 et 10F322** acceptent 3,7 V, mais leurs quatre lignes sont insuffisantes. Les versions LF sont de plus limitées à 3,6 V.
- Le **PIC 16LF1554** offre douze lignes. Sa tension maximale est de 3,6 V.
- Le **PIC 12F675** dispose de six lignes et accepte de 2 à 5 V.

**Le PIC 12F675 satisfait les deux conditions.**

> [!PIEGE]
> La consigne d’écarter la visualisation concerne uniquement l’algorigramme de Q3.2. Il faut conserver les deux sorties lumineuses dans le bilan des broches de Q3.1.

### Q3.2

> [!INDICATION]
> Sur le chronogramme du DT8, partir des deux changements d’état de Fm. Pour chacun, chercher quelle entrée vient de changer.

> [!INDICATION]
> Suivre les flèches déjà tracées sur DR2. Chaque boucle d’attente doit repasser par la lecture du signal testé.

#### Solution

Au repos, Fm est à 0. Le début de l’impulsion CDE fait passer Fm à 1. L’impulsion est brève, alors que la commande du moteur reste active pendant tout le cycle. Le deuxième test porte donc sur Fc.

Chaque branche « non » revient à la lecture qui précède le losange. La première branche « oui » mène à l’activation du moteur et la seconde à l’arrêt.

Le chronogramme montre que Fc est haut au repos, descend à 0 au démarrage, puis remonte à 1 en fin de cycle. Le test du second losange correspond à ce retour au niveau haut.

```text
Début
  Initialisation
  Tant que vrai
    Répéter
      Lire CDE
    Jusqu’à CDE = 1
    Fm ← 1
    Répéter
      Lire Fc
    Jusqu’à Fc = 1
    Fm ← 0
  Fin tant que
Fin
```

**Le moteur reste arrêté en attendant CDE et alimenté en attendant le retour de Fc.**

## Activité 4 — Choix et validation des composants mécaniques pour la fonction FT2

L’effort du ressort et la vitesse minimale de la crémaillère permettent de calculer un couple moteur. La courbe moteur permet ensuite de vérifier la durée d’armement.

**Rappel de cours.** Un ressort linéaire sans précharge exerce un effort proportionnel à sa déformation. Le travail nécessaire pour le déformer correspond à l’aire sous la droite des efforts. Sur la course, l’effort moyen vaut la moitié de sa valeur finale.

### Q4.1

> [!INDICATION]
> Repérer l’énergie que le TD3 impose pour cette nouvelle étude. Écrire l’égalité entre énergie stockée et énergie restituée dans l’hypothèse sans pertes.

> [!INDICATION]
> Isoler la raideur avant de remplacer la course par sa valeur en mètres. La conversion de longueur est elle aussi élevée au carré.

#### Solution

Le TD3 fixe ici $E_c=0{,}01\,\mathrm{J}$ et $x=12{,}5\,\mathrm{mm}$. Au minimum recherché, l’énergie potentielle élastique du DT11 est juste égale à l’énergie exigée.

$$
E_c=\frac{1}{2}k_{\min}x^2
$$

$$
k_{\min}=\frac{2E_c}{x^2}
$$

$$
k_{\min}=\frac{2\times0{,}01}{(12{,}5\times10^{-3})^2}\,\mathrm{N\,m^{-1}}
$$

On trouve $128\,\mathrm{N\,m^{-1}}$. La colonne R du catalogue donne la raideur par millimètre. On divise donc la valeur numérique par 1 000.

$$
\boxed{k_{\min}=0{,}128\,\mathrm{N\,mm^{-1}}}
$$

### Q4.2

> [!INDICATION]
> Examiner à la fois les colonnes de course maximale et de raideur du DT11. Le ressort le plus raide peut-il supporter le déplacement demandé ?

#### Solution

On élimine toute référence dont la course maximale est inférieure à 12,5 mm ou dont la raideur est inférieure à 0,128 N/mm. Le 380M est limité à 11,69 mm. À partir du 620M, la raideur ne dépasse pas 0,11 N/mm.

Pour chacun des deux ressorts restants, on applique la relation $F=kx$ donnée au-dessus du tableau. En multipliant 0,16 puis 0,14 N/mm par 12,5 mm, on obtient les efforts en newtons.

```text
Référence       Course max.    Raideur     Effort à 12,5 mm
E00940100440M     14,98 mm    0,16 N/mm        2,00 N
E00940100500M     18,54 mm    0,14 N/mm        1,75 N
```

Les deux efforts sont inférieurs à la force maximale de 2,67 N. **Les deux références conviennent.** Le TD3 impose ensuite le plus raide, le **440M**, avec un effort maximal de 2 N.

> [!METHODE]
> Le tableau comporte aussi une colonne de force initiale. Les formules simplifiées du DT11 et la valeur de 2 N imposée par le TD3 indiquent le modèle à employer ici. Ajouter une précharge modifierait à la fois l’effort et l’énergie stockée.

### Q4.3

> [!INDICATION]
> Imaginer que le cercle primitif du pignon roule sur la ligne primitive de la crémaillère. Quelle distance correspondrait à un tour entier ?

#### Solution

Le déplacement de la crémaillère correspond à la longueur d’arc parcourue sur le cercle primitif. Avec $D_p=6\,\mathrm{mm}$, un tour représenterait $\pi D_p$, soit environ 18,85 mm. La fraction de tour nécessaire pour la course de 12,5 mm donne

$$
\alpha=360^\circ\,\frac{x}{\pi D_p}
$$

$$
\alpha=360^\circ\,\frac{12{,}5}{6\pi}
$$

On trouve 238,73°, soit **environ 239° de rotation en prise**.

### Q4.4

> [!INDICATION]
> Calculer le nombre de dents fictives avec le module du secteur. En déduire l’angle d’un pas, puis chercher un nombre entier de pas couvrant la course.

#### Solution

Le module à employer est celui de la crémaillère et du petit secteur, soit 0,5 mm. D’après DT10, le nombre de dents fictives est

$$
Z_f=\frac{D_p}{m}
$$

$$
Z_f=\frac{6}{0{,}5}
$$

La roue complète aurait donc 12 dents. Un pas occupe 30°. La fraction de la roue qui doit assurer l’entraînement correspond à

$$
Z_a^*=Z_f\frac{\alpha}{360^\circ}
$$

$$
Z_a^*\simeq7{,}96
$$

Sept pas seraient insuffisants. On conserve **8 dents apparentes sur 12**. Elles couvrent 240° et laissent 120° sans denture pour l’échappement. Le déplacement théorique de huit pas, $8\pi m$, vaut environ 12,57 mm, ce qui couvre bien la course.

> [!PIEGE]
> La roue de 49 dents et le petit secteur tournent ensemble. Leurs modules et leurs diamètres primitifs diffèrent. Le module de 0,3 mm concerne la roue associée à la vis sans fin.

### Q4.5

> [!INDICATION]
> À course fixée et à vitesse constante, utiliser la durée maximale admise pour déterminer la vitesse limite.

#### Solution

La course $x$ vaut 12,5 mm. Le temps maximal d’armement fixé par la question vaut $t_{\max}=2\,\mathrm{s}$. La plus petite vitesse compatible avec ce temps est

$$
v_{\text{crém},\min}=\frac{x}{t_{\max}}
$$

$$
\boxed{v_{\text{crém},\min}=6{,}25\,\mathrm{mm\,s^{-1}}}
$$

### Q4.6

> [!INDICATION]
> Partir de la vitesse linéaire et utiliser le rayon primitif pour retrouver la vitesse angulaire du pignon double.

> [!INDICATION]
> Parcourir la chaîne du TD2 de la crémaillère vers le moteur. Compter le nombre de tours de vis nécessaires pour un tour de la grande roue.

#### Solution

Le rayon primitif du secteur vaut $R_p=D_p/2$, soit 3 mm. Pendant l’engrènement, la vitesse de la crémaillère est la vitesse tangentielle du cercle primitif.

$$
\omega_{\mathrm{roue},\min}=\frac{v_{\text{crém},\min}}{R_p}
$$

$$
\omega_{\mathrm{roue},\min}=\frac{6{,}25}{3}\,\mathrm{rad\,s^{-1}}
$$

La roue tourne donc à environ 2,083 rad/s. La vis à un filet fait avancer la grande roue d’une dent par tour. Elle tourne 49 fois plus vite que la roue. L’arbre moteur tourne lui-même 26 fois plus vite que la vis.

$$
\omega_{m,\min}=26\times49\,\omega_{\mathrm{roue},\min}
$$

$$
\boxed{\omega_{m,\min}\simeq2\,654\,\mathrm{rad\,s^{-1}}}
$$

> [!METHODE]
> Écrire le rapport dans le sens moteur vers roue avant de l’utiliser. Ici, 1 274 tours du moteur donnent un tour de roue. On multiplie donc par 1 274 pour remonter de la roue au moteur.

### Q4.7

> [!INDICATION]
> Repérer toutes les pertes mentionnées sous le schéma du TD2. Calculer d’abord la puissance à la crémaillère, puis remonter vers la sortie mécanique du moteur.

#### Solution

**Rappel de cours.** Un rendement est le quotient de la puissance utile par la puissance reçue. Pour des étages en série, les puissances intermédiaires se simplifient dans le produit des rendements.

Le TD2 fournit les rendements du réducteur, du couple roue et vis, du pignon et de la crémaillère, ainsi que celui de l’ensemble des guidages.

$$
\eta_g=\eta_1\eta_2\eta_3\eta_4
$$

$$
\eta_g=0{,}6\times0{,}4\times0{,}7\times0{,}5
$$

$$
\boxed{\eta_g=0{,}084}
$$

Le rendement de transmission est donc de **8,4 %**. L’effort maximal est parallèle à la vitesse de la crémaillère. En exprimant celle-ci en mètres par seconde, on obtient

$$
P_u=F_{\text{crém}}v_{\text{crém},\min}
$$

$$
P_u=2\times6{,}25\times10^{-3}\,\mathrm{W}
$$

La crémaillère reçoit 12,5 mW. Pour fournir cette puissance après les pertes, l’arbre moteur doit délivrer

$$
P_m=\frac{P_u}{\eta_g}
$$

$$
\boxed{P_m\simeq148{,}8\,\mathrm{mW}}
$$

> [!PIEGE]
> Le rendement du moteur électrique indiqué sur DR2 concerne la conversion de l’électricité en puissance mécanique. Le calcul s’arrête ici à l’arbre moteur. Y inclure ce rendement déplacerait la frontière du bilan.

### Q4.8

> [!INDICATION]
> Pour calculer le couple sur un arbre, associer la puissance mécanique et la vitesse angulaire mesurées sur ce même arbre.

#### Solution

La relation de puissance en rotation est $P_m=C_m\omega_m$. Pour les conditions minimales de vitesse et l’effort maximal étudié en Q4.7,

$$
C_m=\frac{P_m}{\omega_{m,\min}}
$$

$$
C_m\simeq\frac{148{,}8\times10^{-3}}{2\,654}\,\mathrm{N\,m}
$$

On trouve $5{,}61\times10^{-5}\,\mathrm{N\,m}$. Pour lire DR2, on convertit le couple en mN·m.

$$
\boxed{C_m\simeq0{,}056\,\mathrm{mN\,m}}
$$

### Q4.9

> [!INDICATION]
> Sur DR2, une seule abscisse correspond à trois ordonnées de natures différentes. Identifier la courbe et l’échelle portant l’unité recherchée.

#### Solution

La verticale d’abscisse $0{,}056\,\mathrm{mN\,m}$ se situe juste avant la graduation 0,06. Marquer son intersection avec la droite décroissante de vitesse. L’horizontale issue de ce point aboutit sur l’axe de gauche à

$$
\boxed{N_m\simeq47\,000\,\mathrm{tr/min}}
$$

Au même couple, la courbe en pointillés donne environ 37 % sur l’échelle de rendement à droite. La verticale sert également à Q5.1.

### Q4.10

> [!INDICATION]
> Lire la vitesse à couple nul. Suivre la règle de moyenne du TD4, puis refaire le trajet de Q4.6 en sens inverse.

> [!INDICATION]
> Passer des tours par minute aux radians par seconde avant de multiplier par un rayon. Garder la même unité de longueur pour ce rayon et la course.

#### Solution

La vitesse diminue à mesure que l’effort demandé au moteur augmente. La droite du DR2 donne environ 56 000 tr/min à couple nul et 47 000 tr/min à la fin de l’armement. L’approximation demandée est la moyenne arithmétique des deux vitesses.

$$
\overline{N}_m=\frac{N_0+N_m}{2}
$$

$$
\boxed{\overline{N}_m\simeq51\,500\,\mathrm{tr/min}}
$$

Un tour correspond à $2\pi$ radians et une minute à 60 secondes. La vitesse angulaire du moteur est donc

$$
\overline{\omega}_m=\frac{2\pi\overline{N}_m}{60}
$$

$$
\overline{\omega}_m\simeq5\,393\,\mathrm{rad\,s^{-1}}
$$

En allant du moteur vers la roue, les deux étages réduisent la vitesse.

$$
\overline{\omega}_{\mathrm{roue}}=\frac{\overline{\omega}_m}{26\times49}
$$

$$
\overline{\omega}_{\mathrm{roue}}\simeq4{,}23\,\mathrm{rad\,s^{-1}}
$$

Avec un rayon primitif de 3 mm, on obtient la vitesse moyenne, puis la durée.

$$
\overline{v}_{\text{crém}}=R_p\overline{\omega}_{\mathrm{roue}}
$$

$$
\overline{v}_{\text{crém}}\simeq12{,}7\,\mathrm{mm\,s^{-1}}
$$

$$
t_a=\frac{x}{\overline{v}_{\text{crém}}}
$$

$$
t_a\simeq\frac{12{,}5}{12{,}7}\,\mathrm{s}
$$

$$
\boxed{t_a\simeq0{,}98\,\mathrm{s}}
$$

> [!METHODE]
> Contrôler le résultat par proportionnalité. La vitesse moyenne est environ deux fois la vitesse minimale trouvée en Q4.5. La durée doit donc être voisine de la moitié de la durée limite.

### Q4.11

> [!INDICATION]
> Reformuler la cadence de FP1 comme une durée maximale entre deux cycles. Préciser à quelle phase du cycle correspond la durée calculée.

#### Solution

FP1 demande au moins une bille toutes les 2 s. Le calcul de Q4.10 donne 0,98 s pour l’armement. Il reste environ 1,02 s sur les 2 s disponibles.

**La chaîne cinématique est validée pour le temps d’armement.** La durée des autres phases du cycle n’est pas mesurée ici.

## Activité 5 — Choix de l’interface de commande permettant le pilotage du moteur

Le microcontrôleur commande Q1 par sa base. Le moteur se trouve dans le circuit du collecteur. Il faut donc distinguer le courant fourni par la sortie Fm et le courant qui traverse le moteur.

### Q5.1

> [!INDICATION]
> Conserver le trait vertical de Q4.9 et changer de courbe. Chercher l’échelle du courant parmi les graduations de droite.

#### Solution

Le couple retenu sur DR2 vaut $0{,}056\,\mathrm{mN\,m}$. Au croisement de la verticale correspondante avec la courbe croissante $I(C_m)$, tracer une horizontale vers l’axe en milliampères. À la précision du graphe, on retient

$$
\boxed{I_{\max}\simeq200\,\mathrm{mA}}
$$

Il s’agit du courant au couple donné pour l’étude. La valeur tout à droite du graphe correspond à un autre couple.

### Q5.2

> [!INDICATION]
> Sur DR3, suivre le courant depuis l’émetteur de Q1. Examiner la valeur indiquée sur la branche qui entre dans FS52.

#### Solution

Le DR3 indique un courant d’entrée nul dans FS52. Le modèle néglige le courant de base devant celui du moteur. On assimile donc le courant qui traverse R20 à $I_M$.

La borne inférieure de R20 est à la masse. La tension mesurée entre la borne supérieure et la masse est positive. À la charge maximale,

$$
V_{R20}=R_{20}I_{\max}
$$

$$
V_{R20}=1\,\Omega\times0{,}200\,\mathrm{A}
$$

$$
\boxed{V_{R20}=200\,\mathrm{mV}}
$$

> [!METHODE]
> Une résistance de mesure de 1 Ω fournit autant de millivolts que de milliampères qui la traversent. Cette correspondance donne un contrôle direct de la conversion courant-tension.

### Q5.3

> [!INDICATION]
> Observer la flèche de l’émetteur sur DR3, puis éliminer dans DT14 les transistors de polarité incompatible. Comparer le courant admissible des autres au courant de Q5.1.

#### Solution

La flèche de l’émetteur est dirigée vers l’extérieur. Le collecteur se trouve côté moteur et l’émetteur côté R20. Il faut un transistor bipolaire NPN.

Le BC857 et le MMBT2907A sont des PNP. Des deux NPN, seul le MMBT2222A accepte le courant demandé. Le BC847 est limité à 100 mA.

**On retient le MMBT2222A.** Ses limites de 1 000 mA et de 40 V dépassent les 200 mA et les 3,7 V de l’étude.

### Q5.4

> [!INDICATION]
> Pour chaque état de Fm, retrouver la tension de sortie sur TD4. Dans quel cas un courant peut-il entrer dans la base par R10 ?

#### Solution

Au niveau bas, Fm impose 0 V. La jonction base-émetteur ne reçoit pas de polarisation directe et Q1 reste bloqué. Au niveau haut, les 3,7 V appliqués en amont de R10 permettent la circulation du courant de base. Si ce courant est suffisant, Q1 est saturé.

**Sur DR3, inscrire le niveau logique 1 sous le repère Q1.**

### Q5.5

> [!INDICATION]
> Écrire deux contraintes de courant. La première vient du courant collecteur et du gain du transistor. La seconde vient de la capacité de la sortie Fm à fournir du courant.

> [!INDICATION]
> Parcourir la maille depuis la sortie du microcontrôleur jusqu’à la masse. À quel potentiel se trouve l’émetteur ? Après le choix dans E12, recalculer le courant de base.

#### Solution

**Rappel de cours.** Dans le modèle simplifié du transistor, le rapport du courant de collecteur au gain $\beta$ donne le courant de base à la limite de saturation. On choisit un courant supérieur à ce seuil tout en respectant le courant maximal que la sortie peut fournir.

**Seuil de commande.** Le courant collecteur est celui du moteur. DT14 donne $\beta=100$ pour le transistor retenu.

$$
I_{B,\min}=\frac{I_{\max}}{\beta}
$$

$$
I_{B,\min}=\frac{200\,\mathrm{mA}}{100}
$$

Il faut donc au moins 2 mA. Le tableau du TD4 indique $I_O=-10\,\mathrm{mA}$ à l’état haut. Le signe indique que le courant sort du microcontrôleur. On retient **10 mA disponibles**.

**Tension aux bornes de R10.** Le potentiel de l’émetteur vaut 0,2 V d’après Q5.2. La tension base-émetteur à saturation indiquée dans DT14 vaut 1,2 V. Le potentiel de la base par rapport à la masse vaut donc 1,4 V.

$$
U_{R10}=V_O-V_{BE,\mathrm{sat}}-V_{R20}
$$

$$
U_{R10}=3{,}7\,\mathrm{V}-1{,}2\,\mathrm{V}-0{,}2\,\mathrm{V}
$$

$$
U_{R10}=2{,}3\,\mathrm{V}
$$

**Choix de la valeur normalisée.** À tension fixée, $R_{10}=U_{R10}/I_B$. Le plus fort courant donne la plus petite résistance possible.

$$
R_{10,\min}=\frac{2{,}3}{10\times10^{-3}}\,\Omega
$$

$$
R_{10,\max}=\frac{2{,}3}{2\times10^{-3}}\,\Omega
$$

On obtient un intervalle de **230 Ω à 1 150 Ω**. Pour chaque valeur E12 voisine des bornes, on recalcule le courant de base.

```text
R10       Courant pour 2,3 V    Vérification
220 Ω          10,45 mA          Au-dessus de 10 mA
270 Ω           8,52 mA          Admissible
1 kΩ            2,30 mA          Admissible
1,2 kΩ          1,92 mA          Au-dessous de 2 mA
```

On retient **270 Ω** en privilégiant la marge de saturation. **1 kΩ** convient également si l’on privilégie la consommation dans ce modèle.

> [!PIEGE]
> La valeur normalisée la plus proche d’une borne peut tomber à l’extérieur de l’intervalle admissible. Pour une résistance maximale, arrondir vers le bas. Pour une résistance minimale, arrondir vers le haut.

### Q5.6

> [!INDICATION]
> Comparer le courant fourni par la broche de commande pour les deux valeurs proposées en Q5.5. Relier ce courant à la caractéristique du minidrone donnée dans DT2.

#### Solution

Quand le moteur est commandé, le passage de 1 kΩ à 270 Ω porte le courant de base d’environ 2,30 mA à 8,52 mA. La différence est d’environ 6,2 mA pendant les intervalles de commande.

Pour une même utilisation, **une résistance plus faible augmente la consommation et réduit l’autonomie**. La batterie du DT2 a une capacité de 660 mAh. La variation exacte de durée de vol dépend notamment de la fraction du temps pendant laquelle Fm est à 1.

## Activité 6 — Choix des composants de la fonction « Transformer »

La fonction FP5 relie la mesure de courant au retour logique Fc. Sur DR3, suivre le trajet du signal de droite à gauche, depuis la résistance de mesure vers le microcontrôleur. L’étude porte sur l’étage intermédiaire FS52.

### Q6.1

> [!INDICATION]
> Comparer sur DT15 le signe du gain, sa valeur possible et le courant absorbé à l’entrée. Une seule structure réalise l’amplification demandée en un étage.

> [!INDICATION]
> Distinguer la résistance qui revient de la sortie et celle qui rejoint la masse. Écrire la condition sur leur rapport pour atteindre le gain minimal.

#### Solution

La tension $V_{R20}$ est positive. Le suiveur a un gain unitaire, l’inverseur change le signe et les comparateurs ne reproduisent pas proportionnellement la tension d’entrée. **Un amplificateur non inverseur** réalise le gain positif demandé avec un amplificateur opérationnel et deux résistances.

Sur DR3, relier la borne supérieure de R20 à l’entrée $+$. Relier R1 entre l’entrée $-$ et la masse, puis R2 entre la sortie et l’entrée $-$. La sortie rejoint FS51.

```text
                   ┌───────────┐
   VR20 ───────────┤ +         │
                   │           ├──────┬── Uamp vers FS51
             ┌─────┤ −         │      │
             │     └───────────┘      │
Masse ── R1 ─┴───────── R2 ───────────┘
```

**Rappel de cours.** En régime linéaire, avec la contre-réaction et un amplificateur idéal, les deux entrées sont au même potentiel et n’absorbent aucun courant. R2 et R1 constituent donc un diviseur de tension entre la sortie et la masse.

$$
V_{R20}=\frac{R_1}{R_1+R_2}U_{\mathrm{amp}}
$$

$$
U_{\mathrm{amp}}=\left(1+\frac{R_2}{R_1}\right)V_{R20}
$$

L’exigence de gain minimal de 10 conduit à

$$
\boxed{R_2\geq9R_1}
$$

À la limite, $R_2=9R_1$. La tension de 0,2 V relevée en Q5.2 donne alors **2 V** à la sortie de FS52.

### Q6.2

> [!INDICATION]
> Imaginer que le courant du moteur augmente progressivement. Observer ce que fait la sortie de FS52 avant le passage dans FS51.

#### Solution

Lorsque le courant varie, la tension de R20 varie continûment. FS52 multiplie cette tension par un gain fixe dans sa plage linéaire. Avec un gain de 10, une entrée de 100 mV conduit par exemple à 1 V et une entrée de 150 mV à 1,5 V.

**Inscrire A pour analogique sous $U_{\mathrm{amp}}$ sur DR3.** La décision à deux états qui produit Fc est effectuée dans l’étage suivant, FS51.

## Activité 7 — Choix des composants de la fonction « Visualiser »

**Rappel de cours.** Une DEL polarisée en direct conduit de l’anode vers la cathode. Sur le symbole, la barre repère la cathode. La résistance en série fixe le courant pendant la phase allumée.

### Q7.1

> [!INDICATION]
> Dessiner les deux états de Lr et chercher où placer la branche de la DEL pour qu’elle soit alimentée pendant le niveau bas.

#### Solution

Le TD5 demande l’allumage au niveau logique 0. La sortie Lr doit alors absorber le courant. Le câblage à reporter sur DR3 est

```text
+3,7 V ─── anode de D2 ── cathode de D2 ─── R30 ─── Lr
```

**L’anode est au potentiel d’alimentation, la cathode rejoint Lr par R30.** Lorsque Lr est à 0 V, la branche dispose de la tension d’alimentation. Lorsque Lr est à 3,7 V, les deux extrémités de la branche sont au même potentiel et la DEL s’éteint.

Le clignotement de fréquence $f=10\,\mathrm{Hz}$ a pour période $T=1/f$, soit 100 ms. L’énoncé fixe la fréquence, sans préciser la durée de l’état bas.

### Q7.2

> [!INDICATION]
> Commencer par la colonne « Emitted Color » du DT11. Lire aussi l’en-tête de la colonne d’intensité lumineuse pour retrouver le courant d’essai.

#### Solution

La ligne « Red » correspond à une longueur d’onde de crête de 635 nm. La référence à inscrire pour D2 est **SML-LX1206IC-TR**. La colonne de tension directe typique donne **$V_F=2\,\mathrm{V}$**. L’intensité lumineuse de 6 mcd est caractérisée sous **$I_F=20\,\mathrm{mA}$**.

> [!PIEGE]
> Les millicandelas décrivent l’intensité lumineuse. Les milliampères désignent le courant électrique nécessaire au calcul de la résistance.

### Q7.3

> [!INDICATION]
> Écrire la loi des mailles pendant l’allumage. Déduire de la tension d’alimentation les chutes de tension qui ne concernent pas la résistance.

#### Solution

Au niveau bas, on prend $V_{OL}=0\,\mathrm{V}$ dans le modèle idéal. La tension disponible pour R30 est donc

$$
U_{R30}=V_{CC}-V_F-V_{OL}
$$

$$
U_{R30}=1{,}7\,\mathrm{V}
$$

Le même courant traverse R30 et D2 puisqu’elles sont en série. La loi d’Ohm donne

$$
R_{30}=\frac{U_{R30}}{I_F}
$$

$$
R_{30}=\frac{1{,}7}{20\times10^{-3}}\,\Omega
$$

$$
\boxed{R_{30}=85\,\Omega}
$$

### Q7.4

> [!INDICATION]
> Repérer dans DT14 les valeurs de la série E12 immédiatement en dessous et au-dessus de la valeur théorique. Penser au changement de décennie.

#### Solution

On encadre 85 Ω par 82 Ω et 100 Ω. Les écarts respectifs sont de 3 Ω et 15 Ω. Pour approcher le point de caractérisation de la DEL, le choix le plus proche est

$$
\boxed{R_{30}=82\,\Omega}
$$

Le courant correspondant pendant l’allumage se vérifie directement.

$$
I_F=\frac{U_{R30}}{R_{30}}
$$

$$
I_F\simeq20{,}7\,\mathrm{mA}
$$

Les 20 mA du DT11 désignent un courant d’essai. Le tableau de TD4 donne les caractéristiques de Fm uniquement. La capacité de Lr à absorber le courant calculé n’est donc pas établie par ce tableau.

## Activité 8 — Implantation des composants mécaniques

Le DR4 impose la vue de profil, le support et le guide des billes. La difficulté tient à la position relative des quatre composants. Il faut respecter les deux engrènements tout en laissant la crémaillère se déplacer.

### Q8.1

> [!INDICATION]
> Prendre pour point de départ la surface d’appui indiquée sur le dessin de la crémaillère. Déterminer sa position quand le ressort est au repos.

> [!INDICATION]
> Repérer les deux organes qui travaillent avec le pignon double. Utiliser ensuite le volume encore libre au-dessus des plots du support.

#### Solution

L’éjection se fait vers la droite. Reporter les gabarits du bas de DR4, déjà à l’échelle 2:1, dans la vue du haut.

1. **Crémaillère.** La représenter horizontalement, dents vers le haut. Son extrémité coudée de droite vient en appui sur le côté gauche de la bille placée dans le guide horizontal. La partie longue s’étend vers la gauche.
2. **Pignon double.** Placer son centre au-dessus de la première dent à gauche de la crémaillère. Orienter le secteur de façon que la partie lisse soit en regard de la crémaillère au repos. La grande roue de 49 dents et le secteur ont le même axe. Sur cette vue, la grande roue passe derrière la crémaillère.
3. **Motoréducteur et vis sans fin.** Les disposer horizontalement sous la crémaillère. Le corps du motoréducteur se trouve à gauche et la vis à droite. Centrer la partie filetée sous la grande roue, en prise avec sa denture.
4. **Carte électronique.** Utiliser l’espace entre le groupe moteur et les plots du drone. La carte reste horizontale, sa grande dimension parallèle à la crémaillère. Ses dimensions réelles de 20 mm sur 3 mm donnent un rectangle de **40 mm sur 6 mm** sur DR4.

**Vue de principe du DR4, sans échelle**

```text
                     Pignon double        Magasin incliné
                          (O)                    ╲
                           ·                      ╲
  ┌────────────────────────^^^^^^^^^^───────────────┐
  │                  Crémaillère                    └● ───→
    [ Motoréducteur ]──[ Vis ]                     Bille
                  [ Carte électronique ]
                 [_]     [_]     [_]
                  Support du minidrone
```

**Contrôle de l’échelle.** Le rayon primitif de 3 mm occupe 6 mm sur le dessin. La course de 12,5 mm exige un débattement de 25 mm vers la gauche sur le dessin. La carte reste hors du volume balayé.

> [!METHODE]
> Vérifier les contacts dans l’ordre imposé par les pièces fixes, puis regarder la position de fin de course. Un encombrement réduit au repos ne suffit pas à établir que la pièce mobile dispose de toute sa course.

## Bilan

Trois contrôles permettent de reprendre l’essentiel de cette épreuve.

- **Lire un graphique dans le bon sens.** Sur DR1, la distance est fixée et la vitesse se lit en abscisse. Sur DR2, le couple est fixé et chacune des trois courbes a sa propre échelle verticale.
- **Distinguer transmission et rendement.** Le rapport de réduction relie les vitesses. Le rendement relie les puissances. La vitesse de 12,7 mm/s obtenue après réduction rend cohérent le temps d’armement de 0,98 s pour 12,5 mm.
- **Vérifier les valeurs normalisées.** Pour R10, les limites de courant imposent un intervalle. Pour R30, on recherche la valeur E12 la plus proche d’un point de caractérisation. Dans les deux cas, recalculer le courant justifie le choix.

Pour retravailler la partie électrique, suivre une variation du courant moteur depuis R20 jusqu’à Fc. Une tension de 200 mV devient 2 V au gain minimal, puis la comparaison produit une information logique. Ce trajet permet de retrouver les rôles respectifs de FS53, FS52 et FS51.
